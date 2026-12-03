# Báo cáo: Hỏi đáp văn bản pháp luật Việt Nam bằng RAG

Báo cáo học thuật cho học phần **Nhập môn Trí tuệ Nhân tạo**, phân tích hệ thống hỏi đáp văn bản pháp luật Việt Nam theo kiến trúc Retrieval-Augmented Generation (RAG).

**[Xem hoặc tải báo cáo PDF](report.pdf)** · **[Tải project ZIP cho Overleaf](report-overleaf.zip)**

## Phạm vi báo cáo

Báo cáo viết bằng tiếng Việt, có **4 chương**, 29 trang nội dung chính và 35 trang tổng cộng. Nội dung gồm cơ sở lý thuyết, thiết kế, triển khai và đánh giá hệ thống; có công thức, sơ đồ TikZ, bảng kết quả và tài liệu tham khảo tự động.

| Chương | Nội dung |
| --- | --- |
| 1. Cơ sở lý thuyết | NLP, Information Retrieval, BM25, embedding, RAG, RRF, reranking và nghiên cứu liên quan. |
| 2. Phân tích và thiết kế hệ thống | Yêu cầu, kiến trúc, nguồn dữ liệu, tiền xử lý, chunking theo cấu trúc pháp luật, truy hồi và trích dẫn. |
| 3. Triển khai hệ thống | Corpus/chỉ mục, tokenizer, thuật toán, quy trình truy vấn, trả lời extractive, LLM tùy chọn, CLI, API và giao diện. |
| 4. Thực nghiệm và đánh giá | Bộ câu hỏi phát triển, định nghĩa metric theo mã nguồn, nguồn kết quả, phân tích lỗi, hạn chế và hướng đánh giá tiếp theo. |

Mở đầu, kết luận và tài liệu tham khảo không đánh số chương. Các thông tin hành chính chưa được xác nhận trên trang bìa vẫn giữ placeholder: trường/khoa, giảng viên, nhóm/lớp/học kỳ, họ tên–mã sinh viên và địa điểm–thời gian nộp.

## Repository hệ thống RAG

