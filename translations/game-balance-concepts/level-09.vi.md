# Level 9: Cơ chế bất bắc cầu

Nguyên tác: https://gamebalanceconcepts.wordpress.com/2010/09/01/level-9-intransitive-mechanics/ (Ian Schreiber, CC BY 3.0)

[1] **Đọc/Chơi**

[2] Xem mục “tài liệu bổ sung” ở cuối bài viết này để đọc thêm.

[3] **Tuần này**

[4] Chào mừng bạn trở lại! Hôm nay chúng ta sẽ học cách cân bằng các cơ chế bất bắc cầu (intransitive mechanics). Nhắc lại một chút, “bất bắc cầu” (intransitive) chỉ là cách nói kiểu mọt sách cho “những game giống *Oẳn tù tì* (*Rock-Paper-Scissors*, gọi tắt là RPS)” – tức là những game không có một chiến lược trội (dominant strategy) duy nhất nào, vì thứ gì cũng có thể bị một thứ khác đánh bại.

[5] Chúng ta thấy các cơ chế bất bắc cầu trong game mọi lúc mọi nơi. Trong game đối kháng, một khuôn mẫu điển hình là đòn đánh thường bị chặn đòn khắc chế, chặn đòn bị vật khắc chế, và vật bị đòn đánh thường khắc chế. Trong game chiến thuật thời gian thực, một khuôn mẫu điển hình là bạn có đơn vị bay có thể tiêu diệt bộ binh, bộ binh lại khắc chế tốt cung thủ, và cung thủ thì rất giỏi bắn hạ đơn vị bay. Game chiến thuật theo lượt thường có một số đơn vị khắc chế tốt các đơn vị khác, chẳng hạn như xe tăng hạng nặng thua bộ binh chống tăng, bộ binh chống tăng thua bộ binh thường, còn bộ binh thường lại thua xe tăng hạng nặng. Game bắn súng góc nhìn thứ nhất đôi khi có mối quan hệ bất bắc cầu giữa các vũ khí hoặc phương tiện khác nhau, như súng phóng tên lửa rất mạnh khi đấu với xe tăng (vì xe tăng chậm và dễ bắn trúng), xe tăng lại mạnh khi đấu với xe cơ giới hạng nhẹ (vốn bị tiêu diệt bởi tốc độ bắn nhanh của xe tăng một khi lọt vào tầm bắn), còn xe hạng nhẹ đến lượt mình lại mạnh khi đấu với súng phóng tên lửa (vì chúng có thể lạng lách né tránh những quả tên lửa bay chậm). Các game MMO và RPG trên bàn cũng thường có một số lớp nhân vật đặc biệt giỏi khi đối đầu với các lớp nhân vật khác. Thế nên bạn có thể thấy cơ chế bất bắc cầu xuất hiện ở đủ mọi nơi.

[6] Một số mối quan hệ trong số này có thể không hiện rõ ngay lập tức. Ví dụ, hãy xét một game trong đó một loại đơn vị có đòn tấn công tầm xa, nhưng bị đánh bại bởi một đơn vị tấn công tầm gần có khả năng tàng hình; đơn vị này lại bị đánh bại bởi một đơn vị tấn công tầm trung có ra-đa phát hiện mục tiêu tàng hình; và đơn vị tấn công tầm trung dĩ nhiên lại yếu thế trước đơn vị tấn công tầm xa.

[7] Đôi khi nó thuần túy mang tính toán học; trong *Magic: the Gathering*, một sinh vật 1/3 sẽ thua khi giao chiến với một sinh vật 3/2, con này lại thua một sinh vật 2/1 có First Strike, và con này đến lượt nó lại thua sinh vật 1/3 ban đầu. Trong metagame của một game CCG, bạn thường có ba hoặc bốn bộ bài hàng đầu, mỗi bộ được thiết kế để đánh bại một hoặc nhiều bộ bài còn lại. Những thứ kiểu này thậm chí không *nhất thiết* được thiết kế với chủ đích bất bắc cầu, nhưng cuối cùng điều đó vẫn xảy ra.

[8] **Lời giải cho các cơ chế bất bắc cầu**

[9] Hôm nay chúng ta sẽ xắn tay áo lao vào một số phép toán nặng đô nhất từ đầu khoá học đến giờ, mượn khi cần các công cụ từ đại số, đại số tuyến tính và lý thuyết trò chơi. Trong quá trình đó, chúng ta sẽ học cách giải các cơ chế bất bắc cầu, để hiểu sâu hơn cách chúng vận hành trong game của mình và những gì chúng ta có thể kỳ vọng từ hành vi người chơi ở trình độ cao thủ.

[10] Một “lời giải” ở đây trông như thế nào? Nó không thể là một đường cong chi phí (cost curve), bởi mỗi lựa chọn lúc thắng lúc thua. Thay vào đó, nó là một *tỷ lệ* cho biết bạn chọn mỗi phương án sẵn có thường xuyên đến mức nào, và bạn kỳ vọng đối thủ chọn mỗi phương án của *họ* thường xuyên ra sao. Ví dụ, xây dựng một đạo quân gồm 30% cung thủ, 50% bộ binh, 20% đơn vị bay (hay tỷ lệ 3:5:2) có thể là lời giải cho một game bất bắc cầu có các đơn vị đó, trong những điều kiện nhất định.

[11] Là một nhà thiết kế game, bạn có thể muốn một số đối tượng nhất định trong game được dùng nhiều hơn hoặc ít hơn các đối tượng khác, và bằng cách thay đổi chi phí tương đối cũng như độ sẵn có của từng đối tượng, bạn có thể thay đổi tổ hợp tối ưu mà người chơi sẽ dùng khi chơi. Bằng cách thiết kế game có chủ đích để sở hữu một hoặc nhiều chiến lược tối ưu theo ý muốn của bạn, bạn sẽ biết trước game nhiều khả năng sẽ phát triển theo hướng nào. Chẳng hạn, bạn có thể muốn một số tình huống nhất định chỉ xảy ra hiếm hoi trong trận đấu bình thường nhưng lại thật hoành tráng khi chúng diễn ra, và nếu bạn hiểu chi phí ảnh hưởng ra sao đến tần suất tương đối, bạn có thể cố ý thiết kế game theo đúng kiểu đó. (Hoặc, nếu trong quá trình playtest bạn thấy người chơi đang dùng một thứ nhiều hơn hẳn thứ khác, kiểu phân tích này có thể giúp làm sáng tỏ nguyên nhân vì sao.)

[12] **Ai quan tâm chứ?**

[13] Cũng đáng để đặt câu hỏi rằng: nếu mọi cơ chế bất bắc cầu chỉ là những phiên bản tô vẽ cầu kỳ hơn của *Oẳn tù tì*, thì sức hấp dẫn nằm ở đâu? Ít ai chơi *Oẳn tù tì* để giải trí, vậy tại sao họ lại thích một game chỉ dùng đúng cơ chế đó rồi khoác cho nó lớp áo khác?

[14] Trước hết, một game bất bắc cầu chí ít cũng thú vị hơn một game chỉ có một chiến lược trội duy nhất (“Búa-Búa-Búa”) vì bạn sẽ thấy lối chơi đa dạng hơn. Thứ hai, một *cơ chế* bất bắc cầu nằm trong một game lớn hơn vẫn có thể cho phép người chơi thay đổi hoặc điều chỉnh chiến lược giữa trận. Người chơi có thể đưa ra những lựa chọn nhất định dựa trên những gì họ quan sát thấy người chơi khác đang làm ngay lúc đó (theo thời gian thực), đặc biệt trong các game hành động nơi bạn phải phản ứng trước phản ứng của đối thủ đối với phản ứng của bạn trước hành động của họ chỉ trong vài mili giây.

[15] Trong các game có cơ chế hù doạ đánh lừa (bluffing), người chơi có thể đưa ra lựa chọn dựa trên những gì họ quan sát thấy đối thủ làm trong quá khứ và cố dùng điều đó để suy đoán nước đi tương lai, điều này đặc biệt thú vị ở các game có thông tin một phần nhưng không đầy đủ (như *Poker*). Vì vậy, hy vọng bạn có thể thấy rằng việc một game sở hữu một cơ chế bất bắc cầu không hề có nghĩa là nó tẻ nhạt như *Oẳn tù tì*.

[16] Thêm vào đó, cơ chế bất bắc cầu còn đóng vai trò như một loại “phanh khẩn cấp” kìm hãm các chiến lược trội vượt tầm kiểm soát. Ngay cả khi bạn không biết chính xác chiến lược mạnh nhất trong game của mình là gì, nếu mọi chiến lược đều có mối quan hệ bất bắc cầu, ít nhất bạn cũng biết sẽ không tồn tại một chiến lược trội duy nhất nào vô hiệu hoá tất cả các chiến lược khác, vì nó sẽ yếu trước ít nhất một chiến lược khắc chế khác. Ngay cả khi bản thân game bị mất cân bằng, cơ chế bất bắc cầu vẫn cho phép metagame tự điều chỉnh – đây không phải là thứ lý tưởng để dựa dẫm hoàn toàn (làm vậy sẽ là kiểu thiết kế rất lười biếng), nhưng có lưới an toàn vẫn tốt hơn là không nếu bạn sắp phát hành một game mà sau đó khó lòng thực hiện những thay đổi lớn về cân bằng game.

[17] Vậy nên, nếu tôi đã thuyết phục được bạn rằng cơ chế bất bắc cầu rất đáng để đưa vào ít nhất là *một số* thể loại game, hãy sẵn sàng và cùng học cách giải chúng nào!

[18] **Giải bài toán RPS cơ bản**

[19] Hãy bắt đầu bằng cách giải trò *Oẳn tù tì* cơ bản để xem cách làm này vận hành ra sao. Vì về mặt lý thuyết mỗi nước ra đều mạnh ngang nhau, chúng ta sẽ *kỳ vọng* tỷ lệ là 1:1:1, nghĩa là bạn chọn mỗi nước với tần suất như nhau. Và đó *đúng là* điều chúng ta sẽ tìm ra, nhưng điều quan trọng là phải hiểu cách đi tới kết quả đó để còn giải được những bài toán phức tạp hơn.

[20] Trước tiên, hãy xem xét các kết quả có thể xảy ra. Hãy gọi các nước ra của đối thủ là r, p và s, còn các nước của chúng ta là R, P và S (chúng ta được dùng chữ in hoa vì chúng ta ngầu mà). Vì thắng và thua tương đương và đối lập nhau (tức là một trận thắng + một trận thua sẽ bù trừ cho nhau) còn hoà nằm đúng ở giữa, hãy quy ước thắng là +1 điểm, thua là -1 điểm, và hoà là 0 điểm. Phép toán ở đây thực ra sẽ đúng với *bất kỳ* giá trị điểm nào, nhưng những con số này giúp việc tính toán dễ nhất. Bây giờ chúng ta lập một bảng kết quả:

[21] r           p          s

[22] R          0          -1         +1

[23] P          +1        0          -1

[24] S          -1         +1        0

[25] Tất nhiên, đây là nhìn từ góc độ của *chúng ta* – ví dụ, nếu chúng ta ra Búa (R - Rock) và đối thủ ra Kéo (s - scissors), chúng ta thắng, ghi ròng +1 vào điểm số của mình. Bảng của đối thủ sẽ ngược lại.

