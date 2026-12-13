# Level 12: Tự playtest một mình

Nguyên tác: *Game Design Concepts*, Level 12: Solo Testing, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/08/06/level-12-solo-testing/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.

[1] Đến thời điểm này, bạn đã có một vài ý tưởng và một vài phản hồi. Cũng như nhiều việc khác trong cuộc sống và trong thiết kế game, bạn có thể ngồi đây mãi mãi để ngẫm xem đâu là lựa chọn tốt nhất… nhưng đến một lúc nào đó, bạn sẽ cần bắt tay vào hành động hướng tới mục tiêu của mình. Hãy chọn một hướng đi và theo đuổi nó, ngay cả khi đó chưa chắc đã là hướng tốt nhất. Hãy tin rằng bạn sẽ có thể sử dụng quá trình lặp để sửa chữa bất kỳ sai lầm nào mắc phải dọc đường.

[2] Hôm nay tôi muốn đề cập đến khái niệm tổng quát về playtest. Như chúng ta sẽ thấy, có rất nhiều loại playtest khác nhau, và việc phân biệt được chúng là rất quan trọng để tận dụng tối đa thời gian của chúng ta.

[3] ## Bài đọc

[4] Hôm nay không có bài đọc nào khác ngoài bài viết blog này. Hãy dành thời gian lẽ ra bạn dùng để đọc bài vào việc thực hiện Dự án thiết kế của mình.

[5] ## Các loại playtest khác nhau

[6] Từ “playtest”, cũng giống như từ “game”, bị dùng tràn lan và có thể mang nghĩa khác nhau đối với những người khác nhau. Nhìn chung, thuật ngữ này bao trùm bất kỳ hoạt động nào mà bạn chơi một game đang trong quá trình phát triển nhằm mục đích cải thiện nó. Nhưng các buổi playtest khác nhau có thể có những mục tiêu khác nhau, và điều quan trọng là bạn phải biết mục tiêu của mình là gì trước khi bắt tay vào làm bất cứ điều gì.

[7] Ở đây tôi sẽ dùng thuật ngữ hơi thoáng một chút, nên trong trường hợp này các khái niệm quan trọng hơn những cái nhãn mà tôi đặt cho chúng.

[8] *Kiểm thử lỗi (hay Đảm bảo chất lượng - QA)*

[9] Mục đích của QA là tìm ra những sai lệch trong cách vận hành của game so với thiết kế của nó. Yếu tố “vui” không nằm trong phương trình này. Nếu nhà thiết kế quy định rằng game phải làm điều A nhưng thực tế nó lại làm điều B (ngay cả khi điều game *đang* làm có thể hay hơn), thì đó vẫn là một lỗi (bug) cần được xác định.

[10] Thông thường, chúng ta nghĩ kiểm thử lỗi là việc dành riêng cho video game. Board game cũng có một loại kiểm thử tương ứng, với mục đích là tìm ra các lỗ hổng trong luật chơi và các ngõ cụt trong gameplay – những khoảng trống trong game mà nhà thiết kế chưa tính tới.

[11] *Kiểm thử nhóm tập trung (Focus Testing)*

[12] Trong một buổi kiểm thử nhóm tập trung, bạn tập hợp những người chơi thuộc nhóm nhân khẩu học của khán giả mục tiêu nhằm xác định mức độ đáp ứng nhu cầu của game đối với họ. Việc này thường được thực hiện cho mục đích tiếp thị, nhưng nếu có sự tham gia của các nhà thiết kế game, nó cũng có thể giúp làm cho game trở nên thú vị hơn đối với nhóm nhân khẩu học cụ thể đó.

[13] *Kiểm thử tính khả dụng (Usability Testing)*

[14] Trong một buổi kiểm thử tính khả dụng, người chơi được giao cho những nhiệm vụ cụ thể để hoàn thành nhằm xem liệu họ có hiểu cách điều khiển game hay không. Việc này được thực hiện thường xuyên trong ngành công nghiệp phần mềm nói chung để đảm bảo một phần mềm dễ học và dễ sử dụng. Video game cũng có thể tận dụng phương pháp này, và kết quả từ kiểm thử tính khả dụng có thể được dùng để thay đổi cơ chế điều khiển hoặc chỉnh sửa các màn chơi đầu tiên nhằm hướng dẫn các thao tác điều khiển đó hiệu quả hơn.

