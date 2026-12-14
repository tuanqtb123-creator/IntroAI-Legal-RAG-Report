# Kiểm tra slide Legal-RAG — 26 trang

## Kiểm tra hiện hành: slide giới thiệu các chương

- Thêm slide 2 “Nội dung trình bày”, liệt kê đúng bốn chương, giữ theme
  xanh tím, nền trắng và font hiện có. Bốn trang chương chuyển sang 3/9/14/17.
- Không thay nội dung các slide trước. Đối chiếu phần trang trên footer
  theo ánh xạ: bìa giữ trang 1; các trang 2–25 cũ chuyển sang 3–26 mới.
- Storyboard/speaker notes có đủ 26 trang; thêm 20 giây giới thiệu, tổng
  20:20, vẫn trong mục tiêu 19–21 phút. Phân công và các mốc đã cập nhật.
- Biên dịch XeLaTeX từ nguồn và ZIP giải nén độc lập. Text/render hai PDF
  giống nhau; không overfull, underfull, thiếu glyph hoặc tham chiếu.
- Render đủ 26 trang, kiểm tra slide mới ở 1024×768; các trang cũ được so
  từng pixel ngoài footer. Không có thay đổi dữ liệu, công thức hoặc ảnh.
- Báo cáo và repository hệ thống không chỉnh sửa; README gốc chỉ đổi số
  trang slide. Chưa kiểm tra trực tiếp trên Overleaf hoặc máy chiếu.

Hồ sơ hiện hành ở data/qa/. Kiểm tra bằng scripts/chapter_layout_audit.py.

## Hồ sơ các lượt trước

# Kiểm tra slide Legal-RAG — 25 trang

## Kiểm tra hiện hành: bốn trang giới thiệu chương

- Bỏ dòng tiêu đề “Legal-RAG – Nhóm 16” ở bìa. Giữ tên đề tài, thành viên,
  giảng viên và thời gian; giữ footer ở bìa.
- Thêm bốn trang giới thiệu chương tại 2, 8, 13, 16, dùng nền trắng, chữ
  xanh đậm căn giữa theo ảnh mẫu; không có thanh tiêu đề/footer. Các chương:
  Tổng quan và cơ sở lý thuyết; Dữ liệu và thiết kế hệ thống; Triển khai hệ
  thống; Thực nghiệm và kết luận.
- Bỏ tiền tố số 1–4 khỏi tiêu đề slide nội dung. Không dùng số 1.1/1.2.
  Các trang nội dung giữ theme và footer n / 25; cảm ơn riêng, không có Q&A.
- Giữ nguyên phần thân của 20 slide nội dung sau bìa, đối chiếu từng pixel
  sau khi loại vùng tiêu đề/footer và ánh xạ số trang. Không thay số liệu,
  biểu đồ, công thức, hình hoặc cấu hình hệ thống.
- Speaker notes và storyboard có đủ 25 trang. Bốn trang giới thiệu mỗi
  trang 5 giây, giảm tương ứng phần mở đầu của mỗi chương; ngân sách vẫn
  20 phút, chưa diễn tập bấm giờ. Phân công ba người nói/một người demo giữ
  nguyên; phạm vi mới: 1–7, 8–15, 16–25; demo ngoài slide sau trang 15.
- XeLaTeX ba lượt từ nguồn và ba lượt từ ZIP giải nén độc lập. PDF nguồn và
  ZIP có text/render giống nhau. Không overfull, underfull, missing glyph,
  undefined reference hoặc font warning; tất cả font được nhúng.
- Render đủ 25 trang và kiểm tra toàn khung 1024×768 qua Chromium Fullscreen
  API. Rà toàn bộ qua ảnh tổng hợp; kiểm tra riêng bìa và bốn trang chương.
  Không phát hiện chồng/cắt chữ, ảnh méo hoặc lỗi bố cục mới.
- ZIP có main.tex ở gốc và đủ tài nguyên tương đối. Không có PDF đầu ra,
  corpus, trọng số hay log thô; không cần Python để biên dịch. Chưa kiểm tra
  trực tiếp trên Overleaf hoặc máy chiếu.

Hồ sơ hiện hành: data/qa/build.json, fullscreen.json, final.json.
Script kiểm tra hiện hành: scripts/chapter_layout_audit.py. Hai script
closing_audit.py và final_audit.py ghi lại quy trình các phiên bản trước.

## Hồ sơ các lượt trước (21 và 20 trang)

