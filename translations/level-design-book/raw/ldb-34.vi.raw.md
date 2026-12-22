=== FILE ldb-34 ===
<<<PAGE process/env-art.md (tiếp)>>>
## Tóm lại\...

**Mỹ thuật môi trường (environment art)** là việc trang trí và trau chuốt phần hình ảnh của một level (màn chơi).

Các họa sĩ trong ngành thường lập kế hoạch rất kỹ dưới dạng **concept art** (tranh ý tưởng), **paintover** (vẽ đè lên ảnh dựng) và **model sheet** (bảng mẫu mô hình). Dựa trên những bản kế hoạch đó, họ tạo ra một **danh sách asset (asset list)** để ước lượng khối lượng công việc mình phải làm.

Các **tài nguyên đồ họa (art asset)** môi trường phổ biến bao gồm **world texture** (texture thế giới), **bộ module (modular kit)**, **hero prop** (đạo cụ chủ chốt) và các đạo cụ **trang trí bối cảnh (set dressing)** nói chung như cây cỏ và đồ vật lặt vặt.

Khi làm asset, họa sĩ cần cân nhắc đến **tính dễ đọc (readability)**: cách diện mạo thị giác của một vật thể gợi mở affordance (công năng và tính hữu ích của nó). Để cải thiện tính dễ đọc, hãy **gom cụm** các chi tiết lại thành từng nhóm, chú ý đến **màu sắc và sắc độ**, đồng thời đảm bảo các **vật liệu** hiện lên rõ ràng.

Chúng tôi phản đối kịch liệt [**tâm lý học hình khối và màu sắc**](L27).

**Cách thực hiện lượt hoàn thiện mỹ thuật (art pass)**:

* tập trung thay thế các vật thể / hình khối cốt lõi lớn, quan trọng và xuất hiện nhiều trước tiên
* đừng cố hoàn thiện 100% từng asset một, thay vào đó tốt hơn hết là **làm việc theo vòng lặp:** đưa nhiều vật thể lên mức 50%, rồi lùi lại đánh giá tổng thể


<<<PAGE process/env-art.md (tiếp)>>>
## Giờ thì sao?

* Tiếp tục sang phần [**Phát hành (Release)**](L31).
* ~~Ngừng đọc sách level design và đi tìm một cuốn sách / trang web về mỹ thuật môi trường (environment art) mà đọc~~.
* Đọc sâu hơn về một khía cạnh cụ thể nào đó của mỹ thuật môi trường...

### Chi tiết về mỹ thuật môi trường

Các họa sĩ mỹ thuật môi trường chuyên nghiệp thường chuyên sâu vào một khía cạnh:

* **Dựng hình (modeling) và điêu khắc (sculpting).** Kiến trúc cùng đạo cụ bề mặt cứng (hard surface), hay thiên nhiên và cây cỏ?
* [**Ánh sáng (Lighting)**](L9) ảnh hưởng rất lớn đến cách người chơi cảm nhận hình khối, chiều sâu, không gian và bầu không khí.
  * *Bức tường kia ở xa hay gần? Căn phòng này nông hay sâu? Nó có đáng sợ không?*
* [**Làm texture (Texturing)**](L345) rất quan trọng để nhận diện hình khối, bề mặt và vật liệu.
  * *Bức tường đó làm bằng gỗ hay kim loại? ... Kim loại ngoài hành tinh sao? Có người ngoài hành tinh ở gần đây không?*

[**Kể chuyện (Storytelling)**](L32) và trang trí bối cảnh (set dressing) tạo ra cảm giác về chốn nơi / vẻ có người sinh sống.

Sau lượt hoàn thiện mỹ thuật (art pass), các level (màn chơi) thường cần đến [**tối ưu hóa (optimization)**](L243).


<<<PAGE process/env-art.md (tiếp)>>>
## Đọc thêm

Nhớ nhé, đây là sách về level design, không phải sách về mỹ thuật môi trường (environment art). Bạn chắc chắn nên tìm đọc ở nơi khác để học sâu hơn.

