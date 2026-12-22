=== FILE ldb-17 ===
<<<PAGE process/blockout.md (tiếp)>>>
## Tại sao phải dựng blockout (khối thô)?

**Blockout** (còn gọi là **blockmesh** hay **graybox**) là bản phác thảo 3D sơ bộ của một level (màn chơi), được dựng từ những hình khối 3D đơn giản, chưa có bất kỳ chi tiết hay tài nguyên mỹ thuật hoàn thiện nào.

Mục tiêu của nó là tạo nguyên mẫu, thử nghiệm và điều chỉnh các hình khối nền tảng của level.

Trong hình bên dưới, hãy để ý sự khác biệt giữa phiên bản blockout và phiên bản chính thức khi phát hành. Một hình khối có thể khởi đầu chỉ là một cục xám xịt -- rồi sau nhiều tháng [chơi thử (playtest)](L5) và [lên mỹ thuật (art pass)](L8), khối đó biến thành một chồng thùng phuy... hoặc có khi bị xóa sạch luôn.

![so sánh giữa blockout và bản lên mỹ thuật hoàn chỉnh cho map "Docks" trong Call of Duty: Modern Warfare (2019) của Brian Baker](IMG150)

Blockout **hỗ trợ việc thử nghiệm**.

Xóa bỏ hoặc dựng lại vài khối hình học blockout sơ sài thì rất "rẻ", nhưng vứt đi thành quả đã [lên mỹ thuật](L8) hoàn thiện lại vô cùng "đắt đỏ" và lãng phí.

Khi bạn chưa tự tin về cấu trúc của level, tốt nhất hãy cứ giữ nó ở trạng thái "rẻ" cho đến khi nó thực sự sẵn sàng để trở nên "đắt đỏ".

Bạn không thể chơi thử một tài liệu thiết kế hay một bản phác thảo bố cục (layout), **nhưng bạn có thể chơi thử một bản blockout** và đánh giá [dòng chảy (flow)](L10), [độ cân bằng](L6), [thiết kế encounter (trận chạm trán)](L7), và [kích thước chuẩn (metrics)](L25) của nó. Đây chính là giai đoạn thiết kế mà cuối cùng bạn cũng bắt đầu khám phá ra liệu những ý tưởng đó có hiệu quả hay không. Blockout mới chỉ là bước khởi đầu.

> *"... Nếu xét rằng \[Neon White] phát hành với hơn 100 level, cả đội đã làm ra số lượng level bị vứt bỏ nhiều “gấp đôi” chừng đó, và chỉ riêng \[level] Smackdown đã trải qua hơn 50 lần chỉnh sửa, nghĩa là chúng ta đang đối mặt với hàng nghìn lần tinh chỉnh và thiết kế lại xuyên suốt cả tựa game. \[...] Ba năm sau, Smackdown mới hoàn thiện."*
>
> *-- trích từ* [*How A Neon White Level Is Made*](L176) *của Blake Hester, Game Informer #350*

![bản blockout sơ khai của "Smackdown" trong Neon White (2022) của Ben Esposito, Russell Honor, và Carter Piccollo [(qua Game Informer)](L176)](IMG149)


<<<PAGE process/blockout.md (tiếp)>>>
## Các khái niệm cốt lõi

Khi dựng blockout (khối thô), hãy cân nhắc những khía cạnh sau:

* [**Khối (massing)**](L13) là cảm giác chung về thể tích và sức nặng mà các hình khối truyền tải.
  * *Công trình này dày dặn / nặng nề, hay mỏng manh / nhẹ nhàng? Đây là loại không gian gì?*
  * [Địa hình cảnh quan](L83) cần được cân nhắc đặc biệt.
  * [Bố cục thị giác (composition)](L26) hiện đang bị đề cao quá mức trong văn hóa level design ngày nay.
* [**Kích thước chuẩn (metrics)**](L25) là tỷ lệ, số đo và tương quan kích thước tổng thể của level (màn chơi).
  * *Khu vực này quá to hay quá nhỏ? Người chơi có chui lọt căn phòng này không?*
  * ví dụ về các thông số đo lường hữu ích: [kích thước chuẩn của Doom](L109), [kích thước chuẩn của Quake](L110)
