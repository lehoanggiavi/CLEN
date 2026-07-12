# Custom Lightweight Emotion Net – CLEN: Một kiến trúc mạng nơ-ron lai tùy chỉnh cho nhận dạng cảm xúc khuôn mặt thời gian thực

Lê Hoàng Gia Vĩ\textsuperscript{1*}, Hoàng Nguyễn Vũ\textsuperscript{1}, Nguyễn Ngọc Quỳnh Anh\textsuperscript{1},  
Hoàng Văn Quý\textsuperscript{2}, Bùi Danh Hường\textsuperscript{1}

\textsuperscript{1}Khoa Công nghệ Thông tin, Trường Đại học Công nghệ Thành phố Hồ Chí Minh, Thành phố Hồ Chí Minh, Việt Nam.  
\textsuperscript{2}Trường Đại học Nông Lâm Bắc Giang, Việt Nam.

\*Corresponding author(s). E-mail(s): lehoanggiavi21082004@gmail.com;  
Contributing authors: hoangvu26104@gmail.com; quynhanhnguyenngoc081@gmail.com; quyhv@bafu.edu.vn; bd.huong@hutech.edu.vn;

## Abstract

Nhận dạng cảm xúc khuôn mặt (Facial Expression Recognition – FER) là một hướng nghiên cứu quan trọng trong thị giác máy tính, với nhiều ứng dụng trong giáo dục, chăm sóc sức khỏe, giám sát trạng thái người học và các hệ thống tương tác người–máy. Tuy nhiên, nhiều phương pháp FER hiện nay chủ yếu được đánh giá trên ảnh khuôn mặt đã được cắt sẵn hoặc căn chỉnh trước, trong khi các hệ thống triển khai thực tế cần xử lý toàn bộ pipeline bao gồm phát hiện khuôn mặt, tiền xử lý ảnh và phân loại cảm xúc theo thời gian thực. Bên cạnh đó, sự tương đồng về biểu hiện giữa một số trạng thái cảm xúc, điều kiện ánh sáng phức tạp và phân bố dữ liệu mất cân bằng vẫn là những thách thức đáng kể đối với các mô hình học sâu. Nhằm góp phần giải quyết các vấn đề trên, bài báo này đề xuất Custom Lightweight Emotion Net (CLEN), một kiến trúc mạng nơ-ron lai nhẹ được thiết kế dựa trên ý tưởng của MobileViT, kết hợp khả năng trích xuất đặc trưng cục bộ của mạng tích chập với khả năng mô hình hóa quan hệ toàn cục của cơ chế attention. Trong pipeline đề xuất, khuôn mặt được phát hiện bằng YOLOv11, sau đó được chuẩn hóa, tăng cường tương phản bằng CLAHE và đưa vào mô hình CLEN để phân loại tám trạng thái cảm xúc gồm angry, disgust, fear, happy, neutral, sad, surprise và unknown. Mô hình được huấn luyện với Categorical Focal Loss nhằm hỗ trợ quá trình học trong điều kiện dữ liệu có sự mất cân bằng giữa các lớp. Kết quả thực nghiệm trên bộ dữ liệu nội bộ gồm 22.504 ảnh cho thấy CLEN đạt Precision 94,68%, Recall 94,73%, F1-score 94,68% và Accuracy 94,70%, thể hiện khả năng cân bằng tốt giữa độ chính xác và độ ổn định của các chỉ số đánh giá. Khi đánh giá trên các bộ dữ liệu công khai, mô hình đạt Accuracy 0,67 trên FER-2013, 0,81 trên RAF-DB và 0,70 trên AffectNet. Ngoài ra, trong profile `Optimized realtime`, hệ thống đạt tốc độ hiển thị trung bình 29,99 FPS, inference time trung bình 19,74 ms và system latency trung bình 44,73 ms trên nền tảng phần cứng Intel Core i5-11400H, GPU NVIDIA RTX 3050 và 8GB RAM. Các kết quả này cho thấy CLEN là một hướng tiếp cận khả thi cho các ứng dụng nhận dạng cảm xúc khuôn mặt thời gian thực, đặc biệt trong các bối cảnh cần cân bằng giữa hiệu suất nhận dạng và chi phí tính toán.

**Keywords:** Nhận dạng cảm xúc khuôn mặt, Facial Expression Recognition (FER), thị giác máy tính, Deep Learning, MobileViT, CNN-Transformer, Categorical Focal Loss, YOLOv11, thời gian thực

---

## 1 Giới thiệu

Trong những năm gần đây, nhận dạng cảm xúc dựa trên thị giác máy tính đã trở thành một trong những hướng nghiên cứu quan trọng của lĩnh vực trí tuệ nhân tạo, với nhiều ứng dụng thực tiễn trong giáo dục, chăm sóc sức khỏe, hỗ trợ giảng dạy và các hệ thống tương tác người–máy [1], [2]. Khả năng tự động nhận biết trạng thái cảm xúc của con người thông qua biểu cảm khuôn mặt mở ra tiềm năng xây dựng các hệ thống thông minh có thể thấu hiểu và phản hồi phù hợp với người dùng, từ đó nâng cao chất lượng trải nghiệm và hiệu quả tương tác.

Các hệ thống nhận dạng cảm xúc truyền thống chủ yếu dựa trên các đặc trưng thủ công (handcrafted features) như LBP hay HOG. Tuy nhiên, các phương pháp này thường có độ chính xác hạn chế do khả năng biểu diễn kém và khó thích ứng với dữ liệu trong môi trường thực tế, nơi điều kiện ánh sáng, góc chụp và biểu cảm khuôn mặt biến đổi đa dạng [3], [4], [5]. Sự phát triển mạnh mẽ của học sâu đã thúc đẩy việc sử dụng các kiến trúc mạng tích chập (CNN) và các mô hình tối ưu kích thước như Mini-Xception [6], EfficientNet-B0 [7], hay các mô hình lai CNN–Transformer như MobileViT [20] cho bài toán nhận dạng cảm xúc khuôn mặt (Facial Expression Recognition – FER). Các mô hình này đã chứng minh được hiệu năng tốt trên các bộ dữ liệu chuẩn như FER-2013, RAF-DB và AffectNet.

Mặc dù vậy, phần lớn các nghiên cứu FER hiện nay đánh giá mô hình dựa trên những ảnh khuôn mặt đã được cắt sẵn hoặc căn chỉnh trước từ bộ dữ liệu, qua đó tập trung gần như toàn bộ vào bài toán phân loại cảm xúc mà chưa xét đến hiệu năng tổng thể của một pipeline hoàn chỉnh bao gồm cả bước phát hiện khuôn mặt [9], [2]. Điều này dẫn đến tình trạng nhiều mô hình đạt độ chính xác cao trong môi trường ngoại tuyến (offline) nhưng lại không bảo đảm được hiệu năng khi triển khai theo thời gian thực, nơi mà tốc độ suy luận, độ ổn định của bước phát hiện khuôn mặt và khả năng xử lý liên tục theo khung hình đóng vai trò quyết định. Một số công trình tuy chú trọng đến khả năng hoạt động thời gian thực [6], [10] nhưng vẫn còn thiếu những nghiên cứu so sánh chặt chẽ giữa các mô hình phân loại hiện đại, cũng như phân tích đầy đủ về tác động của chất lượng bộ phát hiện khuôn mặt lên hiệu năng end-to-end.

Bên cạnh đó, dòng mô hình YOLO được xem là một trong những lựa chọn hiệu quả cho các ứng dụng phát hiện đối tượng theo thời gian thực nhờ kiến trúc một bước (single-shot) tối ưu cho cả tốc độ và độ chính xác [11]. Các phiên bản mới như YOLOv11 [12] tiếp tục được cải tiến về backbone, neck và quy trình huấn luyện nhằm nâng cao độ chính xác và hiệu năng suy luận, trong khi YOLOv12 [13] được thiết kế theo hướng "attention-centric" để khai thác cơ chế attention mà vẫn giữ mục tiêu thời gian thực. Tuy nhiên, số lượng nghiên cứu đánh giá một cách hệ thống vai trò của các phiên bản YOLO đời mới khi được sử dụng làm bộ phát hiện khuôn mặt cho hệ thống FER end-to-end vẫn còn hạn chế [14], [15]. Đây là khoảng trống mà nghiên cứu này hướng tới, thông qua việc xây dựng và đánh giá một pipeline nhận dạng cảm xúc hoàn chỉnh, cân bằng giữa độ chính xác và chi phí tính toán, phù hợp cho triển khai trong điều kiện thời gian thực.

### A. Vấn đề của các mô hình FER hiện tại trong triển khai thời gian thực

Phần lớn các mô hình FER hiện đại được phát triển và đánh giá trên những bộ dữ liệu chuẩn như FER-2013, RAF-DB hay AffectNet, trong đó ảnh khuôn mặt đã được cắt sẵn hoặc căn chỉnh trước khi đưa vào mô hình. Quy trình đánh giá này tuy giúp tập trung vào năng lực phân loại cảm xúc thuần túy, nhưng đồng thời cũng làm mờ đi các yếu tố ảnh hưởng đáng kể đến hiệu năng thực tế khi mô hình hoạt động trên dữ liệu liên tục theo khung hình. Kết quả là một mô hình có thể đạt độ chính xác cao trên tập kiểm thử, nhưng lại không bảo đảm được hành vi tương tự trong môi trường vận hành thực tế.

Trong các hệ thống FER hiện nay, mô hình thường được xây dựng và đánh giá thuần túy như một bộ phân loại ảnh: dữ liệu huấn luyện và kiểm thử là những ảnh khuôn mặt đã được cắt và căn chỉnh sẵn, còn mô hình chỉ học cách ánh xạ từ ảnh khuôn mặt sang nhãn cảm xúc mà không trải qua bước phát hiện khuôn mặt. Cách tiếp cận này biến FER thành một bài toán đóng kín trong miền ảnh đã chuẩn hóa và để ngỏ một mắt xích quan trọng của hệ thống thực tế, nơi đầu vào là khung hình thô từ camera với nhiều khuôn mặt, kích thước thay đổi, vị trí dịch chuyển liên tục và có thể bị che khuất một phần. Khi triển khai trong điều kiện như vậy, mô hình buộc phải dựa vào một bộ phát hiện khuôn mặt bên ngoài; nếu bộ phát hiện này không được xét đến trong quá trình đánh giá, các chỉ số báo cáo trên benchmark sẽ phản ánh thiếu chính xác hiệu năng end-to-end của hệ thống FER [9], [2].

Một thách thức song hành khác là sự đánh đổi giữa độ chính xác và tốc độ xử lý. Các mô hình học sâu có dung lượng lớn hoặc kiến trúc Transformer phức tạp thường đạt hiệu năng cao trên các benchmark nhưng yêu cầu tài nguyên tính toán vượt quá khả năng của nhiều thiết bị triển khai thực tế, đặc biệt là các thiết bị biên hoặc máy tính cá nhân tầm trung. Ngược lại, các mô hình nhẹ giúp giảm chi phí tính toán và đáp ứng yêu cầu thời gian thực, nhưng nếu chỉ dựa thuần vào CNN nông hoặc kiến trúc rút gọn quá mức, mô hình có thể mất khả năng nắm bắt các đặc trưng tinh tế cần thiết để phân biệt các trạng thái cảm xúc gần nhau [10].

Cuối cùng, ngay cả khi pipeline đã được tối ưu về tốc độ, các mô hình FER vẫn thường gặp khó khăn ở những cặp cảm xúc có biểu hiện tương đồng. Các trạng thái như vui, trung tính và buồn ở mức độ nhẹ có thể chỉ khác biệt qua những thay đổi rất nhỏ ở vùng miệng và mắt; tương tự, sợ hãi và ngạc nhiên thường chia sẻ chung đặc điểm mở rộng mắt và mở miệng, trong khi ghê tởm và giận dữ đều tạo ra các nếp căng cơ ở vùng trán và cằm. Khi không được hỗ trợ bằng cơ chế mô hình hóa quan hệ toàn cục giữa các vùng khuôn mặt, các mô hình FER nhẹ dễ rơi vào trạng thái nhầm lẫn hệ thống giữa các nhóm biểu cảm này, dẫn đến giảm độ tin cậy trong các tình huống ứng dụng thực tế.

### B. Phương pháp luận đề xuất: kiến trúc lai nhẹ CLEN

Từ những khoảng trống nghiên cứu đã nêu, bài báo đề xuất Custom Lightweight Emotion Net (CLEN) [16], một kiến trúc mạng nơ-ron lai được thiết kế chuyên biệt cho bài toán nhận dạng cảm xúc khuôn mặt theo thời gian thực. Khác với việc đánh giá mô hình trong miền ảnh đã chuẩn hóa, CLEN được đặt trong một pipeline hoàn chỉnh từ khung hình thô đến nhãn cảm xúc, qua đó cho phép quan sát đồng thời chất lượng phân loại, độ ổn định khi tích hợp với bộ phát hiện và khả năng đáp ứng yêu cầu thời gian thực trên phần cứng tầm trung.

Về mặt kiến trúc, CLEN kế thừa ý tưởng kết hợp CNN và Transformer của MobileViT [20], tận dụng các khối tích chập nhẹ để trích xuất đặc trưng cục bộ ở các giai đoạn đầu và sử dụng cơ chế attention ở các giai đoạn sau để mô hình hóa quan hệ toàn cục giữa các vùng khuôn mặt. Cách tổ chức này hướng đến việc giữ chi phí tính toán ở mức tương đương các backbone nhẹ phổ biến, đồng thời bổ sung khả năng kết hợp thông tin từ nhiều vùng cùng lúc, vốn cần thiết để phân biệt các cặp cảm xúc có biểu hiện tương đồng. CLEN không sử dụng phương pháp Transfer Learning truyền thống trên các backbone cỡ lớn, mà được xây dựng như một mạng tùy chỉnh có dung lượng tham số phù hợp với mục tiêu triển khai.

