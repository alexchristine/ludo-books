=== FILE ldb-48 ===
<<<PAGE learning/projects/unfinished-wip-pages/modern-combat.md>>>
# Chiến đấu hiện đại

bài tập thiết kế cho một game hành động bắn súng thương mại hiện đại

## Giới thiệu

Trong dự án này, bạn sẽ nghiên cứu, trình bày ý tưởng (pitch) và làm nguyên mẫu (prototype) cho một encounter (trận chạm trán) chiến đấu trong một game hành động bắn súng thương mại hiện đại, với đội hình tiểu đội linh hoạt và các chiến tuyến biến đổi.

{% hint style="success" %}
Trước khi tiếp tục, hãy đảm bảo bạn đã đọc về [Nhịp độ (pacing)](L24), [Cân bằng](L6), và [Các encounter](L437).\
Chúng tôi cũng khuyên bạn nên làm bài tập thiết kế [Chiến đấu cổ điển](L477) trước.
{% endhint %}

![sơ đồ từ "Creating Conflict: Combat Design for AAA Action Games" của Michael Barclay, Sam Howels, Pete Ellis (GDC Europe 2016)](IMG404)

## 1. Nghiên cứu

### Ôn lại chiến đấu trong Uncharted 4 (10-60 phút)

Lý tưởng nhất là bạn đã từng chơi một tựa game Uncharted hoặc một dạng game hành động bắn súng dùng vật che chắn (cover) nào đó. **Nếu bạn chưa từng chơi bất kỳ game nào trong số này, bạn nên đi chơi thử một game ngay bây giờ trước khi tiếp tục.** Ít nhất thì hãy chơi qua level (màn chơi) hướng dẫn và vượt qua vài màn đọ súng, việc này có thể sẽ tốn ít nhất một tiếng.

Nếu bạn đã quen thuộc với thể loại này, hãy dành chút thời gian ôn lại cách game vận hành. **Tìm `"Uncharted 4 combat gameplay"` trên YouTube và xem ít nhất 10 phút video chơi game.**

Trong lúc xem video, hãy suy ngẫm về những câu hỏi sau:

* Phần lớn các encounter chiến đấu trong Uncharted 4 bắt đầu như thế nào? Làm sao người chơi biết khi nào cuộc chiến đã bắt đầu? Làm sao người chơi biết kẻ địch đang ở đâu?
* Trận chiến kéo dài bao lâu? Cảm giác nó là một trận đánh nhỏ hay một trận đánh lớn, và tại sao?
* Encounter chiến đấu có những "nhịp" ("beat") nào không? Nhịp độ và câu chuyện của trận chiến ra sao?
* Các encounter chiến đấu kết thúc như thế nào? Làm sao người chơi biết mọi chuyện đã xong? Người chơi cảm thấy thế nào vào cuối trận và tại sao? Làm sao người chơi biết hoạt động tiếp theo là gì?

### Xem bài nói chuyện của nhà phát triển về AI chiến đấu của Uncharted 4 (60 phút)

{% embed url="<https://www.youtube.com/watch?v=G8W7EQKBgcg>" %}

Tiếp theo, hãy xem bài nói chuyện tại GDC 2017 ["Authored vs Systemic: Finding a Balance for Combat AI in Uncharted 4" của Matthew Gallant](L491) về AI chiến đấu và các công cụ thiết kế encounter của Uncharted 4. Cứ thoải mái ghi chú, và tham khảo [bộ slide PDF](L492) khi cần.

Mỗi game quản lý AI chiến đấu theo một cách khác nhau, nhưng hướng tiếp cận cốt lõi của Uncharted 4 đủ tương đồng với các game hành động và game bắn súng dùng vật che chắn khác để đại diện cho thông lệ hiện nay của ngành. Một người thiết kế encounter hay người thiết kế chiến đấu bắt buộc phải hiểu cả các hệ thống game lẫn công cụ AI.

### Câu hỏi nghiên cứu (15 phút)

