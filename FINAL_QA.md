# Kiểm tra hiện hành — R09

- Source HEAD `4a86cc256ba3e20a45a39053caddf190a19053d3` trên `main`; so với R08 chỉ README, `chapters/chapter2.tex` và đoạn mở đầu `chapters/chapter4.tex` thay đổi trước build. Không sửa thêm source học thuật.
- `python scripts/package_verify.py --out build-r09-final` exit 0. Nguồn và ZIP giải nén độc lập đều biên dịch XeLaTeX/BibTeX với mã thoát `[0, 0, 0, 0]`; text PDF nguồn/ZIP giống nhau.
- PDF 53 trang (48 trang nội dung chính), 4 chương, không phụ lục, 7 hình, 21 bảng. Số trang in 1–52 liên tục từ trang vật lý 2–53. TeX Gyre Termes, TeX Gyre Heros và Latin Modern Mono nhúng.
- Render toàn bộ 53 trang ở 150 dpi, xem contact sheet và kiểm tra riêng trang vật lý 14–17, 35–37. Bảng 2.1 ở trang vật lý 15 có đúng ba cột, tám hàng nội dung, caption mới; không cắt chữ hoặc tràn lề. Mục 2.1–2.2, Hình 2.1–2.2 và tham chiếu Bảng 2.1 tại Mục 4.1 hiển thị đúng.
- Đối chiếu text và ảnh render với PDF R08: chỉ các trang vật lý 4, 14–21, 35–37 thay đổi; trang 4 là mục lục, trang 37 chịu dàn trang kế tiếp của Mục 4.1. Các trang còn lại trùng ảnh render. Diff nguồn R08→R09 chỉ ở phạm vi đã giao.
- PDF có 34 bookmark, 87 liên kết nội bộ hợp lệ và 24 liên kết HTTPS; không có overfull/underfull box, missing glyph hoặc undefined citation/reference. Cảnh báo Python `fitz` deprecated, không ảnh hưởng build.
- PDF SHA256 `6383dc27182835e7b083380c91f0a8efd46d1cee581e246ee8d75e4264783342`; ZIP SHA256 `4c56b68f6d015c0e99ddc6f5397c431bf8c3c2318ec83590398e359054e10439`.
- Không chạy benchmark, generator dữ liệu hay kiểm tra Overleaf trực tuyến. Commit và xác minh remote được báo bằng SHA sau phát hành.

## Hồ sơ QA R08 và trước đó (lịch sử, giữ nguyên)

# Kiểm tra hiện hành — R08

- Base bàn giao `71fda1e0e5cc1f78f2591a238aa4ef8945c65299` trên `main`; source học thuật R08 giữ nguyên. Trạng thái: `BUILT_LOCAL_NOT_PUSHED`.
- `python scripts/package_verify.py --out build-r08-final` exit 0. Nguồn và ZIP giải nén độc lập đều qua XeLaTeX/BibTeX với mã thoát `[0, 0, 0, 0]`; text PDF nguồn/ZIP giống nhau.
- PDF 53 trang (48 trang nội dung chính), 4 chương, không phụ lục, 7 hình, 21 bảng, 9 tài liệu tham khảo. Số trang in 1–52 liên tục từ trang vật lý 2–53.
- `pdfinfo`, `pdffonts`, `pdftoppm -r 150 -png report.pdf build-r08-final/page` exit 0. TeX Gyre Termes, TeX Gyre Heros và Latin Modern Mono nhúng; các font toán và font sẵn trong hình vector cũng nhúng. Đã xem contact sheet toàn bộ 53 trang và các trang vật lý 8, 16, 27, 32, 38, 41, 44, 47, 53 ở kích thước đầy đủ: công thức, sơ đồ, bảng, ảnh giao diện, kết luận và tài liệu tham khảo không bị cắt.
- PDF có 34 bookmark, 85 liên kết nội bộ có đích hợp lệ và 24 liên kết HTTPS. Không có overfull/underfull box, missing glyph hoặc undefined citation/reference. Cảnh báo duy nhất từ Python: API `fitz` đã deprecated; không ảnh hưởng build.
- PDF SHA256 `0f358aee290595c8dc67418263693db78e6dbf8dc942f69814727e65a3e5f044`; ZIP SHA256 `c37150f19dc3c07972cde05226d50b1421fe7b41a78474dce431598ec9db975b`.
- Chưa kiểm tra Overleaf trực tuyến. Không chạy benchmark, generator hoặc audit số liệu trong lượt build R08; không sửa LaTeX, slide hay hệ thống Legal-RAG.

