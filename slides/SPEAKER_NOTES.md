# Speaker notes — 26 slide

Mục tiêu **20 phút 20 giây** phần trình bày, linh hoạt 19–21 phút. Phần trình diễn
trực tiếp do người thuyết trình tự bố trí ngoài bộ slide; không có kịch bản
hoặc thao tác demo ở đây. Ngân sách này chưa phải thời lượng diễn tập đã đo.

## Phân công ba người thuyết trình và một người demo

| Vai trò | Phạm vi | Trách nhiệm | Thời lượng |
| --- | --- | --- | ---: |
| **Người 1 — Thuyết trình** | Slide **1–8** | Bài toán, mục tiêu, RAG, BM25, Dense, Hybrid và RRF | **6:30** |
| **Người 2 — Thuyết trình** | Slide **9–16** | Dữ liệu, chunking/parent, kiến trúc, xử lý câu hỏi, hai chế độ trả lời và giao diện | **6:15** |
| **Người 3 — Thuyết trình** | Slide **17–26** | Thiết lập, kết quả thực nghiệm, phân tích lỗi, hạn chế và kết luận | **7:35** |
| **Người 4 — Demo** | Ngoài slide, **sau slide 16** | Chuẩn bị và vận hành ứng dụng, trình diễn chức năng và giải thích căn cứ/giới hạn | **Khoảng 6:00** |

**Thứ tự lên trình bày: Người 1 → Người 2 → Người 4 → Người 3.**
Các nhãn Người 1–4 là vai trò để nhóm gán tên thành viên, không mặc định
theo thứ tự danh sách trên bìa.

| Mốc toàn buổi, với demo 6 phút | Người phụ trách |
| --- | --- |
| 0:00–6:30 | Người 1, slide 1–8 |
| 6:30–12:45 | Người 2, slide 9–16 |
| 12:45–18:45 | Người 4, demo ngoài slide |
| 18:45–26:20 | Người 3, slide 17–26 |

Tổng khoảng **26 phút 20 giây**, chưa tính phản biện. Các mốc trong tiêu đề từng
slide bên dưới vẫn là đồng hồ **20 phút 20 giây phần slide**, không cộng thời gian
demo; mốc toàn buổi của slide 17–26 cộng thêm thời lượng demo thực tế.

Chuẩn bị và phản biện theo phần: Người 1 nắm công thức/nguyên lý truy hồi;
Người 2 nắm thiết kế và luồng xử lý; Người 3 nắm metric, mẫu số và giới hạn
kết quả; Người 4 kiểm tra môi trường và ứng dụng trước buổi bảo vệ. Khi
được hỏi, người phụ trách nội dung trả lời trước, các thành viên khác bổ sung.
Phần demo do Người 4 tự chuẩn bị; tài liệu này chỉ xác định vị trí và bàn giao,
không bổ sung kịch bản thao tác demo.

| Phần | Slide | Thời lượng | Mốc kết thúc |
| --- | --- | ---: | ---: |
| Giới thiệu | 1–4 | 2:00 | 2:00 |
| Lý thuyết | 5–8 | 4:30 | 6:30 |
| Dữ liệu và thiết kế | 9–13 | 4:30 | 11:00 |
| Triển khai | 14–16 | 1:45 | 12:45 |
| Thực nghiệm | 17–24 | 6:50 | 19:35 |
| Kết luận và cảm ơn | 25–26 | 0:45 | 20:20 |

## 1. Tên đề tài, nhóm 16 và thành viên — 0:25 (0:00–0:25)

**Người trình bày:** Người 1.

**Mục tiêu:** giới thiệu đề tài và nhóm.

**Lời nói:** Thưa thầy và các bạn, nhóm 16 xin trình bày hệ thống hỏi đáp văn
bản pháp luật Việt Nam bằng RAG. Nhóm gồm bốn thành viên trên slide. Chúng
em đi từ bài toán và phương pháp, đến thiết kế, triển khai rồi đánh giá. Điểm
xuyên suốt là tìm đúng nguồn chưa đủ để trả lời đúng.

**Chuyển:** Sau đây là bố cục bốn chương của bài trình bày.

