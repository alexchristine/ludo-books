=== FILE ldb-32 ===
<<<PAGE process/lighting/three-point.md>>>
# Chiếu sáng ba điểm

Lý thuyết chiếu sáng nhiếp ảnh / điện ảnh với ba loại nguồn sáng

**Chiếu sáng ba điểm (Three point lighting)** là lý thuyết thiết kế ánh sáng được dùng trong điện ảnh, sân khấu và nhiếp ảnh, với ba loại đèn khác nhau:

(1) **Đèn chính (Key light)** là nguồn sáng chủ đạo chiếu sáng phần lớn chủ thể hoặc khu vực. Trong hầu hết các level (màn chơi), đây thường là một nguồn sáng định hướng (directional light — như ánh sáng mặt trời) hoặc một đèn rọi (spotlight) mạnh, sáng với hằng số suy giảm (falloff) cao (như đèn pha). Đèn chiếu sáng chức năng (Task light).

(2) **Đèn phụ (Fill light)** làm sáng các vùng tối hơn để tránh khiến mọi thứ chìm nghỉm trong bóng tối. Để chiếu bù cho một level game, chúng tôi thường dùng ánh sáng môi trường (ambient light) và (rất nhiều) đèn điểm (point light) mờ, dịu, vô hình lơ lửng giữa phòng, nhưng đèn rọi góc rộng cường độ thấp cũng rất hữu ích khi bạn muốn định hướng ánh sáng phụ — ví dụ như tránh để ánh sáng phụ hắt lan lên trần nhà. Ánh sáng môi trường, ánh sáng phủ nền (wash).

(3) **Đèn viền (Rim light)** làm nổi bật các đường cạnh để tách tiền cảnh khỏi hậu cảnh. Đèn nhấn (Accent light).

![](IMG271)

*(Và trong nhiếp ảnh chân dung, đôi khi còn có thêm loại thứ tư là **đèn hậu cảnh (background light)** giúp làm sáng phông nền để làm dịu các vùng bóng đổ gượng gạo tạo ra bởi đèn chính và đèn phụ.)*

Hãy để ý cách đèn chính và đèn phụ trong ví dụ này nằm gần như vuông góc với nhau, trong khi đèn viền / đèn ngược sáng (back light) nằm phía sau chủ thể. Hãy đặc biệt chú ý đến vị trí và hướng chiếu của đèn! **Vị trí của nguồn sáng, xét trong tương quan với các nguồn sáng khác, sẽ quyết định chức năng của nó.**

![](IMG272)

Tuy nhiên, vấn đề lớn khi áp dụng chiếu sáng ba điểm cho game là lý thuyết này giả định bạn có toàn quyền kiểm soát camera. Thế còn khi người chơi tự điều khiển camera thì sao?

Các loại đèn trong hệ thống ba điểm phụ thuộc vào hướng của nguồn sáng so với camera — đèn viền là đèn viền bởi vì nó chiếu sượt qua cạnh chủ thể, nhưng nếu bạn tiếp cận từ một góc khác, lúc này chẳng còn màn đánh viền nào nữa — đèn viền giờ đã biến thành đèn chính! Nếu nhìn từ phía trước nó trông như một bóng đen mờ ảo, thì nhìn từ phía sau nó sẽ sáng lóa lên như con nai bị đèn pha ô tô chiếu thẳng vào mặt. Vị trí đặt đèn rất quan trọng, nhưng vị trí đặt camera cũng quan trọng không kém.

Vì vậy, để sử dụng hiệu quả lý thuyết chiếu sáng ba điểm trong các game có di chuyển tự do và camera tự do, bạn cần dự đoán cách người chơi sẽ sử dụng cả hai yếu tố đó.

