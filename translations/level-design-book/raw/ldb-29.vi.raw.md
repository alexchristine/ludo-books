=== FILE ldb-29 ===
<<<PAGE process/scripting.md (tiếp)>>>
## Scripting là gì?

Các level designer sử dụng công cụ **scripting** để lập trình những quy tắc và hành vi game cụ thể cho một level (màn chơi). Một số ví dụ phổ biến về scripting trong level bao gồm:

* **Mục tiêu (Objectives)**, nhiệm vụ (quests), màn nhiệm vụ (missions) -- một chuỗi các đích đến và [encounter (trận chạm trán)](L7) có điểm đầu và điểm cuối
* **Trigger** thực thi logic khi bước vào một khu vực, chẳng hạn để mất máu hoặc nhận điểm, v.v.
* **Cổng chặn (Gates)** cản trở tiến trình cho đến khi người chơi giải quyết một vấn đề nào đó trong thế giới game
* **Vật thể / thực thể trong game (Game objects / entities)** có thể di chuyển hoặc phản hồi, như nút bấm, cửa, thang máy, tàu hỏa, bẫy, v.v.

(ví dụ về visual scripting)

### Code game so với script của level

Ở các thế hệ engine game trước đây, có một sự khác biệt kỹ thuật rất lớn giữa code của engine game và logic scripting bên trong một level.

Ví dụ, engine idTech2 của Quake 1 được viết bằng C / QuakeC, nhưng người viết script cho level phải dựa vào các **thực thể (entities)** làm sẵn với hành vi được định sẵn rất hẹp. Một thực thể *func\_button* chỉ có thể hoạt động như một cái nút bấm, và một thực thể *func\_door* chỉ có thể hoạt động như một vật thể trượt. Nếu một nhà thiết kế dựng cánh cửa thành một bệ phẳng "mở" theo hướng đi lên, thì cánh cửa đó về cơ bản trở thành thang máy; những mẹo lách luật (hack) đầy ứng biến này là điều cần thiết vì các level designer không dễ gì tự code thêm các loại thực thể mới. Thực thể chính là logic visual scripting dành riêng cho từng level, tồn tại dưới dạng dữ liệu được engine game diễn giải.