## 2. Nội dung trình bày — 0:20 (0:25–0:45)

**Người trình bày:** Người 1.

**Mục tiêu:** giới thiệu mạch bốn chương.

**Lời nói:** Bài trình bày gồm bốn chương. Đầu tiên là bài toán và cơ sở lý thuyết. Tiếp theo, nhóm trình bày dữ liệu và thiết kế hệ thống, rồi cách triển khai. Cuối cùng là kết quả thực nghiệm, giới hạn và kết luận.

**Chuyển:** Trước hết, nhóm bắt đầu với tổng quan và cơ sở lý thuyết.

## 3. Chương 1: Tổng quan và cơ sở lý thuyết — 0:05 (0:45–0:50)

**Người trình bày:** Người 1.

**Mục tiêu:** giới thiệu chương.

**Lời nói:** Trước hết, nhóm trình bày bài toán và các phương pháp truy hồi làm nền tảng cho hệ thống.

## 4. Bài toán, mục tiêu và phạm vi — 1:10 (0:50–2:00)

**Người trình bày:** Người 1.

**Mục tiêu:** nối khó khăn tra cứu với mục tiêu và phạm vi hỗ trợ.

**Lời nói:** Người hỏi thời gian nghỉ thai sản có thể chưa biết tên luật hay
số Điều. Cách diễn đạt của họ cũng khác văn bản. Ngay khi tìm đúng chủ đề,
hệ thống vẫn có thể chọn nhầm quy định về làm việc sớm hoặc chế độ của người
cha. Vì vậy, nhóm tách tìm căn cứ và chọn thông tin trả lời. Mục tiêu là hỏi
đáp tiếng Việt có thể đối chiếu nguồn, kết hợp BM25 với truy hồi ngữ nghĩa.
Extractive là đường mặc định, LLM là tùy chọn. Corpus chỉ gồm bảy văn bản,
chưa quản lý đầy đủ các phiên bản sửa đổi. Hệ thống hỗ trợ tra cứu chứ chưa
thay thế tư vấn pháp lý cho một hồ sơ cá nhân.

**Kỹ thuật:** dùng cụm “bao lâu” để chỉ ra nhu cầu thời gian; không coi ví dụ
một câu là bằng chứng về độ chính xác chung.
**Chuyển:** Cách tìm nguồn trước, trả lời sau dẫn đến kiến trúc RAG.

## 5. RAG và cách nhóm vận dụng — 0:55 (2:00–2:55)

**Người trình bày:** Người 1.

**Mục tiêu:** giải thích bốn bước và khác biệt với nghiên cứu gốc.

**Lời nói:** Câu hỏi đi vào bộ truy hồi; các đoạn tìm được trở thành ngữ cảnh
cho bước trả lời. Vì nguồn nằm ngoài mô hình, ta có thể đối chiếu nội dung
và cập nhật kho văn bản. RAG gốc của Lewis và cộng sự có thiết lập kết hợp
retriever–generator được huấn luyện. Nhóm vận dụng nguyên tắc pipeline, không
huấn luyện chung hai thành phần. Đường trích xuất của nhóm còn có thể trả lời
mà không cần mô hình sinh.

**Nguồn:** Lewis et al. (2020), R1.
**Chuyển:** Bước truy hồi từ khóa sử dụng BM25.

## 6. BM25 — 1:05 (2:55–4:00)

**Người trình bày:** Người 1.

**Mục tiêu:** giải thích ý nghĩa công thức, không đọc từng biến.

**Lời nói:** TF phản ánh token xuất hiện trong đoạn nhưng có tính bão hòa;
lặp nhiều không làm điểm tăng mãi. IDF ưu tiên token hiếm. Mẫu số điều chỉnh
theo độ dài, tránh ưu tiên một Điều rất dài chỉ vì có nhiều từ. d là chunk,
f là tần suất, L ngang là độ dài trung bình; trọng số w xét sự lặp trong câu
hỏi. Nhóm dùng k1 bằng 1,5 và b bằng 0,75. BM25 mạnh với thuật ngữ rõ nhưng
khó khớp mọi cách diễn đạt đồng nghĩa.

