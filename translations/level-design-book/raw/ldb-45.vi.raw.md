=== FILE ldb-45 ===
<<<PAGE studies/irl/disneyland.md (tiếp)>>>
## Các phân tích level design trước đây về Disneyland

Bài nói chuyện tại GDC 2009 ["Everything I Learned About Level Design I Learned From Disneyland"](L456) của Scott Rogers chịu trách nhiệm phần lớn cho cách hiểu phổ biến của ngành chúng ta về Disneyland. Trong bài nói chuyện của mình, Rogers tập trung vào một vài bài học cốt lõi kèm rất nhiều ảnh chụp minh họa:

* [Nhịp độ (Pacing)](L24): mỗi điểm tham quan ở Disneyland đều mang đến nhiều nhịp chủ đề rõ ràng khi bạn đi xuyên qua nó.
* [Định hướng (Wayfinding)](L11): Disneyland tổ chức từng khu vực theo chủ đề xoay quanh một "weenie" trung tâm — một cột mốc (landmark) lớn, cực kỳ dễ thấy với tầm nhìn (sightline) xa nhằm kéo du khách tiến về phía nó. Walt Disney gọi chúng là weenie vì ông lập luận rằng những chiếc "xúc xích" (cột mốc) này thu hút đám "chó" (du khách).
* [Dòng chảy (Flow)](L10): để tạo ảo giác về sự tự do và khuyến khích biến hóa trong di chuyển, các lối đi thường phân nhánh một cách không đáng kể và luôn dẫn du khách quay trở lại đường chính (critical path).
* [Kể chuyện](L32): mọi điểm tham quan đều kết hợp một chuỗi phát triển nhất quán của các chi tiết kiến trúc, bài trí bối cảnh (set dressing), và các yếu tố kể chuyện bằng môi trường (environmental storytelling) khác để giúp du khách đắm chìm trong lúc xếp hàng chờ chơi trò chơi.

Main Street của Disneyland chủ yếu được biết đến như một ví dụ về [phối cảnh cưỡng bức (forced perspective)](L457), tạo ảo giác về chiều cao trong khi tốn ít không gian hơn. Các tòa nhà dọc theo Main Street được xây ở tỷ lệ 3⁄4 ở tầng một, rồi 5⁄8 ở tầng hai, và tỷ lệ 1⁄2 ở tầng ba — giảm tỷ lệ đi 1⁄8 sau mỗi tầng lên cao.

Một bài nói chuyện gần đây hơn tại Full Indie Summit 2019 là ["Put A Castle In the Middle - Design Lessons from Disneyland and Zelda"](L458) của Shane Neville cũng nhấn mạnh những điểm tương tự: weenie, kể chuyện bằng môi trường, những lối đi rộng để khám phá. Cũng giống như Rogers, Neville là một fan bự của Disney và coi lời của Walt Disney như chân lý tuyệt đối.

