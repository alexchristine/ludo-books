=== FILE ldb-31 ===
<<<PAGE process/lighting.md>>>
# Chiếu sáng (Lighting)

Cách chiếu sáng một level (màn chơi) bằng các chiến lược chiếu sáng giàu công năng

**Thiết kế chiếu sáng (lighting design)** là việc đặt các nguồn sáng trong thế giới game nhằm tạo chiều sâu thị giác, khơi gợi tâm trạng và cung cấp thông tin giúp người chơi trải nghiệm. Những không gian chiếu sáng kém thường mang lại cảm giác nhạt nhẽo, phẳng lì, dang dở hoặc gây bối rối.

Vì ánh sáng cực kỳ quan trọng đối với khả năng đọc hiểu không gian, chúng tôi khuyên bạn nên thực hiện một lượt chiếu sáng ngay trong hoặc ngay sau khi định hình gameplay cốt lõi ở giai đoạn [blockout (khối thô)](L4) hay [scripting](L30).

Ngành công nghiệp game thường xếp chiếu sáng vào mảng [mỹ thuật môi trường (environment art)](L8), nhưng ở đây chúng tôi sẽ tập trung ít hơn vào đồ họa mà đi sâu hơn vào khía cạnh *thiết kế* và *công năng* của ánh sáng. **Ánh sáng nói lên điều gì và làm được những gì?**

![nghiên cứu chiếu sáng trên blockout của Harley Wilson (qua Artstation)](IMG256)

Trong bài nghiên cứu phía trên của Harley Wilson, **ánh sáng kể cho chúng ta rất nhiều điều về thế giới game và hỗ trợ chúng ta chơi:**

* [Xây dựng thế giới (worldbuilding)](L38). Dãy đèn âm trần chiếu xuống dọc theo bức tường gợi cảm giác về một phòng trưng bày hiện đại, sang trọng.
* [Khối (massing)](L13). Ánh sáng xám lạnh phủ lên tường trưng bày, đèn tông ấm làm nổi bật các quầy bàn, còn ánh đèn mờ ảo chiếu xuống đánh dấu một góc tối tăm. Ánh sáng chia khu vực này thành ba tiểu khu riêng biệt.
* [Lưu thông (circulation)](L151). Bức tường phía xa chìm trong bóng tối, có thể nó dẫn ra cửa sau hoặc một tủ chứa đồ. Nhiều khả năng đó không phải lối ra chính, vì lối ra chính sẽ được chiếu sáng nổi bật hơn nhiều.

## Chiếu sáng trong game là gì?

Ngoài đời thực, **ánh sáng** là dạng năng lượng nhìn thấy được tương tác với các bề mặt. Đó là một hệ thống đầy tinh tế; chỉ từ vật lý cốt lõi của năng lượng và hạt photon, bạn có thể suy ra mọi hiệu ứng ánh sáng phức tạp khác.

Ngược lại, **chiếu sáng trong game KHÔNG hề tinh tế chút nào.** Nó là một mớ hỗn độn giả trân vãi chưởng, lén lút được chắp vá từ hàng tá hệ thống con khác nhau trong một engine game:

* **Nguồn sáng (light sources):** lớp nền chiếu sáng trực tiếp, dựa trên góc chiếu và vị trí của đèn
* **Bóng đổ (shadows):** các vật thể che khuất (chặn) ánh sáng và chiếu các shadow map lên những vật thể khác
* **Vật liệu (materials):** màu sắc, texture, độ mờ đục và khả năng phản xạ của các bề mặt 3D
* **Hậu kỳ (postprocess):** các hiệu ứng không gian màn hình (screenspace) như chỉnh màu (color correction), quầng sáng (bloom) và thích nghi mắt HDR (HDR eye adaptation)
* **Phản xạ (reflections):** phản xạ chân thực đòi hỏi phải kết xuất lại toàn bộ khung cảnh; hầu hết game chỉ dùng các phép xấp xỉ
* **Baking (nướng ánh sáng):** nhà phát triển kết xuất sẵn các lightmap và dữ liệu phản xạ

