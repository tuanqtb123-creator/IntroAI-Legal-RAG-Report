# Legal-RAG revision progress

| Package | Status | Parent SHA | Commit SHA | Reviewer |
|---|---|---|---|---|
| R01 metric và giao thức | APPROVED_AFTER_R01_FIX | `944965c98c12fbf41b4956371490878fad269b8d` | `b63d7c55846425139c4bf65cbf00de514c9e9e4b` | source/evidence và hash đạt; visual độc lập bảo lưu R06 |
| R01-FIX tên joint và QA provenance | APPROVED_FOR_R02 | `b63d7c55846425139c4bf65cbf00de514c9e9e4b` | `e364dec39767b21157617a4e76d9fd1221190ff5` | source/evidence và hash đạt; visual độc lập bảo lưu R06 |
| R02 kết quả và ca lỗi | APPROVED_FOR_R03 | `e364dec39767b21157617a4e76d9fd1221190ff5` | `46195909a60178456f44fecb09b923832153d676` | source/evidence và hash đạt; visual độc lập bảo lưu R06 |
| R03 thiết kế | APPROVED_FOR_R04 | `46195909a60178456f44fecb09b923832153d676` | `e2e4e4935443256b3941b803ca6d6b1e53512e37` | 5 source blob đúng patch; hash PDF/ZIP đạt; visual chính thức độc lập bảo lưu R06 |
| R04 triển khai | APPROVED_FOR_R05 | `e2e4e4935443256b3941b803ca6d6b1e53512e37` | `8ca614180db2aaf3d379c8967cc828550c643364` | source blob và hash PDF/ZIP khớp; build chính thức agent báo đạt; visual độc lập bảo lưu R06 |
| R05 tóm tắt, mở đầu và lý thuyết | APPROVED_FOR_R06 | `8ca614180db2aaf3d379c8967cc828550c643364` | `73e4988c08e0ae4ee212e21648603b5e8db7db63` | source và hash PDF/ZIP đạt; visual chính thức độc lập vẫn cần ở R06 |
| R06 kết luận, phụ lục và QA | PUSHED_PENDING_REVIEW | `73e4988c08e0ae4ee212e21648603b5e8db7db63` | trả trong chat sau push | patch gốc và bản sửa lệnh do reviewer cung cấp; audit/build/visual QA đạt; chờ nghiệm thu độc lập, chưa chốt bản nộp |
| R08 biên dịch chính thức | BUILT_LOCAL_NOT_PUSHED | `71fda1e0e5cc1f78f2591a238aa4ef8945c65299` | trả trong chat sau commit | XeLaTeX/BibTeX nguồn và ZIP đạt; PDF 53 trang; font, điều hướng và visual QA đạt; chưa push theo yêu cầu |
| R09 biên dịch và phát hành | BUILD_VERIFIED_RELEASE_COMMIT | `4a86cc256ba3e20a45a39053caddf190a19053d3` | trả trong chat sau push | PDF 53 trang; nguồn và ZIP build đạt; Bảng 2.1, font, điều hướng và visual QA đạt; remote xác minh sau push |

R01 cập nhật giao thức đánh giá, định nghĩa metric, nhãn Hit@10 và QA/build. R01-FIX phân biệt `joint_strict` với `joint_proxy`, sửa README và khôi phục QA lịch sử. R02 bổ sung bảng baseline/Demo, ứng viên dựng lại riêng, CI, OOD split và ca lỗi từ artifact đã lưu. R03 áp dụng nguyên văn `LEGAL_RAG_REVISION/R03_SOURCE.patch` trên base được chỉ định; không sửa `slides/` hoặc repository hệ thống. R04 do reviewer trực tiếp biên tập Chương 3; agent chỉ áp dụng patch và audit/build/release. Reviewer đã APPROVED R04. R05 bổ sung Tóm tắt, đồng bộ RQ, cơ sở lý thuyết, model card và sửa một dấu ngoặc kép ở Chương 3. Reviewer đã APPROVED R05. R06 sửa kết luận, bổ sung phụ lục, đính chính audit token candidate theo hash, và hoàn thiện kiểm tra bản nộp. Không chạy R07 hoặc sửa slides khi chưa được phép.
