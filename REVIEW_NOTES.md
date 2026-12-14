# Ghi chú rà soát báo cáo Legal-RAG

Kết quả lượt kiểm tra bố trí cuối cùng được ghi tại [FINAL_QA.md](FINAL_QA.md).
Đã chuyển Bảng 1.1, Hình 2.2 và Hình 4.3 ra sau đoạn liên quan, dùng
`flafter` và barrier cục bộ để không chen giữa câu. Nội dung vẫn 32/36 trang;
giữ F1 0,731 sau kiểm tra chính xác 79/108, giữ ảnh giao diện và các tài nguyên.

## Phạm vi và trạng thái

Bản biên tập trên nhánh riêng **`docs/rewrite-legal-rag-report`**, dựa trên bộ LaTeX hiện có. Không sửa thuật toán, corpus, chỉ mục, nhãn hoặc kết quả của hệ thống. Không commit, push, merge hoặc ghi đè nhánh main. Bản báo cáo trước ở thư mục gốc workspace và `report/` được giữ nguyên; sản phẩm mới nằm trong repository báo cáo này.

Đầu vào đã truy cập được: cả ba PDF khoa học đúng phiên bản, báo cáo mẫu MCTS, logo do người giám sát chỉ định, mã nguồn hệ thống và bộ artifact đánh giá cuối. Mẫu MCTS chỉ được dùng để tham khảo trình bày; không sao chép danh tính, số nhóm, ngày nộp hoặc cấu trúc chương của mẫu.

## Thay đổi nội dung

| Phần | Biên tập chính |
| --- | --- |
| Bìa và Thông tin dự án | Điền tên đơn vị/trường, MAT1206E, học kỳ, giảng viên và bốn thành viên đúng thứ tự. Thêm logo. Thành viên tập trung ở trang thông tin; bỏ placeholder và trường chưa xác nhận. |
| Mở đầu | Viết lại theo bài toán tra cứu, lựa chọn RAG, mục tiêu, đóng góp đồ án và phương pháp; không lấy repository làm đối tượng nghiên cứu. |
| Chương 1 | Thống nhất IR/QA, BM25, embedding, RAG, RRF. Giải thích ký hiệu, biến thể cài đặt và phân biệt mô hình Lewis với pipeline extractive/LLM; có bảng nghiên cứu liên quan. |
| Chương 2 | Tách chuẩn bị dữ liệu/hỏi đáp; mô tả baseline theo Điều/Khoản; thêm ví dụ thật Điều 139, metadata và parent. Tách baseline ký tự với phương án token-budget; mô tả đúng xếp hạng Điều và mở rộng parent đang bật. |
| Chương 3 | Tập trung cách hiện thực và hành vi, có giả mã, lệnh CLI và ví dụ q05 từ đầu ra lưu. Giải thích guard/fallback, API/giao diện; không dùng số test cũ làm kết quả hiện tại. |
| Chương 4 | Thay số liệu cũ bằng bộ cuối nhất quán, đối chiếu 25 artifact với mã chấm. Tách mẫu số, hit rate/full recall, macro citation, joint, behavior, calls/LLM-used/fallback và thời gian đo. Phân tích lỗi q25, r05, o08, a01 của cấu hình chính. Không dùng B2 dựng lại như B2 gốc. |
| Kết luận | Đối chiếu mục tiêu, kết quả và hạn chế đã nêu; ưu tiên dữ liệu/test độc lập, lựa chọn bằng chứng, phạm vi phiên bản, làm rõ và đánh giá LLM. |
| Tài liệu tham khảo | Giữ ba nguồn nền tảng và RRF gốc; bỏ projectcode/projectarchitecture/projectevaluation cùng mọi cite phụ thuộc. GitHub hệ thống chỉ trình bày một lần ở Thông tin dự án. |

## Dung lượng và hình/bảng

**32 trang nội dung chính / 36 trang PDF tổng cộng.** Cách tính: bìa 1; thông tin dự án 1; mục lục 1; nội dung chính 32; tài liệu tham khảo 1. Tăng một trang so với bản trước để giữ ảnh trả lời thật đủ đọc, không giảm cỡ chữ hoặc giãn dòng; vẫn trong giới hạn 28–32. Đã bỏ danh mục hình/bảng. Bìa không số; Thông tin dự án là trang 1, mục lục trang 2, Mở đầu bắt đầu trang 3 và không đặt lại số trang.

