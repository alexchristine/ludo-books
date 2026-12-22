=== FILE ldb-30 ===
<<<PAGE process/scripting.md (tiếp)>>>
## Cách script một tính năng cho level

Scripting là một công việc giải quyết vấn đề mang tính sáng tạo, tương tự như bất kỳ công việc level design nào khác. Trước tiên bạn cần hiểu rõ vấn đề, rồi sau đó thử nhiều cách tiếp cận khác nhau.

1. **Lên kế hoạch** và **nghiên cứu** một chút.
2. **Làm bản mẫu (prototype)** phiên bản cơ bản nhất và **chơi thử (playtest)**.
3. Dần dần **chỉnh sửa lặp lại** và hoàn thiện script cho đến khi đáp ứng đúng nhu cầu của bạn.

### 1. Lên kế hoạch cho một script

Giống như mọi công việc sáng tạo khác, **lên kế hoạch một chút sẽ giúp ích rất nhiều.** Trước khi mở trình soạn thảo scripting, hãy dành vài phút để **xác định rõ bạn muốn script của mình làm gì**. Một vài ví dụ về tài liệu lên kế hoạch:

* Script một nhiệm vụ? Hãy vẽ lưu đồ (flowchart) và đánh dấu các vị trí nhiệm vụ lên bản vẽ [bố cục (layout)](L3).
* Script một vật thể hay hành vi? Hãy phác thảo hình dáng cũng như các trạng thái / thuộc tính khác nhau của nó.
* Script một cuộc giao tranh hay encounter (trận chạm trán)? Hãy làm [thiết kế encounter](L7) trước đã.
* Script hội thoại hay đoạn phim cắt cảnh (cutscene)? Hãy viết kịch bản và vẽ bảng phân cảnh (storyboard).

Tiếp theo, hãy **nghiên cứu** các cách triển khai tính năng đó bằng cách Google. Khi Google tìm trợ giúp về lập trình hoặc kỹ thuật scripting, hãy nhớ:

* *Cụ thể về mặt kỹ thuật.* Bao gồm tên game hoặc tên engine, cũng như ngôn ngữ scripting. Đặt cả hai trong dấu ngoặc kép để bắt buộc các từ này phải xuất hiện trong kết quả tìm kiếm.
* *Khái quát về mặt ý niệm.* Mô tả hành vi mong muốn bằng các thuật ngữ chung chung. Với những tính năng phức tạp hơn, hãy chia nhỏ vấn đề thành các phần đơn giản hơn rồi Google riêng từng phần.

Một vài ví dụ về từ khóa tìm kiếm:

* 😢**`how to code a ceiling fan`** vừa mơ hồ theo cách tệ nhất (ngôn ngữ lập trình nào?) vừa cụ thể theo cách tệ nhất (bạn đang hy vọng có ai đó đã làm sẵn hẳn một cái quạt trần ảo)
  * 😎**`"unity" "c#" spinning object code`** cụ thể về mặt kỹ thuật (chúng tôi chỉ muốn code Unity C#) và khái quát một cách hữu ích (quạt trần suy cho cùng là một thứ biết xoay), từ đó ta có thể suy rộng ví dụ chung đó cho trường hợp cụ thể của mình
* 😐 **`game dev scripting objectives system`** có thể sẽ cho bạn biết ý kiến của ai đó về cách thiết kế kiến trúc cho một hệ thống mục tiêu (objectives system), nhưng chẳng có hướng dẫn cụ thể nào cả. Chính xác thì bạn muốn script kiểu mục tiêu game nào? Không có công cụ tìm kiếm nào thiết kế gameplay hộ bạn được đâu.
  * Sẽ ra sao nếu chúng ta chia nhỏ vấn đề này thành những bước đơn giản và cụ thể hơn, rồi Google riêng từng bước nhỏ đó?
  * 😎 **`"ue4" "blueprint" display text on screen`** giúp ta tìm ra cách thông báo mục tiêu cho người chơi
  * 😎 **`"ue4" "blueprint" player enters trigger`** giúp ta học cách phát hiện khi nào mục tiêu hoàn thành, khi nào người chơi đã đến một vị trí nhất định trong level (màn chơi), v.v.

**Khi nào nên nhờ giúp đỡ.** Trừ khi bạn hoàn toàn mù tịt không biết bắt đầu từ đâu, hãy tránh nhờ người khác giúp ở giai đoạn quá sớm này. Hãy thử tự làm với những gì bạn vừa tìm được và xem mình đi được đến đâu. Hỏi người khác sẽ hiệu quả hơn nhiều khi bạn có câu hỏi cụ thể hoặc đã có sẵn script để gỡ lỗi. Để nhận được câu trả lời hữu ích, trước hết chính bạn phải hiểu vấn đề.

### 2. Làm bản mẫu cho một script

Sau khi tìm kiếm xong, giờ bạn đã hiểu rõ vấn đề hơn và sẵn sàng **làm bản mẫu** cho tính năng này trong công cụ scripting.

hãy hỏi lời khuyên từ các thành viên cộng đồng. Tham gia diễn đàn, trang web hoặc Discord dành riêng cho engine đó và đặt câu hỏi của bạn. Nếu có thể, hãy tóm tắt những gì bạn đã tự tìm hiểu và đính kèm mọi thông báo lỗi. Dưới đây là một ví dụ về câu hỏi bạn có thể đăng:

"Tôi đang cố làm một vòng quay ngựa gỗ lễ hội hoạt động được. Tôi tìm thấy đoạn code C# này để làm một vật thể xoay (link) nhưng khi tôi thử 


<<<PAGE process/scripting.md (tiếp)>>>
## Quy trình script encounter

Thường bao gồm một trigger để spawn / kích hoạt kẻ địch tấn công (aggro), và một cổng chặn (gate) để buộc người chơi phải xử lý đám kẻ địch đó

Trước khi bắt đầu scripting:

* hãy thiết kế encounter trên giấy trước. Phải có kế hoạch trước khi mở trình soạn thảo, dù chỉ là kế hoạch cơ bản. Người chơi sẽ có vũ khí hay kỹ năng gì cho encounter này?
* nắm rõ kích thước chuẩn (metrics) chiến đấu của bạn. Khoảng cách giao chiến lý tưởng với kẻ địch là bao nhiêu? Phần blockout (khối thô) đang quá lớn hay quá nhỏ?

Sau đó, đặt vài AI / NPC / kẻ địch vào và bắt đầu chơi thử với chúng

* NPC phản ứng thế nào với không gian hiện có? Chúng có làm điều gì mà bạn muốn ngăn chặn bằng gợi ý AI (hinting) không?
* bạn đang có những công cụ nào trong tay? tĩnh (static), theo kịch bản (scripted) hay động (dynamic)?


<<<PAGE process/scripting.md (tiếp)>>>
## Tóm tắt lại\...

* **Script** là những hành vi dành riêng cho từng level được thiết kế bằng một ngôn ngữ lập trình gọn nhẹ, thường thông qua công cụ lập trình trực quan của riêng từng engine.
* Những tính năng thường được script bao gồm **mục tiêu (objectives)**, **dàn dựng cảnh (choreography)**, **trigger**, **cổng chặn (gates)** và **AI**.
* * Khi Google, hãy kèm theo tên engine và tìm kiếm bằng các thuật ngữ khái quát.
  * Với các dự án nhỏ ngắn hạn (< 1 tháng), giải pháp chữa cháy (hack) đơn giản và nhanh nhất có khi là đủ dùng rồi.
  * Với các dự án lớn dài hạn (6 tháng trở lên), một phương pháp mang tính hệ thống và ổn định hơn sẽ tốt hơn.


<<<PAGE process/scripting.md (tiếp)>>>
## Bước tiếp theo là gì?

* Scripting rất quan trọng đối với [**thiết kế encounter**](L7) và [**kể chuyện (storytelling)**](L32).
* Sau khi đã script xong các điểm nhấn [**nhịp độ (pacing)**](L24) chính, có thể bạn sẽ muốn thực hiện một lượt chỉnh [**ánh sáng (lighting)**](L9) cho phần [**blockout**](L4).

### Đọc thêm

* Hầu hết các game engine trưởng thành đều có công cụ lập trình trực quan (visual scripting). Unity dùng [Bolt](L308), Unreal Engine 4 dùng [Blueprint](L309), và Godot có [Visual Scripts](L310). Xem trang [Công cụ (Tools)](L20) để biết danh sách đầy đủ các game cùng công cụ scripting của chúng.
  * Nhập môn scripting cho Unreal: ["Implementing Level Design with Blueprints" của Patrick Haslow](L311), tháng 11 năm 2021.
* [UE4 Blueprints From Hell](L312) là một trang Tumblr lưu trữ những sơ đồ lập trình trực quan lộn xộn / chắp vá được làm trong hệ thống Blueprint của Unreal Engine 4. Xem thì vui đấy nhưng cũng hơi làm quá; đôi khi xuất xưởng một script kém tối ưu lại hợp lý hơn là mất công kỹ sư hóa một thiết kế "tốt hơn" tốn thời gian. Nếu một cách làm sạch sẽ hơn chỉ nhanh hơn 0.0001 ms nhưng mất gấp đôi thời gian để làm, thì có khi đó chẳng phải là một script tốt hơn đâu.

<<<PAGE process/scripting/nav.md>>>
# (bài sơ khai) Điều hướng (Navigation)

các cách khác nhau để NPC và AI có thể di chuyển và tìm đường quanh level (màn chơi)

{% hint style="info" %}
đây mới là bài sơ khai, hiển nhiên là còn rất dang dở
{% endhint %}

## Điều hướng là gì?

Lái hướng (steering) so với tìm đường (pathfinding)

## Lái hướng (Steering)

Tránh vật cản

Di chuyển theo bầy đàn (Flocking)

Đội hình (Formations)

## Tìm đường (Pathfinding)

kiến thức cơ bản về A* (A star)

### Đồ thị nút (Node graph)

nhưng còn cả gợi ý AI (AI hinting), vật che chắn (cover)

### Lưới điều hướng (Navmesh)

## Cách chuẩn bị điều hướng cho một level

Công cụ gỡ lỗi (hiện đích đến, thêm chế độ debug bám theo AI)

Recast hoặc lưới (grid), so với đánh dấu thủ công

các lưu ý cơ bản về AI chiến đấu

<<<PAGE process/scripting/doors.md>>>
# Cửa

cách script và triển khai các tấm tường trượt / xoay (hay còn gọi là cửa)

Cửa hoạt động được khét tiếng là một trong những vật thể phức tạp nhất để triển khai trong trò chơi điện tử. Trên trang này, chúng tôi sẽ vạch ra lý do vì sao cửa lại lắm rắc rối và khó nhằn đến thế, đồng thời trình bày nhiều chiến lược đã qua kiểm chứng thực tế để scripting hành vi của cửa trong level (màn chơi).

### Bài toán cái cửa

Một cánh cửa xoay là hình khối động của level, vừa chặn tầm nhìn (đôi khi) vừa chặn di chuyển (đôi khi), có thể bị ngắt quãng, bị khóa hoặc bị phá hủy, có thể bị chặn bởi đồ vật vô tri hoặc nhân vật... Tổ hợp trạng thái phong phú này tạo ra hàng tá tình huống biên (edge cases) rất khó xử lý cho mượt mà.

Để tìm hiểu nhập môn về những nan đề xoay quanh cái cửa, hãy xem bài blog ["The Door Problem"](L313) của Liz England, bài viết đề cập đến cánh cửa như một điểm giao nhau đầy rắc rối giữa mọi bộ phận trong một studio game lớn.

Loại cửa game đơn giản nhất, ổn định nhất và không bao giờ dính lỗi là *không có cửa nào cả.* Vì vậy, trước khi thêm một cái cửa vào level, hãy tự hỏi xem bạn có thực sự cần một cái cửa ở đó không?

Tuy nhiên, nếu bạn buộc phải có cửa, chúng tôi sẽ bàn về hai nhóm vấn đề của cửa: chuyển động và trạng thái.

### Cách xử lý chuyển động của cửa

Trước tiên, hãy quyết định kiểu chuyển động cửa cần triển khai.

**Cửa trượt** đơn giản hơn cửa xoay rất nhiều. Chúng có thể thụt vào trong tường / sàn / trần và không dễ bị chặn khi mở. Tuy nhiên, một cánh cửa trượt lại ngầm gợi ý về một xã hội hùng mạnh hoặc đã công nghiệp hóa mới có thể chế tạo và vận hành cửa trượt, chẳng hạn như cửa sập thành trì khổng lồ, âu tàu, cửa kính cảm biến siêu thị hay cửa khoa học viễn tưởng tương lai kiểu Star Trek có thể sẽ không phù hợp với bối cảnh hư cấu trong level của bạn.

**Cửa xoay** quét qua một diện tích lớn, dễ làm kẹt vật thể và rất dễ bị chặn không cho mở hoặc đóng chỉ bằng cách đứng chắn ngang đường. Điều này khiến vật lý của chúng phức tạp hơn cửa trượt. Dẫu vậy, ngoài đời thực chúng lại đời thường và phổ biến hơn cửa trượt rất nhiều, và gợi lên cách xây dựng thế giới (worldbuilding) không mang màu sắc tương lai.

**Với hầu hết các vấn đề vật lý của cửa, hãy ưu tiên sự tiện lợi cho người chơi, kể cả khi điều đó phi thực tế hay thiếu công bằng.** Đó là nguyên tắc kim chỉ nam cơ bản của chúng tôi đằng sau những thông lệ chung sau đây trong việc xử lý chuyển động và va chạm của cửa:

* Để tiện lợi, cửa xoay nên có bản lề hai chiều và mở được cả hai hướng, đẩy ra ngoài / hướng ra xa nhân vật đang mở cửa. (theo [The Last of Us 2](L314))
* Nếu NPC có thể dùng cửa, AI của chúng nên tự "thu gọn" lại khi chui qua khung cửa và tránh đứng chắn lối kẻ khác. Nếu NPC có AI tìm đường, hãy tự động tạo hoặc đặt thủ công các nút gợi ý AI (AI hint nodes) để buộc NPC tránh xa cánh cửa trừ khi chúng đang thực sự sử dụng nó. (theo [Half-Life 2](L315))
* Nếu level thiên về khám phá, hãy để các cánh cửa đã mở giữ nguyên trạng thái mở để người chơi dễ theo dõi những nơi họ đã đi qua. Nhưng nếu level thiên về sự căng thẳng cao độ hoặc chiến đấu, hãy để cửa tự động từ từ khép lại sau lưng người chơi nhằm đơn giản hóa không gian encounter (trận chạm trán). (theo [The Last of Us 2](L316))
* Khi dùng các engine vật lý, hãy thử mô phỏng vật lý bộ cơ cấu cửa, tức là tác dụng mô-men xoắn hoặc vận tốc lên rigidbody / bản lề, để nó có thể tương tác với các vật thể vật lý khác "miễn phí". (theo [Gone Home](L317))
* Cửa phải đẩy gọn mọi vật cản chắn đường thì mới đóng lại được.
  * Cửa kiểu Quake gây lực sát thương lên các vật thể chắn đường, đôi khi vô tình giết chết người chơi. Cơ chế này biến cánh cửa thành một mối nguy nhẹ, hợp với một game hành động arcade cục súc như Quake, nhưng hiển nhiên là không phù hợp với các thể loại khác.
  * Nếu trạng thái cuối cùng của cửa không quan trọng, hãy cứ để cửa dừng chuyển động ở trạng thái hé mở, và tắt lực đóng cửa ngay khi nó va chạm với vật thể khác (theo [Gone Home](L317)).
  * Tuy nhiên, nếu cánh cửa bắt buộc phải đóng sập lại bằng mọi giá, hãy tác dụng một lực giảm dần theo khoảng cách để đẩy các vật thể lân cận ra xa, có giới hạn trên cho độ lớn của lực. (theo [Bioshock 2](L318))

!["Người chơi cũng có thể cố đi thẳng vào một cánh cửa đang mở, và vì có sức mạnh vô hạn, về cơ bản là giật phăng nó khỏi bản lề luôn." Ảnh chụp màn hình nhà phát triển trong Gone Home, từ bài viết "Code Judo" của Johnnemann Nordhagen](IMG250)

### Cách xử lý trạng thái của cửa

Các level thường có nhiều loại cửa khác nhau, vì vậy script cửa cốt lõi phải hỗ trợ nhiều hành vi khác nhau. Nếu bộ công cụ của bạn chưa có sẵn thực thể (entity) cửa, có thể bạn sẽ phải tự thiết kế riêng.

Loại cửa cơ bản nhất có hai trạng thái: mở hoặc đóng.

Nhưng một cánh cửa có hoạt ảnh cũng có thể đang chuyển động -- đang mở hoặc đang đóng -- và một số cửa có thể ở trạng thái mở hé. Bạn có thể cần các sự kiện `OpenStart`, `Opening`, `OpenFinished`, cũng như `CloseStart`, `Closing` và `CloseFinished`. Các sự kiện khác nhau này cung cấp những điểm móc nối hữu ích để chèn âm thanh, hoạt ảnh hoặc xung lực vật lý.

Một số tham số và thiết lập phổ biến cần mở ra để tùy chỉnh cho vật thể cửa:

* `moveDistance / rotateDistance`, tính bằng đơn vị của engine (cửa trượt) hoặc độ (cửa xoay)
  * một số dự án hoặc trường hợp sử dụng có thể cần cấu hình được trục (`axis`) chuyển động (ví dụ: cầu rút không xoay quanh trục "hướng lên" của nó)
  * cửa xoay cần một vị trí bản lề (`hinge`), có thể cấu hình dưới dạng vật thể bản lề vật lý, gốc tọa độ của mesh, hoặc cấu hình như một độ lệch vị trí cục bộ kiểu Vector3
* `moveSpeed / rotateSpeed`, tính bằng đơn vị engine trên giây (cửa trượt) hoặc độ / giây (cửa xoay)
* `delayBeforeClose`, tính bằng giây. Giá trị -1 có thể mang nghĩa "giữ mở luôn, không bao giờ tự động đóng."
* `startsOpen`, true hoặc false. Nếu là true, cửa sẽ tự động mở sẵn khi game bắt đầu / mặc định ở trạng thái mở. Một cánh cửa phức tạp hơn có thể triển khai điều này bằng giá trị `initialAjarAngle` thay thế. Trong trình soạn thảo level, các vật thể cửa nên luôn được đặt ở vị trí đóng.
* `openOnTouch`, true hoặc false. Nếu là true, người chơi có thể chạm vào hoặc đi vào một trigger vô hình để mở cửa; nếu là false, người chơi phải tự tay kích hoạt cửa hoặc bấm nút.
* `isLocked`, true hoặc false. Nếu là true, mặc định người chơi không thể mở cửa, và phải mở khóa bằng cách tìm chìa khóa hoặc vô hiệu hóa ổ khóa theo cách nào đó.

Ngoài ra, bạn cũng có thể muốn cung cấp sẵn cho các level designer nhiều cách khác nhau để đóng hoặc mở cửa. Hãy triển khai các hàm cơ bản `Open()`, `Close()`, và `Toggle()`, cùng với biến thể `ForceOpen()` hoặc `ForceClose()` có thể áp dụng thêm mẹo vật lý hoặc dịch chuyển tức thời để đảm bảo cửa đổi trạng thái bất chấp vật cản.

### Cửa khóa

Trạng thái cửa khóa đơn giản nhất là true / false. Tuy nhiên, kiểu nhị phân này không phải lúc nào cũng phản ánh đúng cách chúng ta sử dụng cửa khóa trong level design. Cửa khóa có thể trở nên phức tạp đến bất ngờ:

* Nếu một số cửa khóa vẫn luôn đóng lại được, trong khi một số cửa khóa khác thì không thể đóng hay mở bằng bất kỳ giá nào thì sao? *Đó là hai loại cửa khóa khác nhau.*
* Nếu một số cửa khóa là cửa giả không dẫn đi đâu cả, chỉ dùng để trang trí lấp chỗ trống trên tường và tạo cảm giác có hệ thống lưu thông (circulation) tự nhiên trong thế giới game thì sao? *Đây lại là một loại cửa khóa khác nữa.*
* Nếu một số cửa có thể bẻ khóa, nhưng một vài ổ khóa trên đường chính (critical path) gắn với nhiệm vụ lại đòi hỏi đúng chìa khóa riêng thì sao? (ví dụ: Skyrim) *Đây lại thêm hai loại cửa khóa khác nữa.*
  * Để xem tổng quan chơi thử được về các cơ chế bẻ khóa khác nhau trong nhiều tựa game, hãy xem ["Museum of Mechanics: Lockpicking" của Johnnemann Nordhagen](L319).
* Nếu một sự kiện nhiệm vụ toàn cục khóa toàn bộ các cánh cửa trong cả game, rồi sau khi xong nhiệm vụ lại mở khóa tất cả những cánh cửa đang khóa đó -- làm sao ta phân biệt được đâu là cửa vốn đã khóa từ trước và phải tiếp tục khóa, còn đâu là cửa trước đó vốn mở và giờ nên được mở khóa lại? *(Trong trường hợp của The Witcher 3, một level designer đã phải cấu hình thủ công lại từng cánh cửa một trong cả tựa game, xem* [*"How A Designer Accidentally Opened Every Door In The Witcher 3"*](L320)*)*