**Nguồn:** Manning et al. (2008), R2; biến thể cài đặt theo báo cáo.
**Chuyển:** Dense bổ sung biểu diễn ngữ nghĩa.

## 7. Dense Retrieval — 1:05 (4:00–5:05)

**Người trình bày:** Người 1.

**Mục tiêu:** giải thích embedding và cosine.

**Lời nói:** Câu hỏi và đoạn văn được mã hóa độc lập thành vector. Vector tài
liệu tính trước, lúc hỏi chỉ cần mã hóa câu hỏi rồi so sánh. Nhóm dùng MiniLM
đa ngữ 384 chiều; cosine đo độ gần về hướng vector. Khi chuẩn hóa L2, nó
bằng tích vô hướng. Hình hai chiều chỉ giải thích khái niệm, không phải phép
chiếu dữ liệu thật. Gần nhau về chủ đề chưa bảo đảm hai quy định có cùng
điều kiện áp dụng.

**Nguồn:** Reimers & Gurevych (2019), R3.
**Chuyển:** Hybrid kết hợp hai nguồn tín hiệu.

## 8. Hybrid, RRF và heuristic — 1:25 (5:05–6:30)

**Người trình bày:** Người 1.

**Mục tiêu:** giải thích hợp nhất thứ hạng và phân biệt với chấm lại.

**Lời nói:** BM25 mạnh ở từ khóa, dense bổ sung tín hiệu ngữ nghĩa. Ta không
cộng thẳng hai điểm gốc vì chúng khác thang đo. RRF cộng một chia cho 60
cộng thứ hạng, bắt đầu từ một. Một đoạn được cả hai nhánh xếp cao thường
có lợi thế. Ví dụ giả định trong bảng: BM25 xếp A đầu, dense xếp B đầu;
tính RRF cho thứ tự B, A, C. B có tổng một trên 62 và một trên 61, xấp xỉ
0,03252. Đây là phép tính minh họa, không phải kết quả benchmark.

Sau RRF, heuristic tiếp tục xét độ phủ, tiêu đề, cụm từ và loại câu hỏi.
Thứ hạng có thể thay đổi; đây không phải reranker đã huấn luyện. Nhóm không
có trace trung gian để gán một mức tăng riêng cho heuristic. Bởi vậy, hợp
nhất tín hiệu không bảo đảm Điều đúng luôn đứng đầu.

**Nguồn:** Cormack et al. (2009), R4; bảng từ thứ hạng giả định.
**Bàn giao Người 1 → Người 2:** “Các phương pháp truy hồi vừa trình bày cần
một corpus và cách tổ chức dữ liệu phù hợp. Tiếp theo, bạn phụ trách phần
thiết kế sẽ trình bày dữ liệu và kiến trúc hệ thống của nhóm.”

## 9. Chương 2: Dữ liệu và thiết kế hệ thống — 0:05 (6:30–6:35)

**Người trình bày:** Người 2.

**Mục tiêu:** giới thiệu chương.

**Lời nói:** Tiếp theo là dữ liệu pháp luật và cách nhóm thiết kế các thành phần của hệ thống.

## 10. Quy mô corpus — 0:35 (6:35–7:10)

**Người trình bày:** Người 2.

**Mục tiêu:** ghi nhớ quy mô baseline.

**Lời nói:** Ba con số chính là bảy văn bản, 1.216 Điều và 3.281 chunk. Ngoài
ra có 697 parent lưu toàn Điều. Corpus trải trên bảy lĩnh vực được liệt kê.
Nhóm giữ nguyên chỉ mục cơ sở trong so sánh chính để không trộn tác động
đổi cách truy hồi với một lần chia dữ liệu khác. Đây vẫn là tập hữu hạn.

**Chuyển:** Điều 139 cho thấy cách chia một Điều dài.

## 11. Chunking, xếp hạng Điều và parent — 1:20 (7:10–8:30)

**Người trình bày:** Người 2.

**Mục tiêu:** giải thích cách chia chunk và hai vai trò riêng của mức Điều/parent.

