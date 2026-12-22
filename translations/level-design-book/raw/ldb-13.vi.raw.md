=== FILE ldb-13 ===
<<<PAGE process/layout.md (tiếp)>>>
## Tại sao phải thiết kế bố cục (layout)?

**Bố cục** có hai nghĩa tương tự nhau trong level design:

1. **cấu trúc tổng thể của level (màn chơi)**; *"bố cục rối rắm quá, tôi chẳng biết phải đi đâu"*
2. **bản vẽ tổng quan dùng để lập kế hoạch**, đôi khi được gọi là "topdown" vì nó được vẽ theo góc nhìn từ trên xuống; *"cậu vẽ xong bố cục chưa? sắp phải làm blockout (khối thô) rồi đấy"*

Bản vẽ bố cục có thể đơn giản hoặc phức tạp, mang tính biểu tượng hoặc tả thực, trừu tượng hoặc cụ thể. Nó có thể là nét vẽ nguệch ngoạc trên khăn giấy hay một bản vẽ mặt bằng (floor plan) chi tiết — hoàn toàn tùy tình huống!

**Một "bản vẽ bố cục tốt" là bất kỳ hình ảnh nào truyền đạt hiệu quả thiết kế cốt lõi.**

![phong cách phác thảo bố cục nào hiệu quả nhất với bạn? chính bạn phải tự quyết định](IMG108)

{% hint style="warning" %}
Nhưng hãy nhớ: *kế hoạch không phải phép màu.* **Một bản vẽ bố cục không thể cho bạn biết liệu level của bạn có ổn hay không**, chỉ có [blockout](L4) và [chơi thử (playtest)](L5) mới có thể bắt đầu trả lời câu hỏi đó. **Bố cục KHÔNG PHẢI là một level**, người chơi không bao giờ chơi trên bản vẽ của bạn.
{% endhint %}

![một lập trình viên đang xem bản vẽ bố cục bản đồ thế giới trên giấy cho Grand Theft Auto 1 (1996) của DMA Design, ảnh từ Steve Hammond [(qua Twitter)](L146)](IMG105)


<<<PAGE process/layout.md (tiếp)>>>
## Các khái niệm về bố cục (layout)

Khi thiết kế bố cục, hãy vận dụng những khái niệm thiết kế sau:

* [**Dòng chảy (flow)**](L10) **là cảm giác khi di chuyển quanh level (màn chơi).**
  * Người chơi di chuyển nhanh hay chậm, mượt mà hay đột ngột?
  * Dòng chảy mong muốn phụ thuộc vào [mục tiêu trải nghiệm](L150). Dòng chảy đột ngột không hề xấu.
  * [**Đường chính (critical path)**](L58) là lộ trình lý tưởng để hoàn thành một level.
  * [**Lưu thông (circulation)**](L151) là cách các kiến trúc sư ngoài đời thực tư duy về dòng chảy.
  * [**Chiều dọc (verticality)**](L127) là việc hỗ trợ dòng chảy theo phương thẳng đứng.
* [**Parti (ý tưởng cốt lõi của bố cục)**](L152) **là cấu trúc cốt lõi / ý tưởng chính của bố cục.**
  * Ý tưởng tổng thể nào gắn kết toàn bộ bố cục lại với nhau?
  * Một parti rõ ràng giúp bạn tập trung vào những phần quan trọng nhất của thiết kế.
* [**Kiểu bố cục (typology)**](L153) **nói về các khuôn mẫu và chức năng bố cục phổ biến.**
  * Đơn giản hóa cách bạn tư duy về bố cục
  * Bộ từ vựng thiết kế chung giúp bạn nghiên cứu các level khác và giao tiếp dễ dàng hơn.

![](IMG109)


<<<PAGE process/layout.md (tiếp)>>>
## Cách thiết kế bố cục (layout)

Không có một cách duy nhất tốt nhất để thiết kế bố cục. Mỗi người (và mỗi dự án) có thể làm bố cục theo một cách khác nhau. Nhưng nếu bạn thấy mông lung, hãy thử làm tất cả các bước sau:

