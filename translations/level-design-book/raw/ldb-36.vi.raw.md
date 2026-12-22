=== FILE ldb-36 ===
<<<PAGE process/release.md>>>
# Phát hành

Cách lập tài liệu và phân phối một level (màn chơi)

Một khi đã làm bản mẫu, chơi thử (playtest) và trau chuốt xong level của mình, có lẽ bạn nên **phát hành** nó ra công chúng.

Bạn không cần phải hoàn thành 100% dự án thì mới được phát hành. Bạn có thể tung ra bản alpha / beta, hoặc thậm chí chỉ là một bản demo ngắn. Đừng chờ đến khi mọi thứ hoàn hảo tuyệt đối, bởi khả năng cao là sẽ chẳng bao giờ có thứ gì đủ hoàn hảo cả. Rất nhiều nhà thiết kế và nhà phát triển phát hành các dự án chưa hoàn thiện -- một số người thậm chí còn đem bán, và người chơi của họ vẫn mê tít!

Trên trang này, chúng tôi sẽ đề cập đến các nguyên tắc chung và thông lệ tốt nhất để giới thiệu công khai một custom level, gói map, bản mod hoặc dự án độc lập.

## Cách lập tài liệu cho một level

Để giới thiệu dự án của mình với người khác, đây là những thứ tối thiểu bạn cần:

* **Từ 3 ảnh chụp màn hình trong game trở lên** của **các khu vực chính** (không chụp mấy hành lang hay tủ đồ ngẫu nhiên)
  * độ phân giải tối thiểu 1920x1080
  * định dạng .JPG chất lượng cao (chất lượng \~80%+)
  * nếu có thể, hãy tắt các thành phần HUD / UI và AI của kẻ địch
  * đừng chụp mỗi một bức tường hay món đạo cụ đẹp mã; thay vào đó, mục tiêu của bạn là mang lại ấn tượng tổng thể về [bố cục (layout)](L3), [dòng chảy (flow)](L10), bầu không khí và [bố cục không gian](L26) chung
* **Video gameplay dài 2-10 phút** ghi lại cảnh level đang vận hành
  * độ phân giải tối thiểu 1280x720 ở tốc độ 30 fps
  * lược bỏ hết mấy màn hình chào (splash screen), màn hình giới thiệu, nhạc trailer, v.v.
  * hãy chơi một cách "bình thường", cho thấy một người chơi "trung bình" sẽ trải nghiệm level như thế nào
  * quay bằng [Open Broadcaster Studio (OBS)](L294), tải lên YouTube hoặc Vimeo
    * biên tập lại đoạn quay thì cũng hay nhưng không nhất thiết phải quan trọng
    * tùy chọn: lồng thêm phần bình luận âm thanh của riêng bạn về thiết kế như một bản âm thanh tùy chọn, điều này thể hiện sự lưu loát và kỹ năng giao tiếp với giảng viên hoặc nhà tuyển dụng tiềm năng
* **Đoạn mô tả 50-100 từ** về dự án
  * đặt cho nó một cái tên ngắn gọn, hay và dễ nhớ
  * chơi đơn (single player) hay nhiều người chơi (multiplayer)? chủ đề, cảm xúc, cơ chế cốt lõi là gì?
  * phạm vi (scope) thế nào? có bao nhiêu level, dự án này lớn cỡ nào?
  * danh sách ghi công (credits) của dự án, ai đã tham gia làm dự án này? tài nguyên (assets) lấy từ đâu?
* **Link tải xuống**
  * đối với khán giả là game thủ, bạn bắt buộc phải có phiên bản tương thích với Windows
  * nếu đó là một custom level / bản mod cho một game có Steam Workshop v.v., hãy dẫn link tới đó
  * nếu không, bạn có thể lưu trữ file trên một dịch vụ miễn phí như [itch.io](L370), [GameJolt](L371), hoặc [ModDB](L372)
    * **dùng định dạng .ZIP**... tránh các trình cài đặt .EXE hoặc những định dạng không phổ biến như .RAR hay .7Z, vốn kém tiếp cận hơn và đòi hỏi phần mềm chuyên dụng

TODO: Ảnh chụp màn hình tốt so với ảnh chụp màn hình tệ

### Tài liệu bổ sung cho portfolio

Nếu bạn đang chuẩn bị một portfolio level design với hy vọng xin được việc làm level designer, thì bạn có thể muốn chuẩn bị thêm một số tài liệu bổ sung:

* **Ảnh tổng quan map từ trên xuống (top-down) có ghi chú**
  * trong góc nhìn 3D của công cụ chỉnh sửa, hãy bay lên cao rồi nhìn thẳng xuống, chụp màn hình lại, sau đó mở ảnh trong một công cụ 2D và thêm nhãn chữ / ký hiệu đánh dấu
    * để chụp màn hình trên Windows: nhấn `Windows Key + Shift + S`, rồi kéo chọn một hình chữ nhật
    * để chụp màn hình trên MacOS: nhấn `Command + Shift + 4`, rồi kéo chọn một hình chữ nhật
  * đối với game chơi đơn: vẽ hoặc đánh số các điểm khác nhau dọc theo đường chính (critical path)
    * với các level thiên về chiến đấu, hãy chỉ ra vị trí đặt kẻ địch và các vị trí chiến lược
    * với các màn giải đố, hãy chỉ ra trình tự manh mối / các bước để giải câu đố
  * đối với game nhiều người chơi: đánh dấu vị trí spawn của người chơi, các điểm chiếm đóng, v.v.
* **Ảnh quá trình thực hiện**
  * trưng ra các bản vẽ bố cục, ảnh chụp màn hình blockout (khối thô)... hãy "cho thấy quá trình làm việc của bạn"
  * nhưng đừng tải lên quá nhiều, chỉ vài tấm đủ để chứng minh rằng bạn hiểu quy trình
  * nếu bản vẽ bố cục của bạn rối rắm / không thể hiểu nổi, tốt hơn hết là đừng đưa lên
* **Nhật ký phát triển (devlog) / phân tích dài 100 từ**
  * nhìn lại, điểm mạnh và điểm yếu chính của dự án này là gì?
  * dự án đã thay đổi ra sao theo thời gian? có buổi chơi thử hay câu chuyện nào thú vị không?
  * có level nào từ các game khác truyền cảm hứng cho cách tiếp cận của bạn không? tại sao lại là những level đó?
  * thể hiện rằng bạn biết tư duy và giao tiếp, nhưng đừng viết dài dòng quá
  * dẫn link tới bất kỳ bài báo đưa tin hay giải thưởng nào (nếu có)

Ngoài những thứ kể trên, hãy chắc chắn rằng bạn có kèm ảnh chụp màn hình, video gameplay và link tải xuống.

Nhiều khả năng là nhà tuyển dụng tiềm năng sẽ không tải xuống và chơi level của bạn đâu, trừ khi bạn vào tới vòng tuyển dụng cuối cùng -- nhưng link tải xuống vẫn rất quan trọng, vì nó cho thấy bạn biết cách hoàn thiện và phát hành một sản phẩm. Trông sẽ còn ấn tượng hơn nữa nếu trang tải xuống tràn ngập phản hồi từ người dùng và có các chỉ số mạng xã hội cao. Dù nhà tuyển dụng có thể không tự tay chơi level của bạn, họ chắc chắn rất quan tâm xem có người khác chơi level của bạn hay không.

Dự án càng nổi tiếng / mang tính thương mại bao nhiêu thì bạn càng cần ít tài liệu chứng minh bấy nhiêu. Các level designer làm game AAA có thể chỉ cần vài tấm ảnh chụp màn hình là đủ vì ai cũng đã biết sản phẩm của họ rồi, hơn nữa các studio lớn thường cấm nhân viên đăng tải bất cứ thứ gì chưa được phê duyệt chính thức. Tuy nhiên, nếu bạn là một sinh viên / nhà thiết kế mới vào nghề chưa có tên tuổi đang tìm kiếm công việc đầu tiên trong ngành game, thật không may là sẽ chẳng ai quen mặt bạn hay sản phẩm của bạn cả, và bạn sẽ phải nỗ lực nhiều hơn để thuyết phục họ về năng lực của mình.

Đừng đưa các công trình Minecraft, custom map trong Fortnite, hay dự án Roblox vào portfolio của bạn. Mặc dù một số hoạt động thực hành level design thú vị nhất đang diễn ra trong những tựa game đó, thật đáng tiếc là ngành công nghiệp game nhìn chung vẫn coi các công cụ này là thiếu chuyên nghiệp.

## Cách phát hành một dự án

