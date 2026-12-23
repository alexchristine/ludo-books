=== FILE gbc-11 ===

<<<LEVEL 04 (tiếp)>>>

[59] **Khi bạn muốn tìm xác suất cho nhiều tiêu chí thành công không chồng lấn nhau trong cùng một phép thử, hãy cộng chúng lại với nhau.** Ví dụ, xác suất tung ra 4, 5 hoặc 6 trên 1d6 bằng xác suất tung ra 4 *cộng* xác suất tung ra 5 *cộng* xác suất tung ra 6. Một cách nghĩ khác: khi bạn dùng từ “hoặc” trong bài toán xác suất (như “xác suất để bạn nhận được kết quả này *hoặc* một kết quả khác từ cùng một sự kiện ngẫu nhiên là bao nhiêu?”), hãy tính từng xác suất riêng lẻ rồi cộng chúng lại với nhau.

[60] Một đặc điểm quan trọng ở đây là nếu bạn cộng *tất cả các kết quả có thể xảy ra* của một game lại, tổng xác suất phải bằng đúng 100%. Nếu không, nghĩa là bạn đã tính sai, nên đây là một cách kiểm tra thực tế rất tốt để đảm bảo bạn không bỏ sót gì. Ví dụ, nếu bạn phân tích xác suất có được tất cả các tay bài trong *Poker*, khi cộng hết lại bạn phải được đúng 100% (hoặc ít nhất rất sát – nếu dùng máy tính bỏ túi thì có thể bị sai số làm tròn rất nhỏ, nhưng nếu tính con số chính xác bằng tay thì phải ra đúng tuyệt đối). Nếu không ra đúng, điều đó nghĩa là có lẽ bạn đã bỏ sót vài tay bài nào đó, hoặc tính nhầm xác suất của một số tay bài, nên bạn cần quay lại kiểm tra các con số của mình.

[61] *Xác suất không đồng đều*

[62] Từ đầu đến giờ, ta luôn giả định rằng mọi mặt trên viên xúc xắc đều xuất hiện với tần suất như nhau, bởi xúc xắc vốn được tạo ra để hoạt động như vậy. Nhưng đôi khi bạn sẽ gặp tình huống mà các kết quả khác nhau lại có khả năng xuất hiện *khác nhau*. Ví dụ, có một cái vòng quay trong một bản mở rộng của trò chơi bài *Nuclear War* dùng để điều chỉnh kết quả của một vụ phóng tên lửa: hầu hết thời gian nó chỉ gây sát thương bình thường cộng hoặc trừ đi vài điểm, nhưng thỉnh thoảng nó gây sát thương gấp đôi hoặc gấp ba, hoặc nổ tung ngay trên bệ phóng làm bạn tự chịu sát thương, vân vân. Không giống vòng quay trong *Chutes & Ladders* hay *A Game of Life*, vòng quay của *Nuclear War* có các kết quả không đồng xác suất. Một số kết quả chiếm những ô rất rộng nên vòng quay dễ dừng vào đó và xảy ra thường xuyên hơn, trong khi những kết quả khác chỉ là những khe nhỏ xíu mà hiếm lắm bạn mới quay trúng.

[63] Nhìn thoáng qua thì chuyện này hơi giống viên xúc xắc 1, 1, 1, 2, 2, 3 mà ta đã nói lúc trước – thứ hoạt động na ná một viên 1d3 có trọng số – nên tất cả những gì ta cần làm là chia đều tất cả các phần này ra, tìm đơn vị nhỏ nhất mà mọi phần đều là bội số của nó, rồi biến nó thành một lần tung d522 (hoặc đại loại thế) với nhiều mặt xúc xắc hiển thị cùng một nội dung cho những kết quả phổ biến hơn. Đó đúng là một cách, và về mặt kỹ thuật thì nó hiệu quả, nhưng có một cách dễ hơn.

[64] Hãy quay lại với lần tung một viên d6 chuẩn ban đầu của ta. Với một viên xúc xắc bình thường, ta nói rằng cứ cộng tất cả các mặt lại rồi chia cho số mặt, nhưng ta *thực sự* đang làm gì ở đó? Ta có thể diễn đạt theo một cách khác. Với viên xúc xắc 6 mặt, mỗi mặt có *đúng* 1/6 cơ hội được tung ra. Vì vậy, ta nhân *kết quả* của từng mặt với *xác suất* của kết quả đó (trong trường hợp này là 1/6 cho mỗi mặt), rồi cộng tất cả lại với nhau. Làm như vậy, ta có (1\*1/6) + (2\*1/6) + (3\*1/6) + (4\*1/6) + (5\*1/6) + (6\*1/6), cho ra cùng một kết quả (3.5) như ta đã tính trước đó. Và thực ra, đó chính là điều ta vẫn luôn làm từ đầu đến giờ: nhân từng kết quả với xác suất của kết quả đó.

