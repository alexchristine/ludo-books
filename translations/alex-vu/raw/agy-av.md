=== FILE av-01 ===
# Thiết kế cho theorycrafting

[1] Gần đây, Danny O’Dwyer cùng đội ngũ tại Noclip đã thực hiện một loạt phim tài liệu phỏng vấn các nhà phát triển indie nổi tiếng (Derek Yu của Spelunky, Jim Crawford của Frog Fractions và Jonathan Blow của The Witness), trò chuyện về những tựa game từng truyền cảm hứng cho họ thuở nhỏ, chia sẻ góc nhìn riêng về ý nghĩa của yếu tố bí ẩn trong game, và giải thích cách họ đan cài nó vào kết cấu thiết kế của mình. Loạt phim tài liệu này mang cái tên rất đắt: “Rediscovering Mystery”, và thực sự là một tác phẩm không thể bỏ qua.

[2] Một nhà phát triển như From Software phải rất dũng cảm mới dám đưa vào bản Dark Souls đầu tiên những khu vực rộng lớn nhưng hoàn toàn có thể bị bỏ lỡ như Painted World of Ariamis hay Ash Lake. Và không nghi ngờ gì nữa, nỗ lực của Jonathan Blow cùng đội ngũ nhằm dựng nên một hòn đảo đầy ắp bí ẩn lẫn những món quà bất ngờ, đặt khéo léo trên ranh giới mong manh giữa kín đáo và lộ liễu, cũng hoàn toàn đáng khâm phục. Thế nhưng, bên cạnh việc là trợ thủ đắc lực mỗi khi bạn cần, Internet còn là mảnh đất đầy rẫy spoil. Người chơi lúc nào cũng bàn tán, tranh luận và hợp sức đào bới bằng sạch kể cả những bí mật ẩn giấu kỹ nhất trong game. Hệ quả thường thấy là các nhà phát triển chọn giải pháp dễ dàng và hợp lý nhất để giữ chân sự hứng thú của người chơi: tiếp tục mở rộng thế giới trong game và nhét thêm nhiều bí mật còn kín kẽ hơn nữa để họ đi tìm.

[3] Tôi tin rằng cách làm này chắc chắn không chỉ tốn kém, mà hiệu quả cũng khá hạn chế. Không phải để hạ thấp công sức hay quyền kiểm soát trải nghiệm của các nhà phát triển, nhưng có một điều mà nhiều nhà thiết kế tôi quen có lẽ sẽ đồng tình: động lực sâu sắc, thú vị, giá trị và hiệu quả nhất trong tất cả luôn bắt nguồn từ bên trong chính tâm trí người chơi. Và biểu hiện phổ biến nhất của động lực ấy chính là theorycrafting (lý thuyết hoá lối chơi).

[4] ## Một hệ hình thiết kế kháng spoil

[5] Theo Christopher A. Paul (2011), từ theorycraft bắt nguồn từ World of Warcraft, dùng để mô tả “quá trình tìm kiếm bộ chiến thuật tối ưu để chơi thông qua phân tích thống kê và mô hình hoá toán học.” Theo nghĩa rộng hơn, theorycrafting chỉ việc phân tích các kịch bản giả định, suy đoán những khả năng có thể xảy ra, lập các báo cáo thống kê, vạch sẵn chiến lược đối phó với tình huống bất ngờ, hay đơn giản là “xâu chuỗi các mảnh ghép lại với nhau.” Hầu hết những việc này đều diễn ra bên ngoài game, hoặc ít nhất là ngoài khuôn khổ bối cảnh mà tựa game họ đang chơi dựng sẵn.

[6] Nhìn vào hầu như bất kỳ tựa game nào, bạn cũng sẽ bắt gặp một lời khuyên quen thuộc dành cho người mới: hãy chơi lượt chơi đầu tiên kiểu “mù thông tin” (blind playthrough), rồi quay lại lần hai cùng hướng dẫn chiến thuật để hoàn thành 100% trò chơi. Dù việc tránh spoil trước khi thưởng thức một cuốn sách hay hoặc một bộ phim đỉnh chẳng có gì sai, tôi vẫn cho rằng cách làm cũ để tạo chiều sâu và duy trì sự hứng thú của người chơi nay không còn đứng vững nữa. Điều gì sẽ xảy ra nếu thay vì ngăn người chơi trao đổi với nhau trên các diễn đàn, hay khuyến khích những lượt chơi mù thông tin, chúng ta thiết kế game bám sát thực tế chơi game ngày nay?

[7] ## Giảm tối đa việc cầm tay chỉ việc

[8] Dù đây là câu thần chú quen thuộc của nhiều nhà thiết kế hiện đại và thoạt nghe có vẻ hiển nhiên, tôi vẫn muốn nhấn mạnh tầm quan trọng của nó. Hướng dẫn các thao tác điều khiển và di chuyển cơ bản thì hoàn toàn ổn, nhưng hãy thiết kế sao cho người chơi phải tự “làm bài tập về nhà” nếu muốn vượt qua những thử thách lớn hơn (chẳng hạn các mức độ khó cao hơn). Họ có thể ghi chép, tự tra cứu, thảo luận với người khác, hoặc thậm chí nghĩ ra ý tưởng và chiến thuật của riêng mình. Dark Souls có thể chỉ cho bạn cách di chuyển và tung ra các đòn đánh khác nhau, nhưng bạn sẽ không tìm thấy bất kỳ lời giải thích nào trong game về cơ chế hoạt động của chỉ số Poise, hay vì sao đôi lúc có Poise thấp hoặc bằng không lại hóa ra có lợi. Giao diện và các chức năng trong Darkest Dungeon có thể ngầm gợi ý rằng bạn nên trân quý các đơn vị lính của mình và chữa trị những sang chấn tâm lý nặng nề cho họ, nhưng bạn sẽ phải tự rút ra bài học rằng duy trì một đội quân tỉnh táo cực kỳ tốn kém, và con đường đi tới chiến thắng đòi hỏi bạn phải coi lính của mình như những con tốt có thể hy sinh.

