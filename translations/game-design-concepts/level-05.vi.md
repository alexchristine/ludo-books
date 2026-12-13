# Level 5: Cơ chế và Động lực (dynamics)

Nguyên tác: *Game Design Concepts*, Level 5: Mechanics and Dynamics, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/07/13/level-5-mechanics-and-dynamics/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.

[1] Cho tới thời điểm này, chúng ta đã tạo ra rất nhiều game và luật chơi, nhưng chưa bao giờ xem xét điều gì phân biệt một luật chơi *hay* với một luật chơi *dở*. Chúng ta cũng chưa thực sự xem xét các *loại* luật chơi khác nhau tạo nên bảng màu của một nhà thiết kế game. Cũng như chưa bàn về mối quan hệ giữa luật chơi của game và trải nghiệm người chơi. Đó chính là những điều chúng ta sẽ xem xét hôm nay.

[2] ## Thông báo khoá học

[3] Hôm nay không có thông báo lớn nào, nhưng để thoả trí tò mò của các bạn, tôi đã tổng hợp một danh sách các tweet cho thử thách lần trước (thêm hoặc đổi một luật chơi cho *Battleship* để game thú vị hơn):

[4] - "Tiết lộ" là một chủ đề phổ biến (chẳng hạn, thay vì bắn một phát, hãy cho biết số phát Trúng trong một vùng 3×3 ô – qua đó biến game từ trò "tôi đang nghĩ tới số nào" thành trò "Minesweeper đối kháng hai người chơi")

[5] - Bỏ qua vài lượt để có một phát bắn lớn hơn (ví dụ: bỏ qua 5 lượt để bắn trúng mọi thứ trong toàn bộ vùng 3×3). Gợi ý ban đầu là một con số chẵn (bỏ qua 9 lượt để dội bom huỷ diệt một vùng vuông 3×3) nhưng lưu ý rằng về mặt chức năng thì cách này không khác nhiều so với việc chỉ bắn từng phát một.

[6] - Giống như cờ vây, nếu bạn bao vây một khu vực bằng một chuỗi phát bắn, tất cả các ô trong khu vực bị bao vây đó cũng bị bắn trúng ngay lập tức (điều này bổ sung yếu tố chấp nhận rủi ro và sự đánh đổi giữa ngắn hạn với dài hạn vào game – bạn sẽ cố gắng chặn một khu vực lớn tốn nhiều lượt nhưng có tỷ lệ số ô bắn trúng trên mỗi lượt hiệu quả, hay tập trung vào các khu vực nhỏ hơn mang lại thông tin tức thì hơn nhưng tính tổng lại thì mất nhiều thời gian hơn?)

[7] - Khi bạn bắn trượt nhưng rơi vào ô nằm cạnh một con tàu của đối phương, đối thủ phải tuyên bố đó là một pha "suýt trúng" (mà không cho bạn biết tàu nằm ở hướng nào), điều này không hẳn giải quyết được khía cạnh đoán mò của bản gốc nhưng ít nhất sẽ đẩy nhanh nhịp chơi nhờ cung cấp thêm thông tin. Một cách khác là với *bất kỳ* phát bắn trượt nào, đối thủ phải cho biết khoảng cách tính theo số ô tới con tàu gần nhất (không chỉ rõ hướng), điều này sẽ cho phép thực hiện một số suy luận logic.

[8] - Bỏ qua (7-X) lượt để đóng lại một con tàu kích cỡ X đã bị phá huỷ. Nếu khu vực bạn đang đóng tàu bị bắn trúng trong thời gian đó, việc đóng lại sẽ bị huỷ bỏ. (Gợi ý ban đầu là bỏ qua X lượt để đóng lại một con tàu kích cỡ X, nhưng thực tế các tàu nhỏ lại nguy hiểm hơn vì khó xác định vị trí hơn, nên tôi đề xuất mối quan hệ tỷ lệ nghịch giữa kích cỡ và chi phí.)

[9] - Mỗi khi bạn đánh chìm một tàu địch, bạn có thể đóng lại một con tàu của mình có cùng kích cỡ đã bị đánh chìm trước đó (điều này tạo ra sự giằng co qua lại, đồng thời gợi ý các chiến thuật thay thế như bắn rải rác ở giai đoạn đầu để đối thủ có ít không gian đóng lại tàu hơn)

[10] - Mỗi ván một lần, tàu Thiết giáp hạm của bạn (tàu cỡ 4 ô) có thể bắn trúng một vùng hình chữ thập (+) gồm 5 ô chỉ trong một lượt; việc dùng kỹ năng này cũng buộc bạn phải đặt một dấu Trúng lên chính tàu Thiết giáp hạm của mình (lưu ý rằng điều này cũng làm lộ vị trí tàu Thiết giáp hạm của bạn, nên có vẻ nó giống một đòn trả đũa khi tàu Thiết giáp hạm của bạn đằng nào cũng sắp chìm)

[11] Chúng ta sẽ quay lại một số ý tưởng này khi nói về các loại quyết định được đưa ra trong một game, vào thứ Hai tới.

[12] ## Bài đọc

[13] Tuần này tôi thử một cách mới và đưa một trong các bài đọc lên ngay đầu bài, vì tôi muốn các bạn xem qua tài liệu này trước khi đọc phần còn lại của bài viết.