* [**Định hướng (wayfinding)**](L11) là quá trình tìm đường của người chơi để nắm bắt cấu trúc của map.
  * *Làm sao để giúp người chơi tìm thấy* [*đường chính (critical path)*](L14) */ lối ra của level? Người chơi có cảm thấy quá lạc lối không?*
* [**Chơi thử (playtest)**](L5) là khi bạn tiến hành một thí nghiệm để xem level có đạt được các mục tiêu thiết kế hay không.
  * *Phần lớn người chơi có hoàn thành được level không? Các* [*encounter (trận chạm trán)*](L7) *có hiệu quả không? Level có* [*cân bằng*](L6) *không?*
  * Chơi thử thực sự rất quan trọng. Đó là toàn bộ lý do để làm blockout.

{% embed url="<https://www.youtube.com/watch?v=5Cv30vCgPso>" %}
video ví dụ về blockout - ["Uncharted: The Lost Legacy - Train Level Early Prototype" ](L177)của Matthew Gallant
{% endembed %}


<<<PAGE process/blockout.md (tiếp)>>>
## Các phương pháp dựng hình

Có năm phương pháp dựng level (màn chơi) 3D phổ biến trong game:

* **Hình khối cơ bản (primitives):** sắp xếp các hình khối đơn giản như hình lập phương và hình hộp.
* **Brush / dựng hình 3D (modeling):** tạo các hình khối 3D ngay trong trình chỉnh sửa level.
* **Bộ module (modular kit):** ghép các mảnh dựng sẵn lại với nhau, giống như chơi Lego.
* **Điêu khắc (sculpting):** "vẽ" các hình khối 3D tự nhiên, hữu ích cho địa hình cảnh quan.
* **Đường cong spline (splines):** tạo các đường cong toán học để tự động sinh ra hình học theo thủ tục

### Hình khối cơ bản (Primitives)

**Hình khối cơ bản (primitives)** là những hình 3D đơn giản, như các khối lập phương và hình hộp màu xám có sẵn trong trình chỉnh sửa game.

Di chuyển / xoay / phóng to thu nhỏ các hình khối. Sắp xếp chúng cạnh nhau, chồng lên nhau để tạo thành những cụm hình phức tạp hơn.

Đây là một phương pháp dựng blockout (khối thô) mạnh mẽ đến bất ngờ. Bạn luôn có thể áp dụng cách này trong bất kỳ engine hay công cụ 3D nào, nhưng bạn sẽ sớm gặp giới hạn khi muốn dựng blockout cho thứ gì đó vượt ra ngoài những tòa nhà vuông vức đơn giản.

<details>

<summary>Lời khuyên khi dựng blockout bằng hình khối cơ bản...</summary>

Hãy chú ý đến [**kích thước chuẩn (metrics)**](L25)**,** việc xác lập tỷ lệ khá hóc búa đấy.

Để làm một **đoạn dốc (ramp)**: tạo một khối hộp dài, rộng, mỏng rồi xoay cho nghiêng xuống. Để làm **cầu thang**: đừng tự hành xác, cứ làm một đoạn dốc thay thế là được

Để làm một **ô cửa đi:** chừa một khoảng trống giữa hai bức tường, không cần khung cửa. Để làm một **ô cửa sổ:** tạo khoảng trống giống cửa đi rồi chèn thêm một bức tường thấp ngang thắt lưng

</details>

![sơ đồ khối (massing) theo chiều kích của Francis Ching, trích từ "Architecture: Form, Space, and Order"](IMG151)

### Brush / dựng hình 3D

**Brush** là các hình khối 3D ít đa giác (low poly) đơn giản được dựng ngay trong trình chỉnh sửa level.

Đây là phương pháp dựng level chủ đạo của cả ngành game suốt thập niên 1990-2000.

Chúng tôi cực kỳ khuyên dùng phương pháp này vì nó mang lại khả năng kiểm soát cao nhất và cảm giác thủ công nhất, nhưng đáng tiếc là phần lớn các game engine hiện đại lại có công cụ dựng hình bằng brush khá tệ. Tìm ra một quy trình làm việc ở đây có thể hơi khó nhằn.

<details>

<summary>Lời khuyên khi dựng blockout bằng brush / low poly...</summary>

Dùng một **công cụ dựng hình 3D** chú trọng vào hình học low poly.