![Slide "Ánh sáng là gì so với cách game mô phỏng nó" từ bài thuyết trình "Invisible Intuition: How To Light A Level" của Robert Yang tại GDC 2018](IMG257)

Hãy thử tưởng tượng việc tạo ra cầu vồng bằng một lăng kính. Ngoài đời thực, bạn chiếu một tia sáng qua lăng kính và cầu vồng sẽ "tự động" xuất hiện vì hạt photon và vật lý vận hành như vậy.

Nhưng trong game, hiệu ứng lăng kính sẽ là cả một mớ mẹo vặt chắp vá:

* Vật liệu kính khúc xạ + phản xạ không gian màn hình (screen space reflection) cho hình dáng lăng kính
* Hiệu ứng tia sáng (Ray FX), chùm sáng trắng và dải cầu vồng được vẽ riêng trong Photoshop
* Các sprite phát sáng đặt tại điểm chùm tia giao với lăng kính
* Chiếu hiệu ứng tụ quang (caustic) / đổ bóng góc khuất xuyên sáng (translucent AO) lên các bề mặt lân cận

Đây không phải là một vũ trụ tinh tế nơi hạt photon tương tác với bề mặt. Trong danh sách phía trên, hãy để ý là chúng ta thậm chí còn chẳng dùng đến bất kỳ nguồn sáng nào! Tất cả đều là đồ "giả"!

![đèn rọi đổ bóng trong Unreal Engine 4, của Oskar Świerad (qua UnrealArtOptimization.com)](IMG258)

**Chiếu sáng trong game là câu chuyện chọn lọc lấy đúng thứ bạn cần mà thôi.** Trong hầu hết các engine game, bạn có thể thiết lập một ngọn đèn tắt bỏ bóng đổ, hoặc cho một ngọn đèn khác vô hiệu hóa tính năng phản xạ. Điều này cực kỳ thiết yếu cho khâu [tối ưu hóa](L243).

Nhiêu đó cũng đủ khiến một nhà vật lý ngoài đời thực phải nôn thốc nôn tháo. "Nhưng ánh sáng mà không có bóng đổ hay phản xạ thì chẳng có nghĩa lý gì cả," các nhà vật lý kêu trời. Haha, mấy ông nhà vật lý ngốc nghếch! Đây là xứ sở game cơ mà!

{% hint style="info" %}
*Các lập trình viên đồ họa cũng âm thầm khó chịu chẳng kém gì các nhà vật lý. Những công nghệ như dò tia (raytracing) sinh ra để cố gắng giúp chiếu sáng trong game trở nên tinh tế hơn. Biết đâu 10 năm nữa nó sẽ làm được.*
{% endhint %}

![(trái) [Minh họa shadow volume](L321) của Rainwarrior, CC BY-SA 3.0; (phải) slide từ [<em>Toy Story 3: The Video Game Rendering Techniques</em>](L322)<em>; cả hai đều lấy từ</em> ["Classic 3D videogame shadow techniques" của Pekka Väänänen](L323)](IMG251)

### Sơ lược lịch sử ánh sáng

Mặt trời và mặt trăng (phản chiếu ánh sáng từ mặt trời) là những *nguồn sáng tự nhiên* phổ biến nhất.

Bên cạnh đó còn có các *nguồn sáng nhân tạo* như lửa có kiểm soát, đèn khí đốt, bóng đèn sợi đốt... và sang thế kỷ 21, chúng ta có đèn huỳnh quang tiết kiệm điện cùng đèn LED.

Tuy nhiên, đây không chỉ là câu chuyện về công nghệ và tiến bộ. Bóng đèn điện không làm mặt trời trở nên lỗi thời, và đèn LED cũng không khiến ngọn lửa bị lãng quên. Chúng ta vẫn yêu thích những ngày nắng đẹp và những bữa tối lãng mạn dưới ánh nến.

Lửa chưa hề biến mất khỏi thế giới này. Thay vào đó, ý nghĩa và công dụng của lửa đã thay đổi. Thiết kế chiếu sáng chính là hiểu được cách ánh sáng truyền tải những ý niệm, tâm trạng và cảm xúc đó.