[65] Ta có áp dụng cách này cho vòng quay của *Nuclear War* được không? Chắc chắn là được. Và điều này sẽ cho ta kết quả trung bình khi cộng tất cả lại. Tất cả những gì ta cần làm là tìm ra xác suất của từng ô quay, rồi nhân với kết quả tương ứng.

[66] *Một ví dụ khác*

[67] Kỹ thuật tính giá trị kỳ vọng bằng cách nhân từng kết quả với xác suất riêng của nó cũng áp dụng được nếu các kết quả có xác suất ngang nhau nhưng mang trọng số khác nhau, chẳng hạn như khi bạn tung xúc xắc nhưng một số kết quả lại giúp bạn thắng nhiều tiền hơn những kết quả khác. Ví dụ, đây là một trò chơi bạn có thể bắt gặp ở vài sòng bạc: bạn đặt cược và tung 2d6. Nếu tung ra ba số thấp nhất (2, 3 hoặc 4) hoặc bốn số cao nhất (9, 10, 11 hoặc 12), bạn thắng số tiền bằng tiền cược của mình. Hai đầu cực trị có luật đặc biệt: nếu tung ra 2 hoặc 12, bạn thắng *gấp đôi* tiền cược. Nếu tung ra bất cứ số nào khác (5, 6, 7 hoặc 8), bạn mất tiền cược. Đây là một trò chơi khá đơn giản. Nhưng cơ hội thắng là bao nhiêu?

[68] Ta có thể bắt đầu bằng cách tính xem bạn thắng bao nhiêu lần:

- [69] Tổng cộng có 36 cách tung 2d6. Bao nhiêu trong số đó là các lần tung thắng?
- [70] Có 1 cách để tung ra hai, và 1 cách để tung ra mười hai.
- [71] Có 2 cách để tung ra ba và mười một.
- [72] Có 3 cách để tung ra bốn, và thêm 3 cách nữa để tung ra mười.
- [73] Có 4 cách để tung ra chín.
- [74] Cộng tất cả lại, có 16 lần tung thắng trên tổng số 36.

[75] Vậy trong điều kiện bình thường, bạn thắng 16 lần trên 36… thấp hơn 50% một chút.

[76] Ồ, nhưng trong hai lần ở đó, bạn thắng gấp đôi số tiền, nên coi như thắng hai lần! Vậy nếu bạn chơi trò này 36 lần với mức cược $1 mỗi lần, và mỗi kết quả có thể đều xuất hiện đúng một lần, tổng cộng bạn sẽ thắng được $18 (thực tế bạn thắng 16 lần, nhưng hai lần trong số đó được tính như hai lần thắng). Vì bạn chơi 36 lần và thắng $18, điều đó có nghĩa thực chất đây là tỷ lệ thắng thua ngang nhau chăng?

[77] Khoan vội mừng. Nếu bạn đếm số lần thua, có đến 20 cách để thua chứ không phải 18. Vì thế, nếu bạn chơi 36 lần với giá $1 mỗi lần, bạn sẽ thắng tổng cộng $18 từ những lần thắng… nhưng bạn sẽ mất $20 từ hai mươi lần thua! Kết quả là bạn vẫn lỗ nhẹ: trung bình bạn lỗ ròng $2 sau mỗi 36 lượt chơi (bạn cũng có thể nói trung bình mỗi lượt chơi bạn lỗ 1/18 đô la). Bạn thấy chỉ cần sơ sẩy một bước thôi là rất dễ tính sai xác suất ở đây rồi đấy!

[78] *Hoán vị*

[79] Cho đến giờ, tất cả các lần tung xúc xắc của ta đều giả định rằng thứ tự không quan trọng. Tung ra 2+4 cũng giống như tung ra 4+2. Trong hầu hết các trường hợp, ta chỉ đếm thủ công số cách khác nhau để làm một việc gì đó, nhưng đôi khi cách đó không khả thi và ta cần một công thức toán học.

