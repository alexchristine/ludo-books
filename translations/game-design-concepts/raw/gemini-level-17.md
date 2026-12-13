# Level 17: Giao diện người dùng

Nguồn: [https://gamedesignconcepts.wordpress.com/2009/08/24/level-17-user-interfaces/](https://gamedesignconcepts.wordpress.com/2009/08/24/level-17-user-interfaces/) (Ian Schreiber, CC BY 3.0)

[1] Nếu bạn đã đi được tới chặng này, hy vọng game của bạn đang tiến triển suôn sẻ và bạn cũng sắp bước vào những giai đoạn thiết kế cuối cùng. Có thể bạn vẫn còn cám dỗ muốn chỉnh sửa thêm phần cơ chế, nhất là khi quỹ thời gian dành cho Dự án Thiết kế khá eo hẹp, nhưng lúc này tôi muốn bạn chốt lại ở một phiên bản ít nhất là “đủ tốt” để còn trải nghiệm các bước thiết kế về sau.

[2] Khi phần cơ chế đã hoàn thiện và game đã chơi được, cân bằng cũng như đạt các mục tiêu thiết kế đề ra, việc cuối cùng cần làm là tính xem sẽ dựng phiên bản hoàn chỉnh như thế nào. Chuyện này không đơn giản chỉ là vẽ vài bức minh hoạ cho lá bài và bàn cờ rồi gửi đi in. Có một số điểm cần cân nhắc về giao diện người dùng cho game của bạn, và hôm nay chúng ta sẽ bàn về những điều đó.

[3] **Bài đọc / Video tham khảo**

[4] Hãy đọc và xem những nội dung sau:

[5] - *Challenges for Game Designers*, Chương 16 (Creating a User Interface)

[6] - *[Cooperation and Engagement](http://www.youtube.com/watch?v=cdTVcFo2EQw)*, một buổi nói chuyện công nghệ tại Google của nhà thiết kế game Matt Leacock. Video này thực chất xâu chuỗi lại rất nhiều khái niệm mà chúng ta đã trao đổi xuyên suốt khoá học, từ các mức độ khó và trạng thái dòng chảy (flow) cho tới quy trình lặp rồi cốt truyện game, đồng thời giúp củng cố những khái niệm đó thông qua ví dụ cụ thể là *Pandemic*, một trong những tựa hobby game bán chạy nhất năm ngoái. Nhưng điều tôi thực sự muốn bạn chú ý là cách Matt trình bày quá trình làm việc lặp lại của anh ấy trên chính thiết kế của các thành phần game, chẳng hạn như cách anh xác định hình dáng, chiều đặt và màu sắc của các lá bài. Phần nói chuyện chính chỉ dài 30 phút, dù ở cuối có thêm 20 phút hỏi đáp với khán giả.

[7] **Giao diện người dùng là gì?**

[8] Thông thường, khi nhắc tới thuật ngữ **giao diện người dùng** (hay **UI**), ta hay nghĩ đến các ứng dụng phần mềm. Thuật ngữ này chỉ những phần của phần mềm tương tác trực tiếp với con người. Nó bao gồm những thứ như người dùng có các lựa chọn nào tại một thời điểm bất kỳ, các lựa chọn đó được hiển thị trên màn hình máy tính ra sao, cũng như các tương tác vật lý (chuột/bàn phím, tay cầm chơi game, v.v.). Nhìn chung, với video game, UI được chia làm hai phần: **đầu vào** (tức cách người chơi ra lệnh cho game) và **đầu ra** (cách game truyền đạt kết quả của những hành động đó cùng các khía cạnh khác của trạng thái game tới người chơi).

[9] Thế còn nếu bạn đang làm một game phi kỹ thuật số thì sao? Có UI không? Tất nhiên là có – và nếu có khác biệt, thì việc làm cho đúng còn quan trọng hơn nữa, bởi bạn không có máy tính tự động thực thi luật chơi giúp. Nếu người chơi không hiểu luật chơi của một game phi kỹ thuật số, lựa chọn duy nhất thường chỉ là nghỉ chơi. Là nhà thiết kế game, điều cuối cùng bạn muốn thấy là phần cơ chế xuất sắc cùng trải nghiệm chơi được chăm chút kỹ lưỡng của mình bị phá hỏng chỉ vì một vấn đề ở giao diện.

[10] Trong các game phi kỹ thuật số, UI chính là bản thân các thành phần của game, bởi chúng vừa là cách bạn tương tác với game (thông qua việc thao tác các mẩu phụ kiện game) vừa là cách bạn nhận phản hồi (bằng việc quan sát trạng thái game). Vì vậy, điều chúng ta thực sự bàn hôm nay chính là thiết kế các thành phần hoàn chỉnh cho game của bạn.

[11] **Thiết kế giao diện người dùng**

[12] Điều gì khiến một UI tốt hơn một UI khác? Ta thường nói tới hai yếu tố:

[13] - Tính dễ sử dụng. Nếu bạn đã biết mình muốn làm gì, thì việc thực hiện đúng thao tác mong muốn đó nhanh và dễ tới mức nào?

[14] - Tính dễ học. Nếu bạn mới tiếp cận game, thì việc nhận ra mình được phép làm gì và những thông tin nào đang hiển thị cho mình dễ tới mức nào?

[15] Trên thực tế, giữa hai yếu tố này thường có sự đánh đổi. Chẳng hạn, trên máy tính, sự hiện diện của các “phím tắt” đặc biệt (những tổ hợp phím Shift/Alt/Ctrl/Cmd và tương tự) giúp tiết kiệm thời gian nhờ cho phép thực hiện nhanh gọn các tác vụ phổ biến như lưu tệp hoặc chuyển đổi giữa các ứng dụng. Nhưng nếu đó là cách *duy nhất* để thực hiện tác vụ (như ở một số trình soạn thảo văn bản đời cũ vốn không có thanh menu), thì ứng dụng sẽ rất khó làm quen trong lần đầu sử dụng.

[16] Trong board game, bạn cũng thường bắt gặp sự đánh đổi này ở cách trình bày thông tin. Biểu đồ, bảng biểu, từ khoá, ký hiệu đặc biệt và biểu tượng – tất cả những thứ này giúp người chơi đã có kinh nghiệm nắm bắt tóm tắt trạng thái game nhanh hơn nhiều, nhưng lại có thể gây rối và làm nản lòng người chơi mới vốn chưa biết chúng mang ý nghĩa gì. Giải pháp ngược lại, viết mọi thứ ra đầy đủ bằng câu chữ dài dòng, giúp người chơi mới thấy ngay tác dụng của từng thứ… nhưng đồng thời lại kéo dài thời gian chơi đối với những người đã nắm rõ luật chơi và không cần phải đọc lại toàn bộ nội dung đó trên từng lá bài.

[17] Đôi khi bạn có thể kết hợp cả hai. Các ứng dụng phần mềm hiện đại vừa có phím tắt *vừa* có các mục trên menu, thậm chí một số còn có chế độ “người mới bắt đầu” giúp ẩn bớt các tính năng nâng cao để giữ menu gọn nhẹ, giúp phần mềm dễ học hơn hẳn. Các card game như *Magic: the Gathering* vừa dùng từ khoá, vừa giải thích chính những từ khoá đó trong ngoặc đơn cho những người chơi chưa biết nghĩa của từ khoá.

[18] Hãy rà soát lại toàn bộ cơ chế trong game của bạn và những gì người chơi phải làm để tuân theo chúng. Có chỗ nào câu chữ của bạn có thể viết rõ ràng hơn cho người chơi lần đầu không? Có tình huống nào khiến những người đã quen game của bạn cảm thấy họ đang phải ghi chép sổ sách quá nhiều, hoặc phải thực hiện lặp đi lặp lại nhiều bước máy móc mà lẽ ra có thể tinh gọn trải nghiệm đi không?

[19] **Hai mô hình về tính khả dụng**

[20] Trong lĩnh vực tính khả dụng của ứng dụng máy tính, có hai khái niệm liên quan mật thiết với nhau: **mô hình người dùng** và **mô hình chương trình**. Mô hình người dùng là cách người dùng (tức người chơi) nghĩ rằng mọi thứ nên vận hành. Mô hình chương trình là cách phần mềm *thực sự* vận hành. (Trong các game phi kỹ thuật số, bạn có thể hình dung “mô hình chương trình” là bộ luật chơi thực tế đúng như ý đồ của nhà thiết kế, còn mô hình người dùng là những gì người chơi *nghĩ* rằng luật chơi quy định.)

[21] Vấn đề nằm ở chỗ này. **Mô hình chương trình luôn đúng.** Nếu mô hình người dùng và mô hình chương trình khớp với nhau, sẽ chẳng có rắc rối gì. Nếu hai mô hình khác nhau, người chơi sẽ thực hiện một hành động, kỳ vọng một kết quả xảy ra, nhưng thứ diễn ra thực tế lại là chuyện khác. Với game máy tính, điều này dẫn tới sự ức chế, và các nhà phê bình sẽ nhận xét rằng game có “điều khiển kém” (thường là mà không hiểu thấu đáo nguyên nhân vì sao).

[22] Trong board game, nếu mô hình của người chơi và mô hình “chương trình” khác nhau, người chơi đơn giản là sẽ chơi sai luật. Đôi khi, điều này đồng nghĩa với việc người chơi có một trải nghiệm dưới chuẩn, bởi vài khía cạnh của game sẽ tạo cảm giác mất cân bằng. Những lúc khác, người chơi vẫn thấy vui vẻ bình thường, nhưng về sau khi họ chơi cùng *những người chơi khác* vốn đang chơi đúng luật thì sẽ nổ ra tranh cãi về luật chơi.

[23] **Thay đổi mô hình người dùng**

[24] Việc bắt gặp sự lệch pha giữa mô hình người dùng và mô hình chương trình trong lúc playtest là chuyện rất phổ biến. Biểu hiện của nó như sau: ở nhóm playtest nào cũng vậy, người chơi luôn làm *sai* một thao tác cụ thể nào đó ngay trong lần đầu tiên. Điều này cho thấy đang có vấn đề về tính dễ học.

[25] Một trường hợp nghiêm trọng hơn là vấn đề về tính dễ sử dụng ở UI của game. Biểu hiện của nó thế này: một hoặc nhiều người chơi vô tình làm sai một điểm trong luật chơi. Bạn chỉ ra cho họ thấy, và họ sửa lại hành vi của mình. Nhưng rồi họ lại quên, và họ *lại làm sai tiếp* ở lượt kế tiếp. Rồi lượt sau nữa. Và lượt sau nữa. Thế là những người chơi của bạn xin lỗi bạn vì cứ làm sai mãi, và họ cảm thấy mình thật ngốc nghếch.

[26] Trong những tình huống như vậy, lý tưởng nhất là thay đổi được mô hình người dùng. Tức là bạn muốn thay đổi kỳ vọng hoặc hành động của người chơi sao cho khớp với mô hình “đúng” của chính game đó. Tiếc rằng trên thực tế, điều này gần như bất khả thi. Con người vốn là sinh vật của thói quen. Chúng ta xây dựng những mô hình tư duy phức tạp về thế giới xung quanh và phụ thuộc rất lớn vào các mô hình ấy. Thay đổi một mô hình là quá trình chậm chạp đòi hỏi nỗ lực lớn từ phía cá nhân, mà hầu hết mọi người sẽ không bỏ ra từng ấy công sức cho game của bạn đâu.

[27] Để minh hoạ điều này trong các lớp học của mình, tôi thường kể câu chuyện về thiết kế của một chiếc máy bay tiêm kích. Ngày xưa, quân đội nhận thấy một dòng máy bay cụ thể có tỷ lệ phi công phóng ghế thoát hiểm ngoài ý muốn cao hơn hẳn mức trung bình (tức là ghế phóng của phi công bị kích hoạt khi phi công không hề có ý định đó). Xét tới chi phí của máy bay quân sự, mỗi lần sự cố như vậy xảy ra đều cực kỳ tốn kém, nên họ huy động rất nhiều kỹ sư nghiên cứu xem tại sao ghế lại tự phóng, nhưng không tìm ra bất kỳ lỗi cơ khí hay điện tử nào. Cuối cùng, có người nảy ra ý tưởng sáng suốt là kiểm tra xem những phi công vô tình phóng ghế ấy từng được huấn luyện trên loại máy bay nào. Hoá ra trong mọi trường hợp, họ đều từng tập lái trên một mẫu máy bay mà vị trí cần ga và nút điều khiển ghế phóng bị đặt ngược nhau! Thế nên, khi các phi công bước lên chiếc máy bay mới này, họ đã hình thành sẵn trong đầu mô hình tư duy về vị trí của toàn bộ bảng điều khiển, và dù có huấn luyện trên máy bay mới bao nhiêu đi nữa cũng không thể thay đổi được thói quen đó.

[28] **Xác định mô hình người dùng**

[29] Được rồi, vậy là ta không thể thay đổi mô hình người dùng. Điều đó có nghĩa là nếu phát hiện sự lệch pha giữa mô hình người dùng và game, bạn nên chỉnh sửa giao diện của game sao cho nó khớp với mô hình người dùng, hoặc thay đổi giao diện đủ khác biệt để kích hoạt một mô hình người dùng *khác*. Nhưng ngay từ đầu làm sao bạn biết được mô hình người dùng là gì?

[30] May mắn thay, việc này khá dễ làm. Cách đơn giản nhất là hỏi. Hãy tìm những người hay chơi các game tương tự với game bạn đang làm. Đặt ra cho họ một tình huống, rồi hỏi họ nghĩ game sẽ vận hành ra sao (hoặc họ sẽ hoàn thành một tác vụ nào đó như thế nào, hay bất cứ điều gì bạn đang muốn tìm hiểu) nếu phải đoán. Chỉ cần hỏi vài người, một sự đồng thuận rõ rệt sẽ nhanh chóng lộ diện.

[31] Một cách khá dễ khác để nhận diện mô hình người dùng là playtest. Hãy quan sát khi mọi người đang chơi game và ghi chú lại những lúc họ làm sai điều gì đó.

[32] Cuối cùng, nếu mô hình trong game của bạn quá phức tạp và không tự nhiên, nhiều khả năng nó đã sai. Khi mọi yếu tố khác ngang nhau, con người luôn mặc định sự đơn giản.

[33] **Rốt cuộc thì đó là trách nhiệm của ai?**

[34] Trong một số trường hợp, có thể bạn sẽ tự hỏi liệu các vấn đề về tính khả dụng có thực sự là chuyện của mình với tư cách nhà thiết kế game hay không. Suy cho cùng, nếu bạn tạo ra một game hay và cung cấp bộ luật chơi đầy đủ, chính xác, chẳng phải trách nhiệm của người chơi là phải, bạn biết đấy, *đọc luật và làm theo* sao? Nếu họ chơi sai game của bạn, sao lại là lỗi của *bạn*? Một số người vốn dĩ chậm hiểu hoặc bất cẩn, và hẳn là một nhà thiết kế tài năng không nên phải chịu trách nhiệm thay cho những người này. Đúng không?

[35] Chà, trước hết, chưa chắc đó đã là lỗi của người chơi. Có thể họ được người khác truyền miệng luật lại. Có thể họ đang ở trong một môi trường nhiều xao nhãng nên không thể dồn toàn bộ sự chú ý vào luật chơi. Có thể họ còn không *có* bản luật; biết đâu họ mua lại game cũ và tờ luật đã bị thất lạc. Ngôn ngữ viết luật có thể không phải tiếng mẹ đẻ của họ. Có vô vàn lý do khiến một người hoàn toàn thông minh và tỉnh táo vẫn gặp khó khăn. Vì vậy, đừng vội gạt bỏ những người này như thể họ không đáng để bạn bận tâm.

[36] Thứ hai, hầu hết các lỗi về tính khả dụng *tạo cảm giác* như sai sót từ phía người dùng (người chơi), nhưng *thực chất* lại là vấn đề về UI hoàn toàn có thể sửa được. Hãy thử nghĩ mà xem: nếu game của bạn dễ sử dụng hơn, nó sẽ không *để* người chơi mắc lỗi. Là nhà thiết kế, hãy nhận lấy trách nhiệm về tính khả dụng cho game của mình, rồi bạn sẽ thấy người chơi học luật nhanh hơn, ít mắc lỗi hơn và nhìn chung có trải nghiệm vui hơn.

[37] **Xây dựng một UI tốt**

[38] Giờ ta đã biết cách nhận diện một UI tệ, vậy làm thế nào để thiết kế một UI tốt? Nhìn chung, một UI tốt làm được hai việc:

[39] - Nó làm đúng điều mà người dùng nghĩ nó sẽ làm; và

[40] - Nó đưa ra phản hồi để người dùng *biết* nó vừa làm gì.

[41] Nếu game không làm đúng điều người chơi nghĩ, đó là vấn đề mô hình người dùng không khớp với mô hình của game như chúng ta đã bàn. Nhưng còn một khía cạnh nữa khi thiết kế UI: cung cấp cho người chơi phản hồi tức thì để họ biết thao tác mình vừa làm là đúng (và trong trường hợp hy hữu họ làm sai, họ sẽ lập tức *nhìn thấy* là mình sai và hiểu tại sao).

[42] Đây là một cách nhìn khác về những gì một UI tốt thực hiện:

[43] - Khiến việc làm đúng trở nên dễ dàng; và

[44] - Khiến việc làm sai trở nên khó khăn.

[45] Lấy một ví dụ: giả sử bạn có một board game với nhiều loại token khác nhau. Có thể bạn có một bộ quân đánh dấu để theo dõi điểm số của người chơi, dùng trên đường tính điểm chạy quanh mép bàn cờ. Có thể bàn cờ có một bản đồ chia thành các tỉnh, và người chơi có các đơn vị quân sự đặt vào từng tỉnh. Có thể còn có một thị trường chung với hàng hoá để mua bán, cùng một thanh đo riêng cho từng loại hàng hoá nhằm hiển thị mức giá hiện tại của nó.

[46] Sẽ rất dễ nhầm lẫn tất cả đống phụ kiện game khác nhau này. Nhưng điều gì xảy ra nếu mỗi loại token có kích thước và hình dáng riêng, và mỗi ô trên bàn cờ đều khớp với hình dáng của loại token dùng tại đó? Bỗng nhiên, người chơi sẽ dễ dàng nhận ra ngay rằng các token hình vuông nhỏ phải đặt lên các ô vuông nhỏ của đường tính điểm, các quân đánh dấu hàng hoá hình ngôi sao thì đặt vào các ô hình ngôi sao trên thanh giá hàng hoá, cứ thế tiếp tục.

[47] Làm sao người chơi nhớ được cách điều chỉnh giá trị hàng hoá trên mỗi thanh đo? Một bảng tóm tắt luật in ngay trên bàn cờ sát cạnh các thanh đo sẽ giúp họ dễ nhớ. Thế còn cách phân giải giao tranh thì sao? Sức mạnh, chỉ số và kỹ năng của đơn vị có thể được in trực tiếp lên chính quân cờ đơn vị quân sự đó, còn phần luật còn lại có thể tóm tắt trên bàn cờ hoặc trên một thẻ tra cứu nhanh hay bảng trợ giúp người chơi phát cho từng người ngay đầu ván.

[48] Khi bắt tay vào thiết kế UI, đây là quy trình bạn có thể áp dụng:

[49] - Đầu tiên, lập danh sách các tác vụ mà người chơi cần thực hiện trong game. Làm cho việc thực hiện các tác vụ đó trở nên dễ dàng.

[50] - Thứ hai, đặc biệt chú ý tới những tác vụ *phổ biến* nhất, những việc người chơi phải làm đi làm lại. Độ khó và độ phức tạp của một tác vụ nên tỷ lệ thuận với mức độ hiếm gặp của nó.

[51] - Lặp qua quá trình playtest.

[52] **Sử dụng màu sắc**

[53] Màu sắc là một công cụ tuyệt vời để truyền tải thông tin tới người chơi nếu được dùng khéo léo. Nó rất hiệu quả: màu sắc không chiếm thêm diện tích trên thành phần game, bởi bản thân thành phần đó đã nằm sẵn ở đó rồi; tất cả những gì bạn làm chỉ là tô màu cho nó. Dưới đây là một vài mẹo nhanh gọn để cân nhắc việc dùng màu trong game của bạn:

[54] - Những màu mà mắt người bình thường nhận diện dễ nhất là đỏ và xanh lá, tiếp theo là xanh dương. Các màu này có xu hướng nổi bật hơn… điều này có thể tốt để thu hút sự chú ý, nhưng lại dễ gây mỏi mắt nếu bạn dùng các màu tươi có độ bão hoà tối đa.

[55] - Đừng chỉ dựa vào mỗi màu sắc; một tỷ lệ không nhỏ khán giả của bạn mắc chứng mù màu ở một mức độ nào đó. Hãy thay đổi cả cường độ sáng tối của màu (sao cho chẳng hạn khi chụp bằng máy ảnh đen trắng, bạn vẫn thấy được sự khác biệt), và kết hợp sử dụng các hình dáng khác nhau bên cạnh màu sắc khác nhau. Việc phân biệt các thành phần theo nhiều cách (khác hình dáng, khác màu sắc, v.v.) sẽ khiến sự khác biệt giữa chúng trở nên *cực kỳ rõ ràng*.

[56] - Sử dụng màu sắc nhất quán. Nếu bạn dùng một màu cho nhiều thứ trong game, những thứ đó nên có mối liên hệ với nhau. Chẳng hạn, một số board game tôi từng chơi có (ví dụ) năm loại tài nguyên khác nhau, mỗi loại mang một màu; nhưng mỗi người chơi *cũng* có một màu riêng, và một số màu người chơi lại trùng với màu tài nguyên, dù giữa người chơi màu xanh lá và tài nguyên màu xanh lá chẳng có liên quan gì tới nhau. Kiểu thiết kế này có thể khiến người chơi bối rối, tưởng nhầm rằng một loại tài nguyên nào đó thuộc quyền sở hữu của đối thủ trong khi thực tế không phải vậy.

[57] **Thêm một số mẹo thiết kế UI**

[58] Không theo thứ tự cụ thể nào:

[59] - Tự động hoá hoặc loại bỏ các tác vụ không chứa đựng quyết định có ý nghĩa, nếu có thể. Mỗi cú nhấp chuột hay lần bấm phím trong video game, hay mỗi lần đổ xúc xắc hoặc lật bài trong board game, đều nên gắn với việc người chơi đang làm một điều gì đó thú vị đối với họ. Nếu người chơi trước tiên phải làm cả tá việc bảo trì lặt vặt chỉ để đổi lấy đặc quyền được đưa ra những quyết định thú vị về sau, hãy xem bạn có thể làm gì để tinh giản bớt những phần nhàm chán đó.

[60] - Sử dụng ẩn dụ thị giác. Chúng giúp làm rõ ngay lập tức một vật thể đại diện cho cái gì. Nếu người chơi của bạn điều khiển một nhóm quân cờ tượng trưng cho con người, việc dùng quân cờ hình người sẽ rõ ràng hơn nhiều so với dùng các khối lập phương bằng gỗ. Hãy so sánh các hình quân cờ dưới đây. Mỗi loại mang lại một hiệu ứng rất khác nhau về cách người chơi nhìn nhận nó.

[61] - Tương tự, nếu bạn dùng biểu tượng trong game để đại diện cho các kỹ năng nhất định, hãy chọn những biểu tượng trông giống với khái niệm mà chúng đang đại diện (nếu có thể).

[62] - Nhất quán với các game cùng thể loại. Trong một game RPG, trái tim màu đỏ nhiều khả năng mang nghĩa là sinh lực hoặc điểm máu, còn giọt nước màu xanh dương thường đại diện cho mana hoặc năng lượng phép thuật. Tại sao? Vì mọi người đều làm như vậy, và người chơi của bạn sẽ mặc định rằng bạn cũng làm theo cách đó.

[63] - **Đừng** chỉ tặc lưỡi “chà, chỗ này hơi khó hiểu, nên ta sẽ giải thích trong sách hướng dẫn”. Hãy nhớ rằng người chơi của bạn có thể không có sách hướng dẫn và cũng có thể họ sẽ chẳng đọc nó. Hãy cố gắng làm cho UI đủ trực quan để game của bạn thậm chí không *cần* tới sách hướng dẫn.

[64] **Bài học rút ra**

[65] Mang lại cho game một UI tốt là một kỹ năng tách biệt với thiết kế hệ thống cốt lõi, nhưng đó là kỹ năng rất quan trọng cần học. Hãy nhớ rằng, cũng như phần lớn nội dung trong khoá học này, thiết kế UI là một lĩnh vực khổng lồ và chúng ta mới chỉ chạm tới những điều cơ bản nhất. Có cả những khoá học riêng (và thậm chí cả chuyên ngành đại học) dành trọn cho UI, chưa kể hàng trăm đầu sách, và tôi khuyến khích bạn tìm đọc thêm các nguồn tài liệu này sau khi khoá học kết thúc.

[66] **Đọc thêm**

[67] Có rất nhiều cuốn sách hay viết về thiết kế UI. Nếu chủ đề này khiến bạn hứng thú, tôi gợi ý cuốn *Design of Everyday Things* của Donald Norman, cuốn sách đi sâu phân tích cách thiết kế của những thứ đơn giản như cánh cửa hay cái bếp lò cũng có thể sai lầm thảm hại ra sao… kèm theo những bài học có thể áp dụng trực tiếp vào game, cả kỹ thuật số lẫn phi kỹ thuật số. Ngoài ra, để tìm hiểu các cách trình bày dữ liệu game cho người chơi một cách hiệu quả và sáng tạo, tôi gợi ý bất kỳ cuốn nào trong bộ sách của Edward Tufte: *The Visual Display of Quantitative Information*, *Envisioning Information*, và *Visual Explanations*.

[68] Nếu bạn chủ yếu quan tâm tới video game, có vô số nguồn tài liệu xuất sắc về UI trên máy tính nhiều đến mức khó mà liệt kê hết ở đây. Nếu bạn có nguồn yêu thích nào của riêng mình, hãy để lại bình luận trên bài blog này, hoặc đăng lên Twitter kèm thẻ #GDCU.

[69] **Bài chơi về nhà**

[70] Bài chơi về nhà tiếp nối từ tuần trước là sắp xếp một buổi playtest mù, và cần hoàn thành chậm nhất vào thứ Năm tuần này (27 tháng 8). Hãy tiếp tục thực hiện việc này nếu bạn chưa làm xong.

[71] Nhiệm vụ còn lại của bạn, cũng trước thứ Năm tuần này, là phân tích phản biện game của mình **dưới góc độ giao diện người dùng**. Hãy nghĩ về các buổi playtest từ trước tới nay, xem người chơi đã gặp rắc rối với những luật chơi nào. Những loại thành phần game hay bảng trợ giúp người chơi nào sẽ giúp họ dễ nhớ hơn?

[72] Hãy lập một **kế hoạch giao diện người dùng** cho phiên bản hoàn chỉnh của game. Kế hoạch này cần bao gồm những nội dung sau:

[73] - Danh sách đầy đủ toàn bộ các thành phần game sẽ có mặt trong bản game hoàn chỉnh.

[74] - Với mỗi thành phần, hãy mô tả chi tiết những gì bạn dự định sử dụng. Chẳng hạn, nếu bạn có “một quân cờ đại diện cho mỗi người chơi”, thì có bao nhiêu quân cờ tất cả? Chúng có màu gì? Hình dáng ra sao? Chúng sẽ làm bằng kim loại, nhựa, gỗ hay chất liệu nào khác?

[75] - Nếu có các lá bài, hãy mô tả một lá bài mẫu. Những thông tin nào sẽ hiển thị trên mỗi lá bài? Lá bài sẽ đặt theo chiều “dọc” hay “ngang”? Thông tin sẽ được bố cục như thế nào – từng mục sẽ nằm ở vị trí nào trên lá bài? Chúng sẽ được trình bày ra sao – bạn dự định dùng những màu sắc, hình khối và từ khoá nào (nếu có)? Nếu có nhiều *loại* bài khác nhau, hãy làm điều này cho từng loại.

[76] - Nếu có bàn cờ, hãy mô tả bố cục của bàn cờ. Tương tự như với lá bài, hãy cân nhắc xem những thông tin nào sẽ hiển thị trên bàn cờ, bố cục ra sao và được trình bày như thế nào.

[77] - Nếu có các thành phần khác, hãy cung cấp thông tin tương tự như những mục đã liệt kê ở đây.

[78] Danh sách này chủ yếu để bạn tự tham chiếu, và mục đích của nó là giúp bạn lắp ráp bản game hoàn chỉnh (việc bạn sẽ làm vào tuần tới) một cách dễ dàng nhất có thể. Danh sách này cũng đóng vai trò như một bước kiểm tra tính thực tế: bạn có sẵn tất cả các thành phần mình cần chưa? Nếu chưa có một số món, hãy tính xem bạn định tự làm hay mua chúng như thế nào và ở đâu.

[79] **Đăng kế hoạch UI của bạn lên diễn đàn** chậm nhất vào thứ Năm tuần này (27 tháng 8), 12 giờ trưa theo giờ GMT.

[80] Trước thứ Hai tuần tới (31 tháng 8), **hãy đọc và phản hồi ít nhất ba bài đăng khác cùng Level với bạn**, ưu tiên những bài chưa có phản hồi nào. Việc đọc bài của người khác có thể gợi cho bạn vài ý tưởng để áp dụng vào chính dự án của mình. Bạn cũng có thể chia sẻ những ý tưởng mình sẵn có cho người khác, giúp họ cải thiện dự án của họ.

[81] Nếu bạn đã đi được tới chặng này, hy vọng game của bạn đang tiến triển suôn sẻ và bạn cũng sắp bước vào những giai đoạn thiết kế cuối cùng. Có thể bạn vẫn còn cám dỗ muốn chỉnh sửa thêm phần cơ chế, nhất là khi quỹ thời gian dành cho Dự án Thiết kế khá eo hẹp, nhưng lúc này tôi muốn bạn chốt lại ở một phiên bản ít nhất là “đủ tốt” để còn trải nghiệm các bước thiết kế về sau.

[82] Khi phần cơ chế đã hoàn thiện và game đã chơi được, cân bằng cũng như đạt các mục tiêu thiết kế đề ra, việc cuối cùng cần làm là tính xem sẽ dựng phiên bản hoàn chỉnh như thế nào. Chuyện này không đơn giản chỉ là vẽ vài bức minh hoạ cho lá bài và bàn cờ rồi gửi đi in. Có một số điểm cần cân nhắc về giao diện người dùng cho game của bạn, và hôm nay chúng ta sẽ bàn về những điều đó.

[83] **Bài đọc / Video tham khảo**

[84] Hãy đọc và xem những nội dung sau:

[85] - *Challenges for Game Designers*, Chương 16 (Creating a User Interface)

[86] - *[Cooperation and Engagement](http://www.youtube.com/watch?v=cdTVcFo2EQw)*, một buổi nói chuyện công nghệ tại Google của nhà thiết kế game Matt Leacock. Video này thực chất xâu chuỗi lại rất nhiều khái niệm mà chúng ta đã trao đổi xuyên suốt khoá học, từ các mức độ khó và trạng thái dòng chảy (flow) cho tới quy trình lặp rồi cốt truyện game, đồng thời giúp củng cố những khái niệm đó thông qua ví dụ cụ thể là *Pandemic*, một trong những tựa hobby game bán chạy nhất năm ngoái. Nhưng điều tôi thực sự muốn bạn chú ý là cách Matt trình bày quá trình làm việc lặp lại của anh ấy trên chính thiết kế của các thành phần game, chẳng hạn như cách anh xác định hình dáng, chiều đặt và màu sắc của các lá bài. Phần nói chuyện chính chỉ dài 30 phút, dù ở cuối có thêm 20 phút hỏi đáp với khán giả.

[87] **Giao diện người dùng là gì?**

[88] Thông thường, khi nhắc tới thuật ngữ **giao diện người dùng** (hay **UI**), ta hay nghĩ đến các ứng dụng phần mềm. Thuật ngữ này chỉ những phần của phần mềm tương tác trực tiếp với con người. Nó bao gồm những thứ như người dùng có các lựa chọn nào tại một thời điểm bất kỳ, các lựa chọn đó được hiển thị trên màn hình máy tính ra sao, cũng như các tương tác vật lý (chuột/bàn phím, tay cầm chơi game, v.v.). Nhìn chung, với video game, UI được chia làm hai phần: **đầu vào** (tức cách người chơi ra lệnh cho game) và **đầu ra** (cách game truyền đạt kết quả của những hành động đó cùng các khía cạnh khác của trạng thái game tới người chơi).

[89] Thế còn nếu bạn đang làm một game phi kỹ thuật số thì sao? Có UI không? Tất nhiên là có – và nếu có khác biệt, thì việc làm cho đúng còn quan trọng hơn nữa, bởi bạn không có máy tính tự động thực thi luật chơi giúp. Nếu người chơi không hiểu luật chơi của một game phi kỹ thuật số, lựa chọn duy nhất thường chỉ là nghỉ chơi. Là nhà thiết kế game, điều cuối cùng bạn muốn thấy là phần cơ chế xuất sắc cùng trải nghiệm chơi được chăm chút kỹ lưỡng của mình bị phá hỏng chỉ vì một vấn đề ở giao diện.

[90] Trong các game phi kỹ thuật số, UI chính là bản thân các thành phần của game, bởi chúng vừa là cách bạn tương tác với game (thông qua việc thao tác các mẩu phụ kiện game) vừa là cách bạn nhận phản hồi (bằng việc quan sát trạng thái game). Vì vậy, điều chúng ta thực sự bàn hôm nay chính là thiết kế các thành phần hoàn chỉnh cho game của bạn.

[91] **Thiết kế giao diện người dùng**

[92] Điều gì khiến một UI tốt hơn một UI khác? Ta thường nói tới hai yếu tố:

[93] - Tính dễ sử dụng. Nếu bạn đã biết mình muốn làm gì, thì việc thực hiện đúng thao tác mong muốn đó nhanh và dễ tới mức nào?

[94] - Tính dễ học. Nếu bạn mới tiếp cận game, thì việc nhận ra mình được phép làm gì và những thông tin nào đang hiển thị cho mình dễ tới mức nào?

[95] Trên thực tế, giữa hai yếu tố này thường có sự đánh đổi. Chẳng hạn, trên máy tính, sự hiện diện của các “phím tắt” đặc biệt (những tổ hợp phím Shift/Alt/Ctrl/Cmd và tương tự) giúp tiết kiệm thời gian nhờ cho phép thực hiện nhanh gọn các tác vụ phổ biến như lưu tệp hoặc chuyển đổi giữa các ứng dụng. Nhưng nếu đó là cách *duy nhất* để thực hiện tác vụ (như ở một số trình soạn thảo văn bản đời cũ vốn không có thanh menu), thì ứng dụng sẽ rất khó làm quen trong lần đầu sử dụng.

[96] Trong board game, bạn cũng thường bắt gặp sự đánh đổi này ở cách trình bày thông tin. Biểu đồ, bảng biểu, từ khoá, ký hiệu đặc biệt và biểu tượng – tất cả những thứ này giúp người chơi đã có kinh nghiệm nắm bắt tóm tắt trạng thái game nhanh hơn nhiều, nhưng lại có thể gây rối và làm nản lòng người chơi mới vốn chưa biết chúng mang ý nghĩa gì. Giải pháp ngược lại, viết mọi thứ ra đầy đủ bằng câu chữ dài dòng, giúp người chơi mới thấy ngay tác dụng của từng thứ… nhưng đồng thời lại kéo dài thời gian chơi đối với những người đã nắm rõ luật chơi và không cần phải đọc lại toàn bộ nội dung đó trên từng lá bài.

[97] Đôi khi bạn có thể kết hợp cả hai. Các ứng dụng phần mềm hiện đại vừa có phím tắt *vừa* có các mục trên menu, thậm chí một số còn có chế độ “người mới bắt đầu” giúp ẩn bớt các tính năng nâng cao để giữ menu gọn nhẹ, giúp phần mềm dễ học hơn hẳn. Các card game như *Magic: the Gathering* vừa dùng từ khoá, vừa giải thích chính những từ khoá đó trong ngoặc đơn cho những người chơi chưa biết nghĩa của từ khoá.

[98] [[chèn hình minh hoạ lá bài Magic]]

[99] Hãy rà soát lại toàn bộ cơ chế trong game của bạn và những gì người chơi phải làm để tuân theo chúng. Có chỗ nào câu chữ của bạn có thể viết rõ ràng hơn cho người chơi lần đầu không? Có tình huống nào khiến những người đã quen game của bạn cảm thấy họ đang phải ghi chép sổ sách quá nhiều, hoặc phải thực hiện lặp đi lặp lại nhiều bước máy móc mà lẽ ra có thể tinh gọn trải nghiệm đi không?

[100] **Hai mô hình về tính khả dụng**

[101] Trong lĩnh vực tính khả dụng của ứng dụng máy tính, có hai khái niệm liên quan mật thiết với nhau: **mô hình người dùng** và **mô hình chương trình**. Mô hình người dùng là cách người dùng (tức người chơi) nghĩ rằng mọi thứ nên vận hành. Mô hình chương trình là cách phần mềm *thực sự* vận hành. (Trong các game phi kỹ thuật số, bạn có thể hình dung “mô hình chương trình” là bộ luật chơi thực tế đúng như ý đồ của nhà thiết kế, còn mô hình người dùng là những gì người chơi *nghĩ* rằng luật chơi quy định.)

[102] Vấn đề nằm ở chỗ này. **Mô hình chương trình luôn đúng.** Nếu mô hình người dùng và mô hình chương trình khớp với nhau, sẽ chẳng có rắc rối gì. Nếu hai mô hình khác nhau, người chơi sẽ thực hiện một hành động, kỳ vọng một kết quả xảy ra, nhưng thứ diễn ra thực tế lại là chuyện khác. Với game máy tính, điều này dẫn tới sự ức chế, và các nhà phê bình sẽ nhận xét rằng game có “điều khiển kém” (thường là mà không hiểu thấu đáo nguyên nhân vì sao).

[103] Trong board game, nếu mô hình của người chơi và mô hình “chương trình” khác nhau, người chơi đơn giản là sẽ chơi sai luật. Đôi khi, điều này đồng nghĩa với việc người chơi có một trải nghiệm dưới chuẩn, bởi vài khía cạnh của game sẽ tạo cảm giác mất cân bằng. Những lúc khác, người chơi vẫn thấy vui vẻ bình thường, nhưng về sau khi họ chơi cùng *những người chơi khác* vốn đang chơi đúng luật thì sẽ nổ ra tranh cãi về luật chơi.

[104] **Thay đổi mô hình người dùng**

[105] Việc bắt gặp sự lệch pha giữa mô hình người dùng và mô hình chương trình trong lúc playtest là chuyện rất phổ biến. Biểu hiện của nó như sau: ở nhóm playtest nào cũng vậy, người chơi luôn làm *sai* một thao tác cụ thể nào đó ngay trong lần đầu tiên. Điều này cho thấy đang có vấn đề về tính dễ học.

[106] Một trường hợp nghiêm trọng hơn là vấn đề về tính dễ sử dụng ở UI của game. Biểu hiện của nó thế này: một hoặc nhiều người chơi vô tình làm sai một điểm trong luật chơi. Bạn chỉ ra cho họ thấy, và họ sửa lại hành vi của mình. Nhưng rồi họ lại quên, và họ *lại làm sai tiếp* ở lượt kế tiếp. Rồi lượt sau nữa. Và lượt sau nữa. Thế là những người chơi của bạn xin lỗi bạn vì cứ làm sai mãi, và họ cảm thấy mình thật ngốc nghếch.

[107] Trong những tình huống như vậy, lý tưởng nhất là thay đổi được mô hình người dùng. Tức là bạn muốn thay đổi kỳ vọng hoặc hành động của người chơi sao cho khớp với mô hình “đúng” của chính game đó. Tiếc rằng trên thực tế, điều này gần như bất khả thi. Con người vốn là sinh vật của thói quen. Chúng ta xây dựng những mô hình tư duy phức tạp về thế giới xung quanh và phụ thuộc rất lớn vào các mô hình ấy. Thay đổi một mô hình là quá trình chậm chạp đòi hỏi nỗ lực lớn từ phía cá nhân, mà hầu hết mọi người sẽ không bỏ ra từng ấy công sức cho game của bạn đâu.

[108] Để minh hoạ điều này trong các lớp học của mình, tôi thường kể câu chuyện về thiết kế của một chiếc máy bay tiêm kích. Ngày xưa, quân đội nhận thấy một dòng máy bay cụ thể có tỷ lệ phi công phóng ghế thoát hiểm ngoài ý muốn cao hơn hẳn mức trung bình (tức là ghế phóng của phi công bị kích hoạt khi phi công không hề có ý định đó). Xét tới chi phí của máy bay quân sự, mỗi lần sự cố như vậy xảy ra đều cực kỳ tốn kém, nên họ huy động rất nhiều kỹ sư nghiên cứu xem tại sao ghế lại tự phóng, nhưng không tìm ra bất kỳ lỗi cơ khí hay điện tử nào. Cuối cùng, có người nảy ra ý tưởng sáng suốt là kiểm tra xem những phi công vô tình phóng ghế ấy từng được huấn luyện trên loại máy bay nào. Hoá ra trong mọi trường hợp, họ đều từng tập lái trên một mẫu máy bay mà vị trí cần ga và nút điều khiển ghế phóng bị đặt ngược nhau! Thế nên, khi các phi công bước lên chiếc máy bay mới này, họ đã hình thành sẵn trong đầu mô hình tư duy về vị trí của toàn bộ bảng điều khiển, và dù có huấn luyện trên máy bay mới bao nhiêu đi nữa cũng không thể thay đổi được thói quen đó.

[109] **Xác định mô hình người dùng**

[110] Được rồi, vậy là ta không thể thay đổi mô hình người dùng. Điều đó có nghĩa là nếu phát hiện sự lệch pha giữa mô hình người dùng và game, bạn nên chỉnh sửa giao diện của game sao cho nó khớp với mô hình người dùng, hoặc thay đổi giao diện đủ khác biệt để kích hoạt một mô hình người dùng *khác*. Nhưng ngay từ đầu làm sao bạn biết được mô hình người dùng là gì?

[111] May mắn thay, việc này khá dễ làm. Cách đơn giản nhất là hỏi. Hãy tìm những người hay chơi các game tương tự với game bạn đang làm. Đặt ra cho họ một tình huống, rồi hỏi họ nghĩ game sẽ vận hành ra sao (hoặc họ sẽ hoàn thành một tác vụ nào đó như thế nào, hay bất cứ điều gì bạn đang muốn tìm hiểu) nếu phải đoán. Chỉ cần hỏi vài người, một sự đồng thuận rõ rệt sẽ nhanh chóng lộ diện.

[112] Một cách khá dễ khác để nhận diện mô hình người dùng là playtest. Hãy quan sát khi mọi người đang chơi game và ghi chú lại những lúc họ làm sai điều gì đó.

[113] Cuối cùng, nếu mô hình trong game của bạn quá phức tạp và không tự nhiên, nhiều khả năng nó đã sai. Khi mọi yếu tố khác ngang nhau, con người luôn mặc định sự đơn giản.

[114] **Rốt cuộc thì đó là trách nhiệm của ai?**

[115] Trong một số trường hợp, có thể bạn sẽ tự hỏi liệu các vấn đề về tính khả dụng có thực sự là chuyện của mình với tư cách nhà thiết kế game hay không. Suy cho cùng, nếu bạn tạo ra một game hay và cung cấp bộ luật chơi đầy đủ, chính xác, chẳng phải trách nhiệm của người chơi là phải, bạn biết đấy, *đọc luật và làm theo* sao? Nếu họ chơi sai game của bạn, sao lại là lỗi của *bạn*? Một số người vốn dĩ chậm hiểu hoặc bất cẩn, và hẳn là một nhà thiết kế tài năng không nên phải chịu trách nhiệm thay cho những người này. Đúng không?

[116] Chà, trước hết, chưa chắc đó đã là lỗi của người chơi. Có thể họ được người khác truyền miệng luật lại. Có thể họ đang ở trong một môi trường nhiều xao nhãng nên không thể dồn toàn bộ sự chú ý vào luật chơi. Có thể họ còn không *có* bản luật; biết đâu họ mua lại game cũ và tờ luật đã bị thất lạc. Ngôn ngữ viết luật có thể không phải tiếng mẹ đẻ của họ. Có vô vàn lý do khiến một người hoàn toàn thông minh và tỉnh táo vẫn gặp khó khăn. Vì vậy, đừng vội gạt bỏ những người này như thể họ không đáng để bạn bận tâm.

[117] Thứ hai, hầu hết các lỗi về tính khả dụng *tạo cảm giác* như sai sót từ phía người dùng (người chơi), nhưng *thực chất* lại là vấn đề về UI hoàn toàn có thể sửa được. Hãy thử nghĩ mà xem: nếu game của bạn dễ sử dụng hơn, nó sẽ không *để* người chơi mắc lỗi. Là nhà thiết kế, hãy nhận lấy trách nhiệm về tính khả dụng cho game của mình, rồi bạn sẽ thấy người chơi học luật nhanh hơn, ít mắc lỗi hơn và nhìn chung có trải nghiệm vui hơn.

[118] **Xây dựng một UI tốt**

[119] Giờ ta đã biết cách nhận diện một UI tệ, vậy làm thế nào để thiết kế một UI tốt? Nhìn chung, một UI tốt làm được hai việc:

[120] - Nó làm đúng điều mà người dùng nghĩ nó sẽ làm; và

[121] - Nó đưa ra phản hồi để người dùng *biết* nó vừa làm gì.

[122] Nếu game không làm đúng điều người chơi nghĩ, đó là vấn đề mô hình người dùng không khớp với mô hình của game như chúng ta đã bàn. Nhưng còn một khía cạnh nữa khi thiết kế UI: cung cấp cho người chơi phản hồi tức thì để họ biết thao tác mình vừa làm là đúng (và trong trường hợp hy hữu họ làm sai, họ sẽ lập tức *nhìn thấy* là mình sai và hiểu tại sao).

[123] Đây là một cách nhìn khác về những gì một UI tốt thực hiện:

[124] - Khiến việc làm đúng trở nên dễ dàng; và

[125] - Khiến việc làm sai trở nên khó khăn.

[126] Lấy một ví dụ: giả sử bạn có một board game với nhiều loại token khác nhau. Có thể bạn có một bộ quân đánh dấu để theo dõi điểm số của người chơi, dùng trên đường tính điểm chạy quanh mép bàn cờ. Có thể bàn cờ có một bản đồ chia thành các tỉnh, và người chơi có các đơn vị quân sự đặt vào từng tỉnh. Có thể còn có một thị trường chung với hàng hoá để mua bán, cùng một thanh đo riêng cho từng loại hàng hoá nhằm hiển thị mức giá hiện tại của nó.

[127] Sẽ rất dễ nhầm lẫn tất cả đống phụ kiện game khác nhau này. Nhưng điều gì xảy ra nếu mỗi loại token có kích thước và hình dáng riêng, và mỗi ô trên bàn cờ đều khớp với hình dáng của loại token dùng tại đó? Bỗng nhiên, người chơi sẽ dễ dàng nhận ra ngay rằng các token hình vuông nhỏ phải đặt lên các ô vuông nhỏ của đường tính điểm, các quân đánh dấu hàng hoá hình ngôi sao thì đặt vào các ô hình ngôi sao trên thanh giá hàng hoá, cứ thế tiếp tục.

[128] Làm sao người chơi nhớ được cách điều chỉnh giá trị hàng hoá trên mỗi thanh đo? Một bảng tóm tắt luật in ngay trên bàn cờ sát cạnh các thanh đo sẽ giúp họ dễ nhớ. Thế còn cách phân giải giao tranh thì sao? Sức mạnh, chỉ số và kỹ năng của đơn vị có thể được in trực tiếp lên chính quân cờ đơn vị quân sự đó, còn phần luật còn lại có thể tóm tắt trên bàn cờ hoặc trên một thẻ tra cứu nhanh hay bảng trợ giúp người chơi phát cho từng người ngay đầu ván.

[129] Khi bắt tay vào thiết kế UI, đây là quy trình bạn có thể áp dụng:

[130] - Đầu tiên, lập danh sách các tác vụ mà người chơi cần thực hiện trong game. Làm cho việc thực hiện các tác vụ đó trở nên dễ dàng.

[131] - Thứ hai, đặc biệt chú ý tới những tác vụ *phổ biến* nhất, những việc người chơi phải làm đi làm lại. Độ khó và độ phức tạp của một tác vụ nên tỷ lệ thuận với mức độ hiếm gặp của nó.

[132] - Lặp qua quá trình playtest.

[133] **Sử dụng màu sắc**

[134] Màu sắc là một công cụ tuyệt vời để truyền tải thông tin tới người chơi nếu được dùng khéo léo. Nó rất hiệu quả: màu sắc không chiếm thêm diện tích trên thành phần game, bởi bản thân thành phần đó đã nằm sẵn ở đó rồi; tất cả những gì bạn làm chỉ là tô màu cho nó. Dưới đây là một vài mẹo nhanh gọn để cân nhắc việc dùng màu trong game của bạn:

[135] - Những màu mà mắt người bình thường nhận diện dễ nhất là đỏ và xanh lá, tiếp theo là xanh dương. Các màu này có xu hướng nổi bật hơn… điều này có thể tốt để thu hút sự chú ý, nhưng lại dễ gây mỏi mắt nếu bạn dùng các màu tươi có độ bão hoà tối đa.

[136] - Đừng chỉ dựa vào mỗi màu sắc; một tỷ lệ không nhỏ khán giả của bạn mắc chứng mù màu ở một mức độ nào đó. Hãy thay đổi cả cường độ sáng tối của màu (sao cho chẳng hạn khi chụp bằng máy ảnh đen trắng, bạn vẫn thấy được sự khác biệt), và kết hợp sử dụng các hình dáng khác nhau bên cạnh màu sắc khác nhau. Việc phân biệt các thành phần theo nhiều cách (khác hình dáng, khác màu sắc, v.v.) sẽ khiến sự khác biệt giữa chúng trở nên *cực kỳ rõ ràng*.

[137] - Sử dụng màu sắc nhất quán. Nếu bạn dùng một màu cho nhiều thứ trong game, những thứ đó nên có mối liên hệ với nhau. Chẳng hạn, một số board game tôi từng chơi có (ví dụ) năm loại tài nguyên khác nhau, mỗi loại mang một màu; nhưng mỗi người chơi *cũng* có một màu riêng, và một số màu người chơi lại trùng với màu tài nguyên, dù giữa người chơi màu xanh lá và tài nguyên màu xanh lá chẳng có liên quan gì tới nhau. Kiểu thiết kế này có thể khiến người chơi bối rối, tưởng nhầm rằng một loại tài nguyên nào đó thuộc quyền sở hữu của đối thủ trong khi thực tế không phải vậy.

[138] **Thêm một số mẹo thiết kế UI**

[139] Không theo thứ tự cụ thể nào:

[140] - Tự động hoá hoặc loại bỏ các tác vụ không chứa đựng quyết định có ý nghĩa, nếu có thể. Mỗi cú nhấp chuột hay lần bấm phím trong video game, hay mỗi lần đổ xúc xắc hoặc lật bài trong board game, đều nên gắn với việc người chơi đang làm một điều gì đó thú vị đối với họ. Nếu người chơi trước tiên phải làm cả tá việc bảo trì lặt vặt chỉ để đổi lấy đặc quyền được đưa ra những quyết định thú vị về sau, hãy xem bạn có thể làm gì để tinh giản bớt những phần nhàm chán đó.

[141] - Sử dụng ẩn dụ thị giác. Chúng giúp làm rõ ngay lập tức một vật thể đại diện cho cái gì. Nếu người chơi của bạn điều khiển một nhóm quân cờ tượng trưng cho con người, việc dùng quân cờ hình người sẽ rõ ràng hơn nhiều so với dùng các khối lập phương bằng gỗ. Hãy so sánh các hình quân cờ dưới đây. Mỗi loại mang lại một hiệu ứng rất khác nhau về cách người chơi nhìn nhận nó.

[142] [[ chèn hình ảnh Meeple, quân cờ hình người và quân cờ thông thường ]]

[143] - Tương tự, nếu bạn dùng biểu tượng trong game để đại diện cho các kỹ năng nhất định, hãy chọn những biểu tượng trông giống với khái niệm mà chúng đang đại diện (nếu có thể).

[144] - Nhất quán với các game cùng thể loại. Trong một game RPG, trái tim màu đỏ nhiều khả năng mang nghĩa là sinh lực hoặc điểm máu, còn giọt nước màu xanh dương thường đại diện cho mana hoặc năng lượng phép thuật. Tại sao? Vì mọi người đều làm như vậy, và người chơi của bạn sẽ mặc định rằng bạn cũng làm theo cách đó.

[145] - **Đừng** chỉ tặc lưỡi “chà, chỗ này hơi khó hiểu, nên ta sẽ giải thích trong sách hướng dẫn”. Hãy nhớ rằng người chơi của bạn có thể không có sách hướng dẫn và cũng có thể họ sẽ chẳng đọc nó. Hãy cố gắng làm cho UI đủ trực quan để game của bạn thậm chí không *cần* tới sách hướng dẫn.

[146] **Bài học rút ra**

[147] Mang lại cho game một UI tốt là một kỹ năng tách biệt với thiết kế hệ thống cốt lõi, nhưng đó là kỹ năng rất quan trọng cần học. Hãy nhớ rằng, cũng như phần lớn nội dung trong khoá học này, thiết kế UI là một lĩnh vực khổng lồ và chúng ta mới chỉ chạm tới những điều cơ bản nhất. Có cả những khoá học riêng (và thậm chí cả chuyên ngành đại học) dành trọn cho UI, chưa kể hàng trăm đầu sách, và tôi khuyến khích bạn tìm đọc thêm các nguồn tài liệu này sau khi khoá học kết thúc.

[148] **Đọc thêm**

[149] Có rất nhiều cuốn sách hay viết về thiết kế UI. Nếu chủ đề này khiến bạn hứng thú, tôi gợi ý cuốn *Design of Everyday Things* của Donald Norman, cuốn sách đi sâu phân tích cách thiết kế của những thứ đơn giản như cánh cửa hay cái bếp lò cũng có thể sai lầm thảm hại ra sao… kèm theo những bài học có thể áp dụng trực tiếp vào game, cả kỹ thuật số lẫn phi kỹ thuật số. Ngoài ra, để tìm hiểu các cách trình bày dữ liệu game cho người chơi một cách hiệu quả và sáng tạo, tôi gợi ý bất kỳ cuốn nào trong bộ sách của Edward Tufte: *The Visual Display of Quantitative Information*, *Envisioning Information*, và *Visual Explanations*.

[150] Nếu bạn chủ yếu quan tâm tới video game, có vô số nguồn tài liệu xuất sắc về UI trên máy tính nhiều đến mức khó mà liệt kê hết ở đây. Nếu bạn có nguồn yêu thích nào của riêng mình, hãy để lại bình luận trên bài blog này, hoặc đăng lên Twitter kèm thẻ #GDCU.

[151] **Bài chơi về nhà**

[152] Bài chơi về nhà tiếp nối từ tuần trước là sắp xếp một buổi playtest mù, và cần hoàn thành chậm nhất vào thứ Năm tuần này (27 tháng 8). Hãy tiếp tục thực hiện việc này nếu bạn chưa làm xong.

[153] Nhiệm vụ còn lại của bạn, cũng trước thứ Năm tuần này, là phân tích phản biện game của mình **dưới góc độ giao diện người dùng**. Hãy nghĩ về các buổi playtest từ trước tới nay, xem người chơi đã gặp rắc rối với những luật chơi nào. Những loại thành phần game hay bảng trợ giúp người chơi nào sẽ giúp họ dễ nhớ hơn?

[154] Hãy lập một **kế hoạch giao diện người dùng** cho phiên bản hoàn chỉnh của game. Kế hoạch này cần bao gồm những nội dung sau:

[155] - Danh sách đầy đủ toàn bộ các thành phần game sẽ có mặt trong bản game hoàn chỉnh.

[156] - Với mỗi thành phần, hãy mô tả chi tiết những gì bạn dự định sử dụng. Chẳng hạn, nếu bạn có “một quân cờ đại diện cho mỗi người chơi”, thì có bao nhiêu quân cờ tất cả? Chúng có màu gì? Hình dáng ra sao? Chúng sẽ làm bằng kim loại, nhựa, gỗ hay chất liệu nào khác?

[157] - Nếu có các lá bài, hãy mô tả một lá bài mẫu. Những thông tin nào sẽ hiển thị trên mỗi lá bài? Lá bài sẽ đặt theo chiều “dọc” hay “ngang”? Thông tin sẽ được bố cục như thế nào – từng mục sẽ nằm ở vị trí nào trên lá bài? Chúng sẽ được trình bày ra sao – bạn dự định dùng những màu sắc, hình khối và từ khoá nào (nếu có)? Nếu có nhiều *loại* bài khác nhau, hãy làm điều này cho từng loại.

[158] - Nếu có bàn cờ, hãy mô tả bố cục của bàn cờ. Tương tự như với lá bài, hãy cân nhắc xem những thông tin nào sẽ hiển thị trên bàn cờ, bố cục ra sao và được trình bày như thế nào.

[159] - Nếu có các thành phần khác, hãy cung cấp thông tin tương tự như những mục đã liệt kê ở đây.

[160] Danh sách này chủ yếu để bạn tự tham chiếu, và mục đích của nó là giúp bạn lắp ráp bản game hoàn chỉnh (việc bạn sẽ làm vào tuần tới) một cách dễ dàng nhất có thể. Danh sách này cũng đóng vai trò như một bước kiểm tra tính thực tế: bạn có sẵn tất cả các thành phần mình cần chưa? Nếu chưa có một số món, hãy tính xem bạn định tự làm hay mua chúng như thế nào và ở đâu.

[161] **Đăng kế hoạch UI của bạn lên diễn đàn** chậm nhất vào thứ Năm tuần này (27 tháng 8), 12 giờ trưa theo giờ GMT.

[162] Trước thứ Hai tuần tới (31 tháng 8), **hãy đọc và phản hồi ít nhất ba bài đăng khác cùng Level với bạn**, ưu tiên những bài chưa có phản hồi nào. Việc đọc bài của người khác có thể gợi cho bạn vài ý tưởng để áp dụng vào chính dự án của mình. Bạn cũng có thể chia sẻ những ý tưởng mình sẵn có cho người khác, giúp họ cải thiện dự án của họ.