[9] Bản thân tôi đã dành khoảng 1.500 giờ cho bản mod Long War của tựa game XCOM 2012 do Firaxis phát triển, và cố gắng chỉ ra chính xác điều gì đã cuốn hút tôi cùng hàng nghìn người khác — ngay cả khi nó vẫn đang trong giai đoạn phát triển — khiến tất cả chúng tôi mê mẩn đến vậy. XCOM 2012 bản gốc vốn không tệ, nhưng hầu hết mọi người đều sẽ đồng ý rằng nó không có quá nhiều thứ để níu chân người chơi suốt hàng trăm giờ. Và đó là lúc bản mod bước vào cuộc chơi. Đi ngược hoàn toàn với ý tưởng của Sid Meier tại GDC 2010 — về cơ bản là thỉnh thoảng “gian lận” có lợi cho người chơi để trớ trêu thay họ không cảm thấy mình bị lừa — Long War đã tháo bỏ từng mắt xích cuối cùng đang kìm hãm XCOM. Kết quả là trò chơi khó lên đáng kể, nhưng về lâu dài, đa số người chơi XCOM nhận thấy sự thẳng thắn và minh bạch ấy đáng giá hơn nhiều so với vài cú nâng đỡ thi thoảng.

[10] ## Đảm bảo tính tương tác cao giữa các thành tố trong game

[11] Điều đầu tiên nảy ra trong đầu người chơi khi họ bắt đầu nghĩ về chiến thuật là các thành tố khác nhau trong game sẽ tương tác với nhau ra sao. Và tin mừng là bạn không cần phải phơi bày rõ mồn một mạng lưới tương tác phức tạp đó. Con người vốn rất giỏi nhận diện và phân biệt các quy luật, lại còn cực kỳ thích trò chơi xâu chuỗi dữ kiện. Chuyện gì sẽ xảy ra nếu tôi kết hợp Thành tố A với Thành tố B, rồi hy sinh Thành tố C — thứ mà đứng một mình vốn rất có lợi — để hướng tới Thành tố D? Khi đã dựng được bộ bài này, liệu tôi có phải thay đổi lối đánh không? Và thay đổi thế nào? Đó là những câu hỏi người chơi sẽ tự đặt ra khi bắt tay vào theorycrafting. Hãy cố gắng nghĩ trước họ một bước, và để lại những dấu chân trên mặt đất để người chơi lần theo.

[12] Tập Depth vs. Complexity của Extra Credits khai thác sâu hơn về chính chủ đề này.

[13] ## Khuyến khích chiến thuật micro và metagame

[14] Nhắc lại một ý đã nêu ở trên: mức độ khó càng cao (ở đây tôi muốn nói đến mức chiều sâu mà tựa game có thể và sẵn sàng mang lại cho người chơi), game càng cần đòi hỏi người chơi suy nghĩ vượt ra khỏi tình huống tức thời đang bày ra trước mắt và tính trước cho các khả năng trong tương lai. Người chơi không chỉ phải quan tâm tới những yếu tố và quyết định lớn, mà còn cả những chi tiết nhỏ thoạt nhìn tưởng chừng vặt vãnh nhưng lại tạo ra khác biệt trong những kịch bản cụ thể. Ví dụ, mức tăng 5% tỷ lệ đánh trúng nghe có vẻ chẳng đáng kể — giữa 80% và 85% trúng đòn đâu có chênh lệch bao nhiêu. Nhưng trong một tình huống cụ thể khi tỷ lệ đánh trúng của người chơi bị phạt giảm xuống tận 0%, mà mức cộng 5% đó lại được áp dụng sau các hiệu ứng trừ, thì nó lập tức trở thành ranh giới giữa có cơ hội và hoàn toàn vô vọng.

[15] Để làm được điều đó, trò chơi cần buộc người chơi phải tích lũy nhiều kiến thức hơn những gì bản thân nó có thể trình bày trực tiếp bên trong (trừ phi game chọn cách liên tục phá vỡ bức tường thứ tư rồi trút từng đoạn văn dài dằng dặc lên đầu người chơi — mà nhân tiện nói luôn, đó là một ý tưởng dở tệ). Hiển nhiên, điều này đòi hỏi trò chơi phải sở hữu chiều sâu lớn hơn nhiều. Chẳng ai có nhiều thứ để tìm đọc hay bàn tán nếu tựa game họ đang chơi là Flappy Bird cả!

[16] Vi quản lý (micro) trong game thường bị chê là tẻ nhạt, rườm rà. Tuy nhiên, tôi tin rằng nó hoàn toàn có thể trở nên thú vị, thậm chí đầy chiều sâu, nếu người chơi nhận ra rằng:

[17] 1. Nó thực sự có ý nghĩa. Việc chỉ số SPD của bạn được tăng thêm 25% sẽ chẳng có ý nghĩa gì nếu bạn vốn đã là đơn vị di chuyển nhanh nhất trong một trận đánh theo lượt và kẻ khác không có cách nào đuổi kịp — lỗi mà rất nhiều game RPG đời cũ từng mắc phải.

[18] 2. Mọi người chơi khác đều đang làm như vậy.

[19] 3. Bản thân trò chơi được thiết kế xoay quanh thực tế là ai cũng đang làm như vậy.

[20] Tôi từng tìm thấy niềm vui vô bờ khi thảo luận chiến thuật với những người chơi khác trong cộng đồng XCOM Long War, cũng như khi tự xoay vần đủ thứ ý tưởng và kịch bản giả định trong đầu mỗi lúc giải lao ở chỗ làm. Điều đó mang lại cho tôi cảm giác mình vẫn đang tiến bộ ngay cả khi không ngồi trước màn hình, và chính trò chơi cũng giúp tôi rèn cách suy nghĩ lẫn lên kế hoạch thật cẩn trọng, có chủ đích.

[21] ## Giảm tính tuyến tính

[22] Cũng như việc giảm cầm tay chỉ việc, dù giảm tính tuyến tính chẳng phải điều gì mới mẻ với các nhà thiết kế giàu kinh nghiệm, nó vẫn nằm trong số những phẩm chất cốt lõi của các tựa game thiết kế cho theorycrafting. Tất nhiên, nếu mọi tình huống trong game đều được dàn dựng sẵn theo kịch bản cứng, mỗi câu đố chỉ có duy nhất một lời giải, và chẳng hành động nào của người chơi có thể tác động đáng kể tới kết cục, thì khả năng kháng spoil của trò chơi đó rõ ràng rất thấp. Chỉ cần ai đó buột miệng bảo người chơi rằng ở ngã rẽ này thử rẽ trái xem, họ sẽ không thể nào quên đi thông tin ấy được nữa! Bạn cần đảm bảo rằng các bài toán hầu như luôn có nhiều hơn một đáp án, đồng thời có một khoảng biên độ vừa đủ để giải pháp trên lý thuyết của người chơi có thể chệch hướng.