**Lời nói:** Cả văn bản luật quá dài cho một câu hỏi ngắn, còn từng câu rời
có thể thiếu điều kiện. Nhóm chia theo Điều và nhóm Khoản. Với Điều 139,
c0 gồm Khoản 1–3, c1 gồm 3–4, c2 gồm 4–5. Khoản chồng lấn giúp giữ ngữ
cảnh tại ranh giới. Mỗi chunk có ID riêng nhưng cùng trỏ về parent toàn
Điều. Metadata giữ tên văn bản, số Điều và URL để gắn nguồn.

Khi nhiều chunk cùng liên quan, hệ thống gom theo cặp văn bản–Điều để tận
dụng tín hiệu giữa các mảnh và xếp hạng nhóm căn cứ. Parent expansion có
vai trò khác: bổ sung toàn Điều khi tạo ngữ cảnh, giúp giữ điều kiện lân
cận. Thêm ngữ cảnh cũng có thể gây nhiễu khi chọn câu. Hai lựa chọn độc lập
và đều được bật trong cấu hình chính.

**Kỹ thuật:** chỉ các mũi tên parent–child, rồi phân biệt đổi thứ tự nhóm với
bổ sung nội dung; không coi một đoạn trích là toàn Điều.
**Chuyển:** Ta đặt dữ liệu và các bước này vào kiến trúc chung.

## 12. Kiến trúc tổng thể — 1:20 (8:30–9:50)

**Người trình bày:** Người 2.

**Mục tiêu:** giải thích hai luồng, không kể danh sách tệp mã.

**Lời nói:** Phần trên chuẩn bị dữ liệu: làm sạch, phân Điều, chia chunk và
xây hai chỉ mục. Phần dưới xử lý câu hỏi: phân tích, lấy ứng viên, RRF và
heuristic. Luồng đi xuống hàng cuối để xếp hạng Điều, mở rộng parent và chọn
ngữ cảnh, rồi mới trả lời bằng extractive hoặc LLM. Citation đi từ metadata
của nguồn đã chọn. Sự tách biệt này giúp không cần đọc lại toàn bộ PDF mỗi
khi có câu hỏi. Sơ đồ tập trung vào luồng truy hồi chung; khi câu hỏi nêu
đủ văn bản và số Điều, hệ thống còn có tuyến tra Điều trực tiếp. Nhóm không
huấn luyện đầu cuối hoặc dùng một LLM để tự nhớ mọi căn cứ.

**Chuyển:** Một ví dụ lưu sẵn giúp nối các bước với nội dung thực.

## 13. Xử lý câu hỏi và chọn căn cứ — 1:10 (9:50–11:00)

**Người trình bày:** Người 2.

**Mục tiêu:** nối phân tích câu hỏi, chọn căn cứ và trả nguồn bằng q05.

**Lời nói:** Với q05, tín hiệu chính là nhu cầu thời gian và đối tượng lao
động nữ. Hệ thống còn nhận diện tên văn bản, số Điều nếu có, rồi lọc mềm
hoặc tra Điều trực tiếp khi đủ định danh. Ở luồng truy hồi chung, BM25 và
dense tạo ứng viên; RRF và heuristic chấm lại, sau đó xếp hạng Điều và mở
rộng parent. Ngữ cảnh không lấy mọi đoạn: tối đa hai nhóm Điều, ba đoạn mỗi
nhóm, giới hạn 9.000 ký tự. Giới hạn giúp tập trung nhưng vẫn có nguy cơ bỏ
một điều kiện cần thiết.

Trong kết quả Hybrid–extractive đã lưu, Điều 139 cung cấp thời gian 06 tháng
và nghỉ trước sinh không quá 02 tháng. Nguồn S1 nối câu trả lời với Bộ luật
Lao động 2019, khác trích dẫn học thuật. Lọc mềm cũng chưa đồng nghĩa với
kiểm tra đầy đủ phiên bản và hiệu lực pháp luật.

**Chuyển:** Từ ngữ cảnh đó, hệ thống có hai đường tạo câu trả lời.

## 14. Chương 3: Triển khai hệ thống — 0:05 (11:00–11:05)

