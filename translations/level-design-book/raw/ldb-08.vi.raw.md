=== FILE ldb-08 ===
<<<PAGE process/combat/enemy.md>>>
# Thiết kế kẻ địch

tạo nguyên mẫu cho các loại NPC khác nhau với hành vi, điểm mạnh và điểm yếu cụ thể

## Thiết kế kẻ địch là gì?

**Thiết kế kẻ địch (enemy design)** là việc tạo nguyên mẫu cho các loại NPC thù địch khác nhau với hành vi, điểm mạnh và điểm yếu cụ thể.

Thiết kế kẻ địch thường là sự phối hợp phức tạp giữa nhà thiết kế AI, lập trình viên, họa sĩ nhân vật, họa sĩ diễn hoạt, nhà thiết kế âm thanh, v.v. Điều này nằm rất xa phạm vi (scope) của cuốn sách level design này. Dù vậy, các level designer vẫn phải có khả năng lên ý tưởng và tư duy lý thuyết về thiết kế kẻ địch, ngay cả khi họ không phải là những người chịu trách nhiệm trực tiếp triển khai chúng.

     *Để xem một vài ví dụ về thiết kế kẻ địch, hãy tham khảo* [*kích thước chuẩn (metrics) trong Doom*](L109) *và* [*kích thước chuẩn trong Quake*](L110)*.*

![Danh sách kẻ địch có thể phức tạp và đa dạng đến bất ngờ; sprite quái vật từ Doom 2 (1994) của id Software](IMG65)

## Danh sách kẻ địch

Hãy tưởng tượng chúng ta đang làm một game hành động. Dưới đây là một số vai trò cơ bản cần lấp đầy trong **danh sách kẻ địch (enemy roster)** — tập hợp các loại kẻ địch và vai trò chiến đấu mà chúng đảm nhận.

<table><thead><tr><th width="117.73879443585781">VAI TRÒ</th><th>HÀNH VI</th></tr></thead><tbody><tr><td>Lính thường (Grunt)</td><td>Tấn công cận chiến trực diện vào người chơi, dễ dụ (pull)</td></tr><tr><td>Tiểu đội (Squad)</td><td>Tấn công từ tầm trung / tầm xa, lý tưởng nhất là thay phiên nhau theo nhóm</td></tr><tr><td>Chỉ huy (Leader)</td><td>Khả năng sống sót cao, tăng sức mạnh (buff) cho đồng minh xung quanh theo cách nào đó</td></tr><tr><td>Đỡ đòn (Tank) </td><td>Khả năng sống sót cao, nhưng chậm hơn và to lớn hơn (dễ bắn trúng hoặc né tránh)</td></tr><tr><td>Bầy đàn (Swarm)</td><td>Kẻ tấn công nhỏ, nhanh, máu ít nhưng sát thương cận chiến cao</td></tr><tr><td>Bắn tỉa (Sniper)</td><td>Kẻ tấn công tầm xa chậm chạp, yếu ớt, rất dễ bị hạ khi không có kẻ khác hỗ trợ</td></tr></tbody></table>

![các thiết kế lính Combine khác nhau trong Half-Life 2 (2004) và Half-Life: Alyx (2020) của Valve Software](IMG66)

Một NPC kẻ địch hoàn chỉnh và hoạt động tốt thường đòi hỏi sự phối hợp giữa nhà thiết kế, họa sĩ và lập trình viên. Khối lượng công việc có thể rất lớn, và nó nằm rất xa phạm vi của cuốn sách level design này.

Ở đây chúng tôi sẽ tập trung vào trách nhiệm của nhà thiết kế chiến đấu (combat designer) / level designer trong việc bảo vệ các tính năng gameplay và khả năng nhận diện rõ ràng (readability):

