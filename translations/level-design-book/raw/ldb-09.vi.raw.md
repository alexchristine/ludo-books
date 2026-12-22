=== FILE ldb-09 ===
<<<PAGE process/combat/encounter.md>>>
# Encounter

Chuỗi liên tục các thử thách có kết thúc mở; thường diễn ra trong chiến đấu với các NPC

## Encounter là gì?

**Encounter (trận chạm trán)** là một *chuỗi* các thử thách *mang tính hệ thống* hỗ trợ *đa dạng* các *chiến thuật* của người chơi.

* ***chuỗi (sequence):*** có thể có nhiều nhịp / đợt kẻ địch / thử thách nối tiếp nhau
* ***mang tính hệ thống (systemic):*** sử dụng lặp lại một ngôn ngữ thiết kế gồm các yếu tố game
* ***đa dạng (variety):*** lý tưởng nhất là không chỉ có một lời giải duy nhất hay một chiến lược tối ưu duy nhất
* ***chiến thuật (tactics):*** phong cách chơi / hành vi ứng biến ngắn hạn

Nhiều game tiếp cận thử thách và xung đột theo hướng phi bạo lực dưới dạng giải đố, hội thoại hoặc mini-game. Nhưng trong văn hóa level design, "encounter" thường có nghĩa là **một** **trận đánh / giao tranh chơi đơn (single player) hoặc PvE (người chơi đấu kẻ địch) trong game hành động, bắn súng hoặc RPG.**

     *(TODO) Để tìm hiểu thêm về thiết kế thử thách phi bạo lực, xem mục Puzzles.*

![sơ đồ mặt trận giao tranh cho một game bắn súng quân sự dựa trên vật che chắn (cover), trích từ bài thuyết trình "Creating Conflict: Combat Design for AAA Action Games" của Michael Barclay, Sam Howels, Pete Ellis tại GDC Europe 2016 (qua GdcVault.com)](IMG70)

## Câu chuyện chiến đấu

Encounter xoay quanh [nhịp độ (pacing)](L24). Chuyện gì xảy ra, xảy ra lúc nào, và encounter đó phản ứng với người chơi ra sao?

Bạn có thể hình dung nó như một câu chuyện, nhưng được dẫn dắt qua chiến đấu -- một **câu chuyện** **chiến đấu** có mở đầu, cao trào và kết thúc:

* ***Mở đầu, trước** trận đánh:*
  * Kẻ địch đã đang giao chiến sẵn, chưa hay biết gì, hay đang trên đường tới?
  * Người chơi có được quyền chọn thời điểm bước vào trận đánh không?
  * Người chơi đã nắm được bố cục (layout) và thành phần kẻ địch từ trước chưa?
* ***Giữa trận, trong** trận đánh:*
  * Ngắn hay dài? Có bao nhiêu đợt hay giai đoạn?
  * Có sự kiện dàn dựng sẵn nào ảnh hưởng đến trận đánh không?
  * Có lộ trình hay chiến lược cụ thể nào cần được làm nổi bật không?
* ***Kết thúc, sau** trận đánh:*
  * Làm sao người chơi biết được trận chiến đã kết thúc?
  * Có nhiều kết cục khác nhau có thể xảy ra không?

Thiết kế encounter tốt sẽ giúp người chơi hiểu chuyện gì đang diễn ra, đủ để kể một câu chuyện mạch lạc với quan hệ nhân quả rõ ràng.

{% embed url="<https://youtu.be/YX327SIoSMk>" %}

Trong đoạn video trên trích từ phim tài liệu Jackie Chan: My Stunts (1999), Jackie Chan chỉ đạo một cảnh đánh nhau cho bộ phim Rush Hour (1998). Chan nhấn mạnh phải có logic trong từng cử động của mỗi diễn viên; nhờ vậy khi hành động của cả ông và Chris Tucker tung hứng ăn ý với nhau, nó đánh dấu cao trào trong mối quan hệ cộng sự giữa hai nhân vật. Đừng giống tay Brett Ratner ngốc nghếch kia mà cứ hỏi đi hỏi lại mấy câu ngớ ngẩn về khẩu súng đạo cụ *(Ratner: "Nhưng đây có phải súng của anh không?")* vì khẩu súng không phải trọng tâm! *(Chan: "Tôi không quan tâm.")* Khẩu súng chỉ là công cụ giúp khán giả theo dõi trận đánh mà thôi.

