=== FILE sgc-03 ===

## Quy trình thiết kế một serious game

Đối với serious game (game nghiêm túc), việc thiết kế bao gồm cân nhắc tính thẩm mỹ, chủ đề, nội dung và cơ chế của một trò chơi nhằm phục vụ một mục đích cụ thể (ví dụ như giáo dục, giải quyết vấn đề, nâng cao nhận thức hoặc nghiên cứu). Nói chung, có năm bước để thiết kế một serious game:

1. **Thiết lập mục tiêu.** Trước khi thiết kế bất cứ thứ gì, bạn cần có ý tưởng rõ ràng về điều bạn muốn người chơi đọng lại sau trải nghiệm, hoặc chính xác là trò chơi có thể được dùng để làm gì (hướng dẫn cho bước này có trong mục *Người sử dụng: Mục tiêu của cuộc chơi*).
2. **Làm rõ nội dung & chủ đề.** Khi đã có ý tưởng về điều bạn muốn trò chơi đạt được, bạn có thể cân nhắc nội dung và chủ đề của trò chơi có thể bao gồm những gì (ví dụ: vật liệu game, bối cảnh chơi, cách khám phá chủ đề và bối cảnh thế giới).
3. **Tạo nguyên mẫu các cơ chế.** Hãy nghĩ ra một số cơ chế nguyên mẫu cho trò chơi của bạn. Ban đầu, những cơ chế này có thể mang tính phỏng đoán về việc điều gì sẽ hấp dẫn và hiệu quả. Một cách tiếp cận tốt thường là điều chỉnh các cơ chế từ những trò chơi có sẵn. Ban đầu, bạn có thể muốn tập trung phát triển một "cơ chế cốt lõi": một hoạt động chơi thiết yếu mà người chơi thực hiện lặp đi lặp lại trong suốt trò chơi (Salen and Zimmerman 2003). Hãy cố gắng đảm bảo rằng cơ chế cốt lõi thể hiện được thông điệp dự kiến của trò chơi.
4. **Chơi thử & tinh chỉnh.** Khi đã tạo nguyên mẫu cho một cơ chế cốt lõi, bạn có thể bắt đầu chơi thử để xem người chơi phản ứng như thế nào. Việc chơi thử giúp làm nổi bật điều gì hiệu quả và điều gì không hiệu quả. Đôi khi, các tinh chỉnh được khơi gợi từ việc nhớ lại trải nghiệm người chơi hoặc tập trung vào cách trò chơi có thể dịch chuyển thái độ của người chơi tốt hơn.
5. **Lặp lại cho đến khi phát hành.** Một trò chơi có thể được chơi thử và tinh chỉnh vô tận (nếu không bị giới hạn thời gian), nhưng nếu các buổi chơi thử cho thấy trò chơi đã truyền tải thành công thông điệp của bạn thì đã đến lúc an toàn để phát hành trò chơi. Như người ta vẫn nói, "cầu toàn là kẻ thù của cái tốt".

Các phần tiếp theo giả định rằng bạn đã thiết lập được mục tiêu (xem mục *Người sử dụng: Mục tiêu của cuộc chơi*) hoặc thông điệp mà bạn muốn trò chơi của mình truyền tải, và tập trung hướng dẫn các nhà thiết kế ở bước (2) làm rõ nội dung & chủ đề, (3) tạo nguyên mẫu các cơ chế, và (4) chơi thử & tinh chỉnh.

#### Ghi chú: Công cụ phát triển

Cuốn *Serious Games Cookbook* tập trung nhiều hơn vào việc hỗ trợ độc giả thiết kế serious game (ví dụ: lập kế hoạch các tính năng), thay vì các khía cạnh kỹ thuật của quá trình phát triển. Hiện có rất nhiều công cụ khác nhau hỗ trợ phát triển game (một số được thiết kế riêng cho từng thể loại game cụ thể), mỗi công cụ đều có ưu điểm hoặc hạn chế riêng. Có quá nhiều thứ để có thể đề cập hết trong cuốn Sổ tay này, tuy nhiên dưới đây là một số gợi ý công cụ phát triển game làm điểm khởi đầu:

**Trên bàn (Tabletop).** Phương pháp nhanh nhất và dễ nhất để phát triển một trò chơi là làm ở dạng vật lý, bởi bạn có thể thiết kế trò chơi chỉ bằng những mẩu giấy và vài vật đại diện (token) có sẵn (ví dụ: quân cờ, mô hình Lego, hay thậm chí là đồng xu). Bạn có thể tìm thấy đủ loại mẫu in sẵn, tài nguyên mỹ thuật và nhiều thứ khác trên mạng (ví dụ: https://boardgamedesignlab.com/tools-resources/). Ngoài ra còn có các công cụ khác giúp tạo phiên bản kỹ thuật số cho board game (trò chơi bàn cờ), cho phép chơi từ xa (ví dụ: https://playingcards.io/).

**Twine.** Twine là một công cụ mã nguồn mở dùng để kể các câu chuyện tương tác, phi tuyến tính. Trò chơi có thể được phát triển thông qua ứng dụng máy tính hoặc ngay trong trình duyệt bạn chọn. Bên cạnh đó, trò chơi được xuất bản dưới định dạng HTML, cho phép chạy trên hầu hết các trình duyệt. Twine rất dễ làm quen và phù hợp để tạo các trò chơi thuần văn bản. Với một chút kiến thức về HTML và Javascript, bạn cũng có thể tích hợp thêm hình ảnh. Liên kết: https://twinery.org/.

**GameMaker Studio.** GameMaker là một công cụ phát triển hoàn chỉnh để làm game 2D, được sử dụng bởi các nhà phát triển độc lập, các studio chuyên nghiệp và các nhà giáo dục trên toàn thế giới. Trò chơi có thể được phát triển bằng GML visual (một ngôn ngữ lập trình trực quan dạng kéo và thả), và xuất bản để chạy trên nhiều hệ điều hành, trình duyệt và máy chơi game (console). Liên kết: https://gamemaker.io/en/gamemaker

**Unity.** Unity là một trong những nền tảng phát triển phổ biến nhất thế giới để tạo các trò chơi đa nền tảng 2D và 3D cũng như các trải nghiệm tương tác. Engine này chủ yếu sử dụng ngôn ngữ lập trình C#, hỗ trợ phát triển đa nền tảng cho thiết bị di động, máy tính để bàn và máy chơi game. Bạn có thể mua các công cụ và tài nguyên (asset) trên Unity Asset Store để giảm độ dốc khi học (ví dụ: để bạn không phải tự làm toàn bộ hoạt ảnh). Tuy nhiên, nếu bạn mới làm quen với Unity, bạn có thể thấy có rất nhiều thứ phải học trước khi có thể tiến gần đến việc hiện thực hóa tầm nhìn của mình. Vì vậy, bạn có thể cân nhắc hợp tác với một lập trình viên đã có sẵn kỹ năng Unity. Liên kết: https://unity.com/

## Nội dung & chủ đề của game

### Tổng quan

Khi phát triển một serious game, có nhiều khía cạnh cần được cân nhắc ngay từ đầu. Để hỗ trợ thu hẹp loại trò chơi bạn muốn tạo ra, chúng tôi giới thiệu "bốn trục sáng tạo nội dung game". Mỗi trục trình bày một cách tiếp cận khác nhau khi tạo ra một trò chơi, bao gồm:

- **Trục vật liệu.** Trục đầu tiên khám phá sự khác biệt giữa việc phát triển một trò chơi vật lý hay một trò chơi kỹ thuật số. Trò chơi vật lý mang lại lợi ích và sự quen thuộc của một board game, trong khi trò chơi kỹ thuật số có thể tiếp cận nhiều người chơi hơn và thể hiện các mô phỏng tốt hơn (Bảng 9).
- **Trục bối cảnh chơi.** Trục này yêu cầu bạn cân nhắc cách trò chơi có thể được chơi: bởi từng người chơi riêng lẻ hay trong một bối cảnh xã hội. Bối cảnh chơi cá nhân cho phép tạo ra trải nghiệm game được điều chỉnh sát hơn cho từng người, trong khi trò chơi xã hội hỗ trợ tốt hơn cho việc thảo luận hoặc tranh luận (Bảng 10).
- **Trục khám phá chủ đề.** Trục này mô tả cách đối tượng hoặc chủ đề cốt lõi của trò chơi được khám phá: theo hướng tường minh hay trừu tượng. Cách đề cập trừu tượng để người chơi tự diễn giải mối liên hệ với tính bền vững, trong khi cách đề cập tường minh có thể chỉ thẳng vào chủ đề đang bàn (Bảng 11).
- **Trục bối cảnh thế giới.** Trục này mô tả bối cảnh của trò chơi: liệu nó dựa hoàn toàn vào hiện thực, sử dụng các yếu tố giả tưởng, hay trình bày một thế giới hoàn toàn giả tưởng. Thế giới càng hiện thực thì người chơi càng dễ đồng cảm, nhưng một thế giới giả tưởng lại dễ tiếp cận hơn khi khám phá các chủ đề nhạy cảm (Bảng 12).

*Bảng 9. Trục vật liệu trong bốn trục sáng tạo nội dung game.*

| Game vật lý | Game kỹ thuật số |
| --- | --- |
| Game vật lý thường yêu cầu người chơi có mặt trực tiếp xung quanh một bàn cờ, bộ bài hoặc không gian chơi (mặc dù một số game vật lý cũng có thể chơi từ xa, ví dụ như qua Zoom). Game vật lý có xu hướng mang lại trải nghiệm mang tính xã hội nhiều hơn.<br><br>Game vật lý nhìn chung cũng nhanh phát triển hơn, vì không đòi hỏi game engine hay lập trình. Tuy nhiên, một số game vật lý phụ thuộc vào các tài nguyên thiết kế riêng (ví dụ: token, thẻ bài hoặc bàn cờ đặt làm riêng) đòi hỏi kỹ năng kỹ thuật để sản xuất. Các game vật lý khác có thể dựa trên những vật liệu phổ thông hơn (ví dụ: xúc xắc, bộ bài tây thông thường, giấy và bút). | Bất kỳ trò chơi nào được chơi trên thiết bị điện tử (ví dụ: máy chơi game, máy tính hoặc điện thoại) đều là game kỹ thuật số. Định dạng kỹ thuật số phù hợp hơn để mô phỏng các tình huống phức tạp, và với khả năng kết nối mạng, nó cho phép người chơi cùng chia sẻ một trải nghiệm dù không ở trong cùng một căn phòng.<br><br>Mặc dù game kỹ thuật số có thể dễ tiếp cận hơn trong nhiều bối cảnh đa dạng, quá trình phát triển thường đòi hỏi nhiều kỹ năng kỹ thuật hơn so với game vật lý (ví dụ: lập trình, mạng máy tính hoặc thiết kế web). |

*Bảng 10. Trục bối cảnh chơi trong bốn trục sáng tạo nội dung game.*

| Cá nhân | Xã hội |
| --- | --- |
| Bất kỳ trò chơi nào được thiết kế để một người chơi duy nhất trải nghiệm trong bối cảnh cá nhân. Game cá nhân có lợi thế là cho phép người chơi tùy chỉnh trải nghiệm tốt hơn và thường đòi hỏi ít công tác tổ chức hơn nhiều để bắt đầu chơi.<br><br>Trò chơi mang tính trải nghiệm một người chơi đòi hỏi nhiều hơn từ cả hai phía (tức là trò chơi và người chơi). Trò chơi cần đáp ứng được các mục tiêu của dự án mà không cần hướng dẫn từ bên ngoài, trong khi người chơi phải tự duy trì động lực để chơi. | Game xã hội là bất kỳ trò chơi nào có sự tham gia của nhiều hơn một người chơi, dù trong bối cảnh cạnh tranh hay hợp tác. Với nhiều người hơn, trò chơi có thể khuyến khích sự thảo luận hoặc tranh luận xoay quanh một chủ đề cụ thể như một phần của cuộc chơi.<br><br>Vì có sự tham gia của nhiều người, game xã hội đòi hỏi một chút công tác điều phối/lập kế hoạch và có thể cần một người đóng vai trò điều hành (moderator), đặc biệt đối với nhóm đông. Thêm vào đó, một số game xã hội có thể dẫn đến việc những người chơi kém tự tin hoặc ít kỹ năng hơn bị bỏ lại phía sau. |

*Bảng 11. Trục khám phá chủ đề trong bốn trục sáng tạo nội dung game.*

| Chủ đề trừu tượng | Chủ đề tường minh |
| --- | --- |
| Chủ đề trừu tượng cho phép các mục tiêu của trò chơi được xử lý một cách kín đáo, điều này có thể đặt người chơi vào tâm thế cởi mở hơn khi tiếp nhận thông tin mới hoặc trái chiều.<br><br>Một hạn chế rõ ràng khi sử dụng chủ đề trừu tượng là chúng phụ thuộc vào việc người chơi diễn giải đúng, nghĩa là có khả năng họ hoàn toàn bỏ lỡ thông điệp hoặc rời khỏi cuộc chơi với một cách hiểu có vấn đề. | Chủ đề tường minh đảm bảo người chơi hoàn toàn nhận thức được trò chơi nói về điều gì và đang cố gắng dạy điều gì. Một chủ đề rõ ràng giúp người chơi dễ dàng đối diện với cảm xúc của bản thân hoặc chiêm nghiệm về hiểu biết hiện tại của họ đối với chủ đề đó.<br><br>Một nhược điểm tiềm ẩn của cách tiếp cận tường minh là người chơi có thể nảy sinh tâm lý kháng cự trước các nỗ lực thuyết phục, dẫn đến việc tin rằng bản thân họ miễn nhiễm một cách đặc biệt trước những hệ quả tiêu cực được trình bày (Oliver et al., 2016). |

*Bảng 12. Trục bối cảnh thế giới trong bốn trục sáng tạo nội dung game.*

| Bối cảnh hiện thực | Bối cảnh giả tưởng |
| --- | --- |
| Đúng như tên gọi, bối cảnh hiện thực trình bày thế giới game giống hệt (hoặc rất giống) với thực tế. Một trò chơi lấy bối cảnh Trái Đất năm năm sau trong tương lai vẫn được coi là bối cảnh hiện thực, vì nó dựa trên Trái Đất.<br><br>Người chơi có nhiều khả năng đồng cảm hơn với bối cảnh hiện thực, vì họ dễ dàng liên hệ từ những trải nghiệm quá khứ của chính mình. Tuy nhiên, nếu người chơi không có trải nghiệm nào liên quan, điều này có thể gây ra tác dụng ngược. | Bối cảnh giả tưởng có thể là bất cứ thứ gì, từ một hành tinh chưa được khám phá, các chiều không gian khác, những thế giới có phép thuật, cho đến những thế giới do robot thống trị. Các chủ đề phức tạp có thể trở nên dễ tiếp cận hơn trong một thế giới giả tưởng, vì các mối liên hệ với tình huống đời thực được làm mờ đi.<br><br>Tương tự như việc dùng chủ đề trừu tượng, bối cảnh giả tưởng dễ tiếp cận hơn, nhưng có khả năng khiến việc kết nối trò chơi với các ví dụ ngoài đời thực trở nên khó khăn hơn đối với người chơi. |

Cần nhấn mạnh rằng mỗi trục không phải là một lựa chọn nhị phân kiểu một trong hai; trên thực tế, mỗi trục nên được xem là một phổ liên tục có thể điều chỉnh xuyên suốt trò chơi để tạo hiệu quả. Ví dụ, bạn có thể thiết kế một trò chơi yêu cầu tất cả người chơi làm việc cá nhân trên một game kỹ thuật số trước khi trò chơi chuyển sang một nhiệm vụ xã hội mang tính hợp tác ở dạng vật lý. Hoặc trò chơi của bạn có thể đề cập đến các chủ đề quản lý nguồn nước bằng những chủ đề trừu tượng trong một thế giới giả tưởng (ví dụ: dòng dung nham vũ trụ hay các chất lỏng phép thuật của phù thủy), rồi sau đó chuyển sang bộc lộ tường minh các chủ đề đồng thời loại bỏ các yếu tố giả tưởng.

Nhìn chung, vị trí trò chơi của bạn nằm trên bốn trục sáng tạo nội dung game có tác động đáng kể đến các loại cơ chế phù hợp nhất với mục tiêu của bạn cũng như trải nghiệm tổng thể của người chơi. Các trục vật liệu game và bối cảnh chơi định hình cách người chơi gắn kết với trò chơi, trong khi các trục khám phá chủ đề và bối cảnh thế giới quyết định cách các chủ đề hoặc mục tiêu nền tảng của trò chơi được trình bày tới người chơi. Không có một cách tiếp cận duy nhất nào là đúng, vì những trò chơi có bối cảnh trừu tượng/giả tưởng hơn giúp tránh việc người chơi phản ứng tiêu cực trước các nỗ lực thuyết phục (Knowles & Linn, 2004), trong khi việc thể hiện tường minh hơn với các chủ đề lại cho phép người chơi đối diện với cảm xúc của chính mình về chủ đề đó hoặc liên hệ với trải nghiệm của bản thân (Bopp et al., 2016). Hoàn toàn có khả năng cách xử lý chủ đề, vật liệu game và bối cảnh của trò chơi sẽ cần thay đổi trong quá trình phát triển, và điều này luôn nằm trong tầm kiểm soát nếu bạn luôn ghi nhớ các mục tiêu của dự án.

#### Ghi chú: Tài liệu thiết kế game bổ sung

Mặc dù cuốn *Serious Games Cookbook* cung cấp các chủ đề cốt lõi cần cân nhắc, nghệ thuật thiết kế game quá rộng lớn để có thể bao quát hết mọi khía cạnh và chi tiết phức tạp; tuy nhiên, dưới đây là một số tài liệu gợi ý đọc thêm về các nguyên lý nền tảng của thiết kế game:

**The Art of Game Design: Book of Lenses - Jesse Schell.** *The Art of Game Design* bao quát các nguyên lý nền tảng của thiết kế game, cung cấp hơn 100 "thấu kính" khác nhau để nhìn nhận thiết kế của một trò chơi cùng với những câu hỏi quan trọng cần cân nhắc. Cuốn sách được coi là nền tảng cốt lõi của lĩnh vực thiết kế, giúp phát triển các trò chơi tốt hơn một cách nhanh chóng hơn.

**Rules of Play: Game Design Fundamentals - Katie Salen & Eric Zimmerman.** *Rules of Play* trình bày mười tám khung khái niệm, bao gồm việc nhìn nhận game như các hệ thống thông tin, bối cảnh của hoạt động chơi xã hội và không gian của sự phản kháng văn hóa. Cuốn sách được viết để áp dụng cho các học giả nghiên cứu game, nhà phát triển và nhà thiết kế tương tác.

**Persuasive Games: The Expressive Power of Video Games - Ian Bogost.** *Persuasive Games* khám phá cách trò chơi có thể khuyến khích sự thay đổi xã hội dài hạn trong các bối cảnh chính trị, quảng cáo và học tập (trong đó bối cảnh học tập liên quan mật thiết nhất ở đây). Cuốn sách giải thích cách trò chơi có thể và đã được sử dụng để trình bày các lập luận và cuối cùng là thuyết phục người chơi của chúng.

**Building Blocks of Tabletop Game Design: An Encyclopaedia of Mechanisms - Geoffry Engelstein & Isaac Shalev.** *Building Blocks of Tabletop Game Design* là một nguồn tài liệu tổng hợp hàng trăm cơ chế của trò chơi trên bàn, trình bày chi tiết cách chúng có thể được sử dụng và tác động của chúng đến lối chơi. Trong khi các cuốn sách khác đề cập đến kỹ năng thiết kế, cuốn sách này tập trung cụ thể vào việc truyền cảm hứng cho thiết kế trò chơi trên bàn.

### Tình huống ví dụ: Khuyến khích tái chế trong lớp học

Một giáo viên đặt mục tiêu phát triển một serious game khuyến khích học sinh đóng vai trò tích cực hơn trong việc tái chế. Trường của họ có hơn 300 học sinh nhưng không có tiết học trống trong thời khóa biểu để tổ chức các buổi hội thảo hay bài giảng về vấn đề này. Vì vậy, họ quyết định phát triển một **GAME KỸ THUẬT SỐ (DIGITAL GAME)**, loại mà học sinh có thể chơi **CÁ NHÂN (INDIVIDUALLY)** trên điện thoại của mình. Họ cũng tạo ra các phần thưởng khuyến khích bên ngoài để tăng cơ hội có nhiều học sinh tham gia chơi hơn.

Vì mục tiêu là khuyến khích tái chế ngay tại chính ngôi trường của mình, giáo viên dự định sử dụng một **BỐI CẢNH HIỆN THỰC (REALISTIC SETTING)** dựa trên khuôn viên trường với các **CHỦ ĐỀ TƯỜNG MINH (EXPLICIT THEMES)** hơn về lợi ích của việc tái chế và hậu quả của việc xả rác bừa bãi. Ngay cả khi chưa có một ý tưởng rõ ràng về hình hài cụ thể của trò chơi, người giáo viên đã có hiểu biết tốt hơn về những loại nội dung game nào sẽ phù hợp nhất với nhu cầu mục tiêu của mình.

### Nhiệm vụ

Hãy cân nhắc từng trục trong bốn trục, xây dựng dựa trên loại trò chơi bạn muốn làm, và so sánh xem trò chơi có thể thay đổi như thế nào khi đặt ở mỗi đầu của từng trục. Sử dụng phần "Câu hỏi cần cân nhắc" dưới đây để hỗ trợ bạn.

### Câu hỏi cần cân nhắc

- Bạn hình dung mọi người sẽ chơi trò chơi của mình như thế nào? (ví dụ: ở nhà, trên lớp, hay như một phần của hoạt động nhóm)
- Bạn có sẵn những nguồn lực nào để làm một trò chơi vật lý hoặc kỹ thuật số?
- Thông điệp bạn muốn truyền đạt về mục tiêu của mình là gì?
- Bạn coi trọng yếu tố nào hơn: tính dễ tiếp cận hay khả năng đồng cảm?
- Mục tiêu của bạn có thể được khám phá thông qua các chủ đề trừu tượng như thế nào?
- Một ví dụ hiện thực về mục tiêu của bạn trong thực tiễn là gì?
- Mục tiêu của bạn có thể được khám phá trong một bối cảnh giả tưởng như thế nào?

### Game ví dụ

**Beyond Blue - E-Line Media & BBC Studios.** Beyond Blue là một **GAME KỸ THUẬT SỐ** mang tính **HIỆN THỰC (REALISTIC)**, trong đó người chơi **CÁ NHÂN (INDIVIDUAL)** khám phá các đại dương trên Trái Đất qua lăng kính của một nhà thám hiểm biển sâu kiêm nhà khoa học. Trò chơi tập trung tái hiện một dự án nghiên cứu ngoài đời thực, thay vì một hành trình giả tưởng như Abzu (Summers, 2018), làm nổi bật một cách **TƯỜNG MINH (EXPLICITLY)** những vấn đề môi trường mà các vùng biển trên Trái Đất đang phải đối mặt (Hình 7).

*Hình 7. Beyond Blue. Một trò chơi máy tính của E-Line Media. Ảnh chụp màn hình lấy từ: https://www.beyondbluegame.com/.*

**ClimeOut - Snowflake Education.** ClimeOut là một **GAME VẬT LÝ (PHYSICAL GAME)** mang tính **XÃ HỘI (SOCIAL)**, trong đó các đội người chơi thi đấu với nhau trong một trong ba thể thức đối đầu: (1) Đố vui (Quiz): các câu hỏi dựa trên dữ kiện thực tế xoay quanh chủ đề khí hậu, (2) Thuật ngữ (Glossary): thi xem ai giải thích thuật ngữ khí hậu cho đồng đội nhanh nhất, và (3) Giải đố (Puzzle): thi xem ai điền chỗ trống và giải thích một biểu đồ, đồ thị hoặc chuỗi sự kiện nhanh nhất. Chủ đề ứng phó với biến đổi khí hậu được thể hiện **HIỆN THỰC** và **TƯỜNG MINH (EXPLICIT)** nhất có thể (Hình 8).

*Hình 8. ClimeOut. Một trò chơi vật lý của Snowflake Education. Hình ảnh lấy từ: https://snowflakeeducation.com/products/climeout-climate-change-learning-package-6-game-pieces.*

## Cơ chế chính là thông điệp

### Tổng quan

Bên cạnh việc xác định thông điệp cốt lõi, chủ đề và nội dung cho một serious game, bước tiếp theo có thể coi là quan trọng nhất: thiết kế các cơ chế của trò chơi. Cơ chế của một trò chơi là các quy tắc hoặc hệ thống mà người chơi tương tác để chơi. Khái niệm "cơ chế chính là thông điệp" là một cách tiếp cận thiết kế game trong đó các cơ chế thể hiện thông điệp dự kiến của trò chơi ở mức tối đa có thể (Brathwaite & Sharpe, 2010).

Để lấy một ví dụ đơn giản hóa, nếu một trò chơi có cơ chế thưởng cho người chơi tiền tệ trong game cho mỗi chai nhựa được tái chế, thì thông điệp khuyến khích tái chế được hỗ trợ và thúc đẩy bởi chính các cơ chế trong game. Tuy nhiên, mọi khía cạnh của trò chơi đều cần được thiết kế xoay quanh thông điệp cốt lõi, nếu không, các hệ thống mới được đưa vào có thể nhấn mạnh một thông điệp khác (hoặc tệ hơn là trái ngược hoàn toàn).

Mở rộng từ ví dụ trước, nếu cũng chính trò chơi đó lại thưởng cho người chơi nhiều tiền tệ trong game hơn khi vứt bỏ chai nhựa so với khi tái chế chúng, thì ngay lập tức thông điệp cốt lõi của trò chơi bị phá vỡ. "Ludonarrative dissonance" (bất hòa cơ chế – tự sự) là một thuật ngữ phổ biến dùng để mô tả tình trạng các cơ chế của một trò chơi dường như mâu thuẫn với thông điệp hoặc câu chuyện dự kiến của trò chơi đó (Despain & Ash, 2016).

Một cách để thiết kế cơ chế thể hiện thông điệp của trò chơi là cân nhắc giữa cách tiếp cận lấy cốt truyện làm trọng tâm hoặc lấy hệ thống làm trọng tâm (Bảng 13). Cách tiếp cận lấy cốt truyện làm trọng tâm chú trọng trình bày một câu chuyện cho người chơi, trong khi cách tiếp cận lấy hệ thống làm trọng tâm trình bày một mô phỏng nơi người chơi có thể thử nghiệm. Một lần nữa, các cách tiếp cận này không nên bị coi là nhị phân và thiết kế của bạn có thể nằm ở khoảng giữa của phổ liên tục giữa hai đầu này.

Nhìn chung, người chơi tận dụng các cơ chế của trò chơi để đạt được mục tiêu của họ. Trong một trò chơi lấy cốt truyện làm trọng tâm, họ đưa ra những lựa chọn mà họ kỳ vọng sẽ dẫn mình tới một cái kết mong muốn, trong khi ở một trò chơi lấy hệ thống làm trọng tâm, họ thực hiện những hành động dẫn họ tới một kết quả dự kiến. Như đã đề cập trước đó, cần đặc biệt cẩn trọng để đảm bảo các cơ chế không vô tình khuyến khích thông điệp sai lệch, nhất là khi trò chơi của bạn có một trạng thái chiến thắng (win state) được xác định rõ ràng. Một giải pháp là cân nhắc xem lối chơi "tối ưu" sẽ như thế nào: nếu cách chơi tối ưu trong một trò chơi về bảo vệ cây xanh lại là chặt hạ tất cả chúng, thì các cơ chế đang thể hiện sai thông điệp.

*Bảng 13. Các cách tiếp cận để truyền tải thông điệp.*

| Lấy cốt truyện làm trọng tâm | Lấy hệ thống làm trọng tâm |
| --- | --- |
| Các trò chơi lấy cốt truyện làm trọng tâm cố gắng sử dụng một trải nghiệm tự sự lôi cuốn và hấp dẫn cao (ví dụ: nhân vật, bối cảnh hoặc sự kiện) để truyền tải thông điệp cốt lõi tới người chơi. Do đó, các cơ chế trong trò chơi tồn tại nhằm hỗ trợ việc kể chuyện (và gián tiếp truyền tải thông điệp).<br><br>Một lựa chọn mang tính tự sự là ví dụ về một cơ chế lấy cốt truyện làm trọng tâm. Sức mạnh đằng sau cách tiếp cận lấy cốt truyện làm trọng tâm cho phép người chơi được đặt vào những trải nghiệm mới hoặc nhìn nhận một sự kiện qua lăng kính của người khác. | Các trò chơi lấy hệ thống làm trọng tâm thường gần với các mô phỏng hoặc trò chơi sandbox hơn, trong đó người chơi có nhiều cơ chế để tác động lên trò chơi theo những cách khác nhau, và cách trò chơi phản hồi chính là "hệ thống" của nó.<br><br>Lợi ích của cách tiếp cận lấy hệ thống làm trọng tâm là người chơi có thể chủ động khám phá cách hệ thống vận hành thông qua việc thử nghiệm. Ví dụ, với một cơ chế cho phép người chơi đặt các con đập dọc theo một dòng sông, cách các hệ thống của trò chơi phản hồi lại vị trí đặt đập có thể cho thấy người chơi đã thực hiện một hành động mong muốn hay không mong muốn (ví dụ: gây ngập lụt khu dân cư hoặc hạn hán). |

#### Ghi chú: Hợp tác hay Cạnh tranh?

Có rất nhiều điều khác cần cân nhắc khi thiết kế cơ chế cho một trò chơi xã hội hoặc nhiều người chơi, đặc biệt là việc nên tạo ra một trải nghiệm hợp tác hay cạnh tranh. Một trò chơi hợp tác có thể gắn kết người chơi bằng một mục tiêu chung, trong khi một trò chơi cạnh tranh đặt người chơi vào thế đối đầu nhau. Mỗi cách tiếp cận đều có những lợi ích riêng, mặc dù các trò chơi cạnh tranh ít phổ biến hơn nhiều trong lĩnh vực serious game.

Ví dụ, bạn có thể nâng cao nhận thức về tác động của lòng tham doanh nghiệp đối với tính bền vững thông qua một trò chơi cạnh tranh, hoặc cho thấy những hành động nhỏ tích tụ thành tác động lớn hơn như thế nào thông qua một trò chơi tập trung nhiều hơn vào sự hợp tác. Dưới đây là một số ví dụ về các cơ chế có khả năng khuyến khích sự hợp tác hoặc tính cạnh tranh ở người chơi:

Cơ chế hợp tác có thể bao gồm:

- Tất cả người chơi cùng thắng hoặc cùng thua trò chơi.
- Người chơi có khả năng chia sẻ thông tin và tài nguyên với nhau.
  - Hoặc có thể tất cả người chơi cùng chia sẻ chung một kho tài nguyên.
- Các hành động đòi hỏi nhiều hơn một người chơi mới có thể hoàn thành.

Cơ chế cạnh tranh có thể bao gồm:

- Chỉ một người chơi duy nhất có thể giành chiến thắng.
- Người chơi nhận được điểm số hoặc lợi ích từ việc thực hiện các hành động gây tác động tiêu cực đến người chơi khác, chẳng hạn như:
  - Đánh cắp hoặc ngăn cản người chơi khác tiếp cận tài nguyên.
  - Trực tiếp gây hại cho các token của người chơi khác (ví dụ: phá hủy công trình, gây sát thương máu).
  - Che giấu thông tin với những người chơi khác.

Những cơ chế này khá trừu tượng vì chúng có thể được áp dụng rộng rãi cho nhiều trò chơi thay vì một trò chơi cụ thể, nhưng bạn có thể thấy cách chúng đóng vai trò như những nguyên lý nền tảng định hướng cho việc thiết kế game. Cũng có khả năng tạo ra một trò chơi kết hợp giữa hợp tác và cạnh tranh, chẳng hạn một trò chơi trong đó các đội người chơi cạnh tranh với nhau, hoặc một trò chơi khởi đầu với trọng tâm cạnh tranh trước khi các hệ thống thay đổi để khuyến khích sự hợp tác.

Điều gì xảy ra nếu bạn không thể nghĩ ra một cơ chế cốt lõi? Hãy tìm cảm hứng từ các trò chơi khác. Ví dụ, hãy nghĩ về trò chơi bài Blackjack. Nó sử dụng cơ chế "thử vận may" (push your luck) vốn thực sự phổ biến trong rất nhiều trò chơi. Nếu bạn được chia một tụ bài có giá trị 16 hoặc 17 điểm, bạn sẽ dừng lại, hay mạo hiểm rút thêm một lá bài nữa — và mất tất cả nếu vượt quá 21? Làm thế nào