* **Hình dáng đặc trưng (silhouette)** độc đáo để người chơi có thể phân biệt loại kẻ địch ở tầm trung (\~10+ mét trở lên).
* Các chi tiết thiết kế và hoạt ảnh giúp **báo hiệu trước (telegraph)** trạng thái, ý định, cũng như điểm mạnh / điểm yếu của kẻ địch.
  * *ví dụ: trong Skyrim, gã khổng lồ mang lại cảm giác to lớn và chậm chạp, bạn phải cơ động né tránh và bào mòn nó dần dần*

![Slide "Read Hierarchy" (Thứ bậc nhận diện) nhấn mạnh vào hình dáng nhân vật và độ tương phản ở tầm ngực, trích từ ["How Valve Connects Art Direction to Gameplay" (Gamefest 2008) của Moby Francke và Randy Lundeen](L106)](IMG61)

### Cân bằng danh sách kẻ địch

Sẽ rất hữu ích nếu tổ chức danh sách kẻ địch bằng một bảng tính / ma trận:

<table><thead><tr><th width="150">VAI TRÒ</th><th width="150">TỐC ĐỘ<select><option value="d14d4be135804e6696be69f2b709a7f1" label="Chậm" color="blue"></option><option value="e8071ccbc57e4ce1b05c8e6997f60415" label="Trung bình" color="blue"></option><option value="e0b5b4cca0dd440482f1c6386a3f1c98" label="Nhanh" color="blue"></option></select></th><th width="160">MÁU<select><option value="08a41c46480d4f649416660d714deebf" label="Yếu" color="blue"></option><option value="f7f9f194158d4cab911ef40a92a5d808" label="Trung bình" color="blue"></option><option value="f23aa049bcb6404dabb303efaefa2eb0" label="Mạnh" color="blue"></option></select></th><th width="150">TẦM ĐÁNH<select><option value="012d4590597a4a818fe472e4d3676acc" label="Gần" color="blue"></option><option value="6f674bb3d7a946029b314530de063cf8" label="Trung" color="blue"></option><option value="29ab787a1212480fab2ded9741c57f26" label="Xa" color="blue"></option></select></th><th>DPS<select><option value="6df5f8bee8bd402bb7974490c839916d" label="Thấp" color="blue"></option><option value="014b9544cf704863b1f5e45240ad13de" label="Trung bình" color="blue"></option><option value="7e527dfaec044bc7aa3cb5acf2f6e7e6" label="Cao" color="blue"></option></select></th></tr></thead><tbody><tr><td>Lính thường (Grunt)</td><td><span data-option="e8071ccbc57e4ce1b05c8e6997f60415">Trung bình</span></td><td><span data-option="08a41c46480d4f649416660d714deebf">Yếu</span></td><td><span data-option="012d4590597a4a818fe472e4d3676acc">Gần</span></td><td><span data-option="014b9544cf704863b1f5e45240ad13de">Trung bình</span></td></tr><tr><td>Tiểu đội (Squad)</td><td><span data-option="e8071ccbc57e4ce1b05c8e6997f60415">Trung bình</span></td><td><span data-option="f7f9f194158d4cab911ef40a92a5d808">Trung bình</span></td><td><span data-option="6f674bb3d7a946029b314530de063cf8">Trung</span></td><td><span data-option="6df5f8bee8bd402bb7974490c839916d">Thấp</span></td></tr><tr><td>Chỉ huy (Leader)</td><td><span data-option="e8071ccbc57e4ce1b05c8e6997f60415">Trung bình</span></td><td><span data-option="f7f9f194158d4cab911ef40a92a5d808">Trung bình</span></td><td><span data-option="6f674bb3d7a946029b314530de063cf8">Trung</span></td><td><span data-option="014b9544cf704863b1f5e45240ad13de">Trung bình</span></td></tr><tr><td>Đỡ đòn (Tank)</td><td><span data-option="d14d4be135804e6696be69f2b709a7f1">Chậm</span></td><td><span data-option="f23aa049bcb6404dabb303efaefa2eb0">Mạnh</span></td><td><span data-option="012d4590597a4a818fe472e4d3676acc">Gần</span></td><td><span data-option="7e527dfaec044bc7aa3cb5acf2f6e7e6">Cao</span></td></tr><tr><td>Bầy đàn (Swarm)</td><td><span data-option="e0b5b4cca0dd440482f1c6386a3f1c98">Nhanh</span></td><td><span data-option="08a41c46480d4f649416660d714deebf">Yếu</span></td><td><span data-option="012d4590597a4a818fe472e4d3676acc">Gần</span></td><td><span data-option="6df5f8bee8bd402bb7974490c839916d">Thấp</span></td></tr><tr><td>Bắn tỉa (Sniper)</td><td><span data-option="d14d4be135804e6696be69f2b709a7f1">Chậm</span></td><td><span data-option="08a41c46480d4f649416660d714deebf">Yếu</span></td><td><span data-option="29ab787a1212480fab2ded9741c57f26">Xa</span></td><td><span data-option="7e527dfaec044bc7aa3cb5acf2f6e7e6">Cao</span></td></tr></tbody></table>

