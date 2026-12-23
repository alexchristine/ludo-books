=== FILE gbc-17 ===

<<<LEVEL 05 (tiếp)>>>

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
