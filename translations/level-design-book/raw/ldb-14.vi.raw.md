=== FILE ldb-14 ===
<<<PAGE process/layout.md (tiếp)>>>
## Phản đối việc vẽ bố cục?

Dù bản vẽ bố cục (layout) có vẻ sống còn với level design, rất nhiều level designer không hề vẽ bố cục mà thường nhảy thẳng từ giai đoạn tiền sản xuất sang blockout (khối thô). Dưới đây là một vài lập luận phản đối việc vẽ bố cục:

* Bạn không thể chơi thử (playtest) một bản vẽ bố cục.
* Bản vẽ là loại tài liệu trực quan rất nhanh trở nên lỗi thời và không còn sát thực tế.
* Kiến trúc sư ngoài đời thực vẽ mặt bằng vì họ bắt buộc phải làm vậy; chúng ta không nên bắt chước họ một cách máy móc.
* Di chuyển trong game 3D dựa nhiều vào trực giác hơn là tính toán.

Với tựa game platformer 3D có tầm ảnh hưởng lớn Super Mario 64 (1996), đội ngũ của Miyamoto chỉ vẽ rất ít phác thảo concept art / bố cục để lên kế hoạch cho những điểm nhấn chính về nhịp độ (pacing):

> #### *... Khi tạo các map level (màn chơi), các ông có vẽ trước mô hình hay bản thiết kế chi tiết không?*
>
> ***Miyamoto:** Thật ra là không, hoàn toàn không. Chỉ có vài bản phác thảo concept art và mấy ghi chú/nhắc việc ngắn gọn thôi. Ví dụ, tôi sẽ nói chuyện với đạo diễn màn chơi Yoichi Yamada về ý tưởng cho một level, rồi cậu ấy sẽ phác họa nhanh vài nét. Yamada không phải họa sĩ, nên cậu ấy vẽ mấy thứ kỳ quặc lắm. (cười) Sau đó chúng tôi xem lại mấy bức vẽ đó rồi bàn thêm ("ồ, chỗ này nên có một người tuyết!"), và những yếu tố chính đó của level sẽ được ghi lại. Yamada và các level designer khác sau đó cứ dựa theo các ghi chú ấy trong lúc thiết kế level bằng công cụ phát triển phần mềm của chúng tôi.*
>
> \-- phỏng vấn từ cuốn Super Mario 64 Strategy Guide (qua [shmuplations.com](L149))

![bản scan một trang đôi tạp chí chụp mô hình đất sét diorama của level ["Bob-omb Battlefield"](L148) trong Super Mario 64; trông nó có vẻ được lên kế hoạch sẵn không? Bởi vì thật ra là không đâu!... trích từ "Super Mario 64 Complete Clear Guide Book" (qua [shmuplations.com](L149))](IMG107)

{% hint style="info" %}

#### Phản bác lại quan điểm phản đối vẽ bố cục?

Bạn cũng có thể lập luận rằng phương pháp của Miyamoto ít phù hợp hơn với các thể loại, tình huống hoặc đội ngũ khác. Họ là một tá nhà phát triển kỳ cựu, chuyên nghiệp, hiểu rõ và tin tưởng lẫn nhau — dĩ nhiên họ có thể ứng biến tạo ra những level chơi đơn nhỏ, low poly mà chẳng cần lên kế hoạch gì.
{% endhint %}


<<<PAGE process/layout.md (tiếp)>>>
## Tóm lại\...

Một **bản vẽ bố cục** (hay gọi tắt là "bố cục") là kế hoạch trực quan ban đầu về cấu trúc level và các điểm nhấn nhịp độ chính. Bạn nên lường trước rằng level cuối cùng sẽ khác xa đáng kể so với bản vẽ này.

1. Bắt đầu với một [**kế hoạch tiền sản xuất**](L23) cơ bản, xác định các [mục tiêu trải nghiệm](L150) và [nhịp độ](L24) mong muốn.
2. Phác thảo và ghi chú các [**parti** (ý tưởng cốt lõi của bố cục)](L152)**,** những bản vẽ thu nhỏ đơn giản thể hiện các hình khối cốt lõi.
3. Sắp xếp không gian bằng **sơ đồ bong bóng (bubble diagram)**, những bản phác thảo nhấn mạnh tỷ lệ tổng thể và mối quan hệ giữa các khu vực.
4. Vẽ một **mặt bằng (floor plan)**, tức bản vẽ nhìn từ trên xuống có tường và sàn**.**
   * Bắt đầu từ các hình khối lớn, đơn giản, bỏ qua chi tiết. Dùng nhiều độ dày nét khác nhau và tô bóng các khu vực sàn.
   * Với các phòng nhiều tầng, hãy vẽ góc nhìn đẳng cự (isometric), chú ý đến các mặt phẳng sàn.
   * Với các phòng phân cảnh đặc biệt (set piece) quan trọng hoặc phức tạp, có thể phác thảo góc nhìn phối cảnh (perspective) và chú thích rõ ràng.