**Người trình bày:** Người 2.

**Mục tiêu:** giới thiệu chương.

**Lời nói:** Từ thiết kế, nhóm chuyển sang hai chế độ trả lời và giao diện đã triển khai.

## 15. Extractive và LLM + fallback — 1:00 (11:05–12:05)

**Người trình bày:** Người 2.

**Mục tiêu:** hiểu extractive, LLM, guard và fallback.

**Lời nói:** Extractive chọn câu từ nguồn, không cần mô hình sinh. LLM diễn
đạt theo cùng ngữ cảnh rồi qua kiểm tra marker và claim guard. Guard xét một
số con số, dẫn chiếu và dấu hiệu bề mặt; nó không hiểu đầy đủ suy luận pháp
lý. Nếu đầu ra không đạt hoặc dịch vụ lỗi, hệ thống quay về extractive.
Fallback có thể đã tốn thời gian và token gọi LLM. Vì vậy không mặc định
LLM luôn chính xác hơn hoặc fallback là không có chi phí.

**Chuyển:** Các thành phần dùng chung API và giao diện.

## 16. Triển khai và giao diện — 0:40 (12:05–12:45)

**Người trình bày:** Người 2.

**Mục tiêu:** mô tả sản phẩm đã triển khai.

**Lời nói:** Ảnh thật cho thấy ô câu hỏi và lựa chọn cách truy hồi. Giao diện
còn hiển thị câu trả lời, căn cứ và cảnh báo. Python điều phối pipeline;
Sentence Transformers tạo embedding, NumPy tính điểm vector. FastAPI kết nối
với giao diện HTML, CSS và JavaScript. Nhánh LLM được đo bằng Qwen2.5 14B qua
Ollama. Quy mô vài nghìn chunk chưa đòi hỏi một dịch vụ vector riêng.

**Bàn giao Người 2 → Người 4:** “Sau đây, bạn phụ trách demo sẽ minh họa
cách hệ thống xử lý câu hỏi và hiển thị căn cứ trên ứng dụng thực tế.”

## Người 4 — Demo ngoài slide, sau slide 16

**Thời lượng:** khoảng 6 phút, linh hoạt 5–7 phút. Người 4 trực tiếp điều
khiển ứng dụng và giải thích kết quả; không thêm slide hoặc hướng dẫn thao
tác vào bộ trình chiếu. Kết thúc phần này, trở lại **slide 17**.

**Bàn giao Người 4 → Người 3:** “Phần minh họa vừa rồi cho thấy cách hệ
thống hoạt động trên những ví dụ cụ thể. Tiếp theo, bạn phụ trách thực nghiệm
sẽ trình bày đánh giá trên các bộ câu hỏi và những giới hạn còn lại.”

## 17. Chương 4: Thực nghiệm và kết luận — 0:05 (12:45–12:50)

**Người trình bày:** Người 3.

**Mục tiêu:** giới thiệu chương.

**Lời nói:** Phần cuối trình bày kết quả thực nghiệm, các giới hạn và hướng phát triển.

## 18. Thiết lập thực nghiệm — 1:05 (12:50–13:55)

**Người trình bày:** Người 3.

**Mục tiêu:** nêu mẫu số và metric trước điểm số.

**Lời nói:** Có 99 câu tự xây dựng trong năm bộ. Chỉ 54 câu có đáp án để
chấm truy hồi và trích dẫn; 34 cần từ chối và 11 cần làm rõ có mẫu số hành
vi riêng. Recall@10 ở đây chỉ cần một Điều đúng trong top-10. MRR ưu tiên
căn cứ đúng ở đầu, Hit@1 xét vị trí đầu. Citation F1 chấm đúng và đủ cấp
Điều, lấy macro theo câu. Joint strict phối hợp các điều kiện căn cứ, trích
dẫn và chứa thông tin; thêm điều kiện claim khi đầu ra dùng LLM. Đây vẫn là
proxy, không thay chấm ngữ nghĩa pháp lý. Bộ cơ sở đã tham gia tinh chỉnh;
chưa có test độc lập được xác lập.