[26] Hãy nhìn nhận lại vấn đề này một chút, bằng cách gọi r, p và s là *xác suất* (probability) để đối thủ ra từng nước tương ứng. Ví dụ, giả sử bạn biết trước đối thủ đang dùng chiến lược r=0.5, p=s=0.25 (tức là cứ mỗi lần ra Bao hoặc Kéo thì họ ra 2 lần Búa). Chiến lược khắc chế tốt nhất là gì?

[27] Để trả lời câu hỏi đó, chúng ta có thể lập một hệ ba phương trình cho biết phần thưởng (payoff) của bạn cho từng nước ra:

- [28] Phần thưởng của R = 0r + (-1)p + 1s = s-p
- [29] Phần thưởng của P = 1r + 0p + (-1)s = r-s
- [30] Phần thưởng của S = (-1)r + 1p + 0s = p-r

[31] Vậy dựa trên các xác suất đó, bạn có thể tính được phần thưởng. Trong trường hợp đối thủ thích ra Búa kia, các phần thưởng lần lượt là R=0, P=0.25, S=-0.25. Vì P có phần thưởng tốt nhất trong cả ba nước, giả sử đối thủ không thay đổi chiến lược chút nào, chiến lược khắc chế tốt nhất của chúng ta là lần nào cũng ra Bao, và chúng ta kỳ vọng sẽ lời 0.25 điểm mỗi lượt – tức là cứ bốn lượt ra tay, chúng ta sẽ thắng nhiều hơn thua một ván. Thực tế, chúng ta sẽ thấy rằng nếu đối thủ chỉ cần ra Búa nhiều hơn các nước khác một *chút xíu nhỏ nhoi nhất thôi*, phần thưởng ròng cho P vẫn sẽ cao hơn các nước khác, và chiến lược tốt nhất của chúng ta *vẫn* là ra Bao 100% thời gian, cho đến khi đối thủ điều chỉnh chiến lược của họ. Điều này rất có ý nghĩa; nó cho ta thấy một cơ chế bất bắc cầu vô cùng mong manh, và chỉ một chút mất cân đối nhỏ từ phía người chơi cũng có thể tạo ra một chiến lược trội hoàn toàn cho phía đối thủ.

[32] Tất nhiên, khi đấu với một đối thủ là con người và họ nhận ra chúng ta lúc nào cũng ra P, chiến lược khắc chế của họ sẽ là ra tỷ lệ s cao hơn, điều này lại buộc chúng ta phải ra một ít R, rồi khiến họ ra p, làm chúng ta ra S, lại khiến họ ra r, và cứ thế xoay vòng mãi. Nếu cả hai chúng ta liên tục điều chỉnh chiến lược để khắc chế lẫn nhau, liệu có bao giờ chúng ta đạt đến một điểm mà cả hai đều đang chơi tốt nhất có thể không? Về lâu dài, liệu chúng ta có tiến tới một trạng thái ổn định nào đó không?

[33] **Một vài định lý toán học**

[34] Trước khi trả lời câu hỏi đó, có vài điều tôi xin nhờ bạn tin tôi trước đã; những người thông minh hơn tôi thực sự đã chứng minh chúng bằng toán học, nhưng đây không phải khoá học về chứng minh toán học nên tôi xin phép lướt qua phần đó. Hy vọng bạn thông cảm cho tôi chuyện này.

[35] Thứ nhất là nếu các cơ chế game có tính đối xứng (tức là cả hai người chơi có chính xác cùng một tập lựa chọn và chúng hoạt động y hệt nhau), lời giải cuối cùng sẽ giống nhau cho cả hai người chơi; xác suất đối thủ chọn Búa sẽ bằng đúng xác suất của chúng ta.

[36] Thứ hai là mỗi phần thưởng phải bằng với các phần thưởng khác; tức là R = P = S; nếu bất kỳ chiến lược nào *đáng* được chọn, nó sẽ mang lại phần thưởng ngang bằng mọi chiến lược hợp lệ khác, bởi vì nếu phần thưởng của nó thấp hơn các chiến lược khác thì nó sẽ không còn đáng chọn nữa (bạn chỉ việc chọn thứ khác có phần thưởng cao hơn), còn nếu cao hơn các chiến lược khác thì bạn sẽ chọn độc mỗi nó và phớt lờ mọi thứ còn lại. Do đó, *tất cả* các nước đi tiềm năng đáng được thực hiện đều có cùng phần thưởng.

[37] Cuối cùng, riêng trong các *game tổng bằng không* (*zero-sum*) đối xứng, phần thưởng cho mọi lựa chọn đều phải bằng không (vì phần thưởng của cả hai người chơi sẽ như nhau do tính đối xứng, và cách duy nhất để hai phần thưởng cộng lại bằng không mà vẫn bằng nhau là cả hai đều bằng không).

[38] Tóm lại:

- [39] Mọi phần thưởng đáng để lựa chọn đều mang lại mức phần thưởng bằng nhau.
- [40] Các game tổng bằng không đối xứng có mọi phần thưởng đều bằng không.
- [41] Các game đối xứng có cùng một lời giải cho mọi người chơi.

[42] **Hoàn tất lời giải RPS**

[43] Hãy quay lại các phương trình của chúng ta. *Oẳn tù tì* là một game tổng bằng không đối xứng, nên:

- [44] R = P = S = 0.

[45] Vì đối thủ *bắt buộc* phải chọn đúng một nước ra, chúng ta cũng biết tổng xác suất các nước ra của họ bằng 100%:

- [46] r + p + s = 1

[47] Từ đây chúng ta có thể giải hệ phương trình bằng phương pháp thế:

- [48] R = 0 = s-p, suy ra p=s
- [49] P = 0 = r-s, suy ra r=s
- [50] S = 0 = p-r, suy ra p=r
- [51] r+p+s = r+r+r = 1, suy ra **r=1/3**
- [52] Vì r=p=s, nên **p=1/3**, **s=1/3**

[53] Vậy lời giải của chúng ta là đối thủ nên ra r, p và s mỗi nước với xác suất 1/3. Điều này hàm ý rằng trước một đối thủ ra tay hoàn toàn ngẫu nhiên thì chúng ta chọn gì *cũng chẳng quan trọng*, cơ hội thắng của chúng ta vẫn như nhau dù chọn thế nào. Dĩ nhiên, đối thủ cũng biết điều này, nên nếu chúng ta chọn một chiến lược lệch tỷ lệ, họ có thể thay đổi tỷ lệ ra tay để đánh bại chúng ta; chiến lược tốt nhất của chúng ta cũng là chọn mỗi nước với xác suất 1/3.

[54] Lưu ý rằng khi chơi thực tế, điều này không có nghĩa là chiến lược tốt nhất là thực sự chơi ngẫu nhiên (kiểu như lén gieo xúc xắc trước mỗi lượt)! Như tôi đã nói trước đây, khi con người *cố* hành động ngẫu nhiên, họ thường làm chuyện đó rất tệ, nên ngoài đời thực chiến lược tốt nhất vẫn là chơi mỗi nước với tần suất ngang nhau, nhưng đồng thời việc bạn chọn nước *nào* lại phụ thuộc vào khả năng phát hiện và khai thác quy luật trong lối chơi của đối thủ, trong khi vẫn che giấu mọi quy luật lộ liễu trong lối chơi của chính mình. Vì vậy, lời giải 1:1:1 của chúng ta không bảo bạn phải ra nước nào tại một thời điểm cụ thể (đó thực chất là nơi kỹ năng của trò chơi thể hiện), mà chỉ nói rằng về lâu dài chúng ta kỳ vọng chiến lược tối ưu sẽ mang tỷ lệ 1:1:1 (vì bất kỳ sự chệch khỏi tỷ lệ đó đều dâng cho đối thủ một chiến lược thắng bạn nhiều hơn cho đến khi bạn tự điều chỉnh chiến lược quay về 1:1:1).

[55] **Giải bài toán RPS với cách tính điểm không đồng đều**

[56] Ví dụ vừa rồi ổn thoả cả cho *Oẳn tù tì*, nhưng làm sao chúng ta áp dụng nó vào thứ gì đó thú vị hơn một chút? Ở bước tiếp theo, hãy thử thay đổi cơ chế tính điểm. Chẳng hạn, trong game đối kháng có một hệ thống bất bắc cầu phổ biến là đòn đánh thắng vật, vật thắng chặn đòn, và chặn đòn thắng đòn đánh, nhưng mỗi hành động này lại gây lượng sát thương khác nhau, nên chúng thường cho kết quả khác nhau theo nghĩa mỗi lựa chọn đặt cược một mức rủi ro khác nhau. *Oẳn tù tì* sẽ thay đổi thế nào khi chúng ta đụng vào các chi phí?

[57] Đây là một ví dụ. Giả sử tôi đặt ra một luật mới: mỗi trận thắng bằng Búa được tính điểm gấp đôi. Bạn cũng có thể hình dung nó tương đương thế này: trong một game đối kháng, đòn đánh gây sát thương bình thường, chặn đòn cũng gây lượng sát thương ngang đòn đánh (giả sử chặn đòn thành công cho phép phản công), nhưng đòn vật lại gây sát thương *gấp đôi* so với đòn đánh hay chặn đòn. Nhưng ở đây cứ nói gọn là “mỗi trận thắng bằng Búa được tính điểm gấp đôi” cho đơn giản. Điều đó ảnh hưởng đến các xác suất của chúng ta ra sao?

[58] Một lần nữa chúng ta bắt đầu với bảng phần thưởng:

[59] r           p          s

[60] R          0          -1         +2

[61] P          +1        0          -1

[62] S          -2         +1        0

[63] Sau đó chúng ta dùng bảng này để lập ba phương trình phần thưởng:

- [64] R = 2s-p
- [65] P = r-s
- [66] S = p-2r

[67] Một lần nữa, đây là game tổng bằng không và đối xứng, cả chúng ta lẫn đối thủ đều phải chọn đúng một nước ra, nên ta vẫn có:

- [68] R = P = S = 0
- [69] r+p+s = 1

[70] Ta lại giải tiếp:

- [71] R = 0 = 2s-p, suy ra 2s = p
- [72] P = 0 = r-s, suy ra r = s
- [73] S = 0 = p-2r, suy ra 2r = p
- [74] r+p+s = r+2r+r = 1, suy ra **r=1/4**
- [75] r=s, suy ra **s=1/4**
- [76] 2r=p, suy ra **p=1/2**

[77] Thế là ở đây chúng ta thu được một kết quả bất ngờ: nếu chúng ta nhân đôi điểm thắng cho *Búa*, kết quả cuối cùng lại là *Bao* được chọn một nửa số lần, trong khi Búa và Kéo mỗi thứ được chọn một phần tư số lần! Đây là đáp án mà bạn khó có thể tự nghĩ ra nếu không tính toán, nhưng nhìn lại thì nó hoàn toàn hợp lý: vì Kéo là một nước đi quá mạo hiểm, người chơi sẽ ít chọn nó hơn. Nếu bạn biết đối thủ ít khả năng ra Kéo, thì Bao nhiều khả năng sẽ hoà hoặc thắng, nên thực chất chính Bao (chứ không phải Búa) mới là nước được dùng nhiều hơn.

[78] Vì thế, nếu bạn có một game đối kháng nơi một cú vật thành công gây sát thương gấp đôi một đòn đánh thành công hay một pha chặn đòn thành công, còn chặn đòn và đòn đánh gây sát thương ngang nhau, thì thực tế bạn nên kỳ vọng thấy số lần tung *đòn đánh* nhiều gấp đôi số lần vật hoặc chặn đòn!

