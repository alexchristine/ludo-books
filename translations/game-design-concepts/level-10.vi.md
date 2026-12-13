# Level 10: Kể chuyện phi tuyến tính

Nguyên tác: *Game Design Concepts*, Level 10: Nonlinear Storytelling, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/30/level-10-nonlinear-storytelling/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.

[1] Lần trước, chúng ta đã tìm hiểu một số nguyên lý cơ bản về kể chuyện tuyến tính, được chia sẻ bởi những người làm việc với sách, kịch và phim ảnh. Điều này hoàn toàn ổn và phù hợp với những game có cốt truyện tuyến tính. Nhiều video game vận hành theo cách này, trong đó câu chuyện về cơ bản được kể như một bộ phim chia nhỏ thành từng phần, và người chơi phải hoàn thành từng phân đoạn của game để xem tiếp đoạn phim kế tiếp. Tôi không hề có ý chê bai gì ở đây cả; nhiều game nổi tiếng hoạt động theo kiểu này, và rất nhiều người chơi thấy những game đó cực kỳ cuốn hút. Ngay cả bản thân tôi cũng từng có những lúc mải mê mày mò trong các màn hình phụ để tối ưu hoá tổ đội phiêu lưu của mình, đến mức vợ tôi phải gọi với từ bên kia phòng: “ngừng làm mấy việc đó lại và đi đánh con trùm tiếp theo để cốt truyện còn tiến triển đi chứ!”

[2] Tuy nhiên, không phải mọi game đều như vậy. Như chúng ta đã thấy, các quyết định của người chơi là cốt lõi tạo nên một game. Một số game có phần tự sự mạnh mẽ đan xen chặt chẽ với lối chơi. Với những game này, sẽ hợp lý hơn khi quyết định của người chơi không chỉ ảnh hưởng đến kết cục về mặt cơ chế của game, mà còn tác động đến cả phần tự sự nữa.

[3] Đối với một số nhà thiết kế game, một “câu chuyện tương tác” thực thụ giống như Chén Thánh của ngành game vậy. Trên thực tế, chúng ta thường chưa mang lại được cho người chơi cảm giác rằng họ thực sự đang đóng vai chính trong một câu chuyện hấp dẫn do chính họ tạo ra. Trong quá khứ chúng ta đã kể những câu chuyện tương tác như thế nào, và làm sao để tạo ra những câu chuyện hay hơn trong tương lai? Phần lớn đây vẫn là một bài toán chưa có lời giải trọn vẹn, nhưng ít nhất chúng ta có thể điểm qua những kiến thức cơ bản đã biết, và đó chính là trọng tâm của bài hôm nay.

