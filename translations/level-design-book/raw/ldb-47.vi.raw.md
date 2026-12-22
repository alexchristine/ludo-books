=== FILE ldb-47 ===
<<<PAGE learning/projects/classic-combat.md>>>
# Chiến đấu cổ điển

bài tập thiết kế cho dòng game bắn súng cổ điển (retro shooter)

## Giới thiệu

Trong dự án này, bạn sẽ nghiên cứu, thuyết trình ý tưởng và dựng nguyên mẫu một đấu trường chiến đấu cho tựa game bắn súng góc nhìn thứ nhất cổ điển mang phong cách arcade nhịp độ nhanh. Các tựa game FPS kinh điển như Doom và Quake nhấn mạnh việc di chuyển không ngừng trước hàng đàn kẻ địch có hành vi AI đơn giản, và đã ảnh hưởng sâu sắc tới thiết kế game bắn súng hành động đương đại ngày nay. Bài tập thiết kế này tập trung nhiều hơn vào tư duy thiết kế và kỹ năng giao tiếp của bạn, hơn là kỹ năng xây dựng hay sản xuất.

{% hint style="success" %}
Trước khi tiếp tục, hãy chắc chắn rằng bạn đã đọc về [Nhịp độ (Pacing)](L24), [Cân bằng](L6), và [Encounter (Trận chạm trán)](L437).
{% endhint %}

{% hint style="warning" %}
Dành cho giảng viên: nếu bạn giao bài tập thiết kế này trong lớp học, chúng tôi đặc biệt khuyến nghị giao cùng một tựa game cho tất cả mọi người -- hoặc Doom, hoặc Quake.
{% endhint %}