* Unity: [ProBuilder](L178) dùng tạm ổn, nhưng [SabreCSG](L179) / [RealtimeCSG](L180) chuyên biệt hơn
* Unreal: dùng [CubeGrid](L181) + [Modeling Tools](L182) (hoặc [Mesh Tool](L183))
* nếu engine hỗ trợ file .MAP hoặc .BSP, hãy dùng [TrenchBroom](L184)

Dùng **kích thước lưới lớn và thô** dựa trên [kích thước chuẩn](L25), cụ thể là *chiều rộng của nhân vật người chơi.*

* [Doom](L109) hoặc [Quake](L110): nhân vật rộng 32u = đặt lưới là 32 hoặc 64
* Unity: nhân vật rộng 1m = đặt lưới là 1 hoặc 2
* Unreal: nhân vật rộng 60uu = đặt lưới là 50 / 100, hoặc 64 / 128

</details>

![dựng hình 3D đơn giản bằng "brush" trong TrenchBroom; ảnh GIF minh họa của Benoit "Bal" Stordeur](IMG152)

### Bộ module (Modular kit)

Ghép khớp các mảnh kiến trúc dựng sẵn từ một bộ **linh kiện module**.

Tuy nhiên, nếu bộ kit được thiết kế dở hoặc cấu hình kém, nó sẽ rất khó dùng. Nếu bạn là người mới, tốt nhất đừng cố tự làm bộ kit riêng -- cứ tải sẵn một bộ về dùng thay vào đó.

    *Để tìm hiểu thêm về việc lập kế hoạch, đo đạc và xây dựng bộ module, xem* [*Thiết kế bộ module*](L128)*.*

    *Để lấy link tải các bộ module làm nguyên mẫu miễn phí, xem* [*Tài nguyên.*](L21)

<details>

<summary>Lời khuyên khi dựng blockout bằng bộ module...</summary>

**Thiết lập Lưới (Grid) và bật Bắt điểm theo lưới (Grid Snapping)** (hướng dẫn: [Unity](L185), [Unreal](L186))

* dùng lưới lớn và thô dựa trên kích thước module
* ví dụ: nếu các module tường rộng 5m, thì đặt lưới là 5

**Dùng bắt điểm theo đỉnh (vertex snapping)** để căn chỉnh các module thật chính xác (hướng dẫn: [Unity](L187), [Unreal](L188))

Cứ **tải một bộ kit có sẵn về dùng.**

</details>

![bộ module blockout "graybox" dùng để tạo nguyên mẫu level trong Skyrim, ảnh của Joel Burgess](IMG153)

### Điêu khắc (Sculpting)

Hầu hết các engine hiện đại đều có **công cụ điêu khắc** cho phép bạn vẽ và làm biến dạng một mặt phẳng.

Chúng tôi chỉ dùng cách này để tạo những hình khối lớn, mượt mà như địa hình và cảnh quan; nó rất tệ cho các bề mặt cứng như nhà cửa.

Nhưng nếu địa hình cảnh quan là trọng tâm của dự án, bạn không thể tránh khỏi việc điêu khắc.

    *Để tìm hiểu thêm về điêu khắc và thiết kế địa hình, xem* [*Địa hình cảnh quan*](L83)*.*

<details>

<summary>Lời khuyên khi dựng blockout bằng điêu khắc...</summary>

**Điêu khắc rất dễ khiến người mới xao nhãng.** Tạo ra một ngọn núi chỉ với một cú nhấp chuột vừa vui vừa cho cảm giác quyền năng đến mức bạn sẽ quên béng mất việc làm level design. Cẩn thận đấy! Đừng để công cụ điêu khắc quyến rũ bạn!

**Dùng cọ cỡ lớn** và tập trung vào các khối hình cốt lõi to lớn trước.

**Xác định các mặt nền phẳng** bằng cọ [Set Height (Unity)](L189) hoặc [Flatten Target (Unreal)](L190)

**Điêu khắc các con dốc thành từng bậc thang** để định rõ độ dốc, sau đó mới làm mượt.

**Tránh các công cụ xói mòn (erosion) / tạo địa hình tự động,** bạn cần kiểm soát được thiết kế của mình.

</details>

![điêu khắc địa hình cảnh quan cho vùng "Nagrand" trong World of Warcraft: Legion](IMG154)

### Đường cong spline (Splines)

**Đường cong spline (splines)** là những đường cong vô hình có khả năng sinh ra hình học dọc theo đường đi của chúng.

