=== FILE ldb-24 ===
<<<PAGE process/blockout/metrics/modular.md>>>
# Thiết kế bộ module (modular kit)

Cách đo đạc và thiết kế bộ module (modular kit), các bộ gạch 3D (tileset) để xây dựng level (màn chơi)

Khi thực hiện [blockout (khối thô)](L4) hoặc [lượt dựng mỹ thuật (art pass)](L8), bạn có thể dùng **bộ module (modular kit)** -- một bộ gạch 3D gồm các **module**, tức những khối lưới (mesh) được thiết kế để khớp nối với nhau. Ý tưởng này bắt nguồn từ phương pháp [xây dựng module tiền chế](L252) ngoài đời thực.

Nếu bạn mới làm quen với dựng hình 3D hoặc level design, thì đừng vội tự thiết kế bộ kit riêng. Có rất nhiều yếu tố cần cân nhắc để thiết kế được một bộ kit vững chắc. Bộ kit đầu tiên của bạn nhiều khả năng sẽ rất khó dùng, nhất là nếu bạn chưa từng học hỏi qua việc sử dụng bộ kit của người khác. Thay vào đó, hãy xem danh sách [Tài nguyên](L21) của chúng tôi để tải về một bộ module làm sẵn miễn phí, phù hợp cho việc dựng nguyên mẫu (prototype).

Nhưng nếu bạn đã có kinh nghiệm về level design và các công cụ 3D, thì bạn đã sẵn sàng rồi đấy. Trong trang này, chúng tôi sẽ trình bày chi tiết nhiều yếu tố cần lưu ý cùng các phương pháp tối ưu nhất để tự thiết kế bộ module cho riêng mình.

{% hint style="info" %}
Phần lớn thông tin trên trang này đến từ hai bài diễn thuyết GDC xuất sắc của Joel Burgess về việc thiết kế bộ module cho các game thế giới mở cỡ lớn: ["GDC 2013: Skyrim's Modular Approach to Level Design"](L253) ([slide](L254)) và ["GDC 2016: The Modular Level Design of Fallout 4"](L255) ([slide](L256), [video](L255)).
{% endhint %}

