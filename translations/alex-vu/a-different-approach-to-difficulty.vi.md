---
title: "Một hướng tiếp cận khác về độ khó"
author: ["Alex Vu (Hùng Vũ)"]
lang: vi
rights: "Bản quyền thuộc tác giả. Ludo Lab đăng bản dịch với sự đồng ý của tác giả."
publisher: "Ludo School · Ludo Lab"
---

*Bài viết của Alex Vu (Hùng Vũ, nhà sáng lập Ludo School), đăng lần đầu bằng tiếng Anh trên Game Developer ngày 24/10/2018: <https://www.gamedeveloper.com/design/a-different-approach-to-difficulty>. Bản dịch tiếng Việt do Ludo School thực hiện.*

Vấn đề độ khó trong game đã được tranh luận rất sâu từ lâu. Nhiều giải pháp thay thế cho cách làm truyền thống — tức là bắt người chơi chọn các chế độ độ khó khác nhau ngay từ đầu game — đã được đề xuất, phân tích và đưa vào thực tế. Thế nhưng, dù chúng có vá được những lỗ hổng của cách làm truyền thống đến đâu, bản thân chúng lại làm nảy sinh vô số vấn đề và rắc rối cố hữu khác. Vì vậy, tôi muốn đề xuất một lựa chọn khác — không hẳn là một giải pháp cơ chế cần phải lập trình hay triển khai cụ thể, mà là một cách tiếp cận khác trong việc thiết kế độ khó.

Một điều tôi muốn nhấn mạnh là cách tiếp cận này thực ra đã được áp dụng khá thành công trong nhiều game trước đây, và tôi sẽ nhắc đến chúng ở phần sau; nhưng theo tôi, nó vẫn chưa được khai thác đến mức xứng đáng trở thành một triết lý thiết kế trung tâm. Tôi cho rằng nguyên nhân là vì chúng ta vẫn thiếu một hướng tiếp cận thật sự rõ ràng và có chủ đích khi thiết kế độ khó.

Nhưng trước tiên, hãy để tôi tóm tắt ngắn gọn một vài phê bình phổ biến đối với cách dùng chế độ độ khó truyền thống cũng như giải pháp thay thế của nó.

## Những vấn đề của chế độ độ khó

Hãy thử tưởng tượng bạn vừa bước vào một game hoàn toàn mới, để rồi ngay lập tức bị yêu cầu chọn một chế độ độ khó phù hợp với mình, với một loạt tuỳ chọn bày ra trên menu. Và thẳng thắn mà nói, những menu đó chẳng cung cấp được bao nhiêu thông tin để bạn đưa ra một quyết định quan trọng đến vậy. Đó là cách rất nhiều game trong lịch sử xử lý độ khó, và nó vẫn còn khá phổ biến trong các game hiện đại.

▶ Video: <https://www.youtube.com/watch?v=DnmkA8uX3Sw>

Dưới đây là những phê bình thường gặp về cách làm này:

1. Bắt người chơi đưa ra quyết định như vậy ngay từ đầu thực sự không phải là ý hay. Chọn chế độ độ khó trước cả khi game bắt đầu đồng nghĩa với việc phải cam kết một lựa chọn rất lớn chỉ dựa trên lượng thông tin ít ỏi (chẳng hạn vài dòng mô tả ngắn ngủi). Một khi đã chọn độ khó, nhiều khả năng người chơi sẽ phải gắn bó với nó suốt cả lượt chơi.

2. Ngay cả khi game cho phép người chơi đổi chế độ độ khó về sau, tự thân điều đó vẫn không phải là một ý tưởng hay. Trước hết, việc chọn độ khó một cách tường minh qua menu chắc chắn không phải là kiểu lựa chọn thú vị mà game luôn cố gắng mang lại cho người chơi. Họ chẳng phải cân đo đong đếm điều gì với điều gì cả. Họ cũng không phải phân tích rủi ro và phần thưởng đi kèm với từng lựa chọn. Và nhìn chung, người chơi không giỏi cân bằng giữa sự tiện lợi trước mắt với niềm vui lâu dài. Đơn giản là họ chưa hiểu đủ về game đó.