[23] ## Duy trì quyền kiểm soát đối với lối chơi

[24] Nói vậy nhưng ở một số tựa game, kể cả khi chúng phi tuyến tính và được thiết kế để khuyến khích theorycrafting, vẫn luôn tồn tại rủi ro người chơi tìm ra lối chơi tối ưu rồi bám riết lấy nó không rời, rốt cuộc tự phá hỏng trải nghiệm của chính mình. Soren Johnson, một trong các nhà thiết kế của Civilization, từng viết: “Chỉ cần có cơ hội, người chơi sẽ tối ưu hoá đến mức đánh mất hết cái vui của trò chơi.” (2011)

[25] Cách hiệu quả nhất hiện nay mà chúng ta biết để xử lý vấn đề này là đưa vào các yếu tố ngẫu nhiên, hoặc trong một số bối cảnh là sinh thủ tục (procedural generation). Ý tưởng ở đây là để máy tính tạo ra môi trường hoặc kết quả một cách có hệ thống bằng thuật toán, dựa trên thao tác của người chơi kết hợp với một cú tung xúc xắc. Yếu tố ngẫu nhiên không nhất thiết là “thiết kế lười biếng”, mà đúng hơn là lớp bảo hiểm ngăn việc lối chơi tối ưu lúc nào cũng cho ra cùng một kết quả, đảm bảo không có chiến thuật nào không có điểm yếu. Hãy trao cho người chơi sự tự do để metagame và vi quản lý, nhưng đồng thời cố gắng hạn chế tối đa các chiến thuật chắc thắng. Hãy làm việc sát sao với đội ngũ kiểm thử (tester) và cả cộng đồng người chơi.

[26] ## Lời kết

[27] Thiết kế một tựa game đầy thử thách, có độ phức tạp cao, giàu chiều sâu, đồng thời khuyến khích việc hoạch định chiến thuật, tính toán trước các kịch bản có thể xảy ra và nghĩ ra những cách giải quyết vấn đề sáng tạo nghe qua có vẻ là nhiệm vụ khó đến mức choáng ngợp. Nhưng tôi tin đó là một lý tưởng rất đáng để theo đuổi. Nếu người chơi muốn tìm đọc trước về game khi chưa bắt đầu và có thể tự làm spoil trải nghiệm của mình, cứ để họ đọc thỏa thích. Hãy thiết kế sao cho những thử thách trong game của bạn có thể hiên ngang đón nhận thực tế đó, mà vẫn khiến họ phải chật vật xoay xở. Và thấy thật đã.

[28] Cuối cùng, tôi muốn gửi lại bạn vài lời từ bài thuyết trình The Secret of Psalm 46 của Giáo sư Brian Moriarty tại GDC 2002.

[29] > “Nếu siêu năng lực là điều người ta thực sự muốn, sao không trao thẳng cho họ? Trí tưởng tượng của chúng ta nghèo nàn đến mức phải trông cậy vào mấy chiêu trò tiếp thị mới giữ được sự hứng thú của người chơi dành cho game của mình sao? Những thứ tuyệt vời không giấu giếm điều gì cả. Những thứ tuyệt vời luôn giàu có và hào phóng. Kho báu nằm ngay ở đó.”

[30] ## Tài liệu tham khảo

[31] Christopher A. Paul (2011) Optimizing Play: How Theorycraft Changes Gameplay and Design. Truy xuất từ http://gamestudies.org/1102/articles/paul

[32] Sid Meier (2010) The Psychology of Game Design (Everything You Know is Wrong). Xem tại https://www.gdcvault.com/play/1012186/The-Psychology-of-Game-Design

[33] TangledAxile (2016) Yes, XCOM2’s RNG cheats - in your favor. Here’s how. Bài đăng trên Reddit. Xem tại https://www.reddit.com/r/XCOM2/comments/45u81x/yes_xcom_2s_rng_cheats_in_your_favor_heres_how/

[34] Soren Johnson (2011), GD Column 17: Water Finds a Crack. Truy xuất từ https://www.designer-notes.com/?p=369

[35] Brian Moriarty (2002) The Secret of Psalm 46. Xem tại http://ludix.com/moriarty/psalm46.html

[36] Extra Credits (2013) Depth vs. Complexity - Why More Features Don’t Make a Better Game. Xem tại https://www.youtube.com/watch?v=jVL4st0blGU
=== FILE av-02 ===
# Một hướng tiếp cận khác về độ khó

[37] [Alex Vu là một game designer, pixel artist và lập trình viên trẻ hiện đang làm việc tại studio Fine Monkeys ở Hà Nội.]

[38] Vấn đề độ khó trong game đã được tranh luận rất sâu từ lâu. Nhiều giải pháp thay thế cho cách làm truyền thống — tức là bắt người chơi chọn các chế độ độ khó khác nhau ngay từ đầu game — đã được đề xuất, phân tích và đưa vào thực tế. Thế nhưng, dù chúng có vá được những lỗ hổng của cách làm truyền thống đến đâu, bản thân chúng lại làm nảy sinh vô số vấn đề và rắc rối cố hữu khác. Vì vậy, tôi muốn đề xuất một lựa chọn khác — không hẳn là một giải pháp cơ chế cần phải lập trình hay triển khai cụ thể, mà là một cách tiếp cận khác trong việc thiết kế độ khó.

[39] Một điều tôi muốn nhấn mạnh là cách tiếp cận này thực ra đã được áp dụng khá thành công trong nhiều tựa game trước đây, và tôi sẽ nhắc đến chúng ở phần sau; nhưng theo tôi, nó vẫn chưa được khai thác đến mức xứng đáng trở thành một triết lý thiết kế trung tâm. Tôi cho rằng nguyên nhân là vì chúng ta vẫn thiếu một hướng tiếp cận thật sự rõ ràng và có chủ đích khi thiết kế độ khó.