[15] Trong board game, tính khả dụng còn quan trọng gấp bội, bởi không có chiếc máy tính nào phản hồi thao tác nhập liệu của người chơi thay cho bạn cả. Nếu bạn hiểu nhầm cách hoạt động của nhà cửa trong *Monopoly* và đặt chúng lên các ô Khí Vận (Community Chest), game sẽ không ngăn bạn lại. Bằng cách quan sát những người chơi đang cố gắng chơi game của bạn, bạn có thể học được rất nhiều về cách thiết kế các chi tiết vật lý khác nhau của game sao cho chúng dễ dùng và trực quan.

[16] *Kiểm thử cân bằng (Balance Testing)*

[17] Một game vui có thể nhanh chóng trở nên nhàm chán nếu tồn tại một lỗ hổng khai thác nào đó cho phép người chơi bỏ qua hầu hết các lựa chọn thú vị trong game. Nếu chỉ có một chiến thuật duy nhất có thể thắng và mọi chuyện chỉ còn là ai áp dụng chiến thuật đó giỏi hơn, thì game sẽ không thú vị bằng việc có nhiều con đường dẫn đến chiến thắng. Tương tự, nếu một người chơi có lợi thế rõ rệt so với những người khác, điều quan trọng là phải phát hiện ra điều đó để người chơi không cảm thấy game thiếu công bằng. Mục đích của loại kiểm thử này là xác định sự mất cân bằng trong game để nhà thiết kế có thể khắc phục.

[18] *Kiểm thử độ vui (Fun Testing)*

[19] Một game có thể dễ sử dụng, cân bằng và vận hành trơn tru nhưng vẫn chẳng có gì thú vị. Cái “yếu tố vui” khó nắm bắt đó có thể khó mà thiết kế một cách có chủ đích, nhưng khi mọi người chơi game, việc họ có thấy vui hay không lại hiện lên khá rõ ràng. Một số khía cạnh của game có thể vui hơn những khía cạnh khác, vì vậy việc tìm ra phần nào của game cần được giữ nguyên… chứ không chỉ phần nào cần thay đổi, cũng rất quan trọng.

[20] Tất cả các hình thức kiểm thử này đều có một số điểm chung. Các phương pháp thực hành tốt nhất cũng tương tự nhau, nếu không muốn nói là giống hệt. Tất cả đều quan trọng đối với sự thành công của một dự án. Vậy tại sao lại phải phân biệt?

[21] Lý do là mỗi loại phù hợp với những giai đoạn hoàn thiện khác nhau của một dự án. Mỗi loại kiểm thử có mục tiêu riêng, và bạn cần biết mục tiêu của mình là gì trước khi có thể đạt được nó.

[22] ## Trình tự thực hiện

[23] Khi nào bạn nên thực hiện loại playtest nào? Bạn thực hiện chúng theo trình tự nào? Điều này phụ thuộc rất nhiều vào dự án cụ thể của bạn, nên một phần sẽ tuỳ thuộc vào phán đoán của bạn với tư cách là nhà thiết kế. Tuy nhiên, vẫn có một số quy tắc ngón tay cái.

[24] - Ngay từ rất sớm trong dự án, bạn cần đảm bảo dự án sẽ đáp ứng các mục tiêu thiết kế của nó (thường thì “mục tiêu thiết kế” là làm ra một game chơi vui). Kiểm thử độ vui là cần thiết để đảm bảo bạn không tốn hàng đống thời gian xây dựng trên một nền móng sai lầm. Nếu bạn đang làm game cho một thị trường cụ thể, kiểm thử nhóm tập trung cũng có thể được thực hiện ngay ở giai đoạn đầu, đơn giản là để hỏi khán giả mục tiêu xem một game với ý tưởng như vậy có nghe hấp dẫn với họ chút nào không.

[25] - Một khi đã biết mình đang nắm trong tay một thứ có tiềm năng, bạn cần củng cố các cơ chế. Hãy thiết kế toàn bộ game, đảm bảo mọi chi tiết đều được giải quyết ổn thoả. Kiểm thử “lỗi”. (Lưu ý rằng kiểm thử lỗi trong các dự án phần mềm thường được thực hiện liên tục xuyên suốt dự án và tăng dần cường độ về cuối. Tuy nhiên, các game phi kỹ thuật số dễ “gỡ lỗi” hơn, và một “lỗi” có thể làm gián đoạn ngay lập tức buổi playtest, vì vậy điều quan trọng đối với chúng ta là phải có một bộ luật chơi hoàn chỉnh ngay từ đầu quy trình.)

