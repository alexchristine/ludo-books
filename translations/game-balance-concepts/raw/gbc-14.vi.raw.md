=== FILE gbc-14 ===

<<<LEVEL 05>>>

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