* **Phân tích** điểm mạnh và hạn chế của hướng tiếp cận theo "vùng" ("zone") được dùng trong Uncharted 1-3.
* Nhóm của Gallant đã làm nguyên mẫu cho nhiều hệ thống mới cho Uncharted 4, nhưng cuối cùng lại không dùng chúng. **Phân tích** điểm mạnh và hạn chế của một trong những hướng tiếp cận thất bại này.
* Gallant đã lấy cảm hứng từ AI của lũ ma trong Pac-Man khi thiết kế ba (3) vai trò chiến đấu chính của Uncharted 4. Bạn có nhớ những vai trò này không?
  * Bạn có nhớ ra game cổ điển cũ nào (cứ cho là từ trước năm 2000 đi) có thiết kế kẻ địch thú vị không? Bạn có thể áp dụng thiết kế đó vào một game hành động bắn súng đương đại như Uncharted bằng cách nào?
  * **Thiết kế** một vai trò chiến đấu thứ tư cho Uncharted 4; loại kẻ địch này sẽ làm gì, và điều gì phân biệt hành vi / năng lực của nó với ba loại còn lại?
* Một bài học cốt lõi nào có thể áp dụng cho nhiều game chiến đấu khác?

![slide "Encounter Coordinator" từ "Authored vs Systemic: Finding a Balance for Combat AI in Uncharted 4" của Matthew Gallant](IMG405)

## 2. Bố cục (Layout)

Giờ là lúc tự thiết kế một encounter chiến đấu linh hoạt của riêng bạn.

### Phác thảo một encounter (20 phút)

Phác thảo hơn 10 sơ đồ [parti (ý tưởng cốt lõi của bố cục)](L482) cỡ nhỏ trong vòng 1-2 phút. Đừng suy nghĩ quá nhiều, cứ vẽ bất kỳ hình khối nào có thể tượng trưng cho cách encounter sẽ diễn ra.

Sau đó, phác thảo một [bố cục](L3) cho một encounter chiến đấu nhỏ dành cho một game hành động kiểu Uncharted. Nhưng ĐỪNG cố phác thảo thứ gì đó to tát và phức tạp như trong Uncharted 4! Sự rõ ràng quan trọng hơn tham vọng. Hãy giữ nó nhỏ gọn. Encounter chỉ nên kéo dài 2-3 phút đối với người chơi.

* Xác định 1 [mục tiêu trải nghiệm người chơi](L236) cho encounter. Encounter của bạn sẽ nhấn mạnh kiểu chiến đấu hay chiến thuật nào?
* Thiết kế ít nhất 1 [phân cảnh điểm nhấn (setpiece)](L493) và ít nhất 2 nhịp chuyển [nhịp độ](L397).
* Ghi chú các yếu tố cốt lõi như vị trí spawn của người chơi và kẻ địch, vật phẩm, vật che chắn, và các [tầm nhìn (sightline)](L494) quan trọng, cũng như các điểm chốt / vùng chiến sự (hard points / zones).

(TODO: thêm một vài mẫu phác thảo encounter)

### Trình bày ý tưởng encounter của bạn (5 phút)

Hãy trình bày thiết kế của bạn cho người khác, và nhờ họ dùng bảng tiêu chí bên dưới để chấm điểm bài trình bày của bạn. Ví dụ, họ có thể nói mục tiêu trải nghiệm của bạn khá đáng nhớ, nhưng thực ra chẳng hỗ trợ con đường hay chiến thuật rõ ràng nào, và còn quá nhiều câu hỏi chưa được giải đáp.

Trong bài trình bày, hãy nhớ thuật lại nhiều cách khác nhau mà encounter chiến đấu có thể diễn ra, đồng thời tóm tắt ý đồ của bạn và trải nghiệm của người chơi. Chúc may mắn!

### Bảng tiêu chí đánh giá phần trình bày encounter

| Đánh giá | Mục tiêu trải nghiệm | Các lối chơi được hỗ trợ | Độ rõ ràng của kế hoạch |
| --------------- | ----------------------- | ------------------------------ | ----------------------- |
| :smile: | Đáng nhớ, mạch lạc | Nhiều chiến thuật vững chắc | Hình dung được toàn bộ |
| :slight\_smile: | Bình thường, dễ đoán | Một đường lý tưởng kèm các đường phụ | Cần làm rõ thêm chi tiết |
| :confused: | Khó hiểu, thiếu ăn khớp | Không có đường đi hay chiến thuật rõ ràng | Quá nhiều câu hỏi bỏ ngỏ |

## 3. Blockout (Khối thô)

Hãy thử hiện thực hóa kế hoạch thiết kế của bạn trong một tựa game thật.

### Chơi một game có chiến đấu (2 giờ)

Chơi một [game hỗ trợ mod](L495), lý tưởng nhất là một game có cơ chế dàn dựng chiến đấu "bán linh hoạt" hoặc "linh hoạt".