Ở tầng pipeline, hệ thống đề xuất sử dụng YOLOv11 [12] làm bộ phát hiện khuôn mặt nhằm đảm bảo chất lượng đầu vào và tốc độ xử lý trên luồng khung hình. Các vùng khuôn mặt sau đó được chuẩn hóa kích thước, tăng cường tương phản cục bộ bằng CLAHE và đưa vào CLEN để dự đoán nhãn cảm xúc. Trong giai đoạn huấn luyện, mô hình được tối ưu bằng Categorical Focal Loss để hỗ trợ quá trình học trong điều kiện dữ liệu mất cân bằng giữa các lớp, đặc biệt khi trạng thái trung tính chiếm tỷ lệ lớn hơn các cảm xúc còn lại. Sự kết hợp giữa thiết kế kiến trúc nhẹ, bộ phát hiện hiện đại và hàm mất mát phù hợp với phân bố dữ liệu là cơ sở để CLEN hướng tới khả năng cân bằng giữa độ chính xác và chi phí tính toán trong các ứng dụng nhận dạng cảm xúc khuôn mặt thời gian thực.

### C. Các đóng góp chính

Đóng góp của nghiên cứu này được tóm tắt qua ba điểm trọng tâm:

1. **Xây dựng bộ dữ liệu cảm xúc.** Xây dựng một bộ dữ liệu cảm xúc RGB chất lượng cao, thu thập trong điều kiện gần với môi trường ứng dụng thực tế, hỗ trợ cho các nghiên cứu FER sau này.

2. **Đề xuất kiến trúc lai nhẹ Custom Lightweight Emotion Net (CLEN).** Mô hình kết hợp các khối tích chập để trích xuất đặc trưng cục bộ và cơ chế attention để học quan hệ toàn cục giữa các vùng khuôn mặt, đồng thời được tối ưu bằng Categorical Focal Loss để xử lý dữ liệu mất cân bằng. Thiết kế hướng tới sự cân bằng giữa độ chính xác và chi phí tính toán, phù hợp cho các hệ thống hoạt động trong môi trường thời gian thực [16].

3. **Đánh giá hiệu năng end-to-end và khả năng tổng quát hóa của mô hình.** CLEN được tích hợp với YOLOv11 thành một pipeline hoàn chỉnh từ khung hình thô đến nhãn cảm xúc, sau đó được so sánh với các phương pháp phân loại cảm xúc phổ biến trên cả bộ dữ liệu nội bộ và các bộ dữ liệu công khai gồm FER-2013, RAF-DB và AffectNet, nhằm kiểm chứng đồng thời tính khả thi của hệ thống và khả năng chuyển giao kiến trúc đề xuất sang các miền dữ liệu khác.

---

## 2 Các nghiên cứu liên quan

Nhận dạng cảm xúc khuôn mặt đã là một hướng nghiên cứu được phát triển trong nhiều năm, từ các phương pháp dựa trên đặc trưng thủ công cho đến các kiến trúc học sâu hiện đại, và từ những bộ dữ liệu nhỏ trong điều kiện phòng thí nghiệm cho đến các bộ dữ liệu quy mô lớn được thu thập trong tự nhiên. Phần này tổng hợp các công trình liên quan theo ba khía cạnh chính: (i) các bộ dữ liệu FER phổ biến và những giới hạn của chúng; (ii) các mô hình học sâu được sử dụng cho bài toán phân loại cảm xúc; và (iii) bước phát hiện khuôn mặt cùng các pipeline FER thời gian thực. Cuối cùng, phần này khái quát lại các khoảng trống nghiên cứu mà bài báo hướng tới giải quyết.

### A. Các bộ dữ liệu FER phổ biến

Sự phát triển của các bộ dữ liệu cảm xúc khuôn mặt có thể chia thành hai giai đoạn rõ rệt. Giai đoạn đầu chứng kiến sự xuất hiện của các bộ dữ liệu được thu thập trong điều kiện phòng thí nghiệm với ánh sáng, góc chụp và kịch bản biểu cảm được kiểm soát chặt chẽ, tiêu biểu là CK+ [40] và JAFFE [41]. Các bộ dữ liệu này có quy mô khiêm tốn nhưng cung cấp nhãn nhất quán và biểu cảm rõ ràng, tạo nền tảng cho những công trình FER ban đầu dựa trên đặc trưng thủ công. Tuy nhiên, do tính chất kiểm soát của môi trường thu thập, các mô hình được huấn luyện trên những bộ dữ liệu này thường giảm hiệu năng đáng kể khi triển khai trên dữ liệu tự nhiên với độ đa dạng cao về điều kiện ánh sáng, góc chụp, độ tuổi và sắc tộc.

Giai đoạn thứ hai xuất phát từ nhu cầu xây dựng các bộ dữ liệu phản ánh sát hơn điều kiện ứng dụng thực tế, hay còn gọi là FER ``in-the-wild''. FER-2013 [17] là một trong những đại diện sớm với khoảng 35.887 ảnh khuôn mặt được thu thập từ Internet, gán nhãn theo bảy cảm xúc cơ bản. RAF-DB [18], [28] mở rộng phạm vi với 29.672 ảnh, sử dụng quy trình gán nhãn thông qua nhiều người đánh giá độc lập, qua đó nâng cao độ tin cậy của nhãn so với các bộ dữ liệu cùng giai đoạn. AffectNet [19] đại diện cho thế hệ bộ dữ liệu quy mô lớn với hơn một triệu ảnh, trong đó khoảng 287.651 ảnh đã được gán nhãn thủ công, đồng thời cung cấp cả nhãn rời rạc và liên tục theo mô hình valence--arousal. Một số bộ dữ liệu khác như SFEW [42] và ExpW [43] cũng đóng góp vào nhóm này bằng cách bổ sung hình ảnh từ phim ảnh hoặc các trang web ảnh, mang lại độ đa dạng cao hơn về biểu cảm và bối cảnh.

Mặc dù các bộ dữ liệu trên đóng vai trò nền tảng cho hầu hết các nghiên cứu FER hiện đại, chúng vẫn để ngỏ một số khía cạnh khi xét theo góc nhìn triển khai trong các bối cảnh ứng dụng cụ thể. Thứ nhất, ảnh khuôn mặt trong các bộ dữ liệu này thường đã được cắt và căn chỉnh sẵn, do đó các mô hình được huấn luyện và đánh giá trên chúng chủ yếu giải quyết bài toán phân loại cảm xúc đơn thuần thay vì toàn bộ pipeline FER bao gồm cả bước phát hiện khuôn mặt. Thứ hai, phần lớn dữ liệu được thu thập từ các nguồn ảnh trên Internet hoặc phim ảnh quốc tế và chủ yếu phản ánh đặc điểm biểu cảm trong các bối cảnh giao tiếp tổng quát, trong khi các ngữ cảnh ứng dụng cụ thể như môi trường lớp học hay nội dung tương tác trên các nền tảng video phổ biến tại Việt Nam vẫn ít được khảo sát. Thứ ba, không gian nhãn của các bộ dữ liệu phổ biến thường được giới hạn trong nhóm bảy cảm xúc cơ bản theo mô hình của Ekman, chưa cung cấp một lớp riêng để thu nhận các biểu cảm mơ hồ, không rõ ràng hoặc không thuộc các định nghĩa cảm xúc cơ bản, vốn xuất hiện thường xuyên trong dữ liệu thu được từ camera hoạt động liên tục theo khung hình. Những quan sát này là cơ sở để nghiên cứu bổ sung thêm một bộ dữ liệu nội bộ được thu thập trong điều kiện gần với môi trường ứng dụng mục tiêu và mở rộng không gian nhãn với một lớp ``unknown'' nhằm phản ánh đầy đủ hơn tính đa dạng của biểu cảm trong điều kiện vận hành thực tế.

**Bảng 1.** Đối sánh tổng quan một số bộ dữ liệu FER tiêu biểu và bộ dữ liệu nội bộ đề xuất trong nghiên cứu này.

| Bộ dữ liệu | Quy mô | Số lớp | Bối cảnh thu thập | Hạn chế |
|---|---:|---:|---|---|
| CK+ [40] | ~593 chuỗi | 7 | Phòng thí nghiệm, ánh sáng kiểm soát | Quy mô nhỏ, tính đa dạng thấp |
| JAFFE [41] | 213 ảnh | 7 | Phòng thí nghiệm, mười nữ Nhật Bản | Đối tượng đồng nhất, độ tổng quát hạn chế |
| FER-2013 [17] | 35.887 ảnh | 7 | Crawl ảnh trên Internet | Ảnh grayscale $48{\times}48$, độ phân giải thấp |
| SFEW [42] | ~1.766 ảnh | 7 | Trích từ phim ảnh quốc tế | Quy mô vừa phải, nhiều ảnh nhiễu |
| RAF-DB [18], [28] | 29.672 ảnh | 7 cơ bản + ghép | Ảnh tự nhiên trên Internet | Ảnh tĩnh, không phản ánh chuỗi khung hình |
| ExpW [43] | ~91.793 ảnh | 7 | Ảnh tự nhiên trên Internet | Nhãn tự động, độ tin cậy không đồng đều |
| AffectNet [19] | ~1.000.000 ảnh | 8 | Ảnh tự nhiên trên Internet | Phân bố lớp mất cân bằng cao |
| **CLEN dataset (đề xuất)** | **22.504 ảnh** | **8** | **Lớp học mầm non ở Việt Nam + video trên các nền tảng mạng xã hội video** | **Quy mô trung bình, hiện chưa công bố rộng rãi** |

Bảng 1 cho thấy bộ dữ liệu nội bộ đề xuất bổ sung một bối cảnh thu thập đặc thù chưa xuất hiện trong các bộ dữ liệu công khai, qua đó tạo thêm điều kiện để nghiên cứu khả năng tổng quát hóa của mô hình trong môi trường ứng dụng thực tế.

### B. Các mô hình học sâu cho nhận dạng cảm xúc khuôn mặt

Hướng tiếp cận đầu tiên trong nhóm các mô hình học sâu cho FER tập trung vào các kiến trúc tích chập nhẹ, được thiết kế để cân bằng giữa độ chính xác và chi phí tính toán. Mini-Xception của Arriaga et al. [6] sử dụng các khối depthwise separable convolution để giảm số lượng tham số, qua đó cho phép triển khai trên các hệ thống thời gian thực với chi phí tính toán thấp. EfficientNet-B0 [7], [22] tận dụng cơ chế compound scaling để tinh chỉnh đồng thời chiều sâu, chiều rộng và độ phân giải, từ đó đạt hiệu năng cạnh tranh khi được kết hợp với phương pháp transfer learning trên các bộ dữ liệu FER. Bên cạnh đó, các biến thể như Tiny Xception [37] và một số kiến trúc CNN nhẹ tùy chỉnh [34], [35] cũng được đề xuất nhằm rút gọn dung lượng mô hình trong khi vẫn giữ được khả năng phân loại chấp nhận được trên các bộ dữ liệu chuẩn. Mặc dù phù hợp với mục tiêu thời gian thực, nhóm mô hình này thường gặp khó khăn khi phân biệt các cặp cảm xúc có biểu hiện gần nhau do receptive field hạn chế và thiếu cơ chế nắm bắt ngữ cảnh toàn cục.

Để giải quyết hạn chế trên, một nhóm nghiên cứu khác đã tích hợp cơ chế attention vào các kiến trúc CNN truyền thống. Minaee et al. [4] đề xuất Deep-emotion, một mạng tích chập kết hợp attention để tập trung vào các vùng có ý nghĩa biểu cảm như mắt và miệng. Patch-gated CNN của Li et al. [30] mô hình hóa rõ rệt vấn đề che khuất bằng cách học trọng số riêng cho từng vùng nhỏ trên khuôn mặt. Xie et al. [36] kết hợp ResNet với deformable convolution và attention để tăng khả năng thích ứng với các biến dạng hình học. Trong khi đó, Ma và Huang [33] cũng triển khai cơ chế attention để khuếch đại các đặc trưng quan trọng đối với phân loại cảm xúc. Đối với điều kiện ảnh có độ phân giải thấp, Gomez-Sirvent et al. [39] đề xuất voting residual network nhằm cải thiện độ ổn định của dự đoán. Các nghiên cứu trên cho thấy attention là một thành phần hữu ích bổ sung cho CNN, nhưng đa số vẫn áp dụng theo dạng cục bộ hoặc thông qua các module attention nông, chưa khai thác đầy đủ khả năng học quan hệ toàn cục của Transformer.

Hướng tiếp cận gần đây hơn là sử dụng các kiến trúc Transformer hoặc lai ghép CNN--Transformer cho FER. MobileViT [20] là một trong những thiết kế lai tiêu biểu, kết hợp các khối tích chập nhẹ với khối Transformer để vừa giữ được khả năng trích xuất đặc trưng cục bộ vừa có thể mô hình hóa quan hệ toàn cục giữa các vùng ảnh, đồng thời duy trì kích thước tham số phù hợp với thiết bị di động. LiteFER [8] tiếp tục mở rộng hướng đi này bằng cách điều chỉnh MobileViT cho bài toán FER. Wang và Zhang [21] cũng tận dụng Vision Transformer thông qua kỹ thuật chưng cất tri thức (knowledge distillation) nhằm thu gọn mô hình cho các ứng dụng FER trực tuyến. Các kết quả ban đầu cho thấy kiến trúc lai CNN--Transformer có tiềm năng cải thiện độ chính xác trên các bộ dữ liệu in-the-wild, đặc biệt với các biểu cảm có độ tương đồng cao, đồng thời vẫn giữ được khả năng triển khai trên thiết bị có tài nguyên hạn chế.