[4] Lưu ý rằng hầu hết các board game không có phần tự sự gắn kết chặt chẽ, nên toàn bộ cuộc thảo luận này *chủ yếu* liên quan đến tự sự trong video game, cũng như các game nhập vai trên bàn (tabletop RPG). Tuy nhiên, một số [board](http://boardgamegeek.com/boardgame/39339) [game](http://www.boardgamegeek.com/game/10547) [hiện đại](http://www.boardgamegeek.com/game/15987) thực tế đang cố gắng kết hợp trải nghiệm board game trên bàn với trải nghiệm của game nhập vai, bao gồm cả các yếu tố cốt truyện mà người chơi bắt buộc phải tương tác như một phần của lối chơi.

[5] ## Thông báo khoá học

[6] Tôi sẽ tham dự [SIGGRAPH](http://www.siggraph.org/s2009/) suốt tuần tới. Dù sẽ cố gắng hết sức để đăng bài đúng hạn, nhưng có thể tôi sẽ không phản hồi email nhanh được và việc duyệt bình luận trên blog hay tài khoản diễn đàn mới cũng có thể chậm trễ, mong các bạn thông cảm. Tất nhiên, nếu bạn cũng có mặt ở đó, cứ thoải mái đến chào hỏi trực tiếp – tôi sẽ có bài nói chuyện vào sáng thứ Hai về kết quả của sự kiện Global Game Jam.

[7] ## Bài đọc

[8] Hãy đọc các tài liệu sau:

[9] - *[A Point of View](http://www.theinspiracy.com/ArPOV.htm)*, của Noah Falstein. Chúng ta nói về góc nhìn của một câu chuyện là “ngôi thứ nhất” hay “ngôi thứ ba” – và chúng ta cũng nói về góc nhìn của một video game bằng những thuật ngữ tương tự (bắn súng góc nhìn thứ nhất, hành động lén lút góc nhìn thứ ba, v.v.). Rất dễ lầm tưởng rằng hai khái niệm này tương đương nhau, nhưng thực tế không phải vậy. Bài viết này sẽ làm rõ sự khác biệt đó.

[10] - *[Diversity in Game Narrative](http://onlyagame.typepad.com/only_a_game/2005/08/diversity_in_ga.html)*, của Chris Bateman. Đây là bản tóm tắt ngắn gọn về các loại cấu trúc cốt truyện khác nhau thường gặp trong game.

[11] - *Challenges for Game Designers*, Chương 13 (Designing a Game to Tell a Story). Chương ngắn này bao quát chủ đề hôm nay và cũng có thể dùng để ôn lại một số nội dung từ buổi trước.

[12] ## Các loại cốt truyện

[13] Chúng ta có thể phân loại sơ bộ các cốt truyện khác nhau dựa trên cấu trúc tổng thể của chúng. Cấu trúc này được quyết định bởi việc người chơi có những lựa chọn nào, các lựa chọn đó mở hay gò bó ra sao, và chúng tác động thế nào đến cả diễn biến câu chuyện lẫn cái kết cuối cùng. Mỗi cấu trúc đều có ưu điểm và nhược điểm riêng, chúng ta sẽ bàn luận ngay dưới đây.

![Sơ đồ cốt truyện tuyến tính](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/storylinear.jpg)

[14] *Tuyến tính (Linear)*

[15] Cốt truyện tuyến tính là kiểu tự sự truyền thống, được lồng thêm một số yếu tố lối chơi nhưng các yếu tố này không làm thay đổi cốt truyện. Trong trường hợp này, cốt truyện và lối chơi bắt buộc phải là hai thực thể tách biệt, bởi cốt truyện không có lựa chọn còn lối chơi thì phải bao gồm việc ra quyết định dưới một hình thức nào đó (nếu không thì đó chỉ là một câu chuyện chứ không phải game). Chúng có thể liên kết với nhau về mặt chủ đề, và cốt truyện có thể ảnh hưởng đến lối chơi (chẳng hạn khi một tình tiết cốt truyện được kịch bản hoá sẵn xảy ra, nó sẽ kích hoạt một hiệu ứng lối chơi mới), nhưng lối chơi không thể ảnh hưởng ngược lại cốt truyện vì chỉ có duy nhất một cốt truyện.

[16] Cốt truyện tuyến tính có một ưu điểm lớn vượt trội so với mọi cấu trúc cốt truyện khác: rất dễ áp dụng các kỹ thuật kể chuyện truyền thống vốn đã được phát triển qua hàng ngàn năm. Một câu chuyện như vậy có thể tạo ra tác động cảm xúc mạnh mẽ – bằng chứng là chúng ta *vẫn* nhắc đến cái chết của Floyd trong *Planetfall* và cái chết của Aerith trong *Final Fantasy 7* như những khoảnh khắc kinh điển trong lịch sử tự sự game… mặc dù cả hai sự kiện đó đều không nằm dưới sự kiểm soát của người chơi.

[17] Nhược điểm rõ ràng của cốt truyện tuyến tính là do thiếu vắng các quyết định, chúng không mang nhiều tính chất của một game. Như đã nêu trên, tồn tại một rào cản tự nhiên giữa cốt truyện tuyến tính và cơ chế game, điều này giới hạn tầm ảnh hưởng mà câu chuyện có thể tạo ra.

![Sơ đồ cốt truyện phân nhánh](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/storybranching.jpg)

[18] *Phân nhánh (Branching)*

[19] Điều đầu tiên và hiển nhiên nhất cần làm với một cốt truyện tuyến tính, nếu chúng ta muốn thêm các quyết định vào, là đặt các điểm lựa chọn tại nhiều vị trí khác nhau. Khi người chơi đi đến một điểm nhất định, họ quyết định phải làm gì, và sau đó câu chuyện sẽ rẽ sang một trong số các nhánh tiếp diễn cho đến khi gặp một điểm lựa chọn khác. Một ví dụ là game cổ điển *Phantasy Star III* trên hệ máy Sega Genesis; hai lần trong game, nhân vật chính được chọn cưới một trong hai cô gái (và sau đó câu chuyện tiếp tục sang thế hệ nhân vật kế tiếp), dẫn đến tổng cộng bốn nhánh, mỗi nhánh có cốt truyện riêng và cái kết riêng.

[20] Cốt truyện phân nhánh có ưu điểm là mang tính tương tác. Nếu bạn đưa vào một số lượng lựa chọn đủ lớn và các lựa chọn đó bao quát được mọi thứ người chơi muốn làm, game có thể phản hồi một cách thuyết phục trước vô số quyết định của người chơi. Thoạt nhìn, đây có vẻ là giải pháp tối thượng cho tự sự trong game vì nó có thể xử lý hầu như mọi tình huống.

[21] Tuy nhiên, có một nhược điểm lớn khi sử dụng cốt truyện phân nhánh: nó rất tốn kém! Chỉ với hai điểm lựa chọn (vốn không hề nhiều), đội ngũ biên kịch của *Phantasy Star III* đã phải viết tới bốn câu chuyện. Điểm lựa chọn thứ ba sẽ buộc họ phải viết tám câu chuyện, và chỉ cần đưa vào vỏn vẹn mười điểm lựa chọn thôi là đã đòi hỏi phải viết tới 1024 câu chuyện! Hãy thử nghĩ đến số lượng quyết định bạn đưa ra với tư cách người chơi trong một game chiến thuật thông thường, và bạn sẽ thấy khối lượng công việc để viết một cốt truyện phân nhánh có thể nhanh chóng phình to đến mức không thể kiểm soát nổi.

[22] Tệ hơn nữa, hãy lưu ý rằng một người chơi đi hết game một lần thậm chí sẽ không bao giờ thấy được phần lớn nội dung. Nó đòi hỏi phải chơi lại nhiều lần chỉ để xem hết mọi ngã rẽ của câu chuyện… và ngay cả khi đó, người chơi vẫn phải tự quyết định đâu mới là câu chuyện “thật” và đâu là những dòng thời gian thay thế thực chất chưa từng xảy ra. (Nếu các nhà phát triển có ý định làm phần tiếp theo cho game, họ cũng sẽ phải đau đầu giải quyết vấn đề này.)

![Sơ đồ cốt truyện song song](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/storyparallel.jpg)

[23] *Nhánh song song (Parallel Paths)*

[24] Đây là từ của Bateman dùng để chỉ một cốt truyện phân nhánh nhưng tự thu hẹp lại về chính nó, cho phép người chơi đưa ra các lựa chọn nhưng sau đó gom tất cả các nhánh đó lại vào một số sự kiện bắt buộc. Chẳng hạn, trong *Silent Hill*, có một vài lựa chọn người chơi có thể thực hiện để thúc đẩy câu chuyện hoặc hé lộ thêm một số tình tiết phụ dọc đường, và những điều này sẽ ảnh hưởng đến cái kết. Tuy nhiên, có những sự kiện nhất định mà người chơi buộc phải trải qua bất kể họ đã làm hay chưa làm những gì khác.

[25] Cấu trúc nhánh song song giải quyết được bài toán của tự sự phân nhánh bằng cách giữ lại ưu điểm từ các quyết định của người chơi trong khi vẫn duy trì tổng dung lượng cốt truyện ở mức quản lý được. Vì vậy, thoạt đầu, *đây* dường như mới là cấu trúc cốt truyện tối thượng.

[26] Như bạn có thể đoán ra, vẫn còn một vấn đề: vì người chơi bị ép phải đi qua những sự kiện nhất định, toàn bộ đường dây cốt truyện giờ đây về bản chất lại trở thành tuyến tính. Chúng ta đã đánh mất cảm giác của người chơi rằng họ đang dẫn dắt câu chuyện, bởi dù họ có làm gì đi nữa thì vẫn có những phần của câu chuyện luôn diễn ra y hệt nhau.

[27] Một giải pháp tiềm năng là để các quyết định của người chơi làm thay đổi cái kết của game. Người chơi vẫn có thể trải qua cùng một đường dây cốt truyện, nhưng kết cục cuối cùng sẽ được định đoạt bởi những lựa chọn họ đã đưa ra. Tiếc thay, điều đó đồng nghĩa với việc mối quan hệ nhân quả rất dễ bị đánh mất – các quyết định của người chơi (theo đúng định nghĩa) chỉ lộ rõ kết quả ở tận phút cuối cùng, và thường thì không rõ người chơi đã làm gì để dẫn đến một cái kết cụ thể nào đó.

[28] Và chúng ta vẫn vướng phải vấn đề là người chơi phải chơi lại toàn bộ game nhiều lần chỉ để xem được tất cả các cái kết.

![Sơ đồ cốt truyện đan tuyến](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/storythreaded.jpg)

[29] *Đan mạch (Threaded)*

[30] Đây là thuật ngữ của Bateman dùng để mô tả những cốt truyện được chia thành các mảnh nhỏ, có thể gồm nhiều tuyến truyện diễn ra cùng lúc, giao nhau hoặc không giao nhau. Người chơi sau đó sẽ tự chọn đi theo tuyến nào và theo trình tự nào. Một ví dụ của dạng này là *World of Warcraft*, nơi người chơi có thể nhận bất kỳ nhiệm vụ nào trong số nhiều nhiệm vụ để thúc đẩy các mảng khác nhau của câu chuyện. Một ví dụ khác là dòng game *Elder Scrolls* (như *Morrowind* và *Oblivion*), nơi người chơi có thể theo đuổi những tuyến cốt truyện nhất định dựa trên cách họ muốn phát triển nhân vật, đồng thời bắt gặp các nhiệm vụ hoặc tuyến truyện phụ khác để chọn theo đuổi (hoặc bỏ qua) trên đường đi, và các tuyến truyện phụ này có thể có hoặc không có tác động riêng lên mạch truyện chính.

[31] Ưu điểm của tự sự đan mạch là tính biểu đạt cực kỳ cao. Bạn có thể có nhiều tuyến truyện diễn ra đồng thời, giống như các bộ phim phi tuyến tính như *Pulp Fiction* hay *Love, Actually* (ngoại trừ việc, khác với những bộ phim đó, các tuyến truyện ở đây tiến triển theo ý định của người chơi).

[32] Ngoài ra, câu chuyện có thể có nhiều điểm mở đầu, phần giữa và cái kết, nhưng người chơi có quyền tiếp cận tất cả và có thể đẩy tiến độ của bất kỳ tổ hợp nào theo bất kỳ thứ tự nào, nhờ vậy cuối cùng chúng ta cũng giải quyết được vấn đề ép chơi lại. Người chơi có thể thấy mọi thứ cần thấy chỉ trong một lần chơi duy nhất, nếu họ đủ kỹ lưỡng.

[33] Như bạn có thể đoán ra, ở đây vẫn tồn tại vấn đề. Thứ nhất, vì một số sự kiện có thể ảnh hưởng đến các sự kiện khác, việc kiểm thử toàn bộ các lộ trình khả dĩ xuyên suốt câu chuyện thậm chí còn phức tạp hơn cả tự sự phân nhánh. (Đối với dân mê lập trình, một cốt truyện phân nhánh với hai lựa chọn tại mỗi điểm rẽ có độ phức tạp là O(N^2), trong khi một tự sự đan mạch có khả năng lên tới O(N!). Đúng vậy, *giai thừa* đấy.)

[34] Việc viết một tự sự đan mạch rất khó, bởi các sự kiện có thể xảy ra theo bất kỳ thứ tự nào, dẫn đến nguy cơ người chơi làm những việc theo một trình tự vô lý (ví dụ, có thể họ được giao nhiệm vụ ám sát một thủ lĩnh phe địch giữa lúc chiến tranh, *trước* khi cuộc chiến thực sự nổ ra, hoặc *sau* khi cuộc chiến đã kết thúc). Người viết cốt truyện phải hết sức cẩn trọng để chỉ cho phép tiếp cận một số sự kiện cốt truyện nhất định khi bối cảnh thực sự hợp lý. Việc theo dõi tất cả các biến số quyết định xem khi nào một sự kiện cốt truyện được kích hoạt hay không có thể trở nên cực kỳ rắc rối rất nhanh.

[35] Cuối cùng, một tự sự đan mạch đối mặt với rủi ro làm người chơi bối rối, nếu có quá nhiều tuyến truyện diễn ra đồng thời tại một thời điểm và người chơi không nhận ra ngay mối liên hệ giữa chúng. Đây cũng là mối nguy thường gặp ở những cuốn sách và bộ phim cố gắng kể nhiều câu chuyện cùng một lúc.

![Sơ đồ cốt truyện động](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/storydynamic.jpg)

[36] *Tự sự hướng đối tượng động (Dynamic Object-Oriented Narrative)*

[37] Cấu trúc cuối cùng này là thuật ngữ của Bateman mà theo như tôi biết, ông đã sáng tạo ra để mô tả game *[Façade](http://www.interactivestory.net/)* (mà bạn nhất định nên tải về và chơi thử nếu chưa từng biết đến). Ý tưởng ở đây là có nhiều mẩu chuyện nhỏ, mỗi mẩu chuyện có khả năng sở hữu nhiều điểm vào và nhiều điểm thoát. Điểm thoát của một mẩu chuyện nhỏ có thể dẫn tới một cái kết cuối cùng, *hoặc* dẫn sang một mẩu chuyện nhỏ khác. Các mẩu chuyện nhỏ này có thể được hình dung như các “chương” trong một cuốn sách hoặc các “hồi” trong một vở kịch (ngoại trừ việc bạn có thể không “đọc” hết tất cả các chương hoặc đọc chúng theo một thứ tự khác đi, tuỳ thuộc vào những lựa chọn bạn đưa ra và cách bạn thoát khỏi từng chương).

[38] Kiểu cốt truyện này sở hữu những ưu điểm của cấu trúc nhánh song song, nhưng lại không bị gò bó bởi một đường dây cốt truyện tuyến tính. Mỗi mẩu chuyện nhỏ có những lựa chọn riêng, và bản thân tập hợp tổng thể các mẩu chuyện nhỏ đó vận hành như một câu chuyện phân nhánh hoặc nhánh song song quy mô lớn hơn. Từng mẩu chuyện nhỏ riêng lẻ đều tự khép kín, điều này giúp giảm bớt thời gian cần thiết để viết trọn vẹn toàn bộ câu chuyện.

[39] Kiểu cốt truyện này có hai nhược điểm. Thứ nhất là nó vẫn vướng phải vấn đề ép chơi lại: người chơi phải chơi nhiều lần mới thấy được hết tất cả các ngã rẽ cốt truyện (đó có lẽ là lý do tại sao *Façade* chỉ cần kéo dài khoảng mười đến hai mươi phút, chứ không phải mười hay hai mươi tiếng). Đây cũng là một cấu trúc mang tính thử nghiệm cao, nên chúng ta vẫn chưa có đủ số lượng game để thực sự phân tích xem điều gì hiệu quả và điều gì không ở hình thức này. Bản thân *Façade* cũng phải cần tới hai anh chàng có bằng Tiến sĩ Khoa học Máy tính để phát triển, nên đây không phải là kiểu cấu trúc cốt truyện dễ tiếp cận đối với một người viết kịch bản truyền thống.

[40] ## Góc nhìn

[41] Góc quay camera trong video game nhìn chung là góc nhìn thứ nhất hoặc góc nhìn thứ ba.

[42] *Góc nhìn camera*

[43] Góc nhìn thứ nhất có nghĩa là camera về cơ bản được gắn chặt vào trán của nhân vật chính và nhìn thẳng về phía trước. Người chơi nhìn thấy những gì nhân vật nhìn thấy. Điều này có thể tạo ra cảm giác kết nối sâu sắc hơn với nhân vật chính, bởi nói một cách hình tượng thì người chơi đang ở bên trong đầu của nhân vật. Nhược điểm là đây không *thực sự* là góc nhìn thứ nhất, vì tầm nhìn ngoại vi của một người bình thường rộng hơn màn hình (và một người bình thường có thể quay đầu nhanh hơn camera góc nhìn thứ nhất thông thường trong video game), đôi khi điều này có thể phá vỡ sự đắm chìm đối với những người chơi chưa quen với các giới hạn này.

[44] Ở góc nhìn camera thứ ba, người chơi thay vào đó sẽ nhìn *vào* nhân vật chính, thường là từ góc độ phía sau vai nên bạn thường thấy lưng của nhân vật. Cách này mang lại tầm nhìn bao quát hơn về khu vực xung quanh và thực tế hơn xét trên phương diện cung cấp cho người chơi những thông tin thị giác mà nhân vật đáng lẽ phải có. Tất nhiên, việc lúc nào cũng nhìn *vào* nhân vật chính sẽ mang lại cảm giác tách biệt – bạn không thể tự nhìn thấy lưng *của chính mình* nếu không có gương hỗ trợ, nên góc nhìn camera này là một lời nhắc nhở rằng nhân vật chính không phải là bạn.

[45] Kết hợp điều này với luận điểm của McCloud về biểu tượng (icons) so với tính tả thực (realism) (từ buổi trước), chúng ta có thể đoán rằng một nhân vật ở góc nhìn thứ nhất gần với một biểu tượng hơn và thường phát huy tốt hơn với vai trò là một nhân vật “tờ giấy trắng” để người chơi phóng chiếu cá tính của riêng họ lên đó, trong khi một nhân vật ở góc nhìn thứ ba được khắc hoạ tả thực thì nên có sự xây dựng tính cách (characterization) rõ nét.

[46] Góc nhìn camera thứ hai, nếu tồn tại, sẽ là loại camera dành toàn bộ thời gian nhìn thẳng vào nhân vật chính từ phía trước. Không cần phải nói cũng biết, điều này sẽ gây rối rắm trong đại đa số các game. Thứ gần giống nhất mà tôi từng thấy là một game console ít người biết tới, *Robot Alchemic Drive*, nơi bạn điều khiển một nhân vật con người (ở góc nhìn thứ ba) và nhân vật này đến lượt mình lại điều khiển một con robot khổng lồ bằng điều khiển từ xa (ở góc nhìn thứ hai). Xét ở khía cạnh con robot là nhân vật chính, game này sử dụng camera góc nhìn thứ hai để điều khiển.

[47] *Góc nhìn tự sự*

[48] Chúng ta cũng dùng các cụm từ “ngôi thứ nhất” và “ngôi thứ ba” khi bàn luận về văn học. Ở lĩnh vực đó, chúng hoạt động hơi khác một chút.

[49] Câu chuyện ngôi thứ nhất là khi câu chuyện được kể từ chính điểm nhìn của người kể chuyện. Nhân vật chính trò chuyện trực tiếp với độc giả, kể cho bạn nghe câu chuyện về những gì đã xảy ra với họ.

[50] Câu chuyện ngôi thứ ba, vốn phổ biến hơn, là khi câu chuyện được kể từ một góc nhìn bên ngoài (rất giống một máy quay phim thông thường, nơi góc nhìn chỉ đóng vai trò như một “con ruồi đậu trên tường” chứ không phải điểm nhìn của một nhân vật thực thụ). Dạng này có thể là “ngôi thứ ba toàn tri” (third-person omniscient), nơi độc giả có thể thấy mọi chuyện xảy ra và thậm chí nghe được suy nghĩ của nhiều nhân vật, hoặc “ngôi thứ ba hạn tri” (third-person limited), nơi một số thông tin (chẳng hạn như suy nghĩ của nhân vật) bị giấu khỏi độc giả.

[51] Một loại truyện hiếm gặp trong văn học là ngôi thứ hai, nơi câu chuyện được kể từ điểm nhìn *của độc giả*. Kiểu truyện này hiếm gặp vì rất khó viết sao cho thuyết phục.

[52] Có lẽ lúc này bạn đang nhận ra rằng **hầu như mọi tự sự trong game đều được kể ở ngôi thứ hai**. Điều này xảy ra bất cứ khi nào người chơi điều khiển nhân vật chính, vốn chiếm phần lớn thời lượng chơi.

[53] Và đây là một lý do nữa giải thích tại sao việc kể chuyện trong game lại khó đến vậy.

[54] ## Nhân vật tương tác

[55] Đôi khi, đường dây cốt truyện tổng thể của game là cố định và tuyến tính, nhưng có một số lượng nhân vật (cụ thể là “nhân vật không phải người chơi”, gọi tắt là NPC) mà người chơi có thể tương tác cùng. Trong video game, nơi các mối quan hệ giữa người với người bắt buộc phải được lượng hoá, có hai cách phổ biến để xử lý các NPC và mối quan hệ của họ với người chơi.

[56] *Cờ hiệu (Flags)*

[57] Một “cờ hiệu” trong ngữ cảnh này chỉ đơn giản là một giá trị nhị phân (có-hoặc-không). Một hành động đã xảy ra hoặc chưa xảy ra. Người chơi đã nói chuyện hoặc chưa nói chuyện với một NPC nhất định, và nếu có, họ đã chọn hoặc không chọn một nhánh hội thoại cụ thể. Hệ quả là một số NPC hoặc tuỳ chọn hội thoại mới nhất định có thể xuất hiện hoặc biến mất.

[58] Ưu điểm của cờ hiệu là cách làm này rất đơn giản. Mọi thứ hoặc là xảy ra, hoặc là không, khiến cho logic điều khiển các nhân vật khá dễ theo dõi. Nó cũng dễ triển khai bằng mã lệnh; các lập trình viên có thể xử lý logic nhị phân một cách dễ dàng.

[59] Nhược điểm là các nhân vật này không có nhiều chiều sâu, nếu mọi thứ chỉ có trắng và đen mà không có các sắc độ xám ở giữa. Bạn *có thể* tăng thêm độ phức tạp bằng cách kết hợp nhiều giá trị nhị phân (“chỉ cho Aragorn xuất hiện *nếu* Frodo chọn đi tới quán Prancing Pony *và* cậu ta tránh được việc bị Ringwraith bắt giữ *và* cậu ta đeo chiếc Nhẫn vào”) nhưng đến lúc này mọi thứ sẽ trở nên rắc rối để theo dõi, làm giảm đi lợi ích về sự đơn giản đã đề cập ở trên.

[60] *Độ thiện cảm (Affinity)*

[61] Thay vì sự phân đôi có/không, hãy dùng các giá trị số để đo lường những thứ như mức độ yêu mến hay căm ghét của một nhân vật đối với nhân vật khác. Nếu bạn cần quyết định xem một NPC có hành xử theo một cách nhất định hay không, hãy kiểm tra xem giá trị thiện cảm của họ đã vượt qua một ngưỡng nào đó chưa. (Trong các game nhập vai trên bàn, người ta cũng thường thêm yếu tố tung xúc xắc vào, để mọi chuyện có thể xảy ra hoặc không dựa một phần vào sự may rủi.)

[62] Ưu điểm của hệ thống độ thiện cảm là nó vẫn khá đơn giản, có thể xử lý độ phức tạp cao hơn hệ thống cờ hiệu, và giàu tính biểu đạt hơn nhiều.

[63] Tuy nhiên, bạn phải cẩn thận với các hệ thống độ thiện cảm. Có một mối nguy là tạo ra một hệ thống rất mập mờ (nơi người chơi không thể hiểu nổi tại sao một nhân vật lại hành xử theo cách đó), đặc biệt nếu có nhiều biến số thiện cảm hoặc một lượt tung xúc xắc ngẫu nhiên được đưa vào để định đoạt kết cục. Nói ngắn gọn, rất khó để làm cho kiểu hệ thống này đạt được “cảm giác đúng đắn” nếu không trải qua *rất nhiều* lần playtest.

[64] ## Hội thoại nhân vật

[65] Một số game tích hợp hệ thống hội thoại, nơi người chơi được cung cấp các lựa chọn về lời thoại, và sau đó NPC mà họ đang trò chuyện sẽ phản hồi lại.

[66] Các hệ thống hội thoại có thể được hình dung theo cách tương tự như các hệ thống tự sự trong game. Một cuộc hội thoại có thể là:

[67] - Tuyến tính. Tôi bước tới chỗ một NPC và chọn lệnh “Nói chuyện”. Họ nói cho tôi biết một điều gì đó. Thế là hết.

[68] - Phân nhánh. Tôi bắt đầu một cuộc trò chuyện. NPC nói một câu, và tôi được cung cấp một loạt lựa chọn phản hồi. Dựa trên phản hồi của tôi, NPC có thể nói điều gì đó khác và sau đó đưa ra cho tôi một bộ lựa chọn phản hồi hoàn toàn mới.

[69] - Song song. Tôi bắt đầu một cuộc trò chuyện. NPC nói một câu, và tôi được cung cấp một loạt lựa chọn phản hồi, rồi họ đáp lại, cứ thế tiếp tục. Tuy nhiên, có nhiều tổ hợp phản hồi khác nhau đều có thể dẫn tôi đến cùng một kết cục.

[70] - Đan mạch. Tôi bắt đầu một cuộc trò chuyện, và được cung cấp một tập hợp các cách mở đầu khác nhau. NPC phản hồi lại những gì tôi nói, và mỗi hành động tôi thực hiện trong cuộc trò chuyện có thể mở ra những nhánh hội thoại mới đồng thời đóng lại những mạch hội thoại cũ không còn phù hợp nữa.

[71] - Động. Tôi trải qua một cuộc hội thoại phân nhánh hoặc song song. Tuỳ thuộc vào kết cục, tôi bước sang một cuộc hội thoại mới (hoặc một vùng khám phá mới ngay trong cuộc hội thoại hiện tại).

[72] Việc viết lời thoại theo từng phương pháp này có độ khó tỷ lệ thuận với việc viết cốt truyện theo từng hình thức tương ứng.

[73] ## Xây dựng nhân vật hay

[74] Một số nhân vật trong truyện là nhân vật “tròn” (round) – họ có nhiều khía cạnh, một tính cách sâu sắc với nhiều tầng lớp, được khắc hoạ chi tiết và phát triển xuyên suốt câu chuyện.

[75] Những nhân vật khác lại là nhân vật “phẳng” (flat) (hoặc “nông”) – họ rất đơn giản, không có tính cách quá sâu sắc (ít nhất là ở phần khán giả có thể thấy), và không phát triển hay thay đổi nhiều (nếu không muốn nói là không hề thay đổi).

[76] Thông thường, nếu chúng ta nói một nhân vật bị “phẳng” thì nghe có vẻ hơi chê bai. Liệu nhân vật phẳng có phải lúc nào cũng tệ trong các câu chuyện không? Tôi không nghĩ vậy; không phải mọi nhân vật đều cần phải phức tạp, sâu sắc hay được khắc hoạ rõ nét. Ngay cả trong các vở kịch của Shakespeare, một số nhân vật phụ cũng là nhân vật phẳng (tôi đang nói *hai người* đấy, Rosencrantz và Guildenstern), nhưng ít nhất thì nhân vật chính diện và phản diện chính phải là nhân vật tròn.

[77] Một quy tắc kinh nghiệm là nhân vật nên phát triển theo thời gian khi chúng ta dõi theo họ xuyên suốt câu chuyện. Hệ quả là, các nhân vật phụ với rất ít “thời lượng lên hình” có thể phẳng vì đằng nào họ cũng không có nhiều thời gian để phát triển; còn những nhân vật xuất hiện thường xuyên nhất (thường là các nhân vật chính) thì phải có sự phát triển đáng kể. Một nhân vật chính phẳng có lẽ không phải là ý hay nếu bạn đang cố gắng tạo ra một nhân vật ấn tượng.

[78] *Nguyên mẫu (Archetypes) so với Rập khuôn (Stereotypes)*

[79] Đây là một câu hỏi tôi từng gặp trong một buổi phỏng vấn xin việc: hãy mô tả hai thuật ngữ “nguyên mẫu” và “rập khuôn” cùng sự khác biệt giữa chúng.

[80] McKee nói rằng câu chuyện là về hình thức (forms), chứ không phải công thức (formulas). Nguyên mẫu là hình thức; rập khuôn là công thức.

[81] “Kẻ phản diện” (Villain) là một nguyên mẫu. Còn gã ác nhân kiểu Snidely Whiplash, hay vuốt ria mép, đội mũ chóp cao, khoác áo choàng đen và độc ác thuần tuý chỉ để cho vui là một sự rập khuôn.

[82] Nguyên mẫu rất hữu ích. Chúng cho phép chúng ta kể một câu chuyện với những nhân vật đáng tin cậy, khớp với các hình thức quen thuộc. Rập khuôn thì bị lạm dụng quá mức, và thường khiến câu chuyện trở nên *kém* thuyết phục hơn bởi khán giả đã thấy những nhân vật y hệt thế này trước đây trong các câu chuyện khác rồi, nên họ không thấy có gì độc đáo cả. Nhìn chung, hãy tránh sự rập khuôn, trừ khi có lý do thực sự chính đáng (chẳng hạn như câu chuyện của bạn là một tác phẩm nhại (parody) đang chế giễu một kiểu nhân vật rập khuôn cụ thể nào đó).

[83] *Tam giác Freytag*

[84] [Có thể bạn đã từng thấy sơ đồ này](http://en.wikipedia.org/wiki/Dramatic_structure) trong giờ văn ở trường phổ thông. Ý tưởng là các câu chuyện bắt đầu với một chút phần mở đầu (exposition) để thiết lập tông giọng, sau đó có phần thắt nút / hành động dâng cao (rising action) khi mọi thứ trở nên căng thẳng hơn, rồi đạt đến một dạng cao trào (climax) nào đó (một trận chiến cuối cùng hoặc cuộc đối đầu trực diện, v.v.), sau đó là phần mở nút / hành động hạ nhiệt (falling action) và giải quyết vấn đề (resolution) ở cuối khi câu chuyện đi đến hồi kết.

[85] Lưu ý rằng điều này không chỉ đúng với cốt truyện, mà còn đúng với cả lối chơi nữa. Game có phần mở đầu (chúng ta gọi đó là “đoạn phim mở màn” và “màn hướng dẫn”), hành động dâng cao (phần lớn thời lượng game), cao trào (trận đấu trùm cuối), hành động hạ nhiệt (thỉnh thoảng là một phân đoạn sau trận chiến như chạy thoát khỏi toà nhà trong thời gian giới hạn trước khi nó phát nổ), và giải quyết vấn đề (đoạn phim kết thúc).

[86] Bạn sẽ tạo ra một trải nghiệm kịch tính hơn nếu đường cong kịch tính của cốt truyện và lối chơi được căn chỉnh thẳng hàng và đồng bộ với nhau. Điều này khó hơn nhiều so với vẻ ngoài ban đầu; trong nhiều game, phần khó nhất của lối chơi lại rơi vào khoảng giữa game, khi kẻ địch và thử thách ngày càng mạnh lên nhưng bạn vẫn chưa tìm thấy vũ khí và kỹ năng mới để cường hoá bản thân nhằm bù đắp lại. Khi người chơi trở nên mạnh hơn và chơi giỏi hơn, thử thách của game thường *giảm dần* theo thời gian, ngay cả khi mức độ căng thẳng của cốt truyện đang *tăng lên*. Bạn có thể nhận ra những game kiểu này khi trận đấu trùm cuối được giới thiệu với bầu không khí cực kỳ kịch tính và đầy điềm gở, nhưng sau đó người chơi lại giành chiến thắng chỉ sau vài giây vung kiếm – điều đó tạo cảm giác hụt hẫng (anticlimactic) và không mấy thuyết phục.

[87] Nói ngắn gọn, khi cân bằng game của mình, hãy chú ý đến cốt truyện và xem liệu tính kịch tính của cốt truyện có tương xứng với những khoảnh khắc kịch tính trong lối chơi hay không.

[88] ## Nó vẫn là một game

[89] Hãy nhớ rằng, với tư cách là một nhà thiết kế game, bạn vẫn đang làm ra một *game* chứ không phải một *câu chuyện*. Trong hầu hết các trường hợp, cốt truyện không nên cản trở lối chơi. Ít nhất thì bạn cũng nên cực kỳ thận trọng khi bị cám dỗ phải nhượng bộ về mặt lối chơi chỉ để phục vụ cốt truyện, hoặc khi bạn định nhồi nhét cho người chơi quá nhiều đoạn cốt truyện không có tính tương tác.

[90] Khi viết phần tự sự cho một game, hãy thường xuyên quay trở lại với thẩm mỹ cốt lõi của bạn – tầm nhìn tổng thể về trải nghiệm tối ưu mà game của bạn sẽ mang lại – và đảm bảo rằng câu chuyện đó hỗ trợ cho tầm nhìn ấy!

[91] ## Bài học rút ra

[92] Có rất nhiều cách để lấy một câu chuyện tuyến tính truyền thống và biến nó trở nên giàu tính tương tác hơn. Tất cả những cách này đều có ưu điểm và nhược điểm. Nếu Chén Thánh của một câu chuyện tương tác hoàn chỉnh thực sự có thể đạt tới, thì chúng ta vẫn chưa khám phá ra cách làm điều đó.

[93] Nhưng chúng ta nên tiếp tục cố gắng, và khám phá những hình thức cốt truyện phi tuyến tính đa dạng vốn đặc biệt phù hợp với game.

[94] ## Bài đọc

[95] Nếu có thời gian, trước khi bắt đầu phần Bài chơi về nhà bên dưới, vui lòng dành chút thời gian đọc ít nhất năm bài đăng khác ở cùng cấp độ kỹ năng với bạn từ thử thách *Pente* ở Level 9 (được đăng trên [diễn đàn](http://gamedesignconcepts.aceboard.com/)), và cũng đọc ít nhất năm bài đăng khác ở cấp độ kỹ năng *cao hơn* bạn (trừ khi bạn đã đăng bài ở mức Kim cương đen). Hãy hoàn thành việc này vào hoặc trước thứ Hai, ngày 3 tháng 8, lúc 12 giờ trưa giờ GMT.

[96] Khi đọc, hãy chú ý đến sự đa dạng trong các câu trả lời mà bạn thấy. Bạn có nhận ra chủ đề nào lặp đi lặp lại không, hay trải nghiệm của mọi người hoàn toàn khác nhau? Tại sao bạn lại nghĩ như vậy? Hãy suy ngẫm về điều này.

[97] ## Ôn tập giữa kỳ

[98] Cuối tuần này bạn được nghỉ ngơi: không có bài chơi về nhà. Nếu khoá học này được giảng dạy trên giảng đường, giờ này bạn sẽ có một bài kiểm tra giữa kỳ mang về nhà. Nhưng tôi không có thời gian cũng như hứng thú để chấm 1400 bài thi, hay soạn ra một loạt câu hỏi riêng biệt. Thay vào đó, tôi cung cấp bản tóm tắt ngắn gọn này về những gì chúng ta đã học. Thứ Hai tuần tới, chúng ta sẽ chuyển từ các cuộc thảo luận thiên về lý thuyết về những yếu tố tạo nên một game cuốn hút, sang công việc thiên về thực hành là trực tiếp thiết kế một game phi kỹ thuật số nguyên bản từ con số không và đưa nó đi qua toàn bộ quy trình từ ý tưởng đến hoàn thiện.

[99] Chúng ta đã đi được một chặng đường dài chỉ trong vòng năm tuần, và với những ai đã theo kịp tiến độ, tôi xin ngả mũ thán phục các bạn. Chúng ta đã đi qua hầu hết những kiến thức cơ bản về cách thiết kế một game. Cụ thể, chúng ta đã thảo luận về:

[100] - Tầm quan trọng của việc sở hữu một hệ thống từ vựng phê bình để bàn luận về game, cùng với sự thừa nhận rằng chúng ta vẫn chưa có một hệ từ vựng nào thực sự phát triển hoàn chỉnh.

[101] - Có rất nhiều định nghĩa về từ “game”… nhưng nhìn chung chúng thường quá rộng, quá hẹp, hoặc mắc cả hai lỗi đó. Hầu hết các game đều bao gồm luật chơi, mục tiêu, xung đột, việc ra quyết định, “Vòng tròn ma thuật”, việc không tạo ra lợi ích vật chất ròng, và một kết cục bất định. Hầu hết các game là các hoạt động, mang tính tự nguyện, mang tính giả tưởng (make believe), là các hệ thống khép kín, là sự tái hiện hoặc mô phỏng, và là một loại hình nghệ thuật.

[102] - Tính chủ định của người chơi (khả năng người chơi hình thành một kế hoạch và thực hiện nó thông qua các hệ thống của game) đòi hỏi phản hồi rõ ràng, và thường xung đột với tự sự tuyến tính.

[103] - Có rất nhiều các yếu tố hình thức của game: người chơi, mục tiêu, luật chơi, tài nguyên, v.v. Mỗi yếu tố đều phải được thiết kế một cách có chủ đích, và việc bắt đầu từ các yếu tố hình thức khi phân tích một game có sẵn cũng rất hữu ích.

[104] - Game là những hệ thống. Chúng phải được vận hành (tức là được chơi và trải nghiệm) thì mới có thể được thấu hiểu trọn vẹn.

[105] - Game đòi hỏi luật chơi cho việc thiết lập ban đầu, diễn tiến cuộc chơi, và phân định kết cục.

[106] - Cơ chế là luật chơi của game. Khi được vận hành trong lúc chơi, chúng dẫn tới Động lực (dynamics), hay chính là diễn biến chơi thực tế của game. Các động lực này tạo ra tác động về mặt tinh thần và cảm xúc lên người chơi, tức là Thẩm mỹ của game. Nhà thiết kế chỉ tạo ra Cơ chế, thiết kế từ “trong ra ngoài”; còn người chơi thì trải nghiệm Thẩm mỹ trước tiên, tìm hiểu game từ “ngoài vào trong”.

[107] - Hầu hết các game đều có một cốt lõi duy nhất và mạnh mẽ, đó là trải nghiệm lối chơi vui nhộn, lôi cuốn, giàu ý nghĩa hay bất cứ điều gì thuộc về tầm nhìn tổng thể. Khi thiết kế game, hãy liên tục quay lại tầm nhìn cốt lõi này và tự hỏi liệu mọi cơ chế có đang hỗ trợ cho phần cốt lõi đó hay không.

[108] - Tự nảy sinh là một dạng động lực (dynamics) đặc biệt được trải nghiệm dưới dạng sự phức tạp nảy sinh từ sự tương tác của những động lực tương đối đơn giản. Điều này có thể hữu ích ở chỗ các cơ chế là thứ phải được thiết kế (và lập trình, trong trường hợp video game) nên bề ngoài nó có thể mang lại trải nghiệm lối chơi sâu sắc với công sức bỏ ra tương đối ít. Trên thực tế, phần lớn chi phí đơn giản là được chuyển sang khâu playtest, vì sự tự nảy sinh không phải lúc nào cũng mang lại hiệu ứng tích cực cho lối chơi, nên nó cần phải được kiểm thử cực kỳ kỹ lưỡng.

[109] - Vòng phản hồi là một dạng động lực (dynamics) đặc biệt khác. Phản hồi tích cực làm mất ổn định game bằng cách khiến người thắng càng thắng nhanh hơn và người thua càng thua nhanh hơn theo hiệu ứng “quả cầu tuyết”. Phản hồi tiêu cực giúp ổn định game bằng cách gây bất lợi cho người thắng và hỗ trợ thêm cho người thua. Vòng phản hồi không phải lúc nào cũng là điều mong muốn hay có chủ đích, dù chúng có những công dụng riêng; các nhà thiết kế phải nhạy bén trong việc phát hiện các vòng phản hồi và quyết định xem chúng tốt hay xấu cho game.

[110] - Có rất nhiều kiểu niềm vui khác nhau. Cũng có nhiều hệ thống phân loại các kiểu người chơi. Nhà thiết kế tạo ra niềm vui chứ không tạo ra người chơi, vì vậy các “kiểu người chơi” chủ yếu hữu ích trong việc giúp ta hiểu được những dạng trải nghiệm mà mình cần tạo ra. Nhiều thứ mà chúng ta thấy “vui” có thể truy nguyên trực tiếp về tổ tiên xa xưa của chúng ta và những kỹ năng họ cần để sinh tồn.

[111] - Có rất nhiều loại quyết định mà người chơi có thể đưa ra trong game. Quyết định vô nghĩa (meaningless decisions) không có tác động gì đến kết cục của game. Quyết định mù quáng (blind decisions) có tác động, nhưng không cung cấp cho người chơi thông tin nào làm cơ sở để lựa chọn, nên quyết định nào cũng như nhau cả. Quyết định hiển nhiên (obvious decisions) có tác động, và cung cấp *quá nhiều* thông tin, đến mức một quyết định rõ ràng là tốt hơn hẳn tất cả những lựa chọn còn lại. Những quyết định thú vị hơn thường liên quan đến một dạng đánh đổi nào đó, nơi người chơi được thứ này nhưng lại mất thứ khác.

[112] - Khi con người bước vào trạng thái tập trung sâu độ, điều đó được gọi là ở trong trạng thái “dòng chảy (flow)”. Một cách để đạt được trạng thái này là được thử thách bởi một nhiệm vụ không quá dễ nhưng cũng không quá khó. Đây là một trạng thái dễ chịu, và game đặc biệt giỏi trong việc đưa người chơi vào trạng thái dòng chảy (flow). Dòng chảy (flow) mang lại cảm giác dễ chịu bởi vì người chơi đang học được một kỹ năng mới (hoặc củng cố một kỹ năng sẵn có).

[113] - Khi viết các cốt truyện tuyến tính, chúng ta có thể học được rất nhiều từ vài thế kỷ qua. Aristotle cho chúng ta biết rằng câu chuyện nên là một chuỗi nhân quả đáng tin cậy được tạo ra bởi nhân vật chính, và câu chuyện phải có mở đầu, phần giữa và kết thúc. McKee nói rằng câu chuyện là về hình thức, câu chuyện là về sự thay đổi, và nhân vật (character) quan trọng hơn việc khắc hoạ tính cách (characterization). Campbell mang đến cho chúng ta hình thức cốt truyện Hành trình của Người hùng (Hero’s Journey), rất hữu ích khi viết các câu chuyện về những người hùng.

[114] - Có một số cấu trúc cốt truyện phi tuyến tính khác nhau cho phép các lựa chọn của người chơi ảnh hưởng đến câu chuyện. Tất cả chúng đều có ưu điểm và nhược điểm riêng.

[115] Chúc các bạn có một kỳ nghỉ cuối tuần thư thái, và hẹn gặp lại các bạn tại đây vào thứ Hai, ngày 3 tháng 8 lúc 12 giờ trưa giờ GMT.