Mỗi tựa game và nền tảng sẽ có những chuẩn mực và thông lệ cộng đồng riêng cho việc xuất bản dự án. Một số cộng đồng mod có thể chuộng những nơi như Steam Workshop với tính năng cài đặt tự động, trong khi với các dự án độc lập, bạn có thể phải tự đăng tải file lên một nền tảng game miễn phí như itch.io.

Quy trình phát hành cơ bản cho hầu hết các level / game thường trông như sau:

1. **Tập hợp tư liệu truyền thông:** chụp ảnh màn hình, quay và tải video gameplay lên mạng, chuẩn bị văn bản mô tả và danh sách ghi công
2. **Đóng gói** các file dự án có thể chơi được vào một file .ZIP và **tải lên** một nơi nào đó
   * kèm theo mọi file bổ sung mà level có thể cần, giữ nguyên vẹn toàn bộ các thư mục con
   * kèm theo một file `readme.txt` với mô tả ngắn gọn và hướng dẫn nơi cần giải nén file
   * để tạo file .ZIP trên Windows: `right-click on folder > Send To > Compressed folder`
   * để tạo file .ZIP trên MacOS: `right-click on folder > Compress items`
3. **Công bố** bản phát hành
   * tạo một trang dự án (trên itch.io, trang web cá nhân của bạn, Steam Workshop, các diễn đàn, v.v.) gồm đoạn mô tả, danh sách ghi công, ảnh chụp màn hình, video gameplay nhúng sẵn và link tải xuống
   * quảng bá trang dự án khắp các mạng xã hội, nài nỉ mọi người chơi thử và chia sẻ nó
     * Twitter (nền tảng mạng xã hội được giới làm game / nhà báo truyền thông ưa chuộng)
     * Discord (nền tảng cộng đồng chính của game thủ, đặc biệt là các cộng đồng mod)
     * Instagram (nền tảng hình ảnh phổ biến với người bình thường / những người không phải họa sĩ game)
     * ArtStation (nền tảng hình ảnh chính của giới họa sĩ game, đặc biệt thiết yếu với các họa sĩ mỹ thuật môi trường (environment artist))

Nếu bạn định bán dự án của mình, thì phát hành công khai thực ra mới chỉ là đi được nửa chặng đường trong vòng đời dự án mà thôi. Sẽ có hàng tá phản hồi, báo lỗi, bản sửa lỗi và bản vá cần bạn xử lý. Người chơi sẽ kỳ vọng vào việc bảo trì và cập nhật. Nếu quản lý tốt, bạn có thể tái ra mắt tựa game hết lần này đến lần khác, và nuôi dưỡng một "cái đuôi dài" doanh thu khỏe mạnh theo thời gian... nhưng nếu bạn đang làm một sản phẩm thương mại, hy vọng là bạn không đi tìm lời khuyên kinh doanh từ một cuốn sách về level design, nên chúng tôi xin dừng ở đây thôi.

## Cách đẩy lùi nỗi tuyệt vọng

Ngay cả khi bạn thực sự hoàn thành dự án của mình, khả năng rất cao là sẽ chẳng có ai chơi nó cả. 99% các level chỉ có khoảng một tá người chơi, một trăm lượt tải và cùng lắm là một nghìn lượt xem trang.

Sự thiếu vắng phản hồi rầm rộ từ công chúng có thể khiến bạn thấy cực kỳ thất vọng, lạc lõng và chán nản. Nhưng trải nghiệm này lại vô cùng phổ biến. Bạn không hề đơn độc đâu. Nếu bạn không đạt được một thành công vang dội chấn động địa cầu, điều đó không biến bạn thành kẻ thất bại -- nó chỉ chứng tỏ bạn là con người thôi.

Hãy nhớ rằng:

* làm map, mod và game cho những cộng đồng và nhóm khán giả nhỏ là chuyện hoàn toàn ổn... bạn hoàn toàn có thể sáng tạo chỉ cho một khán giả duy nhất; những tác phẩm như thế được gọi là quà tặng
* làm những dự án nhỏ là chuyện bình thường, làm những dự án phi thương mại cũng là chuyện bình thường
* thử làm thứ gì đó rồi chẳng bao giờ hoàn thành nó cũng chẳng sao cả
* bạn không cần phải làm việc ở một studio game lớn danh giá trong ngành thì mới là một level designer giỏi
* level design là một môn nghệ thuật đáng để rèn giũa vì chính vẻ đẹp nội tại của nó
* điều bất biến duy nhất trong mọi lĩnh vực sáng tạo là nhu cầu có một [cộng đồng](L22) sáng tạo thấu hiểu những thăng trầm... nếu thấy tổn thương, hãy tâm sự với ai đó
* giá trị của bạn lớn hơn một dự án rất nhiều! hãy tiếp tục bước tới!

