# Level 16: Cân bằng game

Nguyên tác: *Game Design Concepts*, Level 16: Game Balance, Ian Schreiber, 2009. https://gamedesignconcepts.wordpress.com/2009/08/20/level-16-game-balance/ · Giấy phép CC BY 3.0. Bản dịch tiếng Việt: Ludo School (Gemini dịch, Claude đối chiếu và biên tập), cùng giấy phép CC BY 3.0.

[1] Khi các game thủ kỳ cựu hoặc các nhà thiết kế game chơi một game nào đó, nếu họ thắng quá dễ hoặc thua quá thảm, họ thường sẽ nhận xét về sự **cân bằng** của game. Thuật ngữ này rất quan trọng, nhưng tôi e rằng nó đang bị lạm dụng. Cũng giống như từ "vui" (fun), có nhiều loại cân bằng khác nhau, và việc hiểu cân bằng game là gì cũng như tại sao nó lại quan trọng chính là nội dung chúng ta sẽ tìm hiểu hôm nay.

[2] Tại sao đến tận bây giờ chúng ta mới đề cập đến vấn đề này mà không phải sớm hơn (chẳng hạn như ngay từ lúc *bắt đầu* Dự án Thiết kế)? Như đã nói trước đó, việc cân bằng game tốt nhất nên để lại *sau khi* bạn đã có một bộ cơ chế cốt lõi ưng ý. Cân bằng một game mà bản thân nó còn chưa đáp ứng được các mục tiêu thiết kế chỉ là sự lãng phí thời gian, và khi bạn thay đổi các cơ chế cốt lõi, bạn sẽ lại phải cân bằng game từ đầu. Vậy nên chúng ta có mặt ở đây, với một sản phẩm đang hoàn thiện đã sống sót qua nhiều vòng playtest, và đã đến lúc đưa nó lên một tầm cao mới.

[3] ## Về tiến độ của khoá học này

[4] Đến thời điểm này, qua các bình luận và một số bài đăng trên diễn đàn, tôi nhận thấy nhiều bạn đang bị chậm tiến độ. Xin nhắc lại rằng khoá học này đi với tốc độ khá nhanh, và tôi hiểu nhiều người tham gia có thể không có thời gian để dồn một trăm phần trăm sức lực vào đây. Về mặt tích cực, phần playtest trong quá trình thiết kế game có thể diễn ra nhanh hoặc chậm tuỳ ý; đối với các dự án làm vì đam mê cá nhân của bạn, thời gian có thể không quá gắt gao, vì vậy bạn cứ tiếp tục theo đuổi theo nhịp độ riêng của mình.

[5] Nếu bạn vẫn theo kịp lịch trình thì thật tuyệt. Nếu bạn thấy việc tổ chức các buổi playtest và chỉnh sửa game tốn quá nhiều thời gian, gợi ý của tôi là bạn hãy làm ngay khi có thể, rồi tiếp tục theo dõi phần còn lại của khoá học chậm hơn lịch trình một chút. Tôi sẽ không gỡ bỏ nội dung này trong thời gian tới đâu, nên nó sẽ kiên nhẫn chờ bạn. Phần còn lại của khoá học sẽ tập trung vào Dự án Thiết kế và sẽ không có thêm bài chơi về nhà nào khác làm bạn phân tâm nữa.

[6] Tuy nhiên, tôi khuyên bạn nên cố gắng đọc kịp các bài đọc trên blog này nếu có thời gian. Điều này sẽ giúp bạn hình dung được những gì cần lưu ý trong dự án của mình khi nhìn về phía trước, và tôi cũng có thể đăng các thông báo tại đây mà tôi muốn bạn nắm được.

[7] ## Bài đọc

[8] Hôm nay không có bài đọc bổ sung nào. Ngay trong bài viết blog này đã có rất nhiều tài liệu rồi.

[9] ## Cân bằng game là gì?

[10] Trong một game hai người chơi, nói rằng game đó "cân bằng" thường có nghĩa là người chơi này không có lợi thế bất công nào so với người chơi kia. Nhưng chúng ta cũng nghe thấy thuật ngữ này được dùng cho các game chơi đơn, nơi không có đối thủ nào khác ngoài chính bản thân game, và bất kỳ "lợi thế bất công" nào mà game có thể sở hữu thực chất chỉ được coi là một thử thách. Và rồi chúng ta có thể nói về từng lá bài riêng lẻ trong một game như *Magic: the Gathering* là "cân bằng" ngay cả khi mọi người chơi đều có quyền tiếp cận lá bài đó, nên nó không mang lại lợi thế cho riêng cá nhân nào. Chuyện gì đang xảy ra ở đây vậy?

[11] Theo kinh nghiệm của tôi, khi nói về "cân bằng game", chúng ta thường đang nói đến một trong bốn điều sau. Ngữ cảnh thường sẽ làm rõ chúng ta đang nói đến điều nào:

[12] - Trong các game chơi đơn, chúng ta dùng từ "cân bằng" để mô tả liệu mức độ thử thách có phù hợp với đối tượng người chơi hay không;

[13] - Trong các game nhiều người chơi có tính **bất đối xứng** (tức là nơi người chơi không bắt đầu với vị trí và tài nguyên giống hệt nhau), chúng ta dùng từ "cân bằng" để mô tả liệu một vị trí xuất phát nào đó có dễ giành chiến thắng hơn vị trí khác hay không.

[14] - Trong nội bộ một game, nếu có nhiều chiến thuật hoặc con đường dẫn đến chiến thắng có thể đi theo, chúng ta dùng từ "cân bằng" để mô tả liệu việc đi theo chiến thuật này có tốt hơn hay tệ hơn so với đi theo chiến thuật khác.

[15] - Trong một hệ thống có nhiều đối tượng game tương tự nhau (như các lá bài trong trading-card game, vũ khí trong game nhập vai, v.v.), chúng ta dùng từ "cân bằng" để mô tả chính các đối tượng đó, cụ thể là liệu các đối tượng khác nhau có cùng tỷ lệ chi phí/lợi ích hay không.