Các mục dưới đây là thông tin lịch sử, không dùng làm số trang/ánh xạ của
bản hiện hành. Đối chiếu mục trên và các tệp JSON cho kết quả mới nhất.

# Kiểm tra slide Legal-RAG — 21 trang

## Kiểm tra hiện hành: tách trang cảm ơn

- Slide 20: **Kết luận và hướng phát triển**, gồm kết quả đạt được, giới hạn
  và hướng phát triển. Giữ điều kiện so sánh Hybrid trên bộ cơ sở trong cấu
  hình đo; không thêm kết quả thực nghiệm hoặc khẳng định mới.
- Slide 21: **Cảm ơn**, chỉ hiển thị lời cảm ơn; đã bỏ chữ Q&A theo yêu cầu. Bộ slide có 21 trang,
  tỷ lệ 4:3, footer 1/21 đến 21/21, giữ bốn mục lớn 1–4.
- Đồng bộ README, storyboard, speaker notes và kiểm tra đóng gói. Người 3
  trình bày slide 13–21. Kết luận 40 giây, cảm ơn 5 giây; tổng ngân sách
  phần slide vẫn 20 phút (linh hoạt 19–21), chưa diễn tập bấm giờ.
- Slide 1–19 giữ nguyên nội dung và bố cục; chỉ mẫu số footer đổi sang 21.
  Đối chiếu phần trang phía trên footer với PDF trước chỉnh sửa từng pixel.
  CSV, biểu đồ, hình, bảng và tài nguyên khoa học được đối chiếu byte với
  bản trước. Không chạy lại benchmark hoặc chỉnh sửa kết quả.
- XeLaTeX ba lượt từ nguồn và ba lượt từ ZIP giải nén. Hai PDF có text và
  render giống nhau. Log cuối không overfull, underfull, missing glyph,
  undefined reference hoặc font warning; font được nhúng đầy đủ.
- Render đủ 21 trang bằng Poppler, mở bằng Chromium Fullscreen API ở
  1024×768; rà toàn bộ qua ảnh tổng hợp và kiểm tra riêng hai trang cuối
  ở 1024×768. Không phát hiện tràn/chồng/cắt chữ hoặc lỗi bố cục mới.
- ZIP có main.tex ở gốc, đủ tài nguyên và đường dẫn tương đối; không có
  PDF đầu ra, corpus, trọng số, video hoặc log thô. Không cần Python để
  biên dịch. Chưa kiểm tra trực tiếp trên Overleaf hoặc máy chiếu.
- Báo cáo PDF/ZIP và nguồn báo cáo không thay đổi, ngoại trừ README gốc
  cập nhật số trang slide. Không chỉnh sửa repository hệ thống.

Hồ sơ hiện hành: `data/qa/build.json`, `data/qa/fullscreen.json`,
`data/qa/final.json`. Script `scripts/closing_audit.py` kiểm tra lượt này;
`scripts/final_audit.py` lưu quy trình lịch sử bản 20 trang.

## Hồ sơ các lượt trước — bản 20 trang

Các mục bên dưới ghi nhận kiểm tra trước khi tách trang cảm ơn; số trang,
phạm vi thay đổi và trạng thái xuất bản trong đó là thông tin lịch sử.
Kết quả hiện hành dùng mục trên và ba tệp JSON vừa nêu.


## Bổ sung đánh số bốn mục lớn

Chỉ thêm số 1–4 vào tiêu đề bắt đầu mục ở trang 2/7/11/13. Bìa và các tiêu
đề slide con không đánh số; không có 1.1, 1.2… Bốn nhóm lần lượt là tổng
quan/lý thuyết, dữ liệu/thiết kế, triển khai, thực nghiệm/kết luận. Không thêm
trang hoặc đổi thứ tự. Các nhãn bookmark PDF được đánh số tương ứng.

Đã đối chiếu mã nguồn: sau khi bỏ tiền tố đánh số và lệnh khai báo mục, toàn
bộ nguồn nội dung các slide giống bản trước. Ở lượt đánh số, vùng dưới thanh tiêu đề của đủ
20 trang giống từng pixel sau render (trước lượt bỏ chú thích xám). Nội dung, số liệu, hình, công
thức, bố cục phần thân, footer và speaker notes giữ nguyên. Đã render lại
toàn bộ và kiểm tra vị trí bốn tiêu đề mới; biên dịch nguồn và ZIP độc lập.

## Phạm vi thay đổi