![nhiều nguồn sáng khác nhau xuyên suốt lịch sử: ánh nắng mặt trời, lửa, đèn khí đốt, đèn sợi đốt, đèn huỳnh quang, đèn LED](IMG259)

## **Thiết kế chiếu sáng là gì?**

**Thiết kế chiếu sáng ngoài đời thực** là nghệ thuật / khoa học bố trí các nguồn sáng sao cho phù hợp với bối cảnh và công năng, bất kể đó là văn phòng làm việc hay một nhà hàng mang không khí trầm lắng.

Các nhà thiết kế chiếu sáng chuyên nghiệp ngoài đời thực phải đánh giá bản vẽ công trình và phối hợp chặt chẽ với kiến trúc sư. Họ chọn mua thiết bị từ các danh mục (catalog) do nhà sản xuất thiết bị chiếu sáng phát hành, vốn đi kèm thông số kỹ thuật chi tiết và biểu đồ suy giảm ánh sáng đã kiểm nghiệm trong phòng thí nghiệm / hồ sơ IES tiêu chuẩn để có thể thử nghiệm trong mô phỏng 3D. Họ cũng phải cân đối giữa luật pháp địa phương và quy chuẩn xây dựng về mức độ chiếu sáng tối thiểu, ngân sách, kế hoạch bảo trì, mức tiêu thụ năng lượng và tính bền vững.

![danh mục thiết bị chiếu sáng kèm đường cong phân bố / biểu đồ suy giảm ánh sáng theo đơn vị candela (cd) tiêu chuẩn từ catalog của Daeyang Electric](IMG260)

Bởi mắt người tự thích nghi với mức sáng xung quanh nên rất khó đoán một căn phòng thực sự sáng đến mức nào; vì vậy các nhà thiết kế chiếu sáng thường ước tính nhanh bằng [phương pháp lumen / khoang vùng (zonal cavity)](L325). Để có thông số chính xác hơn ngay tại hiện trường, họ còn dùng [máy đo sáng](L326) cầm tay nhằm đo các đơn vị khoa học như [lux](L327) / [lumen](L328) / [candela](L329).

Một số engine game đang ngày càng áp dụng cách tiếp cận chiếu sáng mang tính kỹ thuật / khoa học này. Tuy nhiên, chúng ta phải hết sức tỉnh táo: **thiết kế chiếu sáng ngoài đời thực có những mục tiêu khác biệt về căn bản so với thiết kế chiếu sáng trong game.**

### Chiếu sáng ngoài đời thực so với chiếu sáng trong game

| CHIẾU SÁNG NGOÀI ĐỜI THỰC                  | CHIẾU SÁNG TRONG GAME                       |
| ------------------------------------------ | ------------------------------------------- |
| Chạy bằng điện                             | Cũng chạy bằng điện                         |
| Phải tuân theo các định luật vật lý        | Thích luật nào chọn luật nấy; vô thần bất chấp |
| Tuân thủ quy định địa phương               | Không có quy định, chỉ có thói quen game thủ |
| Vô hạn nguồn sáng, vô hạn khả năng kết xuất | Tối ưu để dùng ít nguồn sáng nhất có thể    |
| Lâu dài, bạn sống trong đó                 | Ngắn hạn, bạn chỉ ghé qua đó                |
| Chói lóa thực sự làm đau mắt khi nhìn vào  | Chói lóa làm game của bạn đáng giá 60 đô    |
| Thoải mái, an toàn, tiện dụng, đáng tin cậy | Kịch tính, chi tiết, rõ ràng, có sức thuyết phục |

![tỷ lệ phản xạ và độ chói khuyến nghị cho lớp học ngoài đời thực, từ sách IESNA Lighting Handbook ấn bản lần thứ 9](IMG261)

## Các nguồn sáng

Vì chiếu sáng trong game quá phức tạp, chúng tôi sẽ chủ yếu tập trung vào nền tảng cốt lõi của thiết kế chiếu sáng dành cho level designer: *đặt các nguồn sáng.*

* Các loại nguồn sáng cốt lõi
* Nguồn sáng tĩnh so với nguồn sáng động
* Vật phát sáng so với nguồn sáng

