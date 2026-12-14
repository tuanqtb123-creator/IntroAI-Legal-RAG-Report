# Báo cáo môn học Legal-RAG

> **R09 — Bản biên dịch chính thức.** Mục 2.1, Bảng 2.1 và đoạn mở đầu Mục 4.1 được hiệu đính trên R08. `report.pdf` và `report-overleaf.zip` đã được tạo lại bằng XeLaTeX/BibTeX với font chính thức; PDF có 53 trang. Xem [hồ sơ QA](FINAL_QA.md).

**Xây dựng hệ thống hỏi đáp văn bản pháp luật Việt Nam bằng RAG** — học phần Nhập môn Trí tuệ Nhân tạo (MAT1206E), Học kỳ 1, năm học 2026–2027, Trường Đại học Khoa học Tự nhiên, Đại học Quốc gia Hà Nội. Giảng viên bộ môn: Nguyễn Hải Vinh.

[Đọc báo cáo PDF](report.pdf) · [Project ZIP cho Overleaf](report-overleaf.zip) · [Kiểm tra cuối](FINAL_QA.md) · [Ghi chú rà soát](REVIEW_NOTES.md)

## Slide thuyết trình

[Xem slide PDF](slides/Legal_RAG_Presentation.pdf) · [Nguồn slide cho Overleaf](slides/Legal_RAG_Slides_Overleaf.zip) · [Kịch bản và phân công](slides/SPEAKER_NOTES.md) · [Câu hỏi phản biện](slides/Q_AND_A.md)

Bộ slide Beamer gồm **26 trang (gồm mục lục, bốn trang giới thiệu chương và một trang cảm ơn riêng), tỷ lệ 4:3**, chia bốn mục lớn; thời lượng
slide mục tiêu 20 phút. Kịch bản chia ba người thuyết trình và một người demo
ngoài slide, tổng dự kiến khoảng 26 phút. Nguồn ở `slides/main.tex`; dùng
XeLaTeX. Xem [hướng dẫn slide](slides/README.md) và [kiểm tra slide](slides/SLIDE_QA.md).

## Nội dung

Báo cáo gồm 4 chương, không có phụ lục, có phần Kết luận – Hướng phát triển; bản R09 chính thức có 53 trang. Bìa ghi danh sách bốn thành viên và mã sinh viên; trang Thông tin dự án có bảng Phân công công việc theo phương án đã trao đổi. STT nhóm 16 đã được người giám sát cung cấp. Bìa ghi Hà Nội, 12/2026; không điền khoa, lớp hành chính hoặc ngày nộp cụ thể chưa được cung cấp. Số trang bắt đầu từ 1 tại Thông tin dự án và liên tục đến hết; không có danh mục hình/bảng riêng.

| Chương | Nội dung |
| --- | --- |
| 1 | Bài toán IR/QA, BM25, embedding, RAG, RRF và nghiên cứu liên quan. |
| 2 | Yêu cầu, kiến trúc, dữ liệu, chunk–parent, metadata, lựa chọn căn cứ và trả lời. |
| 3 | Công nghệ, lập chỉ mục, hiện thực truy hồi, giả mã, ví dụ q05, giao diện và kiểm thử chức năng. |
| 4 | Thiết lập thực nghiệm, metric, so sánh truy hồi/sinh, ứng viên chia token, CI, hành vi ngoài miền và bảy trường hợp/nhóm lỗi. |

