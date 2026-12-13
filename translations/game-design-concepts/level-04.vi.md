# Level 4: Những giai đoạn đầu của quy trình thiết kế

Nguyên tác: *Game Design Concepts*, Level 4: The Early Stages of the Design Process, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/09/level-4-the-early-stages-of-the-design-process/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.

[1] Chúng ta đã làm ra một vài game trong khoá học này, nên cũng đã trải qua quy trình sáng tạo ở quy mô nhỏ rồi. Nhưng phần lớn cách thiết kế của chúng ta từ đầu đến giờ đều mang tính chắp vá, ngẫu hứng: đây là một mớ yếu tố, cứ ném chung lại rồi gọi đó là game. Kết quả của kiểu thiết kế này, như dự đoán, sẽ là hên xui may rủi.

[2] Vậy còn với những dự án lớn hơn, nơi mức độ rủi ro và kỳ vọng cao hơn thì sao? Có quy trình nào có thể đi theo để dẫn tới những game *hay hơn* không? Chắc chắn là có quy trình lặp, nhưng chúng ta vẫn chưa đi sâu vào chi tiết của từng bước trong vòng lặp đó (thiết kế, playtest, đánh giá). Chính xác thì bạn nảy ra thiết kế ban đầu bằng cách nào? Đâu là cách playtest hiệu quả nhất? Khi đánh giá một game, bạn cần tìm kiếm điều gì, và làm sao biết được mình phải sửa chỗ nào? Đó chính là những thứ chúng ta sẽ tập trung giải quyết trong phần còn lại của khoá học này.

[3] Hôm nay, chúng ta sẽ xem xét bước đầu tiên của quy trình lặp: thiết kế ban đầu.

[4] ## Thông báo khoá học

[5] Chỉ có một vài nhận xét dựa trên phản hồi nhận được từ thử thách đầu tiên trên diễn đàn:

[6] - Khi đề bài yêu cầu thiết kế một game, thứ tôi tìm kiếm là một sản phẩm ở trạng thái mà bạn có thể in luật chơi ra, tạo các thành phần trò chơi, và chơi được ngay. Một số bạn đăng bài về, chẳng hạn, một card game và chỉ lướt qua đại khái kiểu: “Bộ bài gồm 50 lá, đây là vài lá mẫu nhưng tôi chưa thiết kế các lá còn lại.” Đây không phải là một thiết kế hoàn chỉnh. Tôi khuyến khích các bạn làm ra những thiết kế trọn vẹn, khi bạn đang thiết kế một **game** chứ không chỉ là một ý tưởng sơ khai. Chính những chi tiết này mới là cốt lõi của việc thiết kế.

[7] - Nếu có sự bối rối nào về điều tôi đang yêu cầu, mà tôi chắc chắn chuyện đó sẽ xảy ra gần như mọi lần, đừng ngần ngại hỏi lại để làm rõ trong phần bình luận của blog. Tuy nhiên, tôi cũng khuyến khích các bạn tự diễn giải theo khả năng tốt nhất của mình. Trong các lớp học trực tiếp (và thường là cả ngoài Đời Thực), bạn có thể hỏi để được giải thích ngay lập tức nếu một ràng buộc nào đó chưa rõ ràng; nhưng ở khoá học này, vì chúng ta đi rất nhanh, không phải lúc nào cũng có đủ thời gian để bạn đăng bình luận, chờ tôi trả lời, rồi mới đọc phản hồi. Hãy sáng tạo nhưng công tâm trong cách bạn diễn giải đề bài.

[8] ## Đôi lời về các ràng buộc

[9] Có một chuyện thú vị đã xảy ra trong thử thách thứ Hai tuần này: số người chọn làm mức Kim Cương Đen (độ khó cao nhất) nhiều hơn tổng số người làm tất cả các mức độ khó khác cộng lại. Ngược lại, lúc đăng ký khoá học, chỉ khoảng một phần mười người tham gia tự nhận mình là nhà thiết kế game có kinh nghiệm. Chuyện gì đang xảy ra ở đây vậy?

[10] Một phần có thể là do lòng tự tôn. Dù mọi người sẵn sàng thừa nhận với tôi qua email riêng rằng mình hoàn toàn thiếu kinh nghiệm, việc công khai điều đó trên diễn đàn lại là chuyện khác hẳn. Một phần khác có thể là sự phấn khích trước thử thách. Mọi người muốn biết mình có thể đẩy giới hạn bản thân đi xa đến đâu.

[11] Tuy nhiên, một phần nữa có thể là vì việc thêm các ràng buộc thực chất lại làm cho thử thách *dễ hơn*. Nghe có vẻ ngược đời; suy cho cùng, chẳng phải mỗi ràng buộc mới chỉ là thêm một thứ bạn không được làm hay sao? Càng nhiều rào cản, nhiệm vụ chẳng phải càng khó hơn ư? Không phải lúc nào cũng vậy, nhất là trong trường hợp thiết kế game.

[12] Để hiểu điều này, chúng ta có thể nhìn nhận quy trình thiết kế game như một quá trình **chồng lớp liên tiếp các ràng buộc** lên một game. Mỗi luật chơi mới bạn thêm vào, mỗi tài nguyên bạn định nghĩa, thực chất chỉ là thêm một ràng buộc nữa đặt lên người chơi. Ở điểm khởi đầu của quy trình thiết kế, bạn có thể chưa có gì cả, và người chơi có thể làm bất cứ điều gì; đến cuối cùng, trải nghiệm người chơi được định hình sắc nét và bị ràng buộc chặt chẽ theo một cách đầy thú vị. (Chúng ta sẽ bàn xem “vui” thực sự là gì ở phần sau của khoá học.)

[13] Để dễ hình dung, hãy xét đến thể loại thường được gọi là video game “thế giới mở” (được phổ biến rộng rãi bởi *Grand Theft Auto*). Phản ứng điển hình của người chơi là những game này cho phép bạn làm bất cứ điều gì, chúng trao sự tự do hoàn toàn cho người chơi, và đó là lý do chúng vui. Tuy nhiên, một cái nhìn phân tích kỹ lưỡng sẽ cho thấy chúng *không* hề trao sự tự do hoàn toàn. Những game này thực chất ràng buộc người chơi theo rất nhiều cách: chỉ có một số cách nhất định để người chơi di chuyển, một tập hợp hữu hạn các vật thể họ có thể tương tác, và các nhân vật tự hành do máy điều khiển đi lang thang xung quanh đều bị chi phối bởi những thuật toán cụ thể. Chắc chắn là người chơi có nhiều quyết định và một tập hợp mục tiêu tương đối mở, nhưng có vô số ràng buộc ẩn sau để tạo nên ảo giác “có thể làm bất cứ điều gì” này.

[14] Nếu bạn chấp nhận cách giải thích này, rằng thiết kế chính là việc tạo ra các ràng buộc, thì bạn có thể thấy những ràng buộc áp đặt từ bên ngoài có thể được coi như đang cung cấp sẵn một phần của thiết kế ban đầu. Nhờ có thêm ràng buộc, khối lượng công việc thiết kế cần làm sẽ ít đi. Điều đó lý giải cho nghịch lý ban nãy.

[15] Các ràng buộc cũng có thể đóng vai trò như một mỏ neo hữu ích cho ý tưởng của bạn. Nếu tôi chỉ nói “hãy đi làm một game đi” mà không có ràng buộc nào, nhiều người sẽ chỉ ngồi đó ngơ ngác như nai đứng trước đèn pha, tự hỏi không biết bắt đầu từ đâu. Bằng cách thêm một ràng buộc (chẳng hạn như “Thế chiến I”), câu hỏi không còn là “tôi bắt đầu từ đâu” nữa mà trở thành “tôi sẽ làm gì với chất liệu này”. Và đó là một câu hỏi dễ trả lời hơn nhiều.

