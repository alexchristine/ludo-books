# Level 1: Giới thiệu về Cân bằng game

Nguyên tác: https://gamebalanceconcepts.wordpress.com/2010/07/07/level-1-intro-to-game-balance/ (Ian Schreiber, CC BY 3.0)

[1] **Thông báo lớp học**

[2] Tôi phải thừa nhận là mình hơi bất ngờ khi thấy vẫn có người đăng ký khoá học trả phí sau khi khoá đã bắt đầu, nhưng tôi nghĩ chuyện tham gia lớp vào đầu kỳ cũng khá phổ biến. Tuy nhiên, để công bằng với những ai đã đăng ký từ sớm, tôi sẽ đóng cổng đăng ký vào Chủ nhật này (ngày 10 tháng 7) lúc nửa đêm theo giờ EDT. Vì vậy, nếu bạn chưa đăng ký mà vẫn muốn tham gia, hãy nhớ nhấp vào liên kết Paypal trước thời điểm đó nhé!

[3] **Đọc/Chơi trước buổi học**

[4] Nếu bạn chưa xem, bạn nên xem [video giới thiệu](http://gamebalanceconcepts.supercoolschool.com/classes/3076) của khoá học này trước khi đọc tiếp. Có thể bạn sẽ cần tạo tài khoản trên trang web đó, nhưng việc đăng ký để xem video giới thiệu là hoàn toàn miễn phí.

[5] **Chủ đề tuần này**

[6] Tuần này có lẽ sẽ khởi đầu hơi chậm đối với những bạn đã là nhà thiết kế game (game designer) giàu kinh nghiệm (hoặc những bạn đang nóng lòng đi sâu vào chi tiết). Thay vào đó, tôi muốn dùng tuần này chủ yếu để đưa mọi người vào tư duy của một nhà thiết kế game khi đứng trước một bài toán cân bằng (balance), đồng thời đặt ra một số thuật ngữ cơ bản để chúng ta có thể trao đổi chính xác về cân bằng game (game balance).

[7] Bạn có thể coi tuần này giống như một màn hướng dẫn (tutorial level). Độ khó và nhịp độ (pacing) của khoá học sẽ tăng dần trong các tuần tiếp theo.

[8] **Cân bằng game là gì?**

[9] Đáng lẽ tôi sẽ bắt đầu bằng câu hỏi “cân bằng game là gì?”, nhưng tôi đã trả lời nó trong video teaser rồi. Dù có phần đơn giản hoá quá mức, chúng ta có thể nói rằng cân bằng game chủ yếu là việc tìm ra những con số nào nên dùng trong một game.

[10] Điều này lập tức dẫn đến một câu hỏi: thế nếu một game chẳng có con số hay phép toán nào thì sao? Chẳng hạn, trò chơi sân trường *[Tag](http://en.wikipedia.org/wiki/Tag_%28game%29)* (đuổi bắt) không hề có con số nào. Liệu điều đó có nghĩa là khái niệm “cân bằng game” trở nên vô nghĩa khi áp dụng cho *Tag* không?

[11] Câu trả lời là *Tag* thực ra vẫn có các con số: mỗi người chơi có thể chạy nhanh đến đâu và chạy được bao lâu, khoảng cách giữa các người chơi với nhau là bao nhiêu, kích thước khu vực chơi ra sao, một người làm “người đi đuổi” (“it”) trong bao lâu. Chúng ta không thực sự theo dõi bất kỳ chỉ số nào trong số này vì *Tag* không phải là một môn thể thao chuyên nghiệp… nhưng nếu nó là một môn thể thao chuyên nghiệp, bạn cứ tin chắc là sẽ có đầy thẻ bài sưu tầm và trang web liệt kê đủ mọi loại con số về nó!

[12] Vậy nên, thực tế là mọi game đều có các con số (dù chúng bị ẩn đi hay ngầm định), và mục đích của những con số đó là mô tả trạng thái game (game state).

[13] **Làm sao biết một game có cân bằng hay không?**

[14] Biết được một game có cân bằng hay không chẳng phải lúc nào cũng là chuyện đơn giản. Chẳng hạn, *[Chess](http://en.wikipedia.org/wiki/Chess)* không hoàn toàn cân bằng: người ta quan sát thấy có [một lợi thế nhỏ khi đi trước](http://en.wikipedia.org/wiki/First-move_advantage_in_chess). Tuy nhiên, vẫn chưa ai chứng minh được dứt khoát liệu sự mất cân bằng (unbalanced) này là do cơ chế (tức là thực sự tồn tại một lợi thế chiến thuật/chiến lược chính đáng từ nước đi đầu tiên) hay do tâm lý (người chơi mặc định rằng có lợi thế đi trước, nên họ tự khiến bản thân chơi kém hơn khi đi sau). Điều thú vị là lợi thế đi trước này biến mất ở các trình độ kỹ năng thấp hơn; nó chỉ được quan sát thấy tại các giải đấu vô địch. Hãy nhớ rằng đây là một game đã được chơi, dưới hình thức này hay hình thức khác, suốt hàng nghìn năm. Vậy mà chúng ta *vẫn* chưa biết chính xác nó mất cân bằng *đến mức nào*!

[15] Trong trường hợp của *Chess*, trình độ kỹ năng người chơi càng cao thì game lại càng bộc lộ sự mất cân bằng. Trong một số trường hợp khác, mọi chuyện lại diễn ra theo chiều ngược lại, nơi những người chơi giỏi có thể *khắc phục* sự mất cân bằng cố hữu thông qua lối chơi khéo léo. Ví dụ, trong *[Settlers of Catan](http://en.wikipedia.org/wiki/Settlers_of_Catan)*, phần lớn trò chơi xoay quanh việc trao đổi tài nguyên (resource) với những người chơi khác. Nếu một người chơi có lợi thế nhỏ nhờ vị trí khởi đầu đẹp hơn, những người chơi còn lại có thể ngầm đồng ý đơn giản là không giao dịch với người đó trong một khoảng thời gian (hoặc chỉ đưa ra những giao dịch bất lợi cho người đó) cho đến khi các vị trí khởi đầu trở nên ngang bằng nhau. Điều này sẽ không xảy ra trong các ván chơi giải trí, vì người chơi không đủ khả năng nhận ra một lợi thế nhỏ ở đầu game; tuy nhiên, ở cấp độ giải đấu, người chơi sẽ có nhiều khả năng phát hiện ra sự mất cân bằng cố hữu trong game và hành động tương ứng.

[16] Nói ngắn gọn, cân bằng game không phải là một công việc dễ dàng hay hiển nhiên. (Nhưng chắc bạn cũng đã đoán ra điều đó rồi, xét việc tôi sắp nói liên tục suốt mười tuần liền về chủ đề này!)

[17] **Hướng tới một bộ thuật ngữ chuyên môn**

[18] Cũng giống như mùa hè năm ngoái, chúng ta cần định nghĩa một vài thuật ngữ then chốt sẽ được dùng xuyên suốt khi bàn về các dạng cân bằng khác nhau.

[19] *Tính tất định (Determinism)*

[20] Trong phạm vi khoá học này, tôi định nghĩa một game “tất định” (deterministic) là game mà nếu bạn bắt đầu từ một trạng thái game cho trước và thực hiện một hành động cụ thể, nó sẽ luôn tạo ra cùng một trạng thái game mới.

[21] *Chess*, *Go* và *Checkers* đều mang tính tất định. Bạn không bao giờ gặp tình huống đi một quân cờ, rồi do một cú tung xúc xắc (die) chiến đấu bất ngờ mà quân cờ đó bị lạc mất đâu đó trên đường đi, hay đại loại thế. (Trừ khi bạn đang chơi một biến thể bất tất định.)

[22] *Candyland* và *Chutes & Ladders* thì không mang tính tất định. Mỗi game đều có một cơ chế ngẫu nhiên (random) để di chuyển người chơi tiến về phía trước, nên bạn không bao giờ biết chắc lượt tới mình sẽ đi được bao xa.

[23] *Poker* cũng không mang tính tất định. Bạn có thể chơi nhiều ván mà trạng thái game nhìn bề ngoài có vẻ hoàn toàn giống nhau (bài trên tay bạn và tất cả các lá bài ngửa trên bàn đều y hệt), nhưng kết quả thực tế của ván bài có thể khác nhau vì bạn không bao giờ biết bài của đối thủ là gì.

[24] *Oẳn tù tì* (Rock-Paper-Scissors) không mang tính tất định, theo nghĩa một lượt ra tay bất kỳ (như Búa) đôi khi sẽ thắng, đôi khi thua, và đôi khi hoà, tuỳ thuộc vào việc đối thủ làm gì.

[25] Lưu ý rằng tất cả những game này đều có các yếu tố tất định. Ví dụ, một khi bạn đã tung xúc xắc trong *Chutes & Ladders*, theo bài trong *Poker*, hoặc ra tay trong *Oẳn tù tì*, thì việc phân định kết quả lượt chơi được thực hiện theo các luật chơi (rules) (mang tính tất định) của game. Nếu bạn ra Búa và đối thủ ra Bao, kết quả luôn luôn giống nhau.

[26] *Tính bất tất định (Non-determinism)*

[27] Trái ngược với game tất định là game bất tất định (non-deterministic). Cách dễ nhất để minh hoạ sự khác biệt này là so sánh tựa game thùng kinh điển *Pac-Man* với phần hậu bản của nó là *Ms. Pac-Man*.

[28] Bản *Pac-Man* gốc hoàn toàn mang tính tất định. Các con ma tuân theo một AI phụ thuộc thuần tuý vào trạng thái game hiện tại. Kết quả là, nếu bạn thực hiện theo một chuỗi thao tác tay cầm định sẵn ở một màn chơi nhất định, nó sẽ luôn tạo ra kết quả y hệt nhau, lần nào cũng vậy. Chính nhờ đặc tính tất định này mà một số người chơi đã tìm ra [các khuôn mẫu di chuyển](http://nrchapman.com/pacman/); trò chơi biến đổi từ một game rượt đuổi và bị rượt đuổi thành một game ghi nhớ và thực thi khuôn mẫu.

[29] Điều này rốt cuộc lại trở thành một vấn đề: các máy game thùng đòi hỏi người chơi trung bình chỉ chơi từ 3 phút trở xuống để đảm bảo sinh lời. Những người chơi theo khuôn mẫu có thể chơi hàng giờ liền. Trong *Ms. Pac-Man*, một yếu tố bất tất định đã được thêm vào: thỉnh thoảng các con ma sẽ chọn hướng đi một cách ngẫu nhiên. Nhờ đó, *Ms. Pac-Man* đã đưa trọng tâm lối chơi quay trở lại từ việc thực thi khuôn mẫu sang tư duy nhanh và phản xạ, và (ít nhất là ở cấp độ vô địch) hai tựa game này chơi khác nhau hoàn toàn.

[30] Tuy nhiên, nói như vậy không có nghĩa là game bất tất định lúc nào cũng “tốt hơn”. Hãy nhớ rằng *Chess* và *Go* là những game tất định đã được chơi suốt hàng nghìn năm; còn với tư cách là nhà thiết kế game ngày nay, chúng ta đã tự thấy mình may mắn lắm rồi nếu game của mình còn được chơi chỉ hai hay ba năm sau ngày phát hành. Vậy nên ý của tôi không phải là phương pháp này ưu việt hơn phương pháp kia, mà là cách phân tích cân bằng game cho game tất định sẽ khác với game bất tất định.

[31] Game tất định *về mặt lý thuyết* có thể được phân tích bằng cách vét cạn (brute-force), tức là bạn xem xét mọi nước đi khả dĩ và xác định nước đi tốt nhất. Số lượng nước đi cần cân nhắc có thể lớn đến mức (như với game *Go*) việc giải vét cạn là bất khả thi, nhưng ít nhất trong một số trường hợp (thường là các thế trận đầu game và cuối game), bạn vẫn có thể tính toán số liệu một chút để tìm ra những nước đi tối ưu.

[32] Game bất tất định không vận hành theo cách đó. Chúng đòi hỏi bạn phải sử dụng xác suất (probability) để tính ra *tỷ lệ* chiến thắng cho từng nước đi, với sự hiểu biết rằng bất kỳ lượt chơi cụ thể nào cũng có thể cho ra một kết quả thực tế khác.

[33] *Tính giải được (Solvability)*

[34] Điều này dẫn tới cuộc thảo luận về việc liệu một game có *giải được* (solvable) hay không. Nói chung, khi bảo một game là giải được, ý chúng ta là game đó có một hành động “tốt nhất” duy nhất, có thể biết trước tại bất kỳ thời điểm nào trong ván chơi, và người chơi có thể biết được nước đi đó là gì. Nói chung, chúng ta coi tính giải được là một đặc điểm không mong muốn trong một game. Nếu người chơi đã biết đâu là nước đi tốt nhất, họ sẽ không còn đưa ra quyết định thú vị nào nữa; mọi quyết định đều trở nên hiển nhiên.

[35] Nói vậy nhưng có rất nhiều dạng của tính giải được, và một số dạng không tệ bằng những dạng khác.

[36] *Tính giải được tầm thường (Trivial solvability)*

[37] Thông thường, khi chúng ta nói một game *giải được* theo nghĩa xấu, ý chúng ta là nó giải được *một cách tầm thường*: đó là một game mà trí óc con người có thể giải hoàn toàn trong thời gian thực. *Tic-Tac-Toe* là một ví dụ phổ biến cho điều này; trẻ nhỏ chưa giải được game sẽ thấy nó cuốn hút vô cùng, nhưng đến một lúc nào đó chúng tìm ra toàn bộ các hoán vị, giải xong game, và không còn thấy nó thú vị nữa.

[38] Chúng ta vẫn có thể bàn về sự cân bằng của những game giải được tầm thường. Ví dụ, nếu cả hai bên đều chơi tối ưu, chúng ta biết *Tic-Tac-Toe* sẽ kết thúc hoà, nên theo nghĩa này ta có thể nói game cân bằng.

[39] Tuy nhiên, ta cũng có thể nói rằng nếu xét mọi ván *Tic-Tac-Toe* có thể diễn ra, bạn sẽ thấy X có nhiều cách thắng hơn O, nên có thể nói nó mất cân bằng vì có lợi thế cho người đi trước (dù lợi thế đó có thể bị triệt tiêu nếu cả hai người chơi đều đánh tối ưu). Đây là kiểu cân nhắc về sự cân bằng đối với một game giải được tầm thường.

[40] *Tính giải được hoàn toàn về mặt lý thuyết (Theoretical complete solvability)*

[41] Có những game như *Chess* và *Go* về mặt lý thuyết là giải được, nhưng trên thực tế có quá nhiều hoán vị đến mức trí óc con người (và thậm chí cả máy tính) không thể giải toàn bộ game một cách thực tế. Đây là trường hợp các game tuy giải được nhưng vẫn thú vị, bởi độ phức tạp của chúng vượt quá năng lực giải của chúng ta.

[42] Rất khó để biết những game như thế này có cân bằng hay không, bởi vì chúng ta thực sự không biết lời giải và cũng không có phương tiện để giải nó. Chúng ta buộc phải dựa vào trực giác của nhà thiết kế game, ý kiến (đôi khi mâu thuẫn nhau) của các kỳ thủ chuyên nghiệp, hoặc số liệu thống kê (statistics) qua rất nhiều ván đấu ở giải vô địch, chỉ để đưa ra một phỏng đoán có cơ sở về việc liệu game có cân bằng không. (Một cách thiếu thực tế khác để cân bằng những game này là ngồi chờ máy tính đủ mạnh để giải chúng ngay trong đời chúng ta, dù biết rằng chuyện đó có thể xảy ra hoặc không.)

[43] *Giải các game bất tất định*

[44] Có thể bạn sẽ nghĩ rằng chỉ những game tất định mới giải được. Suy cho cùng, các game bất tất định có các yếu tố ngẫu nhiên hoặc chưa biết, nên lối chơi “tối ưu” không đảm bảo chiến thắng (hay thậm chí là một trận hoà). Tuy nhiên, tôi cho rằng game bất tất định vẫn có thể “giải được”, chỉ là “lời giải” trông sẽ rất khác: lời giải trong trường hợp này là một tập hợp các hành động giúp tối đa hoá xác suất chiến thắng của bạn.

[45] Trò chơi bài *Poker* là một ví dụ thú vị cho điều này. Bạn có một số thông tin về những lá bài trên tay mình và những lá bài đang lật trên bàn. Dựa trên thông tin này, hoàn toàn có thể tính ra chính xác tỷ lệ thắng với bộ bài của bạn, và thực tế là các tay chơi vô địch có thể tính nhẩm điều này ngay trong thời gian thực. Vì lẽ đó, mọi cú cược bạn đặt ra hoặc là tối ưu, hoặc là không. Chẳng hạn, nếu bạn tính được mình có cơ hội 50/50 để ăn pot $300, và bạn được yêu cầu bỏ ra $10 để theo tiếp, đó rõ ràng là một nước đi tối ưu cho bạn; nếu một nửa số lần bạn thua $10 và nửa còn lại bạn thắng $300, tính về lâu dài bạn sẽ có lãi. Trong trường hợp này, “lời giải” là đặt cược.

[46] Có thể bạn sẽ thắc mắc: nếu *Poker* giải được, điều gì ngăn nó trở thành một quá trình cày (grinding) nhàm chán nơi người chơi cứ bấm máy tính tính tỷ lệ rồi quyết định cược hay không dựa trên các con số? Dưới góc độ cân bằng game, một tình huống như vậy rất nguy hiểm: không chỉ người chơi đã biết nước đi tốt nhất là gì (khiến chỉ còn toàn quyết định hiển nhiên), mà đôi khi lối chơi tối ưu vẫn dẫn tới thất bại, tức là vô tình *trừng phạt* người chơi chỉ vì kỹ năng tính tỷ lệ xuất sắc của họ! Trong những game như thế này, bạn cần một cơ chế nào đó để vượt qua vấn đề tính giải được gây ức chế cho người chơi.

[47] Cách mà *Poker* làm được điều này, và cũng là lý do nó thú vị đến vậy, nằm ở chỗ người chơi có thể chọn chơi dưới mức tối ưu để hù bài (bluff). Hành vi của đối thủ có thể ảnh hưởng đến quyết định của bạn: nếu anh chàng ngồi đối diện đang cược rất hăng, liệu có phải vì anh ta có bài đẹp và biết điều gì đó bạn không biết? Hay anh ta chỉ dốt toán? Hay anh ta giỏi toán, đang cược lớn với một bộ bài thực chất chẳng thể thắng nổi, nhưng lại cố lừa bạn nghĩ rằng bài anh ta mạnh hơn thực tế? Yếu tố con người này *không* thể giải được, nhưng các khía cạnh giải được của trò chơi lại được dùng để cung cấp cơ sở cho người chơi, đó là lý do ở đẳng cấp cao nhất *Poker* là một trò chơi tâm lý chứ không phải toán học. Chính những yếu tố tâm lý này ngăn *Poker* biến thành một trò chơi thuần may rủi khi được chơi bởi những người có kỹ năng.

[48] *Giải các game bất bắc cầu (Intransitive)*

[49] Game *bất bắc cầu* là một cách nói hoa mỹ để chỉ “những game giống như *Oẳn tù tì*”. Vì kết quả phụ thuộc vào lựa chọn đồng thời giữa bạn và đối thủ, dường như không có nước đi nào là tối ưu, và do đó không có cách nào để giải nó. Nhưng thực ra game này *vẫn* giải được… chỉ là lời giải trông hơi khác so với các loại game khác.

[50] Lời giải của *Oẳn tù tì* là tỷ lệ 1:1:1, nghĩa là bạn nên ra mỗi loại với số lần xấp xỉ nhau. Nếu bạn ra một loại nhiều hơn các loại khác (chẳng hạn, bạn thích ra *Bao* hơn), đối thủ có thể ra thứ khắc chế lựa chọn ưa thích của bạn (*Kéo*) thường xuyên hơn, giúp họ thắng nhỉnh hơn mức trung bình một chút. Vậy nên nhìn chung, “lời giải” cho *RPS* là ra từng biểu tượng với tần suất ngang nhau về lâu dài.

[51] Giả sử chúng ta thay đổi luật chơi một chút: mỗi lần thắng bằng *Búa* được tính là hai trận thắng thay vì một. Khi đó chúng ta sẽ có một lời giải khác với các tỷ lệ không đều nhau. Có những phương pháp toán học để tính chính xác tỷ lệ mới này là bao nhiêu, và chúng ta sẽ bàn về cách làm đó ở phần sau của khoá học. Bạn có thể thấy điều này hữu ích, ví dụ, nếu bạn đang làm một game chiến thuật thời gian thực (RTS) với một số đơn vị mạnh hơn các loại đơn vị khác (theo kiểu bất bắc cầu), nhưng bạn muốn một số đơn vị nhất định trở nên hiếm và đặc biệt hơn trong lối chơi so với các đơn vị còn lại. Khi đó, bạn có thể thay đổi năng lực tương đối để khiến một số đơn vị hiệu quả hơn về chi phí (cost) hoặc mạnh hơn nói chung, và điều này đến lượt nó sẽ làm thay đổi tần suất xuất hiện tương đối của từng loại đơn vị (giả sử người chơi đánh tối ưu).

[52] *Thông tin hoàn hảo (Perfect information)*

[53] Một khái niệm liên quan đến tính giải được là mức độ sẵn có của thông tin. Trong một game có thông tin *hoàn hảo* (perfect) hay *đầy đủ* (complete), mọi người chơi đều biết toàn bộ các yếu tố của trạng thái game ở mọi thời điểm. *Chess* và *Go* là những ví dụ hiển nhiên.

[54] Khi đó, bạn có thể nhận ra rằng **bất kỳ game tất định nào có thông tin hoàn hảo thì *ít nhất* *về mặt lý thuyết*, đều hoàn toàn giải được**.

[55] Các game khác có mức độ thông tin *không đầy đủ* (incomplete) khác nhau, nghĩa là mỗi người chơi không biết toàn bộ trạng thái game. Các game bài như *Hearts* hay *Poker* hoạt động theo cách này; trong những game này, mỗi người chơi có thông tin đặc quyền (privileged information) nơi họ biết một số điều mà đối thủ không biết, và thực ra một phần của trò chơi là cố gắng suy đoán xem những người chơi khác đang biết thông tin gì. Riêng với *Hearts*, tổng hợp thông tin của tất cả người chơi chính là trạng thái game; nếu các người chơi gộp thông tin của mình lại, game sẽ trở thành có thông tin hoàn hảo.

[56] Lại có những game khác có thông tin bị giấu kín khỏi *tất cả* người chơi. Một ví dụ cho điều này là trò chơi bài *Rummy*. Trong game này, mọi người chơi đều biết những gì nằm trong chồng bài bỏ (thông tin chung), mỗi người chơi biết những gì có trên tay mình nhưng không biết bài trên tay người khác (thông tin đặc quyền), và không người chơi nào biết những lá bài nào còn lại trong chồng bài rút hay thứ tự sắp xếp của chúng (thông tin ẩn).

[57] Các game thẻ bài sưu tầm như *Magic: the Gathering* còn mang đến thêm nhiều lớp thông tin đặc quyền nữa, bởi người chơi có một số thông tin đặc quyền về không gian khả năng (possibility space) của game. Cụ thể, mỗi người chơi biết thành phần các lá bài trong bộ bài của chính mình, nhưng không biết của đối thủ, dù không ai biết chính xác thứ tự các lá bài trong chồng bài rút của bản thân. Thú vị hơn nữa, có một số lá bài có thể cho bạn một lượng thông tin giới hạn về tất cả những thứ này (chẳng hạn những lá bài cho phép bạn nhìn trộm bài trên tay hoặc bộ bài của đối thủ), và một phần thử thách của việc xây dựng bộ bài là quyết định xem việc thu thập thông tin quan trọng đến đâu so với việc thực sự tấn công hay phòng thủ.

[58] *Tính đối xứng (Symmetry)*

[59] Một khái niệm khác tác động đến cân bằng game là việc một game mang tính *đối xứng* (symmetric) hay *bất đối xứng* (asymmetric). Game đối xứng là những game mà tất cả người chơi đều có vị trí khởi đầu giống hệt nhau và cùng chung luật chơi. *Chess* *gần như* đối xứng, ngoại trừ cái chi tiết nhỏ đầy phiền toái là quân Trắng được đi trước.

[60] Bạn có thể làm cho *Chess* trở nên đối xứng bằng cách thay đổi luật chơi không? Có: ví dụ, nếu cả hai người chơi cùng viết nước đi của mình ra một cách đồng thời, rồi cùng lật lên và giải quyết các nước đi đó cùng lúc, trò chơi sẽ hoàn toàn đối xứng (và thực tế có những biến thể đi theo hướng này). Lưu ý rằng trong trường hợp này, tính đối xứng đòi hỏi thêm độ phức tạp; bạn cần bổ sung luật để xử lý những trường hợp hai quân cờ cùng di chuyển vào hoặc đi xuyên qua cùng một ô, hoặc khi một quân cờ đi vào một ô đúng lúc quân cờ khác vừa rời khỏi ô đó.

[61] Xét ở một khía cạnh nào đó, bạn có thể nói rằng các game đối xứng hoàn hảo sẽ tự động cân bằng. Ít nhất thì bạn cũng biết rằng không người chơi nào có lợi thế hay bất lợi ngay từ đầu, vì họ có vị trí khởi đầu giống hệt nhau. Tuy nhiên, riêng tính đối xứng không đảm bảo rằng các *đối tượng trong game* hay các *chiến lược* bên trong game được cân bằng; vẫn có thể tồn tại những quân cờ nhất định mạnh hơn hẳn những quân khác, hoặc những chiến lược nhất định rõ ràng là tối ưu, và tính đối xứng không hề thay đổi điều đó. Vì vậy, tính đối xứng hoàn hảo không phải là một “lối thoát dễ dàng” để các nhà thiết kế tạo ra một game cân bằng.

[62] *Metagame*

[63] Thuật ngữ *metagame* có nghĩa đen là “trò chơi bao quanh trò chơi” và nhìn chung dùng để chỉ những việc người chơi làm khi họ không trực tiếp chơi game, nhưng hành động của họ vẫn ảnh hưởng đến cơ hội chiến thắng trong ván đấu tiếp theo. Các game thẻ bài giao dịch (TCG) như *Magic: the Gathering* là một ví dụ rõ ràng cho điều này: giữa các ván đấu, người chơi xây dựng bộ bài, và những lá bài trong bộ bài đó ảnh hưởng đến khả năng chiến thắng của họ. Một ví dụ khác là *Poker* ở đẳng cấp vô địch hay thậm chí các giải đấu *Oẳn tù tì* tầm cỡ thế giới, nơi người chơi phân tích những hành vi và chiến lược phổ biến của đối thủ. Thể thao chuyên nghiệp cũng có đủ thứ diễn ra giữa các trận đấu: tuyển trạch, tuyển quân (draft), trao đổi cầu thủ, tập luyện, vân vân.

[64] Đối với những game có yếu tố metagame mạnh, sự cân bằng của metagame là một yếu tố quan trọng cần cân nhắc. Ngay cả khi bản thân game đã cân bằng, một sự mất cân bằng ở metagame vẫn có thể phá huỷ sự cân bằng của game. Thể thao chuyên nghiệp là một ví dụ tuyệt vời. Dưới đây là một vòng phản hồi dương (positive feedback loop) vốn có trong bất kỳ môn thể thao chuyên nghiệp nào: các đội thắng nhiều trận hơn sẽ kiếm được nhiều tiền hơn; nhiều tiền hơn giúp họ thu hút được những cầu thủ giỏi hơn, và điều đó lại càng làm tăng cơ hội thắng nhiều trận hơn nữa. (Xin lỗi những ai sống ở New York nhé, nhưng đây chính là lý do tất cả mọi người khác đều ghét đội Yankees.)

[65] Các môn thể thao khác có sẵn những cơ chế metagame để kiểm soát vòng phản hồi dương này. Bóng bầu dục Mỹ bao gồm các cơ chế sau:

- [66] Tuyển quân (Draft). Khi một loạt cầu thủ rời đội cũ để được các đội khác chọn về, đội yếu nhất sẽ được quyền chọn trước tiên. Nhờ đó, những đội yếu nhất sẽ chiêu mộ được những cầu thủ mạnh nhất mỗi năm.
- [67] Trần lương (Salary cap). Nếu có một giới hạn cho số tiền mà các cầu thủ có thể kiếm được, điều này ngăn một đội duy nhất có thể vung tiền vô hạn để giải quyết vấn đề. Ngay cả những đội yếu hơn cũng có khả năng trả mức lương tối đa cho một vài cầu thủ của mình.
- [68] Giới hạn cầu thủ. Mỗi đội chỉ được phép có một số lượng cầu thủ hữu hạn; một đội mạnh không thể cứ thế sở hữu nguồn nhân tài vô hạn.

[69] Những cơ chế metagame này không hề tuỳ tiện hay ngẫu nhiên. Chúng được đặt ra có chủ đích bởi những người am hiểu về cân bằng game, và đó là một phần lý do vì sao vào bất kỳ ngày Chủ nhật nào, đội yếu nhất giải NFL cũng có khả năng đánh bại đội mạnh nhất.

[70] Từ đây, có thể bạn sẽ nghĩ rằng chỉnh sửa metagame là một cách tuyệt vời để cân bằng game. Các game thẻ bài giao dịch mang lại hai ví dụ cho thấy chiến thuật này thất bại ở đâu.

[71] Đầu tiên, hãy quay lại những ngày đầu của *Magic: the Gathering*. Một số lá bài hiếm hơn những lá khác. Vì thế, một số lá bài hiếm rốt cuộc lại mạnh vượt trội hoàn toàn so với các lá bài phổ thông tương ứng. Rõ ràng Richard Garfield từng nghĩ rằng bản thân độ hiếm là một cách để cân bằng game. (Nói cho công bằng thì vào thời điểm đó, đây không phải là một giả định vô lý. Ông không thể nào biết trước được rằng sẽ có những người sẵn sàng chi hàng nghìn đô la mua bài chỉ để sưu tầm đủ bộ bài hiếm, cũng như ông không biết rằng người chơi phần lớn sẽ phớt lờ luật “ante” — đặt cược bài — vốn đóng vai trò như một yếu tố cân bằng bổ sung.) Ngày nay, các nhà thiết kế game thẻ bài giao dịch đã ý thức rõ hơn về vấn đề này; dù thỉnh thoảng người ta vẫn bắt gặp những game theo kiểu “càng hiếm = càng mạnh”, người chơi (thật may mắn) đã ít chịu đựng những trò lố kiểu đó hơn nhiều.

[72] Thứ hai, các game TCG có một vấn đề mà game điện tử không gặp phải: một khi một bộ bài đã được phát hành, sẽ là quá muộn để sửa nó bằng một bản “vá” (patch) nếu phát hiện ra một sự mất cân bằng nghiêm trọng nào đó. Trong những trường hợp cực đoan, họ có thể hạn chế hoặc cấm hẳn một lá bài, hoặc ban hành một dạng đính chính luật (errata), nhưng trong hầu hết trường hợp điều này không thực tế; các nhà thiết kế đành bó tay. Thỉnh thoảng bạn có thể thấy một nhà thiết kế cố gắng cân bằng một lá bài quá mạnh (overpowered) ở bộ trước bằng cách tạo ra một “lá khắc chế” (counter-card) trong bộ tiếp theo. Đây là một giải pháp ở tầng metagame: nếu mọi bộ bài thi đấu đều dùng Lá bài X, thì một Lá bài Y mới có tác dụng trừng phạt đối thủ khi họ đánh Lá bài X sẽ mang đến cho người chơi một lựa chọn metagame mới… nhưng nếu Lá bài Y chẳng có tác dụng nào khác, nó chỉ hữu ích trong bối cảnh của metagame mà thôi. Về cơ bản, điều này biến metagame thành trò Búa (bộ bài thống trị) – Bao (bộ bài có lá khắc chế) – Kéo (mọi bộ bài còn lại). Kiểu này có thể khá hơn một metagame chỉ có duy nhất một chiến lược trội (dominant strategy), nhưng cũng chẳng khá hơn bao nhiêu, và nó chủ yếu đẩy trọng tâm từ việc thực sự chơi game sang metagame: bạn thà cứ lật bộ bài của mình cho đối thủ xem rồi phân định thắng thua luôn cho xong.

[73] Phải thừa nhận đây là một ví dụ cực đoan, và vẫn có những cách khác để xử lý một sự mất cân bằng kiểu này. Lá khắc chế có thể có thêm các hiệu ứng hữu ích khác. Toàn bộ game có thể được thiết kế sao cho những lựa chọn của người chơi *trong lúc* chơi đóng góp rất lớn vào kết quả, khi đó bộ bài thiên về việc định hình phong cách chơi của bạn hơn là một chiến lược cố định. Dẫu vậy, một số game từng đi xa đến mức in hẳn một lá bài ghi rằng “Khi đối thủ của bạn đánh \[tên một lá bài cụ thể\], \[một chuyện cực kỳ tồi tệ sẽ xảy ra với họ\]” mà chẳng có hiệu ứng nào khác, nên tôi thấy chuyện này rất đáng để nhắc tới.

[74] *Cân bằng game so với cân bằng metagame*

[75] Trong thể thao chuyên nghiệp, các giải pháp chỉnh sửa metagame giúp trò chơi cân bằng hơn. Trong các game TCG, các giải pháp chỉnh sửa metagame lại giống như một kiểu chắp vá. Tại sao lại có sự khác biệt này?

[76] Lý do là trong thể thao, sự mất cân bằng vốn dĩ tồn tại ngay từ đầu ở metagame, nên một giải pháp ở tầng metagame cho sự mất cân bằng này là hoàn toàn phù hợp. Trong các game TCG, sự mất cân bằng lại nằm ở các cơ chế game hoặc các đối tượng cụ thể trong game (tức là từng lá bài riêng lẻ); những sự mất cân bằng metagame phát sinh từ đó chỉ là triệu chứng chứ không phải nguyên nhân gốc rễ. Hệ quả là một giải pháp metagame dành cho TCG chỉ là cách đối phó với triệu chứng, trong khi vấn đề ban đầu vẫn tiếp tục tồn tại mà không được kiểm soát.

[77] Bài học ở đây là một vấn đề cân bằng game ở một bộ phận nào đó có thể lan truyền và biểu hiện ra ở những khu vực khác, vì vậy những vấn đề bạn nhìn thấy trong quá trình playtest không phải lúc nào cũng là thứ thực sự cần sửa. Khi bạn phát hiện ra một sự mất cân bằng, trước khi vội vàng đắp một cách sửa lên nó, hãy tự hỏi *tại sao* sự mất cân bằng này thực sự xảy ra, điều gì thực sự gây ra nó… rồi tiếp tục hỏi điều gì gây ra chuyện đó, và điều gì gây ra *chuyện đó* nữa, cứ thế đào sâu hết mức có thể.

[78] **Cân bằng game thật dễ dàng, dành cho người lười**

[79] Mỗi tuần, tôi sẽ cố gắng để lại cho bạn một vài việc bạn có thể làm *ngay lúc này* để cải thiện sự cân bằng cho game bạn đang thực hiện, cùng với một ít “bài tập về nhà” giúp bạn rèn luyện kỹ năng. Vì tuần này chúng ta chỉ mới bàn về các thuật ngữ (tính đối xứng, tính tất định, tính giải được, thông tin hoàn hảo và metagame), nên chưa có nhiều việc để làm; thay vào đó, tôi sẽ bắt đầu bằng việc nói về những gì *không* nên làm.

[80] Nếu bạn đang gặp khó khăn trong việc cân bằng một game, cách dễ nhất để giải quyết là để chính người chơi làm thay cho bạn. Một cách để làm điều đó là dùng cơ chế đấu giá. Xin lưu ý rằng không có gì sai với đấu giá với tư cách là một cơ chế game — chúng thường rất lôi cuốn và hào hứng — nhưng chúng có thể bị dùng như một cái nạng để che đậy sự mất cân bằng của game, và bạn cần phải cẩn trọng với điều đó.

[81] Để tôi lấy một ví dụ về cách thức hoạt động của chuyện này. Giả sử bạn là một nhà thiết kế tại Blizzard đang làm *Warcraft IV*, và bạn có một game hai người chơi giữa Orcs đấu với Humans mà bạn muốn cân bằng, nhưng bạn nghĩ phe Orcs mạnh hơn phe Humans một chút (không nhiều lắm). Bạn quyết định cách tốt nhất để cân bằng điều này là giảm tài nguyên khởi đầu của phe Orcs; nếu phe Humans bắt đầu với, chẳng hạn, 100 Gold… thì có lẽ phe Orcs nên bắt đầu với ít hơn một chút. Ít hơn bao nhiêu? Chà, đó chính là cốt lõi của cân bằng game, nhưng bạn lại chẳng biết ít hơn bao nhiêu cả.

[82] Đây là một giải pháp: bắt người chơi dùng lượng Gold khởi đầu của mình để đấu giá giành quyền cầm phe Orcs vào đầu trận. Ai trả giá cao nhất sẽ bị trừ số Gold đã đặt; người chơi còn lại bắt đầu với đủ 100 Gold và cầm phe Humans yếu hơn. Dần dần, người chơi sẽ đạt đến sự đồng thuận và bắt đầu trả giá quanh cùng một mức Gold, và điều này sẽ làm mọi thứ cân bằng. Tôi gọi đây là kiểu thiết kế lười biếng bởi vì thực sự *có* một đáp án đúng ở đây, nhưng thay vì chịu khó tự mình tìm ra nó, bạn lại đẩy gánh nặng đó sang cho người chơi và bắt họ cân bằng game thay mình.

[83] Lưu ý rằng cách này thực ra có thể là một công cụ tuyệt vời trong giai đoạn *playtest*. Bạn cứ thoải mái thêm một màn đấu giá trong trường hợp như thế này, để những người thử nghiệm tự đi đến đồng thuận xem một thứ đáng giá bao nhiêu, rồi cứ thế định chi phí tương ứng cho nó trong phiên bản cuối cùng (mà không cần giữ lại phần đấu giá).

[84] Dưới đây là một cách khác để đẩy việc cân bằng game sang cho người chơi: trong một game nhiều người chơi theo thể thức hỗn chiến tự do (free-for-all), hãy đưa vào các cơ chế cho phép người chơi dễ dàng hội đồng người đang dẫn đầu. Bằng cách đó, nếu một người chơi phát hiện ra sự mất cân bằng trong game, những người chơi khác có thể hợp sức kéo họ xuống. Tất nhiên, điều này kéo theo những vấn đề lối chơi khác. Người chơi có thể “giấu bài” (sandbag — tức là *cố tình* chơi dưới sức) để tránh gây quá nhiều chú ý. Những người chơi giỏi (ngay cả khi không lợi dụng lỗ hổng luật chơi) có thể cảm thấy mình bị những người khác trừng phạt chỉ vì chơi hay. Cơ chế “đánh hội đồng người dẫn đầu” (kill-the-leader) đóng vai trò như một vòng phản hồi âm (negative feedback loop) rất mạnh, mà phản hồi âm lại kéo theo nhiều hệ quả khác: ván chơi có xu hướng kéo dài hơn, kỹ năng đầu game không còn quan trọng bằng cuối game, và một số người chơi có thể cảm thấy kết quả trận đấu bị quyết định bởi khả năng “tàng hình” không gây chú ý hơn là kỹ năng chơi game thực sự của họ. Một lần nữa, bản thân việc cho phép người chơi liên minh chống lại nhau không có gì sai… nhưng làm vậy với mục đích *duy nhất* là để người chơi tự xử lý hậu quả từ kỹ năng thiết kế và cân bằng yếu kém của bạn thì không nên là giải pháp đầu tiên và duy nhất.

[85] Được rồi, vậy có việc gì bạn *có thể* làm ngay lúc này để cải thiện sự cân bằng của một game bạn đang làm không? Tôi cho rằng hãy kiểm tra lại game của mình xem liệu bạn có đang dùng người chơi làm cái nạng cân bằng game hay không (thông qua đấu giá, cơ chế đánh hội đồng người dẫn đầu, hay các cơ chế tương tự). Hãy thử tháo bỏ cái nạng đó ra và xem chuyện gì xảy ra. Có thể bạn sẽ phát hiện ra những cơ chế này đang che lấp những sự mất cân bằng của game, vốn sẽ lộ rõ hơn khi chúng bị gỡ bỏ. Khi tìm ra được những điểm mất cân bằng thực sự từng bị che khuất, bạn có thể sửa chúng và làm cho game vững chắc hơn. (Sau đó, bạn luôn có thể thêm lại cơ chế đấu giá hay đánh hội đồng người dẫn đầu nếu chúng thực sự quan trọng với lối chơi.)

[86] **Bài tập về nhà**

[87] Tôi xin mạnh dạn đoán rằng nếu bạn đang đọc những dòng này, có lẽ bạn đang chơi ít nhất một game nào đó vào thời gian rảnh. Nếu bạn làm việc trong ngành game với vai trò nhà thiết kế, có thể bạn còn đang chơi game ngay trong giờ làm việc để nghiên cứu. Cũng có thể bạn có dịp xem người khác chơi, hoặc là khi playtest chính game của bạn, hoặc là trên truyền hình (chẳng hạn xem một chương trình trò chơi truyền hình hay một trận đấu thể thao chuyên nghiệp).

[88] Khi bạn chơi (hoặc xem) những game này trong tuần này, đừng chỉ chơi/xem cho vui. Thay vào đó, hãy suy nghĩ về các hành động diễn ra trong game và tự hỏi xem liệu bạn có nghĩ game đó cân bằng hay không. Tại sao bạn lại nghĩ vậy? Nếu bạn cảm thấy nó không cân bằng, sự mất cân bằng nằm ở đâu? Nguyên nhân gốc rễ của những sự mất cân bằng đó là gì, và bạn sẽ thay đổi chúng ra sao nếu muốn khắc phục? Hãy ghi chép lại suy nghĩ của mình nếu điều đó giúp ích.

[89] Mục đích của việc này không phải là để thực sự cải thiện tựa game bạn đang quan sát, mà là để giúp bạn rèn luyện tư duy phản biện về cân bằng game. Về mặt cảm xúc, việc tìm ra vấn đề trong game của người khác dễ hơn nhiều so với game của chính mình (dù *quy trình* thực tế là hoàn toàn giống nhau), vậy nên hãy bắt đầu bằng việc quan sát sự cân bằng hay mất cân bằng trong game của người khác trước nhé.