[16] Hãy cùng xem xét kỹ hơn từng khía cạnh này, và sau đó chúng ta sẽ điểm qua một số kỹ thuật thực tế để cân bằng game của bạn.

[17] ## Cân bằng trong game chơi đơn

[18] *Trong các game chơi đơn, chúng ta dùng từ "cân bằng" để mô tả liệu mức độ thử thách có phù hợp với đối tượng người chơi hay không.*

[19] Lưu ý rằng, chỉ bằng cách chơi game và tích luỹ kinh nghiệm với nó, đối tượng người chơi của bạn cuối cùng sẽ trở nên thành thạo hơn. Đây là một lý do tại sao các màn chơi sau của video game thường khó hơn các màn chơi đầu. (Hãy nhớ lại rằng một lý do khác là để lối chơi khớp với sự căng thẳng kịch tính trong cốt truyện.) Sự thay đổi độ khó theo thời gian trong một game duy nhất có một tên gọi: chúng ta gọi đó là **nhịp độ** (pacing).

[20] Có một vấn đề hiển nhiên ở đây mà các nhà thiết kế game chúng ta phải đối mặt: làm sao chúng ta biết mức độ thử thách như thế nào là "phù hợp"? Chắc chắn rồi, chúng ta có thể nói rằng một game logic/giải đố dành cho người lớn có lẽ sẽ khó hơn một game tương tự dành cho trẻ nhỏ, nhưng ngoài điều đó ra… làm sao chúng ta biết được thế nào là quá dễ hay quá khó? Câu trả lời hiển nhiên là: playtest!

[21] Tuy nhiên, lại có một vấn đề khác: không phải tất cả người chơi đều giống hệt nhau. Ngay cả trong một nhóm đối tượng mục tiêu hẹp, trình độ người chơi cũng phân bố theo hình chuông (bell curve), với một số ít người có kỹ năng rất cao và một số ít ở thái cực ngược lại. Trong các buổi playtest của bạn, làm sao bạn biết những người playtest của mình nằm ở đâu trên đường cong hình chuông đó? Nếu bạn mới bắt đầu, điều lý tưởng nhất cần làm là sử dụng *thật nhiều* người playtest. Khi bạn có hàng chục hoặc hàng trăm người đưa ra phản hồi về game của mình, bạn có thể hình dung khá rõ về các khoảng trình độ tổng thể. Khi tích luỹ thêm kinh nghiệm làm nhà thiết kế game, bạn sẽ cảm nhận tốt hơn về đối tượng người chơi của mình, và bạn sẽ cần ngày càng ít người playtest hơn mà vẫn thu được kết quả tốt tương tự. (Nếu bạn mới bắt đầu nhưng không có thời gian hoặc nguồn lực để tổ chức nhiều buổi playtest, đôi khi bạn có thể "chữa cháy" nếu phần nào biết được những người playtest của mình nằm ở đâu trên đường cong đó. Họ tự đánh giá kỹ năng của mình ở mức trên trung bình hay dưới trung bình, so với nhóm người chơi mục tiêu mà bạn đang làm game hướng tới?)

[22] Ngay cả khi bạn đã nắm khá rõ cách điều chỉnh độ khó của game và biết đối tượng mục tiêu của mình nằm ở đâu, bạn sẽ chọn mức độ thử thách nào khi đối tượng người chơi rất đa dạng? Dù bạn làm gì đi nữa, game của bạn vẫn sẽ quá khó đối với một số người và quá dễ đối với những người khác, vì vậy đây có vẻ là một tình huống tiến thoái lưỡng nan. Nếu bắt buộc phải chọn một mức thử thách duy nhất, một quy tắc ngón tay cái là hãy nhắm vào phần giữa của đường cong, vì bằng cách đó bạn sẽ tiếp cận được nhiều người nhất (lượng khán giả rộng nhất có thể). Một cách khác để giải quyết vấn đề này là cung cấp sự hỗ trợ cho những người ở hai đầu mút của đường cong, bằng cách sử dụng nhiều mức độ khó, cơ chế chấp (handicaps), hoặc các bộ luật chơi thay thế để làm cho mọi thứ dễ hơn hoặc khó hơn.

[23] ## Cân bằng trong game bất đối xứng

[24] *Trong các game nhiều người chơi có tính bất đối xứng (tức là nơi người chơi không bắt đầu với vị trí và tài nguyên giống hệt nhau), chúng ta dùng từ "cân bằng" để mô tả liệu một vị trí xuất phát nào đó có dễ giành chiến thắng hơn vị trí khác hay không.*

[25] Những game đối xứng thực sự rất hiếm. Chúng ta thường nghĩ các game kinh điển như cờ vua và cờ vây là đối xứng, vì mỗi người chơi bắt đầu với bộ quân cờ giống nhau và chơi theo cùng một luật chơi, nhưng vẫn có một sự bất đối xứng: một người chơi được đi trước! Nếu bạn chỉnh sửa cờ vua sao cho cả hai người chơi bí mật viết nước đi của mình ra một mảnh giấy và sau đó các nước đi được thực hiện đồng thời, nó sẽ trở nên đối xứng hoàn toàn (và cách chơi sẽ rất khác).

[26] Điều này gợi ra một câu hỏi thú vị: nếu game của bạn *có* tính đối xứng, bạn có cần phải lo lắng về cân bằng game chút nào không? Rốt cuộc thì cả hai người chơi đều bắt đầu với tài nguyên và vị trí xuất phát giống hệt nhau, nên theo định nghĩa, không người chơi nào có thể có lợi thế bất công. Điều này đúng, nhưng nhà thiết kế vẫn phải cân nhắc các loại cân bằng khác, đặc biệt là liệu có tồn tại một chiến thuật thống trị (dominant strategy) hay không. Chỉ đơn giản làm cho tất cả người chơi bình đẳng không giúp bạn thoát khỏi trách nhiệm này đâu.

