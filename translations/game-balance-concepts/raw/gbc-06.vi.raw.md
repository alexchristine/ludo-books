=== FILE gbc-06 ===

<<<LEVEL 03>>>

# Level 3: Cơ chế bắc cầu và đường cong chi phí

Nguyên tác: https://gamebalanceconcepts.wordpress.com/2010/07/21/level-3-transitive-mechanics-and-cost-curves/ (Ian Schreiber, CC BY 3.0)

[1] **Bài đọc / Game chơi thử**

[2] Tuần này không có bài nào khác ngoài bài viết này. Tuy nhiên, bài này khá dài nên chắc cũng đủ rồi. Cũng giống như tuần trước, bạn sẽ tự tìm hiểu thêm một chút bên ngoài để bù lại.

[3] **Chủ đề tuần này**

[4] Tuần này là một trong những tuần hào hứng nhất đối với tôi, bởi vì chúng ta thực sự được đi sâu vào phần cốt lõi thực tế của cân bằng game (game balance) theo một cách rất cụ thể. Chúng ta sẽ bàn về một thứ mà tôi đã làm suốt mười năm qua, dù cho đến tận bây giờ tôi vẫn chưa bao giờ thực sự viết ra quy trình này hay thử truyền đạt nó cho ai. Tôi sẽ nói về cách cân bằng các cơ chế bắc cầu (transitive mechanics) trong game.

[5] Nhắc lại một chút: *bất bắc cầu* (intransitive) giống như Oẳn tù tì (Rock-Paper-Scissors), nơi mọi thứ đều thắng một thứ khác và không có một nước đi “tốt nhất” duy nhất nào. Trong các game bắc cầu (transitive), một số thứ đơn giản là mạnh hơn hẳn những thứ khác xét về hiệu ứng trong game, và chúng ta cân bằng điều đó bằng cách gán cho chúng những chi phí (cost) khác nhau, sao cho thứ tốt hơn thì đắt hơn và thứ yếu hơn thì rẻ hơn trong game. Làm sao để biết nên định giá mọi thứ *bao nhiêu*? Đó là một bài toán lớn, và đó chính là điều chúng ta sẽ thảo luận tuần này.

[6] **Ví dụ về cơ chế bắc cầu**

[7] Để dễ hình dung, chúng ta thường thấy những loại game nào có cơ chế bắc cầu? Câu trả lời là: hầu hết các game. Dưới đây là một vài ví dụ:

- [8] Các game RPG thường dùng tiền tệ để nâng cấp trang bị và mua vật phẩm tiêu hao. Lên cấp (leveling) cũng mang tính bắc cầu: một nhân vật cấp cao hơn sẽ mạnh hơn nhân vật cấp thấp hơn trong gần như mọi game RPG mà tôi có thể nghĩ ra.
- [9] Các game bắn súng có cơ chế tiến trình (progression) như *BioShock* và *Borderlands* cũng có những cơ chế tương tự. Chẳng hạn, trong *BioShock*, bạn phải tốn chi phí khi dùng máy bán hàng tự động để lấy vật phẩm tiêu hao, và bạn cũng tiêu ADAM để mua các kỹ năng đặc biệt mới; các kỹ năng cấp cao hơn đơn giản là mạnh hơn (ví dụ: gây nhiều sát thương hơn) so với phiên bản cấp thấp, nhưng tốn nhiều chi phí hơn để mua.
- [10] Thể thao chuyên nghiệp ngoài đời thực cũng làm điều này bằng chi phí tiền bạc: một cầu thủ chơi giỏi hơn sẽ đòi hỏi mức lương cao hơn.
- [11] Các game mô phỏng (như *The Sims* và *Sim City*) có mức giá cho nhiều đồ vật khác nhau mà bạn có thể mua, và chúng thường mang tính bắc cầu. Một chiếc giường thật xịn trong *The Sims* tốn nhiều tiền hơn một chiếc giường rẻ tiền, nhưng nó cũng thực hiện chức năng hồi phục nhu cầu của bạn hiệu quả hơn nhiều.
- [12] Các game thùng cổ điển thường có cơ chế tính điểm mang tính bắc cầu. Kẻ địch càng nguy hiểm hoặc khó hạ gục thì bạn càng nhận được nhiều điểm khi đánh bại nó.
- [13] Các game chiến thuật theo lượt và chiến thuật thời gian thực có thể kết hợp cả cơ chế bắc cầu lẫn bất bắc cầu. Một số loại đơn vị có thể vốn dĩ mạnh hoặc yếu hơn loại khác (theo kiểu bất bắc cầu), giống như phép so sánh kinh điển “bộ binh thắng cung thủ, cung thủ thắng không quân, không quân thắng bộ binh”. Tuy nhiên, bạn cũng thường thấy một nhóm đơn vị có cách vận hành tương tự nhau, nhưng có những phiên bản mạnh hơn và đắt hơn của đơn vị yếu hơn… chẳng hạn như bộ binh nhẹ so với bộ binh nặng.
- [14] Các game thủ thành (Tower Defense) thường mang tính bất bắc cầu ở chỗ một số loại tháp mạnh khi chống lại một số kiểu tấn công nhất định, chẳng hạn sát thương lan mạnh trước các kẻ địch đi thành cụm (bất bắc cầu), nhưng trong hầu hết các game này, từng tháp riêng lẻ đều có thể nâng cấp lên phiên bản mạnh hơn của chính nó và phiên bản mạnh hơn thì tốn nhiều chi phí hơn (bắc cầu).
- [15] Các game thẻ bài sưu tầm (collectible-card game) là một ví dụ khác có thể có cơ chế bất bắc cầu (và may mắn thay, metagame gần như lúc nào cũng có yếu tố bất bắc cầu – nghĩa là một bộ bài mạnh hơn không chỉ đơn thuần là “đắt tiền hơn”), nhưng bản thân từng lá bài nhìn chung đều có một loại chi phí nào đó và đều được cân bằng theo chi phí đó, sao cho những lá bài đắt hơn thì hữu ích hơn hoặc mạnh hơn.

[16] Bạn có thể nhận thấy một điểm chung trong hầu hết các ví dụ này: trong gần như mọi trường hợp, đều có một loại tài nguyên (resource) dùng để mua đồ: Gil trong *Final Fantasy*, Mana trong *Magic: the Gathering*, ADAM trong *BioShock*. Tuần trước chúng ta đã nói về việc quy mọi thứ về một tài nguyên duy nhất để cân bằng các đối tượng game khác nhau với nhau, và như bạn có thể đoán được, đây chính là phần mở rộng của khái niệm đó.

[17] Tuy nhiên, một điều khác chúng ta đã nói tuần trước là tài nguyên trung tâm nên là điều kiện thắng hoặc thua của game, và ta thấy ở đây không còn như vậy nữa (điều kiện thua của một game RPG thường là hết Hit Points, chứ không phải hết Gold Pieces). Trong những game xoay quanh chi phí, người ta thường biến tài nguyên trung tâm thành một thứ được tạo ra có chủ đích cho mục tiêu này (một dạng “tiền tệ” trong game) thay vì một điều kiện thắng hay thua, bởi vì mọi thứ đều có một mức chi phí bằng tiền.

[18] **Chi phí và lợi ích**

[19] Nói vậy để ta giả sử mình đang có một game với một loại tài nguyên dạng tiền tệ, và ta muốn cân bằng hai thứ trong đó một thứ tốt hơn thứ kia nhưng lại tốn nhiều chi phí hơn. Tôi sẽ bắt đầu bằng một nhận định đơn giản: trong một cơ chế bắc cầu, mọi thứ đều có một tập hợp **chi phí** (cost) và một tập hợp **lợi ích** (benefit), và tất cả các hiệu ứng trong game đều có thể quy về một trong hai loại này.

