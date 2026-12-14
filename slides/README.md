# Legal-RAG — 26 slide Beamer nhóm 16

Nguồn **XeLaTeX Beamer**, tỷ lệ **4:3**, theo phong cách PDF mẫu: thanh tiêu đề
xanh tím, nền trắng, block bo góc có bóng nhẹ và footer ba vùng `n / 26`.
Nội dung khoảng **20 phút** (linh hoạt 19–21). Demo 5–7 phút do người trình
bày tự bố trí ngoài bộ slide; không có slide hoặc tài liệu kịch bản demo.

## Sản phẩm

- `Legal_RAG_Presentation.pdf`: 26 trang, có mục lục bốn chương ở slide 2 và bốn trang giới thiệu chương riêng.
- `Legal_RAG_Slides_Overleaf.zip`: mã nguồn có thể biên dịch độc lập.
- `SPEAKER_NOTES.md`: lời trình bày từng slide, ngân sách 19/20/21 phút.
- `Q_AND_A.md`: 10 câu phản biện và gợi ý trả lời.
- `SLIDE_QA.md`: kết quả kiểm tra và những giới hạn xác minh.
- `STORYBOARD.md`: dàn ý đã cập nhật theo yêu cầu bỏ phần demo.
- `REFERENCES.md`, `data/academic-sources.bib`: nguồn đầy đủ ngoài PDF chính.

`sections/` chứa sáu phần nội dung theo mạch bài; phân tích truy vấn và lựa
chọn căn cứ nằm cùng ví dụ pipeline trong phần thiết kế. `theme/` là diện mạo dùng chung,
`figures/` là TikZ, `charts/` là PGFPlots đọc CSV, `tables/` là bảng LaTeX.
Văn bản, công thức, bảng, sơ đồ và biểu đồ đều chỉnh sửa được. Ảnh giao diện
ở slide triển khai là ảnh thật, không phải ảnh mô phỏng hoặc hướng dẫn demo.

## Bản rút gọn

Bìa bỏ trường, lớp, môn học và học kỳ; giữ tên đề tài, nhóm/thành viên,
giảng viên và địa điểm/tháng. Mục lục bốn chương được bổ sung ở slide 2. Các phần bối cảnh–mục
tiêu, RRF–ví dụ, chunking–parent và pipeline–chọn căn cứ được gộp có kiểm
soát. Các slide kết quả giữ riêng để biểu đồ vẫn lớn và đọc được.
`data/storyboard.json` lưu ánh xạ slide cũ/mới và thời lượng. Bốn biểu đồ,
dữ liệu thực nghiệm và các giới hạn được giữ nguyên.

## Biên dịch

Bốn chương có trang giới thiệu riêng tại slide **3, 9, 14, 17**, nền trắng, chữ xanh đậm căn giữa theo mẫu. Không có thanh tiêu đề/footer ở các trang này. Các slide nội dung bỏ tiền tố 1–4, không đánh số 1.1/1.2. Bìa bỏ dòng “Legal-RAG – Nhóm 16”. Các trang còn lại giữ theme và footer n / 26.

Trong thư mục chứa `main.tex`, chạy:

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

Hoặc `latexmk -xelatex main.tex`. Dùng package Beamer, PGFPlots/TikZ, fontspec,
polyglossia, Latin Modern và TeX Gyre trong TeX Live. Font TeX Gyre Heros hỗ
trợ tiếng Việt, không cần font riêng của Windows. Không cần Python, corpus,
model, API hoặc mạng khi biên dịch. Nguồn học thuật và điều kiện thực nghiệm nằm trong mã nguồn/ghi chú,
không hiển thị chú thích xám hoặc sinh thêm trang tham khảo.

Script tùy chọn cho bộ TeX portable:

```sh
python scripts/build.py --out <thu-muc-build> --texbin <thu-muc-bin-TeX>
```

Biến PATH/TEMP/TEXMF chỉ đặt cho tiến trình con; không cài TeX hệ thống.

## Overleaf

1. **New Project → Upload Project**, tải `Legal_RAG_Slides_Overleaf.zip`.
2. Chọn main document **main.tex**, compiler **XeLaTeX**.
3. Recompile để ổn định số trang.

ZIP có toàn bộ tài nguyên cần biên dịch và các ghi chú trình bày. Không chứa
PDF đầu ra, video, kịch bản demo, corpus, trọng số hoặc log thô. `SLIDE_QA.md` nằm trong ZIP; dữ liệu QA máy đọc được ở
`data/qa/` trong thư mục nguồn bàn giao. Đã kiểm tra
ZIP giải nén cục bộ; **chưa kiểm tra trực tiếp trên Overleaf**.

## Dữ liệu và tái tạo biểu đồ/bảng

CSV rút từ artifact đã xác minh; không chạy lại benchmark. Các biểu đồ đọc
CSV trực tiếp, các bảng có nguồn dữ liệu tương ứng. Để tái tạo với đúng nguồn:

```sh
python scripts/prepare_data.py --system <thu-muc-Ai_Project>
```

Script kiểm tra hash đầu vào, chỉ mục/bộ câu hỏi và mẫu số; từ chối nếu nguồn
đã khác snapshot. `data/provenance.json`, `data/verified.json` và
`data/qa/` giữ dấu vết ngoài PDF. `data/rrf-example.csv` là **ví dụ toán học
giả định**, tách khỏi số liệu thực nghiệm; không dùng để nhận hiệu quả riêng
của heuristic. Slide diễn đạt khó dùng đúng 18 câu robustness trong artifact
gốc. Các giới hạn dữ liệu tự xây dựng và thiếu test độc lập được giữ.

## Chú thích cuối slide

Không hiển thị các dòng nguồn/chú thích xám nhỏ cuối trang. Nội dung này
được giữ trong `SPEAKER_NOTES.md` và các đối số `\source{...}` trong nguồn
để tra cứu; không sinh chữ ẩn trong PDF. Nội dung chính, ảnh, nhãn biểu đồ
được giữ nguyên; bốn chương có trang giới thiệu riêng thay cho số mục trên tiêu đề.
