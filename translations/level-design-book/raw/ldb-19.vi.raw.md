=== FILE ldb-19 ===
<<<PAGE process/blockout/massing/landscape.md (tiếp)>>>
## Thiết kế cảnh quan (landscape design) là gì?

Thật lòng mà nói, hiện không có nhiều lý thuyết hay tài liệu được ghi chép về level design và cảnh quan (landscape). Các họa sĩ mỹ thuật môi trường (environment artist) thường làm việc ở quy mô nhỏ với những khung cảnh giới hạn dành cho portfolio, trong khi các level designer lại tập trung vào các tòa nhà. Khi bạn tìm kiếm hướng dẫn hay tài liệu về chủ đề này, hầu như mọi thứ đều xoay quanh công cụ điêu khắc địa hình đặc thù của từng engine và các công cụ mô phỏng địa chất -- chứ chẳng nói gì về bản thân công việc thiết kế địa hình. Lý thuyết thiết kế hiện tại của chúng ta về cơ bản đã bỏ bê mảng cảnh quan, nghe thật ngớ ngẩn khi rất nhiều game bắn súng hiện đại, thế giới mở và nhiều người chơi (multiplayer) đều diễn ra giữa các cảnh quan ngoài trời.

Tiếc thay, kiến trúc cảnh quan ngoài đời thực chỉ mang lại góc nhìn khá hạn chế cho các level designer. Kiến trúc sư cảnh quan phải tính đến hệ sinh thái xung quanh, khí hậu, thủy văn, hóa tính đất, bảo tồn khảo cổ, quyền sử dụng đất, quy chuẩn xây dựng... đây đều là những yếu tố thú vị để cân nhắc khi xây dựng thế giới (worldbuilding), nhưng chắc chắn nằm ngoài phạm vi (scope) khi bạn chỉ đang cố blockout (khối thô) một ít hình khối cơ bản cho level (màn chơi).

Vì vậy trong phần này, chúng tôi muốn tập trung vào thiết kế và công năng. Chúng tôi định nghĩa **thiết kế cảnh quan (landscape design)** trong các level game là việc tạo hình địa hình có chủ đích nhằm phục vụ dòng chảy (flow) của người chơi và mục tiêu trải nghiệm mong muốn.


<<<PAGE process/blockout/massing/landscape.md (tiếp)>>>
## Giải phẫu một ngọn núi

Cảnh quan được cấu thành từ đá, đất và cát, dần dần bị mài mòn bởi gió hoặc nước (xói mòn).

Khi các mảng kiến tạo dọc theo lớp vỏ Trái Đất tương tác với nhau, chúng thường đẩy đá trồi lên cao ([nâng kiến tạo](L205)) và hình thành nhiều dạng **núi** khác nhau. Khi không khí ấm bốc lên và đẩy mây về phía đỉnh núi, độ cao lớn hơn cùng áp suất không khí thấp hơn khiến mây đổ mưa. Lượng nước mưa đó chảy ngược xuống núi, tạo thành các **con sông** và **thung lũng**. Cơn mưa ấy đọng lại ở sườn đón gió của dãy núi, trong khi sườn khuất gió ở phía bên kia ([sườn khuất gió (leeward)](L206)) mất độ ẩm vào luồng không khí nóng hơn và do đó vẫn tương đối khô cằn ([**hiệu ứng bóng mưa (rain shadow)**](L207)).

<div align="center"><img src="https://1666186240-files.gitbook.io/~/files/v0/b/gitbook-legacy-files/o/assets%2F-LtVT8pJjInrrHVCovzy%2F-MWwMu7E0b7F-sbB5k9t%2F-MWwev3_ZLoW_Xu0aC47%2FRain_shadow_effect.jpg?alt=media&token=23c2406b-aeb3-42b4-b292-670a6893ba3a" alt="sơ đồ hiệu ứng bóng mưa, theo giấy phép CC-BY-SA 2.0 từ https://commons.wikimedia.org/wiki/File:Rain_shadow_effect.jpg"></div>

Trên các dãy núi cao hơn, thường có một [**đường ranh giới cây gỗ (tree line)**](L208) rất rõ rệt đánh dấu nơi cây cối không thể mọc được nữa vì quá khô, quá lạnh hoặc quá gió. Phía trên đường ranh giới này, đá núi lộ rõ ra ngoài với lác đác bụi rậm / thực vật, hoặc phủ lớp tuyết dày vào mùa đông.

