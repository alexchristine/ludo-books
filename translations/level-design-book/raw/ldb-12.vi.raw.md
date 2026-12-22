=== FILE ldb-12 ===
<<<PAGE process/combat/balance.md (tiếp)>>>
## Cân bằng map

Việc cân bằng các phần khác nhau của một level (màn chơi) đòi hỏi phải so sánh **tính hữu dụng** của khu vực đó, **cái giá phải trả** để tiếp cận nó, và **thông tin** mà người chơi có sẵn.

* **Tính hữu dụng:** Khu vực này có ích hay thú vị không? Tại sao người chơi lại muốn đến đây hoặc ở lại đây?
* **Cái giá phải trả:** Khu vực này có dễ tiếp cận hoặc dễ trụ lại không? Người chơi có cần nhiều thời gian / tài nguyên để làm vậy không? Nếu người chơi ở đây, liệu một nơi khác có bị bỏ ngỏ và dễ bị tổn thương không?
* **Thông tin:** Người chơi có biết khu vực này tồn tại không? Người chơi phải theo dõi hoặc ghi nhớ bao nhiêu thông tin để tận dụng được khu vực này? Có cái giá ẩn nào không? *Hiểu lầm chuyện gì đang xảy ra có vui không?*

Mục tiêu của chúng tôi trong level design *không phải* là tối đa hóa tính hữu dụng. Một khu vực map "hoàn hảo" lúc nào cũng hữu ích *(tính hữu dụng cao)*, dễ tiếp cận *(cái giá thấp)* và nằm ở vị trí quá rõ ràng *(thông tin hiển hiện)* thực ra lại chẳng đáng mong muốn chút nào trong level design, bởi vì mọi người chơi "lý trí" chắc chắn sẽ lao vào dùng nó và phụ thuộc vào nó như một chiến thuật thống trị. Xây phần còn lại của map để làm gì nếu người chơi chẳng thèm đụng tới?

Lý tưởng nhất là mọi phần của map đều nên có một công dụng cụ thể phụ thuộc vào trạng thái của ván đấu, kèm theo những điểm yếu theo tình huống để ngăn người chơi ở lì quá lâu, đồng thời được lọc qua lượng thông tin có giới hạn nhằm để người chơi mắc những sai lầm đầy giải trí.

### Lãnh thổ / kiểm soát map

**Lãnh thổ** của người chơi là khu vực trong level mà họ có thể theo dõi, phòng thủ và nhìn chung là hưởng lợi từ đó. Lưu ý rằng người chơi không nhất thiết phải trực tiếp có mặt bên trong khu vực đó mới phòng thủ hay hưởng lợi từ nó được. Khái niệm lãnh thổ mang tính trừu tượng hơn thế; nó thiên về việc ai kiểm soát lối vào khu vực đó, và ai có thể di chuyển vào đó một cách thoải mái.

Ví dụ, một 

Mọi trò chơi có người chơi và không gian đều có thể hình thành một cách hiểu mang tính lý thuyết và "meta" do người chơi tự đúc kết về lãnh thổ. Khi bạn chơi board game Monopoly và thâu tóm được nhiều bất động sản liền kề nhau, khu vực đó có thể được coi là lãnh thổ của bạn. Khi bạn chơi bóng rổ và có đủ cầu thủ phòng ngự gần bảng rổ, khu vực đó (khu vực hình thang / "vùng sơn") lúc này nằm dưới quyền kiểm soát của bạn.

Các chế độ chơi theo đội có đông người chơi thường thể chế hóa lãnh thổ bằng các điểm kiểm soát (CP) kiểu chiếm đồi (king of the hill - KOTH), xe đẩy hàng (payload cart), hoặc vòng bo battle royale.

**Kiểm soát map** là tỷ lệ lãnh thổ của người chơi so với lãnh thổ của đối thủ. Nếu bạn có nhiều lãnh thổ hơn hẳn và chiếm giữ nhiều vị trí then chốt hơn trên map, bạn có quyền kiểm soát map lớn hơn.

![sơ đồ kiểm soát map với lãnh thổ "P" (người chơi) ở bên trái và "E" (kẻ địch) ở bên phải -- trích từ "Bài toán cánh cửa trong thiết kế chiến đấu" của Andrew Yoder ](IMG100)

