=== FILE ldb-07 ===
<<<PAGE process/combat.md>>>
# Chiến đấu

thiết kế xung đột vật lý giữa (các) người chơi và/hoặc NPC

## **Thiết kế chiến đấu là gì?**

**Thiết kế chiến đấu (Combat design)** là việc xây dựng các hệ thống game cho xung đột vật lý giữa (các) người chơi và thường có cả kẻ địch do AI điều khiển nữa. 

Trong level design, chúng tôi thường mặc định đây là chiến đấu cho một tựa game bắn súng góc nhìn thứ nhất (FPS) hoặc một game hành động 3D thời gian thực khác. Cuốn sách này cũng sẽ mặc định như vậy.

Lưu ý rằng chế độ đối kháng **người chơi đấu người chơi (PvP)** vận hành rất khác so với chiến đấu chơi đơn / hợp tác **người chơi đấu kẻ địch (PvE)**. PvP thường hàm ý cơ hội chiến thắng công bằng cho tất cả các đấu thủ. Ngược lại, PvE mang lại chiến thắng có phần trì hoãn nhưng chắc chắn sẽ đạt được. Đây là hai lời hứa hoàn toàn khác nhau dành cho người chơi, và vì thế level design cũng khác nhau.

     *Nếu thực ra bạn không chọn con đường bạo lực, vậy hãy nhảy thẳng sang tìm hiểu về* [*Bố cục (Layout)*](L3)*.*

![ảnh chụp màn hình của Doom (1993), một tựa game bắn súng góc nhìn thứ nhất đời đầu đã phổ biến hóa nhiều khuôn mẫu thiết kế chiến đấu ngày nay](IMG56)

## Hệ thống chiến đấu

Khi làm một game chiến đấu, bạn có hai lựa chọn:

* Mod một game chiến đấu có sẵn.
* Tự xây dựng gameplay chiến đấu của riêng bạn từ con số không.

Bạn không thể làm ra những level (màn chơi) chiến đấu hay nếu không có hệ thống chiến đấu tốt. Nhưng việc phát triển bộ công cụ chiến đấu cốt lõi này đòi hỏi rất nhiều lập trình, mỹ thuật, hoạt ảnh, âm thanh và tinh chỉnh. 

Đây là một chủ đề phức tạp nằm ngoài phạm vi (scope) của một cuốn sách về level design. Hỏi "làm sao để tạo ra chiến đấu hay?" cũng giống như hỏi "làm sao để làm ra một game hay?" Đó là một câu hỏi rất lớn.

Đây là lý do chúng tôi cực lực khuyên bạn nên mod: bằng cách đó, bạn có thể tái sử dụng các hệ thống chiến đấu cốt lõi đã được kiểm chứng của một tựa game mà không phải tự xây lại từ đầu.

     *Để xem danh sách các game chiến đấu được khuyên dùng để mod và nghiên cứu, hãy xem mục* [*Công cụ*](L20)*.*

![slide từ bài nói chuyện ["Reaching Into the Toy-Chest: A Look into Skylanders Spyro's Adventure's Design"](L98) của Mike Stout, tại GDC 2012](IMG50)

Nói vậy thôi, ngay cả khi bạn mod một game chiến đấu có sẵn, bạn vẫn phải có khả năng lý giải cách nó vận hành. Mọi game chiến đấu chơi đơn và nhiều người chơi đều có một dạng nào đó của các yếu tố cốt lõi sau:

* **Cơ chế chiến đấu (Combat mechanics)**
* **Thiết kế vũ khí (Weapon design)**
* **Kinh tế (Economy)**

Ở một studio thương mại lớn với các vai trò phát triển chuyên biệt, **không yếu tố chiến đấu cốt lõi nào kể trên thuộc trách nhiệm của level designer**. Tuy nhiên, một level designer không thể tạo ra level nếu không hiểu rõ chúng.