1. [**Tiền sản xuất (Pre-production)**](L23): xác định các mục tiêu thiết kế
2. **Phác thảo nhỏ parti (Parti thumbnails)**: động não tìm các hình khối cốt lõi
3. **Sơ đồ bong bóng (Bubble diagrams)**: hình dung kích thước / dòng chảy (flow) giữa các khu vực
4. **Mặt bằng (Floor plan)**: phác thảo hình dạng phòng cụ thể chi tiết hơn
5. **Ghi chú gameplay (Gameplay markup)**: thêm nhãn và ghi chú thiết kế

Với các dự án game jam cá nhân nhỏ, cứ lập kế hoạch bố cục nhiều (hoặc ít) tùy thích.

Với các dự án nhóm lớn, hãy thử làm tất cả các bước này cùng nhau trên một bảng trắng chung.

![các bước lặp bản vẽ từ lưới trừu tượng (trái) đến mặt bằng (phải), trích từ "Architectural Graphics" của Francis Ching](IMG110)

### 1. Kế hoạch tiền sản xuất

Rất khó để thiết kế một thứ gì đó mà không có mục đích. Trong giai đoạn [**tiền sản xuất**](L23), chúng tôi cố gắng xác định và lên kế hoạch cho những gì mình muốn làm *trước khi* bắt tay vào làm.

Vì vậy trước khi vẽ bố cục, hãy xác định ít nhất một **mục tiêu trải nghiệm** (experience goal) cho người chơi*.* Người chơi nên học được gì, cảm thấy gì, hoặc làm gì trong level (màn chơi) này?

Bạn có thể viết các mục tiêu trải nghiệm cụ thể *("dạy người chơi cách nhảy kép trong một đường cống khoa học viễn tưởng suốt 5 phút")* hoặc trừu tượng hơn *("cảm thấy hòa làm một với thiên nhiên").* Nhưng càng cụ thể = càng dễ thiết kế.

![bảng phân nhịp (beat board) dùng để lập kế hoạch cho The Last Of Us (2012) của Naughty Dog; từ triển lãm "Videogames" tại Bảo tàng Victoria & Albert ở London](IMG111)

Khi đã có một vài mục tiêu, bạn có thể lập kế hoạch [**nhịp độ (pacing)**](L24)**,** tức chuỗi các sự kiện và hoạt động cụ thể giúp biến mục tiêu trải nghiệm thành hiện thực.

Ví dụ, nếu mục tiêu trải nghiệm của bạn là *"chạy trốn khỏi con quái vật đáng sợ"* thì bạn cần chia nhỏ trải nghiệm đó thành các **nhịp (beat)** cụ thể hơn -- chẳng hạn *"(1) nghe tiếng em bé khóc sau cánh cửa, (2) lộ diện con gấu zombie đang phát ra tiếng khóc em bé, (3) nhảy qua cửa sổ để thoát khỏi con quái vật."* (Kế hoạch đơn giản này đã giúp ích rất nhiều rồi, giờ chúng tôi biết mình sẽ cần một cánh cửa, một cửa sổ, một con gấu...)

    *Để tìm hiểu thêm về việc lập kế hoạch mục tiêu trải nghiệm, xem* [*Tiền sản xuất*](L23)*.*

    *Để tìm hiểu thêm về việc lập kế hoạch hoạt động và nhịp (beat), xem* [*Nhịp độ*](L24)*.*

### 2. Phác thảo nhỏ parti

Trong kiến trúc, [**parti (ý tưởng cốt lõi của bố cục)**](L152) là hình khối / ý tưởng cơ bản của toàn bộ công trình.

    a. phác thảo một *sơ đồ nhỏ đơn giản* (**thumbnail**)\
    b. đặt nhãn cho nó bằng một cụm từ ngắn

Kiểu hình khối cơ bản nào phù hợp với mục tiêu trải nghiệm / kế hoạch nhịp độ của bạn?

Parti có thể mang tính biểu tượng ("con thuyền lật úp") hoặc trừu tượng ("khối hộp bị khoét rỗng"), hoặc tập trung vào cách con người sử dụng công trình ("lõi trung tâm tách biệt khu công cộng và riêng tư"), hay mối quan hệ với môi trường xung quanh ("ngón tay vươn vào khu rừng").

