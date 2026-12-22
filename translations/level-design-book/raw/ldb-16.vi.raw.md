=== FILE ldb-16 ===
<<<PAGE process/layout/criticalpath.md>>>
# Đường chính (Critical path)

con đường tối thiểu / chính của người chơi để hoàn thành một level (màn chơi) chơi đơn

**Đường chính** (hay **đường vàng (golden path)**) là con đường / trình tự chính có chủ đích dành cho người chơi để hoàn thành level và đi tiếp. 

* thường dành cho các level chơi đơn có tiến trình kịch bản hóa (scripted), không dùng cho nhiều người chơi
* làm nổi bật những phần quan trọng nhất ("cốt yếu") của level.
* đại diện cho một *dòng chảy (flow) lý tưởng của người chơi* bỏ qua các khu vực phụ tùy chọn

Điểm cuối cùng đó rất quan trọng. Một đường chính đại diện cho các mục tiêu và yêu cầu thiết kế *lý tưởng* của bạn, nhưng nó không phải thực tế. Phần lớn người chơi sẽ đi lang thang, khám phá, nán lại, hoặc đơn giản là bị rối đường.

## Cách lập kế hoạch đường chính

Trong một bản vẽ bố cục (layout), việc đánh dấu đường chính giúp các designer và cộng sự khác hiểu được [nhịp độ (pacing)](L24) của level. Điều gì xảy ra và ở đâu?

1. Vẽ một [bố cục](L3) ban đầu.
2. Đánh dấu và ghi nhãn nơi người chơi bắt đầu và lối thoát ra.
3. Đánh dấu, ghi nhãn và đánh số mọi [nhịp diễn biến (beat)](L169) chính.
4. Nếu không làm bản vẽ trở nên quá rối rắm, hãy vẽ lộ trình của người chơi bằng các mũi tên.

     *Để tìm hiểu thêm về cách vẽ mặt bằng, hãy xem* [*Bố cục*](L3)*.*

![ví dụ bố cục level có đánh dấu đường chính và các nhịp gameplay được đánh số](IMG139)

## Đường chính như một công cụ quản lý phạm vi

Trong ngành kỹ thuật, các nhà quản lý dự án sử dụng [phương pháp đường găng (critical path method - CPM)](L170) để tìm ra đầu việc nào phải diễn ra trước và tại sao. Việc lập sơ đồ đường găng giúp họ hiểu logic và dòng chảy của dự án.

Chúng tôi có thể sử dụng đường chính cho level design theo cách tương tự, nhằm hỗ trợ quản lý [phạm vi (scope)](L36) dự án.

* Mỗi phần của level quan trọng đến mức nào? 
* Nếu một thứ gì đó không nằm trên đường chính, thì chỉ một số người chơi mới thấy nó. Vậy nó có đáng để làm không?

![khu vực gạch chéo màu vàng có thể bị loại bỏ mà không ảnh hưởng đến đường chính ](IMG140)

Đường chính giúp chúng ta hình dung một bố cục "tối thiểu khả dụng" trông như thế nào. 

Ví dụ, trong bản vẽ bố cục ở trên, khu vực gạch chéo màu vàng không nằm trên đường chính. Vậy nó có còn đáng làm không? Nếu chúng ta cắt bỏ khu vực này, chúng ta sẽ bớt đi khối lượng công việc.

Có thể level vẫn còn quá lớn và quá nhiều việc. Có thể chúng ta cần xóa thêm nữa. 

Điều gì sẽ xảy ra nếu chúng ta xóa sạch mọi khu vực phụ? Liệu nó có còn đáp ứng được các mục tiêu thiết kế trải nghiệm của chúng ta không? Biết đâu chúng ta cần thiết kế lại toàn bộ đường chính...

![điều gì sẽ xảy ra nếu ta cắt bỏ TẤT CẢ các khu vực "không cần thiết"? giờ thì đỡ tốn công dựng hơn nhưng liệu nó có còn đáp ứng mục tiêu trải nghiệm của ta không?](IMG141)

## Chống lại đường chính?

Thiết kế xoay quanh một đường chính tiềm ẩn nguy cơ khiến cách tư duy về không gian trở nên giản lược quá mức. 