### Điểm thắt (Chokepoint)

Các vùng lãnh thổ thường được ngăn cách bởi các **điểm thắt (chokepoint)** — những khu vực hoặc lối đi nhỏ hơn có thể phòng thủ được để chặn không cho kẻ địch tiến vào lãnh thổ.

Trong các map nhiều người chơi PvP, hãy phân bổ 3-4 điểm thắt khắp map, mỗi làn đường một điểm thắt. Không bao giờ được để một người có thể bao quát toàn bộ các điểm thắt chỉ từ một vị trí duy nhất.

Ví dụ, trong map de\_cache của Counter-Strike, làn trên (A) có hai điểm thắt nhỏ, làn giữa (mid) có một điểm thắt lớn, và làn dưới (B) có một điểm thắt lớn. Nhiệm vụ của đội Counter-Terrorist (CT) là bảo vệ các khu đặt bom màu cam, cả hai đều khởi đầu nằm gọn trong lãnh thổ của họ (phía bên trái chiến tuyến). Phe CT có lối xoay vòng an toàn từ mid sang A, nhưng phe T có thể tấn công A từ hai điểm thắt. Khu B gần cả CT lẫn T hơn, nhưng việc xoay vòng từ B sang nơi khác lại tốn nhiều thời gian hơn.

|               | Phe T đi A              | Phe T đi Mid      | Phe T đi B                   |
| ------------- | ----------------------- | ----------------- | ---------------------------- |
| Phe CT đi A   | Giao tranh              | Phe T kiểm soát B | Phe CT phải xoay vòng        |
| Phe CT đi Mid | Phe CT có thể bọc lót A | Giao tranh        | Phe CT có thể đánh úp sườn B |
| Phe CT đi B   | Phe CT phải xoay vòng   | Phe T kiểm soát A | Giao tranh                   |

![phân tích chiến tuyến và điểm thắt trên de\_cache của Sal Garozzo và Shawn Snelling cho Counter-Strike: Global Offensive, trích từ GDC 2015: Community Level Design for Competitive CS:GO](IMG101)

#### Lãnh thổ trong PvE

    *Để biết thêm về thiết kế với NPC và AI, hãy xem* [*Thiết kế encounter (trận chạm trán)*](L7)*.*

Đối với các chế độ chơi đơn / PvE, lãnh thổ là 

#### Kiểm soát map trong PvP

Đối với các map nhiều người chơi đối kháng (PvP), duy trì kiểm soát map là việc bảo vệ các vị trí then chốt và "từ chối" không cho đối thủ tiếp cận tài nguyên hoặc các khu vực quan trọng -- hay ngược lại, "đẩy" sâu vào lãnh thổ địch để giành thêm quyền kiểm soát map cho bạn hoặc đội của bạn. Theo cách này, lãnh thổ trong thiết kế nhiều người chơi rất linh hoạt và biến đổi liên tục.

Trong các chế độ nhiều người chơi như đấu tay đôi (duel), tử chiến (deathmatch), hay hỗn chiến tự do (free-for-all), lãnh thổ và kiểm soát map hiếm khi được hệ thống game thể chế hóa. Thay vào đó, lãnh thổ là cách hiểu do người chơi tự hình thành về dòng chảy (flow) di chuyển của mọi người quanh map.

(video của rapha)

Để giúp điều phối một nhóm nhiều hơn vài người chơi, các game bắn súng nhiều người chơi theo đội có những chế độ chơi thể chế hóa lãnh thổ dưới dạng điểm kiểm soát, xe đẩy di chuyển, hoặc vòng bo battle royale.

Với các game chiến đấu, việc hình dung các tầm nhìn (sightline) theo góc độ lãnh thổ cần phòng thủ cũng rất hiệu quả. Những vị trí nào có thể dễ dàng phòng thủ nhờ tầm nhìn rộng, còn những khu vực nào khiến người chơi sơ hở trước một đòn đánh úp? (bài nói chuyện về CS:GO của FMPONE)