## Hồ sơ QA R06 và trước đó (lịch sử, giữ nguyên)

# Kiểm tra hiện hành — R06

- Parent local và main repo đích: `73e4988c08e0ae4ee212e21648603b5e8db7db63`. Patch gốc R06 SHA256 `166068bab2efad8338a3d47726baac56a3749b478d2773d260493f23fae6555b`; `git apply --check`, áp dụng và reverse check đã đạt trước lượt sửa bổ sung. Patch sửa lệnh của reviewer SHA256 `5188a8a921e8f695d9ad04dcef02dc2561726fcd294ed3175fba85d57e49f0d3`; `git apply --check`, áp dụng và reverse check đều exit 0. Không chạy lại `prepare_evidence.py`, không sửa repository hệ thống hoặc slides.
- `python scripts/audit_final_numbers.py` exit 0 trước và sau generator; `python scripts/make_tables.py` và `python scripts/draw_results.py` exit 0. Ba PDF biểu đồ sinh lại có text và pixel render giống bản base; diff nhị phân do metadata thời điểm tạo.
- `python scripts/package_verify.py --out <BUILD_DIR>` exit 0; XeLaTeX/BibTeX nguồn và ZIP đều exit 0. PDF 50 trang, 42 trang nội dung chính, 3 trang phụ lục, 4 chương, 8 hình và 21 bảng. Text PDF nguồn/ZIP giống nhau. Hai underfull boxes; không có overfull, missing glyph, undefined citation/reference hoặc lỗi biên dịch. Font TeX Gyre Termes/Heros và Latin Modern Mono được nhúng.
- `appendix_command_spacing_verified=true`: trên trang vật lý 49 (trang in 48), cả bốn lệnh `python scripts/audit_final_numbers.py`, `python scripts/make_tables.py`, `python scripts/draw_results.py`, `python scripts/package_verify.py --out build-review` xuất hiện đúng một lần theo `pdftotext`. Render 50 trang ở 150 dpi; xem contact sheet và xem kỹ các trang bảng, công thức, sơ đồ, ảnh giao diện, kết luận, phụ lục. Đối chiếu ảnh render trước/sau sửa bổ sung: chỉ trang vật lý 49 thay đổi, lệnh hiển thị đúng và không bị cắt.
- PDF có 36 bookmark, 77 liên kết nội bộ có đích trang hợp lệ và 31 liên kết HTTPS. Số trang in liên tục 1–49 từ trang vật lý 2–50.
- PDF SHA256 `f8ca37c9af9d560f3578405142e9334e3ecf8414c8cdc64f2f2f9a326b460d94`; ZIP SHA256 `3271b7fb0757c2d6c189e636574fc47fc352dc6961d5559c006af6a7dc8595f5`.
- Chưa kiểm tra Overleaf trực tuyến. Trạng thái: PUSHED_PENDING_REVIEW, chờ reviewer nghiệm thu độc lập; chưa chốt bản nộp, không chạy R07.

## Hồ sơ QA R05 và trước đó (lịch sử, giữ nguyên)

# Kiểm tra hiện hành — R05