Tổng hợp các hướng tiếp cận trên, có thể thấy mỗi nhóm mô hình đều có những đóng góp riêng nhưng vẫn để ngỏ một số khía cạnh quan trọng. Các CNN nhẹ phù hợp cho thời gian thực nhưng hạn chế trong việc phân biệt biểu cảm tương đồng; các mô hình tích hợp attention cải thiện khả năng tập trung vùng nhưng phần lớn vẫn dựa trên CNN cục bộ; các kiến trúc Transformer và lai CNN--Transformer cho phép học quan hệ toàn cục nhưng phần lớn được đánh giá trên ảnh khuôn mặt đã được cắt sẵn, chưa kiểm chứng đầy đủ trong pipeline end-to-end. Ngoài ra, việc so sánh các nhóm mô hình này thường được tiến hành riêng lẻ trên từng bộ dữ liệu chuẩn, ít có nghiên cứu đặt cùng một kiến trúc lai nhẹ vào điều kiện vận hành thời gian thực có kết hợp với bộ phát hiện khuôn mặt hiện đại để đánh giá đồng thời độ chính xác, độ ổn định và chi phí tính toán. Đây chính là khoảng trống mà CLEN hướng tới giải quyết, thông qua việc kế thừa ý tưởng kiến trúc lai CNN--Transformer nhẹ và đặt nó trong một pipeline FER hoàn chỉnh được kiểm chứng trên cả bộ dữ liệu nội bộ và các bộ dữ liệu công khai phổ biến.

### C. Phát hiện khuôn mặt và pipeline FER thời gian thực

Trong hệ thống nhận dạng cảm xúc khuôn mặt triển khai trên luồng camera, bộ phân loại cảm xúc phụ thuộc trực tiếp vào chất lượng của bước phát hiện và chuẩn hóa khuôn mặt. Nếu vùng mặt bị cắt lệch, chứa nhiều nền, thiếu một phần biểu cảm hoặc bị bỏ sót trong các khung hình có chuyển động nhanh, đầu vào của mô hình phân loại sẽ khác đáng kể so với dữ liệu huấn luyện. Vì vậy, việc đánh giá FER chỉ trên ảnh khuôn mặt đã được crop hoặc căn chỉnh sẵn chưa phản ánh đầy đủ hiệu năng của một hệ thống vận hành trong điều kiện thực tế.

Các bộ phát hiện dựa trên học sâu, đặc biệt là họ YOLO, được sử dụng rộng rãi trong các bài toán phát hiện thời gian thực nhờ khả năng dự đoán bounding box trong một lần suy luận. Các nghiên cứu trước đã tích hợp YOLOv5 [23] và YOLOv7 [24] vào các pipeline phát hiện khuôn mặt hoặc nhận diện cảm xúc thời gian thực, trong khi các ứng dụng dùng YOLOv11 [12], [15], [25] tiếp tục cho thấy tiềm năng của họ mô hình này trong các hệ thống yêu cầu độ trễ thấp. Đối với FER, bounding box ổn định giúp các bước resize, padding, CLAHE và normalization tạo ra ảnh khuôn mặt nhất quán hơn, từ đó giảm dao động không cần thiết trong dự đoán cảm xúc giữa các khung hình liên tiếp.

Tuy vậy, phần lớn nghiên cứu hiện nay vẫn khảo sát riêng bài toán phân loại cảm xúc hoặc bài toán phát hiện khuôn mặt, thay vì đánh giá đồng thời detector và classifier trong một pipeline end-to-end. Khoảng trống này cho thấy cần xem xét FER như một chuỗi xử lý hoàn chỉnh, trong đó accuracy, precision, recall và F1-score cần được đặt cùng với FPS, inference time và system latency. Đây là cơ sở để nghiên cứu hiện tại tích hợp YOLOv11 với CLEN nhằm đánh giá cả khả năng phân loại lẫn tính khả thi khi triển khai thời gian thực.

### D. Tổng kết và khoảng trống nghiên cứu

Từ các nhóm nghiên cứu đã khảo sát, có thể thấy bài toán FER hiện đại không chỉ nằm ở việc tăng độ chính xác phân loại trên các bộ dữ liệu chuẩn. Các bộ dữ liệu như FER-2013, RAF-DB và AffectNet đã tạo nền tảng quan trọng cho việc so sánh mô hình, nhưng phần lớn vẫn dựa trên ảnh khuôn mặt tĩnh đã được cắt hoặc căn chỉnh sẵn. Điều này làm cho kết quả benchmark chưa phản ánh đầy đủ những biến động thường gặp trong môi trường thực tế, nơi khuôn mặt xuất hiện trong luồng video với thay đổi về ánh sáng, góc nhìn, chuyển động và chất lượng phát hiện.

Ở tầng mô hình, các CNN nhẹ có ưu thế về tốc độ nhưng còn hạn chế trong việc nắm bắt quan hệ toàn cục giữa các vùng biểu cảm; các mô hình attention và CNN--Transformer cải thiện khả năng biểu diễn nhưng thường được đánh giá như các bộ phân loại độc lập trên ảnh khuôn mặt đã chuẩn hóa. Ở tầng hệ thống, nhiều nghiên cứu chưa đặt detector, tiền xử lý và classifier trong cùng một quy trình đánh giá end-to-end. Vì vậy, vẫn còn thiếu các đánh giá đồng thời về hiệu năng phân loại, chi phí tính toán và khả năng vận hành của một pipeline FER hoàn chỉnh trong điều kiện gần với triển khai thực tế.

Từ khoảng trống đó, nghiên cứu này định vị CLEN như một kiến trúc lai nhẹ cho nhận dạng cảm xúc khuôn mặt thời gian thực, được tích hợp trong pipeline gồm YOLOv11, chuẩn hóa khuôn mặt, CLAHE và phân loại cảm xúc. Cách tiếp cận này cho phép đánh giá FER không chỉ qua accuracy, precision, recall và F1-score, mà còn qua FPS, thời gian suy luận và độ trễ hệ thống. Các cơ sở trên là nền tảng cho việc trình bày thiết kế mô hình và quy trình xử lý trong phần tiếp theo.

---

## 3 Cơ sở lý thuyết và tiền đề mô hình hóa

Phần này làm rõ ba nền tảng lý thuyết dùng để xây dựng CLEN: (i) không gian cảm xúc cơ bản; (ii) đặc trưng biểu cảm cục bộ và toàn cục trên khuôn mặt; và (iii) cơ chế học phù hợp với dữ liệu mất cân bằng. Mục tiêu không phải lặp lại phần khảo sát ở mục trước, mà là xác lập các giả định thiết kế cần thiết để giải thích vì sao một kiến trúc lai nhẹ là lựa chọn phù hợp cho bài toán FER thời gian thực.

### A. Không gian cảm xúc cơ bản của Ekman

Trong các nghiên cứu FER, không gian cảm xúc thường được quy chiếu về sáu cảm xúc cơ bản của Ekman gồm angry, disgust, fear, happy, sad và surprise [26]. Đây là khung tham chiếu phổ biến vì có tính diễn giải tốt và thường xuất hiện trong các bộ dữ liệu chuẩn. Tuy nhiên, trong nghiên cứu này, không gian nhãn được thiết kế riêng cho bộ dữ liệu CLEN gồm 8 lớp, trong đó sáu cảm xúc cơ bản được bổ sung thêm `neutral` và `unknown` để phản ánh dữ liệu thu trong bối cảnh ứng dụng thực tế.

Nhãn `neutral` phản ánh trạng thái trung tính thường gặp trong ảnh và video đời thực, còn `unknown` dùng cho các trường hợp biểu cảm không đủ rõ, bị che khuất, hoặc không thể gán với độ tin cậy đủ cao vào bảy lớp còn lại. Cách tổ chức này giúp hạn chế việc ép mô hình dự đoán vào một lớp không phù hợp và làm cho bộ nhãn gần hơn với dữ liệu thu trong môi trường ứng dụng thực tế.

Từ góc nhìn mô hình hóa, việc có một lớp `unknown` riêng giúp giảm rủi ro khi gặp các khung hình biên trong luồng video thực, nơi tư thế, ánh sáng và chất lượng phát hiện khuôn mặt có thể thay đổi liên tục. Nếu không có lớp đệm này, mô hình dễ học lệch sang các lớp phổ biến và làm giảm độ tin cậy khi suy luận trên dữ liệu ngoài phòng thí nghiệm. Do đó, không gian cảm xúc của CLEN vừa kế thừa khung phân loại truyền thống, vừa điều chỉnh để phù hợp hơn với bối cảnh triển khai thời gian thực.

Phần tiếp theo sẽ làm rõ vì sao biểu cảm khuôn mặt cần được nhìn như sự kết hợp giữa đặc trưng cục bộ và quan hệ toàn cục giữa các vùng mặt.

### B. Đặc trưng cục bộ và toàn cục trong biểu cảm khuôn mặt

Biểu cảm khuôn mặt không hình thành từ một vùng riêng lẻ mà từ sự phối hợp của nhiều tín hiệu nhỏ xuất hiện quanh mắt, lông mày, miệng và các nếp cơ mặt. Ở mức cục bộ, những thay đổi về biên, texture, độ cong và cấu trúc vùng miệng hoặc mắt thường mang thông tin quan trọng để phân biệt các trạng thái cảm xúc gần nhau. Ở mức toàn cục, mối quan hệ giữa các vùng mặt mới giúp xác định ngữ cảnh biểu cảm tổng thể, đặc biệt trong các trường hợp cảm xúc có hình thái tương đối giống nhau.

Các mô hình CNN có ưu thế trong việc học các mẫu cục bộ nhờ tính bất biến dịch chuyển và khả năng trích xuất đặc trưng theo tầng. Tuy nhiên, khi bài toán yêu cầu phân biệt các biểu cảm tinh tế, chỉ dựa vào receptive field cục bộ thường chưa đủ. Cùng một thay đổi nhỏ ở miệng có thể tương ứng với nhiều trạng thái khác nhau nếu xét độc lập, trong khi quan hệ giữa mắt, trán và miệng mới thường tạo ra tín hiệu phân biệt mạnh hơn. Vì vậy, một bộ mã hóa chỉ gồm CNN thuần túy dễ gặp giới hạn khi phải học các phụ thuộc xa giữa những vùng không liền kề trên khuôn mặt.

Từ góc nhìn này, việc kết hợp tầng trích xuất cục bộ với cơ chế mô hình hóa toàn cục là hợp lý hơn cho FER thực tế. Các kiến trúc lai như MobileViT [20] và LiteFER [8] cho thấy có thể giữ được chi phí tính toán tương đối thấp trong khi vẫn bổ sung được khả năng học quan hệ giữa các vùng ảnh. Trong CLEN, giả định thiết kế này được dùng làm nền tảng để xây dựng backbone lai nhẹ ở các phần sau. Phần tiếp theo sẽ cụ thể hóa cách CLEN kết hợp CNN với attention/transformer để tận dụng đồng thời hai loại thông tin này.

### C. Kiến trúc lai CNN--Transformer cho nhận dạng cảm xúc khuôn mặt

Sự bổ sung giữa đặc trưng cục bộ và quan hệ toàn cục nêu trên dẫn tới một tiền đề thiết kế: một bộ mã hóa hiệu quả cho FER nên kết hợp được cả hai nguồn thông tin trong cùng một kiến trúc, thay vì chỉ dựa vào một trong hai. MobileViT [20] là minh họa tiêu biểu cho hướng đi này khi xen kẽ các khối tích chập nhẹ với các khối Transformer: phần tích chập đảm nhiệm trích xuất đặc trưng cục bộ với chi phí thấp, còn phần Transformer mô hình hóa quan hệ giữa các vùng ở phạm vi rộng hơn. Cách tổ chức này giữ được số lượng tham số ở mức phù hợp với thiết bị tài nguyên hạn chế, thay vì gánh toàn bộ chi phí của một Transformer thuần túy áp dụng trực tiếp trên ảnh. LiteFER [8] cho thấy nguyên lý tương tự có thể được điều chỉnh riêng cho bài toán FER, củng cố giả định rằng kiến trúc lai là lựa chọn hợp lý khi vừa cần độ chính xác vừa cần khả năng triển khai thời gian thực.

Đối với FER, sự phù hợp của kiến trúc lai xuất phát trực tiếp từ bản chất của biểu cảm khuôn mặt đã phân tích ở trên. Các khối tích chập ở giai đoạn đầu nắm bắt hiệu quả những tín hiệu cục bộ như nếp nhăn, độ cong của miệng hay trạng thái vùng mắt, vốn là đặc trưng nền tảng cho mọi cảm xúc. Khi các đặc trưng này được tổng hợp ở mức trừu tượng cao hơn, một số ít khối attention đủ để liên kết thông tin giữa những vùng cách xa nhau trên khuôn mặt, qua đó hỗ trợ phân biệt các cặp biểu cảm dễ nhầm như sợ hãi và ngạc nhiên. Cách phân vai này cho phép phần lớn khối lượng tính toán nằm ở các tầng tích chập nhẹ, trong khi cơ chế attention chỉ tham gia ở những giai đoạn mà quan hệ toàn cục thực sự cần thiết, nhờ đó cân bằng giữa năng lực biểu diễn và chi phí suy luận.

Trên cơ sở đó, CLEN được xây dựng như một mạng lai tùy chỉnh thay vì tinh chỉnh một backbone lớn đã huấn luyện trước theo hướng transfer learning thuần túy. Việc tận dụng các backbone cỡ lớn như EfficientNet [7], [22] có thể đạt độ chính xác cao, nhưng thường đi kèm dung lượng tham số và chi phí tính toán lớn, đồng thời kế thừa các đặc trưng học từ những miền ảnh tổng quát không nhất thiết tối ưu cho các tín hiệu cơ mặt mang tính tinh tế của FER. Thiết kế một kiến trúc lai nhẹ ngay từ đầu giúp kiểm soát trực tiếp dung lượng mô hình theo mục tiêu triển khai và điều chỉnh tỉ lệ giữa thành phần tích chập và attention cho phù hợp với đặc thù dữ liệu khuôn mặt. Đây là tiền đề thiết kế cốt lõi của CLEN và sẽ được cụ thể hóa thành cấu trúc backbone, neck và head trong phần kiến trúc mô hình.

Ngay cả khi kiến trúc đã phù hợp, hiệu quả huấn luyện vẫn phụ thuộc vào mức độ tương thích giữa hàm mất mát và phân bố dữ liệu. Vì bộ dữ liệu thu trong điều kiện thực tế có sự chênh lệch đáng kể về số lượng mẫu giữa các lớp, phần tiếp theo trình bày cơ sở của việc sử dụng một hàm mất mát có khả năng tập trung vào các mẫu khó thay vì xử lý mọi mẫu một cách đồng đều.