[14] - *[Khung MDA](http://www.cs.northwestern.edu/~hunicke/MDA.pdf)* của LeBlanc, Hunicke và Zabek. Đây là một trong số ít bài báo học thuật đạt được độ phủ sóng rộng rãi trong ngành công nghiệp game (có lẽ nhờ việc các tác giả đều là những nhà thiết kế game dày dạn kinh nghiệm). Có hai phần trong bài báo này khiến nó thực sự có tầm ảnh hưởng. Phần thứ nhất là khái niệm hoá Cơ chế/Động lực (dynamics)/Thẩm mỹ (MDA), cung cấp một cách tư duy về mối quan hệ giữa luật chơi với trải nghiệm người chơi, cũng như mối quan hệ giữa người chơi và nhà thiết kế. Phần thứ hai cần chú ý là "8 kiểu vui", phần mà chúng ta sẽ quay lại muộn hơn một chút trong khoá học (thứ Năm tuần tới).

[15] ## Giờ thì, về cái Khung MDA đó…

[16] LeBlanc *et al.* định nghĩa một game thông qua Cơ chế, Động lực (dynamics), và Thẩm mỹ của nó:

[17] - Cơ chế là từ đồng nghĩa với "luật chơi" của game. Đây là những ràng buộc mà game vận hành bên trong đó. Game được thiết lập như thế nào? Người chơi có thể thực hiện những hành động nào, và những hành động đó có tác động gì lên trạng thái game? Khi nào game kết thúc, và kết cục phân thắng bại được xác định ra sao? Những điều này được định nghĩa bởi cơ chế.

[18] - Động lực (dynamics) mô tả *quá trình chơi* của game khi các luật chơi được đưa vào vận hành. Những chiến thuật nào nảy sinh từ luật chơi? Người chơi tương tác với nhau như thế nào?

[19] - Thẩm mỹ (theo nghĩa của MDA) không chỉ các yếu tố thị giác của game, mà đúng hơn là *trải nghiệm của người chơi* về game: tác động mà động lực (dynamics) tạo ra lên chính người chơi. Game có "vui" không? Quá trình chơi gây ức chế, nhàm chán, hay thú vị? Quá trình chơi có lôi cuốn về mặt cảm xúc hay trí tuệ không?

[20] Trước khi Khung MDA được viết ra, các thuật ngữ "cơ chế" và "động lực (dynamics)" đã được sử dụng phổ biến trong giới thiết kế. Thuật ngữ "thẩm mỹ" theo nghĩa này thì chưa, nhưng đã được dùng nhiều hơn trong những năm gần đây.

[21] ## Quy trình Thiết kế

[22] Sau khi đã nắm rõ các định nghĩa, tại sao điều này lại quan trọng? Đây là một trong những điểm mấu chốt của bài báo MDA. Nhà thiết kế game chỉ trực tiếp tạo ra Cơ chế. Động lực (dynamics) nảy sinh từ Cơ chế, và Thẩm mỹ phát sinh từ Động lực (dynamics). Nhà thiết kế game có thể *muốn* thiết kế trải nghiệm chơi, hoặc ít nhất đó có thể là mục tiêu tối hậu mà nhà thiết kế hướng tới… nhưng với tư cách là nhà thiết kế, chúng ta bị giới hạn ở việc xây dựng luật chơi cho game và hy vọng rằng trải nghiệm mong muốn sẽ nảy sinh từ các luật chơi của mình.

[23] Đây là lý do thiết kế game đôi khi được gọi là một **bài toán thiết kế bậc hai**: bởi vì chúng ta không định nghĩa giải pháp, mà định nghĩa thứ tạo ra một thứ khác để thứ đó tạo ra giải pháp. **Đây là lý do thiết kế game rất khó**. Hoặc ít nhất, đó là một lý do. Thiết kế không chỉ là việc nghĩ ra một "Ý tưởng Vĩ đại" cho một game; mà là việc nghĩ ra một bộ luật chơi sẽ hiện thực hoá ý tưởng đó, khi hai phần ba sản phẩm cuối cùng (Động lực (dynamics) và Thẩm mỹ) không nằm dưới sự kiểm soát trực tiếp của chúng ta.

[24] ## Quy trình Chơi

[25] Các nhà thiết kế bắt đầu từ Cơ chế và lần theo chúng khi chúng phát triển hướng ra ngoài thành Thẩm mỹ. Bạn có thể hình dung một game như một khối cầu, với Cơ chế ở phần lõi, Động lực (dynamics) bao quanh chúng, và Thẩm mỹ nằm ở bề mặt, mỗi lớp phát triển từ lớp nằm bên trong nó. Một điều mà các tác giả của MDA chỉ ra là đây *không phải* cách game được cảm nhận từ góc nhìn của người chơi.

[26] Người chơi nhìn thấy bề mặt trước tiên – tức Thẩm mỹ. Họ có thể *nhận thức* được Cơ chế và Động lực (dynamics), nhưng thứ thực sự tạo ấn tượng tức thì và dễ hiểu nhất chính là Thẩm mỹ. Đây là lý do tại sao, ngay cả khi hoàn toàn không có kiến thức hay đào tạo về thiết kế game, *bất kỳ ai* cũng có thể chơi một game và cho bạn biết họ có đang thấy vui hay không. Họ có thể không diễn đạt được *tại sao* họ thấy vui hay *điều gì* làm cho game "hay" hoặc "dở"… nhưng bất kỳ ai cũng có thể nói ngay cho bạn biết một game khiến họ cảm thấy thế nào.

[27] Nếu một người chơi dành đủ thời gian với một game, họ có thể học cách trân trọng Động lực (dynamics) của game và lúc này trải nghiệm của họ phát sinh từ đó. Họ có thể nhận ra mình thích hay không thích một game vì những kiểu tương tác cụ thể mà họ có với game và/hoặc những người chơi khác. Và nếu người chơi dành nhiều thời gian hơn nữa cho game đó, cuối cùng họ có thể nắm bắt Cơ chế đủ vững để thấy được Động lực (dynamics) đang nảy sinh từ chúng như thế nào.

[28] Nếu một game là một khối cầu được thiết kế từ trong ra ngoài, thì nó lại được *chơi* từ ngoài vào trong. Và theo tôi, đây là một trong những điểm then chốt của MDA. Nhà thiết kế tạo ra Cơ chế và mọi thứ tuôn chảy hướng ra ngoài từ đó. Người chơi trải nghiệm Thẩm mỹ và sau đó trải nghiệm của họ chảy hướng vào trong. Là nhà thiết kế, chúng ta phải nhận thức được **cả hai** cách tương tác này với một game. Nếu không, chúng ta rất dễ tạo ra những game vui cho nhà thiết kế nhưng lại không vui cho người chơi.

[29] ## Một ví dụ về MDA trong thực tế

[30] Tôi đã nhắc đến khái niệm "spawn camping" ở phần trước của khoá học này, như một ví dụ về việc những người chơi với các bộ luật ngầm khác nhau có thể buông lời cáo buộc "gian lận" đối với một hành vi vốn dĩ được luật chơi của game cho phép về mặt kỹ thuật. Hãy cùng phân tích điều này trong bối cảnh của MDA.

[31] Trong một video game Bắn súng Góc nhìn Thứ nhất, một cơ chế phổ biến là người chơi có các "điểm hồi sinh" – những vị trí cố định trên bản đồ nơi họ xuất hiện trở lại sau khi bị hạ gục. Điểm hồi sinh là một **cơ chế**. Điều này dẫn đến **động lực (dynamics)** là một người chơi có thể ngồi ngay cạnh điểm hồi sinh và lập tức hạ gục bất kỳ ai vừa mới hồi sinh. Và cuối cùng, **thẩm mỹ** nhiều khả năng sẽ là sự ức chế trước viễn cảnh vừa quay lại cuộc chơi đã bị hạ gục ngay lập tức.

[32] Giả sử bạn đang thiết kế một game FPS mới và nhận thấy thẩm mỹ ức chế này trong game của mình, và bạn muốn sửa điều này để game bớt gây ức chế hơn. Bạn không thể đơn giản thay đổi thẩm mỹ của game để "làm cho nó vui hơn" – đó có thể là mục tiêu của bạn, nhưng không phải thứ nằm dưới sự kiểm soát trực tiếp của bạn. Bạn thậm chí không thể thay đổi trực tiếp động lực (dynamics) spawn camping; bạn không thể bảo người chơi cách tương tác với game của mình, ngoại trừ thông qua cơ chế. Vì vậy thay vào đó, bạn phải thay đổi cơ chế của game – có thể bạn thử cho người chơi hồi sinh ở các vị trí ngẫu nhiên thay vì các khu vực cố định – và sau đó bạn hy vọng rằng thẩm mỹ mong muốn sẽ nảy sinh từ thay đổi cơ chế của bạn.

[33] Làm sao bạn biết thay đổi của mình có hiệu quả hay không? Playtest, dĩ nhiên rồi!

[34] Làm sao bạn biết phải thực hiện thay đổi *gì*, nếu tác động của các thay đổi cơ chế khó đoán trước đến vậy? Chúng ta sẽ đi vào một số mẹo và thủ thuật cơ bản ở gần cuối khoá học này. Hiện tại, cách rõ ràng nhất là trực giác của nhà thiết kế. Bạn càng luyện tập nhiều, càng thiết kế nhiều game, càng thực hiện nhiều thay đổi luật chơi rồi playtest và quan sát tác động từ các thay đổi của mình, bạn sẽ càng giỏi hơn trong việc đưa ra những thay đổi đúng đắn khi nhận thấy vấn đề… và thỉnh thoảng, thậm chí tạo ra được cơ chế đúng đắn ngay từ đầu. Có rất ít thứ thay thế được kinh nghiệm… điều mà, nhân tiện đây, chính là lý do tại sao phần lớn khoá học này yêu cầu bạn nhấc mông lên và bắt tay vào làm game :).