- Base local và main repo đích cùng là `8ca614180db2aaf3d379c8967cc828550c643364`; tracked working tree sạch trước sửa. `git apply --check`, áp dụng nguyên văn `LEGAL_RAG_REVISION/R05_SOURCE.patch` và `git apply --reverse --check` đều exit 0. Source LaTeX và tài liệu reviewer không được sửa ngoài patch.
- `python scripts/audit_final_numbers.py` exit 0: 25 baseline, 3 candidate, 8 bảng, CI, OOD split, ca lỗi và tỷ lệ độ trễ. Không sửa script hoặc dữ liệu số liệu.
- `python scripts/package_verify.py --out <BUILD_DIR>` exit 0; nguồn và ZIP đều biên dịch XeLaTeX/BibTeX exit 0 với TeX Gyre Termes/Heros và Latin Modern Mono đã nhúng. PDF 48 trang, 43 trang nội dung chính, 4 chương, 8 hình, 19 bảng. Text PDF nguồn/ZIP giống nhau. Có 2 underfull boxes; không có overfull, missing glyph, undefined citation/reference hoặc lỗi biên dịch.
- `pdfinfo`, `pdffonts` và `pdftoppm -r 150 -png report.pdf <BUILD_DIR>/page` đều exit 0. Đã xem contact sheet 48 trang và xem riêng trang PDF 3–11, 48: tóm tắt, mục lục, mở đầu, công thức Chương 1, bảng nghiên cứu liên quan và tài liệu tham khảo. Không thấy chữ, công thức hoặc bảng bị cắt.
- PDF có 35 bookmark đến đúng trang; 82 hyperlink gồm 71 liên kết nội bộ có đích trang hợp lệ và 11 liên kết HTTPS. Số trang in từ trang vật lý 2 đến 48 liên tục, tương ứng 1–47.
- PDF SHA256 `93830aba5508c9e41837d22eff41430323a0ebce688c9e40a748754c6c6f5fd9`; ZIP SHA256 `76e9ddf9eeed7d6be6492de207e6ce250e996a60be305ab612a6fd624324c0ae`.
- Chưa kiểm tra Overleaf trực tuyến. Trạng thái: PUSHED_PENDING_REVIEW, chờ reviewer nghiệm thu; không chạy R06.

## Hồ sơ QA R04 và trước đó (lịch sử, giữ nguyên)

# Kiểm tra hiện hành — R04

- Base local và main repo đích cùng là `e2e4e4935443256b3941b803ca6d6b1e53512e37`; tracked working tree sạch trước sửa. `git apply --check`, áp dụng nguyên văn `LEGAL_RAG_REVISION/R04_SOURCE.patch` và `git apply --reverse --check` đều exit 0. Sau cập nhật trạng thái tracker, reverse check riêng hai file reviewer `chapters/chapter3.tex` và `evidence/implementation-review.md` vẫn exit 0.
- `python scripts/audit_final_numbers.py` exit 0: 25 baseline, 3 candidate, 8 bảng, CI, OOD split, ca lỗi và tỷ lệ độ trễ. Không sửa script hoặc dữ liệu số liệu.
- `python scripts/package_verify.py --out <BUILD_DIR>` exit 0; nguồn và ZIP đều biên dịch XeLaTeX/BibTeX exit 0 với TeX Gyre Termes/Heros và Latin Modern Mono đã nhúng. PDF 47 trang, 43 trang nội dung chính, 4 chương, 8 hình, 19 bảng; số trang liên tục. Text PDF nguồn/ZIP giống nhau. Có 2 underfull boxes; không có overfull, missing glyph, undefined citation/reference hoặc lỗi biên dịch.
- `pdfinfo`, `pdffonts` và `pdftoppm -r 150 -png report.pdf <BUILD_DIR>/page` đều exit 0. Đã xem contact sheet 47 trang và xem riêng trang PDF 21, 22, 24, 25, 26, 28, 29 để kiểm tra công thức, các bảng mới và ảnh giao diện Chương 3. Không thấy nội dung bị cắt.
- PDF SHA256 `881def24aa89b1545ec082864ae64b9bfa37f3756df3edab16fb64adaf66dbf7`; ZIP SHA256 `366831470489153dd245fcfdcb14d28d095bd81ffde1ac0de638cdf38c126347`.
- Chưa kiểm tra Overleaf trực tuyến. Trạng thái: PUSHED_PENDING_REVIEW, chờ reviewer nghiệm thu; không chạy R05.