### D. Hàm mất mát cho dữ liệu mất cân bằng trong nhận dạng cảm xúc khuôn mặt

Một thách thức phổ biến trong các hệ thống nhận dạng cảm xúc khuôn mặt là sự mất cân bằng giữa các lớp dữ liệu. Trong các bộ dữ liệu thu thập từ môi trường thực tế, một số trạng thái như trung tính hoặc vui thường xuất hiện với tần suất cao hơn đáng kể so với các cảm xúc như sợ hãi, ghê tởm hoặc ngạc nhiên. Khi mô hình được huấn luyện bằng các hàm mất mát chuẩn như cross-entropy mà không có cơ chế điều chỉnh phù hợp, quá trình tối ưu thường bị chi phối bởi các lớp chiếm ưu thế, khiến mô hình đạt độ chính xác tổng thể cao nhưng suy giảm khả năng nhận diện đúng ở những lớp hiếm.

Trong bối cảnh FER, hiện tượng này đặc biệt bất lợi vì các lớp ít mẫu thường lại là những trạng thái khó phân biệt và có giá trị lớn trong các ứng dụng thực tế. Nếu mô hình thiên lệch về các lớp phổ biến, dự đoán đầu ra có thể trở nên kém ổn định khi gặp các biểu cảm cường độ thấp, biểu cảm chuyển tiếp hoặc các trường hợp có nhiễu từ quá trình phát hiện khuôn mặt. Do đó, việc lựa chọn hàm mất mát không chỉ là một quyết định kỹ thuật ở mức huấn luyện, mà còn ảnh hưởng trực tiếp đến độ tin cậy của toàn bộ hệ thống khi vận hành ngoài môi trường phòng thí nghiệm.

Một hướng tiếp cận phù hợp cho bài toán này là sử dụng Focal Loss, trong đó trọng số đóng góp của các mẫu dễ được giảm xuống để mô hình tập trung nhiều hơn vào các mẫu khó và các lớp thiểu số. Đối với bài toán phân loại đa lớp trong CLEN, biến thể Categorical Focal Loss được xem là phù hợp hơn so với cross-entropy thông thường vì nó vẫn giữ được khung tối ưu xác suất quen thuộc, đồng thời bổ sung cơ chế điều tiết quá trình học theo độ khó của từng mẫu. Về mặt lý thuyết, cơ chế này đặc biệt hữu ích khi dữ liệu bao gồm các lớp có biên phân tách gần nhau, chẳng hạn giữa trung tính, buồn nhẹ và vui nhẹ, hoặc khi tồn tại lớp `unknown` với phân bố không đồng đều.

Từ góc nhìn mô hình hóa, Focal Loss cung cấp một nền tảng lý thuyết phù hợp cho các bài toán phân loại có mất cân bằng lớp, trong đó mô hình cần học tốt hơn từ các mẫu khó thay vì nhanh chóng bị chi phối bởi các lớp phổ biến. Trên cơ sở đó, phần tiếp theo sẽ trình bày cách Categorical Focal Loss được áp dụng cụ thể trong huấn luyện CLEN như một thành phần của cấu hình thực nghiệm.

# 4 Hệ thống phương pháp CLEN

Phần này trình bày phương pháp tổng thể được sử dụng trong nghiên cứu, từ đầu vào là ảnh hoặc khung hình RGB đến đầu ra là nhãn cảm xúc tương ứng. Khác với cách tiếp cận chỉ đánh giá mô hình trên các ảnh khuôn mặt đã được cắt sẵn, hệ thống CLEN được xây dựng như một pipeline hoàn chỉnh bao gồm các bước phát hiện khuôn mặt, chuẩn hóa hình ảnh, tăng cường chất lượng đầu vào, phân loại cảm xúc và suy luận theo thời gian thực. Cách tổ chức này cho phép đánh giá mô hình trong điều kiện gần hơn với triển khai thực tế, nơi hiệu năng tổng thể của toàn bộ chuỗi xử lý có ý nghĩa quan trọng không kém độ chính xác của riêng bộ phân loại.

## 4.1 Tổng quan pipeline nhận dạng cảm xúc khuôn mặt

Pipeline của hệ thống CLEN bắt đầu từ ảnh RGB hoặc từng khung hình được trích ra từ luồng video. Ở bước đầu tiên, mô hình YOLOv11 được sử dụng để phát hiện khuôn mặt và xác định vùng quan tâm chứa biểu cảm. Sau đó, vùng khuôn mặt được cắt ra, giữ đúng tỉ lệ hình học, và chuẩn hóa về kích thước đầu vào phù hợp với mô hình phân loại. Trên ảnh đã được cắt, hệ thống áp dụng bước tăng cường tương phản cục bộ bằng CLAHE và chuẩn hóa giá trị điểm ảnh trước khi đưa vào bộ phân loại CLEN. Đầu ra cuối cùng của hệ thống là xác suất dự đoán trên tám lớp cảm xúc và nhãn có xác suất cao nhất.

Cách xây dựng pipeline theo chuỗi xử lý như trên giúp nghiên cứu đánh giá CLEN trong bối cảnh gần với triển khai thực tế hơn so với thiết lập chỉ dùng ảnh khuôn mặt đã được chuẩn bị sẵn. Đồng thời, nó cũng cho phép xem xét đồng thời cả chất lượng phát hiện, độ ổn định của quá trình tiền xử lý và khả năng phân loại cảm xúc trong cùng một hệ thống thống nhất.

## 4.2 Không gian nhãn và bài toán phân loại

Bài toán trong nghiên cứu này được xây dựng dưới dạng phân loại đơn nhãn đa lớp (single-label multi-class classification), trong đó mỗi ảnh khuôn mặt đầu vào chỉ được gán với một nhãn cảm xúc duy nhất. Không gian nhãn của hệ thống gồm tám lớp: angry, disgust, fear, happy, neutral, sad, surprise và unknown. So với các thiết lập FER truyền thống chỉ sử dụng sáu hoặc bảy cảm xúc cơ bản, việc bổ sung nhãn neutral phản ánh tốt hơn trạng thái thường gặp trong dữ liệu thực tế, trong khi nhãn unknown giúp tiếp nhận các trường hợp biểu cảm không rõ ràng, bị che khuất hoặc không đủ tin cậy để quy về một lớp cảm xúc chuẩn.

Với cách tổ chức này, mô hình không bị buộc phải gán mọi đầu vào vào các lớp cảm xúc cơ bản, qua đó giảm nguy cơ tạo ra các dự đoán sai có tính cưỡng ép trong điều kiện dữ liệu thực tế nhiều nhiễu. Ở tầng đầu ra, hệ thống sử dụng hàm softmax để tạo phân phối xác suất trên toàn bộ tám lớp, từ đó chọn ra nhãn dự đoán cuối cùng tương ứng với xác suất lớn nhất.

## 4.3 Phát hiện và chuẩn hóa khuôn mặt

Bước đầu tiên của hệ thống là phát hiện khuôn mặt từ ảnh đầu vào bằng YOLOv11. Việc sử dụng một bộ phát hiện hiện đại cho phép hệ thống vận hành trên ảnh hoặc video thô thay vì phụ thuộc hoàn toàn vào dữ liệu đã được cắt sẵn từ trước. Sau khi xác định bounding box khuôn mặt, hệ thống thực hiện crop vùng quan tâm và chuẩn hóa về kích thước đầu vào dùng cho bộ phân loại. Trong quá trình này, tỉ lệ khuôn mặt được giữ ổn định nhằm hạn chế biến dạng hình học có thể làm sai lệch các đặc trưng biểu cảm tinh tế ở mắt, miệng hoặc vùng trán.

Việc tách riêng bước phát hiện và chuẩn hóa khuôn mặt mang ý nghĩa quan trọng đối với các ứng dụng thời gian thực. Nếu vùng mặt bị cắt lệch hoặc co giãn không hợp lý, đầu vào của bộ phân loại có thể khác đáng kể so với dữ liệu huấn luyện, từ đó làm suy giảm độ tin cậy của dự đoán. Vì vậy, bước chuẩn hóa không chỉ có vai trò kỹ thuật mà còn là điều kiện cần để bảo toàn tính nhất quán giữa huấn luyện và suy luận.

## 4.4 Chiến lược tiền xử lý ảnh

Sau khi khuôn mặt được phát hiện và cắt ra, hệ thống tiếp tục áp dụng các bước tiền xử lý nhằm nâng cao chất lượng đầu vào cho mô hình phân loại. Trước hết, ảnh khuôn mặt được tăng cường tương phản cục bộ bằng Contrast Limited Adaptive Histogram Equalization (CLAHE). Kỹ thuật này giúp làm nổi bật các vùng biểu cảm quan trọng trong điều kiện ánh sáng không đồng đều hoặc độ tương phản thấp, đặc biệt ở các vùng như mắt, lông mày và khóe miệng. Sau đó, giá trị điểm ảnh được chuẩn hóa về miền phù hợp để mô hình học sâu xử lý ổn định hơn trong cả giai đoạn huấn luyện và suy luận.

Bên cạnh các phép biến đổi cố định, hệ thống cũng có thể tận dụng các phép tăng cường dữ liệu trong quá trình huấn luyện nhằm cải thiện khả năng tổng quát hóa. Tuy nhiên, trong phần mô tả này, chỉ các kỹ thuật tiền xử lý đã gắn trực tiếp với pipeline gốc của CLEN mới được nhấn mạnh, nhằm bảo đảm tính nhất quán với thiết kế thực nghiệm của nghiên cứu.

## 4.5 Cơ chế huấn luyện với Focal Loss

Một đặc điểm quan trọng của dữ liệu cảm xúc trong môi trường thực tế là phân bố lớp không đồng đều, trong đó một số trạng thái như neutral hoặc happy có thể xuất hiện nhiều hơn các cảm xúc khó như fear hoặc disgust. Để giảm ảnh hưởng của hiện tượng này, CLEN được huấn luyện bằng Categorical Focal Loss thay cho cross-entropy thông thường. Cơ chế của Focal Loss là giảm đóng góp của các mẫu dễ đã được phân loại đúng với xác suất cao, đồng thời tăng sự tập trung của quá trình tối ưu vào các mẫu khó và các lớp thiểu số.

Trong nghiên cứu này, việc sử dụng Categorical Focal Loss giúp quá trình huấn luyện bám sát hơn với đặc thù của dữ liệu FER thực tế, nơi những biểu cảm khó phân biệt thường lại là các trường hợp quan trọng nhất cần nhận diện đúng. Sự kết hợp giữa kiến trúc lai nhẹ và hàm mất mát nhấn mạnh mẫu khó tạo thành một cơ chế bổ trợ: mô hình học được đặc trưng biểu cảm tốt hơn, trong khi quá trình tối ưu hướng mạnh hơn vào các tình huống dễ gây nhầm lẫn.

## 4.6 Quy trình suy luận thời gian thực

Trong giai đoạn suy luận, hệ thống hoạt động theo chuỗi: nhận khung hình đầu vào, phát hiện khuôn mặt, cắt và chuẩn hóa vùng mặt, tiền xử lý bằng CLAHE, sau đó đưa ảnh vào CLEN để dự đoán phân phối xác suất cảm xúc. Nhãn đầu ra cuối cùng được chọn theo xác suất lớn nhất trong tám lớp. Quy trình này được thiết kế để giữ độ trễ thấp và phù hợp với xử lý liên tục theo khung hình trong các ứng dụng gần thời gian thực.

Điểm đáng chú ý là toàn bộ pipeline không chỉ tối ưu cho độ chính xác phân loại mà còn hướng tới khả năng triển khai thực tế trên phần cứng tầm trung. Theo kết quả thực nghiệm của nghiên cứu, hệ thống đạt độ trễ dưới ngưỡng 100 ms, cho thấy tiềm năng ứng dụng trong các kịch bản cần phản hồi nhanh như giám sát trạng thái người học, hỗ trợ tương tác người--máy hoặc phân tích cảm xúc trên video ngắn.

# 5 Quy trình xây dựng dữ liệu

## 5.1 Thu thập dữ liệu hai giai đoạn

Quá trình xây dựng dữ liệu trong nghiên cứu này được thực hiện theo hai giai đoạn. Ở giai đoạn đầu, dữ liệu được thu thập từ môi trường lớp học mầm non tại một trung tâm giáo dục ở Đồng Nai, với mục tiêu ghi nhận các biểu cảm khuôn mặt xuất hiện trong bối cảnh học tập và tương tác tự nhiên. Ở giai đoạn này, các cảm xúc được ưu tiên thu thập gồm vui, buồn, sợ hãi và trung tính, là những trạng thái xuất hiện tương đối thường xuyên trong quá trình quan sát thực tế. Tuy nhiên, việc thu thập dữ liệu từ trẻ em cũng đặt ra nhiều khó khăn như chuyển động liên tục, biểu cảm thay đổi nhanh, góc quay không ổn định và mức độ hợp tác không đồng đều giữa các đối tượng.

Để mở rộng không gian nhãn và tăng tính đa dạng biểu cảm, giai đoạn thứ hai bổ sung thêm dữ liệu từ các nguồn video công khai trên Internet như TikTok, YouTube và Netflix. Giai đoạn này giúp tăng số lượng mẫu cho các cảm xúc khó thu thập trong bối cảnh lớp học, đặc biệt là angry, disgust, surprise và unknown. Cách tổ chức dữ liệu theo hai giai đoạn vừa giúp bảo toàn tính thực tế của ngữ cảnh ứng dụng mục tiêu, vừa tạo điều kiện để xây dựng một bộ dữ liệu đa dạng hơn về biểu cảm, ánh sáng, góc nhìn và bối cảnh xuất hiện.

## 5.2 Gán nhãn và kiểm tra chất lượng