Bảng này có thể giúp cân bằng danh sách hoặc chỉ ra những khoảng trống, nhưng đừng để bảng tính trói buộc bạn vào một lối tư duy duy nhất. Ví dụ, trong ma trận trên:

* Chỉ có đúng 1 kẻ địch tốc độ Nhanh? Có lẽ Chỉ huy (Leader) cũng nên Nhanh, để tạo cảm giác khác biệt hơn so với Tiểu đội (Squad)?
* Không có kẻ địch Tầm trung - DPS cao nào cả. Liệu có nên có không? Như vậy có vui hay hữu ích không?
* Thiết kế ma trận này có quá đơn giản không? Chúng ta có cần thêm cột Kích cỡ, cột Hành vi không? v.v.

Để phân tích danh sách kẻ địch trong một game có sẵn: hãy chơi nhiều level (màn chơi), sau đó tự lập bảng tính của riêng bạn với các cột do bạn chọn.

* Loại địa hình / cách bố trí nào phát huy hiệu quả tốt nhất cho từng loại kẻ địch?
* Những loại kẻ địch nào phối hợp tốt với nhau? Tại sao?
* Những tổ hợp kẻ địch nào xuất hiện ở những level nào?

![Grunt, Elite, Jackal và Hunter là những kẻ địch rất đặc trưng của phe Covenant trong Halo 1 (2001) của Bungie](IMG67)

## Lời khuyên khi thiết kế kẻ địch

Một số đồng thuận chung / lời khuyên trong ngành về việc thiết kế các loại và danh sách kẻ địch:

* *Đa dạng (Diversity).* Mỗi loại nên mang lại cảm giác chiến đấu khác nhau, tránh tạo ra các kẻ địch na ná nhau.
* *Phân cấp (Hierarchy).* Một số loại yếu hơn, một số loại mạnh hơn. Hãy thể hiện thứ bậc này thật rõ ràng.
* *Giá trị lâu dài (Longevity).* Các loại kẻ địch không nên trở nên lỗi thời. Một kẻ địch yếu ở đầu game vẫn nên thú vị ở giai đoạn sau, hoặc một mini-boss giữa game nên chuyển đổi để trở thành một loại kẻ địch thường, v.v.
* *Tính nổi sinh (Emergence).* Các tổ hợp kẻ địch khác nhau nên tạo ra những tình huống khác nhau. Cùng một chiến thuật dùng để đối phó riêng lẻ từng loại sẽ kém hiệu quả hơn khi chúng đi cùng nhau.
* *Trí thông minh (Intelligence).* Tạo ảo giác về trí thông minh và các trạng thái cảm xúc khác nhau (sợ hãi, giận dữ, v.v.)
  * Kẻ địch "thông minh" nên có khả năng sống sót / lượng máu cao, nếu không chúng sẽ chết trước khi kịp thể hiện mình thông minh đến mức nào.