## Hồ sơ QA R03 và trước đó (lịch sử, giữ nguyên)

# Kiểm tra hiện hành — R03

- Áp dụng nguyên văn `LEGAL_RAG_REVISION/R03_SOURCE.patch` trên parent `46195909a60178456f44fecb09b923832153d676`; `git apply --check` trước và `git apply --reverse --check` sau áp dụng đều exit 0. Patch chỉ thay `chapters/chapter2.tex`, `figures/architecture.tex`, `figures/chunk-parent.tex` và thêm `figures/architecture-offline.tex`, `figures/proposed-policy.tex`.
- `python scripts/audit_final_numbers.py` exit 0; audit xác nhận 25 baseline, 3 candidate, 8 bảng, CI, OOD split, ca lỗi và tỷ lệ độ trễ. Không sửa số liệu hoặc script của reviewer.
- `python scripts/package_verify.py --out <BUILD_DIR>` exit 0; XeLaTeX/BibTeX nguồn và ZIP đều exit 0. PDF 44 trang, 40 trang nội dung chính, 4 chương, 8 hình, 16 bảng; số trang liên tục. Text PDF nguồn và ZIP giống nhau. Có 2 underfull boxes; không có overfull, missing glyph, undefined citation/reference hoặc lỗi biên dịch.
- `pdfinfo report.pdf` và `pdftoppm -r 150 -png report.pdf <BUILD_DIR>/page` đều exit 0. Đã xem contact sheet 44 trang, xem riêng trang PDF 12, 14, 17, 20 chứa bảng và sơ đồ mới. Không thấy nội dung bị cắt.
- PDF SHA256 `d571a5ffc08df37f16a8d5d84d44857568c64955d9db5ab250c2591eed24e5ba`; ZIP SHA256 `8dcff8175d3a2a0abd996cbea2509a5861585a450150a50ef9661d5a78da6686`.
- Chưa kiểm tra Overleaf trực tuyến. Trạng thái: PUSHED_PENDING_REVIEW; chỉ reviewer quyết định nghiệm thu. Không chạy R04.

## Hồ sơ QA R02 và trước đó (lịch sử, giữ nguyên)

# Kiểm tra hiện hành — R02

- R01 và R01-FIX đã được reviewer APPROVED để chuyển R02; reviewer xác minh source/evidence và checksum, còn visual QA độc lập bảo lưu tới R06. R02 bổ sung 12 hàng truy hồi và đầu cuối trên baseline, 3 hàng ứng viên dựng lại, 4 CI, tách tuyến OOD 21+6, Demo theo ba nhãn và các ca lỗi bổ sung. Không sửa dữ liệu raw hoặc repository hệ thống.
- `python scripts/make_tables.py`, `python scripts/audit_final_numbers.py`, `python scripts/draw_results.py` đều exit 0. Audit tính từ 25 báo cáo baseline và 3 báo cáo ứng viên, kiểm đủ 8 bảng, CI, OOD split và ca lỗi. BM25/Demo citation F1 là 0,848; candidate/robustness MRR là 0,856 và F1 là 0,481; LLM/robustness F1 là 0,731.
- `python scripts/package_verify.py --out <BUILD_DIR>` exit 0; XeLaTeX/BibTeX từ nguồn và ZIP đều exit 0. PDF 40 trang, 36 trang nội dung chính, 4 chương, 6 hình, 16 bảng; số trang in liên tục. Text PDF nguồn và ZIP giống nhau. Mỗi log có 2 underfull; không có overfull, missing glyph, undefined citation/reference, lỗi LaTeX hoặc cảnh báo BibTeX.
- `pdfinfo report.pdf` exit 0. `pdftoppm -r 150 -png report.pdf <BUILD_DIR>/page` exit 0; đã xem contact sheet 40 trang, xem riêng toàn bộ các trang PDF 28–37 có bảng/hình/văn bản R02 và 10 trang nghi lỗi 6, 8, 9, 11, 14, 15, 22, 26, 31, 38. Không thấy bảng/hình/công thức bị cắt; bảng ca lỗi đứng trước phần q25.
- PDF SHA256 `e2cf11a2737d32fbb66977eb1dc4f0355f4ac843328fce467831a373f79543ab`; ZIP SHA256 `00febcd0811a1fad384640d7196142691db2f50a1645166c923ac465ba1367c8`.
- Chưa kiểm tra trực tiếp trên Overleaf. Trạng thái: PUSHED_PENDING_REVIEW, chờ reviewer nghiệm thu độc lập; chưa chạy R03.