![hình ảnh từ bài nói chuyện ["Creating Conflict: Combat Design for AAA Action Games"](L99) của Michael Barclay và cộng sự, tại GDC 2016](IMG51)

### Cơ chế chiến đấu

**Cơ chế chiến đấu** là các hành động / kỹ năng / vũ khí lặp đi lặp lại mà người chơi dùng để chiến đấu với kẻ địch. Một số cơ chế chiến đấu phổ biến:

* **Di chuyển** tránh khỏi nguy hiểm, kiểm soát **lãnh địa (territory)**
* **Ngắm bắn** vào các loại kẻ địch cụ thể / điểm yếu
* **Căn thời gian** tung đòn đánh khi thấy **dấu hiệu báo trước (tell / telegraph)** (cơ hội)
* Nối tiếp các đòn đánh thành **combo**, kết hợp nhiều hành động hoặc vũ khí
* **Đỡ** đòn tấn công của kẻ địch; **đánh bật (parry)** / **phản đòn (counter)** / **né tránh (evade)** đúng lúc
* Sử dụng **bẫy** như thùng thuốc nổ, nước, dung nham, vách đá, v.v.

![ảnh GIF động của map thử nghiệm ban đầu + bản mẫu chiến đấu từ năm 2014 cho God of War (2018) của Sony Santa Monica](IMG57)

### Thiết kế vũ khí

Nhiều game cung cấp cho người chơi nhiều loại vũ khí để sử dụng. **Thiết kế vũ khí** là việc lên ý tưởng, triển khai và cân bằng kho vũ khí này. Một số khía cạnh cần cân nhắc:

* **Cảm giác và ảo mộng sức mạnh của vũ khí (Weapon feel and fantasy)** (ví dụ: súng to nặng chậm chạp so với dao găm lén lút so với cưa máy ồn ào)
* **Chỉ số** như sát thương, tầm bắn, tốc độ bắn, nguồn đạn dược đa dạng
  * Đối với súng: độ tản đạn, độ giật, ống ngắm, độ xuyên giáp, cỡ băng đạn, tốc độ nạp đạn đa dạng
* **Nhận thức tình huống** để chọn loại vũ khí phù hợp / hiệu quả nhất

![Các loại vũ khí từ Doom (1993) đã truyền cảm hứng cho nhiều game bắn súng sau này: (1) Chainsaw, (2) Pistol, (3) Shotgun, (4) Super Shotgun, (5) Chaingun, (6) Rocket Launcher, (7) Plasma Gun, (8) BFG](IMG58)

### Kinh tế

**Kinh tế** là một thuật ngữ thiết kế game tổng quát chỉ toàn bộ hệ thống chi phí / lợi ích / phần thưởng mà người chơi phải cân nhắc xuyên suốt trò chơi. Khả năng tiếp cận tài nguyên của người chơi ảnh hưởng đến việc họ dùng cơ chế và vũ khí nào, cũng như vào thời điểm nào:

* **Kinh tế vũ khí:** đạn dược, thời gian (DPS), kho vũ khí / trang bị mang theo (loadout)
  * *ví dụ: người chơi chỉ còn 1 quả tên lửa, nên họ để dành cho đến khi gặp một kẻ địch mạnh có điểm yếu trước tên lửa*
  * *ví dụ: người chơi chỉ còn 15 giây dưỡng khí dưới nước, nên họ cần một vũ khí có DPS cao để chiến đấu với kẻ địch dưới nước*
* **Trạng thái người chơi:** *kinh tế ngắn hạn* như máu, túi đồ, vật phẩm tiêu hao
  * *ví dụ: người chơi đang có 99% máu, nên họ sẽ né một vật phẩm hồi +25% máu, vì làm thế sẽ "lãng phí" 24% lượng hồi phục của vật phẩm đó*
