# Hồ sơ nguồn và quy tắc chấm (ngoài PDF)

## Bộ nguồn đã chọn

- Mã hệ thống đang đọc: `92c170ac859d060109e2f183c7263b7edd9daac3` (main).
- Đầu ra suy luận gốc: `29224ae8536c7a6df95521e3dc67e47279da2fa0`, thời điểm `2026-12-06T13:20:17+00:00`.
- Chấm lại hành vi: `71c4c060b3375c6345a1deb5b7e76e9bc01d9830`, `2026-12-06T15:03:44+00:00`. Chỉ thay cách chấm answer/refuse/clarify từ nội dung, **không chạy lại mô hình**. Một thay đổi hành vi được báo cáo: LLM/ambiguous/a07.
- Diff giữa phiên bản suy luận và phiên bản chấm lại chỉ tác động các phần eval của gói `legal_rag`; thuật toán truy hồi/sinh không đổi. Mã metric/runner ở checkout hiện tại trùng phiên bản chấm lại đối với các tệp đã đối chiếu.
- Bộ chọn cho PDF: baseline 3.281 chunk; 5 bộ câu hỏi; 5 cấu hình × 5 bộ = 25 tệp kết quả. Không lấy phép đo BM25 cũ của báo cáo trước.
- B2 dựng lại có corpus khác B2 gốc; không dùng so sánh định lượng B2 trong PDF.

## Tổ chức

Các snapshot `original/` và log biên dịch thô được giữ cục bộ, không đưa
lên GitHub cùng báo cáo. Bản công khai giữ số liệu đã trích xuất, ánh xạ và
định danh/hash nguồn để đối chiếu với repository hệ thống ở phiên bản nêu
trên. Muốn chạy lại kiểm tra dựa trên snapshot cần chuẩn bị nguồn tương ứng;
biên dịch LaTeX và tái tạo hình từ số liệu đã trích xuất không cần snapshot.

- `original/`: các JSON đầu ra đã lưu, bộ câu hỏi, cấu hình/môi trường, mô tả audit và mã chấm/điều phối liên quan. Đây là phần chọn lọc, không phải bản sao toàn bộ hệ thống; không có corpus đầy đủ hoặc trọng số.
- `provenance.json`: phiên bản nguồn, snapshot suy luận/chấm lại, từng file và hash byte cục bộ, các kiểm tra tương thích.
- `plot-data.json`: số liệu dùng vẽ hình và sinh bảng; trích xuất từ kết quả gốc sau kiểm tra.
- `cases.json`: đầu ra đầy đủ và nhãn của q05, q25, r05, o08, a01.
- `chunk-example.json`: chỉ các child/parent Điều 139 dùng dựng minh họa.
- `mapping.json`: ánh xạ artifact → bảng/hình/đoạn minh họa.
- `build/`: log và kết quả nghiệm thu tài liệu, tạo khi đóng gói.

## Các kiểm tra đã chạy

Script `prepare_evidence.py` đọc 25 báo cáo, xác nhận k=10, warmup=3, cùng danh tính manifest, cùng dataset cho các biến thể, dense hoạt động trên cùng chỉ mục. Nó tính lại từ đầu ra đã lưu: Recall/Full recall/MRR/Hit@1, citation P/R/F1, joint strict và hành vi từng câu. Các khối tổng hợp retrieval/citation/joint/behavior/answers/latency/generation/claims được đối chiếu với aggregate theo mã hiện tại; không thay dữ liệu gốc. So sánh từng danh sách truy hồi giữa extractive và LLM trùng nhau trên cả năm bộ.

Manifest identity của lần chạy là hash JSON chuẩn hóa, khác với hash byte của file. CRLF/LF có thể làm hash file corpus hoặc dataset trong checkout khác hash byte Linux ở artifact. Hồ sơ giữ riêng cả danh tính được artifact công bố và hash byte file sao chép, không thay hash này bằng hash kia. Kiểm tra cùng snapshot giữa các lượt dựa trên định danh ghi trong kết quả và cùng bộ câu hỏi; không nhận đã chứng minh provenance trọng số lịch sử từ metadata.

## Quy tắc đọc số liệu

Retrieval: chỉ trên 25/18/11 câu có đáp án. Recall@10 là chỉ báo có ít nhất một Điều vàng; full recall là tỷ lệ Điều vàng. Citation được dedup theo cặp văn bản–Điều, citation thiếu số Điều vẫn tính sai; P/R/F1 macro theo câu. Joint strict yêu cầu đủ Điều truy hồi, citation recall theo số Điều, đủ cụm vàng; claim_support >= 0,7 chỉ áp dụng khi đầu ra cuối dùng LLM. Fallback extractive không bị áp điểm claim của bản LLM đã loại.

Behavior answer yêu cầu nội dung không phải từ chối và chứa đủ cụm; refuse/clarify chấp nhận không khẳng định. Clarify vì vậy không phải metric chất lượng câu hỏi làm rõ. `llm_used` nghĩa đầu ra cuối có mode LLM, không nghĩa mọi đầu ra đó khẳng định câu trả lời. `llm_tokens.n_calls` khác `llm_used`; fallback có thể đã gọi và tiêu token. Sáu câu bỏ gọi của cấu hình LLM là article lookup, không phải từ chối trước LLM.

Độ trễ từ đồng hồ quanh ask, sau 3 lượt warmup; không tải model, không HTTP/browser, không API cache. Thời gian sinh là phần dư sau truy hồi. Percentile dùng chỉ số làm tròn, không cộng các percentile thành tổng. Một lượt mỗi cấu hình, chưa đo lặp/kiểm định.

Claim block lấy cả báo cáo của LLM bị loại: mẫu số questions là 30, dù cuối cùng chỉ 25 output mode LLM. Citation faithfulness/claim support là heuristic; không coi là chấm nghĩa pháp lý. Không dùng ước tính tiền hoặc B2 để mở rộng kết luận trong PDF.

## Nguồn hình

`ui-q05.png` thay ảnh trang chủ trong PDF: ảnh thật từ ứng dụng chạy riêng, BM25–extractive/offline k=6; dense tắt do không khớp chữ ký encoder. Hai vùng nhập và kết quả được chụp cùng trạng thái rồi ghép, bỏ vùng gợi ý. Xem `ui-q05/{capture,response}.json`; không coi ảnh này là lượt benchmark Hybrid/Qwen. `ui-home.png` cũ giữ làm tài nguyên lịch sử, không còn trong PDF/ZIP. Logo do người giám sát cung cấp. Kiến trúc/chunk là sơ đồ TikZ; c0/c1/c2 tách đúng Khoản 1–3/3–4/4–5 trong dữ liệu. Ba biểu đồ vector đọc `plot-data.json`; riêng Hình 4.2 đổi trục logarit theo giây. Các PDF khoa học và báo cáo mẫu không được phân phối kèm.

## Hiệu đính cuối

`final-review.md` ghi phát hiện và các quyết định. `final-number-audit.json` là kết quả phép tính độc lập không import mã chấm hệ thống. `metric-display-data.json` giữ giá trị đầy đủ để bảng làm tròn một lần: LLM/robustness Citation F1 là 0.731481…, hiển thị 0,731 thay 0,732 do làm tròn hai lần từ tổng hợp bốn chữ số. Kết quả gốc giữ nguyên. Quy ước [S1] chỉ áp dụng cho ví dụ văn bản, ảnh và JSON giữ marker gốc.