[80] Đây là một bài toán ví dụ từ một trò chơi xúc xắc tên là *Farkle*. Bạn bắt đầu mỗi vòng bằng cách tung 6d6. Nếu đủ may mắn tung ra đủ mỗi mặt một số, 1-2-3-4-5-6 (một “sảnh” – straight), bạn sẽ nhận được điểm thưởng cực lớn. Xác suất để chuyện đó xảy ra là bao nhiêu? Có rất nhiều cách khác nhau để ra mỗi mặt một số!

[81] Câu trả lời nằm ở cách nhìn sau: một trong các viên xúc xắc (và chỉ một viên) phải hiện số 1. Có bao nhiêu cách làm điều đó? Sáu – có 6 viên xúc xắc, và viên nào trong số đó cũng có thể hiện số 1. Chọn viên đó và để sang một bên. Tiếp theo, một trong các viên còn lại phải hiện số 2. Có năm cách để làm điều đó. Chọn nó và để sang một bên. Tiếp tục theo mạch này, bốn viên còn lại có thể hiện số 3, ba viên trong số còn lại sau đó có thể hiện số 4, hai viên trong số còn lại sau đó có thể hiện số 5, và cuối cùng bạn chỉ còn lại đúng một viên bắt buộc phải hiện số 6 (không có lựa chọn nào ở viên cuối này). Để tính số cách tung ra một sảnh, ta nhân tất cả các lựa chọn riêng lẻ, độc lập này lại: 6x5x4x3x2x1 = 720 – nghe có vẻ rất nhiều cách để tung ra sảnh đấy.

[82] Để ra xác suất tung được sảnh, ta phải chia 720 cho tổng số cách tung 6d6. Có bao nhiêu cách tung tất cả? Mỗi viên xúc xắc có thể hiện 6 mặt, nên ta nhân 6x6x6x6x6x6 = 46656 (một con số lớn hơn nhiều!). Lấy 720/46656 cho ta xác suất khoảng 1.5%. Nếu bạn đang thiết kế trò chơi này, biết được điều đó rất hữu ích để thiết kế hệ thống tính điểm cho phù hợp. Ta có thể thấy tại sao *Farkle* lại cho điểm thưởng cao ngất ngưởng khi tung ra sảnh; chuyện đó hiếm lắm mới xảy ra!

[83] Kết quả này còn thú vị vì một lý do khác nữa. Nó cho thấy trong ngắn hạn, ta hiếm khi nào tung ra *đúng y* theo xác suất đến mức nào. Đúng là nếu tung vài nghìn viên xúc xắc, ta sẽ thấy số lần xuất hiện của cả sáu con số gần như ngang nhau. Nhưng nếu chỉ tung sáu viên xúc xắc, ta *gần như không bao giờ* tung ra *đúng* mỗi mặt một số! Từ đây ta lại thấy thêm một lý do nữa giải thích tại sao việc kỳ vọng xúc xắc sẽ ra mặt chưa xuất hiện “vì lâu rồi ta chưa tung ra số 6 nên sắp đến lượt rồi” chỉ là trò ảo tưởng.

[84] **Này ông bạn, bộ sinh số ngẫu nhiên của ông hỏng rồi…**

[85] Điều này dẫn ta đến một hiểu lầm phổ biến về xác suất: giả định rằng mọi thứ được chia đều *trong ngắn hạn*, nhưng sự thật không phải vậy. Trong một chuỗi nhỏ các lần tung xúc xắc, ta vốn dĩ phải kỳ vọng sẽ có sự không đồng đều.

[86] Nếu bạn từng làm việc cho một game trực tuyến có dùng một dạng bộ sinh số ngẫu nhiên nào đó, hẳn bạn đã từng nghe câu chuyện này: một người chơi viết thư cho bộ phận hỗ trợ kỹ thuật để báo rằng bộ sinh số ngẫu nhiên của bạn rõ ràng bị hỏng và chẳng ngẫu nhiên chút nào, và họ biết điều này vì họ vừa hạ 4 con quái liên tiếp và nhặt được đúng 4 món đồ rơi y hệt nhau, mà tỷ lệ rơi món đó chỉ có 10%, nên chuyện này *gần như không bao giờ được xảy ra*, suy ra *rõ ràng* bộ tung xúc xắc của bạn bị lỗi rồi.

[87] Bạn bấm máy tính thử. 1/10 \* 1/10 \* 1/10 \* 1/10 là 1 trên 10,000, quả thật rất hiếm. Đó là điều người chơi đang muốn nói với bạn. Vậy có vấn đề thật không?