3. Cách tiếp cận này cũng làm mất đi toàn bộ ý nghĩa của tiến trình phát triển — nơi người chơi mở khoá những công cụ mạnh hơn, xịn hơn để nâng tầm và hỗ trợ lối chơi. Nó đi ngược lại trải nghiệm lối chơi mà nhà thiết kế game vốn định hình. Và quan trọng nhất, nó khiến người chơi cảm thấy mình bị phán xét vì đã không chọn mức độ khó cao hơn.

Đã có một vài giải pháp nhằm khắc phục những vấn đề này, và Mark Brown từng phân tích rất sâu trong một video của anh. Tuy nhiên, không một giải pháp nào xử lý được tất cả mà vẫn giữ trọn cảm giác nhập tâm.

## Điều chỉnh độ khó động (DDA)

Ý tưởng về điều chỉnh độ khó động (DDA) dựa trên lý thuyết về trạng thái dòng chảy (flow) của người chơi — trạng thái mà người chơi hoàn toàn đắm chìm và độ khó của game mang lại cảm giác vừa vặn tuyệt đối. Khó thêm một chút sẽ gây ức chế và phá vỡ sự nhập tâm. Dễ đi một chút thì người chơi sẽ nhanh chóng thấy chán, và bạn đoán xem, lại mất đi sự nhập tâm. Vì vậy, như nhà thiết kế Andrew Glassner viết trong cuốn Interactive Storytelling, game "không nên bắt người chơi chọn mức độ khó. Game nên tự thích nghi trong suốt quá trình chơi để mang đến cho người chơi một mức thử thách nhất quán, dựa trên năng lực thay đổi của họ ở các nhiệm vụ khác nhau." Nói cách khác, game nên được tích hợp một hệ thống đánh giá hiệu suất cùng với một hệ thống điều chỉnh độ khó động để tự điều chỉnh cho phù hợp với những đặc điểm vô cùng đa dạng và luôn biến đổi của người chơi. Bạn có thể đọc thêm các chi tiết kỹ thuật về DDA trong bài nghiên cứu năm 2005 của Robin Hunicke, The Case for Dynamic Difficulty Adjustment in Games.

![](img/04.png)

Tuy nhiên, dù lý thuyết trạng thái dòng chảy (flow) rõ ràng có những giá trị riêng, cách tiếp cận DDA cũng kéo theo không ít mặt trái:

1. Một số người chơi, khi phát hiện ra DDA, tỏ ra cực kỳ ghét nó. Đặc biệt là khi không thể tắt DDA đi, người chơi sẽ có cảm giác bị bề trên thương hại, không được game tôn trọng như một người trưởng thành có đủ khả năng đương đầu với thử thách và tự cải thiện bản thân.

2. Người chơi có thể — và chắc chắn sẽ — học cách khai thác DDA bằng cách cố tình chơi tệ hơn thực lực của mình. Và thường thì một hệ thống DDA cần một khoảng trễ nhất định để tránh tự để lộ bản thân trước người chơi, nên nó cũng không thể nhanh chóng thích ứng với trình độ bề ngoài của họ.

3. DDA kìm hãm khả năng học hỏi và tiến bộ của người chơi. Ngay khi người chơi vừa chơi tốt hơn, độ khó lập tức tăng vọt theo trình độ mới, triệt tiêu khả năng nhận được kết quả tích cực. Nếu người chơi không thấy một dạng phản hồi nào từ game về màn thể hiện của mình, họ không thể biết liệu những thay đổi trong cách chơi của họ có thực sự hiệu quả hay không.

4. DDA có thể tạo ra những tình huống phi lý. Một ví dụ kinh điển của DDA bị phản tác dụng là hiệu ứng dây thun (rubber-band) trong các game đua xe, nơi đối thủ đột nhiên tăng tốc hoặc chậm lại dường như chẳng vì lý do gì ngoài việc bám sát màn thể hiện của người chơi.

5. DDA không tương thích với một số dạng thử thách nhất định. Nếu thử thách mang tính con số, DDA có thể vận hành dễ dàng. Thế nhưng, khi thử thách mang tính biểu tượng, với các yếu tố được thiết kế sẵn phơi bày hoàn toàn trước mắt người chơi và thường chỉ có một hoặc vài lời giải định sẵn, thì DDA bó tay.