Các hành lang bắn tỉa mang lại tầm nhìn rất xa để tấn công hoặc áp chế tầm xa, trong khi các khu vực cận chiến lại có tầm nhìn nông. Hầu hết các game chiến đấu nhiều người chơi đều cố gắng cân bằng map bằng cách pha trộn giữa tầm nhìn ngắn và dài, và vật che chắn (cover) là một cách dễ dàng để tinh chỉnh hiệu quả của một tầm nhìn cụ thể.

Một số nguyên tắc chung để đánh giá độ hiệu quả của một vị trí chiến thuật:

* Kẻ địch có thể lẻn vào tập kích họ không? Liệu tất cả các tầm nhìn khả dĩ của kẻ địch có nằm gọn trong góc nhìn của một người phòng thủ duy nhất không?
* Các vật che chắn được đặt cách xa nhau hay gần nhau?
* Người phòng thủ có lợi thế về độ cao không?

Một vị trí dễ phòng thủ, có giá trị chiến thuật cao và không có điểm yếu rõ rệt nào chính là một “điểm cắm trại” (camping spot). Vào thập niên 1990, game thủ FPS nhiều người chơi than phiền rất nhiều về bọn camper; ngày nay, chế độ free for all của Call of Duty: Modern Warfare về cơ bản là trò chơi di chuyển qua lại giữa các điểm cắm trại. Không có quy tắc cứng nhắc phổ quát nào về thiết kế vật che chắn, vì mỗi game sẽ có những loại vũ khí và phong cách chiến đấu khác nhau.

Tuy nhiên, cuốn sách này muốn đề xuất một quy tắc cứng nhắc phổ quát về thiết kế vật che chắn: tránh xa các “thùng che chắn” (cover box). Thùng che chắn là bất kỳ vật thể hình hộp cao ngang thắt lưng nào lặp đi lặp lại, và chúng tôi khuyến khích các level designer thử nghiệm những hình dáng vật che chắn mới, hoặc hòa quyện vật che chắn một cách mượt mà nhất có thể vào kiến trúc xung quanh. Xem thêm: Thời gian thấy thùng (Time to crate - TTC)

ai kiểm soát khu vực nào, người chơi nghĩ mình có thể đi đâu

chiến đấu chơi đơn, chiến đấu nhiều người chơi

đôi khi được thể chế hóa bằng "căn cứ" và "điểm chiếm đóng", nhưng lãnh thổ luôn tồn tại trong bất kỳ trò chơi nào có xung đột

đôi khi xung đột là "con người đấu với thế giới"... game mô phỏng đi bộ (walking sim) có tường, những bức tường không thuộc lãnh thổ của người chơi, v.v.

lưu đồ / đồ thị / sơ đồ giá trị


<<<PAGE process/combat/balance.md (tiếp)>>>
## Đối xứng

Trong level design nhiều người chơi PvP, cách trực diện nhất để cân bằng một map là sử dụng **tính đối xứng**, sao chép một bố cục (layout) / căn cứ / lãnh thổ giống hệt nhau cho mỗi đội.

### Đối xứng hai bên

Lấy một nửa của map, nhân bản nó lên, rồi lật bản sao đó hoặc xoay 180 độ. Khâu liền các đường nối và kết nối các ranh giới chung dọc theo trục đối xứng ở giữa. Đây là kiểu đối xứng phổ biến nhất được dùng trong level design.

Tạo cảm giác "nhân tạo", đòi hỏi công đoạn mỹ thuật kỹ lưỡng và có chiều sâu để phân biệt hai khu vực

ví dụ: 2fort, iceworld, các map MOBA

### Đối xứng tỏa tròn

Lấy một phần của map, nhân bản nó lên, rồi di chuyển và xoay nó. Nếu muốn, lặp lại nhiều hơn một lần. Đây là kiểu đối xứng hiếm gặp hơn nhiều, bởi thế mạnh của nó là phục vụ cho nhiều hơn hai đội, trong khi hầu hết các game nhiều người chơi chỉ có hai đội đối đầu nhau.

ví dụ: ???

### Cân bằng bất đối xứng

"Thực tế" hơn

Cực kỳ khó để làm cho chuẩn và rất tốn thời gian, và đây chính là lý do level design của CS:GO khó kinh khủng


<<<PAGE process/combat/balance.md (tiếp)>>>
## Cách cân bằng một level