## Giờ làm gì tiếp?

* Đi làm map thôi.

### Đọc thêm: cách lập tài liệu / phát hành một level

* Level designer trong ngành [Steve Lee có một video log chia sẻ lời khuyên về portfolio level design](L373).
* [Valve Developer Wiki: Cách chụp ảnh màn hình giàu tính nghệ thuật](L374) là một hướng dẫn ngắn chủ yếu do level designer Adam Foster của Valve chấp bút
* [Robert Yang đã viết blog](L375) về những điều cần cân nhắc nói chung khi thiết kế portfolio phát triển / thiết kế game, kèm link tới các portfolio mẫu.

<<<PAGE culture/overview.md>>>
# Level design dưới góc nhìn văn hóa

Suy ngẫm rộng hơn về level design, như một dòng lịch sử / cộng đồng

Trò chơi điện tử luôn không ngừng biến đổi. Điều đó có nghĩa là level design cũng luôn không ngừng biến đổi. Phần "Văn hóa" của cuốn sách này tìm cách lý giải các quy luật và xu hướng trong level design:

* "Level design" có ý nghĩa gì đối với những nhóm người khác nhau?
* Các lĩnh vực và ngành công nghiệp khác có mối liên hệ ra sao với level design?
* Còn những cách tư duy nào khác về level design, vượt ra ngoài lăng kính "kỹ nghệ thủ công"?

{% hint style="warning" %}
Hiện tại, phần này chưa phải là trọng tâm chính của dự án. Chúng tôi muốn hoàn thành [**Quyển 1, Quy trình**](L16) trước.
{% endhint %}

Tuy vậy, chúng tôi cũng có sẵn một vài trang ở đây để bạn hình dung được mục tiêu mà chúng tôi đang hướng tới -- một sự pha trộn giữa phân tích lịch sử, nghiên cứu và phê bình văn hóa.

* [Lịch sử của nghề level designer](L2)
* [Lịch sử thiết kế encounter (trận chạm trán)](L376)
* [Level design không có người chơi ](L377)

<<<PAGE culture/history-level-designer.md>>>
# Lịch sử của nghề level designer

Vai trò level designer đã được khai sinh và chuyên nghiệp hóa trong toàn ngành game ra sao, bao gồm thời kỳ hoàng kim từ 1993-2002, và sự suy giảm vị thế của nó về sau.


<<<PAGE culture/history-level-designer.md (tiếp)>>>
## Giới thiệu

Đây là lịch sử của vai trò level designer, cũng là lịch sử về cách chúng ta hiểu điều kiện làm việc và tầm ảnh hưởng của các level designer. Những câu hỏi chính của chúng tôi là:

* "Level designer" đã xuất hiện với tư cách là một bản sắc và một vị trí công việc như thế nào? Cái nào có trước?
* Nhận thức văn hóa về một level designer hiện tại là gì / trước đây từng là gì, cả bên trong lẫn bên ngoài ngành công nghiệp game?
* Thực trạng hiện nay của level design ra sao, và chúng ta đã đi đến đây bằng cách nào?

Lịch sử này cũng giao thoa với lịch sử ngành công nghiệp game, lịch sử phong trào mod game, cũng như lịch sử rộng lớn hơn của máy tính cá nhân tại gia và mạng internet.


<<<PAGE culture/history-level-designer.md (tiếp)>>>
## Thời kỳ máy tính sơ khai / kỷ nguyên game thùng arcade (1973-1980)

Trong những năm đầu của ngành công nghiệp game, nhiều lập trình viên game kiêm luôn công việc thiết kế cho chính dự án của họ. "Level" khi đó dùng để chỉ cấp độ khó được lập trình sẵn của game thùng arcade.

Những tựa game góc nhìn thứ nhất sơ khai như Maze War (1973) tồn tại dưới dạng bản thử nghiệm trong phòng thí nghiệm nghiên cứu mà không hề có chức danh nhà thiết kế game chính thức nào, trong khi các máy game thùng góc nhìn thứ nhất ăn khách như Battlezone (1980) sử dụng các level (màn chơi) được tạo tự động bằng thuật toán / mã hóa cứng nhúng thẳng vào trong mã nguồn game.