Còn nhiều hướng tiếp cận DDA thú vị và tinh tế hơn mà tôi sẽ không nhắc đến vì chúng nằm ngoài phạm vi phần này. Dù tôi tin sẽ có rất nhiều cách giúp DDA hoạt động hiệu quả và đủ kín đáo nhờ các thuật toán cũng như kỹ thuật triển khai khéo léo, điều tôi đang bàn ở đây là những vấn đề mang tính nền tảng.

## Độ khó tự nhiên trong game

Có vẻ như có khá nhiều thuật ngữ khác nhau dùng để gọi hướng tiếp cận này, nhưng riêng trong bài viết này tôi sẽ dùng cụm từ "độ khó tự nhiên (organic difficulty)". Đây là khái niệm đã được nhắc qua nhắc lại trong khoảng một thập kỷ trở lại đây.

Ý tưởng cốt lõi của độ khó tự nhiên (organic difficulty) là game không bắt người chơi chọn hay chỉnh độ khó mong muốn thông qua các lệnh trên giao diện GUI, cũng không tự động thích nghi theo màn thể hiện và tiến độ của họ. Thay vào đó, game cho phép người chơi tương tác với nó theo những cách nhất định để tự làm game dễ đi hoặc khó lên cho chính mình. Những cách này có thể tồn tại dưới dạng công cụ, lối tiếp cận, chiến thuật, chuỗi thao tác hay phương pháp... và thường nên đi kèm một dạng đánh đổi nào đó.

Hướng tiếp cận này đã được áp dụng trong một số game, bao gồm Dark Souls của From Software — game mà Extra Credits từng dành hẳn một tập để phân tích, và rất đáng để mọi người tìm xem.

![](img/05.png)

Trong Metal Gear Solid V, sau mỗi nhiệm vụ hoàn thành, game có một hệ thống chấm điểm đưa ra cái nhìn tổng quan về màn thể hiện của người chơi dựa trên nhiều yếu tố như hành động lén lút, mức độ sát thương gây chết người, độ chính xác, tốc độ hoàn thành, việc người chơi có làm các mục tiêu phụ hay không, và họ đã dùng những công cụ nào. Dù người chơi bị trừ điểm khi mắc lỗi như bị phát hiện, khiến địch báo động, trúng đạn..., một số yếu tố khác lại không quá rạch ròi về việc tại sao chúng bị tính là điểm trừ ngoại trừ lý do cốt truyện. Người chơi lúc nào cũng có thể càn quét đẫm máu, ném lựu đạn vào bất kỳ ai lọt vào tầm mắt, hoặc gọi trực thăng yểm trợ không kích san phẳng cả căn cứ địch. Game trao sẵn công cụ để làm y hệt những điều đó, lúc nào cũng chỉ cách vài nút bấm, và tệ nhất người chơi cũng chỉ nhận hạng C miễn là hoàn thành nhiệm vụ, cùng với việc thu nhập bị hụt đi đôi chút.

![](img/06.jpg)

Một ví dụ khác nằm trong XCOM: Enemy Within. Có một chiến thuật "bẩn" (cheesy) trong game gần như đảm bảo chiến thắng: dùng một lính có kỹ năng Mimetic Skin để trinh sát địch một cách an toàn, qua đó cho phép lính bắn tỉa sở hữu kỹ năng squadsight đứng từ đầu bên kia bản đồ tỉa từng tên địch một mà hầu như không phải chịu bất kỳ hậu quả nào. Chiến thuật này cực kỳ hiệu quả ở hầu như mọi khía cạnh cơ chế giao tranh, với rủi ro duy nhất là lính trinh sát không được để bị bọc sườn vì sẽ lập tức mất tàng hình. Vấn đề thực sự của chiến thuật này là nó chán kinh khủng: lính bắn tỉa của bạn cứ đến lượt là bắn, mà mỗi lượt bạn cũng chỉ bắn được vài phát, chưa kể còn phải nạp đạn. Lối chơi này hợp nhất với người mới hoặc những ai lỡ mắc sai lầm và muốn thoát khỏi vòng xoáy tụt dốc. Trong khi ở đầu bên kia của phổ, có những người chơi hiểu rõ cách vận hành của game cũng như AI của từng chủng loại ngoài hành tinh, nên họ tự tin áp sát cận chiến với địch mà chỉ mặc giáp tối thiểu. Bởi với họ, vấn đề không nằm ở việc phòng thủ trước kẻ địch, mà là thao túng, "lái" kẻ địch hành xử theo đúng ý mình muốn (ví dụ: chẳng ai cần giáp khi địch chỉ nhắm vào tanker; chẳng ai cần núp kỹ khi địch sợ chết khiếp không dám chạy bọc sườn trước mặt một lính đang canh Opportunist-overwatch...).

