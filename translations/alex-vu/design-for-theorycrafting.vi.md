---
title: "Thiết kế cho theorycrafting"
author: ["Alex Vu (Hùng Vũ)"]
lang: vi
rights: "Bản quyền thuộc tác giả. Ludo Lab đăng bản dịch với sự đồng ý của tác giả."
publisher: "Ludo School · Ludo Lab"
---

*Bài viết của Alex Vu (Hùng Vũ, nhà sáng lập Ludo School), đăng lần đầu bằng tiếng Anh trên Game Developer ngày 31/10/2017: <https://www.gamedeveloper.com/design/design-for-theorycrafting>. Bản dịch tiếng Việt do Ludo School thực hiện.*

Gần đây, Danny O’Dwyer cùng đội ngũ tại Noclip đã thực hiện một loạt phim tài liệu phỏng vấn các nhà phát triển indie nổi tiếng (Derek Yu của Spelunky, Jim Crawford của Frog Fractions và Jonathan Blow của The Witness), trò chuyện về những game từng truyền cảm hứng cho họ thuở nhỏ, chia sẻ góc nhìn riêng về ý nghĩa của yếu tố bí ẩn trong game, và giải thích cách họ đan cài nó vào kết cấu thiết kế của mình. Loạt phim tài liệu này mang cái tên rất đắt: “Rediscovering Mystery”, và thực sự là một tác phẩm không thể bỏ qua.

Một nhà phát triển như From Software phải rất dũng cảm mới dám đưa vào bản Dark Souls đầu tiên những khu vực rộng lớn nhưng hoàn toàn có thể bị bỏ lỡ như Painted World of Ariamis hay Ash Lake. Và không nghi ngờ gì nữa, nỗ lực của Jonathan Blow cùng đội ngũ nhằm dựng nên một hòn đảo đầy ắp bí ẩn lẫn những món quà bất ngờ, đặt khéo léo trên ranh giới mong manh giữa kín đáo và lộ liễu, cũng hoàn toàn đáng khâm phục. Thế nhưng, bên cạnh việc là trợ thủ đắc lực mỗi khi bạn cần, Internet còn là mảnh đất đầy rẫy spoil. Người chơi lúc nào cũng bàn tán, tranh luận và hợp sức đào bới bằng sạch kể cả những bí mật ẩn giấu kỹ nhất trong game. Hệ quả thường thấy là các nhà phát triển chọn giải pháp dễ dàng và hợp lý nhất để giữ chân sự hứng thú của người chơi: tiếp tục mở rộng thế giới trong game và nhét thêm nhiều bí mật còn kín kẽ hơn nữa để họ đi tìm.

Tôi tin rằng cách làm này chắc chắn không chỉ tốn kém, mà hiệu quả cũng khá hạn chế. Không phải để hạ thấp công sức hay quyền kiểm soát trải nghiệm của các nhà phát triển, nhưng có một điều mà nhiều nhà thiết kế tôi quen có lẽ sẽ đồng tình: động lực sâu sắc, thú vị, giá trị và hiệu quả nhất trong tất cả luôn bắt nguồn từ bên trong chính tâm trí người chơi. Và biểu hiện phổ biến nhất của động lực ấy chính là theorycrafting (lý thuyết hoá lối chơi).

## Một hệ hình thiết kế kháng spoil

Theo Christopher A. Paul (2011), từ theorycraft bắt nguồn từ World of Warcraft, dùng để mô tả “quá trình tìm kiếm bộ chiến thuật tối ưu để chơi thông qua phân tích thống kê và mô hình hoá toán học.” Theo nghĩa rộng hơn, theorycrafting chỉ việc phân tích các kịch bản giả định, suy đoán những khả năng có thể xảy ra, lập các báo cáo thống kê, vạch sẵn chiến lược đối phó với tình huống bất ngờ, hay đơn giản là “xâu chuỗi các mảnh ghép lại với nhau.” Hầu hết những việc này đều diễn ra bên ngoài game, hoặc ít nhất là ngoài khuôn khổ bối cảnh mà game họ đang chơi dựng sẵn.

