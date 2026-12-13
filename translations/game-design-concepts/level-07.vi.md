# Level 7: Ra quyết định và lý thuyết dòng chảy (flow)

Nguyên tác: *Game Design Concepts*, Level 7: Decision-Making and Flow Theory, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/20/level-7-decision-making-and-flow-theory/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.

[1] Tôi rất hào hứng với tuần học này, vì đây là lúc chúng ta thực sự đi sâu vào bản chất của thiết kế game, bắt đầu từ hôm nay với việc ra quyết định và tiếp tục vào thứ Năm tới với bản chất của sự vui vẻ. Đây là một vài chủ đề yêu thích nhất của tôi để thảo luận, bởi chính sự tương tác giữa người chơi và hệ thống là thứ phân biệt game với hầu hết các loại hình truyền thông truyền thống khác. Đây là nơi phép màu của việc chơi diễn ra, và với tư cách là một nhà thiết kế hệ thống, điều này chạm thẳng vào cốt lõi những gì tôi xử lý khi làm một game.

[2] ## Thông báo khoá học

[3] Tôi hiểu rằng với hơn 1400 học viên, quỹ thời gian rảnh của mỗi người sẽ có sự chênh lệch rất lớn. Một số bạn là sinh viên đang trong kỳ nghỉ và có thể dồn toàn lực vào khoá học này với tất cả các thử thách của nó. Những người khác thì đi làm toàn thời gian và phải ưu tiên lo cho bản thân và gia đình trước hết. Một số bạn lại đang trải qua những biến cố mang tính cá nhân, chẳng hạn như chuyển đến thành phố mới hoặc đối mặt với sự ra đi của người thân. Tất cả những điều này đều hoàn toàn dễ hiểu và nằm trong dự liệu.

[4] Vì vậy, tôi muốn làm rõ kỳ vọng của mình. Kỳ vọng của tôi là mỗi bạn hãy dành cho việc học của mình những gì bạn có thể. Hy vọng của tôi là bạn sẽ nhận lại được từ khoá học này nhiều hơn những gì bạn bỏ ra. Chỉ vậy thôi.

[5] Nếu có tuần nào đó bạn không thể làm gì hơn ngoài việc đọc blog, thì đó chính là điều bạn nên làm. Rõ ràng bạn sẽ học được nhiều hơn nếu làm các thử thách, nhưng nếu không thể, thà làm một chút còn hơn là bỏ ngang tất cả. Khoá học này không nhất thiết phải là một cuộc chơi "được ăn cả, ngã về không", và tôi chưa bao giờ có ý định biến nó thành như vậy.

[6] Nếu bạn buộc phải sắp xếp thứ tự ưu tiên, tôi xin gợi ý như sau:

[7] - Đầu tiên, hãy đọc blog. Đây là nền tảng của mọi thứ khác trong khoá học, nên nếu bạn không thể làm gì khác, hãy làm việc này. Việc này bao gồm cả các bài đọc được dẫn nguồn trong blog từ các tài liệu khác. (Nếu bạn bị tụt lại phía sau, hy vọng bạn có thể đọc bù sau đó. Tôi sẽ giữ blog này trực tuyến sau khi khoá học kết thúc.)