Hệ thống đối chiếu: [Terivn/Ai_Project](https://github.com/Terivn/Ai_Project). Báo cáo phân biệt extractive mặc định với LLM tùy chọn, không nhận đã huấn luyện hoặc kiểm thử trên tập độc lập. Chương 4 ghi lần chạy gốc và lần chấm lại; định danh và hash đầy đủ nằm trong [evidence/README.md](evidence/README.md).

R08 giữ kết luận theo RQ1–RQ3, loại phụ lục và sơ đồ chính sách mục tiêu; hồ sơ tái lập vẫn nằm ngoài PDF trong `evidence/`. Xem [audit token candidate](evidence/candidate-token-audit.md) và [đối chiếu 127 mục phản biện](revision/REVIEW_DISPOSITION.md). Slide hiện là bản trước R06, chưa được đồng bộ với báo cáo sửa đổi.

## Biên dịch

Dùng **XeLaTeX + Natbib/BibTeX**. Tại thư mục chứa `main.tex`, chạy:

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

Hoặc dùng `latexmk -xelatex main.tex`. Phông TeX Gyre Termes/Heros và Latin Modern Mono có trong TeX Live; hình kỹ thuật dùng TikZ và PDF vector. Không cần Python, API key, mạng, corpus hoặc trọng số để biên dịch. `.latexmkrc` chọn XeLaTeX. Lượt R09 được biên dịch và kiểm tra cục bộ bằng `python scripts/package_verify.py --out build-r09-final`; nguồn và ZIP giải nén độc lập đều qua XeLaTeX/BibTeX. Chưa chạy latexmk riêng.

## Overleaf

1. Tải `report-overleaf.zip`.
2. Chọn **New Project → Upload Project** trên Overleaf và tải ZIP lên.
3. Đặt **Main document: main.tex**, **Compiler: XeLaTeX**.
4. Nhấn **Recompile**; BibTeX được chạy qua latexmk.

ZIP chỉ chứa đầu vào biên dịch, `main.tex` ở gốc. Không có PDF đầu ra, script, log, evidence, tài liệu tham khảo PDF, dữ liệu RAG hoặc trọng số. Đã giải nén và biên dịch lại cục bộ; **chưa kiểm tra trực tiếp trên Overleaf**.

## Tái tạo biểu đồ và bảng

Các hình/bảng định lượng được sinh từ `evidence/plot-data.json`, đã đối chiếu với đầu ra từng câu. Tái tạo bằng Python có Matplotlib và NumPy:

```sh
python scripts/draw_results.py
python scripts/make_tables.py
python scripts/audit_final_numbers.py
```

`scripts/prepare_evidence.py --project <đường-dẫn-hệ-thống>` là script chuẩn bị bằng chứng ban đầu (baseline); không chạy lại trên bản R06 vì có thể ghi đè hồ sơ dẫn xuất hiện hành. Khôi phục `evidence/original/` từ đúng snapshot và đối chiếu hash như [evidence/README.md](evidence/README.md); không dựng lại chỉ mục hoặc chạy benchmark. `scripts/package_verify.py` đóng gói và biên dịch bản ZIP giải nén; xem `--help` để truyền bộ TeX cục bộ. Script là công cụ rà soát, không cần trên Overleaf.

## Phạm vi bằng chứng

Thực nghiệm chính có 99 câu trong năm bộ, 54 câu có đáp án. So sánh BM25–Dense–Hybrid giữ cùng chỉ mục baseline, heuristic, parent và các bộ câu hỏi. Nhánh sinh đo Qwen2.5 14B qua Ollama, gồm guard và fallback. Chương 4 ghi ngày chạy và hai commit rút gọn của lần chạy gốc và lần chấm lại. Hồ sơ `evidence/` lưu định danh đầy đủ, checksum, đường dẫn artifact và mã chấm để đối chiếu; không chạy lại mô hình khi biên tập báo cáo. Chương 4 đưa Demo, chỉ mục ứng viên chia token dựng lại và CI vào bảng riêng; ứng viên khác artifact B2 gốc và không thuộc trục so sánh baseline.

Hit@10 của hệ thống là hit rate nhị phân (trường dữ liệu legacy là `recall@10`); citation recall tính tỷ lệ Điều vàng được trích; các điểm là macro theo câu có đáp án. Joint strict là thước đo xấp xỉ kết hợp, chưa thay thế đánh giá ngữ nghĩa pháp lý. Tiêu chí hành vi clarify hiện chấp nhận từ chối, chưa chứng minh hỏi lại hữu ích. Các giới hạn này được phân tích trong Chương 4.

Hình 3.1 chụp câu q05 từ ứng dụng thật trong bản sao chạy riêng: BM25, extractive, offline, top-k=6; không là phép đo Hybrid/Qwen chính. Hai vùng câu hỏi và kết quả được ghép từ cùng trạng thái trình duyệt, bỏ vùng gợi ý. `evidence/ui-q05/` lưu phản hồi và cấu hình; `scripts/capture_ui.py` tái tạo ảnh với Playwright và trình duyệt Chromium. Không cần các công cụ này để biên dịch LaTeX.

Ví dụ văn bản dùng [S1] cho nguồn pháp luật, tách khỏi citation học thuật [1]; ảnh giữ marker gốc của ứng dụng. Hình độ trễ dùng trục logarit theo giây, tách khỏi trục điểm chất lượng. Bảng được làm tròn một lần từ `evidence/metric-display-data.json`, tính độc lập từ kết quả từng câu; xem `evidence/final-review.md` về hiệu chỉnh F1 do làm tròn hai lần.

## Tài liệu chính

1. Lewis et al. (2020), *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, NeurIPS 33, 9459–9474. [Bản arXiv v4](https://arxiv.org/abs/2005.11401v4).
2. Pham Tien Son, Nguyen Doan Hieu, Nguyen Dai An và Dinh Viet Sang (2024), *Improving Vietnamese Legal Document Retrieval using Synthetic Data*. [arXiv v1](https://arxiv.org/abs/2412.00657v1).
3. Manning, Raghavan và Schütze (2008), *Introduction to Information Retrieval*, Cambridge University Press. [Trang sách](https://nlp.stanford.edu/IR-book/).

RRF sử dụng bài gốc Cormack, Clarke và Büttcher (2009); thông tin đầy đủ trong `references.bib`. Báo cáo MCTS chỉ dùng tham khảo hình thức, không phải nguồn khoa học RAG và không được phân phối kèm.

Sentence-BERT được dẫn tại phần biểu diễn câu: Reimers và Gurevych (2019), [bài gốc và metadata ACL](https://aclanthology.org/D19-1410/). Không gán kết quả của bài này cho mô hình pháp luật của nhóm.