Thực hiện yêu cầu mới: bỏ trường/lớp/môn học ở slide đầu và giảm từ 25 xuống
20 slide, giữ đầy đủ nội dung học thuật. Thời lượng mục tiêu vẫn là 20 phút
phần slide, linh hoạt 19–21 phút; đây là ngân sách luyện tập, chưa phải thời
gian diễn tập đã đo. Không có slide hoặc tài liệu hướng dẫn demo.

- Bìa bỏ tên đại học, trường, học phần/mã môn, học kỳ và dòng “Báo cáo môn
  học”. Footer trang đầu đổi thành “Nhóm 16”. Không có trường lớp được thêm
  vào. Giữ đề tài, nhóm 16, bốn thành viên/MSSV, giảng viên và Hà Nội 12/2026.
- Bỏ mục lục riêng; gộp bối cảnh với mục tiêu/phạm vi.
- Gộp Hybrid/RRF với bảng thứ hạng minh họa; giữ công thức, ý nghĩa và vai
  trò heuristic.
- Gộp chunking với xếp hạng Điều/parent; tận dụng một sơ đồ parent–child.
  Tóm tắt ô c2, giữ ranh giới thật Khoản 4–5; không sửa dữ liệu chunk gốc.
- Gộp ví dụ pipeline với phân tích câu hỏi và giới hạn lựa chọn căn cứ.
- Giữ riêng cả bảy slide thực nghiệm để không làm biểu đồ nhỏ đi.
- Đồng bộ storyboard, speaker notes, README, kiểm tra số trang và ZIP.

`data/storyboard.json` lưu thứ tự, thời lượng và ánh xạ từng slide cũ/mới.
Bản trước được giữ trong thư mục build riêng, không lẫn vào gói bàn giao.

## Nội dung bảo toàn

Giữ BM25, embedding/cosine/MiniLM, RAG và khác biệt với nghiên cứu gốc,
Hybrid/RRF, heuristic, metadata/citation, chunk Điều/Khoản, xếp hạng Điều,
parent expansion, extractive và nhánh LLM có guard/fallback. Giữ kiến trúc,
ảnh giao diện thật, toàn bộ số liệu, mẫu số và giới hạn đánh giá.

Không thêm thuật toán, thực nghiệm, tài liệu tham khảo hoặc tuyên bố huấn
luyện. Không chỉnh sửa báo cáo hay repository hệ thống. Không commit/push/
merge. Q&A giữ nguyên vì vẫn phù hợp với bản rút gọn.

## Đối chiếu số liệu

Script kiểm tra lại hash 59 tệp bằng chứng gốc. Các CSV, bốn mã biểu đồ,
hai bảng số liệu/minh họa, ảnh giao diện và nguồn học thuật được so hash với
bản 25 slide; không đổi kết quả để rút số trang.

| Slide mới | Nội dung đã giữ và kiểm tra |
| --- | --- |
| 7 | 7 văn bản; 1.216 Điều; 3.281 chunk; 697 parent. |
| 8 | Điều 139: c0 Khoản 1–3; c1 Khoản 3–4; c2 Khoản 4–5; cùng parent. |
| 13 | 30/18/27/10/14 = 99; 54 có đáp án, 34 cần từ chối, 11 cần làm rõ. |
| 14 | 25 câu có đáp án; MRR 0,921/0,893/0,973; Hit@1 0,880/0,800/0,960; Recall nhị phân đều 1,000. |
| 15 | Robustness 18 câu: BM25 R/MRR/Hit 0,944/0,815/0,722; Dense 0,556/0,405/0,333; Hybrid 0,944/0,880/0,833. |
| 16 | Macro trên 25 câu cơ sở: F1/joint 0,933/0,880 ở extractive; 0,907/0,840 ở LLM + fallback. |
| 17 | Trên 30 câu: p50/p95 0,163/0,193 và 6,087/36,698 giây; giữ trục log. |
| 18 | Không khẳng định: OOD 6/27 và 21/27; mơ hồ 1/10 và 2/10. |
| 19 | Bốn lỗi q25, r05, o08, a01 và ưu tiên cải thiện. |

F1 LLM/robustness vẫn là 79/108 = 0,731481… → 0,731; không làm tròn hai
lần qua 0,7315. Bảng RRF trên slide 6 vẫn là phép tính giả định A/B/C, được
ghi nhãn minh họa; không gọi đó là benchmark hay ablation heuristic.