[35] ## "Nếu máy tính hoặc nhà thiết kế game thấy vui hơn người chơi, bạn đã phạm phải một sai lầm khủng khiếp."

[36] Đây có vẻ là thời điểm thích hợp nhất để trích dẫn nhà thiết kế game Sid Meier. Lời cảnh báo của ông rõ ràng hướng tới các nhà thiết kế video game, nhưng cũng áp dụng dễ dàng không kém cho các dự án phi kỹ thuật số. Đó là lời nhắc nhở rằng chúng ta thiết kế Cơ chế của game, và việc thiết kế Cơ chế rất vui đối với chúng ta. Nhưng thứ vui đối với *người chơi* của chúng ta *không phải* là Cơ chế. Một sai lầm thiết kế phổ biến là tạo ra những luật chơi rất thú vị khi sáng tạo, nhưng không nhất thiết chuyển hoá thành lối chơi thú vị. Hãy luôn nhớ rằng bạn đang tạo ra game cho người chơi chứ không phải cho chính mình.

[37] ## Cơ chế, Động lực (dynamics) và Độ phức tạp

[38] Nhìn chung, việc bổ sung thêm cơ chế, hệ thống mới, đối tượng game bổ sung, và những cách thức mới để các đối tượng tương tác với nhau (hoặc để người chơi tương tác với game) sẽ dẫn đến độ phức tạp cao hơn trong động lực (dynamics) của game. Ví dụ, hãy so sánh cờ vua và *Checkers*. cờ vua có sáu loại quân cờ (thay vì hai) và số lượng hành động mỗi quân có thể thực hiện nhiều hơn, nên rốt cuộc nó có chiều sâu chiến thuật lớn hơn.

[39] Độ phức tạp cao hơn là tốt hay xấu? Tuỳ trường hợp. *Tetris* là một game rất đơn giản nhưng vẫn cực kỳ thành công. *Advanced Squad Leader* là một game phức tạp đến kinh ngạc, nhưng vẫn có thể coi là thành công xét trên đúng bản chất của nó. Một số game đơn giản đến mức không còn vui nữa khi vượt qua một độ tuổi nhất định, như *Tic-Tac-Toe*. Những game khác lại quá phức tạp so với mức cần thiết của chính nó, và sẽ hay hơn nếu các hệ thống của chúng được đơn giản hoá và tinh gọn hơn một chút (tôi tình cờ nghĩ như vậy về board game *Agricola*; tôi chắc rằng bạn có thể đưa ra các ví dụ từ chính trải nghiệm của mình).

[40] Các cơ chế phức tạp hơn có *luôn luôn* dẫn đến động lực (dynamics) phức tạp hơn không? Không – có những trường hợp các cơ chế rất đơn giản lại tạo ra độ phức tạp tột bậc (như trường hợp của cờ vua). Và có những trường hợp khác mà cơ chế cực kỳ rắc rối, nhưng động lực (dynamics) lại đơn giản (hãy tưởng tượng một phiên bản chỉnh sửa của card game trẻ em *War* mà không chỉ dừng lại ở việc so sánh các con số, mà còn phải tra cứu trên các bảng "phân giải giao tranh" phức tạp). Cách tốt nhất để đo lường độ phức tạp, như bạn có thể đã đoán ra, là chơi thử game.

[41] ## Vòng phản hồi

[42] Một loại động lực (dynamics) thường thấy trong game và xứng đáng được đặc biệt chú ý được gọi là **vòng phản hồi**. Có hai loại là **vòng phản hồi dương** và **vòng phản hồi âm**. Các thuật ngữ này được mượn từ các lĩnh vực khác như hệ thống điều khiển và sinh học, và chúng mang ý nghĩa trong game y hệt như ý nghĩa ở những lĩnh vực khác.

[43] Một vòng phản hồi dương có thể được hình dung như một mối quan hệ **củng cố**. Một điều gì đó xảy ra khiến chính điều đó lại xảy ra lần nữa, rồi lại khiến nó xảy ra thêm lần nữa, mạnh hơn qua mỗi lần lặp – giống như một quả cầu tuyết bắt đầu nhỏ xíu trên đỉnh đồi và ngày càng lớn hơn, nhanh hơn khi lăn xuống và cuốn thêm nhiều tuyết.

[44] Lấy ví dụ, có một game bắn súng tương đối ít người biết trên hệ máy NES tên là *The Guardian Legend*. Sau khi phá đảo game, bạn sẽ mở khoá được một chế độ chơi phụ đặc biệt. Trong chế độ này, bạn được thưởng các vật phẩm tăng sức mạnh ở cuối mỗi màn dựa trên điểm số của mình: điểm càng cao, bạn càng nhận được nhiều vật phẩm tăng sức mạnh cho màn tiếp theo. Đây là một vòng phản hồi dương: nếu bạn đạt điểm cao, nó cho bạn nhiều vật phẩm tăng sức mạnh hơn, giúp bạn dễ dàng đạt điểm cao hơn nữa ở màn kế tiếp, từ đó lại cho bạn nhiều vật phẩm tăng sức mạnh hơn nữa, cứ thế tiếp diễn.

[45] Lưu ý rằng trong trường hợp này, điều ngược lại cũng đúng. Giả sử bạn đạt điểm thấp. Khi đó bạn nhận được ít vật phẩm tăng sức mạnh hơn ở cuối màn đó, khiến bạn khó chơi tốt ở màn tiếp theo hơn, đồng nghĩa với việc bạn có thể sẽ đạt điểm thấp hơn nữa, cứ thế cho đến khi bạn bị tụt lại quá xa đến mức gần như không thể đi tiếp được nữa.

[46] Điều thường gây nhầm lẫn cho mọi người là *cả hai* kịch bản này đều là vòng phản hồi *dương*. Điều này có vẻ phản trực giác; ví dụ thứ hai trông rất "tiêu cực" (âm), vì người chơi đang chơi kém và nhận được ít phần thưởng hơn. Nó mang tính "dương" theo nghĩa là các tác động tăng dần về cường độ qua mỗi lần lặp.

[47] Có ba tính chất của vòng phản hồi dương mà các nhà thiết kế game nên lưu ý:

[48] - Chúng có xu hướng làm mất ổn định game, khi một người chơi ngày càng vượt lên xa hơn (hoặc tụt lại xa hơn).

[49] - Chúng khiến game kết thúc nhanh hơn.

[50] - Chúng đặt trọng tâm vào giai đoạn đầu game, vì tác động của các quyết định đầu game được khuếch đại theo thời gian.

