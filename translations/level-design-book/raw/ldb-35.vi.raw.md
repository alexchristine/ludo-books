=== FILE ldb-35 ===
<<<PAGE process/env-art/storytelling.md>>>
# Kể chuyện

Cách kể một câu chuyện bằng level design

## Tại sao nên kể chuyện bằng level design?

Nhiều người chơi yêu thích trò chơi điện tử vì khía cạnh tự sự. Thật cuốn hút khi được khám phá một không gian ảo, gặp gỡ những cư dân ảo trong đó, và chứng kiến hành động của người chơi tác động đến thế giới hư cấu trong game theo những cách lớn hay nhỏ. Các game hành động và nhập vai thương mại thường xem thiết kế thế giới như một lớp "vỏ bọc" theo chủ đề để trang trí cho các level (màn chơi), trong khi các game walking simulator lại đề cao khía cạnh kể chuyện này lên trên hết thảy. Mỗi dự án sẽ nhấn mạnh yếu tố tự sự môi trường ở một mức độ khác nhau, tùy thuộc vào các trụ cột thiết kế (pillar) cốt lõi và mục tiêu thiết kế của dự án đó.

Thiết kế tự sự hiển nhiên là một chủ đề rộng lớn, phức tạp và xứng đáng có hẳn một cuốn sách riêng. Vì vậy ở đây chúng tôi sẽ tập trung vào công việc kể chuyện mà cụ thể là các level designer, họa sĩ mỹ thuật môi trường (environment artist) và người làm scripting đảm nhận:

* [Nhịp độ (pacing)](L24) là cốt truyện tổng thể / trình tự các sự kiện trong level.
* [Xây dựng thế giới (worldbuilding)](L38) là phần thiết kế ý tưởng cho bối cảnh của level.
* Kể chuyện bằng môi trường (environmental storytelling)
* Dàn dựng cảnh (choreography)

## Kể chuyện bằng môi trường

Trong level design, **kể chuyện bằng môi trường** là việc xây dựng một level nhằm truyền tải hoặc gợi ý về một sự kiện đã xảy ra trong quá khứ.

Trong khi xây dựng thế giới quan tâm đến toàn bộ thế giới hư cấu của game ở một phạm vi (scope) cực lớn nhìn từ xa, thì kể chuyện bằng môi trường lại tập trung vào từng căn phòng riêng lẻ ở góc độ chi tiết, cận cảnh hơn. Chuyện gì đã xảy ra ở đây, trong chính căn phòng này với những nhân vật cụ thể này?

Ví dụ: Gone Home, Everybody's Gone to the Rapture

## Dàn dựng cảnh

Kể chuyện bằng môi trường rất hữu ích để truyền tải các sự kiện quá khứ hoặc bối cảnh tĩnh trong game, nhưng không thể khắc họa những sự kiện đang diễn ra ở thời điểm hiện tại. Chúng ta cần một công cụ khác: **dàn dựng cảnh (choreography)** là một hình thức tự sự trong game nơi các nhân vật/đối tượng trong game di chuyển / thay đổi ngay trước ống kính. Khi một nhân vật vừa đi vừa nói, một chiếc xe tông xuyên qua bức tường, hay một con quái vật gầm gừ từ trong bóng tối -- đó là một chuỗi sự kiện được lập trình sẵn (scripted sequence), thường được dàn dựng bằng một công cụ tách biệt khỏi trình biên tập level chính.

Ví dụ: các entity scripted sequence của Half-Life 1, công cụ FacePoser của Half-Life 2, công cụ chore của Telltale, công cụ choreo của Witcher 3, Unity và Unreal

## Level design theo hình dáng cốt truyện

Theo nghĩa rộng hơn, mọi thứ trong game đều nên phục vụ cho việc kể chuyện. Gameplay và các câu đố cũng là một phần của tự sự. Để kể một câu chuyện game hiệu quả, nhà thiết kế tự sự [Emily Short khuyên](L354) nên gắn kết chặt chẽ câu chuyện với [đường chính (critical path)](L14):

