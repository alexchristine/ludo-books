# Level 6: Game và nghệ thuật

Nguyên tác: *Game Design Concepts*, Level 6: Games and Art, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/16/level-6-games-and-art/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.

[1] Đến đây, tôi muốn rẽ ngang một chút để bàn về cả cái chuyện “game có thể là nghệ thuật hay không?”. Nghe có vẻ hơi lạ khi chen chủ đề này vào giữa một loạt nguyên lý thiết kế nặng đô. Đây cũng là một trong những cuộc tranh cãi cũ rích đã kéo dài nhiều năm nay rồi, vậy việc gì phải tốn thời gian nhai đi nhai lại lối mòn? Tôi có vài lý do để đưa nội dung này vào giáo trình, và bạn cứ tự nhiên tranh luận về mặt được và mất của việc đưa nó vào khoá học này.

[2] Lý do đầu tiên cho chủ đề này là trong vài tuần tới, chúng ta sẽ nói về toàn bộ khái niệm “vui” và cách làm cho game trở nên thú vị hơn. Với phần lớn các nhà thiết kế game đang hành nghề, đây là mệnh lệnh tối thượng của họ: Cầm Lấy Cái Game Này Và Làm Cho Nó Vui. Trước khi đi sâu vào con đường đó, tôi muốn làm rõ rằng vui không phải là mục đích *duy nhất* của thiết kế game, và thực tế là một số game có thể đạt được thành công mang tính bước ngoặt về mặt mục tiêu thiết kế ngay cả khi chúng không đặc biệt “vui” theo cái cách mà hầu hết các game khác mang lại.

[3] Thứ hai, vì đây là cuộc tranh luận *đã* diễn ra từ lâu đời, tôi muốn những người mới nhập cuộc có được nền tảng cơ bản về cuộc tranh luận này. Đây là một trong những chủ đề chắc chắn sẽ thỉnh thoảng nảy ra trong các cuộc trò chuyện giữa giới thiết kế, và tôi muốn những người mới trong số các bạn sẵn sàng bước vào cuộc thảo luận đó. Còn với những ai đã quá quen thuộc với vấn đề này rồi, tôi hy vọng sẽ nâng tầm cuộc chơi để tất cả chúng ta có thể tiếp tục những cuộc thảo luận này ở một tầng diễn ngôn cao hơn.

[4] Thứ ba, cái gọi là “art game” – tức là những game được làm ra chủ yếu nhằm mục đích biểu đạt nghệ thuật (đối lập với giải trí) – đang đạt tới ngưỡng bùng phát. Hiện nay có rất nhiều người cực kỳ tài năng đang làm những điều rất thú vị trong không gian này. Rất nhiều art game rất đơn giản và có quy mô nhỏ, do một người duy nhất làm ra trong một khoảng thời gian tương đối ngắn. Vẫn còn rất nhiều hướng đi tiềm năng chưa được khai phá. Điều này biến art game thành một cơ hội tuyệt vời cho những ai đang tìm cách khẳng định tên tuổi của mình với tư cách nhà thiết kế game.

[5] Và cuối cùng, tôi biết vừa đủ về lịch sử nghệ thuật và phê bình nghệ thuật để tự rước hoạ vào thân. Do đó, ở một mức độ nào đó, tôi bị thôi thúc phải nói về một lĩnh vực mà cá nhân mình quan tâm… dù tôi thừa nhận rằng chắc chắn đến một lúc nào đó nó sẽ kéo rắc rối về phía tôi.

[6] ## Thông báo khoá học

[7] Với những ai để ý kỹ, gần đây tôi đã đổi tên người dùng Twitter từ @ai864 sang @IanSchreiber, sau lời thúc giục từ đồng tác giả Brenda Brathwaite (@bbrathwaite). Lý thuyết đằng sau chuyện này là tên thật của tôi sẽ dễ nhớ hơn… miễn là mọi người học được cách đánh vần cho đúng. Những bạn nào thường xuyên tweet về khoá học này thì nhớ lưu ý nhé.

[8] ## Kết quả thử thách nhỏ

[9] Dưới đây là một vài câu trả lời chọn lọc cho thử thách nhỏ kỳ trước (xác định một môn thể thao vận động có vòng phản hồi, và đề xuất một thay đổi luật chơi để loại bỏ nó):

[10] - Bi-a 8 bóng (bi-a lỗ): Vòng phản hồi âm là bạn càng đánh rơi nhiều bi của mình xuống lỗ thì bạn càng có ít mục tiêu hợp lệ hơn. Thay đổi luật chơi: các bi đã rơi xuống lỗ được đặt lại lên bàn, ai đánh rơi đủ bảy bi bất kỳ của mình trước thì được quyền đánh bi số 8 để giành chiến thắng. Một cách đổi luật chơi khác: sau khi đánh trượt không đưa được bi vào lỗ, đối thủ tự động được cộng một điểm.

[11] - Võ thuật, quyền anh và các môn tương tự: Vòng phản hồi dương là bạn càng gây thương tích cho đối thủ nhiều thì họ càng ít có khả năng phản đòn. Thay đổi luật chơi: nghỉ một ngày giữa các hiệp. (Có lẽ hơi phi thực tế, mặc dù cách này chắc chắn sẽ giảm thiểu chấn thương nghiêm trọng.)

[12] - Bóng đá, bóng rổ và hầu hết các môn thể thao đồng đội khác: Vòng phản hồi âm là sau khi ghi điểm, bóng được giao cho đội kia. Thay đổi luật chơi: sau khi ghi điểm, dùng hình thức “tung bóng tranh chấp” (jump ball) hoặc tương đương để trao cho cả hai đội cơ hội ngang nhau trong việc giành lại bóng.

[13] - Bóng vồ (Croquet): Vòng phản hồi dương là bạn được thưởng thêm lượt đánh khi đưa bóng qua cổng. Thay đổi luật chơi: biến lượt đánh thưởng thành tuỳ chọn, ghi lại tổng số lượt đánh trong suốt ván, ai có tổng số lượt đánh thấp nhất sẽ thắng.

[14] - Hầu hết các môn thể thao chuyên nghiệp: Vòng phản hồi dương là một đội thắng nhiều sẽ kiếm được nhiều tiền hơn (từ người hâm mộ, tài trợ, v.v.), giúp họ mua được những cầu thủ giỏi hơn, khiến họ càng có nhiều khả năng tiếp tục chiến thắng hơn. Thay đổi luật chơi: không đưa ra. (Đây thực sự là một bài toán nan giải với một số môn thể thao chuyên nghiệp, bởi vì xem một trận đấu sẽ hào hứng hơn nhiều nếu bạn cảm thấy cả hai đội đều có cơ hội thắng. Trong thế giới thực, một số đề xuất để khắc phục tình trạng này bao gồm cơ chế tuyển quân (draft) và trần lương. Những môn thể thao không có biện pháp ngăn chặn vòng phản hồi này thường có xu hướng mất dần sức hút. Tôi đang nhìn *chính anh* đấy, Bóng chày Mỹ ạ.)