Thiết kế encounter là việc sử dụng chuyển động, tư thế và hành động để kể chuyện. Tuy nhiên, cách kể còn quan trọng hơn bản thân câu chuyện cụ thể đó.

     *Để tìm hiểu thêm về kể chuyện / tiết tấu nói chung trong level design, xem mục* [*Nhịp độ (Pacing)*](L24)*.*

### Điểm tựa (Footholds)

Với các game bắn súng hành động chơi đơn nhấn mạnh vào vật che chắn, hãy cho người chơi cơ hội quan sát đấu trường trước khi trận đánh thực sự nổ ra. Họ cần thời gian nhìn quanh xem nên đứng đâu để bắn, dự đoán kẻ địch sẽ giao tranh từ vị trí nào, và vạch sẵn đường rút lui phòng khi thế trận xoay chiều bất lợi.

Nếu bạn không giúp người chơi hiểu được bố cục, họ sẽ chỉ đứng lì ngay khung cửa mà bắn một cách nhàm chán chứ chẳng chịu dấn thân vào trong. Thiết kế đấu trường của bạn sẽ bị bỏ phí, và người chơi sẽ đổ lỗi cho game vì đưa ra quá ít thông tin cũng như động lực để tận dụng đấu trường.

Làm thế nào để lôi kéo người chơi tiến vào đấu trường, nắm bắt bố cục, rồi mới giao chiến với kẻ địch? [Andrew Yoder gọi đây là "vấn đề khung cửa của thiết kế chiến đấu."](L111)

Có một vài cách để trao cho người chơi cơ hội tìm kiếm điểm tựa của mình:

#### CÁCH 1: Người chơi phục kích kẻ địch

**Mở đầu encounter với kẻ địch chưa hay biết sự hiện diện của người chơi,** đứng lộ thiên trong tầm mắt tính từ lối vào đấu trường. Điều này cho người chơi chút thời gian lên kế hoạch, và tấn công khi họ đã sẵn sàng.

Dù ban đầu nhiều khả năng người chơi sẽ hạ gục đám kẻ địch lộ thiên mất cảnh giác này rất dễ dàng, bạn chỉ cần giấu hoặc spawn thêm kẻ địch sau góc khuất, rồi tung quân tiếp viện đó ra khi trận đánh bắt đầu.

Kiểu này rất phổ biến trong game thế giới mở, hay bất kỳ vùng đất rộng lớn nào rải rác các tiền đồn của địch. Nó hợp với tinh thần thẩm mỹ của thể loại này nhằm đề cao sự tự do di chuyển.

#### CÁCH 2: Kẻ địch phục kích người chơi

**Mở đầu encounter mà không có kẻ địch nào,** để người chơi thong thả đi sâu vào giữa đấu trường. Một khi họ bước qua một ranh giới giữa sân nào đó, hãy trigger cho kẻ địch xuất hiện và bắt đầu trận đánh. Bạn cũng có thể đặt thêm vài vật phẩm và tài nguyên ở chính giữa làm "mồi nhử."

Người chơi giàu kinh nghiệm nhiều khả năng sẽ nhận ra ngay đây là một cái bẫy rõ mồn một, và sẽ đặc biệt cảnh giác nếu căn phòng trống đó có cấu trúc y hệt một đấu trường, hoặc nếu mồi nhử được bày sẵn miễn phí mà chẳng thấy cái giá hay mối nguy hiểm nào.

Lưu ý rằng yếu tố bất ngờ sẽ nhanh chóng mất đi sức hút sau lần thử đầu tiên của người chơi. Tránh làm các pha phục kích của kẻ địch quá khó, bởi vì việc chết đi chết lại và gameplay thử-và-sai, cộng thêm việc người chơi thiếu quyền kiểm soát trước màn phục kích, rất dễ gây ức chế hoặc tạo cảm giác bất công.

Kiểu này rất phổ biến trong các game bắn súng cổ điển và game kinh dị. Người chơi dễ dàng chấp nhận sự sắp đặt gượng ép hơn khi nó phục vụ cho mục đích hù dọa họ.

#### CÁCH 3: Điểm ngắm cảnh kèm lối vào một chiều

**Mở đầu encounter với kẻ địch chưa hay biết nhưng không thể tấn công được,** **có thể quan sát từ một điểm ngắm cảnh (vista)** (vị trí cao có tầm nhìn bao quát) nhưng bị ngăn cách bởi một khung cửa kính không thể phá vỡ hoặc khoảng cách quá xa ngoài tầm đánh. Người chơi có thể thu thập thông tin, lập kế hoạch và bắt đầu trận đánh bất cứ lúc nào họ muốn.