| Phần nội dung | Trang Ả Rập | Số trang |
| --- | --- | ---: |
| Mở đầu | 3–4 | 2 |
| Chương 1 | 5–9 | 5 |
| Chương 2 | 10–15 | 6 |
| Chương 3 | 16–22 | 7 |
| Chương 4 | 23–32 | 10 |
| Kết luận | 33–34 | 2 |

Chương 4 dài hơn ngân sách định hướng 8 trang để giải thích đúng metric, mẫu số, fallback và bốn lỗi; tổng nội dung vẫn trong khoảng 28–32 trang, cỡ 12 pt, giãn dòng 1,27. Không có tiểu mục con đơn lẻ: dùng chapter/section.

**6 hình đánh số:** kiến trúc; ba chunk–parent Điều 139; giao diện thật trả lời q05; truy hồi BM25–Dense–Hybrid; hai ô chất lượng/độ trễ extractive–LLM; hành vi ngoài miền/mơ hồ. Logo không tính là hình thực nghiệm. Biểu đồ đọc dữ liệu đã kiểm chứng, có script tái tạo; hatch và marker hỗ trợ phân biệt khi in xám. Độ trễ dùng trục logarit có nhãn theo giây.

**12 bảng:** nghiên cứu liên quan; yêu cầu; corpus; công nghệ; giả mã; cấu hình; bộ câu hỏi/mẫu số; truy hồi; trả lời; gọi LLM/fallback; hành vi; bốn trường hợp lỗi. Bảng dùng booktabs, không có ảnh chụp bảng.

## Nguồn kết quả và kiểm chứng

Chi tiết phiên bản nguồn, dấu vết suy luận gốc/chấm lại, model, backend, cấu hình và băm artifact ở `evidence/provenance.json`, `evidence/README.md`. `mapping.json` nối số liệu với hình/bảng; `cases.json` giữ nhãn và đầu ra đầy đủ; `original/` giữ phần bằng chứng chọn lọc.

Đã đọc final_report JSON/Markdown, slide_table, từng kết quả chính/so sánh và mã metric/runner/rescore. Đối chiếu 25 artifact: k=10, warmup=3, baseline/dataset nhất quán, dense hoạt động; tính lại các điểm và aggregate từ đầu ra đã lưu. So sánh extractive–LLM có danh sách truy hồi giống hệt ở từng câu trên cả năm bộ. Chấm lại hành vi không phải chạy lại mô hình. Không gọi API trả phí, huấn luyện hoặc chạy lại benchmark lớn trong nhiệm vụ biên tập.

## Kiểm tra LaTeX/PDF/ZIP

- XeLaTeX + Natbib/BibTeX, TeX Live 2026 portable sẵn trong workspace; TEMP/TMP/TEXMF và PATH chỉ áp dụng cho tiến trình biên dịch con. Không cài hệ thống hoặc sửa PATH toàn cục.
- Chạy đủ lượt XeLaTeX/BibTeX và thêm lượt ổn định khi mục lục/tham chiếu cần cập nhật.
- Bản nguồn và bản ZIP giải nén được biên dịch ở hai thư mục build riêng; số trang và toàn văn PDF trùng nhau.
- Không lỗi LaTeX/BibTeX, undefined citation/reference, missing glyph hoặc overfull box. Không có `??`, `[?]`, chữ thay thế Unicode. Còn hai cảnh báo underfull nhẹ ở mục Sentence-BERT trong bibliography; nội dung không bị cắt hoặc chồng chữ.
- Đã render toàn bộ 36 trang bằng Poppler và rà từng trang qua ảnh; xem lớn bìa, thông tin, mục lục, công thức, sơ đồ, bảng, biểu đồ, CLI, giao diện và bibliography. Lượt cuối sửa nhãn chồng lấn của sơ đồ chunk mới và nhãn số sát trục của biểu đồ độ trễ.
- Tất cả font trong PDF được nhúng. Kiểm tra tọa độ text không có phần vượt khổ trang.
- Kiểm tra text và hyperlink: GitHub hệ thống chỉ xuất hiện một lần trên trang PDF 2; không có URL repository báo cáo. Không có ngày chạy, commit, checksum, working tree hoặc giọng kiểm toán nguồn trong nội dung PDF.
- Đối chiếu tên, MSSV, giảng viên và mã học phần trong text PDF; đúng bốn chương. Các năm công bố, số hiệu và năm luật vẫn giữ.
- ZIP có 23 tài nguyên biên dịch, `main.tex` ở gốc, gồm ba PDF biểu đồ vector và ảnh trả lời thật cần thiết. Không chứa `report.pdf`, evidence, scripts, log, corpus, model hoặc PDF tài liệu tham khảo.
- **Chưa upload hoặc kiểm tra trực tiếp trên Overleaf.** Kiểm tra tương thích dựa trên package TeX Live phổ biến, đường dẫn tương đối, font TeX Live, nguồn tự chứa và biên dịch bản giải nén cục bộ.