**Chuyển:** Trước hết là so sánh truy hồi trên bộ cơ sở.

## 19. Truy hồi trên bộ cơ sở — 0:55 (13:55–14:50)

**Người trình bày:** Người 3.

**Mục tiêu:** giải thích khác biệt thứ hạng khi Recall bằng nhau.

**Lời nói:** Trên 25 câu có đáp án, ba cấu hình đều có ít nhất một Điều đúng
trong top-10. Khác biệt nằm ở vị trí: Hybrid đạt MRR khoảng 0,973 và Hit@1
0,960, cao hơn hai nhánh riêng trong pipeline được đo. Heuristic, mức Điều
và parent vẫn được giữ chung. Recall bằng một không có nghĩa mọi câu trả
lời đúng: căn cứ có thể ở cuối danh sách hoặc không được chọn làm câu trả
lời. Nhận xét này chỉ nằm trong bộ đánh giá hiện có.

**Chuyển:** Bộ diễn đạt khó kiểm tra một phạm vi câu hỏi khác.

## 20. Truy hồi trên diễn đạt khó — 1:00 (14:50–15:50)

**Người trình bày:** Người 3.

**Mục tiêu:** đối chiếu đủ ba metric trên 18 câu, không chỉ nêu điểm tốt.

**Lời nói:** Cả 18 câu robustness đều có đáp án; có câu không dấu, diễn đạt
khác và cần nhiều căn cứ. Recall của dense giảm xuống 0,556, trong khi BM25
và Hybrid cùng 0,944. Hybrid có MRR khoảng 0,880 và Hit@1 0,833, cao hơn hai
nhánh trong bộ này. Kết quả cho thấy tín hiệu thuật ngữ vẫn cần thiết trong
phạm vi corpus đang xét. Nhưng dense vẫn chịu heuristic chung nên đây không
phải đánh giá encoder độc lập. Nhóm cũng chưa cô lập tác động từng loại câu
để khẳng định nguyên nhân giảm điểm. Bộ khó giúp nhìn rõ giới hạn, không
thay thế tập test độc lập.

**Chuyển:** Tìm được căn cứ còn khác với trả lời đủ thông tin.

## 21. Chất lượng extractive–LLM — 0:55 (15:50–16:45)

**Người trình bày:** Người 3.

**Mục tiêu:** không coi LLM là nâng cấp luôn tốt hơn.

**Lời nói:** Trên 25 câu cơ sở có đáp án, F1 của extractive là 0,933 còn LLM
có fallback là 0,907; joint tương ứng 0,880 và 0,840. Truy hồi được giữ giống
nhau nên khác biệt nằm sau bước đó. LLM không cải thiện mọi bộ: joint trên
diễn đạt khó tăng từ 0,389 lên 0,500. F1 và joint cũng xét điều kiện khác
nhau; trích dẫn tốt hơn chưa chắc giữ đủ ý. Không suy từ kết quả này rằng
mọi LLM luôn tốt hơn hoặc kém hơn extractive.

**Nếu được hỏi:** F1 LLM/robustness chính xác 79/108, làm tròn một lần thành 0,731.
**Chuyển:** Nhánh LLM còn có đánh đổi lớn về thời gian.

## 22. Đánh đổi độ trễ — 0:50 (16:45–17:35)

**Người trình bày:** Người 3.

**Mục tiêu:** đọc đúng trục và phạm vi đo.

**Lời nói:** Trục đứng là giây trên thang logarit. p50 tăng từ khoảng 0,163
lên 6,087 giây; p95 từ 0,193 lên 36,698 giây. Phép đo quanh hàm hỏi đáp sau
warmup, không gồm tải model ban đầu hay mạng trình duyệt. LLM gồm guard và
fallback, đo một lượt tuần tự trên môi trường T4. Đây là đánh đổi trong cấu
hình đo, không phải cam kết tốc độ trên máy khác hoặc tải đồng thời.

**Chuyển:** Một đánh đổi khác là hành vi khi thiếu căn cứ.

## 23. Ngoài miền và mơ hồ — 0:55 (17:35–18:30)