Cân bằng một level đòi hỏi rất nhiều lần qua lại giữa việc chỉnh sửa level và chơi thử (playtest) nó, lặp đi lặp lại không ngừng. Quá trình này được gọi là *lặp lại cải tiến (iteration).*

1. Lên [**bố cục**](L3) cho level, chú ý đến [dòng chảy](L10).
2. Dựng [**blockout (khối thô)**](L4) cho level, chú ý đến [kích thước chuẩn (metrics)](L25).
3. [**Chơi thử**](L5) nhiều phiên với những nhóm người chơi khác nhau.
4. **Thu thập phản hồi** và kết hợp với các quan sát cá nhân.
5. Chỉnh sửa lặp lại thêm một lượt trên bản **blockout**.
6. **Chơi thử** lại lần nữa.
7. Lặp lại các bước 4-6.


<<<PAGE process/combat/balance.md (tiếp)>>>
## Tinh chỉnh

**Tinh chỉnh (Tuning)** là quá trình điều chỉnh các góc độ, kích thước và khoảng cách cho đến khi level mang lại cảm giác cân bằng.

Nếu một thứ gì đó không hiệu quả mà bạn chưa biết phải xử lý nó ra sao, hãy ưu tiên làm cho nó mạnh hơn. Nếu bạn làm nó yếu đi, người chơi đơn giản sẽ ít dùng nó hơn, và bạn sẽ chẳng thu được dữ liệu hay phản hồi nào về nó cả.

Ở lần chỉnh đầu tiên, hãy tăng gấp đôi hoặc giảm đi một nửa giá trị đó. Những thay đổi nhỏ nhặt sẽ không thể cảm nhận được đâu.

### Thời gian hạ gục (Time to kill - TTK)

### Thời gian di chuyển và dòng chảy

#### Nhảy kỹ thuật (Trick jump)

Các cú *nhảy kỹ thuật (trick jump)* và dòng chảy phi truyền thống có thể mở ra một tuyến đường khó khăn và tốn thời gian để người chơi đánh úp sườn đối thủ. Khi thiết kế những tuyến đường tùy chọn này, hãy cân bằng giữa rủi ro thất bại và phần thưởng nhận được.

Ví dụ, trong cú nhảy kỹ thuật được minh họa dưới đây trên map de\_cache của Counter-Strike: Global Offensive, một người chơi phe CT phải (1) chạy trên mái hiên nhà để xe, (2) nhảy kết hợp điều khiển giữa không trung vòng qua một góc tường để đáp lên cục nóng máy lạnh, rồi (3) nhảy lên hộp nối dây và leo lên mái nhà để lẻn ra sau lưng đối thủ.

Đồng tác giả thiết kế Sal Garozzo lưu ý rằng cú nhảy kỹ thuật này tuy hữu ích nhưng lại tốn thời gian và đầy rủi ro. Nếu bạn mất quá nhiều thời gian để thực hiện cú nhảy kỹ thuật, bạn sẽ đẩy đội mình vào thế bất lợi, hơn nữa đối thủ sẽ liên tục nghe thấy tiếng bạn nhảy lên các bề mặt kim loại ồn ào này. Nhảy kỹ thuật phát huy tốt nhất khi chúng không mang tính bắt buộc -- ngoài ra, một đồng đội cũng có thể đẩy (boost) bạn lên mái nhà.

![cú nhảy kỹ thuật của phe CT trên de\_cache trong Counter-Strike: Global Offensive, trích từ GDC 2015: Community Level Design for Competitive CS:GO](IMG102)

### Tầm nhìn và vật che chắn

    *Để biết thêm về cách quản lý góc nhìn của người chơi, hãy xem* [*Kích thước chuẩn*](L25) *và* [*Bố cục hình ảnh*](L26)*.*

**Tầm nhìn** là một đường thẳng tưởng tượng không bị gián đoạn nối từ vị trí camera của người chơi đến một phần quan trọng của level nằm trong **góc nhìn (field of view)** của họ.

Một khung cảnh rộng lớn, rối rắm với quá nhiều tầm nhìn sâu sẽ khiến người chơi bị choáng ngợp không biết đâu mới là thứ quan trọng, trong khi chỉ cung cấp vài tầm nhìn nông lại khiến người chơi mù tịt thông tin và không thể lên kế hoạch di chuyển.