![bộ kit kiến trúc cốt lõi cho "tàn tích Dwemer" trong Skyrim, ảnh của Joel Burgess (http://blog.joelburgess.com/2013/04/skyrims-modular-level-design-gdc-2013.html)](IMG220)

![ví dụ một môi trường hầm ngục được dựng bằng bộ kit Dwemer trong Skyrim, ảnh của Joel Burgess (http://blog.joelburgess.com/2013/04/skyrims-modular-level-design-gdc-2013.html)](IMG221)

## 1. Tiền sản xuất

bạn có nhiều thời gian của level designer, và cần tái sử dụng một lượng tài nguyên mỹ thuật (art asset) có hạn thật nhiều lần không?

lên kế hoạch tỷ lệ phần trăm cho bộ kit, quyết định thứ gì quan trọng nhất trước

bộ kit nên chia nhỏ hay đóng khối lớn cỡ nào? phụ thuộc vào việc level designer cần / muốn gì: tùy biến cao hơn HAY dựng nguyên mẫu nhanh hơn?

## 2. Blockout bộ kit

ĐỪNG LÀM CÁC BIẾN THỂ VỘI, hãy cứ dựng những mảnh cơ bản trước đã

### Kích thước chuẩn (metrics) cho nguyên mẫu

chốt hệ đơn vị đo của bạn... dựng theo tỷ lệ cơ thể người

![sơ đồ kích thước người chơi so với kích thước chuẩn môi trường, ảnh của Joel Burgess (http://blog.joelburgess.com/2013/04/skyrims-modular-level-design-gdc-2013.html)](IMG222)

### Các loại module phổ biến

* sàn, trần, tường, khung cửa đơn, khung cửa đôi, cửa sổ, góc tường
* bệ nền (địa hình)
* mảnh nối (glue)
* vành nối và vòm (hang động)
* vỏ bọc (hang động)

![bộ module "graybox" dùng để blockout level trong Skyrim, ảnh của Joel Burgess (http://blog.joelburgess.com/2013/04/skyrims-modular-level-design-gdc-2013.html)](IMG223)

### Xác định dấu chân (footprint)

giữ gọn trong dấu chân (footprint) / hộp bao (bounding box)

![](IMG224)

### Đặt tên tài nguyên (asset)

chú ý cách đặt tên, level designer và họa sĩ làm kit cần thống nhất một quy ước chung

quy ước đặt tên do Epic đề xuất?

![](IMG225)

## 3. Kích thước chuẩn: thử tải (stress test) bộ kit

ĐỪNG chỉ dừng lại ở trường hợp lý tưởng

va chạm (collision) là một trong những vấn đề lớn nhất, đảm bảo người chơi không thể bị kẹt?

### Kiểm tra khép vòng (Loopback Test)

![](IMG226)

### Kiểm tra xếp tầng (Stack Test)

bạn có thể dựng được các môi trường nhiều tầng không? sàn nhà KHÔNG nên mỏng dính như tờ giấy, chúng cũng có độ dày và khối lượng hệt như tường

![](IMG227)

### Kiểm tra khe hở (Gap Test)

bạn có đủ mảnh nối (glue) cho các bộ kit nội thất có góc xoay lẻ không? cực kỳ thiết yếu với các bộ kit đường hầm hoặc hang động

## 4. Lượt dựng mỹ thuật cho bộ kit, tạo biến thể

biến thể vân bề mặt (texture) mang lại hiệu quả rất lớn, mà lại "rẻ" -- bạn không phải kiểm tra và xác thực lại hình học của module nữa

cân nhắc viết một công cụ giúp hoán đổi nhanh các loại module, điều này sẽ đẩy nhanh tốc độ làm lượt mỹ thuật và dựng lại lưới (remesh) lên rất nhiều

## Nguồn tham khảo

Như đã đề cập ở đầu trang này, phần lớn thông tin tại đây xuất phát từ hai bài diễn thuyết GDC xuất sắc của Joel Burgess, vốn là tài liệu **bắt buộc phải đọc** với bất kỳ ai làm xây dựng theo kiểu module:

* ["GDC 2013: Skyrim's Modular Approach to Level Design"](L253) ([slide](L254)) là bài nói nhập môn "101" về những yếu tố cần cân nhắc khi thiết kế bộ module, và cách họ tiếp cận việc xây dựng level cho Fallout 3 và Skyrim, đồng thời tránh đi vào vết xe đổ tệ hại nhất của Oblivion.
* ["GDC 2016: The Modular Level Design of Fallout 4"](L255) ([slide](L256), [video](L255)) là bài nói trung cấp "201" đi sâu hơn vào những gì họ đã làm cho bộ module của Skyrim, và mở rộng thêm khi xây dựng Fallout 4.

## Đọc thêm

* ["Modular Level and Component Design" của Lee Perry](L257) viết cho tạp chí Game Developer, tháng 11 năm 2002. Một bài viết rất chắc tay của trưởng nhóm level designer game Gears of War (2006), một trong những tài liệu làm game đầu tiên mô tả chi tiết phương pháp xây dựng module -- thứ chỉ mới bắt đầu nổi lên vào đầu thập niên 2000 khi cách dựng bằng khối brush CSG dần lỗi thời. Đưa vào đây chủ yếu vì giá trị lịch sử; hãy so sánh với [Lịch sử nghề level designer](L2).

<<<PAGE process/blockout/metrics/doom.md>>>
# Kích thước chuẩn (metrics) trong Doom

chỉ số máu và sát thương, kích thước và số đo phổ biến cho các map Doom

Dưới đây là một số chỉ số và con số gameplay cốt lõi hữu ích cho level design trong Doom / Doom 2. 

Tuy nhiên, hãy nhớ rằng đây là một game hành động có ngắm bắn và né đòn -- nên sát thương thực tế và sát thương mỗi giây (DPS) sẽ phụ thuộc rất nhiều vào hành vi kẻ địch, vật che chắn (cover) sẵn có, thay đổi độ cao, tổ hợp kẻ địch, v.v.

 *Để biết thêm về kích thước chuẩn là gì và tại sao chúng hữu ích, hãy xem* [*Kích thước chuẩn (Metrics)*](L25)*.*

![MAP07 "Dead Simple" trong Doom 2, do American McGee và Sandy Petersen thiết kế](IMG229)

## Kích thước chuẩn của thế giới

#### Đơn vị và tỷ lệ

Doom sử dụng hệ lưới theo các số lũy thừa của 2 (ví dụ: 8, 16, 32, 64, 128, 256...) và các texture được thiết kế để khớp theo bội số của 8, 16 hoặc 32.

[Đồ họa của Doom được thiết kế cho tỷ lệ khung hình 16:10](L259), kéo giãn theo chiều dọc thêm 20% bằng các điểm ảnh không vuông để hiển thị trên màn hình 4:3. Ngày nay, điều này khiến rất nhiều tài nguyên đồ họa của game trông như bị "ép dẹt" theo chiều dọc. Nó cũng làm méo mó mọi nỗ lực quy đổi sang một tỷ lệ đời thực nhất quán cho Doom, mà chúng ta chỉ có thể ước chừng: 16 đơn vị ngang của Doom = 10 đơn vị dọc của Doom = 1 foot = 0.6 mét.

| Cấu trúc map điển hình                                       | Chiều rộng theo đơn vị |
| ------------------------------------------------------------ | ---------------------- |
| Hành lang (rất hẹp), thùng gỗ, bệ dịch chuyển                | 64                     |
| Hành lang (hẹp), cửa lớn, texture tường                      | 128                    |
| Phòng nhỏ                                                    | 256-512                |
| Phòng vừa                                                    | 512-1024               |
| Phòng lớn                                                    | 1024-1536              |
| Kích thước map trung bình của Doom 1, Episode 1              | \~4000                 |
| Kích thước map tối đa (khuyên dùng, ít lỗi nhất)             | 32767 (+/- 16384)      |
| Kích thước map tối đa (kỹ thuật, nhiều lỗi và thiếu ổn định) | 65535 (+/- 32768)      |

*Kích thước map tối đa:* để tính khoảng cách, Doom dùng số nguyên có dấu 16-bit với giá trị tối đa là +/- 32767. Tuy nhiên, nếu bạn thực sự xây một map trải dài từ -32767 đến +32767 (rộng tới 65535 đơn vị!) và bằng cách nào đó đánh lừa được engine chạy nó, thì nó vẫn sẽ làm hỏng các phép tính khoảng cách khác như đường nhìn của quái vật, vì giá trị 65535 sẽ bị [tràn số (overflow)](L260) vượt quá +32767 để quay về 0. Để đạt kết quả tốt nhất, hãy giữ toàn bộ hình học của map nằm trong phạm vi 16384 đơn vị tính từ gốc tọa độ (0, 0, 0).

## Kích thước chuẩn của vũ khí

Doom mô phỏng ngẫu nhiên giá trị sát thương bằng cách tung xúc xắc ảo cho mỗi phát trúng. Với các khẩu shotgun, còn có thêm phần mô phỏng độ tản đạn ghém, trong đó từng viên bi phải trúng vào hitbox thì mới gây đủ sát thương. 

Sát thương mỗi giây (DPS) là con số ước tính sơ bộ dựa trên tốc độ bắn nhân với sát thương trung bình mỗi phát.

<table><thead><tr><th width="121">Vũ khí</th><th width="116">Loại</th><th width="108">Tầm bắn</th><th width="158">Tốc độ bắn / giây</th><th width="150">Sát thương / phát</th><th>DPS</th></tr></thead><tbody><tr><td>Fist</td><td>Cận chiến</td><td>0-32</td><td>2 cú đấm</td><td>2-20</td><td>22</td></tr><tr><td>Berserk Fist</td><td>Cận chiến</td><td>0-32</td><td>2 cú đấm</td><td>20-200</td><td>220</td></tr><tr><td>Chainsaw</td><td>Cận chiến</td><td>0-33</td><td>9 vòng quay</td><td>2-20</td><td>90</td></tr><tr><td>Pistol</td><td>Hitscan</td><td>0-512?</td><td>2.5 viên</td><td>5-15</td><td>25</td></tr><tr><td>Shotgun</td><td>Gần</td><td>0-192?</td><td>1 phát (7 viên bi)</td><td><p>5-15 * 7 =</p><p>35-105</p></td><td>70</td></tr><tr><td>Super Shotgun</td><td>Sát gần</td><td>0-128?</td><td>1 phát (20 viên bi)</td><td><p>5-15 * 20 =</p><p>100-300</p></td><td>150</td></tr><tr><td>Chaingun</td><td>Hitscan</td><td>0-512?</td><td>9 viên</td><td>5-15</td><td>90</td></tr><tr><td>Rocket Launcher</td><td>Trung / Xa</td><td>128-512?</td><td>1 tên lửa (+ tầm nổ lan 128)</td><td><p>20-160 +</p><p>0-128</p></td><td>150</td></tr><tr><td>Plasma Gun</td><td>Trung</td><td>0-384?</td><td>12 viên năng lượng</td><td>5-40</td><td>270</td></tr><tr><td>BFG 9000</td><td>Trung</td><td>0-384?</td><td>1 phát (+ 40 tia dò, tầm 1024)</td><td><p>100-800 +</p><p>49-87 </p></td><td>~1200</td></tr></tbody></table>

Hầu hết các map bắt đầu bằng việc người chơi hạ những kẻ địch ít máu bằng pistol và shotgun. Dần dần, người chơi sẽ dựa nhiều hơn vào chaingun, super shotgun và rocket launcher, đồng thời thỉnh thoảng đổi sang plasma gun để xử lý những kẻ địch trâu hơn.

Rocket launcher, plasma gun và BFG thường kém hiệu quả ở cự ly rất xa vì độ trễ sẵn có do thời gian bay của đạn. Ở khoảng cách xa, quái vật có thể di chuyển tránh khỏi đường đạn trước khi bị trúng. Cơ chế [tự động ngắm (autoaiming)](L261) của Doom cùng chuyển động ngẫu nhiên của quái vật cũng khiến việc bắn đón đầu trở nên khá khó nhằn. Bạn có thể cân bằng các encounter (trận chạm trán) tầm xa theo hướng có lợi cho người chơi bằng cách đặt quái vật trên những cây cột không có vật che chắn, hạn chế khả năng né đạn của chúng.

![](IMG230)

## Kích thước chuẩn của quái vật

#### Thị giác và thính giác của quái vật

Quái vật có thể nhìn theo các hướng chính (Bắc, Đông, Nam, Tây) và hướng phụ (Đông Bắc, Đông Nam, Tây Nam, Tây Bắc), tức là theo từng nấc 45 độ. Chúng có vùng nhìn hình nón 180 độ tính theo hướng quay mặt ban đầu, và có thể nghe thấy âm thanh giao tranh trong những khu vực được giới hạn bởi các [linedef](L262) đặt chế độ chặn âm thanh. 

Nếu được đặt ở chế độ "ambush" (phục kích), quái vật có vùng nhìn 360 độ và phớt lờ âm thanh.

#### Di chuyển của quái vật

*Kích thước hành lang tối thiểu* được tính bằng `(monster width + 2) x (monster height + 2)`, nhưng trên thực tế, hành lang của bạn thường nên rộng hơn nhiều vì quái vật có thể "bước" theo các khoảng lớn hơn, và quái vật cũng chắn đường lẫn nhau. Những hành lang hẹp đặt lệch góc sẽ ép quái vật phải đi theo kiểu zíc-zắc chậm chạp, vì hãy nhớ rằng chúng chỉ có thể xoay và di chuyển theo từng nấc 45 độ.

*Cầu thang* khá rắc rối đối với quái vật. Nhìn chung, những bậc thang sâu mặt và thấp cổ luôn đáng tin cậy hơn. Chiều cao bậc luôn phải từ 24 đơn vị trở xuống (nếu không quái vật sẽ không bước qua) và độ sâu bậc tối thiểu / độ dốc tối đa tỷ lệ thuận với bề ngang của quái vật. Ví dụ, với bậc cao 24u, một tên trooper cần bậc sâu 33u (độ dốc 35 độ, tỷ lệ 2:3), trong khi một con demon to ngang hơn nên cần bậc sâu 51u (25 độ, tỷ lệ 1:2). Nếu bạn muốn tự xem các phép tính hộp bao (bounding box), hãy xem hàm `PCheckPosition()` và `PTryMove()` trong tệp [`p_map.c`](L263) của mã nguồn Doom.

Để đơn giản hóa việc dựng màn cho quái vật, chúng tôi thường khuyên dùng:

* *Kích thước hành lang tối thiểu:* rộng 128 x cao 128, chủ yếu dựng vuông góc 90 độ cho thẳng hàng với lưới và thỉnh thoảng thêm góc 45 độ.
* *Kích thước bậc cầu thang*: cao 16 x sâu 64 (độ dốc 15 độ, tỷ lệ 1:4) hoặc cao 8 x sâu 32.

#### Chiến đấu của quái vật

Quái vật sẽ tung đòn cận chiến khi cách mục tiêu trong phạm vi 64 đơn vị, riêng Revenant sẽ cố tung đòn cận chiến ngay từ khoảng cách 196 đơn vị dù mục tiêu còn ở quá xa. Nếu xa hơn 64 đơn vị, những quái vật có đòn tầm xa sẽ càng dễ ra đòn hơn khi tiến gần người chơi, lên đến khoảng cách tối đa là 2048 đơn vị. Tuy nhiên, Arch-vile sở hữu đòn đánh tầm xa đặc biệt nguy hiểm, nên nó chỉ tấn công trong phạm vi 896 đơn vị.

Khi bị bắn trúng, quái vật có một tỷ lệ ngẫu nhiên bị khựng lại trong [trạng thái đau (pain state) ](L264)-- các vũ khí có tốc độ bắn nhanh (chaingun, plasma gun) hoặc bắn ra nhiều viên đạn (shotgun, super shotgun) đặc biệt hiệu quả trong việc gây choáng liên tục (stunlock) và ngắt đòn tấn công của chúng.

   *Để tìm hiểu sâu hơn nhiều về hành vi quái vật và cách gỡ lỗi, hãy xem* [*"Monster behavior" trên The Doom Wiki*](L265)*.*

### Quái vật trong Doom 1

<table><thead><tr><th>Quái vật</th><th width="93">Máu</th><th width="125">Tỷ lệ khựng</th><th>Kích thước hành lang tối thiểu (r x c)</th><th>Độ sâu bậc tối thiểu (bậc cao 24u)</th></tr></thead><tbody><tr><td>Người chơi</td><td>100</td><td>--</td><td>33 x 58</td><td>1</td></tr><tr><td><a href="https://doomwiki.org/wiki/Zombieman">Zombieman</a> (lính trooper)</td><td>20</td><td>80%</td><td>42 x 58</td><td>33</td></tr><tr><td><a href="https://doomwiki.org/wiki/Shotgun_guy">Sergeant</a> (lính shotgun)</td><td>30</td><td>68%</td><td>42 x 58</td><td>33</td></tr><tr><td><a href="https://doomwiki.org/wiki/Imp">Imp</a> (quỷ ném cầu lửa)</td><td>60</td><td>80%</td><td>42 x 58</td><td>33</td></tr><tr><td><a href="https://doomwiki.org/wiki/Lost_soul">Lost Soul</a> (đầu lâu bay)</td><td>100</td><td>100%</td><td>34 x 58</td><td>--</td></tr><tr><td><a href="https://doomwiki.org/wiki/Demon">Demon</a> / <a href="https://doomwiki.org/wiki/Spectre">Spectre</a> (lợn chạy nhanh)</td><td>150</td><td>71%</td><td>62 x 58</td><td>51</td></tr><tr><td><a href="https://doomwiki.org/wiki/Cacodemon">Cacodemon</a> (quái bay cỡ lớn)</td><td>400</td><td>50%</td><td>64 x 58</td><td>--</td></tr><tr><td><a href="https://doomwiki.org/wiki/Baron_of_Hell">Baron of Hell</a> (dê cơ bắp)</td><td>1000</td><td>17%</td><td>50 x 66</td><td>41</td></tr><tr><td><a href="https://doomwiki.org/wiki/Spiderdemon">Spiderdemon</a> (trùm)</td><td>3000</td><td>13%</td><td>258 x 102</td><td>254?</td></tr><tr><td><a href="https://doomwiki.org/wiki/Cyberdemon">Cyberdemon</a> (trùm cuối)</td><td>4000 (+50% kháng tên lửa)</td><td>5%</td><td>82 x 112</td><td>74?</td></tr></tbody></table>

### Quái vật trong Doom 2

Doom 2 bao gồm toàn bộ quái vật của Doom 1, và bổ sung thêm nhiều quái vật tầm trung được thiết kế để trụ lâu hơn và tương tác với các quái vật khác.

<table><thead><tr><th>Quái vật</th><th width="88">Máu</th><th width="122">Tỷ lệ khựng</th><th width="185">Kích thước hành lang tối thiểu (r x c)</th><th>Độ sâu bậc tối thiểu (bậc cao 24u)</th></tr></thead><tbody><tr><td><a href="https://doomwiki.org/wiki/Heavy_weapon_dude">Heavy weapon dude</a> (lính chaingun)</td><td>70</td><td>68%</td><td>42 x 58</td><td>33</td></tr><tr><td><a href="https://doomwiki.org/wiki/Revenant">Revenant</a> (bộ xương bắn tên lửa)</td><td>300</td><td>40%</td><td>42 x 58</td><td>33</td></tr><tr><td><a href="https://doomwiki.org/wiki/Mancubus">Pain Elemental</a> (quái bay cỡ lớn, spawn Lost Soul)</td><td>400</td><td>50%</td><td>64 x 58</td><td>--</td></tr><tr><td><a href="https://doomwiki.org/wiki/Arachnotron">Arachnotron</a> (spiderdemon con)</td><td>500</td><td>50%</td><td>130 x 66</td><td>124?</td></tr><tr><td><a href="https://doomwiki.org/wiki/Hell_knight">Hell Knight</a> (Baron of Hell bản yếu hơn)</td><td>500</td><td>17%</td><td>50 x 66</td><td>41</td></tr><tr><td><a href="https://doomwiki.org/wiki/Mancubus">Mancubus</a> (quái phun lửa cỡ lớn)</td><td>600</td><td>31%</td><td>98 x 66</td><td>90?</td></tr><tr><td><a href="https://doomwiki.org/wiki/Arch-vile">Arch-vile</a> (zombie gọi lửa, hồi sinh quái vật)</td><td>700</td><td>3%</td><td>42 x 58</td><td>33</td></tr></tbody></table>

### Phân tích thiết kế quái vật trong Doom

Một thành viên có tầm ảnh hưởng trên diễn đàn Doomworld tên là Linguica đưa ra những góc nhìn thiết kế rất hữu ích về quái vật trong Doom:

> *... Quái vật trong Doom 2 thật sự tuyệt vời. Hầu như tất cả chúng đều nâng tầm gameplay dọc theo một hoặc nhiều trục trong ba trục sau:*
>
> * ***nhận thức thời gian** - chuyện gì đang xảy ra mà tôi phải xử lý ngay lập tức?* 
> * ***nhận thức không gian cận kề** - có gì đang ở ngay sát cạnh tôi lúc này?* 
> * ***nhận thức không gian tổng thể** - bố cục (layout) kiến trúc, như tường, công trình, v.v., trong khu vực tôi đang đứng ra sao?* 
>
> *Kẻ địch trong Doom 1 được thiết kế bởi những người mà ngày nay chúng ta sẽ coi là tay mơ FPS, những người thấy chỉ riêng việc di chuyển cơ bản và né đòn đã đủ thử thách rồi, không cần quái vật làm mọi thứ khó thêm nữa. Tuy nhiên, với tư cách một người chơi FPS lão luyện hơn, bạn thực sự gặp phải những bài toán chiến thuật nào khi đánh nhau với chúng? Ngoài việc bị dồn vào ngõ cụt, gần như chẳng có gì ngăn được bạn thả diều (kite) đám quái vật Doom vô thời hạn mà chẳng tốn mấy sức. Vấn đề duy nhất bạn có thể gặp là bị đám lính shotgun rỉa máu dần dần (lính trooper thì còn chẳng đáng nhắc tới) hoặc dính sát thương nổ lan từ tên lửa của Cyberdemon (ở đây tôi không tính Spiderdemon là kẻ địch "bình thường", cơ mà trên thực tế nó cũng chỉ là một thằng lính shotgun khổng lồ bắn liên thanh thôi, nên kệ đi).*
>
> *Giờ hãy nhìn sang dàn quái vật mới của Doom 2 và xem chúng mang lại những gì:* 
>
> * ***Chaingunner** là một kẻ địch "cấp thấp" mà ngay cả người chơi lão luyện cũng phải dè chừng, bởi nhất là khi đi theo bầy, chúng có thể nghiền nát bạn cực nhanh. Có yếu tố **nhận thức thời gian** ở đây vì nếu bạn không xử lý chúng sớm, lượng máu của bạn sẽ tụt thê thảm. Ngoài ra còn có yếu tố **nhận thức không gian tổng thể** trong trường hợp bạn cần rút lui nấp sau vật che chắn.*
> * *Những quả cầu lửa bắn lệch hướng của **Mancubus** khiến bạn không thể cứ vô tư chạy ngang né đạn được nữa mà phải thực sự để mắt tới chúng, kẻo tự đâm đầu vào cầu lửa. Điều này tác động trực tiếp đến **nhận thức không gian cận kề** của bạn. (Bạn đã học được "điệu nhảy Mancubus" lách trái-phải-giữa chưa? Nếu rồi thì chúc mừng nhé, game đã dạy cho bạn một hành vi mới đấy.)*
> * *Đạn plasma bắn liên thanh của **Arachnotron** cũng đòi hỏi **nhận thức không gian cận kề** vì nếu bạn cứ chạy lách qua lại, bạn phải coi chừng đừng "cắt ngang luồng đạn" mà ăn đạn oan. Bạn có nghĩ là ngẫu nhiên khi Mancubus và Arachnotron được giới thiệu nối tiếp nhau ngay trong cùng một level (màn chơi), mà lại chẳng có kẻ địch nào khác không? Tôi thì không nghĩ vậy. Cả hai kẻ địch đều buộc bạn phải làm nhiều hơn chiêu bài kinh điển của Doom 1 là lách nhẹ né một quả cầu lửa đơn lẻ. Game đang nhắn nhủ bạn rằng, phòng khi bạn chưa nhận ra, cách chơi cũ không còn ăn thua nữa đâu.*
> * ***Pain Elemental** đúng là một kẻ địch cực kỳ phiền phức, phải công nhận thế, nhưng nó tồn tại hoàn toàn là để thử thách **nhận thức thời gian** của bạn - nó thậm chí còn chẳng thể tự làm bạn bị thương! Mức độ nguy hiểm của nó tỷ lệ thuận với việc bạn để nó sống nhởn nhơ bao lâu.*
> * *Tên lửa tầm nhiệt của **Revenant**, một lần nữa, khiến bạn không thể cứ vô tư chạy ngang né đạn mà phải thực sự để ý chúng, tức là đòi hỏi nhận thức không gian cận kề, đồng thời bạn cũng phải nhớ vị trí các vật che chắn quanh đó để cắt đuôi quả cầu lửa đuổi theo mình, tức là đòi hỏi **nhận thức không gian tổng thể**. Thậm chí bạn còn có thể lập luận rằng nó liên quan đến **nhận thức thời gian**, bởi nếu để quá nhiều quả cầu lửa tầm nhiệt tích tụ lại, chúng có thể thổi bay bạn ngay lập tức. (Hoặc biết đâu là thổi bay một kẻ địch khác??)*
> * *Đòn gọi lửa của **Archvile** đòi hỏi cực mạnh cả **nhận thức không gian tổng thể** lẫn **nhận thức thời gian** - bạn phải biết vật che chắn ở đâu, và bạn phải chui vào đó ngay lập tức. Hơn nữa, hành vi phụ là hồi sinh kẻ địch đã chết của nó còn kéo theo thêm áp lực về **nhận thức thời gian** - nếu bạn bỏ mặc nó quá lâu, nó sẽ gọi sống dậy hết cả đám quái vật mà bạn đã vất vả tiêu diệt.*
> * ***Hell Knight** là kẻ địch mới duy nhất không làm game sâu sắc hơn về mặt chiến thuật theo bất kỳ trục nào trong số này. Nó đơn giản là một con Baron of Hell nhưng đỡ gây nhàm chán hơn khi giao chiến so với Baron thật. Dù vậy, điều này vẫn mang đến cho người làm map thêm một lựa chọn mới về việc khi nào và làm sao để dùng Baron, và đó là một điều tốt.*
>
> \-- Linguica vào [ngày 28 tháng 8 năm 2014 trong chủ đề "Doom 1 or Doom 2?" trên Doomworld](L266)

![biểu đồ Venn so sánh các thước đo "nhận thức" cho nhiều quái vật Doom 2 khác nhau; của Linguica ([qua Doomworld](L258))](IMG228)

## Kinh tế vật phẩm

### Vật phẩm nhặt đạn

<table><thead><tr><th width="133"> </th><th>Nhỏ</th><th>Lớn</th><th>Đạn mặc định</th><th>Quái rớt</th></tr></thead><tbody><tr><td><strong>Đạn thường (Bullets)</strong></td><td><a href="https://doomwiki.org/wiki/Clip">Clip</a> (10)</td><td><a href="https://doomwiki.org/wiki/Box_of_bullets">Box of bullets</a> (50)</td><td><a href="https://doomwiki.org/wiki/Pistol">Pistol</a>, <a href="https://doomwiki.org/wiki/Chaingun">chaingun</a> (20)</td><td>Zombieman (5, hoặc 10 ở độ khó Hard+)</td></tr><tr><td><strong>Đạn hoa cải (Shells)</strong></td><td><a href="https://doomwiki.org/wiki/4_shotgun_shells">4 shotgun shells</a> (4)</td><td><a href="https://doomwiki.org/wiki/Box_of_shotgun_shells">Box of shotgun shells</a> (20)</td><td><a href="https://doomwiki.org/wiki/Shotgun">Shotgun</a> (8), <a href="https://doomwiki.org/wiki/Super_shotgun">super shotgun</a> (8) (trong <a href="https://doomwiki.org/wiki/Doom_II">Doom II</a>)</td><td></td></tr><tr><td><strong>Tên lửa (Rockets)</strong></td><td><a href="https://doomwiki.org/wiki/Rocket">Rocket</a> (1)</td><td><a href="https://doomwiki.org/wiki/Box_of_rockets">Box of rockets</a> (5)</td><td><a href="https://doomwiki.org/wiki/Rocket_launcher">Rocket launcher</a> (2)</td><td></td></tr><tr><td><strong>Pin năng lượng (Cells)</strong></td><td><a href="https://doomwiki.org/wiki/Energy_cell_(Doom)">Energy cell</a> (20)</td><td><a href="https://doomwiki.org/wiki/Energy_cell_pack">Energy cell pack</a> (100)</td><td><a href="https://doomwiki.org/wiki/Plasma_rifle">Plasma rifle</a> (40), <a href="https://doomwiki.org/wiki/BFG9000">BFG9000</a> (40)</td><td></td></tr></tbody></table>

## Nguồn tham khảo

* Trang này sử dụng dữ liệu từ [The Doom Wiki](L267), theo giấy phép CC-BY-SA 4.0 International.
* [Map unit - The Doom Wiki](L268)
* [Doom Metrics](L269) của Scott Ampoker

<<<PAGE process/blockout/metrics/quake.md>>>
# Kích thước chuẩn (metrics) trong Quake

kích thước và tốc độ người chơi, chỉ số máu và sát thương, các kích thước và số đo công trình phổ biến để thiết kế map Quake 1 chơi đơn (singleplayer)

Dưới đây là một số chỉ số và con số gameplay cốt lõi hữu ích cho level design trong Quake 1. 

Đôi khi các bản mod phổ biến sẽ hình thành nên những chuẩn mực thiết kế mới trong cộng đồng. Suy cho cùng, cũng đã hơn 25 năm kể từ khi Quake ra mắt vào năm 1996 rồi. Chúng tôi có ghi chú các điểm khác biệt so với bản Quake thương mại gốc không mod ("Vanilla Quake").

 *Để biết thêm về kích thước chuẩn là gì và tại sao chúng hữu ích, hãy xem* [*Kích thước chuẩn (Metrics)*](L25)*.*

    *Để xem thật nhiều thông tin và liên kết dành riêng cho Quake, hãy xem* [*Tài nguyên Quake*](L271)*.*

![ảnh chụp màn hình Quake 1 của id Software, gần giống với diện mạo của nó hồi năm 1996](IMG233)
