=== FILE ldb-28 ===
<<<PAGE process/blockout/playtesting.md>>>
# Chơi thử (Playtesting)

Cách tổ chức một buổi chơi thử, sau đó thu thập / phân tích dữ liệu

Một buổi **chơi thử (playtest)** là khi ai đó chơi level (màn chơi) của bạn, và bạn quan sát xem level của mình có hoạt động hiệu quả hay không.

Chơi thử là một kỹ năng và quy trình nền tảng trong thiết kế game. Bạn nên làm việc này.

## Tại sao phải chơi thử?

Chơi thử là lúc bạn tận mắt chứng kiến xem level của mình "vui" hay nhàm chán, rõ ràng hay khó hiểu, dễ chịu hay gây bực bội. Nếu người chơi ghét level của bạn, bạn nên xử lý vấn đề đó càng sớm càng tốt. "Hãy chơi thử sớm và thường xuyên."

Level design tốn rất nhiều thời gian, và việc mất động lực giữa chừng trong một dự án là chuyện hết sức bình thường. Chơi thử cùng người khác có thể tiếp thêm năng lượng cho bạn khi thấy ai đó thực sự thích thú với cái map tệ hại, hỏng lên hỏng xuống của mình, bất chấp những mối lo ngại của bạn.

Ngành công nghiệp game thương mại coi trọng việc chơi thử đến mức họ thực hiện rất nhiều giai đoạn kiểm thử khác nhau như nghiên cứu người dùng, QA, thử nghiệm thị trường, kiểm thử tính khả dụng, chứng nhận phát hành, v.v. Những công ty game lớn nhất thậm chí còn vận hành các phòng lab chơi thử chuyên biệt của riêng họ.

![ảnh chụp một phòng lab nghiên cứu tính khả dụng người dùng quy mô công nghiệp của Experience Dynamics; các phòng lab test game cũng tương tự như vậy (nhưng xấu hơn)](IMG242)

## Các hình thức chơi thử

Mỗi hình thức chơi thử có một mục đích khác nhau, tùy thuộc vào đối tượng tham gia.

* **Tự chơi thử (Self-playtest):** bạn tự kiểm thử level của chính mình.
  * Bạn nên tự chơi thử level của mình mỗi ngày, như một phần của quy trình thiết kế
  * Rất hữu ích để phát hiện các lỗi hiển nhiên (level có tải được không? khung cửa có đủ rộng không?)
* **Phản biện chuyên môn (Critique):** người khác (thường là một nhà phát triển game đồng nghiệp) chơi thử level của bạn và đưa ra phản hồi có chuyên môn sau đó. Bạn thậm chí có thể trao đổi cùng họ để động não tìm cách giải quyết các vấn đề.
  * Lý tưởng nhất là làm việc này sau mỗi giai đoạn: sau bước bố cục (layout), blockout (khối thô), scripting, và lượt hoàn thiện mỹ thuật (art pass), v.v.
  * Đây là nơi diễn ra rất nhiều sự học hỏi và cộng tác, cực kỳ phổ biến trong môi trường làm việc
  * Rất hiệu quả khi cần trợ giúp cho những ["vấn đề hóc búa" ("wicked problems")](L290) -- những vấn đề phức tạp đến mức bạn thậm chí còn không thể mô tả nổi vấn đề là gì, chứ đừng nói đến việc giải quyết nó
* **Chơi thử công khai (Public playtest):** người khác (lý tưởng nhất là một "người bình thường" / công chúng, không phải nhà phát triển game) chơi thử level.
  * Quan sát hành vi của họ quan trọng hơn là nghe phản hồi từ họ
  * Rất quan trọng để phát hiện những vấn đề tiềm ẩn ("những điều không biết là mình không biết")
  * Nhưng dân thường rất khó chơi thử các bản blockout, có lẽ bạn sẽ phải làm art pass trước
  * **Chơi thử "mù" ("Blind" playtest):** là buổi chơi thử công khai nhưng có cực ít sự hướng dẫn hay gợi ý; hãy giả vờ như họ đang chơi level một mình, và xem họ sẽ làm gì