Sau khi được thu thập, các ảnh khuôn mặt trong bộ dữ liệu được gán nhãn thủ công theo tám lớp cảm xúc gồm angry, disgust, fear, happy, neutral, sad, surprise và unknown. Quá trình gán nhãn được thực hiện bởi ba người tham gia gán nhãn độc lập, dựa trên khung tham chiếu của các cảm xúc cơ bản trong các nghiên cứu FER truyền thống và có điều chỉnh để phù hợp với điều kiện dữ liệu thực tế của nghiên cứu. Trong quá trình này, nhóm gán nhãn đồng thời nhận được sự hỗ trợ chuyên môn từ hai Tiến sĩ nhằm rà soát lại các trường hợp khó, thảo luận các biểu cảm có tính mơ hồ và thống nhất nguyên tắc phân loại giữa các lớp cảm xúc.

Cụ thể, lớp unknown được bổ sung nhằm tiếp nhận các trường hợp biểu cảm mơ hồ, bị che khuất hoặc không đủ tin cậy để gán vào một trong bảy lớp cảm xúc còn lại. Việc bổ sung lớp này có ý nghĩa quan trọng trong bối cảnh dữ liệu được thu từ video và ảnh đời thực, nơi không phải mọi khung hình đều thể hiện một cảm xúc rõ ràng. Cách tổ chức quy trình gán nhãn theo hướng nhiều người tham gia, có thảo luận và rà soát chuyên môn, giúp giảm nguy cơ ép nhãn cho các mẫu không chắc chắn, đồng thời tăng mức độ nhất quán và độ tin cậy của bộ dữ liệu.

Trong phạm vi mô tả hiện tại, nghiên cứu tập trung nhấn mạnh tính chặt chẽ của quy trình gán nhãn thông qua sự kết hợp giữa đánh giá thủ công và phản biện chuyên môn, thay vì đưa vào các chỉ số đồng thuận như Fleiss' Kappa khi chưa có kết quả đo lường được xác minh rõ ràng. Cách trình bày này bảo đảm tính trung thực học thuật, đồng thời vẫn làm rõ rằng việc xây dựng bộ dữ liệu không chỉ dựa trên nhận định chủ quan của một cá nhân, mà được thực hiện theo quy trình có kiểm tra và thống nhất tiêu chí giữa nhiều bên tham gia.

## 5.3 Tiền xử lý dữ liệu ảnh

Trước khi đưa vào huấn luyện, các ảnh khuôn mặt trong bộ dữ liệu được xử lý qua một chuỗi bước chuẩn hóa nhằm bảo đảm tính nhất quán của đầu vào. Trước hết, khuôn mặt được phát hiện và cắt ra bằng YOLOv11 để loại bỏ phần nền không cần thiết và tập trung vào vùng biểu cảm chính. Sau đó, ảnh khuôn mặt được resize và padding về kích thước đầu vào 224×224, giúp đồng nhất kích thước mà vẫn hạn chế biến dạng hình học. Trên ảnh đã chuẩn hóa, nghiên cứu tiếp tục áp dụng CLAHE để tăng cường tương phản cục bộ, sau đó chuẩn hóa giá trị điểm ảnh về miền [0,1] để mô hình học sâu xử lý ổn định hơn.

Ngoài các bước tiền xử lý cố định, dữ liệu huấn luyện còn có thể được tăng cường bằng các phép biến đổi nhằm cải thiện khả năng tổng quát hóa của mô hình. Mục tiêu của giai đoạn này không chỉ là làm sạch và chuẩn hóa dữ liệu, mà còn tạo ra một đầu vào ổn định, nhất quán và phù hợp với đặc trưng của bài toán nhận dạng cảm xúc khuôn mặt trong điều kiện thực tế.

## 5.4 Thống kê phân bố dữ liệu

Sau quá trình thu thập, gán nhãn và tiền xử lý, bộ dữ liệu CLEN được chia thành ba tập train, validation và test với tổng cộng 22.504 ảnh. Phân bố chi tiết của từng lớp cảm xúc được trình bày trong bảng sau.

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

Có thể thấy lớp neutral chiếm tỷ lệ lớn nhất trong toàn bộ bộ dữ liệu, phản ánh đúng đặc điểm thường gặp của dữ liệu cảm xúc thu trong môi trường thực tế. Trong khi đó, các lớp còn lại có phân bố tương đối cân bằng hơn nhưng vẫn tồn tại chênh lệch nhất định giữa các nhóm cảm xúc. Đặc điểm mất cân bằng này là một trong những lý do quan trọng dẫn tới việc lựa chọn Categorical Focal Loss trong quá trình huấn luyện, nhằm giảm ảnh hưởng của các lớp chiếm ưu thế và tăng khả năng học trên các lớp ít mẫu hơn.

# 6 Kiến trúc mô hình đề xuất

## 6.1 Tổng quan kiến trúc CLEN

CLEN được xây dựng như một kiến trúc lai nhẹ lấy cảm hứng từ MobileViT, hướng tới bài toán nhận dạng cảm xúc khuôn mặt trong điều kiện thời gian thực. Mô hình nhận đầu vào là ảnh khuôn mặt RGB kích thước 224×224 và xử lý qua một chuỗi các khối trích xuất đặc trưng được thiết kế theo nguyên tắc kết hợp giữa biểu diễn cục bộ và mô hình hóa ngữ cảnh toàn cục. Khác với các kiến trúc CNN thuần túy chỉ tập trung vào các mẫu cục bộ hoặc các Transformer thuần có chi phí tính toán cao, CLEN được tổ chức như một luồng xử lý thống nhất, trong đó các thành phần tích chập, attention và phân loại đầu ra phối hợp với nhau để đạt sự cân bằng giữa độ chính xác và hiệu quả suy luận.

Ở các giai đoạn đầu, mô hình sử dụng các Inverted Residual Blocks kết hợp với Depthwise Separable Convolution để trích xuất các đặc trưng cục bộ cơ bản như cạnh, góc, texture và các biến đổi hình học tinh tế trên khuôn mặt. Thiết kế này cho phép giảm số lượng tham số và chi phí tính toán so với các lớp tích chập chuẩn, đồng thời vẫn giữ được khả năng học biểu diễn giàu thông tin ở các mức đặc trưng thấp và trung bình. Đối với bài toán nhận dạng cảm xúc khuôn mặt, các đặc trưng cục bộ này đặc biệt quan trọng vì nhiều tín hiệu biểu cảm xuất hiện ở phạm vi nhỏ như vùng mắt, khóe miệng hoặc nếp cơ quanh lông mày.

Trên nền đặc trưng cục bộ đó, các giai đoạn sau của CLEN tích hợp các Hybrid Transformer Blocks nhằm mô hình hóa quan hệ toàn cục giữa các vùng khác nhau trên khuôn mặt. Thành phần attention cho phép mô hình xem xét đồng thời mối liên hệ giữa nhiều vị trí không gian, từ đó hỗ trợ phân biệt những cảm xúc có hình thái gần nhau nhưng khác biệt ở cách phối hợp giữa các vùng mặt. Cách tổ chức này đặc biệt hữu ích trong các trường hợp như sợ hãi và ngạc nhiên, hoặc trung tính và buồn nhẹ, nơi mà chỉ các tín hiệu cục bộ riêng lẻ thường chưa đủ để đưa ra quyết định phân loại đáng tin cậy. Việc đưa các khối attention vào các stages sau thay vì áp dụng xuyên suốt toàn bộ mạng cũng giúp CLEN duy trì được tính gọn nhẹ cần thiết cho triển khai thời gian thực.

Sau quá trình trích xuất đặc trưng lai, mô hình sử dụng Global Average Pooling [27] để tổng hợp thông tin không gian thành một biểu diễn đặc trưng cô đọng hơn trước khi đưa vào tầng phân loại. So với cách làm flatten truyền thống, Global Average Pooling giúp giảm số lượng tham số, hạn chế nguy cơ overfitting và tăng mức độ ổn định trước các dịch chuyển nhỏ của đầu vào. Trên biểu diễn này, phần head phân loại của CLEN áp dụng Dropout với hệ số 0.4, tiếp theo là lớp Dense có số chiều đầu ra tương ứng với số lớp cảm xúc và cuối cùng là hàm softmax để tạo phân phối xác suất trên tám nhãn đầu ra.

Tổng thể, kiến trúc CLEN có thể được xem như một mô hình lai thống nhất gồm ba tầng chức năng liên tiếp: trích xuất đặc trưng cục bộ hiệu quả bằng các khối tích chập nhẹ, mở rộng năng lực biểu diễn nhờ các Hybrid Transformer Blocks và thực hiện phân loại đầu ra thông qua cơ chế tổng hợp đặc trưng gọn nhẹ. Cách thiết kế này không nhằm tối đa hóa độ phức tạp của mô hình, mà hướng tới một cấu trúc đủ mạnh để nhận diện biểu cảm khuôn mặt trong dữ liệu thực tế nhưng vẫn phù hợp với các ràng buộc về độ trễ và chi phí tính toán. Đây cũng là lý do CLEN được lựa chọn như một kiến trúc trung tâm trong toàn bộ pipeline nhận dạng cảm xúc khuôn mặt của nghiên cứu.

**Gợi ý chèn hình:** Sơ đồ kiến trúc tổng quát của mô hình CLEN (`Custom_Hybrid_Architecture.jpg`) nên được đặt trong mục này để minh họa trực quan luồng xử lý từ đầu vào đến đầu ra, đồng thời giúp người đọc quan sát rõ hơn vai trò của từng nhóm khối trong toàn bộ kiến trúc.

## 6.2 Hàm mất mát Categorical Focal Loss trong huấn luyện CLEN

Trong CLEN, Categorical Focal Loss không chỉ được xem như một lựa chọn lý thuyết phù hợp với dữ liệu mất cân bằng, mà còn là một thành phần huấn luyện được áp dụng trực tiếp trong quá trình tối ưu mô hình. Cụ thể, nghiên cứu sử dụng biến thể đa lớp của Focal Loss với hai tham số thực nghiệm là $\alpha = 0.25$ và $\gamma = 2.0$. Trong thiết lập này, $\alpha$ đóng vai trò điều chỉnh mức cân bằng tương đối giữa các lớp, trong khi $\gamma$ kiểm soát mức độ tập trung của hàm mất mát vào các mẫu khó. Việc lựa chọn hai tham số này cho phép quá trình huấn luyện giảm ảnh hưởng của các lớp chiếm ưu thế như neutral, đồng thời tăng mức độ chú ý đến các cảm xúc ít mẫu hơn hoặc khó phân biệt hơn.

Khác với phần trình bày ở mục 3D, trọng tâm của mục này không nằm ở việc giải thích lại nền tảng lý thuyết của Focal Loss, mà ở cách nó được sử dụng cụ thể trong huấn luyện CLEN. Trong bối cảnh bài toán phân loại tám lớp cảm xúc, việc kết hợp Categorical Focal Loss với đầu ra softmax giúp mô hình học theo hướng ưu tiên các trường hợp dễ gây nhầm lẫn, thay vì nhanh chóng bị chi phối bởi các dự đoán đúng ở những lớp phổ biến. Nhờ đó, hàm mất mát này trở thành một thành phần thực thi quan trọng trong cấu hình huấn luyện của CLEN, gắn trực tiếp với mục tiêu nâng cao khả năng phân biệt biểu cảm trong dữ liệu thực tế.

## 6.3 Thiết lập huấn luyện

Để bảo đảm tính ổn định của quá trình tối ưu, CLEN được huấn luyện với một cấu hình thống nhất giữa kích thước đầu vào, số epoch, optimizer và hàm mất mát. Các thiết lập này được lựa chọn nhằm cân bằng giữa khả năng hội tụ, giới hạn bộ nhớ phần cứng và tính nhất quán với pipeline tiền xử lý đã xây dựng trước đó. Thay vì trình bày rời rạc từng tham số trong phần mô tả, nghiên cứu tổng hợp các thiết lập chính trong Bảng~X để người đọc dễ theo dõi.

| Tham số | Giá trị |
|---|---|
| Input size | 224×224 |
| Input channels | RGB (3 channels) |
| Number of output classes | 8 |
| Epoch | 100 |
| Batch size | 32 |
| Optimizer | Adam |
| Learning rate | 5×10⁻⁴ |
| Gradient clipping | clipnorm = 1.0 |
| Loss | Categorical Focal Loss |
| $\gamma$ | 2.0 |
| $\alpha$ | 0.25 |
| L2 regularization | 0.0004 |
| Early stopping monitor | val\_loss |
| Early stopping patience | 10 |

Bên cạnh cấu hình kiến trúc, quá trình huấn luyện CLEN được thiết kế với một tập tham số và cơ chế điều khiển học nhằm bảo đảm sự ổn định của tối ưu hóa cũng như khả năng tổng quát hóa trên dữ liệu cảm xúc thực tế. Các thông số cơ bản như batch size, learning rate, optimizer và số epoch được lựa chọn theo hướng cân bằng giữa khả năng hội tụ, giới hạn bộ nhớ và độ ổn định của quá trình huấn luyện. Đồng thời, việc kết hợp Categorical Focal Loss với gradient clipping, L2 regularization và cơ chế dừng sớm cho thấy chiến lược huấn luyện của mô hình không chỉ tập trung vào việc học đặc trưng phân biệt, mà còn chú ý đến việc kiểm soát dao động tối ưu và hạn chế overfitting.

Nhìn chung, cấu hình huấn luyện này tạo thành một khung thực nghiệm gọn nhưng nhất quán cho CLEN, trong đó các tham số tối ưu hóa cốt lõi và cơ chế dừng sớm được phối hợp nhằm phục vụ mục tiêu nhận dạng cảm xúc khuôn mặt trong điều kiện dữ liệu thực tế.

**Lưu ý khi chuyển sang LaTeX:** phần 6.3 nên được trình bày dưới dạng bảng thực sự trong `main.tex`, thay vì giữ ở dạng Markdown, để đồng nhất với các bảng còn lại của bài báo.

# 7 Thực nghiệm và đánh giá

## 7.1 Thiết lập thực nghiệm