[8] - Nếu sau đó bạn có thêm chút thời gian, nhưng không đủ để làm tất cả, vui lòng đưa ra phản hồi và đánh giá chéo cho các học viên khác trên [diễn đàn](http://gamedesignconcepts.aceboard.com/), tại mục Project Postings. Tôi nghĩ những người đã dành thời gian làm thử thách và đăng bài xứng đáng nhận được phản hồi, mà giới hạn thời gian không cho phép tự tay tôi làm việc đó, nên hoạt động này bắt buộc phải do người tham gia tự thúc đẩy từ cơ sở. Như một phép lịch sự dành cho người khác, hãy làm việc này nếu bạn có thể.

[9] - Nếu bạn có toàn bộ thời gian cần thiết, hãy làm thử thách và đăng bài.

[10] ## Kết quả thử thách nhỏ

[11] Dưới đây là một vài câu trả lời tiêu biểu cho thử thách nhỏ kỳ trước (đề xuất một ý tưởng cho một game nghệ thuật):

[12] - Một game nơi người chơi có một mục tiêu bí mật và cố gắng đoán mục tiêu của những người chơi khác, như một phép ẩn dụ cho quá trình trưởng thành của người đồng tính.

[13] - Một game tương tự *The Sims*, ngoại trừ việc thực hiện các chức năng ngày càng trở nên khó khăn hơn theo thời gian, nhằm truyền tải cảm giác của người mắc bệnh Alzheimer.

[14] - Một game bắn súng góc nhìn thứ nhất mà người chơi chỉ được nhìn thấy một đường thẳng duy nhất biểu thị tầm nhìn của mình, thể hiện góc nhìn của một nhân vật 2D trong thế giới Flatland.

[15] - Một game chủ đề phù thuỷ nơi hiệu ứng của các phép thuật được thiết kế ngay trong quá trình chơi.

[16] ## Bài đọc

[17] Hãy đọc các tài liệu sau:

[18] - *Challenges for Game Designers*, Chương 5 và 6 (May rủi / Kỹ năng chiến lược)

[19] - *A Theory of Fun for Game Design*, Chương 1, 2 và 3 (Tại sao viết cuốn sách này / Bộ não hoạt động như thế nào / Game là gì)… nếu bạn quyết định tìm đọc cuốn sách này. Trong một bình luận trước đó, có người gợi ý rằng ban đầu chỉ nên đọc các khung truyện tranh trên mỗi trang trước, sau đó mới quay lại đọc phần chữ.

[20] - [Building a Princess Saving App](http://lostgarden.com/Mixing_Games_and_Applications.pdf) (PDF) của Dan Cook. Bài viết này thực chất được viết cho đối tượng là các nhà thiết kế tương tác để giải thích những ứng dụng phục vụ công việc có thể học được gì từ game. Tuy nhiên, trong quá trình đó, bài viết cũng chạm tới một số khái niệm cốt lõi của thiết kế game và bản chất của sự "vui vẻ", vốn chính xác là điều chúng ta đang bàn luận hôm nay.

[21] ## Các quyết định

[22] Như Costikyan đã chỉ ra trong *I Have No Words*, chúng ta thường dùng từ khoá thời thượng "tính tương tác" khi mô tả game trong khi thực chất ý của chúng ta là "việc ra quyết định". Về bản chất, các quyết định chính là những gì người chơi *làm* trong một game. Loại bỏ toàn bộ quyết định và bạn sẽ có một bộ phim hay một hoạt động tuyến tính nào đó khác, chứ không phải một game. Như đã chỉ ra trong cuốn *Challenges*, có hai ngoại lệ quan trọng, tức là những game hoàn toàn không có quyết định nào: một số game trẻ em và một số trò cờ bạc. Đối với trò cờ bạc, việc thiếu vắng quyết định là điều có thể chấp nhận được. Sự "vui vẻ" của trò chơi đến từ cảm giác hồi hộp khi có thể thắng hoặc thua những khoản tiền lớn; loại bỏ khía cạnh đó đi và hầu hết các trò cờ bạc thiếu quyết định bỗng mất hết sức hấp dẫn. Ở nhà khi chỉ chơi bằng phỉnh, bạn sẽ chơi những game như *Blackjack* hay *Poker* vốn có những quyết định thực sự; bạn có lẽ sẽ không chơi *Craps* hay máy đánh bạc nếu không có tiền dính líu vào.

[23] Bạn có thể tự hỏi, điều gì ở các game trẻ em lại cho phép chúng hoàn toàn vắng bóng các quyết định? Chúng ta sẽ bàn tới điều đó ngay sau đây.

[24] Ngoài hai ngoại lệ đó ra, hầu hết các game đều có một hình thức ra quyết định nào đó, và chính tại đây một game có thể trở nên thú vị hơn hoặc kém thú vị đi. Sid Meier từng được trích dẫn với câu nói rằng một game hay là một chuỗi các quyết định thú vị (hoặc đại loại thế), và điều đó có phần đúng. Nhưng điều gì làm cho một quyết định trở nên "thú vị"? *Battleship* là một game có rất nhiều quyết định nhưng lại không mấy thú vị đối với hầu hết người lớn; tại sao vậy? Điều gì làm cho các quyết định trong *Settlers of Catan* thú vị hơn *Monopoly*? Quan trọng nhất, làm thế nào bạn có thể thiết kế những game của riêng mình sao cho chúng có những quyết định thực sự cuốn hút?

[25] ## Những điều không nên làm

[26] Trước khi mô tả các loại quyết định tốt, cần phải giải thích một số dạng **quyết định kém thú vị** thường gặp trong game. Lưu ý rằng các thuật ngữ ở đây (hiển nhiên, vô nghĩa, mù quáng) là do tôi tự đặt, và chưa phải là thuật ngữ "chính thức" của ngành game. Ít nhất là chưa.

[27] - **Quyết định vô nghĩa** có lẽ là loại tệ nhất: có một lựa chọn được đưa ra, nhưng nó không có tác động gì đến lối chơi. Nếu bạn có thể đánh một trong hai lá bài nhưng cả hai lá đều giống hệt nhau, thì đó chẳng thực sự là một lựa chọn.

[28] - **Quyết định hiển nhiên** ít ra còn có tác động đến game, nhưng rõ ràng chỉ có một đáp án đúng, nên nó cũng chẳng thực sự là một lựa chọn. Phần lớn thời gian, việc chọn số lượng xúc xắc để tung trong board game *RISK* rơi vào loại này; nếu bạn đang tấn công với từ 3 đạo quân trở lên, bạn có "quyết định" là tung 1, 2 hay 3 viên xúc xắc… nhưng tỷ lệ thắng của bạn cao hơn khi tung cả 3 viên, nên đó chẳng phải là một quyết định thực sự ngoại trừ những trường hợp rất đặc biệt. Một ví dụ tinh tế hơn là một game như *Trivial Pursuit*. Mỗi lượt bạn được nhận một câu hỏi đố vui, và nếu biết đáp án đúng, có thể nói bạn đứng trước một quyết định: nói ra đáp án đúng, hoặc không. Ngoại trừ việc chẳng bao giờ có lý do gì để *không* nói ra đáp án đúng nếu bạn biết. Sự vui vẻ của game này đến từ việc khoe kiến thức đố vui của bạn, chứ không phải từ việc thực hiện bất kỳ nước đi chiến lược xuất sắc nào. Tôi nghĩ đây cũng là lý do tại sao các chương trình đố vui như *Jeopardy!* xem thì vui hơn là chơi.

[29] - **Quyết định mù quáng** có tác động đến game, và đáp án cũng không hiển nhiên, nhưng giờ lại nảy sinh một vấn đề khác: người chơi không có đủ thông tin để dựa vào đó mà ra quyết định, nên về bản chất nó là ngẫu nhiên. Chơi *Oẳn tù tì* với một đối thủ ra chiêu hoàn toàn ngẫu nhiên rơi vào loại này; lựa chọn của bạn ảnh hưởng đến kết cục của game, nhưng bạn không có cách nào biết được nên chọn gì.

[30] Nhìn chung, những loại quyết định này chẳng mấy vui vẻ. Chúng không đặc biệt thú vị. Cả ba đều gây lãng phí thời gian của người chơi. Quyết định vô nghĩa có thể bị loại bỏ, quyết định hiển nhiên có thể được tự động hoá, và quyết định mù quáng có thể được ngẫu nhiên hoá mà hoàn toàn không ảnh hưởng gì đến kết cục của game.

[31] Trong bối cảnh này, ta bỗng dễ dàng thấy được tại sao rất nhiều game lại không thực sự cuốn hút.

[32] Hãy xem xét game đố vui đã phổ biến hoá thể loại này, *Trivial Pursuit*. Đầu tiên bạn tung xúc xắc và di chuyển theo bất kỳ hướng nào, nên việc dừng lại ở vị trí nào là một quyết định. Chỉ có một vài ô trên bàn cờ giúp bạn tiến tới điều kiện chiến thắng, nên nếu bạn có thể dừng ở một trong những ô đó thì đó là một quyết định hiển nhiên. Nếu không thể, lựa chọn của bạn thường quy về việc bạn mạnh nhất ở chủ đề nào, điều này một lần nữa lại hiển nhiên (hoặc mù quáng, ở mức độ bạn không biết mình sẽ nhận được câu hỏi gì trong mỗi chủ đề cho đến sau khi đã chọn). Sau khi di chuyển xong, bạn được hỏi một câu đố. Nếu bạn không biết câu trả lời, chẳng có quyết định nào để đưa ra cả. Nếu bạn *có* biết câu trả lời, có một quyết định là nên nói ra hay không… nhưng chẳng có lý do gì để không nói, nên một lần nữa đó lại là một quyết định hiển nhiên.

[33] Hoặc hãy xem xét board game *Battleship* vốn dĩ cứ liên tục xuất hiện trong các cuộc thảo luận của chúng ta. Hầu như mọi quyết định được đưa ra trong game này đều là mù quáng. Bạn không được cung cấp thông tin nào để làm cơ sở cho quyết định bắn vào ô nào. Một khi đã bắn trúng tàu địch, bạn đúng là có *một ít* thông tin, nhưng bạn vẫn không biết con tàu nằm theo hướng nào (ngang hay dọc) hay hai đầu mút của nó ở đâu, nên quyết định chỉ bị giới hạn phạm vi hơn chứ không hề bớt mù quáng hơn.

[34] Hoặc hãy xem xét *Cờ ca-rô 3x3 (Tic-Tac-Toe)*, trò chơi có những quyết định chiến lược thú vị cho đến khi bạn đạt đến độ tuổi làm chủ được nó và nhận ra cách để luôn thắng hoặc hoà, lúc đó các quyết định trở nên hiển nhiên.

[35] ## Điều gì tạo nên những quyết định tốt?

[36] Giờ chúng ta đã biết điều gì tạo nên những quyết định *yếu kém*, câu trả lời dễ nhất là "đừng làm thế!" Nhưng chúng ta có thể đi xa hơn một chút. Nhìn chung, những quyết định *thú vị* luôn bao hàm một dạng **đánh đổi** nào đó. Nghĩa là bạn từ bỏ một thứ để đổi lấy một thứ khác. Chúng có thể mang nhiều hình thức khác nhau. Dưới đây là một vài ví dụ (một lần nữa tôi dùng thuật ngữ do chính mình đặt ra ở đây):

[37] - **Trao đổi tài nguyên**. Bạn từ bỏ một thứ để đổi lấy một thứ khác, trong khi cả hai đều có giá trị. Thứ nào có giá trị *hơn*? Đây là một sự đánh giá về mặt giá trị, và khả năng đánh giá hoặc dự đoán chính xác giá trị của người chơi chính là yếu tố định đoạt kết cục của game.

[38] - **Rủi ro đối đầu phần thưởng**. Một lựa chọn thì an toàn. Lựa chọn kia có phần thưởng tiềm năng lớn hơn, nhưng cũng đi kèm rủi ro thất bại cao hơn. Việc bạn chọn an toàn hay mạo hiểm phụ thuộc một phần vào tình thế của bạn đang tuyệt vọng đến mức nào, và một phần vào phân tích của bạn xem nó an toàn hay nguy hiểm *đến mức nào*. Kết cục được định đoạt bởi lựa chọn của bạn, cộng thêm một chút may mắn… nhưng qua một số lượng lựa chọn đủ lớn, yếu tố may mắn có thể tự cân bằng và người chơi có kỹ năng tốt hơn nhìn chung sẽ thắng. (Hệ quả: nếu bạn muốn game của mình có nhiều yếu tố may mắn hơn, hãy giảm tổng số lượng quyết định xuống.)

[39] - **Lựa chọn hành động**. Bạn có một vài việc tiềm năng có thể làm, nhưng bạn không thể làm tất cả. Người chơi phải chọn ra những hành động mà họ cảm thấy quan trọng nhất tại thời điểm đó.

[40] - **Ngắn hạn đối đầu dài hạn**. Bạn có thể có một thứ ngay bây giờ, hoặc một thứ tốt hơn về sau. Người chơi phải cân bằng giữa nhu cầu trước mắt và các mục tiêu dài hạn.

[41] - **Thông tin xã hội**. Trong những game cho phép đánh lừa, thoả thuận và đâm sau lưng, người chơi phải chọn giữa việc chơi trung thực hay không trung thực. Sự không trung thực có thể giúp bạn thu lợi nhiều hơn trong giao kèo hiện tại, nhưng có thể khiến người chơi khác ngại giao dịch với bạn trong tương lai. Trong một game đúng (hoặc sai) hoàn cảnh, việc đâm sau lưng đối thủ có thể dẫn đến những hệ quả rất tiêu cực ngoài đời thực.

[42] - **Tình thế tiến thoái lưỡng nan**. Bạn buộc phải từ bỏ một trong số nhiều thứ. Thứ nào là thứ bạn có thể chịu mất nhất?

[43] Hãy để ý sợi chỉ đỏ xuyên suốt ở đây. Tất cả những quyết định này đều đòi hỏi người chơi phải đánh giá giá trị của một thứ gì đó, nơi các giá trị luôn biến động, không phải lúc nào cũng chắc chắn và không hề hiển nhiên.

[44] Lần tới khi bạn chơi một game mà bạn thực sự thích, hãy nghĩ xem bạn đang đưa ra những loại quyết định nào. Nếu bạn có một game cụ thể nào đó mà bạn cực kỳ *ghét*, hãy nghĩ về những quyết định được đưa ra trong đó nữa. Bạn có thể sẽ khám phá ra điều gì đó về bản thân, xét trên khía cạnh những kiểu quyết định mà bạn thích thực hiện.

[45] ## Vậy còn các game hành động thì sao?

[46] Đến đây, những người chơi video game trong số các bạn đang tự hỏi tất cả những điều này áp dụng thế nào cho một game Bắn súng góc nhìn thứ nhất mới nhất. Rốt cuộc thì, bạn đâu có thực sự ngồi tính toán chiến lược về sự đánh đổi trong quản lý tài nguyên giữa lúc trận chiến đang nảy lửa với đạn bay và tiếng nổ vang rền xung quanh.

[47] Câu trả lời ngắn gọn ở đây là bạn *vẫn đang* đưa ra những quyết định thú vị trong các game như vậy, và thực tế là bạn đang đưa ra chúng với tốc độ nhanh hơn bình thường rất nhiều – thường là vài quyết định có ý nghĩa mỗi giây. Để bù đắp cho áp lực thời gian căng thẳng đó, các quyết định có xu hướng đơn giản hơn nhiều: bắn hay né? Ngắm hay di chuyển? Cúi người hay nhảy lên?

[48] Thực tế, giới hạn thời gian có thể được dùng để biến một quyết định hiển nhiên thành một quyết định có ý nghĩa. Một cách nói khác mà tôi thích dùng hơn là **áp lực thời gian làm chúng ta ngu đi**. Để có một cuộc thảo luận thấu đáo hơn về game hành động và mối liên hệ giữa kỹ năng với chúng, hãy xem Chương 7 (Kỹ năng phản xạ) trong cuốn *Challenges for Game Designers*.

[49] ## Quyết định cảm xúc

[50] Có một nhóm quyết định rất hữu ích để xem xét: những quyết định mang lại tác động cảm xúc cho người chơi. Quyết định nên cứu người bạn đồng hành (trong khi phải dùng một ít vật tư quý giá của mình) hay bỏ mặc anh ta chết (có khả năng tự tước đi sự hỗ trợ từ AI về sau) trong *Far Cry* là một quyết định về tài nguyên, nhưng nó cũng được chủ đích tạo ra để trở thành một quyết định cảm xúc – và chắc chắn, một quyết định y hệt được đưa ra trên chiến trường ngoài đời thực sẽ không chỉ dừng lại ở việc phân tích nguồn lực sẵn có và xác suất. Tương tự, đa số người chơi không chơi hết một game có các lựa chọn đạo đức (như *Knights of the Old Republic* hay *Fable*) theo hướng thuần ác – không phải vì "cái ác" là một chiến lược kém tối ưu, mà bởi vì ngay cả trong một thế giới mô phỏng hư cấu, rất nhiều người không thể chịu nổi ý nghĩ tra tấn và giết hại những người ngoài cuộc vô tội.

[51] Hoặc hãy xem xét một quyết định phổ biến được đưa ra khi bắt đầu nhiều board game: bạn chọn màu gì? Màu sắc thường chỉ là một cách để nhận diện riêng biệt quân cờ của người chơi trên bàn cờ, và không có tác động gì đến lối chơi. Tuy nhiên, nhiều người có một màu yêu thích mà họ luôn chọn chơi, và có thể trở nên khá gắn bó về mặt cảm xúc với màu sắc "của họ". Sẽ khá giải trí khi hai người chơi vốn "luôn" chơi màu Xanh lá lần đầu chơi cùng nhau và bắt đầu tranh cãi xem ai được lấy màu Xanh lá. Nếu màu sắc của người chơi không ảnh hưởng đến lối chơi, thì đó là một quyết định vô nghĩa. Do đó, lẽ ra nó *phải* kém thú vị, vậy mà nghịch lý thay, một số người chơi lại thấy nó khá có ý nghĩa. Lý do là họ đã đầu tư cảm xúc vào kết cục đó. Nói vậy không có nghĩa là bạn có thể che đậy một game tồi bằng cách nhồi nhét cảm xúc một cách giả tạo; mà đúng hơn, với tư cách là một nhà thiết kế, hãy nhận thức được những quyết định nào mà người chơi của bạn dường như phản ứng lại ở cấp độ cảm xúc.

[52] ## Lý thuyết dòng chảy (flow)

[53] Hãy nói một chút về khái niệm đầy mơ hồ này: sự "vui vẻ". Người ta bảo rằng game thì phải vui. Vai trò của một nhà thiết kế game, trong hầu hết các trường hợp, là lấy một game và làm cho nó vui. Tôi đã dùng từ "vui" rất nhiều trong khoá học này mà chưa thực sự định nghĩa nó, và điều đó dễ hiểu là đã khiến một số bạn cảm thấy không thoải mái. Hãy để ý rằng tôi thường đặt từ "vui" trong dấu ngoặc kép, một cách có chủ đích. Lý do của tôi là "vui" không phải là một từ đặc biệt hữu ích đối với các nhà thiết kế game. Chắc chắn là theo bản năng chúng ta biết nó nghĩa là gì, nhưng bản thân từ này chẳng cho chúng ta biết chút gì về cách *tạo ra* sự vui vẻ. Vui là gì? Nó đến từ đâu? Điều gì ngay từ đầu đã làm cho game trở nên vui vẻ? Chúng ta sẽ tiếp tục bàn về điều này vào thứ Năm, nhưng tôi muốn bắt đầu nói về nó ngay bây giờ. Tôi chắc bạn cũng đồng ý rằng như thế là đã đợi đủ lâu rồi.

[54] Những quyết định thú vị có vẻ như có thể mang lại sự vui vẻ. Có phải chỉ có thế thôi không? Không hẳn, bởi vì điều đó không nói lên gì về việc *tại sao* những kiểu quyết định này lại vui. Hoặc tại sao những quyết định *kém thú vị* vẫn vui đối với trẻ em. Để trả lời cho điều này, chúng ta tìm đến Raph Koster.

[55] Phần lớn nội dung cuốn *Theory of Fun* của Koster tựu trung lại ở điều này: **sự vui vẻ của game đến từ việc làm chủ kỹ năng**. Đây là một tuyên bố khá táo bạo, bởi vì nó đánh đồng "sự vui vẻ" với "việc học"… và ít nhất là khi tôi lớn lên, tất cả chúng ta đều quen với việc gắn liền "việc học" với "trường học", vốn là thứ *kém* vui nhất mà bạn có thể tưởng tượng ra. Vì vậy, điều này cần được giải thích một chút.

[56] *Theory of Fun* dựa nhiều vào công trình của nhà tâm lý học Mihaly Csikszentmihalyi (phát âm y hệt như cách viết, phòng trường hợp bạn đang thắc mắc), người đã nghiên cứu cái mà ông gọi là trạng thái tinh thần "dòng chảy (flow)" (đôi khi chúng ta gọi là đang "ở trong dòng chảy (flow)" hay "nhập tâm"). Đây là trạng thái tập trung chú ý cao độ, nơi bạn gạt bỏ mọi thứ ngoại trừ nhiệm vụ bạn đang dồn tâm trí vào, bạn trở nên cực kỳ năng suất, và bộ não tiết ra cho bạn một liều chất dẫn truyền thần kinh tạo khoái cảm – ở trong trạng thái dòng chảy (flow) thực sự là một sự hưng phấn tự nhiên.

[57] Csikszentmihalyi đã xác định ba điều kiện cần để một trạng thái dòng chảy (flow) tồn tại:

[58] - Bạn phải đang thực hiện một **hoạt động đầy thử thách** đòi hỏi **kỹ năng**.

[59] - Hoạt động đó phải cung cấp **mục tiêu rõ ràng** và **phản hồi**.

[60] - Kết cục là **không chắc chắn** nhưng có thể bị **tác động** bởi hành động của bạn. (Csikszentmihalyi gọi đây là "nghịch lý của sự kiểm soát": bạn kiểm soát hành động của mình, điều này mang lại cho bạn sự kiểm soát gián tiếp đối với kết cục, nhưng bạn không có quyền kiểm soát *trực tiếp* đối với kết cục đó.)

[61] Nếu bạn ngẫm nghĩ về điều đó, những yêu cầu này hoàn toàn hợp lý. Ngay từ đầu tại sao bộ não của bạn lại cần bước vào trạng thái dòng chảy (flow), chặn đứng mọi kích thích bên ngoài và tập trung cao độ sự chú ý vào một hoạt động duy nhất? Nó chỉ làm điều này nếu cần thiết phải như vậy để thành công trong nhiệm vụ đó. Cần phải có những điều kiện nào để trạng thái dòng chảy (flow) tạo nên sự khác biệt giữa thành công và thất bại? Hãy xem lại bên trên – bạn cần có khả năng tác động đến hoạt động đó thông qua kỹ năng của mình để hướng tới một mục tiêu đã biết.

[62] Csikszentmihalyi cũng đưa ra năm hệ quả của việc ở trong trạng thái dòng chảy (flow):

[63] - Sự hoà nhập giữa hành động và nhận thức: hành động/phản ứng diễn ra tự phát, tự động. Nói cách khác, bạn chuyển sang chế độ lái tự động, làm mọi thứ mà không cần suy nghĩ về chúng. (Thực tế, bộ não của bạn đang hoạt động nhanh hơn cả tốc độ của suy nghĩ – hãy nghĩ về một lần bạn chơi một game như *Tetris* và rơi vào trạng thái dòng chảy (flow), rồi đến một lúc nào đó bạn chợt nhận ra mình đang chơi cực kỳ tốt, và rồi bạn tự hỏi làm sao mình có thể theo kịp những khối gạch đang rơi nhanh như thế, và ngay khi bạn bắt đầu nghĩ về điều đó thì các khối gạch *đã* rơi quá nhanh thật và bạn thua. Hoặc có lẽ chỉ mình tôi bị vậy.)

[64] - Tập trung vào các nhiệm vụ tức thời: sự tập trung hoàn toàn, không hề có sự vẩn vơ trong tâm trí. Bạn không nghĩ về những đánh đổi dài hạn hay các nhiệm vụ khác; tâm trí bạn nằm trọn ở hiện tại ngay lúc này, bởi vì nó *buộc* phải như vậy.

[65] - Đánh mất nhận thức về bản thân, đánh mất cái tôi. Khi bạn ở trong trạng thái dòng chảy (flow), bạn hoà làm một với môi trường xung quanh (theo một cách rất Thiền, tôi đoán vậy).

[66] - Có sự biến dạng về cảm nhận thời gian. Kỳ lạ thay, điều này có thể diễn ra theo cả hai chiều. Trong một số trường hợp, chẳng hạn như ví dụ về *Tetris* của tôi, thời gian có thể dường như chậm lại và mọi thứ trông như đang diễn ra ở chế độ quay chậm. (Thực ra, điều đang xảy ra là bộ não của bạn hoạt động hiệu quả đến mức nó đang chạy *nhanh hơn*; mọi thứ khác vẫn diễn ra ở tốc độ y nguyên, nhưng bạn đang nhìn nhận sự việc từ hệ quy chiếu của riêng mình.) Những lúc khác, thời gian có thể dường như trôi nhanh hơn; một ví dụ phổ biến là ngồi xuống chơi game "chỉ năm phút thôi"… và rồi sáu tiếng đồng hồ sau, chợt nhận ra mình đã đốt sạch cả buổi tối.

[67] - Trải nghiệm của bản thân hoạt động đó là mục đích tự thân; nó được thực hiện vì chính bản thân nó chứ không phải vì một phần thưởng bên ngoài. Một lần nữa, điều này củng cố cho toàn bộ câu chuyện "ngay lúc này, ngay tại đây", vì bạn không ở trong một trạng thái tinh thần cho phép nghĩ xa đến thế.

[68] Tôi thấy thật trớ trêu khi một đứa trẻ điển hình đang ở trong trạng thái tinh thần "đừng làm phiền, con đang chơi game", thì phụ huynh lại phàn nàn rằng chúng đang "mất tập trung, hồn treo ngược cành cây". Thực tế, người chơi game đang ở trong trạng thái dòng chảy (flow), và họ đang "tập trung cao độ *vào*" game.

[69] ## Trạng thái dòng chảy (flow) trong game

[70] Đơn giản hoá điều này một chút, chúng ta biết rằng để ở trong trạng thái dòng chảy (flow), một hoạt động phải **đầy thử thách**. Nếu nó quá dễ, bộ não chẳng có lý do gì để lãng phí các chu kỳ xử lý tinh thần dư thừa, vì một kết cục tích cực đã được đảm bảo sẵn. Nếu nó quá khó, bộ não *vẫn* chẳng có lý do gì để cố gắng hết sức, vì nó biết đằng nào mình cũng sẽ thất bại. Mục tiêu là chạm tới điểm ngọt ngào nơi người chơi có thể thành công… nhưng chỉ khi họ cố gắng hết sức. Bạn sẽ thường thấy một biểu đồ trông như thế này để minh hoạ:

![Biểu đồ dòng chảy của Csikszentmihalyi: thử thách so với kỹ năng](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/czikszentmihalyi.jpg)

[71] Tất cả những gì biểu đồ này nói lên là nếu bạn có trình độ kỹ năng cao và được giao một nhiệm vụ dễ, bạn sẽ thấy chán; nếu bạn có trình độ kỹ năng thấp và được giao một nhiệm vụ khó, bạn sẽ thấy ức chế; nhưng nếu mức độ thử thách của một hoạt động tương xứng với trình độ kỹ năng hiện tại của bạn… trạng thái dòng chảy (flow) sẽ xuất hiện! Và điều này tốt cho game, vì đây là nơi phần lớn sự vui vẻ của game sinh ra.

[72] Lưu ý rằng "dòng chảy (flow)" và "vui vẻ" không phải là hai từ đồng nghĩa, mặc dù chúng có liên quan đến nhau. Bạn có thể ở trong trạng thái dòng chảy (flow) mà không cần chơi game (và thực tế là không cần cảm thấy vui vẻ). Ví dụ, một nhân viên văn phòng có thể rơi vào trạng thái dòng chảy (flow) khi điền một loạt các biểu mẫu. Họ có thể đang vận hành ở ngưỡng giới hạn khả năng của mình để điền các biểu mẫu một cách hiệu quả nhất có thể, nhưng có thể không có sự học hỏi thực sự nào diễn ra, và quá trình đó có thể không vui vẻ, mà chỉ mang tính chất thiền định. (Cảm ơn Raph đã làm rõ điều này giúp tôi.)

[73] ## Một vấn đề nhỏ

[74] Khi bạn đối mặt với một nhiệm vụ đầy thử thách, bạn sẽ giỏi hơn ở nhiệm vụ đó. Nó vui là vì bạn đang *học*, nhớ chứ? Vì vậy, hầu hết mọi người bắt đầu một hoạt động (như chơi game) với trình độ kỹ năng thấp, và nếu game cung cấp những nhiệm vụ dễ, thì mọi chuyện vẫn ổn thoả. Nhưng điều gì xảy ra khi người chơi đạt được một mức độ thành thạo nhất định? Nếu họ cứ tiếp tục nhận được những nhiệm vụ dễ y như cũ, game sẽ trở nên nhàm chán. Về bản chất, đây là điều xảy ra trong *Cờ ca-rô 3x3 (Tic-Tac-Toe)* khi một đứa trẻ chuyển sang giai đoạn hiểu được chiến lược của trò chơi.

[75] Nhân tiện, giờ chúng ta đã có thể trả lời câu hỏi ban nãy: tại sao các game trẻ em có thể thoát tội dù thiếu vắng việc ra quyết định có ý nghĩa? Câu trả lời là trẻ nhỏ vẫn đang học những kỹ năng quý giá từ các game này: cách tung xúc xắc, cách di chuyển quân cờ trên bàn cờ, cách quay con quay, cách chơi theo lượt, cách đọc và tuân theo luật chơi, cách xác định khi nào game kết thúc và ai thắng, v.v. Những kỹ năng này không phải bẩm sinh mà phải được dạy và học thông qua việc chơi lặp đi lặp lại. Khi đứa trẻ làm chủ được những kỹ năng này, đó cũng là lúc những game không có quyết định ngừng mang lại sức hấp dẫn lâu dài.

[76] Lý tưởng nhất, với tư cách là một nhà thiết kế game, bạn sẽ muốn game của mình có giá trị chơi lâu dài hơn một chút so với *Cờ ca-rô 3x3 (Tic-Tac-Toe)*. Bạn có thể làm gì? Game cung cấp một số giải pháp. Trong số đó có:

[77] - Tăng dần độ khó khi game tiến triển (đôi khi chúng ta gọi đây là "nhịp độ" của game). Khi người chơi giỏi hơn, họ được tiếp cận với các Level hoặc khu vực khó hơn trong game. Điều này rất phổ biến ở các video game chia theo Level.

[78] - Các mức độ khó hoặc chấp điểm (handicap), nơi những người chơi giỏi hơn có thể chọn đối mặt với những thử thách khó khăn hơn.

[79] - Điều chỉnh độ khó động ("DDA"), một dạng đặc biệt của vòng phản hồi âm nơi game tự điều chỉnh độ khó trong lúc chơi dựa trên màn thể hiện của người chơi.

[80] - Đối thủ là con người. Chắc chắn rồi, bạn có thể giỏi lên trong game… nhưng nếu đối thủ của bạn cũng đang giỏi lên, game vẫn có thể giữ được tính thử thách nếu nó có chiều sâu đủ lớn. (Cách này có thể thất bại nếu trình độ kỹ năng của các người chơi bị lệch pha nhau. Tôi thích chơi game với vợ mình, và cả hai chúng tôi thường bắt đầu ở cùng một trình độ kỹ năng với bất kỳ game mới nào thực sự cuốn hút cả hai… nhưng rồi đôi khi, một trong hai người sẽ chơi game đó rất nhiều và trở nên giỏi hơn người kia quá mức, đến nỗi game đó coi như hỏng hẳn đối với chúng tôi. Nó không còn là một thử thách nữa.)

[81] - Các thử thách bậc thầy do người chơi tạo ra, chẳng hạn như các Level mới do người chơi tự làm bằng các công cụ tạo Level.

[82] - Nhiều tầng lớp thấu hiểu (toàn bộ triết lý "một phút để học, cả đời để làm chủ" mà rất nhiều game chiến lược hướng tới). Bạn có thể học *Cờ vua* chỉ trong vài phút, vì chỉ có sáu loại quân cờ khác nhau… nhưng một khi đã nắm vững điều đó, bạn bắt đầu học về việc quân cờ nào mạnh nhất và hữu ích nhất trong các tình huống khác nhau, rồi bạn bắt đầu thấy được mối quan hệ giữa các quân cờ, thời gian và kiểm soát không gian, rồi bạn có thể nghiên cứu các thế khai cuộc kinh điển và các ván đấu nổi tiếng, cứ thế đi sâu mãi vào hang thỏ.

[83] - Game *[flOw](http://www.jenovachen.com/flowingames/implementations/flowing/core.html)* của Jenova Chen mang đến một giải pháp mới mẻ cho vấn đề này: cho phép người chơi thay đổi mức độ khó ngay trong lúc chơi dựa trên hành động của họ. Bạn thấy chán ư? Lặn sâu xuống vài tầng và nhịp độ hành động sẽ tăng lên khá nhanh. Bạn bị choáng ngợp ư? Bơi ngược lên các tầng nông hơn, dễ hơn (hoặc game sẽ tự động đẩy bạn ngược lên nếu cần).

[84] Bạn sẽ nhận thấy rằng khi chúng ta đọc trong một bài đánh giá rằng một game có "giá trị chơi lại" hoặc "nhiều giờ chơi", điều chúng ta thường *thực sự* muốn nói là game đó đặc biệt giỏi trong việc giữ chúng ta ở lại trạng thái dòng chảy (flow) bằng cách điều chỉnh mức độ khó để tiếp tục thử thách chúng ta khi chúng ta ngày càng giỏi hơn.

[85] ## Tại sao lại là game?

[86] Bạn có thể tự hỏi, nếu trạng thái dòng chảy (flow) mang lại nhiều khoái cảm đến thế và đó là nơi phát sinh ra thứ "niềm vui" đầy bí ẩn và khó nắm bắt này, tại sao chúng ta lại thiết kế game để làm điều này mà không phải một phương tiện nào khác? Ví dụ, tại sao không thiết kế các công việc *tạo ra năng suất* để khơi gợi trạng thái dòng chảy (flow), để có thể thu hút vài triệu người cùng làm việc nhằm tìm ra phương thuốc chữa bệnh ung thư thay vì chơi *World of Warcraft*? Tại sao không thiết kế các lớp học đại học để khơi gợi trạng thái dòng chảy (flow), để một sinh viên có thể học xong một môn học 50 giờ điển hình chỉ trong một tuần (giống hệt cách họ có thể chơi hết một game RPG dài 50 giờ trên máy *PlayStation* của mình) thay vì để môn học đó kéo dài tận 10 hay 15 tuần?

[87] Đơn giản là game có bản chất tự nhiên rất giỏi trong việc đưa người chơi vào trạng thái dòng chảy (flow), nên việc thiết kế một game vui dễ hơn nhiều so với việc thiết kế một khoá học Giải tích vui. Như Koster đã chỉ ra trong *A Theory of Fun*, bộ não là một cỗ máy khớp mẫu tuyệt vời, và việc tìm ra cũng như thấu hiểu các quy luật mẫu chính là điều diễn ra khi bộ não của chúng ta ở trong trạng thái dòng chảy (flow). Tôi nghĩ game làm nổi bật điều này cực kỳ tốt bởi vì bạn có ba tầng quy luật mẫu: cảm nhận Thẩm mỹ, nhận diện Động lực (dynamics), và cuối cùng là làm chủ Cơ chế (theo nghĩa của mô hình MDA). Vì mỗi game đều có ba lớp quy luật mẫu này, nên game thú vị gấp ba lần hầu hết các hoạt động khác.

[88] ## Game "Giáo dục giải trí" (Edutainment)

[89] Bạn có thể nghĩ rằng, nếu game giỏi dạy học đến thế và việc học lại mang đến nhiều khoái cảm đến vậy, thì các game giáo dục hẳn phải vui hơn bất cứ thứ gì. Tuy nhiên, trên thực tế, "Giáo dục giải trí" (Edutainment) lại là một từ nhạy cảm mà chúng ta chỉ nhắc đến khi bị ép buộc, vì đại đa số các game tự quảng cáo là "vui… *và* mang tính giáo dục!" thực chất chẳng đạt được vế nào cả. Chuyện gì đang xảy ra ở đây vậy?

[90] Nhiều game "Giáo dục giải trí" hoạt động thế này: đầu tiên bạn có một game, bạn chơi nó, và nó cũng hơi vui vui. Rồi sau đó game dừng lại, và cố nhét cho bạn một thứ *kiến thức học tập* gớm ghiếc, khó nuốt, kinh tởm nào đó. Và như một phần thưởng cho việc chịu khó học, bạn lại được chơi game tiếp. Lối chơi bị đóng khung như một *phần thưởng* cho nhiệm vụ học tập *vốn dĩ đầy khó chịu*. Chúng ta có một cái tên cho thứ này: **bông cải xanh phủ sô-cô-la**.

[91] Tôi nghĩ thiết kế này chứa đựng một sai lầm trong tư duy, và điều này đầu độc thiết kế của những game như vậy ngay từ cấp độ nền tảng, làm vô hiệu hoá toàn bộ tiền đề ban đầu. Sai lầm đó là sự tách biệt giữa "học" và "vui" bởi vì, như giờ bạn đã biết, đây không phải là hai khái niệm tách rời mà thực chất là đồng nhất (hoặc ít nhất là có mối liên hệ mật thiết). Giả định rằng việc học thì không vui và sự vui vẻ thì không thể tự thân mang tính giáo dục đã phá hỏng toàn bộ game… và vô tình, cũng củng cố thêm quan niệm cực kỳ tai hại rằng giáo dục là một việc vặt cực nhọc chứ không phải một niềm vui.

[92] Sẽ thật tuyệt vời nếu chúng ta có thể ngừng dạy bài học "học là không vui" đó cho con em mình. Chắc chắn cuộc sống của tôi với tư cách một người thầy sẽ dễ dàng hơn nhiều, nếu tôi không phải mất công thuyết phục sinh viên ngay từ đầu rằng các em nên có động lực nội tại để học tốt trong các lớp của tôi.

[93] Vậy nếu bạn muốn thiết kế một game có mục đích chính là giảng dạy thì sao? Đó là một chủ đề xứng đáng có hẳn một khoá học riêng. Câu trả lời ngắn gọn của tôi là: hãy bắt đầu bằng việc tách lọc ra những khía cạnh vốn dĩ thú vị của việc học các kỹ năng bạn muốn dạy, rồi sử dụng chính những thứ đó làm cơ chế cốt lõi của bạn. Bằng cách tích hợp việc học và lối chơi làm một (thay vì giữ chúng như hai khái niệm hay hoạt động tách biệt), bạn đã tiến một bước dài hướng tới thứ thực sự xứng đáng với nhãn hiệu "vui, và mang tính giáo dục".

[94] ## Đôi lời nhắn nhủ các giảng viên

[95] Nếu bạn đã chấp nhận mọi thứ trong bài học này cho đến giờ, bạn có thể thấy một sự tương đồng với công việc giảng dạy. Nếu việc học vốn dĩ là vui, hãy nghĩ xem bạn có thể làm gì để khơi gợi điều đó ra từ môn học của mình.

[96] - Sinh viên của bạn được đưa ra bao nhiêu quyết định thú vị? Tôi từng đọc một số liệu thống kê rằng sinh viên đại học trung bình giơ tay phát biểu trên lớp một lần mỗi mười tuần – tức là ba quyết định có ý nghĩa mỗi năm! Bạn có thể làm tốt hơn thế không? Hãy cân nhắc việc cho phép lựa chọn bài tập (với những sự đánh đổi được thiết kế sẵn: ví dụ, một bài tập về nhà dễ nhưng nhàm chán hoặc một bài khó nhưng thú vị). Hãy đặt thật nhiều câu hỏi trên lớp để lôi kéo sinh viên tham gia. Hãy tổ chức các buổi thảo luận hoặc tranh biện trên lớp.* *

[97] - Có phải quá nhiều sinh viên của bạn đang cảm thấy chán nản hoặc quá tải, vì lớp học của bạn đang ở mức độ khó quá thấp hoặc quá cao? Game cũng gặp vấn đề này, và thường giải quyết nó thông qua việc đưa vào nhiều mức độ khó; hãy cân nhắc áp dụng hệ thống chấm điểm phân tầng, nơi những sinh viên yếu hơn có thể qua môn nếu các em ít nhất chịu bỏ công sức nắm vững những kiến thức cơ bản, đồng thời cung cấp cho những sinh viên khá giỏi các bài tập nâng cao thú vị hơn. Hãy truyền tải nội dung khoá học theo từng lớp, đầu tiên đi qua những điều cực kỳ cơ bản theo cách "Nhập môn cho người mới" mà ai cũng hiểu được, sau đó bổ sung các chi tiết chính thực sự quan trọng, và cuối cùng đưa ra một số ứng dụng nâng cao mà chỉ một vài sinh viên có thể hiểu, nhưng đủ thú vị để các sinh viên ít nhất cũng có động lực vươn tới một chút.* *

[98] - Những game vui nhất được thiết kế theo hướng lấy người chơi làm trung tâm, tập trung trước hết vào việc mang lại một trải nghiệm chất lượng. Bạn có thể nhận ra ngay một game mà nhà thiết kế làm ra thứ *chính họ* muốn chơi, vì nó bán được tổng cộng năm bản cho nhà thiết kế, bạn thân của nhà thiết kế, và mẹ của nhà thiết kế. Bạn cũng có thể nhận ra một game mà nhà thiết kế bắt đầu từ nội dung thay vì lối chơi; đây là những game có cốt truyện sâu sắc, cuốn hút và những tầng lớp nội dung đáng kinh ngạc, nhưng chẳng ai ngó ngàng tới vì lối chơi quá chán và người ta bỏ game chỉ sau năm phút. Lớp học của bạn sẽ ra sao nếu bạn bắt đầu soạn giáo án bằng cách nghĩ về trải nghiệm của sinh viên, thay vì thiết kế một lớp học mà *bạn* thấy thú vị (sinh viên của bạn có thể không có cùng mối quan tâm nghiên cứu với bạn), hoặc thiết kế một lớp học xoay quanh nội dung (thứ có lẽ chẳng hề hấp dẫn cho đến khi *bạn* thổi hồn vào nó)?

[99] ## Những bài học rút ra

[100] Các quyết định chính là cốt lõi làm nên một game. Khi phân tích phê bình một game (của bạn hoặc của người khác), hãy chú ý đến việc người chơi đang đưa ra những quyết định gì, những quyết định đó có ý nghĩa đến mức nào, và *tại sao*. Bạn càng hiểu rõ điều gì làm cho một số quyết định trở nên cuốn hút hơn những quyết định khác, bạn càng có khả năng trở thành một nhà thiết kế game giỏi hơn.

[101] Game giỏi một cách phi thường trong việc dạy các kỹ năng mới cho người chơi. (Những kỹ năng đó có *hữu ích* hay không thì tuỳ thuộc vào từng game.) Việc học một kỹ năng mới – thông qua việc được giao một thử thách buộc bạn phải cố gắng hết sức và nâng cao trình độ kỹ năng của mình – là một trong những điều kiện tiên quyết để đưa người chơi vào trạng thái dòng chảy (flow). Trạng thái dòng chảy (flow) là một trạng thái mang lại khoái cảm mãnh liệt cho bộ não, và phần lớn cảm giác "vui vẻ" đến từ việc chơi game bắt nguồn từ việc ở trong dòng chảy (flow).

[102] Thế đấy! Bí ẩn đã được giải đáp! Giờ bạn đã biết tất tần tật những gì cần biết về việc sự "vui vẻ" đến từ đâu và làm sao để tạo ra nó. Được rồi, không hẳn đâu. Nhưng đây là một khởi đầu, và chúng ta sẽ đào sâu hơn một chút vào bản chất của sự "vui vẻ" vào thứ Năm tới.

[103] ## Phản hồi

[104] Nếu bạn có thời gian, trước khi bắt đầu Bài chơi về nhà bên dưới, vui lòng dành thời gian đưa ra **phản hồi mang tính xây dựng** cho ít nhất ba bài đăng khác thuộc chủ đề game nghệ thuật từ Level 6 (được đăng trên [diễn đàn](http://gamedesignconcepts.aceboard.com/)). Nếu chính bạn cũng đã đăng một game, hãy đưa ra phản hồi cho các bài đăng khác nằm trong cùng hạng mục với bài bạn đã đăng. Nếu lần trước bạn không thể đăng game, hãy chọn bất kỳ chủ đề nào trong bốn chủ đề khiến bạn hứng thú nhất (xem phần cuối của [Level 6](https://gamedesignconcepts.wordpress.com/2009/07/16/level-6-games-and-art/) để biết chi tiết).

[105] Hãy cố gắng hoàn thành phần phản hồi của bạn vào hoặc trước thứ Năm, ngày 23 tháng 7, 12 giờ trưa giờ GMT.

[106] ## Bài chơi về nhà

[107] Lần này, hãy cùng rèn luyện khả năng cung cấp các quyết định có ý nghĩa cho người chơi. Chúng ta sẽ làm một bản mod của một game. (Bài chơi về nhà này được phỏng theo Thử thách 6-1 trong giáo trình *Challenges*.)

[108] Dưới đây là luật chơi cơ bản của card game dành cho trẻ em mang tên *War*:

[109] - Số người chơi: 2

[110] - Vật liệu: một bộ bài tây tiêu chuẩn 52 lá (đã bỏ các lá Joker)

[111] - Thiết lập: Xào bộ bài và chia đều một nửa cho mỗi người chơi. Người chơi cầm các lá bài của mình thành một chồng úp duy nhất.

[112] - Diễn biến lượt chơi: Cùng lúc, hai người chơi lật ngửa lá bài trên cùng của chồng bài mình. Nếu hai lá bài có giá trị (số) không bằng nhau, lá có giá trị cao hơn sẽ thắng "trận đánh" đó và người chơi đó lấy cả hai lá bài đặt sang một bên vào chồng bài bỏ (Át là cao nhất, sau đó đến Già, Đầm, Bồi, rồi từ 10 giảm dần xuống 2). Khi một người chơi hết bài trên chồng bài rút, họ lấy chồng bài bỏ của mình và lật úp lại để tạo thành một chồng bài mới.

[113] - Chiến tranh (War): Nếu hai người chơi lật ra hai lá bài có giá trị bằng nhau, một cuộc "chiến tranh" sẽ nổ ra. Mỗi người chơi chia ra ba lá bài úp, sau đó lật ngửa một lá bài mới, và người nào có lá bài mới lật ngửa có giá trị cao hơn sẽ thắng toàn bộ số bài úp và bài ngửa đó. Quá trình này được lặp lại nếu hai lá bài mới lật ngửa lại có cùng giá trị, tiếp tục với các cuộc "chiến tranh" bổ sung cho đến khi cuối cùng có một người thắng.

[114] - Kết thúc: Trò chơi kết thúc khi một người chơi hết sạch bài, *hoặc* khi một người chơi phải đánh bài cho một cuộc "chiến tranh" nhưng họ không còn đủ bài trong cả chồng bài rút lẫn chồng bài bỏ. Người chơi đó thua cuộc, và đối thủ của họ chiến thắng.

[115] Trò chơi này hoàn toàn không có bất kỳ quyết định nào. Trò chơi tự vận hành một cách máy móc, và người chơi chỉ đóng vai trò như những công cụ để diễn nốt ván bài đến kết cục đã được định sẵn của nó.

[116] Hãy thay đổi luật chơi sao cho kết cục của game được định đoạt chủ yếu bởi **kỹ năng**, và game giờ đây có những **quyết định thú vị, có ý nghĩa**.

[117] Hãy đăng bài vào mục diễn đàn gần nhất với trình độ kỹ năng và kinh nghiệm của bạn với tư cách là một nhà thiết kế:

[118] Người mới bắt đầu, có ít hoặc chưa có kinh nghiệm nào trước khi tham gia khoá học này.

![Vòng tròn xanh lá: mức dễ](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/greencircle.gif)

[119] Trung cấp, đã từng học qua một số khoá hoặc tiếp xúc với thiết kế game nhưng có ít hoặc chưa có kinh nghiệm làm việc chuyên nghiệp.

![Ô vuông xanh dương: mức vừa](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/bluesquare.gif)

[120] Nâng cao, có ít nhất một chút kinh nghiệm chuyên nghiệp với tư cách là nhà thiết kế game đã có sản phẩm phát hành.

![Kim cương đen: mức khó](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/blackdiamond.gif)

[121] Hãy đăng bài của bạn vào hoặc trước thứ Năm, ngày 23 tháng 7, 12 giờ trưa giờ GMT. Sau đó, hãy **đưa ra phản hồi mang tính xây dựng** cho ít nhất hai bài đăng khác trong cùng mục diễn đàn, *và* ít nhất ba bài đăng ở một mục diễn đàn "thấp hơn" mục của bạn nếu bạn đã đăng bài ở mục Ô vuông xanh dương hoặc Kim cương đen.

[122] ## Thử thách nhỏ

[123] Hãy thêm một luật chơi mang lại những quyết định thú vị cho *Trivial Pursuit* mà có thể diễn đạt gọn trong 135 ký tự trở xuống. Đăng nó lên Twitter kèm thẻ #GDCU. Mỗi người chỉ một thay đổi luật chơi thôi nhé! Hãy tweet trước 12 giờ trưa giờ GMT ngày 23 tháng 7.

[124] ## Lời kết

[125] Nếu bạn vẫn còn tò mò, thì "Csikszentmihalyi" được phát âm là "Chick-sent-me-high". Nghiêm túc đấy, tôi không bịa ra đâu. Nó không chính xác tuyệt đối, nhưng đó là cách phiên âm gần đúng nhất có thể bằng tiếng Anh rồi.
