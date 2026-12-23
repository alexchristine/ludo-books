# Level 5: Khi xác suất và ngẫu nhiên đi chệch hướng thảm hại

Nguyên tác: https://gamebalanceconcepts.wordpress.com/2010/08/04/level-5-probability-and-randomness-gone-horribly-wrong/ (Ian Schreiber, CC BY 3.0)

[1] **Bài đọc/Chơi thử**

[2] Tuần này không có gì (ngoài bài blog này).

[3] **Đáp án cho các câu hỏi tuần trước**

[4] Nếu bạn muốn đối chiếu đáp án của mình từ tuần trước:

[5] *Dragon Die*

[6] Trước hết, hãy lưu ý rằng viên xúc xắc (die) được gọi là “Dragon Die” thực chất chỉ là “1d6+1” trá hình. Nếu bạn coi mặt Dragon là số “7” vì nó luôn thắng, thì các mặt của nó là 2-3-4-5-6-7, nên về bản chất câu hỏi này chỉ đang hỏi xem điểm cộng +1 cho một lần tung 1d6 ảnh hưởng thế nào đến cơ hội tung được số cao hơn của bạn. Hoá ra câu trả lời là: nhiều hơn rất nhiều so với những gì hầu hết mọi người nghĩ!

[7] Nếu bạn liệt kê toàn bộ 36 khả năng của 2-7 đấu với 1-6, bạn sẽ thấy có 21 cách thua Nhà cái (7-1, 7-2, 7-3, 7-4, 7-5, 7-6, 6-1, 6-2, 6-3, 6-4, 6-5, 5-1, 5-2, 5-3, 5-4, 4-1, 4-2, 4-3, 3-1, 3-2, 2-1), 5 cách hoà (6-6, 5-5, 4-4, 3-3, 2-2), và 10 cách thắng (5-6, 4-5, 4-6, 3-4, 3-5, 3-6, 2-3, 2-4, 2-5, 2-6). Chúng ta bỏ qua các trường hợp hoà, vì hoà đơn giản chỉ là tung lại, và ta sẽ cứ lặp lại như vậy cho đến khi có kết quả thắng hoặc thua, nên chỉ có 31 kết quả thực sự phân định thắng bại. Trong số đó, 21 kết quả là thua và 10 kết quả là thắng, vì vậy trò này chỉ cho bạn cơ hội thắng 10/31. Nói cách khác, bạn thắng ít hơn một chút so với tỷ lệ 1 lần trong 3 lần chơi.

[8] *Chuck-a-luck*

[9] Vì có tới 216 cách ra kết quả khi tung 3d6, tính bài này bằng Excel sẽ dễ hơn tính tay. Tuy vậy, nếu đếm thử, bạn sẽ thấy rằng khi chọn số 1 để ăn tiền, có 75 cách tung trúng một viên (1-X-X trong đó “X” là bất kỳ số nào trong năm số thua, nên có 25 cách như thế; rồi X-1-X và X-X-1 khi trúng ở hai viên xúc xắc còn lại, cộng lại thành tổng cộng 75 cách). Tương tự, có 15 cách tung trúng hai viên (1-1-X, 1-X-1, X-1-1, mỗi kiểu trong ba kiểu khác nhau có năm cách = 15), và chỉ có duy nhất một cách tung trúng cả ba viên (1-1-1). Do mọi con số từ 1 đến 6 đều có khả năng ra ngang nhau, tỷ lệ cược sẽ giống hệt nhau bất kể bạn chọn số nào trong sáu số đó để đặt.

[10] Để tính giá trị kỳ vọng (expected value), ta nhân từng kết quả trong 216 kết quả với xác suất xảy ra của nó; vì cả 216 kết quả tung xúc xắc đều có khả năng xảy ra ngang nhau, ta chỉ cần cộng tất cả kết quả lại rồi chia cho 216 là ra phần trăm thắng hoặc thua kỳ vọng.

[11] (75 cách thắng \* $1 tiền thắng) + (15 cách thắng đôi \* $2) + (1 cách thắng ba \* $3) = $108 tiền thắng. Vì ta chơi 216 lần và 108 đúng bằng một nửa của 216, thoạt nhìn trò này có vẻ hoà vốn công bằng.

[12] Khoan đã! Ta vẫn phải đếm tất cả những kết quả khi ta *thua*, và ta thua nhiều hơn 108 lần. Trong 216 cách tung xúc xắc, chỉ có 91 cách thắng, nhưng có tới 125 cách thua (lý do của sự chênh lệch này là dù tung ra đôi hay ba có giá trị hơn khi trúng số của bạn, lại có *nhiều hơn rất nhiều* cách tung ra đôi hay ba vào một con số *không phải* của bạn). Mỗi lần trong 125 lần thua đó khiến bạn mất trắng $1.

[13] Cộng tất cả lại, ta thu được giá trị kỳ vọng là *âm* $17 sau 216 lượt chơi, hay mức lỗ kỳ vọng khoảng 7.9 xu mỗi lần bạn chơi trò này với mức cược $1. Nghe có vẻ chẳng đáng là bao (7.9 xu đúng nghĩa là tiền lẻ trong túi), nhưng hãy nhớ đây là tính *trên mỗi đô-la*, nên lợi thế của Nhà cái trong trò này thực tế lên tới 7.9%, một trong những tỷ lệ tệ nhất trong cả sòng bài!

[14] *Royal Flush*

[15] Trong bài toán này, bạn rút lần lượt 5 lá bài từ bộ bài 52 lá. Các lá bài phải là 10-J-Q-K-A nhưng có thể theo bất kỳ thứ tự nào. Lá đầu tiên có thể là bất kỳ lá nào trong 5 lá đó thuộc bất kỳ chất nào, nên có tổng cộng 20 lá ở lượt rút đầu giúp bạn vẫn còn cơ hội tạo thành Royal Flush (20/52). Ở lá thứ hai, nó phải cùng chất với lá đầu tiên bạn đã rút, nên chỉ còn 4 lá trong số 51 lá còn lại của bộ bài mà bạn có thể rút (4/51). Ở lá thứ ba, chỉ còn 3 lá trong số 50 lá còn lại bạn cần cho bộ Royal Flush đó (3/50). Lá thứ tư có 2 lá trong 49 lá, và lá cuối cùng bắt buộc phải là 1 lá trong 48 lá. Nhân tất cả lại với nhau, ta được 480 / 311,875,200, hay 1 trên 649,740. Nếu bạn muốn số thập phân, phép chia này cho ra 0.0000015 (hoặc nếu nhân với 100 để ra phần trăm thì là 0.00015%, nhỉnh hơn một phần mười nghìn của một phần trăm một chút). Với hầu hết chúng ta, điều này có nghĩa là rút được một bộ Royal Flush “tự nhiên” ngay từ 5 lá là chuyện cả đời may ra gặp một lần, nếu có.

[16] *IMF Lottery*

[17] Nếu bạn xem phần bình luận từ tuần trước, một vài người đã tìm ra lời giải cho bài này mà không cần đến mô phỏng Monte Carlo (Monte Carlo simulation). Đáp án là 45 tài nguyên (resource), *tức là* lá bài sẽ ở trên bàn trung bình 10 lượt. Vì mỗi lượt nó có 10% cơ hội rời khỏi bàn chơi, kết quả này rốt cuộc lại khá thuận trực giác… nhưng như ta đã thấy trong xác suất (probability), phần lớn mọi thứ đều *không* thuận trực giác. Thế nên chính việc riêng bài toán này lại cho ra một đáp án thuận trực giác tự nó đã là điều trái trực giác rồi.

[18] **Chủ đề tuần này**

[19] Tuần trước, tôi đã tạm dừng mạch chính của khoá học — nơi chúng ta bàn về cách cân bằng (balance) một game — để vạch ra mức nền tảng lý thuyết xác suất mà tôi nghĩ mọi nhà thiết kế đều cần biết, cốt để ta có thể tính toán vài tỷ lệ cơ bản. Tuần này tôi sẽ phá tan tất cả những điều đó bằng cách chỉ cho bạn hai nơi mà tỷ lệ đúng trên lý thuyết có thể đi chệch hướng thảm hại: tâm lý con người, và máy tính.

[20] *Tâm lý con người*

[21] Khi tôi nói đến tâm lý học, đó là điều tôi đã nhắc sơ qua hồi tuần trước: phần lớn mọi người thực sự rất tệ trong việc cảm nhận bằng trực giác các tỷ lệ đúng. Vì vậy, ngay cả khi ta làm cho các yếu tố ngẫu nhiên (random) trong game công bằng tuyệt đối — điều mà lát nữa ta sẽ thấy không phải lúc nào cũng đơn giản — thì vẫn có vô số người chơi sẽ *cảm nhận* game là *không công bằng*. Do đó, với tư cách nhà thiết kế game (game designer), ta phải cẩn thận hiểu không chỉ xác suất thực tế, mà còn cách người chơi cảm nhận xác suất trong game của ta và nó khác thực tế ra sao, để từ đó tính đến điều này khi thiết kế trải nghiệm chơi mà ta muốn mang lại cho họ.

[22] *Máy tính*

[23] Hầu hết máy tính đều là cỗ máy tất định; chúng chỉ gồm các số 1 và 0, chạy theo các thuật toán tất định để biến đổi một số dãy 1 và 0 thành các dãy 1 và 0 khác. Ấy vậy mà bằng cách nào đó, ta lại phải rút ra một giá trị *phi tất định* (một “số ngẫu nhiên”) từ một hệ thống tất định. Điều này được thực hiện nhờ vài ngón nghề toán học để tạo ra thứ ta gọi là số **giả ngẫu nhiên** (pseudorandom): những con số trông có vẻ na ná ngẫu nhiên, dù thực tế không phải vậy. Hiểu sự khác biệt giữa ngẫu nhiên và giả ngẫu nhiên mang lại hệ quả quan trọng cho các nhà thiết kế video game, và ngay cả các nhà thiết kế board game nếu họ từng dự định làm phiên bản máy tính cho game của mình (điều rất hay xảy ra với các board game “ăn khách”), hoặc nếu họ định đưa các linh kiện điện tử có chứa bất kỳ yếu tố ngẫu nhiên (randomness) nào vào board game của mình.

[24] **Nhưng trước hết… May rủi đối đầu Kỹ năng**

[25] Trước khi đi sâu vào tâm lý học và máy tính, có một giả định ngầm mà suốt tuần qua ta gần như đã lờ đi, rất đáng để bàn luận và đặt dấu hỏi. Giả định đó là thêm *một chút* ngẫu nhiên vào game thì có thể tốt, nhưng *quá nhiều* ngẫu nhiên lại là chuyện xấu… và có lẽ ta mang cảm giác rằng mọi game đều nằm dọc theo một dải liên tục nào đó giữa hai thái cực: “100% dựa trên kỹ năng” (như *Chess* hay *Go*) và “100% dựa trên may rủi” (như *Chutes & Ladders* hay *Candyland*).

[26] Nếu chỉ nhìn vào mấy game đó, ta thậm chí có thể nghĩ đến một ranh giới tương ứng giữa casual và hardcore: game càng nhiều yếu tố may rủi thì khán giả càng casual; kết quả game càng phụ thuộc vào kỹ năng thì ta càng coi game đó là hardcore.

[27] Tuy nhiên, chuyện không phải lúc nào cũng như vậy. Chẳng hạn, *Tic-Tac-Toe* chẳng có chút ngẫu nhiên nào cả, nhưng bình thường ta không coi nó là một game đòi hỏi nhiều kỹ năng. Trong khi đó, mỗi ván *Poker* lại mang tính ngẫu nhiên rất cao, nhưng ta vẫn coi đó là game mà kỹ năng chiếm ưu thế. Ấy thế mà *Blackjack* cũng ngẫu nhiên, nhưng trừ chuyện đếm bài ra, ta lại xem nó nặng tính may rủi hơn *Poker*.