Tùy chọn thêm là ép người chơi tiến vào đấu trường qua một lối vào một chiều, bằng một cú nhảy xuống thấp hoặc một cánh cửa khóa khí đóng sập lại sau lưng họ. Theo cách này, cơ hội đánh úp kẻ địch hay chơi lách luật (cheese) trận đánh sẽ bị hạn chế tối đa. Một khi người chơi đã nhảy xuống đấu trường, họ buộc phải dấn thân. Đây là thứ gần nhất với một "trận đánh sòng phẳng."

Nếu người chơi thử (playtester) không chịu tận dụng điểm ngắm cảnh, hãy thử: (a) đặt tài nguyên ngay tại điểm ngắm cảnh, (b) làm dòng chảy (flow) dẫn tới điểm ngắm cảnh mượt mà hơn, (c) cản trở dòng chảy tới lối vào đấu trường và lúc đầu che giấu bớt lối vào đó (ví dụ bằng kiểu bố cục (typology) vòng chữ U), hoặc (d) kết hợp tất cả các cách trên.

Kiểu này rất phổ biến trong các trận đấu trùm (boss fight) hay bất kỳ encounter dàn dựng công phu cao trào nào. Việc buộc người chơi phải dừng chân tại một điểm ngắm cảnh được thiết kế có chủ đích là một cử chỉ thiết kế mạnh mẽ nhằm cảnh báo họ: đừng hành động thiếu suy nghĩ, hãy chuẩn bị sẵn sàng đi.

## Bảng chủng loại kẻ địch (Enemy palette)

     *Để tìm hiểu thêm về cách sử dụng các loại kẻ địch khác nhau, xem mục* [*Thiết kế kẻ địch (Enemy design)*](L103)*.*

**Bảng chủng loại kẻ địch (enemy palette)** là tập hợp cụ thể các loại kẻ địch được chọn cho một encounter.

**Phần lớn thời gian, chỉ nên dùng vài loại kẻ địch cùng một lúc.** Dùng quá nhiều loại kẻ địch giống như làm một bộ phim nhồi nhét quá nhiều nhân vật, hay nấu một món ăn cho quá nhiều hương vị khác nhau. Nó sẽ thiếu trọng tâm và chẳng ai hiểu nổi chuyện gì đang xảy ra. Đơn giản hơn thường sẽ tốt hơn.

Đúng là những trận đánh lớn, hỗn loạn và lộn xộn đôi khi cũng hữu ích và hào hứng thật. Tuy nhiên, hãy nhớ rằng bất kỳ người chơi có kinh nghiệm nào cũng sẽ bắt đầu tự phân loại mớ hỗn độn đó -- giải quyết tách biệt từng loại kẻ địch một, từng mảng nhỏ của trận chiến, trong khi phớt lờ phần còn lại của encounter.

<table><thead><tr><th width="186">Số loại kẻ địch</th><th width="165">Chức năng</th><th>Tác động lên người chơi</th></tr></thead><tbody><tr><td>1</td><td>Hướng dẫn, nghỉ ngơi</td><td>Ban đầu, tập trung làm quen tách biệt với một loại cụ thể. Về sau, nó trở nên đơn giản / dễ chịu, như một quãng nghỉ.</td></tr><tr><td>2</td><td>"Tiêu chuẩn"</td><td>2 loại kẻ địch phối hợp với nhau theo cách thú vị, tạo thành một mối quan hệ.</td></tr><tr><td>3</td><td>Phức tạp</td><td>Xử lý 3 mối quan hệ cùng lúc vốn đã khó rồi. Trong video game cũng thế.</td></tr><tr><td>4</td><td>Hỗn chiến</td><td>Để giữ trận đấu dễ đọc, hãy cho hai phe đánh lẫn nhau theo kiểu 2v2.</td></tr><tr><td>5+</td><td>Tàn sát</td><td>Loạn đả hỗn loạn. Ban đầu khá phấn khích, nhưng rốt cuộc người chơi kiểu gì cũng chỉ tập trung vào một nhóm nhỏ.</td></tr></tbody></table>

![Tất cả các loại quái vật trong Doom 2. Thử tưởng tượng phải đánh tất cả lũ này cùng lúc xem: hào hứng và buồn cười được cỡ 1 giây.](IMG69)

## Chân dung người chơi (Player personas)

     *Để tìm hiểu thêm về cách phân loại và nghiên cứu người chơi, xem mục* [*Chân dung người chơi (Player personas)*](L112)*.*

