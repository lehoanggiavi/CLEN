# CLEN Paper Workflow Context

**Mục đích file:** Đây là **file workflow/canonical context duy nhất** cho bài báo CLEN. Khi mở session chat mới, hãy đọc file này trước. Nếu chỉ cần tiếp tục công việc paper, không cần đọc các file Markdown khác trừ khi file này yêu cầu mở thêm để lấy chi tiết.

---

## 1. File nào là source of truth

Thứ tự ưu tiên khi có mâu thuẫn:

1. Phản hồi trực tiếp mới nhất của người dùng.
2. `paper/WORKING_CONTEXT.md`.
3. `paper/latex/main.tex`.
4. `paper/CLEN_VISOC_DRAFT.md`.
5. `paper/CLEN_VISOC_MAIN_FORMAT.md`.
6. `paper/README.md` và các file pointer khác.

---

## 2. Workflow bắt buộc

1. Viết hoặc chỉnh nội dung mới trong `paper/CLEN_VISOC_DRAFT.md` trước.
2. Người dùng duyệt.
3. Chỉ sau khi được duyệt mới cập nhật `paper/latex/main.tex`.
4. Nếu đã sửa `main.tex`, build lại bằng `pdflatex`.
5. Sau khi thay đổi trạng thái nội dung, build, citation hoặc workflow, cập nhật lại chính file `WORKING_CONTEXT.md` này.

Không được bỏ qua bước draft trước trừ khi người dùng yêu cầu rất rõ.

---

## 3. File quan trọng trong project

- `paper/WORKING_CONTEXT.md` — source of truth cho workflow và trạng thái hiện tại.
- `paper/CLEN_VISOC_DRAFT.md` — nơi soạn nháp nội dung active.
- `paper/latex/main.tex` — file LaTeX chính.
- `paper/CLEN_VISOC_MAIN_FORMAT.md` — khung format/dàn ý hỗ trợ; không phải source of truth nếu mâu thuẫn với workflow.
- `paper/CITATION_TRACKING.md` — citation ledger active.
- `paper/README.md` — pointer tối thiểu, không phải file workflow.
- `paper/old_versions/*` — tài liệu tham chiếu gốc, không phải trạng thái active.

---

## 4. Skill và phong cách viết

Khi viết nội dung paper NCKH, người dùng yêu cầu ưu tiên bộ 3 skill sau:

- `scientific-thinking-scholar-evaluation` — dùng để kiểm tra chất lượng lập luận học thuật, cách diễn giải kết quả, contribution claim, limitation, discussion và conclusion.
- `article-writing` — dùng để polish câu chữ, đồng bộ văn phong journal và làm mượt các đoạn mở/kết/chuyển ý sau khi logic khoa học đã ổn.
- `scientific-thinking-literature-review` — dùng để củng cố related work, citation support, research gap và các claim cần nền tài liệu.

Cách điều hướng khi viết:

- Với các đoạn phân tích kết quả, discussion, conclusion, contribution, limitation: ưu tiên `scientific-thinking-scholar-evaluation` trước; nếu cần polish thêm thì mới dùng `article-writing`.
- Với abstract, đoạn mở section, transition paragraph và kết luận ngắn: có thể dùng `article-writing` sau khi nội dung khoa học đã chốt.
- Với Section 1 (research gap), Section 2 (related work), các claim về novelty, baseline hoặc bối cảnh literature: ưu tiên `scientific-thinking-literature-review` trước hoặc song song.
- Không viết theo quán tính nếu đoạn đang cần phản biện học thuật hoặc kiểm tra nền tài liệu.

Mục tiêu khi viết:

- Văn phong học thuật tiếng Việt.
- Tránh văn phong AI dài dòng, chung chung.
- Không tự bịa số liệu, citation hoặc kết quả.
- Chỉ dùng số liệu đã có trong paper cũ, draft, `main.tex` hoặc các nguồn đã được người dùng xác minh.
- Viết gọn, rõ vai trò của từng đoạn.
- Tránh meta-text không tự nhiên như “ở Section 7”, “trong phần này sẽ...”, nếu có thể viết trực tiếp theo logic học thuật.

---

## 5. Trạng thái hiện tại của project paper