Hoặc bạn cứ việc **thả trôi theo cảm hứng** với vài hình khối rồi tính tiếp sau. Mục đích là bắt đầu tư duy bằng hình ảnh mà không gặp áp lực nào. Nếu bạn không thích một parti nào đó, chẳng sao cả, cứ vẽ nguệch ngoạc cái khác thôi.

![các sơ đồ parti từ cuốn "101 Things I Learned in Architecture School" của Matthew Frederic](IMG112)

#### **LỜI KHUYÊN CHO PHÁC THẢO NHỎ PARTI**

* **Vẽ ít nhất 5-10 bản phác thảo nhỏ** để tạo ra nhiều hướng tiếp cận. Nếu bạn vẽ 100 parti, thì ít nhất một trong số đó *chắc chắn* sẽ tốt, bởi vì không thể nào thiết kế ra tận 100 công trình tệ hại được. Bạn vẽ càng nhiều, xác suất càng đứng về phía bạn.
* **Đừng tốn quá nhiều thời gian cho mỗi bản vẽ.** Đôi khi bạn chỉ cần 30 giây vẽ nguệch ngoạc vài nét là đã đủ diễn đạt ý tưởng cốt lõi rồi.
* **Nếu bạn không đặt tên cho nó được thì có lẽ nó vẫn còn quá thô sơ**. Hãy thử vẽ lại theo cách khác, hoặc xoay tờ giấy 180 độ để hình dung nó từ một góc nhìn khác.

### 3. Sơ đồ bong bóng

Mở rộng parti hứa hẹn nhất thành một **sơ đồ bong bóng:** một cụm các hình bầu dục khác nhau mà mỗi hình tượng trưng cho một căn phòng khác nhau.

    a. vẽ một **bong bóng** cho từng phần của parti\
    b. gắn nhãn cho từng bong bóng\
    c. vẽ mũi tên để nhấn mạnh các kết nối hoặc hướng di chuyển nhất định

Mục tiêu của sơ đồ bong bóng là xác lập **tỷ lệ** và **mối quan hệ** trong level của bạn. Cái gì cần phải lớn? Cái gì cần kết nối với cái gì?

Đừng lo về chi tiết vội. Bước này là về tính logic của các không gian.

Hãy nhìn vào ví dụ sơ đồ bong bóng bên dưới. Những không gian nào kết nối với phòng khách và tại sao? Tại sao phòng tắm lại nằm ở đó? Phòng ngủ ở đâu? Nếu ai đó không thể dùng cầu thang thì họ sẽ sống trong ngôi nhà này thế nào?

![ví dụ sơ đồ bong bóng của ngôi nhà F10 House ở Chicago, từ cuốn The Architecture Handbook: A Student Guide to Understanding Buildings của Masengarb và cộng sự](IMG113)

#### LỜI KHUYÊN CHO SƠ ĐỒ BONG BÓNG

Vài sơ đồ bong bóng đầu tiên của bạn sẽ có vấn đề và nảy sinh những câu hỏi mới. Một số bong bóng sẽ quá lớn hoặc quá nhỏ, hoặc chạm nhầm sang bong bóng khác. Có thể có vài bong bóng bạn quên thêm vào? Hoặc có thể lại có quá nhiều bong bóng.

* **Một sơ đồ bong bóng tệ lại là điều tốt.** Điều đó có nghĩa là bạn đã phát hiện ra vấn đề thiết kế từ sớm, và bạn có thể vẽ cái khác để thử cách sắp xếp khác.
* **Vẽ ít nhất 3 sơ đồ bong bóng** để hình dung nhiều cách bố trí và kích thước khác nhau.
* **Bạn có thể đi chệch khỏi parti.** Mục đích của parti là giúp bạn bắt đầu vẽ các bong bóng. Nếu nó không còn giúp ích nữa thì cứ bỏ qua.

### 4. Mặt bằng