[15] - Đua xe đạp, đua ô tô và các môn tương tự: Vòng phản hồi âm là khả năng núp gió phía sau người dẫn trước, giúp bạn tiết kiệm sức lực để có thể vượt qua họ về sau. Thay đổi luật chơi: đua trong môi trường chân không. (Hài hước lắm, thánh thông minh ạ.)

[16] ## Bài đọc

[17] Nhờ phản hồi tích cực từ hôm thứ Hai, tôi sẽ tiếp tục đưa phần bài đọc lên đầu. Hãy đọc ngay những tài liệu này đi:

[18] - *Challenges for Game Designers*, Chương 17 (Games as Art)

[19] - *A Theory of Fun for Game Design*, Chương 12 (Taking Their Rightful Place), nếu bạn chọn mua cuốn sách này.

[20] - *Understanding Comics*, Chương 7 (The Six Steps), nếu bạn chọn mua cuốn sách này.

[21] ## Nghệ thuật là gì?

[22] *Understanding Comics*, như bạn có thể đã thấy, là một cuốn truyện tranh bàn về loại hình nghệ thuật truyện tranh. Nếu đã đọc Chương 7, bạn sẽ nhận ra ngay một loạt điểm tương đồng giữa nghệ thuật truyện tranh và thiết kế game… bên cạnh vấn đề về hình ảnh trước công chúng mà cả hai đều gặp phải là bị coi là “không nghiêm túc” và “chỉ dành cho trẻ con”.

[23] McCloud mở đầu bằng nỗ lực định nghĩa “nghệ thuật” là **bất cứ thứ gì được làm ra không nhằm mục đích sinh tồn hay duy trì nòi giống**. Hầu hết sinh viên tôi từng trò chuyện đều cho rằng đây là một định nghĩa quá rộng, nhưng tất nhiên ít ai đưa ra được định nghĩa nào khá hơn. Dù sao đi nữa, nếu bạn chấp nhận định nghĩa này, thì bước nhảy sang “game là nghệ thuật” chẳng có gì khó khăn – suy cho cùng, khi bạn đang tập trung cao độ để vượt qua màn chơi *Left 4 Dead* tiếp theo, hay cân nhắc nước đi kế tiếp trong một ván cờ vua, có lẽ bạn chẳng làm được gì nhiều để phục vụ cho việc sinh tồn hay duy trì nòi giống ngoài đời thực (trừ phi bạn chơi cờ vua theo một cách khiêu gợi độc nhất vô nhị nào đó, mà trong trường hợp ấy thì tôi thực sự không cần phải nghe kể đâu).

[24] Tôi từng nghe định nghĩa nghệ thuật là thứ mang tính **giao tiếp** và **chuyển hoá**. Định nghĩa này cũng quá rộng, nhưng cũng bao hàm rõ ràng cả game.

[25] Dictionary.com định nghĩa nghệ thuật là **phẩm chất, sự tạo tác, sự biểu đạt, hoặc địa hạt, tuân theo các nguyên lý thẩm mỹ, của những gì đẹp đẽ, lôi cuốn, hoặc mang ý nghĩa vượt lên trên mức thông thường**. Theo định nghĩa đó, một game có nhiều “phần nhìn mãn nhãn”, *hoặc* một game vượt ra ngoài khuôn khổ “chỉ là một trò chơi” vì bất kỳ lý do gì, đều có thể được coi là nghệ thuật.

[26] Wikipedia định nghĩa nghệ thuật là **quá trình hoặc sản phẩm của việc sắp đặt có chủ đích các yếu tố theo cách tác động đến giác quan hoặc cảm xúc**. Game có các yếu tố hình thức có thể được thiết kế một cách có chủ đích. Game có thể tác động đến giác quan, hiển nhiên rồi, ít nhất là thông qua các đặc tính thị giác của chúng. Game cũng có thể tác động đến cảm xúc – hai ví dụ thường được trích dẫn từ thế giới video game là cái chết của Floyd trong *Planetfall* và cái chết của Aerith trong *Final Fantasy VII*, mặc dù hãy để ý xem một số người có thể dâng trào cảm xúc đến mức nào ngay cả khi xem một trận thể thao trên truyền hình, hay bao nhiêu tình bạn và mối quan hệ tình cảm đã tan vỡ chỉ vì một ván *Diplomacy*.

[27] Ý định của tôi không phải là định nghĩa thuật ngữ *nghệ thuật*; việc đó cũng khó khăn và vô ích chẳng kém gì công cuộc đi tìm định nghĩa cho từ *game*. Thay vào đó, luận điểm của tôi là bất kể bạn tìm thấy định nghĩa nào về “nghệ thuật”, việc đưa game vào phạm vi của định nghĩa đó dường như chẳng hề khó khăn chút nào.

[28] ## Vậy thì vấn đề nằm ở đâu?

[29] Nếu game khớp với bất kỳ định nghĩa hợp lý nào về “nghệ thuật” mà chúng ta có thể nghĩ ra, hẳn bạn sẽ tự hỏi tại sao chuyện này lại thành một cuộc tranh cãi. Tại sao lại có những tuyên bố, dù thực tế hay tưởng tượng, rằng “game không thể là nghệ thuật”?

[30] Ở đây, sẽ rất hữu ích nếu ta phân biệt giữa “nghệ thuật” thông thường với thứ “mỹ thuật” hay “nghệ thuật hàn lâm/đỉnh cao” mang tính bác học hơn – loại nghệ thuật vượt thời gian nắm bắt và truyền tải tinh hoa trải nghiệm của con người. Shakespeare. Da Vinci. Monet. Đại loại thế. Vậy thì, lập luận có lẽ không phải là game không phải “nghệ thuật” theo nghĩa chúng có thể được chế tác một cách có mục đích và chủ ý, mà đúng hơn là game không thể chạm tới vị thế của “nghệ thuật đỉnh cao” do một đặc tính cố hữu nào đó của chính phương tiện này.

[31] Tôi sẽ không nói nhiều về điều này vì phần lớn đã được đề cập trong bài tiểu luận *On Authorship in Games* của Clint Hocking, bài viết mà anh ấy đã hào phóng cho phép in lại trong giáo trình *Challenges*.

