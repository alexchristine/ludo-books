# Level 2: Thiết kế game / Lặp và làm mẫu nhanh

Nguyên tác: *Game Design Concepts*, Level 2: Game Design / Iteration and Rapid Prototyping, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/02/level-2-game-design-iteration-and-rapid-prototyping/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập, Hùng Vũ duyệt), cùng giấy phép CC BY 3.0.

[1] Buổi trước chúng ta đã đặt câu hỏi: game là gì? Hôm nay, chúng ta tìm hiểu một câu hỏi liên quan: chính xác thì thiết kế game là gì? Buổi trước, chúng ta đã làm một game đơn giản. Lần này, chúng ta sẽ xem xét quy trình làm ra game nói chung. Dù hoàn toàn có thể làm một board game đua về đích trong 15 phút, bạn sẽ cần nhiều thời gian hơn một chút nếu muốn làm ra một *Settlers of Catan* hay *World of Warcraft* tiếp theo.

[2] ## Thông báo khoá học

[3] Một vài việc hành chính phát sinh từ hôm thứ Hai:

[4] - Đầu tiên, tôi xin lỗi những bạn đã đăng ký vì sự cố của trang [wiki](http://gamedesignconcepts.pbworks.com/). Nó gửi thông báo cập nhật mỗi giờ… và có rất nhiều cập nhật! Tôi đã cố tắt các thông báo này, nên hy vọng bạn sẽ không còn nhận “thư rác từ wiki” nữa; nếu vẫn nhận, bạn có thể tự tắt bằng cách vào phần cài đặt cá nhân và đổi mục thông báo sang “Never”.

[5] - Tính đến 5 giờ sáng nay (giờ GMT), [diễn đàn thảo luận](http://gamedesignconcepts.aceboard.com/) đã được thiết lập và đi vào hoạt động. Tôi rất mong được thấy những cuộc thảo luận thật hay. Có khá nhiều bot spam cố đăng ký, nên tôi phải đối chiếu từng tài khoản diễn đàn với danh sách đăng ký khoá học. Nếu bạn nhận được email báo tài khoản bị từ chối, điều đó chỉ có nghĩa là tôi không khớp được tài khoản đó với một lượt đăng ký khoá học; hãy thử lại. Nếu bạn chưa tạo tài khoản diễn đàn, cách dễ nhất cho tôi là bạn dùng đúng địa chỉ email đã đăng ký khoá học… và nếu bạn không muốn làm vậy, ít nhất hãy để lại vài thông tin nhận diện (như tên và nơi ở) để tôi tìm thấy bạn trong danh sách. Cảm ơn bạn.

[6] - Cuối cùng, gửi những bạn đã gửi email đăng ký sau khi khoá học bắt đầu (tức là email có dấu thời gian sau 12 giờ trưa thứ Hai, giờ GMT): tôi xin lỗi vì không thể thêm các bạn vào danh sách sau thời điểm đó. Việc xử lý email đăng ký đã chiếm rất nhiều thời gian của tôi trước khi khoá học bắt đầu, và nếu nhận đăng ký muộn thì tôi sẽ không còn thời gian làm những việc khác cho khoá học. Dù bạn có đăng ký hay không, blog này vẫn miễn phí và mở cho mọi người (cũng như [luồng tin trên Twitter](https://twitter.com/#search?q=%23GDCU)), và tôi hy vọng bạn vẫn theo dõi và thu được nhiều điều từ trải nghiệm này.

[7] ## Thiết kế game

[8] Chúng ta sẽ dùng từ “thiết kế” rất nhiều trong khoá học này, và đáng tiếc là từ này hơi bị lạm dụng, nên tôi sẽ nói rõ ý mình ở đây. Như cuốn *Challenges* viết, thiết kế game là việc tạo ra luật chơi và nội dung của một game. Nó **không** bao gồm lập trình, mỹ thuật hay diễn hoạt, tiếp thị, hay bất kỳ việc nào trong vô số việc khác cần làm để ra được một game. Tất cả những việc này gộp lại có thể gọi là “phát triển game”, và thiết kế game là một phần của phát triển game.

[9] Đáng tiếc là tôi từng thấy từ “thiết kế” được dùng (đặc biệt trong một số chương trình đại học) để chỉ mọi khía cạnh của phát triển game. Trong ngành video game (hay ngành board game), “thiết kế game” có một nghĩa rất cụ thể, và đó là nghĩa chúng ta dùng trong khoá học này.

[10] ## Nhiều loại thiết kế game

[11] Như cuốn *Challenges* đã nhắc, có rất nhiều việc gắn với thiết kế game: thiết kế hệ thống, thiết kế màn chơi, thiết kế nội dung, thiết kế giao diện người dùng, xây dựng thế giới và viết cốt truyện. Chỉ riêng một mảng trong số này cũng đủ lấp đầy vài khoá học 10 tuần, nên khoá học mùa hè này sẽ *không* bao quát toàn bộ phạm vi của thiết kế game. Chúng ta sẽ chạm nhẹ tới giao diện, viết cốt truyện và nội dung khi phù hợp, nhưng phần lớn khoá học tập trung vào **thiết kế hệ thống** (đôi khi còn gọi là “systems design” hay “thiết kế hệ thống cốt lõi”).

[12] Thiết kế hệ thống là việc định ra các luật chơi cơ bản của game. Game gồm những quân hay thành phần nào? Bạn điều khiển được gì? Bạn có thể làm những hành động nào trong lượt của mình (nếu game có chia “lượt”)? Điều gì xảy ra khi bạn làm mỗi hành động, và nó tác động thế nào đến trạng thái của game? Nhìn chung, thiết kế hệ thống là việc tạo ra ba thứ:

[13] - Luật thiết lập. Game bắt đầu như thế nào?

[14] - Luật diễn tiến lượt chơi. Khi game đã bắt đầu, người chơi có thể làm gì, và điều gì xảy ra khi họ làm những việc đó?

[15] - Luật phân định. Điều gì (nếu có) khiến game kết thúc? Nếu game có kết cục (như thắng hoặc thua), kết cục đó được xác định ra sao?

[16] Nếu nhìn lại game *Three-to-Fifteen* hôm thứ Hai, bạn sẽ thấy bộ luật rất đơn giản đó có đủ tất cả các phần này. Việc tạo ra những luật chơi đó chính là thiết kế hệ thống, và đó là việc chúng ta sẽ dành phần lớn thời gian trong mùa hè này.

[17] ## Nhà thiết kế game là gì?

[18] Như bạn có thể đã thấy, thiết kế game là một lĩnh vực vô cùng rộng. Những người làm thiết kế chuyên nghiệp như chúng tôi đôi khi khó giải thích công việc của mình cho gia đình và bạn bè. Một phần vì chúng tôi làm quá nhiều việc. Dưới đây là một số phép so sánh tôi từng thấy khi người ta cố giải thích làm nhà thiết kế game là như thế nào:

[19] - Nhà thiết kế game là **nghệ sĩ**. Khái niệm “nghệ thuật” cũng khó định nghĩa y như từ “game”… nhưng nếu game có thể là một loại hình nghệ thuật (ít nhất là theo định nghĩa của Costikyan mà chúng ta đã xem), thì nhà thiết kế là nghệ sĩ.

[20] - Nhà thiết kế game là **kiến trúc sư**. Kiến trúc sư không trực tiếp xây công trình; họ tạo ra bản vẽ. Nhà thiết kế video game cũng tạo ra “bản vẽ”, gọi là “tài liệu thiết kế” (design doc). Nhà thiết kế board game cũng tạo ra “bản vẽ”, dưới dạng các bản mẫu, rồi nhà phát hành đem đi sản xuất hàng loạt.

[21] - Nhà thiết kế game là **người chủ tiệc**. Là nhà thiết kế, chúng tôi mời người chơi bước vào không gian của mình và cố hết sức cho họ một khoảng thời gian vui vẻ.

[22] - Nhà thiết kế game là **nhà khoa học nghiên cứu**. Như tôi sẽ nói ở phần sau của bài hôm nay, chúng tôi làm game theo cách rất gần với phương pháp khoa học.

[23] - Nhà thiết kế game là **thần linh**. Chúng tôi tạo ra các thế giới, và tạo ra các định luật vật lý chi phối những thế giới đó.

[24] - Nhà thiết kế game là **luật sư**. Chúng tôi tạo ra một bộ luật mà người khác phải tuân theo.

[25] - Nhà thiết kế game là **nhà giáo dục**. Như chúng ta sẽ thấy khi bắt đầu đọc *Theory of Fun*, giải trí và giáo dục gắn chặt với nhau, và game (ít nhất là đôi khi) vui chính vì nó đòi hỏi ta học kỹ năng mới.

[26] Nếu thiết kế game là tất cả những thứ này, thì nó nên nằm ở đâu trong chương trình đại học? Người ta có thể lý giải cho việc xếp nó vào khoa giáo dục, nghệ thuật, kiến trúc, thần học, quản lý giải trí, luật, kỹ thuật, khoa học ứng dụng, hay nửa tá ngành khác.

[27] Vậy nhà thiết kế game là tất cả những thứ đó? Hay chẳng là thứ nào? Điều này còn để ngỏ, nhưng tôi cho rằng thiết kế game có *yếu tố* của nhiều lĩnh vực khác, song vẫn là một lĩnh vực riêng. Và bạn có thể thấy lĩnh vực này rộng đến nhường nào! Khi thiết kế game tiến xa hơn, có thể sẽ đến ngày nhà thiết kế game chuyên môn hoá sâu tới mức “thiết kế game” giống như “khoa học”: sinh viên sẽ phải chọn một chuyên ngành (Hoá, Sinh, Vật lý, v.v.) thay vì chỉ “học ngành Khoa học”.

[28] ## Nhân nói về khoa học…

[29] Một game được thiết kế như thế nào? Có rất nhiều phương pháp.

[30] Về lịch sử, phương pháp thiết kế đầu tiên được biết đến là **mô hình thác nước**: đầu tiên bạn thiết kế toàn bộ game trên giấy, sau đó triển khai (lập trình với video game, hoặc làm bàn chơi và quân với game phi kỹ thuật số), rồi kiểm thử để chắc luật chơi chạy đúng, trau chuốt hình ảnh cho đẹp, và phát hành.

![Sơ đồ mô hình thác nước](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/waterfall.jpg)

[31] Gọi là thác nước vì giống như nước đổ xuống thác, bạn chỉ đi được một chiều. Nếu bạn đang làm phần mỹ thuật hoàn thiện cho game và chợt nhận ra một luật chơi cần đổi, thì đành chịu: phương pháp này không có đường quay lại bước thiết kế một khi bạn đã qua bước đó.

[32] Đến một lúc, có người nhận ra rằng ít nhất nên có *lựa chọn* quay lại sửa những gì ở các bước trước, và tạo ra cách làm đôi khi được gọi là phương pháp **theo vòng lặp**. Giống như thác nước, đầu tiên bạn thiết kế game, rồi triển khai, rồi kiểm tra xem nó có chạy không. Nhưng sau đó bạn thêm một bước đánh giá game. Hãy chơi nó, xác định điều gì hay và điều gì cần đổi. Rồi quyết định: bạn đã xong chưa, hay nên quay lại bước thiết kế và sửa vài chỗ? Nếu thấy game đã đủ tốt, vậy là xong. Nhưng nếu bạn nhận ra những chỗ cần đổi, bạn quay lại bước thiết kế, tìm cách giải quyết các vấn đề đã thấy, triển khai thay đổi, rồi đánh giá lại. Cứ làm như vậy cho đến khi game sẵn sàng.

![Sơ đồ phương pháp theo vòng lặp](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/iterative.jpg)

[33] Nếu nghe quen, đó là vì quy trình này ít nhiều chính là [phương pháp khoa học](http://en.wikipedia.org/wiki/Scientific_method):

[34] - Quan sát. (“Kinh nghiệm chơi và làm game cho tôi thấy một số kiểu cơ chế mang lại niềm vui.”)

[35] - Đặt giả thuyết. (“Tôi nghĩ bộ luật cụ thể mà mình đang viết sẽ tạo ra một game vui.”)

[36] - Thiết kế thí nghiệm để chứng minh hoặc bác bỏ giả thuyết. (“Hãy tổ chức một buổi playtest game này để xem nó có vui không.”)

[37] - Tiến hành thí nghiệm. (“Chơi thôi!”)

[38] - Diễn giải kết quả thí nghiệm, rút ra một loạt quan sát mới. Quay lại bước đầu tiên.

[39] Với game phi kỹ thuật số (game thẻ bài và board game), quy trình này chạy tốt vì làm được nhanh. Với video game, vẫn còn một vấn đề: khâu triển khai (tức lập trình và gỡ lỗi) tốn kém và mất nhiều thời gian. Nếu bạn mất 18 tháng để lập trình game lần đầu mà tổng thời gian chỉ có hai năm, bạn sẽ không còn nhiều thời gian để playtest và chỉnh sửa game.

[40] Nhìn chung, **bạn lặp càng nhiều lần, game cuối cùng của bạn càng hay.**

[41] Vì vậy, quy trình thiết kế game nào cũng nên lặp (tức đi trọn một chu kỳ thiết kế, triển khai và đánh giá) càng nhiều lần càng tốt, và bất cứ điều gì giúp bạn lặp nhanh hơn thường sẽ cho ra một game hay hơn ở cuối cùng. Bởi thế, nhà thiết kế video game thường làm bản mẫu trên giấy trước, và chỉ kéo lập trình viên vào khi đã tự tin rằng các luật chơi cốt lõi thật sự vui. Chúng ta gọi đây là **làm mẫu nhanh**.

![Sơ đồ lặp kết hợp làm mẫu nhanh](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/iterativerapidprototyping1.jpg)

[42] ## Lặp và rủi ro

[43] Làm game có nhiều loại rủi ro. Có **rủi ro thiết kế**: game không vui và người ta không thích. Có **rủi ro triển khai**: đội phát triển hoàn toàn không làm nổi game, dù luật chơi rất chắc. Có **rủi ro thị trường**: game tuyệt vời nhưng rốt cuộc chẳng ai mua. Và còn nữa.

[44] Mục đích của việc lặp là giảm rủi ro thiết kế. Bạn lặp càng nhiều, bạn càng chắc chắn rằng luật chơi của mình thực sự hiệu quả.

[45] Tất cả quy về một điểm quan trọng: rủi ro thiết kế của game càng lớn (tức là luật chơi của bạn chưa được thử và chưa được chứng minh), bạn càng cần lặp. Phương pháp theo vòng lặp không quá cần thiết với những game mà cơ chế phần lớn vay từ một game thành công khác; phần tiếp theo và bản mở rộng của các game ăn khách là ví dụ cho những trường hợp mà mô hình thác nước có thể vẫn chạy tốt.

[46] Dù vậy, hầu hết nhà thiết kế game đều mong làm ra những game mới mẻ, sáng tạo và đột phá.

[47] ## Vì sao khoá học này làm game phi kỹ thuật số…

[48] Một số bạn vốn thích làm board game hơn, nên không quan tâm video game được làm thế nào. Nhưng những bạn rất muốn làm video game có thể đã tự hỏi vì sao khoá học này lại dành nhiều thời gian làm board game và game thẻ bài đến vậy. Giờ thì bạn đã biết: vì lặp với bìa giấy nhanh hơn và rẻ hơn. Hãy nhớ lại hôm thứ Hai: bạn có thể làm một board game trong 15 phút. Lập trình game đó sẽ lâu hơn đáng kể. Khi có thể, hãy làm bản mẫu trên giấy trước, vì một bản mẫu giấy 15 phút cùng một buổi playtest một tiếng có thể giúp bạn tiết kiệm hàng tháng lập trình.

[49] Ở phần sau của khoá học, chúng ta sẽ bàn chi tiết các phương pháp làm bản mẫu giấy, cho cả board game truyền thống lẫn nhiều thể loại video game.

[50] Còn một lý do nữa khiến mùa hè này chúng ta tập trung chủ yếu vào game phi kỹ thuật số, đặc biệt là board game và game thẻ bài. Đây là khoá học về **thiết kế hệ thống**, tức là tạo ra luật chơi của game. Trong board game, luật chơi được phơi ra hoàn toàn. Đúng là có thể có vài thành phần vật lý, nhưng trải nghiệm chơi gần như được quyết định hoàn toàn bởi luật chơi và tương tác giữa người chơi. Nếu luật chơi không hấp dẫn, game sẽ không vui, vì vậy làm việc với chất liệu này tạo ra một mối liên hệ rõ ràng giữa luật chơi và trải nghiệm của người chơi.

[51] Với video game thì không hẳn như vậy. Nhiều video game có công nghệ ấn tượng (như engine vật lý chân thực), hình ảnh và âm thanh bắt mắt, và những thứ đó có thể che đi việc lối chơi đã nhàm. Video game cũng mất nhiều thời gian làm hơn hẳn (do lập trình và tạo tài nguyên hình ảnh, âm thanh), nên không thực tế cho một khoá học mười tuần.

[52] Mối liên hệ giữa luật chơi và trải nghiệm của người chơi cũng bị mờ đi trong game nhập vai trên bàn (tabletop RPG). Tôi biết nhiều bạn nói rằng mình quan tâm chủ yếu tới thiết kế RPG, nên điều này có thể nghe lạ. Tuy vậy, hãy nhớ rằng về bản chất, một game RPG là hoạt động cùng nhau kể chuyện (với một hệ thống luật đặt ra giới hạn cho những gì có thể và không thể xảy ra). Vì thế, một hệ thống tuyệt vời có thể bị phá hỏng bởi những người chơi kể chuyện và ứng biến kém, còn một hệ thống yếu có thể được cứu bởi những người chơi khéo. Do đó, chúng ta sẽ tránh các thể loại game này, ít nhất là ở giai đoạn đầu.

[53] ## Thử làm ngay

[54] Hãy lấy game 15 phút bạn làm ở buổi trước ra chơi, nếu bạn chưa chơi. Trong lúc chơi, hãy tự hỏi: game này vui hơn hay kém vui hơn những game đã phát hành mà bạn yêu thích? Vì sao? Bạn có thể đổi gì trong game của mình để nó hay hơn? Bạn không cần chơi hết ván, chỉ cần chơi đủ lâu để nắm được cảm giác chung khi chơi.

[55] Sau đó, chơi xong một lần, hãy thay đổi ít nhất một điều. Có thể bạn sẽ đổi luật di chuyển, hoặc thêm một cách để người chơi tương tác với nhau. Có thể bạn sẽ đổi vài ô trên bàn chơi. Dù bạn làm gì, vì lý do gì, hãy thay đổi rồi chơi lại. Ghi lại những khác biệt. Thay đổi đó làm game hay hơn hay tệ đi? Một thay đổi này có khiến bạn nghĩ ra thêm những thay đổi khác không? Nếu game tệ đi, bạn sẽ chỉ đổi luật về như cũ, hay đổi tiếp theo một cách khác?

[56] Ở phần sau của khoá học, chúng ta sẽ xem xét kỹ quy trình playtest. Còn bây giờ, tôi chỉ muốn mọi người vượt qua nỗi sợ: “nhỡ tôi chơi game của mình và thấy nó dở tệ thì sao?” Với game bạn thiết kế hôm thứ Hai, khả năng rất cao là nó *đúng là* dở tệ (nghiêm túc đấy, bạn có mong làm ra *Gears of War* tiếp theo trong 15 phút không?). Điều đó hoàn toàn không biến bạn thành “nhà thiết kế tồi”, nhưng nó cho bạn thấy rõ: bạn càng bỏ nhiều thời gian vào một game và càng lặp nhiều vòng, game càng hay lên.

[57] ## Bài học rút ra

[58] Điều quan trọng nhất của buổi hôm nay là bạn càng lặp trên một game nhiều lần, game càng hay. Nhà thiết kế giỏi không thiết kế ra game hay. Họ thường thiết kế ra những game *rất dở*, rồi lặp đi lặp lại cho đến khi game *trở nên* hay.

[59] Điều này dẫn tới hai hệ quả:

[60] - Bạn muốn có một bản mẫu *chơi được* của game càng sớm càng tốt trong quá trình phát triển. Bạn playtest ý tưởng càng sớm, bạn càng có nhiều thời gian để sửa.

[61] - Với cùng một lượng thời gian, một game ngắn và đơn giản sẽ cho trải nghiệm tốt hơn một game dài và phức tạp. Một game mất mười tiếng để chơi hết sẽ cho bạn ít vòng lặp hơn nhiều so với một game chơi xong trong năm phút. Hãy nhớ điều này khi chúng ta bắt đầu Dự án thiết kế ở phần sau của khoá học.

[62] ## Bài chơi về nhà

[63] Trước thứ Hai tuần sau, hãy đọc những bài sau. Tôi sẽ nhắc tới chúng trong bài thứ Hai, khi chúng ta nói về các yếu tố hình thức của game:

[64] - *Challenges for Game Designers*, Chương 2 (Atoms). Chương này là cầu nối giữa thứ Hai tuần trước, khi chúng ta nói về hệ từ vựng phê bình, và thứ Hai tuần sau, khi chúng ta bắt đầu bóc tách khái niệm “game” thành các bộ phận cấu thành.

[65] - *[Formal Abstract Design Tools](http://www.gamasutra.com/features/19990716/design_tools_01.htm)*, của Doug Church. Bài viết này phát triển tiếp từ *I Have No Words* của Costikyan, đưa thêm một số công cụ để chúng ta phân tích và thiết kế game. Dù tác giả dùng nhiều ví dụ từ video game, hãy nghĩ xem các khái niệm cốt lõi trong bài có thể áp dụng cho những loại game khác như thế nào.