* Để xem liên kết tới các trang web về mỹ thuật môi trường, hãy xem [Cộng đồng: Mỹ thuật môi trường](L22).
* [Blog Mỹ thuật môi trường](L348) của Rogelio Olguin (đã ngừng cập nhật từ năm 2016, nhưng vẫn còn rất nhiều kiến thức hay)

<<<PAGE process/env-art/psychology.md>>>
# Tâm lý học hình khối và màu sắc

Những lý thuyết thiết kế nhảm nhí gán ghép các hiện tượng thị giác trừu tượng với hành vi phổ quát của con người

**Tâm lý học hình khối** và **tâm lý học màu sắc** là những lý thuyết cho rằng hình khối / màu sắc truyền tải các ý niệm mang tính phổ quát và chi phối hành vi.

Nghe đồn hình tròn tượng trưng cho sự vô cực, đường nằm ngang khiến bạn cảm thấy vững vàng hơn, hình vuông tượng trưng cho sự cân bằng (nhưng hình tam giác mới tượng trưng cho sự ổn định!!) và hình như bức vẽ một chiếc lá khiến bạn thấy ấm áp. Đại loại vậy.

Nghe này, thứ này cũng giống chiêm tinh học thôi. Nghĩ cho vui thì được. Nếu nó làm bạn thấy vui hơn, cứ việc.

Nhưng đừng quá nghiêm túc với nó, và đừng cố nâng tầm nó thành khoa học. Bởi vì nếu bạn cố rao giảng tâm lý học hình khối và màu sắc như một lý thuyết thiết kế mạch lạc, nó sẽ nhanh chóng sụp đổ trước bất kỳ sự soi xét nào.

![chà bức vẽ cái lá đó làm mình thấy dễ chịu ghê luôn, ừ tuyệt cú mèo](IMG303)

## Ý nghĩa không hề mang tính phổ quát

Tự bản thân các hình khối hình học trừu tượng và màu sắc không làm tất cả mọi người có cùng một cảm nhận, cũng không truyền đạt cùng một ý niệm.

Ví dụ, hãy thử đánh giá một tuyên bố phổ biến của tâm lý học màu sắc rằng *"màu đỏ gợi lên cảm giác nguy hiểm trong tiềm thức,"* có lẽ vì máu có màu đỏ, đèn tín hiệu màu đỏ, biển báo dừng màu đỏ và game điện tử nhấp nháy màu đỏ khi bạn sắp hết máu. Nghe có vẻ thuyết phục đấy... Nhưng điều này có còn đúng ở Trung Quốc, rất có thể là thị trường tiêu thụ game lớn nhất thế giới, nơi màu đỏ thường tượng trưng cho may mắn, tài lộc, thịnh vượng và niềm vui không? Và màu đỏ chính xác truyền tải điều gì đến 8% nam giới châu Âu bị mù màu đỏ-xanh lá? Khi nông dân sơn chuồng trại màu đỏ, họ đang cố thể hiện sự nguy hiểm hay sự dữ dội chắc?

Hình khối và màu sắc là những hiện tượng trừu tượng không mang ý nghĩa phổ quát cho tất cả mọi người trên thế giới. Thay vào đó, hình khối và màu sắc mang rất nhiều ý nghĩa khác nhau trong các tình huống khác nhau, và ý nghĩa này phụ thuộc nặng nề vào bối cảnh cá nhân cũng như đối tượng người xem.

![ối giời ơi, nhìn toàn thứ màu đỏ kìa! CỰC KỲ NGUY HIỂM! thấy mấy thứ này là phải chạy ngay!](IMG304)

## Ý nghĩa phụ thuộc vào ngữ cảnh

*"Đường nằm ngang truyền tải sự ổn định"...* cho đến khi chúng ta nhìn thấy một dòng sông chảy xiết ngổn ngang mảnh vỡ.

*"Đường cong chữ S mang lại cảm giác hài hòa"...* trừ khi bạn đang phóng xe tốc độ cao và phải đạp phanh dúi dụi để khỏi lao ra khỏi một khúc cua chữ S bất ngờ.