[40] Nhưng trước tiên, hãy để tôi tóm tắt ngắn gọn một vài phê bình phổ biến đối với cách dùng chế độ độ khó truyền thống cũng như giải pháp thay thế của nó.

[41] ## Những vấn đề của chế độ độ khó

[42] Hãy thử tưởng tượng bạn vừa bước vào một tựa game hoàn toàn mới, để rồi ngay lập tức bị yêu cầu chọn một chế độ độ khó phù hợp với mình, với một loạt tùy chọn bày ra trên menu. Và thẳng thắn mà nói, những menu đó chẳng cung cấp được bao nhiêu thông tin để bạn đưa ra một quyết định quan trọng đến vậy. Đó là cách rất nhiều tựa game trong lịch sử xử lý độ khó, và nó vẫn còn khá phổ biến trong các game hiện đại.

[43] ▶ Video: https://www.youtube.com/watch?v=DnmkA8uX3Sw

[44] Dưới đây là những phê bình thường gặp về cách làm này:

[45] 1. Bắt người chơi đưa ra quyết định như vậy ngay từ đầu thực sự không phải là ý hay. Chọn chế độ độ khó trước cả khi game bắt đầu đồng nghĩa với việc phải cam kết một lựa chọn rất lớn chỉ dựa trên lượng thông tin ít ỏi (chẳng hạn vài dòng mô tả ngắn ngủi). Một khi đã chọn độ khó, nhiều khả năng người chơi sẽ phải gắn bó với nó suốt cả lượt chơi.

[46] 2. Ngay cả khi game cho phép người chơi đổi chế độ độ khó về sau, tự thân điều đó vẫn không phải là một ý tưởng hay. Trước hết, việc chọn độ khó một cách tường minh qua menu chắc chắn không phải là kiểu lựa chọn thú vị mà game luôn cố gắng mang lại cho người chơi. Họ chẳng phải cân đo đong đếm điều gì với điều gì cả. Họ cũng không phải phân tích rủi ro và phần thưởng đi kèm với từng lựa chọn. Và nhìn chung, người chơi không giỏi cân bằng giữa sự tiện lợi trước mắt với niềm vui lâu dài. Đơn giản là họ chưa hiểu đủ về tựa game đó.

[47] 3. Cách tiếp cận này cũng làm mất đi toàn bộ ý nghĩa của tiến trình phát triển — nơi người chơi mở khóa những công cụ mạnh hơn, xịn hơn để nâng tầm và hỗ trợ lối chơi. Nó đi ngược lại trải nghiệm lối chơi mà nhà thiết kế game vốn định hình. Và quan trọng nhất, nó khiến người chơi cảm thấy mình bị phán xét vì đã không chọn mức độ khó cao hơn.

[48] Đã có một vài giải pháp nhằm khắc phục những vấn đề này, và Mark Brown từng phân tích rất sâu trong một video của anh. Tuy nhiên, không một giải pháp nào xử lý được tất cả mà vẫn giữ trọn cảm giác nhập tâm.

[49] ## Điều chỉnh độ khó động (DDA)

[50] Ý tưởng về điều chỉnh độ khó động (DDA) dựa trên lý thuyết về trạng thái dòng chảy (flow) của người chơi — trạng thái mà người chơi hoàn toàn đắm chìm và độ khó của game mang lại cảm giác vừa vặn tuyệt đối. Khó thêm một chút sẽ gây ức chế và phá vỡ sự nhập tâm. Dễ đi một chút thì người chơi sẽ nhanh chóng thấy chán, và bạn đoán xem, lại mất đi sự nhập tâm. Vì vậy, như nhà thiết kế Andrew Glassner viết trong cuốn Interactive Storytelling, game "không nên bắt người chơi chọn mức độ khó. Game nên tự thích nghi trong suốt quá trình chơi để mang đến cho người chơi một mức thử thách nhất quán, dựa trên năng lực thay đổi của họ ở các nhiệm vụ khác nhau." Nói cách khác, game nên được tích hợp một hệ thống đánh giá hiệu suất cùng với một hệ thống điều chỉnh độ khó động để tự điều chỉnh cho phù hợp với những đặc điểm vô cùng đa dạng và luôn biến đổi của người chơi. Bạn có thể đọc thêm các chi tiết kỹ thuật về DDA trong bài nghiên cứu năm 2005 của Robin Hunicke, The Case for Dynamic Difficulty Adjustment in Games.

[51] Tuy nhiên, dù lý thuyết trạng thái dòng chảy (flow) rõ ràng có những giá trị riêng, cách tiếp cận DDA cũng kéo theo không ít mặt trái:

[52] 1. Một số người chơi, khi phát hiện ra DDA, tỏ ra cực kỳ ghét nó. Đặc biệt là khi không thể tắt DDA đi, người chơi sẽ có cảm giác bị bề trên thương hại, không được game tôn trọng như một người trưởng thành có đủ khả năng đương đầu với thử thách và tự cải thiện bản thân.

[53] 2. Người chơi có thể — và chắc chắn sẽ — học cách khai thác DDA bằng cách cố tình chơi tệ hơn thực lực của mình. Và thường thì một hệ thống DDA cần một khoảng trễ nhất định để tránh tự để lộ bản thân trước người chơi, nên nó cũng không thể nhanh chóng thích ứng với trình độ bề ngoài của họ.

[54] 3. DDA kìm hãm khả năng học hỏi và tiến bộ của người chơi. Ngay khi người chơi vừa chơi tốt hơn, độ khó lập tức tăng vọt theo trình độ mới, triệt tiêu khả năng nhận được kết quả tích cực. Nếu người chơi không thấy một dạng phản hồi nào từ game về màn thể hiện của mình, họ không thể biết liệu những thay đổi trong cách chơi của họ có thực sự hiệu quả hay không.

[55] 4. DDA có thể tạo ra những tình huống phi lý. Một ví dụ kinh điển của DDA bị phản tác dụng là hiệu ứng dây thun (rubber-band) trong các game đua xe, nơi đối thủ đột nhiên tăng tốc hoặc chậm lại dường như chẳng vì lý do gì ngoài việc bám sát màn thể hiện của người chơi.