[16] Hầu hết các thử thách trong khoá học này đều sẽ đi kèm ràng buộc. Thực tế là phần lớn công việc thiết kế ngoài Đời Thực đều diễn ra trong khuôn khổ các ràng buộc: chẳng hạn một nhà phát hành yêu cầu làm game sử dụng một thương hiệu (IP) nhất định, thuộc một thể loại cụ thể, hoặc trong một khoảng thời gian và ngân sách cho trước. Một trong những lý do tôi nhắc đến điều này là để nhắc nhở bạn rằng đôi khi những ràng buộc này nghe có vẻ nực cười (“tôi *thực sự* phải nghĩ ra ý tưởng cho một game My Little Pony trên hệ máy DS sao?”) nhưng thực tế chúng thường giúp cuộc đời của nhà thiết kế dễ thở hơn rất nhiều.

[17] Có một lý do nữa khiến tôi nhắc đến các ràng buộc. Đối với những dịp hiếm hoi trong đời khi thực sự chẳng có ràng buộc nào do người khác áp đặt lên bạn (điều này phổ biến ở giới làm game “indie” và các nhà thiết kế tay ngang làm vì sở thích hơn là giới chuyên nghiệp), nếu bạn gặp khó khăn trong việc bắt đầu, một cách giải quyết là tự tạo ra vài ràng buộc cho chính mình. Hãy tự đặt ra giới hạn thời gian (các sự kiện “Game Jam” thường thử thách mọi người làm ra một game chỉ trong vòng 24 hoặc 48 giờ). Hãy chọn một chủ đề bạn thấy hứng thú và dùng nó làm bối cảnh. Hãy chọn một cơ chế cốt lõi mà bạn muốn khám phá. Sự lựa chọn đó có thể hoàn toàn tuỳ ý, nhưng nếu bạn đang bế tắc và không biết đưa game của mình đi theo hướng nào, cứ mạnh dạn chọn thêm một ràng buộc để giúp bản thân bắt tay vào làm. (Qua quá trình lặp, bạn luôn có thể gỡ bỏ ràng buộc tuỳ ý đó sau này nếu thấy nó đang kìm hãm thiết kế của mình.)

[18] ## Tìm kiếm ý tưởng

[19] Điều đầu tiên diễn ra trong quá trình thiết kế là bạn phải nghĩ ra phần lõi cơ bản của một ý tưởng. Nó không nhất thiết phải thành hình trọn vẹn, mà chỉ cần là một khái niệm nền tảng. Có rất nhiều điểm xuất phát khác nhau cho việc thiết kế một game. Dưới đây là một vài ví dụ, không theo thứ tự cụ thể nào:

[20] - Bắt đầu từ **“thẩm mỹ” (aesthetics) cốt lõi** — bạn muốn người chơi cảm thấy thế nào? Bạn muốn họ phản ứng ra sao? Trải nghiệm chơi nên như thế nào? Sau đó làm ngược lại từ trải nghiệm người chơi để tìm ra một bộ luật chơi sẽ đạt được thẩm mỹ mong muốn đó. Hãy nghĩ về trải nghiệm tuyệt vời nhất bạn từng có khi chơi game; những luật chơi nào đã dẫn đến trải nghiệm ấy?

[21] - Bắt đầu từ một **luật lệ** hoặc **hệ thống** mà bạn quan sát thấy trong đời sống hằng ngày, đặc biệt là hệ thống đòi hỏi con người phải đưa ra những quyết định thú vị. Hãy nhìn thế giới xung quanh bạn; bạn thấy những hệ thống nào có thể biến thành những game hay?

[22] - Bắt đầu từ một **thiết kế có sẵn đã được chứng minh hiệu quả**, sau đó chỉnh sửa để cải tiến nó (phương pháp “sao chép-và-tinh-chỉnh”). Điều này thường xảy ra khi làm các phần hậu bản (sequel) hoặc bản chuyển hệ (port) của những game sẵn có. Hãy nghĩ về một game mà bạn thấy có tiềm năng, nhưng chưa đẩy trải nghiệm đi xa hết mức có thể; bạn sẽ làm cho nó hay hơn bằng cách nào?

[23] - Bắt đầu từ **công nghệ**, chẳng hạn như một game engine mới (đối với video game) hoặc một loại quân cờ đặc biệt (như đế xoay cho các mô hình thu nhỏ). Tìm cách tận dụng nó trong một game. Có những món đồ gì đang nằm lăn lóc quanh chỗ ở của bạn mà chưa từng được dùng trong board game bao giờ, nhưng lại có thể trở thành những “mảnh ghép” game tuyệt vời?

[24] - Bắt đầu từ **chất liệu** có sẵn từ các nguồn khác, như tranh minh hoạ có sẵn hoặc các cơ chế game từng bị loại khỏi những dự án khác. Thiết kế một game để tận dụng chúng. Bạn có bộ sưu tập tranh vẽ cá nhân, hay những bản thiết kế game cũ mà bạn chưa biến thành sản phẩm hoàn chỉnh không? Còn các tác phẩm thuộc phạm vi công cộng, như nghệ thuật thời Phục Hưng thì sao? Bạn có thể thiết kế một game xoay quanh chúng như thế nào?

[25] - Bắt đầu từ một **cốt truyện** rồi thiết kế luật chơi cho phù hợp, tạo nên một game dẫn dắt bằng cốt truyện. Những kiểu câu chuyện nào hoạt động hiệu quả trong game?

[26] - Bắt đầu từ **nghiên cứu thị trường**: có thể bạn biết một nhóm đối tượng người chơi nào đó đang chưa được phục vụ đầy đủ, và muốn thiết kế một game dành riêng cho họ. Hoặc có thể bạn chỉ biết một thể loại nào đó đang rất “hot” hiện nay, và không có game lớn nào thuộc thể loại đó sắp ra mắt trong một khoảng thời gian nhất định, nên đây là một cơ hội. Bạn biến kiến thức này thành một game chơi được bằng cách nào?

[27] - Kết hợp nhiều yếu tố trong số này. Ví dụ, bắt đầu cùng lúc với **thẩm mỹ cốt lõi** và **cốt truyện**, bạn có thể làm ra một game nơi câu chuyện và lối chơi hoà quyện chặt chẽ với nhau.

[28] Khi bạn nghĩ ra những ý tưởng mới cho game, đó thường là những loại ý tưởng gì? Điểm xuất phát của bạn là gì? Điều này nói lên điều gì về con người bạn với tư cách một nhà thiết kế, và về những loại game bạn có khả năng sẽ tạo ra?

[29] ## Các phương pháp tìm kiếm ý tưởng khác

[30] Nếu bạn đang bị kẹt cứng vì “bí ý tưởng thiết kế” (phiên bản thiết kế game của chứng “bí ý tưởng viết lách”), có một số chiến thuật bạn sẽ thấy được nhắc đến ở nhiều nơi. Dưới đây là một vài cách:

[31] - Lưu giữ một bộ sưu tập cố định cho mọi ý tưởng của bạn về game, cơ chế, cốt truyện và mọi thứ khác. Thi thoảng hãy xem lại nó để kiểm tra xem có thứ gì từ nhiều năm trước mà bạn có thể dùng được không. Hãy bổ sung vào đó bất cứ khi nào một ý tưởng chợt loé lên mà bạn chưa thể dùng ngay, nhưng muốn quay lại khai thác sau.

[32] - Nghĩ ra một thứ gì đó ngẫu nhiên. Thử tìm cách tích hợp nó vào game của bạn.

[33] - Nghiên cứu thêm. Tìm hiểu sâu hơn về một khía cạnh nào đó của game, và rất có thể bạn sẽ tìm thấy những ý tưởng mới.

[34] - Quay về với những điều cơ bản. Nghĩ về các yếu tố hình thức của game. Mục tiêu của người chơi là gì? Luật chơi? Tài nguyên? Vân vân. Lưu ý rằng đằng nào bạn cũng phải định nghĩa những thứ này để có một game hoàn chỉnh, vì vậy việc tập trung giải quyết từng yếu tố một có thể gợi mở cho bạn những câu hỏi mới cần trả lời.

