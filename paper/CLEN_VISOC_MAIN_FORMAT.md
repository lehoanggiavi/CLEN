# Khung format bài báo CLEN theo định dạng ViSocE

> **Tài liệu tham khảo phụ (không phải nguồn chuẩn).** File này là *khung nội dung/dàn ý chi tiết từng mục* để hỗ trợ khi viết các section mới. Nguồn chuẩn cho workflow, trạng thái, format và số liệu vẫn là `WORKING_CONTEXT.md`; nếu có mâu thuẫn, ưu tiên `WORKING_CONTEXT.md`.

**Mục tiêu:** Xây dựng lại bài báo CLEN dựa trên nội dung gốc từ `paper/old_versions/main.pdf`, nhưng tổ chức lại theo logic format của bài ViSocE đã phân tích trong `VISOC_FORMAT_ANALYSIS.md`.

**Lưu ý quan trọng:** Đây là file **khung format và kế hoạch viết từng phần**, chưa phải bản thảo hoàn chỉnh. Khi viết bản chính, chỉ dùng số liệu đã có trong bài CLEN gốc hoặc số liệu thực nghiệm thật.

---

## 0. Nguyên tắc áp dụng format ViSocE cho bài CLEN

### 0.1. Layout tổng thể

Áp dụng đúng các đặc điểm format của ViSocE:

- Toàn bài **1 cột**, không dùng IEEE 2 cột.
- Khổ A4.
- Body text khoảng **10pt**.
- Line spacing khoảng **12pt**.
- Vùng chữ hẹp, khoảng **131mm**.
- Lề theo ViSocE: inner/trái khoảng **44mm**, outer/phải khoảng **35mm**.
- Trang đầu gồm title, authors, affiliation, email, abstract, keywords.
- Section chính đánh số `1`, `2`, `3`, ...
- Các section đầu có thể dùng subsection dạng chữ cái `A.`, `B.`, `C.`.
- Các section kỹ thuật dùng numbering thập phân: `4.1`, `4.2`, `4.3.1`, ...
- Bảng/hình đánh số dạng `Bảng 1`, `Hình 1`.
- Tài liệu tham khảo dạng numbered `[1]`, `[2]`, ...

### 0.2. Nguyên tắc nội dung

- Giữ kết quả đã có trong bài CLEN gốc.
- Có thể đổi cách trình bày, tách section, thêm phần lý thuyết/biện chứng để hợp format ViSocE.
- Không thêm số liệu ablation, per-class metric, hardware benchmark nếu chưa chạy thật.
- Nếu cần bảng/hình mà chưa có, ghi rõ `CẦN BỔ SUNG` thay vì tự tạo số liệu.
- Viết theo phong cách ViSocE: mỗi phần cần có mục tiêu, lý do thiết kế, bảng/hình minh họa, sau đó phân tích ý nghĩa.

---

## 1. Front matter

### 1.1. Tiêu đề đề xuất

```text
Custom Lightweight Emotion Net – CLEN: Một kiến trúc mạng nơ-ron lai tùy chỉnh cho nhận dạng cảm xúc khuôn mặt thời gian thực
```

Có thể rút gọn nếu tiêu đề quá dài:

```text
CLEN: Kiến trúc mạng nơ-ron lai nhẹ cho nhận dạng cảm xúc khuôn mặt thời gian thực
```

### 1.2. Tác giả và affiliation

Dùng format ViSocE:

```text
Lê Hoàng Gia Vĩ¹*, Hoàng Nguyễn Vũ¹, Nguyễn Ngọc Quỳnh Anh¹,
Hoàng Văn Quý², Bùi Danh Hưởng¹

¹Khoa Công nghệ Thông tin, Trường Đại học Công nghệ Thành phố Hồ Chí Minh, Việt Nam.
²Trường Đại học Nông Lâm Bắc Giang, Việt Nam.

*Corresponding author(s). E-mail(s): lehoanggiavi21082004@gmail.com;
Contributing authors: hoangvu26104@gmail.com; quynhanhnguyenngoc081@gmail.com;
quyhv@bafu.edu.vn; bd.huong@hutech.edu.vn;
```

> Cần kiểm tra lại affiliation chính xác của từng tác giả trước khi xuất bản.

### 1.3. Abstract format

Abstract viết **một đoạn liên tục**, không chia bullet, theo trình tự:

1. Nêu bối cảnh FER và nhu cầu realtime.
2. Nêu hạn chế của các mô hình hiện tại: hoặc quá nặng, hoặc chỉ đánh giá trên ảnh cropped, hoặc chưa xét pipeline end-to-end.
3. Giới thiệu CLEN.
4. Nêu điểm chính của kiến trúc: CNN + Transformer/MobileViT-inspired + Focal Loss.
5. Nêu dataset nội bộ và kết quả chính.
6. Nêu kết quả tổng quát hóa trên FER-2013, RAF-DB, AffectNet.
7. Kết luận ý nghĩa ứng dụng.

Các số liệu được phép dùng từ kết quả CLEN đã chạy lại:

- Accuracy nội bộ: **94.70%**.
- Precision: **94.68%**.
- Recall: **94.73%**.
- F1-score: **94.68%**.
- FER-2013: **0.67**.
- RAF-DB: **0.81**.
- AffectNet: **0.70**.
- FPS: **22.33 FPS**.
- Inference time: **67.13 ms**.
- System latency: **89.61 ms**.

### 1.4. Keywords

```text
Keywords: Nhận dạng cảm xúc khuôn mặt, Facial Expression Recognition (FER), thị giác máy tính, Deep Learning, MobileViT, CNN-Transformer, Focal Loss, YOLOv11, thời gian thực
```

---

# 1 Giới thiệu

## Vai trò theo format ViSocE

Section 1 phải làm 4 việc:

1. Mở bối cảnh rộng.
2. Nêu vấn đề/khoảng trống.
3. Giới thiệu hướng tiếp cận đề xuất.
4. Liệt kê đóng góp chính.

## Cấu trúc đề xuất

```text
1 Giới thiệu

<Đoạn 1: Bối cảnh FER và ứng dụng>
<Đoạn 2: Hạn chế của handcrafted features và deep CNN truyền thống>
<Đoạn 3: Hạn chế của benchmark cropped-face và nhu cầu pipeline realtime>
<Đoạn 4: Vấn đề nhẹ-hóa mô hình và cân bằng accuracy/FPS>

A. Vấn đề của các mô hình FER hiện tại trong triển khai thời gian thực
B. Phương pháp luận đề xuất: kiến trúc lai nhẹ CLEN
C. Các đóng góp chính
```

## 1.A. Vấn đề của các mô hình FER hiện tại trong triển khai thời gian thực

Nội dung nên viết:

- Các mô hình FER thường đạt kết quả tốt trên dữ liệu đã crop/căn chỉnh.
- Khi triển khai thực tế, pipeline phải gồm phát hiện mặt + tiền xử lý + phân loại.
- Mô hình nặng có thể chậm; mô hình nhẹ có thể giảm độ chính xác.
- Các cảm xúc có biểu hiện gần nhau như happy/neutral/sad hoặc fear/surprise dễ bị nhầm.

Mục tiêu của subsection này là tạo khoảng trống nghiên cứu tương tự cách ViSocE nêu “bộ dữ liệu phẳng/đơn nhãn”.

## 1.B. Phương pháp luận đề xuất: kiến trúc lai nhẹ CLEN

Nội dung nên viết:

- CLEN được thiết kế dựa trên ý tưởng MobileViT.
- CNN dùng để trích xuất đặc trưng cục bộ.
- Transformer/attention dùng để nắm quan hệ toàn cục giữa các vùng mặt.
- YOLOv11 dùng ở bước phát hiện/crop khuôn mặt trong pipeline.
- Focal Loss dùng để giảm ảnh hưởng mất cân bằng dữ liệu.

Không nên tuyên bố “vượt trội toàn diện” nếu bảng vẫn có YOLOv11 accuracy cao hơn CLEN; đồng thời cần nêu rõ YOLOv11 được giữ theo tập validation vì hiện không có kết quả trên tập test. Nên viết:

```text
CLEN đạt cân bằng tốt hơn giữa Precision, Recall, F1-score và khả năng triển khai realtime; YOLOv11 được xem như mốc tham chiếu validation thay vì đối chứng test-set trực tiếp.
```

## 1.C. Các đóng góp chính

Format giống ViSocE: danh sách đánh số, mỗi mục có tiêu đề ngắn.

Đề xuất:

1. **Xây dựng bộ dữ liệu FER nội bộ trong điều kiện gần thực tế:** gồm 22.504 ảnh, 8 lớp cảm xúc.
2. **Đề xuất kiến trúc CLEN nhẹ:** kết hợp CNN cục bộ và Transformer toàn cục.
3. **Tối ưu huấn luyện với Categorical Focal Loss:** phù hợp dữ liệu mất cân bằng.
4. **Đánh giá trên cả dataset nội bộ và benchmark công khai:** FER-2013, RAF-DB, AffectNet.
5. **Phân tích khả năng triển khai thời gian thực:** FPS, inference time, latency trên RTX 3050.

---

# 2 Các nghiên cứu liên quan

## Vai trò theo format ViSocE

Section 2 cần tổng hợp prior work, chia nhóm và kết thúc bằng khoảng trống nghiên cứu.

## Cấu trúc đề xuất

```text
2 Các nghiên cứu liên quan

A. Các bộ dữ liệu FER phổ biến
B. Mô hình học sâu cho nhận dạng cảm xúc khuôn mặt
C. Phát hiện khuôn mặt và pipeline FER thời gian thực
D. Tổng kết và khoảng trống nghiên cứu
```

## 2.A. Các bộ dữ liệu FER phổ biến

Nội dung nên có:

- FER-2013.
- RAF-DB.
- AffectNet.
- Điểm mạnh/yếu của từng dataset.
- Nhấn mạnh nhiều dataset dùng ảnh cropped/aligned, chưa phản ánh đầy đủ pipeline deployment.

Có thể thêm bảng theo kiểu ViSocE:

**Bảng 1 đề xuất:** So sánh các bộ dữ liệu FER.

| Dataset | Số lớp | Quy mô | Đặc điểm | Hạn chế |
|---|---:|---:|---|---|
| FER-2013 | 7 | 35.887 | grayscale, 48×48 | nhiễu, độ phân giải thấp |
| RAF-DB | 7/compound | ~29k | crowdsourcing đáng tin cậy | vẫn thiên về ảnh benchmark |
| AffectNet | 8+ | lớn | đa dạng, in-the-wild | mất cân bằng mạnh |
| Dataset nội bộ CLEN | 8 | 22.504 | RGB, gần ứng dụng thực tế | chưa công bố rộng rãi |

> Nếu không muốn thêm bảng mới, có thể viết dạng đoạn văn; tuy nhiên ViSocE thường dùng bảng sớm để chứng minh gap.

## 2.B. Mô hình học sâu cho FER

Nội dung nên có:

- Mini-Xception.
- EfficientNet-B0.
- MobileViT/LiteFER.
- CNN attention models.
- Transformer hoặc hybrid CNN-Transformer.

Cách viết theo ViSocE:

- Không chỉ liệt kê mô hình.
- Mỗi nhóm cần nêu: ưu điểm, hạn chế, liên quan đến CLEN.

## 2.C. Phát hiện khuôn mặt và pipeline FER thời gian thực

Nội dung nên có:

- YOLOv5/v7/v8/v11 dùng cho detection.
- Vai trò của detector trong pipeline FER.
- Vì sao chỉ đánh giá classifier trên ảnh crop là chưa đủ.
- Nêu khoảng trống: ít nghiên cứu đánh giá detector mới + classifier nhẹ trong pipeline FER realtime.

## 2.D. Tổng kết và khoảng trống nghiên cứu

Kết lại bằng 3 gap:

1. Thiếu mô hình nhẹ nhưng vẫn đủ chính xác cho FER realtime.
2. Nhiều nghiên cứu chưa đánh giá pipeline end-to-end.
3. Dữ liệu thực tế có mất cân bằng và biểu cảm mơ hồ, cần loss/thiết kế phù hợp.

---

# 3 Cơ sở lý thuyết và tiền đề mô hình hóa

## Vai trò theo format ViSocE

Section 3 là phần **biện chứng thiết kế**, giúp bài có nền tảng lý thuyết thay vì chỉ mô tả kỹ thuật.

## Cấu trúc đề xuất

```text
3 Cơ sở lý thuyết và tiền đề mô hình hóa

A. Không gian cảm xúc cơ bản của Ekman
B. Đặc trưng cục bộ và toàn cục trong biểu cảm khuôn mặt
C. Kiến trúc lai CNN-Transformer cho FER
D. Focal Loss và bài toán mất cân bằng dữ liệu
```

## 3.A. Không gian cảm xúc cơ bản của Ekman

