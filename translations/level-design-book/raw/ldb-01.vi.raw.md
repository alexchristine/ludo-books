=== FILE ldb-01 ===
<<<PAGE introduction.md>>>
# Level design là gì

Level (màn chơi) là gì, level design là gì, và cách sử dụng cuốn sách này

## Level là gì

![sơ đồ sân bóng rổ đặt chồng lên bản đồ tổng thể của Blood Gulch (Halo 1), của [@neilsonks (qua Twitter)](L1)](IMG1)

**Level** là một không gian nơi trò chơi diễn ra. Một vài ví dụ:

* hòn đảo trong Fortnite, một màn vượt chướng ngại vật ("obby") trong Roblox
* sân bóng rổ, đường đua, hoặc sân chơi trẻ em
* bàn cờ Monopoly, ô chữ, sách tô màu

Tất cả những không gian trò chơi này đều đặt ra **ranh giới** để người chơi di chuyển và tương tác.

Các level khác nhau mang lại **sự đa dạng.** Chẳng hạn, mọi sân bóng rổ đều có hình dáng tương tự nhau, nhưng một sân ngoài trời và một nhà thi đấu trong nhà lại mang đến những **trải nghiệm**, **văn hóa,** và **không khí** khác nhau.

Các level designer tập trung vào việc những không gian trò chơi khác nhau có thể khiến người chơi **cảm thấy** và **hành xử** như thế nào.

## Level design là gì

Chúng tôi định nghĩa level design theo nghĩa rộng, nhưng kèm theo một lưu ý cụ thể:

**Level design là thực hành lập kế hoạch và xây dựng không gian cho trò chơi điện tử...** 

**... thường là các game bắn súng hành động góc nhìn thứ nhất hoặc góc nhìn thứ ba.**

Cuốn sách này vẫn hữu ích cho các game đi cảnh màn hình ngang (sidescrolling platformer), game chiến thuật góc nhìn từ trên xuống, hay các game không có chiến đấu. Nhưng dù hay hay dở, phần lớn lý thuyết level design vẫn coi game bắn súng 3D là môi trường mặc định, bắt nguồn từ sự ra đời của vai trò level designer vào thập niên 1990 vốn tràn ngập game bắn súng.

    *Để tìm hiểu thêm về lịch sử vai trò level designer, xem* [*Lịch sử của level designer*](L2)*.*

![ảnh chụp quá trình phát triển blockout (khối thô) của màn "island arrival" bởi Em Schatz cho Uncharted 4](IMG2)

### Level design chức năng so với mỹ thuật môi trường (environment art)

Các level designer tập trung vào việc định hình hành vi người chơi. Tại các studio lớn, họ thường viết tài liệu, phác thảo [bố cục](L3) (layout), dựng [blockout](L4), quan sát các buổi [chơi thử](L5) (playtest), và [cân bằng](L6) map cũng như các [encounter](L7) (trận chạm trán). 

Ngược lại, một **họa sĩ môi trường (environment artist)** tập trung nhiều hơn vào đồ họa. Họ thực hiện [art pass](L8) cho mô hình 3D, vật liệu, bài trí khung cảnh (set dressing) và [ánh sáng](L9) để trau chuốt diện mạo thị giác cho level. Dù phần lớn là trang trí, mỹ thuật môi trường tốt vẫn hỗ trợ các mục tiêu thiết kế trải nghiệm và giúp người chơi dễ chơi hơn.

Vì vậy, có hai cách để hiểu về level design:

* *nghĩa công nghiệp chính thức* của "Level Design" viết hoa chữ L và chữ D *không bao gồm mỹ thuật môi trường*
* *nghĩa thông thường rộng hơn* của "level design" *bao gồm cả mỹ thuật môi trường* / bất cứ thứ gì nằm trong một level

Trong cuốn sách này, chúng tôi nhấn mạnh vào "Level Design" theo *nghĩa công nghiệp chính thức* nhằm mục đích học tập, nhưng hãy luôn nhớ rằng người chơi của bạn tiếp nhận "level design" theo *nghĩa thông thường rộng hơn* như một thể thống nhất.

![sơ đồ so sánh "Level Design" với "level design" với "mỹ thuật môi trường", sử dụng các hình ảnh quá trình phát triển của Gallente Research Facility từ Dust 514](IMG3)

### Thiết kế phòng so với thiết kế thế giới

