# Level 1: Tổng quan / Game là gì?

Nguyên tác: *Game Design Concepts*, Level 1: Overview / What is a Game?, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/06/29/level-1-overview-what-is-a-game/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập, Hùng Vũ duyệt), cùng giấy phép CC BY 3.0.

[1] Chào mừng bạn đến với Game Design Concepts! Tôi là Ian Schreiber, và tôi sẽ là người dẫn đường cho bạn xuyên suốt toàn bộ thử nghiệm này. Tôi đã nghe thấy rất nhiều sự hào hứng trong suốt quá trình đăng ký vài tháng qua, và hãy yên tâm rằng tôi cũng hào hứng (và hồi hộp) trước toàn bộ quá trình này không kém bất kỳ ai. Vì vậy, tôi muốn nói rằng tôi rất trân trọng thời gian của bạn, và sẽ làm hết sức mình để khoảng thời gian bạn dành cho khoá học này trở nên xứng đáng.

[2] ## Thông báo khoá học

[3] Trước khi bắt đầu, tôi muốn giải quyết nhanh một vài việc hành chính:

[4] - Đăng ký. Khi tôi đang viết những dòng này, vẫn còn một lượng lớn đơn đăng ký gửi đến vào phút chót đang tồn đọng. Vì vậy, nếu bạn đã gửi email mà vẫn chưa nhận được hồi âm, hãy kiểm tra hộp thư đến trong một hai ngày tới. Nếu đến thứ Tư bạn vẫn chưa nhận được phản hồi, điều đó có nghĩa là tôi đã không nhận được email của bạn và bạn nên tìm lại email trước đó để chuyển tiếp lại. Hãy kiểm tra kỹ địa chỉ email: gamedesignconcepts@yahoo.com

[5] - Nhân tiện nói về chuyện này, hãy lưu ý rằng có hơn một nghìn người đang tích cực tham gia ở đây. Tôi trân trọng mọi phản hồi và đóng góp của các bạn, nhưng nếu bạn gửi email trực tiếp cho tôi, hãy thông cảm rằng tôi có thể nhận được rất nhiều thư và sẽ mất một khoảng thời gian để trả lời bạn.

[6] - Tôi đã thiết lập hai nguồn tài nguyên cho khoá học này, một trang wiki và một blog.

[7] - Trang wiki nằm tại địa chỉ http://gamedesignconcepts.pbworks.com và phục vụ hai mục đích: làm tài nguyên cộng tác nhóm (dành cho những bạn tham gia khoá học này cùng bạn bè), và làm nơi để mọi người đăng bản dịch của blog này sang các ngôn ngữ khác (như một số bạn đã đề nghị). Nếu bạn nghĩ ra cách sử dụng nào khác, cứ tự nhiên! Hiện tại đây là một trang wiki kín và yêu cầu địa chỉ email cùng mật khẩu. Nếu bạn đã đăng ký, hãy chờ nhận email trong vài ngày tới để lấy thông tin đăng nhập.

[8] - Diễn đàn thảo luận nằm tại địa chỉ http://gamedesignconcepts.aceboard.com và là nơi chính để thảo luận tương tác. Tôi đã tạo các khu vực thảo luận riêng theo từng nhóm mối quan tâm (chẳng hạn: một khu vực cho sinh viên đại học, một khu vực khác cho các nhà giáo dục chuyên nghiệp, một khu vực khác cho các nhà thiết kế video game chuyên nghiệp, v.v.). Tôi sẽ sớm tạo các diễn đàn theo khu vực địa lý, để bạn tìm thấy những người khác ở gần mình và hẹn gặp trực tiếp nếu muốn. Đây cũng là nơi bạn có thể đăng các bài tập mình làm cho khoá học này, cũng như đưa ra và nhận lại đánh giá chéo từ bạn học (các mục này sẽ mở khi có bài tập được giao). Cuối cùng, có một diễn đàn ở trên cùng tên là Meta Discussion, nơi thảo luận về bản thân khoá học: điều gì đang hiệu quả và điều gì chưa, xét về việc dùng blog, wiki, diễn đàn, v.v. để giao tiếp. **Bạn sẽ phải tạo một tài khoản và sau đó đợi người kiểm duyệt thêm bạn vào. Quá trình này có thể mất vài ngày, vì vậy xin hãy kiên nhẫn.**

