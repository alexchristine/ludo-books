# Biên bản soát: The Book of Tea (bản dịch "Trà thư")

- Nguồn: Project Gutenberg #769 (Okakura Kakuzō, The Book of Tea, 1906), phạm vi công cộng. Tách đoạn bằng `scripts/bot_extract.py`, 7 phần, mỗi phần một chương (126 đoạn). Thơ trong bản gốc chuyển thành line block (`| …`) để giữ ngắt dòng.
- Dịch qua Gemini (model Neon), mỗi chương một chat, ngày 14/12/2026. Bản thô: `raw/gemini-bot.md`.
- Kiểm tra tự động (`scripts/tr_finalize.py the-book-of-tea raw/gemini-bot.md`): đủ số đoạn ở cả 7 phần (20, 17, 17, 22, 16, 23, 11), số liệu khớp, không có đoạn lệch độ dài bất thường.
- Soát mẫu theo câu với bản gốc (đoạn 4–20, 30, 47, 88, 103, 120 và 3 bài thơ ở đoạn 62, 64, 125): không thấy sai nghĩa.
- Thuật ngữ: Teaism = Trà đạo; tea-room = trà thất; tea-master = trà sư; the Imperfect = cái Không toàn vẹn; the Vacuum = Hư không; Zennism = Thiền tông; Chaking = Trà Kinh. Tên Trung Hoa theo âm Hán Việt (Lão Tử, Trang Tử, Lục Vũ, Liệt Tử); tên Nhật theo phiên âm Latinh hiện đại (Rikyū, Kobori Enshū); giữ nguyên *tokonoma*, *roji*, *machiai*, *kakemono*. Đã kiểm tra không còn sót cách viết cũ (Rikiu, Laotse, Luwuh, Enshiu).
- Phần "Về bản dịch" ghi chú bối cảnh 1906 (so sánh Đông và Tây theo cách nhìn của thời ấy), bản dịch giữ nguyên.
- Bìa từ tranh "Nhà sư bán chổi đánh trà" của Katsushika Hokusai (khoảng 1802), Art Institute of Chicago, CC0 (`scripts/bot_build_book.py`). EPUB và PDF A5 75 trang.
- Tên sách "Trà thư" và bản dịch: Hùng Vũ duyệt ngày 14/12/2026.