[51] Các vòng phản hồi thường có hai bước (như trong ví dụ *The Guardian Legend* của tôi) nhưng chúng có thể có nhiều bước hơn. Ví dụ, một số game Chiến thuật Thời gian Thực có một vòng phản hồi dương gồm bốn bước: người chơi khám phá bản đồ, điều này giúp họ tiếp cận nhiều tài nguyên hơn, giúp họ mua công nghệ tốt hơn, giúp họ xây dựng các đơn vị quân mạnh hơn, giúp họ khám phá hiệu quả hơn (giúp họ tiếp cận nhiều tài nguyên hơn… và chu kỳ lặp lại). Do đó, việc phát hiện ra một vòng phản hồi dương không phải lúc nào cũng dễ dàng.

[52] Dưới đây là một số ví dụ khác về vòng phản hồi dương mà có thể bạn đã quen thuộc:

[53] - Hầu hết các game "4X", chẳng hạn như dòng *Civilization* và *Master of Orion*, thường được xây dựng xoay quanh các vòng phản hồi dương. Khi bạn phát triển nền văn minh của mình, nó cho phép bạn tạo ra tài nguyên nhanh hơn, từ đó giúp bạn phát triển nhanh hơn. Đến lúc bạn thực sự bắt đầu xung đột với đối thủ, một người chơi thường đã vượt lên quá xa đến nỗi cuộc đối đầu không còn nhiều tính cạnh tranh nữa, bởi vì vòng phản hồi dương cốt lõi vận hành game đồng nghĩa với việc ai vượt lên trước từ sớm sẽ bỏ xa đối thủ *hơn rất nhiều* ở giai đoạn cuối game.

[54] - Các board game lấy việc xây dựng phát triển làm cơ chế chính, chẳng hạn như *Settlers of Catan*. Trong những game này, người chơi dùng tài nguyên để cải thiện khả năng sản xuất tài nguyên của mình, điều này mang lại cho họ nhiều tài nguyên hơn.

[55] - Môn thể thao vận động *Rugby* có một vòng phản hồi dương nhỏ: khi một đội ghi điểm, họ lại là đội cầm bóng bắt đầu lại, điều này khiến khả năng họ ghi điểm lần nữa cao hơn một chút. Lợi thế do đó được trao cho đội vừa giành được lợi thế. Điều này trái ngược với hầu hết các môn thể thao khác, vốn trao bóng cho đội đối phương sau một pha ghi điểm thành công.

[56] Vòng phản hồi âm, đúng như dự đoán, trái ngược với vòng phản hồi dương ở hầu hết mọi khía cạnh. Một vòng phản hồi âm là một mối quan hệ cân bằng. Khi một điều gì đó xảy ra trong game (chẳng hạn như một người chơi giành được lợi thế trước những người khác), vòng phản hồi âm sẽ khiến chính điều đó khó xảy ra lần nữa hơn. Nếu một người chơi vươn lên dẫn đầu, vòng phản hồi âm sẽ giúp các đối thủ dễ bắt kịp hơn (và khiến người chơi đang thắng khó nới rộng khoảng cách dẫn trước của họ hơn).

[57] Lấy ví dụ, hãy xét một game đua xe "phong cách Kart" như *Mario Kart*. Trong các game đua xe, quá trình chơi sẽ thú vị hơn nếu người chơi ở giữa một nhóm xe thay vì bỏ xa tít phía trước hoặc tụt lại tít phía sau một mình (suy cho cùng, có nhiều tương tác hơn nếu đối thủ ở gần bên). Kết quả là, tiêu chuẩn *mặc định* trong thể loại này là thêm vào một vòng phản hồi âm: khi người chơi vượt lên trước cả đoàn, các đối thủ bắt đầu gian lận, nhặt được các vật phẩm tăng sức mạnh xịn hơn và có những cú bứt tốc phi lý để giúp chúng đuổi kịp. Điều này khiến người chơi khó duy trì hoặc nới rộng vị trí dẫn đầu hơn. Vòng phản hồi cụ thể này đôi khi được gọi là "rubber-banding" (kéo dây thun) vì những chiếc xe hành xử như thể chúng được nối với nhau bằng dây thun, kéo cả người dẫn đầu lẫn kẻ tụt hậu về lại giữa đoàn đua.

[58] Tương tự, điều ngược lại cũng đúng. Nếu người chơi tụt lại phía sau, họ sẽ nhặt được các vật phẩm tăng sức mạnh xịn hơn và các đối thủ sẽ chạy chậm lại để cho phép người chơi đuổi kịp. Điều này khiến một người chơi đang ở phía sau khó bị tụt lại xa hơn. Một lần nữa, cả hai trường hợp này đều là ví dụ về vòng phản hồi *âm*; từ "âm" ám chỉ thực tế là một động lực (dynamics) trở nên yếu đi qua mỗi lần lặp, và không liên quan gì đến việc nó có tác động tích cực hay tiêu cực lên vị thế của người chơi trong game.

[59] Vòng phản hồi âm cũng có ba tính chất quan trọng:

[60] - Chúng có xu hướng làm ổn định game, khiến người chơi có xu hướng tụ lại về phía giữa đoàn.

[61] - Chúng khiến game kéo dài lâu hơn.

[62] - Chúng đặt trọng tâm vào giai đoạn cuối game, vì các quyết định đầu game bị giảm dần tác động theo thời gian.

[63] Một số ví dụ về vòng phản hồi âm:

[64] - Hầu hết các môn thể thao vận động như *Football* và bóng rổ, nơi sau khi đội của bạn ghi điểm, bóng được giao cho đội đối phương và sau đó họ được trao cơ hội ghi điểm. Điều này khiến một đội đơn lẻ khó có thể cứ thế ghi điểm liên tục hết lần này đến lần khác.

[65] - Board game *Starfarers of Catan* có một vòng phản hồi âm mà ở đó mọi người chơi có ít hơn một số điểm chiến thắng nhất định sẽ nhận được một tài nguyên miễn phí vào đầu lượt của họ. Ở giai đoạn đầu, điều này tác động đến tất cả người chơi và đẩy nhanh nhịp đầu game. Về sau trong ván đấu, khi một số người chơi vượt lên và vượt qua ngưỡng điểm chiến thắng, những người chơi tụt lại phía sau tiếp tục nhận được tài nguyên thưởng. Điều này giúp những người chơi đang bám đuổi dễ bắt kịp hơn.

[66] - Ông nội tôi là một người chơi cờ vua khá cừ, nhìn chung giỏi hơn các con của ông mà ông dạy chơi. Để tăng thêm thử thách, ông đã nghĩ ra một luật: nếu ông thắng một ván, lần chơi tiếp theo, đối thủ của ông có thể nhấc bỏ một quân cờ của ông khỏi bàn cờ ngay đầu ván (đầu tiên là một quân tốt, rồi hai quân tốt, rồi một quân mã hoặc tượng, và cứ thế tiếp tục nếu đứa trẻ vẫn thua). Mỗi lần ông nội tôi thắng, ván tiếp theo sẽ thử thách hơn đối với ông, khiến khả năng cuối cùng ông bắt đầu thua cao hơn.

[67] ## Sử dụng Vòng phản hồi