[56] 5. DDA không tương thích với một số dạng thử thách nhất định. Nếu thử thách mang tính con số, DDA có thể vận hành dễ dàng. Thế nhưng, khi thử thách mang tính biểu tượng, với các yếu tố được thiết kế sẵn phơi bày hoàn toàn trước mắt người chơi và thường chỉ có một hoặc vài lời giải định sẵn, thì DDA bó tay.

[57] Còn nhiều hướng tiếp cận DDA thú vị và tinh tế hơn mà tôi sẽ không nhắc đến vì chúng nằm ngoài phạm vi phần này. Dù tôi tin sẽ có rất nhiều cách giúp DDA hoạt động hiệu quả và đủ kín đáo nhờ các thuật toán cũng như kỹ thuật triển khai khéo léo, điều tôi đang bàn ở đây là những vấn đề mang tính nền tảng.

[58] ## Độ khó tự nhiên trong game

[59] Có vẻ như có khá nhiều thuật ngữ khác nhau dùng để gọi hướng tiếp cận này, nhưng riêng trong bài viết này tôi sẽ dùng cụm từ "độ khó tự nhiên (organic difficulty)". Đây là khái niệm đã được nhắc qua nhắc lại trong khoảng một thập kỷ trở lại đây.

[60] Ý tưởng cốt lõi của độ khó tự nhiên (organic difficulty) là game không bắt người chơi chọn hay chỉnh độ khó mong muốn thông qua các lệnh trên giao diện GUI, cũng không tự động thích nghi theo màn thể hiện và tiến độ của họ. Thay vào đó, game cho phép người chơi tương tác với nó theo những cách nhất định để tự làm game dễ đi hoặc khó lên cho chính mình. Những cách này có thể tồn tại dưới dạng công cụ, lối tiếp cận, chiến thuật, chuỗi thao tác hay phương pháp... và thường nên đi kèm một dạng đánh đổi nào đó.

[61] Hướng tiếp cận này đã được áp dụng trong một số tựa game, bao gồm Dark Souls của From Software — tựa game mà Extra Credits từng dành hẳn một tập để phân tích, và rất đáng để mọi người tìm xem.

[62] Trong Metal Gear Solid V, sau mỗi nhiệm vụ hoàn thành, game có một hệ thống chấm điểm đưa ra cái nhìn tổng quan về màn thể hiện của người chơi dựa trên nhiều yếu tố như hành động lén lút, mức độ sát thương gây chết người, độ chính xác, tốc độ hoàn thành, việc người chơi có làm các mục tiêu phụ hay không, và họ đã dùng những công cụ nào. Dù người chơi bị trừ điểm khi mắc lỗi như bị phát hiện, khiến địch báo động, trúng đạn..., một số yếu tố khác lại không quá rạch ròi về việc tại sao chúng bị tính là điểm trừ ngoại trừ lý do cốt truyện. Người chơi lúc nào cũng có thể càn quét đẫm máu, ném lựu đạn vào bất kỳ ai lọt vào tầm mắt, hoặc gọi trực thăng yểm trợ không kích san phẳng cả căn cứ địch. Game trao sẵn công cụ để làm y hệt những điều đó, lúc nào cũng chỉ cách vài nút bấm, và tệ nhất người chơi cũng chỉ nhận hạng C miễn là hoàn thành nhiệm vụ, cùng với việc thu nhập bị hụt đi đôi chút.

[63] Một ví dụ khác nằm trong XCOM: Enemy Within. Có một chiến thuật "bẩn" (cheesy) trong game gần như đảm bảo chiến thắng: dùng một lính có kỹ năng Mimetic Skin để trinh sát địch một cách an toàn, qua đó cho phép lính bắn tỉa sở hữu kỹ năng squadsight đứng từ đầu bên kia bản đồ tỉa từng tên địch một mà hầu như không phải chịu bất kỳ hậu quả nào. Chiến thuật này cực kỳ hiệu quả ở hầu như mọi khía cạnh cơ chế giao tranh, với rủi ro duy nhất là lính trinh sát không được để bị bọc sườn vì sẽ lập tức mất tàng hình. Vấn đề thực sự của chiến thuật này là nó chán kinh khủng: lính bắn tỉa của bạn cứ đến lượt là bắn, mà mỗi lượt bạn cũng chỉ bắn được vài phát, chưa kể còn phải nạp đạn. Lối chơi này hợp nhất với người mới hoặc những ai lỡ mắc sai lầm và muốn thoát khỏi vòng xoáy tụt dốc. Trong khi ở đầu bên kia của phổ, có những người chơi hiểu rõ cách vận hành của game cũng như AI của từng chủng loại ngoài hành tinh, nên họ tự tin áp sát cận chiến với địch mà chỉ mặc giáp tối thiểu. Bởi với họ, vấn đề không nằm ở việc phòng thủ trước kẻ địch, mà là thao túng, "lái" kẻ địch hành xử theo đúng ý mình muốn (ví dụ: chẳng ai cần giáp khi địch chỉ nhắm vào tanker; chẳng ai cần núp kỹ khi địch sợ chết khiếp không dám chạy bọc sườn trước mặt một lính đang canh Opportunist-overwatch...).

[64] ▶ Video: https://www.youtube.com/watch?v=fbiecm5oC8g

[65] Những ví dụ trên dường như gợi ra một vài điểm quan trọng về độ khó:

[66] - Độ khó không chỉ nên được thiết kế xoay quanh các cơ chế của game, mà còn phải tính đến tính thẩm mỹ hay sự thanh thoát của chính những cơ chế đó.

[67] - Hình phạt không phải lúc nào cũng cần hữu hình hay nặng nề, miễn là đủ để báo cho người chơi biết họ đang đi chệch khỏi trải nghiệm định hướng. Một phép so sánh khá hay là cơn đau thể xác. Bản thân cơn đau không phải thứ gây hại cho cơ thể bạn — vết thương mới là thứ gây hại. Cơn đau chỉ là tín hiệu của cơ thể báo cho bạn biết chuyện đang diễn ra khá tệ và tốt nhất bạn không nên để nó lặp lại nữa. Nhưng hãy nhớ, lựa chọn sau cùng vẫn nằm ở bạn!