[79] **Giải bài toán RPS với chiến thắng không trọn vẹn**

[80] Giả sử chúng ta tính thêm chi phí tài nguyên vào đây. Game đối kháng thường không có “chi phí” gắn với việc tung một chiêu thức (có chăng là thời gian), nhưng game RTS thì thường có chi phí tài nguyên thực sự để sản xuất đơn vị.

[81] Hãy lấy một game RTS đơn giản trong đó bạn có hiệp sĩ (Knight) đánh bại cung thủ (Archer), cung thủ đánh bại đơn vị bay (Flier), và đơn vị bay đánh bại hiệp sĩ. Giả sử thêm rằng nếu bạn cử một loại đơn vị đấu với cùng loại đơn vị đó, chúng sẽ tiêu diệt lẫn nhau nên không bên nào lời hay lỗ ròng, nhưng với bên thắng thì hơi khác một chút. Giả sử khi hiệp sĩ tấn công cung thủ, họ thắng, nhưng vẫn mất 20% máu vì loạt tên bắn mở màn trước khi kịp áp sát. Còn khi đấu với đơn vị bay, cung thủ mất 40% máu do đòn phản công. Nhưng khi đấu với hiệp sĩ, đơn vị bay không chịu chút sát thương nào, vì hiệp sĩ chẳng làm được gì ngoài việc đứng yên chịu trận (kiếm của họ không hiệu quả lắm trước những kẻ địch bay cao cả trăm feet phía trên, ném đá xuống đầu họ từ trên không). Cuối cùng, giả sử hiệp sĩ tốn 50 vàng, cung thủ tốn 75 vàng, và đơn vị bay tốn 100 vàng. *Giờ* thì mọi chuyện sẽ vận hành ra sao?

[82] Chúng ta bắt đầu bằng bảng phần thưởng:

[83] k                                              a                                              f

[84] K         50-50=0                                  (-50\*0.2)+75=+65                  -50

[85] A         -75+(0.2\*50)= -65                  75-75=0                                  (-75\*0.4)+100=+70

[86] F          +50                                          -100+(75\*0.4)= -70                100-100=0

[87] Giải thích rõ hơn: nếu cả hai cùng chọn một loại đơn vị thì kết quả cuối cùng bằng không, điều đó hiển nhiên thôi, nhưng thực chất chuyện đang diễn ra là cả hai đều trả cùng một mức chi phí và cùng mất đơn vị đó. Vậy nên cả hai thực ra đều chịu *lỗ* ròng, nhưng *tính tương đối giữa hai bên với nhau* thì đây vẫn là tổng bằng không (ví dụ, với Knight đấu Knight, ta lời +50 vàng so với đối thủ nhờ hạ gục Knight của họ, nhưng đồng thời mất -50 vàng vì Knight của chính ta cũng chết theo, cộng hai kết quả đó lại ta có mức lời ròng bằng không).

[88] Thế còn khi Knight của ta gặp Archer của địch thì sao? Ta hạ gục Archer của họ, tức là có lợi thế trị giá 75 vàng, nhưng họ cũng làm giảm 20% HP của Knight bên ta, nên bạn có thể coi như ta mất 20% trong chi phí 50 vàng của Knight, đồng nghĩa mất tương đương 10 vàng trong pha giao tranh đó. Vì vậy kết quả thực tế là ta lời 65 vàng.

[89] Khi Knight của ta gặp Flier của địch, ta mất Knight nên lỗ 50 vàng. Nó chẳng hề gây chút tổn hại nào cho đối thủ. Vậy chi phí 100 vàng của Flier đóng vai trò ở đâu? Trong trường hợp này thực ra nó không xuất hiện – đối thủ vẫn còn nguyên con Flier sau màn đụng độ, nên họ vẫn đang có một Flier trị giá 100 vàng trên bản đồ, họ chẳng mất gì cả… ít nhất là chưa!

[90] Vì thế trong trường hợp chi phí khác nhau hoặc chiến thắng không trọn vẹn, phần khó duy nhất chỉ là chỉnh lại bảng phần thưởng của bạn. Từ đó trở đi, quy trình hoàn toàn y hệt:

- [91] K = 0k + 65a + (-50)f = 65a-50f
- [92] A = (-65)k + 0a + 70f = 70f-65k
- [93] F = 50k + (-70)a + 0f = 50k-70a
- [94] K = A = F = 0
- [95] k+a+f = 1

[96] Giải ra, ta tìm được:

- [97] K = 0 = 65a-50f, suy ra 65a = 50f
- [98] A = 0 = 70f-65k, suy ra 70f = 65k, suy ra f = (13/14)k
- [99] F = 0 = 50k-70a, suy ra 50k = 70a, suy ra a = (10/14)k
- [100] k+a+f = k + (10/14)k + (13/14)k = (37/14)k = 1, suy ra **k = 14/37**
- [101] f = (13/14)k = (13/14)(14/37), suy ra **f = 13/37**
- [102] a = (10/14)k = (10/14)(14/37), suy ra **a = 10/37**

[103] Trong trường hợp này bạn thực tế sẽ thấy một tỷ lệ phân bổ khá đồng đều giữa các đơn vị, trong đó hiệp sĩ xuất hiện nhiều hơn một chút còn cung thủ ít hơn một chút. Nếu muốn đơn vị bay trở nên hiếm hơn, bạn có thể thử điều chỉnh chi phí của chúng, hoặc cho phép hiệp sĩ gây một chút sát thương lên chúng, hay làm điều gì đó tương tự.

[104] **Giải bài toán RPS với cách tính điểm bất đối xứng**

[105] Từ nãy đến giờ ta luôn giả định một game có tính đối xứng: cả hai ta đều có chính xác cùng một tập nước ra, và cả hai đều thắng hoặc thua cùng một lượng điểm theo cùng một bộ luật chơi. Nhưng không phải mọi game bất bắc cầu đều đối xứng hoàn hảo. Ví dụ, giả sử tôi tạo ra một biến thể *Oẳn tù tì* mà mỗi vòng, tôi lật một lá bài mới làm thay đổi phần thưởng khi thắng. Vòng này, lá bài của tôi quy định rằng *đối thủ của tôi* nhận hai điểm cho một trận thắng bằng Búa, còn tôi thì không (tôi vẫn chỉ ghi điểm bình thường). Điều này làm thay đổi mọi chuyện ra sao?

[106] Thực ra nó làm tình huống phức tạp hơn rất nhiều, vì giờ *cả hai* người chơi đều phải tính ra xác suất các nước ra của đối thủ, và những xác suất đó có thể không còn giống nhau nữa! Giả sử Người chơi A có thưởng nhân đôi khi thắng bằng Búa, còn Người chơi B thì không. Chiến lược tối ưu cho cả hai người chơi là gì? Và điều này mang lại cho Người chơi A lợi thế lớn đến mức nào, nếu có? Hãy tìm hiểu bằng cách lập hai bảng phần thưởng.

[107] Bảng phần thưởng của Người chơi A trông như thế này:

[108] rB        pB        sB

[109] RA       0          -1         +2

[110] PA       +1        0          -1

[111] SA       -1         +1        0

[112] Bảng phần thưởng của Người chơi B trông như thế này:

[113] rA        pA       sA

[114] RB       0          -1         +1

[115] PB       +1        0          -1

[116] SB       -2         +1        0

[117] Ở đây ta *có thể* giả định rằng RA=PA=SA và RB=PB=SB, đồng thời rA+pA+sA = rB+pB+sB = 1. Tuy nhiên, ta không thể giả định rằng RA=PA=SA=RB=PB=SB=0, bởi vì ta thực sự không biết liệu phần thưởng của người chơi A và B có bằng nhau không; thực tế, trực giác mách bảo ta rằng có lẽ là không! Giờ ta có hệ phương trình trông khá đáng gờm sau đây:

- [118] RA = 2sB – pB
- [119] PA = rB – sB
- [120] SA = pB – rB
- [121] RB = sA – pA
- [122] PB = rA – sA
- [123] SB = pA – 2rA
- [124] RA = PA = SA
- [125] RB = PB = SB
- [126] rA + pA + sA = 1
- [127] rB + pB + sB = 1

[128] Ta có thể giải hệ này theo cách vất vả là dùng phương pháp thế, nhưng có một cách dễ hơn là dùng ma trận. Cách làm như sau: ta viết lại các bảng phần thưởng dưới dạng ma trận. Đây là ma trận thứ nhất:

[129] RA       0          -1         +2

[130] \[           PA       +1        0          -1         \]

[131] SA       -1         +1        0

[132] Ở đây, cột bên trái biểu diễn vế trái của ba phương trình đầu tiên ở trên, cột thứ hai là rA, cột thứ ba là pA, và cột thứ tư là sA. Ta chỉnh lại hai điểm cho rõ ràng hơn: thứ nhất, hãy chuyển cột ngoài cùng bên trái sang bên phải, việc đó sẽ giúp thao tác dễ hơn; và thứ hai, vì RA=PA=SA, hãy thay tất cả chúng bằng một biến duy nhất là X, biểu diễn phần thưởng ròng cho Người chơi A:

[133] 0          -1         +2        X

[134] \[           +1        0          -1         X         \]

[135] -1         +1        0          X

[136] Đây chỉ là một cách viết tắt cho ba phương trình dưới đây, bỏ qua tên biến nhưng vẫn xếp thẳng hàng chúng theo đúng cùng một thứ tự để mỗi cột đại diện cho một biến khác nhau:

[137] 0rB      -1pB    +2sB    = X

[138] 1rB      +0pB   -1sB     = X

[139] -1rB     +1pB   +0sB    = X

[140] Đại số cho ta biết rằng ta có thể nhân mọi hạng tử trong một phương trình với một hằng số và phương trình vẫn đúng (nghĩa là ta có thể nhân bất kỳ hàng nào của ma trận với bất kỳ giá trị nào và nó vẫn hợp lệ, miễn là ta nhân cả bốn phần tử trong hàng đó với cùng một số). Đại số cũng cho biết ta có thể cộng hai vế của hai phương trình với nhau và kết quả vẫn đúng, nghĩa là ta có thể cộng từng phần tử tương ứng của hai hàng lại và hàng kết quả vẫn hợp lệ (ta có thể thêm nó vào các hàng đã có, hoặc thậm chí thay thế một hàng hiện có bằng kết quả mới). Và ta cũng có thể sắp xếp lại thứ tự các hàng, vì tất cả chúng đều vẫn đúng bất kể ta đặt theo thứ tự nào. Mục tiêu của ta ở đây là đưa ma trận này về cái gọi là *dạng tam giác* (*triangular form*), tức là dạng mà mọi phần tử phía dưới đường chéo đều bằng không, còn bản thân các phần tử trên đường chéo (được đánh dấu hoa thị ở đây) phải khác không:

[141] \*          ?          ?          ?

[142] \[           0          \*          ?          ?          \]

[143] 0          0          \*          ?

[144] Vậy trước hết ta sắp xếp lại chúng bằng cách hoán đổi hàng trên cùng và hàng giữa:

[145] -1         +1        0          X

[146] \[           0          -1         +2        X         \]

[147] +1        0          -1         X

[148] Để khử số +1 ở hàng dưới cùng, ta cộng hàng trên cùng và hàng dưới cùng lại rồi thay kết quả đó vào hàng dưới cùng:

[149] -1         +1        0          X

[150] +          +1        0          -1         X

[151] 0          +1        -1         2\*X

[152] Ma trận của ta lúc này là:

[153] -1         +1        0          X

[154] \[           0          -1         +2        X         \]

[155] 0          +1        -1         2\*X

[156] Giờ ta muốn khử số +1 ở hàng dưới cùng, nên ta cộng hàng giữa và hàng dưới cùng lại rồi thay kết quả vào hàng dưới cùng:

[157] -1         +1        0          X

[158] \[           0          -1         +2        X         \]

[159] 0          0          +1        3\*X

[160] Giờ ta có thể viết chúng lại thành dạng phương trình chuẩn và giải từ dưới lên bằng phương pháp thế:

- [161] +1(sB) = 3\*X, suy ra sB = 3\*X
- [162] -1(pB) +2(sB) = X, suy ra -1(pB)+2(3\*X) = X, suy ra pB = 5\*X
- [163] -1(rB) + 1(pB) = X, suy ra rB = 4\*X

[164] Đến đây ta không thực sự cần biết X bằng bao nhiêu, nhưng ta *biết chắc* rằng tỷ lệ cho Người chơi B là 3 Kéo ứng với 5 Bao và 4 Búa. Vì sB+pB+rB = 1, điều này có nghĩa là:

[165] **rB = 4/12         pB = 5/12        sB = 3/12**

[166] Ta có thể dùng đúng kỹ thuật đó với hệ phương trình thứ hai để tìm ra tỷ lệ tối ưu cho Người chơi A. Một lần nữa, bảng phần thưởng là:

[167] rA        pA       sA

[168] RB       0          -1         +1

[169] PB       +1        0          -1

[170] SB       -2         +1        0

[171] Bảng này trở thành ma trận sau:

[172] 0          -1         +1        RB

[173] \[           +1        0          -1         PB       \]

[174] -2         +1        0          SB

[175] Một lần nữa ta sắp xếp lại, và vì RB=PB=SB, hãy gọi tất cả chúng là một biến mới Y (ta không dùng X để tránh nhầm với biến X trước đó; hãy nhớ rằng phần thưởng cho một người chơi có thể khác với người kia ở đây). Lần này ta hoán đổi hàng dưới cùng và hàng trên cùng, đồng thời thay các phần thưởng bằng Y:

[176] -2         +1        0          Y

[177] \[           +1        0          -1         Y         \]

[178] 0          -1         +1        Y

[179] Để khử số +1 ở hàng giữa, ta phải nhân hàng giữa với 2 trước khi cộng nó vào hàng trên cùng (hoặc nhân hàng trên cùng với 1/2, nhưng tôi thấy nhân với số nguyên dễ hơn là phân số).

[180] -2         +1        0          Y

[181] +          +1\*2    0\*2      -1\*2     Y\*2

[182] 0          +1        -2         Y\*3

[183] Ma trận của ta lúc này là:

[184] -2         +1        0          Y

[185] \[           0          +1        -2         Y\*3     \]

[186] 0          -1         +1        Y

[187] Cộng hàng thứ hai và hàng thứ ba để khử số -1 ở hàng dưới cùng, ta được:

[188] -2         +1        0          Y

[189] \[           0          +1        -2         Y\*3     \]

[190] 0          0          -1         Y\*4

[191] Một lần nữa làm ngược từ dưới lên và thế vào:

- [192] sA = -Y\*4
- [193] pA – 2sA = Y\*3, suy ra pA = -Y\*5
- [194] -2rA + pA = Y, suy ra -2rA = 6Y, suy ra rA = -Y\*3

[195] Giờ trông có vẻ hơi lạ khi ta nhận được một loạt số âm ở đây trong khi trước đó toàn số dương. Đây có lẽ chỉ là hệ quả phụ của việc phần thưởng trung bình cho Người chơi A nhiều khả năng là số dương trong khi của Người chơi B lại là số âm, nhưng dù thế nào thì tất cả đều triệt tiêu hết vì ta chỉ quan tâm đến tỷ lệ tương đối giữa Búa, Bao và Kéo. Với Người chơi A, tỷ lệ này là 3 Búa ứng với 4 Kéo và 5 Bao:

[196] **rA = 3/12         pA = 5/12        sA = 4/12**

[197] Tỷ lệ này hơi khác một chút so với tổ hợp tối ưu của Người chơi B:

[198] **rB = 4/12         pB = 5/12        sB = 3/12**

[199] Bây giờ ta có thể dùng kết quả này để tính lợi thế thực sự dành cho Người chơi A. Ta có thể làm việc đó bằng cách lập hẳn một bảng 12×12, tính đủ cả 144 tổ hợp rồi đếm lại bằng xác suất, hoặc chạy một mô phỏng Monte Carlo, hoặc chỉ cần thay các giá trị này vào những phương trình sẵn có của ta. Với tôi cách cuối cùng là dễ nhất, vì ta vốn đã có sẵn vài phương trình từ trước liên hệ trực tiếp chúng lại với nhau:

[200] sA = -Y\*4, suy ra Y = -1/12

[201] rB = X\*4, suy ra X = +1/12

[202] Ta biết rằng RA=PA=SA và RB=PB=SB, nên điều này có nghĩa là phần thưởng cho Người chơi A là +1/12 và cho Người chơi B là -1/12. Kết quả này rất hợp lý và đóng vai trò như một bước kiểm tra tính đúng đắn: vì đây vẫn là một game tổng bằng không, ta biết phần thưởng của A bắt buộc phải bằng *số đối* của phần thưởng của B. Trong một game đối xứng thì cả hai phải bằng không, nhưng game này *không* đối xứng. Dẫu vậy, hoá ra nếu cả hai người chơi đều chơi tối ưu, lợi thế đó lại nhỏ đến bất ngờ: chỉ lời đúng một trận thắng sau mỗi 12 ván nếu cả hai cùng chơi tối ưu!

[203] **Giải bài toán RPS mở rộng**

[204] Từ nãy giờ mọi mối quan hệ ta phân tích đều chỉ có ba lựa chọn. Liệu ta có thể dùng cùng kỹ thuật này cho nhiều lựa chọn hơn không? Có chứ, chỉ là làm đúng việc tương tự nhưng với quy mô lớn hơn thôi.

[205] Hãy phân tích trò *Rock-Paper-Scissors-Lizard-Spock*. Trong trò này, Búa thắng Kéo và Thằn lằn (Lizard); Bao thắng Búa và Spock; Kéo thắng Bao và Thằn lằn; còn Thằn lằn thắng Spock (và Thằn lằn thắng Bao, Spock thắng Kéo và Búa). Bảng phần thưởng của ta như sau (dùng ‘k’ cho Spock vì đã có ‘s’ cho Kéo [Scissors], và ‘z’ cho Thằn lằn [Lizard] để khỏi trông giống số một):

[206] r           p          s           z           k

[207] R          0          -1         +1        +1        -1

[208] P          +1        0          -1         -1         +1

[209] S          -1         +1        0          +1        -1

[210] Z          -1         +1        -1         0          +1

[211] K         +1        -1         +1        -1         0

[212] Ta cũng biết r+p+s+z+k=1, và R=P=S=L=K=0. Ta cũng có thể giải tay bài này, nhưng có một cách khác bằng Excel đôi khi giúp mọi thứ nhẹ nhàng hơn một chút.

[213] Trước tiên, bạn nhập ma trận trên vào một vùng ô 5×5 đâu đó trên bảng tính. Bạn cũng cần thêm một cột 1×5 gồm toàn số 1 (hay bất kỳ số khác 0 nào cũng được) để đại diện cho biến X (phần thưởng) ở ngay bên phải vùng 5×5 đó. Sau đó, bôi đen một cột 1×5 trống mới (chỉ cần nhấp và kéo), rồi nhập công thức sau vào thanh công thức:

[214] =MMULT(MINVERSE(A1:E5),F1:F5)

[215] Với tham số của MINVERSE, hãy điền ô góc trên bên trái và ô góc dưới bên phải của vùng 5×5 (tôi dùng A1:E5 nếu vùng đó nằm sát góc trên cùng bên trái trang tính). Với tham số cuối cùng (ở đây tôi dùng F1:F5), hãy điền cột 1×5 gồm toàn số 1. Cuối cùng, và điều này rất quan trọng, hãy nhấn Ctrl+Shift+Enter khi bạn gõ xong công thức (chứ không chỉ nhấn Enter). Thao tác này sẽ áp dụng công thức cho cả năm ô bạn đã bôi đen và xử lý chúng như một mảng thống nhất, đây là bước bắt buộc.

[216] Một lưu ý là phương pháp này không phải lúc nào cũng chạy được; cụ thể, nếu hệ vô nghiệm hoặc có vô số nghiệm, nó sẽ trả về \#NUM! thay vì một con số thực sự. Thực tế, nếu bạn nhập đúng bảng phần thưởng ở trên, nó sẽ báo lỗi này; bằng cách sửa một trong các phần tử lệch đi một chút xíu (chẳng hạn, đổi một số +1 thành +0.999999), bạn sẽ tạo ra một nghiệm duy nhất chỉ sai lệch một phần rất nhỏ, nên chỉ việc làm tròn đến vài chữ số thập phân gần nhất để có đáp án “thực”. Một lưu ý nữa là bất kỳ ai thực sự rành toán đều sẽ nhăn mặt khi thấy bạn làm trò này, vì nó hơi mang tính ăn gian và đúng ra bạn không được phép giải ma trận theo kiểu như vậy.

[217] Excel cho ta nghiệm là 0.2 cho mỗi biến trong năm biến, nghĩa là xác suất đối thủ chọn bất kỳ nước nào trong năm nước ra đều ngang nhau. Sau đó ta có thể kiểm chứng lại rằng đúng là R=P=S=L=K=0, nên ta chọn nước nào cũng chẳng sao, nước nào cũng hiệu quả như nhau nếu đối thủ chơi ngẫu nhiên với xác suất đều cho từng nước.

[218] **Giải bài toán RPS mở rộng với các mối quan hệ không đồng đều**

[219] Không phải mọi cơ chế bất bắc cầu đều cân bằng đồng đều như nhau. Trong một số trường hợp, ngay cả khi không có trọng số chi phí, một vài nước ra đơn giản là vẫn tốt hơn những nước khác. Ví dụ, hãy xét trò chơi mất cân bằng *Rock-Paper-Scissors-Dynamite*. Ý tưởng là với nước ra thứ tư này, Thuốc nổ (Dynamite) thắng Búa (nhờ phát nổ), còn Kéo thắng Thuốc nổ (nhờ cắt dây cháy chậm). Người ta vẫn hay tranh cãi xem giữa Bao và Thuốc nổ thì cái nào thắng, nhưng trong ví dụ của chúng ta cứ quy ước Thuốc nổ thắng Bao đi. Về mặt lý thuyết, điều này khiến Thuốc nổ và Kéo có vẻ là những lựa chọn rất ngon, vì cả hai đều thắng hai trong ba nước còn lại. Nó cũng khiến Búa và Bao trông có vẻ là những lựa chọn tệ, vì cả hai đều thua hai trong ba nước còn lại. Vậy toán học thực sự nói gì?

[220] Bảng phần thưởng của ta trông như thế này:

[221] r           p          s           d

[222] R          0          -1         +1        -1

[223] P          +1        0          -1         -1

[224] S          -1         +1        0          +1