[27] Ngay cả khi game của bạn bất đối xứng, tại sao lại phải bận tâm cân bằng nó? Câu trả lời đơn giản là người chơi thường kỳ vọng rằng một game sẽ không tự động trao lợi thế hay bất lợi cho những người chơi nhất định, khi mọi yếu tố khác đều ngang nhau. (Bạn có thể phá cách với điều này. Ví dụ, card game *The Great Dalmutti* cố tình đặt người chơi vào các vai trò bất bình đẳng như một cách cho thấy cuộc sống vốn không công bằng; nhưng đó là một phần của game, và phần hướng dẫn cũng như cơ chế đã nỗ lực rất nhiều để thiết lập kỳ vọng của người chơi cho phù hợp. Còn nếu game của bạn không phá vỡ quy tắc này với một chủ đích cụ thể, bạn nên nghĩ cách làm cho nó cân bằng nhất có thể.)

[28] Các game bất đối xứng, một cách tự nhiên, sẽ khó cân bằng hơn. Game càng bất đối xứng thì càng phải được playtest kỹ lưỡng hơn. Một trong những cách dễ nhất để kiểm chứng loại cân bằng này là tìm cách quy đổi tài nguyên của mỗi người chơi với nhau. Nếu bạn xác định được rằng trong quá trình chơi, một quả Táo luôn có giá trị bằng đúng hai quả Cam, thì người chơi bắt đầu game với một quả Táo sẽ cân bằng với người chơi bắt đầu với hai quả Cam.

[29] Đôi khi, người chơi khác nhau đến mức không thể so sánh trực tiếp được. Một số game không chỉ cho người chơi tài nguyên và vị trí xuất phát khác nhau, mà còn áp dụng luật chơi khác nhau. Một số người chơi có thể có quyền tiếp cận độc quyền với một số tài nguyên hoặc kỹ năng nhất định. Một kiểu bất đối xứng phổ biến trong game là giao cho người chơi những mục tiêu khác nhau và xung đột lẫn nhau (ví dụ, mục tiêu của một đội là sống sót qua một số lượt nhất định và mục tiêu của đội kia là tiêu diệt đội thứ nhất trước khi hết số lượt đó). Càng khó thực hiện các phép so sánh trực tiếp giữa những người chơi, bạn càng phải playtest nhiều hơn để bù đắp.

[30] ## Cân bằng giữa các chiến thuật trong một game

[31] *Trong nội bộ một game, nếu có nhiều chiến thuật hoặc con đường dẫn đến chiến thắng có thể đi theo, chúng ta dùng từ "cân bằng" để mô tả liệu việc đi theo chiến thuật này có tốt hơn hay tệ hơn so với đi theo chiến thuật khác.*

[32] Người ta có thể thắc mắc, tại sao phải bận tâm về điều này? Nếu một game cho phép nhiều chiến thuật nhưng có một chiến thuật mạnh hơn hẳn những chiến thuật còn lại, chẳng phải việc khai thác chiến thuật tốt nhất cũng đồng nghĩa với việc người chơi đang cố gắng giành chiến thắng sao? Miễn là không có *người chơi* cá nhân nào có lợi thế bất công, chẳng phải việc game của bạn đơn giản là "ai tìm ra chiến thuật mạnh nhất thì người đó thắng" cũng ổn sao?

[33] Vấn đề ở đây là, một khi chiến thuật thống trị bị phát hiện, những người chơi sắc sảo sẽ phớt lờ mọi chiến thuật kém tối ưu hơn. Mọi thứ trong game không thuộc về chiến thuật thống trị đó đều trở thành yếu tố nhiễu thừa thãi. Không có gì sai về bản chất nếu một game chỉ có một chiến thuật chiến thắng duy nhất, nhưng trong trường hợp đó, những chiến thuật kém tối ưu nên bị loại bỏ để làm cho game tinh gọn hơn. Nếu bạn đưa vào các lựa chọn kém tối ưu cho người chơi, chúng sẽ trở thành những quyết định giả (false decisions), bởi vì thực chất chỉ có một quyết định duy nhất (đi theo chiến thuật thống trị).

[34] Vậy nếu việc đưa nhiều chiến thuật tiềm năng để chiến thắng vào game là đáng giá, thì game sẽ trở nên thú vị hơn nhiều nếu các chiến thuật đó cân bằng với nhau. Một lần nữa, phần lớn điều này phụ thuộc vào việc playtest. Trong trường hợp này, khi người chơi đang chơi thử game của bạn, hãy ghi chú xem liệu có chiến thuật nào dường như được sử dụng thường xuyên hơn những chiến thuật khác không, và chiến thuật nào thường giành chiến thắng. Nếu có nhiều vật phẩm để người chơi mua trong game, có món nào dường như luôn được mua từ sớm, trong khi những món khác hiếm khi hoặc chẳng bao giờ được dùng tới không? Nếu người chơi có nhiều lựa chọn hành động trong mỗi lượt, liệu người chiến thắng của mỗi buổi playtest có luôn là người chọn một hành động cụ thể nào đó nhiều hơn tất cả những người khác không?

[35] Chỉ riêng việc playtest không phải là bằng chứng tự động khẳng định một chiến thuật cụ thể bị mất cân bằng, nhưng nó sẽ cho bạn những tín hiệu mạnh mẽ rằng một số khía cạnh của game cần được kiểm tra kỹ hơn. Đôi khi, người chơi sử dụng một chiến thuật nào đó vì nó hiển nhiên nhất hoặc dễ nhất chứ không phải vì nó tối ưu nhất. Một số người chơi sẽ tránh né bất cứ thứ gì có vẻ quá phức tạp hoặc đòi hỏi sự khéo léo, ngay cả khi về lâu dài nó thực sự tốt hơn.

[36] ## Cân bằng giữa các đối tượng game

