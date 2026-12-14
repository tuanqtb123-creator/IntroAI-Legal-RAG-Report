# R06 — Đối chiếu 127 mục phản biện ban đầu

Cơ sở: bảng `04_TRACE_127_MUC.md` trong bộ điều phối reviewer; source R01–R05 và patch R06. Đây là kết luận **phạm vi tài liệu**, không phải nghiệm thu hệ thống AI. `DOC_ADDRESSED` nghĩa nội dung/lỗi trình bày đã xử lý hoặc giới hạn đã nêu đúng, không nghĩa tất cả hướng mở rộng trong phản biện đã triển khai. `PARTIAL / DEFERRED` còn hạng mục thiếu chứng cứ; `DEFERRED` chưa thực hiện; `VISUAL_PENDING` cần bản PDF font chính thức. Tất cả mục cần visual độc lập sẽ được xác minh ở gate cuối. Không tuyên bố đã chấm tay, chạy benchmark mới hoặc sửa hệ thống.

Tổng 127 mục: DOC_ADDRESSED 85, PARTIAL / DEFERRED 36, DEFERRED 3, VISUAL_PENDING 3.

| ID | Trạng thái | Cơ sở / phần còn lại |
|---|---|---|
| F01 | DOC_ADDRESSED | Mở đầu/tóm tắt: corpus hữu hạn, không tư vấn; giữ tên đề tài đã giao. |
| F02 | DOC_ADDRESSED | Tóm tắt có số liệu, hạn chế, từ khóa. |
| F03 | PARTIAL / DEFERRED | Giữ phân công đã được cung cấp; chưa có căn cứ phân rã đóng góp theo commit từng người. |
| F04 | DOC_ADDRESSED | Phụ lục có snapshot, run/rescore, liên kết ghim. |
| F05 | PARTIAL / DEFERRED | Mục lục, phụ lục và thuật ngữ; không thêm danh mục hình/bảng theo bố cục đã chốt. |
| F06 | DOC_ADDRESSED | Mở đầu minh họa nhầm hành vi pháp lý; q05/q25 trong thân bài. |
| F07 | PARTIAL / DEFERRED | RQ và ma trận yêu cầu/trạng thái; chưa đặt ngưỡng nghiệm thu độc lập. |
| F08 | DOC_ADDRESSED | Đóng góp tích hợp, phân biệt thuật toán kế thừa và cấu hình đã đo. |
| F09 | DOC_ADDRESSED | Tóm tắt và mở đầu 99/54/34/11, kết quả và giới hạn. |
| F10 | DOC_ADDRESSED | Mở đầu và Ch4 đồng bộ RQ1–RQ3. |
| T01 | DOC_ADDRESSED | Ch1 đơn vị chunk và danh sách xếp hạng. |
| T02 | PARTIAL / DEFERRED | Ch3 tokenizer giữ phủ định và giới hạn type; chưa đo cặp đối chứng. |
| T03 | DOC_ADDRESSED | Ch1 IDF cộng một, query-TF log và tham số thủ công. |
| T04 | DOC_ADDRESSED | Ch1 chuẩn hóa chiều dài chunk và ảnh hưởng nhiều kênh. |
| T05 | DOC_ADDRESSED | Ch1 phân biệt chuỗi/vector, cosine với vector khác không. |
| T06 | DOC_ADDRESSED | Ch1 model card, mean pooling, 384 chiều, 128 token; không suy revision lịch sử. |
| T07 | DOC_ADDRESSED | Ch1/3 bộ nhớ float32, chi phí dot product tách encode/top-k. |
| T08 | PARTIAL / DEFERRED | Ch1 hashing và signature; chưa đo collision hoặc chất lượng hashing. |
| T09 | DOC_ADDRESSED | Ch1 phân biệt RAG-Sequence xác suất với pipeline heuristic. |
| T10 | PARTIAL / DEFERRED | Ch1/4 cấu hình Qwen/Ollama; chưa đủ digest/quantization/options lịch sử. |
| T11 | DOC_ADDRESSED | Ch1 RRF shortlist, Ch3 re-score độc lập. |
| T12 | DOC_ADDRESSED | Ch1 chỉ nêu reranker neural như hướng chưa đánh giá. |
| T13 | PARTIAL / DEFERRED | Ch1 đối chiếu phạm vi và liên quan; không bổ sung khảo sát rộng grounded QA. |
| T14 | PARTIAL / DEFERRED | Phân biệt benchmark ngoài; kiểm tra quyền và sử dụng dữ liệu ngoài còn hạn chế. |
| T15 | DOC_ADDRESSED | RQ ở mở đầu, kết quả và kết luận; chưa nhận test độc lập. |
| D01 | DOC_ADDRESSED | Ch2 ma trận yêu cầu, bằng chứng, trạng thái. |
| D02 | DOC_ADDRESSED | Ch2 mô hình kết quả lý tưởng và phân biệt intent đề xuất. |
| D03 | DOC_ADDRESSED | Ch2/3 điểm 0,92 heuristic, không phải xác suất. |
| D04 | DOC_ADDRESSED | Sơ đồ hiện trạng lookup bypass và fail-open, sơ đồ chính sách đề xuất riêng. |
| D05 | PARTIAL / DEFERRED | Giới hạn citation, cổng evidence/claim đề xuất; chưa có invariant được kiểm chứng. |
| D06 | PARTIAL / DEFERRED | Phụ lục URL/số hiệu/ngày hiệu lực metadata; thiếu ngày tải/hash từng bản, chưa audit toàn văn. |
| D07 | PARTIAL / DEFERRED | Nguồn bản nạp Chính phủ/LuatVietnam được tách; chưa xác minh quyền nội dung biên tập. |
| D08 | DOC_ADDRESSED | o08, phiên bản là ràng buộc cứng đề xuất; SYS02 OPEN. |
| D09 | DEFERRED | Chưa có audit parser độc lập, before/after và thống kê lỗi cấu trúc. |
| D10 | PARTIAL / DEFERRED | Ch2 ghi không OCR tổng quát; chưa đo phát hiện scan. |
| D11 | PARTIAL / DEFERRED | Ch2/3 phân biệt text/raw_text và header; chưa in toàn chuỗi từng chunk. |
| D12 | DOC_ADDRESSED | Ch2 697 parent/1.216 Điều, thiếu parent giữ child. |
| D13 | DOC_ADDRESSED | Ch3 tỷ lệ 89,21%; Ch4/R06 log audit candidate, giảm joint; không suy nhân quả. |
| D14 | PARTIAL / DEFERRED | Ch2 ID thật, overlap và parent; chưa in số token từng child. |
| D15 | DOC_ADDRESSED | Ch2/3 phân tích overlap, thưởng top3 và nguy cơ thiên lệch. |
| D16 | DOC_ADDRESSED | Ch2 alias/version và ca o08; chưa sửa SYS02. |
| D17 | PARTIAL / DEFERRED | Ch2 cấu hình 60/100/60, 2/4, k6/k10; chưa sweep. |
| D18 | DOC_ADDRESSED | Ch2/3 cờ e thấp không chặn cứng; SYS03 OPEN. |
| D19 | PARTIAL / DEFERRED | Ngưỡng heuristic và đề xuất risk–coverage; chưa hiệu chuẩn. |
| D20 | PARTIAL / DEFERRED | Ch2 prompt injection chưa chứng minh an toàn; chưa thử threat model. |
| D21 | DOC_ADDRESSED | Ch2/4 clarify chưa đạt; chính sách đề xuất, chưa triển khai. |
| C01 | DOC_ADDRESSED | Ch3 bảng module và vai trò. |
| C02 | DEFERRED | Không xác nhận môi trường cài đặt hoàn toàn từ lockfile lịch sử. |
| C03 | DOC_ADDRESSED | Ch3/phụ lục phân biệt dựng mới và đọc artifact đã khóa. |
| C04 | DOC_ADDRESSED | Ch3 ordered IDs/text_hash rỗng; yêu cầu integrity SYS05 OPEN. |
| C05 | PARTIAL / DEFERRED | Ch2 metadata ID, parent và raw_text; chưa versioned schema/source hash. |
| C06 | DOC_ADDRESSED | Ch3 2.927/3.281=89,21%, special token, audit hồi cứu. |
| C07 | DOC_ADDRESSED | Ch4 candidate 3 bộ, log token R06, tách B2 gốc. |
| C08 | DOC_ADDRESSED | Ch3 đủ w/f hai âm tiết và bigram. |
| C09 | DOC_ADDRESSED | Ch3 type detector có dấu; SYS04 OPEN. |
| C10 | DOC_ADDRESSED | Ch3 đủ hệ số, bonus, tổng 1,10, minmax. |
| C11 | DOC_ADDRESSED | Ch3 công thức aggregate và top3 overlap. |
| C12 | DOC_ADDRESSED | Ch3 giả mã 7 bước có nhánh direct/empty/fallback. |
| C13 | DOC_ADDRESSED | Ch3 q05 trace/đầu ra lược trích và hạn chế nhãn; raw ở evidence. |
| C14 | PARTIAL / DEFERRED | Ch3 đặc trưng IDF pool, giới hạn 4/12; chưa tái hiện đầy đủ scorer. |
| C15 | DOC_ADDRESSED | Ch3/4 direct lookup 0,92, 6 bẫy; SYS01 OPEN. |
| C16 | DOC_ADDRESSED | Ch3 claim heuristic, không entailment, fallback; chưa đo guard mới. |
| C17 | PARTIAL / DEFERRED | Ch3 ảnh thật BM25 offline ghi rõ; chưa có ảnh Hybrid–LLM. |
| C18 | DOC_ADDRESSED | Ch3 bảng endpoint/trường/503 và validation; không nhận đã test biên. |
| C19 | PARTIAL / DEFERRED | Ch3 LRU/cache key, IP, scope và latency; chưa đo HTTP/cache mới. |
| C20 | PARTIAL / DEFERRED | Ch3 không khẳng định test pass thiếu log; chưa chạy toàn bộ test. |
| C21 | PARTIAL / DEFERRED | Ch3/4 nêu ca hồi quy và đề xuất, chưa thêm/chạy test. |
| C22 | DOC_ADDRESSED | Ch3 cảnh báo pickle chỉ từ nguồn tin cậy. |
| E01 | DOC_ADDRESSED | Dev và các tập khó nội bộ; không gọi test độc lập. |
| E02 | PARTIAL / DEFERRED | Mẫu số theo nhóm; chưa có ma trận độ phủ luật/độ độc lập tình huống. |
| E03 | DOC_ADDRESSED | Ch4 chỉ ra nhãn cụm thiếu điều kiện/liệt kê; SYS06 OPEN. |
| E04 | DOC_ADDRESSED | Ch4 q21/q22, phân biệt căn cứ đồng thời/thay thế. |
| E05 | DOC_ADDRESSED | Hit@10 thay tên recall legacy, Full Recall tách riêng. |
| E06 | DOC_ADDRESSED | Ch4 dedup sau top-k và mẫu số 25/18/11. |
| E07 | DOC_ADDRESSED | Ch4 giải thích MRR/nDCG; không chọn nDCG làm bảng chính. |
| E08 | DOC_ADDRESSED | Ch4 substring, phủ định/số; SYS07 OPEN. |
| E09 | DOC_ADDRESSED | Ch4 joint strict là proxy, không phải legal accuracy. |
| E10 | DOC_ADDRESSED | Ch4 single-gold recall 0/1, ngưỡng 0,5. |
| E11 | DOC_ADDRESSED | r08 behavior đúng theo rule nhưng F1/joint=0. |
| E12 | DOC_ADDRESSED | Ch4 clarify/refuse gộp; error riêng đề xuất. |
| E13 | PARTIAL / DEFERRED | Ch4 phạm vi OOD là nhãn nội bộ; chưa thẩm tra toàn corpus. |
| E14 | DOC_ADDRESSED | Ch3/4 heuristic re-score trên pool khác nhau. |
| E15 | DOC_ADDRESSED | Ch4 12 hàng 3 tập, BM25 Demo F1 0,848. |
| E16 | DOC_ADDRESSED | Ch4 BM25 có lợi thế latency, joint ngang ở robustness/Demo. |
| E17 | PARTIAL / DEFERRED | Ablation mức Điều đã có; chưa cô lập parent/RRF/guard/expansion. |
| E18 | DOC_ADDRESSED | Ch4 bảng candidate riêng, R06 log audit đúng hash. |
| E19 | DOC_ADDRESSED | Ch4 4 CI bootstrap, caveat không kiểm định paired. |
| E20 | DOC_ADDRESSED | F1 0,731 từ số từng câu, round một lần. |
| E21 | DOC_ADDRESSED | Ch4 khác rubric claim_support và fallback. |
| E22 | DOC_ADDRESSED | Ch4 citation cấp Điều không đủ chứng minh từng mệnh đề. |
| E23 | DOC_ADDRESSED | Ch4 93 câu gọi, 81 mode LLM, 12 fallback, 6 skip. |
| E24 | PARTIAL / DEFERRED | Ch4 claim mean 30 báo cáo kể cả bị loại, chưa có phân phối accepted. |
| E25 | DOC_ADDRESSED | Ch4 một lượt/warmup, p95 không SLA, mẫu số latency. |
| E26 | PARTIAL / DEFERRED | Nêu tag/backend/môi trường; digest/options lịch sử còn thiếu. |
| E27 | PARTIAL / DEFERRED | Giới hạn context ký tự/token tách; chưa đo mất evidence context. |
| E28 | DOC_ADDRESSED | Ch4 cùng retrieved list không phải citation hay context cuối. |
| E29 | DOC_ADDRESSED | Ch4 Demo answer/refuse/clarify, caption R06 phân biệt. |
| E30 | DOC_ADDRESSED | Ch4 split 21+6 theo mode, 6 lookup sai. |
| E31 | DOC_ADDRESSED | Ch4 1/10 và 2/10 không khẳng định, không phải clarify hữu ích. |
| E32 | PARTIAL / DEFERRED | Ch4 7 nhóm/9 ca thêm, chưa review độc lập toàn bộ output. |
| E33 | PARTIAL / DEFERRED | Ch4 giả thuyết q25/r05, chưa lưu full trace pool/score. |
| E34 | DOC_ADDRESSED | Ch4 validity và kết luận RQ, giới hạn được nêu. |
| E35 | DOC_ADDRESSED | Phụ lục commit/manifest/results ghim, mapping. |
| E36 | PARTIAL / DEFERRED | Ch4 latency/usage, không đưa ước lượng chi phí chưa xác minh. |
| K01 | DOC_ADDRESSED | Kết luận RQ, nêu hạn chế robustness/OOD. |
| K02 | DOC_ADDRESSED | Ch4/kết luận không nhận ưu thế diễn đạt chưa đo. |
| K03 | DOC_ADDRESSED | Kết luận ưu tiên version/intent/evidence fail-closed. |
| K04 | DOC_ADDRESSED | Kết luận đối chiếu ma trận Ch2, không lặp bảng. |
| K05 | PARTIAL / DEFERRED | Hai model card và 7 link nguồn nạp; chưa xác minh văn bản hiện hành. |
| K06 | DOC_ADDRESSED | Bib ghi DOI preprint và venue riêng. |
| K07 | DOC_ADDRESSED | Bib tác giả theo PDF, DOI arXiv. |
| K08 | VISUAL_PENDING | xurl/href, validator kiểm đích; kiểm bản PDF chính thức cuối. |
| H01 | VISUAL_PENDING | Preview đã bỏ trang kết luận gần trống; kiểm trang chính thức cuối. |
| H02 | PARTIAL / DEFERRED | Ảnh crop thật BM25; chưa có ảnh mode chính, cần kiểm khả năng đọc bản chính thức. |
| H03 | DOC_ADDRESSED | Sơ đồ hiện trạng, offline và đề xuất tách; visual cuối vẫn cần. |
| H04 | PARTIAL / DEFERRED | Sơ đồ overlap/ID/caption, chưa ghi token từng child. |
| H05 | DOC_ADDRESSED | Biểu đồ 3 tập, bảng đủ 4 cấu hình. |
| H06 | DOC_ADDRESSED | Dot plot log p50/p95, đơn vị giây. |
| H07 | DOC_ADDRESSED | Dấu phẩy hiển thị bảng/hình, raw giữ nguyên. |
| H08 | DOC_ADDRESSED | Biểu đồ hành vi n/N, không khẳng định. |
| H09 | VISUAL_PENDING | Marker và top-k có giải thích; rà line break bản chính thức. |
| H10 | DOC_ADDRESSED | Phụ lục quy ước viết tắt và thuật ngữ. |
| H11 | PARTIAL / DEFERRED | Kết luận rút gọn, còn caveat lặp để tránh nhầm kết quả. |
| H12 | DOC_ADDRESSED | Kết luận và trace giữ ID gốc. |
| H13 | DOC_ADDRESSED | Phụ lục ký hiệu, công thức Ch1/3/4. |
| H14 | DOC_ADDRESSED | Phụ lục hồ sơ tái lập, nguồn và lệnh kiểm tra. |
| H15 | DEFERRED | Chưa có rubric/template môn học chính thức; giữ bìa/lề đã chốt. |