[32] Dù sao đi nữa, nếu bạn để ý thấy một mạch chủ đề xuyên suốt các bài đọc, bạn có thể thấy lập trường cá nhân của tôi trong vấn đề này. Có thể chúng ta chưa có một phiên bản game tương đương với *Mona Lisa* hay *Citizen Kane*, nhưng điều đó chỉ đồng nghĩa với một cơ hội. Vậy nên, hãy gác chuyện này qua một bên. Hãy tạm giả định rằng game *có thể* là một phương tiện hợp lệ để biểu đạt nghệ thuật, và bắt đầu bàn về việc làm *thế nào* để thực hiện điều đó.

[33] ## Sáu bước

[34] Tôi muốn nêu hai điểm chính liên quan đến bài đọc trong *Understanding Comics*. Điểm thứ nhất là định nghĩa về nghệ thuật của McCloud ở trên. Điểm thứ hai là sáu tầng của nghệ thuật:

[35] - Ý tưởng/Mục đích. Thông điệp cần được biểu đạt là gì, hạt giống của một ý tưởng cho câu chuyện buộc phải được kể ra là gì? Tại sao bạn lại tạo ra một tác phẩm nghệ thuật ngay từ đầu?

[36] - Hình thức. Bạn sẽ sử dụng phương tiện nghệ thuật nào để biểu đạt thông điệp của mình? Sơn dầu? Điêu khắc? Múa đương đại? Truyện tranh? Game?

[37] - Ngôn ngữ biểu đạt (Idiom). Thứ mà McCloud gọi là *idiom* thường được gọi phổ biến hơn là *thể loại* (genre) khi nhắc đến game. Bắn súng góc nhìn thứ nhất, chiến thuật thời gian thực, mô phỏng phương tiện, MMORPG, v.v. (hoặc đối với board game: game quản lý tài nguyên, game tung xúc xắc di chuyển theo ô, game đố vui, game xúc xắc, game xếp gạch/thẻ, game cờ bạc…).

[38] - Cấu trúc. Trong truyện kể, đây là đường dây cốt truyện cơ bản, các nhân vật và những viên gạch nền tảng khác. Trong game, chúng ta có thể gọi đây là “cơ chế cốt lõi” của game. Đâu là những thành phần cấu trúc tạo nên phần lõi cho trải nghiệm của người dùng/người xem/người chơi?

[39] - Kỹ nghệ. Trong truyện tranh, điều này bao gồm việc một câu chuyện được kể hay đến mức nào. Với game, đó là khả năng làm cho luật chơi và trải nghiệm chơi của bạn trở nên mạch lạc và tự nhiên, sao cho người chơi không phải vật lộn với luật chơi mà thay vào đó là tận hưởng cuộc chơi.

[40] - Bề mặt. Đây là lớp trải nghiệm bên ngoài: màu sắc, âm thanh, hình ảnh, vẻ đẹp, sự chăm chút cho những chi tiết được cảm nhận ngay lập tức. Là phần “mãn nhãn” của tác phẩm.

[41] McCloud lưu ý rằng một độc giả truyện tranh điển hình sẽ trải nghiệm tác phẩm từ bề mặt đi vào trong. Đầu tiên bạn thấy phần bề mặt; sau đó, nhìn sâu hơn, bạn thưởng thức câu chuyện. Nhìn sâu hơn nữa, bạn có thể thấy những ý tưởng đằng sau câu chuyện, và có lẽ sẽ trân trọng một hoạ sĩ mang tính đột phá ngay cả khi chất lượng nét vẽ của họ không được đẹp như bạn mong muốn. Nghiên cứu sâu hơn nữa, bạn có thể thấy sự phân chia giữa các thể loại và phong cách khác nhau, thậm chí hiểu được lý do tại sao một số yếu tố cốt truyện hoặc quy ước nhất định lại xuất hiện trong một thể loại. Nhìn sâu thẳm hơn nữa, cuối cùng bạn có thể đạt được sự thấu cảm đối với phương tiện truyện tranh, hiểu được những cách thức làm cho nó trở nên độc nhất vô nhị với tư cách một loại hình nghệ thuật; và bạn có thể nhìn thấy những ý tưởng đằng sau một tác phẩm, mục đích đằng sau thứ về bản chất là văn chương bất hủ.

[42] Bạn có thể nhận ra rằng tất cả những điều này cũng áp dụng cho game.

[43] McCloud cũng lưu ý rằng, mặc dù một tác phẩm được tiếp cận từ “ngoài vào trong”, nó vẫn được sáng tạo từ “trong ra ngoài” – người sáng tạo trước tiên phải chọn một ý tưởng và một hình thức, rồi chọn một ngôn ngữ biểu đạt bên trong hình thức đó, trước cả khi đặt bút xuống giấy. Những lựa chọn này có thể được đưa ra một cách có chủ đích hoặc bộc phát, cảm tính, nhưng chúng bắt buộc phải được quyết định *trước tiên*. Sau đó cấu trúc phải được định hình; tiếp theo các chi tiết được đắp nặn bằng kỹ nghệ; và cuối cùng phần bề mặt mới được tạo ra.

[44] Nghe quen không? Quen là phải. Phần lớn nội dung này chính là sự phát biểu lại của Khung lý thuyết MDA.

[45] Thực ra, tôi coi sáu bước của McCloud như một sự *mở rộng* của MDA. Cơ chế tương đương một cách tương đối với Cấu trúc của McCloud; động lực (dynamics) tương ứng với Kỹ nghệ; và thẩm mỹ giống với Bề mặt. Đó không phải là một sự song hành trực tiếp hoàn toàn, nhưng rất gần. Trong cả hai trường hợp, người tiêu dùng quan tâm đến phần bề mặt, trong khi người nghệ sĩ thực thụ hướng tới phần lõi bên trong của quá trình nghệ thuật.

[46] ## Hướng tới một quy trình nghệ thuật

[47] Nếu MDA đại diện cho ba tầng bên ngoài của một tác phẩm nghệ thuật, làm thế nào để chúng ta đại diện cho ba tầng bên trong? Để trả lời câu hỏi này, chúng ta lại quay về với mô hình của McCloud.

[48] McCloud tiến thêm một bước quan trọng lùi về phía sau so với LeBlanc *và cộng sự*. Ông chỉ ra rằng trong khi các tác phẩm được trải nghiệm từ ngoài vào trong và được sáng tạo từ trong ra ngoài, thì các nghệ sĩ và những người sáng tạo khác lại đi theo một quá trình học hỏi *từ ngoài vào trong*.