Nội dung:

- Giải thích 6 cảm xúc cơ bản của Ekman.
- CLEN dùng 7 cảm xúc chuẩn + neutral/unknown theo bài gốc.
- Lớp `unknown` dùng để gom biểu cảm phức tạp/khó xác định.

Không nên viết quá dài; khoảng 3–4 đoạn là đủ.

## 3.B. Đặc trưng cục bộ và toàn cục trong biểu cảm khuôn mặt

Nội dung:

- Cảm xúc thể hiện qua mắt, miệng, lông mày, nếp nhăn.
- Một số cảm xúc cần quan sát quan hệ giữa nhiều vùng mặt.
- CNN tốt ở local texture, nhưng hạn chế long-range dependency.

## 3.C. Kiến trúc lai CNN-Transformer cho FER

Nội dung:

- MobileViT kết hợp convolution và Transformer.
- CLEN kế thừa ý tưởng này nhưng tùy chỉnh cho FER.
- Biện chứng vì sao không dùng transfer learning thuần túy.

## 3.D. Focal Loss và bài toán mất cân bằng dữ liệu

Nội dung:

- Dataset có lớp neutral lớn hơn các lớp khác.
- Cross-Entropy có thể thiên về lớp đa số.
- Categorical Focal Loss tập trung vào mẫu khó.
- Nêu công thức nếu cần:

```text
FL(pt) = -α(1 - pt)^γ log(pt)
```

---

# 4 Hệ thống phương pháp CLEN

## Vai trò theo format ViSocE

Trong ViSocE, Section 4 là phần mô tả hệ thống quy tắc cốt lõi. Với CLEN, Section 4 nên là phần mô tả **pipeline/phương pháp tổng thể**, chưa đi sâu vào kiến trúc chi tiết.

## Cấu trúc đề xuất

```text
4 Hệ thống phương pháp CLEN

4.1 Tổng quan pipeline nhận dạng cảm xúc khuôn mặt
4.2 Không gian nhãn và bài toán phân loại
4.3 Phát hiện và chuẩn hóa khuôn mặt
4.4 Chiến lược tiền xử lý ảnh
4.5 Cơ chế huấn luyện với Focal Loss
4.6 Quy trình suy luận thời gian thực
```

## 4.1 Tổng quan pipeline nhận dạng cảm xúc khuôn mặt

Nội dung:

- Input: ảnh/video frame RGB.
- YOLOv11 phát hiện khuôn mặt.
- Crop + resize/padding.
- CLAHE + normalize.
- CLEN classifier.
- Output: 8 lớp cảm xúc.

**Hình 1 đề xuất:** Quy trình thu thập dữ liệu, tiền xử lý và phân loại cảm xúc.  
Có thể dùng hình gốc `Pipline.jpg`.

## 4.2 Không gian nhãn và bài toán phân loại

Nội dung:

- 8 nhãn: angry, disgust, fear, happy, neutral, sad, surprise, unknown.
- Nêu vì sao có unknown.
- Bài toán là single-label multi-class classification.
- Output dùng Softmax.

## 4.3 Phát hiện và chuẩn hóa khuôn mặt

Nội dung:

- Dùng YOLOv11 để detect/crop.
- Resize + padding về 224×224.
- Giữ tỷ lệ để tránh méo mặt.

## 4.4 Chiến lược tiền xử lý ảnh

Nội dung:

- CLAHE.
- Normalize [0,1].
- On-the-fly data augmentation.
- Chỉ mô tả các kỹ thuật đã có trong bài gốc.

## 4.5 Cơ chế huấn luyện với Focal Loss

Nội dung:

- Categorical Focal Loss.
- γ = 2.0.
- α = 0.25.
- Tập trung mẫu khó, giảm ảnh hưởng lớp dễ/lớp lớn.

## 4.6 Quy trình suy luận thời gian thực

Nội dung:

- Frame → detect → crop → classify → label/probability.
- Nhấn mạnh latency <100ms từ bài gốc.

---

# 5 Quy trình xây dựng dữ liệu

## Vai trò theo format ViSocE

Section 5 của ViSocE mô tả dữ liệu rất kỹ. Với CLEN, phần này nên tách khỏi phần phương pháp để dataset rõ ràng hơn.

## Cấu trúc đề xuất

