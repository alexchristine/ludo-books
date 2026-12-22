=== FILE ldb-51 ===
<<<PAGE appendix/resources/quake.md>>>
# Tài nguyên cho Quake

Model, texture, âm thanh, hướng dẫn và các liên kết khác cho việc làm map và mod Quake

## Tải Quake Level Design Starter Kit

Hãy tải [**Quake Level Design Starter Kit**](L537) **(chỉ dành cho Windows và Linux)** của Jonathan Linat, bộ công cụ tổng hợp rất nhiều công cụ và tài nguyên (asset) được khuyến nghị để làm map chơi đơn (single player) cho Quake 1, tất cả gom gọn trong một gói tiện lợi. Đây là cách dễ nhất để bắt đầu.

![](IMG419)

## Cộng đồng

Nếu bạn hứng thú với việc làm map và mod Quake, **chúng tôi đặc biệt khuyên bạn nên tham gia một cộng đồng Quake.** Đó là cách học tốt nhất! Những người có kinh nghiệm có thể hỗ trợ kỹ thuật, cho lời khuyên và góp ý cho tác phẩm của bạn. Thậm chí có những người đã mod Quake hơn 20 năm rồi.

* [Quake Mapping Discord](L538) là trung tâm giao lưu công khai lớn nhất, thân thiện với người mới, thường xuyên có các đợt design jam chơi đơn và cơ hội kết nối cộng đồng
  * Với Quake 2, hãy thử [Map-Center discord](L539).
  * Với Quake nhiều người chơi (multiplayer), hãy thử [QuakeWorld.nu](L540) và [Quake.World discord](L541).
* [Slipseer](L542) là một trung tâm mới dành cho mapper-modder chơi đơn với các bản tải về, asset và dịch vụ lưu trữ file miễn phí.
* [Quaddicted](L543) là kho lưu trữ map chơi đơn chính của Quake, hiện đang trong quá trình tái xây dựng toàn diện (tính đến năm 2024).
* [Func\_msgboard](L544) là diễn đàn web về level design cho Quake tồn tại lâu đời nhất, nhưng có lẽ không thân thiện với người mới bằng QM Discord hay Slipseer
* [The QuakeCast](L545) là chuỗi podcast dài kỳ nơi David "dumptruck\_ds" Spell phỏng vấn nhiều thành viên cộng đồng Quake khác nhau và bàn về các bản phát hành mới

{% embed url="<https://www.youtube.com/watch?v=ARsN0xldnys>" %}
Video YouTube nhúng của ["Quake 2022 Community Preview"](L546) do dumptruck\_ds dựng
{% endembed %}

## Làm map (Mapping)

### Cách làm map Quake

* tải trình biên tập level **TrenchBroom** (đã có sẵn trong Level Design Starter Kit ở liên kết phía trên)
  * [thêm thông tin và lời khuyên cho TB](L184)
  * [trang tải chính thức](L506)
* hầu hết mọi người bắt đầu với [loạt video hướng dẫn của David "dumptruck\_ds" Spell ](L547)[(danh sách phát đầy đủ)](L548)
* hoặc bắt đầu với [bài hướng dẫn dạng văn bản của Andrew Yoder ](L549)(bao gồm thiết lập cơ bản + dựng căn phòng đầu tiên của bạn)
* sau khi đã nắm vững những điều cơ bản, hãy xem [loạt video hướng dẫn Quake Builder](L550) của MarkieMusic

     *để xem các thông số đo đạc map hữu ích, chỉ số chiến đấu và lời khuyên thiết kế, xem* [*Kích thước chuẩn (metrics) cho Quake*](L110)

     *để biết thêm về việc phát hành map và mod, xem* [*Cách đóng gói một map/mod Quake*](L551)*.*

{% embed url="<https://www.youtube.com/watch?v=gONePWocbqA>" %}
Video YouTube nhúng cho ["Quake Mapping: TrenchBroom 2 Quickstart"](L509) của dumptruck\_ds
{% endembed %}

### Tài liệu nên đọc

Sau khi bạn đã nắm các kiến thức cơ bản về xây dựng map và cảm thấy khá thoải mái với trình biên tập, hãy tìm hiểu những mẫu thiết kế và kỹ thuật dựng phức tạp hơn:

* ["How to Make Rooms Look Good"](L552) (2001) về kiến trúc trong Quake của Xenon
* ["Curve tutorial"](L553) (200x) về cách dựng "đường cong CZG" của Christian Grawert
  * [video "Mapping for Quake: Advanced Curves" phần 1](L554) + [phần 2](L555) của David Spell
  * ["Trenchbroom and Quake: Curved Tunnel"](L556) của MarkieMusic
* ["The Door Problem of Combat Design"](L111) (2019) của Andrew Yoder là một bài nhập môn vững chắc về cách tinh chỉnh các [encounter (trận chạm trán)](L7) trong Quake
  * ["Balancing Skill Levels for Quake"](L270) (2024) của Lunaran là tài liệu vỡ lòng hay về các mẫu thiết kế đặt vật phẩm / di chuyển
* [Các tweet #quake #leveldesign của Chris Holden](L557)
* Chuỗi bài ["Quake Renaissance"](L558) (2021) về văn hóa Quake của Robert Yang
  * [phần 1 ](L559)(lịch sử ngành của id Software)
  * [phần 2](L560) (nhập môn 25 năm lịch sử mod Quake)
  * [phần 3](L561) (hướng dẫn về văn hóa người chơi Quake + các bản mod nổi tiếng nên chơi)
* [Bal's Quake Mapping Tips & Tricks ](L498)(2022) của Benoit "Bal" Stordeur là tài liệu cực kỳ cần đọc về các kỹ thuật dựng hình Trenchbroom trình độ trung cấp / nâng cao.

 *để biết thêm về tầm ảnh hưởng của Quake đối với level design, xem* [*Lịch sử của level designer*](L2)

![sơ đồ lý thuyết kiểm soát map từ ["The Door Problem of Combat Design"](L111) (2019) của Andrew Yoder](IMG414)

![biểu đồ các thiết lập độ suy giảm ánh sáng (light falloff) khác nhau cho Quake 1; bạn sẽ dùng từng thiết lập ánh sáng khi nào và ở đâu?](IMG415)

### Biên dịch (compile) map Quake

Để chơi được map Quake, bạn phải **biên dịch (compile)** (bake, đóng gói) file .MAP có thể chỉnh sửa thành file .BSP đã tối ưu hóa để chơi. Bạn sẽ cần cả bộ công cụ biên dịch lẫn giao diện đồ họa người dùng (GUI).

* **Công cụ biên dịch:** [**EricW Tools**](L562) (đã có sẵn trong Quake Level Design Starter Kit)
  * `qbsp.exe` dựng lưới 3D + phát hiện lỗi "rò rỉ" (leak) ([video hướng dẫn: cách sửa lỗi leak](L563))
  * `vis.exe` tính toán [lược bỏ khuất PVS (PVS occlusion culling)](L564) để tối ưu hiệu năng map
  * `light.exe` bake bản đồ ánh sáng (lightmap) và bóng đổ, tạo ra [ánh sáng (lighting)](L9)
    * **RẤT KHUYẾN NGHỊ xem** [**các ví dụ về light.exe**](L535) **+** [**tài liệu light.exe**](L565)
* **GUI cho trình biên dịch:** chọn một trong hai là [**cửa sổ biên dịch tích hợp sẵn của TrenchBroom**](L566) hoặc [**Necro's Compiling GUI**](L567) (cả hai cũng đều đã có sẵn trong bộ kit)

![ví dụ thiết lập ánh sáng dội (bounce lighting) trong Quake từ [tài liệu light.exe](L535) của EricW; map là ad_azad của mfx](IMG416)

### File nguồn map mẫu

* nhiều bản mod đóng gói kèm file nguồn .MAP trong bản phát hành công khai, cứ tìm trong thư mục mod là thấy
* **`trenchbroom_quake_map_source.zip`** [(tải về 4.5 mb)](L568) là bộ sưu tập các file nguồn .MAP gốc của Quake 1 ([do John Romero phát hành năm 2006](L569)) nhưng đã được chuyển đổi sang định dạng file hiện đại (tương thích TrenchBroom) + sửa các tham chiếu texture (kèm Quake101.wad đóng gói lại), nhờ công của Atul "toolness" Varma

{% file src="/files/kFk1eoO0TE1qainz4BK2" %}
link tải dự phòng của "Trenchbroom Quake Map Source" bởi Atul 'toolness' Varma, truy cập lần cuối ngày 13 tháng 1 năm 2022
{% endfile %}

     *để biết thêm về việc phân tích cú pháp (parse) và làm việc với file .MAP bằng code, xem* [*Định dạng file .MAP*](L499)

![ảnh GIF động hành lang lối vào trong map E1M1 "The Slipgate Complex" của John Romero, cho Quake 1 (1996)](IMG420)

## Engine / source port

Để chơi Quake (và chơi thử (playtest) map hoặc mod của chính bạn), bạn cần một **source port** -- một engine Quake "chuyển hệ" (port) mã nguồn engine gốc năm 1996 và bổ sung thêm nhiều tính năng mới / khả năng tương thích.

*Chúng tôi chỉ liệt kê các source port mã nguồn mở miễn phí đang được phát triển tích cực. (*[*xem danh sách đầy đủ các source port trên QuakeWiki.org*](L570)*)*

<table><thead><tr><th width="150">Source port</th><th>Mô tả</th></tr></thead><tbody><tr><td><a href="https://github.com/andrei-drexler/ironwail"><strong>Ironwail</strong></a></td><td>engine tiêu chuẩn hiện tại của cộng đồng cho chơi đơn; <strong>được đóng gói sẵn trong Quake Level Design Starter Kit</strong></td></tr><tr><td><a href="https://triptohell.info/moodles/qss/"><strong>Quakespasm-Spiked</strong></a></td><td>engine tiêu chuẩn trước đây của cộng đồng cho chơi đơn</td></tr><tr><td><a href="https://fte.triptohell.info/">FTE</a></td><td>nhiều tính năng + khả năng tương thích rộng vượt ra ngoài các định dạng file của Quake 1, phù hợp để làm game độc lập</td></tr><tr><td><a href="https://www.nquake.com/">nQuake</a></td><td>gói Quake nhiều người chơi ("QuakeWorld") phổ biến nhưng thiếu nhiều tính năng chơi đơn / đồ họa</td></tr></tbody></table>

![ảnh GIF động lối vào level trong e4m2 "The Tower of Despair" của Sandy Petersen, cho Quake 1 (1996)](IMG421)

## Asset / texture

Trong văn hóa mod Quake, việc trích xuất (rip) model, âm thanh và texture từ map và mod khác nhìn chung được xem là bình thường và có thể chấp nhận được, miễn là bạn **ghi nhận công lao (credit) của tác giả gốc**.

Tuy nhiên, nếu bạn trích xuất texture và asset từ một file .BSP, thường thì bạn chỉ lấy được một phần không đầy đủ của cả bộ kit. Khả năng cao là sẽ khó sử dụng. Trong những trường hợp này (ví dụ như bộ Makkon) **bạn nên tìm các bản phát hành texture công khai chính thức đầy đủ thì hơn.**

### File WAD texture

Các bộ sưu tập texture của Quake được lưu trong file .WAD. Để dùng texture trong một level (màn chơi), hãy tải một file .WAD rồi thêm đường dẫn WAD vào file .MAP bằng trình biên tập level. *(Lưu ý: cái này không giống WAD của Doom. WAD của Quake chỉ dùng cho texture của map.)*

Khi biên dịch một map thành file .BSP có thể chơi được, tất cả texture được sử dụng sẽ tự động được nhúng trực tiếp vào bên trong file .WAD. Bạn có thể trích xuất texture từ các map đã biên dịch bằng một công cụ như [BSP2WAD](L571).

* [Prototype WAD](L572) của Khreathor rất hữu ích cho việc dựng blockout (khối thô) và làm nguyên mẫu (prototyping).
* [Quake101 WAD](L573) chứa toàn bộ texture của Quake trong một bộ sưu tập duy nhất, hoặc bạn có thể chỉ tải [những texture được dùng cho từng map](L574) nếu muốn bám sát hoàn toàn một chủ đề truyền thống.
* [Knave](L575) là bộ texture chủ đề thư viện thời trung cổ của Kell
* [Makkon](L576) là bộ texture phổ biến nhất hiện nay được sử dụng trong các map Quake cộng đồng

#### Kho lưu trữ WAD texture

* [Quaddicted WAD archive](L577) chứa rất nhiều file .WAD nhưng cách sắp xếp hơi lộn xộn.
* [Quaketastic](L578) cũng có một đống file WAD lộn xộn tương tự
* [Slipseer](L579) có một kho file WAD nhỏ nhưng đang phát triển và được sắp xếp ngăn nắp hơn

![texture mẫu từ [WAD texture "Koohoo"](L536) của Vondur; map ví dụ là Ambulatory của Chris Holden](IMG417)

### Công cụ WAD

* Các công cụ tạo / chỉnh sửa WAD phổ biến nhất là [TexMex](L580) và [Wally](L581), giúp bạn duyệt file WAD và chuyển đổi texture dễ dàng.
* Nếu bạn định chỉnh sửa WAD thường xuyên, bạn có thể tự động hóa quy trình dựng WAD theo lô qua giao diện dòng lệnh (CLI) bằng [qpakman](L582).
* Dùng TexMex hoặc [BSP2WAD](L583) để trích xuất texture từ file map .BSP đã biên dịch
* Đưa texture về bảng màu (palletize) cho khớp với bảng 256 màu cố định của Quake khá là rắc rối, vì một số màu được dành riêng làm màu "fullbright" (tự phát sáng). Có thể bạn cũng sẽ cần công cụ ["defullbright"](L584) của EricW để loại bỏ các điểm ảnh fullbright này.

![hình ảnh công cụ WAD Wally, ảnh chụp màn hình bởi Valve Developer Union](IMG418)

### Skybox

Quake có hai hệ thống bầu trời khác nhau. Hệ thống bầu trời gốc năm 1996 là một texture gồm hai lớp trượt thị sai (parallax) chồng lên nhau. Các engine Quake mới hơn hỗ trợ loại skybox kiểu cubemap tiêu chuẩn hơn, gồm 6 texture .TGA tĩnh, mỗi texture tương ứng với một mặt của skybox.

* <https://www.quaddicted.com/webarchive/kell.quaddicted.com/skyboxes.html>
* <https://lvlworld.com/review/Quake%203%20Arena%20skybox%20collection>
* <http://www.simonoc.com/pages/artwork.htm>
* <https://www.slipseer.com/index.php?resources/makkon-skyboxes.139/>

![ảnh chụp màn hình map trung tâm (hub) khoa học viễn tưởng trong mod Alkaline của Quake, với texture của Makkon](IMG422)

## Mod / dev kit

Mod bổ sung thêm chức năng và tính năng mới để các mapper sử dụng trong level của mình. Dưới đây là những bản mod và bộ công cụ Quake phổ biến được các mapper chơi đơn của Quake sử dụng.

{% hint style="info" %}
Khi bạn phát hành map hoặc mod của mình, **hãy đóng gói kèm các file mod lõi chung với map** để tạo thành một file .ZIP khép kín không phụ thuộc bên ngoài. Ví dụ: nếu bạn làm mod dựa trên Copper thì bạn nên đính kèm các file mod Copper trong file ZIP. Những bản mod lớn thường có các *"dev kit"* rút gọn để bạn dùng, vốn chỉ chứa các file mod lõi.
{% endhint %}

### Arcane Dimensions

[Arcane Dimensions](L585) là một bản mod / bộ công cụ gần đây rất được ưa chuộng, bổ sung nhiều quái vật và tính năng mới.

1. cài đặt phiên bản Arcane Dimensions mới nhất ([v1.81](L274) tính đến tháng 1 năm 2022)\
   nếu bạn muốn làm mod riêng dựa trên AD, hãy lấy bản dev kit rút gọn thay thế
2. thêm thư mục mod `/ad/` và `ad_1_8.fgd` vào trình biên tập map của bạn
3. đọc file `ad_v1_80_documentation.txt` đi kèm để biết thông tin và lời khuyên
4. mở các [map thử nghiệm mẫu](L586) trong trình biên tập để học cách sử dụng các hệ thống mới
5. [mã nguồn QuakeC của Arcane Dimensions có sẵn trên GitHub](L587)

{% file src="/files/z6DfFU2Syof7ojyTfUsg" %}
link tải dự phòng file TXT tài liệu Arcane Dimensions v1.81, truy cập lần cuối ngày 14 tháng 1 năm 2022
{% endfile %}

### Alkaline

[Alkaline](L588) là một bản mod / bộ công cụ gần đây theo chủ đề "căn cứ" ("base"), bổ sung quái vật và vũ khí mang phong cách khoa học viễn tưởng.

1. cài đặt [phiên bản Alkaline mới nhất](L588) (có sẵn dev kit tối giản)
2. thêm thư mục mod `/alkaline/` và `alkaline.fgd` vào trình biên tập map của bạn
3. đọc cẩm nang làm map Alkaline trong file `docs.html` đi kèm

### Copper

[Copper](L273) là một bản mod "tinh chỉnh" theo hướng tối giản, cân bằng lại gameplay Quake gốc (vanilla) và thêm các tính năng cải thiện trải nghiệm làm việc (quality-of-life) cho mapper. Nó rất hợp để tạo cảm giác "vanilla+" mà không dính mấy lỗi của bản gốc.

1. cài đặt [phiên bản Copper mới nhất](L589)
2. thêm thư mục mod `/copper/` và `copper.fgd` vào trình biên tập map của bạn
3. đọc [tài liệu Copper - Ghi chú làm map chính thức](L590) để biết thông tin và lời khuyên

### Progs\_dump

[Progs\_dump](L591) là một bản mod dev kit gần đây bổ sung nhiều tính năng mới cho mapper, nhưng không thêm quái vật hay vũ khí mới nào cả, về cơ bản vẫn giữ nguyên gameplay Quake bản gốc.

Tuy nhiên, vì nó mở ra quá nhiều chức năng, các mapper hoàn toàn có thể thêm một số tính năng game mới mà không cần viết code bằng QuakeC.

* [progs\_dump\_manual\_200.pdf](L592)
* [chuỗi video hướng dẫn progs\_dump chính thức](L593)
* [mã nguồn QuakeC của progs\_dump có sẵn trên GitHub](L594)

### Chế độ Horde (bản tái phát hành 2021)

Để làm map cho chế độ "Horde" mới được thêm vào bản tái phát hành Quake 2021:

1. tải file .FGD đặc biệt của chế độ Horde và nạp vào trình biên tập map của bạn
2. trong trình biên tập, thêm một thực thể (entity) `horde_manager` duy nhất, đây là bộ não của chế độ horde
3. trong trình biên tập, thêm các thực thể `info_monster_start` tại những nơi bạn muốn quái vật xuất hiện. Bạn cũng có thể bật/tắt `info_monster_start`, giúp bạn làm các cơ chế tiến trình (progression).

{% file src="/files/wVCotGZdoFYYWrTeh2kF" %}
link tải dự phòng file .FGD Quake của MachineGames để làm map Horde, truy cập lần cuối ngày 13 tháng 1 năm 2022
{% endfile %}

Xem file nguồn .MAP mẫu của chế độ Horde để biết cách dùng:

{% file src="/files/BWQQdE8rpWSNFfQUsUqZ" %}
link tải dự phòng file nguồn .MAP mẫu cho chế độ horde, truy cập lần cuối ngày 13 tháng 1 năm 2022
{% endfile %}

![ảnh chụp màn hình từ map hub trong mod Arcane Dimensions của Quake, bởi Simon 'sock' O'Callaghan và cộng sự](IMG423)

## Dựng model (Modeling)

     *để xem danh sách các công cụ mỹ thuật 3D, xem* [*Công cụ*](L595)

Để tạo quái vật, vũ khí, vật phẩm hoặc đạo cụ (prop) tùy chỉnh, bạn phải xuất ra một model 3D.

Các model Quake gốc được lưu dưới dạng file **.MDL** trong thư mục con tên `/progs/`. Định dạng MDL phản ánh giới hạn bộ nhớ của máy tính PC năm 1996:

* Số tam giác tối đa: 2048; số đỉnh tối đa: 1024
* Texture: bảng màu 8-bit; số UV tối đa: 1024
* Số khung hình hoạt ảnh đỉnh (vertex animation) tối đa: 256 ở 10 FPS

    *để biết thêm thông tin về định dạng file MDL và cách phân tích cú pháp, xem* [*Đặc tả định dạng file Quake MDL*](L596)

Bản tái phát hành năm 2021, cũng như các engine mới hơn do người hâm mộ làm, đã bổ sung hỗ trợ cho định dạng file hiện đại hơn nhiều là [**MD5 (định dạng Doom 3)**](L597) với giới hạn bộ nhớ cao hơn nhiều và hỗ trợ hoạt ảnh khung xương (skeletal animation).

* Dữ liệu model được lưu trong file `.md5mesh`
* Hoạt ảnh được lưu trong file `.md5anim`; có thể nạp nhiều file .md5anim cho một model
* Texture là file `.tga`, liên kết bằng file định nghĩa vật liệu `.mtr`
* hoạt động trên engine bản tái phát hành 2021 ("KexQuake"), Quakespasm-Spiked và FTE

### Quake MDL

Tải [trình nhập / xuất Quake MDL cho Blender v2.8+](L598) của Taniwha, Khreathor và Jazzmickle.

* xem tài liệu về [cài đặt](L599), [thiết lập cảnh (scene setup)](L600), [thiết lập vật liệu (material setup)](L601) và [ghi chú về hoạt ảnh (animation notes)](L602)
* ["MDL for Blender 2.8 - Common Problems, Quirks, and Solutions" (11:03)](L603) của Fairweather

{% file src="/files/tmchqjw34bGAcS4jG1Mk" %}
link tải dự phòng file plugin Quake MDL cho Blender v2.8, truy cập lần cuối ngày 13 tháng 1 năm 2022
{% endfile %}

Fairweather đã làm một loạt video hướng dẫn nhập môn rất hay về cách dùng Blender để dựng model cho Quake, không đòi hỏi kinh nghiệm Blender hay 3D trước đó:

* [Dựng model cho Quake - Phần 1 - Giao diện và Điều hướng cơ bản (8m 44s)](L604)
* [Dựng model cho Quake - Phần 2 - Cơ bản về dựng lưới đa giác (15m 10s)](L605)
* [Dựng model cho Quake - Phần 3 - Tạo lưới (Mesh) (12m 27s)](L606)
* [Dựng model cho Quake - Phần 4 - Trải UV (UV Mapping) (20m 04s)](L607)
* [Dựng model cho Quake - Phần 5 - Vẽ texture và Xuất file (11m 56s)](L608)

<div align="center"><img src="https://1666186240-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2F-LtVT8pJjInrrHVCovzy%2Fuploads%2FH4FqUbkXBu0dzPBuDF1t%2FLDB_Quake_MDL_Blender.jpg?alt=media&token=dbc68f4f-232c-4027-8b01-f8c806ec546f" alt="chỉnh sửa file MDL nhân vật người chơi &#x22;Ranger&#x22; của Quake trong Blender"></div>

### Quake MD5

Tải [Trình nhập/xuất MD5 cho Blender 2.80+](L609) của KozGit.

* hãy đọc kỹ tài liệu hướng dẫn, nó hơi phức tạp một chút
* cộng đồng vẫn đang tìm ra quy trình / phương pháp tối ưu nhất... hãy đặt câu hỏi và chia sẻ ghi chú trong kênh #modeling-and-texturing của QM Discord

## Lập trình (Coding)

Mã nguồn game Quake được viết bằng một ngôn ngữ lập trình đặc biệt gọi là QuakeC. Nó có rất nhiều điểm kỳ quặc mang tính lịch sử và có thể hơi khoai lúc mới học, nhưng một khi đã thông suốt rồi thì khá là vui.

#### **Tài liệu và hướng dẫn QuakeC**

* <http://www.cataboligne.org/extra/qcmanual.html>
* <http://pages.cs.wisc.edu/~jeremyp/quake/quakec/quakec.pdf>
* <http://www.insideqc.com/qctut/>
* <https://quakewiki.org/wiki/QuakeC_basics>
* <https://quakewiki.org/wiki/QuakeC_tutorials>

#### **Các dự án QuakeC mẫu**

* Mã nguồn Quake v1.06 gốc **"sạch và đã sửa lỗi"** ("clean and fixed"): <https://github.com/Jason2Brownlee/CleanFixedQuakeC>
  * hữu ích để làm nền cho một bản mod phong cách vanilla
* Mã nguồn bộ công cụ làm map **progs\_dump**: <https://github.com/dumptruckDS/progs_dump_qc/>
* Mã nguồn **bản tái phát hành 2021 chính thức**: <https://github.com/id-Software/quake-rerelease-qc>

#### **Công cụ QuakeC**

Có một [tiện ích mở rộng QuakeC cho VS Code](L610) của Joshua Skelton.

FTEQCC có lẽ là trình biên dịch hiện đại nhất hiện có, với rất nhiều tùy chọn biên dịch và tính năng nâng cao. Bạn có thể chọn giữa bản GUI và bản dòng lệnh:

* [FTEQCC GUI (Win64)](L611)
* [FTEQCC (Win64)](L612)
* [Các tùy chọn tải về khác](L613)
* [Trang web FTEQCC kèm đầy đủ bản tải về và tài liệu](L614)