* *Tính nhất quán (Consistency).* Mang lại cảm giác có thể đoán trước, với các quy luật rõ ràng để người chơi nhận ra và khai thác.

![biểu đồ ma trận về "khác biệt hóa đơn vị trực giao" (orthogonal unit differentiation) của quái vật trong Doom 2, trong đó trục ngang là hành vi "Giữ khoảng cách vs Lao vào" và trục dọc là kiểu tấn công "Đạn bay (Projectile) vs Bắn trúng tức thì (Hitscan)"... slide trích từ ["Meaningful Choice in Game &#x26; Level Design" của Matthias Worch](L107) tại GDC 2014 [(Slide PDF)](L108)](IMG62)

## Cách thiết kế một kẻ địch

### 1. Xác định thiết kế cốt lõi của kẻ địch

Với hầu hết game hành động 3D, mỗi thiết kế kẻ địch ít nhất cần trả lời được những câu hỏi sau:

* **Máu (Health):** kẻ địch này trâu đến mức nào, thường trụ được bao lâu?
* **Tốc độ (Speed):** kẻ địch này di chuyển nhanh cỡ nào? Chậm hơn hay nhanh hơn người chơi?
* **Sát thương (Damage):** các đòn tấn công của kẻ địch nguy hiểm đến mức nào?
* **Tầm đánh / Hành vi (Range / Behavior):** kẻ địch tấn công ở tầm gần hay tầm trung / tầm xa?

Ở giai đoạn thiết kế ban đầu, các con số cụ thể không quá quan trọng vì chúng chắc chắn sẽ còn thay đổi rất mạnh. Chỉ cần ước lượng kiểu "10% / 50% / 100%" hoặc "thấp / trung bình / cao" là đủ, rồi tinh chỉnh các con số cụ thể sau khi bạn thực sự bắt đầu tạo nguyên mẫu và chơi thử (playtest).

#### MÁU

Người chơi phải tiêu tốn bao nhiêu tài nguyên để vô hiệu hóa kẻ địch này?

Các biến thể của máu: giáp / khiên, làm choáng / khựng (stun / stagger)

<div align="left" data-full-width="false">![slide từ một buổi nói chuyện về thiết kế năm 2002 của Bungie về thiết kế kẻ địch trong Halo, gợi ý mối tương quan "trâu hơn = thông minh hơn"](IMG63)</div>

#### TẦM ĐÁNH / HÀNH VI

Với tựa game hành động 3D Skylanders: Spyro's Adventure, nhà thiết kế Mike Stout của Activision-Blizzard chia sẻ về cách đội ngũ thiết kế hình thành 4 nguyên mẫu chính ("Gần, Xa, Bầy đàn, Hạng nặng" — Near, Far, Swarmer, Heavy) cũng như hành vi của chúng. Ông lập luận rằng kẻ địch cận chiến đứng một mình thường khá nhàm chán, và kẻ địch tầm xa mới là yếu tố quan trọng đối với level design:

> *"Kẻ địch tầm xa (Far Enemies) cực kỳ đơn giản, chúng chỉ là mấy gã đứng bắn bạn thôi. Nhưng chúng rất thú vị bởi vì môi trường có ý nghĩa \[ở đây]. Khi bạn chỉ có Kẻ địch tầm gần (Near Enemies), vì chúng không thể tấn công bạn từ xa, môi trường hoàn toàn chẳng còn quan trọng nữa: bạn đặt chúng trên gờ cao hay sau vật che chắn (cover) -- tất cả đều chẳng khác gì đánh nhau trên một mặt phẳng. Vì vậy, việc thêm Kẻ địch tầm xa vào một tình huống và kết hợp chúng với các loại khác sẽ khiến level design của bạn bỗng dưng bắt đầu trở nên có ý nghĩa."*
>
> \- Mike Stout, [GDC 2012: "Reaching Into the Toy-Chest: A Look into Skylanders: Spyro's Adventure's Design"](L98)