```text
5 Quy trình Xây dựng Dữ liệu

5.1 Thu thập dữ liệu hai giai đoạn
5.2 Gán nhãn và kiểm tra chất lượng
5.3 Tiền xử lý dữ liệu ảnh
5.4 Thống kê phân bố dữ liệu
```

## 5.1 Thu thập dữ liệu hai giai đoạn

Nội dung từ bài gốc:

- Giai đoạn 1: trẻ mầm non tại trung tâm giáo dục ở Đồng Nai.
- Cảm xúc ban đầu: vui, buồn, sợ hãi, trung tính.
- Khó khăn: chuyển động, biểu cảm nhanh, hợp tác hạn chế.
- Giai đoạn 2: mở rộng angry, disgust, surprise, unknown.
- Nguồn: TikTok, YouTube, Netflix.

Cần viết cẩn trọng phần ethics/bảo mật, không phóng đại.

## 5.2 Gán nhãn và kiểm tra chất lượng

Nội dung:

- Gán nhãn thủ công.
- Dựa trên Ekman và các dataset chuẩn.
- Có lớp unknown.
- Nếu không có số liệu inter-annotator agreement thật thì **không đưa Fleiss' Kappa**.

## 5.3 Tiền xử lý dữ liệu ảnh

Nội dung:

- YOLOv11 crop face.
- Resize/padding 224×224.
- CLAHE.
- Normalize [0,1].
- Augmentation.

## 5.4 Thống kê phân bố dữ liệu

**Bảng 1 bắt buộc:** Thống kê train/val/test.

Dữ liệu từ bài gốc:

| Cảm xúc | Train | Val | Test | Tổng |
|---|---:|---:|---:|---:|
| angry | 1549 | 309 | 208 | 2066 |
| disgust | 1125 | 225 | 150 | 1500 |
| fear | 1455 | 291 | 194 | 1940 |
| happy | 1615 | 323 | 216 | 2154 |
| neutral | 6912 | 1382 | 922 | 9216 |
| sad | 1509 | 301 | 203 | 2013 |
| surprise | 1523 | 304 | 204 | 2031 |
| unknown | 1188 | 237 | 159 | 1584 |
| Tổng | 16876 | 3372 | 2256 | 22504 |

Sau bảng cần phân tích:

- Neutral chiếm tỷ lệ lớn nhất.
- Các lớp khác tương đối cân bằng hơn.
- Mất cân bằng này là lý do dùng Focal Loss.

---

# 6 Kiến trúc mô hình đề xuất

## Vai trò theo format ViSocE

Section 6 nên giữ vai trò mô tả **kiến trúc và cấu hình huấn luyện của riêng mô hình CLEN**. Với bài báo này, đây là phần chi tiết hóa architecture, cơ chế tối ưu và các thiết lập huấn luyện cốt lõi của mô hình đề xuất, tách biệt với phần đánh giá thực nghiệm ở Section 7.

## Cấu trúc đề xuất

```text
6 Kiến trúc mô hình đề xuất

6.1 Tổng quan kiến trúc CLEN
6.2 Hàm mất mát Categorical Focal Loss trong huấn luyện CLEN
6.3 Thiết lập huấn luyện
```

## 6.1 Tổng quan kiến trúc CLEN

Nội dung:

- CLEN là kiến trúc lai nhẹ lấy cảm hứng từ MobileViT.
- Input 128×128 RGB trong thiết lập mô hình hiện tại.
- Trình bày toàn bộ luồng kiến trúc trong cùng một mục tổng quan, không tách rời thành các mục riêng cho Backbone, Hybrid Transformer, Neck hay Head.
- Trong phần mô tả cần giải thích rõ các khối chính của mô hình theo đúng thứ tự xử lý đặc trưng.
- Stages đầu sử dụng Inverted Residual Blocks và Depthwise Separable Convolution để học đặc trưng cục bộ như cạnh, góc và texture với chi phí tính toán thấp.
- Các stages sau tích hợp Hybrid Transformer Blocks để mô hình hóa quan hệ toàn cục giữa các vùng khuôn mặt, hỗ trợ phân biệt các biểu cảm có mức độ tương đồng cao.
- Phần cuối sử dụng Global Average Pooling thay cho Flatten để giảm số lượng tham số và hạn chế overfitting.
- Head phân loại gồm Dropout 0.4, lớp Dense với số chiều đầu ra bằng số lớp cảm xúc và hàm Softmax để tạo phân phối xác suất cuối cùng.
- Cách trình bày nên nhấn mạnh đây là một kiến trúc thống nhất, trong đó các khối tích chập, attention và phân loại phối hợp thành một luồng suy diễn liên tục thay vì là các module rời rạc.