[49] Hãy nghĩ về điều đó xem. “Ý tưởng vĩ đại” đầu tiên của bạn cho một game là gì? Rất có thể nó liên quan đến các đặc điểm bề mặt của một game mà bạn thích. *“Nó sẽ giống hệt như Pac-Man kết hợp với Space Invaders. Chỉ có điều hay hơn!”* Nhiều người bắt đầu bằng cách “mod” một game họ thích, lấy lối chơi có sẵn và chỉ đơn giản là thay đổi một vài đặc điểm bề mặt – đổi ngoại hình nhân vật trong game, thay áo (reskin) cho mọi thứ để thay vì Lính Thuỷ Đánh Bộ Bắn Người Ngoài Hành Tinh Ngoài Vũ Trụ, game giờ trông giống như Các Pháp Sư Chiến Đấu Với Rồng Trên Núi. Vẫn cơ chế đó, vẫn động lực (dynamics) đó, chỉ khác bề mặt.

[50] Và rồi chuyện gì xảy ra? Có thể bạn đã chơi đủ nhiều game để nhìn thấu qua lớp bề mặt, để thấy rằng một số game có rồng, cầu lửa và pháp sư thì vui nhưng số khác lại không, và sự khác biệt không đến từ cốt truyện hay thể loại mà đến từ lối chơi. Và bạn bắt đầu nhìn ra các kiểu chơi khác nhau, cũng như kiểu nào vui và kiểu nào không. Với nhiều kinh nghiệm và nghiên cứu hơn, bạn có thể có được cảm nhận tốt về những loại cơ chế nào sẽ dẫn đến lối chơi lôi cuốn. Và có lẽ đó là tất cả những gì bạn muốn hoặc cần, để trở thành một nhà thiết kế có tên tuổi được biết đến qua việc làm ra những game vui thuộc các thể loại đã định hình.

[51] Nhưng nếu nhìn xa hơn điều đó một chút, bạn sẽ bắt đầu tự hỏi: các thể loại đến từ đâu? Ai quyết định rằng một tập hợp cơ chế cốt lõi nhất định có thể được sao chép từ game này sang game khác, kèm theo các biến thể, và tập hợp cơ chế đặc thù này sẽ tạo ra lối chơi hay? Các thể loại *mới* được tạo ra như thế nào? Liệu có một quy trình nào để làm điều chưa ai từng làm trước đây, tìm ra một tập hợp cơ chế lôi cuốn đầy bí ẩn chưa từng được khám phá không? Và bạn có thể trở nên nổi danh nhờ việc tạo ra một hoặc nhiều thể loại lối chơi mới. Bạn có thể trau chuốt những thể loại đó đi xa hết mức có thể hoặc không, nhưng bạn có thể tạo ra thứ mà người *khác* có thể tiếp nhận, những người làm việc ở tầng gần bề mặt hơn, để rồi họ có thể sử dụng ý tưởng cốt lõi của bạn và hoàn thiện chúng.

[52] Đó đã là tất cả những gì bạn có thể làm chưa? Có lẽ như vậy đã nhiều hơn những gì bất kỳ ai trong chúng ta dám mơ ước trong suốt cuộc đời mình. Ấy vậy mà, bạn vẫn có thể tự hỏi liệu còn điều gì hơn thế nữa không. Và có hai con đường để khám phá: Ý tưởng và Hình thức.

[53] Nếu khám phá hình thức, bạn có thể đẩy lùi các giới hạn của phương tiện. Game có khả năng làm được những gì? Liệu chúng có thể khơi gợi những cảm xúc nơi người chơi (ngoài cảm giác phấn khích tột độ và ảo tưởng sức mạnh) hay không? Những điều gì có thể được biểu đạt thông qua game tốt hơn bất kỳ phương tiện nghệ thuật nào khác? Làm thế nào bạn có thể sử dụng game theo những cách mà phương tiện này chưa từng được dùng trước đây – không chỉ là phong cách chơi mới, và không chỉ là những cách giải trí mới, mà như một công cụ để biểu đạt hoặc chuyển hoá bên trong người chơi? Bạn có thể thay đổi suy nghĩ của ai đó không? Bạn có thể thay đổi cuộc đời họ không? Bạn có thể chạm đến họ theo những cách mà một bức tranh hay bộ phim không thể làm được không? Bằng cách nào? Và rồi bạn tạo ra những tác phẩm thử nghiệm, có lẽ là những game rất nhỏ, nhằm khám phá một khía cạnh nào đó về những gì game với tư cách một phương tiện có thể và không thể làm. Những game này có thể không đặc biệt thú vị hay lôi cuốn đối với đại chúng, nhưng chúng sẽ mang lại rất nhiều ý tưởng cho những người khác đang làm việc trong cùng phương tiện, những người sau đó có thể sử dụng các thử nghiệm của bạn và biến tấu chúng để biểu đạt những ý tưởng giàu ý nghĩa của riêng họ.

[54] Nếu khám phá ý tưởng/mục đích, thay vào đó bạn có một thông điệp muốn truyền tải tới thế giới, và bạn đã chọn game làm phương thức biểu đạt ưa thích của mình. Ở đây, thử thách là giao tiếp trong một phương tiện mà người chơi, chứ không phải nhà thiết kế, mới là người nắm quyền kiểm soát trải nghiệm. Bạn phải vận dụng mọi thủ thuật mình biết để truyền tải ý nghĩa thông qua lối chơi. Bạn muốn biểu đạt những ý tưởng gì? Ý nghĩa sâu sắc nào tồn tại trong cuộc sống của bạn mà bạn muốn chia sẻ?

[55] ## Rất nhiều câu hỏi, ít câu trả lời…

[56] Đến lúc này, có lẽ bạn đang tự hỏi liệu tôi có câu trả lời nào về cách thực hiện những điều này không. Tôi không có, nhưng điều này là do bản chất của nghệ thuật.

[57] Khoá học này chủ yếu tập trung vào ba tầng bên ngoài của nghệ thuật thiết kế game: Cơ chế, Động lực (dynamics) và Thẩm mỹ (hoặc nếu bạn thích, là Cấu trúc, Kỹ nghệ và Bề mặt). Việc dạy bạn cách làm ra những game lôi cuốn bằng cách tạo dựng luật chơi của chúng đã là một nhiệm vụ đầy cam go cho một khoá học kéo dài mười tuần; dạy bạn tạo ra các thể loại mới hay đẩy lùi giới hạn của phương tiện thì hơi quá sức.