Trong kiến trúc, bản vẽ bố cục nhìn từ trên xuống được gọi là **mặt bằng**.

    a. tưởng tượng một **mặt cắt bằng (plan cut)**, tức một lát cắt ngang tưởng tượng đi qua công trình\
    b. vẽ các hình khối kết cấu *bên dưới* mặt cắt bằng này -- các đoạn tường, khung cửa, cửa sổ, cùng các đồ nội thất hoặc vật cố định quan trọng\
    c. để vẽ các vật thể liên quan nằm *bên trên* mặt cắt bằng, hãy dùng nét đứt hoặc nét chấm

Trong hình minh họa bên dưới, hãy chú ý cách Ching sử dụng nhiều kiểu nét, độ dày nét, đổ bóng và mảng sắc độ khác nhau để phân biệt các phần của mặt bằng. Ching vẽ tường bằng nét dày và đậm hơn, nhưng dùng nét mảnh hơn để đánh dấu cầu thang hoặc phân định các khu vực trong nhà, và dùng nét nhạt hơn cho vòng cung mở của cánh cửa xoay.

![các kỹ thuật vẽ mặt bằng khác nhau từ cuốn "Architectural Graphics" (ấn bản thứ 6) của Francis D. K. Ching](IMG114)

#### LỜI KHUYÊN KHI VẼ MẶT BẰNG

* **BẮT ĐẦU TỪ CÁI LỚN**. Tận dụng cả trang giấy. Bắt đầu với các hình khối chính lớn rồi dần dần đi xuống các chi tiết nhỏ hơn như cửa ra vào và cửa sổ. Đừng vẽ chi tiết đến 100%.
* **CỨ VUÔNG VỨC VÀO**. Hình chữ nhật dễ dựng hơn nhiều so với các góc kỳ quặc hay tường cong. Khoảng \~90%+ các góc của bạn nên là góc 90 độ và căn thẳng theo lưới.
* **DÙNG TỪ 2 ĐỘ DÀY NÉT TRỞ LÊN**. Sử dụng các độ dày nét khác nhau cho các loại tường khác nhau.
* **CÂY BÚT LỢI HẠI HƠN.** Để vẽ bố cục nhanh, hãy dùng bút mực hoặc bút chì.
* **CHÚNG TA KHÔNG PHẢI KIẾN TRÚC SƯ.** Chỉ vẽ mức tối thiểu cần thiết để hình dung trải nghiệm người chơi.

{% embed url="<https://www.youtube.com/watch?v=y5zZ2hj5tJ4>" %}

### 5. Ghi chú gameplay

**Đánh dấu (markup)** và gắn nhãn các phần quan trọng của bản vẽ bố cục.

* [**Dòng chảy**](L10)**.** Với các level chơi đơn (singleplayer), hãy vẽ hoặc đánh dấu [đường chính (critical path)](L58). Với các map nhiều người chơi (multiplayer), hãy tô bóng nhẹ hoặc làm nổi bật các khu vực spawn của mỗi đội và tuyến [lưu thông (circulation)](L151) chính.
* **Khu vực.** Gắn nhãn các khu vực lớn và cột mốc (landmark). Với các map nhiều người chơi mang tính cạnh tranh, hãy bắt đầu nghĩ đến các ["tên gọi vị trí" (callout)](L154) khả dĩ.
* **Vật thể trong game.** Đánh dấu các mục tiêu quan trọng, NPC, vật phẩm, bẫy, v.v. đóng vai trò thiết yếu để hiểu trải nghiệm người chơi. Nhưng đừng làm rối bản vẽ bằng quá nhiều thứ.

![hãy chú ý lượng ghi chú gameplay dày đặc trong bản vẽ bố cục đẳng cự (isometric) cho "Nova Prospekt" trong Half-Life 2 của Eric Kirchmer, trích từ sách artbook Half-Life 2: Raising The Bar](IMG115)

![hãy chú ý các mũi tên dòng chảy người chơi trong bản vẽ bố cục đẳng cự cho một câu đố trong Portal 2, từ tạp chí Game Informer, tháng 3 năm 2010](IMG116)

![bảng trắng thật của Valve với bản vẽ bố cục đẳng cự + dàn ý nhịp độ, dùng để lập kế hoạch cho Half-Life 2: Episode Two... tuy nhiên, lưu ý rằng bản vẽ này hơi khác so với bản game chính thức; ảnh của Phil Co ([qua Interlopers.net](L147))](IMG106)


