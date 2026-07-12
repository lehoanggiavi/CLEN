"""Efficient OpenCV dashboard for the CLEN realtime FER demonstration."""

from __future__ import annotations

from dataclasses import dataclass
import os
import sys
from time import perf_counter

import cv2
import numpy as np
import tensorflow as tf
import torch
from ultralytics import YOLO

from realtime_dashboard_utils import clamp_box, detector_size, rescale_box


EMOTION_MODEL_PATH = r"D:\Smart_Class\smart_class\MySystem\emotion_mobilevit_hybrid.tflite"
YOLO_FACE_PATH = r"D:\Smart_Class\smart_class\MySystem\Face_Detect\yolo11n-face.pt"

LABELS = ["angry", "disgust", "fear", "happy", "neutral", "sad", "surprise", "unknown"]
IDX = {label: index for index, label in enumerate(LABELS)}
COLORS = {
    "angry": (64, 64, 244),
    "disgust": (96, 154, 54),
    "fear": (180, 86, 158),
    "happy": (44, 206, 255),
    "neutral": (112, 204, 74),
    "sad": (255, 144, 66),
    "surprise": (56, 214, 245),
    "unknown": (145, 145, 145),
}
THRESHOLDS = {
    "happy": 0.45,
    "sad": 0.40,
    "surprise": 0.55,
    "fear": 0.65,
    "disgust": 0.45,
    "angry": 0.70,
    "neutral": 0.35,
    "unknown": 0.75,
}
GLOBAL_CONFIDENCE_THRESHOLD = 0.20
# Demo-only calibration: this changes label selection, never the model score displayed.
DEMO_CALIBRATION = True
DEMO_SCORE_GAINS = {"disgust": 1.35, "happy": 1.10}


@dataclass(frozen=True)
class RuntimeProfile:
    """Settings that affect speed and must be reported with benchmark results."""

    name: str
    capture_width: int
    capture_height: int
    skip_frames: int
    detector_width: int | None
    yolo_imgsz: int
    max_faces: int
    tflite_threads: int


PROFILES = {
    "paper_baseline": RuntimeProfile(
        name="Paper baseline",
        capture_width=640,
        capture_height=480,
        skip_frames=2,
        detector_width=None,
        yolo_imgsz=640,
        max_faces=20,
        tflite_threads=4,
    ),
    "optimized": RuntimeProfile(
        name="Optimized realtime",
        capture_width=640,
        capture_height=480,
        skip_frames=2,
        detector_width=416,
        yolo_imgsz=320,
        max_faces=5,
        tflite_threads=4,
    ),
    "cpu_fast": RuntimeProfile(
        name="CPU fast realtime",
        capture_width=640,
        capture_height=480,
        skip_frames=2,
        detector_width=320,
        yolo_imgsz=256,
        max_faces=1,
        tflite_threads=4,
    ),
}

# Use one named profile per benchmark. Never mix measurements from two profiles.
ACTIVE_PROFILE = "optimized"
WARMUP_FRAMES = 50
FACE_CONFIDENCE = 0.50
CAMERA_INDEX = 0  # Built-in laptop camera; index 0 is the Iriun virtual camera on this machine.
CAMERA_FPS = 60


@dataclass
class FaceResult:
    coords: tuple[int, int, int, int]
    label: str
    confidence: float
    overridden: bool


