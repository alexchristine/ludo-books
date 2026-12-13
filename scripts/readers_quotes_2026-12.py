"""Thêm trích dẫn ngắn (dưới 15 từ của bản gốc, đã dịch) từ một nhận xét tiêu biểu trên Goodreads cho mỗi sách.
Chỉ một trích dẫn cho mỗi trang nguồn; phần còn lại là tóm tắt tự viết."""
import json, pathlib
Q = {
"the-timeless-way-of-building": "Một bản tụng ca cho cái đẹp và sự khiêm nhường, nói với tâm hồn.",
"a-pattern-language": "Đây là cuốn sách đã khơi dậy niềm say mê kiến trúc và thiết kế nhà ở trong tôi.",
"rules-of-play": "Dựng nên một lý thuyết đầy đủ cho thiết kế game, như một lĩnh vực riêng.",
"the-art-of-game-design": "Một tác phẩm viết bằng tình yêu, của người hiểu rõ vì sao game vui.",
"advanced-game-design": "Tài liệu tuyệt vời về tư duy hệ thống nói chung.",
"game-feel": "Một cái nhìn thú vị về chuyện điều khiển trong game có “cảm giác”.",
"homo-ludens": "Niềm say mê của tác giả cuốn lấy trí tưởng tượng của bạn.",
"understanding-comics": "Một cuốn sách về nghệ thuật và triết học, cải trang thành sách về truyện tranh.",
"the-aesthetic-of-play": "Upton đập tan lối nghĩ rằng game không thể là nghệ thuật.",
"situational-game-design": "Cuối cùng tôi đã tìm được một cuốn để giới thiệu cách thiết kế từ trên xuống.",
"games-agency-as-art": "Nó cho tôi một ngôn ngữ hoàn toàn mới để nghĩ về nghệ thuật, cái đẹp, quyền chủ động.",
"characteristics-of-games": "Bàn sâu về một chủ đề đơn giản mà không hề đơn giản hoá.",
"the-nature-of-code": "Giản dị và thanh nhã khi mô tả các quy luật của tự nhiên bằng code.",
"game-programming-patterns": "Viết bằng tình yêu lập trình, đầy cá tính và duyên dáng.",
"invent-your-own-computer-games-with-python": "Một cuốn sách tuyệt vời để dạy trẻ em bắt đầu học lập trình.",
"little-wars": "Cuốn sách nhỏ này nằm ở gốc rễ của mọi wargame và game nhập vai.",
"floor-games": "Đây là Wells ở lúc tinh nghịch nhất, theo đúng nghĩa đen.",
"the-book-of-tea": "Được viết theo lối rất thơ và rất triết lý.",
}
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "books.json"
d = json.loads(p.read_text(encoding="utf-8"))
for b in d["books"]:
    if b["slug"] in Q and b.get("readers"):
        gr = next(r for r in b["readers"]["ratings"] if r["site"] == "Goodreads")
        b["readers"]["quotes"] = [{"text": Q[b["slug"]], "who": "Một độc giả", "site": "Goodreads", "url": gr["url"]}]
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(sum(1 for b in d["books"] if b.get("readers", {}).get("quotes")))