* **Tiến trình người chơi:** *kinh tế dài hạn* như điểm kinh nghiệm, kỹ năng nội tại (perk), nâng cấp, trang bị
  * *ví dụ: người chơi đang có 99% máu, nhưng họ có một nâng cấp cho +100% sát thương khi đầy máu, nên họ vẫn quyết định nhặt vật phẩm hồi +25% máu vì lượng sát thương cộng thêm đáng giá hơn phần máu hồi bị lãng phí*

![Bảng tính tiến trình vũ khí được dùng cho tựa game nhập vai hành động God of War: Ragnarok (2022), trích từ bài nói chuyện ["Reckoning With Fate: Combat At The Scale of Ragnarok" (2023) của Rob Meyer (qua YouTube)](L100)](IMG52)

> *"Chúng tôi cố gắng mô hình hóa kỳ vọng của mình về việc thu thập trang bị và tiến trình phát triển theo cách mà trên giấy tờ có vẻ lành mạnh, rồi liên tục chơi thử (playtest) và điều chỉnh lặp đi lặp lại để thực tế chơi thử khớp với các mô hình đó.* \
> \
> *\[Đây là bảng tính (ảnh trên) về] tiến trình cấp sức mạnh dự kiến của các ô trang bị khác nhau tại các thời điểm khác nhau trong game. Mỗi hàng là một level khác nhau trong game theo trình tự thời gian. Mỗi cột là một món trang bị khác nhau, và đây là các cấp độ mà chúng tôi kỳ vọng bạn sẽ nâng món trang bị đó lên tại thời điểm ấy trong game. Chúng tôi liên tục đối chiếu những gì chúng tôi nghĩ nên xảy ra với những gì thực sự xảy ra trong các buổi chơi thử...*
>
> *Một mẹo chúng tôi đã dùng là \[làm cho việc nâng cấp trang bị hiện có đắt đỏ hơn mua trang bị mới] để bạn có động lực tạm thời đi tìm trang bị mới \[...] Hoặc tương tự, thưởng giáp cấp 5 trong phần nội dung khám phá khi chúng tôi biết tài nguyên để nâng cấp từ 4 lên 5 vẫn chưa có sẵn, nhờ đó chúng tôi đảm bảo bộ giáp đó sẽ cực kỳ hấp dẫn và kích thích trong một khoảng thời gian ngắn."*
>
> \-- Rob Meyer, ["Reckoning With Gate: Combat At the Scale of Ragnarok" (2023) (YouTube)](L101)

## Các ví dụ về chiến đấu

Dưới đây chúng tôi tóm tắt ba hướng tiếp cận chính đối với chiến đấu:

* **Chiến đấu cổ điển** (Doom, Quake) tập trung vào **di chuyển**
  * **Soulslike** (Dark Souls, Bloodborne, Elden Ring) đòi hỏi **né đòn**
  * Các trận đấu thường ở cự ly gần và diễn ra liên tục.
* **Chủ nghĩa hiện thực quân sự** (Counter-Strike, Call of Duty) xoay quanh **ngắm bắn**
  * **Battle royale** (Fortnite, PUBG, Apex Legends) bổ sung thêm yếu tố **kinh tế**
  * Các trận đấu thường ở tầm xa và thất thường.
* **Chiến đấu hiện đại** (Halo, Team Fortress 2, Overwatch) nhấn mạnh vào **sát thương**
  * **Game bắn súng nấp bắn (Cover shooter)** (Gears of War, Uncharted) bổ sung thêm **chọn vị trí**
  * Các trận đấu thường ở tầm trung và có nhịp điệu.

Lưu ý: không tựa game nào nằm gọn hoàn toàn trong một hạng mục. Đây chỉ là các ví dụ / chỉ là một cách nhìn nhận về những tựa game này.

![ảnh chụp màn hình level biểu tượng "Dead Simple" trong Doom 2 của American McGee và Sandy Petersen.](IMG59)

### Chiến đấu cổ điển