Các đường cong này cũng có tính *không phá hủy (non-destructive)*; bạn có thể chỉnh sửa đường spline bất cứ lúc nào và tạo lại phần hình học của nó.

Spline cực kỳ lý tưởng để dựng blockout các dạng tuyến tính uốn lượn như đường sá hay sông ngòi, đồng thời nó cũng có thể tự động làm biến dạng địa hình xung quanh.

Bạn cũng có thể dùng spline để tạo các khu vực phi tuyến tính và nhà cửa, nhưng kiểu quy trình này không phổ biến và thường đòi hỏi phải có công cụ tự viết riêng.

<details>

<summary>Lời khuyên khi dựng blockout bằng spline...</summary>

Giống như điêu khắc, **spline rất dễ khiến người mới xao nhãng.** Nghịch spline vui đến nỗi bạn sẽ quên luôn việc làm level design. Đừng để spline quyến rũ bạn!

**Công cụ spline mỗi nơi một khác.** Chúng mới chỉ phổ biến từ giữa thập niên 2010. Unreal có sẵn bộ hỗ trợ tuyệt vời cho [Blueprint Splines](L191). Người dùng Unity kém may mắn hơn và phải thử đủ loại plugin như [SplineMesh](L192) hoặc [tự code spline của riêng mình](L193).

**Spline không phải phép màu.** Nếu bạn muốn làm bất cứ thứ gì phức tạp hơn đường sá, sông ngòi hay cầu cống, thường sẽ cần công cụ tùy biến riêng và rất nhiều sự hỗ trợ từ đội ngũ mỹ thuật.

</details>

![ảnh GIF động của một cây cầu sinh tự động bằng spline trong Unreal Engine 4; của Peter Severud (qua Artstation)](IMG155)

{% hint style="warning" %}
**Tại sao không dùng công cụ mỹ thuật 3D như Blender, Maya, Max hay SketchUp để dựng blockout?**

Mọi người vẫn hay tranh luận về chuyện này**.** Quan điểm của chúng tôi là: các công cụ mỹ thuật 3D không cho phép bạn tinh chỉnh gameplay, va chạm (collision), encounter (trận chạm trán) hay vật phẩm. Việc chơi thử (playtest) trở nên chậm chạp và ít thường xuyên hơn.

*Ví dụ: trong một tựa game AAA giấu tên, chỉ việc dời một tảng đá thôi cũng đòi hỏi một quy trình nhiều bước kéo dài cả tiếng đồng hồ: (1) nạp bản build debug, (2) tìm xem file nào chứa vật thể đó, (3) mở Maya, (4) sửa file, (5) biên dịch lại game, (6) nạp lại bản build debug lần nữa để xác nhận thay đổi.*
{% endhint %}


<<<PAGE process/blockout.md (tiếp)>>>
## Cách dựng blockout (khối thô)

Đây là một quy trình tổng quát. Nếu bạn là người mới, hoặc đang ở giai đoạn đầu của một dự án mới, hãy cố gắng làm đủ mọi bước. Dần dần bạn sẽ tự cá nhân hóa quy trình và phong cách riêng của mình.

1. **Phác thảo bố cục (layout)**
2. **Thêm mặt nền, hình người đo tỷ lệ, tường**
3. **Chơi thử (playtest)**
4. **Thay đổi hướng đi, lặp lại chỉnh sửa và chơi thử lại**
5. **Lặp lại bước 4 cho đến khi hoàn thành**

### **1. Phác thảo** [bố cục](L3)

Dựng blockout mà không có kế hoạch gì rất khó, nhất là với người mới. Ngay cả một nét vẽ nguệch ngoạc đơn giản cũng giúp ích rất nhiều.

Hãy nhìn các bản phác thảo bố cục bên dưới. Bản bên trái nhấn mạnh quy mô của từng không gian, bản ở giữa tập trung vào mối liên hệ giữa các khu vực, còn bản bên phải là một bản vẽ mặt bằng chi tiết hơn. Kiểu phác thảo nào cũng dùng được, kiểu nào cũng có thể giúp bạn lên kế hoạch cho một bản blockout.

Cứ vẽ đại gì đó đi!

![ví dụ: ba kiểu vẽ bố cục tương tự nhau nhưng khác biệt có thể giúp bạn lên kế hoạch cho blockout... dùng kiểu nào để bắt đầu cũng ổn cả, CỨ VẼ ĐẠI GÌ ĐÓ ĐI](IMG156)