Đối với gameplay PvE, hãy ưu tiên cho hơi thừa vật che chắn. Nhìn chung, bạn muốn mang đến nhiều lựa chọn và tuyến đường hơn để người chơi đánh bại kẻ địch. Nếu chỉ có duy nhất một con đường rõ ràng có vật che chắn, thì gameplay sẽ trở nên máy móc và kém sáng tạo hơn.

Đối với gameplay PvP, hãy ưu tiên cho hơi ít vật che chắn. Chế độ chơi nhiều khả năng đã hỗ trợ sẵn các cách để người chơi tự tạo vật che chắn cho mình (Counter-Strike: Global Offensive có lựu đạn khói và lựu đạn choáng, Overwatch có các nhân vật chống chịu và cơ chế khiên chắn) và quá nhiều vật che chắn sẽ khiến việc theo dõi những gì đang diễn ra trở nên quá khó khăn.

![phân tích tầm nhìn trên de\_cache của Sal Garozzo và Shawn Snelling trong Counter-Strike: Global Offensive, trích từ GDC 2015: Community Level Design for Competitive CS:GO ](IMG103)

Thiết kế tầm nhìn tốt bao gồm:

* Cân bằng tốc độ thông tin thị giác mà người chơi phải xử lý và theo dõi
* Đa dạng hóa số lượng và độ dài của các tầm nhìn; những khu vực khác nhau nên mang lại mức độ quan sát khác nhau
* Cung cấp nhiều tầm nhìn hướng tới cùng một **cột mốc (landmark)** từ các điểm quan sát khác nhau

(sơ đồ các góc tường)

Khi cân bằng các tầm nhìn, hãy đặc biệt chú ý đến các góc tường. Một góc bo tròn / vát cạnh sẽ tạo ra tầm nhìn rộng hơn so với một góc sắc nhọn. Hãy tưởng tượng có ai đó đang đuổi theo bạn: rất khó để cắt đuôi tầm nhìn dọc theo một hành lang cong, trong khi một ngã ba chữ T sắc gọn với các góc khuất lại cho phép ai đó dễ dàng cắt đứt tầm nhìn và tẩu thoát.

### Vật che chắn

Khi hình khối của map tồn tại chủ yếu để cắt tầm nhìn và ẩn nấp khỏi đạn pháo, thì nó đóng vai trò là **vật che chắn**. Một số loại vật che chắn phổ biến:

* **Vật che chắn mềm (Soft cover)** che khuất tầm mắt đối với người chiến đấu, chặn tầm nhìn nhưng không chặn được đạn \
  *ví dụ: nước, tán lá, bóng tối, song sắt, tường / cửa mỏng trong các game có cơ chế bắn xuyên tường*
* **Vật che chắn cứng (Hard cover)** bảo vệ người chiến đấu khỏi đạn pháo, và thường cũng chặn luôn cả tầm nhìn.\
  *ví dụ: cửa kính chống đạn trong suốt, tường hoặc địa hình dày và đục*
* **Vật che chắn nửa người (Half cover)** là vật thể cao ngang thắt lưng giúp bảo vệ nửa dưới của nhân vật đang đứng (để lộ đầu, thân trên và vũ khí) hoặc toàn bộ nhân vật đang cúi người. Vật che chắn nửa người phụ thuộc vào độ cao; kẻ tấn công bắn từ vị trí cao hơn vẫn có thể bắn trúng ngay cả nhân vật đang cúi, trong khi kẻ tấn công từ vị trí thấp hơn có thể gặp khó khăn khi quan sát ngay cả nhân vật đang đứng.
* **Vật che chắn toàn thân (Full cover)** là vật thể cao giúp bảo vệ hoàn toàn một người đang đứng. Tuy nhiên, trong hầu hết các game bắn súng góc nhìn thứ nhất, người phòng thủ đứng sau vật che chắn toàn thân sẽ khó quan sát hoặc bắn trả nếu không bước ra khỏi chỗ nấp.

(sơ đồ vật che chắn)

