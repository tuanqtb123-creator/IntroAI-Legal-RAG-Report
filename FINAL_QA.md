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