Chiến đấu trong Doom (1993) có sẵn tính năng hỗ trợ tự động ngắm cực mạnh. Người chơi thậm chí còn không thể ngước lên hay cúi xuống theo chiều dọc. Doom rõ ràng không xoay quanh việc ngắm bắn. Thay vào đó, tốc độ cao của Doom cho phép tạo ra những level với số lượng kẻ địch đông đảo, các encounter (trận chạm trán) đa dạng và bố cục level rộng lớn trải dài.

> *"\[Người chơi] chạy với tốc độ khoảng 50 dặm một giờ theo tỷ lệ – nhanh một cách vô lý so với tiêu chuẩn hiện đại. Hầu hết kẻ địch trong Doom không có đòn tấn công trúng tức thì (instant-hit), và phần lớn những con có đòn đó thì lại khá yếu – mấy tên lính quèn và trung sĩ. Mọi đường đạn khác của kẻ địch đều mất thời gian bay mới chạm tới mục tiêu, và trông sẽ thật nực cười nếu đặt trong một đồ họa chân thực hơn.*
>
> *Vì vậy, do người chơi di chuyển cực nhanh trong Doom, và vì hầu hết đòn tấn công của kẻ địch đều có thể né được, người chơi có thể tránh được một lượng sát thương đáng kể chỉ bằng cách di chuyển. \[...] Điều này giải phóng cho các encounter của Doom để đưa vào số lượng kẻ địch khổng lồ, biến hóa các tình huống bằng cách pha trộn nhiều tỷ lệ mối đe dọa khác nhau, và sở hữu những không gian rộng lớn, trải dài, thường phi tuyến tính mà người chơi có thể băng qua dễ dàng."* 
>
> *--JP LeBreton,* [*Coelacanth: Lessons from Doom*](L102)

Các game nhập vai hành động kiểu Dark Souls hệ thống hóa cơ chế né đòn thông qua động tác "lộn né" (dodge roll) đi kèm "khung hình bất tử" (invincibility frames / I-frames), giúp vô hiệu hóa hoàn toàn sát thương nếu căn chuẩn thời điểm. Học cách đọc chiêu của kẻ địch và đổi vị trí / né đòn để tránh sát thương thường quan trọng hơn cả việc cầm vũ khí xịn nhất hay mặc trang bị mạnh nhất.

![ảnh chụp màn hình Quake (1996) đúng như diện mạo của nó vào năm 1996](IMG53)

### Chủ nghĩa hiện thực quân sự

Counter-Strike bản gốc (1999) đã phổ biến hóa lối chơi nhiều người chơi đối kháng theo đội mang phong cách quân sự chân thực. Vũ khí có độ sát thương cực cao và các pha đọ súng kết thúc chỉ trong vài giây. Thành công phụ thuộc vào tốc độ phản xạ nhanh và ngắm đúng chỗ vào đúng thời điểm, đồng thời quét sạch các góc bắn và tầm nhìn (sightline) -- nhưng lựu đạn choáng và lựu đạn khói có thể triệt tiêu khả năng quan sát. Các cơ chế đa dạng về độ chính xác của súng, độ giật và độ xuyên đạn càng củng cố trọng tâm vào việc quan sát và ngắm bắn này.

Thể loại battle royale gần đây hơn bắt đầu từ một bản mod cho dòng game bắn súng mô phỏng quân sự chân thực mang tên ARMA, và phần lớn cách tiếp cận của nó đã được kế thừa sang PUBG: Battlegrounds, tựa game bắn súng battle royale đầu tiên thành công về mặt thương mại. Điều này vẫn tiếp diễn ngay cả ở những game battle royale ít chất quân sự hơn như Fortnite hay Apex, nơi người chơi mới vẫn rất hay chết bất đắc kỳ tử dưới tay một tay bắn tỉa vô hình cách đó cả trăm mét. Tuy nhiên, tất cả những điều này đều phụ thuộc vào khả năng tích lũy nhu yếu phẩm và súng ống của người chơi, bổ sung thêm khía cạnh quản lý túi đồ và tiến trình phát triển kiểu RPG vào mỗi ván đấu.

