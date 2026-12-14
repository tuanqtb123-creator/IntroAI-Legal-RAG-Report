# Hồ sơ nguồn và quy tắc chấm (ngoài PDF)

## Bộ nguồn đã chọn

- Mã hệ thống đang đọc: `92c170ac859d060109e2f183c7263b7edd9daac3` (main).
- Đầu ra suy luận gốc: `29224ae8536c7a6df95521e3dc67e47279da2fa0`, thời điểm `2026-12-06T13:20:17+00:00`.
- Chấm lại hành vi: `71c4c060b3375c6345a1deb5b7e76e9bc01d9830`, `2026-12-06T15:03:44+00:00`. Chỉ thay cách chấm answer/refuse/clarify từ nội dung, **không chạy lại mô hình**. Một thay đổi hành vi được báo cáo: LLM/ambiguous/a07.
- Diff giữa phiên bản suy luận và phiên bản chấm lại chỉ tác động các phần eval của gói `legal_rag`; thuật toán truy hồi/sinh không đổi. Mã metric/runner ở checkout hiện tại trùng phiên bản chấm lại đối với các tệp đã đối chiếu.
- Trục so sánh chính trong PDF: baseline 3.281 chunk; 5 bộ câu hỏi; 5 cấu hình × 5 bộ = 25 tệp kết quả. Không lấy phép đo BM25 cũ của báo cáo trước.
- Chương 4 có bảng riêng cho chỉ mục ứng viên chia token dựng lại trên Dev, Robustness và Demo. Ứng viên có corpus khác B2 gốc; không gộp số ứng viên với artifact B2 gốc hoặc trục baseline.

## Tổ chức

Các snapshot `original/` và log biên dịch thô được giữ cục bộ, không đưa
lên GitHub cùng báo cáo. Bản công khai giữ số liệu đã trích xuất, ánh xạ và
định danh/hash nguồn để đối chiếu với repository hệ thống ở phiên bản nêu
trên. Muốn chạy lại kiểm tra dựa trên snapshot cần chuẩn bị nguồn tương ứng;
biên dịch LaTeX và tái tạo hình từ số liệu đã trích xuất không cần snapshot.

- `original/`: các JSON đầu ra đã lưu, bộ câu hỏi, cấu hình/môi trường, mô tả audit và mã chấm/điều phối liên quan. Đây là phần chọn lọc, không phải bản sao toàn bộ hệ thống; không có corpus đầy đủ hoặc trọng số.
- `provenance.json`: phiên bản nguồn, snapshot suy luận/chấm lại, từng file và hash byte cục bộ, các kiểm tra tương thích.
- `plot-data.json` và `metric-display-data.json`: số liệu độ trễ, hành vi và metric dùng vẽ hình/sinh bảng; trích xuất hoặc tính lại từ kết quả gốc sau kiểm tra.
- `cases.json`: đầu ra đầy đủ và nhãn của q05, q25, r05, o08, a01.
- `cases-extra.json`: các hàng đã lưu o22–o27, r08, q21/q22 với nguồn và hash snapshot.
- `candidate-rebuilt.json`: ba bộ ứng viên, đường dẫn/URL/hash nguồn, định danh corpus/chỉ mục, mẫu số, metric đầy đủ và giá trị hiển thị làm tròn một lần.
- `chunk-example.json`: chỉ các child/parent Điều 139 dùng dựng minh họa.
- `mapping.json`: ánh xạ artifact → bảng/hình/đoạn minh họa.
- `build/`: log và kết quả nghiệm thu tài liệu, tạo khi đóng gói.

## R06 — Bổ sung và cách khôi phục bằng chứng

`candidate-token-audit.md` đối chiếu hash đầu vào log audit với corpus SHA-256 của candidate dựng lại; log báo 0/6.981 chunk vượt 128 token, không gán cho B2 gốc. Đây là đối chiếu artifact lịch sử, không chạy lại tokenizer. `revision/REVIEW_DISPOSITION.md` ở gốc repository phân loại 127 mục phản biện; SYS01–SYS08 vẫn OPEN.

Để tái lập audit, dùng checkout riêng của `Terivn/Ai_Project` tại `92c170ac859d060109e2f183c7263b7edd9daac3`, sao chép các file nguồn vào `evidence/original/` theo đường dẫn tương đối trong `provenance.json`, `candidate-rebuilt.json` và `cases-extra.json`; bổ sung `data/eval/final_report.json` và ba `data/eval/final/candidate/{questions,robustness,demo_questions}/results.json` nếu thiếu. Đối chiếu hash file đã lưu và giữ byte gốc; nếu không khớp, dừng và kiểm tra nguồn/line ending, không sửa expected hash hoặc metric để audit pass. Không chạy lại `prepare_evidence.py` trên bản R06 vì script chuẩn bị ban đầu có thể ghi đè evidence đã duyệt. Audit, sinh bảng/hình và package verify không chạy mô hình.

## Các kiểm tra đã chạy

