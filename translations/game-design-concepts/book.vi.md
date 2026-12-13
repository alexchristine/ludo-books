---
title: "Các khái niệm thiết kế game"
subtitle: "Bản dịch tiếng Việt của Game Design Concepts"
author: "Ian Schreiber"
lang: vi
toc-title: "Mục lục"
rights: "CC BY 3.0. Nguyên tác © 2009 Ian Schreiber. Bản dịch: Ludo School."
publisher: "Ludo School · Ludo Books"
---

# Về bản dịch này {.unnumbered}

*Game Design Concepts* là khoá học thiết kế game trực tuyến miễn phí Ian Schreiber mở trên blog gamedesignconcepts.wordpress.com vào mùa hè năm 2009, gồm 20 bài (gọi là "Level"). Tác giả phát hành nội dung theo giấy phép Creative Commons Ghi công 3.0 (CC BY 3.0), cho phép dịch và chia sẻ với điều kiện ghi công.

Bản dịch tiếng Việt do Ludo School thực hiện: Gemini dịch lượt đầu theo bảng thuật ngữ chung, Claude đối chiếu với bản gốc và biên tập; biên bản soát từng Level nằm trong kho mã nguồn của Ludo Books. Bản dịch phát hành cùng giấy phép CC BY 3.0. Các đường dẫn trong sách trỏ về tài liệu gốc năm 2009; một số trang có thể đã không còn.

Một vài thuật ngữ giữ nguyên tiếng Anh vì đã quen dùng trong giới làm game Việt Nam: game, playtest, Level. "Homeplay", cách tác giả gọi bài tập về nhà, được dịch là "bài chơi về nhà".

Nguyên tác: https://gamedesignconcepts.wordpress.com · Giấy phép: https://creativecommons.org/licenses/by/3.0/


# Level 1: Tổng quan / Game là gì?

<p class="src">Nguyên tác: *Game Design Concepts*, Level 1: Overview / What is a Game?, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/06/29/level-1-overview-what-is-a-game/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập, Hùng Vũ duyệt), cùng giấy phép CC BY 3.0.</p>

Chào mừng bạn đến với Game Design Concepts! Tôi là Ian Schreiber, và tôi sẽ là người dẫn đường cho bạn xuyên suốt toàn bộ thử nghiệm này. Tôi đã nghe thấy rất nhiều sự hào hứng trong suốt quá trình đăng ký vài tháng qua, và hãy yên tâm rằng tôi cũng hào hứng (và hồi hộp) trước toàn bộ quá trình này không kém bất kỳ ai. Vì vậy, tôi muốn nói rằng tôi rất trân trọng thời gian của bạn, và sẽ làm hết sức mình để khoảng thời gian bạn dành cho khoá học này trở nên xứng đáng.

### Thông báo khoá học

Trước khi bắt đầu, tôi muốn giải quyết nhanh một vài việc hành chính:

- Đăng ký. Khi tôi đang viết những dòng này, vẫn còn một lượng lớn đơn đăng ký gửi đến vào phút chót đang tồn đọng. Vì vậy, nếu bạn đã gửi email mà vẫn chưa nhận được hồi âm, hãy kiểm tra hộp thư đến trong một hai ngày tới. Nếu đến thứ Tư bạn vẫn chưa nhận được phản hồi, điều đó có nghĩa là tôi đã không nhận được email của bạn và bạn nên tìm lại email trước đó để chuyển tiếp lại. Hãy kiểm tra kỹ địa chỉ email: gamedesignconcepts@yahoo.com

- Nhân tiện nói về chuyện này, hãy lưu ý rằng có hơn một nghìn người đang tích cực tham gia ở đây. Tôi trân trọng mọi phản hồi và đóng góp của các bạn, nhưng nếu bạn gửi email trực tiếp cho tôi, hãy thông cảm rằng tôi có thể nhận được rất nhiều thư và sẽ mất một khoảng thời gian để trả lời bạn.

- Tôi đã thiết lập hai nguồn tài nguyên cho khoá học này, một trang wiki và một blog.

- Trang wiki nằm tại địa chỉ http://gamedesignconcepts.pbworks.com và phục vụ hai mục đích: làm tài nguyên cộng tác nhóm (dành cho những bạn tham gia khoá học này cùng bạn bè), và làm nơi để mọi người đăng bản dịch của blog này sang các ngôn ngữ khác (như một số bạn đã đề nghị). Nếu bạn nghĩ ra cách sử dụng nào khác, cứ tự nhiên! Hiện tại đây là một trang wiki kín và yêu cầu địa chỉ email cùng mật khẩu. Nếu bạn đã đăng ký, hãy chờ nhận email trong vài ngày tới để lấy thông tin đăng nhập.

- Diễn đàn thảo luận nằm tại địa chỉ http://gamedesignconcepts.aceboard.com và là nơi chính để thảo luận tương tác. Tôi đã tạo các khu vực thảo luận riêng theo từng nhóm mối quan tâm (chẳng hạn: một khu vực cho sinh viên đại học, một khu vực khác cho các nhà giáo dục chuyên nghiệp, một khu vực khác cho các nhà thiết kế video game chuyên nghiệp, v.v.). Tôi sẽ sớm tạo các diễn đàn theo khu vực địa lý, để bạn tìm thấy những người khác ở gần mình và hẹn gặp trực tiếp nếu muốn. Đây cũng là nơi bạn có thể đăng các bài tập mình làm cho khoá học này, cũng như đưa ra và nhận lại đánh giá chéo từ bạn học (các mục này sẽ mở khi có bài tập được giao). Cuối cùng, có một diễn đàn ở trên cùng tên là Meta Discussion, nơi thảo luận về bản thân khoá học: điều gì đang hiệu quả và điều gì chưa, xét về việc dùng blog, wiki, diễn đàn, v.v. để giao tiếp. **Bạn sẽ phải tạo một tài khoản và sau đó đợi người kiểm duyệt thêm bạn vào. Quá trình này có thể mất vài ngày, vì vậy xin hãy kiên nhẫn.**

- Nếu bạn dùng Twitter, hãy gắn thẻ #GDCU cho mọi dòng tweet liên quan đến khoá học.

- Nếu bạn có điều gì muốn nói về chính nội dung khoá học, cứ thoải mái để lại bình luận ngay trên blog này.

Và giờ khi đã xong những việc đó, hãy cùng nói về thiết kế game!

### Tổng quan khoá học

Hầu hết các lĩnh vực nghiên cứu đều đã tồn tại hàng nghìn năm. Thiết kế game mới chỉ được nghiên cứu hơn mười năm một chút. Chúng ta không có một kho tàng tác phẩm đồ sộ để dựa vào, so với hầu hết các ngành nghệ thuật và khoa học khác.

Mặt khác, chúng ta thật may mắn. Trong vài năm trở lại đây, cuối cùng chúng ta cũng đã đạt đến điều mà tôi xem là một khối lượng tới hạn về các bài viết khái niệm, phân tích hình thức, cũng như hiểu biết lý thuyết và thực tiễn, đủ để lấp đầy một chương trình đại học… hoặc ít nhất, trong trường hợp này, là một khoá học kéo dài mười tuần.

Được rồi, nói như vậy thì không hoàn toàn công bằng. Thực ra có một khối lượng tài liệu khổng lồ trong lĩnh vực thiết kế game, và rất nhiều sách (với tốc độ ra mắt sách mới ngày càng đáng báo động). Nhưng đại đa số chúng hoặc là vô dụng, hoặc đặc đến mức chẳng ai trong ngành buồn đọc. Những bài đọc chúng ta dùng trong khoá học này là những tài liệu, vì lý do nào đó, đã thấm vào toàn ngành; nhiều nhà thiết kế chuyên nghiệp đã quen thuộc với chúng rồi.

Khoá học này sẽ được chia, một cách tương đối, thành hai phần. Nửa đầu khoá học tập trung vào các lý thuyết và khái niệm của thiết kế game. Chúng ta sẽ tìm hiểu game là gì, cách bóc tách khái niệm game thành các bộ phận cấu thành, và điều gì làm cho một game hay hơn hoặc dở hơn một game khác. Ở nửa sau khoá học, trọng tâm chính là khía cạnh thực hành: làm thế nào để tạo ra một game hay từ con số không, cùng các quy trình liên quan đến việc tạo ra game của riêng bạn. Xuyên suốt khoá học, sẽ có nhiều cơ hội để bạn tự tay làm game của riêng mình (tất cả đều không dùng kỹ thuật số, không cần lập trình máy tính), nhờ đó bạn có thể thấy lý thuyết thực sự vận hành như thế nào trong thực tế.

### Game là gì?

Những bạn nào đã đọc qua một chút cuốn *Challenges* có thể nghĩ điều này thật hiển nhiên. Định nghĩa tôi ưa dùng là: một **hoạt động chơi** có **luật chơi** và bao hàm **xung đột**. Nhưng câu hỏi “game là gì?” thực chất phức tạp hơn thế nhiều:

- Thứ nhất, đó là định nghĩa của tôi. Đúng là nó đã được nhóm IGDA Education SIG thông qua (chủ yếu vì chẳng ai tranh cãi với tôi về nó cả). Có rất nhiều định nghĩa khác không đồng tình với định nghĩa của tôi. Nhiều định nghĩa trong số đó được đề xuất bởi những người có nhiều kinh nghiệm thiết kế game hơn tôi. Vì vậy, bạn không thể mặc nhiên coi định nghĩa này (hay bất cứ điều gì khác) là chân lý chỉ vì Ian Nói Thế.

- Thứ hai, định nghĩa đó chẳng cho chúng ta biết gì về cách *thiết kế* game, nên chúng ta sẽ bàn về việc game là gì thông qua các bộ phận cấu thành của nó: luật chơi, tài nguyên, hành động, cốt truyện, v.v. Tôi gọi những thứ này là “các yếu tố hình thức” của game, vì những lý do sẽ được thảo luận sau.

Ngoài ra, việc phân biệt giữa các game khác nhau cũng rất quan trọng. Hãy xem xét trò chơi ***Three to Fifteen***. Có lẽ hầu hết các bạn chưa từng nghe đến hoặc chưa từng chơi trò này. Nó có một bộ luật chơi rất đơn giản:

- Người chơi: 2

- Mục tiêu: thu thập một bộ gồm đúng ba con số có tổng bằng 15.

- Thiết lập: bắt đầu bằng việc viết các số từ 1 đến 9 lên một tờ giấy. Chọn một người chơi đi trước.

- Diễn biến lượt chơi: đến lượt mình, hãy chọn một con số mà *chưa người chơi nào* chọn. Bây giờ bạn kiểm soát con số đó. Gạch nó khỏi danh sách các con số, và viết con số đó sang phần giấy của bạn để cho thấy nó đã thuộc về bạn.

- Phân định thắng thua: nếu một trong hai người chơi thu thập được một bộ gồm đúng ba con số có tổng bằng đúng 15, trò chơi kết thúc và người chơi đó thắng. Nếu cả chín con số đều đã được thu thập mà không ai thắng, trò chơi hoà.

Hãy thử chơi trò này đi, tự chơi một mình hoặc chơi với một người khác. Giờ bạn đã nhận ra nó chưa?

Các con số từ 1 đến 9 có thể được sắp xếp vào một lưới 3×3 gọi là “ma phương” (magic square), trong đó mọi hàng ngang, cột dọc và đường chéo đều có tổng bằng đúng 15:

| 2 | 7 | 6 |
|---|---|---|
| 9 | 5 | 1 |
| 4 | 3 | 8 |

Giờ thì có lẽ bạn đã nhận ra rồi. Đó chính là trò ***Tic-Tac-Toe*** (hay ***Noughts and Crosses***, hoặc nhiều tên gọi khác, tuỳ nơi bạn sống). Vậy *Tic-Tac-Toe* có phải là cùng một trò chơi với *Three-to-Fifteen* không, hay chúng là hai trò chơi khác nhau? (Câu trả lời là: tuỳ vào ý bạn là gì… đó chính là lý do việc định nghĩa “game” là gì lại quan trọng!)

### Hướng tới một hệ từ vựng phê bình

Khi tôi nói “hệ từ vựng”, ý tôi là một tập hợp các từ ngữ cho phép chúng ta thảo luận về game. Từ “phê bình” (critical) ở đây không có nghĩa là chúng ta *đang* chỉ trích (tức là bới lỗi của một game), mà là chúng ta có khả năng phân tích game *một cách phê bình* (tức là phân tích chúng kỹ lưỡng bằng cách xem xét tất cả các bộ phận và cách chúng khớp với nhau, nhìn nhận cả mặt tốt lẫn mặt xấu).

Hệ từ vựng có thể không hấp dẫn bằng cái game ninja robot bắn laser mà bạn đang muốn thiết kế, nhưng nó rất quan trọng, bởi nó cho chúng ta phương tiện để nói về game. Nếu không, chúng ta sẽ chỉ biết khua tay múa chân và ú ớ, và sẽ rất khó học được gì nếu chúng ta không thể giao tiếp.

Một trong những cách phổ biến nhất để nói về một game là mô tả nó thông qua các game khác. “*Nó giống như Grand Theft Auto kết hợp với The Sims và World of Warcraft.*” Nhưng cách này có hai hạn chế. Thứ nhất, nếu tôi chưa chơi *World of Warcraft*, tôi sẽ không hiểu ý bạn; cách này đòi hỏi cả hai chúng ta đều đã chơi những game giống nhau. Thứ hai, và quan trọng hơn, nó không áp dụng được cho một game rất khác biệt. Bạn sẽ mô tả *Katamari Damacy* thông qua các game khác như thế nào?

Một lựa chọn khác, thường được những người viết sách giáo khoa về thiết kế game sử dụng, là tự đặt ra thuật ngữ khi cần rồi dùng nhất quán trong suốt cuốn sách. Tôi có thể làm vậy, và ít nhất chúng ta có thể giao tiếp với nhau về các khái niệm thiết kế game nền tảng. Vấn đề là điều gì sẽ xảy ra sau khi khoá học kết thúc: thứ biệt ngữ của khoá học này sẽ trở nên vô dụng khi bạn nói chuyện với bất kỳ ai khác. Tôi không thể ép buộc hay ra lệnh cho ngành công nghiệp game dùng thuật ngữ của mình.

Người ta có thể tự hỏi: nếu có từ ngữ để thảo luận về game quan trọng đến thế, tại sao việc đó vẫn chưa được làm? Tại sao ngành game vẫn chưa chốt được một danh sách thuật ngữ? Câu trả lời là ngành đang làm điều đó, nhưng đây là một quá trình chậm. Chúng ta sẽ thấy rất nhiều thuật ngữ đang dần hình thành trong các bài đọc, và đó là một chủ đề chúng ta sẽ quay lại nhiều lần trong nửa đầu khoá học.

### Game và chơi

Có rất nhiều hình thức chơi: tung bóng qua lại, chơi trò đóng giả, và tất nhiên là *game*. Vì vậy, bạn có thể coi game là một loại hình chơi.

Game được tạo thành từ nhiều bộ phận, gồm luật chơi, cốt truyện, các thành phần vật lý, v.v. Chơi chỉ là một khía cạnh của game. Do đó, bạn cũng có thể coi chơi là một phần của game.

Làm sao hai thứ lại có thể cùng là *tập con* của nhau? Nghe như một nghịch lý, và bạn cứ tự nhiên suy ngẫm thêm về điều đó. Với mục đích của chúng ta, điều này không quan trọng: điểm mấu chốt là *game* và *chơi* là hai khái niệm có liên quan với nhau.

### Vậy rốt cuộc game là gì?

Có thể bạn đã nhận thấy tôi vẫn chưa trả lời câu hỏi lúc nãy: game là gì. Đó là vì khái niệm này rất khó định nghĩa, ít nhất là theo cách không bỏ sót những thứ hiển nhiên là game (khiến định nghĩa quá hẹp), cũng không bao gồm những thứ rõ ràng không phải là game (khiến định nghĩa quá rộng)… hoặc đôi khi mắc cả hai lỗi.

Dưới đây là một số định nghĩa từ nhiều nguồn khác nhau:

- Một game có “mục đích và phương tiện”: một mục tiêu, một kết cục, và một bộ luật chơi để đi đến đó. (David Parlett)

- Một game là một hoạt động bao gồm các quyết định của người chơi, nhằm theo đuổi các mục tiêu trong một “bối cảnh giới hạn” [tức là luật chơi]. (Clark C. Abt)

- Một game có sáu đặc tính: nó “tự do” (việc chơi là tuỳ ý chứ không bắt buộc), “tách biệt” (được ấn định trước về không gian và thời gian), có kết cục không chắc chắn, “phi sản xuất” (theo nghĩa không tạo ra hàng hoá hay của cải; lưu ý rằng việc cá cược chỉ *chuyển* của cải giữa những người chơi chứ không tạo ra nó), được chi phối bởi luật chơi, và mang tính “giả tưởng” (đi kèm với nhận thức rằng game không phải là Đời Thực, mà là một dạng “thực tại” riêng được cùng chia sẻ). (Roger Caillois)

- Một game là một “nỗ lực tự nguyện nhằm vượt qua những chướng ngại không cần thiết”. Đây là định nghĩa được sinh viên trên lớp của tôi yêu thích. Nghe có vẻ hơi khác lạ, nhưng nó bao hàm rất nhiều khái niệm từ các định nghĩa trước đó: nó tự nguyện, có mục tiêu và có luật chơi. Phần nói về “những chướng ngại không cần thiết” ngụ ý một sự kém hiệu quả do luật chơi cố tình tạo ra. Ví dụ, nếu mục tiêu của *Tic Tac Toe* là xếp được ba ký hiệu theo hàng ngang, hàng dọc hoặc đường chéo, thì cách dễ nhất là viết luôn ba ký hiệu thành một hàng ngay trong lượt đầu tiên, trong khi giữ tờ giấy tránh xa đối thủ. Nhưng bạn không làm thế, bởi vì luật chơi ngáng đường… và chính từ những luật chơi đó mà việc chơi nảy sinh. (Bernard Suits)

- Game có bốn đặc tính. Chúng là một “hệ thống hình thức khép kín” (cách nói hoa mỹ rằng chúng có luật chơi; “hình thức” ở đây có nghĩa là có thể định nghĩa được, chứ không phải là mặc com-lê thắt cà vạt); chúng có sự tương tác; chúng có xung đột; và chúng mang lại sự an toàn… ít nhất là so với thứ mà chúng đại diện (ví dụ, bóng bầu dục Mỹ chắc chắn không phải là thứ người ta gọi là an toàn tuyệt đối, chấn thương xảy ra thường xuyên; nhưng với tư cách một trò chơi, nó là sự mô phỏng trừu tượng của chiến tranh, và chắc chắn an toàn hơn nhiều so với việc làm một người lính giữa chiến trường). (Chris Crawford)

- Game là một “loại hình nghệ thuật trong đó những người tham gia, gọi là Người chơi, đưa ra các quyết định để quản lý tài nguyên thông qua các quân/vật đại diện trong game, nhằm theo đuổi một mục tiêu”. Định nghĩa này bao gồm một số khái niệm chưa thấy ở các định nghĩa trước: game là nghệ thuật, game liên quan đến việc ra quyết định và quản lý tài nguyên, và game có “quân/vật đại diện” (các vật thể bên trong game). Ngoài ra còn có khái niệm quen thuộc là mục tiêu. (Greg Costikyan)

- Game là một “hệ thống trong đó người chơi tham gia vào một xung đột nhân tạo, được định nghĩa bởi luật chơi, dẫn đến một kết cục có thể định lượng” (“có thể định lượng” ở đây chỉ có nghĩa là, chẳng hạn, có khái niệm “thắng” và “thua”). Định nghĩa này trích từ cuốn *Rules of Play* của Katie Salen và Eric Zimmerman. Cuốn sách đó cũng liệt kê các định nghĩa khác nêu ở trên, và tôi cảm ơn các tác giả vì đã tập hợp tất cả vào một chỗ để tiện tra cứu.

Xem xét các định nghĩa này, giờ đây chúng ta đã có một điểm xuất phát để thảo luận về game. Một số yếu tố được nhắc tới, có vẻ chung cho nhiều (nếu không phải tất cả) game, gồm:

- Game là một **hoạt động**.

- Game có **luật chơi**.

- Game có **xung đột**.

- Game có **mục tiêu**.

- Game bao gồm việc **ra quyết định**.

- Game mang tính **nhân tạo**, **an toàn**, và **nằm ngoài đời sống thường nhật**. Điều này đôi khi được gọi là việc người chơi bước vào “Vòng tròn ma thuật” (Magic Circle) hoặc cùng chia sẻ một “tâm thế chơi” (lusory attitude).

- Game **không mang lại lợi ích vật chất** cho người chơi.

- Game mang tính **tự nguyện**. Nếu bạn bị chĩa súng vào đầu và bị ép tham gia một hoạt động vốn thường được coi là game, một số người sẽ nói rằng nó không còn là game *đối với bạn* nữa. (Một điều đáng suy ngẫm: nếu bạn chấp nhận điều này, thì một hoạt động tự nguyện với một số người chơi và bắt buộc với những người khác có thể là game hoặc không phải là game… tuỳ vào việc bạn đứng ở góc nhìn của ai.)

- Game có **kết cục không chắc chắn**.

- Game là sự **tái hiện** hoặc **mô phỏng** một điều gì đó có thật, nhưng bản thân chúng lại mang tính **giả tưởng**.

- Game **kém hiệu quả**. Luật chơi đặt ra các chướng ngại, ngăn người chơi đạt mục tiêu bằng cách hiệu quả nhất.

- Game có **hệ thống**. Thông thường, đó là một hệ thống **khép kín**, nghĩa là tài nguyên và thông tin không luân chuyển giữa game và thế giới bên ngoài.

- Game là một loại hình **nghệ thuật**.

### Điểm yếu của các định nghĩa

Định nghĩa nào trong số các định nghĩa trên là đúng?

Không có định nghĩa nào hoàn hảo cả. Nếu bạn thử tự nghĩ ra định nghĩa của riêng mình, nhiều khả năng nó cũng sẽ không hoàn hảo. Dưới đây là một vài trường hợp ranh giới thường gây rắc rối cho các định nghĩa:

- **Câu đố**, chẳng hạn như ô chữ, Sudoku, khối Rubik, hay các câu đố logic. Những thứ này có phải là game không? Điều đó tuỳ vào định nghĩa. Salen & Zimmerman nói rằng chúng là một *tập con* của game, trong đó có một tập hợp các đáp án đúng. Costikyan nói chúng không phải là game, dù chúng có thể nằm bên trong một game.

- **Game nhập vai**, chẳng hạn *Dungeons & Dragons*. Chúng có chữ “game” ngay trong tên gọi, vậy mà thường không được coi là game (ví dụ, vì chúng thường không có kết cục hay hồi kết, không có thắng hay thua).

- **Sách tự chọn lối đi** (choose-your-own-adventure). Những cuốn sách này nhìn chung không được coi là game: bạn nói mình đang “đọc” một cuốn sách, chứ không phải đang “chơi” nó. Ấy vậy mà nó lại thoả hầu hết tiêu chí của đa số định nghĩa về game. Rối hơn nữa, nếu bạn lấy một cuốn như vậy, thêm vào một “tờ nhân vật” xé rời được với vài chỉ số bằng số, đưa thêm các “lượt kiểm tra kỹ năng” ở một số trang, nơi bạn gieo xúc xắc để so với chỉ số, rồi gọi nó là một “mô-đun phiêu lưu” thay vì “sách tự chọn lối đi”, thì giờ chúng ta lại gọi nó là một game!

- **Truyện kể**. Game có phải là truyện kể không? Một mặt, hầu hết các câu chuyện đều tuyến tính, trong khi game có xu hướng động hơn. Mặt khác, hầu hết các game đều có một dạng cốt truyện hay tự sự nào đó; chúng ta thậm chí còn có những nhà biên kịch chuyên nghiệp làm việc trong các dự án video game trị giá hàng triệu đô la. Xa hơn nữa, một người chơi có thể kể một câu chuyện về trải nghiệm chơi game *của chính họ* (“để tôi kể bạn nghe ván cờ vua tôi chơi tối qua, hay tuyệt”). Hiện tại, hãy nhớ rằng khái niệm **truyện kể** và **game** có liên quan với nhau theo nhiều cách, và chúng ta sẽ khám phá điều này kỹ hơn ở phần sau của khoá học.

### Hãy cùng làm một game

Có thể bạn đang tự hỏi tất cả những lý thuyết này sẽ giúp bạn làm game như thế nào. Không trực tiếp đâu… nhưng ít nhất chúng ta cần đi vài bước hướng tới một hệ từ vựng chung để có thể nói về game một cách có ý nghĩa.

Có một điều về game thế này. Tôi nghe rất nhiều sinh viên nói rằng họ sợ mình sẽ không làm nổi một game. Họ không có óc sáng tạo, hay kỹ năng, hay gì đó. Điều này vớ vẩn, và đã đến lúc gạt nó ra khỏi đầu ngay bây giờ.

Nếu bạn chưa bao giờ làm một game nào, đã đến lúc vượt qua nỗi sợ. Bạn sẽ làm một game ngay bây giờ. Hãy lấy bút chì và giấy (hoặc mở một chương trình vẽ như Microsoft Paint). Việc này chỉ mất vỏn vẹn 15 phút, sẽ vui và nhẹ nhàng, tôi hứa đấy.

Tôi nói thật đấy, chuẩn bị sẵn sàng đi. Được chưa nào?

Chúng ta sẽ làm thứ được gọi là board game đua về đích. Có lẽ bạn đã chơi rất nhiều trò kiểu này; mục tiêu là đưa quân của bạn từ một khu vực trên bàn chơi sang một khu vực khác. Các ví dụ phổ biến gồm *Candyland*, *Chutes & Ladders* và *Parcheesi*. Đây là loại game dễ thiết kế nhất, và bạn sẽ làm một trò ngay bây giờ.

Thứ nhất, hãy vẽ một đường đi nào đó. Nó có thể thẳng hoặc cong. Tất cả những gì cần làm là vẽ một đường kẻ. Bây giờ hãy chia đường đi đó thành các ô. Bạn vừa hoàn thành bước đầu tiên trong bốn bước. Thấy dễ chưa?

Thứ hai, hãy nghĩ ra một chủ đề hoặc mục tiêu. Người chơi cần đi từ đầu này đến đầu kia của đường đi; tại sao? Hoặc bạn đang **chạy tới** một thứ gì đó, hoặc đang **chạy trốn khỏi** một thứ gì đó. Trong game, người chơi đóng vai ai hay cái gì? Mục tiêu của họ là gì? Khi thiết kế nhiều game, việc bắt đầu bằng câu hỏi mục tiêu là gì thường rất hữu ích, và rất nhiều luật chơi sẽ tự vào đúng chỗ chỉ từ câu hỏi đó. Bạn hoàn toàn có thể nghĩ ra một thứ gì đó (dù cực kỳ ngớ ngẩn) chỉ trong vài phút. Bạn đã đi được nửa chặng đường rồi đấy!

Thứ ba, bạn cần một bộ luật chơi để người chơi di chuyển từ ô này sang ô khác. Di chuyển bằng cách nào? Cách đơn giản nhất, có lẽ bạn đã quen, là gieo xúc xắc trong lượt của mình và tiến lên bấy nhiêu ô. Bạn cũng cần quyết định chính xác game kết thúc ra sao: bạn phải dừng đúng ở ô cuối cùng theo số bước chính xác, hay game kết thúc ngay khi có người chơi chạm tới hoặc vượt qua ô đó?

Giờ bạn đã có một thứ mang đầy đủ các yếu tố của một game, dù nó vẫn thiếu một yếu tố phổ biến ở nhiều game: xung đột. Game thường thú vị hơn nếu bạn có thể tác động đến đối thủ, bằng cách giúp hoặc hại họ. Hãy nghĩ ra các cách tương tác với đối thủ. Có chuyện gì xảy ra khi bạn dừng ở cùng một ô với họ không? Có ô nào mà khi dừng lại ở đó, bạn được làm gì đó với đối thủ, chẳng hạn đẩy họ tiến lên hoặc lùi lại không? Bạn có thể di chuyển đối thủ bằng cách khác trong lượt của mình không (chẳng hạn khi gieo ra một kết quả nhất định)? Hãy thêm ít nhất một cách để thay đổi vị trí của đối thủ khi đến lượt bạn.

Xin chúc mừng! Bạn vừa làm ra một game. Có thể nó chưa phải là một game *hay* lắm (điều đó chúng ta sẽ bàn ở phần sau của khoá học), nhưng nó là một game hoàn chỉnh, chơi được, và bạn đã làm ra nó chỉ trong vài phút, chẳng cần công cụ gì ngoài bút chì và giấy.

Công nghĩ ra bài tập này thuộc về người bạn và đồng tác giả của tôi, Brenda Brathwaite. Cô nhận thấy có một rào cản vô hình ngăn cách rất nhiều người với việc thiết kế game, và tạo ra bài tập này để giúp sinh viên của mình vượt qua nỗi sợ ban đầu rằng họ có thể không thiết kế được gì.

### Bài học rút ra

Nếu bạn không nhớ được gì khác từ hoạt động nhỏ này, hãy nhận ra rằng bạn có thể có một game chơi được chỉ trong vài phút. Nó không đòi hỏi kỹ năng lập trình. Nó không đòi hỏi nhiều óc sáng tạo. Nó không cần nhiều tiền, tài nguyên hay vật liệu đặc biệt. Nó không mất hàng tháng hay hàng năm. Làm ra một game *hay* có thể cần một vài hoặc tất cả những thứ này, nhưng việc bắt đầu từ một ý tưởng đơn giản thì có thể làm trong một khoảng thời gian rất ngắn, chỉ với vài mẩu giấy.

Hãy ghi nhớ điều này khi chúng ta đi tiếp trong khoá học. Khi nói về lặp và làm mẫu nhanh, nhiều người ngại cam kết với một thiết kế, ngại thực sự *làm ra* ý tưởng của mình. Họ sợ việc đó sẽ mất quá nhiều thời gian, hoặc ý tưởng làm ra sẽ không hay như trong đầu họ tưởng tượng. Một phần của quy trình là loại bỏ những ý tưởng yếu và làm cho ý tưởng mạnh lên, bằng cách thực sự làm ra và chơi game của bạn. Bạn càng sớm có một thứ chạy được, và càng chơi nó được nhiều lần, thì game bạn làm ra càng hay. Nếu bạn mất hơn vài phút để làm bản mẫu đầu tiên cho một ý tưởng mới, nghĩa là bạn đang làm quá lâu.

### Bài chơi về nhà

Một số lớp học giao “bài tập về nhà”. Tôi không chắc điều gì kém vui hơn: chuyện phải làm việc ở nhà, hay chuyện phải giải bài tập. Vì vậy, tôi gọi mọi thứ là “bài chơi về nhà” (homeplay), vì tôi muốn chúng thật vui và thú vị.

Trước thứ Năm tuần này, hãy đọc các tài liệu sau:

- *Challenges for Game Designers*, Chương 1 (Basics). Đây chỉ là phần giới thiệu ngắn của cuốn sách.

- *I Have No Words and I Must Design*, của Greg Costikyan. Với tôi (và tôi chắc sẽ có người không đồng tình), bài tiểu luận này là bước ngoặt đánh dấu thời điểm thiết kế game bắt đầu trở thành một lĩnh vực nghiên cứu riêng. Vì mọi thứ đã bắt đầu từ đây, ít nhất là với tôi, tôi nghĩ thật hợp lý khi giới thiệu nó ngay đầu khoá học. (Có một phiên bản mới hơn ở đây [PDF] nếu bạn quan tâm, nhưng tôi thích bản gốc hơn vì tầm quan trọng lịch sử của nó.)

- *Understanding Games 1, Understanding Games 2, Understanding Games 3, Understanding Games 4*. Đây không phải là bài đọc, mà là bài chơi. Chúng là một loạt Flash game ngắn tìm cách giải thích một số khái niệm cơ bản của game dưới hình thức một game. Cái tên này gợi tới *Understanding Comics*, một cuốn truyện tranh giải thích về truyện tranh. Mỗi phần mất khoảng năm phút.



# Level 2: Thiết kế game / Lặp và làm mẫu nhanh

<p class="src">Nguyên tác: *Game Design Concepts*, Level 2: Game Design / Iteration and Rapid Prototyping, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/02/level-2-game-design-iteration-and-rapid-prototyping/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập, Hùng Vũ duyệt), cùng giấy phép CC BY 3.0.</p>

Buổi trước chúng ta đã đặt câu hỏi: game là gì? Hôm nay, chúng ta tìm hiểu một câu hỏi liên quan: chính xác thì thiết kế game là gì? Buổi trước, chúng ta đã làm một game đơn giản. Lần này, chúng ta sẽ xem xét quy trình làm ra game nói chung. Dù hoàn toàn có thể làm một board game đua về đích trong 15 phút, bạn sẽ cần nhiều thời gian hơn một chút nếu muốn làm ra một *Settlers of Catan* hay *World of Warcraft* tiếp theo.

### Thông báo khoá học

Một vài việc hành chính phát sinh từ hôm thứ Hai:

- Đầu tiên, tôi xin lỗi những bạn đã đăng ký vì sự cố của trang [wiki](http://gamedesignconcepts.pbworks.com/). Nó gửi thông báo cập nhật mỗi giờ… và có rất nhiều cập nhật! Tôi đã cố tắt các thông báo này, nên hy vọng bạn sẽ không còn nhận “thư rác từ wiki” nữa; nếu vẫn nhận, bạn có thể tự tắt bằng cách vào phần cài đặt cá nhân và đổi mục thông báo sang “Never”.

- Tính đến 5 giờ sáng nay (giờ GMT), [diễn đàn thảo luận](http://gamedesignconcepts.aceboard.com/) đã được thiết lập và đi vào hoạt động. Tôi rất mong được thấy những cuộc thảo luận thật hay. Có khá nhiều bot spam cố đăng ký, nên tôi phải đối chiếu từng tài khoản diễn đàn với danh sách đăng ký khoá học. Nếu bạn nhận được email báo tài khoản bị từ chối, điều đó chỉ có nghĩa là tôi không khớp được tài khoản đó với một lượt đăng ký khoá học; hãy thử lại. Nếu bạn chưa tạo tài khoản diễn đàn, cách dễ nhất cho tôi là bạn dùng đúng địa chỉ email đã đăng ký khoá học… và nếu bạn không muốn làm vậy, ít nhất hãy để lại vài thông tin nhận diện (như tên và nơi ở) để tôi tìm thấy bạn trong danh sách. Cảm ơn bạn.

- Cuối cùng, gửi những bạn đã gửi email đăng ký sau khi khoá học bắt đầu (tức là email có dấu thời gian sau 12 giờ trưa thứ Hai, giờ GMT): tôi xin lỗi vì không thể thêm các bạn vào danh sách sau thời điểm đó. Việc xử lý email đăng ký đã chiếm rất nhiều thời gian của tôi trước khi khoá học bắt đầu, và nếu nhận đăng ký muộn thì tôi sẽ không còn thời gian làm những việc khác cho khoá học. Dù bạn có đăng ký hay không, blog này vẫn miễn phí và mở cho mọi người (cũng như [luồng tin trên Twitter](https://twitter.com/#search?q=%23GDCU)), và tôi hy vọng bạn vẫn theo dõi và thu được nhiều điều từ trải nghiệm này.

### Thiết kế game

Chúng ta sẽ dùng từ “thiết kế” rất nhiều trong khoá học này, và đáng tiếc là từ này hơi bị lạm dụng, nên tôi sẽ nói rõ ý mình ở đây. Như cuốn *Challenges* viết, thiết kế game là việc tạo ra luật chơi và nội dung của một game. Nó **không** bao gồm lập trình, mỹ thuật hay diễn hoạt, tiếp thị, hay bất kỳ việc nào trong vô số việc khác cần làm để ra được một game. Tất cả những việc này gộp lại có thể gọi là “phát triển game”, và thiết kế game là một phần của phát triển game.

Đáng tiếc là tôi từng thấy từ “thiết kế” được dùng (đặc biệt trong một số chương trình đại học) để chỉ mọi khía cạnh của phát triển game. Trong ngành video game (hay ngành board game), “thiết kế game” có một nghĩa rất cụ thể, và đó là nghĩa chúng ta dùng trong khoá học này.

### Nhiều loại thiết kế game

Như cuốn *Challenges* đã nhắc, có rất nhiều việc gắn với thiết kế game: thiết kế hệ thống, thiết kế màn chơi, thiết kế nội dung, thiết kế giao diện người dùng, xây dựng thế giới và viết cốt truyện. Chỉ riêng một mảng trong số này cũng đủ lấp đầy vài khoá học 10 tuần, nên khoá học mùa hè này sẽ *không* bao quát toàn bộ phạm vi của thiết kế game. Chúng ta sẽ chạm nhẹ tới giao diện, viết cốt truyện và nội dung khi phù hợp, nhưng phần lớn khoá học tập trung vào **thiết kế hệ thống** (đôi khi còn gọi là “systems design” hay “thiết kế hệ thống cốt lõi”).

Thiết kế hệ thống là việc định ra các luật chơi cơ bản của game. Game gồm những quân hay thành phần nào? Bạn điều khiển được gì? Bạn có thể làm những hành động nào trong lượt của mình (nếu game có chia “lượt”)? Điều gì xảy ra khi bạn làm mỗi hành động, và nó tác động thế nào đến trạng thái của game? Nhìn chung, thiết kế hệ thống là việc tạo ra ba thứ:

- Luật thiết lập. Game bắt đầu như thế nào?

- Luật diễn tiến lượt chơi. Khi game đã bắt đầu, người chơi có thể làm gì, và điều gì xảy ra khi họ làm những việc đó?

- Luật phân định. Điều gì (nếu có) khiến game kết thúc? Nếu game có kết cục (như thắng hoặc thua), kết cục đó được xác định ra sao?

Nếu nhìn lại game *Three-to-Fifteen* hôm thứ Hai, bạn sẽ thấy bộ luật rất đơn giản đó có đủ tất cả các phần này. Việc tạo ra những luật chơi đó chính là thiết kế hệ thống, và đó là việc chúng ta sẽ dành phần lớn thời gian trong mùa hè này.

### Nhà thiết kế game là gì?

Như bạn có thể đã thấy, thiết kế game là một lĩnh vực vô cùng rộng. Những người làm thiết kế chuyên nghiệp như chúng tôi đôi khi khó giải thích công việc của mình cho gia đình và bạn bè. Một phần vì chúng tôi làm quá nhiều việc. Dưới đây là một số phép so sánh tôi từng thấy khi người ta cố giải thích làm nhà thiết kế game là như thế nào:

- Nhà thiết kế game là **nghệ sĩ**. Khái niệm “nghệ thuật” cũng khó định nghĩa y như từ “game”… nhưng nếu game có thể là một loại hình nghệ thuật (ít nhất là theo định nghĩa của Costikyan mà chúng ta đã xem), thì nhà thiết kế là nghệ sĩ.

- Nhà thiết kế game là **kiến trúc sư**. Kiến trúc sư không trực tiếp xây công trình; họ tạo ra bản vẽ. Nhà thiết kế video game cũng tạo ra “bản vẽ”, gọi là “tài liệu thiết kế” (design doc). Nhà thiết kế board game cũng tạo ra “bản vẽ”, dưới dạng các bản mẫu, rồi nhà phát hành đem đi sản xuất hàng loạt.

- Nhà thiết kế game là **người chủ tiệc**. Là nhà thiết kế, chúng tôi mời người chơi bước vào không gian của mình và cố hết sức cho họ một khoảng thời gian vui vẻ.

- Nhà thiết kế game là **nhà khoa học nghiên cứu**. Như tôi sẽ nói ở phần sau của bài hôm nay, chúng tôi làm game theo cách rất gần với phương pháp khoa học.

- Nhà thiết kế game là **thần linh**. Chúng tôi tạo ra các thế giới, và tạo ra các định luật vật lý chi phối những thế giới đó.

- Nhà thiết kế game là **luật sư**. Chúng tôi tạo ra một bộ luật mà người khác phải tuân theo.

- Nhà thiết kế game là **nhà giáo dục**. Như chúng ta sẽ thấy khi bắt đầu đọc *Theory of Fun*, giải trí và giáo dục gắn chặt với nhau, và game (ít nhất là đôi khi) vui chính vì nó đòi hỏi ta học kỹ năng mới.

Nếu thiết kế game là tất cả những thứ này, thì nó nên nằm ở đâu trong chương trình đại học? Người ta có thể lý giải cho việc xếp nó vào khoa giáo dục, nghệ thuật, kiến trúc, thần học, quản lý giải trí, luật, kỹ thuật, khoa học ứng dụng, hay nửa tá ngành khác.

Vậy nhà thiết kế game là tất cả những thứ đó? Hay chẳng là thứ nào? Điều này còn để ngỏ, nhưng tôi cho rằng thiết kế game có *yếu tố* của nhiều lĩnh vực khác, song vẫn là một lĩnh vực riêng. Và bạn có thể thấy lĩnh vực này rộng đến nhường nào! Khi thiết kế game tiến xa hơn, có thể sẽ đến ngày nhà thiết kế game chuyên môn hoá sâu tới mức “thiết kế game” giống như “khoa học”: sinh viên sẽ phải chọn một chuyên ngành (Hoá, Sinh, Vật lý, v.v.) thay vì chỉ “học ngành Khoa học”.

### Nhân nói về khoa học…

Một game được thiết kế như thế nào? Có rất nhiều phương pháp.

Về lịch sử, phương pháp thiết kế đầu tiên được biết đến là **mô hình thác nước**: đầu tiên bạn thiết kế toàn bộ game trên giấy, sau đó triển khai (lập trình với video game, hoặc làm bàn chơi và quân với game phi kỹ thuật số), rồi kiểm thử để chắc luật chơi chạy đúng, trau chuốt hình ảnh cho đẹp, và phát hành.

![Sơ đồ mô hình thác nước](img/waterfall.jpg)

Gọi là thác nước vì giống như nước đổ xuống thác, bạn chỉ đi được một chiều. Nếu bạn đang làm phần mỹ thuật hoàn thiện cho game và chợt nhận ra một luật chơi cần đổi, thì đành chịu: phương pháp này không có đường quay lại bước thiết kế một khi bạn đã qua bước đó.

Đến một lúc, có người nhận ra rằng ít nhất nên có *lựa chọn* quay lại sửa những gì ở các bước trước, và tạo ra cách làm đôi khi được gọi là phương pháp **theo vòng lặp**. Giống như thác nước, đầu tiên bạn thiết kế game, rồi triển khai, rồi kiểm tra xem nó có chạy không. Nhưng sau đó bạn thêm một bước đánh giá game. Hãy chơi nó, xác định điều gì hay và điều gì cần đổi. Rồi quyết định: bạn đã xong chưa, hay nên quay lại bước thiết kế và sửa vài chỗ? Nếu thấy game đã đủ tốt, vậy là xong. Nhưng nếu bạn nhận ra những chỗ cần đổi, bạn quay lại bước thiết kế, tìm cách giải quyết các vấn đề đã thấy, triển khai thay đổi, rồi đánh giá lại. Cứ làm như vậy cho đến khi game sẵn sàng.

![Sơ đồ phương pháp theo vòng lặp](img/iterative.jpg)

Nếu nghe quen, đó là vì quy trình này ít nhiều chính là [phương pháp khoa học](http://en.wikipedia.org/wiki/Scientific_method):

- Quan sát. (“Kinh nghiệm chơi và làm game cho tôi thấy một số kiểu cơ chế mang lại niềm vui.”)

- Đặt giả thuyết. (“Tôi nghĩ bộ luật cụ thể mà mình đang viết sẽ tạo ra một game vui.”)

- Thiết kế thí nghiệm để chứng minh hoặc bác bỏ giả thuyết. (“Hãy tổ chức một buổi playtest game này để xem nó có vui không.”)

- Tiến hành thí nghiệm. (“Chơi thôi!”)

- Diễn giải kết quả thí nghiệm, rút ra một loạt quan sát mới. Quay lại bước đầu tiên.

Với game phi kỹ thuật số (game thẻ bài và board game), quy trình này chạy tốt vì làm được nhanh. Với video game, vẫn còn một vấn đề: khâu triển khai (tức lập trình và gỡ lỗi) tốn kém và mất nhiều thời gian. Nếu bạn mất 18 tháng để lập trình game lần đầu mà tổng thời gian chỉ có hai năm, bạn sẽ không còn nhiều thời gian để playtest và chỉnh sửa game.

Nhìn chung, **bạn lặp càng nhiều lần, game cuối cùng của bạn càng hay.**

Vì vậy, quy trình thiết kế game nào cũng nên lặp (tức đi trọn một chu kỳ thiết kế, triển khai và đánh giá) càng nhiều lần càng tốt, và bất cứ điều gì giúp bạn lặp nhanh hơn thường sẽ cho ra một game hay hơn ở cuối cùng. Bởi thế, nhà thiết kế video game thường làm bản mẫu trên giấy trước, và chỉ kéo lập trình viên vào khi đã tự tin rằng các luật chơi cốt lõi thật sự vui. Chúng ta gọi đây là **làm mẫu nhanh**.

![Sơ đồ lặp kết hợp làm mẫu nhanh](img/iterativerapidprototyping1.jpg)

### Lặp và rủi ro

Làm game có nhiều loại rủi ro. Có **rủi ro thiết kế**: game không vui và người ta không thích. Có **rủi ro triển khai**: đội phát triển hoàn toàn không làm nổi game, dù luật chơi rất chắc. Có **rủi ro thị trường**: game tuyệt vời nhưng rốt cuộc chẳng ai mua. Và còn nữa.

Mục đích của việc lặp là giảm rủi ro thiết kế. Bạn lặp càng nhiều, bạn càng chắc chắn rằng luật chơi của mình thực sự hiệu quả.

Tất cả quy về một điểm quan trọng: rủi ro thiết kế của game càng lớn (tức là luật chơi của bạn chưa được thử và chưa được chứng minh), bạn càng cần lặp. Phương pháp theo vòng lặp không quá cần thiết với những game mà cơ chế phần lớn vay từ một game thành công khác; phần tiếp theo và bản mở rộng của các game ăn khách là ví dụ cho những trường hợp mà mô hình thác nước có thể vẫn chạy tốt.

Dù vậy, hầu hết nhà thiết kế game đều mong làm ra những game mới mẻ, sáng tạo và đột phá.

### Vì sao khoá học này làm game phi kỹ thuật số…

Một số bạn vốn thích làm board game hơn, nên không quan tâm video game được làm thế nào. Nhưng những bạn rất muốn làm video game có thể đã tự hỏi vì sao khoá học này lại dành nhiều thời gian làm board game và game thẻ bài đến vậy. Giờ thì bạn đã biết: vì lặp với bìa giấy nhanh hơn và rẻ hơn. Hãy nhớ lại hôm thứ Hai: bạn có thể làm một board game trong 15 phút. Lập trình game đó sẽ lâu hơn đáng kể. Khi có thể, hãy làm bản mẫu trên giấy trước, vì một bản mẫu giấy 15 phút cùng một buổi playtest một tiếng có thể giúp bạn tiết kiệm hàng tháng lập trình.

Ở phần sau của khoá học, chúng ta sẽ bàn chi tiết các phương pháp làm bản mẫu giấy, cho cả board game truyền thống lẫn nhiều thể loại video game.

Còn một lý do nữa khiến mùa hè này chúng ta tập trung chủ yếu vào game phi kỹ thuật số, đặc biệt là board game và game thẻ bài. Đây là khoá học về **thiết kế hệ thống**, tức là tạo ra luật chơi của game. Trong board game, luật chơi được phơi ra hoàn toàn. Đúng là có thể có vài thành phần vật lý, nhưng trải nghiệm chơi gần như được quyết định hoàn toàn bởi luật chơi và tương tác giữa người chơi. Nếu luật chơi không hấp dẫn, game sẽ không vui, vì vậy làm việc với chất liệu này tạo ra một mối liên hệ rõ ràng giữa luật chơi và trải nghiệm của người chơi.

Với video game thì không hẳn như vậy. Nhiều video game có công nghệ ấn tượng (như engine vật lý chân thực), hình ảnh và âm thanh bắt mắt, và những thứ đó có thể che đi việc lối chơi đã nhàm. Video game cũng mất nhiều thời gian làm hơn hẳn (do lập trình và tạo tài nguyên hình ảnh, âm thanh), nên không thực tế cho một khoá học mười tuần.

Mối liên hệ giữa luật chơi và trải nghiệm của người chơi cũng bị mờ đi trong game nhập vai trên bàn (tabletop RPG). Tôi biết nhiều bạn nói rằng mình quan tâm chủ yếu tới thiết kế RPG, nên điều này có thể nghe lạ. Tuy vậy, hãy nhớ rằng về bản chất, một game RPG là hoạt động cùng nhau kể chuyện (với một hệ thống luật đặt ra giới hạn cho những gì có thể và không thể xảy ra). Vì thế, một hệ thống tuyệt vời có thể bị phá hỏng bởi những người chơi kể chuyện và ứng biến kém, còn một hệ thống yếu có thể được cứu bởi những người chơi khéo. Do đó, chúng ta sẽ tránh các thể loại game này, ít nhất là ở giai đoạn đầu.

### Thử làm ngay

Hãy lấy game 15 phút bạn làm ở buổi trước ra chơi, nếu bạn chưa chơi. Trong lúc chơi, hãy tự hỏi: game này vui hơn hay kém vui hơn những game đã phát hành mà bạn yêu thích? Vì sao? Bạn có thể đổi gì trong game của mình để nó hay hơn? Bạn không cần chơi hết ván, chỉ cần chơi đủ lâu để nắm được cảm giác chung khi chơi.

Sau đó, chơi xong một lần, hãy thay đổi ít nhất một điều. Có thể bạn sẽ đổi luật di chuyển, hoặc thêm một cách để người chơi tương tác với nhau. Có thể bạn sẽ đổi vài ô trên bàn chơi. Dù bạn làm gì, vì lý do gì, hãy thay đổi rồi chơi lại. Ghi lại những khác biệt. Thay đổi đó làm game hay hơn hay tệ đi? Một thay đổi này có khiến bạn nghĩ ra thêm những thay đổi khác không? Nếu game tệ đi, bạn sẽ chỉ đổi luật về như cũ, hay đổi tiếp theo một cách khác?

Ở phần sau của khoá học, chúng ta sẽ xem xét kỹ quy trình playtest. Còn bây giờ, tôi chỉ muốn mọi người vượt qua nỗi sợ: “nhỡ tôi chơi game của mình và thấy nó dở tệ thì sao?” Với game bạn thiết kế hôm thứ Hai, khả năng rất cao là nó *đúng là* dở tệ (nghiêm túc đấy, bạn có mong làm ra *Gears of War* tiếp theo trong 15 phút không?). Điều đó hoàn toàn không biến bạn thành “nhà thiết kế tồi”, nhưng nó cho bạn thấy rõ: bạn càng bỏ nhiều thời gian vào một game và càng lặp nhiều vòng, game càng hay lên.

### Bài học rút ra

Điều quan trọng nhất của buổi hôm nay là bạn càng lặp trên một game nhiều lần, game càng hay. Nhà thiết kế giỏi không thiết kế ra game hay. Họ thường thiết kế ra những game *rất dở*, rồi lặp đi lặp lại cho đến khi game *trở nên* hay.

Điều này dẫn tới hai hệ quả:

- Bạn muốn có một bản mẫu *chơi được* của game càng sớm càng tốt trong quá trình phát triển. Bạn playtest ý tưởng càng sớm, bạn càng có nhiều thời gian để sửa.

- Với cùng một lượng thời gian, một game ngắn và đơn giản sẽ cho trải nghiệm tốt hơn một game dài và phức tạp. Một game mất mười tiếng để chơi hết sẽ cho bạn ít vòng lặp hơn nhiều so với một game chơi xong trong năm phút. Hãy nhớ điều này khi chúng ta bắt đầu Dự án thiết kế ở phần sau của khoá học.

### Bài chơi về nhà

Trước thứ Hai tuần sau, hãy đọc những bài sau. Tôi sẽ nhắc tới chúng trong bài thứ Hai, khi chúng ta nói về các yếu tố hình thức của game:

- *Challenges for Game Designers*, Chương 2 (Atoms). Chương này là cầu nối giữa thứ Hai tuần trước, khi chúng ta nói về hệ từ vựng phê bình, và thứ Hai tuần sau, khi chúng ta bắt đầu bóc tách khái niệm “game” thành các bộ phận cấu thành.

- *[Formal Abstract Design Tools](http://www.gamasutra.com/features/19990716/design_tools_01.htm)*, của Doug Church. Bài viết này phát triển tiếp từ *I Have No Words* của Costikyan, đưa thêm một số công cụ để chúng ta phân tích và thiết kế game. Dù tác giả dùng nhiều ví dụ từ video game, hãy nghĩ xem các khái niệm cốt lõi trong bài có thể áp dụng cho những loại game khác như thế nào.



# Level 3: Các yếu tố hình thức của game

<p class="src">Nguyên tác: *Game Design Concepts*, Level 3: Formal Elements of Games, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/06/level-3-formal-elements-of-games/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Hôm nay là buổi cuối cùng chúng ta tiếp tục xây dựng vốn từ vựng phê bình để bàn luận về game; thứ Năm này chúng ta sẽ đi thẳng vào quy trình thiết kế game. Hôm nay tôi muốn đặt nốt những mảnh ghép cuối cùng: chúng ta cần một cách để mổ xẻ và phân tích một game bằng cách thảo luận về các bộ phận cấu thành của nó và cách chúng ăn khớp với nhau. Điều này có thể hữu ích khi bàn luận về game của người khác (chẳng hạn, sẽ thật tuyệt nếu nhiều bài đánh giá game chuyên nghiệp hơn có thể làm được điều này một cách bài bản), nhưng nó cũng hữu ích khi thiết kế game của chính chúng ta. Xét cho cùng, làm sao bạn có thể thiết kế một game nếu bạn không biết tất cả các bộ phận khác nhau khớp với nhau như thế nào?

### Thông báo khoá học

Như thường lệ, có một vài điều tôi muốn thông báo và làm rõ:

- Tôi vui mừng thông báo rằng [wiki của khoá học](http://gamedesignconcepts.pbworks.com/) hiện đã mở công khai (quyền chỉ đọc). Wiki này gần như được vận hành hoàn toàn bởi các học viên đã đăng ký khoá học. Bên cạnh những nội dung khác, các bài đăng blog ở đây đã được dịch sang năm ngôn ngữ khác nhau. Tôi thực sự ấn tượng và trân trọng mức độ tham gia sôi nổi đang diễn ra ở đó, và khuyến khích những độc giả ghé ngang qua hãy vào xem thử.

- Tôi nhận thấy có một chút nhầm lẫn về việc này nên muốn làm rõ: đối với các bài đọc trong cuốn *Challenges*, bạn không nhất thiết phải làm hết tất cả các thử thách ở cuối chương. Bạn hoàn toàn có thể làm nếu muốn, nhưng hầu hết các chương đều có năm thử thách dài và mười thử thách ngắn, và tôi cho rằng đó là một khối lượng công việc quá sức đối với một lớp học có nhịp độ như thế này. Xin nhắc lại, **bạn không phải làm tất cả các thử thách** (trừ những chỗ được ghi chú rõ ràng trên blog này).

### Một ghi chú về bài đọc hôm nay

Một trong những bài đọc cho hôm nay là *Formal Abstract Design Tools* của Doug Church. Tôi muốn đề cập đến một vài điều về bài này. Đầu tiên, ông nhắc đến ba khía cạnh của game rất đáng để chúng ta bỏ vào hộp công cụ thiết kế của mình:

- **Chủ đích của người chơi (Player intention)** được định nghĩa là khả năng của người chơi trong việc tự vạch ra và thực hiện các kế hoạch cũng như mục tiêu của riêng họ. Chúng ta sẽ quay lại vấn đề này sau trong khoá học, nhưng hiện tại hãy cứ nhận thức rằng trong nhiều game, việc cho phép người chơi hình thành một kế hoạch hành động có thể rất quan trọng.

- **Hệ quả có thể nhận biết (Perceivable consequence)** được định nghĩa trong bài đọc là phản ứng rõ ràng của game trước hành động của người chơi. Sự rõ ràng ở đây rất quan trọng: nếu game phản ứng nhưng bạn không biết trạng thái game đã thay đổi ra sao, bạn sẽ gặp khó khăn trong việc liên kết hành động của mình với hệ quả của những hành động đó. Tôi xin lưu ý thêm rằng "hệ quả có thể nhận biết" thường được biết đến với một cái tên phổ biến hơn: **phản hồi (feedback)**.

- **Cốt truyện (Story)** là mạch tự sự của game. Lưu ý rằng một game có thể chứa hai loại cốt truyện khác nhau: cốt truyện "được cài cắm" (do nhà thiết kế game tạo ra) và cốt truyện "tự nảy sinh" (do người chơi tạo ra). Cốt truyện tự nảy sinh xảy ra, ví dụ, khi bạn kể cho bạn bè nghe về một ván game bạn vừa chơi và những gì đã diễn ra với bạn trong lúc chơi: "Tôi đã chiếm được toàn bộ châu Phi, nhưng tôi cứ không tài nào ngăn được người chơi phe Xanh tiến vào Zaire." Cốt truyện được cài cắm là thứ chúng ta thường nghĩ đến như "lời kể chuyện" của game: "Bạn vào vai một hiệp sĩ dũng cảm dấn thân vào lâu đài của một gã phù thuỷ độc ác." Luận điểm của Doug là cốt truyện *được cài cắm* cạnh tranh trực tiếp với chủ đích và hệ quả — nghĩa là, game càng đi theo "đường ray" định sẵn bao nhiêu, người chơi càng ít có khả năng tác động đến kết cục bấy nhiêu. Khi Costikyan nói trong bài "I Have No Words" rằng game không phải là những câu chuyện, Doug đã đưa ra một cách diễn đạt mà tôi nghĩ là hay hơn để nói lên điều Costikyan muốn truyền tải.

Đây là một ví dụ cho thấy tại sao chủ đích của người chơi và hệ quả có thể nhận biết lại quan trọng. Hãy xem xét tình huống này: bạn đang chơi một game bắn súng góc nhìn thứ nhất. Bạn bước tới một bức tường có gắn một cái công tắc. Bạn gạt công tắc. Chẳng có gì xảy ra cả. À, thực ra là *có* chuyện gì đó đã xảy ra, nhưng game không cho bạn bất kỳ dấu hiệu nào về việc *chuyện gì* đã xảy ra. Có thể một cánh cửa ở đâu đó trong màn chơi đã mở ra. Có thể bạn vừa thả một bầy quái vật vào khu vực này, và bạn sẽ đụng độ chúng ngay khi bước ra khỏi căn phòng hiện tại. Có thể có một chuỗi các công tắc, và tất cả chúng phải nằm ở *đúng chính xác tổ hợp* bật và tắt (hoặc phải được kích hoạt theo đúng thứ tự) để mở ra lối đi tới cửa thoát của màn chơi. Nhưng bạn không có cách nào để biết được, và thế là bạn cảm thấy bực bội vì giờ đây mình phải lục soát kỹ lưỡng mọi ngóc ngách đã đi qua... chỉ để xem cái công tắc đó có làm được tích sự gì không.

Làm thế nào để bạn khắc phục điều này? Hãy thêm phản hồi tốt hơn. Một cách là cung cấp bản đồ cho người chơi, và hiển thị cho họ một vị trí trên bản đồ khi công tắc được gạt. Hoặc, chiếu một đoạn phim cắt cảnh ngắn cho thấy một cánh cửa đang mở ra ở đâu đó. Tôi chắc rằng bạn cũng có thể nghĩ ra những phương pháp khác nữa.

Ở một khía cạnh khác, Doug cũng đính kèm một ghi chú thú vị ở cuối bài viết về việc ông coi trọng việc thử nghiệm beta như thế nào, và một nửa số độc giả của ông thấy hai trang đầu hơi chậm, nên hãy bắt đầu từ trang 3 nếu bạn thuộc nửa đó. Đây chính là một ví dụ về sự **lặp** trong quá trình thiết kế bài tiểu luận này, đúng theo kiểu mà chúng ta đã nói tới.

Giờ thì, tôi chắc chắn ghi chú này có phần nói đùa, nhưng hãy cứ tạm coi nó là thật. Có một vấn đề nhỏ với cách sửa này: bạn không hề nhìn thấy dòng ghi chú đó cho đến khi bạn đã đọc hết từ đầu đến cuối bài viết, và lúc đó thì đã quá muộn để làm gì rồi. Nếu Doug thực hiện lặp trên thiết kế của mình lần thứ hai, bạn sẽ gợi ý ông ấy làm gì? (Tôi từng nghe rất nhiều gợi ý hay từ các sinh viên của mình trước đây.)

### Các phẩm chất của game

Trong phần bình luận của blog này, có người đã chỉ ra rất đúng rằng vào ngày đầu tiên của khoá học, tôi đã tự mâu thuẫn với chính mình: tôi khăng khăng rằng vốn từ vựng phê bình rất quan trọng, rồi sau đó tôi lại nói rằng việc định nghĩa hoàn chỉnh từ "game" là điều bất khả thi. Hãy cùng hoá giải nghịch lý bề ngoài này.

Hãy nhìn lướt qua các định nghĩa được liệt kê vào [ngày đầu tiên](https://gamedesignconcepts.wordpress.com/2009/06/29/level-1-overview-what-is-a-game/). Tách riêng tất cả các phẩm chất được liệt kê từ mỗi định nghĩa có thể áp dụng cho game. Chúng ta thấy một số chủ đề lặp đi lặp lại: game có luật chơi, xung đột, mục tiêu, việc ra quyết định và một kết cục bất định. Game là những hoạt động, chúng mang tính nhân tạo / an toàn / nằm ngoài đời sống thường nhật, chúng mang tính tự nguyện, chúng chứa đựng các yếu tố giả tưởng / đại diện / mô phỏng, chúng không tối ưu về mặt hiệu suất, chúng là nghệ thuật, và chúng là những hệ thống khép kín. Hãy nghĩ một chút xem còn những điều gì khác phổ biến ở tất cả (hoặc hầu hết) các game. Điều này cung cấp một điểm khởi đầu để chúng ta nhận diện các yếu tố riêng lẻ của game.

Tôi gọi đây là "các yếu tố hình thức", một lần nữa, không phải vì chúng có liên quan gì đến việc mặc vest thắt cà vạt, mà bởi vì chúng mang tính "hình thức" theo nghĩa toán học và khoa học: thứ có thể được định nghĩa một cách tường minh. Cuốn *Challenges* gọi chúng là "các nguyên tử" — theo nghĩa đây là những phần nhỏ nhất của một game có thể được cô lập và nghiên cứu riêng lẻ.

### Các yếu tố nguyên tử của game là gì?

Điều này tuỳ thuộc vào người bạn hỏi. Tôi đã thấy một vài hệ thống phân loại khác nhau. Giống như định nghĩa về "game", không có hệ thống nào là hoàn hảo, nhưng bằng cách xem xét tất cả chúng, chúng ta có thể thấy một số chủ đề nổi bật giúp soi rọi những thứ mà chúng ta cần tạo ra với tư cách là nhà thiết kế game nếu muốn làm ra game.

Dưới đây là một số bộ phận của game, và một vài điều mà các nhà thiết kế game có thể cân nhắc khi xem xét những nguyên tử này.

### Người chơi

Game hỗ trợ bao nhiêu người chơi? Nó bắt buộc phải là một con số chính xác (chỉ 4 người chơi), hay là một con số thay đổi được (từ 2 đến 5 người chơi)? Người chơi có thể tham gia hoặc rời đi giữa chừng không? Điều này ảnh hưởng thế nào đến quá trình chơi?

Mối quan hệ giữa những người chơi là gì: chia theo đội, hay cá nhân? Các đội có thể không đều người không? Dưới đây là một số cấu trúc người chơi ví dụ; đây hoàn toàn chưa phải là danh sách đầy đủ:

- Chơi đơn (1 người chơi đấu với hệ thống game). Ví dụ bao gồm game bài *Klondike* (đôi khi chỉ được gọi là "Solitaire") và video game *Minesweeper*.

- Đối kháng trực diện (1 người chơi đấu với 1 người chơi). Cờ vua và cờ vây là những ví dụ kinh điển.

- "PvE" (nhiều người chơi đấu với hệ thống game). Cấu trúc này phổ biến trong các game MMO như *World of Warcraft*. Một số board game thuần tuý hợp tác cũng tồn tại, chẳng hạn như *Lord of the Rings* của Knizia, *Arkham Horror* và *Pandemic*.

- Một chọi nhiều (1 người chơi đấu với nhiều người chơi). Board game *Scotland Yard* là một ví dụ tuyệt vời cho cấu trúc này; nó đặt một người chơi đơn lẻ vào vai Mr. X đối đầu với một đội các thám tử.

- Hỗn chiến tự do (1 người chơi đấu với 1 người chơi đấu với 1 người chơi đấu với...). Có lẽ đây là cấu trúc người chơi phổ biến nhất cho các game nhiều người chơi, có thể bắt gặp ở khắp mọi nơi, từ board game như *Monopoly* cho đến chế độ chơi "multiplayer deathmatch" trong hầu hết các video game bắn súng góc nhìn thứ nhất.

- Các cá nhân riêng lẻ đấu với hệ thống (1 người chơi đấu với một loạt người chơi khác). Game sòng bạc *Blackjack* là một ví dụ, nơi "Nhà cái" chơi như một người chơi đơn lẻ đấu với vài người chơi khác, nhưng những người chơi khác đó không ảnh hưởng nhiều đến nhau và cũng không thực sự giúp đỡ, cản trở hay đối đầu lẫn nhau.

- Thi đấu theo đội (nhiều người chơi đấu với nhiều người chơi [đấu với nhiều người chơi...]). Đây cũng là một cấu trúc phổ biến, xuất hiện trong hầu hết các môn thể thao đồng đội, các game bài như *Bridge* và *Spades*, các game trực tuyến theo đội như chế độ "Cướp cờ" (Capture the Flag) trong các game bắn súng góc nhìn thứ nhất, và vô số game khác.

- Thú săn mồi - Con mồi. Người chơi tạo thành một vòng tròn (thực tế hoặc ảo). Mục tiêu của mỗi người là tấn công người chơi bên trái mình, và tự vệ trước người chơi bên phải mình. Game sinh viên *Assassination* và game thẻ bài giao đấu *Vampire: the Eternal Struggle* đều sử dụng cấu trúc này.

- Ngôi sao năm cánh. Lần đầu tiên tôi thấy cấu trúc này là trong một biến thể năm người chơi của *Magic: the Gathering*. Mục tiêu là loại bỏ cả hai người chơi *không* ngồi ngay sát hai bên cạnh bạn.

### Mục tiêu

Mục đích của game là gì? Người chơi đang cố gắng làm gì? Đây thường là một trong những câu hỏi đầu tiên bạn có thể tự đặt ra khi thiết kế một game, nếu bạn đang bế tắc và không biết bắt đầu từ đâu. Một khi bạn đã biết mục tiêu, nhiều yếu tố hình thức khác dường như sẽ tự định hình cho bạn. Một số mục tiêu phổ biến (một lần nữa, đây không phải là danh sách đầy đủ):

- Bắt giữ/tiêu diệt. Loại bỏ toàn bộ quân của đối phương khỏi game. Cờ vua và *Stratego* là những ví dụ nổi tiếng nơi bạn phải tiêu diệt lực lượng đối địch để giành chiến thắng.

- Kiểm soát lãnh thổ. Trọng tâm không nhất thiết là tiêu diệt đối phương, mà là kiểm soát những khu vực nhất định trên bàn cờ. *RISK* và *Diplomacy* là các ví dụ.

- Thu thập. Game bài *Rummy* và các biến thể của nó xoay quanh việc thu thập các bộ bài để thắng. *Bohnanza* xoay quanh việc thu thập các bộ đậu. Nhiều video game đi cảnh (như loạt game *Spyro*) có những màn chơi mà bạn phải thu thập một số lượng vật phẩm nhất định nằm rải rác khắp màn.

- Giải đố. Board game *Clue* (hoặc *Cluedo*, tuỳ thuộc vào nơi bạn sống) là một ví dụ về game có mục tiêu là giải một câu đố. Những ví dụ ít được biết đến hơn (nhưng thú vị hơn) là *Castle of Magic* và *Sleuth*.

- Rượt đuổi/đua/trốn thoát. Nói chung là bất cứ thứ gì mà bạn đang chạy về phía hoặc chạy trốn khỏi một thứ gì đó; trò chơi sân trường *Tag* và video game *Super Mario Bros.* là những ví dụ.

- Sắp xếp không gian. Một số game lấy việc định vị các yếu tố làm mục tiêu, bao gồm các game phi kỹ thuật số như *Tic-Tac-Toe* và *Pente* cùng video game *Tetris*.

- Xây dựng. Trái ngược với "tiêu diệt" — mục tiêu của bạn là phát triển nhân vật của mình hoặc xây dựng tài nguyên đến một mức độ nhất định. *The Sims* mang đậm yếu tố này; board game *Settlers of Catan* cũng là một ví dụ.

- Phủ định một mục tiêu khác. Một số game kết thúc khi một người chơi thực hiện một hành động bị cấm bởi luật chơi, và người chơi đó thua cuộc. Ví dụ là các game khéo léo vận động thể chất như *Twister* và *Jenga*.

### Luật chơi (cơ chế)

Như đã đề cập tuần trước, có ba nhóm luật chơi: thiết lập (những việc bạn làm một lần vào đầu game), diễn tiến cuộc chơi (những gì xảy ra trong suốt quá trình chơi), và phân định kết quả (những điều kiện nào khiến game kết thúc, và kết cục được xác định như thế nào dựa trên trạng thái game).

Một số luật chơi mang tính tự động: chúng được kích hoạt tại một thời điểm nhất định trong game mà không cần lựa chọn hay tương tác của người chơi ("Rút một lá bài khi bắt đầu lượt của bạn" hoặc "Đồng hồ đếm ngược điểm thưởng giảm 100 điểm mỗi giây"). Các luật chơi khác định nghĩa những lựa chọn hoặc hành động mà người chơi có thể thực hiện trong game, và tác động của những hành động đó lên trạng thái game.

Hãy đào sâu hơn một chút. Cuốn *Rules of Play* của Salen & Zimmerman phân loại ba kiểu luật chơi, mà họ gọi là luật vận hành (operational), luật cấu thành (constituative) và luật ngầm hiểu (implied) (đây không phải là các thuật ngữ tiêu chuẩn trong ngành, nên trong trường hợp này các khái niệm quan trọng hơn bản thân thuật ngữ). Để minh hoạ, hãy xem xét luật chơi của *Tic-Tac-Toe*:

- Người chơi: 2

- Thiết lập: Vẽ một lưới 3×3. Chọn một người chơi đi trước với ký hiệu X. Đối thủ của họ được chỉ định là O.

- Diễn tiến cuộc chơi: Đến lượt của bạn, hãy đánh dấu ký hiệu của mình vào một ô trống. Lượt chơi sau đó chuyển sang đối thủ của bạn.

- Phân định kết quả: Nếu bạn tạo được một hàng 3 ký hiệu của mình (theo chiều ngang, dọc hoặc chéo), bạn thắng. Nếu bàn cờ đã kín ô mà không có người thắng, ván đấu hoà.

Đây là những gì cuốn *Rules of Play* gọi là luật "vận hành". Hãy nghĩ một chút: đây có phải là những luật duy nhất của game này không?

Thoạt nhìn thì có vẻ đúng là vậy. Nhưng điều gì sẽ xảy ra nếu tôi đang thua và nhất quyết từ chối đi tiếp lượt của mình? Luật chơi không hề quy định rõ ràng giới hạn thời gian, vì vậy tôi có thể "câu giờ" vô thời hạn để tránh bị thua mà vẫn đang hoạt động đúng trong khuôn khổ "luật chơi" như cách chúng thường được phát biểu. Tuy nhiên, trong thực tế chơi, một giới hạn thời gian hợp lý luôn được ngầm hiểu. Đây không phải là một phần của luật hình thức (luật vận hành) của game, nhưng nó vẫn là một phần của thứ mà *Rules of Play* gọi là luật "ngầm hiểu". Điểm mấu chốt ở đây là luôn tồn tại một dạng khế ước xã hội bất thành văn mà người chơi ngầm thoả thuận với nhau khi tham gia một game, và những điều này được tự hiểu ngay cả khi không được nói ra.

Ngay cả bên trong luật hình thức cũng có hai tầng lớp. Bàn cờ 3×3 và các ký hiệu "X" và "O" là đặc trưng cho "hương vị" của game này, nhưng bạn hoàn toàn có thể lột bỏ chúng đi. Bằng cách tái cấu trúc các ô vuông thành các con số từ 1 đến 9 và biến việc sắp xếp không gian thành một tính chất toán học, bạn có thể tạo ra game *Three-to-Fifteen*. Trong khi *Tic-Tac-Toe* và *Three-to-Fifteen* có cách triển khai và diện mạo khác nhau, các quy tắc trừu tượng cốt lõi bên dưới lại giống hệt nhau. Chúng ta thường không suy nghĩ theo những khái niệm trừu tượng này khi nghĩ về "luật chơi", nhưng chúng vẫn luôn tồn tại ở đó, ngay bên dưới bề mặt. *Rules of Play* gọi đây là luật "cấu thành".

Việc phân biệt giữa ba loại luật chơi này có hữu ích không? Tôi nghĩ việc nhận thức được chúng là rất quan trọng vì hai lý do:

- Sự phân biệt giữa luật "vận hành" và luật "cấu thành" giúp chúng ta hiểu tại sao một game lại vui khi đặt trong mối tương quan với các game khác. Game arcade kinh điển *Gauntlet* có lối chơi cực kỳ giống với game bắn súng góc nhìn thứ nhất *DOOM*; khác biệt lớn nhất chỉ nằm ở vị trí đặt góc quay camera. Đối với những bạn chơi board game hiện đại, một nhận định tương tự là *Puerto Rico* cực kỳ giống với *Race for the Galaxy*. Sự tương đồng này có thể không hiện rõ ngay lập tức vì hai game trông quá khác nhau trên bề mặt, trừ khi bạn tư duy dưới góc độ trạng thái game và luật chơi.

- Nhiều game bắn súng góc nhìn thứ nhất có quy tắc là khi một người chơi bị hạ gục, họ sẽ xuất hiện trở lại ("respawn") tại một vị trí cố định đã biết trước. Một người chơi khác có thể đứng gần vị trí đó và hạ gục bất kỳ ai vừa hồi sinh trước khi họ kịp có cơ hội phản ứng. Hành động này được gọi là "spawn-camping" và có thể gây cực kỳ ức chế cho người phải hứng chịu nó. Liệu spawn-camping có phải là một phần của game không (vì nó được luật chơi cho phép)? Đó là chiến thuật giỏi, hay là gian lận? Điều này tuỳ thuộc vào người bạn hỏi, vì nó nằm trong phần luật "ngầm hiểu" của game. Khi hai người chơi vận hành dưới những luật ngầm hiểu khác nhau, sớm muộn gì bạn cũng sẽ thấy một người buộc tội người kia gian lận (hoặc chỉ đơn giản là "chơi bẩn") trong khi người kia sẽ tự vệ và nói rằng họ đang chơi đúng luật, và chẳng có lý do gì họ phải tự làm khó mình khi đang chơi để giành chiến thắng. Bài học ở đây là nhà thiết kế game cần phải định nghĩa càng nhiều quy tắc dạng này càng tốt, để tránh những tranh cãi về luật trong lúc chơi.

### Tài nguyên và quản lý tài nguyên

"Tài nguyên" là một phạm trù rộng, và tôi dùng nó để chỉ mọi thứ nằm dưới quyền kiểm soát của một người chơi đơn lẻ. Rõ ràng điều này bao gồm các tài nguyên tường minh (Gỗ và Lúa mì trong *Settlers of Catan*, máu, năng lượng và tiền tệ trong *World of Warcraft*), nhưng nó cũng có thể bao gồm những thứ khác dưới quyền kiểm soát của người chơi:

- Lãnh thổ trong *RISK*

- Số lượng câu hỏi còn lại trong *Twenty Questions*

- Các vật phẩm có thể nhặt được trong video game (vũ khí, vật phẩm tăng sức mạnh)

- Thời gian (có thể là thời gian trong game, thời gian thực, hoặc cả hai)

- Thông tin đã biết (như những nghi phạm mà bạn đã loại trừ được trong *Clue*)

Người chơi kiểm soát những loại tài nguyên nào? Những tài nguyên này được thao tác và vận dụng ra sao trong quá trình chơi? Đây là điều mà nhà thiết kế game phải định nghĩa một cách rõ ràng.

### Trạng thái game

Một số thứ "giống như tài nguyên" không thuộc sở hữu của riêng một người chơi nào, nhưng vẫn là một phần của game: các bất động sản chưa có chủ trong *Monopoly*, các lá bài chung trên bàn trong *Texas Hold ‘Em*. Tất cả mọi thứ trong game gộp lại, bao gồm tài nguyên hiện tại của người chơi và mọi thứ khác tạo nên một bức ảnh chụp nhanh của game tại một thời điểm duy nhất được gọi là *trạng thái game*.

Trong board game, việc định nghĩa tường minh trạng thái game không phải lúc nào cũng cần thiết, nhưng đôi khi rất hữu ích để suy ngẫm. Xét cho cùng, luật chơi là gì nếu không phải là phương tiện giúp chuyển hoá game từ trạng thái game này sang trạng thái game khác?

Trong video game, bắt buộc phải có người định nghĩa trạng thái game, bởi vì nó bao gồm toàn bộ dữ liệu mà máy tính phải theo dõi. Thông thường nhiệm vụ này rơi vào tay lập trình viên, nhưng nếu nhà thiết kế game có thể định nghĩa rõ ràng toàn bộ trạng thái game, điều đó có thể hỗ trợ rất lớn cho đội ngũ lập trình trong việc thấu hiểu trò chơi.

### Thông tin

Bao nhiêu phần của trạng thái game được hiển thị cho mỗi người chơi? Việc thay đổi lượng thông tin cung cấp cho người chơi tạo ra tác động mạnh mẽ lên game, ngay cả khi tất cả các yếu tố hình thức khác đều giữ nguyên. Một số ví dụ về cấu trúc thông tin trong game:

- Một số ít game cung cấp thông tin toàn phần, nơi tất cả người chơi đều nhìn thấy toàn bộ trạng thái game vào mọi lúc. Cờ vua và cờ vây là những ví dụ board game kinh điển.

- Game có thể bao gồm một số thông tin mang tính riêng tư đối với từng cá nhân. Hãy nghĩ đến *Poker* và các game bài khác nơi mỗi người chơi cầm một xấp bài trên tay mà chỉ riêng họ mới nhìn thấy.

- Một người chơi có thể nắm giữ thông tin đặc quyền của riêng mình, trong khi những người chơi khác thì không. Điều này phổ biến trong các cấu trúc người chơi một chọi nhiều, như *Scotland Yard*.

- Bản thân game có thể chứa thông tin bị giấu kín đối với tất cả người chơi. Các game như *Clue* và *Sleuth* thực chất đặt điều kiện chiến thắng là việc người chơi khám phá ra thông tin bị giấu kín này.

- Những cấu trúc này có thể được kết hợp với nhau. Nhiều game máy tính "chiến thuật thời gian thực" sử dụng thứ gọi là "sương mù chiến tranh" (fog of war), nơi những khu vực nhất định trên bản đồ bị che khuất đối với bất kỳ người chơi nào không có đơn vị quân nằm trong tầm nhìn. Do đó, một số thông tin bị ẩn khỏi tất cả người chơi. Ngoài ra, người chơi không thể nhìn thấy màn hình của nhau, nên mỗi người chơi đều không biết đối thủ của mình đang có và không có những thông tin gì.

### Trình tự

Người chơi thực hiện hành động theo thứ tự nào? Cuộc chơi trôi chảy từ hành động này sang hành động khác ra sao? Game có thể vận hành rất khác nhau tuỳ thuộc vào cấu trúc lượt chơi được sử dụng:

- Một số game thuần tuý theo lượt: tại bất kỳ thời điểm nào cũng chỉ là "lượt" của một người chơi duy nhất để họ thực hiện hành động. Khi họ xong việc, lượt chuyển sang người khác. Hầu hết các board game kinh điển và game chiến thuật theo lượt đều vận hành theo cách này.

- Các game khác cũng theo lượt, nhưng diễn ra đồng thời (mọi người thực hiện lượt của mình cùng một lúc, thường bằng cách viết ra hành động của họ hoặc úp một lá bài hành động xuống rồi cùng lật ngửa một lượt). Board game *Diplomacy* vận hành như thế này. Ngoài ra còn có một biến thể cờ vua rất thú vị nơi hai người chơi cùng viết ra nước đi của mình một lúc rồi mới phân giải (hai quân cờ cùng tiến vào một ô trong cùng một lượt thì cả hai đều bị bắt) giúp gia tăng sự kịch tính cho ván đấu.

- Một số game khác lại diễn ra theo thời gian thực, nơi các hành động được thực hiện nhanh nhất có thể tuỳ theo tốc độ của người chơi. Hầu hết các video game thiên về hành động đều rơi vào nhóm này, nhưng ngay cả một số game phi kỹ thuật số (chẳng hạn như game bài *Spit* hoặc *Speed*) cũng vận hành theo cách này.

- Còn có nhiều biến thể bổ sung khác. Đối với game theo lượt, người chơi đi theo thứ tự nào? Đi theo chiều kim đồng hồ là cách phổ biến. Đi theo chiều kim đồng hồ rồi bỏ qua người chơi đầu tiên ở vòng kế tiếp (để giảm lợi thế đi trước) là một điều chỉnh thường thấy trong nhiều board game hiện đại. Tôi cũng từng thấy những game mà thứ tự lượt được chọn ngẫu nhiên cho mỗi vòng, hoặc nơi người chơi phải trả bằng các tài nguyên khác trong game để đổi lấy đặc quyền đi trước (hoặc đi sau cùng), hoặc nơi thứ tự lượt được quyết định dựa trên thứ hạng hiện tại của người chơi (người đang dẫn đầu sẽ đi trước hoặc đi sau cùng).

- Các game theo lượt có thể được tinh chỉnh thêm bằng cách bổ sung giới hạn thời gian rõ ràng, hoặc một hình thức áp lực thời gian nào đó.

### Tương tác người chơi

Đây là một khía cạnh thường bị bỏ qua nhưng lại cực kỳ quan trọng của game cần phải cân nhắc. Người chơi tương tác với nhau như thế nào? Họ có thể gây ảnh hưởng lẫn nhau ra sao? Dưới đây là một vài ví dụ về tương tác người chơi:

- Xung đột trực tiếp ("Tôi tấn công bạn")

- Đàm phán ("Nếu bạn hỗ trợ tôi tiến vào Biển Đen, lượt tới tôi sẽ giúp bạn tiến vào Cairo")

- Giao dịch ("Tôi sẽ đưa bạn một Gỗ để đổi lấy Lúa mì của bạn")

- Chia sẻ thông tin ("Lượt trước tôi đã soi ô đó rồi và tôi báo cho bạn biết, nếu bạn bước vào đó thì bẫy sẽ kích hoạt đấy")

### Chủ đề (hoặc tự sự, cốt truyện nền, hoặc bối cảnh)

Những thuật ngữ này thực sự mang các sắc thái ý nghĩa riêng biệt đối với những người viết truyện chuyên nghiệp, nhưng trong phạm vi mục đích của chúng ta, chúng được dùng thay thế cho nhau để chỉ những phần của game hoàn toàn không tác động trực tiếp đến lối chơi.

Nếu nó không ảnh hưởng gì đến lối chơi, tại sao phải bận tâm đến nó làm gì? Có hai lý do chính. Thứ nhất, bối cảnh tạo ra sự kết nối cảm xúc với game. Tôi thấy rất khó để thực sự quan tâm đến những quân tốt trên bàn cờ vua của mình theo cách mà tôi quan tâm đến nhân vật *Dungeons & Dragons* của tôi. Và mặc dù điều này không nhất thiết làm cho game này "hay hơn" game kia, nó giúp người chơi dễ dàng đầu tư cảm xúc vào game hơn.

Lý do còn lại là một chủ đề được lựa chọn khéo léo có thể giúp game dễ học và dễ chơi hơn, bởi vì các luật chơi trở nên hợp lý và dễ hiểu. Luật di chuyển của các quân cờ trong cờ vua không có mối liên hệ nào với chủ đề và do đó người mới học chơi bắt buộc phải học thuộc lòng. Ngược lại, các vai trò trong board game *Puerto Rico* lại có mối liên hệ nhất định với chức năng trong game của chúng: thợ xây giúp bạn xây công trình, thị trưởng chiêu mộ thêm dân thuộc địa, thuyền trưởng chở hàng hoá xuất sang Cựu Thế Giới, v.v. Rất dễ để ghi nhớ hầu hết các hành động trong game có tác dụng gì, bởi vì chúng có sự gắn kết với chủ đề của game.

### Game dưới góc độ hệ thống

Tôi muốn lưu ý với các bạn hai điều về các yếu tố hình thức này.

Thứ nhất, nếu bạn thay đổi dù chỉ một yếu tố hình thức, nó có thể tạo ra một game *rất* khác biệt. Mỗi yếu tố hình thức của một game đều đóng góp một cách sâu sắc vào trải nghiệm của người chơi. Khi thiết kế một game, hãy suy nghĩ kỹ lưỡng về từng yếu tố này, và đảm bảo rằng mỗi yếu tố đều là một lựa chọn có chủ đích.

Thứ hai, hãy lưu ý rằng các yếu tố này có mối liên hệ mật thiết với nhau, và việc thay đổi một yếu tố có thể làm ảnh hưởng đến những yếu tố khác. Luật chơi chi phối những thay đổi trong Trạng thái game. Thông tin đôi khi có thể trở thành một Tài nguyên. Trình tự có thể dẫn đến các kiểu Tương tác người chơi khác nhau. Việc thay đổi số lượng Người chơi có thể ảnh hưởng đến những loại Mục tiêu nào có thể được đặt ra. Và cứ thế.

Chính vì bản chất liên kết chặt chẽ của các bộ phận này, bạn có thể định khung bất kỳ game nào như một **hệ thống**. (Một định nghĩa từ điển của từ "hệ thống" là: sự kết hợp của các sự vật hoặc bộ phận tạo thành một tổng thể phức tạp.)

Trên thực tế, một game duy nhất có thể chứa đựng nhiều hệ thống. *World of Warcraft* có hệ thống chiến đấu, hệ thống nhiệm vụ, hệ thống bang hội, hệ thống trò chuyện, v.v...

Một đặc tính khác của các hệ thống là rất khó để hiểu đầy đủ hoặc dự đoán chúng chỉ bằng cách định nghĩa trên giấy; bạn sẽ có được sự thấu hiểu sâu sắc hơn nhiều khi nhìn thấy hệ thống đó vận hành trong thực tế. Hãy xem xét hệ thống vật lý của chuyển động ném xiên. Tôi có thể đưa cho bạn một phương trình toán học để xác định quỹ đạo của một quả bóng được ném đi, và bạn thậm chí có thể dự đoán hành vi của nó... nhưng toàn bộ mọi thứ sẽ trở nên dễ hiểu hơn rất nhiều nếu bạn nhìn thấy ai đó thực sự ném một quả bóng.

Game cũng giống như vậy. Bạn có thể đọc luật chơi và định nghĩa tất cả các yếu tố hình thức của một game, nhưng để thực sự hiểu một game, bạn cần phải chơi nó. Đây là lý do tại sao hầu hết mọi người không nhận ra ngay điểm tương đồng giữa *Tic-Tac-Toe* và *Three-to-Fifteen* cho đến khi họ thực sự chơi cả hai.

### Phân tích phê bình game

Phân tích phê bình là gì, và tại sao chúng ta phải quan tâm đến nó?

Phân tích phê bình không chỉ đơn thuần là một bài đánh giá (review) game. Chúng ta không quan tâm đến việc game được mấy trên năm sao, hay điểm số từ 0 đến 10, hay việc một game có "vui" hay không (dù từ *đó* có nghĩa là gì đi nữa), hay việc hỗ trợ người tiêu dùng ra quyết định xem có nên mua game hay không.

Phân tích phê bình cũng không chỉ có nghĩa là liệt kê một danh sách những điểm sai sót của game. Từ "phê bình" (critical) trong ngữ cảnh này không có nghĩa là "vạch lá tìm sâu" mà là một cái nhìn thấu đáo và khách quan về game.

Phân tích phê bình rất hữu ích khi thảo luận hoặc so sánh các game. Bạn có thể nói "Tôi thích game bài *Bang!* vì nó vui" nhưng câu nói đó chẳng giúp ích gì cho chúng ta với tư cách là nhà thiết kế game để học hỏi xem *tại sao* nó lại vui. Chúng ta phải nhìn vào các bộ phận của game và cách chúng tương tác với nhau để hiểu mỗi phần liên quan như thế nào đến trải nghiệm chơi.

Phân tích phê bình cũng hữu ích khi xem xét chính những dự án dang dở của chúng ta. Đối với một game mà bạn đang phát triển, làm sao bạn biết nên thêm vào hay lược bỏ thứ gì để làm cho nó hay hơn?

Có nhiều cách để phân tích phê bình một game, nhưng tôi xin đề xuất một quy trình gồm ba bước:

- Mô tả các yếu tố hình thức của game. Đừng vội diễn giải ở bước này, chỉ cần nêu rõ những gì đang hiện hữu.

- Mô tả kết quả của các yếu tố hình thức khi được đưa vào vận hành. Các yếu tố khác nhau tương tác với nhau như thế nào? Nhịp điệu chơi của game ra sao? Nó có hiệu quả không?

- Cố gắng hiểu tại sao nhà thiết kế game lại chọn những yếu tố đó mà không phải những yếu tố khác. Tại sao lại là cấu trúc người chơi cụ thể này, và tại sao lại là bộ tài nguyên kia? Điều gì sẽ xảy ra nếu nhà thiết kế game lựa chọn khác đi?

Một số câu hỏi bạn nên tự đặt ra trong quá trình phân tích phê bình ở các giai đoạn khác nhau:

- Người chơi phải đối mặt với những thử thách nào? Người chơi có thể thực hiện những hành động gì để vượt qua các thử thách đó?

- Người chơi tác động lẫn nhau như thế nào?

- Game có được người chơi cảm nhận là công bằng không? (Lưu ý rằng trên thực tế nó có thể công bằng hoặc *không* công bằng. Cảm nhận và thực tế thường khác nhau.)

- Game có giá trị chơi lại cao không? Có nhiều con đường dẫn đến chiến thắng, các vị trí khởi đầu đa dạng, hay các luật tuỳ chọn khiến trải nghiệm mỗi lần chơi đều khác biệt không?

- Đối tượng khán giả mục tiêu của game là ai? Game có phù hợp với đối tượng đó không?

- "Cốt lõi" của game là gì — một hành động duy nhất mà bạn lặp đi lặp lại đại diện cho phần "vui" chủ đạo?

### Bài học rút ra

Hôm nay chúng ta đã bao quát rất nhiều nội dung. Những ý chính đúc kết mà tôi muốn gửi gắm:

- Game là những hệ thống.

- Việc hiểu một game sẽ dễ dàng hơn nhiều nếu bạn đã trực tiếp chơi nó.

- Phân tích một game đòi hỏi phải xem xét tất cả các bộ phận vận hành của game, tìm ra cách chúng khớp với nhau và cách một trải nghiệm chơi nảy sinh từ chúng.

- Thiết kế một game đòi hỏi việc tạo ra tất cả các bộ phận của game. Nếu bạn chưa định nghĩa các yếu tố hình thức của game theo một cách nào đó, thì bạn chưa thực sự có một game... bạn mới chỉ có hạt mầm của một ý tưởng mà thôi. Điều này hoàn toàn ổn, nhưng để biến nó thành một *game*, bạn bắt buộc phải thiết kế nó.

### Bài chơi về nhà

Có người đã lưu ý với tôi rằng tôi đang dùng từ "bài chơi về nhà" (homeplay) để chỉ các bài đọc, và việc đọc sách thì dù tôi có tô vẽ thế nào đi nữa cũng không phải là chơi. Lời phê bình này hoàn toàn xác đáng; thông thường trong các lớp học trực tiếp trên giảng đường, tôi dùng "bài chơi về nhà" để chỉ các bài tập thực hành thiết kế game thực sự chứ không phải bài đọc, và tôi đã dùng lẫn lộn hai thuật ngữ ở đây. Tôi sẽ cố gắng tránh sự nhầm lẫn này trong tương lai, bởi vì tôi tin rằng việc cố gắng coi học tập như một hoạt động vốn dĩ Không-Vui (thể hiện qua việc phải dùng những từ ngữ hoa mỹ nghe có vẻ vui nhộn để mô tả nó) sẽ gây hại cho sức khoẻ tinh thần lâu dài của tất cả chúng ta. Như chúng ta sẽ thấy khi bước vào lý thuyết dòng chảy (flow theory), thực tế hoàn toàn ngược lại.

Nói vậy để thấy, dưới đây là một hoạt động mà tôi hy vọng các bạn sẽ thấy thú vị. Nó được dựa trên Thử thách 2-5 trong cuốn *Challenges*, với một vài thay đổi nhỏ để giữ cho các bạn luôn nhạy bén.

Cách thức thực hiện như sau. Đầu tiên, hãy chọn mức độ khó dựa trên kinh nghiệm thiết kế game trước đây của bạn. Ai trượt tuyết hẳn sẽ thấy các ký hiệu này quen thuộc:

![Ba ký hiệu độ khó trên đường trượt tuyết: vòng tròn xanh lá (dễ), ô vuông xanh dương (vừa), kim cương đen (khó)](img/skiingsymbols.gif)

Đây là thử thách dành cho bạn:

Hầu hết các game lấy đề tài chiến tranh đều có mục tiêu là kiểm soát lãnh thổ hoặc bắt giữ/tiêu diệt (như đã mô tả ở phần trước). Với thử thách này, bạn sẽ phải bứt phá vượt ra khỏi những ranh giới truyền thống đó. Bạn cần thiết kế một game phi kỹ thuật số bao gồm các điều kiện sau:

![Vòng tròn xanh lá: mức dễ](img/greencircle.gif)

Chủ đề phải liên quan đến **Thế chiến thứ nhất**. Mục tiêu chính của người chơi không được là kiểm soát lãnh thổ, hay bắt giữ/tiêu diệt.

![Ô vuông xanh dương: mức vừa](img/bluesquare.gif)

Bạn không được sử dụng kiểm soát lãnh thổ hay bắt giữ/tiêu diệt làm động lực vận hành của game. Nghĩa là, game của bạn không được phép chứa đựng khái niệm về lãnh thổ hay cái chết dưới bất kỳ hình thức nào.

![Kim cương đen: mức khó](img/blackdiamond.gif)

Giống như yêu cầu trên, đồng thời người chơi không được tham gia vào xung đột trực tiếp, mà chỉ được xung đột gián tiếp.

Tôi đã tạo ba khu vực mới trên [diễn đàn](http://gamedesignconcepts.aceboard.com/) (mỗi khu vực cho một mức độ khó). Hãy đăng luật chơi của bạn vào diễn đàn tương ứng trước **12 giờ trưa thứ Năm, ngày 9 tháng 7 (giờ GMT)**. Khuyến khích các bạn đăng bài sớm hơn nếu có thể.

Sau đó, khi đã đăng bài xong, **hãy đọc ít nhất hai bài đăng khác cùng mức độ khó với bạn** và đưa ra phân tích cũng như góp ý mang tính xây dựng. Nếu bạn đang ở mức độ khó ô vuông xanh dương hoặc kim cương đen (black-diamond), **hãy đọc thêm ít nhất hai bài đăng khác ở mức độ khó ngay dưới bạn** và chia sẻ lợi ích từ kinh nghiệm của bạn cho những người mà bạn có thể hướng dẫn. Hãy cố gắng chọn những bài đăng chưa có phản hồi nào, để ai cũng nhận được ít nhất một vài góp ý. Cũng hãy hoàn thành việc này trước 12 giờ trưa thứ Năm (giờ GMT).

### Một ghi chú về việc nghiên cứu tài liệu...

Lưu ý rằng bạn có thể sẽ phải thực hiện một số nghiên cứu thực tế để hoàn thành dự án này (ngay cả khi chỉ là tra cứu Wikipedia để tìm cảm hứng). Đây là điều rất điển hình trong công việc thiết kế game thực tế. Nhiều người ngoài ngành thường hình dung các nhà thiết kế game là những người suốt ngày chỉ ngồi suy tư bên bàn làm việc, rồi bất chợt đứng bật dậy và tuyên bố: "*Tôi vừa có một Ý Tưởng Vĩ Đại cho một game! Ninja... và súng laser... ngoài vũ trụ! Hãy tiến lên và xây dựng nó đi, hỡi đội quân tay sai lập trình và hoạ sĩ của ta. Giờ ta sẽ ngồi đây cho đến khi nghĩ ra một Ý Tưởng Vĩ Đại khác, trong lúc ngồi thu tiền bản quyền từ năm ý tưởng gần nhất của mình.*" Điều này hoàn toàn không hề gần với thực tế chút nào. Một phần rất lớn của công việc thiết kế nằm ở các chi tiết: định nghĩa luật chơi, chắc chắn rồi, nhưng còn là việc nghiên cứu để đảm bảo rằng các luật chơi đó khớp với các ràng buộc và phù hợp với dự án.

### Một ghi chú về luật sở hữu trí tuệ (IP)...

Đến lúc này, một số bạn có thể đang nghĩ rằng bằng việc đăng game của mình lên diễn đàn, bạn đang đối mặt với rủi ro ai đó sẽ Đánh Cắp Ý Tưởng Vĩ Đại Của Bạn. Làm thế nào bạn có thể tự bảo vệ mình trước mối đe doạ ai đó lấy mất ý tưởng cơ bản của bạn, biến nó thành một game hoàn chỉnh, bán được tiền, và bỏ mặc bạn trắng tay?

Một học viên của khoá học này, Dan Rosenthal, đã nhiệt tình [viết một bài tổng hợp chi tiết những kiến thức cơ bản về luật IP (sở hữu trí tuệ) liên quan đến game](http://gamedesignconcepts.pbworks.com/Legal-Issues-for-Game-Developers). Bài viết thừa nhận là tập trung vào luật pháp Hoa Kỳ, nhưng tư tưởng cốt lõi (rất đáng để nhắc lại ở đây) thì luôn đúng dù bạn đang ở bất kỳ đâu:

*Hãy nhớ rằng, ý tưởng không được bảo hộ bản quyền tác giả, không thể đăng ký nhãn hiệu, không thể giữ làm bí mật thương mại, và việc đăng ký bằng sáng chế thì vừa khó khăn vừa tốn kém đến mức không tưởng. Đằng nào bạn cũng không thể bảo vệ chúng, và bạn cũng không nên cố làm vậy — thay vào đó bạn nên cố gắng nghĩ ra những ý tưởng mới, và bắt tay vào hiện thực hoá những ý tưởng hay. Đừng hoảng hốt khi bạn thấy những sự kiện như Game Jam, hay khoá học này và nghĩ rằng "Ian bảo tôi nên đăng tác phẩm của mình lên diễn đàn thảo luận, nhưng tôi vừa nghĩ ra một Ý Tưởng Vĩ Đại(tm) và tôi không muốn người khác đánh cắp nó." Ý tưởng là thứ nhan nhản trong ngành game, và giá trị ý tưởng của bạn chẳng là gì nếu so với giá trị của việc hiện thực hoá ý tưởng đó, chuyên môn và sự lao động cật lực của bạn trong việc phát triển nó thành một sản phẩm thực sự kiếm ra tiền. Nhưng quan trọng nhất, ngành công nghiệp của chúng ta có tính kết nối ngang rất cao, cực kỳ gắn bó và giàu tinh thần hợp tác. Bạn sẽ thấy mọi người chia sẻ ý tưởng của họ tại GDC, thực hiện các dự án hợp tác giữa các studio, hoặc lấy cảm hứng từ cơ chế của một game này để cải thiện một game khác. Đừng chống lại điều đó. Mọi thứ vận hành theo cách như vậy, và bằng cách đón nhận bầu không khí cởi mở đó, bạn sẽ tiến xa hơn rất nhiều.*



# Level 4: Những giai đoạn đầu của quy trình thiết kế

<p class="src">Nguyên tác: *Game Design Concepts*, Level 4: The Early Stages of the Design Process, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/09/level-4-the-early-stages-of-the-design-process/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Chúng ta đã làm ra một vài game trong khoá học này, nên cũng đã trải qua quy trình sáng tạo ở quy mô nhỏ rồi. Nhưng phần lớn cách thiết kế của chúng ta từ đầu đến giờ đều mang tính chắp vá, ngẫu hứng: đây là một mớ yếu tố, cứ ném chung lại rồi gọi đó là game. Kết quả của kiểu thiết kế này, như dự đoán, sẽ là hên xui may rủi.

Vậy còn với những dự án lớn hơn, nơi mức độ rủi ro và kỳ vọng cao hơn thì sao? Có quy trình nào có thể đi theo để dẫn tới những game *hay hơn* không? Chắc chắn là có quy trình lặp, nhưng chúng ta vẫn chưa đi sâu vào chi tiết của từng bước trong vòng lặp đó (thiết kế, playtest, đánh giá). Chính xác thì bạn nảy ra thiết kế ban đầu bằng cách nào? Đâu là cách playtest hiệu quả nhất? Khi đánh giá một game, bạn cần tìm kiếm điều gì, và làm sao biết được mình phải sửa chỗ nào? Đó chính là những thứ chúng ta sẽ tập trung giải quyết trong phần còn lại của khoá học này.

Hôm nay, chúng ta sẽ xem xét bước đầu tiên của quy trình lặp: thiết kế ban đầu.

### Thông báo khoá học

Chỉ có một vài nhận xét dựa trên phản hồi nhận được từ thử thách đầu tiên trên diễn đàn:

- Khi đề bài yêu cầu thiết kế một game, thứ tôi tìm kiếm là một sản phẩm ở trạng thái mà bạn có thể in luật chơi ra, tạo các thành phần trò chơi, và chơi được ngay. Một số bạn đăng bài về, chẳng hạn, một card game và chỉ lướt qua đại khái kiểu: “Bộ bài gồm 50 lá, đây là vài lá mẫu nhưng tôi chưa thiết kế các lá còn lại.” Đây không phải là một thiết kế hoàn chỉnh. Tôi khuyến khích các bạn làm ra những thiết kế trọn vẹn, khi bạn đang thiết kế một **game** chứ không chỉ là một ý tưởng sơ khai. Chính những chi tiết này mới là cốt lõi của việc thiết kế.

- Nếu có sự bối rối nào về điều tôi đang yêu cầu, mà tôi chắc chắn chuyện đó sẽ xảy ra gần như mọi lần, đừng ngần ngại hỏi lại để làm rõ trong phần bình luận của blog. Tuy nhiên, tôi cũng khuyến khích các bạn tự diễn giải theo khả năng tốt nhất của mình. Trong các lớp học trực tiếp (và thường là cả ngoài Đời Thực), bạn có thể hỏi để được giải thích ngay lập tức nếu một ràng buộc nào đó chưa rõ ràng; nhưng ở khoá học này, vì chúng ta đi rất nhanh, không phải lúc nào cũng có đủ thời gian để bạn đăng bình luận, chờ tôi trả lời, rồi mới đọc phản hồi. Hãy sáng tạo nhưng công tâm trong cách bạn diễn giải đề bài.

### Đôi lời về các ràng buộc

Có một chuyện thú vị đã xảy ra trong thử thách thứ Hai tuần này: số người chọn làm mức Kim Cương Đen (độ khó cao nhất) nhiều hơn tổng số người làm tất cả các mức độ khó khác cộng lại. Ngược lại, lúc đăng ký khoá học, chỉ khoảng một phần mười người tham gia tự nhận mình là nhà thiết kế game có kinh nghiệm. Chuyện gì đang xảy ra ở đây vậy?

Một phần có thể là do lòng tự tôn. Dù mọi người sẵn sàng thừa nhận với tôi qua email riêng rằng mình hoàn toàn thiếu kinh nghiệm, việc công khai điều đó trên diễn đàn lại là chuyện khác hẳn. Một phần khác có thể là sự phấn khích trước thử thách. Mọi người muốn biết mình có thể đẩy giới hạn bản thân đi xa đến đâu.

Tuy nhiên, một phần nữa có thể là vì việc thêm các ràng buộc thực chất lại làm cho thử thách *dễ hơn*. Nghe có vẻ ngược đời; suy cho cùng, chẳng phải mỗi ràng buộc mới chỉ là thêm một thứ bạn không được làm hay sao? Càng nhiều rào cản, nhiệm vụ chẳng phải càng khó hơn ư? Không phải lúc nào cũng vậy, nhất là trong trường hợp thiết kế game.

Để hiểu điều này, chúng ta có thể nhìn nhận quy trình thiết kế game như một quá trình **chồng lớp liên tiếp các ràng buộc** lên một game. Mỗi luật chơi mới bạn thêm vào, mỗi tài nguyên bạn định nghĩa, thực chất chỉ là thêm một ràng buộc nữa đặt lên người chơi. Ở điểm khởi đầu của quy trình thiết kế, bạn có thể chưa có gì cả, và người chơi có thể làm bất cứ điều gì; đến cuối cùng, trải nghiệm người chơi được định hình sắc nét và bị ràng buộc chặt chẽ theo một cách đầy thú vị. (Chúng ta sẽ bàn xem “vui” thực sự là gì ở phần sau của khoá học.)

Để dễ hình dung, hãy xét đến thể loại thường được gọi là video game “thế giới mở” (được phổ biến rộng rãi bởi *Grand Theft Auto*). Phản ứng điển hình của người chơi là những game này cho phép bạn làm bất cứ điều gì, chúng trao sự tự do hoàn toàn cho người chơi, và đó là lý do chúng vui. Tuy nhiên, một cái nhìn phân tích kỹ lưỡng sẽ cho thấy chúng *không* hề trao sự tự do hoàn toàn. Những game này thực chất ràng buộc người chơi theo rất nhiều cách: chỉ có một số cách nhất định để người chơi di chuyển, một tập hợp hữu hạn các vật thể họ có thể tương tác, và các nhân vật tự hành do máy điều khiển đi lang thang xung quanh đều bị chi phối bởi những thuật toán cụ thể. Chắc chắn là người chơi có nhiều quyết định và một tập hợp mục tiêu tương đối mở, nhưng có vô số ràng buộc ẩn sau để tạo nên ảo giác “có thể làm bất cứ điều gì” này.

Nếu bạn chấp nhận cách giải thích này, rằng thiết kế chính là việc tạo ra các ràng buộc, thì bạn có thể thấy những ràng buộc áp đặt từ bên ngoài có thể được coi như đang cung cấp sẵn một phần của thiết kế ban đầu. Nhờ có thêm ràng buộc, khối lượng công việc thiết kế cần làm sẽ ít đi. Điều đó lý giải cho nghịch lý ban nãy.

Các ràng buộc cũng có thể đóng vai trò như một mỏ neo hữu ích cho ý tưởng của bạn. Nếu tôi chỉ nói “hãy đi làm một game đi” mà không có ràng buộc nào, nhiều người sẽ chỉ ngồi đó ngơ ngác như nai đứng trước đèn pha, tự hỏi không biết bắt đầu từ đâu. Bằng cách thêm một ràng buộc (chẳng hạn như “Thế chiến I”), câu hỏi không còn là “tôi bắt đầu từ đâu” nữa mà trở thành “tôi sẽ làm gì với chất liệu này”. Và đó là một câu hỏi dễ trả lời hơn nhiều.

Hầu hết các thử thách trong khoá học này đều sẽ đi kèm ràng buộc. Thực tế là phần lớn công việc thiết kế ngoài Đời Thực đều diễn ra trong khuôn khổ các ràng buộc: chẳng hạn một nhà phát hành yêu cầu làm game sử dụng một thương hiệu (IP) nhất định, thuộc một thể loại cụ thể, hoặc trong một khoảng thời gian và ngân sách cho trước. Một trong những lý do tôi nhắc đến điều này là để nhắc nhở bạn rằng đôi khi những ràng buộc này nghe có vẻ nực cười (“tôi *thực sự* phải nghĩ ra ý tưởng cho một game My Little Pony trên hệ máy DS sao?”) nhưng thực tế chúng thường giúp cuộc đời của nhà thiết kế dễ thở hơn rất nhiều.

Có một lý do nữa khiến tôi nhắc đến các ràng buộc. Đối với những dịp hiếm hoi trong đời khi thực sự chẳng có ràng buộc nào do người khác áp đặt lên bạn (điều này phổ biến ở giới làm game “indie” và các nhà thiết kế tay ngang làm vì sở thích hơn là giới chuyên nghiệp), nếu bạn gặp khó khăn trong việc bắt đầu, một cách giải quyết là tự tạo ra vài ràng buộc cho chính mình. Hãy tự đặt ra giới hạn thời gian (các sự kiện “Game Jam” thường thử thách mọi người làm ra một game chỉ trong vòng 24 hoặc 48 giờ). Hãy chọn một chủ đề bạn thấy hứng thú và dùng nó làm bối cảnh. Hãy chọn một cơ chế cốt lõi mà bạn muốn khám phá. Sự lựa chọn đó có thể hoàn toàn tuỳ ý, nhưng nếu bạn đang bế tắc và không biết đưa game của mình đi theo hướng nào, cứ mạnh dạn chọn thêm một ràng buộc để giúp bản thân bắt tay vào làm. (Qua quá trình lặp, bạn luôn có thể gỡ bỏ ràng buộc tuỳ ý đó sau này nếu thấy nó đang kìm hãm thiết kế của mình.)

### Tìm kiếm ý tưởng

Điều đầu tiên diễn ra trong quá trình thiết kế là bạn phải nghĩ ra phần lõi cơ bản của một ý tưởng. Nó không nhất thiết phải thành hình trọn vẹn, mà chỉ cần là một khái niệm nền tảng. Có rất nhiều điểm xuất phát khác nhau cho việc thiết kế một game. Dưới đây là một vài ví dụ, không theo thứ tự cụ thể nào:

- Bắt đầu từ **“thẩm mỹ” (aesthetics) cốt lõi** — bạn muốn người chơi cảm thấy thế nào? Bạn muốn họ phản ứng ra sao? Trải nghiệm chơi nên như thế nào? Sau đó làm ngược lại từ trải nghiệm người chơi để tìm ra một bộ luật chơi sẽ đạt được thẩm mỹ mong muốn đó. Hãy nghĩ về trải nghiệm tuyệt vời nhất bạn từng có khi chơi game; những luật chơi nào đã dẫn đến trải nghiệm ấy?

- Bắt đầu từ một **luật lệ** hoặc **hệ thống** mà bạn quan sát thấy trong đời sống hằng ngày, đặc biệt là hệ thống đòi hỏi con người phải đưa ra những quyết định thú vị. Hãy nhìn thế giới xung quanh bạn; bạn thấy những hệ thống nào có thể biến thành những game hay?

- Bắt đầu từ một **thiết kế có sẵn đã được chứng minh hiệu quả**, sau đó chỉnh sửa để cải tiến nó (phương pháp “sao chép-và-tinh-chỉnh”). Điều này thường xảy ra khi làm các phần hậu bản (sequel) hoặc bản chuyển hệ (port) của những game sẵn có. Hãy nghĩ về một game mà bạn thấy có tiềm năng, nhưng chưa đẩy trải nghiệm đi xa hết mức có thể; bạn sẽ làm cho nó hay hơn bằng cách nào?

- Bắt đầu từ **công nghệ**, chẳng hạn như một game engine mới (đối với video game) hoặc một loại quân cờ đặc biệt (như đế xoay cho các mô hình thu nhỏ). Tìm cách tận dụng nó trong một game. Có những món đồ gì đang nằm lăn lóc quanh chỗ ở của bạn mà chưa từng được dùng trong board game bao giờ, nhưng lại có thể trở thành những “mảnh ghép” game tuyệt vời?

- Bắt đầu từ **chất liệu** có sẵn từ các nguồn khác, như tranh minh hoạ có sẵn hoặc các cơ chế game từng bị loại khỏi những dự án khác. Thiết kế một game để tận dụng chúng. Bạn có bộ sưu tập tranh vẽ cá nhân, hay những bản thiết kế game cũ mà bạn chưa biến thành sản phẩm hoàn chỉnh không? Còn các tác phẩm thuộc phạm vi công cộng, như nghệ thuật thời Phục Hưng thì sao? Bạn có thể thiết kế một game xoay quanh chúng như thế nào?

- Bắt đầu từ một **cốt truyện** rồi thiết kế luật chơi cho phù hợp, tạo nên một game dẫn dắt bằng cốt truyện. Những kiểu câu chuyện nào hoạt động hiệu quả trong game?

- Bắt đầu từ **nghiên cứu thị trường**: có thể bạn biết một nhóm đối tượng người chơi nào đó đang chưa được phục vụ đầy đủ, và muốn thiết kế một game dành riêng cho họ. Hoặc có thể bạn chỉ biết một thể loại nào đó đang rất “hot” hiện nay, và không có game lớn nào thuộc thể loại đó sắp ra mắt trong một khoảng thời gian nhất định, nên đây là một cơ hội. Bạn biến kiến thức này thành một game chơi được bằng cách nào?

- Kết hợp nhiều yếu tố trong số này. Ví dụ, bắt đầu cùng lúc với **thẩm mỹ cốt lõi** và **cốt truyện**, bạn có thể làm ra một game nơi câu chuyện và lối chơi hoà quyện chặt chẽ với nhau.

Khi bạn nghĩ ra những ý tưởng mới cho game, đó thường là những loại ý tưởng gì? Điểm xuất phát của bạn là gì? Điều này nói lên điều gì về con người bạn với tư cách một nhà thiết kế, và về những loại game bạn có khả năng sẽ tạo ra?

### Các phương pháp tìm kiếm ý tưởng khác

Nếu bạn đang bị kẹt cứng vì “bí ý tưởng thiết kế” (phiên bản thiết kế game của chứng “bí ý tưởng viết lách”), có một số chiến thuật bạn sẽ thấy được nhắc đến ở nhiều nơi. Dưới đây là một vài cách:

- Lưu giữ một bộ sưu tập cố định cho mọi ý tưởng của bạn về game, cơ chế, cốt truyện và mọi thứ khác. Thi thoảng hãy xem lại nó để kiểm tra xem có thứ gì từ nhiều năm trước mà bạn có thể dùng được không. Hãy bổ sung vào đó bất cứ khi nào một ý tưởng chợt loé lên mà bạn chưa thể dùng ngay, nhưng muốn quay lại khai thác sau.

- Nghĩ ra một thứ gì đó ngẫu nhiên. Thử tìm cách tích hợp nó vào game của bạn.

- Nghiên cứu thêm. Tìm hiểu sâu hơn về một khía cạnh nào đó của game, và rất có thể bạn sẽ tìm thấy những ý tưởng mới.

- Quay về với những điều cơ bản. Nghĩ về các yếu tố hình thức của game. Mục tiêu của người chơi là gì? Luật chơi? Tài nguyên? Vân vân. Lưu ý rằng đằng nào bạn cũng phải định nghĩa những thứ này để có một game hoàn chỉnh, vì vậy việc tập trung giải quyết từng yếu tố một có thể gợi mở cho bạn những câu hỏi mới cần trả lời.

- Brainstorm có bài bản, một mình hoặc theo nhóm. Một số người tin tưởng tuyệt đối vào phương pháp này, trong khi những người khác lại nói kết quả rất đáng ngờ. Điều tốt nhất tôi có thể nói là kết quả của nó cực kỳ khó đoán trước… cũng giống như hầu hết các hoạt động nghiên cứu và phát triển (R&D) vậy.

- Tư duy phản biện về game. Bạn có thể đang có cuốn giáo trình về thiết kế game của *tôi*, cuốn sách chứa đựng một phần những gì Brenda và tôi đã đúc kết qua nhiều năm, nhưng bạn nên tự viết nên cuốn sách của *riêng mình* trong suốt cuộc đời (dù bạn có xuất bản nó hay không, ít nhất hãy giữ cho riêng mình). Khi bạn khám phá ra một điều gì đó hiệu quả hoặc không hiệu quả trong một game và bạn nghĩ mình có thể xác định được nguyên nhân gốc rễ như một “quy luật” (hoặc ít nhất là một nguyên tắc chỉ dẫn) của thiết kế game có thể áp dụng rộng rãi, hãy viết nó xuống! Nếu bạn chưa biết tại sao, cũng hãy viết *điều đó* xuống luôn, và định kỳ quay lại xem xét cho đến khi tìm ra câu trả lời.

- Chơi thật nhiều game! Nhưng… hãy chơi như một *nhà thiết kế* chứ không chỉ là một người chơi. Đừng chỉ chơi để giải trí. Thay vào đó, hãy chơi với con mắt phản biện. Tự hỏi bản thân xem nhà thiết kế của game đó đã đưa ra những lựa chọn nào, tại sao bạn nghĩ họ lại chọn như vậy, và liệu những lựa chọn đó có hiệu quả hay không. Hãy chơi cả những game thuộc thể loại bạn không thích hoặc chưa bao giờ thử, và cố gắng tìm hiểu xem tại sao người khác lại thấy chúng vui. Ngoài ra, các cuốn sách hướng dẫn chơi game (hint guides) được xuất bản cũng rất hữu ích để đọc — về cơ bản chúng là những tài liệu thiết kế được trau chuốt, trình bày chi tiết toàn bộ các hệ thống của một game!

- Và cuối cùng, hãy thực hành. Bắt tay vào làm các dự án của riêng bạn. Càng làm nhiều game, bạn sẽ càng giỏi làm game hơn… giống hệt như bất kỳ loại hình nghệ thuật nào khác.

### Làm bản mẫu (Prototyping)

Hãy nhớ rằng, bạn càng lặp lại trên ý tưởng của mình được nhiều lần thì game cuối cùng sẽ càng hay. Một khi bạn đã có một ý tưởng cơ bản, bước tiếp theo là đưa nó vào dạng có thể chơi được càng nhanh và càng rẻ càng tốt. Điều đó sẽ để lại cho bạn nhiều thời gian nhất có thể để playtest và lặp.

Như đã đề cập lần trước, việc lặp là tối quan trọng đối với những phần trong game có **rủi ro thiết kế** cao. Đối với các game “sao chép-và-tinh-chỉnh” mà phần lớn lối chơi được lấy từ một game có sẵn, làm mẫu nhanh sẽ ít quan trọng hơn. Điều này không có nghĩa là các game “sao chép” không hưởng lợi từ việc lặp, mà đơn giản là bạn nên sử dụng nó có chọn lọc ở những khu vực mà bạn *thực sự* đang đổi mới sáng tạo. Hãy ghi nhớ điều này cho thử thách hôm nay.

### Các “quy luật” của việc làm bản mẫu

Hãy nhớ rằng toàn bộ mục đích của việc làm bản mẫu là tối đa hoá số lượng chu kỳ lặp. Hệ quả tất yếu: hãy làm mọi thứ có thể để giảm thời gian cần thiết cho mỗi lần lặp. Giờ hãy xem xét việc mỗi chu kỳ lặp thường bao gồm bốn bước: thiết kế, làm bản mẫu, playtest, và đánh giá. Trong số các bước này, bạn có thể tiết kiệm thời gian ở đâu?

- Bạn không thể thực sự rút ngắn thời gian thiết kế luật chơi mà không làm tổn hại đến mục tiêu của mình. Bạn không thể hối thúc sự sáng tạo.

- Bạn *có thể* giảm thời gian dành cho việc playtest bằng cách lên lịch hiệu quả và thiết kế các buổi playtest sao cho thu được lượng thông tin tối đa với thời gian chơi tối thiểu… nhưng việc này có giới hạn tự nhiên của nó, và vượt qua một ngưỡng nhất định thì bạn không thể chơi lướt qua game cho xong chuyện được.

- Việc đánh giá không tốn nhiều thời gian lắm; bạn chỉ đang đưa ra một quyết định có/không đơn giản xem game đã “xong” hay “đủ tốt” chưa dựa trên kết quả playtest. Chẳng thu được lợi ích gì mấy nếu cố đốt cháy giai đoạn này thêm nữa.

- Vì vậy, lựa chọn còn lại chính là giảm thời gian tạo ra một bản mẫu.

Một vài điều cần ghi nhớ khi xây dựng một bản mẫu chơi được:

- Làm nó càng nhanh càng tốt. Cắt giảm các bước rườm rà. Làm cho nó xấu xí và rẻ tiền hết mức có thể miễn là vẫn dùng được.

- Tối thiểu hoá những thứ cần làm. Chỉ làm những gì tuyệt đối cần thiết để đánh giá game của bạn. Nếu bạn đang cố thử nghiệm một hệ thống chiến đấu mới, bạn không cần phải xây dựng toàn bộ hệ thống khám phá bản đồ. Nếu bạn đang làm một card game, viết tay lên thẻ ghi chú (index cards) sẽ nhanh hơn nhiều so với việc gõ mọi thứ vào Powerpoint, in lên giấy bìa cứng, rồi ngồi cắt thủ công từng lá. Có thời điểm và nơi chốn thích hợp để làm ra những thành phần đẹp mắt, và những giai đoạn đầu của thiết kế game **không phải** là thời điểm hay nơi chốn đó.

- Làm cho bản mẫu của bạn dễ thay đổi. Bạn **chắc chắn sẽ** tìm thấy vấn đề khi playtest, vì vậy hãy làm sao để có thể chỉnh sửa nó ngay tại chỗ.

Tất cả những nguyên tắc này đều đẩy các nhà thiết kế đi về một hướng tất yếu…

### Làm bản mẫu trên giấy

Bạn có thể gọi nó là bản mẫu “giấy” hay “bìa cứng” hay “phi kỹ thuật số” hay “analog” hay bất cứ cái tên nào khác, nhưng ý tưởng cốt lõi là có một trò chơi vật lý trên bàn có thể chơi được mà không cần máy tính (hoặc ít nhất là không đòi hỏi phải viết mã lập trình). Lập trình rất tuyệt vời và mạnh mẽ nhưng nó cũng chậm chạp và tốn kém so với bản mẫu giấy. Dưới đây là một số ưu điểm của việc làm bản mẫu trên giấy:

- Nó rẻ. Hầu hết các hệ thống đều có thể làm bản mẫu chỉ với một cây bút chì và vài tờ giấy, dù tôi vẫn sẽ gợi ý thêm các vật liệu khác cho những bạn có chút kinh phí để chi tiêu.

- Nó nhanh. Bạn không phải loay hoay với việc lập trình, dàn trang, hay vẽ đồ hoạ. Chỉ cần viết vài chữ lên một mẩu giấy nháp là xong.

- Nó dễ thay đổi. Không thích một con số nào đó? Tẩy đi và viết số mới vào.

- Không cảm thấy tội lỗi khi vứt bỏ nó. Bạn nghĩ ra một ý tưởng nhưng không hiệu quả? Ồ thôi nào, bạn chỉ mất có nửa tiếng đồng hồ. Chuyện nhỏ. Nó giống như vẽ người que vậy: nếu nét vẽ người que đầu tiên của bạn không ổn, nó chỉ tốn của bạn vài giây, nên cứ gạch bỏ và vẽ lại thôi.

- Giấy có thể dùng để mô hình hoá hầu hết các hệ thống lối chơi. Đúng vậy, kể cả phần lớn những hệ thống mà chúng ta thường mặc định là đặc thù của riêng video game.

- Bằng cách tạo ra một thứ *chơi được*, bạn bị buộc phải thực sự **thiết kế các hệ thống**. Không còn kiểu lướt qua đại khái “game này sẽ có 50 lá bài chưa xác định” nữa. Bạn phải thực sự làm đúng công việc của một nhà thiết kế game, và thiết kế ra cái game đó!

### Hạn chế của bản mẫu giấy

Bản mẫu giấy đúng là có một số hạn chế mà bạn nên biết:

- Chúng không phải lúc nào cũng xử lý được các cơ chế đòi hỏi “phản xạ nhanh” (sự khéo léo tay chân hoặc căn thời gian chuẩn xác)… mặc dù cần lưu ý rằng có rất nhiều trò chơi phi kỹ thuật số dựa trên sự khéo léo. Hãy xem xét những điểm tương đồng và khác biệt giữa dòng video game *[Street Fighter](http://en.wikipedia.org/wiki/Street_Fighter_2)*, và tựa card game đối kháng thời gian thực *[Brawl](http://en.wikipedia.org/wiki/Brawl_(game))* của James Ernest. Một số thứ chuyển thể sang rất mượt… số khác thì không được như vậy.

- Thông tin bị ẩn đối với cả hai người chơi nhưng vẫn đòi hỏi phải ghi chép theo dõi, chẳng hạn như cơ chế “Sương mù chiến tranh” (Fog of War) phổ biến trong các video game Chiến thuật Thời gian thực (RTS). Một lần nữa, lưu ý rằng đôi khi có thể lách qua hạn chế này — trò chơi trẻ em kinh điển *Battleship* có cơ chế “giống sương mù chiến tranh”, và board game *Clue* cũng có thông tin được giấu kín với tất cả người chơi.

- Những phép tính cực kỳ phức tạp sẽ rất rườm rà khi làm trên giấy, và các hệ thống sử dụng chúng có thể phù hợp hơn để “làm bản mẫu” trong một chương trình bảng tính như *Excel*. Tuy nhiên, nếu các hệ thống phức tạp đó là một phần thiết yếu và cốt lõi của game, đó có thể là dấu hiệu cho thấy “máy tính đang được vui hơn cả người chơi” (trích lời Sid Meier), và có lẽ việc đơn giản hoá bớt sẽ giúp game dễ tiếp cận hơn.

- Phần “mãn nhãn” như đồ hoạ chất lượng cao và hoạt ảnh hiển nhiên không thể làm bản mẫu dễ dàng bằng hình vẽ người que và những lá bài viết tay. Nhưng mặt khác, những thứ này không phải là một phần của cơ chế game. Nếu game của bạn dựa dẫm vào hình ảnh thay vì các hệ thống, đó là dấu hiệu cho thấy bạn chưa làm đủ tốt vai trò của một nhà thiết kế hệ thống.

- Bản mẫu giấy không thực sự phù hợp để kiểm thử giao diện người dùng (UI) của một video game. UI trên máy tính có tính động, còn giấy thì tĩnh. Bạn có thể hình dung được bố cục thị giác qua vài bản phác thảo trên giấy, nhưng để biết nó thực sự được thao tác như thế nào trên máy tính, bạn sẽ cần một bản mẫu kỹ thuật số.

Như bạn có thể thấy, ưu điểm của việc làm bản mẫu trên giấy mang tính phổ quát rất rộng còn hạn chế của nó chỉ nằm ở những trường hợp cụ thể, vì vậy khả năng làm bản mẫu trên giấy là một kỹ năng quan trọng mà bất kỳ nhà thiết kế game nào cũng cần trau dồi, bất kể họ làm video game, board game hay bất cứ thể loại trung gian nào.

### Bộ dụng cụ làm bản mẫu của nhà thiết kế phi kỹ thuật số

Dưới đây là danh sách các vật liệu mà cá nhân tôi thấy hữu ích khi làm bản mẫu. Các nhà thiết kế khác có thể có những vật liệu yêu thích riêng của họ, vì vậy tôi rất mong chờ được thấy những cuộc thảo luận chắc chắn sẽ nảy sinh từ danh sách này:

- Giấy, gồm nhiều loại: giấy trắng trơn, giấy kẻ ngang, và giấy kẻ ô vuông (graph paper). Chúng rất hữu ích để ghi chú chung, và để dựng nhanh các bàn cờ tạm thời cùng những bề mặt chơi khác.

- Bút mực và bút chì màu. Hiển nhiên là bạn cần thứ gì đó để viết. Màu sắc mang lại cách thức dễ dàng để phân biệt giữa các yếu tố trong game, hoặc để chú thích lên các thành phần trò chơi của bạn.

- Thẻ ghi chú (cỡ 3″x5″). Chúng giúp việc tạo các lá bài trở nên dễ dàng. Chúng xào bài tương đối ổn. Bạn có thể cắt đôi hoặc cắt làm ba để có các kích thước bài khác nhau. Bạn cũng có thể chỉ cần viết ý tưởng lên đây rồi dán lên tường, giúp việc sắp xếp suy nghĩ một cách trực quan trở nên dễ dàng. Chúng rất đa năng và rẻ tiền.

- Kéo và băng dính. Lần lượt dùng để tách mọi thứ ra và dán chúng lại với nhau. Đối với thiết kế game, chúng cũng giống như dầu chống rỉ WD-40 và băng dính chịu lực đối với thợ sửa chữa vậy, vì cùng những lý do đó.

- Kẹp giấy và/hoặc kẹp bướm. Thứ này giúp bạn cất giữ các vật liệu liên quan ở cùng một chỗ. Ví dụ, nếu bạn tạo ra nhiều “bộ bài” từ thẻ ghi chú, nó giúp bạn giữ chúng lại với nhau để không bị lẫn lộn (hoặc tệ hơn, lẫn với bài của các bản mẫu *khác*).

- Hạt thuỷ tinh (đôi khi được gọi là “quân cờ Pente”) với nhiều màu sắc khác nhau. Chúng là những vật đánh dấu, thẻ đếm và quân cờ tuyệt vời.

- Xúc xắc, thuộc nhiều loại khác nhau (4, 6, 8, 10, 12 và 20 mặt). Mỗi loại vài viên, với nhiều màu sắc khác nhau. Chúng cung cấp các biến số ngẫu nhiên độc lập (trái ngược với tính ngẫu nhiên phụ thuộc của việc rút bài). Để biết thêm thông tin về cách dùng xúc xắc và bài, hãy xem Chương 5 trong giáo trình *Challenges*. Lưu ý rằng xúc xắc cũng có thể làm quân cờ rất ổn khi có thể đồng thời “lưu trữ” một con số trên mặt của nó — ví dụ, một viên xúc xắc sáu mặt có thể đại diện cho một chiến binh có tối đa 6 điểm máu.

- Một túi nhỏ đựng tiền xu mệnh giá thấp (đồng xu 1 cent ở Mỹ, và tôi thú nhận là mình không rõ các quốc gia khác dùng tiền xu ra sao). Tiền xu làm vật đánh dấu rất tốt, có thể tung lên để lấy biến số ngẫu nhiên, có hai mặt nên có thể đại diện cho một trong hai trạng thái (chẳng hạn người chơi nào trong hai người đang kiểm soát ô đó), và chúng có thể xếp chồng lên nhau dễ dàng hơn xúc xắc hay hạt thuỷ tinh.

- Giấy dán chấm tròn nhiều màu (nhãn dán tròn nhỏ). Bạn có thể dán chúng lên hạt thuỷ tinh, xúc xắc hoặc tiền xu để đánh dấu, phân biệt hoặc tuỳ chỉnh chúng. Bạn có thể viết lên các chấm tròn này để cung cấp thêm thông tin nếu cần.

- Một cuốn sổ tay giấy được để chung với các bản mẫu của bạn và dùng *chuyên biệt* cho việc ghi chép trong các buổi playtest. Đây là thứ mà bạn tuyệt đối không muốn vô tình làm thất lạc!

Bạn tìm những thứ này ở đâu? Điều đó tuỳ thuộc vào nơi bạn sống. Hầu hết mọi thứ bạn có thể mua ở cửa hàng văn phòng phẩm (Staples, Office Depot và Office Max là những chuỗi cửa hàng lớn gần nơi tôi sống; chỗ bạn có thể có những cửa hàng khác), ngoại trừ xúc xắc, hạt thuỷ tinh và tiền xu. Tiền xu thì bạn có thể đổi ở ngân hàng (ở Mỹ, bạn có thể đổi lấy một trăm đồng xu 1 cent chỉ với một đô la — một món hời theo bất kỳ tiêu chuẩn nào cho các thành phần game chất lượng 🙂 ). Xúc xắc thường có ở các cửa hàng board game chuyên dụng hoặc tiệm truyện tranh, hoặc mua trực tuyến. Hạt thuỷ tinh có thể tìm thấy ở nhiều nơi. Các cửa hàng board game có bán. Các tiệm thú cưng bán đồ cho bể cá có thể bán chúng dưới dạng sỏi trang trí thuỷ sinh. Các cửa hàng thủ công mỹ nghệ có thể bán chúng dưới dạng hạt cườm thuỷ tinh làm trang sức và đồ thủ công. Chúng cũng đi kèm làm quân cờ trong nhiều game (tiêu biểu là *Pente*), nếu bạn tìm mua được một bộ game có hạt thuỷ tinh với giá rẻ.

Các cửa hàng đồ thủ công mỹ nghệ, cả chuỗi bán lẻ lẫn trực tuyến (Michael’s là chuỗi cửa hàng lớn ở khu tôi ở), có thể mang lại nguồn cảm hứng tuyệt vời cho các nhà thiết kế game. Tôi từng tìm thấy số lượng lớn các khối lập phương bằng gỗ chưa sơn và đã sơn màu (rất hợp làm thẻ đánh dấu tài nguyên và cũng có thể làm xúc xắc tuỳ chỉnh) cùng các đĩa gỗ tròn (cảm giác cầm thích hơn và to hơn tiền xu). Có lần, tôi tìm thấy một bộ các miếng gỗ dẹt sơn màu cắt hình những chú thỏ, cỡ chừng một inch vuông, và một bộ khác hình những củ cà rốt; tôi chưa biết cuối cùng mình sẽ làm gì với chúng, nhưng chắc chắn một ngày nào đó sẽ có một game được tạo ra từ chúng. [Craftparts](http://www.craftparts.com/) có bán các quân cờ gỗ hình người và các ô gạch vuông với nhiều kích cỡ khác nhau. Những loại thành phần chất lượng như thế này có thể chưa phù hợp ngay lập tức cho các bản mẫu giấy làm nhanh dùng tạm, nhưng chúng chắc chắn sẽ phát huy tác dụng khi dự án của bạn phát triển hoàn thiện hơn.

### Bản mẫu giấy đầu tiên của bạn

Dưới đây là luật chơi của trò chơi trẻ em kinh điển *Battleship* (Bắn tàu):

- Số người chơi: 2

- Mục tiêu: đánh chìm toàn bộ năm con tàu trong hạm đội của đối thủ trước khi họ làm điều tương tự với bạn.

- Thiết lập: Mỗi người chơi có một lưới ô vuông kích thước 10×10, với các hàng được đánh số từ 1 đến 10 và các cột được đánh chữ cái từ A đến J. Mỗi người chơi có năm con tàu: một tàu dài 2 ô, hai tàu mỗi chiếc dài 3 ô, một tàu dài 4 ô và một tàu dài 5 ô. Mỗi người chơi bí mật đặt các con tàu của mình lên lưới riêng, sao cho mỗi tàu nằm ngang hoặc dọc (không đặt chéo) và các tàu không chồng lên nhau. Chọn một người chơi đi trước.

- Diễn biến lượt chơi: Vào lượt của mình, người chơi gọi to toạ độ của một ô duy nhất (chẳng hạn “B-5” hoặc “H-10”). Nếu ô được gọi không có tàu nào của đối thủ nằm trên đó, đối thủ nói “Trượt”. Nếu ô đó *có* tàu, đối thủ nói “Trúng”. Ngoài ra, nếu ô đó “trúng” *và* con tàu bị bắn trúng đã bị bắn trúng toàn bộ các phần của nó, con tàu đó được coi là “chìm” và đối thủ phải cho bạn biết con tàu nào vừa bị đánh chìm. Bất kể kết quả ra sao, sau khi hành động được giải quyết, lượt chơi chuyển sang cho đối thủ.

- Phân định thắng thua: Khi một người chơi đánh chìm toàn bộ năm con tàu của hạm đội đối phương, người chơi đó giành chiến thắng.

Thông thường, trò chơi này được bán trong các cửa hàng đồ chơi. Nó đi kèm một bàn cờ bằng nhựa và các chốt cắm bằng nhựa. Một số phiên bản điện tử xịn sò hơn thì cần dùng pin và có hiệu ứng âm thanh. Nhưng tôi cá là nếu bạn suy nghĩ một chút, bạn có thể làm bản mẫu cho game này trên giấy chỉ trong chưa đầy năm phút. Bạn sẽ làm việc đó bằng cách nào?

Nếu bạn chưa đoán ra, tất cả những gì bạn phải làm là vẽ hai lưới 10×10 lên một tờ giấy cho mỗi người chơi trong hai người (một lưới để theo dõi hạm đội của bạn, và một lưới để theo dõi kết quả các phát bắn của bạn vào đối phương). Chỉ cần thế là đủ để chơi, và nó mang lại trải nghiệm gần như y hệt phiên bản “xịn”!

Bây giờ, hãy thử làm bài tập tư duy này: phân tích *Battleship* một cách phản biện dưới góc độ một game. Những điểm yếu trong thiết kế của nó là gì? Bạn sẽ sửa đổi luật chơi của game này như thế nào để nó hay hơn? Nếu bạn đang học khoá này theo nhóm, hãy thảo luận điều này với các bạn cùng học. Sau đó, hãy cân nhắc: bạn sẽ sửa đổi bản mẫu giấy của mình ra sao để kiểm thử các luật chơi mới trong một buổi playtest xem chúng có hiệu quả không? Thông thường, việc này cực kỳ đơn giản. Dưới đây là một số ví dụ từ những lần tôi dạy khoá học này trên lớp:

- Cho phép người chơi di chuyển tàu của mình nếu con tàu đó chưa từng bị bắn trúng. (Để sửa bản mẫu: chỉ cần cho phép người chơi tẩy đi và vẽ lại tàu của họ.)

- Cho phép người chơi sử dụng “quét sóng âm” thay vì bắn một phát đạn trong lượt của mình: họ gọi tên một vùng vuông kích thước 3×3 bất kỳ trên bàn cờ, và đối thủ sẽ nói ra số lượng ô trong vùng đó (từ 0 đến 9) đang có tàu chiếm đóng. (Không cần sửa đổi bản mẫu, chỉ cần chơi với luật mới này.)

- Cho phép người chơi được đi thêm một lượt nữa ngay lập tức nếu họ bắn “trúng”. (Một lần nữa, không cần sửa đổi bản mẫu, chỉ cần chơi với luật mới này.)

- Sử dụng các con tàu có hình dạng khác nhau: thay vì đường thẳng, hãy dùng tàu hình chữ T hoặc hình vuông, giống như các khối gạch trong *Tetris*. (Để sửa bản mẫu, chỉ cần vẽ các con tàu theo hình dạng khác.)

- Cấp cho mỗi người chơi một quả bom diện rộng bắn trúng mọi thứ trong toàn bộ vùng vuông 3×3. Họ có thể dùng nó trong lượt của mình thay vì bắn một phát thông thường, nhưng mỗi người chơi chỉ được dùng một lần mỗi ván. (Một lần nữa, chỉ cần chơi với luật đã sửa đổi.)

- Rút ngắn thời lượng ván đấu bằng cách chơi trên lưới 6×6 thay vì 10×10. (Chỉ cần vẽ lại lưới khác trên giấy.)

Như bạn thấy đấy, việc sửa đổi luật chơi trên một bản mẫu giấy diễn ra rất nhanh chóng và dễ dàng, và bạn có thể trải qua nhiều vòng lặp chỉ trong một khoảng thời gian ngắn. Đừng sợ rằng ý tưởng của bạn sẽ “dở tệ”! *Tất nhiên* là nó sẽ dở tệ rồi. Ngay cả những nhà thiết kế dày dạn kinh nghiệm cũng tạo ra những game “dở tệ” ở lần lặp đầu tiên của họ. Nhưng bạn sẽ không bao giờ biến nó thành một game hay được trừ khi bạn bắt đầu từ đâu đó. Một bản mẫu giấy rất thường là điểm khởi đầu lý tưởng.

### Làm bản mẫu cho các hệ thống thời gian thực

Đối với một game theo lượt như *Battleship*, một bản mẫu phi kỹ thuật số khá dễ để lắp ghép. Vậy nếu bạn muốn làm bản mẫu cho một video game Bắn súng góc nhìn thứ nhất (FPS) như *Halo* thì sao? Có cách nào *khả thi* để làm điều đó trên giấy không, khi mà phần lớn nội dung game là chạy loanh quanh và bắn súng trong thời gian thực? Câu trả lời là có, hoàn toàn được. Dưới đây là một vài gợi ý:

- Một “lượt” của board game tương đương với một khoảng thời gian nhất định (chẳng hạn 3 giây) của lối chơi thời gian thực.

- Đối với các cơ chế “phản xạ nhanh” như né đòn và độ chính xác vốn đòi hỏi căn thời gian chuẩn xác, người chơi sẽ thành công hoặc thất bại ở những hành động này dựa trên độ khó của chúng và kỹ năng của người chơi. Điều này có thể được mô hình hoá bằng một lần đổ xúc xắc ngẫu nhiên. Lưu ý rằng mặc dù hệ thống của video game hoàn toàn không ngẫu nhiên chút nào, nhưng xét từ góc nhìn của *đối thủ* thì nó cũng chẳng khác gì ngẫu nhiên: nếu tôi bắn vào bạn và bạn né được hay không né được, tôi hoàn toàn không kiểm soát được điều đó.

- Nhiều game thời gian thực diễn ra trên một bản đồ 3D mở không được chia thành các “ô”. Điều này không ngăn cản bạn tạo ra một bàn cờ có chia ô.

Ví dụ, hãy xem xét bộ luật chơi sau:

- Số người chơi: 2 đến 6, đấu tự do (free-for-all)

- Mục tiêu: bắn hạ đối thủ của bạn

- Thiết lập: Người chơi bắt đầu tại các vị trí xuất phát được chỉ định trên bàn cờ. Bàn cờ được chia thành các ô lục giác (“hex”). Mỗi người chơi quay mặt về một trong sáu hướng từ ô của mình nhìn sang một ô lục giác lân cận. Mỗi người chơi cầm một bộ gồm các lá bài sau: Di chuyển, Xoay người, Di chuyển/Xoay người, Bắn.

- Diễn biến lượt chơi: Mỗi lượt, tất cả người chơi chọn một lá bài của mình và đặt úp xuống bàn. Các lá bài được lật ngửa cùng lúc. Đầu tiên, bất kỳ người chơi nào chọn lá Di chuyển được phép đi tối đa 2 ô theo bất kỳ hướng nào, nhưng họ không được xoay người và phải tiếp tục hướng mặt về cùng hướng lúc bắt đầu lượt. Tiếp theo, bất kỳ người chơi nào chọn lá Di chuyển/Xoay người có thể di chuyển tối đa 1 ô và đồng thời đổi hướng mặt sang một ô lục giác liền kề (60 độ) theo chiều kim đồng hồ hoặc ngược chiều kim đồng hồ. Tiếp theo, bất kỳ người chơi nào chọn lá Xoay người có thể đổi hướng mặt sang bất kỳ hướng nào họ muốn. Cuối cùng, bất kỳ người chơi nào chọn lá Bắn sẽ ngay lập tức bắn trúng và tiêu diệt bất kỳ đối thủ nào mà họ có thể nhìn thấy. Bất kỳ người chơi nào bị tiêu diệt sẽ bị loại khỏi ván đấu. Sau lượt chơi, người chơi thu lại lá bài mình vừa đánh. Họ có thể đánh lại lá bài này hoặc một lá khác ở lượt tiếp theo.

- Phân định thắng thua: Khi chỉ còn lại một người chơi sống sót, người chơi đó chiến thắng. Nếu hai hoặc nhiều người chơi bắn và tiêu diệt lẫn nhau đồng thời trong cùng một lượt, ván đấu hoà.

Sau đó bạn chỉ cần vẽ nhanh một bản đồ lục giác, có thể tô đen vài ô lục giác để đại diện cho vật cản mà người chơi không thể đi xuyên qua hay bắn xuyên qua, rồi chơi. Hãy chơi thử xem!

Và nếu bạn chơi thử thật, bạn sẽ nhận ra ngay lập tức rằng game này cần phải lặp lại để chỉnh sửa thêm. Ví dụ, tôi chưa định nghĩa thế nào là người chơi “có thể nhìn thấy”, nên từ bộ luật trên không có cách nào phân định được một phát bắn có trúng hay không. Bạn sẽ phải tự định nghĩa điều này một cách rõ ràng hơn (có thể nghĩa là nằm trên một đường thẳng, hoặc có thể trong một tầm bắn nhất định, hoặc có thể là quy tắc khác). Bạn cũng có thể nhận thấy game chưa có nhiều chiều sâu; chưa có hồi sinh, vật phẩm tăng sức mạnh (power-ups), đạn dược, túi cứu thương, vũ khí đặc biệt, hay bất cứ thứ gì khác. Game cũng chưa hỗ trợ ngay các chế độ chơi phổ biến như Cướp cờ (Capture-the-Flag) hay Chiếm đồi (King-of-the-Hill). Tuy nhiên, tất cả những thứ này đều có thể được thêm vào chỉ trong vài phút.

Loại bản mẫu này sẽ hữu ích cho việc gì? Bạn có thể dùng nó để playtest một bố cục màn chơi (level layout) dự kiến, trước khi dựng nó trong các công cụ chỉnh sửa màn chơi của game. Nếu bạn thêm quái vật địch và chơi theo đội hợp tác (co-op), đồng thời thêm đạn dược và máu giới hạn làm cơ chế mới, bạn có thể cân bằng số lượng quái vật so với lượng đạn và máu trong một màn chơi để có được một bản nháp đầu tiên khá ổn cho màn chơi mang lại mức độ thử thách mong muốn. Nếu bạn thêm các loại vũ khí khác nhau với tầm bắn, sát thương và độ chính xác khác nhau, bạn có thể hình dung khá rõ xem vũ khí nào sẽ mạnh nhất trên một bản đồ nhất định. Bạn vẫn sẽ cần xem xét lại những thứ này nếu chuyển nó thành một game kỹ thuật số, bởi mọi thứ không chuyển đổi hoàn hảo 100% từ chất liệu này sang chất liệu khác… nhưng bạn sẽ có một điểm xuất phát tốt hơn, và hiểu rõ hơn về các cơ chế của game cũng như cách chúng có khả năng tương tác với nhau.

Và biết đâu ngay cả khi phiên bản game kỹ thuật số thất bại, ít nhất bạn vẫn có một game trên bàn nhỏ nhắn vui nhộn để chơi cùng bạn bè.

Tôi hy vọng ví dụ này đủ để cho bạn thấy rằng hầu hết các video game đều có thể làm bản mẫu trên giấy cho ít nhất là *một số* yếu tố của chúng. Và lẽ tự nhiên, những game *vốn dĩ được định hướng* phát hành dưới dạng phi kỹ thuật số cũng có thể làm bản mẫu theo cách đó. Ngay cả một số hệ thống từ các game nhập vai trên bàn (tabletop RPG) và nhập vai thực tế (LARP) cũng có thể làm bản mẫu theo cách này ở những giai đoạn đầu.

### Đôi lời ngắn gọn về các loại lưới ô

Có nhiều cách để làm một bàn cờ, nhưng đây là ba cách phổ biến giúp bạn bắt đầu:

- Chia thành lưới ô vuông. Lưới ô vuông rất dễ điều hướng và quen thuộc với hầu hết người chơi, vì vậy chúng sẽ không làm người chơi phổ thông thấy e ngại như một số phương pháp khác. Đối với những bàn cờ có nhiều vật cản và thử thách di chuyển, lưới ô vuông là lựa chọn lý tưởng vì rất dễ chặn một lối đi: chỉ một ô vuông không thể đi qua cũng buộc bạn phải đi vòng một quãng khá xa để sang được phía bên kia. Nhược điểm của ô vuông là bạn chắc chắn sẽ đụng phải vấn đề về di chuyển đường chéo: đi chéo một ô thì tính là một bước hay hai bước? Tính một bước thì cảm giác quá nhanh; tính hai bước thì cảm giác quá chậm. (Giá trị thực tế là căn bậc hai của 2, tức khoảng 1,4 ô… nhưng nếu bạn đang dùng các giá trị số nguyên thì rõ ràng con số này không dùng được.)

- Chia thành lưới ô lục giác (hex). Ô lục giác có một số tính chất toán học rất đẹp, ở chỗ một vật thể cách xa 3 ô lục giác thì *luôn luôn* cách đúng chừng đó ô, bất kể bạn đi theo con đường nào trong số nhiều lối đi; điều này giải quyết được bài toán “di chuyển theo đường chéo nhanh cỡ nào” của lưới ô vuông. Ở mặt trái, bàn cờ lục giác giúp việc đi vòng qua vật cản dễ dàng hơn nhiều, nên sự di chuyển ít bị gò bó hơn hẳn. Điều này có thể là điều bạn mong muốn hoặc không, tuỳ thuộc vào bản chất game của bạn. Ngoài ra, ô lục giác trông khá “mọt sách” (geeky) và có khả năng làm nản lòng những người chơi chưa có nhiều kinh nghiệm với phong cách chơi này.

- Không gian mở, không chia ô bàn cờ. Thay vào đó hãy dùng thước dây, và di chuyển quân cờ của bạn theo một số inch (hoặc centimet, hay đơn vị gì tuỳ bạn) nhất định mỗi lượt. Cách này mang lại sự di chuyển mượt mà và chính xác nhất, mặc dù nó có nhiều nhược điểm giống như bản đồ lục giác, và cũng dễ gặp rủi ro khi ai đó vô tình đụng trúng bàn làm các quân cờ bị xô lệch khỏi vị trí ban đầu.

### Thêm tính năng so với việc giữ mọi thứ đơn giản

Như đã đề cập trước đó, bản mẫu game Bắn súng góc nhìn thứ nhất của chúng ta đang rất khao khát có thêm các tính năng phụ trợ, như máu và đạn dược. Tại sao không bắt đầu với toàn bộ các hệ thống phụ trợ này đã được đưa vào sẵn, thay vì chỉ bắt đầu với hệ thống cốt lõi đơn giản? Có một vài lý do để bắt đầu với một bộ luật chơi cốt lõi đơn giản rồi sau đó thêm từng luật một, thay vì cố gắng thiết kế toàn bộ game trong một lần dồn sức duy nhất:

- Nếu các luật chơi cốt lõi, cơ bản không hoạt động tốt, thì việc đắp thêm các luật phụ lên trên nhìn chung sẽ không làm cho nó hoạt động được. Hãy làm cho phần cơ bản chạy mượt trước, *trước khi* bạn bắt đầu thêm vào sự phức tạp.

- Thực tế là nếu bạn xây dựng thêm các luật phụ trên một nền móng bất ổn, những vấn đề thực sự nằm bên dưới trong thiết kế của bạn có thể bị che khuất! Một thứ gì đó có thể *có vẻ* sai sai, nhưng nếu có quá nhiều hệ thống, tài nguyên và vật thể game, sẽ rất khó để phân định xem bạn đang gặp vấn đề với các cơ chế cốt lõi, hay sự cân bằng của một tài nguyên cụ thể, hay thiết kế của bản đồ, hay một thứ gì khác.

Ở giai đoạn đầu của quy trình thiết kế, nhìn chung tốt hơn hết là giữ mọi thứ càng đơn giản càng tốt. Với mỗi luật chơi, cơ chế, vật thể hoặc tài nguyên mà bạn muốn đưa vào, hãy tự hỏi bản thân: thứ này có *thực sự* cần thiết *ngay lúc này* không? Ở thời điểm này, hãy để sự lười biếng của bạn lấn át sự sáng tạo. Việc thêm một thứ gì đó vào thiết kế dễ hơn nhiều so với việc lược bỏ nó đi, vì vậy hãy chỉ thêm mức tối thiểu có thể để có được một game vận hành trơn tru và chơi được.

Nếu bạn gặp khó khăn với việc này, hãy thử viết ra một danh sách tất cả các ý tưởng bạn có mà bạn muốn đưa vào game, sau đó gạch bỏ càng nhiều càng tốt. Tự hỏi xem những mục nào còn sót lại trên danh sách của bạn có đủ tạo thành một game hoàn chỉnh, chơi được hay không. Nếu có, hãy cố gắng gạch bỏ thêm nữa, cho đến khi bạn hoàn toàn không thể gạch thêm được mục nào nữa thì thôi.

Việc đưa ý tưởng của bạn cho một nhà thiết kế khác xem qua — người không có sự gắn bó cá nhân và tình cảm với đứa con tinh thần cưng của bạn — cũng có thể giúp ích. Hãy mời họ thẳng tay quyết định xem luật chơi nào của bạn có thể vứt bỏ. Trong khuôn khổ khoá học này, bạn có thể đề nghị trao đổi với bất kỳ bạn học nào ở gần khu vực của bạn: bạn xem giúp bản mẫu của tôi, tôi sẽ xem giúp bản mẫu của bạn!

### Tiến về phía trước

Một khi bạn đã có lối chơi cốt lõi, và nó *hoạt động hiệu quả*, lúc đó bạn mới có thể thêm các tính năng mới. Cám dỗ tại thời điểm này là đưa vào tất cả mọi thứ bạn từng nghĩ ra ban đầu. Hãy cưỡng lại cám dỗ này. Thay vào đó, hãy thêm *một* tính năng mới, và playtest lại cho đến khi tính năng mới đó hoạt động ổn, hoặc bạn quyết định rằng nó không hiệu quả và cần phải bị loại bỏ.

Tại sao không thêm tất cả mọi thứ cùng một lúc? Bởi vì mỗi thứ mới bạn thêm vào đều có thể kéo theo một vài vấn đề. Nếu bạn chỉ thêm một luật chơi mới và một hệ thống trọng yếu của game bị hỏng khi playtest, bạn biết *chính xác* vấn đề nằm ở đâu, vì bạn chỉ mới thay đổi đúng một thứ. Nếu bạn thêm mười luật mới và có thứ gì đó bị hỏng, sẽ khó hơn nhiều để cô lập xem luật nào (hoặc sự kết hợp của các luật nào) đã gây ra vấn đề. Nhân tiện, phần này khá giống với lập trình: nếu bạn viết mã theo từng đoạn nhỏ rồi kiểm thử đơn vị (unit test), việc tìm lỗi sẽ dễ hơn nhiều so với việc viết mười nghìn dòng mã giữa các lần kiểm thử.

Đúng vậy, việc này rất tẻ nhạt và tốn công. Bạn phải playtest, rồi sửa một luật, rồi lại playtest, rồi sửa một luật khác, và cứ lặp đi lặp lại việc này hàng chục (thậm chí hàng trăm) lần. Vài buổi playtest đầu tiên thì vui đấy, nhưng bạn sẽ nhanh chóng phát ngán với toàn bộ công việc này. Đây là một phần của quy trình thiết kế. Đôi khi, thiết kế game là một công việc vất vả và không hề vui vẻ chút nào. Đây là điều bạn cần chấp nhận nếu có khát vọng trở thành một nhà thiết kế chuyên nghiệp. Chỉ cần nhớ rằng mục đích của việc này là tạo ra một game *thực sự* vui, và nếu nó chưa đạt đến mức đó, thì chính điều ấy phải là động lực để bạn thay đổi một thứ gì đó và playtest lại cho đến khi đạt được mục tiêu của mình.

Khi làm một game thực thụ, bước tiếp theo sau bản mẫu vật lý (một khi bạn đã hài lòng với nó) là **viết tài liệu thiết kế** cho nó. Những tài liệu này không nhất thiết phải là những cuốn Kinh Thánh Thiết Kế Game (Game Design Bible) dày 500 trang. Chúng có thể chỉ là những bộ luật chơi nhỏ gọn cùng các ghi chú thiết kế và playtest mà bạn đã tích luỹ được trong suốt quá trình lặp, nhưng được định dạng thành một văn bản dễ đọc và dễ hiểu đối với một người chưa từng thấy dự án này bao giờ. Tài liệu này sẽ là nguồn tham khảo quý giá cho sau này, nếu lỡ bạn quên mất mình đang làm gì. Đôi khi bạn phải gác một ý tưởng sang một bên vài tháng rồi mới quay lại với nó sau, và tôi đảm bảo bạn sẽ quên sạch mọi chi tiết mà trước kia vốn dĩ tự nhiên như hơi thở đối với bạn hồi bạn còn đang loay hoay chỉnh sửa luật chơi ở giai đoạn đầu.

### Bài đọc

Có một số bài đọc bổ sung trong tuần này:

- *Challenges for Game Designers*, Chương 4. Chương này trình bày chi tiết quy trình làm bản mẫu trên giấy cho một video game. Ngay cả khi mối quan tâm của bạn là thiết kế board game, hãy lưu ý rằng rất nhiều board game thành công về mặt thương mại đều bắt nguồn từ thế giới video game (ví dụ, có các phiên bản board game của *DOOM*, *Warcraft 3*, *Civilization*, *Age of Empires*, và *World of Warcraft*, cùng nhiều game khác). Một số trong đó thậm chí còn rất đáng chơi.

- *[Don’t Be a Vidiot](http://www.costik.com/vidiot.html)*, của Greg Costikyan. Nếu bạn muốn trở thành một nhà thiết kế video game, bài viết này vừa cung cấp động lực để nghiên cứu board game, vừa là điểm khởi đầu giới thiệu những thể loại game ngoài kia vượt ra ngoài phạm vi của *Monopoly* và *RISK*.

### Bài chơi về nhà

Làm Thử thách 4-1 trong giáo trình. Không nhất thiết phải là một game của Activision/Blizzard. Không được chọn một game đã có sẵn phiên bản chuyển thể board game bán thương mại trên thị trường. (Hãy kiểm tra trên [BoardGameGeek](http://www.boardgamegeek.com/) nếu bạn không chắc chắn.)

Thiết kế một phiên bản chuyển thể board game của bất kỳ video game nào. Đăng toàn bộ bộ luật chơi hoàn chỉnh của bạn lên diễn đàn. Bao gồm danh sách tất cả các thành phần cần thiết để chơi. Game này phải chơi được ngay mà người chơi không phải tự thiết kế thêm bất cứ thứ gì!

![Vòng tròn xanh lá: mức dễ](img/greencircle.gif)

Như trên, và sau khi hoàn thành thiết kế, hãy làm một bản mẫu chơi được cho các hệ thống cốt lõi trong vòng dưới một giờ đồng hồ. Trên diễn đàn, hãy liệt kê đầy đủ danh sách các vật liệu đã sử dụng.

![Ô vuông xanh dương: mức vừa](img/bluesquare.gif)

Như trên, và video game được chọn phải là bản chuyển thể từ một game trên hệ máy Atari 2600. Và hãy làm cho nó vui hơn cả bản gốc!

![Kim cương đen: mức khó](img/blackdiamond.gif)

Lần này tôi yêu cầu các bạn hãy **làm đúng mức kinh nghiệm của mình**. Ví dụ, nếu bạn chưa có kinh nghiệm thiết kế game nào trước khoá học này, hãy làm thử thách cơ bản, ngay cả khi bạn đủ khả năng làm các mức khác, và đăng bài vào mục diễn đàn Vòng Tròn Xanh. Bạn hoàn toàn có thể tự mình chinh phục các ràng buộc nâng cao hơn ở nhà, nhưng tôi muốn thử làm theo cách này để xem liệu bạn có nhận được phản hồi chất lượng hơn từ các bạn cùng trình độ hay không. Cảm ơn sự hợp tác của các bạn.

Hãy đăng bài [trên Diễn đàn](http://gamedesignconcepts.aceboard.com/) trước thứ Hai tuần tới. Sau đó, giống như lần trước, hãy tìm ít nhất hai người bạn cùng mức độ khó, và (nếu bạn làm mức Vuông Xanh hoặc Kim Cương Đen) ba người ở mức độ khó thấp hơn liền kề, để đưa ra những phản hồi mang tính xây dựng.

### Thử thách nhỏ

Đây là một việc nhanh gọn khác bạn có thể thử nếu đã hoàn thành hết tất cả các phần trên. Hãy đề xuất một thay đổi luật chơi cho *Battleship* giúp nó hay hơn bản gốc, và tìm cách diễn đạt nó trong vòng dưới 135 ký tự. Đăng lên Twitter kèm thẻ #GDCU. Bạn có hạn đến thứ Hai. Mỗi người tham gia chỉ gửi một thay đổi luật chơi thôi nhé!

### Tài nguyên bổ sung

Dù không phải là bài đọc bắt buộc, tôi vẫn gợi ý hai bài viết này vì sự liên quan của chúng đến chủ đề hôm nay:

- Nhà thiết kế kỳ cựu Raph Koster chia sẻ [danh sách các mảnh ghép game](http://www.raphkoster.com/2005/11/01/how-to-prototype-a-game-in-under-7-days/) của riêng ông vốn hoạt động rất hiệu quả cho việc làm bản mẫu.

- Một [bài viết về làm bản mẫu trên giấy](http://www.gamasutra.com/features/20060508/henderson_01.shtml), được viết hướng tới đối tượng độc giả là các nhà phát triển video game.



# Level 5: Cơ chế và Động lực (dynamics)

<p class="src">Nguyên tác: *Game Design Concepts*, Level 5: Mechanics and Dynamics, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/13/level-5-mechanics-and-dynamics/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Cho tới thời điểm này, chúng ta đã tạo ra rất nhiều game và luật chơi, nhưng chưa bao giờ xem xét điều gì phân biệt một luật chơi *hay* với một luật chơi *dở*. Chúng ta cũng chưa thực sự xem xét các *loại* luật chơi khác nhau tạo nên bảng màu của một nhà thiết kế game. Cũng như chưa bàn về mối quan hệ giữa luật chơi của game và trải nghiệm người chơi. Đó chính là những điều chúng ta sẽ xem xét hôm nay.

### Thông báo khoá học

Hôm nay không có thông báo lớn nào, nhưng để thoả trí tò mò của các bạn, tôi đã tổng hợp một danh sách các tweet cho thử thách lần trước (thêm hoặc đổi một luật chơi cho *Battleship* để game thú vị hơn):

- "Tiết lộ" là một chủ đề phổ biến (chẳng hạn, thay vì bắn một phát, hãy cho biết số phát Trúng trong một vùng 3×3 ô – qua đó biến game từ trò "tôi đang nghĩ tới số nào" thành trò "Minesweeper đối kháng hai người chơi")

- Bỏ qua vài lượt để có một phát bắn lớn hơn (ví dụ: bỏ qua 5 lượt để bắn trúng mọi thứ trong toàn bộ vùng 3×3). Gợi ý ban đầu là một con số chẵn (bỏ qua 9 lượt để dội bom huỷ diệt một vùng vuông 3×3) nhưng lưu ý rằng về mặt chức năng thì cách này không khác nhiều so với việc chỉ bắn từng phát một.

- Giống như cờ vây, nếu bạn bao vây một khu vực bằng một chuỗi phát bắn, tất cả các ô trong khu vực bị bao vây đó cũng bị bắn trúng ngay lập tức (điều này bổ sung yếu tố chấp nhận rủi ro và sự đánh đổi giữa ngắn hạn với dài hạn vào game – bạn sẽ cố gắng chặn một khu vực lớn tốn nhiều lượt nhưng có tỷ lệ số ô bắn trúng trên mỗi lượt hiệu quả, hay tập trung vào các khu vực nhỏ hơn mang lại thông tin tức thì hơn nhưng tính tổng lại thì mất nhiều thời gian hơn?)

- Khi bạn bắn trượt nhưng rơi vào ô nằm cạnh một con tàu của đối phương, đối thủ phải tuyên bố đó là một pha "suýt trúng" (mà không cho bạn biết tàu nằm ở hướng nào), điều này không hẳn giải quyết được khía cạnh đoán mò của bản gốc nhưng ít nhất sẽ đẩy nhanh nhịp chơi nhờ cung cấp thêm thông tin. Một cách khác là với *bất kỳ* phát bắn trượt nào, đối thủ phải cho biết khoảng cách tính theo số ô tới con tàu gần nhất (không chỉ rõ hướng), điều này sẽ cho phép thực hiện một số suy luận logic.

- Bỏ qua (7-X) lượt để đóng lại một con tàu kích cỡ X đã bị phá huỷ. Nếu khu vực bạn đang đóng tàu bị bắn trúng trong thời gian đó, việc đóng lại sẽ bị huỷ bỏ. (Gợi ý ban đầu là bỏ qua X lượt để đóng lại một con tàu kích cỡ X, nhưng thực tế các tàu nhỏ lại nguy hiểm hơn vì khó xác định vị trí hơn, nên tôi đề xuất mối quan hệ tỷ lệ nghịch giữa kích cỡ và chi phí.)

- Mỗi khi bạn đánh chìm một tàu địch, bạn có thể đóng lại một con tàu của mình có cùng kích cỡ đã bị đánh chìm trước đó (điều này tạo ra sự giằng co qua lại, đồng thời gợi ý các chiến thuật thay thế như bắn rải rác ở giai đoạn đầu để đối thủ có ít không gian đóng lại tàu hơn)

- Mỗi ván một lần, tàu Thiết giáp hạm của bạn (tàu cỡ 4 ô) có thể bắn trúng một vùng hình chữ thập (+) gồm 5 ô chỉ trong một lượt; việc dùng kỹ năng này cũng buộc bạn phải đặt một dấu Trúng lên chính tàu Thiết giáp hạm của mình (lưu ý rằng điều này cũng làm lộ vị trí tàu Thiết giáp hạm của bạn, nên có vẻ nó giống một đòn trả đũa khi tàu Thiết giáp hạm của bạn đằng nào cũng sắp chìm)

Chúng ta sẽ quay lại một số ý tưởng này khi nói về các loại quyết định được đưa ra trong một game, vào thứ Hai tới.

### Bài đọc

Tuần này tôi thử một cách mới và đưa một trong các bài đọc lên ngay đầu bài, vì tôi muốn các bạn xem qua tài liệu này trước khi đọc phần còn lại của bài viết.

- *[Khung MDA](http://www.cs.northwestern.edu/~hunicke/MDA.pdf)* của LeBlanc, Hunicke và Zabek. Đây là một trong số ít bài báo học thuật đạt được độ phủ sóng rộng rãi trong ngành công nghiệp game (có lẽ nhờ việc các tác giả đều là những nhà thiết kế game dày dạn kinh nghiệm). Có hai phần trong bài báo này khiến nó thực sự có tầm ảnh hưởng. Phần thứ nhất là khái niệm hoá Cơ chế/Động lực (dynamics)/Thẩm mỹ (MDA), cung cấp một cách tư duy về mối quan hệ giữa luật chơi với trải nghiệm người chơi, cũng như mối quan hệ giữa người chơi và nhà thiết kế. Phần thứ hai cần chú ý là "8 kiểu vui", phần mà chúng ta sẽ quay lại muộn hơn một chút trong khoá học (thứ Năm tuần tới).

### Giờ thì, về cái Khung MDA đó…

LeBlanc *et al.* định nghĩa một game thông qua Cơ chế, Động lực (dynamics), và Thẩm mỹ của nó:

- Cơ chế là từ đồng nghĩa với "luật chơi" của game. Đây là những ràng buộc mà game vận hành bên trong đó. Game được thiết lập như thế nào? Người chơi có thể thực hiện những hành động nào, và những hành động đó có tác động gì lên trạng thái game? Khi nào game kết thúc, và kết cục phân thắng bại được xác định ra sao? Những điều này được định nghĩa bởi cơ chế.

- Động lực (dynamics) mô tả *quá trình chơi* của game khi các luật chơi được đưa vào vận hành. Những chiến thuật nào nảy sinh từ luật chơi? Người chơi tương tác với nhau như thế nào?

- Thẩm mỹ (theo nghĩa của MDA) không chỉ các yếu tố thị giác của game, mà đúng hơn là *trải nghiệm của người chơi* về game: tác động mà động lực (dynamics) tạo ra lên chính người chơi. Game có "vui" không? Quá trình chơi gây ức chế, nhàm chán, hay thú vị? Quá trình chơi có lôi cuốn về mặt cảm xúc hay trí tuệ không?

Trước khi Khung MDA được viết ra, các thuật ngữ "cơ chế" và "động lực (dynamics)" đã được sử dụng phổ biến trong giới thiết kế. Thuật ngữ "thẩm mỹ" theo nghĩa này thì chưa, nhưng đã được dùng nhiều hơn trong những năm gần đây.

### Quy trình Thiết kế

Sau khi đã nắm rõ các định nghĩa, tại sao điều này lại quan trọng? Đây là một trong những điểm mấu chốt của bài báo MDA. Nhà thiết kế game chỉ trực tiếp tạo ra Cơ chế. Động lực (dynamics) nảy sinh từ Cơ chế, và Thẩm mỹ phát sinh từ Động lực (dynamics). Nhà thiết kế game có thể *muốn* thiết kế trải nghiệm chơi, hoặc ít nhất đó có thể là mục tiêu tối hậu mà nhà thiết kế hướng tới… nhưng với tư cách là nhà thiết kế, chúng ta bị giới hạn ở việc xây dựng luật chơi cho game và hy vọng rằng trải nghiệm mong muốn sẽ nảy sinh từ các luật chơi của mình.

Đây là lý do thiết kế game đôi khi được gọi là một **bài toán thiết kế bậc hai**: bởi vì chúng ta không định nghĩa giải pháp, mà định nghĩa thứ tạo ra một thứ khác để thứ đó tạo ra giải pháp. **Đây là lý do thiết kế game rất khó**. Hoặc ít nhất, đó là một lý do. Thiết kế không chỉ là việc nghĩ ra một "Ý tưởng Vĩ đại" cho một game; mà là việc nghĩ ra một bộ luật chơi sẽ hiện thực hoá ý tưởng đó, khi hai phần ba sản phẩm cuối cùng (Động lực (dynamics) và Thẩm mỹ) không nằm dưới sự kiểm soát trực tiếp của chúng ta.

### Quy trình Chơi

Các nhà thiết kế bắt đầu từ Cơ chế và lần theo chúng khi chúng phát triển hướng ra ngoài thành Thẩm mỹ. Bạn có thể hình dung một game như một khối cầu, với Cơ chế ở phần lõi, Động lực (dynamics) bao quanh chúng, và Thẩm mỹ nằm ở bề mặt, mỗi lớp phát triển từ lớp nằm bên trong nó. Một điều mà các tác giả của MDA chỉ ra là đây *không phải* cách game được cảm nhận từ góc nhìn của người chơi.

Người chơi nhìn thấy bề mặt trước tiên – tức Thẩm mỹ. Họ có thể *nhận thức* được Cơ chế và Động lực (dynamics), nhưng thứ thực sự tạo ấn tượng tức thì và dễ hiểu nhất chính là Thẩm mỹ. Đây là lý do tại sao, ngay cả khi hoàn toàn không có kiến thức hay đào tạo về thiết kế game, *bất kỳ ai* cũng có thể chơi một game và cho bạn biết họ có đang thấy vui hay không. Họ có thể không diễn đạt được *tại sao* họ thấy vui hay *điều gì* làm cho game "hay" hoặc "dở"… nhưng bất kỳ ai cũng có thể nói ngay cho bạn biết một game khiến họ cảm thấy thế nào.

Nếu một người chơi dành đủ thời gian với một game, họ có thể học cách trân trọng Động lực (dynamics) của game và lúc này trải nghiệm của họ phát sinh từ đó. Họ có thể nhận ra mình thích hay không thích một game vì những kiểu tương tác cụ thể mà họ có với game và/hoặc những người chơi khác. Và nếu người chơi dành nhiều thời gian hơn nữa cho game đó, cuối cùng họ có thể nắm bắt Cơ chế đủ vững để thấy được Động lực (dynamics) đang nảy sinh từ chúng như thế nào.

Nếu một game là một khối cầu được thiết kế từ trong ra ngoài, thì nó lại được *chơi* từ ngoài vào trong. Và theo tôi, đây là một trong những điểm then chốt của MDA. Nhà thiết kế tạo ra Cơ chế và mọi thứ tuôn chảy hướng ra ngoài từ đó. Người chơi trải nghiệm Thẩm mỹ và sau đó trải nghiệm của họ chảy hướng vào trong. Là nhà thiết kế, chúng ta phải nhận thức được **cả hai** cách tương tác này với một game. Nếu không, chúng ta rất dễ tạo ra những game vui cho nhà thiết kế nhưng lại không vui cho người chơi.

### Một ví dụ về MDA trong thực tế

Tôi đã nhắc đến khái niệm "spawn camping" ở phần trước của khoá học này, như một ví dụ về việc những người chơi với các bộ luật ngầm khác nhau có thể buông lời cáo buộc "gian lận" đối với một hành vi vốn dĩ được luật chơi của game cho phép về mặt kỹ thuật. Hãy cùng phân tích điều này trong bối cảnh của MDA.

Trong một video game Bắn súng Góc nhìn Thứ nhất, một cơ chế phổ biến là người chơi có các "điểm hồi sinh" – những vị trí cố định trên bản đồ nơi họ xuất hiện trở lại sau khi bị hạ gục. Điểm hồi sinh là một **cơ chế**. Điều này dẫn đến **động lực (dynamics)** là một người chơi có thể ngồi ngay cạnh điểm hồi sinh và lập tức hạ gục bất kỳ ai vừa mới hồi sinh. Và cuối cùng, **thẩm mỹ** nhiều khả năng sẽ là sự ức chế trước viễn cảnh vừa quay lại cuộc chơi đã bị hạ gục ngay lập tức.

Giả sử bạn đang thiết kế một game FPS mới và nhận thấy thẩm mỹ ức chế này trong game của mình, và bạn muốn sửa điều này để game bớt gây ức chế hơn. Bạn không thể đơn giản thay đổi thẩm mỹ của game để "làm cho nó vui hơn" – đó có thể là mục tiêu của bạn, nhưng không phải thứ nằm dưới sự kiểm soát trực tiếp của bạn. Bạn thậm chí không thể thay đổi trực tiếp động lực (dynamics) spawn camping; bạn không thể bảo người chơi cách tương tác với game của mình, ngoại trừ thông qua cơ chế. Vì vậy thay vào đó, bạn phải thay đổi cơ chế của game – có thể bạn thử cho người chơi hồi sinh ở các vị trí ngẫu nhiên thay vì các khu vực cố định – và sau đó bạn hy vọng rằng thẩm mỹ mong muốn sẽ nảy sinh từ thay đổi cơ chế của bạn.

Làm sao bạn biết thay đổi của mình có hiệu quả hay không? Playtest, dĩ nhiên rồi!

Làm sao bạn biết phải thực hiện thay đổi *gì*, nếu tác động của các thay đổi cơ chế khó đoán trước đến vậy? Chúng ta sẽ đi vào một số mẹo và thủ thuật cơ bản ở gần cuối khoá học này. Hiện tại, cách rõ ràng nhất là trực giác của nhà thiết kế. Bạn càng luyện tập nhiều, càng thiết kế nhiều game, càng thực hiện nhiều thay đổi luật chơi rồi playtest và quan sát tác động từ các thay đổi của mình, bạn sẽ càng giỏi hơn trong việc đưa ra những thay đổi đúng đắn khi nhận thấy vấn đề… và thỉnh thoảng, thậm chí tạo ra được cơ chế đúng đắn ngay từ đầu. Có rất ít thứ thay thế được kinh nghiệm… điều mà, nhân tiện đây, chính là lý do tại sao phần lớn khoá học này yêu cầu bạn nhấc mông lên và bắt tay vào làm game :).

### "Nếu máy tính hoặc nhà thiết kế game thấy vui hơn người chơi, bạn đã phạm phải một sai lầm khủng khiếp."

Đây có vẻ là thời điểm thích hợp nhất để trích dẫn nhà thiết kế game Sid Meier. Lời cảnh báo của ông rõ ràng hướng tới các nhà thiết kế video game, nhưng cũng áp dụng dễ dàng không kém cho các dự án phi kỹ thuật số. Đó là lời nhắc nhở rằng chúng ta thiết kế Cơ chế của game, và việc thiết kế Cơ chế rất vui đối với chúng ta. Nhưng thứ vui đối với *người chơi* của chúng ta *không phải* là Cơ chế. Một sai lầm thiết kế phổ biến là tạo ra những luật chơi rất thú vị khi sáng tạo, nhưng không nhất thiết chuyển hoá thành lối chơi thú vị. Hãy luôn nhớ rằng bạn đang tạo ra game cho người chơi chứ không phải cho chính mình.

### Cơ chế, Động lực (dynamics) và Độ phức tạp

Nhìn chung, việc bổ sung thêm cơ chế, hệ thống mới, đối tượng game bổ sung, và những cách thức mới để các đối tượng tương tác với nhau (hoặc để người chơi tương tác với game) sẽ dẫn đến độ phức tạp cao hơn trong động lực (dynamics) của game. Ví dụ, hãy so sánh cờ vua và *Checkers*. Cờ vua có sáu loại quân cờ (thay vì hai) và số lượng hành động mỗi quân có thể thực hiện nhiều hơn, nên rốt cuộc nó có chiều sâu chiến thuật lớn hơn.

Độ phức tạp cao hơn là tốt hay xấu? Tuỳ trường hợp. *Tetris* là một game rất đơn giản nhưng vẫn cực kỳ thành công. *Advanced Squad Leader* là một game phức tạp đến kinh ngạc, nhưng vẫn có thể coi là thành công xét trên đúng bản chất của nó. Một số game đơn giản đến mức không còn vui nữa khi vượt qua một độ tuổi nhất định, như *Tic-Tac-Toe*. Những game khác lại quá phức tạp so với mức cần thiết của chính nó, và sẽ hay hơn nếu các hệ thống của chúng được đơn giản hoá và tinh gọn hơn một chút (tôi tình cờ nghĩ như vậy về board game *Agricola*; tôi chắc rằng bạn có thể đưa ra các ví dụ từ chính trải nghiệm của mình).

Các cơ chế phức tạp hơn có *luôn luôn* dẫn đến động lực (dynamics) phức tạp hơn không? Không – có những trường hợp các cơ chế rất đơn giản lại tạo ra độ phức tạp tột bậc (như trường hợp của cờ vua). Và có những trường hợp khác mà cơ chế cực kỳ rắc rối, nhưng động lực (dynamics) lại đơn giản (hãy tưởng tượng một phiên bản chỉnh sửa của card game trẻ em *War* mà không chỉ dừng lại ở việc so sánh các con số, mà còn phải tra cứu trên các bảng "phân giải giao tranh" phức tạp). Cách tốt nhất để đo lường độ phức tạp, như bạn có thể đã đoán ra, là chơi thử game.

### Vòng phản hồi

Một loại động lực (dynamics) thường thấy trong game và xứng đáng được đặc biệt chú ý được gọi là **vòng phản hồi**. Có hai loại là **vòng phản hồi dương** và **vòng phản hồi âm**. Các thuật ngữ này được mượn từ các lĩnh vực khác như hệ thống điều khiển và sinh học, và chúng mang ý nghĩa trong game y hệt như ý nghĩa ở những lĩnh vực khác.

Một vòng phản hồi dương có thể được hình dung như một mối quan hệ **củng cố**. Một điều gì đó xảy ra khiến chính điều đó lại xảy ra lần nữa, rồi lại khiến nó xảy ra thêm lần nữa, mạnh hơn qua mỗi lần lặp – giống như một quả cầu tuyết bắt đầu nhỏ xíu trên đỉnh đồi và ngày càng lớn hơn, nhanh hơn khi lăn xuống và cuốn thêm nhiều tuyết.

Lấy ví dụ, có một game bắn súng tương đối ít người biết trên hệ máy NES tên là *The Guardian Legend*. Sau khi phá đảo game, bạn sẽ mở khoá được một chế độ chơi phụ đặc biệt. Trong chế độ này, bạn được thưởng các vật phẩm tăng sức mạnh ở cuối mỗi màn dựa trên điểm số của mình: điểm càng cao, bạn càng nhận được nhiều vật phẩm tăng sức mạnh cho màn tiếp theo. Đây là một vòng phản hồi dương: nếu bạn đạt điểm cao, nó cho bạn nhiều vật phẩm tăng sức mạnh hơn, giúp bạn dễ dàng đạt điểm cao hơn nữa ở màn kế tiếp, từ đó lại cho bạn nhiều vật phẩm tăng sức mạnh hơn nữa, cứ thế tiếp diễn.

Lưu ý rằng trong trường hợp này, điều ngược lại cũng đúng. Giả sử bạn đạt điểm thấp. Khi đó bạn nhận được ít vật phẩm tăng sức mạnh hơn ở cuối màn đó, khiến bạn khó chơi tốt ở màn tiếp theo hơn, đồng nghĩa với việc bạn có thể sẽ đạt điểm thấp hơn nữa, cứ thế cho đến khi bạn bị tụt lại quá xa đến mức gần như không thể đi tiếp được nữa.

Điều thường gây nhầm lẫn cho mọi người là *cả hai* kịch bản này đều là vòng phản hồi *dương*. Điều này có vẻ phản trực giác; ví dụ thứ hai trông rất "tiêu cực" (âm), vì người chơi đang chơi kém và nhận được ít phần thưởng hơn. Nó mang tính "dương" theo nghĩa là các tác động tăng dần về cường độ qua mỗi lần lặp.

Có ba tính chất của vòng phản hồi dương mà các nhà thiết kế game nên lưu ý:

- Chúng có xu hướng làm mất ổn định game, khi một người chơi ngày càng vượt lên xa hơn (hoặc tụt lại xa hơn).

- Chúng khiến game kết thúc nhanh hơn.

- Chúng đặt trọng tâm vào giai đoạn đầu game, vì tác động của các quyết định đầu game được khuếch đại theo thời gian.

Các vòng phản hồi thường có hai bước (như trong ví dụ *The Guardian Legend* của tôi) nhưng chúng có thể có nhiều bước hơn. Ví dụ, một số game Chiến thuật Thời gian Thực có một vòng phản hồi dương gồm bốn bước: người chơi khám phá bản đồ, điều này giúp họ tiếp cận nhiều tài nguyên hơn, giúp họ mua công nghệ tốt hơn, giúp họ xây dựng các đơn vị quân mạnh hơn, giúp họ khám phá hiệu quả hơn (giúp họ tiếp cận nhiều tài nguyên hơn… và chu kỳ lặp lại). Do đó, việc phát hiện ra một vòng phản hồi dương không phải lúc nào cũng dễ dàng.

Dưới đây là một số ví dụ khác về vòng phản hồi dương mà có thể bạn đã quen thuộc:

- Hầu hết các game "4X", chẳng hạn như dòng *Civilization* và *Master of Orion*, thường được xây dựng xoay quanh các vòng phản hồi dương. Khi bạn phát triển nền văn minh của mình, nó cho phép bạn tạo ra tài nguyên nhanh hơn, từ đó giúp bạn phát triển nhanh hơn. Đến lúc bạn thực sự bắt đầu xung đột với đối thủ, một người chơi thường đã vượt lên quá xa đến nỗi cuộc đối đầu không còn nhiều tính cạnh tranh nữa, bởi vì vòng phản hồi dương cốt lõi vận hành game đồng nghĩa với việc ai vượt lên trước từ sớm sẽ bỏ xa đối thủ *hơn rất nhiều* ở giai đoạn cuối game.

- Các board game lấy việc xây dựng phát triển làm cơ chế chính, chẳng hạn như *Settlers of Catan*. Trong những game này, người chơi dùng tài nguyên để cải thiện khả năng sản xuất tài nguyên của mình, điều này mang lại cho họ nhiều tài nguyên hơn.

- Môn thể thao vận động *Rugby* có một vòng phản hồi dương nhỏ: khi một đội ghi điểm, họ lại là đội cầm bóng bắt đầu lại, điều này khiến khả năng họ ghi điểm lần nữa cao hơn một chút. Lợi thế do đó được trao cho đội vừa giành được lợi thế. Điều này trái ngược với hầu hết các môn thể thao khác, vốn trao bóng cho đội đối phương sau một pha ghi điểm thành công.

Vòng phản hồi âm, đúng như dự đoán, trái ngược với vòng phản hồi dương ở hầu hết mọi khía cạnh. Một vòng phản hồi âm là một mối quan hệ cân bằng. Khi một điều gì đó xảy ra trong game (chẳng hạn như một người chơi giành được lợi thế trước những người khác), vòng phản hồi âm sẽ khiến chính điều đó khó xảy ra lần nữa hơn. Nếu một người chơi vươn lên dẫn đầu, vòng phản hồi âm sẽ giúp các đối thủ dễ bắt kịp hơn (và khiến người chơi đang thắng khó nới rộng khoảng cách dẫn trước của họ hơn).

Lấy ví dụ, hãy xét một game đua xe "phong cách Kart" như *Mario Kart*. Trong các game đua xe, quá trình chơi sẽ thú vị hơn nếu người chơi ở giữa một nhóm xe thay vì bỏ xa tít phía trước hoặc tụt lại tít phía sau một mình (suy cho cùng, có nhiều tương tác hơn nếu đối thủ ở gần bên). Kết quả là, tiêu chuẩn *mặc định* trong thể loại này là thêm vào một vòng phản hồi âm: khi người chơi vượt lên trước cả đoàn, các đối thủ bắt đầu gian lận, nhặt được các vật phẩm tăng sức mạnh xịn hơn và có những cú bứt tốc phi lý để giúp chúng đuổi kịp. Điều này khiến người chơi khó duy trì hoặc nới rộng vị trí dẫn đầu hơn. Vòng phản hồi cụ thể này đôi khi được gọi là "rubber-banding" (kéo dây thun) vì những chiếc xe hành xử như thể chúng được nối với nhau bằng dây thun, kéo cả người dẫn đầu lẫn kẻ tụt hậu về lại giữa đoàn đua.

Tương tự, điều ngược lại cũng đúng. Nếu người chơi tụt lại phía sau, họ sẽ nhặt được các vật phẩm tăng sức mạnh xịn hơn và các đối thủ sẽ chạy chậm lại để cho phép người chơi đuổi kịp. Điều này khiến một người chơi đang ở phía sau khó bị tụt lại xa hơn. Một lần nữa, cả hai trường hợp này đều là ví dụ về vòng phản hồi *âm*; từ "âm" ám chỉ thực tế là một động lực (dynamics) trở nên yếu đi qua mỗi lần lặp, và không liên quan gì đến việc nó có tác động tích cực hay tiêu cực lên vị thế của người chơi trong game.

Vòng phản hồi âm cũng có ba tính chất quan trọng:

- Chúng có xu hướng làm ổn định game, khiến người chơi có xu hướng tụ lại về phía giữa đoàn.

- Chúng khiến game kéo dài lâu hơn.

- Chúng đặt trọng tâm vào giai đoạn cuối game, vì các quyết định đầu game bị giảm dần tác động theo thời gian.

Một số ví dụ về vòng phản hồi âm:

- Hầu hết các môn thể thao vận động như *Football* và bóng rổ, nơi sau khi đội của bạn ghi điểm, bóng được giao cho đội đối phương và sau đó họ được trao cơ hội ghi điểm. Điều này khiến một đội đơn lẻ khó có thể cứ thế ghi điểm liên tục hết lần này đến lần khác.

- Board game *Starfarers of Catan* có một vòng phản hồi âm mà ở đó mọi người chơi có ít hơn một số điểm chiến thắng nhất định sẽ nhận được một tài nguyên miễn phí vào đầu lượt của họ. Ở giai đoạn đầu, điều này tác động đến tất cả người chơi và đẩy nhanh nhịp đầu game. Về sau trong ván đấu, khi một số người chơi vượt lên và vượt qua ngưỡng điểm chiến thắng, những người chơi tụt lại phía sau tiếp tục nhận được tài nguyên thưởng. Điều này giúp những người chơi đang bám đuổi dễ bắt kịp hơn.

- Ông nội tôi là một người chơi cờ vua khá cừ, nhìn chung giỏi hơn các con của ông mà ông dạy chơi. Để tăng thêm thử thách, ông đã nghĩ ra một luật: nếu ông thắng một ván, lần chơi tiếp theo, đối thủ của ông có thể nhấc bỏ một quân cờ của ông khỏi bàn cờ ngay đầu ván (đầu tiên là một quân tốt, rồi hai quân tốt, rồi một quân mã hoặc tượng, và cứ thế tiếp tục nếu đứa trẻ vẫn thua). Mỗi lần ông nội tôi thắng, ván tiếp theo sẽ thử thách hơn đối với ông, khiến khả năng cuối cùng ông bắt đầu thua cao hơn.

### Sử dụng Vòng phản hồi

Vòng phản hồi là tốt hay xấu? Chúng ta nên cố gắng đưa chúng vào, hay nên tránh chúng? Như với hầu hết các khía cạnh của thiết kế game, điều đó tuỳ thuộc vào tình huống. Đôi khi, nhà thiết kế sẽ chủ ý thêm vào các cơ chế gây ra vòng phản hồi. Những lần khác, một vòng phản hồi được phát hiện ra trong lúc chơi và nhà thiết kế phải quyết định xem nên làm gì (nếu có) với nó.

Vòng phản hồi dương có thể khá hữu ích. Chúng kết thúc game nhanh chóng khi một người chơi bắt đầu nổi lên là người chiến thắng, mà không khiến giai đoạn cuối game trở thành một màn kéo dài lê thê. Mặt khác, vòng phản hồi dương có thể gây ức chế cho những người chơi đang cố gắng bắt kịp người dẫn đầu và bắt đầu cảm thấy như họ không còn cơ hội nào nữa.

Vòng phản hồi âm cũng có thể hữu ích, ví dụ như để ngăn chặn một chiến thuật áp đảo từ sớm và giữ cho người chơi cảm thấy như họ luôn có cơ hội chiến thắng. Mặt khác, chúng cũng có thể gây ức chế, vì những người chơi làm tốt ở giai đoạn đầu có thể cảm thấy như mình đang bị trừng phạt vì đã thành công, đồng thời cảm thấy như những người chơi tụt lại phía sau dường như lại được thưởng vì chơi kém.

Điều gì làm cho một vòng phản hồi cụ thể trở nên "tốt" hay "xấu" dưới góc nhìn người chơi? Điều này còn gây tranh cãi, nhưng tôi nghĩ phần lớn nằm ở cảm nhận của người chơi về sự công bằng. Nếu người chơi có cảm giác như game đang can thiệp một cách giả tạo để giúp một người chơi thắng khi họ không xứng đáng, nó có thể bị người chơi nhìn nhận tiêu cực. Làm sao bạn biết người chơi sẽ cảm nhận game như thế nào? Playtest, dĩ nhiên rồi.

### Loại bỏ Vòng phản hồi

Giả sử bạn nhận diện được một vòng phản hồi trong game của mình và muốn loại bỏ nó. Bạn làm điều này bằng cách nào? Có hai cách.

Cách thứ nhất là ngắt chính vòng phản hồi đó. Tất cả các vòng phản hồi (dương và âm) đều có ba thành phần:

- Một "bộ cảm biến" theo dõi trạng thái game;

- Một "bộ so sánh" quyết định xem có hành động hay không dựa trên giá trị được theo dõi bởi bộ cảm biến;

- Một "bộ kích hoạt" chỉnh sửa trạng thái game khi bộ so sánh quyết định làm vậy.

Ví dụ, trong ví dụ về vòng phản hồi âm của game đua xe kart ở trên, "bộ cảm biến" là việc người chơi đang dẫn trước hay tụt sau bao xa so với phần còn lại của đoàn đua; "bộ so sánh" kiểm tra xem người chơi có đang vượt trước hoặc tụt sau xa hơn một giá trị ngưỡng nhất định hay không; và "bộ kích hoạt" khiến các xe đối thủ tăng tốc hoặc giảm tốc tương ứng, nếu người chơi ở quá xa phía trước hoặc phía sau. Tất cả những thứ này có thể hợp thành một cơ chế duy nhất ("Nếu người chơi bỏ xa tất cả đối thủ hơn 300 mét, nhân tốc độ của mọi người khác lên 150%"). Trong các trường hợp khác có thể có ba cơ chế riêng biệt trở lên gây ra vòng phản hồi, và việc thay đổi bất kỳ cơ chế nào trong số đó sẽ làm biến đổi bản chất của vòng lặp.

Bằng cách nhận thức được các cơ chế gây ra vòng phản hồi, bạn có thể phá vỡ các tác động đó bằng cách loại bỏ bộ cảm biến, thay đổi hoặc loại bỏ bộ so sánh, hoặc chỉnh sửa hoặc loại bỏ tác động của bộ kích hoạt. Quay trở lại ví dụ *The Guardian Legend* của chúng ta (nhiều điểm hơn = nhiều vật phẩm tăng sức mạnh hơn cho màn tiếp theo), bạn có thể vô hiệu hoá vòng phản hồi dương bằng cách chỉnh sửa bộ cảm biến (đo lường một thứ khác ngoài điểm số… một thứ không tăng tỷ lệ thuận với mức độ mạnh lên của người chơi), hoặc thay đổi bộ so sánh (bằng cách thay đổi mức điểm yêu cầu sao cho các vật phẩm tăng sức mạnh về sau tốn ngày càng nhiều điểm hơn, bạn có thể đảm bảo rằng ngay cả những người chơi giỏi nhất cuối cùng cũng sẽ tụt lại sau đường cong sức mạnh, dẫn đến giai đoạn cuối game khó khăn hơn), hoặc thay đổi bộ kích hoạt (có thể người chơi nhận vật phẩm tăng sức mạnh thông qua một phương thức hoàn toàn khác, chẳng hạn như nhận một bộ vật phẩm tăng sức mạnh cố định ở cuối mỗi màn, hoặc tìm thấy chúng ở giữa màn chơi).

Nếu bạn không muốn loại bỏ vòng phản hồi khỏi game nhưng lại muốn giảm bớt tác động của nó, một giải pháp thay thế là thêm vào *một vòng phản hồi khác* thuộc loại đối nghịch. Một lần nữa quay lại ví dụ đua xe kart, nếu bạn muốn giữ vòng phản hồi âm "rubber-banding", bạn có thể thêm một vòng phản hồi dương để đối trọng lại nó. Ví dụ, nếu các xe đối thủ được tăng tốc khi người chơi dẫn trước, có lẽ người chơi cũng có thể chạy nhanh hơn, dẫn đến tình huống việc dẫn đầu làm cho toàn bộ cuộc đua diễn ra nhanh hơn (nhưng không mang lại lợi thế hay bất lợi cho bất kỳ ai). Hoặc có thể người chơi dẫn đầu có thể nhặt được các vật phẩm tăng sức mạnh tốt hơn để bù đắp cho lợi thế tốc độ mới của đối thủ.

**Sự nảy sinh**

Một động lực (dynamics) khác mà các nhà thiết kế game nên biết được gọi là **lối chơi tự nảy sinh** (hoặc **độ phức tạp tự nảy sinh**, hay đơn giản là **sự nảy sinh**). Tôi thấy đây là một khái niệm khó mô tả trong các lớp học của mình, nên tôi rất hoan nghênh các góc nhìn khác về cách giảng dạy nó. Nhìn chung, sự nảy sinh mô tả một game có các cơ chế đơn giản nhưng động lực (dynamics) lại phức tạp. "Độ phức tạp tự nảy sinh" có thể được dùng để mô tả *bất kỳ* hệ thống nào có bản chất này, kể cả những thứ không phải là game.

Một số ví dụ về sự nảy sinh từ thế giới bên ngoài game:

- Trong tự nhiên, các đàn côn trùng (như kiến và ong) thể hiện hành vi phức tạp đến mức trông chúng thông minh như thể có một "trí tuệ bầy đàn" (được rất nhiều tác giả khoa học viễn tưởng khai thác). Thực tế, mỗi cá thể côn trùng chỉ đang tuân theo bộ quy tắc cực kỳ đơn giản của riêng mình, và chỉ khi tổng hợp lại thì cả đàn mới biểu hiện những hành vi phức tạp.

- [Conway’s Game of Life](http://en.wikipedia.org/wiki/Conway%27s_Game_of_Life), dù thực chất không phải là một "game" theo hầu hết các định nghĩa trong khoá học này, là một bộ quy tắc tuần tự đơn giản để mô phỏng sự sống tế bào trên một lưới ô vuông. Mỗi ô hoặc là "sống" hoặc là "chết" ở lượt hiện tại. Để chuyển sang lượt tiếp theo, tất cả các ô sống nằm cạnh không hoặc một ô sống khác sẽ bị chết (do cô lập), và các ô sống nằm cạnh bốn ô sống khác trở lên cũng bị chết (do quá tải); tất cả các ô chết nằm cạnh chính xác ba ô sống sẽ được "sinh ra" và chuyển thành ô sống ở lượt kế tiếp; và bất kỳ ô nào nằm cạnh chính xác hai ô sống thì giữ nguyên trạng thái như cũ. Chỉ có bấy nhiêu quy tắc thôi. Bạn bắt đầu với một thiết lập ban đầu tuỳ chọn, rồi biến đổi bàn cờ để xem điều gì xảy ra. Ấy vậy mà bạn có thể thu được những hành vi phức tạp đến khó tin: các cấu trúc có thể di chuyển, đột biến, sinh ra các cấu trúc mới, và vô số thứ khác nữa.

- [Thuật toán của Boid](http://www.red3d.com/cwr/boids/), một cách để mô phỏng hành vi đám đông và bay theo đàn được sử dụng trong một số phim đồ hoạ máy tính cũng như trong game. Chỉ có ba quy tắc đơn giản mà mỗi cá thể trong đàn phải tuân theo. Thứ nhất, nếu có nhiều đồng loại ở một phía của bạn và ít ở phía bên kia, nghĩa là có lẽ bạn đang ở rìa đàn; hãy di chuyển về phía đồng loại. Thứ hai, nếu bạn ở quá gần đồng loại, hãy nhường không gian cho chúng để không chen lấn. Thứ ba, điều chỉnh tốc độ và hướng đi của bạn theo mức trung bình của các đồng loại ở gần. Từ ba quy tắc này bạn có thể tạo ra hành vi đám đông khá phức tạp, chi tiết và chân thực.

Dưới đây là một số ví dụ về lối chơi tự nảy sinh:

- Trong các game đối kháng như dòng *Street Fighter* hoặc *Tekken*, các chuỗi "combo" phát sinh từ sự va chạm của một vài quy tắc đơn giản: đánh trúng bằng một số đòn tấn công nhất định sẽ làm đối thủ choáng trong chốc lát khiến họ không thể phản đòn, và các đòn tấn công khác có thể được tung ra đủ nhanh để đánh trúng trước khi đối thủ hồi phục. Các nhà thiết kế có thể chủ ý hoặc không chủ ý đưa combo vào game của họ (những ví dụ đầu tiên là không hề có chủ ý, và thực tế là phải sau khi game phát hành một thời gian người ta mới phát hiện ra), nhưng chính cơ chế làm choáng và tốc độ ra đòn đã tạo nên những chuỗi chiêu thức phức tạp không thể đỡ được sau khi đòn đầu tiên trong chuỗi đánh trúng.

- Trong môn thể thao bóng rổ, khái niệm "nhồi bóng" ban đầu không nằm rõ ràng trong luật chơi. Theo văn bản gốc, nhà thiết kế vốn định cho môn này chơi tương tự như cách chơi *Ultimate Frisbee*: người chơi cầm bóng không được phép di chuyển, và phải hoặc ném bóng về phía rổ (để cố ghi điểm), hoặc "chuyền" bóng cho đồng đội (qua không trung hoặc đập bóng nảy xuống sàn). Đơn giản là không có điều luật nào cấm một người chơi tự chuyền bóng cho chính mình.

- Các thế khai cuộc kinh điển trong cờ vua. Luật chơi của game này khá đơn giản, chỉ với sáu loại quân cờ khác nhau và một vài nước đi đặc biệt, nhưng một hệ thống các nước khai cuộc phổ biến đã nảy sinh từ việc chơi đi chơi lại nhiều lần.

Tại sao chúng ta lại quan tâm đến các động lực (dynamics) tự nảy sinh? Nó thường được khao khát vì những lý do thực tế, đặc biệt là trong thế giới video game, bởi vì bạn có thể thu được rất nhiều lối chơi đa dạng và có chiều sâu từ các cơ chế tương đối đơn giản. Trong video game (và ở mức độ ít hơn là board game), thứ phải lập trình triển khai chính là *cơ chế*. Nếu bạn đang lập trình một video game, lối chơi tự nảy sinh mang lại cho bạn tỷ lệ số giờ chơi trên mỗi dòng code cực kỳ hời. Chính vì khả năng tiết kiệm chi phí bề ngoài này, "sự nảy sinh" như một từ khoá thời thượng đã từng làm mưa làm gió vài năm trước, và tôi vẫn thỉnh thoảng nghe nhắc tới nó.

Điều quan trọng cần lưu ý là sự nảy sinh không phải lúc nào cũng nằm trong kế hoạch, và xét cho cùng thì không phải lúc nào cũng đáng mong muốn. Dưới đây là hai ví dụ về sự nảy sinh, đều từ dòng game *Grand Theft Auto*, nơi lối chơi tự nảy sinh ngoài ý muốn đã dẫn đến những kết quả gây tranh cãi:

- Hãy xem xét hai quy tắc này. Thứ nhất, lái xe cán qua người đi bộ khiến họ làm rơi số tiền họ đang mang theo. Thứ hai, thuê gái mại dâm giúp hồi đầy máu cho người chơi, nhưng làm người chơi tốn tiền. Từ hai quy tắc không liên quan này, chúng ta có được chiến thuật tự nảy sinh được gọi một cách trìu mến là "chiêu lợi dụng gái mại dâm": ngủ với gái mại dâm, sau đó lái xe cán qua cô ta để lấy lại số tiền bạn đã chi. Điều này đã gây ra một vụ bê bối nhỏ trên báo chí thời bấy giờ, từ những người diễn giải động lực (dynamics) này như một thiết kế có chủ đích nhằm tôn vinh bạo lực đối với người hành nghề mại dâm. Chỉ nói đơn giản rằng "đó là lối chơi tự nảy sinh!" là không đủ để giải thích cho người ngoại đạo hiểu tại sao điều này không phải là chủ ý.

- Có lẽ buồn cười hơn là sự kết hợp của hai quy tắc khác. Thứ nhất, nếu người chơi gây sát thương cho một người qua đường vô tội, người đó sẽ (một cách dễ hiểu) tự vệ bằng cách tấn công lại người chơi. Thứ hai, nếu một phương tiện chịu đủ sát thương, cuối cùng nó sẽ phát nổ, gây sát thương cho mọi thứ xung quanh (và dĩ nhiên, suýt giết chết người lái). Hai điều này dẫn đến kịch bản cực kỳ phi thực tế sau: một người chơi, đang lái chiếc xe hư hỏng nặng, đâm sầm gần một nhóm người qua đường. Chiếc xe phát nổ. Người chơi bò ra khỏi đống đổ nát, thoi thóp… cho đến khi đám đông "người tốt bụng" gần đó quyết định rằng người chơi đã làm họ bị thương từ vụ nổ, và cả đám xông vào đánh hội đồng kết liễu người chơi luôn!

Như bạn có thể thấy, sự nảy sinh không phải lúc nào cũng là điều tốt. Sâu xa hơn, việc phát triển một game có các đặc tính tự nảy sinh không *nhất thiết* là rẻ hơn. Do bản chất phức tạp của động lực (dynamics), các game tự nảy sinh đòi hỏi phải playtest và lặp nhiều hơn hẳn so với các game có mối quan hệ trực diện hơn giữa cơ chế và động lực (dynamics). Một game có sự nảy sinh có thể dễ lập trình hơn, nhưng lại khó thiết kế hơn nhiều; không hề có chuyện tiết kiệm chi phí, mà đúng hơn là một sự *chuyển dịch* chi phí từ lập trình viên sang nhà thiết kế game.

### Từ Sự nảy sinh đến Tính chủ đích

Tính chủ đích của người chơi, khái niệm từ *Formal Abstract Design Tools* của Church được nhắc đến ở phần trước của khoá học này, có liên quan theo một số cách với sự nảy sinh. Nhìn chung, bạn tạo ra sự nảy sinh bằng cách có nhiều hệ thống nhỏ, đơn giản, kết nối với nhau. Nếu người chơi có thể hiểu ra các hệ thống này và sử dụng chúng để tạo thành những chuỗi sự kiện phức tạp một cách có chủ đích, đó là một cách để đạt được mức độ chủ đích cao hơn từ người chơi.

### Một Bài đọc khác

- *[Thiết kế để Thúc đẩy Lối chơi Có chủ đích](http://clicknothing.typepad.com/Design/hockingc_GDC06_Intentionality.zip) *của Clint Hocking. Đây là một bài giảng trực tiếp tại GDC năm 2006, nhưng Clint đã hào phóng chia sẻ công khai các slide Powerpoint và ghi chú diễn giả của mình để tải về từ blog của anh ấy. Tài liệu này đề cập đến khái niệm tính chủ đích của người chơi và mối liên hệ của nó với sự nảy sinh, hay hơn nhiều so với những gì tôi có thể trình bày ở đây. Đường link dẫn đến một tệp Zip chứa một số tệp bên trong; hãy bắt đầu với tệp Powerpoint và tệp Word đi kèm, và bài thuyết trình sẽ chỉ rõ khi nào cần dùng đến các thứ khác như video. Tôi xin cảnh báo trước rằng, giống như nhiều nhà phát triển video game khác, Clint có xu hướng dùng khá nhiều từ ngữ thô tục; ngoài ra, bài thuyết trình mở đầu bằng một câu chuyện cười về Chúa Jesus và Moses. Tốt nhất bạn nên bỏ qua tài liệu này nếu đang ở cạnh những người dễ bị xúc phạm bởi những thứ như vậy.

### Bài học Rút ra

Điều quan trọng nhất cần ghi nhớ từ buổi học hôm nay là thiết kế game không phải là một công việc tầm thường. Nó khó, chủ yếu là do bản chất của MDA. Nhà thiết kế tạo ra luật chơi, luật chơi tạo ra quá trình chơi, quá trình chơi tạo ra trải nghiệm người chơi. Mỗi luật chơi được tạo ra đều có tác động gián tiếp hai lần lên người chơi, và điều này rất khó dự đoán cũng như kiểm soát. Điều này cũng giải thích tại sao việc thực hiện chỉ một thay đổi nhỏ trong luật chơi của một game lại có thể tạo ra những hiệu ứng gợn sóng làm thay đổi đáng kể cách game được chơi. Tuy vậy, nhiệm vụ của nhà thiết kế vẫn là tạo ra một trải nghiệm người chơi tích cực.

Đây là lý do tại sao playtest lại quan trọng đến vậy. Đó là cách hiệu quả nhất để đo lường tác động của các thay đổi luật chơi khi bạn chưa chắc chắn.

### Bài chơi về nhà

Hôm nay chúng ta sẽ thực hành việc lặp trên một thiết kế có sẵn, thay vì bắt đầu từ con số không. Tôi muốn các bạn tận mắt chứng kiến những tác động lên một game khi bạn thay đổi cơ chế.

Dưới đây là luật chơi của một biến thể đơn giản hoá của game xúc xắc có tên *Bluff* (còn gọi là *Liar’s Dice*, nhưng được hầu hết mọi người biết đến như *cái trò xúc xắc kỳ quặc mà họ chơi trong phần hai của phim Pirates of the Caribbean*):

- Người chơi: 2 người trở lên, hay nhất với một nhóm nhỏ từ 4 đến 6 người.

- Mục tiêu: Trở thành người chơi cuối cùng còn giữ bất kỳ viên xúc xắc nào.

- Thiết lập: Tất cả người chơi lấy 5 viên xúc xắc sáu mặt. Sẽ tiện hơn nếu mỗi người chơi có thứ gì đó để che xúc xắc của mình, chẳng hạn như một chiếc cốc đục, nhưng người chơi cũng có thể chỉ cần dùng tay che xúc xắc lại. Tất cả người chơi lắc xúc xắc của mình, sao cho mỗi người chỉ nhìn thấy xúc xắc của riêng mình mà không ai khác thấy được. Chọn một người chơi đi trước. Người chơi đó phải đưa ra một lượt đoán:

- Lượt đoán: Một "lượt đoán" là dự đoán của người chơi về việc có bao nhiêu viên xúc xắc đang ngửa một mặt số nhất định, *tính trên tất cả người chơi*. Các viên xúc xắc ngửa mặt số 1 được tính là "vạn năng" và được tính cho *tất cả* các con số khác. Bạn không thể đoán số lượng mặt 1, chỉ được đoán từ mặt 2 đến mặt 6. Ví dụ, "ba con 4" nghĩa là tính trên xúc xắc của tất cả mọi người, có *ít nhất* ba viên xúc xắc đang ngửa mặt số 1 hoặc số 4.

- Tăng mức đoán: Để nâng mức đoán, lượt đoán mới phải *cao hơn* lượt trước. Tăng số lượng xúc xắc *luôn luôn* là một lượt đoán cao hơn, bất kể giá trị mặt số (chín con 2 là lượt đoán cao hơn tám con 6). Tăng giá trị mặt số là một lượt đoán cao hơn nếu số lượng xúc xắc *bằng hoặc cao hơn* (tám con 6 là lượt đoán cao hơn tám con 5, và cả hai đều cao hơn tám con 4).

- Diễn biến ván chơi: Đến lượt của một người chơi, người đó có thể hoặc nâng mức đoán hiện tại, hoặc nếu họ nghĩ lượt đoán gần nhất là sai, họ có thể bắt bẻ lượt đoán trước đó. Nếu họ nâng mức đoán, lượt chơi chuyển sang người kế tiếp theo chiều kim đồng hồ. Nếu họ bắt bẻ, vòng chơi hiện tại kết thúc; tất cả người chơi mở xúc xắc của mình ra, và kết quả được phân giải.

- Phân giải một vòng chơi: Nếu một lượt đoán bị bắt bẻ nhưng hoá ra lại đúng (ví dụ, nếu lượt đoán là "chín con 5" và thực tế có tới mười một viên mặt 1 và mặt 5 tính trên tất cả người chơi, tức là thực sự có ít nhất chín viên như vậy), người chơi đã bắt bẻ lượt đoán đó sẽ mất một viên xúc xắc. Ở các vòng sau, người chơi đó sẽ có ít xúc xắc hơn để lắc. Nếu lượt đoán bị bắt bẻ *chính xác* (giả sử với lượt đoán "chín con 5" đó mà thực tế chỉ có tám viên mặt 1 và mặt 5 trên tất cả người chơi), thì người chơi đã đưa ra lượt đoán sai sẽ mất một viên xúc xắc thay thế. Sau đó, tất cả người chơi lắc lại toàn bộ số xúc xắc còn lại của mình, và ván chơi tiếp tục với một lượt đoán mở màn mới, bắt đầu từ người chơi đã thắng pha bắt bẻ trước đó.

- Kết cục phân định ván chơi: Khi một người chơi mất hết xúc xắc, họ bị loại khỏi game. Khi tất cả người chơi (ngoại trừ một người) đều mất hết xúc xắc, người chơi duy nhất còn lại là người chiến thắng.

Nếu bạn không có đủ xúc xắc để chơi game này, bạn có thể dùng một biến thể: chia bài từ một bộ bài tây chẳng hạn, hoặc bốc các mẩu giấy đánh số từ 1 đến 6 từ một chiếc hộp có bỏ sẵn thật nhiều mẩu giấy như vậy.

Nếu bạn không có bạn bè nào, hãy dành chút thời gian đi kết bạn đi. Điều đó sẽ giúp bạn dễ dàng playtest các dự án của mình hơn nhiều ở phần sau của khoá học này nếu có những người sẵn lòng chơi game cùng bạn.

Dù sao đi nữa, "bài tập" đầu tiên của bạn ở đây là **chơi thử game này**. Hãy đặc biệt lưu ý đến các động lực (dynamics) và cách chúng nảy sinh từ cơ chế. Bạn có thấy người chơi nói dối, hô những con số cao phi thực tế nhằm thuyết phục đối thủ rằng họ có nhiều một con số nào đó hơn thực tế không? Người chơi có ngần ngại bắt bẻ không, khi biết rằng bất kỳ pha bắt bẻ nào cũng là một rủi ro và do đó an toàn hơn là *không* bắt bẻ miễn là bản thân chưa bị bắt bẻ? Có người chơi nào tính toán xác suất và dùng thông tin đó để điều chỉnh lượt đoán của mình không? Bạn có nhận thấy bất kỳ vòng phản hồi nào trong game khi ván đấu diễn tiến không – tức là, khi một người chơi bắt đầu mắc sai lầm và mất xúc xắc, họ có khả năng thua tiếp ở các vòng sau *cao hơn* hay *thấp hơn*, xét việc họ nhận được ít xúc xắc hơn và do đó có ít thông tin hơn để dựa vào đó mà đoán?

Được rồi, câu hỏi cuối cùng đó coi như đã làm lộ đáp án rồi – đúng vậy, có một vòng phản hồi dương trong game này. Tác động này khá nhỏ, và dễ nhận thấy nhất ở tình huống cuối game khi một người chơi có từ ba viên xúc xắc trở lên còn một hoặc hai đối thủ còn lại chỉ có một viên duy nhất. Dù vậy, điều này mang lại cho chúng ta cơ hội để tinh chỉnh mọi thứ với tư cách là nhà thiết kế.

Bước tiếp theo của bạn là **thêm, bớt, hoặc thay đổi một luật chơi nhằm loại bỏ tác động của vòng phản hồi dương**. Tại sao bạn lại chọn thay đổi cụ thể đó? Bạn kỳ vọng điều gì sẽ xảy ra – động lực (dynamics) sẽ thay đổi như thế nào để đáp lại cơ chế đã được chỉnh sửa của bạn? Hãy viết ra dự đoán của bạn.

Sau đó, **hãy chơi lại game** với luật chơi đã chỉnh sửa của bạn. Nó có hiệu quả không? Nó có gây ra bất kỳ tác dụng phụ nào khác mà bạn không lường trước được không? Động lực (dynamics) *thực sự* đã thay đổi như thế nào? Hãy trung thực, và đừng ngại nếu dự đoán của bạn không chính xác. Toàn bộ *mục đích* của việc này là để bạn tự mình thấy được việc dự đoán những thay đổi trong lối chơi từ một thay đổi luật chơi đơn giản mà không thực sự chơi thử là khó đến nhường nào.

Tiếp theo, **hãy chia sẻ những gì bạn học được** với cộng đồng. [Tôi đã tạo một trang mới trên Wiki của khoá học](http://gamedesignconcepts.pbworks.com/L5-Homeplay). Trên trang đó, hãy viết những nội dung sau:

- Thay đổi luật chơi của bạn là gì?

- Bạn đã kỳ vọng động lực (dynamics) của game sẽ thay đổi như thế nào?

- Chúng *thực sự* đã thay đổi ra sao?

Bạn không cần viết quá chi tiết; một hoặc hai câu cho mỗi ý trong ba ý trên là ổn.

Cuối cùng, nhiệm vụ cuối cùng của bạn (điều này là bắt buộc!) là **đọc ít nhất ba bài phản hồi khác**. Hãy đọc phần thay đổi luật chơi trước, và khoan đọc tiếp, hãy tự hỏi bản thân xem bạn nghĩ thay đổi luật đó sẽ biến đổi lối chơi như thế nào. Sau đó đọc dự đoán của người kia, và xem nó có khớp với bạn không. Cuối cùng, đọc xem điều gì thực sự đã xảy ra, và xem bạn đoán gần đúng đến mức nào.

Bạn có thể để lại tên của mình, hoặc bạn có thể đăng ẩn danh.

### Thử thách nhỏ

Hãy lấy môn thể thao vận động yêu thích của bạn. Xác định một vòng phản hồi dương hoặc âm trong môn đó. Hầu hết các môn thể thao đều có *ít nhất* một vòng phản hồi như vậy. Đề xuất một thay đổi luật chơi có thể loại bỏ nó. Tìm cách diễn đạt ý tưởng đó trong vòng dưới 135 ký tự, và đăng lên Twitter kèm thẻ #GDCU. Bạn có hạn đến thứ Năm. Mỗi người tham gia chỉ chọn một môn thể thao thôi nhé!



# Level 6: Game và nghệ thuật

<p class="src">Nguyên tác: *Game Design Concepts*, Level 6: Games and Art, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/16/level-6-games-and-art/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Đến đây, tôi muốn rẽ ngang một chút để bàn về cả cái chuyện “game có thể là nghệ thuật hay không?”. Nghe có vẻ hơi lạ khi chen chủ đề này vào giữa một loạt nguyên lý thiết kế nặng đô. Đây cũng là một trong những cuộc tranh cãi cũ rích đã kéo dài nhiều năm nay rồi, vậy việc gì phải tốn thời gian nhai đi nhai lại lối mòn? Tôi có vài lý do để đưa nội dung này vào giáo trình, và bạn cứ tự nhiên tranh luận về mặt được và mất của việc đưa nó vào khoá học này.

Lý do đầu tiên cho chủ đề này là trong vài tuần tới, chúng ta sẽ nói về toàn bộ khái niệm “vui” và cách làm cho game trở nên thú vị hơn. Với phần lớn các nhà thiết kế game đang hành nghề, đây là mệnh lệnh tối thượng của họ: Cầm Lấy Cái Game Này Và Làm Cho Nó Vui. Trước khi đi sâu vào con đường đó, tôi muốn làm rõ rằng vui không phải là mục đích *duy nhất* của thiết kế game, và thực tế là một số game có thể đạt được thành công mang tính bước ngoặt về mặt mục tiêu thiết kế ngay cả khi chúng không đặc biệt “vui” theo cái cách mà hầu hết các game khác mang lại.

Thứ hai, vì đây là cuộc tranh luận *đã* diễn ra từ lâu đời, tôi muốn những người mới nhập cuộc có được nền tảng cơ bản về cuộc tranh luận này. Đây là một trong những chủ đề chắc chắn sẽ thỉnh thoảng nảy ra trong các cuộc trò chuyện giữa giới thiết kế, và tôi muốn những người mới trong số các bạn sẵn sàng bước vào cuộc thảo luận đó. Còn với những ai đã quá quen thuộc với vấn đề này rồi, tôi hy vọng sẽ nâng tầm cuộc chơi để tất cả chúng ta có thể tiếp tục những cuộc thảo luận này ở một tầng diễn ngôn cao hơn.

Thứ ba, cái gọi là “art game” – tức là những game được làm ra chủ yếu nhằm mục đích biểu đạt nghệ thuật (đối lập với giải trí) – đang đạt tới ngưỡng bùng phát. Hiện nay có rất nhiều người cực kỳ tài năng đang làm những điều rất thú vị trong không gian này. Rất nhiều art game rất đơn giản và có quy mô nhỏ, do một người duy nhất làm ra trong một khoảng thời gian tương đối ngắn. Vẫn còn rất nhiều hướng đi tiềm năng chưa được khai phá. Điều này biến art game thành một cơ hội tuyệt vời cho những ai đang tìm cách khẳng định tên tuổi của mình với tư cách nhà thiết kế game.

Và cuối cùng, tôi biết vừa đủ về lịch sử nghệ thuật và phê bình nghệ thuật để tự rước hoạ vào thân. Do đó, ở một mức độ nào đó, tôi bị thôi thúc phải nói về một lĩnh vực mà cá nhân mình quan tâm… dù tôi thừa nhận rằng chắc chắn đến một lúc nào đó nó sẽ kéo rắc rối về phía tôi.

### Thông báo khoá học

Với những ai để ý kỹ, gần đây tôi đã đổi tên người dùng Twitter từ @ai864 sang @IanSchreiber, sau lời thúc giục từ đồng tác giả Brenda Brathwaite (@bbrathwaite). Lý thuyết đằng sau chuyện này là tên thật của tôi sẽ dễ nhớ hơn… miễn là mọi người học được cách đánh vần cho đúng. Những bạn nào thường xuyên tweet về khoá học này thì nhớ lưu ý nhé.

### Kết quả thử thách nhỏ

Dưới đây là một vài câu trả lời chọn lọc cho thử thách nhỏ kỳ trước (xác định một môn thể thao vận động có vòng phản hồi, và đề xuất một thay đổi luật chơi để loại bỏ nó):

- Bi-a 8 bóng (bi-a lỗ): Vòng phản hồi âm là bạn càng đánh rơi nhiều bi của mình xuống lỗ thì bạn càng có ít mục tiêu hợp lệ hơn. Thay đổi luật chơi: các bi đã rơi xuống lỗ được đặt lại lên bàn, ai đánh rơi đủ bảy bi bất kỳ của mình trước thì được quyền đánh bi số 8 để giành chiến thắng. Một cách đổi luật chơi khác: sau khi đánh trượt không đưa được bi vào lỗ, đối thủ tự động được cộng một điểm.

- Võ thuật, quyền anh và các môn tương tự: Vòng phản hồi dương là bạn càng gây thương tích cho đối thủ nhiều thì họ càng ít có khả năng phản đòn. Thay đổi luật chơi: nghỉ một ngày giữa các hiệp. (Có lẽ hơi phi thực tế, mặc dù cách này chắc chắn sẽ giảm thiểu chấn thương nghiêm trọng.)

- Bóng đá, bóng rổ và hầu hết các môn thể thao đồng đội khác: Vòng phản hồi âm là sau khi ghi điểm, bóng được giao cho đội kia. Thay đổi luật chơi: sau khi ghi điểm, dùng hình thức “tung bóng tranh chấp” (jump ball) hoặc tương đương để trao cho cả hai đội cơ hội ngang nhau trong việc giành lại bóng.

- Bóng vồ (Croquet): Vòng phản hồi dương là bạn được thưởng thêm lượt đánh khi đưa bóng qua cổng. Thay đổi luật chơi: biến lượt đánh thưởng thành tuỳ chọn, ghi lại tổng số lượt đánh trong suốt ván, ai có tổng số lượt đánh thấp nhất sẽ thắng.

- Hầu hết các môn thể thao chuyên nghiệp: Vòng phản hồi dương là một đội thắng nhiều sẽ kiếm được nhiều tiền hơn (từ người hâm mộ, tài trợ, v.v.), giúp họ mua được những cầu thủ giỏi hơn, khiến họ càng có nhiều khả năng tiếp tục chiến thắng hơn. Thay đổi luật chơi: không đưa ra. (Đây thực sự là một bài toán nan giải với một số môn thể thao chuyên nghiệp, bởi vì xem một trận đấu sẽ hào hứng hơn nhiều nếu bạn cảm thấy cả hai đội đều có cơ hội thắng. Trong thế giới thực, một số đề xuất để khắc phục tình trạng này bao gồm cơ chế tuyển quân (draft) và trần lương. Những môn thể thao không có biện pháp ngăn chặn vòng phản hồi này thường có xu hướng mất dần sức hút. Tôi đang nhìn *chính anh* đấy, Bóng chày Mỹ ạ.)

- Đua xe đạp, đua ô tô và các môn tương tự: Vòng phản hồi âm là khả năng núp gió phía sau người dẫn trước, giúp bạn tiết kiệm sức lực để có thể vượt qua họ về sau. Thay đổi luật chơi: đua trong môi trường chân không. (Hài hước lắm, thánh thông minh ạ.)

### Bài đọc

Nhờ phản hồi tích cực từ hôm thứ Hai, tôi sẽ tiếp tục đưa phần bài đọc lên đầu. Hãy đọc ngay những tài liệu này đi:

- *Challenges for Game Designers*, Chương 17 (Games as Art)

- *A Theory of Fun for Game Design*, Chương 12 (Taking Their Rightful Place), nếu bạn chọn mua cuốn sách này.

- *Understanding Comics*, Chương 7 (The Six Steps), nếu bạn chọn mua cuốn sách này.

### Nghệ thuật là gì?

*Understanding Comics*, như bạn có thể đã thấy, là một cuốn truyện tranh bàn về loại hình nghệ thuật truyện tranh. Nếu đã đọc Chương 7, bạn sẽ nhận ra ngay một loạt điểm tương đồng giữa nghệ thuật truyện tranh và thiết kế game… bên cạnh vấn đề về hình ảnh trước công chúng mà cả hai đều gặp phải là bị coi là “không nghiêm túc” và “chỉ dành cho trẻ con”.

McCloud mở đầu bằng nỗ lực định nghĩa “nghệ thuật” là **bất cứ thứ gì được làm ra không nhằm mục đích sinh tồn hay duy trì nòi giống**. Hầu hết sinh viên tôi từng trò chuyện đều cho rằng đây là một định nghĩa quá rộng, nhưng tất nhiên ít ai đưa ra được định nghĩa nào khá hơn. Dù sao đi nữa, nếu bạn chấp nhận định nghĩa này, thì bước nhảy sang “game là nghệ thuật” chẳng có gì khó khăn – suy cho cùng, khi bạn đang tập trung cao độ để vượt qua màn chơi *Left 4 Dead* tiếp theo, hay cân nhắc nước đi kế tiếp trong một ván cờ vua, có lẽ bạn chẳng làm được gì nhiều để phục vụ cho việc sinh tồn hay duy trì nòi giống ngoài đời thực (trừ phi bạn chơi cờ vua theo một cách khiêu gợi độc nhất vô nhị nào đó, mà trong trường hợp ấy thì tôi thực sự không cần phải nghe kể đâu).

Tôi từng nghe định nghĩa nghệ thuật là thứ mang tính **giao tiếp** và **chuyển hoá**. Định nghĩa này cũng quá rộng, nhưng cũng bao hàm rõ ràng cả game.

Dictionary.com định nghĩa nghệ thuật là **phẩm chất, sự tạo tác, sự biểu đạt, hoặc địa hạt, tuân theo các nguyên lý thẩm mỹ, của những gì đẹp đẽ, lôi cuốn, hoặc mang ý nghĩa vượt lên trên mức thông thường**. Theo định nghĩa đó, một game có nhiều “phần nhìn mãn nhãn”, *hoặc* một game vượt ra ngoài khuôn khổ “chỉ là một trò chơi” vì bất kỳ lý do gì, đều có thể được coi là nghệ thuật.

Wikipedia định nghĩa nghệ thuật là **quá trình hoặc sản phẩm của việc sắp đặt có chủ đích các yếu tố theo cách tác động đến giác quan hoặc cảm xúc**. Game có các yếu tố hình thức có thể được thiết kế một cách có chủ đích. Game có thể tác động đến giác quan, hiển nhiên rồi, ít nhất là thông qua các đặc tính thị giác của chúng. Game cũng có thể tác động đến cảm xúc – hai ví dụ thường được trích dẫn từ thế giới video game là cái chết của Floyd trong *Planetfall* và cái chết của Aerith trong *Final Fantasy VII*, mặc dù hãy để ý xem một số người có thể dâng trào cảm xúc đến mức nào ngay cả khi xem một trận thể thao trên truyền hình, hay bao nhiêu tình bạn và mối quan hệ tình cảm đã tan vỡ chỉ vì một ván *Diplomacy*.

Ý định của tôi không phải là định nghĩa thuật ngữ *nghệ thuật*; việc đó cũng khó khăn và vô ích chẳng kém gì công cuộc đi tìm định nghĩa cho từ *game*. Thay vào đó, luận điểm của tôi là bất kể bạn tìm thấy định nghĩa nào về “nghệ thuật”, việc đưa game vào phạm vi của định nghĩa đó dường như chẳng hề khó khăn chút nào.

### Vậy thì vấn đề nằm ở đâu?

Nếu game khớp với bất kỳ định nghĩa hợp lý nào về “nghệ thuật” mà chúng ta có thể nghĩ ra, hẳn bạn sẽ tự hỏi tại sao chuyện này lại thành một cuộc tranh cãi. Tại sao lại có những tuyên bố, dù thực tế hay tưởng tượng, rằng “game không thể là nghệ thuật”?

Ở đây, sẽ rất hữu ích nếu ta phân biệt giữa “nghệ thuật” thông thường với thứ “mỹ thuật” hay “nghệ thuật hàn lâm/đỉnh cao” mang tính bác học hơn – loại nghệ thuật vượt thời gian nắm bắt và truyền tải tinh hoa trải nghiệm của con người. Shakespeare. Da Vinci. Monet. Đại loại thế. Vậy thì, lập luận có lẽ không phải là game không phải “nghệ thuật” theo nghĩa chúng có thể được chế tác một cách có mục đích và chủ ý, mà đúng hơn là game không thể chạm tới vị thế của “nghệ thuật đỉnh cao” do một đặc tính cố hữu nào đó của chính phương tiện này.

Tôi sẽ không nói nhiều về điều này vì phần lớn đã được đề cập trong bài tiểu luận *On Authorship in Games* của Clint Hocking, bài viết mà anh ấy đã hào phóng cho phép in lại trong giáo trình *Challenges*.

Dù sao đi nữa, nếu bạn để ý thấy một mạch chủ đề xuyên suốt các bài đọc, bạn có thể thấy lập trường cá nhân của tôi trong vấn đề này. Có thể chúng ta chưa có một phiên bản game tương đương với *Mona Lisa* hay *Citizen Kane*, nhưng điều đó chỉ đồng nghĩa với một cơ hội. Vậy nên, hãy gác chuyện này qua một bên. Hãy tạm giả định rằng game *có thể* là một phương tiện hợp lệ để biểu đạt nghệ thuật, và bắt đầu bàn về việc làm *thế nào* để thực hiện điều đó.

### Sáu bước

Tôi muốn nêu hai điểm chính liên quan đến bài đọc trong *Understanding Comics*. Điểm thứ nhất là định nghĩa về nghệ thuật của McCloud ở trên. Điểm thứ hai là sáu tầng của nghệ thuật:

- Ý tưởng/Mục đích. Thông điệp cần được biểu đạt là gì, hạt giống của một ý tưởng cho câu chuyện buộc phải được kể ra là gì? Tại sao bạn lại tạo ra một tác phẩm nghệ thuật ngay từ đầu?

- Hình thức. Bạn sẽ sử dụng phương tiện nghệ thuật nào để biểu đạt thông điệp của mình? Sơn dầu? Điêu khắc? Múa đương đại? Truyện tranh? Game?

- Ngôn ngữ biểu đạt (Idiom). Thứ mà McCloud gọi là *idiom* thường được gọi phổ biến hơn là *thể loại* (genre) khi nhắc đến game. Bắn súng góc nhìn thứ nhất, chiến thuật thời gian thực, mô phỏng phương tiện, MMORPG, v.v. (hoặc đối với board game: game quản lý tài nguyên, game tung xúc xắc di chuyển theo ô, game đố vui, game xúc xắc, game xếp gạch/thẻ, game cờ bạc…).

- Cấu trúc. Trong truyện kể, đây là đường dây cốt truyện cơ bản, các nhân vật và những viên gạch nền tảng khác. Trong game, chúng ta có thể gọi đây là “cơ chế cốt lõi” của game. Đâu là những thành phần cấu trúc tạo nên phần lõi cho trải nghiệm của người dùng/người xem/người chơi?

- Kỹ nghệ. Trong truyện tranh, điều này bao gồm việc một câu chuyện được kể hay đến mức nào. Với game, đó là khả năng làm cho luật chơi và trải nghiệm chơi của bạn trở nên mạch lạc và tự nhiên, sao cho người chơi không phải vật lộn với luật chơi mà thay vào đó là tận hưởng cuộc chơi.

- Bề mặt. Đây là lớp trải nghiệm bên ngoài: màu sắc, âm thanh, hình ảnh, vẻ đẹp, sự chăm chút cho những chi tiết được cảm nhận ngay lập tức. Là phần “mãn nhãn” của tác phẩm.

McCloud lưu ý rằng một độc giả truyện tranh điển hình sẽ trải nghiệm tác phẩm từ bề mặt đi vào trong. Đầu tiên bạn thấy phần bề mặt; sau đó, nhìn sâu hơn, bạn thưởng thức câu chuyện. Nhìn sâu hơn nữa, bạn có thể thấy những ý tưởng đằng sau câu chuyện, và có lẽ sẽ trân trọng một hoạ sĩ mang tính đột phá ngay cả khi chất lượng nét vẽ của họ không được đẹp như bạn mong muốn. Nghiên cứu sâu hơn nữa, bạn có thể thấy sự phân chia giữa các thể loại và phong cách khác nhau, thậm chí hiểu được lý do tại sao một số yếu tố cốt truyện hoặc quy ước nhất định lại xuất hiện trong một thể loại. Nhìn sâu thẳm hơn nữa, cuối cùng bạn có thể đạt được sự thấu cảm đối với phương tiện truyện tranh, hiểu được những cách thức làm cho nó trở nên độc nhất vô nhị với tư cách một loại hình nghệ thuật; và bạn có thể nhìn thấy những ý tưởng đằng sau một tác phẩm, mục đích đằng sau thứ về bản chất là văn chương bất hủ.

Bạn có thể nhận ra rằng tất cả những điều này cũng áp dụng cho game.

McCloud cũng lưu ý rằng, mặc dù một tác phẩm được tiếp cận từ “ngoài vào trong”, nó vẫn được sáng tạo từ “trong ra ngoài” – người sáng tạo trước tiên phải chọn một ý tưởng và một hình thức, rồi chọn một ngôn ngữ biểu đạt bên trong hình thức đó, trước cả khi đặt bút xuống giấy. Những lựa chọn này có thể được đưa ra một cách có chủ đích hoặc bộc phát, cảm tính, nhưng chúng bắt buộc phải được quyết định *trước tiên*. Sau đó cấu trúc phải được định hình; tiếp theo các chi tiết được đắp nặn bằng kỹ nghệ; và cuối cùng phần bề mặt mới được tạo ra.

Nghe quen không? Quen là phải. Phần lớn nội dung này chính là sự phát biểu lại của Khung lý thuyết MDA.

Thực ra, tôi coi sáu bước của McCloud như một sự *mở rộng* của MDA. Cơ chế tương đương một cách tương đối với Cấu trúc của McCloud; động lực (dynamics) tương ứng với Kỹ nghệ; và thẩm mỹ giống với Bề mặt. Đó không phải là một sự song hành trực tiếp hoàn toàn, nhưng rất gần. Trong cả hai trường hợp, người tiêu dùng quan tâm đến phần bề mặt, trong khi người nghệ sĩ thực thụ hướng tới phần lõi bên trong của quá trình nghệ thuật.

### Hướng tới một quy trình nghệ thuật

Nếu MDA đại diện cho ba tầng bên ngoài của một tác phẩm nghệ thuật, làm thế nào để chúng ta đại diện cho ba tầng bên trong? Để trả lời câu hỏi này, chúng ta lại quay về với mô hình của McCloud.

McCloud tiến thêm một bước quan trọng lùi về phía sau so với LeBlanc *và cộng sự*. Ông chỉ ra rằng trong khi các tác phẩm được trải nghiệm từ ngoài vào trong và được sáng tạo từ trong ra ngoài, thì các nghệ sĩ và những người sáng tạo khác lại đi theo một quá trình học hỏi *từ ngoài vào trong*.

Hãy nghĩ về điều đó xem. “Ý tưởng vĩ đại” đầu tiên của bạn cho một game là gì? Rất có thể nó liên quan đến các đặc điểm bề mặt của một game mà bạn thích. *“Nó sẽ giống hệt như Pac-Man kết hợp với Space Invaders. Chỉ có điều hay hơn!”* Nhiều người bắt đầu bằng cách “mod” một game họ thích, lấy lối chơi có sẵn và chỉ đơn giản là thay đổi một vài đặc điểm bề mặt – đổi ngoại hình nhân vật trong game, thay áo (reskin) cho mọi thứ để thay vì Lính Thuỷ Đánh Bộ Bắn Người Ngoài Hành Tinh Ngoài Vũ Trụ, game giờ trông giống như Các Pháp Sư Chiến Đấu Với Rồng Trên Núi. Vẫn cơ chế đó, vẫn động lực (dynamics) đó, chỉ khác bề mặt.

Và rồi chuyện gì xảy ra? Có thể bạn đã chơi đủ nhiều game để nhìn thấu qua lớp bề mặt, để thấy rằng một số game có rồng, cầu lửa và pháp sư thì vui nhưng số khác lại không, và sự khác biệt không đến từ cốt truyện hay thể loại mà đến từ lối chơi. Và bạn bắt đầu nhìn ra các kiểu chơi khác nhau, cũng như kiểu nào vui và kiểu nào không. Với nhiều kinh nghiệm và nghiên cứu hơn, bạn có thể có được cảm nhận tốt về những loại cơ chế nào sẽ dẫn đến lối chơi lôi cuốn. Và có lẽ đó là tất cả những gì bạn muốn hoặc cần, để trở thành một nhà thiết kế có tên tuổi được biết đến qua việc làm ra những game vui thuộc các thể loại đã định hình.

Nhưng nếu nhìn xa hơn điều đó một chút, bạn sẽ bắt đầu tự hỏi: các thể loại đến từ đâu? Ai quyết định rằng một tập hợp cơ chế cốt lõi nhất định có thể được sao chép từ game này sang game khác, kèm theo các biến thể, và tập hợp cơ chế đặc thù này sẽ tạo ra lối chơi hay? Các thể loại *mới* được tạo ra như thế nào? Liệu có một quy trình nào để làm điều chưa ai từng làm trước đây, tìm ra một tập hợp cơ chế lôi cuốn đầy bí ẩn chưa từng được khám phá không? Và bạn có thể trở nên nổi danh nhờ việc tạo ra một hoặc nhiều thể loại lối chơi mới. Bạn có thể trau chuốt những thể loại đó đi xa hết mức có thể hoặc không, nhưng bạn có thể tạo ra thứ mà người *khác* có thể tiếp nhận, những người làm việc ở tầng gần bề mặt hơn, để rồi họ có thể sử dụng ý tưởng cốt lõi của bạn và hoàn thiện chúng.

Đó đã là tất cả những gì bạn có thể làm chưa? Có lẽ như vậy đã nhiều hơn những gì bất kỳ ai trong chúng ta dám mơ ước trong suốt cuộc đời mình. Ấy vậy mà, bạn vẫn có thể tự hỏi liệu còn điều gì hơn thế nữa không. Và có hai con đường để khám phá: Ý tưởng và Hình thức.

Nếu khám phá hình thức, bạn có thể đẩy lùi các giới hạn của phương tiện. Game có khả năng làm được những gì? Liệu chúng có thể khơi gợi những cảm xúc nơi người chơi (ngoài cảm giác phấn khích tột độ và ảo tưởng sức mạnh) hay không? Những điều gì có thể được biểu đạt thông qua game tốt hơn bất kỳ phương tiện nghệ thuật nào khác? Làm thế nào bạn có thể sử dụng game theo những cách mà phương tiện này chưa từng được dùng trước đây – không chỉ là phong cách chơi mới, và không chỉ là những cách giải trí mới, mà như một công cụ để biểu đạt hoặc chuyển hoá bên trong người chơi? Bạn có thể thay đổi suy nghĩ của ai đó không? Bạn có thể thay đổi cuộc đời họ không? Bạn có thể chạm đến họ theo những cách mà một bức tranh hay bộ phim không thể làm được không? Bằng cách nào? Và rồi bạn tạo ra những tác phẩm thử nghiệm, có lẽ là những game rất nhỏ, nhằm khám phá một khía cạnh nào đó về những gì game với tư cách một phương tiện có thể và không thể làm. Những game này có thể không đặc biệt thú vị hay lôi cuốn đối với đại chúng, nhưng chúng sẽ mang lại rất nhiều ý tưởng cho những người khác đang làm việc trong cùng phương tiện, những người sau đó có thể sử dụng các thử nghiệm của bạn và biến tấu chúng để biểu đạt những ý tưởng giàu ý nghĩa của riêng họ.

Nếu khám phá ý tưởng/mục đích, thay vào đó bạn có một thông điệp muốn truyền tải tới thế giới, và bạn đã chọn game làm phương thức biểu đạt ưa thích của mình. Ở đây, thử thách là giao tiếp trong một phương tiện mà người chơi, chứ không phải nhà thiết kế, mới là người nắm quyền kiểm soát trải nghiệm. Bạn phải vận dụng mọi thủ thuật mình biết để truyền tải ý nghĩa thông qua lối chơi. Bạn muốn biểu đạt những ý tưởng gì? Ý nghĩa sâu sắc nào tồn tại trong cuộc sống của bạn mà bạn muốn chia sẻ?

### Rất nhiều câu hỏi, ít câu trả lời…

Đến lúc này, có lẽ bạn đang tự hỏi liệu tôi có câu trả lời nào về cách thực hiện những điều này không. Tôi không có, nhưng điều này là do bản chất của nghệ thuật.

Khoá học này chủ yếu tập trung vào ba tầng bên ngoài của nghệ thuật thiết kế game: Cơ chế, Động lực (dynamics) và Thẩm mỹ (hoặc nếu bạn thích, là Cấu trúc, Kỹ nghệ và Bề mặt). Việc dạy bạn cách làm ra những game lôi cuốn bằng cách tạo dựng luật chơi của chúng đã là một nhiệm vụ đầy cam go cho một khoá học kéo dài mười tuần; dạy bạn tạo ra các thể loại mới hay đẩy lùi giới hạn của phương tiện thì hơi quá sức.

Nhưng vượt lên trên điều đó, như McCloud đã nói, ba tầng bên trong không thể học được từ một lớp học hay một cuốn sách. Để đạt tới sự thấu hiểu phần lõi bên trong của một loại hình nghệ thuật, bạn sẽ phải dành cả sự nghiệp của mình, có thể là 20 hoặc 30 năm hoặc hơn, để *tự mình* nỗ lực hướng tới điều đó. Và đó là chỉ khi bạn muốn thế. Bạn có thể chẳng hứng thú gì với chuyện này, và điều đó hoàn toàn ổn thôi. Thế giới có thể cần thêm những người đẩy lùi giới hạn của game với tư cách một phương tiện nghệ thuật… nhưng thế giới vẫn cần cả những game hay nữa. Chỉ có bạn mới biết mình có thể hoặc muốn đưa nghệ thuật của mình đi xa đến đâu. Không phải vị trí của tôi để bảo bạn phải làm gì, mà đúng hơn là chỉ cho bạn một tấm bản đồ đường đi giúp bạn đến được nơi bạn muốn tới.

### Và bây giờ, một chút lịch sử nghệ thuật.

Đây là phần luôn khiến tôi gặp rắc rối, bởi vì rất nhiều người hoài nghi và chua chát đối với nghệ thuật đương đại. Một gã nào đó tự xưng là “nghệ sĩ” có thể đi nặng vào một chiếc hộp thiếc rồi bán nó cho một phòng trưng bày nghệ thuật với giá 20.000 Euro, và phần còn lại của chúng ta tự hỏi làm thế nào *chúng ta* có thể khiến người ta trả cho mình ngần ấy tiền cho chất thải của chính mình. Đây là nghệ thuật ư? Và nếu vậy… *đây* có phải là thứ mà game đang khao khát trở thành không? Sẽ rất hữu ích nếu ta lùi lại một bước và nhìn xem bằng cách nào chúng ta đi đến nông nỗi này, bởi vì game khớp một cách khá gọn gàng với nghệ thuật đương đại, và chúng ta thực sự nên hiểu tại sao.

Hãy làm một chuyến du hành ngược về thời Phục hưng, khi hội hoạ được nâng tầm thành một loại hình nghệ thuật. Vào thời đó, nghệ thuật được cho là sự tái hiện trung thực của thế giới; khung tranh có thể được coi như một ô cửa sổ mà qua đó bạn có thể nhìn ngắm thực tại khác này. Một tác phẩm nghệ thuật khắc hoạ một khung cảnh càng giống thật bao nhiêu thì người nghệ sĩ càng giỏi bấy nhiêu. Việc đánh giá nghệ thuật đơn giản chỉ là xem nó sống động như thật đến mức nào – quá đơn giản! Và rồi vào khoảng những năm 1890, máy ảnh được phát minh và nó phá hỏng tất cả.

Giờ đây, khi những bức ảnh có thể tạo ra một bản sao hoàn hảo 100%, loại hình nghệ thuật cũ bỗng nhiên trở nên lỗi thời. Các hoạ sĩ buộc phải tự đặt cho mình câu hỏi: giờ thì sao đây?

Nghệ sĩ Wassily Kandinsky, tiếp nối bởi nhiều người khác, đã bắt đầu bằng việc đặt câu hỏi liệu nghệ thuật có thể là một thực thể *tự thân*, thay vì là sự *tái hiện* của một thứ gì khác hay không: điều gì xảy ra nếu tấm toan là một “màn chắn” thay vì một “cửa sổ” hay “tấm gương”? Và thế là ra đời thứ mà ngày nay được gọi là *nghệ thuật trừu tượng*, thứ nghệ thuật không mang tính biểu tượng hay tái hiện bất cứ điều gì ngoại trừ chính nó.

Làm thế nào để bạn đánh giá loại nghệ thuật này? Làm thế nào bạn có thể phân biệt một nghệ sĩ thực sự có tài năng và cảm hứng, với một kẻ làm màu chỉ vẩy sơn bừa bãi lên tấm toan rồi ngồi chờ những lời tán dương không xứng đáng?

Nhà phê bình có tầm ảnh hưởng lớn Clement Greenberg đã đưa ra một giải pháp: đánh giá nghệ thuật thuần tuý dựa trên giá trị thẩm mỹ của nó. Kỹ thuật thể hiện là vua. Nghệ sĩ là người sáng tạo, và một tác phẩm nghệ thuật hay phải mang lại giá trị thẩm mỹ như nhau, bất kể ai đang xem nó, hay thậm chí có ai xem hay không. Greenberg đã hệ thống hoá thứ mà ngày nay được gọi là “nghệ thuật hiện đại” (*hiện đại* ở đây dùng để chỉ một giai đoạn thời gian cụ thể nằm trong khoảng từ năm 1910 đến năm 1950, và không nên nhầm lẫn với nghệ thuật *đương đại* vốn là nghệ thuật của ngày hôm nay).

Trong vài thập kỷ tiếp theo, thế giới nghệ thuật chứng kiến sự khước từ chủ nghĩa hình thức kiểu Greenberg, khẳng định rằng nghệ thuật không nên thụ động mà phải có tính *tương tác*; nó phải là một cuộc *đối thoại* giữa nghệ sĩ và người xem; nghệ thuật được phép có *đa tầng diễn giải*; nghệ thuật phải mang *ý nghĩa*. Kỷ nguyên này được gọi là nghệ thuật “hậu hiện đại”.

Đặc biệt trong suốt những năm 1960 và 70, nghệ thuật vấp phải một vấn đề tiềm ẩn: nó trở thành một món hàng hoá nóng sốt và đột nhiên các nghệ sĩ tên tuổi lớn trở nên đáng giá cả gia tài. (Tôi nghe thấy các bạn đang nói: trời ơi, ước gì tất cả chúng ta đều gặp phải những “vấn đề” như thế.) Dẫu vậy, nhiều nghệ sĩ cảm thấy tác phẩm của họ đang bị hạ thấp giá trị theo nghĩa họ làm ra nó vì một *mục đích*, nhưng thay vào đó nó lại bị đối xử như một món *hàng hoá*. Tác phẩm không còn quan trọng bằng cái tên gắn liền với nó. Và mặc dù việc một số nghệ sĩ kiếm được thu nhập rủng rỉnh là điều tốt đẹp, nhưng cái giá phải trả là sự “bán mình”… một điều mà không phải nghệ sĩ nào cũng sẵn lòng thoả hiệp.

Giờ hãy nhìn sang game. Có điều gì trong số này nghe quen thuộc không?

Chúng ta đánh giá game như thế nào? Điểm số đánh giá bằng con số. Kỹ thuật thể hiện. Những lời ca ngợi từ giới phê bình dành cho âm thanh hay đồ hoạ. Các bài đánh giá game chấm điểm độ “vui” trên thang từ 1 đến 5, ngụ ý rằng thứ gì vui đối với người viết đánh giá thì cũng sẽ vui y hệt đối với mọi độc giả. Tình trạng phê bình game hiện tại chính là bản sao của chủ nghĩa hình thức kiểu Greenberg. Rõ ràng là chúng ta đang bị mắc kẹt trong một vòng xoáy thời gian kỳ quặc đưa ta quay ngược về năm 1930.

Game mang tính Hiện đại hay Hậu hiện đại nhiều hơn? Chúng thụ động, hay có tính tương tác? Game tạo ra những trải nghiệm chơi khác nhau cho những cá nhân khác nhau, hay một game mang lại trải nghiệm giống hệt nhau cho tất cả mọi người? Game chỉ đơn thuần truyền tải hình ảnh, hay chúng có khả năng mang trong mình một ý nghĩa lớn lao hơn được lồng ghép ngay trong các cơ chế của chúng? Bạn có thể không đồng tình, nhưng tôi nhìn nhận game mang đậm bản chất của một loại hình nghệ thuật Hậu hiện đại. Tôi hy vọng rằng một ngày nào đó, các nhà phê bình game sẽ bắt đầu nhìn nhận game dưới lăng kính này.

Thế còn tiền bạc thì sao? Game chắc chắn đang hứng chịu “vấn đề” bị thương mại hoá. Ngành công nghiệp video game ngày nay vượt ngưỡng 20 tỷ đô la mỗi năm. Tôi không có số liệu nào cho ngành board game, nhưng xét việc có hàng triệu bản *Scrabble* và *Monopoly* được bán ra mỗi năm, tôi hình dung con số đó cũng rất đáng kể. Hầu hết các studio lớn tồn tại để làm ra những game *kiếm ra tiền*, và đôi khi các nhà phát triển phải thoả hiệp giữa khao khát làm ra một thứ gì đó *độc đáo* với một thứ gì đó *sẽ bán được*.

Điểm mấu chốt của tất cả những điều này là gì? Đơn giản là nếu đây là lĩnh vực bạn quan tâm, thì việc dành thời gian nghiên cứu lịch sử nghệ thuật là hoàn toàn xứng đáng. Giới phê bình nghệ thuật và sử gia nghệ thuật đã tìm ra cách đánh giá một thứ có phải là “nghệ thuật” hay không từ tận năm 1917, khi Duchamp ký một bút danh lên chiếc bồn tiểu và gọi đó là nghệ thuật. Thực tế là, trong khi nhiều nhà phát triển tưởng tượng ra cảnh giới nghệ thuật kênh kiệu từ chối công nhận game xứng đáng được chú ý, thì đây chỉ là ảo tưởng; sự thật là game đã nằm trong tầm ngắm của các nhà phê bình nghệ thuật từ khá lâu rồi. Quá trình tra cứu tài liệu của chính tôi đã tìm thấy các bài viết từ tận năm 1994 (lưu ý rằng đây là một năm trước khi chiếc *PlayStation* đầu tiên ra mắt). Trong tất cả các trường hợp tôi tìm được – và tôi đang nói đến các tạp chí nghệ thuật học thuật có bình duyệt – không chỉ video game đang được đem ra phân tích, mà còn có một giả định ngầm rằng game là nghệ thuật. Tôi không tìm thấy bất kỳ bài viết nào phí thời gian bào chữa cho game như một phương tiện biểu đạt nghệ thuật; đó là một giả định *tiên nghiệm*. Vậy nên, hãy dẹp bỏ ảo tưởng bị chèn ép của chúng ta đi, và bắt tay vào làm nghệ thuật thôi.

### Art game là gì?

Làm thế nào để một người bắt tay vào thiết kế một game mang mục đích nghệ thuật thay vì thuần tuý hướng đến giải trí? Điều này thực sự phụ thuộc vào việc cái gì được tính là “nghệ thuật”, vì ngoài kia đã có rất nhiều game được làm ra chủ yếu như một hình thức biểu đạt. Như bạn sẽ thấy, chúng rơi vào một vài nhóm phân loại. Có thể còn những nhóm khác mà tôi bỏ sót ở đây… một phần vì chắc chắn có những game có thể gọi là “nghệ thuật” mà tôi chưa từng thấy, và một phần vì đây là một không gian phần lớn vẫn chưa được khai phá. Nhưng những nhóm này sẽ cho bạn một vài điểm khởi đầu.

Tôi sẽ đưa cho bạn một vài game để chơi. Hãy cứ chơi chúng trước đi, nếu bạn có thể. Sau đó, hãy đọc tiếp xuống dưới để thảo luận sâu hơn. Những game dưới đây đều có thể chơi xong chỉ trong vài phút, thường là năm phút hoặc ít hơn. Những game tốn nhiều thời gian hơn thì ít nhất cũng sẽ cho bạn nắm bắt được ý tưởng chung về lối chơi ngay lập tức, và bạn có thể chơi tiếp lâu hơn hoặc không. Hãy chơi một vài game hoặc tất cả, tuỳ theo quỹ thời gian của bạn.

### Bài chơi

- *[Passage](http://hcsoftware.sourceforge.net/passage/)* và/hoặc *[Gravitation](http://hcsoftware.sourceforge.net/gravitation/)*, của Jason Rohrer. (Thời lượng chơi tương ứng là 5 và 8 phút.)

- *[The Marriage](http://rodvik.com/rodgames/marriage.html)*, của Rod Humble. (Có thể chơi xong chỉ trong vài phút.)

- *[Stars Over Half-Moon Bay](http://www.rodvik.com/rodgames/SOHMB.html)*, của Rod Humble. (Có thể chơi xong chỉ trong vài phút.)

- *[September 12](http://www.newsgaming.com/games/index12.htm)*, của Gonzalo Frasca. (Chơi vô thời hạn, nhưng các cơ chế rất đơn giản và hiện rõ ngay lập tức trong một hai phút đầu tiên.)

- *[Samorost](http://amanita-design.net/samorost-1/)*, của Amanita. (Tốn kha khá thời gian để chơi hết từ đầu đến cuối.)

- *[Cloud](http://www.jenovachen.com/flowingames/cloud.htm)*, của Jenova Chen. (Tốn kha khá thời gian để chơi hoàn thành, nhưng nó cho bạn thấy các cơ chế chính ngay ở màn đầu tiên, vốn chỉ mất vài phút.)

### Bài học rút ra

Câu hỏi liệu game có thể là “nghệ thuật” hay không sẽ còn tiếp tục được tranh luận thêm một thời gian nữa, tôi đoán vậy. Đối với mục đích của chúng ta, đó là một cuộc tranh luận khá vô bổ; nếu bạn hứng thú với việc tạo ra một biểu đạt nghệ thuật thông qua phương tiện game, thì cứ làm đi.

Việc nghiên cứu sâu hơn về nghệ thuật và quy trình nghệ thuật có thể hữu ích cho các nhà thiết kế game. Nếu bạn đang băn khoăn không biết nên làm gì sau khi khoá học này kết thúc, thì đó là một trong nhiều hướng đi tiềm năng mà bạn có thể khám phá để đào sâu sự hiểu biết của mình về thiết kế.

Ngay cả khi bạn không hướng tới việc trở thành một *nghệ sĩ đích thực* (artiste), bạn vẫn có thể đang tạo ra nghệ thuật theo một nghĩa nào đó, và việc hiểu đôi chút về nghệ thuật là gì cũng như các nghệ sĩ làm gì là điều tốt. Như Koster đã nói trong bài đọc *Theory of Fun* hôm nay:

*“Quan trọng nhất, game và các nhà thiết kế của chúng cần thừa nhận rằng không có sự phân biệt nào giữa nghệ thuật và giải trí… mọi nghệ thuật và mọi giải trí đều đang đặt ra các vấn đề cho khán giả. Mọi nghệ thuật và mọi giải trí đều đang thúc đẩy chúng ta hướng tới sự thấu hiểu sâu sắc hơn về những quy luật hỗn mang mà ta thấy đang xoay vần quanh mình. Nghệ thuật và giải trí không phải là những khái niệm về **loại hình** – chúng là những khái niệm về **cường độ**.”*

### Giờ thì, bàn về mấy bài chơi đó…

Bằng cách nhìn vào một số game dường như được nhắc đến rất nhiều trong các cuộc thảo luận về nghệ thuật, chúng ta có thể tìm ra vài manh mối về cách tự tạo ra những tuyên ngôn nghệ thuật của riêng mình thông qua lối chơi. Tôi cần nói rõ rằng những gì tiếp theo đây là diễn giải cá nhân của riêng tôi về các tác phẩm này, và trải nghiệm của bạn (cũng như ý đồ của các nghệ sĩ) có thể khác. Tôi không coi đây là vấn đề; nghệ thuật Hậu hiện đại cho phép nhiều cách diễn giải và nhiều tầng ý nghĩa.

*Samorost* là “nghệ thuật” chủ yếu ở khía cạnh thị giác. Nó giống như một bức tranh tương tác: đồ hoạ rất dễ chịu, và là một hình thức khám phá thú vị. Các nhà sáng tạo đang hướng tới một phản ứng thị giác cụ thể nơi người chơi.

*Cloud* tiến thêm một bước nữa, cố gắng một cách có chủ đích để tạo ra một phản ứng cảm xúc nơi người xem (cụ thể là cảm xúc ngỡ ngàng hồn nhiên như trẻ thơ khi ngước nhìn những đám mây). Một số sinh viên của tôi thấy nó hơi gượng ép ở khía cạnh này, và tôi nhắc họ rằng đây là một tác phẩm mang tính thăm dò đang cố trả lời câu hỏi liệu game có thể khơi gợi cảm xúc *chút nào* hay không, vì thế người ta hoàn toàn có thể lường trước việc nó hơi chệch mục tiêu một chút.

*Passage* và *Gravitation* đều biểu đạt một ý tưởng hoặc cảm giác cụ thể (tương ứng là về cái chết và sự hấp hối, hoặc thiên chức làm cha mẹ). Rohrer đã lấy cảm xúc của chính mình và nỗ lực hết sức để chuyển dịch chúng trực tiếp thành lối chơi. Sự khác biệt giữa những game này với *Cloud* nằm ở chỗ mục tiêu của *Cloud* là tạo ra một cảm xúc; còn với *Passage* và *Gravitation*, mục tiêu là sự tự biểu đạt cảm xúc của chính người sáng tạo.

*The Marriage* tương tự như tác phẩm của Rohrer, nhưng *The Marriage* đang biểu đạt một ý tưởng thay vì một cảm xúc (cụ thể, Humble đang cố gắng mô tả chi tiết các cơ chế đằng sau một mối quan hệ dài lâu, vì thế mới có tựa đề đó).

*September 12* cũng biểu đạt một ý tưởng (chủ yếu là tuyên chiến với khủng bố là một khái niệm sai lầm), nhưng nó đẩy mọi thứ đi xa hơn một bước nữa. Trong khi tác phẩm của Humble và Rohrer chỉ đơn thuần là sự biểu đạt ý tưởng và cảm xúc của người nghệ sĩ, thì *September 12* là một nỗ lực thuyết phục khán giả. Đây không phải là sự khám phá, mà là thuật hùng biện, khiến nó hơi khác biệt về mặt mục đích so với những tác phẩm kia.

*Stars Over Half-Moon Bay* tương tự như *The Marriage* ở chỗ nó đang biểu đạt một ý tưởng (trong trường hợp này, nó đưa ra một vài phát biểu về quy trình sáng tạo và việc bạn bắt đầu với một bầu trời rộng mở đầy rẫy khả năng như thế nào, rồi mọi thứ trở nên mù mịt khi bạn bước vào quy trình sáng tạo và đổi mới đầy bí ẩn này, và đến cuối cùng mọi thứ kết tinh lại và bạn ghép các mảnh lại với nhau để tạo nên một thứ gì đó vĩnh cửu. Khi các nhà thiết kế game và những nghệ sĩ khác vật lộn với quy trình sáng tạo, *Stars* mang tính “meta” (tự phản chiếu) hơn một chút so với *The Marriage*. Trong khi *The Marriage* về mặt lý thuyết có thể trò chuyện với bất kỳ khán giả nào muốn hiểu về các mối quan hệ dài lâu, thì *Stars* lại đang trò chuyện trực tiếp với khán giả là những nhà thiết kế game khác về những thử thách trong phương tiện của họ).

Nhìn những tác phẩm này trong bối cảnh sáu bước của McCloud, chúng ta có thể thấy một vài khuôn mẫu đang nảy sinh. Dưới đây là một số điểm khởi đầu tiềm năng cho art game:

- Sử dụng game như một phương tiện tự biểu đạt (“Ý tưởng/Mục đích”). Bạn có thể biểu đạt một cảm giác, một ý tưởng, hoặc một hệ tư tưởng. Bạn có thể chỉ đơn thuần trình bày sự biểu đạt của mình, hoặc thực sự thuyết phục khán giả theo quan điểm của bạn. Để biểu đạt cảm xúc, hãy bắt đầu với Thẩm mỹ (theo nghĩa của MDA) và làm ngược trở lại: bạn muốn người chơi cảm thấy cảm xúc gì, Động lực (dynamics) nào sẽ gây ra cảm xúc đó, và cuối cùng Cơ chế nào có thể tạo ra kiểu chơi đó? Để biểu đạt ý tưởng, hãy nhớ rằng game là các hệ thống; hãy tìm ra các hệ thống *đằng sau* những ý tưởng mà bạn muốn biểu đạt, và sau đó tìm ra lối chơi vốn có bên trong những hệ thống đó. (Tôi nên nhắc đến loạt game đang trong quá trình phát triển của đồng tác giả với tôi, bao gồm *Train*, vốn đang khám phá các hệ thống đằng sau sự tàn bạo của con người. Tiếc là những game này thuộc dạng phi kỹ thuật số nên tôi không thể đơn giản đưa cho bạn một đường link để chơi chúng. Nhưng tôi vẫn muốn chỉ ra chúng, kẻo có ai đó nghĩ rằng chỉ *video* game mới có khả năng mang tính nghệ thuật.)

- Sử dụng game để khám phá những giới hạn của game-với-tư-cách-phương-tiện-nghệ-thuật (“Hình thức”). Trong trường hợp này, hãy bắt đầu bằng một câu hỏi: game có thể làm được X (bất kể “X” là gì) hay không? Sau đó, hãy cố gắng trả lời câu hỏi đó bằng cách thiết kế một game cố gắng thực hiện X.

- Tạo ra một tác phẩm nghệ thuật truyền thống, với các yếu tố tương tác giống game (“Bề mặt”). Trong trường hợp này, quy trình sáng tạo của bạn có thể sẽ khác với quy trình thiết kế game.

Liệu còn những tác phẩm nghệ thuật nào khác mà bạn có thể làm ở các bước còn lại không? Tôi nghĩ là có, nhưng chúng ta vẫn chưa khám phá chúng nhiều.

### Bài chơi về nhà

Hôm nay tôi đưa ra một sự lựa chọn về các đề bài thiết kế, không dựa trên cấp độ kinh nghiệm (tôi phải thừa nhận rằng hầu hết chúng ta đều là người mới trong lĩnh vực này, ngay cả khi chúng ta là những nhà thiết kế game dày dạn kinh nghiệm) mà dựa trên lĩnh vực quan tâm. Dưới đây là bốn lựa chọn, tất cả đều lấy cảm hứng từ phần “các bài tập ngắn phi kỹ thuật số” ở cuối chương sách *Challenges*:

Lựa chọn 1 (Tạo ra cảm xúc): Thiết kế một game phi kỹ thuật số giới thiệu cho trẻ em khái niệm về nỗi đau mất mát. Đăng tải luật chơi và các thành phần cần thiết. Nếu muốn, hãy kèm theo phần bình luận về cách bạn tiếp cận vấn đề này và lý do tại sao bạn nghĩ game của mình thành công (hoặc không).

Lựa chọn 2 (Thuyết phục): Chỉnh sửa board game *RISK* để cổ vũ cho hoà bình thế giới. Đăng tải những thay đổi của bạn đối với [luật chơi gốc](http://www.centralconnector.com/GAMES/RISK.htm). Nếu muốn, hãy kèm theo phần bình luận về điều bạn đang cố gắng thực hiện, liệu bạn có nghĩ mình đã thành công hay không, và tại sao có hoặc tại sao không.

Lựa chọn 3 (Khám phá ranh giới của game): Thiết kế một game có luật chơi cố tình để khuyết thiếu, đòi hỏi người chơi phải tự sáng tác thêm luật chơi trong quá trình chơi game để game có thể chơi được. Đăng tải bộ luật chơi (khuyết thiếu) của bạn.

Lựa chọn 4 (Khám phá bản chất của phương tiện): Chọn một game kỹ thuật số mà bạn cho là giàu tính nghệ thuật và truyền cảm hứng. Tạo ra luật chơi cho một phiên bản phi kỹ thuật số của nó. Ghi chú lại sự khác biệt về phương tiện ảnh hưởng đến trải nghiệm như thế nào; suy nghĩ về việc những loại ý tưởng nghệ thuật nào được biểu đạt tốt nhất dưới hình thức kỹ thuật số hoặc phi kỹ thuật số. Đăng tải luật chơi của bạn, kèm theo phần bình luận.

Hãy chọn bất kỳ đề bài nào khiến bạn hứng thú nhất, và **đăng bài** lên [diễn đàn tương ứng](http://gamedesignconcepts.aceboard.com/). Tôi đã tạo một khu vực thảo luận riêng cho mỗi lựa chọn trong số bốn lựa chọn này. Hãy đăng bài của bạn trước buổi học theo lịch tiếp theo tại đây: vào hoặc trước thứ Hai, ngày 20 tháng 7, 12 giờ trưa giờ GMT. Sau đó, hãy **đưa ra phản hồi mang tính xây dựng** cho ít nhất ba bài đăng khác trong cùng diễn đàn (tức là cùng lĩnh vực quan tâm với bạn). Hãy hoàn thành việc này vào hoặc trước thứ Năm, ngày 23 tháng 7, 12 giờ trưa giờ GMT.

### Kêu gọi đóng góp nội dung

Bạn có biết một “art game” nào mà bạn từng chơi, nhưng chưa được nhắc đến trong bài học này hay trong cuốn sách *Challenges* không? Hãy đăng nó, kèm theo đường link và tóm tắt ngắn gọn, lên Wiki của khoá học dưới mục “[Art Game](http://gamedesignconcepts.pbworks.com/Art-Games)”. (Nếu bạn chưa đăng ký khoá học này nhưng vẫn muốn đóng góp, hãy để lại trong phần bình luận tại đây hoặc đăng lên Twitter kèm thẻ #GDCU, và tôi hoặc ai đó sẽ thêm nó vào.)

### Thử thách nhỏ

Hãy nghĩ ra một ý tưởng cốt lõi cho bất kỳ loại game nghệ thuật nào có thể diễn đạt gọn trong 135 ký tự trở xuống. Đăng nó lên Twitter kèm thẻ #GDCU. Mỗi người chỉ một ý tưởng thôi nhé! Hãy tweet trước 12 giờ trưa ngày 20 tháng 7 theo giờ GMT.



# Level 7: Ra quyết định và lý thuyết dòng chảy (flow)

<p class="src">Nguyên tác: *Game Design Concepts*, Level 7: Decision-Making and Flow Theory, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/20/level-7-decision-making-and-flow-theory/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Tôi rất hào hứng với tuần học này, vì đây là lúc chúng ta thực sự đi sâu vào bản chất của thiết kế game, bắt đầu từ hôm nay với việc ra quyết định và tiếp tục vào thứ Năm tới với bản chất của sự vui vẻ. Đây là một vài chủ đề yêu thích nhất của tôi để thảo luận, bởi chính sự tương tác giữa người chơi và hệ thống là thứ phân biệt game với hầu hết các loại hình truyền thông truyền thống khác. Đây là nơi phép màu của việc chơi diễn ra, và với tư cách là một nhà thiết kế hệ thống, điều này chạm thẳng vào cốt lõi những gì tôi xử lý khi làm một game.

### Thông báo khoá học

Tôi hiểu rằng với hơn 1400 học viên, quỹ thời gian rảnh của mỗi người sẽ có sự chênh lệch rất lớn. Một số bạn là sinh viên đang trong kỳ nghỉ và có thể dồn toàn lực vào khoá học này với tất cả các thử thách của nó. Những người khác thì đi làm toàn thời gian và phải ưu tiên lo cho bản thân và gia đình trước hết. Một số bạn lại đang trải qua những biến cố mang tính cá nhân, chẳng hạn như chuyển đến thành phố mới hoặc đối mặt với sự ra đi của người thân. Tất cả những điều này đều hoàn toàn dễ hiểu và nằm trong dự liệu.

Vì vậy, tôi muốn làm rõ kỳ vọng của mình. Kỳ vọng của tôi là mỗi bạn hãy dành cho việc học của mình những gì bạn có thể. Hy vọng của tôi là bạn sẽ nhận lại được từ khoá học này nhiều hơn những gì bạn bỏ ra. Chỉ vậy thôi.

Nếu có tuần nào đó bạn không thể làm gì hơn ngoài việc đọc blog, thì đó chính là điều bạn nên làm. Rõ ràng bạn sẽ học được nhiều hơn nếu làm các thử thách, nhưng nếu không thể, thà làm một chút còn hơn là bỏ ngang tất cả. Khoá học này không nhất thiết phải là một cuộc chơi "được ăn cả, ngã về không", và tôi chưa bao giờ có ý định biến nó thành như vậy.

Nếu bạn buộc phải sắp xếp thứ tự ưu tiên, tôi xin gợi ý như sau:

- Đầu tiên, hãy đọc blog. Đây là nền tảng của mọi thứ khác trong khoá học, nên nếu bạn không thể làm gì khác, hãy làm việc này. Việc này bao gồm cả các bài đọc được dẫn nguồn trong blog từ các tài liệu khác. (Nếu bạn bị tụt lại phía sau, hy vọng bạn có thể đọc bù sau đó. Tôi sẽ giữ blog này trực tuyến sau khi khoá học kết thúc.)

- Nếu sau đó bạn có thêm chút thời gian, nhưng không đủ để làm tất cả, vui lòng đưa ra phản hồi và đánh giá chéo cho các học viên khác trên [diễn đàn](http://gamedesignconcepts.aceboard.com/), tại mục Project Postings. Tôi nghĩ những người đã dành thời gian làm thử thách và đăng bài xứng đáng nhận được phản hồi, mà giới hạn thời gian không cho phép tự tay tôi làm việc đó, nên hoạt động này bắt buộc phải do người tham gia tự thúc đẩy từ cơ sở. Như một phép lịch sự dành cho người khác, hãy làm việc này nếu bạn có thể.

- Nếu bạn có toàn bộ thời gian cần thiết, hãy làm thử thách và đăng bài.

### Kết quả thử thách nhỏ

Dưới đây là một vài câu trả lời tiêu biểu cho thử thách nhỏ kỳ trước (đề xuất một ý tưởng cho một game nghệ thuật):

- Một game nơi người chơi có một mục tiêu bí mật và cố gắng đoán mục tiêu của những người chơi khác, như một phép ẩn dụ cho quá trình trưởng thành của người đồng tính.

- Một game tương tự *The Sims*, ngoại trừ việc thực hiện các chức năng ngày càng trở nên khó khăn hơn theo thời gian, nhằm truyền tải cảm giác của người mắc bệnh Alzheimer.

- Một game bắn súng góc nhìn thứ nhất mà người chơi chỉ được nhìn thấy một đường thẳng duy nhất biểu thị tầm nhìn của mình, thể hiện góc nhìn của một nhân vật 2D trong thế giới Flatland.

- Một game chủ đề phù thuỷ nơi hiệu ứng của các phép thuật được thiết kế ngay trong quá trình chơi.

### Bài đọc

Hãy đọc các tài liệu sau:

- *Challenges for Game Designers*, Chương 5 và 6 (May rủi / Kỹ năng chiến lược)

- *A Theory of Fun for Game Design*, Chương 1, 2 và 3 (Tại sao viết cuốn sách này / Bộ não hoạt động như thế nào / Game là gì)… nếu bạn quyết định tìm đọc cuốn sách này. Trong một bình luận trước đó, có người gợi ý rằng ban đầu chỉ nên đọc các khung truyện tranh trên mỗi trang trước, sau đó mới quay lại đọc phần chữ.

- [Building a Princess Saving App](http://lostgarden.com/Mixing_Games_and_Applications.pdf) (PDF) của Dan Cook. Bài viết này thực chất được viết cho đối tượng là các nhà thiết kế tương tác để giải thích những ứng dụng phục vụ công việc có thể học được gì từ game. Tuy nhiên, trong quá trình đó, bài viết cũng chạm tới một số khái niệm cốt lõi của thiết kế game và bản chất của sự "vui vẻ", vốn chính xác là điều chúng ta đang bàn luận hôm nay.

### Các quyết định

Như Costikyan đã chỉ ra trong *I Have No Words*, chúng ta thường dùng từ khoá thời thượng "tính tương tác" khi mô tả game trong khi thực chất ý của chúng ta là "việc ra quyết định". Về bản chất, các quyết định chính là những gì người chơi *làm* trong một game. Loại bỏ toàn bộ quyết định và bạn sẽ có một bộ phim hay một hoạt động tuyến tính nào đó khác, chứ không phải một game. Như đã chỉ ra trong cuốn *Challenges*, có hai ngoại lệ quan trọng, tức là những game hoàn toàn không có quyết định nào: một số game trẻ em và một số trò cờ bạc. Đối với trò cờ bạc, việc thiếu vắng quyết định là điều có thể chấp nhận được. Sự "vui vẻ" của trò chơi đến từ cảm giác hồi hộp khi có thể thắng hoặc thua những khoản tiền lớn; loại bỏ khía cạnh đó đi và hầu hết các trò cờ bạc thiếu quyết định bỗng mất hết sức hấp dẫn. Ở nhà khi chỉ chơi bằng phỉnh, bạn sẽ chơi những game như *Blackjack* hay *Poker* vốn có những quyết định thực sự; bạn có lẽ sẽ không chơi *Craps* hay máy đánh bạc nếu không có tiền dính líu vào.

Bạn có thể tự hỏi, điều gì ở các game trẻ em lại cho phép chúng hoàn toàn vắng bóng các quyết định? Chúng ta sẽ bàn tới điều đó ngay sau đây.

Ngoài hai ngoại lệ đó ra, hầu hết các game đều có một hình thức ra quyết định nào đó, và chính tại đây một game có thể trở nên thú vị hơn hoặc kém thú vị đi. Sid Meier từng được trích dẫn với câu nói rằng một game hay là một chuỗi các quyết định thú vị (hoặc đại loại thế), và điều đó có phần đúng. Nhưng điều gì làm cho một quyết định trở nên "thú vị"? *Battleship* là một game có rất nhiều quyết định nhưng lại không mấy thú vị đối với hầu hết người lớn; tại sao vậy? Điều gì làm cho các quyết định trong *Settlers of Catan* thú vị hơn *Monopoly*? Quan trọng nhất, làm thế nào bạn có thể thiết kế những game của riêng mình sao cho chúng có những quyết định thực sự cuốn hút?

### Những điều không nên làm

Trước khi mô tả các loại quyết định tốt, cần phải giải thích một số dạng **quyết định kém thú vị** thường gặp trong game. Lưu ý rằng các thuật ngữ ở đây (hiển nhiên, vô nghĩa, mù quáng) là do tôi tự đặt, và chưa phải là thuật ngữ "chính thức" của ngành game. Ít nhất là chưa.

- **Quyết định vô nghĩa** có lẽ là loại tệ nhất: có một lựa chọn được đưa ra, nhưng nó không có tác động gì đến lối chơi. Nếu bạn có thể đánh một trong hai lá bài nhưng cả hai lá đều giống hệt nhau, thì đó chẳng thực sự là một lựa chọn.

- **Quyết định hiển nhiên** ít ra còn có tác động đến game, nhưng rõ ràng chỉ có một đáp án đúng, nên nó cũng chẳng thực sự là một lựa chọn. Phần lớn thời gian, việc chọn số lượng xúc xắc để tung trong board game *RISK* rơi vào loại này; nếu bạn đang tấn công với từ 3 đạo quân trở lên, bạn có "quyết định" là tung 1, 2 hay 3 viên xúc xắc… nhưng tỷ lệ thắng của bạn cao hơn khi tung cả 3 viên, nên đó chẳng phải là một quyết định thực sự ngoại trừ những trường hợp rất đặc biệt. Một ví dụ tinh tế hơn là một game như *Trivial Pursuit*. Mỗi lượt bạn được nhận một câu hỏi đố vui, và nếu biết đáp án đúng, có thể nói bạn đứng trước một quyết định: nói ra đáp án đúng, hoặc không. Ngoại trừ việc chẳng bao giờ có lý do gì để *không* nói ra đáp án đúng nếu bạn biết. Sự vui vẻ của game này đến từ việc khoe kiến thức đố vui của bạn, chứ không phải từ việc thực hiện bất kỳ nước đi chiến lược xuất sắc nào. Tôi nghĩ đây cũng là lý do tại sao các chương trình đố vui như *Jeopardy!* xem thì vui hơn là chơi.

- **Quyết định mù quáng** có tác động đến game, và đáp án cũng không hiển nhiên, nhưng giờ lại nảy sinh một vấn đề khác: người chơi không có đủ thông tin để dựa vào đó mà ra quyết định, nên về bản chất nó là ngẫu nhiên. Chơi *Oẳn tù tì* với một đối thủ ra chiêu hoàn toàn ngẫu nhiên rơi vào loại này; lựa chọn của bạn ảnh hưởng đến kết cục của game, nhưng bạn không có cách nào biết được nên chọn gì.

Nhìn chung, những loại quyết định này chẳng mấy vui vẻ. Chúng không đặc biệt thú vị. Cả ba đều gây lãng phí thời gian của người chơi. Quyết định vô nghĩa có thể bị loại bỏ, quyết định hiển nhiên có thể được tự động hoá, và quyết định mù quáng có thể được ngẫu nhiên hoá mà hoàn toàn không ảnh hưởng gì đến kết cục của game.

Trong bối cảnh này, ta bỗng dễ dàng thấy được tại sao rất nhiều game lại không thực sự cuốn hút.

Hãy xem xét game đố vui đã phổ biến hoá thể loại này, *Trivial Pursuit*. Đầu tiên bạn tung xúc xắc và di chuyển theo bất kỳ hướng nào, nên việc dừng lại ở vị trí nào là một quyết định. Chỉ có một vài ô trên bàn cờ giúp bạn tiến tới điều kiện chiến thắng, nên nếu bạn có thể dừng ở một trong những ô đó thì đó là một quyết định hiển nhiên. Nếu không thể, lựa chọn của bạn thường quy về việc bạn mạnh nhất ở chủ đề nào, điều này một lần nữa lại hiển nhiên (hoặc mù quáng, ở mức độ bạn không biết mình sẽ nhận được câu hỏi gì trong mỗi chủ đề cho đến sau khi đã chọn). Sau khi di chuyển xong, bạn được hỏi một câu đố. Nếu bạn không biết câu trả lời, chẳng có quyết định nào để đưa ra cả. Nếu bạn *có* biết câu trả lời, có một quyết định là nên nói ra hay không… nhưng chẳng có lý do gì để không nói, nên một lần nữa đó lại là một quyết định hiển nhiên.

Hoặc hãy xem xét board game *Battleship* vốn dĩ cứ liên tục xuất hiện trong các cuộc thảo luận của chúng ta. Hầu như mọi quyết định được đưa ra trong game này đều là mù quáng. Bạn không được cung cấp thông tin nào để làm cơ sở cho quyết định bắn vào ô nào. Một khi đã bắn trúng tàu địch, bạn đúng là có *một ít* thông tin, nhưng bạn vẫn không biết con tàu nằm theo hướng nào (ngang hay dọc) hay hai đầu mút của nó ở đâu, nên quyết định chỉ bị giới hạn phạm vi hơn chứ không hề bớt mù quáng hơn.

Hoặc hãy xem xét *Cờ ca-rô 3x3 (Tic-Tac-Toe)*, trò chơi có những quyết định chiến lược thú vị cho đến khi bạn đạt đến độ tuổi làm chủ được nó và nhận ra cách để luôn thắng hoặc hoà, lúc đó các quyết định trở nên hiển nhiên.

### Điều gì tạo nên những quyết định tốt?

Giờ chúng ta đã biết điều gì tạo nên những quyết định *yếu kém*, câu trả lời dễ nhất là "đừng làm thế!" Nhưng chúng ta có thể đi xa hơn một chút. Nhìn chung, những quyết định *thú vị* luôn bao hàm một dạng **đánh đổi** nào đó. Nghĩa là bạn từ bỏ một thứ để đổi lấy một thứ khác. Chúng có thể mang nhiều hình thức khác nhau. Dưới đây là một vài ví dụ (một lần nữa tôi dùng thuật ngữ do chính mình đặt ra ở đây):

- **Trao đổi tài nguyên**. Bạn từ bỏ một thứ để đổi lấy một thứ khác, trong khi cả hai đều có giá trị. Thứ nào có giá trị *hơn*? Đây là một sự đánh giá về mặt giá trị, và khả năng đánh giá hoặc dự đoán chính xác giá trị của người chơi chính là yếu tố định đoạt kết cục của game.

- **Rủi ro đối đầu phần thưởng**. Một lựa chọn thì an toàn. Lựa chọn kia có phần thưởng tiềm năng lớn hơn, nhưng cũng đi kèm rủi ro thất bại cao hơn. Việc bạn chọn an toàn hay mạo hiểm phụ thuộc một phần vào tình thế của bạn đang tuyệt vọng đến mức nào, và một phần vào phân tích của bạn xem nó an toàn hay nguy hiểm *đến mức nào*. Kết cục được định đoạt bởi lựa chọn của bạn, cộng thêm một chút may mắn… nhưng qua một số lượng lựa chọn đủ lớn, yếu tố may mắn có thể tự cân bằng và người chơi có kỹ năng tốt hơn nhìn chung sẽ thắng. (Hệ quả: nếu bạn muốn game của mình có nhiều yếu tố may mắn hơn, hãy giảm tổng số lượng quyết định xuống.)

- **Lựa chọn hành động**. Bạn có một vài việc tiềm năng có thể làm, nhưng bạn không thể làm tất cả. Người chơi phải chọn ra những hành động mà họ cảm thấy quan trọng nhất tại thời điểm đó.

- **Ngắn hạn đối đầu dài hạn**. Bạn có thể có một thứ ngay bây giờ, hoặc một thứ tốt hơn về sau. Người chơi phải cân bằng giữa nhu cầu trước mắt và các mục tiêu dài hạn.

- **Thông tin xã hội**. Trong những game cho phép đánh lừa, thoả thuận và đâm sau lưng, người chơi phải chọn giữa việc chơi trung thực hay không trung thực. Sự không trung thực có thể giúp bạn thu lợi nhiều hơn trong giao kèo hiện tại, nhưng có thể khiến người chơi khác ngại giao dịch với bạn trong tương lai. Trong một game đúng (hoặc sai) hoàn cảnh, việc đâm sau lưng đối thủ có thể dẫn đến những hệ quả rất tiêu cực ngoài đời thực.

- **Tình thế tiến thoái lưỡng nan**. Bạn buộc phải từ bỏ một trong số nhiều thứ. Thứ nào là thứ bạn có thể chịu mất nhất?

Hãy để ý sợi chỉ đỏ xuyên suốt ở đây. Tất cả những quyết định này đều đòi hỏi người chơi phải đánh giá giá trị của một thứ gì đó, nơi các giá trị luôn biến động, không phải lúc nào cũng chắc chắn và không hề hiển nhiên.

Lần tới khi bạn chơi một game mà bạn thực sự thích, hãy nghĩ xem bạn đang đưa ra những loại quyết định nào. Nếu bạn có một game cụ thể nào đó mà bạn cực kỳ *ghét*, hãy nghĩ về những quyết định được đưa ra trong đó nữa. Bạn có thể sẽ khám phá ra điều gì đó về bản thân, xét trên khía cạnh những kiểu quyết định mà bạn thích thực hiện.

### Vậy còn các game hành động thì sao?

Đến đây, những người chơi video game trong số các bạn đang tự hỏi tất cả những điều này áp dụng thế nào cho một game Bắn súng góc nhìn thứ nhất mới nhất. Rốt cuộc thì, bạn đâu có thực sự ngồi tính toán chiến lược về sự đánh đổi trong quản lý tài nguyên giữa lúc trận chiến đang nảy lửa với đạn bay và tiếng nổ vang rền xung quanh.

Câu trả lời ngắn gọn ở đây là bạn *vẫn đang* đưa ra những quyết định thú vị trong các game như vậy, và thực tế là bạn đang đưa ra chúng với tốc độ nhanh hơn bình thường rất nhiều – thường là vài quyết định có ý nghĩa mỗi giây. Để bù đắp cho áp lực thời gian căng thẳng đó, các quyết định có xu hướng đơn giản hơn nhiều: bắn hay né? Ngắm hay di chuyển? Cúi người hay nhảy lên?

Thực tế, giới hạn thời gian có thể được dùng để biến một quyết định hiển nhiên thành một quyết định có ý nghĩa. Một cách nói khác mà tôi thích dùng hơn là **áp lực thời gian làm chúng ta ngu đi**. Để có một cuộc thảo luận thấu đáo hơn về game hành động và mối liên hệ giữa kỹ năng với chúng, hãy xem Chương 7 (Kỹ năng phản xạ) trong cuốn *Challenges for Game Designers*.

### Quyết định cảm xúc

Có một nhóm quyết định rất hữu ích để xem xét: những quyết định mang lại tác động cảm xúc cho người chơi. Quyết định nên cứu người bạn đồng hành (trong khi phải dùng một ít vật tư quý giá của mình) hay bỏ mặc anh ta chết (có khả năng tự tước đi sự hỗ trợ từ AI về sau) trong *Far Cry* là một quyết định về tài nguyên, nhưng nó cũng được chủ đích tạo ra để trở thành một quyết định cảm xúc – và chắc chắn, một quyết định y hệt được đưa ra trên chiến trường ngoài đời thực sẽ không chỉ dừng lại ở việc phân tích nguồn lực sẵn có và xác suất. Tương tự, đa số người chơi không chơi hết một game có các lựa chọn đạo đức (như *Knights of the Old Republic* hay *Fable*) theo hướng thuần ác – không phải vì "cái ác" là một chiến lược kém tối ưu, mà bởi vì ngay cả trong một thế giới mô phỏng hư cấu, rất nhiều người không thể chịu nổi ý nghĩ tra tấn và giết hại những người ngoài cuộc vô tội.

Hoặc hãy xem xét một quyết định phổ biến được đưa ra khi bắt đầu nhiều board game: bạn chọn màu gì? Màu sắc thường chỉ là một cách để nhận diện riêng biệt quân cờ của người chơi trên bàn cờ, và không có tác động gì đến lối chơi. Tuy nhiên, nhiều người có một màu yêu thích mà họ luôn chọn chơi, và có thể trở nên khá gắn bó về mặt cảm xúc với màu sắc "của họ". Sẽ khá giải trí khi hai người chơi vốn "luôn" chơi màu Xanh lá lần đầu chơi cùng nhau và bắt đầu tranh cãi xem ai được lấy màu Xanh lá. Nếu màu sắc của người chơi không ảnh hưởng đến lối chơi, thì đó là một quyết định vô nghĩa. Do đó, lẽ ra nó *phải* kém thú vị, vậy mà nghịch lý thay, một số người chơi lại thấy nó khá có ý nghĩa. Lý do là họ đã đầu tư cảm xúc vào kết cục đó. Nói vậy không có nghĩa là bạn có thể che đậy một game tồi bằng cách nhồi nhét cảm xúc một cách giả tạo; mà đúng hơn, với tư cách là một nhà thiết kế, hãy nhận thức được những quyết định nào mà người chơi của bạn dường như phản ứng lại ở cấp độ cảm xúc.

### Lý thuyết dòng chảy (flow)

Hãy nói một chút về khái niệm đầy mơ hồ này: sự "vui vẻ". Người ta bảo rằng game thì phải vui. Vai trò của một nhà thiết kế game, trong hầu hết các trường hợp, là lấy một game và làm cho nó vui. Tôi đã dùng từ "vui" rất nhiều trong khoá học này mà chưa thực sự định nghĩa nó, và điều đó dễ hiểu là đã khiến một số bạn cảm thấy không thoải mái. Hãy để ý rằng tôi thường đặt từ "vui" trong dấu ngoặc kép, một cách có chủ đích. Lý do của tôi là "vui" không phải là một từ đặc biệt hữu ích đối với các nhà thiết kế game. Chắc chắn là theo bản năng chúng ta biết nó nghĩa là gì, nhưng bản thân từ này chẳng cho chúng ta biết chút gì về cách *tạo ra* sự vui vẻ. Vui là gì? Nó đến từ đâu? Điều gì ngay từ đầu đã làm cho game trở nên vui vẻ? Chúng ta sẽ tiếp tục bàn về điều này vào thứ Năm, nhưng tôi muốn bắt đầu nói về nó ngay bây giờ. Tôi chắc bạn cũng đồng ý rằng như thế là đã đợi đủ lâu rồi.

Những quyết định thú vị có vẻ như có thể mang lại sự vui vẻ. Có phải chỉ có thế thôi không? Không hẳn, bởi vì điều đó không nói lên gì về việc *tại sao* những kiểu quyết định này lại vui. Hoặc tại sao những quyết định *kém thú vị* vẫn vui đối với trẻ em. Để trả lời cho điều này, chúng ta tìm đến Raph Koster.

Phần lớn nội dung cuốn *Theory of Fun* của Koster tựu trung lại ở điều này: **sự vui vẻ của game đến từ việc làm chủ kỹ năng**. Đây là một tuyên bố khá táo bạo, bởi vì nó đánh đồng "sự vui vẻ" với "việc học"… và ít nhất là khi tôi lớn lên, tất cả chúng ta đều quen với việc gắn liền "việc học" với "trường học", vốn là thứ *kém* vui nhất mà bạn có thể tưởng tượng ra. Vì vậy, điều này cần được giải thích một chút.

*Theory of Fun* dựa nhiều vào công trình của nhà tâm lý học Mihaly Csikszentmihalyi (phát âm y hệt như cách viết, phòng trường hợp bạn đang thắc mắc), người đã nghiên cứu cái mà ông gọi là trạng thái tinh thần "dòng chảy (flow)" (đôi khi chúng ta gọi là đang "ở trong dòng chảy (flow)" hay "nhập tâm"). Đây là trạng thái tập trung chú ý cao độ, nơi bạn gạt bỏ mọi thứ ngoại trừ nhiệm vụ bạn đang dồn tâm trí vào, bạn trở nên cực kỳ năng suất, và bộ não tiết ra cho bạn một liều chất dẫn truyền thần kinh tạo khoái cảm – ở trong trạng thái dòng chảy (flow) thực sự là một sự hưng phấn tự nhiên.

Csikszentmihalyi đã xác định ba điều kiện cần để một trạng thái dòng chảy (flow) tồn tại:

- Bạn phải đang thực hiện một **hoạt động đầy thử thách** đòi hỏi **kỹ năng**.

- Hoạt động đó phải cung cấp **mục tiêu rõ ràng** và **phản hồi**.

- Kết cục là **không chắc chắn** nhưng có thể bị **tác động** bởi hành động của bạn. (Csikszentmihalyi gọi đây là "nghịch lý của sự kiểm soát": bạn kiểm soát hành động của mình, điều này mang lại cho bạn sự kiểm soát gián tiếp đối với kết cục, nhưng bạn không có quyền kiểm soát *trực tiếp* đối với kết cục đó.)

Nếu bạn ngẫm nghĩ về điều đó, những yêu cầu này hoàn toàn hợp lý. Ngay từ đầu tại sao bộ não của bạn lại cần bước vào trạng thái dòng chảy (flow), chặn đứng mọi kích thích bên ngoài và tập trung cao độ sự chú ý vào một hoạt động duy nhất? Nó chỉ làm điều này nếu cần thiết phải như vậy để thành công trong nhiệm vụ đó. Cần phải có những điều kiện nào để trạng thái dòng chảy (flow) tạo nên sự khác biệt giữa thành công và thất bại? Hãy xem lại bên trên – bạn cần có khả năng tác động đến hoạt động đó thông qua kỹ năng của mình để hướng tới một mục tiêu đã biết.

Csikszentmihalyi cũng đưa ra năm hệ quả của việc ở trong trạng thái dòng chảy (flow):

- Sự hoà nhập giữa hành động và nhận thức: hành động/phản ứng diễn ra tự phát, tự động. Nói cách khác, bạn chuyển sang chế độ lái tự động, làm mọi thứ mà không cần suy nghĩ về chúng. (Thực tế, bộ não của bạn đang hoạt động nhanh hơn cả tốc độ của suy nghĩ – hãy nghĩ về một lần bạn chơi một game như *Tetris* và rơi vào trạng thái dòng chảy (flow), rồi đến một lúc nào đó bạn chợt nhận ra mình đang chơi cực kỳ tốt, và rồi bạn tự hỏi làm sao mình có thể theo kịp những khối gạch đang rơi nhanh như thế, và ngay khi bạn bắt đầu nghĩ về điều đó thì các khối gạch *đã* rơi quá nhanh thật và bạn thua. Hoặc có lẽ chỉ mình tôi bị vậy.)

- Tập trung vào các nhiệm vụ tức thời: sự tập trung hoàn toàn, không hề có sự vẩn vơ trong tâm trí. Bạn không nghĩ về những đánh đổi dài hạn hay các nhiệm vụ khác; tâm trí bạn nằm trọn ở hiện tại ngay lúc này, bởi vì nó *buộc* phải như vậy.

- Đánh mất nhận thức về bản thân, đánh mất cái tôi. Khi bạn ở trong trạng thái dòng chảy (flow), bạn hoà làm một với môi trường xung quanh (theo một cách rất Thiền, tôi đoán vậy).

- Có sự biến dạng về cảm nhận thời gian. Kỳ lạ thay, điều này có thể diễn ra theo cả hai chiều. Trong một số trường hợp, chẳng hạn như ví dụ về *Tetris* của tôi, thời gian có thể dường như chậm lại và mọi thứ trông như đang diễn ra ở chế độ quay chậm. (Thực ra, điều đang xảy ra là bộ não của bạn hoạt động hiệu quả đến mức nó đang chạy *nhanh hơn*; mọi thứ khác vẫn diễn ra ở tốc độ y nguyên, nhưng bạn đang nhìn nhận sự việc từ hệ quy chiếu của riêng mình.) Những lúc khác, thời gian có thể dường như trôi nhanh hơn; một ví dụ phổ biến là ngồi xuống chơi game "chỉ năm phút thôi"… và rồi sáu tiếng đồng hồ sau, chợt nhận ra mình đã đốt sạch cả buổi tối.

- Trải nghiệm của bản thân hoạt động đó là mục đích tự thân; nó được thực hiện vì chính bản thân nó chứ không phải vì một phần thưởng bên ngoài. Một lần nữa, điều này củng cố cho toàn bộ câu chuyện "ngay lúc này, ngay tại đây", vì bạn không ở trong một trạng thái tinh thần cho phép nghĩ xa đến thế.

Tôi thấy thật trớ trêu khi một đứa trẻ điển hình đang ở trong trạng thái tinh thần "đừng làm phiền, con đang chơi game", thì phụ huynh lại phàn nàn rằng chúng đang "mất tập trung, hồn treo ngược cành cây". Thực tế, người chơi game đang ở trong trạng thái dòng chảy (flow), và họ đang "tập trung cao độ *vào*" game.

### Trạng thái dòng chảy (flow) trong game

Đơn giản hoá điều này một chút, chúng ta biết rằng để ở trong trạng thái dòng chảy (flow), một hoạt động phải **đầy thử thách**. Nếu nó quá dễ, bộ não chẳng có lý do gì để lãng phí các chu kỳ xử lý tinh thần dư thừa, vì một kết cục tích cực đã được đảm bảo sẵn. Nếu nó quá khó, bộ não *vẫn* chẳng có lý do gì để cố gắng hết sức, vì nó biết đằng nào mình cũng sẽ thất bại. Mục tiêu là chạm tới điểm ngọt ngào nơi người chơi có thể thành công… nhưng chỉ khi họ cố gắng hết sức. Bạn sẽ thường thấy một biểu đồ trông như thế này để minh hoạ:

![Biểu đồ dòng chảy của Csikszentmihalyi: thử thách so với kỹ năng](img/czikszentmihalyi.jpg)

Tất cả những gì biểu đồ này nói lên là nếu bạn có trình độ kỹ năng cao và được giao một nhiệm vụ dễ, bạn sẽ thấy chán; nếu bạn có trình độ kỹ năng thấp và được giao một nhiệm vụ khó, bạn sẽ thấy ức chế; nhưng nếu mức độ thử thách của một hoạt động tương xứng với trình độ kỹ năng hiện tại của bạn… trạng thái dòng chảy (flow) sẽ xuất hiện! Và điều này tốt cho game, vì đây là nơi phần lớn sự vui vẻ của game sinh ra.

Lưu ý rằng "dòng chảy (flow)" và "vui vẻ" không phải là hai từ đồng nghĩa, mặc dù chúng có liên quan đến nhau. Bạn có thể ở trong trạng thái dòng chảy (flow) mà không cần chơi game (và thực tế là không cần cảm thấy vui vẻ). Ví dụ, một nhân viên văn phòng có thể rơi vào trạng thái dòng chảy (flow) khi điền một loạt các biểu mẫu. Họ có thể đang vận hành ở ngưỡng giới hạn khả năng của mình để điền các biểu mẫu một cách hiệu quả nhất có thể, nhưng có thể không có sự học hỏi thực sự nào diễn ra, và quá trình đó có thể không vui vẻ, mà chỉ mang tính chất thiền định. (Cảm ơn Raph đã làm rõ điều này giúp tôi.)

### Một vấn đề nhỏ

Khi bạn đối mặt với một nhiệm vụ đầy thử thách, bạn sẽ giỏi hơn ở nhiệm vụ đó. Nó vui là vì bạn đang *học*, nhớ chứ? Vì vậy, hầu hết mọi người bắt đầu một hoạt động (như chơi game) với trình độ kỹ năng thấp, và nếu game cung cấp những nhiệm vụ dễ, thì mọi chuyện vẫn ổn thoả. Nhưng điều gì xảy ra khi người chơi đạt được một mức độ thành thạo nhất định? Nếu họ cứ tiếp tục nhận được những nhiệm vụ dễ y như cũ, game sẽ trở nên nhàm chán. Về bản chất, đây là điều xảy ra trong *Cờ ca-rô 3x3 (Tic-Tac-Toe)* khi một đứa trẻ chuyển sang giai đoạn hiểu được chiến lược của trò chơi.

Nhân tiện, giờ chúng ta đã có thể trả lời câu hỏi ban nãy: tại sao các game trẻ em có thể thoát tội dù thiếu vắng việc ra quyết định có ý nghĩa? Câu trả lời là trẻ nhỏ vẫn đang học những kỹ năng quý giá từ các game này: cách tung xúc xắc, cách di chuyển quân cờ trên bàn cờ, cách quay con quay, cách chơi theo lượt, cách đọc và tuân theo luật chơi, cách xác định khi nào game kết thúc và ai thắng, v.v. Những kỹ năng này không phải bẩm sinh mà phải được dạy và học thông qua việc chơi lặp đi lặp lại. Khi đứa trẻ làm chủ được những kỹ năng này, đó cũng là lúc những game không có quyết định ngừng mang lại sức hấp dẫn lâu dài.

Lý tưởng nhất, với tư cách là một nhà thiết kế game, bạn sẽ muốn game của mình có giá trị chơi lâu dài hơn một chút so với *Cờ ca-rô 3x3 (Tic-Tac-Toe)*. Bạn có thể làm gì? Game cung cấp một số giải pháp. Trong số đó có:

- Tăng dần độ khó khi game tiến triển (đôi khi chúng ta gọi đây là "nhịp độ" của game). Khi người chơi giỏi hơn, họ được tiếp cận với các Level hoặc khu vực khó hơn trong game. Điều này rất phổ biến ở các video game chia theo Level.

- Các mức độ khó hoặc chấp điểm (handicap), nơi những người chơi giỏi hơn có thể chọn đối mặt với những thử thách khó khăn hơn.

- Điều chỉnh độ khó động ("DDA"), một dạng đặc biệt của vòng phản hồi âm nơi game tự điều chỉnh độ khó trong lúc chơi dựa trên màn thể hiện của người chơi.

- Đối thủ là con người. Chắc chắn rồi, bạn có thể giỏi lên trong game… nhưng nếu đối thủ của bạn cũng đang giỏi lên, game vẫn có thể giữ được tính thử thách nếu nó có chiều sâu đủ lớn. (Cách này có thể thất bại nếu trình độ kỹ năng của các người chơi bị lệch pha nhau. Tôi thích chơi game với vợ mình, và cả hai chúng tôi thường bắt đầu ở cùng một trình độ kỹ năng với bất kỳ game mới nào thực sự cuốn hút cả hai… nhưng rồi đôi khi, một trong hai người sẽ chơi game đó rất nhiều và trở nên giỏi hơn người kia quá mức, đến nỗi game đó coi như hỏng hẳn đối với chúng tôi. Nó không còn là một thử thách nữa.)

- Các thử thách bậc thầy do người chơi tạo ra, chẳng hạn như các Level mới do người chơi tự làm bằng các công cụ tạo Level.

- Nhiều tầng lớp thấu hiểu (toàn bộ triết lý "một phút để học, cả đời để làm chủ" mà rất nhiều game chiến lược hướng tới). Bạn có thể học *Cờ vua* chỉ trong vài phút, vì chỉ có sáu loại quân cờ khác nhau… nhưng một khi đã nắm vững điều đó, bạn bắt đầu học về việc quân cờ nào mạnh nhất và hữu ích nhất trong các tình huống khác nhau, rồi bạn bắt đầu thấy được mối quan hệ giữa các quân cờ, thời gian và kiểm soát không gian, rồi bạn có thể nghiên cứu các thế khai cuộc kinh điển và các ván đấu nổi tiếng, cứ thế đi sâu mãi vào hang thỏ.

- Game *[flOw](http://www.jenovachen.com/flowingames/implementations/flowing/core.html)* của Jenova Chen mang đến một giải pháp mới mẻ cho vấn đề này: cho phép người chơi thay đổi mức độ khó ngay trong lúc chơi dựa trên hành động của họ. Bạn thấy chán ư? Lặn sâu xuống vài tầng và nhịp độ hành động sẽ tăng lên khá nhanh. Bạn bị choáng ngợp ư? Bơi ngược lên các tầng nông hơn, dễ hơn (hoặc game sẽ tự động đẩy bạn ngược lên nếu cần).

Bạn sẽ nhận thấy rằng khi chúng ta đọc trong một bài đánh giá rằng một game có "giá trị chơi lại" hoặc "nhiều giờ chơi", điều chúng ta thường *thực sự* muốn nói là game đó đặc biệt giỏi trong việc giữ chúng ta ở lại trạng thái dòng chảy (flow) bằng cách điều chỉnh mức độ khó để tiếp tục thử thách chúng ta khi chúng ta ngày càng giỏi hơn.

### Tại sao lại là game?

Bạn có thể tự hỏi, nếu trạng thái dòng chảy (flow) mang lại nhiều khoái cảm đến thế và đó là nơi phát sinh ra thứ "niềm vui" đầy bí ẩn và khó nắm bắt này, tại sao chúng ta lại thiết kế game để làm điều này mà không phải một phương tiện nào khác? Ví dụ, tại sao không thiết kế các công việc *tạo ra năng suất* để khơi gợi trạng thái dòng chảy (flow), để có thể thu hút vài triệu người cùng làm việc nhằm tìm ra phương thuốc chữa bệnh ung thư thay vì chơi *World of Warcraft*? Tại sao không thiết kế các lớp học đại học để khơi gợi trạng thái dòng chảy (flow), để một sinh viên có thể học xong một môn học 50 giờ điển hình chỉ trong một tuần (giống hệt cách họ có thể chơi hết một game RPG dài 50 giờ trên máy *PlayStation* của mình) thay vì để môn học đó kéo dài tận 10 hay 15 tuần?

Đơn giản là game có bản chất tự nhiên rất giỏi trong việc đưa người chơi vào trạng thái dòng chảy (flow), nên việc thiết kế một game vui dễ hơn nhiều so với việc thiết kế một khoá học Giải tích vui. Như Koster đã chỉ ra trong *A Theory of Fun*, bộ não là một cỗ máy khớp mẫu tuyệt vời, và việc tìm ra cũng như thấu hiểu các quy luật mẫu chính là điều diễn ra khi bộ não của chúng ta ở trong trạng thái dòng chảy (flow). Tôi nghĩ game làm nổi bật điều này cực kỳ tốt bởi vì bạn có ba tầng quy luật mẫu: cảm nhận Thẩm mỹ, nhận diện Động lực (dynamics), và cuối cùng là làm chủ Cơ chế (theo nghĩa của mô hình MDA). Vì mỗi game đều có ba lớp quy luật mẫu này, nên game thú vị gấp ba lần hầu hết các hoạt động khác.

### Game "Giáo dục giải trí" (Edutainment)

Bạn có thể nghĩ rằng, nếu game giỏi dạy học đến thế và việc học lại mang đến nhiều khoái cảm đến vậy, thì các game giáo dục hẳn phải vui hơn bất cứ thứ gì. Tuy nhiên, trên thực tế, "Giáo dục giải trí" (Edutainment) lại là một từ nhạy cảm mà chúng ta chỉ nhắc đến khi bị ép buộc, vì đại đa số các game tự quảng cáo là "vui… *và* mang tính giáo dục!" thực chất chẳng đạt được vế nào cả. Chuyện gì đang xảy ra ở đây vậy?

Nhiều game "Giáo dục giải trí" hoạt động thế này: đầu tiên bạn có một game, bạn chơi nó, và nó cũng hơi vui vui. Rồi sau đó game dừng lại, và cố nhét cho bạn một thứ *kiến thức học tập* gớm ghiếc, khó nuốt, kinh tởm nào đó. Và như một phần thưởng cho việc chịu khó học, bạn lại được chơi game tiếp. Lối chơi bị đóng khung như một *phần thưởng* cho nhiệm vụ học tập *vốn dĩ đầy khó chịu*. Chúng ta có một cái tên cho thứ này: **bông cải xanh phủ sô-cô-la**.

Tôi nghĩ thiết kế này chứa đựng một sai lầm trong tư duy, và điều này đầu độc thiết kế của những game như vậy ngay từ cấp độ nền tảng, làm vô hiệu hoá toàn bộ tiền đề ban đầu. Sai lầm đó là sự tách biệt giữa "học" và "vui" bởi vì, như giờ bạn đã biết, đây không phải là hai khái niệm tách rời mà thực chất là đồng nhất (hoặc ít nhất là có mối liên hệ mật thiết). Giả định rằng việc học thì không vui và sự vui vẻ thì không thể tự thân mang tính giáo dục đã phá hỏng toàn bộ game… và vô tình, cũng củng cố thêm quan niệm cực kỳ tai hại rằng giáo dục là một việc vặt cực nhọc chứ không phải một niềm vui.

Sẽ thật tuyệt vời nếu chúng ta có thể ngừng dạy bài học "học là không vui" đó cho con em mình. Chắc chắn cuộc sống của tôi với tư cách một người thầy sẽ dễ dàng hơn nhiều, nếu tôi không phải mất công thuyết phục sinh viên ngay từ đầu rằng các em nên có động lực nội tại để học tốt trong các lớp của tôi.

Vậy nếu bạn muốn thiết kế một game có mục đích chính là giảng dạy thì sao? Đó là một chủ đề xứng đáng có hẳn một khoá học riêng. Câu trả lời ngắn gọn của tôi là: hãy bắt đầu bằng việc tách lọc ra những khía cạnh vốn dĩ thú vị của việc học các kỹ năng bạn muốn dạy, rồi sử dụng chính những thứ đó làm cơ chế cốt lõi của bạn. Bằng cách tích hợp việc học và lối chơi làm một (thay vì giữ chúng như hai khái niệm hay hoạt động tách biệt), bạn đã tiến một bước dài hướng tới thứ thực sự xứng đáng với nhãn hiệu "vui, và mang tính giáo dục".

### Đôi lời nhắn nhủ các giảng viên

Nếu bạn đã chấp nhận mọi thứ trong bài học này cho đến giờ, bạn có thể thấy một sự tương đồng với công việc giảng dạy. Nếu việc học vốn dĩ là vui, hãy nghĩ xem bạn có thể làm gì để khơi gợi điều đó ra từ môn học của mình.

- Sinh viên của bạn được đưa ra bao nhiêu quyết định thú vị? Tôi từng đọc một số liệu thống kê rằng sinh viên đại học trung bình giơ tay phát biểu trên lớp một lần mỗi mười tuần – tức là ba quyết định có ý nghĩa mỗi năm! Bạn có thể làm tốt hơn thế không? Hãy cân nhắc việc cho phép lựa chọn bài tập (với những sự đánh đổi được thiết kế sẵn: ví dụ, một bài tập về nhà dễ nhưng nhàm chán hoặc một bài khó nhưng thú vị). Hãy đặt thật nhiều câu hỏi trên lớp để lôi kéo sinh viên tham gia. Hãy tổ chức các buổi thảo luận hoặc tranh biện trên lớp.* *

- Có phải quá nhiều sinh viên của bạn đang cảm thấy chán nản hoặc quá tải, vì lớp học của bạn đang ở mức độ khó quá thấp hoặc quá cao? Game cũng gặp vấn đề này, và thường giải quyết nó thông qua việc đưa vào nhiều mức độ khó; hãy cân nhắc áp dụng hệ thống chấm điểm phân tầng, nơi những sinh viên yếu hơn có thể qua môn nếu các em ít nhất chịu bỏ công sức nắm vững những kiến thức cơ bản, đồng thời cung cấp cho những sinh viên khá giỏi các bài tập nâng cao thú vị hơn. Hãy truyền tải nội dung khoá học theo từng lớp, đầu tiên đi qua những điều cực kỳ cơ bản theo cách "Nhập môn cho người mới" mà ai cũng hiểu được, sau đó bổ sung các chi tiết chính thực sự quan trọng, và cuối cùng đưa ra một số ứng dụng nâng cao mà chỉ một vài sinh viên có thể hiểu, nhưng đủ thú vị để các sinh viên ít nhất cũng có động lực vươn tới một chút.* *

- Những game vui nhất được thiết kế theo hướng lấy người chơi làm trung tâm, tập trung trước hết vào việc mang lại một trải nghiệm chất lượng. Bạn có thể nhận ra ngay một game mà nhà thiết kế làm ra thứ *chính họ* muốn chơi, vì nó bán được tổng cộng năm bản cho nhà thiết kế, bạn thân của nhà thiết kế, và mẹ của nhà thiết kế. Bạn cũng có thể nhận ra một game mà nhà thiết kế bắt đầu từ nội dung thay vì lối chơi; đây là những game có cốt truyện sâu sắc, cuốn hút và những tầng lớp nội dung đáng kinh ngạc, nhưng chẳng ai ngó ngàng tới vì lối chơi quá chán và người ta bỏ game chỉ sau năm phút. Lớp học của bạn sẽ ra sao nếu bạn bắt đầu soạn giáo án bằng cách nghĩ về trải nghiệm của sinh viên, thay vì thiết kế một lớp học mà *bạn* thấy thú vị (sinh viên của bạn có thể không có cùng mối quan tâm nghiên cứu với bạn), hoặc thiết kế một lớp học xoay quanh nội dung (thứ có lẽ chẳng hề hấp dẫn cho đến khi *bạn* thổi hồn vào nó)?

### Những bài học rút ra

Các quyết định chính là cốt lõi làm nên một game. Khi phân tích phê bình một game (của bạn hoặc của người khác), hãy chú ý đến việc người chơi đang đưa ra những quyết định gì, những quyết định đó có ý nghĩa đến mức nào, và *tại sao*. Bạn càng hiểu rõ điều gì làm cho một số quyết định trở nên cuốn hút hơn những quyết định khác, bạn càng có khả năng trở thành một nhà thiết kế game giỏi hơn.

Game giỏi một cách phi thường trong việc dạy các kỹ năng mới cho người chơi. (Những kỹ năng đó có *hữu ích* hay không thì tuỳ thuộc vào từng game.) Việc học một kỹ năng mới – thông qua việc được giao một thử thách buộc bạn phải cố gắng hết sức và nâng cao trình độ kỹ năng của mình – là một trong những điều kiện tiên quyết để đưa người chơi vào trạng thái dòng chảy (flow). Trạng thái dòng chảy (flow) là một trạng thái mang lại khoái cảm mãnh liệt cho bộ não, và phần lớn cảm giác "vui vẻ" đến từ việc chơi game bắt nguồn từ việc ở trong dòng chảy (flow).

Thế đấy! Bí ẩn đã được giải đáp! Giờ bạn đã biết tất tần tật những gì cần biết về việc sự "vui vẻ" đến từ đâu và làm sao để tạo ra nó. Được rồi, không hẳn đâu. Nhưng đây là một khởi đầu, và chúng ta sẽ đào sâu hơn một chút vào bản chất của sự "vui vẻ" vào thứ Năm tới.

### Phản hồi

Nếu bạn có thời gian, trước khi bắt đầu Bài chơi về nhà bên dưới, vui lòng dành thời gian đưa ra **phản hồi mang tính xây dựng** cho ít nhất ba bài đăng khác thuộc chủ đề game nghệ thuật từ Level 6 (được đăng trên [diễn đàn](http://gamedesignconcepts.aceboard.com/)). Nếu chính bạn cũng đã đăng một game, hãy đưa ra phản hồi cho các bài đăng khác nằm trong cùng hạng mục với bài bạn đã đăng. Nếu lần trước bạn không thể đăng game, hãy chọn bất kỳ chủ đề nào trong bốn chủ đề khiến bạn hứng thú nhất (xem phần cuối của [Level 6](https://gamedesignconcepts.wordpress.com/2009/07/16/level-6-games-and-art/) để biết chi tiết).

Hãy cố gắng hoàn thành phần phản hồi của bạn vào hoặc trước thứ Năm, ngày 23 tháng 7, 12 giờ trưa giờ GMT.

### Bài chơi về nhà

Lần này, hãy cùng rèn luyện khả năng cung cấp các quyết định có ý nghĩa cho người chơi. Chúng ta sẽ làm một bản mod của một game. (Bài chơi về nhà này được phỏng theo Thử thách 6-1 trong giáo trình *Challenges*.)

Dưới đây là luật chơi cơ bản của card game dành cho trẻ em mang tên *War*:

- Số người chơi: 2

- Vật liệu: một bộ bài tây tiêu chuẩn 52 lá (đã bỏ các lá Joker)

- Thiết lập: Xào bộ bài và chia đều một nửa cho mỗi người chơi. Người chơi cầm các lá bài của mình thành một chồng úp duy nhất.

- Diễn biến lượt chơi: Cùng lúc, hai người chơi lật ngửa lá bài trên cùng của chồng bài mình. Nếu hai lá bài có giá trị (số) không bằng nhau, lá có giá trị cao hơn sẽ thắng "trận đánh" đó và người chơi đó lấy cả hai lá bài đặt sang một bên vào chồng bài bỏ (Át là cao nhất, sau đó đến Già, Đầm, Bồi, rồi từ 10 giảm dần xuống 2). Khi một người chơi hết bài trên chồng bài rút, họ lấy chồng bài bỏ của mình và lật úp lại để tạo thành một chồng bài mới.

- Chiến tranh (War): Nếu hai người chơi lật ra hai lá bài có giá trị bằng nhau, một cuộc "chiến tranh" sẽ nổ ra. Mỗi người chơi chia ra ba lá bài úp, sau đó lật ngửa một lá bài mới, và người nào có lá bài mới lật ngửa có giá trị cao hơn sẽ thắng toàn bộ số bài úp và bài ngửa đó. Quá trình này được lặp lại nếu hai lá bài mới lật ngửa lại có cùng giá trị, tiếp tục với các cuộc "chiến tranh" bổ sung cho đến khi cuối cùng có một người thắng.

- Kết thúc: Trò chơi kết thúc khi một người chơi hết sạch bài, *hoặc* khi một người chơi phải đánh bài cho một cuộc "chiến tranh" nhưng họ không còn đủ bài trong cả chồng bài rút lẫn chồng bài bỏ. Người chơi đó thua cuộc, và đối thủ của họ chiến thắng.

Trò chơi này hoàn toàn không có bất kỳ quyết định nào. Trò chơi tự vận hành một cách máy móc, và người chơi chỉ đóng vai trò như những công cụ để diễn nốt ván bài đến kết cục đã được định sẵn của nó.

Hãy thay đổi luật chơi sao cho kết cục của game được định đoạt chủ yếu bởi **kỹ năng**, và game giờ đây có những **quyết định thú vị, có ý nghĩa**.

Hãy đăng bài vào mục diễn đàn gần nhất với trình độ kỹ năng và kinh nghiệm của bạn với tư cách là một nhà thiết kế:

Người mới bắt đầu, có ít hoặc chưa có kinh nghiệm nào trước khi tham gia khoá học này.

![Vòng tròn xanh lá: mức dễ](img/greencircle.gif)

Trung cấp, đã từng học qua một số khoá hoặc tiếp xúc với thiết kế game nhưng có ít hoặc chưa có kinh nghiệm làm việc chuyên nghiệp.

![Ô vuông xanh dương: mức vừa](img/bluesquare.gif)

Nâng cao, có ít nhất một chút kinh nghiệm chuyên nghiệp với tư cách là nhà thiết kế game đã có sản phẩm phát hành.

![Kim cương đen: mức khó](img/blackdiamond.gif)

Hãy đăng bài của bạn vào hoặc trước thứ Năm, ngày 23 tháng 7, 12 giờ trưa giờ GMT. Sau đó, hãy **đưa ra phản hồi mang tính xây dựng** cho ít nhất hai bài đăng khác trong cùng mục diễn đàn, *và* ít nhất ba bài đăng ở một mục diễn đàn "thấp hơn" mục của bạn nếu bạn đã đăng bài ở mục Ô vuông xanh dương hoặc Kim cương đen.

### Thử thách nhỏ

Hãy thêm một luật chơi mang lại những quyết định thú vị cho *Trivial Pursuit* mà có thể diễn đạt gọn trong 135 ký tự trở xuống. Đăng nó lên Twitter kèm thẻ #GDCU. Mỗi người chỉ một thay đổi luật chơi thôi nhé! Hãy tweet trước 12 giờ trưa giờ GMT ngày 23 tháng 7.

### Lời kết

Nếu bạn vẫn còn tò mò, thì "Csikszentmihalyi" được phát âm là "Chick-sent-me-high". Nghiêm túc đấy, tôi không bịa ra đâu. Nó không chính xác tuyệt đối, nhưng đó là cách phiên âm gần đúng nhất có thể bằng tiếng Anh rồi.



# Level 8: Các loại niềm vui, các kiểu người chơi

<p class="src">Nguyên tác: *Game Design Concepts*, Level 8: Kinds of Fun, Kinds of Players, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/23/level-8-kinds-of-fun-kinds-of-players/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Hôm thứ Hai vừa rồi, chúng ta đã khám phá ra rằng "niềm vui" thực chất chỉ là một cách gọi khác của "việc học", và việc đưa người chơi vào trạng thái dòng chảy (flow) chính là cội nguồn của thứ "niềm vui" khó nắm bắt này. Hôm nay, chúng ta sẽ đào sâu hơn vào khái niệm này để tìm hiểu thêm về "niềm vui", đi sâu vào "8 loại niềm vui" của LeBlanc *et al.* và liên hệ điều đó trở lại với lý thuyết dòng chảy (flow) cũng như nhiều thứ khác.

Hiện tại chúng ta đã có ý niệm về việc cái *gì* là vui, nhưng sẽ hữu ích hơn nếu biết *tại sao* những thứ này lại vui. Liệu có những loại niềm vui mới nào đang chờ được khám phá hay không?

### Thông báo khoá học

Cuối tuần này tôi sẽ tham dự [Protospiel](http://www.protospiel.org/), nên có thể tôi sẽ phản hồi email hoặc phê duyệt tài khoản diễn đàn hơi chậm một chút. Tương tự, bài học thứ Hai tuần tới có thể sẽ được đăng trễ đôi chút, tuỳ thuộc vào tình trạng sức khoẻ của tôi khi quay về.

### Kết quả thử thách nhỏ

Dưới đây là một vài câu trả lời tiêu biểu cho thử thách nhỏ từ lần trước (đề xuất một thay đổi về luật chơi để thêm các quyết định thú vị vào *Trivial Pursuit*):

- Người chơi trả lời sẽ nghe cả sáu câu hỏi trên thẻ bài, sau đó dự đoán số câu mình sẽ trả lời đúng. Nếu họ không đánh giá quá cao số câu mình trả lời đúng, họ sẽ nhận được N điểm (trong đó N là số câu trả lời đúng); ngược lại họ sẽ không được điểm nào. Có lẽ người chơi sẽ thi đấu để đạt tổng điểm thay vì di chuyển quanh bàn cờ. Quyết định này trở nên thú vị khi người chơi không hoàn toàn chắc chắn liệu một câu trả lời có đúng hay không, và họ phải chọn mức độ rủi ro của mình (dựa trên mức độ chắc chắn của bản thân và điểm số tương đối của họ).

- Sau khi giành được một miếng nêm (wedge), bạn có thể chọn tiếp tục trả lời các câu hỏi bổ sung trên thẻ để lấy thêm miếng nêm (hoặc thêm lượt), nhưng nếu trả lời sai một câu thì bạn sẽ mất toàn bộ số miếng nêm đã kiếm được trong lượt đó. Một cơ chế thử vận may (push-your-luck) đầy thú vị.

- Thay vì tung xúc xắc để di chuyển, người chơi có thể thử trả lời một câu hỏi có màu tương ứng với một ô gần đó (bất kỳ đâu trong phạm vi 6 ô) để di chuyển tới đó. Nếu thất bại, họ sẽ không được di chuyển. Một cơ chế rủi ro/phần thưởng khác, nơi bạn đánh cược việc lãng phí hoàn toàn lượt đi của mình để đổi lấy sự di chuyển chính xác hơn.

- Mỗi lượt một lần, bạn có thể ép một người chơi khác trả lời thay một câu hỏi sau khi đã nghe nội dung câu hỏi đó. Nếu họ trả lời sai, lượt của bạn tiếp tục; nếu họ trả lời đúng, lượt của bạn kết thúc. Gợi nhớ đến game *You Don’t Know Jack*.

- Bạn có thể sở hữu nhiều hơn một miếng nêm cùng màu. Bạn được phép trao đổi với đối thủ bất cứ lúc nào.

- Bạn tự đọc câu hỏi của chính mình. Sau khi xem đáp án, nếu trả lời sai, bạn có thể nói dối (bluff) và tuyên bố rằng mình đã trả lời đúng. Nếu không ai bắt bẻ (challenge) bạn, thì cứ tiếp tục như thể bạn đã trả lời đúng. Nếu bạn bị bắt bẻ… chà, dòng tweet gốc không nói rõ, nhưng có lẽ người thắng trong màn bắt bẻ sẽ được gì đó và người thua sẽ mất gì đó. Tôi đề xuất rằng người thua trong màn bắt bẻ sẽ mất lượt tiếp theo, và nếu người bắt bẻ đoán đúng thì lượt chơi lập tức chuyển sang cho họ (có thể bỏ qua lượt của những người chơi khác trong quá trình đó).

### Bài đọc

Hãy đọc các tài liệu sau:

- *[Natural Funativity](http://www.gamasutra.com/features/20041110/falstein_01.shtml)*, của Noah Falstein. Chúng ta đã nói rất nhiều về việc cái gì là vui, và từ Khung MDA (MDA Framework) chúng ta biết có nhiều loại niềm vui khác nhau. Nhưng ngay từ đầu tại sao những thứ này lại vui, còn những thứ khác thì không? Noah đưa ra một lý thuyết rất hữu ích.

- *[Clubs, Diamonds, Hearts, Spades: Players Who Suit MUDs](http://www.mud.co.uk/richard/hcds.htm)*, của Richard Bartle. Nếu bạn quá trẻ để biết MUD là gì, thì về cơ bản nó là tiền thân của thể loại MMO ngày nay. Hãy thay từ "MUD" bằng "World of Warcraft" và bài viết vẫn hoàn toàn hợp lý.

- Bạn cũng có thể thấy hữu ích khi xem lại *[MDA Framework](http://www.cs.northwestern.edu/~hunicke/MDA.pdf)*, cụ thể là phần nói về 8 loại niềm vui.

### Các loại niềm vui

Bạn hẳn còn nhớ từ Khung MDA rằng các tác giả đã liệt kê 8 loại niềm vui. Đó là:

- **Cảm giác (Sensation)**. Game có thể tác động trực tiếp đến các giác quan. Hãy nghĩ đến phần "mãn nhãn đã tai" về âm thanh và hình ảnh của video game; cảm giác xúc giác từ những con đường và ngôi nhà bằng gỗ trong *Settlers of Catan*; hay sự vận động thể chất khi chơi thể thao, *Dance Dance Revolution*, hoặc bất kỳ game nào trên hệ máy Nintendo *Wii*.

- **Tưởng tượng (Fantasy)**. Game có thể cung cấp một thế giới giả tưởng (một số người có thể gọi một cách cay nghiệt là "thoát ly thực tại") thú vị hơn thế giới thực.

- **Tự sự (Narrative)**. Như chúng ta đã đề cập thoáng qua trước đó, game có thể bao gồm các câu chuyện, dù là loại được cài cắm sẵn mà các nhà thiết kế đặt vào đó, hay loại tự nảy sinh được tạo ra thông qua hành động của người chơi.

- **Thử thách (Challenge)**. Một số game, đặc biệt là các game arcade cổ điển, thể thao chuyên nghiệp, và một số board game mang tính cạnh tranh cao như cờ vua và cờ vây, có được niềm vui phần lớn từ sự kịch tính của việc tranh tài. Ngay cả các game chơi đơn như *Minesweeper* hay các hoạt động như leo núi cũng vui chủ yếu nhờ việc vượt qua một thử thách khó khăn.

- **Gắn kết cộng đồng (Fellowship)**. Nhiều game có yếu tố xã hội rất cao. Tôi nghĩ chính yếu tố này đã giúp nhiều board game của Mỹ như *Monopoly* tiếp tục bán được rất nhiều bản mỗi năm, bất chấp những quyết định kém thú vị và các cơ chế tẻ nhạt. Không phải bản thân cái game, mà chính sự tương tác xã hội với gia đình mới là thứ mọi người nhớ về một cách đầy trìu mến từ thời thơ ấu của họ.

- **Khám phá (Discovery)**. Yếu tố này hiếm gặp trong board game, nhưng có thể tìm thấy trong các game thiên về thám hiểm như *Tikal* và *Entdecker*. Nó phổ biến hơn trong các video game phiêu lưu và nhập vai, đặc biệt là các game thuộc dòng *Zelda* và *Metroid *.

- **Thể hiện bản thân (Expression)**. Với khái niệm này, tôi nghĩ các tác giả MDA muốn nói đến khả năng thể hiện chính mình thông qua lối chơi. Ví dụ bao gồm các game như *Charades* hoặc *Poker*, nơi cách bạn diễn xuất ít nhất cũng quan trọng ngang với các hành động khác bạn thực hiện trong game; *Dungeons & Dragons*, nơi nhân vật bạn tạo ra phần lớn là sự thể hiện ý tưởng cá nhân của riêng bạn; hoặc các video game thế giới mở và mô phỏng như *The Sims*, *Grand Theft Auto*, *Oblivion* hay *Fable*, vốn chủ yếu tập trung vào việc cung cấp cho người chơi những công cụ cần thiết để tự tạo ra trải nghiệm tuỳ chỉnh của riêng họ.

- **Thả mình / Tận hiến (Submission)**. Một cái tên thường khiến sinh viên của tôi cười khúc khích với đầu óc đen tối của họ, nhưng ý định của nó là chỉ việc chơi game như một sở thích duy trì liên tục thay vì một sự kiện đơn lẻ. Hãy nghĩ đến metagame và cộng đồng giải đấu trong *Magic: the Gathering*, yêu cầu của một bang hội (guild) phải có mặt tại các buổi họp định kỳ trong *World of Warcraft*, hay thậm chí là việc chơi game theo nghi thức định kỳ tại một nhóm chơi board game hoặc nhập vai trên bàn hàng tuần.

Hãy nhớ rằng đây không phải là những lựa chọn theo kiểu "được ăn cả, ngã về không". Game có thể chứa đựng nhiều loại niềm vui, với các mức độ khác nhau.

Tại sao không tạo ra một game có tất cả tám loại niềm vui? Chẳng phải đó sẽ là chén thánh của các loại game, một game vui cho tất cả mọi người sao? Tiếc là không. Chỉ vì đây là những loại niềm vui khác nhau không có nghĩa là *tất cả mọi người* đều thấy *cả tám* thứ này vui chút nào. Không chỉ các game khác nhau cung cấp các tổ hợp và tỷ lệ tương đối khác nhau của các loại niềm vui, mà những người chơi khác nhau cũng thấy các tổ hợp khác nhau vui nhiều hay vui ít hơn những người khác. Khoảng một nửa số người tôi gặp nghĩ rằng cờ vua rất vui, và nửa còn lại thì không; thẩm mỹ "niềm vui" không tự sinh ra từ một mình cái game, mà từ sự kết hợp giữa game và người chơi.

Đây có phải là tám loại niềm vui *duy nhất* không? Không; ngay cả các tác giả cũng thừa nhận danh sách trên là chưa đầy đủ. Có rất nhiều hệ thống phân loại ngoài kia để xác định các loại niềm vui khác nhau, bao gồm [bốn chìa khoá niềm vui](http://xeodesign.com/whyweplaygames.html) của Nicole Lazzaro, hay [mười bốn hình thức niềm vui](http://www.gamasutra.com/features/20011012/garneau_01.htm) của Pierre-Alexandre Garneau. Ngay cả 8 loại niềm vui từ bài báo về MDA cũng gây tranh cãi. Liệu có ý nghĩa gì khi tách bạch Tưởng tượng và Tự sự, hay chúng chỉ là hai cách nhìn nhận cùng một loại niềm vui? Liệu Thả mình / Tận hiến có thực sự là một loại niềm vui, hay nó là thứ xảy ra khi bạn có một game đủ hấp dẫn để đạt được vị thế của một "sở thích" – nó là *nguyên nhân* hay *kết quả*? Chính xác thì cái gì được tính là "thể hiện bản thân" và cái gì thì không?

Và toàn bộ câu chuyện "niềm vui là học, học là vui" từ lần trước sẽ nằm ở đâu trong cuộc thảo luận này?

### Tiến hoá (không có Pokemon)

Câu trả lời của Falstein là làm một chuyến du hành ngược về thời tiền sử sơ khai, khi loài người còn ở giai đoạn săn bắt - hái lượm. Người nguyên thuỷ phải học nhiều kỹ năng để sinh tồn và sinh sản. Nếu chúng ta thấy vui khi học một số kỹ năng nhất định, chúng ta sẽ có nhiều khả năng thực hành chúng hơn, và do đó có nhiều khả năng sống sót, sinh sản và truyền lại gen của mình cho thế hệ sau hơn. Theo thời gian, những thứ giúp chúng ta có khả năng sống sót cao nhất cuối cùng lại trở thành những thứ mà ngày nay chúng ta thấy "vui". Lưu ý rằng không phải tất cả các kỹ năng săn bắt - hái lượm nguyên thuỷ đều nhất thiết *hữu ích* trong ngày nay, nhưng hệ gen của chúng ta vẫn chưa có đủ thời gian để bắt kịp với công nghệ của chúng ta.

Nói ngắn gọn: **nếu một người tiền sử thấy nó hữu ích, bạn sẽ thấy nó vui.**

Falstein đề xuất ba loại niềm vui: "niềm vui thể chất" (hữu ích cho mọi kỳ tích thể chất giúp chúng ta chiến đấu hoặc thoát khỏi nguy hiểm), "niềm vui tinh thần" (phần giải quyết vấn đề trong bộ não đã mang lại cho chúng ta những thứ hữu ích như bánh xe và lửa), và "niềm vui xã hội" (lợi ích của việc tụ họp thành nhóm để cùng nhau sinh tồn… và tất nhiên, để sinh sản).

Khi lần đầu tiên nhìn thấy điều này, tôi đã nghĩ "wow!" Ngoại trừ việc tôi đánh vần nó là "WoW"… bởi vì, *World of Warcraft* là gì nếu không phải là niềm vui thể chất (chiến đấu), niềm vui tinh thần (tối ưu hoá trang bị và kỹ năng của bạn), và niềm vui xã hội (những nàng Night Elf nhảy múa)?

Nhưng chúng ta có thể áp dụng quá trình tư duy tiến hoá này cho bất kỳ "loại niềm vui" nào. Hãy cùng xem xét một vài loại trong 8 loại niềm vui của MDA trong bối cảnh này:

- Cảm giác bao gồm vận động thể chất (tốt cho việc phát triển cơ bắp) và nhìn ngắm, lắng nghe những thứ thú vị (tốt cho việc phát hiện cơ hội hoặc nguy hiểm).

- Tưởng tượng cho phép phần kịch bản "giả sử như" trong bộ não của chúng ta trở nên mạnh mẽ hơn, giúp chúng ta nảy ra những ý tưởng mới lạ.

- Tự sự hữu ích cho việc truyền đạt thông tin và kinh nghiệm sống còn cho những người khác trong nhóm của bạn, làm tăng cơ hội sống sót cho *tất cả* mọi người.

- Thử thách là một cách thuận tiện để những người khác nhau thể hiện sự thống trị lẫn nhau theo một cách tương đối an toàn – "Tôi có thể ném hòn đá này xa hơn anh" hữu ích hơn nhiều so với "hãy đánh nhau đến chết" nếu bạn đang cố gắng xây dựng một bộ lạc.

- Gắn kết cộng đồng mở ra khả năng tiếp cận các nguồn thức ăn mới (một mình bạn có thể bị giết khi săn một con thú lớn, nhưng cả một nhóm cùng nhau có thể hạ gục nó). Cũng khá khó để truyền lại vật chất di truyền của bạn cho thế hệ sau nếu bạn chỉ có một mình.

- Khám phá là thứ khiến chúng ta muốn thám hiểm vùng lãnh thổ lân cận. Chúng ta càng biết nhiều về lãnh thổ, càng có nhiều địa điểm tiềm năng để tìm kiếm thức ăn và nơi trú ẩn.

- Thể hiện bản thân có lẽ xuất phát từ chính phần bản năng bên trong chúng ta vốn được lập trình sẵn để giao tiếp thông qua ngôn ngữ. Ngôn ngữ, và giao tiếp nói chung, là những thứ cực kỳ hữu ích.

- Thả mình / Tận hiến thì… chà, tôi không chắc về cái này lắm. Có lẽ nó *là* kết quả của niềm vui chứ không phải nguyên nhân.

### Khám phá những loại niềm vui mới

Chúng ta có thể làm điều này theo chiều ngược lại. Thay vì lấy một thứ gì đó vui và truy ngược nó về phần não bò sát của chúng ta, chúng ta có thể tách riêng các kỹ năng mà tổ tiên săn bắt - hái lượm của chúng ta có thể đã cần để sinh tồn, và sau đó dùng điều đó để suy ra thứ mà chúng ta sẽ thấy vui. Ví dụ, dưới đây là một số hoạt động thường thấy trong game:

- **Sưu tầm (Collection)**. Đây là phần "hái lượm" của săn bắt - hái lượm, vì vậy bạn sẽ kỳ vọng nó mang lại niềm vui. Và đúng là như vậy. Khi tôi còn nhỏ, trước khi video game trở nên phổ biến khắp nơi, sở thích phổ biến nhất thế giới là sưu tầm tem. Trong nhiều board game, bạn thu thập tài nguyên hoặc các quân dấu (token). Người chơi Trading Card Game thì sưu tầm thẻ bài. Trong thế giới video game, chúng ta đã sưu tầm mọi thứ kể từ khi Mario lần đầu tiên bắt đầu nhặt những đồng xu.

- **Tư duy không gian (Spatial Reasoning)**. Người nguyên thuỷ cần phải hiểu rõ các mối quan hệ không gian để chế tạo các công cụ hữu ích (ví dụ, nếu bạn muốn tìm một cây gậy lớn để làm một chiếc thang hoặc cây cầu thô sơ, bạn cần có khả năng ước lượng chiều dài; nếu bạn muốn ghép hai mảnh gỗ lại với nhau, bạn cần có khả năng tính toán làm sao cho chúng khớp nhau). Nhiều game tận dụng các mối quan hệ không gian, từ *Tetris* cho đến *Pente*.

- **Thăng tiến (Advancement)**. Tôi xem đây là một dạng siêu kỹ năng (meta-skill), kỹ năng học các kỹ năng mới, thứ rõ ràng là hữu ích đối với một người nguyên thuỷ cần phải học rất nhiều kỹ năng. Chúng ta thấy điều này được hình thức hoá trong game mọi lúc, từ Điểm kinh nghiệm (Experience Points) và Cấp độ (Level) lộ thiên cho đến việc tìm kiếm vật phẩm mới hoặc mua vũ khí mới mang lại cho chúng ta chỉ số tốt hơn hay năng lực mới.

- **Tìm đường tắt (Finding Shortcuts)**. Việc tìm ra những cách mới lạ, chưa từng được khám phá để giải quyết vấn đề theo những cách tốn ít công sức hơn bình thường đã giúp người nguyên thuỷ bảo tồn năng lượng của họ; theo nghĩa đó, sự lười biếng có thể là một đức tính tốt. Trớ trêu thay, trong game, điều này thường mang hình thức của việc cố tình phá luật và gian lận.

- **Phá hoại / Chơi xấu (Griefing)**. Giống như các hình thức cạnh tranh khác, việc hạ bệ người khác là một cách để thể hiện sự thống trị và vượt trội so với đồng loại. (Đúng vậy, một số người trong chúng ta thấy điều đó thật phiền phức và trẻ con, nhưng người tiền sử vốn đâu có nổi tiếng về sự nhạy cảm về mặt cảm xúc.)

Có lẽ bạn có thể nghĩ ra những loại niềm vui khác. Hãy thoải mái bổ sung vào danh sách trong phần Bình luận của bài đăng blog này nhé.

### Game thay đổi theo thời gian

Việc chơi nói chung, và game nói riêng, giúp chúng ta rèn luyện những kỹ năng cần thiết cho tuổi trưởng thành. Trong khi những thứ chúng ta thấy vui cần hàng triệu năm tiến hoá để thay đổi, thì các game chúng ta chơi có thể thay đổi theo từng thế hệ. Do đó, bạn có thể biết được rất nhiều điều về các giá trị của một xã hội bằng cách nhìn vào những game phổ biến nhất của xã hội đó. (Vài thế kỷ trước khi hầu hết mọi người đều là nông dân, việc thu hoạch ngũ cốc là một chuyện hệ trọng đối với rất nhiều người. Ngày nay thì không phải vậy, nên chúng ta không thấy sự thống trị của các "game thu hoạch ngũ cốc" trong thế giới đương đại của mình.)

Điều này mang lại thêm một điểm khởi đầu tiềm năng nữa khi thiết kế một game. Hãy nghĩ xem những loại kỹ năng nào hữu ích ở tuổi trưởng thành trong nền văn hoá của bạn. Tìm mối liên hệ giữa những kỹ năng đó với các kỹ năng cần thiết để một người săn bắt - hái lượm nguyên thuỷ sinh tồn. Sau đó, hãy thiết kế một game rèn luyện những kỹ năng đó. Hầu hết các game học tập thành công đều làm điều này, bằng cách tích hợp việc học *vào bên trong* game. Các hành động trong game hoặc là bao gồm việc sử dụng các kỹ năng cần học, hoặc việc học một kỹ năng chính là điều kiện chiến thắng của game. Trong cả hai trường hợp, lối chơi đều hoà hợp với niềm vui và sự thích thú vốn có của việc học, và bạn có thể tạo ra một game "giáo dục" mà vẫn vui. Lưu ý rằng điều này trái ngược hoàn toàn với các game "Giáo dục giải trí" (Edutainment) điển hình vốn đòi hỏi việc học vẹt như một điều kiện tiên quyết để được chơi, hoặc tách rời việc học khỏi lối chơi, điều mà hết lần này đến lần khác đã được chứng minh là *không hề* vui.

### Một vấn đề

Vậy là, giờ đây có vẻ như chúng ta đã có tất cả câu trả lời. Trạng thái dòng chảy (flow) mang lại sự dễ chịu. Chúng ta bị thúc đẩy bởi những khuynh hướng bẩm sinh nhằm xây dựng các kỹ năng săn bắt - hái lượm hữu ích. Game có thể khai thác những điều này để tạo ra thứ mà chúng ta gọi là "niềm vui".

Chỉ có vậy thôi sao?

Chà, không hẳn.

Đầu tiên, chúng ta phải đặt câu hỏi về nỗi ám ảnh tập thể của mình đối với cái chuyện "niềm vui" này. Niềm vui không phải là cảm xúc dễ chịu duy nhất. Ví dụ, các nhà thiết kế thường nói về:

- **Fiero**, cảm giác hân hoan chiến thắng khi hoàn thành một nhiệm vụ quan trọng, đầy thử thách. "Bạn đỉnh thật đấy!"

- **Schadenfreude**, cảm giác hả hê khi một đối thủ thất bại ở việc gì đó. "Bi kịch là khi tôi vấp ngón chân; hài kịch là khi anh rơi xuống vực chết."

- **Naches**, cảm giác tự hào ấm áp về giá trị bản thân mà bạn có được khi con cái, học trò, hoặc người khác mà bạn đang dìu dắt đạt được thành công. "Ta tự hào về con lắm!"

- **Kvell**, cảm xúc bạn thấy khi khoe khoang về con cái, học trò của mình, v.v. "Con tôi là học sinh danh dự ở trường Tiểu học Gì-Đó đấy."

Không có cảm xúc nào trong số này có thể được mô tả chính xác là "vui" cả. Cũng không có cảm xúc nào liên quan trực tiếp đến trạng thái dòng chảy (flow). Nhưng chúng đều mang lại sự dễ chịu. Và chúng chắc chắn có thể bổ sung điều gì đó cho một trải nghiệm lối chơi.

Ngoài ra, như chúng ta đã thảo luận khi nói về game nghệ thuật (art games), "niềm vui" không nhất thiết là mục đích duy nhất để tạo ra game. Chúng ta có thể đọc *War and Peace* và nói rằng đó là một cuốn sách hay, nhưng chúng ta sẽ không gọi nó là vui. Chúng ta có thể nói rằng *Schindler’s List* và *Saving Private Ryan* là những bộ phim tuyệt vời, nhưng mọi người sẽ nhìn chúng ta rất kỳ lạ nếu chúng ta nói một trong hai bộ phim đó vui. *Macbeth* không hẳn là vui. Ngắm nhìn bức *Mona Lisa* không vui. Tin tức hàng ngày hiếm khi vui. Tuy nhiên, tất cả những thứ này đều có thể mang ý nghĩa sâu sắc.

Một nhà phê bình game có thể nhận xét về bức *Mona Lisa*: "Hình ảnh tuyệt vời, nhưng chỉ có một Level, tính tương tác thấp, không có nhiều giá trị chơi lại. Thú vị đấy, nhưng không vui lắm. 2/10."

Phần còn lại của chúng ta thì sẽ không nói vậy.

Vì vậy, tiền đề mà tôi đã bắt đầu vào thứ Hai tuần trước – "công việc của một nhà thiết kế game là làm cho game trở nên vui" – là điều mà tất cả các bạn hẳn phải cảm thấy hơi không thoải mái tính đến lúc này. Niềm vui chắc chắn là một thành phần mạnh mẽ của nhiều game, nhưng game không nhất thiết phải bị giới hạn ở điều đó. Vai trò của chúng ta với tư cách là những nhà thiết kế game vượt *xa hơn* việc làm cho một game trở nên vui. Công việc của một nhà thiết kế game là **kiến tạo một trải nghiệm lối chơi có ý nghĩa**.

Niềm vui chỉ tình cờ là một cách thuận tiện và dễ dàng để làm điều này. Nhưng đừng bao giờ quên rằng đó không phải là cách *duy nhất*.

### Một vấn đề khác

Koster chỉ ra trong cuốn *A Theory of Fun* rằng người chơi, về bản chất, rất lười biếng. Họ có xu hướng tìm kiếm những game tương tự như những game mà họ đã chơi giỏi sẵn, nhờ vậy họ không phải học một thứ gì đó mới, điều này làm giảm lượng niềm vui học hỏi mà họ có thể nhận được. Họ có xu hướng tìm kiếm các lỗ hổng, lỗi khai thác được (exploits) và mánh gian lận, những thứ tương tự cũng đi đường vòng qua quá trình học hỏi đầy thú vị. Người chơi tự làm cho game kém vui đi – nhưng họ vẫn cứ làm vậy.

Công bằng mà nói, các nhà thiết kế game cũng làm điều này. Có lẽ chúng ta còn làm điều này nhiều hơn hầu hết người chơi, vì chúng ta quá dày dạn kinh nghiệm trong việc tìm ra các khuôn mẫu trong game và nhìn thấu các hình thức quá nhanh. Điều này dẫn đến rất nhiều tác phẩm ăn theo, thiếu đột phá. Cá nhân tôi, game đầu tiên tôi từng làm là một game thẻ bài sưu tầm (collectible card game), và ngay cả bây giờ tôi vẫn theo bản năng muốn thêm thẻ bài, bộ bài tuỳ chỉnh, các quyết định chi phí/lợi ích, và khái niệm độ hiếm vào mọi game tôi làm. Một nhà thiết kế khác mà tôi biết lại nhìn nhận mọi thứ dưới lăng kính của game nhập vai (RPG). Một đồng nghiệp khác của tôi thì cố biến mọi thứ thành một game mô phỏng (Sim). Hầu hết chúng ta, tôi nghĩ, đều có xu hướng tư duy theo một thể loại ngay cả khi đang làm việc ở một thể loại khác. Theo kinh nghiệm của tôi, đó thường là thể loại của game đầu tiên mà chúng ta làm việc một cách chuyên nghiệp.

Có điều gì bên trong chúng ta khiến chúng ta thích loại game này hơn loại game khác không? Nếu mọi chuyện đơn giản chỉ là "gu cá nhân" thì tại sao chúng ta lại thấy nhiều sự giao thoa đến vậy giữa các game thủ?

### Các kiểu người chơi

Điều này đưa chúng ta đến với Bartle và các kiểu người chơi của ông. Cũng giống như các loại niềm vui (và các định nghĩa về game), chúng ta thấy không thiếu người sẵn sàng đưa ra lý thuyết của riêng họ về các kiểu người chơi. Vậy tại sao lại đọc Bartle chứ không phải ai khác? Thứ nhất, bài tiểu luận của Bartle là bài đầu tiên thuộc thể loại này nhận được sự quan tâm và chấp nhận rộng rãi, nên nó rất quan trọng về mặt lịch sử; thứ hai, vì có những khía cạnh nhất định trong đó tạo nên một sự mổ xẻ đầy thú vị.

Hãy cùng xem xét bốn kiểu người chơi được đề xuất trong một game MUD (hoặc MMO):

- **Người chinh phục (Achievers)** thấy thích thú khi gia tăng sức mạnh, thăng cấp, và nhìn chung là "chiến thắng" game (trong phạm vi mà một game diễn ra liên tục, không bao giờ kết thúc có thể được gọi là "chiến thắng").

- Người khám phá (Explorers )muốn thám hiểm thế giới, xây dựng bản đồ tư duy về các khu vực khác nhau trong đầu, và nhìn chung là tìm hiểu xem có những gì xung quanh mình.

- Người giao lưu (Socializers )sử dụng game như một phương tiện xã hội. Họ chơi vì sự tương tác với những người chơi khác. Các hệ thống lối chơi chỉ là một cái cớ thuận tiện để tụ tập và chơi cùng bạn bè.

- **Kẻ phá đám (Killers )**(ngày nay chúng ta gọi họ là "griefers") tìm thấy niềm vui từ việc phá hỏng niềm vui của người khác.

Động lực của mỗi kiểu người chơi là gì? Tại sao họ lại làm những điều họ làm? Điều này liên hệ trở lại với các loại niềm vui khác nhau.

So sánh danh sách các kiểu người chơi của Bartle và 8 loại niềm vui của MDA, chúng ta thấy những điểm tương đồng. Người chinh phục ưa chuộng niềm vui Thử thách. Người khám phá dường như thích niềm vui Khám phá. Người giao lưu thì hoàn toàn hướng về niềm vui Gắn kết cộng đồng. Còn Kẻ phá đám… chà, họ không khớp với một loại niềm vui cụ thể nào trong MDA, nhưng niềm vui Phá hoại / Chơi xấu mà tôi đề xuất bổ sung dường như rất phù hợp.

Các hệ thống phân loại kiểu người chơi khác cũng cho thấy những mối tương quan tương tự: mỗi "kiểu người chơi" thực chất là một loại niềm vui, hoặc một sự kết hợp của nhiều loại niềm vui, được nhân cách hoá. Hai khái niệm này (các kiểu người chơi và các loại niềm vui) thực chất là cùng một khái niệm được diễn đạt theo những cách khác nhau.

Điều này gợi ý rằng bạn có thể bắt đầu với một danh sách các loại niềm vui, và phát minh ra các kiểu người chơi mới dựa trên một vài sự kết hợp của các loại niềm vui. Game đua xe kết hợp niềm vui Cảm giác và Thử thách; tôi có thể đề xuất một kiểu người chơi "Tay đua" (Racer) là kiểu người chơi thích những loại game này. Và sau đó tôi có thể đoán rằng các game khác, chẳng hạn như "Thể thao mạo hiểm" (Xtreme Sports), có thể sẽ thu hút cùng kiểu người chơi đó vì chúng có "dấu ấn niềm vui" tương tự.

Bạn cũng có thể đi theo chiều ngược lại. Nếu bạn xoay xở tách biệt được một kiểu người chơi mới (tức là một khuôn mẫu chơi xuất hiện ở một tỷ lệ đáng kể những người playtest của bạn), bằng cách nghiên cứu kiểu người chơi đó và những gì họ đang làm, bạn có thể khám phá ra những loại niềm vui mới.

**Cái nào có trước?* ***

Nếu chúng ta có thể đi qua đi lại giữa các kiểu người chơi và các loại niềm vui, chúng ta có thể tự hỏi liệu đây có phải là bài toán con gà và quả trứng kinh điển hay không. Bắt đầu từ người chơi hay bắt đầu từ niềm vui thì tốt hơn?

Hãy cân nhắc điều này: với tư cách là các nhà thiết kế game, chúng ta tạo ra luật chơi (cơ chế). Luật chơi tạo ra động lực (dynamics) của cuộc chơi khi được vận hành, và những điều đó gây ra thẩm mỹ của niềm vui ở người chơi. Những thứ mà chúng ta tạo ra chính là nguyên nhân gốc rễ của niềm vui. Do đó, chính *các loại niềm vui* mới là mối quan tâm lớn nhất đối với chúng ta.

Chúng ta không tạo ra người chơi. (Chà, những người làm cha mẹ trong số chúng ta có thể nói rằng họ có tạo ra, nhưng bạn hiểu ý tôi mà.) Với tư cách là các nhà thiết kế game, luật chơi của chúng ta không tạo ra người chơi mới hay kiểu người chơi mới. Vì vậy, bất kỳ danh sách các kiểu người chơi nào cũng chỉ hữu ích trong chừng mực nó có sự tương quan với các loại niềm vui.

Hãy để tôi đưa ra một ví dụ. Có một cuốn sách, *21st Century Game Design*, của Chris Bateman và Richard Boon, đề xuất các kiểu người chơi dựa trên các nhóm tính cách [Myers-Briggs](http://en.wikipedia.org/wiki/Myers-Briggs_Type_Indicator). Ý tưởng chính về việc nghiên cứu thị trường, thấu hiểu những người chơi mà bạn đang thiết kế cho họ, và thiết kế một game phù hợp với thị trường mục tiêu là một ý tưởng chắc chắn có tính ứng dụng trong thiết kế game. Nhưng cách triển khai lại gặp vấn đề. Các nhóm Myers-Briggs được ánh xạ sang các kiểu người chơi, để rồi đến lượt chúng lại tương ứng với các loại niềm vui khác nhau. Có tới *hai* cấp độ trừu tượng ở đây, đồng nghĩa với tỷ lệ sai số cao hơn bình thường. Xét cho cùng, con người không phải lúc nào cũng rơi gọn gàng và chính xác vào 16 nhóm tính cách.

Một ví dụ quen thuộc hơn là việc phân loại người chơi thành "casual" hoặc "hardcore". Giờ thì chúng ta đã thấy tại sao sự phân biệt này có thể hữu ích cho giới làm tiếp thị (marketing), nhưng lại không giúp ích nhiều cho các nhà thiết kế game. Những loại niềm vui nào tương ứng với những người chơi này? "Niềm vui casual" hay "niềm vui hardcore" là gì? Điều này không hề rõ ràng. Người ta bảo chúng ta rằng game thủ casual muốn những trải nghiệm ngắn, dễ làm quen, không quá thử thách. Tuy nhiên, một số game được gọi là "casual game" lại rất khó (*Diner Dash*), dài (*Puzzle Quest*), hoặc phức tạp (*Virtual Villagers*). Thay vì dành thời gian cố gắng định nghĩa một hình mẫu "game thủ casual" duy nhất, tôi cho rằng sẽ hiệu quả hơn nếu xác định các loại niềm vui giúp một game được gọi là "casual game" thành công, và rồi bắt đầu từ đó.

### Một lưu ý dành cho giáo viên

Cũng giống như lần trước, có một số điểm tương đồng trực tiếp với việc giảng dạy. Ở chỗ tôi nói "các kiểu người chơi" và "các loại niềm vui", một nhà giáo dục có thể đang nghĩ đến "các phong cách học tập". Những gì tôi gọi là niềm vui Cảm giác, Tự sự và Thể hiện bản thân, bạn có thể gọi là học qua Thính giác, Thị giác hoặc Vận động.

Hãy nghĩ cách áp dụng điều này vào lớp học của bạn:

- Bạn sử dụng bao nhiêu loại niềm vui trong lớp học của mình? Bạn có sử dụng đa dạng các loại niềm vui để mang lại cho tất cả học sinh cơ hội được cuốn hút và say mê ít nhất là trong *một khoảng* thời gian nào đó không?

- Niềm vui Cảm giác khá dễ làm. Hãy mang đến lớp những thứ thú vị để ngắm nhìn. Mang theo những đạo cụ có thể sờ nắm hoặc chuyền tay nhau. Tôi biết một giáo viên sẽ cho cả lớp đứng dậy vươn vai nếu cô ấy thấy học sinh bắt đầu gà gật.

- Tự sự là một yếu tố dễ áp dụng khác. Hầu hết các môn học đều có những câu chuyện ẩn chứa bên trong. Đối với hầu hết mọi người, việc nhớ một câu chuyện dễ hơn nhiều so với việc nhớ một mẩu thông tin rời rạc. Chúng ta vốn được lập trình sẵn để kể và lắng nghe những câu chuyện.

- Thử thách thường xuất hiện dưới dạng các trò chơi kiểu đố vui truyền hình trên lớp. Mặc dù *Jeopardy!* vẫn thú vị hơn một chút so với bài giảng đại học trung bình, hãy nhớ rằng học sinh không hề đưa ra bất kỳ quyết định thú vị nào. Bạn có thể làm tốt hơn thế. Các cuộc tranh biện và thảo luận chính thức hoặc không chính thức với việc học sinh chọn phe cũng có thể khai thác loại niềm vui này.

- Gắn kết cộng đồng có thể diễn ra trong lớp khi học sinh được chia nhóm, hoặc trong các buổi thảo luận cả lớp.

- Khám phá thì khó thực hiện trong hầu hết các lớp học, vì mọi người đều bị dính chặt vào chỗ ngồi và không thể thám hiểm khu vực xung quanh nhiều. Các chuyến đi thực tế là một cách hiển nhiên để giải quyết việc này. Nếu lớp học của bạn có kết nối internet, bạn có thể yêu cầu học sinh tìm kiếm trên Web, ít nhất là cho phép các em khám phá một không gian ảo nếu không thể khám phá không gian thực.

- Sưu tầm là một loại niềm vui thường thấy nhất ở các lớp tiểu học, qua việc tặng học sinh nhãn dán hoặc sao vàng. Việc này mạo hiểm hơn ở bậc giáo dục đại học (bạn đối mặt với rủi ro đối xử với sinh viên cao học của mình như thể họ đang học mẫu giáo), nhưng vẫn có thể làm được. Ví dụ, tôi biết một giáo sư Kinh tế học đã in một xấp tiền đô la có khuôn mặt của ông trên đó, và phát cho sinh viên trong các bài tập tại lớp, các bài kiểm tra nhanh, và những hoạt động tương tự. Sinh viên có thể đổi số tiền giả này lấy tiền mặt thật và giải thưởng vào cuối học kỳ.

- Thăng tiến là một loại niềm vui vốn có trong bất kỳ khoá học nào mà kiến thức phần sau được xây dựng dựa trên những gì đã học trước đó. Nếu bạn tạo ra một sơ đồ các kỹ năng được dạy trong lớp (với các mũi tên vẽ từ các kỹ năng tiên quyết đến các kỹ năng mới được xếp chồng lên trên), bạn có thể thấy nó trông rất giống một "cây công nghệ" (tech tree) hoặc "cây kỹ năng" (skill tree) trong một video game RTS hoặc MMO. Bằng cách phơi bày dạng sơ đồ kỹ năng này cho học sinh thấy (và sau đó chỉ cho các em thấy khi nào các em đạt được kỹ năng mới và "mở khoá" quyền tiếp cận các kỹ năng nâng cao hơn), bạn có thể tạo ra cảm giác đạt được thành tựu… và cũng giúp mối liên hệ giữa các chủ đề trở nên dễ thấy hơn. Nhân tiện, dành cho các trưởng khoa ngoài kia, bạn cũng có thể làm điều này cho toàn bộ chương trình đào tạo, thể hiện bằng sơ đồ các yêu cầu môn học và các môn tiên quyết.

### Bài học rút ra

Nhìn chung, những thứ chúng ta thấy vui đều liên quan đến các kỹ năng mà tổ tiên xa xưa của chúng ta cần để sinh tồn. Chúng ta có thể khai thác điều này trong các thiết kế game của mình để tạo ra những game vui hơn.

Một số người thấy những loại niềm vui nhất định thú vị và cuốn hút hơn những loại khác. Khẩu vị mỗi người mỗi khác. Hãy thử nhìn vào những game yêu thích của chính bạn (và cả những game nổi tiếng mà bạn *không* thích) xem liệu bạn có thể khám phá ra "dấu ấn niềm vui" của riêng cá nhân mình không.

Hãy nhớ rằng "niềm vui" chỉ là một trong nhiều phản ứng cảm xúc mà một game có thể khơi gợi ở người chơi. Mục tiêu của chúng ta với tư cách là những nhà thiết kế game là mang lại một trải nghiệm hấp dẫn, trải nghiệm đó có thể vui hoặc không vui. Hầu hết các game nghệ thuật (art games) ở Level 6 không hẳn là vui… nhưng chúng mang ý nghĩa sâu sắc. Niềm vui là một phần quan trọng trong công việc của chúng ta, nhưng đừng theo đuổi niềm vui mà gạt bỏ tất cả những thứ khác.

Khi tự mình nghiên cứu, chắc chắn bạn sẽ bắt gặp nhiều bài viết tự nhận là phân loại Niềm vui hoặc Người chơi thành các nhóm. Đừng coi bất kỳ bài viết nào như vậy là chân lý tuyệt đối. Thay vào đó, hãy phân tích nó để xem liệu nó có hợp lý hay không. Đối với các loại niềm vui, bạn có thấy được *tại sao* chúng ta (hoặc tổ tiên săn bắt - hái lượm của chúng ta) lại thấy từng loại đó vui không? Đối với các kiểu người chơi, bạn có thấy mối liên hệ giữa các kiểu người chơi và các loại niềm vui không, bởi vì việc một nhà thiết kế game tạo ra một hương vị niềm vui riêng biệt sẽ dễ dàng hơn là tạo ra một kiểu người chơi mới?

### Phản hồi

Nếu bạn có thời gian, trước khi bắt đầu Bài chơi về nhà bên dưới, vui lòng dành thời gian đưa ra **phản hồi mang tính xây dựng** cho ít nhất hai bài đăng khác cùng trình độ với bạn từ thử thách War ở Level 7 (được đăng trên [diễn đàn](http://gamedesignconcepts.aceboard.com/)), và cũng cho ít nhất ba bài đăng khác ở trình độ thấp hơn bạn (trừ khi bạn đăng bài ở nhóm Vòng tròn xanh lá).

Hãy cố gắng hoàn thành phản hồi của bạn vào hoặc trước thứ Hai, ngày 27 tháng 7, lúc 12 giờ trưa giờ GMT.

### Bài chơi về nhà

Hãy cùng thực hành khả năng tìm ra các cơ chế làm nảy sinh một loại niềm vui cụ thể. Loại niềm vui mà chúng ta sẽ xem xét ở đây là **phá hoại / chơi xấu (griefing)** (tức là tìm thấy sự thích thú từ hành động phá hỏng sự thích thú của người khác).

Hãy tạo ra một ý tưởng (concept) cho một game được xây dựng để thu hút riêng nhóm người thích phá hoại (*tức là *kiểu người chơi "Kẻ phá đám" của Bartle). Đăng nó lên diễn đàn. **Bạn không cần phải tạo ra luật chơi cho game.** Chỉ cần tạo ra một ý tưởng bao gồm đủ thông tin để truyền đạt được lối chơi sẽ trông như thế nào

Bài đăng của bạn nên bao gồm những nội dung sau:

- Phương tiện hoặc nền tảng mục tiêu. Đây là game PC? Console? Board game hay card game? Nhập vai trên bàn (Tabletop RPG)?

- Số lượng người chơi

- Một hoặc hai đoạn văn mô tả ý tưởng game

- Một đoạn văn khác giải thích tại sao ý tưởng này sẽ thu hút thị trường mục tiêu.

Hãy đăng bài vào diễn đàn gần nhất với trình độ kỹ năng và kinh nghiệm của bạn với tư cách là một nhà thiết kế:

Người mới bắt đầu (Beginner), có ít hoặc chưa có kinh nghiệm trước khi tham gia khoá học này.

![Vòng tròn xanh lá: mức dễ](img/greencircle.gif)

Trung cấp (Intermediate), đã qua một số môn học hoặc tiếp xúc với thiết kế game nhưng có ít hoặc chưa có kinh nghiệm chuyên môn.

![Ô vuông xanh dương: mức vừa](img/bluesquare.gif)

Nâng cao (Advanced), có ít nhất một vài kinh nghiệm chuyên môn với tư cách là nhà thiết kế game đã có sản phẩm phát hành.

![Kim cương đen: mức khó](img/blackdiamond.gif)

Hãy đăng bài của bạn vào hoặc trước thứ Hai, ngày 27 tháng 7, lúc 12 giờ trưa giờ GMT. Sau đó, hãy **đưa ra phản hồi mang tính xây dựng** cho ít nhất hai bài đăng khác trong cùng diễn đàn, *và* ít nhất ba bài đăng ở một diễn đàn "thấp hơn" của bạn nếu bạn đăng bài ở nhóm Ô vuông xanh dương hoặc Kim cương đen, trước thứ Năm, ngày 30 tháng 7.

### Thử thách nhỏ

Bạn có thể nghĩ ra một loại niềm vui mới không? Hãy mô tả nó và lý giải tại sao nó lại vui trong tối đa 135 ký tự. Đăng lên Twitter kèm thẻ #GDCU. Hãy đóng góp nhiều ý tưởng nhất có thể. Tweet trước thứ Hai, ngày 27 tháng 7, lúc 12 giờ trưa giờ GMT.



# Level 9: Câu chuyện và game

<p class="src">Nguyên tác: *Game Design Concepts*, Level 9: Stories and Games, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/27/level-9-stories-and-games/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Cho đến thời điểm này, chúng ta mới chỉ bàn về game dưới góc nhìn thuần tuý *trò chơi học* (*ludological*). Tức là chúng ta nhìn nhận game như một hệ thống luật chơi, với giả định ngầm rằng luật chơi *chính là* game, còn bất kỳ dạng cốt truyện nào cũng chỉ là lớp vỏ trang trí bên ngoài. (Mọi từ có gốc *lud-* hoặc *ludo-* đều dùng để chỉ game; gốc từ này trong tiếng Latin nghĩa là *chơi*. Chúng ta dùng những từ như *ludology*, *ludography* và *ludic* vì nói bằng tiếng Latin thì nghe cái gì cũng sang trọng hơn.)

Nhưng điều đó không hoàn toàn đúng. Như đã đề cập khi chúng ta nói về các loại quyết định, một số lựa chọn của người chơi có thể hoàn toàn vô nghĩa xét trong hệ thống game, nhưng vẫn mang lại ý nghĩa bởi chúng chứa đựng sức nặng cảm xúc.

Những ai trong số các bạn từng chơi Role-Playing Game trên bàn hẳn sẽ thấm thía điều này sâu sắc hơn cả. Hãy nhớ lại buổi chơi thú vị nhất mà bạn từng trải qua. Có lẽ bạn không nhớ đến một cú gieo xúc xắc, hay một quyết định chiến thuật sắc bén nào đó mà một người chơi đưa ra trong giao tranh. Thứ bạn nhớ là một khoảnh khắc kịch tính, giàu cảm xúc. Bạn nhớ câu chuyện, chứ không nhớ việc tung xúc xắc.

Điều gì tạo nên những câu chuyện hay? Các nhà thiết kế game thường tham chiếu đặc biệt đến ba tác phẩm chỉ ra cách xây dựng những câu chuyện hữu ích có thể áp dụng trực tiếp vào game. Nếu bạn tò mò, ba tác phẩm đó là:

- *Poetics*, của Aristotle

- *The Hero with a Thousand Faces*, của Joseph Campbell

- *Story: Substance, Structure, Style and the Principles of Screenwriting*, của Robert McKee

Hôm nay chúng ta sẽ xem xét các tác phẩm này cùng tầm ảnh hưởng của chúng đối với thiết kế game. Chúng ta sẽ xây dựng một bộ nguyên tắc về cách kể một câu chuyện hay bên trong một game. Và rồi, ở phần cuối, chúng ta sẽ đập bỏ toàn bộ những nguyên tắc đó.

### Thông báo khoá học

Vì tôi đi vắng và ngoại tuyến từ sáng sớm thứ Sáu, tôi chưa có thời gian xác thực tài khoản người dùng mới trên diễn đàn, đọc email, kiểm duyệt bình luận trên blog này, v.v.

Tôi sẽ giải quyết nốt những việc này vào cuối ngày hôm nay, hoặc muộn nhất là sáng mai, sau khi tôi hồi phục hoàn toàn sau một cuối tuần gần như không ngủ (theo chiều hướng tích cực). Tôi phải nói thế này: playtest game của bạn với những nhà thiết kế game lão luyện mang lại trải nghiệm rất khác so với playtest với người chơi thông thường.

### Kết quả thử thách nhỏ

Dưới đây là một số kiểu niềm vui mới được đề xuất từ lần trước:

- “Người phục vụ” (“Servant”): trái ngược với kẻ phá đám (griefer), đây là kiểu người tìm thấy niềm vui khi đảm bảo những người khác có được khoảng thời gian *vui vẻ*. (Thực ra tôi muốn gọi kiểu người này bằng một cái tên khác, chẳng hạn như “Chủ tiệc”… và đúng vậy, kiểu người này rất có giá trị trong xã hội săn bắt – hái lượm. Bạn đang chứng tỏ giá trị của mình với bộ lạc. Theo tôi được biết, Disney đã xác định đây là một hình mẫu khách hàng điển hình, thường gắn với vai trò người mẹ trong gia đình.)

- “Người kiến tạo” (“Maker”): người tìm thấy niềm vui từ việc xây dựng và chế tạo mọi thứ. (Ví dụ được đưa ra là nội dung do người dùng tạo trong video game, nhưng đôi khi bạn cũng bắt gặp điều này ở các board game độc lập, chẳng hạn như *Settlers of Catan*. Chắc chắn rồi, việc xây dựng và chế tạo rất hữu ích cho sự sinh tồn, ngay cả khi thứ bạn làm ra chỉ là một công cụ hay một túp lều thô sơ.)

### Bài đọc

Hãy đọc các tài liệu sau:

- *[Vào rừng: Hướng dẫn thực hành về Hành trình của Người anh hùng](http://www.gamasutra.com/features/20050617/bates_01.shtml)* của Bob Bates. Bài viết này tóm tắt tác phẩm của Joseph Campbell dưới góc độ liên quan đến thiết kế game.

- *[Những điều mọi nhà phát triển game cần biết về Câu chuyện](http://www.gamasutra.com/features/20050727/sutherland_01.shtml)*, của John Sutherland. Bài viết này tóm tắt cuốn sách *Story* của Robert McKee (bản thân cuốn sách này về cơ bản là cẩm nang thực hành cho cuốn *Poetics* của Aristotle), hoàn thiện “Bộ ba tối thượng” về nghệ thuật kể chuyện dành cho các nhà thiết kế game.

- *Understanding Comics*, Chương 2 và Chương 3, nếu bạn có sẵn cuốn sách đó. Khi đọc, hãy đặc biệt chú ý xem những nội dung này có thể áp dụng vào game như thế nào. Scott McCloud sẽ không nói toạc ra đâu, nên bạn sẽ phải tự mình xâu chuỗi các ý lại với nhau.

### Aristotle

Rất nhiều từ ngữ ở thời của Aristotle mang nghĩa khác với cách chúng ta dùng ngày nay. *Poetics* không bàn về thơ ca, mà bàn về cách viết bi kịch. *Bi kịch* (*Tragedy*), theo cách dùng từ của Aristotle, không có nghĩa là “một câu chuyện có kết cục buồn” mà là một câu chuyện nghiêm túc và chân thực như đời sống – một câu chuyện không có yếu tố siêu nhiên hay kỳ ảo (những thứ mà ông gọi là *hài kịch* – *comedy*).

Tuy nhiên, có một điều vẫn không hề thay đổi suốt ngần ấy thời gian: vẫn còn rất nhiều tác phẩm viết cực kỳ dở.

Aristotle có lẽ không phải người đầu tiên nhận ra điều này, nhưng chắc chắn ông là một trong những người đầu tiên thực sự bắt tay vào giải quyết nó. Ông đã viết về cách tạo nên một câu chuyện ra hồn. Nếu nhiều lời khuyên của ông nghe rất quen tai, đó là vì chúng thường xuyên được nhắc đi nhắc lại trong các lớp tập làm văn, thậm chí ngay từ bậc tiểu học – dù giáo viên ở lớp đó có nhắc đến tên Aristotle hay không.

Ví dụ, bạn đã bao giờ nghe nói rằng một câu chuyện cần phải có mở đầu, thân bài và kết thúc chưa? Điều đó xuất phát từ cuốn *Poetics* đấy. Đó là lời nhắc nhở rằng câu chuyện gồm nhiều phần khác nhau, và người viết cần ý thức được các phần ấy khớp nối với nhau ra sao.

*Poetics* cũng định nghĩa thứ được gọi là *cấu trúc ba hồi* (*three-Act structure*) cho câu chuyện, về cơ bản là chia một câu chuyện thành ba phần. Ở phần đầu tiên, một sự việc xảy ra để khởi động chuỗi biến cố của câu chuyện. Ở phần thứ hai (thường là phần dài nhất), nhân vật chính nỗ lực xoay xở với các biến cố khi chúng ập đến. Ở phần cuối cùng, câu chuyện đi đến hồi kết giải quyết vấn đề. (Tôi từng nghe người ta mô tả cấu trúc này thế này: ở hồi một, đẩy người hùng trèo lên cây; ở hồi hai, ném đá vào anh ta; ở hồi ba, đưa anh ta xuống đất.)

Một điều quan trọng mà Aristotle thực sự nhấn mạnh là mỗi cảnh phải nối tiếp các cảnh trước đó theo một mối quan hệ nhân – quả hợp lý. Lối viết yếu kém sẽ diễn ra thế này: “X xảy ra, rồi Y xảy ra, rồi Z xảy ra.” Lối viết chặt chẽ hơn sẽ giống thế này: “X xảy ra, và chính vì điều đó nên Y xảy ra, và chính vì điều đó nên Z xảy ra.”

Quy tắc nhân – quả này thậm chí còn khắt khe hơn khi áp dụng cho nhân vật chính. Khi những điều tồi tệ ập xuống đầu nhân vật chính, chúng không nên mang tính ngẫu nhiên; chúng phải bắt nguồn từ một hành động mang tính con người dễ hiểu của chính nhân vật đó, và phải diễn ra như một hệ quả hợp lý, tất yếu từ hành động ấy. Điều này khiến khán giả thương cảm và đồng cảm với người hùng, bởi chúng ta nhìn thấy sự yếu đuối rất con người, chúng ta hiểu *tại sao* nhân vật lại làm như vậy, nhưng đồng thời cũng thấy chính hành động đó dẫn đến sự sụp đổ của anh ta. Điều này lý giải vì sao Aristotle cực kỳ ghét thứ gọi là *deus ex machina* (tức là kiểu kết thúc mà mọi thứ bỗng nhiên tốt đẹp trở lại không hề do nỗ lực hay tác động nào của nhân vật chính – ví dụ: “…và ngay khi nhân vật chính sắp chết, anh ta tỉnh dậy và nhận ra tất cả chỉ là một cơn ác mộng, Hết”). Trong một tình huống *deus ex machina*, người hùng không phải là nguyên nhân tạo ra kết cục. Nhân vật chính không nắm quyền kiểm soát câu chuyện.

Áp dụng điều này vào game, ta sẽ thấy rõ tại sao đôi lúc người chơi lại ức chế đến thế khi, chẳng hạn, một nhân vật trong video game chết giữa một đoạn phim cắt cảnh (cut scene). Khoảnh khắc duy nhất người chơi không có bất kỳ lựa chọn nào – khoảnh khắc duy nhất nhân vật chính *không* nắm quyền kiểm soát – lại chính là lúc cốt truyện được đẩy đi tiếp.

Cuối cùng, cũng cần nhắc đến việc Aristotle định nghĩa một vở kịch sân khấu bao gồm sáu yếu tố. Chúng ta cũng có những yếu tố tương tự trong các game mang đậm yếu tố cốt truyện:

- **Cốt truyện (Plot).** Phần tự sự mô tả những gì thực sự diễn ra.

- **Chủ đề (Theme).** Tất cả những điều này mang ý nghĩa gì? *Tại sao* nó lại xảy ra?

- **Nhân vật (Character).** Hiểu theo nghĩa một vai diễn cụ thể trong câu chuyện.

- **Lời thoại (Diction).** Phần đối thoại, đồng thời bao gồm cả cách diễn viên thể hiện lời thoại đó.

- **Nhịp điệu (Rhythm).** Yếu tố này bao gồm “nhịp điệu” theo nghĩa âm nhạc, nhưng cũng bao gồm cả nhịp điệu tự nhiên trong lời ăn tiếng nói của con người.

- **Cảnh tượng (Spectacle).** Đây là thứ mà Aristotle gọi là phần “đã mắt” hay kỹ xảo đặc biệt ở thời của ông. Ông thường xuyên phàn nàn rằng có quá nhiều vở kịch chỉ toàn cảnh tượng hào nhoáng mà chẳng có nội dung gì khác – nghe quen chứ?

### McKee

Tôi không chắc Robert McKee đã từng thực sự viết kịch bản nào được dựng thành phim chưa. Chủ yếu ông đi dạy viết kịch bản. Nếu bạn từng bước ra khỏi rạp chiếu phim và thốt lên “chà, đó thực sự là một *câu chuyện* tuyệt vời,” thì kịch bản phim đó rất có thể được chấp bút bởi một học trò của McKee. (Tôi rất mong một ngày nào đó được coi là “McKee của ngành game”. Nhắn nhủ tới các học trò cũ của tôi: hãy ra ngoài kia và làm rạng danh thầy nhé!)

*Story* về cơ bản là một bản diễn giải lại cuốn *Poetics*, nhưng được cụ thể hoá cho việc viết kịch bản phim điện ảnh. Tôi cũng thấy cuốn *Story* dễ đọc hơn nhiều; sách được viết theo giọng văn trò chuyện gần gũi (chưa kể là viết bằng tiếng Anh đương đại chứ không phải tiếng Hy Lạp cổ đại). Xin tóm lược lại một vài trong số rất nhiều bài học từ cuốn sách của McKee:

Câu chuyện không nằm ở công thức, mà nằm ở hình thức (forms). Bạn không tạo ra một câu chuyện bằng cách làm theo một khuôn mẫu có sẵn. Tuy nhiên, bằng cách thấu hiểu những sợi dây liên kết chung giữa các câu chuyện khác nhau, bạn có thể tạo ra một câu chuyện độc đáo của riêng mình. (Tôi xin nói thêm rằng điều này cũng đúng với mọi thứ trong khoá học này.)

Mọi câu chuyện đều mang hình thức sau:

- Nhân vật chính có một mục tiêu, được khơi nguồn bởi một *biến cố khơi mào* (*inciting incident*).

- Nhân vật chính cố gắng đạt được mục tiêu, nhưng một *khoảng trống* (*gap* – tức một dạng trở ngại nào đó, không nhất thiết là khoảng trống theo nghĩa đen) xuất hiện và ngăn cản việc hoàn thành mục tiêu ngay lập tức.

- Nhân vật chính nỗ lực vượt qua khoảng trống đó. Hoặc là khoảng trống nới rộng ra và họ không thể vượt qua, hoặc họ *vượt qua được* khoảng trống nhưng một khoảng trống mới lại xuất hiện.

- Vòng lặp vượt qua khoảng trống này cứ tiếp diễn cho đến khi nhân vật chính cuối cùng cũng hoàn thành được mục tiêu, hoặc bị ngăn cản hoàn thành mục tiêu một cách không thể đảo ngược.

- Trong một cấu trúc ba hồi điển hình, có hai *bước ngoặt đảo chiều* (*reversals* – tức các khoảng trống mới) xảy ra giữa các hồi.

Về bản chất, câu chuyện là nói về sự thay đổi. Mỗi cảnh đều phải làm thay đổi một điều gì đó, hoặc có điều gì đó bất ngờ xảy ra. Nếu một cảnh kết thúc mà các nhân vật vẫn ở nguyên trạng thái như lúc bắt đầu, đó là dấu hiệu cho thấy bạn nên cắt bỏ cảnh đó đi. Hãy thử nghĩ thế này – nếu bạn chuyển thể cuộc đời mình thành một bộ phim dài hai tiếng, liệu bạn có lãng phí thời lượng màn ảnh vào những công việc sinh hoạt thường nhật lặp đi lặp lại không? Hay bạn sẽ chỉ chiếu những khoảnh khắc có biến chuyển lớn trong đời, và để khán giả tự ngầm hiểu rằng mọi thứ vẫn diễn ra bình thường ở quãng giữa?

Hãy để ý xem điều này ăn khớp với game tuyệt vời đến mức nào. Game xoay quanh việc ra quyết định, từ đó tạo ra sự thay đổi đối với trạng thái game. Game dựa trên việc có một kết cục bất định, và chỉ đến giây phút cuối cùng thì mục tiêu mới đạt được hoặc mất đi một cách không thể đảo ngược. Do đó, không có gì ngạc nhiên khi một số game sở hữu những câu chuyện tự nảy sinh cực kỳ mạnh mẽ từ chính trải nghiệm chơi cụ thể.

Một điểm thú vị khác mà McKee đề cập là sự khác biệt giữa thứ ông gọi là *bản chất nhân vật* (*character*) và *đặc điểm nhân vật* (*characterization*). Những thứ chúng ta thường nghĩ tới khi định nghĩa một “nhân vật” chỉ là dữ liệu bề nổi: món ăn yêu thích, nhóm máu, màu tóc, v.v. McKee gọi những thứ này là *đặc điểm nhân vật*. Còn *bản chất nhân vật* mới là thứ định hình nên con người đó – dùng theo nghĩa của câu “hoạt động này giúp rèn giũa bản lĩnh con người” hay “cô ấy có phẩm chất đạo đức vững vàng”. McKee nói rằng *bản chất nhân vật* chỉ có thể được bộc lộ bằng cách đặt con người vào thế đối đầu, nghịch cảnh. Ví dụ, ta có thể nói ai đó là người “vị tha”… nhưng cho đến khi họ ở trong một toà nhà đang cháy và buộc phải lựa chọn giữa việc cố cứu một người hoàn toàn xa lạ hay tự cứu lấy mình, thì mọi lời nói trước đó đều chỉ là sáo rỗng.

Hệ quả của bản chất nhân vật và đặc điểm nhân vật trong game là gì? Thứ nhất, các câu chuyện tuyến tính có cơ hội tốt nhất để thể hiện bản chất nhân vật thông qua các đoạn phim cắt cảnh, chứ không phải qua lối chơi (gameplay). Việc để người chơi đưa ra các lựa chọn đạo đức thay cho nhân vật chính là điều rất khó, bởi các lựa chọn đó thường không đi kèm hệ quả thực sự. Vì đây là cuộc chơi (“chỉ là một game thôi mà”, nằm trong “vòng tròn ma thuật”), người chơi được an toàn, và do đó chẳng có gì ở thế giới thực của họ bị đem ra đánh cược cả. Vì vậy, người chơi không đưa ra những lựa chọn phản ánh bản chất thực sự của chính họ, bởi bản chất của họ không hề bị thử thách bởi nghịch cảnh khắc nghiệt. Đỡ đạn cho một người bạn ngoài đời thực hoàn toàn không giống với việc bấm chọn trong menu xem có nên kiếm Điểm Phe Sáng (Light Side Points) hay không. Chắc chắn không phải là bất khả thi khi lồng ghép các tình huống tiến thoái lưỡng nan về đạo đức vào game, nhưng việc khiến người chơi cảm nhận được sức nặng cảm xúc từ những lựa chọn đó khó hơn nhiều, bởi người ra quyết định ở đây là người chơi chứ không phải nhân vật chính. Do đó, việc khắc hoạ *bản chất nhân vật* mạnh mẽ sẽ dễ dàng hơn nhiều khi người chơi không nắm quyền kiểm soát câu chuyện.

Nhưng dĩ nhiên, điều đó cũng làm giảm tính tương tác và khiến nó bớt giống một game đi. Và đây chính là một trong những lý do khiến việc kể chuyện trong game trở nên khó khăn.

### Joseph Campbell

Joseph Campbell đã dành rất nhiều thời gian nghiên cứu thần thoại, truyền thuyết và các câu chuyện về người anh hùng, đồng thời tìm ra điểm tương đồng cũng như khác biệt giữa chúng. Ông nhận thấy hầu hết các thần thoại đều tuân theo một cấu trúc chung, thứ mà ông gọi là *Đơn thoại* (*Monomyth*) hay *Hành trình của Người anh hùng* (*Hero’s Journey*). Đây là một dạng câu chuyện đặc thù và do đó cụ thể hơn so với mô tả cấu trúc truyện của McKee. Vì nhiều game đặt người chơi vào vai một người anh hùng, việc nắm rõ cấu trúc này rõ ràng rất hữu ích.

Hành trình của Người anh hùng diễn ra đại khái như sau:

- Người anh hùng khởi đầu là một người bình thường trong một thế giới bình thường, và thế giới “bình thường” này được thiết lập rõ ràng.

- Người anh hùng nhận được tiếng gọi phiêu lưu.

- Người anh hùng có thể quyết định nghe theo tiếng gọi, hoặc phớt lờ nó. Trong trường hợp thứ hai, những biến cố mới sau đó sẽ buộc người anh hùng vẫn phải dấn thân theo tiếng gọi.

- Người anh hùng bắt đầu cuộc hành trình và chạm trán rào cản đầu tiên. Thường sẽ có một kẻ gác đền phải vượt qua để có thể đi tiếp.

- Người anh hùng sau đó bước qua rào cản để tiến vào một thế giới mới, tăm tối hơn. Họ dấn bước trên con đường đầy rẫy thử thách, thử thách sau lại khó khăn hơn thử thách trước. Suốt chặng đường đó, người anh hùng trưởng thành – không chỉ theo nghĩa “điểm kinh nghiệm” và “lên cấp”, mà theo nghĩa “trưởng thành về nhân cách”. Người anh hùng trở thành một con người tốt đẹp hơn. Họ trở thành, chà, một *người anh hùng* thực thụ.

- Cuối cùng, người anh hùng đối mặt với thế lực tà ác tối thượng và đủ sức đánh bại nó.

- Người anh hùng giành lấy phần thưởng.

- Người anh hùng bắt đầu hành trình trở về thế giới của mình. Trên đường về, họ chạm trán rào cản cuối cùng.

- Cuối cùng, người anh hùng trở về thế giới bình thường của họ. Thế giới ấy có thể vẫn y nguyên như cũ, nhưng bản thân người anh hùng đã thay đổi.

Có lẽ bạn nhận ra cấu trúc này trong rất nhiều câu chuyện anh hùng, và cuốn sách của Campbell đi sâu giải thích *tại sao* từng sự kiện này lại diễn ra, nó biểu trưng cho điều gì, và nó nói lên điều gì về hệ giá trị của chúng ta với tư cách một xã hội. Nói ngắn gọn, các câu chuyện anh hùng phản ánh những gì một nền văn hoá cụ thể coi là chuẩn mực đạo đức và giá trị lý tưởng, và nhân vật anh hùng chính là hiện thân minh chứng cho những điều đó.

Giờ thì hẳn bạn sẽ nảy ra ý định dùng cấu trúc này như một công thức. Lấy ra một danh sách các hình mẫu nhân vật kèm ô đánh dấu bên cạnh từng mục, và *úm ba la*, bạn đã có ngay một cốt truyện phù hợp! Tiếc thay, mọi chuyện không đơn giản như vậy. Như McKee đã nói, câu chuyện (bao gồm cả truyện anh hùng) không phải là chuyện công thức, mà là chuyện hình thức. Mục đích ở đây không phải là tuân theo Đơn thoại một cách mù quáng.

Vậy thì thứ này có ích gì nếu ta không thể dùng nó để đẻ ra một câu chuyện? Tôi nghĩ điều quan trọng nhất cần rút ra ở đây là nắm được các hình thức kể chuyện phổ biến *là gì*, để bạn có thể đi theo từng bước *hoặc không* sao cho phù hợp với câu chuyện của riêng mình. Nhưng điều cốt yếu là bạn phải làm điều đó *một cách có chủ đích* chứ không chỉ “vì Campbell bảo thế”. Lưu ý rằng không phải game nào cũng đi theo cấu trúc này – đặc biệt là những game mà bạn vào vai một phản anh hùng (anti-hero).

Bob Bates bình luận về cấu trúc này trong bài viết của ông như sau:

- Khi viết, hãy bắt đầu bằng một tiền đề cốt lõi (core premise) hoặc tầm nhìn chủ đạo trước tiên. Chọn một người hùng và một kẻ phản diện thể hiện được tiền đề đó của bạn.

- Khắc hoạ thế giới bình thường của người hùng, sau đó phá vỡ thế giới ấy thông qua một biến cố khơi mào. Đây thường là những gì diễn ra ở phần mở đầu của một game.

- Bước vào “khu rừng” – tức là chính bản thân game.

- “Chạm trán thế lực tà ác” về cơ bản chính là mô tả một trận đấu trùm (boss fight) – điều này lý giải tại sao chúng ta thấy nhiều trận đấu trùm trong game đến vậy!

- “Giành lấy phần thưởng” có thể được hiểu là việc người hùng hiện thực hoá Tiền đề của câu chuyện. Nó không nhất thiết phải là việc tìm thấy một “phần thưởng” theo nghĩa đen như một túi vàng, một nàng công chúa hay một cổ vật ma thuật.

- Trong suốt quá trình chơi game, nhân vật anh hùng cần phải trưởng thành. Một lần nữa, các nhà thiết kế như chúng ta rất dễ rơi vào cái bẫy *chỉ* cho nhân vật chính “trưởng thành” về mặt chỉ số sức mạnh (và thật tiện lợi là bản thân *người chơi* cũng đang lên tay về kỹ năng chơi game khi họ chơi). Tuy vậy, câu chuyện thường sẽ hay hơn nhiều nếu *bản chất* của người hùng cũng trưởng thành theo diễn biến truyện. Họ không nhất thiết phải khởi đầu như một vị thần. Sẽ thú vị hơn nhiều nếu họ khởi đầu là một người nông dân và *trở thành* một vị thần. Hãy nhớ rằng, chính *người hùng* mới là người phải trưởng thành, chứ không chỉ mỗi *người chơi*.

### Scott McCloud

*Understanding Comics* không nói nhiều về cách kể chuyện trong Chương 2 và Chương 3, nhưng cuốn sách lại đưa ra một số lời khuyên cực kỳ hữu ích về việc tạo dựng nhân vật ấn tượng và những khoảnh khắc kịch tính.

Ở trang 44–45, McCloud lưu ý rằng phong cách mỹ thuật có thể trải dài từ dạng biểu tượng tối giản (iconic – như một khuôn mặt cười) cho đến tả thực như ảnh chụp (photo-realistic), với rất nhiều nấc thang trung gian ở giữa. Ông chỉ ra rằng một hình ảnh càng mang tính biểu tượng tối giản, chúng ta càng dễ phóng chiếu bản thân mình vào đó; ngược lại, hình ảnh càng chi tiết và tả thực, chúng ta càng nhìn nhận nó như một thực thể *khác biệt* với bản thân mình. (Liên hệ lại với Koster, ta có thể nói điều này xảy ra vì bộ não của chúng ta là những cỗ máy nhận diện khuôn mẫu tuyệt vời, và chúng ta sẽ tự điền vào chỗ trống bằng những gì mình đã biết từ kho tàng khuôn mẫu khổng lồ mà ta đã tích luỹ được.)

Hệ quả của điều này trong game là gì?

- Hãy xét các nhân vật chính trong nhiều video game – Master Chief, Samus Aran, Gordon Freeman, Chell. Bạn thường chẳng mấy khi nhìn thấy diện mạo nhân vật của mình, cũng chẳng mấy khi nghe thấy họ nói năng gì nhiều. Đây không phải sự ngẫu nhiên. Điều này được làm một cách có chủ đích để cho phép người chơi phóng chiếu cá tính của chính họ lên nhân vật. Nhân vật trở thành một phần mở rộng của chính bạn với tư cách người chơi, và bạn cảm thấy sự gắn kết cảm xúc với nhân vật chính bởi vì họ *không* được khắc hoạ quá rạch ròi.

- Mặt khác, bạn cũng có thể xây dựng một nhân vật mạnh mẽ được khắc hoạ *cực kỳ* rõ nét – chẳng hạn như Duke Nukem hay Lara Croft. Trong trường hợp này, chúng ta ngay lập tức nhận ra nhân vật chính *không phải* là mình. Để bù đắp lại, họ buộc phải bộc lộ một cá tính mạnh mẽ.

- Do đó, nhìn chung tôi cho rằng bạn có thể đi theo một trong hai hướng đối với nhân vật chính. Hoặc là làm cho nhân vật mang tính biểu tượng tối giản và đừng định hình cá tính của họ (để người chơi tự tạo ra cá tính cho riêng mình), hoặc là làm cho nhân vật thật tả thực và định hình họ như một cá tính cực kỳ mạnh mẽ. Bất kỳ sự kết hợp nào khác đều khiến người chơi khó gắn kết cảm xúc với hình đại diện (avatar) của mình hơn.

- Ngoài ra, hãy cân nhắc đến kẻ thù và phe đối lập trong game. Vì hình ảnh tả thực mang lại cảm giác xa lạ, tách biệt, nên những kẻ thù được vẽ chi tiết cao độ sẽ trông rất dị biệt, trong khi những kẻ thù mang nét hoạt hoạ hoặc biểu tượng tối giản lại tạo cảm giác gần gũi hơn. Quái vật trong video game *DOOM* được vẽ theo phong cách tả thực, khiến chúng trông dị hợm hơn và do đó nguy hiểm hơn. Ngược lại, quái vật trong *Pokemon* lại được hoạt hoạ hoá, khiến chúng trông thân thiện hơn, rất phù hợp với một game mà bạn có thể thu phục kẻ thù và biến chúng thành đồng minh. Trong board game, chúng ta có thể kỳ vọng rằng những game dùng quân cờ mang tính biểu tượng tối giản (như các quân tốt trơn màu) đại diện cho người chơi sẽ biến quân cờ thành phần mở rộng của người chơi (tạo cảm giác thân thuộc), và đồng thời quân cờ của người chơi khác cũng mang lại cảm giác gần gũi – từ đó thúc đẩy sự gắn kết cộng đồng. Ngược lại, những game dùng quân cờ chi tiết cao độ (mô hình thu nhỏ tả thực, hoặc tranh vẽ chi tiết hay ảnh chụp nhân vật của người chơi kèm mô tả tiểu sử sâu sắc) sẽ tạo ra cảm giác tách biệt giữa người chơi và nhân vật, đồng thời khiến người chơi coi nhau như đối thủ đối đầu.

- Điều này cũng có ứng dụng khi xử lý bối cảnh môi trường. Nếu môi trường (dù là một màn chơi 3D trên máy tính hay một bàn cờ vật lý 2D) mang tính tả thực như ảnh chụp, nó sẽ nhắc nhở người chơi rằng đây là một thế giới *khác biệt*. Điều này phù hợp hơn với những game muốn khiến người chơi cảm thấy như đang lạc vào một vùng đất kỳ lạ hoặc gây bất an. Ví dụ, các game kinh dị và giật gân sẽ phát huy rất tốt nếu sử dụng môi trường tả thực cao độ.

Một luận điểm nữa mà McCloud đưa ra (ở trang 38) là con người sinh ra để sử dụng công cụ, và chúng ta coi công cụ như phần mở rộng của chính cơ thể mình. Ý niệm về bản ngã của chúng ta không chỉ gói gọn trong cơ thể vật lý, mà mở rộng ra mọi thứ nằm dưới sự điều khiển trực tiếp của ta. Như ông chỉ ra, khi gặp tai nạn giao thông, bạn thường có xu hướng nói “này, họ đâm vào tôi” hơn là nói “xe của họ đâm vào xe của tôi.” Nó mang tính cá nhân hoá trực tiếp.

Điều này liên quan gì đến game?

- Đối với video game, tay cầm chơi game (hoặc chuột/bàn phím) trở thành phần mở rộng của cơ thể con người. Người chơi coi tay cầm như một bộ phận của chính mình. Điều này lý giải tại sao hệ thống điều khiển mượt mà và giao diện người dùng tốt lại quan trọng đến vậy đối với video game – nếu bạn gặp khó khăn trong việc xoay xở với tay cầm, cảm giác ức chế cũng y hệt như khi bạn cố cầm một vật gì đó bằng tay nhưng đôi tay lại không chịu nghe lời.

- Đối với cả video game lẫn tabletop game, hình đại diện (tức là vật thể đại diện cho người chơi bên trong game) cũng đóng vai trò như một phần mở rộng của người chơi. Giống như trong vụ va chạm xe cộ, nếu đối thủ đi trúng ô quân cờ của bạn và đá nó về vạch xuất phát, bạn rất dễ buột miệng nói “này, họ vừa đá tôi lùi về vạch xuất phát.” Với tư cách nhà thiết kế, hãy luôn ý thức về sự gắn bó cảm xúc của người chơi đối với hình đại diện của họ trong game.

Điều cuối cùng tôi muốn lưu ý với các bạn là khái niệm “máu trong rãnh truyện” (“blood in the gutter” – trang 66–69) của McCloud. Trong sách có hai khung tranh: một khung vẽ kẻ sát nhân đang vung rìu chém nạn nhân, và khung tiếp theo chỉ vẽ một tiếng hét. Gã nạn nhân chết vào lúc nào? Ở khoảng trống giữa hai khung tranh… và chính *bạn*, người đọc, bằng trí tưởng tượng của mình, đã ra tay giết anh ta. Thực chất chẳng có cảnh chém giết nào được vẽ ra cả.

Điều này mang lại hàm ý cho mọi loại hình truyền thông kể chuyện khác. Alfred Hitchcock là bậc thầy của nghệ thuật *không* cho khán giả thấy bất cứ thứ gì. Lấy ví dụ trong cảnh tắm vòi sen kinh điển của phim *Psycho*, thực chất bạn chẳng bao giờ nhìn thấy cảnh đâm chém nào cả. Có một cú máy quay cảnh một gã đang vung dao đâm xuống (nhưng không thấy nạn nhân đâu), đặt cạnh một cú máy khác quay cảnh người phụ nữ la hét (nhưng không thấy cảnh cô ấy bị đâm), cứ thế cắt qua cắt lại, và cuối cùng là cú máy quay dòng máu giả chảy xuống lỗ thoát nước (mà không thấy cả hung thủ lẫn nạn nhân).

Chúng ta áp dụng điều này vào việc kể chuyện trong game như thế nào?

- Một số người viết truyện có khao khát mãnh liệt là phải trình bày đến từng chi tiết kỹ thuật nhỏ nhặt nhất về cách mọi thứ vận hành cũng như từng mẩu chuyện hậu trường (backstory) của thế giới giả tưởng mà họ tạo ra. Nhưng điều này không cần thiết. Người chơi sẽ tự mình điền vào những khoảng trống đó. Thực ra bạn chẳng cần phải kể cho họ mọi thứ đâu.

- Trên thực tế, việc không kể ra thường lại hiệu quả hơn! Trí tưởng tượng của người chơi sống động hơn vô hạn lần so với phần đồ hoạ trong game của bạn.

- Hãy coi người chơi là một người tham gia chủ động vào câu chuyện của bạn. Dù sao thì họ cũng sẽ suy nghĩ về nó; hãy viết một câu chuyện biết tưởng thưởng cho việc họ vận dụng trí tưởng tượng của mình.

- Điều này cũng mang lại lợi thế về mặt kinh tế. Chúng ta thường đổ rất nhiều tiền vào đồ hoạ chi tiết và những đoạn phim cắt cảnh dài lê thê, nhưng nếu biết tiết kiệm và phô bày ít đi, hiệu quả tổng thể thực ra lại có thể mạnh mẽ hơn nếu chúng ta làm khéo.

- Nói cách khác… ít hơn đôi khi lại là nhiều hơn (less can be more). Tìm ra điểm cân bằng giữa “đủ thông tin để hiểu chuyện gì đang diễn ra” và “không quá nhiều thông tin đến mức chẳng còn gì cho trí tưởng tượng” là một trong những nhiệm vụ hóc búa nhất của người viết truyện, và là một lý do nữa khiến việc kể chuyện trong game trở nên khó khăn.

- Hãy nghĩ về một vài ví dụ về những câu chuyện bạn từng bắt gặp (trong game hoặc ở nơi khác) mà ở đó có quá ít thông tin, hoặc quá nhiều thông tin, khiến câu chuyện bị hỏng. Hãy nghĩ về những ví dụ khác mà bạn không được kể cho mọi thứ, nhưng điều đó lại ổn thoả, và khán giả vẫn có được một trải nghiệm thú vị.

### Ernest Adams

Nhà thiết kế game Ernest Adams đã có một bài diễn thuyết đầy cảm hứng tại GDC 2006 mang tên “Một tầm nhìn mới cho các câu chuyện tương tác” (“A New Vision for Interactive Stories”). Đầu tiên, ông tóm tắt ngắn gọn phần lớn những gì tôi vừa viết ở trên, sau đó ông bắt đầu chất vấn toàn bộ những giả định nền tảng của chúng ta, rồi cố gắng đẩy vấn đề tiến thêm một bước xa hơn. Dưới đây là ghi chép và bình luận cá nhân của tôi từ buổi diễn thuyết đó.

- Cuốn *Poetics* của Aristotle rất tuyệt vời, nhưng đừng bao giờ quên rằng nó được viết cho kịch sân khấu chứ không phải cho game. Câu chuyện có thể có mở đầu, thân bài và kết thúc… nhưng trong game, chúng thường có thể có *nhiều* mở đầu, nhiều thân bài và nhiều kết thúc. Cấu trúc ba hồi vận hành rất tốt cho một vở kịch (hoặc bộ phim) dài hai đến ba tiếng, nhưng chưa chắc đã phù hợp với một board game kéo dài 30 phút, một chiến dịch RPG kéo dài cả tháng trời, hay một game console dài 100 tiếng.

- *Hành trình của Người anh hùng* của Campbell chỉ giới hạn ở những câu chuyện về người anh hùng. Vậy nếu câu chuyện của bạn không kể về một người anh hùng thì sao? Ngoài ra, như chính Campbell thừa nhận, Đơn thoại không phải là một khuôn mẫu rập khuôn, nên ta không thể dùng nó như một công cụ lắp ráp để xây dựng câu chuyện của mình.

- Cuốn *Story* của McKee tập trung vào kịch bản điện ảnh, nên nó có thể áp dụng được hoặc không áp dụng được cho mọi game. Game là một loại hình truyền thông khác với phim ảnh. Dù có một số điểm tương đồng, điều quan trọng là phải nhận thức được sự khác biệt, vì vậy mọi lời khuyên về viết kịch bản phim đều phải được sử dụng một cách thận trọng khi áp dụng vào game.

Vậy thì, nếu chẳng thứ nào trong đống này dùng được, chẳng lẽ chúng ta lại quay về vạch xuất phát sao? (Tôi không nghĩ vậy. Chúng ta vẫn phải bắt đầu từ một đâu đó, và việc khởi đầu bằng cách nghiên cứu xem điều gì tạo nên một câu chuyện hay ở các loại hình nghệ thuật khác vẫn là một điểm xuất phát hữu ích. Chúng ta sẽ đi sâu vào các hình thức đặc thù của câu chuyện tương tác vào thứ Năm này.)

Sau đó, Adams nêu ra ba giả định mà chúng ta thường mắc phải khi cố gắng kể chuyện trong game:

- “Chén thánh” của các câu chuyện tương tác là một thế giới mở hoàn toàn (sandbox), một “Khoang mô phỏng toàn ảnh” (“Holodeck”), một thế giới giả lập hoàn hảo phản hồi một cách đáng tin cậy trước mọi thao tác đầu vào của người chơi.

- Câu chuyện tương tác không phải là game.

- Khi người chơi tham gia vào một câu chuyện tương tác, họ chỉ nên nghĩ về câu chuyện chứ không nên nghĩ về cơ chế game.

Tiếp đó, ông phản biện lại từng giả định này.

Thứ nhất, việc sở hữu một thế giới giả lập hoàn hảo thì có gì sai? Luôn có lý do thực tế là nó sẽ tốn kém vô cùng. Và còn có lập luận từ Koster rằng chúng ta đã có sẵn một thứ như vậy rồi, nó gọi là Thế giới Thực, và nó không phải lúc nào cũng vui. Nhưng trên hết, vấn đề ở đây là ngay cả trong những game “thế giới mở” nhất, người chơi cũng không tìm thấy niềm vui từ sự tự do tuyệt đối… mà đúng hơn là từ việc có được sự tự do trong một môi trường có giới hạn.

Ernest đề xuất một quy tắc của một nhà thiết kế khác, thứ mà ông gọi là “Định luật Ken Perlin”: **chi phí của một sự kiện trong câu chuyện tương tác phải tỷ lệ thuận trực tiếp với mức độ phi lý của nó**. Ông ấy muốn nói gì qua từ “chi phí”? Ông giải thích rằng mỗi người viết truyện đều có một “ngân sách độ tin cậy” (“credibility budget”) – và nếu có quá nhiều điều khó tin xảy ra, bạn sẽ phá vỡ sự tạm gác hoài nghi (suspension of disbelief) của người chơi. Tổng cộng dồn của tất cả những điều phi lý xảy ra trong suốt câu chuyện của bạn không được vượt quá một ngưỡng nhất định, nếu không người chơi sẽ la ó phản đối. (Tất nhiên, một số game có ngân sách độ tin cậy cao hơn những game khác, tuỳ thuộc vào bối cảnh của chúng – việc những con gà tự dưng xuất hiện từ hư không có thể là chuyện bình thường trong một thế giới phép thuật cao độ, nhưng sẽ bị coi là lạc quẻ trong một bối cảnh hiện đại tả thực.)

Với tư cách là nhà thiết kế của một câu chuyện tương tác, về cơ bản bạn đang ký kết một giao ước với người chơi: nếu bạn (người chơi) hành động một cách hợp lý, bạn sẽ nhận lại được một câu chuyện hợp lý. Điều này rất quan trọng – cả nhà thiết kế *lẫn* người chơi đều cùng chia sẻ ngân sách độ tin cậy này. Người chơi phải chấp nhận tiền đề của câu chuyện như một phần của việc bước chân vào vòng tròn ma thuật để chơi. Nếu người chơi hành động theo cách mâu thuẫn với thế giới của câu chuyện, và nhận lại một câu chuyện phi lý, đó không phải lỗi của người viết truyện; đó là lỗi của người chơi. Vì lẽ đó, mục tiêu của người viết truyện *không phải* là tạo ra một câu chuyện đáng tin 100% trong mọi tình huống; nó chỉ cần phản hồi một cách đáng tin cậy đối với một người chơi hành động một cách hợp lý.

Như chúng ta đã thấy từ *Formal Abstract Design Tools* của Doug Church, luôn có sự cân bằng giữa chủ đích của người chơi và cốt truyện. Tuy nhiên, chúng ta có thể mở rộng điều này thông qua khế ước xã hội của việc “nhập vai” (theo nghĩa thực sự *đóng một vai diễn*, chứ không phải cày hầm ngục) giữa người chơi và nhà thiết kế.

Dĩ nhiên, để người chơi chấp nhận khế ước này, họ phải nhận thức được luật chơi của game, và họ phải đồng ý chơi theo các luật chơi đó. Theo nghĩa này, luật chơi là một thành phần quan trọng của game, nhưng câu chuyện tương tác và game cũng được gắn kết với nhau theo cách khiến trải nghiệm vừa là game *lẫn* câu chuyện.

Một cách thức để hợp nhất game và câu chuyện. Đó chính là điều mà rất nhiều người trong chúng ta đang tìm kiếm, phải không nào?

### Bài học rút ra

Aristotle, Campbell và McKee mang đến một số lời khuyên được trích dẫn nhiều nhất cho những người kể chuyện nói chung, vì vậy việc chúng ta áp dụng lời khuyên của họ vào game là lẽ tự nhiên. Với những bạn đặc biệt quan tâm đến khía cạnh này của game, tôi rất khuyến khích các bạn tự tìm đọc sách của họ khi có thời gian (dĩ nhiên là sau khi hoàn thành khoá học này). Bạn có thể tìm sách của họ tại đây: [Aristotle](http://www.amazon.com/gp/product/0140446362?ie=UTF8&tag=gamedesiconc-20&linkCode=as2&camp=1789&creative=9325&creativeASIN=0140446362), [Campbell](http://www.amazon.com/gp/product/1577315936?ie=UTF8&tag=gamedesiconc-20&linkCode=as2&camp=1789&creative=9325&creativeASIN=1577315936), [McKee](http://www.amazon.com/gp/product/0060391685?ie=UTF8&tag=gamedesiconc-20&linkCode=as2&camp=1789&creative=9325&creativeASIN=0060391685). **Tôi cung cấp các đường dẫn này chỉ để tiện tham khảo; chúng không bắt buộc đối với khoá học này.**

Trong game, sự đồng nhất giữa người chơi với nhân vật, hình đại diện, quân cờ v.v. của họ là một cách phổ biến để khiến người chơi gắn kết về mặt cảm xúc với game. Khi thiết kế game, hãy suy nghĩ về điều này cũng như những cách khác để bạn có thể khơi gợi sự đầu tư cảm xúc từ phía người chơi.

Hãy nhớ rằng có sự khác biệt giữa cốt truyện cài sẵn (embedded narrative) do người viết truyện tạo ra, và cốt truyện tự nảy sinh (emergent narrative) phát sinh từ lối chơi. Hãy suy nghĩ xem yếu tố nào quan trọng hơn trong mỗi game bạn làm, và làm thế nào để khiến nó mạnh mẽ hơn.

### Phản hồi

Nếu có thời gian, trước khi bắt đầu phần Bài chơi về nhà dưới đây, vui lòng dành chút thời gian đưa ra **phản hồi mang tính xây dựng** cho ít nhất hai bài đăng khác ở cùng cấp độ kỹ năng của bạn từ thử thách Phá đám (Griefing) của Level 8 (được đăng trên [diễn đàn](http://gamedesignconcepts.aceboard.com/)), và cũng cho ít nhất ba bài đăng khác ở cấp độ kỹ năng thấp hơn bạn (trừ khi bạn đăng bài ở nhóm Vòng tròn xanh lá).

Hãy cố gắng hoàn thành phần phản hồi của bạn vào hoặc trước thứ Năm, ngày 30 tháng 7, lúc 12 giờ trưa theo giờ GMT.

### Bài chơi về nhà

Mục đích của bài chơi về nhà này là mang lại cho bạn chút trải nghiệm thực tế để hiểu mối quan hệ giữa câu chuyện với cơ chế game, và điều gì sẽ xảy ra khi hai yếu tố này ăn khớp hoặc không ăn khớp với nhau.

Chúng ta bắt đầu với một phiên bản rút gọn của game trừu tượng *[Pente](http://en.wikipedia.org/wiki/Pente)*:

- Số người chơi: 2

- Mục tiêu: đặt các quân cờ của bạn để tạo thành một hàng năm quân liên tiếp, hoặc bắt được năm cặp quân của đối phương.

- Thiết lập: đặt một bàn cờ kẻ ô lưới (bạn có thể dùng bàn cờ Pente hoặc bàn cờ vây, hoặc tự vẽ một bàn cờ cho riêng mình – hãy thử làm bàn cờ kích thước 19×19) lên bàn giữa hai người chơi. Chọn một người chơi đi trước.

- Diễn biến lượt chơi: đến lượt mình, hãy chọn một ô trống và đặt quân cờ của bạn vào ô đó. (Bạn có thể dùng các viên sỏi thuỷ tinh màu, hoặc chỉ cần viết chữ “X” và “O” lên một tờ giấy giống như khi chơi *Tic-Tac-Toe*.) Nếu có *đúng hai* quân cờ của đối phương nằm trên một đường thẳng (theo chiều ngang, dọc hoặc đường chéo) nằm liền kề ngay vị trí bạn vừa đặt, *và* ở đầu bên kia của hai quân cờ đối phương trên cùng đường thẳng đó có một quân cờ của chính bạn, thì hai quân cờ của đối phương sẽ bị bắt. Hãy nhấc chúng ra khỏi bàn cờ (tẩy ký hiệu đi nếu bạn chơi bằng bút chì và giấy), và đặt chúng sang một bên để đánh dấu rằng bạn đã bắt được một cặp quân. Bạn hoàn toàn có thể thực hiện nhiều pha bắt quân trong cùng một lượt nếu từ vị trí bạn vừa đặt quân toả ra nhiều hướng có các chuỗi gồm hai-quân-địch-một-quân-mình.

- Giới hạn của việc bắt quân: việc bắt quân *chỉ* diễn ra khi một quân cờ được đặt xuống. Người chơi được phép đi vào một vị trí tạo thành chuỗi “X-O-O-X” hoặc “O-X-X-O” trên bàn cờ bằng cách đặt quân vào chính giữa. Trong trường hợp đó, hai quân cờ nằm ở giữa sẽ không bị bắt.

- Kết cục: Nếu một người chơi xếp được năm quân cờ của mình nằm liền kề nhau trên một đường thẳng (ngang, dọc hoặc chéo), người đó thắng. Nếu một người chơi thực hiện được tổng cộng năm lần bắt quân, người đó cũng thắng.

Nếu bạn chưa từng chơi game này, bạn có thể muốn chơi thử vài ván (với một người bạn hoặc tự chơi một mình) để nắm bắt cảm giác của game.

Khi đã quen với game, **hãy tạo ra một cốt truyện hậu trường cài sẵn** cho game. Bối cảnh là gì? Các quân cờ đại diện cho cái gì? Tại sao bạn lại đặt chúng xuống bàn cờ? Hãy cố gắng nghĩ ra một câu chuyện ăn khớp với các cơ chế của game. **Không được thay đổi bất kỳ luật chơi nào.**

Tiếp theo, **hãy chơi game** (với luật chơi giữ nguyên không đổi, nhưng đi kèm cốt truyện của bạn) cùng một người bạn. Ghi nhận phản ứng của họ đối với game.

Đăng các nội dung sau lên [diễn đàn](http://gamedesignconcepts.aceboard.com):

- Cốt truyện hậu trường bạn đã viết.

- Trải nghiệm của bạn khi chơi game kèm theo cốt truyện đó. Câu chuyện của bạn có tạo ra sự khác biệt nào không? Nó có ảnh hưởng đến trải nghiệm chơi không? Hay nó hoàn toàn y hệt như khi chẳng có cốt truyện nào cả?

- Tại sao bạn nghĩ mình lại nhận được phản ứng như vậy? Bạn có nghĩ mọi chuyện sẽ khác đi nếu bạn chọn một câu chuyện khác không?

Đăng bài vào chuyên mục trên diễn đàn gần nhất với trình độ kỹ năng và kinh nghiệm của bạn với tư cách một nhà thiết kế:

Người mới bắt đầu (Beginner), có ít hoặc chưa có kinh nghiệm trước khi tham gia khoá học này.

![Vòng tròn xanh lá: mức dễ](img/greencircle.gif)

Trung cấp (Intermediate), đã qua một số môn học hoặc tiếp xúc với thiết kế game nhưng có ít hoặc chưa có kinh nghiệm làm việc chuyên nghiệp.

![Ô vuông xanh dương: mức vừa](img/bluesquare.gif)

Nâng cao (Advanced), có ít nhất một số kinh nghiệm chuyên nghiệp với tư cách là nhà thiết kế game đã có sản phẩm phát hành.

![Kim cương đen: mức khó](img/blackdiamond.gif)

Hãy đăng bài của bạn vào hoặc trước thứ Năm, ngày 30 tháng 7, lúc 12 giờ trưa theo giờ GMT. Sau đó, **hãy đọc ít nhất năm bài đăng khác** trong cùng chuyên mục đó, và thêm năm bài nữa ở cấp độ kỹ năng **cao hơn** bạn (trừ khi bạn đăng bài ở nhóm Kim cương đen). **Bạn không bắt buộc phải phản hồi**. Điều tôi muốn bạn thấy là sự đa dạng trong phản ứng của mọi người. Hãy hoàn thành việc đọc này trước thứ Hai, ngày 3 tháng 8.



# Level 10: Kể chuyện phi tuyến tính

<p class="src">Nguyên tác: *Game Design Concepts*, Level 10: Nonlinear Storytelling, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/30/level-10-nonlinear-storytelling/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Lần trước, chúng ta đã tìm hiểu một số nguyên lý cơ bản về kể chuyện tuyến tính, được chia sẻ bởi những người làm việc với sách, kịch và phim ảnh. Điều này hoàn toàn ổn và phù hợp với những game có cốt truyện tuyến tính. Nhiều video game vận hành theo cách này, trong đó câu chuyện về cơ bản được kể như một bộ phim chia nhỏ thành từng phần, và người chơi phải hoàn thành từng phân đoạn của game để xem tiếp đoạn phim kế tiếp. Tôi không hề có ý chê bai gì ở đây cả; nhiều game nổi tiếng hoạt động theo kiểu này, và rất nhiều người chơi thấy những game đó cực kỳ cuốn hút. Ngay cả bản thân tôi cũng từng có những lúc mải mê mày mò trong các màn hình phụ để tối ưu hoá tổ đội phiêu lưu của mình, đến mức vợ tôi phải gọi với từ bên kia phòng: “ngừng làm mấy việc đó lại và đi đánh con trùm tiếp theo để cốt truyện còn tiến triển đi chứ!”

Tuy nhiên, không phải mọi game đều như vậy. Như chúng ta đã thấy, các quyết định của người chơi là cốt lõi tạo nên một game. Một số game có phần tự sự mạnh mẽ đan xen chặt chẽ với lối chơi. Với những game này, sẽ hợp lý hơn khi quyết định của người chơi không chỉ ảnh hưởng đến kết cục về mặt cơ chế của game, mà còn tác động đến cả phần tự sự nữa.

Đối với một số nhà thiết kế game, một “câu chuyện tương tác” thực thụ giống như Chén Thánh của ngành game vậy. Trên thực tế, chúng ta thường chưa mang lại được cho người chơi cảm giác rằng họ thực sự đang đóng vai chính trong một câu chuyện hấp dẫn do chính họ tạo ra. Trong quá khứ chúng ta đã kể những câu chuyện tương tác như thế nào, và làm sao để tạo ra những câu chuyện hay hơn trong tương lai? Phần lớn đây vẫn là một bài toán chưa có lời giải trọn vẹn, nhưng ít nhất chúng ta có thể điểm qua những kiến thức cơ bản đã biết, và đó chính là trọng tâm của bài hôm nay.

Lưu ý rằng hầu hết các board game không có phần tự sự gắn kết chặt chẽ, nên toàn bộ cuộc thảo luận này *chủ yếu* liên quan đến tự sự trong video game, cũng như các game nhập vai trên bàn (tabletop RPG). Tuy nhiên, một số [board](http://boardgamegeek.com/boardgame/39339) [game](http://www.boardgamegeek.com/game/10547) [hiện đại](http://www.boardgamegeek.com/game/15987) thực tế đang cố gắng kết hợp trải nghiệm board game trên bàn với trải nghiệm của game nhập vai, bao gồm cả các yếu tố cốt truyện mà người chơi bắt buộc phải tương tác như một phần của lối chơi.

### Thông báo khoá học

Tôi sẽ tham dự [SIGGRAPH](http://www.siggraph.org/s2009/) suốt tuần tới. Dù sẽ cố gắng hết sức để đăng bài đúng hạn, nhưng có thể tôi sẽ không phản hồi email nhanh được và việc duyệt bình luận trên blog hay tài khoản diễn đàn mới cũng có thể chậm trễ, mong các bạn thông cảm. Tất nhiên, nếu bạn cũng có mặt ở đó, cứ thoải mái đến chào hỏi trực tiếp – tôi sẽ có bài nói chuyện vào sáng thứ Hai về kết quả của sự kiện Global Game Jam.

### Bài đọc

Hãy đọc các tài liệu sau:

- *[A Point of View](http://www.theinspiracy.com/ArPOV.htm)*, của Noah Falstein. Chúng ta nói về góc nhìn của một câu chuyện là “ngôi thứ nhất” hay “ngôi thứ ba” – và chúng ta cũng nói về góc nhìn của một video game bằng những thuật ngữ tương tự (bắn súng góc nhìn thứ nhất, hành động lén lút góc nhìn thứ ba, v.v.). Rất dễ lầm tưởng rằng hai khái niệm này tương đương nhau, nhưng thực tế không phải vậy. Bài viết này sẽ làm rõ sự khác biệt đó.

- *[Diversity in Game Narrative](http://onlyagame.typepad.com/only_a_game/2005/08/diversity_in_ga.html)*, của Chris Bateman. Đây là bản tóm tắt ngắn gọn về các loại cấu trúc cốt truyện khác nhau thường gặp trong game.

- *Challenges for Game Designers*, Chương 13 (Designing a Game to Tell a Story). Chương ngắn này bao quát chủ đề hôm nay và cũng có thể dùng để ôn lại một số nội dung từ buổi trước.

### Các loại cốt truyện

Chúng ta có thể phân loại sơ bộ các cốt truyện khác nhau dựa trên cấu trúc tổng thể của chúng. Cấu trúc này được quyết định bởi việc người chơi có những lựa chọn nào, các lựa chọn đó mở hay gò bó ra sao, và chúng tác động thế nào đến cả diễn biến câu chuyện lẫn cái kết cuối cùng. Mỗi cấu trúc đều có ưu điểm và nhược điểm riêng, chúng ta sẽ bàn luận ngay dưới đây.

![Sơ đồ cốt truyện tuyến tính](img/storylinear.jpg)

*Tuyến tính (Linear)*

Cốt truyện tuyến tính là kiểu tự sự truyền thống, được lồng thêm một số yếu tố lối chơi nhưng các yếu tố này không làm thay đổi cốt truyện. Trong trường hợp này, cốt truyện và lối chơi bắt buộc phải là hai thực thể tách biệt, bởi cốt truyện không có lựa chọn còn lối chơi thì phải bao gồm việc ra quyết định dưới một hình thức nào đó (nếu không thì đó chỉ là một câu chuyện chứ không phải game). Chúng có thể liên kết với nhau về mặt chủ đề, và cốt truyện có thể ảnh hưởng đến lối chơi (chẳng hạn khi một tình tiết cốt truyện được kịch bản hoá sẵn xảy ra, nó sẽ kích hoạt một hiệu ứng lối chơi mới), nhưng lối chơi không thể ảnh hưởng ngược lại cốt truyện vì chỉ có duy nhất một cốt truyện.

Cốt truyện tuyến tính có một ưu điểm lớn vượt trội so với mọi cấu trúc cốt truyện khác: rất dễ áp dụng các kỹ thuật kể chuyện truyền thống vốn đã được phát triển qua hàng ngàn năm. Một câu chuyện như vậy có thể tạo ra tác động cảm xúc mạnh mẽ – bằng chứng là chúng ta *vẫn* nhắc đến cái chết của Floyd trong *Planetfall* và cái chết của Aerith trong *Final Fantasy 7* như những khoảnh khắc kinh điển trong lịch sử tự sự game… mặc dù cả hai sự kiện đó đều không nằm dưới sự kiểm soát của người chơi.

Nhược điểm rõ ràng của cốt truyện tuyến tính là do thiếu vắng các quyết định, chúng không mang nhiều tính chất của một game. Như đã nêu trên, tồn tại một rào cản tự nhiên giữa cốt truyện tuyến tính và cơ chế game, điều này giới hạn tầm ảnh hưởng mà câu chuyện có thể tạo ra.

![Sơ đồ cốt truyện phân nhánh](img/storybranching.jpg)

*Phân nhánh (Branching)*

Điều đầu tiên và hiển nhiên nhất cần làm với một cốt truyện tuyến tính, nếu chúng ta muốn thêm các quyết định vào, là đặt các điểm lựa chọn tại nhiều vị trí khác nhau. Khi người chơi đi đến một điểm nhất định, họ quyết định phải làm gì, và sau đó câu chuyện sẽ rẽ sang một trong số các nhánh tiếp diễn cho đến khi gặp một điểm lựa chọn khác. Một ví dụ là game cổ điển *Phantasy Star III* trên hệ máy Sega Genesis; hai lần trong game, nhân vật chính được chọn cưới một trong hai cô gái (và sau đó câu chuyện tiếp tục sang thế hệ nhân vật kế tiếp), dẫn đến tổng cộng bốn nhánh, mỗi nhánh có cốt truyện riêng và cái kết riêng.

Cốt truyện phân nhánh có ưu điểm là mang tính tương tác. Nếu bạn đưa vào một số lượng lựa chọn đủ lớn và các lựa chọn đó bao quát được mọi thứ người chơi muốn làm, game có thể phản hồi một cách thuyết phục trước vô số quyết định của người chơi. Thoạt nhìn, đây có vẻ là giải pháp tối thượng cho tự sự trong game vì nó có thể xử lý hầu như mọi tình huống.

Tuy nhiên, có một nhược điểm lớn khi sử dụng cốt truyện phân nhánh: nó rất tốn kém! Chỉ với hai điểm lựa chọn (vốn không hề nhiều), đội ngũ biên kịch của *Phantasy Star III* đã phải viết tới bốn câu chuyện. Điểm lựa chọn thứ ba sẽ buộc họ phải viết tám câu chuyện, và chỉ cần đưa vào vỏn vẹn mười điểm lựa chọn thôi là đã đòi hỏi phải viết tới 1024 câu chuyện! Hãy thử nghĩ đến số lượng quyết định bạn đưa ra với tư cách người chơi trong một game chiến thuật thông thường, và bạn sẽ thấy khối lượng công việc để viết một cốt truyện phân nhánh có thể nhanh chóng phình to đến mức không thể kiểm soát nổi.

Tệ hơn nữa, hãy lưu ý rằng một người chơi đi hết game một lần thậm chí sẽ không bao giờ thấy được phần lớn nội dung. Nó đòi hỏi phải chơi lại nhiều lần chỉ để xem hết mọi ngã rẽ của câu chuyện… và ngay cả khi đó, người chơi vẫn phải tự quyết định đâu mới là câu chuyện “thật” và đâu là những dòng thời gian thay thế thực chất chưa từng xảy ra. (Nếu các nhà phát triển có ý định làm phần tiếp theo cho game, họ cũng sẽ phải đau đầu giải quyết vấn đề này.)

![Sơ đồ cốt truyện song song](img/storyparallel.jpg)

*Nhánh song song (Parallel Paths)*

Đây là từ của Bateman dùng để chỉ một cốt truyện phân nhánh nhưng tự thu hẹp lại về chính nó, cho phép người chơi đưa ra các lựa chọn nhưng sau đó gom tất cả các nhánh đó lại vào một số sự kiện bắt buộc. Chẳng hạn, trong *Silent Hill*, có một vài lựa chọn người chơi có thể thực hiện để thúc đẩy câu chuyện hoặc hé lộ thêm một số tình tiết phụ dọc đường, và những điều này sẽ ảnh hưởng đến cái kết. Tuy nhiên, có những sự kiện nhất định mà người chơi buộc phải trải qua bất kể họ đã làm hay chưa làm những gì khác.

Cấu trúc nhánh song song giải quyết được bài toán của tự sự phân nhánh bằng cách giữ lại ưu điểm từ các quyết định của người chơi trong khi vẫn duy trì tổng dung lượng cốt truyện ở mức quản lý được. Vì vậy, thoạt đầu, *đây* dường như mới là cấu trúc cốt truyện tối thượng.

Như bạn có thể đoán ra, vẫn còn một vấn đề: vì người chơi bị ép phải đi qua những sự kiện nhất định, toàn bộ đường dây cốt truyện giờ đây về bản chất lại trở thành tuyến tính. Chúng ta đã đánh mất cảm giác của người chơi rằng họ đang dẫn dắt câu chuyện, bởi dù họ có làm gì đi nữa thì vẫn có những phần của câu chuyện luôn diễn ra y hệt nhau.

Một giải pháp tiềm năng là để các quyết định của người chơi làm thay đổi cái kết của game. Người chơi vẫn có thể trải qua cùng một đường dây cốt truyện, nhưng kết cục cuối cùng sẽ được định đoạt bởi những lựa chọn họ đã đưa ra. Tiếc thay, điều đó đồng nghĩa với việc mối quan hệ nhân quả rất dễ bị đánh mất – các quyết định của người chơi (theo đúng định nghĩa) chỉ lộ rõ kết quả ở tận phút cuối cùng, và thường thì không rõ người chơi đã làm gì để dẫn đến một cái kết cụ thể nào đó.

Và chúng ta vẫn vướng phải vấn đề là người chơi phải chơi lại toàn bộ game nhiều lần chỉ để xem được tất cả các cái kết.

![Sơ đồ cốt truyện đan tuyến](img/storythreaded.jpg)

*Đan mạch (Threaded)*

Đây là thuật ngữ của Bateman dùng để mô tả những cốt truyện được chia thành các mảnh nhỏ, có thể gồm nhiều tuyến truyện diễn ra cùng lúc, giao nhau hoặc không giao nhau. Người chơi sau đó sẽ tự chọn đi theo tuyến nào và theo trình tự nào. Một ví dụ của dạng này là *World of Warcraft*, nơi người chơi có thể nhận bất kỳ nhiệm vụ nào trong số nhiều nhiệm vụ để thúc đẩy các mảng khác nhau của câu chuyện. Một ví dụ khác là dòng game *Elder Scrolls* (như *Morrowind* và *Oblivion*), nơi người chơi có thể theo đuổi những tuyến cốt truyện nhất định dựa trên cách họ muốn phát triển nhân vật, đồng thời bắt gặp các nhiệm vụ hoặc tuyến truyện phụ khác để chọn theo đuổi (hoặc bỏ qua) trên đường đi, và các tuyến truyện phụ này có thể có hoặc không có tác động riêng lên mạch truyện chính.

Ưu điểm của tự sự đan mạch là tính biểu đạt cực kỳ cao. Bạn có thể có nhiều tuyến truyện diễn ra đồng thời, giống như các bộ phim phi tuyến tính như *Pulp Fiction* hay *Love, Actually* (ngoại trừ việc, khác với những bộ phim đó, các tuyến truyện ở đây tiến triển theo ý định của người chơi).

Ngoài ra, câu chuyện có thể có nhiều điểm mở đầu, phần giữa và cái kết, nhưng người chơi có quyền tiếp cận tất cả và có thể đẩy tiến độ của bất kỳ tổ hợp nào theo bất kỳ thứ tự nào, nhờ vậy cuối cùng chúng ta cũng giải quyết được vấn đề ép chơi lại. Người chơi có thể thấy mọi thứ cần thấy chỉ trong một lần chơi duy nhất, nếu họ đủ kỹ lưỡng.

Như bạn có thể đoán ra, ở đây vẫn tồn tại vấn đề. Thứ nhất, vì một số sự kiện có thể ảnh hưởng đến các sự kiện khác, việc kiểm thử toàn bộ các lộ trình khả dĩ xuyên suốt câu chuyện thậm chí còn phức tạp hơn cả tự sự phân nhánh. (Đối với dân mê lập trình, một cốt truyện phân nhánh với hai lựa chọn tại mỗi điểm rẽ có độ phức tạp là O(N^2), trong khi một tự sự đan mạch có khả năng lên tới O(N!). Đúng vậy, *giai thừa* đấy.)

Việc viết một tự sự đan mạch rất khó, bởi các sự kiện có thể xảy ra theo bất kỳ thứ tự nào, dẫn đến nguy cơ người chơi làm những việc theo một trình tự vô lý (ví dụ, có thể họ được giao nhiệm vụ ám sát một thủ lĩnh phe địch giữa lúc chiến tranh, *trước* khi cuộc chiến thực sự nổ ra, hoặc *sau* khi cuộc chiến đã kết thúc). Người viết cốt truyện phải hết sức cẩn trọng để chỉ cho phép tiếp cận một số sự kiện cốt truyện nhất định khi bối cảnh thực sự hợp lý. Việc theo dõi tất cả các biến số quyết định xem khi nào một sự kiện cốt truyện được kích hoạt hay không có thể trở nên cực kỳ rắc rối rất nhanh.

Cuối cùng, một tự sự đan mạch đối mặt với rủi ro làm người chơi bối rối, nếu có quá nhiều tuyến truyện diễn ra đồng thời tại một thời điểm và người chơi không nhận ra ngay mối liên hệ giữa chúng. Đây cũng là mối nguy thường gặp ở những cuốn sách và bộ phim cố gắng kể nhiều câu chuyện cùng một lúc.

![Sơ đồ cốt truyện động](img/storydynamic.jpg)

*Tự sự hướng đối tượng động (Dynamic Object-Oriented Narrative)*

Cấu trúc cuối cùng này là thuật ngữ của Bateman mà theo như tôi biết, ông đã sáng tạo ra để mô tả game *[Façade](http://www.interactivestory.net/)* (mà bạn nhất định nên tải về và chơi thử nếu chưa từng biết đến). Ý tưởng ở đây là có nhiều mẩu chuyện nhỏ, mỗi mẩu chuyện có khả năng sở hữu nhiều điểm vào và nhiều điểm thoát. Điểm thoát của một mẩu chuyện nhỏ có thể dẫn tới một cái kết cuối cùng, *hoặc* dẫn sang một mẩu chuyện nhỏ khác. Các mẩu chuyện nhỏ này có thể được hình dung như các “chương” trong một cuốn sách hoặc các “hồi” trong một vở kịch (ngoại trừ việc bạn có thể không “đọc” hết tất cả các chương hoặc đọc chúng theo một thứ tự khác đi, tuỳ thuộc vào những lựa chọn bạn đưa ra và cách bạn thoát khỏi từng chương).

Kiểu cốt truyện này sở hữu những ưu điểm của cấu trúc nhánh song song, nhưng lại không bị gò bó bởi một đường dây cốt truyện tuyến tính. Mỗi mẩu chuyện nhỏ có những lựa chọn riêng, và bản thân tập hợp tổng thể các mẩu chuyện nhỏ đó vận hành như một câu chuyện phân nhánh hoặc nhánh song song quy mô lớn hơn. Từng mẩu chuyện nhỏ riêng lẻ đều tự khép kín, điều này giúp giảm bớt thời gian cần thiết để viết trọn vẹn toàn bộ câu chuyện.

Kiểu cốt truyện này có hai nhược điểm. Thứ nhất là nó vẫn vướng phải vấn đề ép chơi lại: người chơi phải chơi nhiều lần mới thấy được hết tất cả các ngã rẽ cốt truyện (đó có lẽ là lý do tại sao *Façade* chỉ cần kéo dài khoảng mười đến hai mươi phút, chứ không phải mười hay hai mươi tiếng). Đây cũng là một cấu trúc mang tính thử nghiệm cao, nên chúng ta vẫn chưa có đủ số lượng game để thực sự phân tích xem điều gì hiệu quả và điều gì không ở hình thức này. Bản thân *Façade* cũng phải cần tới hai anh chàng có bằng Tiến sĩ Khoa học Máy tính để phát triển, nên đây không phải là kiểu cấu trúc cốt truyện dễ tiếp cận đối với một người viết kịch bản truyền thống.

### Góc nhìn

Góc quay camera trong video game nhìn chung là góc nhìn thứ nhất hoặc góc nhìn thứ ba.

*Góc nhìn camera*

Góc nhìn thứ nhất có nghĩa là camera về cơ bản được gắn chặt vào trán của nhân vật chính và nhìn thẳng về phía trước. Người chơi nhìn thấy những gì nhân vật nhìn thấy. Điều này có thể tạo ra cảm giác kết nối sâu sắc hơn với nhân vật chính, bởi nói một cách hình tượng thì người chơi đang ở bên trong đầu của nhân vật. Nhược điểm là đây không *thực sự* là góc nhìn thứ nhất, vì tầm nhìn ngoại vi của một người bình thường rộng hơn màn hình (và một người bình thường có thể quay đầu nhanh hơn camera góc nhìn thứ nhất thông thường trong video game), đôi khi điều này có thể phá vỡ sự đắm chìm đối với những người chơi chưa quen với các giới hạn này.

Ở góc nhìn camera thứ ba, người chơi thay vào đó sẽ nhìn *vào* nhân vật chính, thường là từ góc độ phía sau vai nên bạn thường thấy lưng của nhân vật. Cách này mang lại tầm nhìn bao quát hơn về khu vực xung quanh và thực tế hơn xét trên phương diện cung cấp cho người chơi những thông tin thị giác mà nhân vật đáng lẽ phải có. Tất nhiên, việc lúc nào cũng nhìn *vào* nhân vật chính sẽ mang lại cảm giác tách biệt – bạn không thể tự nhìn thấy lưng *của chính mình* nếu không có gương hỗ trợ, nên góc nhìn camera này là một lời nhắc nhở rằng nhân vật chính không phải là bạn.

Kết hợp điều này với luận điểm của McCloud về biểu tượng (icons) so với tính tả thực (realism) (từ buổi trước), chúng ta có thể đoán rằng một nhân vật ở góc nhìn thứ nhất gần với một biểu tượng hơn và thường phát huy tốt hơn với vai trò là một nhân vật “tờ giấy trắng” để người chơi phóng chiếu cá tính của riêng họ lên đó, trong khi một nhân vật ở góc nhìn thứ ba được khắc hoạ tả thực thì nên có sự xây dựng tính cách (characterization) rõ nét.

Góc nhìn camera thứ hai, nếu tồn tại, sẽ là loại camera dành toàn bộ thời gian nhìn thẳng vào nhân vật chính từ phía trước. Không cần phải nói cũng biết, điều này sẽ gây rối rắm trong đại đa số các game. Thứ gần giống nhất mà tôi từng thấy là một game console ít người biết tới, *Robot Alchemic Drive*, nơi bạn điều khiển một nhân vật con người (ở góc nhìn thứ ba) và nhân vật này đến lượt mình lại điều khiển một con robot khổng lồ bằng điều khiển từ xa (ở góc nhìn thứ hai). Xét ở khía cạnh con robot là nhân vật chính, game này sử dụng camera góc nhìn thứ hai để điều khiển.

*Góc nhìn tự sự*

Chúng ta cũng dùng các cụm từ “ngôi thứ nhất” và “ngôi thứ ba” khi bàn luận về văn học. Ở lĩnh vực đó, chúng hoạt động hơi khác một chút.

Câu chuyện ngôi thứ nhất là khi câu chuyện được kể từ chính điểm nhìn của người kể chuyện. Nhân vật chính trò chuyện trực tiếp với độc giả, kể cho bạn nghe câu chuyện về những gì đã xảy ra với họ.

Câu chuyện ngôi thứ ba, vốn phổ biến hơn, là khi câu chuyện được kể từ một góc nhìn bên ngoài (rất giống một máy quay phim thông thường, nơi góc nhìn chỉ đóng vai trò như một “con ruồi đậu trên tường” chứ không phải điểm nhìn của một nhân vật thực thụ). Dạng này có thể là “ngôi thứ ba toàn tri” (third-person omniscient), nơi độc giả có thể thấy mọi chuyện xảy ra và thậm chí nghe được suy nghĩ của nhiều nhân vật, hoặc “ngôi thứ ba hạn tri” (third-person limited), nơi một số thông tin (chẳng hạn như suy nghĩ của nhân vật) bị giấu khỏi độc giả.

Một loại truyện hiếm gặp trong văn học là ngôi thứ hai, nơi câu chuyện được kể từ điểm nhìn *của độc giả*. Kiểu truyện này hiếm gặp vì rất khó viết sao cho thuyết phục.

Có lẽ lúc này bạn đang nhận ra rằng **hầu như mọi tự sự trong game đều được kể ở ngôi thứ hai**. Điều này xảy ra bất cứ khi nào người chơi điều khiển nhân vật chính, vốn chiếm phần lớn thời lượng chơi.

Và đây là một lý do nữa giải thích tại sao việc kể chuyện trong game lại khó đến vậy.

### Nhân vật tương tác

Đôi khi, đường dây cốt truyện tổng thể của game là cố định và tuyến tính, nhưng có một số lượng nhân vật (cụ thể là “nhân vật không phải người chơi”, gọi tắt là NPC) mà người chơi có thể tương tác cùng. Trong video game, nơi các mối quan hệ giữa người với người bắt buộc phải được lượng hoá, có hai cách phổ biến để xử lý các NPC và mối quan hệ của họ với người chơi.

*Cờ hiệu (Flags)*

Một “cờ hiệu” trong ngữ cảnh này chỉ đơn giản là một giá trị nhị phân (có-hoặc-không). Một hành động đã xảy ra hoặc chưa xảy ra. Người chơi đã nói chuyện hoặc chưa nói chuyện với một NPC nhất định, và nếu có, họ đã chọn hoặc không chọn một nhánh hội thoại cụ thể. Hệ quả là một số NPC hoặc tuỳ chọn hội thoại mới nhất định có thể xuất hiện hoặc biến mất.

Ưu điểm của cờ hiệu là cách làm này rất đơn giản. Mọi thứ hoặc là xảy ra, hoặc là không, khiến cho logic điều khiển các nhân vật khá dễ theo dõi. Nó cũng dễ triển khai bằng mã lệnh; các lập trình viên có thể xử lý logic nhị phân một cách dễ dàng.

Nhược điểm là các nhân vật này không có nhiều chiều sâu, nếu mọi thứ chỉ có trắng và đen mà không có các sắc độ xám ở giữa. Bạn *có thể* tăng thêm độ phức tạp bằng cách kết hợp nhiều giá trị nhị phân (“chỉ cho Aragorn xuất hiện *nếu* Frodo chọn đi tới quán Prancing Pony *và* cậu ta tránh được việc bị Ringwraith bắt giữ *và* cậu ta đeo chiếc Nhẫn vào”) nhưng đến lúc này mọi thứ sẽ trở nên rắc rối để theo dõi, làm giảm đi lợi ích về sự đơn giản đã đề cập ở trên.

*Độ thiện cảm (Affinity)*

Thay vì sự phân đôi có/không, hãy dùng các giá trị số để đo lường những thứ như mức độ yêu mến hay căm ghét của một nhân vật đối với nhân vật khác. Nếu bạn cần quyết định xem một NPC có hành xử theo một cách nhất định hay không, hãy kiểm tra xem giá trị thiện cảm của họ đã vượt qua một ngưỡng nào đó chưa. (Trong các game nhập vai trên bàn, người ta cũng thường thêm yếu tố tung xúc xắc vào, để mọi chuyện có thể xảy ra hoặc không dựa một phần vào sự may rủi.)

Ưu điểm của hệ thống độ thiện cảm là nó vẫn khá đơn giản, có thể xử lý độ phức tạp cao hơn hệ thống cờ hiệu, và giàu tính biểu đạt hơn nhiều.

Tuy nhiên, bạn phải cẩn thận với các hệ thống độ thiện cảm. Có một mối nguy là tạo ra một hệ thống rất mập mờ (nơi người chơi không thể hiểu nổi tại sao một nhân vật lại hành xử theo cách đó), đặc biệt nếu có nhiều biến số thiện cảm hoặc một lượt tung xúc xắc ngẫu nhiên được đưa vào để định đoạt kết cục. Nói ngắn gọn, rất khó để làm cho kiểu hệ thống này đạt được “cảm giác đúng đắn” nếu không trải qua *rất nhiều* lần playtest.

### Hội thoại nhân vật

Một số game tích hợp hệ thống hội thoại, nơi người chơi được cung cấp các lựa chọn về lời thoại, và sau đó NPC mà họ đang trò chuyện sẽ phản hồi lại.

Các hệ thống hội thoại có thể được hình dung theo cách tương tự như các hệ thống tự sự trong game. Một cuộc hội thoại có thể là:

- Tuyến tính. Tôi bước tới chỗ một NPC và chọn lệnh “Nói chuyện”. Họ nói cho tôi biết một điều gì đó. Thế là hết.

- Phân nhánh. Tôi bắt đầu một cuộc trò chuyện. NPC nói một câu, và tôi được cung cấp một loạt lựa chọn phản hồi. Dựa trên phản hồi của tôi, NPC có thể nói điều gì đó khác và sau đó đưa ra cho tôi một bộ lựa chọn phản hồi hoàn toàn mới.

- Song song. Tôi bắt đầu một cuộc trò chuyện. NPC nói một câu, và tôi được cung cấp một loạt lựa chọn phản hồi, rồi họ đáp lại, cứ thế tiếp tục. Tuy nhiên, có nhiều tổ hợp phản hồi khác nhau đều có thể dẫn tôi đến cùng một kết cục.

- Đan mạch. Tôi bắt đầu một cuộc trò chuyện, và được cung cấp một tập hợp các cách mở đầu khác nhau. NPC phản hồi lại những gì tôi nói, và mỗi hành động tôi thực hiện trong cuộc trò chuyện có thể mở ra những nhánh hội thoại mới đồng thời đóng lại những mạch hội thoại cũ không còn phù hợp nữa.

- Động. Tôi trải qua một cuộc hội thoại phân nhánh hoặc song song. Tuỳ thuộc vào kết cục, tôi bước sang một cuộc hội thoại mới (hoặc một vùng khám phá mới ngay trong cuộc hội thoại hiện tại).

Việc viết lời thoại theo từng phương pháp này có độ khó tỷ lệ thuận với việc viết cốt truyện theo từng hình thức tương ứng.

### Xây dựng nhân vật hay

Một số nhân vật trong truyện là nhân vật “tròn” (round) – họ có nhiều khía cạnh, một tính cách sâu sắc với nhiều tầng lớp, được khắc hoạ chi tiết và phát triển xuyên suốt câu chuyện.

Những nhân vật khác lại là nhân vật “phẳng” (flat) (hoặc “nông”) – họ rất đơn giản, không có tính cách quá sâu sắc (ít nhất là ở phần khán giả có thể thấy), và không phát triển hay thay đổi nhiều (nếu không muốn nói là không hề thay đổi).

Thông thường, nếu chúng ta nói một nhân vật bị “phẳng” thì nghe có vẻ hơi chê bai. Liệu nhân vật phẳng có phải lúc nào cũng tệ trong các câu chuyện không? Tôi không nghĩ vậy; không phải mọi nhân vật đều cần phải phức tạp, sâu sắc hay được khắc hoạ rõ nét. Ngay cả trong các vở kịch của Shakespeare, một số nhân vật phụ cũng là nhân vật phẳng (tôi đang nói *hai người* đấy, Rosencrantz và Guildenstern), nhưng ít nhất thì nhân vật chính diện và phản diện chính phải là nhân vật tròn.

Một quy tắc kinh nghiệm là nhân vật nên phát triển theo thời gian khi chúng ta dõi theo họ xuyên suốt câu chuyện. Hệ quả là, các nhân vật phụ với rất ít “thời lượng lên hình” có thể phẳng vì đằng nào họ cũng không có nhiều thời gian để phát triển; còn những nhân vật xuất hiện thường xuyên nhất (thường là các nhân vật chính) thì phải có sự phát triển đáng kể. Một nhân vật chính phẳng có lẽ không phải là ý hay nếu bạn đang cố gắng tạo ra một nhân vật ấn tượng.

*Nguyên mẫu (Archetypes) so với Rập khuôn (Stereotypes)*

Đây là một câu hỏi tôi từng gặp trong một buổi phỏng vấn xin việc: hãy mô tả hai thuật ngữ “nguyên mẫu” và “rập khuôn” cùng sự khác biệt giữa chúng.

McKee nói rằng câu chuyện là về hình thức (forms), chứ không phải công thức (formulas). Nguyên mẫu là hình thức; rập khuôn là công thức.

“Kẻ phản diện” (Villain) là một nguyên mẫu. Còn gã ác nhân kiểu Snidely Whiplash, hay vuốt ria mép, đội mũ chóp cao, khoác áo choàng đen và độc ác thuần tuý chỉ để cho vui là một sự rập khuôn.

Nguyên mẫu rất hữu ích. Chúng cho phép chúng ta kể một câu chuyện với những nhân vật đáng tin cậy, khớp với các hình thức quen thuộc. Rập khuôn thì bị lạm dụng quá mức, và thường khiến câu chuyện trở nên *kém* thuyết phục hơn bởi khán giả đã thấy những nhân vật y hệt thế này trước đây trong các câu chuyện khác rồi, nên họ không thấy có gì độc đáo cả. Nhìn chung, hãy tránh sự rập khuôn, trừ khi có lý do thực sự chính đáng (chẳng hạn như câu chuyện của bạn là một tác phẩm nhại (parody) đang chế giễu một kiểu nhân vật rập khuôn cụ thể nào đó).

*Tam giác Freytag*

[Có thể bạn đã từng thấy sơ đồ này](http://en.wikipedia.org/wiki/Dramatic_structure) trong giờ văn ở trường phổ thông. Ý tưởng là các câu chuyện bắt đầu với một chút phần mở đầu (exposition) để thiết lập tông giọng, sau đó có phần thắt nút / hành động dâng cao (rising action) khi mọi thứ trở nên căng thẳng hơn, rồi đạt đến một dạng cao trào (climax) nào đó (một trận chiến cuối cùng hoặc cuộc đối đầu trực diện, v.v.), sau đó là phần mở nút / hành động hạ nhiệt (falling action) và giải quyết vấn đề (resolution) ở cuối khi câu chuyện đi đến hồi kết.

Lưu ý rằng điều này không chỉ đúng với cốt truyện, mà còn đúng với cả lối chơi nữa. Game có phần mở đầu (chúng ta gọi đó là “đoạn phim mở màn” và “màn hướng dẫn”), hành động dâng cao (phần lớn thời lượng game), cao trào (trận đấu trùm cuối), hành động hạ nhiệt (thỉnh thoảng là một phân đoạn sau trận chiến như chạy thoát khỏi toà nhà trong thời gian giới hạn trước khi nó phát nổ), và giải quyết vấn đề (đoạn phim kết thúc).

Bạn sẽ tạo ra một trải nghiệm kịch tính hơn nếu đường cong kịch tính của cốt truyện và lối chơi được căn chỉnh thẳng hàng và đồng bộ với nhau. Điều này khó hơn nhiều so với vẻ ngoài ban đầu; trong nhiều game, phần khó nhất của lối chơi lại rơi vào khoảng giữa game, khi kẻ địch và thử thách ngày càng mạnh lên nhưng bạn vẫn chưa tìm thấy vũ khí và kỹ năng mới để cường hoá bản thân nhằm bù đắp lại. Khi người chơi trở nên mạnh hơn và chơi giỏi hơn, thử thách của game thường *giảm dần* theo thời gian, ngay cả khi mức độ căng thẳng của cốt truyện đang *tăng lên*. Bạn có thể nhận ra những game kiểu này khi trận đấu trùm cuối được giới thiệu với bầu không khí cực kỳ kịch tính và đầy điềm gở, nhưng sau đó người chơi lại giành chiến thắng chỉ sau vài giây vung kiếm – điều đó tạo cảm giác hụt hẫng (anticlimactic) và không mấy thuyết phục.

Nói ngắn gọn, khi cân bằng game của mình, hãy chú ý đến cốt truyện và xem liệu tính kịch tính của cốt truyện có tương xứng với những khoảnh khắc kịch tính trong lối chơi hay không.

### Nó vẫn là một game

Hãy nhớ rằng, với tư cách là một nhà thiết kế game, bạn vẫn đang làm ra một *game* chứ không phải một *câu chuyện*. Trong hầu hết các trường hợp, cốt truyện không nên cản trở lối chơi. Ít nhất thì bạn cũng nên cực kỳ thận trọng khi bị cám dỗ phải nhượng bộ về mặt lối chơi chỉ để phục vụ cốt truyện, hoặc khi bạn định nhồi nhét cho người chơi quá nhiều đoạn cốt truyện không có tính tương tác.

Khi viết phần tự sự cho một game, hãy thường xuyên quay trở lại với thẩm mỹ cốt lõi của bạn – tầm nhìn tổng thể về trải nghiệm tối ưu mà game của bạn sẽ mang lại – và đảm bảo rằng câu chuyện đó hỗ trợ cho tầm nhìn ấy!

### Bài học rút ra

Có rất nhiều cách để lấy một câu chuyện tuyến tính truyền thống và biến nó trở nên giàu tính tương tác hơn. Tất cả những cách này đều có ưu điểm và nhược điểm. Nếu Chén Thánh của một câu chuyện tương tác hoàn chỉnh thực sự có thể đạt tới, thì chúng ta vẫn chưa khám phá ra cách làm điều đó.

Nhưng chúng ta nên tiếp tục cố gắng, và khám phá những hình thức cốt truyện phi tuyến tính đa dạng vốn đặc biệt phù hợp với game.

### Bài đọc

Nếu có thời gian, trước khi bắt đầu phần Bài chơi về nhà bên dưới, vui lòng dành chút thời gian đọc ít nhất năm bài đăng khác ở cùng cấp độ kỹ năng với bạn từ thử thách *Pente* ở Level 9 (được đăng trên [diễn đàn](http://gamedesignconcepts.aceboard.com/)), và cũng đọc ít nhất năm bài đăng khác ở cấp độ kỹ năng *cao hơn* bạn (trừ khi bạn đã đăng bài ở mức Kim cương đen). Hãy hoàn thành việc này vào hoặc trước thứ Hai, ngày 3 tháng 8, lúc 12 giờ trưa giờ GMT.

Khi đọc, hãy chú ý đến sự đa dạng trong các câu trả lời mà bạn thấy. Bạn có nhận ra chủ đề nào lặp đi lặp lại không, hay trải nghiệm của mọi người hoàn toàn khác nhau? Tại sao bạn lại nghĩ như vậy? Hãy suy ngẫm về điều này.

### Ôn tập giữa kỳ

Cuối tuần này bạn được nghỉ ngơi: không có bài chơi về nhà. Nếu khoá học này được giảng dạy trên giảng đường, giờ này bạn sẽ có một bài kiểm tra giữa kỳ mang về nhà. Nhưng tôi không có thời gian cũng như hứng thú để chấm 1400 bài thi, hay soạn ra một loạt câu hỏi riêng biệt. Thay vào đó, tôi cung cấp bản tóm tắt ngắn gọn này về những gì chúng ta đã học. Thứ Hai tuần tới, chúng ta sẽ chuyển từ các cuộc thảo luận thiên về lý thuyết về những yếu tố tạo nên một game cuốn hút, sang công việc thiên về thực hành là trực tiếp thiết kế một game phi kỹ thuật số nguyên bản từ con số không và đưa nó đi qua toàn bộ quy trình từ ý tưởng đến hoàn thiện.

Chúng ta đã đi được một chặng đường dài chỉ trong vòng năm tuần, và với những ai đã theo kịp tiến độ, tôi xin ngả mũ thán phục các bạn. Chúng ta đã đi qua hầu hết những kiến thức cơ bản về cách thiết kế một game. Cụ thể, chúng ta đã thảo luận về:

- Tầm quan trọng của việc sở hữu một hệ thống từ vựng phê bình để bàn luận về game, cùng với sự thừa nhận rằng chúng ta vẫn chưa có một hệ từ vựng nào thực sự phát triển hoàn chỉnh.

- Có rất nhiều định nghĩa về từ “game”… nhưng nhìn chung chúng thường quá rộng, quá hẹp, hoặc mắc cả hai lỗi đó. Hầu hết các game đều bao gồm luật chơi, mục tiêu, xung đột, việc ra quyết định, “Vòng tròn ma thuật”, việc không tạo ra lợi ích vật chất ròng, và một kết cục bất định. Hầu hết các game là các hoạt động, mang tính tự nguyện, mang tính giả tưởng (make believe), là các hệ thống khép kín, là sự tái hiện hoặc mô phỏng, và là một loại hình nghệ thuật.

- Tính chủ định của người chơi (khả năng người chơi hình thành một kế hoạch và thực hiện nó thông qua các hệ thống của game) đòi hỏi phản hồi rõ ràng, và thường xung đột với tự sự tuyến tính.

- Có rất nhiều các yếu tố hình thức của game: người chơi, mục tiêu, luật chơi, tài nguyên, v.v. Mỗi yếu tố đều phải được thiết kế một cách có chủ đích, và việc bắt đầu từ các yếu tố hình thức khi phân tích một game có sẵn cũng rất hữu ích.

- Game là những hệ thống. Chúng phải được vận hành (tức là được chơi và trải nghiệm) thì mới có thể được thấu hiểu trọn vẹn.

- Game đòi hỏi luật chơi cho việc thiết lập ban đầu, diễn tiến cuộc chơi, và phân định kết cục.

- Cơ chế là luật chơi của game. Khi được vận hành trong lúc chơi, chúng dẫn tới Động lực (dynamics), hay chính là diễn biến chơi thực tế của game. Các động lực này tạo ra tác động về mặt tinh thần và cảm xúc lên người chơi, tức là Thẩm mỹ của game. Nhà thiết kế chỉ tạo ra Cơ chế, thiết kế từ “trong ra ngoài”; còn người chơi thì trải nghiệm Thẩm mỹ trước tiên, tìm hiểu game từ “ngoài vào trong”.

- Hầu hết các game đều có một cốt lõi duy nhất và mạnh mẽ, đó là trải nghiệm lối chơi vui nhộn, lôi cuốn, giàu ý nghĩa hay bất cứ điều gì thuộc về tầm nhìn tổng thể. Khi thiết kế game, hãy liên tục quay lại tầm nhìn cốt lõi này và tự hỏi liệu mọi cơ chế có đang hỗ trợ cho phần cốt lõi đó hay không.

- Tự nảy sinh là một dạng động lực (dynamics) đặc biệt được trải nghiệm dưới dạng sự phức tạp nảy sinh từ sự tương tác của những động lực tương đối đơn giản. Điều này có thể hữu ích ở chỗ các cơ chế là thứ phải được thiết kế (và lập trình, trong trường hợp video game) nên bề ngoài nó có thể mang lại trải nghiệm lối chơi sâu sắc với công sức bỏ ra tương đối ít. Trên thực tế, phần lớn chi phí đơn giản là được chuyển sang khâu playtest, vì sự tự nảy sinh không phải lúc nào cũng mang lại hiệu ứng tích cực cho lối chơi, nên nó cần phải được kiểm thử cực kỳ kỹ lưỡng.

- Vòng phản hồi là một dạng động lực (dynamics) đặc biệt khác. Phản hồi tích cực làm mất ổn định game bằng cách khiến người thắng càng thắng nhanh hơn và người thua càng thua nhanh hơn theo hiệu ứng “quả cầu tuyết”. Phản hồi tiêu cực giúp ổn định game bằng cách gây bất lợi cho người thắng và hỗ trợ thêm cho người thua. Vòng phản hồi không phải lúc nào cũng là điều mong muốn hay có chủ đích, dù chúng có những công dụng riêng; các nhà thiết kế phải nhạy bén trong việc phát hiện các vòng phản hồi và quyết định xem chúng tốt hay xấu cho game.

- Có rất nhiều kiểu niềm vui khác nhau. Cũng có nhiều hệ thống phân loại các kiểu người chơi. Nhà thiết kế tạo ra niềm vui chứ không tạo ra người chơi, vì vậy các “kiểu người chơi” chủ yếu hữu ích trong việc giúp ta hiểu được những dạng trải nghiệm mà mình cần tạo ra. Nhiều thứ mà chúng ta thấy “vui” có thể truy nguyên trực tiếp về tổ tiên xa xưa của chúng ta và những kỹ năng họ cần để sinh tồn.

- Có rất nhiều loại quyết định mà người chơi có thể đưa ra trong game. Quyết định vô nghĩa (meaningless decisions) không có tác động gì đến kết cục của game. Quyết định mù quáng (blind decisions) có tác động, nhưng không cung cấp cho người chơi thông tin nào làm cơ sở để lựa chọn, nên quyết định nào cũng như nhau cả. Quyết định hiển nhiên (obvious decisions) có tác động, và cung cấp *quá nhiều* thông tin, đến mức một quyết định rõ ràng là tốt hơn hẳn tất cả những lựa chọn còn lại. Những quyết định thú vị hơn thường liên quan đến một dạng đánh đổi nào đó, nơi người chơi được thứ này nhưng lại mất thứ khác.

- Khi con người bước vào trạng thái tập trung sâu độ, điều đó được gọi là ở trong trạng thái “dòng chảy (flow)”. Một cách để đạt được trạng thái này là được thử thách bởi một nhiệm vụ không quá dễ nhưng cũng không quá khó. Đây là một trạng thái dễ chịu, và game đặc biệt giỏi trong việc đưa người chơi vào trạng thái dòng chảy (flow). Dòng chảy (flow) mang lại cảm giác dễ chịu bởi vì người chơi đang học được một kỹ năng mới (hoặc củng cố một kỹ năng sẵn có).

- Khi viết các cốt truyện tuyến tính, chúng ta có thể học được rất nhiều từ vài thế kỷ qua. Aristotle cho chúng ta biết rằng câu chuyện nên là một chuỗi nhân quả đáng tin cậy được tạo ra bởi nhân vật chính, và câu chuyện phải có mở đầu, phần giữa và kết thúc. McKee nói rằng câu chuyện là về hình thức, câu chuyện là về sự thay đổi, và nhân vật (character) quan trọng hơn việc khắc hoạ tính cách (characterization). Campbell mang đến cho chúng ta hình thức cốt truyện Hành trình của Người hùng (Hero’s Journey), rất hữu ích khi viết các câu chuyện về những người hùng.

- Có một số cấu trúc cốt truyện phi tuyến tính khác nhau cho phép các lựa chọn của người chơi ảnh hưởng đến câu chuyện. Tất cả chúng đều có ưu điểm và nhược điểm riêng.

Chúc các bạn có một kỳ nghỉ cuối tuần thư thái, và hẹn gặp lại các bạn tại đây vào thứ Hai, ngày 3 tháng 8 lúc 12 giờ trưa giờ GMT.



# Level 11: Tổng quan dự án thiết kế

<p class="src">Nguyên tác: *Game Design Concepts*, Level 11: Design Project Overview, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/08/03/level-11-design-project-overview/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Bạn đã làm một game ngay trong ngày đầu tiên của khoá học này. Bạn chỉ mất vỏn vẹn 15 phút. Có lẽ nó không hay lắm. Đến thời điểm này, với hiểu biết hiện tại của bạn về các trạng thái dòng chảy (flow), vòng phản hồi và các loại quyết định, có lẽ bạn đã có thể chỉ ra những lý do *tại sao* nó lại không hay.

Bạn cũng đã làm thêm vài game khác sau game đầu tiên đó. Có thể bạn tự hào về một số game, và thấy ngượng ngùng với số còn lại. Nhìn lại, có thể bạn sẽ thấy một game mà trước đây mình *từng* tự hào, nhưng giờ nhận ra lẽ ra nó có thể làm tốt hơn. Hoặc cũng có thể không.

Dù thế nào đi nữa, bạn đã biết cách làm game rồi.

Vậy nên, hãy làm một game *hay* đi nào. Bạn đã có đầy đủ kiến thức và lý thuyết mình cần rồi.

Chúng ta sẽ dành một tháng tới để làm một game. Nếu bạn là sinh viên, khoảng thời gian đó nghe có vẻ dài kinh khủng, nhưng rồi bạn sẽ ngạc nhiên khi thấy nó trôi qua nhanh đến nhường nào. Nếu bạn đã có chút kinh nghiệm, khoảng thời gian đó nghe có vẻ *ngắn* một cách vô lý, nhưng tôi hứa là bạn sẽ xoay xở được. Đừng lo lắng; chúng ta sẽ đi từng bước một, xuyên suốt toàn bộ quy trình. Bạn sẽ không phải hoàn thành mọi thứ cùng một lúc. (Mà bạn cũng không nên làm thế. Game không được tạo ra theo cách đó.)

### Bài đọc

Hãy đọc phần sau:

- *Challenges for Game Designers*, Chương 11 (Targeting a Market). Trước đó trong khoá học này, chúng ta đã thảo luận về tầm quan trọng của việc thiết kế cho người chơi (trái ngược với thiết kế cho chính nhà thiết kế). Chương này đi sâu hơn vào chi tiết, đưa ra một số cân nhắc khi thiết kế game hướng tới nhóm nhân khẩu học mục tiêu hoặc sức hấp dẫn đối với thị trường đại chúng.

### Dự án thiết kế: tổng quan

Trong các lớp học trực tiếp của mình, tôi gọi đây là **dự án portfolio** – một game sau cùng sẽ được đưa vào portfolio thiết kế game của học viên như một cách thể hiện kỹ năng thiết kế game của họ. Bạn cũng có thể cân nhắc làm điều này, tuỳ thuộc vào hoàn cảnh và mục tiêu nghề nghiệp của bạn.

Mục đích của Dự án thiết kế là tích luỹ kinh nghiệm đưa một game đi trọn vẹn quy trình từ ý tưởng đến khi hoàn thiện. Vì lẽ đó, **đừng** chỉ đơn thuần bắt đầu từ một thiết kế có sẵn (chẳng hạn như một game bạn đã tạo trước đó trong khoá học này, hoặc một ý tưởng đã lởn vởn trong đầu bạn bấy lâu). Bạn còn nhiều thời gian – cả phần đời còn lại của bạn cơ mà! – để phát triển xa hơn các dự án hiện có của mình. Còn bây giờ, hãy thực hành *tất cả* các giai đoạn của việc thiết kế một game.

### Quy trình

Như bạn có thể đoán ra từ đề cương khoá học, quy trình chúng ta sẽ thực hiện sẽ diễn ra đại khái như sau:

- Đầu tiên, hãy tạo ra một vài ý tưởng cốt lõi cho game. Những ý tưởng này không cần phải đắp da đắp thịt chi tiết gì cả, chúng chỉ là những “hạt giống” đóng vai trò điểm khởi đầu. Bạn sẽ chọn lấy một ý tưởng để làm nền tảng cho Dự án thiết kế của mình.

- Tiếp theo, bạn sẽ tạo ra các cơ chế cốt lõi của game. Game lúc này chưa cần hoàn chỉnh với mọi chi tiết được trau chuốt đầy đủ, nhưng phải đạt đến mức bạn có thể bắt đầu tự chơi một mình (ngay cả khi bạn phải tự bịa thêm rất nhiều luật chơi trong lúc chơi). Bạn sẽ tự chơi game của mình một cách riêng tư, chỉnh sửa nó cho đến khi có được một bộ luật chơi hoàn chỉnh.

- Sau đó, bạn sẽ mời một vài người bạn thân, người nhà, người tâm giao hoặc các học viên khác của khoá học này tham gia. Hãy chia sẻ dự án với họ, chơi game cùng họ và lấy phản hồi. Mấu chốt ở đây là tìm xem phần lõi của game có chút thú vị nào không (nếu không, bạn có thể làm lại từ đầu với một trong các ý tưởng khác của mình hoặc sửa đổi ý tưởng hiện tại rồi thử lại). Nếu ngay từ đầu việc chơi đã không mang lại chút cảm giác thú vị kỳ diệu nào, thì cảm giác đó khó lòng xuất hiện về sau – thà từ bỏ một ý tưởng từ sớm rồi thử lại còn hơn là lãng phí hàng đống thời gian vào thứ vốn dĩ sẽ không hiệu quả. Ý tưởng thì rẻ, hiện thực hoá mới đắt; hãy hành động sao cho tương xứng.

- Khi phần lõi của game đã vận hành trơn tru và đáp ứng được các mục tiêu thiết kế, đó là lúc đi vào chi tiết. Hãy đảm bảo game có thể chơi được từ đầu đến cuối mà không cần nhà thiết kế phải có mặt để giải đáp thắc mắc hay đưa ra phán quyết tại chỗ. Hãy đưa game tới mức có một bộ luật chơi hoàn chỉnh, không có ngõ cụt hay lỗ hổng nào khiến ván chơi bị đứng hình vì người chơi không biết chuyện gì xảy ra tiếp theo. Bạn sẽ playtest với những người chơi mới chưa từng thấy game bao giờ, và quan sát họ từ xa để xem họ làm gì.

- Một khi đã tự tin rằng game của mình vững vàng, bạn sẽ thử sức với “blindtesting” – một buổi playtest mà bạn hoàn toàn không có mặt. Bạn sẽ đưa game cho một số người khác đồng ý chơi thử và gửi phản hồi lại. Cách này mô phỏng sát nhất điều kiện thị trường thực tế, nơi người mua một game không tiếp xúc trực tiếp với nhà thiết kế game đó, và họ phải tự mình tìm cách chơi.

- Sau khi mọi chi tiết trong game đã hoàn tất, đã đến lúc tinh chỉnh những thứ nhỏ nhặt. Hãy đảm bảo game đạt được sự cân bằng – tức là không có lỗ hổng chiến thuật nào quá bá đạo, và mọi người chơi đều cảm thấy mình có cơ hội thành công hợp lý.

- Cuối cùng, khi game gần hoàn thiện và các cơ chế đã ổn định, bạn sẽ cân nhắc đến “giao diện người dùng” của game – phần thiết kế trực quan của các thành phần vật lý nhằm giúp game trở nên dễ chịu, dễ học và dễ chơi nhất có thể.

- Khi mọi thứ đã chốt xong, bạn sẽ dành một khoảng thời gian ngắn để chế tác thủ công các thành phần vật lý, làm phần hình ảnh và lắp ráp các thành phần ở dạng hoàn chỉnh cuối cùng.

Hãy nhớ rằng thiết kế game là một quá trình lặp, và ở bất kỳ thời điểm nào trong quy trình, bạn cũng có thể tìm thấy lý do để quay lại các bước trước đó nhằm làm lại một thứ gì đó. Điều này hoàn toàn bình thường, và là chuyện đương nhiên sẽ xảy ra. Đây cũng là lý do tại sao thà khai tử một ý tưởng sớm còn hơn là từ bỏ nó muộn. Nếu thấy mình phải bắt đầu lại từ con số không, bạn sẽ có nhiều thời gian hơn nếu làm lại từ tuần đầu tiên (thay vì khởi động lại dự án vào tuần *cuối cùng*).

### Tạo ý tưởng

Hãy nhớ lại từ Level 4 rằng có rất nhiều cách để bắt đầu hình thành ý tưởng. Bắt đầu từ thẩm mỹ cốt lõi, hoặc một cơ chế cốt lõi. Bắt đầu từ chất liệu lấy từ các nguồn khác. Bắt đầu từ một câu chuyện. Và còn nhiều cách nữa.

Hôm nay, hãy bắt đầu tạo ra một vài ý tưởng. Hãy quan sát thế giới xung quanh bạn. Bạn thấy những hệ thống nào có thể biến thành các game tuyệt vời? Hãy mang theo một cuốn sổ tay bên mình bất cứ nơi đâu bạn đến trong vài ngày tới, và ghi lại mọi ý tưởng nảy ra trong đầu, bất kể thoạt nghe nó có ngớ ngẩn đến đâu.

Càng tạo ra nhiều ý tưởng, việc đó sẽ càng trở nên dễ dàng hơn.

### Các ràng buộc của dự án thiết kế

Tôi hoàn toàn có thể để mở toàn bộ dự án này, nhưng để giúp bạn bắt đầu, tôi sẽ đặt ra cho bạn một vài ràng buộc. Hãy nhớ rằng, ràng buộc chính là bạn của bạn.

**Nếu bạn chưa từng thiết kế một game hoàn chỉnh nào trước khoá học này, hãy tuân theo bộ ràng buộc sau.** Hãy tạo ra một board game, card game hoặc game xếp gạch (tile-laying game) (tức là game bắt buộc phải có bàn cờ, bộ bài hoặc các miếng gạch làm thành phần vật lý). Game có thể có nhiều hơn một trong các thành phần này, và có thể bao gồm thêm các thành phần khác ngoài chúng (chẳng hạn như xúc xắc hoặc quân cờ). Bạn có thể chọn bất kỳ chủ đề nào mình muốn, miễn là nó nguyên bản – không sử dụng IP (tài sản trí tuệ) có sẵn. Nói ngắn gọn, nếu sản phẩm của bạn vi phạm thương hiệu hoặc bản quyền của người khác, đừng làm. Chắc chắn bạn sẽ có lúc làm việc với IP của người khác ở nhiều thời điểm trong sự nghiệp của mình; hãy tận dụng cơ hội lần này để làm một thứ gì đó nguyên bản với IP *của chính bạn*.

![Vòng tròn xanh lá: mức dễ](img/greencircle.gif)

Tôi sẽ đặt thêm hai giới hạn nữa để giúp bạn. Thứ nhất, bạn **không được** làm game đố vui (trivia game), hay bất kỳ game nào khác phụ thuộc vào khối lượng nội dung khổng lồ (như *Trivial Pursuit*, *Pictionary*, *Apples to Apples*, hay *Cranium*). Điều này thuần tuý nhằm giữ cho phạm vi dự án của bạn ở mức gọn nhẹ; nếu bạn phải tạo ra 250 lá bài với các câu hỏi đố vui khác nhau trên đó, bạn sẽ còn lại rất ít thời gian để playtest các cơ chế game. Tôi cũng xếp các game bài sưu tầm (như *Magic: the Gathering* và *Pokemon TCG*) vào nhóm này, vì việc tạo ra một số lượng lớn lá bài tốn quá nhiều thời gian.

Thứ hai, bạn **không được** sử dụng cơ chế “đổ xúc xắc và di chuyển” (roll-and-move) dưới bất kỳ hình thức nào. Không tung xúc xắc rồi di chuyển quân cờ quanh đường đua. Không dùng bàn quay, con quay xúc xắc, rút bài hay bất kỳ thiết bị tạo số ngẫu nhiên nào khác để quyết định người chơi sẽ làm gì trong lượt của họ. Có một vài lý do cho lệnh cấm này. Thứ nhất, cơ chế này đã bị lạm dụng quá mức, và gần như không thể nào để bạn làm ra một game mà không mang lại cảm giác như bản sao của *Monopoly*, *Trouble*, *Sorry!*, *Chutes & Ladders*, hay vô số game khác dựa vào đây làm cơ chế cốt lõi. Thứ hai, cơ chế này về cơ bản đã đưa ra quyết định then chốt mỗi lượt thay cho người chơi, thành ra *game* thì đưa ra những quyết định thú vị còn *người chơi* thì không. Bằng cách tách rời chủ đích của người chơi khỏi kết cục của game, thường thì bạn sẽ tạo ra một game chơi không mấy thú vị (bất kể lúc thiết kế có vui đến đâu).

**Nếu bạn đã từng thiết kế một hoặc nhiều game hoàn chỉnh trước đây nhưng vẫn chưa cảm thấy mình là một nhà thiết kế game cứng tay, hãy tuân theo bộ ràng buộc sau.** Tuân thủ toàn bộ các ràng buộc Vòng Tròn Xanh ở trên. Ngoài ra, hãy thêm một trong các ràng buộc sau đây. Lựa chọn này là của bạn, hoàn toàn dựa trên lĩnh vực bạn quan tâm trong thiết kế game:

![Ô vuông xanh dương: mức vừa](img/bluesquare.gif)

- Thiết kế game của bạn sao cho nó có một câu chuyện lồng ghép chặt chẽ và có tính tương tác theo một cách nào đó. Bạn sẽ phải nghĩ cách kể một câu chuyện thông qua hành động của người chơi trong một board game, và cách tích hợp câu chuyện với các cơ chế game. Nếu bạn quan tâm chủ yếu đến RPG hoặc các hình thức kể chuyện khác, hãy chọn phương án này.

- Tạo ra một board game hợp tác thuần tuý cho hai người chơi trở lên, sao cho tất cả cùng thắng hoặc cùng thua như một đội. Điều này đầy thử thách vì nhiều lý do. Game phải cung cấp các hệ thống đóng vai trò phe đối lập, bởi bản thân người chơi không đối đầu lẫn nhau. Các game hợp tác thường gặp một vấn đề là một người chơi giỏi duy nhất có thể chỉ đạo tất cả những người chơi khác (vì suy cho cùng mọi người đang hợp tác mà), dẫn đến một trải nghiệm thẩm mỹ MDA mà ở đó hầu hết người chơi đều thấy chán vì họ chỉ đang làm theo lời bảo của người khác. Nếu bạn quan tâm đến các động lực (dynamics) xã hội của game, hãy chọn phương án này.

- Làm một game đối kháng trực diện hai người chơi có tính *bất đối xứng*: người chơi bắt đầu với tài nguyên, vị trí, năng lực không ngang bằng nhau, v.v… nhưng lại cân bằng dù rất khác biệt. Những game này không quá khó để thiết kế luật chơi cốt lõi, nhưng lại cực kỳ khó để cân bằng. Nếu bạn quan tâm đến khía cạnh kỹ thuật và toán học của thiết kế game và cân bằng game, hãy thử phương án này.

- Tạo ra một game để dạy bất kỳ chủ đề nào thường được giảng dạy ở bậc trung học phổ thông (tiền đại học). Việc dạy một kiến thức hẹp, cụ thể hay một khái niệm rộng là tuỳ ở bạn. Tất nhiên, thử thách ở đây là phải bắt đầu bằng một game hay và không để việc tập trung vào giáo dục cản trở điều đó. Nếu bạn quan tâm đến “serious games” (những game có mục đích khác ngoài giải trí thuần tuý), hãy thực hiện dự án này.

**Nếu bạn đã thiết kế nhiều game một cách chuyên nghiệp và tự coi mình là người dày dạn kinh nghiệm, hãy tuân theo bộ ràng buộc sau.** Bỏ qua tất cả những điều ở trên. Bạn phải tạo ra một board game sử dụng cơ chế “đổ xúc xắc và di chuyển” (roll-and-move) làm hoạt động gameplay chính. **Nhưng hãy làm cho nó thật hay.**

![Kim cương đen: mức khó](img/blackdiamond.gif)

Cơ chế này đã bị lạm dụng quá mức trong game. Nó cũng tạo ra sự tách rời giữa quyết định của người chơi và hành động mà người chơi thực hiện trên bàn cờ. Do đó, việc thiết kế một game sử dụng cơ chế này theo cách mang lại cảm giác mới mẻ, độc đáo và lôi cuốn là cực kỳ thử thách. Nhưng tôi chắc rằng nếu bạn đã đi đến tầm này trong sự nghiệp, bạn đủ sức chinh phục thử thách đó.

### Nếu tôi không muốn làm board game thì sao?

Một số bạn bày tỏ sự hứng thú mạnh mẽ với board game và đang nóng lòng muốn bắt tay vào làm. Đừng để tôi cản bước bạn. Hãy nhận ra rằng bạn nằm trong số ít may mắn đấy.

Một số bạn vẫn hứng thú với việc làm video game hơn. Tôi xin nhắc bạn rằng phần lớn thời gian bạn bỏ ra để làm một video game sẽ dành cho việc tạo tài nguyên đồ hoạ và viết mã lập trình, và nếu bạn muốn học *thiết kế game* thì bạn nên chọn một hoạt động mà phần lớn thời gian của bạn được dành cho việc *thiết kế game*. Các nguyên lý và khái niệm của thiết kế game hầu như giống nhau, dù bạn làm việc với bìa cứng hay mã code, vì vậy nếu bạn có kỹ năng thiết kế video game thì bạn hoàn toàn có thể dùng chính những kỹ năng đó để làm một board game.

Một số bạn bày tỏ sự quan tâm đến việc tạo ra các game nhập vai trên bàn (tabletop RPG). Tôi xin nhắc bạn rằng việc đánh giá thiết kế của một RPG rất lắt léo, vì một GM (người quản trò) và nhóm người chơi đủ khéo léo có thể cứu vãn một hệ thống yếu kém (hoặc ngược lại, những người chơi thiếu kinh nghiệm có thể phá hỏng một hệ thống hoàn hảo). Điều này sẽ khiến việc playtest trở nên khó đánh giá hơn nhiều, nên bạn sẽ thấy việc thực hành trên một dự án board game trước là rất hữu ích. Lưu ý rằng ranh giới giữa board game và RPG đã mờ đi trong vài năm gần đây, với những board game nặng tính tự sự như *Android* và những RPG nặng tính cơ chế như *D&D 4th Edition*.

Một số bạn có thể gặp thêm các ràng buộc ngoài đời thực. Bạn có thể bị hạn chế về ngân sách, nên không thể chi quá một khoản tiền nhất định cho bản mẫu của mình. Bạn có thể sống ở một vùng xa xôi nơi vật liệu làm bản mẫu khan hiếm, và bạn sẽ phải liệu cơm gắp mắm với những gì mình có. Bạn có thể có ít thời gian hơn bình thường để dành cho dự án, trong trường hợp đó bạn sẽ cần thiết kế một game có thời lượng chơi ngắn (để có thể playtest và lặp thường xuyên hơn trong thời gian ngắn hơn). Nếu bạn có những ràng buộc trong cuộc sống ảnh hưởng đến dự án này, hãy coi chúng là một phần của dự án. Một nhà thiết kế không nên phàn nàn rằng mình thiếu nguồn lực để làm ra game mình muốn; thay vào đó, họ nên tìm cách làm ra *game hay nhất có thể* với những nguồn lực mình đang có.

### Bài chơi về nhà

Tôi yêu cầu bạn ba việc:

- Hãy bắt đầu tạo ra các ý tưởng cho Dự án thiết kế của bạn ngay bây giờ, dựa trên các ràng buộc ở trên. Như tôi đã đề cập trước đó, hãy lưu giữ chúng trong một cuốn sổ tay hoặc nơi nào đó không bị thất lạc, và luôn mang theo bên mình để có thể viết ra ý tưởng ngay khi chúng nảy ra.

- Trước **12 giờ trưa giờ GMT, Thứ Tư ngày 5 tháng 8**: hãy xem lại các ý tưởng của bạn và đăng ba ý tưởng tâm đắc nhất lên [diễn đàn](http://gamedesignconcepts.aceboard.com/). Lưu ý rằng hạn này sớm hơn một ngày so với thường lệ, nhằm dành thời gian cho việc góp ý phản hồi.

- Trước **12 giờ trưa giờ GMT, Thứ Năm ngày 6 tháng 8**: hãy đọc bài đăng của hai người khác cùng trình độ với bạn, và đưa ra nhận xét mang tính xây dựng về ý tưởng của họ. Nếu bạn đăng bài ở nhóm Ô Vuông Xanh Dương hoặc Kim Cương Đen, hãy nhận xét thêm cho ba người khác ở bậc trình độ thấp hơn bạn. **Nếu bạn thấy bài đăng nào chưa có phản hồi, hãy trả lời những bài đó trước, để mọi người ai cũng có ít nhất một vài phản hồi.**

Bạn cũng có thể sử dụng Twitter (kèm thẻ #GDCU) để xin phản hồi ngay lập tức cho các ý tưởng ngay khi chúng vừa nảy ra trong đầu bạn.



# Level 12: Tự playtest một mình

<p class="src">Nguyên tác: *Game Design Concepts*, Level 12: Solo Testing, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/08/06/level-12-solo-testing/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Đến thời điểm này, bạn đã có một vài ý tưởng và một vài phản hồi. Cũng như nhiều việc khác trong cuộc sống và trong thiết kế game, bạn có thể ngồi đây mãi mãi để ngẫm xem đâu là lựa chọn tốt nhất… nhưng đến một lúc nào đó, bạn sẽ cần bắt tay vào hành động hướng tới mục tiêu của mình. Hãy chọn một hướng đi và theo đuổi nó, ngay cả khi đó chưa chắc đã là hướng tốt nhất. Hãy tin rằng bạn sẽ có thể sử dụng quá trình lặp để sửa chữa bất kỳ sai lầm nào mắc phải dọc đường.

Hôm nay tôi muốn đề cập đến khái niệm tổng quát về playtest. Như chúng ta sẽ thấy, có rất nhiều loại playtest khác nhau, và việc phân biệt được chúng là rất quan trọng để tận dụng tối đa thời gian của chúng ta.

### Bài đọc

Hôm nay không có bài đọc nào khác ngoài bài viết blog này. Hãy dành thời gian lẽ ra bạn dùng để đọc bài vào việc thực hiện Dự án thiết kế của mình.

### Các loại playtest khác nhau

Từ “playtest”, cũng giống như từ “game”, bị dùng tràn lan và có thể mang nghĩa khác nhau đối với những người khác nhau. Nhìn chung, thuật ngữ này bao trùm bất kỳ hoạt động nào mà bạn chơi một game đang trong quá trình phát triển nhằm mục đích cải thiện nó. Nhưng các buổi playtest khác nhau có thể có những mục tiêu khác nhau, và điều quan trọng là bạn phải biết mục tiêu của mình là gì trước khi bắt tay vào làm bất cứ điều gì.

Ở đây tôi sẽ dùng thuật ngữ hơi thoáng một chút, nên trong trường hợp này các khái niệm quan trọng hơn những cái nhãn mà tôi đặt cho chúng.

*Kiểm thử lỗi (hay Đảm bảo chất lượng - QA)*

Mục đích của QA là tìm ra những sai lệch trong cách vận hành của game so với thiết kế của nó. Yếu tố “vui” không nằm trong phương trình này. Nếu nhà thiết kế quy định rằng game phải làm điều A nhưng thực tế nó lại làm điều B (ngay cả khi điều game *đang* làm có thể hay hơn), thì đó vẫn là một lỗi (bug) cần được xác định.

Thông thường, chúng ta nghĩ kiểm thử lỗi là việc dành riêng cho video game. Board game cũng có một loại kiểm thử tương ứng, với mục đích là tìm ra các lỗ hổng trong luật chơi và các ngõ cụt trong gameplay – những khoảng trống trong game mà nhà thiết kế chưa tính tới.

*Kiểm thử nhóm tập trung (Focus Testing)*

Trong một buổi kiểm thử nhóm tập trung, bạn tập hợp những người chơi thuộc nhóm nhân khẩu học của khán giả mục tiêu nhằm xác định mức độ đáp ứng nhu cầu của game đối với họ. Việc này thường được thực hiện cho mục đích tiếp thị, nhưng nếu có sự tham gia của các nhà thiết kế game, nó cũng có thể giúp làm cho game trở nên thú vị hơn đối với nhóm nhân khẩu học cụ thể đó.

*Kiểm thử tính khả dụng (Usability Testing)*

Trong một buổi kiểm thử tính khả dụng, người chơi được giao cho những nhiệm vụ cụ thể để hoàn thành nhằm xem liệu họ có hiểu cách điều khiển game hay không. Việc này được thực hiện thường xuyên trong ngành công nghiệp phần mềm nói chung để đảm bảo một phần mềm dễ học và dễ sử dụng. Video game cũng có thể tận dụng phương pháp này, và kết quả từ kiểm thử tính khả dụng có thể được dùng để thay đổi cơ chế điều khiển hoặc chỉnh sửa các màn chơi đầu tiên nhằm hướng dẫn các thao tác điều khiển đó hiệu quả hơn.

Trong board game, tính khả dụng còn quan trọng gấp bội, bởi không có chiếc máy tính nào phản hồi thao tác nhập liệu của người chơi thay cho bạn cả. Nếu bạn hiểu nhầm cách hoạt động của nhà cửa trong *Monopoly* và đặt chúng lên các ô Khí Vận (Community Chest), game sẽ không ngăn bạn lại. Bằng cách quan sát những người chơi đang cố gắng chơi game của bạn, bạn có thể học được rất nhiều về cách thiết kế các chi tiết vật lý khác nhau của game sao cho chúng dễ dùng và trực quan.

*Kiểm thử cân bằng (Balance Testing)*

Một game vui có thể nhanh chóng trở nên nhàm chán nếu tồn tại một lỗ hổng khai thác nào đó cho phép người chơi bỏ qua hầu hết các lựa chọn thú vị trong game. Nếu chỉ có một chiến thuật duy nhất có thể thắng và mọi chuyện chỉ còn là ai áp dụng chiến thuật đó giỏi hơn, thì game sẽ không thú vị bằng việc có nhiều con đường dẫn đến chiến thắng. Tương tự, nếu một người chơi có lợi thế rõ rệt so với những người khác, điều quan trọng là phải phát hiện ra điều đó để người chơi không cảm thấy game thiếu công bằng. Mục đích của loại kiểm thử này là xác định sự mất cân bằng trong game để nhà thiết kế có thể khắc phục.

*Kiểm thử độ vui (Fun Testing)*

Một game có thể dễ sử dụng, cân bằng và vận hành trơn tru nhưng vẫn chẳng có gì thú vị. Cái “yếu tố vui” khó nắm bắt đó có thể khó mà thiết kế một cách có chủ đích, nhưng khi mọi người chơi game, việc họ có thấy vui hay không lại hiện lên khá rõ ràng. Một số khía cạnh của game có thể vui hơn những khía cạnh khác, vì vậy việc tìm ra phần nào của game cần được giữ nguyên… chứ không chỉ phần nào cần thay đổi, cũng rất quan trọng.

Tất cả các hình thức kiểm thử này đều có một số điểm chung. Các phương pháp thực hành tốt nhất cũng tương tự nhau, nếu không muốn nói là giống hệt. Tất cả đều quan trọng đối với sự thành công của một dự án. Vậy tại sao lại phải phân biệt?

Lý do là mỗi loại phù hợp với những giai đoạn hoàn thiện khác nhau của một dự án. Mỗi loại kiểm thử có mục tiêu riêng, và bạn cần biết mục tiêu của mình là gì trước khi có thể đạt được nó.

### Trình tự thực hiện

Khi nào bạn nên thực hiện loại playtest nào? Bạn thực hiện chúng theo trình tự nào? Điều này phụ thuộc rất nhiều vào dự án cụ thể của bạn, nên một phần sẽ tuỳ thuộc vào phán đoán của bạn với tư cách là nhà thiết kế. Tuy nhiên, vẫn có một số quy tắc ngón tay cái.

- Ngay từ rất sớm trong dự án, bạn cần đảm bảo dự án sẽ đáp ứng các mục tiêu thiết kế của nó (thường thì “mục tiêu thiết kế” là làm ra một game chơi vui). Kiểm thử độ vui là cần thiết để đảm bảo bạn không tốn hàng đống thời gian xây dựng trên một nền móng sai lầm. Nếu bạn đang làm game cho một thị trường cụ thể, kiểm thử nhóm tập trung cũng có thể được thực hiện ngay ở giai đoạn đầu, đơn giản là để hỏi khán giả mục tiêu xem một game với ý tưởng như vậy có nghe hấp dẫn với họ chút nào không.

- Một khi đã biết mình đang nắm trong tay một thứ có tiềm năng, bạn cần củng cố các cơ chế. Hãy thiết kế toàn bộ game, đảm bảo mọi chi tiết đều được giải quyết ổn thoả. Kiểm thử “lỗi”. (Lưu ý rằng kiểm thử lỗi trong các dự án phần mềm thường được thực hiện liên tục xuyên suốt dự án và tăng dần cường độ về cuối. Tuy nhiên, các game phi kỹ thuật số dễ “gỡ lỗi” hơn, và một “lỗi” có thể làm gián đoạn ngay lập tức buổi playtest, vì vậy điều quan trọng đối với chúng ta là phải có một bộ luật chơi hoàn chỉnh ngay từ đầu quy trình.)

- Khi game đã vui và thiết kế đã hoàn chỉnh, hãy chuyển dần từ kiểm thử độ vui sang kiểm thử cân bằng game. Đảm bảo tất cả các giá trị số học và năng lực của người chơi đều nằm ở mức bạn mong muốn.

- Khi game đã vận hành tốt và cân bằng, ở giai đoạn về cuối, bạn sẽ muốn suy nghĩ nhiều hơn về tính khả dụng của game. Khi thay đổi tính khả dụng, bạn không hề thay đổi bất kỳ cơ chế nào, mà chỉ thay đổi cách các cơ chế đó được thể hiện trực quan tới người chơi. Đây là một bước quan trọng nhưng thường bị bỏ qua. Nếu bạn từng gặp một game mà bạn chỉ có thể học cách chơi thông qua việc được người chơi khác chỉ dẫn (chứ không thể tự đọc luật chơi), đó chính là kiểu thất bại về tính khả dụng mà bạn muốn tránh trong các dự án của mình. Bạn cũng có thể thực hiện thêm kiểm thử nhóm tập trung vào thời điểm này, để đảm bảo chủ đề và các yếu tố hình ảnh của game thu hút được khán giả mục tiêu.

Như tôi đã nói, đây chỉ là những hướng dẫn mang tính định hướng. Chẳng hạn, nếu việc game của bạn được một nhóm nhân khẩu học cụ thể đón nhận nồng nhiệt là cực kỳ quan trọng, bạn có thể sẽ phải thực hiện kiểm thử nhóm tập trung xuyên suốt mọi giai đoạn của dự án. Đừng để trình tự này trở thành ông chủ sai khiến bạn.

### Các kiểu người playtest khác nhau

Cũng như có nhiều loại kiểm thử khác nhau, có nhiều kiểu người playtest khác nhau. Mỗi kiểu người playtest đều có điểm mạnh và điểm yếu riêng, và một số người sẽ quan trọng hơn đối với một số loại kiểm thử nhất định.

- Chính bạn. Bạn là người playtest giá trị nhất của chính mình. Đừng quên khả năng tự chơi game của bạn một mình. Bạn hiểu game của mình hơn bất kỳ ai.

- Các nhà thiết kế game khác. Nếu bạn đủ may mắn để quen biết cá nhân một số nhà thiết kế game giỏi khác, bạn có thể thực hiện những buổi kiểm thử cực kỳ hữu ích thông qua họ. Họ có khả năng phân tích phê bình game của bạn và đề xuất các giải pháp thiết kế. (Nếu bạn không quen biết nhà thiết kế chuyên nghiệp nào, có lẽ ít nhất bạn cũng có thể liên hệ với các học viên khác của khoá học này.)

- Bạn bè thân, người nhà và người tâm giao. Những người thân thiết sẵn lòng dành thời gian để chơi thử game của bạn rất hữu ích. Họ dễ tiếp cận và có thể thu xếp thời gian như một sự giúp đỡ dành cho bạn. Hãy trân trọng họ, và đừng lạm dụng lòng tốt của họ. Lưu ý rằng những người này có thể không thuộc bất kỳ nhóm nào khác, nên tuy họ rất tốt cho các đợt kiểm thử ban đầu, họ có thể không phù hợp cho các đợt kiểm thử chuyên sâu hơn về lỗi hay cân bằng vì họ có thể không biết phải tìm kiếm điều gì.

- Game thủ dày dạn kinh nghiệm. Những người chơi game lão luyện rất giỏi trong việc tìm ra các lỗ hổng khai thác và chiến thuật áp đảo trong một game, và họ rất phù hợp cho việc kiểm thử cân bằng.

- Người lạ hoàn toàn. Những người thuộc nhóm khán giả mục tiêu của bạn rất phù hợp cho kiểm thử nhóm tập trung và kiểm thử tính khả dụng, và họ đóng vai trò tối quan trọng khi kiểm thử độ vui. Tuy nhiên, việc tìm kiếm họ có thể hơi khó khăn, vì bản tính của đa số chúng ta không quen với việc cứ thế bước tới chỗ một người chưa từng gặp mặt và nhờ họ chơi thử một game. Chúng ta sẽ bàn thêm về vấn đề này trong những tuần tới.

### Trình tự mức độ thân quen

Nhìn chung, bạn sẽ muốn lần lượt đi qua các nhóm người playtest theo thứ tự từ thân quen nhất đến ít thân quen nhất. Hãy kiểm thử với chính mình trước, sau đó đến bạn bè thân, rồi đến những người quen hữu ích (vì họ là nhà thiết kế, game thủ, hoặc thuộc thị trường mục tiêu), và cuối cùng mới đến người lạ.

Nếu bạn cho người khác xem tác phẩm của mình quá sớm, nhiều khả năng nó vẫn đang ở trạng thái quá thô sơ với hàng loạt khiếm khuyết thiết kế và lỗ hổng trong luật chơi, làm lãng phí thời gian và gây ức chế cho họ, mà bạn thì muốn đối xử với những người playtest của mình tốt hơn thế. Ngoài ra, nếu bạn bắt đầu playtest với người lạ quá sớm trong quy trình, có thể bạn sẽ không nhận được phản hồi hữu ích – chẳng hạn, nếu bản mẫu game của bạn đang ở trạng thái sơ khai với phần hình ảnh và thành phần vật lý thô kệch, những người playtest có thể sẽ mải mê nhận xét về chất lượng tệ hại của các quân cờ đến mức không thể tập trung vào gameplay.

Đến đây, có thể bạn sẽ nảy ra ý định tự mình làm *toàn bộ* việc playtest, để không phải phụ thuộc vào người khác hay phải theo dõi lịch trình của họ. Trên thực tế, nhà thiết kế rồi sẽ trở nên quá gắn bó với chính dự án của mình và quá quen thuộc với các hệ thống của game đến mức họ có thể bỏ sót một số khiếm khuyết cực kỳ hiển nhiên. Nếu bạn giữ nguyên một nhóm người playtest đủ lâu, họ cũng sẽ mắc phải vấn đề tương tự. Bạn cần liên tục đưa vào những góc nhìn mới mẻ để quan sát game của mình xuyên suốt dự án.

### Chơi một mình

Trong giai đoạn đầu của việc playtest, khi bạn đang tự chơi game một mình, đây là một số điều bạn nên tìm kiếm:

*Game có đáp ứng các mục tiêu thiết kế của bạn không?*

Nó có vui không, ít nhất là đối với bạn? Tuy phần lớn thời gian bạn không phải là người playtest lý tưởng để đánh giá mức độ hiệu quả, nhưng nếu ngay cả bạn còn không thấy vui thì hầu hết những người khác có lẽ cũng sẽ không thấy vui.

*Có lỗ hổng nào trong luật chơi không?*

Một “lỗ hổng” (hole) là tình huống mà luật chơi đơn giản là không nói rõ phải tiếp tục như thế nào. Ví dụ, có thể một trong các luật của bạn quy định rằng quân đội của người chơi này có thể tấn công quân đội của người chơi khác, nhưng bạn lại chưa có luật để phân định kết quả cuộc tấn công đó. Chuyện gì sẽ xảy ra trong trường hợp này? Trên thực tế, điều xảy ra là người chơi sẽ ngồi thừ ra chờ đợi trong khi nhà thiết kế vắt óc nghĩ xem phải làm gì!

Lấy ví dụ, hãy xem xét bộ luật chơi sau cho trò Cờ Ca-rô (Tic-Tac-Toe) chơi trên bàn cờ ô vuông 4×4:

- Số người chơi: 2

- Mục tiêu: Tạo thành một đường thẳng gồm các ký hiệu của mình.

- Thiết lập: Vẽ một lưới ô vuông 4×4.

- Diễn biến ván chơi: Đến lượt mình, hãy đặt ký hiệu của bạn (“X” hoặc “O”) vào một ô trống.

- Phân định thắng thua: Nếu một trong hai người chơi trong lượt của mình có một hàng bốn ký hiệu giống nhau nằm trên một đường thẳng (ngang, dọc hoặc chéo), người đó thắng.

Nếu bạn thử chơi game này chỉ bằng cách làm theo đúng luật chơi, bạn sẽ nhanh chóng nhận ra mình thậm chí còn chẳng thể bắt đầu – chẳng có chỗ nào nói người chơi nào cầm quân X hay O, hay ai là người đi lượt đầu tiên! Để sửa lỗi này, bạn sẽ phải bổ sung quy định để xử lý tình huống đó. Ví dụ:

Thiết lập: Vẽ một lưới ô vuông 4×4. Chọn một người chơi đi trước, người này được giao ký hiệu “X”. Người chơi còn lại được giao ký hiệu “O”.

*Có ngõ cụt nào không?*

Một “ngõ cụt” (dead end) là một trạng thái game mà ở đó không có cách nào để tiếp tục ván chơi nữa, nhưng ván chơi vẫn chưa được phân định kết cục. Hãy xem xét bộ luật *4×4 Tic-Tac-Toe* đã chỉnh sửa ở trên. Giả sử cả hai người chơi điền kín tất cả các ô trên bàn cờ mà không ai giành chiến thắng. Tại thời điểm này, ván chơi không thể tiếp tục, vì luật quy định người chơi phải đặt ký hiệu của mình vào một ô trống. Không còn ô trống nào cả, nên người chơi không thể thực hiện lượt đi. Nhưng cũng không có sự phân định thắng thua nào, vì chưa người chơi nào thắng. Trong trường hợp này, một luật mới sẽ phải được thêm vào (chẳng hạn: trong phần phân định thắng thua, nếu không người chơi nào có thể thực hiện nước đi hợp lệ và chưa có ai thắng, thì ván chơi kết thúc với tỷ số hoà).

*Có luật chơi nào chưa rõ ràng không?*

Việc chúng ta mặc nhiên coi những gì nằm sẵn trong đầu mình là điều hiển nhiên, đến mức thường quên viết chúng xuống luật chơi, là chuyện rất tự nhiên. Hãy thử rà soát lại luật chơi của bạn và xem có điều gì mà bạn đang ngầm hiểu nhưng người chơi của bạn có thể sẽ không hiểu hay không.

*Có lỗ hổng khai thác luật chơi nào quá lộ liễu không?*

Có chiến thuật độc tôn nào giúp thắng game một cách dễ dàng không? Hãy cố tìm ra nó. Tự mình tìm ra và sửa nó sẽ đỡ ngượng ngùng hơn nhiều so với việc để những người playtest phát hiện ra (hoặc tệ hơn nữa, là người chơi của bạn phát hiện ra *sau khi* bạn đã phát hành game). Sự thiếu rõ ràng và các lỗ hổng khai thác thường khó nhận ra trong chính game của bạn; suy cho cùng, bạn đã cố thiết kế game này để nó không có vấn đề gì mà. Dù vậy, hãy nỗ lực một cách trung thực, và đôi khi bạn sẽ được đền đáp bằng việc phát hiện và sửa lỗi từ sớm (điều này giúp tiết kiệm *rất nhiều* thời gian về lâu dài, cho bạn thêm thời gian để lặp và cải tiến các phần khác trong thiết kế của mình).

Có thể bạn nghĩ rằng việc tìm kiếm lỗ hổng khai thác là việc để làm sau trong dự án khi cân bằng game. Đôi khi đúng là như vậy. Đó là vấn đề về mức độ. Nếu một lỗ hổng khai thác mạnh *đến mức* và lộ liễu *đến mức* nó ngăn cản các buổi playtest mang lại cho bạn thông tin thực chất về game, hãy sửa nó ngay bây giờ.

### Những khó khăn khi tự playtest một mình

Có một vài thứ rất khó để kiểm thử một mình:

- Các game nhiều người chơi thời gian thực, chẳng hạn như những game mà bạn phải đập tay lên lá bài hoặc hô đáp án nhanh hơn đối thủ.

- Các game thông tin ẩn, nơi mỗi người chơi nắm giữ thông tin mà chỉ riêng họ biết và việc giữ bí mật thông tin đó với đối thủ là rất quan trọng.

- Các game giao dịch, đàm phán và đấu giá, nơi mỗi người chơi phải định giá một vật phẩm, và những người chơi khác nhau có thể định giá mọi thứ khác nhau (và đặc biệt là khi người chơi có thể cố tình thổi giá lên cao hoặc đẩy chi phí của một vật phẩm trong phiên đấu giá chỉ để buộc đối thủ phải trả nhiều tiền hơn).

Đối với hai loại sau, bạn vẫn có thể tự chơi được, bằng cách đơn giản là giới hạn hành động của mình trong phạm vi những gì bạn nghĩ mình sẽ làm nếu ở vào hoàn cảnh của từng người chơi, khi chỉ biết những gì họ có thể biết một cách hợp lý. Một số người thấy việc này khó khăn hơn những người khác.

Câu trả lời đơn giản nhất ở đây là, vì mục đích của dự án này, đừng sử dụng những cơ chế mà bạn không thể tự kiểm thử một mình. Phương án thay thế là mời thêm một hoặc hai người chơi khác tham gia sớm chỉ riêng trong trường hợp này, sau khi bạn đã tự mình đẩy mọi thứ đi xa nhất có thể.

### Hãy để nó tự lớn lên

Các nhà thiết kế dày dạn kinh nghiệm thường nói về việc một game “tự tạo ra chính nó” – cứ như thể game có sự sống riêng, và nhà thiết kế chỉ đơn thuần là người dẫn dắt nó chứ không phải người tạo ra nó. Thoạt nhìn, điều này nghe thật kỳ lạ bởi thực tế, cái game chỉ nằm yên ở đó và chẳng làm gì cả trừ khi nhà thiết kế chơi nó hoặc thay đổi nó. Chuyện gì đang diễn ra ở đây vậy?

Tôi nghĩ điều *thực sự* đang diễn ra là việc sáng tạo một game là một quá trình học hỏi. Bạn có thể có một vài hình dung về nơi bạn muốn game của mình đi tới, nhưng phiên bản cuối cùng có thể sẽ rất khác so với những gì bạn hình dung ban đầu. Lý do nó thay đổi là vì lúc mới bắt đầu, bạn chưa biết nhiều về game của mình. Bạn có một vài ý tưởng cơ bản, nhưng bạn thực sự chưa biết các cơ chế sẽ tương tác với nhau ra sao, hay các động lực (dynamics) và thẩm mỹ thực tế sẽ như thế nào. Khi playtest, bạn học được nhiều hơn về cách các hệ thống trong game đang vận hành. Khi đã hiểu ra, bạn sẽ có khả năng dự đoán tốt hơn những tác động mà các thay đổi sẽ gây ra lên hệ thống.

Tuy nhiên, ngay lúc này, bạn chưa có kinh nghiệm đó… ít nhất là chưa có với *game này*. Tự playtest một mình là hành động khám phá đầu tiên của bạn. Trong quá trình khám phá, có thể bạn sẽ cảm thấy như thể game của mình *muốn* phát triển theo một hướng đi mới, cứ như nó có sự sống riêng vậy. Nếu bạn cảm thấy điều đó, hãy cứ lắng nghe game của mình. Hãy xem quá trình khám phá sẽ đưa bạn đến đâu.

### Bài chơi về nhà

Vì tính chất công việc ở giai đoạn này là làm một mình, bạn không cần phải đăng bất cứ thứ gì lên diễn đàn. Hãy làm việc một mình cho đến Thứ Hai, thời điểm chúng ta sẽ bắt đầu mời người khác tham gia.

Trước **12 giờ trưa giờ GMT, Thứ Hai ngày 10 tháng 8**, hãy **tạo một bản mẫu có thể chơi được** cho game của bạn. Bạn có thể thấy việc xem lại [mục nói về làm bản mẫu ở Level 4](https://gamedesignconcepts.wordpress.com/2009/07/09/level-4-the-early-stages-of-the-design-process/) là hữu ích. Hãy nhớ rằng bạn có thể làm ra một bản mẫu trong khoảng 15 phút – nó không cần phải đẹp và thậm chí chưa cần phải hoàn chỉnh (ngay lúc này), nhưng nó cần đạt tới mức bạn có thể ngồi xuống và tự chơi một mình.

Sau đó, hãy **tự chơi game đó một mình**, ít nhất một lần. Trong cuốn sổ tay ý tưởng của bạn, hãy ghi lại bất kỳ vấn đề nào bạn gặp phải hoặc những câu hỏi nảy sinh. Tin tôi đi, bất kể những thứ cần sửa có hiển nhiên đến đâu, bạn sẽ quên sạch chúng nếu không viết ra.

Cuối cùng, hãy **viết ra luật chơi** một khi game của bạn ít nhất đã phần nào chơi được. Việc này cũng là để bạn tự tham chiếu, kẻo bạn lại quên mất.



# Level 13: Chơi cùng các nhà thiết kế

<p class="src">Nguyên tác: *Game Design Concepts*, Level 13: Playing With Designers, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/08/10/level-13-playing-with-designers/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Là một nhà thiết kế, khả năng tự playtest các tạo tác của chính mình (điều bạn đã làm ít nhất một lần) là một kỹ năng quan trọng. Khả năng thiết lập các điều kiện để *người khác* playtest game của bạn, giúp bạn thu được thông tin hữu ích từ quỹ thời gian quý báu mình có, cũng quan trọng không kém (nội dung mà chúng ta sẽ đề cập trong tuần tới).

Còn một khía cạnh khác của việc playtest: khả năng playtest game của *người khác* và đưa ra phản hồi chất lượng. Tự thân điều này đã là một kỹ năng, và đáng ngạc nhiên là rất hiếm gặp. Chính sự khan hiếm này khiến nó trở nên giá trị. Cá nhân tôi đã nhận được nhiều cơ hội làm việc tự do thông qua đồng nghiệp, đơn giản vì họ biết tôi giỏi phát hiện ra các lỗ hổng trong thiết kế của họ. Đó là nội dung chúng ta sẽ bàn hôm nay: khả năng phân tích phản biện sản phẩm đang trong quá trình hoàn thiện của một nhà thiết kế đồng nghiệp.

### Bài đọc

Hãy đọc bài viết sau: “[Đưa ra lời phê bình – cái hay, cái dở, và cái tệ!](http://theclosetentrepreneur.com/giving-criticism-the-good-the-bad-and-the-ugly)”

Đây có thể không phải là một lớp học về cách đưa ra lời phê bình mang tính xây dựng, nhưng đó là điều tôi sẽ yêu cầu mọi người thực hiện. Rất nhiều khi trong các lớp học, học viên được yêu cầu đưa ra phản hồi và đánh giá lẫn nhau, nhưng lại không được trang bị công cụ để làm điều đó một cách hữu ích. Tôi nghĩ nhiều giáo viên hoặc giữ quan điểm rằng chỉ cần đưa ra phản hồi đủ nhiều lần thì mọi người sẽ tự giỏi lên (“trăm hay không bằng tay quen”), hoặc cho rằng các kỹ thuật phản hồi nên được dạy ở một lớp học khác (“tôi không thể lãng phí thời gian quý giá trên lớp cho chuyện đó”).

Bài viết này có thể không quá toàn diện, nhưng nó ngắn gọn, và sau khi tìm kiếm trên Google với từ khoá “constructive criticism” (phê bình mang tính xây dựng), đây là bài tôi thấy phù hợp nhất với những lời khuyên tôi thường đưa ra trong các lớp học của mình.

### Hệ thống trao đổi thời gian

Tại [Protospiel](http://www.protospiel.org/), một sự kiện tụ họp thường niên của các nhà thiết kế game phi kỹ thuật số, người tham gia được khuyến khích dành ra lượng thời gian playtest cho người khác tương đương với lượng thời gian họ nhận được. Ví dụ, nếu bản mẫu của bạn mất hai giờ để chơi và thảo luận, và cần bốn người chơi (không tính chính bạn), thì một buổi playtest duy nhất tiêu tốn tám giờ-người; để đổi lại buổi playtest đó, bạn được kỳ vọng sẽ bỏ ra tám giờ của riêng mình để playtest bản mẫu của người khác. Hệ thống này ngăn chặn tình trạng thiếu hụt (hoặc dư thừa) quá mức người playtest so với số lượng game, đồng thời tạo động lực để mọi người tôn trọng thời gian của nhau.

Hãy lưu ý rằng điều này đồng nghĩa với việc bạn có xu hướng dành nhiều thời gian chơi game của người khác hơn hẳn so với chơi game của chính mình. Thậm chí có thể nói rằng, xét trên sự chênh lệch thời gian đó, khả năng trở thành một người playtest giỏi còn quan trọng *hơn* cả khả năng tự thiết kế game của chính bạn.

Hãy ghi nhớ điều này khi bạn tiếp tục phần còn lại của khoá học. Bạn sẽ tiêu tốn một lượng lớn thời gian của người khác trong quá trình lặp lại và tinh chỉnh các thiết kế của mình. Vì vậy, hãy đối xử với những người playtest bằng sự tôn trọng. (Việc mời họ đồ ăn hay một hình thức đền đáp nào đó khác cũng hoàn toàn nên làm, nếu nằm trong khả năng của bạn.)

Nếu bạn đang học theo nhóm, việc playtest cùng các nhà thiết kế khác sẽ tương đối dễ dàng. Chỉ cần hẹn gặp các nhà thiết kế đồng môn của bạn. Hãy nhớ rằng bạn nên dành thời gian cho game của người khác nhiều hơn cho game của chính mình.

### Các bước tiếp theo sau khi tự thử nghiệm một mình

Tại thời điểm này của dự án, bạn hẳn đã có một bản mẫu chơi được của game cùng một bộ luật chơi. Bạn cũng đã tự playtest một mình ít nhất một lần, nhận diện được những vấn đề quá rõ ràng và đã lặp lại quá trình chỉnh sửa thiết kế. Bạn nên tiếp tục làm điều này cho đến khi thiết kế của bạn đạt đến mức bạn tự tin rằng có thể chơi trọn vẹn từ đầu đến cuối mà không cần phải thực hiện những thay đổi lớn nào nữa.

Một khi đạt đến điểm đó, mục tiêu của bạn sẽ chuyển từ “làm cho game này vận hành được” sang “đảm bảo cơ chế cốt lõi mang lại sự thú vị” (hoặc bất kỳ mục tiêu thiết kế nào khác của bạn, nếu không phải là “sự thú vị”). Ai sẽ là những người playtest tốt nhất để giúp bạn làm điều này?

Những người chơi thông thường (chẳng hạn như bạn bè và gia đình, hoặc thậm chí là người hoàn toàn xa lạ) chỉ hữu ích ở mức độ hạn chế tại giai đoạn này. Bằng cách quan sát họ, bạn có thể xác định xem họ có đang có khoảng thời gian vui vẻ hay không và liệu game của bạn có đang đạt được các mục tiêu thiết kế đề ra hay không. Tuy nhiên, nếu có vấn đề phát sinh, một game thủ thông thường sẽ không thể đưa ra cho bạn phản hồi hữu ích nào khác ngoài “nó tuyệt lắm” hoặc “nó tệ quá”. Việc xác định và sửa chữa các vấn đề sẽ hoàn toàn phụ thuộc vào chính bạn với tư cách là nhà thiết kế. Do đó, có thể sử dụng những người playtest thông thường nếu cần thiết, nhưng tính hữu ích của họ là có giới hạn.

Tốt hơn nhiều là hãy playtest cùng các nhà thiết kế game khác. Các nhà thiết kế game vừa có thể cho bạn biết liệu game có thú vị hay không, *vừa* có thể đưa ra gợi ý về việc các điểm bất ổn nằm ở đâu và có thể thay đổi điều gì để giúp game của bạn hay hơn. Bạn thường sẽ có những cuộc thảo luận tuyệt vời sau khi chơi xong, về thiết kế của riêng game bạn và đôi khi là về thiết kế game nói chung. Những cuộc thảo luận kiểu này rất quan trọng, và game của bạn có thể tiến bộ nhanh hơn nhiều nhờ chúng.

### Tìm kiếm người playtest là nhà thiết kế

Có một vài nơi để tìm kiếm các nhà thiết kế game khác.

Nếu bạn đủ may mắn để đang làm việc tại một công ty game (hoặc quen biết ai đó làm ở đó), có lẽ bạn đã quen sẵn một số nhà thiết kế mà bạn làm việc cùng thường xuyên. Trong trường hợp này, tìm kiếm những người playtest có kỹ năng là phần dễ dàng. Cái khó là các nhà thiết kế chuyên nghiệp thường bận rộn với công việc, và đơn giản là không có thời gian để giúp bạn. Bạn phải sắp xếp xoay quanh lịch trình của họ. Ngoài ra, hãy chuẩn bị sẵn sàng để trao đổi lại một thứ gì đó có giá trị. Về cơ bản, bạn đang nhờ một buổi tư vấn thiết kế game chuyên nghiệp. Đồng nghiệp của bạn có thể dành chính khoảng thời gian đó để làm việc tự do và kiếm được từ 40 đến 250 đô la Mỹ mỗi giờ, tuỳ thuộc vào kinh nghiệm của họ và tính chất dự án. (Tôi lấy những con số đó từ kinh nghiệm cá nhân và những gì tôi chắp nối được từ lời kể của đồng nghiệp về chủ đề này.) Nếu bạn đang xin thời gian của họ miễn phí, hãy sẵn sàng dành ra một lượng thời gian tương đương của chính bạn cho các dự án của họ trong tương lai. *Ít nhất* thì cũng hãy chuẩn bị tâm thế để tỏ lòng biết ơn sâu sắc.

Vậy nếu bạn không quen biết bất kỳ nhà thiết kế chuyên nghiệp nào thì sao? Có lẽ bạn đã đăng ký khoá học này theo nhóm cùng bạn bè. Đây chính là lúc nhóm của bạn phát huy tác dụng. Hãy liên lạc với bạn bè và sắp xếp một buổi gặp mặt trong thời gian tới để tổ chức một phiên playtest. Hãy cùng chơi thử lần lượt từng game của mỗi người.

Nếu bạn tham gia khoá học này một mình và không quen ai khác, lựa chọn tốt tiếp theo là kiểm tra các [diễn đàn](http://gamedesignconcepts.aceboard.com/). Phần dưới cùng của diễn đàn, “Local Communities” (Cộng đồng địa phương), được lập ra đặc biệt để bạn có thể tìm thấy những người khác ở khu vực địa phương của mình. Nếu bạn chưa đăng ký trên diễn đàn (nhưng đã đăng ký trước cho khoá học), hãy làm điều đó ngay bây giờ – chỉ cần đảm bảo đăng ký bằng chính địa chỉ email bạn đã dùng để đăng ký khoá học (hoặc ít nhất là để lại đủ manh mối trong thông tin tài khoản diễn đàn để tôi tự nhận ra). Hãy hẹn qua diễn đàn để gặp nhau tại một địa điểm trung lập. Biết đâu đấy, đây có thể là khởi đầu cho một mối quan hệ hợp tác chuyên môn lâu dài.

Nếu bạn gặp khó khăn trong việc tìm người ở khu vực của mình trên diễn đàn, như một giải pháp cuối cùng, hãy đăng tác phẩm của bạn lên [wiki của khoá học](http://gamedesignconcepts.pbworks.com/) và kêu gọi người playtest trên diễn đàn. Có thể có những người khác cũng đang ở trong hoàn cảnh tương tự. Một lần nữa, nếu người khác sẵn lòng xem qua tác phẩm của bạn và đưa ra phản hồi, hãy đáp lễ và playtest tác phẩm của *họ*. Khi playtest tác phẩm của người khác theo cách này, hãy nhớ đưa cho họ hướng dẫn để lắp ráp một bản mẫu chơi được. Cách dễ nhất để playtest theo kiểu này là tự chơi thử một mình game của nhau. Một lựa chọn khác là sắp xếp một cuộc hẹn qua internet (sử dụng công cụ trò chuyện như IRC hoặc Skype) và cố gắng chơi từ xa theo thời gian thực (một số game sẽ dễ thực hiện theo cách này hơn những game khác).

### Trở thành một nhà thiết kế giỏi

Khi người khác playtest game của bạn, hãy ghi nhớ những điều sau:

- Game của bạn không hoàn hảo. Nếu game của bạn đã hoàn hảo, bạn sẽ không cần phải playtest.

- Sẽ luôn có các vấn đề. Mục tiêu của việc playtest là tìm ra và loại bỏ những vấn đề đó. Nếu tất cả những gì buổi playtest của bạn làm được chỉ là xác nhận rằng game của bạn hoàn hảo, thì bạn vừa lãng phí thời gian của chính mình và của tất cả mọi người.

- Việc phát hiện ra các vấn đề trong một buổi playtest quy mô nhỏ tốt hơn nhiều so với việc để chúng bị phát hiện sau khi game đã được in ấn và phát hành tới hàng triệu người chơi.

- Nếu một trong những người playtest của bạn tìm ra một vấn đề lớn trong game, họ đã tặng cho bạn một món quà tuyệt vời. Đừng tỏ ra thù địch hay phòng thủ; hãy đón nhận một cách nhã nhặn.

- Khi một vấn đề được người playtest chỉ ra, mục tiêu của bạn không phải là dùng lời lẽ để bảo vệ game của mình hay giải thích tại sao người playtest đó sai. Thứ nhất, ngay cả khi người playtest của bạn “sai” *thật*, điều đó có lẽ có nghĩa là rất nhiều người chơi khác cũng sẽ “sai” theo cách tương tự, và bạn không thể tự đóng gói mình vào trong hộp game để đi giải thích Tầm nhìn Vĩ đại của bạn cho từng người một. Thứ hai, người playtest đó rất có thể đã đúng – họ đang nhìn game của bạn qua đôi mắt mới mẻ, và nhiều khả năng có cái nhìn khách quan hơn về game.

- Nếu những người playtest thực sự chỉ ra được các vấn đề, phản ứng đúng đắn là ghi chép lại vấn đề đó vào sổ tay của bạn… và sau đó thảo luận về các mục tiêu thiết kế của bạn với những người playtest để bạn có thể nảy ra một vài ý tưởng về cách bảo toàn mục tiêu trong khi vẫn thay đổi được game.

- Không phải ai cũng khéo léo. Đôi khi mọi người sẽ nói những điều về game của bạn (hoặc thậm chí về cá nhân bạn) nghe cực kỳ khó nghe và đầy ác ý. Đôi khi mọi người sẽ chế giễu game của bạn, hoặc mỉa mai, mắng mỏ bạn vì một vấn đề trong thiết kế. Hãy nhớ rằng, bất kể nó được truyền đạt theo cách nào, đây vẫn là những nội dung cực kỳ hữu ích.

- Cần một người có bản lĩnh vững vàng để nghe một câu như “game của bạn tệ hại, đây là cái game dở nhất tôi từng chơi, và suy rộng ra thì *bạn* cũng tệ hại và chẳng khác gì đồ bỏ đi” mà vẫn có thể chân thành đáp lại: “Bạn vừa giúp tôi nhận ra một số lỗ hổng lớn trong game của mình. **Cảm ơn bạn.**” Đạt đến ngưỡng trưởng thành về mặt cảm xúc để có thể thực hiện một cuộc đối thoại như thế này nên là một trong những mục tiêu dài hạn của bạn với tư cách là một nhà thiết kế game. Bạn không nhất thiết phải làm được như vậy ngay lúc này. Tôi cũng chưa làm được. Nhưng tôi đã từng chứng kiến một cuộc trao đổi như thế từ một nhà thiết kế vĩ đại, và nó khiến tôi nhận ra mình còn phải đi một chặng đường dài đến nhường nào.

- Nếu nghe có vẻ như tôi đang lặp lại chính mình ở đây, thì đó là vì tôi đã chứng kiến chuyện này đổ bể thảm hại quá nhiều lần rồi, đến mức tôi nghĩ nó rất đáng để nhắc đi nhắc lại.

### Tổ chức một buổi playtest hiệu quả

Nếu bạn muốn những người playtest tiếp tục quay lại với các thiết kế tương lai của mình, hãy tôn trọng thời gian của họ hết mức có thể. Dưới đây là một vài điều cần cân nhắc:

- Trước khi cho người chơi khác xem game của bạn, hãy đảm bảo bạn đã nắm chắc luật chơi trong đầu để không cần phải tra cứu lại. Hãy thử tự giải thích toàn bộ luật chơi cho chính mình trước gương để chắc chắn bạn có thể làm được điều đó. Việc này sẽ tiết kiệm thời gian, nếu bạn chỉ mất vài phút để giải thích thay vì nửa tiếng đồng hồ.

- Nếu bạn đã biết trước có những vấn đề tồn tại (và bạn chỉ chưa có giải pháp) hoặc nếu bạn có những mục tiêu thiết kế cụ thể nào khác ngoài việc “làm ra một game thú vị”, hãy cho những người playtest biết trước điều này ngay từ đầu. Nó sẽ giúp họ nhận thức rõ hơn về các giải pháp tiềm năng.

- Hãy kết thúc buổi playtest sớm nhất có thể. Nếu bạn đã thu thập được nhiều thông tin hữu ích nhất có thể chỉ sau nửa giờ chơi, hãy dừng lại ở đó (ngay cả khi một ván game đầy đủ sẽ kéo dài tới ba tiếng). Hãy nhớ rằng mục đích của buổi playtest là để nhận diện các vấn đề, chứ không phải để “chơi game”. Nếu bạn không còn nhận diện thêm được vấn đề nào nữa, bạn đang lãng phí thời gian của tất cả mọi người.

- Hãy mang theo cuốn sổ tay playtest của bạn và ghi chép thật kỹ. Bạn *chắc chắn* sẽ quên mọi thứ đã diễn ra, bất kể kết quả playtest lúc đó có vẻ hiển nhiên đến đâu, vì vậy hãy đảm bảo ghi lại mọi mẩu thông tin mà bạn không muốn đánh mất.

### Trở thành một người playtest giỏi

Dưới đây là một số điều bạn nên ghi nhớ khi thử nghiệm game của người khác:

- Khi thử nghiệm, hãy dành cho nhà thiết kế và game sự tập trung trọn vẹn của bạn. Suy cho cùng, bạn cũng muốn người khác dành sự lịch thiệp tương tự cho game của mình mà.

- Đừng bỏ về giữa chừng trong một buổi thử nghiệm. Bên cạnh việc bất lịch sự, điều đó có thể làm sai lệch kết quả (không phải game nào cũng có thể xử lý ổn thoả khi có một người chơi rời đi). Tối thiểu, nếu bạn biết mình có quỹ thời gian hạn hẹp hoặc có thể bị gọi đi đột xuất giữa ván, hãy báo trước cho mọi người biết ngay từ đầu để họ có thể ứng phó phù hợp.

- Hãy chi tiết nhất có thể. Đừng chỉ nói rằng game “vui” hoặc “chán”, hãy cố gắng phân tích tại sao. Tại thời điểm này, bạn đã có đủ nền tảng kiến thức để đưa ra những phản hồi có giá trị. Hãy vận dụng các kỹ năng thiết kế của bạn!

- Hãy dành một khoảng thời gian sau ván chơi để thảo luận với những người playtest khác và nhà thiết kế. Hãy nói về trải nghiệm chơi của bạn, và cách nó liên hệ với các cơ chế.

- Hãy nhớ rằng có rất nhiều mục tiêu playtest khác nhau. Bạn đang chơi để xem game có thú vị không? Bạn đang chơi để giành chiến thắng? Hay bạn đang chơi để tìm ra lỗ hổng trong luật chơi? Hãy chơi cho phù hợp với mục tiêu đó. Chúng ta đã quá quen với việc chơi game theo phong cách cá nhân của mình, đến mức có thể khó nhớ ra rằng còn có những cách chơi khác. Hãy luôn ghi nhớ các mục tiêu của buổi playtest.

- Hãy lịch sự. Hãy tấn công *game* một cách không thương tiếc, nhưng đừng tấn công *nhà thiết kế*.

### Bài chơi về nhà

Tiếp tục hoàn thiện game của bạn từ buổi trước. Nếu game của bạn vẫn chưa đạt đến mức sẵn sàng để playtest cùng các nhà thiết kế khác, hãy tiếp tục tự thử nghiệm một mình cho đến khi đạt được điểm đó.

Bạn có thêm hai nhiệm vụ nữa.

Thứ nhất, trước 12 giờ trưa giờ GMT thứ Năm, ngày 13 tháng 8, **hãy sắp xếp một buổi playtest với các nhà thiết kế khác**. Bản thân buổi playtest đó nên diễn ra vào hoặc trước thứ Hai tuần tới (ngày 20 tháng 8).

Thứ hai, **hãy playtest game của người khác**. Hãy theo dõi số giờ-người đã bỏ ra trong buổi playtest game của chính bạn (không tính bản thân bạn), và dành ít nhất ngần ấy giờ của riêng bạn để giúp đỡ các học viên đồng môn khác.

### Phản hồi

Bạn có biết bài viết hay nào về việc đưa ra lời phê bình mang tính xây dựng, hoặc về việc playtest game với tư cách là một nhà thiết kế không? Hãy đăng chúng vào phần bình luận trên blog này, hoặc trên Twitter với thẻ #GDCU.



# Level 14: Chơi cùng những người không phải nhà thiết kế

<p class="src">Nguyên tác: *Game Design Concepts*, Level 14: Playing with Non-Designers, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/08/13/level-14-playing-with-non-designers/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Vào năm 2006 tại GDC, nhà thiết kế game và học giả Jesse Schell đã nói rằng kỹ năng quan trọng nhất của một nhà thiết kế là biết lắng nghe:

- Lắng nghe những người playtest của bạn. Họ có thể không phải là những nhà thiết kế chuyên nghiệp và những gợi ý của họ nghe có vẻ vô lý. Nhưng nếu họ phản ứng theo một cách nhất định với game của bạn, nhiệm vụ của bạn là tìm ra lý do tại sao.

- Lắng nghe game của bạn. Các game thường có vẻ như tự mang lấy một đời sống riêng một khi chúng đạt đến một độ phức tạp nhất định, và việc làm ra một game *tuyệt vời* quan trọng hơn là làm ra đúng game mà bạn *dự định ban đầu*.

- Lắng nghe chính bản thân bạn. Mỗi lần bạn đi theo trực giác của mình với tư cách là một nhà thiết kế, dù đúng hay sai, trực giác của bạn đều trở nên sắc bén hơn. (Nhân tiện, đây chính là lý do tại sao một người kỳ cựu 20 năm trong ngành sẽ là một nhà thiết kế game giỏi hơn một sinh viên đại học năm nhất mới vào nghề, bất kể mỗi người sở hữu bao nhiêu “tài năng thiên bẩm”. Không có đường tắt nào cả. Đây cũng là lý do tôi bắt các bạn làm nhiều game đến vậy trong suốt mùa hè này, để đưa các bạn lên một tầm cao mới nhanh nhất có thể.)

Hôm nay, chúng ta sẽ đề cập đến điều đầu tiên trong số này: lắng nghe những người playtest. Một khi bạn đã đạt đến một giai đoạn nhất định trong quá trình làm game, bạn sẽ muốn playtest với một số người mới – lý tưởng nhất là những người thuộc thị trường mục tiêu của bạn, những người đại diện cho đối tượng mà sau cùng bạn muốn họ sẽ chơi game của mình.

Việc playtest với các game thủ rất khác so với việc chơi cùng các nhà thiết kế game khác. Nếu làm đúng cách, phản hồi bạn có thể nhận được từ những người chơi thuộc nhóm khán giả mục tiêu thậm chí còn có ý nghĩa hơn cả phản hồi từ các nhà thiết kế game, bởi vì bạn đang được chứng kiến tận mắt cách mà game của bạn sẽ được trải nghiệm bởi chính kiểu người sẽ chơi phiên bản hoàn chỉnh sau này. Tuy nhiên, đây lại là một kỹ năng rất khác. Những người playtest không phải nhà thiết kế sẽ đưa ra một kiểu phản hồi khác, và bạn sẽ tốn nhiều công sức hơn một chút để tìm ra nguyên nhân gốc rễ của những vấn đề được phát hiện. Bạn phải tinh ý quan sát hơn nhiều.

### Bài đọc

Hôm nay không có bài đọc nào. Cũng như lần trước, nếu bạn biết bất kỳ bài đọc liên quan nào từng bắt gặp trước đây, hãy đăng nó dưới dạng bình luận cho bài viết blog này, hoặc trên Twitter với thẻ #GDCU.

### Những người biểu diễn đường phố

Bạn đã bao giờ xem một người biểu diễn đường phố chưa? Đó là một nhạc công, ảo thuật gia, nghệ sĩ tung hứng, diễn viên kịch câm, hoặc một người nào đó đang biểu diễn cho khán giả là những người qua đường. Những người này sống dựa vào tiền quyên góp từ người xem; họ không nhận được bất kỳ khoản thù lao nào ngoài số tiền mà những người lạ trên phố chọn đưa cho họ. Chính vì thế, họ có xu hướng rất giỏi trong việc làm hài lòng đám đông – nếu không làm được vậy, họ sẽ không có cái ăn.

Trong suốt tiết mục, khán giả hiển nhiên là đang chú ý đến người biểu diễn. Nhưng *người biểu diễn* thì đang chú ý đến điều gì? Lần tới khi bạn bắt gặp một trong những người này, đừng xem tiết mục, mà thay vào đó hãy quan sát người biểu diễn. Họ không tập trung vào bản thân hay tiết mục của mình theo cách mà khán giả đang làm (suy cho cùng, người biểu diễn đã thuộc nằm lòng tiết mục của mình rồi). Thay vào đó, họ đang quan sát *khán giả*. Họ đang tìm kiếm sự hứng thú và phấn khích nơi đám đông. Nếu thấy một phản ứng tích cực hay tiêu cực, họ sẽ điều chỉnh tiết mục của mình cho phù hợp ngay lập tức. Có thể đám đông cụ thể này thích các màn ảo thuật với đồng xu nhưng không thích bài tây, hoặc họ có vẻ thích nhạc blues hơn nhạc jazz, hay họ phấn khích với việc tung hứng những chiếc chùy hơn là những quả bóng. Kỹ năng quan trọng nhất của người biểu diễn là khả năng đọc vị khán giả.

Lưu ý rằng họ không bao giờ dừng tiết mục của mình lại để hỏi xem mọi người có đang thấy vui hay không. Họ biết điều đó thông qua việc quan sát. Họ không cần phải hỏi.

### Điều này thì liên quan gì đến thiết kế game?

Khi bạn playtest với những người không phải nhà thiết kế, vai trò của bạn tương tự như một người biểu diễn đường phố. Đừng chỉ đơn giản hỏi những người playtest xem game của bạn có vui không; họ có thể không trả lời được cho bạn, và nếu có, họ cũng có thể không đưa ra cho bạn một câu trả lời xác đáng hay chính xác. Thay vào đó, hãy *quan sát* những người playtest khi họ chơi, và ghi chép lại:

- Tư thế cơ thể của mọi người ra sao? Họ có đang chồm người về phía trước vì hứng thú không? Họ có đang ngả người ra sau vì buồn chán không? Họ có đang đứng bật dậy vì phấn khích không?

- Ánh mắt của mọi người đang hướng đi đâu? Họ có liên tục đảo mắt quét khắp bàn cờ không? Những người chơi có nhìn nhau không? Họ có nhìn bạn không? Hay họ đang nhìn ngó xung quanh khắp căn phòng, hoặc đếm những chấm li ti trên các tấm trần nhà?

- Mọi người đang thực hiện những kiểu nước đi nào? Họ đang chơi tấn công hay phòng thủ? Người chơi đang hợp tác và thương lượng, hay đang đâm sau lưng nhau?

- Những người playtest của bạn có đang chơi game theo đúng luật chơi không, hay họ đang chơi theo cách “sai”, vô tình phá luật hoặc quên mất các giới hạn? Những người playtest của bạn có bao giờ bị khựng lại và cần tra cứu thứ gì đó (hoặc hỏi một câu về luật chơi) không, hay họ đang đi theo dòng chảy (flow) của game một cách mượt mà?

- Những quan sát của bạn so sánh thế nào với các mục tiêu thiết kế của game? Game của bạn có đang đạt được các mục tiêu đề ra, hay đang bị hụt hơi?

Lưu ý rằng tất cả những điều này có thể thay đổi trong suốt một phiên chơi duy nhất. Bạn có thể thấy rằng một số phần nhất định trong game của bạn tạo ra nhiều sự cuốn hút hơn những phần khác. Mục tiêu của bạn trong suốt buổi playtest là quan sát những điều này.

### Chuẩn bị cho một buổi playtest với những người không phải nhà thiết kế

Những người không phải là nhà thiết kế đồng nghiệp đôi khi (không phải luôn luôn) ít khoan dung hơn với những bản mẫu quá thô sơ. Một game thủ thông thường, khi được đưa cho một xấp thẻ bìa viết tay và được hướng dẫn di chuyển những đồng xu trên một bàn cờ vẽ tay trên giấy vở, có thể sẽ tập trung quá nhiều vào chất lượng kém cỏi của các thành phần game đến mức họ gặp khó khăn trong việc suy nghĩ về các cơ chế game. Bạn có thể sẽ nhận được rất nhiều bình luận về việc thiếu hình ảnh minh hoạ hay bố cục bàn cờ, những thứ chỉ làm lãng phí thời gian của bạn – suy cho cùng, ở giai đoạn này bạn chỉ muốn nhận phản hồi về trải nghiệm chơi, chứ không phải phần đồ hoạ hoàn chỉnh. Chúng ta thậm chí còn chưa bắt đầu nói đến diện mạo của game cơ mà!

Nếu bạn đủ may mắn để tìm được một số người playtest có thể chấp nhận một bản mẫu thô sơ, thì bạn có thể không cần phải làm gì cả. Với tất cả những người còn lại, tại thời điểm này, việc bỏ ra một chút thời gian để tạo ra một số thành phần game tuy không nhất thiết phải *chất lượng cao*, nhưng ít nhất cũng đủ gần để trông như thật là điều rất đáng làm.

Giống như với bản mẫu thô của bạn, bạn không nên dồn *quá* nhiều thời gian vào việc chỉnh sửa các thành phần game ở bước này. Càng bỏ nhiều thời gian vào, bạn sẽ càng thấy khó khăn hơn (ít nhất là về mặt cảm xúc) để thực hiện những thay đổi lớn.

Làm thế nào để bạn tạo ra một bản mẫu trông đẹp hơn bản vẽ tay mà không tốn quá nhiều thời gian? Dưới đây là một vài mẹo nhanh:

- [Tìm kiếm hình ảnh trên Google](http://images.google.com/) là người bạn tốt của bạn. Nếu bạn muốn hình ảnh cho một số lá bài hoặc bàn cờ, hãy gõ vào một vài từ khoá tìm kiếm có liên quan. Sao chép và dán. Bạn có thể làm việc này chỉ trong vài phút. Hãy thoải mái “mượn tạm” hình vẽ của người khác.

- Đối với các thành phần cơ bản như quân cờ hay token, hãy sử dụng các chi tiết game từ những game có sẵn khác mà bạn có thể đang sở hữu (nếu bạn chưa có sẵn một bộ sưu tập những thứ này). Nó mang lại cho game một diện mạo chuyên nghiệp hơn đôi chút so với việc dùng nắp chai, đồng xu lẻ hay mấy mẩu xơ vải.

- Đối với các lá bài, bạn có thể tạo ra những lá bài trông khá ổn trong một chương trình như Powerpoint hoặc Visio mà không gặp quá nhiều rắc rối. Kích thước bài tiêu chuẩn là rộng 2 ½ inch và cao 3 ½ inch. Trên một tờ giấy chuẩn kích thước 8,5×11 inch, bạn có thể xếp vừa tám lá bài theo lưới 4×2 nếu đặt giấy nằm ngang, hoặc chín lá bài theo lưới 3×3 nếu đặt giấy nằm dọc. Hãy in ra trên giấy thường và chỉ cần dùng kéo cắt rời.

- Nếu bạn muốn các lá bài của mình dễ tráo và dễ cầm hơn, hãy sử dụng bọc bài bằng nhựa (thường được bán tại các cửa hàng game và đồ chơi sưu tầm để bảo vệ các lá bài sưu tầm như bài *Magic: the Gathering*). Hãy lồng một lá bài tiêu chuẩn nào đó vào bên trong (một lá bài *Magic* hoặc chỉ cần các lá bài từ một bộ bài Tây thông thường) để tạo ra mặt lưng bài đồng nhất, sau đó nhét mảnh giấy in của bạn vào phía trước.

- Đối với bàn cờ, việc in nó ra trên một hoặc nhiều tờ giấy là đủ ở giai đoạn này. Bạn có thể tạo một bàn cờ trong Powerpoint hoặc thậm chí trong một phần mềm đơn giản như MS Paint, sử dụng các đường thẳng cơ bản để vẽ ô vuông, công cụ văn bản để viết chữ hoặc số lên bàn cờ, và sao chép/dán hình ảnh từ các nguồn khác vào bất cứ nơi nào cần thiết hoặc mong muốn.

- Bạn có thể tìm thấy những công cụ khác mà mình thích dùng. Cứ tự nhiên đăng chia sẻ chúng tại đây nhé!

### Tổ chức một buổi playtest với những người không phải nhà thiết kế

Vì bạn sẽ dành rất nhiều thời gian để ghi chép và quan sát, có lẽ bạn sẽ thấy dễ dàng nhất nếu bạn không trực tiếp *chơi* game. Bạn có thể đóng vai một người chơi khi thử nghiệm với các nhà thiết kế khác, và hiển nhiên bạn sẽ đóng vai *tất cả* người chơi khi tự thử nghiệm một mình, nhưng trong kiểu thử nghiệm mà chúng ta đang nói đến hôm nay, bạn nên tránh tham gia chơi để có thể dồn toàn bộ sự chú ý vào cách những người playtest tương tác với game và với nhau.

Nếu trước đó bạn chưa làm, thì bây giờ bạn nên viết ra một bộ luật chơi chính thức. Hãy đưa luật chơi và các thành phần game cho những người playtest, lùi lại và tránh sang một bên. Hãy cho họ biết rằng bạn có mặt ở đó chỉ với tư cách là một người quan sát, *không phải* là một người chơi và *cũng không phải* là một nguồn tra cứu. Hãy hướng dẫn họ giả vờ như bạn không có mặt ở đó, và cứ tiếp tục như thể nhà thiết kế của game không hề ở trong phòng.

Những người playtest của bạn có lẽ sẽ thường xuyên quên mất điều này. Họ sẽ vấp phải một chỗ không rõ ràng trong luật chơi, và họ sẽ phải hỏi bạn để làm rõ. **Đừng trả lời ngay lập tức.** Thay vào đó, trước tiên hãy trả lời câu hỏi của họ bằng một câu hỏi ngược lại của chính bạn: “Nếu tôi không có ở đây, và các bạn phải tự đưa ra phán quyết, thì các bạn sẽ nghĩ thế nào?” Câu trả lời của họ có thể là câu trả lời đúng… hoặc có thể sai nhưng lại mang tính khai sáng rất cao. Dù thế nào đi nữa, nó cũng sẽ cho bạn biết cách người chơi có khả năng nhìn nhận game của bạn theo mặc định. Sau khi người chơi trả lời bạn, *lúc đó* bạn mới có thể đưa cho họ câu trả lời mà họ đang tìm kiếm. Nhưng đừng đánh mất cơ hội thu thập một mẩu thông tin giá trị trong quá trình đó.

Đôi khi những người playtest của bạn có thể sẽ không hỏi bạn, và họ sẽ đơn giản là bắt đầu chơi “sai”. Có lẽ mỗi người chơi đáng lẽ phải rút hai lá bài trong lượt của mình, nhưng họ chỉ rút một. Hoặc họ bỏ qua bước đầu tiên của mỗi lượt. Hoặc họ quên áp dụng hiệu ứng của một số ô cờ đang có trên bàn. **Hãy kiềm chế sự cám dỗ muốn ngăn họ lại.** Bạn sẽ thấy việc này cực kỳ khổ sở. Có rất ít thứ đau đớn bằng việc *ngồi nhìn mọi người chơi game của bạn sai với cách nó được thiết kế*. Tuy nhiên, đây rất có thể là cách mọi người sẽ chơi nếu bạn phát hành game của mình ngay tại thời điểm này, và đây là điều quan trọng bạn cần phải chứng kiến, để sau đó bạn có thể làm rõ lại luật chơi và các thành phần của game.

Còn một khía cạnh hữu ích khác của việc để mọi người chơi game “không chính xác”. Đôi khi bạn sẽ phát hiện ra, một cách khá tình cờ, rằng cách những người playtest đang chơi thực sự *hay hơn* cả luật chơi ban đầu của bạn. Hầu hết mọi người, ngay cả những người không phải nhà thiết kế, đều có một trực giác mạnh mẽ đối với việc chơi. Đôi khi, người ta sẽ vi phạm luật của một game bởi vì ở một mức độ bản năng, họ đang chơi theo một cách mà họ tin rằng sẽ thú vị hơn.

### Tìm kiếm người playtest không phải nhà thiết kế

Tin mừng đây: tìm kiếm những người playtest không phải nhà thiết kế dễ hơn nhiều so với tìm kiếm các nhà thiết kế game khác. Số lượng nhóm đối tượng trước trong dân số nói chung đông hơn nhóm đối tượng sau.

Đây là lúc bạn bè, gia đình và đồng nghiệp có thể trở nên hữu ích. Họ thường dễ để nhờ vả một việc giúp đỡ. Đối với nhiều người trong chúng ta, họ ở ngay tại địa phương và luôn sẵn sàng. Nếu bằng cách nào đó bạn không quen biết ai ở khu vực địa phương của mình (có thể bạn vừa mới chuyển đến), hãy coi đây chỉ là một động lực nữa để bước ra ngoài và gặp gỡ mọi người – cứ như thể vốn dĩ bạn chưa từng muốn làm điều đó vậy.

Hãy luôn nhớ rằng những người quen biết bạn thường ít có khả năng đưa ra những lời phê bình tiêu cực gay gắt. Họ có thể nói với bạn rằng đây là game hay nhất họ từng chơi, ngay cả khi không phải vậy, bởi vì đang có một mối quan hệ cá nhân bị đặt lên bàn cân mà đối với họ có lẽ quan trọng hơn kết cục của một dự án game nào đó. Nói cách khác, hãy lường trước việc một số người trong nhóm này sẽ là những kẻ nói dối trơ trẽn. Đây chính là lúc việc quan sát kỹ lưỡng họ phát huy tác dụng; việc nhận ra phần nào của game *thực sự* thú vị đối với những người này hoàn toàn phụ thuộc vào bạn.

### Bài chơi về nhà

Bài chơi về nhà của bạn vào thứ Hai vừa qua là sắp xếp một buổi playtest với các nhà thiết kế khác. Bạn có thể đã thực hiện buổi playtest này rồi, hoặc có thể bạn mới lên lịch để nó diễn ra vào cuối tuần, nhưng buổi playtest đó nên được hoàn tất trước 12 giờ trưa giờ GMT thứ Hai tuần tới, ngày 17 tháng 8.

Ngoài ra, trong dịp cuối tuần, bạn nên **sắp xếp một buổi playtest với những người không phải nhà thiết kế, để diễn ra *sau* buổi playtest với nhà thiết kế.** Buổi này có thể diễn ra vào bất kỳ thời điểm nào vào hoặc trước thứ Năm tuần tới (ngày 20 tháng 8), nhưng nó cần phải được *sắp xếp* (tức là bạn đã lên kế hoạch cụ thể với những người cụ thể) vào hoặc trước thứ Hai tuần tới (ngày 17 tháng 8).

Nếu thời gian cho phép, bạn có thể tiếp tục tổ chức thêm các buổi playtest bổ sung, với các nhà thiết kế hoặc những người không phải nhà thiết kế.

### Phản hồi

Bạn có biết bài viết hay nào về việc tổ chức các buổi playtest không? Bạn có công cụ yêu thích nào sử dụng máy tính để tạo ra các thành phần game chất lượng một cách nhanh chóng và dễ dàng không? Hãy đăng chúng vào phần bình luận trên blog này, hoặc trên Twitter với thẻ #GDCU.



# Level 15: Playtest mù

<p class="src">Nguyên tác: *Game Design Concepts*, Level 15: Blindtesting, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/08/17/level-15-blindtesting/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Khi game của bạn được playtest mà không có bạn (hoặc một nhà thiết kế game nào khác của game đó) trực tiếp có mặt để quan sát, quá trình đó được gọi là **playtest mù** (blindtesting). Đây chính là chủ đề chúng ta sẽ tìm hiểu hôm nay.

### Bài đọc

Hôm nay không có bài đọc nào cả. Như mọi khi, nếu bạn biết bài đọc nào liên quan mà bạn từng bắt gặp, hãy đăng nó vào phần bình luận của bài blog này, hoặc trên Twitter kèm thẻ #GDCU.

### Những thách thức của playtest mù

Như bạn có thể hình dung, playtest mù gặp phải rất nhiều vấn đề so với một buổi playtest do chính bạn trực tiếp điều phối:

- Khi không có bạn ở đó, bất kỳ trục trặc nào người chơi gặp phải đều trở thành vật cản chết người khiến họ không thể chơi hết game.

- Tệ hơn nữa, người chơi có thể hiểu sai luật chơi và cứ thế chơi tiếp. Nếu họ không nhận ra mình đang chơi “sai”, kết quả thử nghiệm của bạn có thể bị sai lệch, mà ngay cả những người thử nghiệm cũng chẳng hề hay biết.

- Phản hồi có độ biến thiên rất cao; hẳn đến giờ bạn cũng đã thấy một số nhóm playtest làm việc hiệu quả hơn hẳn những nhóm khác. Vấn đề này càng trầm trọng hơn khi bạn không có mặt và không thể đặt ra những câu hỏi đi đúng trọng tâm.

- Bạn không thể quan sát theo thời gian thực. Thông tin duy nhất bạn nhận được là những gì cả nhóm có thể thuật lại cho bạn sau khi mọi chuyện đã xong. Độ trung thực của thông tin thấp hơn nhiều so với khi bạn có mặt trực tiếp.

- Việc tổ chức một buổi playtest mù tốn nhiều thời gian hơn một chút. Bạn không thể đơn giản mang bản mẫu đến nhà một người bạn và chơi ngay lập tức. Bạn phải tìm cách đưa một bản sao game của mình đến tay những người thử nghiệm, và sau đó *bạn phải rời đi*. Tiếp đó, bạn phải chờ đợi trong lúc những người thử nghiệm chơi game của bạn, *theo lịch trình của họ*, rồi cuối cùng mới nhận lại được một vài kết quả. Ngay cả trong trường hợp tốt nhất, kết quả playtest mù cũng có thể mất một hoặc hai ngày mới quay về tới tay bạn, lâu hơn rất nhiều so với một buổi playtest trực tiếp mà bạn có thể tiến hành chỉ trong vài phút hoặc vài giờ.

Do đó, playtest mù bị giới hạn cả về loại thông tin nó có thể cung cấp lẫn khung thời gian để mang lại những thông tin đó.

### Tại sao lại phải playtest mù?

Nếu playtest mù có nhiều hạn chế đến vậy, tại sao phải bận tâm đến nó làm gì? Nó có ích lợi gì?

Đây là một kỹ thuật chúng ta mượn từ khoa học. Cách đây khá lâu, một số nhà nghiên cứu nhận thấy kết quả của một thí nghiệm sẽ khác đi nếu có mặt các nhà nghiên cứu trong phòng. Đôi khi, đối tượng thử nghiệm sẽ nói ra điều họ nghĩ là nhà nghiên cứu muốn nghe thay vì suy nghĩ thực sự của mình. Đôi khi, chính các nhà nghiên cứu lại vô tình phát ra những tín hiệu phi ngôn ngữ tinh vi mà cả họ lẫn đối tượng thử nghiệm đều không nhận thức được một cách có ý thức, nhưng lại làm sai lệch kết quả thử nghiệm. Chẳng hạn, nếu thí nghiệm là một cuộc thử nếm giữa hai loại nước ngọt hàng đầu, nếu các nhà nghiên cứu biết loại nào là loại nào và biết họ *muốn* người thử nghiệm chọn loại nào, họ có thể bỗng dưng thấy tất cả đối tượng thử nghiệm đều chọn “đúng” loại nước đó… nhưng chỉ vì các nhà nghiên cứu đang (vô tình) mách nước cho họ biết phải chọn gì!

Giải pháp cho vấn đề này là thứ được gọi là thí nghiệm **mù đôi** (double-blind), nơi cả nhà nghiên cứu lẫn đối tượng thử nghiệm đều không biết đáp án “đúng” là gì. Cách này loại bỏ nhiều nguồn gây thiên lệch vô tình, giúp kết quả thí nghiệm có giá trị xác thực hơn.

Các buổi playtest có rất nhiều điểm tương đồng với thí nghiệm khoa học. Trong cả hai trường hợp đều có một giả thuyết (“Tôi nghĩ game này vui”), một thí nghiệm được thiết kế (xây dựng một bản mẫu), thí nghiệm được tiến hành (buổi playtest), và kết quả được phân tích. Mục đích của cả hai đều là tìm hiểu thêm thông tin về cơ chế vận hành bên trong của hệ thống mà bạn đang nghiên cứu.

Theo đó, playtest mù là cách duy nhất để có được hình dung chân thực về việc game của bạn sẽ ra sao “ngoài đời thực” – tức là người chơi sẽ phản ứng với nó thế nào nếu họ vừa mua nó từ cửa hàng về và chơi lần đầu tiên, mà không có nhà thiết kế nào ngồi cạnh bàn để giải đáp thắc mắc.

### Khi nào nên playtest mù?

Bởi vì bạn thu được rất ít thông tin từ playtest mù, nó không phù hợp cho giai đoạn thử nghiệm sớm khi game của bạn còn ở trạng thái sơ khai (những người thử nghiệm nhiều khả năng sẽ vấp phải sự cố, không thể chơi tiếp, và bạn sẽ tốn rất nhiều thời gian chờ đợi chỉ để nhận ra một điều mà lẽ ra bạn có thể phát hiện nhanh hơn nhiều qua một buổi playtest trực tiếp). **Playtest mù phù hợp nhất ở gần cuối quá trình phát triển, khi bạn đã có mức độ tự tin cao vào game của mình**.

Mục đích của playtest mù là bắt ra những vấn đề không lộ diện rõ ràng mà bạn có thể đã bỏ sót trong các buổi playtest trực tiếp, bởi lẽ bạn đã vô tình làm sai lệch kết quả thử nghiệm khi nhiệt tình có mặt sẵn sàng để giải đáp câu hỏi. Ngay cả khi người playtest chẳng bao giờ phải hỏi bạn điều gì, chính nhận thức rằng bạn *có thể* giải đáp đôi khi cũng đủ khiến mọi người đủ bình tâm để đọc vượt qua phần luật chơi, trong khi ở hoàn cảnh khác có thể họ đã luống cuống và bỏ cuộc. Hoặc, có thể bạn đã buột miệng nói ra một mẩu thông tin then chốt nào đó khi giới thiệu game cho người chơi (“đây là một game đấu giá/trả giá”) mà thông tin đó chẳng hề được viết ở đâu cả, và nó giúp làm sáng tỏ rất nhiều điều bằng cách tạo sẵn một số hình dung định sẵn trong tâm trí người thử nghiệm. Khi không có bạn ở đó, bạn sẽ thấy các buổi playtest trực tiếp trước đó của mình chính xác đến mức nào, và có thể bạn sẽ tóm được một vài lỗi gây bất ngờ mà trước đây bạn chưa từng để ý.

### Playtest mù với ai?

Hầu hết các board game đều đòi hỏi nhiều người chơi. Vì những lý do thực tế, phần lớn các buổi playtest mù đối với những game thương mại chuyên nghiệp đều được thực hiện với các nhóm chơi game thường xuyên. Một số công ty lưu giữ danh sách các nhóm tình nguyện viên và gửi lời mời tới danh sách riêng này để tìm người playtest; sau đó họ sẽ gửi các bản sao thử nghiệm sớm của game để đổi lấy phản hồi. Đối với mục đích của chúng ta, cách này không giúp ích gì được, bởi hầu hết các bạn không làm việc tại một công ty như vậy và cũng không có sẵn một cơ sở dữ liệu tình nguyện viên để huy động ngay khi cần.

Lý tưởng nhất, buổi playtest mù của bạn nên được thực hiện với những người thuộc nhóm khán giả mục tiêu của game. Nếu bạn đang làm một game cho trẻ em, buổi playtest mù của bạn nên có sự tham gia của trẻ em trong độ tuổi mục tiêu (và có thể cả phụ huynh của các em). Nếu game của bạn được làm ra cho những người vốn đã là tín đồ của dòng Eurogame, bạn nên tìm một nhóm thường xuyên chơi thể loại game này. Và cứ thế.

Có một vài cách để tìm người playtest mù cho Dự án Thiết kế của bạn trong khoá học này:

- Mạng lưới xã hội của bạn gồm bạn bè, gia đình và đồng nghiệp. Những người này có thể ở ngay tại địa phương, hoặc họ có thể sống ở một thành phố khác hay thậm chí một quốc gia khác với bạn. Vì ít nhất là lần này bạn không cần phải có mặt trực tiếp, nên khoảng cách địa lý không phải là rào cản.

- Những người khác đang theo học khoá này. Nếu bạn đã có sẵn một nhóm playtest tại địa phương từng làm việc cùng trước đây, bạn có thể đăng lời kêu gọi trợ giúp trên Twitter hoặc trên [diễn đàn](http://gamedesignconcepts.aceboard.com/). Hãy đề nghị một cuộc trao đổi playtest mù: bạn sẽ playtest mù game của họ nếu họ đáp lễ bằng cách làm điều tương tự với game của bạn.

- Như một giải pháp cuối cùng, bạn có thể tìm ra bên ngoài khoá học này ở các diễn đàn thảo luận khác hoặc các cộng đồng tụ họp trực tuyến khác dành cho các nhà thiết kế board game và/hoặc người playtest, và xem liệu có phương thức nào để tuyển người playtest mù hay không.

### Cách thức playtest mù

Với các buổi thử nghiệm trực tiếp, bạn có thể cho phép mình hơi xuề xoà một chút. Có thể bạn vô tình để quên vài thành phần game ở nhà, hoặc một số luật chơi của bạn hơi mập mờ và cần được làm rõ thêm. Điều đó không lý tưởng, nhưng một buổi playtest gặp trục trặc vẫn có thể cứu vãn được khi có bạn ở đó. Với playtest mù, bạn không có được sự xa xỉ này, vì vậy bạn phải cực kỳ cẩn trọng để đảm bảo rằng những người thử nghiệm của bạn có mọi thứ họ cần nhằm thực hiện một buổi playtest chỉn chu cho game của bạn. Điều này bao gồm:

- Một bộ đầy đủ các thành phần của game. Hãy kiểm tra đi kiểm tra lại hai, ba lần để chắc chắn rằng bạn đã gom đủ mọi thứ người chơi cần vào chung một gói.

- Một danh sách liệt kê mọi thứ mà gói tài liệu của bạn cần phải có, để những người thử nghiệm có thể tự đối chiếu xem có thứ gì bị sót lại không (và nếu có thiếu, ít nhất danh sách đó cũng cho họ manh mối về thứ họ cần tự bổ sung để thay thế).

- Một bộ luật chơi hoàn chỉnh mô tả cách chơi. (Danh sách các thành phần có thể đơn giản là một phần nằm trong bộ luật chơi.)

- Một bộ hướng dẫn riêng về cách tiến hành buổi playtest mù. Có điều gì cụ thể mà bạn đang muốn người chơi thực hiện không? Bạn chỉ muốn xem liệu họ có thể chơi trọn vẹn từ đầu đến cuối game hay không? Bạn muốn biết liệu họ có thấy game thú vị không? Hay bạn muốn họ cố gắng tìm ra các kẽ hở trong luật chơi và những điểm mất cân bằng?

- Một bộ hướng dẫn cuối cùng về những việc cần làm sau khi kết thúc buổi playtest. Những người thử nghiệm nên liên hệ với bạn bằng cách nào (điện thoại, email, v.v.)? Họ nên kể gì cho bạn khi liên hệ – nếu bạn không đưa ra một danh sách câu hỏi để họ trả lời, bạn sẽ chỉ nhận được bất cứ điều gì họ tình cờ muốn kể, khiến kết quả thu về kém tập trung hơn nhiều so với mức đáng ra có thể đạt được. Hãy suy nghĩ kỹ xem thông tin nào sẽ hữu ích nhất đối với bạn, loại phản hồi nào quan trọng nhất với bạn… và hãy hỏi thẳng về những điều đó!

Làm thế nào để đưa gói game của bạn đến tay những người playtest? Nếu họ ở gần nơi bạn sống, việc đó đơn giản chỉ là mang bản mẫu đã chơi được của bạn đến và trao tận tay. Nếu những người playtest mù của bạn không ở gần, việc này sẽ đặt ra thêm nhiều thách thức. Bạn có hai lựa chọn ở đây.

Thứ nhất, bạn có thể gửi bản mẫu của mình cho họ qua đường bưu điện. Tuỳ thuộc vào nơi họ ở, riêng bước này thôi cũng có thể làm mọi thứ chậm lại đáng kể (chưa kể còn tốn kém hơn), vì vậy hãy lên lịch trình sao cho phù hợp. Nếu bạn muốn nhận lại bản mẫu của mình, hãy cân nhắc đặt kèm một phong bì hoặc gói gửi trả bên trong gói hàng chính, đã ghi sẵn địa chỉ của bạn và dán sẵn tem/trả trước cước phí.

Thứ hai, bạn có thể xử lý mọi thứ qua email. Hãy gửi các tệp tài liệu có thể in ra và lắp ráp thành một bản mẫu chơi được, đồng thời đính kèm hướng dẫn cách in mọi thứ. Hãy làm mọi cách có thể để giảm bớt khối lượng công việc mà phía người playtest phải tự làm. Suy cho cùng, bạn vốn đã đang xin thời gian của họ để playtest giúp rồi; việc bắt họ mất thêm một hoặc hai tiếng đồng hồ nữa để in và cắt từng tờ thẻ bài chẳng khác nào đổ thêm dầu vào lửa. Theo cùng tinh thần đó, hãy cố gắng giữ chi phí vật liệu ở mức thấp và tính sẵn có ở mức cao nếu bạn kỳ vọng người playtest mù tự chuẩn bị vật liệu. Chẳng hạn, đừng khăng khăng đòi in trên giấy bìa dày (thứ có thể đòi hỏi họ phải cất công ra tận tiệm in) khi mà in trên giấy thường cũng đã đủ dùng.

### Lập kế hoạch dự phòng

Trong thực tế làm nghề, các công ty game không bao giờ chỉ dựa vào một nhóm playtest mù duy nhất, mà phải dùng nhiều nhóm. Ngoài lý do hiển nhiên là thử nghiệm càng nhiều thì dữ liệu càng phong phú, còn có một vấn đề nữa là các nhóm playtest mù rất thiếu ổn định. Khi không có bạn ở cùng phòng, họ có thể mất một lúc lâu mới tổ chức được một buổi playtest, và thậm chí còn mất nhiều thời gian hơn nữa để phản hồi lại cho bạn. Một số nhóm có thể làm mất các thành phần game, hoặc quên bẵng mất trách nhiệm của mình, hoặc đơn giản là họ quá bận rộn với những việc khác trong cuộc sống nên game của bạn bị xếp xuống mức ưu tiên thấp hơn. Hoặc cũng có thể bạn gửi game qua đường bưu điện và nó bị thất lạc. Trong khoá học này, khi tổ chức một buổi playtest mù, bạn có thể rơi vào tình huống ức chế khi phải chờ đợi những kết quả thử nghiệm mãi chẳng thấy đâu… hoặc ít nhất là chúng không đến kịp trong khung thời gian bạn đã tự đặt ra cho mình.

Bạn có ba lựa chọn để đối phó với rủi ro tiềm ẩn này. Phương pháp nào phù hợp nhất với hoàn cảnh cá nhân của bạn là tuỳ ở bạn chọn.

- Bạn có thể thiết lập nhiều nhóm playtest mù. Theo kinh nghiệm chung, ba nhóm là một con số khá an toàn. Bằng cách đó, nếu một hoặc hai nhóm không hồi âm, ít nhất bạn vẫn có *một vài* kết quả. (Lưu ý rằng nếu bạn đang thực hiện “trao đổi playtest mù” với các học viên khác trong khoá này, điều đó đồng nghĩa với việc bạn sẽ phải thử nghiệm ba dự án khác, vì vậy hãy chắc chắn rằng bạn có đủ thời gian cho việc này.)

- Bạn có thể chọn một người playtest mù mà bạn quen biết và tin tưởng là đáng tin cậy. Nếu bạn gửi game của mình cho một người bạn vốn rất ngăn nắp, có tổ chức và luôn giữ lời hứa, bạn có thể yên tâm rằng họ sẽ phản hồi lại đúng hẹn như đã nói.

- Bạn có thể chắp tay cầu may và hy vọng rằng sẽ không có chuyện xui xẻo nào xảy ra với mình. Phương pháp thứ ba này không được khuyến khích cho các dự án chuyên nghiệp.

### Bài chơi về nhà

Bài chơi về nhà của bạn vào thứ Năm vừa rồi là sắp xếp một buổi playtest với những người không phải nhà thiết kế. Có thể bạn đã thực hiện buổi playtest này rồi, hoặc có thể bạn mới chỉ lên lịch để tổ chức nó vào nửa đầu tuần này, nhưng buổi playtest đó cần phải được hoàn tất trước thứ Năm tuần này, ngày 20 tháng 8, lúc 12 giờ trưa theo giờ GMT.

Ngoài ra, bạn nên **tìm một nhóm playtest mù và sắp xếp một buổi playtest mù, diễn ra *sau* buổi playtest với những người không phải nhà thiết kế.** Nếu có thể, bạn nên lên kế hoạch để có được kết quả playtest mù vào hoặc trước thứ Năm, ngày 27 tháng 8.

### Phản hồi

Bạn có biết bài viết hay nào về playtest mù không? Khi tự mình tiến hành buổi thử nghiệm, hoặc từ trải nghiệm cá nhân của chính bạn nếu bạn từng làm việc này trước đây, bạn có đúc kết được mẹo hay thủ thuật hữu ích nào muốn chia sẻ không? Hãy đăng vào phần bình luận trên blog này, hoặc trên Twitter kèm thẻ #GDCU.



# Level 16: Cân bằng game

<p class="src">Nguyên tác: *Game Design Concepts*, Level 16: Game Balance, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/08/20/level-16-game-balance/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Khi các game thủ kỳ cựu hoặc các nhà thiết kế game chơi một game nào đó, nếu họ thắng quá dễ hoặc thua quá thảm, họ thường sẽ nhận xét về sự **cân bằng** của game. Thuật ngữ này rất quan trọng, nhưng tôi e rằng nó đang bị lạm dụng. Cũng giống như từ "vui" (fun), có nhiều loại cân bằng khác nhau, và việc hiểu cân bằng game là gì cũng như tại sao nó lại quan trọng chính là nội dung chúng ta sẽ tìm hiểu hôm nay.

Tại sao đến tận bây giờ chúng ta mới đề cập đến vấn đề này mà không phải sớm hơn (chẳng hạn như ngay từ lúc *bắt đầu* Dự án Thiết kế)? Như đã nói trước đó, việc cân bằng game tốt nhất nên để lại *sau khi* bạn đã có một bộ cơ chế cốt lõi ưng ý. Cân bằng một game mà bản thân nó còn chưa đáp ứng được các mục tiêu thiết kế chỉ là sự lãng phí thời gian, và khi bạn thay đổi các cơ chế cốt lõi, bạn sẽ lại phải cân bằng game từ đầu. Vậy nên chúng ta có mặt ở đây, với một sản phẩm đang hoàn thiện đã sống sót qua nhiều vòng playtest, và đã đến lúc đưa nó lên một tầm cao mới.

### Về tiến độ của khoá học này

Đến thời điểm này, qua các bình luận và một số bài đăng trên diễn đàn, tôi nhận thấy nhiều bạn đang bị chậm tiến độ. Xin nhắc lại rằng khoá học này đi với tốc độ khá nhanh, và tôi hiểu nhiều người tham gia có thể không có thời gian để dồn một trăm phần trăm sức lực vào đây. Về mặt tích cực, phần playtest trong quá trình thiết kế game có thể diễn ra nhanh hoặc chậm tuỳ ý; đối với các dự án làm vì đam mê cá nhân của bạn, thời gian có thể không quá gắt gao, vì vậy bạn cứ tiếp tục theo đuổi theo nhịp độ riêng của mình.

Nếu bạn vẫn theo kịp lịch trình thì thật tuyệt. Nếu bạn thấy việc tổ chức các buổi playtest và chỉnh sửa game tốn quá nhiều thời gian, gợi ý của tôi là bạn hãy làm ngay khi có thể, rồi tiếp tục theo dõi phần còn lại của khoá học chậm hơn lịch trình một chút. Tôi sẽ không gỡ bỏ nội dung này trong thời gian tới đâu, nên nó sẽ kiên nhẫn chờ bạn. Phần còn lại của khoá học sẽ tập trung vào Dự án Thiết kế và sẽ không có thêm bài chơi về nhà nào khác làm bạn phân tâm nữa.

Tuy nhiên, tôi khuyên bạn nên cố gắng đọc kịp các bài đọc trên blog này nếu có thời gian. Điều này sẽ giúp bạn hình dung được những gì cần lưu ý trong dự án của mình khi nhìn về phía trước, và tôi cũng có thể đăng các thông báo tại đây mà tôi muốn bạn nắm được.

### Bài đọc

Hôm nay không có bài đọc bổ sung nào. Ngay trong bài viết blog này đã có rất nhiều tài liệu rồi.

### Cân bằng game là gì?

Trong một game hai người chơi, nói rằng game đó "cân bằng" thường có nghĩa là người chơi này không có lợi thế bất công nào so với người chơi kia. Nhưng chúng ta cũng nghe thấy thuật ngữ này được dùng cho các game chơi đơn, nơi không có đối thủ nào khác ngoài chính bản thân game, và bất kỳ "lợi thế bất công" nào mà game có thể sở hữu thực chất chỉ được coi là một thử thách. Và rồi chúng ta có thể nói về từng lá bài riêng lẻ trong một game như *Magic: the Gathering* là "cân bằng" ngay cả khi mọi người chơi đều có quyền tiếp cận lá bài đó, nên nó không mang lại lợi thế cho riêng cá nhân nào. Chuyện gì đang xảy ra ở đây vậy?

Theo kinh nghiệm của tôi, khi nói về "cân bằng game", chúng ta thường đang nói đến một trong bốn điều sau. Ngữ cảnh thường sẽ làm rõ chúng ta đang nói đến điều nào:

- Trong các game chơi đơn, chúng ta dùng từ "cân bằng" để mô tả liệu mức độ thử thách có phù hợp với đối tượng người chơi hay không;

- Trong các game nhiều người chơi có tính **bất đối xứng** (tức là nơi người chơi không bắt đầu với vị trí và tài nguyên giống hệt nhau), chúng ta dùng từ "cân bằng" để mô tả liệu một vị trí xuất phát nào đó có dễ giành chiến thắng hơn vị trí khác hay không.

- Trong nội bộ một game, nếu có nhiều chiến thuật hoặc con đường dẫn đến chiến thắng có thể đi theo, chúng ta dùng từ "cân bằng" để mô tả liệu việc đi theo chiến thuật này có tốt hơn hay tệ hơn so với đi theo chiến thuật khác.

- Trong một hệ thống có nhiều đối tượng game tương tự nhau (như các lá bài trong trading-card game, vũ khí trong game nhập vai, v.v.), chúng ta dùng từ "cân bằng" để mô tả chính các đối tượng đó, cụ thể là liệu các đối tượng khác nhau có cùng tỷ lệ chi phí/lợi ích hay không.

Hãy cùng xem xét kỹ hơn từng khía cạnh này, và sau đó chúng ta sẽ điểm qua một số kỹ thuật thực tế để cân bằng game của bạn.

### Cân bằng trong game chơi đơn

*Trong các game chơi đơn, chúng ta dùng từ "cân bằng" để mô tả liệu mức độ thử thách có phù hợp với đối tượng người chơi hay không.*

Lưu ý rằng, chỉ bằng cách chơi game và tích luỹ kinh nghiệm với nó, đối tượng người chơi của bạn cuối cùng sẽ trở nên thành thạo hơn. Đây là một lý do tại sao các màn chơi sau của video game thường khó hơn các màn chơi đầu. (Hãy nhớ lại rằng một lý do khác là để lối chơi khớp với sự căng thẳng kịch tính trong cốt truyện.) Sự thay đổi độ khó theo thời gian trong một game duy nhất có một tên gọi: chúng ta gọi đó là **nhịp độ** (pacing).

Có một vấn đề hiển nhiên ở đây mà các nhà thiết kế game chúng ta phải đối mặt: làm sao chúng ta biết mức độ thử thách như thế nào là "phù hợp"? Chắc chắn rồi, chúng ta có thể nói rằng một game logic/giải đố dành cho người lớn có lẽ sẽ khó hơn một game tương tự dành cho trẻ nhỏ, nhưng ngoài điều đó ra… làm sao chúng ta biết được thế nào là quá dễ hay quá khó? Câu trả lời hiển nhiên là: playtest!

Tuy nhiên, lại có một vấn đề khác: không phải tất cả người chơi đều giống hệt nhau. Ngay cả trong một nhóm đối tượng mục tiêu hẹp, trình độ người chơi cũng phân bố theo hình chuông (bell curve), với một số ít người có kỹ năng rất cao và một số ít ở thái cực ngược lại. Trong các buổi playtest của bạn, làm sao bạn biết những người playtest của mình nằm ở đâu trên đường cong hình chuông đó? Nếu bạn mới bắt đầu, điều lý tưởng nhất cần làm là sử dụng *thật nhiều* người playtest. Khi bạn có hàng chục hoặc hàng trăm người đưa ra phản hồi về game của mình, bạn có thể hình dung khá rõ về các khoảng trình độ tổng thể. Khi tích luỹ thêm kinh nghiệm làm nhà thiết kế game, bạn sẽ cảm nhận tốt hơn về đối tượng người chơi của mình, và bạn sẽ cần ngày càng ít người playtest hơn mà vẫn thu được kết quả tốt tương tự. (Nếu bạn mới bắt đầu nhưng không có thời gian hoặc nguồn lực để tổ chức nhiều buổi playtest, đôi khi bạn có thể "chữa cháy" nếu phần nào biết được những người playtest của mình nằm ở đâu trên đường cong đó. Họ tự đánh giá kỹ năng của mình ở mức trên trung bình hay dưới trung bình, so với nhóm người chơi mục tiêu mà bạn đang làm game hướng tới?)

Ngay cả khi bạn đã nắm khá rõ cách điều chỉnh độ khó của game và biết đối tượng mục tiêu của mình nằm ở đâu, bạn sẽ chọn mức độ thử thách nào khi đối tượng người chơi rất đa dạng? Dù bạn làm gì đi nữa, game của bạn vẫn sẽ quá khó đối với một số người và quá dễ đối với những người khác, vì vậy đây có vẻ là một tình huống tiến thoái lưỡng nan. Nếu bắt buộc phải chọn một mức thử thách duy nhất, một quy tắc ngón tay cái là hãy nhắm vào phần giữa của đường cong, vì bằng cách đó bạn sẽ tiếp cận được nhiều người nhất (lượng khán giả rộng nhất có thể). Một cách khác để giải quyết vấn đề này là cung cấp sự hỗ trợ cho những người ở hai đầu mút của đường cong, bằng cách sử dụng nhiều mức độ khó, cơ chế chấp (handicaps), hoặc các bộ luật chơi thay thế để làm cho mọi thứ dễ hơn hoặc khó hơn.

### Cân bằng trong game bất đối xứng

*Trong các game nhiều người chơi có tính bất đối xứng (tức là nơi người chơi không bắt đầu với vị trí và tài nguyên giống hệt nhau), chúng ta dùng từ "cân bằng" để mô tả liệu một vị trí xuất phát nào đó có dễ giành chiến thắng hơn vị trí khác hay không.*

Những game đối xứng thực sự rất hiếm. Chúng ta thường nghĩ các game kinh điển như cờ vua và cờ vây là đối xứng, vì mỗi người chơi bắt đầu với bộ quân cờ giống nhau và chơi theo cùng một luật chơi, nhưng vẫn có một sự bất đối xứng: một người chơi được đi trước! Nếu bạn chỉnh sửa cờ vua sao cho cả hai người chơi bí mật viết nước đi của mình ra một mảnh giấy và sau đó các nước đi được thực hiện đồng thời, nó sẽ trở nên đối xứng hoàn toàn (và cách chơi sẽ rất khác).

Điều này gợi ra một câu hỏi thú vị: nếu game của bạn *có* tính đối xứng, bạn có cần phải lo lắng về cân bằng game chút nào không? Rốt cuộc thì cả hai người chơi đều bắt đầu với tài nguyên và vị trí xuất phát giống hệt nhau, nên theo định nghĩa, không người chơi nào có thể có lợi thế bất công. Điều này đúng, nhưng nhà thiết kế vẫn phải cân nhắc các loại cân bằng khác, đặc biệt là liệu có tồn tại một chiến thuật thống trị (dominant strategy) hay không. Chỉ đơn giản làm cho tất cả người chơi bình đẳng không giúp bạn thoát khỏi trách nhiệm này đâu.

Ngay cả khi game của bạn bất đối xứng, tại sao lại phải bận tâm cân bằng nó? Câu trả lời đơn giản là người chơi thường kỳ vọng rằng một game sẽ không tự động trao lợi thế hay bất lợi cho những người chơi nhất định, khi mọi yếu tố khác đều ngang nhau. (Bạn có thể phá cách với điều này. Ví dụ, card game *The Great Dalmutti* cố tình đặt người chơi vào các vai trò bất bình đẳng như một cách cho thấy cuộc sống vốn không công bằng; nhưng đó là một phần của game, và phần hướng dẫn cũng như cơ chế đã nỗ lực rất nhiều để thiết lập kỳ vọng của người chơi cho phù hợp. Còn nếu game của bạn không phá vỡ quy tắc này với một chủ đích cụ thể, bạn nên nghĩ cách làm cho nó cân bằng nhất có thể.)

Các game bất đối xứng, một cách tự nhiên, sẽ khó cân bằng hơn. Game càng bất đối xứng thì càng phải được playtest kỹ lưỡng hơn. Một trong những cách dễ nhất để kiểm chứng loại cân bằng này là tìm cách quy đổi tài nguyên của mỗi người chơi với nhau. Nếu bạn xác định được rằng trong quá trình chơi, một quả Táo luôn có giá trị bằng đúng hai quả Cam, thì người chơi bắt đầu game với một quả Táo sẽ cân bằng với người chơi bắt đầu với hai quả Cam.

Đôi khi, người chơi khác nhau đến mức không thể so sánh trực tiếp được. Một số game không chỉ cho người chơi tài nguyên và vị trí xuất phát khác nhau, mà còn áp dụng luật chơi khác nhau. Một số người chơi có thể có quyền tiếp cận độc quyền với một số tài nguyên hoặc kỹ năng nhất định. Một kiểu bất đối xứng phổ biến trong game là giao cho người chơi những mục tiêu khác nhau và xung đột lẫn nhau (ví dụ, mục tiêu của một đội là sống sót qua một số lượt nhất định và mục tiêu của đội kia là tiêu diệt đội thứ nhất trước khi hết số lượt đó). Càng khó thực hiện các phép so sánh trực tiếp giữa những người chơi, bạn càng phải playtest nhiều hơn để bù đắp.

### Cân bằng giữa các chiến thuật trong một game

*Trong nội bộ một game, nếu có nhiều chiến thuật hoặc con đường dẫn đến chiến thắng có thể đi theo, chúng ta dùng từ "cân bằng" để mô tả liệu việc đi theo chiến thuật này có tốt hơn hay tệ hơn so với đi theo chiến thuật khác.*

Người ta có thể thắc mắc, tại sao phải bận tâm về điều này? Nếu một game cho phép nhiều chiến thuật nhưng có một chiến thuật mạnh hơn hẳn những chiến thuật còn lại, chẳng phải việc khai thác chiến thuật tốt nhất cũng đồng nghĩa với việc người chơi đang cố gắng giành chiến thắng sao? Miễn là không có *người chơi* cá nhân nào có lợi thế bất công, chẳng phải việc game của bạn đơn giản là "ai tìm ra chiến thuật mạnh nhất thì người đó thắng" cũng ổn sao?

Vấn đề ở đây là, một khi chiến thuật thống trị bị phát hiện, những người chơi sắc sảo sẽ phớt lờ mọi chiến thuật kém tối ưu hơn. Mọi thứ trong game không thuộc về chiến thuật thống trị đó đều trở thành yếu tố nhiễu thừa thãi. Không có gì sai về bản chất nếu một game chỉ có một chiến thuật chiến thắng duy nhất, nhưng trong trường hợp đó, những chiến thuật kém tối ưu nên bị loại bỏ để làm cho game tinh gọn hơn. Nếu bạn đưa vào các lựa chọn kém tối ưu cho người chơi, chúng sẽ trở thành những quyết định giả (false decisions), bởi vì thực chất chỉ có một quyết định duy nhất (đi theo chiến thuật thống trị).

Vậy nếu việc đưa nhiều chiến thuật tiềm năng để chiến thắng vào game là đáng giá, thì game sẽ trở nên thú vị hơn nhiều nếu các chiến thuật đó cân bằng với nhau. Một lần nữa, phần lớn điều này phụ thuộc vào việc playtest. Trong trường hợp này, khi người chơi đang chơi thử game của bạn, hãy ghi chú xem liệu có chiến thuật nào dường như được sử dụng thường xuyên hơn những chiến thuật khác không, và chiến thuật nào thường giành chiến thắng. Nếu có nhiều vật phẩm để người chơi mua trong game, có món nào dường như luôn được mua từ sớm, trong khi những món khác hiếm khi hoặc chẳng bao giờ được dùng tới không? Nếu người chơi có nhiều lựa chọn hành động trong mỗi lượt, liệu người chiến thắng của mỗi buổi playtest có luôn là người chọn một hành động cụ thể nào đó nhiều hơn tất cả những người khác không?

Chỉ riêng việc playtest không phải là bằng chứng tự động khẳng định một chiến thuật cụ thể bị mất cân bằng, nhưng nó sẽ cho bạn những tín hiệu mạnh mẽ rằng một số khía cạnh của game cần được kiểm tra kỹ hơn. Đôi khi, người chơi sử dụng một chiến thuật nào đó vì nó hiển nhiên nhất hoặc dễ nhất chứ không phải vì nó tối ưu nhất. Một số người chơi sẽ tránh né bất cứ thứ gì có vẻ quá phức tạp hoặc đòi hỏi sự khéo léo, ngay cả khi về lâu dài nó thực sự tốt hơn.

### Cân bằng giữa các đối tượng game

*Trong một hệ thống có nhiều đối tượng game tương tự nhau (như các lá bài trong trading-card game, vũ khí trong game nhập vai, v.v.), chúng ta dùng từ "cân bằng" để mô tả chính các đối tượng đó, cụ thể là liệu các đối tượng khác nhau có cùng tỷ lệ chi phí/lợi ích hay không.*

Loại cân bằng này dành riêng cho các game mang lại cho người chơi sự lựa chọn giữa các đối tượng game khác nhau. Một số ví dụ:

- Các lá bài trong một trading-card game. Người chơi xây dựng một bộ bài với số lượng lá cố định từ bộ sưu tập của họ. Việc lựa chọn thêm lá bài *nào* là một trong những yếu tố then chốt quyết định kết cục của game, và các nhà thiết kế cố gắng làm cho các lá bài cân bằng với nhau.

- Các đơn vị quân (units) trong một số game chiến trận (war games) và game chiến thuật thời gian thực. Người chơi có khả năng mua các đơn vị quân trong quá trình chơi, và các loại quân khác nhau có thể có kỹ năng, tốc độ di chuyển và sức mạnh chiến đấu khác nhau. Nhà thiết kế sẽ cố gắng làm cho các đơn vị quân này cân bằng với nhau.

- Vũ khí, vật phẩm, phép thuật, v.v. trong một game nhập vai, dù là tabletop hay trên máy tính/console. Người chơi có thể mua bất kỳ thứ nào trong số này để sử dụng trong chiến đấu, và chúng có giá thành, chỉ số cũng như kỹ năng khác nhau. Nhà thiết kế sẽ cố gắng làm cho các đối tượng này cân bằng với nhau.

Trong tất cả các trường hợp này, có hai mục tiêu. Mục tiêu thứ nhất là ngăn chặn bất kỳ đối tượng game nào trở nên quá yếu đến mức vô dụng khi so sánh với các đối tượng khác. Điều này một lần nữa trở thành một lựa chọn giả đối với người chơi, vì họ *có thể* nhận được hoặc mua một đối tượng nào đó nhưng sẽ nhanh chóng nhận ra nó không đáng để sử dụng; do đó đối tượng này là sự lãng phí thời gian của người chơi (và cả nhà thiết kế).

Mục tiêu thứ hai là ngăn chặn một đối tượng game trở nên quá mạnh. Bất kỳ đối tượng game đơn lẻ nào trở thành chiến thuật thống trị sẽ biến *tất cả các đối tượng khác trong game* trở nên vô dụng khi đặt lên bàn cân. Nhìn chung, nếu bạn bắt buộc phải chọn giữa việc làm cho một đối tượng quá yếu hoặc quá mạnh, hãy nghiêng về phía làm cho nó quá yếu.

Hai đối tượng được coi là cân bằng nếu chúng có cùng **tỷ lệ chi phí/lợi ích**. Tức là, những gì bạn phải đánh đổi để sở hữu một đối tượng (bao gồm các chi phí rõ ràng như tiền hay tài nguyên trong game, và cả chi phí cơ hội như nhược điểm, giới hạn hoặc các ngoại lệ đối với khả năng của đối tượng đó) phải tương xứng theo một tỷ lệ nào đó với những lợi ích trong game mà bạn nhận được từ đối tượng ấy. Chi phí và lợi ích không nhất thiết phải bằng nhau y hệt (trên thực tế, thông thường lợi ích sẽ lớn hơn, nếu không bạn sẽ chẳng thèm ngó ngàng tới đối tượng đó). Tuy nhiên, khi so sánh hai đối tượng *khác nhau*, tỷ lệ giữa chi phí và lợi ích của mỗi đối tượng phải xấp xỉ nhau.

### Ba cách cân bằng các đối tượng game: Bắc cầu, Phi bắc cầu và "Trái cây"

Tôi đã bắt gặp ba phương pháp chung để cân bằng các đối tượng game. Phương pháp đầu tiên về mặt kỹ thuật được gọi là **mối quan hệ bắc cầu** (transitive relationship). Trong giới chuyên môn (nhưng dân dã hơn một chút), nó được gọi là **đường cong chi phí** (cost curve). Đây là cách trực diện nhất để cân bằng các đối tượng. Ý tưởng chung là tìm ra một tỷ lệ mong muốn giữa chi phí và lợi ích. Đây có thể là một tỷ lệ tuyến tính (thứ gì đắt gấp đôi thì mạnh gấp đôi) hoặc có thể uốn cong theo một cách nào đó (có lẽ là quy luật lợi suất giảm dần, nơi bạn phải trả nhiều hơn một cách luỹ tiến cho mỗi chút lợi ích tăng thêm; hoặc có lẽ là lợi suất tăng dần, nơi về cơ bản bạn được "giảm giá khi mua sỉ" nếu chi trả một lượng lớn cùng lúc). Tất cả đều tuỳ thuộc vào game cụ thể của bạn, nhưng việc playtest, thử nghiệm và trực giác sẽ giúp bạn tìm ra mối quan hệ đó nên như thế nào.

Bước tiếp theo là quy đổi mọi chi phí và mọi lợi ích về một con số duy nhất có thể so sánh được. Lấy tất cả chi phí của một đối tượng cộng lại với nhau; cũng làm tương tự để tính tổng lợi ích. So sánh hai con số này và xem liệu đối tượng đó có đang mang lại lợi ích bằng số tương xứng với chi phí bỏ ra hay không.

Phương pháp này thường được sử dụng trong các trading-card game. Nếu game đã có một đường cong chi phí được thiết lập sẵn, việc tạo ra các lá bài mới kết hợp các hiệu ứng hiện có sẽ dễ dàng hơn nhiều. Trong *Magic: the Gathering*, nếu bạn muốn tạo một sinh vật mới với màu sắc, sức mạnh, sức chống chịu và một bộ kỹ năng tiêu chuẩn nhất định (chẳng hạn, một lá màu Trắng 4/3 có Flying và First Strike), đã có sẵn một vài mức chi phí khả dĩ cho nó, và các nhà thiết kế làm việc cho game này (cũng như những người chơi đủ am hiểu) có thể nói chính xác cho bạn biết các chi phí tương đương đó là bao nhiêu. Thêm nhiều kỹ năng hơn đi kèm với việc tăng chi phí, và giảm chi phí sẽ đòi hỏi phải loại bỏ bớt chỉ số hoặc kỹ năng.

Phương pháp thứ hai là **mối quan hệ phi bắc cầu** (intransitive relationship) giữa các đối tượng game, hay được biết đến nhiều hơn với tên gọi mối quan hệ **kéo-búa-bao**. Trong trường hợp này, có thể không có mối quan hệ trực tiếp nào giữa chi phí và lợi ích, nhưng lại có mối quan hệ giữa chính các đối tượng game với nhau: một số đối tượng về bản chất sẽ khắc chế đối tượng này và lại bị khắc chế bởi đối tượng khác. Game *Rock-Paper-Scissors* (Oẳn tù tì) là ví dụ kinh điển; không có nước đi nào trong ba nước là thống trị, bởi vì mỗi nước sẽ hoà với chính nó, thắng một trong hai nước còn lại và thua nước thứ ba.

Điều này cũng có thể thấy trong một số game chiến thuật. Trong nhiều game chiến thuật thời gian thực, có một dạng quan hệ phi bắc cầu nào đó giữa các đơn vị quân. Ví dụ, một mối quan hệ phổ biến là bộ binh mạnh khi đối đầu với cung thủ, cung thủ mạnh khi đối đầu với đơn vị bay, và đơn vị bay lại mạnh khi đối đầu với bộ binh. Một phần của game là quản lý việc phân bổ và bố trí đội hình các đơn vị quân của bạn (trong thời gian thực) sao cho tương ứng với đối thủ.

Lưu ý rằng mối quan hệ bắc cầu và phi bắc cầu có thể được kết hợp với nhau, như trong ví dụ trước. Trong các game chiến thuật thời gian thực điển hình, các đơn vị quân cũng có chi phí khác nhau, vì vậy một cung thủ yếu (nhưng rẻ) vẫn có thể bị đánh bại bởi một đơn vị bay mạnh (và đắt tiền). Trong cùng một chủng loại quân có thể tồn tại mối quan hệ bắc cầu, nhưng các chủng loại quân khác nhau lại có mối quan hệ phi bắc cầu với nhau.

Các mối quan hệ phi bắc cầu thực ra có thể giải được bằng toán học, sử dụng ma trận và một chút đại số tuyến tính cơ bản. Ví dụ, lời giải cho trò kéo-búa-bao là bạn kỳ vọng tỷ lệ xuất hiện của mỗi nước đi sẽ ngang bằng với các nước khác: tỷ lệ nên là 1:1:1. Bây giờ, giả sử bạn chỉnh sửa game một chút, sao cho mỗi lần thắng bằng Búa được 3 điểm, thắng bằng Bao được 2 điểm, và thắng bằng Kéo được 1 điểm. Tỷ lệ kỳ vọng bây giờ là bao nhiêu? (Hoá ra tỷ lệ này không như bạn nghĩ đâu; nếu cả hai bên đều chơi tối ưu, bạn sẽ thấy cứ 1 Búa thì có 3 Bao và 2 Kéo. Phần toán học cần thiết để tính ra điều này nằm ngoài phạm vi khoá học.) Nếu bạn muốn người chơi sử dụng các đối tượng theo một tỷ lệ nhất định (với một số đối tượng được dùng phổ biến hơn những đối tượng khác), một mối quan hệ phi bắc cầu được cân bằng tốt là một cách hay để đảm bảo điều này.

Phương pháp thứ ba để cân bằng các đối tượng game là làm cho mỗi đối tượng khác biệt và độc đáo đến mức không thể so sánh trực tiếp được. (Tôi gọi đây là kiểu "trái cây" (fruity) theo nghĩa là nhà thiết kế, và sau này là người chơi, chỉ có thể so sánh táo với cam.) Vì các phép so sánh hình thức và bằng con số giữa các đối tượng không thể áp dụng, cách duy nhất để cân bằng kiểu này là thông qua việc playtest với cường độ cực lớn.

Cả ba phương pháp này đều đi kèm với những thách thức riêng. Đối với mối quan hệ bắc cầu, mọi thứ phụ thuộc vào việc nhà thiết kế tìm ra đường cong chi phí chính xác. Nếu tính toán của bạn sai, nó sẽ sai cho mọi đối tượng trong game; nếu bạn phát hiện ra một thứ bị mất cân bằng, có lẽ bạn sẽ phải thay đổi *tất cả mọi thứ*. Mối quan hệ bắc cầu dễ xây dựng hồi cứu sau khi đã playtest hơn nhiều so với việc thiết kế sẵn từ trước. Vì quá nhiều thứ phụ thuộc vào việc tính toán đúng, phương pháp này cũng thường tốn rất nhiều phép thử-và-sai và do đó tốn rất nhiều thời gian.

Mối quan hệ phi bắc cầu, như đã lưu ý ở trên, đòi hỏi một số phép toán hóc búa để giải quyết. Một nhược điểm khác là, trừ khi được thực hiện cực kỳ khéo léo, sự hiện diện của nó có thể khiến toàn bộ game mang lại cảm giác như một trò *Rock-Paper-Scissors* được tô vẽ thêm, điều mà một số người chơi thấy mất hứng – nhiều người có cảm nhận rằng mối quan hệ phi bắc cầu chẳng khác gì trò đoán mò, nơi mọi quyết định không dựa trên chiến thuật mà dựa vào may rủi và sự ngẫu nhiên. (Một cuộc thảo luận đầy đủ về việc điều này có đúng hay không cũng nằm ngoài phạm vi khoá học này.)

Mối quan hệ kiểu "trái cây" thực sự rất khó cân bằng, bởi vì một trong những công cụ quan trọng nhất để làm việc đó – toán học – không còn dùng được nữa.

### Ba kỹ thuật cân bằng game tổng quát

Nhìn chung, có ba cách để cân bằng game:

- Dùng toán học. Tạo ra các mối quan hệ bắc cầu hoặc phi bắc cầu trong game của bạn, và đảm bảo mọi thứ đều khớp với chi phí.

- Dùng trực giác của bạn với tư cách là một nhà thiết kế game. Thay đổi sự cân bằng trong game cho đến khi bạn cảm thấy nó "thuận tay".

- Dùng playtest. Điều chỉnh game dựa trên kết quả của các buổi playtest, nơi người chơi là những game thủ giàu kinh nghiệm được yêu cầu chơi để khai thác lỗ hổng và giành chiến thắng.

Mỗi cách này đều có những thách thức riêng:

- Toán học rất khó và có thể bị sai. Nếu công thức của bạn sai, mọi thứ trong game có thể bị lệch đi một chút, điều này gây bất tiện cho việc làm mẫu nhanh. Một số kỹ năng hoặc đối tượng game thực sự kỳ lạ có thể không *có* bất kỳ công thức toán học nào nếu chúng quá độc đáo, đòi hỏi phải có những cách cân bằng khác.

- Trực giác dễ bị ảnh hưởng bởi sai sót của con người. Nó cũng không tuyệt đối hay có thể tái lập được; các nhà thiết kế khác nhau có thể bất đồng về điều gì là tốt nhất cho game. Điều này đặc biệt nguy hiểm trong các dự án nhóm lớn, nơi một nhà thiết kế có thể rời đi giữa chừng và người khác không thể tiếp quản (hay đúng hơn là họ *có thể*, nhưng họ sẽ không thể hoàn thiện game theo đúng cách mà nhà thiết kế ban đầu đã làm).

- Playtest phụ thuộc vào chất lượng của những người playtest. Người playtest có thể không tìm ra mọi vấn đề cân bằng của game; một số vấn đề sẽ không bị phát hiện trong hàng tháng hoặc hàng năm trời (ngay cả sau khi game đã phát hành rộng rãi). Tệ hơn nữa, một số người playtest có thể *cố tình* giấu không cho bạn biết các lỗi khai thác luật chơi, vì họ định dùng chúng sau khi game ra mắt!

Một nhà thiết kế nên làm gì? Hãy làm tốt nhất có thể, và hiểu rõ cả điểm mạnh lẫn hạn chế của các kỹ thuật cân bằng mà bạn đang sử dụng. Và với tư cách là một *người chơi* game, lần tới khi bạn bắt gặp một game có vẻ mất cân bằng kinh khủng, hãy thông cảm phần nào cho việc đạt được sự hoàn hảo khó khăn đến nhường nào.

### Thêm các kỹ thuật cân bằng game khác

Dưới đây là một vài lời khuyên ngẫu nhiên khác mà tôi đã góp nhặt được, không theo thứ tự cụ thể nào.

**Nhận thức rõ các đối tượng và hệ thống khác nhau trong game cũng như mối quan hệ của chúng.** Tất nhiên bạn hẳn đã làm điều này trong quá trình thiết kế ban đầu của game rồi, nhưng người ta rất dễ quên đi bức tranh toàn cảnh khi bắt đầu tập trung vào các chi tiết nhỏ. Có hai điều đặc biệt mà bạn nên quay lại kiểm tra đầu tiên mỗi khi thực hiện thay đổi đối với game của mình:

- Thẩm mỹ cốt lõi của game là gì? Thay đổi này có hỗ trợ cho phần cốt lõi đó không?

- Xem xét sự kết nối giữa các hệ thống. Nếu bạn thay đổi một thứ, bạn phải biết những thứ khác nào sẽ bị ảnh hưởng. Các yếu tố game riêng lẻ hiếm khi tồn tại độc lập, và việc thay đổi một thứ có thể tạo ra hiệu ứng gợn sóng xuyên suốt cả game. Bằng cách nhận thức rõ mối quan hệ giữa các hệ thống và đối tượng, việc dự đoán các tác động bậc hai của một thay đổi cơ chế sẽ trở nên dễ dàng hơn.

**Mỗi lần chỉ thực hiện một thay đổi.** Chúng ta đã nói điều này trước đây, nhưng nó rất đáng để nhắc lại. Nếu có thứ gì đó bị hỏng sau khi bạn thực hiện một thay đổi, bạn biết chính xác tại sao. Nếu có thứ gì đó bị hỏng sau khi bạn thực hiện mười thay đổi, bạn không biết thay đổi nào (hay tổ hợp thay đổi nào) đã gây ra lỗi đó.

**Học cách yêu thích Excel.** Đó có thể là bất kỳ chương trình bảng tính máy tính nào, mặc dù Microsoft Excel là phổ biến nhất trong giới nhà thiết kế game. Thông thường, sinh viên nhìn tôi như thể tôi bị điên khi tôi gợi ý rằng bảng tính rất hữu ích trong thiết kế game. (Kiểu như, chẳng phải mấy thứ đó chỉ dành cho dân tài chính doanh nghiệp hay sao?) Dưới đây là một số ví dụ về cách sử dụng bảng tính:

- Excel giúp bạn dễ dàng lưu giữ danh sách mọi thứ và sắp xếp chúng. Liệt kê tất cả các đối tượng game và chỉ số của chúng. Trong một game nhập vai, hãy liệt kê tất cả vũ khí, vật phẩm và quái vật; trong một game chiến trận tabletop, hãy liệt kê tất cả các đơn vị quân và chỉ số của chúng. Bất cứ thứ gì bạn thấy trong bảng tra cứu ở phần hướng dẫn (hoặc sách hướng dẫn chiến thuật) có lẽ đều bắt đầu cuộc đời của nó trong một trang tính Excel của nhà thiết kế.

- Excel rất tuyệt vời để theo dõi các đầu việc và trạng thái tiến độ, điều này rất hữu ích cho một game phức tạp với nhiều hệ thống và thành phần. Nếu bạn có một bảng gồm vài trăm con quái vật cùng toàn bộ chỉ số của chúng, bảng đó cũng có thể có thêm một cột ghi chú xem phần hình ảnh (art) cho con quái vật đó đã xong chưa, hoặc chỉ số của nó đã được cân bằng hay playtest hay chưa.

- Bảng tính rất tốt để thu thập và xử lý số liệu thống kê trong game của bạn. Trong một game thể thao mà mỗi cầu thủ có một danh sách chỉ số, liệu tất cả các đội có cân bằng với nhau không? Hãy tính tổng hoặc trung bình cộng tất cả các chỉ số của cả đội, và bạn sẽ có cái nhìn tổng quan về điểm mạnh và điểm yếu của từng đội. Trong một game có các mối quan hệ bắc cầu, liệu từng đối tượng game có cân bằng không? Hãy cộng tổng chi phí và lợi ích trong một bảng tính.

- Bạn có thể sử dụng bảng tính để chạy các mô phỏng thống kê. Bằng cách tạo ra các số ngẫu nhiên (trong Excel bạn có thể dùng hàm *RAND()* và nhấn F9 để gieo lại), bạn có thể tạo ra các lần tung xúc xắc ngẫu nhiên cho những thứ như sát thương trong một khoảng giá trị, lặp lại nhiều lần để xem khoảng biến thiên tổng thể và phân phối của các kết cục. (Các nhà thống kê gọi đây là mô phỏng "Monte Carlo", phòng trường hợp bạn tò mò.)

- Bảng tính giúp bạn nhìn thấy nguyên nhân và kết quả của các thay đổi trong game. Bằng cách tạo các công thức dựa trên những giá trị cụ thể mà bạn muốn thay đổi, bạn có thể sửa một giá trị và xem điều gì xảy ra với các giá trị *khác* phụ thuộc vào nó. Ví dụ, nếu bạn đang làm một game nhập vai trực tuyến nhiều người chơi (MMORPG), bạn có thể dùng Excel để tính toán sát thương mỗi giây (DPS) của một vũ khí và sau đó thấy ngay chỉ số đó thay đổi như thế nào khi bạn chỉnh sửa sát thương cơ bản, độ chính xác hoặc tốc độ tấn công.

**Sử dụng Quy tắc số 2.** Giả sử bạn có một con số nào đó trong game mà bạn biết là quá cao, nhưng không biết cao hơn bao nhiêu. Có thể nó chỉ cao hơn *một chút xíu*, hoặc có thể nó lệch khá nhiều. Trong cả hai trường hợp, hãy cắt giảm nó đi một nửa. Tương tự, nếu bạn có một giá trị mà bạn biết là quá thấp, bất kể nó thấp hơn *bao nhiêu*, hãy nhân đôi nó lên. Nếu bạn không chắc chắn 100% giá trị đúng là bao nhiêu, hãy nhân đôi hoặc chia đôi nó. Đây chính là "Quy tắc số 2".

Nghe qua thì điều này có vẻ khá nực cười. Nếu giá của một viên đá quý chỉ thấp hơn 10 đến 20 phần trăm, thì việc áp dụng biện pháp mạnh tay là *nhân đôi* nó lên thì có ích lợi gì? Trên thực tế, có một số lý do khiến cách này hiệu quả. Thứ nhất, bạn có thể *nghĩ* rằng nó chỉ lệch một chút, và có thể bạn đã sai; nếu bạn chỉ thực hiện những điều chỉnh nhỏ trong khi giá trị đó thực sự cần phải nhân đôi, bạn sẽ mất rất nhiều vòng lặp để đi đến đúng chỗ cần đến ngay từ đầu.

Tuy nhiên, có một động lực mạnh mẽ hơn đang vận hành khi áp dụng Quy tắc số 2. Thiết kế game là một quá trình khám phá. Thực tế là, *bạn không biết* đâu là những con số chính xác để cân bằng game của mình; nếu bạn biết, game đã cân bằng sẵn rồi! Nếu một trong các giá trị trong game của bạn bị lệch, bạn cần khám phá xem giá trị đúng là bao nhiêu, và bạn làm điều này bằng cách thay đổi giá trị đó rồi quan sát xem chuyện gì xảy ra. Bằng cách thực hiện một điều chỉnh lớn, bạn sẽ học được rất nhiều điều về tác động của giá trị này lên toàn bộ game. Có thể nó *thực sự* chỉ cần một điều chỉnh nhỏ, nhưng bằng cách nhân đôi hoặc chia đôi giá trị, bạn sẽ hiểu rõ hơn về game của mình rất nhiều.

Thỉnh thoảng, bạn cũng sẽ thấy rằng bằng cách thực hiện một thay đổi lớn như vậy cho game của mình, nó làm thay đổi các động lực (dynamics) theo một cách không ngờ tới nhưng (vô tình) lại vượt trội hơn so với thiết kế ban đầu của bạn.

**Cân bằng lợi thế đi trước.** Đặc biệt trong các game theo lượt, việc người đi trước có một lợi thế (hoặc bất lợi) rất nhỏ là điều phổ biến. Không phải lúc nào cũng vậy, nhưng khi điều đó xảy ra, có một vài kỹ thuật phổ biến để bù đắp:

- Xoay vòng xem ai là người chơi đi đầu. Ví dụ, trong một game bốn người chơi, sau mỗi vòng hoàn chỉnh (nơi mọi người chơi đều đã có một lượt), hãy xoay người chơi bắt đầu sang bên trái cho vòng tiếp theo. Bằng cách này, người chơi đi đầu ở vòng này sẽ đi *cuối cùng* ở vòng tiếp theo. (Khi tôi còn nhỏ, nhóm chơi game của tôi dùng một cây bút chì để đánh dấu người đi đầu, nên chúng tôi đặt tên cho kỹ thuật này là "Bút chì Quyền năng".)

- Cho những người chơi gặp bất lợi thêm một ít tài nguyên. Ví dụ, nếu mục tiêu của game là ghi được nhiều điểm nhất vào cuối game, hãy cho mỗi người chơi một số điểm khởi đầu khác nhau, trong đó người chơi đi cuối có nhiều điểm hơn một chút để bù đắp cho bất lợi khi phải đi sau cùng.

- Giảm hiệu quả của các lượt đầu tiên đối với những người chơi đi trước. Trong một card game, có thể người chơi thường rút bốn lá bài khi bắt đầu lượt của họ. Bạn có thể sửa đổi điều này sao cho người chơi đầu tiên chỉ được rút một lá, người chơi tiếp theo rút hai lá, và cứ thế cho đến khi tất cả người chơi đều rút bốn lá.

- Đối với các game rất ngắn, hãy chơi một chuỗi nhiều ván sao cho mỗi người chơi đều được đi trước một lần. Điều này rất phổ biến ở các card game, nơi một ván game hoàn chỉnh được chơi qua một chuỗi các lượt chia bài.

**Ghi chép lại các quy tắc của riêng bạn khi bạn học được chúng.** Trong quá trình thiết kế game, bạn sẽ có những thành công và cả những sai lầm. Bạn sẽ học hỏi từ cả hai (đặc biệt là từ những sai lầm của mình). Khi bạn tìm ra một "định luật" về thiết kế game hoặc một kỹ thuật cân bằng game mới, hãy ghi lại và xem lại ghi chú của mình định kỳ. Đáng buồn thay, rất ít nhà thiết kế thực sự làm điều này; kết quả là họ không thể truyền lại kinh nghiệm của mình cho các nhà thiết kế khác, và đôi khi họ lại mắc phải những sai lầm tương tự trên nhiều game khác nhau vì quên mất những bài học đã rút ra từ những game trước đó.

### Vai trò của sự cân bằng

Trong những ngày đầu làm nhà thiết kế, tôi từng rất đam mê sự cân bằng game. "Một game vui là một game cân bằng, và một game cân bằng là một game vui" từng là câu thần chú của tôi. Tôi chắc rằng mình đã làm phiền rất nhiều đàn anh bằng những bài ca cẩm về sự mất cân bằng trong các game của chúng tôi và tại sao chúng tôi cần phải sửa chúng ngay lập tức. Đó là đặc quyền của tuổi trẻ mà.

Mặc dù tôi vẫn tin rằng cân bằng là điều quan trọng và là một kỹ năng then chốt đối với bất kỳ nhà thiết kế game nào, nhưng giờ đây tôi có quan điểm ôn hoà hơn. Tôi đã thấy một số game vẫn vui bất chấp việc bị mất cân bằng. Tôi cũng đã thấy những game khác vui *chính xác là bởi vì* chúng *cố tình* mất cân bằng. Tôi đã thấy một số game thành công vang dội trên thị trường, mặc dù có những sự mất cân bằng nghiêm trọng. Chắc chắn đây là những trường hợp hiếm hoi và đặc biệt. Nhưng hãy coi đây là lời nhắc nhở dành cho bạn rằng các kỹ thuật và khái niệm được thảo luận hôm nay không bao giờ được đặt lên trên các mục tiêu thiết kế tối hậu cho game của bạn. Hãy để những kỹ thuật này làm công cụ của bạn, chứ đừng để chúng làm chủ bạn.

### Bài chơi về nhà

Bài chơi về nhà của bạn vào thứ Hai vừa qua là sắp xếp một buổi playtest mù (blindtest), hoàn thành vào hoặc trước thứ Năm tuần sau (27 tháng 8). Hãy tiếp tục thực hiện việc này nếu bạn chưa hoàn thành.

Nhiệm vụ khác của bạn, **trước thứ Hai tuần sau (24 tháng 8)**, là phân tích một cách nghiêm túc game của bạn **dưới góc độ cân bằng game**. Hãy playtest game một lần (tự mình chơi hoặc chơi cùng người khác) với mục đích tìm ra các vấn đề cân bằng – yêu cầu mọi người cố tình tìm kiếm các chiến thuật tối ưu và khai thác triệt để chúng. Chơi để thắng. Hãy chơi thật tàn nhẫn.

Sau đó, từ kết quả đó, hãy suy nghĩ xem những hệ thống và đối tượng game nào cần được chỉnh sửa (đôi khi việc này được gọi là **tinh chỉnh** - tuning). Hãy nghĩ xem kỹ thuật nào phù hợp nhất với game của bạn. Có các mối quan hệ bắc cầu hay phi bắc cầu nào không? Việc cân bằng chủ yếu bằng playtest, toán học, trực giác của riêng bạn, hay sự kết hợp của cả ba sẽ phù hợp hơn?

Cuối cùng, hãy quyết định vấn đề cân bằng game nghiêm trọng nhất mà bạn đã xác định được trong buổi playtest trước đó. **Thực hiện ít nhất một thay đổi** và playtest lại (bạn có thể làm việc này ngay trong cùng buổi thử nghiệm đó). Bạn đã khắc phục được vấn đề, hoặc ít nhất là giảm bớt mức độ nghiêm trọng của nó chưa? Sau đó, hãy suy nghĩ xem bạn có thể thực hiện những thay đổi nào khác, và bạn sẽ tìm kiếm điều gì trong các lần thử nghiệm tương lai.



# Level 17: Giao diện người dùng

<p class="src">Nguyên tác: *Game Design Concepts*, Level 17: User Interfaces, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/08/24/level-17-user-interfaces/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Nếu bạn đã đi được tới chặng này, hy vọng game của bạn đang tiến triển suôn sẻ và bạn cũng sắp bước vào những giai đoạn thiết kế cuối cùng. Có thể bạn vẫn còn cám dỗ muốn chỉnh sửa thêm phần cơ chế, nhất là khi quỹ thời gian dành cho Dự án Thiết kế khá eo hẹp, nhưng lúc này tôi muốn bạn chốt lại ở một phiên bản ít nhất là “đủ tốt” để còn trải nghiệm các bước thiết kế về sau.

Khi phần cơ chế đã hoàn thiện và game đã chơi được, cân bằng cũng như đạt các mục tiêu thiết kế đề ra, việc cuối cùng cần làm là tính xem sẽ dựng phiên bản hoàn chỉnh như thế nào. Chuyện này không đơn giản chỉ là vẽ vài bức minh hoạ cho lá bài và bàn cờ rồi gửi đi in. Có một số điểm cần cân nhắc về giao diện người dùng cho game của bạn, và hôm nay chúng ta sẽ bàn về những điều đó.

### Bài đọc / Video tham khảo

Hãy đọc và xem những nội dung sau:

- *Challenges for Game Designers*, Chương 16 (Creating a User Interface)

- *[Cooperation and Engagement](http://www.youtube.com/watch?v=cdTVcFo2EQw)*, một buổi nói chuyện công nghệ tại Google của nhà thiết kế game Matt Leacock. Video này thực chất xâu chuỗi lại rất nhiều khái niệm mà chúng ta đã trao đổi xuyên suốt khoá học, từ các mức độ khó và trạng thái dòng chảy (flow) cho tới quy trình lặp rồi cốt truyện game, đồng thời giúp củng cố những khái niệm đó thông qua ví dụ cụ thể là *Pandemic*, một trong những tựa hobby game bán chạy nhất năm ngoái. Nhưng điều tôi thực sự muốn bạn chú ý là cách Matt trình bày quá trình làm việc lặp lại của anh ấy trên chính thiết kế của các thành phần game, chẳng hạn như cách anh xác định hình dáng, chiều đặt và màu sắc của các lá bài. Phần nói chuyện chính chỉ dài 30 phút, dù ở cuối có thêm 20 phút hỏi đáp với khán giả.

### Giao diện người dùng là gì?

Thông thường, khi nhắc tới thuật ngữ **giao diện người dùng** (hay **UI**), ta hay nghĩ đến các ứng dụng phần mềm. Thuật ngữ này chỉ những phần của phần mềm tương tác trực tiếp với con người. Nó bao gồm những thứ như người dùng có các lựa chọn nào tại một thời điểm bất kỳ, các lựa chọn đó được hiển thị trên màn hình máy tính ra sao, cũng như các tương tác vật lý (chuột/bàn phím, tay cầm chơi game, v.v.). Nhìn chung, với video game, UI được chia làm hai phần: **đầu vào** (tức cách người chơi ra lệnh cho game) và **đầu ra** (cách game truyền đạt kết quả của những hành động đó cùng các khía cạnh khác của trạng thái game tới người chơi).

Thế còn nếu bạn đang làm một game phi kỹ thuật số thì sao? Có UI không? Tất nhiên là có – và nếu có khác biệt, thì việc làm cho đúng còn quan trọng hơn nữa, bởi bạn không có máy tính tự động thực thi luật chơi giúp. Nếu người chơi không hiểu luật chơi của một game phi kỹ thuật số, lựa chọn duy nhất thường chỉ là nghỉ chơi. Là nhà thiết kế game, điều cuối cùng bạn muốn thấy là phần cơ chế xuất sắc cùng trải nghiệm chơi được chăm chút kỹ lưỡng của mình bị phá hỏng chỉ vì một vấn đề ở giao diện.

Trong các game phi kỹ thuật số, UI chính là bản thân các thành phần của game, bởi chúng vừa là cách bạn tương tác với game (thông qua việc thao tác các mẩu phụ kiện game) vừa là cách bạn nhận phản hồi (bằng việc quan sát trạng thái game). Vì vậy, điều chúng ta thực sự bàn hôm nay chính là thiết kế các thành phần hoàn chỉnh cho game của bạn.

### Thiết kế giao diện người dùng

Điều gì khiến một UI tốt hơn một UI khác? Ta thường nói tới hai yếu tố:

- Tính dễ sử dụng. Nếu bạn đã biết mình muốn làm gì, thì việc thực hiện đúng thao tác mong muốn đó nhanh và dễ tới mức nào?

- Tính dễ học. Nếu bạn mới tiếp cận game, thì việc nhận ra mình được phép làm gì và những thông tin nào đang hiển thị cho mình dễ tới mức nào?

Trên thực tế, giữa hai yếu tố này thường có sự đánh đổi. Chẳng hạn, trên máy tính, sự hiện diện của các “phím tắt” đặc biệt (những tổ hợp phím Shift/Alt/Ctrl/Cmd và tương tự) giúp tiết kiệm thời gian nhờ cho phép thực hiện nhanh gọn các tác vụ phổ biến như lưu tệp hoặc chuyển đổi giữa các ứng dụng. Nhưng nếu đó là cách *duy nhất* để thực hiện tác vụ (như ở một số trình soạn thảo văn bản đời cũ vốn không có thanh menu), thì ứng dụng sẽ rất khó làm quen trong lần đầu sử dụng.

Trong board game, bạn cũng thường bắt gặp sự đánh đổi này ở cách trình bày thông tin. Biểu đồ, bảng biểu, từ khoá, ký hiệu đặc biệt và biểu tượng – tất cả những thứ này giúp người chơi đã có kinh nghiệm nắm bắt tóm tắt trạng thái game nhanh hơn nhiều, nhưng lại có thể gây rối và làm nản lòng người chơi mới vốn chưa biết chúng mang ý nghĩa gì. Giải pháp ngược lại, viết mọi thứ ra đầy đủ bằng câu chữ dài dòng, giúp người chơi mới thấy ngay tác dụng của từng thứ… nhưng đồng thời lại kéo dài thời gian chơi đối với những người đã nắm rõ luật chơi và không cần phải đọc lại toàn bộ nội dung đó trên từng lá bài.

Đôi khi bạn có thể kết hợp cả hai. Các ứng dụng phần mềm hiện đại vừa có phím tắt *vừa* có các mục trên menu, thậm chí một số còn có chế độ “người mới bắt đầu” giúp ẩn bớt các tính năng nâng cao để giữ menu gọn nhẹ, giúp phần mềm dễ học hơn hẳn. Các card game như *Magic: the Gathering* vừa dùng từ khoá, vừa giải thích chính những từ khoá đó trong ngoặc đơn cho những người chơi chưa biết nghĩa của từ khoá.

Hãy rà soát lại toàn bộ cơ chế trong game của bạn và những gì người chơi phải làm để tuân theo chúng. Có chỗ nào câu chữ của bạn có thể viết rõ ràng hơn cho người chơi lần đầu không? Có tình huống nào khiến những người đã quen game của bạn cảm thấy họ đang phải ghi chép sổ sách quá nhiều, hoặc phải thực hiện lặp đi lặp lại nhiều bước máy móc mà lẽ ra có thể tinh gọn trải nghiệm đi không?

### Hai mô hình về tính khả dụng

Trong lĩnh vực tính khả dụng của ứng dụng máy tính, có hai khái niệm liên quan mật thiết với nhau: **mô hình người dùng** và **mô hình chương trình**. Mô hình người dùng là cách người dùng (tức người chơi) nghĩ rằng mọi thứ nên vận hành. Mô hình chương trình là cách phần mềm *thực sự* vận hành. (Trong các game phi kỹ thuật số, bạn có thể hình dung “mô hình chương trình” là bộ luật chơi thực tế đúng như ý đồ của nhà thiết kế, còn mô hình người dùng là những gì người chơi *nghĩ* rằng luật chơi quy định.)

Vấn đề nằm ở chỗ này. **Mô hình chương trình luôn đúng.** Nếu mô hình người dùng và mô hình chương trình khớp với nhau, sẽ chẳng có rắc rối gì. Nếu hai mô hình khác nhau, người chơi sẽ thực hiện một hành động, kỳ vọng một kết quả xảy ra, nhưng thứ diễn ra thực tế lại là chuyện khác. Với game máy tính, điều này dẫn tới sự ức chế, và các nhà phê bình sẽ nhận xét rằng game có “điều khiển kém” (thường là mà không hiểu thấu đáo nguyên nhân vì sao).

Trong board game, nếu mô hình của người chơi và mô hình “chương trình” khác nhau, người chơi đơn giản là sẽ chơi sai luật. Đôi khi, điều này đồng nghĩa với việc người chơi có một trải nghiệm dưới chuẩn, bởi vài khía cạnh của game sẽ tạo cảm giác mất cân bằng. Những lúc khác, người chơi vẫn thấy vui vẻ bình thường, nhưng về sau khi họ chơi cùng *những người chơi khác* vốn đang chơi đúng luật thì sẽ nổ ra tranh cãi về luật chơi.

### Thay đổi mô hình người dùng

Việc bắt gặp sự lệch pha giữa mô hình người dùng và mô hình chương trình trong lúc playtest là chuyện rất phổ biến. Biểu hiện của nó như sau: ở nhóm playtest nào cũng vậy, người chơi luôn làm *sai* một thao tác cụ thể nào đó ngay trong lần đầu tiên. Điều này cho thấy đang có vấn đề về tính dễ học.

Một trường hợp nghiêm trọng hơn là vấn đề về tính dễ sử dụng ở UI của game. Biểu hiện của nó thế này: một hoặc nhiều người chơi vô tình làm sai một điểm trong luật chơi. Bạn chỉ ra cho họ thấy, và họ sửa lại hành vi của mình. Nhưng rồi họ lại quên, và họ *lại làm sai tiếp* ở lượt kế tiếp. Rồi lượt sau nữa. Và lượt sau nữa. Thế là những người chơi của bạn xin lỗi bạn vì cứ làm sai mãi, và họ cảm thấy mình thật ngốc nghếch.

Trong những tình huống như vậy, lý tưởng nhất là thay đổi được mô hình người dùng. Tức là bạn muốn thay đổi kỳ vọng hoặc hành động của người chơi sao cho khớp với mô hình “đúng” của chính game đó. Tiếc rằng trên thực tế, điều này gần như bất khả thi. Con người vốn là sinh vật của thói quen. Chúng ta xây dựng những mô hình tư duy phức tạp về thế giới xung quanh và phụ thuộc rất lớn vào các mô hình ấy. Thay đổi một mô hình là quá trình chậm chạp đòi hỏi nỗ lực lớn từ phía cá nhân, mà hầu hết mọi người sẽ không bỏ ra từng ấy công sức cho game của bạn đâu.

Để minh hoạ điều này trong các lớp học của mình, tôi thường kể câu chuyện về thiết kế của một chiếc máy bay tiêm kích. Ngày xưa, quân đội nhận thấy một dòng máy bay cụ thể có tỷ lệ phi công phóng ghế thoát hiểm ngoài ý muốn cao hơn hẳn mức trung bình (tức là ghế phóng của phi công bị kích hoạt khi phi công không hề có ý định đó). Xét tới chi phí của máy bay quân sự, mỗi lần sự cố như vậy xảy ra đều cực kỳ tốn kém, nên họ huy động rất nhiều kỹ sư nghiên cứu xem tại sao ghế lại tự phóng, nhưng không tìm ra bất kỳ lỗi cơ khí hay điện tử nào. Cuối cùng, có người nảy ra ý tưởng sáng suốt là kiểm tra xem những phi công vô tình phóng ghế ấy từng được huấn luyện trên loại máy bay nào. Hoá ra trong mọi trường hợp, họ đều từng tập lái trên một mẫu máy bay mà vị trí cần ga và nút điều khiển ghế phóng bị đặt ngược nhau! Thế nên, khi các phi công bước lên chiếc máy bay mới này, họ đã hình thành sẵn trong đầu mô hình tư duy về vị trí của toàn bộ bảng điều khiển, và dù có huấn luyện trên máy bay mới bao nhiêu đi nữa cũng không thể thay đổi được thói quen đó.

### Xác định mô hình người dùng

Được rồi, vậy là ta không thể thay đổi mô hình người dùng. Điều đó có nghĩa là nếu phát hiện sự lệch pha giữa mô hình người dùng và game, bạn nên chỉnh sửa giao diện của game sao cho nó khớp với mô hình người dùng, hoặc thay đổi giao diện đủ khác biệt để kích hoạt một mô hình người dùng *khác*. Nhưng ngay từ đầu làm sao bạn biết được mô hình người dùng là gì?

May mắn thay, việc này khá dễ làm. Cách đơn giản nhất là hỏi. Hãy tìm những người hay chơi các game tương tự với game bạn đang làm. Đặt ra cho họ một tình huống, rồi hỏi họ nghĩ game sẽ vận hành ra sao (hoặc họ sẽ hoàn thành một tác vụ nào đó như thế nào, hay bất cứ điều gì bạn đang muốn tìm hiểu) nếu phải đoán. Chỉ cần hỏi vài người, một sự đồng thuận rõ rệt sẽ nhanh chóng lộ diện.

Một cách khá dễ khác để nhận diện mô hình người dùng là playtest. Hãy quan sát khi mọi người đang chơi game và ghi chú lại những lúc họ làm sai điều gì đó.

Cuối cùng, nếu mô hình trong game của bạn quá phức tạp và không tự nhiên, nhiều khả năng nó đã sai. Khi mọi yếu tố khác ngang nhau, con người luôn mặc định sự đơn giản.

### Rốt cuộc thì đó là trách nhiệm của ai?

Trong một số trường hợp, có thể bạn sẽ tự hỏi liệu các vấn đề về tính khả dụng có thực sự là chuyện của mình với tư cách nhà thiết kế game hay không. Suy cho cùng, nếu bạn tạo ra một game hay và cung cấp bộ luật chơi đầy đủ, chính xác, chẳng phải trách nhiệm của người chơi là phải, bạn biết đấy, *đọc luật và làm theo* sao? Nếu họ chơi sai game của bạn, sao lại là lỗi của *bạn*? Một số người vốn dĩ chậm hiểu hoặc bất cẩn, và hẳn là một nhà thiết kế tài năng không nên phải chịu trách nhiệm thay cho những người này. Đúng không?

Chà, trước hết, chưa chắc đó đã là lỗi của người chơi. Có thể họ được người khác truyền miệng luật lại. Có thể họ đang ở trong một môi trường nhiều xao nhãng nên không thể dồn toàn bộ sự chú ý vào luật chơi. Có thể họ còn không *có* bản luật; biết đâu họ mua lại game cũ và tờ luật đã bị thất lạc. Ngôn ngữ viết luật có thể không phải tiếng mẹ đẻ của họ. Có vô vàn lý do khiến một người hoàn toàn thông minh và tỉnh táo vẫn gặp khó khăn. Vì vậy, đừng vội gạt bỏ những người này như thể họ không đáng để bạn bận tâm.

Thứ hai, hầu hết các lỗi về tính khả dụng *tạo cảm giác* như sai sót từ phía người dùng (người chơi), nhưng *thực chất* lại là vấn đề về UI hoàn toàn có thể sửa được. Hãy thử nghĩ mà xem: nếu game của bạn dễ sử dụng hơn, nó sẽ không *để* người chơi mắc lỗi. Là nhà thiết kế, hãy nhận lấy trách nhiệm về tính khả dụng cho game của mình, rồi bạn sẽ thấy người chơi học luật nhanh hơn, ít mắc lỗi hơn và nhìn chung có trải nghiệm vui hơn.

### Xây dựng một UI tốt

Giờ ta đã biết cách nhận diện một UI tệ, vậy làm thế nào để thiết kế một UI tốt? Nhìn chung, một UI tốt làm được hai việc:

- Nó làm đúng điều mà người dùng nghĩ nó sẽ làm; và

- Nó đưa ra phản hồi để người dùng *biết* nó vừa làm gì.

Nếu game không làm đúng điều người chơi nghĩ, đó là vấn đề mô hình người dùng không khớp với mô hình của game như chúng ta đã bàn. Nhưng còn một khía cạnh nữa khi thiết kế UI: cung cấp cho người chơi phản hồi tức thì để họ biết thao tác mình vừa làm là đúng (và trong trường hợp hy hữu họ làm sai, họ sẽ lập tức *nhìn thấy* là mình sai và hiểu tại sao).

Đây là một cách nhìn khác về những gì một UI tốt thực hiện:

- Khiến việc làm đúng trở nên dễ dàng; và

- Khiến việc làm sai trở nên khó khăn.

Lấy một ví dụ: giả sử bạn có một board game với nhiều loại token khác nhau. Có thể bạn có một bộ quân đánh dấu để theo dõi điểm số của người chơi, dùng trên đường tính điểm chạy quanh mép bàn cờ. Có thể bàn cờ có một bản đồ chia thành các tỉnh, và người chơi có các đơn vị quân sự đặt vào từng tỉnh. Có thể còn có một thị trường chung với hàng hoá để mua bán, cùng một thanh đo riêng cho từng loại hàng hoá nhằm hiển thị mức giá hiện tại của nó.

Sẽ rất dễ nhầm lẫn tất cả đống phụ kiện game khác nhau này. Nhưng điều gì xảy ra nếu mỗi loại token có kích thước và hình dáng riêng, và mỗi ô trên bàn cờ đều khớp với hình dáng của loại token dùng tại đó? Bỗng nhiên, người chơi sẽ dễ dàng nhận ra ngay rằng các token hình vuông nhỏ phải đặt lên các ô vuông nhỏ của đường tính điểm, các quân đánh dấu hàng hoá hình ngôi sao thì đặt vào các ô hình ngôi sao trên thanh giá hàng hoá, cứ thế tiếp tục.

Làm sao người chơi nhớ được cách điều chỉnh giá trị hàng hoá trên mỗi thanh đo? Một bảng tóm tắt luật in ngay trên bàn cờ sát cạnh các thanh đo sẽ giúp họ dễ nhớ. Thế còn cách phân giải giao tranh thì sao? Sức mạnh, chỉ số và kỹ năng của đơn vị có thể được in trực tiếp lên chính quân cờ đơn vị quân sự đó, còn phần luật còn lại có thể tóm tắt trên bàn cờ hoặc trên một thẻ tra cứu nhanh hay bảng trợ giúp người chơi phát cho từng người ngay đầu ván.

Khi bắt tay vào thiết kế UI, đây là quy trình bạn có thể áp dụng:

- Đầu tiên, lập danh sách các tác vụ mà người chơi cần thực hiện trong game. Làm cho việc thực hiện các tác vụ đó trở nên dễ dàng.

- Thứ hai, đặc biệt chú ý tới những tác vụ *phổ biến* nhất, những việc người chơi phải làm đi làm lại. Độ khó và độ phức tạp của một tác vụ nên tỷ lệ thuận với mức độ hiếm gặp của nó.

- Lặp qua quá trình playtest.

### Sử dụng màu sắc

Màu sắc là một công cụ tuyệt vời để truyền tải thông tin tới người chơi nếu được dùng khéo léo. Nó rất hiệu quả: màu sắc không chiếm thêm diện tích trên thành phần game, bởi bản thân thành phần đó đã nằm sẵn ở đó rồi; tất cả những gì bạn làm chỉ là tô màu cho nó. Dưới đây là một vài mẹo nhanh gọn để cân nhắc việc dùng màu trong game của bạn:

- Những màu mà mắt người bình thường nhận diện dễ nhất là đỏ và xanh lá, tiếp theo là xanh dương. Các màu này có xu hướng nổi bật hơn… điều này có thể tốt để thu hút sự chú ý, nhưng lại dễ gây mỏi mắt nếu bạn dùng các màu tươi có độ bão hoà tối đa.

- Đừng chỉ dựa vào mỗi màu sắc; một tỷ lệ không nhỏ khán giả của bạn mắc chứng mù màu ở một mức độ nào đó. Hãy thay đổi cả cường độ sáng tối của màu (sao cho chẳng hạn khi chụp bằng máy ảnh đen trắng, bạn vẫn thấy được sự khác biệt), và kết hợp sử dụng các hình dáng khác nhau bên cạnh màu sắc khác nhau. Việc phân biệt các thành phần theo nhiều cách (khác hình dáng, khác màu sắc, v.v.) sẽ khiến sự khác biệt giữa chúng trở nên *cực kỳ rõ ràng*.

- Sử dụng màu sắc nhất quán. Nếu bạn dùng một màu cho nhiều thứ trong game, những thứ đó nên có mối liên hệ với nhau. Chẳng hạn, một số board game tôi từng chơi có (ví dụ) năm loại tài nguyên khác nhau, mỗi loại mang một màu; nhưng mỗi người chơi *cũng* có một màu riêng, và một số màu người chơi lại trùng với màu tài nguyên, dù giữa người chơi màu xanh lá và tài nguyên màu xanh lá chẳng có liên quan gì tới nhau. Kiểu thiết kế này có thể khiến người chơi bối rối, tưởng nhầm rằng một loại tài nguyên nào đó thuộc quyền sở hữu của đối thủ trong khi thực tế không phải vậy.

### Thêm một số mẹo thiết kế UI

Không theo thứ tự cụ thể nào:

- Tự động hoá hoặc loại bỏ các tác vụ không chứa đựng quyết định có ý nghĩa, nếu có thể. Mỗi cú nhấp chuột hay lần bấm phím trong video game, hay mỗi lần đổ xúc xắc hoặc lật bài trong board game, đều nên gắn với việc người chơi đang làm một điều gì đó thú vị đối với họ. Nếu người chơi trước tiên phải làm cả tá việc bảo trì lặt vặt chỉ để đổi lấy đặc quyền được đưa ra những quyết định thú vị về sau, hãy xem bạn có thể làm gì để tinh giản bớt những phần nhàm chán đó.

- Sử dụng ẩn dụ thị giác. Chúng giúp làm rõ ngay lập tức một vật thể đại diện cho cái gì. Nếu người chơi của bạn điều khiển một nhóm quân cờ tượng trưng cho con người, việc dùng quân cờ hình người sẽ rõ ràng hơn nhiều so với dùng các khối lập phương bằng gỗ. Hãy so sánh các hình quân cờ dưới đây. Mỗi loại mang lại một hiệu ứng rất khác nhau về cách người chơi nhìn nhận nó.

![Quân cờ gỗ](img/woodpawns.jpg)

- Tương tự, nếu bạn dùng biểu tượng trong game để đại diện cho các kỹ năng nhất định, hãy chọn những biểu tượng trông giống với khái niệm mà chúng đang đại diện (nếu có thể).

- Nhất quán với các game cùng thể loại. Trong một game RPG, trái tim màu đỏ nhiều khả năng mang nghĩa là sinh lực hoặc điểm máu, còn giọt nước màu xanh dương thường đại diện cho mana hoặc năng lượng phép thuật. Tại sao? Vì mọi người đều làm như vậy, và người chơi của bạn sẽ mặc định rằng bạn cũng làm theo cách đó.

- **Đừng** chỉ tặc lưỡi “chà, chỗ này hơi khó hiểu, nên ta sẽ giải thích trong sách hướng dẫn”. Hãy nhớ rằng người chơi của bạn có thể không có sách hướng dẫn và cũng có thể họ sẽ chẳng đọc nó. Hãy cố gắng làm cho UI đủ trực quan để game của bạn thậm chí không *cần* tới sách hướng dẫn.

### Bài học rút ra

Mang lại cho game một UI tốt là một kỹ năng tách biệt với thiết kế hệ thống cốt lõi, nhưng đó là kỹ năng rất quan trọng cần học. Hãy nhớ rằng, cũng như phần lớn nội dung trong khoá học này, thiết kế UI là một lĩnh vực khổng lồ và chúng ta mới chỉ chạm tới những điều cơ bản nhất. Có cả những khoá học riêng (và thậm chí cả chuyên ngành đại học) dành trọn cho UI, chưa kể hàng trăm đầu sách, và tôi khuyến khích bạn tìm đọc thêm các nguồn tài liệu này sau khi khoá học kết thúc.

### Đọc thêm

Có rất nhiều cuốn sách hay viết về thiết kế UI. Nếu chủ đề này khiến bạn hứng thú, tôi gợi ý cuốn *Design of Everyday Things* của Donald Norman, cuốn sách đi sâu phân tích cách thiết kế của những thứ đơn giản như cánh cửa hay cái bếp lò cũng có thể sai lầm thảm hại ra sao… kèm theo những bài học có thể áp dụng trực tiếp vào game, cả kỹ thuật số lẫn phi kỹ thuật số. Ngoài ra, để tìm hiểu các cách trình bày dữ liệu game cho người chơi một cách hiệu quả và sáng tạo, tôi gợi ý bất kỳ cuốn nào trong bộ sách của Edward Tufte: *The Visual Display of Quantitative Information*, *Envisioning Information*, và *Visual Explanations*.

Nếu bạn chủ yếu quan tâm tới video game, có vô số nguồn tài liệu xuất sắc về UI trên máy tính nhiều đến mức khó mà liệt kê hết ở đây. Nếu bạn có nguồn yêu thích nào của riêng mình, hãy để lại bình luận trên bài blog này, hoặc đăng lên Twitter kèm thẻ #GDCU.

### Bài chơi về nhà

Bài chơi về nhà tiếp nối từ tuần trước là sắp xếp một buổi playtest mù, và cần hoàn thành chậm nhất vào thứ Năm tuần này (27 tháng 8). Hãy tiếp tục thực hiện việc này nếu bạn chưa làm xong.

Nhiệm vụ còn lại của bạn, cũng trước thứ Năm tuần này, là phân tích phản biện game của mình **dưới góc độ giao diện người dùng**. Hãy nghĩ về các buổi playtest từ trước tới nay, xem người chơi đã gặp rắc rối với những luật chơi nào. Những loại thành phần game hay bảng trợ giúp người chơi nào sẽ giúp họ dễ nhớ hơn?

Hãy lập một **kế hoạch giao diện người dùng** cho phiên bản hoàn chỉnh của game. Kế hoạch này cần bao gồm những nội dung sau:

- Danh sách đầy đủ toàn bộ các thành phần game sẽ có mặt trong bản game hoàn chỉnh.

- Với mỗi thành phần, hãy mô tả chi tiết những gì bạn dự định sử dụng. Chẳng hạn, nếu bạn có “một quân cờ đại diện cho mỗi người chơi”, thì có bao nhiêu quân cờ tất cả? Chúng có màu gì? Hình dáng ra sao? Chúng sẽ làm bằng kim loại, nhựa, gỗ hay chất liệu nào khác?

- Nếu có các lá bài, hãy mô tả một lá bài mẫu. Những thông tin nào sẽ hiển thị trên mỗi lá bài? Lá bài sẽ đặt theo chiều “dọc” hay “ngang”? Thông tin sẽ được bố cục như thế nào – từng mục sẽ nằm ở vị trí nào trên lá bài? Chúng sẽ được trình bày ra sao – bạn dự định dùng những màu sắc, hình khối và từ khoá nào (nếu có)? Nếu có nhiều *loại* bài khác nhau, hãy làm điều này cho từng loại.

- Nếu có bàn cờ, hãy mô tả bố cục của bàn cờ. Tương tự như với lá bài, hãy cân nhắc xem những thông tin nào sẽ hiển thị trên bàn cờ, bố cục ra sao và được trình bày như thế nào.

- Nếu có các thành phần khác, hãy cung cấp thông tin tương tự như những mục đã liệt kê ở đây.

Danh sách này chủ yếu để bạn tự tham chiếu, và mục đích của nó là giúp bạn lắp ráp bản game hoàn chỉnh (việc bạn sẽ làm vào tuần tới) một cách dễ dàng nhất có thể. Danh sách này cũng đóng vai trò như một bước kiểm tra tính thực tế: bạn có sẵn tất cả các thành phần mình cần chưa? Nếu chưa có một số món, hãy tính xem bạn định tự làm hay mua chúng như thế nào và ở đâu.

**Đăng kế hoạch UI của bạn lên diễn đàn** chậm nhất vào thứ Năm tuần này (27 tháng 8), 12 giờ trưa theo giờ GMT.

Trước thứ Hai tuần tới (31 tháng 8), **hãy đọc và phản hồi ít nhất ba bài đăng khác cùng Level với bạn**, ưu tiên những bài chưa có phản hồi nào. Việc đọc bài của người khác có thể gợi cho bạn vài ý tưởng để áp dụng vào chính dự án của mình. Bạn cũng có thể chia sẻ những ý tưởng mình sẵn có cho người khác, giúp họ cải thiện dự án của họ.



# Level 18: Lần lặp cuối cùng

<p class="src">Nguyên tác: *Game Design Concepts*, Level 18: The Final Iteration, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/08/27/level-18-the-final-iteration/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Chúng ta đang tiến gần đến chặng cuối của cuộc phiêu lưu này, nên nếu bạn vẫn còn đồng hành tới đây, bạn xứng đáng nhận được những lời chúc mừng.

Tại thời điểm này, bạn đã tạo ra được một game. Bạn đã playtest game của mình nhiều lần, với nhiều mục đích khác nhau (từ độ vui, tính cân bằng cho tới khả năng sử dụng). Bạn đã có trong tay danh sách các vật liệu cần lắp ráp, cùng danh sách những việc phải làm để hoàn thiện chúng. Tất cả những gì còn lại trong Dự án Thiết kế chỉ là hoàn tất nó.

### Bài đọc / Tài liệu xem thêm

Không có.

### Về tay nghề chế tác

Có người sẽ thắc mắc, tại sao phải cất công chế tác các thành phần chất lượng cao cho một game làm gì? Suy cho cùng, cốt lõi của game nằm ở cơ chế, còn các quân cờ hay thẻ bài chỉ là hình hài vật chất của cơ chế mà thôi. Do đó, dùng thành phần nào mà chẳng tốt như nhau. Bỏ qua các vấn đề về giao diện người dùng (UI), sao không dùng luôn cái bản mẫu mà bạn vẫn dùng bấy lâu nay và gọi *đó* là sản phẩm cuối cùng… kể cả những tấm thẻ viết tay nguệch ngoạc?

Tôi có một vài câu trả lời cho thắc mắc này.

Thứ nhất, nếu các thành phần vật chất là hiện thân hữu hình của luật chơi, thì với tư cách là nhà thiết kế, bạn nên dành cho chúng sự chăm chút tương xứng, sao cho vẻ đẹp bên ngoài của game hoà hợp với vẻ đẹp bên trong của cơ chế.

Thứ hai, bạn nên tự hào về game của mình. Các thành phần vật chất cũng là một tuyên ngôn thiết kế không kém gì luật chơi. Điều mà những thành phần này nói với người chơi là: nhà thiết kế game cảm thấy game của họ đủ chất lượng để xứng đáng có được những thành phần chất lượng cao. Dùng một phép so sánh thế này: nếu bạn là một đầu bếp và đang làm một chiếc bánh mì kẹp bơ đậu phộng đơn giản, có lẽ bạn chẳng ngại ăn trên một chiếc đĩa giấy mỏng manh; nhưng nếu bạn đã dày công chuẩn bị một bữa tối thượng hạng gồm chín món cầu kỳ, hãy tìm những chiếc đĩa xịn hơn để bày biện nó.

Thứ ba, nếu sau này bạn dự định thương mại hoá và bán game của mình, chất lượng của các thành phần là một trong những thứ đầu tiên mà một khách hàng tiềm năng sẽ nhìn thấy. Nhiều dòng Eurogame thực chất còn in hẳn một bức ảnh thật đẹp chụp các thành phần của game lên mặt sau hộp như một điểm nhấn thu hút người mua. Về bản chất, họ đang nói rằng: “Nếu bạn mua game này, bạn sẽ nhận được những thành phần xịn sò thế này đây.” Ngay cả khi bạn chưa có kế hoạch bán cái game mình đang làm *ngay lúc này*, việc trải qua quy trình đó vẫn là một bước thực hành tốt cho các dự án trong tương lai.

Cuối cùng, hãy nhớ rằng game của bạn chính là đại diện cho con người bạn với tư cách một nhà thiết kế. Nếu bạn phớt lờ thứ duy nhất mà mọi người chơi đều sẽ nhìn thấy, điều đó nói lên điều gì về bạn? Phải chăng nó ngụ ý rằng bạn không đủ quan tâm đến dự án của mình để bỏ thêm chút công sức? Phải chăng nó có nghĩa là bạn không tự hào về thành quả của chính mình? Hay nó có nghĩa là bạn thiếu tự tin? Nếu bạn dự định dùng game này (hoặc một game khác) làm một phần trong hồ sơ năng lực (portfolio) thiết kế chuyên nghiệp của mình, hãy nghĩ xem nó sẽ hiện lên thế nào trong mắt các trường học hoặc nhà tuyển dụng tiềm năng. Cũng giống như lý do bạn ăn mặc chỉnh tề khi đi phỏng vấn xin việc, hãy trau chuốt diện mạo cho game của bạn trước khi phát hành nó.

### Thẩm mỹ phản chế tác

Bạn có thể đẩy lập luận này đi xa hơn nữa. Một số game *thương mại* được làm ra với chất lượng sản xuất *cố tình* sơ sài. Bản in đầu tiên của *[Kill Doctor Lucky](http://www.boardgamegeek.com/boardgame/257)* (và phần còn lại trong các game từ nhà phát hành gốc của nó) có những lá bài chỉ được in một màu trên loại giấy mỏng manh với dòng chữ đơn giản và hoàn toàn không có hình minh hoạ. Game thậm chí còn không kèm theo các thành phần phổ biến như quân cờ hay xúc xắc, và nó được bán trong một chiếc phong bì giấy mỏng với luật chơi in thẳng lên túi – thậm chí chẳng có cả sách hướng dẫn in rời. Trong thế giới số, *[Kingdom of Loathing](http://www.kingdomofloathing.com/)* là một game trình duyệt trực tuyến sử dụng toàn bộ hình vẽ người que nguệch ngoạc cho phần đồ hoạ của game. Trông cứ như thể những người này chẳng thèm cố gắng gì cả, vậy mà game của họ vẫn thu hút rất đông người chơi. Tại sao không làm y như vậy với chính game của bạn?

Tôi cho rằng những game này thực chất lại có giá trị sản xuất rất *cao*. Mỗi game đều mang lại một phong cách thẩm mỹ thị giác nhất quán và một ấn tượng mạnh mẽ, hoàn toàn đồng điệu với hệ giá trị của người sáng tạo cũng như cơ chế của game.

Trong trường hợp của *Kill Doctor Lucky*, toàn bộ *mục đích* của cả dòng game này, và thực chất là *tuyên ngôn sứ mệnh* của James Ernest, chính là việc các game đang trở nên quá đắt đỏ vì nhồi nhét đủ thứ thành phần thừa thãi. Tại sao phải bận tâm trả thêm một đô la cho hai viên xúc xắc trong khi có lẽ bạn đang có hàng tá viên xúc xắc vứt lăn lóc từ các game khác mà bạn sở hữu? Và đúng là những lá bài đó mỏng manh thật… nhưng nếu bạn lỡ làm hỏng chúng, ôi dào, cứ ra ngoài và mua lại bộ game khác. Bộ game đó có giá còn rẻ hơn cả cốc mocha latte bạn uống ở Starbucks sáng nay.

Với *Kingdom of Loathing*, game này là một tác phẩm nhại lại (parody) các game cùng thể loại. Đã là một bản nhại, phong cách đồ hoạ cố tình làm thô sơ chính là một lựa chọn có chủ đích, tạo nên sự tương phản rõ nét với xu hướng tập trung vào hình ảnh trau chuốt ở các game khác. Và toàn bộ thời gian không phải đổ vào việc vẽ hình người que đã được dồn hết vào phần viết lời cho game, mà (thành thực mà nói) có chất lượng cao hơn nhiều so với vô số game có đồ hoạ lộng lẫy ngoài kia.

Vì vậy, nếu bạn có một game mà chất lượng sản xuất “thấp” tỏ ra hợp lý – chẳng hạn bạn đang làm một game về cuộc sống ở khu nhà xe lưu động, hoặc một game về loài chim ác là với mục tiêu xây tổ từ những món đồ đồng nát bóng loáng nhất, đại loại thế – thì hãy cứ tự nhiên chế tác game của bạn theo hướng đó. Nhưng ngay cả trong trường hợp này (hay tôi nên nói là *đặc biệt* trong trường hợp này), hãy biến chất lượng và diện mạo của từng thành phần thành một quyết định thiết kế *có chủ đích*. Bạn sẽ nhận ra rằng việc thực hiện điều này sao cho trông thật chân thực có khi còn đòi hỏi nhiều kỹ năng hơn so với việc chỉ đơn thuần làm một game với các thành phần chất lượng cao tiêu chuẩn.

### Mẹo nhanh

Khi in thẻ bài:

- Hãy in trên giấy bìa dày, đừng dùng giấy in văn phòng thông thường.

- Nếu bạn không in màu, ít nhất hãy cân nhắc in trên giấy bìa màu, chọn tông màu ăn nhập với phần còn lại của game.

- Hãy đảm bảo các lá bài dễ đọc sau khi in ra. Đôi khi bản in thực tế trông không giống hệt như những gì hiển thị trên màn hình máy tính.

- Hãy dùng khung hình chữ nhật bo góc để đánh dấu các lá bài trong phần mềm in ấn, sau đó tự tay cẩn thận cắt rời chúng bằng kéo. Hoặc, nếu bạn có dụng cụ bấm bo góc (có bán ở hầu hết các cửa hàng đồ thủ công/sở thích), hãy dùng nó để tiết kiệm cho bản thân rất nhiều công sức. Các góc bo tròn cầm trên tay sẽ êm ái hơn; góc vuông nhọn có thể chọc vào tay rất khó chịu.

- Nếu bạn muốn làm thật xịn, hãy mang thẻ bài đi ép plastic (điều này đồng nghĩa với việc bạn sẽ cắt bo góc trên lớp màng ép plastic chứ không phải cắt trực tiếp vào thẻ bài). Cách này sẽ giúp thẻ bài gần như không thể bị phá huỷ và chống thấm nước, dù chi phí có thể hơi đắt. Như một giải pháp thay thế ít tốn kém hơn, một số cửa hàng đồ thủ công có bán bình xịt phủ nhựa giúp mang lại cho thẻ bài cảm giác cầm nắm tương tự như bộ bài tây tráng nhựa tiêu chuẩn. Hãy lưu ý xịt thật đều tay để thẻ bài không bị vón cục hay lồi lõm.

- Hãy in thẻ bài hai mặt nếu có thể, với một mặt lưng tiêu chuẩn. Lưu ý rằng mặt lưng là hình ảnh phản chiếu qua gương của mặt trước, vì vậy những gì in ở bên trái của mặt sau tờ giấy sẽ nằm đè lên bên phải của mặt trước. Ngoài ra, hãy hết sức cẩn thận khi in hai mặt, vì chỉ cần một độ lệch nhỏ ở một mặt cũng có thể khiến cả tờ in không dùng được. Hãy cố gắng căn chỉnh sao cho hai mặt khớp khít với nhau.

Khi in bàn cờ:

- Đừng chỉ in trên giấy bìa đơn thuần. Nó sẽ mang lại cảm giác mỏng manh hơn hẳn so với hầu hết các bàn cờ game mà bạn quen dùng. Hãy thử bồi nó lên bìa các-tông phẳng, bìa mô hình (poster board), hoặc tấm xốp mô hình (foam core).

- Nếu bạn phải cắt bìa các-tông hoặc tấm xốp mô hình theo một kích thước cụ thể, hãy thử cắt nháp ở một góc trước. Một số dụng cụ sẽ không cắt gọn được mà thay vào đó sẽ làm toàn bộ mép cắt bị xơ tướp, lởm chởm và xấu xí.

- Việc in một bàn cờ cỡ lớn trên một tờ giấy khổ rộng duy nhất rất tốn kém. In nó trên bạt vinyl còn đắt đỏ hơn nữa. Một giải pháp thay thế chi phí thấp là chia nhỏ bàn cờ lớn thành nhiều tờ giấy khổ tiêu chuẩn, sau đó dán bồi chúng lên một tấm nền cứng cáp. Nếu muốn làm chỉn chu hơn nữa, thay vì in trên giấy thường, hãy in trên giấy decal nguyên tờ. Sau đó, bạn chỉ việc bóc lớp đế ra và dán lên tấm nền mà không cần phải lo chuyện bôi keo… nhưng hãy cẩn thận khi dán để tránh tạo nếp nhăn.

- Để làm một bàn cờ có thể gập lại được, hãy đặt hai tấm bìa nhỏ hơn nằm cạnh nhau và dán nối chúng bằng băng dính trong (chẳng hạn như băng dính đóng hàng). Chừa lại một khoảng hở nhỏ ở giữa hai tấm bìa, nơi chỉ có lớp băng dính (đây chính là nếp gập của bàn cờ). Một khi bạn đã dán mặt bàn cờ chính đè lên trên, có thể bạn thậm chí sẽ chẳng nhận ra lớp băng dính đó nữa.

Khi làm xúc xắc tuỳ chỉnh:

- Hãy in lên giấy decal, cắt vừa kích thước, và dán đè lên các mặt của những viên xúc xắc có sẵn.

- Hãy chừa lại một khoảng trống nhỏ ở mép mỗi mặt xúc xắc (nói cách khác, hãy cắt miếng decal nhỏ hơn một chút so với kích thước thực tế của mặt xúc xắc). Cách này sẽ tránh được tình trạng các mẩu giấy thừa thò ra xung quanh các cạnh.

- Đối với xúc xắc tiêu chuẩn (nền trắng, các chấm lõm màu đen), các chấm đen có thể vẫn bị lộ xuyên qua ngay cả khi bạn đã dán decal đè lên. Nếu gặp trường hợp này, hãy dán thêm một hoặc hai lớp decal trắng trơn lên mặt xúc xắc trước, rồi mới dán miếng decal hoàn chỉnh ở lớp ngoài cùng. Cách này sẽ làm giảm hoặc xoá bỏ hoàn toàn hiệu ứng nhìn xuyên thấu đó.

- Nếu bạn thực sự muốn làm thật xịn, có một số nhà sản xuất game bán loại xúc xắc trắng có các mặt được làm lõm xuống. Đây là lựa chọn lý tưởng, vì bạn có thể dán miếng decal vào phần lõm đó mà không lo nhãn dán bị bong tróc sau nhiều lần sử dụng. Tuy nhiên, loại này có thể hơi khó tìm.

Tô màu cho các quân cờ:

- Nếu bạn có nhiều quân cờ bằng gỗ mộc (như các khối lập phương hay quân tốt) và muốn phân biệt chúng bằng màu sắc, cách dễ nhất là đổ nước vào một chiếc bát cùng một chút phẩm màu thực phẩm, sau đó ngâm các quân cờ vào rồi phơi khô. Tôi khuyên bạn nên làm việc này theo hai giai đoạn. Đầu tiên, hãy thử nghiệm trên một quân cờ duy nhất cho mỗi màu để xem màu sắc lên thế nào (một số màu có thể không lên rõ như các màu khác, hoặc bạn có thể thấy mình cần ngâm lâu hơn hay nhanh hơn; thà phát hiện ra điều này *trước* khi làm hỏng toàn bộ kho quân cờ của bạn còn hơn). Sau đó, một khi đã tìm ra công thức hiệu quả, hãy lặp lại đồng loạt cho tất cả số quân cờ còn lại.

- Bạn cũng có thể sơn thủ công từng quân cờ gỗ, nhưng cách đó tốn thời gian và tẻ nhạt hơn nhiều, đồng thời tiền sơn cũng đắt hơn một chút.

- Nếu bạn dùng quân cờ bằng nhựa, việc dễ nhất cần làm là kiểm tra với nhà cung cấp xem chúng có sẵn các màu khác nhau hay không. Việc tự tô màu nhựa bằng tay không hề dễ dàng. Nếu bạn thấy bắt buộc phải phân biệt các quân cờ nhựa bằng phương pháp thủ công, hãy cân nhắc sử dụng các dải băng dính nhỏ hoặc chấm decal màu thay vì cố gắng nhuộm màu trực tiếp lên nhựa.

- Nếu bạn có các quân cờ bằng kim loại và cần tô màu cho chúng, sơn có lẽ là lựa chọn tốt nhất. Chính những cửa hàng đồ thủ công bán mô hình kim loại nhiều khả năng cũng sẽ bán cả sơn và các vật liệu khác để bạn tự sơn chúng. Lưu ý rằng việc này có thể rất tốn kém và mất thời gian, nhưng nếu ngay từ đầu bạn đã dùng đến phụ kiện kim loại thì có lẽ chi phí cũng không phải là mối bận tâm của bạn rồi.

Khi in luật chơi:

- Luật chơi *chính là* game, vì vậy đừng lơ là phần này! Tối thiểu hãy in chúng trên loại giấy có chất lượng tốt.

- Hãy cân nhắc xem liệu có phù hợp để “khoác chủ đề” cho bản luật chơi theo đúng tinh thần game của bạn hay không. Ví dụ, một game về tàu hoả có thể trình bày luật chơi giống như một bảng giờ tàu chạy. Một game về điều hành nhà hàng có thể đặt luật chơi lồng bên trong một cuốn thực đơn nhà hàng bọc nhựa. Một game về sưu tầm tác phẩm nghệ thuật cổ điển có thể trưng bày một vài bức hoạ ngay trên các trang luật chơi.

- Hãy đảm bảo phông chữ của bản luật chơi dễ đọc. Đừng quá ham hố sự dễ thương với các phông chữ cách điệu – dùng chúng cho phần tiêu đề thì ổn, nhưng với phần nội dung chính của luật chơi, hãy nhớ rằng người chơi thực sự cần phải *đọc* được chúng.

- Và vì tất cả những gì thiêng liêng nhất trên đời, hãy kiểm tra đi kiểm tra lại hai, ba lần bản luật chơi của bạn về lỗi chính tả, ngữ pháp và sự mạch lạc trong câu chữ. Trước đây bạn đã làm việc này rồi, nhưng hãy làm lại lần nữa – lần này mới thực sự tính điểm đấy.

- Đồng thời hãy kiểm tra văn bản luật chơi của bạn để chắc chắn rằng chúng *chính xác*. Rất có thể bạn đã thực hiện hàng loạt thay đổi đối với cơ chế của game trong suốt quá trình làm dự án, và điều cuối cùng bạn muốn xảy ra là vô tình in nhầm một bản luật chơi cũ kỹ từ trước khi bạn đưa ra những thay đổi then chốt đó!

### Mọi thứ đều là một quyết định thiết kế

Nếu bạn chỉ gom bừa một mớ thành phần ngẫu nhiên lại với nhau, đó là một quyết định do bạn đưa ra. Nếu bạn tự tay đẽo gọt từng quân cờ từ cành cây trong sân sau nhà mình, đó cũng là một quyết định có chủ đích. Nói ngắn gọn, mọi thứ bạn làm cho game của mình đều là một quyết định mà bạn, với tư cách là nhà thiết kế, phải chịu trách nhiệm.

Vì vậy, hãy đưa ra những quyết định của bạn… nhưng hãy đưa ra chúng với đôi mắt mở to tỉnh táo. Hãy cân nhắc từng thành phần và xem nó hoà nhập thế nào vào tổng thể thẩm mỹ thị giác lẫn xúc giác của trải nghiệm chơi.

Giờ thì, hãy bắt tay vào việc và tạo nên phiên bản hoàn chỉnh cho game của bạn đi nào.

### Bài chơi về nhà

Trong các lớp học trực tiếp của mình, tôi thường chỉ cho sinh viên một dịp cuối tuần duy nhất để chế tác mọi thứ. Họ vẫn làm được, và vào thứ Hai họ thường đến lớp trong bộ dạng vô cùng mệt mỏi, kể rằng đêm hôm trước họ đã thức đến 3 giờ sáng hoặc muộn hơn chỉ để hoàn thiện nốt mọi thứ.

Điều họ không nói ra (dù khi bị gặng hỏi thì họ *cũng* miễn cưỡng thừa nhận) là lý do khiến họ phải thức khuya như vậy là do họ đã trì hoãn. Nhìn vào những gì cần làm để chế tác game của bạn, có lẽ nó trông giống như một đầu việc khá nhỏ nhặt. Xin cảnh báo trước rằng việc chế tác phiên bản cuối cùng sẽ ngốn nhiều thời gian hơn bạn nghĩ rất nhiều.

Nhưng bạn vẫn có thể hoàn thành nó trong một dịp cuối tuần.

Bạn chỉ có duy nhất một mục tiêu vào cuối tuần này: **hoàn thành Dự án Thiết kế của bạn**. Hãy tạo ra một phiên bản cuối cùng, sử dụng những thành phần có chất lượng tốt nhất mà bạn có thể tìm được.

Vào thứ Hai, nếu có điều kiện, hãy **đăng game của bạn lên wiki của khoá học**. Tôi khuyên bạn nên dùng wiki chứ không phải diễn đàn, vì diễn đàn không hỗ trợ hình ảnh hay tệp đính kèm. Dưới đây là những gì bạn nên đăng:

- Một phần giới thiệu ngắn gọn: bạn là ai, tên game của bạn là gì, game của bạn nói về điều gì (tóm tắt).

- Một đôi lời chia sẻ ngắn từ tác giả: tại sao bạn lại chọn làm *chính* game này, nguồn cảm hứng của bạn là gì, bạn lấy ý tưởng từ đâu?

- Một tệp chứa bộ luật chơi hoàn chỉnh, bao gồm cả danh sách toàn bộ các thành phần cần thiết.

- Nếu một số thành phần được chế tác tuỳ chỉnh (chẳng hạn như thẻ bài, xúc xắc hoặc bàn cờ tuỳ chỉnh), hãy đính kèm các tệp máy tính bạn đã dùng để in chúng (nếu có), và kèm theo hướng dẫn in ấn cho bất kỳ ai muốn tự in một bản sao game của bạn.

- Nếu có điều kiện, hãy chụp một bức ảnh các thành phần hoàn chỉnh của game (có thể bày ra như một ván chơi đang diễn ra, hoặc đơn giản là xếp thẳng hàng tất cả trên mặt bàn) và đăng bức ảnh đó lên.

Hãy nhớ rằng, bạn đã đi gần tới đích rồi! Chỉ cần một cú hích nỗ lực cuối cùng nữa thôi là bạn đã có thể lùi lại một bước và chiêm ngưỡng một tác phẩm tuyệt vời do chính tay mình tạo nên.



# Level 19: Phê bình và phân tích game

<p class="src">Nguyên tác: *Game Design Concepts*, Level 19: Game Criticism and Analysis, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/08/31/level-19-game-criticism-and-analysis/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Nếu bạn đã đi được đến chặng này và theo kịp khoá học theo thời gian thực… thì hẳn bạn có một ý chí kiên cường, cùng rất nhiều thời gian rảnh.

Hãy lùi lại một bước và nhìn lại những gì bạn đã làm được. Và hãy nhận ra rằng đây không phải điểm kết thúc của hành trình, mà mới chỉ là sự khởi đầu.

Hôm nay, chúng ta sẽ đổi hướng một chút và chuyển sự chú ý sang phê bình game. Tại sao chúng ta lại phải quan tâm đến các bài đánh giá game (review), bài phê bình (critique), báo chí về game hay bất kỳ hình thức viết lách nào khác về game? Bởi vì nếu thiếu đi khả năng phân tích một game, chúng ta có thể làm ra game nhưng lại chẳng thể thảo luận về chúng với nhau, và do đó cũng không thể cải thiện chúng được.

Một nhà thiết kế game không nhất thiết phải là một nhà phê bình lão luyện (và ngược lại), nhưng hiểu biết về cách phân tích game một cách phản biện là một kỹ năng hữu ích nên có. Với khả năng này, một nhà thiết kế có thể học hỏi nhiều hơn khi chơi game của người khác, tìm ra điểm nào hiệu quả, điểm nào không (và tại sao), rồi áp dụng những bài học đó vào thiết kế của chính mình. Học từ sai lầm của người *khác* rẻ hơn nhiều so với học từ sai lầm của chính bạn.

### Bài đọc / Tài liệu xem thêm

Hãy đọc bài viết sau:

- *[Phê bình game, tại sao chúng ta cần nó, và tại sao các bài đánh giá thông thường không phải là nó](http://playthisthing.com/game-criticism-why-we-need-it-and-why-reviews-arent-it)*, của Greg Costikyan. Tôi có thể viết dài dòng về sự khác biệt giữa một bài "đánh giá game" (game review) và một bài "phê bình game" (game critique), nhưng Greg đã làm điều đó rồi, và còn súc tích, rõ ràng hơn tôi có thể viết rất nhiều.

### Phân tích phản biện

Trước đây tôi từng đề cập rằng một kỹ năng thiết kế game quan trọng cần có là khả năng phân tích phản biện game của người *khác*. Cá nhân tôi nghĩ khoảng một nửa lý do giúp tôi tiến xa được như hiện nay trong sự nghiệp là nhờ khả năng chơi một game và đưa ra những phản hồi mang tính xây dựng trực diện, thực sự hữu ích cho nhà thiết kế khác. Sự hữu ích đó giúp tôi kết giao được với bạn bè ở nhiều nơi, và tôi muốn bạn cũng có được cơ hội tương tự.

Hãy coi Dự án Thiết kế của riêng bạn như thể, nếu chưa hoàn thành, thì ít nhất cũng đã "nộp bài" xong (nếu đây là một lớp học thông thường). Hãy gác nó sang một bên, và chúng ta hãy cùng xem xét một vài dự án khác. Đó là một cách luyện tập tốt, và thậm chí có thể giúp bạn có thêm những người bạn vượt ra ngoài khuôn khổ khoá học này.

Lần này, chúng ta sẽ đi theo một quy trình hơi khác so với trước. Chúng ta sẽ tạm cởi bỏ chiếc mũ của nhà thiết kế game trong chốc lát, và đội lên chiếc mũ của *nhà phê bình game*.

### Đánh giá và phê bình

Chúng ta không thường xuyên nghe thấy cụm từ "nhà phê bình game" (game critic). Đặc biệt là với video game, chúng ta hay gặp từ "người đánh giá game" (game reviewer) hơn. Đánh giá (Review). Phê bình (Critique). Người đánh giá (Reviewer). Nhà phê bình (Critic). Đây có phải là những từ đồng nghĩa không? Sự khác biệt nằm ở đâu?

Như Costikyan đã chỉ ra, sự khác biệt nằm ở mục đích của bài viết. Nói ngắn gọn, một *người đánh giá* hỗ trợ người tiêu dùng đưa ra quyết định nên mua hay không nên mua. Một *nhà phê bình* viết về một game và lý giải tại sao nó quan trọng hoặc không quan trọng, có giá trị hoặc không có giá trị, hay những khía cạnh tương tự. Vì chúng ta cũng thường nghe đến thuật ngữ "báo chí game" (game journalism), tôi muốn bổ sung thêm rằng một *nhà báo* viết về các tin tức trong lĩnh vực này. Theo đó, một người đánh giá viết về *Settlers of Catan* có thể nói rằng đây là một game xuất sắc mà bạn nên mua ngay lập tức; một nhà phê bình có thể viết về tầm quan trọng lịch sử của nó trong việc đưa dòng game Eurogame vào nước Mỹ, hoặc phân tích các cơ chế của nó và cách game xử lý việc giảm thiểu thời gian chờ chết của người chơi, cân bằng giữa may mắn và kỹ năng để mọi lứa tuổi đều tiếp cận được, v.v.; còn một nhà báo có thể viết về việc một phiên bản mới trong dòng game sắp phát hành, hay một nhà phát hành mới giành được bản quyền game, hoặc chuyện nhà thiết kế kết hôn với một người nổi tiếng, nếu bất kỳ sự kiện nào trong số đó xảy ra.

Đối với các nhà thiết kế game, phê bình mới là thứ quan trọng nhất, bởi vì phê bình có thể trực tiếp cung cấp chất liệu cho các thiết kế hiện tại và tương lai của chúng ta.

Không phải mọi bài phê bình đều thuộc nhóm này. Một bài phê bình coi cờ vua là một game gia trưởng cổ suý cho tư tưởng chống nữ quyền sẽ không đặc biệt hữu ích nếu bạn chỉ đang cố gắng thiết kế một game chiến thuật hấp dẫn, *tách rời* khỏi các bình luận xã hội. Nhưng một bài phê bình khác về chính game đó có thể bàn về các cơ chế và động lực (dynamics), điều gì hiệu quả và điều gì không, cũng như cách mọi thứ khớp nối với nhau để tạo nên một loại game tồn tại bền bỉ qua nhiều thế kỷ. Và *điều đó* hẳn sẽ rất hữu ích, bạn có thấy vậy không?

### Phân tích phản biện một game: Quy trình thực hiện

Đầu tiên, hãy truy cập vào wiki của khoá học và chọn lấy một game bất kỳ (không phải game của bạn). Hãy thoải mái lướt qua các dự án đã được đăng tải, xem qua phần mô tả ngắn và hình ảnh ở đầu bài, rồi chọn một game trông có vẻ thú vị. **Hãy làm điều này ngay cả khi bạn chưa hoàn thành dự án của chính mình.**

Tiếp theo, hãy tải các thành phần của game về. Ở đó hẳn sẽ có đủ tài nguyên để bạn dựng nên game. Bạn có thể làm nhanh một bản mẫu bằng giấy thô sơ miễn là chứa đủ thông tin, hoặc in chúng ra giấy thường. Bạn thậm chí có thể làm theo hướng dẫn đi kèm để tự lắp ráp một phiên bản chất lượng cao cho riêng mình, dù việc này có thể tốn nhiều thời gian và tiền bạc hơn mức bạn sẵn sàng bỏ ra lúc này.

Tiếp theo, hãy đọc luật chơi và sau đó chơi thử game. Bạn có thể tự chơi một mình nếu các cơ chế cho phép, hoặc rủ thêm một vài người bạn tụ tập lại cho một buổi playtest cuối cùng. Hãy chơi với tư cách là một *nhà thiết kế*, chú ý đến các cơ chế, động lực (dynamics) và thẩm mỹ (theo nghĩa của mô hình MDA).

Cuối cùng, hãy chiêm nghiệm lại trải nghiệm chơi của bạn. Những mục tiêu thiết kế hiển hiện của game là gì? Nó có đạt được những mục tiêu đó không? Tại sao có hoặc tại sao không? Các cơ chế của game là gì? Trải nghiệm chơi ra sao? Mối liên hệ giữa hai yếu tố đó là gì? Bạn có tìm thấy chiến thuật nào có thể khai thác lỗ hổng (exploit) không, hay game có vẻ được cân bằng tốt? Bạn đã phải đưa ra những kiểu quyết định thú vị nào (và cả những quyết định kém thú vị nào) trong suốt quá trình chơi? Bạn cảm thấy đâu là phần cốt lõi của game?

Hãy viết những điều này ra. Bao gồm các nội dung sau trong bài phân tích của bạn:

- Tên của game và tên nhà thiết kế (một phần là để tập thói quen ghi nhận công sức đúng người đúng chỗ, một phần là để nếu bạn vô tình đăng nhầm chỗ thì mọi người cũng dễ dàng chuyển bài về đúng nơi).

- Mô tả các cơ chế cốt lõi của game. Bạn không cần phải chép lại toàn bộ luật chơi, nhưng nên mô tả lối chơi cơ bản của game và những quyết định chính mà người chơi phải đưa ra, như thể người đọc chưa từng chơi game này bao giờ.

- Mô tả các động lực (dynamics) và thẩm mỹ theo mô hình MDA, đồng thời chỉ ra cách chúng nảy sinh từ các cơ chế (hoặc phán đoán, nếu bạn không chắc chắn).

- Nêu rõ các mục tiêu thiết kế của game. Nhà thiết kế đang cố gắng làm điều gì? Sau đó, hãy nhận xét xem bạn cảm thấy game có đáp ứng được những mục tiêu đó không, và tại sao có hoặc tại sao không.

- Nếu có bất kỳ điều gì đáng chú ý khác trong game (chẳng hạn như một vấn đề cụ thể về cân bằng game hoặc một cách sử dụng thành phần game độc đáo), hãy nêu ra.

- Cuối cùng, nếu bạn là nhà thiết kế, bạn sẽ thay đổi điều gì ở game này (nếu có)? Hãy đưa ra những đề xuất cụ thể. Ví dụ, đừng chỉ nói "Tôi sẽ làm cho game có tính tương tác giữa người chơi cao hơn" hay "Tôi sẽ sửa vấn đề mà tôi đã chỉ ra ở trên" – hãy nói rõ bạn sẽ sửa chúng *như thế nào*. Những luật chơi nào sẽ thay đổi, và chúng sẽ đổi thành gì? Bạn có thay đổi bất kỳ đối tượng hay giá trị thông số nào trong game không?

Hãy nhớ rằng, độc giả của bạn là những nhà thiết kế game khác. Hãy viết bài phân tích sao cho các nhà thiết kế khác có thể học hỏi được từ những sai lầm và thành công của game bạn đã chọn. Mục tiêu của bạn là chia sẻ kiến thức và thông tin, cũng như khám phá ra những bài học mới về điều gì khiến một game vận hành hiệu quả hoặc không hiệu quả. Mục tiêu của bạn không phải là chấm điểm đánh giá.

### Bài chơi về nhà

Hãy đăng bài phân tích phản biện của bạn dưới dạng bình luận trên trang wiki. Truy cập vào trang của game bạn đã chọn và để lại bình luận. Tôi rất khuyến khích bạn soạn thảo bài phân tích trước trong một trình xử lý văn bản nào đó, sau đó sao chép và dán vào khi đã hoàn tất. Hãy hoàn thành việc này vào hoặc trước ngày kết thúc khoá học (Chủ nhật, ngày 6 tháng 9). Bạn sẽ không có thêm bài chơi về nhà nào khác vào thứ Năm tuần này, vì vậy hãy thong thả dành thời gian cho bài này và làm thật kỹ lưỡng.

Bạn chỉ cần làm việc này cho một game. Nếu bạn *muốn* đưa ra phản hồi cho nhiều game hơn thì cứ tự nhiên, nhưng hãy hoàn thành bài phân tích đầu tiên của mình trước để đảm bảo bạn có đủ thời gian làm cho những người khác.



# Level 20: Tổng kết khoá học và những bước tiếp theo

<p class="src">Nguyên tác: *Game Design Concepts*, Level 20: Course Summary and Next Steps, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/09/03/level-20-course-summary-and-next-steps/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.</p>

Vậy là chúng ta đã đi đến hồi kết của khoá học. Tôi rất trân trọng thời gian mà bạn đã bỏ ra, nếu bạn đã đọc đến tận đây và đồng hành cùng tôi từ đầu đến cuối. Tôi hy vọng rằng những gì bạn nhận được từ khoá học này có giá trị lớn hơn những gì bạn đã bỏ ra.

Chúng ta đã đi qua rất nhiều chủ đề trong khoá học này. Chúng ta bắt đầu bằng việc xây dựng những viên gạch đầu tiên cho hệ từ vựng chuyên môn để có thể thảo luận về game và thiết kế game. Chúng ta đã tìm hiểu quy trình thiết kế game, đặc biệt là lợi thế của việc làm mẫu nhanh và lặp. Chúng ta đã bóc tách khái niệm "game" thành các yếu tố hình thức, và học cách phân tích riêng lẻ từng yếu tố một. Chúng ta đã bàn về những khái niệm phổ biến thường gặp trong thiết kế game: khung lý thuyết MDA, các vòng phản hồi, sự tự nảy sinh và tính chủ đích, lý thuyết dòng chảy (flow), các loại quyết định, các kiểu niềm vui và các nhóm người chơi. Chúng ta đã xem xét tự sự và những vai trò đa dạng mà nó có thể đảm nhiệm trong một trải nghiệm game phi tuyến tính. Chúng ta cũng nhìn nhận game không chỉ là một phương tiện giải trí, mà còn là một loại hình nghệ thuật và một công cụ giáo dục.

Và dĩ nhiên, chúng ta đã trực tiếp làm game. Rất nhiều game. Một vài game nhỏ, và một dự án dài hơi hơn (mà tôi chắc rằng bây giờ tất cả các bạn đều cảm thấy là *quá* ngắn, dù các bạn đã làm việc với nó suốt cả một tháng trời). Chúng ta đã lao ngay vào thực chiến, áp dụng lý thuyết để tạo ra một game. Xuyên suốt chặng đường đó, chúng ta đã thảo luận về các kỹ thuật playtest (dưới mọi hình thức của nó), cân bằng game, và thiết kế giao diện người dùng (UI) cho game.

Đến thời điểm này, có lẽ bạn đang tự hỏi… bước tiếp theo là gì? Nếu khoá học này đã kết thúc, đâu là những chặng kế tiếp trên hành trình trở thành một nhà thiết kế game giỏi hơn? Và hành trình đó khi nào mới kết thúc?

### Những hành trình trọn đời

Vì chẳng ai trong chúng ta là hoàn hảo và sẽ không bao giờ hoàn hảo, nên *luôn luôn* có cách để chúng ta tiến bộ hơn. Nếu thiết kế game là đam mê của bạn và bạn muốn thiết kế nên những game hay hơn, bạn sẽ tiếp tục tiến bộ theo thời gian, và đây là một quá trình kéo dài chừng nào bạn còn làm game.

Không, hành trình của một nhà thiết kế game không có điểm dừng. Nhưng nó sẽ trở nên thú vị hơn, bởi vì bạn có thể kết nối các khái niệm ở tầm cao hơn một cách dễ dàng hơn nhiều. Những thứ từng ngốn của bạn cả một tháng rồi sẽ chỉ mất một tuần, và phần thời gian còn lại có thể được dùng để đầu tư nhiều hơn nữa cho các game của bạn.

Vậy thì có lẽ bạn sẽ tự hỏi, bước tiếp theo trên hành trình này là gì? Tôi đã tạo một [trang trên wiki của khoá học](http://gamedesignconcepts.pbworks.com/next-steps) chia sẻ suy nghĩ của mình, hãy ghé qua đó (và để lại suy nghĩ của chính bạn) nếu bạn đã hoàn thành khoá học này và muốn tiến lên một cấp độ mới.

### Một vài câu hỏi khác có thể bạn đang thắc mắc

Có một số câu hỏi mà tôi nhận được khá nhiều trong suốt khoá học, xoay quanh việc điều gì sẽ xảy ra khi mọi thứ khép lại. Dưới đây là câu trả lời của tôi.

***Tôi muốn chia sẻ lại một phần tài liệu này cho các sinh viên/bạn bè/đồng nghiệp khác. Tôi có thể xin quyền sử dụng nó không? Tôi có thể dẫn link tới tài liệu này từ blog/khoá học/nơi nào đó của riêng tôi không?***

Tôi đã nhận được khá nhiều email hỏi về vấn đề bản quyền sử dụng, và tôi vừa cập nhật cho blog một giấy phép Creative Commons mới để làm rõ điều này. Tóm lại là: bạn cứ thoải mái sử dụng bất kỳ phần nào hoặc toàn bộ nội dung mà tôi đã đăng tải tại đây. Suy cho cùng, tôi lập ra lớp học này là để chia sẻ kiến thức. Tuy nhiên, vui lòng ghi nhận tôi là nguồn gốc nếu bạn sử dụng nội dung của tôi. Tên tôi là Ian Schreiber, và tên của khoá học/blog này là Game Design Concepts.

***Tôi tham gia lớp học này muộn / Tôi bị chậm tiến độ, nên giờ tôi phải tự học một mình. Khoá học này sẽ ra sao khi về mặt kỹ thuật thì nó đã "kết thúc"?**** *

Tôi dự định giữ nguyên trang blog này tại đây cho các thế hệ sau. Bất kỳ ai tìm thấy nó sau này đều có thể thoải mái ghé thăm, tự học theo thời gian biểu và tốc độ của riêng mình. Dĩ nhiên họ sẽ không thể tương tác cùng các học viên khác như lúc khoá học đang diễn ra, nhưng toàn bộ tài liệu thì vẫn còn nguyên ở đây.

Trang wiki của khoá học sẽ được giữ nguyên trạng, mở công khai cho mọi người đọc. Theo nguyện vọng của đông đảo học viên, diễn đàn của khoá học cũng sẽ được duy trì như hiện tại, giúp những bạn đã đăng ký có thể tiếp tục giữ lửa cộng đồng.

***Bạn có dạy lại lớp học này nữa không?***

Hiện tại, tôi không có kế hoạch dạy lại một phiên bản *y hệt* như mùa hè này. Tuy nhiên, toàn bộ thông tin đều nằm ở đây, nên bất cứ ai muốn tự trải nghiệm Game Design Concepts đều có thể tự học theo nhịp độ của riêng mình vào bất cứ lúc nào.

***Bạn có định dạy thêm lớp học nào khác tương tự thế này không?***

*Cập nhật: *CÓ. Mùa hè năm 2010, tôi sẽ mở một khoá tương tự thế này, nhưng với nội dung mới.

Chủ đề cho mùa hè tới là **cân bằng game**. Tôi muốn đi sâu hơn vào các phương pháp giúp tinh chỉnh một bản thiết kế có sẵn cho đến khi cảm giác chơi đạt độ chuẩn xác: nhận diện các vòng phản hồi và các mối quan hệ khác trong game, đường cong chi phí (cost curves), các chỉ số đo lường (metrics), tính ngẫu nhiên, ma trận lợi ích (payoff matrices), và những chủ đề tương tự. Đây là một lĩnh vực cực kỳ cuốn hút đối với tôi, và tôi rất mong có cơ hội chia sẻ những gì mình đã học được trong một cộng đồng gồm những nhà thiết kế game và những người yêu thích làm game có cùng chí hướng. Vì *Game Design Concepts *mang tính chất thử nghiệm, tôi muốn tận dụng cơ hội này để đào sâu vào một chủ đề mang tính thử nghiệm, kiểu chủ đề mà có lẽ tôi sẽ không được phép giảng dạy ở hầu hết các trường học vì nó quá chuyên sâu. Hiện tại (vẫn) chưa có cuốn giáo trình nào viết về mảng này. Một ngày nào đó tôi muốn tự viết một cuốn, nhưng tôi đã rút ra bài học rằng đừng bao giờ viết giáo trình trừ khi bạn đã trực tiếp giảng dạy một lớp về chủ đề đó *trước*. Mùa hè năm 2010, tôi sẽ dạy lớp học đó, và ngay lúc này tôi đã rất háo hức chờ đợi rồi.

Blog của khoá học Game Balance Concepts nằm tại địa chỉ [gamebalanceconcepts.wordpress.com](http://gamebalanceconcepts.wordpress.com). Thông tin chi tiết về cách đăng ký đều có trên trang đó.

### Và bây giờ, đến phần quảng cáo không chút ngại ngùng…

Game Design Concepts đã tiếp cận được rất nhiều người. Như bạn thấy ở thanh bên (sidebar), đã có hơn 1.400 người gửi email đăng ký chính thức cho khoá học từ trước khi khai giảng, trải khắp gần như mọi tiểu bang tại Mỹ và thêm 47 quốc gia khác. Dưới đây là một vài số liệu thống kê khác dành cho những ai quan tâm:

- Hơn 400 người đang làm chuyên nghiệp trong ngành game (bao gồm hơn 160 nhà thiết kế game chuyên nghiệp)

- Hơn 200 giáo viên và nhà giáo dục (bao gồm hơn 60 người đang giảng dạy thiết kế game)

- Hơn 400 học sinh, sinh viên, trải dài từ bậc trung học cơ sở đến bậc sau đại học

- Hơn 350 người đăng ký theo nhóm (tức là không học một mình), tạo thành hơn 120 nhóm học tập

- Tất cả những con số trên mới chỉ tính những người đăng ký trước. Dĩ nhiên, còn có rất nhiều người khác ghé thăm blog nhưng không chính thức đăng ký từ đầu.

- Khi mới bắt đầu, blog đạt hơn 6.000 lượt khách truy cập duy nhất cho cả hai bài học đầu tiên, với tổng cộng 13.271 lượt truy cập trong tuần đầu tiên.

- Gần đây hơn, chúng ta đạt khoảng 1.000 lượt truy cập mỗi khi có bài đăng mới, và khoảng 400 lượt vào những ngày xen giữa các bài đăng.

Vì vậy, nếu bạn đang đọc những dòng này, bạn đang ở trong một cộng đồng rất tuyệt vời.

Nhân tiện đây, tôi xin ngỏ lời như sau:

- Bạn có đang làm việc cho một trường học hay công ty nào có hứng thú tài trợ cho khoá học năm tới không? Tôi có thể đặt logo và đường link của đơn vị bạn trên trang chủ của blog, cùng lời nhắc đến kèm thông điệp của bạn ở cuối mỗi bài viết. Thông điệp của bạn có thể tiếp cận hàng nghìn độc giả quay lại thường xuyên. Hãy liên hệ với tôi [qua email](mailto:gamedesignconcepts@yahoo.com) để nhận thông tin tài trợ.

- Nếu bạn là một nhà giáo dục chuyên nghiệp (giáo viên, giảng viên, v.v.) tại một cơ sở đào tạo có cung cấp các lớp học trực tuyến: bạn có hứng thú với việc chuyển thể *Game Design Concepts* cho cơ sở của mình không? Tôi có thể thực hiện điều đó giúp bạn. Bạn đang tìm kiếm giảng viên thiết kế game để đứng lớp cho một khoá học trực tuyến có sẵn? Tôi cũng có thể đảm nhận việc đó. Hãy liên hệ với tôi [qua email](mailto:gamedesignconcepts@yahoo.com), và chúng ta hãy cùng trao đổi.

- Bạn có đang làm việc tại một công ty game mà về sau có thể cần tìm một nhà thiết kế game tự do (freelance) theo hợp đồng ngắn hạn không? Hãy hỏi xin thông tin liên hệ đầy đủ của tôi [qua email](mailto:gamedesignconcepts@yahoo.com). Sơ yếu lý lịch (CV) và người tham chiếu luôn sẵn sàng khi có yêu cầu.

Ngoài ra, nếu bạn thích cuốn giáo trình của khoá học, tôi và đồng tác giả sẽ rất cảm kích nếu bạn để lại một bài đánh giá trên [Amazon](http://www.amazon.com/gp/product/158450580X?ie=UTF8&tag=gamedesiconc-20&linkCode=as2&camp=1789&creative=9325&creativeASIN=158450580X). So với số lượng người đã mua sách, hiện tại số bài đánh giá vẫn còn rất ít, và sẽ thật tuyệt nếu thấy con số đó thay đổi.

### Đánh giá khoá học

*Cập nhật: Khảo sát này hiện đã đóng, nhưng bạn vẫn có thể gửi email trực tiếp cho tôi nếu muốn đóng góp ý kiến về khoá học.*

Vào cuối hầu hết các khoá học ở bậc đại học, sinh viên thường được phát một phiếu đánh giá để điền vào. Phiếu này hỏi đủ mọi khía cạnh về điểm mạnh và điểm yếu của lớp học cũng như giảng viên. Các câu trả lời sau đó được thu thập, tổng hợp và gửi lại cho giảng viên. Tôi xin tiếp nối truyền thống đó tại đây.

Tôi muốn biết mình đã làm đúng điều gì, và quan trọng hơn là mình đã làm sai điều gì.

Tôi đã tạo một bảng khảo sát tại đây: [http://survey.constantcontact.com/survey/a07e2kh03mmfz3laohv/start](http://survey.constantcontact.com/survey/a07e2kh03mmfz3laohv/start)

Nếu bạn đang đọc những dòng này, tôi rất muốn được lắng nghe ý kiến từ bạn. Điều này đúng bất kể bạn đã đăng ký khoá học từ đầu hay tham gia muộn; bất kể bạn có theo sát bài tập hay không; bất kể bạn thấy hứng thú hay cảm thấy khoá học này hoàn toàn lãng phí thời gian.

Hãy truy cập vào đường link đó và điền vào bảng khảo sát. Tôi nhờ bạn làm điều này như một ân huệ cá nhân dành cho tôi, để đổi lại quãng thời gian tôi đã bỏ ra nhằm biên soạn nội dung cho khoá học này. Những phản hồi của bạn sẽ giúp tôi làm mọi thứ tốt hơn nữa vào năm sau. Cảm ơn bạn.

### Lời kết

Tôi xin cảm ơn sự quan tâm, sự tham gia và thời gian của các bạn. Chúc các bạn mọi điều tốt đẹp, cả trong game lẫn trong cuộc sống. Hãy tiếp tục chơi, tiếp tục thiết kế, và tiếp tục học hỏi.

– Ian Schreiber