[28] Rồi ta bước sang các cuộc thi đấu thể chất như thể thao chuyên nghiệp. Một mặt, ta coi đây là những trò chơi của kỹ năng. Ấy vậy mà người hâm mộ lại theo dõi đủ mọi loại thống kê (statistics) về cầu thủ và trận đấu, ta nói về tỷ lệ phần trăm cơ hội một cầu thủ ghi bàn hay sút trượt hay gì đó, còn dân cá độ thể thao thì đặt *tiền tươi thóc thật* vào kết quả trận đấu, cứ như thể đây không phải trò chơi kỹ năng mà là trò đỏ đen vậy.

[29] Chuyện gì đang xảy ra ở đây? Có vài cách giải thích.

[30] *Poker so với Blackjack*

[31] Tại sao cách ta nhìn nhận *Poker* và *Blackjack* lại khác nhau như vậy? Điểm khác biệt nằm ở thời điểm người chơi đặt cược, và kiểu tác động mà lựa chọn của người chơi tạo ra lên kết quả ván đấu.

[32] Trong *Poker*, một người chơi giỏi sẽ tính toán tỷ lệ để ước lượng xác suất mình đang cầm bài thắng, rồi đưa con số đó vào quyết định cược cùng với những phản ứng họ đọc được từ đối thủ. Khi có thêm bài được lật ra, người chơi điều chỉnh chiến lược của mình. Sự am hiểu tỷ lệ và khả năng ứng biến trước thay đổi của người chơi liên quan trực tiếp đến thành tích của họ trong game.

[33] Ngược lại, trong *Blackjack*, bạn đặt cược ngay từ đầu ván trước khi biết mình được chia lá gì, và nhìn chung bạn không có lựa chọn “tố thêm” (raise) hay “bỏ bài” (fold) khi thấy thêm các lá bài được lật ra.

[34] *Blackjack* đúng là có đòi hỏi chút kỹ năng, nhưng đó là kiểu kỹ năng rất khác với *Poker*. Biết khi nào nên rút thêm (hit), dằn bài (stand), tách bài (split) hay nhân đôi cược (double down) dựa trên tổng điểm của bạn, lá bài ngửa của nhà cái, và (nếu bạn đang đếm bài) tỷ lệ phần trăm bài lớn còn lại trong bộ… những thứ này là kỹ năng theo cùng kiểu như kỹ năng chơi *Pac-Man*. Bạn đang ghi nhớ và làm theo một khuôn mẫu tất định, chứ không thực sự đưa ra quyết định nào đặc biệt thú vị. Bạn chỉ đơn giản đặt cược theo một thuật toán, và kỳ vọng rằng về lâu dài mình sẽ đạt kết quả tốt nhất có thể trong giới hạn của việc xào bài. Đó cũng chính là lý do ta không cho rằng sòng bài có nhiều “kỹ năng” trong trò *Craps* hay *Roulette*, chỉ vì họ thắng nhiều hơn thua.

[35] *Thể thao chuyên nghiệp*

[36] Thế còn vấn đề thể thao, nơi một trò chơi rõ ràng dựa trên kỹ năng lại trông như có những lần tung xúc xắc ngẫu nhiên? Lý do cho nghịch lý này là mọi thứ phụ thuộc vào hệ quy chiếu của bạn. Nếu bạn là khán giả, theo định nghĩa bạn không hề kiểm soát được kết quả trận đấu; *đối với bạn* thì kết quả là một sự kiện ngẫu nhiên. Nếu bạn thực sự là một vận động viên trong đội, trận đấu thắng hay thua một phần là do trình độ kỹ năng của bạn. Đó là lý do vì sao một mặt các vận động viên thể thao được trả lương dựa trên số trận họ thắng (với *họ* đó không phải canh bạc), nhưng người hâm mộ thể thao vẫn có thể cá cược vào kết quả mang tính ngẫu nhiên (dưới góc nhìn của họ) của trận đấu.

[37] *Game hành động*

[38] Tính ngẫu nhiên hoạt động hơi khác một chút trong các video game hành động (như các game bắn súng góc nhìn thứ nhất — First-Person Shooter — điển hình), nơi người chơi dùng kỹ năng di chuyển và ngắm bắn để hạ đối thủ đồng thời tránh bị bắn trúng. Ta coi đây là những game kỹ năng, và thực tế các game này có vẻ phần lớn không tương thích với sự ngẫu nhiên. Bản thân hệ thống đã đủ hỗn loạn rồi mà chẳng cần tung xúc xắc ngẫu nhiên: nếu tôi bắn vào một mục tiêu đang di chuyển, tôi sẽ hoặc bắn trúng hoặc bắn trượt, tuỳ vào hàng loạt yếu tố khó mà kiểm soát hoàn toàn. Giờ giả sử nhà thiết kế lại tưởng mình thông minh khi thêm một độ lệch nhỏ vào đường đạn của khẩu súng lục rẻ tiền, để nó kém chính xác hơn. Bạn đưa ai đó vào đúng tâm ngắm, bóp cò… và bắn trượt, vì game quyết định ngẫu nhiên cho viên đạn bay lệch quá xa sang trái. Người chơi sẽ phản ứng thế nào với chuyện đó?

[39] Ờ thì, có thể họ sẽ không để ý. Nhịp game diễn ra quá nhanh, bạn đang chạy, họ đang chạy, bạn siết cò vài phát, bạn trượt, và bạn tự nhủ chắc mình ngắm chưa chuẩn như mình tưởng (hoặc họ né giỏi). Hoặc nếu họ đang đứng yên, bạn lẻn ra sau lưng họ, chắc mẩm mình có phát bắn *hoàn hảo* mà vẫn trượt, bạn sẽ có cảm giác như game vừa cướp trắng của mình vậy; chuyện đó chẳng vui chút nào và cũng không làm game thú vị hơn, nó chỉ khiến bạn thấy mình bị phạt một cách vô cớ dù đã bắn giỏi.

[40] Điều đó có nghĩa là may rủi không đóng vai trò gì trong game hành động chăng? Tôi nghĩ bạn *có thể* tăng yếu tố may rủi để san bằng sân chơi, nhưng bạn phải cực kỳ cẩn thận với cách làm. Đây là một ví dụ phổ biến về cách rất nhiều game FPS tăng lượng may rủi trong game: bắn trúng đầu (headshot). Ý tưởng ở đây là nếu bạn bắn trúng đầu đối phương thay vì các phần khác trên cơ thể, họ sẽ chết ngay lập tức, hoặc đại loại thế.

[41] Giờ có thể bạn đang nghĩ… khoan đã, đó chẳng phải là chuyện *kỹ năng* sao? Bạn được thưởng vì độ chính xác, bắn trúng một mục tiêu nhỏ và nhận sát thương cộng thêm vì bạn quá đỉnh… đúng không? Trong vài trường hợp thì đúng là thế, tuỳ từng game, nhưng ở rất nhiều game (nhất là các game đời cũ), độ chính xác cỡ đó đơn giản là bất khả thi trong hầu hết tình huống; bạn đang di chuyển, họ đang di chuyển, phần đầu có vùng trúng đạn (hit box) bé tí, khẩu súng lại không cho bạn phóng to đủ gần từ xa để chắc chắn mình không lệch một hai điểm ảnh theo bất kỳ hướng nào… nên ít nhất là từ xa, headshot không phải thứ mà đa số người chơi có thể chủ động tính trước. Dẫu vậy thỉnh thoảng nó vẫn cứ xảy ra, hoàn toàn tình cờ nếu bạn đang bắn đúng hướng đại khái… nên đôi khi, chẳng phải do chủ ý của người chơi, họ vẫn ăn được một cú headshot. Điều này giúp san bằng sân chơi đôi chút; nếu không có headshot, khi cần nhiều phát bắn mới hạ gục được một mạng, người chơi kỹ năng cao hơn gần như lúc nào cũng thắng vì họ giỏi né đạn, di chuyển vòng tròn vừa chạy vừa bắn (circle-strafing) và đủ thứ kỹ thuật khác cho phép họ áp đảo và vượt mặt người chơi yếu hơn. Khi có headshot, người chơi yếu hơn thỉnh thoảng sẽ vô tình hạ gục ngay lập tức, nên khả năng họ nếm trải *một vài* thành công sẽ cao hơn, và đó thường là điều bạn mong muốn với tư cách nhà thiết kế.

[42] *Dịch chuyển giữa May rủi và Kỹ năng*

[43] Như ta vừa thấy, với game hành động, việc thêm yếu tố may rủi vào game tuy lắt léo nhưng vẫn khả thi, bằng cách tạo ra những sự kiện khó xảy ra (nhưng vẫn có thể vô tình làm được).

[44] Với những game chậm rãi hơn, thiên về chiến lược hơn, việc thêm may rủi (hoặc kỹ năng) thẳng thắn hơn nhiều. Để tăng mức độ may rủi trong game:

- [45] Chuyển một số quyết định của người chơi thành các sự kiện ngẫu nhiên.
- [46] Giảm số lượng sự kiện ngẫu nhiên trong game (như vậy Luật Số Lớn (Law of Large Numbers) ít phát huy tác dụng hơn, do đó sự ngẫu nhiên ít có khả năng được phân phối đều hơn).
- [47] Tăng tầm ảnh hưởng của các sự kiện ngẫu nhiên lên trạng thái game.
- [48] Tăng *biên độ* của sự ngẫu nhiên, chẳng hạn đổi lần tung 1d6 thành 1d20.
- [49] Nếu bạn muốn tăng mức độ kỹ năng trong game, hãy làm ngược lại một số hoặc tất cả các bước trên.

[50] Tỷ lệ pha trộn “tốt nhất” giữa may rủi và kỹ năng cho một game bất kỳ là bao nhiêu? Điều đó chủ yếu phụ thuộc vào đối tượng người chơi mục tiêu của bạn. Trẻ nhỏ có thể chưa xử lý được nhiều lựa chọn cũng như các phép đánh đổi rủi ro/phần thưởng (risk/reward) hay ngắn hạn/dài hạn, nhưng chúng có thể tung xúc xắc hoặc quay vòng quay rồi làm theo chỉ dẫn. Người lớn thích cạnh tranh và game thủ lõi (core gamer) thường thích những game nghiêng nhiều hơn về phía kỹ năng để có thể thể hiện sự áp đảo của mình, nhưng (trừ các trường hợp cực đoan) không đến mức khiến họ cảm thấy mình *không bao giờ* có thể thắng một đối thủ mạnh hơn. Người chơi casual có thể coi game như một trải nghiệm giao lưu xã hội hơn là cơ hội để vận dụng phần não chiến lược, nên thực ra họ thích suy nghĩ ít hơn và đưa ra ít quyết định hơn để dành phần năng lực trí não có hạn cho việc trò chuyện với bạn bè. Không có một đáp án đúng duy nhất cho mọi game; hãy nhận ra rằng sẽ có một tỷ lệ pha trộn may rủi và kỹ năng phù hợp nhất cho *riêng* game của bạn, và một phần công việc của nhà thiết kế game là lắng nghe chính game của mình để tìm ra điểm cân bằng nó cần. Đôi khi điều đó có nghĩa là thêm nhiều ngẫu nhiên hơn, đôi khi là bớt nó đi, và đôi khi là giữ nguyên nhưng thay đổi *bản chất* của sự ngẫu nhiên. Những công cụ ta học được từ tuần trước hẳn đã cung cấp cho bạn đủ kỹ năng để đánh giá bản chất của sự ngẫu nhiên trong game mình, ít nhất là một phần, và thực hiện những thay đổi phù hợp.

[51] **Và giờ là… Tâm lý con người**