### 5.1. Trạng thái hiện tại của `main.tex`

Tính đến bản cập nhật mới nhất, `paper/latex/main.tex` đã có:

#### Front matter

- Title.
- Authors.
- Affiliations.
- Abstract.
- Keywords.

#### Section 1: `Giới thiệu`

Đã có:

- Mở đầu về FER.
- `A. Vấn đề của các mô hình FER hiện tại trong triển khai thời gian thực`.
- `B. Phương pháp luận đề xuất: kiến trúc lai nhẹ CLEN`.
- `C. Các đóng góp chính`.

#### Section 2: `Các nghiên cứu liên quan`

Đã có:

- `A. Các bộ dữ liệu FER phổ biến`.
- Bảng đối sánh dataset FER.
- `B. Các mô hình học sâu cho nhận dạng cảm xúc khuôn mặt`.
- `C. Phát hiện khuôn mặt và pipeline FER thời gian thực`.
- `D. Tổng kết và khoảng trống nghiên cứu`.

#### Section 3: `Cơ sở lý thuyết và tiền đề mô hình hóa`

Đã có:

- `A. Không gian cảm xúc cơ bản của Ekman`.
- `B. Đặc trưng cục bộ và toàn cục trong biểu cảm khuôn mặt`.
- `C. Kiến trúc lai CNN--Transformer cho nhận dạng cảm xúc khuôn mặt`.
- `D. Hàm mất mát cho dữ liệu mất cân bằng trong nhận dạng cảm xúc khuôn mặt`.

#### Section 4: `Hệ thống phương pháp CLEN`

Đã có trong `main.tex`:

- `4.1 Tổng quan pipeline nhận dạng cảm xúc khuôn mặt`
- `4.2 Không gian nhãn và bài toán phân loại`
- `4.3 Phát hiện và chuẩn hóa khuôn mặt`
- `4.4 Chiến lược tiền xử lý ảnh`
- `4.5 Cơ chế huấn luyện với Focal Loss`
- `4.6 Quy trình suy luận thời gian thực`

Asset đã chèn trong Section 4:

- `figures/preprocessing/Overview_pipeline.png`
- `figures/preprocessing/Clahe_comparison.png`

#### Section 5: `Quy trình xây dựng dữ liệu`

Đã có trong `main.tex`:

- `5.1 Thu thập dữ liệu hai giai đoạn`
- `5.2 Gán nhãn và kiểm tra chất lượng`
- `5.3 Tiền xử lý dữ liệu ảnh`
- `5.4 Thống kê phân bố dữ liệu`

Asset đã chèn trong Section 5:

- `figures/preprocessing/overview_2_stage_data_colections.png`
- `figures/preprocessing/dataset_disttributions.png`
- bảng phân bố train/val/test

#### Section 6: `Kiến trúc mô hình đề xuất`

Đã có trong `main.tex`:

- `6.1 Tổng quan kiến trúc CLEN`
- `6.2 Hàm mất mát Categorical Focal Loss trong huấn luyện CLEN`
- `6.3 Thiết lập huấn luyện`

Điểm đã chốt:

- Section 6 không tách backbone / hybrid transformer / neck / head thành các mục con độc lập.
- Ảnh kiến trúc dùng: `figures/architecture/Custom_Hybrid_Architecture.jpg`.
- `6.2` chỉ giữ vai trò mô tả cách Focal Loss được áp dụng trong huấn luyện CLEN.
- `6.3` là bảng cấu hình huấn luyện của CLEN.
- **CLEN hiện được trình bày với cấu hình đầu vào 128×128** ở cả mô tả kiến trúc và bảng 6.3 theo quyết định mới nhất của người dùng.

#### Section 7: `Thực nghiệm và đánh giá`

Hiện đã có trong `main.tex`:

- `7.1 Thiết lập thực nghiệm`
- `7.2 Kết quả trên bộ dữ liệu nội bộ`
- `7.3 Đánh giá khả năng tổng quát hóa`
- `7.4 Hiệu năng thời gian thực`
- `7.5 Thảo luận`

Điểm đã chốt trong Section 7:

- Dataset split: 75/15/10.
- Nhóm mô hình đối sánh: YOLOv11, EfficientNet-B0, MobileNetV2, Mini-Xception, CLEN.
- CLEN giữ 128×128.
- Baseline pretrained giữ native/original config.
- YOLOv11 hiện được giữ theo tập validation vì không có tập test tương ứng; không xem YOLOv11 là đối chứng test-set trực tiếp với các mô hình còn lại.
- Cách diễn giải là đối sánh thực dụng, không phải phép kiểm soát tuyệt đối với đầu vào đồng nhất hoặc tập đánh giá hoàn toàn tương đương cho mọi kiến trúc.
- `7.2` trong draft và `main.tex` đã có bảng kết quả nội bộ với số liệu CLEN mới: Precision 94,68%, Recall 94,73%, F1-score 94,68%, Accuracy 94,70%.
- Phân tích ma trận nhầm lẫn đã được tích hợp vào `7.2`, không tách thành mục `7.4` riêng.
- `main.tex` đã chèn 5 hình confusion matrix: `CF_CLEN.png`, `CF_YOLO11.png`, `CF_EffB0.png`, `CF_MobileNetV2.png`, `CF_Xception.png`.

#### Section 8: `Kết luận`

Đã có trong `main.tex`. Nội dung kết luận tóm tắt đóng góp CLEN, kết quả nội bộ, kết quả tổng quát hóa, hiệu năng realtime và các hướng mở rộng tương lai.

#### Section 9: `Tài liệu`

Đã có trong `main.tex`. Citation gốc `[1]`--`[39]` đã được chuyển sang BibTeX bằng `paper/latex/reference.bib` và `\bibliographystyle{unsrt}`; `[40]`--`[43]` là citation mới bổ sung cho phần dataset, hiện vẫn để dạng thủ công trong nội dung vì người dùng sẽ bổ sung tài liệu sau.

### 5.2. Trạng thái hiện tại của `draft`

`paper/CLEN_VISOC_DRAFT.md` hiện đã có:

- Section 1.
- Section 2A--2D.
- Section 3A--3D.
- Section 4.
- Section 5.
- Section 6.1--6.3.
- Section 7.1.
- Section 7.2, bao gồm bảng kết quả nội bộ đã cập nhật số liệu CLEN mới và phân tích ma trận nhầm lẫn.
- Section 7.3.
- Section 7.4, bao gồm bảng hiệu năng thời gian thực lấy từ `src/demo_CLEN_realtime.ipynb` với profile `Optimized realtime`: inference time 19,74 ms ± 3,50 ms, system latency 44,73 ms ± 18,09 ms, average FPS 29,99 và 1320 processed AI frames.
- Section 7.5, bao gồm phần thảo luận về kết quả nội bộ, tổng quát hóa, realtime, ý nghĩa kiến trúc lai, vai trò Focal Loss, pipeline YOLOv11 và giới hạn triển khai edge-AI.

Section 8 và Section 9 hiện đã được viết trong draft. Sau khi người dùng chỉ ra các citation gốc còn thiếu trong nội dung, draft đã được bổ sung `[23]`, `[24]`, `[25]` vào đoạn phát hiện khuôn mặt/pipeline YOLO ở Section 2.C và `[27]` vào đoạn Global Average Pooling ở Section 6.1. Hiện draft và Section 9 đã bao phủ đủ citation gốc `[1]`--`[39]`, đồng thời vẫn giữ `[40]`--`[43]` là citation mới bổ sung cho phần dataset để làm dày hệ citation cho bản journal. Khi chốt LaTeX cuối cùng cần bổ sung các entry `[40]`--`[43]` vào nguồn reference chính thức. Mục phân tích ma trận nhầm lẫn không còn tách riêng, mà đã được tích hợp vào 7.2.

### 5.3. Trạng thái build gần đây