![ảnh chụp màn hình Battlezone (1980) với địa hình khung dây màu xanh lá](IMG314)

Trong thời kỳ này, mã engine và mã / nội dung game dùng chung một nền tảng mã nguồn, hoặc ít nhất cũng gắn chặt với nhau. Không có các file dữ liệu game tách rời để chỉnh sửa, nên làm level design đòi hỏi kiến thức lập trình sâu rộng để sửa trực tiếp vào mã game; không có các công cụ chỉnh sửa level chuyên dụng để tạo level, vì thế về cơ bản thì level designer chưa hề tồn tại. Level design chỉ là một phần công việc không chính thức do các nhà thiết kế game và lập trình viên thực hiện, và do đó không được nhìn nhận như một chuyên ngành thiết kế độc lập.

Máy tính thời đó cũng thực sự đắt đỏ kinh khủng. Chỉ các tập đoàn và trường đại học mới đủ sức sắm những chiếc máy tính khổng lồ để phục vụ nghiên cứu, và chỉ các tiệm game thùng cùng doanh nghiệp mới đủ vốn đầu tư vào máy arcade bằng cách bán lượt chơi trên máy. Vì quá ít người có điều kiện tiếp cận máy tính riêng, dĩ nhiên là sẽ có rất ít level designer, nếu không muốn nói là chẳng có ai.


<<<PAGE culture/history-level-designer.md (tiếp)>>>
## Sự ra đời của game engine (1983-1992)

Vào đầu thập niên 1980, các nhà sản xuất máy tính bắt đầu bán ra những chiếc máy tính cá nhân (PC) và máy chơi game console nhỏ gọn, rẻ tiền hơn nhắm vào thị trường gia đình. Nhiều máy tính hơn đồng nghĩa với một lượng người dùng cài đặt lớn hơn đang tìm kiếm phần mềm mới (đặc biệt là game), đồng thời kéo theo một cộng đồng những "lập trình viên phòng ngủ" nghiệp dư chuyên tự mày mò phát triển game, được cho là ngay trong phòng ngủ tại nhà của họ.

![ảnh chụp màn hình trình chỉnh sửa tích hợp của ZZT (1991), đang chỉnh sửa một bảng "Castle/Well"](IMG315)

Lode Runner (1983) là một trong những tựa game đầu tiên tích hợp sẵn trình chỉnh sửa level ("chế độ chỉnh sửa"), với giai thoại kể rằng nhà phát triển độc lập Douglas E. Smith đã nhờ lũ trẻ hàng xóm xây dựng các level và thậm chí còn phát hành rất nhiều level của chúng ngay trong bản game chính thức. Tựa game giàu sức ảnh hưởng ZZT (1991) của Tim Sweeney cũng sở hữu một [trình chỉnh sửa tích hợp](L378) kèm ngôn ngữ scripting ZZT-OOP, nuôi dưỡng cả một cộng đồng modder đông đảo và thôi thúc Sweeney tổ chức các cuộc thi level design chính thức.

Một trong những game bắn súng góc nhìn thứ nhất ăn khách đầu tiên là Wolfenstein 3D (1992) không đi kèm trình chỉnh sửa level, nhưng định dạng map dạng ô vuông (tile-based) của nó đủ đơn giản để một người hâm mộ tên là Bill Kirby tự dịch ngược (reverse engineer) và tạo ra một trình chỉnh sửa hoạt động ngon lành gọi là [MapEdit](L379). Đến năm 1993, người hâm mộ đã tạo ra hàng trăm custom map và bản mod, thúc đẩy nhà phát triển id Software xây dựng khả năng hỗ trợ mod tốt hơn cho các hậu bản là Doom và Quake.

![ảnh chụp màn hình công cụ MapEdit của Bill Kirby, đang chỉnh sửa "Wolf1 Map1"](IMG316)

### Game engine với tư cách là một kiến tạo xã hội

Doom (1993) được nhìn nhận rộng rãi là tựa game bắn súng góc nhìn thứ nhất có tầm ảnh hưởng lớn nhất mọi thời đại. Lập trình viên chính của game là John Carmack đã phổ biến hóa khái niệm thiết kế kiến trúc một "game engine", trong đó mã engine cốt lõi như nhập/xuất file và kết xuất đồ họa được tách biệt khỏi phần còn lại của mã game và dữ liệu game. Vì Doom lưu trữ nội dung game trong các file .WAD ("Where's All the Data"), người chơi có thể nạp các file WAD tự tạo của riêng mình (PWADs) để mod game, và các PWADs này có thể thay thế bằng custom level, đồ họa, âm thanh mới, v.v.

