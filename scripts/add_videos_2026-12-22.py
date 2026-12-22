"""Thêm video từ vutrihung.com (mục Video) và loạt bài Pixel Art ngày 22/12/2026; chuyển The Compass thành loạt.
Video dẫn về bản gốc trên kênh của tác giả. Phụ đề tiếng Việt: trên video gốc (cc_vi) hoặc bản có phụ đề trên vutrihung.com (vi_sub)."""
import json, pathlib, re, importlib.util
R = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("tt", R / "scripts/add_videos_2026-12-22_tomtat.py"); tt = importlib.util.module_from_spec(spec); spec.loader.exec_module(tt)
SUM = tt.SUM
VTH = "https://www.vutrihung.com/blog/"
C = dict(license="Bản quyền thuộc tác giả", license_url="", level="C", translatable=False, files=[], exceptions="", lang="en", source_name="YouTube")

def mins(s):
    m = round(int(s) / 60)
    return f"khoảng {m} phút" if m < 60 else f"khoảng {m // 60} giờ {m % 60:02d} phút".replace(" 00 phút", "")

def yt(slug, vid, title, authors, year, secs, shelf, note, vi_title=None, cc=None, vsub=None, kind="video", venue=None, post=None):
    b = dict(C, slug=slug, kind=kind, title=title, authors=authors, year=year, duration=mins(secs), shelf=shelf,
             source_url=f"https://www.youtube.com/watch?v={vid}", thumb={"url": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", "source_name": "YouTube", "source_url": f"https://www.youtube.com/watch?v={vid}"},
             note=note)
    if venue: b["venue"] = venue
    if vi_title: b["vi_title"] = vi_title
    if cc is not None:
        b["cc_vi"] = True
        b["cc_note"] = "Phụ đề tiếng Việt có sẵn trên video gốc" + (f", do {cc} dịch." if cc else ".")
    if vsub: b["vi_sub"] = vsub
    if post and not vsub: b["links"] = [{"label": "Bài giới thiệu tiếng Việt trên vutrihung.com", "url": VTH + post + "/"}]
    if SUM.get(vid): b["summary"] = {"youtube": vid, "text": SUM[vid]}
    return b

GMTK = ["Mark Brown (Game Maker's Toolkit)"]
NEW = [
 yt("designing-for-disability-colourblindness", "xrqdU4cZaLw", "Making Games Better for Gamers with Colourblindness & Low Vision", GMTK, "2018", 836, "thiet-ke",
    "Một tập trong loạt Designing for Disability: cách làm game dễ chơi hơn với người mù màu và người thị lực kém, từ bảng màu, ký hiệu tới cỡ chữ, độ tương phản và âm thanh.",
    vi_title="Thiết kế phục vụ khiếm khuyết: mù màu và thị lực kém", cc="Hùng Vũ"),
 yt("i-drove-my-childhood-racing-game", "juRkaqkDfCM", "I Drove My Childhood Favorite Racing Game In Real Life", ["Tom Scott"], "2019", 223, "nghien-cuu",
    "Tom Scott tới Vancouver để lái lại đường đua trong bản demo Need for Speed II mà anh chơi thuộc lòng thời nhỏ, và ngẫm về sức sống của những thế giới game ít đa giác trong ký ức người chơi.",
    post="toi-da-tro-ve-tuoi-tho-voi-tua-game-dua-xe-ua-thich-cua-minh"),
 yt("mechanics-and-character-design", "Vopm0YjjQcE", "Mechanics & Character Design: How Mario & Dark Souls Communicate Characters", ["Design Doc"], "2016", 420, "thiet-ke",
    "Qua kẻ địch trong Super Mario Bros. và Dark Souls, video cho thấy hình dáng, trang bị và hoạt ảnh của nhân vật dạy người chơi cơ chế mà không cần một dòng chữ.",
    vi_title="Thiết kế nhân vật và cơ chế game", vsub={"url": VTH + "thiet-ke-nhan-vat-co-che-game/", "by": "Hieu Pham Trung"}),
 yt("the-design-of-ftl-and-into-the-breach", "BT-qkoaeGrw", "The Design of FTL & Into The Breach", ["Noclip"], "2019", 924, "thiet-ke",
    "Hai nhà sáng lập Subset Games kể cách họ làm FTL và Into the Breach: lược bỏ quy ước để lối chơi xoay quanh quyết định, và lật game chiến thuật thành bài toán phòng thủ với đòn địch báo trước.",
    vi_title="Thiết kế của FTL và Into the Breach", vsub={"url": VTH + "thiet-ke-cua-ftl-into-the-breach/"}),
 yt("consumable-items", "OEzx_wtcHAo", "Consumable Items (and why I barely use them)", ["Razbuten"], "2019", 620, "thiet-ke",
    "Vì sao người chơi tích trữ vật phẩm tiêu hao đến hết game mà không dùng, và thiết kế độ khó, cốt truyện, độ khan hiếm có thể thay đổi thói quen đó ra sao.",
    vi_title="Vì sao người chơi lại không dùng vật phẩm tiêu hao?", vsub={"url": VTH + "vi-sao-nguoi-choi-lai-khong-dung-vat-pham-tieu-hao/"}),
 yt("ludonarrative-dissonance-folding-ideas", "04zaTjuV60A", "Ludonarrative Dissonance", ["Dan Olson (Folding Ideas)"], "2017", 431, "nghien-cuu",
    "Dan Olson bảo vệ khái niệm \"mâu thuẫn giữa kể chuyện và gameplay\" như một công cụ phê bình, từ bài viết gốc của Clint Hocking về BioShock đến phép so sánh với điện ảnh.",
    vi_title="Ludonarrative Dissonance: mâu thuẫn giữa kể chuyện và gameplay", vsub={"url": VTH + "ludonarrative-dissonance-mau-thuan-giua-ke-chuyen-va-gameplay/"}),
 yt("i-hate-fast-travel", "ySLXfC7XAdU", "I Hate Fast Travel", ["Razbuten"], "2016", 416, "thiet-ke",
    "Dịch chuyển nhanh biến thế giới mở thành menu lối tắt. Razbuten phân tích vì sao việc tự đi lại hay nhàm, và đề xuất cách thiết kế hành trình cùng những luật dịch chuyển chặt hơn.",
    vi_title="Vì sao tôi ghét dịch chuyển nhanh", vsub={"url": VTH + "vi-sao-toi-ghet-dich-chuyen-nhanh/"}),
 yt("how-we-fit-an-nes-game-into-40-kilobytes", "ZWQ0591PAxM", "How we fit an NES game into 40 Kilobytes", ["Morphcat Games"], "2018", 724, "lap-trinh",
    "Đội làm Micro Mages kể cách nhét cả một game platformer bốn người chơi vào băng NES 40 KB: chia bộ nhớ, tối ưu sprite, nén màn chơi bằng meta tile và lật gương.",
    vi_title="Cách Morphcat Games cho vừa Micro Mages vào băng NES 40 KB", vsub={"url": VTH + "cach-morphcat-games-cho-vua-micro-mages-vao-bang-nes-voi-40kb/", "by": "Lê Hồng Phúc"}),
 yt("can-game-design-teach-us-how-the-world-works", "QjMaL_XitXs", "Can game design teach us how the world works?", ["Colleen Macklin"], "2016", 124, "nghien-cuu",
    "Colleen Macklin (Trường Thiết kế Parsons) nói ngắn gọn về game như những hệ thống thu nhỏ giúp ta hiểu các vấn đề lớn của thế giới, và về thất bại như một cách học.",
    vi_title="Thiết kế game có giúp ta hiểu thế giới?", vsub={"url": VTH + "thiet-ke-game-co-giup-ta-hieu-the-gioi/"}, venue="The New School"),
 yt("how-pyre-sings-your-story", "dYkWpMzKhHM", "How Pyre Sings Your Story", ["Game Score Fanfare"], "2017", 739, "thiet-ke",
    "Âm nhạc của Darren Korb trong Pyre thay đổi theo từng nhân vật, từng trận đấu và từng lựa chọn, đến mức bài hát cuối game kể lại chính hành trình của người chơi.",
    vi_title="Cách Pyre kể câu chuyện của bạn bằng âm nhạc", vsub={"url": VTH + "cach-pyre-ke-cau-chuyen-cua-ban-bang-am-nhac/"}),
 yt("finding-the-fun-in-fps-campaigns", "-Bx5t0baXhc", "Finding the Fun in FPS Campaigns", GMTK, "2017", 709, "thiet-ke",
    "Doom (2016) và Titanfall 2 làm mới phần chơi đơn của game bắn súng ra sao: bỏ những cơ chế làm chậm nhịp, luân phiên các kiểu lối chơi và liên tục đưa ra cái mới.",
    vi_title="Tìm kiếm niềm vui trong phần chơi đơn của game FPS", vsub={"url": VTH + "tim-kiem-niem-vui-trong-phan-choi-don-cua-game-fps/"}),
 yt("how-games-do-health", "4AEKbBF3URE", "How Games Do Health", GMTK, "2016", 457, "thiet-ke",
    "Từ thanh máu cổ điển, máu tự hồi đến hộp cứu thương và các hệ thống lai: mỗi cách cho người chơi hồi máu thay đổi lối chơi và nhịp độ ra sao.",
    vi_title="Hồi phục trong game hoạt động như thế nào?", vsub={"url": VTH + "hoi-phuc-trong-game-hoat-dong-nhu-the-nao/", "by": "Kim Hưng"}),
 yt("how-to-keep-players-engaged", "hbzGO_Qonu0", "How to Keep Players Engaged (Without Being Evil)", GMTK, "2018", 646, "thiet-ke",
    "Giữ chân người chơi mà không cần chiêu gây nghiện: nhịp độ, cái mới, bí ẩn, mục tiêu và thử thách vừa sức.",
    vi_title="Làm thế nào để hấp dẫn người chơi (mà không làm điều xấu)", cc="Kim Hưng"),
 yt("the-year-stealth-games-got-serious", "Iz-XTR3pwrE", "The Year Stealth Games Got Serious", GMTK, "2019", 731, "thiet-ke",
    "Năm 1998, Tenchu, Metal Gear Solid và Thief ra mắt trong vòng ba tháng và đặt nền cho game hành động lén lút hiện đại. Video mổ xẻ vòng lặp lén lút chung và đóng góp riêng của từng game.",
    vi_title="Năm thăng hoa của thể loại hành động lén lút", cc="Kim Hưng"),
 yt("what-makes-a-good-combat-system", "8X4fx-YncqA", "What Makes a Good Combat System?", GMTK, "2018", 1045, "thiet-ke",
    "Những lựa chọn cốt lõi của một hệ thống cận chiến: các pha của đòn đánh, huỷ hoạt ảnh, tầm đánh, phòng thủ, thiết kế kẻ địch và cảm giác lực đánh.",
    vi_title="Điều gì tạo nên một hệ thống chiến đấu tốt?", cc="Kim Hưng"),
 yt("the-magic-of-the-first-legend-of-zelda", "KHbQ6ti5BQ0", "The Magic of the First Legend of Zelda", GMTK, "2017", 794, "thiet-ke",
    "The Legend of Zelda (1986) tạo cảm giác tự do và bí ẩn bằng cách dẫn dắt nhẹ tay: thả người chơi vào thế giới gần như không chỉ dẫn, rồi để manh mối, bí mật và bạn bè làm phần còn lại.",
    vi_title="Phép màu của Zelda đầu tiên", cc="Kim Hưng"),
 yt("secrets-of-game-feel-and-juice", "216_5nu4aVQ", "Secrets of Game Feel and Juice", GMTK, "2015", 319, "thiet-ke",
    "Vì sao cùng là nhảy, là bắn mà game này đã tay, game kia lại nhạt: game feel và những thủ thuật \"juice\" như rung màn hình, khựng hình, phản hồi hình ảnh và âm thanh.",
    vi_title="Bí mật của cảm giác game", cc="Hùng Vũ"),
 yt("how-jonathan-blow-designs-a-puzzle", "2zK8ItePe3Y", "How Jonathan Blow Designs a Puzzle", GMTK, "2016", 514, "thiet-ke",
    "Triết lý thiết kế câu đố của tác giả Braid và The Witness: khám phá hơn là phát minh, và câu đố là cách hé lộ sự thật về vũ trụ của game.",
    vi_title="Cách Jonathan Blow thiết kế câu đố", cc="Hùng Vũ"),
 yt("the-story-of-cd-projekt", "uNZkTk5gLuo", "The Story of CD Projekt", ["Noclip"], "2017", 1776, "nghien-cuu",
    "Tập mở đầu loạt phim tài liệu về The Witcher: CD Projekt đi từ những phiên chợ trao đổi băng game ở Ba Lan sau Bức màn Sắt, qua việc bản địa hoá game, tới studio làm The Witcher.",
    vi_title="Câu chuyện của CD Projekt", cc=""),
 yt("how-cupheads-bosses-try-to-kill-you", "F8T6Ul4aHTI", "How Cuphead's Bosses (Try to) Kill You", GMTK, "2017", 618, "thiet-ke",
    "Các con trùm trong Cuphead ra đòn ra sao, và vì sao chúng khó mà vẫn công bằng: đường đạn đa dạng, đòn đánh báo trước, chồng lớp mối nguy và nhiều giai đoạn.",
    vi_title="Các con trùm Cuphead tấn công bạn thế nào?", cc="Kim Hưng"),
 yt("why-nathan-drake-doesnt-need-a-compass", "k70_jvVOcG0", "Why Nathan Drake Doesn't Need a Compass", GMTK, "2015", 496, "thiet-ke",
    "Uncharted, The Last of Us và Mirror's Edge dẫn đường người chơi bằng bố cục, ánh sáng, màu sắc và cột mốc, không cần la bàn hay điểm đánh dấu.",
    vi_title="Vì sao Nathan Drake không cần la bàn?", cc="Kim Hưng"),
 yt("shovel-knight-and-nailing-nostalgia", "rHhX5GtWNr8", "Shovel Knight and Nailing Nostalgia", GMTK, "2016", 561, "thiet-ke",
    "Shovel Knight gợi lại game NES 8-bit mà không lặp lại những điểm khó chịu của chúng: pha trộn nhiều nguồn, hiện đại hoá thiết kế và vẽ lại ký ức hơn là phần cứng.",
    vi_title="Shovel Knight và thiết kế game hoài cổ", cc="Hùng Vũ"),
 yt("the-witness-documentary", "YdSdvIRkkDY", "The Witness Documentary", ["Noclip"], "2017", 2878, "thiet-ke",
    "Phim tài liệu theo chân Jonathan Blow từ thời học lập trình trên máy tính gia đình đến sáu năm rưỡi làm The Witness, hòn đảo của những câu đố không lời.",
    vi_title="Phim tài liệu The Witness", cc=""),
 yt("downwells-dual-purpose-design", "i5C1Uj7jJCg", "Downwell's Dual Purpose Design", GMTK, "2016", 366, "thiet-ke",
    "Trong Downwell gần như mọi cơ chế đều làm hai việc cùng lúc, như đôi giày súng vừa để bắn vừa để giảm tốc rơi. Thiết kế đa dụng cho chiều sâu với rất ít thành phần.",
    vi_title="Thiết kế mục tiêu kép trong Downwell", cc="Hùng Vũ"),
]
# Bài nói livestream của Hùng (chỉ có trên Facebook)
NEW.append(dict(C, slug="video-game-de-lam-gi", kind="bai-noi", title="Livestream Talk: Video Game để làm gì?", authors=["Vũ Trí Hùng (Hùng Vũ)"], year="2018",
    lang="vi", shelf="nghien-cuu", source_name="Facebook (bài nói và ghi chú trên vutrihung.com)", source_url=VTH + "livestream-talk-video-game-de-lam-gi/",
    venue="Livestream trên Facebook, tháng 1/2018",
    note="Buổi nói chuyện trực tuyến của Hùng Vũ về câu hỏi game để làm gì: game có giá trị gì với người chơi, với người làm, và với xã hội. Bài nói bằng tiếng Việt."))

# Loạt video: Thiết kế của Dead Space (Game Maker's Toolkit, 3 phần)
DS = [("m5A0qttazXo", "The Design of Dead Space - Part 1", "Thiết kế của Dead Space, phần 1", 725, "Dead Space tạo nỗi sợ bằng hệ thống: chặt chân tay quái, tài nguyên khan hiếm, không trọng lực và âm thanh, trong thế giằng co giữa hành động và kinh dị sinh tồn."),
      ("A1x6Jy2CYNo", "The Design of Dead Space - Part 2", "Thiết kế của Dead Space, phần 2", 742, "Dead Space 2 chuyển nhịp sang tàu lượn hành động: nhanh hơn, nhiều kẻ địch hơn, Isaac có giọng nói, đổi nỗi sợ âm ỉ lấy những pha giật mình."),
      ("edcBLDNR2Ig", "The Design of Dead Space - Part 3", "Thiết kế của Dead Space, phần 3", 812, "Dead Space 3 chạy theo số đông với cơ chế nấp, chế tạo vũ khí và chơi đôi, và cái giá của việc đánh mất bản sắc kinh dị.")]
ds_parts = []
for i, (vid, t, vt, secs, note) in enumerate(DS, 1):
    ds_parts.append(yt(f"the-design-of-dead-space-{i}", vid, t, GMTK, "2017", secs, "thiet-ke", note, vi_title=vt, cc="Kim Hưng"))
dead_space = dict(C, slug="the-design-of-dead-space", kind="video", title="The Design of Dead Space", vi_title="Thiết kế của Dead Space", authors=GMTK, year="2017",
    duration="khoảng 38 phút (3 video)", shelf="thiet-ke", source_url="https://www.youtube.com/watch?v=m5A0qttazXo",
    thumb={"url": "https://i.ytimg.com/vi/m5A0qttazXo/hqdefault.jpg", "source_name": "YouTube", "source_url": "https://www.youtube.com/watch?v=m5A0qttazXo"},
    cc_vi=True, cc_note="Phụ đề tiếng Việt có sẵn trên video gốc, do Kim Hưng dịch.",
    note="Loạt ba video của Game Maker's Toolkit theo dấu series Dead Space từ kinh dị sinh tồn sang game bắn súng hành động, và những gì mất đi trên đường.",
    series={"label": "Loạt video", "parts": [p["slug"] for p in ds_parts]})

# Loạt bài Pixel Art của Hùng Vũ
PX = [("tong-quan-ve-pixel-art", "Tổng quan về Pixel Art", "2019"), ("dinh-hinh-pixel-art", "Định hình Pixel Art", "2019"),
      ("cac-ky-thuat-pixel-art-co-ban", "Các kỹ thuật Pixel Art cơ bản", "2023"), ("cac-ky-thuat-pixel-art-co-ban-mau-sac", "Các kỹ thuật Pixel Art cơ bản: màu sắc", "2023"),
      ("cac-ky-thuat-pixel-art-bo-sung-graphics-gale", "Các kỹ thuật Pixel Art bổ sung: Graphics Gale", "2023"), ("mot-cuoc-tranh-luan-ve-pixel-art", "Một cuộc tranh luận về Pixel Art", "2026")]
PXN = {"tong-quan-ve-pixel-art": "Mở đầu loạt bài: pixel art đến từ đâu, vì sao nó vẫn sống trong thời đại đồ hoạ hiện đại, và tương lai của nó.",
       "dinh-hinh-pixel-art": "Không phải thứ gì làm từ pixel cũng là pixel art: định nghĩa, cách phân biệt và những lỗi thường gặp của hoạ sĩ mới.",
       "cac-ky-thuat-pixel-art-co-ban": "Các kỹ thuật nền tảng mà hoạ sĩ pixel art tập sự cần nắm: nét, khối, khử răng cưa và những thói quen nên tránh.",
       "cac-ky-thuat-pixel-art-co-ban-mau-sac": "Màu sắc quan trọng hơn nét trong pixel art: cách dựng bảng màu, thang màu và dùng màu để tạo khối, không gian.",
       "cac-ky-thuat-pixel-art-bo-sung-graphics-gale": "Vì sao Graphics Gale hợp với quy trình làm pixel art, và những thiết lập, mẹo dùng nên biết.",
       "mot-cuoc-tranh-luan-ve-pixel-art": "Bài đọc thêm: khi giới hạn phần cứng không còn, giới pixel art tranh luận sự thuần tuý nằm ở quá trình hay ở kết quả."}
px_parts = []
for slug, t, y in PX:
    px_parts.append(dict(C, slug=slug, kind="bai-viet", title=t, authors=["Vũ Trí Hùng (Hùng Vũ)"], year=y, lang="vi",
        shelf="lien-nganh", source_name="vutrihung.com", source_url=VTH + slug + "/", note=PXN[slug],
        thumb={"url": f"https://www.vutrihung.com/og/{slug}.jpg", "source_name": "vutrihung.com", "source_url": VTH + slug + "/"}))
pixel = dict(C, slug="loat-bai-pixel-art", kind="bai-viet", title="Loạt bài Pixel Art", authors=["Vũ Trí Hùng (Hùng Vũ)"], year="2019–2026", lang="vi",
    shelf="lien-nganh", source_name="vutrihung.com", source_url=VTH + "?topic=Pixel+Art",
    thumb={"url": "https://www.vutrihung.com/og/tong-quan-ve-pixel-art.jpg", "source_name": "vutrihung.com", "source_url": VTH + "tong-quan-ve-pixel-art/"},
    note="Loạt bài viết tiếng Việt về pixel art, từ lịch sử, định nghĩa đến kỹ thuật nét, màu và công cụ, viết bởi một người từng làm hoạ sĩ pixel art chuyên nghiệp.",
    series={"label": "Loạt bài", "parts": [p["slug"] for p in px_parts]})

# The Compass thành loạt 6 video
CP = [("85mAmP4k1Co", "1. Overall Game Design", "Phần 1: Thiết kế tổng thể", 4314, "Triết lý thiết kế, cách tạo chiều sâu từ ít luật, xử lý bản mẫu, playtest và nhịp độ của cả game."),
      ("2x8PicJ_atk", "Part 1 Q&A", "Hỏi đáp phần 1", 3728, "Matthew VanDevander cùng Jonathan Blow trả lời câu hỏi về demake, phạm vi, playtest, sinh thủ tục và câu chuyện ra đời của The Witness."),
      ("hrMHzERcmXE", "2. Puzzle Design", "Phần 2: Thiết kế câu đố", 5402, "Quy trình tạo và chắt lọc câu đố, mỗi câu một vỡ lẽ, những điều nên làm và những cái bẫy nên tránh."),
      ("b_gUunGZw6I", "Part 2 Q&A", "Hỏi đáp phần 2", 2938, "Mười lăm câu hỏi về lời khuyên cho người mới, độ phức tạp, nhiễu, đánh lạc hướng, playtest và cơ chế di chuyển."),
      ("ba8VduXpYgY", "3. Structuring and Presentation", "Phần 3: Cấu trúc và cách trình bày", 4861, "Tổ chức, gắn chủ đề, tạo nhịp và đóng khung để người chơi xây được mô hình tư duy rõ ràng."),
      ("toowvpIyJeE", "Part 3 Q&A", "Hỏi đáp phần 3", 5213, "Màn nhiều câu đố, cổng kiến thức, gợi ý, chủ đề, độ dài và những game \"tảng băng chìm\" như Tunic, Taiji.")]
cp_parts = []
for i, (vid, t, vt, secs, note) in enumerate(CP, 1):
    p = yt(f"the-compass-{i}", vid, "The Compass: " + t, ["Matthew VanDevander"], "2026", secs, "thiet-ke", note, vi_title="The Compass, " + vt[0].lower() + vt[1:])
    p["cc_vi"] = True; p.pop("cc_note", None)
    cp_parts.append(p)

p = R / "data/books.json"
d = json.loads(p.read_text(encoding="utf-8")); have = {b["slug"]: b for b in d["books"]}
cps = have["the-compass-puzzle-game-design"]
cps.pop("summary", None); cps["series"] = {"label": "Khoá học", "parts": [x["slug"] for x in cp_parts]}; cps["year"] = "2026"
cps["thumb"] = {"url": "https://i.ytimg.com/vi/85mAmP4k1Co/hqdefault.jpg", "source_name": "YouTube", "source_url": cps["source_url"]} if not cps.get("thumb") else cps["thumb"]
add = NEW + ds_parts + [dead_space] + px_parts + [pixel] + cp_parts
n = 0
for r in add:
    if r["slug"] not in have: d["books"].append(r); n += 1
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"); print("thêm", n, "mục;", len(d["books"]), "mục")

# Tác giả mới
A = R / "data/authors.json"; ad = json.loads(A.read_text(encoding="utf-8")); hv = {a["slug"] for a in ad["authors"]}
NA = [
 dict(slug="noclip", name="Noclip", aka="Danny O'Dwyer", bio="Kênh phim tài liệu về game do nhà báo người Ireland Danny O'Dwyer lập năm 2016, sống nhờ khán giả ủng hộ. Noclip làm phim về quá trình làm game, phỏng vấn trực tiếp đội ngũ phát triển.", links=[{"label": "YouTube", "url": "https://www.youtube.com/@NoclipDocs"}]),
 dict(slug="razbuten", name="Razbuten", bio="Kênh YouTube phân tích thiết kế game từ góc nhìn trải nghiệm của người chơi, nổi tiếng với các video về dịch chuyển nhanh, vật phẩm tiêu hao và loạt video quan sát người mới chơi game.", links=[{"label": "YouTube", "url": "https://www.youtube.com/@Razbuten"}]),
 dict(slug="dan-olson", name="Dan Olson", aka="Folding Ideas", names=["Dan Olson (Folding Ideas)"], bio="Nhà làm phim và nhà phê bình người Canada, làm kênh video essay Folding Ideas về điện ảnh, game và văn hoá mạng.", links=[{"label": "YouTube", "url": "https://www.youtube.com/@FoldingIdeas"}]),
 dict(slug="tom-scott", name="Tom Scott", bio="Người làm video giáo dục người Anh, nổi tiếng với các video ngắn về địa danh, ngôn ngữ, khoa học và công nghệ trên YouTube.", links=[{"label": "YouTube", "url": "https://www.youtube.com/@TomScottGo"}]),
 dict(slug="design-doc", name="Design Doc", bio="Kênh YouTube phân tích thiết kế game, tập trung vào cách các cơ chế, nhân vật và màn chơi truyền đạt ý đồ thiết kế tới người chơi."),
 dict(slug="colleen-macklin", name="Colleen Macklin", bio="Nhà thiết kế game và giáo sư thiết kế truyền thông tại Trường Thiết kế Parsons (The New School), đồng sáng lập PETLab; làm game về các vấn đề xã hội.", links=[{"label": "Wikipedia", "url": "https://en.wikipedia.org/wiki/Colleen_Macklin"}]),
 dict(slug="game-score-fanfare", name="Game Score Fanfare", bio="Kênh YouTube phân tích âm nhạc trong game: cách nhạc nền, chủ đề nhân vật và âm nhạc động phục vụ lối chơi và câu chuyện."),
 dict(slug="morphcat-games", name="Morphcat Games", bio="Studio nhỏ ở Đức làm game mới cho máy NES, tác giả Micro Mages, phát hành cả trên băng NES thật lẫn các nền tảng hiện đại."),
]
for a in NA:
    if a["slug"] not in hv: ad["authors"].append(a)
A.write_text(json.dumps(ad, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"); print(len(ad["authors"]), "tác giả")
