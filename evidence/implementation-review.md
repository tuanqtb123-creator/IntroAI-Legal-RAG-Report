# R04 — truy nguyên nội dung triển khai

System snapshot: `Terivn/Ai_Project@92c170ac859d060109e2f183c7263b7edd9daac3`. R04 là sửa báo cáo, không sửa hệ thống, không chạy mô hình hay tuyên bố đã sửa lỗi thuật toán.

| Nội dung Chương 3 | Mã/nguồn đối chiếu |
|---|---|
| Module | `legal_rag/ingest`, `legal_rag/text`, `legal_rag/index`, `legal_rag/generate`, `legal_rag/api`, `legal_rag/eval` |
| Vector và loader | `legal_rag/index/embedder.py:145–152`, `store.py` (`DenseIndex.save/load/search`), `retriever.py:92–142,470–477,523`, `data/index/embeddings_meta.json` |
| Tokenizer | `legal_rag/text/tokenizer.py` (`tokenize`, `fold_diacritics`); `legal_rag/index/query.py` (`detect_question_type`) |
| Heuristic | `legal_rag/index/rerank.py` (`_minmax`, `_qualifier_bonus`, `_type_bonus`, `heuristic_rerank`, `article_title_signals`); `coverage` là giao tập từ, không phải IDF; qualifier bị chặn trong [-1,1], article match thêm 0.10 nếu tham chiếu khớp |
| Mức Điều / parent | `legal_rag/index/retriever.py:580–649` |
| Token audit | `scripts/audit_chunks.py:42–46,215–245,303`; `legal_rag/config.py:56–59`; số baseline 2927/3281, max 560 là kiểm hồi cứu đã ghi trong báo cáo, không phải phép audit mới của R04 |
| q05 | `data/eval/results.json`, `per_question[id=q05]`; bản ghi đầy đủ đã lưu trong `evidence/cases.json` cùng nhãn. `evidence/provenance.json` định danh file nguồn; `runner.py:125–154,197–201` ghi cách lấy top-k. Không tạo lại đầu ra. |
| Lookup và LLM | `legal_rag/generate/answerer.py:151–205,332–352` |
| Ảnh q05 | `evidence/ui-q05/capture.json`, `response.json`, `figures/ui-q05.png`; giữ nguyên ảnh BM25–extractive offline k=6, dense tắt, cache tắt; không dùng như trace của Hybrid. |
| API | `legal_rag/api/app.py:49–62,385–398,418–542,544–661`; `legal_rag/types.py` (`Answer.to_dict`); `config.py:101–102` |
| Test | Các file trong `tests/`, gồm `test_tokenizer.py`, `test_query.py`, `test_parent_expansion.py`, `test_claim_guard.py`, `test_verify_index.py`, `test_end_to_end.py`, `test_api_cache.py`, `test_ui_race.py`; tồn tại test không đồng nghĩa có log pass đầy đủ. |

Nguồn code có thể đọc tại https://github.com/Terivn/Ai_Project/tree/92c170ac859d060109e2f183c7263b7edd9daac3 .

Nguồn q05: https://github.com/Terivn/Ai_Project/blob/92c170ac859d060109e2f183c7263b7edd9daac3/data/eval/results.json ; SHA256 bản nguồn đã ghi trong `evidence/provenance.json`: `e334a0aee7c93596f7e06b0f9b3d082c153f7c6b98a81756bbb6173be98b55a9` (định danh lịch sử, không phải digest mới tính ở R04). Reviewer đối chiếu bản ghi q05 trong nguồn ghim và `evidence/cases.json`: rank 1 Điều 139, 10 căn cứ phân biệt, mode extractive, citation Điều 139, các metric nêu trong bảng bằng 1, confidence 0.821, retrieval/generation/total 160.85/3.41/164.26 ms; không có trace chi tiết pool câu hay từng chunk thực sự chọn ở mọi tầng.

Backlog R06 giữ từ R02: caption p50 dùng 30/18/14 câu; phân biệt nhãn Demo refuse/clarify; bỏ nhận định chưa đo về cải thiện diễn đạt ở Chương 4. Cần kiểm tra trực quan độc lập PDF chính thức toàn báo cáo và Overleaf; chưa thực hiện.
