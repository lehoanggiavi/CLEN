# Paper Directory

**Canonical workflow:** [WORKING_CONTEXT.md](WORKING_CONTEXT.md)

## Active files

- `WORKING_CONTEXT.md` — source of truth cho workflow, trạng thái hiện tại và quy tắc cập nhật.
- `CLEN_VISOC_DRAFT.md` — nháp nội dung; mọi chỉnh sửa học thuật mới nên bắt đầu tại đây.
- `latex/main.tex` — file LaTeX chính sau khi nội dung đã được duyệt.
- `latex/reference.bib` — BibTeX cho citation gốc `[1]`--`[39]`.
- `CITATION_TRACKING.md` — ledger citation và numbering.
- `figures/` — assets hình.
- `tables/` — assets bảng/phụ trợ.
- `old_versions/` — archive lịch sử và nguồn citation gốc; không tự ý xóa.

## Build

Build từ thư mục `paper/latex`:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Output chính: `latex/main.pdf`.

## Rule

Viết mới ở draft trước, chờ duyệt rồi mới chuyển sang `latex/main.tex`. Nếu cần trạng thái mới nhất, đọc `WORKING_CONTEXT.md` trước.