[9] - Nếu bạn dùng Twitter, hãy gắn thẻ #GDCU cho mọi dòng tweet liên quan đến khoá học.

[10] - Nếu bạn có điều gì muốn nói về chính nội dung khoá học, cứ thoải mái để lại bình luận ngay trên blog này.

[11] Và giờ khi đã xong những việc đó, hãy cùng nói về thiết kế game!

[12] ## Tổng quan khoá học

[13] Hầu hết các lĩnh vực nghiên cứu đều đã tồn tại hàng nghìn năm. Thiết kế game mới chỉ được nghiên cứu hơn mười năm một chút. Chúng ta không có một kho tàng tác phẩm đồ sộ để dựa vào, so với hầu hết các ngành nghệ thuật và khoa học khác.

[14] Mặt khác, chúng ta thật may mắn. Trong vài năm trở lại đây, cuối cùng chúng ta cũng đã đạt đến điều mà tôi xem là một khối lượng tới hạn về các bài viết khái niệm, phân tích hình thức, cũng như hiểu biết lý thuyết và thực tiễn, đủ để lấp đầy một chương trình đại học… hoặc ít nhất, trong trường hợp này, là một khoá học kéo dài mười tuần.

[15] Được rồi, nói như vậy thì không hoàn toàn công bằng. Thực ra có một khối lượng tài liệu khổng lồ trong lĩnh vực thiết kế game, và rất nhiều sách (với tốc độ ra mắt sách mới ngày càng đáng báo động). Nhưng đại đa số chúng hoặc là vô dụng, hoặc đặc đến mức chẳng ai trong ngành buồn đọc. Những bài đọc chúng ta dùng trong khoá học này là những tài liệu, vì lý do nào đó, đã thấm vào toàn ngành; nhiều nhà thiết kế chuyên nghiệp đã quen thuộc với chúng rồi.

[16] Khoá học này sẽ được chia, một cách tương đối, thành hai phần. Nửa đầu khoá học tập trung vào các lý thuyết và khái niệm của thiết kế game. Chúng ta sẽ tìm hiểu game là gì, cách bóc tách khái niệm game thành các bộ phận cấu thành, và điều gì làm cho một game hay hơn hoặc dở hơn một game khác. Ở nửa sau khoá học, trọng tâm chính là khía cạnh thực hành: làm thế nào để tạo ra một game hay từ con số không, cùng các quy trình liên quan đến việc tạo ra game của riêng bạn. Xuyên suốt khoá học, sẽ có nhiều cơ hội để bạn tự tay làm game của riêng mình (tất cả đều không dùng kỹ thuật số, không cần lập trình máy tính), nhờ đó bạn có thể thấy lý thuyết thực sự vận hành như thế nào trong thực tế.

[17] ## Game là gì?

[18] Những bạn nào đã đọc qua một chút cuốn *Challenges* có thể nghĩ điều này thật hiển nhiên. Định nghĩa tôi ưa dùng là: một **hoạt động chơi** có **luật chơi** và bao hàm **xung đột**. Nhưng câu hỏi “game là gì?” thực chất phức tạp hơn thế nhiều:

[19] - Thứ nhất, đó là định nghĩa của tôi. Đúng là nó đã được nhóm IGDA Education SIG thông qua (chủ yếu vì chẳng ai tranh cãi với tôi về nó cả). Có rất nhiều định nghĩa khác không đồng tình với định nghĩa của tôi. Nhiều định nghĩa trong số đó được đề xuất bởi những người có nhiều kinh nghiệm thiết kế game hơn tôi. Vì vậy, bạn không thể mặc nhiên coi định nghĩa này (hay bất cứ điều gì khác) là chân lý chỉ vì Ian Nói Thế.