![ảnh chụp màn hình trình biên tập cho thấy thiết lập thực thể cực kỳ phức tạp (168 vật thể khác nhau!) để spawn vũ khí trong Quake 1 của Benoit "Bal" Stordeur https://twitter.com/BafuBal/status/1261974130624167937](IMG244)

Với các engine game hiện đại, scripting ngày càng thiên về văn bản và giống code hơn. Visual script Blueprint của Unreal Engine 4 tương đương với chức năng của C++, visual script Playmaker / Bolt của Unity khớp với C# API, người làm script cho Fallout 4 / Skyrim dùng ngôn ngữ Papyrus, và các engine khác thường xuyên nhúng Lua. Giờ đây về cơ bản tất cả đều là code cả.

Vậy nên: một **level script** đơn giản là một hành vi được lập trình giới hạn trong phạm vi (scope) của một level. Script thường tương tác với các vật thể hoặc vị trí cụ thể trong map, gắn kết vào những thực thể cụ thể. Chúng có chức năng hạn chế khi ra ngoài map này hoặc giữa các map khác nhau. Hãy hình dung nó như phần code "mềm" hơn, độc nhất cho một level nhất định, so với phần code cốt lõi "cứng" hơn được dùng chung cho mọi level trong toàn bộ game.

### Các giải pháp "hack"

Một **hack** trong scripting là một giải pháp chắp vá dùng một lần, dễ vỡ, tận dụng một hệ thống của game theo cách không đúng với mục đích thiết kế ban đầu, và vì thế không thể hỗ trợ phạm vi hành vi rộng hơn hay dễ dàng tái sử dụng ở chỗ khác trong game.

Ví dụ, trong DLC Broken Steel của Fallout 3, người chơi sửa chữa và đi trên một đoàn tàu điện ngầm trong một nhiệm vụ. Tuy nhiên, game không hề có bất kỳ hệ thống phương tiện hay tàu hỏa thực sự nào. Thay vào đó, [Fallout 3 dùng một pha hack cực kỳ khéo léo để giả lập tàu hỏa](L297). Thông qua script, game âm thầm ép người chơi trang bị một vật phẩm trong kho đồ tên là "DLC03MetroCarArmor" -- một chiếc băng đeo tay chạy một script camera khiến người chơi cảm thấy như mình đang ngồi trên một đoàn tàu đang chạy. Trong công cụ biên tập game GECK của Fallout 3, chiếc băng đeo tay này trông như một cái mũ hình tàu hỏa khổng lồ. (xem hình bên dưới)

Pha hack scripting này nghe có vẻ lố bịch, nhưng nó chạy ngon lành và tiết kiệm cho đội ngũ phát triển rất nhiều thời gian thay vì phải mất công xây dựng một tính năng phức tạp không cần thiết. Vậy nên đôi lúc dùng hack là hoàn toàn hợp lý, nhưng bạn chỉ có thể quyết định dùng một cú hack như thế khi đã [lập kế hoạch](L23) đủ kỹ cho phạm vi dự án của mình. Ở đây, các nhà thiết kế của Bethesda đã lên kế hoạch cho bản DLC của họ và biết rõ chẳng ích gì khi code cả một hệ thống tàu hỏa mà họ sẽ chẳng bao giờ dùng lại nữa, thế nên họ hack ra một đoàn tàu giả và phát hành dự án thành công mỹ mãn.

![Chiếc vòng tay "mũ tàu hỏa" DLC03MetroCarArmor của Fallout 3, khi xem trước trong công cụ biên tập GECK. Từ ](IMG245)


<<<PAGE process/scripting.md (tiếp)>>>
## Mục tiêu (Objectives)

nhiệm vụ (quests), màn nhiệm vụ (missions)... thường được tạo thành từ trigger và cổng chặn (gates)

Mô hình cờ phân nhánh (Branching flags model)

Các giai đoạn nhiệm vụ đánh số của Fallout / Skyrim (FSM?)

trực quan hóa dưới dạng lưu đồ (flow chart), có thể trở nên rất phức tạp


<<<PAGE process/scripting.md (tiếp)>>>
## Trigger

trigger cho phép chúng tôi định nghĩa các khối không gian (volumes) và khu vực, rồi áp dụng hành vi cho những vùng đó

trigger biết khi nào có thứ gì đó bước vào, ở lại, và rời đi... một trigger là một SỰ KIỆN (EVENT)

trigger cơ bản là bẫy, vùng gây chết, dung nham, v.v. hoặc để mở cửa

đối với chơi đơn (singleplayer), trigger nên vô hình, mượt mà và kỳ diệu, và đôi khi chỉ là các trigger dùng một lần? ... Dear Esther, trigger được dùng cho bóng ma và lời thoại dẫn chuyện (voice over)...

trigger phức tạp: các trigger tự thay đổi kích thước động như trong tủ quần áo của bố mẹ ở Gone Home?

đối với nhiều người chơi (multiplayer), trigger KHÔNG ĐƯỢC vô hình!!... các khu vực đặt bom (bomb site) trong CS, các điểm chiếm đóng (capture points) trong Overwatch


<<<PAGE process/scripting.md (tiếp)>>>
## Cổng chặn (Gates)

    xem thêm: Gating, [Cửa (Doors)](L33)

Cổng chặn là thứ cản trở hoặc chặn đường di chuyển của người chơi xuyên qua level (màn chơi), thường nằm dọc theo đường chính (critical path).

Bất chấp tên gọi, cổng chặn không chỉ là những cánh cửa. Hầu như bất cứ thứ gì trong một level đều có thể *đóng vai trò* như một cổng chặn, bởi bất kỳ chướng ngại vật nào làm chậm tiến trình hoặc dòng chảy (flow), dù ít hay nhiều, đều là một kiểu cổng chặn.

**Cổng chặn cứng (hard gate)** là khi người chơi không thể đi tiếp nếu chưa hoàn thành encounter (trận chạm trán) hoặc câu đố. Khi chúng tôi chỉ nói "cổng chặn", thường ý muốn nói đến cổng chặn cứng.

* Giết hết quái vật / trùm (boss) để mở cửa
* Nhấn tất cả các nút
* Nhặt chìa khóa
* Chỉ có NPC mới mở được cửa, vào lúc họ muốn (ví dụ: khi đã thoát khỏi giao tranh)

Hoặc xâu chuỗi tất cả những thứ này lại với nhau.... giết quái để lấy chìa khóa, nhấn nút để thả ra một con quái rớt chìa khóa, v.v.

### Cổng chặn mềm (Soft gate)

người chơi có thể đi vượt qua cổng chặn mà không cần hoàn thành encounter hay câu đố, nhưng họ bị ngăn cản rất mạnh mẽ để không làm vậy (ví dụ: quá đông quái vật)

Tinh tế hơn một chút và đỡ kiểu cầm tay chỉ việc hơn, hỗ trợ tốt hơn cho các speedrunner... nhưng có thể gây ra một chuỗi bối rối dây chuyền nếu người chơi cứ vô tình đi vượt qua các cổng chặn mà không nhận ra, không chắc chuyện gì đang xảy ra, hoặc cổng chặn có thể mềm đến mức chẳng có tác dụng gì cả

* (rất mềm) tầm nhìn (sightline) bị chắn, khúc cua tay áo (xem phần kiểu bố cục (typology))
* (mềm) câu đố di chuyển / nhảy đơn giản, xếp chồng thùng hộp
* (hơi mềm) cổng cửa mở chậm kiểu Valve
* (từ mức mềm đến mức hỏng luôn game) bố cục (layout) rối rắm, không rõ phải đi tiếp thế nào (tuy nhiên có thể dẫn đến cảm giác bối rối khó chịu thay vì bối rối thú vị)


<<<PAGE process/scripting.md (tiếp)>>>
## Scripting cho AI

### Bộ spawn (Spawners)

tủ giấu quái (monster closets)

AI đạo diễn (director AIs)

### Gợi ý cho AI (Hinting)

các nút tìm đường (pathfinding nodes), monsterjump, nút vật che chắn (cover nodes), khối chặn va chạm (clip volumes), giới hạn vùng truy đuổi (leashing)

Gợi ý vật che chắn (cover) cho NPC và AI

![góc nhìn trình biên tập về đánh dấu gợi ý nút vật che chắn (cover node) cho Gears Tactics của Splash Damage (từ https://www.splashdamage.com/news/blocktober-gears-tactics/) ](IMG246)

> "*Các khối hộp đỏ cao là vật che chắn đứng (còn gọi là cover “toàn phần”, mang lại khả năng bảo vệ cao nhất) và các khối hộp hồng nhỏ hơn là vật che chắn thấp (cover bán phần trong game*). *Các tâm ngắm màu vàng trên mỗi nút cover cho thấy những góc mà một người lính có thể bắn ra khi đứng ở nút cover đó. Các mũi tên cong màu vàng phía trên một số nút cover thấp cho thấy người lính có thể nhảy vượt qua nút cover đó sang một nút ở phía kề bên. Việc đặt các nút cover cẩn thận và tuân thủ nghiêm ngặt kích thước chuẩn (metrics) là điều thiết yếu để tạo ra một hệ thống cover gọn gàng, không lỗi và hoạt động đúng như kỳ vọng của người chơi. Nếu một vật che chắn quá cao thì bạn sẽ không thể nhảy vượt qua nó, và nếu một nút cover không được đặt đúng chỗ ở một góc tường thì người lính chiếm giữ nút đó sẽ không thể thò ra bắn vòng qua góc tường. Cả hai ví dụ này đều gây ức chế cho người chơi và bắt buộc phải tránh!"*
>
> *-- trích từ bài blog* [*"Blocktober: Gears Tactics"*](L298) *của Splash Damage*

nhiều game chiến đấu cũng tự động tạo đánh dấu rồi tinh chỉnh lại bằng tay (ví dụ: Uncharted 4)


<<<PAGE process/scripting.md (tiếp)>>>
## Biên đạo cảnh (Choreography)

Khi chúng tôi viết script cho NPC thực hiện các hành động cụ thể nằm ngoài phạm vi (scope) của AI thông thường, đặc biệt cho các đoạn cắt cảnh (cutscene) trong game và [kể chuyện](L32), thì kiểu scripting đó gọi là **biên đạo cảnh (choreography)**. Trong các dự án nhóm lớn, việc biên đạo nhân vật có thể thuộc trách nhiệm của người viết script (scripter), họa sĩ hoạt ảnh (animator), hoặc nghệ sĩ phim cắt cảnh chuyên trách (cinematics artist).

Các hành động scripting biên đạo phổ biến bao gồm:

* *Điều khiển cơ thể diễn viên NPC như nhìn, quay người, đi bộ, nói chuyện.* Kiểu biên đạo [dàn cảnh sân khấu (stage blocking)](L299) này nên kết nối vào cùng hệ thống cơ thể với AI chính của game, nghĩa là việc duy trì hai hệ thống đi bộ khác nhau sẽ đẻ thêm nợ kỹ thuật cho dự án của bạn.
* *Điều khiển hoạt ảnh (Animation control).* Ghi đè hoàn toàn tư thế đứng chờ mặc định hoặc hoạt ảnh toàn thân hiện tại. Ví dụ, nếu hai nhân vật chỉ ôm nhau đúng một lần trong game của bạn, bạn không nên tốn công lập trình hẳn một hệ thống ôm nhau chuyên biệt -- thay vào đó, bạn chỉ cần tạm thời ghi đè hoạt ảnh của họ bằng động tác ôm.
* *Đạo cụ và vật gắn kèm (Props and attachments).* Tạm thời gắn một vật thể vào một khớp xương của nhân vật, như gắn chiếc mũ lên đầu, hay cái cốc vào tay.
* *Độ trễ thời gian (Timing delays).* Chờ X giây, rất hữu ích cho nhịp độ (pacing) kịch tính hoặc những khoảng lặng.
* *Điều khiển camera.* Ép bộ điều khiển góc nhìn thứ nhất phải nhìn vào một thứ gì đó, hoặc spawn thêm các camera góc nhìn thứ ba với góc máy hoặc bố cục quay phim khác.
* *Quản lý trạng thái game (Game state management).* Với các game thiên về hệ thống hoặc chiến đấu, giải pháp tối ưu là tắt AI chiến đấu và vật lý của các nhân vật đang được biên đạo, đồng thời tạm dừng / chặn / xóa kẻ địch ở gần và cho các NPC đang diễn tạm thời bất tử. Nếu bạn không quản lý và dọn dẹp trạng thái game cho cảnh biên đạo, diễn viên của bạn có thể bất ngờ ngã lăn ra hoặc chết ngay giữa đoạn cắt cảnh.

![ảnh chụp màn hình công cụ biên đạo Faceposer được dùng cho Half-Life 2 (2004) với cửa sổ xem trước 3D và giao diện dòng thời gian theo rãnh (track) ](IMG247)

### Hệ thống tương tác vật thể

Taylor Swope, trưởng nhóm QA cho tựa game RPG "The Outer Worlds" (2019) của Obsidian, đã tốn rất nhiều thời gian để tìm lỗi cho một vấn đề scripting tương tác vật thể của NPC <https://twitter.com/_taylorswope/status/1205252714680045568>

> *Chúng tôi đã phát hành \[...] một bản vá cho lỗi "game tưởng bạn đồng hành của tôi đã chết" khét tiếng, thứ mà tôi tin là mình đã bỏ nhiều thời gian điều tra hơn bất kỳ lỗi đơn lẻ nào khác trong sự nghiệp.*
>
> *Đại ý của lỗi này là, với một số người chơi, nhiệm vụ của một bạn đồng hành sẽ bị đánh dấu là Thất bại (Failed) trong nhật ký nhiệm vụ, với lý do là người bạn đồng hành đó đã chết -- bất chấp thực tế rằng nhân vật đó vẫn đang sống sờ sờ và khỏe mạnh. Một lý do khiến nó khó khoanh vùng đến vậy là vì không thể biết chính xác lỗi xảy ra vào lúc nào -- tất cả các ca chúng tôi nhận được về cơ bản đều kiểu "này có chuyện gì đó tệ hại đã xảy ra trong mười tiếng qua và giờ nhiệm vụ của tôi hỏng rồi".*
>
> *Quá trình điều tra đòi hỏi phải lần ra vị trí của mọi script và dòng code có khả năng khiến game nghĩ rằng một bạn đồng hành đã chết. Thủ phạm hợp lý duy nhất là một đoạn scripting chạy khi máu của bạn đồng hành tụt về 0: nếu họ đang ở trong tổ đội (party), đoạn script sẽ đợi giao tranh kết thúc rồi hồi sinh họ; ngược lại, nó sẽ đánh dấu họ là chết "thật". \[Nhưng] nơi duy nhất trong game mà một bạn đồng hành có mặt nhưng không nằm trong tổ đội hoạt động là khi người chơi đang ở trên phi thuyền của mình. Vấn đề là, khi ở trên phi thuyền, các bạn đồng hành không thể bị gây sát thương (undamageable). Cuối cùng chúng tôi mới vỡ lẽ rằng "không thể bị gây sát thương" không đồng nghĩa với "bất khả xâm phạm" (invulnerable) -- họ không thể chịu sát thương từ các đòn tấn công nhưng vẫn có thể bị thương vì những thứ khác. Một trong số đó: rơi từ độ cao lớn.*
>
> *Vấn đề với giả thuyết đó là chẳng có chỗ nào trên phi thuyền của người chơi đủ cao để gây ra một cú ngã chết người. Thế là giờ chúng tôi lại phải tìm hiểu xem bằng cách thần kỳ nào mà các bạn đồng hành lại văng lên tận phía trên cao của level (màn chơi). Tôi đã thử đủ mọi giả thuyết, bao gồm "biết đâu dữ liệu độ cao của họ bị giữ nguyên khi dịch chuyển nhanh từ các map khác sang" và "biết đâu tương tác vật lý giữa hai bạn đồng hành khiến một người tăng tốc vọt thẳng lên trời". (Giả thuyết yêu thích nhất của tôi là "nhỡ đâu một bạn đồng hành đứng đúng chỗ một con bò spawn ra trong một sự kiện ngẫu nhiên và họ bị hất bay thẳng vào vũ trụ". Thật sự hụt hẫng khi giả thuyết đó không đúng.) Đến lúc này thì game đã phát hành rồi, và mọi hy vọng rằng đây chỉ là một trục trặc kỳ quặc mà chỉ vài lập trình viên thấy đều tan thành mây khói, khi người chơi khắp nơi bắt đầu báo cáo nhiệm vụ bạn đồng hành của họ bị thất bại.*
>
> *Cuối cùng, một bình luận bâng quơ trong bài đánh giá của một người dùng nhắc đến việc nhìn thấy một lỗi kỳ lạ khi một bạn đồng hành đang "leo vào hư không", và bình luận này đã dẫn tôi tới chỗ giải mã toàn bộ sự việc.*
>
> *Về phía phát triển, hệ thống để NPC tương tác với môi trường được gọi là "đồ nội thất" (furniture). Đôi khi nó là đồ nội thất theo nghĩa đen, như ngồi lên ghế, nhưng nó bao hàm mọi thứ từ dùng máy tính đầu cuối đến tựa lưng vào tường. Ở đâu đó sâu bên trong con quái vật phức tạp mang tên hệ thống nội thất đó, chúng tôi có đoạn code vô hiệu hóa mọi NPC không cho bắt đầu tương tác nội thất mới nếu người chơi đang trong một cuộc hội thoại.*
>
> *Vấn đề nằm ở chỗ việc leo thang được tính là hai tương tác nội thất khác nhau: một để bám lên thang và bắt đầu leo, và một để ngừng leo và bước khỏi thang. Thế nên, nếu ai đó bắt đầu leo thang và người chơi bước vào một cuộc hội thoại trước khi họ dừng lại, họ sẽ không thể thoát khỏi cái thang được, và, ừm….*\
> \
> \-- Taylor Swope (@\_taylorswope) <https://twitter.com/_taylorswope/status/1205252714680045568>

### Công cụ biên đạo cảnh

Các engine game thường có công cụ dòng thời gian theo rãnh (track) trực quan cho việc biên đạo như [Timeline](L300) (Unity) hoặc [Sequencer](L301) (UE4). Người viết script và họa sĩ hoạt ảnh thiết lập các rãnh khác nhau và đặt các sự kiện lên từng rãnh. Bằng cách này, game có thể nhập phần biên đạo dưới dạng một tài nguyên game (game asset) thay vì code, giúp tránh các lần biên dịch lại tốn thời gian và đơn giản hóa codebase.

Các dự án lớn có nhiều đoạn cắt cảnh hội thoại (như game RPG) thường dựa vào quy trình bán tự động để viết script cho phần biên đạo. Công cụ của họ tự động tạo ra các script cắt cảnh cơ bản cho mọi cuộc hội thoại, vì không khả thi để làm thủ công hàng trăm (hay hàng nghìn) đoạn cắt cảnh ngắn. Sau đó, người viết script và họa sĩ hoạt ảnh sẽ trau chuốt những phân cảnh quan trọng nhất bằng các phần biên đạo bổ sung, còn đội ngũ kiểm thử QA báo cáo lại bất kỳ phần biên đạo độ ưu tiên thấp nào bị lỗi cần chú ý sửa riêng. Các dự án nặng về lồng tiếng cũng cần điều chỉnh nhịp thời gian cảnh cho từng ngôn ngữ được lồng tiếng, và các game có chu kỳ ngày-đêm nên tự động ghi đè ánh sáng toàn cục bằng các thiết lập [ánh sáng](L9) đẹp hơn cho đoạn cắt cảnh và các góc quay cận cảnh.

Nếu dự án của bạn không có hoặc không cần các công cụ biên đạo chuyên dụng, thì bạn vẫn có thể biên đạo trực tiếp bằng code scripting gameplay. Hãy dùng những thứ như [yield](L302) (Unity C#) hoặc các nút [Wait](L303) (Unity Bolt) hay các nút [Delay](L304) / [Timer](L305) (UE4 BP) để gọi các hàm theo trình tự với thời gian bạn mong muốn. Phương pháp trực tiếp này rất hữu ích khi bạn cần toàn quyền truy cập vào mọi hàm scripting trong phần biên đạo của mình. Hãy tưởng tượng việc biên đạo 100 NPC đi qua một cánh cửa từng người một; công việc đó sẽ chậm chạp, đau khổ và chán ngắt trong một công cụ trực quan, nhưng lại dễ như ăn kẹo trong một ngôn ngữ scripting với vòng lặp for() và mảng.

![ảnh chụp màn hình Cutscene Editor được dùng cho Dragon Age Origins (2009) với cửa sổ xem trước camera 3D và dòng thời gian theo rãnh](IMG248)

### Ví dụ quy trình biên đạo cảnh: The Witcher 3

Đối với tựa game RPG thế giới mở đồ sộ The Witcher 3 (2015), nhà phát triển CD Projekt Red chia quy trình làm nhiệm vụ thành bốn giai đoạn: (1) *Viết kịch bản* phần lời thoại và lựa chọn theo định dạng kịch bản phim, (2) *Scripting nhiệm vụ* các nhánh có thể xảy ra và trạng thái game trong một công cụ lưu đồ visual scripting, (3) *Hội thoại và biên đạo cảnh* với bước tự động tạo sơ bộ, và (4) *Hậu kỳ* với các bản sửa lỗi và trau chuốt hình ảnh cho đoạn cắt cảnh.

Trình tạo cắt cảnh tự động trong công cụ thiết kế hội thoại ở đây đặc biệt thú vị. Nó lấy tệp âm thanh lồng tiếng và tự động sinh ra các rãnh cùng mốc thời gian cho các nhân vật, đi kèm các biến thể hoạt ảnh bán ngẫu nhiên và các góc máy tiêu chuẩn tuân theo những quy tắc quay phim cơ bản như shot-reverse-shot (quay đối đáp) và quy tắc 180 độ. Kết quả là một điểm khởi đầu cơ bản cho một đoạn cắt cảnh đã hoàn thiện phần lớn, cho phép người biên đạo tập trung nhiều hơn vào việc thêm chi tiết và không khí thay vì làm công việc lặp đi lặp lại nhàm chán để dựng khung nền tảng.

![sơ đồ công cụ tạo cắt cảnh của The Witcher 3, trích từ GDC 2016: "Cinematic Dialogue in The Witcher 3"](IMG249)

Dù các điểm yếu của phương pháp này không thực sự được đề cập trong [bài nói chuyện tại GDC 2016 của CDPR](L306), chúng tôi có thể hình dung nhược điểm chính ở đây là nó đòi hỏi bạn phải chốt xong và hệ thống hóa phần lớn kịch bản, bản thu âm lồng tiếng, cũng như bộ hoạt ảnh để nạp vào trình tạo. Nếu thiếu các tài nguyên âm thanh đã gắn thẻ và nhân vật gần như hoàn thiện, trình tạo sẽ rất khó hiểu phải làm gì. Như mọi hệ thống tạo sinh theo thủ tục (procedural generation) khác, nó phụ thuộc rất nặng vào dữ liệu đầu vào, và nếu không có đầu vào tốt, có ý nghĩa thì nó sẽ chỉ cho ra "[vấn đề bát cháo yến mạch (oatmeal problem)](L307)."

Những chi tiết thú vị khác về quy trình biên đạo cảnh của CDPR:

* Game được viết script và biên đạo bằng tiếng Anh, nhưng độ dài của âm thanh lồng tiếng rõ ràng sẽ thay đổi theo từng ngôn ngữ. Vì vậy với mỗi bản địa hóa, phần biên đạo và chuỗi góc máy sẽ tự động được tăng tốc hoặc làm chậm lại; ví dụ, phần biên đạo tiếng Pháp chạy chậm hơn 16% so với tiếng Anh. [\[37:46\]](https://youtu.be/chf3REzAjgI?t=2266)
* Để ngăn NPC và động vật hoang dã chen ngang làm hỏng đoạn cắt cảnh, các nhà biên đạo đã blockout (khối thô) một hộp va chạm vô hình / khối trigger chặn va chạm / "vùng cấm" ("deny area") để đẩy những nhân vật không thuộc cảnh biên đạo ra xa và giữ cho khung hình camera luôn thông thoáng. [\[40:25\]](https://youtu.be/chf3REzAjgI?t=2425)

{% embed url="<https://www.youtube.com/watch?v=2i20yfXclYI&list=PLKxcJnEm0gWdlkPPfmSFz-m3iMX5JGaZN&index=8>" %}
video giới thiệu công cụ tạo cắt cảnh của The Witcher 3, với hai biến thể được tạo ngẫu nhiên trên cùng một cảnh hội thoại
{% endembed %}