## Những phần còn cần người giám sát lưu ý

1. **Thông tin hành chính tùy chọn:** đã xác nhận STT nhóm 16 và tháng/năm trên bìa là 12/2026. Chưa có khoa, lớp hành chính, ngày nộp cụ thể và phân công chi tiết. Đã bỏ các trường này khỏi PDF; chỉ bổ sung khi xác nhận. Không cần bổ sung để biên dịch/sử dụng hiện tại.
2. **Ảnh giao diện:** đã chạy và chụp q05 trong bản sao riêng của ứng dụng, BM25–extractive, offline, top-k=6. Dense tắt vì runtime hashing khác chữ ký MiniLM của chỉ mục; không dùng hashing để so vector MiniLM. Ảnh là minh họa chức năng thật, không tái hiện benchmark Hybrid/Qwen trên T4. Cấu hình và JSON phản hồi ở `evidence/ui-q05/`. Nhãn 82% và thời gian trong ảnh là hiển thị của ứng dụng cho câu này, không phải xác suất đúng đã hiệu chuẩn hoặc số đo của benchmark.
3. **Chất lượng pháp lý:** chưa có tập test độc lập hoặc đánh giá thủ công chuyên môn quy mô lớn. Metric chuỗi/citation/claim vẫn là proxy; báo cáo nêu rõ thay vì nhận chất lượng tuyệt đối.
4. **Trọng số lịch sử và candidate:** metadata mô hình đủ mô tả thí nghiệm, chưa là bằng chứng toàn bộ nguồn gốc trọng số baseline lịch sử. B2 dựng lại khác artifact B2 gốc; không đưa vào so sánh chính. Các giới hạn này không được che bằng việc đổi tên phương pháp.
5. **Kiểm thử chức năng:** không chạy lại bộ test hệ thống hoặc công bố một số test hiện tại khi chưa có log tương ứng; không thay kiểm thử chức năng bằng điểm benchmark.

## Sản phẩm

- `main.tex`, `preamble.tex`, `chapters/`, `tables/`, `figures/`, `references.bib`: nguồn báo cáo.
- `report.pdf`: PDF đã biên dịch/rà soát.
- `report-overleaf.zip`: chỉ tài nguyên cần biên dịch.
- `scripts/draw_results.py`, `scripts/make_tables.py`: tái tạo hình/bảng từ dữ liệu kiểm chứng.
- `scripts/prepare_evidence.py`, `scripts/build_report.py`, `scripts/package_verify.py`: công cụ đối chiếu và nghiệm thu.
- `evidence/`: hồ sơ ngoài PDF, không nằm trong ZIP.

Trạng thái kiểm tra máy đọc được: `evidence/build/validation.json`. Nguồn hệ thống vẫn sạch, không có thay đổi được theo dõi; nhánh main của repository báo cáo chưa được cập nhật.

## Điều chỉnh theo phản hồi trình bày

- Bìa đổi thành BÁO CÁO MÔN HỌC; bôi đậm dòng học phần/mã; ghi Hà Nội, 12/2026 và thêm khung bao bo góc.
- Trang Thông tin dự án thay hàng giảng viên bằng STT nhóm 16; giảng viên vẫn giữ trên bìa.
- Đánh số Ả Rập liên tục bắt đầu từ 1 ở Thông tin dự án; bỏ danh mục hình và bảng riêng.
- Tiêu đề Chuẩn bị dữ liệu trong Hình 2.1 được neo phía trên và tạo khoảng cách với ô nguồn.
- Đã biên dịch nguồn/ZIP giải nén, kiểm tra bìa, trang thông tin, mục lục, số trang và sơ đồ sau sửa; không thay nội dung học thuật hoặc số liệu.


