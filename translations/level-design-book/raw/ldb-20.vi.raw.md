=== FILE ldb-20 ===
<<<PAGE process/blockout/massing/landscape.md (tiếp)>>>
## Các ví dụ về cảnh quan

### Đảo "Pinar del Mar" trong Alba, của ustwo games

[Alba: A Wildlife Adventure](L212) là một tựa game khám phá thế giới mở 3D về bảo vệ môi trường và ngắm chim, lấy bối cảnh trên một hòn đảo của Tây Ban Nha mang tên Pinar del Mar.

Trong bài viết ["The Environment art of Alba: a Wildlife Adventure"](L213), họa sĩ mỹ thuật môi trường (environment artist) Jessie van Aelst đã chia sẻ chi tiết quá trình thiết kế và phát triển môi trường của mình.

* [Tiền sản xuất](L23): ngay từ sớm, nhóm đã xác định bốn trụ cột thiết kế (pillar) cho toàn bộ trò chơi -- tình yêu thiên nhiên, cảm giác về nước Tây Ban Nha, tác động của con người lên thế giới tự nhiên, và sự tự do của tuổi thơ.
* [Nghiên cứu](L37): họ thực hiện các chuyến tham quan ảo qua Tây Ban Nha bằng Google Maps, và thậm chí còn đi ngắm chim ngoài đời thực. Họ thu thập rất nhiều ảnh tham khảo và tổng hợp thành các bảng cảm hứng (moodboard).
* [Blockout (khối thô)](L4): họ tạo ra một phiên bản sơ khai của hòn đảo bằng các hình khối đơn giản và màu sắc phẳng, cho phép nhanh chóng lặp lại và thử nghiệm các hệ thống game / nhân vật -- một khi đã hình dung rõ hơn về trò chơi, về sau họ đã thiết kế lại và dựng lại toàn bộ hòn đảo.