<<<PAGE process/layout.md (tiếp)>>>
## Ví dụ về các bản vẽ bố cục (layout)

### "Nova Prospekt" cho Half-Life 2 (Valve), bởi Eric Kirchmer và David Sawyer

Khoảng 2/3 chặng đường của tựa game FPS chơi đơn (singleplayer) Half-Life 2 (2004), người chơi phải chiến đấu băng qua một khu phức hợp nhà tù đổ nát tên là Nova Prospekt. Đây là một chương dài đầy rẫy các encounter (trận chạm trán) cận chiến nhiều tầng với những toán địch di chuyển nhanh, được thiết kế để tận dụng triệt để vũ khí "bugbait" của người chơi nhằm ra lệnh cho lũ quái vật "antlion" biết bay tấn công binh lính địch.

* [Nghiên cứu](L37): lấy cảm hứng đậm nét từ Nhà tù Liên bang Alcatraz ở San Francisco, California
* [Kiểu bố cục (typology)](L153): các đấu trường tầng trệt được bao quanh hai bên bởi những lối đi trên cao (catwalk) hẹp và các phòng giam, thường xuyên có cổng chắn
* [Encounter](L7): được thiết kế theo từng dãy nhà, từng căn phòng, mỗi khu vực mang đến một ý tưởng trọng tâm tạo thêm biến tấu mới cho không gian chạm trán giữa Antlion và Combine xuyên suốt cả chương

![bản đồ Alcatraz (trái) và sơ đồ bong bóng khu phòng giam Nova Prospekt (phải), trích từ sách artbook "Half-Life 2: Raising The Bar"](IMG117)

Hãy để ý cách bản vẽ kế hoạch Nova Prospekt (ở trên, bên phải) là một bản vẽ bố cục tương đối đơn giản, đánh dấu các khu vực và cách người chơi có thể tiến qua chúng. Nó lược bỏ từng căn phòng và hành lang riêng lẻ bên trong mỗi tòa nhà. Đây là hình vẽ bố cục cho cả một nhóm level (màn chơi), chứ không chỉ một level. Về cơ bản nó là một sơ đồ bong bóng, tập trung vào diện tích chiếm chỗ của từng khu vực và tính kết nối của nó.

Đối với từng khu phòng giam và từng encounter riêng lẻ, họa sĩ concept của Valve là Eric Kirchmer đã lồng ghép trực tiếp ghi chú level design và gameplay vào các bản phác thảo concept art — vốn nhiều khả năng là kết quả của những buổi thiết kế nhóm trên bảng trắng. Các trận chạm trán chiến đấu này có những dòng chảy (flow) được định sẵn với các "lời giải" theo đường chính (critical path) lý tưởng hóa, xem mỗi trận đánh như một câu đố cần giải. Những bản phác thảo này đã cung cấp tài liệu thiết kế quý giá để level designer David Sawyer dựa vào đó làm blockout (khối thô) và dựng bản mẫu.

Trong tất cả các bản vẽ bố cục đẳng cự, hãy chú ý phần ghi chú gameplay rất dày đặc: vị trí bắt đầu của người chơi, các mũi tên đường chính, và việc dùng nhiều nhãn chữ để giúp chúng ta hình dung trải nghiệm người chơi.

![các bản vẽ bố cục đẳng cự cho nhiều encounter khác nhau ở Nova Prospekt, trích từ sách artbook "Half-Life 2: Raising The Bar"](IMG118)

### "Untitled" cho Quake 1, bởi Andrew Yoder

Với level Quake chơi đơn của mình, nhà thiết kế Andrew Yoder đã lặp đi lặp lại quá trình tinh chỉnh cho một trận chạm trán điểm nhấn (setpiece encounter) xoay quanh những chiếc lồng treo giữa phòng. Ở đây, Yoder liên tục chuyển đổi linh hoạt qua lại giữa bố cục và [blockout](L4), đôi khi bỏ hẳn cả căn phòng rồi quay lại thiết kế bằng các bản phác thảo bố cục. Dưới đây là [một số ghi chú của anh ấy](L155):