**Hình 2 đề xuất:** Sơ đồ kiến trúc CLEN.  
Dùng hình `Custom_Hybrid_Architecture.jpg`.

Lưu ý:

- Không thêm số heads, sequence length hoặc các siêu tham số vi mô nếu không có trong bài gốc.
- Phần này nên ưu tiên mô tả logic kiến trúc và vai trò của từng khối hơn là liệt kê kiểu tài liệu kỹ thuật.

## 6.2 Hàm mất mát Categorical Focal Loss trong huấn luyện CLEN

Nội dung:

- Không lặp lại phần lý thuyết nền và động cơ tổng quát của Focal Loss đã trình bày ở mục 3D.
- Chỉ nhắc ngắn rằng CLEN sử dụng Categorical Focal Loss trong quá trình huấn luyện để xử lý mất cân bằng lớp.
- Có thể đưa lại công thức ở mức thực thi nếu cần liên kết trực tiếp với cấu hình huấn luyện.
- Làm rõ đây là biến thể được áp dụng cho bài toán đa lớp của CLEN.
- Ghi rõ tham số sử dụng trong thực nghiệm: $\gamma = 2.0$, $\alpha = 0.25$.
- Nhấn mạnh vai trò của hàm mất mát này trong bối cảnh huấn luyện cụ thể của CLEN, thay vì giải thích lại toàn bộ nền tảng lý thuyết.

## 6.3 Thiết lập huấn luyện

Nội dung:

- Trình bày **cấu hình huấn luyện của riêng mô hình CLEN**, không trộn vào mô tả kiến trúc ở 6.1 và cũng không mở rộng sang protocol đánh giá của toàn bộ Section 7.
- Optimizer, learning rate, batch size, epoch chỉ được đưa khi đã có trong notebook/bài gốc hoặc đã được người dùng xác nhận.
- Có thể mở rộng bảng bằng các tham số huấn luyện thực tế như gradient clipping, L2 regularization, augmentation, EarlyStopping, ReduceLROnPlateau và checkpoint monitor nếu đã xác minh được từ notebook active.
- Không đưa các chi tiết kiến trúc thấp tầng như số filters, số attention heads hay dropout từng khối vào bảng nếu người dùng không muốn trộn architecture với training setup.
- Nên trình bày bằng bảng để người đọc theo dõi nhanh.
- Phần này chỉ trả lời câu hỏi CLEN được huấn luyện như thế nào; còn cách tổ chức đối sánh, nhóm baseline, metric và môi trường đánh giá nên để ở 7.1.

**Bảng 2 đề xuất:** Cấu hình huấn luyện.

| Tham số | Giá trị |
|---|---|
| Input size | 128×128 |
| Input channels | RGB (3 channels) |
| Number of output classes | 8 |
| Epoch | 100 |
| Batch size | 32 |
| Optimizer | Adam |
| Learning rate | 5×10⁻⁴ |
| Gradient clipping | clipnorm = 1.0 |
| Loss | Categorical Focal Loss |
| γ | 2.0 |
| α | 0.25 |
| L2 regularization | 0.0004 |

Phần diễn giải sau bảng nên làm rõ rằng đây là cấu hình huấn luyện của CLEN ở tầng thực nghiệm, nhấn mạnh sự phối hợp giữa optimizer, loss, regularization và cơ chế kiểm soát hội tụ, nhưng không lặp lại phần lý thuyết nền của Focal Loss đã trình bày ở mục 3D.

Chỉ đưa tham số đã được xác minh.

## 7 Thực nghiệm và đánh giá

## Vai trò theo format ViSocE

Đây là section chính để báo cáo **thiết lập đánh giá, kết quả thực nghiệm và phần thảo luận**. Section 7 không lặp lại cấu hình huấn luyện riêng của CLEN đã nêu ở 6.3, mà tập trung vào cách mô hình được đối sánh với các baseline, các chỉ số đánh giá, kết quả trên từng tập dữ liệu và ý nghĩa của các phát hiện thực nghiệm. Không chia thành ablation giả nếu chưa có kết quả thật.

## Cấu trúc đề xuất