[20] Khi nghĩ đến **chi phí**, chúng ta thường nghĩ tới chi phí tài nguyên, chẳng hạn một thanh kiếm giá 250 Gold. Nhưng khi tôi dùng thuật ngữ này, tôi định nghĩa nó rộng hơn thành bất kỳ điểm bất lợi hay giới hạn nào. Vì vậy nó có bao gồm chi phí tài nguyên, bởi đó là một thiệt hại trong game. Nhưng chẳng hạn, nếu thanh kiếm chỉ đạt một nửa hiệu quả khi đánh ác quỷ, đó cũng là một phần chi phí vì nó kém mạnh hơn trong một số tình huống. Nếu thanh kiếm chỉ có thể trang bị cho một số hệ nhân vật nhất định, đó là một giới hạn (bạn không thể cứ mua mỗi người trong tổ đội một cây). Nếu thanh kiếm tan biến sau 50 trận đụng độ, hoặc nếu nó phản lại 10% sát thương gây ra lên chính người cầm nó, hay nếu nó ngăn người dùng sử dụng phép thuật… tôi gọi tất cả những thứ này là “chi phí” vì chúng là những bất lợi hoặc giới hạn khi sử dụng đối tượng mà ta đang tìm cách cân bằng.

[21] Nếu chi phí là mọi thứ xấu, thì **lợi ích** là mọi thứ tốt. Có thể nó gây rất nhiều sát thương. Có thể nó cho phép bạn dùng một kỹ năng đặc biệt hay ho. Có thể nó mang lại một tổ hợp tăng điểm cho nhiều chỉ số khác nhau của bạn.

[22] Một số thứ là sự kết hợp của cả hai. Chuyện gì xảy ra nếu thanh kiếm gây sát thương 2x lên rồng? Rõ ràng đây là một lợi ích (đôi khi nó tốt hơn sát thương thông thường), nhưng nó cũng là một giới hạn lên chính lợi ích đó (nó không gây sát thương gấp đôi *mọi* lúc, mà chỉ trong những tình huống cụ thể). Hoặc có thể một thanh kiếm ngăn bạn dùng phép Level 1 (rõ ràng là một chi phí), nhưng nếu hầu hết các thanh kiếm trong game đều ngăn bạn dùng *mọi* phép thuật, thì đây là một giới hạn *ít gò bó hơn*, mang lại một dạng lợi ích ròng. Làm sao để biết nên gọi một thứ là “chi phí” hay “lợi ích”? Đối với mục đích của chúng ta, điều đó không quan trọng: một lợi ích âm cũng giống như một chi phí, và ngược lại, còn mục tiêu của chúng ta là làm cho mọi thứ ngang bằng nhau. **Chúng ta muốn chi phí và lợi ích bằng nhau về mặt số học.** Dù bạn cộng thêm vào bên này hay trừ bớt ở bên kia, kết quả cuối cùng vẫn y như nhau.

[23] Cá nhân tôi thấy cách dễ nhất là giữ tất cả các con số đều dương chứ không âm, nên nếu một thứ đóng vai trò là “chi phí âm” thì tôi sẽ gọi nó là lợi ích. Nhờ vậy tôi chỉ cần cộng các con số lại chứ không bao giờ phải trừ chúng. Phép cộng dễ hơn mà. Nhưng nếu bạn muốn phân loại khác đi thì cứ tự nhiên; dù sao phép toán cuối cùng vẫn cho ra kết quả như nhau.

[24] Vậy, lý thuyết là như thế này. Cộng tất cả chi phí của một đối tượng lại. Cộng tất cả lợi ích lại. Mục tiêu là làm cho hai con số đó bằng nhau. Nếu chi phí nhỏ hơn lợi ích, nó quá tốt: hãy thêm chi phí hoặc bớt lợi ích đi. Nếu chi phí lớn hơn lợi ích, nó quá yếu: hãy giảm chi phí hoặc thêm lợi ích vào. Có thể bạn đang thắc mắc làm sao ta quy đổi được hai thứ hoàn toàn khác nhau (như chi phí bằng Gold và số Attack Points bạn nhận được khi trang bị một thanh kiếm). Chúng ta sẽ nói tới điều đó ngay sau đây. Nhưng trước tiên, có thêm một khái niệm nữa tôi muốn giới thiệu.

[25] **Quá mạnh vs. Quá yếu vs. Quá đắt vs. Quá rẻ**

[26] Tạm giả sử bây giờ chúng ta *có thể* bằng cách nào đó quy đổi mọi thứ về một chi phí tài nguyên duy nhất để so sánh trực tiếp được với nhau. Và giả sử ta có một thứ mang lại quá nhiều lợi ích so với chi phí của nó. Làm sao ta biết nên giảm lợi ích, tăng chi phí, hay làm cả hai?