▶ Video: <https://www.youtube.com/watch?v=fbiecm5oC8g>

Những ví dụ trên dường như gợi ra một vài điểm quan trọng về độ khó:

- Độ khó không chỉ nên được thiết kế xoay quanh các cơ chế của game, mà còn phải tính đến tính thẩm mỹ hay sự thanh thoát của chính những cơ chế đó.

- Hình phạt không phải lúc nào cũng cần hữu hình hay nặng nề, miễn là đủ để báo cho người chơi biết họ đang đi chệch khỏi trải nghiệm định hướng. Một phép so sánh khá hay là cơn đau thể xác. Bản thân cơn đau không phải thứ gây hại cho cơ thể bạn — vết thương mới là thứ gây hại. Cơn đau chỉ là tín hiệu của cơ thể báo cho bạn biết chuyện đang diễn ra khá tệ và tốt nhất bạn không nên để nó lặp lại nữa. Nhưng hãy nhớ, lựa chọn sau cùng vẫn nằm ở bạn!

- Có lẽ không nên đặt người chơi lên một đồ thị tuyến tính về "trình độ chơi game", nơi một số người đơn giản là "chơi nhẹ nhàng, không giỏi game lắm" còn số khác là "hardcore và lúc nào cũng khát thử thách". Riêng ý tưởng đó đã phi lý rồi, bởi vị trí của người chơi trên đồ thị ấy sẽ trồi sụt liên tục, ngay cả trong cùng một lượt chơi. Có người nắm bắt nhanh hơn nhịp hướng dẫn mà game dự đoán. Có người vì bận chuyện đời thực mà phải bỏ dở game một thời gian, đến khi quay lại thì hơi "lụt nghề".

- Thay vì phán xét trình độ người chơi rồi cố gắng chiều theo mọi khả năng, game nên đánh giá các tương tác của người chơi, thông qua một dải phổ nằm giữa Tính hiệu quả (Effectiveness) và Tính thẩm mỹ của lối chơi (Aesthetics of Play — hay thứ mà tôi xin mạo muội đặt tên là ludoaesthetics, tức vẻ đẹp của lối chơi).

## Phổ Hiệu quả – Ludoaesthetics (ELS)

Trên phổ Hiệu quả – Ludoaesthetics (ELS), độ khó chỉ tồn tại ở tầng kỹ thuật thấp nhất. Mỗi đầu của ELS đại diện cho điều mà từng người chơi mong muốn tại một thời điểm nhất định trong game với những điều kiện nhất định. Trên phổ này, game được thiết kế xoay quanh các tương tác, hướng tiếp cận và chiến thuật của người chơi, mỗi thứ mang một mức độ riêng về tính hiệu quả và ludoaesthetics. Chúng không chỉ được định nghĩa bởi cơ chế hay trình độ người chơi, mà còn bởi cách người chơi trải nghiệm và cảm nhận chúng.

![](img/08.png)

Tính hiệu quả (effectiveness) chỉ mức độ tốt đến đâu mà người chơi có thể tiến triển và đạt mục tiêu trong game bằng bộ công cụ được trao và các chiến thuật họ được phép xây dựng. Những công cụ đó dễ dùng đến đâu và giúp người chơi tiến tới mục tiêu mà game đề ra hiệu quả cỡ nào chính là yếu tố cốt lõi tạo nên tính hiệu quả. Những người chơi hướng về và bám ở đầu phổ này chủ yếu tìm kiếm những cách hiệu quả nhất để hoàn thành mục tiêu của game (tất nhiên bao gồm cả việc chơi theo cách dễ dàng).

