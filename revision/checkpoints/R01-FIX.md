# R01-FIX — tên joint và QA provenance

- Trạng thái: `PUSHED_PENDING_REVIEW`; reviewer R01 đã yêu cầu sửa bổ sung, chưa nghiệm thu R01-FIX.
- Parent SHA: `b63d7c55846425139c4bf65cbf00de514c9e9e4b`.
- Commit message: `docs(report): R01 fix metric naming and QA provenance`.
- Commit SHA mới: trả trong chat sau push; không tự ghi SHA của chính commit.
- Nội dung: phân biệt trường `joint_strict` và `joint_proxy` trong Chương 4; sửa mô tả provenance ở README; khôi phục nguyên văn QA trước R01 và thêm phần QA hiện hành; kiểm tra presence của ba token provenance và số trang in liên tục trong `package_verify.py`.
- Không đổi số liệu, bảng, evaluator, evidence gốc, biểu đồ hay slide. Không chạy R02.
- Audit số liệu và generator: exit 0; generator không tạo diff nội dung. Build XeLaTeX/BibTeX từ nguồn và ZIP: exit 0, text hai PDF giống nhau. 37 trang PDF, 33 trang nội dung chính, 4 chương; số trang in liên tục.
- Log nguồn và ZIP: mỗi log 2 underfull; 0 overfull, missing glyph, undefined citation/reference, LaTeX/BibTeX error. Render đủ 37 trang ở 150 dpi; xem contact sheet và xem riêng trang PDF 26, 27, 35.
- PDF SHA256: `9265a0e61061e09af74f4cc79c329cd2d910abba0ff7818ea647742594819133`.
- ZIP SHA256: `94a27d5194b4f7771511e4644ec05506902662b2fa9b255da8a0cbdf4d2cc14d`.
- Chưa kiểm tra trực tiếp trên Overleaf; chưa chạy latexmk do thiếu Perl. XeLaTeX/BibTeX trực tiếp đạt.
- QA máy đọc: `revision/qa/R01-FIX-summary.json` và `evidence/build/validation.json`.