[27] Trong hầu hết các trường hợp, chúng ta có thể làm cách nào cũng được. Việc điều gì quan trọng hơn tuỳ thuộc vào nhà thiết kế game: giữ nguyên chi phí hiện tại của đối tượng, hay giữ nguyên lợi ích hiện tại của nó. Đôi khi việc có một đối tượng nằm trong một khoảng giá cụ thể quan trọng hơn, vì bạn biết đó là mức mà người chơi có thể chi trả khi đặt chân tới thị trấn bán món đồ đó. Đôi khi bạn chỉ đơn giản là có một hiệu ứng cực kỳ hay muốn đưa vào game và không muốn đụng chạm vào nó. Hãy xác định xem bạn muốn giữ nguyên thứ nào… rồi thay đổi thứ *còn lại*.

[28] Đôi khi, thường là lúc bạn đang làm việc ở những giới hạn cực đoan của hệ thống, bạn không có quyền lựa chọn. Ví dụ, nếu bạn có một đối tượng vốn đã miễn phí, bạn không thể giảm chi phí thêm được nữa, nên rất có thể bạn đã gặp phải một hiệu ứng quá yếu ở *bất kỳ* mức giá nào. Giảm chi phí thêm là bất khả thi, nên bạn không còn lựa chọn nào khác: bạn bắt buộc phải tăng lợi ích. Chúng ta có một thuật ngữ riêng cho trường hợp này: ta nói đối tượng đó **quá yếu** (underpowered), tức là cụ thể mức lợi ích (chứ không phải chi phí) cần phải được điều chỉnh.

[29] Tương tự, một số đối tượng đơn giản là quá mạnh để tồn tại trong game ở *bất kỳ* mức giá nào. Nếu một đối tượng có hiệu ứng tự động “tôi thắng / bạn thua”, nó sẽ phải có mức chi phí cao đến mức về cơ bản là không thể sở hữu được. Trong những trường hợp như vậy, ta nói nó **quá mạnh** (overpowered), tức là phải giảm mức lợi ích xuống (và chỉ đơn thuần tăng chi phí là không đủ để giải quyết vấn đề).

[30] Thi thoảng bạn cũng có thể gặp những hiệu ứng thật sự đặc thù mà rất khó thêm, bớt hay chỉnh sửa; lợi ích của nó đi liền thành một gói trọn bộ, và thứ duy nhất bạn thực sự có thể làm là điều chỉnh chi phí. Trong trường hợp này, ta có thể gọi đối tượng đó là **quá rẻ** (undercosted) nếu giá của nó quá thấp, hoặc **quá đắt** (overcosted) nếu giá của nó quá cao.

[31] Tôi định nghĩa các thuật ngữ này bởi đôi khi việc phân biệt giữa một thứ quá rẻ và một thứ quá mạnh là rất quan trọng. Trong cả hai trường hợp, đối tượng đó đều quá tốt, nhưng cách khắc phục lại khác nhau.

[32] Có một thuật ngữ tổng quát hơn dành cho một đối tượng đơn thuần là quá tốt (dù có thể điều chỉnh chi phí *hoặc* lợi ích): ta nói nó nằm **trên đường cong** (above the curve). Tương tự, một đối tượng quá yếu thì nằm **dưới đường cong** (below the curve). Vậy đường cong thì liên quan gì ở đây? Chúng ta sẽ thấy khi bước sang chủ đề tiếp theo.

[33] **Đường cong chi phí**

[34] Hãy quay lại câu hỏi lúc trước về cách quy đổi những thứ khác xa nhau như Gold, Attack Points, Magic Points, hay bất kỳ loại chỉ số hoặc kỹ năng nào khác mà ta gắn cho một đối tượng. Làm sao để so sánh trực tiếp chúng? Câu trả lời là quy tất cả về chi phí tài nguyên. Ví dụ, nếu ta biết mỗi điểm Attack cộng thêm mang lại lợi ích tuyến tính (linear) và +1 Attack tương đương 25 Gold, thì không khó để nói rằng một thanh kiếm cộng +10 Attack nên có giá 250 Gold. Với những đối tượng phức tạp hơn, hãy cộng tất cả chi phí lại (sau khi đã quy về Gold), cộng tất cả lợi ích lại (một lần nữa, quy đổi chúng sang giá trị tương đương bằng Gold), rồi so sánh. Làm sao bạn biết mỗi tài nguyên đáng giá bao nhiêu? Đó chính là thứ ta gọi là **đường cong chi phí** (cost curve).

