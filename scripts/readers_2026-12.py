"""Thêm phần "Độc giả nói gì?" (trường readers) vào data/books.json.
Nguồn: trang Goodreads của từng sách (điểm, số lượt chấm, nhận xét tiêu biểu), xem ngày 13/12/2026.
Nhận xét được tóm tắt và diễn đạt lại bằng tiếng Việt, không trích nguyên văn."""
import json, pathlib

GR = "https://www.goodreads.com/book/show/"
CHECKED = "13/12/2026"

def gr(id_, value, count):
    return {"site": "Goodreads", "value": f"{value}/5", "count": f"{count:,} lượt chấm".replace(",", "."), "url": GR + id_}

R = {
"the-timeless-way-of-building": ([
  "Nhiều người đọc coi đây là một cuốn sách triết học hơn là sách kiến trúc: nó nói về vẻ đẹp, sự khiêm nhường và cảm giác \"sống động\" của nơi chốn. Không ít người kể rằng họ xúc động khi đọc, và đọc lại nhiều lần. Cách trình bày cho phép đọc lướt qua các đoạn in đậm cũng được khen.",
  "Phần chê thường nhắm vào văn phong lặp, giọng gần như tôn giáo và cảm giác hoài cổ về một quá khứ lý tưởng hoá. Vài người thấy ý tưởng đẹp nhưng khó áp dụng ngay."],
  [gr("106728.The_Timeless_Way_of_Building", "4,36", 2783)]),
"a-pattern-language": ([
  "Độc giả dùng cuốn này như một cuốn sách tra cứu để đọc dần, nhất là khi tự thiết kế hay sửa nhà. Nhiều người nói nó khiến họ bắt đầu quan tâm đến kiến trúc, và khen cách mỗi mẫu được nối với các mẫu khác.",
  "Điểm trừ hay gặp: nội dung đã cũ và thiên về bối cảnh Bắc Mỹ, một số mẫu mang tính áp đặt, và người mong đợi một cuốn xã hội học dễ đọc có thể thấy hụt hẫng."],
  [gr("79766.A_Pattern_Language", "4,42", 5622)]),
"rules-of-play": ([
  "Người làm game và giảng dạy đánh giá cao độ bao quát: sách lấy ý từ lý thuyết hệ thống, điều khiển học, xác suất để dựng một nền lý thuyết riêng cho thiết kế game. Nhiều người đọc lại khi quay về làm thiết kế và vẫn thấy hữu ích.",
  "Những người không thích thấy sách khô, quá hàn lâm và dài. Một số cho rằng sách nói về trò chơi nói chung nhiều hơn là về game điện tử. Có người nhắc rằng đây là giáo trình, không phải sách đọc giải trí cho game thủ."],
  [gr("176698.Rules_of_Play", "3,99", 1034)]),
"a-theory-of-fun-for-game-design": ([
  "Người mới bắt đầu thích giọng văn thoải mái, ngắn gọn và các hình minh hoạ; ý chính về \"vui là học, là nhận ra quy luật\" được nhiều người nhớ.",
  "Độc giả có kinh nghiệm chê sách mỏng ý, ít chiều sâu cả về học thuật lẫn thực hành, và một số ví dụ đã cũ. Điểm trung bình thấp hơn các sách kinh điển khác cùng kệ."],
  [gr("23384858-a-theory-of-fun-for-game-design", "3,89", 3566)]),
"the-art-of-game-design": ([
  "Đa số khen đây là sách nhập môn đầy đủ nhất: các \"lăng kính\" giúp nhìn một game từ nhiều phía, từ cơ chế, câu chuyện, không gian đến làm việc nhóm và playtest. Nhiều người dùng nó như giáo trình tự học cả một học kỳ.",
  "Phần chê gồm một số đoạn bị cho là khái quát hoá về giới tính, vài lời khuyên hiển nhiên, và độ dài. Người đã có nhiều kinh nghiệm có thể thấy ít điều thật sự mới."],
  [gr("3396933-the-art-of-game-design", "4,38", 3523),
   {"site": "Game Developer: bài điểm sách của Daniel Cook", "url": "https://www.gamedeveloper.com/design/book-review-the-art-of-game-design"},
   {"site": "Liz England: bài điểm sách", "url": "https://lizengland.com/blog/2014/12/review-the-art-of-game-design-by-jesse-schell/"}]),
"advanced-game-design": ([
  "Độc giả đánh giá cao phần mở đầu về tư duy hệ thống: cách nhìn game như các vòng lặp và tương tác, và cảnh báo về lối nghĩ giản lược. Có người coi đó là tài liệu hay về tư duy hệ thống nói chung.",
  "Điểm trừ: nửa sau bị cho là dàn trải, có lỗi và ví dụ chưa chín, chưa thật sự \"nâng cao\"; vài chương dựa nhiều vào sách của Adams và Dormans."],
  [gr("35135766-advanced-game-design", "4,24", 98)]),
"game-feel": ([
  "Người đọc thấy sách mở ra một chủ đề ít ai viết: vì sao điều khiển trong game có cảm giác \"nặng\", \"bồng bềnh\" hay \"chặt\", và cách tạo ra cảm giác đó. Nhiều người coi gần như là sách bắt buộc nếu làm về điều khiển và phản hồi.",
  "Lời chê hay gặp là sách lặp ý, dài hơn cần thiết và đọc giống một luận văn khảo sát."],
  [gr("3385050-game-feel", "3,9", 395)]),
"homo-ludens": ([
  "Độc giả nói sách khó nhưng đáng: lập luận rằng chơi có trước văn hoá và thấm vào luật pháp, chiến tranh, nghệ thuật, triết học. Sự say mê của tác giả lôi cuốn người đọc.",
  "Nhiều người cần thời gian vì sách dày đặc dẫn chứng lịch sử và ngôn ngữ học; một số thấy tác giả tìm \"chơi\" ở khắp mọi nơi."],
  [gr("233221.Homo_Ludens", "3,98", 3210)]),
"man-play-and-games": ([
  "Cách chia trò chơi thành bốn loại (thi đấu, may rủi, nhập vai, chóng mặt) và trục từ chơi tự do đến chơi có luật được nhiều người thấy hấp dẫn và vẫn dùng được. Sách hay được đọc sau Homo Ludens như phần mở rộng và phản biện.",
  "Một số độc giả thấy đoạn sau khô, và cách phân loại không bao quát hết mọi trò chơi."],
  [gr("338339.Man_Play_and_Games", "3,86", 578)]),
"understanding-comics": ([
  "Rất được yêu thích: một cuốn truyện tranh giải thích truyện tranh, mà theo nhiều người thực chất là sách về nghệ thuật và cách con người đọc hình. Người làm game hay mượn các ý về khoảng trống giữa khung hình và mức độ trừu tượng của nhân vật.",
  "Vài người thấy giọng văn đôi lúc tự đắc, hoặc mong sách đi sâu hơn vào kỹ thuật vẽ."],
  [gr("102920.Understanding_Comics", "4", 137391)]),
"the-craftsman": ([
  "Người đọc thích ý chính: làm tốt một việc vì chính nó là một nhu cầu cơ bản của con người, và tay với đầu gắn với nhau. Nhiều ví dụ lịch sử, từ thợ thủ công đến lập trình viên mã nguồn mở.",
  "Lời chê gồm lập luận dàn trải, đôi chỗ thiếu chặt chẽ về khoa học, và cảm giác sách là phần đầu của một dự án lớn hơn."],
  [gr("1931426.The_Craftsman", "3,84", 2099)]),
"the-aesthetic-of-play": ([
  "Độc giả bất ngờ vì đây là một công trình nghiêm túc mà dễ áp dụng: khung lý thuyết về \"chơi\" dùng được cho cả game, truyện, kịch và âm nhạc. Một số gọi đây là sách thiết kế game hay nhất họ từng đọc.",
  "Số lượt đánh giá còn ít; người tìm hướng dẫn thực hành cụ thể có thể thấy sách thiên lý thuyết."],
  [gr("23461342-the-aesthetic-of-play", "4,24", 80)]),
"situational-game-design": ([
  "Người làm thiết kế level và hệ thống khen cách tiếp cận từ trên xuống: bắt đầu từ tình huống mà người chơi sẽ gặp và quyết định họ phải đưa ra, thay vì từ cơ chế. Có người nói cuối cùng đã có một cuốn để giới thiệu cho đồng nghiệp.",
  "Sách còn ít đánh giá công khai, chủ yếu từ người trong nghề."],
  [gr("34759584-situational-game-design", "4,45", 41)]),
"the-well-read-game": ([
  "Sách ra năm 2025 nên chưa có nhiều nhận xét công khai; điểm Goodreads ban đầu cao nhưng mới dựa trên vài lượt chấm. Ludo Books sẽ cập nhật khi có thêm đánh giá."],
  [gr("215363452-the-well-read-game", "4,55", 11)]),
"games-agency-as-art": ([
  "Một trong những cuốn được khen nhiều nhất trên kệ: độc giả nói nó cho họ một ngôn ngữ mới để nghĩ về game như nghệ thuật của hành động, về động lực và sự tự chủ. Văn phong triết học mà dễ đọc, cấu trúc rõ.",
  "Một số người thấy phần sau về nguy cơ của việc \"game hoá\" đời sống chưa thuyết phục bằng phần đầu."],
  [gr("48765399-games", "4,16", 484)]),
"characteristics-of-games": ([
  "Độc giả khen sách dễ đọc mà sâu, đặt tên rõ ràng cho các đặc điểm của trò chơi như lượng thông tin, may rủi, số người chơi, độ dài ván. Rất có ích để cả nhóm dùng chung thuật ngữ.",
  "Có người thấy sách mô tả nhiều hơn khám phá, và mong có thêm ví dụ về game điện tử."],
  [gr("13183103-characteristics-of-games", "4,1", 256)]),
"the-grasshopper": ([
  "Người đọc thích lối đối thoại kiểu Socrates và định nghĩa nổi tiếng về chơi game như nỗ lực tự nguyện vượt qua những trở ngại không cần thiết. Sách ngắn, dí dỏm, gây tranh luận.",
  "Lối lập luận triết học chặt và nhiều phản biện chéo có thể làm người mới thấy mệt."],
  [gr("803547.The_Grasshopper", "4,07", 642)]),
"play-matters": ([
  "Độc giả thấy ý tưởng về chơi như một cách hiện diện trong thế giới là thú vị, sách gọn và dễ mang theo.",
  "Điểm thấp chủ yếu vì trải nghiệm đọc: chú thích rất nhiều, lập luận bị cho là thiếu hệ thống, và cách thấy \"chơi\" ở khắp nơi."],
  [gr("22104573-play-matters", "3,57", 276)]),
"the-nature-of-code": ([
  "Được yêu thích vì giải thích mô phỏng tự nhiên (lực, hạt, bầy đàn, tự động hoá tế bào) bằng code đơn giản và đẹp. Hợp cho người học lập trình, vật lý, toán hay nghệ thuật.",
  "Sách dài, nhiều người đọc theo từng phần chứ không đọc liền một mạch."],
  [gr("16123828-the-nature-of-code", "4,57", 513)]),
"game-programming-patterns": ([
  "Rất được khen: giải thích rõ khi nào nên và không nên dùng từng mẫu thiết kế, viết có cá tính và dí dỏm. Người tự học lập trình thấy đặc biệt hữu ích.",
  "Giá trị tuỳ vào việc bạn có làm lập trình hướng đối tượng nhiều không; hữu ích nhất với người viết C++."],
  [gr("15499449-game-programming-patterns", "4,48", 1632)]),
"artificial-intelligence-and-games": ([
  "Sách giáo khoa chuyên sâu nên có ít nhận xét công khai trên Goodreads; điểm trung bình khá nhưng số lượt chấm nhỏ."],
  [gr("38847744-artificial-intelligence-and-games", "4,04", 26)]),
"making-games-with-python-and-pygame": ([
  "Người mới thấy sách dễ hiểu và giải thích tốt các phần cơ bản của Pygame qua từng game hoàn chỉnh.",
  "Lời chê: tổ chức chưa gọn, không dùng lập trình hướng đối tượng, nên học vài chương rồi tự làm dự án sẽ hiệu quả hơn."],
  [gr("14425801-making-games-with-python-pygame", "3,94", 120)]),
"invent-your-own-computer-games-with-python": ([
  "Được khen là cách học lập trình nhẹ nhàng, nhất là cho trẻ em và người sợ toán: mỗi chương là một game nhỏ kèm vài khái niệm mới.",
  "Người đã biết lập trình thấy các \"game\" quá đơn giản."],
  [gr("8437138-invent-your-own-computer-games-with-python", "4,15", 253)]),
"little-wars": ([
  "Độc giả trân trọng sách như tổ tiên của wargame và game nhập vai bàn cờ, từ Warhammer đến D&D. Đọc vui vì giọng văn của Wells và câu chuyện về việc chơi lính đồ chơi trên sàn nhà.",
  "Bản chất là một bộ luật chơi, nên ai mong đọc văn chương có thể thấy khô."],
  [gr("378977.Little_Wars", "3,63", 355)]),
"floor-games": ([
  "Sách ngắn, vui, cho thấy Wells chơi dựng thế giới cùng các con bằng khối gỗ, đồ chơi và đồ vật trong nhà. Nhiều người thấy đây là lời bênh vực sớm cho trò chơi sáng tạo tự do.",
  "Vì rất ngắn và mô tả những trò quen thuộc, một số người thấy ít điều mới."],
  [gr("29967.Floor_Games", "3,37", 102)]),
"the-game-of-logic": ([
  "Độc giả thích giọng văn hóm hỉnh của Lewis Carroll và cách biến logic thành một trò chơi có bàn và quân.",
  "Lưu ý của nhiều người: bản điện tử kém thường làm mất bàn chơi; nên đọc bản có đủ hình, như bản trên Project Gutenberg mà Ludo Books dùng."],
  [gr("49585824-the-game-of-logic-by-lewis-carroll", "3,57", 577)]),
"flatland": ([
  "Được đọc như vừa là truyện khoa học viễn tưởng về chiều không gian, vừa là châm biếm xã hội thời Victoria. Nhiều người nói nó làm đầu óc \"bị bẻ cong\" theo cách thú vị.",
  "Phần châm biếm về giai cấp và phụ nữ có thể gây khó chịu nếu không đặt vào bối cảnh năm 1884."],
  [gr("433567.Flatland", "3,81", 81770)]),
"the-book-of-tea": ([
  "Độc giả yêu văn phong thơ và triết lý: từ chén trà đến mỹ học Nhật Bản, Thiền và sự trân trọng cái chưa hoàn hảo.",
  "Một số người mong nhiều kiến thức về trà hơn là triết lý."],
  [gr("904538.The_Book_of_Tea", "3,85", 19120)]),
"hopes-and-fears-for-art": ([
  "Người đọc thấy lập luận của Morris về nghệ thuật, lao động và công bằng xã hội vẫn còn thời sự. Có nhiều câu đáng ghi nhớ.",
  "Văn diễn thuyết thế kỷ 19 khá chậm; vài người thích các bài đầu hơn các bài sau."],
  [gr("124873328-hopes-and-fears-for-art-by-william-morris-1901-leather-bound", "3,77", 35)]),
"aesthetical-essays": ([
  "Ít nhận xét công khai; người đọc thấy ý tưởng của Schiller về \"xung lực chơi\" nối lý trí và cảm xúc rất đáng đọc nhưng đòi hỏi đọc chậm và phân tích kỹ."],
  [gr("1788297.Aesthetical_and_Philosophical_Essays", "4", 33)]),
"ludotopia": ([
  "Sách tập hợp bài nghiên cứu nên ít nhận xét công khai; người đọc ghi nhận đây là nguồn tham khảo tốt về không gian trong game."],
  [gr("49075195-ludotopia", "4,5", 4)]),
"open-design-now": ([
  "Độc giả thấy đây là tuyển tập hữu ích về thiết kế mở, với nhiều định nghĩa, thách thức và công cụ, chủ yếu từ giới thiết kế công nghiệp Hà Lan."],
  [gr("11459196-open-design-now", "3,96", 46)]),
}

p = pathlib.Path(__file__).resolve().parents[1] / "data" / "books.json"
d = json.loads(p.read_text(encoding="utf-8"))
n = 0
for b in d["books"]:
    if b["slug"] in R:
        summ, rat = R[b["slug"]]
        b["readers"] = {"summary": summ, "ratings": rat, "checked": CHECKED}
        n += 1
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(n, "books updated; missing:", [b["slug"] for b in d["books"] if "readers" not in b])