Nhìn vào hầu như bất kỳ game nào, bạn cũng sẽ bắt gặp một lời khuyên quen thuộc dành cho người mới: hãy chơi lượt chơi đầu tiên kiểu “mù thông tin” (blind playthrough), rồi quay lại lần hai cùng hướng dẫn chiến thuật để hoàn thành 100% trò chơi. Dù việc tránh spoil trước khi thưởng thức một cuốn sách hay hoặc một bộ phim đỉnh chẳng có gì sai, tôi vẫn cho rằng cách làm cũ để tạo chiều sâu và duy trì sự hứng thú của người chơi nay không còn đứng vững nữa. Điều gì sẽ xảy ra nếu thay vì ngăn người chơi trao đổi với nhau trên các diễn đàn, hay khuyến khích những lượt chơi mù thông tin, chúng ta thiết kế game bám sát thực tế chơi game ngày nay?

## Giảm tối đa việc cầm tay chỉ việc

Dù đây là câu thần chú quen thuộc của nhiều nhà thiết kế hiện đại và thoạt nghe có vẻ hiển nhiên, tôi vẫn muốn nhấn mạnh tầm quan trọng của nó. Hướng dẫn các thao tác điều khiển và di chuyển cơ bản thì hoàn toàn ổn, nhưng hãy thiết kế sao cho người chơi phải tự “làm bài tập về nhà” nếu muốn vượt qua những thử thách lớn hơn (chẳng hạn các mức độ khó cao hơn). Họ có thể ghi chép, tự tra cứu, thảo luận với người khác, hoặc thậm chí nghĩ ra ý tưởng và chiến thuật của riêng mình. Dark Souls có thể chỉ cho bạn cách di chuyển và tung ra các đòn đánh khác nhau, nhưng bạn sẽ không tìm thấy bất kỳ lời giải thích nào trong game về cơ chế hoạt động của chỉ số Poise, hay vì sao đôi lúc có Poise thấp hoặc bằng không lại hoá ra có lợi. Giao diện và các chức năng trong Darkest Dungeon có thể ngầm gợi ý rằng bạn nên trân quý các đơn vị lính của mình và chữa trị những sang chấn tâm lý nặng nề cho họ, nhưng bạn sẽ phải tự rút ra bài học rằng duy trì một đội quân tỉnh táo cực kỳ tốn kém, và con đường đi tới chiến thắng đòi hỏi bạn phải coi lính của mình như những con tốt có thể hy sinh.

Bản thân tôi đã dành khoảng 1.500 giờ cho bản mod Long War của game XCOM 2012 do Firaxis phát triển, và cố gắng chỉ ra chính xác điều gì đã cuốn hút tôi cùng hàng nghìn người khác — ngay cả khi nó vẫn đang trong giai đoạn phát triển — khiến tất cả chúng tôi mê mẩn đến vậy. XCOM 2012 bản gốc vốn không tệ, nhưng hầu hết mọi người đều sẽ đồng ý rằng nó không có quá nhiều thứ để níu chân người chơi suốt hàng trăm giờ. Và đó là lúc bản mod bước vào cuộc chơi. Đi ngược hoàn toàn với ý tưởng của Sid Meier tại GDC 2010 — về cơ bản là thỉnh thoảng “gian lận” có lợi cho người chơi để trớ trêu thay họ không cảm thấy mình bị lừa — Long War đã tháo bỏ từng mắt xích cuối cùng đang kìm hãm XCOM. Kết quả là trò chơi khó lên đáng kể, nhưng về lâu dài, đa số người chơi XCOM nhận thấy sự thẳng thắn và minh bạch ấy đáng giá hơn nhiều so với vài cú nâng đỡ thi thoảng.

![](img/01.png)

## Đảm bảo tính tương tác cao giữa các thành tố trong game

Điều đầu tiên nảy ra trong đầu người chơi khi họ bắt đầu nghĩ về chiến thuật là các thành tố khác nhau trong game sẽ tương tác với nhau ra sao. Và tin mừng là bạn không cần phải phơi bày rõ mồn một mạng lưới tương tác phức tạp đó. Con người vốn rất giỏi nhận diện và phân biệt các quy luật, lại còn cực kỳ thích trò chơi xâu chuỗi dữ kiện. Chuyện gì sẽ xảy ra nếu tôi kết hợp Thành tố A với Thành tố B, rồi hy sinh Thành tố C — thứ mà đứng một mình vốn rất có lợi — để hướng tới Thành tố D? Khi đã dựng được bộ bài này, liệu tôi có phải thay đổi lối đánh không? Và thay đổi thế nào? Đó là những câu hỏi người chơi sẽ tự đặt ra khi bắt tay vào theorycrafting. Hãy cố gắng nghĩ trước họ một bước, và để lại những dấu chân trên mặt đất để người chơi lần theo.