![ảnh chụp nhiều người đang chơi thử game tại một sự kiện "Playtest Thursday" ở NYU Game Center khoảng năm 2014](IMG243)

### Cách tìm người chơi thử

* **Phản biện chuyên môn:** tham gia một [cộng đồng level design](L22) trực tuyến, lý tưởng nhất là diễn đàn hoặc máy chủ Discord có kinh nghiệm cụ thể về thể loại game hoặc engine bạn đang dùng.
  * Nếu có thể, hãy cố gắng tổ chức một buổi chơi thử trực tiếp. Hãy tìm xem ở địa phương có [chi hội Hiệp hội Các nhà phát triển Game Quốc tế (IGDA)](L291) và/hoặc buổi gặp mặt làm game indie nào không.
  * Bạn cần những người có đủ kinh nghiệm thiết kế game để đặt phản hồi của họ vào đúng bối cảnh -- những người biết cách nhìn xuyên qua các hệ thống chưa hoàn thiện, các lỗi hiển nhiên, hay phần đồ họa tạm bợ (placeholder), để chạm tới những vấn đề thực sự ở cốt lõi thiết kế.
* **Chơi thử công khai:** đưa level của bạn cho bạn bè hoặc người thân trong gia đình, những người thường có nghĩa vụ xã hội / tình cảm phải quan tâm đến sở thích của bạn.

## Cách tổ chức một buổi chơi thử

Có rất nhiều cách để tổ chức một buổi chơi thử.

Dưới đây là **quy trình chung cho một buổi chơi thử công khai trực tiếp:**

### 1. Chuẩn bị cho buổi chơi thử

Trước khi chơi thử, bạn nên xác định rõ mình đang kiểm thử cái gì! Hãy coi nó như một thí nghiệm khoa học -- đặt ra giả thuyết và thiết kế quy trình.

Dưới đây là danh sách kiểm tra chuẩn bị chơi thử cơ bản:

* [ ] **Phạm vi (Scope):** Bạn đang kiểm thử bao nhiêu phần của game / level? Buổi chơi sẽ kéo dài bao lâu?

  *(ví dụ: "nửa đầu của level 2, tối đa 15 phút")*
* [ ] **Trọng tâm:** Những phần nào là quan trọng nhất cần kiểm thử? Những câu hỏi lớn nhất của bạn là gì?

  *(vd: "lối ra của level đã đủ rõ ràng chưa? con boss có quá khó không?")*
* [ ] **Hướng dẫn mở đầu (Briefing):** Bạn sẽ đưa ra hướng dẫn gì cho người chơi thử? Có cảnh báo nội dung nào không?

  *(vd: "dùng WASD để di chuyển, nhưng đừng bấm Space, tôi vẫn chưa sửa xong tính năng nhảy... à mà game có nhện đấy, bạn có ổn với nhện không?")*