**Chân dung người chơi (player persona)** là hành vi, động lực và phong cách chơi tổng thể lâu dài của một người chơi. Nó giống như tính cách của người chơi, nhân vật "tủ" ("main"), lối lên đồ ("build"), hay vũ khí yêu thích của họ. Nó thường không thay đổi. Một vài ví dụ:

* *game đi cảnh (platformer)* có thể có kiểu người chạy bứt tốc, nhảy nhót, lượn bay, bơi lội
* *game bắn súng* có tay bắn tỉa, người chơi shotgun, kiểu "sấy bừa cầu may" ("spray and pray"), dân núp lùm (camper)
* *game thế giới mở* có thể có người thích khám phá, chiến đấu, lái xe, sưu tầm
* *game chiến thuật* có người đánh phủ đầu (rusher), cố thủ (turtler), bành trướng (expansionist)
* mọi game đều có người thích hoàn thành 100% (completionist), speedrunner, người săn cốt truyện (lore hunter), streamer, lính mới (newb), v.v.

(TODO: hình ảnh)

Tuy nhiên, bằng những gợi ý thúc đẩy đủ mạnh, bạn có thể thay đổi hành vi người chơi trong ngắn hạn, và lý tưởng nhất là điều đó tác động ngược lại chân dung lâu dài của họ. Một vài ví dụ:

* **Khuyến khích một cơ chế ít được dùng:** Người chơi không chịu xài súng trọng lực? Hãy cắt đứt nguồn đạn của tất cả các vũ khí khác, rải vật thể vật lý khắp nơi, và thả ra hàng loạt kẻ địch di chuyển chậm chạp. (Ravenholm trong Half-Life 2)
* **Hạn chế một cơ chế bị lạm dụng quá mức:** Người chơi leo trèo quá nhiều, và coi mọi thử thách di chuyển đều là bài toán leo trèo? Hãy cho trời mưa tầm tã liên tục để cản trở việc leo trèo. (Zora's Domain trong Breath of the Wild)

**Mỗi dự án đều cần tự định nghĩa các chân dung người chơi của riêng mình.** Sau đó, với từng encounter, hãy quyết định bạn sẽ hỗ trợ những chân dung / chiến lược nào và bằng cách nào.

*VÍ DỤ: trong game RPG khoa học viễn tưởng Cyberpunk 2077, người chơi có thể đi theo nhánh chuyên về kỹ năng hack. Vì thế, mọi encounter đều phải hỗ trợ các "hacker" bằng nhiều vật thể có thể hack được trong mỗi đấu trường. Một số encounter có thể tận dụng kẻ địch là robot hack được, trong khi số khác lại dựa vào camera và ụ súng hack được. Nhưng nhìn chung luôn phải có thứ gì đó để một hacker sử dụng.*

## Thiết kế đấu trường

todo: tách nhỏ các sơ đồ của sock ra rồi phân tích riêng từng cái

![các sơ đồ thiết kế mặt sàn khác nhau cho encounter của Simon O'Callaghan](IMG71)

![các yếu tố encounter khác nhau trong game FPS của Simon O'Callaghan](IMG72)

## Ví dụ: các con trùm chiến đấu trong God of War (2018)

Xuyên suốt tựa game hành động góc nhìn thứ ba God of War (2018), người chơi có thể thử sức đánh bại 9 con trùm tùy chọn gọi là "Valkyries". Tất cả các Valkyrie đều dùng chung đồ họa nhân vật, hoạt ảnh và bộ chiêu thức tương tự nhau, nhưng tung ra các chiêu này theo những thứ tự khác nhau dưới các điều kiện khác nhau, giúp tái sử dụng tài nguyên cực kỳ hiệu quả mà vẫn tạo dựng được sự đa dạng trong chiến đấu.

Người chơi mở khóa một con trùm bằng cách tiến triển trong game và mở các khu vực mới, qua đó ngầm gợi ý một thứ tự nhưng không ép buộc người chơi phải đánh chúng theo đúng thứ tự đó. Ba con đầu tiên được thiết kế có chủ đích như các màn hướng dẫn mở để người chơi nhận diện dấu hiệu báo trước và động tác ra đòn, dù đôi khi các nhà thiết kế lại khai thác chính thứ tự gợi ý này bằng cách xáo trộn các khuôn mẫu trước đó để ép người chơi học lại nhịp căn thời gian mới.

Cựu nhà thiết kế chiến đấu của Sony là [Jason de Heras đã phân tích chi tiết phần thiết kế chiến đấu trên Twitter](L113):

> Gunnr có 2 đòn đánh đơn lẻ đóng vai trò khuyến khích đỡ đòn phản công (parry) (hiệu ứng màu vàng); khoảng thời gian lấy đà và tốc độ ra đòn của chúng tương đương nhau để người chơi căn nhịp parry ổn định. \[Điều này] khuyến khích người chơi parry, nhưng không bắt buộc. Toàn bộ các đòn đánh của Gunnr đều có thể né sang trái / phải / lùi sau hoặc parry \[ngoại trừ] 1 đòn không thể parry (màu đỏ) \[...] được tung ra sau một chuỗi đòn mở màn, nên người chơi có thừa thời gian chuẩn bị. Đòn không thể chặn này có độ bám mục tiêu gần như bằng không, nhờ đó người chơi có thể né sang phải mà không đòi hỏi độ chính xác cao.\
> \
> Gunnr thường lùi né ra xa để khởi đầu các đòn đánh đơn lẻ. Việc này cho người chơi một dấu hiệu hình ảnh cực kỳ rõ ràng, đồng thời tạo ra một khoảng thời gian lấy đà nhiều lớp rất lớn \~2-3 giây để chuẩn bị và phản ứng với đòn kế tiếp. \[...] Gunnr hầu như không có thời gian nghỉ sau khi lùi né rồi lao vào đánh, điều có thể xem là khiến trận đấu dễ thở hơn. Nó loại bỏ bớt một biến số mà người chơi phải tính toán chiến lược để đối phó. Các nhà thiết kế giữ nhịp độ căng thẳng ở mức cao, nhưng thực chất lại đặt kẻ địch vào thế dễ bị khai thác.

![ảnh GIF động minh họa các đòn đánh của Gunnr với thời gian lấy đà dài và hiệu ứng màu vàng nhằm khuyến khích parry / né đòn (https://twitter.com/jasondeheras/status/1376005121830658049)](IMG73)

> Không giống Gunnr, Kara có 2 đòn đánh buộc người chơi phải né/chặn một cách quyết liệt. Vì hai đòn này có tư thế khởi đầu giống nhau, người chơi bắt buộc phải nhận diện hiệu ứng màu đỏ để chọn né hay chặn. \[...] Kara dùng chung chiêu lao tới (Dash) của Gunnr, nhưng \[nếu] người chơi căn trượt nhịp parry hoặc chơi phòng thủ thụ động, họ sẽ rơi vào thế hớ hênh trước đám Draugr xung quanh, \[làm tăng thêm độ căng thẳng.] Đòn quét cánh (Wing swipe) của Kara là một đòn đơn lẻ giúp ả có thêm một biến chiêu đánh lừa (mixup) khi lùi né và tái lập thế trận. \[...] Cự ly khởi phát đòn quét cánh của Kara cố tình khiến đòn này đánh trượt. Mục đích là ru ngủ người chơi và nhử họ lao vào đánh nếu mất tập trung hoặc trở nên tham đòn. Cú nhích lao người nhẹ về phía trước ở cuối chiêu khiến đòn đánh này cực kỳ dễ đánh lừa.\
> \
> Geirdriful dùng chung một số chiêu thức từ cả Gunnr lẫn Kara, nhưng bổ sung thêm 2 đòn độc nhất để tạo nên một bộ chiêu đáng gờm và toàn diện \[...] Đòn áp sát đơn lẻ của ả không thể parry và mang lại cho ả một pha đánh cược rủi ro cao / phần thưởng lớn so với chiêu lao tới có thể parry của Gunn/Kara. \[...] Chuỗi quét cánh của Geirdriful giống hệt Gunnr, nhưng được dùng như một đòn đơn lẻ (khác với đòn phản công của Gunnr), thêm một biến chiêu nữa để khiến trận đấu khó đoán hơn. Geirdriful cũng có đòn đâm cánh không thể chặn của Gunnr nhưng dưới dạng đòn đơn lẻ với cự ly lao tới và tốc độ cao hơn. Nếu người chơi đã đánh Gunnr trước đó, việc cắt bỏ các nhát quét cánh trước cú đâm cánh không thể chặn này sẽ buộc họ phải học lại nhịp điệu của đòn đánh.

> [-- Jason de Heras (@JasonDeHeras)](L113)

![bảng tính phân tích chi tiết ma trận bộ chiêu thức của các trùm Valkyrie trong God of War (2018), bởi Jason de Heras (qua Twitter)](IMG74)

## Ví dụ: trùm hành động lén lút trong Dishonored

Trong tựa game hành động lén lút góc nhìn thứ nhất Dishonored, nhiệm vụ 7 "The Flooded District", người chơi đối mặt với một NPC trùm. Họ có thể lẻn qua tên trùm mà không bị phát hiện hoặc thử giao chiến với hắn. Level designer của Arkane Studios là Dana Nightingale đã chia sẻ về tài liệu thiết kế của mình cho encounter này:

> Bình thường tôi ghét các trận đánh trùm lắm, nên được tự thiết kế một trận để tránh hết tất cả những thứ mình không ưa ở chúng cũng khá là hào hứng. \[...] Thiết kế encounter với Daud vẫn là một trong những thứ tôi tự hào nhất. Tôi rất thích xem mọi người chơi qua đoạn đó.\
> \
> Viết những đoạn văn dài dằng dặc thì hợp để làm "bình luận của nhà phát triển" đấy, nhưng nó chẳng hiệu quả chút nào nếu bạn có cả trăm tài liệu cần phải cập nhật, hoặc chính bạn là người phải ngồi đọc hết đống đó. Đơn giản hơn, nhưng truyền tải được nhiều hơn, luôn là mục tiêu hướng tới. Điều đó khó lắm đấy.
>
> [-- Dana Nightingale (@DanaENight)](L114)

Tài liệu thiết kế gốc của Nightingale (bên dưới) vạch ra các mục tiêu thiết kế rõ ràng cho encounter nhằm lý giải cho bố cục đấu trường khép kín khác thường. Thêm vào đó, vì Dishonored là một game RPG dạng "immersive sim" với rất nhiều năng lực người chơi khác nhau, cô sử dụng dạng lưu đồ để hình dung nhiều chiến lược của người chơi và cách phần scripting của encounter nên xử lý mượt mà các tình huống ngoại lệ. Tuy nhiên, như chính cô đã chỉ ra, lượng chữ cần đọc là khá nhiều; viết quá chi tiết vào một bản tóm tắt thiết kế không hẳn sẽ cải thiện việc lập kế hoạch hay bản thân thiết kế.

![tài liệu thiết kế cho encounter đánh trùm trong Dishonored, bởi Dana Nightingale (https://twitter.com/DanaENight/status/1370643659792744449)](IMG75)

{% embed url="<https://www.youtube.com/watch?v=yE3yO4zMMgg>" %}
ví dụ màn chơi lén lút không gây báo động kiểu "bóng ma" (ghost) qua encounter đánh trùm; nó có đạt được các mục tiêu của Nightingale không? nó khác với ý tưởng thiết kế ban đầu ở điểm nào?
{% endembed %}

## Đọc thêm

* [Game AI Pro](L115) là ấn phẩm hàng đầu trong ngành game về lập trình và kỹ thuật AI trong game -- được viết và biên tập chuyên nghiệp -- và **đọc miễn phí.** Nếu bạn không phải lập trình viên, một số phần sẽ hơi khó hiểu, nhưng cứ cố gắng đọc tiếp đi. Chỉ cần hiểu được 50% thôi là nó cũng giúp ích cho bạn rất nhiều rồi. Một nguồn tài nguyên cộng đồng quý giá cho các nhà thiết kế chiến đấu.
* [**"Basics of Classic FPS Combat Encounter Design"**](L116) (video 47 phút) bởi Andrew Yoder
* ["Encounter Design Topics: RNG in Encounter Design" ](L117)của Nathaniel Chapman nói về khi nào và cách áp dụng tính ngẫu nhiên vào chiến đấu, đặc biệt trong bối cảnh nhiều người chơi (multiplayer) hoặc MMO.
* [Video "Quake Mapping Tips: Difficulty Balance in Level Design" (8 phút) bởi Michael Markie](L118) mổ xẻ các encounter chiến đấu trong Quake 1 ở các mức độ khó khác nhau, đồng thời đưa ra những bình luận và lời khuyên thiết kế chung. Markie sử dụng các hành vi quái vật và cách bố trí vũ khí / đạn dược khác nhau để khuyến khích các kiểu di chuyển khác nhau của người chơi trong cùng một bố cục căn phòng. Một tài liệu nhập môn tuyệt vời ngay cả khi bạn không làm map cho Quake.

<<<PAGE process/combat/cover.md>>>
# Vật che chắn (Cover)

Những khối hình chắn tầm nhìn (sightline), mang lại sự bảo vệ trong các game chiến đấu và hành động lén lút
