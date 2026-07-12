# Project Instructions

## Overview
- Đây là workspace viết bài báo CLEN theo workflow draft-first.
- Source of truth cho trạng thái và quy trình là `WORKING_CONTEXT.md`.
- Nội dung mới phải viết trong `CLEN_VISOC_DRAFT.md` trước; chỉ chuyển sang `latex/main.tex` sau khi người dùng duyệt.

## Tech Stack
- LaTeX paper project, file chính: `latex/main.tex`
- Nội dung nháp và workflow quản lý bằng Markdown
- Asset gồm hình trong `figures/`, bảng/cấu trúc phụ trong `tables/`, PDF snapshot trong `versions/`
- Build LaTeX hiện dùng chuỗi `pdflatex → bibtex → pdflatex → pdflatex`; không dùng `latexmk`

## Canonical Files
- `WORKING_CONTEXT.md` — workflow, trạng thái hiện tại, build command, quy tắc cập nhật
- `CLEN_VISOC_DRAFT.md` — nơi viết/chỉnh nội dung mới trước khi duyệt
- `latex/main.tex` — file LaTeX chính
- `CITATION_TRACKING.md` — ledger citation và numbering
- `CLEN_VISOC_MAIN_FORMAT.md` — khung dàn ý chi tiết để tham khảo khi soạn section mới

## Required Workflow
1. Đọc `WORKING_CONTEXT.md` trước khi tiếp tục công việc paper.
2. Soạn hoặc chỉnh nội dung mới trong `CLEN_VISOC_DRAFT.md`.
3. Chờ người dùng duyệt.
4. Chỉ sau khi được duyệt mới cập nhật `latex/main.tex`.
5. Nếu chỉnh `latex/main.tex`, chạy `pdflatex` 2 lần để cập nhật cross-reference.
6. Sau khi thay đổi trạng thái nội dung hoặc build, cập nhật lại `WORKING_CONTEXT.md`.

## Build & Run
- Build từ thư mục `paper/latex`:
  - `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
  - `bibtex main`
  - `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
  - `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- Output chính hiện tại: `latex/main.pdf`

## Writing Style
- Trả lời và viết nội dung bằng tiếng Việt học thuật.
- Không tự tạo số liệu, citation hoặc kết quả mới.
- Chỉ dùng số liệu đã có trong paper cũ, draft, README hoặc `WORKING_CONTEXT.md` đã xác minh.
- Viết ngắn gọn, rõ vai trò từng đoạn; tránh văn phong AI dài dòng.
- Khi soạn section mới, bám `CLEN_VISOC_MAIN_FORMAT.md` nhưng ưu tiên `WORKING_CONTEXT.md` nếu có mâu thuẫn.

## Structure Map
- `latex/` — file LaTeX chính, BibTeX và output build
- `figures/` — hình minh họa theo nhóm nội dung
- `tables/` — tài liệu/bảng phụ trợ
- `versions/` — snapshot PDF hiện hành
- `old_versions/` — archive bài cũ và nguồn tiếng Anh, không tự ý xóa

## Conventions
- Section chính trong paper dùng `\section`; phần kỹ thuật dùng `\subsection`.
- Citation gốc `[1]`--`[39]` đang dùng BibTeX qua `latex/reference.bib`; thứ tự được khóa bằng block `\nocite{...}` ngay sau `\begin{document}` trong `latex/main.tex`.
- Citation mới `[40]`--`[43]` hiện vẫn là marker thủ công cho đến khi người dùng bổ sung entry tương ứng vào `reference.bib`.
- Build warning `Underfull \hbox` ở bảng hẹp hiện không phải lỗi chặn.

## Guardrails
- Không tự ý xóa `old_versions/`, notebook trong `src/`, hoặc PDF snapshot.
- Không coi `README.md` hay các file Markdown phụ là source of truth khi chúng mâu thuẫn với `WORKING_CONTEXT.md`.
- Khi báo cáo kết quả, nêu rõ đã chỉnh file nào, có đụng `main.tex` hay chưa, và build có chạy hay không.