- `paper/latex/main.tex` đã được build lại sau khi chuyển citation gốc `[1]`--`[39]` sang BibTeX, cập nhật metadata trong `paper/latex/reference.bib` theo bảng rà soát của người dùng, và sửa số liệu realtime trong abstract sang profile `Optimized realtime` đã chốt.
- Build **thành công** bằng chuỗi `pdflatex → bibtex → pdflatex → pdflatex` từ thư mục `paper/latex` và sinh `paper/latex/main.pdf`.
- File `paper/latex/main.bbl` đã được sinh từ `paper/latex/reference.bib` và đã đối chiếu thứ tự: `actual_count=39`, `ORDER_OK`.
- Sau khi verify build/citation, các artifact có thể tái tạo đã được dọn: `main.aux`, `main.out`, `main.log`, `main.blg`, `main.synctex.gz`. Giữ `main.bbl` để audit nhanh thứ tự citation.
- Lưu ý: nếu build từ sai thư mục làm việc, LaTeX có thể không tìm thấy `main.tex` hoặc ghi aux sai chỗ; build đúng phải chạy từ `paper/latex`.

### 5.4. Asset/source đang dùng tích cực

- `paper/figures/preprocessing/Overview_pipeline.png`
- `paper/figures/preprocessing/Clahe_comparison.png`
- `paper/figures/preprocessing/overview_2_stage_data_colections.png`
- `paper/figures/preprocessing/dataset_disttributions.png`
- `paper/figures/architecture/Custom_Hybrid_Architecture.jpg`

Không đổi tên hoặc di chuyển các file này nếu chưa đồng bộ lại đường dẫn trong LaTeX.

### 5.5. Citation và liêm chính học thuật

- Citation phải bám chặt `paper/CITATION_TRACKING.md`.
- Không tự bịa citation, hyperparameter hoặc kết quả.
- Khi notebook/code có nhiều biến thể thử nghiệm, chỉ dùng những gì người dùng đã xác nhận hoặc những gì đã được chốt rõ trong paper.
- Nếu có mâu thuẫn giữa code thử nghiệm và cách trình bày hiện tại của paper, phải nêu rõ và chờ người dùng chốt trước khi chuẩn hóa tiếp.
- `paper/CITATION_TRACKING.md` hiện đã được cập nhật để phản ánh trạng thái draft mới nhất: nội dung hiện đã cite đủ `[1]`--`[43]`, trong đó `[23]`, `[24]`, `[25]` nằm ở Section 2.C và `[27]` nằm ở Section 6.1.

### 5.6. Ghi chú về kích thước đầu vào

Trong mã nguồn có tồn tại các biến thể 128×128 và 224×224. Theo yêu cầu mới nhất của người dùng:

- phần mô tả CLEN trong Section 6,
- bảng 6.3,
- và phần thực nghiệm liên quan trong Section 7

đã được đồng bộ theo cấu hình **CLEN = 128×128**.

Trong khi đó, các baseline pretrained ở Section 7 vẫn được giữ theo cấu hình nguyên bản tương ứng để phục vụ đối sánh thực nghiệm.

### 5.7. Hướng viết tiếp tự nhiên

Các hướng tự nhiên tiếp theo của paper hiện nay là:

- rà soát lại PDF sau khi Section 8 và Section 9 đã được chuyển sang `main.tex`,
- kiểm tra hình thức danh mục tài liệu sau khi đã chuyển citation gốc `[1]`--`[39]` sang BibTeX,
- xử lý các cảnh báo layout còn lại nếu cần hoàn thiện bản nộp.

Nếu chỉnh nội dung học thuật mới, vẫn ưu tiên sửa ở `paper/CLEN_VISOC_DRAFT.md` trước rồi mới đồng bộ sang `main.tex`.

### 5.8. Quy ước khi cập nhật context tiếp theo

Sau mỗi thay đổi đáng kể về:

- phạm vi section đã hoàn thành,
- asset đã chèn,
- bảng/tham số huấn luyện,
- nguyên tắc citation,
- lỗi build,
- hoặc prompt tái khởi động session,

cần cập nhật lại chính file `WORKING_CONTEXT.md` này.

### 5.9. Tóm tắt ngắn một câu

Paper hiện đã hoàn thành đến **Section 9** trong cả draft và `main.tex`; `7.4` đã dùng số liệu realtime từ `src/demo_CLEN_realtime.ipynb` profile `Optimized realtime`, `7.5`, Section 8 và Section 9 đã được chuyển sang LaTeX sau khi người dùng duyệt. Abstract trong cả draft và `main.tex` đã được sửa để dùng số realtime mới: 29,99 FPS, inference time 19,74 ms và system latency 44,73 ms. Citation gốc `[1]`--`[39]` đã được chuyển sang BibTeX bằng `paper/latex/reference.bib`; `[40]`--`[43]` vẫn chờ người dùng bổ sung entry. Bản PDF đã build thành công bằng `pdflatex → bibtex → pdflatex → pdflatex`; bước tiếp theo hợp lý nhất là bổ sung BibTeX cho `[40]`--`[43]` hoặc rà soát hình thức PDF/cảnh báo layout còn lại nếu cần hoàn thiện bản nộp.

