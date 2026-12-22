=== FILE ldb-33 ===
<<<PAGE process/env-art.md (tiếp)>>>
## Tài sản mỹ thuật

Sau một số bước lên kế hoạch, các họa sĩ sẽ sản xuất các **asset** mỹ thuật (art assets) -- những vật thể trực quan để đưa trực tiếp vào level (màn chơi). Khác với concept art, đây là thứ mà engine game phải đọc được và là thứ người chơi sẽ nhìn thấy trong game.

Khi sản xuất các asset mỹ thuật, hãy lưu ý:

* **Bản tóm tắt yêu cầu (The Brief).** Nhiệm vụ là gì? Asset này cần làm được gì?
* **Phê duyệt (Approval).** Ai là người góp ý cho asset này? Làm sao chúng ta biết liệu nó có ổn hay không?
* **Phạm vi (Scope).** Mất bao lâu để làm asset này? Những chi tiết nhỏ, hiếm gặp thì xứng đáng ít thời gian hơn.
* **Quy trình làm việc (Workflow).** Cần bao nhiêu bước để làm asset này? Bằng những công cụ nào?
* **Pipeline.** Làm thế nào để xuất asset sang định dạng mà engine có thể đọc được?

Các dự án dài hạn hơn (6+ tháng) với đội ngũ đông hơn (6+ người?) nên chính quy hóa quy trình sản xuất mỹ thuật này để tránh việc phải làm đi làm lại tốn kém, lãng phí công sức và hiểu nhầm khi giao tiếp. Hãy duy trì một bảng tính hoặc bảng kanban để theo dõi công việc, và đưa từng asset đi qua các giai đoạn kiểm thử và đánh giá nhóm khác nhau. Dù tất cả những việc theo dõi đầu việc này ban đầu có thể tạo cảm giác chậm chạp, nhưng giao tiếp tốt và sự rõ ràng sẽ giúp nhanh hơn về lâu dài.

    *Để tìm hiểu thêm về cách tổ chức công việc và giao tiếp trong nhóm, xem* [*Sản xuất (Production)*](broken://pages/-M-a0tN0YseLJA0Q8-po)*.*

![sơ đồ quy trình sản xuất mỹ thuật với ba giai đoạn đánh giá, từ bài nói chuyện "Be your best you by critiquing everything your workmates do" của Hannah Mackintosh tại Play By Play 2021](IMG287)

Hầu hết các asset mỹ thuật cho level là texture 2D hoặc mô hình 3D, nhưng ở phần sau của mục này chúng tôi cũng sẽ nói sơ qua về shader và hiệu ứng đặc biệt (special FX).

### Danh sách asset (Asset list)

Trước khi làm mỹ thuật môi trường (environment art), có thể bạn sẽ cần lập một **danh sách asset (asset list),** tức danh sách toàn bộ các asset mỹ thuật cần thiết cho một cảnh hoặc level cụ thể. Danh sách asset thường ở dạng bảng tính nào đó, liệt kê mức độ ưu tiên và thời gian sản xuất dự kiến của từng asset.

Trong hình bên dưới, họa sĩ đã lập một bảng tính danh sách asset được nhóm theo tháng / tuần. Họ ước tính mình có khoảng 30 giờ làm việc mỗi tuần, và ưu tiên thực hiện blockout (khối thô) cho cảnh / các asset hình học quan trọng nhất của level trước tiên. Vật liệu (material) và các đạo cụ (prop) chi tiết chỉ được làm sau đó, khi phần nền tảng đã được thiết lập.

![một danh sách asset / lịch trình / "kế hoạch chia khối" cho cảnh 3D "The Grand Bath" của Vincent Dérozier, qua ArtStation](IMG288)

### Vật liệu và texture (Materials and textures)

**Texture** là những hình ảnh 2D phủ lên bề mặt 3D của map. Từ những năm 2000 trở đi, chúng ta thường kết hợp nhiều texture lại với nhau thành **vật liệu (material)**, tức các gói texture kèm theo dữ liệu bổ sung như độ nhám, độ bóng, khả năng phát sáng, v.v.

Đối với mỹ thuật môi trường, việc thiết kế và bố cục (layout) của texture rất quan trọng. Không giống như skin nhân vật, chúng ta thường tái sử dụng rất nhiều texture của thế giới xuyên suốt các level. Một texture môi trường lý tưởng cần hoạt động tốt trong nhiều tình huống khác nhau: nó phải lát lặp (tile) tốt trên một bề mặt, đồng thời cũng dễ dàng chia thành các phần có thể tái sử dụng.

    *Để tìm hiểu thêm về việc làm texture và định nghĩa vật liệu, xem* [*Tạo texture (Texturing)*](L345)*.*

![áp texture cho một ngôi nhà thời trung cổ, từ Mount and Blade](IMG289)

### Bộ module (Modular kit)

**Bộ module (modular kit)** là một bộ gạch 3D (3D tileset) tạo nên từ các **module**, tức những khối lưới (mesh) môi trường được thiết kế để khớp nối với nhau theo nhiều cách khác nhau. Các module phát huy hiệu quả cao nhất với những tòa nhà và công trình thường xuyên lặp lại theo lưới (grid), nhưng không hiệu quả bằng đối với các hình khối hữu cơ hoặc tự nhiên.

    *Để tìm hiểu thêm về cách lên kế hoạch, đo đạc và xây dựng các bộ kit, xem* [*Thiết kế bộ module (Modular kit design)*](L128)*.*

![tái sử dụng một đoạn tường module (trái) để xây dựng một căn phòng bo tròn (phải); ví dụ của Lea Kronenberger](IMG290)

Có rất nhiều trường hợp các mesh module sẽ không khớp nối gọn gàng với nhau, đặc biệt là nếu bạn xây dựng lệch lưới (off-grid) hoặc ở các góc khác 90 độ. Tuy vậy, bạn vẫn có thể muốn giữ nguyên một số góc nghiêng hoặc độ dài lẻ nhất định, vì lý do [kích thước chuẩn (metrics)](L25) hoặc để gợi lên cảm giác tự nhiên, bụi bặm, thô ráp không mang tính công nghiệp. Trong những trường hợp này, cứ để các module tự do giao cắt vào nhau, rồi che chỗ giao cắt lộn xộn đó bằng một vật thể khác.

Ví dụ, hãy tưởng tượng bạn có hai mesh sàn hình chữ nhật gặp nhau ở một góc lẻ -- hãy sắp xếp sao cho chúng nối liền mạch nhất có thể, rồi che phần giao nhau bằng một bức tường, cột, tảng đá, thùng hàng, chiếc xe hơi, v.v. Vấn đề đã được giải quyết!

![làm sao nối hai module ở một góc lẻ? cứ che đống lộn xộn đó lại! hình của Joe Wintergreen](IMG291)

### Hero prop / cột mốc (landmark)

hero prop / công trình chính (hero building) nên neo giữ một vị trí quan trọng trong level

đừng đặt hero asset vào những chỗ dở tệ... đừng có ngồi "solo guitar" cho một cái thùng rác, nó chỉ là cái thùng rác thôi, bước tiếp đi nào

Đối với các map nhiều người chơi (multiplayer), những cột mốc độc đáo tạo nên bản sắc cho một khu vực và giúp hình thành các **callout** (tên gọi tắt khu vực), tức những biệt danh ngắn gọn dễ nhớ để người chơi nhanh chóng trao đổi về các phần khác nhau của map.

Bên dưới là một hero asset của Lydia Zanotti cho khu B (site B) trên map Breeze trong Valorant. Tòa tháp lớn trông có vẻ quan trọng và đang hoạt động, với hệ thống máy móc kim loại tối màu độc đáo tương phản với phế tích đá màu be. Thiết kế này hỗ trợ cốt truyện (lore) của game rằng "radianite" (chất phát sáng màu xanh mòng két) là một nguồn tài nguyên quan trọng cần kiểm soát, đồng thời phục vụ chức năng gameplay bằng cách để phần chân tháp thoáng đãng, không có các hình khối hay đường bóng (silhouette) gây xao nhãng. Quan trọng nhất là nó chỉ được dùng duy nhất một lần trên toàn bộ map, khiến khu vực này mang cảm giác đặc biệt và độc nhất.

![concept art vẽ đè (paintover), mô hình lượt đầu và lượt hoàn thiện mỹ thuật (art pass) cuối cùng cho Valorant bởi Lydia Zanotti](IMG292)

### Chi tiết (prop, thảm thực vật, đồ vật lặt vặt, bài trí cảnh)

#### Cây cối

![hình hướng dẫn "General Plant Tips" (Mẹo vẽ thực vật nói chung) của Marie Lazar (pixelbutterfly.com)](IMG293)

với những cây rừng cao, đừng gắn tán lá lên mọi thân cây và hãy đảm bảo có chi tiết ở phần gốc cây <https://www.gamasutra.com/blogs/DannyWeinbaum/20170216/291658/Art_Tips_for_Building_Forests.php>


<<<PAGE process/env-art.md (tiếp)>>>
## Khả năng đọc hiểu (Readability)

**Khả năng đọc hiểu (Readability)** nói về việc liệu người chơi có thể đi dạo quanh level (màn chơi) của bạn và "đọc" được thứ họ đang nhìn thấy hay không. Hãy đơn giản hóa những gì người chơi phải nhìn. Hãy làm cho nó rõ ràng, dễ đọc.

Mục tiêu là giúp người chơi hiểu level như một không gian trọn vẹn, chứ không phải một đống mảnh sàn và đoạn tường ngẫu nhiên.

* Người chơi có đủ thông tin để hiểu trạng thái game hiện tại không?
  * Họ có thể dễ dàng nhìn thấy kẻ địch / các vật thể gameplay từ xa không?
  * Họ có thể nhận biết được kẻ địch đó đang đứng yên (idle), đang hung hăng lao tới (aggro), hay đang bị thương không?
* Người chơi có thể hiểu được đâu là nơi họ đi được và không đi được, đâu là nơi nên đi và không nên đi không?

Khi một level khởi đầu ở dạng [blockout (khối thô)](L4) trừu tượng, nó rất đơn giản và dễ đọc hiểu. Tuy nhiên, khi chúng ta thêm dần các chi tiết hình ảnh vào thế giới, hình học của level trở nên kém tách bạch hơn và rối mắt hơn. Một level sau khi qua bước hoàn thiện mỹ thuật (art pass) mà quá "rối rắm" sẽ trở nên "khó đọc" và gây lúng túng.

![ảnh GIF động minh họa quá trình phát triển hình ảnh và khả năng đọc hiểu cho map de\_cache trong Counter-Strike: Global Offensive, mỹ thuật bởi Shawn Snelling, trích từ GDC 2015: Community Level Design for Competitive CS:GO](IMG294)

Trong ảnh GIF động ở trên, hãy chú ý cách map de\_cache của CS thay đổi từ một level tối, độ tương phản cao với nhiều chi tiết bóng đổ rối rắm sang một level sáng hơn, đổ bóng đều hơn với độ tương phản hình ảnh thấp hơn -- sự nhượng bộ vì khả năng đọc hiểu đó hoàn toàn hợp lý đối với tựa game và đối tượng người chơi ấy.

Một số game như escape room, game tìm đồ vật ẩn (hidden object), hay prop hunt xoay quanh niềm vui của việc lục lọi, phân tích những không gian chật chội rối rắm. Tuy nhiên, các game bắn súng nhiều người chơi (multiplayer) nhịp độ nhanh như Counter-Strike hay Valorant phụ thuộc nặng nề vào phản xạ ngắm bắn trong tích tắc và phán đoán tức thời, và người chơi các game này rất dễ đổ lỗi thất bại cho một level khó đọc hiểu.

Khi bạn thực hiện art pass cho level và bài trí cảnh (set dressing), sự tích tụ của các chi tiết này có thể ảnh hưởng đến cách người chơi hiểu không gian.

![tài liệu hướng dẫn phong cách nội bộ về khả năng đọc hiểu của dây thường xuân trong The Last Of Us Part 2 (2020) bởi John Sweeney](IMG295)

Ví dụ, khi thực hiện art pass cho môi trường trong The Last Of Us Part 2, các họa sĩ của Naughty Dog đã dùng độ phủ của dây thường xuân (xem hình trên) để báo hiệu những tòa nhà bỏ hoang bị đóng kín, đồng thời dọn sạch dây thường xuân ở những tòa nhà mở mà người chơi nên bước vào. Cũng hãy để ý cách dây thường xuân làm phẳng cấu trúc mặt tiền. Người chơi không còn phải soi từng ô cửa sổ để tự hỏi liệu có chui vào được hay có liên quan gì không -- một tòa nhà bị dây thường xuân nuốt chửng hoàn toàn có nghĩa là nó đã đóng kín, và quy về thành một mảng xanh đơn giản. Do đó, dây thường xuân đóng vai trò đơn giản hóa môi trường thị giác và hỗ trợ định hướng cho người chơi. Miễn là tất cả các designer và họa sĩ duy trì sự nhất quán trong cách sử dụng dây thường xuân, hiệu ứng thảm thực vật trang trí này sẽ mang một ý nghĩa mới vượt xa chuyện trông trò chơi có xịn sò và đắt tiền đến đâu.

Nhưng bí mật nằm ở đây: mọi thứ đều là dây thường xuân, *mọi thứ trong mỹ thuật môi trường (environment art) đều có chức năng đọc hiểu.* Khi bạn thực hiện art pass cho bất kỳ phần nào của level, bạn đang tinh chỉnh các quy luật thị giác giúp người chơi suy luận về logic không gian.

     *Khả năng đọc hiểu cũng phụ thuộc rất lớn vào* [*khối (massing)*](L13)*,* [*kích thước chuẩn (metrics)*](L25)*, và* [*bố cục hình ảnh (composition)*](L26)*.*

### Gom cụm (Clustering)

Để giúp người chơi phân tích và hiểu thế giới game dễ dàng hơn, hãy thử sắp xếp phần bài trí cảnh thành từng cụm các chi tiết có liên quan với nhau. Sự gần gũi, tương đồng và tính kết nối ngầm giúp chúng ta nhìn nhận các vật thể theo nhóm và theo quy luật. Điều này tương ứng với [thuyết nhận thức Gestalt](L346).

Để tạo một mỏm đá nhô ra, hãy đặt một tảng đá, rồi nhân bản, thu nhỏ, xoay và dịch lệch đi một chút... rồi lặp lại. Để tạo một khu rừng, hãy đặt một cái cây, rồi nhân bản, thu nhỏ, xoay và dịch lệch đi một chút... rồi lặp lại. Bạn có thể lặp lại quy trình này cho bất kỳ loại bài trí cảnh tự nhiên nào, hay thậm chí cho các bố cục cảnh quan của mình. Hãy cố gắng xây dựng các bố cục này theo cấu trúc fractal bất đối xứng, để mang lại cảm giác logic lặp lại và sự nhất quán cho cách đặt prop.

![các cụm "fractal" gồm đá, cây cối, địa hình, và thậm chí cả xô nước, từ cuốn art bible của Allods Online bởi Anton Lavrushkin](IMG296)

### Màu sắc và sắc độ (Color and value)

Tránh dùng những màu có độ bão hòa quá cao, hãy chừa không gian cho ánh sáng... nếu bạn làm một texture quá đỏ, nó sẽ chẳng thể đỏ hơn được nữa. Một số game cũng có thể dành riêng các quy ước mã màu nhất định (chỉ thùng thuốc nổ mới có màu đỏ! chỉ cửa mới được có màu xanh dương và cam!)

Độ chuyển sắc (gradient) mượt mà (không bị nhiễu) nhưng vẫn tránh bị phẳng lì (có phân cấp rõ ràng)

Trong ảnh GIF ví dụ bên dưới của map "Castillo" từ Overwatch, hãy chú ý cách mặt đất nhìn chung tối hơn các bức tường xung quanh; texture tường trơn giản với rất ít chi tiết gây nhiễu; màu đỏ và hồng nhìn chung được dành riêng cho các mặt phẳng sàn và mái.

![ảnh GIF ví dụ so sánh quá trình từ blockout đến art pass của map "Castillo" bởi Helder Pinto (và những người khác), cho Overwatch](IMG297)

### Tính chất vật liệu (Materiality)

Vật liệu (material) là một thuật ngữ kỹ thuật cụ thể chỉ một nhóm texture được đưa vào engine game -- nhưng ở nghĩa rộng hơn, "vật liệu" cũng ám chỉ **tính chất vật liệu (materiality)** -- cảm giác chung, chất liệu, khối lượng và bản chất vật lý được thể hiện qua bề mặt trực quan.

Lý tưởng nhất là một texture môi trường nên được nhận diện rõ ràng như một vật liệu có thật ngoài đời. Texture đó có thực sự mang lại cảm giác được làm từ gạch hay đá không? Nó có quá bóng để tạo cảm giác là bê tông không? Kính hay gỗ trông có giòn dễ vỡ hay chắc chắn không? Khả năng nhận diện vật liệu thường rất quan trọng đối với gameplay; ví dụ, tiếng bước chân và khả năng xuyên đạn là những cơ chế phổ biến trong các game bắn súng chiến thuật, và chúng dựa vào việc người chơi hiểu rõ loại vật liệu mình đang bước lên / bắn vào.

Theo quy tắc chung, hầu hết các họa sĩ đều cố gắng tạo ra những texture thể hiện vật liệu rõ ràng và tách bạch. Một texture gỗ vẫn phải trông ra chất gỗ từ khoảng cách 50 mét, và một texture kim loại bóng phải mang lại cảm giác khác với một texture nhựa bóng.

     *Để tìm hiểu thêm về texture và vật liệu, xem* [*Tạo texture (Texturing)*](L345)*.*

![các texture thế giới khác nhau truyền tải những đặc tính bề mặt và vật liệu khác nhau; texture bởi Marie Lazar (từ 80 Level)](IMG298)

### Tránh tâm lý học hình khối và màu sắc

**Tâm lý học hình khối và màu sắc (Shape and color psychology)** là các học thuyết cho rằng hình khối / màu sắc truyền tải những ý niệm phổ quát và tác động đến hành vi.

Mặc dù các họa sĩ thường khao khát sở hữu sức mạnh bí mật có thể thao túng con người, chúng tôi cho rằng **tâm lý học hình khối và màu sắc không hiệu quả đối với level design**. Bản thân các hình khối hình học trừu tượng và màu sắc không tự khiến tất cả con người cảm thấy giống nhau hay truyền đạt cùng một ý niệm. Những học thuyết ngây thơ này không nắm bắt được sự phức tạp phong phú của nghệ thuật và văn hóa, hiểu sai tâm lý học cơ bản, và làm lu mờ những công cụ thiết kế hữu ích hơn rất nhiều. Không có chúng thì bạn sẽ làm tốt hơn đấy.

    *Để tìm hiểu thêm, xem* [*Tâm lý học hình khối và màu sắc (Shape and color psychology)*](L27)*.*


<<<PAGE process/env-art.md (tiếp)>>>
## Cách thực hiện art pass

Có nhiều cách tiếp cận khi thực hiện art pass (hoàn thiện mỹ thuật), nhưng dưới đây là một số lời khuyên chung:

* **LÀM VIỆC THEO TỪNG VÒNG LẶP** qua nhiều giai đoạn, đừng cố gắng tạo ra phiên bản hoàn thiện 100% ngay lập tức cho từng asset. Bạn cần thấy các asset mỹ thuật tương quan với nhau ra sao, trong đúng bối cảnh, để biết liệu một asset đã "xong" hay chưa. Khi được bao quanh bởi các chi tiết mỹ thuật khác trong thế giới game, đôi khi một asset mới xong 50% thực ra lại đã "đủ xong" 100%.
* **THỰC HIỆN ART PASS CÓ TRỌNG TÂM,** đừng chỉ tô vẽ ngẫu nhiên chỗ này một ít, chỗ kia một ít. Hãy cố gắng đẩy tiến độ ở những phần cụ thể của level (màn chơi), theo những hướng hoặc chủ đề cụ thể, để bạn có thể nhận được phản hồi về các thay đổi của mình. Nếu bạn làm art pass một cách tùy hứng, rời rạc, người khác sẽ khó góp ý cho bạn hơn.
* **BẮT ĐẦU TỪ CÁI LỚN**, và để dành các chi tiết nhỏ hơn cho những lượt art pass sau. Hãy xác định các hình khối cơ bản và khối (massing), bảng màu và các chủ đề chính trước tiên. Rồi sau khi đã làm chuẩn mọi thứ nền tảng, cuối cùng bạn mới chuyển sang điêu khắc từng viên sỏi hay vẽ các vết bẩn ố.

Với mỗi ảnh GIF động ví dụ bên dưới, hãy thử đếm số lượt lặp art pass.

![chuỗi các lượt art pass cho tựa game pixel art 2D Minit, được đăng bởi Kitty Calis (qua Twitter)](IMG299)

![chuỗi các lượt art pass và vòng lặp cho một sản phẩm portfolio của Kieran Goodson (qua 80 Level)](IMG300)

### Tạo map trưng bày / nhà kho / "sở thú" prop (prop zoo)

Tương tự như các map sân chơi thử kích thước chuẩn (metrics) và các bài kiểm tra vòng lặp cho bộ module (modular kit), cách tốt nhất để kiểm chứng mỹ thuật môi trường (environment art) là thử sử dụng nó ngay trong game. **Hãy tạo một cảnh hoặc level chứa mọi prop / asset mỹ thuật, rồi đi dạo quanh trong đó.**

Charles Boury, giám đốc mỹ thuật của Caravan Sandwitch, đưa ra lời khuyên sau về các cảnh trưng bày (showcase):

> *Tôi thường tạo ra: ShowcaseCharas cho mọi nhân vật, ShowcaseProps cho cái nhìn tổng quan kiểu Ikea về mọi prop trong game, ShowcaseMats cho góc nhìn dạng lưới của mọi vật liệu dưới các điều kiện ánh sáng khác nhau, và ShowcaseUI cho một cảnh nơi tôi có thể thử tương tác với mọi thành phần UI.*
>
> *Hãy chú ý từ "mọi". Những danh sách đầy đủ giúp bạn bao quát toàn bộ nội dung game và xây dựng sự tự tin. Khi bạn làm việc với, chẳng hạn, UI nhặt đồ, bạn có thể kiểm tra nó với tất cả các vật phẩm có thể nhặt được. Khi bạn tự hỏi "Màu đỏ có được dùng trên nhân vật nào không?", hoặc khi cả nhóm hỏi bạn một câu cụ thể như "có bao nhiêu prop đang dùng va chạm phức tạp thay vì đơn giản và tại sao?", bạn có thể tự tin trả lời.*

![ảnh chụp trong trình biên tập của cảnh ShowcaseProps cho Road 96, bởi Charles Boury qua ["Thiết lập cảnh cho chỉ đạo mỹ thuật" (Scene setup for art direction)](L344)](IMG280)

> *Là một giám đốc mỹ thuật, tôi hướng tới một phong cách cụ thể. Tôi không chỉ tập trung vào một prop hay một nhân vật đơn lẻ. Tôi luôn nhìn vào bức tranh tổng thể, sự thống nhất về mặt nghệ thuật. Vậy làm thế nào để tôi giúp cuộc sống của mình dễ dàng hơn vì mục tiêu này?*
>
> *Tôi muốn thấy một cách sắp xếp có tổ chức của tất cả các prop để kiểm tra bảng màu, đường bóng (silhouette) và mức độ chi tiết của chúng. Một nhà kho đẹp mắt sẽ rất tuyệt, với tất cả các prop trong game được gom nhóm gọn gàng theo danh mục, xếp ngay ngắn trên một lưới, để tôi có thể so sánh chúng và chọn xem cái nào cần cải thiện. Những phần nào của game cần sự nhất quán hơn? Làm thế nào tôi có thể biến tấu bộ kit này để tạo ra thứ gì đó độc đáo?*
>
> \-- Charles Boury, trích từ ["Thiết lập cảnh cho chỉ đạo mỹ thuật" (Scene setup for art direction)](L344)

<div data-full-width="true">![ảnh chụp trong trình biên tập của level thử nghiệm nhà kho prop cho Caravan Sandwitch, bởi Charles Boury qua ["Thiết lập cảnh cho chỉ đạo mỹ thuật" (Scene setup for art direction)](L344)](IMG281)</div>


<<<PAGE process/env-art.md (tiếp)>>>
## Ví dụ về các lượt art pass

### "Icebox" cho Valorant (Riot Games)

Vì Valorant là một game bắn súng nhiều người chơi (multiplayer) mang tính cạnh tranh, phụ thuộc vào sự [cân bằng](L6) map chính xác, Riot đã điều chỉnh quy trình art pass của họ để giữ nguyên tối đa bản blockout (khối thô) của level designer. Trước khi bước vào giai đoạn sản xuất mỹ thuật và thêm chi tiết, các map của Valorant trải qua các giai đoạn greybox ([blockout](L4)) và [chơi thử (playtest)](L5) kéo dài hàng tháng trời, cũng như vài lượt *art blockout* ban đầu để kiểm tra bảng màu mẫu và [khối (massing)](L13). Giai đoạn *art blockout* này cho phép các level designer có thêm thời gian để tiếp tục chỉnh sửa hình học của level (màn chơi), và chuyển những điều chỉnh đó ngược lại cho các họa sĩ với mức lãng phí tối thiểu. Việc kéo dài giai đoạn blockout giúp cải thiện lượt art pass cuối cùng và mở ra nhiều cơ hội phối hợp hơn giữa các bộ phận.

> Trước khi các họa sĩ 3D có thể chạm tay vào một map, Trưởng nhóm Mỹ thuật (Art Lead) và Giám đốc Sáng tạo (Creative Director) của chúng tôi làm việc ở cấp độ rất tổng quan cùng các họa sĩ concept để lặp đi lặp lại nhằm tìm ra một diện mạo mang tính biểu tượng cho các map bằng một loạt concept giàu trí tưởng tượng (blue-sky concept). Ở giai đoạn này có rất nhiều trao đổi qua lại giữa họa sĩ và ban lãnh đạo dự án để đảm bảo map đi đúng với mạch truyện của VALORANT, có sự đa dạng về mặt thị giác, và quan trọng nhất là phải là thứ khiến cả nhóm thực sự hào hứng khi bắt tay vào làm.
>
> Sau khi định hướng tổng thể đã được chốt, các họa sĩ concept bắt đầu đi vào từng địa điểm và khu vực call-out cụ thể trên map dựa trên bố cục (layout) greybox. Ở giai đoạn này, các họa sĩ concept cố gắng bao phủ càng nhiều khu vực trên map càng tốt trước khi các họa sĩ 3D nhảy vào và bắt đầu dựng mô hình các hình khối kiến trúc cơ bản.

![quy trình từ greybox sang "art blockout" rồi đến "sản xuất mỹ thuật" của map Icebox cho Valorant (qua PlayValorant.com)](IMG301)

> Chúng tôi cố gắng dựng mô hình và đưa các hình khối kiến trúc cơ bản vào map trước khi bắt đầu trải UV (unwrap) và làm texture cho chúng. Khi bắt đầu thêm màu lên các mesh, chúng tôi đảm bảo chúng không quá tối, đặc biệt là ở các không gian nội thất. Mục tiêu ở đây là duy trì sự trọn vẹn của gameplay bằng cách đảm bảo môi trường không cản trở sự rõ ràng, và các nhân vật luôn hiện lên rõ nét.
>
> Về phần làm texture, chúng tôi chủ yếu sử dụng tiling texture (texture lát lặp) và trim sheet trên các tòa nhà và công trình lớn. Chúng được tạo ra bằng nhiều phần mềm như Zbrush, Substance Designer, Substance Painter và Photoshop. Chúng tôi vẫn dùng texture tùy chỉnh riêng cho các prop khi cần thiết, chẳng hạn như chiếc máy pha cà phê trong nhà bếp, hay chiếc xe nâng gần khu A (A-site).
>
> \[...] Để hạn chế nhiễu thị giác, chúng tôi đảm bảo các vật liệu của mình có sắc độ tương đồng nhau và không có quá nhiều độ tương phản hay vùng tối. Chúng tôi cũng có thể cải thiện độ rõ ràng bằng cách dùng đèn để chiếu sáng các khu vực tối, hoặc chiếu điểm vào những không gian mà bạn muốn có tầm nhìn rõ nhất có thể, chẳng hạn như điểm đặt Spike hay một góc thường xuyên bị rình nhìn (peek).
>
> \-- trích từ ["Mỹ thuật môi trường các map trong Valorant" (The Art of Valorant Map Environments)](L347) bởi Lydia Zanotti

![quá trình phát triển khu vực "Kitchen" trong "Icebox" từ blockout sang art blockout; hành lang đã biến thành một căn phòng! (qua PlayValorant.com)](IMG302)