**Người trình bày:** Người 3.

**Mục tiêu:** phân biệt không khẳng định với hỏi lại thành công.

**Lời nói:** Trên ngoài miền khó, extractive đạt tiêu chí không khẳng định
6/27, LLM đạt 21/27. Nhưng trên mười câu mơ hồ, hai con số chỉ là một và
hai. Theo quy tắc hiện tại, từ chối chung cũng được tính đạt trên câu mơ hồ.
Vì vậy hai trên mười không có nghĩa hệ thống đã hỏi lại hữu ích hai lần.
Câu hỏi thiếu hoạt động hoặc đối tượng cần được làm rõ, thay vì tự gán
một ngữ cảnh pháp luật có vẻ liên quan.

**Chuyển:** Bốn ca lỗi chỉ ra những tầng thất bại khác nhau.

## 24. Bốn lỗi và giới hạn — 1:05 (18:30–19:35)

**Người trình bày:** Người 3.

**Mục tiêu:** nối lỗi với hướng cải thiện, không suy đoán nguyên nhân chắc chắn.

**Lời nói:** q25 cần Điều 47 và 90 ngày nhưng chọn Điều 204 về chuyển đổi
công ty: sai căn cứ. r05 tìm đúng Điều 112 nhưng thiếu 05 ngày: lỗi chọn
thông tin. o08 trả luật 2019 khi hỏi luật 2012: sai phạm vi phiên bản. a01
thiếu ngữ cảnh nhưng bị gán sang đất đai: thiếu làm rõ. Một ngưỡng tin cậy
không giải quyết mọi lỗi. Nhóm ưu tiên kiểm tra phiên bản, giữ đúng Khoản/
Điểm, hỏi lại và đánh giá bằng tập test độc lập. Dữ liệu nhỏ khiến kết luận
chỉ có giá trị trong phạm vi các câu đã đo.

**Chuyển:** Từ đó nhóm tổng kết đóng góp và ưu tiên tiếp theo.

## 25. Kết luận và hướng phát triển — 0:40 (19:35–20:15)

**Người trình bày:** Người 3.

**Mục tiêu:** chốt ba kết quả và hướng phát triển.

**Lời nói:** Nhóm đã xây dựng pipeline hỏi đáp có nguồn và giao diện sử dụng.
Hybrid cải thiện thứ hạng căn cứ trên bộ cơ sở trong cấu hình đo, nhưng hệ
thống còn yếu ở câu ngoài miền, mơ hồ và cần nhiều căn cứ. Hướng tiếp theo
là kiểm tra phiên bản, chọn đúng Khoản/Điểm, bổ sung hỏi lại và tập test độc
lập. Kết luận quan trọng là tìm đúng nguồn cần đi cùng chọn đúng thông tin
và nhận biết phạm vi.

**Chuyển:** chuyển sang trang cảm ơn sau khi chốt hướng phát triển.

## 26. Cảm ơn — 0:05 (20:15–20:20)

**Người trình bày:** Người 3.

**Mục tiêu:** kết thúc phần trình bày và mời trao đổi.

**Lời nói:** Nhóm xin cảm ơn thầy cô và các bạn đã lắng nghe. Nhóm xin nhận câu hỏi và góp ý.

**Lưu ý:** thời gian hỏi đáp nằm ngoài ngân sách 20 phút 20 giây phần slide.

## Điều chỉnh thời lượng

| Phần | 19 phút | 20 phút 20 giây | 21 phút |
| --- | ---: | ---: | ---: |
| Giới thiệu | 1:30 | 2:00 | 1:50 |
| Lý thuyết | 4:15 | 4:30 | 4:40 |
| Thiết kế | 4:15 | 4:30 | 4:45 |
| Triển khai | 1:45 | 1:45 | 1:50 |
| Thực nghiệm | 6:30 | 6:50 | 7:05 |
| Kết luận | 0:45 | 0:45 | 0:50 |
| **Tổng** | **19:00** | **20:20** | **21:00** |