[35] Đúng vậy, điều này có nghĩa là bạn phải liệt kê mọi hiệu ứng có thể có trong game, dù là chi phí hay lợi ích, và tìm ra giá trị tương đối của tất cả những thứ đó. Đúng là lúc đầu tốn rất nhiều công sức. Nhưng mặt tích cực là một khi bạn đã có thông tin này về game của mình, việc tạo ra nội dung mới được cân bằng trở nên khá dễ dàng: chỉ cần đưa mọi thứ vào công thức của bạn và bạn gần như có thể đảm bảo rằng nếu các con số khớp nhau thì nó cân bằng.

[36] **Tạo đường cong chi phí**

[37] Bước đầu tiên – cũng là lý do người ta gọi nó là “đường cong chi phí” chứ không phải “bảng chi phí”, “biểu đồ chi phí” hay “sổ kế toán ghi sổ kép chi phí” – là bạn cần tìm ra mối quan hệ giữa chi phí tài nguyên tăng dần và lợi ích tăng dần. Sau đó, bạn cần xác định tất cả các hiệu ứng trong game (tích cực lẫn tiêu cực) liên hệ thế nào với chi phí tài nguyên trung tâm của bạn. Thường thì không có bước nào trong hai bước này là hiển nhiên cả.

[38] *Xác định mối quan hệ giữa chi phí và lợi ích*

[39] Hai thứ này có thể tăng theo tỉ lệ tuyến tính: +1 chi phí nghĩa là +1 lợi ích. Mối quan hệ này khá hiếm.

[40] Chi phí có thể nằm trên một đường cong tăng dần, nơi mỗi đơn vị lợi ích cộng thêm lại tốn nhiều chi phí hơn đơn vị trước đó, khiến các mức tăng dần ngày càng đắt đỏ hơn khi bạn mạnh lên. Chẳng hạn, bạn sẽ thấy điều này rất nhiều trong các game RPG. Lượng tiền tệ bạn nhận được từ việc khám phá hoặc các trận chiến tăng dần theo thời gian. Hệ quả là nếu bạn kiếm được lượng Gold mỗi trận nhiều hơn gấp đôi so với trước kia, thì ngay cả khi một bộ giáp mới đắt gấp đôi bộ cũ, thực tế bạn lại mất *ít* thời gian hơn để kiếm đủ Gold mà nâng cấp. Ngoài ra, nhà thiết kế cũng có thể muốn giữ các mức tăng dần vì những lý do thiết kế khác, chẳng hạn để tạo ra những lựa chọn thú vị hơn. Ví dụ, nếu mọi lần tăng chỉ số đều có chi phí như nhau, thì quyết định hiển nhiên thường là dồn hết Gold vào việc tăng một hoặc hai chỉ số quan trọng nhất và mặc kệ phần còn lại; nhưng nếu mỗi điểm cộng thêm vào một chỉ số lại ngày càng đắt hơn, người chơi có thể sẽ cân nhắc khám phá các lựa chọn khác. Dù vì lý do nào, bạn cũng có thể thấy một đường cong tăng dần – chẳng hạn đường cong tam giác (triangular) hoặc luỹ thừa (exponential) – nơi một thứ tốt gấp đôi thực chất lại đắt hơn gấp đôi rất nhiều.

[41] Ngược lại, một số game lại đặt chi phí trên một đường cong giảm dần. Chẳng hạn, trong một vài game chiến thuật theo lượt, việc tích trữ tài nguyên có một chi phí cơ hội (opportunity cost). Trong ngắn hạn, những người khác đều đang mua sắm và củng cố vị thế của họ, và nếu bạn không mua sắm để theo kịp, bạn có thể bị bỏ lại phía sau không cách nào gượng dậy nổi. Điều này đặc biệt đúng trong những game giới hạn số lượng đồ có thể mua: chờ quá lâu mới mua công trình yêu thích trong *Puerto Rico* thì người khác có thể mua mất trước; hay chờ quá lâu mới xây khu định cư mới trong *Settlers of Catan* thì bạn có thể thấy người khác đã xây chiếm hết những vị trí đẹp nhất rồi. Trong những trường hợp thế này, nếu nhà thiết kế muốn việc tích trữ tài nguyên là một chiến lược khả thi, họ phải tính đến chi phí cơ hội đó bằng cách làm cho một thứ đắt gấp đôi phải tốt *hơn* gấp đôi.