Để thiết kế một cảnh quan tự nhiên có sức thuyết phục, hãy cân nhắc cách các loại đá, quá trình xói mòn và khí hậu khác nhau sẽ định hình địa hình. Sau đó hãy xem xét cách cư dân bản địa ứng xử với địa hình đó.

* **Nước** chảy xuống chỗ thấp và uốn lượn quanh vật cản. Điều đó có nghĩa là sông uốn lượn rất nhiều, đồng nghĩa với việc núi và thung lũng cũng uốn lượn rất nhiều.
  * ... vì vậy đường sá và lối đi cũng nên uốn lượn theo, bởi con người phải nương theo địa hình. Những xa lộ và con đường thẳng tắp, bằng phẳng là thứ tương đối hiện đại, và ngụ ý một xã hội công nghiệp hùng mạnh có thể dồn (hay lãng phí?) nguồn lực để san ủi mặt đường.
* **Thảm thực vật** giữ đất tại chỗ. Những cây có rễ sâu đặc biệt hiệu quả trong việc chống xói mòn và chắn gió. Rừng đóng vai trò như [đai chắn gió](L209), nghĩa là có thể có các quần xã sinh vật (biome) khác nhau ở phía đón gió / khuất gió của một khu rừng.
* **Độ cao** thay đổi sẽ ảnh hưởng đến quy luật gió và nước. Nếu level (màn chơi) của bạn có núi, liệu quần xã sinh vật có nên giống nhau ở cả hai phía đón gió / khuất gió

![nghiên cứu về Gas Works Park ở Seattle, USA của Catherine Dee trong "Form and Fabric in Landscape Architecture", trang 23](IMG179)


<<<PAGE process/blockout/massing/landscape.md (tiếp)>>>
## Quy trình điêu khắc cảnh quan

Con người đã làm điêu khắc suốt hàng nghìn năm, nên có cả kho lý thuyết về cách điêu khắc, và đó là một chủ đề xứng đáng có hẳn một cuốn sách riêng. Ở đây chúng tôi sẽ tập trung vào những nguyên tắc cơ bản của điêu khắc liên quan đến việc điêu khắc địa hình trong một game engine:

1. [**Bố cục (Layout)**](L3)**: vẽ một sơ đồ đơn giản về cảnh quan có ghi chú.**\
   *Các quần xã sinh vật (biome) và vi khí hậu khác nhau là gì? Những khu vực nào quan trọng nhất?*
2. [**Blockout (Khối thô)**](L4)**: điêu khắc các hình khối thô cho cảnh quan, chú ý đến dòng chảy (flow) và tỷ lệ.**\
   *Mỗi thung lũng, ngọn đồi, ngọn núi hay hẻm núi lớn cỡ nào? Nó cao hay thấp, dài hay ngắn, sắc cạnh hay mượt mà?*
3. [**Kích thước chuẩn (Metrics)**](L25)**: đo thời gian di chuyển, độ cao và các đoạn dốc / đường dẫn có thể đi qua.**\
   *Liệu có rõ ràng người chơi đi được tới đâu không? Các địa điểm có cảm giác quá gần hay quá xa không?*
4. [**Hoàn thiện mỹ thuật (Art pass)**](L8)**: điêu khắc và vẽ các chi tiết nhỏ hơn, bố trí đồ vật trang trí bối cảnh (set dressing).**\
   *Không gian này có không khí rõ ràng không? Nó có cảm giác có sự sống hoặc thuyết phục không? Đã "hoàn thiện"... hay vẫn trống trải?*

Sau mỗi giai đoạn, tất nhiên chúng tôi cực lực khuyến nghị việc [**chơi thử (playtest)**](L5). Khi chơi thử, hãy kiểm tra:

* Những khu vực có cảm giác quá rộng, những tuyến đường có cảm giác quá dài hoặc quá phiền phức
* Những khu vực bị chặn lẽ ra không nên bị chặn, những con dốc không leo được nhưng trông lại như leo được
* Những lỗi phá hỏng game khiến người chơi bị kẹt hoặc rơi xuống khe nứt

### 1. Bố cục địa hình

Đầu tiên, hãy vẽ một [bố cục](L3) để lên kế hoạch cho cảnh quan. Tô bóng các vùng theo chủ đề và khí hậu địa phương của chúng. Ghi chú và làm nổi bật các khu vực chủ chốt. Bản vẽ bố cục cảnh quan của bạn cần trả lời được những câu hỏi sau:

* Những khu vực nào lớn nhất, những khu vực nào cần nằm cạnh nhau?
* Chủ đề của từng khu vực là gì, và nó liên hệ thế nào với các khu vực lân cận?
* Mỗi khu vực sẽ cần những loại tài nguyên mỹ thuật (art asset) nào?

Trong các bản vẽ bố cục ví dụ bên dưới từ World of Warcraft, hãy chú ý cách đội ngũ phát triển bắt đầu bằng một [sơ đồ bong bóng (bubble diagram)](L210) đơn giản để bắt đầu giải quyết các mối quan hệ không gian. Khi họ dành nhiều tháng / cả năm lặp đi lặp lại quá trình chỉnh sửa level (màn chơi), vùng đất cuối cùng vẫn giữ cách tổ chức tương tự nhưng lại có kích thước và hình dáng rất khác. Khu vực "Highmaul" ở góc trên bên trái phình to gấp khoảng ba lần, vùng đồng bằng ngập lụt giảm đi một nửa, còn bãi biển thì mở rộng thành một bến cảng. Hãy lên kế hoạch cho việc đi chệch khỏi kế hoạch của bạn.

![bản vẽ bố cục nội bộ so với map hoàn chỉnh trong game của khu vực Nagrand trong World of Warcraft: Warlords of Draenor (https://www.mmo-champion.com/content/4457-Artcraft-Level-Design-Part-3)](IMG180)

Cũng hãy chú ý cách mã hóa màu sắc theo vùng rất rõ ràng (nâu = núi không thể vượt qua, vàng = khô cằn, xanh lá = ôn hòa, xanh đậm = ẩm ướt) và cách nó truyền đạt hệ thống phân cấp không gian tổng thể. Một phần ba phía trên là vùng ẩm ướt phía bắc con sông, một phần ba ở giữa là thung lũng ôn hòa, và một phần ba phía dưới là dãy núi khô cằn.

### 2. Blockout địa hình

Quy hoạch mặt bằng tổng thể (Site planning)

* Người chơi bắt đầu ở đâu và [đường chính (critical path)](L14) là gì, nếu có? [Lưu thông (circulation)](L202) chính và phụ đi qua từng khu vực, và giữa các khu vực với nhau như thế nào?
* Phần [khối (massing)](L13) có cảm giác nhỏ nhắn ấm cúng, hay chật hẹp ngột ngạt? Bản sắc không gian của mỗi khu vực trong tổng thể [bố cục hình ảnh (composition)](L26) là gì?

Xác định bảng hình khối lớn lặp lại và các vật thể phổ biến trong khu vực này (ví dụ: một ngôi nhà; một cái cây) rồi đưa các khối đại diện (placeholder) của chúng vào trong blockout.

Với các đội ngũ phát triển lớn như Blizzard vốn cần điều phối sản xuất giữa nhiều bộ phận, giai đoạn blockout này cũng là thời điểm tốt để [nghiên cứu](L37) và lên kế hoạch cùng các họa sĩ mỹ thuật môi trường (environment artist):

> *"Khi làm việc cùng một họa sĩ mỹ thuật môi trường, level designer sẽ giúp định hướng và xác định phạm vi (scope) các tài nguyên môi trường cần thiết. Các tài nguyên này bao gồm chất liệu bề mặt địa hình, cây cối, bụi rậm, cây điểm xuyết, đá, v.v. Dải mô hình và chất liệu cần dùng không chỉ phải đáp ứng diện mạo chính của cả vùng, mà còn phải bao quát cả các tiểu vùng môi trường cần thiết để phá vỡ sự đơn điệu, đồng thời biến bản phác thảo ý tưởng thành hiện thực mà vẫn nằm trong giới hạn khả năng của game engine của chúng tôi. Đó có thể là một thách thức, và thường đúng là như vậy.*
>
> *Hãy lấy vùng Nagrand mới làm ví dụ. Chúng tôi không chỉ có môi trường mà bạn vốn biết đến là Nagrand từ Outland, mà còn có các khu vực mới như vùng đất ngập nước và một vùng khô cằn ở độ cao lớn hơn. Sự xung đột thị giác giữa các chủ đề môi trường khác biệt này có thể gây chói mắt nếu không xử lý cẩn thận. Luôn có một cuộc đối thoại liên tục giữa level designer và họa sĩ mỹ thuật môi trường về ngôn ngữ hình khối, màu sắc, sự đa dạng, tỷ lệ, không khí, cách sử dụng mô hình, và cuối cùng là tông màu thị giác chung của toàn khu vực, nhằm giữ cho quá trình phát triển khu vực đi đúng hướng."*\
> \
> \-- Ely Cannon, senior level designer của World of Warcraft, trích từ ["Artcraft - Level Design part 3"](L211)

![ảnh chụp màn hình trong trình chỉnh sửa của khu vực Nagrand trong World of Warcraft (từ https://www.mmo-champion.com/content/4457-Artcraft-Level-Design-Part-3) ](IMG181)

### 3. Kích thước chuẩn của địa hình

Giờ là lúc thích hợp để nghĩ về sự cân bằng... dốc thoai thoải so với dốc đứng, gờ đá hẹp so với gờ đá rộng

Hãy chừa không gian rộng rãi cho các chiếu nghỉ ở đầu trên và đầu dưới của đường dốc / cầu thang, nếu không người chơi có thể lao quá đà và nhảy vọt khỏi gờ đá

Khu vực có thể đi lại này có dễ đọc không, ranh giới có rõ ràng không? Người chơi có sống sót được khi rơi từ độ cao \_\_ không, họ có thể đi bộ lên con dốc nghiêng \_\_ độ này không?

Thời gian di chuyển, điểm dịch chuyển nhanh (fast travel) gần nhất ở đâu

### 4. Hoàn thiện mỹ thuật (Art passing)

Tinh chỉnh hình khối cùng tổng thể [bố cục](L26) và thêm một số chi tiết (cỏ, cây cối, đá). Đường nét bóng dáng (silhouette), địa chất và mô hình xói mòn có thuyết phục hay nhất quán không? Làm việc với ánh sáng, bầu không khí và bảng màu. Từng tiểu vùng có cảm giác khác biệt và dễ nhận biết không?

Bộ công cụ địa hình bổ sung của Unity: <https://docs.unity3d.com/Packages/com.unity.terrain-tools@2.0/manual/index.html>

Công cụ Unity Path Paint: <https://github.com/Roland09/PathPaintTool>

Nhân tiện thì bạn vẫn nên tiếp tục thực hiện những thay đổi lớn cho địa hình, và mỗi lần làm vậy, hãy lặp lại bước 2 và bước 3

### Quần xã sinh vật được tạo thủ tục (Procedurally generated biomes)

Vẽ cỏ và hoa bằng tay rất tốn thời gian, và nếu bạn có lúc nào đó làm lại phần mỹ thuật thì bạn sẽ lại phải ngồi vẽ lại toàn bộ từ đầu.

Phương pháp phổ biến nhất là định nghĩa các **quần xã sinh vật (biome)**, tức những bộ sưu tập thảm thực vật và chất liệu bề mặt theo chủ đề giúp tự động trang trí cho một cảnh quan. Sau đó hệ thống địa hình có thể tự trang trí chính nó bằng cách tạo thủ tục (procedurally generating) các chi tiết.

Các game thế giới mở AAA lớn đầu tư rất nhiều vào công cụ, scripting và mỹ thuật môi trường (environment art) để tự động hóa quy trình hoàn thiện mỹ thuật cảnh quan kiểu này. Thường thì làm vậy không khả thi trừ phi bạn đang làm một dự án lớn cùng cả một đội ngũ.

![ảnh chụp màn hình từ trình chỉnh sửa level nội bộ Shiva của Halo Infinite (2021), cho thấy một quần xã đồng cỏ được tạo thủ tục và đồ thị node scripting trực quan phức tạp vận hành hệ thống tạo thủ tục đó; từ "Halo Infinite - Tools - Terrain" của Mikael Nellfors](IMG182)


<<<PAGE process/blockout/massing/landscape.md (tiếp)>>>
## Cấu trúc bề mặt địa hình (Topology)

### Điêu khắc

Dùng cọ "set height" để phác thảo bố cục (layout) các mặt phẳng sàn và các bậc thềm (terrace)

Quy trình điêu khắc chung của bạn sẽ là: (1) thêm hoặc bớt khối, (2) làm mượt, (3) lặp lại mãi mãi

Để tạo một con dốc, hãy điêu khắc các "bậc thang" dạng bậc thềm rồi làm mượt chúng. Với các lối dốc dạng gờ hẹp men theo sườn núi hoặc hẻm núi, dùng một công cụ tạo dốc chuyên dụng có lẽ sẽ dễ hơn.

Đừng làm mượt quá tay, đừng để mọi thứ trở thành một mớ nhão nhoẹt chảy xệ... hãy làm sắc cạnh và tạo nếp gấp, định hình rõ các khối

Với mỗi vùng, hãy bắt đầu với 3-4 chất liệu và sắc độ cơ bản.

Vẽ chất liệu một cách nhất quán. Đừng dùng lại chất liệu vách đá làm chất liệu mặt đất.

Hãy điêu khắc các mảng phẳng cơ bản lớn trước, sau đó chuyển sang những đầu cọ ngày càng nhỏ hơn để làm mượt các con dốc và thêm những biến thiên độ cao nhỏ cho mặt phẳng sàn.

Tránh dùng các cọ xói mòn khi đang blockout (khối thô)... chúng không thể làm level design thay bạn đâu!! Những thứ này dành cho việc thêm chi tiết cho level (màn chơi) ở giai đoạn sau của quy trình thiết kế

### Các mẫu hình địa hình

**Cao nguyên (Plateau)** là các dạng địa hình nâng cao có đỉnh bằng phẳng. **Bậc thềm (Terrace)** là các bề mặt phẳng được cắt ra từ một sườn dốc.

![nghiên cứu về cao nguyên của Catherine Dee từ "Form and Fabric in Landscape Architecture", trang 59 ](IMG183)

**Hố miệng núi lửa / hố bom (Crater)** là những hố lớn và sâu trên cảnh quan. **Lòng chảo (Bowl)** là những hố nông trên cảnh quan, còn **hố trũng (hollow)** là những lòng chảo nhỏ hơn. Hãy coi chúng như những cao nguyên âm (lõm xuống) và cũng có thể tạo bậc thềm được. Đi xuống những vùng trũng bề mặt này có thể mang lại cảm giác an toàn, hoặc đôi khi là cảm giác bị mắc kẹt.

Ngoài đời thực, các lòng chảo có bậc thềm tạo nên những nhà hát ngoài trời tự nhiên tuyệt vời giúp hội tụ âm thanh và mang lại một nơi tụ họp rộng rãi, thoải mái. Ngược lại, một hố trũng nhỏ có thể mang lại cảm giác gần gũi và thân mật. Trong game, các lòng chảo thường được triển khai nhiều nhất dưới dạng hố pháo trên chiến trường để tạo vật che chắn (cover) thấp và nông -- mà theo chúng tôi nghĩ, đó cũng là một kiểu gần gũi và thân mật theo cách riêng của nó.

![nghiên cứu về lòng chảo và hố trũng của Catherine Dee từ "Form and Fabric in Landscape Architecture", trang 57](IMG184)

Kết hợp một cao nguyên với một hố sâu (crater) tạo ra hiệu ứng độc đáo giống núi lửa, đồng thời có thể kiêm luôn vai trò một kiểu nơi trú ẩn hoặc chỗ ẩn náu (hình trên, góc trên bên trái)

![ảnh chụp màn hình từ buổi thuyết trình của nhà phát triển Legend of Zelda: Breath of the Wild tại CEDEC 2017](IMG185)


<<<PAGE process/blockout/massing/landscape.md (tiếp)>>>
## Lối đi (Paths)

### Thiết kế lối đi

Lối đi hướng trục (axial path) thì thẳng, góc cạnh và hiệu quả, gắn liền với quyền lực và sự kiểm soát của con người.

Lối đi uốn lượn (meandering path) thì cong, mềm mại và kém hiệu quả về quãng đường, gắn liền với tự nhiên và sự thư thái. trang 91

Các lối đi phản hồi lại những ràng buộc:

* Người sử dụng. Ai đã tạo ra lối đi này, và ai đang sử dụng lối đi này hôm nay?
* Địa hình. Lối đi thường men theo đường cong của cảnh quan hoặc đường bờ biển. Xẻ vào địa hình hoặc đào hầm tốn rất nhiều công sức.
* Thảm thực vật. Lối đi thường vòng quanh những cây lớn hoặc thảm thực vật dày đặc. Phát quang đất tốn rất nhiều công sức.

Những lối đi được vẽ sắc nét với chất liệu cứng ngụ ý có sự bảo trì. Những lối đi bị bỏ hoang / ít người qua lại với chất liệu mềm thì mờ nhòe và tan dần vào xung quanh.

![tránh dòng chảy (flow) đi thẳng tuột, dần dần mang lại cho người chơi góc nhìn đẹp hơn về một cột mốc (landmark) ở xa, từ buổi thuyết trình của nhà phát triển Nintendo tại CEDEC 2017](IMG186)

TODO: "bố cục tam giác" (triangle composition) của Breath of the Wild

TODO: tìm ảnh chụp màn hình BotW khớp với cả hai sơ đồ

### Các loại lối đi

* **Lối đi men vách (Ledge path)** mở ra ở một bên và khép kín ở bên kia. Phổ biến ở các tuyến đường leo núi dọc theo sườn núi và hẻm núi. Hữu ích để gợi mở các khung cảnh đẹp, hoặc tạo ra sự tương phản dễ chịu giữa tầm nhìn rộng mở và không gian khép kín.
* **Đường hào / đường xẻ (Cutting)** khép kín ở cả hai bên, thường được "xẻ" xuyên qua một khối địa hình hoặc dựng tường chắn hai bên. Nó có thể đem lại cảm giác an toàn và thư giãn vào một ngày nắng đẹp, hoặc ẩm thấp và bí ẩn vào một đêm tối lạnh lẽo.
* **Lối đi trên sống lưng / đường bờ đê (Ridge path)** mở ra ở cả hai bên và được nâng cao lên. Phổ biến ở các khu vực đất ngập nước rộng lớn thoáng đãng, mang lại một tầm nhìn bao quát đầy phấn khích nếu đủ độ cao.
* **Đường gấp khúc (Switchback)** hay **lối đi zíc zắc (zig zag path)** đổi hướng qua lại liên tục kèm các điểm dừng định kỳ để kiểm soát nhịp bước của bạn. Không tự nhiên hình thành, nhưng thường được dùng trên các tuyến đường leo núi dốc để việc leo lên (hoặc đi xuống) an toàn hơn.

![nghiên cứu về các dạng lối đi men vách khác nhau của Catherine Dee từ "Form and Fabric in Landscape Architecture", trang 94](IMG187)

![nghiên cứu về các dạng đường xẻ khác nhau, nông và sâu, với mức độ khép kín khác nhau, của Catherine Dee từ "Form and Fabric in Landscape Architecture", trang 95](IMG188)

![nghiên cứu về các dạng lối đi trên sống lưng khác nhau (ở vùng đất ngập nước và trên đỉnh Hadrian's Wall, UK) của Catherine Dee từ "Form and Fabric in Landscape Architecture", trang 96](IMG189)


<<<PAGE process/blockout/massing/landscape.md (tiếp)>>>
## Làm vườn (Gardening)

Một cảnh quan không chỉ có khối đất và địa hình, mà còn liên quan đến tổng thể khí hậu, hệ sinh thái và thảm thực vật. Các kiến trúc sư cảnh quan làm việc rất nhiều với việc làm vườn và trồng cây.

Mọi cảnh quan trong game đều là một khu vườn, được tạo hình có chủ đích để phục vụ một thẩm mỹ hoặc bầu không khí nào đó. Game kỳ vọng chúng ta tạm gác sự hoài nghi và giả vờ rằng bên trong thế giới hư cấu của game (diegetically), đây là những vùng đất hoang sơ chưa từng có bàn tay con người chạm tới. Đó là một lời nói dối thú vị mà chúng ta dành cho người chơi, nhưng với tư cách là nhà thiết kế, chúng ta không bao giờ được để mình bị lừa bởi chính lời nói dối của mình.

Hãy nghiên cứu về kiểu khí hậu mà bạn mong muốn

Vùng chuyển tiếp sinh thái (ecotone) là ranh giới nơi hai hệ sinh thái khác nhau giao thoa. Nó có thể sắc nét hoặc mờ nhòe.

### Cây cối

Cây cối về cơ bản là những bức tường mà bạn có thể đi xuyên qua; chúng bao bọc không gian thông qua sự lặp lại và chiều dọc (verticality).

![bản vẽ các không gian ngoài trời bán khép kín với các tỷ lệ chiều dọc khác nhau của Catherine Dee từ "Form and Fabric in Landscape Architecture", trang 49-50](IMG190)

vòng bao mỏng (vườn kiểu Pháp) so với vòng bao dày (một khoảng đất trống giữa rừng)

Trồng cây: tự nhiên hay nhân tạo? Nhân tạo: kiểu hoa mai năm điểm (quincunx), rừng quy hoạch hình học (trang, 65)

Đa dạng hóa cây trồng theo chiều cao

Trồng cây phức hợp: hiểu rõ độ ẩm, gió, hiệu ứng bóng mưa, v.v.