Phần thực nghiệm của nghiên cứu được xây dựng nhằm đánh giá hiệu năng của CLEN trên bộ dữ liệu nội bộ đã trình bày ở Section 5, đồng thời đối sánh với một số kiến trúc tiêu biểu trong bài toán phân loại ảnh và nhận dạng cảm xúc khuôn mặt. Bộ dữ liệu nội bộ gồm 22.504 ảnh, được chia thành ba tập train, validation và test theo tỉ lệ 75/15/10, tương ứng với 16.876 ảnh huấn luyện, 3.372 ảnh validation và 2.256 ảnh kiểm thử. Cách tổ chức này bảo đảm tính nhất quán với quy trình xây dựng dữ liệu đã mô tả trước đó, đồng thời tạo cơ sở để đánh giá các mô hình trong một khung thực nghiệm thống nhất ở mức dữ liệu và chỉ số.

Trong nghiên cứu này, CLEN được đối sánh với bốn mô hình gồm YOLOv11, EfficientNet-B0, MobileNetV2 và Mini-Xception. Nhóm mô hình này được lựa chọn nhằm đại diện cho một số hướng thiết kế tiêu biểu trong bài toán phân loại ảnh và nhận dạng cảm xúc khuôn mặt, bao gồm các backbone CNN phổ biến, các kiến trúc nhẹ hướng tới triển khai trên thiết bị tài nguyên hạn chế và các mô hình gọn nhẹ đã được sử dụng trong các nghiên cứu FER. Riêng YOLOv11 không có kết quả trên tập test trong cấu hình hiện tại, do đó kết quả YOLOv11 được giữ theo tập validation và được sử dụng như một mốc tham chiếu thực dụng, thay vì một đối chứng test-set hoàn toàn tương đương với các mô hình còn lại. Các chỉ số được sử dụng xuyên suốt quá trình đánh giá gồm Precision, Recall, F1-score và Accuracy, qua đó phản ánh đồng thời chất lượng phân loại tổng thể và mức độ ổn định của dự đoán trên dữ liệu thực tế có phân bố lớp không đồng đều.

Một điểm cần được làm rõ về protocol thực nghiệm là mỗi mô hình được đánh giá theo cấu hình vận hành phù hợp với thiết kế gốc của chính nó. Cụ thể, CLEN được giữ ở đầu vào 128×128 theo cấu hình đã chốt của mô hình trong thực nghiệm hiện tại, trong khi các baseline được giữ theo cấu hình nguyên bản tương ứng để phản ánh đúng hành vi của từng kiến trúc trong điều kiện sử dụng điển hình. Vì vậy, cách tổ chức đối sánh trong nghiên cứu này nên được hiểu như một phép đánh giá thực dụng giữa các mô hình trên cùng bộ dữ liệu nội bộ và cùng bộ chỉ số, nhưng không phải một phép kiểm soát tuyệt đối với đầu vào đồng nhất hoặc tập đánh giá hoàn toàn tương đương cho mọi kiến trúc.

Các thực nghiệm được thực hiện trên hệ thống phần cứng gồm bộ xử lý Intel Core i5-11400H, GPU NVIDIA RTX 3050 và 8GB RAM. Trên nền tảng này, phần tiếp theo sẽ trình bày chi tiết kết quả của từng mô hình trên bộ dữ liệu nội bộ, sau đó mở rộng sang đánh giá khả năng tổng quát hóa và hiệu năng thời gian thực của hệ thống đề xuất.

## 7.2 Kết quả trên bộ dữ liệu nội bộ

**Bảng 3.** So sánh kết quả giữa các mô hình trên bộ dữ liệu nội bộ.

| Mô hình | Precision (%) | Recall (%) | F1-score (%) | Accuracy (%) |
|---|---:|---:|---:|---:|
| YOLOv11 | 85,01 | 85,56 | 85,27 | 95,58 |
| EfficientNet-B0 | 85,59 | 88,59 | 87,41 | 86,92 |
| MobileNetV2 | 87,10 | 86,52 | 85,77 | 86,52 |
| Mini-Xception | 88,54 | 87,72 | 87,72 | 87,72 |
| **CLEN** | **94,68** | **94,73** | **94,68** | **94,70** |

Kết quả thực nghiệm trên bộ dữ liệu nội bộ cho thấy năm mô hình có sự khác biệt rõ rệt về cách cân bằng giữa các chỉ số đánh giá. YOLOv11 đạt Accuracy cao nhất với 95,58%, nhưng Precision, Recall và F1-score lần lượt là 85,01%, 85,56% và 85,27%. Điều này cho thấy mặc dù YOLOv11 có tỷ lệ dự đoán đúng tổng thể cao trên tập validation, mô hình chưa đạt mức cân bằng tốt giữa các chỉ số phản ánh chất lượng phân loại theo lớp. Cần lưu ý rằng kết quả YOLOv11 được báo cáo trên tập validation do không có tập test tương ứng trong cấu hình hiện tại, vì vậy mô hình này được sử dụng như một mốc tham chiếu thực dụng thay vì một đối chứng test-set hoàn toàn tương đương với các mô hình còn lại.

Trong nhóm baseline phân loại ảnh, EfficientNet-B0 đạt Precision 85,59%, Recall 88,59%, F1-score 87,41% và Accuracy 86,92%. Kết quả này cho thấy EfficientNet-B0 có Recall tương đối tốt trong nhóm baseline, nhưng Precision và F1-score vẫn thấp hơn đáng kể so với CLEN. MobileNetV2 đạt Precision 87,10%, Recall 86,52%, F1-score 85,77% và Accuracy 86,52%, phản ánh hiệu năng ở mức ổn định nhưng chưa tạo được lợi thế rõ rệt khi xét đồng thời các chỉ số. Mini-Xception đạt Precision 88,54%, Recall 87,72%, F1-score 87,72% và Accuracy 87,72%; đây là baseline có Precision và F1-score tốt nhất trong nhóm EfficientNet-B0, MobileNetV2 và Mini-Xception, cho thấy kiến trúc gọn nhẹ này vẫn là một đối chứng có ý nghĩa trong bài toán FER.

So với bốn mô hình đối sánh, CLEN đạt Precision 94,68%, Recall 94,73%, F1-score 94,68% và Accuracy 94,70%. Mặc dù Accuracy của CLEN thấp hơn mốc YOLOv11 trên validation, CLEN lại vượt trội ở ba chỉ số Precision, Recall và F1-score so với toàn bộ các mô hình còn lại trong Bảng 3. Khoảng cách này đặc biệt quan trọng trong bối cảnh dữ liệu cảm xúc có phân bố lớp không đồng đều, vì F1-score và sự cân bằng giữa Precision với Recall phản ánh tốt hơn khả năng phân loại ổn định trên nhiều lớp so với việc chỉ dựa vào Accuracy đơn lẻ.

Tổng hợp năm mô hình, YOLOv11 cho thấy ưu thế về Accuracy trên tập validation, Mini-Xception là baseline nhẹ có F1-score tốt nhất trong nhóm mô hình đối sánh truyền thống, EfficientNet-B0 có Recall khá cao trong nhóm baseline, còn MobileNetV2 duy trì hiệu năng ở mức trung bình. Trong khi đó, CLEN là mô hình đạt hiệu năng đồng đều nhất khi xét đồng thời Precision, Recall và F1-score. Kết quả này củng cố giả thuyết rằng việc kết hợp khả năng trích xuất đặc trưng cục bộ của các khối tích chập nhẹ với cơ chế mô hình hóa quan hệ toàn cục của Hybrid Transformer Blocks đã giúp CLEN cải thiện chất lượng biểu diễn, từ đó nâng cao hiệu quả phân loại trên bộ dữ liệu nội bộ của nghiên cứu.

Bên cạnh các chỉ số tổng hợp trong Bảng 3, ma trận nhầm lẫn được sử dụng như một phân tích bổ sung nhằm quan sát chi tiết hơn hành vi phân loại của từng mô hình trên các lớp cảm xúc. Phân tích này đặc biệt quan trọng trong bối cảnh bộ dữ liệu có sự chênh lệch giữa các lớp, trong đó lớp neutral chiếm tỷ lệ lớn hơn đáng kể so với các lớp còn lại. Nếu chỉ dựa vào Accuracy hoặc F1-score tổng hợp, có thể chưa thấy rõ mô hình đang phân loại ổn định trên nhiều lớp hay chủ yếu dựa vào các lớp có số lượng mẫu lớn.

Theo thứ tự lớp angry, disgust, fear, happy, neutral, sad, surprise và unknown, ma trận nhầm lẫn của CLEN cho thấy mô hình nhận diện rất ổn định ở một số lớp có tín hiệu biểu cảm rõ. Cụ thể, các lớp angry, disgust và surprise đều được phân loại đúng toàn bộ trong tập kiểm thử hiện tại, trong khi lớp fear đạt 190/194 mẫu đúng. Điều này cho thấy các đặc trưng biểu cảm có cường độ rõ hoặc có dấu hiệu hình thái đặc trưng được mô hình học tương đối tốt.

Các lỗi còn lại của CLEN tập trung chủ yếu quanh nhóm neutral, happy, sad và unknown. Các nhầm lẫn đáng chú ý gồm neutral bị dự đoán thành sad hoặc unknown, sad bị kéo về neutral, happy bị dự đoán thành neutral và unknown bị dự đoán thành neutral. Đây là xu hướng có thể lý giải trong bài toán nhận dạng cảm xúc khuôn mặt, do các biểu cảm cường độ thấp, biểu cảm không rõ ràng hoặc trạng thái khuôn mặt trung tính có thể chia sẻ nhiều đặc trưng hình thái tương tự nhau. Vì vậy, các nhầm lẫn này không nên được diễn giải như lỗi ngẫu nhiên đơn thuần, mà phản ánh độ khó nội tại của việc phân biệt các trạng thái cảm xúc có ranh giới thị giác mờ.

Khi so sánh với các mô hình CNN nhẹ như MobileNetV2 và Mini-Xception, CLEN cho thấy mức độ nhầm lẫn thấp hơn rõ rệt ở nhóm lớp dễ mơ hồ này. MobileNetV2 có xu hướng dự đoán nhiều mẫu happy, sad và unknown thành neutral, trong khi Mini-Xception cũng xuất hiện nhiều lỗi giữa neutral, happy, sad và unknown. Điều này cho thấy các baseline nhẹ có thể chịu ảnh hưởng mạnh hơn từ lớp chiếm ưu thế hoặc chưa tách biệt đủ tốt các biểu cảm cường độ thấp. Ngược lại, CLEN giảm mức độ tập trung lỗi vào neutral, qua đó cho thấy lợi ích của việc kết hợp đặc trưng cục bộ từ các khối tích chập với khả năng mô hình hóa quan hệ toàn cục của thành phần Transformer.

So với EfficientNet-B0, CLEN cũng thể hiện sự cân bằng tốt hơn ở các lớp happy, sad và unknown. EfficientNet-B0 vẫn đạt kết quả cao ở một số lớp, nhưng số mẫu happy, sad và unknown bị dự đoán thành neutral còn tương đối lớn. Điều này cho thấy mô hình pretrained mạnh không nhất thiết tạo ra phân bố lỗi tối ưu trên bộ dữ liệu nội bộ nếu không được thiết kế trực tiếp cho bối cảnh biểu cảm khuôn mặt có nhiều trạng thái mơ hồ. Trong khi đó, CLEN duy trì được độ ổn định tốt hơn giữa các lớp, phù hợp với kết quả Precision, Recall và F1-score đã trình bày ở Bảng 3.

Tổng hợp lại, phân tích ma trận nhầm lẫn cho thấy ưu thế của CLEN không chỉ nằm ở các chỉ số đánh giá tổng hợp, mà còn thể hiện ở cách mô hình phân bố lỗi hợp lý hơn trên từng lớp cảm xúc. Các lỗi còn lại chủ yếu tập trung ở các cặp lớp có ranh giới biểu cảm khó phân biệt, đặc biệt là neutral với sad hoặc unknown. Kết quả này củng cố nhận định rằng CLEN có khả năng học biểu diễn phân biệt tốt hơn trên dữ liệu cảm xúc thực tế, đồng thời vẫn cần được cải thiện thêm ở các trạng thái cảm xúc cường độ thấp hoặc không rõ ràng.

## 7.3 Đánh giá khả năng tổng quát hóa

Để đánh giá khả năng tổng quát hóa của CLEN ngoài bộ dữ liệu nội bộ, nghiên cứu tiếp tục kiểm tra mô hình trên ba bộ dữ liệu FER công khai được sử dụng rộng rãi trong cộng đồng, gồm FER-2013 [17], RAF-DB [18], [28] và AffectNet [19]. Việc lựa chọn ba benchmark này cho phép quan sát hành vi của mô hình trên các điều kiện dữ liệu có tính chất khác nhau: FER-2013 có độ phân giải thấp và nhiễu cao, RAF-DB có quy trình gán nhãn tương đối ổn định trên ảnh tự nhiên, còn AffectNet phản ánh môi trường in-the-wild với quy mô lớn và mức độ mất cân bằng lớp đáng kể. Vì vậy, kết quả trên ba bộ dữ liệu này có ý nghĩa như một kiểm tra bổ sung về mức độ chuyển giao của kiến trúc CLEN sang các miền dữ liệu ngoài tập nội bộ của nghiên cứu.

**Bảng 4.** So sánh độ chính xác giữa các phương pháp trên FER-2013, RAF-DB và AffectNet.

| FER-2013 |  | RAF-DB |  | AffectNet |  |
|---|---:|---|---:|---|---:|
| Method | Acc. | Method | Acc. | Method | Acc. |
| DenseNet121 [29] | 0,59 | Inception-V3 [29] | 0,58 | VGG-16 [30] | 0,51 |
| ResNet-50 [29] | 0,60 | AlexNet [28] | 0,68 | Deep CNN [31] | 0,52 |
| TouchyFeely [32] | 0,61 | Inception-V3 [33] | 0,79 | CLCM [34] | 0,54 |
| Custom CNN [35] | 0,62 | ResNet-50 [36] | 0,80 | EfficientNet-B0 [29] | 0,55 |
| Tiny XCEPTION [37] | 0,63 | **CLEN (đề xuất)** | **0,81** | ResNet-50 [29] | 0,55 |
| EfficientNet-B0 [29] | 0,63 | BaseDCNN [28] | 0,82 | DenseNet121 [29] | 0,58 |
| CLCM [34] | 0,63 | EfficientNet-B0 [38] | 0,84 | Inception-V3 [29] | 0,58 |
| Inception-V3 [29] | 0,65 | Custom CNN [39] | 0,84 | Custom CNN [39] | 0,61 |
| **CLEN (đề xuất)** | **0,67** | CLCM [34] | 0,84 | **CLEN (đề xuất)** | **0,70** |