[58] Nhưng vượt lên trên điều đó, như McCloud đã nói, ba tầng bên trong không thể học được từ một lớp học hay một cuốn sách. Để đạt tới sự thấu hiểu phần lõi bên trong của một loại hình nghệ thuật, bạn sẽ phải dành cả sự nghiệp của mình, có thể là 20 hoặc 30 năm hoặc hơn, để *tự mình* nỗ lực hướng tới điều đó. Và đó là chỉ khi bạn muốn thế. Bạn có thể chẳng hứng thú gì với chuyện này, và điều đó hoàn toàn ổn thôi. Thế giới có thể cần thêm những người đẩy lùi giới hạn của game với tư cách một phương tiện nghệ thuật… nhưng thế giới vẫn cần cả những game hay nữa. Chỉ có bạn mới biết mình có thể hoặc muốn đưa nghệ thuật của mình đi xa đến đâu. Không phải vị trí của tôi để bảo bạn phải làm gì, mà đúng hơn là chỉ cho bạn một tấm bản đồ đường đi giúp bạn đến được nơi bạn muốn tới.

[59] ## Và bây giờ, một chút lịch sử nghệ thuật.

[60] Đây là phần luôn khiến tôi gặp rắc rối, bởi vì rất nhiều người hoài nghi và chua chát đối với nghệ thuật đương đại. Một gã nào đó tự xưng là “nghệ sĩ” có thể đi nặng vào một chiếc hộp thiếc rồi bán nó cho một phòng trưng bày nghệ thuật với giá 20.000 Euro, và phần còn lại của chúng ta tự hỏi làm thế nào *chúng ta* có thể khiến người ta trả cho mình ngần ấy tiền cho chất thải của chính mình. Đây là nghệ thuật ư? Và nếu vậy… *đây* có phải là thứ mà game đang khao khát trở thành không? Sẽ rất hữu ích nếu ta lùi lại một bước và nhìn xem bằng cách nào chúng ta đi đến nông nỗi này, bởi vì game khớp một cách khá gọn gàng với nghệ thuật đương đại, và chúng ta thực sự nên hiểu tại sao.

[61] Hãy làm một chuyến du hành ngược về thời Phục hưng, khi hội hoạ được nâng tầm thành một loại hình nghệ thuật. Vào thời đó, nghệ thuật được cho là sự tái hiện trung thực của thế giới; khung tranh có thể được coi như một ô cửa sổ mà qua đó bạn có thể nhìn ngắm thực tại khác này. Một tác phẩm nghệ thuật khắc hoạ một khung cảnh càng giống thật bao nhiêu thì người nghệ sĩ càng giỏi bấy nhiêu. Việc đánh giá nghệ thuật đơn giản chỉ là xem nó sống động như thật đến mức nào – quá đơn giản! Và rồi vào khoảng những năm 1890, máy ảnh được phát minh và nó phá hỏng tất cả.

[62] Giờ đây, khi những bức ảnh có thể tạo ra một bản sao hoàn hảo 100%, loại hình nghệ thuật cũ bỗng nhiên trở nên lỗi thời. Các hoạ sĩ buộc phải tự đặt cho mình câu hỏi: giờ thì sao đây?

[63] Nghệ sĩ Wassily Kandinsky, tiếp nối bởi nhiều người khác, đã bắt đầu bằng việc đặt câu hỏi liệu nghệ thuật có thể là một thực thể *tự thân*, thay vì là sự *tái hiện* của một thứ gì khác hay không: điều gì xảy ra nếu tấm toan là một “màn chắn” thay vì một “cửa sổ” hay “tấm gương”? Và thế là ra đời thứ mà ngày nay được gọi là *nghệ thuật trừu tượng*, thứ nghệ thuật không mang tính biểu tượng hay tái hiện bất cứ điều gì ngoại trừ chính nó.

[64] Làm thế nào để bạn đánh giá loại nghệ thuật này? Làm thế nào bạn có thể phân biệt một nghệ sĩ thực sự có tài năng và cảm hứng, với một kẻ làm màu chỉ vẩy sơn bừa bãi lên tấm toan rồi ngồi chờ những lời tán dương không xứng đáng?

[65] Nhà phê bình có tầm ảnh hưởng lớn Clement Greenberg đã đưa ra một giải pháp: đánh giá nghệ thuật thuần tuý dựa trên giá trị thẩm mỹ của nó. Kỹ thuật thể hiện là vua. Nghệ sĩ là người sáng tạo, và một tác phẩm nghệ thuật hay phải mang lại giá trị thẩm mỹ như nhau, bất kể ai đang xem nó, hay thậm chí có ai xem hay không. Greenberg đã hệ thống hoá thứ mà ngày nay được gọi là “nghệ thuật hiện đại” (*hiện đại* ở đây dùng để chỉ một giai đoạn thời gian cụ thể nằm trong khoảng từ năm 1910 đến năm 1950, và không nên nhầm lẫn với nghệ thuật *đương đại* vốn là nghệ thuật của ngày hôm nay).

[66] Trong vài thập kỷ tiếp theo, thế giới nghệ thuật chứng kiến sự khước từ chủ nghĩa hình thức kiểu Greenberg, khẳng định rằng nghệ thuật không nên thụ động mà phải có tính *tương tác*; nó phải là một cuộc *đối thoại* giữa nghệ sĩ và người xem; nghệ thuật được phép có *đa tầng diễn giải*; nghệ thuật phải mang *ý nghĩa*. Kỷ nguyên này được gọi là nghệ thuật “hậu hiện đại”.

[67] Đặc biệt trong suốt những năm 1960 và 70, nghệ thuật vấp phải một vấn đề tiềm ẩn: nó trở thành một món hàng hoá nóng sốt và đột nhiên các nghệ sĩ tên tuổi lớn trở nên đáng giá cả gia tài. (Tôi nghe thấy các bạn đang nói: trời ơi, ước gì tất cả chúng ta đều gặp phải những “vấn đề” như thế.) Dẫu vậy, nhiều nghệ sĩ cảm thấy tác phẩm của họ đang bị hạ thấp giá trị theo nghĩa họ làm ra nó vì một *mục đích*, nhưng thay vào đó nó lại bị đối xử như một món *hàng hoá*. Tác phẩm không còn quan trọng bằng cái tên gắn liền với nó. Và mặc dù việc một số nghệ sĩ kiếm được thu nhập rủng rỉnh là điều tốt đẹp, nhưng cái giá phải trả là sự “bán mình”… một điều mà không phải nghệ sĩ nào cũng sẵn lòng thoả hiệp.

[68] Giờ hãy nhìn sang game. Có điều gì trong số này nghe quen thuộc không?

