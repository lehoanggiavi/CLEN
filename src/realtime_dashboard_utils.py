from __future__ import annotations


def detector_size(frame_shape: tuple[int, ...], target_width: int | None) -> tuple[int, int]:
    """Return detector dimensions while retaining the camera aspect ratio."""
    height, width = frame_shape[:2]
    if target_width is None or target_width >= width:
        return width, height

    scale = target_width / width
    return target_width, max(1, round(height * scale))


def rescale_box(
    box: tuple[float, float, float, float], scale_x: float, scale_y: float
) -> tuple[int, int, int, int]:
    """Map a detector-space bounding box back to camera-frame coordinates."""
    x1, y1, x2, y2 = box
    return (
        round(x1 * scale_x),
        round(y1 * scale_y),
        round(x2 * scale_x),
        round(y2 * scale_y),
    )


def clamp_box(
    box: tuple[int, int, int, int], frame_width: int, frame_height: int
) -> tuple[int, int, int, int] | None:
    """Clamp a box to the image bounds, or reject it if it has no area."""
    x1, y1, x2, y2 = box
    x1, x2 = max(0, x1), min(frame_width, x2)
    y1, y2 = max(0, y1), min(frame_height, y2)
    if x2 <= x1 or y2 <= y1:
        return None
    return x1, y1, x2, y2