Kết quả trong Bảng 4 cho thấy CLEN duy trì được hiệu năng ổn định trên cả ba bộ dữ liệu có mức độ khó khác nhau. Trên FER-2013, mô hình đạt Accuracy 0,67, cho thấy kiến trúc đề xuất vẫn có khả năng trích xuất đặc trưng hữu ích trong điều kiện ảnh grayscale độ phân giải thấp và chứa nhiều nhiễu. Trên RAF-DB, CLEN đạt Accuracy 0,81, phản ánh khả năng học biểu diễn phù hợp trên một bộ dữ liệu ảnh tự nhiên có chất lượng nhãn tốt hơn và mức độ đa dạng biểu cảm cao hơn. Trong khi đó, trên AffectNet, mô hình đạt Accuracy 0,70; kết quả này có ý nghĩa đáng chú ý vì AffectNet là một benchmark lớn, có độ đa dạng cao và phân bố lớp phức tạp hơn đáng kể so với nhiều bộ dữ liệu FER truyền thống.

Xét tổng thể, ba kết quả trên cho thấy CLEN không chỉ hoạt động tốt trên bộ dữ liệu nội bộ được xây dựng cho nghiên cứu này, mà còn có khả năng thích nghi ở mức khả quan khi chuyển sang các nguồn dữ liệu công khai với đặc điểm thu thập và phân bố khác nhau. Tuy nhiên, các kết quả này nên được diễn giải như bằng chứng về **khả năng tổng quát hóa thực nghiệm ở mức cạnh tranh**, thay vì như một cơ sở để khẳng định mô hình vượt trội tuyệt đối trên mọi benchmark FER. Sự khác biệt giữa các bộ dữ liệu về không gian nhãn, điều kiện thu thập, mức độ nhiễu và protocol đánh giá khiến việc đối chiếu chỉ số cần được đặt trong ngữ cảnh cụ thể của từng benchmark.

Từ góc nhìn học thuật, kết quả ở mục này củng cố nhận định rằng thiết kế lai của CLEN, kết hợp giữa trích xuất đặc trưng cục bộ bằng các khối tích chập nhẹ và mô hình hóa quan hệ toàn cục bằng attention, không chỉ phù hợp với dữ liệu nội bộ mà còn có giá trị chuyển giao nhất định trên các bộ dữ liệu công khai phổ biến. Đồng thời, việc mô hình vẫn duy trì được mức Accuracy tương đối ổn định trên FER-2013, RAF-DB và AffectNet cũng cho thấy hướng thiết kế của CLEN có tiềm năng ứng dụng ngoài một miền dữ liệu đơn lẻ, qua đó tạo nền tảng cho các phân tích sâu hơn về hành vi phân loại và tính khả thi triển khai ở các mục tiếp theo.

## 7.4 Hiệu năng thời gian thực

Bên cạnh chất lượng phân loại trên ảnh tĩnh, nghiên cứu đánh giá thêm khả năng vận hành thời gian thực của hệ thống CLEN trong một pipeline camera trực tiếp. Mục tiêu của thí nghiệm này không chỉ là đo thời gian suy luận riêng của mô hình phân loại, mà còn quan sát chi phí thực tế của toàn bộ luồng xử lý, bao gồm thu nhận khung hình, phát hiện khuôn mặt, chuẩn hóa vùng mặt, phân loại cảm xúc và hiển thị kết quả. Các phép đo được thực hiện sau giai đoạn warm-up nhằm hạn chế ảnh hưởng của dao động khởi tạo ban đầu.

**Bảng 5.** Hiệu năng thời gian thực của hệ thống demo CLEN.

| Chỉ số | Giá trị trung bình | Độ lệch chuẩn | Ghi chú |
|---|---:|---:|---|
| Inference time | 19,74 ms | ± 3,50 ms | Thời gian xử lý pipeline AI trên các frame được chọn để suy luận |
| System latency | 44,73 ms | ± 18,09 ms | Độ trễ vòng xử lý trên các frame có chạy suy luận |
| Average FPS | 29,99 FPS | -- | Tốc độ hiển thị trung bình của phiên demo realtime |
| Processed AI frames | 1320 | -- | Số frame có chạy suy luận sau giai đoạn warm-up |

Trong thiết lập đo hiện tại, pipeline sử dụng profile `Optimized realtime`, trong đó hệ thống thực hiện suy luận trên một frame sau mỗi hai frame trung gian, detector width được đặt bằng 416 và kích thước suy luận của YOLO là 320. Thí nghiệm được chạy trên môi trường có GPU NVIDIA GeForce RTX 3050 Laptop GPU cho thành phần phát hiện khuôn mặt YOLOv11, trong khi mô hình CLEN được suy luận bằng TFLite trong cùng pipeline. Cấu hình này phản ánh một kịch bản vận hành ưu tiên độ phản hồi realtime của hệ thống, thay vì đánh giá ở cấu hình detector lớn nhất hoặc trong điều kiện tải tối đa.

Kết quả trong Bảng 5 cho thấy thời gian xử lý trung bình của pipeline AI trên các frame được chọn để suy luận đạt 19,74 ms, với độ lệch chuẩn 3,50 ms. Điều này cho thấy thành phần suy luận chính của hệ thống có mức dao động tương đối thấp trong phiên đo. Đồng thời, tốc độ hiển thị trung bình đạt 29,99 FPS, xấp xỉ ngưỡng 30 FPS thường được sử dụng trong các ứng dụng video thời gian thực. Cần nhấn mạnh rằng inference time và FPS phản ánh hai khía cạnh khác nhau: inference time đo chi phí xử lý AI trên các frame có chạy suy luận, trong khi FPS phản ánh tốc độ vận hành tổng thể của demo, bao gồm thu nhận khung hình, tái sử dụng kết quả ở các frame trung gian, hiển thị OpenCV và các chi phí phụ trợ khác.

Độ trễ hệ thống trung bình đạt 44,73 ms, cho thấy pipeline có khả năng phản hồi nhanh trong điều kiện thử nghiệm hiện tại. Tuy nhiên, độ lệch chuẩn 18,09 ms cũng cho thấy độ trễ vẫn có dao động giữa các frame, có thể chịu ảnh hưởng bởi camera, backend OpenCV, bộ phát hiện khuôn mặt và chi phí hiển thị. Do đó, kết quả này nên được diễn giải như bằng chứng thực nghiệm về khả năng vận hành gần thời gian thực của pipeline trong một cấu hình phần cứng cụ thể, thay vì một cam kết độ trễ cố định cho mọi môi trường triển khai.

Nhìn chung, kết quả realtime cho thấy CLEN có thể được tích hợp vào một pipeline nhận dạng cảm xúc khuôn mặt trực tiếp với tốc độ hiển thị xấp xỉ 30 FPS và độ trễ trung bình thấp khi kết hợp với bộ phát hiện khuôn mặt được tăng tốc bằng GPU. Điều này củng cố tính khả thi ban đầu của hệ thống trong các kịch bản edge-AI có hỗ trợ phần cứng tăng tốc. Tuy vậy, để khẳng định khả năng triển khai rộng rãi trên thiết bị biên tài nguyên thấp, cần có thêm đánh giá trên các nền tảng chuyên dụng như thiết bị CPU-only, Jetson hoặc các phần cứng có NPU.

## 7.5 Thảo luận

Các kết quả thực nghiệm cho thấy đóng góp chính của CLEN không chỉ nằm ở một chỉ số đơn lẻ, mà ở sự cân bằng giữa chất lượng phân loại, khả năng tổng quát hóa và tính khả thi khi tích hợp vào pipeline thời gian thực. Trên bộ dữ liệu nội bộ, CLEN đạt Precision, Recall và F1-score cao hơn các mô hình đối sánh, trong khi vẫn duy trì Accuracy ở mức cao. Điều này đặc biệt có ý nghĩa trong bối cảnh dữ liệu cảm xúc có phân bố lớp không đồng đều, vì các chỉ số Precision, Recall và F1-score phản ánh tốt hơn mức độ ổn định của mô hình trên nhiều lớp so với Accuracy đơn lẻ. Kết quả của YOLOv11 cần được diễn giải thận trọng hơn, do mô hình này hiện được báo cáo trên tập validation và không được xem như một đối chứng test-set hoàn toàn tương đương với các mô hình phân loại còn lại.

Từ góc nhìn kiến trúc, kết quả đạt được củng cố giả thuyết rằng việc kết hợp đặc trưng cục bộ và quan hệ toàn cục là phù hợp với bài toán nhận dạng cảm xúc khuôn mặt. Các khối tích chập nhẹ giúp mô hình khai thác những tín hiệu hình thái cục bộ như vùng mắt, miệng và lông mày, trong khi thành phần attention/Transformer hỗ trợ mô hình hóa quan hệ giữa các vùng mặt ở mức toàn cục. Cách tiếp cận này nhất quán với định hướng của các kiến trúc lai nhẹ như MobileViT [20] và các biến thể được điều chỉnh cho FER như LiteFER [8], nhưng trong nghiên cứu này được đặt trong một pipeline hoàn chỉnh thay vì chỉ đánh giá trên ảnh khuôn mặt đã được cắt sẵn. Phân tích ma trận nhầm lẫn cũng cho thấy lợi thế của CLEN rõ hơn ở nhóm lớp có ranh giới biểu cảm mờ như neutral, happy, sad và unknown, dù đây vẫn là nhóm cần tiếp tục cải thiện trong các nghiên cứu tiếp theo.

Việc sử dụng Categorical Focal Loss cũng đóng vai trò hỗ trợ quan trọng trong bối cảnh dữ liệu mất cân bằng. Lớp neutral chiếm tỷ lệ lớn nhất trong bộ dữ liệu nội bộ, trong khi các cảm xúc còn lại có số lượng mẫu thấp hơn và có mức độ khó khác nhau. Trong điều kiện đó, một hàm mất mát tập trung hơn vào các mẫu khó giúp hạn chế việc mô hình bị chi phối quá mức bởi các lớp phổ biến. Tuy nhiên, kết quả hiện tại chưa cho phép tách riêng mức đóng góp của Focal Loss so với các thành phần khác như kiến trúc lai, tiền xử lý ảnh hoặc chiến lược gán nhãn. Vì vậy, vai trò của Focal Loss trong nghiên cứu này nên được hiểu như một thành phần hợp lý trong cấu hình huấn luyện tổng thể, thay vì một yếu tố đã được chứng minh độc lập bằng ablation.

Một điểm khác biệt quan trọng của nghiên cứu là CLEN được đánh giá trong một pipeline end-to-end có sử dụng YOLOv11 [12] để phát hiện khuôn mặt. Điều này giúp kết quả gần hơn với điều kiện triển khai thực tế so với các thiết lập chỉ đánh giá trên ảnh khuôn mặt đã được chuẩn hóa trước. Kết quả realtime cho thấy pipeline có thể đạt tốc độ hiển thị xấp xỉ 30 FPS và độ trễ trung bình thấp trong cấu hình phần cứng có hỗ trợ GPU cho detector. Tuy vậy, đây vẫn là kết quả của một profile vận hành cụ thể, với cơ chế bỏ qua frame và kích thước detector đã được tối ưu cho demo realtime. Do đó, kết quả này chứng minh tính khả thi ban đầu của hệ thống trong môi trường edge-AI có tăng tốc phần cứng, nhưng chưa đủ để khẳng định khả năng triển khai rộng rãi trên mọi thiết bị biên tài nguyên thấp.

Kết quả trên FER-2013 [17], RAF-DB [18] và AffectNet [19] cho thấy CLEN có khả năng chuyển giao nhất định sang các miền dữ liệu ngoài bộ dữ liệu nội bộ. Tuy nhiên, các benchmark này khác nhau đáng kể về điều kiện thu thập, chất lượng ảnh, không gian nhãn và protocol đánh giá. Vì vậy, các kết quả tổng quát hóa nên được diễn giải như bằng chứng thực nghiệm về mức độ cạnh tranh của kiến trúc đề xuất, thay vì một kết luận rằng CLEN vượt trội tuyệt đối trên mọi bộ dữ liệu FER. Cách diễn giải này cũng phù hợp với mục tiêu của nghiên cứu: xây dựng một mô hình lai nhẹ có thể cân bằng giữa độ chính xác, chi phí tính toán và khả năng tích hợp vào pipeline thời gian thực.

Nghiên cứu hiện tại vẫn còn một số hạn chế cần được nhìn nhận rõ. Thứ nhất, bộ dữ liệu nội bộ có bối cảnh thu thập gần với môi trường ứng dụng mục tiêu nhưng hiện chưa được công bố rộng rãi, do đó khả năng tái lập độc lập của cộng đồng còn hạn chế. Thứ hai, nghiên cứu chưa thực hiện đầy đủ các thí nghiệm ablation để tách riêng ảnh hưởng của từng thành phần như Hybrid Transformer Blocks, CLAHE, Focal Loss hoặc lớp unknown. Thứ ba, các kết quả realtime mới được đo trên một cấu hình phần cứng và một profile suy luận cụ thể; khi thay đổi số lượng khuôn mặt, kích thước detector, điều kiện ánh sáng hoặc nền tảng phần cứng, FPS và latency có thể thay đổi đáng kể. Cuối cùng, các baseline trong nghiên cứu được giữ theo cấu hình vận hành phù hợp với từng mô hình, nên kết quả đối sánh có giá trị thực dụng nhưng không phải một phép kiểm soát tuyệt đối với mọi yếu tố đầu vào.