[69] Chúng ta đánh giá game như thế nào? Điểm số đánh giá bằng con số. Kỹ thuật thể hiện. Những lời ca ngợi từ giới phê bình dành cho âm thanh hay đồ hoạ. Các bài đánh giá game chấm điểm độ “vui” trên thang từ 1 đến 5, ngụ ý rằng thứ gì vui đối với người viết đánh giá thì cũng sẽ vui y hệt đối với mọi độc giả. Tình trạng phê bình game hiện tại chính là bản sao của chủ nghĩa hình thức kiểu Greenberg. Rõ ràng là chúng ta đang bị mắc kẹt trong một vòng xoáy thời gian kỳ quặc đưa ta quay ngược về năm 1930.

[70] Game mang tính Hiện đại hay Hậu hiện đại nhiều hơn? Chúng thụ động, hay có tính tương tác? Game tạo ra những trải nghiệm chơi khác nhau cho những cá nhân khác nhau, hay một game mang lại trải nghiệm giống hệt nhau cho tất cả mọi người? Game chỉ đơn thuần truyền tải hình ảnh, hay chúng có khả năng mang trong mình một ý nghĩa lớn lao hơn được lồng ghép ngay trong các cơ chế của chúng? Bạn có thể không đồng tình, nhưng tôi nhìn nhận game mang đậm bản chất của một loại hình nghệ thuật Hậu hiện đại. Tôi hy vọng rằng một ngày nào đó, các nhà phê bình game sẽ bắt đầu nhìn nhận game dưới lăng kính này.

[71] Thế còn tiền bạc thì sao? Game chắc chắn đang hứng chịu “vấn đề” bị thương mại hoá. Ngành công nghiệp video game ngày nay vượt ngưỡng 20 tỷ đô la mỗi năm. Tôi không có số liệu nào cho ngành board game, nhưng xét việc có hàng triệu bản *Scrabble* và *Monopoly* được bán ra mỗi năm, tôi hình dung con số đó cũng rất đáng kể. Hầu hết các studio lớn tồn tại để làm ra những game *kiếm ra tiền*, và đôi khi các nhà phát triển phải thoả hiệp giữa khao khát làm ra một thứ gì đó *độc đáo* với một thứ gì đó *sẽ bán được*.

[72] Điểm mấu chốt của tất cả những điều này là gì? Đơn giản là nếu đây là lĩnh vực bạn quan tâm, thì việc dành thời gian nghiên cứu lịch sử nghệ thuật là hoàn toàn xứng đáng. Giới phê bình nghệ thuật và sử gia nghệ thuật đã tìm ra cách đánh giá một thứ có phải là “nghệ thuật” hay không từ tận năm 1917, khi Duchamp ký một bút danh lên chiếc bồn tiểu và gọi đó là nghệ thuật. Thực tế là, trong khi nhiều nhà phát triển tưởng tượng ra cảnh giới nghệ thuật kênh kiệu từ chối công nhận game xứng đáng được chú ý, thì đây chỉ là ảo tưởng; sự thật là game đã nằm trong tầm ngắm của các nhà phê bình nghệ thuật từ khá lâu rồi. Quá trình tra cứu tài liệu của chính tôi đã tìm thấy các bài viết từ tận năm 1994 (lưu ý rằng đây là một năm trước khi chiếc *PlayStation* đầu tiên ra mắt). Trong tất cả các trường hợp tôi tìm được – và tôi đang nói đến các tạp chí nghệ thuật học thuật có bình duyệt – không chỉ video game đang được đem ra phân tích, mà còn có một giả định ngầm rằng game là nghệ thuật. Tôi không tìm thấy bất kỳ bài viết nào phí thời gian bào chữa cho game như một phương tiện biểu đạt nghệ thuật; đó là một giả định *tiên nghiệm*. Vậy nên, hãy dẹp bỏ ảo tưởng bị chèn ép của chúng ta đi, và bắt tay vào làm nghệ thuật thôi.

[73] ## Art game là gì?

[74] Làm thế nào để một người bắt tay vào thiết kế một game mang mục đích nghệ thuật thay vì thuần tuý hướng đến giải trí? Điều này thực sự phụ thuộc vào việc cái gì được tính là “nghệ thuật”, vì ngoài kia đã có rất nhiều game được làm ra chủ yếu như một hình thức biểu đạt. Như bạn sẽ thấy, chúng rơi vào một vài nhóm phân loại. Có thể còn những nhóm khác mà tôi bỏ sót ở đây… một phần vì chắc chắn có những game có thể gọi là “nghệ thuật” mà tôi chưa từng thấy, và một phần vì đây là một không gian phần lớn vẫn chưa được khai phá. Nhưng những nhóm này sẽ cho bạn một vài điểm khởi đầu.

[75] Tôi sẽ đưa cho bạn một vài game để chơi. Hãy cứ chơi chúng trước đi, nếu bạn có thể. Sau đó, hãy đọc tiếp xuống dưới để thảo luận sâu hơn. Những game dưới đây đều có thể chơi xong chỉ trong vài phút, thường là năm phút hoặc ít hơn. Những game tốn nhiều thời gian hơn thì ít nhất cũng sẽ cho bạn nắm bắt được ý tưởng chung về lối chơi ngay lập tức, và bạn có thể chơi tiếp lâu hơn hoặc không. Hãy chơi một vài game hoặc tất cả, tuỳ theo quỹ thời gian của bạn.

[76] ## Bài chơi