[225] D         +1        +1        -1         0

[226] Trước khi đi xa hơn, ta vấp phải một vấn đề: nếu nhìn kỹ, bạn sẽ thấy Thuốc nổ tốt hơn hoặc ngang bằng Bao *trong mọi tình huống*. Tức là, với mỗi phần tử ở hàng P, nó đều nhỏ hơn hoặc bằng phần tử tương ứng ở hàng D (và tương tự, mỗi phần tử ở cột p đều tệ hơn hoặc bằng cột d). Cả Bao và Thuốc nổ đều thua Kéo, cả hai đều thắng Búa, nhưng khi đối đầu với nhau thì Thuốc nổ thắng. Nói cách khác, chẳng có lý do hợp lý nào để bao giờ chọn Bao cả, vì bất cứ khi nào bạn định ra Bao, bạn đều sẽ ra Thuốc nổ thay thế! Theo thuật ngữ lý thuyết trò chơi, ta nói rằng Bao bị Thuốc nổ *áp đảo* (*dominated*). Nếu ta cứ thử giải ma trận này bằng toán học như trước đó, ta sẽ thu được vài đáp án hết sức kỳ quặc và nhanh chóng nhận ra nó vô nghiệm (hoặc các đáp án hoàn toàn vô nghĩa, chẳng hạn xác suất của r, p, s hay d nhỏ hơn không hoặc lớn hơn một). Lý do cách đó không chạy được là vì đến một bước nào đó ta sẽ giả định R=P=S=D, nhưng trong trường hợp này điều đó không đúng – phần thưởng cho Bao bắt buộc phải thấp hơn phần thưởng cho Thuốc nổ, nên đó là một giả định sai. Để khắc phục, trước khi đi tiếp, ta phải loại bỏ có hệ thống mọi lựa chọn bị áp đảo. Nói cách khác, bỏ Bao ra khỏi danh sách lựa chọn.

[227] Bảng phần thưởng mới trở thành:

[228] R          s           d

[229] R          0          +1        -1

[230] S          -1         0          +1

[231] D         +1        -1         0

[232] Ta kiểm tra lại xem sau đợt loại bỏ đầu tiên, liệu có chiến lược nào khác lúc này trở thành bị áp đảo không (đôi khi một hàng hoặc cột không bị hàng/cột khác áp đảo *tuyệt đối*, *cho đến khi* bạn gạch bỏ vài lựa chọn bị áp đảo khác, nên bạn phải lặp đi lặp lại quy trình này cho tới khi loại hết sạch). Một lần nữa, để kiểm tra các chiến lược bị áp đảo, bạn phải so sánh *từng cặp hàng* xem có hàng nào áp đảo hàng kia không, rồi làm y như vậy với *từng cặp cột*. Đúng đấy, điều này đồng nghĩa với rất nhiều phép so sánh nếu bạn cho mỗi người chơi mười hay mười hai lựa chọn!

[233] Trong trường hợp này, chỉ cần loại bỏ Bao là đủ, và thực tế ta đã quay trở về đúng hệt bảng phần thưởng của trò *Oẳn tù tì* gốc, chỉ là Bao được “đổi tên” thành Thuốc nổ. Và giờ bạn đã biết, về mặt toán học, tại sao việc thêm Thuốc nổ làm nước ra thứ tư lại chẳng bao giờ có lý cả.

[234] *Một mối quan hệ không đồng đều khác*

[235] Thế nếu thay vào đó ta tạo ra một nước ra mới không bị áp đảo yếu, mà hoạt động hơi khác thường một chút thì sao? Chẳng hạn, một thứ tương đương với Kéo nhưng vận hành theo chiều ngược lại, thắng Búa nhưng thua Bao? Giả sử là… Xe công trình (Construction Vehicle, C), thứ có thể ủi phẳng (thắng) Búa, bị phạt biên bản bởi (thua) Bao, và hòa với Kéo vì cả hai chẳng thực sự tương tác gì nhiều với nhau. Lúc này bảng phần thưởng của ta trông như thế này:

[236] r           p          s           c

[237] R          0          -1         +1        -1

[238] P          +1        0          -1         +1

[239] S          -1         +1        0          0

[240] C         +1        -1         0          0

[241] Ở đây, không có nước ra đơn lẻ nào tốt hơn tuyệt đối so với bất kỳ nước nào khác, nên ta bắt đầu giải. Ta biết r+p+s+c=1, và các phần thưởng R=P=S=D=0. Ma trận của ta trở thành:

[242] 0          -1         +1        -1         0

[243] +1        0          -1         +1        0

[244] \[           -1         +1        0          0          0          \]

[245] +1        -1         0          0          0

[246] Sắp xếp lại các hàng để có các số khác không nằm trên đường chéo, ta đảo ngược thứ tự từ trên xuống dưới và thu được:

[247] +1        -1         0          0          0

[248] -1         +1        0          0          0

[249] \[           +1        0          -1         +1        0          \]

[250] 0          -1         +1        -1         0

[251] Khử cột đầu tiên về không bằng cách cộng hai hàng đầu lại, và lấy hàng thứ nhất trừ hàng thứ ba, ta được:

[252] +1        -1         0          0          0

[253] 0          0          0          0          0

[254] \[           0          -1         +1        -1         0          \]

[255] 0          -1         +1        -1         0

[256] Lạ thật! Hàng thứ hai toàn là số không (điều này chẳng cho ta chút thông tin hữu ích nào, vì nó chỉ nói rằng không bằng không), còn hai hàng dưới cùng thì giống hệt nhau (nghĩa là hàng cuối cùng bị thừa và lại chẳng cung cấp thêm thông tin gì). Ta chỉ còn lại đúng hai hàng chứa thông tin hữu ích. Nói cách khác, ta có hai phương trình (ba nếu tính cả r+p+s+c=1) nhưng có tới bốn ẩn.

[257] Điều này có nghĩa là thực tế có nhiều hơn một nghiệm hợp lệ ở đây, thậm chí là vô số nghiệm. Ta giải tay để tìm các nghiệm:

- [258] r-p=0, suy ra r=p
- [259] -p+s-c=0, suy ra c=s-p

[260] Thay vào r+p+s+c=1, ta được:

- [261] p+p+s+(s-p)=1, suy ra p+2s=1, suy ra p=1-2s (và do đó, r=1-2s).

[262] Thay ngược lại vào c=s-p, ta được c=s-1+2s, suy ra c=3s-1.

[263] Như vậy ta đã biểu diễn được cả ba biến còn lại theo s:

- [264] p=1-2s
- [265] r=1-2s
- [266] c=3s-1

[267] Thoạt nhìn thì có vẻ thực sự có vô số nghiệm: cứ chọn một giá trị bất kỳ cho s, bạn sẽ có ngay các giá trị tương ứng cho p, r và c. Nhưng ta vẫn có thể thu hẹp khoảng giá trị thêm nữa.

[268] Bằng cách nào? Bằng cách nhớ rằng tất cả các biến này đều là *xác suất*, nghĩa là chúng đều phải nằm trong khoảng từ 0 (nếu không bao giờ xảy ra) đến 1 (nếu luôn luôn xảy ra). Xác suất không bao giờ có thể nhỏ hơn không hay lớn hơn 1. Điều này cho phép ta giới hạn khoảng của s. Trước hết, ta biết nó phải nằm giữa 0 và 1.

[269] Từ phương trình c=3s-1, ta biết s phải tối thiểu bằng 1/3 (nếu không thì c sẽ âm) và s tối đa bằng 2/3 (nếu không thì c sẽ lớn hơn 100%). Nhìn sang p và r, ta lại biết s chỉ có thể chạy từ 0 đến 1/2. Kết hợp hai khoảng này lại, s phải nằm giữa 1/3 và 1/2. Điều này khá thú vị: nó cho ta thấy dù thế nào đi nữa, Kéo vẫn là một phần không thể thiếu của mọi chiến lược lý tưởng, được sử dụng trong khoảng từ một phần ba đến một nửa số lần ra nước.

[270] Tại điều kiện biên dưới (s=1/3), ta tìm được p=1/3, r=1/3, c=0, đây là một chiến lược hợp lệ. Tại biên trên (s=1/2), ta tìm được p=0, r=0, c=1/2. Và ta cũng có thể chọn bất kỳ chiến lược nào nằm ở giữa, chẳng hạn s=2/5, p=1/5, r=1/5, c=1/5.

[271] Có chiến lược nào trong số này “tốt hơn” các chiến lược khác, theo kiểu một chiến lược duy nhất sẽ thắng nhiều hơn những cái còn lại không? Tiếc là câu hỏi đó đòi hỏi hơi nhiều lý thuyết trò chơi hơn mức tôi định đề cập hôm nay, nhưng tôi có thể nói cho bạn đáp án là “tùy thuộc” vào một số giả định nhất định về việc đối thủ của bạn lý trí đến đâu, liệu người chơi có thể thỉnh thoảng mắc sai lầm khi thực hiện chiến lược của mình không, và người chơi biết bao nhiêu về cách chơi của đối thủ, cùng nhiều yếu tố khác. Trong phạm vi mục đích của chúng ta, ta có thể coi tất cả những chiến lược này đều tốt như nhau, dù tôi chắc rằng các nhà lý thuyết trò chơi chuyên nghiệp có thể tranh luận đầy triết lý để bênh vực giá trị này hơn giá trị kia.

[272] Ngoài ra, cũng theo mục đích của chúng ta, ta có thể nói rằng *Xe công trình* có lẽ không phải là một bổ sung hay cho phần cốt lõi của trò *Oẳn tù tì*, vì nó cho phép tồn tại một chiến lược thắng mà nước ra C có thể bị phớt lờ hoàn toàn, và một chiến lược thắng khác mà cả P lẫn R đều bị phớt lờ, khiến ta phải tự hỏi tại sao lại đi lãng phí nguồn lực phát triển để làm ra hai hay ba nước ra mà thậm chí có thể chẳng bao giờ được dùng đến một khi người chơi đã đủ trình độ!

[273] **Giải bài toán Game of Malkav**

[274] Đến đây ta đã lần lượt gỡ bỏ từng giả định cơ bản của mình: rằng game có phần thưởng đối xứng, rằng nó là game tổng bằng không, rằng có đúng ba lựa chọn. Vẫn còn một trường hợp nữa trong bài toán hai người chơi mà ta chưa đề cập, đó là chuyện gì xảy ra nếu hai người chơi có tập lựa chọn khác nhau – không chỉ là phần thưởng bất đối xứng, mà là cả một *game* bất đối xứng. Nếu ta dựa vào việc người chơi này có đúng bằng số nước ra của người kia, thì chuyện gì sẽ xảy ra khi một người chơi có, giả sử, sáu nước ra khác nhau trong khi đối thủ của họ chỉ có năm? Thoạt nghe bài toán kiểu đó có vẻ không thể tìm ra nghiệm duy nhất (có sáu ẩn mà chỉ có năm phương trình, đúng không?), nhưng thực tế hóa ra ta có thể dùng một kỹ thuật mạnh mẽ hơn để giải ra nghiệm duy nhất cho loại game đó trong một số trường hợp.