## Hồ sơ QA R01 và R01-FIX (lịch sử, giữ nguyên)

# Kiểm tra hiện hành — R01 và R01-FIX

- R01 chỉnh giao thức đánh giá, định nghĩa Hit@10/Full Recall, cách đọc joint strict và hành vi; R01-FIX làm rõ hai trường joint và đồng bộ hồ sơ QA.
- Lần chạy gốc 29224ae và lần chấm lại 71c4c06 được ghi trong Chương 4; hồ sơ evidence lưu provenance đầy đủ. Không chạy lại benchmark hoặc sửa repository hệ thống.
- PDF 37 trang, 33 trang nội dung chính, đúng 4 chương; số trang in liên tục từ trang vật lý 2.
- `python scripts/audit_final_numbers.py`: exit 0; `python scripts/make_tables.py`: exit 0, không tạo diff nội dung; `python scripts/package_verify.py --out <BUILD_DIR>`: exit 0. XeLaTeX/BibTeX nguồn và ZIP đều exit 0, text hai PDF giống nhau; hai log mỗi log có 2 cảnh báo underfull, không có overfull, missing glyph hoặc undefined citation/reference. Đã render toàn bộ 37 trang ở 150 dpi và xem contact sheet; xem riêng trang PDF 26, 27 (metric và định nghĩa joint) và 35 (Kết luận), không thấy chữ hoặc công thức bị cắt. PDF SHA256 `9265a0e61061e09af74f4cc79c329cd2d910abba0ff7818ea647742594819133`; ZIP SHA256 `94a27d5194b4f7771511e4644ec05506902662b2fa9b255da8a0cbdf4d2cc14d`.
- Chưa kiểm tra trực tiếp trên Overleaf. Trạng thái: PUSHED_PENDING_REVIEW, chờ nghiệm thu độc lập.

## Hồ sơ QA trước R01 (lịch sử, giữ nguyên; không mô tả bản hiện hành)

# Kiểm tra hiện hành: bìa hai dòng và bỏ nguồn bốn bảng

- Tiêu đề bìa được dàn đúng hai dòng, căn giữa, cỡ 19 pt; không thu nhỏ
  font toàn báo cáo. Dòng 2 là “VĂN BẢN PHÁP LUẬT VIỆT NAM BẰNG RAG”.
- Bỏ dòng “Nguồn: …” dưới các Bảng 2.2, 4.3, 4.4, 4.5; số liệu, caption,
  nội dung phân tích và nguồn truy nguyên ngoài PDF giữ nguyên.
- PDF vẫn 36 trang, 32 trang nội dung chính, đúng bốn chương. Chỉ các trang
  PDF 1, 13, 27, 28, 29 thay đổi; 31 trang còn lại có render giống bản trước.
- Đã render toàn bộ; xem riêng năm trang thay đổi, không có chữ tràn/cắt,
  bảng bị tách hoặc lỗi căn giữa. Vị trí Hình 4.3 và các float khác không đổi.