[77] - *[Passage](http://hcsoftware.sourceforge.net/passage/)* và/hoặc *[Gravitation](http://hcsoftware.sourceforge.net/gravitation/)*, của Jason Rohrer. (Thời lượng chơi tương ứng là 5 và 8 phút.)

[78] - *[The Marriage](http://rodvik.com/rodgames/marriage.html)*, của Rod Humble. (Có thể chơi xong chỉ trong vài phút.)

[79] - *[Stars Over Half-Moon Bay](http://www.rodvik.com/rodgames/SOHMB.html)*, của Rod Humble. (Có thể chơi xong chỉ trong vài phút.)

[80] - *[September 12](http://www.newsgaming.com/games/index12.htm)*, của Gonzalo Frasca. (Chơi vô thời hạn, nhưng các cơ chế rất đơn giản và hiện rõ ngay lập tức trong một hai phút đầu tiên.)

[81] - *[Samorost](http://amanita-design.net/samorost-1/)*, của Amanita. (Tốn kha khá thời gian để chơi hết từ đầu đến cuối.)

[82] - *[Cloud](http://www.jenovachen.com/flowingames/cloud.htm)*, của Jenova Chen. (Tốn kha khá thời gian để chơi hoàn thành, nhưng nó cho bạn thấy các cơ chế chính ngay ở màn đầu tiên, vốn chỉ mất vài phút.)

[83] ## Bài học rút ra

[84] Câu hỏi liệu game có thể là “nghệ thuật” hay không sẽ còn tiếp tục được tranh luận thêm một thời gian nữa, tôi đoán vậy. Đối với mục đích của chúng ta, đó là một cuộc tranh luận khá vô bổ; nếu bạn hứng thú với việc tạo ra một biểu đạt nghệ thuật thông qua phương tiện game, thì cứ làm đi.

[85] Việc nghiên cứu sâu hơn về nghệ thuật và quy trình nghệ thuật có thể hữu ích cho các nhà thiết kế game. Nếu bạn đang băn khoăn không biết nên làm gì sau khi khoá học này kết thúc, thì đó là một trong nhiều hướng đi tiềm năng mà bạn có thể khám phá để đào sâu sự hiểu biết của mình về thiết kế.

[86] Ngay cả khi bạn không hướng tới việc trở thành một *nghệ sĩ đích thực* (artiste), bạn vẫn có thể đang tạo ra nghệ thuật theo một nghĩa nào đó, và việc hiểu đôi chút về nghệ thuật là gì cũng như các nghệ sĩ làm gì là điều tốt. Như Koster đã nói trong bài đọc *Theory of Fun* hôm nay:

[87] *“Quan trọng nhất, game và các nhà thiết kế của chúng cần thừa nhận rằng không có sự phân biệt nào giữa nghệ thuật và giải trí… mọi nghệ thuật và mọi giải trí đều đang đặt ra các vấn đề cho khán giả. Mọi nghệ thuật và mọi giải trí đều đang thúc đẩy chúng ta hướng tới sự thấu hiểu sâu sắc hơn về những quy luật hỗn mang mà ta thấy đang xoay vần quanh mình. Nghệ thuật và giải trí không phải là những khái niệm về **loại hình** – chúng là những khái niệm về **cường độ**.”*

[88] ## Giờ thì, bàn về mấy bài chơi đó…

[89] Bằng cách nhìn vào một số game dường như được nhắc đến rất nhiều trong các cuộc thảo luận về nghệ thuật, chúng ta có thể tìm ra vài manh mối về cách tự tạo ra những tuyên ngôn nghệ thuật của riêng mình thông qua lối chơi. Tôi cần nói rõ rằng những gì tiếp theo đây là diễn giải cá nhân của riêng tôi về các tác phẩm này, và trải nghiệm của bạn (cũng như ý đồ của các nghệ sĩ) có thể khác. Tôi không coi đây là vấn đề; nghệ thuật Hậu hiện đại cho phép nhiều cách diễn giải và nhiều tầng ý nghĩa.

[90] *Samorost* là “nghệ thuật” chủ yếu ở khía cạnh thị giác. Nó giống như một bức tranh tương tác: đồ hoạ rất dễ chịu, và là một hình thức khám phá thú vị. Các nhà sáng tạo đang hướng tới một phản ứng thị giác cụ thể nơi người chơi.

[91] *Cloud* tiến thêm một bước nữa, cố gắng một cách có chủ đích để tạo ra một phản ứng cảm xúc nơi người xem (cụ thể là cảm xúc ngỡ ngàng hồn nhiên như trẻ thơ khi ngước nhìn những đám mây). Một số sinh viên của tôi thấy nó hơi gượng ép ở khía cạnh này, và tôi nhắc họ rằng đây là một tác phẩm mang tính thăm dò đang cố trả lời câu hỏi liệu game có thể khơi gợi cảm xúc *chút nào* hay không, vì thế người ta hoàn toàn có thể lường trước việc nó hơi chệch mục tiêu một chút.

[92] *Passage* và *Gravitation* đều biểu đạt một ý tưởng hoặc cảm giác cụ thể (tương ứng là về cái chết và sự hấp hối, hoặc thiên chức làm cha mẹ). Rohrer đã lấy cảm xúc của chính mình và nỗ lực hết sức để chuyển dịch chúng trực tiếp thành lối chơi. Sự khác biệt giữa những game này với *Cloud* nằm ở chỗ mục tiêu của *Cloud* là tạo ra một cảm xúc; còn với *Passage* và *Gravitation*, mục tiêu là sự tự biểu đạt cảm xúc của chính người sáng tạo.

[93] *The Marriage* tương tự như tác phẩm của Rohrer, nhưng *The Marriage* đang biểu đạt một ý tưởng thay vì một cảm xúc (cụ thể, Humble đang cố gắng mô tả chi tiết các cơ chế đằng sau một mối quan hệ dài lâu, vì thế mới có tựa đề đó).

[94] *September 12* cũng biểu đạt một ý tưởng (chủ yếu là tuyên chiến với khủng bố là một khái niệm sai lầm), nhưng nó đẩy mọi thứ đi xa hơn một bước nữa. Trong khi tác phẩm của Humble và Rohrer chỉ đơn thuần là sự biểu đạt ý tưởng và cảm xúc của người nghệ sĩ, thì *September 12* là một nỗ lực thuyết phục khán giả. Đây không phải là sự khám phá, mà là thuật hùng biện, khiến nó hơi khác biệt về mặt mục đích so với những tác phẩm kia.

[95] *Stars Over Half-Moon Bay* tương tự như *The Marriage* ở chỗ nó đang biểu đạt một ý tưởng (trong trường hợp này, nó đưa ra một vài phát biểu về quy trình sáng tạo và việc bạn bắt đầu với một bầu trời rộng mở đầy rẫy khả năng như thế nào, rồi mọi thứ trở nên mù mịt khi bạn bước vào quy trình sáng tạo và đổi mới đầy bí ẩn này, và đến cuối cùng mọi thứ kết tinh lại và bạn ghép các mảnh lại với nhau để tạo nên một thứ gì đó vĩnh cửu. Khi các nhà thiết kế game và những nghệ sĩ khác vật lộn với quy trình sáng tạo, *Stars* mang tính “meta” (tự phản chiếu) hơn một chút so với *The Marriage*. Trong khi *The Marriage* về mặt lý thuyết có thể trò chuyện với bất kỳ khán giả nào muốn hiểu về các mối quan hệ dài lâu, thì *Stars* lại đang trò chuyện trực tiếp với khán giả là những nhà thiết kế game khác về những thử thách trong phương tiện của họ).

[96] Nhìn những tác phẩm này trong bối cảnh sáu bước của McCloud, chúng ta có thể thấy một vài khuôn mẫu đang nảy sinh. Dưới đây là một số điểm khởi đầu tiềm năng cho art game:

[97] - Sử dụng game như một phương tiện tự biểu đạt (“Ý tưởng/Mục đích”). Bạn có thể biểu đạt một cảm giác, một ý tưởng, hoặc một hệ tư tưởng. Bạn có thể chỉ đơn thuần trình bày sự biểu đạt của mình, hoặc thực sự thuyết phục khán giả theo quan điểm của bạn. Để biểu đạt cảm xúc, hãy bắt đầu với Thẩm mỹ (theo nghĩa của MDA) và làm ngược trở lại: bạn muốn người chơi cảm thấy cảm xúc gì, Động lực (dynamics) nào sẽ gây ra cảm xúc đó, và cuối cùng Cơ chế nào có thể tạo ra kiểu chơi đó? Để biểu đạt ý tưởng, hãy nhớ rằng game là các hệ thống; hãy tìm ra các hệ thống *đằng sau* những ý tưởng mà bạn muốn biểu đạt, và sau đó tìm ra lối chơi vốn có bên trong những hệ thống đó. (Tôi nên nhắc đến loạt game đang trong quá trình phát triển của đồng tác giả với tôi, bao gồm *Train*, vốn đang khám phá các hệ thống đằng sau sự tàn bạo của con người. Tiếc là những game này thuộc dạng phi kỹ thuật số nên tôi không thể đơn giản đưa cho bạn một đường link để chơi chúng. Nhưng tôi vẫn muốn chỉ ra chúng, kẻo có ai đó nghĩ rằng chỉ *video* game mới có khả năng mang tính nghệ thuật.)

[98] - Sử dụng game để khám phá những giới hạn của game-với-tư-cách-phương-tiện-nghệ-thuật (“Hình thức”). Trong trường hợp này, hãy bắt đầu bằng một câu hỏi: game có thể làm được X (bất kể “X” là gì) hay không? Sau đó, hãy cố gắng trả lời câu hỏi đó bằng cách thiết kế một game cố gắng thực hiện X.

[99] - Tạo ra một tác phẩm nghệ thuật truyền thống, với các yếu tố tương tác giống game (“Bề mặt”). Trong trường hợp này, quy trình sáng tạo của bạn có thể sẽ khác với quy trình thiết kế game.

[100] Liệu còn những tác phẩm nghệ thuật nào khác mà bạn có thể làm ở các bước còn lại không? Tôi nghĩ là có, nhưng chúng ta vẫn chưa khám phá chúng nhiều.

[101] ## Bài chơi về nhà

[102] Hôm nay tôi đưa ra một sự lựa chọn về các đề bài thiết kế, không dựa trên cấp độ kinh nghiệm (tôi phải thừa nhận rằng hầu hết chúng ta đều là người mới trong lĩnh vực này, ngay cả khi chúng ta là những nhà thiết kế game dày dạn kinh nghiệm) mà dựa trên lĩnh vực quan tâm. Dưới đây là bốn lựa chọn, tất cả đều lấy cảm hứng từ phần “các bài tập ngắn phi kỹ thuật số” ở cuối chương sách *Challenges*:

[103] Lựa chọn 1 (Tạo ra cảm xúc): Thiết kế một game phi kỹ thuật số giới thiệu cho trẻ em khái niệm về nỗi đau mất mát. Đăng tải luật chơi và các thành phần cần thiết. Nếu muốn, hãy kèm theo phần bình luận về cách bạn tiếp cận vấn đề này và lý do tại sao bạn nghĩ game của mình thành công (hoặc không).

[104] Lựa chọn 2 (Thuyết phục): Chỉnh sửa board game *RISK* để cổ vũ cho hoà bình thế giới. Đăng tải những thay đổi của bạn đối với [luật chơi gốc](http://www.centralconnector.com/GAMES/RISK.htm). Nếu muốn, hãy kèm theo phần bình luận về điều bạn đang cố gắng thực hiện, liệu bạn có nghĩ mình đã thành công hay không, và tại sao có hoặc tại sao không.

[105] Lựa chọn 3 (Khám phá ranh giới của game): Thiết kế một game có luật chơi cố tình để khuyết thiếu, đòi hỏi người chơi phải tự sáng tác thêm luật chơi trong quá trình chơi game để game có thể chơi được. Đăng tải bộ luật chơi (khuyết thiếu) của bạn.

[106] Lựa chọn 4 (Khám phá bản chất của phương tiện): Chọn một game kỹ thuật số mà bạn cho là giàu tính nghệ thuật và truyền cảm hứng. Tạo ra luật chơi cho một phiên bản phi kỹ thuật số của nó. Ghi chú lại sự khác biệt về phương tiện ảnh hưởng đến trải nghiệm như thế nào; suy nghĩ về việc những loại ý tưởng nghệ thuật nào được biểu đạt tốt nhất dưới hình thức kỹ thuật số hoặc phi kỹ thuật số. Đăng tải luật chơi của bạn, kèm theo phần bình luận.

[107] Hãy chọn bất kỳ đề bài nào khiến bạn hứng thú nhất, và **đăng bài** lên [diễn đàn tương ứng](http://gamedesignconcepts.aceboard.com/). Tôi đã tạo một khu vực thảo luận riêng cho mỗi lựa chọn trong số bốn lựa chọn này. Hãy đăng bài của bạn trước buổi học theo lịch tiếp theo tại đây: vào hoặc trước thứ Hai, ngày 20 tháng 7, 12 giờ trưa giờ GMT. Sau đó, hãy **đưa ra phản hồi mang tính xây dựng** cho ít nhất ba bài đăng khác trong cùng diễn đàn (tức là cùng lĩnh vực quan tâm với bạn). Hãy hoàn thành việc này vào hoặc trước thứ Năm, ngày 23 tháng 7, 12 giờ trưa giờ GMT.

[108] ## Kêu gọi đóng góp nội dung

[109] Bạn có biết một “art game” nào mà bạn từng chơi, nhưng chưa được nhắc đến trong bài học này hay trong cuốn sách *Challenges* không? Hãy đăng nó, kèm theo đường link và tóm tắt ngắn gọn, lên Wiki của khoá học dưới mục “[Art Game](http://gamedesignconcepts.pbworks.com/Art-Games)”. (Nếu bạn chưa đăng ký khoá học này nhưng vẫn muốn đóng góp, hãy để lại trong phần bình luận tại đây hoặc đăng lên Twitter kèm thẻ #GDCU, và tôi hoặc ai đó sẽ thêm nó vào.)

[110] ## Thử thách nhỏ

[111] Hãy nghĩ ra một ý tưởng cốt lõi cho bất kỳ loại game nghệ thuật nào có thể diễn đạt gọn trong 135 ký tự trở xuống. Đăng nó lên Twitter kèm thẻ #GDCU. Mỗi người chỉ một ý tưởng thôi nhé! Hãy tweet trước 12 giờ trưa ngày 20 tháng 7 theo giờ GMT.
