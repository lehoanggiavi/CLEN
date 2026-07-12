# CLEN — Custom Lightweight Emotion Net

**CLEN** là một kiến trúc mạng nơ-ron lai nhẹ cho bài toán **nhận dạng cảm xúc khuôn mặt theo thời gian thực**. Mục tiêu của dự án là xây dựng một pipeline FER có thể đi từ camera/video thực tế đến dự đoán cảm xúc, thay vì chỉ đánh giá mô hình trên ảnh khuôn mặt đã được cắt sẵn.

Pipeline hiện tại kết hợp:

- **YOLOv11** để phát hiện khuôn mặt.
- Tiền xử lý ảnh gồm chuẩn hóa vùng mặt và **CLAHE**.
- Mô hình **CLEN** với thiết kế lai CNN--Transformer nhẹ.
- Huấn luyện với **Categorical Focal Loss** để hỗ trợ dữ liệu mất cân bằng.
- Demo realtime với profile tối ưu cho phản hồi gần thời gian thực.

---

## Dataset

Dataset 8 lớp đang được công bố tại Kaggle:

**DACN 8 Classes Full**  
https://www.kaggle.com/datasets/giavi21/dacn-8-classes-full

Không push dữ liệu trực tiếp lên repo. Khi cần tái lập thực nghiệm, tải dataset từ Kaggle và đặt vào thư mục `data/` cục bộ theo cấu trúc thực nghiệm tương ứng.

---

## Kết quả hiện tại

| Hạng mục | Kết quả |
|---|---:|
| Internal dataset | 22.504 ảnh |
| Precision | 94,68% |
| Recall | 94,73% |
| F1-score | 94,68% |
| Accuracy | 94,70% |
| FER-2013 Accuracy | 0,67 |
| RAF-DB Accuracy | 0,81 |
| AffectNet Accuracy | 0,70 |
| Optimized realtime FPS | 29,99 FPS |
| Inference time | 19,74 ms |
| System latency | 44,73 ms |

Các số realtime trên thuộc profile **Optimized realtime** và cần được diễn giải trong bối cảnh phần cứng/tham số demo cụ thể.

---

## Cấu trúc repo

```text
CLEN/
├── paper/                  # Paper, draft, LaTeX, figures, citation tracking
│   ├── WORKING_CONTEXT.md   # Source of truth cho workflow paper
│   ├── CLEN_VISOC_DRAFT.md  # Bản nháp nội dung
│   ├── CITATION_TRACKING.md # Ledger citation
│   └── latex/               # main.tex, reference.bib, main.pdf
├── src/                    # Notebook và source demo/thực nghiệm
├── data/                   # Dữ liệu cục bộ, không push lên git
├── models/                 # Trained models cục bộ nếu có
├── reports/                # Báo cáo/metrics phụ trợ
└── docs/                   # Documentation nếu mở rộng
```

---

## Paper workflow

Source of truth cho trạng thái paper là:

[paper/WORKING_CONTEXT.md](paper/WORKING_CONTEXT.md)

Quy tắc chính:

1. Viết/chỉnh nội dung học thuật mới trong `paper/CLEN_VISOC_DRAFT.md` trước.
2. Sau khi nội dung được duyệt mới đồng bộ sang `paper/latex/main.tex`.
3. Citation gốc `[1]`--`[39]` đang dùng BibTeX qua `paper/latex/reference.bib`.
4. Citation mới `[40]`--`[43]` hiện vẫn là marker thủ công và sẽ được bổ sung BibTeX sau.
5. Nếu có mâu thuẫn giữa README và `paper/WORKING_CONTEXT.md`, ưu tiên `paper/WORKING_CONTEXT.md`.

Build paper từ thư mục `paper/latex`:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Output chính:

```text
paper/latex/main.pdf
```

---

## Ghi chú quản lý dữ liệu và môi trường

- Không commit `.env`, virtual environment, cache hoặc dữ liệu lớn.
- `.venv-*`, `data/`, `__pycache__/` được ignore.
- Dataset nên tải từ Kaggle và quản lý cục bộ.
- Các file trong `paper/old_versions/` là archive/source gốc phục vụ đối chiếu citation, không tự ý xóa.

---

## Trạng thái hiện tại

- Paper đã hoàn thành đến Section 9 trong cả draft và LaTeX.
- `paper/latex/main.pdf` là PDF build mới nhất trong repo.
- Citation `[1]`--`[39]` đã được kiểm tra thứ tự bằng `main.bbl`.
- Hướng tiếp theo: bổ sung BibTeX cho `[40]`--`[43]`, polish hình thức PDF và tiếp tục rà soát nội dung trước khi nộp.