Ludoaesthetics chỉ sức hấp dẫn thẩm mỹ có thể cảm nhận được từ chính bộ công cụ và chiến thuật mà game trao cho người chơi. Những người chơi hướng về đầu phổ này không nhất thiết tìm cách hiệu quả nhất để đạt mục tiêu định sẵn. Thay vào đó, họ thường tìm kiếm những giá trị nội tại tăng thêm đến từ lối chơi phá cách. Những giá trị này bao gồm:

- Sức hút bề ngoài (Superficial Attractiveness): Sức hấp dẫn về mặt thị giác và thính giác khi sử dụng một yếu tố nào đó, hoặc từ chính bản thân yếu tố đó. Nó có thể được thể hiện qua bất kỳ thực thể nào người chơi nhận diện được trong game, như một nhân vật có thiết kế tạo hình xuất sắc, một món vũ khí trông cực ngầu với hiệu ứng hình ảnh và âm thanh đã tay, v.v.

- Tính cạnh tranh (Competitiveness): Hay còn gọi là quyền "gáy" (bragging rights). Điều này khá dễ hiểu. Luôn có một bộ phận người chơi không ngừng tìm kiếm những thử thách ngày càng khắc nghiệt hơn để chứng tỏ bản thân với thế giới. Họ thậm chí có thể tự trói tay mình bằng những giới hạn tuỳ ý để đẩy thử thách lên cao hơn nữa.

- Cảm giác thoả mãn lớn hơn khi vượt qua những thử thách khắc nghiệt hơn, đôi khi vượt xa cả mục tiêu mà game đặt ra. Những ai từng vượt qua muôn trùng nghịch cảnh áp đảo đều hiểu — và luôn trông đợi — cảm giác thoả mãn tột độ đi kèm với nó.

- Mộng tưởng tự sự (Narrative Fantasy): Người chơi có thể tìm đến những thứ chẳng mấy hiệu quả hay năng suất về mặt lối chơi, đơn giản vì chúng khớp với mạch truyện hơn (trong những game khó tránh khỏi một mức độ lệch pha giữa lối chơi và cốt truyện — ludonarrative dissonance), hoặc vì chúng thêm vào một tầng chiều sâu và kịch tính mới giúp nâng tầm câu chuyện. Về bản chất, họ đang hy sinh lối chơi tối ưu để thăng hoa mộng tưởng tự sự của mình.

## Thiết kế cho ludoaesthetics

Mục đích của việc thiết kế cho ludoaesthetics KHÔNG phải là tạo ra những thử thách ngày càng khó hơn để chiều theo trình độ tăng dần của người chơi (dù nói vậy không có nghĩa cách làm đó vô giá trị). Thực chất, nó nhằm khuyến khích người chơi hướng tới cái đẹp trong lối chơi của mình và nghiêng dần về phía bên phải của dải phổ.

Dưới đây là một vài gợi ý về cách thực hiện điều đó.

## Tạo thêm chiều sâu

Chiều sâu (depth) là khoảng không gian mà game cho phép người chơi đưa ra những lựa chọn thú vị bằng bộ công cụ được cung cấp. Để hiểu kỹ hơn về sự khác nhau giữa chiều sâu và độ phức tạp (complexity), bạn có thể xem tập phân tích về Depth vs. Complexity của Extra Credits.

![](img/09.png)

Về cơ bản, độ phức tạp là số lượng các thành phần cấu thành nên một game, còn chiều sâu là mức độ tương tác qua lại giữa các thành phần đó. Bản chất của ludoaesthetics gắn liền với sự chệch khỏi lối tiếp cận mặc định, được định sẵn (hay còn gọi là chơi "đúng sách giáo khoa"). Vì thế, các thành phần ấy càng "trò chuyện" với nhau nhiều bao nhiêu, cơ hội để ludoaesthetics nảy sinh càng lớn bấy nhiêu, bởi khi đó người chơi sẽ tìm ra nhiều cách khác nhau hơn để kiểm soát hoặc thao túng từng thành phần.