[26] - Khi game đã vui và thiết kế đã hoàn chỉnh, hãy chuyển dần từ kiểm thử độ vui sang kiểm thử cân bằng game. Đảm bảo tất cả các giá trị số học và năng lực của người chơi đều nằm ở mức bạn mong muốn.

[27] - Khi game đã vận hành tốt và cân bằng, ở giai đoạn về cuối, bạn sẽ muốn suy nghĩ nhiều hơn về tính khả dụng của game. Khi thay đổi tính khả dụng, bạn không hề thay đổi bất kỳ cơ chế nào, mà chỉ thay đổi cách các cơ chế đó được thể hiện trực quan tới người chơi. Đây là một bước quan trọng nhưng thường bị bỏ qua. Nếu bạn từng gặp một game mà bạn chỉ có thể học cách chơi thông qua việc được người chơi khác chỉ dẫn (chứ không thể tự đọc luật chơi), đó chính là kiểu thất bại về tính khả dụng mà bạn muốn tránh trong các dự án của mình. Bạn cũng có thể thực hiện thêm kiểm thử nhóm tập trung vào thời điểm này, để đảm bảo chủ đề và các yếu tố hình ảnh của game thu hút được khán giả mục tiêu.

[28] Như tôi đã nói, đây chỉ là những hướng dẫn mang tính định hướng. Chẳng hạn, nếu việc game của bạn được một nhóm nhân khẩu học cụ thể đón nhận nồng nhiệt là cực kỳ quan trọng, bạn có thể sẽ phải thực hiện kiểm thử nhóm tập trung xuyên suốt mọi giai đoạn của dự án. Đừng để trình tự này trở thành ông chủ sai khiến bạn.

[29] ## Các kiểu người playtest khác nhau

[30] Cũng như có nhiều loại kiểm thử khác nhau, có nhiều kiểu người playtest khác nhau. Mỗi kiểu người playtest đều có điểm mạnh và điểm yếu riêng, và một số người sẽ quan trọng hơn đối với một số loại kiểm thử nhất định.

[31] - Chính bạn. Bạn là người playtest giá trị nhất của chính mình. Đừng quên khả năng tự chơi game của bạn một mình. Bạn hiểu game của mình hơn bất kỳ ai.

[32] - Các nhà thiết kế game khác. Nếu bạn đủ may mắn để quen biết cá nhân một số nhà thiết kế game giỏi khác, bạn có thể thực hiện những buổi kiểm thử cực kỳ hữu ích thông qua họ. Họ có khả năng phân tích phê bình game của bạn và đề xuất các giải pháp thiết kế. (Nếu bạn không quen biết nhà thiết kế chuyên nghiệp nào, có lẽ ít nhất bạn cũng có thể liên hệ với các học viên khác của khoá học này.)

[33] - Bạn bè thân, người nhà và người tâm giao. Những người thân thiết sẵn lòng dành thời gian để chơi thử game của bạn rất hữu ích. Họ dễ tiếp cận và có thể thu xếp thời gian như một sự giúp đỡ dành cho bạn. Hãy trân trọng họ, và đừng lạm dụng lòng tốt của họ. Lưu ý rằng những người này có thể không thuộc bất kỳ nhóm nào khác, nên tuy họ rất tốt cho các đợt kiểm thử ban đầu, họ có thể không phù hợp cho các đợt kiểm thử chuyên sâu hơn về lỗi hay cân bằng vì họ có thể không biết phải tìm kiếm điều gì.

[34] - Game thủ dày dạn kinh nghiệm. Những người chơi game lão luyện rất giỏi trong việc tìm ra các lỗ hổng khai thác và chiến thuật áp đảo trong một game, và họ rất phù hợp cho việc kiểm thử cân bằng.

[35] - Người lạ hoàn toàn. Những người thuộc nhóm khán giả mục tiêu của bạn rất phù hợp cho kiểm thử nhóm tập trung và kiểm thử tính khả dụng, và họ đóng vai trò tối quan trọng khi kiểm thử độ vui. Tuy nhiên, việc tìm kiếm họ có thể hơi khó khăn, vì bản tính của đa số chúng ta không quen với việc cứ thế bước tới chỗ một người chưa từng gặp mặt và nhờ họ chơi thử một game. Chúng ta sẽ bàn thêm về vấn đề này trong những tuần tới.