Tập Depth vs. Complexity của Extra Credits khai thác sâu hơn về chính chủ đề này.

## Khuyến khích chiến thuật micro và metagame

Nhắc lại một ý đã nêu ở trên: mức độ khó càng cao (ở đây tôi muốn nói đến mức chiều sâu mà game có thể và sẵn sàng mang lại cho người chơi), game càng cần đòi hỏi người chơi suy nghĩ vượt ra khỏi tình huống tức thời đang bày ra trước mắt và tính trước cho các khả năng trong tương lai. Người chơi không chỉ phải quan tâm tới những yếu tố và quyết định lớn, mà còn cả những chi tiết nhỏ thoạt nhìn tưởng chừng vặt vãnh nhưng lại tạo ra khác biệt trong những kịch bản cụ thể. Ví dụ, mức tăng 5% tỷ lệ đánh trúng nghe có vẻ chẳng đáng kể — giữa 80% và 85% trúng đòn đâu có chênh lệch bao nhiêu. Nhưng trong một tình huống cụ thể khi tỷ lệ đánh trúng của người chơi bị phạt giảm xuống tận 0%, mà mức cộng 5% đó lại được áp dụng sau các hiệu ứng trừ, thì nó lập tức trở thành ranh giới giữa có cơ hội và hoàn toàn vô vọng.

Để làm được điều đó, trò chơi cần buộc người chơi phải tích lũy nhiều kiến thức hơn những gì bản thân nó có thể trình bày trực tiếp bên trong (trừ phi game chọn cách liên tục phá vỡ bức tường thứ tư rồi trút từng đoạn văn dài dằng dặc lên đầu người chơi — mà nhân tiện nói luôn, đó là một ý tưởng dở tệ). Hiển nhiên, điều này đòi hỏi trò chơi phải sở hữu chiều sâu lớn hơn nhiều. Chẳng ai có nhiều thứ để tìm đọc hay bàn tán nếu game họ đang chơi là Flappy Bird cả!

Vi quản lý (micro) trong game thường bị chê là tẻ nhạt, rườm rà. Tuy nhiên, tôi tin rằng nó hoàn toàn có thể trở nên thú vị, thậm chí đầy chiều sâu, nếu người chơi nhận ra rằng:

1. Nó thực sự có ý nghĩa. Việc chỉ số SPD của bạn được tăng thêm 25% sẽ chẳng có ý nghĩa gì nếu bạn vốn đã là đơn vị di chuyển nhanh nhất trong một trận đánh theo lượt và kẻ khác không có cách nào đuổi kịp — lỗi mà rất nhiều game RPG đời cũ từng mắc phải.

2. Mọi người chơi khác đều đang làm như vậy.

3. Bản thân trò chơi được thiết kế xoay quanh thực tế là ai cũng đang làm như vậy.

Tôi từng tìm thấy niềm vui vô bờ khi thảo luận chiến thuật với những người chơi khác trong cộng đồng XCOM Long War, cũng như khi tự xoay vần đủ thứ ý tưởng và kịch bản giả định trong đầu mỗi lúc giải lao ở chỗ làm. Điều đó mang lại cho tôi cảm giác mình vẫn đang tiến bộ ngay cả khi không ngồi trước màn hình, và chính trò chơi cũng giúp tôi rèn cách suy nghĩ lẫn lên kế hoạch thật cẩn trọng, có chủ đích.

![](img/02.jpg)

## Giảm tính tuyến tính

Cũng như việc giảm cầm tay chỉ việc, dù giảm tính tuyến tính chẳng phải điều gì mới mẻ với các nhà thiết kế giàu kinh nghiệm, nó vẫn nằm trong số những phẩm chất cốt lõi của các game thiết kế cho theorycrafting. Tất nhiên, nếu mọi tình huống trong game đều được dàn dựng sẵn theo kịch bản cứng, mỗi câu đố chỉ có duy nhất một lời giải, và chẳng hành động nào của người chơi có thể tác động đáng kể tới kết cục, thì khả năng kháng spoil của trò chơi đó rõ ràng rất thấp. Chỉ cần ai đó buột miệng bảo người chơi rằng ở ngã rẽ này thử rẽ trái xem, họ sẽ không thể nào quên đi thông tin ấy được nữa! Bạn cần đảm bảo rằng các bài toán hầu như luôn có nhiều hơn một đáp án, đồng thời có một khoảng biên độ vừa đủ để giải pháp trên lý thuyết của người chơi có thể chệch hướng.

