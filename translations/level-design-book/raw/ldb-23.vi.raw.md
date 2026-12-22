=== FILE ldb-23 ===
<<<PAGE process/blockout/metrics.md (tiếp)>>>
## Cách sử dụng kích thước chuẩn (metrics)

Một số cách để đưa kích thước chuẩn vào quy trình level design của bạn:

* **Dựng một map thử nghiệm kiểu "vườn thú kích thước chuẩn"**
  * Tạo mẫu thử các kích thước chuẩn cốt lõi của người chơi
  * Sử dụng các texture lưới căn theo tọa độ thế giới
  * Kiểm thử bộ module (modular kit)
* **Các công cụ gỡ lỗi kích thước chuẩn, bản xem trước trong trình chỉnh sửa**
* **Chuẩn hóa bộ kích thước chuẩn xây dựng dùng chung**

### Dựng một map thử nghiệm kiểu "vườn thú kích thước chuẩn"

Hãy dựng một map thử nghiệm dành riêng cho nhà phát triển kiểu "vườn thú kích thước chuẩn" ("metrics zoo") / "sân chơi kích thước chuẩn" ("metrics playground") nhằm trưng bày các đối tượng gameplay, module và prefab khác nhau trên toàn bộ các level (màn chơi) của bạn.

1. [**Dựng blockout (khối thô)**](L4)**.** Tạo một level đơn giản với nhiều phòng, hành lang và độ cao sàn khác nhau.
2. **Chơi thử (playtest) khả năng sử dụng.** Đi lại có trọng lực, nhảy lên các đồ vật, nói chung là cứ quậy phá lung tung.
3. **Chơi thử cảm giác.** Đặc biệt chú ý đến kích thước của tường, cửa và sàn. Độ cao bậc cầu thang có tạo cảm giác ổn không? Cửa ra vào có cảm giác quá hẹp hay quá thấp không?
4. [**Lặp lại và tinh chỉnh**](L5)**.** Sau mỗi lần điều chỉnh kích thước chuẩn, hãy chơi thử và đi dạo lại một vòng. Cứ thế lặp lại.

![ví dụ về một map kích thước chuẩn kèm các số đo của Tyler McCombs (qua tài khoản Twitter @TylerDanger)](IMG211)

#### Một vài ví dụ về kích thước chuẩn vật lý cốt lõi của người chơi

* **Di chuyển cơ bản**
  * Tốc độ đi bộ, tốc độ chạy
  * Độ cao bậc thang tối đa, góc nghiêng con dốc tối đa
  * Chiều rộng hành lang tối thiểu, chiều cao trần tối thiểu
* **Nhảy, rơi, thả mình, độ cao**
  * Độ cao nhảy tối đa, khoảng cách nhảy tối đa, khoảng cách nhảy lấy đà
  * Cường độ trọng lực, tốc độ rơi
  * Ngưỡng độ cao gây sát thương khi rơi cho mức 1% sát thương so với 100% sát thương tử vong