[20] - Thứ hai, định nghĩa đó chẳng cho chúng ta biết gì về cách *thiết kế* game, nên chúng ta sẽ bàn về việc game là gì thông qua các bộ phận cấu thành của nó: luật chơi, tài nguyên, hành động, cốt truyện, v.v. Tôi gọi những thứ này là “các yếu tố hình thức” của game, vì những lý do sẽ được thảo luận sau.

[21] Ngoài ra, việc phân biệt giữa các game khác nhau cũng rất quan trọng. Hãy xem xét trò chơi ***Three to Fifteen***. Có lẽ hầu hết các bạn chưa từng nghe đến hoặc chưa từng chơi trò này. Nó có một bộ luật chơi rất đơn giản:

[22] - Người chơi: 2

[23] - Mục tiêu: thu thập một bộ gồm đúng ba con số có tổng bằng 15.

[24] - Thiết lập: bắt đầu bằng việc viết các số từ 1 đến 9 lên một tờ giấy. Chọn một người chơi đi trước.

[25] - Diễn biến lượt chơi: đến lượt mình, hãy chọn một con số mà *chưa người chơi nào* chọn. Bây giờ bạn kiểm soát con số đó. Gạch nó khỏi danh sách các con số, và viết con số đó sang phần giấy của bạn để cho thấy nó đã thuộc về bạn.

[26] - Phân định thắng thua: nếu một trong hai người chơi thu thập được một bộ gồm đúng ba con số có tổng bằng đúng 15, trò chơi kết thúc và người chơi đó thắng. Nếu cả chín con số đều đã được thu thập mà không ai thắng, trò chơi hoà.

[27] Hãy thử chơi trò này đi, tự chơi một mình hoặc chơi với một người khác. Giờ bạn đã nhận ra nó chưa?

[28] Các con số từ 1 đến 9 có thể được sắp xếp vào một lưới 3×3 gọi là “ma phương” (magic square), trong đó mọi hàng ngang, cột dọc và đường chéo đều có tổng bằng đúng 15:

| 2 | 7 | 6 |
|---|---|---|
| 9 | 5 | 1 |
| 4 | 3 | 8 |

[29] Giờ thì có lẽ bạn đã nhận ra rồi. Đó chính là trò ***Tic-Tac-Toe*** (hay ***Noughts and Crosses***, hoặc nhiều tên gọi khác, tuỳ nơi bạn sống). Vậy *Tic-Tac-Toe* có phải là cùng một trò chơi với *Three-to-Fifteen* không, hay chúng là hai trò chơi khác nhau? (Câu trả lời là: tuỳ vào ý bạn là gì… đó chính là lý do việc định nghĩa “game” là gì lại quan trọng!)

[30] ## Hướng tới một hệ từ vựng phê bình

[31] Khi tôi nói “hệ từ vựng”, ý tôi là một tập hợp các từ ngữ cho phép chúng ta thảo luận về game. Từ “phê bình” (critical) ở đây không có nghĩa là chúng ta *đang* chỉ trích (tức là bới lỗi của một game), mà là chúng ta có khả năng phân tích game *một cách phê bình* (tức là phân tích chúng kỹ lưỡng bằng cách xem xét tất cả các bộ phận và cách chúng khớp với nhau, nhìn nhận cả mặt tốt lẫn mặt xấu).

[32] Hệ từ vựng có thể không hấp dẫn bằng cái game ninja robot bắn laser mà bạn đang muốn thiết kế, nhưng nó rất quan trọng, bởi nó cho chúng ta phương tiện để nói về game. Nếu không, chúng ta sẽ chỉ biết khua tay múa chân và ú ớ, và sẽ rất khó học được gì nếu chúng ta không thể giao tiếp.

[33] Một trong những cách phổ biến nhất để nói về một game là mô tả nó thông qua các game khác. “*Nó giống như Grand Theft Auto kết hợp với The Sims và World of Warcraft.*” Nhưng cách này có hai hạn chế. Thứ nhất, nếu tôi chưa chơi *World of Warcraft*, tôi sẽ không hiểu ý bạn; cách này đòi hỏi cả hai chúng ta đều đã chơi những game giống nhau. Thứ hai, và quan trọng hơn, nó không áp dụng được cho một game rất khác biệt. Bạn sẽ mô tả *Katamari Damacy* thông qua các game khác như thế nào?