## Yêu cầu hệ thống chưa nghiệm thu

| ID | Trạng thái | Hướng cần thực hiện và nghiệm thu |
|---|---|---|
| SYS01 | OPEN | Tách verbatim/QA; o22–o27, câu hỏi thuộc tính có thật và lookup nguyên văn. |
| SYS02 | OPEN | Version gate; o08, số hiệu/năm luật, năm sự kiện, multi-law. |
| SYS03 | OPEN | Fail-closed mọi mode/fallback; e=False, error riêng, false-refusal. |
| SYS04 | OPEN | Intent có dấu/không dấu, bảo toàn phủ định và đơn vị. |
| SYS05 | OPEN | Ordered IDs, text hash, model revision/dim/dtype; chỉ mục tin cậy. |
| SYS06 | OPEN | Gold versioned, căn cứ đồng thời/thay thế, đủ claim và ngoại lệ. |
| SYS07 | OPEN | Rubric chung, ranh giới số, phủ định/chủ thể, clarify/error tách; chấm độc lập. |
| SYS08 | OPEN | Test đóng băng độc lập, ablation, oracle, threshold; config/digest/hash và paired CI. |

Bản chính thức R06 chỉ được chốt sau build source/ZIP bằng font gốc, kiểm tra checksum, visual toàn bộ trang bởi reviewer. Overleaf online chưa kiểm tra; slide chưa đồng bộ, không chạy R07 khi chưa được duyệt.