TODO: tìm ra một game thực sự hỗ trợ được bài tập này... lol

* Chú ý cách game vận hành / cách game thiết lập các encounter chiến đấu của nó.
* Các loại kẻ địch và vai trò khác nhau gồm những gì?

### Làm nguyên mẫu encounter của bạn trong game (xx giờ)

Mở trình chỉnh sửa level và xây dựng một level có một encounter chiến đấu linh hoạt.

Bạn không cần phải bám sát từng li từng tí kế hoạch từ giai đoạn Bố cục, nhưng hãy dùng bản phác thảo làm kim chỉ nam chung trong lúc blockout và làm nguyên mẫu.

Chơi thử (playtest) encounter của bạn / chia sẻ nó với người khác

<<<PAGE learning/projects/unfinished-wip-pages/modern-stealth.md>>>
# Hành động lén lút hiện đại

bài tập thiết kế cho một game hành động lén lút hiện đại có vật che chắn (cover) và chiến đấu

## Giới thiệu

Trong dự án này, bạn sẽ nghiên cứu, trình bày ý tưởng và làm nguyên mẫu cho một encounter (trận chạm trán) chiến đấu trong một game hành động lén lút thương mại hiện đại, có hệ thống vật che chắn và phương án chuyển sang chiến đấu dự phòng.

{% hint style="success" %}
Trước khi tiếp tục, hãy đảm bảo bạn đã đọc về [Nhịp độ (pacing)](L397), [Cân bằng](L6), và [Các encounter](L437).\
Chúng tôi cũng khuyên bạn nên làm bài tập thiết kế [Chiến đấu cổ điển](L477) trước.
{% endhint %}

## 1. Nghiên cứu

### Ôn lại cơ chế lén lút trong Splinter Cell: Blacklist (10-60 phút)

Lý tưởng nhất là bạn đã chơi một game hành động lén lút gần đây rồi. **Nếu bạn chưa từng chơi bất kỳ game nào trong số này, bạn nên đi chơi thử một game ngay bây giờ trước khi tiếp tục.** Ít nhất thì hãy chơi qua level (màn chơi) hướng dẫn và nhiệm vụ đầu tiên, việc này có thể sẽ tốn ít nhất một tiếng.

Nếu bạn đã quen thuộc với thể loại này, hãy dành chút thời gian ôn lại cách game vận hành. **Tìm `"splinter cell blacklist gameplay"` trên YouTube và xem ít nhất 10 phút video chơi game.**

Trong lúc xem video, hãy suy ngẫm về những câu hỏi sau:

* Phần lớn các encounter lén lút trong Blacklist bắt đầu như thế nào? Làm sao người chơi theo dõi chuyển động của kẻ địch?
* Encounter lén lút kéo dài bao lâu? Cảm giác nó là một pha lén lút nhỏ hay một pha lén lút lớn, và tại sao?
* Encounter lén lút có những "nhịp" ("beat") nào không? Nhịp độ và cảm giác nhập vai (fantasy) ra sao?
* Các encounter lén lút kết thúc như thế nào? Làm sao người chơi biết mọi chuyện đã xong? Người chơi cảm thấy thế nào vào cuối pha đó và tại sao? Làm sao người chơi biết hoạt động tiếp theo là gì?

### Xem bài nói chuyện của nhà phát triển về AI của Splinter Cell: Blacklist (30 phút)

{% embed url="<https://www.youtube.com/watch?v=RFWrKHM0vAg>" %}

Tiếp theo, hãy xem bài nói chuyện tại GDC 2014 ["Modeling AI Perception and Awareness in Splinter Cell: Blacklist" của Martin Walsh](L496) về AI lén lút và các công cụ thiết kế encounter của Splinter Cell. Cứ thoải mái ghi chú, và tham khảo [bộ slide PDF](L492) khi cần.

Mỗi game quản lý AI lén lút theo một cách khác nhau, nhưng hướng tiếp cận cốt lõi của Splinter Cell đủ tương đồng với các game hành động lén lút khác để đại diện cho thông lệ hiện nay của ngành. Một người thiết kế encounter bắt buộc phải hiểu cả các hệ thống game lẫn công cụ AI.

### Câu hỏi nghiên cứu (15 phút)