[34] Một lựa chọn khác, thường được những người viết sách giáo khoa về thiết kế game sử dụng, là tự đặt ra thuật ngữ khi cần rồi dùng nhất quán trong suốt cuốn sách. Tôi có thể làm vậy, và ít nhất chúng ta có thể giao tiếp với nhau về các khái niệm thiết kế game nền tảng. Vấn đề là điều gì sẽ xảy ra sau khi khoá học kết thúc: thứ biệt ngữ của khoá học này sẽ trở nên vô dụng khi bạn nói chuyện với bất kỳ ai khác. Tôi không thể ép buộc hay ra lệnh cho ngành công nghiệp game dùng thuật ngữ của mình.

[35] Người ta có thể tự hỏi: nếu có từ ngữ để thảo luận về game quan trọng đến thế, tại sao việc đó vẫn chưa được làm? Tại sao ngành game vẫn chưa chốt được một danh sách thuật ngữ? Câu trả lời là ngành đang làm điều đó, nhưng đây là một quá trình chậm. Chúng ta sẽ thấy rất nhiều thuật ngữ đang dần hình thành trong các bài đọc, và đó là một chủ đề chúng ta sẽ quay lại nhiều lần trong nửa đầu khoá học.

[36] ## Game và chơi

[37] Có rất nhiều hình thức chơi: tung bóng qua lại, chơi trò đóng giả, và tất nhiên là *game*. Vì vậy, bạn có thể coi game là một loại hình chơi.

[38] Game được tạo thành từ nhiều bộ phận, gồm luật chơi, cốt truyện, các thành phần vật lý, v.v. Chơi chỉ là một khía cạnh của game. Do đó, bạn cũng có thể coi chơi là một phần của game.

[39] Làm sao hai thứ lại có thể cùng là *tập con* của nhau? Nghe như một nghịch lý, và bạn cứ tự nhiên suy ngẫm thêm về điều đó. Với mục đích của chúng ta, điều này không quan trọng: điểm mấu chốt là *game* và *chơi* là hai khái niệm có liên quan với nhau.

[40] ## Vậy rốt cuộc game là gì?

[41] Có thể bạn đã nhận thấy tôi vẫn chưa trả lời câu hỏi lúc nãy: game là gì. Đó là vì khái niệm này rất khó định nghĩa, ít nhất là theo cách không bỏ sót những thứ hiển nhiên là game (khiến định nghĩa quá hẹp), cũng không bao gồm những thứ rõ ràng không phải là game (khiến định nghĩa quá rộng)… hoặc đôi khi mắc cả hai lỗi.

[42] Dưới đây là một số định nghĩa từ nhiều nguồn khác nhau:

[43] - Một game có “mục đích và phương tiện”: một mục tiêu, một kết cục, và một bộ luật chơi để đi đến đó. (David Parlett)

[44] - Một game là một hoạt động bao gồm các quyết định của người chơi, nhằm theo đuổi các mục tiêu trong một “bối cảnh giới hạn” [tức là luật chơi]. (Clark C. Abt)

[45] - Một game có sáu đặc tính: nó “tự do” (việc chơi là tuỳ ý chứ không bắt buộc), “tách biệt” (được ấn định trước về không gian và thời gian), có kết cục không chắc chắn, “phi sản xuất” (theo nghĩa không tạo ra hàng hoá hay của cải; lưu ý rằng việc cá cược chỉ *chuyển* của cải giữa những người chơi chứ không tạo ra nó), được chi phối bởi luật chơi, và mang tính “giả tưởng” (đi kèm với nhận thức rằng game không phải là Đời Thực, mà là một dạng “thực tại” riêng được cùng chia sẻ). (Roger Caillois)

