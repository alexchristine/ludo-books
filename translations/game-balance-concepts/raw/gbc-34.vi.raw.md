=== FILE gbc-34 ===

<<<LEVEL 09 (tiếp)>>>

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