[35] - Brainstorm có bài bản, một mình hoặc theo nhóm. Một số người tin tưởng tuyệt đối vào phương pháp này, trong khi những người khác lại nói kết quả rất đáng ngờ. Điều tốt nhất tôi có thể nói là kết quả của nó cực kỳ khó đoán trước… cũng giống như hầu hết các hoạt động nghiên cứu và phát triển (R&D) vậy.

[36] - Tư duy phản biện về game. Bạn có thể đang có cuốn giáo trình về thiết kế game của *tôi*, cuốn sách chứa đựng một phần những gì Brenda và tôi đã đúc kết qua nhiều năm, nhưng bạn nên tự viết nên cuốn sách của *riêng mình* trong suốt cuộc đời (dù bạn có xuất bản nó hay không, ít nhất hãy giữ cho riêng mình). Khi bạn khám phá ra một điều gì đó hiệu quả hoặc không hiệu quả trong một game và bạn nghĩ mình có thể xác định được nguyên nhân gốc rễ như một “quy luật” (hoặc ít nhất là một nguyên tắc chỉ dẫn) của thiết kế game có thể áp dụng rộng rãi, hãy viết nó xuống! Nếu bạn chưa biết tại sao, cũng hãy viết *điều đó* xuống luôn, và định kỳ quay lại xem xét cho đến khi tìm ra câu trả lời.

[37] - Chơi thật nhiều game! Nhưng… hãy chơi như một *nhà thiết kế* chứ không chỉ là một người chơi. Đừng chỉ chơi để giải trí. Thay vào đó, hãy chơi với con mắt phản biện. Tự hỏi bản thân xem nhà thiết kế của game đó đã đưa ra những lựa chọn nào, tại sao bạn nghĩ họ lại chọn như vậy, và liệu những lựa chọn đó có hiệu quả hay không. Hãy chơi cả những game thuộc thể loại bạn không thích hoặc chưa bao giờ thử, và cố gắng tìm hiểu xem tại sao người khác lại thấy chúng vui. Ngoài ra, các cuốn sách hướng dẫn chơi game (hint guides) được xuất bản cũng rất hữu ích để đọc — về cơ bản chúng là những tài liệu thiết kế được trau chuốt, trình bày chi tiết toàn bộ các hệ thống của một game!

[38] - Và cuối cùng, hãy thực hành. Bắt tay vào làm các dự án của riêng bạn. Càng làm nhiều game, bạn sẽ càng giỏi làm game hơn… giống hệt như bất kỳ loại hình nghệ thuật nào khác.

[39] ## Làm bản mẫu (Prototyping)

[40] Hãy nhớ rằng, bạn càng lặp lại trên ý tưởng của mình được nhiều lần thì game cuối cùng sẽ càng hay. Một khi bạn đã có một ý tưởng cơ bản, bước tiếp theo là đưa nó vào dạng có thể chơi được càng nhanh và càng rẻ càng tốt. Điều đó sẽ để lại cho bạn nhiều thời gian nhất có thể để playtest và lặp.

[41] Như đã đề cập lần trước, việc lặp là tối quan trọng đối với những phần trong game có **rủi ro thiết kế** cao. Đối với các game “sao chép-và-tinh-chỉnh” mà phần lớn lối chơi được lấy từ một game có sẵn, làm mẫu nhanh sẽ ít quan trọng hơn. Điều này không có nghĩa là các game “sao chép” không hưởng lợi từ việc lặp, mà đơn giản là bạn nên sử dụng nó có chọn lọc ở những khu vực mà bạn *thực sự* đang đổi mới sáng tạo. Hãy ghi nhớ điều này cho thử thách hôm nay.

[42] ## Các “quy luật” của việc làm bản mẫu

[43] Hãy nhớ rằng toàn bộ mục đích của việc làm bản mẫu là tối đa hoá số lượng chu kỳ lặp. Hệ quả tất yếu: hãy làm mọi thứ có thể để giảm thời gian cần thiết cho mỗi lần lặp. Giờ hãy xem xét việc mỗi chu kỳ lặp thường bao gồm bốn bước: thiết kế, làm bản mẫu, playtest, và đánh giá. Trong số các bước này, bạn có thể tiết kiệm thời gian ở đâu?

[44] - Bạn không thể thực sự rút ngắn thời gian thiết kế luật chơi mà không làm tổn hại đến mục tiêu của mình. Bạn không thể hối thúc sự sáng tạo.

[45] - Bạn *có thể* giảm thời gian dành cho việc playtest bằng cách lên lịch hiệu quả và thiết kế các buổi playtest sao cho thu được lượng thông tin tối đa với thời gian chơi tối thiểu… nhưng việc này có giới hạn tự nhiên của nó, và vượt qua một ngưỡng nhất định thì bạn không thể chơi lướt qua game cho xong chuyện được.

[46] - Việc đánh giá không tốn nhiều thời gian lắm; bạn chỉ đang đưa ra một quyết định có/không đơn giản xem game đã “xong” hay “đủ tốt” chưa dựa trên kết quả playtest. Chẳng thu được lợi ích gì mấy nếu cố đốt cháy giai đoạn này thêm nữa.

[47] - Vì vậy, lựa chọn còn lại chính là giảm thời gian tạo ra một bản mẫu.

[48] Một vài điều cần ghi nhớ khi xây dựng một bản mẫu chơi được:

[49] - Làm nó càng nhanh càng tốt. Cắt giảm các bước rườm rà. Làm cho nó xấu xí và rẻ tiền hết mức có thể miễn là vẫn dùng được.

[50] - Tối thiểu hoá những thứ cần làm. Chỉ làm những gì tuyệt đối cần thiết để đánh giá game của bạn. Nếu bạn đang cố thử nghiệm một hệ thống chiến đấu mới, bạn không cần phải xây dựng toàn bộ hệ thống khám phá bản đồ. Nếu bạn đang làm một card game, viết tay lên thẻ ghi chú (index cards) sẽ nhanh hơn nhiều so với việc gõ mọi thứ vào Powerpoint, in lên giấy bìa cứng, rồi ngồi cắt thủ công từng lá. Có thời điểm và nơi chốn thích hợp để làm ra những thành phần đẹp mắt, và những giai đoạn đầu của thiết kế game **không phải** là thời điểm hay nơi chốn đó.

[51] - Làm cho bản mẫu của bạn dễ thay đổi. Bạn **chắc chắn sẽ** tìm thấy vấn đề khi playtest, vì vậy hãy làm sao để có thể chỉnh sửa nó ngay tại chỗ.

[52] Tất cả những nguyên tắc này đều đẩy các nhà thiết kế đi về một hướng tất yếu…

[53] ## Làm bản mẫu trên giấy

[54] Bạn có thể gọi nó là bản mẫu “giấy” hay “bìa cứng” hay “phi kỹ thuật số” hay “analog” hay bất cứ cái tên nào khác, nhưng ý tưởng cốt lõi là có một trò chơi vật lý trên bàn có thể chơi được mà không cần máy tính (hoặc ít nhất là không đòi hỏi phải viết mã lập trình). Lập trình rất tuyệt vời và mạnh mẽ nhưng nó cũng chậm chạp và tốn kém so với bản mẫu giấy. Dưới đây là một số ưu điểm của việc làm bản mẫu trên giấy:

[55] - Nó rẻ. Hầu hết các hệ thống đều có thể làm bản mẫu chỉ với một cây bút chì và vài tờ giấy, dù tôi vẫn sẽ gợi ý thêm các vật liệu khác cho những bạn có chút kinh phí để chi tiêu.

[56] - Nó nhanh. Bạn không phải loay hoay với việc lập trình, dàn trang, hay vẽ đồ hoạ. Chỉ cần viết vài chữ lên một mẩu giấy nháp là xong.

[57] - Nó dễ thay đổi. Không thích một con số nào đó? Tẩy đi và viết số mới vào.