[46] - Một game là một “nỗ lực tự nguyện nhằm vượt qua những chướng ngại không cần thiết”. Đây là định nghĩa được sinh viên trên lớp của tôi yêu thích. Nghe có vẻ hơi khác lạ, nhưng nó bao hàm rất nhiều khái niệm từ các định nghĩa trước đó: nó tự nguyện, có mục tiêu và có luật chơi. Phần nói về “những chướng ngại không cần thiết” ngụ ý một sự kém hiệu quả do luật chơi cố tình tạo ra. Ví dụ, nếu mục tiêu của *Tic Tac Toe* là xếp được ba ký hiệu theo hàng ngang, hàng dọc hoặc đường chéo, thì cách dễ nhất là viết luôn ba ký hiệu thành một hàng ngay trong lượt đầu tiên, trong khi giữ tờ giấy tránh xa đối thủ. Nhưng bạn không làm thế, bởi vì luật chơi ngáng đường… và chính từ những luật chơi đó mà việc chơi nảy sinh. (Bernard Suits)

[47] - Game có bốn đặc tính. Chúng là một “hệ thống hình thức khép kín” (cách nói hoa mỹ rằng chúng có luật chơi; “hình thức” ở đây có nghĩa là có thể định nghĩa được, chứ không phải là mặc com-lê thắt cà vạt); chúng có sự tương tác; chúng có xung đột; và chúng mang lại sự an toàn… ít nhất là so với thứ mà chúng đại diện (ví dụ, bóng bầu dục Mỹ chắc chắn không phải là thứ người ta gọi là an toàn tuyệt đối, chấn thương xảy ra thường xuyên; nhưng với tư cách một trò chơi, nó là sự mô phỏng trừu tượng của chiến tranh, và chắc chắn an toàn hơn nhiều so với việc làm một người lính giữa chiến trường). (Chris Crawford)

[48] - Game là một “loại hình nghệ thuật trong đó những người tham gia, gọi là Người chơi, đưa ra các quyết định để quản lý tài nguyên thông qua các quân/vật đại diện trong game, nhằm theo đuổi một mục tiêu”. Định nghĩa này bao gồm một số khái niệm chưa thấy ở các định nghĩa trước: game là nghệ thuật, game liên quan đến việc ra quyết định và quản lý tài nguyên, và game có “quân/vật đại diện” (các vật thể bên trong game). Ngoài ra còn có khái niệm quen thuộc là mục tiêu. (Greg Costikyan)

[49] - Game là một “hệ thống trong đó người chơi tham gia vào một xung đột nhân tạo, được định nghĩa bởi luật chơi, dẫn đến một kết cục có thể định lượng” (“có thể định lượng” ở đây chỉ có nghĩa là, chẳng hạn, có khái niệm “thắng” và “thua”). Định nghĩa này trích từ cuốn *Rules of Play* của Katie Salen và Eric Zimmerman. Cuốn sách đó cũng liệt kê các định nghĩa khác nêu ở trên, và tôi cảm ơn các tác giả vì đã tập hợp tất cả vào một chỗ để tiện tra cứu.

[50] Xem xét các định nghĩa này, giờ đây chúng ta đã có một điểm xuất phát để thảo luận về game. Một số yếu tố được nhắc tới, có vẻ chung cho nhiều (nếu không phải tất cả) game, gồm:

[51] - Game là một **hoạt động**.

[52] - Game có **luật chơi**.

[53] - Game có **xung đột**.

[54] - Game có **mục tiêu**.

[55] - Game bao gồm việc **ra quyết định**.

[56] - Game mang tính **nhân tạo**, **an toàn**, và **nằm ngoài đời sống thường nhật**. Điều này đôi khi được gọi là việc người chơi bước vào “Vòng tròn ma thuật” (Magic Circle) hoặc cùng chia sẻ một “tâm thế chơi” (lusory attitude).

[57] - Game **không mang lại lợi ích vật chất** cho người chơi.

