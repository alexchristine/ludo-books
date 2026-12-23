=== FILE gbc-10 ===

<<<LEVEL 04>>>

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