### 5.10. Lưu ý chung

- `main.tex` hiện đã có bibliography tự động bằng BibTeX cho citation gốc `[1]`--`[39]`.
- Active `main.tex` đang dùng BibTeX cho citation gốc `[1]`--`[39]`; các citation mới `[40]`--`[43]` hiện vẫn là marker thủ công trong nội dung cho đến khi người dùng bổ sung entry tương ứng vào `reference.bib`.
- LaTeX build hiện dùng chuỗi `pdflatex → bibtex → pdflatex → pdflatex`; không dựa vào `latexmk` vì môi trường hiện tại thiếu `perl`.
- `README.md` chỉ là pointer tối thiểu; không cần cập nhật thường xuyên trừ khi file map thay đổi.
- Khi người dùng yêu cầu chỉnh một mục trong `main.tex`, cần kiểm tra xem bản nháp có cần chỉnh tương ứng hay không.

### 5.11. Ghi chú cập nhật của session gần nhất

- Đã đồng bộ phần mô tả kiến trúc CLEN trong `paper/latex/main.tex` sang cấu hình đầu vào **128×128** ở mục 6.1.
- Bảng 6.3 trong `paper/latex/main.tex` hiện cũng đang ghi `Input size = 128×128`.
- Đã chèn `\section{Thực nghiệm và đánh giá}` vào `paper/latex/main.tex`, bao gồm `7.1`, `7.2` và `7.3`.
- Đã thêm bảng kết quả tổng quát hóa trên FER-2013, RAF-DB và AffectNet vào cả draft và `paper/latex/main.tex`.
- Đã đồng bộ `paper/CLEN_VISOC_MAIN_FORMAT.md` để phản ánh nhóm baseline mới và quan hệ rõ hơn giữa Section 6 và Section 7.
- Đã cập nhật `paper/CITATION_TRACKING.md` cho một số citation liên quan trực tiếp đến phần mới.
- Đã cập nhật workflow skill stack trong chính file này.
- Đã cập nhật `paper/CLEN_VISOC_DRAFT.md` với số liệu CLEN chạy lại: Precision 94,68%, Recall 94,73%, F1-score 94,68%, Accuracy 94,70%.
- Đã tích hợp phân tích ma trận nhầm lẫn vào `7.2 Kết quả trên bộ dữ liệu nội bộ`, không tách thành mục 7.4 riêng.
- Đã ghi rõ YOLOv11 được giữ theo tập validation vì hiện không có tập test tương ứng, nên chỉ dùng như mốc tham chiếu validation.
- Đã đồng bộ `paper/CLEN_VISOC_MAIN_FORMAT.md` theo cấu trúc mới: 7.4 là hiệu năng thời gian thực, 7.5 là thảo luận.
- Đã đồng bộ nội dung `7.2` sang `paper/latex/main.tex`, chèn 5 hình confusion matrix theo bố cục 2+2+1 và build `paper/latex/main.pdf` thành công bằng `pdflatex`.
- Đã viết/cập nhật `7.4 Hiệu năng thời gian thực` trong `paper/CLEN_VISOC_DRAFT.md` và chuyển sang `paper/latex/main.tex` sau khi người dùng duyệt. Nội dung dựa trên kết quả mới nhất của `src/demo_CLEN_realtime.ipynb` profile `Optimized realtime` chạy bằng kernel `Python 3.10 (CLEN RTX 3050)`, YOLO device NVIDIA GeForce RTX 3050 Laptop GPU: inference time 19,74 ms ± 3,50 ms, system latency 44,73 ms ± 18,09 ms, average FPS 29,99 và 1320 processed AI frames. Đã build `paper/latex/main.pdf` thành công bằng `pdflatex` 2 pass sau khi chèn 7.4.
- Đã viết `7.5 Thảo luận` trong `paper/CLEN_VISOC_DRAFT.md` và chuyển sang `paper/latex/main.tex` sau khi người dùng duyệt. Nội dung thảo luận kết quả nội bộ, tổng quát hóa, realtime, ý nghĩa kiến trúc lai CNN--Transformer, vai trò Focal Loss, pipeline YOLOv11, giới hạn protocol và hướng phát triển edge-AI. Đã build `paper/latex/main.pdf` thành công bằng `pdflatex` 2 pass sau khi chèn 7.5; PDF hiện 23 trang.
- Đã viết Section 8 `Kết luận` và Section 9 `Tài liệu` trong `paper/CLEN_VISOC_DRAFT.md`. Sau phản hồi của người dùng, draft đã được bổ sung lại các citation gốc `[23]`, `[24]`, `[25]` vào Section 2.C và `[27]` vào Section 6.1, nên Section 9 hiện bao phủ đủ `[1]`--`[43]`. Đã đồng bộ `paper/CITATION_TRACKING.md` để bỏ ghi chú lỗi thời rằng `[23]`, `[24]`, `[25]`, `[27]` chưa xuất hiện. `[1]`--`[39]` là citation gốc từ `old_versions/FJCAI_2026_VIE_ver/main.tex` và `reference.bib`; `[40]`--`[43]` là citation mới thêm cho phần dataset và đã được chèn thủ công vào Section 9 của `paper/latex/main.tex`. Đã tạo `paper/latex/reference.bib` chỉ gồm 39 entry gốc `[1]`--`[39]`; chưa thêm `[40]`--`[43]` vì người dùng sẽ bổ sung tài liệu sau. Đã chuyển citation gốc `[1]`--`[39]` trong `paper/latex/main.tex` sang `\cite{...}`, thay danh mục thủ công bằng `\bibliographystyle{unsrt}` và `\bibliography{reference}`. Sau đó đã cập nhật `paper/latex/reference.bib` theo bảng rà soát tài liệu của người dùng: bổ sung nhiều DOI/pages, sửa metadata MobileViT `[20]`, sửa author `[28]` từ `Shan, Li` thành `Li, Shan`, giữ `[35]` ở pages hiện tại vì người dùng ghi pages cần kiểm lại. Đã phát hiện `unsrt` từng làm lẫn numbering do đánh số theo citation xuất hiện đầu tiên; hiện đã khóa thứ tự `[1]`--`[39]` bằng một block `\nocite{...}` ngay sau `\begin{document}` và đã đối chiếu `paper/latex/main.bbl`: `actual_count=39`, `ORDER_OK`. Đã sửa abstract trong cả `paper/CLEN_VISOC_DRAFT.md` và `paper/latex/main.tex` để thay số realtime cũ bằng profile `Optimized realtime`: 29,99 FPS, inference time 19,74 ms và system latency 44,73 ms. Đã cập nhật `paper/CLAUDE.md` và `paper/README.md` cho đúng workflow BibTeX/build hiện tại. Build thành công bằng chuỗi `pdflatex → bibtex → pdflatex → pdflatex` từ đúng thư mục `paper/latex`; đã kiểm tra không có citation undefined và `paper/latex/main.bbl` có `actual_count=39`, `ORDER_OK`. Sau verify, đã dọn artifact generated có thể tái tạo: `main.aux`, `main.out`, `main.log`, `main.blg`, `main.synctex.gz`; giữ `main.bbl` để audit thứ tự citation.