Thùng che chắn tuy dễ nhận diện nhưng lại tạo cảm giác nhân tạo và thiếu tự nhiên

Hãy dùng các mặt dốc để tạo vật che chắn

#### Vật che chắn phụ thuộc vào cơ chế game

Một lần nữa, giống như mọi thứ khác trong level design, các định nghĩa của chúng tôi phụ thuộc vào cách trò chơi triển khai các cơ chế của nó.

Ví dụ, Counter-Strike có cơ chế đạn xuyên vật cản ("wallbanging") cho phép người chơi bắn xuyên qua các vật thể mỏng làm từ vật liệu yếu. Vì vậy, trong khi một bức tường tôn gợn sóng hay tấm ván gỗ có thể đóng vai trò là *vật che chắn cứng* trong hầu hết các game, thì những vật thể mỏng này lại đóng vai trò là *vật che chắn mềm* trong Counter-Strike.

Trên map de\_crown của CS:GO, đồng tác giả thiết kế Sal Garozzo lưu ý rằng điểm thắt cửa đôi này (ảnh dưới) có những ô gỗ hình chữ nhật mỏng này nhằm mục đích riêng là đưa ra cho người chơi một sự đánh đổi: họ có thể bắn xuyên qua những bức tường này để chắc chắn không có ai đang nấp bên kia phục kích mình... nhưng nếu họ thử bắn xuyên tường mà chẳng có ai ở đó, họ đã phí một ít đạn và còn tạo ra tiếng súng lớn làm lộ vị trí của bản thân. Cơ chế bắn xuyên tường biến vật che chắn thành một cơ chế đánh cược.

![các vị trí bắn xuyên tường trên de\_crown trong Counter-Strike: Global Offensive, trích từ GDC 2015: Community Level Design for Competitive CS:GO](IMG104)

### Độ cao / độ dốc

Lợi thế về độ cao (và trần nhà) cùng bán kính vụ nổ, trọng lực và lựu đạn

### Cảm giác game (Game feel)

Đối với tựa game bắn súng đồng đội nhiều người chơi Wolfenstein: Enemy Territory, người chơi than phiền rằng vũ khí của hai đội bị [mất cân bằng](L6). Họ cho rằng khẩu tiểu liên Thompson của đội này mạnh hơn khẩu MP40 của đội kia. Thực tế là trong mã nguồn của game, hai khẩu súng có chỉ số và giá trị sát thương giống hệt nhau đến từng con số. Nhưng khi các nhà thiết kế của Splash Damage phân tích số liệu người chơi, họ phát hiện ra người chơi quả thực hạ gục được nhiều mạng hơn khi dùng Thompson so với MP40 *mặc dù hoàn toàn không có sự khác biệt nào về mặt chức năng gameplay giữa hai khẩu súng.* Người chơi đã đúng về hệ quả, dù có vẻ như họ đã sai về nguyên nhân.

Những điểm khác biệt duy nhất chỉ là mô hình 3D và âm thanh. Thế nên để cân bằng hai khẩu súng, các nhà phát triển đã chỉnh âm thanh của khẩu Thompson "bớt trầm (bass)" đi. Chỉ vậy thôi.

{% embed url="<https://www.youtube.com/watch?v=RDxiuHdR_T4>" %}

Có hai bài học chính rút ra về việc chơi thử và cân bằng game ở đây:

* Người chơi thường đúng về "hệ quả" của một vấn đề thiết kế, nhưng có thể không xác định chính xác được nguyên nhân. Các đề xuất của họ thường sai, nhưng vấn đề cốt lõi thúc đẩy đề xuất đó là có thật. Dữ liệu có thể giúp xác nhận cảm nhận của người chơi, nhưng không nhất thiết chỉ ra được giải pháp thiết kế.
* Thiết kế và cân bằng game không chỉ là một môn khoa học toán học thuần kỹ thuật, mà còn là một nghệ thuật tâm lý mang tính khái niệm. Thứ tưởng chừng là vấn đề thuộc loại này thực ra có thể bắt nguồn từ một nguyên nhân hoàn toàn khác. Một cái nhìn toàn diện về trò chơi của bạn là cực kỳ quan trọng.


