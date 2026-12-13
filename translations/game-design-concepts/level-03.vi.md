# Level 3: Các yếu tố hình thức của game

Nguyên tác: *Game Design Concepts*, Level 3: Formal Elements of Games, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/06/level-3-formal-elements-of-games/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.

[1] Hôm nay là buổi cuối cùng chúng ta tiếp tục xây dựng vốn từ vựng phê bình để bàn luận về game; thứ Năm này chúng ta sẽ đi thẳng vào quy trình thiết kế game. Hôm nay tôi muốn đặt nốt những mảnh ghép cuối cùng: chúng ta cần một cách để mổ xẻ và phân tích một game bằng cách thảo luận về các bộ phận cấu thành của nó và cách chúng ăn khớp với nhau. Điều này có thể hữu ích khi bàn luận về game của người khác (chẳng hạn, sẽ thật tuyệt nếu nhiều bài đánh giá game chuyên nghiệp hơn có thể làm được điều này một cách bài bản), nhưng nó cũng hữu ích khi thiết kế game của chính chúng ta. Xét cho cùng, làm sao bạn có thể thiết kế một game nếu bạn không biết tất cả các bộ phận khác nhau khớp với nhau như thế nào?

[2] ## Thông báo khoá học

[3] Như thường lệ, có một vài điều tôi muốn thông báo và làm rõ:

[4] - Tôi vui mừng thông báo rằng [wiki của khoá học](http://gamedesignconcepts.pbworks.com/) hiện đã mở công khai (quyền chỉ đọc). Wiki này gần như được vận hành hoàn toàn bởi các học viên đã đăng ký khoá học. Bên cạnh những nội dung khác, các bài đăng blog ở đây đã được dịch sang năm ngôn ngữ khác nhau. Tôi thực sự ấn tượng và trân trọng mức độ tham gia sôi nổi đang diễn ra ở đó, và khuyến khích những độc giả ghé ngang qua hãy vào xem thử.

[5] - Tôi nhận thấy có một chút nhầm lẫn về việc này nên muốn làm rõ: đối với các bài đọc trong cuốn *Challenges*, bạn không nhất thiết phải làm hết tất cả các thử thách ở cuối chương. Bạn hoàn toàn có thể làm nếu muốn, nhưng hầu hết các chương đều có năm thử thách dài và mười thử thách ngắn, và tôi cho rằng đó là một khối lượng công việc quá sức đối với một lớp học có nhịp độ như thế này. Xin nhắc lại, **bạn không phải làm tất cả các thử thách** (trừ những chỗ được ghi chú rõ ràng trên blog này).

[6] ## Một ghi chú về bài đọc hôm nay

[7] Một trong những bài đọc cho hôm nay là *Formal Abstract Design Tools* của Doug Church. Tôi muốn đề cập đến một vài điều về bài này. Đầu tiên, ông nhắc đến ba khía cạnh của game rất đáng để chúng ta bỏ vào hộp công cụ thiết kế của mình:

[8] - **Chủ đích của người chơi (Player intention)** được định nghĩa là khả năng của người chơi trong việc tự vạch ra và thực hiện các kế hoạch cũng như mục tiêu của riêng họ. Chúng ta sẽ quay lại vấn đề này sau trong khoá học, nhưng hiện tại hãy cứ nhận thức rằng trong nhiều game, việc cho phép người chơi hình thành một kế hoạch hành động có thể rất quan trọng.

[9] - **Hệ quả có thể nhận biết (Perceivable consequence)** được định nghĩa trong bài đọc là phản ứng rõ ràng của game trước hành động của người chơi. Sự rõ ràng ở đây rất quan trọng: nếu game phản ứng nhưng bạn không biết trạng thái game đã thay đổi ra sao, bạn sẽ gặp khó khăn trong việc liên kết hành động của mình với hệ quả của những hành động đó. Tôi xin lưu ý thêm rằng "hệ quả có thể nhận biết" thường được biết đến với một cái tên phổ biến hơn: **phản hồi (feedback)**.

[10] - **Cốt truyện (Story)** là mạch tự sự của game. Lưu ý rằng một game có thể chứa hai loại cốt truyện khác nhau: cốt truyện "được cài cắm" (do nhà thiết kế game tạo ra) và cốt truyện "tự nảy sinh" (do người chơi tạo ra). Cốt truyện tự nảy sinh xảy ra, ví dụ, khi bạn kể cho bạn bè nghe về một ván game bạn vừa chơi và những gì đã diễn ra với bạn trong lúc chơi: "Tôi đã chiếm được toàn bộ châu Phi, nhưng tôi cứ không tài nào ngăn được người chơi phe Xanh tiến vào Zaire." Cốt truyện được cài cắm là thứ chúng ta thường nghĩ đến như "lời kể chuyện" của game: "Bạn vào vai một hiệp sĩ dũng cảm dấn thân vào lâu đài của một gã phù thuỷ độc ác." Luận điểm của Doug là cốt truyện *được cài cắm* cạnh tranh trực tiếp với chủ đích và hệ quả — nghĩa là, game càng đi theo "đường ray" định sẵn bao nhiêu, người chơi càng ít có khả năng tác động đến kết cục bấy nhiêu. Khi Costikyan nói trong bài "I Have No Words" rằng game không phải là những câu chuyện, Doug đã đưa ra một cách diễn đạt mà tôi nghĩ là hay hơn để nói lên điều Costikyan muốn truyền tải.

[11] Đây là một ví dụ cho thấy tại sao chủ đích của người chơi và hệ quả có thể nhận biết lại quan trọng. Hãy xem xét tình huống này: bạn đang chơi một game bắn súng góc nhìn thứ nhất. Bạn bước tới một bức tường có gắn một cái công tắc. Bạn gạt công tắc. Chẳng có gì xảy ra cả. À, thực ra là *có* chuyện gì đó đã xảy ra, nhưng game không cho bạn bất kỳ dấu hiệu nào về việc *chuyện gì* đã xảy ra. Có thể một cánh cửa ở đâu đó trong màn chơi đã mở ra. Có thể bạn vừa thả một bầy quái vật vào khu vực này, và bạn sẽ đụng độ chúng ngay khi bước ra khỏi căn phòng hiện tại. Có thể có một chuỗi các công tắc, và tất cả chúng phải nằm ở *đúng chính xác tổ hợp* bật và tắt (hoặc phải được kích hoạt theo đúng thứ tự) để mở ra lối đi tới cửa thoát của màn chơi. Nhưng bạn không có cách nào để biết được, và thế là bạn cảm thấy bực bội vì giờ đây mình phải lục soát kỹ lưỡng mọi ngóc ngách đã đi qua... chỉ để xem cái công tắc đó có làm được tích sự gì không.

[12] Làm thế nào để bạn khắc phục điều này? Hãy thêm phản hồi tốt hơn. Một cách là cung cấp bản đồ cho người chơi, và hiển thị cho họ một vị trí trên bản đồ khi công tắc được gạt. Hoặc, chiếu một đoạn phim cắt cảnh ngắn cho thấy một cánh cửa đang mở ra ở đâu đó. Tôi chắc rằng bạn cũng có thể nghĩ ra những phương pháp khác nữa.

[13] Ở một khía cạnh khác, Doug cũng đính kèm một ghi chú thú vị ở cuối bài viết về việc ông coi trọng việc thử nghiệm beta như thế nào, và một nửa số độc giả của ông thấy hai trang đầu hơi chậm, nên hãy bắt đầu từ trang 3 nếu bạn thuộc nửa đó. Đây chính là một ví dụ về sự **lặp** trong quá trình thiết kế bài tiểu luận này, đúng theo kiểu mà chúng ta đã nói tới.

[14] Giờ thì, tôi chắc chắn ghi chú này có phần nói đùa, nhưng hãy cứ tạm coi nó là thật. Có một vấn đề nhỏ với cách sửa này: bạn không hề nhìn thấy dòng ghi chú đó cho đến khi bạn đã đọc hết từ đầu đến cuối bài viết, và lúc đó thì đã quá muộn để làm gì rồi. Nếu Doug thực hiện lặp trên thiết kế của mình lần thứ hai, bạn sẽ gợi ý ông ấy làm gì? (Tôi từng nghe rất nhiều gợi ý hay từ các sinh viên của mình trước đây.)

[15] ## Các phẩm chất của game

[16] Trong phần bình luận của blog này, có người đã chỉ ra rất đúng rằng vào ngày đầu tiên của khoá học, tôi đã tự mâu thuẫn với chính mình: tôi khăng khăng rằng vốn từ vựng phê bình rất quan trọng, rồi sau đó tôi lại nói rằng việc định nghĩa hoàn chỉnh từ "game" là điều bất khả thi. Hãy cùng hoá giải nghịch lý bề ngoài này.

[17] Hãy nhìn lướt qua các định nghĩa được liệt kê vào [ngày đầu tiên](https://gamedesignconcepts.wordpress.com/2009/06/29/level-1-overview-what-is-a-game/). Tách riêng tất cả các phẩm chất được liệt kê từ mỗi định nghĩa có thể áp dụng cho game. Chúng ta thấy một số chủ đề lặp đi lặp lại: game có luật chơi, xung đột, mục tiêu, việc ra quyết định và một kết cục bất định. Game là những hoạt động, chúng mang tính nhân tạo / an toàn / nằm ngoài đời sống thường nhật, chúng mang tính tự nguyện, chúng chứa đựng các yếu tố giả tưởng / đại diện / mô phỏng, chúng không tối ưu về mặt hiệu suất, chúng là nghệ thuật, và chúng là những hệ thống khép kín. Hãy nghĩ một chút xem còn những điều gì khác phổ biến ở tất cả (hoặc hầu hết) các game. Điều này cung cấp một điểm khởi đầu để chúng ta nhận diện các yếu tố riêng lẻ của game.

[18] Tôi gọi đây là "các yếu tố hình thức", một lần nữa, không phải vì chúng có liên quan gì đến việc mặc vest thắt cà vạt, mà bởi vì chúng mang tính "hình thức" theo nghĩa toán học và khoa học: thứ có thể được định nghĩa một cách tường minh. Cuốn *Challenges* gọi chúng là "các nguyên tử" — theo nghĩa đây là những phần nhỏ nhất của một game có thể được cô lập và nghiên cứu riêng lẻ.

[19] ## Các yếu tố nguyên tử của game là gì?

[20] Điều này tuỳ thuộc vào người bạn hỏi. Tôi đã thấy một vài hệ thống phân loại khác nhau. Giống như định nghĩa về "game", không có hệ thống nào là hoàn hảo, nhưng bằng cách xem xét tất cả chúng, chúng ta có thể thấy một số chủ đề nổi bật giúp soi rọi những thứ mà chúng ta cần tạo ra với tư cách là nhà thiết kế game nếu muốn làm ra game.

[21] Dưới đây là một số bộ phận của game, và một vài điều mà các nhà thiết kế game có thể cân nhắc khi xem xét những nguyên tử này.

[22] ## Người chơi

[23] Game hỗ trợ bao nhiêu người chơi? Nó bắt buộc phải là một con số chính xác (chỉ 4 người chơi), hay là một con số thay đổi được (từ 2 đến 5 người chơi)? Người chơi có thể tham gia hoặc rời đi giữa chừng không? Điều này ảnh hưởng thế nào đến quá trình chơi?

[24] Mối quan hệ giữa những người chơi là gì: chia theo đội, hay cá nhân? Các đội có thể không đều người không? Dưới đây là một số cấu trúc người chơi ví dụ; đây hoàn toàn chưa phải là danh sách đầy đủ:

[25] - Chơi đơn (1 người chơi đấu với hệ thống game). Ví dụ bao gồm game bài *Klondike* (đôi khi chỉ được gọi là "Solitaire") và video game *Minesweeper*.

[26] - Đối kháng trực diện (1 người chơi đấu với 1 người chơi). *Chess* và *Go* là những ví dụ kinh điển.

[27] - "PvE" (nhiều người chơi đấu với hệ thống game). Cấu trúc này phổ biến trong các game MMO như *World of Warcraft*. Một số board game thuần tuý hợp tác cũng tồn tại, chẳng hạn như *Lord of the Rings* của Knizia, *Arkham Horror* và *Pandemic*.

[28] - Một chọi nhiều (1 người chơi đấu với nhiều người chơi). Board game *Scotland Yard* là một ví dụ tuyệt vời cho cấu trúc này; nó đặt một người chơi đơn lẻ vào vai Mr. X đối đầu với một đội các thám tử.

[29] - Hỗn chiến tự do (1 người chơi đấu với 1 người chơi đấu với 1 người chơi đấu với...). Có lẽ đây là cấu trúc người chơi phổ biến nhất cho các game nhiều người chơi, có thể bắt gặp ở khắp mọi nơi, từ board game như *Monopoly* cho đến chế độ chơi "multiplayer deathmatch" trong hầu hết các video game bắn súng góc nhìn thứ nhất.

[30] - Các cá nhân riêng lẻ đấu với hệ thống (1 người chơi đấu với một loạt người chơi khác). Game sòng bạc *Blackjack* là một ví dụ, nơi "Nhà cái" chơi như một người chơi đơn lẻ đấu với vài người chơi khác, nhưng những người chơi khác đó không ảnh hưởng nhiều đến nhau và cũng không thực sự giúp đỡ, cản trở hay đối đầu lẫn nhau.

[31] - Thi đấu theo đội (nhiều người chơi đấu với nhiều người chơi [đấu với nhiều người chơi...]). Đây cũng là một cấu trúc phổ biến, xuất hiện trong hầu hết các môn thể thao đồng đội, các game bài như *Bridge* và *Spades*, các game trực tuyến theo đội như chế độ "Cướp cờ" (Capture the Flag) trong các game bắn súng góc nhìn thứ nhất, và vô số game khác.

[32] - Thú săn mồi - Con mồi. Người chơi tạo thành một vòng tròn (thực tế hoặc ảo). Mục tiêu của mỗi người là tấn công người chơi bên trái mình, và tự vệ trước người chơi bên phải mình. Game sinh viên *Assassination* và game thẻ bài giao đấu *Vampire: the Eternal Struggle* đều sử dụng cấu trúc này.

[33] - Ngôi sao năm cánh. Lần đầu tiên tôi thấy cấu trúc này là trong một biến thể năm người chơi của *Magic: the Gathering*. Mục tiêu là loại bỏ cả hai người chơi *không* ngồi ngay sát hai bên cạnh bạn.

[34] ## Mục tiêu

[35] Mục đích của game là gì? Người chơi đang cố gắng làm gì? Đây thường là một trong những câu hỏi đầu tiên bạn có thể tự đặt ra khi thiết kế một game, nếu bạn đang bế tắc và không biết bắt đầu từ đâu. Một khi bạn đã biết mục tiêu, nhiều yếu tố hình thức khác dường như sẽ tự định hình cho bạn. Một số mục tiêu phổ biến (một lần nữa, đây không phải là danh sách đầy đủ):

[36] - Bắt giữ/tiêu diệt. Loại bỏ toàn bộ quân của đối phương khỏi game. *Chess* và *Stratego* là những ví dụ nổi tiếng nơi bạn phải tiêu diệt lực lượng đối địch để giành chiến thắng.

[37] - Kiểm soát lãnh thổ. Trọng tâm không nhất thiết là tiêu diệt đối phương, mà là kiểm soát những khu vực nhất định trên bàn cờ. *RISK* và *Diplomacy* là các ví dụ.

[38] - Thu thập. Game bài *Rummy* và các biến thể của nó xoay quanh việc thu thập các bộ bài để thắng. *Bohnanza* xoay quanh việc thu thập các bộ đậu. Nhiều video game đi cảnh (như loạt game *Spyro*) có những màn chơi mà bạn phải thu thập một số lượng vật phẩm nhất định nằm rải rác khắp màn.

[39] - Giải đố. Board game *Clue* (hoặc *Cluedo*, tuỳ thuộc vào nơi bạn sống) là một ví dụ về game có mục tiêu là giải một câu đố. Những ví dụ ít được biết đến hơn (nhưng thú vị hơn) là *Castle of Magic* và *Sleuth*.

[40] - Rượt đuổi/đua/trốn thoát. Nói chung là bất cứ thứ gì mà bạn đang chạy về phía hoặc chạy trốn khỏi một thứ gì đó; trò chơi sân trường *Tag* và video game *Super Mario Bros.* là những ví dụ.

[41] - Sắp xếp không gian. Một số game lấy việc định vị các yếu tố làm mục tiêu, bao gồm các game phi kỹ thuật số như *Tic-Tac-Toe* và *Pente* cùng video game *Tetris*.

[42] - Xây dựng. Trái ngược với "tiêu diệt" — mục tiêu của bạn là phát triển nhân vật của mình hoặc xây dựng tài nguyên đến một mức độ nhất định. *The Sims* mang đậm yếu tố này; board game *Settlers of Catan* cũng là một ví dụ.

[43] - Phủ định một mục tiêu khác. Một số game kết thúc khi một người chơi thực hiện một hành động bị cấm bởi luật chơi, và người chơi đó thua cuộc. Ví dụ là các game khéo léo vận động thể chất như *Twister* và *Jenga*.

[44] ## Luật chơi (cơ chế)

[45] Như đã đề cập tuần trước, có ba nhóm luật chơi: thiết lập (những việc bạn làm một lần vào đầu game), diễn tiến cuộc chơi (những gì xảy ra trong suốt quá trình chơi), và phân định kết quả (những điều kiện nào khiến game kết thúc, và kết cục được xác định như thế nào dựa trên trạng thái game).

[46] Một số luật chơi mang tính tự động: chúng được kích hoạt tại một thời điểm nhất định trong game mà không cần lựa chọn hay tương tác của người chơi ("Rút một lá bài khi bắt đầu lượt của bạn" hoặc "Đồng hồ đếm ngược điểm thưởng giảm 100 điểm mỗi giây"). Các luật chơi khác định nghĩa những lựa chọn hoặc hành động mà người chơi có thể thực hiện trong game, và tác động của những hành động đó lên trạng thái game.

[47] Hãy đào sâu hơn một chút. Cuốn *Rules of Play* của Salen & Zimmerman phân loại ba kiểu luật chơi, mà họ gọi là luật vận hành (operational), luật cấu thành (constituative) và luật ngầm hiểu (implied) (đây không phải là các thuật ngữ tiêu chuẩn trong ngành, nên trong trường hợp này các khái niệm quan trọng hơn bản thân thuật ngữ). Để minh hoạ, hãy xem xét luật chơi của *Tic-Tac-Toe*:

[48] - Người chơi: 2

[49] - Thiết lập: Vẽ một lưới 3×3. Chọn một người chơi đi trước với ký hiệu X. Đối thủ của họ được chỉ định là O.

[50] - Diễn tiến cuộc chơi: Đến lượt của bạn, hãy đánh dấu ký hiệu của mình vào một ô trống. Lượt chơi sau đó chuyển sang đối thủ của bạn.

[51] - Phân định kết quả: Nếu bạn tạo được một hàng 3 ký hiệu của mình (theo chiều ngang, dọc hoặc chéo), bạn thắng. Nếu bàn cờ đã kín ô mà không có người thắng, ván đấu hoà.

[52] Đây là những gì cuốn *Rules of Play* gọi là luật "vận hành". Hãy nghĩ một chút: đây có phải là những luật duy nhất của game này không?

[53] Thoạt nhìn thì có vẻ đúng là vậy. Nhưng điều gì sẽ xảy ra nếu tôi đang thua và nhất quyết từ chối đi tiếp lượt của mình? Luật chơi không hề quy định rõ ràng giới hạn thời gian, vì vậy tôi có thể "câu giờ" vô thời hạn để tránh bị thua mà vẫn đang hoạt động đúng trong khuôn khổ "luật chơi" như cách chúng thường được phát biểu. Tuy nhiên, trong thực tế chơi, một giới hạn thời gian hợp lý luôn được ngầm hiểu. Đây không phải là một phần của luật hình thức (luật vận hành) của game, nhưng nó vẫn là một phần của thứ mà *Rules of Play* gọi là luật "ngầm hiểu". Điểm mấu chốt ở đây là luôn tồn tại một dạng khế ước xã hội bất thành văn mà người chơi ngầm thoả thuận với nhau khi tham gia một game, và những điều này được tự hiểu ngay cả khi không được nói ra.

[54] Ngay cả bên trong luật hình thức cũng có hai tầng lớp. Bàn cờ 3×3 và các ký hiệu "X" và "O" là đặc trưng cho "hương vị" của game này, nhưng bạn hoàn toàn có thể lột bỏ chúng đi. Bằng cách tái cấu trúc các ô vuông thành các con số từ 1 đến 9 và biến việc sắp xếp không gian thành một tính chất toán học, bạn có thể tạo ra game *Three-to-Fifteen*. Trong khi *Tic-Tac-Toe* và *Three-to-Fifteen* có cách triển khai và diện mạo khác nhau, các quy tắc trừu tượng cốt lõi bên dưới lại giống hệt nhau. Chúng ta thường không suy nghĩ theo những khái niệm trừu tượng này khi nghĩ về "luật chơi", nhưng chúng vẫn luôn tồn tại ở đó, ngay bên dưới bề mặt. *Rules of Play* gọi đây là luật "cấu thành".

[55] Việc phân biệt giữa ba loại luật chơi này có hữu ích không? Tôi nghĩ việc nhận thức được chúng là rất quan trọng vì hai lý do:

[56] - Sự phân biệt giữa luật "vận hành" và luật "cấu thành" giúp chúng ta hiểu tại sao một game lại vui khi đặt trong mối tương quan với các game khác. Game arcade kinh điển *Gauntlet* có lối chơi cực kỳ giống với game bắn súng góc nhìn thứ nhất *DOOM*; khác biệt lớn nhất chỉ nằm ở vị trí đặt góc quay camera. Đối với những bạn chơi board game hiện đại, một nhận định tương tự là *Puerto Rico* cực kỳ giống với *Race for the Galaxy*. Sự tương đồng này có thể không hiện rõ ngay lập tức vì hai game trông quá khác nhau trên bề mặt, trừ khi bạn tư duy dưới góc độ trạng thái game và luật chơi.

[57] - Nhiều game bắn súng góc nhìn thứ nhất có quy tắc là khi một người chơi bị hạ gục, họ sẽ xuất hiện trở lại ("respawn") tại một vị trí cố định đã biết trước. Một người chơi khác có thể đứng gần vị trí đó và hạ gục bất kỳ ai vừa hồi sinh trước khi họ kịp có cơ hội phản ứng. Hành động này được gọi là "spawn-camping" và có thể gây cực kỳ ức chế cho người phải hứng chịu nó. Liệu spawn-camping có phải là một phần của game không (vì nó được luật chơi cho phép)? Đó là chiến thuật giỏi, hay là gian lận? Điều này tuỳ thuộc vào người bạn hỏi, vì nó nằm trong phần luật "ngầm hiểu" của game. Khi hai người chơi vận hành dưới những luật ngầm hiểu khác nhau, sớm muộn gì bạn cũng sẽ thấy một người buộc tội người kia gian lận (hoặc chỉ đơn giản là "chơi bẩn") trong khi người kia sẽ tự vệ và nói rằng họ đang chơi đúng luật, và chẳng có lý do gì họ phải tự làm khó mình khi đang chơi để giành chiến thắng. Bài học ở đây là nhà thiết kế game cần phải định nghĩa càng nhiều quy tắc dạng này càng tốt, để tránh những tranh cãi về luật trong lúc chơi.

[58] ## Tài nguyên và quản lý tài nguyên

[59] "Tài nguyên" là một phạm trù rộng, và tôi dùng nó để chỉ mọi thứ nằm dưới quyền kiểm soát của một người chơi đơn lẻ. Rõ ràng điều này bao gồm các tài nguyên tường minh (Gỗ và Lúa mì trong *Settlers of Catan*, máu, năng lượng và tiền tệ trong *World of Warcraft*), nhưng nó cũng có thể bao gồm những thứ khác dưới quyền kiểm soát của người chơi:

[60] - Lãnh thổ trong *RISK*

[61] - Số lượng câu hỏi còn lại trong *Twenty Questions*

[62] - Các vật phẩm có thể nhặt được trong video game (vũ khí, vật phẩm tăng sức mạnh)

[63] - Thời gian (có thể là thời gian trong game, thời gian thực, hoặc cả hai)

[64] - Thông tin đã biết (như những nghi phạm mà bạn đã loại trừ được trong *Clue*)

[65] Người chơi kiểm soát những loại tài nguyên nào? Những tài nguyên này được thao tác và vận dụng ra sao trong quá trình chơi? Đây là điều mà nhà thiết kế game phải định nghĩa một cách rõ ràng.

[66] ## Trạng thái game

[67] Một số thứ "giống như tài nguyên" không thuộc sở hữu của riêng một người chơi nào, nhưng vẫn là một phần của game: các bất động sản chưa có chủ trong *Monopoly*, các lá bài chung trên bàn trong *Texas Hold ‘Em*. Tất cả mọi thứ trong game gộp lại, bao gồm tài nguyên hiện tại của người chơi và mọi thứ khác tạo nên một bức ảnh chụp nhanh của game tại một thời điểm duy nhất được gọi là *trạng thái game*.

[68] Trong board game, việc định nghĩa tường minh trạng thái game không phải lúc nào cũng cần thiết, nhưng đôi khi rất hữu ích để suy ngẫm. Xét cho cùng, luật chơi là gì nếu không phải là phương tiện giúp chuyển hoá game từ trạng thái game này sang trạng thái game khác?

[69] Trong video game, bắt buộc phải có người định nghĩa trạng thái game, bởi vì nó bao gồm toàn bộ dữ liệu mà máy tính phải theo dõi. Thông thường nhiệm vụ này rơi vào tay lập trình viên, nhưng nếu nhà thiết kế game có thể định nghĩa rõ ràng toàn bộ trạng thái game, điều đó có thể hỗ trợ rất lớn cho đội ngũ lập trình trong việc thấu hiểu trò chơi.

[70] ## Thông tin

[71] Bao nhiêu phần của trạng thái game được hiển thị cho mỗi người chơi? Việc thay đổi lượng thông tin cung cấp cho người chơi tạo ra tác động mạnh mẽ lên game, ngay cả khi tất cả các yếu tố hình thức khác đều giữ nguyên. Một số ví dụ về cấu trúc thông tin trong game:

[72] - Một số ít game cung cấp thông tin toàn phần, nơi tất cả người chơi đều nhìn thấy toàn bộ trạng thái game vào mọi lúc. *Chess* và *Go* là những ví dụ board game kinh điển.

[73] - Game có thể bao gồm một số thông tin mang tính riêng tư đối với từng cá nhân. Hãy nghĩ đến *Poker* và các game bài khác nơi mỗi người chơi cầm một xấp bài trên tay mà chỉ riêng họ mới nhìn thấy.

[74] - Một người chơi có thể nắm giữ thông tin đặc quyền của riêng mình, trong khi những người chơi khác thì không. Điều này phổ biến trong các cấu trúc người chơi một chọi nhiều, như *Scotland Yard*.

[75] - Bản thân game có thể chứa thông tin bị giấu kín đối với tất cả người chơi. Các game như *Clue* và *Sleuth* thực chất đặt điều kiện chiến thắng là việc người chơi khám phá ra thông tin bị giấu kín này.

[76] - Những cấu trúc này có thể được kết hợp với nhau. Nhiều game máy tính "chiến thuật thời gian thực" sử dụng thứ gọi là "sương mù chiến tranh" (fog of war), nơi những khu vực nhất định trên bản đồ bị che khuất đối với bất kỳ người chơi nào không có đơn vị quân nằm trong tầm nhìn. Do đó, một số thông tin bị ẩn khỏi tất cả người chơi. Ngoài ra, người chơi không thể nhìn thấy màn hình của nhau, nên mỗi người chơi đều không biết đối thủ của mình đang có và không có những thông tin gì.

[77] ## Trình tự

[78] Người chơi thực hiện hành động theo thứ tự nào? Cuộc chơi trôi chảy từ hành động này sang hành động khác ra sao? Game có thể vận hành rất khác nhau tuỳ thuộc vào cấu trúc lượt chơi được sử dụng:

[79] - Một số game thuần tuý theo lượt: tại bất kỳ thời điểm nào cũng chỉ là "lượt" của một người chơi duy nhất để họ thực hiện hành động. Khi họ xong việc, lượt chuyển sang người khác. Hầu hết các board game kinh điển và game chiến thuật theo lượt đều vận hành theo cách này.

[80] - Các game khác cũng theo lượt, nhưng diễn ra đồng thời (mọi người thực hiện lượt của mình cùng một lúc, thường bằng cách viết ra hành động của họ hoặc úp một lá bài hành động xuống rồi cùng lật ngửa một lượt). Board game *Diplomacy* vận hành như thế này. Ngoài ra còn có một biến thể *Chess* rất thú vị nơi hai người chơi cùng viết ra nước đi của mình một lúc rồi mới phân giải (hai quân cờ cùng tiến vào một ô trong cùng một lượt thì cả hai đều bị bắt) giúp gia tăng sự kịch tính cho ván đấu.

[81] - Một số game khác lại diễn ra theo thời gian thực, nơi các hành động được thực hiện nhanh nhất có thể tuỳ theo tốc độ của người chơi. Hầu hết các video game thiên về hành động đều rơi vào nhóm này, nhưng ngay cả một số game phi kỹ thuật số (chẳng hạn như game bài *Spit* hoặc *Speed*) cũng vận hành theo cách này.

[82] - Còn có nhiều biến thể bổ sung khác. Đối với game theo lượt, người chơi đi theo thứ tự nào? Đi theo chiều kim đồng hồ là cách phổ biến. Đi theo chiều kim đồng hồ rồi bỏ qua người chơi đầu tiên ở vòng kế tiếp (để giảm lợi thế đi trước) là một điều chỉnh thường thấy trong nhiều board game hiện đại. Tôi cũng từng thấy những game mà thứ tự lượt được chọn ngẫu nhiên cho mỗi vòng, hoặc nơi người chơi phải trả bằng các tài nguyên khác trong game để đổi lấy đặc quyền đi trước (hoặc đi sau cùng), hoặc nơi thứ tự lượt được quyết định dựa trên thứ hạng hiện tại của người chơi (người đang dẫn đầu sẽ đi trước hoặc đi sau cùng).

[83] - Các game theo lượt có thể được tinh chỉnh thêm bằng cách bổ sung giới hạn thời gian rõ ràng, hoặc một hình thức áp lực thời gian nào đó.

[84] ## Tương tác người chơi

[85] Đây là một khía cạnh thường bị bỏ qua nhưng lại cực kỳ quan trọng của game cần phải cân nhắc. Người chơi tương tác với nhau như thế nào? Họ có thể gây ảnh hưởng lẫn nhau ra sao? Dưới đây là một vài ví dụ về tương tác người chơi:

[86] - Xung đột trực tiếp ("Tôi tấn công bạn")

[87] - Đàm phán ("Nếu bạn hỗ trợ tôi tiến vào Biển Đen, lượt tới tôi sẽ giúp bạn tiến vào Cairo")

[88] - Giao dịch ("Tôi sẽ đưa bạn một Gỗ để đổi lấy Lúa mì của bạn")

[89] - Chia sẻ thông tin ("Lượt trước tôi đã soi ô đó rồi và tôi báo cho bạn biết, nếu bạn bước vào đó thì bẫy sẽ kích hoạt đấy")

[90] ## Chủ đề (hoặc tự sự, cốt truyện nền, hoặc bối cảnh)

[91] Những thuật ngữ này thực sự mang các sắc thái ý nghĩa riêng biệt đối với những người viết truyện chuyên nghiệp, nhưng trong phạm vi mục đích của chúng ta, chúng được dùng thay thế cho nhau để chỉ những phần của game hoàn toàn không tác động trực tiếp đến lối chơi.

[92] Nếu nó không ảnh hưởng gì đến lối chơi, tại sao phải bận tâm đến nó làm gì? Có hai lý do chính. Thứ nhất, bối cảnh tạo ra sự kết nối cảm xúc với game. Tôi thấy rất khó để thực sự quan tâm đến những quân tốt trên bàn cờ vua của mình theo cách mà tôi quan tâm đến nhân vật *Dungeons & Dragons* của tôi. Và mặc dù điều này không nhất thiết làm cho game này "hay hơn" game kia, nó giúp người chơi dễ dàng đầu tư cảm xúc vào game hơn.

[93] Lý do còn lại là một chủ đề được lựa chọn khéo léo có thể giúp game dễ học và dễ chơi hơn, bởi vì các luật chơi trở nên hợp lý và dễ hiểu. Luật di chuyển của các quân cờ trong *Chess* không có mối liên hệ nào với chủ đề và do đó người mới học chơi bắt buộc phải học thuộc lòng. Ngược lại, các vai trò trong board game *Puerto Rico* lại có mối liên hệ nhất định với chức năng trong game của chúng: thợ xây giúp bạn xây công trình, thị trưởng chiêu mộ thêm dân thuộc địa, thuyền trưởng chở hàng hoá xuất sang Cựu Thế Giới, v.v. Rất dễ để ghi nhớ hầu hết các hành động trong game có tác dụng gì, bởi vì chúng có sự gắn kết với chủ đề của game.

[94] ## Game dưới góc độ hệ thống

[95] Tôi muốn lưu ý với các bạn hai điều về các yếu tố hình thức này.

[96] Thứ nhất, nếu bạn thay đổi dù chỉ một yếu tố hình thức, nó có thể tạo ra một game *rất* khác biệt. Mỗi yếu tố hình thức của một game đều đóng góp một cách sâu sắc vào trải nghiệm của người chơi. Khi thiết kế một game, hãy suy nghĩ kỹ lưỡng về từng yếu tố này, và đảm bảo rằng mỗi yếu tố đều là một lựa chọn có chủ đích.

[97] Thứ hai, hãy lưu ý rằng các yếu tố này có mối liên hệ mật thiết với nhau, và việc thay đổi một yếu tố có thể làm ảnh hưởng đến những yếu tố khác. Luật chơi chi phối những thay đổi trong Trạng thái game. Thông tin đôi khi có thể trở thành một Tài nguyên. Trình tự có thể dẫn đến các kiểu Tương tác người chơi khác nhau. Việc thay đổi số lượng Người chơi có thể ảnh hưởng đến những loại Mục tiêu nào có thể được đặt ra. Và cứ thế.

[98] Chính vì bản chất liên kết chặt chẽ của các bộ phận này, bạn có thể định khung bất kỳ game nào như một **hệ thống**. (Một định nghĩa từ điển của từ "hệ thống" là: sự kết hợp của các sự vật hoặc bộ phận tạo thành một tổng thể phức tạp.)

[99] Trên thực tế, một game duy nhất có thể chứa đựng nhiều hệ thống. *World of Warcraft* có hệ thống chiến đấu, hệ thống nhiệm vụ, hệ thống bang hội, hệ thống trò chuyện, v.v...

[100] Một đặc tính khác của các hệ thống là rất khó để hiểu đầy đủ hoặc dự đoán chúng chỉ bằng cách định nghĩa trên giấy; bạn sẽ có được sự thấu hiểu sâu sắc hơn nhiều khi nhìn thấy hệ thống đó vận hành trong thực tế. Hãy xem xét hệ thống vật lý của chuyển động ném xiên. Tôi có thể đưa cho bạn một phương trình toán học để xác định quỹ đạo của một quả bóng được ném đi, và bạn thậm chí có thể dự đoán hành vi của nó... nhưng toàn bộ mọi thứ sẽ trở nên dễ hiểu hơn rất nhiều nếu bạn nhìn thấy ai đó thực sự ném một quả bóng.

[101] Game cũng giống như vậy. Bạn có thể đọc luật chơi và định nghĩa tất cả các yếu tố hình thức của một game, nhưng để thực sự hiểu một game, bạn cần phải chơi nó. Đây là lý do tại sao hầu hết mọi người không nhận ra ngay điểm tương đồng giữa *Tic-Tac-Toe* và *Three-to-Fifteen* cho đến khi họ thực sự chơi cả hai.

[102] ## Phân tích phê bình game

[103] Phân tích phê bình là gì, và tại sao chúng ta phải quan tâm đến nó?

[104] Phân tích phê bình không chỉ đơn thuần là một bài đánh giá (review) game. Chúng ta không quan tâm đến việc game được mấy trên năm sao, hay điểm số từ 0 đến 10, hay việc một game có "vui" hay không (dù từ *đó* có nghĩa là gì đi nữa), hay việc hỗ trợ người tiêu dùng ra quyết định xem có nên mua game hay không.

[105] Phân tích phê bình cũng không chỉ có nghĩa là liệt kê một danh sách những điểm sai sót của game. Từ "phê bình" (critical) trong ngữ cảnh này không có nghĩa là "vạch lá tìm sâu" mà là một cái nhìn thấu đáo và khách quan về game.

[106] Phân tích phê bình rất hữu ích khi thảo luận hoặc so sánh các game. Bạn có thể nói "Tôi thích game bài *Bang!* vì nó vui" nhưng câu nói đó chẳng giúp ích gì cho chúng ta với tư cách là nhà thiết kế game để học hỏi xem *tại sao* nó lại vui. Chúng ta phải nhìn vào các bộ phận của game và cách chúng tương tác với nhau để hiểu mỗi phần liên quan như thế nào đến trải nghiệm chơi.

[107] Phân tích phê bình cũng hữu ích khi xem xét chính những dự án dang dở của chúng ta. Đối với một game mà bạn đang phát triển, làm sao bạn biết nên thêm vào hay lược bỏ thứ gì để làm cho nó hay hơn?

[108] Có nhiều cách để phân tích phê bình một game, nhưng tôi xin đề xuất một quy trình gồm ba bước:

[109] - Mô tả các yếu tố hình thức của game. Đừng vội diễn giải ở bước này, chỉ cần nêu rõ những gì đang hiện hữu.

[110] - Mô tả kết quả của các yếu tố hình thức khi được đưa vào vận hành. Các yếu tố khác nhau tương tác với nhau như thế nào? Nhịp điệu chơi của game ra sao? Nó có hiệu quả không?

[111] - Cố gắng hiểu tại sao nhà thiết kế game lại chọn những yếu tố đó mà không phải những yếu tố khác. Tại sao lại là cấu trúc người chơi cụ thể này, và tại sao lại là bộ tài nguyên kia? Điều gì sẽ xảy ra nếu nhà thiết kế game lựa chọn khác đi?

[112] Một số câu hỏi bạn nên tự đặt ra trong quá trình phân tích phê bình ở các giai đoạn khác nhau:

[113] - Người chơi phải đối mặt với những thử thách nào? Người chơi có thể thực hiện những hành động gì để vượt qua các thử thách đó?

[114] - Người chơi tác động lẫn nhau như thế nào?

[115] - Game có được người chơi cảm nhận là công bằng không? (Lưu ý rằng trên thực tế nó có thể công bằng hoặc *không* công bằng. Cảm nhận và thực tế thường khác nhau.)

[116] - Game có giá trị chơi lại cao không? Có nhiều con đường dẫn đến chiến thắng, các vị trí khởi đầu đa dạng, hay các luật tuỳ chọn khiến trải nghiệm mỗi lần chơi đều khác biệt không?

[117] - Đối tượng khán giả mục tiêu của game là ai? Game có phù hợp với đối tượng đó không?

[118] - "Cốt lõi" của game là gì — một hành động duy nhất mà bạn lặp đi lặp lại đại diện cho phần "vui" chủ đạo?

[119] ## Bài học rút ra

[120] Hôm nay chúng ta đã bao quát rất nhiều nội dung. Những ý chính đúc kết mà tôi muốn gửi gắm:

[121] - Game là những hệ thống.

[122] - Việc hiểu một game sẽ dễ dàng hơn nhiều nếu bạn đã trực tiếp chơi nó.

[123] - Phân tích một game đòi hỏi phải xem xét tất cả các bộ phận vận hành của game, tìm ra cách chúng khớp với nhau và cách một trải nghiệm chơi nảy sinh từ chúng.

[124] - Thiết kế một game đòi hỏi việc tạo ra tất cả các bộ phận của game. Nếu bạn chưa định nghĩa các yếu tố hình thức của game theo một cách nào đó, thì bạn chưa thực sự có một game... bạn mới chỉ có hạt mầm của một ý tưởng mà thôi. Điều này hoàn toàn ổn, nhưng để biến nó thành một *game*, bạn bắt buộc phải thiết kế nó.

[125] ## Bài chơi về nhà

[126] Có người đã lưu ý với tôi rằng tôi đang dùng từ "bài chơi về nhà" (homeplay) để chỉ các bài đọc, và việc đọc sách thì dù tôi có tô vẽ thế nào đi nữa cũng không phải là chơi. Lời phê bình này hoàn toàn xác đáng; thông thường trong các lớp học trực tiếp trên giảng đường, tôi dùng "bài chơi về nhà" để chỉ các bài tập thực hành thiết kế game thực sự chứ không phải bài đọc, và tôi đã dùng lẫn lộn hai thuật ngữ ở đây. Tôi sẽ cố gắng tránh sự nhầm lẫn này trong tương lai, bởi vì tôi tin rằng việc cố gắng coi học tập như một hoạt động vốn dĩ Không-Vui (thể hiện qua việc phải dùng những từ ngữ hoa mỹ nghe có vẻ vui nhộn để mô tả nó) sẽ gây hại cho sức khoẻ tinh thần lâu dài của tất cả chúng ta. Như chúng ta sẽ thấy khi bước vào lý thuyết dòng chảy (flow theory), thực tế hoàn toàn ngược lại.

[127] Nói vậy để thấy, dưới đây là một hoạt động mà tôi hy vọng các bạn sẽ thấy thú vị. Nó được dựa trên Thử thách 2-5 trong cuốn *Challenges*, với một vài thay đổi nhỏ để giữ cho các bạn luôn nhạy bén.

[128] Cách thức thực hiện như sau. Đầu tiên, hãy chọn mức độ khó dựa trên kinh nghiệm thiết kế game trước đây của bạn. Ai trượt tuyết hẳn sẽ thấy các ký hiệu này quen thuộc:

![Ba ký hiệu độ khó trên đường trượt tuyết: vòng tròn xanh lá (dễ), ô vuông xanh dương (vừa), kim cương đen (khó)](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/skiingsymbols.gif)

[129] Đây là thử thách dành cho bạn:

[130] Hầu hết các game lấy đề tài chiến tranh đều có mục tiêu là kiểm soát lãnh thổ hoặc bắt giữ/tiêu diệt (như đã mô tả ở phần trước). Với thử thách này, bạn sẽ phải bứt phá vượt ra khỏi những ranh giới truyền thống đó. Bạn cần thiết kế một game phi kỹ thuật số bao gồm các điều kiện sau:

![Vòng tròn xanh lá: mức dễ](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/greencircle.gif)

[131] Chủ đề phải liên quan đến **Thế chiến thứ nhất**. Mục tiêu chính của người chơi không được là kiểm soát lãnh thổ, hay bắt giữ/tiêu diệt.

![Ô vuông xanh dương: mức vừa](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/bluesquare.gif)

[132] Bạn không được sử dụng kiểm soát lãnh thổ hay bắt giữ/tiêu diệt làm động lực vận hành của game. Nghĩa là, game của bạn không được phép chứa đựng khái niệm về lãnh thổ hay cái chết dưới bất kỳ hình thức nào.

![Kim cương đen: mức khó](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/blackdiamond.gif)

[133] Giống như yêu cầu trên, đồng thời người chơi không được tham gia vào xung đột trực tiếp, mà chỉ được xung đột gián tiếp.

[134] Tôi đã tạo ba khu vực mới trên [diễn đàn](http://gamedesignconcepts.aceboard.com/) (mỗi khu vực cho một mức độ khó). Hãy đăng luật chơi của bạn vào diễn đàn tương ứng trước **12 giờ trưa thứ Năm, ngày 9 tháng 7 (giờ GMT)**. Khuyến khích các bạn đăng bài sớm hơn nếu có thể.

[135] Sau đó, khi đã đăng bài xong, **hãy đọc ít nhất hai bài đăng khác cùng mức độ khó với bạn** và đưa ra phân tích cũng như góp ý mang tính xây dựng. Nếu bạn đang ở mức độ khó ô vuông xanh dương hoặc kim cương đen (black-diamond), **hãy đọc thêm ít nhất hai bài đăng khác ở mức độ khó ngay dưới bạn** và chia sẻ lợi ích từ kinh nghiệm của bạn cho những người mà bạn có thể hướng dẫn. Hãy cố gắng chọn những bài đăng chưa có phản hồi nào, để ai cũng nhận được ít nhất một vài góp ý. Cũng hãy hoàn thành việc này trước 12 giờ trưa thứ Năm (giờ GMT).

[136] ## Một ghi chú về việc nghiên cứu tài liệu...

[137] Lưu ý rằng bạn có thể sẽ phải thực hiện một số nghiên cứu thực tế để hoàn thành dự án này (ngay cả khi chỉ là tra cứu Wikipedia để tìm cảm hứng). Đây là điều rất điển hình trong công việc thiết kế game thực tế. Nhiều người ngoài ngành thường hình dung các nhà thiết kế game là những người suốt ngày chỉ ngồi suy tư bên bàn làm việc, rồi bất chợt đứng bật dậy và tuyên bố: "*Tôi vừa có một Ý Tưởng Vĩ Đại cho một game! Ninja... và súng laser... ngoài vũ trụ! Hãy tiến lên và xây dựng nó đi, hỡi đội quân tay sai lập trình và hoạ sĩ của ta. Giờ ta sẽ ngồi đây cho đến khi nghĩ ra một Ý Tưởng Vĩ Đại khác, trong lúc ngồi thu tiền bản quyền từ năm ý tưởng gần nhất của mình.*" Điều này hoàn toàn không hề gần với thực tế chút nào. Một phần rất lớn của công việc thiết kế nằm ở các chi tiết: định nghĩa luật chơi, chắc chắn rồi, nhưng còn là việc nghiên cứu để đảm bảo rằng các luật chơi đó khớp với các ràng buộc và phù hợp với dự án.

[138] ## Một ghi chú về luật sở hữu trí tuệ (IP)...

[139] Đến lúc này, một số bạn có thể đang nghĩ rằng bằng việc đăng game của mình lên diễn đàn, bạn đang đối mặt với rủi ro ai đó sẽ Đánh Cắp Ý Tưởng Vĩ Đại Của Bạn. Làm thế nào bạn có thể tự bảo vệ mình trước mối đe doạ ai đó lấy mất ý tưởng cơ bản của bạn, biến nó thành một game hoàn chỉnh, bán được tiền, và bỏ mặc bạn trắng tay?

[140] Một học viên của khoá học này, Dan Rosenthal, đã nhiệt tình [viết một bài tổng hợp chi tiết những kiến thức cơ bản về luật IP (sở hữu trí tuệ) liên quan đến game](http://gamedesignconcepts.pbworks.com/Legal-Issues-for-Game-Developers). Bài viết thừa nhận là tập trung vào luật pháp Hoa Kỳ, nhưng tư tưởng cốt lõi (rất đáng để nhắc lại ở đây) thì luôn đúng dù bạn đang ở bất kỳ đâu:

[141] *Hãy nhớ rằng, ý tưởng không được bảo hộ bản quyền tác giả, không thể đăng ký nhãn hiệu, không thể giữ làm bí mật thương mại, và việc đăng ký bằng sáng chế thì vừa khó khăn vừa tốn kém đến mức không tưởng. Đằng nào bạn cũng không thể bảo vệ chúng, và bạn cũng không nên cố làm vậy — thay vào đó bạn nên cố gắng nghĩ ra những ý tưởng mới, và bắt tay vào hiện thực hoá những ý tưởng hay. Đừng hoảng hốt khi bạn thấy những sự kiện như Game Jam, hay khoá học này và nghĩ rằng "Ian bảo tôi nên đăng tác phẩm của mình lên diễn đàn thảo luận, nhưng tôi vừa nghĩ ra một Ý Tưởng Vĩ Đại(tm) và tôi không muốn người khác đánh cắp nó." Ý tưởng là thứ nhan nhản trong ngành game, và giá trị ý tưởng của bạn chẳng là gì nếu so với giá trị của việc hiện thực hoá ý tưởng đó, chuyên môn và sự lao động cật lực của bạn trong việc phát triển nó thành một sản phẩm thực sự kiếm ra tiền. Nhưng quan trọng nhất, ngành công nghiệp của chúng ta có tính kết nối ngang rất cao, cực kỳ gắn bó và giàu tinh thần hợp tác. Bạn sẽ thấy mọi người chia sẻ ý tưởng của họ tại GDC, thực hiện các dự án hợp tác giữa các studio, hoặc lấy cảm hứng từ cơ chế của một game này để cải thiện một game khác. Đừng chống lại điều đó. Mọi thứ vận hành theo cách như vậy, và bằng cách đón nhận bầu không khí cởi mở đó, bạn sẽ tiến xa hơn rất nhiều.*