### Các loại nguồn sáng cốt lõi

Hầu như mọi engine game đều sử dụng bốn loại nguồn sáng cốt lõi sau:

* **Ánh sáng môi trường (Ambient light)** là lượng ánh sáng tối thiểu mặc định trong toàn thế giới. Không thực sự chân thực lắm.
* **Ánh sáng có hướng (Directional light)** chiếu ánh sáng đồng đều từ một hướng nhất định, giống như ánh nắng mặt trời rọi từ bầu trời xuống.
* **Đèn điểm (Point light)** (ánh sáng đa hướng / đèn "omni") giống như bóng đèn tròn, tỏa ánh sáng ra mọi hướng.
* **Đèn rọi (Spotlight)** chiếu một hình nón ánh sáng theo một hướng cụ thể từ một vị trí cụ thể.

(TODO: sơ đồ các loại nguồn sáng)

Kết hợp lại, những nguồn sáng này tạo thành một tập công cụ chiếu sáng cơ bản hoàn chỉnh:

|                           | *Toàn cục, ảnh hưởng mọi thứ*       | *Cục bộ, ảnh hưởng vật lân cận* |
| ------------------------- | ----------------------------------- | ------------------------------- |
| *Chiếu ra mọi hướng*      | **Ánh sáng môi trường (Ambient)**   | **Đèn điểm (Point light)**      |
| *Chiếu theo một hướng*    | **Ánh sáng có hướng (Directional)** | **Đèn rọi (Spotlight)**         |

Các hình dạng đèn khác thực chất chỉ là biến thể của bốn loại cốt lõi này.

* Đèn diện tích (Area light) là những chiếc đèn rọi hình chữ nhật phẳng và rộng
* Đèn ống (Tube light) là những chiếc đèn điểm kéo dài
* Vật liệu phát sáng (Emissive material) / "chiếu sáng bằng texture" sử dụng các pixel tự phát sáng hoạt động tương tự đèn điểm

### Tĩnh (static) so với động (dynamic)

**Ánh sáng tĩnh (static light)** hoàn toàn không thay đổi gì cả, trong khi **ánh sáng động (dynamic light)** có thể thay đổi về màu sắc, cường độ, hướng chiếu hoặc vị trí.

Ánh sáng tĩnh gần như luôn tốt hơn cho tốc độ khung hình vì engine có thể "bake" (nướng sẵn) dữ liệu ánh sáng như lightmap và phản xạ -- nhưng việc phải bake lại liên tục rất phiền phức, và dữ liệu ánh sáng cũng có thể ngốn rất nhiều bộ nhớ.

Ngược lại, ánh sáng động giúp level có thể biến đổi và phản ứng linh hoạt, cho phép tạo ra đèn có thể bật tắt, di chuyển hay chu kỳ ngày-đêm -- nhưng nếu có quá nhiều nguồn sáng, nó có thể làm quá tải máy của người chơi khiến tốc độ khung hình tụt thảm hại.

![biểu đồ UV của lightmap cho map "New York City" trong Overwatch 2, hình ảnh của Bruce Wilkie (qua PlayOverwatch.com)](IMG262)

### Vật phát sáng (fixture) so với nguồn sáng (light source)

**Vật phát sáng (light fixture)** là một nguồn tạo sáng hữu hình và có sức thuyết phục, chẳng hạn như bóng đèn hay lò sưởi. Một khung cửa sổ đón ánh nắng mặt trời cũng giống như một vật phát sáng vậy. Trong một level game, đây thường là một chi tiết kiến trúc hoặc một đồ vật đèn trang trí.

Nó khác hoàn toàn với nguồn sáng trong engine, thứ thực chất là một nguồn sáng vô hình chẳng có nguyên nhân hiển hiện nào. Kiểu ánh sáng đó trông thường khá kỳ quặc, và đơn giản là không hề tồn tại ngoài đời thực.

**Ánh sáng có nguồn gốc hợp lý (motivated light)** là một nguồn sáng đi kèm với một vật phát sáng có sức thuyết phục.