- XeLaTeX/BibTeX từ nguồn và ZIP giải nén đều thành công. Không overfull,
  missing glyph hoặc undefined reference/citation; hai cảnh báo underfull
  nhẹ ở tài liệu tham khảo giữ nguyên. Không có [?] hoặc ??.
- GitHub mã nguồn chỉ có một liên kết tại Thông tin dự án; thông tin thành
  viên, học phần, nhóm 16 và các số liệu thực nghiệm giữ nguyên.
- Chưa kiểm tra trực tiếp trên Overleaf. Không chỉnh sửa repository hệ thống.

## Hồ sơ các lượt trước

# Kiểm tra cuối báo cáo Legal-RAG

## Cập nhật thành viên và phân công

Theo yêu cầu mới, danh sách bốn thành viên/MSSV chuyển lên bìa, sau thông
tin giảng viên. Phần tương ứng tại trang Thông tin dự án đổi thành bảng
Phân công công việc cập nhật theo ảnh người giám sát cung cấp: Trương Thế Anh
phụ trách dữ liệu, chunking token, chỉ mục vector và kiểm tra chéo; Phạm
Dương Hoàng phụ trách LLM, citation/fallback, bộ câu hỏi và thực nghiệm;
Lê Huy Anh Dũng phụ trách kiến trúc, truy hồi/xếp hạng Điều, ablation,
API/giao diện và hiệu năng. Nguyễn Ngọc Tuấn giữ phần tổng hợp thực nghiệm,
biên soạn báo cáo và slide. Không thay đổi thông tin định danh, thứ tự thành
viên hoặc nội dung học thuật.

Đã biên dịch nguồn và ZIP giải nén bằng XeLaTeX/BibTeX, rà trực quan bìa và
trang thông tin; giữ 36 trang tổng, 32 trang nội dung. Từ trang PDF 3 đến hết
giữ nguyên văn bản và render so với bản trước cập nhật thành viên. Không
phát sinh overfull, thiếu dấu tiếng Việt hoặc tham chiếu không xác định.

**Kết quả:** đã sửa ba lỗi float được xác nhận, biên dịch và rà toàn bộ PDF.
Bản bàn giao giữ **36 trang PDF, 32 trang nội dung chính**, đúng bốn chương.
Không viết lại nội dung hoặc thay số liệu thực nghiệm trong lượt này.

## Lỗi phát hiện và cách sửa

Các float được khai báo trước đoạn tiếp theo, với tùy chọn cho phép trôi lên
đầu trang. Khi đoạn văn vượt sang trang sau, hình/bảng trong hàng đợi có thể
nằm giữa các phần của câu. Đây là vấn đề thứ tự và phạm vi float, không phải
lỗi trong nội dung học thuật.

| Vị trí | Hiện tượng trước sửa | Kết quả sau sửa |
| --- | --- | --- |
| Bảng 1.1 | Chen giữa câu về benchmark TVPL và “10.000 câu test”. | Đặt bảng sau toàn bộ đoạn về nghiên cứu Pham Tien Son. Đoạn kết thúc trước bảng, tại trang PDF 10 (số in 9). |
| Hình 2.2 | Chen giữa đoạn về cấu hình ứng viên và danh tính chỉ mục. | Đặt hình sau toàn bộ phần giải thích metadata/candidate; đoạn kết thúc trước hình, tại trang PDF 15 (số in 14). |
| Hình 4.3 | Chen giữa “nhóm không” và “loại chúng…”. | Đặt hình sau toàn bộ phân tích Mục 4.5, trước Mục 4.6; câu và đoạn kết thúc trước hình, tại trang PDF 31 (số in 30). |