![thiết kế encounter trong Quake 1, từ bài "The Door Problem of Combat Design" của Andrew Yoder (https://andrewyoderdesign.blog/2019/08/04/the-door-problem-of-combat-design/)](IMG400)

## 1. Nghiên cứu

### Chơi vài level (màn chơi) từ Doom 1, Doom 2, hoặc Quake 1 (60 phút)

* **Nếu bạn mới làm quen với game bắn súng góc nhìn thứ nhất hoặc thường không thích thể loại này,** hãy chọn Doom hoặc Doom 2.
  * [Làm theo hướng dẫn này để chạy được Doom](L478).
* **Nếu bạn quan tâm tới các chi tiết kỹ thuật chuyên sâu của thiết kế game bắn súng,** hãy nghiên cứu Quake.
  * [Làm theo hướng dẫn này để chạy được Quake](L479). Chúng tôi khuyến nghị dùng bản source port QuakeSpasm và không cài mod đồ họa.

Rất có thể là dạo gần đây bạn chưa chơi tựa game nào trong số này, thậm chí là chưa từng chơi bao giờ. Dù hay hay dở, đây vẫn là những tựa game biểu tượng có sức ảnh hưởng sâu sắc và vĩnh viễn tới ngành công nghiệp game. Có lẽ bạn nên tìm hiểu lý do vì sao.

Để phục vụ cho bài tập này, bạn cần chơi ít nhất 5-10 level, đủ để nhận diện hầu hết các loại vũ khí và quái vật, việc này có lẽ sẽ tốn ít nhất một giờ. Hãy chơi đủ nhiều để có thể bàn luận về nó, và dùng mã gian lận (cheat) hay chơi ở chế độ dễ cũng không sao cả -- chúng ta ở đây để học về thiết kế, không phải để chứng tỏ kỹ năng chơi game.

* Để kích hoạt chế độ bất tử trong Doom, gõ **`IDDQD`**.
* Để kích hoạt chế độ bất tử (god mode) trong Quake, mở bảng điều khiển (console) bằng phím **\~ (tilde)**, gõ **`god`**, rồi nhấn **enter**.

![cách tốt nhất để hiểu về chiến đấu là tự chơi game!... ảnh chụp màn hình Doom (1993)](IMG401)

### Đọc bài phê bình thiết kế chiến đấu (30 phút)

Cả Doom lẫn Quake đều đã được, nói theo kiểu giới học thuật, "lý thuyết hóa kỹ lưỡng". Đã có rất nhiều bài phân tích và phê bình thiết kế viết về cả hai tựa game này trong vài thập kỷ qua. Làm một nhà thiết kế game đồng nghĩa với việc tương tác với di sản này và tham gia vào cuộc đối thoại đó.

**Nếu bạn đã chơi Doom hoặc Doom 2,** hãy đọc bài tiểu luận ngắn ["Coelacanth: Lessons from Doom"](L102) của JP LeBreton, level designer gạo cội trong ngành từng làm BioShock và Psychonauts 2. **Sau đó suy ngẫm về các câu hỏi sau:**

* LeBreton nhắc tới một tựa game arcade năm 1982 tên là Robotron 2084. Nó có thực sự giống Doom đến thế không? Bạn có thể tự mình quyết định và [chơi Robotron miễn phí ngay trên trình duyệt tại Archive.org](L480) *(nhấn nút để khởi động trình giả lập, và khi thấy màn hình "Factory Settings Restored" thì nhấn F2).*
  * Sau khi chơi Robotron ít nhất 15 phút, hãy so sánh nó với Doom. Cách điều khiển có giống nhau không? Còn vũ khí, kẻ địch, và tất nhiên là cả level design thì sao?
* LeBreton lập luận rằng "thiết kế vũ khí của Doom mang tính trực giao (orthogonal) rất cao." Bạn nghĩ anh ấy muốn nói gì qua câu đó? Hãy nêu một ví dụ về tính trực giao trong một tựa game khác.
* Tại sao bài tiểu luận lại có tựa đề là "Coelacanth"? (Hãy Google thử.) Theo LeBreton, các tựa game FPS hiện đại đang làm gì, và anh ấy cảm thấy thế nào về chúng? Bạn đồng ý hay không đồng ý, tại sao có hoặc tại sao không?

**Nếu bạn đã chơi Quake,** hãy đọc [nhật ký thay đổi (changelog) của bản mod Quake "Copper"](L481) của Matthew Breit, level designer gạo cội trong ngành từng làm Quake 4, Titanfall và The Beginner's Guide. **Sau đó suy ngẫm về các câu hỏi sau:**

* Giải thích chỉnh sửa của Breit đối với công thức ngắm lựu đạn của Ogre, và tóm tắt lý do tại sao anh ấy cho rằng điều đó là cần thiết. Có những lập luận phản bác nào đối với hành vi mới này không?
* Google cách giáp của người chơi trong Quake hoạt động. Công thức giảm sát thương của giáp là gì, và lời phê bình cũng như cách sửa của Breit cho nó là gì? Bạn có đồng ý không?
* Các trụ cột thiết kế (pillar) của Breit cho Copper là gì? Khán giả mà Breit hướng tới cho bản mod và bài đăng nhật ký thay đổi này là ai? Nhóm khán giả này khác gì so với khán giả game FPS hiện đại ngày nay?

![ảnh chụp màn hình một level Quake 1 tự thiết kế, Underdark Overbright map 1 "Space Jam" của Matthew Breit](IMG402)

### Các câu hỏi nghiên cứu chung (15 phút)

* Trong số các level bạn đã chơi ở Doom hoặc Quake, bạn thích level nào nhất, và tại sao?
* Mô tả một loại vũ khí và chiến thuật của người chơi hoạt động hiệu quả với một loại quái vật, nhưng lại kém hiệu quả với một loại quái vật khác. Tại sao?
* Chỉ ra hai loại quái vật khác nhau tạo nên sự thú vị khi chiến đấu cùng nhau trong một phòng, và hai loại quái vật có vẻ không phối hợp tốt với nhau.
* Breit lưu ý rằng *"rất ít thứ trong mã nguồn game của Quake (hay cả của Doom nữa) thay đổi theo mức \[độ khó]."* Bạn nghĩ tại sao lại như vậy?
* Cả Doom và Quake đều có một cơ chế phụ gọi là "in-fighting" (đánh lẫn nhau), nơi một con quái vật có thể vô tình tấn công một con quái vật khác, khiến chúng quay sang đánh nhau. Loại quái vật nào có vẻ phù hợp nhất để kích hoạt in-fighting?

![quái vật từ Doom 1 và Doom 2; bạn có nhận ra chúng không? nếu không, sẽ rất khó để thiết kế với chúng](IMG403)

## 2. Bố cục (Layout)

Được rồi, đến lúc làm level design rồi đấy. Nhiệm vụ của bạn là **thiết kế một** ***đấu trường một phòng*** **cho Doom hoặc Quake.** Nó phải bao gồm:

* 2-3 loại quái vật
* 1-2 loại vũ khí
* 1-2 phút gameplay

### Phác thảo một bố cục (10-20 phút)

**Phác thảo hơn 10 bản vẽ thu nhỏ** [**parti**](L482) **(ý tưởng cốt lõi của bố cục). (1-2 phút)** Định hình *ý tưởng lớn* đứng sau đấu trường của bạn. Đừng suy nghĩ quá phức tạp, cứ vẽ bất kỳ hình khối nào có thể tượng trưng cho cách level sẽ diễn ra. Bạn muốn theo đuổi kiểu chiến đấu nào? Những loại vũ khí và quái vật nào sẽ góp mặt?

**Sau đó phác thảo từ 3 phương án** [**bố cục**](L3) **trở lên cho một đấu trường một phòng. (5 phút mỗi bản)** Trong phạm vi bài tập này, đừng cố xây dựng một level to lớn công phu. Thay vào đó, hãy tập trung làm cho chỉ một căn phòng trở nên đủ thú vị.

**Tiếp theo, chọn bố cục bạn thích nhất, rồi tư duy lại nó. (5-10 phút)** Giữ cho bố cục của bạn còn linh hoạt và đừng vội chốt cứng nó quá nhanh. Hãy thực hiện ít nhất một thay đổi lớn. Chuyện gì sẽ xảy ra nếu bạn dùng một loại quái vật khác? Chuyện gì sẽ xảy ra nếu bạn thay căn phòng hình hộp bằng một căn phòng hình trụ?

Bản vẽ này nên có thêm một chút chi tiết, và bạn chắc chắn nên ghi chú nhãn dán cũng như giải thích rõ hơn về ý tưởng của mình. Nó cần trả lời những câu hỏi cơ bản sau:

* Viết ra 1 [mục tiêu trải nghiệm người chơi](L236) cho encounter này. Encounter của bạn sẽ nhấn mạnh kiểu chiến đấu hay chiến thuật nào? Điều gì sẽ khuyến khích người chơi tận dụng tối đa không gian chiến đấu?
* Có chuỗi vật phẩm dẫn đường (breadcrumb trail) nào bằng máu hoặc đạn để giúp thúc đẩy người chơi di chuyển quanh đấu trường không?
* Bạn có dùng cửa khóa hay chìa khóa nào để kiểm soát tiến trình của người chơi không?
* Ghi nhãn các yếu tố cốt lõi như điểm spawn của người chơi và kẻ địch, vật phẩm, mối nguy hiểm, v.v. và làm nổi bật một đường chính (critical path).

(TODO: bổ sung một số bản phác thảo mẫu cho encounter đấu trường một phòng)

### Thuyết trình về encounter của bạn (10 phút)

Hãy thuyết trình thiết kế của bạn cho người khác nghe, và nhờ họ dùng bảng tiêu chí bên dưới để đánh giá bài thuyết trình của bạn dựa trên (a) mục tiêu trải nghiệm, (b) các phong cách chơi được hỗ trợ, và (c) độ rõ ràng của kế hoạch. Ví dụ, họ có thể nói mục tiêu trải nghiệm của bạn khá đáng nhớ, nhưng thực sự không hỗ trợ lộ trình hay chiến lược rõ ràng nào, và vẫn còn quá nhiều câu hỏi bị bỏ ngỏ.

Trong bài thuyết trình, hãy đảm bảo bạn tường thuật những cách khác nhau mà encounter chiến đấu nhiều khả năng sẽ diễn ra, đồng thời tóm tắt ý đồ của bạn và trải nghiệm của người chơi. Chúc may mắn!

#### Bảng tiêu chí đánh giá thuyết trình encounter

| Đánh giá        | Mục tiêu trải nghiệm    | Phong cách chơi được hỗ trợ       | Độ rõ ràng của kế hoạch    |
| --------------- | ----------------------- | --------------------------------- | -------------------------- |
| :smile:         | Đáng nhớ, mạch lạc      | Nhiều chiến lược vững chắc        | Hình dung được trọn vẹn    |
| :slight\_smile: | Bình thường, dễ đoán    | Một đường lý tưởng kèm lối phụ    | Cần làm rõ thêm chi tiết   |
| :confused:      | Rối rắm, mâu thuẫn      | Không có lối đi hay chiến lược rõ | Quá nhiều câu hỏi bỏ ngỏ   |

## 3. Blockout (Khối thô)

Hãy thử hiện thực hóa kế hoạch thiết kế của bạn ngay trong chính tựa game.

### Xem lại kích thước chuẩn (metrics) (10 phút)

Trước khi bắt đầu dựng blockout, hãy đảm bảo bạn hiểu rõ các [**kích thước chuẩn (metrics)**](L25) của game. Để tiện cho bạn, chúng tôi đã tổng hợp các kích thước chuẩn cơ bản cho Doom và Quake:

* [kích thước chuẩn cơ bản cho Doom](L109)
* [kích thước chuẩn cơ bản cho Quake](L110)

### Dựng blockout cho trận đấu trường của bạn (1-4 giờ)

Giờ là lúc mở trình biên tập level (level editor) lên, và [**dựng blockout**](L4) một đấu trường một phòng đơn giản với quái vật và vũ khí.

* Nếu bạn mới làm quen với level design và dựng màn chơi, chúng tôi khuyên bạn nên bắt đầu với Doom vì trình biên tập của nó dùng giao diện 2D đơn giản hơn.
* Nếu bạn muốn dùng thứ gì đó phức tạp hơn để học, bạn có thể thử dựng hoàn toàn trong không gian 3D với Quake.

*Xem trang* [*Công cụ*](L20) *để lấy liên kết tới các tài nguyên cho Doom và Quake.*

Bạn không nhất thiết phải làm theo chính xác kế hoạch từ giai đoạn Bố cục, nhưng hãy dùng bản phác thảo đó làm kim chỉ nam chung trong lúc bạn [Dựng blockout ](L4)và [Lặp lại (Iterate)](L5). Khi bạn chơi thử (playtest), rất có thể bạn sẽ nhận ra kế hoạch của mình không vận hành như tưởng tượng, và bạn sẽ phải thay đổi kế hoạch -- và chuyện đó hoàn toàn bình thường, bản chất của level design là vậy đấy.

* Nhớ kỹ yêu cầu ban đầu và giữ cho nó nhỏ gọn, đặc biệt nếu đây là level đầu tiên trong đời bạn. Đừng làm đấu trường rộng quá \~1024 units, và đừng tốn quá vài giờ đồng hồ.
* Mục đích của giai đoạn blockout là kiểm chứng kích thước chuẩn và gameplay. Hãy dùng vật liệu dựng mẫu (prototyping textures), và đừng phí thời gian vào trang trí hay ánh sáng.

#### Mẹo thiết kế cho Doom và Quake

* Quái vật không thực sự có cơ chế tìm đường (pathfinding) đúng nghĩa, vì thế hãy giữ các khu vực tương đối thoáng để chúng có đủ không gian di chuyển loanh quanh. Các hành lang của bạn, nếu có, nên rộng từ 128+ units trở lên.
* Để giới hạn một con quái vật trong một khu vực nhất định, hãy tạo độ chênh lệch chiều cao trên sàn. Việc "xích" (leash) những con quái vật tấn công tầm xa (như Imp trong Doom, Enforcer và Ogre trong Quake) bằng cách đặt chúng lên một bục cao quá mức khiến chúng không thể bước xuống là rất hữu ích.

### Chơi thử và thu thập phản hồi (1 giờ)

Trước tiên, hãy tự mình chơi thử level. Bạn có thể tự hoàn thành level của chính mình không? Nếu ngay cả bạn cũng không qua nổi, thì rất có thể nó quá khó đối với người chơi trung bình.

Sau khi level vượt qua các đợt chơi thử cá nhân của bạn, hãy tiến hành **chơi thử với ít nhất 3 người khác nhau.**

*Để biết thông tin về cách tìm người chơi thử hoặc tổ chức một buổi chơi thử, hãy xem trang* [*Chơi thử (Playtesting)*](L5)*.*

Trong khi chạy buổi chơi thử, hãy tự hỏi mình:

* Người chơi trung bình có thể hoàn thành level của bạn mà không cần bất kỳ sự hướng dẫn hay can thiệp nào không?
* Mỗi người chơi đã chết và chơi lại bao nhiêu lần? Chết 0 lần có thể nghĩa là quá dễ, chết vài lần nghĩa là đấu trường có độ thử thách vừa phải, còn chết từ 10+ lần trở lên có thể là quá khó và phần lớn người chơi nhiều khả năng sẽ bỏ cuộc.
* Mục tiêu của chúng ta là 1-2 phút gameplay. Nếu trận đánh lúc nào cũng kết thúc trong một phút hoặc ngắn hơn, thế là quá nhanh. Nếu trận đánh thường kéo dài từ 5 phút trở lên, thế là quá lê thê.

### Lặp lại và thay đổi (1 giờ)

Toàn bộ ý nghĩa của việc chơi thử là để lặp lại và tạo ra những thay đổi dựa trên phản hồi. Nếu bạn chẳng làm gì sau một buổi thử nghiệm, thì có thể nói là bạn chẳng hề đang thiết kế. Luôn luôn có thứ gì đó để cải thiện.

**Thực hiện ít nhất một thay đổi đối với hình học (geometry) của level.** Xây lại một căn phòng, thêm một bục đứng mới, kéo dài một hành lang, đục thêm một ô cửa mới. Không có level nào là hoàn hảo cả.

**Thực hiện ít nhất một thay đổi đối với vị trí đặt quái vật hoặc vật phẩm.** Sẽ ra sao nếu bạn thử một loại quái vật khác? Nếu bạn đã thay đổi hình học của level, liệu mặt sàn / bức tường / căn phòng mới này có phù hợp với một loại quái vật mới không? Sẽ ra sao nếu bạn đưa cho người chơi một loại vũ khí khác để đối đầu với con quái vật đó?

**Thêm một bí mật (secret),** chẳng hạn như một món vũ khí hay vật phẩm ẩn. Nó có thể được giấu kín trong một góc khuất, hoặc nằm sau một cánh cửa bí mật trông y hệt bức tường. Thứ gì sẽ mang lại cảm giác thỏa mãn khi khám phá ra? Kiểu bí mật nào sẽ tạo cảm giác công bằng và ăn nhập với phần còn lại của level?

## 4. Nhìn lại

Chúc mừng, bạn vừa tự tay xây dựng một level game bắn súng góc nhìn thứ nhất cổ điển! Bạn đã tiếp bước truyền thống của vô số level designer và modder đi trước mình.

#### Ma trận nhìn lại

Hãy dành chút thời gian suy ngẫm về trải nghiệm của bạn. Bạn thích những phần nào trong quy trình thiết kế? Điều đó sẽ ảnh hưởng thế nào tới quy trình sáng tạo của bạn trong tương lai?

| Cảm nhận        | Nghiên cứu                                             | Bố cục + Thuyết trình                         | Blockout                                          | Chơi thử                                     |
| --------------- | ------------------------------------------------------ | --------------------------------------------- | ------------------------------------------------- | -------------------------------------------- |
| :smile:         | Nghiên cứu rất hữu ích và sát thực tế.                 | Tôi thích thảo luận về các kế hoạch.          | Tôi mê việc dựng không gian và đi lại trong đó.   | Tôi thích xem người khác chơi tác phẩm mình. |
| :slight\_smile: | Nghiên cứu cũng tạm ổn, tôi hiểu ý nghĩa của nó.       | Giao tiếp trao đổi cũng có ích.               | Dựng không gian cũng ổn, nhưng khá nhiều việc.    | Chơi thử một chút thì có ích. Một chút thôi. |
| :confused:      | Tôi không thích nghiên cứu và nó chẳng có mục đích gì. | Tôi thà không chia sẻ kế hoạch với ai cả.     | Dựng màn chơi thật nhàm chán và tốn thời gian.    | Chơi thử khiến tôi lo âu và sợ hãi.          |

## Tiếp theo là gì?

* Lặp lại dự án này, làm thêm một level Doom hoặc Quake nữa.
* Thử sức với một vài [dự án](L12) khác.
* Đọc về [Lịch sử thiết kế encounter](L376).

<<<PAGE learning/projects/unfinished-wip-pages.md>>>
# (Các trang đang hoàn thiện - WIP)

- [Chiến đấu hiện đại](L483): bài tập thiết kế cho tựa game bắn súng hành động thương mại hiện đại
- [Hành động lén lút hiện đại](L484): bài tập thiết kế cho tựa game hành động lén lút hiện đại có vật che chắn (cover) và chiến đấu
- [Bài tập: Ánh sáng trực tiếp](L485)
- [Bài tập: Bảng trắng 2D](L486)
- [Portfolio Level Design](L487)
- [Bài kiểm tra thiết kế: Chuyển thể](L488)
- [Bài tập: Bố cục (Layout)](L489)
- [Bài tập: Chiều dọc (Verticality)](L490)