Trong một game góc nhìn thứ nhất, điều đó có nghĩa là biết sơ bộ người chơi sẽ đi đâu và nhìn về hướng nào. May mắn thay, chúng tôi đã có sẵn một công cụ để giới hạn chuyển động và góc xoay của người chơi: đó chính là bố cục (layout) level của bạn! Nếu bạn đóng khung một chủ thể theo một cách nhất định, hoặc giới hạn hướng tiếp cận vào một chiều cụ thể, bạn có thể đặt đèn phục vụ cho góc nhìn đó. **[Bố cục](L3) của bạn chính là một công cụ chiếu sáng.**

![](IMG273)

### Chiếu sáng điện ảnh

Ứng dụng phổ biến nhất của chiếu sáng ba điểm trong game là để **chiếu sáng nhân vật trong các đoạn phim cắt cảnh (cinematics / cutscenes).** Vì bạn kiểm soát camera nhiều hơn trong cắt cảnh, bạn nên vận dụng nhiều kỹ thuật chiếu sáng mang tính điện ảnh hơn — bởi về cơ bản bạn đang làm phim mà.

TODO: tóm tắt nội dung từ các bảng hướng dẫn nhanh về chiếu sáng điện ảnh này của Derek L. Brand, họa sĩ ý tưởng cấp cao (senior concept artist) của Psychonauts 2 tại Double Fine <https://twitter.com/DerekLBrand/status/1440089196467609608>