So sánh giữ cùng baseline/heuristic/mức Điều/parent; evaluator k=10. LLM
được đo bằng Qwen2.5 14B qua Ollama, có guard/fallback. Độ trễ là một lượt
tuần tự sau ba warmup trên Linux/T4, không gồm tải model ban đầu hay mạng
trình duyệt. Việc chấm lại đầu ra lưu không được mô tả như chạy lại mô hình.
Dữ liệu nhỏ, tự xây dựng; chưa có tập test độc lập. Điểm là proxy, không thay
thẩm định pháp lý. Thông tin nguồn/chấm chi tiết vẫn ở JSON ngoài PDF.

## Bố cục, biên dịch và kiểm tra trực quan

- Đúng **20 trang, 4:3**, footer 1/20 đến 20/20, không có overlay sinh thêm
  trang. Giữ theme xanh tím #3333B2, block bo góc có bóng và nền trắng.
- Không giảm font chung để ép số trang. Bốn biểu đồ giữ nguyên kích thước,
  dữ liệu, nhãn và thang đo. Ảnh giao diện thật giữ nguyên.
- Đã sửa các vấn đề ở bản nháp gộp: công thức RRF sát thanh block, ô c2 sát
  chú thích chồng lấn, và thiếu kết thúc đoạn sau hình TikZ. Bản cuối không
  còn các lỗi này.
- XeLaTeX ba lượt cho bản nguồn và ba lượt cho ZIP giải nén ở thư mục riêng.
  Hai bản có text và render từng trang giống nhau. TeX/caches/tệp tạm đặt
  trong workspace; không cài hệ thống hoặc đổi PATH toàn cục.
- Log cuối: 0 overfull, 0 underfull, 0 missing glyph, 0 undefined reference,
  0 font warning. Tất cả font được nhúng. Không có `[?]` hoặc `??`.
- Render toàn bộ 20 trang bằng Poppler ra PNG 1024×768; mở đủ 20 ảnh bằng
  Chromium Fullscreen API và xem từng trang ở toàn khung, không phóng to.
  Kiểm tra riêng bìa và các slide gộp 2/6/8/10, rồi rà toàn bộ công thức,
  bảng, sơ đồ, ảnh giao diện, biểu đồ, nguồn và footer.
- Không phát hiện chữ chồng/cắt, sơ đồ đè chú thích, ảnh méo, bảng quá rộng,
  slide trống hoặc biểu đồ bị thu nhỏ. Các nhãn p50/p95 vẫn là giây thực,
  không phải giá trị log.

## Gói nguồn và giới hạn xác minh

`main.tex` ở gốc ZIP, đường dẫn tương đối, đủ TeX/TikZ/PGFPlots, CSV, ảnh và
ghi chú. Có các script tùy chọn để tái tạo/kiểm tra; biên dịch trên Overleaf
không cần chạy Python. Không kèm PDF đầu ra, corpus, model, video hay log thô.
Chọn compiler **XeLaTeX** theo README.

**Chưa kiểm tra trực tiếp trên Overleaf, máy chiếu/phòng học hoặc diễn tập
bấm giờ với nhóm.** Đã kiểm chứng bằng biên dịch ZIP giải nén và rà toàn bộ
slide cục bộ. Giữ nhóm 16 theo chỉ dẫn của người giám sát. Không thiếu dữ
liệu cốt lõi cho lượt rút gọn này.

Hồ sơ máy đọc: `data/qa/build.json`, `data/qa/fullscreen.json`,
`data/qa/final.json`. Kiểm tra cuối xác nhận 116 tệp báo cáo ngoài `slides/`
không đổi, repository hệ thống sạch và 59 hash nguồn còn khớp.

## Bỏ chú thích xám cuối slide

Đã bỏ 17 dòng/khối chú thích được tạo bởi lệnh `\source` khỏi PDF; giữ nội
dung nguồn và điều kiện ở cuối speaker notes. Không đổi màu các nhãn dữ
liệu hoặc xóa chữ xám thuộc biểu đồ. Hai chú thích minh họa màu đen bên
dưới sơ đồ embedding và ảnh giao diện cũng giữ nguyên.

Giữ 20 trang, số mục lớn 1–4 và toàn bộ mã nội dung trong các tệp sections.
Số liệu, sơ đồ, hình ảnh và bốn biểu đồ không đổi. Do bỏ dòng cuối trang,
phân bố khoảng trắng có thể thay đổi nhẹ; đã render lại để kiểm tra. Không
có chữ trắng hoặc lớp chữ ẩn thay cho các chú thích đã bỏ.
