# Biên bản soát: Flatland (bản dịch "Xứ Phẳng")

- Nguồn: Project Gutenberg #201 (Edwin A. Abbott, Flatland: A Romance of Many Dimensions, 1884), phạm vi công cộng. Tách đoạn bằng `scripts/fl_extract.py`, 9 phần (425 đoạn), cắt ở đầu mục; 12 hình của tác giả giữ nguyên.
- Dịch qua Gemini (model Neon), mỗi phần một chat, ngày 14/12/2026. Bản thô: `raw/gemini-fl.md`.
- Kiểm tra tự động (`scripts/tr_finalize.py flatland raw/gemini-fl.md`): đủ số đoạn ở cả 9 phần (50, 32, 38, 38, 36, 119, 33, 39, 40). Một cảnh báo số ở đoạn 57 là do "Sept." dịch thành "tháng 9", không phải lỗi.
- Soát mẫu theo câu với bản gốc (đoạn 21, 57, 64, 152, 230, 300, 420): không thấy sai nghĩa. Không còn sót tên tiếng Anh của các xứ.
- Thuật ngữ: Flatland = Xứ Phẳng; Lineland = Xứ Thẳng; Pointland = Xứ Điểm; Spaceland = Xứ Không gian; A Square = Một Hình Vuông; the Sphere = Quả Cầu; Circles/Priests = giới Hình Tròn/Tăng lữ; Colour Bill = Đạo luật Màu sắc; Irregular = Kẻ Dị dạng. Tiêu đề mục chuẩn hoá trong `scripts/fl_build_book.py`.
- Hình minh hoạ: chữ viết tay tiếng Anh trong hình giữ nguyên, chú thích tiếng Việt dịch các chữ ấy (`CAP` trong `scripts/fl_build_book.py`).
- Phần "Về bản dịch" ghi chú giọng châm biếm và định kiến thời Victoria, và giới thiệu bản in tiếng Việt *Xứ Phẳng: Du hành vào cõi đa chiều* (Hồ Hồng Đăng dịch, Nhã Nam và NXB Dân Trí, 2020); trang sách có link mua tại Fahasa.
- Bìa từ tranh khắc "Melencolia I" của Albrecht Dürer (1514), Art Institute of Chicago, CC0.