### 2. Thêm mặt nền, hình người đo tỷ lệ và tường

**Tạo một mặt nền** (hoặc một khối hộp phẳng to) gần tâm không gian 3D (0, 0, 0).

Dùng texture tạo nguyên mẫu có kẻ lưới màu sáng để bạn có thể ước lượng kích thước và tỷ lệ bằng mắt. Vật thể sàn này sẽ giúp "neo" phần hình học còn lại của level (màn chơi) xuống đất, tạo ra đường chân trời và bối cảnh để mọi thứ khác đặt lên trên.

**Thêm một hình người đo tỷ lệ (scale figure)** ngang cỡ nhân vật người chơi để giúp xác lập tỷ lệ.

Nếu bạn không có sẵn tài nguyên dáng người nào, hãy tạo một khối hộp cỡ hình người đại khái để dùng tạm (placeholder). Hình người đo tỷ lệ giúp xác lập sự nhất quán và khoảng hở di chuyển cho người chơi.

    *Để tìm hiểu thêm về kích thước hành lang / tường phổ biến và số đo dáng người, xem* [*Kích thước chuẩn (metrics)*](L25)*.*

    *Để lấy link tải texture tạo nguyên mẫu và blockout miễn phí, xem* [*Tài nguyên*](L194)*.*

![ví dụ: một mặt nền màu xám với hình người đo tỷ lệ màu vàng đứng trên đó](IMG157)

**Dựng một đoạn tường** cao xấp xỉ **150-200% chiều cao hình người đo tỷ lệ**.

Nếu bạn đang làm việc trên một game engine hiện đại, kích thước không nhất thiết phải chính xác tuyệt đối -- cảm giác về tỷ lệ mới là thứ quan trọng nhất cần thiết lập ở đây.

Nếu bạn đang dựng blockout bằng [bộ module (modular kit)](L128), chỉ cần đặt một module tường tiêu chuẩn cạnh hình người đó.

**Gán cho tường một texture khác màu** với mặt nền. Màu sắc và độ sáng cung cấp bối cảnh quan trọng để hiểu không gian được cấu tạo từ gì, và các mặt sàn, mặt tường khác nhau tương quan với nhau ra sao. Nếu bạn ngại màu sắc ảnh hưởng quá nhiều đến bản blockout của mình, thì ít nhất hãy dùng các texture có sắc độ xám khác nhau.

![ví dụ: đã thêm một đoạn tường màu trắng cao gấp đôi hình người đo tỷ lệ](IMG158)

**Sao chép và dán các đoạn tường** để mở rộng thêm không gian cho đến khi bạn có ít nhất một căn phòng hoặc hành lang. Một số công cụ có lệnh "duplicate" hoặc "clone" chuyên dụng: trong Hammer, giữ Shift rồi kéo brush; trong UE4, giữ Ctrl+Shift rồi kéo vật thể tường.

Xuyên cắt nhau cũng không sao. Bừa bộn cũng không sao.

Để làm ô cửa đi hoặc cửa sổ, cứ chừa một khoảng trống giữa các đoạn tường, rồi lấp bổ sung sau. Lối vào và hành lang nên rộng tối thiểu gấp đôi hình người đo tỷ lệ.

![ví dụ: sao chép-dán / nhân bản thêm các đoạn tường, dựa trên bức tường đầu tiên](IMG159)

### 3. Chơi thử

**Tự chơi thử một cách đơn giản:** **đi bộ vòng quanh không gian đó, ngay bên trong game engine, với đầy đủ trọng lực, va chạm và tốc độ của người chơi.**

Mục đích của blockout là để thử nghiệm. Để kiểm chứng kết quả thí nghiệm, bạn phải thử nghiệm nguyên mẫu đó. *ĐỪNG chỉ bay lơ lửng vòng quanh trong góc nhìn trình chỉnh sửa,* làm vậy chẳng giúp bạn hình dung ra trải nghiệm của người chơi đâu.