[58] - Không cảm thấy tội lỗi khi vứt bỏ nó. Bạn nghĩ ra một ý tưởng nhưng không hiệu quả? Ồ thôi nào, bạn chỉ mất có nửa tiếng đồng hồ. Chuyện nhỏ. Nó giống như vẽ người que vậy: nếu nét vẽ người que đầu tiên của bạn không ổn, nó chỉ tốn của bạn vài giây, nên cứ gạch bỏ và vẽ lại thôi.

[59] - Giấy có thể dùng để mô hình hoá hầu hết các hệ thống lối chơi. Đúng vậy, kể cả phần lớn những hệ thống mà chúng ta thường mặc định là đặc thù của riêng video game.

[60] - Bằng cách tạo ra một thứ *chơi được*, bạn bị buộc phải thực sự **thiết kế các hệ thống**. Không còn kiểu lướt qua đại khái “game này sẽ có 50 lá bài chưa xác định” nữa. Bạn phải thực sự làm đúng công việc của một nhà thiết kế game, và thiết kế ra cái game đó!

[61] ## Hạn chế của bản mẫu giấy

[62] Bản mẫu giấy đúng là có một số hạn chế mà bạn nên biết:

[63] - Chúng không phải lúc nào cũng xử lý được các cơ chế đòi hỏi “phản xạ nhanh” (sự khéo léo tay chân hoặc căn thời gian chuẩn xác)… mặc dù cần lưu ý rằng có rất nhiều trò chơi phi kỹ thuật số dựa trên sự khéo léo. Hãy xem xét những điểm tương đồng và khác biệt giữa dòng video game *[Street Fighter](http://en.wikipedia.org/wiki/Street_Fighter_2)*, và tựa card game đối kháng thời gian thực *[Brawl](http://en.wikipedia.org/wiki/Brawl_(game))* của James Ernest. Một số thứ chuyển thể sang rất mượt… số khác thì không được như vậy.

[64] - Thông tin bị ẩn đối với cả hai người chơi nhưng vẫn đòi hỏi phải ghi chép theo dõi, chẳng hạn như cơ chế “Sương mù chiến tranh” (Fog of War) phổ biến trong các video game Chiến thuật Thời gian thực (RTS). Một lần nữa, lưu ý rằng đôi khi có thể lách qua hạn chế này — trò chơi trẻ em kinh điển *Battleship* có cơ chế “giống sương mù chiến tranh”, và board game *Clue* cũng có thông tin được giấu kín với tất cả người chơi.

[65] - Những phép tính cực kỳ phức tạp sẽ rất rườm rà khi làm trên giấy, và các hệ thống sử dụng chúng có thể phù hợp hơn để “làm bản mẫu” trong một chương trình bảng tính như *Excel*. Tuy nhiên, nếu các hệ thống phức tạp đó là một phần thiết yếu và cốt lõi của game, đó có thể là dấu hiệu cho thấy “máy tính đang được vui hơn cả người chơi” (trích lời Sid Meier), và có lẽ việc đơn giản hoá bớt sẽ giúp game dễ tiếp cận hơn.

[66] - Phần “mãn nhãn” như đồ hoạ chất lượng cao và hoạt ảnh hiển nhiên không thể làm bản mẫu dễ dàng bằng hình vẽ người que và những lá bài viết tay. Nhưng mặt khác, những thứ này không phải là một phần của cơ chế game. Nếu game của bạn dựa dẫm vào hình ảnh thay vì các hệ thống, đó là dấu hiệu cho thấy bạn chưa làm đủ tốt vai trò của một nhà thiết kế hệ thống.

[67] - Bản mẫu giấy không thực sự phù hợp để kiểm thử giao diện người dùng (UI) của một video game. UI trên máy tính có tính động, còn giấy thì tĩnh. Bạn có thể hình dung được bố cục thị giác qua vài bản phác thảo trên giấy, nhưng để biết nó thực sự được thao tác như thế nào trên máy tính, bạn sẽ cần một bản mẫu kỹ thuật số.

[68] Như bạn có thể thấy, ưu điểm của việc làm bản mẫu trên giấy mang tính phổ quát rất rộng còn hạn chế của nó chỉ nằm ở những trường hợp cụ thể, vì vậy khả năng làm bản mẫu trên giấy là một kỹ năng quan trọng mà bất kỳ nhà thiết kế game nào cũng cần trau dồi, bất kể họ làm video game, board game hay bất cứ thể loại trung gian nào.

[69] ## Bộ dụng cụ làm bản mẫu của nhà thiết kế phi kỹ thuật số

[70] Dưới đây là danh sách các vật liệu mà cá nhân tôi thấy hữu ích khi làm bản mẫu. Các nhà thiết kế khác có thể có những vật liệu yêu thích riêng của họ, vì vậy tôi rất mong chờ được thấy những cuộc thảo luận chắc chắn sẽ nảy sinh từ danh sách này:

[71] - Giấy, gồm nhiều loại: giấy trắng trơn, giấy kẻ ngang, và giấy kẻ ô vuông (graph paper). Chúng rất hữu ích để ghi chú chung, và để dựng nhanh các bàn cờ tạm thời cùng những bề mặt chơi khác.

[72] - Bút mực và bút chì màu. Hiển nhiên là bạn cần thứ gì đó để viết. Màu sắc mang lại cách thức dễ dàng để phân biệt giữa các yếu tố trong game, hoặc để chú thích lên các thành phần trò chơi của bạn.

[73] - Thẻ ghi chú (cỡ 3″x5″). Chúng giúp việc tạo các lá bài trở nên dễ dàng. Chúng xào bài tương đối ổn. Bạn có thể cắt đôi hoặc cắt làm ba để có các kích thước bài khác nhau. Bạn cũng có thể chỉ cần viết ý tưởng lên đây rồi dán lên tường, giúp việc sắp xếp suy nghĩ một cách trực quan trở nên dễ dàng. Chúng rất đa năng và rẻ tiền.

[74] - Kéo và băng dính. Lần lượt dùng để tách mọi thứ ra và dán chúng lại với nhau. Đối với thiết kế game, chúng cũng giống như dầu chống rỉ WD-40 và băng dính chịu lực đối với thợ sửa chữa vậy, vì cùng những lý do đó.

[75] - Kẹp giấy và/hoặc kẹp bướm. Thứ này giúp bạn cất giữ các vật liệu liên quan ở cùng một chỗ. Ví dụ, nếu bạn tạo ra nhiều “bộ bài” từ thẻ ghi chú, nó giúp bạn giữ chúng lại với nhau để không bị lẫn lộn (hoặc tệ hơn, lẫn với bài của các bản mẫu *khác*).

[76] - Hạt thuỷ tinh (đôi khi được gọi là “quân cờ Pente”) với nhiều màu sắc khác nhau. Chúng là những vật đánh dấu, thẻ đếm và quân cờ tuyệt vời.

[77] - Xúc xắc, thuộc nhiều loại khác nhau (4, 6, 8, 10, 12 và 20 mặt). Mỗi loại vài viên, với nhiều màu sắc khác nhau. Chúng cung cấp các biến số ngẫu nhiên độc lập (trái ngược với tính ngẫu nhiên phụ thuộc của việc rút bài). Để biết thêm thông tin về cách dùng xúc xắc và bài, hãy xem Chương 5 trong giáo trình *Challenges*. Lưu ý rằng xúc xắc cũng có thể làm quân cờ rất ổn khi có thể đồng thời “lưu trữ” một con số trên mặt của nó — ví dụ, một viên xúc xắc sáu mặt có thể đại diện cho một chiến binh có tối đa 6 điểm máu.

[78] - Một túi nhỏ đựng tiền xu mệnh giá thấp (đồng xu 1 cent ở Mỹ, và tôi thú nhận là mình không rõ các quốc gia khác dùng tiền xu ra sao). Tiền xu làm vật đánh dấu rất tốt, có thể tung lên để lấy biến số ngẫu nhiên, có hai mặt nên có thể đại diện cho một trong hai trạng thái (chẳng hạn người chơi nào trong hai người đang kiểm soát ô đó), và chúng có thể xếp chồng lên nhau dễ dàng hơn xúc xắc hay hạt thuỷ tinh.

[79] - Giấy dán chấm tròn nhiều màu (nhãn dán tròn nhỏ). Bạn có thể dán chúng lên hạt thuỷ tinh, xúc xắc hoặc tiền xu để đánh dấu, phân biệt hoặc tuỳ chỉnh chúng. Bạn có thể viết lên các chấm tròn này để cung cấp thêm thông tin nếu cần.

[80] - Một cuốn sổ tay giấy được để chung với các bản mẫu của bạn và dùng *chuyên biệt* cho việc ghi chép trong các buổi playtest. Đây là thứ mà bạn tuyệt đối không muốn vô tình làm thất lạc!

[81] Bạn tìm những thứ này ở đâu? Điều đó tuỳ thuộc vào nơi bạn sống. Hầu hết mọi thứ bạn có thể mua ở cửa hàng văn phòng phẩm (Staples, Office Depot và Office Max là những chuỗi cửa hàng lớn gần nơi tôi sống; chỗ bạn có thể có những cửa hàng khác), ngoại trừ xúc xắc, hạt thuỷ tinh và tiền xu. Tiền xu thì bạn có thể đổi ở ngân hàng (ở Mỹ, bạn có thể đổi lấy một trăm đồng xu 1 cent chỉ với một đô la — một món hời theo bất kỳ tiêu chuẩn nào cho các thành phần game chất lượng 🙂 ). Xúc xắc thường có ở các cửa hàng board game chuyên dụng hoặc tiệm truyện tranh, hoặc mua trực tuyến. Hạt thuỷ tinh có thể tìm thấy ở nhiều nơi. Các cửa hàng board game có bán. Các tiệm thú cưng bán đồ cho bể cá có thể bán chúng dưới dạng sỏi trang trí thuỷ sinh. Các cửa hàng thủ công mỹ nghệ có thể bán chúng dưới dạng hạt cườm thuỷ tinh làm trang sức và đồ thủ công. Chúng cũng đi kèm làm quân cờ trong nhiều game (tiêu biểu là *Pente*), nếu bạn tìm mua được một bộ game có hạt thuỷ tinh với giá rẻ.

[82] Các cửa hàng đồ thủ công mỹ nghệ, cả chuỗi bán lẻ lẫn trực tuyến (Michael’s là chuỗi cửa hàng lớn ở khu tôi ở), có thể mang lại nguồn cảm hứng tuyệt vời cho các nhà thiết kế game. Tôi từng tìm thấy số lượng lớn các khối lập phương bằng gỗ chưa sơn và đã sơn màu (rất hợp làm thẻ đánh dấu tài nguyên và cũng có thể làm xúc xắc tuỳ chỉnh) cùng các đĩa gỗ tròn (cảm giác cầm thích hơn và to hơn tiền xu). Có lần, tôi tìm thấy một bộ các miếng gỗ dẹt sơn màu cắt hình những chú thỏ, cỡ chừng một inch vuông, và một bộ khác hình những củ cà rốt; tôi chưa biết cuối cùng mình sẽ làm gì với chúng, nhưng chắc chắn một ngày nào đó sẽ có một game được tạo ra từ chúng. [Craftparts](http://www.craftparts.com/) có bán các quân cờ gỗ hình người và các ô gạch vuông với nhiều kích cỡ khác nhau. Những loại thành phần chất lượng như thế này có thể chưa phù hợp ngay lập tức cho các bản mẫu giấy làm nhanh dùng tạm, nhưng chúng chắc chắn sẽ phát huy tác dụng khi dự án của bạn phát triển hoàn thiện hơn.

[83] ## Bản mẫu giấy đầu tiên của bạn

[84] Dưới đây là luật chơi của trò chơi trẻ em kinh điển *Battleship* (Bắn tàu):

[85] - Số người chơi: 2

[86] - Mục tiêu: đánh chìm toàn bộ năm con tàu trong hạm đội của đối thủ trước khi họ làm điều tương tự với bạn.

[87] - Thiết lập: Mỗi người chơi có một lưới ô vuông kích thước 10×10, với các hàng được đánh số từ 1 đến 10 và các cột được đánh chữ cái từ A đến J. Mỗi người chơi có năm con tàu: một tàu dài 2 ô, hai tàu mỗi chiếc dài 3 ô, một tàu dài 4 ô và một tàu dài 5 ô. Mỗi người chơi bí mật đặt các con tàu của mình lên lưới riêng, sao cho mỗi tàu nằm ngang hoặc dọc (không đặt chéo) và các tàu không chồng lên nhau. Chọn một người chơi đi trước.

[88] - Diễn biến lượt chơi: Vào lượt của mình, người chơi gọi to toạ độ của một ô duy nhất (chẳng hạn “B-5” hoặc “H-10”). Nếu ô được gọi không có tàu nào của đối thủ nằm trên đó, đối thủ nói “Trượt”. Nếu ô đó *có* tàu, đối thủ nói “Trúng”. Ngoài ra, nếu ô đó “trúng” *và* con tàu bị bắn trúng đã bị bắn trúng toàn bộ các phần của nó, con tàu đó được coi là “chìm” và đối thủ phải cho bạn biết con tàu nào vừa bị đánh chìm. Bất kể kết quả ra sao, sau khi hành động được giải quyết, lượt chơi chuyển sang cho đối thủ.

[89] - Phân định thắng thua: Khi một người chơi đánh chìm toàn bộ năm con tàu của hạm đội đối phương, người chơi đó giành chiến thắng.

[90] Thông thường, trò chơi này được bán trong các cửa hàng đồ chơi. Nó đi kèm một bàn cờ bằng nhựa và các chốt cắm bằng nhựa. Một số phiên bản điện tử xịn sò hơn thì cần dùng pin và có hiệu ứng âm thanh. Nhưng tôi cá là nếu bạn suy nghĩ một chút, bạn có thể làm bản mẫu cho game này trên giấy chỉ trong chưa đầy năm phút. Bạn sẽ làm việc đó bằng cách nào?

[91] Nếu bạn chưa đoán ra, tất cả những gì bạn phải làm là vẽ hai lưới 10×10 lên một tờ giấy cho mỗi người chơi trong hai người (một lưới để theo dõi hạm đội của bạn, và một lưới để theo dõi kết quả các phát bắn của bạn vào đối phương). Chỉ cần thế là đủ để chơi, và nó mang lại trải nghiệm gần như y hệt phiên bản “xịn”!

[92] Bây giờ, hãy thử làm bài tập tư duy này: phân tích *Battleship* một cách phản biện dưới góc độ một game. Những điểm yếu trong thiết kế của nó là gì? Bạn sẽ sửa đổi luật chơi của game này như thế nào để nó hay hơn? Nếu bạn đang học khoá này theo nhóm, hãy thảo luận điều này với các bạn cùng học. Sau đó, hãy cân nhắc: bạn sẽ sửa đổi bản mẫu giấy của mình ra sao để kiểm thử các luật chơi mới trong một buổi playtest xem chúng có hiệu quả không? Thông thường, việc này cực kỳ đơn giản. Dưới đây là một số ví dụ từ những lần tôi dạy khoá học này trên lớp:

[93] - Cho phép người chơi di chuyển tàu của mình nếu con tàu đó chưa từng bị bắn trúng. (Để sửa bản mẫu: chỉ cần cho phép người chơi tẩy đi và vẽ lại tàu của họ.)

[94] - Cho phép người chơi sử dụng “quét sóng âm” thay vì bắn một phát đạn trong lượt của mình: họ gọi tên một vùng vuông kích thước 3×3 bất kỳ trên bàn cờ, và đối thủ sẽ nói ra số lượng ô trong vùng đó (từ 0 đến 9) đang có tàu chiếm đóng. (Không cần sửa đổi bản mẫu, chỉ cần chơi với luật mới này.)

[95] - Cho phép người chơi được đi thêm một lượt nữa ngay lập tức nếu họ bắn “trúng”. (Một lần nữa, không cần sửa đổi bản mẫu, chỉ cần chơi với luật mới này.)

[96] - Sử dụng các con tàu có hình dạng khác nhau: thay vì đường thẳng, hãy dùng tàu hình chữ T hoặc hình vuông, giống như các khối gạch trong *Tetris*. (Để sửa bản mẫu, chỉ cần vẽ các con tàu theo hình dạng khác.)

[97] - Cấp cho mỗi người chơi một quả bom diện rộng bắn trúng mọi thứ trong toàn bộ vùng vuông 3×3. Họ có thể dùng nó trong lượt của mình thay vì bắn một phát thông thường, nhưng mỗi người chơi chỉ được dùng một lần mỗi ván. (Một lần nữa, chỉ cần chơi với luật đã sửa đổi.)

[98] - Rút ngắn thời lượng ván đấu bằng cách chơi trên lưới 6×6 thay vì 10×10. (Chỉ cần vẽ lại lưới khác trên giấy.)

[99] Như bạn thấy đấy, việc sửa đổi luật chơi trên một bản mẫu giấy diễn ra rất nhanh chóng và dễ dàng, và bạn có thể trải qua nhiều vòng lặp chỉ trong một khoảng thời gian ngắn. Đừng sợ rằng ý tưởng của bạn sẽ “dở tệ”! *Tất nhiên* là nó sẽ dở tệ rồi. Ngay cả những nhà thiết kế dày dạn kinh nghiệm cũng tạo ra những game “dở tệ” ở lần lặp đầu tiên của họ. Nhưng bạn sẽ không bao giờ biến nó thành một game hay được trừ khi bạn bắt đầu từ đâu đó. Một bản mẫu giấy rất thường là điểm khởi đầu lý tưởng.

[100] ## Làm bản mẫu cho các hệ thống thời gian thực

[101] Đối với một game theo lượt như *Battleship*, một bản mẫu phi kỹ thuật số khá dễ để lắp ghép. Vậy nếu bạn muốn làm bản mẫu cho một video game Bắn súng góc nhìn thứ nhất (FPS) như *Halo* thì sao? Có cách nào *khả thi* để làm điều đó trên giấy không, khi mà phần lớn nội dung game là chạy loanh quanh và bắn súng trong thời gian thực? Câu trả lời là có, hoàn toàn được. Dưới đây là một vài gợi ý:

[102] - Một “lượt” của board game tương đương với một khoảng thời gian nhất định (chẳng hạn 3 giây) của lối chơi thời gian thực.

[103] - Đối với các cơ chế “phản xạ nhanh” như né đòn và độ chính xác vốn đòi hỏi căn thời gian chuẩn xác, người chơi sẽ thành công hoặc thất bại ở những hành động này dựa trên độ khó của chúng và kỹ năng của người chơi. Điều này có thể được mô hình hoá bằng một lần đổ xúc xắc ngẫu nhiên. Lưu ý rằng mặc dù hệ thống của video game hoàn toàn không ngẫu nhiên chút nào, nhưng xét từ góc nhìn của *đối thủ* thì nó cũng chẳng khác gì ngẫu nhiên: nếu tôi bắn vào bạn và bạn né được hay không né được, tôi hoàn toàn không kiểm soát được điều đó.

[104] - Nhiều game thời gian thực diễn ra trên một bản đồ 3D mở không được chia thành các “ô”. Điều này không ngăn cản bạn tạo ra một bàn cờ có chia ô.

[105] Ví dụ, hãy xem xét bộ luật chơi sau:

[106] - Số người chơi: 2 đến 6, đấu tự do (free-for-all)

[107] - Mục tiêu: bắn hạ đối thủ của bạn

[108] - Thiết lập: Người chơi bắt đầu tại các vị trí xuất phát được chỉ định trên bàn cờ. Bàn cờ được chia thành các ô lục giác (“hex”). Mỗi người chơi quay mặt về một trong sáu hướng từ ô của mình nhìn sang một ô lục giác lân cận. Mỗi người chơi cầm một bộ gồm các lá bài sau: Di chuyển, Xoay người, Di chuyển/Xoay người, Bắn.

[109] - Diễn biến lượt chơi: Mỗi lượt, tất cả người chơi chọn một lá bài của mình và đặt úp xuống bàn. Các lá bài được lật ngửa cùng lúc. Đầu tiên, bất kỳ người chơi nào chọn lá Di chuyển được phép đi tối đa 2 ô theo bất kỳ hướng nào, nhưng họ không được xoay người và phải tiếp tục hướng mặt về cùng hướng lúc bắt đầu lượt. Tiếp theo, bất kỳ người chơi nào chọn lá Di chuyển/Xoay người có thể di chuyển tối đa 1 ô và đồng thời đổi hướng mặt sang một ô lục giác liền kề (60 độ) theo chiều kim đồng hồ hoặc ngược chiều kim đồng hồ. Tiếp theo, bất kỳ người chơi nào chọn lá Xoay người có thể đổi hướng mặt sang bất kỳ hướng nào họ muốn. Cuối cùng, bất kỳ người chơi nào chọn lá Bắn sẽ ngay lập tức bắn trúng và tiêu diệt bất kỳ đối thủ nào mà họ có thể nhìn thấy. Bất kỳ người chơi nào bị tiêu diệt sẽ bị loại khỏi ván đấu. Sau lượt chơi, người chơi thu lại lá bài mình vừa đánh. Họ có thể đánh lại lá bài này hoặc một lá khác ở lượt tiếp theo.

[110] - Phân định thắng thua: Khi chỉ còn lại một người chơi sống sót, người chơi đó chiến thắng. Nếu hai hoặc nhiều người chơi bắn và tiêu diệt lẫn nhau đồng thời trong cùng một lượt, ván đấu hoà.

[111] Sau đó bạn chỉ cần vẽ nhanh một bản đồ lục giác, có thể tô đen vài ô lục giác để đại diện cho vật cản mà người chơi không thể đi xuyên qua hay bắn xuyên qua, rồi chơi. Hãy chơi thử xem!

[112] Và nếu bạn chơi thử thật, bạn sẽ nhận ra ngay lập tức rằng game này cần phải lặp lại để chỉnh sửa thêm. Ví dụ, tôi chưa định nghĩa thế nào là người chơi “có thể nhìn thấy”, nên từ bộ luật trên không có cách nào phân định được một phát bắn có trúng hay không. Bạn sẽ phải tự định nghĩa điều này một cách rõ ràng hơn (có thể nghĩa là nằm trên một đường thẳng, hoặc có thể trong một tầm bắn nhất định, hoặc có thể là quy tắc khác). Bạn cũng có thể nhận thấy game chưa có nhiều chiều sâu; chưa có hồi sinh, vật phẩm tăng sức mạnh (power-ups), đạn dược, túi cứu thương, vũ khí đặc biệt, hay bất cứ thứ gì khác. Game cũng chưa hỗ trợ ngay các chế độ chơi phổ biến như Cướp cờ (Capture-the-Flag) hay Chiếm đồi (King-of-the-Hill). Tuy nhiên, tất cả những thứ này đều có thể được thêm vào chỉ trong vài phút.

[113] Loại bản mẫu này sẽ hữu ích cho việc gì? Bạn có thể dùng nó để playtest một bố cục màn chơi (level layout) dự kiến, trước khi dựng nó trong các công cụ chỉnh sửa màn chơi của game. Nếu bạn thêm quái vật địch và chơi theo đội hợp tác (co-op), đồng thời thêm đạn dược và máu giới hạn làm cơ chế mới, bạn có thể cân bằng số lượng quái vật so với lượng đạn và máu trong một màn chơi để có được một bản nháp đầu tiên khá ổn cho màn chơi mang lại mức độ thử thách mong muốn. Nếu bạn thêm các loại vũ khí khác nhau với tầm bắn, sát thương và độ chính xác khác nhau, bạn có thể hình dung khá rõ xem vũ khí nào sẽ mạnh nhất trên một bản đồ nhất định. Bạn vẫn sẽ cần xem xét lại những thứ này nếu chuyển nó thành một game kỹ thuật số, bởi mọi thứ không chuyển đổi hoàn hảo 100% từ chất liệu này sang chất liệu khác… nhưng bạn sẽ có một điểm xuất phát tốt hơn, và hiểu rõ hơn về các cơ chế của game cũng như cách chúng có khả năng tương tác với nhau.

[114] Và biết đâu ngay cả khi phiên bản game kỹ thuật số thất bại, ít nhất bạn vẫn có một game trên bàn nhỏ nhắn vui nhộn để chơi cùng bạn bè.

[115] Tôi hy vọng ví dụ này đủ để cho bạn thấy rằng hầu hết các video game đều có thể làm bản mẫu trên giấy cho ít nhất là *một số* yếu tố của chúng. Và lẽ tự nhiên, những game *vốn dĩ được định hướng* phát hành dưới dạng phi kỹ thuật số cũng có thể làm bản mẫu theo cách đó. Ngay cả một số hệ thống từ các game nhập vai trên bàn (tabletop RPG) và nhập vai thực tế (LARP) cũng có thể làm bản mẫu theo cách này ở những giai đoạn đầu.

[116] ## Đôi lời ngắn gọn về các loại lưới ô

[117] Có nhiều cách để làm một bàn cờ, nhưng đây là ba cách phổ biến giúp bạn bắt đầu:

[118] - Chia thành lưới ô vuông. Lưới ô vuông rất dễ điều hướng và quen thuộc với hầu hết người chơi, vì vậy chúng sẽ không làm người chơi phổ thông thấy e ngại như một số phương pháp khác. Đối với những bàn cờ có nhiều vật cản và thử thách di chuyển, lưới ô vuông là lựa chọn lý tưởng vì rất dễ chặn một lối đi: chỉ một ô vuông không thể đi qua cũng buộc bạn phải đi vòng một quãng khá xa để sang được phía bên kia. Nhược điểm của ô vuông là bạn chắc chắn sẽ đụng phải vấn đề về di chuyển đường chéo: đi chéo một ô thì tính là một bước hay hai bước? Tính một bước thì cảm giác quá nhanh; tính hai bước thì cảm giác quá chậm. (Giá trị thực tế là căn bậc hai của 2, tức khoảng 1,4 ô… nhưng nếu bạn đang dùng các giá trị số nguyên thì rõ ràng con số này không dùng được.)

[119] - Chia thành lưới ô lục giác (hex). Ô lục giác có một số tính chất toán học rất đẹp, ở chỗ một vật thể cách xa 3 ô lục giác thì *luôn luôn* cách đúng chừng đó ô, bất kể bạn đi theo con đường nào trong số nhiều lối đi; điều này giải quyết được bài toán “di chuyển theo đường chéo nhanh cỡ nào” của lưới ô vuông. Ở mặt trái, bàn cờ lục giác giúp việc đi vòng qua vật cản dễ dàng hơn nhiều, nên sự di chuyển ít bị gò bó hơn hẳn. Điều này có thể là điều bạn mong muốn hoặc không, tuỳ thuộc vào bản chất game của bạn. Ngoài ra, ô lục giác trông khá “mọt sách” (geeky) và có khả năng làm nản lòng những người chơi chưa có nhiều kinh nghiệm với phong cách chơi này.

[120] - Không gian mở, không chia ô bàn cờ. Thay vào đó hãy dùng thước dây, và di chuyển quân cờ của bạn theo một số inch (hoặc centimet, hay đơn vị gì tuỳ bạn) nhất định mỗi lượt. Cách này mang lại sự di chuyển mượt mà và chính xác nhất, mặc dù nó có nhiều nhược điểm giống như bản đồ lục giác, và cũng dễ gặp rủi ro khi ai đó vô tình đụng trúng bàn làm các quân cờ bị xô lệch khỏi vị trí ban đầu.

[121] ## Thêm tính năng so với việc giữ mọi thứ đơn giản

[122] Như đã đề cập trước đó, bản mẫu game Bắn súng góc nhìn thứ nhất của chúng ta đang rất khao khát có thêm các tính năng phụ trợ, như máu và đạn dược. Tại sao không bắt đầu với toàn bộ các hệ thống phụ trợ này đã được đưa vào sẵn, thay vì chỉ bắt đầu với hệ thống cốt lõi đơn giản? Có một vài lý do để bắt đầu với một bộ luật chơi cốt lõi đơn giản rồi sau đó thêm từng luật một, thay vì cố gắng thiết kế toàn bộ game trong một lần dồn sức duy nhất:

[123] - Nếu các luật chơi cốt lõi, cơ bản không hoạt động tốt, thì việc đắp thêm các luật phụ lên trên nhìn chung sẽ không làm cho nó hoạt động được. Hãy làm cho phần cơ bản chạy mượt trước, *trước khi* bạn bắt đầu thêm vào sự phức tạp.

[124] - Thực tế là nếu bạn xây dựng thêm các luật phụ trên một nền móng bất ổn, những vấn đề thực sự nằm bên dưới trong thiết kế của bạn có thể bị che khuất! Một thứ gì đó có thể *có vẻ* sai sai, nhưng nếu có quá nhiều hệ thống, tài nguyên và vật thể game, sẽ rất khó để phân định xem bạn đang gặp vấn đề với các cơ chế cốt lõi, hay sự cân bằng của một tài nguyên cụ thể, hay thiết kế của bản đồ, hay một thứ gì khác.

[125] Ở giai đoạn đầu của quy trình thiết kế, nhìn chung tốt hơn hết là giữ mọi thứ càng đơn giản càng tốt. Với mỗi luật chơi, cơ chế, vật thể hoặc tài nguyên mà bạn muốn đưa vào, hãy tự hỏi bản thân: thứ này có *thực sự* cần thiết *ngay lúc này* không? Ở thời điểm này, hãy để sự lười biếng của bạn lấn át sự sáng tạo. Việc thêm một thứ gì đó vào thiết kế dễ hơn nhiều so với việc lược bỏ nó đi, vì vậy hãy chỉ thêm mức tối thiểu có thể để có được một game vận hành trơn tru và chơi được.

[126] Nếu bạn gặp khó khăn với việc này, hãy thử viết ra một danh sách tất cả các ý tưởng bạn có mà bạn muốn đưa vào game, sau đó gạch bỏ càng nhiều càng tốt. Tự hỏi xem những mục nào còn sót lại trên danh sách của bạn có đủ tạo thành một game hoàn chỉnh, chơi được hay không. Nếu có, hãy cố gắng gạch bỏ thêm nữa, cho đến khi bạn hoàn toàn không thể gạch thêm được mục nào nữa thì thôi.

[127] Việc đưa ý tưởng của bạn cho một nhà thiết kế khác xem qua — người không có sự gắn bó cá nhân và tình cảm với đứa con tinh thần cưng của bạn — cũng có thể giúp ích. Hãy mời họ thẳng tay quyết định xem luật chơi nào của bạn có thể vứt bỏ. Trong khuôn khổ khoá học này, bạn có thể đề nghị trao đổi với bất kỳ bạn học nào ở gần khu vực của bạn: bạn xem giúp bản mẫu của tôi, tôi sẽ xem giúp bản mẫu của bạn!

[128] ## Tiến về phía trước

[129] Một khi bạn đã có lối chơi cốt lõi, và nó *hoạt động hiệu quả*, lúc đó bạn mới có thể thêm các tính năng mới. Cám dỗ tại thời điểm này là đưa vào tất cả mọi thứ bạn từng nghĩ ra ban đầu. Hãy cưỡng lại cám dỗ này. Thay vào đó, hãy thêm *một* tính năng mới, và playtest lại cho đến khi tính năng mới đó hoạt động ổn, hoặc bạn quyết định rằng nó không hiệu quả và cần phải bị loại bỏ.

[130] Tại sao không thêm tất cả mọi thứ cùng một lúc? Bởi vì mỗi thứ mới bạn thêm vào đều có thể kéo theo một vài vấn đề. Nếu bạn chỉ thêm một luật chơi mới và một hệ thống trọng yếu của game bị hỏng khi playtest, bạn biết *chính xác* vấn đề nằm ở đâu, vì bạn chỉ mới thay đổi đúng một thứ. Nếu bạn thêm mười luật mới và có thứ gì đó bị hỏng, sẽ khó hơn nhiều để cô lập xem luật nào (hoặc sự kết hợp của các luật nào) đã gây ra vấn đề. Nhân tiện, phần này khá giống với lập trình: nếu bạn viết mã theo từng đoạn nhỏ rồi kiểm thử đơn vị (unit test), việc tìm lỗi sẽ dễ hơn nhiều so với việc viết mười nghìn dòng mã giữa các lần kiểm thử.

[131] Đúng vậy, việc này rất tẻ nhạt và tốn công. Bạn phải playtest, rồi sửa một luật, rồi lại playtest, rồi sửa một luật khác, và cứ lặp đi lặp lại việc này hàng chục (thậm chí hàng trăm) lần. Vài buổi playtest đầu tiên thì vui đấy, nhưng bạn sẽ nhanh chóng phát ngán với toàn bộ công việc này. Đây là một phần của quy trình thiết kế. Đôi khi, thiết kế game là một công việc vất vả và không hề vui vẻ chút nào. Đây là điều bạn cần chấp nhận nếu có khát vọng trở thành một nhà thiết kế chuyên nghiệp. Chỉ cần nhớ rằng mục đích của việc này là tạo ra một game *thực sự* vui, và nếu nó chưa đạt đến mức đó, thì chính điều ấy phải là động lực để bạn thay đổi một thứ gì đó và playtest lại cho đến khi đạt được mục tiêu của mình.

[132] Khi làm một game thực thụ, bước tiếp theo sau bản mẫu vật lý (một khi bạn đã hài lòng với nó) là **viết tài liệu thiết kế** cho nó. Những tài liệu này không nhất thiết phải là những cuốn Kinh Thánh Thiết Kế Game (Game Design Bible) dày 500 trang. Chúng có thể chỉ là những bộ luật chơi nhỏ gọn cùng các ghi chú thiết kế và playtest mà bạn đã tích luỹ được trong suốt quá trình lặp, nhưng được định dạng thành một văn bản dễ đọc và dễ hiểu đối với một người chưa từng thấy dự án này bao giờ. Tài liệu này sẽ là nguồn tham khảo quý giá cho sau này, nếu lỡ bạn quên mất mình đang làm gì. Đôi khi bạn phải gác một ý tưởng sang một bên vài tháng rồi mới quay lại với nó sau, và tôi đảm bảo bạn sẽ quên sạch mọi chi tiết mà trước kia vốn dĩ tự nhiên như hơi thở đối với bạn hồi bạn còn đang loay hoay chỉnh sửa luật chơi ở giai đoạn đầu.

[133] ## Bài đọc

[134] Có một số bài đọc bổ sung trong tuần này:

[135] - *Challenges for Game Designers*, Chương 4. Chương này trình bày chi tiết quy trình làm bản mẫu trên giấy cho một video game. Ngay cả khi mối quan tâm của bạn là thiết kế board game, hãy lưu ý rằng rất nhiều board game thành công về mặt thương mại đều bắt nguồn từ thế giới video game (ví dụ, có các phiên bản board game của *DOOM*, *Warcraft 3*, *Civilization*, *Age of Empires*, và *World of Warcraft*, cùng nhiều game khác). Một số trong đó thậm chí còn rất đáng chơi.

[136] - *[Don’t Be a Vidiot](http://www.costik.com/vidiot.html)*, của Greg Costikyan. Nếu bạn muốn trở thành một nhà thiết kế video game, bài viết này vừa cung cấp động lực để nghiên cứu board game, vừa là điểm khởi đầu giới thiệu những thể loại game ngoài kia vượt ra ngoài phạm vi của *Monopoly* và *RISK*.

[137] ## Bài chơi về nhà

[138] Làm Thử thách 4-1 trong giáo trình. Không nhất thiết phải là một game của Activision/Blizzard. Không được chọn một game đã có sẵn phiên bản chuyển thể board game bán thương mại trên thị trường. (Hãy kiểm tra trên [BoardGameGeek](http://www.boardgamegeek.com/) nếu bạn không chắc chắn.)

[139] Thiết kế một phiên bản chuyển thể board game của bất kỳ video game nào. Đăng toàn bộ bộ luật chơi hoàn chỉnh của bạn lên diễn đàn. Bao gồm danh sách tất cả các thành phần cần thiết để chơi. Game này phải chơi được ngay mà người chơi không phải tự thiết kế thêm bất cứ thứ gì!

![Vòng tròn xanh lá: mức dễ](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/greencircle.gif)

[140] Như trên, và sau khi hoàn thành thiết kế, hãy làm một bản mẫu chơi được cho các hệ thống cốt lõi trong vòng dưới một giờ đồng hồ. Trên diễn đàn, hãy liệt kê đầy đủ danh sách các vật liệu đã sử dụng.

![Ô vuông xanh dương: mức vừa](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/bluesquare.gif)

[141] Như trên, và video game được chọn phải là bản chuyển thể từ một game trên hệ máy Atari 2600. Và hãy làm cho nó vui hơn cả bản gốc!

![Kim cương đen: mức khó](https://gamedesignconcepts.wordpress.com/wp-content/uploads/2009/07/blackdiamond.gif)

[142] Lần này tôi yêu cầu các bạn hãy **làm đúng mức kinh nghiệm của mình**. Ví dụ, nếu bạn chưa có kinh nghiệm thiết kế game nào trước khoá học này, hãy làm thử thách cơ bản, ngay cả khi bạn đủ khả năng làm các mức khác, và đăng bài vào mục diễn đàn Vòng Tròn Xanh. Bạn hoàn toàn có thể tự mình chinh phục các ràng buộc nâng cao hơn ở nhà, nhưng tôi muốn thử làm theo cách này để xem liệu bạn có nhận được phản hồi chất lượng hơn từ các bạn cùng trình độ hay không. Cảm ơn sự hợp tác của các bạn.

[143] Hãy đăng bài [trên Diễn đàn](http://gamedesignconcepts.aceboard.com/) trước thứ Hai tuần tới. Sau đó, giống như lần trước, hãy tìm ít nhất hai người bạn cùng mức độ khó, và (nếu bạn làm mức Vuông Xanh hoặc Kim Cương Đen) ba người ở mức độ khó thấp hơn liền kề, để đưa ra những phản hồi mang tính xây dựng.

[144] ## Thử thách nhỏ

[145] Đây là một việc nhanh gọn khác bạn có thể thử nếu đã hoàn thành hết tất cả các phần trên. Hãy đề xuất một thay đổi luật chơi cho *Battleship* giúp nó hay hơn bản gốc, và tìm cách diễn đạt nó trong vòng dưới 135 ký tự. Đăng lên Twitter kèm thẻ #GDCU. Bạn có hạn đến thứ Hai. Mỗi người tham gia chỉ gửi một thay đổi luật chơi thôi nhé!

[146] ## Tài nguyên bổ sung

[147] Dù không phải là bài đọc bắt buộc, tôi vẫn gợi ý hai bài viết này vì sự liên quan của chúng đến chủ đề hôm nay:

[148] - Nhà thiết kế kỳ cựu Raph Koster chia sẻ [danh sách các mảnh ghép game](http://www.raphkoster.com/2005/11/01/how-to-prototype-a-game-in-under-7-days/) của riêng ông vốn hoạt động rất hiệu quả cho việc làm bản mẫu.

[149] - Một [bài viết về làm bản mẫu trên giấy](http://www.gamasutra.com/features/20060508/henderson_01.shtml), được viết hướng tới đối tượng độc giả là các nhà phát triển video game.
