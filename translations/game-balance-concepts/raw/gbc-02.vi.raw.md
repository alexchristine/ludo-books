=== FILE gbc-02 ===

<<<LEVEL 01>>>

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