Thật dễ dàng tưởng tượng ra vô số tình huống mà các phát biểu vơ đũa cả nắm về hình khối hay màu sắc không hề đúng. Tệ nhất thì tất cả những phát biểu đánh đồng đó đều sai lè. Khá nhất thì nó đơn giản hóa quá mức cách nghệ thuật tạo ra ý nghĩa.

## Ý nghĩa mang tính văn hóa và được học qua trải nghiệm

Hãy tưởng tượng bạn đang chơi Fortnite và thấy một vật phẩm màu xanh lá, biểu thị bậc "uncommon" (không phổ biến). Màu xanh lá có gào lên hai chữ "không phổ biến" với bạn không? Còn vật phẩm bậc "Epic" (sử thi) màu tím thì sao, các nhà thiết kế chọn màu tím vì bản chất màu đó gợi lên sự hiếm có hay hoành tráng ư? Thế nhưng vật phẩm bậc "Legendary" (huyền thoại) lại có màu cam... màu cam có mang lại cảm giác giá trị hơn màu tím một cách phổ quát không? Chúng ta lý giải sự khớp nối giữa những màu sắc và ý nghĩa này thế nào đây?

Câu trả lời là: chúng ta chẳng bận tâm đến từng màu cụ thể và hàm ý của chúng, vì ta biết màu nào cụ thể không quan trọng.

Những quy ước mã hóa màu sắc này đã hình thành dần khi các tựa game cày đồ (loot game) như Destiny và Diablo triển khai hệ thống phân bậc vật phẩm riêng của mình. **Màu sắc trong game có ý nghĩa là nhờ quy ước thể loại**. Nếu ý nghĩa của màu sắc tạo cảm giác nhất quán và tự nhiên, thì phần lớn là do bạn đang đắm mình trong một nhánh văn hóa game thủ cụ thể, chứ không phải vì màu sắc có ý nghĩa nội tại phổ quát với toàn nhân loại.

## Game có tâm lý học của riêng nó

Và kể cả nó không phải chuyện nhảm nhí đi nữa, tâm lý học hình khối và màu sắc cũng chưa chắc đã áp dụng được sang bối cảnh game điện tử.

Con người thường hành xử một kiểu ngoài đời thực, nhưng lại hành xử kiểu khác trong game điện tử. Hành vi của người chơi phụ thuộc nhiều hơn vào các mô thức game, cơ chế chơi, thông tin sẵn có, khung văn hóa và vai nhập (roleplaying persona), chứ không phải chuyện một hình khối tròn hay vuông.

*"Mấy thứ nhọn hoắt là đồ xấu!"...* cho đến khi bạn cần thu thập những viên pha lê nhọn hoắt để chế tạo một vật phẩm giá trị.

*"Hình tròn tạo cảm giác an toàn"...* cho đến khi bạn thêm vào game một kẻ địch nguy hiểm có hình tròn.

Hệ thống game, cùng hiểu biết của người chơi về chúng, sẽ lấn át mọi ý nghĩa "tự nhiên" hay "tiềm thức" từ thế giới bên ngoài.

## Không có nó thì bạn sẽ làm tốt hơn

Vì lý do này, chúng tôi cho rằng **tâm lý học hình khối / màu sắc không hề giải quyết được cách người chơi chơi game.**

Hay là chúng ta nên đánh giá con người cao hơn một chút nhỉ? Chẳng ai nhìn thấy một hình tròn rồi nghĩ "chà mình thích hình tròn đó quá, giờ mình sẽ đi về phía hình tròn đó đây."

Một số họa sĩ có thể cãi rằng tâm lý học màu sắc / hình khối không nên được hiểu theo nghĩa đen, hoặc những lý thuyết này có giá trị như các chỉ dẫn đơn giản hóa để lừa người mới bắt đầu suy nghĩ về [bố cục hình ảnh (composition)](L26). Với lập luận đó, chúng tôi xin đáp: hãy tạo ra những chỉ dẫn tử tế hơn đi.

Cứ để tâm lý học hình khối và màu sắc yên vị đúng với bản chất của nó: thứ thuốc rởm tiện lợi cho mấy trang blog marketing câu SEO giả cầy và đám chuyên gia tư vấn.