Thêm `flafter` để float không đi lên trước vị trí khai báo và dùng
`\FloatBarrier` tại ba vị trí trên để không trôi sang phần lập luận kế tiếp.
Không dùng `[H]`, không thay font, lề, giãn dòng hoặc kích thước tài nguyên.
Các ngắt trang thông thường vẫn được giữ; không ép cả đoạn sang trang mới
chỉ để tránh một ngắt trang tự nhiên, vì sẽ tạo thêm khoảng trắng.

Đối chiếu với ZIP trước sửa: chỉ bốn đầu vào biên dịch thay đổi
(`preamble.tex`, Chương 1, 2 và 4). Sau khi loại các môi trường float và lệnh
barrier, chuỗi nội dung của cả ba chương giữ nguyên. Các bảng số liệu,
công thức, hình, caption, tài liệu tham khảo và Kết luận không bị sửa.

## Bảng 4.4 và quy tắc làm tròn

Đã đọc lại `data/eval/final/llm/robustness/results.json` và tính từ **18 câu
có đáp án**, dùng tập citation/văn bản–Điều và nhãn căn cứ gốc. Không lấy
chuỗi tổng hợp đã làm tròn làm giá trị đầy đủ.

- Có 12 câu F1 bằng 1, bốn câu bằng 0, một câu bằng 1/2 và một câu bằng 2/3.
- Macro F1 chính xác: `(12 + 1/2 + 2/3) / 18 = 79/108`.
- Giá trị đầy đủ: **0.731481481481481…**, nhỏ hơn ngưỡng **0.7315**.
- Làm tròn một lần đến ba chữ số thập phân: **0,731**. Kiểm tra bằng phân số
  chính xác và `Decimal` với `ROUND_HALF_UP` cho cùng kết quả.
- JSON tổng hợp và `results.md` lưu **0.7315** ở bốn chữ số;
  `final_report.md` ghi **0.732**. Làm tròn lại chuỗi bốn chữ số gây khác biệt
  với làm tròn trực tiếp từ giá trị đầy đủ.

**Quyết định: giữ 0,731 trong Bảng 4.4 và đoạn phân tích.** Nếu giá trị đầy đủ
thật sự bằng 0.7315 thì ba chữ số sẽ là 0,732; trường hợp này không bằng nó.
Không sửa artifact hoặc các kết quả khác để đồng nhất cách hiển thị Markdown.

Các bảng và biểu đồ chất lượng dùng ba chữ số thập phân; số lượng là số nguyên.
Độ trễ trong phân tích dùng ms với hai chữ số, còn biểu đồ dùng giây với ba
chữ số, phù hợp đơn vị và nhãn hiện có. Hình 4.2 trình bày **bộ cơ sở**, không
phải bộ diễn đạt khó nên không chứa giá trị F1 đang xem xét. Kết luận dùng
các kết quả cơ sở/joint đã có; không có mâu thuẫn cần sửa. Bộ kiểm tra độc lập
25 tệp kết quả tiếp tục đạt, bao gồm toàn bộ hàng bảng đã sinh.

## Hình ảnh và phần quyết định giữ nguyên

- **Hình 3.1**, trang PDF 22 (số in 21): đã xem bản render 95 dpi, gần tỷ lệ
  hiển thị thông thường 96 dpi. Đọc được câu hỏi, câu trả lời, Điều 139 và
  tên Bộ luật Lao động 2019; hai vùng chụp ngay ngắn. Hình đã dùng 98% chiều
  rộng khối chữ. Giữ nguyên ảnh, tỷ lệ và caption; không chụp lại hoặc sửa
  nội dung đầu ra. Caption phân biệt BM25–extractive/offline, top-k=6 với
  thực nghiệm Hybrid/LLM, đồng thời giải thích marker [1] gốc trên ảnh.
- Hình 2.2 giữ nguyên ba chunk c0/c1/c2, nhãn Khoản, parent và metadata.
- Các sơ đồ, ba biểu đồ vector và mọi bảng còn lại có caption sát tài nguyên,
  nhãn/số đọc được, không cắt hoặc tràn lề. Trục logarit theo giây của Hình
  4.2 vẫn rõ, tách khỏi điểm chất lượng. Không cần thay tài nguyên hoặc thêm
  biểu đồ. Các float khác không phát hiện tình trạng chen giữa câu cần sửa.