[88] Còn tùy. Máy chủ của bạn có bao nhiêu người chơi? Giả sử game của bạn tương đối phổ biến, với 100,000 người chơi mỗi ngày. Bao nhiêu người trong số đó hạ bốn con quái liên tiếp? Có khi tất cả bọn họ, thậm chí nhiều lần mỗi ngày, nhưng cứ ước tính dè dặt rằng một nửa trong số họ chỉ lên đó buôn bán ở nhà đấu giá hay tán gẫu trên mấy máy chủ RP hay làm gì đó khác, nên chỉ một nửa thực sự đi săn quái. Vậy xác suất để chuyện này xảy ra với *ai đó* là bao nhiêu? Ở quy mô như thế, bạn hoàn toàn có thể kỳ vọng nó xảy ra ít nhất vài lần mỗi ngày!

[89] Nhân tiện, đây cũng là lý do tại sao cứ vài tuần lại thấy ít nhất có *ai đó* trúng xổ số, dù cái người đó *chẳng bao giờ* là bạn hay bất kỳ ai bạn quen. Nếu mỗi tuần có đủ nhiều người mua vé, khả năng cao sẽ có ít nhất *một* kẻ may mắn đến phát ghét ở đâu đó… còn nếu *bạn* chơi xổ số, cơ hội trúng của bạn còn thấp hơn cả cơ hội được tuyển vào Infinity Ward.

[90] **Bài tây và Tính phụ thuộc**

[91] Sau khi đã nói về các sự kiện độc lập như tung xúc xắc, ta đã có trong tay rất nhiều công cụ mạnh mẽ để phân tích tính ngẫu nhiên của nhiều game. Mọi thứ trở nên phức tạp hơn một chút khi ta chuyển sang rút bài từ một bộ bài, vì mỗi lá bài bạn rút ra đều ảnh hưởng đến những gì còn lại trong bộ bài. Nếu bạn có một bộ bài tây chuẩn 52 lá và rút được, giả sử, lá 10 Cơ, rồi bạn muốn biết xác suất lá tiếp theo cũng là chất Cơ, tỷ lệ lúc này đã thay đổi vì bạn đã rút bớt một lá Cơ khỏi bộ bài rồi. Mỗi lá bài bạn lấy ra đều làm thay đổi xác suất của lá bài kế tiếp. Vì mỗi lượt rút bài chịu ảnh hưởng bởi các lượt rút trước đó, ta gọi đây là xác suất *phụ thuộc* (dependent).

[92] Lưu ý rằng khi tôi nói “bài” ở đây, tôi đang ám chỉ *bất kỳ* cơ chế game nào mà bạn có một tập hợp vật thể và rút ra một cái mà không bỏ lại vào chỗ cũ, nên trong trường hợp này “bộ bài” về mặt cơ chế cũng tương đương với một túi đựng các miếng gạch nơi bạn rút một miếng mà không bỏ lại, hay một chiếc bình đựng các quả bóng màu để bạn rút ra (thực ra tôi chưa bao giờ thấy game nào bắt rút bóng từ một cái bình cả, nhưng chẳng hiểu sao mấy vị giáo sư xác suất lại có vẻ mê món đó lắm).

[93] *Các tính chất của Tính phụ thuộc*

[94] Để nói cho thật rõ, với bài tây tôi đang giả định rằng bạn rút bài, xem nó, và bỏ nó ra khỏi bộ bài. Mỗi yếu tố này đều là một tính chất quan trọng.

[95] Nếu tôi có một bộ bài gồm, giả sử, sáu lá đánh số từ 1 đến 6, rồi tôi xào bài, rút một lá, sau đó lại xào chung cả sáu lá trước mỗi lần rút kế tiếp, thì điều đó tương đương với tung một viên d6; không có kết quả nào ảnh hưởng đến những lần sau. Chỉ khi tôi rút bài và không bỏ lại thì việc rút trúng lá 1 ở lượt đầu mới khiến khả năng rút trúng lá 6 ở lượt sau cao hơn (và nó sẽ càng lúc càng cao hơn cho đến khi tôi rút được nó, hoặc cho đến khi tôi xào lại bộ bài).

[96] Việc ta *xem* các lá bài cũng rất quan trọng. Nếu tôi rút một lá từ bộ bài nhưng không xem nó, tôi không có thêm thông tin nào cả, nên các xác suất thực chất chưa thay đổi. Nghe điều này có vẻ hơi trái trực giác: làm sao chỉ mỗi hành động lật lá bài lên lại có thể thay đổi xác suất một cách thần kỳ như vậy? Nhưng đúng là thế, bởi bạn chỉ có thể tính xác suất của những thứ chưa biết dựa trên những gì bạn *đã* biết. Vì vậy, ví dụ, nếu bạn xào một bộ bài chuẩn, lật 51 lá lên và không có lá nào là Q Chuồn, bạn biết chắc 100% lá còn lại chính là nó. Ngược lại, nếu bạn xào một bộ bài chuẩn và bỏ 51 lá đi mà *không* lật xem, xác suất lá cuối cùng là Q Chuồn vẫn là 1/52. Với mỗi lá bài được lật thêm, bạn lại có thêm thông tin.

