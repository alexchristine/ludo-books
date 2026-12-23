=== FILE gbc-13 ===

<<<LEVEL 04 (tiếp)>>>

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