* [ ] **Dữ liệu:** Bạn đang thu thập những dữ liệu gì? Bạn sẽ thu thập chúng bằng cách nào?

  *(vd: dùng ứng dụng bấm giờ để đo xem họ mất bao lâu mới tới được con boss #1)*
* [ ] **Ghi chú:** Bạn có ghi chép / ghi lại các quan sát không? Bằng cách nào, ở đâu?

  *(vd: ghi chú vào sổ tay bằng bút... ối chết tôi quên mang bút rồi!...)*

### 2. Phổ biến thông tin cho người chơi thử

Giới thiệu ngắn gọn về ý tưởng và thời lượng dự kiến của buổi chơi thử, **thiết lập một vài kỳ vọng cơ bản** để tôn trọng thời gian và công sức của người chơi thử. Nếu buổi chơi thử có thể chứa các pha hù dọa bất ngờ (jump scare), nhện hoặc côn trùng, ánh sáng nhấp nháy cường độ mạnh, nội dung tình dục, hoặc bạo lực máu me/trực diện, hãy đưa ra **cảnh báo nội dung** và xin sự đồng thuận rõ ràng từ người chơi.

Bạn cũng có thể cho người chơi thử biết bạn muốn nhận phản hồi về điều gì, đồng thời đặt ra một số ranh giới và trọng tâm cơ bản cho buổi chơi thử. Một phần phổ biến cụ thể hơn sẽ rất hữu ích nếu người chơi thử là một nhà thiết kế đồng nghiệp, giúp họ điều chỉnh phản hồi cho sát mục tiêu.

Ví dụ các lời phổ biến mở đầu:

* "dùng WASD và chuột... chơi vui nhé"
* "tôi đang tìm ý tưởng cho phần chiến đấu, hãy cho tôi biết các encounter (trận chạm trán) có ổn không"
* "tôi chưa làm art pass cho level này nên cứ tập trung vào bố cục thôi, mấy thứ này đều là đồ tạm cả"
* "cố gắng dùng kỹ năng nhảy kép (double jump) thật nhiều nhé, tôi muốn xem nó có hoạt động tốt trong level này không"
* "bố cục đã chốt rồi và chúng tôi không thể thay đổi vì lý do ngân sách, nên làm ơn chỉ góp ý cho tôi về cách đặt kẻ địch và vật phẩm nhặt được thôi"

*Nhưng hãy nói ngắn gọn thôi.* Đừng phổ biến quá dài dòng và đừng sa đà vào việc rào trước đón sau, đặc biệt là khi người chơi thử là các nhà phát triển game khác. Là designer, chúng tôi thường cảm thấy bất an hoặc lo lắng về việc sản phẩm của mình sẽ được đón nhận ra sao, nhưng chúng tôi hiểu rằng các level của bạn sẽ còn dang dở hoặc chưa hoàn thiện, đầy rẫy tài nguyên tạm và lỗi khắp nơi.

### 3. **Quan sát buổi chơi thử / thu thập dữ liệu đo đạc (telemetry)**

Phần lớn thời gian nên được dành để theo dõi màn hình, ghi chép về hành vi, phản ứng của người chơi, hoặc bất kỳ thứ gì cần sửa. Nhớ đứng quan sát từ một khoảng cách ngắn phía sau người chơi thử, đừng có đứng sát rạt thở phì phò sau lưng họ.

Bạn cứ thoải mái đặt những câu hỏi ngắn để làm rõ hành vi hoặc dòng suy nghĩ của người chơi thử, nhưng hãy kìm nén thôi thúc ngắt lời buổi chơi thử để xin lỗi hay giải thích. Mỗi khi buổi chơi thử diễn ra không như ý, hãy cứ để cảm giác khó chịu và lo lắng đó ngấm trong đầu bạn một lúc. Tuy nhiên, nếu người chơi thử chắc chắn bị kẹt cứng hoặc level rõ ràng bị lỗi không đi tiếp được, thì hãy cứ can thiệp.

Nếu không phải là buổi chơi thử trực tiếp, hãy nhờ người chơi thử quay lại màn hình và gửi đường link riêng tư tới video đã tải lên. Hoặc tốt hơn nữa, người chơi thử có thể phát trực tiếp (livestream) riêng tư và trả lời câu hỏi qua chat hoặc thoại. Với các map nhiều người chơi (multiplayer), tốt nhất là nhờ một nhóm người chơi, máy chủ (server), hoặc bang hội (clan) có sẵn chơi trên map đó và cho phép người quan sát vào xem.

#### Thu thập dữ liệu / telemetry

Theo dõi các chỉ số cơ bản như thời gian chơi, số lần chết, tỷ lệ thắng, v.v. Phần lớn việc thu thập chỉ số này không đòi hỏi plugin hay công cụ đặc biệt nào cả, chỉ cần ghi chép thật tập trung là đủ.

Một số game có thể tự động tổng hợp dữ liệu người chơi và trực quan hóa các khuôn mẫu hành vi, đặc biệt là cho các map nhiều người chơi. Có phải người chơi đang dùng súng shotgun quá nhiều trên một map vốn được thiết kế cho lính bắn tỉa không, hay có quá nhiều người chơi đang chết ngay bên ngoài phòng spawn?

**Telemetry** là dữ liệu được thu thập tự động và gửi về máy chủ thống kê, giúp theo dõi hành vi người chơi và hiển thị dữ liệu dưới dạng bảng / trang tính. Các dạng telemetry bao gồm:

* **Bảng dữ liệu** chứa các chỉ số [chiến đấu](L29) cho loại vũ khí, tiến trình, hoặc trang bị phổ biến nhất
* **Bản đồ nhiệt (Heatmap),** hình ảnh trực quan nhìn từ trên xuống cho thấy nơi người chơi thường xuyên di chuyển, ghi điểm, hạ gục đối thủ, hoặc bỏ mạng.

(TODO: ví dụ về heatmap)

### 4. Trao đổi sau buổi chơi thử (Debrief)

Xin phản hồi và trao đổi tổng kết với người chơi thử.

Hãy chuẩn bị sẵn một vài câu hỏi khảo sát cho người chơi thử. Bạn có thể hỏi các câu hỏi kiểm tra mức độ nhận biết ("Bạn có để ý thấy ngọn đèn màu cam phía trên cánh cửa không? Bạn nghĩ nó có ý nghĩa gì?") hoặc hỏi các ý kiến mang tính chủ quan hơn ("Trận đánh boss cảm giác dễ hay khó?")

Hãy tử tế và tôn trọng người chơi thử của bạn ngay cả khi họ đưa ra những phản hồi mà bạn không hẳn muốn nghe. Nếu ai đó đưa ra gợi ý với thiện chí, hãy mỉm cười và đón nhận một cách nhã nhặn dù nó có thế nào đi nữa. Bản thân gợi ý đó có thể là một giải pháp tồi cho một vấn đề thiết kế, nhưng lý do đằng sau gợi ý đó -- và vấn đề mà nó chỉ ra -- thì gần như luôn luôn có thật và hoàn toàn xác đáng.

Nhưng cũng hãy nhớ rằng, buổi chơi thử không phải để phục vụ lợi ích của người chơi thử. Nếu người chơi thử có thái độ độc hại hoặc đưa ra phản hồi mang tính công kích, xúc phạm, đặc biệt là tại một buổi chơi thử trực tiếp, thì bạn hoàn toàn có thể kết thúc buổi chơi thử ngay lập tức và yêu cầu họ ngừng chơi hoặc ngừng nói.

### 5. Phân tích dữ liệu chơi thử

Sau buổi chơi thử, bạn cần phải tìm ra rốt cuộc cái quái gì đã xảy ra và bạn định làm gì với nó.

> *"Chúng tôi chơi thử rất nhiều tại studio của mình, và chúng tôi có những công cụ telemetry rất tốt để ghi lại dữ liệu từ buổi chơi thử nhằm phân tích sau đó.*
>
> *Dữ liệu telemetry này \[hình bên dưới] đến từ một buổi chơi thử 20 người trước khi phát hành. \[...] Các con số phía dưới hiển thị các bộ giáp khác nhau trên mỗi hàng, còn từ trái sang phải là các ngày khác nhau. Chúng giúp tôi nhìn thấy các khuôn mẫu về mức độ phổ biến của trang bị, nó phổ biến ở đoạn nào trong game, người chơi gắn bó với cùng một trang bị trong bao lâu, khi nào họ đổi đồ... và tôi dùng các biểu đồ này để phát hiện những chỗ dồn cục có thể gây mất cân bằng.*
>
> *... Ở đầu game chưa có nhiều giáp lắm, nên ai cũng dùng một trong ba bộ đầu tiên \[...] Nhưng chuyện gì đang xảy ra ở đây thế này? Rất nhiều người cứ dính chặt lấy bộ giáp Alfheim này. Đây có phải là thứ tôi nên kiểm tra lại không? (Tiết lộ trước luôn, chúng tôi đã giảm sức mạnh bộ giáp Alfheim...) Vậy nên mấu chốt là nhìn vào dữ liệu để củng cố kỳ vọng của bạn, nhằm đạt được một sự phân bổ lành mạnh."*
>
> \-- Rob Meyer, ["Reckoning With Fate: Combat Design at the Scale of Ragnarok" (2023) (YouTube)](L288)

![Dữ liệu telemetry về tiến trình người chơi từ một buổi chơi thử 20 người cho God of War: Ragnarok (2022), trích từ ["Reckoning With Fate: Combat Design At the Scale of Ragnarok" (2023) của Rob Meyer (qua YouTube)](L288)](IMG239)

## Cách trở thành một người chơi thử hữu ích cho người khác

Mục tiêu của một buổi chơi thử là giúp nhà thiết kế dự đoán xem game của họ có hiệu quả với đối tượng khán giả mục tiêu hay không. Nó không phải về trình độ chơi của bạn. Hãy cảnh giác với những xu hướng thường gặp sau đây:

* **Người mới với game / phát triển game:** quá "lịch sự", không nói ra những vấn đề hay sự bực bội của mình
* **Game thủ kỳ cựu:** quá soi mói chi tiết nhỏ, phóng đại những vấn đề vặt vãnh, thích thể hiện quá mức

### Các thực hành tốt nhất khi phản biện cho một nhà thiết kế đồng nghiệp

#### Trước khi chơi (Briefing)

1. Nếu bạn không quen thuộc với thể loại hoặc phong cách thiết kế này, hãy nói thẳng.
2. Hỏi "bạn muốn nhận phản hồi về điều gì?"
3. Hỏi "có điều gì tôi cần biết trước khi bắt đầu không?"

**Trong khi chơi**

* **Nói thành tiếng suy nghĩ của bạn (Think aloud),** cố gắng liên tục nói ra những gì bạn đang nghĩ. Không ai có thể đọc được suy nghĩ của bạn cả. Đồng thời, đừng cảm thấy bị xúc phạm nếu nhà phát triển phớt lờ những gì bạn nói.
* **Đừng soi mói vặt** trừ khi nhà phát triển yêu cầu bạn làm vậy. **Nếu bạn làm hỏng (break) game, hãy báo cho nhà phát triển rồi bỏ qua đi tiếp**. Trừ khi nhà phát triển nhờ bạn lặp lại lỗi đó để phân tích, đừng tiếp tục phá game theo cùng một cách -- đừng cố làm nhà phát triển bẽ mặt hay xấu hổ.
* **Hãy trung thực khi bộc lộ cảm xúc.** Nếu bạn thích thứ gì đó, hãy nói ra. Nếu thứ gì đó khiến bạn bối rối hoặc bất ngờ, hãy nói ra.

**Sau khi chơi (Debriefing)**

* Hãy nói về những gì **đáng nhớ** nhất đối với bạn, dù là tích cực hay tiêu cực.
* **Đặt câu hỏi** về ý đồ thiết kế và các giải pháp dự kiến, biến nó thành một **cuộc trò chuyện**.

## Các quy trình chơi thử mẫu

### Chơi thử tại Valve

Tại Valve Software, các level designer tổ chức chơi thử vào thứ Sáu hàng tuần với nhiều kiểu người chơi thử khác nhau (các designer đồng nghiệp, người không làm thiết kế, nhân viên không thuộc bộ phận phát triển, đôi khi là thử nghiệm công khai "mở"). Chơi thử là nền tảng trong quy trình thiết kế của họ và định hướng rất nhiều quyết định mỗi tuần. Level designer của Valve, Phil Co, chia sẻ về quy trình của họ:

> *Trong một dự án điển hình tại Valve, nhóm nhỏ (cabal - một phân nhóm gồm 6-8 người trong đội ngũ) làm việc theo chu kỳ hàng tuần. Thứ Sáu nào chúng tôi cũng sẽ cho một người bên ngoài nhóm (thậm chí bên ngoài công ty tùy thuộc vào tiến độ dự án) chơi thử phân đoạn game mà chúng tôi phụ trách. **Mọi thứ chúng tôi làm trong suốt cả tuần đều tập trung hướng tới buổi chơi thử thứ Sáu đó. \[nhấn mạnh thêm]***
>
> *Vào thứ Hai, chúng tôi họp để quyết định mục tiêu cho buổi chơi thử là gì và ai chịu trách nhiệm cho từng đầu việc. \[...] Bạn có thể sẽ phải làm bản mẫu (prototype) cho một cơ chế mới cần đến lập trình viên, hoặc bạn có thể phải thực hiện một lượt art pass cho level của mình cần đến họa sĩ.*

![các slide từ bài diễn thuyết GDC 2009 "Valve's Approach to Playtesting" của Mike Ambinder (qua [gdcvault.com](L289))](IMG240)

> *Tuy nhiên, chúng tôi học được mọi thứ từ các buổi chơi thử, chẳng hạn như có thể chúng tôi đang đưa vào quá nhiều một kiểu gameplay nào đó khiến người chơi thử bị mệt mỏi. Chúng tôi khắc phục vấn đề này theo nhiều cách.*
>
> *Ví dụ, trong \[Half-Life 2] Episode 2, ở đoạn người chơi lấy chiếc xe trên cầu, chúng tôi quyết định thêm vào một cao trào chiến đấu. Phần lớn level cho tới lúc lấy được xe đều có chiến đấu nhưng mỗi lần chỉ có vài kẻ địch. Nó vốn được làm theo kiểu một nhà cười kinh dị đầy zombie. Chúng tôi đã thêm vào tòa nhà nơi bạn bắn bật các tấm mái nhà ra để Alyx có thể hỗ trợ bạn bằng súng bắn tỉa, dựa trên phản hồi từ các buổi chơi thử của chúng tôi.*
>
> \-- Phil Co, trích từ ["Building the levels: An exclusive interview with Valve level designer Phil Co" (Interlopers.net)](L147), khoảng năm 2013

![ảnh chụp màn hình phân đoạn "nhà cười bắn tỉa zombie" được tinh chỉnh dựa trên phản hồi chơi thử, trong Half-Life 2: Episode Two (ảnh chụp qua [Interlopers.net](L147))](IMG241)

## Dữ liệu người chơi và phân tích

<https://twitter.com/MonsterclipRSPN/status/1268371601348685826>

<https://www.youtube.com/watch?v=Ij2nmt3EuJY>

## Tài liệu đọc thêm về chơi thử

* **GDC 2009: "Valve's Approach to Playtesting"** ([slide qua gdcvault.com](L289), miễn phí) của Mike Ambinder là tài liệu nền tảng của ngành, bao quát các kiến thức cơ bản về chơi thử. Ambinder phác thảo quy trình cốt lõi "quan sát trực tiếp" và lặp đi lặp lại (iteration) tại Valve, đây chắc chắn là thứ hữu ích nhất cho một level designer bình thường. Có hai lưu ý mang tính lịch sử quan trọng: (1) khoa học dữ liệu / telemetry hiện nay đóng vai trò quan trọng hơn nhiều trong ngành, (2) các thiết bị sinh trắc học như đo nhịp tim / ghi sóng não / theo dõi ánh nhìn (eye gaze tracking) rất hiếm trong ngành, và các studio khác cho rằng chúng "lợi bất cập hại" đối với level design. (Ambinder là một nhà tâm lý học thực nghiệm, nên tất nhiên ông ấy thiên về sinh trắc học rồi.)
* **GDC 2017: "Playtesting - Avoiding Evil Data"** ([file PDF slide](L292), [video qua YouTube](L293)) của Adriaan de Jongh đề cập đến các phương pháp chơi thử hiện đại, kèm theo các mẹo thực tế về cách thức và thời điểm tổ chức chơi thử. De Jongh lập luận rằng "dữ liệu độc hại" ("evil data") là "những kết quả chơi thử gây xao nhãng, mù mờ, hoặc gây hiểu lầm", vì vậy điều quan trọng là tập trung vào việc quan sát trực tiếp thường xuyên với nhiều nhóm nhân khẩu học người chơi thử khác nhau. Đừng tốn công với các biểu mẫu / khảo sát / bảng câu hỏi, thay vào đó hãy gửi một email mẫu cho những người chơi thử từ xa nhờ họ quay lại màn hình cùng giọng nói bằng [Open Broadcaster Software (OBS)](L294) rồi tải lên dưới dạng video không công khai (unlisted).

<<<PAGE process/blockout/playtesting/persona.md>>>
# Chân dung người chơi (Player persona)

Các cách phân loại người chơi cùng động lực / hành vi dài hạn của họ

## Chân dung người chơi (player persona) là gì?

**Chân dung người chơi (player persona)** là khuôn mẫu hành vi dài hạn và động lực tổng thể của một người khi chơi game.

Việc phân loại người chơi theo các chân dung / nhóm khác nhau có thể giúp bạn nghiên cứu người chơi và diễn giải dữ liệu [chơi thử (playtest)](L5).

Trên thực tế, người chơi không bao giờ chỉ thuộc về một nhóm duy nhất. Con người là một tổ hợp phức tạp của tất cả những động lực này và còn nhiều hơn thế nữa.

Dẫu vậy, sự đơn giản hóa mang tính quy giản này vẫn có thể hữu ích cho việc đưa ra quyết định thiết kế và hình dung về đối tượng khán giả của bạn. Lý tưởng nhất, mỗi level (màn chơi) đều có thể làm hài lòng mọi chân dung người chơi.

(TODO: triển khai thêm phần này nhiều hơn nữa)

### Phong cách chơi (Play style) so với chân dung người chơi (player persona)

## Trò chơi chính trị của Huizinga

* Người chơi (Player)
* Kẻ gian lận (Cheater)
* Kẻ phá bĩnh (Spoil-Sport)

## "Tâm lý học game thủ" của Bartle

Bài kiểm tra [Bartle Test of Gamer Psychology](L295) năm 1996 là một trong những nỗ lực sớm nhất nhằm phân loại người chơi video game. Bartle đã nghiên cứu hành vi người chơi trong các game MMO dựa trên văn bản thời kỳ đầu gọi là [MUDs](L296), và chia tất cả những người chơi MUD này thành bốn nhóm tổng quát:

* **người chinh phục (achiever)** muốn ghi được nhiều điểm nhất, tối đa hóa tiến trình game
* **người khám phá (explorer)** muốn phát hiện những địa điểm hoặc hệ thống mới, vạch bản đồ toàn bộ không gian game
* **kẻ sát phạt (killer)** tập trung vào PvP / xung đột cạnh tranh với những người chơi khác, đôi khi một cách không công bằng
* **người giao lưu (socializer)** tập trung vào việc hợp tác với những người chơi khác, nhập vai và văn hóa người hâm mộ

(TODO: thêm hình ma trận 4 góc phần tư)

<<<PAGE process/scripting.md>>>
# Scripting

Mục tiêu, trigger, giải đố