[52] Như ta đã thấy tuần trước, trực giác của con người nhìn chung cực kỳ tệ khi phải ước lượng tỷ lệ. Có lẽ bạn cũng đã nhận ra điều này với *Dragon Die* hay *Chuck-a-Luck*; xét theo trực giác, cả hai game dường như đều mang lại tỷ lệ thắng cao hơn thực tế. Nhiều người cũng hiểu sai về cách vận hành của xác suất, như ta đã thấy tuần trước với ngụy biện con bạc (gambler’s fallacy) — tức kỳ vọng rằng những sự kiện độc lập trước đó như các lần tung xúc xắc có khả năng ảnh hưởng tới những lần tung sau. Hãy cùng đào sâu vào những sai lầm tư duy này, cũng như hệ quả của chúng đối với người chơi và các nhà thiết kế game.

[53] *Thiên kiến chọn lọc (Selection Bias)*

[54] Khi được yêu cầu ước lượng tỷ lệ theo trực giác, trực giác của ta đến từ đâu? Lối tắt tư duy (heuristic) đầu tiên mà đa số mọi người sử dụng là kiểm tra khả năng gợi nhớ của trí nhớ: việc nhớ lại các sự kiện khác nhau dễ đến mức nào? Càng dễ nhớ ra nhiều ví dụ, ta càng cho rằng sự kiện đó dễ xảy ra hay có xác suất cao. Cách này thường cho kết quả khá ổn; nếu bạn tung một viên xúc xắc gian lận vài trăm lần và có vẻ nhớ rằng mặt số 4 xuất hiện nhiều hơn, nhiều khả năng trực giác của bạn về tần suất nó thực sự xuất hiện cũng khá sát. Như bạn có thể đoán, kiểu trực giác này sẽ sụp đổ mỗi khi một sự kiện hiếm gặp lại dễ nhớ hơn một sự kiện phổ biến.

[55] Tại sao sự kiện hiếm lại có thể dễ nhớ hơn sự kiện phổ biến? Trước hết, những sự kiện hiếm có tác động đủ mạnh thường hằn sâu trong tâm trí chúng ta (tôi cá là bạn có thể nhớ *chính xác* mình đã ở đâu khi những chiếc máy bay đâm vào toà tháp đôi). Đôi khi ta thấy các sự kiện hiếm xảy ra nhiều hơn sự kiện phổ biến do mức độ phủ sóng truyền thông. Ví dụ, nhiều người sợ chết vì tai nạn máy bay hơn là tai nạn ô tô, dù khả năng tử vong vì tai nạn ô tô cao hơn *rất nhiều*. Có vài lý do cho chuyện này, nhưng một trong số đó là bất cứ khi nào có máy bay rơi ở bất kỳ đâu, đó đều là tin tức quốc tế; ngược lại, tai nạn ô tô quá đỗi thường xuyên đến mức chẳng mấy khi được đưa tin… nên việc nhớ ra hàng loạt vụ rơi máy bay dễ hơn nhiều so với hàng loạt vụ tai nạn ô tô. Một ví dụ khác là xổ số; những người trúng số được truyền thông đưa tin rầm rộ trong khi hàng triệu người trượt thì không, khiến ta lầm tưởng rằng trúng số có xác suất cao hơn thực tế.

[56] Tất cả những chuyện này liên quan gì đến game? Trước hết, chúng ta có xu hướng nhớ những chiến thắng huy hoàng dễ hơn nhiều so với những thất bại bẽ bàng (một mánh khoé nữa của bộ não nhằm khiến cuộc sống dễ chịu hơn đôi chút). Con người có xu hướng mặc định rằng mình giỏi trên mức trung bình ở hầu hết mọi thứ, nên khi thiếu đi các số liệu thống kê thực tế, người chơi sẽ dễ đánh giá quá cao tỷ lệ thắng / kỹ năng của bản thân. Điều này rất nguy hiểm trong những game cho phép người chơi tự chọn độ khó hoặc tự chọn đối thủ. Nhìn chung, ta muốn người chơi giành chiến thắng ở một tỷ lệ phần trăm nhất định và tinh chỉnh độ khó của game theo đó; nếu người chơi chọn mức độ khó quá sức với mình, họ sẽ chật vật hơn và dễ nản chí bỏ cuộc. Khi nhận thức được xu hướng này, ta có thể tìm cách (chẳng hạn) đưa người chơi vào những trận đấu phù hợp với kỹ năng *thực sự* của họ — thông qua ghép trận tự động (automated matchmaking), điều chỉnh độ khó động (dynamic difficulty adjustment), hoặc các thủ thuật khác.

[57] *Thiên kiến vị kỷ (Self-Serving Bias)*

[58] Có một ngưỡng nhất định nơi một sự kiện tuy khó xảy ra nhưng vẫn khả dĩ, mà tại đó người chơi lại mặc định nó có khả năng xảy ra *cao hơn nhiều* so với thực tế. Trong bài diễn thuyết chính tại GDC năm nay của Sid Meier, từ kinh nghiệm của mình, ông đặt ngưỡng này vào khoảng 3:1 hoặc 4:1… nghĩa là nếu người chơi có cơ hội thắng từ 75 đến 80% trở lên, *và họ thực sự* thắng đúng bằng tỷ lệ phần trăm đó, họ vẫn sẽ thấy có gì đó sai sai, như thể mình đang thua nhiều hơn mức đáng ra phải chịu. Những người playtest của ông kỳ vọng sẽ thắng *gần như mọi lúc*, tôi đoán là khoảng 95% số lần, nếu màn hình hiển thị cơ hội thắng 75% hoặc 80%.

[59] Người chơi cũng mắc thiên kiến vị kỷ, điều có lẽ gắn liền với chuyện tôi vừa nói trước đó rằng ai cũng nghĩ mình trên mức trung bình. Vì vậy, trong khi người chơi *không* chấp nhận nổi việc thua 1/4 số lần khi nắm lợi thế thắng 75%, họ lại *hoàn toàn* thấy ổn khi *thắng* 1/4 số lần nếu đang ở thế *bất lợi* 1:3.

[60] *Thiên kiến quy kết (Attribution Bias)*

[61] Nhìn chung, người chơi dễ chấp nhận một phần thưởng ngẫu nhiên hơn nhiều so với một trở ngại hay hình phạt (punishment) ngẫu nhiên. Và thú vị là họ diễn giải hai kiểu sự kiện ngẫu nhiên này theo hai cách hoàn toàn khác nhau.

[62] Với một phần thưởng ngẫu nhiên, người chơi có xu hướng quy về bản thân, tin rằng họ xứng đáng nhận phần thưởng đó nhờ khả năng ra quyết định và chiến lược vượt trội khi chơi. Tất nhiên, có thể đó là một cú tung xúc xắc ăn may, nhưng chính họ mới là người *chọn* đi nước cờ dẫn đến cú tung xúc xắc đó, và *rủi ro có tính toán của họ đã được đền đáp*, thế nên rõ ràng đây là một quyết định sáng suốt từ phía họ.

[63] Với một trở ngại ngẫu nhiên, người chơi lại có xu hướng đổ lỗi ra bên ngoài; họ trách xúc xắc hay bài bạc, họ bảo mình chỉ là xui xẻo thôi. Nếu chuyện đó lặp lại quá nhiều, họ thậm chí có thể đi xa tới mức nói rằng mình không thích game này vì nó *không công bằng*. Nếu đủ gắn bó về mặt cảm xúc với ván chơi, chẳng hạn như trong một trò đánh bạc ăn tiền lớn, họ còn có thể tố người chơi khác gian lận! Với video game, phần logic và bộ sinh số ngẫu nhiên bị ẩn đi, nên ta còn chứng kiến nhiều hành vi kỳ quặc hơn nữa từ người chơi. Một số người chơi thực sự tin rằng AI đang lén xem dữ liệu game hoặc tự ý sửa các con số sau lưng họ và cố tình gian lận, bởi suy cho cùng nó là máy tính nên về lý thuyết nó làm thế được mà.

[64] Về cơ bản, con người đối diện với thất bại rất khác so với chiến thắng, cả trong game lẫn ngoài đời.

[65] *Hiệu ứng mỏ neo (Anchoring)*

[66] Một kiểu hiểu sai tỷ lệ nữa của con người là hiện tượng gọi là *hiệu ứng mỏ neo*. Ý tưởng ở đây là bất kể con số đầu tiên mà người ta nhìn thấy là gì, họ sẽ bám chặt vào nó và đánh giá nó quá cao. Chẳng hạn, nếu bạn bước vào một sòng bài và nhìn vào bất kỳ chiếc máy đánh bạc (slot machine) ngẫu nhiên nào, thứ to nhất, đập vào mắt nhất trên đó có lẽ là số xu bạn có thể thắng khi nổ hũ (jackpot). Chính vì người ta nhìn vào con số đó và tập trung vào nó, họ nảy sinh cảm giác rằng cơ hội thắng của mình lớn hơn nhiều so với thực tế.

[67] Sid Meier đã nhắc đến một khía cạnh thú vị của hiện tượng này trong bài diễn thuyết chính của ông. Những người playtest — chính những người vốn hoàn toàn vui vẻ chấp nhận thua 1/3 số lần khi có lợi thế 2:1 đúng như lý thuyết — lại cảm thấy game không công bằng nếu họ thua 1/3 số lần khi có lợi thế 20:10. Tại sao? Bởi vì con số đầu tiên họ nhìn thấy là số 20, trông có vẻ là một con số lớn nên họ thấy mình đang nắm rất nhiều sức mạnh… và nó có cảm giác lớn hơn 10 rất nhiều, nên họ nghĩ mình phải có lợi thế áp đảo. (Tất nhiên, nếu ở thế bất lợi 10:20, họ lại hoàn toàn vui vẻ chấp nhận thắng 1 trong 3 lần.)

[68] Điều này cũng có nghĩa là một người chơi sở hữu, giả sử, một lượng sát thương cơ bản nhỏ cộng thêm hàng tá chỉ số thưởng thêm có thể sẽ đánh giá thấp tổng lượng sát thương mình thực sự gây ra.

[69] *Ngụy biện con bạc (The Gambler’s Fallacy)*

[70] Giờ ta quay lại với ngụy biện con bạc: con người kỳ vọng các con số ngẫu nhiên phải *trông có vẻ* ngẫu nhiên. Những chuỗi kết quả dài lặp lại khiến người ta lo lắng và nghi ngờ liệu các con số đó có thực sự ngẫu nhiên hay không.

[71] Một con số thống kê tôi tìm thấy trong tài liệu nghiên cứu cho biết rằng nếu bạn yêu cầu một người tự nghĩ ra trong đầu một danh sách tung đồng xu “ngẫu nhiên”, kết quả họ đưa ra thường không hề ngẫu nhiên cho lắm. Cụ thể, nếu kết quả trước đó của họ là Ngửa, họ có 60% khả năng chọn Sấp cho lần tiếp theo, và ngược lại (điều này giả định bạn chỉ bảo họ tự *đọc* “Ngửa” hoặc “Sấp” từ trong đầu khi được yêu cầu tạo ra một kết quả “ngẫu nhiên”, chứ không phải họ đang tung đồng xu thật). Trong một chuỗi vỏn vẹn 10 lần tung đồng xu, thực ra khả năng xuất hiện 4 lần Ngửa hoặc 4 lần Sấp liên tiếp là khá cao (vì xác suất ra 4 lần liên tiếp là 1 trên 8), nhưng nếu bạn bảo ai đó tự đọc ra mười số “ngẫu nhiên” chỉ gồm 0 hoặc 1 từ trong đầu, nhiều khả năng họ thậm chí còn không cho bạn nổi 3 số giống nhau liên tiếp.

[72] Điều này có thể đánh lạc hướng người chơi theo những cách ít lộ liễu hơn. Đây là một ví dụ nữa, cũng lấy từ bài diễn thuyết của Sid. Còn nhớ chuyện người chơi cảm thấy lợi thế 3:1 nghĩa là họ gần như chắc thắng, nhưng lại chấp nhận được việc thua một màn đọ sức 2:1 khoảng 1/3 số lần chứ? Hoá ra nếu họ thua *hai* màn đọ sức 2:1 *liên tiếp*, rất nhiều người sẽ cảm thấy sai sai; họ không kỳ vọng những sự kiện ít xảy ra lại lặp lại nhiều lần liền nhau, dù theo quy luật xác suất thì chuyện đó hoàn toàn phải xảy ra.