Các level designer có thể dành hàng ngày hoặc thậm chí hàng tuần để thiết kế chỉ một căn phòng.

Nhưng đối với một game battle royale, thế giới mở, hay MMO khổng lồ có hàng trăm / hàng nghìn căn phòng, việc vắt óc trăn trở vì một căn phòng đơn lẻ là điều bất khả thi. Một **nhà thiết kế thế giới (world designer)** xem xét [dòng chảy](L10) (flow) và [định hướng](L11) (wayfinding) cho cả khu phố thay vì từng ngôi nhà, quần xã sinh vật (biome) thay vì từng địa điểm, hạng mục thay vì từng trường hợp cụ thể. Cách tiếp cận tổng quát này cho phép người chơi và các hệ thống game có không gian để "thở". Nhưng nếu không có người chơi hay hệ thống lấp đầy khoảng trống đó, thế giới tạo ra có thể mang cảm giác trống rỗng hoặc nhạt nhẽo.

Để xây dựng một trải nghiệm có định hướng chặt chẽ hoặc theo kịch bản, hãy ám ảnh với từng căn phòng như một kiến trúc sư. 

Nhưng đối với các game nhiều người chơi, nặng về hệ thống với không gian rộng lớn, thiết kế thế giới mang đến nét chấm phá nhẹ nhàng hơn của một nhà quy hoạch đô thị.

![trong "Pleasant Park" của Fortnite, bố cục từng phòng trong mỗi ngôi nhà ít quan trọng hơn hình dáng tổng thể của cả khu phố](IMG4)

### Lý thuyết so với "go map"

Đây là một cuốn sách, nên hiển nhiên chúng tôi cho rằng đọc sách là điều tốt. 

Nhưng cũng như bất kỳ bộ môn nghệ thuật nào khác, một cuốn sách chỉ có thể giới thiệu bạn với nghề. Đến một lúc nào đó, bạn buộc phải gấp sách lại và đi làm vài level thôi. 

Nếu bạn hỏi một người làm map trong cộng đồng Quake quá nhiều câu hỏi, họ có truyền thống đáp lại bằng một câu cộc lốc: **"go map."** (đi làm map đi.) Câu nói cụt ngủn này nghe có vẻ thô lỗ nhưng thực ra lại mang ý khích lệ -- như muốn nói rằng, "đừng trì hoãn nữa, rồi bạn sẽ tự vỡ ra thôi; giờ thì bắt tay vào thử làm đi, bạn sẵn sàng rồi đấy."

Cách duy nhất để trở thành một level designer... là làm ra các level. Lý tưởng nhất là thật nhiều level.

    *Không biết nên làm gì? Xem danh sách các* [*Dự án*](L12) *gợi ý của chúng tôi.*

{% hint style="info" %}
Đôi khi chúng tôi nói "map" thay vì "level." Từ "map" hàm ý một không gian tự do hỗ trợ sự đa dạng, trong khi "level" hàm ý sự dẫn dắt theo kịch bản nhiều hơn. 

Nhưng cũng chẳng phải chuyện gì to tát đâu. Cứ dùng hai từ này thay thế cho nhau.
{% endhint %}

