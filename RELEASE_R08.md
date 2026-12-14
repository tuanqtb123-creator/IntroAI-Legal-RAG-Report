# R08 — bàn giao biên dịch chính thức

Trạng thái: SOURCE_LOCKED / OFFICIAL_BUILD_PENDING. Nguồn 29 tệp biên dịch đã đối chiếu với R08, preview 53 trang dùng font thay thế trong môi trường ChatGPT. Không dùng PDF/ZIP lịch sử ở gốc để nộp. Không mở vòng sửa nội dung nữa.

## Nhiệm vụ duy nhất

1. Đồng bộ main bằng fast-forward; nếu working tree không sạch, bảo toàn thay đổi và báo xung đột, không reset/force.
2. Dùng XeLaTeX + BibTeX, đúng TeX Gyre Termes, TeX Gyre Heros, Latin Modern Mono theo preamble.tex. Không thay font, khổ A4, lề, cỡ chữ hoặc giãn dòng để ép số trang. Thiếu font/gói thì cài từ TeX chính thức hoặc báo blocker.
3. Chạy `python scripts/package_verify.py --out <thu-muc-QA-moi>` (xem --help, --texbin nếu cần). Build source và ZIP giải nén độc lập; nếu validator báo lỗi, xác định nguyên nhân thực tế, không bỏ gate hay ghi PASS giả. Có thể chạy audit số liệu từ evidence đã ghim nếu đã khôi phục evidence/original đúng hash; nếu thiếu nguồn, báo chưa chạy, không dựng lại dữ liệu/benchmark. Không chạy prepare_evidence.py, make_tables.py, draw_results.py trên source đã khóa.
4. Render và xem toàn bộ trang PDF. Kiểm tra chữ, toán, ảnh/bảng, caption, mục lục, bookmark, liên kết, bốn chương, 7 hình, 9 tài liệu tham khảo, không phụ lục, không KL.1. Không thiếu glyph/overfull/undefined citation hoặc ref/duplicate destination. Số trang font thật có thể khác 53. Chỉ sửa dàn trang tối thiểu nếu có lỗi thực sự và nêu diff; không chỉnh học thuật, RQ, số liệu, evidence lịch sử, slide hoặc repo hệ thống.
5. Sau khi đạt, xuất report.pdf và report-overleaf.zip ở gốc, cập nhật README/FINAL_QA và hồ sơ build theo kết quả thật. Ghi engine, font nhúng, số trang, SHA-256 của PDF/ZIP, kết quả build độc lập, cảnh báo và QA trực quan. Không tuyên bố đã test Overleaf nếu chưa. Dừng, báo SUCCESS/PARTIAL/BLOCKED và commit bàn giao; không tự push tiếp nếu chưa được yêu cầu.

Nguồn chuẩn local R08: 0a0f467ca5168956b0e4b00993c3c812cd88e6ec. ZIP chuẩn SHA-256: 78c035b348c0a3beaf7301e0fed317af0cdf0e38ee752baf2e3d294b4ea59fd0. Mã hệ thống và bằng chứng thực nghiệm giữ nguyên.