[Đọc thêm: Thiết kế cho theorycrafting (lý thuyết hoá lối chơi)]

Chiều sâu gần như là điều kiện tiên quyết để ngay cả khái niệm ludoaesthetics có thể tồn tại. Nếu không có nhiều chiều sâu, khoảng cơ hội cho ludoaesthetics sẽ bị thu hẹp đi đáng kể, hoặc hoàn toàn biến mất.

## Tạo ra những mô thức gợi mở khả năng thẩm mỹ trong lối chơi

Tạo thêm chiều sâu không chỉ đơn thuần là nhồi thêm thật nhiều thứ vào game rồi làm chúng trở nên khó hiểu hết mức có thể. Nó còn là việc rải những mẩu bánh mì dẫn đường để gợi ý rằng mọi thứ còn nhiều tầng ý nghĩa hơn vẻ bề ngoài, từ đó khích lệ người chơi khám phá thêm những khả năng mới. Vậy nên thêm kiểu chiều sâu nào? Và truyền đạt nó ra sao?

Dưới đây là hình minh hoạ khái niệm cho một chuỗi thử thách thường thấy trong video game.

![](img/10.png)

Mỗi thử thách được biểu diễn bằng một cửa sổ thất bại và một cửa sổ thành công. Những cửa sổ này có thể mang tính không gian, thời gian, biểu tượng, chiến thuật, hoặc kết hợp tất cả. Chúng là những vùng mà người chơi bước vào khi hành xử theo một cách nhất định đã được dự liệu. Thứ hai, đường màu đen đại diện cho chuỗi thao tác tương tác của người chơi: đi qua chỗ nào và rẽ hướng nào tiếp theo để vượt qua chuỗi thử thách mà không sẩy chân vào các cửa sổ thất bại.

Chẳng hạn, giả sử ta có một tình huống trong game platformer 3D nơi người chơi đứng trước một cái hố, và bên kia hố chếch về phía bên phải có một bệ đứng hẹp. Trong kịch bản đó, ta có thể coi cửa sổ thất bại bao gồm toàn bộ các hành vi khiến người chơi rơi tọt xuống hố, còn cửa sổ thành công bao gồm những hành vi giúp người chơi đáp an toàn lên bệ đứng bên kia.

Bây giờ hãy xem lại chính sơ đồ thử thách ở trên, nhưng lần này có một chút sắp xếp đầy chủ ý.

![](img/11.png)

Như bạn thấy, kích thước của các cửa sổ thất bại và cửa sổ thành công giữ nguyên hoàn toàn, nhưng vị trí của các cửa sổ thành công đã được xê dịch để chúng hơi thẳng hàng với nhau (nhưng không thẳng tắp đến mức quá lộ liễu). Bạn có thể thấy lồng bên trong các cửa sổ thành công là một cửa sổ hẹp hơn nhiều, nơi lượng thao tác người chơi cần thực hiện giảm xuống mức tối thiểu. Bước vào cửa sổ này mang lại cơ hội cho một trạng thái dòng chảy (flow) liền mạch trong lối chơi, nơi một chuỗi hành vi có chủ đích và dẫn dắt rõ ràng sẽ giúp người chơi "lướt" qua chuỗi thử thách trông gần như nhẹ nhàng như không. Chính cửa sổ này là nơi ludoaesthetics diễn ra.

Tất nhiên, nhược điểm của nó cũng nhiều vô kể: trong một tình huống thực tế, việc nhận ra một cửa sổ như vậy tồn tại có thể cực kỳ khó. Và để bám trụ bên trong một cửa sổ hẹp như thế, người chơi phải cực kỳ chuẩn xác và/hoặc thông minh trong lối chơi của mình. Bạn có thể hình dung cửa sổ dòng chảy liền mạch này như một "điểm yếu" có chủ đích của thử thách, nơi một đòn đánh duy nhất và tập trung sẽ phá tan toàn bộ màn chơi chỉ trong một nốt nhạc. Nhưng quá trình tìm ra điểm yếu ấy và tung ra cú dứt điểm với độ chính xác cao có thể đòi hỏi vô số lần thử và sai, và đôi khi cực kỳ mệt mỏi và/hoặc khó nhằn.