[68] Vòng phản hồi là tốt hay xấu? Chúng ta nên cố gắng đưa chúng vào, hay nên tránh chúng? Như với hầu hết các khía cạnh của thiết kế game, điều đó tuỳ thuộc vào tình huống. Đôi khi, nhà thiết kế sẽ chủ ý thêm vào các cơ chế gây ra vòng phản hồi. Những lần khác, một vòng phản hồi được phát hiện ra trong lúc chơi và nhà thiết kế phải quyết định xem nên làm gì (nếu có) với nó.

[69] Vòng phản hồi dương có thể khá hữu ích. Chúng kết thúc game nhanh chóng khi một người chơi bắt đầu nổi lên là người chiến thắng, mà không khiến giai đoạn cuối game trở thành một màn kéo dài lê thê. Mặt khác, vòng phản hồi dương có thể gây ức chế cho những người chơi đang cố gắng bắt kịp người dẫn đầu và bắt đầu cảm thấy như họ không còn cơ hội nào nữa.

[70] Vòng phản hồi âm cũng có thể hữu ích, ví dụ như để ngăn chặn một chiến thuật áp đảo từ sớm và giữ cho người chơi cảm thấy như họ luôn có cơ hội chiến thắng. Mặt khác, chúng cũng có thể gây ức chế, vì những người chơi làm tốt ở giai đoạn đầu có thể cảm thấy như mình đang bị trừng phạt vì đã thành công, đồng thời cảm thấy như những người chơi tụt lại phía sau dường như lại được thưởng vì chơi kém.

[71] Điều gì làm cho một vòng phản hồi cụ thể trở nên "tốt" hay "xấu" dưới góc nhìn người chơi? Điều này còn gây tranh cãi, nhưng tôi nghĩ phần lớn nằm ở cảm nhận của người chơi về sự công bằng. Nếu người chơi có cảm giác như game đang can thiệp một cách giả tạo để giúp một người chơi thắng khi họ không xứng đáng, nó có thể bị người chơi nhìn nhận tiêu cực. Làm sao bạn biết người chơi sẽ cảm nhận game như thế nào? Playtest, dĩ nhiên rồi.

[72] ## Loại bỏ Vòng phản hồi

[73] Giả sử bạn nhận diện được một vòng phản hồi trong game của mình và muốn loại bỏ nó. Bạn làm điều này bằng cách nào? Có hai cách.

[74] Cách thứ nhất là ngắt chính vòng phản hồi đó. Tất cả các vòng phản hồi (dương và âm) đều có ba thành phần:

[75] - Một "bộ cảm biến" theo dõi trạng thái game;

[76] - Một "bộ so sánh" quyết định xem có hành động hay không dựa trên giá trị được theo dõi bởi bộ cảm biến;

[77] - Một "bộ kích hoạt" chỉnh sửa trạng thái game khi bộ so sánh quyết định làm vậy.

[78] Ví dụ, trong ví dụ về vòng phản hồi âm của game đua xe kart ở trên, "bộ cảm biến" là việc người chơi đang dẫn trước hay tụt sau bao xa so với phần còn lại của đoàn đua; "bộ so sánh" kiểm tra xem người chơi có đang vượt trước hoặc tụt sau xa hơn một giá trị ngưỡng nhất định hay không; và "bộ kích hoạt" khiến các xe đối thủ tăng tốc hoặc giảm tốc tương ứng, nếu người chơi ở quá xa phía trước hoặc phía sau. Tất cả những thứ này có thể hợp thành một cơ chế duy nhất ("Nếu người chơi bỏ xa tất cả đối thủ hơn 300 mét, nhân tốc độ của mọi người khác lên 150%"). Trong các trường hợp khác có thể có ba cơ chế riêng biệt trở lên gây ra vòng phản hồi, và việc thay đổi bất kỳ cơ chế nào trong số đó sẽ làm biến đổi bản chất của vòng lặp.

[79] Bằng cách nhận thức được các cơ chế gây ra vòng phản hồi, bạn có thể phá vỡ các tác động đó bằng cách loại bỏ bộ cảm biến, thay đổi hoặc loại bỏ bộ so sánh, hoặc chỉnh sửa hoặc loại bỏ tác động của bộ kích hoạt. Quay trở lại ví dụ *The Guardian Legend* của chúng ta (nhiều điểm hơn = nhiều vật phẩm tăng sức mạnh hơn cho màn tiếp theo), bạn có thể vô hiệu hoá vòng phản hồi dương bằng cách chỉnh sửa bộ cảm biến (đo lường một thứ khác ngoài điểm số… một thứ không tăng tỷ lệ thuận với mức độ mạnh lên của người chơi), hoặc thay đổi bộ so sánh (bằng cách thay đổi mức điểm yêu cầu sao cho các vật phẩm tăng sức mạnh về sau tốn ngày càng nhiều điểm hơn, bạn có thể đảm bảo rằng ngay cả những người chơi giỏi nhất cuối cùng cũng sẽ tụt lại sau đường cong sức mạnh, dẫn đến giai đoạn cuối game khó khăn hơn), hoặc thay đổi bộ kích hoạt (có thể người chơi nhận vật phẩm tăng sức mạnh thông qua một phương thức hoàn toàn khác, chẳng hạn như nhận một bộ vật phẩm tăng sức mạnh cố định ở cuối mỗi màn, hoặc tìm thấy chúng ở giữa màn chơi).

[80] Nếu bạn không muốn loại bỏ vòng phản hồi khỏi game nhưng lại muốn giảm bớt tác động của nó, một giải pháp thay thế là thêm vào *một vòng phản hồi khác* thuộc loại đối nghịch. Một lần nữa quay lại ví dụ đua xe kart, nếu bạn muốn giữ vòng phản hồi âm "rubber-banding", bạn có thể thêm một vòng phản hồi dương để đối trọng lại nó. Ví dụ, nếu các xe đối thủ được tăng tốc khi người chơi dẫn trước, có lẽ người chơi cũng có thể chạy nhanh hơn, dẫn đến tình huống việc dẫn đầu làm cho toàn bộ cuộc đua diễn ra nhanh hơn (nhưng không mang lại lợi thế hay bất lợi cho bất kỳ ai). Hoặc có thể người chơi dẫn đầu có thể nhặt được các vật phẩm tăng sức mạnh tốt hơn để bù đắp cho lợi thế tốc độ mới của đối thủ.

[81] **Sự nảy sinh**

[82] Một động lực (dynamics) khác mà các nhà thiết kế game nên biết được gọi là **lối chơi tự nảy sinh** (hoặc **độ phức tạp tự nảy sinh**, hay đơn giản là **sự nảy sinh**). Tôi thấy đây là một khái niệm khó mô tả trong các lớp học của mình, nên tôi rất hoan nghênh các góc nhìn khác về cách giảng dạy nó. Nhìn chung, sự nảy sinh mô tả một game có các cơ chế đơn giản nhưng động lực (dynamics) lại phức tạp. "Độ phức tạp tự nảy sinh" có thể được dùng để mô tả *bất kỳ* hệ thống nào có bản chất này, kể cả những thứ không phải là game.

[83] Một số ví dụ về sự nảy sinh từ thế giới bên ngoài game:

[84] - Trong tự nhiên, các đàn côn trùng (như kiến và ong) thể hiện hành vi phức tạp đến mức trông chúng thông minh như thể có một "trí tuệ bầy đàn" (được rất nhiều tác giả khoa học viễn tưởng khai thác). Thực tế, mỗi cá thể côn trùng chỉ đang tuân theo bộ quy tắc cực kỳ đơn giản của riêng mình, và chỉ khi tổng hợp lại thì cả đàn mới biểu hiện những hành vi phức tạp.

[85] - [Conway’s Game of Life](http://en.wikipedia.org/wiki/Conway%27s_Game_of_Life), dù thực chất không phải là một "game" theo hầu hết các định nghĩa trong khoá học này, là một bộ quy tắc tuần tự đơn giản để mô phỏng sự sống tế bào trên một lưới ô vuông. Mỗi ô hoặc là "sống" hoặc là "chết" ở lượt hiện tại. Để chuyển sang lượt tiếp theo, tất cả các ô sống nằm cạnh không hoặc một ô sống khác sẽ bị chết (do cô lập), và các ô sống nằm cạnh bốn ô sống khác trở lên cũng bị chết (do quá tải); tất cả các ô chết nằm cạnh chính xác ba ô sống sẽ được "sinh ra" và chuyển thành ô sống ở lượt kế tiếp; và bất kỳ ô nào nằm cạnh chính xác hai ô sống thì giữ nguyên trạng thái như cũ. Chỉ có bấy nhiêu quy tắc thôi. Bạn bắt đầu với một thiết lập ban đầu tuỳ chọn, rồi biến đổi bàn cờ để xem điều gì xảy ra. Ấy vậy mà bạn có thể thu được những hành vi phức tạp đến khó tin: các cấu trúc có thể di chuyển, đột biến, sinh ra các cấu trúc mới, và vô số thứ khác nữa.

[86] - [Thuật toán của Boid](http://www.red3d.com/cwr/boids/), một cách để mô phỏng hành vi đám đông và bay theo đàn được sử dụng trong một số phim đồ hoạ máy tính cũng như trong game. Chỉ có ba quy tắc đơn giản mà mỗi cá thể trong đàn phải tuân theo. Thứ nhất, nếu có nhiều đồng loại ở một phía của bạn và ít ở phía bên kia, nghĩa là có lẽ bạn đang ở rìa đàn; hãy di chuyển về phía đồng loại. Thứ hai, nếu bạn ở quá gần đồng loại, hãy nhường không gian cho chúng để không chen lấn. Thứ ba, điều chỉnh tốc độ và hướng đi của bạn theo mức trung bình của các đồng loại ở gần. Từ ba quy tắc này bạn có thể tạo ra hành vi đám đông khá phức tạp, chi tiết và chân thực.

[87] Dưới đây là một số ví dụ về lối chơi tự nảy sinh:

[88] - Trong các game đối kháng như dòng *Street Fighter* hoặc *Tekken*, các chuỗi "combo" phát sinh từ sự va chạm của một vài quy tắc đơn giản: đánh trúng bằng một số đòn tấn công nhất định sẽ làm đối thủ choáng trong chốc lát khiến họ không thể phản đòn, và các đòn tấn công khác có thể được tung ra đủ nhanh để đánh trúng trước khi đối thủ hồi phục. Các nhà thiết kế có thể chủ ý hoặc không chủ ý đưa combo vào game của họ (những ví dụ đầu tiên là không hề có chủ ý, và thực tế là phải sau khi game phát hành một thời gian người ta mới phát hiện ra), nhưng chính cơ chế làm choáng và tốc độ ra đòn đã tạo nên những chuỗi chiêu thức phức tạp không thể đỡ được sau khi đòn đầu tiên trong chuỗi đánh trúng.

[89] - Trong môn thể thao bóng rổ, khái niệm "nhồi bóng" ban đầu không nằm rõ ràng trong luật chơi. Theo văn bản gốc, nhà thiết kế vốn định cho môn này chơi tương tự như cách chơi *Ultimate Frisbee*: người chơi cầm bóng không được phép di chuyển, và phải hoặc ném bóng về phía rổ (để cố ghi điểm), hoặc "chuyền" bóng cho đồng đội (qua không trung hoặc đập bóng nảy xuống sàn). Đơn giản là không có điều luật nào cấm một người chơi tự chuyền bóng cho chính mình.

[90] - Các thế khai cuộc kinh điển trong cờ vua. Luật chơi của game này khá đơn giản, chỉ với sáu loại quân cờ khác nhau và một vài nước đi đặc biệt, nhưng một hệ thống các nước khai cuộc phổ biến đã nảy sinh từ việc chơi đi chơi lại nhiều lần.

[91] Tại sao chúng ta lại quan tâm đến các động lực (dynamics) tự nảy sinh? Nó thường được khao khát vì những lý do thực tế, đặc biệt là trong thế giới video game, bởi vì bạn có thể thu được rất nhiều lối chơi đa dạng và có chiều sâu từ các cơ chế tương đối đơn giản. Trong video game (và ở mức độ ít hơn là board game), thứ phải lập trình triển khai chính là *cơ chế*. Nếu bạn đang lập trình một video game, lối chơi tự nảy sinh mang lại cho bạn tỷ lệ số giờ chơi trên mỗi dòng code cực kỳ hời. Chính vì khả năng tiết kiệm chi phí bề ngoài này, "sự nảy sinh" như một từ khoá thời thượng đã từng làm mưa làm gió vài năm trước, và tôi vẫn thỉnh thoảng nghe nhắc tới nó.

[92] Điều quan trọng cần lưu ý là sự nảy sinh không phải lúc nào cũng nằm trong kế hoạch, và xét cho cùng thì không phải lúc nào cũng đáng mong muốn. Dưới đây là hai ví dụ về sự nảy sinh, đều từ dòng game *Grand Theft Auto*, nơi lối chơi tự nảy sinh ngoài ý muốn đã dẫn đến những kết quả gây tranh cãi:

[93] - Hãy xem xét hai quy tắc này. Thứ nhất, lái xe cán qua người đi bộ khiến họ làm rơi số tiền họ đang mang theo. Thứ hai, thuê gái mại dâm giúp hồi đầy máu cho người chơi, nhưng làm người chơi tốn tiền. Từ hai quy tắc không liên quan này, chúng ta có được chiến thuật tự nảy sinh được gọi một cách trìu mến là "chiêu lợi dụng gái mại dâm": ngủ với gái mại dâm, sau đó lái xe cán qua cô ta để lấy lại số tiền bạn đã chi. Điều này đã gây ra một vụ bê bối nhỏ trên báo chí thời bấy giờ, từ những người diễn giải động lực (dynamics) này như một thiết kế có chủ đích nhằm tôn vinh bạo lực đối với người hành nghề mại dâm. Chỉ nói đơn giản rằng "đó là lối chơi tự nảy sinh!" là không đủ để giải thích cho người ngoại đạo hiểu tại sao điều này không phải là chủ ý.

[94] - Có lẽ buồn cười hơn là sự kết hợp của hai quy tắc khác. Thứ nhất, nếu người chơi gây sát thương cho một người qua đường vô tội, người đó sẽ (một cách dễ hiểu) tự vệ bằng cách tấn công lại người chơi. Thứ hai, nếu một phương tiện chịu đủ sát thương, cuối cùng nó sẽ phát nổ, gây sát thương cho mọi thứ xung quanh (và dĩ nhiên, suýt giết chết người lái). Hai điều này dẫn đến kịch bản cực kỳ phi thực tế sau: một người chơi, đang lái chiếc xe hư hỏng nặng, đâm sầm gần một nhóm người qua đường. Chiếc xe phát nổ. Người chơi bò ra khỏi đống đổ nát, thoi thóp… cho đến khi đám đông "người tốt bụng" gần đó quyết định rằng người chơi đã làm họ bị thương từ vụ nổ, và cả đám xông vào đánh hội đồng kết liễu người chơi luôn!

[95] Như bạn có thể thấy, sự nảy sinh không phải lúc nào cũng là điều tốt. Sâu xa hơn, việc phát triển một game có các đặc tính tự nảy sinh không *nhất thiết* là rẻ hơn. Do bản chất phức tạp của động lực (dynamics), các game tự nảy sinh đòi hỏi phải playtest và lặp nhiều hơn hẳn so với các game có mối quan hệ trực diện hơn giữa cơ chế và động lực (dynamics). Một game có sự nảy sinh có thể dễ lập trình hơn, nhưng lại khó thiết kế hơn nhiều; không hề có chuyện tiết kiệm chi phí, mà đúng hơn là một sự *chuyển dịch* chi phí từ lập trình viên sang nhà thiết kế game.

[96] ## Từ Sự nảy sinh đến Tính chủ đích

[97] Tính chủ đích của người chơi, khái niệm từ *Formal Abstract Design Tools* của Church được nhắc đến ở phần trước của khoá học này, có liên quan theo một số cách với sự nảy sinh. Nhìn chung, bạn tạo ra sự nảy sinh bằng cách có nhiều hệ thống nhỏ, đơn giản, kết nối với nhau. Nếu người chơi có thể hiểu ra các hệ thống này và sử dụng chúng để tạo thành những chuỗi sự kiện phức tạp một cách có chủ đích, đó là một cách để đạt được mức độ chủ đích cao hơn từ người chơi.

[98] ## Một Bài đọc khác

[99] - *[Thiết kế để Thúc đẩy Lối chơi Có chủ đích](http://clicknothing.typepad.com/Design/hockingc_GDC06_Intentionality.zip) *của Clint Hocking. Đây là một bài giảng trực tiếp tại GDC năm 2006, nhưng Clint đã hào phóng chia sẻ công khai các slide Powerpoint và ghi chú diễn giả của mình để tải về từ blog của anh ấy. Tài liệu này đề cập đến khái niệm tính chủ đích của người chơi và mối liên hệ của nó với sự nảy sinh, hay hơn nhiều so với những gì tôi có thể trình bày ở đây. Đường link dẫn đến một tệp Zip chứa một số tệp bên trong; hãy bắt đầu với tệp Powerpoint và tệp Word đi kèm, và bài thuyết trình sẽ chỉ rõ khi nào cần dùng đến các thứ khác như video. Tôi xin cảnh báo trước rằng, giống như nhiều nhà phát triển video game khác, Clint có xu hướng dùng khá nhiều từ ngữ thô tục; ngoài ra, bài thuyết trình mở đầu bằng một câu chuyện cười về Chúa Jesus và Moses. Tốt nhất bạn nên bỏ qua tài liệu này nếu đang ở cạnh những người dễ bị xúc phạm bởi những thứ như vậy.

[100] ## Bài học Rút ra

[101] Điều quan trọng nhất cần ghi nhớ từ buổi học hôm nay là thiết kế game không phải là một công việc tầm thường. Nó khó, chủ yếu là do bản chất của MDA. Nhà thiết kế tạo ra luật chơi, luật chơi tạo ra quá trình chơi, quá trình chơi tạo ra trải nghiệm người chơi. Mỗi luật chơi được tạo ra đều có tác động gián tiếp hai lần lên người chơi, và điều này rất khó dự đoán cũng như kiểm soát. Điều này cũng giải thích tại sao việc thực hiện chỉ một thay đổi nhỏ trong luật chơi của một game lại có thể tạo ra những hiệu ứng gợn sóng làm thay đổi đáng kể cách game được chơi. Tuy vậy, nhiệm vụ của nhà thiết kế vẫn là tạo ra một trải nghiệm người chơi tích cực.

[102] Đây là lý do tại sao playtest lại quan trọng đến vậy. Đó là cách hiệu quả nhất để đo lường tác động của các thay đổi luật chơi khi bạn chưa chắc chắn.

[103] ## Bài chơi về nhà

[104] Hôm nay chúng ta sẽ thực hành việc lặp trên một thiết kế có sẵn, thay vì bắt đầu từ con số không. Tôi muốn các bạn tận mắt chứng kiến những tác động lên một game khi bạn thay đổi cơ chế.

[105] Dưới đây là luật chơi của một biến thể đơn giản hoá của game xúc xắc có tên *Bluff* (còn gọi là *Liar’s Dice*, nhưng được hầu hết mọi người biết đến như *cái trò xúc xắc kỳ quặc mà họ chơi trong phần hai của phim Pirates of the Caribbean*):

[106] - Người chơi: 2 người trở lên, hay nhất với một nhóm nhỏ từ 4 đến 6 người.

[107] - Mục tiêu: Trở thành người chơi cuối cùng còn giữ bất kỳ viên xúc xắc nào.

[108] - Thiết lập: Tất cả người chơi lấy 5 viên xúc xắc sáu mặt. Sẽ tiện hơn nếu mỗi người chơi có thứ gì đó để che xúc xắc của mình, chẳng hạn như một chiếc cốc đục, nhưng người chơi cũng có thể chỉ cần dùng tay che xúc xắc lại. Tất cả người chơi lắc xúc xắc của mình, sao cho mỗi người chỉ nhìn thấy xúc xắc của riêng mình mà không ai khác thấy được. Chọn một người chơi đi trước. Người chơi đó phải đưa ra một lượt đoán:

[109] - Lượt đoán: Một "lượt đoán" là dự đoán của người chơi về việc có bao nhiêu viên xúc xắc đang ngửa một mặt số nhất định, *tính trên tất cả người chơi*. Các viên xúc xắc ngửa mặt số 1 được tính là "vạn năng" và được tính cho *tất cả* các con số khác. Bạn không thể đoán số lượng mặt 1, chỉ được đoán từ mặt 2 đến mặt 6. Ví dụ, "ba con 4" nghĩa là tính trên xúc xắc của tất cả mọi người, có *ít nhất* ba viên xúc xắc đang ngửa mặt số 1 hoặc số 4.

[110] - Tăng mức đoán: Để nâng mức đoán, lượt đoán mới phải *cao hơn* lượt trước. Tăng số lượng xúc xắc *luôn luôn* là một lượt đoán cao hơn, bất kể giá trị mặt số (chín con 2 là lượt đoán cao hơn tám con 6). Tăng giá trị mặt số là một lượt đoán cao hơn nếu số lượng xúc xắc *bằng hoặc cao hơn* (tám con 6 là lượt đoán cao hơn tám con 5, và cả hai đều cao hơn tám con 4).

[111] - Diễn biến ván chơi: Đến lượt của một người chơi, người đó có thể hoặc nâng mức đoán hiện tại, hoặc nếu họ nghĩ lượt đoán gần nhất là sai, họ có thể bắt bẻ lượt đoán trước đó. Nếu họ nâng mức đoán, lượt chơi chuyển sang người kế tiếp theo chiều kim đồng hồ. Nếu họ bắt bẻ, vòng chơi hiện tại kết thúc; tất cả người chơi mở xúc xắc của mình ra, và kết quả được phân giải.

[112] - Phân giải một vòng chơi: Nếu một lượt đoán bị bắt bẻ nhưng hoá ra lại đúng (ví dụ, nếu lượt đoán là "chín con 5" và thực tế có tới mười một viên mặt 1 và mặt 5 tính trên tất cả người chơi, tức là thực sự có ít nhất chín viên như vậy), người chơi đã bắt bẻ lượt đoán đó sẽ mất một viên xúc xắc. Ở các vòng sau, người chơi đó sẽ có ít xúc xắc hơn để lắc. Nếu lượt đoán bị bắt bẻ *chính xác* (giả sử với lượt đoán "chín con 5" đó mà thực tế chỉ có tám viên mặt 1 và mặt 5 trên tất cả người chơi), thì người chơi đã đưa ra lượt đoán sai sẽ mất một viên xúc xắc thay thế. Sau đó, tất cả người chơi lắc lại toàn bộ số xúc xắc còn lại của mình, và ván chơi tiếp tục với một lượt đoán mở màn mới, bắt đầu từ người chơi đã thắng pha bắt bẻ trước đó.

[113] - Kết cục phân định ván chơi: Khi một người chơi mất hết xúc xắc, họ bị loại khỏi game. Khi tất cả người chơi (ngoại trừ một người) đều mất hết xúc xắc, người chơi duy nhất còn lại là người chiến thắng.

[114] Nếu bạn không có đủ xúc xắc để chơi game này, bạn có thể dùng một biến thể: chia bài từ một bộ bài tây chẳng hạn, hoặc bốc các mẩu giấy đánh số từ 1 đến 6 từ một chiếc hộp có bỏ sẵn thật nhiều mẩu giấy như vậy.

[115] Nếu bạn không có bạn bè nào, hãy dành chút thời gian đi kết bạn đi. Điều đó sẽ giúp bạn dễ dàng playtest các dự án của mình hơn nhiều ở phần sau của khoá học này nếu có những người sẵn lòng chơi game cùng bạn.

[116] Dù sao đi nữa, "bài tập" đầu tiên của bạn ở đây là **chơi thử game này**. Hãy đặc biệt lưu ý đến các động lực (dynamics) và cách chúng nảy sinh từ cơ chế. Bạn có thấy người chơi nói dối, hô những con số cao phi thực tế nhằm thuyết phục đối thủ rằng họ có nhiều một con số nào đó hơn thực tế không? Người chơi có ngần ngại bắt bẻ không, khi biết rằng bất kỳ pha bắt bẻ nào cũng là một rủi ro và do đó an toàn hơn là *không* bắt bẻ miễn là bản thân chưa bị bắt bẻ? Có người chơi nào tính toán xác suất và dùng thông tin đó để điều chỉnh lượt đoán của mình không? Bạn có nhận thấy bất kỳ vòng phản hồi nào trong game khi ván đấu diễn tiến không – tức là, khi một người chơi bắt đầu mắc sai lầm và mất xúc xắc, họ có khả năng thua tiếp ở các vòng sau *cao hơn* hay *thấp hơn*, xét việc họ nhận được ít xúc xắc hơn và do đó có ít thông tin hơn để dựa vào đó mà đoán?

[117] Được rồi, câu hỏi cuối cùng đó coi như đã làm lộ đáp án rồi – đúng vậy, có một vòng phản hồi dương trong game này. Tác động này khá nhỏ, và dễ nhận thấy nhất ở tình huống cuối game khi một người chơi có từ ba viên xúc xắc trở lên còn một hoặc hai đối thủ còn lại chỉ có một viên duy nhất. Dù vậy, điều này mang lại cho chúng ta cơ hội để tinh chỉnh mọi thứ với tư cách là nhà thiết kế.

[118] Bước tiếp theo của bạn là **thêm, bớt, hoặc thay đổi một luật chơi nhằm loại bỏ tác động của vòng phản hồi dương**. Tại sao bạn lại chọn thay đổi cụ thể đó? Bạn kỳ vọng điều gì sẽ xảy ra – động lực (dynamics) sẽ thay đổi như thế nào để đáp lại cơ chế đã được chỉnh sửa của bạn? Hãy viết ra dự đoán của bạn.

[119] Sau đó, **hãy chơi lại game** với luật chơi đã chỉnh sửa của bạn. Nó có hiệu quả không? Nó có gây ra bất kỳ tác dụng phụ nào khác mà bạn không lường trước được không? Động lực (dynamics) *thực sự* đã thay đổi như thế nào? Hãy trung thực, và đừng ngại nếu dự đoán của bạn không chính xác. Toàn bộ *mục đích* của việc này là để bạn tự mình thấy được việc dự đoán những thay đổi trong lối chơi từ một thay đổi luật chơi đơn giản mà không thực sự chơi thử là khó đến nhường nào.

[120] Tiếp theo, **hãy chia sẻ những gì bạn học được** với cộng đồng. [Tôi đã tạo một trang mới trên Wiki của khoá học](http://gamedesignconcepts.pbworks.com/L5-Homeplay). Trên trang đó, hãy viết những nội dung sau:

[121] - Thay đổi luật chơi của bạn là gì?

[122] - Bạn đã kỳ vọng động lực (dynamics) của game sẽ thay đổi như thế nào?

[123] - Chúng *thực sự* đã thay đổi ra sao?

[124] Bạn không cần viết quá chi tiết; một hoặc hai câu cho mỗi ý trong ba ý trên là ổn.

[125] Cuối cùng, nhiệm vụ cuối cùng của bạn (điều này là bắt buộc!) là **đọc ít nhất ba bài phản hồi khác**. Hãy đọc phần thay đổi luật chơi trước, và khoan đọc tiếp, hãy tự hỏi bản thân xem bạn nghĩ thay đổi luật đó sẽ biến đổi lối chơi như thế nào. Sau đó đọc dự đoán của người kia, và xem nó có khớp với bạn không. Cuối cùng, đọc xem điều gì thực sự đã xảy ra, và xem bạn đoán gần đúng đến mức nào.

[126] Bạn có thể để lại tên của mình, hoặc bạn có thể đăng ẩn danh.

[127] ## Thử thách nhỏ

[128] Hãy lấy môn thể thao vận động yêu thích của bạn. Xác định một vòng phản hồi dương hoặc âm trong môn đó. Hầu hết các môn thể thao đều có *ít nhất* một vòng phản hồi như vậy. Đề xuất một thay đổi luật chơi có thể loại bỏ nó. Tìm cách diễn đạt ý tưởng đó trong vòng dưới 135 ký tự, và đăng lên Twitter kèm thẻ #GDCU. Bạn có hạn đến thứ Năm. Mỗi người tham gia chỉ chọn một môn thể thao thôi nhé!