[73] Đây là một ví dụ khác cho thấy tại sao với tư cách nhà thiết kế game, chúng ta cần đặc biệt lưu tâm đến chuyện này. Giả sử bạn thiết kế một video game có chuỗi tung đồng xu công bằng như một phần của cơ chế cốt lõi (core mechanics) — có thể dùng để quyết định ai đi trước ở mỗi lượt, hay đại loại thế. Xác suất cho bạn biết rằng cứ 1 trên mỗi 32 ván chơi, *sáu lần tung đồng xu đầu tiên* sẽ cho ra kết quả *giống hệt* nhau. Nếu người chơi chứng kiến điều này ngay trong lần đầu làm quen với game của bạn, họ có thể thấy sự kiện này phi lý đến mức bộ sinh số “ngẫu nhiên” trong game kiểu gì cũng bị lỗi. Nếu đồng xu nghiêng về phía họ, họ sẽ chẳng phàn nàn gì… nhưng khi hiện tượng hồi quy về giá trị trung bình (regression to the mean) bắt đầu phát huy tác dụng và họ thua một nửa số lần đúng như lẽ ra phải thế, họ sẽ bắt đầu cảm thấy game đang gian lận, và phải mất một lúc lâu họ mới bỏ được ấn tượng ban đầu (sai lầm) rằng mình dễ thắng khi tung xu hơn. Tệ hơn nữa, nếu người chơi dính sáu ván thua liên tiếp ngay từ đầu, bạn cứ cá đi là họ gần như chắc chắn sẽ nghĩ game của bạn không công bằng. Để thấy vấn đề này có thể lớn tới mức nào, hãy giả sử game của bạn thành công ở mức vừa phải, bán được 3.2 triệu bản. Khi đó, sẽ có *một trăm nghìn* người chơi gặp phải chuỗi 6 lần giống hệt nhau ngay trong trải nghiệm đầu tiên ở ván đầu tiên của họ. Chừng đó là rất nhiều người chơi sẽ nghĩ game của bạn không công bằng đấy!

[74] Ngụy biện con bạc là thứ chúng ta có thể tận dụng với tư cách game thủ. Người ta cho rằng những chuỗi lặp dài trông không ngẫu nhiên, nên khi cố “chơi một cách ngẫu nhiên”, thực tế họ lại đổi lựa chọn thường xuyên hơn mức lẽ ra phải có. Trước một đối thủ không phải cỡ vô địch, bạn có thể thắng hơn một nửa số ván *Oẳn tù tì* (Rock-Paper-Scissors) chỉ nhờ biết điều này. Hãy khăng khăng đòi chơi kiểu thắng 3 trong 5 ván, hay 4 trong 7 ván, hoặc tương tự. Vì bạn biết đối thủ ít có khả năng ra lặp lại nước vừa đánh, ở các ván tiếp theo bạn hãy ra thứ vốn thua *nước trước đó* của đối thủ, bởi đối thủ nhiều khả năng sẽ không ra cùng một thứ hai lần liên tiếp, nên khả năng cao bạn sẽ không thua (tệ nhất cũng chỉ hoà).

[75] *Ngụy biện bàn tay nóng (The Hot-Hand Fallacy)*

[76] Có một biến thể của Ngụy biện con bạc chủ yếu áp dụng cho thể thao và các game hành động khác. Ngụy biện *bàn tay nóng* có tên như vậy vì trong môn *bóng rổ*, người hâm mộ bắt đầu nảy ra ý nghĩ rằng nếu một cầu thủ ném vào rổ hai hoặc ba quả liên tiếp, họ đang “vào cầu” và nhiều khả năng sẽ tiếp tục ghi điểm mà không ném trượt. (Ta thậm chí còn thấy điều này trong các game thể thao như *NBA Jam*, nơi trạng thái “bốc cháy” (on fire) thực sự là một cơ chế mang lại cho người chơi lợi thế về tốc độ và độ chính xác… cùng vài hiệu ứng cực ngầu như làm rổ phát nổ trong một quả cầu lửa hạt nhân.)

[77] Khi các nhà lý thuyết xác suất xem xét điều này, phản ứng đầu tiên của họ là mỗi cú ném là một sự kiện độc lập, giống như tung xúc xắc, nên chẳng có lý do gì các cú ném trước lại ảnh hưởng chút nào đến các cú ném sau. Họ dự đoán rằng một cầu thủ sẽ có xác suất ném trúng *y hệt nhau*, *bất kể* chuyện gì đã xảy ra ở những lần ném trước của cầu thủ đó.

[78] Khoan đã nào, người hâm mộ *bóng rổ* lên tiếng. Ai bảo đó là những sự kiện hoàn toàn độc lập? Tâm lý đóng vai trò quan trọng trong phong độ thể thao chứ. Biết đâu cầu thủ tự tin hơn sau khi ném thành công vài quả, và điều đó giúp họ chơi hay hơn. Biết đâu tiếng cổ vũ của khán giả tiếp thêm cho họ chút năng lượng tinh thần. Biết đâu những quả ném trước đó là dấu hiệu cho thấy cầu thủ đang tập trung cao độ vào trận đấu và đạt trạng thái dòng chảy (flow state) cực kỳ vững vàng, khiến họ dễ tiếp tục thi đấu tốt hơn. Ai mà biết được?

[79] Cũng có lý, các nhà lý thuyết xác suất đáp, thế là họ đi xem xét số liệu thống kê thực tế từ hàng loạt trận đấu để kiểm tra xem các quả ném vào trước đó có giá trị dự báo nào cho phong độ sau đó không.

[80] Hoá ra cả các nhà lý thuyết lẫn người hâm mộ thể thao đều sai. Nếu một cầu thủ ném vào vài quả liên tiếp, điều đó lại làm tăng nhẹ khả năng họ *ném trượt* ở lượt tiếp theo — chuỗi ghi điểm càng dài, khả năng trượt càng lớn (so với mức kỳ vọng theo ngẫu nhiên). Tại sao? Tôi không nghĩ ta biết chắc chắn, nhưng nhiều khả năng là do một tác động tâm lý tiêu cực nào đó. Có thể cầu thủ thấm mệt. Có thể đội bạn thấy cầu thủ đó nguy hiểm hơn nên kèm cặp quyết liệt hơn mỗi khi họ cầm bóng. Có thể tiếng reo hò của đám đông làm gián đoạn trạng thái dòng chảy của cầu thủ, hoặc có thể cầu thủ trở nên quá tự tin và bắt đầu mạo hiểm một cách không cần thiết.

[81] Dù thế nào đi nữa, đây là điều gây bất lợi cho ta mỗi khi người chơi có thể tích luỹ chuỗi thắng trong game — nhất là nếu ta gắn nó với các phần thưởng xã hội, chẳng hạn như thành tựu (achievement), cúp (trophy) hay bảng xếp hạng đặc biệt tôn vinh người chơi có chuỗi thắng dài. Tại sao điều này lại nguy hiểm? Bởi ở trường hợp tốt nhất, *ngay cả khi mỗi ván chơi thực sự là một sự kiện ngẫu nhiên độc lập*, ta biết rằng một chuỗi thắng là chuyện bất thường. Nếu phong độ tổng thể của người chơi nằm trên một dạng đường cong xác suất nào đó — thường là đường cong hình chuông (bell curve) — và họ tình cờ đạt phong độ cao bất thường trong một ván hay một phiên chơi nào đó, nhiều khả năng ván tiếp theo của họ sẽ rơi xuống vị trí thấp hơn trên đường cong. Người chơi có thể lầm tưởng rằng kỹ năng của mình đã tiến bộ vượt bậc; khi bắt đầu thua lại, họ sẽ thấy ức chế, bởi họ *biết* mình có thể làm tốt hơn thế. Thành ra, khi chuỗi thắng tất yếu chấm dứt, toàn bộ trải nghiệm đó bị nhuốm màu tiêu cực trong tâm trí người chơi. Cứ như thể nhà thiết kế đã cố tình dựng nên một hệ thống tự động trừng phạt người chơi sau mỗi lần thưởng vậy.

[82] **Houston, chúng ta gặp rắc rối rồi…**

[83] Tóm lại, đây là những vấn đề mà các nhà thiết kế chúng ta phải đối mặt khi người chơi tiếp xúc với hệ thống ngẫu nhiên trong game:

- [84] Thiên kiến chọn lọc: những sự kiện ít xảy ra nhưng đáng nhớ bị nhìn nhận là dễ xảy ra hơn thực tế.
- [85] Thiên kiến vị kỷ: một “trận thua khó xảy ra” bị diễn giải thành “trận thua gần như bất khả thi” khi tỷ lệ nghiêng về phía người chơi. Tuy nhiên, một “trận thắng khó xảy ra” vẫn được diễn giải đúng là “trận thắng khó xảy ra nhưng vẫn khả dĩ” khi tỷ lệ bất lợi cho người chơi.
- [86] Thiên kiến quy kết: kết quả ngẫu nhiên tích cực được cho là nhờ kỹ năng của người chơi; kết quả ngẫu nhiên tiêu cực bị cho là do xui xẻo (hoặc tệ hơn, do gian lận).
- [87] Hiệu ứng mỏ neo: người chơi đánh giá quá cao con số đầu tiên hoặc con số lớn nhất họ nhìn thấy.
- [88] Ngụy biện con bạc: cho rằng một chuỗi kết quả giống hệt nhau sẽ làm *giảm* khả năng chuỗi đó tiếp tục.
- [89] Ngụy biện bàn tay nóng: cho rằng một chuỗi kết quả giống hệt nhau sẽ làm *tăng* khả năng chuỗi đó tiếp tục.

[90] Bài học ở đây là nếu bạn hiển thị xác suất *thực tế* của game cho người chơi, và game của bạn tạo ra những con số ngẫu nhiên công bằng, *người chơi sẽ phàn nàn* vì theo họ và sự hiểu biết sai lệch của họ về xác suất, *game mang lại cảm giác sai sai*.

[91] Là nhà thiết kế, ta làm gì trước chuyện này? Ta có thể than thở với nhau rằng mấy người chơi ngốc nghếch của mình ai nấy đều dốt toán. Nhưng liệu có cách nào để tận dụng kiến thức này nhằm làm ra những game hay hơn không?

[92] **Khi nhà thiết kế hoá ác**

[93] Một cách phản ứng trước kiến thức này là khai thác nó để rút những khoản tiền khổng lồ từ túi người khác. Các nhà thiết kế game ngả sang Mặt Tối của Thần Lực (Dark Side of the Force) thường đầu quân cho ngành cờ bạc, tiếp thị và quảng cáo, hoặc chiến lược chính trị. (Tôi nói vậy và xin cáo lỗi trước với bất kỳ nhà thiết kế lương thiện nào tình cờ làm việc trong những ngành này.)

[94] *Cờ bạc*

[95] Xổ số và sòng bài thường xuyên tận dụng thiên kiến chọn lọc bằng cách quảng bá rầm rộ những người thắng giải, khiến người ta cảm thấy cơ hội trúng thưởng cao hơn thực tế. Một chiêu khác mà họ có thể dùng nếu kém lương thiện hơn là cài đặt máy để tạo ra kết quả *suýt trúng* thường xuyên hơn mức xác suất ngẫu nhiên dự đoán, chẳng hạn như hiện ra hai biểu tượng Bar rồi một ô trống trên máy đánh bạc, hoặc ra bốn trong năm lá của bộ Royal Flush trong game video poker. Những kết quả này tạo cho người chơi ảo giác rằng họ đang ở sát chiến thắng thường xuyên hơn thực tế, làm tăng sự phấn khích và kỳ vọng sắp nổ hũ, khiến họ dễ tiếp tục chơi hơn.