## Xem thêm

* [**Lý thuyết màu sắc (Color theory)**](L349) nói về khoa học của bảng màu. Nó không giống tâm lý học màu sắc, bởi vì (1) nó thực sự có thật, và (2) nó đưa ra những khẳng định chừng mực hơn về cách màu sắc vận hành.
* [**Ký hiệu học (Semiotics)**](L350) là ngành nghiên cứu về ký hiệu, và nó cực kỳ phức tạp.

<<<PAGE process/env-art/texturing.md>>>
# Làm texture (Texturing)

phủ ảnh 2D lên các bề mặt 3D

## Texture / vật liệu (material) là gì?

**Texture** là một hình ảnh 2D bọc quanh một vật thể 3D, giống như da động vật hay giấy dán tường. Đối với các level (màn chơi), chúng tôi thường áp các **texture môi trường (environment texture)** để phủ lên sàn và tường trong thế giới game.

Các game 3D đời đầu dùng một texture cho mỗi vật thể. Màu vẽ trong Photoshop thường cũng chính là màu nhìn thấy trong game, rất trực tiếp và đơn giản. Nhưng ngày nay, chúng ta thường kết hợp nhiều texture với nhau, thay vì chỉ dùng một cái.

**Vật liệu (material)** là một nhóm các bản đồ texture (texture map) + các thiết lập cho một bề mặt. Mỗi bản đồ texture đại diện cho một khía cạnh hoặc đặc tính khác nhau, thay vì màu sắc thực tế sẽ kết xuất lên màn hình. Dù có nhiều cách đóng gói texture và vật liệu, phần lớn vật liệu trong đa số engine game 3D đều sử dụng bốn loại texture chính sau:

* **Diffuse** hoặc **albedo** (phát âm là /AL-bee-doe/) là màu cơ bản của bề mặt
  * Với vật liệu trong suốt, hãy đóng gói thêm một **mặt nạ trong suốt (transparency mask)** vào kênh alpha của albedo
* **Normal map** hoặc **bump map** mã hóa các chi tiết siêu nhỏ, vết xước, vết lõm trên bề mặt
* **Specular map**, **glossiness** (độ bóng), **roughness** (độ nhám), **smoothness** (độ mịn), **metallic** (độ kim loại) ảnh hưởng đến độ bóng loáng / khả năng phản chiếu
* **Ambient occlusion** ("AO") làm tối các đường nối, vết nứt và khe hở chắn (che khuất) ánh sáng

(sơ đồ vật liệu)

## Các loại texture

### World texture (texture thế giới)

**World texture** là các hình ảnh lát lặp liền mạch (tiling) có thể tái sử dụng, phủ lên phần nền hình học bên dưới của level. Đây là các texture mặt đất và tường chính được dùng cho level.

World texture tốt thường sẽ:

* Dễ đọc ở nhiều khoảng cách nhìn khác nhau
  * chất liệu của nó rõ ràng dù nhìn ở cự ly gần, trung bình hay xa
  * thú vị để ngắm nhìn, nhưng không quá nổi bật đến mức gây phân tâm
* Hỗ trợ định hướng (wayfinding) (hoặc cản trở định hướng, nếu đó là mục tiêu thiết kế của bạn)
* Lát lặp mượt mà, không có đường nối vô lý hay sự lặp lại chói mắt
  * ví dụ: viền mép ván gỗ lặp lại thì ổn, nhưng vân gỗ hay vết bẩn bị sao chép dán lặp lại quá lộ liễu có thể tạo cảm giác giả tạo và kỳ quặc
* Khớp với [khối (massing)](L13) của phần hình học level bên dưới
  * ví dụ: đừng dùng texture gạch xây cho một bức tường dày 2 cm
* Đồng nhất với tổng thể [xây dựng thế giới (worldbuilding)](L38) và bối cảnh hư cấu của level / game

![một dải "chuyển sắc" gồm các texture địa hình khác nhau của Marie Lazar (từ 80 Level)](IMG305)

#### Texture đá