* **Đối chiếu** thiết kế AI chiến đấu với thiết kế AI lén lút. Mục đích của một AI lén lút "tốt" là gì? Nó nên thúc đẩy kiểu trải nghiệm nào? Nó theo dõi những thông tin gì, và phát tín hiệu thông tin gì cho người chơi?
* Walsh dùng "perception" (tri giác) và "awareness" (nhận thức) thay thế cho nhau. Tại sao? Nếu có, sự khác biệt giữa hai khái niệm này là gì?
*

<<<PAGE learning/projects/unfinished-wip-pages/exercise-direct-lighting.md>>>
# Bài tập: Ánh sáng trực tiếp

Để rèn luyện kỹ năng chiếu sáng, hãy bắt đầu đơn giản nhất có thể: bỏ qua hết các tính năng chiếu sáng màu mè của game engine hay trình kết xuất (renderer), thay vào đó hãy tự đặt thủ công từng nguồn sáng một, bao gồm cả mọi đèn hắt (bounce light) hay đèn phụ (fill light). Đây là cách chiếu sáng không gian 3D "kiểu cổ" tốn nhiều công sức, nhưng lại là một bài tập hữu ích để ép bạn phải suy nghĩ xem ánh sáng của mình thực sự đang làm gì. Quy trình này cũng thực tế hơn bạn tưởng đấy; những game tương đối gần đây như Fallout 4 còn chẳng có tính năng tính toán nướng sáng trước (precomputed light baking).

Hãy chiếu sáng một căn phòng blockout (khối thô) đơn giản bằng ánh sáng trực tiếp thời gian thực và ánh sáng gián tiếp đặt thủ công.

Nếu đây là lần đầu bạn suy nghĩ về ánh sáng, hãy phủ khối blockout bằng các texture thang độ xám (grayscale) và dùng ánh sáng thang độ xám khử bão hòa.

Nếu bạn muốn thử thách hơn, hãy dùng các texture nguyên mẫu có màu và ánh sáng có màu.

Tắt tính năng nướng sáng tính toán trước, chỉ dùng đèn thời gian thực, và tham khảo trang về ánh sáng để biết cách thiết lập đèn phụ

<<<PAGE learning/projects/unfinished-wip-pages/exercise-whiteboard-2d.md>>>
# Bài tập: Bảng trắng 2D

Đọc bài viết về vật phẩm sưu tầm của David Sirlin nói về Donkey Kong Country

Vẽ một bố cục (layout) game platformer 2D có các vật phẩm sưu tầm

Với những phân cảnh điểm nhấn (setpiece) cụ thể, hãy đánh dấu khung viền màn hình của người chơi; người chơi chính xác nhìn thấy những gì

Trình bày và diễn giải toàn bộ kế hoạch

<<<PAGE learning/projects/unfinished-wip-pages/level-design-portfolio.md>>>
# Portfolio Level Design

## hoàn thành một vài dự án trong mục Projects

## tìm một nhà cung cấp web host

nếu đủ tiền, hãy đăng ký tên miền riêng của bạn

đừng dùng wix... một trang wordpress miễn phí có khi còn ngon hơn

nếu portfolio của bạn thiên về hình ảnh, cứ lập một trang artstation là xong

## làm phẳng template web

nói rõ bạn là ai ngay trên cùng

dọn sạch mọi thứ vớ vẩn khỏi template web, xóa hết mọi thứ trừ trang chủ

## tạo các trang dự án

đừng viết quá nhiều

đưa vào 3-5 ảnh chụp màn hình và một video ngắn, cùng các liên kết tới trang web bên ngoài và các bài đánh giá

## kiểm tra trên di động

hãy tưởng tượng bạn là một sếp đang chán ngán lướt e-mail của mình

## (tùy chọn) lập một tài khoản twitter, dùng ít nhất mỗi tuần một lần

thể hiện rằng bạn đang theo sát các cuộc thảo luận trong ngành và các nhân vật trong ngành

giúp bạn giả vờ như mình quen biết người ta, giúp bạn nhớ tên mọi người

## tải lên một bản CV

tối đa 1 trang, ít chữ gần như lúc nào cũng tốt hơn

ghi tên bạn, URL portfolio và vị trí phát triển game mong muốn

đừng ghi điểm GPA hay chuyên ngành phụ, nhưng hãy liệt kê bất kỳ giải thưởng lớn, khoản tài trợ, học bổng nào

đừng cố nhồi nhét phần "kỹ năng và sở thích", cứ tưởng tượng phải đọc 40 bản như thế xem thì nó chẳng còn dễ thương nữa đâu

bỏ địa chỉ nhà hay số điện thoại đi, bạn đang đăng thứ này lên mạng đấy

