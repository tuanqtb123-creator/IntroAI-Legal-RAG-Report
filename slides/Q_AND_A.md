# Câu hỏi phản biện gợi ý

## 1. Vì sao chọn RAG thay vì chỉ dùng LLM?

Bài toán cần nguồn pháp luật có thể đối chiếu. Truy hồi cho phép lấy căn cứ
từ corpus và gắn văn bản/Điều cụ thể với câu trả lời, đồng thời cập nhật kho
ngoài mà không bắt buộc huấn luyện lại LLM. RAG vẫn có thể sai ở truy hồi,
chọn ngữ cảnh hoặc trả lời; có citation không tự chứng minh đúng pháp lý.
Nhóm vận dụng pipeline, không tái hiện huấn luyện đầu cuối của Lewis et al.

## 2. Vì sao chọn Hybrid?

BM25 khai thác thuật ngữ, dense khai thác biểu diễn ngữ nghĩa. Trên 25 câu có
đáp án của bộ cơ sở, Hybrid có MRR@10 0,973 và Hit@1 0,960, cao hơn từng nhánh
trong pipeline được đo. Heuristic, xếp hạng Điều và parent vẫn được giữ chung.
Đó là bằng chứng trong phạm vi bộ phát triển, không phải kết luận mọi corpus
hoặc mọi câu hỏi đều cần Hybrid hay có khác biệt chắc chắn về thống kê.

## 3. BM25 và dense khác nhau thế nào?

BM25 dùng thống kê token, không cần embedding học trước; nó mạnh với từ khóa
và định danh rõ. Dense so vector câu hỏi với vector tài liệu được mã hóa từ
mô hình có sẵn; nó có thể liên hệ diễn đạt gần nghĩa nhưng cũng nhầm các quy
định cùng chủ đề. MiniLM trong kết quả chính khác HashingEmbedder của đường
chạy nhẹ: hashing không phải mô hình ngữ nghĩa đã học và không được dùng để so
với vector tài liệu MiniLM khác chữ ký.

## 4. RRF làm gì, khác heuristic reranking ra sao?

RRF cộng đóng góp `1/(60 + rank)` từ các danh sách có ứng viên; thứ hạng bắt
đầu từ 1, trọng số hai nhánh bằng nhau. Nó tránh cộng trực tiếp hai thang điểm
khác nhau. Heuristic sau đó chấm lại bằng điểm đã chuẩn hóa, coverage, tiêu
đề, cụm và ý định câu hỏi. Hai bước không phải cùng một công thức và không
phải reranker neural được huấn luyện trong thực nghiệm chính.

## 5. Vì sao chia chunk theo Điều/Khoản và còn giữ parent?

Điều/Khoản giữ được cấu trúc quy phạm tốt hơn một mảnh cắt tùy ý. Chunk nhỏ
giúp tìm kiếm tập trung; overlap giảm mất thông tin ở ranh giới. Parent giữ
toàn Điều để bổ sung các điều kiện lân cận khi trả lời. Tuy nhiên baseline
theo ký tự có nhiều chunk dài so với encoder; chia token là phương án cần
đánh giá với chỉ mục tương ứng, không được coi là nguồn gốc baseline cũ.

## 6. Extractive khác LLM và fallback thế nào?

Extractive chọn câu từ nguồn; LLM diễn đạt theo ngữ cảnh và qua kiểm tra marker/
claim guard. Khi đầu ra không đạt hoặc dịch vụ lỗi, fallback trả bằng extractive.
Fallback có thể đã tốn token và thời gian gọi LLM. Guard là kiểm tra heuristic,
không hiểu đầy đủ suy luận pháp lý. Trong 99 câu, artifact ghi 93 hàng có gọi,
81 đầu ra cuối LLM, 12 fallback và sáu bỏ gọi do tuyến tra Điều trực tiếp;
không diễn giải tất cả các cột đó thành những nhóm loại trừ nhau.

## 7. Recall@10 bằng 1 mà hệ thống vẫn sai được không?

Có. Recall@10 trong phần mềm là hit rate nhị phân: chỉ cần có một Điều vàng
trong top-10. Điều đó không bảo đảm chọn đúng nguồn để trả lời, tìm đủ mọi
Điều hoặc giữ đúng Khoản. q25 có Điều 47 trong danh sách nhưng trích Điều
204; r05 tìm đúng Điều 112 nhưng thiếu 05 ngày. MRR/Hit@1, citation và chỉ số
nội dung chẩn đoán những tầng khác nhau. Joint strict vẫn là phối hợp proxy.

## 8. Vì sao LLM không luôn tốt hơn? Tại sao ghi F1 0,731 thay 0,732?

LLM có thể diễn đạt tốt nhưng thêm ý, thiếu thông tin hoặc bị guard loại.
Trên bộ cơ sở, F1/joint của cấu hình LLM có fallback thấp hơn extractive;
trên bộ diễn đạt khó, joint lại tăng. Không thể suy từ một bộ sang mọi LLM.
Riêng F1 LLM/robustness tính chính xác từ 18 tập citation là 79/108 =
0,731481…, làm tròn một lần thành 0,731. Giá trị 0,7315 trong tổng hợp đã
được làm tròn bốn chữ số; làm tròn tiếp nó thành 0,732 là làm tròn hai lần.
Hình chất lượng trên slide dùng bộ cơ sở, không phải robustness.

## 9. Nếu hỏi văn bản không có trong corpus thì hệ thống làm gì?

Thiết kế có ngưỡng và thông báo thiếu căn cứ, nhánh LLM có thêm guard; nhưng
hành vi thực chưa luôn đúng. Trên ngoài miền khó, tỷ lệ không khẳng định là
6/27 ở extractive và 21/27 ở cấu hình LLM. Ca o08 trả sai phiên bản cho thấy
ngưỡng chưa thay thế kiểm tra năm/số hiệu. Trên câu mơ hồ, quy tắc chấm còn
chấp nhận từ chối chung, nên 1/10 và 2/10 không chứng minh hỏi làm rõ hữu ích.

## 10. Hạn chế quan trọng nhất và ưu tiên tiếp theo?

Corpus hữu hạn, chưa quản lý đầy đủ hiệu lực/phiên bản; dữ liệu đánh giá nhỏ
và tự xây dựng, bộ cơ sở đã tham gia tinh chỉnh. Chưa có test độc lập và chấm
nghĩa pháp lý quy mô lớn. Ưu tiên là đóng băng một tập test do người độc lập
gán nhãn, kiểm tra phiên bản, giữ đúng Khoản/Điểm và bổ sung bước hỏi lại.
Độ trễ chỉ là một lượt tuần tự sau warmup trên T4; chưa suy ra tốc độ CPU,
tải đồng thời hoặc bảo đảm vận hành. Không nên bắt đầu bằng huấn luyện lớn
khi dữ liệu và tiêu chí đánh giá còn chưa chắc chắn.