class DashboardRenderer:
    """Draw a high-contrast dashboard directly on the OpenCV frame."""

    NAVY = (24, 22, 18)
    SLATE = (48, 44, 36)
    WHITE = (245, 245, 245)
    MUTED = (184, 178, 166)
    CYAN = (232, 190, 45)
    GREEN = (104, 214, 88)
    ORANGE = (54, 164, 242)
    FONT = cv2.FONT_HERSHEY_DUPLEX

    @classmethod
    def text(cls, frame: np.ndarray, value: str, origin: tuple[int, int], scale: float,
             color: tuple[int, int, int], thickness: int = 1) -> None:
        cv2.putText(frame, value, origin, cls.FONT, scale, color, thickness, cv2.LINE_AA)

    @classmethod
    def face(cls, frame: np.ndarray, result: FaceResult) -> None:
        x1, y1, x2, y2 = result.coords
        color = COLORS[result.label]
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2, cv2.LINE_AA)
        label = f"{'~' if result.overridden else ''}{result.label.upper()}  {result.confidence:.0%}"
        label_width = min(max(cv2.getTextSize(label, cls.FONT, 0.48, 1)[0][0] + 18, 124), x2 - x1)
        label_top = max(0, y1 - 27)
        cv2.rectangle(frame, (x1, label_top), (x1 + label_width, y1), color, -1)
        cls.text(frame, label, (x1 + 8, y1 - 8), 0.48, cls.NAVY, 1)

    @classmethod
    def card(cls, frame: np.ndarray, x: int, y: int, width: int, label: str,
             value: str, accent: tuple[int, int, int]) -> None:
        cv2.rectangle(frame, (x, y), (x + width, y + 58), cls.SLATE, -1)
        cv2.rectangle(frame, (x, y), (x + 4, y + 58), accent, -1)
        cls.text(frame, label, (x + 14, y + 19), 0.36, cls.MUTED, 1)
        cls.text(frame, value, (x + 14, y + 46), 0.68, cls.WHITE, 1)

    @classmethod
    def render(
        cls,
        frame: np.ndarray,
        results: list[FaceResult],
        fps: float,
        inference_ms: float,
        latency_ms: float,
        is_processing: bool,
        profile: RuntimeProfile,
    ) -> np.ndarray:
        height, width = frame.shape[:2]
        for result in results:
            cls.face(frame, result)

        cv2.rectangle(frame, (0, 0), (width, 70), cls.NAVY, -1)
        cv2.rectangle(frame, (0, 68), (width, 70), cls.CYAN, -1)
        cls.text(frame, "CLEN", (22, 31), 0.92, cls.WHITE, 2)
        cls.text(frame, "REALTIME EMOTION ANALYTICS", (22, 55), 0.43, cls.MUTED, 1)
        status = "ANALYZING" if is_processing else "TRACKING"
        status_color = cls.GREEN if is_processing else cls.CYAN
        cls.text(frame, "LIVE", (width - 190, 30), 0.52, status_color, 1)
        cls.text(frame, status, (width - 190, 54), 0.43, cls.WHITE, 1)

        panel_width = min(220, max(180, width // 3))
        panel_x = width - panel_width - 16
        panel_y = 86
        cls.card(frame, panel_x, panel_y, panel_width, "FRAME RATE", f"{fps:5.1f} FPS", cls.GREEN)
        cls.card(frame, panel_x, panel_y + 68, panel_width, "AI PIPELINE", f"{inference_ms:5.1f} ms", cls.CYAN)
        cls.card(frame, panel_x, panel_y + 136, panel_width, "SYSTEM LATENCY", f"{latency_ms:5.1f} ms", cls.ORANGE)
        cls.card(frame, panel_x, panel_y + 204, panel_width, "FACES IN FRAME", str(len(results)), cls.GREEN)

        calibration = "   |   DEMO CALIBRATION" if DEMO_CALIBRATION else ""
        footer = f"PROFILE: {profile.name.upper()}{calibration}   |   Q: STOP & EXPORT METRICS"
        cv2.rectangle(frame, (0, height - 30), (width, height), cls.NAVY, -1)
        cls.text(frame, footer, (16, height - 10), 0.36, cls.MUTED, 1)
        return frame


def apply_decision_rules(scores: np.ndarray) -> tuple[str, float, bool]:
    """Favor a qualified emotion over a moderate unknown prediction in realtime."""
    raw_scores = np.asarray(scores, dtype=np.float32)
    selection_scores = raw_scores.copy()
    if DEMO_CALIBRATION:
        for label, gain in DEMO_SCORE_GAINS.items():
            selection_scores[IDX[label]] *= gain

    raw_index = int(np.argmax(selection_scores))
    selection_score = float(selection_scores[raw_index])
    raw_score = float(raw_scores[raw_index])
    uncalibrated_index = int(np.argmax(raw_scores))

    if selection_score < GLOBAL_CONFIDENCE_THRESHOLD:
        return "unknown", raw_score, True

    raw_label = LABELS[raw_index]
    if raw_label != "unknown" and selection_score >= THRESHOLDS[raw_label]:
        return raw_label, raw_score, raw_index != uncalibrated_index

    unknown_score = float(raw_scores[IDX["unknown"]])
    if raw_label == "unknown" and unknown_score >= THRESHOLDS["unknown"]:
        return "unknown", unknown_score, False

    for candidate_index in np.argsort(selection_scores)[::-1]:
        candidate_label = LABELS[int(candidate_index)]
        candidate_score = float(selection_scores[candidate_index])
        if candidate_label != "unknown" and candidate_score >= THRESHOLDS[candidate_label]:
            return candidate_label, float(raw_scores[candidate_index]), True

    return "unknown", raw_score, True


def prepare_input(face: np.ndarray, input_detail: dict) -> np.ndarray:
    """Resize and quantize a face crop for float or quantized TFLite models."""
    input_height, input_width = input_detail["shape"][1:3]
    resized = cv2.resize(face, (input_width, input_height), interpolation=cv2.INTER_LINEAR)
    normalized = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
    input_dtype = input_detail["dtype"]
    if np.issubdtype(input_dtype, np.floating):
        return np.expand_dims(normalized.astype(input_dtype), axis=0)

    scale, zero_point = input_detail["quantization"]
    if scale == 0:
        raise ValueError("The TFLite input quantization scale cannot be zero.")
    quantized = np.round(normalized / scale + zero_point).astype(input_dtype)
    return np.expand_dims(quantized, axis=0)


def classify_face(
    frame: np.ndarray,
    coords: tuple[int, int, int, int],
    interpreter: tf.lite.Interpreter,
    input_detail: dict,
    output_detail: dict,
) -> FaceResult:
    x1, y1, x2, y2 = coords
    input_data = prepare_input(frame[y1:y2, x1:x2], input_detail)
    interpreter.set_tensor(input_detail["index"], input_data)
    interpreter.invoke()
    scores = interpreter.get_tensor(output_detail["index"])[0]
    label, confidence, overridden = apply_decision_rules(scores)
    return FaceResult(coords, label, confidence, overridden)


def detect_and_classify(
    frame: np.ndarray,
    yolo_model: YOLO,
    interpreter: tf.lite.Interpreter,
    input_detail: dict,
    output_detail: dict,
    profile: RuntimeProfile,
    yolo_device: int | str,
) -> list[FaceResult]:
    detector_width, detector_height = detector_size(frame.shape, profile.detector_width)
    source = frame
    if (detector_width, detector_height) != (frame.shape[1], frame.shape[0]):
        source = cv2.resize(frame, (detector_width, detector_height), interpolation=cv2.INTER_LINEAR)

    scale_x = frame.shape[1] / detector_width
    scale_y = frame.shape[0] / detector_height
    detections = yolo_model.predict(
        source=source,
        imgsz=profile.yolo_imgsz,
        conf=FACE_CONFIDENCE,
        max_det=profile.max_faces,
        device=yolo_device,
        half=isinstance(yolo_device, int),
        verbose=False,
    )

    faces: list[FaceResult] = []
    for box in detections[0].boxes:
        coordinates = tuple(float(value) for value in box.xyxy[0].cpu().tolist())
        rescaled = rescale_box(coordinates, scale_x, scale_y)
        clamped = clamp_box(rescaled, frame.shape[1], frame.shape[0])
        if clamped is not None:
            faces.append(classify_face(frame, clamped, interpreter, input_detail, output_detail))
    return faces


def open_camera(profile: RuntimeProfile) -> cv2.VideoCapture:
    primary_backend = cv2.CAP_MSMF if os.name == "nt" else cv2.CAP_ANY
    camera = cv2.VideoCapture(CAMERA_INDEX, primary_backend)
    if not camera.isOpened() and os.name == "nt":
        camera = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)
    if not camera.isOpened() and primary_backend != cv2.CAP_ANY:
        camera = cv2.VideoCapture(CAMERA_INDEX)
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, profile.capture_width)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, profile.capture_height)
    camera.set(cv2.CAP_PROP_FPS, CAMERA_FPS)
    camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    if not camera.isOpened():
        raise RuntimeError(
            f"Cannot open camera {CAMERA_INDEX}. Check camera access and close other camera apps."
        )
    return camera