Đường chính công cụ hóa thế giới game thành các tài nguyên, cổng chặn và mục tiêu, một danh sách các hoạt động mà level designer áp đặt lên người chơi. Liệu game và các level có thể là thứ gì đó nhiều hơn là "nội dung" để người dùng tiêu thụ không? Nếu dự án của bạn đòi hỏi mức độ tả thực, tính hợp lý hoặc cảm giác về chốn nơi ở mức cao thì sao? Xây dựng xoay quanh một đường chính thường tạo ra một không gian đậm mùi "điện tử quá mức". 

Thay vào đó, một số designer thích lắp ghép đường chính *sau khi* đã hoàn chỉnh [bố cục](L3) và [blockout (khối thô)](L4), để luồn lách theo hình khối level có sẵn. Martin Hollis, nhà sản xuất của Goldeneye 007 (1997) trên hệ máy Nintendo 64 giải thích quy trình level design của họ:

> *"Những người tạo level, hay các kiến trúc sư, đã làm việc mà không có nhiều level design cho lắm, ý tôi là họ thường chẳng nghĩ đến điểm bắt đầu hay lối thoát của người chơi. Chắc chắn họ cũng không nghĩ đến vị trí kẻ địch hay vị trí vật thể. Công việc của họ chỉ đơn giản là tạo ra một không gian thú vị. Sau khi các level được dựng xong, Dave hoặc đôi khi là Duncan sẽ phải đối mặt với việc lấp đầy chúng bằng các mục tiêu, kẻ địch và đủ thứ khác. Lợi ích của cách làm cẩu thả thiếu kế hoạch này là nhiều level trong game mang lại cảm giác chân thực và phi tuyến tính. Có những căn phòng chẳng liên quan trực tiếp gì đến level. Có nhiều tuyến đường cắt ngang level. Thẳng thắn mà nói, đây là một cách tiếp cận phản thiết kế game. Nó kém hiệu quả vì phần lớn level là không cần thiết cho gameplay. Nhưng nó góp phần mang lại cảm giác tự do lớn hơn, và cả tính chân thực nữa. Và ngược lại, chính cảm giác tự do và chân thực này đã đóng góp vô cùng to lớn vào thành công của tựa game.”*\
> \
> \-- Martin Hollis, nhà sản xuất của Goldeneye 007 (N64) được trích dẫn trong ["Anti-Design / Backwards Game Design in Goldeneye 007" của Chris DeLeon](L171)