Từ các quan sát trên, các hướng phát triển tiếp theo nên tập trung vào bốn khía cạnh. Một là mở rộng và chuẩn hóa bộ dữ liệu để tăng khả năng tái lập và kiểm chứng độc lập. Hai là thực hiện ablation có kiểm soát nhằm đánh giá riêng vai trò của kiến trúc lai, hàm mất mát, tiền xử lý và chiến lược nhãn. Ba là đánh giá pipeline realtime trên nhiều nền tảng phần cứng hơn, bao gồm CPU-only, Jetson hoặc thiết bị có NPU, để xác định rõ hơn mức độ phù hợp của CLEN trong các kịch bản edge-AI. Bốn là bổ sung các cơ chế ổn định theo thời gian trên chuỗi video, nhằm giảm dao động dự đoán giữa các frame liên tiếp và cải thiện độ tin cậy khi triển khai trong môi trường thực tế.

## 8 Kết luận

Nghiên cứu này đề xuất CLEN, một kiến trúc mạng nơ-ron lai nhẹ cho bài toán nhận dạng cảm xúc khuôn mặt trong điều kiện thời gian thực. Thay vì chỉ đánh giá mô hình trên ảnh khuôn mặt đã được cắt sẵn, nghiên cứu đặt CLEN trong một pipeline hoàn chỉnh gồm phát hiện khuôn mặt bằng YOLOv11, chuẩn hóa vùng mặt, tiền xử lý ảnh và phân loại cảm xúc. Cách tiếp cận này giúp đánh giá mô hình gần hơn với điều kiện triển khai thực tế, nơi chất lượng phân loại cần được xem xét đồng thời với độ trễ, tốc độ hiển thị và chi phí xử lý của toàn bộ hệ thống.

Trên bộ dữ liệu nội bộ gồm 22.504 ảnh, CLEN đạt Precision 94,68%, Recall 94,73%, F1-score 94,68% và Accuracy 94,70%, cho thấy khả năng cân bằng tốt giữa độ chính xác và độ ổn định của các chỉ số đánh giá. Phân tích ma trận nhầm lẫn cho thấy mô hình nhận diện tốt các lớp có tín hiệu biểu cảm rõ, đồng thời giảm mức độ nhầm lẫn ở một số nhóm cảm xúc dễ mơ hồ so với các baseline nhẹ. Khi đánh giá trên các bộ dữ liệu công khai, CLEN đạt Accuracy 0,67 trên FER-2013, 0,81 trên RAF-DB và 0,70 trên AffectNet, cho thấy khả năng tổng quát hóa ở mức khả quan trên các miền dữ liệu khác nhau.

Bên cạnh hiệu năng phân loại, thử nghiệm realtime cho thấy hệ thống demo đạt 29,99 FPS, inference time trung bình 19,74 ms và system latency trung bình 44,73 ms trong profile `Optimized realtime`. Kết quả này cho thấy CLEN có thể được tích hợp vào một pipeline camera trực tiếp với độ phản hồi gần thời gian thực khi kết hợp với bộ phát hiện khuôn mặt được tăng tốc bằng GPU. Tuy nhiên, các kết quả này vẫn cần được diễn giải trong giới hạn của cấu hình phần cứng, profile suy luận và protocol đánh giá hiện tại.

Trong tương lai, nghiên cứu có thể được mở rộng theo một số hướng. Thứ nhất, bộ dữ liệu nội bộ cần được chuẩn hóa và mở rộng để tăng khả năng tái lập độc lập. Thứ hai, các thí nghiệm ablation nên được thực hiện nhằm đánh giá riêng đóng góp của kiến trúc lai, Focal Loss, CLAHE và lớp unknown. Thứ ba, pipeline realtime cần được kiểm thử trên nhiều nền tảng phần cứng hơn, bao gồm CPU-only, Jetson hoặc thiết bị có NPU, để đánh giá rõ hơn khả năng triển khai trên thiết bị biên. Cuối cùng, việc bổ sung cơ chế ổn định dự đoán theo chuỗi thời gian có thể giúp giảm dao động giữa các frame và nâng cao độ tin cậy của hệ thống trong môi trường thực tế.

## 9 Tài liệu

[1] M. Sajjad, F. U. M. Ullah, M. Ullah, G. Christodoulou, F. A. Cheikh, M. Hijji, K. Muhammad, and J. J. P. C. Rodrigues, “A comprehensive survey on deep facial expression recognition: challenges, applications, and future guidelines,” *Alexandria Engineering Journal*, vol. 68, pp. 817–840, 2023.

[2] T. Kopalidis, V. Solachidis, N. Vretos, and P. Daras, “Advances in facial expression recognition: a survey of methods, benchmarks, models, and datasets,” *Information*, vol. 15, no. 3, p. 135, 2024.

[3] H. Chouhayebi, M. A. Mahraz, J. Riffi, H. Tairi, and N. Alioua, “Human emotion recognition based on spatio-temporal facial features using HOG-HOF and VGG-LSTM,” *Computers*, vol. 13, no. 4, p. 101, 2024.

[4] S. Minaee, M. Minaei, and A. Abdolrashidi, “Deep-emotion: Facial expression recognition using attentional convolutional network,” *Sensors*, vol. 21, no. 9, p. 3046, 2021.

[5] M.-I. Georgescu, R. T. Ionescu, and M. Popescu, “Local learning with deep and handcrafted features for facial expression recognition,” *IEEE Access*, vol. 7, pp. 64827–64836, 2019.

[6] O. Arriaga, M. Valdenegro-Toro, and P. Plöger, “Real-time convolutional neural networks for emotion and gender classification,” *arXiv preprint arXiv:1710.07557*, 2017.

[7] R. Singh, H. Sharma, N. K. Mehta, A. Vohra, and S. Singh, “EfficientNet for human FER using transfer learning,” *ICTACT Journal on Soft Computing*, vol. 13, no. 1, 2022.

[8] X. Yang, Z. Lan, N. Wang, J. Li, Y. Wang, and Y. Meng, “LiteFER: An approach based on MobileViT expression recognition,” *Sensors*, vol. 24, no. 18, p. 5868, 2024.

[9] G. I. Tutuianu, Y. Liu, A. Alamäki, and J. Kauttonen, “Benchmarking deep facial expression recognition: An extensive protocol with balanced dataset in the wild,” *Engineering Applications of Artificial Intelligence*, vol. 136, p. 108983, 2024.

[10] S. Deshmukh, M. Patwardhan, and A. Mahajan, “Survey on real-time facial expression recognition techniques,” *IET Biometrics*, vol. 5, no. 3, pp. 155–163, 2016.

[11] Ultralytics, “Trang chủ,” 2025. [Online]. Available: https://docs.ultralytics.com/vi/

[12] Ultralytics, “Ultralytics YOLO11,” 2025. [Online]. Available: https://docs.ultralytics.com/vi/models/yolo11/

[13] Ultralytics, “YOLO12: Object detection tập trung vào attention,” 2025. [Online]. Available: https://docs.ultralytics.com/vi/models/yolo12/

[14] H. Ogawa, A. Sang-ngenchai, and M. Nakazawa, “Comparative study of recognition for student attention analysis: YOLO-based face detection in classroom environments,” in *International Symposium on Grids & Clouds (ISGC2025)*, 2025, p. 19.

[15] A. Noor, H. Almukhalfi, A. Souza, and T. H. Noor, “Harnessing YOLOv11 for enhanced detection of typical autism spectrum disorder behaviors through body movements,” *Diagnostics*, vol. 15, no. 14, p. 1786, 2025.

[16] L. H. G. Vi, “lehoanggiavi/CLEN,” 2025. [Online]. Available: https://github.com/lehoanggiavi/CLEN

[17] I. J. Goodfellow et al., “Challenges in representation learning: A report on three machine learning contests,” in *International Conference on Neural Information Processing*, 2013, pp. 117–124.

[18] S. Li, W. Deng, and J. Du, “Reliable crowdsourcing and deep locality-preserving learning for expression recognition in the wild,” in *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition*, 2017, pp. 2852–2861.

[19] A. Mollahosseini, B. Hasani, and M. H. Mahoor, “AffectNet: A database for facial expression, valence, and arousal computing in the wild,” *IEEE Transactions on Affective Computing*, vol. 10, no. 1, pp. 18–31, 2017.

[20] S. Mehta and M. Rastegari, “MobileViT: Light-weight, general-purpose, and mobile-friendly vision transformer,” 2022.

[21] J. Wang and Z. Zhang, “Facial expression recognition in online course using light-weight vision transformer via knowledge distillation,” in *Pacific Rim International Conference on Artificial Intelligence*, 2023, pp. 247–253.

[22] I. N. Alam, I. H. Kartowisastro, and P. Wicaksono, “Transfer learning technique with EfficientNet for facial expression recognition system,” *Revue d'Intelligence Artificielle*, vol. 36, no. 4, 2022.

[23] A. K. Ulandari, F. Bimantoro, and I. G. P. S. Wijaya, “Real time student emotion detection using YOLOv5,” *Edumatic: Jurnal Pendidikan Informatika*, vol. 8, no. 1, pp. 222–231, 2024.

[24] A. A. S. Chan, M. F. L. Abdullah, S. M. Mustam, F. A. Poad, and A. Joret, “Face detection with YOLOv7: A comparative study of YOLO-based face detection models,” in *2024 International Conference on Green Energy, Computing and Sustainable Technology (GECOST)*, 2024, pp. 105–109.

[25] J. Jayachitra, R. Ragul, and C. R. Krishna, “Next-generation public safety system for real-time crowd and weapon detection using YOLOv11 with automated alerts,” in *2025 3rd International Conference on Advancement in Computation & Computer Technologies (InCACCT)*, 2025, pp. 767–772.

[26] P. Ekman, “An argument for basic emotions,” *Cognition & Emotion*, vol. 6, pp. 169–200, 1992.

[27] A. Al-Sabaawi, H. M. Ibrahim, Z. M. Arkah, M. Al-Amidie, and L. Alzubaidi, “Amended convolutional neural network with global average pooling for image classification,” in *International Conference on Intelligent Systems Design and Applications*, 2020, pp. 171–180.

[28] L. Shan and W. Deng, “Reliable crowdsourcing and deep locality-preserving learning for unconstrained facial expression recognition,” *IEEE Transactions on Image Processing*, vol. 28, no. 1, pp. 356–370, 2018.

[29] C.-T. Yen and K.-H. Li, “Discussions of different deep transfer learning models for emotion recognitions,” *IEEE Access*, vol. 10, pp. 102860–102875, 2022.

[30] Y. Li, J. Zeng, S. Shan, and X. Chen, “Patch-gated CNN for occlusion-aware facial expression recognition,” in *2018 24th International Conference on Pattern Recognition (ICPR)*, 2018, pp. 2209–2214.

[31] T. Q. Ngo and S. Yoon, “Facial expression recognition on static images,” in *International Conference on Future Data and Security Engineering*, 2019, pp. 640–647.

[32] D. Amin, P. Chase, and K. Sinha, “Touchy Feely: An emotion recognition challenge,” Stanford University, 2017.

[33] Y. Ma and C. Huang, “Facial expression recognition based on deep learning and attention mechanism,” in *Proceedings of the 3rd International Conference on Advanced Information Science and System*, 2021, pp. 1–6.

[34] M. C. Gursesli, S. Lombardi, M. Duradoni, L. Bocchi, A. Guazzini, and A. Lanata, “Facial emotion recognition (FER) through custom lightweight CNN model: performance evaluation in public datasets,” *IEEE Access*, vol. 12, pp. 45543–45559, 2024.

[35] L. Mozaffari, M. M. Brekke, B. Gajaruban, D. Purba, and J. Zhang, “Facial expression recognition using deep neural network,” in *2023 3rd International Conference on Applied Artificial Intelligence (ICAPAI)*, 2023, pp. 1–9.

[36] S. Xie, M. Li, S. Liu, and X. Tang, “ResNet with attention mechanism and deformable convolution for facial expression recognition,” in *2021 4th International Conference on Information Communication and Signal Processing (ICICSP)*, 2021, pp. 389–393.

[37] T. Raksarikorn and T. Kangkachit, “Facial expression classification using deep extreme inception networks,” in *2018 15th International Joint Conference on Computer Science and Software Engineering (JCSSE)*, 2018, pp. 1–5.

[38] A. A. H. Qutub and Y. Atay, “Deep learning approaches for classification of emotion recognition based on facial expressions,” *Nexo Revista Científica*, vol. 36, no. 05, pp. 1–18, 2023.

[39] J. L. Gómez-Sirvent, F. López de la Rosa, M. T. López, and A. Fernández-Caballero, “Facial expression recognition in the wild for low-resolution images using voting residual network,” *Electronics*, vol. 12, no. 18, p. 3837, 2023.

[40] P. Lucey et al., “The extended Cohn-Kanade dataset (CK+): A complete dataset for action unit and emotion-specified expression,” in *CVPR Workshops*, 2010, pp. 94–101.

[41] M. Lyons, S. Akamatsu, M. Kamachi, and J. Gyoba, “Coding facial expressions with Gabor wavelets,” in *IEEE International Conference on Automatic Face and Gesture Recognition*, 1998, pp. 200–205.

[42] A. Dhall, R. Goecke, S. Lucey, and T. Gedeon, “Static facial expression analysis in tough conditions: Data, evaluation protocol and benchmark,” in *ICCV Workshops*, 2011, pp. 2106–2112.

[43] Z. Zhang et al., “From facial expression recognition to interpersonal relation prediction,” *International Journal of Computer Vision*, vol. 126, no. 5, pp. 550–569, 2018.

## Ghi chú

- Bảng 3 hiện dùng cho mục 7.2, không thuộc 7.1.
- Nếu sau này chuyển sang LaTeX, cần giữ đúng thứ tự: giới thiệu ngắn của 7.2 → bảng kết quả → phân tích sau bảng.
- Phân tích ma trận nhầm lẫn đã được tích hợp vào mục 7.2, không tách thành mục 7.4 riêng.
- Mục 7.4, 7.5, 8 và 9 đã được viết ở draft; Section 8–9 cần người dùng duyệt trước khi chuyển sang LaTeX.

*** END OF FILE ***