### 5.12. Ưu tiên khi mở session mới

1. Đọc lại phần `## 5. Trạng thái hiện tại của project paper` trong file này.
2. Mở `paper/latex/main.tex` ở Section 8--9 nếu cần rà soát bản LaTeX hoàn chỉnh.
3. Nếu tiếp tục viết/chỉnh nội dung học thuật mới, giữ nguyên workflow: draft trước → duyệt → main.tex → build → cập nhật lại file workflow.
4. Nếu ưu tiên ổn định file chính, kiểm tra trước hệ `\ref`/`\label`, BibTeX/`reference.bib`, các marker `[40]`--`[43]` và các cảnh báo layout trong `paper/latex/main.tex`.
5. Nếu tiếp tục hoàn thiện bản nộp, ưu tiên rà soát hình thức PDF, chuẩn hóa reference style và xử lý cảnh báo `Underfull`/`Overfull` nếu cần.

### 5.13. Prompt tái khởi động cho session chat sau

Có thể dùng nguyên prompt dưới đây trong session mới để tiếp tục đúng trạng thái hiện tại của project paper CLEN:

```text
Tôi đang tiếp tục project paper tại E:\FJCAI_2026\CLEN\paper. Hãy đọc E:\FJCAI_2026\CLEN\paper\WORKING_CONTEXT.md trước và coi đó là source of truth cho workflow, trạng thái hiện tại, các quyết định đã chốt và bước tiếp theo. Sau đó mở các file liên quan mà WORKING_CONTEXT.md chỉ ra, đặc biệt là E:\FJCAI_2026\CLEN\paper\CLEN_VISOC_DRAFT.md nếu công việc đang ở giai đoạn soạn thảo nội dung.

Nguyên tắc bắt buộc:
- Viết ở draft trước, tôi duyệt xong mới đưa sang latex/main.tex.
- Giữ CLEN ở 128×128; baseline pretrained giữ native/original config nếu tôi không yêu cầu đổi protocol.
- Không tự bịa số liệu, citation hoặc kết quả mới.
- Khi viết nội dung NCKH, chọn skill theo đúng workflow đã lưu trong WORKING_CONTEXT.md:
  - logic học thuật / phân tích kết quả / discussion / conclusion → scientific-thinking-scholar-evaluation
  - polish câu chữ / văn phong journal → article-writing
  - related work / citation support / research gap → scientific-thinking-literature-review

Trước khi viết, hãy:
1. tóm tắt ngắn trạng thái hiện tại của paper theo WORKING_CONTEXT.md,
2. nêu những phần nào đã xong, phần nào đang dở hoặc cần ưu tiên,
3. xác định bạn sẽ tiếp tục từ đâu hoặc sẽ quay lại chỉnh phần nào nếu workflow hiện tại yêu cầu,
4. nói rõ skill nào là phù hợp nhất cho tác vụ tiếp theo và vì sao.
```

