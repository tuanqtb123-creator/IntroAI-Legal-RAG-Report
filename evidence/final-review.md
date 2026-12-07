# Lượt hiệu đính cuối: phát hiện, quyết định và bằng chứng

## Tính độc lập của phép kiểm tra

`scripts/prepare_evidence.py` đối chiếu 25 kết quả với mã chấm của hệ thống.
`scripts/audit_final_numbers.py` dùng một cài đặt công thức riêng chỉ bằng thư viện
chuẩn Python, không import `legal_rag`, để tính lại từ danh sách truy hồi/citation,
nhãn gốc và câu trả lời lưu. Kiểm tra 5 cấu hình × 5 bộ; mỗi hàng có đáp án được
kiểm tra hit rate, full recall, MRR, Hit@1, citation P/R/F1, contains_all và
joint_strict; hành vi được đọc lại từ câu trả lời trên toàn bộ câu. Các phép
trung bình, percentile, usage và hàng bảng được đối chiếu tiếp. Đây là kiểm tra
quy tắc và phép tính, không là gán nhãn pháp lý độc lập.

Kết quả máy đọc: `final-number-audit.json`. Dữ liệu hiển thị chưa làm tròn:
`metric-display-data.json`; đầu vào gốc giữ nguyên trong `original/`.

## Hiệu chỉnh làm tròn có bằng chứng

Macro Citation F1 của LLM trên robustness tính trực tiếp từ 18 tập citation/gold
là **0.7314814814814815**. Artifact tổng hợp lưu bốn chữ số là **0.7315**.
Sinh bảng ba chữ số từ giá trị đó tạo **0.732** do làm tròn hai lần. Bản cuối
ghi **0.731**, làm tròn một lần từ giá trị đầy đủ. Đã sửa Bảng 4.4 và đoạn
phân tích; không sửa kết quả suy luận, nhãn hoặc JSON tổng hợp gốc. Các hàng
khác của bảng truy hồi/chất lượng không thay giá trị hiển thị.

`make_tables.py` đọc dữ liệu đầy đủ do bộ kiểm tra độc lập tạo, còn
`plot-data.json` vẫn giữ đúng các tổng hợp được trích từ artifact. Hai metric
chất lượng trên Hình 4.2 thuộc questions nên không bị ảnh hưởng hiệu chỉnh này.

## Kiểm tra bảy bảng thực nghiệm

| Bảng | Nguồn và kết luận |
| --- | --- |
| 4.1 | `original/data/eval/final/run_log/{cau_hinh,moi_truong}.txt`, settings/index của kết quả và mã runner/config: Qwen2.5:14b, Ollama 0.40.21, T4, MiniLM 384 chiều; ứng viên 60/100/60, evaluator 10 khác app 6, warmup 3; không đổi cấu hình trong PDF. |
| 4.2 | Nhãn JSONL: 30+18+27+10+14=99; 54 có đáp án, 34 cần từ chối, 11 cần làm rõ. |
| 4.3 | Tính lại toàn bộ 8 hàng BM25/Dense/Hybrid/không xếp hạng Điều trên questions và robustness; đúng cùng chỉ mục và danh tính bộ câu hỏi. |
| 4.4 | 6 hàng macro, mẫu số 25/18/11. Chỉ hiệu chỉnh làm tròn F1 nêu trên. Joint phụ thuộc đầu ra cuối dùng LLM; fallback không bị chấm claim của đầu ra đã loại. |
| 4.5 | 93 hàng có usage gọi, 81 đầu ra cuối LLM, 12 fallback, 6 bỏ gọi; không có lượt có thời gian gọi mà thiếu usage. Sáu bỏ gọi là tra Điều trực tiếp; các lỗi lưu ở đây đều ClaimGuardRejected. |
| 4.6 | Tính lại hành vi từ text/mode; giữ mẫu số theo nhãn; 6/27 và 21/27 ngoài miền khó, 1/10 và 2/10 không khẳng định trên câu mơ hồ. Không coi từ chối là hỏi lại hữu ích. |
| 4.7 | Đối chiếu q25/r05/o08/a01 trong `cases.json` với nhãn và kết quả chính: Điều 204 thay 47; đúng 112 nhưng thiếu 05 ngày; sai phiên bản 2012/2019; suy đoán Điều 148 cho câu mơ hồ. |

Nguồn suy luận gốc là `29224ae8536c7a6df95521e3dc67e47279da2fa0`; chấm lại
hành vi tại `71c4c060b3375c6345a1deb5b7e76e9bc01d9830`. Checkout đối chiếu
`92c170ac859d060109e2f183c7263b7edd9daac3`. Không chạy lại benchmark hay mô hình
sinh; các thời gian vẫn là thời gian gốc, không là thời gian tính lại metric.

## Bootstrap