Lưu ý rằng *một vật phát sáng duy nhất thực ra có thể làm căn cứ cho nhiều nguồn sáng vô hình trong engine.* Trong bức ảnh phía dưới của Harley Wilson, chỉ có hai vật phát sáng nhìn thấy được: một lò sưởi ánh cam và một khung cửa sổ ánh xanh xám. *Nhưng thứ trông như chỉ có hai ngọn đèn ấy thực chất lại là hơn 11 nguồn sáng cộng lại!*

![nghiên cứu chiếu sáng thời trung cổ hiển thị các thực thể đèn của Harley Wilson (qua Artstation.com)](IMG263)

## Lý thuyết chiếu sáng

Dưới đây là hai cách tiếp cận thiết kế chiếu sáng:

* **Chiếu sáng ba điểm (Three point lighting):** lý thuyết phổ biến cho các loại hình 2D như điện ảnh và nhiếp ảnh
* **Chiếu sáng D6 (D6 lighting):** trừu tượng hơn nhưng mang tính 3D hơn, dành cho kiến trúc sư và nhà thiết kế nội thất

### Chiếu sáng ba điểm (Three point lighting)

**Chiếu sáng ba điểm** là một lý thuyết chiếu sáng gồm ba loại đèn:

* **Đèn chính (Key light):** nguồn sáng chủ đạo
* **Đèn phụ (Fill light):** nguồn sáng thứ cấp dịu hơn dùng để làm sáng các vùng bóng tối
* **Đèn viền (Rim light):** ánh sáng nhấn để làm nổi bật vật thể và các đường cạnh

Dù các khái niệm cốt lõi này rất hữu ích, lý thuyết này lại có những hạn chế đối với level design. Kỹ thuật này bắt nguồn từ nhiếp ảnh và điện ảnh, nên nó giả định những bố cục màn hình 2D cố định và tuyến tính -- chứ không phải một không gian 3D tương tác nơi người xem tự do di chuyển.

     *Để tìm hiểu thêm về lý thuyết chiếu sáng 2D này, xem* [*Chiếu sáng ba điểm*](L330)*.*

![Chiếu sáng ba điểm rất phổ biến trong nhiếp ảnh studio và chụp chân dung](IMG264)

### Chiếu sáng D6 (D6 lighting)

**Chiếu sáng D6** là một lý thuyết chiếu sáng tập trung vào độ phủ và không gian, lấy cảm hứng từ viên xúc xắc sáu mặt. Mỗi mặt đại diện cho một chiến lược chiếu sáng, tạo thành tổng cộng sáu chiến lược:

1. Tiêu điểm (Focal point) ⚀
2. Khung tiêu điểm (Focal frame) ⚁
3. Đường dẫn (Path) ⚂
4. Khu vực (Area) ⚃
5. Khu vực có tiêu điểm (Area with focal point) ⚄
6. Khu vực có đường dẫn (Area with path) ⚅

Lý thuyết này có nhiều ứng dụng hơn cho kiến trúc và level design, tuy nhiên nó lại khá ít người biết và không phổ biến bằng lý thuyết ba điểm.

     *Để tìm hiểu thêm về lý thuyết chiếu sáng 3D này, xem* [*Chiếu sáng D6*](L331)*.*

![phân tích nghiên cứu chiếu sáng trên blockout của Harley Wilson (từ Artstation.com)](IMG265)

## Cách chiếu sáng một level

Chiếu sáng có thể cực kỳ tốn thời gian, vì vậy đừng cố làm hoàn thiện toàn bộ ánh sáng chỉ trong một lần. Thay vào đó, hãy xây dựng sự linh hoạt trong quy trình làm việc của bạn và làm theo hướng lặp lại cải tiến dần (iterative).

Chúng tôi khuyên bạn nên chiếu sáng qua bốn lượt:

* Ánh sáng toàn cục
* Đèn định hướng (wayfinding) / đường chính (critical path)
* Đèn gameplay / encounter (trận chạm trán) chiến đấu
* Ánh sáng chi tiết và tạo tâm trạng

### 1. Ánh sáng toàn cục