Prompt này được viết để dùng lại cho các session chat sau; nếu trạng thái paper thay đổi, cần cập nhật lại prompt này cùng với phần workflow tương ứng.

---

### Kết thúc cập nhật hiện tại

Trạng thái trên phản ánh những gì đã làm đến thời điểm hiện tại của session.

### Cần nhớ khi compile

Nếu xuất hiện lỗi LaTeX mới sau chỉnh sửa bảng hoặc text, luôn đọc log để xác định chính xác ký tự/cú pháp gây lỗi trước khi sửa tiếp; không đoán mò nguyên nhân.

### Quy tắc cuối cùng

Bất kỳ thay đổi nào ảnh hưởng đến nội dung học thuật, citation hoặc hyperparameter đều phải ưu tiên tính trung thực hơn tốc độ hoàn thành.

### Section 6 đã được chèn hình nào?

- `Custom_Hybrid_Architecture.jpg`

### Section 5 đã được chèn hình nào?

- `overview_2_stage_data_colections.png`
- `dataset_disttributions.png`

### Section 4 đã được chèn hình nào?

- `Overview_pipeline.png`
- `Clahe_comparison.png`

### Lưu ý về `main.tex`

Mọi thay đổi trong `paper/latex/main.tex` do người dùng hoặc formatter/linter thực hiện đều phải được tôn trọng như trạng thái hiện hành, không tự rollback nếu chưa có yêu cầu rõ từ người dùng.

### Ghi chú cuối

Nếu người dùng yêu cầu “cập nhật lại tất cả các file md liên quan”, hiểu theo nghĩa thực tế là:

- `WORKING_CONTEXT.md`
- `CLEN_VISOC_MAIN_FORMAT.md` (nếu outline/role thay đổi)
- `CITATION_TRACKING.md` (nếu mapping citation thay đổi)

Không sửa lan sang các file pointer như `README.md` nếu không cần thiết.

---

### Kết thúc session này

Thông tin trên là mốc trạng thái mới nhất cần ưu tiên khi tiếp tục project paper CLEN ở session tiếp theo.