[68] - Có lẽ không nên đặt người chơi lên một đồ thị tuyến tính về "trình độ chơi game", nơi một số người đơn giản là "chơi nhẹ nhàng, không giỏi game lắm" còn số khác là "hardcore và lúc nào cũng khát thử thách". Riêng ý tưởng đó đã phi lý rồi, bởi vị trí của người chơi trên đồ thị ấy sẽ trồi sụt liên tục, ngay cả trong cùng một lượt chơi. Có người nắm bắt nhanh hơn nhịp hướng dẫn mà game dự đoán. Có người vì bận chuyện đời thực mà phải bỏ dở game một thời gian, đến khi quay lại thì hơi "lụt nghề".

[69] - Thay vì phán xét trình độ người chơi rồi cố gắng chiều theo mọi khả năng, game nên đánh giá các tương tác của người chơi, thông qua một dải phổ nằm giữa Tính hiệu quả (Effectiveness) và Tính thẩm mỹ của lối chơi (Aesthetics of Play — hay thứ mà tôi xin mạo muội đặt tên là ludoaesthetics, tức vẻ đẹp của lối chơi).

[70] ## Phổ Hiệu quả – Ludoaesthetics (ELS)

[71] Trên phổ Hiệu quả – Ludoaesthetics (ELS), độ khó chỉ tồn tại ở tầng kỹ thuật thấp nhất. Mỗi đầu của ELS đại diện cho điều mà từng người chơi mong muốn tại một thời điểm nhất định trong game với những điều kiện nhất định. Trên phổ này, game được thiết kế xoay quanh các tương tác, hướng tiếp cận và chiến thuật của người chơi, mỗi thứ mang một mức độ riêng về tính hiệu quả và ludoaesthetics. Chúng không chỉ được định nghĩa bởi cơ chế hay trình độ người chơi, mà còn bởi cách người chơi trải nghiệm và cảm nhận chúng.

[72] Tính hiệu quả (effectiveness) chỉ mức độ tốt đến đâu mà người chơi có thể tiến triển và đạt mục tiêu trong game bằng bộ công cụ được trao và các chiến thuật họ được phép xây dựng. Những công cụ đó dễ dùng đến đâu và giúp người chơi tiến tới mục tiêu mà game đề ra hiệu quả cỡ nào chính là yếu tố cốt lõi tạo nên tính hiệu quả. Những người chơi hướng về và bám ở đầu phổ này chủ yếu tìm kiếm những cách hiệu quả nhất để hoàn thành mục tiêu của game (tất nhiên bao gồm cả việc chơi theo cách dễ dàng).

[73] Ludoaesthetics chỉ sức hấp dẫn thẩm mỹ có thể cảm nhận được từ chính bộ công cụ và chiến thuật mà game trao cho người chơi. Những người chơi hướng về đầu phổ này không nhất thiết tìm cách hiệu quả nhất để đạt mục tiêu định sẵn. Thay vào đó, họ thường tìm kiếm những giá trị nội tại tăng thêm đến từ lối chơi phá cách. Những giá trị này bao gồm:

[74] - Sức hút bề ngoài (Superficial Attractiveness): Sức hấp dẫn về mặt thị giác và thính giác khi sử dụng một yếu tố nào đó, hoặc từ chính bản thân yếu tố đó. Nó có thể được thể hiện qua bất kỳ thực thể nào người chơi nhận diện được trong game, như một nhân vật có thiết kế tạo hình xuất sắc, một món vũ khí trông cực ngầu với hiệu ứng hình ảnh và âm thanh đã tay, v.v.

[75] - Tính cạnh tranh (Competitiveness): Hay còn gọi là quyền "gáy" (bragging rights). Điều này khá dễ hiểu. Luôn có một bộ phận người chơi không ngừng tìm kiếm những thử thách ngày càng khắc nghiệt hơn để chứng tỏ bản thân với thế giới. Họ thậm chí có thể tự trói tay mình bằng những giới hạn tùy ý để đẩy thử thách lên cao hơn nữa.

[76] - Cảm giác thỏa mãn lớn hơn khi vượt qua những thử thách khắc nghiệt hơn, đôi khi vượt xa cả mục tiêu mà game đặt ra. Những ai từng vượt qua muôn trùng nghịch cảnh áp đảo đều hiểu — và luôn trông đợi — cảm giác thỏa mãn tột độ đi kèm với nó.

[77] - Mộng tưởng tự sự (Narrative Fantasy): Người chơi có thể tìm đến những thứ chẳng mấy hiệu quả hay năng suất về mặt lối chơi, đơn giản vì chúng khớp với mạch truyện hơn (trong những game khó tránh khỏi một mức độ lệch pha giữa lối chơi và cốt truyện — ludonarrative dissonance), hoặc vì chúng thêm vào một tầng chiều sâu và kịch tính mới giúp nâng tầm câu chuyện. Về bản chất, họ đang hy sinh lối chơi tối ưu để thăng hoa mộng tưởng tự sự của mình.

[78] ## Thiết kế cho ludoaesthetics

[79] Mục đích của việc thiết kế cho ludoaesthetics KHÔNG phải là tạo ra những thử thách ngày càng khó hơn để chiều theo trình độ tăng dần của người chơi (dù nói vậy không có nghĩa cách làm đó vô giá trị). Thực chất, nó nhằm khuyến khích người chơi hướng tới cái đẹp trong lối chơi của mình và nghiêng dần về phía bên phải của dải phổ.

[80] Dưới đây là một vài gợi ý về cách thực hiện điều đó.

[81] ## Tạo thêm chiều sâu

[82] Chiều sâu (depth) là khoảng không gian mà game cho phép người chơi đưa ra những lựa chọn thú vị bằng bộ công cụ được cung cấp. Để hiểu kỹ hơn về sự khác nhau giữa chiều sâu và độ phức tạp (complexity), bạn có thể xem tập phân tích về Depth vs. Complexity của Extra Credits.

[83] Về cơ bản, độ phức tạp là số lượng các thành phần cấu thành nên một tựa game, còn chiều sâu là mức độ tương tác qua lại giữa các thành phần đó. Bản chất của ludoaesthetics gắn liền với sự chệch khỏi lối tiếp cận mặc định, được định sẵn (hay còn gọi là chơi "đúng sách giáo khoa"). Vì thế, các thành phần ấy càng "trò chuyện" với nhau nhiều bao nhiêu, cơ hội để ludoaesthetics nảy sinh càng lớn bấy nhiêu, bởi khi đó người chơi sẽ tìm ra nhiều cách khác nhau hơn để kiểm soát hoặc thao túng từng thành phần.

