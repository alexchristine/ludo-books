=== FILE gbc-32 ===

<<<LEVEL 09 (tiếp)>>>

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