def report(profile: RuntimeProfile, fps_samples: list[float], inference_samples: list[float],
           latency_samples: list[float]) -> None:
    print("\n" + "=" * 60)
    print("CLEN REALTIME EXPERIMENT REPORT")
    print("=" * 60)
    print(f"Profile: {profile.name}")
    print(f"Skip frames: {profile.skip_frames}; detector width: {profile.detector_width}; YOLO imgsz: {profile.yolo_imgsz}")
    if not inference_samples:
        print("The session was too short to collect measurements after warm-up.")
        return
    print(f"Inference time : {np.mean(inference_samples):.2f} ms  (+/- {np.std(inference_samples):.2f} ms)")
    print(f"System latency : {np.mean(latency_samples):.2f} ms  (+/- {np.std(latency_samples):.2f} ms)")
    print(f"Average FPS    : {np.mean(fps_samples):.2f} FPS")
    print(f"Processed AI frames: {len(inference_samples)}")
    print("Use only measurements from the finalized profile for the paper.")
    print("=" * 60)


def run(profile_name: str = ACTIVE_PROFILE) -> None:
    if profile_name not in PROFILES:
        raise ValueError(f"Unknown profile: {profile_name}. Choose one of {list(PROFILES)}.")
    profile = PROFILES[profile_name]
    yolo_device: int | str = 0 if torch.cuda.is_available() else "cpu"
    if yolo_device == 0:
        torch.backends.cudnn.benchmark = True

    print(f">> Loading models with the '{profile.name}' profile...")
    print(f">> Python runtime: {sys.executable}")
    print(f">> YOLO device: {torch.cuda.get_device_name(0) if yolo_device == 0 else 'CPU'}")
    interpreter = tf.lite.Interpreter(
        model_path=EMOTION_MODEL_PATH,
        num_threads=profile.tflite_threads,
    )
    interpreter.allocate_tensors()
    input_detail = interpreter.get_input_details()[0]
    output_detail = interpreter.get_output_details()[0]
    yolo_model = YOLO(YOLO_FACE_PATH)
    camera = open_camera(profile)

    fps_samples: list[float] = []
    inference_samples: list[float] = []
    latency_samples: list[float] = []
    frame_index = 0
    fps_window_start = perf_counter()
    fps_window_frames = 0
    display_fps = display_inference = display_latency = 0.0
    cached_results: list[FaceResult] = []

    print("System ready. Press 'q' in the video window to stop and export metrics.")
    try:
        while True:
            frame_start = perf_counter()
            ok, frame = camera.read()
            if not ok:
                raise RuntimeError("The webcam stopped returning frames.")
            frame = cv2.flip(frame, 1)
            is_processing = frame_index % (profile.skip_frames + 1) == 0

            if is_processing:
                inference_start = perf_counter()
                cached_results = detect_and_classify(
                    frame, yolo_model, interpreter, input_detail, output_detail, profile, yolo_device
                )
                display_inference = (perf_counter() - inference_start) * 1000
                display_latency = (perf_counter() - frame_start) * 1000

            fps_window_frames += 1
            fps_window_elapsed = perf_counter() - fps_window_start
            if fps_window_elapsed >= 0.5:
                display_fps = fps_window_frames / fps_window_elapsed
                fps_window_start = perf_counter()
                fps_window_frames = 0

            DashboardRenderer.render(
                frame, cached_results, display_fps, display_inference, display_latency,
                is_processing, profile,
            )
            cv2.imshow("CLEN | Realtime Emotion Analytics", frame)
            key = cv2.waitKey(1) & 0xFF

            if frame_index >= WARMUP_FRAMES:
                if display_fps > 0:
                    fps_samples.append(display_fps)
                if is_processing:
                    inference_samples.append(display_inference)
                    latency_samples.append(display_latency)
            frame_index += 1
            if key == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()
        report(profile, fps_samples, inference_samples, latency_samples)


if __name__ == "__main__":
    run()