[96] *Tiếp thị và Quảng cáo*

[97] Dân tiếp thị suốt ngày dùng nguyên lý hiệu ứng mỏ neo để thay đổi kỳ vọng của chúng ta về giá cả. Chẳng hạn, siêu thị gần nhà bạn có thể dán đầy những nhãn giảm giá cỡ lớn khắp nơi để thu hút sự chú ý của bạn vào mức giá thấp của một vài mặt hàng chọn lọc, và bộ não của ta sẽ mặc định rằng các món đồ khác xung quanh *cũng* rẻ hơn tương ứng… dù thực tế chẳng phải vậy.

[98] Một ví dụ khác về hiệu ứng mỏ neo là một đại lý ô tô có thể đặt hai mẫu xe gần như giống hệt nhau cạnh nhau, một chiếc dán giá niêm yết cực cao còn chiếc kia giá thấp hơn (nhưng vẫn cao). Khách mua nhìn thấy mức giá lớn đầu tiên và neo vào đó, rồi họ nhìn sang mức giá thấp hơn và cảm thấy *khi so sánh* thì mình đang mua được một món hời thật sự… dù thực chất họ vẫn đang bị chặt chém.

[99] *Chiến lược chính trị*

[100] Các chính trị gia có cả tá chiêu trò để giành phiếu bầu. Một chiêu phổ biến ngày nay là thổi phồng nỗi sợ của công chúng về những sự kiện cực kỳ hiếm gặp nhưng được truyền thông đưa tin rầm rộ như khủng bố hay siêu bão, rồi hứa hẹn khi tranh cử rằng họ sẽ bảo vệ bạn và giữ an toàn cho gia đình bạn. Rất có thể họ sẽ nói đúng, bởi những sự kiện đó hiếm gặp đến mức *dù sao chúng cũng khó mà xảy ra lần nữa*.

[101] *Những kẻ lừa đảo*

[102] Những nhà thiết kế game *thực sự* xấu xa dùng kiến thức tâm lý học của mình để làm những việc cực kỳ hiệu quả, và cũng cực kỳ phi pháp. Một trò lừa đảo mà tôi từng nghe kể là gửi thư cho thật nhiều người, đưa ra “lời khuyên đầu tư” và bảo họ theo dõi một mã cổ phiếu giá rẻ nào đó từ hôm nay sang ngày mai. Một nửa số thư dự đoán cổ phiếu sẽ tăng, nửa còn lại nói nó sẽ giảm. Sau đó, bất kể thực tế diễn ra thế nào, bạn lấy nửa danh sách mà mình đoán đúng rồi đưa ra một dự đoán nữa. Lặp lại như vậy bốn hoặc năm lần, cuối cùng bạn còn lại một nhóm nhỏ những người mà mọi dự đoán bạn gửi cho họ đều đúng phóc. Và những người đó sẽ nghĩ *không đời nào* đó chỉ là ăn may ngẫu nhiên, bạn *chắc chắn* phải có một hệ thống thực sự hiệu quả, thế là họ đưa cho bạn hàng đống tiền, còn bạn thì chuồn khỏi thị trấn và chuyển sang Fiji hay đâu đó sống.

[103] **Thế còn những nhà thiết kế game tốt thì sao?**

[104] Tất cả những điều đó đều rất ổn cho ai trong chúng ta muốn đi làm kẻ lừa đảo (hoặc cho những ai không muốn bị lừa). Nhưng còn những người trong chúng ta vẫn muốn, bạn biết đấy, làm game để giải trí thì sao?

[105] Chúng ta phải nhớ rằng mình đang kiến tạo trải nghiệm cho người chơi. Nếu muốn trải nghiệm đó tích cực, chúng ta cần tính đến việc người chơi sẽ không hiểu được một cách trực giác các xác suất được thể hiện trong game, và điều chỉnh thiết kế của mình cho phù hợp.

[106] *Làm lệch xác suất*

[107] Một cách làm là nói với người chơi một đằng, nhưng thực tế lại làm một nẻo. Nếu ta bảo người chơi rằng họ có 75% cơ hội thắng, thì bên dưới hệ thống ta có thể thực sự tung xác suất như thể đó là 95%. Nếu người chơi gặp thất bại, ta có thể khiến lần thất bại kế tiếp *ít* có khả năng xảy ra hơn theo kiểu cộng dồn; điều này làm cho những chuỗi thua dài trở nên khó xảy ra, còn những chuỗi thua siêu dài thì bất khả thi.

[108] *Sự kiện ngẫu nhiên*

[109] Chúng ta cần sử dụng các sự kiện ngẫu nhiên một cách hết sức cẩn trọng, nhất là những sự kiện có tác động lớn làm thay đổi cục diện game, và *đặc biệt* là những sự kiện bất lợi cho người chơi. Nhìn chung, ta nên tránh vùi dập người chơi quá nặng nề chỉ vì một sự kiện ngẫu nhiên đơn lẻ; nếu không, người chơi có thể tưởng mình đã làm sai điều gì đó (rồi cố tìm hiểu xem sai ở đâu mà chẳng ra), hoặc họ sẽ thấy bực bội vì chiến lược của mình bị phá tan tành chỉ bởi một cú tung xúc xắc xui xẻo và chẳng muốn chơi nữa. Nói thật rõ *tại sao* sự kiện xấu đó lại xảy ra (và có thể làm gì để ngăn nó trong những lần chơi sau) sẽ giúp người chơi vẫn cảm thấy mình đang làm chủ tình thế.

[110] *Khắc chế hiệu ứng “tay đỏ”*

[111] Để khắc chế vấn đề “tay đỏ” (hot-hand — nơi một chuỗi thắng khiến người chơi dễ mắc sai lầm hơn), một cách là giảm nhẹ tầm quan trọng của các “chuỗi” trong game, để ngay từ đầu người chơi không để ý rằng mình đang có chuỗi thắng (và do đó cũng sẽ không để ý, hoặc không thấy tệ đến thế, khi chuỗi đó kết thúc).

[112] Nếu chúng ta *có* đưa vào cơ chế chuỗi thắng, một cách có thể làm là lồng ghép nó vào một vòng phản hồi dương (positive feedback loop), trao cho người chơi một lợi thế trong lối chơi để bù đắp cho khả năng bắn trượt cao hơn sau một loạt cú trúng liên tiếp. Chẳng hạn, trong *Modern Warfare 2*, người chơi nhận được một số phần thưởng nhất định nếu duy trì được chuỗi hạ gục (hạ gục nhiều kẻ địch mà bản thân không bị tiêu diệt), bao gồm vũ khí xịn hơn, yểm trợ đường không, và thậm chí cả một đòn tấn công hạt nhân. Với mỗi phần thưởng, chuỗi của họ lại càng có khả năng kéo dài hơn vì giờ họ đã mạnh hơn.

[113] *Tóm tắt*

[114] Nói ngắn gọn, chúng ta biết người chơi có cách hiểu sai lệch về xác suất. Nếu hiểu rõ *bản chất* của những sai lệch này, chúng ta có thể thay đổi cách vận hành của game để khớp với kỳ vọng của người chơi. Điều này sẽ khiến game có cảm giác vui hơn và công bằng hơn đối với họ. Về cơ bản, đây chính là một trong những bài học lớn rút ra từ bài diễn thuyết chính của Sid Meier tại GDC năm nay.

[115] **Một câu hỏi về đạo đức nghề nghiệp**

[116] Nào, điều này không phải ai cũng thấy xuôi tai. Sau GDC, ít nhất cũng có vài người lên tiếng: khoan đã, như vậy chẳng phải là thiếu trung thực sao? Là những nhà thiết kế game, chúng ta dạy người chơi thông qua các hệ thống do mình thiết kế. Nếu ta bẻ cong các quy luật xác suất trong game nhằm củng cố cách hiểu sai lệch của người chơi về cách xác suất vận hành, chẳng phải ta đang làm hại người chơi sao? Chẳng phải ta đang lấy một điều *mà chính ta biết rõ là sai* để dạy lại cho người chơi *như thể nó là đúng* sao?

[117] Một lập luận phản bác có thể là: nếu người chơi không thấy vui (bất kể nguyên nhân là do thiết kế tệ của ta hay do họ hiểu kém về toán học), thì nhà thiết kế phải thiết kế theo hướng có lợi cho người chơi – đặc biệt khi họ chịu trách nhiệm trước một nhà phát triển và nhà phát hành đang trông chờ doanh số lớn. Nhưng lập luận này có hẳn là xác đáng không? Ví dụ như *Poker*, cực kỳ phổ biến và sinh lời khủng khiếp… dù nó trừng phạt không thương tiếc bất kỳ người chơi nào dám ôm giữ dù chỉ một sai lệch trong cách suy nghĩ về xác suất.

[118] Cho đến tận hôm nay, tôi nghĩ đây vẫn là một câu hỏi mở, và là điều mỗi nhà thiết kế phải tự mình quyết định, dựa trên hệ giá trị cá nhân và những tựa game cụ thể mà họ đang thiết kế. Hãy dành một chút thời gian tự suy ngẫm về những câu hỏi sau:

- [119] Liệu xác suất trong game có phải là thứ ta có thể đặt ra như một vấn đề đạo đức nghề nghiệp không?
- [120] Ta cân bằng ra sao giữa tầm quan trọng của việc mang lại niềm vui cho người chơi (nhất là khi họ đang *trả tiền* cho điều đó) với việc mang lại cho họ một mô tả chính xác về thực tế?
- [121] Điều gì quan trọng hơn: game *thực sự* vận hành ra sao, hay người chơi *cảm nhận* nó vận hành ra sao?

[122] **Thêm một giải pháp nữa**

[123] Tôi có thể đề xuất thêm một giải pháp khác hữu hiệu trong một số tình huống cụ thể: đó là đừng chỉ cho người chơi thấy các xác suất được công bố, mà hãy cho họ thấy cả *kết quả* *thực tế* nữa. Chẳng hạn, nếu bạn nhờ người chơi ước lượng tỷ lệ thắng của họ trong một game không theo dõi thông số này, họ rất có thể sẽ ước lượng cao hơn giá trị thực. Nếu số trận thắng, thua và tỷ lệ thắng được hiển thị mỗi khi họ bắt đầu một ván mới, họ sẽ có cái nhìn chính xác hơn nhiều về trình độ thực sự của mình.

[124] Thế còn khi bạn có một bộ sinh số ngẫu nhiên thì sao? Xem thử tình huống này có quen với bạn không nhé: bạn đang chơi *Tetris* và đến một lúc nào đó, bạn đinh ninh rằng cái game này đang cố chơi khăm mình. Hình như bạn chẳng bao giờ ra được cái thanh dài thẳng tắp kia cho tới *ngay sau khi* bạn vừa hết cần nó, đúng không? Phiên bản *Tetris* yêu thích nhất của tôi cho tới tận hôm nay, bản máy thùng (arcade), có một giải pháp rất gọn ghẽ cho chuyện này: khi chơi đơn, màn chơi của bạn chiếm nửa bên trái màn hình, còn nửa bên phải được dùng để thống kê xem mỗi loại khối gạch đã rơi xuống bao nhiêu lần. Thế nên nếu bạn cảm thấy mình đang bị chơi xấu, bạn có thể liếc sang bên đó để xem game có *thực sự* đang chơi xấu bạn không, hay chỉ là do bạn tưởng tượng. Và nếu để ý theo thời gian, bạn sẽ thấy đúng là thi thoảng trong phạm vi một màn chơi duy nhất, bạn có thể nhận được loại khối này nhỉnh hơn loại kia một chút so với mức trung bình, nhưng về lâu dài mọi thứ sẽ tự cân bằng lại, và phần lớn thời gian bạn nhận được số lượng mỗi loại gạch xấp xỉ như nhau. Game vốn công bằng, và nó có thể chứng minh điều đó bằng những con số thực tế rõ ràng, hiển thị cho người chơi ngay theo thời gian thực.