![hình khối level của màn "Surface" trong Goldeneye 007 (1997) do Chris DeLeon chụp lại https://imgur.com/a/MY59R](IMG142)

## Ví dụ về đường chính: Deathloop (2021)

Trong sơ đồ bên dưới của level "Complex" trong tựa game RPG góc nhìn thứ nhất Deathloop (2021), level designer Sylvain Menguy làm nổi bật các đường chính cho một map chơi đơn phi tuyến tính. Họ ghi chép lại một cấu hình buổi chiều và một cấu hình buổi tối, kèm theo các tuyến đường khả dĩ của người chơi dẫn đến trùm khu vực.

> *Trò chơi có 4 map chính, có thể chơi vào 4 khung giờ trong ngày (sáng, trưa, chiều và tối), nơi người chơi có thể tự do khám phá level, tham gia giao chiến, phát hiện câu đố, hoặc thậm chí giải "câu đố án mạng" vốn là khung sườn cho cuộc phiêu lưu chính của trò chơi...*

Sơ đồ bố cục ước lượng này lược bỏ các chi tiết không cần thiết để ưu tiên bức tranh tổng thể, và điều đó rất hữu ích cho việc truyền đạt [nhịp độ](L24). Hãy để ý cách những mũi tên màu trắng bên dưới không khớp chính xác với địa hình của map, nhưng vẫn truyền tải được rất nhiều thông tin về các tuyến đường có chủ đích. Dù người chơi bắt đầu với 3 làn đường, những làn này luôn hội tụ về hai lối vào đấu trường trùm ở phía bên kia map.

![sơ đồ dòng chảy bố cục của map "Complex" trong Deathloop (2021) do Sylvain Menguy thực hiện, qua SylvainMenguy.com](IMG143)

> *Map được làm ngay từ đầu để hỗ trợ gameplay nhiều người chơi, với một người chơi khác xâm nhập vào buổi chiều hoặc buổi tối. Do đó, cách đọc hiểu bố cục giữa 2 khung giờ này là khác nhau, và các encounter (trận chạm trán) với nhân vật phản diện Julianna — kẻ đến săn đuổi Colt và khiến đời anh ta khốn đốn hơn — cũng khác nhau.*
>
> *Bố cục dùng chung giữa các khung giờ này luôn cung cấp nhiều phương án di chuyển; ngõ cụt và những hành lang dài mà bạn không thể thoát ra đều bị cấm, nhằm tạo ra trải nghiệm mượt mà hơn và cho phép bạn nhanh chóng xoay chuyển (rotate) giữa các khu vực..."*
>
>  [- Sylvain Menguy](L172)

"Xoay chuyển" ("rotating") là khi người chơi phải chuyển hướng tập trung ("rotate") sang một khu vực khác của map, thường thấy trong các game bắn súng nhiều người chơi theo đội như Counter-Strike: Global Offensive. Thật thú vị khi Menguy áp dụng tư duy level design nhiều người chơi vào một level chơi đơn.

     *Để tìm hiểu thêm về xoay chuyển trong thiết kế nhiều người chơi, hãy xem* [*Cân bằng map*](L6)*.*

## Tóm tắt lại\...

**Đường chính** là lộ trình lý tưởng để người chơi tiến triển qua một level chơi đơn.

Nó chủ yếu là một công cụ lập kế hoạch và quản lý phạm vi. Nó giúp truyền đạt [nhịp độ](L24) ngay trong một bản vẽ [bố cục](L3). Và nếu bạn cần thu hẹp phạm vi dự án, nó có thể giúp bạn quyết định nên cắt bỏ phần nào của level.

Tuy nhiên, việc ưu tiên đường chính có thể dẫn đến những không gian có cảm giác nhân tạo hơn. Một số level designer thiết kế không gian trước, rồi mới tìm ra đường chính sau.

## Tiếp theo là gì?

* Đọc thêm về [bố cục](L3) và [dòng chảy](L10).
* [Lưu thông (circulation)](L151) cũng rất đáng để suy ngẫm thêm.

<<<PAGE process/layout/parti.md>>>
# Parti

ý tưởng / khái niệm cốt lõi của một bố cục (layout)

Trong kiến trúc, **parti (ý tưởng cốt lõi của bố cục)** là ý tưởng / khái niệm trung tâm của một công trình. Bạn có thể cô đọng tòa nhà xuống còn những khía cạnh cấu trúc quan trọng nhất trong 1 câu không?

Tương tự, level design hưởng lợi rất nhiều từ việc xác định một ý tưởng cốt lõi làm điểm tựa cho phần còn lại của thiết kế. Nếu bạn có thể trình bày ý tưởng level (màn chơi) của mình bằng một tuyên ngôn hoặc bản phác thảo parti rõ ràng, các cộng sự của bạn (hoặc thậm chí cả người chơi) sẽ hiểu rõ dụng ý của bạn hơn.

### Parti trong kiến trúc

![mặt bằng, mặt cắt và ảnh chụp Price Tower, do Frank Lloyd Wright thiết kế (ảnh từ https://es.wikiarquitectura.com/edificio/torre-price/)](IMG144)

Price Tower, "Cái Cây Thoát Khỏi Khu Rừng Chật Chội"

mặt cắt: lõi "thân cây" trung tâm (thang máy) "vươn cành" ra cho từng tầng

mặt bằng: một hình vuông có hình chữ thập ở giữa

<<<PAGE process/layout/typology.md>>>
# Kiểu bố cục (Typology)

Các mẫu bố cục (layout) trừu tượng cho level design, kèm ví dụ cụ thể

## Kiểu bố cục là gì?

**Kiểu bố cục** là một mẫu thiết kế bố cục, một hệ thống phân loại giúp chúng ta tư duy về các bố cục. Nó *trừu tượng hóa* bố cục -- tức là đơn giản hóa và khái quát hóa cấu trúc.

{% hint style="info" %}
**Tại sao lại gọi là "typology" thay vì "type"?** Không phải chỉ vì giới học thuật thích làm màu đâu. Việc thêm hậu tố "-ology" nhắc chúng ta nhớ rằng đây là một lĩnh vực nghiên cứu rộng lớn, một hệ thống các ý tưởng kết nối với những ý tưởng khác. "Type" (loại) thì quá chung chung.
{% endhint %}

![biểu đồ kiến trúc "formal typologies of dense residential architectures" (các kiểu bố cục hình khối của kiến trúc nhà ở mật độ cao), của Maja Baldea (qua blog Density Architecture)](IMG145)

Trong biểu đồ kiến trúc đời thực ở trên, Maja Baldea suy nghĩ về những cách khác nhau để tổ chức các tòa nhà chung cư. Bà *trừu tượng hóa* (đơn giản hóa, khái quát hóa) những tòa nhà này thành các khối không cửa sổ vì bà không quan tâm đến những chi tiết nhỏ nhặt, mà đang suy nghĩ về hình dáng tổng thể, [khối (massing)](L13) và [bố cục tạo hình (composition)](L26), để **phân loại các kiểu** nhà ở khác nhau.

Kiểu bố cục hữu ích cho việc:

* phân loại các kiểu level design khác nhau
* suy luận về [cân bằng](L6) map và thiết kế [encounter (trận chạm trán)](L7)
* các dự án dạng thế giới mở / battle royale, vì sự đa dạng về kiểu bố cục thường sẽ dẫn đến sự đa dạng về nội dung game
* tạo ngôn ngữ thiết kế chung, hỗ trợ cộng tác và làm việc nhóm

## Các thành phần

Ngoài tường, sàn và trần nhà, còn có một số *thành phần gameplay* phổ biến thường gặp trong hầu hết các level (màn chơi):

* [**Vật che chắn (Cover)**](L104). Vật che chắn nửa người so với vật che chắn toàn thân, vật che chắn cứng so với vật che chắn mềm.
* [**Cổng chặn (Gates)**](L173). Cổng cứng so với cổng mềm, khóa và chìa, chặn tiến so với chặn lùi.

## Kiểu bố cục phòng

**Kiểu bố cục phòng (Room typologies)** là các mẫu khái quát hóa cho một khu vực / "mảng" đơn lẻ của level. 

{% hint style="info" %}
Chúng tôi dùng "phòng" như một thuật ngữ chung cho "không gian". Một căn phòng có thể là một khu vườn, hang động, v.v. Cách gọi này có từ thời các engine game thập niên 90, khi những không gian ngoài trời thực chất là các căn phòng có trần là bầu trời.
{% endhint %}

### Hành lang (Corridor)

![](IMG146)

Tiến trình tuyến tính đi thẳng xuyên qua không gian, giống như hành lang, dòng sông hay hẻm núi. Bất cứ thứ gì có quỹ đạo một chiều đi qua một chuỗi không gian có thể đoán trước đều có thể coi là hành lang.

* Mức độ chủ động sáng tác, kiểm soát và chắc chắn cao. Bạn biết rõ người chơi bắt buộc phải đi đâu và khả năng cao họ sẽ tốn bao nhiêu thời gian.
* Để đẩy nhanh tốc độ, hãy thêm dốc đi xuống, điểm nhảy xuống một chiều và ánh sáng rực rỡ
* Để làm chậm lại, hãy thêm các khu vực phụ, hốc tường và ánh sáng loang lổ

#### Ví dụ về hành lang: ngôi nhà trong P.T

Tựa game kinh dị góc nhìn thứ nhất P.T. (2014) bắt người chơi đi dọc cùng những hành lang hết lần này đến lần khác, với cơ chế lặp dịch chuyển người chơi quay lại điểm xuất phát ngay khi họ mở cánh cửa ở cuối đường. Đây là cách sử dụng hành lang đầy uy lực, và game chắc chắn sẽ giảm sức mạnh nếu có một bố cục mở hơn.

![Mặt bằng và đường chính (critical path) của P.T. (2014) do Kojima Productions phát triển; để hoàn thành game, người chơi phải giải các câu đố ẩn và đi vòng qua cùng một dãy hành lang ít nhất 12 lần](IMG147)

Hãy chú ý đến khả năng kiểm soát tầm nhìn (sightline) mạnh mẽ, buộc người chơi phải nhìn chằm chằm qua một ô cửa sổ ở góc tường, hoặc rẽ vào phòng tắm để để ý chiếc gương và bồn rửa mặt. Những mô-típ kinh dị và các hốc tường đầy điềm gở khiến người chơi chùn bước không dám di chuyển quá nhanh, trong khi tính tuyến tính và sự quen thuộc tích tụ thành cảm giác bất an, kinh hãi và diệt vong. Tất cả những gì chúng ta có thể làm là đi sâu hơn nữa, và không có lối thoát. 

### Đường ngoặt chữ U / Kẹp tóc (Switchback / Hairpin)

Một hành lang cụt nhưng có lối ra dễ thấy khi bạn quay ngược lại.

* Tương tự hành lang, mang lại khả năng kiểm soát và tính chủ đích cao
* Việc che khuất lối ra khuyến khích người chơi khám phá ngõ cụt trước
* Tạo cảm giác bối rối thoáng qua, cùng cảm giác khám phá và định hướng (wayfinding) nhẹ nhàng

Ví dụ về đường ngoặt chữ U: hang động trong Dear Esther

### Vòng quay trung tâm / Đấu trường lòng chảo (Ring Around The Rosie / Combat Bowl)

Một khu vực mở nhỏ có [vật che chắn](L104) ở giữa, thường là vật che chắn toàn thân như trụ hoặc cột, tạo ra một dòng chảy (flow) xoay vòng. Đặc biệt phổ biến trong các game chiến đấu nhịp độ nhanh, nơi người chơi có thể "nhảy múa" / di chuyển vòng tròn vừa bắn (circle-strafe) quanh vật che chắn trung tâm trong khi chặn các đòn tấn công của kẻ địch.

* Thêm một điểm nhảy xuống một chiều để ép một dòng chảy cụ thể, và/hoặc đưa thêm yếu tố chiều dọc (verticality)

### Đấu trường / Điểm nhấn địa điểm (Arena / Point of Interest - POI)

![](IMG148)

**Đấu trường (arena)** là một khu vực mở có nhiều làn [lưu thông (circulation)](L151) và một ít [vật che chắn](L104) ở giữa.

* các designer game thế giới mở và battle royale dùng **điểm nhấn địa điểm (points of interest - POI)**, là những đấu trường lớn lấy một cột mốc (landmark) cỡ lớn làm điểm neo với nhiều lối vào và lối ra
* trong game chơi đơn, đấu trường thường cần [cổng chặn](L173); chặn người chơi rời khỏi đấu trường quá sớm, nhưng đồng thời cũng chặn lối vào để ngăn người chơi dụ toàn bộ kẻ địch vào một điểm thắt (chokepoint)

#### Ví dụ: Dead Simple trong Doom 2

(TODO: vẽ mặt bằng và đường chính của Dead Simple)

## Kiểu bố cục level

**Kiểu bố cục level (Level typologies)** là các mẫu bố cục khái quát hóa cho nhiều phòng / toàn bộ level.

### Trung tâm tỏa nhánh (Hub-and-spoke)

Một mẫu đa khu vực lớn hơn gồm một khu vực trung tâm (hub) và nhiều khu vực / lối đi nhỏ hơn tỏa ra từ đó (spokes). Để khám phá các nhánh khác nhau, người chơi phải quay trở lại trung tâm.

* Tạo bản sắc thống nhất cho các nhánh khác nhau, truyền đạt tính logic cho cấu trúc

* Tốn rất nhiều công sức để cập nhật khu vực trung tâm sau mỗi lần ghé lại, nếu không sẽ tạo cảm giác như phải đi ngược đường nhàm chán

* Có thể là một công cụ điều tiết nhịp độ (pacing) hữu ích, quay trở lại trung tâm có thể mang lại cảm giác như một phần thưởng thư giãn

* Các trung tâm có cổng chặn khóa phần lớn các nhánh lúc ban đầu, rồi người chơi dần dần mở khóa các đường tắt

*

#### Ví dụ: Medical Pavilion trong BioShock 1

BioShock 1 sở hữu nhiều bố cục trung tâm tỏa nhánh. Trong chương 1 Medical Pavilion mở đầu

### Vòng quay về (Loopback)

(TODO: sơ đồ)

Một tiến trình tuyến tính uốn vòng quay ngược về chính nó, phổ biến nhất trong các hầm ngục thế giới mở.

* Tương tự Hành lang: mức độ kiểm soát và chắc chắn cao, giảm sự do dự của người chơi
* Giúp một khu vực có cảm giác phi tuyến tính về mặt cấu trúc và hợp lý, ngay cả khi tiến trình ban đầu là tuyến tính
* Những vòng quay về tinh tế cho cảm giác như khép kín một mạch đường tự nhiên và tất yếu
* Những vòng quay về quá tiện lợi dễ tạo cảm giác như mấy lối tắt gượng ép đang cầu xin lòng biết ơn của người chơi, và do đó trở nên giả tạo hoặc thiếu thuyết phục

#### Ví dụ: (một hầm ngục nào đó) trong Skyrim

(ví dụ: bố cục và ảnh chụp màn hình trong Skyrim)

Tựa game RPG giả tưởng thế giới mở Skyrim có rất nhiều hầm ngục buộc người chơi phải quay trở ra thế giới bên ngoài sau khi hoàn thành hầm ngục. Tuy nhiên, việc đi ngược đường thường tạo cảm giác đơn điệu hoặc máy móc sau khi một khu vực đã được dọn sạch... (TODO: viết tiếp)

### Điểm thắt phân nhánh / chuỗi ngọc trai (Branching chokepoints / string of pearls)

### Đi xuyên qua (Pass-through)

### Hang thời gian (Time cave)

## Kiểu bố cục nhiều người chơi

Các bố cục nhiều người chơi có xu hướng phi tuyến tính hơn, vòng vèo hơn và hai chiều hơn, nhấn mạnh giá trị chơi lại cao với những khu vực có thể tái sử dụng. Nhiều tựa game theo đội có căn cứ / phòng spawn nơi người chơi có thể vào trận an toàn, cũng như các điểm chiếm đóng để các đội tấn công và phòng thủ.

### Căn cứ / phòng spawn (Base / spawn room)

### Vùng đất chết (No man's land)

### Ổ bắn tỉa / hẻm bắn tỉa (Sniper nest / sniper alley)

### Hình số 8 (Figure 8)

phổ biến nhất trong các map CTF cổ điển, Blood Gulch, v.v.

### Đường nối / Trục xoay (Connector / Pivot)

Trong các game nhiều người chơi theo đội có căn cứ và các tuyến đường hướng tới điểm chiếm đóng

Ví dụ: CS:GO

### Ba làn (Three lane)

Ví dụ: League of Legends, DOTA, Call of Duty: Modern Warfare... cũng phổ biến trong CS:GO (1 làn cho mỗi khu đặt bom và làn nối ở giữa)

## Chống lại kiểu bố cục?

Một khi bạn phân loại thứ gì đó, bạn có nguy cơ tự nhốt mình trong giới hạn của chính những phân loại đó. Đôi khi sẽ hữu ích hơn nếu lờ đi các kiểu bố cục và từ chối việc phân loại.

## Tóm tắt lại\...

**Kiểu bố cục** là một cách phân loại các nhóm bố cục level khác nhau. Những từ ngữ và nhãn gọi này giúp chúng ta trao đổi và tư duy về bố cục.

**Kiểu bố cục phòng** là các mẫu thiết kế cho từng khu vực đơn lẻ, như hành lang, đường ngoặt chữ U, vòng quay trung tâm / đấu trường lòng chảo và đấu trường / POI.

**Kiểu bố cục level** là các mẫu sắp xếp nhiều phòng theo trình tự, như vòng quay về, đi xuyên qua, nhánh và nút thắt (branch and bottleneck), trung tâm tỏa nhánh và hang thời gian.

## Tài liệu đọc thêm / nguồn tham khảo

*  ["A Pattern Language"](L174) (1977) của kiến trúc sư Christopher Alexander và cộng sự là cuốn cẩm nang kiểu bố cục kinh điển của kiến trúc và quy hoạch đô thị hiện đại ngày nay, tiên phong cho phong trào Tân Đô thị (New Urbanism).
* ["On the ‘Three Typologies’"](L175) (2017) của kiến trúc sư Luke Jones là một bài tiểu luận tuyệt vời về việc các kiến trúc sư vẫn chưa hoàn toàn chắc chắn về cách phân loại kiến trúc.

<<<PAGE process/layout/typology/gates.md>>>
# Cổng chặn (Gates)

Trong level design, **cổng chặn (gate)** là bất cứ thứ gì ngăn cản [dòng chảy (flow)](L10) của người chơi, thường nằm dọc theo một [đường chính (critical path)](L58). 

Chặn cổng (gating) là một khái niệm trừu tượng, nó không nhất thiết phải là một cái cổng hay cánh cửa theo nghĩa đen. Nó có thể là một kết giới phép thuật, một NPC đứng chắn cửa cho đến khi bạn hoàn thành nhiệm vụ của họ, hoặc một trận lở đá rơi xuống phía sau người chơi. Bất cứ thứ gì ngăn cản sự di chuyển của người chơi đều đang đóng vai trò như một cổng chặn.

Gating cũng là một động từ: *"chúng tôi phải chặn (gate) người chơi bên trong đấu trường cho đến khi họ hoàn thành trận đánh trùm..."*

## Các loại cổng chặn

### Mức độ nghiêm ngặt

* **Cổng cứng (Hard gate):** người chơi luôn phải hoàn thành encounter (trận chạm trán) mà không có đường tắt *(ví dụ: chờ hết đồng hồ đếm ngược, tiêu diệt toàn bộ kẻ địch, nhặt chìa khóa từ con trùm đã bị hạ)*
* **Cổng mềm (Soft gate):** có khả năng thoát ra sớm, nhưng thường vẫn phải hoàn thành encounter *(ví dụ: cơ chế mở lối ra yêu cầu đứng ở vị trí dễ bị tổn thương, nên hầu hết người chơi sẽ dọn sạch đấu trường trước)*
* **Lối ra ẩn (Hidden exit):** người chơi phải khám phá đấu trường để tìm lối ra *(ví dụ: một lối ra giấu trong góc mà hầu hết người chơi sẽ không để ý cho đến khi dọn xong đấu trường)*

### Chiều hướng

* **Cổng chặn tiến (Forward gate):** tiến trình đi tiếp của người chơi bị chặn lại.
* **Cổng chặn lùi / lối vào một chiều (Backward gate / one-way entrance)**: người chơi không thể quay ngược lại.

## Cổng khóa và chìa

**Cổng khóa và chìa (lock and key gate)** là một cổng cứng ngăn không cho người chơi đi qua cho đến khi họ tìm thấy "chìa khóa" ở đâu đó trong level (màn chơi). Chiếc chìa khóa này mang tính trừu tượng -- nó có thể là một vật phẩm chìa khóa đúng nghĩa mà người chơi nhặt lên, hoặc cũng có thể là một nút bấm.

Một vài kinh nghiệm hay khi triển khai cơ chế khóa và chìa:

* **Cho thấy ổ khóa trước khi thấy chìa khóa.** Khi người chơi cuối cùng cũng tìm được chìa khóa, họ có thể nhớ lại cánh cửa bị khóa mình gặp trước đó. Nếu bạn làm ngược lại, cảm giác sẽ ít giống như người chơi tự giải quyết một vấn đề, mà giống như họ vô tình đụng phải ổ khóa khi đã cầm sẵn chìa.
* **Nhắc người chơi nhớ về ổ khóa khi họ lấy được chìa khóa.** Có thể chiếc chìa khóa nằm trên một ban công nhìn xuống ổ khóa, hoặc nút bấm được đặt thẳng hàng với một cửa sổ hướng về phía ổ khóa. Các dự án không theo hướng tả thực có thể lập trình (script) một đoạn phim cắt cảnh ngắn chiếu cảnh mở khóa.
* **Nếu ổ khóa cần nhiều chìa, thiết kế trực quan của ổ khóa nên gợi ý số lượng chìa.** Ví dụ, một cánh cửa khóa cần ba chiếc chìa thì nên có ba lỗ khóa.

## Đường tắt

**Đường tắt (shortcut)** là một cổng cứng mà người chơi có thể mở khóa từ phía bên kia, cho phép quay ngược đường dễ dàng hơn và/hoặc tạo dòng chảy tốt hơn giữa các khu vực. Các game khám phá thường có cửa mở một chiều, thang có thể thả xuống để leo, hoặc thang máy được bật lên.

<<<PAGE process/blockout.md>>>
# Blockout (Khối thô)

Cách xây dựng phiên bản 3D cơ bản của level (màn chơi) với khối (massing), kích thước chuẩn (metrics), định hướng (wayfinding) và chơi thử (playtest).