5. **Ghi chú đè lên bản vẽ (markup)** về dòng chảy (flow) của người chơi và các lưu ý gameplay. Giúp người khác hình dung được trải nghiệm, nhất là khi bạn đang làm việc nhóm.
   * Đặt tên và dán nhãn cho từng khu vực. Hãy xem mỗi mảng của level như một parti riêng của chính nó.

Nói vậy nhưng **rất nhiều level designer không hề vẽ bố cục**. Hãy thử làm xem, và tiếp tục dùng nếu nó giúp bạn tư duy hoặc giúp cả nhóm giao tiếp tốt hơn. Tuy nhiên, đừng cảm thấy bị ép buộc.


<<<PAGE process/layout.md (tiếp)>>>
## Giờ làm gì tiếp?

* Đọc thêm về các [**khái niệm thiết kế bố cục**](L157) quan trọng.
* Chuyển sang giai đoạn [**Blockout**](L4).

### Đọc thêm về bố cục

* ["Warowl and FMPone - Mapping for Fun"](L158) của 3kliksphilip

<<<PAGE process/layout/flow.md>>>
# Dòng chảy (Flow)

Cảm giác khi di chuyển xuyên suốt một level (màn chơi)

Trong level design, **dòng chảy (flow)** là cảm giác chung khi di chuyển dọc theo các con đường khác nhau / giữa các phần khác nhau của một level.

Con đường đó đơn giản hay phức tạp? Thẳng tắp hay quanh co? Chậm rãi hay nhanh chóng? Tất cả những yếu tố này đều ảnh hưởng đến cách người chơi di chuyển trong không gian. Nói ngắn gọn, thiết kế dòng chảy chính là **thiết kế sự di chuyển.**

Bạn nên bắt đầu thiết kế dòng chảy ngay từ lúc lên kế hoạch [bố cục (layout)](L3) ban đầu, nhưng bạn sẽ không thể kiểm chứng cảm giác thực sự của nó cho tới khi [blockout (khối thô)](L4) và [chơi thử (playtest)](L5).

{% hint style="info" %}
*Đừng nhầm lẫn dòng chảy (trong level design) với* [*trạng thái dòng chảy (flow trong game design)*](L159)*, học thuyết cho rằng người chơi rơi vào "trạng thái dòng chảy" cực kỳ cuốn hút khi kỹ năng và thử thách đạt điểm cân bằng.*
{% endhint %}

![bản đồ đường đua có đánh số các khúc cua của Spa (F1) so với Daytona (NASCAR), bởi Will Pittenger (theo giấy phép CC-BY-SA)](IMG127)

## Cách cảm nhận dòng chảy

Hãy so sánh hai đường đua ngoài đời thực trong hình trên.

[Circuit de Spa-Francorchamps](L160) *(trên, bên trái)* là một đường đua Công thức 1 (F1) với vô vàn kiểu khúc cua, [tầm nhìn (sightline)](L161) và độ dốc khác nhau, đòi hỏi kỹ thuật lái hoàn hảo không tì vết. Trái lại, [Daytona Speedway](L162) *(trên, bên phải)* là một đường đua NASCAR, một vòng bầu dục phẳng rộng hỗ trợ hàng đoàn xe chen chúc bám sát nhau.

Cả hai "level" đều phục vụ cùng một cơ chế cốt lõi là đua xe, nhưng lại đề cao hai phong cách lái và chiến thuật hoàn toàn khác nhau.

![khúc cua "Eau Rouge" nổi tiếng của Spa tại giải Belgian Grand Prix năm 1965; ảnh thuộc bản quyền LAT Photographic](IMG125)

Dưới đây là lời một tay đua chuyên nghiệp mô tả dòng chảy của Eau Rouge, một khúc cua trứ danh ở Spa:

> *"... khi bạn vượt qua đỉnh dốc, bạn chẳng biết mình sẽ đáp xuống đâu. \[...] ngay sau đó là một đoạn đường thẳng lên dốc rất dài, nơi bạn có thể mất rất nhiều thời gian nếu mắc sai lầm. Nhưng đó cũng là một khúc cua quan trọng với cảm giác của tay đua. Nó tạo ra một ấn tượng đặc biệt ở mỗi vòng đua, bởi bạn còn cảm thấy cơ thể mình bị ép chặt xuống khi đi qua đáy khúc cua. Rất kỳ lạ – nhưng cũng cực kỳ đã."*
>
> \-- Nhà vô địch F1 Fernando Alonso mô tả khúc cua Eau Rouge ([qua Formula1.com](L163))

Theo nghĩa đó, level design cũng khá giống đua xe. Chúng ta đang yêu cầu người chơi thực hiện kiểu di chuyển nào? Cảm giác đó an toàn hay nguy hiểm, đơn giản hay phức tạp?

Trên map nhiều người chơi de\_dust2 của Dave Johnston, cặp "cửa gỗ Dust" (Dust doors) mang tính biểu tượng *(hình dưới)* dồn người chơi vào một khúc ngoặt chữ Z hẹp và đầy nguy hiểm. Đối thủ ở phía bên kia thậm chí có thể bắn xuyên qua lớp cửa gỗ mỏng. Giống như Eau Rouge, bạn không bao giờ biết chắc 100% có gì ở bên kia. Điều này kịch tính hơn hẳn một con đường thẳng, thoáng đãng và rộng mở.

![một vài "Dust Doors" nổi tiếng trên map de_dust2 trong Counter-Strike 1.6; map của Dave Johnston](IMG126)

## Dòng chảy nào là tốt nhất?

"Dust doors" có thể bị xem là dòng chảy "tệ" -- cánh cửa bẻ gãy đường di chuyển và ép người chơi phải rẽ gắt, đột ngột và cẩn trọng. Nhưng ở đây, cái gọi là dòng chảy tệ đó thực chất lại tốt: nó gia tăng kịch tính và tính chiến thuật trong bối cảnh các pha đọ súng tốc độ cao của Counter-Strike.

Đôi khi nhanh là tốt, đôi khi chậm và phức tạp lại hay hơn. Mọi thứ đều phụ thuộc vào hệ thống game và mục đích của level.

Các game phong cách arcade tốc độ cao có thể chuộng dòng chảy mượt mà với những khúc cua rộng rãi, thoáng tay và ít vật cản nhất có thể. Trong khi đó, một game kinh dị mô phỏng đi bộ (walking simulator) lại hợp hơn với các khúc ngoặt hẹp gắt, ngã rẽ khuất tầm nhìn, đường cong hình chữ S và những ngõ cụt như mê cung.

Suy cho cùng, **dòng chảy tốt nhất là thứ phục vụ tốt nhất cho các** [**mục tiêu thiết kế trải nghiệm**](L150) **đã định.**

* Level / khu vực / encounter (trận chạm trán) / trải nghiệm này hướng tới điều gì? Hành động tốc độ cao đầy phấn khích, hay quan sát và tìm đường chậm rãi? Cái nhìn đầu tiên về một thành phố rộng lớn? Một màn rượt đuổi đáng sợ? Một chốn tụ tập thư giãn?
* Với các map nhiều người chơi mang tính đối kháng, dòng chảy ảnh hưởng rất mạnh đến tổng thể [cân bằng map](L6).
* Để kiểm chứng xem dòng chảy có hoạt động như ý muốn không, bạn bắt buộc phải [blockout](L4) và [chơi thử](L5).

## Chiều dọc (Verticality)

**Chiều dọc (verticality)** là dòng chảy theo phương thẳng đứng — cảm giác khi di chuyển lên trên và xuống dưới.

Trong một map, điều này thường thể hiện qua cầu thang, đường dốc (ramp), sườn dốc, thang máy, thang leo, vách đá, bục cao, bệ nhảy (jump pad), v.v.

