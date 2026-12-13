# Level 8: Các loại niềm vui, các kiểu người chơi

Nguyên tác: *Game Design Concepts*, Level 8: Kinds of Fun, Kinds of Players, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/23/level-8-kinds-of-fun-kinds-of-players/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.

[1] Hôm thứ Hai vừa rồi, chúng ta đã khám phá ra rằng "niềm vui" thực chất chỉ là một cách gọi khác của "việc học", và việc đưa người chơi vào trạng thái dòng chảy (flow) chính là cội nguồn của thứ "niềm vui" khó nắm bắt này. Hôm nay, chúng ta sẽ đào sâu hơn vào khái niệm này để tìm hiểu thêm về "niềm vui", đi sâu vào "8 loại niềm vui" của LeBlanc *et al.* và liên hệ điều đó trở lại với lý thuyết dòng chảy (flow) cũng như nhiều thứ khác.

[2] Hiện tại chúng ta đã có ý niệm về việc cái *gì* là vui, nhưng sẽ hữu ích hơn nếu biết *tại sao* những thứ này lại vui. Liệu có những loại niềm vui mới nào đang chờ được khám phá hay không?

[3] ## Thông báo khoá học

[4] Cuối tuần này tôi sẽ tham dự [Protospiel](http://www.protospiel.org/), nên có thể tôi sẽ phản hồi email hoặc phê duyệt tài khoản diễn đàn hơi chậm một chút. Tương tự, bài học thứ Hai tuần tới có thể sẽ được đăng trễ đôi chút, tuỳ thuộc vào tình trạng sức khoẻ của tôi khi quay về.

[5] ## Kết quả thử thách nhỏ

[6] Dưới đây là một vài câu trả lời tiêu biểu cho thử thách nhỏ từ lần trước (đề xuất một thay đổi về luật chơi để thêm các quyết định thú vị vào *Trivial Pursuit*):

[7] - Người chơi trả lời sẽ nghe cả sáu câu hỏi trên thẻ bài, sau đó dự đoán số câu mình sẽ trả lời đúng. Nếu họ không đánh giá quá cao số câu mình trả lời đúng, họ sẽ nhận được N điểm (trong đó N là số câu trả lời đúng); ngược lại họ sẽ không được điểm nào. Có lẽ người chơi sẽ thi đấu để đạt tổng điểm thay vì di chuyển quanh bàn cờ. Quyết định này trở nên thú vị khi người chơi không hoàn toàn chắc chắn liệu một câu trả lời có đúng hay không, và họ phải chọn mức độ rủi ro của mình (dựa trên mức độ chắc chắn của bản thân và điểm số tương đối của họ).

[8] - Sau khi giành được một miếng nêm (wedge), bạn có thể chọn tiếp tục trả lời các câu hỏi bổ sung trên thẻ để lấy thêm miếng nêm (hoặc thêm lượt), nhưng nếu trả lời sai một câu thì bạn sẽ mất toàn bộ số miếng nêm đã kiếm được trong lượt đó. Một cơ chế thử vận may (push-your-luck) đầy thú vị.

[9] - Thay vì tung xúc xắc để di chuyển, người chơi có thể thử trả lời một câu hỏi có màu tương ứng với một ô gần đó (bất kỳ đâu trong phạm vi 6 ô) để di chuyển tới đó. Nếu thất bại, họ sẽ không được di chuyển. Một cơ chế rủi ro/phần thưởng khác, nơi bạn đánh cược việc lãng phí hoàn toàn lượt đi của mình để đổi lấy sự di chuyển chính xác hơn.

[10] - Mỗi lượt một lần, bạn có thể ép một người chơi khác trả lời thay một câu hỏi sau khi đã nghe nội dung câu hỏi đó. Nếu họ trả lời sai, lượt của bạn tiếp tục; nếu họ trả lời đúng, lượt của bạn kết thúc. Gợi nhớ đến game *You Don’t Know Jack*.

[11] - Bạn có thể sở hữu nhiều hơn một miếng nêm cùng màu. Bạn được phép trao đổi với đối thủ bất cứ lúc nào.

[12] - Bạn tự đọc câu hỏi của chính mình. Sau khi xem đáp án, nếu trả lời sai, bạn có thể nói dối (bluff) và tuyên bố rằng mình đã trả lời đúng. Nếu không ai bắt bẻ (challenge) bạn, thì cứ tiếp tục như thể bạn đã trả lời đúng. Nếu bạn bị bắt bẻ… chà, dòng tweet gốc không nói rõ, nhưng có lẽ người thắng trong màn bắt bẻ sẽ được gì đó và người thua sẽ mất gì đó. Tôi đề xuất rằng người thua trong màn bắt bẻ sẽ mất lượt tiếp theo, và nếu người bắt bẻ đoán đúng thì lượt chơi lập tức chuyển sang cho họ (có thể bỏ qua lượt của những người chơi khác trong quá trình đó).

[13] ## Bài đọc

[14] Hãy đọc các tài liệu sau:

[15] - *[Natural Funativity](http://www.gamasutra.com/features/20041110/falstein_01.shtml)*, của Noah Falstein. Chúng ta đã nói rất nhiều về việc cái gì là vui, và từ Khung MDA (MDA Framework) chúng ta biết có nhiều loại niềm vui khác nhau. Nhưng ngay từ đầu tại sao những thứ này lại vui, còn những thứ khác thì không? Noah đưa ra một lý thuyết rất hữu ích.

[16] - *[Clubs, Diamonds, Hearts, Spades: Players Who Suit MUDs](http://www.mud.co.uk/richard/hcds.htm)*, của Richard Bartle. Nếu bạn quá trẻ để biết MUD là gì, thì về cơ bản nó là tiền thân của thể loại MMO ngày nay. Hãy thay từ "MUD" bằng "World of Warcraft" và bài viết vẫn hoàn toàn hợp lý.

[17] - Bạn cũng có thể thấy hữu ích khi xem lại *[MDA Framework](http://www.cs.northwestern.edu/~hunicke/MDA.pdf)*, cụ thể là phần nói về 8 loại niềm vui.

[18] ## Các loại niềm vui

[19] Bạn hẳn còn nhớ từ Khung MDA rằng các tác giả đã liệt kê 8 loại niềm vui. Đó là:

[20] - **Cảm giác (Sensation)**. Game có thể tác động trực tiếp đến các giác quan. Hãy nghĩ đến phần "mãn nhãn đã tai" về âm thanh và hình ảnh của video game; cảm giác xúc giác từ những con đường và ngôi nhà bằng gỗ trong *Settlers of Catan*; hay sự vận động thể chất khi chơi thể thao, *Dance Dance Revolution*, hoặc bất kỳ game nào trên hệ máy Nintendo *Wii*.

[21] - **Tưởng tượng (Fantasy)**. Game có thể cung cấp một thế giới giả tưởng (một số người có thể gọi một cách cay nghiệt là "thoát ly thực tại") thú vị hơn thế giới thực.

[22] - **Tự sự (Narrative)**. Như chúng ta đã đề cập thoáng qua trước đó, game có thể bao gồm các câu chuyện, dù là loại được cài cắm sẵn mà các nhà thiết kế đặt vào đó, hay loại tự nảy sinh được tạo ra thông qua hành động của người chơi.

[23] - **Thử thách (Challenge)**. Một số game, đặc biệt là các game arcade cổ điển, thể thao chuyên nghiệp, và một số board game mang tính cạnh tranh cao như cờ vua và cờ vây, có được niềm vui phần lớn từ sự kịch tính của việc tranh tài. Ngay cả các game chơi đơn như *Minesweeper* hay các hoạt động như leo núi cũng vui chủ yếu nhờ việc vượt qua một thử thách khó khăn.

[24] - **Gắn kết cộng đồng (Fellowship)**. Nhiều game có yếu tố xã hội rất cao. Tôi nghĩ chính yếu tố này đã giúp nhiều board game của Mỹ như *Monopoly* tiếp tục bán được rất nhiều bản mỗi năm, bất chấp những quyết định kém thú vị và các cơ chế tẻ nhạt. Không phải bản thân cái game, mà chính sự tương tác xã hội với gia đình mới là thứ mọi người nhớ về một cách đầy trìu mến từ thời thơ ấu của họ.

[25] - **Khám phá (Discovery)**. Yếu tố này hiếm gặp trong board game, nhưng có thể tìm thấy trong các game thiên về thám hiểm như *Tikal* và *Entdecker*. Nó phổ biến hơn trong các video game phiêu lưu và nhập vai, đặc biệt là các game thuộc dòng *Zelda* và *Metroid *.

[26] - **Thể hiện bản thân (Expression)**. Với khái niệm này, tôi nghĩ các tác giả MDA muốn nói đến khả năng thể hiện chính mình thông qua lối chơi. Ví dụ bao gồm các game như *Charades* hoặc *Poker*, nơi cách bạn diễn xuất ít nhất cũng quan trọng ngang với các hành động khác bạn thực hiện trong game; *Dungeons & Dragons*, nơi nhân vật bạn tạo ra phần lớn là sự thể hiện ý tưởng cá nhân của riêng bạn; hoặc các video game thế giới mở và mô phỏng như *The Sims*, *Grand Theft Auto*, *Oblivion* hay *Fable*, vốn chủ yếu tập trung vào việc cung cấp cho người chơi những công cụ cần thiết để tự tạo ra trải nghiệm tuỳ chỉnh của riêng họ.

[27] - **Thả mình / Tận hiến (Submission)**. Một cái tên thường khiến sinh viên của tôi cười khúc khích với đầu óc đen tối của họ, nhưng ý định của nó là chỉ việc chơi game như một sở thích duy trì liên tục thay vì một sự kiện đơn lẻ. Hãy nghĩ đến metagame và cộng đồng giải đấu trong *Magic: the Gathering*, yêu cầu của một bang hội (guild) phải có mặt tại các buổi họp định kỳ trong *World of Warcraft*, hay thậm chí là việc chơi game theo nghi thức định kỳ tại một nhóm chơi board game hoặc nhập vai trên bàn hàng tuần.

[28] Hãy nhớ rằng đây không phải là những lựa chọn theo kiểu "được ăn cả, ngã về không". Game có thể chứa đựng nhiều loại niềm vui, với các mức độ khác nhau.

[29] Tại sao không tạo ra một game có tất cả tám loại niềm vui? Chẳng phải đó sẽ là chén thánh của các loại game, một game vui cho tất cả mọi người sao? Tiếc là không. Chỉ vì đây là những loại niềm vui khác nhau không có nghĩa là *tất cả mọi người* đều thấy *cả tám* thứ này vui chút nào. Không chỉ các game khác nhau cung cấp các tổ hợp và tỷ lệ tương đối khác nhau của các loại niềm vui, mà những người chơi khác nhau cũng thấy các tổ hợp khác nhau vui nhiều hay vui ít hơn những người khác. Khoảng một nửa số người tôi gặp nghĩ rằng cờ vua rất vui, và nửa còn lại thì không; thẩm mỹ "niềm vui" không tự sinh ra từ một mình cái game, mà từ sự kết hợp giữa game và người chơi.

[30] Đây có phải là tám loại niềm vui *duy nhất* không? Không; ngay cả các tác giả cũng thừa nhận danh sách trên là chưa đầy đủ. Có rất nhiều hệ thống phân loại ngoài kia để xác định các loại niềm vui khác nhau, bao gồm [bốn chìa khoá niềm vui](http://xeodesign.com/whyweplaygames.html) của Nicole Lazzaro, hay [mười bốn hình thức niềm vui](http://www.gamasutra.com/features/20011012/garneau_01.htm) của Pierre-Alexandre Garneau. Ngay cả 8 loại niềm vui từ bài báo về MDA cũng gây tranh cãi. Liệu có ý nghĩa gì khi tách bạch Tưởng tượng và Tự sự, hay chúng chỉ là hai cách nhìn nhận cùng một loại niềm vui? Liệu Thả mình / Tận hiến có thực sự là một loại niềm vui, hay nó là thứ xảy ra khi bạn có một game đủ hấp dẫn để đạt được vị thế của một "sở thích" – nó là *nguyên nhân* hay *kết quả*? Chính xác thì cái gì được tính là "thể hiện bản thân" và cái gì thì không?

[31] Và toàn bộ câu chuyện "niềm vui là học, học là vui" từ lần trước sẽ nằm ở đâu trong cuộc thảo luận này?

[32] ## Tiến hoá (không có Pokemon)

[33] Câu trả lời của Falstein là làm một chuyến du hành ngược về thời tiền sử sơ khai, khi loài người còn ở giai đoạn săn bắt - hái lượm. Người nguyên thuỷ phải học nhiều kỹ năng để sinh tồn và sinh sản. Nếu chúng ta thấy vui khi học một số kỹ năng nhất định, chúng ta sẽ có nhiều khả năng thực hành chúng hơn, và do đó có nhiều khả năng sống sót, sinh sản và truyền lại gen của mình cho thế hệ sau hơn. Theo thời gian, những thứ giúp chúng ta có khả năng sống sót cao nhất cuối cùng lại trở thành những thứ mà ngày nay chúng ta thấy "vui". Lưu ý rằng không phải tất cả các kỹ năng săn bắt - hái lượm nguyên thuỷ đều nhất thiết *hữu ích* trong ngày nay, nhưng hệ gen của chúng ta vẫn chưa có đủ thời gian để bắt kịp với công nghệ của chúng ta.

[34] Nói ngắn gọn: **nếu một người tiền sử thấy nó hữu ích, bạn sẽ thấy nó vui.**

[35] Falstein đề xuất ba loại niềm vui: "niềm vui thể chất" (hữu ích cho mọi kỳ tích thể chất giúp chúng ta chiến đấu hoặc thoát khỏi nguy hiểm), "niềm vui tinh thần" (phần giải quyết vấn đề trong bộ não đã mang lại cho chúng ta những thứ hữu ích như bánh xe và lửa), và "niềm vui xã hội" (lợi ích của việc tụ họp thành nhóm để cùng nhau sinh tồn… và tất nhiên, để sinh sản).

[36] Khi lần đầu tiên nhìn thấy điều này, tôi đã nghĩ "wow!" Ngoại trừ việc tôi đánh vần nó là "WoW"… bởi vì, *World of Warcraft* là gì nếu không phải là niềm vui thể chất (chiến đấu), niềm vui tinh thần (tối ưu hoá trang bị và kỹ năng của bạn), và niềm vui xã hội (những nàng Night Elf nhảy múa)?

[37] Nhưng chúng ta có thể áp dụng quá trình tư duy tiến hoá này cho bất kỳ "loại niềm vui" nào. Hãy cùng xem xét một vài loại trong 8 loại niềm vui của MDA trong bối cảnh này:

[38] - Cảm giác bao gồm vận động thể chất (tốt cho việc phát triển cơ bắp) và nhìn ngắm, lắng nghe những thứ thú vị (tốt cho việc phát hiện cơ hội hoặc nguy hiểm).

[39] - Tưởng tượng cho phép phần kịch bản "giả sử như" trong bộ não của chúng ta trở nên mạnh mẽ hơn, giúp chúng ta nảy ra những ý tưởng mới lạ.

[40] - Tự sự hữu ích cho việc truyền đạt thông tin và kinh nghiệm sống còn cho những người khác trong nhóm của bạn, làm tăng cơ hội sống sót cho *tất cả* mọi người.

[41] - Thử thách là một cách thuận tiện để những người khác nhau thể hiện sự thống trị lẫn nhau theo một cách tương đối an toàn – "Tôi có thể ném hòn đá này xa hơn anh" hữu ích hơn nhiều so với "hãy đánh nhau đến chết" nếu bạn đang cố gắng xây dựng một bộ lạc.

[42] - Gắn kết cộng đồng mở ra khả năng tiếp cận các nguồn thức ăn mới (một mình bạn có thể bị giết khi săn một con thú lớn, nhưng cả một nhóm cùng nhau có thể hạ gục nó). Cũng khá khó để truyền lại vật chất di truyền của bạn cho thế hệ sau nếu bạn chỉ có một mình.

[43] - Khám phá là thứ khiến chúng ta muốn thám hiểm vùng lãnh thổ lân cận. Chúng ta càng biết nhiều về lãnh thổ, càng có nhiều địa điểm tiềm năng để tìm kiếm thức ăn và nơi trú ẩn.

[44] - Thể hiện bản thân có lẽ xuất phát từ chính phần bản năng bên trong chúng ta vốn được lập trình sẵn để giao tiếp thông qua ngôn ngữ. Ngôn ngữ, và giao tiếp nói chung, là những thứ cực kỳ hữu ích.

[45] - Thả mình / Tận hiến thì… chà, tôi không chắc về cái này lắm. Có lẽ nó *là* kết quả của niềm vui chứ không phải nguyên nhân.

[46] ## Khám phá những loại niềm vui mới

[47] Chúng ta có thể làm điều này theo chiều ngược lại. Thay vì lấy một thứ gì đó vui và truy ngược nó về phần não bò sát của chúng ta, chúng ta có thể tách riêng các kỹ năng mà tổ tiên săn bắt - hái lượm của chúng ta có thể đã cần để sinh tồn, và sau đó dùng điều đó để suy ra thứ mà chúng ta sẽ thấy vui. Ví dụ, dưới đây là một số hoạt động thường thấy trong game:

[48] - **Sưu tầm (Collection)**. Đây là phần "hái lượm" của săn bắt - hái lượm, vì vậy bạn sẽ kỳ vọng nó mang lại niềm vui. Và đúng là như vậy. Khi tôi còn nhỏ, trước khi video game trở nên phổ biến khắp nơi, sở thích phổ biến nhất thế giới là sưu tầm tem. Trong nhiều board game, bạn thu thập tài nguyên hoặc các quân dấu (token). Người chơi Trading Card Game thì sưu tầm thẻ bài. Trong thế giới video game, chúng ta đã sưu tầm mọi thứ kể từ khi Mario lần đầu tiên bắt đầu nhặt những đồng xu.

[49] - **Tư duy không gian (Spatial Reasoning)**. Người nguyên thuỷ cần phải hiểu rõ các mối quan hệ không gian để chế tạo các công cụ hữu ích (ví dụ, nếu bạn muốn tìm một cây gậy lớn để làm một chiếc thang hoặc cây cầu thô sơ, bạn cần có khả năng ước lượng chiều dài; nếu bạn muốn ghép hai mảnh gỗ lại với nhau, bạn cần có khả năng tính toán làm sao cho chúng khớp nhau). Nhiều game tận dụng các mối quan hệ không gian, từ *Tetris* cho đến *Pente*.

[50] - **Thăng tiến (Advancement)**. Tôi xem đây là một dạng siêu kỹ năng (meta-skill), kỹ năng học các kỹ năng mới, thứ rõ ràng là hữu ích đối với một người nguyên thuỷ cần phải học rất nhiều kỹ năng. Chúng ta thấy điều này được hình thức hoá trong game mọi lúc, từ Điểm kinh nghiệm (Experience Points) và Cấp độ (Level) lộ thiên cho đến việc tìm kiếm vật phẩm mới hoặc mua vũ khí mới mang lại cho chúng ta chỉ số tốt hơn hay năng lực mới.

[51] - **Tìm đường tắt (Finding Shortcuts)**. Việc tìm ra những cách mới lạ, chưa từng được khám phá để giải quyết vấn đề theo những cách tốn ít công sức hơn bình thường đã giúp người nguyên thuỷ bảo tồn năng lượng của họ; theo nghĩa đó, sự lười biếng có thể là một đức tính tốt. Trớ trêu thay, trong game, điều này thường mang hình thức của việc cố tình phá luật và gian lận.

[52] - **Phá hoại / Chơi xấu (Griefing)**. Giống như các hình thức cạnh tranh khác, việc hạ bệ người khác là một cách để thể hiện sự thống trị và vượt trội so với đồng loại. (Đúng vậy, một số người trong chúng ta thấy điều đó thật phiền phức và trẻ con, nhưng người tiền sử vốn đâu có nổi tiếng về sự nhạy cảm về mặt cảm xúc.)

[53] Có lẽ bạn có thể nghĩ ra những loại niềm vui khác. Hãy thoải mái bổ sung vào danh sách trong phần Bình luận của bài đăng blog này nhé.

[54] ## Game thay đổi theo thời gian

[55] Việc chơi nói chung, và game nói riêng, giúp chúng ta rèn luyện những kỹ năng cần thiết cho tuổi trưởng thành. Trong khi những thứ chúng ta thấy vui cần hàng triệu năm tiến hoá để thay đổi, thì các game chúng ta chơi có thể thay đổi theo từng thế hệ. Do đó, bạn có thể biết được rất nhiều điều về các giá trị của một xã hội bằng cách nhìn vào những game phổ biến nhất của xã hội đó. (Vài thế kỷ trước khi hầu hết mọi người đều là nông dân, việc thu hoạch ngũ cốc là một chuyện hệ trọng đối với rất nhiều người. Ngày nay thì không phải vậy, nên chúng ta không thấy sự thống trị của các "game thu hoạch ngũ cốc" trong thế giới đương đại của mình.)

[56] Điều này mang lại thêm một điểm khởi đầu tiềm năng nữa khi thiết kế một game. Hãy nghĩ xem những loại kỹ năng nào hữu ích ở tuổi trưởng thành trong nền văn hoá của bạn. Tìm mối liên hệ giữa những kỹ năng đó với các kỹ năng cần thiết để một người săn bắt - hái lượm nguyên thuỷ sinh tồn. Sau đó, hãy thiết kế một game rèn luyện những kỹ năng đó. Hầu hết các game học tập thành công đều làm điều này, bằng cách tích hợp việc học *vào bên trong* game. Các hành động trong game hoặc là bao gồm việc sử dụng các kỹ năng cần học, hoặc việc học một kỹ năng chính là điều kiện chiến thắng của game. Trong cả hai trường hợp, lối chơi đều hoà hợp với niềm vui và sự thích thú vốn có của việc học, và bạn có thể tạo ra một game "giáo dục" mà vẫn vui. Lưu ý rằng điều này trái ngược hoàn toàn với các game "Giáo dục giải trí" (Edutainment) điển hình vốn đòi hỏi việc học vẹt như một điều kiện tiên quyết để được chơi, hoặc tách rời việc học khỏi lối chơi, điều mà hết lần này đến lần khác đã được chứng minh là *không hề* vui.

[57] ## Một vấn đề

[58] Vậy là, giờ đây có vẻ như chúng ta đã có tất cả câu trả lời. Trạng thái dòng chảy (flow) mang lại sự dễ chịu. Chúng ta bị thúc đẩy bởi những khuynh hướng bẩm sinh nhằm xây dựng các kỹ năng săn bắt - hái lượm hữu ích. Game có thể khai thác những điều này để tạo ra thứ mà chúng ta gọi là "niềm vui".

[59] Chỉ có vậy thôi sao?

[60] Chà, không hẳn.

[61] Đầu tiên, chúng ta phải đặt câu hỏi về nỗi ám ảnh tập thể của mình đối với cái chuyện "niềm vui" này. Niềm vui không phải là cảm xúc dễ chịu duy nhất. Ví dụ, các nhà thiết kế thường nói về:

[62] - **Fiero**, cảm giác hân hoan chiến thắng khi hoàn thành một nhiệm vụ quan trọng, đầy thử thách. "Bạn đỉnh thật đấy!"

[63] - **Schadenfreude**, cảm giác hả hê khi một đối thủ thất bại ở việc gì đó. "Bi kịch là khi tôi vấp ngón chân; hài kịch là khi anh rơi xuống vực chết."

[64] - **Naches**, cảm giác tự hào ấm áp về giá trị bản thân mà bạn có được khi con cái, học trò, hoặc người khác mà bạn đang dìu dắt đạt được thành công. "Ta tự hào về con lắm!"

[65] - **Kvell**, cảm xúc bạn thấy khi khoe khoang về con cái, học trò của mình, v.v. "Con tôi là học sinh danh dự ở trường Tiểu học Gì-Đó đấy."

[66] Không có cảm xúc nào trong số này có thể được mô tả chính xác là "vui" cả. Cũng không có cảm xúc nào liên quan trực tiếp đến trạng thái dòng chảy (flow). Nhưng chúng đều mang lại sự dễ chịu. Và chúng chắc chắn có thể bổ sung điều gì đó cho một trải nghiệm lối chơi.

[67] Ngoài ra, như chúng ta đã thảo luận khi nói về game nghệ thuật (art games), "niềm vui" không nhất thiết là mục đích duy nhất để tạo ra game. Chúng ta có thể đọc *War and Peace* và nói rằng đó là một cuốn sách hay, nhưng chúng ta sẽ không gọi nó là vui. Chúng ta có thể nói rằng *Schindler’s List* và *Saving Private Ryan* là những bộ phim tuyệt vời, nhưng mọi người sẽ nhìn chúng ta rất kỳ lạ nếu chúng ta nói một trong hai bộ phim đó vui. *Macbeth* không hẳn là vui. Ngắm nhìn bức *Mona Lisa* không vui. Tin tức hàng ngày hiếm khi vui. Tuy nhiên, tất cả những thứ này đều có thể mang ý nghĩa sâu sắc.

[68] Một nhà phê bình game có thể nhận xét về bức *Mona Lisa*: "Hình ảnh tuyệt vời, nhưng chỉ có một Level, tính tương tác thấp, không có nhiều giá trị chơi lại. Thú vị đấy, nhưng không vui lắm. 2/10."

[69] Phần còn lại của chúng ta thì sẽ không nói vậy.

[70] Vì vậy, tiền đề mà tôi đã bắt đầu vào thứ Hai tuần trước – "công việc của một nhà thiết kế game là làm cho game trở nên vui" – là điều mà tất cả các bạn hẳn phải cảm thấy hơi không thoải mái tính đến lúc này. Niềm vui chắc chắn là một thành phần mạnh mẽ của nhiều game, nhưng game không nhất thiết phải bị giới hạn ở điều đó. Vai trò của chúng ta với tư cách là những nhà thiết kế game vượt *xa hơn* việc làm cho một game trở nên vui. Công việc của một nhà thiết kế game là **kiến tạo một trải nghiệm lối chơi có ý nghĩa**.

[71] Niềm vui chỉ tình cờ là một cách thuận tiện và dễ dàng để làm điều này. Nhưng đừng bao giờ quên rằng đó không phải là cách *duy nhất*.

[72] ## Một vấn đề khác

[73] Koster chỉ ra trong cuốn *A Theory of Fun* rằng người chơi, về bản chất, rất lười biếng. Họ có xu hướng tìm kiếm những game tương tự như những game mà họ đã chơi giỏi sẵn, nhờ vậy họ không phải học một thứ gì đó mới, điều này làm giảm lượng niềm vui học hỏi mà họ có thể nhận được. Họ có xu hướng tìm kiếm các lỗ hổng, lỗi khai thác được (exploits) và mánh gian lận, những thứ tương tự cũng đi đường vòng qua quá trình học hỏi đầy thú vị. Người chơi tự làm cho game kém vui đi – nhưng họ vẫn cứ làm vậy.

[74] Công bằng mà nói, các nhà thiết kế game cũng làm điều này. Có lẽ chúng ta còn làm điều này nhiều hơn hầu hết người chơi, vì chúng ta quá dày dạn kinh nghiệm trong việc tìm ra các khuôn mẫu trong game và nhìn thấu các hình thức quá nhanh. Điều này dẫn đến rất nhiều tác phẩm ăn theo, thiếu đột phá. Cá nhân tôi, game đầu tiên tôi từng làm là một game thẻ bài sưu tầm (collectible card game), và ngay cả bây giờ tôi vẫn theo bản năng muốn thêm thẻ bài, bộ bài tuỳ chỉnh, các quyết định chi phí/lợi ích, và khái niệm độ hiếm vào mọi game tôi làm. Một nhà thiết kế khác mà tôi biết lại nhìn nhận mọi thứ dưới lăng kính của game nhập vai (RPG). Một đồng nghiệp khác của tôi thì cố biến mọi thứ thành một game mô phỏng (Sim). Hầu hết chúng ta, tôi nghĩ, đều có xu hướng tư duy theo một thể loại ngay cả khi đang làm việc ở một thể loại khác. Theo kinh nghiệm của tôi, đó thường là thể loại của game đầu tiên mà chúng ta làm việc một cách chuyên nghiệp.

[75] Có điều gì bên trong chúng ta khiến chúng ta thích loại game này hơn loại game khác không? Nếu mọi chuyện đơn giản chỉ là "gu cá nhân" thì tại sao chúng ta lại thấy nhiều sự giao thoa đến vậy giữa các game thủ?

[76] ## Các kiểu người chơi

[77] Điều này đưa chúng ta đến với Bartle và các kiểu người chơi của ông. Cũng giống như các loại niềm vui (và các định nghĩa về game), chúng ta thấy không thiếu người sẵn sàng đưa ra lý thuyết của riêng họ về các kiểu người chơi. Vậy tại sao lại đọc Bartle chứ không phải ai khác? Thứ nhất, bài tiểu luận của Bartle là bài đầu tiên thuộc thể loại này nhận được sự quan tâm và chấp nhận rộng rãi, nên nó rất quan trọng về mặt lịch sử; thứ hai, vì có những khía cạnh nhất định trong đó tạo nên một sự mổ xẻ đầy thú vị.

[78] Hãy cùng xem xét bốn kiểu người chơi được đề xuất trong một game MUD (hoặc MMO):

[79] - **Người chinh phục (Achievers)** thấy thích thú khi gia tăng sức mạnh, thăng cấp, và nhìn chung là "chiến thắng" game (trong phạm vi mà một game diễn ra liên tục, không bao giờ kết thúc có thể được gọi là "chiến thắng").

[80] - Người khám phá (Explorers )muốn thám hiểm thế giới, xây dựng bản đồ tư duy về các khu vực khác nhau trong đầu, và nhìn chung là tìm hiểu xem có những gì xung quanh mình.

[81] - Người giao lưu (Socializers )sử dụng game như một phương tiện xã hội. Họ chơi vì sự tương tác với những người chơi khác. Các hệ thống lối chơi chỉ là một cái cớ thuận tiện để tụ tập và chơi cùng bạn bè.

[82] - **Kẻ phá đám (Killers )**(ngày nay chúng ta gọi họ là "griefers") tìm thấy niềm vui từ việc phá hỏng niềm vui của người khác.

[83] Động lực của mỗi kiểu người chơi là gì? Tại sao họ lại làm những điều họ làm? Điều này liên hệ trở lại với các loại niềm vui khác nhau.

[84] So sánh danh sách các kiểu người chơi của Bartle và 8 loại niềm vui của MDA, chúng ta thấy những điểm tương đồng. Người chinh phục ưa chuộng niềm vui Thử thách. Người khám phá dường như thích niềm vui Khám phá. Người giao lưu thì hoàn toàn hướng về niềm vui Gắn kết cộng đồng. Còn Kẻ phá đám… chà, họ không khớp với một loại niềm vui cụ thể nào trong MDA, nhưng niềm vui Phá hoại / Chơi xấu mà tôi đề xuất bổ sung dường như rất phù hợp.

[85] Các hệ thống phân loại kiểu người chơi khác cũng cho thấy những mối tương quan tương tự: mỗi "kiểu người chơi" thực chất là một loại niềm vui, hoặc một sự kết hợp của nhiều loại niềm vui, được nhân cách hoá. Hai khái niệm này (các kiểu người chơi và các loại niềm vui) thực chất là cùng một khái niệm được diễn đạt theo những cách khác nhau.

[86] Điều này gợi ý rằng bạn có thể bắt đầu với một danh sách các loại niềm vui, và phát minh ra các kiểu người chơi mới dựa trên một vài sự kết hợp của các loại niềm vui. Game đua xe kết hợp niềm vui Cảm giác và Thử thách; tôi có thể đề xuất một kiểu người chơi "Tay đua" (Racer) là kiểu người chơi thích những loại game này. Và sau đó tôi có thể đoán rằng các game khác, chẳng hạn như "Thể thao mạo hiểm" (Xtreme Sports), có thể sẽ thu hút cùng kiểu người chơi đó vì chúng có "dấu ấn niềm vui" tương tự.

[87] Bạn cũng có thể đi theo chiều ngược lại. Nếu bạn xoay xở tách biệt được một kiểu người chơi mới (tức là một khuôn mẫu chơi xuất hiện ở một tỷ lệ đáng kể những người playtest của bạn), bằng cách nghiên cứu kiểu người chơi đó và những gì họ đang làm, bạn có thể khám phá ra những loại niềm vui mới.

[88] **Cái nào có trước?* ***

[89] Nếu chúng ta có thể đi qua đi lại giữa các kiểu người chơi và các loại niềm vui, chúng ta có thể tự hỏi liệu đây có phải là bài toán con gà và quả trứng kinh điển hay không. Bắt đầu từ người chơi hay bắt đầu từ niềm vui thì tốt hơn?

[90] Hãy cân nhắc điều này: với tư cách là các nhà thiết kế game, chúng ta tạo ra luật chơi (cơ chế). Luật chơi tạo ra động lực (dynamics) của cuộc chơi khi được vận hành, và những điều đó gây ra thẩm mỹ của niềm vui ở người chơi. Những thứ mà chúng ta tạo ra chính là nguyên nhân gốc rễ của niềm vui. Do đó, chính *các loại niềm vui* mới là mối quan tâm lớn nhất đối với chúng ta.

[91] Chúng ta không tạo ra người chơi. (Chà, những người làm cha mẹ trong số chúng ta có thể nói rằng họ có tạo ra, nhưng bạn hiểu ý tôi mà.) Với tư cách là các nhà thiết kế game, luật chơi của chúng ta không tạo ra người chơi mới hay kiểu người chơi mới. Vì vậy, bất kỳ danh sách các kiểu người chơi nào cũng chỉ hữu ích trong chừng mực nó có sự tương quan với các loại niềm vui.

[92] Hãy để tôi đưa ra một ví dụ. Có một cuốn sách, *21st Century Game Design*, của Chris Bateman và Richard Boon, đề xuất các kiểu người chơi dựa trên các nhóm tính cách [Myers-Briggs](http://en.wikipedia.org/wiki/Myers-Briggs_Type_Indicator). Ý tưởng chính về việc nghiên cứu thị trường, thấu hiểu những người chơi mà bạn đang thiết kế cho họ, và thiết kế một game phù hợp với thị trường mục tiêu là một ý tưởng chắc chắn có tính ứng dụng trong thiết kế game. Nhưng cách triển khai lại gặp vấn đề. Các nhóm Myers-Briggs được ánh xạ sang các kiểu người chơi, để rồi đến lượt chúng lại tương ứng với các loại niềm vui khác nhau. Có tới *hai* cấp độ trừu tượng ở đây, đồng nghĩa với tỷ lệ sai số cao hơn bình thường. Xét cho cùng, con người không phải lúc nào cũng rơi gọn gàng và chính xác vào 16 nhóm tính cách.

[93] Một ví dụ quen thuộc hơn là việc phân loại người chơi thành "casual" hoặc "hardcore". Giờ thì chúng ta đã thấy tại sao sự phân biệt này có thể hữu ích cho giới làm tiếp thị (marketing), nhưng lại không giúp ích nhiều cho các nhà thiết kế game. Những loại niềm vui nào tương ứng với những người chơi này? "Niềm vui casual" hay "niềm vui hardcore" là gì? Điều này không hề rõ ràng. Người ta bảo chúng ta rằng game thủ casual muốn những trải nghiệm ngắn, dễ làm quen, không quá thử thách. Tuy nhiên, một số game được gọi là "casual game" lại rất khó (*Diner Dash*), dài (*Puzzle Quest*), hoặc phức tạp (*Virtual Villagers*). Thay vì dành thời gian cố gắng định nghĩa một hình mẫu "game thủ casual" duy nhất, tôi cho rằng sẽ hiệu quả hơn nếu xác định các loại niềm vui giúp một game được gọi là "casual game" thành công, và rồi bắt đầu từ đó.

[94] ## Một lưu ý dành cho giáo viên

[95] Cũng giống như lần trước, có một số điểm tương đồng trực tiếp với việc giảng dạy. Ở chỗ tôi nói "các kiểu người chơi" và "các loại niềm vui", một nhà giáo dục có thể đang nghĩ đến "các phong cách học tập". Những gì tôi gọi là niềm vui Cảm giác, Tự sự và Thể hiện bản thân, bạn có thể gọi là học qua Thính giác, Thị giác hoặc Vận động.

[96] Hãy nghĩ cách áp dụng điều này vào lớp học của bạn:

[97] - Bạn sử dụng bao nhiêu loại niềm vui trong lớp học của mình? Bạn có sử dụng đa dạng các loại niềm vui để mang lại cho tất cả học sinh cơ hội được cuốn hút và say mê ít nhất là trong *một khoảng* thời gian nào đó không?

[98] - Niềm vui Cảm giác khá dễ làm. Hãy mang đến lớp những thứ thú vị để ngắm nhìn. Mang theo những đạo cụ có thể sờ nắm hoặc chuyền tay nhau. Tôi biết một giáo viên sẽ cho cả lớp đứng dậy vươn vai nếu cô ấy thấy học sinh bắt đầu gà gật.

[99] - Tự sự là một yếu tố dễ áp dụng khác. Hầu hết các môn học đều có những câu chuyện ẩn chứa bên trong. Đối với hầu hết mọi người, việc nhớ một câu chuyện dễ hơn nhiều so với việc nhớ một mẩu thông tin rời rạc. Chúng ta vốn được lập trình sẵn để kể và lắng nghe những câu chuyện.

[100] - Thử thách thường xuất hiện dưới dạng các trò chơi kiểu đố vui truyền hình trên lớp. Mặc dù *Jeopardy!* vẫn thú vị hơn một chút so với bài giảng đại học trung bình, hãy nhớ rằng học sinh không hề đưa ra bất kỳ quyết định thú vị nào. Bạn có thể làm tốt hơn thế. Các cuộc tranh biện và thảo luận chính thức hoặc không chính thức với việc học sinh chọn phe cũng có thể khai thác loại niềm vui này.

[101] - Gắn kết cộng đồng có thể diễn ra trong lớp khi học sinh được chia nhóm, hoặc trong các buổi thảo luận cả lớp.

[102] - Khám phá thì khó thực hiện trong hầu hết các lớp học, vì mọi người đều bị dính chặt vào chỗ ngồi và không thể thám hiểm khu vực xung quanh nhiều. Các chuyến đi thực tế là một cách hiển nhiên để giải quyết việc này. Nếu lớp học của bạn có kết nối internet, bạn có thể yêu cầu học sinh tìm kiếm trên Web, ít nhất là cho phép các em khám phá một không gian ảo nếu không thể khám phá không gian thực.

[103] - Sưu tầm là một loại niềm vui thường thấy nhất ở các lớp tiểu học, qua việc tặng học sinh nhãn dán hoặc sao vàng. Việc này mạo hiểm hơn ở bậc giáo dục đại học (bạn đối mặt với rủi ro đối xử với sinh viên cao học của mình như thể họ đang học mẫu giáo), nhưng vẫn có thể làm được. Ví dụ, tôi biết một giáo sư Kinh tế học đã in một xấp tiền đô la có khuôn mặt của ông trên đó, và phát cho sinh viên trong các bài tập tại lớp, các bài kiểm tra nhanh, và những hoạt động tương tự. Sinh viên có thể đổi số tiền giả này lấy tiền mặt thật và giải thưởng vào cuối học kỳ.

[104] - Thăng tiến là một loại niềm vui vốn có trong bất kỳ khoá học nào mà kiến thức phần sau được xây dựng dựa trên những gì đã học trước đó. Nếu bạn tạo ra một sơ đồ các kỹ năng được dạy trong lớp (với các mũi tên vẽ từ các kỹ năng tiên quyết đến các kỹ năng mới được xếp chồng lên trên), bạn có thể thấy nó trông rất giống một "cây công nghệ" (tech tree) hoặc "cây kỹ năng" (skill tree) trong một video game RTS hoặc MMO. Bằng cách phơi bày dạng sơ đồ kỹ năng này cho học sinh thấy (và sau đó chỉ cho các em thấy khi nào các em đạt được kỹ năng mới và "mở khoá" quyền tiếp cận các kỹ năng nâng cao hơn), bạn có thể tạo ra cảm giác đạt được thành tựu… và cũng giúp mối liên hệ giữa các chủ đề trở nên dễ thấy hơn. Nhân tiện, dành cho các trưởng khoa ngoài kia, bạn cũng có thể làm điều này cho toàn bộ chương trình đào tạo, thể hiện bằng sơ đồ các yêu cầu môn học và các môn tiên quyết.

[105] ## Bài học rút ra

[106] Nhìn chung, những thứ chúng ta thấy vui đều liên quan đến các kỹ năng mà tổ tiên xa xưa của chúng ta cần để sinh tồn. Chúng ta có thể khai thác điều này trong các thiết kế game của mình để tạo ra những game vui hơn.

[107] Một số người thấy những loại niềm vui nhất định thú vị và cuốn hút hơn những loại khác. Khẩu vị mỗi người mỗi khác. Hãy thử nhìn vào những game yêu thích của chính bạn (và cả những game nổi tiếng mà bạn *không* thích) xem liệu bạn có thể khám phá ra "dấu ấn niềm vui" của riêng cá nhân mình không.

[108] Hãy nhớ rằng "niềm vui" chỉ là một trong nhiều phản ứng cảm xúc mà một game có thể khơi gợi ở người chơi. Mục tiêu của chúng ta với tư cách là những nhà thiết kế game là mang lại một trải nghiệm hấp dẫn, trải nghiệm đó có thể vui hoặc không vui. Hầu hết các game nghệ thuật (art games) ở Level 6 không hẳn là vui… nhưng chúng mang ý nghĩa sâu sắc. Niềm vui là một phần quan trọng trong công việc của chúng ta, nhưng đừng theo đuổi niềm vui mà gạt bỏ tất cả những thứ khác.

[109] Khi tự mình nghiên cứu, chắc chắn bạn sẽ bắt gặp nhiều bài viết tự nhận là phân loại Niềm vui hoặc Người chơi thành các nhóm. Đừng coi bất kỳ bài viết nào như vậy là chân lý tuyệt đối. Thay vào đó, hãy phân tích nó để xem liệu nó có hợp lý hay không. Đối với các loại niềm vui, bạn có thấy được *tại sao* chúng ta (hoặc tổ tiên săn bắt - hái lượm của chúng ta) lại thấy từng loại đó vui không? Đối với các kiểu người chơi, bạn có thấy mối liên hệ giữa các kiểu người chơi và các loại niềm vui không, bởi vì việc một nhà thiết kế game tạo ra một hương vị niềm vui riêng biệt sẽ dễ dàng hơn là tạo ra một kiểu người chơi mới?

[110] ## Phản hồi

[111] Nếu bạn có thời gian, trước khi bắt đầu Bài chơi về nhà bên dưới, vui lòng dành thời gian đưa ra **phản hồi mang tính xây dựng** cho ít nhất hai bài đăng khác cùng trình độ với bạn từ thử thách War ở Level 7 (được đăng trên [diễn đàn](http://gamedesignconcepts.aceboard.com/)), và cũng cho ít nhất ba bài đăng khác ở trình độ thấp hơn bạn (trừ khi bạn đăng bài ở nhóm Vòng tròn xanh lá).

[112] Hãy cố gắng hoàn thành phản hồi của bạn vào hoặc trước thứ Hai, ngày 27 tháng 7, lúc 12 giờ trưa giờ GMT.

[113] ## Bài chơi về nhà

[114] Hãy cùng thực hành khả năng tìm ra các cơ chế làm nảy sinh một loại niềm vui cụ thể. Loại niềm vui mà chúng ta sẽ xem xét ở đây là **phá hoại / chơi xấu (griefing)** (tức là tìm thấy sự thích thú từ hành động phá hỏng sự thích thú của người khác).

[115] Hãy tạo ra một ý tưởng (concept) cho một game được xây dựng để thu hút riêng nhóm người thích phá hoại (*tức là *kiểu người chơi "Kẻ phá đám" của Bartle). Đăng nó lên diễn đàn. **Bạn không cần phải tạo ra luật chơi cho game.** Chỉ cần tạo ra một ý tưởng bao gồm đủ thông tin để truyền đạt được lối chơi sẽ trông như thế nào

[116] Bài đăng của bạn nên bao gồm những nội dung sau:

[117] - Phương tiện hoặc nền tảng mục tiêu. Đây là game PC? Console? Board game hay card game? Nhập vai trên bàn (Tabletop RPG)?

[118] - Số lượng người chơi

[119] - Một hoặc hai đoạn văn mô tả ý tưởng game

[120] - Một đoạn văn khác giải thích tại sao ý tưởng này sẽ thu hút thị trường mục tiêu.

[121] Hãy đăng bài vào diễn đàn gần nhất với trình độ kỹ năng và kinh nghiệm của bạn với tư cách là một nhà thiết kế:

[122] Người mới bắt đầu (Beginner), có ít hoặc chưa có kinh nghiệm trước khi tham gia khoá học này.

![Vòng tròn xanh lá: mức dễ](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/greencircle.gif)

[123] Trung cấp (Intermediate), đã qua một số môn học hoặc tiếp xúc với thiết kế game nhưng có ít hoặc chưa có kinh nghiệm chuyên môn.

![Ô vuông xanh dương: mức vừa](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/bluesquare.gif)

[124] Nâng cao (Advanced), có ít nhất một vài kinh nghiệm chuyên môn với tư cách là nhà thiết kế game đã có sản phẩm phát hành.

![Kim cương đen: mức khó](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/blackdiamond.gif)

[125] Hãy đăng bài của bạn vào hoặc trước thứ Hai, ngày 27 tháng 7, lúc 12 giờ trưa giờ GMT. Sau đó, hãy **đưa ra phản hồi mang tính xây dựng** cho ít nhất hai bài đăng khác trong cùng diễn đàn, *và* ít nhất ba bài đăng ở một diễn đàn "thấp hơn" của bạn nếu bạn đăng bài ở nhóm Ô vuông xanh dương hoặc Kim cương đen, trước thứ Năm, ngày 30 tháng 7.

[126] ## Thử thách nhỏ

[127] Bạn có thể nghĩ ra một loại niềm vui mới không? Hãy mô tả nó và lý giải tại sao nó lại vui trong tối đa 135 ký tự. Đăng lên Twitter kèm thẻ #GDCU. Hãy đóng góp nhiều ý tưởng nhất có thể. Tweet trước thứ Hai, ngày 27 tháng 7, lúc 12 giờ trưa giờ GMT.