[275] Hãy xét một lá bài tên là “Game of Malkav” từ một trò CCG ít người biết mà phần lớn các bạn có lẽ chưa từng nghe tên. Nó hoạt động như sau: tất cả người chơi bí mật và đồng thời chọn một con số. Người chơi đã đánh lá bài này được chọn từ 1 đến 6, trong khi tất cả những người chơi khác chọn từ 1 đến 5. Mỗi người chơi nhận thêm lượng máu đúng bằng con số họ chọn… *trừ khi* có người chơi khác chọn con số *nhỏ hơn đúng một đơn vị*, trong trường hợp đó họ lại *mất* đúng chừng ấy máu. Vậy ví dụ nếu bạn chọn 5, bạn được cộng 5 máu, trừ khi có bất kỳ người chơi nào khác chọn 4. Nếu có ai đó chọn 4, bạn *mất* 5 máu… còn họ được cộng 4 máu, trừ khi lại có người khác chọn 3, và cứ thế tiếp diễn. Chuyện này có thể trở nên khá rắc rối khi có nhiều người chơi, nên ta hãy chỉ xét trường hợp hai người chơi thôi. Ta cũng hãy đặt giả định đơn giản hóa rằng đây là game tổng bằng không, và việc bạn cộng 1 máu có giá trị tương đương với việc đối thủ mất 1 máu (tôi hiểu điều này không hẳn lúc nào cũng đúng, và nó sẽ thay đổi tùy theo lượng máu tương đối của mỗi bên, nhưng ít nhất đó là một điểm khởi đầu để hiểu lá bài này thực sự đáng giá bao nhiêu).

[276] Ta có thể tự hỏi: nhìn chung, phần thưởng kỳ vọng khi chơi lá bài này là bao nhiêu? Liệu việc có thêm lựa chọn chọn 6 khi đối thủ chỉ được chọn tối đa tới 5 có giúp ích gì không? Chiến lược tốt nhất là gì, và kết quả cuối cùng kỳ vọng ra sao? Nói ngắn gọn, lá bài này có đáng chơi không… và nếu có, khi bạn đánh nó ra, bạn quyết định chọn số nào?

[277] Như thường lệ, ta bắt đầu bằng bảng phần thưởng. Hãy gọi các lựa chọn là P1-P6 (cho Người chơi đánh lá bài – Player), và O1-O5 (cho Đối thủ – Opponent):

[278] O1       O2       O3       O4       O5

[279] P1        0          +3        -2         -3         -4

[280] P2        -3         0          +5        -2         -3

[281] P3        +2        -5         0          +7        -2

[282] P4        +3        +2        -7         0          +9

[283] P5        +4        +3        +2        -9         0

[284] P6        +5        +4        +3        +2        -11

[285] Ta có thể thử giải bảng này, và thoạt nhìn *có vẻ* không có lựa chọn bị áp đảo nào ở cả hai phía, nhưng ta sẽ nhanh chóng thấy các con số trở nên rối rắm cực nhanh… và đồng thời nó hóa ra lại vô nghiệm vì những lý do mà bạn sẽ tự thấy nếu thử giải. Về cơ bản, với 6 phương trình và 5 ẩn, có sự dư thừa… chỉ khác là trong trường hợp này không có hàng nào triệt tiêu hết, mà thay vào đó bạn sẽ thu được ít nhất hai phương trình mâu thuẫn với nhau. Vậy nên thực ra *chắc chắn phải có* vài chiến lược bị áp đảo ở đây… chỉ là chúng không lộ ra ngay trước mắt, bởi vì có một *nhóm* hàng hoặc cột bị *áp đảo tập thể* bởi một nhóm khác, thứ khó lòng tìm ra hơn nhiều nếu chỉ nhìn bằng mắt thường. Làm sao ta tìm ra chúng?

[286] Ta bắt đầu bằng cách tìm nước đi tốt nhất cho mỗi người chơi, *nếu* họ biết trước đối thủ sẽ làm gì. Ví dụ, nếu đối thủ biết ta sẽ chọn P1, nước đi tốt nhất của họ là O5 (giúp họ lời ròng +4 và ta lỗ ròng -4). Nhưng rồi ta tiếp tục phản ứng lại trước phản ứng của họ: nếu người chơi biết đối thủ sẽ chọn O5, nước đi tốt nhất của họ là P4. Nhưng chống lại P4, nước đi tốt nhất là O3. Chống lại O3, nước đi tốt nhất là P2. Chống lại P2, có hai nước đi tốt ngang nhau là O1 và O5, nên ta xét cả hai nhánh:

- [287] Chống lại O5, cách đáp trả tốt nhất là P4, như trước đó (và ta tiếp tục đi vòng tròn mãi trong chuỗi bất bắc cầu O5-\>P4-\>O3-\>P2-\>O5).
- [288] Chống lại O1, cách đáp trả tốt nhất là P6. Chống lại P6, cách đáp trả tốt nhất là O5, điều này lại đưa ta vào chuỗi bất bắc cầu O5-\>P4-\>O3-\>P2-\>O1-\>P6-\>O5.

[289] Thế nếu ta bắt đầu từ một chỗ khác, chẳng hạn ban đầu chọn P3 thì sao? Khi đó nước khắc chế tốt nhất của đối thủ là O2, câu trả lời tốt nhất của ta cho nước đó là P6, rồi nó lại dẫn ta vào vòng lặp O5-\>P4-\>O3-\>P2-\>O1-\>P6-\>O5. Nếu ta bắt đầu bằng P5, cách đáp trả tốt nhất là O4, nước đó lại nhận câu trả lời là P3, vốn là thứ ta vừa xét xong. Thế còn nếu bắt đầu với O1, O2, O3, O4, O5, P2, P4 hay P6? Tất cả chúng đều đã nằm trong các chuỗi trước đó rồi, nên không còn gì để phân tích thêm nữa.

[290] Do đó, ta thấy rằng bất kể xuất phát từ đâu, cuối cùng sau nhiều ván chơi lặp đi lặp lại thì chỉ một tập con nhỏ các nước đi thực sự tham gia vào bản chất bất bắc cầu của trò chơi này, vì chúng tạo thành hai vòng lặp bất bắc cầu (O5/P4/O3/P2 và O5/P4/O3/P2/O1/P6). Nhìn vào những chuỗi này, các lựa chọn duy nhất từng được cả hai người chơi sử dụng là O1, O3, O5 và P2, P4, P6. Mọi lựa chọn khác đều hóa ra kém hơn tuyệt đối: ví dụ, tại bất kỳ thời điểm nào mà việc chơi P6 mang lại *lợi thế* (tức là bạn kỳ vọng một phần thưởng dương), chẳng có lý do gì để bạn thích P5 hơn cả (ngay cả nếu bạn dự đoán đối thủ sẽ chơi O5, cách đáp trả tốt nhất của bạn không phải P5, mà là P4).

[291] Bằng cách dùng kỹ thuật này để tìm các vòng lặp bất bắc cầu, bạn thường có thể thu gọn một số lượng lớn lựa chọn xuống còn một tập nhỏ hơn các lựa chọn khả thi… hoặc trong trường hợp tệ nhất, bạn có thể chứng minh rằng *toàn bộ* tập lớn đó thực sự đều khả thi. Thỉnh thoảng bạn sẽ gặp một game (*Prisoner’s Dilemma* là một ví dụ nổi tiếng, nếu bạn từng nghe qua) mà trong bảng có một hoặc nhiều vị trí có lợi ngang nhau cho *cả hai* người chơi, khiến sau khi chơi lặp lại ta kỳ vọng mọi người chơi đều bị kéo về những vị trí đó; các nhà lý thuyết trò chơi gọi chúng là *cân bằng Nash* (*Nash Equilibrium*) theo tên nhà toán học đầu tiên viết về chúng. Dù thực ra bạn cũng chẳng cần bận tâm lắm.

[292] Vậy trong trường hợp này, ta có thể thu gọn bảng xuống còn tập các giá trị có ý nghĩa:

[293] O1       O3       O5

[294] P2        -3         +5        -3

[295] P4        +3        -7         +9

[296] P6        +5        +3        -11

[297] Từ đó ta giải tiếp, lưu ý rằng bảng này *không* đối xứng. Vì vậy, ta biết O1=O3=O5 và P2=P4=P6, nhưng ta *không* biết liệu chúng có đều bằng không hay một bên là số đối của bên kia hay không. (Có thể đoán là P2 dương còn O1 âm, vì ta kỳ vọng người đánh lá bài này sẽ có lợi thế, nhưng cứ chờ xem.)

[298] Ta dựng một ma trận, dùng X để đại diện cho Phần thưởng của P2, P4 và P6:

[299] -3         +5        -3         X

[300] \[           +3        -7         +9        X         \]

[301] +5        +3        -11       X

[302] Ma trận này có thể đưa về dạng tam giác rồi giải, y hệt các bài toán trước. Cứ thoải mái tự thử nhé! Tôi đưa đáp án ở bên dưới.

[303] Bây giờ, giải ma trận đó sẽ cho bạn xác suất của O1, O3 và O5, nhưng để biết xác suất chọn P2, P4 và P6 thì bạn phải lật ma trận qua đường chéo sao cho toàn bộ các giá trị O nằm bên trái còn các giá trị P nằm ở trên cùng (thao tác này gọi là *chuyển vị* [*transpose*]). Trong trường hợp này ta cũng cần đổi dấu toàn bộ các con số sang âm, vì một ma trận như vậy được nhìn từ góc độ của Người chơi O và do đó có phần thưởng ngược dấu:

[304] +3        -3         -5         Y

[305] \[           -5         +7        -3         Y         \]

[306] +3        -9         +11      Y

[307] Ma trận này cũng có thể giải như bình thường. Nếu bạn tò mò, đáp án cuối cùng xấp xỉ là:

[308] P2:P4:P6 = 49% : 37% : 14%

[309] O1:O3:O5 = 35% : 41% : 24%

[310] Phần thưởng kỳ vọng cho Người chơi P (ký hiệu là “X” ở trên): 0.31, và phần thưởng cho Người chơi O (ký hiệu là “Y”) là số đối của X: -0.31.

[311] Nói cách khác, trong trường hợp hai người chơi của trò này, khi cả hai đều chơi tối ưu, người chủ động đánh lá bài này dẫn trước trung bình chưa tới một phần ba điểm máu – vậy dù ta xác nhận được rằng việc đánh lá bài và có thêm lựa chọn chọn số 6 đúng là một lợi thế, nó hóa ra lại là một lợi thế khá nhỏ. Mặt khác, khả năng tạo ra những cú lật kèo lớn bất ngờ có thể khiến nó đáng dùng trong thực chiến (hoặc có thể không), tùy vào bộ bài bạn đang chơi. Và tất nhiên, trò chơi còn trở nên phức tạp hơn nhiều trong các tình huống nhiều người chơi mà ta chưa xét tới ở đây.

[312] **Giải bài toán RPS ba người chơi**

[313] Đến giờ ta đã đi qua gần như mọi trường hợp có thể xảy ra cho một game hai người chơi, và bạn có thể kết hợp các phương pháp khác nhau tùy nhu cầu cho hầu như bất kỳ ứng dụng nào, cho bất kỳ kiểu game hai người chơi nào. Ta có thể mở rộng kiểu phân tích này ra cho nhiều người chơi không? Xét cho cùng, rất nhiều game trong số này không chỉ là một màn đối đầu tay đôi đơn lẻ, mà có thể liên quan đến các đội nhóm hoặc môi trường hỗn chiến tự do (free-for-all).