```text
7 Thực nghiệm và Đánh giá

7.1 Thiết lập thực nghiệm
7.2 Kết quả trên bộ dữ liệu nội bộ, bao gồm phân tích ma trận nhầm lẫn
7.3 Đánh giá khả năng tổng quát hóa trên FER-2013, RAF-DB và AffectNet
7.4 Hiệu năng thời gian thực
7.5 Thảo luận
```

## 7.1 Thiết lập thực nghiệm

Nội dung:

- Chia logic trình bày thành ba ý: (i) dữ liệu và tỉ lệ chia tập; (ii) các mô hình đối sánh và chỉ số đánh giá; (iii) môi trường thực nghiệm và nguyên tắc tổ chức đối sánh.
- Dataset split 75/15/10.
- Các mô hình so sánh: YOLOv11, EfficientNet-B0, MobileNetV2, Mini-Xception và CLEN.
- Nêu rõ nhóm mô hình được chọn để đại diện cho các hướng tiếp cận tiêu biểu trong bài toán phân loại ảnh và nhận dạng cảm xúc khuôn mặt.
- Metric: Precision, Recall, F1-score, Accuracy.
- Hardware: Intel Core i5-11400H, NVIDIA RTX 3050, 8GB RAM.
- Cần làm rõ rằng CLEN được giữ ở cấu hình 128×128 theo thiết lập thực nghiệm hiện tại, trong khi các baseline được giữ theo cấu hình nguyên bản tương ứng; vì vậy đây là đối sánh theo cấu hình vận hành thực dụng, không phải phép kiểm soát tuyệt đối với đầu vào đồng nhất.
- Nếu viết thành đoạn văn trong draft/main, cần bảo đảm 7.1 chỉ trả lời mô hình nào được đánh giá, trên dữ liệu nào, với chỉ số nào và trong điều kiện phần cứng nào; không đưa trước diễn giải kết quả của từng mô hình.

## 7.2 Kết quả trên bộ dữ liệu nội bộ

**Bảng 3 bắt buộc:** So sánh YOLOv11 / EfficientNet-B0 / MobileNetV2 / Mini-Xception / CLEN.

| Mô hình | Precision (%) | Recall (%) | F1-score (%) | Accuracy (%) |
|---|---:|---:|---:|---:|
| YOLOv11 | 85.01 | 85.56 | 85.27 | 95.58 |
| EfficientNet-B0 | 85.59 | 88.59 | 87.41 | 86.92 |
| MobileNetV2 | 87.10 | 86.52 | 85.77 | 86.52 |
| Mini-Xception | 88.54 | 87.72 | 87.72 | 87.72 |
| CLEN | 94.68 | 94.73 | 94.68 | 94.70 |

Cách diễn giải phải cẩn thận:

- CLEN tốt nhất về Precision, Recall và F1-score trong nhóm mô hình đang đối sánh.
- YOLOv11 có Accuracy cao hơn CLEN theo bảng gốc, nhưng YOLOv11 được giữ theo tập validation vì hiện không có tập test; vì vậy không viết “CLEN vượt trội toàn diện” và không xem YOLOv11 như đối chứng test-set trực tiếp.
- Nên nhấn mạnh rằng CLEN đạt sự cân bằng tốt hơn giữa Precision, Recall và F1-score trên bộ dữ liệu nội bộ.
- MobileNetV2 và Mini-Xception có thể được dùng như hai đối chứng lightweight bổ sung để làm rõ thêm vị trí của CLEN so với các kiến trúc nhẹ phổ biến.
- Phân tích ma trận nhầm lẫn nên đặt ngay trong 7.2 để bổ trợ cho Bảng 3, không tách thành mục riêng.
- Nếu cần phân tích sâu hơn ở cấp độ tổng hợp, ưu tiên thảo luận ở 7.5 thay vì đưa quá nhiều diễn giải dài vào ngay sau bảng.

Lưu ý: nếu sau này cập nhật thêm chỉ số thời gian suy luận hoặc số tham số cho MobileNetV2 và Mini-Xception, nên cân nhắc tách thêm một bảng phụ hoặc bổ sung trong 7.5 thay vì làm bảng 7.2 quá rộng.

## 7.3 Đánh giá khả năng tổng quát hóa

**Bảng 4 bắt buộc:** FER-2013 / RAF-DB / AffectNet.

Dữ liệu lấy từ bài gốc:

- FER-2013: CLEN = 0.67.
- RAF-DB: CLEN = 0.81.
- AffectNet: CLEN = 0.70.

Có thể gom thành một bảng lớn hoặc chia 3 bảng nhỏ. Theo ViSocE, bảng lớn là chấp nhận được nếu không quá rộng.

### Phân tích ma trận nhầm lẫn trong 7.2

Ma trận nhầm lẫn không tách thành một mục 7.x riêng, mà được tích hợp sau phần phân tích Bảng 3 để giải thích hành vi phân loại trên từng lớp.

Nội dung:

- Nhận xét đường chéo chính của CLEN.
- Nhận xét các nhóm lớp dễ nhầm: neutral, happy, sad và unknown.
- Có thể nêu số lượng lỗi cụ thể vì người dùng đã cung cấp ma trận nhầm lẫn cho CLEN, YOLOv11, EfficientNet-B0, MobileNetV2 và Mini-Xception.
- Khi nhắc YOLOv11, cần ghi rõ đây là mốc validation do không có tập test tương ứng.

## 7.4 Hiệu năng thời gian thực

Nội dung:

- FPS = 22.33.
- Inference time = 67.13 ms.
- System latency = 89.61 ms.
- Hardware test cụ thể.

## 7.5 Thảo luận

Nội dung:

- Vì sao CLEN cân bằng tốt giữa độ chính xác và chi phí tính toán.
- Nhấn mạnh đóng góp của pipeline end-to-end.
- Hạn chế: dataset nội bộ chưa công bố rộng rãi, cần mở rộng đánh giá trong tương lai.

---

# 8 Kết luận

## Vai trò theo format ViSocE

Section kết luận cần ngắn, rõ đóng góp, không lặp lại toàn bộ abstract.

## Nội dung nên có

- Nhắc lại mục tiêu nghiên cứu.
- Tóm tắt đóng góp của CLEN.
- Nhấn mạnh hiệu năng trên dữ liệu nội bộ, khả năng tổng quát hóa và hiệu năng thời gian thực.
- Nêu hướng phát triển tương lai.

---

# 9 Tài liệu

- Giữ numbered references.
- Citation numbering phải bám `CITATION_TRACKING.md`.
- Không đổi numbering các citation kế thừa từ paper gốc.

---

## Ghi chú chiến lược viết

1. **Section 3** = cơ sở lý thuyết / tiền đề mô hình hóa.
2. **Section 4** = phương pháp tổng thể / pipeline.
3. **Section 5** = xây dựng dữ liệu.
4. **Section 6** = kiến trúc và huấn luyện mô hình.
5. **Section 7** = kết quả và đánh giá.

Phần Focal Loss vì vậy có thể xuất hiện ở cả Section 3 và Section 6, nhưng vai trò khác nhau:

- **3D**: giải thích lý thuyết, động cơ và ý nghĩa của Focal Loss trong bối cảnh dữ liệu mất cân bằng.
- **6.2**: mô tả cách Categorical Focal Loss được áp dụng cụ thể trong quá trình huấn luyện CLEN với các tham số thực nghiệm tương ứng.

Điều này giúp tránh trùng lặp máy móc nhưng vẫn giữ được mạch logic giữa nền tảng lý thuyết và cấu hình triển khai thực tế.

---

## Mapping từ bài cũ sang ViSocE

| Paper cũ | ViSocE mới | Ghi chú |
|---|---|---|
| Giới thiệu + Motivation | Section 1 | Viết lại theo mạch bối cảnh → vấn đề → đề xuất → đóng góp |
| Related Work | Section 2 | Chia rõ dataset / model / pipeline / research gap |
| Theoretical basis rải rác | Section 3 | Gom nền tảng Ekman, local-global features, hybrid CNN-Transformer, Focal Loss |
| Pipeline tổng thể | Section 4 | Mô tả hệ thống và flow suy luận |
| Dataset construction | Section 5 | Tách riêng để tăng độ tường minh theo hướng journal |
| Model architecture + training | Section 6 | Giữ logic kiến trúc/hyperparameter rõ ràng |
| Results & discussion | Section 7 | Tách 7.1–7.5; ma trận nhầm lẫn được tích hợp vào 7.2 để tránh chia nhỏ kết quả nội bộ |
| Conclusion | Section 8 | Kết luận ngắn, rõ đóng góp |
| References | Section 9 | Giữ numbered references |