[37] *Trong một hệ thống có nhiều đối tượng game tương tự nhau (như các lá bài trong trading-card game, vũ khí trong game nhập vai, v.v.), chúng ta dùng từ "cân bằng" để mô tả chính các đối tượng đó, cụ thể là liệu các đối tượng khác nhau có cùng tỷ lệ chi phí/lợi ích hay không.*

[38] Loại cân bằng này dành riêng cho các game mang lại cho người chơi sự lựa chọn giữa các đối tượng game khác nhau. Một số ví dụ:

[39] - Các lá bài trong một trading-card game. Người chơi xây dựng một bộ bài với số lượng lá cố định từ bộ sưu tập của họ. Việc lựa chọn thêm lá bài *nào* là một trong những yếu tố then chốt quyết định kết cục của game, và các nhà thiết kế cố gắng làm cho các lá bài cân bằng với nhau.

[40] - Các đơn vị quân (units) trong một số game chiến trận (war games) và game chiến thuật thời gian thực. Người chơi có khả năng mua các đơn vị quân trong quá trình chơi, và các loại quân khác nhau có thể có kỹ năng, tốc độ di chuyển và sức mạnh chiến đấu khác nhau. Nhà thiết kế sẽ cố gắng làm cho các đơn vị quân này cân bằng với nhau.

[41] - Vũ khí, vật phẩm, phép thuật, v.v. trong một game nhập vai, dù là tabletop hay trên máy tính/console. Người chơi có thể mua bất kỳ thứ nào trong số này để sử dụng trong chiến đấu, và chúng có giá thành, chỉ số cũng như kỹ năng khác nhau. Nhà thiết kế sẽ cố gắng làm cho các đối tượng này cân bằng với nhau.

[42] Trong tất cả các trường hợp này, có hai mục tiêu. Mục tiêu thứ nhất là ngăn chặn bất kỳ đối tượng game nào trở nên quá yếu đến mức vô dụng khi so sánh với các đối tượng khác. Điều này một lần nữa trở thành một lựa chọn giả đối với người chơi, vì họ *có thể* nhận được hoặc mua một đối tượng nào đó nhưng sẽ nhanh chóng nhận ra nó không đáng để sử dụng; do đó đối tượng này là sự lãng phí thời gian của người chơi (và cả nhà thiết kế).

[43] Mục tiêu thứ hai là ngăn chặn một đối tượng game trở nên quá mạnh. Bất kỳ đối tượng game đơn lẻ nào trở thành chiến thuật thống trị sẽ biến *tất cả các đối tượng khác trong game* trở nên vô dụng khi đặt lên bàn cân. Nhìn chung, nếu bạn bắt buộc phải chọn giữa việc làm cho một đối tượng quá yếu hoặc quá mạnh, hãy nghiêng về phía làm cho nó quá yếu.

[44] Hai đối tượng được coi là cân bằng nếu chúng có cùng **tỷ lệ chi phí/lợi ích**. Tức là, những gì bạn phải đánh đổi để sở hữu một đối tượng (bao gồm các chi phí rõ ràng như tiền hay tài nguyên trong game, và cả chi phí cơ hội như nhược điểm, giới hạn hoặc các ngoại lệ đối với khả năng của đối tượng đó) phải tương xứng theo một tỷ lệ nào đó với những lợi ích trong game mà bạn nhận được từ đối tượng ấy. Chi phí và lợi ích không nhất thiết phải bằng nhau y hệt (trên thực tế, thông thường lợi ích sẽ lớn hơn, nếu không bạn sẽ chẳng thèm ngó ngàng tới đối tượng đó). Tuy nhiên, khi so sánh hai đối tượng *khác nhau*, tỷ lệ giữa chi phí và lợi ích của mỗi đối tượng phải xấp xỉ nhau.

[45] ## Ba cách cân bằng các đối tượng game: Bắc cầu, Phi bắc cầu và "Trái cây"

[46] Tôi đã bắt gặp ba phương pháp chung để cân bằng các đối tượng game. Phương pháp đầu tiên về mặt kỹ thuật được gọi là **mối quan hệ bắc cầu** (transitive relationship). Trong giới chuyên môn (nhưng dân dã hơn một chút), nó được gọi là **đường cong chi phí** (cost curve). Đây là cách trực diện nhất để cân bằng các đối tượng. Ý tưởng chung là tìm ra một tỷ lệ mong muốn giữa chi phí và lợi ích. Đây có thể là một tỷ lệ tuyến tính (thứ gì đắt gấp đôi thì mạnh gấp đôi) hoặc có thể uốn cong theo một cách nào đó (có lẽ là quy luật lợi suất giảm dần, nơi bạn phải trả nhiều hơn một cách luỹ tiến cho mỗi chút lợi ích tăng thêm; hoặc có lẽ là lợi suất tăng dần, nơi về cơ bản bạn được "giảm giá khi mua sỉ" nếu chi trả một lượng lớn cùng lúc). Tất cả đều tuỳ thuộc vào game cụ thể của bạn, nhưng việc playtest, thử nghiệm và trực giác sẽ giúp bạn tìm ra mối quan hệ đó nên như thế nào.

[47] Bước tiếp theo là quy đổi mọi chi phí và mọi lợi ích về một con số duy nhất có thể so sánh được. Lấy tất cả chi phí của một đối tượng cộng lại với nhau; cũng làm tương tự để tính tổng lợi ích. So sánh hai con số này và xem liệu đối tượng đó có đang mang lại lợi ích bằng số tương xứng với chi phí bỏ ra hay không.