[36] ## Trình tự mức độ thân quen

[37] Nhìn chung, bạn sẽ muốn lần lượt đi qua các nhóm người playtest theo thứ tự từ thân quen nhất đến ít thân quen nhất. Hãy kiểm thử với chính mình trước, sau đó đến bạn bè thân, rồi đến những người quen hữu ích (vì họ là nhà thiết kế, game thủ, hoặc thuộc thị trường mục tiêu), và cuối cùng mới đến người lạ.

[38] Nếu bạn cho người khác xem tác phẩm của mình quá sớm, nhiều khả năng nó vẫn đang ở trạng thái quá thô sơ với hàng loạt khiếm khuyết thiết kế và lỗ hổng trong luật chơi, làm lãng phí thời gian và gây ức chế cho họ, mà bạn thì muốn đối xử với những người playtest của mình tốt hơn thế. Ngoài ra, nếu bạn bắt đầu playtest với người lạ quá sớm trong quy trình, có thể bạn sẽ không nhận được phản hồi hữu ích – chẳng hạn, nếu bản mẫu game của bạn đang ở trạng thái sơ khai với phần hình ảnh và thành phần vật lý thô kệch, những người playtest có thể sẽ mải mê nhận xét về chất lượng tệ hại của các quân cờ đến mức không thể tập trung vào gameplay.

[39] Đến đây, có thể bạn sẽ nảy ra ý định tự mình làm *toàn bộ* việc playtest, để không phải phụ thuộc vào người khác hay phải theo dõi lịch trình của họ. Trên thực tế, nhà thiết kế rồi sẽ trở nên quá gắn bó với chính dự án của mình và quá quen thuộc với các hệ thống của game đến mức họ có thể bỏ sót một số khiếm khuyết cực kỳ hiển nhiên. Nếu bạn giữ nguyên một nhóm người playtest đủ lâu, họ cũng sẽ mắc phải vấn đề tương tự. Bạn cần liên tục đưa vào những góc nhìn mới mẻ để quan sát game của mình xuyên suốt dự án.

[40] ## Chơi một mình

[41] Trong giai đoạn đầu của việc playtest, khi bạn đang tự chơi game một mình, đây là một số điều bạn nên tìm kiếm:

[42] *Game có đáp ứng các mục tiêu thiết kế của bạn không?*

[43] Nó có vui không, ít nhất là đối với bạn? Tuy phần lớn thời gian bạn không phải là người playtest lý tưởng để đánh giá mức độ hiệu quả, nhưng nếu ngay cả bạn còn không thấy vui thì hầu hết những người khác có lẽ cũng sẽ không thấy vui.

[44] *Có lỗ hổng nào trong luật chơi không?*

[45] Một “lỗ hổng” (hole) là tình huống mà luật chơi đơn giản là không nói rõ phải tiếp tục như thế nào. Ví dụ, có thể một trong các luật của bạn quy định rằng quân đội của người chơi này có thể tấn công quân đội của người chơi khác, nhưng bạn lại chưa có luật để phân định kết quả cuộc tấn công đó. Chuyện gì sẽ xảy ra trong trường hợp này? Trên thực tế, điều xảy ra là người chơi sẽ ngồi thừ ra chờ đợi trong khi nhà thiết kế vắt óc nghĩ xem phải làm gì!

[46] Lấy ví dụ, hãy xem xét bộ luật chơi sau cho trò Cờ Ca-rô (Tic-Tac-Toe) chơi trên bàn cờ ô vuông 4×4:

[47] - Số người chơi: 2

[48] - Mục tiêu: Tạo thành một đường thẳng gồm các ký hiệu của mình.

[49] - Thiết lập: Vẽ một lưới ô vuông 4×4.

[50] - Diễn biến ván chơi: Đến lượt mình, hãy đặt ký hiệu của bạn (“X” hoặc “O”) vào một ô trống.

[51] - Phân định thắng thua: Nếu một trong hai người chơi trong lượt của mình có một hàng bốn ký hiệu giống nhau nằm trên một đường thẳng (ngang, dọc hoặc chéo), người đó thắng.

[52] Nếu bạn thử chơi game này chỉ bằng cách làm theo đúng luật chơi, bạn sẽ nhanh chóng nhận ra mình thậm chí còn chẳng thể bắt đầu – chẳng có chỗ nào nói người chơi nào cầm quân X hay O, hay ai là người đi lượt đầu tiên! Để sửa lỗi này, bạn sẽ phải bổ sung quy định để xử lý tình huống đó. Ví dụ:

[53] Thiết lập: Vẽ một lưới ô vuông 4×4. Chọn một người chơi đi trước, người này được giao ký hiệu “X”. Người chơi còn lại được giao ký hiệu “O”.

[54] *Có ngõ cụt nào không?*

[55] Một “ngõ cụt” (dead end) là một trạng thái game mà ở đó không có cách nào để tiếp tục ván chơi nữa, nhưng ván chơi vẫn chưa được phân định kết cục. Hãy xem xét bộ luật *4×4 Tic-Tac-Toe* đã chỉnh sửa ở trên. Giả sử cả hai người chơi điền kín tất cả các ô trên bàn cờ mà không ai giành chiến thắng. Tại thời điểm này, ván chơi không thể tiếp tục, vì luật quy định người chơi phải đặt ký hiệu của mình vào một ô trống. Không còn ô trống nào cả, nên người chơi không thể thực hiện lượt đi. Nhưng cũng không có sự phân định thắng thua nào, vì chưa người chơi nào thắng. Trong trường hợp này, một luật mới sẽ phải được thêm vào (chẳng hạn: trong phần phân định thắng thua, nếu không người chơi nào có thể thực hiện nước đi hợp lệ và chưa có ai thắng, thì ván chơi kết thúc với tỷ số hoà).

[56] *Có luật chơi nào chưa rõ ràng không?*

[57] Việc chúng ta mặc nhiên coi những gì nằm sẵn trong đầu mình là điều hiển nhiên, đến mức thường quên viết chúng xuống luật chơi, là chuyện rất tự nhiên. Hãy thử rà soát lại luật chơi của bạn và xem có điều gì mà bạn đang ngầm hiểu nhưng người chơi của bạn có thể sẽ không hiểu hay không.

[58] *Có lỗ hổng khai thác luật chơi nào quá lộ liễu không?*

[59] Có chiến thuật độc tôn nào giúp thắng game một cách dễ dàng không? Hãy cố tìm ra nó. Tự mình tìm ra và sửa nó sẽ đỡ ngượng ngùng hơn nhiều so với việc để những người playtest phát hiện ra (hoặc tệ hơn nữa, là người chơi của bạn phát hiện ra *sau khi* bạn đã phát hành game). Sự thiếu rõ ràng và các lỗ hổng khai thác thường khó nhận ra trong chính game của bạn; suy cho cùng, bạn đã cố thiết kế game này để nó không có vấn đề gì mà. Dù vậy, hãy nỗ lực một cách trung thực, và đôi khi bạn sẽ được đền đáp bằng việc phát hiện và sửa lỗi từ sớm (điều này giúp tiết kiệm *rất nhiều* thời gian về lâu dài, cho bạn thêm thời gian để lặp và cải tiến các phần khác trong thiết kế của mình).

[60] Có thể bạn nghĩ rằng việc tìm kiếm lỗ hổng khai thác là việc để làm sau trong dự án khi cân bằng game. Đôi khi đúng là như vậy. Đó là vấn đề về mức độ. Nếu một lỗ hổng khai thác mạnh *đến mức* và lộ liễu *đến mức* nó ngăn cản các buổi playtest mang lại cho bạn thông tin thực chất về game, hãy sửa nó ngay bây giờ.

[61] ## Những khó khăn khi tự playtest một mình

[62] Có một vài thứ rất khó để kiểm thử một mình:

[63] - Các game nhiều người chơi thời gian thực, chẳng hạn như những game mà bạn phải đập tay lên lá bài hoặc hô đáp án nhanh hơn đối thủ.

[64] - Các game thông tin ẩn, nơi mỗi người chơi nắm giữ thông tin mà chỉ riêng họ biết và việc giữ bí mật thông tin đó với đối thủ là rất quan trọng.

[65] - Các game giao dịch, đàm phán và đấu giá, nơi mỗi người chơi phải định giá một vật phẩm, và những người chơi khác nhau có thể định giá mọi thứ khác nhau (và đặc biệt là khi người chơi có thể cố tình thổi giá lên cao hoặc đẩy chi phí của một vật phẩm trong phiên đấu giá chỉ để buộc đối thủ phải trả nhiều tiền hơn).