> Công việc của bạn là làm sao cho người chơi khó lòng mà hoàn thành game mà không hiểu câu chuyện của bạn. \[...]

> Điều này có nghĩa là người chơi phải bắt gặp, và lý tưởng nhất là sử dụng, mọi mẩu thông tin thiết yếu trong câu chuyện. "Bắt gặp" có thể là "đọc trên màn hình", "nghe trong lời thoại" hay "xem trong một đoạn cắt cảnh", nhưng việc chỉ bắt gặp thông tin có giá trị kém xa so với việc sử dụng thông tin trong một ngữ cảnh tương tác. Vì thế tốt nhất là người chơi cần phải hành động dựa trên từng nhịp cốt truyện quan trọng đó.
>
> Để thiết kế theo hướng này, hãy bắt đầu bằng việc xác định các nhịp cốt truyện thiết yếu. Đâu là những sự kiện mà người đọc bắt buộc phải biết để hiểu câu chuyện này?
>
> Đây là một tập hợp con, có lẽ là một tập hợp con rất nhỏ, trong số tất cả những chi tiết mà người đọc có thể biết. Nhiều chi tiết xây dựng thế giới và động cơ của các nhân vật phụ có lẽ có thể lược bỏ mà không làm hỏng trải nghiệm. Nhưng nếu sức nặng của câu chuyện phụ thuộc vào việc người chơi biết được động cơ bí mật của nhân vật chính, thì thông tin đó là sống còn. \[...]

> Hãy xác định xem thông tin nào là sống còn. Lập một danh sách. Hãy trung thực với bản thân và giữ danh sách đó càng ngắn càng tốt. \[...]
>
> Một khi bạn đã có danh sách các dữ liệu sống còn, hãy xác định mối quan hệ phụ thuộc giữa chúng. Sự kiện nào cần sự kiện khác đi trước thì mới có nghĩa? Sự kiện nào tạo ra tác động mạnh nhất nếu xuất hiện sau những sự kiện khác? Nếu việc khám phá động cơ bí mật của nhân vật chính sẽ hiệu quả hơn sau khi chúng ta thấy họ phạm tội, điều đó tạo ra lý do để sắp xếp thứ tự. Hãy biến danh sách của bạn thành một sơ đồ phụ thuộc.
>
> \-- Emily Short, ["Plot-shaped level design"](L354), ngày 18 tháng 5 năm 2016

## Để ôn lại

*

## Bước tiếp theo là gì?