[125] Cách này có thể áp dụng cho các game khác như thế nào? Trong một game điện tử *Poker* đấu với đối thủ AI, sau mỗi ván bài bạn có thể cho người chơi biết liệu họ có thực sự cầm bài thắng hay không, đồng thời liên tục theo dõi tỷ lệ bài thắng của họ, để họ biết việc xào bài là công bằng. (Điều này có thể gây tranh cãi hơn khi đấu với người thật, vì nó tiết lộ cho bạn đôi chút về thói quen cược hù của đối thủ.) Nếu bạn đang làm một phiên bản của board game *RISK* có mô phỏng tung xúc xắc, hãy để game ghi lại tần suất ra của từng con số hoặc từng tổ hợp, và cho phép người chơi xem các thống kê (statistics) đó bất cứ lúc nào. Và cứ thế mà suy rộng ra.

[126] Những thứ như vậy lại trấn an đáng ngạc nhiên đối với một người chơi vốn chẳng bao giờ có thể biết *chắc chắn* liệu sự ngẫu nhiên bên trong máy tính có công bằng hay không.

[127] **Khi ngẫu nhiên không thực sự ngẫu nhiên**

[128] Điều này đưa chúng ta đến sự phân biệt giữa các con số *ngẫu nhiên* và các con số *giả ngẫu nhiên* (pseudorandom). Pseudorandom theo nghĩa đen là “ngẫu nhiên giả”, và trong trường hợp này có nghĩa là nó không thực sự hoàn toàn ngẫu nhiên, mà chỉ trông có vẻ như vậy thôi.

[129] Nào, hầu hết những thứ ta dùng để tạo tính ngẫu nhiên *ngay cả trong các game vật lý* cũng không ngẫu nhiên một cách hoàn hảo. Những quả bóng sơn số trong lồng quay dùng cho Bingo có thể có xác suất rơi ra cao hoặc thấp hơn một chút vì lớp sơn làm trọng lượng của chúng hơi chênh lệch nhau. Xúc xắc 6 mặt có các chấm khoét lõm có thể hơi nặng lệch về một phía nào đó vì thực chất chúng bị khoét bớt vật liệu, khiến trọng tâm hơi bị lệch. Ngoài ra, rất nhiều viên xúc xắc 6 mặt có các cạnh bo cong, và nếu độ cong đó hơi khác nhau thì viên xúc xắc sẽ dễ lăn tiếp hơn một chút khi chạm vào những mặt nhất định, từ đó hơi dễ hoặc hơi khó dừng ở một số con số nhất định hơn. Xúc xắc 20 mặt có thể hơi thuôn dài thay vì tròn đều hoàn hảo (do quy trình sản xuất), khiến các con số ở phần rìa hơi khó ra hơn một chút. Tất cả những chuyện này còn chưa tính đến xúc xắc cố tình độ chì, hay người tung xúc xắc đã luyện tập cách ném ra đúng con số mình muốn!

[130] Thế còn bài tây thì sao? Đủ loại nghiên cứu đã chỉ ra rằng cách chúng ta xào một bộ bài thông thường không hề ngẫu nhiên, và thực tế nếu bạn xào theo một kiểu nhất định đủ một số lần cụ thể (tôi quên con số chính xác rồi nhưng nó không lớn lắm đâu), bộ bài sẽ quay trở lại gần như y nguyên trạng thái ban đầu; các nhà ảo thuật bài dùng mẹo này để tỏ vẻ như đang xào bài trong khi thực chất lại đang xếp bài. Ngay cả một kiểu xào trung thực cũng không ngẫu nhiên hoàn hảo; thử nghĩ xem, ví dụ tùy vào cách bạn xào mà lá bài trên cùng hoặc dưới cùng nhiều khả năng sẽ giữ nguyên vị trí sau một lần xào bài kiểu lồng mép (riffle-shuffle), nên bạn phải xào đủ một số lần nhất định trước khi bộ bài được trộn ngẫu nhiên đủ kỹ. Ngay cả khi *không* cố tình xếp bài, điểm mấu chốt vẫn là không phải mọi kết quả xào bài đều có khả năng xảy ra ngang nhau.

[131] Ở Las Vegas, họ phải *cực kỳ* cẩn trọng với những chuyện này, đó là lý do bạn sẽ thấy xúc xắc ở sòng bạc khác xa mấy viên d6 màu trắng chấm đen bạn có ở nhà. Chỉ một viên xúc xắc hơi thiếu công bằng thôi cũng có thể khiến sòng bạc mất giấy phép kinh doanh cờ bạc (hoặc mất tiền vào tay những người chơi đủ lão luyện biết cách tung xúc xắc gian lận), thứ vốn mang lại hàng tỷ đô la chỉ riêng từ lợi thế nhà cái (House advantage) trung thực và dài hạn của họ, thế nên họ muốn *hết sức* chắc chắn rằng xúc xắc của mình càng tiệm cận mức ngẫu nhiên hoàn hảo càng tốt.

[132] Xào bài là một chuyện nữa mà các sòng bạc phải dè chừng. Nếu bài được xào bằng tay, bạn có thể gặp vài rắc rối về tính ngẫu nhiên (chưa kể các nhân viên chia bài than phiền bị hội chứng ống cổ tay). Một nhân viên chia bài xào không đủ kỹ để bộ bài thực sự ngẫu nhiên – vì họ cố chia được nhiều ván hơn nên đâm ra lười xào – có thể bị khai thác bởi người chơi biết rằng một số lá bài có xác suất xuất hiện nối tiếp nhau cao hơn mức trung bình. Và đó là còn chưa kể những nhân viên chia bài thông đồng với người chơi để cố tình làm vậy.

[133] Phần lớn các sòng bạc đã chuyển sang máy xào bài tự động để xử lý những vấn đề này, nhưng bản thân chúng lại có rắc rối riêng; chẳng hạn, cách xào cơ học có khả năng còn kém ngẫu nhiên hơn người xào, nên một tay cờ bạc cẩn trọng có thể dùng camera giấu kín để phân tích chiếc máy và tìm ra những lá bài nào dễ tụ cụm lại với nhau từ một bộ bài mới, từ đó tự tạo lợi thế cho mình. Ngày nay, một số máy xào tự động đời mới nhất không còn xào kiểu lồng mép nữa, mà thực chất là xếp lại bộ bài theo một thuật toán ngẫu nhiên trên máy tính, nhưng như ta sẽ thấy ngay sau đây, ngay cả những thuật toán đó cũng có thể có vấn đề, và những vấn đề đó có thể khiến sòng bạc mất rất nhiều tiền nếu không cẩn thận.

[134] Ý chính ở đây là, ngay cả những sự kiện trong các game vật lý mà ta vẫn nghĩ là “ngẫu nhiên” cũng không phải lúc nào cũng ngẫu nhiên như ta tưởng. Tất nhiên, không hẳn chúng ta có thể *làm* được gì nhiều cho chuyện này, ít nhất là nếu không chịu chi bộn tiền để mua các phụ kiện game chất lượng siêu cao. Bỏ ra một đống tiền mua xúc xắc gia công chính xác bằng máy thì hơi quá đà đối với hầu hết chúng ta – những người chỉ muốn chơi một ván *Catan* giải trí, thế nên với tư cách game thủ, ta đành chấp nhận rằng game của mình không phải lúc nào cũng hoàn toàn ngẫu nhiên và công bằng… nhưng chúng *đủ gần với mức đó*, chúng tác động lên mọi người chơi như nhau, nên ta bỏ qua.

[135] **Số giả ngẫu nhiên**

[136] Máy tính cũng gặp những vấn đề tương tự, bởi như tôi đã nhắc ở phần mở đầu, bên trong máy tính không hề có bất kỳ sự ngẫu nhiên nào. Tất cả chỉ là những số 1 và số 0, điện áp cao và thấp chạy qua dây dẫn hoặc được lưu trữ dưới dạng điện từ trong bộ nhớ hay trên đĩa đâu đó, hoàn toàn mang tính tất định (deterministic). Và trừ khi bạn sẵn sàng sắm một loại phần cứng đặc biệt nào đó để đo một hiện tượng vật lý biến thiên, kiểu như máy đếm Geiger theo dõi hướng phóng xạ phát ra hay thứ gì tương tự — điều mà hầu hết chúng ta đều không làm — thì máy tính của bạn gần như bị kẹt với bài toán là phải dùng một cỗ máy tất định để chơi một trò chơi may rủi phi tất định.

[137] Chúng ta làm điều này nhờ một chút toán học mà tôi sẽ không đi sâu ở đây (bạn có thể tự lên Google tìm các thuật toán số giả ngẫu nhiên nếu quan tâm). Tất cả những gì bạn cần biết là có một số hàm toán học vận hành cực kỳ thất thường, không có quy luật rõ ràng, thế nên bạn chỉ việc lấy một kết quả từ hàm đó và gọi nó là một số ngẫu nhiên.

[138] Làm sao bạn biết nên lấy kết quả *nào* từ hàm đó? Ừ thì, bạn chọn ngẫu nhiên thôi. Đùa đấy; như ta đã nói, bạn không thực sự làm thế được. Thay vào đó, việc bạn làm là phải *bảo cho máy tính biết* cần lấy kết quả nào, rồi nó sẽ bắt đầu từ đó, và lần tiếp theo bạn cần một số ngẫu nhiên, nó sẽ lấy số kế tiếp trong chuỗi, rồi số kế tiếp nữa, cứ thế tiếp diễn. Nhưng vì chúng ta đã chỉ định điểm bắt đầu cho nó, nên thứ này không còn thực sự ngẫu nhiên nữa, dù với một người chơi phổ thông thì trông nó vẫn có vẻ như vậy. Con số bạn bảo máy tính bắt đầu từ đó được gọi là **hạt giống số ngẫu nhiên** (random number seed), và một khi bạn đã cấp cho máy tính một hạt giống, nó cứ thế dùng công thức của mình để lấy lần lượt các số ngẫu nhiên từ đó trở đi. Vậy nên bạn chỉ cần gieo hạt giống một lần thôi. Nhưng… chỗ này quan trọng đây… nếu bạn đưa cho nó cùng một hạt giống, bạn sẽ nhận lại các kết quả giống hệt nhau. Hãy nhớ, nó mang tính tất định mà!

[139] Thông thường chúng ta lách chuyện này bằng cách chọn một hạt giống số ngẫu nhiên mà người chơi khó lòng cố tình tái tạo lại được, chẳng hạn như số mili-giây đã trôi qua kể từ nửa đêm hay thứ gì tương tự. Dù vậy, bạn phải chọn cho khéo. Ví dụ, nếu bạn chọn hạt giống số ngẫu nhiên chỉ là phần lẻ mili-giây của đồng hồ hệ thống (từ 0 đến 999), thì thực chất game của bạn chỉ có 1000 cách “xào bài” thôi, đủ ít để sau nhiều lần chơi lặp lại, người chơi có thể bắt gặp hai ván game giống nhau một cách đáng ngờ. Nếu game của bạn hướng tới lối chơi thi đấu cạnh tranh, một người chơi đủ quyết tâm có thể nghiên cứu game đến mức đoán trước được những số ngẫu nhiên nào sẽ xuất hiện và vào lúc nào, rồi tận dụng điều đó để giành lợi thế bất công. Vì thế ta phải hết sức cẩn thận khi xây dựng các hệ thống này.

[140] **Tính giả ngẫu nhiên trong game trực tuyến: Giữ các máy khách đồng bộ**