[48] Phương pháp này thường được sử dụng trong các trading-card game. Nếu game đã có một đường cong chi phí được thiết lập sẵn, việc tạo ra các lá bài mới kết hợp các hiệu ứng hiện có sẽ dễ dàng hơn nhiều. Trong *Magic: the Gathering*, nếu bạn muốn tạo một sinh vật mới với màu sắc, sức mạnh, sức chống chịu và một bộ kỹ năng tiêu chuẩn nhất định (chẳng hạn, một lá màu Trắng 4/3 có Flying và First Strike), đã có sẵn một vài mức chi phí khả dĩ cho nó, và các nhà thiết kế làm việc cho game này (cũng như những người chơi đủ am hiểu) có thể nói chính xác cho bạn biết các chi phí tương đương đó là bao nhiêu. Thêm nhiều kỹ năng hơn đi kèm với việc tăng chi phí, và giảm chi phí sẽ đòi hỏi phải loại bỏ bớt chỉ số hoặc kỹ năng.

[49] Phương pháp thứ hai là **mối quan hệ phi bắc cầu** (intransitive relationship) giữa các đối tượng game, hay được biết đến nhiều hơn với tên gọi mối quan hệ **kéo-búa-bao**. Trong trường hợp này, có thể không có mối quan hệ trực tiếp nào giữa chi phí và lợi ích, nhưng lại có mối quan hệ giữa chính các đối tượng game với nhau: một số đối tượng về bản chất sẽ khắc chế đối tượng này và lại bị khắc chế bởi đối tượng khác. Game *Rock-Paper-Scissors* (Oẳn tù tì) là ví dụ kinh điển; không có nước đi nào trong ba nước là thống trị, bởi vì mỗi nước sẽ hoà với chính nó, thắng một trong hai nước còn lại và thua nước thứ ba.

[50] Điều này cũng có thể thấy trong một số game chiến thuật. Trong nhiều game chiến thuật thời gian thực, có một dạng quan hệ phi bắc cầu nào đó giữa các đơn vị quân. Ví dụ, một mối quan hệ phổ biến là bộ binh mạnh khi đối đầu với cung thủ, cung thủ mạnh khi đối đầu với đơn vị bay, và đơn vị bay lại mạnh khi đối đầu với bộ binh. Một phần của game là quản lý việc phân bổ và bố trí đội hình các đơn vị quân của bạn (trong thời gian thực) sao cho tương ứng với đối thủ.

[51] Lưu ý rằng mối quan hệ bắc cầu và phi bắc cầu có thể được kết hợp với nhau, như trong ví dụ trước. Trong các game chiến thuật thời gian thực điển hình, các đơn vị quân cũng có chi phí khác nhau, vì vậy một cung thủ yếu (nhưng rẻ) vẫn có thể bị đánh bại bởi một đơn vị bay mạnh (và đắt tiền). Trong cùng một chủng loại quân có thể tồn tại mối quan hệ bắc cầu, nhưng các chủng loại quân khác nhau lại có mối quan hệ phi bắc cầu với nhau.

[52] Các mối quan hệ phi bắc cầu thực ra có thể giải được bằng toán học, sử dụng ma trận và một chút đại số tuyến tính cơ bản. Ví dụ, lời giải cho trò kéo-búa-bao là bạn kỳ vọng tỷ lệ xuất hiện của mỗi nước đi sẽ ngang bằng với các nước khác: tỷ lệ nên là 1:1:1. Bây giờ, giả sử bạn chỉnh sửa game một chút, sao cho mỗi lần thắng bằng Búa được 3 điểm, thắng bằng Bao được 2 điểm, và thắng bằng Kéo được 1 điểm. Tỷ lệ kỳ vọng bây giờ là bao nhiêu? (Hoá ra tỷ lệ này không như bạn nghĩ đâu; nếu cả hai bên đều chơi tối ưu, bạn sẽ thấy cứ 1 Búa thì có 3 Bao và 2 Kéo. Phần toán học cần thiết để tính ra điều này nằm ngoài phạm vi khoá học.) Nếu bạn muốn người chơi sử dụng các đối tượng theo một tỷ lệ nhất định (với một số đối tượng được dùng phổ biến hơn những đối tượng khác), một mối quan hệ phi bắc cầu được cân bằng tốt là một cách hay để đảm bảo điều này.

[53] Phương pháp thứ ba để cân bằng các đối tượng game là làm cho mỗi đối tượng khác biệt và độc đáo đến mức không thể so sánh trực tiếp được. (Tôi gọi đây là kiểu "trái cây" (fruity) theo nghĩa là nhà thiết kế, và sau này là người chơi, chỉ có thể so sánh táo với cam.) Vì các phép so sánh hình thức và bằng con số giữa các đối tượng không thể áp dụng, cách duy nhất để cân bằng kiểu này là thông qua việc playtest với cường độ cực lớn.

[54] Cả ba phương pháp này đều đi kèm với những thách thức riêng. Đối với mối quan hệ bắc cầu, mọi thứ phụ thuộc vào việc nhà thiết kế tìm ra đường cong chi phí chính xác. Nếu tính toán của bạn sai, nó sẽ sai cho mọi đối tượng trong game; nếu bạn phát hiện ra một thứ bị mất cân bằng, có lẽ bạn sẽ phải thay đổi *tất cả mọi thứ*. Mối quan hệ bắc cầu dễ xây dựng hồi cứu sau khi đã playtest hơn nhiều so với việc thiết kế sẵn từ trước. Vì quá nhiều thứ phụ thuộc vào việc tính toán đúng, phương pháp này cũng thường tốn rất nhiều phép thử-và-sai và do đó tốn rất nhiều thời gian.

[55] Mối quan hệ phi bắc cầu, như đã lưu ý ở trên, đòi hỏi một số phép toán hóc búa để giải quyết. Một nhược điểm khác là, trừ khi được thực hiện cực kỳ khéo léo, sự hiện diện của nó có thể khiến toàn bộ game mang lại cảm giác như một trò *Rock-Paper-Scissors* được tô vẽ thêm, điều mà một số người chơi thấy mất hứng – nhiều người có cảm nhận rằng mối quan hệ phi bắc cầu chẳng khác gì trò đoán mò, nơi mọi quyết định không dựa trên chiến thuật mà dựa vào may rủi và sự ngẫu nhiên. (Một cuộc thảo luận đầy đủ về việc điều này có đúng hay không cũng nằm ngoài phạm vi khoá học này.)