[58] - Game mang tính **tự nguyện**. Nếu bạn bị chĩa súng vào đầu và bị ép tham gia một hoạt động vốn thường được coi là game, một số người sẽ nói rằng nó không còn là game *đối với bạn* nữa. (Một điều đáng suy ngẫm: nếu bạn chấp nhận điều này, thì một hoạt động tự nguyện với một số người chơi và bắt buộc với những người khác có thể là game hoặc không phải là game… tuỳ vào việc bạn đứng ở góc nhìn của ai.)

[59] - Game có **kết cục không chắc chắn**.

[60] - Game là sự **tái hiện** hoặc **mô phỏng** một điều gì đó có thật, nhưng bản thân chúng lại mang tính **giả tưởng**.

[61] - Game **kém hiệu quả**. Luật chơi đặt ra các chướng ngại, ngăn người chơi đạt mục tiêu bằng cách hiệu quả nhất.

[62] - Game có **hệ thống**. Thông thường, đó là một hệ thống **khép kín**, nghĩa là tài nguyên và thông tin không luân chuyển giữa game và thế giới bên ngoài.

[63] - Game là một loại hình **nghệ thuật**.

[64] ## Điểm yếu của các định nghĩa

[65] Định nghĩa nào trong số các định nghĩa trên là đúng?

[66] Không có định nghĩa nào hoàn hảo cả. Nếu bạn thử tự nghĩ ra định nghĩa của riêng mình, nhiều khả năng nó cũng sẽ không hoàn hảo. Dưới đây là một vài trường hợp ranh giới thường gây rắc rối cho các định nghĩa:

[67] - **Câu đố**, chẳng hạn như ô chữ, Sudoku, khối Rubik, hay các câu đố logic. Những thứ này có phải là game không? Điều đó tuỳ vào định nghĩa. Salen & Zimmerman nói rằng chúng là một *tập con* của game, trong đó có một tập hợp các đáp án đúng. Costikyan nói chúng không phải là game, dù chúng có thể nằm bên trong một game.

[68] - **Game nhập vai**, chẳng hạn *Dungeons & Dragons*. Chúng có chữ “game” ngay trong tên gọi, vậy mà thường không được coi là game (ví dụ, vì chúng thường không có kết cục hay hồi kết, không có thắng hay thua).

[69] - **Sách tự chọn lối đi** (choose-your-own-adventure). Những cuốn sách này nhìn chung không được coi là game: bạn nói mình đang “đọc” một cuốn sách, chứ không phải đang “chơi” nó. Ấy vậy mà nó lại thoả hầu hết tiêu chí của đa số định nghĩa về game. Rối hơn nữa, nếu bạn lấy một cuốn như vậy, thêm vào một “tờ nhân vật” xé rời được với vài chỉ số bằng số, đưa thêm các “lượt kiểm tra kỹ năng” ở một số trang, nơi bạn gieo xúc xắc để so với chỉ số, rồi gọi nó là một “mô-đun phiêu lưu” thay vì “sách tự chọn lối đi”, thì giờ chúng ta lại gọi nó là một game!

[70] - **Truyện kể**. Game có phải là truyện kể không? Một mặt, hầu hết các câu chuyện đều tuyến tính, trong khi game có xu hướng động hơn. Mặt khác, hầu hết các game đều có một dạng cốt truyện hay tự sự nào đó; chúng ta thậm chí còn có những nhà biên kịch chuyên nghiệp làm việc trong các dự án video game trị giá hàng triệu đô la. Xa hơn nữa, một người chơi có thể kể một câu chuyện về trải nghiệm chơi game *của chính họ* (“để tôi kể bạn nghe ván cờ vua tôi chơi tối qua, hay tuyệt”). Hiện tại, hãy nhớ rằng khái niệm **truyện kể** và **game** có liên quan với nhau theo nhiều cách, và chúng ta sẽ khám phá điều này kỹ hơn ở phần sau của khoá học.

[71] ## Hãy cùng làm một game

[72] Có thể bạn đang tự hỏi tất cả những lý thuyết này sẽ giúp bạn làm game như thế nào. Không trực tiếp đâu… nhưng ít nhất chúng ta cần đi vài bước hướng tới một hệ từ vựng chung để có thể nói về game một cách có ý nghĩa.