[66] Đối với hai loại sau, bạn vẫn có thể tự chơi được, bằng cách đơn giản là giới hạn hành động của mình trong phạm vi những gì bạn nghĩ mình sẽ làm nếu ở vào hoàn cảnh của từng người chơi, khi chỉ biết những gì họ có thể biết một cách hợp lý. Một số người thấy việc này khó khăn hơn những người khác.

[67] Câu trả lời đơn giản nhất ở đây là, vì mục đích của dự án này, đừng sử dụng những cơ chế mà bạn không thể tự kiểm thử một mình. Phương án thay thế là mời thêm một hoặc hai người chơi khác tham gia sớm chỉ riêng trong trường hợp này, sau khi bạn đã tự mình đẩy mọi thứ đi xa nhất có thể.

[68] ## Hãy để nó tự lớn lên

[69] Các nhà thiết kế dày dạn kinh nghiệm thường nói về việc một game “tự tạo ra chính nó” – cứ như thể game có sự sống riêng, và nhà thiết kế chỉ đơn thuần là người dẫn dắt nó chứ không phải người tạo ra nó. Thoạt nhìn, điều này nghe thật kỳ lạ bởi thực tế, cái game chỉ nằm yên ở đó và chẳng làm gì cả trừ khi nhà thiết kế chơi nó hoặc thay đổi nó. Chuyện gì đang diễn ra ở đây vậy?

[70] Tôi nghĩ điều *thực sự* đang diễn ra là việc sáng tạo một game là một quá trình học hỏi. Bạn có thể có một vài hình dung về nơi bạn muốn game của mình đi tới, nhưng phiên bản cuối cùng có thể sẽ rất khác so với những gì bạn hình dung ban đầu. Lý do nó thay đổi là vì lúc mới bắt đầu, bạn chưa biết nhiều về game của mình. Bạn có một vài ý tưởng cơ bản, nhưng bạn thực sự chưa biết các cơ chế sẽ tương tác với nhau ra sao, hay các động lực (dynamics) và thẩm mỹ thực tế sẽ như thế nào. Khi playtest, bạn học được nhiều hơn về cách các hệ thống trong game đang vận hành. Khi đã hiểu ra, bạn sẽ có khả năng dự đoán tốt hơn những tác động mà các thay đổi sẽ gây ra lên hệ thống.

[71] Tuy nhiên, ngay lúc này, bạn chưa có kinh nghiệm đó… ít nhất là chưa có với *game này*. Tự playtest một mình là hành động khám phá đầu tiên của bạn. Trong quá trình khám phá, có thể bạn sẽ cảm thấy như thể game của mình *muốn* phát triển theo một hướng đi mới, cứ như nó có sự sống riêng vậy. Nếu bạn cảm thấy điều đó, hãy cứ lắng nghe game của mình. Hãy xem quá trình khám phá sẽ đưa bạn đến đâu.

[72] ## Bài chơi về nhà

[73] Vì tính chất công việc ở giai đoạn này là làm một mình, bạn không cần phải đăng bất cứ thứ gì lên diễn đàn. Hãy làm việc một mình cho đến Thứ Hai, thời điểm chúng ta sẽ bắt đầu mời người khác tham gia.

[74] Trước **12 giờ trưa giờ GMT, Thứ Hai ngày 10 tháng 8**, hãy **tạo một bản mẫu có thể chơi được** cho game của bạn. Bạn có thể thấy việc xem lại [mục nói về làm bản mẫu ở Level 4](https://gamedesignconcepts.wordpress.com/2009/07/09/level-4-the-early-stages-of-the-design-process/) là hữu ích. Hãy nhớ rằng bạn có thể làm ra một bản mẫu trong khoảng 15 phút – nó không cần phải đẹp và thậm chí chưa cần phải hoàn chỉnh (ngay lúc này), nhưng nó cần đạt tới mức bạn có thể ngồi xuống và tự chơi một mình.

[75] Sau đó, hãy **tự chơi game đó một mình**, ít nhất một lần. Trong cuốn sổ tay ý tưởng của bạn, hãy ghi lại bất kỳ vấn đề nào bạn gặp phải hoặc những câu hỏi nảy sinh. Tin tôi đi, bất kể những thứ cần sửa có hiển nhiên đến đâu, bạn sẽ quên sạch chúng nếu không viết ra.

[76] Cuối cùng, hãy **viết ra luật chơi** một khi game của bạn ít nhất đã phần nào chơi được. Việc này cũng là để bạn tự tham chiếu, kẻo bạn lại quên mất.