[56] Mối quan hệ kiểu "trái cây" thực sự rất khó cân bằng, bởi vì một trong những công cụ quan trọng nhất để làm việc đó – toán học – không còn dùng được nữa.

[57] ## Ba kỹ thuật cân bằng game tổng quát

[58] Nhìn chung, có ba cách để cân bằng game:

[59] - Dùng toán học. Tạo ra các mối quan hệ bắc cầu hoặc phi bắc cầu trong game của bạn, và đảm bảo mọi thứ đều khớp với chi phí.

[60] - Dùng trực giác của bạn với tư cách là một nhà thiết kế game. Thay đổi sự cân bằng trong game cho đến khi bạn cảm thấy nó "thuận tay".

[61] - Dùng playtest. Điều chỉnh game dựa trên kết quả của các buổi playtest, nơi người chơi là những game thủ giàu kinh nghiệm được yêu cầu chơi để khai thác lỗ hổng và giành chiến thắng.

[62] Mỗi cách này đều có những thách thức riêng:

[63] - Toán học rất khó và có thể bị sai. Nếu công thức của bạn sai, mọi thứ trong game có thể bị lệch đi một chút, điều này gây bất tiện cho việc làm mẫu nhanh. Một số kỹ năng hoặc đối tượng game thực sự kỳ lạ có thể không *có* bất kỳ công thức toán học nào nếu chúng quá độc đáo, đòi hỏi phải có những cách cân bằng khác.

[64] - Trực giác dễ bị ảnh hưởng bởi sai sót của con người. Nó cũng không tuyệt đối hay có thể tái lập được; các nhà thiết kế khác nhau có thể bất đồng về điều gì là tốt nhất cho game. Điều này đặc biệt nguy hiểm trong các dự án nhóm lớn, nơi một nhà thiết kế có thể rời đi giữa chừng và người khác không thể tiếp quản (hay đúng hơn là họ *có thể*, nhưng họ sẽ không thể hoàn thiện game theo đúng cách mà nhà thiết kế ban đầu đã làm).

[65] - Playtest phụ thuộc vào chất lượng của những người playtest. Người playtest có thể không tìm ra mọi vấn đề cân bằng của game; một số vấn đề sẽ không bị phát hiện trong hàng tháng hoặc hàng năm trời (ngay cả sau khi game đã phát hành rộng rãi). Tệ hơn nữa, một số người playtest có thể *cố tình* giấu không cho bạn biết các lỗi khai thác luật chơi, vì họ định dùng chúng sau khi game ra mắt!

[66] Một nhà thiết kế nên làm gì? Hãy làm tốt nhất có thể, và hiểu rõ cả điểm mạnh lẫn hạn chế của các kỹ thuật cân bằng mà bạn đang sử dụng. Và với tư cách là một *người chơi* game, lần tới khi bạn bắt gặp một game có vẻ mất cân bằng kinh khủng, hãy thông cảm phần nào cho việc đạt được sự hoàn hảo khó khăn đến nhường nào.

[67] ## Thêm các kỹ thuật cân bằng game khác

[68] Dưới đây là một vài lời khuyên ngẫu nhiên khác mà tôi đã góp nhặt được, không theo thứ tự cụ thể nào.

[69] **Nhận thức rõ các đối tượng và hệ thống khác nhau trong game cũng như mối quan hệ của chúng.** Tất nhiên bạn hẳn đã làm điều này trong quá trình thiết kế ban đầu của game rồi, nhưng người ta rất dễ quên đi bức tranh toàn cảnh khi bắt đầu tập trung vào các chi tiết nhỏ. Có hai điều đặc biệt mà bạn nên quay lại kiểm tra đầu tiên mỗi khi thực hiện thay đổi đối với game của mình:

[70] - Thẩm mỹ cốt lõi của game là gì? Thay đổi này có hỗ trợ cho phần cốt lõi đó không?

[71] - Xem xét sự kết nối giữa các hệ thống. Nếu bạn thay đổi một thứ, bạn phải biết những thứ khác nào sẽ bị ảnh hưởng. Các yếu tố game riêng lẻ hiếm khi tồn tại độc lập, và việc thay đổi một thứ có thể tạo ra hiệu ứng gợn sóng xuyên suốt cả game. Bằng cách nhận thức rõ mối quan hệ giữa các hệ thống và đối tượng, việc dự đoán các tác động bậc hai của một thay đổi cơ chế sẽ trở nên dễ dàng hơn.

[72] **Mỗi lần chỉ thực hiện một thay đổi.** Chúng ta đã nói điều này trước đây, nhưng nó rất đáng để nhắc lại. Nếu có thứ gì đó bị hỏng sau khi bạn thực hiện một thay đổi, bạn biết chính xác tại sao. Nếu có thứ gì đó bị hỏng sau khi bạn thực hiện mười thay đổi, bạn không biết thay đổi nào (hay tổ hợp thay đổi nào) đã gây ra lỗi đó.

[73] **Học cách yêu thích Excel.** Đó có thể là bất kỳ chương trình bảng tính máy tính nào, mặc dù Microsoft Excel là phổ biến nhất trong giới nhà thiết kế game. Thông thường, sinh viên nhìn tôi như thể tôi bị điên khi tôi gợi ý rằng bảng tính rất hữu ích trong thiết kế game. (Kiểu như, chẳng phải mấy thứ đó chỉ dành cho dân tài chính doanh nghiệp hay sao?) Dưới đây là một số ví dụ về cách sử dụng bảng tính:

[74] - Excel giúp bạn dễ dàng lưu giữ danh sách mọi thứ và sắp xếp chúng. Liệt kê tất cả các đối tượng game và chỉ số của chúng. Trong một game nhập vai, hãy liệt kê tất cả vũ khí, vật phẩm và quái vật; trong một game chiến trận tabletop, hãy liệt kê tất cả các đơn vị quân và chỉ số của chúng. Bất cứ thứ gì bạn thấy trong bảng tra cứu ở phần hướng dẫn (hoặc sách hướng dẫn chiến thuật) có lẽ đều bắt đầu cuộc đời của nó trong một trang tính Excel của nhà thiết kế.