[73] Có một điều về game thế này. Tôi nghe rất nhiều sinh viên nói rằng họ sợ mình sẽ không làm nổi một game. Họ không có óc sáng tạo, hay kỹ năng, hay gì đó. Điều này vớ vẩn, và đã đến lúc gạt nó ra khỏi đầu ngay bây giờ.

[74] Nếu bạn chưa bao giờ làm một game nào, đã đến lúc vượt qua nỗi sợ. Bạn sẽ làm một game ngay bây giờ. Hãy lấy bút chì và giấy (hoặc mở một chương trình vẽ như Microsoft Paint). Việc này chỉ mất vỏn vẹn 15 phút, sẽ vui và nhẹ nhàng, tôi hứa đấy.

[75] Tôi nói thật đấy, chuẩn bị sẵn sàng đi. Được chưa nào?

[76] Chúng ta sẽ làm thứ được gọi là board game đua về đích. Có lẽ bạn đã chơi rất nhiều trò kiểu này; mục tiêu là đưa quân của bạn từ một khu vực trên bàn chơi sang một khu vực khác. Các ví dụ phổ biến gồm *Candyland*, *Chutes & Ladders* và *Parcheesi*. Đây là loại game dễ thiết kế nhất, và bạn sẽ làm một trò ngay bây giờ.

[77] Thứ nhất, hãy vẽ một đường đi nào đó. Nó có thể thẳng hoặc cong. Tất cả những gì cần làm là vẽ một đường kẻ. Bây giờ hãy chia đường đi đó thành các ô. Bạn vừa hoàn thành bước đầu tiên trong bốn bước. Thấy dễ chưa?

[78] Thứ hai, hãy nghĩ ra một chủ đề hoặc mục tiêu. Người chơi cần đi từ đầu này đến đầu kia của đường đi; tại sao? Hoặc bạn đang **chạy tới** một thứ gì đó, hoặc đang **chạy trốn khỏi** một thứ gì đó. Trong game, người chơi đóng vai ai hay cái gì? Mục tiêu của họ là gì? Khi thiết kế nhiều game, việc bắt đầu bằng câu hỏi mục tiêu là gì thường rất hữu ích, và rất nhiều luật chơi sẽ tự vào đúng chỗ chỉ từ câu hỏi đó. Bạn hoàn toàn có thể nghĩ ra một thứ gì đó (dù cực kỳ ngớ ngẩn) chỉ trong vài phút. Bạn đã đi được nửa chặng đường rồi đấy!

[79] Thứ ba, bạn cần một bộ luật chơi để người chơi di chuyển từ ô này sang ô khác. Di chuyển bằng cách nào? Cách đơn giản nhất, có lẽ bạn đã quen, là gieo xúc xắc trong lượt của mình và tiến lên bấy nhiêu ô. Bạn cũng cần quyết định chính xác game kết thúc ra sao: bạn phải dừng đúng ở ô cuối cùng theo số bước chính xác, hay game kết thúc ngay khi có người chơi chạm tới hoặc vượt qua ô đó?

[80] Giờ bạn đã có một thứ mang đầy đủ các yếu tố của một game, dù nó vẫn thiếu một yếu tố phổ biến ở nhiều game: xung đột. Game thường thú vị hơn nếu bạn có thể tác động đến đối thủ, bằng cách giúp hoặc hại họ. Hãy nghĩ ra các cách tương tác với đối thủ. Có chuyện gì xảy ra khi bạn dừng ở cùng một ô với họ không? Có ô nào mà khi dừng lại ở đó, bạn được làm gì đó với đối thủ, chẳng hạn đẩy họ tiến lên hoặc lùi lại không? Bạn có thể di chuyển đối thủ bằng cách khác trong lượt của mình không (chẳng hạn khi gieo ra một kết quả nhất định)? Hãy thêm ít nhất một cách để thay đổi vị trí của đối thủ khi đến lượt bạn.