[141] Bạn phải đặc biệt cẩn trọng với số ngẫu nhiên trong game trực tuyến, nếu máy của từng người chơi tự sinh ra số ngẫu nhiên của riêng mình. Tôi đã từng làm game ở *hai* công ty thiết kế kiến trúc theo kiểu đó, dù tốt hay xấu. Chuyện có thể xảy ra là thế này: tất nhiên bạn sẽ để một người chơi (hoặc máy chủ) tạo ra một hạt giống số ngẫu nhiên, và hạt giống đó sẽ được dùng chung cho cả hai người chơi trong một trận đối đầu. Sau đó, mỗi khi một trong hai người chơi cần một số ngẫu nhiên, *cả hai máy* đều phải sinh ra con số đó để hạt giống số ngẫu nhiên của họ luôn đồng bộ với nhau. Đôi khi do lỗi phần mềm (bug), một người chơi có thể sinh ra một số ngẫu nhiên mà quên báo cho đối thủ, và thế là bộ sinh số ngẫu nhiên của hai bên bị lệch pha. Trận đấu vẫn tiếp diễn thêm vài lượt cho đến khi đột nhiên, một người chơi thực hiện một hành động cần yếu tố ngẫu nhiên, máy của họ tung ra thành công, máy đối thủ (với một số ngẫu nhiên khác) lại tung ra thất bại, hai máy khách đối chiếu mã kiểm tra (checksum) và báo lỗi vì lúc này trạng thái game của hai bên đã khác nhau, rồi cả hai người chơi đều đinh ninh rằng tên kia đang cố gian lận. Ối. (Một cách tốt hơn cho game PC là đặt toàn bộ logic game trên máy chủ và dùng các máy khách mỏng — thin client; còn với các game kết nối mạng trên máy chơi game cầm tay hoặc điện thoại vốn không có máy chủ mà kết nối trực tiếp, hãy chỉ định thiết bị của một người chơi đứng ra xử lý toàn bộ những việc này rồi phát trạng thái game sang cho những người chơi còn lại.)

[142] **Tính giả ngẫu nhiên trong game chơi đơn: Lưu và tải game**

[143] Bạn cũng phải cẩn trọng với các số giả ngẫu nhiên trong game chơi đơn, bởi chúng tiềm ẩn khả năng bị lợi dụng kẽ hở (exploit). Đây là một bài toán phần lớn vẫn chưa có lời giải trong thiết kế game. Bạn khó mà thắng trọn vẹn ở đây, nhưng ít ra bạn có thể chọn lấy “liều thuốc độc” dễ nuốt nhất cho mình.

[144] *Lưu mọi lúc*

[145] Giả sử bạn có một game cho phép người chơi lưu game ở bất cứ đâu, bất cứ lúc nào. Nhiều game làm vậy vì nó tiện lợi cho người chơi. Tuy nhiên, chẳng có gì ngăn được người chơi lưu lại ngay trước khi phải thực hiện một lần tung ngẫu nhiên quan trọng — chẳng hạn một tình huống mà họ rất khó thành công nhưng phần thưởng lại cực lớn nếu trúng — rồi cứ tải lại bản lưu cho đến khi thành công mới thôi. Nếu bạn tạo lại hạt giống số ngẫu nhiên mỗi lần họ tải bản lưu, sớm muộn gì họ *cũng sẽ* thành công, và lúc đó họ không thực sự đang chơi tựa game mà bạn thiết kế nữa… nhưng mặt khác, họ chỉ đang dùng chính các hệ thống bạn thiết kế, nên cũng không hẳn là họ *gian lận*. Những xác suất được bạn cân bằng kỹ lưỡng bỗng chốc trở nên mất cân bằng khi người chơi cứ có thể tung lại mãi cho đến khi thắng.

[146] *Lưu mọi lúc, lưu kèm hạt giống*

[147] Được rồi, thế là bạn bảo, hãy sửa chuyện này: nếu ta lưu cả hạt giống số ngẫu nhiên vào tệp lưu game thì sao? Khi đó, nếu bạn thử lưu rồi tải lại, lần nào bạn cũng sẽ nhận được y hệt một kết quả! Thứ nhất, cách đó không loại bỏ được vấn đề mà chỉ làm nó khó hơn một chút thôi; người chơi chỉ cần tìm một hành động ngẫu nhiên khác để làm, kiểu như uống một lọ thuốc hồi lượng HP ngẫu nhiên, hoặc chọn các hành động chiến đấu theo một thứ tự khác hay gì đó, rồi cứ thử đi thử lại cho đến khi tìm ra tổ hợp hành động mang lại kết quả như ý. Thứ hai, lúc này bạn lại vừa đẻ ra một vấn đề mới: sau khi người chơi lưu game, họ biết *chính xác* AI kẻ địch sẽ làm gì *trong từng lượt*, bởi một khi bắt đầu với cùng một hạt giống số ngẫu nhiên thì game giờ đã trở nên hoàn toàn tất định! Đôi khi việc biết trước chính xác kẻ địch sẽ hành động thế nào còn lợi hại hơn cả việc được tung lại vô hạn lần nữa.

[148] *Điểm lưu game*

[149] Thế là bạn lại bảo, thôi được, hãy giới hạn nơi người chơi được phép lưu, để họ phải chơi qua một đoạn không hề ngắn giữa các lần lưu. Giờ thì *về mặt lý thuyết* họ vẫn có thể khai thác kẽ hở của hệ thống lưu game, nhưng trên thực tế họ phải chơi lại quá nhiều nên không thể tối ưu đến từng hành động nhỏ nhất được. Và rồi ta lại đụng phải vấn đề với nhóm người chơi đối lập: trong khi cơ chế này dập tắt được nạn gian lận, thì những người chơi trung thực giờ lại phàn nàn rằng hệ thống lưu game của bạn không cho phép họ đứng dậy rời đi khi muốn, rằng game đang bắt họ làm con tin giữa các điểm lưu.

[150] *Lưu nhanh (Quicksave)*

[151] Có thể bạn nghĩ đến việc thử một hệ thống lưu game cho phép người chơi lưu bất cứ lúc nào, nhưng sẽ *xóa bản lưu* ngay khi họ tải lại để chơi tiếp, nhờ vậy họ không thể giở trò lưu/tải cũ nữa. Cách này có vẻ ổn… cho đến khi mất điện đúng lúc một người chơi trung thực vừa chạm mặt trùm cuối, và giờ họ phải chơi lại toàn bộ game từ con số không. Rồi họ thuê sát thủ tới xử bạn trong lúc ngủ vì bạn đáng đời, đồ nhà thiết kế độc ác, *cực kỳ độc ác*.

[152] *Lưu mọi lúc, giới hạn số lần*

[153] Bạn cho người chơi khả năng lưu ở bất cứ đâu, nhưng giới hạn tổng *số lần* lưu. Chẳng hạn, bản *Tomb Raider* gốc đã làm như vậy. Cách này vẫn cho phép khai thác kẽ hở *đôi chút*, nhưng ít nhất là không thể làm vậy với *từng cú tung xúc xắc một*. Đây có phải là một sự thỏa hiệp tốt không?

[154] À, nhân tiện thì tôi hy vọng bạn đã phát cho người chơi một tấm bản đồ, nói rõ cho họ biết trung bình họ có thể lưu cách nhau bao xa, và vẽ mấy cái MŨI TÊN TO ĐÙNG trên bản đồ chỉ vào những nơi sắp có trận đánh lớn, để người chơi không phải chơi lại những mảng bản đồ dài dằng dặc chỉ vì không biết trước đâu là chỗ tốt nhất để lưu. Và rồi người chơi của bạn sẽ lại kêu ca rằng game quá dễ vì nó tiết lộ hết sạch thông tin về chỗ nào có thử thách.

[155] *Chọn lấy liều thuốc độc của bạn*

[156] Như tôi đã nói, tìm ra một hệ thống lưu game hoàn hảo là một trong những bài toán chung vẫn chưa có lời giải trong thiết kế game, kể cả khi chỉ xét dưới góc độ hệ thống nào mang lại cảm giác vui vẻ và dễ chịu nhất cho người chơi — mà đó mới chỉ là với các game tất định thôi đấy! Khi bạn thêm số giả ngẫu nhiên vào, bạn có thể thấy bài toán trở nên gai góc hơn nhiều, nên đây là điều bạn cần suy nghĩ với tư cách nhà thiết kế ngay khi thiết kế hệ thống lưu/tải game… bởi nếu bạn không làm, chuyện đó sẽ bị đẩy cho một *lập trình viên* nào đó tự giải quyết, trời phù hộ cho bạn, và nhiều khả năng nó sẽ được làm dựa trên cách nào dễ viết mã nhất chứ không phải cách nào tốt nhất cho game hay cho người chơi.

[157] **Khi số giả ngẫu nhiên thất bại**

[158] Ngay cả khi bạn chọn được một hạt giống số ngẫu nhiên tốt, và ngay cả khi bạn bỏ qua các kẽ hở bị người chơi khai thác cũng như lỗi phần mềm, sự ngẫu nhiên vẫn có thể trục trặc theo những cách khác nếu bạn chọn thuật toán kém. Ví dụ, giả sử bạn có một bộ bài và muốn xào nó. Đây là một thuật toán ngây thơ mà hầu hết các lập trình viên game mới vào nghề đều từng nghĩ ra ít nhất một lần:

1.  [159] Bắt đầu với một bộ bài chưa xào.
2.  [160] Sinh một số giả ngẫu nhiên tương ứng với một lá bài trong bộ bài (vậy nếu bộ bài có 52 lá, hãy sinh một số nguyên từ 1 đến 52… hoặc từ 0 đến 51, tùy vào ngôn ngữ lập trình bạn đang dùng). Gọi số này là A.
3.  [161] Sinh một số giả ngẫu nhiên thứ hai theo cách tương tự. Gọi số này là B.
4.  [162] Đổi chỗ hai lá bài ở vị trí A và B trong bộ bài.
5.  [163] Lặp lại các bước 2-4 thật nhiều, thật nhiều lần.

[164] Vấn đề ở đây, trước hết là nó tốn thời gian lâu phát bực mới đạt được thứ gì đó na ná một lần xào bài ngẫu nhiên. Thứ hai, vì vị trí các lá bài lúc đầu là cố định, và bạn cứ đổi chỗ từng cặp ngẫu nhiên một, nên *dù bạn có lặp lại bao nhiêu lần đi nữa*, luôn có một xác suất *nhỉnh hơn một chút* rằng mỗi lá bài sẽ nằm ở đúng vị trí ban đầu của nó so với bất kỳ vị trí nào khác. Hãy nghĩ thế này: nếu một lá bài từng được đổi chỗ, nó sẽ chuyển sang một vị trí ngẫu nhiên, nên mọi vị trí đều có khả năng xảy ra ngang nhau đối với bất kỳ lá bài nào đã được đổi chỗ ít nhất một lần. Đổi chỗ nhiều lần cũng chẳng tạo ra khác biệt; bạn chỉ đang đi từ một chỗ ngẫu nhiên này sang một chỗ ngẫu nhiên khác, nên cuối cùng khả năng nằm ở bất kỳ vị trí nào vẫn ngang nhau. Vậy nên, làm nền tảng thì *bất kỳ lá bài nào được đổi chỗ* đều có khả năng kết thúc ở bất cứ đâu với tần suất ngang nhau (điều này tốt). Tuy nhiên, luôn có một xác suất *khác không* rằng một lá bài sẽ *không* hề bị đổi chỗ, và trong trường hợp đó nó sẽ ở nguyên vị trí ban đầu, khiến khả năng nó nằm yên chỗ cũ tăng thêm đúng bấy nhiêu. Bạn thực hiện đổi chỗ càng nhiều lần thì xác suất một lá bài giữ nguyên vị trí ban đầu càng giảm, nhưng dù có đổi chỗ nhiều đến đâu, bạn cũng không bao giờ kéo xác suất đó về đúng bằng không được. Trớ trêu thay, điều này có nghĩa là kết quả xào bài có khả năng xảy ra *cao nhất* từ thuật toán này lại chính là tất cả các lá bài đều nằm y nguyên ở vị trí ban đầu của chúng!