![chiếu sáng nhân vật bằng đèn chính, tài liệu nội bộ dùng cho Psychonauts 2 của Derek L. Brand https://twitter.com/DerekLBrand/status/1440089196467609608 ](IMG274)

![chiếu sáng nhân vật bằng đèn phụ, tài liệu nội bộ dùng cho Psychonauts 2 của Derek L. Brand https://twitter.com/DerekLBrand/status/1440089196467609608 ](IMG275)

![chiếu sáng qua phân tích phơi sáng và sắc độ (value), tài liệu nội bộ dùng cho Psychonauts 2 của Derek L. Brand https://twitter.com/DerekLBrand/status/1440089196467609608 ](IMG276)

<<<PAGE process/lighting/d6-lighting.md>>>
# Chiếu sáng D6

Lý thuyết chiếu sáng thiết kế nội thất không gian với sáu chiến lược chiếu sáng

**Chiếu sáng D6 (D6 lighting)** sử dụng sáu mặt của một viên xúc xắc game sáu mặt thông thường (1d6) (⚀ ⚁ ⚂ ⚃ ⚄ ⚅) để giúp bạn ghi nhớ các chiến lược chiếu sáng khác nhau.

Chiến lược này tập trung vào việc chiếu sáng cho [dòng chảy (flow)](L10), chứ không chỉ chiếu sáng theo một góc nhìn hay phối cảnh camera cụ thể. Nó đại diện cho cách tiếp cận mang tính kiến trúc và không gian hơn khi chiếu sáng một level (màn chơi), và trong hầu hết trường hợp, chúng tôi khuyến khích bạn ưu tiên loại lý thuyết chiếu sáng này hơn là chiếu sáng ba điểm.

### ⚀ 1. Điểm nhấn (Focal point)

Đặt một nguồn sáng đơn lẻ để nhấn mạnh một điểm hoặc vị trí cụ thể, nhằm gợi ý người chơi tiến về đúng vị trí đó.

Đèn điểm (point light) đối xử bình đẳng với mọi góc độ, trong khi tính định hướng của đèn rọi (spotlight) gợi ý rõ hơn một góc tiếp cận hoặc chủ đích cụ thể. Hãy tưởng tượng một ô cửa sổ đơn độc, một đống lửa trại, đèn pha ô tô, đèn pha công suất lớn, hay một ánh đèn sân khấu đơn độc đầy kịch tính chiếu chếch xuống.

### ⚁ 2. Khung nhấn (Focal frame)

Đặt hai nguồn sáng tương tự nhau cạnh nhau để đóng khung thứ gì đó nằm ở khoảng không gian ở giữa. Cách này sẽ gợi ý hướng tiếp cận vuông góc với khung đó.

Đóng khung một lối vào hoặc lối ra. Đuốc, đèn tường (sconces).

### ⚂ 3. Lối đi / ranh giới (Path / boundary)

Chiếu chếch các đèn rọi vào một bức tường để "phủ đều" (wash) ánh sáng lên bề mặt đó

### ⚃ 4. Không gian (Space)

### ⚄ 5. Không gian có điểm nhấn (Space with focal point)

### ⚅ 6. Không gian có lối đi đóng khung (Space with framed path)

<<<PAGE process/lighting/darkness.md>>>
# Chiếu sáng cho bóng tối

cách chiếu sáng cảnh đêm / buổi tối để tạo không khí u tối nhưng vẫn giữ được độ dễ đọc

Khi chiếu sáng các cảnh ban đêm hoặc môi trường ánh sáng yếu đầy bóng tối, các nhà phát triển game nhìn chung tuân theo quy ước của ngành điện ảnh (["Bóng tối kiểu Hollywood" ("Hollywood Darkness")](L338)): **hãy làm cho nó *có cảm giác* tối, chứ đừng thực sự làm cho nó tối om.**

Các nhà làm phim thời kỳ đầu quay cảnh đêm bằng kỹ thuật "ngày giả đêm" (day-for-night): quay vào sáng sớm rồi làm tối hình ảnh một cách nhân tạo bằng kính lọc xanh dương. Ngày nay, ánh sáng nhân tạo và máy quay tốt hơn giúp các nhà làm phim đương đại có thể quay cả những cảnh "quay đêm thật" (night-for-night). Một số đạo diễn hình ảnh (ví dụ [Steve Yedlin cho *Knives Out (2019)*](L339)) thậm chí còn kết hợp cả hai kỹ thuật, ghép chồng các cảnh quay ngày giả đêm và quay đêm thật lại với nhau để tạo ra một diện mạo giàu tính ấn tượng.

Nếu chúng tôi chiếu sáng level (màn chơi) một cách "chính xác" với bóng tối đen kịt như mực, thì người chơi sẽ không thấy đường mà đi và trở nên ức chế.

 *Trang này xây dựng dựa trên các thuật ngữ và khái niệm từ trang* [*Chiếu sáng (Lighting)*](L9) *chính.*

## Thiết lập cảnh đêm chung

Ngoài đời thực, ánh trăng có màu trắng (ánh sáng phản chiếu từ mặt trời)... Còn trong phim và game, ánh trăng lại có màu hơi xanh dương. Trăng tròn sẽ đổ bóng rõ nét, sắc cạnh, còn những buổi tối nhiều mây sẽ tạo ra rất ít bóng đổ

Đèn phụ (Fill light) = các đèn điểm mờ, dịu ánh xanh dương, không đổ bóng và có độ suy giảm (falloff) mềm

Đừng áp ánh sáng môi trường phẳng (flat ambient) lên mọi vùng bóng tối; bạn muốn MỘT SỐ vùng bóng đổ chìm hẳn xuống mức đen 0%, nếu không bạn đang không tận dụng hết dải tương phản động (dynamic range). Hãy dùng ánh sáng môi trường có hướng (directional ambient)

Hãy nhớ: đừng dựa vào các texture albedo tối màu để làm tối cảnh! Hãy để ánh sáng tạo ra cảm giác bóng tối. Nếu bạn "nướng" (burn) bóng tối thẳng vào texture, các texture của bạn sẽ kém khả năng tái sử dụng, khó chiếu sáng lại hơn, và bạn sẽ buộc phải đẩy ánh sáng lên mức sáng gắt quá đà để bù lại.

Dùng đèn viền (rim lighting) để nhấn mạnh hình bóng (silhouette) trong khi vẫn để phần lớn chủ thể nằm trong bóng tối

Vì phụ thuộc quá nhiều vào màu xanh dương nên phối màu xanh-cam (blorange) rất phổ biến, nhưng hãy cố gắng tránh kiểu xanh-cam đơn điệu bằng cách đưa thêm màu thứ ba vào hoặc tinh chỉnh dải sắc độ (hue)

![bảng cảm hứng (moodboard) về các kịch bản chiếu sáng khác nhau cho "Numbani" trong Overwatch 2, ảnh của Fabien Christin (qua PlayOverwatch.com)](IMG277)

Trong hình trên từ Overwatch 2, hãy chú ý đến độ sáng, độ tương phản và bảng màu trong kịch bản chiếu sáng ban đêm (góc dưới bên phải). Điều gì làm cho một cảnh đêm có cảm giác giống cảnh đêm?

* thực ra nó khá sáng; thứ khiến nó có cảm giác tối là độ tương phản và độ phản chiếu bóng (specular) được tăng lên
* các nhân vật là những hình bóng sẫm màu hơn đặt trên đường chân trời sáng hơn
* không chỉ là kiểu xanh-cam nhàm chán; có rất nhiều sắc tím và vàng được pha trộn vào

## Thiết kế bóng đổ

![Sơ đồ bóng đổ của James Gurney, từ https://gurneyjourney.blogspot.com/2010/02/light-and-form-part-1\_15.html](IMG278)

## Phản đối "bóng tối kiểu Hollywood" trong game

Chiếu sáng game theo phong cách "bóng tối kiểu Hollywood" mang lại cảm giác thương mại trau chuốt hơn, phù hợp với văn hóa thị giác đại chúng phổ thông.

Cũng như trong điện ảnh, một số nghệ sĩ cố tình muốn tránh phong cách này và những hàm ý đi kèm với nó. Nếu kiểu bầu không khí đó không phù hợp với mục tiêu trải nghiệm của dự án (tức là bạn muốn làm thứ gì đó gây bất an, bối rối, chói gắt, hay thử nghiệm về mặt thị giác) thì bạn có thể bỏ qua phần lớn lời khuyên trên trang này.

### Chiếu sáng như một cơ chế gameplay

Những game sử dụng nhiều ánh sáng động (dynamic lighting) và đèn pin, đặc biệt là game kinh dị, có thể muốn có chọn lọc để những cảnh cao trào căng thẳng chìm hẳn vào bóng tối đen kịt.

## Nguồn / Đọc thêm

* [**"How to Light for Darkness | 5 Cinematography Techniques"**](L340) là một video giới thiệu dài 15 phút rất hay về chiếu sáng và thiết kế sản xuất cho cảnh đêm của đạo diễn hình ảnh Valentina Vee. Dù cô tập trung vào các kỹ thuật của ngành điện ảnh, phần lớn tư duy thị giác của cô đều có thể áp dụng cho game.
* **"**[**Lighting a Night Time Scene in Source 2's Hammer**](L341)**"** là loạt video 4 phần dài 3,5 giờ, trong đó họa sĩ mỹ thuật môi trường (environment artist) [Helder Pinto](L342) (Crysis, Overwatch) chiếu sáng một con phố Bồ Đào Nha vào ban đêm kèm theo phần bình luận chi tiết. Phần lớn quy trình làm việc của anh gắn riêng với công cụ Hammer của Source 2, nhưng tư duy chung thì áp dụng được cho bất kỳ công cụ hay engine nào.

<<<PAGE process/env-art.md>>>
# Mỹ thuật môi trường (Environment Art)

trau chuốt hình khối và bổ sung chi tiết thị giác, đồng thời giữ vững sự rõ ràng và tính công năng


<<<PAGE process/env-art.md (tiếp)>>>
## Mỹ thuật môi trường là gì?

**Mỹ thuật môi trường (Environment art)** (hay gọi tắt là "env art") là việc trang trí thẩm mỹ cho một level (màn chơi) hoặc thế giới game, đồng thời vẫn bảo toàn công năng cốt lõi và gameplay của nó.

Công việc này bao gồm xây dựng một thư viện các module, đạo cụ (prop), texture, vật liệu (material) và các tài nguyên mỹ thuật (art asset) khác, sau đó thực hiện **art pass (lượt hoàn thiện mỹ thuật)** cho level bằng cách sơn / bố trí đồ trang trí để bổ trợ cho thiết kế nền bên dưới.

![sơ đồ so sánh giữa level design với Level Design và mỹ thuật môi trường (environment art), sử dụng ảnh quy trình của "Gallente Research Facility" trong Dust 514 của CCP Games](IMG282)

Trước những năm 2000, các level designer thường tự làm luôn cả mỹ thuật môi trường của mình. Nhưng ngày nay, một level designer thường được kỳ vọng làm càng ít mỹ thuật thị giác càng tốt, còn họa sĩ mỹ thuật môi trường (environment artist) thường phải chờ có một bản [blockout (khối thô)](L4) hoàn chỉnh rồi mới bắt đầu art pass. Tuy nhiên, khi làm việc trong một nhóm nhỏ, level designer rất có thể sẽ phải tự tìm nguồn hoặc tự làm mỹ thuật môi trường, và ngược lại.

Ở đây **chúng tôi sẽ tập trung vào các nguyên tắc mỹ thuật môi trường chung** và những mối quan tâm ở tầm khái quát, để các level designer có thể hiểu rõ hơn quy trình mỹ thuật và phối hợp tốt hơn với các họa sĩ mỹ thuật môi trường. **Đây không phải là một cuốn sách về mỹ thuật môi trường.**

     *Để xem các đường dẫn đến texture, vật liệu và mô hình miễn phí, hãy xem mục* [*Tài nguyên (Resources)*](L21)*.*

     *Để xem các đường dẫn đến cộng đồng, trang web và sách chuyên sâu về mỹ thuật môi trường, hãy xem mục* [*Cộng đồng (Community)*](L22)*.*

![ảnh GIF động minh họa quy trình lặp giữa blockout và art pass cho "Deathstorm" trong Sniper Elite 4 (2017) (qua Twitter)](IMG283)


<<<PAGE process/env-art.md (tiếp)>>>
## Cách lập kế hoạch mỹ thuật môi trường

Trước khi bắt đầu một art pass, bạn cần có khả năng trả lời những câu hỏi sau:

* *Chủ đề (Theme).* Thời điểm trong ngày, khí hậu và địa điểm của level là gì?
* *Gameplay.* Phần nào cần được nhấn mạnh? Phần nào nên đơn giản, phần nào nên chi tiết?
* *Phong cách (Style).* Tả thực hay cách điệu? Kiểu tả thực nào, kiểu cách điệu nào?
* *Bảng màu (Palette).* Bảng màu tổng thể là gì, tâm trạng / không khí ra sao? Những kiểu hình khối nào?
* *Sản xuất (Production).* Phần nào cần làm trước, và phần nào nên làm sau cùng (hoặc khỏi làm luôn)?

  *Để tìm hiểu thêm về việc lập kế hoạch, hãy xem mục* [*Tiền kỳ (Pre-production)*](L23) *và* [*Nghiên cứu (Research)*](L37)*.*

![concept art nội bộ, ảnh tư liệu tham khảo và nghiên cứu hình bóng (silhouette) cho The Last Of Us Part 2 (2020), bảng tổng hợp của John Sweeney](IMG284)

### Concept art

**Concept art (tranh ý tưởng)** nhìn chung là bất kỳ tác phẩm mỹ thuật thị giác nào được dùng để lên kế hoạch cho game, chứ không dùng trực tiếp trong chính bản game.

Đôi khi mục tiêu của concept art là truyền tải một chủ đề hoặc bầu không khí tổng thể mong muốn, trong khi những lúc khác nó phải truyền đạt các thông số kỹ thuật và chi tiết cụ thể cho tài nguyên mỹ thuật. Hãy tự hỏi bản thân: bức concept art này dùng để truyền cảm hứng, hay đang cố gắng giải quyết một bài toán thiết kế thị giác cụ thể?

Tranh không khí mang tính truyền cảm hứng (inspirational mood art) hữu ích nhất trong giai đoạn tiền kỳ (đặc biệt khi đi gọi vốn / thuyết trình một dự án thương mại với nhà phát hành) hoặc đầu giai đoạn sản xuất, nhưng tranh kỹ thuật chi tiết lại hữu ích hơn vào giai đoạn sau của quá trình sản xuất.

{% hint style="danger" %}
**Nếu bạn sử dụng concept art của ai đó, hãy ghi nguồn đầy đủ cho họ** — hoặc thậm chí liên hệ với họa sĩ để xin phép trước khi bắt tay vào làm. Việc ghi công (attribution) cực kỳ quan trọng nếu bạn đang tìm việc; trong ngành này ai cũng quen biết nhau cả, và việc quên ghi nguồn cho người khác sẽ trông như một lá cờ đỏ (red flag) lớn đấy.
{% endhint %}

![concept art góc nhìn thứ nhất (paintover?) cho ý tưởng môi trường "underground vault" trong Portal 2 (2011)](IMG285)

### Paintover

**Paintover (vẽ đè)** là một dạng concept art bắt đầu từ một ảnh chụp màn hình 3D, sau đó họa sĩ đúng nghĩa là "vẽ đè lên" bức ảnh chụp màn hình bên dưới để hình dung phiên bản tiếp theo.

Việc vẽ paintover lên một ảnh chụp màn hình [blockout](L4) để lên kế hoạch cho art pass là cực kỳ phổ biến. Quy trình này tiết kiệm rất nhiều thời gian vì họa sĩ không phải tự tay dựng lại phép tính phối cảnh cho các hình khối cơ bản. Chính vì lý do này, ngay cả các họa sĩ 2D cũng nên có ít nhất một số kiến thức cơ bản về công cụ 3D, để họ có thể tự dựng blockout phục vụ cho việc vẽ paintover.

Đôi khi họa sĩ sẽ hoàn thiện bức vẽ trông như một tác phẩm concept art chỉn chu (xem hình trên)... nhưng thông thường paintover chủ yếu dùng để trao đổi phản hồi trực tiếp giữa các họa sĩ: đề xuất chỉnh sửa, sửa lỗi và ghi chú (xem hình dưới).

![bản paintover có chú thích kèm ghi chú cho "The Quarry" của Adam Dencker [(qua Artstation.com)](L343)](IMG279)

### Model sheet

**Model sheet (bảng thiết kế mô hình)** là một dạng concept art chuyên biệt hơn cho từng tài nguyên mỹ thuật riêng lẻ, bao gồm các hình chiếu trực giao (orthographic view) để họa sĩ sản xuất (production artist) dựa vào đó làm việc, cùng với các bản dựng mô phỏng trong ngữ cảnh (contextual mockup) để cho thấy tài nguyên đó sẽ được sử dụng ra sao trong game.

Trong bức concept art / model sheet ở hình bên dưới, hãy để ý chúng ta có thể hình dung rất rõ mô hình bệ tinh thể băng hình bát giác này sẽ hòa hợp thế nào vào toàn bộ chủ đề môi trường. Hơn nữa, các hình chiếu trực giao từ trên xuống và từ dưới lên đã giải đáp các thắc mắc của họa sĩ đạo cụ (prop artist) về cấu tạo lẫn màu sắc, và có thể dễ dàng đưa thẳng vào phần mềm dựng hình 3D để làm tham chiếu. Các hình chiếu trực giao nhấn mạnh đường viền góc màu vàng kim của từng bệ đứng, trong khi hình minh họa ở góc dưới bên phải cho thấy các đường viền góc này khớp nối (tile) với nhau ra sao để tạo hiệu ứng thị giác đan cài — gộp cả hai lại, chúng giúp họa sĩ mỹ thuật môi trường hiểu rõ những chi tiết nào là quan trọng cần giữ gìn và chuyển tải vào tài nguyên trong game.

![tác phẩm kết hợp giữa concept art, model sheet và paintover của Sarah Morris cho Spyro: Reignited](IMG286)