![ảnh chụp màn hình gameplay trên map nhiều người chơi biểu tượng de_dust2 của Dave Johnston, trong Counter-Strike 1.6](IMG54)

### Chiến đấu hiện đại

Trong Halo: Combat Evolved (2001), người chơi di chuyển chậm chạp với cú nhảy rất lơ lửng, nên ở đây chẳng có mấy đất cho việc né đòn. Nhưng cũng chẳng đòi hỏi ngắm bắn quá gắt gao; khẩu súng lục mặc định khét tiếng là một trong những vũ khí bá đạo nhất game, cho phép bắn trúng đầu (headshot) tầm trung / tầm xa thường xuyên một cách dễ dãi nhờ hiệu ứng "nam châm" hỗ trợ ngắm tinh tế, cực kỳ phù hợp cho lối chơi console giải trí. Thay vì di chuyển hay ngắm bắn, Halo xoay quanh việc quản lý sát thương:

> *"Trong hầu hết mọi game FPS hiện đại, người chơi di chuyển khá chậm và một tỷ lệ lớn kẻ địch được trang bị các đòn đánh trúng tức thì – súng lục, súng máy, súng bắn tỉa. Điều này thường đặt người chơi vào vai trò "bị thịt hút sát thương" (damage sponge) – họ được thiết kế để hứng một lượng sát thương nhất định từ các đòn tấn công gần như không thể né của kẻ địch, rồi tìm vật che chắn (cover) và hồi phục. Lớp giáp tự sạc lại của Halo biến cơ chế này trở nên cực kỳ rõ ràng – mặc định bạn đang phơi mình trước sát thương và sẽ chết, còn việc tìm vật che chắn sẽ chặn đứng điều đó và khép lại vòng lặp cơ bản của mọi trận chiến."*
>
> \-- JP LeBreton, [Coelacanth: Lessons From Doom](L102)

Các game bắn súng đồng đội nhiều người chơi như Team Fortress 2 nhấn mạnh mạnh mẽ vào việc hồi máu, đến mức đội nào cũng luôn cần một người hồi máu (healer). Overwatch phát triển tiếp từ cơ chế giáp tự hồi của Halo. Các game bắn súng nấp bắn như Gears of War hay Uncharted có cơ chế máu tự hồi, nhưng gắn nhịp điệu này với việc ẩn nấp sau các vật thể. Chiến đấu hiện đại xoay quanh việc ăn đạn, luân phiên giữa các khoảng thời gian rủi ro và nghỉ ngơi.

![ảnh chụp màn hình gameplay của map nhiều người chơi được yêu thích Blood Gulch, từ Halo: Combat Evolved của Bungie](IMG55)

## TODO: Cách xây dựng chiến đấu

* blockout (dựng khối thô) một đấu trường thử nghiệm
  * khu vực mở và/hoặc kiểu 3 làn (3 lane)
* đặt một số kẻ địch vào
* chơi thử và lặp lại
* làm sao để biết khi nào chiến đấu đã "đủ tốt"?

## Các khái niệm cốt lõi cho level chiến đấu

Một khi bạn đã thiết lập xong các hệ thống chiến đấu cốt lõi, dù là thông qua việc chơi tựa game bạn đang mod hay tự xây dựng chiến đấu từ đầu, bạn đã sẵn sàng bắt đầu thiết kế những tình huống chiến đấu cụ thể hơn:

* [**Thiết kế kẻ địch**](L103) **là việc định nghĩa các loại NPC thù địch khác nhau.**
  * Lý tưởng nhất là mỗi loại có hành vi, điểm mạnh và điểm yếu riêng biệt.
  * Nếu không có một dàn kẻ địch đa dạng, các trận đấu sẽ mang lại cảm giác lặp đi lặp lại.