Artifact có `ci95`; `original/legal_rag/eval/metrics.py` có
`bootstrap_ci(n_resamples=1000, alpha=0.05, seed=13)`, lấy mẫu lại các câu có
đáp án, percentile trên trung bình. Tuy nhiên không có phân tích dùng CI trong
phần kết quả của PDF. Chọn bỏ đoạn nhắc rời rạc tại 4.7; giữ nguyên thảo luận
dữ liệu nhỏ, tinh chỉnh trên bộ cơ sở, một lượt đo và thiếu test độc lập.
Không tạo hoặc công bố thêm khoảng tin cậy.

## Hình, marker và cấu hình minh họa

- `ui-q05/response.json`: phản hồi thật từ UI chạy trong bản sao riêng, BM25,
  extractive/offline, k=6, không dense; câu trả lời chứa 06 tháng, citation đúng
  Bộ luật Lao động 2019/139. `capture.json` lưu viewport, phiên bản nguồn,
  SHA ảnh, trạng thái health và hai vùng chụp. Không sửa DOM hoặc nội dung ảnh;
  chỉ ghép vùng nhập và vùng kết quả cùng trạng thái, bỏ vùng câu gợi ý.
- UI giữ marker [1]. Ví dụ văn bản đổi thành [S1] theo quy ước báo cáo và nêu
  rõ sự khác biệt với nguồn học thuật. `cases.json`, kết quả gốc không bị sửa.
- `chunk-example.json`: c0 Khoản 1–3, c1 Khoản 3–4, c2 Khoản 4–5; cùng parent
  `bo-luat-lao-dong-2019::a139::full`. TikZ chỉ lược trích ý, không tự chia lại.
- Hình 4.2 đọc `plot-data.json`: 0.16260/0.19327 s và 6.08674/36.69762 s.
  Dùng điểm/đường trên trục log cơ số 10, nhãn p50/p95 và số trực tiếp; chất
  lượng ở ô riêng. Tỷ số p50 37.4338, p95 189.8775; PDF làm tròn khoảng 37/190.
- Hình 4.1 và 4.3 giữ nguyên tài nguyên; không vẽ lại chỉ để đổi hình thức.

## Kiểm tra thư mục tài liệu tham khảo

Đối chiếu PDF cung cấp và nguồn chính thức; không dùng báo cáo MCTS làm nguồn
khoa học. Không có mục tài liệu nội bộ của nhóm. Tất cả năm mục BibTeX đều
được dẫn trong nội dung, không dùng `nocite`.

| Nguồn | Kiểm tra |
| --- | --- |
| Lewis et al. | [arXiv v4](https://arxiv.org/abs/2005.11401v4), [NeurIPS 2020](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html): 12 tác giả, năm hội nghị 2020, bản v4 cập nhật 2021; DOI arXiv 10.48550/arXiv.2005.11401. |
| Manning et al. | PDF trang tên/copyright và [Cambridge](https://www.cambridge.org/highereducation/books/introduction-to-information-retrieval/669D108D20F556C5C30957D63B5AB65C): ba tác giả, 2008, ISBN 9780521865715, DOI 10.1017/CBO9780511809071. URL Stanford giữ theo trang sách; truy cập qua web tool thất bại, không suy ra URL không tồn tại. |
| Pham Tien Son et al. | [arXiv v1](https://arxiv.org/abs/2412.00657v1) và trang đầu PDF: giữ thứ tự tên Việt như PDF, 2024, DOI 10.48550/arXiv.2412.00657; không đảo họ/tên theo metadata tự động. |
| Cormack et al. | [PDF gốc](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf): Cormack, Clarke, Büttcher; SIGIR 2009, công thức k=60; DOI 10.1145/1571941.1572114. |
| Reimers & Gurevych | [ACL metadata](https://aclanthology.org/D19-1410/) và [PDF](https://aclanthology.org/D19-1410.pdf): 2019, EMNLP-IJCNLP, 3982–3992, DOI 10.18653/v1/D19-1410. Chỉ thêm để dẫn nguyên lý biểu diễn câu/cosine ở 1.3; không nhận nhóm đã huấn luyện Sentence-BERT. |

Không bổ sung Qwen bibliography vì nội dung chỉ báo cáo tên mô hình/backend
đã đo, không thêm tuyên bố kiến trúc hoặc năng lực lấy từ tài liệu bên ngoài.

## Thông tin hành chính và giới hạn còn lại

Nhóm 16 được người giám sát chỉ định trực tiếp trong phản hồi trình bày của
cuộc trao đổi này; không suy từ mẫu MCTS. Giữ bốn thành viên/MSSV và Nguyễn
Hải Vinh đúng yêu cầu. Không thêm khoa/lớp/ngày nộp cụ thể/phân công chưa biết.
Ảnh q05 không xác minh môi trường Hybrid/Qwen lịch sử. Các phép kiểm tra số
học không thay thế thẩm định ngữ nghĩa pháp lý, đánh giá test độc lập hoặc
kiểm định thống kê. Chưa kiểm tra trực tiếp Overleaf; xem build/validation.json
cho kết quả biên dịch nguồn và ZIP giải nén cục bộ.