Hãy bắt đầu bằng một lượt sơ bộ cho mọi đèn chính và đèn phụ mang tính toàn cục: ánh sáng bầu trời (skylight), ánh sáng môi trường (ambient light), cùng mọi skybox / hiệu ứng khí quyển.

Nếu bạn đang dùng bất kỳ vật liệu phát sáng (emissive material) nào làm đèn chính, ví dụ như một dòng sông dung nham rực sáng, hãy cấu hình luôn nguồn sáng này.

Nếu diện mạo bạn mong muốn có sử dụng ánh sáng gián tiếp được bake sẵn, hãy chạy thử ngay một lần bake ánh sáng chất lượng thấp. Một số giải pháp chiếu sáng toàn cục (global illumination) xịn sò (ví dụ như UE5 Lumen) thậm chí có thể chiếu sáng toàn bộ thế giới game chỉ với một đèn có hướng duy nhất mô phỏng ánh nắng mặt trời.

### 2. Đèn định hướng / đường chính

Tiếp theo, hãy đảm bảo mọi lối vào / lối ra quan trọng dọc theo [đường chính](L58) đều được chiếu sáng rõ ràng từ hướng tiếp cận mong muốn. Nhiều khả năng bạn sẽ cần dùng các nguồn sáng cục bộ, ví dụ đặt một vật phát sáng ngay cạnh khung cửa.

Hãy xây dựng sự phân cấp. Những lối ra lớn và quan trọng cần có ánh sáng trông trang trọng, nổi bật hơn, trong khi các không gian phụ nên dùng ánh sáng mờ hơn và ít tập trung hơn.

![các khung cửa được chiếu sáng rực rỡ giúp người chơi hiểu được dòng chảy (flow) của căn phòng; từ "Functional Lighting" của Magnar Jenssen](IMG266)

### 3. Đèn gameplay

Chiếu sáng để báo trước các encounter (hướng tiếp cận của kẻ địch, chiến tuyến, các chiến thuật khả dĩ và hướng đánh bọc sườn)

Chiếu sáng để làm nổi bật các yếu tố giải đố và gợi ý những khu vực nên khám phá

![đèn rọi mạnh thu hút sự chú ý vào bóng dáng (silhouette) của kẻ địch; từ "Functional Lighting" của Magnar Jenssen](IMG267)

### 4. Ánh sáng chi tiết và tạo tâm trạng

Tinh chỉnh và trau chuốt mọi thứ, nhưng đừng sa đà quá lâu, rất có thể nó trông đã đủ ổn rồi, và nếu bạn chỉnh sửa quá tay, bạn có thể vô tình phá hỏng hiệu quả đã đạt được từ lượt trước đó.

(TODO: thêm hình ảnh và ví dụ?)

## Các vấn đề thường gặp trong thiết kế chiếu sáng

### Bóng đổ quá tối sau khi bake ánh sáng?

Có thể các texture albedo của bạn quá tối. Nếu texture quá tối, mọi tia sáng nảy bật (bounce) sinh ra từ chúng sẽ đều yếu ớt, bất kể đèn của bạn có sáng đến đâu. Trừ khi bạn có lý do phong cách hoặc kỹ thuật cụ thể để làm khác đi, các texture diffuse chính của bạn thường nên nằm trong dải độ sáng 50-100%. Xem ["Texturing Values for Environments"](L332) của Rogelio Olguin, và tài liệu UDK cũ của Epic Games ["Epic Games Texturing Guidelines"](L333).

![biểu đồ độ sáng của texture albedo tối (trên) so với texture albedo tông trung tính (dưới), từ "Epic Games Texturing Guidelines"](IMG268)

![So sánh một khung cảnh dùng texture albedo tối (trái) so với texture albedo tông trung tính (phải), từ "Epic Games Texturing Guidelines"](IMG269)

## Các ví dụ về chiếu sáng

TODO: trưng bày các bối cảnh khác nhau (công nghiệp so với nhà ở) và các tâm trạng khác nhau (đáng sợ, ấm cúng)