Giữ đủ 26 slide, trong đó trang 26 chỉ dành cho cảm ơn. Bản ngắn giảm diễn giải từng biến, dừng ở một phép tính RRF
và giảm câu nối; không bỏ mẫu số hay hạn chế. Bản dài dành thêm thời gian
đọc sơ đồ, phân biệt metric và nối lỗi với tầng có vấn đề; không thêm kết
quả. Phần trình diễn bên ngoài dài 5–7 phút: chọn 20 phút 20 giây slide cho tổng
25 phút 20 giây–27 phút 20 giây. Dùng phân công Người 1–4 ở đầu tài liệu; nhóm tự điền tên thành
viên tương ứng với từng vai trò.

## Ghi chú nguồn và điều kiện ngoài phần trình chiếu

Các dòng chú thích xám cuối slide đã được bỏ khỏi PDF. Nội dung nguồn và
điều kiện dưới đây dành cho người trình bày, không phải phần lời nói thêm.

- **Slide 5:** Lý thuyết: Lewis và cộng sự (2020). Pipeline của nhóm khác thiết lập nghiên cứu gốc.

- **Slide 6:** Manning và cộng sự (2008), Mục 11.4.3. Công thức thể hiện biến thể cài đặt của nhóm.

- **Slide 7:** Reimers và Gurevych (2019); mô hình dùng sẵn, không fine-tune trên corpus của nhóm.

- **Slide 8:** Cormack và cộng sự (2009). Hạng bắt đầu từ 1; chỉ cộng từ danh sách chứa $d$. Bảng là ví dụ toán học, không phải benchmark hay ablation heuristic.

- **Slide 10:** Nguồn: thống kê corpus và chỉ mục baseline của nhóm; không bao quát toàn bộ pháp luật hiện hành.

- **Slide 11:** Dữ liệu thật: Điều 139, Bộ luật Lao động 2019 (45/2019/QH14); các ô lược trích nội dung. Hai thao tác độc lập; cấu hình chính bật cả hai.

- **Slide 12:** Thiết kế thực tế: NumPy cho vector; extractive mặc định, LLM tùy chọn. Không huấn luyện đầu cuối.

- **Slide 13:** Ví dụ Hybrid--extractive đã lưu; [S1] là quy ước nguồn pháp luật. Có lọc mềm/tra Điều khi đủ định danh; chưa kiểm soát đầy đủ phiên bản và hiệu lực.

- **Slide 15:** Fallback có thể xảy ra sau khi đã gọi LLM và tiêu tốn token/thời gian.

- **Slide 16:** Ảnh và cấu hình minh họa: BM25--extractive. Không dùng FAISS, Chroma hoặc LangChain.

- **Slide 18:** Truy hồi/citation/joint: chỉ các câu có đáp án. Điểm là proxy, không thay thẩm định pháp lý.

- **Slide 19:** Nguồn: kết quả nhóm, cùng baseline/heuristic/xếp hạng Điều/parent. Recall@10 là hit rate nhị phân; 1,000 không phải độ chính xác pháp lý 100%.

- **Slide 20:** Nguồn: artifact robustness gốc; cùng baseline, heuristic, mức Điều và parent. Có câu không dấu/diễn đạt khác/cần nhiều căn cứ; chưa cô lập tác động từng loại.

- **Slide 21:** Nguồn: macro trên 25 câu có đáp án của bộ cơ sở; cùng truy hồi. Qwen2.5 14B/Ollama; gồm guard và fallback.

- **Slide 22:** Nguồn: toàn bộ 30 câu cơ sở, Linux/Tesla T4; một lượt tuần tự sau 3 warmup. Độ trễ quanh hàm hỏi đáp; không gồm tải model ban đầu hoặc mạng trình duyệt.

- **Slide 23:** Nguồn: tiêu chí hành vi trên 27 câu ngoài miền khó và 10 câu mơ hồ. Cấu hình LLM có fallback; quy tắc chấm chấp nhận từ chối trên câu mơ hồ.

- **Slide 24:** Bốn đầu ra Hybrid--extractive trong bộ kết quả chính. Dữ liệu nhỏ, tự xây dựng; không có kết luận vượt trội thống kê hoặc độ chính xác pháp lý tuyệt đối.