Quan niệm thông thường ở đây là càng nhiều chiều dọc càng tốt, vì nó giúp cấu trúc map bắt mắt hơn và phá vỡ sự đơn điệu của mặt sàn phẳng. Nhưng ngày nay, chúng tôi khuyên bạn nên tránh thêm chiều dọc một cách bừa bãi, thay vào đó hãy biết tiết chế. Mức độ phù hợp của chiều dọc phụ thuộc rất nhiều vào thiết kế game cốt lõi; rất nhiều cơ chế game đòi hỏi không gian chỉ đơn giản là những mặt sàn phẳng lớn, và đôi khi thế là ổn rồi. Bạn không cần phải đặt bậc thang hay bục cao lung tung khắp nơi đâu.

     *Để biết thêm thông tin về dòng chảy theo phương dọc, hãy xem* [*Chiều dọc (Verticality)*](#verticality)*.*

![sơ đồ quỹ đạo bệ nhảy và cổng dịch chuyển trong Q3DM17 "The Longest Yard" của Brandon James cho Quake 3 Arena (1999)](IMG128)

## Cách thiết kế dòng chảy

Dòng chảy là **thiết kế sự di chuyển.** Rất nhiều yếu tố tác động đến cảm giác di chuyển:

* **Tốc độ.** Di chuyển dọc theo con đường này có cảm giác chậm hay nhanh?
* **Hướng đi.** Con đường này trơn tru / liền mạch, hay bị đứt đoạn / đột ngột với những khúc cua gắt?
* [**Định hướng (Wayfinding)**](L11)**.** Con đường có rõ ràng không? Thông tin nào giúp người chơi vạch ra lộ trình?
* [**Kích thước chuẩn (Metrics)**](L25)**.** Cơ chế di chuyển của người chơi là gì? Các khoảng cách được căn chỉnh ra sao?

Để cân nhắc tất cả các yếu tố này cùng lúc, chúng tôi đưa ra ba kỹ thuật thiết kế dòng chảy:

* **Đường mong muốn (Desire lines):** so sánh các lộ trình lý tưởng trong một phòng / khu vực đơn lẻ
* **Đường chính (Critical path):** hình dung [nhịp độ (pacing)](L24) chơi đơn xuyên suốt toàn bộ level
* **Lưu thông (Circulation):** hình dung các làn đường (lane) nhiều người chơi trên toàn bộ map

### Đường mong muốn (Desire lines)

Trong quy hoạch đô thị, **đường mong muốn (desire lines)** (hay **lối mòn tự phát / desire paths**) là những con đường do người dùng tự tạo ra, in dấu bởi bước chân qua lại và sự bào mòn.

Trong bức ảnh dưới đây, một lối mòn đất "không chính thức" tách khỏi vỉa hè bê tông "chính thức". Con đường không chính thức đó chính là lối mòn tự phát (desire path). Nó là thứ người chơi thực sự muốn / và là thứ mang lại cảm giác tự nhiên, trực giác nhất với họ.

![những lối mòn tự phát tách khỏi vỉa hè / cắt ngang bãi cỏ, ảnh của Duncan Rawlinson](IMG129)

{% hint style="info" %}
*Đôi khi các kiến trúc sư ngoài đời thực sẽ* [*lát gạch biến lối mòn tự phát thành lối đi chính thức*](L164)*. Trong level design chúng tôi cũng phản ứng tương tự, bằng cách quan sát các buổi* [*chơi thử*](L5) *và điều chỉnh cho phù hợp.*
{% endhint %}

Kiểu tư duy này rất hữu ích để thiết kế dòng chảy ở quy mô nhỏ, trong phạm vi một phòng / khu vực duy nhất:

1. Hình dung một "đường mong muốn" hiệu quả nhất từ vị trí người chơi tới đích đến của họ.
2. So sánh đường mong muốn đó với (các) con đường thực tế mà người chơi có thể đi.

Trong sơ đồ ví dụ dưới đây, người chơi phải leo cầu thang để tới lối ra...

![sơ đồ so sánh cầu thang gấp khúc chữ U (trái) với cầu thang chữ L (phải) tạo ra dòng chảy khác nhau; hình khối level của Andrew Yoder](IMG130)

Đường mong muốn của người chơi *(màu vàng)* dẫn thẳng đến lối ra ở tầng hai, nhưng dòng chảy thực tế *(màu đỏ)* buộc người chơi phải đi lên cầu thang.

Cầu thang gấp khúc chữ U *(bên trái)* mang lại cảm giác kém trực diện hơn so với cầu thang chữ L chỉ rẽ một lần *(bên phải)*, bởi cầu thang chữ U bắt người chơi phải rẽ thêm một lần nữa.

Dù cầu thang gấp khúc chữ U kém hiệu quả hơn, hãy nhớ rằng **dòng chảy kém hiệu quả hơn không nhất thiết là tệ.** Cầu thang chữ U có thể rất hữu ích để:

* Làm chậm người chơi lại, và khuyến khích họ khám phá căn phòng trước đã
* Mở ra một lối tắt kiểu parkour: trèo thẳng lên chiếu nghỉ giữa tầng
* Đặt một kẻ địch đánh xa trên chiếu nghỉ giữa tầng; người chơi có dễ dàng tấn công nó không?

### Đường chính (Critical path)

**Đường chính (critical path)** (hay "đường vàng" / "golden path") là lộ trình tối thiểu / chính yếu để hoàn thành một level chơi đơn.

Nói rộng hơn, nó đại diện cho một *dòng chảy người chơi lý tưởng hóa*, làm nổi bật những phần quan trọng nhất ("then chốt" / "critical") của level và những nội dung bắt buộc của game mà bạn muốn mọi người chơi đều trải qua.

Các bản vẽ [bố cục](L3) cho màn chơi đơn thường cần một dạng đường chính được đánh dấu rõ ràng. Hãy phác họa, tô sáng hoặc đánh dấu đường chính trên bản vẽ -- hoặc nếu bản vẽ quá phức tạp, tối thiểu hãy đánh dấu điểm bắt đầu của người chơi, các lối ra và chú thích các điểm thu hút sự chú ý (point of interest).

     *Để biết thêm về cách thiết kế lộ trình chính cho level chơi đơn, hãy xem* [*Đường chính (Critical path)*](L58)*.*

![ví dụ một bản vẽ bố cục level có đánh dấu đường chính và đánh số các nhịp gameplay](IMG131)

### Lưu thông (Circulation)

**Lưu thông (circulation)** (hay "tính kết nối" / "connectivity") chỉ cách các khu vực kết nối với nhau.

Thiết kế dựa trên lưu thông có thể giúp củng cố phần kể chuyện (storytelling) và định hướng của level. Một level có hệ thống lưu thông hợp lý có thể giống với cách kiến trúc ngoài đời thực vận hành, nhờ đó cho phép người chơi đọc vị và dự đoán các quy luật dựa trên kiến thức phổ thông ngoài đời của họ.

Phân tích lưu thông đặc biệt hữu ích trong thiết kế map nhiều người chơi, vốn thường phi tuyến tính hơn và không đi theo một đường chính duy nhất. Thay vào đó, chúng ta tổ chức bố cục level thành một hệ thống các *làn đường (lanes).*

     *Để biết thêm về kể chuyện, định hướng và các làn đường nhiều người chơi, hãy xem* [*Lưu thông (Circulation)*](L151)*.*

![Sơ đồ lưu thông của trường trung học cơ sở Achievement Preparatory Academy bởi Studio Twenty Seven Architecture](IMG132)

## Tóm lại\...

**Dòng chảy** là cách người chơi di chuyển quanh một level. [Chiều dọc](#verticality) là dòng chảy theo phương thẳng đứng.

Khi **thiết kế sự di chuyển**, hãy nghĩ đến tốc độ, hướng đi, [định hướng](L11) và [kích thước chuẩn](L25). Ừ, nhiều thứ thật đấy.

Ba cách tư duy về dòng chảy:

* **Đường mong muốn:** so sánh lộ trình lý tưởng với đường đi thực tế trong một phòng / khu vực
* [**Đường chính**](L58)**:** lộ trình lý tưởng để người chơi hoàn thành một level chơi đơn
* [**Lưu thông**](L151)**:** các khu vực kết nối / "làn đường" của level

**Dòng chảy là một công cụ.** Dòng chảy "tệ", kém hiệu quả không nhất thiết là xấu, bởi nó có thể phục vụ một mục đích nhất định trong đúng ngữ cảnh. Tương tự, dòng chảy "tốt" nhưng hiệu quả thái quá lại có thể gây nhàm chán. Mọi thứ đều tùy thuộc vào mục tiêu thiết kế của bạn.

## Đọc thêm

* [Matthew "Lunaran" Breit](L165) đã viết một số [lý thuyết level design đầu tiên về dòng chảy](L166), cũng như [một bài viết về tính kết nối](L167) từ tận năm 1999. Ngày nay, [Breit thấy hối hận vì giọng điệu quá giáo điều của mình](L168) *("... khẳng định sai lầm rằng ngõ cụt, các tuyến đường vòng bắt buộc, hay những thứ khác làm chậm người chơi về cơ bản đều là điều cấm kỵ...")* như một sản phẩm từ thời cuồng Quake của mình, nhưng dù sao chúng tôi vẫn quý anh ấy.