Mã nguồn hệ thống của nhóm: **[Terivn/Ai_Project](https://github.com/Terivn/Ai_Project)**.

Báo cáo đối chiếu với nhánh `main` tại commit [`922834e22ef45621673e3032ea49a4e52937f6f7`](https://github.com/Terivn/Ai_Project/tree/922834e22ef45621673e3032ea49a4e52937f6f7), ngày khảo sát **03/12/2026**. Repository này chỉ công bố báo cáo và tài nguyên biên dịch, được quản lý độc lập với mã nguồn hệ thống.

Chế độ trả lời mặc định của hệ thống là **extractive**. LLM là tùy chọn; báo cáo không nhận đã fine-tune hoặc đánh giá thành công các chức năng neural tùy chọn khi chưa có bằng chứng.

## Biên dịch bằng XeLaTeX

Cần một bản TeX Live hoặc MiKTeX có các package sử dụng trong `preamble.tex`. Từ thư mục chứa `main.tex`, chạy lần lượt:

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

Project sử dụng **XeLaTeX + Natbib/BibTeX**, style `unsrtnat`; không dùng Biber. Có thể dùng `latexmk -xelatex main.tex` nếu đã cài latexmk.

Phông chữ TeX Gyre Termes, TeX Gyre Heros và Latin Modern Mono lấy từ TeX Live. Sơ đồ vẽ bằng TikZ; không cần Python, shell escape, API key, mô hình AI hoặc dữ liệu RAG để biên dịch báo cáo.

## Sử dụng trên Overleaf

1. Tải [report-overleaf.zip](report-overleaf.zip) từ repository này.
2. Trên Overleaf, chọn **New Project → Upload Project**, rồi upload ZIP.
3. Chọn **Main document: `main.tex`** và **Compiler: XeLaTeX**.
4. Nhấn **Recompile**. Overleaf xử lý BibTeX để cập nhật mục lục, trích dẫn và tài liệu tham khảo.
5. Điền thông tin bìa đã được xác nhận và biên dịch lại nếu cần.

`main.tex` nằm ngay ở gốc ZIP và mọi tài nguyên LaTeX dùng đường dẫn tương đối. ZIP không chứa PDF đầu ra, mã nguồn RAG, corpus, bộ TeX hoặc PDF tài liệu tham khảo.

Đã biên dịch cục bộ bằng TeX Live 2026 và kiểm tra bản ZIP giải nén. **Chưa kiểm tra trực tiếp trên Overleaf.**

## Cấu trúc tệp

```text
.
├── main.tex
├── preamble.tex
├── references.bib
├── chapters/
│   ├── introduction.tex
│   ├── chapter1.tex
│   ├── chapter2.tex
│   ├── chapter3.tex
│   ├── chapter4.tex
│   └── conclusion.tex
├── figures/architecture.tex
├── tables/
│   ├── corpus.tex
│   ├── results.tex
│   └── technologies.tex
├── report.pdf
├── report-overleaf.zip
├── README.md
├── .latexmkrc
├── .gitignore
└── .gitattributes
```

## Nguồn số liệu và giới hạn kết luận

- **Kết quả hybrid/MiniLM công bố** lấy từ [`docs/EVALUATION.md` tại commit khảo sát](https://github.com/Terivn/Ai_Project/blob/922834e22ef45621673e3032ea49a4e52937f6f7/docs/EVALUATION.md): Recall@10 nhị phân 0,9600 và citation F1 0,9200. Báo cáo ghi rõ lần hybrid này chưa được tái lập bằng đúng MiniLM trong đợt khảo sát.
- **Lượt BM25 bổ sung** trên chỉ mục hiện có dùng BM25 + heuristic + extractive, top-k=10, dense tắt, không dựng lại chỉ mục: Recall@10 nhị phân 0,9600; citation F1 0,8400; contains rate 0,8400; từ chối 5/5 câu ngoài miền. Hai nguồn kết quả khác điều kiện và không tạo thành ablation kiểm soát.
- **Corpus kiểm đếm tại commit** có 7 văn bản, 1.216 Điều, 3.281 chunk và 697 parent. Báo cáo nêu rõ sai khác với con số 3.282 chunk trong tài liệu dự án.
- **66 kiểm thử chức năng đạt** trong lần khảo sát; fixture tích hợp sử dụng hashing. Kết quả này không thay thế kiểm chứng chất lượng neural/LLM.
- Bộ 30 câu đã được dùng trong phát triển và tinh chỉnh: **không phải tập test độc lập**. Chưa có bằng chứng để khẳng định chất lượng tổng quát trên câu hỏi pháp luật mới.

PDF đã được rà soát tiếng Việt, công thức, bảng biểu và trích dẫn. Không có lỗi biên dịch nghiêm trọng, tràn lề hoặc tham chiếu chưa xác định; còn hai cảnh báo `Underfull hbox` nhẹ về giãn khoảng trắng.

Các ví dụ pháp luật phản ánh corpus được khảo sát, không xác nhận tình trạng hiệu lực hiện hành hoặc thay thế tư vấn pháp lý.

## Ba tài liệu khoa học chính

1. Patrick Lewis và cộng sự. **Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks**. *Advances in Neural Information Processing Systems*, 33, 9459–9474, 2020. [arXiv:2005.11401v4](https://arxiv.org/abs/2005.11401v4).
2. Pham Tien Son, Nguyen Doan Hieu, Nguyen Dai An và Dinh Viet Sang. **Improving Vietnamese Legal Document Retrieval using Synthetic Data**. arXiv:2412.00657v1, 2024. [Bài nghiên cứu](https://arxiv.org/abs/2412.00657v1).
3. Christopher D. Manning, Prabhakar Raghavan và Hinrich Schütze. **Introduction to Information Retrieval**. Cambridge University Press, 2008. [Trang sách của tác giả](https://nlp.stanford.edu/IR-book/).

Thông tin BibTeX đầy đủ và các nguồn bổ sung được lưu trong [`references.bib`](references.bib). PDF các tài liệu tham khảo không được phân phối trong repository này.