## Duy trì quyền kiểm soát đối với lối chơi

Nói vậy nhưng ở một số game, kể cả khi chúng phi tuyến tính và được thiết kế để khuyến khích theorycrafting, vẫn luôn tồn tại rủi ro người chơi tìm ra lối chơi tối ưu rồi bám riết lấy nó không rời, rốt cuộc tự phá hỏng trải nghiệm của chính mình. Soren Johnson, một trong các nhà thiết kế của Civilization, từng viết: “Chỉ cần có cơ hội, người chơi sẽ tối ưu hoá đến mức đánh mất hết cái vui của trò chơi.” (2011)

Cách hiệu quả nhất hiện nay mà chúng ta biết để xử lý vấn đề này là đưa vào các yếu tố ngẫu nhiên, hoặc trong một số bối cảnh là sinh thủ tục (procedural generation). Ý tưởng ở đây là để máy tính tạo ra môi trường hoặc kết quả một cách có hệ thống bằng thuật toán, dựa trên thao tác của người chơi kết hợp với một cú tung xúc xắc. Yếu tố ngẫu nhiên không nhất thiết là “thiết kế lười biếng”, mà đúng hơn là lớp bảo hiểm ngăn việc lối chơi tối ưu lúc nào cũng cho ra cùng một kết quả, đảm bảo không có chiến thuật nào không có điểm yếu. Hãy trao cho người chơi sự tự do để metagame và vi quản lý, nhưng đồng thời cố gắng hạn chế tối đa các chiến thuật chắc thắng. Hãy làm việc sát sao với đội ngũ kiểm thử (tester) và cả cộng đồng người chơi.

## Lời kết

Thiết kế một game đầy thử thách, có độ phức tạp cao, giàu chiều sâu, đồng thời khuyến khích việc hoạch định chiến thuật, tính toán trước các kịch bản có thể xảy ra và nghĩ ra những cách giải quyết vấn đề sáng tạo nghe qua có vẻ là nhiệm vụ khó đến mức choáng ngợp. Nhưng tôi tin đó là một lý tưởng rất đáng để theo đuổi. Nếu người chơi muốn tìm đọc trước về game khi chưa bắt đầu và có thể tự làm spoil trải nghiệm của mình, cứ để họ đọc thoả thích. Hãy thiết kế sao cho những thử thách trong game của bạn có thể hiên ngang đón nhận thực tế đó, mà vẫn khiến họ phải chật vật xoay xở. Và thấy thật đã.

Cuối cùng, tôi muốn gửi lại bạn vài lời từ bài thuyết trình The Secret of Psalm 46 của Giáo sư Brian Moriarty tại GDC 2002.

> “Nếu siêu năng lực là điều người ta thực sự muốn, sao không trao thẳng cho họ? Trí tưởng tượng của chúng ta nghèo nàn đến mức phải trông cậy vào mấy chiêu trò tiếp thị mới giữ được sự hứng thú của người chơi dành cho game của mình sao? Những thứ tuyệt vời không giấu giếm điều gì cả. Những thứ tuyệt vời luôn giàu có và hào phóng. Kho báu nằm ngay ở đó.”

## Tài liệu tham khảo

Christopher A. Paul (2011) Optimizing Play: How Theorycraft Changes Gameplay and Design. Truy xuất từ http://gamestudies.org/1102/articles/paul

Sid Meier (2010) The Psychology of Game Design (Everything You Know is Wrong). Xem tại https://www.gdcvault.com/play/1012186/The-Psychology-of-Game-Design

TangledAxile (2016) Yes, XCOM2’s RNG cheats - in your favor. Here’s how. Bài đăng trên Reddit. Xem tại https://www.reddit.com/r/XCOM2/comments/45u81x/yes_xcom_2s_rng_cheats_in_your_favor_heres_how/

Soren Johnson (2011), GD Column 17: Water Finds a Crack. Truy xuất từ https://www.designer-notes.com/?p=369

Brian Moriarty (2002) The Secret of Psalm 46. Xem tại http://ludix.com/moriarty/psalm46.html

Extra Credits (2013) Depth vs. Complexity - Why More Features Don’t Make a Better Game. Xem tại https://www.youtube.com/watch?v=jVL4st0blGU