![Slide "Far Enemies" (Kẻ địch tầm xa), liệt kê các hành vi AI cốt lõi của một NPC kẻ địch tầm xa, trích từ GDC 2012: "Reaching Into The Toy-Chest: A Look Into Skylanders Spyro's Adventure's Design" của Mike Stout (qua GDC Vault)](IMG68)

Các biến thể của tầm đánh:

* Thiết kế đạn bay (tốc độ, quỹ đạo di chuyển)
* Kích cỡ (một thứ nhỏ ở đằng xa sẽ khó nhận ra và khó tấn công hơn so với một thứ to ở đằng xa)

### 2. Blockout (khối thô) đấu trường thử nghiệm

* Một căn phòng hình hộp lớn thường là tất cả những gì bạn cần, đừng tốn quá vài phút cho việc này
* Đối với kẻ địch tầm xa, hãy dựng thêm các biến thể gờ cao / khoảng trống / vật che chắn
* Mẫu bố trí cơ bản, đa dụng cho việc đánh bọc sườn và tận dụng vật che chắn: 3 làn kiểu iceworld

### 3. Tạo nguyên mẫu kẻ địch

* Tạo một vật thể giữ chỗ (placeholder)
  * Các hình khối có màu như hình hộp và hình viên nang trượt qua lại
  * Tài nguyên có sẵn, tái sử dụng mô hình nhân vật hiện có nhưng đổi màu khác
* Viết script (scripting) cho hành vi
  * nếu engine game hoặc công cụ có hệ thống scripting hoặc hệ thống AI đủ mạnh, bạn có thể tạo nguyên mẫu kẻ địch mà không cần chỉnh sửa trực tiếp mã nguồn game
  * nhưng thông thường, bạn sẽ cần lập trình game một chút
  * các mẫu AI scripting phổ biến: máy trạng thái (state machine), cây hành vi (behavior tree), hoặc một đống khối lệnh `if()`
* Chơi thử nguyên mẫu kẻ địch
  * Nếu có thể, hãy chuẩn bị lệnh console / menu debug để spawn thêm thật nhiều kẻ địch ngay trong game khi đang chạy

### 4. Tinh chỉnh kẻ địch

Một khi kẻ địch đã hoạt động được trong game, công việc của bạn mới chỉ bắt đầu. Lúc này bạn phải tinh chỉnh các chỉ số và hành vi của kẻ địch để đạt được mục tiêu trải nghiệm.

**Ở những lượt tinh chỉnh đầu tiên, chỉ nên thực hiện các thay đổi lớn.** Đừng chỉnh sửa lắt nhắt vì ở giai đoạn sớm như thế này bạn thậm chí sẽ chẳng nhận ra được những thay đổi nhỏ đó.

<details>

<summary><em>VÍ DỤ: Hãy tưởng tượng bạn đang tinh chỉnh lượng máu của một kẻ địch...</em></summary>

Nó đang có 100 máu, nhưng cảm giác quá yếu và cần mạnh hơn. ĐỪNG thử 115 máu, đó là một thay đổi nhỏ và bạn có thể còn chẳng cảm nhận được chút khác biệt nào khi chơi thử. Thay vào đó, hãy thử 200 máu.

* Nếu 200 cho cảm giác quá mạnh, xin chúc mừng! Giờ bạn đã xác định được khoảng 100-200 để tinh chỉnh ở giữa. Giờ hãy thử 150.
* Còn nếu 200 vẫn cho cảm giác quá yếu, bạn nên thử 300 hoặc thậm chí 400. Cứ tiếp tục cho đến khi xác định được một khoảng giá trị, rồi mới quay ngược lại.

</details>

### 5. Tạm gác lại, quay lại sau