![ảnh chụp khu vực hub khởi đầu trong bản mod Arcane Dimensions của Quake 1, bởi Simon "sock" O'Callaghan và cộng sự](IMG5)

## Triết lý

Cuốn sách này được viết dựa trên những lý tưởng và niềm tin cụ thể về level design.

### Lý thuyết mạch lạc hơn

Hầu hết các cuốn sách về level design hoặc là quá hàn lâm và nặng về khái niệm, hoặc là quá thương mại và giản lược hóa. Chúng tôi hướng tới việc giải thích và mở rộng chính thứ ngôn ngữ mà các level designer đang làm nghề sử dụng, đồng thời giữ đủ tư duy phản biện để cắt tỉa lối suy nghĩ lười biếng.

Các level designer thường thiếu vốn từ để thảo luận về hình dáng và thể tích, và sẽ hưởng lợi rất nhiều từ khái niệm [khối](L13) (massing) trong kiến trúc. Chúng ta hay trích dẫn các khái niệm bên ngoài mà không nhận ra gốc rễ sâu xa hơn của chúng; chẳng hạn, [đường chính](L14) (critical path) bắt nguồn từ phương pháp đường găng (critical path method), một công cụ xác định phạm vi và kiểm tra sự phụ thuộc trong kỹ thuật. Khi ta thiếu chính xác về từ ngữ và lý thuyết, tư duy và giao tiếp đều bị ảnh hưởng.

![Các chiến lược lấy sáng tự nhiên khác nhau được dùng trong kiến trúc, của Francis Ching trong cuốn "Form, Space, and Order"](IMG6)

### Lùi lại nhìn toàn cảnh

Mặc dù các level designer nên tập trung vào hành vi người chơi, đôi khi chúng ta phải lùi lại để thấy bức tranh toàn cảnh.

Một level là sự kết hợp của thiết kế không gian, nghệ thuật, tâm lý học, lập trình và văn hóa. Từ góc độ người chơi, không có sự khác biệt nào giữa level design và mỹ thuật môi trường. Bất cứ thứ gì tác động đến thế giới trong game đều là level design.

Hãy tránh xa sự cám dỗ của những danh sách "nên và không nên" giản đơn. Level không chỉ là tập hợp của các căn phòng và mấy cái hộp vật che chắn (cover), cũng không chỉ là phong cảnh rắc thêm vài cục đá và cái cây lên trên. Một level sở hữu lịch sử, văn hóa và dụng ý, và với tư cách là những nhà thiết kế có trách nhiệm, chúng ta phải cân nhắc toàn bộ trải nghiệm chơi.

![ảnh cắt từ bài nói chuyện "An Approach to Holistic Level Design" của Steve Lee tại GDC 2017](IMG7)

### Luôn sống động và miễn phí

Định dạng sách in thường khiến các cuốn sách về level design nhanh chóng trở nên lỗi thời chỉ trong vài năm. May mắn thay, cuốn sách này tồn tại trên mạng. Trong tương lai gần, chúng tôi dự định sẽ tiếp tục cập nhật cuốn sách mỗi khi có những phát triển hoặc xu hướng mới trong level design xuất hiện. Đừng để nó chết.

Cuốn sách trực tuyến này sẽ luôn miễn phí và mở cửa tự do cho đến khi máy chủ của nó sập -- và ngay cả khi đó, nội dung của nó nhiều khả năng vẫn sẽ được lưu trữ khắp internet. Cộng đồng level design đã cùng nhau tạo nên level design, vì vậy nó nên tiếp tục thuộc về cộng đồng một cách miễn phí. **Chúng tôi sẽ không bao giờ thu phí hay bán bất kỳ bản sao nào của cuốn sách này.**

Các đoạn văn bản không ghi nguồn riêng (cũng như hình ảnh / nội dung không ghi nguồn riêng) trong sách được [cấp phép](L15) theo giấy phép mở Creative Commons BY-NC-SA 4.0. Bạn không được bán cuốn sách này hay bán bất kỳ bản chuyển thể / bản dịch nào. **Mọi bản sao, bản dịch và tác phẩm phái sinh đều phải giữ nguyên trạng thái miễn phí và mở cửa tự do.**

![mọi văn bản và hình ảnh không ghi nguồn riêng đều được cấp phép theo CC-BY-NC-SA 4.0](IMG8)

## Cách sử dụng cuốn sách này

Cuốn sách gồm bốn phần:

[**Quy trình**](L16) trình bày chi tiết các khái niệm cốt lõi của level design, và là phần thiết yếu cho người mới bắt đầu cũng như sinh viên cần học về quy trình làm việc và ngôn ngữ level design. Hầu hết độc giả nên bắt đầu từ đây.

[**Văn hóa**](L17) đề cập đến các xu hướng level design từ nhiều góc nhìn khác nhau, đồng thời cung cấp các bài nhập môn ngắn gọn về lịch sử kiến trúc, ánh sáng và các ngành nghề cận kề với level design.

[**Nghiên cứu tình huống**](L18) phân tích và mổ xẻ cách một level cụ thể vận hành, đi kèm với sơ đồ và ảnh chụp màn hình.

[**Dự án**](L12) là các bài hướng dẫn tự học và ý tưởng dự án cho sinh viên và người làm vì đam mê. Các giảng viên nên xem mục [Ghi chú cho nhà giáo dục](L19). 

Ngoài ra còn có phần phụ lục, bao gồm danh sách [**Công cụ** ](L20)với các phần mềm và game engine được khuyên dùng, cùng các đường dẫn tới [**Tài sản và Tài nguyên**](L21) level design bổ sung (mô hình và texture miễn phí, gợi ý các cuốn sách level design khác, v.v.). Cuối cùng, chúng tôi đặc biệt khuyên bạn nên tham gia một [**Cộng đồng**](L22) level design, bởi vì một cuốn sách không thể yêu thương lại bạn đâu.

![ảnh chụp trong trình biên tập của một blockout thế giới mở giai đoạn đầu cho Alba, bởi ustwo Games; ảnh của Jessie Van Aelst](IMG9)

## Bây giờ làm gì tiếp?

* **Người mới bắt đầu:** nắm bắt cái nhìn tổng quát về [Quy trình](L16), đặc biệt là [Tiền sản xuất](L23), [Bố cục](L3), và [Blockout](L4). Sau đó chọn một [Công cụ](L20), tham gia một [Cộng đồng](L22) level design, và *go map* đi thôi.
* **Người đã có chút kinh nghiệm:** đọc về các chủ đề chuyên sâu như [Nhịp độ](L24) (pacing), [Dòng chảy](L10), [Cân bằng](L6), [Khối](L13), [Kích thước chuẩn](L25) (metrics), và [Ánh sáng](L9) — những thứ thường bị bỏ quên trong hầu hết các bài hướng dẫn level design trên mạng. 
  * Chúng tôi cũng bày tỏ lập trường mạnh mẽ [chống lại "đường dẫn mắt" (leading lines)](L26) và [chống lại tâm lý học hình khối / tâm lý học màu sắc](L27), lập luận rằng những lý thuyết này hoặc gây hiểu lầm, không hiệu quả, hoặc chỉ có giá trị rất hạn chế đối với level designer. 
* **Người rất giàu kinh nghiệm:** xem các bài [Nghiên cứu tình huống](L18) mang tính phê bình thiết kế của chúng tôi, và biết đâu còn đóng góp thêm vài bài của chính bạn nữa.

<<<PAGE process/overview.md>>>
# Cách làm một level

Tổng quan về quy trình chung và các khái niệm trong level design cho trò chơi điện tử

Hầu hết các dự án level design 3D đều đi qua quy trình này:

1. [**Tiền sản xuất**](L23): lập kế hoạch cho các ý tưởng lớn và thiết kế trải nghiệm tổng thể.
2. [**Chiến đấu**](L29) **(tùy chọn)**: đối với game chiến đấu, xác định cách người chơi và các loại kẻ địch tương tác với nhau.
3. [**Bố cục**](L3) (layout)**:** phác thảo một bản vẽ 2D trực quan từ trên xuống cho một level (màn chơi).
4. [**Blockout**](L4) (khối thô)**:** dựng bản nháp thô 3D cơ bản trong game và chơi thử (playtest) nó.
5. [**Scripting**](L30): tích hợp các sự kiện và hành vi (nhiệm vụ, tuyến nhiệm vụ, cửa, nút bấm, AI)
6. [**Ánh sáng**](L9)**:** sắp đặt các nguồn sáng để tạo chiều sâu và độ dễ đọc
7. [**Mỹ thuật môi trường**](L8) (environment art): "art pass" level bằng các đạo cụ và bài trí khung cảnh
8. [**Phát hành**](L31): lập tài liệu, quảng bá và công bố dự án.

Nếu bạn không biết bắt đầu từ đâu, cứ thử làm tất cả mọi bước. Khi có thêm kinh nghiệm, bạn sẽ biết khi nào nên bỏ qua hay mở rộng một giai đoạn.

![hầm chui trong map de\_dust của Dave "DaveJ" Johnston, cho Counter-Strike 1.6](IMG11)

## Tùy biến quy trình

Mỗi level / dự án đều có những nhu cầu khác nhau. Không có một công thức vạn năng nào để làm ra một level cả.

* **Dự án nhóm** cần nhiều khâu [**tiền sản xuất**](L23) và lập kế hoạch hơn, chẳng hạn như dàn ý [nhịp độ](L24) (pacing) và bản vẽ [bố cục](L3). Nếu không có đủ sự giao tiếp và tài liệu, các cộng tác viên không thể nào cộng tác được.
* **Game** [**chiến đấu**](L29) **/ map nhiều người chơi (multiplayer)** cần nhiều thời gian làm [**blockout**](L4) hơn để tinh chỉnh các [encounter](L7) (trận chạm trán) và [cân bằng map](L6), với trọng tâm lớn đặt vào việc [**chơi thử**](L5)**.**
* **Các level chơi đơn (singleplayer) tập trung vào** [**kể chuyện**](L32) hưởng lợi ít hơn từ giai đoạn blockout kéo dài. Nghe thì có vẻ hấp dẫn đấy, nhưng thực chất đó là một tầng địa ngục đặc biệt với độ chắc chắn bằng không. Khi nào thì một câu chuyện mới "đủ hay"? Bạn sẽ cần lặp đi lặp lại rất nhiều lần ở khâu [scripting](L30) và [mỹ thuật môi trường](L8). Nếu cốt truyện thay đổi, bạn sẽ phải làm lại toàn bộ, và rất khó để giữ mọi thứ đồng bộ với nhau. Đã bao giờ bạn chơi một tựa game mà cốt truyện chẳng có nghĩa lý gì chưa? Game của bạn nhiều khả năng cũng sẽ rơi vào cảnh đó đấy.

## Tổng quan quy trình

### 1. [Tiền sản xuất](L23)

**Tiền sản xuất (Pre-production)** là việc lập kế hoạch cho hình hài cơ bản và phạm vi (scope) của dự án. Dự án này nói về điều gì? Các mục tiêu thiết kế và giới hạn là gì?

Người mới bắt đầu thường bỏ qua hoàn toàn khâu lập kế hoạch dự án, trong khi các nhà thiết kế giàu kinh nghiệm đôi khi lại lập kế hoạch quá đà. Các studio thương mại lớn thường dành hàng tháng hoặc thậm chí hàng năm cho giai đoạn tiền sản xuất. Khi làm việc nhóm, giai đoạn này cực kỳ quan trọng vì đây là lúc tất cả mọi người thống nhất kỳ vọng với nhau. Khi làm một mình vì đam mê, bạn có lẽ có thể lướt qua với ít kế hoạch hơn.

Các bản kế hoạch tiền sản xuất thường là tài liệu văn bản, bảng dán thẻ di chuyển được và bảng tính.

    *Để biết thêm về việc lập kế hoạch ý tưởng, xem* [*Tiền sản xuất*](L23)

![ảnh chụp bảng kế hoạch nội bộ cho The Last Of Us (Naughty Dog), từ triển lãm "Videogames" tại Victoria and Albert Museum](IMG12)

### 2. [Thiết kế chiến đấu](L29) (tùy chọn)

Nếu dự án của bạn xoay quanh chiến đấu, vậy một trận đánh điển hình trông như thế nào, một cuộc giao tranh gồm những thành phần gì? Người chơi chuẩn bị ra sao? Làm thế nào để các trận đánh luôn mang lại cảm giác đa dạng và mới mẻ? 

Chiến đấu cũng giống như bất kỳ hệ thống hay cơ chế game nào khác. Bạn nên xác định rõ những mục tiêu thiết kế trải nghiệm này *trước khi* làm level cho chúng.

Nếu bạn tự làm một game chiến đấu từ con số không, các pha giao tranh sẽ chẳng thể nào "đã tay" cho tới khi lập trình viên và họa sĩ khiến nó hoạt động trơn tru và dễ đọc. Về cơ bản, bạn phải làm gần xong cả tựa game mới biết cảm giác chiến đấu ra sao! Vì khối lượng công việc quá lớn như vậy, chúng tôi khuyên bạn nên mod các game chiến đấu có sẵn để có thể thực hành trên những hệ thống đã được xây dựng và kiểm chứng qua thực chiến.

     *Để biết thêm về thiết kế giao tranh, vũ khí và kẻ địch, xem* [*Chiến đấu*](L29)*.*

     *Để xem danh sách các game chiến đấu khuyên dùng để mod, xem* [*Công cụ*](L20)*.*

![bảng tính phân tích ma trận bộ chiêu thức cho các trùm valkyrie trong God of War (2018), của Jason de Heras (qua Twitter)](IMG13)

### 3. [Bố cục](L3)

**Bố cục** là cấu trúc cơ bản của level, thường là một bản vẽ 2D phẳng thể hiện các khu vực và yếu tố cốt lõi. 

Với một dự án cá nhân nhỏ làm vì đam mê, một bản phác thảo bố cục đơn giản, thậm chí chỉ là vài nét nguệch ngoạc, cũng có thể là đủ.

Với một dự án nhóm / dự án lớn, các bản vẽ bố cục chi tiết là công cụ giao tiếp quan trọng. Không ai có thể đọc suy nghĩ của bạn cả; nếu bạn không trực quan hóa nó ra và trao đổi về nó, thì sẽ chẳng ai biết bạn muốn gì. 

Bản vẽ bố cục thường là bản vẽ mặt bằng (floor plan) 2D nhìn từ trên xuống, nhưng các bản vẽ đẳng cự (isometric) / phối cảnh cũng khá phổ biến. Hãy nhớ rằng, đây không phải là cuộc thi xem ai vẽ đẹp; mà là về giao tiếp! Bản vẽ là một kế hoạch trực quan chỉ ra nơi người chơi có thể đi và những gì họ có thể làm. 

    *Để biết thêm về việc quy hoạch không gian trực quan, xem* [*Bố cục*](L3)

![bản vẽ bố cục của map nhiều người chơi "Warpath" cho Team Fortress Classic, của Robin Walker](IMG14)

### 4. [Blockout](L4)

**Blockout** là một bản nháp thô có thể chơi được của level, được dựng bằng các khối hình 3D đơn giản ở mức chi tiết thấp. 

Chúng tôi tạo nguyên mẫu cho cấu trúc cơ bản của level để có thể chơi thử nó ngay trong game engine. Việc chơi thử giúp chúng tôi đánh giá xem level quá nhỏ hay quá to, gây rối rắm hay cuốn hút, cân bằng hay bị lỗi, v.v.

Việc chơi thử này rất quan trọng đối với mọi game chiến đấu, hoặc bất cứ trò chơi nào mà việc sắp xếp lại một căn phòng có thể tạo ra thay đổi lớn trong hành vi người chơi. Nếu bạn nhận ra thiết kế một căn phòng không ổn, bạn có thể chỉnh sửa nó dễ dàng hơn nhiều khi nó mới chỉ được dựng bằng các hình khối đơn giản.

Các file blockout là các file level / cảnh (scene) có thể chơi được, được nạp trực tiếp vào game engine.

    *Để biết thêm về việc dựng nguyên mẫu 3D trong game, xem* [*Blockout*](L4)

![ảnh chụp blockout cho một level vách đá trong Uncharted 4 (Naughty Dog), của Em Schatz](IMG15)

### 5. [Scripting](L30)

**Scripting** là việc tích hợp các hành vi, sự kiện và logic game vào trong một level.

[Scripting cửa](L33) là một trong những bài toán khó nhằn nhất trong phát triển game. Tàu hỏa và các bục di chuyển thậm chí còn phức tạp hơn nữa. Tốt hơn hết là nên bắt đầu với nút bấm và vật phẩm thu thập.

Mục tiêu nhiệm vụ, tuyến nhiệm vụ, đoạn cắt cảnh (cutscene), dàn dựng tình huống -- và mọi phần điều khiển AI / chiến đấu / [thiết kế encounter](L7) -- đều thường dựa vào scripting. Nếu bạn sợ viết code, đừng lo, nhiều game engine và bộ công cụ có sẵn các ngôn ngữ và công cụ scripting chuyên dụng để đơn giản hóa quá trình lập trình.

Văn hóa level design có xu hướng đánh giá thấp các scripter, ấy vậy mà scripting lại chính là thứ khiến một level có cảm giác "sống động" và đóng vai trò sống còn trong việc biến một map thành một trải nghiệm.

    *Để biết thêm về cách làm cho level biết hoạt động, xem* [*Scripting*](L30)

![trong một phiên bản sớm của Gone Home, mấy cánh cửa hoạt động chẳng được chuẩn cho lắm... từ bài blog "Code Judo" của Johnnemann Nordhagen](IMG16)

### 6. [Ánh sáng](L9)

**Ánh sáng** thêm bóng đổ và chiều sâu vào bản blockout, giúp người chơi nắm bắt được hình khối cốt lõi của level. 

Nếu không có ánh sáng, thế giới game 3D sẽ trông giống một bức ảnh 2D phẳng lì hơn, và rất khó để ước lượng khoảng cách hay hiểu được toàn bộ bố cục. Ánh sáng và bóng tối cũng đóng vai trò như một dạng vật che chắn (cover) / lớp thông tin thiết yếu cho gameplay chiến đấu.

Trong khi ngành công nghiệp game thường coi ánh sáng thiên về một khía cạnh trang trí của mỹ thuật môi trường, chúng tôi cho rằng ánh sáng có những chức năng gameplay tối quan trọng và phải được chế tác dưới sự tham vấn sâu sát với các level designer.

     *Để biết thêm về thiết kế ánh sáng cho gameplay, xem* [*Ánh sáng*](L9)*.*

![nghiên cứu ánh sáng thời trung cổ với các thực thể nguồn sáng [của Harley Wilson (qua Artstation.com)](L28)](IMG10)

### 7. [Mỹ thuật môi trường](L8)

Một khi bạn đã đủ tự tin về hình khối tổng thể và dòng chảy (flow) của level, bạn có thể bắt đầu thêm nhiều **mỹ thuật môi trường,** hay các chi tiết thị giác.

**Art pass** là quá trình thêm vào những chi tiết này. Hầu hết các dự án sẽ đòi hỏi nhiều lượt art pass.

Nhiều người cho rằng art pass là "phần vui nhất." Người mới bắt đầu thường lao vào art pass quá sớm khi chưa làm đủ khâu lập kế hoạch, bố cục hay blockout. Một lượt art pass vội vàng sẽ khóa cứng những sai lầm thiết kế từ sớm vì việc thay đổi level — và kéo theo đó là phải làm lại toàn bộ phần mỹ thuật — sẽ trở nên vô cùng "đắt đỏ". Vậy nên, hãy kiềm chế sự thôi thúc đó lại! Đừng vội vàng nhảy vào art pass!

    *Để biết thêm về cách làm cho level trở nên đẹp mắt, xem* [*Mỹ thuật môi trường*](L8)

![ảnh GIF động minh họa quá trình phát triển cho một level bến tàu quân sự phủ tuyết trong Sniper Elite](IMG17)

### 8. [Phát hành](L31)

Khi dự án đã hoàn thành, đã đến lúc **phát hành** và đảm bảo nó tiếp cận được với khán giả của bạn.

Với các dự án thương mại, ngày ra mắt game mới chỉ là khởi đầu của cơn ác mộng -- bạn phải tiếp tục tiếp thị và quảng bá dự án, lắng nghe phản hồi người dùng, tung ra các bản vá lỗi, và thậm chí xây dựng thêm nội dung sau phát hành. 

Với các dự án portfolio cá nhân, bạn phải lập tài liệu cho phần level design một cách chỉn chu, nếu không sẽ chẳng ai hiểu bạn đã làm những gì. Không có tài liệu hiệu quả, dự án đó về cơ bản coi như không tồn tại. 

Người mới bắt đầu thường không dành đủ thời gian cho giai đoạn phát hành, và mặc định rằng dự án sẽ tự nó lên tiếng -- *nhưng nếu chẳng ai biết đến nó, thì tác phẩm của bạn chẳng có ai để mà lên tiếng cùng cả.*

    *Để biết thêm về cách xuất bản một level / xây dựng portfolio, xem* [*Phát hành*](L31)*.*

## Tóm lại

Level design thường bao gồm nhiều bước, theo trình tự chung này: (1) tiền sản xuất, (2) thiết kế chiến đấu (trừ khi không phải game chiến đấu), (3) bố cục, (4) blockout, (5) scripting, (6) ánh sáng, (7) mỹ thuật môi trường, và (8) phát hành.

Nhưng mỗi dự án mỗi khác. Đôi khi bạn sẽ muốn bỏ qua giai đoạn bố cục, hoặc mở rộng giai đoạn scripting, hoặc làm mỹ thuật môi trường trước khi làm scripting, v.v. 

Nếu bạn đang ở giai đoạn đầu của một dự án hoặc giai đoạn đầu trong sự nghiệp level design của mình, bạn có lẽ nên thử làm tất cả mọi bước cho đến khi tìm ra quy trình phù hợp nhất với bản thân.

## Bây giờ làm gì tiếp?

* Bắt đầu từ bước đầu tiên -- tìm hiểu về [tiền sản xuất](L23) cho level design. Ngay cả chỉ lập kế hoạch một chút thôi cũng đã giúp ích rất nhiều. Nó sẽ giúp bạn hiểu mình đang làm cái quái gì.
* Trong công việc hằng ngày, hầu hết các level designer thường tập trung vào [bố cục](L3) và [blockout](L4).