## Một ví dụ từ Master Spy

Một biểu hiện phổ biến của ludoaesthetics chính là speedrun (chơi phá đảo tốc độ). Với đa số game, hoàn thành thật nhanh không phải là mục tiêu chính mà game hướng tới. Game hiếm khi được thiết kế để speedrun, và hầu hết người chơi chẳng cần phải phá đảo với tốc độ cao mới khỏi bỏ lỡ nội dung nào. Vì vậy, speedrun từ lâu vẫn là một dạng thử thách tự đặt ra khá tuỳ hứng của những người muốn tìm kiếm cảm giác tận hưởng sâu hơn từ game yêu thích của họ.

Tuy nhiên, vẫn có một vài ngoại lệ. Và bạn có thể bắt gặp đúng cái cửa sổ dòng chảy liền mạch nói trên trong những màn chơi như thế này từ game Master Spy của Kris Truitt.

![](img/12.gif)

Trong game này, bạn vào vai Master Spy, đột nhập vào những toà nhà, cung điện và pháo đài được canh phòng cẩn mật đến mức nực cười với hàng tá kẻ địch, cạm bẫy và cơ quan cản đường. Và thứ duy nhất bạn có trong tay chỉ là một chiếc áo choàng tàng hình giúp bạn lẻn qua tầm mắt của một số kẻ địch, nhưng đổi lại làm giảm một nửa tốc độ di chuyển.

Trong ví dụ ở trên, mục tiêu của bạn là lấy tấm thẻ khoá ở phía bên kia bức tường hơi chếch về bên phải điểm xuất phát, rồi thoát ra an toàn qua cánh cửa trắng ngay phía trên điểm xuất phát. Và dù chiếc áo choàng giúp bạn qua mắt lính gác, nó lại hoàn toàn vô dụng trước lũ chó canh — chúng có thể đánh hơi thấy bạn kể cả khi đang tàng hình và sẽ lao vút tới tấn công với tốc độ kinh hoàng ngay khi bạn đặt chân lên cùng mặt sàn với chúng.

Thế nên chuỗi hành động bạn phải thực hiện ở màn này là: đầu tiên bật tàng hình, thả người xuống khỏi gờ đầu tiên để vượt qua tên lính gác thứ nhất, rồi lập tức tắt tàng hình để lấy lại tốc độ vì áo choàng chẳng có tác dụng gì trước lũ chó đang lao tới. Tiếp đó, trước khi con chó đầu tiên kịp chạm tới bạn, chạy tiếp sang phải rồi nhanh chóng nhảy lên. Tiếp tục nhảy để lấy thẻ khoá trong lúc né con chó thứ hai và thứ ba. Bật tàng hình lên, rồi nhảy lên gờ có ba tên lính gác đang đi tuần. Cuối cùng, nhảy sang trái để tới đích.

Tuy nhiên, như bạn thấy trong đoạn ghi hình ở trên (từ một speedrunner có biệt danh Obidobi), ngay khi người chơi vừa đặt chân lên gờ có ba tên lính gác đang di chuyển bên phải, cả ba tên lính vừa đúng lúc quay đầu sang hướng ngược lại và bước đi khỏi phía người chơi — nhờ đó người chơi hoàn toàn không phải bật tàng hình và bị giảm một nửa tốc độ. Rồi ngay trước khi người chơi chạm tới cánh cửa trắng, tên lính gác ở ngoài cùng bên phải vừa kịp sắp đụng tường để quay đầu lại sang trái. Đây là một cửa sổ thành công nhỏ xíu đến mức nếu người chơi không bắt đầu di chuyển ngay tức khắc lúc màn chơi khởi động và giữ trạng thái không tàng hình ở đoạn cuối, họ sẽ thất bại. Màn chơi được thiết kế sao cho có thể giải quyết trọn vẹn mà không lãng phí dù chỉ một khoảnh khắc hay một thao tác nào.