Toàn bộ quá trình thiết kế kẻ địch có thể kéo dài nhiều năm xuyên suốt cả dự án, khi bạn dần dần bổ sung kẻ địch mới, vũ khí mới, tiến trình phát triển của người chơi, các level mới, v.v.

Đội ngũ dự án của bạn có thể đột ngột cắt bỏ một loại kẻ địch đang làm dở để kịp một mốc deadline quan trọng. Hoặc có thể bạn sẽ cần hạ cấp một thiết kế boss xuống thành một loại "mini-boss" yếu hơn nhưng tái sử dụng được. Một kẻ địch từng được tinh chỉnh hoàn hảo có thể bỗng dưng trở nên lỗi thời hoặc mất cân bằng. Đó đơn giản là bản chất của sáng tạo và thiết kế game: dự án sẽ luôn thay đổi và phát triển.

TODO: ví dụ, trực thăng (chopper) trong HL2

![các tần suất / nhịp điệu khác nhau khi chiến đấu với imp, shotgunner và chaingunner trong Doom 2... slide trích từ ["Meaningful Choice in Game &#x26; Level Design" của Matthias Worch](L107) tại GDC 2014 [(Slide PDF)](L108)](IMG64)

## Thiết kế boss

(đang bổ sung)

về cơ bản vẫn là cùng một quy trình như thiết kế kẻ địch nói chung, nhưng lần này là một trường đoạn điểm nhấn (setpiece) lớn

chỉ khác là bạn cũng nên tiếp tục lặp lại và chỉnh sửa phần blockout đấu trường trong lúc tạo nguyên mẫu boss

Một con boss không nhất thiết phải là một loại kẻ địch mới toanh; nó có thể là một loại kẻ địch sẵn có kèm phần scripting đặc biệt, hoặc thậm chí là một câu đố thiết kế xoay quanh một NPC. Bất kỳ trường đoạn điểm nhấn cao trào nào có xung đột và nguy hiểm đều sẽ mang lại cảm giác như một trận đánh boss.

## Tóm lại\...

* **Thiết kế kẻ địch** tốn rất nhiều công sức và thường đòi hỏi sự phối hợp với họa sĩ và lập trình viên để tạo ra một kẻ địch hoàn chỉnh dùng được trong game.
* **Danh sách kẻ địch** giúp bạn cân bằng các loại kẻ địch trong cùng một hệ sinh thái. Hãy tránh những kẻ địch thừa thãi không có mục đích hoặc tình huống sử dụng rõ ràng.
  * **Sự đa dạng** rất quan trọng. Nhiều khả năng bạn sẽ cần pha trộn giữa yếu và mạnh, chậm và nhanh, nhỏ và to, tầm gần và tầm xa, cùng mọi mức ở giữa.
* Cách thiết kế một kẻ địch:
  1. Xác định các chỉ số cốt lõi như **máu**, **tốc độ**, **sát thương** và **tầm đánh / hành vi**.
  2. **Blockout** một đấu trường thử nghiệm dạng phòng hộp lớn, nhưng đừng tốn quá vài phút để dựng nó.
  3. Tạo nguyên mẫu kẻ địch và **chơi thử**, bạn có thể cần kiến thức về scripting hoặc lập trình.
  4. **Tinh chỉnh** kẻ địch; hãy thử những thay đổi lớn, tránh chỉnh sửa nhỏ nhặt khi đang tạo nguyên mẫu.
* **Thiết kế boss** là một trường hợp đặc biệt: một encounter (trận chạm trán) mang tính điểm nhấn độc đáo gắn chặt hơn với một level cụ thể. Hãy liên tục cải tiến phần blockout đấu trường boss.

## Tiếp theo là gì?

* Tìm hiểu các khái niệm chung khác về [thiết kế chiến đấu](L29).
* Sử dụng kẻ địch cho [thiết kế encounter](L7).
