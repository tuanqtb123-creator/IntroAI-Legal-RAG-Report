# Storyboard — 21 slide (20 slide nội dung và một trang cảm ơn)

Giữ mạch bài toán → RAG/truy hồi → dữ liệu/thiết kế → triển khai → thực
nghiệm → kết luận. Mục tiêu phần slide **20 phút**, linh hoạt 19–21 phút.
Phần trình diễn trực tiếp do người thuyết trình tự bố trí bên ngoài tài liệu;
không có slide hoặc kịch bản demo.

| # | Nội dung trọng tâm | Hình thức | Giây |
| ---: | --- | --- | ---: |
| 1 | Tên đề tài, nhóm 16 và thành viên | Bìa; bỏ trường, lớp, môn học và học kỳ | 25 |
| 2 | Bài toán, mục tiêu và phạm vi | Ví dụ câu hỏi, vấn đề và mục tiêu | 75 |
| 3 | RAG và cách nhóm vận dụng | Sơ đồ; phân biệt với RAG gốc | 55 |
| 4 | BM25 | Công thức và diễn giải | 65 |
| 5 | Dense Retrieval | Embedding, cosine và sơ đồ khái niệm | 65 |
| 6 | Hybrid, RRF và heuristic | Công thức và bảng thứ hạng minh họa | 85 |
| 7 | Quy mô corpus | 7 văn bản, 1.216 Điều, 3.281 chunk, 697 parent | 40 |
| 8 | Chunking, xếp hạng Điều và parent | Ba chunk thật của Điều 139; metadata và hai thao tác | 80 |
| 9 | Kiến trúc tổng thể | Sơ đồ chuẩn bị dữ liệu và hỏi đáp | 80 |
| 10 | Xử lý câu hỏi và chọn căn cứ | q05, lọc/tra Điều, ngữ cảnh và nguồn [S1] | 70 |
| 11 | Extractive và LLM + fallback | Hai chế độ, marker, guard và giới hạn | 65 |
| 12 | Triển khai và giao diện | Công nghệ và một ảnh thật; không hướng dẫn thao tác | 40 |
| 13 | Thiết lập thực nghiệm | 99 câu, năm bộ, mẫu số và metric | 70 |
| 14 | Truy hồi trên bộ cơ sở | Biểu đồ MRR/Hit; Recall nhị phân | 55 |
| 15 | Truy hồi trên diễn đạt khó | Bảng 18 câu robustness | 60 |
| 16 | Chất lượng extractive–LLM | Biểu đồ Citation F1 và joint strict | 55 |
| 17 | Đánh đổi độ trễ | Biểu đồ p50/p95, trục log, giây | 50 |
| 18 | Ngoài miền và mơ hồ | Biểu đồ tỷ lệ không khẳng định | 55 |
| 19 | Bốn lỗi và giới hạn | q25, r05, o08, a01 và ưu tiên cải thiện | 65 |
| 20 | Kết luận và hướng phát triển | Kết quả, giới hạn và ưu tiên tiếp theo | 40 |
| 21 | Cảm ơn | Lời cảm ơn và Q&A riêng | 5 |
| | **Tổng** | | **1.200 = 20:00** |

## Cách tổ chức nội dung

- Bỏ mục lục riêng; giới thiệu mạch trình bày bằng lời ở đầu bài.
- Gộp bối cảnh và mục tiêu/phạm vi.
- Gộp RRF với ví dụ thứ hạng; vẫn giữ công thức và phân biệt heuristic.
- Gộp chunking với giải thích xếp hạng Điều và parent expansion, tận dụng
  sơ đồ parent–child có sẵn thay vì lặp một sơ đồ khác.
- Gộp ví dụ pipeline với phân tích câu hỏi và lựa chọn căn cứ.

Giữ riêng toàn bộ các slide kết quả để không thu nhỏ biểu đồ. Không thêm
thực nghiệm, thay số liệu, bỏ mẫu số hoặc lược các giới hạn. Bìa giữ tên đề
tài, nhóm, thành viên/MSSV, giảng viên và địa điểm/tháng; không còn tên trường,
lớp, môn học/học phần hoặc học kỳ, kể cả footer của trang đầu. Footer các
trang sau giữ diện mạo cũ; số trang cập nhật thành `n / 21`. Trang cảm ơn được tách riêng theo yêu cầu mới; không thêm nội dung thực nghiệm.