## Lượt hiệu đính cuối

Đây là hiệu đính có kiểm soát, không viết lại từ đầu. Giữ nguyên bốn chương,
các công thức BM25/cosine/RRF/RAG, thiết kế truy hồi, phân biệt extractive/LLM,
chỉ mục cơ sở, heuristic/xếp hạng Điều/parent, bốn ca lỗi và giới hạn dữ liệu.
Hình 4.1 và 4.3 giữ nguyên; không thêm benchmark hoặc tuyên bố tổng quát.

- Chương 1: bổ sung một citation Sentence-BERT đúng chỗ giải thích biểu diễn
  câu; giữ lý thuyết và bảng nghiên cứu liên quan hiện có.
- Chương 2: định nghĩa thuật ngữ, tách ba chunk c0/c1/c2 đúng Khoản 1–3/3–4/4–5;
  giữ metadata và parent. Giải thích marker nguồn pháp luật ngay lần đầu.
- Chương 3: q05 dùng [S1] theo quy ước trình bày; dữ liệu gốc giữ nguyên.
  Thay ảnh trang chủ bằng hai vùng chụp từ câu trả lời thật đã hoàn thành;
  caption nêu BM25/extractive k=6 và phân biệt marker [1] gốc trên ảnh.
- Chương 4: Hình 4.2 dùng trục logarit theo giây, số trực tiếp, p50/p95 tách
  với trục chất lượng. Đối chiếu 25 báo cáo bằng mã chấm và một cài đặt công
  thức độc lập không import mã dự án. Xác nhận 99/54/34/11, các mẫu số
  25/18/11, 93 gọi/81 dùng LLM/12 fallback/6 bỏ gọi và bốn ca lỗi.
- Phát hiện duy nhất làm thay đổi số hiển thị: F1 LLM/robustness tính đầy đủ
  0.731481… → 0,731; bảng trước 0,732 do làm tròn hai lần qua 0.7315. Sửa
  bảng và đoạn phân tích, giữ artifact gốc. Các số khác và Kết luận nhất quán.
- Bootstrap có trong artifact, 1.000 lần, seed 13, alpha 0,05; không dùng
  trong phân tích kết quả nên bỏ nhắc rời rạc ở 4.7. Không tạo CI mới.
- Tài liệu: đối chiếu bốn nguồn cũ và SBERT với PDF/nguồn chính thức; thêm
  DOI RAG/Manning và SBERT. Cả năm mục được cite, không có nguồn nội bộ nhóm.
- Nhóm 16 giữ theo chỉ định trực tiếp của người giám sát trong lượt phản hồi
  trước; không lấy số nhóm từ báo cáo mẫu. Không có thông tin hành chính mới
  cần hỏi để sử dụng bản này.

Bằng chứng chi tiết: `evidence/final-review.md`, `final-number-audit.json`,
`metric-display-data.json`, `ui-q05/`, `mapping.json` và `build/validation.json`.
Script mới `audit_final_numbers.py` kiểm tra phép tính; `capture_ui.py` chụp
ứng dụng thật. Chạy minh họa trong bản sao riêng, không sửa repository hệ thống.
Giới hạn còn lại: chưa thẩm định pháp lý độc lập, không tái chạy Hybrid/Qwen
lịch sử, chưa kiểm tra trực tiếp Overleaf; hai underfull nhẹ ở bibliography.

## R06 — Rà soát tài liệu sau R01–R05

R06 đồng bộ kết luận theo RQ1–RQ3, thêm phụ lục truy xuất nguồn, ghi rõ mẫu số p50 và Demo refuse/clarify, bỏ nhận định chất lượng diễn đạt chưa đo. Log audit token được đối chiếu hash với candidate dựng lại; khác B2 gốc, không đảo kết quả giảm joint strict. Xem `evidence/candidate-token-audit.md` và `revision/REVIEW_DISPOSITION.md`. Không sửa repository hệ thống, không chạy benchmark mới; SYS01–SYS08 vẫn OPEN. Chưa sửa slide. Kết quả build chính thức và reviewer visual gate xem checkpoint R06/FINAL_QA.