[165] Thế nên bạn có thể thấy, ngay cả khi các số giả ngẫu nhiên được sinh ra cho lần xào bài này là ngẫu nhiên hoàn hảo (hoặc đủ gần mức đó), thì bản thân phép xào bài vẫn không hề ngẫu nhiên.

[166] **Các số giả ngẫu nhiên của bạn đã đủ “giả ngẫu nhiên” chưa?**

[167] Tất nhiên cũng có câu hỏi là liệu *bản thân* hàm sinh số giả ngẫu nhiên của bạn có thực sự tạo ra các con số khá ngẫu nhiên hay không, hay thực chất có một số con số dễ hoặc khó xuất hiện hơn những số khác, do lỗi làm tròn hay đơn giản là do thuật toán kém. Một bài kiểm tra đơn giản cho chuyện này là dùng bộ sinh số của bạn để tạo ra vài nghìn cặp tọa độ ngẫu nhiên trên một đồ thị 2D, rồi vẽ đồ thị đó ra xem có quy luật nào dễ nhận thấy không (chẳng hạn các con số hiện lên theo dạng mạng lưới, hoặc xuất hiện những cụm kết quả hay khoảng trống rõ rệt). Tất nhiên bạn vẫn có thể thấy *đôi chút* tụ cụm, bởi như ta đã học, số ngẫu nhiên vốn vận hành như vậy. Nhưng nếu lặp lại thí nghiệm vài lần, bạn phải thấy các cụm đó nằm ở những vùng khác nhau. Đây là một cách dùng mô phỏng Monte Carlo (Monte Carlo simulation) để kiểm tra nhanh bằng mắt xem các số giả ngẫu nhiên của bạn có thực sự ngẫu nhiên hay không. (Cũng có những cách toán học hơn để tính mức độ ngẫu nhiên chính xác của bộ sinh số, nhưng cách đó đòi hỏi toán học thực thụ; còn đây là một phép thử “đủ dùng”, nhanh gọn và dễ làm hơn cho mục đích thiết kế game.)

[168] Phần lớn thời gian thì chuyện này sẽ không thành vấn đề. Hầu hết các ngôn ngữ lập trình và thư viện làm game đều có sẵn các hàm sinh số giả ngẫu nhiên tích hợp, tất cả chúng đều dùng những thuật toán đã được kiểm chứng là hoạt động tốt, và đó là thứ đa số lập trình viên sử dụng. Nhưng nếu lập trình viên của bạn, vì lý do nào đó, cảm thấy cần tự viết một hàm sinh số giả ngẫu nhiên *tùy chỉnh*, thì đây chính là thứ bạn sẽ muốn kiểm tra thật kỹ!

[169] **Bài tập về nhà**

[170] Trong những tuần trước, tôi đã giao cho bạn một việc bạn có thể làm *ngay lập tức* để cải thiện sự cân bằng của tựa game bạn đang phát triển, kèm theo một bài tập có thể làm sau để thực hành. Tuần này tôi sẽ đảo ngược thứ tự đó. Hãy thực hành trước, *rồi* mới áp dụng vào dự án của bạn sau khi đã quen với ý tưởng này.

[171] Cho phần “bài tập về nhà” tuần này, tôi sẽ điểm qua hai thuật toán xào bài. Tôi từng thấy biến thể của cả hai thuật toán này được dùng trong mã nguồn thực tế của những tựa game đã phát hành (tôi sẽ không nêu tên game để bảo vệ người vô tội). Trong cả hai trường hợp, chúng tôi đều thấy cộng đồng người chơi phàn nàn triền miên rằng bộ xào bài bị lỗi, và có những “điểm nóng” nhất định mà nếu bạn đặt một lá bài vào vị trí đó trong bộ bài, nó sẽ dễ bị xào lên đầu và xuất hiện trên tay khởi đầu của bạn hơn. Điều tôi muốn bạn làm là suy nghĩ thật logic về cả hai thuật toán này, rồi tìm xem chúng có hoạt động đúng không. Tôi gợi ý cho bạn nhé: một cái hoạt động đúng và một cái thì không. Tôi sẽ đưa hẳn mã nguồn cho bạn, nhưng tôi cũng sẽ giải thích cả hai thuật toán phòng trường hợp bạn không biết lập trình. Hãy nhớ rằng bài này *trông có vẻ* như một bài toán lập trình, nhưng thực chất nó là một *phép tính xác suất*: có bao nhiêu cách để đếm các kiểu xào khác nhau mà một thuật toán xào bài có thể thực hiện, và liệu các cách đó có phân bổ đồng đều tương ứng với các hoán vị khác nhau của các lá bài trong bộ bài không?

[172] *Thuật toán \#1*

[173] Thuật toán đầu tiên trông như sau:

1.  [174] Bắt đầu với một bộ bài chưa xào.
2.  [175] Chọn một lá bài ngẫu nhiên trong tất cả các lá bài hiện có (vậy nếu bộ bài có 60 lá, hãy chọn một số giả ngẫu nhiên từ 1 đến 60). Lấy lá bài ở vị trí đó và đổi chỗ với lá bài \#60. Về cơ bản, điều này có nghĩa là chọn ngẫu nhiên một lá bài để đặt xuống đáy bộ bài “đã xào”, rồi khóa cố định nó ở đó.
3.  [176] Bây giờ, lấy một lá bài ngẫu nhiên trong số các lá *còn lại* (từ 1 đến 59), và đổi chỗ lá bài đó với vị trí \#59, đặt nó lên ngay trên lá trước đó.
4.  [177] Sau đó lấy thêm một lá bài ngẫu nhiên nữa trong số các lá còn lại (từ 1 đến 58), đổi chỗ với vị trí \#58, và cứ thế tiếp tục.
5.  [178] Cứ lặp lại như vậy cho đến khi cuối cùng bạn về tới vị trí \#1, lá này tự đổi chỗ với chính nó (tức là chẳng làm gì cả), và thế là xong.

[179] Cách này rõ ràng khác với cách con người thường xào bài, nhưng hãy nhớ rằng, mục đích ở đây không phải là mô phỏng cách xào bài của con người; mà là tạo ra một lần xào *ngẫu nhiên*, nghĩa là một thứ tự sắp xếp ngẫu nhiên của các lá bài.

[180] *Thuật toán \#2*

[181] Thuật toán thứ hai cũng tương tự, nhưng có hai thay đổi nhỏ.

1.  [182] Bắt đầu với một bộ bài chưa xào.
2.  [183] Chọn một lá bài ngẫu nhiên trong tất cả các lá bài hiện có (trong bộ bài 60 lá, nghĩa là một lá từ 1 đến 60). Đổi chỗ với vị trí \#60, đặt nó xuống đáy bộ bài.
3.  [184] Chọn một lá bài ngẫu nhiên trong tất cả các lá bài hiện có, *bao gồm cả* những lá đã được chọn trước đó (vậy là chọn một lá ngẫu nhiên khác từ 1 đến 60). Đổi chỗ với vị trí \#59.
4.  [185] Chọn một lá bài ngẫu nhiên khác từ 1 đến 60, và đổi chỗ với vị trí \#58.
5.  [186] Cứ lặp lại như vậy cho đến khi cuối cùng bạn chọn một số ngẫu nhiên từ 1 đến 60, đổi chỗ lá bài đó với vị trí \#1, và thế là xong.
6.  [187] À phải rồi – còn một điều cuối cùng. Lặp lại toàn bộ quy trình này (các bước 2-5) năm mươi lần. Làm vậy sẽ khiến nó ngẫu nhiên hơn.

[188] *Gợi ý*

[189] Bạn nên tiếp cận bài này ra sao khi số cách xào khác nhau của một bộ bài 60 lá quá nhiều không đếm xuể? Câu trả lời là hãy bắt đầu đơn giản hơn nhiều. Hãy giả sử một bộ bài chỉ có *ba* lá (giả sử các lá này đều khác nhau; cứ gọi chúng là A, B và C nếu bạn muốn).

[190] Trước hết, hãy tìm xem có bao nhiêu cách sắp xếp một bộ bài 3 lá. Có những mẹo toán học để làm việc này mà ta chưa bàn tới, nhưng bạn hoàn toàn có thể tự làm chỉ bằng cách thử và liệt kê dần.

[191] Tiếp theo, hãy xem xét cả hai thuật toán và tìm xem mỗi thuật toán có bao nhiêu cách khác nhau để tạo ra một kết quả xào bài. Trong trường hợp đầu tiên, bạn chọn từ 3 lá, rồi chọn từ 2 lá, rồi chọn từ 1 lá. Trong trường hợp thứ hai, bạn chọn từ 3 lá, rồi chọn từ 3 lá, rồi lại chọn từ 3 lá. Hãy đối chiếu danh sách các thứ tự *thực sự* có thể có của bộ bài — tức là tất cả những kiểu sắp xếp riêng biệt mà bộ bài có thể được xào ra… rồi so sánh với tất cả những cách khác nhau mà hai thuật toán này thực hiện việc xào bài. Bạn sẽ thấy một thuật toán tạo ra phép xào ngẫu nhiên (chà, dù sao cũng ngẫu nhiên ngang với bộ sinh số giả ngẫu nhiên của bạn), còn thuật toán kia thực chất lại thiên vị một số kết quả xào bài hơn những kết quả khác. Và nếu nó vận hành như vậy với bộ bài 3 lá, cứ coi như nó cũng ngẫu nhiên (hoặc không ngẫu nhiên) tương tự với các bộ bài lớn hơn. Nếu bạn muốn giải toán với bộ bài lớn hơn thì cứ tự nhiên, nhưng bạn không cần thiết phải làm thế đâu.

[192] **Nếu hiện tại bạn đang làm một tựa game…**

[193] *Game điện tử*

[194] Sau khi làm xong bài trên, nếu bạn đang làm một game có liên quan đến máy tính, hãy xem lại các số giả ngẫu nhiên và cách chương trình của bạn sử dụng chúng. Cụ thể là nếu bạn dùng một chuỗi số giả ngẫu nhiên để làm việc gì đó như xào bài, hãy đảm bảo bạn đang làm theo cách thực sự ngẫu nhiên; và nếu bạn đang dùng một cách phi tiêu chuẩn để sinh số giả ngẫu nhiên, hãy kiểm tra bằng cách vẽ đồ thị một loạt cặp tọa độ ngẫu nhiên để dò xem có quy luật không mong muốn nào không. Cuối cùng, hãy xem xét cách hạt giống số ngẫu nhiên của bạn được lưu trữ trong trạng thái game: nếu đó là game nhiều người chơi, nó được lưu riêng lẻ trên từng máy khách hay trên một máy chủ duy nhất? Nếu đó là game chơi đơn, hệ thống lưu game của bạn có vận hành theo kiểu cho phép người chơi lưu lại, thử một cú tung ngẫu nhiên rủi ro cao, rồi cứ tải lại bản lưu mãi cho đến khi thành công không?

[195] *Mọi tựa game, điện tử lẫn phi điện tử*

[196] Một việc nữa cần làm, dù bạn đang thiết kế board game hay game điện tử, là hãy xem xét các cơ chế ngẫu nhiên trong game của bạn (nếu có) và tự đặt cho mình vài câu hỏi:

- [197] Game bị chi phối nhiều hơn bởi kỹ năng hay may mắn, hay là sự pha trộn đồng đều giữa cả hai?
- [198] Mức độ kỹ năng và may mắn trong game có phù hợp với đối tượng người chơi mục tiêu không, hay game nên nghiêng thêm một chút về bên này hoặc bên kia?
- [199] Người chơi của bạn có khả năng gặp phải những ngụy biện xác suất nào khi chơi? Bạn có thể thiết kế game khác đi để thay đổi cảm nhận của người chơi về mức độ công bằng và ngẫu nhiên của game không? Và bạn có nên làm vậy không?