[42] Một số game có các đường cong tuỳ chỉnh không tuân theo một công thức hay mối quan hệ đơn lẻ, đơn giản nào. Ví dụ, trong *Magic: the Gathering*, tài nguyên chính của bạn là Mana và nhìn chung bạn bị giới hạn chỉ được đánh một lá tạo Mana mỗi lượt. Nếu một phần ba bộ bài của bạn là các lá tạo Mana, bạn sẽ rút được (tính trung bình) một lá tạo Mana sau mỗi ba lượt rút bài. Vì bài khởi đầu của bạn có 7 lá và thông thường bạn rút một lá mỗi lượt, điều này có nghĩa là người chơi thường sẽ có thêm một Mana mỗi lượt trong bốn lượt đầu tiên, rồi sau đó cứ *ba* lượt mới có thêm một Mana. Do vậy, ta có thể kỳ vọng sẽ thấy một bước ngoặt trên đường cong chi phí ở khoảng mốc năm Mana, nơi đột nhiên mỗi điểm Mana cộng thêm đáng giá hơn rất nhiều, và điều này lý giải vì sao một số lá bài đắt đỏ hơn lại có những hiệu ứng gameplay khủng khiếp đến vậy.

[43] Trong một số game, bất kỳ loại đường cong chi phí nào cũng đều có khả năng cân bằng, nhưng các loại đường cong khác nhau sẽ tạo ra những hệ quả khác nhau. Ví dụ, trong một game thẻ bài sưu tầm điển hình, người chơi nhận thêm tài nguyên mới với tốc độ không đổi xuyên suốt ván đấu. Nếu game có đường cong chi phí tăng dần, nơi chi phí cao hơn mang lại mức tăng ngày càng nhỏ, nó sẽ dồn rất nhiều trọng tâm vào đầu game: các lá bài rẻ mạnh *gần như* ngang ngửa các lá đắt hơn, vì thế tung ra thật nhiều lực lượng sớm sẽ tạo lợi thế hơn so với việc chờ đến sau mới tung ra những thứ chỉ nhỉnh hơn một chút. Ngược lại, nếu bạn dùng đường cong chi phí giảm dần, nơi đồ rẻ rất yếu còn đồ đắt cực kỳ mạnh, điều này lại đặt trọng tâm vào cuối game, nơi những quân bài siêu khủng thống trị. Bạn cũng có thể có một đường cong tuỳ chỉnh với những bước nhảy vọt hoặc thay đổi đột ngột ở các ngưỡng nhất định, nhằm dẫn dắt diễn biến của game thành các giai đoạn đầu game, giữa game và cuối game rõ rệt. Không có lựa chọn nào trong số này là “đúng” hay “sai” một cách tuyệt đối cả. Tất cả đều phụ thuộc vào mục tiêu thiết kế của bạn, đặc biệt là thời lượng game mong muốn, số lượt chơi và nhịp chảy tổng thể của gameplay.

[44] Dù sao đi nữa, đây là một trong những nhiệm vụ quan trọng nhất của bạn khi cân bằng các hệ thống bắc cầu: tìm ra bản chất chính xác của đường cong chi phí, dưới dạng một quan hệ số học (numeric relationship) giữa chi phí và lợi ích.

[45] *Xác định các chi phí và lợi ích cơ bản*

[46] Bước tiếp theo để tạo ra một đường cong chi phí là lập danh sách đầy đủ tất cả các chi phí và lợi ích trong game của bạn. Sau đó, bắt đầu từ những yếu tố phổ biến được dùng nhiều, hãy xác định những đối tượng chỉ làm duy nhất một việc và không làm gì khác. Từ đó, hãy thử tìm ra xem duy nhất một việc đó đáng giá bao nhiêu. (Nếu bạn chưa chắc chắn về bản chất toán học chính xác của đường cong chi phí, làm như thế này nhiều khả năng sẽ giúp bạn nhận ra.)