<<<PAGE process/combat/balance.md (tiếp)>>>
## Phản đối việc cân bằng map

Chúng tôi cân bằng map vì cho rằng sự cân bằng tốt sẽ tạo nên trải nghiệm chơi game thú vị hơn. Nhưng nếu sự mất cân bằng vẫn tạo ra những level thú vị thì sao?

Vào đầu thập niên 2000 khi văn hóa FPS nhiều người chơi xoay quanh các máy chủ chuyên dụng, 

Các map tấn công đổ bộ bãi biển kiểu D-Day vốn dĩ xoay quanh sự chênh lệch sức mạnh khủng khiếp. Nó sẽ chẳng thể thỏa mãn được mộng tưởng về bãi biển Omaha nếu bạn không chết 10 lần ngay tại khu vực spawn.

Sự ức chế phụ thuộc vào kỳ vọng và thái độ. Nếu người chơi thích cảm giác thua cuộc, thì việc khuếch đại thất bại đó sẽ mang lại niềm vui lớn hơn nữa, đúng không?

### Masocore


<<<PAGE process/combat/balance.md (tiếp)>>>
## Tiếp theo là gì?

* đọc về Dòng chảy và Encounter
* thử làm một bài tập cân bằng bố cục


<<<PAGE process/combat/balance.md (tiếp)>>>
## Đọc thêm

### Cân bằng game

* ["Thiết kế chi tiết: Thay đổi thời gian giữa các phát bắn của súng bắn tỉa từ 0.5 lên 0.7 giây cho Halo 3"](L140) của Jaime Griesemer từ GDC 2010 là một bài phân tích chuyên sâu kinh điển rất đáng đọc về cân bằng vũ khí và thiết kế nhiều người chơi của Halo.
* ["Sự dị giáo của phòng thủ khu vực"](L141) (1995) của Dave Hickey là một trong những tác phẩm báo chí thể thao vĩ đại nhất mọi thời đại, khám phá cách các luật lệ, cầu thủ và lãnh thổ vận hành (và từng vận hành) trong giải bóng rổ chuyên nghiệp Mỹ. Nhưng hãy nhớ rằng NBA đã hợp pháp hóa phòng thủ khu vực vào năm 2001 và áp dụng [luật ba giây](L142): *"không cầu thủ tấn công nào, dù có bóng hay không, được phép ở lại trong khu vực hình thang từ ba giây trở lên."*
* ["Triết lý cân bằng thẻ bài của Hearthstone"](L143) của Eric Dodds, trưởng nhóm thiết kế của Hearthstone, liệt kê nhiều yếu tố góp phần tạo nên sự cân bằng cho một tựa game thẻ bài nổi tiếng. Dù các nguyên tắc thiết kế này không liên quan trực tiếp đến level design, đây vẫn là một lăng kính hữu ích để nhìn vào triết lý cân bằng game nói chung.
* ["Cân bằng game và Yomi"](L144) của David Sirlin bàn về việc cân bằng một trò chơi thẻ bài đối kháng mang tên Yomi, và cách Sirlin tiếp cận các bậc sức mạnh (tier). Ông cũng bất đồng với một số lời khuyên cân bằng theo lối mòn trên trang này, nên nếu bạn là dân mê cân bằng game, chắc chắn hãy xem qua quan điểm của ông ấy.

### Cân bằng map

* [Matthew "Lunaran" Breit đã viết về cân bằng map](L145) liên quan đến các map đấu trường nhiều người chơi của Quake vào khoảng năm 1999, và bài viết này từng khá có tầm ảnh hưởng trong giới level designer cũng như tuyển thủ thi đấu. Ngày nay anh ấy có phần ngượng ngùng về toàn bộ chuyện đó và phủ nhận phần lớn nội dung ấy, nhưng chúng tôi thấy nhìn anh ấy bối rối cũng buồn cười, nên cứ dẫn link vào đây vậy. Kể cả khi anh ấy đã sai, thì cũng có đủ nhiều người từng tin rằng anh ấy đúng.

<<<PAGE process/layout.md>>>
# Bố cục (Layout)

Cách vẽ một mặt bằng nhìn từ trên xuống cho một level (màn chơi), với dòng chảy (flow) và kiểu bố cục (typology)