Chơi theo kiểu này có khó hơn đáng kể không? Có. Sự sắp xếp này có thực sự bắt buộc không? Không hẳn. Nhưng nhà thiết kế đã dựng màn chơi với dự tính rằng sẽ có người speedrun game và tìm cách tối ưu thời gian ở từng màn. Nhờ vậy, các màn chơi trong Master Spy được thiết kế để ngay khi người chơi bắt đầu muốn speedrun, họ sẽ dễ dàng nhận ra cửa sổ dòng chảy liền mạch ngọt ngào đó. Khám phá ra nó là một trải nghiệm thoả mãn đến vô cùng.

## Đảm bảo khả năng sử dụng

Như thường lệ, người làm game rất dễ bị quá lý tính khi nói về thiết kế rồi quên mất điểm cân bằng — thứ mà gần như mọi công việc thiết kế đều xoay quanh.

Trong trường hợp này, điều quan trọng là các nhà thiết kế phải đảm bảo rằng bất kỳ công cụ nào họ tạo ra để người chơi chạm tới ludoaesthetics đều PHẢI có ít nhất một mức độ khả năng sử dụng nào đó, ngay cả khi nó cực kỳ ngách hoặc cực kỳ khó thực hiện. Những thứ chẳng phục vụ mục đích gì và chẳng mang ý nghĩa gì thì KHÔNG mang tính thẩm mỹ. Giả sử bạn có một game RPG, và một người chơi bỏ công sức xây dựng một hướng phát triển nhân vật (build) khác thường vì họ nhìn thấy một tiềm năng nào đó cho tương lai, để rồi khi xây xong mới tá hỏa nhận ra meta của game đã thay đổi và cửa sổ cơ hội cho lối build đó đã trôi qua từ lâu. Điều đó đồng nghĩa toàn bộ chiều sâu bạn bỏ công thêm vào, cùng với ludoaesthetics mà bạn định tạo ra khi cho phép người chơi đi theo hướng ấy, hoàn toàn vô dụng và đổ sông đổ bể. Vì vậy hãy luôn nhớ đảm bảo khả năng sử dụng cho mọi thứ bạn đưa vào game.

## Kết luận

Độ khó tự nhiên (organic difficulty) và ELS không chỉ — và không nhất thiết — là một giải pháp thay thế khác cho toàn bộ bài toán độ khó. Thay vào đó, chúng đại diện cho một sự chuyển dịch hệ hình hoàn toàn: rời khỏi tư duy cho rằng game phải tìm những cách ngày càng phức tạp để phục vụ người chơi ở nhiều trình độ khác nhau, để hướng tới một triết lý thiết kế nơi người chơi được trao sẵn những công cụ tích hợp ngay trong bối cảnh của game để tự định đoạt độ khó cho mình ở bất kỳ thời điểm nào, mà không phá vỡ sự nhập tâm cũng như không phải gánh thêm mặc cảm xấu hổ. Chỉ giữ người chơi ở nguyên một mức độ khó suốt cả game, hay tự động điều chỉnh độ khó theo thời gian thực cho vừa với họ là chưa đủ. Theo tôi, tốt nhất là hãy để người chơi tự nêm nếm theo khẩu vị của mình. Chỉ cần chắc chắn rằng bản thân quá trình nấu nướng và trò chơi là một.

## Tài liệu tham khảo

1. The Designer's Notebook: Difficulty Modes and Dynamic Difficulty Adjustment (2008) của Earnest Adams. Truy cập tại https://www.gamasutra.com/view/feature/132061/the_designers_notebook_.php

2. The case for dynamic difficulty adjustment in games (2005) của Robin Hunicke

3. Cognitive Flow: The Psychology of Great Game Design (2012) của Sean Baron. Truy cập tại http://www.gamasutra.com/view/feature/166972/cognitive_flow_the_psychology_of_.php

4. Depth vs. Complexity (2013) của Extra Credits. Xem tại https://www.youtube.com/watch?v=jVL4st0blGU

5. The True Genius of Dark Souls II (2014) của Extra Credits. Xem tại https://www.youtube.com/watch?v=MM2dDF4B9a4

6. What Makes Celeste's Assist Mode Special | Game Maker's Toolkit (2018) của Mark Brown. Xem tại https://www.youtube.com/watch?v=NInNVEHj_G4