![sơ đồ các biến thể chiếu sáng cho level design của Simon "Sock" O'Callaghan](IMG270)

## Ví dụ chiếu sáng: Ratchet and Clank - Rift Apart

![Tổng quan quy trình chiếu sáng cho Ratchet and Clank: Rift Apart, từ [GDC 2022: Recalibrating Our Limits: Lighting on 'Ratchet and Clank: Rift Apart' (qua YouTube)](L324)](IMG252)

![](IMG253)

![](IMG254)

![](IMG255)

## Ôn lại nhé\...

**Chiếu sáng** mang lại chiều sâu thị giác cho khung cảnh, cho phép người chơi ước lượng khoảng cách và phân biệt hình khối. Bởi nó đảm nhận một công năng gameplay cực kỳ quan trọng, bạn nên thực hiện một **lượt chiếu sáng** từ sớm trong quy trình level design, trước cả lượt mỹ thuật chính thức.

Công nghệ chiếu sáng trong game chỉ là một ảo ảnh thô sơ xấp xỉ ánh sáng ngoài đời thực. Rất nhiều hiệu ứng ánh sáng trong game thực chất còn chẳng dùng đến bất kỳ hệ thống chiếu sáng nào.

Có 4 loại nguồn sáng cốt lõi: **ánh sáng môi trường (ambient), ánh sáng có hướng (directional), đèn điểm (point), và đèn rọi (spotlight).** Những loại đèn này có thể là *tĩnh (static)* hoặc *động (dynamic)*, và **có nguồn gốc hợp lý (motivated)** từ một **vật phát sáng (light fixture)** nhìn thấy được hoặc *không có nguồn gốc (unmotivated)* mà chẳng có nguồn hiển hiện nào.

Lý thuyết chiếu sáng phổ biến nhất là chiếu sáng ba điểm, định nghĩa **đèn chính (key light)**, **đèn phụ (fill light)** và **đèn viền (rim light)** dựa trên hướng của ánh sáng so với camera và chủ thể.

Để chiếu sáng một level, hãy thực hiện từng bước qua nhiều lượt chiếu sáng. Làm ánh sáng toàn cục trước, sau đó chiếu sáng cho việc định hướng, tiếp theo là cho gameplay, và cuối cùng mới tới các chi tiết nhỏ hay tâm trạng.

## Tiếp theo thì sao?

* Chuyển tiếp sang phần [Mỹ thuật môi trường](L8).
* Chiếu sáng theo truyền thống là khía cạnh thị giác ngốn hiệu năng nhất của một level. Sau lượt chiếu sáng, bạn sẽ muốn thực hiện một lượt [tối ưu hóa](L243).

## Đọc thêm về chiếu sáng

### Chiếu sáng trong game

* ["Functional Lighting"](L334) của Magnar Jenssen viết về cách chiếu sáng level nhằm hỗ trợ khả năng đọc hiểu không gian cho gameplay bắn súng điển hình.
* ["Gamma and Linear Space"](L335) của Kinematic Soup đề cập đến một khía cạnh quan trọng nhưng thường bị bỏ qua trong đồ họa game: không gian màu và đường cong gamma.
* [GDC 2022: Recalibrating Our Limits: Lighting on 'Ratchet and Clank: Rift Apart' của Anna Roan và Brian Mullen (qua YouTube)](L324) là một cái nhìn tổng quan tuyệt vời về cách nhiều họa sĩ chiếu sáng AAA làm việc ngày nay, đi kèm rất nhiều ví dụ về quy trình và các bước lặp cải tiến.

### Chiếu sáng CG nói chung

* [Blender Conference 2022: The Secrets of Photorealism của Andrew Price (qua YouTube)](L336) là video nhập môn về chiếu sáng cảnh 3D để đạt độ chân thực như ảnh chụp. Bao gồm nhiệt độ màu, độ suy giảm ánh sáng (falloff), vật liệu, và quang học / hậu kỳ (post process).

### Thiết kế chiếu sáng ngoài đời thực

* *The Architecture of Natural Light,* của Henry Plummer. Monacelli Press: 2009.
* [*IESNA Lighting Handbook*](L337), ấn bản lần thứ 9 (2000). biên tập bởi Mark S. Rea.
