# CLEN Project - Custom Lightweight Emotion Net

Mạng nơ-ron lai nhẹ cho nhận dạng cảm xúc khuôn mặt thời gian thực.

## Canonical paper workflow

Read first: [paper/WORKING_CONTEXT.md](paper/WORKING_CONTEXT.md)

## Current paper state

- Paper draft and LaTeX are complete through Section 9.
- `paper/latex/main.tex` uses BibTeX for original citations `[1]`--`[39]` via `paper/latex/reference.bib`.
- Dataset citations `[40]`--`[43]` are still manual placeholders until their BibTeX entries are added.
- Current PDF output: `paper/latex/main.pdf`.

## Top-level layout

- `paper/` — workflow paper, draft, LaTeX, figures, tables, archive
- `src/` — source code và notebook thực nghiệm
- `data/` — dữ liệu
- `models/` — trained models
- `reports/` — báo cáo và metrics
- `docs/` — documentation site

## Current known results

- Internal dataset: 22,504 ảnh
- Precision / Recall / F1-score / Accuracy: 94.68 / 94.73 / 94.68 / 94.70
- FER-2013 / RAF-DB / AffectNet accuracy: 0.67 / 0.81 / 0.70
- Optimized realtime profile: 29.99 FPS, 19.74 ms inference time, 44.73 ms system latency

## Notes

- Viết nội dung paper mới trong `paper/CLEN_VISOC_DRAFT.md` trước, sau khi duyệt mới đồng bộ sang `paper/latex/main.tex`.
- Nếu có mâu thuẫn giữa file này và `paper/WORKING_CONTEXT.md`, ưu tiên `paper/WORKING_CONTEXT.md`.