![các bản phác thảo bố cục level kèm góc nhìn phối cảnh (bút mực trên giấy), do Andrew Yoder cung cấp](IMG119)

> "Quy trình của tôi xoay quanh việc lặp đi lặp lại, đôi khi điều đó có nghĩa là phải lùi lại các giai đoạn lập kế hoạch. \[...] Đôi lúc tôi dành cả tiếng đồng hồ tinh chỉnh một khu vực rồi bỗng thấy nó *vào khớp*. Những lúc khác tôi cũng tốn chừng ấy thời gian, rồi ờm, có lẽ tốt nhất là gác nó sang một bên và thử thứ khác. \[...] Làm sao tôi biết được? Có một trực giác đến từ kinh nghiệm làm các level tương tự trước đây. Ngoài ra còn có một loạt quy tắc kinh nghiệm và khuôn mẫu để đối chiếu. Người chơi có biết mục tiêu là gì không? Họ có thể đoán trước lời giải và lên kế hoạch cho nó không?"

Hãy chú ý cách đánh số, lượng ghi chú dồi dào, việc gắn nhãn các phần khác nhau của bản phác thảo, và việc thỉnh thoảng dùng phác thảo nhỏ phối cảnh để làm rõ cấu trúc tổng thể. Phác thảo nhỏ phối cảnh đặc biệt hữu ích khi bố cục level có thay đổi về độ cao — thứ vốn rất khó thể hiện bằng góc nhìn từ trên xuống.

Sự đa dạng của các bản phác thảo cùng phần ghi chú dày đặc giúp Yoder truyền đạt rõ ý đồ thiết kế của mình. Quy trình làm bố cục giúp Yoder gọi tên và diễn đạt rành mạch các vấn đề thiết kế.

![ảnh chụp màn hình phần blockout khu vực lồng treo thành phẩm trong Quake 1, do Andrew Yoder cung cấp](IMG120)

### "Automata - TV Station" cho Watch Dogs 2 (Ubisoft), bởi Iuliu-Cosmin Oniscu

Với tựa game thế giới mở về hacking Watch Dogs 2, nhà thiết kế Iuliu-Cosmin Oniscu đã xây dựng một nhiệm vụ có nhiều mục tiêu, lối vào và đường chính.

Trong bài viết ["Watch Dogs 2 — Automata - nhìn lại quá trình level design"](L156), anh đính kèm các bản vẽ bố cục với rất nhiều ghi chú gameplay và tối giản chi tiết kiến trúc:

![bố cục Đài truyền hình WKZ Station trong "Automata" của Watch Dogs 2, do nhà thiết kế Iuliu-Cosmin Oniscu vẽ](IMG121)

Một số ghi chú và ý đồ của nhà thiết kế:

> *Trong tình huống cụ thể này, điểm mấu chốt là người chơi có thể đi xuyên qua tia laser và kích hoạt báo động, nhưng họ cũng có thể:*
>
> * *Vô hiệu hóa tia laser khi tên lính gác đi tuần ra xa khỏi chúng, rồi tiến vào vùng đỏ và hạ gục AI trong im lặng.*
> * *Dùng Camera gắn trên tường để do thám khu vực bằng cách chuyển qua lại giữa các góc máy camera. Đến thời điểm này trong game, đây đã là một cách do thám không gian bên trong rất quen thuộc.*
> * *Dùng drone để khám phá hành lang và vô hiệu hóa lính gác.*
>
> *Hành lang phía sau đó còn có một loạt hộp nối điện được đặt có chủ đích, có thể hack để vô hiệu hóa hai tên lính gác cùng một lúc.*

Hãy để ý bản vẽ của level designer (hình trên) đơn giản hơn rất nhiều so với bản dựng thực tế trong game (hình dưới). Các chi tiết kiến trúc, đồ nội thất, và thậm chí cả một số yếu tố gameplay như NPC trung lập và camera gắn tường đều không xuất hiện trên bản vẽ bố cục. Chẳng có thứ nào trong số đó liên quan đến việc lập kế hoạch cho mục tiêu trải nghiệm cốt lõi là vượt qua hệ thống an ninh bằng cách hạ gục các NPC lính gác.