[97] Tính xác suất cho các sự kiện phụ thuộc cũng tuân theo những nguyên tắc giống như sự kiện độc lập, chỉ hơi rắc rối hơn một chút vì xác suất thay đổi mỗi khi bạn lật một lá bài. Thế nên bạn phải nhân nhiều con số khác nhau lại với nhau, thay vì cứ lấy một con số tự nhân với chính nó khi muốn lặp lại một phép thử. Thực chất, điều này chỉ có nghĩa là ta phải kết hợp tất cả những gì đã học từ trước đến giờ lại với nhau thôi.

[98] *Ví dụ*

[99] Bạn xào một bộ bài chuẩn 52 lá và rút ra hai lá. Xác suất để bạn rút được một đôi là bao nhiêu? Có vài cách để tính, nhưng có lẽ cách dễ nhất là thế này: xác suất để lá bài đầu tiên bạn rút khiến bạn hoàn toàn hết cơ hội tạo thành một đôi là bao nhiêu? Bằng không, nên lá bài đầu tiên thực sự không quan trọng miễn là lá thứ hai khớp với nó. Dù ta rút ra lá đầu tiên nào đi nữa, ta vẫn còn cơ hội tạo thành một đôi, nên ta có 100% khả năng vẫn có thể ra đôi sau khi rút lá đầu tiên.

[100] Xác suất để lá thứ hai khớp với lá đầu là bao nhiêu? Còn lại 51 lá trong bộ bài, và có 3 lá khớp (bình thường là 4 trên 52, nhưng bạn đã lấy đi một lá “khớp” ngay ở lượt rút đầu tiên rồi!) nên xác suất cuối cùng là đúng 1/17. (Thế nên, lần sau nếu gã ngồi đối diện bạn trên bàn Texas Hold ‘Em bảo “ồ, lại một đôi trên tay (pocket pair) nữa à? Hôm nay chắc là ngày may mắn của tôi rồi” thì bạn biết thừa khả năng rất cao là gã đang tố láo đấy.)

[101] Thế nếu ta thêm hai lá Joker vào để thành bộ bài 54 lá, và vẫn muốn biết cơ hội rút được một đôi thì sao? Đôi khi lá đầu tiên của bạn sẽ là Joker, và trong phần còn lại của bộ bài chỉ có *một* lá khớp với nó, thay vì 3. Ta tính chuyện này thế nào? Bằng cách tách nhỏ các xác suất ra rồi nhân từng trường hợp lại.

[102] Lá đầu tiên của bạn sẽ là một lá Joker, hoặc Một Lá Khác. Xác suất ra Joker là 2/54, xác suất ra Một Lá Khác là 52/54.

[103] Nếu lá đầu tiên là Joker (2/54), thì xác suất khớp ở lá thứ hai là 1/53. Nhân hai số này lại với nhau (ta làm vậy được vì chúng là các sự kiện riêng biệt và ta muốn *cả hai* cùng xảy ra), ta được 1/1431 – chưa tới một phần mười phần trăm.

[104] Nếu lá đầu tiên là Một Lá Khác (52/54), thì xác suất khớp ở lá thứ hai lên tới 3/53. Nhân hai số này lại với nhau, ta được 78/1431 (nhỉnh hơn 5.5% một chút).

[105] Ta làm gì với hai kết quả này? Vì chúng không chồng lấn nhau, và ta muốn biết xác suất xảy ra *một trong hai* trường hợp, nên ta cộng lại! 79/1431 (vẫn vào khoảng 5.5%) là đáp án cuối cùng.

[106] Nếu muốn thật sự cẩn thận, ta có thể tính xác suất của tất cả các kết quả khả dĩ khác: rút được Joker rồi không khớp, hoặc rút được Một Lá Khác rồi không khớp, rồi cộng chúng với xác suất thắng, và ta sẽ ra đúng 100%. Tôi sẽ không làm phép tính đó hộ bạn ở đây, nhưng bạn cứ tự tính thử để kiểm chứng nhé.

[107] **Bài toán Monty Hall**