Texture đá đòi hỏi kế hoạch và thiết kế riêng biệt. Các lực kiến tạo hình thành nên vách đá và núi non với hình dáng cùng các tầng lớp đặc trưng; để một texture vách đá trông giống vách đá thật, cấu trúc của texture phải phản ánh địa chất đặc thù này và tôn lên hình dáng hình học của vách đá.

Với hình học vách đá đa giác thấp (low polygon), một texture đá có cấu trúc mạnh / bố cục (layout) vết nứt rõ nét sẽ phá vỡ hình khối đá về mặt thị giác và khiến nó trông phức tạp hơn nhiều so với thực tế. Hãy chia texture đá thành các tầng / mảng khối, vốn là, bạn biết đấy, cách đá tồn tại ngoài đời thực.

![ghép ảnh (photobashing) một texture đá bằng cách dịch biên vá đường nối (trái) và nhấn mạnh cấu trúc vết nứt (phải) của Philip Klevestav (từ http://www.philipk.net/tutorials/modular\_rocks/modular\_rocks.html)](IMG306)

![các bản đồ albedo, normal và specular thành quả cho một vật liệu đá, của Philip Klevestav (từ http://www.philipk.net/tutorials/modular\_rocks/modular\_rocks.html)](IMG307)

### Texture tường

#### Tư duy theo kiểu module

Nhiều texture tường được thiết kế để lát lặp theo chiều ngang, nhưng không nhất thiết theo chiều dọc. Chi tiết ở mép trên và mép dưới giúp nhấn mạnh chỗ tường tiếp giáp với trần và sàn, mô phỏng ambient occlusion / sự tích tụ bụi bẩn chân thực.

Để phân đoạn triệt để hơn, hãy giữ phần giữa của texture tường tương đối đơn giản. Với tường thấp hoặc tường cao, bạn có thể thêm hoặc bớt các phân đoạn dựa trên phần giữa có thể lặp lại này. Một texture phân đoạn / dạng module sẽ linh hoạt hơn khi sử dụng.

Với các phong cách đồ họa đa giác thấp, việc vẽ trực tiếp chi tiết và cấu trúc lên texture tường rất hữu ích; nhờ đó bạn không phải tự dựng hình hay bake thủ công những chi tiết này.

![ví dụ về texture tường chia làm ba phần với phần giữa lặp lại được, của Ben Mathis (từ http://www.poopinmymouth.com/tutorials/thirding-textures-tip.html)](IMG308)

#### Các tấm mảng (Panel)

Khi dựng hình các tòa nhà dạng module ghép từ nhiều tấm mảng (panel), hãy gộp tất cả các đoạn mảng vào chung một texture. Vẽ các chi tiết mép riêng lẻ (bụi bẩn, cáu ghét, bóng đổ) có thể giúp làm nổi bật từng tấm mảng và khiến chúng có cảm giác độc đáo / bớt lặp lại hơn. Bố cục tấm mảng nên đáp ứng được nhiều kích thước và hình dáng khác nhau để tăng tính linh hoạt.

![tất cả các tấm mảng khác nhau của ngôi nhà thời trung cổ này dùng chung một texture duy nhất, của 'gutekfiutek' cho Mount and Blade (từ http://wiki.polycount.com/wiki/ModularMountAndBlade)](IMG309)

#### Trim sheet

Trim sheet... Bài nói chuyện về "ultimate bevel" của Sunset Overdrive chăng?

Nhiều texture con liên quan được gom lại cùng nhau, thiết kế để sử dụng cùng nhau

Nhưng trim sheet không phải phép màu, thực tế nó còn khiến texture khó dùng hơn nữa. Thực ra, bất cứ thứ gì cũng có thể đóng vai trò như một 

![tạo một tấm thảm chi tiết bằng texture trimsheet của Lea Kronenberger, từ https://www.beyondextent.com/articles/balancing-modularity-and-uniqueness-in-environment-art](IMG310)

#### Hotspot UV

Một xu hướng mới gần đây trong 

Hotspot UV trong Half-Life Alyx (DreamUV)

## Cách tạo texture

Nghệ thuật làm texture cho game rõ ràng là một chủ đề lớn xứng đáng có hẳn một cuốn sách riêng. Chúng tôi thực sự không thể dạy bạn cách trở thành họa sĩ texture, đây là kỹ năng mà người ta phải mất nhiều năm học hỏi và rèn luyện.

Ở đây, chúng tôi sẽ chỉ nói về quy trình làm việc tổng quát để tạo texture cho các level.

    *Để xem liên kết tới các nguồn texture miễn phí, hoặc sách và trang web đồ họa game được đề xuất, hãy xem* [*Tài nguyên (Resources)*](L21)*.*

### Vẽ tay (Handpainting)

### Lấy nguồn từ ảnh chụp (Photosourcing)

### Bake từ bản điêu khắc (Baking a sculpt)

### Tổng hợp texture theo thủ tục (Procedural texture synthesis)

Ngày nay, Substance Designer áp đảo hoàn toàn với tư cách công cụ làm texture môi trường chủ lực trong toàn ngành. Bằng cách nối các bộ lấy mẫu và phép toán khác nhau thành một biểu đồ nút (node graph), họa sĩ có thể lập trình trực quan một dây chuyền tổng hợp texture để tạo tự động theo thủ tục nhiều bản đồ texture và biến thể cùng lúc. Nếu bạn chuyển sang Substance từ nền tảng Photoshop, hãy tưởng tượng đó là Photoshop Actions và các bộ lọc được nâng cấp lên tầm siêu nhân.

Quy trình làm việc này có hai ưu điểm chính so với phương pháp vẽ tay truyền thống: (1) bạn có thể dễ dàng xuất lại texture ở độ phân giải cao hơn bất cứ lúc nào, (2) quy trình dạng module nghĩa là bạn có thể tái sử dụng các biểu đồ.

Ví dụ: nếu bạn vẽ tay một texture tường đá trong Photoshop ở độ phân giải 512x512, không có cách nào dễ dàng để xuất ra texture độ phân giải cao hơn hay tạo ra các biến thể tương tự của bức tường đá đó. Nhưng nếu bạn xây dựng một biểu đồ Substance để sinh ra bức tường đá đó, bạn có thể chỉnh bộ xuất file lên 2048x2048 hoặc nạp một heightmap (bản đồ độ cao) khác để tạo ra vô số biến thể cực kỳ nhanh chóng.

![Biểu đồ Substance và các vòng lặp bộ tạo gạch (trái) với các đầu vào heightmap khác nhau (phải) cho Graven, của Ben "Makkon" Hale (https://3drealms.com/devblog/graven-dev-blog-4-making-procedural-pixel-textures/)](IMG311)

## Cách áp texture

### Gom một bảng chất liệu (palette)

### Phép chiếu ba mặt phẳng (Triplanar projection)

### Căn chỉnh texture (Texture alignment)

Cũng chẳng phải chuyện gì to tát đâu

## Đọc thêm

* [Polycount Wiki: Các loại texture (Texture types)](L351). Tài liệu nhập môn hướng đến họa sĩ về các loại bản đồ texture khác nhau.

### Trim và trim sheet

* [GDC 2015: "The Ultimate Trim: Texturing Techniques of Sunset Overdrive"](L352) của Morten Olsen (Insomniac Games) là bài nói chuyện về cách một đội ngũ mỹ thuật môi trường (environment art) tương đối nhỏ đã tạo ra đủ kiểu diện mạo đa dạng cho một game thế giới mở cỡ lớn. Đây là phần giới thiệu tuyệt vời về cách xây dựng trim sheet và các biến thể texture, nhưng ngày nay có lẽ bạn sẽ muốn dựng hình phần vát cạnh (bevel) thay vì dùng normal map để giả lập phần vát cạnh.
* [Phân tích chi tiết Trim Sheet (Trim Sheet Detailed Breakdown)](L353) của Shubham Kumar trình bày trọn vẹn quy trình. Kumar bắt đầu bằng việc thu thập tài liệu tham khảo vật liệu, sau đó đo đạc kích thước chuẩn (metrics) / lưới của trim sheet, rồi tổng hợp các vật liệu trong Substance và áp trim sheet lên một mô hình.
