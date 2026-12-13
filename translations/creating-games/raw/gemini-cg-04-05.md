===FILE cg-04.txt===

# Creating Games cg-04

Nguồn: [https://pressbooks.usnh.edu/creatinggames/](https://pressbooks.usnh.edu/creatinggames/) (Cathie LeBlanc, Creating Games, CC BY 4.0; dựa trên Game Design Concepts của Ian Schreiber, CC BY 3.0)

[1] # Thiết kế game là gì?

[2] Chúng ta dùng từ “thiết kế” rất nhiều trong tài liệu này, và không may đây lại là một thuật ngữ hơi bị lạm dụng, vì vậy chúng ta phải làm rõ ý nghĩa của từ thiết kế mà mình nhắc tới. Như Ian Schreiber và Brenda Braithwaite đã nói trong cuốn sách *[Challenges for Game Designers](https://www.amazon.com/exec/obidos/ASIN/158450580X/acmorg-20)*, thiết kế game là việc tạo ra luật chơi và nội dung của một game. Nó **không** bao gồm lập trình, mỹ thuật hay hoạt hoạ, tiếp thị, hay bất kỳ nhiệm vụ nào trong vô vàn công việc khác cần thiết để làm ra một game. Tất cả những công việc này gộp chung lại có thể gọi là “phát triển game”, và thiết kế game là một phần của quá trình phát triển.

[3] **Nhiều loại hình thiết kế game**

[4] Như đã đề cập trong *Challenges*, có rất nhiều công việc gắn liền với thiết kế game: thiết kế hệ thống, thiết kế màn chơi, thiết kế nội dung, thiết kế giao diện người dùng, xây dựng thế giới và viết cốt truyện. Bất kỳ mảng nào trong số này cũng có thể viết thành vài cuốn giáo trình dày cộp, nên tài liệu này sẽ *không* đi sâu toàn diện vào tất cả các khía cạnh của thiết kế game. Phần lớn khoá học này tập trung vào **thiết kế hệ thống** (đôi khi còn được gọi là “thiết kế các hệ thống” hoặc “thiết kế hệ thống cốt lõi”).

[5] Thiết kế hệ thống là việc định nghĩa các luật chơi cơ bản của game. Các quân cờ hay thành phần gồm những gì? Bạn có thể điều khiển những gì? Bạn có thể thực hiện những hành động nào trong lượt của mình (nếu game có “lượt”)? Điều gì xảy ra khi bạn thực hiện từng hành động, và nó ảnh hưởng đến trạng thái game như thế nào? Nhìn chung, thiết kế hệ thống là việc tạo ra ba thứ:

[6] - Luật chơi cho phần thiết lập. Game bắt đầu như thế nào?

[7] - Luật chơi cho diễn tiến cuộc chơi. Khi game đã bắt đầu, người chơi có thể làm gì, và điều gì xảy ra khi họ hành động?

[8] - Luật chơi cho phần phân định kết cục. Điều gì (nếu có) khiến game kết thúc? Nếu game có kết cục (chẳng hạn như thắng hoặc thua), kết cục đó được xác định ra sao?

[9] **Nhà thiết kế game là gì?**

[10] Như bạn có thể thấy, thiết kế game là một lĩnh vực vô cùng rộng lớn. Các nhà thiết kế game chuyên nghiệp đôi khi gặp khó khăn khi giải thích công việc của mình cho gia đình và bạn bè. Một phần lý do là vì họ làm quá nhiều thứ. Dưới đây là một số phép so sánh tôi từng bắt gặp khi cố gắng giải thích cảm giác làm một nhà thiết kế game là như thế nào:

[11] - Nhà thiết kế game là **nghệ sĩ**. Thuật ngữ “nghệ thuật” cũng khó định nghĩa y như từ “game”… nhưng nếu game có thể là một hình thức nghệ thuật (ít nhất là theo định nghĩa của Costikyan mà ta đã thấy), thì các nhà thiết kế sẽ là nghệ sĩ.

[12] - Nhà thiết kế game là **kiến trúc sư**. Kiến trúc sư không trực tiếp xây nên các công trình vật lý; họ tạo ra bản vẽ thiết kế. Các nhà thiết kế video game cũng tạo ra các “bản vẽ thiết kế” được gọi là “tài liệu thiết kế” (design docs). Các nhà thiết kế board game cũng tạo ra “bản vẽ thiết kế” — dưới dạng các bản mẫu — sau đó được các nhà phát hành sản xuất hàng loạt.

[13] - Nhà thiết kế game là **chủ tiệc**. Với tư cách là nhà thiết kế, chúng ta mời người chơi bước vào không gian của mình và cố gắng hết sức để mang lại cho họ khoảng thời gian vui vẻ.

[14] - Nhà thiết kế game là **nhà khoa học nghiên cứu**. Như tôi sẽ bàn kỹ hơn ở phần sau của chương này, chúng ta tạo ra game theo cách thức rất gần với phương pháp khoa học.

[15] - Nhà thiết kế game là **những vị thần**. Chúng ta tạo ra các thế giới, và tạo ra các quy luật vật lý chi phối những thế giới đó.

[16] - Nhà thiết kế game là **luật sư**. Chúng ta tạo ra một bộ luật chơi mà người khác phải tuân theo.

[17] - Nhà thiết kế game là **nhà giáo dục**. Như chúng ta sẽ thấy sau này khi bắt đầu đọc cuốn *Theory of Fun*, giải trí và giáo dục có mối liên hệ chặt chẽ với nhau, và game (ít nhất là đôi khi) mang lại niềm vui bởi vì chúng đòi hỏi việc học các kỹ năng mới.

[18] Nếu thiết kế game hội tụ tất cả những điều này, nó sẽ nằm ở đâu trong chương trình giảng dạy bậc đại học? Nó có thể hợp lý khi đặt ở khoa giáo dục, hoặc mỹ thuật, hoặc kiến trúc, hoặc thần học, hoặc quản lý giải trí, hoặc luật, hoặc kỹ thuật, hoặc khoa học ứng dụng, hoặc hàng tá chuyên ngành khác.

[19] Nhà thiết kế game có phải là tất cả những thứ này không? Hay không phải thứ nào cả? Điều này vẫn còn bỏ ngỏ để thảo luận, nhưng rõ ràng thiết kế game mang *yếu tố* của nhiều lĩnh vực khác, song bản thân nó vẫn là một lĩnh vực độc lập. Và bạn có thể thấy lĩnh vực này rộng lớn đến nhường nào! Khi ngành thiết kế game phát triển, có thể một ngày nào đó các nhà thiết kế game sẽ chuyên môn hoá sâu đến mức “thiết kế game” sẽ giống như lĩnh vực “khoa học” — sinh viên sẽ cần chọn một chuyên ngành hẹp (Hoá học, Sinh học, Vật lý, v.v.) chứ không chỉ đơn thuần là “học chuyên ngành Khoa học”.

[20] **Nói về Khoa học…**

[21] Một game được thiết kế như thế nào? Có rất nhiều phương pháp.

[22] Về mặt lịch sử, phương pháp thiết kế đầu tiên được biết đến là phương pháp **thác nước** (waterfall): đầu tiên bạn thiết kế toàn bộ game trên giấy, sau đó triển khai nó (bằng cách lập trình đối với video game, hoặc tạo ra bàn cờ và quân cờ đối với game phi kỹ thuật số), tiếp theo bạn kiểm thử để đảm bảo luật chơi vận hành trơn tru, thêm thắt trau chuốt đồ hoạ cho đẹp mắt, rồi phát hành.

[23] Phương pháp này gọi là thác nước vì giống như nước chảy trên thác, bạn chỉ có thể đi theo một chiều. Nếu bạn đang bận rộn làm phần đồ hoạ hoàn thiện cho game và chợt nhận ra một luật chơi cần phải thay đổi, thì thật không may — phương pháp này không có cách nào để quay ngược lại bước thiết kế một khi bạn đã làm xong bước đó.

[24] Đến một thời điểm nào đó, có người nhận ra rằng ít nhất nên có *tuỳ chọn* quay ngược lại để sửa chữa mọi thứ ở các bước trước đó, và đã tạo ra thứ đôi khi được gọi là phương pháp tiếp cận **lặp**. Giống như phương pháp thác nước, đầu tiên bạn thiết kế game, sau đó triển khai, rồi đảm bảo nó hoạt động. Nhưng sau bước này, bạn thêm một bước đánh giá game. Hãy chơi thử, quyết định xem điểm nào tốt và điểm nào cần thay đổi. Và rồi, đưa ra quyết định: bạn đã làm xong chưa, hay nên quay lại bước thiết kế và thực hiện một vài điều chỉnh? Nếu bạn quyết định game đã đủ tốt, thì thế là xong. Nhưng nếu bạn phát hiện ra một số điểm cần sửa, giờ đây bạn sẽ quay lại bước thiết kế, tìm cách giải quyết các vấn đề đã xác định, triển khai những thay đổi đó, rồi đánh giá lại. Tiếp tục làm như vậy cho đến khi game sẵn sàng.

[25] Nếu quy trình này nghe quen thuộc, đó là vì nó ít nhiều chính là [Phương pháp Khoa học](http://en.wikipedia.org/wiki/Scientific_method):

[26] - Đưa ra quan sát. (“Kinh nghiệm chơi/làm game của tôi cho thấy một số loại cơ chế nhất định mang lại niềm vui.”)

[27] - Đưa ra giả thuyết. (“Tôi nghĩ rằng bộ luật chơi cụ thể mà tôi đang viết đây sẽ tạo nên một game thú vị.”)

[28] - Tạo ra thí nghiệm để chứng minh hoặc bác bỏ giả thuyết. (“Hãy tổ chức một buổi playtest cho game này và xem nó có vui hay không.”)

[29] - Tiến hành thí nghiệm. (“Chơi thôi!”)

[30] - Diễn giải kết quả thí nghiệm, hình thành một tập hợp các quan sát mới. Quay lại bước đầu tiên.

[31] Với các game phi kỹ thuật số (game thẻ bài và board game), quy trình này hoạt động rất ổn vì có thể thực hiện nhanh chóng. Với video game, vẫn tồn tại một vấn đề: việc triển khai (tức lập trình và gỡ lỗi) rất tốn kém và mất nhiều thời gian. Nếu mất 18 tháng để lập trình xong bản đầu tiên của game mà bạn chỉ có quỹ thời gian hai năm, bạn sẽ không còn nhiều thời gian để playtest và chỉnh sửa game.

[32] Nhìn chung, **bạn càng lặp nhiều lần, game hoàn thiện của bạn sẽ càng hay.**

[33] Do đó, bất kỳ quy trình thiết kế game nào cũng nên bao gồm việc lặp (tức là đi qua trọn vẹn một chu trình thiết kế, triển khai và đánh giá) càng nhiều càng tốt, và bất cứ điều gì giúp bạn lặp nhanh hơn thường sẽ dẫn đến một game hay hơn ở chặng cuối. Vì lẽ đó, các nhà thiết kế video game thường làm bản mẫu trên giấy trước, và chỉ huy động lập trình viên vào cuộc khi họ đã tự tin rằng các luật chơi cốt lõi thực sự vui. Chúng ta gọi đây là **làm mẫu nhanh**.

[34] **Lặp và Rủi ro**

[35] Game gắn liền với nhiều loại rủi ro. Có **rủi ro thiết kế**, tức rủi ro game sẽ không vui và mọi người không thích nó. Có **rủi ro triển khai**, tức khả năng đội ngũ phát triển không thể xây dựng được game chút nào, ngay cả khi luật chơi rất vững chắc. Có **rủi ro thị trường**, tức khả năng game rất tuyệt vời nhưng chẳng ai mua cả. Vân vân và mây mây.

[36] Mục đích của việc lặp là giảm thiểu rủi ro thiết kế. Bạn càng lặp nhiều lần, bạn càng có thể chắc chắn rằng luật chơi của game mình hiệu quả.

[37] Tất cả điều này quy về một điểm quan trọng: rủi ro thiết kế của game bạn càng lớn (tức là nếu luật chơi của bạn chưa qua thử nghiệm và kiểm chứng), bạn càng cần phải lặp nhiều. Phương pháp lặp không quá thiết yếu đối với những game có cơ chế phần lớn được lấy từ một game thành công khác; các phần hậu bản (sequel) và bản mở rộng của những game nổi tiếng là ví dụ về những tình huống mà phương pháp Thác nước có thể hoạt động ổn.

[38] Dẫu vậy, hầu hết các nhà thiết kế game đều ấp ủ khát vọng tạo ra những game mới mẻ, sáng tạo và mang tính đột phá.

[39] **Tại sao khoá học này lại là phi kỹ thuật số…**

[40] Dù sao thì một số bạn cũng thích làm board game hơn, nên các bạn không bận tâm video game được làm ra như thế nào. Nhưng đối với những bạn khao khát làm video game, hẳn các bạn từng thắc mắc tại sao tài liệu này lại tập trung vào việc làm board game và game thẻ bài. Giờ thì bạn đã biết: đó là vì việc lặp trên bìa cứng nhanh hơn và rẻ hơn.

[41] Ở phần sau của tài liệu này, chúng ta sẽ thảo luận chi tiết về các phương pháp làm bản mẫu trên giấy, cho cả board game truyền thống lẫn nhiều thể loại video game khác nhau.

[42] Có một lý do khác khiến chúng ta tập trung chủ yếu vào board game và game thẻ bài. Đây là khoá học về **thiết kế hệ thống**, tức là tạo ra luật chơi cho game. Trong board game, luật chơi được phơi bày trần trụi. Chắc chắn là có một vài thành phần vật lý, nhưng trải nghiệm chơi gần như được quyết định hoàn toàn bởi luật chơi và sự tương tác giữa người chơi với nhau. Nếu luật chơi không hấp dẫn, game sẽ không vui, vì vậy làm việc trên chất liệu này tạo ra sự kết nối rõ ràng giữa luật chơi và trải nghiệm của người chơi.

[43] Điều này không hẳn đúng trong video game. Nhiều video game sở hữu công nghệ ấn tượng (chẳng hạn như các engine vật lý chân thực) cùng đồ hoạ và âm thanh bắt mắt, những thứ có thể che lấp sự thật rằng lối chơi rất nhạt nhẽo. Video game cũng mất nhiều thời gian hơn để thực hiện do khâu lập trình và tạo tài nguyên mỹ thuật/âm thanh.

[44] Mối liên hệ giữa luật chơi và trải nghiệm người chơi cũng bị làm mờ đi trong các game nhập vai trên bàn (tabletop RPG). Hãy nhớ rằng một game RPG về bản chất là một bài tập kể chuyện hợp tác (với một hệ thống luật chơi đặt ra ranh giới cho những gì có thể và không thể xảy ra). Do đó, một hệ thống tuyệt vời có thể bị phá hỏng bởi những người chơi có kỹ năng kể chuyện và ứng biến kém, và một hệ thống yếu kém có thể được cứu vãn bởi những người chơi khéo léo. Vì vậy, chúng ta sẽ tránh xa các thể loại game này.

[45] Chương này được chuyển thể từ [Level 2](https://gamedesignconcepts.wordpress.com/2009/07/02/level-2-game-design-iteration-and-rapid-prototyping/) của khoá học *Game Design Concepts* của Ian Schreiber.

[46] # Quy trình thiết kế: Ý tưởng game

[47] Một cách để tạo ra game là lấy một mớ yếu tố, ném chúng lại với nhau và gọi đó là một game. Kết quả của kiểu thiết kế này có thể đoán trước là hên xui. Một vài game tạo ra theo quy trình như vậy có thể tạm ổn nhưng phần lớn sẽ rất tệ.

[48] Liệu có quy trình nào có thể tuân theo để dẫn đến những game *hay hơn* không? Có quy trình lặp mà chúng ta đã thấy ở chương trước, nhưng chúng ta chưa đi sâu vào chi tiết của bất kỳ bước lặp nào (thiết kế, playtest, đánh giá). Chính xác thì làm thế nào để bạn nảy ra một thiết kế ban đầu? Đâu là cách hiệu quả nhất để playtest? Khi đánh giá một game, bạn tìm kiếm điều gì, và làm sao bạn biết cần phải thay đổi cái gì? Đây là những điều chúng ta sẽ quan tâm trong suốt phần còn lại của chương mục này trong tài liệu.

[49] **Hình thành ý tưởng**

[50] Điều đầu tiên xảy ra trong một thiết kế là bạn phải nảy ra phần cốt lõi cơ bản của một ý tưởng. Nó không nhất thiết phải thành hình hoàn chỉnh, mà chỉ là một khái niệm nền tảng. Có rất nhiều điểm xuất phát khác nhau cho thiết kế của một game. Dưới đây là một vài ví dụ, không theo thứ tự cụ thể nào:

[51] - Bắt đầu với **“thẩm mỹ” cốt lõi** — bạn muốn người chơi cảm thấy thế nào? Bạn muốn họ phản ứng ra sao? Trải nghiệm của người chơi nên như thế nào? Sau đó làm ngược lại từ trải nghiệm người chơi để tìm ra một bộ luật chơi sẽ đạt được tính thẩm mỹ mong muốn. Hãy nghĩ về trải nghiệm tuyệt vời nhất bạn từng có khi chơi một game; những luật chơi nào đã dẫn đến trải nghiệm đó?

[52] - Bắt đầu với một **luật chơi** hoặc **hệ thống** mà bạn quan sát thấy trong cuộc sống hàng ngày, đặc biệt là hệ thống đòi hỏi mọi người phải đưa ra những quyết định thú vị. Hãy nhìn thế giới xung quanh bạn; bạn thấy những hệ thống nào có thể làm thành game hay?

[53] - Bắt đầu với một **thiết kế sẵn có, đã được kiểm chứng**, sau đó thực hiện các chỉnh sửa để cải thiện nó (phương pháp “sao chép và tinh chỉnh”). Điều này thường xảy ra khi làm phần hậu bản và chuyển hệ (port) của các game hiện có. Hãy nghĩ về một game mà bạn thấy có tiềm năng, nhưng chưa đẩy trải nghiệm đi xa hết mức có thể; bạn sẽ làm cho nó hay hơn bằng cách nào?

[54] - Bắt đầu với **công nghệ**, chẳng hạn như một game engine mới (đối với video game) hoặc một loại quân cờ đặc biệt (như phần đế xoay được cho các mô hình thu nhỏ). Tìm cách tận dụng nó trong một game. Bạn có những món đồ nào nằm lăn lóc quanh không gian sống của mình mà chưa bao giờ được dùng trong board game trước đây, nhưng sẽ trở thành những “mảnh ghép” game tuyệt vời?

[55] - Bắt đầu với **chất liệu** từ các nguồn khác, chẳng hạn như mỹ thuật có sẵn hoặc các cơ chế game từng bị loại khỏi các dự án khác. Thiết kế một game để tận dụng chúng. Bạn có một bộ hồ sơ năng lực mỹ thuật (art portfolio), hoặc những bản thiết kế game cũ mà bạn chưa biến thành sản phẩm hoàn chỉnh không? Còn các tác phẩm thuộc phạm vi công cộng, chẳng hạn như nghệ thuật thời Phục Hưng thì sao? Bạn có thể thiết kế một game xoay quanh những thứ này như thế nào?

[56] - Bắt đầu với một **cốt truyện** và sau đó thiết kế luật chơi cho phù hợp, tạo nên một game dẫn dắt bởi cốt truyện. Những loại câu chuyện nào hoạt động tốt trong game?

[57] - Bắt đầu với **nghiên cứu thị trường**: có lẽ bạn biết rằng một nhóm nhân khẩu học nhất định đang chưa được phục vụ đầy đủ, và muốn thiết kế một game dành riêng cho họ. Hoặc có thể bạn chỉ biết rằng một thể loại nhất định đang “hot” ngay lúc này, và không có game lớn nào thuộc thể loại đó ra mắt trong một khoảng thời gian nhất định, vì vậy đây là một cơ hội. Làm thế nào để bạn biến kiến thức này thành một game chơi được?

[58] - Kết hợp nhiều yếu tố trong số này. Ví dụ, bắt đầu đồng thời với **thẩm mỹ cốt lõi** và **cốt truyện**, bạn có thể tạo ra một game mà ở đó câu chuyện và lối chơi hoà quyện chặt chẽ với nhau.

[59] Khi bạn nghĩ ra những ý tưởng mới cho game, bạn thường có những loại ý tưởng nào? Điểm xuất phát của bạn là gì? Điều này nói lên gì về bạn với tư cách là một nhà thiết kế, và những thể loại game bạn có khả năng tạo ra?

[60] **Các phương pháp hình thành ý tưởng khác**

[61] Nếu bạn đang bị mắc kẹt với chứng “bí ý tưởng thiết kế” (phiên bản thiết kế game của chứng “bí ý tưởng viết lách”), có một số chiến lược bạn sẽ thấy được nhắc đến ở nhiều nơi. Dưới đây là một vài cách:

[62] - Lưu giữ một bộ sưu tập cố định tất cả các ý tưởng của bạn về game, cơ chế, cốt truyện và mọi thứ khác. Thỉnh thoảng hãy xem lại nó để xem có thứ gì từ nhiều năm trước mà bạn có thể sử dụng không. Bổ sung vào đó bất cứ khi nào một ý tưởng loé lên trong đầu mà bạn chưa thể dùng ngay lập tức, nhưng muốn quay lại với nó sau.

[63] - Nghĩ về một điều gì đó ngẫu nhiên. Cố gắng tìm cách tích hợp nó vào game của bạn.

[64] - Nghiên cứu thêm. Tìm hiểu sâu hơn về một khía cạnh nào đó của game, và nhiều khả năng bạn sẽ tìm thấy những ý tưởng mới.

[65] - Quay về những điều cơ bản. Nghĩ về các yếu tố hình thức của game bạn. Mục tiêu của người chơi là gì? Luật chơi? Tài nguyên? Vân vân. Lưu ý rằng dù sao bạn cũng sẽ cần định nghĩa những thứ này để có được một game, vì vậy bằng cách tập trung vào từng thứ một, nó có thể gợi mở cho bạn những câu hỏi mới cần trả lời.

[66] - Động não (brainstorming) có bài bản, một mình hoặc theo nhóm. Một số người rất tin tưởng phương pháp này, trong khi những người khác nói rằng kết quả của nó rất đáng ngờ. Điều tốt nhất tôi có thể nói là kết quả của nó cực kỳ khó đoán… giống như hầu hết các hoạt động nghiên cứu và phát triển (R&D).

[67] - Tư duy phản biện về game. Bạn có thể có cuốn giáo trình thiết kế game này chứa đựng một phần những gì tôi đã học được qua nhiều năm, nhưng bạn nên tự viết cuốn sách của *chính mình* trong suốt cuộc đời (dù bạn có xuất bản nó hay không, ít nhất hãy giữ cho riêng mình). Khi bạn khám phá ra điều gì đó hiệu quả hoặc không hiệu quả trong một game và bạn nghĩ mình có thể xác định nguyên nhân gốc rễ như một “quy luật” (hoặc ít nhất là một nguyên tắc chỉ dẫn) của thiết kế game có thể áp dụng rộng rãi, hãy viết nó ra! Nếu bạn không biết tại sao, cũng hãy viết *điều đó* ra, và định kỳ quay lại với nó cho đến khi tìm ra câu trả lời.

[68] - Chơi thật nhiều game! Nhưng… hãy chơi với tư cách là một *nhà thiết kế* chứ không chỉ là một người chơi. Đừng chỉ chơi để tận hưởng. Thay vào đó, hãy chơi một cách có tư duy phản biện. Tự hỏi bản thân rằng nhà thiết kế của game đã đưa ra những lựa chọn nào, tại sao bạn nghĩ những lựa chọn đó được đưa ra, và liệu chúng có hiệu quả hay không. Hãy chơi những game thuộc các thể loại bạn không thích hoặc chưa bao giờ thử, và cố gắng tìm hiểu xem tại sao người khác lại thấy chúng vui. Ngoài ra, đọc các sách hướng dẫn mẹo chơi (hint guides) đã xuất bản cũng rất hữu ích — về cơ bản chúng là những tài liệu thiết kế được trau chuốt, trình bày chi tiết toàn bộ các hệ thống của một game!

[69] - Và cuối cùng, hãy thực hành. Bắt tay vào làm các dự án của riêng bạn. Bạn càng làm nhiều game, bạn sẽ càng giỏi làm game hơn… giống như bất kỳ loại hình nghệ thuật nào khác.

[70] Chương này được chuyển thể từ [Level 4](https://gamedesignconcepts.wordpress.com/2009/07/09/level-4-the-early-stages-of-the-design-process/) của khoá học *Game Design Concepts* của Ian Schreiber.

[71] # Công cụ thiết kế trừu tượng hình thức

[72] Trong bài viết trên Gamasutra mang tên *[Formal Abstract Design Tools](https://www.gamasutra.com/view/feature/131764/formal_abstract_design_tools.php)*, Doug Church ủng hộ việc tạo ra một bộ công cụ thiết kế để làm game. Đầu tiên, ông đề cập đến ba khía cạnh của game rất đáng để đưa vào hộp công cụ thiết kế của chúng ta:

[73] - **Ý định của người chơi** (Player intention) được định nghĩa là khả năng người chơi tự vạch ra và thực hiện các kế hoạch cũng như mục tiêu của riêng họ. Chúng ta sẽ quay lại vấn đề này ở phần sau của tài liệu, nhưng hiện tại chỉ cần nhận ra rằng trong nhiều game, việc cho phép người chơi hình thành một kế hoạch hành động có thể rất quan trọng.

[74] - **Hệ quả có thể nhận biết** (Perceivable consequence) được định nghĩa trong bài đọc là phản ứng rõ ràng của game đối với hành động của người chơi. Sự rõ ràng là yếu tố then chốt ở đây: nếu game có phản ứng nhưng bạn không biết trạng thái game đã thay đổi như thế nào, thì bạn có thể gặp khó khăn trong việc liên kết hành động của mình với hệ quả của những hành động đó. “Hệ quả có thể nhận biết” được biết đến rộng rãi hơn qua một cái tên phổ biến: **phản hồi**.

[75] - **Câu chuyện** (Story) là mạch tự sự của game. Lưu ý rằng một game có thể chứa hai loại câu chuyện khác nhau: câu chuyện “cài cắm sẵn” (embedded — do nhà thiết kế tạo ra) và câu chuyện “tự nảy sinh” (emergent — do người chơi tạo ra). Câu chuyện tự nảy sinh xảy ra, chẳng hạn, khi bạn kể cho bạn bè nghe về một ván game bạn vừa chơi gần đây và những gì đã diễn ra với bạn trong lúc chơi: “Tớ đã chiếm trọn cả châu Phi, nhưng mãi không tài nào đuổi được người chơi Xanh dương ra khỏi Zaire.” Câu chuyện cài cắm sẵn là thứ chúng ta thường nghĩ đến như là “cốt truyện” của game: “Bạn vào vai một hiệp sĩ dũng cảm dấn thân vào lâu đài của một tên phù thuỷ độc ác.” Luận điểm của Church là câu chuyện *cài cắm sẵn* cạnh tranh trực tiếp với ý định và hệ quả — nghĩa là, game càng đi “theo đường ray định sẵn” (on rails), người chơi càng ít có khả năng tác động đến kết cục. Phát biểu này là một cách diễn đạt rõ ràng hơn cho điều Costikyan muốn nói trong “I Have No Words” khi ông khẳng định rằng game không phải là những câu chuyện.

[76] Dưới đây là một ví dụ về lý do tại sao ý định của người chơi và hệ quả có thể nhận biết lại quan trọng. Hãy xem xét tình huống này: bạn đang chơi một game bắn súng góc nhìn thứ nhất. Bạn đi tới một bức tường có gắn công tắc. Bạn gạt công tắc. Chẳng có gì xảy ra cả. Chà, thực ra thì *có* chuyện gì đó đã xảy ra, nhưng game không cho bạn bất kỳ dấu hiệu nào cho thấy *điều gì* đã xảy ra. Có thể một cánh cửa ở đâu đó khác trong màn chơi đã mở. Có thể bạn vừa thả một bầy quái vật vào khu vực này, và bạn sẽ đụng độ chúng ngay khi bước ra khỏi căn phòng hiện tại. Có thể có một loạt công tắc, và tất cả chúng phải ở *đúng tổ hợp* bật và tắt (hoặc phải được kích hoạt theo đúng thứ tự) để mở ra lối đi tới cửa thoát màn chơi. Nhưng bạn chẳng có cách nào để biết, và thế là bạn cảm thấy bực bội vì giờ đây mình phải lục soát kỹ lưỡng mọi ngóc ngách từng đi qua… chỉ để xem cái công tắc đó có tác dụng gì không.

[77] Bạn có thể khắc phục điều này bằng cách nào? Hãy bổ sung phản hồi tốt hơn. Một cách là cung cấp bản đồ cho người chơi, và hiển thị cho họ một vị trí trên bản đồ khi công tắc được gạt. Hoặc chiếu một đoạn phim cắt cảnh ngắn cho thấy một cánh cửa đang mở ra ở đâu đó. Tôi chắc rằng bạn cũng có thể nghĩ ra nhiều phương pháp khác nữa.

[78] Ở một khía cạnh khác, Church cũng đính kèm một ghi chú thú vị ở cuối bài viết về việc ông coi trọng giai đoạn thử nghiệm beta như thế nào, và một nửa số độc giả của ông thấy hai trang đầu hơi chậm, vì vậy hãy bắt đầu đọc từ trang 3 nếu bạn thuộc nhóm một nửa đó. Đây chính là một ví dụ về việc **lặp** trong quá trình thiết kế bài tiểu luận này, đúng theo kiểu mà chúng ta đã bàn luận.

[79] Ghi chú này có lẽ mang một phần ý đùa vui, nhưng hãy cứ nhìn nhận nó theo nghĩa đen. Có một vấn đề nhỏ với cách khắc phục này: bạn không hề nhìn thấy dòng ghi chú đó cho đến khi bạn đã đọc hết từ đầu đến cuối bài viết, và lúc đó thì đã quá muộn để làm gì rồi. Nếu Church thực hiện lặp trên thiết kế của mình lần thứ hai, bạn sẽ gợi ý ông ấy nên làm gì?

[80] Chương này được chuyển thể từ [Level 3](https://gamedesignconcepts.wordpress.com/2009/07/06/level-3-formal-elements-of-games/) của khoá học *Game Design Concepts* của Ian Schreiber.

[81] # Quy trình thiết kế: Làm bản mẫu

[82] Hãy nhớ rằng, bạn càng có thể lặp nhiều lần trên ý tưởng của mình, game hoàn thiện sẽ càng hay. Một khi bạn đã có một ý tưởng cơ bản, bước tiếp theo là đưa nó vào dạng chơi được càng nhanh và càng rẻ càng tốt. Điều đó sẽ giúp bạn có tối đa thời gian để playtest và lặp.

[83] Như đã đề cập lần trước, việc lặp là quan trọng nhất đối với những phần trong game của bạn có **rủi ro thiết kế** cao. Đối với các game “sao chép và tinh chỉnh”, nơi bạn chủ yếu lấy lối chơi từ một game sẵn có, việc làm mẫu nhanh ít quan trọng hơn. Điều này không có nghĩa là các game “nhái” không hưởng lợi từ việc lặp, mà đơn giản là bạn nên sử dụng nó một cách có chọn lọc ở những khu vực mà bạn *thực sự* đổi mới.

[84] **Các “quy luật” của việc làm bản mẫu**

[85] Hãy nhớ rằng toàn bộ mục đích của việc làm bản mẫu là tối đa hoá số lượng chu kỳ lặp. Hệ quả tất yếu: hãy làm mọi thứ có thể để giảm thời gian cần thiết cho mỗi lần lặp. Giờ đây, hãy xem xét việc mỗi chu kỳ lặp thường bao gồm bốn bước: thiết kế, làm bản mẫu, playtest và đánh giá. Trong số các bước này, bạn có thể tiết kiệm thời gian ở đâu?

[86] - Bạn không thể thực sự rút ngắn thời gian thiết kế luật chơi của game mà không làm tổn hại đến mục tiêu của mình. Bạn không thể hối thúc sự sáng tạo.

[87] - Bạn *có thể* giảm thời gian dành cho việc playtest bằng cách lên lịch hiệu quả và thiết kế các buổi playtest nhằm thu được lượng thông tin tối đa trong thời gian chơi tối thiểu… nhưng việc này có một giới hạn tự nhiên, và vượt qua một ngưỡng nhất định, bạn không thể chơi lướt qua game một cách vội vã được.

[88] - Bước đánh giá không mất nhiều thời gian lắm; bạn chỉ đưa ra một quyết định có/không đơn giản xem game đã “xong” hay “đủ tốt” chưa dựa trên kết quả playtest. Chẳng thu được lợi ích gì nhiều nếu cố đẩy nhanh bước này thêm nữa.

[89] - Vậy thì, chỉ còn lại việc giảm thời gian tạo ra một bản mẫu.

[90] Một số điều cần ghi nhớ khi xây dựng một bản mẫu chơi được:

[91] - Làm nó càng nhanh càng tốt. Cắt bớt công đoạn rườm rà. Làm nó xấu xí và rẻ tiền nhất có thể miễn là vẫn dùng được.

[92] - Tối thiểu hoá những gì bạn cần xây dựng. Chỉ làm những gì tuyệt đối cần thiết để đánh giá game của bạn. Nếu bạn đang cố thử nghiệm một hệ thống chiến đấu mới, bạn không cần phải xây dựng toàn bộ hệ thống khám phá bản đồ. Nếu bạn đang làm một game thẻ bài, việc viết tay lên thẻ ghi chú (index cards) nhanh hơn nhiều so với việc gõ mọi thứ vào Powerpoint, in lên giấy bìa dày và cắt thủ công toàn bộ. Có thời điểm và nơi chốn thích hợp để làm ra những thành phần đẹp mắt, và giai đoạn đầu của thiết kế game **không phải** là thời điểm hay nơi chốn đó.

[93] - Làm cho bản mẫu của bạn dễ thay đổi. Bạn **chắc chắn sẽ** tìm thấy vấn đề khi playtest, vì vậy hãy làm cho nó dễ điều chỉnh ngay tại chỗ.

[94] Tất cả những nguyên tắc chỉ dẫn này đều đẩy các nhà thiết kế về một hướng tất yếu…

[95] **Làm bản mẫu trên giấy**

[96] Bạn có thể gọi nó là bản mẫu “giấy” hay “bìa cứng” hay “phi kỹ thuật số” hay “analog” hay bất cứ tên gọi nào khác, nhưng ý tưởng cốt lõi là có một game vật lý trên bàn chơi được mà không cần máy tính (hoặc ít nhất là không cần viết mã lập trình). Lập trình rất tuyệt vời và mạnh mẽ nhưng nó cũng chậm chạp và tốn kém so với bản mẫu trên giấy. Dưới đây là một số ưu điểm của việc làm bản mẫu trên giấy:

[97] - Nó rẻ. Hầu hết các hệ thống có thể được làm mẫu chỉ với một cây bút chì và vài tờ giấy, mặc dù tôi sẽ đưa ra gợi ý về các thành phần khác cho những bạn có chút kinh phí để chi tiêu.

[98] - Nó nhanh. Bạn không phải loay hoay với việc lập trình, bố cục hay đồ hoạ. Chỉ cần viết vài chữ lên một mẩu giấy nháp.

[99] - Nó dễ thay đổi. Không thích một con số nào đó của bạn? Tẩy nó đi và viết vào một số mới.

[100] - Không có cảm giác tội lỗi khi vứt bỏ nó. Bạn nảy ra một ý tưởng không hiệu quả? Ôi dào, bạn mất hẳn nửa tiếng đồng hồ. Chuyện nhỏ. Nó giống như việc vẽ người que vậy: nếu nỗ lực vẽ người que đầu tiên của bạn không ổn, nó cũng chỉ mất của bạn vài giây, nên cứ gạch bỏ và thử lại.

[101] - Giấy có thể được dùng để mô hình hoá hầu hết các hệ thống lối chơi. Đúng vậy, kể cả hầu hết những hệ thống mà ta thường mặc định là đặc thù riêng của video game.

[102] - Bằng cách tạo ra thứ gì đó *chơi được*, bạn buộc phải thực sự **thiết kế các hệ thống**. Không còn kiểu nói suông qua loa kiểu “game này sẽ có 50 lá bài chưa xác định”. Bạn phải thực sự làm công việc của một nhà thiết kế game, và thiết kế ra game!

[103] **Hạn chế của bản mẫu trên giấy**

[104] Bản mẫu trên giấy thực sự có một số hạn chế mà bạn nên lưu ý:

[105] - Chúng không phải lúc nào cũng xử lý được các cơ chế đòi hỏi “phản xạ nhanh” (dựa trên sự khéo léo hoặc căn thời gian chuẩn xác)… mặc dù cần lưu ý rằng có rất nhiều game phi kỹ thuật số dựa trên sự khéo léo. Hãy xem xét sự tương đồng và khác biệt giữa dòng video game *[Street Fighter](http://en.wikipedia.org/wiki/Street_Fighter_2)* và game đấu bài thời gian thực *[Brawl](http://en.wikipedia.org/wiki/Brawl_(game))* của James Ernest. Một số thứ chuyển thể rất mượt… những thứ khác thì không hẳn.

[106] - Thông tin bị ẩn đối với cả hai người chơi nhưng vẫn đòi hỏi việc ghi chép theo dõi, chẳng hạn như cơ chế “Sương mù chiến tranh” (Fog of War) phổ biến trong các video game Chiến thuật Thời gian thực. Một lần nữa, lưu ý rằng đôi khi điều này có thể được giải quyết bằng đường vòng — trò chơi trẻ em kinh điển *Battleship* có cơ chế “giống sương mù chiến tranh”, và board game *Clue* có thông tin được giấu kín khỏi tất cả người chơi.

[107] - Các phép tính cực kỳ phức tạp sẽ rất tẻ nhạt khi làm trên giấy, và những hệ thống sử dụng chúng có thể phù hợp hơn để “làm bản mẫu” trong một phần mềm bảng tính như *Excel*. Tuy nhiên, nếu các hệ thống phức tạp đó là một phần cốt lõi và bắt buộc của game, đó có thể là dấu hiệu cho thấy “máy tính đang vui hơn người chơi” (trích lời Sid Meier), và có lẽ việc đơn giản hoá bớt sẽ giúp game dễ tiếp cận hơn.

[108] - Những thứ “đã mắt” như mỹ thuật và hoạt hoạ chất lượng cao rõ ràng không dễ làm mẫu bằng hình vẽ người que và thẻ bài viết tay. Nhưng mặt khác, những thứ này không phải là một phần của cơ chế game. Nếu game của bạn dựa dẫm vào hình ảnh thay vì hệ thống, đó là dấu hiệu cho thấy bạn chưa làm đủ tốt vai trò của một nhà thiết kế hệ thống.

[109] - Bản mẫu trên giấy không thực sự phù hợp để kiểm thử giao diện người dùng (UI) của một video game. Giao diện máy tính mang tính động, trong khi giấy thì tĩnh. Bạn có thể hình dung sơ bộ về bố cục trực quan qua vài bản phác thảo trên giấy, nhưng để biết nó thực sự được sử dụng trên máy tính như thế nào, bạn sẽ cần một bản mẫu kỹ thuật số.

[110] Như bạn có thể thấy, ưu điểm của việc làm bản mẫu trên giấy mang tính tổng quát rộng rãi còn hạn chế của nó chỉ mang tính đặc thù, vì vậy khả năng làm mẫu trên giấy là một kỹ năng quan trọng mà bất kỳ nhà thiết kế game nào cũng cần trau dồi, dù họ làm việc trong mảng video game, board game hay bất kỳ thể loại nào ở giữa.

[111] **Làm bản mẫu cho các hệ thống thời gian thực**

[112] Đối với một game theo lượt như *Battleship*, một bản mẫu phi kỹ thuật số khá dễ để lắp ghép. Vậy nếu bạn muốn làm bản mẫu cho một video game Bắn súng Góc nhìn thứ nhất như *Halo* thì sao? Có bất kỳ cách *khả thi* nào để làm điều đó trên giấy không, khi mà phần lớn thời gian trong game là chạy quanh và bắn phá theo thời gian thực? Câu trả lời là có, hoàn toàn được. Dưới đây là một vài gợi ý:

[113] - Một “lượt” của board game tương đương với một khoảng thời gian nhất định (chẳng hạn 3 giây) của lối chơi thời gian thực.

[114] - Đối với các cơ chế “phản xạ nhanh” như né đòn và độ chính xác vốn đòi hỏi căn thời gian chuẩn xác, người chơi sẽ thành công hoặc thất bại dựa trên độ khó của hành động và kỹ năng của người chơi. Điều này có thể được mô hình hoá bằng một lượt tung xúc xắc ngẫu nhiên. Lưu ý rằng mặc dù hệ thống của video game hoàn toàn không ngẫu nhiên chút nào, nó vẫn có thể coi như ngẫu nhiên dưới góc nhìn của *đối thủ*: nếu tôi bắn bạn và bạn né thành công hoặc thất bại, tôi chẳng có quyền kiểm soát gì đối với việc đó cả.

[115] - Nhiều game thời gian thực diễn ra trên một bản đồ 3D mở không chia thành các “ô”. Điều này không ngăn cản bạn tạo ra một bàn cờ có chia ô để thay thế.

[116] **Một lưu ý ngắn về các loại lưới (Grids)**

[117] Có nhiều cách để tạo ra một bàn cờ, nhưng dưới đây là ba cách phổ biến giúp bạn bắt đầu:

[118] - Chia nhỏ thành lưới ô vuông. Lưới ô vuông dễ điều hướng và quen thuộc với hầu hết người chơi, nên chúng sẽ không làm nản lòng những người chơi phổ thông như một số phương pháp khác. Đối với các bàn cờ có nhiều chướng ngại vật và thử thách di chuyển, lưới ô vuông là lựa chọn lý tưởng vì rất dễ chặn một lối đi: chỉ một ô vuông không thể đi qua cũng buộc bạn phải đi vòng một quãng khá xa để sang phía bên kia. Nhược điểm của ô vuông là bạn chắc chắn sẽ đụng phải vấn đề về di chuyển đường chéo: đi chéo được tính là một ô hay hai ô? Một ô thì cảm giác quá nhanh; hai ô thì cảm giác quá chậm. (Giá trị thực tế là căn bậc hai của 2, tức khoảng 1,4 ô… nhưng nếu bạn đang làm việc với các giá trị số nguyên thì rõ ràng con số này không dùng được.)

[119] - Chia nhỏ thành lưới lục giác (hexes). Lưới lục giác có một số đặc tính toán học rất đẹp, ở chỗ một mục tiêu cách xa 3 ô lục giác thì *luôn* cách đúng bấy nhiêu ô, bất kể bạn chọn con đường nào trong số nhiều lối đi; điều này giải quyết được vấn đề “di chuyển theo đường chéo nhanh cỡ nào” của lưới ô vuông. Về mặt hạn chế, bàn cờ lục giác khiến việc đi vòng qua chướng ngại vật trở nên dễ dàng hơn nhiều, nên sự di chuyển ít bị gò bó hơn. Điều này có thể đáng mong muốn hoặc không, tuỳ thuộc vào bản chất game của bạn. Ngoài ra, lưới lục giác trông khá “hàn lâm/mọt sách” (geeky) và có khả năng làm nản lòng những người chơi chưa có nhiều kinh nghiệm với phong cách chơi này.

[120] - Không gian mở, không bàn cờ. Thay vào đó, hãy dùng thước dây và di chuyển các quân cờ của bạn một số inch (hoặc centimet, hay đơn vị gì tuỳ ý) nhất định mỗi lượt. Cách này mang lại sự di chuyển mượt mà và chính xác nhất, mặc dù nó có nhiều nhược điểm tương tự như bản đồ lục giác, và cũng dễ bị ảnh hưởng nếu ai đó vô tình chạm vào bàn làm các quân cờ xê dịch khỏi vị trí ban đầu.

[121] **Thêm tính năng so với Giữ cho đơn giản**

[122] Nhiều bản mẫu giai đoạn đầu rất dễ làm người ta nôn nóng muốn nhồi nhét thêm các tính năng phụ, chẳng hạn như máu, đạn dược và nhiều loại tài nguyên khác. Tại sao không bắt đầu với tất cả các hệ thống phụ này đã được đặt sẵn vào vị trí, thay vì chỉ bắt đầu với hệ thống cốt lõi đơn giản? Có một vài lý do để bắt đầu với một bộ luật chơi cốt lõi đơn giản rồi mới thêm dần từng luật một, thay vì cố gắng thiết kế toàn bộ game trong một nỗ lực lớn duy nhất:

[123] - Nếu các luật chơi cốt lõi, cơ bản không hoạt động, thì việc chồng thêm các luật phụ lên trên nhìn chung cũng sẽ không làm nó hoạt động được. Hãy làm cho phần cơ bản vận hành trơn tru trước đã, *trước khi* bạn bắt đầu thêm sự phức tạp.

[124] - Thực tế là, nếu bạn xây dựng các luật phụ trên một nền móng không vững chắc, những vấn đề thực sự nằm bên dưới thiết kế của bạn có thể bị che khuất! Có thể bạn *cảm thấy* có gì đó sai sai, nhưng nếu có quá nhiều hệ thống, tài nguyên và vật thể trong game, sẽ rất khó để phân biệt liệu bạn đang gặp vấn đề với cơ chế cốt lõi, hay sự cân bằng của một tài nguyên cụ thể, hay thiết kế bản đồ, hay một thứ gì khác.

[125] Ở giai đoạn đầu của quy trình thiết kế, nhìn chung tốt hơn là giữ mọi thứ càng đơn giản càng tốt. Đối với mỗi luật chơi, cơ chế, vật thể hoặc tài nguyên mà bạn muốn đưa vào, hãy tự hỏi: thứ này có *thực sự* cần thiết *ngay lúc này* không? Ở thời điểm này, hãy để sự lười biếng lấn át sự sáng tạo của bạn. Thêm một thứ gì đó vào thiết kế dễ hơn nhiều so với việc loại bỏ nó đi, vì vậy hãy chỉ thêm mức tối thiểu có thể để có được một game vận hành và chơi được.

[126] Nếu bạn gặp khó khăn với việc này, hãy thử viết ra một danh sách tất cả các ý tưởng bạn có và muốn đưa vào game, sau đó gạch bỏ càng nhiều càng tốt. Tự hỏi xem những mục còn lại trong danh sách có tạo thành một game hoàn chỉnh, chơi được hay không. Nếu có, hãy cố gắng gạch bỏ thêm nữa, cho đến khi bạn hoàn toàn không thể gạch thêm được nữa.

[127] Việc chia sẻ ý tưởng của bạn với một nhà thiết kế khác — người không có sự gắn bó cá nhân và tình cảm với ý tưởng cưng của bạn — cũng có thể giúp ích. Hãy mời họ thẳng tay quyết định xem luật chơi nào của bạn có thể vứt bỏ. Trong khuôn khổ khoá học này, bạn có thể đề nghị trao đổi với bất kỳ đồng nghiệp nào ở gần bạn: bạn xem bản mẫu của tôi, tôi sẽ xem bản mẫu của bạn!

[128] **Tiến về phía trước**

[129] Một khi bạn đã có lối chơi cốt lõi và nó *hoạt động*, lúc đó bạn có thể thêm các tính năng mới. Cám dỗ ở thời điểm này là thêm vào tất cả mọi thứ bạn từng nghĩ ra ban đầu. Hãy cưỡng lại cám dỗ này. Thay vào đó, hãy thêm *một* tính năng mới, và playtest lại cho đến khi tính năng mới đó hoạt động ổn, hoặc bạn quyết định rằng nó không hiệu quả và cần phải loại bỏ.

[130] Tại sao không thêm tất cả cùng một lúc? Bởi vì mỗi thứ mới bạn thêm vào đều có thể tiềm ẩn vài vấn đề. Nếu bạn chỉ thêm một luật mới và một hệ thống trọng yếu của game bị hỏng trong lúc playtest, bạn biết *chính xác* vấn đề nằm ở đâu, vì bạn chỉ thay đổi một thứ duy nhất. Nếu bạn thêm mười luật mới và có thứ gì đó bị hỏng, sẽ khó hơn nhiều để khoanh vùng xem luật nào (hoặc tổ hợp luật nào) đã gây ra vấn đề. Nhân tiện, phần này khá giống với lập trình: nếu bạn viết mã theo từng đoạn nhỏ rồi kiểm thử đơn vị (unit test), việc tìm lỗi sẽ dễ hơn nhiều so với việc viết mười nghìn dòng mã giữa các lần kiểm thử.

[131] Đúng vậy, việc này rất tẻ nhạt. Bạn phải playtest, rồi sửa một luật, rồi playtest lại, rồi sửa một luật khác, và cứ làm như vậy hàng chục (thậm chí hàng trăm) lần. Vài buổi playtest đầu tiên thì vui đấy, nhưng bạn sẽ nhanh chóng phát ngán toàn bộ công việc này. Đây là một phần của quy trình thiết kế. Đôi khi, thiết kế game là một công việc vất vả và chẳng mấy vui vẻ. Đây là điều bạn cần chấp nhận nếu có khát vọng trở thành một nhà thiết kế chuyên nghiệp. Chỉ cần nhớ rằng mục đích của việc này là tạo ra một game *thực sự* vui, và nếu nó chưa đạt đến mức đó, thì đó chính là động lực để bạn thay đổi điều gì đó và playtest lại cho đến khi chạm tới mục tiêu.

[132] Chương này được chuyển thể từ [Level 4](https://gamedesignconcepts.wordpress.com/2009/07/09/level-4-the-early-stages-of-the-design-process/) của khoá học *Game Design Concepts* của Ian Schreiber.

===FILE cg-05.txt===

# Creating Games cg-05

Nguồn: [https://pressbooks.usnh.edu/creatinggames/](https://pressbooks.usnh.edu/creatinggames/) (Cathie LeBlanc, Creating Games, CC BY 4.0; dựa trên Game Design Concepts của Ian Schreiber, CC BY 3.0)

[1] # Quy trình thiết kế: Playtest

[2] Từ “playtest”, cũng giống như từ “game”, bị lạm dụng quá mức và có thể mang những ý nghĩa khác nhau đối với những người khác nhau. Nhìn chung, thuật ngữ này bao trùm bất kỳ hoạt động nào mà bạn đang chơi một game đang trong quá trình phát triển nhằm mục đích cải thiện nó. Nhưng các buổi playtest khác nhau có thể có những mục tiêu khác nhau, và điều quan trọng là bạn phải biết mục tiêu của mình là gì trước khi bắt tay vào làm bất cứ điều gì.

[3] Các khái niệm trong phần mô tả những loại hình playtest khác nhau dưới đây quan trọng hơn nhiều so với tên gọi của chúng.

[4] *Kiểm thử lỗi (hay Đảm bảo chất lượng - QA)*

[5] Mục đích của QA là tìm ra các sai sót trong cách vận hành của game so với thiết kế của nó. Yếu tố “vui” không nằm trong phương trình này. Nếu nhà thiết kế nói rằng game phải làm điều A nhưng thực tế nó lại làm điều B (ngay cả khi điều B mà game *đang* làm có thể vượt trội hơn), thì đó vẫn là một lỗi cần được xác định.

[6] Thông thường, chúng ta nghĩ kiểm thử lỗi là việc dành riêng cho video game. Board game cũng có một loại kiểm thử tương ứng, trong đó mục đích là tìm ra các lỗ hổng trong luật chơi và những ngõ cụt trong lối chơi – những khoảng trống trong game mà nhà thiết kế chưa lường tới.

[7] *Kiểm thử nhóm tiêu điểm (Focus Testing)*

[8] Trong một buổi kiểm thử nhóm tiêu điểm, bạn tập hợp những người chơi thuộc nhóm nhân khẩu học của đối tượng mục tiêu nhằm xác định xem game đáp ứng nhu cầu của họ tốt đến mức nào. Việc này thường được thực hiện cho mục đích tiếp thị, nhưng nếu có sự tham gia của các nhà thiết kế game, nó cũng có thể giúp làm cho game trở nên thú vị hơn đối với nhóm nhân khẩu học cụ thể đó.

[9] *Kiểm thử tính khả dụng (Usability Testing)*

[10] Trong một buổi kiểm thử tính khả dụng, người chơi được giao những nhiệm vụ cụ thể cần hoàn thành nhằm xem liệu họ có hiểu cách điều khiển game hay không. Việc này được thực hiện thường xuyên trong ngành công nghiệp phần mềm nói chung để đảm bảo một phần mềm dễ học và dễ sử dụng. Video game cũng có thể tận dụng phương pháp này, và kết quả từ một buổi kiểm thử tính khả dụng có thể dùng để thay đổi cơ chế điều khiển hoặc chỉnh sửa các màn chơi đầu tiên nhằm hướng dẫn cách điều khiển hiệu quả hơn.

[11] Trong board game, tính khả dụng còn quan trọng gấp đôi, vì không có máy tính nào phản hồi thao tác của người chơi giúp bạn cả. Nếu bạn hiểu nhầm cách hoạt động của nhà cửa trong *Monopoly* và đặt chúng lên các ô Khí vận (Community Chest), trò chơi sẽ không ngăn bạn lại. Bằng cách quan sát những người chơi đang cố gắng chơi thử game của bạn, bạn có thể học được rất nhiều về cách thiết kế các mảnh ghép khác nhau của game sao cho chúng dễ dùng và trực quan.

[12] *Kiểm thử cân bằng (Balance Testing)*

[13] Một game thú vị có thể nhanh chóng trở nên nhàm chán nếu tồn tại một dạng khai thác lỗ hổng lối chơi (exploit) nào đó cho phép người chơi bỏ qua hầu hết các lựa chọn thú vị trong game. Nếu chỉ có duy nhất một chiến thuật có thể giành chiến thắng và cuộc chơi chỉ là chuyện xem người chơi nào tuân theo chiến thuật đó tốt nhất, thì game sẽ không hấp dẫn bằng việc có nhiều con đường dẫn đến chiến thắng. Tương tự, nếu một người chơi có lợi thế rõ rệt hơn những người khác, việc nhận diện điều đó là rất quan trọng để người chơi không cảm thấy game thiếu công bằng. Mục đích của loại kiểm thử này là xác định sự mất cân bằng trong game để nhà thiết kế có thể khắc phục chúng.

[14] *Kiểm thử độ vui (Fun Testing)*

[15] Một game có thể dễ sử dụng, cân bằng và vận hành trơn tru nhưng vẫn kém hấp dẫn. Cái “yếu tố vui” khó nắm bắt đó có thể khó để thiết kế một cách có chủ đích, nhưng khi mọi người chơi game thì việc họ có đang vui hay không lại khá rõ ràng. Một số khía cạnh của game có thể vui hơn những khía cạnh khác, vì vậy việc tìm ra những phần nào của game cần được giữ nguyên… chứ không chỉ những phần cần thay đổi cũng rất quan trọng.

[16] Tất cả các hình thức kiểm thử này đều có một số điểm chung. Các thực hành tốt nhất cũng tương tự nhau nếu không muốn nói là giống hệt. Tất cả đều quan trọng đối với sự thành công của một dự án. Vậy tại sao phải phân biệt chúng?

[17] Lý do là vì mỗi loại hình phù hợp với những giai đoạn hoàn thiện khác nhau của một dự án. Mỗi loại kiểm thử có những mục tiêu khác nhau, và bạn cần biết mục tiêu của mình là gì trước khi có thể đạt được nó.

[18] **Trình tự tác động**

[19] Khi nào bạn nên thực hiện loại playtest nào? Bạn thực hiện chúng theo trình tự nào? Phần lớn phụ thuộc vào dự án cụ thể của bạn, nên một phần việc này sẽ tuỳ thuộc vào phán đoán của bạn với tư cách là nhà thiết kế. Tuy nhiên, vẫn có một số nguyên tắc chỉ dẫn.

[20] - Rất sớm trong dự án, bạn cần đảm bảo dự án của mình sẽ đáp ứng được các mục tiêu thiết kế (thường thì “mục tiêu thiết kế” là làm ra một game chơi vui). Việc kiểm thử độ vui là cần thiết để đảm bảo bạn không tốn nhiều thời gian xây dựng trên một nền móng sai lầm. Nếu bạn đang làm một game cho một thị trường cụ thể, kiểm thử nhóm tiêu điểm cũng có thể được thực hiện ở giai đoạn đầu, đơn giản là để hỏi đối tượng mục tiêu xem một game với ý tưởng cụ thể như vậy có nghe hấp dẫn với họ chút nào không.

[21] - Một khi bạn biết mình đã nắm được thứ gì đó giá trị, bạn cần củng cố các cơ chế. Thiết kế toàn bộ game, đảm bảo mọi chi tiết đều được chăm chút. Kiểm thử để tìm “lỗi”. (Lưu ý rằng kiểm thử lỗi trong các dự án phần mềm thường được thực hiện liên tục xuyên suốt dự án, tăng dần cường độ về cuối. Tuy nhiên, các game phi kỹ thuật số dễ “gỡ lỗi” hơn, và một “lỗi” có thể làm gián đoạn ngay lập tức một buổi playtest, vì vậy việc có một bộ luật chơi hoàn chỉnh ngay từ đầu quy trình là rất quan trọng đối với chúng ta.)

[22] - Một khi game đã vui và thiết kế đã hoàn chỉnh, hãy chuyển dần từ kiểm thử độ vui sang kiểm thử cân bằng game. Đảm bảo rằng mọi giá trị số học và năng lực của người chơi đều nằm ở mức bạn mong muốn.

[23] - Khi game đã vận hành ổn định và cân bằng, ở giai đoạn cuối, bạn sẽ muốn nghĩ nhiều hơn về tính khả dụng của game. Khi thay đổi tính khả dụng, bạn không thay đổi bất kỳ cơ chế nào, mà chỉ thay đổi cách các cơ chế đó được trình bày trực quan cho người chơi. Đây là một bước quan trọng nhưng thường bị bỏ qua. Nếu bạn từng gặp một game mà bạn chỉ có thể học cách chơi thông qua việc được người chơi khác chỉ dẫn (thay vì tự đọc luật chơi), đó chính là kiểu thất bại về tính khả dụng mà bạn muốn tránh trong các dự án của mình. Bạn cũng có thể thực hiện thêm kiểm thử nhóm tiêu điểm vào thời điểm này, để đảm bảo chủ đề và các yếu tố hình ảnh của game thu hút được đối tượng mục tiêu.

[24] Hãy nhớ rằng, đây chỉ là những nguyên tắc chỉ dẫn. Ví dụ, nếu việc game của bạn được đón nhận nồng nhiệt bởi một nhóm nhân khẩu học cụ thể là cực kỳ quan trọng, bạn có thể phải thực hiện kiểm thử nhóm tiêu điểm xuyên suốt mọi giai đoạn của dự án. Đừng để trình tự này trở thành ông chủ sai khiến bạn.

[25] **Các nhóm người playtest khác nhau**

[26] Cũng như có nhiều loại kiểm thử khác nhau, có nhiều nhóm người kiểm thử khác nhau. Mỗi nhóm người kiểm thử có điểm mạnh và điểm yếu riêng, và một số nhóm quan trọng đối với một vài loại kiểm thử nhất định hơn những nhóm khác.

[27] - Chính bản thân bạn. Bạn là người playtest giá trị nhất của chính mình. Đừng quên khả năng tự mình chơi thử game của bạn. Bạn hiểu game của mình hơn bất kỳ ai.

[28] - Các nhà thiết kế game khác. Nếu bạn đủ may mắn để quen biết cá nhân một vài nhà thiết kế game giỏi khác, bạn có thể thực hiện những buổi kiểm thử cực kỳ hữu ích thông qua họ. Họ có khả năng phân tích game của bạn một cách phản biện và đề xuất các giải pháp thiết kế. (Nếu bạn không quen nhà thiết kế chuyên nghiệp nào, có lẽ ít nhất bạn cũng có thể kết nối với những học viên khác trong khoá học này.)

[29] - Bạn bè thân thiết, gia đình và người tâm giao. Những người thân cận sẵn lòng dành thời gian để kiểm thử game của bạn rất hữu ích. Họ dễ tiếp cận và có thể thu xếp thời gian như một sự giúp đỡ dành cho bạn. Hãy trân trọng họ, và đừng lạm dụng lòng tốt của họ. Lưu ý rằng những người này có thể không rơi vào bất kỳ nhóm nào khác, nên dù họ rất tốt cho các buổi kiểm thử giai đoạn đầu, họ có thể không phù hợp cho các buổi kiểm thử chuyên sâu hơn về lỗi hoặc cân bằng vì họ có thể không biết phải tìm kiếm điều gì.

[30] - Game thủ giàu kinh nghiệm. Những người chơi game lão luyện rất giỏi trong việc tìm ra các lỗ hổng khai thác và chiến thuật áp đảo trong game, và rất phù hợp cho việc kiểm thử cân bằng.

[31] - Người lạ hoàn toàn. Những người thuộc đối tượng mục tiêu của bạn rất phù hợp cho kiểm thử nhóm tiêu điểm và kiểm thử tính khả dụng, và họ tuyệt đối thiết yếu khi kiểm thử độ vui. Tuy nhiên, việc tìm kiếm họ có thể hơi khó khăn, bởi phần lớn chúng ta không có bản tính tự nhiên là cứ bước tới chỗ một người chưa từng gặp mặt và nhờ họ chơi thử một game.

[32] **Trình tự mức độ thân quen**

[33] Nhìn chung, bạn sẽ muốn đi qua các nhóm người kiểm thử theo trình tự từ thân quen đến ít thân quen hơn. Hãy kiểm thử với chính mình trước, sau đó với bạn bè thân thiết, rồi đến những người quen hữu ích (vì họ là nhà thiết kế, game thủ, hoặc thuộc thị trường mục tiêu), và cuối cùng là với người lạ.

[34] Nếu bạn cho người khác xem tác phẩm của mình quá sớm, nhiều khả năng nó vẫn đang ở trạng thái quá thô sơ với vô số lỗi thiết kế và lỗ hổng trong luật chơi, điều này sẽ làm lãng phí thời gian và gây ức chế cho họ, mà bạn thì muốn đối xử với những người playtest của mình tốt hơn thế. Ngoài ra, nếu bạn bắt đầu playtest với người lạ quá sớm trong quy trình, bạn có thể không nhận được phản hồi hữu ích – chẳng hạn, nếu bản mẫu game của bạn đang ở trạng thái thô với đồ hoạ và thành phần sơ sài, những người playtest có thể bận nhận xét về chất lượng tồi tệ của các quân cờ đến mức không thể tập trung vào lối chơi.

[35] Đến đây, bạn có thể bị cám dỗ việc tự mình làm *tất cả* các buổi playtest, để không phải phụ thuộc vào người khác hay phải theo dõi lịch trình của họ. Trên thực tế, nhà thiết kế rồi sẽ trở nên quá gắn bó với dự án của chính mình và *quá* quen thuộc với các hệ thống của game đến mức có thể bỏ sót một số lỗi rất hiển nhiên. Nếu bạn giữ nguyên một nhóm người playtest đủ lâu, họ cũng sẽ mắc phải vấn đề tương tự. Bạn cần liên tục đưa những đôi mắt mới mẻ vào nhìn nhận game của mình xuyên suốt dự án.

[36] Chương này được chuyển thể từ [Level 12](https://gamedesignconcepts.wordpress.com/2009/08/06/level-12-solo-testing/) của khoá học *Game Design Concepts* của Ian Schreiber.

[37] # Quy trình thiết kế: Bàn thêm về playtest

[38] Trong giai đoạn đầu của việc playtest, khi bạn đang chơi game cùng đội ngũ của mình, dưới đây là một số điều bạn nên tìm kiếm:

[39] *Game có đáp ứng được các mục tiêu thiết kế của bạn không?*

[40] Nó có vui không, ít nhất là đối với bạn? Mặc dù phần lớn thời gian bạn không phải là người playtest lý tưởng để đánh giá tính hiệu quả, nhưng nếu chính bạn còn không thấy vui thì hầu hết những người khác có lẽ cũng vậy.

[41] *Có bất kỳ lỗ hổng nào trong luật chơi không?*

[42] Một “lỗ hổng” là tình huống mà luật chơi đơn giản là không nói rõ phải tiếp tục như thế nào. Ví dụ, có lẽ một trong các luật chơi của bạn quy định rằng quân đội của người chơi này có thể tấn công quân đội của người chơi kia, nhưng bạn vẫn chưa có luật để phân định kết quả trận đánh. Điều gì xảy ra trong trường hợp này? Trên thực tế, điều xảy ra là người chơi ngồi chờ xung quanh trong khi nhà thiết kế vắt óc nghĩ xem phải làm gì!

[43] Lấy ví dụ, hãy xem xét bộ luật chơi sau đây cho trò Cờ ca-rô (Tic-Tac-Toe) chơi trên lưới 4×4:

[44] - Người chơi: 2

[45] - Mục tiêu: Tạo thành một đường thẳng gồm các ký hiệu.

[46] - Thiết lập: Vẽ một lưới ô vuông 4×4.

[47] - Diễn tiến cuộc chơi: Đến lượt mình, đặt ký hiệu của bạn (“X” hoặc “O”) vào một ô vuông trống.

[48] - Phân định kết cục: Nếu một trong hai người chơi trong lượt của mình có một hàng gồm bốn ký hiệu của họ nằm trên một đường thẳng (ngang, dọc hoặc chéo), họ thắng.

[49] Nếu bạn cố gắng chơi trò này chỉ bằng cách làm theo đúng luật, bạn sẽ nhanh chóng nhận ra rằng mình thậm chí còn không thể bắt đầu – chẳng chỗ nào nói người chơi nào là X hay O, hoặc ai đi lượt đầu tiên! Để khắc phục điều này, bạn sẽ phải thêm một quy định để xử lý. Ví dụ:

[50] Thiết lập: Vẽ một lưới ô vuông 4×4. Chọn một người chơi đi trước, người này được gán ký hiệu “X”. Người chơi còn lại nhận ký hiệu “O”.

[51] *Có bất kỳ ngõ cụt nào không?*

[52] Một “ngõ cụt” là trạng thái game mà ở đó không còn cách nào để tiếp tục tiến triển thêm nữa, nhưng game vẫn chưa được phân định kết cục. Hãy xem xét bộ luật *Cờ ca-rô 4×4* đã chỉnh sửa ở trên của chúng ta. Giả sử cả hai người chơi điền kín tất cả các ô vuông trên bàn cờ mà không ai giành chiến thắng. Tại thời điểm này, game không thể tiếp tục, vì luật chơi nói rằng người chơi phải đặt ký hiệu của họ vào một ô vuông trống. Không còn ô vuông trống nào nữa, nên người chơi không thể thực hiện lượt đi. Nhưng cũng không có sự phân định kết cục, vì không người chơi nào thắng cả. Trong trường hợp này, một luật chơi mới sẽ phải được thêm vào (chẳng hạn như: ở phần phân định kết cục, nếu không người chơi nào có thể thực hiện nước đi hợp lệ và chưa ai thắng, thì ván đấu kết thúc hoà).

[53] *Có luật chơi nào chưa rõ ràng không?*

[54] Việc chúng ta tự mặc định những thứ có sẵn trong đầu là điều tự nhiên, đến mức chúng ta thường quên viết chúng ra trong bộ luật chơi. Hãy cố gắng rà soát lại luật chơi của bạn và xem liệu có điều gì bạn đang tự ngầm hiểu mà người chơi của bạn có thể không hiểu hay không.

[55] *Có bất kỳ lỗ hổng khai thác luật chơi quá rõ rệt nào không?*

[56] Có tồn tại một chiến thuật đơn lẻ nào giúp giành chiến thắng dễ dàng không? Hãy cố gắng tìm ra nó. Sẽ đỡ xấu hổ hơn nhiều nếu chính bạn tìm ra và sửa nó, thay vì để nó bị phát hiện bởi những người playtest (hoặc tệ hơn, bởi người chơi của bạn *sau khi* bạn phát hành game). Sự thiếu rõ ràng và các lỗ hổng khai thác thường khó tìm thấy trong chính game của bạn; suy cho cùng, bạn đã cố gắng thiết kế game này để không mắc bất kỳ vấn đề nào mà. Dẫu vậy, hãy nỗ lực một cách trung thực, và đôi khi bạn sẽ được đền đáp bằng việc phát hiện và sửa chữa sai sót từ sớm (điều này tiết kiệm *rất nhiều* thời gian về lâu dài, giúp bạn có thêm thời gian để lặp trên các phần khác của thiết kế).

[57] Bạn có thể nghĩ rằng việc tìm kiếm lỗ hổng khai thác là việc nên làm ở giai đoạn sau của dự án khi cân bằng game. Đôi khi đúng là như vậy. Đó là vấn đề về mức độ. Nếu một lỗ hổng khai thác mạnh *đến mức* và rõ rệt *đến mức* nó ngăn cản các buổi playtest cung cấp cho bạn thông tin thực chất về game, hãy sửa nó ngay bây giờ.

[58] Tại thời điểm này của dự án, bạn nên có một bản mẫu chơi được của game, cùng một bộ luật chơi. Bạn nên đã tự mình playtest cùng đội ngũ của mình ít nhất một lần, xác định được bất kỳ vấn đề quá hiển nhiên nào, và đã lặp trên thiết kế của mình. Bạn nên tiếp tục làm điều này cho đến khi thiết kế đạt đến điểm mà bạn tự tin rằng có thể chơi trọn vẹn từ đầu đến cuối mà không cần phải thực hiện những thay đổi lớn.

[59] Một khi bạn đạt đến điểm đó, mục tiêu của bạn chuyển từ “làm cho game này vận hành được” sang “đảm bảo các cơ chế cốt lõi thực sự vui” (hoặc bất cứ mục tiêu thiết kế nào của bạn, nếu không phải là “vui”). Ai sẽ là những người playtest tốt nhất để giúp bạn việc này?

[60] Người chơi thông thường (chẳng hạn như bạn bè và gia đình, hoặc thậm chí người lạ hoàn toàn) chỉ hữu ích ở mức độ hạn chế tại đây. Bằng cách quan sát họ, bạn có thể xác định liệu họ có đang có khoảng thời gian vui vẻ hay không và liệu game của bạn có đang đạt được các mục tiêu thiết kế hay không. Tuy nhiên, nếu có vấn đề phát sinh, một người chơi điển hình sẽ không thể đưa cho bạn phản hồi hữu ích nào khác ngoài “nó tuyệt lắm” hoặc “nó chán ngắt”. Việc xác định và khắc phục vấn đề sẽ hoàn toàn phụ thuộc vào bạn với tư cách là nhà thiết kế. Do đó, có thể sử dụng người kiểm thử thông thường nếu cần thiết, nhưng tính hữu ích của họ bị giới hạn.

[61] Tốt hơn nhiều là playtest với các nhà thiết kế game khác. Các nhà thiết kế game cũng có thể cho bạn biết game có vui không, *và* họ có thể đưa ra gợi ý về việc điểm nút vấn đề nằm ở đâu cũng như có thể thay đổi gì để làm cho game của bạn hay hơn. Bạn thường có thể có những cuộc thảo luận tuyệt vời sau khi chơi xong game, về thiết kế của game bạn và đôi khi về thiết kế game nói chung. Những cuộc thảo luận kiểu này rất quan trọng, và game của bạn có thể hay lên nhanh hơn nhiều nhờ có chúng.

[62] **Trở thành một nhà thiết kế xuất sắc**

[63] Khi người khác playtest game của bạn, hãy ghi nhớ những điều sau:

[64] - Game của bạn không hoàn hảo. Nếu game của bạn hoàn hảo, bạn đã chẳng cần phải playtest.

[65] - Chắc chắn sẽ có vấn đề. Mục tiêu của việc playtest là tìm ra và loại bỏ những vấn đề đó. Nếu tất cả những gì buổi playtest của bạn làm được chỉ là xác nhận rằng game của bạn hoàn hảo, bạn vừa lãng phí thời gian của chính mình và của tất cả mọi người.

[66] - Phát hiện ra vấn đề trong một buổi playtest quy mô nhỏ tốt hơn nhiều so với việc để chúng bị phát hiện sau khi game đã được in ấn và chuyển đến tay hàng triệu người chơi.

[67] - Nếu một trong những người playtest tìm ra một vấn đề lớn trong game của bạn, họ đã trao cho bạn một món quà tuyệt vời. Đừng tỏ ra thù địch hay phòng thủ; hãy tỏ lòng biết ơn.

[68] - Khi một vấn đề được người playtest chỉ ra, mục tiêu của bạn không phải là dùng lời lẽ để bảo vệ game của mình hay giải thích tại sao người playtest đó sai. Thứ nhất, ngay cả khi người playtest của bạn *đúng là* “sai”, điều đó có lẽ có nghĩa là rất nhiều người chơi khác cũng sẽ “sai” theo cách tương tự, và bạn không thể tự đóng gói bản thân vào trong hộp game để đi giải thích Tầm nhìn Vĩ đại của mình cho tất cả mọi người. Thứ hai, có lẽ người playtest đã đúng – họ đang nhìn game của bạn qua đôi mắt tươi mới, và nhiều khả năng có cái nhìn khách quan, không thiên kiến về game.

[69] - Nếu những người playtest thực sự chỉ ra vấn đề, phản ứng đúng đắn là ghi chép vấn đề đó vào sổ tay của bạn… và sau đó thảo luận về các mục tiêu thiết kế của bạn với những người playtest để bạn có thể thu thập thêm ý tưởng về cách bảo toàn mục tiêu trong khi thay đổi game.

[70] - Không phải ai cũng khéo léo trong giao tiếp. Đôi khi mọi người sẽ nói những điều về game của bạn (hoặc thậm chí về cá nhân bạn) nghe cực kỳ cay nghiệt. Đôi khi mọi người sẽ chế giễu game của bạn, hoặc chế nhạo hay mắng mỏ bạn vì một vấn đề trong thiết kế. Hãy nhớ rằng, bất kể nó được truyền đạt theo cách nào, đây vẫn là những nội dung cực kỳ hữu ích.

[71] - Cần một người có bản lĩnh vững vàng để nghe một câu nói kiểu như “game của bạn tệ hại, nó là game dở nhất tôi từng chơi, và suy rộng ra thì *bạn* cũng tệ hại và chẳng hơn gì một thứ chật đất” mà vẫn chân thành đáp lại được rằng: “Bạn vừa giúp tôi xác định được một vài lỗ hổng lớn trong game của mình. **Cảm ơn bạn.**” Đạt đến ngưỡng mà trong cuộc sống bạn đủ mạnh mẽ về mặt cảm xúc để có một cuộc đối đáp như thế nên là một trong những mục tiêu dài hạn của bạn với tư cách là một nhà thiết kế game. Bạn không nhất thiết phải đạt được điều đó ngay bây giờ. Bản thân tôi cũng chưa được như vậy. Nhưng tôi từng chứng kiến một cuộc đối đáp như thế từ một nhà thiết kế vĩ đại, và nó khiến tôi nhận ra mình còn phải đi một chặng đường dài đến nhường nào.

[72] **Điều hành một buổi playtest hiệu quả**

[73] Nếu bạn muốn những người playtest tiếp tục quay lại với các thiết kế tương lai của mình, hãy tôn trọng thời gian của họ hết mức có thể. Dưới đây là một số điều cần lưu ý:

[74] - Trước khi cho người chơi khác xem game của bạn, hãy đảm bảo bạn nhớ nằm lòng các luật chơi để không phải giở ra tra cứu. Hãy thử tự giải thích toàn bộ luật chơi cho chính mình trước gương để chắc chắn bạn làm được. Điều này sẽ tiết kiệm thời gian, nếu bạn chỉ mất vài phút để giải thích thay vì cả nửa tiếng đồng hồ.

[75] - Nếu bạn đã biết sẵn là có vấn đề (và chỉ là chưa có giải pháp) hoặc nếu bạn có những mục tiêu thiết kế cụ thể ngoài việc “làm ra một game vui”, hãy cho những người playtest biết trước điều này. Nó sẽ giúp họ nhạy bén hơn với các giải pháp tiềm năng.

[76] - Kết thúc buổi playtest sớm nhất có thể. Nếu bạn đã thu nhận được lượng thông tin hữu ích tối đa có thể sau nửa giờ chơi, hãy dừng lại ở đó (ngay cả khi một ván game trọn vẹn kéo dài tới ba tiếng). Hãy nhớ rằng mục đích của buổi playtest là để xác định vấn đề, chứ không phải để “chơi game”. Nếu bạn không còn phát hiện thêm vấn đề nào nữa, bạn đang lãng phí thời gian của mọi người.

[77] - Mang theo sổ tay playtest và ghi chép cẩn thận. Bạn *chắc chắn sẽ* quên sạch mọi thứ diễn ra, bất kể kết quả playtest lúc đó có vẻ hiển nhiên đến mức nào, vì vậy hãy đảm bảo bạn viết xuống từng mẩu thông tin mà bạn không muốn đánh mất.

[78] **Trở thành một người playtest xuất sắc**

[79] Dưới đây là một số điều bạn nên ghi nhớ khi kiểm thử game của người khác:

[80] - Khi kiểm thử, hãy dành cho nhà thiết kế và game sự chú tâm trọn vẹn của bạn. Suy cho cùng, bạn cũng muốn người khác dành sự lịch thiệp tương tự cho game của mình mà.

[81] - Đừng bỏ về giữa chừng buổi kiểm thử. Bên cạnh việc bất lịch sự, điều đó có thể làm sai lệch kết quả (không phải game nào cũng xử lý êm đẹp được khi một người chơi rời đi). Tối thiểu, nếu bạn biết mình có quỹ thời gian hạn hẹp hoặc có thể bị gọi đi giữa chừng ván đấu, hãy báo trước cho mọi người biết để họ có phương án xử lý phù hợp.

[82] - Hãy chi tiết nhất có thể. Đừng chỉ nói rằng game “vui” hay “chán”, hãy cố gắng phân tích tại sao. Tại thời điểm này, bạn đã có đủ nền tảng kiến thức để đưa ra những phản hồi có giá trị. Hãy tận dụng các kỹ năng thiết kế của bạn!

[83] - Dành một khoảng thời gian sau khi chơi để thảo luận với những người kiểm thử khác và nhà thiết kế. Trò chuyện về trải nghiệm chơi của bạn, và việc nó liên quan đến các cơ chế như thế nào.

[84] - Hãy nhớ rằng có rất nhiều mục tiêu playtest khả dĩ. Bạn đang chơi để xem game có vui không? Bạn đang chơi để giành chiến thắng? Bạn đang chơi để tìm lỗ hổng trong luật chơi? Hãy chơi sao cho phù hợp. Chúng ta vốn quá quen với việc chơi game theo phong cách cá nhân của riêng mình, nên có thể sẽ khó để nhớ rằng còn có những cách chơi khác. Hãy luôn ghi nhớ các mục tiêu của buổi playtest trong đầu.

[85] - Hãy lịch sự. Tấn công *game* một cách không thương tiếc, nhưng đừng tấn công *nhà thiết kế*.

[86] Chương này được chuyển thể từ [Level 12](https://gamedesignconcepts.wordpress.com/2009/08/06/level-12-solo-testing/) và [Level 13](https://gamedesignconcepts.wordpress.com/2009/08/10/level-13-playing-with-designers/) của khoá học *Game Design Concepts* của Ian Schreiber.

[87] # Một lưu ý về Sở hữu trí tuệ

[88] Đến thời điểm này, một số bạn có thể đang nghĩ rằng bằng việc nói về game của mình trên lớp hoặc đăng game lên mạng, bạn đang đối mặt với rủi ro bị ai đó Đánh Cắp Ý Tưởng Tuyệt Vời Của Mình. Làm thế nào bạn có thể tự bảo vệ mình khỏi mối đe doạ có kẻ lấy mất ý tưởng cơ bản của bạn, biến nó thành một game hoàn chỉnh, bán được tiền, và để bạn trắng tay?

[89] Một trong những học viên tham gia khoá học của Ian Schreiber, Dan Rosenthal, đã viết [một bài báo trình bày chi tiết những kiến thức cơ bản về luật IP (sở hữu trí tuệ) liên quan đến game](http://gamedesignconcepts.pbworks.com/Legal-Issues-for-Game-Developers). Bài viết thừa nhận là tập trung vào luật pháp Hoa Kỳ, nhưng ý tưởng cốt lõi (rất đáng để nhắc lại ở đây) thì vẫn đúng đắn bất kể bạn đang ở đâu:

[90] > *Hãy nhớ rằng, ý tưởng không được bảo hộ bản quyền, không được đăng ký nhãn hiệu, không thể giữ làm bí mật thương mại, và việc đăng ký bằng sáng chế thì vừa khó khăn vừa tốn kém đến mức không tưởng. Dù sao bạn cũng không thể bảo vệ chúng, và bạn không nên cố làm điều đó — thay vào đó, bạn nên cố gắng nghĩ ra những ý tưởng mới, và bắt tay vào hiện thực hoá những ý tưởng hay. Đừng hoảng loạn khi bạn thấy những sự kiện như Game Jam, hay khoá học này và nghĩ rằng “Ian bảo tôi nên đăng tác phẩm của mình lên diễn đàn thảo luận, nhưng tôi vừa nghĩ ra một Ý Tưởng Tuyệt Vời(tm) và tôi không muốn người khác ăn cắp nó.” Ý tưởng là thứ nhan nhản trong ngành game, và giá trị của ý tưởng chẳng là gì so với giá trị của việc hiện thực hoá ý tưởng đó, chuyên môn cùng sự lao động miệt mài của bạn để phát triển nó thành thứ giúp bạn kiếm ra tiền thật. Nhưng quan trọng nhất, ngành công nghiệp của chúng ta có tính kết nối ngang rất cao, rất gắn bó và rất cởi mở hợp tác. Bạn sẽ thấy mọi người chia sẻ ý tưởng của họ tại GDC, thực hiện các dự án hợp tác giữa các studio, hoặc lấy cảm hứng từ cơ chế của một game để cải thiện một game khác. Đừng chống lại điều đó. Đó là cách mọi thứ vận hành, và bằng cách đón nhận bầu không khí cởi mở đó, bạn sẽ gặt hái được nhiều thành quả hơn nhiều.*

[91] Chương này được chuyển thể từ [Level 3](https://gamedesignconcepts.wordpress.com/2009/07/06/level-3-formal-elements-of-games/) của khoá học *Game Design Concepts* của Ian Schreiber.
