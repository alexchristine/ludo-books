# Level 4: Xác suất và Ngẫu nhiên

Nguyên tác: https://gamebalanceconcepts.wordpress.com/2010/07/28/level-4-probability-and-randomness/ (Ian Schreiber, CC BY 3.0)

[1] **Đọc/Chơi**

[2] [Đọc bài viết này](http://www.gamasutra.com/features/20061018/sigman_01.shtml) trên Gamasutra của nhà thiết kế Tyler Sigman. Tôi hay gọi vui đó là bài viết “Lông mũi Orc”, nhưng nó cung cấp một phần nhập môn khá tốt về xác suất (probability) trong game.

[3] **Chủ đề tuần này**

[4] Cho đến lúc này, gần như mọi thứ chúng ta nói đến đều mang tính tất định (deterministic), và tuần trước chúng ta thực sự đã đào sâu vào cơ chế bắc cầu (transitive mechanics) và đi xa nhất có thể với chúng. Nhưng từ đầu đến giờ, chúng ta đã bỏ qua một khía cạnh cực kỳ lớn của nhiều game, đó là các khía cạnh phi tất định: nói cách khác là tính ngẫu nhiên (randomness). Hiểu bản chất của tính ngẫu nhiên rất quan trọng đối với các nhà thiết kế game (game designer), bởi chúng ta tạo ra hệ thống nhằm mang lại những trải nghiệm nhất định cho người chơi, nên ta cần biết các hệ thống đó vận hành ra sao. Nếu một hệ thống có đầu vào ngẫu nhiên, ta cần hiểu *bản chất* của sự ngẫu nhiên đó và cách điều chỉnh nó để đạt được kết quả mong muốn.

[5] **Xúc xắc**

[6] Hãy bắt đầu với một thứ đơn giản: tung xúc xắc (dice). Khi hầu hết mọi người nghĩ đến xúc xắc, họ nghĩ ngay đến loại sáu mặt, còn gọi là d6. Nhưng phần lớn game thủ đều đã gặp rất nhiều loại xúc xắc khác: bốn mặt (d4), tám mặt (d8), d12, d20… và nếu bạn *thực sự* mê kiểu mọt game, có khi bạn còn có cả d30 hay d100 vứt lăn lóc đâu đó. Phòng trường hợp bạn chưa từng thấy cách gọi này trước đây: chữ “d” kèm theo một con số phía sau nghĩa là một viên xúc xắc có từng ấy mặt; nếu có một con số đứng *trước* chữ “d” thì đó là *số lượng* viên xúc xắc được tung – chẳng hạn, trong *Monopoly*, bạn tung 2d6.

[7] À, khi tôi nói “xúc xắc” ở đây, đó chỉ là cách gọi ngắn gọn. Chúng ta có rất nhiều bộ sinh số ngẫu nhiên khác không phải là mấy cục nhựa, nhưng vẫn đảm nhận cùng chức năng là tạo ra một số ngẫu nhiên từ 1 đến *n*. Một đồng xu thông thường có thể coi là d2. Tôi từng thấy hai kiểu thiết kế d7, một kiểu trông giống viên xúc xắc, còn kiểu kia trông giống cây bút chì gỗ bảy cạnh hơn. Con quay dreidel bốn mặt (còn gọi là *teetotum*) tương đương với d4. Vòng quay đi kèm trò Chutes & Ladders có số từ 1 đến 6 tương đương với d6. Bộ sinh số ngẫu nhiên trong máy tính có thể tạo ra một số ngẫu nhiên từ 1 đến 19 nếu nhà thiết kế muốn, dù bên trong máy chẳng có viên xúc xắc 19 mặt nào cả (thực ra tôi sẽ nói thêm đôi chút về các con số từ máy tính vào tuần *sau*). Tuy tất cả những thứ này trông khác nhau, nhưng thực chất chúng đều tương đương: bạn có cơ hội ngang nhau để chọn ra một trong số nhiều kết quả.

[8] Xúc xắc có vài đặc tính thú vị mà ta cần nắm rõ. Thứ nhất là mỗi mặt đều có khả năng xuất hiện ngang nhau (tôi giả định bạn đang dùng xúc xắc chuẩn chứ không phải loại gian lận). Vì vậy, nếu bạn muốn biết *giá trị trung bình* của một lần tung (còn được dân mê xác suất gọi là “giá trị kỳ vọng” – expected value), chỉ cần cộng tất cả các mặt lại rồi chia cho *số lượng* mặt. Giá trị tung trung bình của một viên d6 chuẩn là 1+2+3+4+5+6 = 21, chia cho số mặt (6), tức trung bình là 21/6 = 3.5. Đây là một trường hợp đặc biệt, vì ta giả định mọi kết quả đều có khả năng xảy ra như nhau.

[9] Thế nếu bạn dùng xúc xắc tuỳ biến thì sao? Chẳng hạn, tôi từng thấy một game dùng viên d6 có các mặt đặc biệt: 1, 1, 1, 2, 2, 3, nên nó hoạt động hơi giống một viên d3 kỳ lạ, nơi bạn dễ ra 1 hơn ra 2 và dễ ra 2 hơn ra 3. Giá trị tung trung bình của viên xúc xắc này là bao nhiêu? 1+1+1+2+2+3 = 10, chia cho 6 bằng 5/3 hay khoảng 1.66. Vậy nếu bạn có viên xúc xắc tuỳ biến đó và muốn người chơi tung ba viên rồi cộng kết quả lại, bạn biết họ sẽ tung ra tổng trung bình vào khoảng 5, và bạn có thể cân bằng game dựa trên giả định đó.

[10] *Xúc xắc và Tính độc lập*

[11] Như tôi đã nói trước đó, ta đang dựa trên giả định rằng mỗi lần tung đều có khả năng như nhau. Điều này đúng bất kể số lượng xúc xắc được tung là bao nhiêu. Mỗi lần tung xúc xắc là thứ ta gọi là *độc lập* (independent), nghĩa là các lần tung trước không ảnh hưởng đến các lần tung sau. Nếu tung xúc xắc đủ nhiều lần, bạn chắc chắn *sẽ* thấy các “chuỗi” số, như một loạt số cao hoặc số thấp liên tiếp, và lát nữa ta sẽ bàn tại sao lại như vậy, nhưng điều đó không có nghĩa là xúc xắc đang “vào cầu” hay “xui xẻo”; nếu bạn tung một viên d6 chuẩn và ra hai số 6 liên tiếp, thì xác suất để tung ra thêm một số 6 nữa là… chính xác 1/6. Nó không dễ ra hơn vì viên xúc xắc đang “vào phom”. Nó cũng không khó ra hơn vì “ta vừa ra hai số 6 rồi, đến lúc ra số khác rồi chứ”. (Tất nhiên, nếu bạn tung hai mươi lần và cả hai mươi lần đều ra 6, thì khả năng lần thứ hai mươi mốt ra 6 thực ra khá cao… bởi điều đó rất có thể nghĩa là bạn đang cầm xúc xắc gian lận!) Nhưng với giả định xúc xắc chuẩn, mỗi lần tung đều có khả năng như nhau, độc lập với các lần khác. Nếu thấy dễ hình dung hơn, hãy cứ coi như ta đổi viên xúc xắc mới sau mỗi lần tung, nên khi bạn tung ra số 6 hai lần, hãy bỏ viên xúc xắc “đang hên” đó ra khỏi ván chơi và thay bằng một viên d6 mới tinh. Với những bạn đã biết điều này rồi thì cho tôi xin lỗi, nhưng tôi cần làm rõ chuyện này trước khi đi tiếp.

[12] *Làm cho xúc xắc ngẫu nhiên hơn hoặc bớt ngẫu nhiên hơn*

[13] Bây giờ, hãy nói về cách bạn có thể thu được những con số khác nhau từ các loại xúc xắc khác nhau. Nếu bạn chỉ tung một lần duy nhất hoặc vài lần ít ỏi, game sẽ có cảm giác ngẫu nhiên hơn nếu bạn dùng xúc xắc nhiều mặt hơn. Càng tung nhiều lần, hoặc càng tung nhiều viên xúc xắc, kết quả sẽ càng có xu hướng tiến về mức trung bình. Ví dụ, tung 1d6+4 (tức là tung một viên xúc xắc 6 mặt chuẩn rồi cộng thêm 4 vào kết quả) tạo ra một số từ 5 đến 10. Tung 5d2 cũng tạo ra một số từ 5 đến 10. Nhưng lần tung một viên d6 duy nhất có cơ hội ngang nhau để ra 5, 8 hay 10; trong khi tung 5d2 sẽ có xu hướng ra 7 và 8 nhiều hơn hẳn mọi kết quả khác. Cùng khoảng giá trị, thậm chí cùng giá trị trung bình (cả hai đều là 7.5), nhưng bản chất của sự ngẫu nhiên lại khác nhau.

[14] Khoan đã. Chẳng phải tôi vừa mới nói là xúc xắc không hề có chuyện hên xui vào cầu hay sao? Thế mà giờ tôi lại bảo nếu tung nhiều viên thì chúng có xu hướng tiến về mức trung bình? Chuyện gì đang xảy ra vậy?

[15] Để tôi lùi lại một bước. Nếu bạn tung một viên xúc xắc *duy nhất*, mỗi lần tung đều có khả năng như nhau. Điều đó có nghĩa là nếu bạn tung thật nhiều lần, theo thời gian, số lần ra từng mặt sẽ xấp xỉ nhau. Bạn càng tung nhiều, tổng thể kết quả càng tiến gần về mức trung bình. Không phải vì các con số trước đó “ép” viên xúc xắc phải ra những mặt chưa từng ra. Mà là vì một chuỗi nhỏ toàn số 6 (hay số 20, vân vân) rốt cuộc chẳng ảnh hưởng mấy khi bạn tung thêm mười nghìn lần nữa và phần lớn đều ra các kết quả quanh mức trung bình… nên lúc này bạn có thể ra một loạt số cao, nhưng lúc khác bạn cũng có thể ra một loạt số thấp, và theo thời gian tất cả đều có xu hướng hội tụ về giá trị trung bình (mean). Không phải do viên xúc xắc bị ảnh hưởng bởi các lần tung trước (nghiêm túc đấy, nó chỉ là một cục *nhựa* thôi, làm gì có não để mà nghĩ kiểu “chà, lâu rồi mình chưa ra mặt 2”), mà đơn giản vì đó là điều thường xảy ra trong những tập hợp lớn các lần tung. Chuỗi nhỏ của bạn giữa cả một đại dương các lần tung xúc xắc phần lớn sẽ bị nhấn chìm.

[16] Vậy nên, làm toán cho một lần tung xúc xắc ngẫu nhiên khá đơn giản, ít nhất là ở khoản tìm giá trị trung bình. Cũng có những cách để định lượng mức độ “ngẫu nhiên cỡ nào” của một thứ gì đó, chẳng hạn để nói rằng 1d6+4 “ngẫu nhiên hơn” 5d2 ở chỗ nó cho độ trải đều hơn; thường thì bạn làm việc đó bằng cách tính một đại lượng gọi là “độ lệch chuẩn” (standard deviation), đại lượng này càng lớn thì càng ngẫu nhiên, nhưng việc đó đòi hỏi nhiều phép tính hơn mức tôi muốn đi sâu hôm nay (tôi sẽ đề cập sau). Tất cả những gì tôi cần bạn nắm là nhìn chung, tung càng ít xúc xắc = càng ngẫu nhiên. Nhân tiện nói luôn, xúc xắc càng nhiều mặt cũng càng ngẫu nhiên hơn vì bạn có độ trải rộng hơn.

[17] *Tính xác suất bằng cách đếm*

[18] Có thể bạn đang tự hỏi: làm thế nào để ta tìm ra xác suất chính xác của việc tung được một kết quả cụ thể? Điều này thực ra khá quan trọng trong rất nhiều game, vì ngay từ đầu nếu đã phải tung xúc xắc thì hẳn phải có một kiểu kết quả tối ưu nào đó. Và câu trả lời là ta đếm hai thứ. Đầu tiên, đếm tổng số cách tung xúc xắc (bất kể kết quả là gì). Sau đó, đếm số cách tung xúc xắc cho ra kết quả bạn thực sự muốn. Chia số thứ nhất cho số thứ hai là bạn có được xác suất; nhân với 100 nếu bạn muốn đổi sang phần trăm.

[19] *Các ví dụ*

[20] Đây là một ví dụ rất đơn giản. Bạn muốn tung ra 4 trở lên trên 1d6. Có tổng cộng 6 kết quả có thể xảy ra (1, 2, 3, 4, 5 hoặc 6). Trong số đó, 3 kết quả (4, 5 hoặc 6) là thành công. Vậy xác suất của bạn là 3 chia cho 6, tức 0.5, hay 50%.

[21] Đây là một ví dụ phức tạp hơn một chút. Bạn muốn tung ra một số chẵn trên 2d6. Có tổng cộng 36 kết quả (6 cho mỗi viên xúc xắc, và vì không viên nào ảnh hưởng đến viên kia nên bạn nhân 6 kết quả với 6 để ra 36). Điểm rắc rối với những câu hỏi kiểu này là rất dễ đếm trùng. Ví dụ, thực ra có hai cách để tung ra số 3 trên 2d6: 1+2 và 2+1. Trông chúng có vẻ giống nhau, nhưng điểm khác biệt nằm ở việc số nào hiện trên viên thứ nhất và số nào hiện trên viên thứ hai. Nếu thấy dễ hình dung hơn, hãy tưởng tượng mỗi viên xúc xắc có một màu khác nhau, chẳng hạn trong trường hợp này bạn có một viên màu đỏ và một viên màu xanh dương. Sau đó bạn có thể đếm các cách tung ra số chẵn: 2 (1+1), 4 (1+3), 4 (2+2), 4 (3+1), 6 (1+5), 6 (2+4), 6 (3+3), 6 (4+2), 6 (5+1), 8 (2+6), 8 (3+5), 8 (4+4), 8 (5+3), 8 (6+2), 10 (4+6), 10 (5+5), 10 (6+4), 12 (6+6). Hoá ra có đúng 18 cách làm được điều này trên tổng số 36, cũng là 0.5 hay 50%. Có lẽ hơi bất ngờ, nhưng cũng khá hay ho.

[22] *Mô phỏng Monte Carlo*

[23] Thế nếu bạn có quá nhiều xúc xắc để đếm theo cách này thì sao? Ví dụ, giả sử bạn muốn biết tỷ lệ tung được tổng từ 15 trở lên khi tung 8d6. Có RẤT NHIỀU kết quả riêng lẻ khác nhau của tám viên xúc xắc, nên chỉ ngồi đếm bằng tay sẽ mất quá nhiều thời gian. Kể cả khi ta tìm ra vài mẹo để gộp các tập kết quả khác nhau lại với nhau, vẫn tốn cực kỳ nhiều thời gian. Trong trường hợp này, cách dễ nhất là ngừng làm toán đi và bắt đầu dùng máy tính, và có hai cách để làm việc đó.

[24] Cách thứ nhất cho bạn đáp án chính xác nhưng cần biết chút ít về lập trình hoặc viết script. Về cơ bản, bạn cho máy tính chạy qua mọi khả năng bên trong một vòng lặp for, đánh giá rồi đếm tổng số lần lặp và cả số lần lặp thành công, sau đó cho nó in kết quả ra ở cuối. Đoạn mã của bạn có thể trông như thế này:

[25] int wincount=0, totalcount=0;

[26] for (int i=1; i\<=6; i++) {

[27] for (int j=1; j\<=6; j++) {

[28] for (int k=1; k\<=6; k++) {

[29] … // thêm các vòng lặp khác vào đây

[30] if (i+j+k+… \>= 15) {

[31] wincount++;

[32] }

[33] totalcount++;

[34] }

[35] }

[36] }

[37] float probability = wincount/totalcount;

[38] Nếu không biết lập trình nhưng bạn chỉ cần một con số ước lượng chứ không cần chính xác tuyệt đối, bạn có thể mô phỏng nó trong Excel bằng cách cho nó tung 8d6 vài nghìn lần rồi lấy kết quả. Để tung 1d6 trong Excel, hãy dùng công thức này:

[39] =FLOOR(RAND()\*6)+1

[40] Khi bạn không biết đáp án nên cứ thử thật nhiều lần, người ta có một cái tên cho việc đó: *mô phỏng Monte Carlo* (Monte Carlo simulation), và nó là một phương án dự phòng tuyệt vời mỗi khi bạn đang cố tính toán xác suất mà thấy quá sức. Cái hay của phương pháp này là ta không cần phải hiểu toán học đằng sau lý do tại sao nó hiệu quả, ấy vậy mà ta vẫn biết đáp án sẽ “khá chuẩn”, bởi như ta đã học ở trên, càng thực hiện một việc nhiều lần thì nó càng có xu hướng tiến về mức trung bình.

[41] *Kết hợp các phép thử độc lập*

[42] Nếu bạn đang xét nhiều phép thử lặp lại nhưng độc lập, tức kết quả của lần tung này không ảnh hưởng đến các lần tung khác, ta có thêm một mẹo nhỏ có thể dùng giúp mọi thứ dễ dàng hơn đôi chút.

[43] Làm sao để phân biệt giữa thứ phụ thuộc và thứ độc lập? Về cơ bản, nếu bạn có thể tách riêng từng lần tung xúc xắc (hoặc từng chuỗi tung) thành một sự kiện riêng biệt, thì nó độc lập. Ví dụ, tung ra tổng bằng 15 trên 8d6 *không* phải là thứ có thể tách thành nhiều lần tung độc lập. Vì bạn đang cộng các viên xúc xắc lại với nhau, số bạn tung được trên một viên sẽ ảnh hưởng đến kết quả cần thiết của những viên còn lại, bởi chỉ khi cộng tất cả chúng lại mới cho ra một kết quả duy nhất.

[44] Đây là một ví dụ về các lần tung độc lập: giả sử bạn có một trò chơi xúc xắc trong đó bạn tung một loạt viên d6. Ở lần tung đầu tiên, bạn phải ra 2 trở lên mới được ở lại cuộc chơi. Ở lần tung thứ hai, bạn phải ra 3 trở lên. Lần tung thứ ba đòi hỏi 4 trở lên, lần thứ tư là 5 trở lên, và lần thứ năm đòi hỏi số 6. Nếu vượt qua cả năm lần tung thành công, bạn thắng. Ở đây, các lần tung độc lập với nhau. Đúng là nếu bạn trượt một lần thì kết cục của cả ván xúc xắc sẽ bị ảnh hưởng, nhưng bản thân từng lần tung không bị chi phối bởi những lần khác; ví dụ, nếu bạn tung cực kỳ tốt ở lần thứ hai, điều đó chẳng làm tăng hay giảm khả năng thành công của bạn ở những lần tung sau. Vì thế, ta có thể xét riêng xác suất của từng lần tung.

[45] **Khi bạn có các xác suất riêng biệt, độc lập và muốn biết xác suất để *tất cả* chúng đều xảy ra, hãy lấy từng xác suất riêng lẻ đó nhân lại với nhau.** Một cách nghĩ khác: nếu bạn dùng từ “và” để mô tả nhiều điều kiện (kiểu như “xác suất để một sự kiện ngẫu nhiên nào đó xảy ra *và* một sự kiện ngẫu nhiên độc lập khác cũng xảy ra là bao nhiêu?”), hãy tính từng xác suất riêng lẻ rồi nhân với nhau.

[46] Dù làm gì đi nữa, *đừng bao giờ* cộng các xác suất độc lập lại với nhau. Đây là một lỗi rất phổ biến. Để thấy tại sao cách đó không đúng, hãy tưởng tượng một lần tung đồng xu 50/50, và bạn tự hỏi xác suất để tung ra mặt Ngửa hai lần liên tiếp là bao nhiêu. Xác suất của mỗi lần là 50%, nên nếu cộng lại bạn sẽ nghĩ có 100% cơ hội ra mặt Ngửa, nhưng ta biết điều đó không đúng, vì bạn có thể ra mặt Sấp cả hai lần. Thay vào đó, nếu nhân lại, bạn sẽ được 50%\*50% = 25%, và đó mới là xác suất đúng để ra mặt Ngửa hai lần.

[47] *Ví dụ*

[48] Hãy quay lại trò chơi d6 nơi bạn phải tung cao hơn 2, rồi cao hơn 3, cứ thế cho đến 6. Trong chuỗi 5 lần tung này, cơ hội để bạn vượt qua tất cả là bao nhiêu?

[49] Như ta đã nói trước đó, đây là các phép thử độc lập, nên ta chỉ cần tính tỷ lệ của từng lần tung rồi nhân lại với nhau. Lần tung đầu tiên thành công 5/6 lần. Lần tung thứ hai là 4/6. Lần thứ ba là 3/6. Lần thứ tư là 2/6, và lần thứ năm là 1/6. Nhân tất cả lại, ta được khoảng 1.5%… Vậy nên, thắng được trò này khá hiếm, do đó bạn hẳn sẽ muốn đặt một giải độc đắc khá lớn nếu đưa trò này vào game của mình.

[50] *Phép phủ định*

[51] Đây là một mẹo hữu ích khác: đôi khi tính trực tiếp một xác suất rất khó, nhưng bạn lại có thể tính khả năng chuyện đó *không* xảy ra dễ hơn nhiều.

[52] Lấy một ví dụ: giả sử ta tạo ra một trò chơi khác trong đó bạn tung 6d6, và bạn thắng nếu tung ra *ít nhất* một số 6. Cơ hội thắng của bạn là bao nhiêu?

[53] Ở đây có rất nhiều thứ phải tính. Bạn có thể tung ra đúng một số 6, nghĩa là một viên hiện số 6 còn các viên kia đều hiện 1-5, và có 6 cách khác nhau để chọn xem viên nào hiện số 6. Rồi bạn có thể tung ra hai số 6, hoặc ba, hoặc nhiều hơn, mà mỗi trường hợp lại là một phép tính riêng, nên mọi thứ nhanh chóng vượt tầm kiểm soát.

[54] Tuy nhiên, có một cách nhìn khác bằng cách lật ngược vấn đề lại. Bạn *thua* nếu *không có viên xúc xắc nào* hiện số 6. Ở đây ta có sáu phép thử độc lập, mỗi phép thử có xác suất là 5/6 (viên xúc xắc có thể ra bất cứ số nào ngoại trừ 6). Nhân các số đó lại với nhau, bạn được khoảng 33%. Vậy bạn có khoảng 1 trên 3 cơ hội thua.

[55] Lật ngược lại lần nữa, điều đó có nghĩa là 67% (hay 2 trên 3) cơ hội thắng.

[56] Bài học rõ ràng nhất ở đây là **nếu bạn lấy một xác suất và phủ định nó, chỉ cần trừ đi từ 100%**. Nếu tỷ lệ thắng là 67%, tỷ lệ *không* thắng là 100% *trừ* 67%, tức 33%. Và ngược lại. Vì thế, nếu bạn không tính ra được một thứ nhưng lại dễ dàng tính ra điều ngược lại, hãy tính điều ngược lại đó rồi lấy 100% trừ đi.

[57] *Kết hợp các điều kiện trong cùng một phép thử độc lập*

[58] Lúc nãy, tôi có nói bạn không bao giờ được cộng các xác suất lại với nhau khi làm các phép thử độc lập. Liệu có trường hợp nào bạn *có thể* cộng các xác suất lại với nhau không? Có, trong một tình huống đặc biệt.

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

[108] Điều này đưa chúng ta đến một bài toán khá nổi tiếng thường khiến mọi người thực sự rối trí, gọi là bài toán Monty Hall. Nó có tên như vậy vì ngày xưa có một chương trình truyền hình tên là *Let’s Make a Deal*, với người dẫn chương trình là *Monty Hall*. Nếu bạn chưa từng xem chương trình này, thì nó hơi giống phiên bản đảo ngược của *The Price Is Right*. Trong *The Price Is Right*, người dẫn chương trình (trước kia là Bob Barker, giờ là… Drew Carey nhỉ? Thôi kệ đi…) là bạn của bạn. Ông ấy *muốn* trao tiền mặt và những giải thưởng tuyệt vời. Ông ấy cố gắng cho bạn mọi cơ hội để thắng, miễn là bạn giỏi đoán xem mấy món đồ được tài trợ thực sự có giá bao nhiêu.

[109] Monty Hall thì không như thế. Ông ấy giống như anh em sinh đôi độc ác của Bob Barker vậy. Mục tiêu của ông là biến bạn thành một kẻ ngốc trên sóng truyền hình quốc gia. Nếu bạn tham gia chương trình đó, ông ấy chính là kẻ thù, bạn đang chơi một trò đấu trí với ông ấy, và mọi lợi thế đều nghiêng về phía ông ta. Có lẽ tôi hơi quá khắt khe, nhưng khi cơ hội được chọn làm thí sinh của bạn dường như tỷ lệ thuận với việc bạn có đang mặc một bộ trang phục trông lố bịch hay không, thì tôi thường rút ra những kết luận kiểu này.

[110] Dù sao đi nữa, một trong những meme lớn nhất từ chương trình này là bạn sẽ được chọn một trong ba cánh cửa, và họ thực sự gọi chúng là Cửa số 1, Cửa số 2 và Cửa số 3. Họ sẽ tặng bạn một cánh cửa do bạn chọn… miễn phí! Bạn được cho biết rằng đằng sau một cánh cửa là một giải thưởng tuyệt vời như một Chiếc Xe Hơi Mới Cóng. Đằng sau các cánh cửa khác thì chẳng có giải thưởng nào cả, không có gì hết, hai cánh cửa kia hoàn toàn vô giá trị. Chỉ có điều vì mục tiêu là làm bạn bẽ mặt, nên họ sẽ không chỉ để một cánh cửa trống không, mà sẽ đặt thứ gì đó trông ngớ ngẩn ở phía sau như một con dê, hay một tuýp kem đánh răng khổng lồ, hay gì đó… thứ gì đó rõ ràng *không phải* một Chiếc Xe Hơi Mới Cóng.

[111] Thế là bạn chọn cánh cửa của mình, và Monty chuẩn bị tiết lộ xem bạn có thắng hay không… nhưng khoan đã, *trước khi làm điều đó*, hãy xem thử một trong những cánh cửa *khác* mà bạn *không* chọn. Vì Monty biết giải thưởng nằm ở đâu, mà chỉ có một giải thưởng và có tới *hai* cánh cửa bạn không chọn, nên kiểu gì ông ta cũng luôn có thể mở một cánh cửa không có giải thưởng. Ồ, bạn chọn Cửa số 3 à? Vậy hãy mở Cửa số 1 để cho bạn thấy ở đó chẳng có giải thưởng nào. Và bây giờ, với tư cách là một người hào phóng, ông ta cho bạn cơ hội đổi Cửa số 3 của mình lấy bất cứ thứ gì ở sau Cửa số 2. Và đây là lúc chúng ta bước vào phần xác suất: việc đổi cửa sẽ làm tăng cơ hội thắng của bạn, làm giảm đi, hay giữ nguyên? Bạn nghĩ sao?

[112] Câu trả lời thực sự là việc đổi cửa *làm tăng* cơ hội thắng của bạn từ 1/3 lên 2/3. Điều này đi ngược lại trực giác. Nếu bạn chưa từng gặp bài toán này trước đây, hẳn bạn đang nghĩ: khoan đã, chỉ cần mở một cánh cửa thôi mà ta đã làm thay đổi tỷ lệ một cách thần kỳ sao? Nhưng như chúng ta đã thấy ở ví dụ về lá bài trước đó, đó *chính xác* là những gì thông tin được tiết lộ làm được. Tỷ lệ thắng với lựa chọn đầu tiên của bạn rõ ràng là 1/3, và tôi nghĩ ai ở đây cũng đồng ý với điều đó. Khi cánh cửa mới kia được mở ra, nó hoàn toàn không làm thay đổi tỷ lệ của lựa chọn đầu tiên – vẫn là 1/3 – nhưng điều đó có nghĩa là cánh cửa *còn lại* giờ đây có cơ hội đúng lên tới 2/3.

[113] Hãy nhìn theo một cách khác. Bạn chọn một cánh cửa. Cơ hội thắng: 1/3. Tôi đề nghị đổi cho bạn lấy *cả hai* cánh cửa còn lại, về cơ bản đó chính là điều Monty Hall đang làm. Đành rằng ông ta mở một trong hai cánh cửa để cho thấy không có giải thưởng, nhưng ông ta *luôn* làm được điều đó, nên việc ấy thực sự không thay đổi gì cả. Tất nhiên là bạn sẽ muốn đổi rồi!

[114] Nếu bạn vẫn còn băn khoăn về điều này và cần thêm bằng chứng thuyết phục, hãy nhấp vào [đây](http://amath.colorado.edu/courses/DigitalCUrrents/2009Sum/Simulations/Goodin/MontyHall.swf) để mở một ứng dụng Flash nhỏ tuyệt vời giúp bạn khám phá bài toán này. Bạn có thể thực sự chơi thử, bắt đầu với khoảng 10 cánh cửa rồi giảm dần xuống còn 3; ngoài ra còn có một trình mô phỏng cho phép bạn nhập bất kỳ số lượng cửa nào từ 3 đến 50 để tự chơi, hoặc cho nó chạy thực sự vài nghìn lượt mô phỏng và báo cho bạn biết số lần bạn sẽ thắng nếu giữ nguyên so với khi đổi cửa.

[115] **Monty Hall, trở lại**

[116] Thế nhưng, trong thực tế trên chương trình thật, Monty Hall biết điều này, vì *ông ấy* giỏi toán ngay cả khi thí sinh của ông ấy thì không. Vậy nên đây là cách ông ấy thay đổi cuộc chơi một chút. Nếu bạn chọn đúng cánh cửa có giải thưởng đằng sau, điều *vẫn xảy ra* 1/3 số lần, ông ấy sẽ *luôn* cho bạn cơ hội đổi cửa. Xét cho cùng, nếu bạn đang có một chiếc xe hơi rồi lại đem đổi lấy một con dê, trông bạn sẽ khá ngốc nghếch, và đó chính xác là điều ông ta muốn, bởi ông ta là kiểu người độc ác như thế mà. Nhưng nếu bạn chọn một cánh cửa *không có giải thưởng* đằng sau, ông ta sẽ chỉ cho bạn cơ hội đổi cửa *khoảng một nửa* số lần đó, còn nửa kia ông ta chỉ việc cho bạn xem Con Dê Mới Cóng của mình rồi đá bạn khỏi sân khấu. Hãy cùng phân tích trò chơi mới này, nơi Monty có thể *chọn* có cho bạn cơ hội đổi cửa hay không.

[117] Giả sử ông ấy tuân theo thuật toán sau: luôn cho bạn đổi nếu bạn chọn cánh cửa có xe hơi, còn nếu không thì có 50/50 khả năng ông ta đưa bạn con dê hoặc cho bạn cơ hội đổi. *Bây giờ* cơ hội thắng của bạn là bao nhiêu?

[118] 1/3 số lần, bạn chọn trúng giải thưởng ngay lập tức và ông ta đề nghị bạn đổi cửa.

[119] Trong 2/3 số lần còn lại (ban đầu bạn chọn sai), một nửa số lần ông ta sẽ đề nghị đổi, nửa còn lại thì không. Một nửa của 2/3 là 1/3, nên về cơ bản 1/3 số lần bạn nhận con dê và ra về, 1/3 số lần bạn chọn sai và ông ta đề nghị đổi, và 1/3 số lần bạn chọn *đúng* và ông ta đề nghị đổi.

[120] Nếu ông ta đề nghị trao đổi, ta đã biết rằng 1/3 số lần ông ta đưa bạn con dê rồi đuổi về đã không xảy ra. Đó là thông tin hữu ích, vì nó có nghĩa là cơ hội thắng của ta giờ đã thay đổi. Trong 2/3 số lần ta được trao quyền lựa chọn, 1/3 là ta đã đoán đúng, và 1/3 còn lại là ta đã đoán sai, nên một khi ta được cho chọn, điều đó có nghĩa xác suất thắng của ta lúc này là 50/50, và chẳng có lợi thế *toán học* nào giữa việc giữ nguyên hay đổi cửa.

[121] Cũng giống như trong *Poker*, đây không còn là trò chơi của toán học nữa mà giờ đã trở thành trò chơi tâm lý. Phải chăng Monty cho bạn lựa chọn vì ông ta nghĩ bạn là một kẻ khờ không biết rằng đổi cửa là lựa chọn “đúng”, và bạn sẽ khăng khăng giữ lấy cánh cửa mình đã chọn vì về mặt tâm lý, cảm giác đã có xe hơi rồi lại để mất nó tệ hơn nhiều? Hay ông ta nghĩ bạn thông minh và sẽ đổi cửa, nên ông ta trao cơ hội vì biết ngay từ đầu bạn đã đoán đúng và bạn sẽ cắn câu rồi sập bẫy? Hay biết đâu ông ta đang tốt bụng một cách bất thường, cố khích bạn làm điều có lợi nhất cho chính mình, vì lâu rồi ông ta chưa trao chiếc xe hơi nào và các nhà sản xuất đang nhắc ông ta rằng khán giả bắt đầu chán rồi, tốt hơn hết là nên sớm trao một giải thưởng lớn kẻo tỷ suất người xem tụt dốc?

[122] Bằng cách này, Monty vừa có thể đưa ra lựa chọn (đôi khi) mà vẫn giữ nguyên xác suất thắng tổng thể ở mức 1/3. Hãy nhớ rằng, một phần ba số lần bạn sẽ thua ngay lập tức. Một phần ba số lần ban đầu bạn đoán đúng, và 50% trong số đó bạn sẽ thắng (1/3 x 1/2 = 1/6). Và một phần ba số lần ban đầu bạn đoán sai nhưng được cho cơ hội đổi cửa, và 50% trong số đó bạn sẽ thắng (cũng là 1/6). Cộng hai trạng thái thắng không chồng lấn đó lại, bạn được 1/3, vì vậy dù bạn đổi hay giữ nguyên thì tỷ lệ tổng thể của bạn xuyên suốt cả trò chơi vẫn là 1/3… chẳng khá hơn gì so với việc bạn cứ đoán rồi ông ta mở cửa cho xem, không hề có mấy trò đổi chác này! Vậy nên mục đích của việc đề nghị đổi cửa không phải để thay đổi tỷ lệ, mà đơn giản chỉ vì kéo dài quyết định sẽ khiến chương trình truyền hình hấp dẫn hơn.

[123] Nhân tiện, đây cũng là một trong những lý do khiến *Poker* thú vị đến vậy: hầu hết các thể thức đều bao gồm việc lật bài từ từ giữa các vòng cược (như Flop, Turn và River trong *Texas Hold ‘Em*), bởi bạn bắt đầu với một xác suất thắng nhất định và xác suất đó liên tục thay đổi giữa mỗi vòng cược khi càng có nhiều lá bài được lật lên.

[124] **Bài toán anh chị em**

[125] Và điều đó đưa chúng ta đến một bài toán nổi tiếng khác cũng hay làm người ta bối rối, bài toán anh chị em (Siblings problem). Đây gần như là thứ duy nhất tôi viết hôm nay không liên quan trực tiếp đến game (dù tôi đoán điều đó chỉ có nghĩa là tôi nên thách bạn nghĩ ra một cơ chế game vận dụng nó). Nó thiên về một câu đố hack não hơn, nhưng là một câu đố thú vị, và để giải được nó bạn thực sự phải hiểu được xác suất có điều kiện như chúng ta vẫn đang bàn.

[126] Câu hỏi là thế này: tôi có một người bạn có hai đứa con, và *ít nhất một* trong hai đứa là con gái. Xác suất để đứa còn lại *cũng* là con gái là bao nhiêu? Giả sử trong dân số loài người bình thường, cơ hội sinh con trai hay con gái là 50/50, và giả sử điều này đúng phổ quát với mọi đứa trẻ (trong thực tế, một số người đàn ông thực sự tạo ra nhiều tinh trùng X hoặc Y hơn, nên điều đó sẽ làm lệch tỷ lệ đi một chút, kiểu như nếu bạn biết một đứa con của họ đã là con gái thì xác suất họ sinh thêm con gái sẽ cao hơn đôi chút, rồi còn các tình trạng như lưỡng tính nữa, nhưng vì mục đích của chúng ta hãy bỏ qua những chuyện đó và giả sử mỗi đứa trẻ là một phép thử độc lập với cơ hội là nam hay nữ ngang nhau).

[127] Theo trực giác, vì chúng ta đang làm việc với cơ hội cốt lõi là 1/2, ta sẽ kỳ vọng câu trả lời là thứ gì đó như 1/2 hay 1/4 hay một con số tròn trịa, đẹp đẽ nào đó chia hết cho 2. Câu trả lời thực sự là *1/3*. Khoan, cái gì cơ?

[128] Mấu chốt ở đây là thông tin ta được cho đã thu hẹp các khả năng lại. Hãy giả sử bố mẹ chúng là fan của Sesame Street nên bất kể giới tính gì, họ đều đặt tên hai đứa con là A và B. Trong điều kiện bình thường, có bốn khả năng xảy ra ngang nhau: A và B đều là con trai, A và B đều là con gái, A là trai và B là gái, hoặc A là gái và B là trai. Vì ta biết *ít nhất một* trong hai đứa là con gái, ta có thể loại trừ khả năng A và B đều là con trai, nên ta còn lại ba kịch bản (vẫn có khả năng xảy ra ngang nhau). Vì chúng có khả năng ngang nhau và có ba kịch bản tất cả, ta biết mỗi kịch bản có xác suất là 1/3. Chỉ có một trong ba kịch bản đó có hai bé gái, vậy nên câu trả lời là 1/3.

[129] **Bài toán anh chị em, trở lại**

[130] Mọi chuyện còn kỳ quặc hơn nữa. Giả sử thay vào đó tôi nói với bạn rằng bạn tôi có hai đứa con, và một đứa là *con gái sinh vào thứ Ba*. Giả sử trong điều kiện bình thường, một đứa trẻ có khả năng chào đời ngang nhau vào bất kỳ ngày nào trong bảy ngày trong tuần. Xác suất đứa con còn lại cũng là con gái là bao nhiêu? Bạn sẽ nghĩ câu trả lời vẫn là 1/3; thứ Ba thì liên quan gì chứ? Nhưng một lần nữa, trực giác lại sai lầm. Câu trả lời thực sự là *13/27*, con số này không chỉ phản trực giác mà trông còn kỳ quái hết sức. Chuyện gì đang xảy ra *ở đây* vậy?

[131] Thứ Ba thực sự làm thay đổi tỷ lệ, một lần nữa là vì ta không biết đó là đứa con *nào*, hay liệu *cả hai* đứa đều sinh vào thứ Ba. Theo đúng logic như trước, ta đếm tất cả các tổ hợp con cái hợp lệ mà trong đó có ít nhất một bé gái sinh vào thứ Ba. Vẫn giả sử hai đứa trẻ tên là A và B, các tổ hợp gồm:

- [132] A là bé gái sinh vào thứ Ba, B là bé trai (có 7 khả năng ở đây, ứng với mỗi ngày trong tuần mà B có thể chào đời).
- [133] B là bé gái sinh vào thứ Ba, A là bé trai (lại có 7 khả năng).
- [134] A là bé gái sinh vào thứ Ba, B là bé gái sinh vào một ngày *khác* trong tuần (6 khả năng).
- [135] B là bé gái sinh vào thứ Ba, A là bé gái không sinh vào thứ Ba (lại có 6 khả năng).
- [136] A và B đều là bé gái sinh vào thứ Ba (1 khả năng, nhưng ta phải cẩn thận để không đếm trùng trường hợp này).

[137] Cộng tất cả lại, có 27 tổ hợp khác nhau và đồng xác suất giữa con cái và ngày sinh có ít nhất một bé gái sinh vào thứ Ba. Trong số đó, 13 khả năng có hai bé gái. Một lần nữa, điều này hoàn toàn phản trực giác, và rõ ràng được thiết kế chẳng vì lý do nào khác ngoài việc khiến bạn đau đầu. Nếu bạn vẫn đang gãi đầu băn khoăn, nhà nghiên cứu game học Jesper Juul có một lời giải thích rất hay cho bài toán này [trên trang web của ông](http://www.jesperjuul.net/ludologist/?p=1048).

[138] **Nếu bạn đang làm một game ngay lúc này…**

[139] Nếu một game bạn đang thiết kế có bất kỳ yếu tố ngẫu nhiên nào, đây là một cái cớ tuyệt vời để phân tích nó. Hãy chọn một yếu tố ngẫu nhiên mà bạn muốn phân tích. Với yếu tố đó, trước tiên hãy tự hỏi bạn kỳ vọng thấy loại xác suất nào, mức nào hợp lý với bạn trong bối cảnh của game. Ví dụ, nếu bạn đang làm một game RPG và xét xác suất người chơi đánh trúng quái vật trong chiến đấu, hãy tự hỏi tỷ lệ đánh trúng bao nhiêu thì mang lại cảm giác hợp lý với bạn. Thông thường trong các game RPG trên máy console, việc người chơi đánh trượt rất gây ức chế, nên bạn thường không muốn họ trượt nhiều… có lẽ khoảng 10% số lần hoặc ít hơn? Nếu bạn là một nhà thiết kế RPG thì có lẽ bạn hiểu rõ hơn tôi, nhưng bạn nên có một hình dung cơ bản về điều gì mang lại cảm giác đúng đắn.

[140] Sau đó, hãy tự hỏi liệu đây là thứ *phụ thuộc* (như bài tây) hay *độc lập* (như xúc xắc). Liệt kê toàn bộ các kết quả có thể xảy ra cùng xác suất của từng kết quả. Đảm bảo tổng các xác suất của bạn bằng 100%. Và cuối cùng, dĩ nhiên là so sánh các con số thực tế với các con số bạn kỳ vọng. Lượt tung xúc xắc hay rút bài ngẫu nhiên cụ thể này có hoạt động theo cách bạn muốn không, hay bạn thấy dấu hiệu cần phải điều chỉnh các con số? Và tất nhiên, nếu bạn *thực sự* thấy cần điều chỉnh điều gì đó, bạn có thể dùng chính những phép tính này để xác định chính xác cần chỉnh bao nhiêu!

[141] **Bài tập về nhà**

[142] “Bài tập về nhà” của bạn tuần này nhằm giúp bạn thực hành các kỹ năng xác suất. Tôi có hai trò xúc xắc và một trò đánh bài để bạn phân tích bằng xác suất, và tiếp theo là một cơ chế kỳ lạ từ một game tôi từng tham gia làm, mang đến cơ hội để bạn thử sức với mô phỏng Monte Carlo.

[143] *Game \#1: Dragon Die*

[144] Đây là một trò xúc xắc mà một ngày nọ tôi cùng vài đồng nghiệp nghĩ ra (cảm ơn Jeb Havens và Jesse King!) cốt chỉ để làm rối não mọi người về xác suất. Đó là một trò sòng bạc đơn giản tên là Dragon Die, một cuộc cá cược tung xúc xắc giữa bạn và Nhà cái. Bạn được phát một viên 1d6 tiêu chuẩn và tung nó. Bạn đang cố tung ra số cao hơn Nhà cái. Nhà cái được phát một viên 1d6 không tiêu chuẩn – nó giống viên của bạn, nhưng thay vì mặt 1 thì có hình Dragon trên đó (vậy xúc xắc của Nhà cái là Dragon-2-3-4-5-6). Nếu Nhà cái tung ra Dragon, Nhà cái tự động thắng và bạn tự động thua. Nếu cả hai tung ra cùng một số, đó là hoà (push), và cả hai tung lại. Còn lại, ai tung được số cao hơn thì người đó thắng.

[145] Rõ ràng là ở đây tỷ lệ có hơi bất lợi cho người chơi, vì Nhà cái có lợi thế Dragon này. Nhưng lợi thế đó lớn đến mức nào? Bạn sẽ tính toán điều đó. Nhưng trước hết, trước khi tính, hãy vận dụng trực giác của bạn đã. Giả sử tôi nói trò chơi này có tỷ lệ trả thưởng 1 ăn 2 (2 to 1). Tức là, nếu thắng, bạn giữ lại tiền cược và nhận thêm *gấp đôi* số tiền cược làm tiền thưởng. Vậy nếu bạn cược $1 và thắng, bạn giữ $1 của mình và nhận thêm $2, tổng cộng là $3. Nếu thua, bạn chỉ mất số tiền cược ban đầu. Bạn có chơi không? Nói cách khác, theo trực giác, bạn nghĩ tỷ lệ của mình tốt hơn hay tệ hơn mức 1 ăn 2 (2 to 1)? Diễn đạt theo kiểu khác nữa: cứ mỗi 3 ván bạn chơi, trung bình bạn kỳ vọng mình thắng *nhiều hơn một lần*, *ít hơn một lần*, hay *đúng một lần*?

[146] Sau khi đã dùng trực giác, hãy tính toán đi. Chỉ có 36 khả năng cho cả hai viên xúc xắc thôi, nên bạn sẽ chẳng gặp vấn đề gì khi đếm hết tất cả. Nếu bạn chưa chắc về vụ “1 ăn 2” (2 to 1) này, hãy nghĩ theo cách sau: giả sử bạn chơi trò này 36 lần (mỗi lần đặt cược $1). Một ván thắng giúp bạn lời $2, một ván thua khiến bạn mất $1, và một ván hoà thì không đổi. Hãy cộng tổng tiền thắng và thua của bạn lại rồi xem rốt cuộc bạn lời hay lỗ. Rồi sau đó tự hỏi trực giác của mình gần đúng đến mức nào. Và rồi nhận ra tôi độc ác cỡ nào.

[147] Và đúng vậy, nếu bạn đang thắc mắc, cơ chế tung xúc xắc thực sự ở đây là thứ tôi cố tình làm rối mắt lên, nhưng tôi chắc rằng tất cả các bạn sẽ nhìn thấu ngay khi ngồi xuống xem xét nó. Hãy tự mình giải thử xem. Tuần sau tôi sẽ đăng toàn bộ đáp án ở đây.

[148] *Game \#2: Chuck-a-Luck*

[149] Có một trò chơi xúc xắc cá cược gọi là Chuck-a-Luck (còn gọi là Birdcage, vì đôi khi thay vì tung xúc xắc thì người ta đặt chúng vào một cái lồng dây trông hơi giống lồng quay *Bingo*). Đây là một game đơn giản hoạt động như sau: bạn đặt cược (chẳng hạn $1) vào bất kỳ con số nào từ 1 đến 6. Sau đó bạn tung 3d6. Với *mỗi viên xúc xắc* hiện ra con số bạn chọn, bạn thắng được $1 (và được giữ lại tiền cược ban đầu). Nếu *không có viên xúc xắc nào* ra số của bạn, nhà cái lấy $1 của bạn và bạn không nhận được gì. Vì vậy, nếu bạn đặt vào số 1 và tung ra cả ba con 1, thực tế bạn thắng được $3.

[150] Theo trực giác, có vẻ đây là một trò chơi ngang kèo. Mỗi viên xúc xắc riêng lẻ có cơ hội thắng là 1/6, nên cộng cả ba lại hẳn sẽ cho bạn cơ hội thắng là 3/6. Nhưng tất nhiên, nếu tính theo cách đó thì bạn đang *cộng* khi đây là các lần tung xúc xắc tách biệt, và hãy nhớ rằng, bạn chỉ được phép cộng nếu đang nói về các điều kiện thắng tách biệt trên *cùng một* viên xúc xắc. Bạn cần phải nhân một thứ gì đó.

[151] Khi bạn liệt kê tất cả các kết quả có thể xảy ra (có lẽ bạn sẽ thấy làm việc này trong Excel dễ hơn làm bằng tay vì có tới 216 kết quả), thoạt nhìn nó *vẫn* có vẻ là một trò chơi ngang kèo. Nhưng trên thực tế, tỷ lệ thắng lại hơi nghiêng về phía nhà cái; nghiêng bao nhiêu? Cụ thể là, trung bình bạn dự kiến sẽ thua bao nhiêu tiền mỗi lần chơi game này? Tất cả những gì bạn phải làm là cộng tổng các khoản thắng và thua của cả 216 kết quả rồi chia cho 216, nên việc này đáng lẽ khá đơn giản… nhưng như bạn sẽ thấy, có vài cái bẫy bạn rất dễ rơi vào, đó là lý do tôi nói trước với bạn ngay bây giờ rằng nếu bạn tính ra kết quả ngang kèo thì bạn đã làm sai rồi.

[152] *Game \#3: 5-Card Stud Poker*

[153] Khi đã khởi động xong với hai bài tập trước, hãy thử sức với xác suất phụ thuộc bằng cách xem xét một game bài. Cụ thể, hãy giả sử là *Poker* với bộ bài 52 lá. Hãy giả sử thêm đó là một biến thể như *5-card Stud*, nơi mỗi người chơi được chia 5 lá bài và chỉ có vậy thôi. Không được bỏ bài rồi rút thêm, không có bài chung, chỉ đơn thuần là bạn nhận 5 lá bài và có gì dùng nấy.

[154] Một bộ “Royal Flush” gồm 10-J-Q-K-A cùng chất, và có bốn chất, nên có bốn cách để sở hữu một bộ Royal Flush. Hãy tính xác suất để bạn nhận được một bộ như vậy.

[155] Có một điều tôi muốn nhắc trước ở đây: hãy nhớ rằng bạn có thể rút năm lá bài đó theo bất kỳ thứ tự nào. Tức là bạn có thể rút được lá Át trước, hoặc lá 10, hay bất kỳ lá nào khác. Vậy nên theo cách *thực tế* mà bạn sẽ đếm chúng, thực ra có nhiều hơn 4 cách rất nhiều để được chia một bộ Royal Flush, nếu bạn xét việc các lá bài được chia lần lượt!

[156] *Game \#4: IMF Lottery*

[157] Câu hỏi thứ tư này không thể giải dễ dàng bằng những phương pháp ta đã nói hôm nay, nhưng bạn có thể mô phỏng nó khá dễ dàng, bằng lập trình hoặc xoay xở một chút trong Excel. Vì vậy, đây là cách để bạn thực hành kỹ thuật Monte Carlo.

[158] Trong một game tôi từng tham gia làm mà trước đây tôi đã nhắc đến có tên *Chron X*, có một lá bài cực kỳ thú vị tên là *IMF Lottery*. Cách hoạt động của nó như sau: bạn đưa nó vào bàn chơi. Vào cuối lượt của bạn, game sẽ tung xác suất phần trăm, và có 10% khả năng nó rời bàn chơi, đồng thời một người chơi ngẫu nhiên sẽ nhận được 5 đơn vị của mỗi loại tài nguyên *cho mỗi token* trên lá bài. Lá bài bắt đầu mà không có token nào, nhưng nếu nó còn ở lại thì đầu mỗi lượt của bạn, nó nhận thêm một token. Như vậy, có 10% khả năng bạn vừa đưa nó vào bàn chơi, kết thúc lượt, nó rời đi luôn và chẳng ai được gì. Nếu chuyện đó không xảy ra (xác suất 90%), thì lại có thêm 10% khả năng (thực tế lúc này là 9%, vì là 10% của 90%) là ngay lượt tiếp theo, nó sẽ rời bàn chơi và ai đó nhận được 5 tài nguyên. Nếu nó rời bàn chơi ở lượt sau đó nữa (10% của 81% còn lại, tức 8.1% khả năng), ai đó sẽ nhận được 10 tài nguyên, rồi lượt kế tiếp sẽ là 15, rồi 20, cứ thế tiếp tục. Câu hỏi đặt ra là, *giá trị kỳ vọng* của tổng số tài nguyên bạn nhận được từ lá bài này khi nó cuối cùng rời bàn chơi là bao nhiêu?

[159] Thông thường, ta sẽ tiếp cận bài toán này bằng cách tìm xác suất của từng kết quả rồi nhân với kết quả đó. Vậy có 10% khả năng bạn nhận được 0 (0.1\*0 = 0). Có 9% khả năng bạn nhận được 5 tài nguyên (tức 9%\*5 = 0.45 tài nguyên). Có 8.1% khả năng bạn nhận được 10 tài nguyên (8.1%\*10 = tổng cộng 0.81 tài nguyên, theo giá trị kỳ vọng). Và cứ thế tiếp tục. Sau đó ta cộng tất cả chúng lại.

[160] Giờ thì bạn có thể nhanh chóng thấy ngay một vấn đề: luôn tồn tại khả năng nó sẽ *không* rời bàn chơi, nên về lý thuyết nó có thể ở lại trên bàn mà không rời đi *mãi mãi*, qua vô số lượt, vì vậy không có cách thực tế nào để viết ra *từng khả năng một*. Các kỹ thuật ta học hôm nay không cho ta cách xử lý đệ quy vô hạn, nên ta sẽ phải dùng cách làm gần đúng.

[161] Nếu bạn biết đủ về lập trình hoặc viết script để thấy thoải mái khi làm việc này, hãy viết một chương trình để mô phỏng lá bài này. Bạn nên dùng một vòng lặp *while* khởi tạo một biến bằng 0, sinh một số ngẫu nhiên, và 10% số lần thì thoát khỏi vòng lặp. Ngược lại, nó cộng thêm 5 vào biến đó rồi lặp tiếp. Khi cuối cùng thoát ra khỏi vòng lặp, cho chương trình tăng tổng số lần thử thêm 1, và cộng giá trị cuối cùng của biến vào tổng số tài nguyên. Sau đó, khởi tạo lại biến đó và thử lại. Chạy vài nghìn lần như vậy. Cuối cùng, lấy tổng số tài nguyên chia cho tổng số lần thử, và đó là giá trị kỳ vọng Monte Carlo của bạn. Chạy chương trình vài lần để xem các con số bạn nhận được có xấp xỉ nhau không; nếu các con số cuối cùng vẫn còn dao động nhiều, hãy tăng số lần lặp của vòng lặp ngoài cho đến khi bạn bắt đầu thu được kết quả ổn định. Khi đó, bạn có thể khá chắc chắn rằng con số mình tìm ra sẽ gần đúng.

[162] Nếu bạn không biết lập trình (hoặc ngay cả khi bạn biết), đây là cái cớ để rèn luyện kỹ năng Excel của bạn. Là một nhà thiết kế game, kỹ năng Excel của bạn bao nhiêu cũng không bao giờ là thừa.

[163] Ở đây bạn sẽ muốn tận dụng tốt hai hàm IF và RAND. RAND không nhận tham số nào, nó chỉ trả về một số thập phân ngẫu nhiên giữa 0 và 1. Thông thường ta kết hợp nó với FLOOR cùng vài phép cộng trừ để mô phỏng một lần tung xúc xắc, như tôi đã đề cập trước đó. Tuy nhiên trong trường hợp này, ta chỉ cần kiểm tra xác suất 10% xem lá bài có rời bàn chơi hay không, nên ta chỉ cần kiểm tra xem RAND có nhỏ hơn 0.1 hay không mà khỏi phải rắc rối với mấy thứ kia.

[164] IF nhận vào ba giá trị. Theo đúng thứ tự: một điều kiện có kết quả đúng hoặc sai, tiếp theo là giá trị trả về nếu điều kiện đúng, và cuối cùng là giá trị trả về nếu điều kiện sai. Vì vậy công thức sau sẽ trả về 5 trong mười phần trăm số lần, và trả về 0 trong chín mươi phần trăm còn lại:

[165] =IF(RAND()\<0.1,5,0)

[166] Có rất nhiều cách để thiết lập việc này, nhưng nếu là tôi làm, tôi sẽ dùng một công thức như thế này cho ô đại diện cho lượt đầu tiên, giả sử đây là ô A1:

[167] =IF(RAND()\<0.1,0,-1)

[168] Ở đây tôi dùng *âm một* làm ký hiệu viết tắt cho “lá bài này chưa rời bàn chơi và chưa phát ra tài nguyên nào cả.” Vậy nếu lượt đầu kết thúc và lá bài rời bàn chơi ngay lập tức, A1 sẽ bằng 0; ngược lại nó bằng -1.

[169] Đối với ô tiếp theo, đại diện cho lượt thứ hai:

[170] =IF(A1\>-1, A1, IF(RAND()\<0.1,5,-1))

[171] Như vậy nếu lượt đầu kết thúc và lá bài rời bàn chơi ngay lập tức, A1 sẽ bằng 0 (số tài nguyên), và ô này chỉ việc chép lại giá trị đó. Ngược lại A1 sẽ bằng -1 (vẫn chưa rời bàn chơi), và ô này tiếp tục tung ngẫu nhiên một lần nữa: 10% số lần nó trả về 5 (ứng với 5 tài nguyên), phần thời gian còn lại nó vẫn là -1. Tiếp tục kéo công thức này cho các ô tiếp theo sẽ mô phỏng thêm nhiều lượt nữa, và ô cuối cùng sẽ cho bạn kết quả chung cuộc (hoặc -1 nếu nó chưa bao giờ rời bàn chơi sau tất cả các lượt bạn mô phỏng).

[172] Lấy hàng ô này — vốn đại diện cho một lần chơi lá bài — rồi sao chép và dán ra vài trăm (hoặc vài nghìn) hàng. Có thể ta không làm được phép thử *vô hạn* trong Excel (một bảng tính chỉ chứa được chừng đó ô thôi), nhưng ít nhất ta cũng bao quát được đại đa số trường hợp. Sau đó, tạo một ô duy nhất để tính trung bình kết quả của tất cả các lượt (Excel cung cấp sẵn hàm AVERAGE() rất tiện cho việc này).

[173] Ít nhất là trên Windows, bạn có thể nhấn F9 để tung lại toàn bộ các số ngẫu nhiên. Như trước đó, hãy làm vậy vài lần và xem các giá trị bạn nhận được có tương tự nhau không. Nếu mức chênh lệch quá lớn, hãy nhân đôi số lần thử rồi thử lại.

[174] **Những bài toán chưa có lời giải**

[175] Nếu bạn tình cờ đã có sẵn bằng Tiến sĩ về Xác suất và mấy bài toán trên quá dễ đối với bạn, thì đây là hai bài toán tôi đã thắc mắc suốt nhiều năm nhưng không đủ trình độ toán học để giải. Nếu bạn tình cờ biết cách giải chúng, hãy để lại bình luận; tôi rất muốn biết cách làm.

[176] *Bài toán chưa giải \#1: IMF Lottery*

[177] Bài toán chưa giải được đầu tiên chính là bài tập về nhà ở trên. Tôi có thể chạy một mô phỏng Monte Carlo (bằng C++ hoặc Excel) khá dễ dàng và tự tin vào đáp án về số tài nguyên bạn nhận được, nhưng tôi thực sự không biết làm sao để đưa ra một đáp án toán học chính xác, có thể chứng minh được (vì đây là một chuỗi vô hạn). Nếu bạn biết cách, hãy đăng bài giải toán của bạn lên… tất nhiên là sau khi tự chạy mô phỏng Monte Carlo để kiểm chứng đáp án trước đã.

[178] *Bài toán chưa giải \#2: Chuỗi lá bài hình*

[179] Bài toán này — và một lần nữa, nó *vượt rất xa* phạm vi bài viết blog này — là một câu hỏi tôi được một người bạn chơi game đố từ hơn 10 năm trước. Họ đã chứng kiến một chuyện kỳ lạ khi chơi Blackjack ở Vegas: trong một hộp chia bài tám bộ (eight-deck shoe), họ thấy *mười* lá bài hình (face card) liên tiếp (một lá bài hình ở đây là 10, J, Q hoặc K, nên có 16 lá trong một bộ bài tiêu chuẩn 52 lá, nghĩa là có 128 lá trong một hộp bài 416 lá). Xác suất để xuất hiện *ít nhất* một chuỗi mười lá bài hình *trở lên*, ở đâu đó trong hộp chia bài tám bộ là bao nhiêu? Giả sử bài được xào ngẫu nhiên và công bằng. (Hoặc, nếu bạn thích, tỷ lệ để *không* có chuỗi mười lá bài hình trở lên nào ở *bất cứ đâu* trong cả dãy bài là bao nhiêu?)

[180] Bạn có thể đơn giản hoá bài toán này. Có một chuỗi gồm 416 bit. Mỗi bit là 0 hoặc 1. Có 128 số 1 và 288 số 0 phân bố ngẫu nhiên khắp chuỗi. Có bao nhiêu cách xếp xen kẽ ngẫu nhiên 128 số 1 và 288 số 0, và trong số đó có bao nhiêu cách chứa ít nhất một cụm gồm mười số 1 trở lên?

[181] Mỗi lần tôi ngồi xuống giải bài toán này, thoạt đầu nó có vẻ cực kỳ dễ và hiển nhiên, nhưng rồi hễ đi vào chi tiết là mọi thứ bỗng sụp đổ và trở nên bất khả thi. Vì vậy, trước khi vội vàng buột miệng đưa ra một lời giải, hãy thực sự ngồi xuống suy nghĩ và xem xét kỹ, tự tính toán các con số cụ thể xem sao, bởi vì mọi người tôi từng trao đổi về bài toán này (kể cả vài nghiên cứu sinh trong ngành) đều có chung phản ứng kiểu “hiển nhiên mà… khoan đã, không phải đâu”. Đây là trường hợp mà tôi đơn giản là không có kỹ thuật để đếm hết tất cả các con số. Chắc chắn tôi có thể vét cạn (brute-force) nó bằng một thuật toán máy tính, nhưng kỹ thuật toán học mới là thứ tôi thấy thú vị và muốn biết hơn.
