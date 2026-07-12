# Citation Ledger CLEN — ViSocE

**Canonical workflow:** đọc `paper/WORKING_CONTEXT.md` trước. File này chỉ lưu chi tiết citation, không phải source of truth cho workflow.

**Nguồn citation gốc bắt buộc:** `paper/old_versions/FJCAI_2026_VIE_ver/main.tex` và `paper/old_versions/FJCAI_2026_VIE_ver/reference.bib`. Numbering `[1]`--`[39]` phải bám theo thứ tự xuất hiện của `\cite{...}` trong `main.tex` gốc tiếng Việt, không tự suy diễn lại từ bản tiếng Anh hoặc từ trí nhớ.

**Mục đích:** Theo dõi tất cả citation đã dùng trong bản viết mới, phân biệt rõ:
- Citation **kế thừa** từ paper CLEN gốc (giữ nguyên numbering [1]–[39]).
- Citation **mới bổ sung** (đánh số từ [40] trở đi).

Khi build danh mục Tài liệu, dùng file này làm checklist chi tiết.

---

## I. Citation kế thừa từ paper CLEN gốc

Numbering giữ nguyên đúng paper gốc.

| ID | Nội dung | Đã dùng ở | Trạng thái |
|---:|---|---|:---:|
| `[1]` | Sajjad et al. 2023 — Survey deep FER | 1 dẫn nhập | ✅ |
| `[2]` | Kopalidis et al. 2024 — Survey FER methods/benchmarks | 1 dẫn nhập, 1.A | ✅ |
| `[3]` | Chouhayebi et al. 2024 — HOG-HOF + VGG-LSTM | 1 dẫn nhập | ✅ |
| `[4]` | Minaee et al. 2021 — Deep-emotion attentional CNN | 1 dẫn nhập | ✅ |
| `[5]` | Georgescu et al. 2019 — Local learning + handcrafted | 1 dẫn nhập | ✅ |
| `[6]` | Arriaga et al. 2017 — Mini-Xception | 1 dẫn nhập | ✅ |
| `[7]` | Singh et al. 2022 — EfficientNet for FER | 1 dẫn nhập, 2.B, 3.C (draft) | ✅ |
| `[8]` | Yang et al. 2024 — LiteFER MobileViT | 2.B, 3.B, 3.C (draft), 7.5 (draft) | ✅ |
| `[9]` | Tutuianu et al. 2024 — Benchmarking deep FER | 1 dẫn nhập, 1.A | ✅ |
| `[10]` | Deshmukh et al. 2016 — Survey realtime FER | 1 dẫn nhập, 1.A | ✅ |
| `[11]` | Ultralytics docs — YOLO general | 1 dẫn nhập | ✅ |
| `[12]` | Ultralytics — YOLO11 docs | 1 dẫn nhập, 1.B, 4.1, 4.3, 5.3, 7.1 (draft/main), 7.5 (draft) | ✅ |
| `[13]` | Ultralytics — YOLO12 docs | 1 dẫn nhập | ✅ |
| `[14]` | Ogawa et al. 2025 — YOLO face detection | 1 dẫn nhập | ✅ |
| `[15]` | Noor et al. 2025 — YOLOv11 ASD detection | 1 dẫn nhập | ✅ |
| `[16]` | Vi 2025 — Repo CLEN | 1.B, 1.C | ✅ |
| `[17]` | Goodfellow et al. 2013 — FER-2013 | 2.A, 7.3, 7.5 (draft) | ✅ |
| `[18]` | Li, Deng, Du 2017 — RAF-DB CVPR | 2.A, 7.3, 7.5 (draft) | ✅ |
| `[19]` | Mollahosseini et al. 2017 — AffectNet | 2.A, 7.3, 7.5 (draft) | ✅ |
| `[20]` | Mehta, Rastegari 2022 — MobileViT | 1 dẫn nhập, 1.B, 2.B, 3.B, 3.C (draft), 6.1 (draft/main), 7.5 (draft) | ✅ |
| `[21]` | Wang, Zhang 2023 — ViT distillation FER | 2.B (draft) | ✅ |
| `[22]` | Alam et al. 2022 — EfficientNet transfer learning | 2.B, 3.C (draft) | ✅ |
| `[23]` | Ulandari et al. 2024 — Realtime YOLOv5 student emotion | 2.C (draft) | ✅ |
| `[24]` | Chan et al. 2024 — YOLOv7 face detection | 2.C (draft) | ✅ |
| `[25]` | Jayachitra et al. 2025 — YOLOv11 crowd safety | 2.C (draft) | ✅ |
| `[26]` | Ekman 1992 — Basic emotions | 3.A, 4.2 | ✅ |
| `[27]` | Al-Sabaawi et al. 2020 — Amended CNN + GAP | 6.1 (draft) | ✅ |
| `[28]` | Shan, Deng 2018 — RAF-DB IEEE TIP | 2.A, 7.3 | ✅ |
| `[29]` | Yen, Li 2022 — Discussions transfer learning emotion | 7.3 | ✅ |
| `[30]` | Li et al. 2018 — Patch-gated CNN occlusion FER | 2.B (draft), 7.3 | ✅ |
| `[31]` | Ngo, Yoon 2019 — FER static images | 7.3 | ✅ |
| `[32]` | Amin et al. 2017 — TouchyFeely Stanford | 7.3 | ✅ |
| `[33]` | Ma, Huang 2021 — FER attention mechanism | 2.B (draft), 7.3 | ✅ |
| `[34]` | Gursesli et al. 2024 — CLCM FER lightweight CNN | 2.B (draft), 7.3 | ✅ |
| `[35]` | Mozaffari et al. 2023 — FER deep neural network | 2.B (draft), 7.3 | ✅ |
| `[36]` | Xie et al. 2021 — ResNet attention deformable conv | 2.B (draft), 7.3 | ✅ |
| `[37]` | Raksarikorn, Kangkachit 2018 — Deep extreme inception | 2.B (draft), 7.3 | ✅ |
| `[38]` | Qutub, Atay 2023 — Deep learning FER | 7.3 | ✅ |
| `[39]` | Gomez-Sirvent et al. 2023 — Voting ResNet low-res FER | 2.B (draft), 7.3 | ✅ |