![ảnh chụp màn hình trình chỉnh sửa của một bản blockout sơ khai cho cảnh quan thế giới mở trong Alba; hình ảnh của Jessie Van Aelst (từ https://medium.com/@ustwogames/the-environment-art-of-alba-a-wildlife-adventure-6bddd8b56955) ](IMG191)

![cảnh quan hoàn chỉnh đầy đủ chi tiết cuối cùng của Alba khi phát hành; ảnh chụp màn hình của Jessie Van Aelst (từ https://medium.com/@ustwogames/the-environment-art-of-alba-a-wildlife-adventure-6bddd8b56955)](IMG192)

Để xây dựng cảnh quan, ustwo đã phát triển một quy trình làm việc (workflow) tùy chỉnh không phá hủy (non-destructive) cho công cụ địa hình trong Unity.

Để điêu khắc cấu trúc địa hình chính, họ sử dụng một công cụ tùy chỉnh trong trình chỉnh sửa Unity để đặt các đường spline vẽ theo thủ tục (procedurally) lên bản đồ độ cao (heightmap) nội bộ của địa hình ngay trong lúc chỉnh sửa. Cách tiếp cận dựa trên spline này cho phép tạo ra một quy trình phi tuyến tính, không phá hủy với các hình dáng uốn lượn mượt mà mà họ có thể tinh chỉnh tùy ý. Một nhà thiết kế cũng có thể sao chép và dán những vùng đất rộng lớn. Và vì mỗi nét vẽ là một đối tượng game (game object) riêng biệt, điều đó cũng có nghĩa là nhiều người có thể gộp các thay đổi cảnh quan của nhau lại với nhau một cách tương đối dễ dàng. *(ghi chú từ biên tập viên: chúng tôi thật sự rất ấn tượng với điều này.)*

Các đường spline địa hình có ba chế độ cọ vẽ: ridge (sống núi — cho đồi và bậc thang), valley (thung lũng — cho sông và ao hồ), và level (san phẳng — để làm phẳng / làm mịn). Độ suy giảm (falloff) của nét vẽ spline là một đường cong AnimationCurve mà người dùng có thể điều chỉnh. Công cụ này cũng tích hợp sẵn đường cong tạo bậc thang (terracing curve), cũng như bộ điều chỉnh nhiễu (noise modifier) có thể tùy biến.

Mỗi đường spline sẽ đẩy lên / kéo xuống địa hình theo một cách nhất định, và sự chồng lớp của tất cả các spline này tạo nên một cảnh quan phức tạp.

![ảnh GIF trong trình chỉnh sửa -- sử dụng công cụ Unity tùy chỉnh để định nghĩa một GameObject spline giúp điêu khắc địa hình theo thủ tục (từ https://medium.com/@ustwogames/the-environment-art-of-alba-a-wildlife-adventure-6bddd8b56955)](IMG193)

Về phần phủ chất liệu (texturing), cảnh quan sử dụng bản đồ splat bốn kênh cơ bản (RGBA). Mỗi màu (đỏ, xanh lục, xanh lam, alpha) tương ứng với một loại chất liệu -- đất, đất sét, cỏ, và cát. Shader địa hình chiếu ba mặt (triplanar) cũng áp dụng thêm các mặt nạ cho vùng chuyển tiếp giữa các splat, và gán các chất liệu khác nhau dựa trên vị trí thế giới (world position) / pháp tuyến thế giới (world normal).

> *"Với mỗi splat, chúng tôi đều có một bộ quy tắc. Cát sẽ chỉ xuất hiện ở một số độ cao thấp nhất định của địa hình. Đất sẽ xuất hiện ở lớp độ cao kế tiếp cũng như trên những bề mặt thật sự bằng phẳng và đều đặn. Sau đó nó sẽ chuyển sang Cỏ, hầu hết mọi khu vực trong game đều là cỏ trừ khi độ dốc quá gắt thì lúc đó nó sẽ chuyển sang chất liệu splat vách đá."*\
> \
> *"Sau khi hoàn thành bước này, chúng tôi thêm một vài bản đồ chi tiết (detail map) nữa cho từng splat. Điều này có nghĩa là phần chuyển tiếp chuyển sắc giữa các splat giờ đây sẽ có thêm chút chi tiết. Những bản đồ này thực sự giúp kéo giãn giới hạn sức chứa của số lượng splat địa hình vốn có hạn của chúng tôi."*\
> \
> \-- họa sĩ môi trường Jessie Van Aelst, trích từ ["The Environment art of Alba: a Wildlife Adventure"](L213)

Họ cũng triển khai thêm các lớp ghi đè "dấu ấn địa hình" ("terrain stamps"), vốn là những đối tượng game chỉ tồn tại trong trình chỉnh sửa có thể chiếu một màu splat cụ thể xuống địa hình bên dưới. Điều này cho phép họ bổ sung thêm chi tiết và vẽ đường sá / lối đi, che khuất thảm thực vật, v.v. Trong ảnh GIF bên dưới, hãy để ý rằng khung hình cuối cùng bao gồm các chi tiết đặt bằng tay, nằm đè lên trên phần nền được tạo thủ tục.

![ảnh GIF trong trình chỉnh sửa cho thấy các lớp kết xuất địa hình khác nhau + các bước trang trí bối cảnh (set dressing) (từ https://medium.com/@ustwogames/the-environment-art-of-alba-a-wildlife-adventure-6bddd8b56955)](IMG194)

Nhóm chia hòn đảo thành nhiều quần xã sinh vật (biome) riêng biệt, mỗi nơi có quần thể thực vật và động vật riêng. Các họa sĩ cấu hình những thành phần biome khác nhau để rải chi tiết / trang trí bối cảnh một cách thủ tục.

> *Chúng tôi định nghĩa mỗi biome bằng các thành phần biome. Ví dụ: một biome rừng thông sẽ bao gồm các thành phần biome như cây thông, quả thông và bụi rậm. Tất cả các thành phần biome đều có các ô biến thể cũng như các biến số quy định khả năng mỗi tài sản (asset) được spawn và khoảng tỉ lệ kích thước của chúng.*
>
> *Sau đó, những biome này được đặt lên địa hình theo cách tương tự như khi chỉnh sửa địa hình. Điểm đánh dấu sẽ chiếu các khối lập phương lên địa hình để chỉ ra khu vực nơi nó sẽ tạo ra một biome. Màu sắc của các khối lập phương này đại diện cho:*
>
> *Vàng — khu vực diễn ra quá trình tạo biome.* \
> *Xanh lục — một asset sẽ được tạo tại đây.* \
> *Đỏ — một asset có thể spawn tại đây nhưng sẽ không xuất hiện do các ràng buộc*

![ảnh GIF trong trình chỉnh sửa của một bộ spawn thực vật tạo thủ tục, chú ý các điểm đánh dấu hình khối lập phương màu vàng (từ https://medium.com/@ustwogames/the-environment-art-of-alba-a-wildlife-adventure-6bddd8b56955)](IMG195)

> *Những màu sắc này cực kỳ hữu ích giúp chúng tôi biết trước điều gì sẽ xảy ra trước khi sinh địa hình. Một yêu cầu mà chúng tôi đặt ra là phải có khả năng di chuyển các điểm đánh dấu biome xung quanh mà vẫn giữ nguyên bố cục bên trong. Ví dụ, một cụm cây được spawn với bố cục vừa vặn hoàn hảo sẽ vẫn spawn y nguyên bố cục đó ngay cả khi chúng tôi di chuyển biome này sang tận đầu bên kia của hòn đảo.*
>
> *Các biome thường sẽ chồng lấn lên nhau, vậy làm sao để chúng phối hợp tốt với nhau? Để chồng lấn hoặc đặt một biome bên trong một biome khác, chúng tôi đã xây dựng một hệ thống phân cấp ưu tiên. Vị trí theo phương dọc của điểm đánh dấu do đó sẽ quyết định thứ gì sẽ bị ghi đè.*

> \-- họa sĩ môi trường Jessie Van Aelst, trích từ ["The Environment art of Alba: a Wildlife Adventure"](L213)


<<<PAGE process/blockout/massing/landscape.md (tiếp)>>>
## Giờ thì sao?

* Xác định [kích thước chuẩn (metrics)](L25) từ sớm, đặc biệt là đối với cảnh quan. Trong hầu hết các công cụ địa hình, rất khó để thu nhỏ / mở rộng / di chuyển các phần khác nhau của địa hình sau đợt điêu khắc ban đầu. Dời một ngọn núi khó nhằn hơn nhiều so với dời một bức tường.
* Điêu khắc một bản [blockout (khối thô)](L4) vững chắc trước đã. Kìm nén cơn thôi thúc điêu khắc chi tiết lại.
* Cảnh quan thường sẽ chưa có cảm giác tự nhiên cho đến khi trải qua quá trình [hoàn thiện mỹ thuật (art passing)](L8) kỹ lưỡng.
* Các dự án cảnh quan thiên về kể chuyện sẽ hưởng lợi rất lớn từ việc [xây dựng thế giới (worldbuilding)](L38).

### Đọc thêm

#### Quy trình điêu khắc địa hình

* [**World of Warcraft: Level Design Panel** ](L214)(Blizzcon 2016) có 30 phút ghi lại cảnh hai level designer Matt Sanders và Ely Cannon điêu khắc, tô vẽ, trồng cây và trang trí bối cảnh (set dressing) cho các khu vực đảo núi nhỏ trong trình chỉnh sửa map nội bộ của Blizzard dành cho World of Warcraft.

#### Sách chung về kiến trúc cảnh quan

* [Form and Fabric in Landscape Architecture](L215) của Catherine Dee
* The Fundamentals of Landscape Architecture của Tim Waterman
* Theory in Landscape Architecture: A Reader do Simon Swaffield biên tập
* The Planting Design Handbook của Nick Robinson
