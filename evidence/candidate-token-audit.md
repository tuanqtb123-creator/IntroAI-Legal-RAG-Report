# R06 — Đối chiếu audit token với candidate dựng lại

Nguồn tại snapshot `92c170ac859d060109e2f183c7263b7edd9daac3`:

- [audit_chunks_b2.txt](https://github.com/Terivn/Ai_Project/blob/92c170ac859d060109e2f183c7263b7edd9daac3/data/eval/final/run_log/chi_muc/audit_chunks_b2.txt), audit timestamp `2026-12-06T13:15:55+00:00`, project revision `29224ae8536c7a6df95521e3dc67e47279da2fa0`.
- [final_report.json](https://github.com/Terivn/Ai_Project/blob/92c170ac859d060109e2f183c7263b7edd9daac3/data/eval/final_report.json), `comparisons.candidate.candidate` và `comparisons.candidate.verification`.
- `candidate-rebuilt.json` của báo cáo: cùng corpus SHA-256 và manifest identity.

Đối chiếu: `input_sha256` trong log và `corpus_sha256` trong summary candidate đều là `97b96ddc2032184a8c7fb15f28d0b3482a7512337e38529407724c6e656c02c8`. B2 gốc có SHA-256 `fd9fcdcf81d4de7b2ea9898568863287baff7d17bdc3b895b3d09d6afb44f059`, **không đồng nhất**. Candidate manifest identity `e92db880601a73ec1903b385c0725676b98f54a8c82896e03b638a4c585f1a4b` được các result candidate sử dụng. Không thay đổi dữ liệu gốc.

| Trường log | Giá trị |
|---|---:|
| total_chunks | 6981 |
| runtime_sequence_limit | 128 |
| chunk_token_budget | 120 |
| max_tokens | 120 |
| mean_tokens | 93.98 |
| chunks_over_128_tokens | 0 |
| chunks_over_runtime_limit | 0 |
| total_tokens_before_truncation | 656095 |
| total_tokens_truncated_at_runtime_limit | 0 |
| truncated_token_rate_percent | 0.00 |

Tokenizer revision `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`; tokenizer JSON SHA-256 `2c3387be76557bd40970cec13153b3bbf80407865484b209e655e5e4729076b8`; sentence config SHA-256 `70f4448f31320443fe3557cacea5abf2dcc4915dda8c80646bec9f3bb0aa5a1f`. Log đếm gồm special token, không truncation/padding, không prefix. Summary config candidate ghi cùng revision, budget 120, runtime 128, doc2query false. Mã thoát ghi trong log là 0.

Kết luận giới hạn: log là artifact lịch sử đã đối chiếu hash; reviewer không chạy lại tokenizer hay độc lập kiểm toán file chunks đầy đủ. Không khẳng định mọi ngữ cảnh runtime giữ đủ bằng chứng. Kết quả đính chính nhận định R02–R05 chưa có audit tương ứng với candidate dựng lại, nhưng **không đảo ngược** kết quả đầu cuối: joint strict giảm ở cả ba bộ. Không gán thống kê audit này cho B2 gốc.