Script `prepare_evidence.py` đọc 25 báo cáo, xác nhận k=10, warmup=3, cùng danh tính manifest, cùng dataset cho các biến thể, dense hoạt động trên cùng chỉ mục. Nó tính lại từ đầu ra đã lưu: Recall/Full recall/MRR/Hit@1, citation P/R/F1, joint strict và hành vi từng câu. Các khối tổng hợp retrieval/citation/joint/behavior/answers/latency/generation/claims được đối chiếu với aggregate theo mã hiện tại; không thay dữ liệu gốc. So sánh từng danh sách truy hồi giữa extractive và LLM trùng nhau trên cả năm bộ.

Manifest identity của lần chạy là hash JSON chuẩn hóa, khác với hash byte của file. CRLF/LF có thể làm hash file corpus hoặc dataset trong checkout khác hash byte Linux ở artifact. Hồ sơ giữ riêng cả danh tính được artifact công bố và hash byte file sao chép, không thay hash này bằng hash kia. Kiểm tra cùng snapshot giữa các lượt dựa trên định danh ghi trong kết quả và cùng bộ câu hỏi; không nhận đã chứng minh provenance trọng số lịch sử từ metadata.

## Quy tắc đọc số liệu

Retrieval: chỉ trên 25/18/11 câu có đáp án. Trường dữ liệu legacy `recall@10` là Hit@10, chỉ báo có ít nhất một Điều vàng; Full Recall@10 là tỷ lệ Điều vàng. Citation được dedup theo cặp văn bản–Điều, citation thiếu số Điều vẫn tính sai; P/R/F1 macro theo câu. Joint strict yêu cầu đủ Điều truy hồi, citation recall theo số Điều, đủ cụm vàng; claim_support >= 0,7 chỉ áp dụng khi đầu ra cuối dùng LLM. Fallback extractive không bị áp điểm claim của bản LLM đã loại.

Behavior answer yêu cầu nội dung không phải từ chối và chứa đủ cụm; refuse/clarify chấp nhận không khẳng định. Clarify vì vậy không phải metric chất lượng câu hỏi làm rõ. `llm_used` nghĩa đầu ra cuối có mode LLM, không nghĩa mọi đầu ra đó khẳng định câu trả lời. `llm_tokens.n_calls` khác `llm_used`; fallback có thể đã gọi và tiêu token. Sáu câu bỏ gọi của cấu hình LLM là article lookup, không phải từ chối trước LLM.

Độ trễ từ đồng hồ quanh ask, sau 3 lượt warmup; không tải model, không HTTP/browser, không API cache. Thời gian sinh là phần dư sau truy hồi. Percentile dùng chỉ số làm tròn, không cộng các percentile thành tổng. Một lượt mỗi cấu hình, chưa đo lặp/kiểm định.

Claim block lấy cả báo cáo của LLM bị loại: mẫu số questions là 30, dù cuối cùng chỉ 25 output mode LLM. Citation faithfulness/claim support là heuristic; không coi là chấm nghĩa pháp lý. Bảng ứng viên dựng lại là so sánh riêng, không phải kết quả của B2 gốc.

## Nguồn hình

`ui-q05.png` thay ảnh trang chủ trong PDF: ảnh thật từ ứng dụng chạy riêng, BM25–extractive/offline k=6; dense tắt do không khớp chữ ký encoder. Hai vùng nhập và kết quả được chụp cùng trạng thái rồi ghép, bỏ vùng gợi ý. Xem `ui-q05/{capture,response}.json`; không coi ảnh này là lượt benchmark Hybrid/Qwen. `ui-home.png` cũ giữ làm tài nguyên lịch sử, không còn trong PDF/ZIP. Logo do người giám sát cung cấp. Kiến trúc/chunk là sơ đồ TikZ; c0/c1/c2 tách đúng Khoản 1–3/3–4/4–5 trong dữ liệu. Ba biểu đồ vector đọc `plot-data.json`; riêng Hình 4.2 đổi trục logarit theo giây. Các PDF khoa học và báo cáo mẫu không được phân phối kèm.

## Hiệu đính cuối

`final-review.md` ghi phát hiện và các quyết định. `final-number-audit.json` là kết quả phép tính độc lập không import mã chấm hệ thống. `metric-display-data.json` giữ giá trị đầy đủ để bảng làm tròn một lần: LLM/robustness Citation F1 là 0.731481…, hiển thị 0,731 thay 0,732 do làm tròn hai lần từ tổng hợp bốn chữ số. BM25/Demo Citation F1 là 0.848484… → 0,848; candidate/robustness MRR là 0.856481… → 0,856 và Citation F1 là 0.481481… → 0,481. `ci95` của bốn hàng joint strict trong PDF lấy từ raw kết quả, bootstrap seed 13, 1.000 lần lấy mẫu lại. Kết quả gốc giữ nguyên. Quy ước [S1] chỉ áp dụng cho ví dụ văn bản, ảnh và JSON giữ marker gốc.
