# Nguồn học thuật và nguồn của số liệu

Các trích dẫn tác giả–năm ở chân nội dung không phải marker nguồn pháp luật
[S1]. Giao diện/video giữ nguyên marker gốc [1]; slide 12/17 giải thích quy ước.

- **R1 — Lewis et al. (2020).** Patrick Lewis, Ethan Perez, Aleksandra Piktus,
  Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis,
  Wen-tau Yih, Tim Rocktäschel, Sebastian Riedel, Douwe Kiela. *Retrieval-Augmented
  Generation for Knowledge-Intensive NLP Tasks*. NeurIPS 33, 9459–9474.
  [arXiv v4](https://arxiv.org/abs/2005.11401v4), DOI 10.48550/arXiv.2005.11401.
  Dùng ở slide/ghi chú 5 để phân biệt nghiên cứu gốc với pipeline nhóm.
- **R2 — Manning et al. (2008).** Christopher D. Manning, Prabhakar Raghavan,
  Hinrich Schütze. *Introduction to Information Retrieval*. Cambridge University
  Press. DOI 10.1017/CBO9780511809071; [trang sách](https://nlp.stanford.edu/IR-book/).
  Dùng ở slide/ghi chú 6; kiến thức về đánh giá IR hỗ trợ slide 19–20.
- **R3 — Reimers & Gurevych (2019).** *Sentence-BERT: Sentence Embeddings using
  Siamese BERT-Networks*. EMNLP-IJCNLP, 3982–3992.
  [ACL](https://aclanthology.org/D19-1410/), DOI 10.18653/v1/D19-1410.
  Dùng ở slide/ghi chú 7 về biểu diễn câu; không gán huấn luyện của bài cho nhóm.
- **R4 — Cormack et al. (2009).** Gordon V. Cormack, Charles L. A. Clarke,
  Stefan Büttcher. *Reciprocal Rank Fusion outperforms Condorcet and individual
  Rank Learning Methods*. SIGIR, 758–759. DOI 10.1145/1571941.1572114;
  [PDF tác giả](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf).
  Dùng ở slide/ghi chú 8.
- **Nguồn liên quan trong báo cáo — Pham Tien Son et al. (2024).** Pham Tien
  Son, Nguyen Doan Hieu, Nguyen Dai An, Dinh Viet Sang. *Improving Vietnamese
  Legal Document Retrieval using Synthetic Data*.
  [arXiv v1](https://arxiv.org/abs/2412.00657v1), DOI 10.48550/arXiv.2412.00657.
  Không đưa quy trình sinh dữ liệu/huấn luyện của bài thành chức năng đã dùng
  của nhóm. Thông tin BibTeX năm nguồn giữ tại `data/academic-sources.bib`.

## Kết quả và hình của nhóm

Nội dung dựa trên `report.pdf` cuối, 36 trang, tương ứng nguồn đã chốt. Không
thấy một tệp riêng tên `report(3).pdf` ở Downloads khi kiểm tra đầu vào; không
tự đoán nội dung một tệp khác. Danh tính và dấu vết đối chiếu ở
`data/provenance.json`, `data/verified.json`, ngoài PDF thuyết trình.

Biểu đồ đọc CSV từ các artifact chính của hệ thống: `data/eval/results.json`,
`data/eval/final/compare/{bm25,dense}/questions/results.json`,
`data/eval/final/llm/questions/results.json` và các bộ hành vi tương ứng.
`scripts/prepare_data.py` kiểm tra hash đầu vào, cấu hình, mẫu số rồi tái tạo
CSV. Không chạy lại inference hoặc thay nhãn. Các sơ đồ TikZ diễn giải thiết
kế; hình 2D embedding là minh họa khái niệm, không là biểu đồ từ vector thật.

Ảnh giao diện ở slide 15 là ảnh thật từ bản sao riêng của ứng dụng, với lựa
chọn BM25–extractive. Nó minh họa sản phẩm đã triển khai; không có video,
hướng dẫn thao tác hoặc tư liệu dự phòng trong bộ bàn giao. Ca o08 chỉ xuất
hiện trong bảng phân tích lỗi của kết quả Hybrid–extractive lưu sẵn.

PDF mẫu *Slide_thuật_toán (1).pdf* chỉ cung cấp tham khảo diện mạo, không cung
cấp nội dung khoa học hoặc danh tính cho Legal-RAG. Không phân phối PDF mẫu
hoặc các PDF nghiên cứu trong ZIP Overleaf.
