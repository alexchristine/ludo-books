"""Thêm lô tư liệu đầu tiên (bài viết, bài báo, video, bài nói) cho Ludo Lab. Mọi đường dẫn đã kiểm tra ngày 13/12/2026."""
import json, pathlib
C = dict(license="Bản quyền thuộc tác giả", license_url="", level="C", translatable=False, files=[], exceptions="", lang="en")
R = [
 dict(slug="interesting-decisions", kind="bai-noi", title="Interesting Decisions", authors=["Sid Meier"], year="2012", venue="GDC 2012", shelf="thiet-ke",
      source_name="GDC Vault (xem miễn phí)", source_url="https://gdcvault.com/play/1015756/Interesting",
      note="Người làm Civilization tự mổ xẻ câu nói nổi tiếng của mình: game là một chuỗi quyết định thú vị. Quyết định nào là thú vị, và làm sao để có nhiều quyết định như thế."),
 dict(slug="juice-it-or-lose-it", kind="bai-noi", title="Juice It or Lose It", authors=["Martin Jonasson", "Petri Purho"], year="2012", duration="khoảng 15 phút", shelf="thiet-ke",
      source_name="YouTube", source_url="https://www.youtube.com/watch?v=Fy0aCDmgnxg",
      note="Hai nhà làm game indie biến một bản Breakout nhạt nhẽo thành trò chơi sống động chỉ bằng những phản hồi nhỏ: âm thanh, chuyển động, rung màn hình. Bài học trực quan nhất về \"juice\"."),
 dict(slug="the-art-of-screenshake", kind="bai-noi", title="The Art of Screenshake", authors=["Jan Willem Nijman"], year="2013", venue="INDIGO 2013", duration="khoảng 40 phút", shelf="thiet-ke",
      source_name="YouTube", source_url="https://www.youtube.com/watch?v=AJdEqssNZ-U",
      note="Đồng sáng lập Vlambeer thêm lần lượt hàng chục chỉnh sửa nhỏ vào một game bắn súng đơn giản để cho thấy cảm giác tay (game feel) được làm nên từ đâu. Xem cùng cuốn Game Feel."),
 dict(slug="inventing-on-principle", kind="bai-noi", title="Inventing on Principle", authors=["Bret Victor"], year="2012", venue="CUSEC 2012", duration="khoảng 54 phút", shelf="lien-nganh",
      source_name="Vimeo", source_url="https://vimeo.com/36579366",
      note="Về công cụ sáng tạo cho phép người làm thấy ngay kết quả việc mình làm, và rộng hơn: sống và làm nghề theo một nguyên tắc. Một bài nói thường được giới làm game, lập trình và thiết kế giới thiệu cho nhau."),
 dict(slug="origins-of-pattern-theory", kind="bai-noi", title="The Origins of Pattern Theory, the Future of the Theory, and the Generation of a Living World", authors=["Christopher Alexander"], year="1996", venue="OOPSLA 1996", shelf="lien-nganh",
      source_name="patternlanguage.com (bản ghi lời)", source_url="https://www.patternlanguage.com/archive/ieee.html",
      links=[{"label": "Video bài nói (YouTube)", "url": "https://www.youtube.com/watch?v=98LdFA-_zfA"}],
      note="Tác giả A Pattern Language nói với giới lập trình về con đường từ mẫu hình kiến trúc tới phần mềm, và trách nhiệm tạo ra một thế giới sống động. Đọc cùng The Timeless Way of Building."),
 dict(slug="mda-framework", kind="bai-bao", title="MDA: A Formal Approach to Game Design and Game Research", authors=["Robin Hunicke", "Marc LeBlanc", "Robert Zubek"], year="2004", venue="Hội thảo AAAI về game AI, 2004", shelf="nghien-cuu",
      source_name="Trang của Robin Hunicke (PDF)", source_url="https://users.cs.northwestern.edu/~hunicke/MDA.pdf",
      note="Bài báo ngắn đặt ra khung Cơ chế, Động lực, Thẩm mỹ, với 8 loại niềm vui. Một trong những khung tư duy được dạy nhiều nhất trong thiết kế game."),
 dict(slug="players-who-suit-muds", kind="bai-bao", title="Hearts, Clubs, Diamonds, Spades: Players Who Suit MUDs", authors=["Richard Bartle"], year="1996", venue="Journal of MUD Research", shelf="nghien-cuu",
      source_name="Trang của Richard Bartle", source_url="https://mud.co.uk/richard/hcds.htm",
      note="Nguồn gốc của bốn kiểu người chơi Achiever, Explorer, Socializer, Killer, rút ra từ quan sát game nhập vai trực tuyến MUD."),
 dict(slug="flow-in-games", kind="bai-bao", title="Flow in Games", authors=["Jenova Chen"], year="2006", venue="Luận văn MFA, Đại học Nam California", shelf="nghien-cuu",
      source_name="jenovachen.com", source_url="https://www.jenovachen.com/flowingames/thesis.htm",
      note="Luận văn của tác giả Journey về trạng thái dòng chảy và cách để người chơi tự điều chỉnh độ khó, đi kèm game flOw."),
 dict(slug="formal-abstract-design-tools", kind="bai-viet", title="Formal Abstract Design Tools", authors=["Doug Church"], year="1999", venue="Game Developer", shelf="thiet-ke",
      source_name="Game Developer", source_url="https://www.gamedeveloper.com/design/formal-abstract-design-tools",
      note="Lời kêu gọi ngành game xây một vốn từ thiết kế chung, với các khái niệm chủ đích, hệ quả có thể nhận biết và câu chuyện. Khoá Game Design Concepts dùng bài này ở Level 3."),
 dict(slug="the-chemistry-of-game-design", kind="bai-viet", title="The Chemistry of Game Design", authors=["Daniel Cook"], year="2007", venue="Gamasutra", shelf="thiet-ke",
      source_name="Game Developer", source_url="https://www.gamedeveloper.com/design/the-chemistry-of-game-design",
      note="Nhìn game như chuỗi kỹ năng người chơi học dần, và đề xuất một cách làm thiết kế có hệ thống hơn, bớt \"giả kim\"."),
 dict(slug="ludonarrative-dissonance", kind="bai-viet", title="Ludonarrative Dissonance in Bioshock", authors=["Clint Hocking"], year="2007", venue="Blog Click Nothing", shelf="nghien-cuu",
      source_name="Click Nothing", source_url="https://www.clicknothing.com/click_nothing/2007/10/ludonarrative-d.html",
      note="Bài blog đặt ra thuật ngữ \"ludonarrative dissonance\": khi điều game bắt ta làm mâu thuẫn với điều câu chuyện muốn nói."),
 dict(slug="makers-schedule-managers-schedule", kind="bai-viet", title="Maker's Schedule, Manager's Schedule", authors=["Paul Graham"], year="2009", shelf="lien-nganh",
      source_name="paulgraham.com", source_url="http://www.paulgraham.com/makersschedule.html",
      note="Bài luận ngắn về hai cách dùng thời gian: theo nửa ngày của người làm ra sản phẩm và theo giờ của người quản lý. Hữu ích cho mọi đội làm game."),
 dict(slug="super-mario-3d-world-4-step-level-design", kind="video", title="Super Mario 3D World's 4 Step Level Design", authors=["Mark Brown (Game Maker's Toolkit)"], year="2015", duration="khoảng 12 phút", shelf="thiet-ke",
      source_name="YouTube", source_url="https://www.youtube.com/watch?v=dBmIkEvEBtA",
      note="Video essay về cách Nintendo dựng mỗi màn chơi quanh một ý tưởng: giới thiệu, phát triển, bất ngờ, kết. Một bài nhập môn level design gọn và rõ."),
]
p = pathlib.Path(__file__).resolve().parents[1] / "data/books.json"
d = json.loads(p.read_text(encoding="utf-8"))
have = {b["slug"] for b in d["books"]}
for r in R:
    if r["slug"] in have: continue
    d["books"].append({**C, **r})
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(d["books"]))