[75] - Excel rất tuyệt vời để theo dõi các đầu việc và trạng thái tiến độ, điều này rất hữu ích cho một game phức tạp với nhiều hệ thống và thành phần. Nếu bạn có một bảng gồm vài trăm con quái vật cùng toàn bộ chỉ số của chúng, bảng đó cũng có thể có thêm một cột ghi chú xem phần hình ảnh (art) cho con quái vật đó đã xong chưa, hoặc chỉ số của nó đã được cân bằng hay playtest hay chưa.

[76] - Bảng tính rất tốt để thu thập và xử lý số liệu thống kê trong game của bạn. Trong một game thể thao mà mỗi cầu thủ có một danh sách chỉ số, liệu tất cả các đội có cân bằng với nhau không? Hãy tính tổng hoặc trung bình cộng tất cả các chỉ số của cả đội, và bạn sẽ có cái nhìn tổng quan về điểm mạnh và điểm yếu của từng đội. Trong một game có các mối quan hệ bắc cầu, liệu từng đối tượng game có cân bằng không? Hãy cộng tổng chi phí và lợi ích trong một bảng tính.

[77] - Bạn có thể sử dụng bảng tính để chạy các mô phỏng thống kê. Bằng cách tạo ra các số ngẫu nhiên (trong Excel bạn có thể dùng hàm *RAND()* và nhấn F9 để gieo lại), bạn có thể tạo ra các lần tung xúc xắc ngẫu nhiên cho những thứ như sát thương trong một khoảng giá trị, lặp lại nhiều lần để xem khoảng biến thiên tổng thể và phân phối của các kết cục. (Các nhà thống kê gọi đây là mô phỏng "Monte Carlo", phòng trường hợp bạn tò mò.)

[78] - Bảng tính giúp bạn nhìn thấy nguyên nhân và kết quả của các thay đổi trong game. Bằng cách tạo các công thức dựa trên những giá trị cụ thể mà bạn muốn thay đổi, bạn có thể sửa một giá trị và xem điều gì xảy ra với các giá trị *khác* phụ thuộc vào nó. Ví dụ, nếu bạn đang làm một game nhập vai trực tuyến nhiều người chơi (MMORPG), bạn có thể dùng Excel để tính toán sát thương mỗi giây (DPS) của một vũ khí và sau đó thấy ngay chỉ số đó thay đổi như thế nào khi bạn chỉnh sửa sát thương cơ bản, độ chính xác hoặc tốc độ tấn công.

[79] **Sử dụng Quy tắc số 2.** Giả sử bạn có một con số nào đó trong game mà bạn biết là quá cao, nhưng không biết cao hơn bao nhiêu. Có thể nó chỉ cao hơn *một chút xíu*, hoặc có thể nó lệch khá nhiều. Trong cả hai trường hợp, hãy cắt giảm nó đi một nửa. Tương tự, nếu bạn có một giá trị mà bạn biết là quá thấp, bất kể nó thấp hơn *bao nhiêu*, hãy nhân đôi nó lên. Nếu bạn không chắc chắn 100% giá trị đúng là bao nhiêu, hãy nhân đôi hoặc chia đôi nó. Đây chính là "Quy tắc số 2".

[80] Nghe qua thì điều này có vẻ khá nực cười. Nếu giá của một viên đá quý chỉ thấp hơn 10 đến 20 phần trăm, thì việc áp dụng biện pháp mạnh tay là *nhân đôi* nó lên thì có ích lợi gì? Trên thực tế, có một số lý do khiến cách này hiệu quả. Thứ nhất, bạn có thể *nghĩ* rằng nó chỉ lệch một chút, và có thể bạn đã sai; nếu bạn chỉ thực hiện những điều chỉnh nhỏ trong khi giá trị đó thực sự cần phải nhân đôi, bạn sẽ mất rất nhiều vòng lặp để đi đến đúng chỗ cần đến ngay từ đầu.

[81] Tuy nhiên, có một động lực mạnh mẽ hơn đang vận hành khi áp dụng Quy tắc số 2. Thiết kế game là một quá trình khám phá. Thực tế là, *bạn không biết* đâu là những con số chính xác để cân bằng game của mình; nếu bạn biết, game đã cân bằng sẵn rồi! Nếu một trong các giá trị trong game của bạn bị lệch, bạn cần khám phá xem giá trị đúng là bao nhiêu, và bạn làm điều này bằng cách thay đổi giá trị đó rồi quan sát xem chuyện gì xảy ra. Bằng cách thực hiện một điều chỉnh lớn, bạn sẽ học được rất nhiều điều về tác động của giá trị này lên toàn bộ game. Có thể nó *thực sự* chỉ cần một điều chỉnh nhỏ, nhưng bằng cách nhân đôi hoặc chia đôi giá trị, bạn sẽ hiểu rõ hơn về game của mình rất nhiều.

[82] Thỉnh thoảng, bạn cũng sẽ thấy rằng bằng cách thực hiện một thay đổi lớn như vậy cho game của mình, nó làm thay đổi các động lực (dynamics) theo một cách không ngờ tới nhưng (vô tình) lại vượt trội hơn so với thiết kế ban đầu của bạn.

[83] **Cân bằng lợi thế đi trước.** Đặc biệt trong các game theo lượt, việc người đi trước có một lợi thế (hoặc bất lợi) rất nhỏ là điều phổ biến. Không phải lúc nào cũng vậy, nhưng khi điều đó xảy ra, có một vài kỹ thuật phổ biến để bù đắp:

[84] - Xoay vòng xem ai là người chơi đi đầu. Ví dụ, trong một game bốn người chơi, sau mỗi vòng hoàn chỉnh (nơi mọi người chơi đều đã có một lượt), hãy xoay người chơi bắt đầu sang bên trái cho vòng tiếp theo. Bằng cách này, người chơi đi đầu ở vòng này sẽ đi *cuối cùng* ở vòng tiếp theo. (Khi tôi còn nhỏ, nhóm chơi game của tôi dùng một cây bút chì để đánh dấu người đi đầu, nên chúng tôi đặt tên cho kỹ thuật này là "Bút chì Quyền năng".)

[85] - Cho những người chơi gặp bất lợi thêm một ít tài nguyên. Ví dụ, nếu mục tiêu của game là ghi được nhiều điểm nhất vào cuối game, hãy cho mỗi người chơi một số điểm khởi đầu khác nhau, trong đó người chơi đi cuối có nhiều điểm hơn một chút để bù đắp cho bất lợi khi phải đi sau cùng.

[86] - Giảm hiệu quả của các lượt đầu tiên đối với những người chơi đi trước. Trong một card game, có thể người chơi thường rút bốn lá bài khi bắt đầu lượt của họ. Bạn có thể sửa đổi điều này sao cho người chơi đầu tiên chỉ được rút một lá, người chơi tiếp theo rút hai lá, và cứ thế cho đến khi tất cả người chơi đều rút bốn lá.

[87] - Đối với các game rất ngắn, hãy chơi một chuỗi nhiều ván sao cho mỗi người chơi đều được đi trước một lần. Điều này rất phổ biến ở các card game, nơi một ván game hoàn chỉnh được chơi qua một chuỗi các lượt chia bài.

[88] **Ghi chép lại các quy tắc của riêng bạn khi bạn học được chúng.** Trong quá trình thiết kế game, bạn sẽ có những thành công và cả những sai lầm. Bạn sẽ học hỏi từ cả hai (đặc biệt là từ những sai lầm của mình). Khi bạn tìm ra một "định luật" về thiết kế game hoặc một kỹ thuật cân bằng game mới, hãy ghi lại và xem lại ghi chú của mình định kỳ. Đáng buồn thay, rất ít nhà thiết kế thực sự làm điều này; kết quả là họ không thể truyền lại kinh nghiệm của mình cho các nhà thiết kế khác, và đôi khi họ lại mắc phải những sai lầm tương tự trên nhiều game khác nhau vì quên mất những bài học đã rút ra từ những game trước đó.

[89] ## Vai trò của sự cân bằng

[90] Trong những ngày đầu làm nhà thiết kế, tôi từng rất đam mê sự cân bằng game. "Một game vui là một game cân bằng, và một game cân bằng là một game vui" từng là câu thần chú của tôi. Tôi chắc rằng mình đã làm phiền rất nhiều đàn anh bằng những bài ca cẩm về sự mất cân bằng trong các game của chúng tôi và tại sao chúng tôi cần phải sửa chúng ngay lập tức. Đó là đặc quyền của tuổi trẻ mà.

[91] Mặc dù tôi vẫn tin rằng cân bằng là điều quan trọng và là một kỹ năng then chốt đối với bất kỳ nhà thiết kế game nào, nhưng giờ đây tôi có quan điểm ôn hoà hơn. Tôi đã thấy một số game vẫn vui bất chấp việc bị mất cân bằng. Tôi cũng đã thấy những game khác vui *chính xác là bởi vì* chúng *cố tình* mất cân bằng. Tôi đã thấy một số game thành công vang dội trên thị trường, mặc dù có những sự mất cân bằng nghiêm trọng. Chắc chắn đây là những trường hợp hiếm hoi và đặc biệt. Nhưng hãy coi đây là lời nhắc nhở dành cho bạn rằng các kỹ thuật và khái niệm được thảo luận hôm nay không bao giờ được đặt lên trên các mục tiêu thiết kế tối hậu cho game của bạn. Hãy để những kỹ thuật này làm công cụ của bạn, chứ đừng để chúng làm chủ bạn.

[92] ## Bài chơi về nhà

[93] Bài chơi về nhà của bạn vào thứ Hai vừa qua là sắp xếp một buổi playtest mù (blindtest), hoàn thành vào hoặc trước thứ Năm tuần sau (27 tháng 8). Hãy tiếp tục thực hiện việc này nếu bạn chưa hoàn thành.

[94] Nhiệm vụ khác của bạn, **trước thứ Hai tuần sau (24 tháng 8)**, là phân tích một cách nghiêm túc game của bạn **dưới góc độ cân bằng game**. Hãy playtest game một lần (tự mình chơi hoặc chơi cùng người khác) với mục đích tìm ra các vấn đề cân bằng – yêu cầu mọi người cố tình tìm kiếm các chiến thuật tối ưu và khai thác triệt để chúng. Chơi để thắng. Hãy chơi thật tàn nhẫn.

[95] Sau đó, từ kết quả đó, hãy suy nghĩ xem những hệ thống và đối tượng game nào cần được chỉnh sửa (đôi khi việc này được gọi là **tinh chỉnh** - tuning). Hãy nghĩ xem kỹ thuật nào phù hợp nhất với game của bạn. Có các mối quan hệ bắc cầu hay phi bắc cầu nào không? Việc cân bằng chủ yếu bằng playtest, toán học, trực giác của riêng bạn, hay sự kết hợp của cả ba sẽ phù hợp hơn?

[96] Cuối cùng, hãy quyết định vấn đề cân bằng game nghiêm trọng nhất mà bạn đã xác định được trong buổi playtest trước đó. **Thực hiện ít nhất một thay đổi** và playtest lại (bạn có thể làm việc này ngay trong cùng buổi thử nghiệm đó). Bạn đã khắc phục được vấn đề, hoặc ít nhất là giảm bớt mức độ nghiêm trọng của nó chưa? Sau đó, hãy suy nghĩ xem bạn có thể thực hiện những thay đổi nào khác, và bạn sẽ tìm kiếm điều gì trong các lần thử nghiệm tương lai.