Bài học ở đây là: **đừng làm rối bản vẽ bố cục của bạn bằng những chi tiết thiết kế không cần thiết.**

![góc nhìn người chơi tại sảnh WKZ Station hoàn thiện trong "Automata" của Watch Dogs 2, bởi Iuliu-Cosmin Oniscu](IMG122)

### "Warpath" cho Team Fortress Classic (Valve), bởi Robin Walker và cộng sự

Trong tựa game bắn súng nhiều người chơi (multiplayer) theo lớp nhân vật Team Fortress Classic (1999), "Warpath" là một map chiếm điểm kiểm soát ("CP" — control point) được thiết kế hợp tác bởi Robin Walker và nhóm của ông tại Valve. Chế độ chơi CP của TFC tương tự như các chế độ CP hiện đại trong Team Fortress 2 hay Overwatch, nơi hai đội cạnh tranh để chiếm toàn bộ các điểm kiểm soát dọc theo một tuyến đường trung tâm.

* [Dòng chảy](L10): một tuyến trung tâm kèm các lối đi phụ, tổng cộng 5 điểm kiểm soát với các phòng spawn động
* [Cân bằng](L6): map đối xứng, cả 9 lớp nhân vật đều phải hữu dụng, tấn công / phòng thủ đều khả thi tại mỗi CP
* [Kiểu bố cục](L153): chuỗi hạt (beaded necklace), một hành lang dài uốn lượn điểm xuyết các đấu trường cho từng CP

![so sánh kế hoạch ban đầu với bố cục level cuối cùng; hình ảnh "Warpath" trong Team Fortress Classic](IMG123)

Trong cuốn artbook "Raising The Bar" của Half-Life 2, Walker kể chi tiết quy trình của họ và cách việc vẽ bố cục góp phần vào quy trình level design nhiều người chơi theo nhóm:

> *"Sau các cuộc thảo luận thiết kế ban đầu, các map được nhóm thiết kế phác thảo ra, rồi các level designer xây dựng chúng. Khi phiên bản đầu tiên hoàn thành, quá trình chơi thử (playtest) định kỳ bắt đầu. Rất nhiều thay đổi đã được thực hiện trong suốt chu kỳ chơi thử, **thường dẫn đến những thay đổi cực kỳ lớn so với kế hoạch ban đầu của map.** \[...] \[Warpath] là map TF đầu tiên mà các đội hồi sinh ở những vị trí khác nhau tùy thuộc vào khu vực kiểm soát nào đội của họ đang nắm giữ, và điều này dẫn đến một chu kỳ thử nghiệm kéo dài với các điểm hồi sinh bị dời đi dời lại rất nhiều lần."*  \
> \-- Robin Walker, trích từ "Half-Life 2: Raising The Bar", tr. 48 (chúng tôi nhấn mạnh)

Trong bản vẽ ở trên, hãy chú ý các điểm kiểm soát được đánh số và các tên gọi vị trí (callout) được gắn nhãn. Mỗi khu vực điểm kiểm soát giống như một đấu trường thu nhỏ / parti (ý tưởng cốt lõi của bố cục), với những nhãn cột mốc (landmark) cụ thể: bệ bắn tỉa, đường hầm, vòm đá, doanh trại, v.v. **Hãy đặt tên và định chủ đề cho các khu vực trên map ngay từ đầu.** Các nhãn này cũng làm nổi bật những phần quan trọng nhất, mang tính then chốt đối với mục tiêu trải nghiệm của map.

Cũng hãy lưu ý rằng bản vẽ chỉ thể hiện một nửa map, nơi trục đối xứng gương chia đôi tại cây cầu trung tâm. Vì họ đã quyết định từ trước rằng bố cục map sẽ đối xứng, nên vẽ cả map là không cần thiết. **Vì thế, các ràng buộc thiết kế sẽ ảnh hưởng đến cách bạn vẽ bố cục của mình.**

![đấu trường cây cầu trung tâm, nhìn về hướng nam từ bệ bắn tỉa của đội Xanh; "Warpath" trong Team Fortress Classic](IMG124)