[81] Xin chúc mừng! Bạn vừa làm ra một game. Có thể nó chưa phải là một game *hay* lắm (điều đó chúng ta sẽ bàn ở phần sau của khoá học), nhưng nó là một game hoàn chỉnh, chơi được, và bạn đã làm ra nó chỉ trong vài phút, chẳng cần công cụ gì ngoài bút chì và giấy.

[82] Công nghĩ ra bài tập này thuộc về người bạn và đồng tác giả của tôi, Brenda Brathwaite. Cô nhận thấy có một rào cản vô hình ngăn cách rất nhiều người với việc thiết kế game, và tạo ra bài tập này để giúp sinh viên của mình vượt qua nỗi sợ ban đầu rằng họ có thể không thiết kế được gì.

[83] ## Bài học rút ra

[84] Nếu bạn không nhớ được gì khác từ hoạt động nhỏ này, hãy nhận ra rằng bạn có thể có một game chơi được chỉ trong vài phút. Nó không đòi hỏi kỹ năng lập trình. Nó không đòi hỏi nhiều óc sáng tạo. Nó không cần nhiều tiền, tài nguyên hay vật liệu đặc biệt. Nó không mất hàng tháng hay hàng năm. Làm ra một game *hay* có thể cần một vài hoặc tất cả những thứ này, nhưng việc bắt đầu từ một ý tưởng đơn giản thì có thể làm trong một khoảng thời gian rất ngắn, chỉ với vài mẩu giấy.

[85] Hãy ghi nhớ điều này khi chúng ta đi tiếp trong khoá học. Khi nói về lặp và làm mẫu nhanh, nhiều người ngại cam kết với một thiết kế, ngại thực sự *làm ra* ý tưởng của mình. Họ sợ việc đó sẽ mất quá nhiều thời gian, hoặc ý tưởng làm ra sẽ không hay như trong đầu họ tưởng tượng. Một phần của quy trình là loại bỏ những ý tưởng yếu và làm cho ý tưởng mạnh lên, bằng cách thực sự làm ra và chơi game của bạn. Bạn càng sớm có một thứ chạy được, và càng chơi nó được nhiều lần, thì game bạn làm ra càng hay. Nếu bạn mất hơn vài phút để làm bản mẫu đầu tiên cho một ý tưởng mới, nghĩa là bạn đang làm quá lâu.

[86] ## Bài chơi về nhà

[87] Một số lớp học giao “bài tập về nhà”. Tôi không chắc điều gì kém vui hơn: chuyện phải làm việc ở nhà, hay chuyện phải giải bài tập. Vì vậy, tôi gọi mọi thứ là “bài chơi về nhà” (homeplay), vì tôi muốn chúng thật vui và thú vị.

[88] Trước thứ Năm tuần này, hãy đọc các tài liệu sau:

[89] - *Challenges for Game Designers*, Chương 1 (Basics). Đây chỉ là phần giới thiệu ngắn của cuốn sách.

[90] - *I Have No Words and I Must Design*, của Greg Costikyan. Với tôi (và tôi chắc sẽ có người không đồng tình), bài tiểu luận này là bước ngoặt đánh dấu thời điểm thiết kế game bắt đầu trở thành một lĩnh vực nghiên cứu riêng. Vì mọi thứ đã bắt đầu từ đây, ít nhất là với tôi, tôi nghĩ thật hợp lý khi giới thiệu nó ngay đầu khoá học. (Có một phiên bản mới hơn ở đây [PDF] nếu bạn quan tâm, nhưng tôi thích bản gốc hơn vì tầm quan trọng lịch sử của nó.)

[91] - *Understanding Games 1, Understanding Games 2, Understanding Games 3, Understanding Games 4*. Đây không phải là bài đọc, mà là bài chơi. Chúng là một loạt Flash game ngắn tìm cách giải thích một số khái niệm cơ bản của game dưới hình thức một game. Cái tên này gợi tới *Understanding Comics*, một cuốn truyện tranh giải thích về truyện tranh. Mỗi phần mất khoảng năm phút.