* Thiết kế tự sự cho các level lý tưởng nhất nên bắt đầu từ giai đoạn [tiền sản xuất](L23), khi lên ý tưởng cho các [mục tiêu trải nghiệm](L236) cốt lõi của dự án. Trong giai đoạn [sản xuất](broken://pages/-M-a0tN0YseLJA0Q8-po), việc kể chuyện dựa vào sự kết hợp giữa [scripting](L30), [hoàn thiện mỹ thuật (art pass)](L8) và [ánh sáng](L9).
* Hãy thử làm một bài tập về kể chuyện bằng môi trường.

<<<PAGE process/env-art/optimization.md>>>
# Tối ưu hóa

Chẩn đoán các vấn đề hiệu năng của một level (màn chơi) và tinh chỉnh để nó chạy mượt mà hơn

Game có chạy cực kỳ chậm khi bạn thử chơi level của mình không? Người chơi hoặc người chơi thử (playtester) của bạn có phàn nàn về giật lag, tốc độ khung hình thấp, hay thời gian tải quá lâu không? Nếu có, thì có lẽ đã đến lúc bạn tối ưu hóa level để nó chạy hiệu quả hơn.

## Tối ưu hóa là gì?

**Tối ưu hóa** là quá trình chẩn đoán vấn đề và tinh gọn hiệu năng trên toàn bộ game hoặc một level. Quá trình này thường rất phức tạp, mang tính đặc thù cao và vượt xa phạm vi (scope) của cuốn sách level design này. Cũng giống như việc làm map, cách thực sự duy nhất để giỏi tối ưu hóa là tối ưu thật nhiều game, rồi rút kinh nghiệm từ thực tế.

### Đây là việc của ai?

Khi làm việc theo nhóm, phần lớn những cân nhắc về hiệu năng này sẽ vượt xa trách nhiệm của level designer.

Ví dụ, nếu việc tìm đường cho hai NPC khiến game tụt xuống còn 5 FPS, thì việc tối ưu đó thuộc trách nhiệm của lập trình viên engine / AI. Tuy nhiên, nếu level designer lại cố tạo ra một trận chiến hoành tráng với hàng tá NPC, trong khi game vốn chưa bao giờ được thiết kế để hỗ trợ kiểu encounter (trận chạm trán) đó, thì rõ ràng lỗi phần nhiều nằm ở level designer.

Các studio thương mại lớn thường thuê tech artist và tech level designer, những người có nhiệm vụ chính có thể bao gồm tối ưu tài nguyên mỹ thuật và level. Nhưng trong một nhóm phát triển nhỏ hơn, tối ưu hóa về cơ bản là trách nhiệm của tất cả mọi người.

### Khi nào nên tối ưu hóa

"Đừng quá sớm, và cũng đừng quá muộn."

Tối ưu hóa quá sớm là ["tối ưu hóa sớm"](L355) (premature optimization) và cực kỳ phí thời gian vì dự án của bạn còn thay đổi chóng mặt. Tối ưu một thứ mà người chơi thậm chí có thể sẽ chẳng bao giờ nhìn thấy để làm gì chứ?

Nhưng làm sao bạn biết thứ gì đó có trụ lại được đến phiên bản cuối cùng hay không? Có lẽ chỉ khi nó vận hành ổn... và đôi khi bạn chỉ có thể đưa ra phán quyết đó sau khi đã thử tối ưu nó.

## Lên kế hoạch tối ưu hóa

Lý tưởng nhất, tối ưu hóa là thứ bạn phải lên kế hoạch ngay từ đầu. Ngay từ giai đoạn [tiền sản xuất](L23), bạn nên trả lời được những câu hỏi sau về phạm vi kỹ thuật của dự án:

* **Nền tảng mục tiêu là gì?** Ví dụ, làm một game thế giới mở cho điện thoại phức tạp hơn rất nhiều so với máy tính để bàn chuyên chơi game.
* **Level lớn đến mức nào?** Một thành phố thế giới mở rộng lớn hay một lục địa RPG sẽ cần được chia thành các mảng nhỏ hơn để tải / giải phóng cẩn thận trong quá trình chơi, và cần được [blockout (khối thô)](L4) tương ứng.
* **Mật độ của level ra sao?** Một thế giới ngoài trời theo phong cách tả thực có thể đòi hỏi rất nhiều chi tiết chồng chéo tốn tài nguyên, trong khi một thế giới vẽ tay cách điệu có thể thưa thớt và giản lược hơn.
* **Level thoáng mở đến đâu?** Một level trong nhà chật hẹp với nhiều cửa ngăn dày đặc có thể tận dụng tốt hơn kỹ thuật loại bỏ vật bị che khuất (occlusion culling), trong khi một khung cảnh ngoài trời rộng lớn thoáng đãng thì rất khó chia nhỏ thành từng phân đoạn.
* **Hệ thống camera hoạt động thế nào?** Ví dụ, camera góc nhìn thứ nhất có thể thấy những tầm nhìn (sightline) rất xa, nên các level dày đặc chi tiết nhiều khả năng sẽ cần một dạng occlusion culling nào đó. Camera góc nhìn thứ ba cố định đồng nghĩa với việc bạn kiểm soát rất chặt bằng frustum culling (loại bỏ vật ngoài khung hình), và nếu một góc máy cụ thể nào đó bị giật lag, bạn chỉ việc dời vị trí camera hoặc xoay camera sang hướng khác là xong.

## Ngân sách hiệu năng

Trò chơi điện tử chạy trên những chiếc máy tính có tài nguyên hữu hạn. Tình trạng giật lag, tốc độ khung hình thấp xảy ra khi dự án của bạn xài lố **ngân sách (budget)** của một hoặc nhiều loại tài nguyên sau:

* Game được cấu thành từ các tệp tin được tải vào **bộ nhớ (memory)**. Khi bạn khởi động game, nó sẽ đưa các tệp tin cốt lõi vào một loại bộ nhớ ngắn hạn nhanh hơn gọi là RAM. Nếu có quá nhiều tệp tin cần tải vào RAM, thời gian tải sẽ kéo dài lê thê.
  * *Nếu level của bạn sử dụng quá nhiều mô hình chi tiết, texture, âm thanh hoặc hoạt ảnh khác nhau, thì có thể nó đang vượt quá **ngân sách bộ nhớ** của mình.*
* **CPU** là bộ phận chính của máy tính chịu trách nhiệm chạy hệ thống tệp, điều khiển, logic game, AI và âm thanh. Nếu bạn có quá nhiều NPC đang tự tìm đường trong một thành phố lớn và phức tạp, thì có lẽ CPU đang phải gồng mình quá sức để mô phỏng toàn bộ AI của chúng. Hoặc hãy tưởng tượng bạn có hàng nghìn con côn trùng trong thành phố ảo đó, và bạn cứ liên tục tạo mới / xóa bỏ côn trùng mỗi giây.
  * *Nếu level của bạn có quá nhiều đối tượng được mô phỏng khác nhau, thì nó có thể đang bị **nghẽn CPU (CPU-bound)**.*
* **GPU** (Graphics Processing Unit — Bộ xử lý đồ họa) chịu trách nhiệm kết xuất hình ảnh lên màn hình. Nó phải thu thập tất cả các sprite 2D và mô hình 3D đang hiển thị rồi xử lý chúng bằng một chương trình GPU đặc biệt gọi là shader. Khi có quá nhiều đối tượng cần vẽ hoặc khi shader quá phức tạp, GPU sẽ mất nhiều thời gian hơn để kết xuất khung hình camera.
  * *Nếu level của bạn chứa các đối tượng dày đặc chi tiết hình ảnh, hoặc thậm chí là hàng nghìn đối tượng đơn giản, thì nó có thể đang bị **nghẽn GPU (GPU-bound)**.*

Khi nói về ngân sách, các nhà phát triển game mở rộng phép ẩn dụ tài chính này:

* **Đắt (Expensive)** = tiêu tốn nhiều bộ nhớ hoặc thời gian xử lý
  * *ví dụ: "Trời đất, cái shader đó kéo game tụt xuống còn 10 FPS, đắt kinh khủng!"*
* **Rẻ (Cheap)** = dùng rất ít bộ nhớ hoặc thời gian xử lý
  * *ví dụ: "Khi người chơi cách xa 10 meters, chúng ta đổi sang một shader nước rẻ hơn."*

## Đo đạc hiệu năng (Profiling)

Một game có thể chạy chậm vì vô vàn lý do: bộ nhớ, CPU, GPU, v.v. Để tìm ra phần nào trong game là thủ phạm gây chậm, chúng ta phải đo đạc xem game engine đang làm gì -- việc này gọi là **profiling**.

Đừng bao giờ tối ưu hóa dựa trên niềm tin hay linh cảm, vì bạn rất có thể đoán sai nguyên nhân làm game chậm. **Profiling phải là bước đầu tiên của mọi đợt tối ưu hóa!** May mắn là các game engine hiện đại đều tích hợp sẵn một bộ công cụ profiling mạnh mẽ và dễ dùng.

### Cách profile một level trong Unity

* chơi thử (playtest) cùng với [bảng Stats trong tab Game](L356) để có định hướng cơ bản xem cần kiểm tra chỗ nào
* nếu bạn bị nghẽn CPU, hãy dùng [Profiler](L357) và tìm xem hàm code nào đang chạy quá thường xuyên hoặc có vẻ ngốn nhiều thời gian; nếu bạn không phải lập trình viên, hãy nói chuyện với một lập trình viên
* nếu bạn bị nghẽn GPU, hãy mở [GPU Profiler](L358) hoặc thậm chí [Frame Debugger](L359), và thử tìm xem liệu có đang kết xuất quá nhiều thứ sai thời điểm hoặc sai chỗ hay không, hay là cơ chế culling / batching / instancing đang bị hỏng ở đâu đó

![GPU Profiler trong Unity; chú ý hai thông số chính: draw calls và mili-giây](IMG312)

### Cách profile một level trong Unreal

* trong Unreal, vào Project Settings → General Settings → Framerate và **tắt Smooth Framerate**, tính năng này sẽ làm tròn tốc độ khung hình về các nấc nhất định và khiến bạn hiểu sai kết quả
* trong lúc chơi thử, mở console và gõ **`stat unitgraph`** để hiển thị thời gian xử lý cơ bản của CPU và GPU
* nếu bạn bị nghẽn CPU, có thể bạn sẽ cần dùng [Unreal Insights](L360), biết đâu bạn đang có quá nhiều actor hoặc một vài lệnh gọi Blueprint của bạn quá đắt
* nếu bạn bị nghẽn GPU, mở console và gõ **`stat scenerendering`** rồi xem draw call và tốc độ khung hình của bạn đang bị tiêu tốn vào đâu
* xem [các tài liệu tối ưu hóa Unreal bên dưới](#unreal-optimization)

(TODO: ảnh Unreal)

## Tối ưu hóa đồ họa

### Draw calls

Trừ khi có rất nhiều hệ thống gameplay hoặc scripting phức tạp đang chạy, đa số các level game thường bị *nghẽn GPU*: có quá nhiều việc đổ dồn lên card đồ họa.

Khi đo hiệu năng GPU, thông số chính cần để mắt tới là **draw call**, tức một lệnh kết xuất gửi tới GPU. Nhiều draw call hơn thường là tệ hơn. Bạn muốn con số này càng nhỏ càng tốt.

| **Phân khúc thiết bị**                       | **Ngân sách draw call ước tính** |
| -------------------------------------------- | -------------------------------- |
| Điện thoại đời cũ, VR di động (Oculus Quest) | 50-100                           |
| Điện thoại hiện đại                          | 100-400                          |
| Máy tính cấu hình thấp, VR trên máy tính     | 500-1000                         |
| PS4 / XB1 / Switch                           | \~1000                           |
| Máy tính cấu hình tầm trung                  | \~2000                           |
| PS5 / Xbox Series X                          | \~3000                           |
| Máy tính chơi game cấu hình cao              | \~5000                           |
| *Bạn cần tối ưu hóa ngay lập tức*            | \~10000+                         |

Để giảm draw call, các engine triển khai một dạng nào đó của (a) *batching* hoặc (b) *instancing*.

**Batching** là khi CPU gộp nhiều draw call thành một draw call duy nhất.

Hãy tưởng tượng một level có 10 cái cây khác nhau; chúng ta có thể gộp tất cả chúng thành một cái cây khổng lồ duy nhất, rồi gửi tới GPU như một draw call. Phương pháp này thường đòi hỏi một chút tính toán trước và cách dựng cẩn thận, nhưng nó hoạt động được với nhiều mesh và đối tượng khác nhau.

     *xem Unity:* [*Static Batching*](L361)*, Unreal:* [*Hierarchical Level Of Detail*](L362)*, Godot:* [*Batching*](L363)

**Instancing** là khi GPU lặp lại cùng một draw call nhiều lần.

Hãy tưởng tượng một level có 10 cái cây giống hệt nhau; chúng ta có thể bảo GPU lặp lại đúng công việc kết xuất đó cho từng cái cây. Phương pháp này đòi hỏi rất ít công sức level design hay chuẩn bị trước, nhưng nó chỉ áp dụng được cho những bản sao y hệt của cùng một mesh. Cực kỳ tuyệt vời cho quy trình làm việc [dạng module](L128), vốn sử dụng rất nhiều bản sao của cùng các mảnh trong bộ module (modular kit).

     *xem Unity:* [*GPU Instancing*](L364)*, Unreal:* [*Hierarchical Instance Static Mesh*](L365)

{% hint style="info" %}
Trong phát triển game, "instance" còn có nghĩa là "bản sao" hoặc "bản nhân bản" của bất kỳ đối tượng hay dữ liệu game nào. Đừng nhầm lẫn cách dùng chung này của từ instance với *GPU instancing*.
{% endhint %}

#### CÁCH TỐI ƯU HÓA DRAW CALL

ánh sáng, tắt đổ bóng... tại sao đổ bóng lại đắt đỏ đến vậy / tốn thêm draw call

Gộp (batching) các vật liệu dùng chung: **texture atlas** là một texture tổng hợp cỡ lớn được ghép từ nhiều texture nhỏ hơn, thường xếp theo dạng lưới vuông. Rất giống với một spritesheet 2D gồm nhiều mảnh, việc "đóng gói" nhiều texture vào một texture lớn duy nhất là một cách [tối ưu hóa](L243) hữu ích để giảm draw call và sử dụng bộ nhớ hiệu quả. Nhược điểm là các tài nguyên tạo ra sẽ kém linh hoạt hơn khi sử dụng (UV chỉ tương ứng với một vùng nhỏ, không thể lát lặp texture dễ dàng) hoặc thậm chí có thể làm giảm hiệu năng nếu việc tối ưu thủ công này

distance culling (loại bỏ theo khoảng cách), frustum culling (loại bỏ ngoài khung hình), LOD... nhưng nếu bạn có quá nhiều đối tượng thì chi phí phụ trội của LOD lại không đáng (Naughty Dog)

occlusion culling (loại bỏ vật bị che khuất)

vis portal, loại bỏ (culling) thủ công

tối ưu hóa shader:

* các shader đục (opaque) hầu như luôn tốt hơn độ trong suốt alpha... dựng mô hình chi tiết cho một hình dáng phức tạp vẫn tốt hơn dùng độ trong suốt dạng alpha mask, đằng nào thì lượng đa giác tăng thêm cũng không đáng kể đối với draw call hay batching
* alpha test là gì + trên hầu hết phần cứng, alpha test nhanh hơn nhiều so với alpha blend... làm mịn các cạnh răng cưa bằng alpha to coverage
* trên một số thiết bị di động, alpha blend lại nhanh hơn alpha test
* đối với cây cỏ, hãy bo sát hình khối (geo) theo phần alpha đục + gộp nhiều mesh + giảm thiểu độ chồng lấn + dùng phần lõi đục + tránh dùng cấu trúc dữ liệu đối tượng chung chung (đừng đặt tay từng cụm cỏ một)

spawn ít AI lại

### Tốc độ tô điểm ảnh (Fill rate)

TODO: hạt (particles) và độ trong suốt (transparency)

### Ánh sáng

**Forward rendering** nghĩa là card đồ họa (GPU) xử lý từng đối tượng một cách *trực tiếp* (straight*forward*), kết xuất và chiếu sáng riêng rẽ từng đối tượng 3D. Với cách này bạn thường nên tránh để các nguồn sáng chồng lấn lên nhau, và dùng càng ít nguồn sáng càng tốt.

**Deferred renderer** trì hoãn việc tính toán ánh sáng cho đến sau khi đã gom toàn bộ đối tượng lại với nhau, rồi mới chiếu sáng tất cả các điểm ảnh nhìn thấy cùng một lúc. Với cách này bạn có thể dùng nhiều nguồn sáng và vùng sáng chồng lấn, nhưng các đối tượng trong suốt có thể trông không đẹp.

{% hint style="info" %}
*Các engine thường sử dụng cả hai kỹ thuật cùng lúc, hoặc pha trộn các phần khác nhau của chúng.*
{% endhint %}

(hình ảnh: forward vs deferred)

![góc nhìn nhà phát triển của các light probe cầu điều hòa (SH) cho "New York City" trong Overwatch 2, ảnh của Bruce Wilkie (qua PlayOverwatch.com)](IMG313)

## Để ôn lại\...

Tối ưu hóa game là một quá trình phức tạp liên quan đến mọi bộ phận và nhà phát triển. Nó vượt xa phạm vi của cuốn sách này. Dù vậy, chúng tôi vẫn cố gắng mang đến một cái nhìn cơ bản về việc tối ưu hóa các level 3D trong những engine phổ biến như Unity và Unreal:

1. xem các **thông số hiệu năng / profiler** để biết chỗ nào đang chậm, *ĐỪNG CHỈ ĐOÁN MÒ*
2. nếu bị ***nghẽn CPU***, có thể đang có quá nhiều đối tượng hoặc NPC hoạt động, hoặc phần scripting của level đang chạy lỗi, hoặc đơn giản là level quá lớn
   * giảm số lượng đối tượng hoặc NPC đang hoạt động; **thiết kế lại các encounter**
   * **gỡ lỗi (debug) phần scripting của level;** nhờ người khác giúp đỡ
   * đây cũng có thể là vấn đề chung của code game, và chẳng liên quan gì đến bạn cả
3. nếu bị ***nghẽn GPU***, có thể có quá nhiều nguồn sáng hoặc vật thể mỹ thuật môi trường (environment art), hoặc vật liệu / shader quá phức tạp, hoặc đơn giản là level quá lớn
   * **giảm bớt đèn**, dùng các chế độ chiếu sáng đơn giản hơn, tắt đổ bóng
   * gộp nhiều đối tượng dùng chung vật liệu bằng **batching**
   * gộp nhiều đối tượng dùng chung vật liệu và mesh bằng **GPU instancing**
   * cân nhắc sử dụng một dạng hệ thống **occlusion culling** / kiểm soát tầm nhìn
   * **đơn giản hóa vật liệu**, dùng ít texture sampler và lệnh kết xuất hơn
   * đây cũng có thể là vấn đề chung của code game, và chẳng liên quan gì đến bạn cả

### Đọc thêm: Tối ưu hóa Unity

### Đọc thêm: Tối ưu hóa Unreal

* ["Optimizing and Profiling Games with Unreal Engine 4"](L366) (2016) của Vincent Loignon là một bài viết khá cũ nhưng vẫn là tài liệu nhập môn hữu ích về quy trình tối ưu hóa tổng quát.
* ["UE4 - Overview of Static Mesh Optimization Options"](L365) (2017) của Bob Cober cũng hơi cũ nhưng đặc biệt hữu ích cho các họa sĩ mỹ thuật môi trường và level designer.
* ["Unreal Art Optimization: Measuring Performance"](L367) là một phần của cuốn sách đang hoàn thiện về tech artist dành riêng cho các nhà phát triển Unreal.
* ["UE4 Graphics Profiling: Measuring Performance" (YouTube)](L368) của Tech Art Aid có lẽ là video hướng dẫn nhập môn hữu ích nhất về profiling trong Unreal.
* [GDC 2019: "Porting Your Title to Oculus Quest" (YouTube)](L369) của Alex Silkin nghe có vẻ như một bài thuyết trình về phát triển VR, nhưng thực ra giống một bài nói về tối ưu hóa hiệu năng Unreal hơn. Silkin bàn về những quy trình làm việc và nút thắt cổ chai cụ thể có thể áp dụng cho bất kỳ game Unreal nào.

{% embed url="<https://kotaku.com/horizon-zero-dawn-uses-all-sorts-of-clever-tricks-to-lo-1794385026>" %}

{% embed url="<https://bartwronski.com/2020/12/27/why-are-video-games-graphics-still-a-challenge-productionizing-rendering-algorithms/>" %}

{% embed url="<https://www.artstation.com/artwork/b5gQmr>" %}