![các slide phân tích weenie từ "Everything  Learned About Level Design I Learned from Disneyland" của Scott Rogers, GDC 2009 (https://mrbossdesign.blogspot.com/2009/03/everything-i-learned-about-game-design.html) ](IMG391)

Giờ thì, các luận điểm và giả định thiết kế của họ không hề sai. Rất nhiều du khách đến Disneyland với mục tiêu thu lượm thật nhiều chi tiết và chơi càng nhiều trò càng tốt, muốn được "dẫn dắt" và khám phá một không gian.

Tuy nhiên, là những level designer, chúng tôi biết rằng ý đồ của mình không phải lúc nào cũng chuyển hóa thành trải nghiệm thực tế của người chơi, và ý đồ thiết kế đằng sau Disneyland cũng không nên được tin ngay theo nghĩa đen. Rogers và Neville đưa ra những luận điểm hay, nhưng tình yêu cuồng nhiệt của fan dành cho Disneyland lại không cho thấy bức tranh toàn cảnh.

Sẽ ra sao nếu Disneyland không phải là nơi tốt nhất để bắt chước? Sẽ ra sao nếu thực tế nó vẫn có những vấn đề và khiếm khuyết? Kể cả khi Disneyland thành công, sẽ ra sao nếu nó không thể áp dụng cho video game?

Và nếu đội ngũ thiết kế công viên của Disney tài năng đến thế, làm sao chúng ta dung hòa điều đó với những thất bại bẽ mặt của [California Adventure](L459) và [Euro Disney](L460) — nhỡ đâu Disneyland chỉ là một cú ăn may thì sao? Nếu Disney thậm chí còn chẳng thể ra mắt các công viên giải trí mới một cách ổn định, thì những nguyên tắc thiết kế công viên giải trí này có thực sự hữu ích không?

{% embed url="<https://youtu.be/SFE8RlKlLCE?t=471>" %}
Tập phim "Defunctland" về "The Failure of Euro Disneyland" (Thất bại của Euro Disneyland) và cách khán giả Pháp ghét cay ghét đắng thứ về cơ bản là bản sao của công viên ở Anaheim, dù nó được "chế tác tỉ mỉ"; phần phân tích chi tiết về Euro Disney bắt đầu từ 7:50
{% endembed %}


<<<PAGE studies/irl/disneyland.md (tiếp)>>>
## "Bạn phải trả tiền cho đời sống công cộng"

Bài phê bình kiến trúc nổi tiếng nhất về Disneyland tập trung vào chức năng xã hội rộng lớn hơn của nó tại Nam California. Bất chấp các chiến dịch tiếp thị, Disneyland không tồn tại trong một chiều không gian phép thuật hoàn toàn tách biệt khỏi nỗi khốn khổ trần tục của con người: nó tọa lạc ngay trong Anaheim, California — một vùng ngoại ô đô thị hóa dày đặc ở phía bắc Quận Cam. Chúng ta phải hiểu Disneyland trong mối tương quan với môi trường xung quanh nó.

Trong bài viết ["You Have To Pay for the Public Life" (1966)](L461), kiến trúc sư hậu hiện đại [Charles Moore](L462) mở đầu bằng ba nhận xét:

1. Hầu hết các thành phố châu Âu, cũng như nhiều thành phố bờ đông nước Mỹ, đều đi theo mô hình Địa Trung Hải với một quảng trường công cộng rộng lớn ở trung tâm — khoảng đất mở mà tất cả chúng ta cùng đồng thuận dành riêng cho mục đích sinh hoạt cộng đồng. Chúng ta trao cho không gian này một tầm quan trọng công cộng, một "tính tượng đài" thôi thúc mọi người đổ về đó và dạo bộ xung quanh.
2. Các thành phố ở California không có những trung tâm đô thị đúng nghĩa. Khu trung tâm Los Angeles và San Francisco có lượng người đi bộ tương đối thưa thớt, đặc biệt vắng vẻ nhất là quanh những tòa thị chính khá thiếu sức sống của họ. Thứ gần giống kiến trúc công cộng mang tính tượng đài nhất ở Los Angeles lại là nút giao đường cao tốc.
3. Người California lái ô tô đi khắp nơi và "trôi nổi" với rất ít sự gắn bó vào một trung tâm đô thị nào, điều này hòa quyện với lời hứa tự do của Hollywood. Sự nhân tạo, mộng tưởng và trình diễn nằm ngay trung tâm văn hóa Nam California. Chúng ta có thể trở thành bất cứ thứ gì mình muốn.

Sau đó Moore phê bình kiến trúc công cộng trên khắp California, lập luận rằng chẳng có công trình nào thực sự làm điểm neo cho công chúng. Nhưng theo cách rất hậu hiện đại của riêng mình, ông cũng thừa nhận rằng có lẽ việc đi bộ đã bị đánh giá quá cao còn lái xe đi khắp nơi mới là thứ gây nghiện cực độ. Ông chỉ ra mái vòm đồ sộ và những bức tường cao kỳ lạ của [Tòa án Quận Santa Barbara (Santa Barbara County Courthouse)](L463) — một phim trường để lái xe chạy xuyên qua, thứ kiến trúc giả tạo nhưng lại đạt được đúng ý đồ của nó. Kiến trúc dân sự California, ở trạng thái đỉnh cao nhất, thoát ly khỏi truyền thống châu Âu trong khi vẫn mang chất Tây Ban Nha còn đậm hơn cả Tây Ban Nha.

![Tòa án ("Courthouse") Quận Santa Barbara năm 1965, ảnh chụp bởi Charles Moore từ "You Have To Pay For The Public Life"](IMG392)

Tuy vậy, Moore lập luận rằng người California thực sự vẫn muốn được đi dạo trong một trung tâm đô thị, và bằng chứng cho điều đó chính là Disneyland. Ông là kiến trúc sư đầu tiên viết về nó một cách nghiêm túc, chỉ 10 năm sau khi công viên mở cửa:

> "Disneyland, xem ra, trở nên vô cùng quan trọng và thành công chính vì nó tái tạo lại tất cả những cơ hội để tương tác với một môi trường công cộng — thứ mà đặc biệt Los Angeles không còn nữa. Nó cho phép trò nhập vai diễn kịch, vừa để người khác xem vừa để tự mình tham gia, trong một không gian công cộng. Ở một nơi khó ngờ nhất có thể hình dung, ngay sát Xa lộ Santa Ana, cách Tòa Thị chính Los Angeles chỉ hơn một giờ một chút, giữa một biển ngoại ô vô định không thể vẽ bản đồ, Disney đã dựng nên một chốn đến, thậm chí là cả một thế giới công cộng trọn vẹn, đầy ắp những sự kiện nối tiếp nhau, những màn kịch lớn nhỏ, đầy những tầng bậc của tầm quan trọng và sự phấn khích, với cơ hội để trải nghiệm ở tốc độ của những chiếc xe trượt băng lao như tên lửa (hay chính những quả tên lửa lao vút đi cũng vậy) hoặc của những chuyến xe điện ngựa kéo. Một con phố Main Street kiểu Mỹ khoảng năm 1910 là chủ đề chính, làm nền cho những mộng tưởng cổ tích, các tình huống phiêu lưu miền viễn tây, rừng rậm và thế giới tương lai tung hoành. Và toàn bộ sự đa dạng này, bằng sự nhạy bén không chệch một ly, đều được căn chỉnh để phục vụ kiểu nhập cuộc chẳng chút ngượng ngùng mà dường như vào thời điểm này trong lịch sử, chúng ta đang khao khát. \[...]
>
> Không một góc cạnh thô ráp nào làm hỏng bức tranh ở Disneyland; mọi thứ đều tinh tươm không tì vết hệt như trong những ngôi làng hài kịch ca nhạc mà Hollywood đã bày ra cho chúng ta thưởng lãm suốt ba thế hệ qua. Những thanh niên ưa nhìn, mặc trang phục bảnh bao quét sạch vỏ kẹo cao su gần như trước cả khi chúng kịp rơi xuống vỉa hè sạch bóng. Mọi thứ đều vận hành trơn tru, theo cái cách mà dường như thế giới bên ngoài không còn làm được nữa.

> Ngay lúc tôi viết những dòng này, Berkeley — nơi chưa lâu trước đây từng tự hào đón nhận một cụm đài phun nước giữa con phố chính, chỗ tàu điện liên đô thị từng chạy qua và từ đó ô tô vẫn đỗ lại — vừa thông báo rằng các đài phun nước sắp bị tắt vĩnh viễn, bởi công dụng công cộng chính mà người ta nghĩ ra cho chúng cho đến giờ là đổ chất tẩy rửa vào đó, và thành phố không kham nổi chi phí thông rửa đường ống liên tục. Cuộc sống ở Disneyland không như thế; nó chân thực hơn nhiều: đài phun nước phun trào, thác nước tung bọt, những bóng đèn nhỏ thắp sáng hàng cây về đêm, và mọi thứ đều sạch sẽ.

![Main Street USA (trái) và New Orleans Square (phải) tại Disneyland năm 1966, ảnh chụp bởi Charles Moore từ "You Have To Pay For The Public Life"](IMG393)

Moore cho rằng [Main Street, USA](L464) là phần quan trọng nhất của Disneyland bởi nó mô phỏng điều mà người Mỹ muốn tin về bản thân mình, trong khi Fantasyland mang chủ đề cổ tích lại là phần yếu nhất vì nó có cảm giác quá giả vờ. Mộng tưởng chính trị mạnh mẽ hơn mộng tưởng kỳ ảo.

Moore cũng đánh giá nhiều trò chơi khác nhau của Disneyland trong một cuốn sách sau đó là *The City Observed: Los Angeles—A Guide to Its Architecture and Landscapes (1984).* Đây là những gì ông nói về The Haunted Mansion:

> The Haunted Mansion là một trò chơi đầy khiếm khuyết, chỉ riêng vì thái độ tự mãn và trịch thượng mà nó dành cho các hồn ma, đơn giản chỉ vì họ đã chết. Dẫu vậy, nó chắc chắn là một trong những chuỗi không gian điêu luyện, tinh vi và cuốn hút nhất trên hành tinh. Sẽ rất hữu ích nếu nhìn trò chơi này như một tiến trình đi từ bên ngoài sự kiện — nơi người quan sát và vật được quan sát còn giữ một khoảng cách nhất định — tiến vào bên trong, nơi người quan sát, cả tâm trí lẫn thể xác, đã bước hẳn vào bên trong vật được quan sát, để rồi cuối cùng nó bao trùm lấy anh ta và thậm chí đến đoạn kết còn tìm cách xâm nhập vào chính anh ta.

### Level design như một sự tư nhân hóa đời sống công cộng

Hơn năm mươi năm sau, phân tích cốt lõi của Moore vẫn đứng vững.

Disneyland đại diện cho một lời hứa dân sự mà nhiều người California không còn trông đợi từ chính quyền địa phương của họ nữa. Khi đó Disney có thể thu tiền tầng lớp trung lưu cho đặc quyền nhập vai như thể họ không hề đang sống trong một thành phố thất bại, đang lao dốc trong cuộc khủng hoảng suy giảm dịch vụ công và mối đe dọa hạn hán thường trực. Vỉa hè sạch sẽ, đài phun nước đường phố hoạt động tốt và màu sắc tươi sáng chỉ trở nên đáng kinh ngạc khi bạn đang sống trên một vỉa hè bẩn thỉu với những đài phun nước hỏng hóc và lớp sơn bong tróc.

Để trốn khỏi cảnh khốn cùng, bạn chỉ cần mua một tấm vé. Miễn là bạn đủ tiền.

Disneyland buộc chúng ta phải tự hỏi: thế nào là level design có đạo đức và có trách nhiệm với xã hội? Ai đang sống trong các level (màn chơi) của chúng ta và kiểu "đời sống công cộng" nào mà các map của chúng ta tạo điều kiện cho tồn tại? Nếu các level là những Disneyland, thì trong video game, thứ gì tương đương với vùng ngoại ô Anaheim bao quanh nó?

![bản đồ vệ tinh của Disneyland (ở giữa) đặt trong bối cảnh thành phố Anaheim xung quanh vào năm 2021](IMG394)


<<<PAGE studies/irl/disneyland.md (tiếp)>>>
## Kiến trúc của sự trấn an

Các nhà phê bình kiến trúc về sau phần lớn đều hoạt động dưới cái bóng của Moore: hoặc đẩy mạnh phê phán xã hội để lên án chủ nghĩa tư bản trơ trẽn của Disneyland, hoặc nhấn mạnh thái độ hậu hiện đại hư vô để ôm ấp Disneyland như một tương lai táo bạo bên cạnh những ngọn hải đăng như Las Vegas.

Năm 1997, Trung tâm Kiến trúc Canada (Canadian Center of Architecture) đã tổ chức một cuộc triển lãm mang tên ["The Architecture of Reassurance: Building the Disney Theme Parks"](L465) do Karal Ann Marling làm giám tuyển, nhằm tìm kiếm một lối đi thứ ba — lần theo lịch sử phát triển của công viên, và thậm chí có thể đo lường phần nào ảnh hưởng của nó lên quy hoạch đô thị Mỹ:

> Trước hết, Walt bất mãn với Los Angeles và với các thành phố Mỹ khác cùng thời đại với ông, thập niên 1940 và 1950. Ông bất mãn bởi trong mắt ông, thành phố Mỹ đã biến thành một môi trường hoàn toàn hỗn loạn: ô tô phóng vù vù khắp nơi, những vùng ngoại ô thiếu quy hoạch, không có chút mạch lạc thị giác nào, không có cảm giác an toàn và yên tâm. Tuy nhiên, Walt Disney cũng quan tâm đến việc xây dựng chủ đề. Cụ thể, ông hứng thú với diện mạo quá khứ của thành phố Mỹ, miền Tây biên viễn, đời sống thị trấn nhỏ như ông còn nhớ vào buổi giao thời đầu thế kỷ. Cuối cùng, tôi nghĩ ông muốn tạo ra một nơi mà con người có thể cảm thấy an toàn và được trấn an.
>
> Chúng tôi gọi triển lãm này là “Kiến trúc của sự trấn an” (The Architecture of Reassurance) bởi tại mọi điểm trong thiết kế các công viên giải trí của Disney, bạn đều cảm thấy an toàn, vững tâm — bạn cảm thấy như thể mình luôn biết mình đang đứng ở đâu trong không gian.

![ảnh chụp khu trưng bày sắp đặt "Main Street U.S.A." với concept art và mô hình, từ triển lãm "The Architecture of Reassurance" (1997) tại CCA. https://www.cca.qc.ca/en/articles/issues/9/let-us-assure-you/32768/touring-the-architecture-of-reassurance](IMG395)

Cây bút Tom Vanderbilt của tạp chí Harvard Design Magazine đã phác thảo luận điểm của triển lãm trong bài ["It’s a Mall World After All: Disney, Design, and the American Dream"](L466), một lần nữa tập trung vào Main Street:

> Dù “Main Street” chỉ là một trong rất nhiều điểm tham quan ở các công viên giải trí, nó lại gần gũi với trái tim của Disney nhất — nó không dựa trên một sản phẩm nào của Disney mà dựa trên lịch sử cá nhân và ký ức của chính ông. Đây cũng là khu vực thể hiện rõ nhất “kiến trúc của sự trấn an”: tất cả những nét chấm phá về kiến trúc và môi trường, từ bảng màu hài hòa cho đến sự vắng bóng của rác thải (một tờ “báo” của Main Street đã sớm bị ngừng phát hành vì người ta cho rằng những tờ báo bị vứt bỏ sẽ làm đường phố bừa bộn) cho tới tỷ lệ tòa nhà 5/8 trứ danh (thứ đã “biến con phố thành một món đồ chơi”, như cách Disney nói), tất cả phối hợp cùng nhau để mang lại một cảnh quan dễ tiếp cận nơi cả Disney lẫn du khách đều có thể lập tức cảm thấy “như ở nhà”. Mang chất Frank Capra hơn là Frank Lloyd Wright, Main Street của Disney là một thiên đường bình dân được thiết kế để du khách cảm thấy thoải mái, chứ không phải để họ choáng ngợp trước thành tựu của những kẻ tự xưng là “nguồn suối” thiên tài kiến trúc. \[...]
>
> \[...] “Main Street hoàn toàn không gây đe dọa về mặt thẩm mỹ,” Marling viết, “khác biệt ở điểm đó so với các khu phố mua sắm ven đường (strip mall) và đường phố thực tế nơi mỗi cửa hàng đều đấu đá với hàng xóm trong một bản tạp âm kích thích thị giác đầy bất an.” \[...] Disney gắn bó với ký ức Main Street của mình đến mức ban đầu ông cố gắng lấp đầy nơi này bằng những loại cửa hàng bán lẻ thường thấy ở một thị trấn nhỏ, thay vì các quầy bán đồ lưu niệm lặt vặt và cửa hàng thức ăn nhanh đặc trưng của công viên giải trí. “Disneyland đã phải chật vật duy trì danh sách khách thuê gồm các cửa hàng giày dép và những tiệm quần áo chuyên biệt, không phải vì người ta đến công viên để mua giày lười hay đồ lót mà vì con phố Main Street trong ký ức của Walt từng có chúng,” Marling viết. Nhưng rõ ràng mộng tưởng của du khách không bao gồm việc mua những món hàng vốn có sẵn ở quê nhà (và ngày càng xuất hiện nhiều trong các trung tâm thương mại, chứ không phải trên Main Street), nên rốt cuộc các cửa hàng ở đó chỉ còn bán hàng lưu niệm của Disney. \[...]

![ảnh chụp Main Street U.S.A. tại Disneyland, khoảng năm 1960 bởi Tom Simpson; theo giấy phép CC-NC-ND 2.0](IMG396)

> Một trong những ấn tượng bền bỉ nhất từ The Architecture of Reassurance là cần ít đến mức nào để thực sự tạo nên một cảm giác về nơi chốn (sense of place) — một nhận thức dường như đã bị thất lạc đối với cả một thế hệ nhà xây dựng ngoại ô. Những tòa nhà êm dịu của Main Street nhà Disney thực chất ngụy trang cho phần khung vỏ của một strip mall thập niên 50, Marling chỉ ra, trong khi một công trình như Contemporary Hotel — một khách sạn lắp ghép tương tự các chuỗi nhà nghỉ ven đường — lại có vẻ cấp tiến đơn giản chỉ vì có một tuyến tàu điện một ray chạy xuyên qua sảnh. Việc sử dụng khéo léo màu sắc, ánh sáng, kỹ thuật đánh lừa thị giác trompe l’oeil và một chút trí tưởng tượng mang lại hiệu quả xa hơn nhiều so với những đường hầm kỹ thuật “utilidor”, tàu điện một ray và các dự án hạ tầng hoành tráng khác vốn được thổi phồng quá mức ở các công viên Disney. Cũng như trong các thành phố, các công trình tượng đài lớn hơn trong công viên (Disney gọi chúng là “wienies”) được đặt để định hướng và thu hút du khách — và suy cho cùng, hầu hết khách du lịch hành xử ở Disneyland chẳng khác mấy so với ở các thành phố: chụp ảnh, mua sắm, tìm kiếm điểm tham quan, định vị bản thân nhờ các cột mốc (landmark). Tất nhiên, trong các công viên của Walt, chẳng cần đến bản đồ nào cả; bản thân kiến trúc đã là câu chuyện của riêng nó. “Chúng ta tự kể cho mình những câu chuyện để mà sống,” Joan Didion từng viết, và chẳng có gì đáng ngạc nhiên khi những câu chuyện tuổi thơ được sống lại trong thời gian và không gian thực tại Disneyland lại đọng mãi trong tâm trí người trưởng thành của những ai tìm cách tái hiện những nơi chốn mà diện mạo thực sự của chúng giờ chỉ còn được nhớ lại mơ hồ và trìu mến như truyện cổ tích.

Dù tốt hay xấu, Disneyland đã truyền cảm hứng cho một làn sóng bảo tồn thị trấn nhỏ và quy hoạch đô thị truyền thống trên khắp nước Mỹ với viễn cảnh hoài niệm an toàn về đời sống làng quê đầu thập niên 1900.

### Level design của sự trấn an

Sức hấp dẫn từ sự hoài niệm ở tỷ lệ nhỏ nhắn như đồ chơi của Disneyland cực kỳ mạnh mẽ, hứa hẹn sự an toàn và tính dễ đoán cho người chơi.

Tuy nhiên, đến lúc này chúng ta phải tự hỏi — liệu mọi người chơi có cùng trải qua làn sóng hoài niệm này không? Liệu mọi du khách đến Disneyland đều trìu mến hồi tưởng về tuổi thơ ngoại ô bình dị của mình — hay điều đó chỉ đúng với những du khách nào từng có một tuổi thơ ngoại ô bình dị?

Sự trấn an và nỗi hoài niệm đòi hỏi đối tượng khán giả lớn tuổi hơn. Theo nghĩa này, Disneyland là dành cho người lớn, chứ không phải trẻ em.

![ảnh chụp Main Street U.S.A. tại Disneyland, khoảng năm 1960 bởi Tom Simpson; theo giấy phép CC-NC-ND 2.0](IMG397)

Như một sự song hành rờn rợn, ngành chăm sóc người cao tuổi tại Mỹ cũng đã để mắt đến chức năng gợi nhớ mạnh mẽ của Main Street.

Hiện nay đang xuất hiện những "[thị trấn ký ức"](L467), những ngôi làng giả được dựng bên trong các nhà kho bỏ trống, mô phỏng theo các quảng trường thị trấn nhỏ ở Mỹ thập niên 1950. Chúng tìm cách tái tạo những con phố có thể đi bộ, một quán ăn kiểu cổ điển và thứ âm nhạc hoài niệm, tất cả được thiết kế để kích thích ký ức của những bệnh nhân Alzheimer từng lớn lên ở những thị trấn nhỏ kiểu Mỹ như thế này.

Nhưng một lần nữa, kiểu level design ngoài đời thực (IRL) này lại mặc định một kiểu người chơi vô cùng cụ thể. Còn những người chơi lớn lên ở các đô thị dày đặc thì sao? Còn những người chơi lớn lên bên ngoài nước Mỹ thì sao?

![ảnh chụp Glenner Park, một "thị trấn ký ức" được dựng bên trong một nhà kho ở New Jersey, Mỹ](IMG398)