đính kèm một file PDF phòng trường hợp họ muốn lưu và tải về, vân vân

CV của bạn có hai chức năng: (1) liệt kê kinh nghiệm làm việc và năng lực của bạn, và (2) cho người phỏng vấn cái gì đó để hỏi bạn... đừng làm họ chán

## cập nhật portfolio thường xuyên

sau mỗi dự án / trước khi bạn nộp đơn

## ví dụ về các portfolio level design

* Anthony Panecasio: <https://www.panecasio.com/>
* Magnar Jenssen: <http://magnarj.net/>

<<<PAGE learning/projects/unfinished-wip-pages/adaptation.md>>>
# Bài kiểm tra thiết kế: Chuyển thể

Với bài kiểm tra thiết kế này, bạn sẽ chuyển thể một công trình hoặc địa điểm ngoài đời thực thành một level (màn chơi) chơi đơn.

Hãy tập trung vào các yếu tố thiết kế sau:

* Kiểu bố cục (typology): những mô thức cấu trúc chính của địa điểm ngoài đời thực là gì, và làm thế nào để đơn giản hóa logic này trong khi vẫn giữ được nét tương đồng rõ rệt?
* Khối (massing): những phần nào cho cảm giác nhẹ hay nặng, mỏng hay dày, vững chãi hay mong manh, và chúng ta chắt lọc những phẩm chất đó vào bản tái hiện 3D như thế nào?
* Gameplay: những loại cơ chế, encounter (trận chạm trán), câu đố và phân cảnh điểm nhấn (setpiece) nào sẽ hiệu quả nhất trong kiểu địa điểm này?
* Phạm vi (scope): chúng ta nên tìm cách chuyển thể bao nhiêu phần của địa điểm đó — toàn bộ ngoại thất kèm một phần nội thất, hay ngược lại?

<<<PAGE learning/projects/unfinished-wip-pages/exercise-floorplan.md>>>
# Bài tập: Bố cục (Layout)

## Giới thiệu

Đây là một bài tập thiết kế để vẽ một bố cục level (màn chơi) đơn giản.

Đề bài thiết kế... một level chơi đơn dài 5 phút xoay quanh việc mở khóa một cánh cửa rồi rời đi, bao gồm một bố cục tốt và một bố cục dở

## Lập kế hoạch

Đi xa hơn đề bài

Xác định các mục tiêu trải nghiệm

Vạch ra các nhịp chính cho level

## Nghiên cứu

các level khác làm những điều tương tự thì sao?

tập quan sát các bản vẽ bố cục... tại sao họ lại vẽ theo cách đó? nó truyền đạt điều gì?

## Bố cục

Parti (ý tưởng cốt lõi của bố cục)

Sơ đồ bong bóng (bubble diagram)

Bố cục

<<<PAGE learning/projects/unfinished-wip-pages/verticality.md>>>
# Bài tập: Chiều dọc (Verticality)

khối (massing) theo chiều dọc, độ cao, các "tầng z" ("z-levels"), các tầng lầu

Tất nhiên, rất khó để lên kế hoạch theo chiều dọc chỉ với một bản vẽ bố cục (layout) nhìn từ trên xuống. Đó là lý do các kiến trúc sư vẽ mặt đứng và mặt cắt để mô tả tiết diện dọc của một tòa nhà. Nhưng với mục đích lập kế hoạch level design, như thế là quá chi tiết. Hãy tư duy trừu tượng hơn.

(bố cục có chiều dọc)

* Nhóm các khu vực của bạn thành các mặt nền / cao độ chính, và tô sắc độ như một bản đồ độ cao (heightmap): khu vực tối hơn thì thấp hơn, còn khu vực sáng hơn thì cao hơn.
* Bỏ qua mọi thay đổi độ cao nhỏ lẻ hoặc các đoạn địa hình dốc thoai thoải.
* Chừa đủ không gian cho đường dốc, cầu thang, cũng như mọi lối tiếp cận hoặc chiếu nghỉ.

Nếu map của bạn gồm nhiều tầng chồng lên nhau, hãy vẽ từng tầng riêng biệt và ghi chú các điểm chuyển tầng. Nhưng với những công trình có tầng trệt không đáng kể, như tháp canh chẳng hạn, thì bạn cứ đơn giản bỏ qua nó đi. Hãy vẽ thứ gì truyền đạt tốt nhất các ý tưởng cốt lõi của level (màn chơi).