- Giữ nguyên cấu trúc bốn chương, công thức, cấu hình, giới hạn nghiên cứu,
  bốn trường hợp lỗi và phần Kết luận. Không thêm nguồn tham khảo/thực nghiệm.

## Biên dịch và kiểm tra PDF/ZIP

- Biên dịch bằng XeLaTeX + Natbib/BibTeX theo quy trình hiện có, đủ lượt ổn
  định mục lục và tham chiếu. Dùng TeX portable và thư mục tạm trong workspace;
  không thay PATH toàn cục. `flafter`/`placeins` là package TeX Live thông dụng.
- Nguồn và ZIP giải nén được biên dịch ở hai thư mục riêng. Toàn văn và ảnh
  render từng trang của hai PDF trùng nhau. ZIP có 23 đầu vào cần biên dịch,
  `main.tex` ở gốc; không chứa PDF kết quả, corpus, trọng số hoặc log thô.
- Đã render **toàn bộ 36 trang** bằng Poppler `pdftoppm`, 95 dpi và xem từng
  trang, đặc biệt PDF 9–10, 14–15, 22 và 30–31. Không chỉ dựa vào mã thoát
  thành công của compiler.
- Không lỗi LaTeX/BibTeX, overfull, missing glyph hoặc citation/reference chưa
  xác định. Không có `[?]`, `??`, chữ đè, hình/bảng bị cắt hoặc font Việt lỗi.
  Tất cả font trong PDF được nhúng. Mục lục, caption, đánh số trang, công thức
  và bibliography hoạt động đúng.
- Còn **hai cảnh báo underfull nhẹ** trong hai dòng của mục Sentence-BERT ở
  tài liệu tham khảo (badness 1199 và 1454). Đã xem trang PDF 36: chữ không
  bị mất, tràn hoặc chồng; không thay template chỉ để xóa cảnh báo này.

## Tiêu chí đã chốt và giới hạn xác minh

- Nội dung chính từ Mở đầu (số in 3) đến hết Kết luận (số in 34): **32 trang**;
  không tính bìa, Thông tin dự án, mục lục và tài liệu tham khảo.
- Đúng bốn chương đánh số, không có tiểu mục đơn lẻ; Mở đầu/Kết luận không
  đánh số chương. Sáu hình và 12 bảng được giữ.
- GitHub hệ thống chỉ có một lần trình bày tại Thông tin dự án (PDF 2).
  Không có URL repository báo cáo, commit, checksum hoặc ngày/giờ chạy trong
  nội dung. Quy ước nguồn pháp luật [S1] khác citation học thuật [1] được giữ.
- Tên trường, học phần, MAT1206E, học kỳ, giảng viên và bốn thành viên/MSSV
  đúng thông tin được cung cấp. Giữ nhóm 16 theo chỉ định của người giám sát;
  không đối chiếu với danh sách lớp bên ngoài và không suy đoán trường mới.
- Chưa kiểm tra trực tiếp trên Overleaf; đã kiểm tra bản ZIP giải nén cục bộ.
  Không chạy lại ứng dụng, mô hình hoặc benchmark trong lượt này. Không thực
  hiện thẩm định ngữ nghĩa pháp lý hay bổ sung test độc lập ngoài phạm vi.
- Repository hệ thống không bị sửa: working tree sạch, 59 tệp bằng chứng
  chọn lọc giữ nguyên hash. Không commit, push hoặc merge repository báo cáo.

Sản phẩm: `report.pdf`, bộ LaTeX tại thư mục này và `report-overleaf.zip`.
Kết quả kiểm tra máy đọc được ở `evidence/build/final-qa.json` và
`evidence/build/validation.json`; log biên dịch/font cũng nằm trong `evidence/build/`.
