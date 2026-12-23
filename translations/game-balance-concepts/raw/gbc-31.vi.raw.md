=== FILE gbc-31 ===

<<<LEVEL 09>>>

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
