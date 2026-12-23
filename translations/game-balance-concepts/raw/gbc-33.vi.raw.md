=== FILE gbc-33 ===

<<<LEVEL 09 (tiếp)>>>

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
