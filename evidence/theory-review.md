# R05 — Nguồn cơ sở lý thuyết

- MiniLM model card: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 (kiểm tra 14/12/2026): cấu hình 384 chiều, mean pooling, max_seq_length 128. Không suy revision lịch sử từ model card hiện tại.
- Ollama: https://ollama.com/library/qwen2.5 (kiểm tra 14/12/2026): họ mô hình và tag 14b; thiết lập thực nghiệm lấy từ Chương 4 và artifact đã khóa, không lấy context limit trên trang giới thiệu thay thế thiết lập lần chạy.
- Pham và cộng sự: https://arxiv.org/html/2412.00657v1; không đồng nhất benchmark của công trình với bộ nội bộ của đồ án.
- RQ trong Mở đầu đối chiếu nguyên văn Chương 4. Tóm tắt dùng joint strict, không dùng joint proxy; số liệu theo các bảng đã nghiệm thu R02.
- Không sửa dữ liệu raw, mô hình, nhãn, script đánh giá hoặc slides. Sửa một dấu ngoặc kép ở công thức xếp hạng Điều Chương 3, không sửa thuật toán.
- R06: bảo lưu visual độc lập PDF chính thức; ghi rõ mẫu số p50, tách nhãn refuse/clarify trong bảng hành vi Demo, bỏ nhận định chưa đo về chất lượng diễn đạt; đối chiếu toàn bộ báo cáo.
- Hai nguồn web không có năm xuất bản xác định trong hồ sơ này; BibTeX dùng n.d. và ngày truy cập thực tế để tránh cảnh báo empty year. Tắt pageanchor trên bìa không đánh số, bật lại khi bắt đầu trang in 1, tránh trùng anchor.