---

## II. Citation MỚI BỔ SUNG (cần soạn metadata khi build references)

Không có trong `reference.bib` gốc tiếng Việt. Đánh số bắt đầu từ `[40]`. Theo quyết định mới nhất của người dùng, giữ lại các citation `[40]`--`[43]` để bổ sung/làm dày hệ citation cho bản journal sau; khi chốt LaTeX cuối cùng cần bổ sung các entry này vào nguồn reference chính thức.

**Lưu ý lỗi key trong bản gốc:** `old_versions/FJCAI_2026_VIE_ver/main.tex` có `\cite{Chan2024face}` nhưng `reference.bib` gốc dùng key `chan2024face` (khác hoa/thường). Numbering gốc vẫn xem đây là mục `[24]`.

| ID | Nội dung | Đã dùng ở | Nguồn cần soạn |
|---:|---|---|---|
| `[40]` | CK+ — Lucey et al. 2010 | 2.A | "The Extended Cohn-Kanade Dataset (CK+): A complete dataset for action unit and emotion-specified expression," CVPRW 2010, pp. 94–101. |
| `[41]` | JAFFE — Lyons et al. 1998 | 2.A | "Coding facial expressions with Gabor wavelets," IEEE FG 1998, pp. 200–205. |
| `[42]` | SFEW — Dhall et al. 2011 | 2.A | "Static facial expression analysis in tough conditions: Data, evaluation protocol and benchmark," ICCV Workshops 2011, pp. 2106–2112. |
| `[43]` | ExpW — Zhang et al. 2017 | 2.A | "From facial expression recognition to interpersonal relation prediction," IJCV 126(5):550–569, 2018. (Bộ ExpW công bố cùng paper này) |

---

## III. Quy tắc sử dụng

### Trạng thái rà soát citation hiện tại

Đối chiếu với `old_versions/FJCAI_2026_VIE_ver/main.tex` cho thấy citation gốc có 39 mục, theo thứ tự `[1]`--`[39]`. Trong bản draft hiện tại, các citation thật sự xuất hiện trong nội dung đã bao phủ đủ `[1]`--`[43]`: `[23]`, `[24]`, `[25]` được dùng ở phần phát hiện khuôn mặt/pipeline YOLO trong Section 2.C, và `[27]` được dùng ở phần Global Average Pooling trong Section 6.1. Các ID `[40]`--`[43]` là citation mới bổ sung cho phần dataset trong bản journal, không nằm trong `reference.bib` gốc và cần được bổ sung vào nguồn reference chính thức khi chốt LaTeX cuối cùng.

1. **Khi viết phần mới, ưu tiên dùng lại citation đã có.**
   - Trước khi thêm `[44]+`, kiểm tra danh sách `[20]–[39]` còn nhiều ref kế thừa chưa dùng — có thể đã đủ cho 2.B, 2.C.

2. **Nếu phải thêm citation mới:**
   - Đánh số tiếp tục từ `[44]`.
   - Ghi metadata đầy đủ vào bảng II ngay khi dùng để khỏi quên.

3. **Không xáo trộn numbering của paper gốc** — giữ nguyên `[1]–[39]` để dễ đối chiếu cross-check khi review.

4. **Khi build mục `Tài liệu` cuối cùng:**
   - Lấy toàn bộ ref đã đánh dấu ✅ trong bảng I + II.
   - Sắp xếp theo thứ tự xuất hiện (numbered citations) hoặc tên tác giả (alphabetical) tùy style.