* [**Khối (massing)**](L13)**.** Các hình khối của level có hợp lý không? Nhìn vào có bị rối mắt không?
* [**Kích thước chuẩn**](L25)**.** Người chơi có đi lọt qua mọi cánh cửa và lối đi không? Cầu thang / đoạn dốc có hoạt động ổn không? Người chơi có nhảy được ở những chỗ đáng lẽ phải nhảy được không?
* [**Dòng chảy (flow)**](L10)**.** Cảm giác di chuyển chậm hay nhanh, mượt mà hay rắc rối? Kiểu di chuyển nào là lý tưởng cho các mục tiêu thiết kế mà bạn hướng tới?

![ảnh GIF ví dụ: đi bộ quanh không gian đang dựng dở trong game engine, chơi thử càng sớm càng tốt](IMG160)

### 4. Thay đổi hướng đi và lặp lại chỉnh sửa

**Thoát khỏi kế hoạch ban đầu và phản hồi lại kết quả chơi thử.**

99% trường hợp là bản blockout của bạn sẽ không sống sót nổi qua một buổi chơi thử. Phòng ốc sẽ có cảm giác kỳ cục, cửa ra vào quá hẹp, bố cục quá rối rắm. Nhưng đây chính xác là lý do chúng tôi làm blockout!

Muốn đập đi dựng lại những mảng lớn trong blockout? *Cứ triển đi.* Muốn xóa nguyên một căn phòng? *Làm luôn.* Cần chia một khoảng sân thành hai khu nhỏ hơn? *Bạn hoàn toàn được phép.*

![ví dụ: dựa theo bản phác thảo bố cục, nhiều khu vực hơn được dựng blockout cùng với nhiều hình người đo tỷ lệ hơn](IMG161)

Hãy giữ một tư duy cởi mở trước những gì các buổi chơi thử và đi dạo kiểm tra đang mách bảo bạn.

**Tiếp tục thêm các hình người đo tỷ lệ, tường và sàn mới.**

**Rồi lại chơi thử lần nữa.**

![ảnh GIF ví dụ: bản blockout ban đầu cho cảm giác quá chật chội, vậy nếu ta nới rộng không gian và xóa bớt mấy bức tường đi thì sao?](IMG162)

### 5. Tiếp tục lặp lại chỉnh sửa

Hãy giữ tư duy cởi mở và tiếp tục vòng lặp chỉnh sửa + chơi thử này. Tiếp tục phát triển bản blockout. Dựng hình, rồi đi dạo bên trong nó, rồi chỉnh sửa, rồi chơi thử lại... cứ thế lặp đi lặp lại. Quy trình thiết kế này gọi là **lặp lại tinh chỉnh (iteration)**, vì chúng ta đang tạo ra những *phiên bản lặp* mới kế thừa điểm mạnh của phiên bản trước đó.

Khi bạn dần dựng thêm ngày càng nhiều phần của level, bạn sẽ có thể bất ngờ vì nó đã thay đổi nhiều đến mức nào theo thời gian. Hãy để chính map làm bạn bất ngờ.

![](IMG163)


<<<PAGE process/blockout.md (tiếp)>>>
## Các vấn đề thường gặp khi dựng blockout (khối thô)

* **(phổ biến nhất) Bản blockout của tôi cho cảm giác quá nhỏ / quá to.**
  * Dùng thêm nhiều hình người đo tỷ lệ hơn trong lúc dựng.
  * Chơi thử (playtest) thường xuyên hơn để phát hiện các vấn đề về tỷ lệ sớm hơn.
  * Quá to? Xóa bớt các phòng không cần thiết và nén gọn phần còn lại.
  * Quá nhỏ? Nới rộng các bức tường ngoài cùng, sau đó mở rộng phần trung tâm để lấp đầy không gian mới.
  * Hoặc xóa sạch hết rồi làm lại từ đầu. Chỉ là blockout thôi mà.
* **Tôi thấy lo âu và cứ ngồi nhìn chằm chằm vào màn hình trình chỉnh sửa level trống trơn mà không làm được gì.**
  * Vẽ một bản phác thảo bố cục (layout), rồi cố gắng làm theo kế hoạch đó.
  * Cứ dựng blockout một căn phòng đơn giản thôi. Lúc nào bạn cũng có thể xóa nó đi sau mà. Mấu chốt là xóa bỏ nỗi sợ trang giấy trắng. Trong hội họa, đây gọi là "đánh thức khung toan" ("activating the canvas"); trong viết lách, đây gọi là ["bản nháp đầu tiên tệ hại" ("shitty first draft").](L195)
  * Đi làm việc khác rồi quay lại với bản blockout sau.