* [**Encounter**](L7) **là các trận chiến có cấu trúc chống lại NPC.**
  * Những câu đố chiến đấu mang tính mở; người chơi thường phải ứng biến để tìm ra lời giải
  * Việc triển khai thường liên quan đến một ít [scripting](L30).
* [**Vật che chắn**](L104) **là việc xây dựng không gian để chiến đấu từ đó.**
  * Đâu là nơi an toàn, và đâu là nơi rủi ro cao? Người chơi có thể chiến đấu hoặc hồi phục ở đâu?
  * Vật che chắn thay đổi theo cơ chế / vũ khí. Bạn cần có thiết kế chiến đấu cốt lõi trước.
* [**Cân bằng map**](L6) **là sự công bằng trong các lựa chọn của người chơi, thường là trong PvP.**
  * Người chơi có thể đi đâu, họ có thể kiểm soát lãnh địa nào? Làm sao người chơi biết được điều đó?
  * Một level cân bằng giúp người chơi tin tưởng vào [bố cục](L3) và thực sự dồn tâm huyết vào kết quả trận đấu.

Chúng tôi khuyên bạn nên tiếp cận chiến đấu theo đúng thứ tự liệt kê ở trên. Mỗi khía cạnh đều phụ thuộc vào khía cạnh trước đó. Để xây dựng encounter, trước tiên bạn cần thiết kế kẻ địch. Để bố trí vật che chắn, bạn cần có ý niệm về cách encounter đó nên diễn ra. Để cân bằng một map, bạn cần biết những kiểu vật che chắn nào là hợp lý.

![các nhân vật kẻ địch trong Halo (2001), một tựa FPS console đời đầu đã phổ biến hóa các trận chiến tiểu đội sống động và phương tiện cơ giới](IMG60)

## Ôn lại một chút\...

* **Thiết kế chiến đấu** là việc thiết kế các hệ thống cho xung đột vật lý.
* Để làm level chiến đấu, trước tiên bạn cần một game chiến đấu. Nhưng tự làm cả một tựa game thì rất khó, và đây chỉ là một cuốn sách về level design. Mod một game có sẵn sẽ dễ hơn.
* Các hệ thống chiến đấu phổ biến bao gồm:
  * **Cơ chế chiến đấu** như ngắm bắn, né đòn, căn thời gian, v.v.
  * **Thiết kế vũ khí**, một bộ công cụ đa dạng và thú vị để sử dụng
  * **Kinh tế**, các hệ thống chi phí / lợi ích cho vũ khí, túi đồ và tiến trình phát triển
* Một số ví dụ về chiến đấu:
  * **Chiến đấu cổ điển** & **soulslike** nhấn mạnh tốc độ và việc né đạn
  * **Chủ nghĩa hiện thực quân sự** & **battle royale** khiến súng ống và việc ngắm bắn trở nên quan trọng hơn
  * **Chiến đấu hiện đại** & **game bắn súng nấp bắn** xoay quanh việc quản lý máu / sát thương
* Để xây dựng một game chiến đấu, (TODO)

## Giờ làm gì tiếp?

* Đọc thêm về các khái niệm thiết kế cốt lõi cho level design chiến đấu:
  * [Thiết kế kẻ địch](L103)
  * [Thiết kế encounter](L7)
  * [Vật che chắn](L104)
  * [Cân bằng map](L6)
* Chuyển sang giai đoạn [Bố cục](L3).

### Đọc thêm về thiết kế chiến đấu

* ["Reckoning With Fate: Combat At The Scale of Ragnarok" (2023) (qua YouTube)](L105) là bài nói chuyện toàn diện nhất về thiết kế chiến đấu AAA hiện đại từ Rob Meyer, trưởng nhóm thiết kế chiến đấu của God of War: Ragnarok (2022). Meyer đưa ra các ví dụ cụ thể từ công việc của mình và trình bày chi tiết trách nhiệm của một combat designer tại Sony Santa Monica.