[84] [Đọc thêm: Thiết kế cho theorycrafting (lý thuyết hoá lối chơi)]

[85] Chiều sâu gần như là điều kiện tiên quyết để ngay cả khái niệm ludoaesthetics có thể tồn tại. Nếu không có nhiều chiều sâu, khoảng cơ hội cho ludoaesthetics sẽ bị thu hẹp đi đáng kể, hoặc hoàn toàn biến mất.

[86] ## Tạo ra những mô thức gợi mở khả năng thẩm mỹ trong lối chơi

[87] Tạo thêm chiều sâu không chỉ đơn thuần là nhồi thêm thật nhiều thứ vào game rồi làm chúng trở nên khó hiểu hết mức có thể. Nó còn là việc rải những mẩu bánh mì dẫn đường để gợi ý rằng mọi thứ còn nhiều tầng ý nghĩa hơn vẻ bề ngoài, từ đó khích lệ người chơi khám phá thêm những khả năng mới. Vậy nên thêm kiểu chiều sâu nào? Và truyền đạt nó ra sao?

[88] Dưới đây là hình minh họa khái niệm cho một chuỗi thử thách thường thấy trong video game.

[89] Mỗi thử thách được biểu diễn bằng một cửa sổ thất bại và một cửa sổ thành công. Những cửa sổ này có thể mang tính không gian, thời gian, biểu tượng, chiến thuật, hoặc kết hợp tất cả. Chúng là những vùng mà người chơi bước vào khi hành xử theo một cách nhất định đã được dự liệu. Thứ hai, đường màu đen đại diện cho chuỗi thao tác tương tác của người chơi: đi qua chỗ nào và rẽ hướng nào tiếp theo để vượt qua chuỗi thử thách mà không sẩy chân vào các cửa sổ thất bại.

[90] Chẳng hạn, giả sử ta có một tình huống trong game platformer 3D nơi người chơi đứng trước một cái hố, và bên kia hố chếch về phía bên phải có một bệ đứng hẹp. Trong kịch bản đó, ta có thể coi cửa sổ thất bại bao gồm toàn bộ các hành vi khiến người chơi rơi tọt xuống hố, còn cửa sổ thành công bao gồm những hành vi giúp người chơi đáp an toàn lên bệ đứng bên kia.

[91] Bây giờ hãy xem lại chính sơ đồ thử thách ở trên, nhưng lần này có một chút sắp xếp đầy chủ ý.

[92] Như bạn thấy, kích thước của các cửa sổ thất bại và cửa sổ thành công giữ nguyên hoàn toàn, nhưng vị trí của các cửa sổ thành công đã được xê dịch để chúng hơi thẳng hàng với nhau (nhưng không thẳng tắp đến mức quá lộ liễu). Bạn có thể thấy lồng bên trong các cửa sổ thành công là một cửa sổ hẹp hơn nhiều, nơi lượng thao tác người chơi cần thực hiện giảm xuống mức tối thiểu. Bước vào cửa sổ này mang lại cơ hội cho một trạng thái dòng chảy (flow) liền mạch trong lối chơi, nơi một chuỗi hành vi có chủ đích và dẫn dắt rõ ràng sẽ giúp người chơi "lướt" qua chuỗi thử thách trông gần như nhẹ nhàng như không. Chính cửa sổ này là nơi ludoaesthetics diễn ra.

[93] Tất nhiên, nhược điểm của nó cũng nhiều vô kể: trong một tình huống thực tế, việc nhận ra một cửa sổ như vậy tồn tại có thể cực kỳ khó. Và để bám trụ bên trong một cửa sổ hẹp như thế, người chơi phải cực kỳ chuẩn xác và/hoặc thông minh trong lối chơi của mình. Bạn có thể hình dung cửa sổ dòng chảy liền mạch này như một "điểm yếu" có chủ đích của thử thách, nơi một đòn đánh duy nhất và tập trung sẽ phá tan toàn bộ màn chơi chỉ trong một nốt nhạc. Nhưng quá trình tìm ra điểm yếu ấy và tung ra cú dứt điểm với độ chính xác cao có thể đòi hỏi vô số lần thử và sai, và đôi khi cực kỳ mệt mỏi và/hoặc khó nhằn.

[94] ## Một ví dụ từ Master Spy

[95] Một biểu hiện phổ biến của ludoaesthetics chính là speedrun (chơi phá đảo tốc độ). Với đa số tựa game, hoàn thành thật nhanh không phải là mục tiêu chính mà game hướng tới. Game hiếm khi được thiết kế để speedrun, và hầu hết người chơi chẳng cần phải phá đảo với tốc độ cao mới khỏi bỏ lỡ nội dung nào. Vì vậy, speedrun từ lâu vẫn là một dạng thử thách tự đặt ra khá tùy hứng của những người muốn tìm kiếm cảm giác tận hưởng sâu hơn từ tựa game yêu thích của họ.

[96] Tuy nhiên, vẫn có một vài ngoại lệ. Và bạn có thể bắt gặp đúng cái cửa sổ dòng chảy liền mạch nói trên trong những màn chơi như thế này từ tựa game Master Spy của Kris Truitt.

[97] Trong tựa game này, bạn vào vai Master Spy, đột nhập vào những tòa nhà, cung điện và pháo đài được canh phòng cẩn mật đến mức nực cười với hàng tá kẻ địch, cạm bẫy và cơ quan cản đường. Và thứ duy nhất bạn có trong tay chỉ là một chiếc áo choàng tàng hình giúp bạn lẻn qua tầm mắt của một số kẻ địch, nhưng đổi lại làm giảm một nửa tốc độ di chuyển.

[98] Trong ví dụ ở trên, mục tiêu của bạn là lấy tấm thẻ khóa ở phía bên kia bức tường hơi chếch về bên phải điểm xuất phát, rồi thoát ra an toàn qua cánh cửa trắng ngay phía trên điểm xuất phát. Và dù chiếc áo choàng giúp bạn qua mắt lính gác, nó lại hoàn toàn vô dụng trước lũ chó canh — chúng có thể đánh hơi thấy bạn kể cả khi đang tàng hình và sẽ lao vút tới tấn công với tốc độ kinh hoàng ngay khi bạn đặt chân lên cùng mặt sàn với chúng.