[314] Thể thức chia đội khá đơn giản nếu chỉ có hai đội: cứ coi mỗi đội là một “người chơi” duy nhất để phân tích. Thể thức đấu tự do (free-for-all) thì khó hơn một chút vì bạn phải xoay xở với nhiều đối thủ, và như ta sẽ thấy, độ phức tạp có xu hướng bùng nổ theo mỗi người chơi được thêm vào. Game ba người chơi khá phiền toái nhưng vẫn hoàn toàn có thể giải được; còn game bốn người chơi có lẽ là giới hạn trên mà tôi từng dám thử giải bằng tay với bất kỳ phương pháp nào tôi đã nêu hôm nay. Nếu bạn có một game bất bắc cầu đấu tự do sáu người chơi, nơi mỗi người chơi có một tập lựa chọn khác nhau và một ma trận phần thưởng khổng lồ quy định phần thưởng cho từng người chơi ứng với mọi tổ hợp… thôi thì cứ nói là vẫn làm được, có lẽ sẽ cần sự hỗ trợ của máy tính và một nhà lý thuyết trò chơi chuyên nghiệp, nhưng đến mức đó thì chính bạn cũng chẳng muốn làm đâu. Một điều mà các nhà lý thuyết trò chơi đã rút ra được là game càng phức tạp thì người chơi thật trong phòng thí nghiệm càng mất nhiều thời gian để hội tụ về các chiến lược tối ưu… nghĩa là với một game cực kỳ phức tạp, việc playtest sẽ cho bạn cái nhìn sát thực hơn về cách game vận hành “ngoài thực tế” so với việc tính toán để chứng minh nghiệm tối ưu, bởi dù sao người chơi có lẽ cũng sẽ chẳng tìm ra nổi các nghiệm tối ưu đó. Vì thế, với một hệ thống phức tạp như vậy, tốt hơn hết là bạn hãy đi playtest… hoặc nhiều khả năng hơn nữa, tốt hơn hết là bạn hãy đơn giản hóa các cơ chế của mình đi!

[315] Hãy xét một trường hợp nhiều người chơi đơn giản: *Oẳn tù tì* ba người chơi. Ta quy định luật chơi như sau: nếu tất cả người chơi đều ra cùng một nước *hoặc* mỗi người ra một nước khác nhau, ta tính là hòa. Nếu hai người chơi ra cùng một nước còn người thứ ba ra nước khác (“một chọi hai”), thì ai ra nước thắng sẽ lấy một điểm từ mỗi người thua. Do đó, nếu hai người ra Búa và người thứ ba ra Kéo, mỗi người ra Búa nhận +1 điểm còn người ra Kéo xui xẻo mất 2 điểm. Hoặc nếu đảo ngược lại, một người ra Búa trong khi hai người ra Kéo, người ra Búa duy nhất đó nhận +2 điểm còn hai người kia mỗi người mất 1 điểm. (Ý tưởng đằng sau các con số này là giữ cho game có tổng bằng không để đơn giản hóa, nhưng bạn có thể áp dụng phương pháp này để giải cho bất kỳ cơ chế tính điểm nào khác.)

[316] Tất nhiên, nhờ tính đối xứng, ta biết đáp án cho bài toán này là 1:1:1, y như phiên bản hai người chơi. Vậy hãy thêm vào đúng điểm biến tấu như trước: thắng bằng Búa được tính điểm gấp đôi (và vì đây là game tổng bằng không, điều này cũng có nghĩa là thua bằng Kéo bị mất điểm gấp đôi). Trong trường hợp hai người chơi, ta đã tìm ra nghiệm là Búa=Kéo=1/4, Bao=1/2. Liệu kết quả này có thay đổi chút nào trong trường hợp ba người chơi không, khi mà giờ có tới *hai* đối thủ khiến việc ra Kéo càng nguy hiểm hơn (và có khi việc ra Búa lại càng hời hơn)?

[317] Mẹo ta cần dùng ở đây để giải được bài toán là nhìn vấn đề từ góc độ của một người chơi duy nhất, và gộp chung tất cả các đối thủ lại thành một đối thủ duy nhất. Trong trường hợp này, ta thu được một bảng phần thưởng trông như sau:

[318] rr          rp         rs         pp        ps         ss

[319] R          0          -1         +2        -2         0          +4

[320] P          +2        +1        0          0          -1         -2

[321] S          -4         0          -2         +2        +1        0

[322] Bạn có thể sẽ nói: khoan đã, ở đây có ba biến và sáu ẩn (hai ‘r’, hai ‘p’ và hai ‘s’, mỗi đối thủ một bộ), nghĩa là không thể tìm được nghiệm duy nhất. Nhưng tin vui là game này có tính đối xứng, nên ta thực sự *có thể* giải được nó, vì xác suất của các đối thủ được xét đồng thời và nhân lại với nhau (hãy nhớ rằng ta nhân các xác suất khi cần hai sự kiện độc lập xảy ra cùng lúc). Có một điều cần cẩn thận: thực ra có tới *chín* khả năng cho các đối thủ chứ không phải sáu, chỉ là một vài trường hợp bị trùng nhau thôi. Bảng thực tế trông như thế này:

[323] rr          rp         pr         rs         sr         pp        ps         sp         ss

[324] R          0          -1         -1         +2        +2        -2         0          0          +4

[325] P          +2        +1        +1        0          0          0          -1         -1         -2

[326] S          -4         0          0          -2         -2         +2        +1        +1        0

[327] Tất cả những điều này có nghĩa là khi dùng ma trận ban đầu và viết nó ra dưới dạng phương trình đầy đủ, ta phải nhớ nhân rp, rs và ps mỗi thứ thêm 2, vì có hai cách để ra từng tổ hợp đó (chẳng hạn rp và pr). Lưu ý rằng tôi không đề cập đối thủ nào là ai trong hai người; như tôi đã nói trước đó, chuyện đó không quan trọng vì game này đối xứng, nên xác suất một người chơi bất kỳ ra Búa hay Kéo cũng giống hệt những người chơi còn lại.

[328] Bảng phần thưởng này không thể hiện đẹp mắt dưới dạng ma trận vì ta đang xử lý hai biến thay vì một. Một cách làm là tách nó thành ba ma trận con, mỗi ma trận ứng với một lựa chọn của đối thủ thứ nhất, rồi đối chiếu từng cái với lựa chọn của đối thủ thứ hai… sau đó giải riêng từng ma trận và ghép ba nghiệm lại thành một ở bước cuối. Làm thế thì cực kỳ mất công, nên thay vào đó hãy thử giải bằng đại số, viết đầy đủ ra rồi xem ta có thể rút gọn hay cô lập được gì bằng cách gộp các hạng tử đồng dạng không:

- [329] Phần thưởng cho R = -2rp+4rs-2pp+4ss = 0
- [330] Phần thưởng cho P = 2rr+2rp-2sp-2ss = 0
- [331] Phần thưởng cho S = -4rr-4rs+2pp+2sp = 0
- [332] r+s+p=1 (như thường lệ)

[333] Phần “=0” ở cuối là vì ta biết game này đối xứng và có tổng bằng không.

[334] Với một hệ như thế này thì bắt đầu từ đâu? Một điểm khởi đầu hữu ích thường là dùng r+s+p=1 để khử bớt một biến bằng cách biểu diễn nó theo các biến còn lại, rồi thế vào ba phương trình Phần thưởng ở trên. Khử Búa (r=1-s-p) và thế vào, sau khi nhân tung tất cả ra rồi gộp các hạng tử đồng dạng, ta được:

- [335] -4pp+2ps-2p+4s = 0
- [336] -2p-4s+2 = 0
- [337] 2pp-6ps+8p+4s-4 = 0

[338] Ta có thể cô lập p hoặc s trong phương trình đầu tiên hoặc cuối cùng bằng Công thức nghiệm phương trình bậc hai (bạn biết đấy, “trừ b cộng hoặc trừ căn bậc hai của 4ac, tất cả chia cho 2a”). Cách này sẽ cho ra hai nghiệm khả dĩ, dù trong phần lớn trường hợp bạn sẽ thấy mình có thể loại bớt một nghiệm vì nó nằm ngoài khoảng từ 0 đến 1 (khoảng mà r, p và s đều bắt buộc phải nằm trong đó, vì tất cả đều là xác suất).

[339] Tuy nhiên, phương trình ở giữa trên kia giúp đời ta dễ thở hơn nhiều, vì ta có thể rút p hoặc s theo biến còn lại:

- [340] p = 1-2s

[341] Thế biểu thức đó vào hai phương trình còn lại đều cho ra cùng một kết quả, điều này cho ta biết nhiều khả năng mình đang đi đúng hướng vì các phương trình không mâu thuẫn với nhau:

- [342] 20ss-26s+6 = 0

[343] Đến đây ta thực sự phải dùng đến Công thức nghiệm phương trình bậc hai đáng sợ kia. Tính toán ra hết, ta tìm được s=(26+/-14)/40… tức là s=100% hoặc s=30%. Cả hai đều là nghiệm hợp lệ chứ? Để biết chắc, ta thay vào p=1-2s và một phương trình bất kỳ có chứa r.

[344] Với s=30%, ta tìm được p=40% và r=30%, vậy đó là một nghiệm hợp lệ. Với s=100%, ta ra p= -100% và r=100%, nghiệm này không hợp lệ (p không thể nhỏ hơn không), nên chỉ còn lại duy nhất một nghiệm hợp lệ: r:p:s = 3:4:3.

[345] Hóa ra việc có nhiều người chơi *thực sự* ảnh hưởng tới bài toán “thắng bằng Búa tính điểm gấp đôi”, nhưng lại không phải kết quả như ta từng đoán; với ba người chơi, tỷ lệ này thực tế còn *gần* với 1:1:1 hơn so với khi có hai người chơi! Có lẽ là vì khả năng hòa khi một người ra Búa, một người ra Bao và một người ra Kéo khiến nước Kéo bớt rủi ro hơn so với game hai người, bởi ngay cả khi một đối thủ ra Búa, đối thủ kia vẫn có thể ra Bao và biến trận thua gấp đôi của bạn thành một ván hòa.

[346] **Tóm tắt**

[347] Tuần này ta đã xem xét cách đánh giá các cơ chế bất bắc cầu bằng toán học. Đây có lẽ là phần phức tạp nhất mà ta từng làm, vì nó kết hợp cả đường cong chi phí của các cơ chế bắc cầu, xác suất và thống kê — đó là lý do tôi để phần này ở tận cuối khóa học, chỉ sau khi đã đi qua tất cả những nội dung kia! Để giải các bài toán này, bạn đi theo quy trình sau:

- [348] Lập bảng phần thưởng.
- [349] Loại bỏ toàn bộ các lựa chọn bị áp đảo của cả hai người chơi (bằng cách so sánh mọi cặp hàng và mọi cặp cột để xem có cặp nào mà một hàng hay cột tốt hơn tuyệt đối hoặc ngang bằng cái kia hay không). Tiếp tục làm như vậy cho đến khi tất cả các lựa chọn còn lại đều khả thi.
- [350] Tìm tất cả các “vòng lặp” bất bắc cầu bằng cách tìm nước đáp trả tốt nhất của đối thủ cho từng lựa chọn ban đầu của mỗi người chơi.
- [351] Tính phần thưởng cho từng lựa chọn của một trong hai người chơi, gán các phần thưởng đó cùng bằng một biến X. Trong game tổng bằng không, X của người chơi này sẽ là số đối của X của người chơi kia. Trong game đối xứng, X bằng không, nên cứ cho tất cả phần thưởng bằng không luôn.
- [352] Thêm một phương trình nữa: tổng xác suất của tất cả các lựa chọn bằng 1.
- [353] Dùng phép thế đại số, ma trận dạng tam giác, Excel, hoặc bất kỳ công cụ nào bạn có trong tay để giải tìm càng nhiều biến càng tốt. Nếu bạn tìm được giá trị của X, nó cho bạn biết mức lời (hoặc lỗ) kỳ vọng của người chơi đó. Cộng các giá trị X của tất cả người chơi lại sẽ cho bạn biết game là tổng bằng không (X1+X2+…=0), tổng dương (\>0) hay tổng âm (\<0), và tổng thể chênh lệch bao nhiêu.
- [354] Nếu bạn tìm được một giá trị duy nhất nằm giữa 0 và 1 cho mỗi lựa chọn, đó chính là xác suất tối ưu mà bạn nên dùng để chọn từng nước ra. Với các game bất đối xứng, bạn sẽ cần thực hiện riêng quy trình này cho từng người chơi. Đó chính là nghiệm của bạn.
- [355] Với các game có nhiều hơn hai người chơi cùng đưa ra lựa chọn đồng thời, hãy chọn phần thưởng của một người chơi làm mốc tham chiếu, rồi gộp tất cả những người chơi khác lại thành một đối thủ duy nhất. Toán học sẽ khó hơn rất nhiều với mỗi người chơi bạn thêm vào sau mốc hai người. Xét cho cùng, với hai người chơi thì mọi phương trình đều thuần tuyến tính; với ba người chơi bạn phải giải phương trình bậc hai, với bốn người chơi là phương trình bậc ba, với năm người chơi là phương trình bậc bốn, và cứ thế tiếp diễn.

[356] Tôi cũng nên lưu ý rằng lĩnh vực lý thuyết trò chơi rất rộng lớn, và bao quát vô số loại game khác mà ta chưa đề cập ở đây. Cụ thể, ta cũng có thể phân tích những game mà người chơi ra lựa chọn lần lượt thay vì đồng thời, cũng như những game mà người chơi có thể thương lượng từ trước, thuyết phục hay đe dọa, phối hợp nước đi, v.v. (như thường thấy trong các game tổng dương, nơi hai người chơi có thể trao đổi hoặc hợp tác với nhau để vượt lên trước các đối thủ). Những nội dung này nằm ngoài phạm vi khóa học, nhưng nếu bạn quan tâm, tôi sẽ đưa ra một vài tài liệu tham khảo ở cuối bài.

[357] **Nếu bạn đang làm một game ngay lúc này…**

[358] Hãy nghĩ về game của bạn và xem nó có chứa bất kỳ cơ chế bất bắc cầu nào không. Nếu chưa, hãy tự hỏi liệu có cơ hội hay lý do nào để biến một vài cơ chế bắc cầu thành bất bắc cầu hay không (chẳng hạn, nếu bạn đang làm một game RPG, thay vì chỉ có một chuỗi vũ khí mà món sau mạnh hơn tuyệt đối món trước, biết đâu tại một thời điểm nào đó trong game bạn có thể cho người chơi chọn giữa vài loại vũ khí nhìn chung mạnh ngang nhau, nhưng mỗi món lại vượt trội hơn món khác trong những tình huống khác nhau).

[359] Nếu game của bạn có các cơ chế bất bắc cầu, hãy chọn lấy cơ chế nổi bật nhất và phân tích nó giống như cách ta làm hôm nay. Trong các lựa chọn bạn đưa cho người chơi, có lựa chọn nào là lựa chọn trội hay lựa chọn bị áp đảo không? Giả sử chơi tối ưu, tỷ lệ tần suất kỳ vọng mà người chơi nên chọn từng phương án là bao nhiêu? Nó có đúng như bạn dự đoán không? Nó có đúng như điều bạn mong muốn không?

[360] **Bài tập về nhà**

[361] Để luyện tập, bạn cứ bắt đầu bằng việc tính tay kiểm chứng lại toàn bộ các bài toán tôi đã giải hôm nay cho quen tay. Khi đã thấy vững rồi, đây là một trò chơi lấy cảm hứng từ một mini-game tôi từng thấy trong một phần của dòng game RPG *Suikoden* (tôi quên mất phần nào rồi). Trò chơi thật trong game đó dùng 13 lá bài, nhưng để đơn giản hóa thì tôi sẽ dùng bộ bài 5 lá cho bài tập này. Luật chơi như sau:

- [362] Người chơi: 2
- [363] Chuẩn bị: Mỗi người chơi cầm năm lá bài, đánh số từ 1 đến 5. Một chồng bài thứ ba cũng gồm các lá đánh số từ 1 đến 5 được xào lên và đặt úp xuống làm chồng bài rút.
- [364] Tiến trình chơi: Vào đầu mỗi vòng, một lá từ chồng bài rút được lật ngửa lên; vòng đó có giá trị số điểm bằng đúng con số trên lá bài ấy. Cả hai người chơi sau đó chọn một lá bài trên tay mình và đánh ra đồng thời. Ai đánh lá bài cao hơn sẽ giành được số điểm của vòng đó; nếu hòa, không ai có điểm. Cả hai người chơi bỏ riêng những lá bài vừa đánh trong vòng đó sang một bên; các lá bài này không được dùng lại nữa.
- [365] Phân định thắng thua: Game kết thúc sau khi chơi hết cả năm vòng, hoặc ngay khi có một người chơi đạt 8 điểm. Ai có nhiều điểm hơn sẽ thắng.

[366] Rất dễ thấy rằng không có một chiến lược trội duy nhất nào. Nếu đối thủ đánh hoàn toàn ngẫu nhiên (20% cơ hội đánh mỗi lá), bạn sẽ vượt xa họ chỉ bằng cách đánh lá bài trên tay có con số khớp với số điểm của vòng đó (tức là đánh lá 3 nếu lá 3 được lật lên, đánh lá 4 cho vòng 4 điểm, v.v.). Bạn có thể chứng minh điều này trong Excel bằng cách xáo bài trên tay đối thủ để họ đánh ngẫu nhiên, rồi so sánh chiến lược đó với chiến lược “khớp điểm” mà tôi vừa mô tả, và bạn sẽ nhanh chóng thấy rằng chiến lược khớp điểm thắng phần lớn số ván. (Nếu muốn, bạn cũng có thể tính vét cạn xác suất cho trường hợp này, vì chỉ có đúng 120 cách sắp xếp 5 lá bài thôi.)

[367] Vậy có nghĩa “khớp điểm” là chiến lược trội sao? Chắc chắn là không. Nếu tôi biết đối thủ đang chơi theo chiến lược này, tôi có thể đánh bại họ dễ dàng bằng cách đánh lá *cao hơn một* đơn vị so với điểm vòng ở mọi lá bài, và đánh lá 1 ở vòng 5 điểm. Tôi sẽ mất 5 điểm, nhưng lại ăn trọn 10 điểm còn lại để giành chiến thắng. Vậy chiến lược “cao hơn một” có trội không? Không, chơi “cao hơn hai” sẽ thắng “cao hơn một”… rồi “cao hơn ba” sẽ thắng “cao hơn hai”, “cao hơn bốn” sẽ thắng “cao hơn ba”, và “khớp điểm” lại thắng “cao hơn bốn” – một mối quan hệ bất bắc cầu. Về bản chất, mục tiêu của game này là đoán xem đối thủ sẽ đánh lá nào, rồi đánh lá cao hơn đúng một đơn vị (hoặc nếu bạn nghĩ đối thủ sẽ đánh lá 5, hãy đánh lá 1 vào vòng đó).

[368] Vì khi chọn giữa năm chiến lược đó thì chiến lược nào cũng tốt ngang nhau, bạn có thể nghĩ rằng tệ nhất là cứ chọn ngẫu nhiên một trong năm chiến lược… chỉ trừ một chuyện như ta đã thấy: nếu bạn chơi ngẫu nhiên, “khớp điểm” sẽ đánh bại bạn! Vậy nhiều khả năng chiến lược tối ưu *không phải* là 1:1:1:1:1, mà là một tỷ lệ khác. Hãy tìm ra tỷ lệ đó là bao nhiêu.

[369] Nếu bạn chưa biết bắt đầu từ đâu, hãy nghĩ theo cách này: với bất kỳ lượt đánh nào cũng chỉ có năm chiến lược: khớp điểm (matching), cao hơn một (match+1), cao hơn hai (match+2), cao hơn ba (match+3), hoặc cao hơn bốn (match+4). Hãy lập bảng phần thưởng khi tuân theo từng chiến lược xuyên suốt cả năm lá bài. Bạn có thể đổi chiến lược từ vòng này sang vòng khác, giống như trò oẳn tù tì, nhưng khi chưa có thông tin gì khác ở vòng đầu tiên thì bạn chỉ có đúng năm lựa chọn, và mỗi lựa chọn đó có thể có lợi hoặc có hại cho bạn tùy vào nước đi của đối thủ. Vì vậy, ít nhất là cho lượt đánh đầu tiên, bạn sẽ bắt đầu với bảng phần thưởng sau (xét cho cùng, ở vòng đầu tiên bạn chỉ có năm chiến lược để theo, vì mỗi người chỉ có năm lá bài):

[370] matching           match+1           match+2           match+3           match+4

[371] M         0                      -5                     +3                    +9                    +13

[372] M+1    +5                    0                      -7                     -1                     +3

[373] M+2    -3                     +7                    0                      -9                     -10

[374] M+3    -9                     +1                    +9                    0                      -11

[375] M+4    -13                   -3                     +10                  +11                  0

[376] **Tài liệu tham khảo**

[377] Dưới đây là một cặp tài liệu tham khảo mà tôi thấy rất hữu ích khi biên soạn bài giảng hôm nay.

[378] “Game Architecture and Design” (Rollings & Morris), Chương 3 và 5. Đây là nơi đầu tiên tôi nghe đến ý tưởng dùng hệ phương trình để giải các game bất bắc cầu. Hôm nay tôi đã cố gắng đi xa hơn một chút so với những gì các tác giả làm trong cuốn sách này, nhưng tất nhiên điều đó cũng có nghĩa là cuốn sách đơn giản hơn đôi chút và có lẽ dễ tiếp cận hơn phần tôi vừa trình bày. Và bạn biết đấy, cả phần còn lại của cuốn sách còn đề cập đến đủ mọi chủ đề khác nữa. Hiện tại tôi vẫn đang đọc dở nên chưa thể mạnh dạn đóng dấu bảo chứng cá nhân vào lúc này, nhưng tôi cũng chẳng có điểm gì để chê nó cả, nên bạn cứ xem thử và tự quyết định nhé.

[379] “Game Theory: a Critical Text” (Heap & Varoufakis). Tôi thấy đây là một cuốn nhập môn hữu ích và khá dễ tiếp cận về Lý thuyết trò chơi. Cảnh báo duy nhất của tôi là vì muốn viết ngắn gọn, các tác giả có thói quen định nghĩa các từ viết tắt rồi dùng chúng vô tội vạ trong suốt phần còn lại của cuốn sách. Điều này khiến bạn rất khó đọc nhảy cóc, vì bạn rất dễ bỏ sót vài định nghĩa then chốt rồi sau đó đụng phải những câu văn mà số từ viết tắt lạ hoắc còn nhiều hơn cả số từ bình thường!