![sơ đồ kích thước chuẩn sát thương khi rơi nội bộ của Mirror's Edge, trích từ "Level Design Challenges & Solutions - Mirror's Edge" của Elisabetta Silli (qua Slideshare)](IMG212)

### Sử dụng các texture lưới căn theo tọa độ thế giới

Khi dựng blockout, hãy dùng một loại texture thế giới nào đó có chút ít chi tiết bề mặt.

* Không dùng các màu phẳng trơn, vì chúng làm mất các dấu hiệu thị giác về tỷ lệ và chiều sâu trong lúc làm mẫu thử.
* Không dùng các texture quá chi tiết, vì chúng gây rối mắt, có thể làm méo cảm nhận tỷ lệ và gây phân tâm.

Chúng tôi khuyên bạn nên dùng các texture giữ chỗ dạng lưới / bàn cờ, bất cứ thứ gì có các đường kẻ lặp lại theo khoảng cách đều đặn để giúp bạn ước lượng khoảng cách và tỷ lệ bằng mắt thường khi dựng blockout. Hãy xem mục [**Tài nguyên**](L21) của chúng tôi để tìm liên kết đến nhiều gói texture dựng mẫu thử khác nhau.

![các texture dựng mẫu thử dạng lưới (Prototype.wad) và bản blockout "nhà thờ" của Khreathor (qua trang web và trang tải xuống của tác giả)](IMG213)

Trong lúc xây dựng, hãy đảm bảo tỷ lệ texture giữ nguyên không đổi và độc lập với tỷ lệ của vật thể 3D.

Để đảm bảo tỷ lệ không đổi trong game engine của bạn:

* **Quake / Half-Life / Source:** đảm bảo tính năng **"texture lock"** trong trình chỉnh sửa level của bạn **đã được tắt**, và thiết lập tất cả các mặt brush căn theo trục thế giới. Với [TrenchBroom](L184), hãy xem ["TrenchBroom Manual: Working With Textures"](L238).
* **Bất kỳ game engine hiện đại nào:** cấu hình shader hoặc material để sử dụng **phép chiếu ba mặt phẳng (triplanar projection)** với một texture lưới lặp. Cách này còn có thêm lợi ích là tự động hóa việc trải UV trên mọi vật thể, giúp bạn tập trung vào hình khối hơn là căn chỉnh texture.
  * **Unity:** trình chỉnh sửa shader trực quan có sẵn [Triplanar Node](L239), hoặc để đi sâu vào việc tự viết code shader, hãy xem [bài viết "Normal Mapping for a Triplanar Shader" của Ben Golus](L240)
  * **Unreal:** trình chỉnh sửa material có sẵn [WorldAlignedTexture Node](L241), hoặc để đi sâu vào việc tự viết code shader, hãy xem [bài viết "Triplanar, Dithered Triplanar, and Biplanar Mapping in Unreal" của Ryan DowlingSoka](L242)

![ảnh chụp màn hình level thử nghiệm kích thước chuẩn nội bộ cho Psychonauts 2; hãy chú ý các texture dựng mẫu thử dạng lưới! ([qua "Behind the Code: Designing Raz's Jump" của Devin Kelly-Sneed](L231))](IMG205)

### Kiểm thử kích thước chuẩn của bộ module

Với một **bộ module**, bạn xây dựng một level từ các mảnh ghép và thành phần dựng sẵn khớp khít vào nhau.

Kích thước tốt nhất cho một khung cửa là bao nhiêu? Bạn không cần phải bận tâm nữa; kích thước chuẩn đó đã được tích hợp sẵn trong module khung cửa. Trong kiểu xây dựng theo module, bạn chỉ đo một lần, rồi về cơ bản là sao chép-dán số đo đó trên toàn bộ level.

Tuy nhiên, việc vừa làm vừa tinh chỉnh bộ module là chuyện rất bình thường -- điều chỉnh kích thước và số đo của các mảnh ghép, trau chuốt và làm mỹ thuật cho các module về sau, v.v. Nếu bạn thay đổi lớn các giả định thiết kế của bộ module, chẳng hạn như kích thước lưới ô hay độ chi tiết phân mảnh, thì nhiều khả năng bạn sẽ phải xây lại toàn bộ vì bộ mới sẽ không tương thích với các level dùng bộ cũ.

Cách tốt nhất để kiểm thử kích thước chuẩn và tỷ lệ của một bộ module là cứ dùng nó! Hãy dựng blockout với nó, thử xây những hành lang vòng ngược lại chính chúng, rồi chơi thử và đi dạo quanh đó.

*Về xây dựng theo module, xem* [*Thiết kế bộ module*](L128)*.*

![các mảnh ghép 3D ("module") có kích thước chuẩn đo sẵn được dùng cho các bản blockout của Skyrim, ảnh của Joel Burgess (qua JoelBurgess.com)](IMG214)

### Các công cụ gỡ lỗi và hướng dẫn kích thước chuẩn

Đối với các game hành động đặt nặng việc di chuyển của người chơi và đi cảnh nhảy nhót (platforming), có thể rất khó đoán liệu một bức tường có quá cao để nhảy qua, hay một khe vực có quá rộng hay không, v.v. Một công cụ đo lường / trực quan hóa / xem trước quỹ đạo kích thước chuẩn ngay trong trình chỉnh sửa có thể giúp giải quyết những sự mơ hồ này.

Với Psychonauts 2, các nhà phát triển đã làm một công cụ trực quan hóa "xem trước cú nhảy" trong trình chỉnh sửa để các level designer có thể dễ dàng dự đoán vòng cung nhảy của người chơi:

> *"Công cụ kích thước chuẩn cú nhảy được thiết kế để đặt vào level khi game chưa chạy nhằm trực quan hóa vòng cung nhảy của Raz. Công cụ này có thể dùng để hỗ trợ đặt các vật thể dọc theo một tuyến hành động sao cho người chơi chạm tới được bằng đúng kiểu nhảy dự định. Công cụ chạy đoạn code mô phỏng cú nhảy ngay lúc chỉnh sửa, khi game không chạy. Mọi thay đổi trong việc tinh chỉnh cú nhảy đều sẽ được phản ánh ngay trên vòng cung xem trước."*
>
> \-- Devin Kelly-Sneed, ["Behind the Code: Designing Raz's Jump"](L231)

![ảnh chụp màn hình công cụ trực quan hóa "xem trước cú nhảy" trong trình chỉnh sửa, cho thấy vòng cung nhảy đôi và nhảy đơn trong một level thử nghiệm kích thước chuẩn của Psychonauts 2; ảnh của Devin Kelly-Sneed ([qua DoubleFine.com: "Behind the Code: Designing Raz's Jump"](L231))](IMG206)

### Chuẩn hóa bộ kích thước chuẩn xây dựng dùng chung

Ngoài các kích thước chuẩn của người chơi như tốc độ di chuyển tối đa hay độ cao nhảy, bạn cũng có thể tự đặt ra các kích thước chuẩn xây dựng khuyến nghị làm kim chỉ nam cho mình -- và những quy ước chung này trong cả nhóm thiết kế có thể giúp việc xây dựng và phối hợp trở nên dễ dàng hơn. Một vài ví dụ:

#### **Kích thước chuẩn về** [**chiến đấu**](L29)

* Thế nào là "tầm gần" hay "tầm xa"? Một "trận đánh lớn" thì rộng cỡ nào?
* [Vật che chắn (cover)](L104) cao bao nhiêu, cửa sổ nên đặt cao chừng nào?

#### **Kích thước chuẩn về** [**nhịp độ (pacing)**](L24)

* Tổng cộng mỗi map hoặc mỗi chương nên dài bao nhiêu? Lối ra nên cách xa bao nhiêu, được phép quay ngược lại (backtracking) bao nhiêu?
* Các mục tiêu khác nhau trên map nên cách nhau bao xa?
* Có thể đặt bao nhiêu tài nguyên hoặc phần thưởng trong mỗi đoạn của level?

#### **Kích thước chuẩn về** [**kể chuyện**](L32)

* Đoạn hội thoại của NPC này dài bao lâu, và người chơi có thể đi được bao xa trong lúc họ đang nói?
* Nên đặt bao nhiêu tài nguyên tự sự như băng ghi âm, văn bản đọc, vật phẩm bách khoa (codex) thu thập được, v.v. trong một phần nhất định của level?

**Kích thước chuẩn về** [**tối ưu hóa**](L243)

* Nếu chúng tôi tải luồng (streaming) từng phân đoạn dữ liệu level, mỗi phân đoạn nên lớn cỡ nào?
* Hành lang hoặc phân đoạn chuyển tiếp giữa các level cần dài bao nhiêu để che đi thời gian tải luồng level?
* Chúng tôi có thể tải bao nhiêu mesh, material hoặc shader khác nhau cho mỗi level?

Một số ví dụ về kích thước chuẩn chiến đấu cho Team Fortress 2, dựa trên [quan sát và phân tích từ cộng đồng TF2maps](L244):

* *Vũ khí tầm gần: 256 units trở xuống*
* *Vũ khí tầm trung: 1024 trở xuống (và đạn bay trở nên dễ né hơn, v.v.)*
* *Bắn rocket dồn dập và lính bắn tỉa: 2048*
* *Độ cao rơi tối đa không chịu sát thương: 256*

Những kích thước chuẩn này được thể hiện rõ trong thiết kế đấu trường của các map Team Fortress 2 như Badwater Basin dưới đây. Hầu hết các cú thả người đều cao 256 units, thêm vài chỗ thả cao 320 để phạt nhẹ bất kỳ người chơi nào bị rơi xuống. Tuy nhiên, không có nhiều chỗ rơi sâu 512 units vì điều đó sẽ hạn chế quá nặng các lựa chọn của người chơi, đồng thời khiến vũ khí tầm gần kém hiệu quả đi nhiều.

*Để xem các ví dụ về kích thước chuẩn chi tiết, hãy đọc* [*Kích thước chuẩn của Doom*](L109) *và* [*Kích thước chuẩn của Quake*](L110)*.*

![ảnh chụp trình chỉnh sửa của Badwater Basin (Team Fortress 2) kèm các số đo độ cao phổ biến; hầu hết các bức tường cao 128 hoặc 256 units, trong khi các bục đi lại không có lan can cao 64 hoặc 128 units... bởi Grazr (qua chủ đề diễn đàn tf2maps.net: "\[GUIDE\] Scale and your map.")](https://1666186240-files.gitbook.io/~/files/v0/b/gitbook-legacy-files/o/assets%2F-LtVT8pJjInrrHVCovzy%2F-M6zsoGe-6rLKaVgmCzG%2F-M6zvLbI0a4STat9tjsV%2FLDB_TF2Maps_Scale_Grazr.jpg?alt=media\&token=e18156c6-5b41-4fb5-a347-92fc59e33d84)


<<<PAGE process/blockout/metrics.md (tiếp)>>>
## Kích thước chuẩn (metrics) về nhận thức

Điều gì ảnh hưởng đến cảm nhận của người chơi về kích thước và tốc độ? Về cơ bản là mọi thứ trên màn hình.

### Độ cao camera

> *"Một số loài vật nhanh như chớp. Số khác lại chậm đến thảm thương. Nhưng chậm và nhanh chỉ là những khái niệm tương đối. Bốn dặm một giờ không mang lại cảm giác quá nhanh với con người: nó xấp xỉ một chiều dài cơ thể mỗi giây. Nhưng với một con côn trùng nhỏ, tốc độ đó xấp xỉ 100 lần chiều dài cơ thể mỗi giây. Một con người di chuyển nhanh cỡ đó sẽ đạt vận tốc 20.000 dặm một giờ! Đó là lý do não của một số loài vật xử lý các kích thích thị giác nhanh hơn chúng ta rất nhiều, và vì sao chúng có phản xạ tốt hơn (hãy nghĩ xem đập một con ruồi khó đến mức nào). Cảm giác tiếp nhận thế giới ở những tốc độ như vậy sẽ ra sao?"*\
> \
> \-- Alex Reisner, tác giả trang [SpeedOfAnimals.com](L245)

Nếu bạn đang làm mẫu thử cho một tựa game, hãy chốt độ cao camera / độ lệch tầm mắt càng sớm càng tốt, vì nó sẽ ảnh hưởng đến cảm giác độ lớn của toàn bộ thế giới game và tất cả nhân vật trong đó. Độ cao camera là một trong những biến số then chốt tác động đến cảm giác về cơ thể ảo của người chơi, bởi "chậm" và "nhanh" có tính tương đối so với kích thước cơ thể.

Để xem các gợi ý về độ cao tầm mắt, hãy tham khảo mục [Kích thước chuẩn cơ bản](L246) ở trên.

![biểu đồ minh họa cách một con chuột trải nghiệm thế giới tương đương với một người Mỹ trưởng thành trung bình di chuyển ở tốc độ 157.1 mph, của Alex Reisner (qua SpeedOfAnimals.com)](IMG215)

### Điểm tham chiếu cục bộ, bố cục khung hình, texture, sương mù

TODO: thêm bối cảnh cục bộ, các vật thể dọc theo tuyến di chuyển

### Góc nhìn camera (FOV)

Cảm giác của bạn về tốc độ phụ thuộc vào lượng khung cảnh bạn nhìn thấy và tốc độ biến đổi hình ảnh trong tầm mắt. Một [góc nhìn](L247) (field of view - FOV) rộng sẽ thu nhỏ khung cảnh để tạo ra hiệu ứng méo mắt cá (fisheye), làm tăng tốc độ cảm nhận ở rìa màn hình (thị giác ngoại vi).

Lưu ý rằng có ba cách đo góc nhìn -- theo chiều ngang, chiều dọc và đường chéo -- nhưng trong game chúng tôi thường nói đến FOV ngang để nó co giãn tốt với các màn hình rộng (widescreen).

![sơ đồ minh họa góc nhìn (FOV), ảnh của Jelosantisterio qua Wikimedia.org (theo giấy phép CC-BY-SA 3.0)](IMG216)

Một số người chơi thích FOV cao vì họ nhìn thấy nhiều hơn thế giới xung quanh và nắm bắt tình huống tốt hơn, đồng thời cũng có những nghiên cứu cho thấy FOV cao giúp một số người chơi giảm chứng say chuyển động khi chơi game góc nhìn thứ nhất.

Ngoài thiết lập FOV cơ bản, nhiều game hành động góc nhìn thứ ba còn chuyển sang FOV cao hơn khi người chơi chạy nước rút hoặc tăng tốc. Sự thay đổi FOV này mang lại cảm giác tốc độ mạnh hơn, ngay cả khi mức tăng tốc độ thực tế là không đáng kể. Ngược lại, một số game thực tế ảo lại cố tình che khuất và làm mờ thị giác ngoại vi để giảm cảm giác gia tốc này và hạn chế [chứng say VR](L248).

{% embed url="<https://www.youtube.com/watch?v=kefxd8IpUOA>" %}
video quay từ đầu tàu hỏa với các góc nhìn khác nhau làm thay đổi tốc độ cảm nhận; [của Akiyoshi Kitaoka](L249)
{% endembed %}

Góc nhìn mặc định của Quake (1996) là 90 độ, và những người chơi thi đấu thường chỉnh camera lên 120 độ để quan sát xung quanh nhiều hơn. Điều này hợp lý hơn khi màn hình CRT và TV còn có tỷ lệ khung hình 4:3, nhưng lại mang đến cảm giác khác hẳn trên màn hình rộng 16:9 hiện đại.

Ngày nay, hầu hết các game hành động 3D thương mại đều có xu hướng cung cấp tùy chọn trợ năng với thanh trượt điều chỉnh FOV để người dùng tự chỉnh camera theo mức thoải mái cá nhân, thường trong khoảng từ 60 đến 90 độ, nhưng mặc định ở một góc FOV hẹp hơn. FOV cao làm méo hình ảnh theo cách thiếu chân thực / kém thẩm mỹ. Trong khi đó, FOV thấp hơn sẽ phóng to và làm "phẳng" chiều sâu khung nhìn, mang lại cảm giác gần gũi và thân mật hơn với thế giới game. Nếu game của bạn xoay quanh việc nhìn cận cảnh khuôn mặt các nhân vật, bạn nên nghiêng về FOV hẹp hơn để khuôn mặt họ trông không bị kỳ dị hay xa cách.

Các nhiếp ảnh gia chân dung thường thử nhiều tiêu cự ống kính khác nhau để đạt được độ méo nịnh mắt và cảm giác gần gũi nhất với chủ thể. Tiêu cự 20 mm (84° FOV) thu hẹp khuôn mặt ở cự ly cực gần, 70-100 mm (29-20° FOV) trông tự nhiên hơn, còn ống kính tele dài 200 mm (10° FOV) làm rộng và phẳng khuôn mặt ở khoảng cách xa chủ thể hơn.

![ảnh GIF động chụp chân dung với các tiêu cự khác nhau của Dan Vojtech (qua DanVojtech.cz)](IMG217)

### **Thiết kế âm thanh, HUD / UI và AI của NPC dưới vai trò kích thước chuẩn về tốc độ**

Bộ não xử lý tất cả các giác quan cùng lúc. Thị giác không chỉ là chuyện nhìn thấy, mà còn là chuyện âm thanh, ký ức, hiểu biết, v.v.

Để minh chứng, có [một thí nghiệm nổi tiếng về cảm giác game (game feel)](L250) gồm hai hình tròn giống hệt nhau trượt qua nhau để đổi chỗ. Khi không có âm thanh, hai hình tròn trông như chỉ đang hoán đổi vị trí, nhưng nếu bạn phát một tiếng va chạm đúng lúc hai hình tròn giao nhau, chúng lại trông như đâm sầm vào nhau rồi bật ngược trở ra.

Một ví dụ trực diện hơn về cách các kích thích khác ảnh hưởng đến cảm nhận tốc độ của chúng ta là phiên bản ZX Spectrum của tựa game Super Hang-On (1987). Trong trò chơi đua mô tô chơi đơn này, nút "turbo" tạm thời nâng giới hạn tốc độ tối đa của người chơi lên 324 km/h, vượt qua giới hạn bình thường là 280 km/h. Tuy nhiên, trò chơi chẳng hề kết xuất hình ảnh nhanh hơn mà người chơi cũng chẳng thực sự chạy nhanh hơn; thay vào đó, tiếng động cơ gầm to hơn, các con số tăng lớn hơn, và các NPC đối thủ thì chạy chậm lại. Những tín hiệu ngữ cảnh này kết hợp lại để tạo ra cảm giác nhanh hơn mà không hề phải chỉnh sửa camera hay bản thân người chơi.

{% embed url="<https://youtu.be/JgA0sf7R6oA?t=32>" %}
đoạn ghi hình phiên bản ZX Spectrum của Super Hang-On (1987) với việc dùng tính năng "turbo" ở mốc 0:39
{% endembed %}


<<<PAGE process/blockout/metrics.md (tiếp)>>>
## Giáo phái kích thước chuẩn (metrics): "thiết kế game duy lý"

Một phương pháp thực hành trong ngành game gọi là **thiết kế game duy lý (rational game design - RGD) / thiết kế level duy lý (rational level design - RLD)** tập trung vào việc đo đạc kích thước chuẩn để biểu diễn các cơ chế game đã tham số hóa tương ứng với độ khó trong một không gian tọa độ, nhằm mục tiêu vạch ra không gian khả năng của trò chơi một cách định lượng.

Về cơ bản, bạn gắn cho mọi thứ trong game một con số, rồi cộng tất cả các con số đó lại để dẫn đường cho các quyết định thiết kế. Nếu bạn không ưng cách các con số cộng lại, cứ đổi chúng đi. Quy trình tổng quát trông như sau:

1. Thiết kế các cơ chế game, xác định các tham số và hệ số điều chỉnh khác nhau.
2. Lập kế hoạch cho các level (màn chơi) xuyên suốt toàn bộ game với những tổ hợp cơ chế và hệ số điều chỉnh khác nhau.
3. Định lượng các tham số cho từng cơ chế (ví dụ: cú nhảy độ khó 0% là khoảng trống rộng 3 m giữa hai bục, trong khi cú nhảy độ khó 100% rộng 10 m, v.v.)
4. Tinh chỉnh kích thước chuẩn của từng level để khớp với điểm độ khó mong muốn và các giá trị mục tiêu.

![bảng tính và sơ đồ RLD từ "The Rational Design Handbook: An Intro to RLD" của Luke McMillan](IMG218)

### Phê bình thiết kế game duy lý

Những người ủng hộ tuyên bố phương pháp thiết kế này đại diện cho một cách tiếp cận "duy lý" và "khoa học" hơn trong việc hoạch định và điều tiết nhịp độ (pacing) trải nghiệm người chơi. Đáng tiếc là có rất ít tài liệu công khai hướng dẫn cách thực hành RGD, điều này thật tiện lợi vì nó có nghĩa là chúng tôi không thực sự đánh giá được phương pháp luận hay các tuyên bố của nó -- những người truyền đạo của nó lúc nào cũng có thể bảo rằng chúng tôi chưa đọc đúng kinh thánh, nên chưa thực sự hiểu cách thực hành. Chút ít tài liệu ở đây được chắp vá từ vài bài viết và nguồn tài nguyên hiếm hoi có sẵn trên mạng, bởi phần lớn tư liệu đều bị Ubisoft giữ kín như bí mật thương mại.

Chúng tôi cảnh báo bạn đừng đặt niềm tin mù quáng vào bất kỳ phương pháp thiết kế đơn lẻ nào, đặc biệt là thứ nào rêu rao tính khách quan giả tạo hay cách hiểu phi lịch sử về câu "hình thức đi theo công năng" (form follows function). Và chúng tôi vẫn hoài nghi trước bất kỳ phương pháp nào tự nhận có thể gói gọn chiều sâu ý niệm vào một con số. Công thức thiết kế càng nặng tính kỹ thuật thì bản thiết kế càng dễ rập khuôn -- một lời phê bình phổ biến nhắm vào nhiều tựa game của Ubisoft.

Nhưng nếu RGD / RLD tỏ ra là một công cụ thiết kế hữu ích mang lại kết quả tốt cho thể loại game bạn đang làm, thì chẳng có hại gì khi sử dụng nó một cách *chừng mực*. Thu thập dữ liệu, đo đạc không gian và khoảng cách, cũng như chơi thử (playtest) chắc chắn đều là những thói quen thiết kế tốt. Chỉ cần đừng uống quá nhiều thứ *nước thánh duy lý (rationality Kool-Aid)* này là được.

![ma trận đa dạng RGD cho Rayman Legends với hai cách sắp xếp level khả dĩ ở phía dưới, của Chris McEntee](IMG219)


<<<PAGE process/blockout/metrics.md (tiếp)>>>
## Tóm lại\...

**Kích thước chuẩn (metrics)** là những số đo hữu ích giúp dựng blockout (khối thô) các level (màn chơi) theo một tỷ lệ nhất quán. Nếu một level mang lại cảm giác kỳ cục hoặc gượng gạo khi chơi, có thể nó cần được chú ý nhiều hơn đến kích thước chuẩn.

Để tái hiện một địa điểm ngoài đời thực, đừng chép y nguyên các số đo thực tế -- tỷ lệ trong trò chơi điện tử thường kỳ quặc và thiếu nhất quán. Thay vào đó, **tỷ lệ phụ thuộc nhiều hơn vào trực giác của bạn về "thứ tạo cảm giác hợp lý."**

Để sử dụng kích thước chuẩn, hãy **dựng blockout một map thử nghiệm / vườn thú / sân chơi kích thước chuẩn** bằng các texture lưới đơn giản, rồi **đi dạo bên trong đó**. Nếu bạn đang dùng bộ module (modular kit), hãy dựng một level thử nghiệm và đi dạo trong đó để chắc chắn các module có đúng tỷ lệ và kích cỡ bạn cần.

Những kích thước chuẩn level design quan trọng nhất cần cân nhắc thường là **kích thước chuẩn vật lý của người chơi** như tốc độ di chuyển, độ cao bậc thang và khoảng cách nhảy. Có thể bạn cũng sẽ cần những **kích thước chuẩn xây dựng** thông dụng như chiều rộng khung cửa điển hình, độ cao cửa sổ, chiều cao tường, v.v.

Kích thước chuẩn phản ánh nhận thức của con người, vốn chịu tác động bởi mọi thứ trên màn hình hay thậm chí cả âm thanh trong game.

Nhiều kích thước chuẩn đơn giản chỉ là những "con số đẹp" và nguyên tắc bạn tự đặt ra cho mình, chúng không phải một phương pháp khoa học bất khả chiến bại để tạo nên level design hoàn hảo. **Kích thước chuẩn rất hữu ích, nhưng kích thước chuẩn không phải là phép màu.**


<<<PAGE process/blockout/metrics.md (tiếp)>>>
## Giờ làm gì tiếp?

* Sử dụng kích thước chuẩn (metrics) để dựng một bản [blockout (khối thô)](L4).

### Đọc thêm về kích thước chuẩn

* Các ví dụ phân tích chi tiết kích thước chuẩn:
  * [Kích thước chuẩn của Doom](L109)
  * [Kích thước chuẩn của Quake](L110)
* TF2Maps.net: bài hướng dẫn ["Scale and your map"](L244) của Grazr. Ngay cả khi bạn không làm map cho Team Fortress 2, việc xem cách họ rút ra các kích thước chuẩn đề xuất ở đây vẫn rất hữu ích.
* [Kích thước chuẩn của Source Engine / Half-Life 2 (Valve Developer wiki)](L251)