Doom nở rộ thành một hiện tượng văn hóa khổng lồ với lượng người chơi đông đảo cùng cộng đồng mod sôi nổi vẫn còn tiếp diễn cho đến tận ngày nay. Nó đánh dấu sự khởi đầu của level design như một thú vui nghiệp dư dễ tiếp cận, kích thích sự phát triển của một cộng đồng và nền văn hóa level design.

Nhưng ai mới thực sự là người xây dựng nên cộng đồng và nền văn hóa level design đó? Mặc dù phát hành nền tảng kỹ thuật cho phép nạp các file WAD tùy chỉnh, id Software lại không công khai trình chỉnh sửa level nội bộ của mình là [DoomEd](L380). Một hệ thống hỗ trợ mod thì có ích gì khi chẳng có công cụ nào cho modder sử dụng? Cũng giống như MapEdit cho Wolfenstein 3D, giới modder một lần nữa bị đẩy vào thế phải tự dịch ngược để làm ra công cụ của riêng mình như [Doom Editing Utilities (DEU)](L381).

Theo nghĩa này, chúng tôi cho rằng giới modder và các level designer phần lớn đã tự kiến tạo ra chính mình như một phong trào hacker tự phát từ cơ sở, với sự hỗ trợ tối thiểu (chẳng hạn một lời cam kết sẽ không đi kiện) từ ngành công nghiệp game thương mại.

![ảnh chụp màn hình Doom Editing Utilities, công cụ chỉnh sửa do fan tạo ra bởi Raphaël Quinet và Brendon Wyber ](IMG317)

Đây cũng là lúc chúng ta phải đặt dấu hỏi cho câu chuyện lịch sử phổ biến vốn tôn vinh Carmack như vị thánh bảo trợ của giới modder. Kinh nghiệm trước đó của id Software với giới modder Wolfenstein 3D đã tạo ra một vài động cơ kinh doanh không hoàn toàn vị tha cho lắm để họ hỗ trợ mod chính thức hơn trong Doom:

* các bản mod kéo dài vòng đời của tựa game và "cái đuôi dài" doanh số bán lẻ của nó
* giới modder tự đào tạo miễn phí cho chính mình, hình thành một nguồn nhân lực tiện lợi để tuyển dụng
* việc hỗ trợ mod chính thức làm giảm tình trạng hack / vi phạm bản quyền (việc mod Wolfenstein 3D đòi hỏi phải hack vào dữ liệu nhúng bên trong file thực thi của game, vượt qua cơ chế chống sao chép, do đó phân phối mod đồng nghĩa với phát tán game lậu)

Chúng tôi cho rằng việc Carmack phổ biến hóa khái niệm game engine nên được hiểu đúng hơn là một đổi mới mang tính văn hóa – kinh doanh, thay vì một thành tựu kỹ thuật thuần túy. Mô hình lập trình hướng dữ liệu (data-driven) đã tồn tại từ thập niên 1970, và ngay cả những tựa game có thể mod được như Boulder Dash Construction Kit (1986), The Bard's Tale Construction Set (1991), và tất nhiên là ZZT (1991) đều đã xuất hiện từ rất lâu trước Doom (1993). Về mặt kiến trúc, hệ thống WAD không hẳn là một ý tưởng đột phá, mà đúng hơn là sự tinh chỉnh lại những ý tưởng đã có sẵn.

Điều thực sự làm nên sự khác biệt của Doom chính là quy mô tới hạn của cộng đồng mod cùng sự cuồng nhiệt của nó, vì vậy từ khóa mà chúng tôi muốn nhấn mạnh là "phổ biến hóa": Carmack đã *phổ biến hóa* kiến tạo xã hội mang tên game engine, một từ khóa tiếp thị tái định hình trò chơi điện tử thành một nền tảng cho nội dung do người dùng tạo ra... và nó đã phát huy tác dụng. Giới modder đổ xô vào game engine, dồn công sức lao động vào đó, và vẫn tiếp tục làm vậy cho đến ngày nay.

![các ảnh chụp màn hình những tác phẩm đoạt giải Cacowards 2019 là "Hocus Pocus Doom" của Jason Allison và "Lost Civilization" của Jaska](IMG318)