[99] Thế nên chuỗi hành động bạn phải thực hiện ở màn này là: đầu tiên bật tàng hình, thả người xuống khỏi gờ đầu tiên để vượt qua tên lính gác thứ nhất, rồi lập tức tắt tàng hình để lấy lại tốc độ vì áo choàng chẳng có tác dụng gì trước lũ chó đang lao tới. Tiếp đó, trước khi con chó đầu tiên kịp chạm tới bạn, chạy tiếp sang phải rồi nhanh chóng nhảy lên. Tiếp tục nhảy để lấy thẻ khóa trong lúc né con chó thứ hai và thứ ba. Bật tàng hình lên, rồi nhảy lên gờ có ba tên lính gác đang đi tuần. Cuối cùng, nhảy sang trái để tới đích.

[100] Tuy nhiên, như bạn thấy trong đoạn ghi hình ở trên (từ một speedrunner có biệt danh Obidobi), ngay khi người chơi vừa đặt chân lên gờ có ba tên lính gác đang di chuyển bên phải, cả ba tên lính vừa đúng lúc quay đầu sang hướng ngược lại và bước đi khỏi phía người chơi — nhờ đó người chơi hoàn toàn không phải bật tàng hình và bị giảm một nửa tốc độ. Rồi ngay trước khi người chơi chạm tới cánh cửa trắng, tên lính gác ở ngoài cùng bên phải vừa kịp sắp đụng tường để quay đầu lại sang trái. Đây là một cửa sổ thành công nhỏ xíu đến mức nếu người chơi không bắt đầu di chuyển ngay tức khắc lúc màn chơi khởi động và giữ trạng thái không tàng hình ở đoạn cuối, họ sẽ thất bại. Màn chơi được thiết kế sao cho có thể giải quyết trọn vẹn mà không lãng phí dù chỉ một khoảnh khắc hay một thao tác nào.

[101] Chơi theo kiểu này có khó hơn đáng kể không? Có. Sự sắp xếp này có thực sự bắt buộc không? Không hẳn. Nhưng nhà thiết kế đã dựng màn chơi với dự tính rằng sẽ có người speedrun game và tìm cách tối ưu thời gian ở từng màn. Nhờ vậy, các màn chơi trong Master Spy được thiết kế để ngay khi người chơi bắt đầu muốn speedrun, họ sẽ dễ dàng nhận ra cửa sổ dòng chảy liền mạch ngọt ngào đó. Khám phá ra nó là một trải nghiệm thỏa mãn đến vô cùng.

[102] ## Đảm bảo khả năng sử dụng

[103] Như thường lệ, người làm game rất dễ bị quá lý tính khi nói về thiết kế rồi quên mất điểm cân bằng — thứ mà gần như mọi công việc thiết kế đều xoay quanh.

[104] Trong trường hợp này, điều quan trọng là các nhà thiết kế phải đảm bảo rằng bất kỳ công cụ nào họ tạo ra để người chơi chạm tới ludoaesthetics đều PHẢI có ít nhất một mức độ khả năng sử dụng nào đó, ngay cả khi nó cực kỳ ngách hoặc cực kỳ khó thực hiện. Những thứ chẳng phục vụ mục đích gì và chẳng mang ý nghĩa gì thì KHÔNG mang tính thẩm mỹ. Giả sử bạn có một game RPG, và một người chơi bỏ công sức xây dựng một hướng phát triển nhân vật (build) khác thường vì họ nhìn thấy một tiềm năng nào đó cho tương lai, để rồi khi xây xong mới tá hỏa nhận ra meta của game đã thay đổi và cửa sổ cơ hội cho lối build đó đã trôi qua từ lâu. Điều đó đồng nghĩa toàn bộ chiều sâu bạn bỏ công thêm vào, cùng với ludoaesthetics mà bạn định tạo ra khi cho phép người chơi đi theo hướng ấy, hoàn toàn vô dụng và đổ sông đổ bể. Vì vậy hãy luôn nhớ đảm bảo khả năng sử dụng cho mọi thứ bạn đưa vào game.

[105] ## Kết luận

[106] Độ khó tự nhiên (organic difficulty) và ELS không chỉ — và không nhất thiết — là một giải pháp thay thế khác cho toàn bộ bài toán độ khó. Thay vào đó, chúng đại diện cho một sự chuyển dịch hệ hình hoàn toàn: rời khỏi tư duy cho rằng game phải tìm những cách ngày càng phức tạp để phục vụ người chơi ở nhiều trình độ khác nhau, để hướng tới một triết lý thiết kế nơi người chơi được trao sẵn những công cụ tích hợp ngay trong bối cảnh của game để tự định đoạt độ khó cho mình ở bất kỳ thời điểm nào, mà không phá vỡ sự nhập tâm cũng như không phải gánh thêm mặc cảm xấu hổ. Chỉ giữ người chơi ở nguyên một mức độ khó suốt cả game, hay tự động điều chỉnh độ khó theo thời gian thực cho vừa với họ là chưa đủ. Theo tôi, tốt nhất là hãy để người chơi tự nêm nếm theo khẩu vị của mình. Chỉ cần chắc chắn rằng bản thân quá trình nấu nướng và trò chơi là một.

[107] ## Tài liệu tham khảo

[108] 1. The Designer's Notebook: Difficulty Modes and Dynamic Difficulty Adjustment (2008) của Earnest Adams. Truy cập tại https://www.gamasutra.com/view/feature/132061/the_designers_notebook_.php

[109] 2. The case for dynamic difficulty adjustment in games (2005) của Robin Hunicke

[110] 3. Cognitive Flow: The Psychology of Great Game Design (2012) của Sean Baron. Truy cập tại http://www.gamasutra.com/view/feature/166972/cognitive_flow_the_psychology_of_.php

[111] 4. Depth vs. Complexity (2013) của Extra Credits. Xem tại https://www.youtube.com/watch?v=jVL4st0blGU

[112] 5. The True Genius of Dark Souls II (2014) của Extra Credits. Xem tại https://www.youtube.com/watch?v=MM2dDF4B9a4

[113] 6. What Makes Celeste's Assist Mode Special | Game Maker's Toolkit (2018) của Mark Brown. Xem tại https://www.youtube.com/watch?v=NInNVEHj_G4
