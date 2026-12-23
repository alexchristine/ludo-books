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

[47] Một khi bạn đã tìm ra giá trị của một vài chi phí và lợi ích cơ bản, hãy bắt đầu kết hợp chúng lại. Có thể bạn đã biết chi phí cho một phép thuật tăng sát thương là bao nhiêu, và chi phí cho một phép thuật tăng phòng thủ là bao nhiêu. Vậy còn một phép thuật mang lại cả hai mức tăng đó cùng một lúc thì sao? Trong một số game, chi phí cho một hiệu ứng kết hợp sẽ *cao hơn* tổng chi phí riêng lẻ của chúng, vì bạn nhận được nhiều lợi ích chỉ với một hành động duy nhất. Trong những game khác, chi phí kết hợp lại *thấp hơn* tổng chi phí riêng lẻ, vì cả hai lợi ích không phải lúc nào cũng hữu dụng khi đi chung với nhau hoặc có thể chỉ hữu ích tuỳ tình huống. Ở những game khác nữa, chi phí kết hợp bằng đúng tổng các chi phí riêng lẻ. Với game của bạn, hãy cảm nhận xem các hiệu ứng khác nhau kết hợp với nhau ra sao và điều đó ảnh hưởng thế nào đến chi phí tương đối của chúng. Một khi bạn biết cách định giá hầu hết các hiệu ứng cơ bản trong game *và* biết cách kết hợp chúng, bạn sẽ có rất nhiều sức mạnh trong tay. Từ đó, hãy tiếp tục xác định chi phí của những thứ mới, từng cái một.

[48] Đến một lúc nào đó, bạn cũng sẽ bắt đầu xác định các chi phí phi tài nguyên (những bất lợi và giới hạn) để xem chúng có giá trị chi phí là bao nhiêu. Hãy tiếp cận chúng theo đúng cách tương tự: cô lập một hoặc nhiều đối tượng mà bạn đã biết chi phí và lợi ích dạng số của mọi thứ *ngoại trừ* một thứ duy nhất, sau đó dùng số học cơ bản (hoặc đại số, nếu bạn thích) để tìm ra con số còn thiếu.

[49] Một thứ nữa mà sớm muộn bạn cũng sẽ cần xem xét là những lợi ích hoặc chi phí có gắn thêm các giới hạn chồng lên chúng. Nếu một lợi ích chỉ phát huy tác dụng một nửa số lần do phải tung đồng xu mỗi khi bạn định dùng, thì chi phí của nó có thực sự bằng một nửa so với khi nó luôn có tác dụng không, hay là nhiều hơn hoặc ít hơn một nửa? Nếu một lợi ích đòi hỏi bạn đáp ứng những điều kiện đi kèm chi phí cơ hội bổ sung (“bạn chỉ có thể dùng kỹ năng này nếu tổ đội của bạn không có Rogue nào”), thì sự đánh đổi đó đáng giá bao nhiêu xét về mức độ bù trừ cho lợi ích kia?

[50] **Một ví dụ: Đường cong chi phí trong thực tế**

[51] Để xem phương pháp này vận hành thế nào trong thực tế, tôi sẽ thực hiện một vài phân tích để suy ra một phần đường cong chi phí cho *Magic 2011*, bộ bài mới vừa được giới thiệu gần đây của *Magic: the Gathering*. Lý do tôi chọn game này là vì các game CCG nằm trong số những game phức tạp nhất để cân bằng theo hướng này – một bộ bài cơ bản hoặc bản mở rộng thông thường có thể có hàng trăm lá bài cần được cân bằng riêng lẻ – nên nếu chúng ta có thể phân tích *Magic*, ta có thể áp dụng cách này cho hầu như mọi game khác. Lưu ý rằng vì yêu cầu phân tích, chúng ta sẽ chạm tới vùng tiết lộ trước (spoiler), nên nếu bạn chưa xem bộ bài này và đang chờ ngày phát hành chính thức, hãy coi đây là lời cảnh báo spoiler dành cho bạn.

[52] Để thuận tiện, chúng ta sẽ xem xét cụ thể các lá bài Creature, vì đây là loại bài dễ chuẩn hoá và so sánh trực tiếp nhất: mọi Creature đều có chi phí Mana (đây là tài nguyên chính của game), Power và Toughness, và thường có thêm một loại kỹ năng đặc biệt nào đó. Các loại bài khác thường chỉ có những hiệu ứng đặc biệt, độc nhất và không dễ đem ra so sánh.

[53] Với những bạn chưa từng chơi *Magic* trước đây, điều đó hoàn toàn ổn với mục đích của chúng ta. Như bạn sẽ thấy, bạn không cần hiểu nhiều về luật chơi để theo dõi phần phân tích này. Ví dụ, nếu tôi nói với bạn rằng kỹ năng Flying mang lại lợi ích tương đương 1 mana, bạn không cần biết (hay quan tâm) Flying là gì hoặc nó làm gì; tất cả những gì bạn cần biết là nếu thêm Flying vào một Creature, chi phí mana nên tăng thêm 1. Nếu bạn bắt gặp bất kỳ thuật ngữ chuyên môn nào mà mình không nhận ra, cứ mặc định là bạn không cần biết nó. Còn với một vài phần ít ỏi của game mà bạn *thực sự* cần biết, tôi sẽ giải thích dần trong quá trình phân tích.

[54] Hãy bắt đầu bằng việc tìm ra đường cong chi phí cơ bản. Để làm vậy, trước hết chúng ta xem xét những Creature cơ bản nhất: những lá hoàn toàn không có kỹ năng đặc biệt nào, chỉ có chi phí Mana, Power và Toughness. Trong số 116 Creature của bộ bài, có 11 lá thuộc nhóm này (tôi sẽ tạm bỏ qua các Artifact Creature lúc này, vì chúng có thêm những yếu tố cân nhắc riêng về metagame).

[55] Trước khi đi tiếp, có một điều bạn nên hiểu về chi phí Mana là có năm màu Mana: Trắng (W), Xanh lá (G), Đỏ (R), Đen (B) và Xanh dương (U). Thực ra còn có một “loại” thứ sáu gọi là *không màu* (colorless), nghĩa là bất kỳ màu nào bạn muốn. Do đó, một lá có chi phí “G4” nghĩa là năm mana, trong đó một mana bắt buộc phải là Xanh lá, còn bốn mana kia có thể là bất kỳ màu nào (Xanh lá hoặc màu khác). Chúng ta có thể kỳ vọng rằng Mana có màu sẽ có chi phí cao hơn mana không màu, vì nó gò bó hơn.

[56] Dưới đây là các Creature không có kỹ năng đặc biệt:

- [57] W, 2/1 (tức là chi phí một mana Trắng, Power là 2, Toughness là 1)
- [58] W4, 3/5
- [59] W1, 2/2
- [60] U4, 2/5
- [61] U1, 1/3
- [62] B2, 3/2
- [63] B3, 4/2
- [64] R3, 3/3
- [65] R1, 2/1
- [66] G1, 2/2
- [67] G4, 5/4

[68] Nhìn vào những Creature nhỏ nhất, ta lập tức gặp phải một vấn đề với ba Creature sau (tôi lược bỏ tên bài, vì tên không liên quan gì đến việc cân bằng):

- [69] W, 2/1
- [70] R1, 2/1
- [71] G1, 2/2

[72] Rõ ràng không phải mọi màu đều bình đẳng như nhau: bạn có thể có một Creature 2/1 với giá W (một mana) hoặc R1 (hai mana), vậy nên một Creature tương đương ở màu Trắng rẻ hơn ở màu Đỏ. Tương tự, R1 cho bạn một Creature 2/1, nhưng G1 với chi phí tương đương lại cho bạn một Creature 2/2, nên ở màu Xanh lá bạn nhận được Creature mạnh hơn so với màu Đỏ. Điều này làm phức tạp thêm phần phân tích của chúng ta, vì ta không thể đánh đồng các màu khác nhau. Hay đúng hơn là ta *có thể*, nhưng chỉ khi giả định rằng các nhà thiết kế game đã mắc vài sai lầm về cân bằng. (Đó chính là cái khó khi suy ra đường cong chi phí của một game có sẵn: nếu sự cân bằng không hoàn hảo – và nó *không bao giờ* hoàn hảo – thì phép tính của bạn có thể hơi lệch trừ phi bạn chừa một khoảng dung sai.) Dù thế nào đi nữa, điều đó có nghĩa là ta không thể giả định mọi Creature đều được cân bằng trên cùng một đường cong.

[73] Thực tế thì tôi đoán các nhà thiết kế cố tình làm vậy để tạo lợi thế về Creature cho một số màu, nhằm bù đắp cho việc chúng có ít khả năng hơn ở những mảng khác. Chẳng hạn, Xanh lá là màu khét tiếng vì có những Creature cực khủng nhưng chẳng có mấy thứ khác, nên việc cho nó một mức giá ưu đãi cũng hoàn toàn công bằng vì lối chơi của nó quá đơn điệu. Đỏ và Xanh dương lại có rất nhiều phép thuật hay ho, nên hợp lý là Creature của chúng sẽ bị làm yếu hơn một chút.

[74] Dù vậy, ta vẫn có thể nhận ra một vài quy luật ở đây chỉ bằng cách so sánh trong nội bộ từng màu:

- [75] W, 2/1
- [76] W1, 2/2
- [77] B2, 3/2
- [78] B3, 4/2

[79] So sánh các Creature Trắng, thêm 1 mana không màu tương đương với thêm +1 Toughness. So sánh các Creature Đen, thêm 1 mana không màu tương đương với thêm +1 Power. Khi đó ta có thể đoán rằng 1 mana không màu (chi phí) = 1 Power (lợi ích) = 1 Toughness (lợi ích).

[80] Chúng ta cũng có thể xem xét các Creature tương tự giữa các màu khác nhau để đưa ra phỏng đoán:

- [81] W, 2/1
- [82] R1, 2/1
- [83] W4, 3/5
- [84] U4, 2/5

[85] Từ những phép so sánh này, ta có thể đoán rằng Đỏ và Xanh dương dường như có một “chi phí” cố hữu là -1 Power hoặc -1 Toughness so với Trắng, Đen và Xanh lá.

[86] Liệu đường cong chi phí có tuyến tính, tức là +1 lợi ích cho mỗi mana có màu tăng thêm không? Có vẻ là vậy cho đến một ngưỡng nhất định, nhưng dường như có một bước nhảy ở khoảng 4 hoặc 5 mana:

- [87] W, 2/1 (3 Power/Toughness cho W)
- [88] W4, 3/5 (thêm 5 Power/Toughness cho 4 mana không màu cộng thêm)
- [89] G1, 2/2 (4 Power/Toughness cho G1)
- [90] G4, 5/4 (thêm 5 Power/Toughness cho 3 mana không màu cộng thêm)

[91] Như đã dự đoán trước đó, có thể có một bước tăng chi phí bổ sung ở mốc 5 mana, vì việc đưa được mana thứ năm lên bàn khó hơn so với bốn mana đầu tiên. Xanh lá dường như nhận được mức cộng thêm lớn hơn so với Trắng.

[92] Từ tất cả những bước phân tích này, ta có thể đưa ra phỏng đoán đầu tiên về đường cong chi phí. Vì có một mối quan hệ tuyến tính rõ ràng giữa mana không màu và phần Power/Toughness tăng thêm, chúng ta sẽ chọn mana không màu làm tài nguyên chính, trong đó mỗi điểm mana không màu đại diện cho chi phí số học là 1. Ta biết rằng mỗi điểm Power và Toughness mang lại một lợi ích tương ứng là 1.

[93] Lá bài cơ bản nhất của chúng ta, W cho 2/1, cho thấy tổng cộng 3 lợi ích (2 Power, 1 Toughness). Ta có thể suy ra rằng W hẳn phải có chi phí là 3. Hoặc, vận dụng một chút hiểu biết về game, thay vào đó ta có thể đoán rằng W có chi phí là 2, và *tất cả* các lá bài đều có một chi phí mặc định là 1 chỉ riêng vì sự tồn tại của nó – lá bài chiếm một chỗ trên tay và trong bộ bài của bạn, nên ít nhất nó cũng phải làm được *điều gì đó* hữu ích, ngay cả khi chi phí mana của nó bằng không, để biện minh cho sự tồn tại của mình.

[94] Cho đến lúc này, đường cong chi phí của chúng ta trông như sau:

- [95] Chi phí 0 mang lại lợi ích bằng 1.
- [96] Tổng chi phí mana tăng lên mang lại lợi ích tuyến tính, cho đến mốc 4 mana.
- [97] Điểm mana thứ năm mang lại lợi ích gấp đôi (gấp ba đối với Xanh lá), có lẽ để bù đắp cho độ khó khi đưa được mana thứ năm đó lên bàn.

[98] Các chi phí của chúng ta gồm:

- [99] Chi phí nền = 1 (bắt đầu từ mức này, chỉ riêng cho việc tồn tại)
- [100] Mỗi mana không màu = 1
- [101] Mỗi mana có màu = 2
- [102] Tổng chi phí mana từ 5 trở lên = +1 (hoặc +2 đối với các Creature Xanh lá)

[103] Các lợi ích của chúng ta gồm:

- [104] +1 Power hoặc +1 Toughness = 1
- [105] Là một Creature Đỏ hoặc Xanh dương = 1 (dường như đây là một dạng đặc quyền về metagame).

[106] Chúng ta chưa có đủ dữ liệu để biết liệu điều này có chính xác không. Có thể tồn tại những bộ số liệu chi phí và lợi ích hợp lệ khác cũng khớp với các quan sát của ta. Nhưng nếu những con số này chính xác, ta đã có thể thiết kế ngay một vài lá bài mới rồi.

[107] Một Creature Xanh dương 4/3 sẽ có chi phí bao nhiêu? Lợi ích là 1 (Xanh dương) + 4 (Power) + 3 (Toughness) = 8. Chi phí nền của ta là 1, mana có màu đầu tiên (U) là 2, và nếu thêm bốn mana không màu thì tốn thêm 4… nhưng điều đó cũng khiến tổng chi phí mana đạt mức 5, qua đó cộng thêm +1 vào chi phí để đạt tổng là 8. Vì vậy ta kỳ vọng chi phí sẽ là U4.

[108] Một Creature Xanh lá 4/1 sẽ có chi phí bao nhiêu? Lợi ích là 5 (4 Power + 1 Toughness). Chi phí mana là G2 sẽ tạo ra mức chi phí bằng 5 (1 làm chi phí nền, 2 cho mana màu G, và 2 cho phần mana không màu).

[109] Vậy nếu tôi đề xuất lá bài này thì sao: W3 cho một Creature 1/4. Lá đó có cân bằng không? Ta có thể cộng lại: chi phí là 1 (chi phí nền) + 2 (W) + 3 (không màu) = 6. Lợi ích là 1 (Power) + 4 (Toughness) = 5. Như vậy Creature này nằm dưới đường cong đúng 1 điểm, và có thể được cân bằng bằng cách giảm chi phí xuống W2 hoặc tăng chỉ số lên 2/4 hay 1/5.

[110] Vậy là bạn có thể thấy chỉ với một lượng thông tin nhỏ, ta đã làm được rất nhiều thứ, nhưng cũng thấy rõ giới hạn của mình: ta chưa biết chuyện gì xảy ra khi có nhiều mana có màu, ta chưa biết chuyện gì xảy ra khi tổng mana vượt quá 5 (hoặc thấp hơn 1), và ta chưa biết cách định giá bất kỳ kỹ năng đặc biệt nào. Ta có thể đoán mò dựa trên trực giác về game, nhưng trước hết hãy xem xét thêm một số Creature nữa. Cụ thể, trong bộ bài này có 18 lá bài Creature chỉ sở hữu các kỹ năng đặc biệt tiêu chuẩn:

- [111] W3, 3/2, Flying
- [112] WW3, 5/5, Flying, First Strike, Lifelink, Protection from Demons and Dragons
- [113] WW2, 2/3, Flying, First Strike
- [114] WW3, 4/4, Flying, Vigilance
- [115] W1, 2/1, Flying
- [116] WW, 2/2, First Strike, Protection from Black
- [117] W2, 2/2, Flying
- [118] U3, 2/4, Flying
- [119] BB, 2/2, First Strike, Protection from White
- [120] B2, 2/2, Swampwalk
- [121] B1, 2/1, Lifelink
- [122] R3, 3/2, Haste
- [123] GG5, 7/7, Trample
- [124] GG, 3/2, Trample
- [125] G3, 2/4, Reach
- [126] GG3, 3/5, Deathtouch
- [127] G, 0/3, Defender, Reach
- [128] GG4, 6/4, Trample

[129] Chúng ta tiếp tục từ đây như thế nào? Những mục tiêu dễ nhất là các lá chỉ có một kỹ năng duy nhất, chẳng hạn tất cả các lá Trắng chỉ có Flying. Nhìn vào toàn bộ số đó có thể thấy khá rõ rằng Flying mang lại lợi ích ngang với +1 Power hoặc +1 Toughness, tức là theo phép tính của chúng ta, nó có lợi ích bằng 1.

[130] Ta cũng có thể thực hiện vài phép so sánh trực tiếp với danh sách các Creature không có kỹ năng ở trước đó để suy ra lợi ích của một số kỹ năng đặc biệt:

- [131] B2, 3/2
- [132] B2, 2/2, Swampwalk
- [133] R3, 3/3
- [134] R3, 3/2, Haste

[135] Swampwalk và Haste (dù *chúng* là cái gì đi nữa) cũng có lợi ích bằng 1. Và từ lá B1, 2/1, Lifelink cùng phép tính sẵn có của mình, ta có thể đoán rằng Lifelink cũng có lợi ích bằng 1.

[136] Chúng ta bắt gặp một điều khá thú vị khi xem xét một số Creature Đỏ và Xanh dương ở mốc 4 mana. Hãy so sánh các lá sau:

- [137] W3, 3/2, Flying
- [138] W4, 3/5 (tăng thêm +1 chi phí nhưng tăng +2 lợi ích, do vượt qua ngưỡng 5 mana)
- [139] U3, 2/4 Flying (tổng chi phí giống hệt lá W3 nhưng lợi ích lại +1… ở màu Xanh dương ư?)
- [140] R3, 3/3 (tổng chi phí và lợi ích giống hệt lá W3, nhưng lại là màu Đỏ ư?)

[141] Có vẻ như Đỏ và Xanh dương nhận được phần thưởng cộng thêm cho mana chi phí cao ngay ở ngưỡng 4 mana thay vì 5 mana. Ngoài ra, Flying có thể rẻ hơn đối với Xanh dương so với Trắng… nhưng xét việc ở đây nó trông như có chi phí bằng *không*, thay vào đó ta có thể đoán rằng Creature U3 hơi nằm trên đường cong một chút.

[142] Ta lại thấy một phép so sánh kỳ lạ khác ở màu Xanh lá:

- [143] G3, 2/4, Reach (chi phí bằng 6, lợi ích bằng 6+Reach?)
- [144] G4, 5/4 (chi phí bằng 8, lợi ích bằng 9?)

[145] Thoạt nhìn, cả hai lá này dường như đều nằm trên đường cong 1 điểm. Mặt khác, vì phần cộng thêm này có vẻ nhất quán, có thể đây là chủ ý của nhà thiết kế. Ta có thể đoán rằng Xanh lá nhận được mức cộng thêm chi phí cao không chỉ ở mốc tổng 5 mana, mà *còn* ở mốc tổng 4 mana, với giả định rằng Reach (giống như các kỹ năng khác ta đã thấy) có lợi ích bằng 1. (Thực tế, nếu bạn biết về game này, Reach chỉ mang lại một phần lợi ích của Flying chứ không phải phần còn lại, nên đáng lẽ nó chỉ nên mang lại khoảng một nửa lợi ích của Flying. Tiếc là *Magic* không có chi phí nửa mana trong luật chơi tiêu chuẩn, nên lá G3 tội nghiệp này có lẽ đã chịu số phận hoặc hơi nằm trên, hoặc hơi nằm dưới đường cong.)

[146] Để tiện phân tích, hãy tạm giả sử lợi ích của Reach là 1 (hoặc ít nhất là các nhà thiết kế ban đầu dự định mức lợi ích của nó là như vậy và cân bằng các lá bài theo đó). Khi ấy, ta có thể xem xét lá bài này để tìm hiểu về kỹ năng đặc biệt Defender:

- [147] G, 0/3, Defender, Reach

[148] Chi phí là 1 (chi phí nền) + 2 (mana G) = 3. Lợi ích là 3 (Toughness) + 1 (Reach) + ? (Defender). Từ đây, có vẻ Defender sẽ phải có lợi ích là *âm* 1 thì lá bài mới cân bằng. Chuyện gì đang xảy ra vậy?

[149] Nếu bạn từng chơi *Magic*, điều này hoàn toàn hợp lý. Defender nghe có vẻ giống một kỹ năng đặc biệt, nhưng thực chất nó là một giới hạn: nó có nghĩa là lá bài không được phép tấn công. Vì thế ta có thể xem nó là một *chi phí* cộng thêm bằng 1 (thay vì lợi ích bằng -1), và thế là phép tính khớp hoàn toàn.

[150] Chúng ta đã rút ra được rất nhiều điều, nhưng vẫn còn một số thứ hiện nằm ngoài tầm tay. Chúng ta rất muốn biết chuyện gì xảy ra khi có mana có màu thứ hai (nó có cộng thêm +2 chi phí giống như cái đầu tiên không?), và cũng muốn biết chuyện gì xảy ra khi lên tới tổng 6 hoặc 7 mana (liệu có thêm các khoản điều chỉnh cộng thêm cho “chi phí cao” nữa không?). Tuy ta có rất nhiều lá bài có hai mana có màu trong chi phí, cùng vài Creature Xanh lá chi phí cao, tất cả những lá này *cũng* có ít nhất một kỹ năng đặc biệt khác mà ta chưa định giá. Ta không thể suy ra chi phí và lợi ích cho một thứ khi có quá nhiều ẩn số; ví dụ, ngay cả khi ta tìm ra đúng *tổng* mức lợi ích cho Creature GG4 của mình, ta cũng sẽ không biết bao nhiêu phần trong lợi ích đó đến từ chi phí mana Xanh lá thứ hai, bao nhiêu phần đến từ việc có tổng 6 mana, và bao nhiêu phần đến từ kỹ năng Trample của nó. Điều đó có nghĩa là ta bị tắc đường rồi sao? May thay, chúng ta vẫn có vài cách để đi tiếp.

[151] Một mẹo nhỏ là tìm hai lá bài giống hệt nhau, *ngoại trừ* đúng một điểm. Hai lá bài đó có thể chứa nhiều yếu tố ta chưa biết, nhưng nếu ta cô lập được chỉ một *điểm khác biệt* duy nhất thì ta vẫn có thể rút ra được điều gì đó. Chẳng hạn, hãy nhìn vào hai lá bài này:

- [152] GG4, 6/4, Trample
- [153] GG5, 7/7, Trample

[154] Ta chưa biết chi phí của GG4 hay GG5, và cũng chưa biết lợi ích của Trample, nhưng ta *có thể* thấy rằng việc thêm một mana không màu để nâng tổng từ 6 lên 7 mang lại cho ta mức lợi ích Power+Toughness bằng 4. Đạt tới tổng chi phí bằng 7 hẳn phải rất khó khăn!

[155] Ta cũng có thể xem xét hai lá bài có cùng chi phí mana dưới đây:

- [156] WW3, 5/5, Flying, First Strike, Lifelink, Protection from Demons and Dragons
- [157] WW3, 4/4, Flying, Vigilance

[158] Từ đây ta có thể đoán rằng Vigilance đáng giá bằng +1 Power, +1 Toughness, First Strike, Lifelink và kỹ năng Protection cộng lại, biến Vigilance thành một kỹ năng đặc biệt cực kỳ bá đạo với lợi ích ít nhất bằng 4. Hoặc, nếu hiểu game và nhận ra Vigilance vốn chẳng mạnh *đến mức đó*, ta có thể thấy rằng Creature 5/5 nằm trên đường cong một cách đáng kể so với lá 4/4.

[159] Ta vẫn chưa biết hai mana có màu tốn bao nhiêu chi phí, nên hãy dùng một mẹo khác: đưa ra một phỏng đoán có cơ sở, rồi kiểm chứng nó bằng cách thử và sai. Làm ví dụ, hãy xét Creature này:

- [160] GG, 3/2, Trample

[161] Ta biết lợi ích của Power và Toughness là 5, và vì hầu hết các kỹ năng một từ khác (Flying, Haste, Swampwalk, Lifelink) đều có lợi ích bằng 1, ta có thể đoán rằng Trample cũng có lợi ích bằng 1, cho tổng lợi ích là 6. Nếu điều đó đúng, ta biết chi phí đã có 1 (chi phí nền) + 2 (G đầu tiên), vậy nên G thứ hai hẳn phải tốn 3. Về mặt trực giác, điều này cũng hợp lý: đòi hỏi hai mana có màu đặt ra nhiều giới hạn hơn cho bộ bài của bạn so với chỉ một mana.

[162] Ta có thể nhìn vấn đề theo một cách khác, bằng việc so sánh hai Creature tương tự nhau:

- [163] G1, 2/2
- [164] GG, 3/2, Trample

[165] Chênh lệch chi phí giữa G1 và GG chính là chênh lệch giữa chi phí bằng 1 (không màu) và chi phí của G thứ hai. Chênh lệch lợi ích là 1 (cho phần Power tăng thêm) + 1 (cho Trample, theo phỏng đoán của ta). Điều này có nghĩa là G thứ hai có chi phí cao hơn 2 so với một mana không màu, tức là có chi phí bằng 3.

[166] Tuy vậy, ta vẫn chưa chắc chắn. Biết đâu Creature GG kia nằm trên đường cong, hoặc biết đâu Xanh lá lại có *thêm một* ưu đãi Creature nữa mà ta chưa từng bắt gặp. Hãy xem các Creature Trắng có hai mana có màu để kiểm tra xem quy luật này có còn đúng không:

- [167] WW, 2/2, First Strike, Protection from Black
- [168] WW2, 2/3, Flying, First Strike
- [169] WW3, 4/4, Flying, Vigilance

[170] Giả sử Protection from Black, First Strike và Vigilance mỗi kỹ năng đều có lợi ích +1 (tương tự các kỹ năng đặc biệt khác), thì phần lớn những lá này trông đều nằm đúng trên đường cong. WW có chi phí kỳ vọng là 6; 2/2, First Strike, Protection from Black có vẻ mang lại lợi ích bằng 6. WW3 có chi phí là 10 (nhớ cộng thêm +1 vì có tổng năm mana); 4/4, Flying, Vigilance nhiều khả năng cũng là 10.

[171] Phép tính không khớp lắm với WW2 (chi phí bằng 8); lợi ích của 2/3, Flying và First Strike cộng lại chỉ được 7. Vì vậy, lá bài này có thể đang nằm dưới đường cong 1 điểm.

[172] Sau khi đã xác nhận mana có màu thứ hai nhiều khả năng có chi phí là +3, ta có thể quay lại màu Xanh lá để tìm hiểu kỹ năng Trample này. GG, 3/2, Trample quả thực cho ta lợi ích bằng 1 đối với Trample, đúng như ta đã đoán trước đó.

[173] Giờ ta đã biết về Trample và mana có màu thứ hai, ta có thể xem xét lại các Creature GG4 và GG5 của mình để tìm ra chính xác chuyện gì đang diễn ra ở mốc tổng sáu hoặc bảy mana. Trước hết hãy nhìn vào GG4, 6/4, Trample. Lá này có tổng lợi ích là 11. Các phần chi phí mà ta đã biết gồm: 1 (chi phí nền) + 2 (G đầu tiên) + 3 (G thứ hai) + 4 (không màu) + 1 (trên 4 mana) + 1 (trên 5 mana) = 12, nên không những điểm mana thứ sáu dường như chẳng mang lại lợi ích cộng thêm nào mà ta còn đang nằm dưới đường cong rồi. (Hoặc là vậy, hoặc Trample đáng giá hơn khi bạn có Power/Toughness thật cao, bởi ta chưa xét tới sự kết hợp giữa các kỹ năng.)

[174] Hãy so sánh với GG5, 7/7, Trample. Lá này có lợi ích là 15. Các chi phí đã biết là 1 (chi phí nền) + 2 (G đầu tiên) + 3 (G thứ hai) + 5 (không màu) + 1 (trên 4 mana) + 1 (trên 5 mana) = 13, nên việc đi từ tổng năm mana lên bảy mana rõ ràng mang lại lợi ích bổ sung là +2. Khi đó ta có thể đoán rằng mức lợi ích cộng thêm là +1 cho 6 mana và thêm +1 nữa cho 7 mana, còn lá GG4 chỉ đơn giản là hơi nằm dưới đường cong một chút.

[175] Cuối cùng, ta có kỹ năng Deathtouch mà giờ ta đã có thể tính ra từ Creature GG3, 3/5, Deathtouch. Chi phí là 1 (chi phí nền) + 2 (G đầu tiên) + 3 (G thứ hai) + 3 (không màu) + 1 (trên 4 mana) + 1 (trên 5 mana) = 11. Lợi ích là 8 (Power và Toughness) + Deathtouch, điều này ngụ ý Deathtouch có lợi ích bằng 3. Con số này có vẻ cao khi tất cả các kỹ năng khác chỉ được định giá bằng 1, nhưng nếu bạn từng chơi *Magic*, bạn biết rằng Deathtouch thực sự là một kỹ năng rất mạnh, nên có lẽ con số cao đó cũng hợp lý trong trường hợp này.

[176] Từ đây, có cực kỳ nhiều việc ta có thể làm để tạo ra các Creature mới. Chỉ riêng việc đi qua phân tích này, ta đã nhận diện được vài Creature có vẻ nằm trên hoặc nằm dưới đường cong. (Tất nhiên, đây là một cách đơn giản hoá quá mức. Một số lá bài là di sản từ các bộ bài trước đó và có thể không được cân bằng theo đường cong hiện tại. Và mọi lá bài đều có những từ khoá tự thân không làm gì cả, nhưng một số lá bài khác lại tác động lên chúng, nên việc sở hữu một số từ khoá nhất định sẽ mang lại lợi ích về mặt metagame. Chẳng hạn, nếu một lá bài là Goblin, và có một lá bài cộng thưởng chiến đấu cho toàn bộ Goblin, thì đó là thứ khiến từ khoá Goblin trở nên hữu ích… vì vậy trong một số bộ bài, lá đó vẫn đáng dùng ngay cả khi xét riêng lẻ thì nó nằm dưới đường cong. Nhưng hãy nhớ rằng điều này có nghĩa là một số lá bài có thể bình thường thì quá yếu nhưng lại quá mạnh trong đúng bộ bài phù hợp, và đó là lúc cân bằng metagame bước vào cuộc chơi. Ở đây ta chỉ quan tâm tới cân bằng bắc cầu, chứ không phải cân bằng metagame, dù ta phải hiểu rằng hai thứ này thực sự có tác động qua lại lẫn nhau.)

[177] Từ điểm này, ta có thể khảo sát đại đa số các lá bài khác trong bộ bài, vì gần như tất cả chúng đều chỉ là sự kết hợp của chi phí, Power, Toughness, có thể thêm vài kỹ năng đặc biệt cơ bản mà ta đã xác định xong, và có thể thêm một kỹ năng đặc biệt tuỳ chỉnh khác. Vì ta đã biết tất cả những thứ này *ngoại trừ* các kỹ năng tuỳ chỉnh, ta có thể nhìn vào gần như bất kỳ lá bài nào để đánh giá lợi ích của kỹ năng đó (hoặc ít nhất là mức lợi ích mà nhà thiết kế ban đầu đã gán cho nó). Dù ta có thể chưa *biết chắc* lá bài nào có kỹ năng tuỳ chỉnh đang nằm trên hay dưới đường cong, ít nhất ta cũng cảm nhận được kiểu kỹ năng nào chỉ hữu ích chút đỉnh so với những kỹ năng *thực sự* hữu ích. Ta cũng có thể gắn con số cho chúng, rồi so sánh giá trị của từng kỹ năng để xem chúng có hợp lý không.

[178] **Đoán chi phí nào!**

[179] Hãy lấy một ví dụ: W1, 2/2, và nó nhận thêm +1 Power cùng +1 Toughness mỗi khi bạn hồi máu. Kỹ năng đó đáng giá bao nhiêu? Chà, chi phí là 4, lợi ích Power/Toughness là 4, vậy nghĩa là kỹ năng này được cho không – hoặc nó gần như vô giá trị, hoặc lá bài này nằm trên đường cong. Vì trong game vốn không có cách mặc định nào để hồi máu nếu không dùng những lá bài chuyên biệt cho phép làm vậy, và vì bản thân việc hồi máu thường là một hiệu ứng yếu (do nó không đưa bạn tới gần chiến thắng hơn), ta có thể đoán đây là một hiệu ứng khá nhỏ, và có lẽ lá bài được cố tình thiết kế hơi nằm trên đường cong một chút nhằm tạo lợi thế metagame cho cơ chế hồi máu vốn dĩ quá yếu.

[180] Một ví dụ khác: W4, 2/3, khi vào bàn bạn hồi 3 máu. Chi phí là 8; lợi ích Power/Toughness là 5. Điều đó có nghĩa là lợi ích hồi máu dường như đáng giá 3 (+1 chi phí cho mỗi điểm máu).

[181] Lá nữa: UU1, 2/2, khi vào bàn thì trả một Creature mục tiêu về tay chủ sở hữu của nó. Chi phí ở đây là 7; lợi ích đã biết là 5 (4 cho Power/Toughness, 1 cho việc là màu Xanh dương), vậy hiệu ứng đẩy về tay có lợi ích là 2.

[182] Và lá nữa: U1, 1/1, tap để buộc một Creature địch mục tiêu phải tấn công trong lượt này nếu có thể. Chi phí là 4, lợi ích đã biết là 3 (một lần nữa, 2 cho Power/Toughness, 1 cho Xanh dương), nên kỹ năng đặc biệt này được định giá như một lợi ích tương đối nhỏ bằng 1.

[183] Đây là một lá có bất lợi: U2, 2/3, Flying, chỉ có thể chặn các Creature có Flying. Lợi ích là 5 (Power/Toughness) + 1 (Xanh dương) + 1 (Flying) = 7. Chi phí mana là 1 (chi phí nền) + 2 (U) + 2 (không màu) = 5, cho thấy giới hạn chặn đòn này có chi phí +2. Về mặt trực giác, điều đó có vẻ sai sai, khi mà Defender (hoàn toàn không thể chặn đòn) chỉ có chi phí +1, gợi ý rằng lá bài này nhiều khả năng hơi nằm trên đường cong một chút.

[184] Một bất lợi khác: B4, 4/5, vào bàn trong trạng thái đã tap. Lợi ích là 9. Chi phí mana là 1 (chi phí nền) + 2 (B) + 4 (không màu) + 1 (trên 5 mana) = 8, vậy bất lợi bổ sung kia hẳn phải có chi phí bằng 1.

[185] Đây là một kỹ năng mạnh: BB1, 1/1, tap để tiêu diệt một Creature mục tiêu đang tap. Chi phí mana là 7. Lợi ích Power/Toughness là 2, nên kỹ năng đặc biệt này dường như có chi phí bằng 5. Con số đó trông cực kỳ cao; mặt khác, nó *đúng là* một kỹ năng rất mạnh, phối hợp combo tốt với rất nhiều lá bài khác, nên có thể cũng xứng đáng. Hoặc ta có thể lập luận rằng nó mạnh (có lẽ mang lại lợi ích 3 hoặc 4) nhưng chưa tốt *đến mức đó*, hay biết đâu nó còn mạnh hơn thế nữa (lợi ích 6 hoặc 7) dựa trên việc quan sát nó trong thực chiến và so sánh với các kỹ năng mạnh khác mà ta tìm ra trong bộ bài, nhưng ít nhất cách này cũng cho ta một con số để so sánh.

[186] Vậy đó, bạn có thể thấy đại đa số các lá bài đều có thể phân tích theo cách này, và ta có thể dùng kỹ thuật này để nắm bắt khá rõ đường cong chi phí của một game vốn dĩ khá phức tạp. Không phải mọi lá bài đều khớp với đường cong, nhưng nếu chơi game đủ lâu, bạn sẽ có cảm giác trực quan xem lá bài nào cân bằng và lá nào cảm thấy quá mạnh hay quá yếu. Bằng cách lấy những Creature “cảm thấy cân bằng” đó làm mốc chuẩn, bạn có thể đề xuất một đường cong chi phí cùng một bộ chi phí và lợi ích dạng số, rồi kiểm chứng xem những Creature ấy có thực sự nằm đúng trên đường cong hay không (và bất kỳ thứ gì bạn đánh giá bằng trực giác là quá mạnh hay quá yếu đều được phép tính của bạn chỉ ra chính xác là nằm trên hoặc nằm dưới đường cong). Dựa vào những gì bạn *đã* biết, bạn có thể đưa ra những phỏng đoán khá chuẩn về những gì mình *chưa* biết, nhằm phát hiện ra các lá bài khác (những lá bạn chưa có nhận định gì) có khả năng quá mạnh hoặc quá yếu.

[187] Thực tế, ngay cả khi bạn là người chơi chứ không phải nhà thiết kế game, bạn vẫn có thể dùng kỹ thuật này để nhận diện xem những lá bài nào có khả năng xuất hiện ở cấp độ giải đấu/thi đấu chuyên nghiệp.

[188] **Một vài nguyên tắc kinh nghiệm**

[189] Làm sao bạn biết các con số của mình có đúng không? Phần lớn việc này quy về chuyện tìm xem điều gì hiệu quả với chính game của bạn, thông qua sự kết hợp giữa trực giác của nhà thiết kế và quá trình playtest. Dù vậy, tôi vẫn có thể đưa ra một vài lời khuyên cơ bản.

[190] Thứ nhất, một lợi ích có giới hạn hay bị ràng buộc *không bao giờ* là một chi phí, và lợi ích của nó luôn *ít nhất* phải nhỉnh hơn không một chút. Nếu bạn có một thanh kiếm gây thêm sát thương lên Rắn, và trong game chỉ có một vài con Rắn ở những khu vực biệt lập, thì đó là một lợi ích rất nhỏ chứ chắc chắn không phải là một bất lợi.

[191] Thứ hai, nếu bạn cho người chơi *lựa chọn* giữa hai lợi ích, thì chi phí của sự lựa chọn đó phải *ít nhất* bằng chi phí của lợi ích đắt hơn trong hai cái. Trong trường hợp tệ nhất, lần nào người chơi cũng sẽ chọn lợi ích tốt hơn (đắt hơn), nên nó phải được định giá ít nhất ngang bằng với thứ mà người chơi sẽ chọn. Nhìn chung, nếu bạn trao cho người chơi một lựa chọn, hãy cố gắng làm cho các lựa chọn đó mang lại mức lợi ích xấp xỉ nhau; nếu đó là sự lựa chọn giữa hai thứ tốt ngang nhau, lựa chọn ấy sẽ thú vị hơn nhiều so với việc chọn giữa một hiệu ứng mạnh rõ rệt và một hiệu ứng yếu rõ rệt.

[192] Cuối cùng, đôi khi bạn buộc phải đoán mà không ở trong hoàn cảnh có thể playtest kỹ lưỡng. Có thể bạn không có ngân sách playtest lớn. Có thể nhà phát hành đang chĩa súng vào đầu bạn, bắt bạn phải phát hành *ngay lập tức*. Dù là tình huống nào, bạn đang có một thứ có thể hơi nằm trên hoặc hơi nằm dưới đường cong, và bạn buộc phải chấp nhận thiên lệch về một phía. Nếu rơi vào cảnh này, thà làm cho một đối tượng quá yếu còn hơn là làm cho nó quá mạnh. Nếu nó quá yếu, điều tệ nhất xảy ra là chẳng ai dùng nó, nhưng tất cả các đối tượng *khác* trong game vẫn còn khả dụng – điều này tuy chưa tối ưu nhưng không làm hỏng game. Ngược lại, nếu một đối tượng quá mạnh một cách thái quá, nó sẽ *luôn luôn* được sử dụng, trên thực tế loại bỏ hoàn toàn mọi thứ khác vốn đang *nằm đúng trên đường cong* khỏi cuộc chơi vì các đối tượng “cân bằng” trở nên quá yếu khi đem so sánh. Một đối tượng đủ yếu chỉ tự hủy hoại chính nó; một đối tượng đủ mạnh sẽ phá nát sự cân bằng của cả game.

[193] **Đường cong chi phí cho game mới**

[194] Cho đến giờ, ta mới chỉ xem cách suy ra đường cong chi phí cho một game có sẵn, một kiểu “dịch ngược” thiết kế để tìm hiểu xem game đó được cân bằng ra sao. Việc này chưa hẳn đã *dễ*, vì đôi khi nó khá tẻ nhạt, nhưng ít nhất thì nó tương đối *rõ ràng, trực diện*.

[195] Nếu bạn đang làm một game mới, việc tạo ra đường cong chi phí khó hơn nhiều. Vì game chưa tồn tại, bạn chưa được chơi nó ở dạng hoàn chỉnh, nghĩa là bạn không có nhiều trực giác về việc đường cong đó trông như thế nào hay kiểu hiệu ứng nào thực sự mạnh hoặc thực sự yếu. Điều này có nghĩa là bạn phải lên kế hoạch playtest thật kỹ *cho mục đích cân bằng*, sau khi các cơ chế cốt lõi đã tương đối ổn định, và bạn cần đảm bảo tiến độ dự án được sắp xếp phù hợp với điều đó.

[196] Một điều nữa khiến việc tạo đường cong chi phí cho game mới trở nên khó khăn hơn là bạn có toàn quyền tự do cân bằng các con số theo bất kỳ cách nào bạn muốn. Với một game đã có sẵn, bạn phải giữ mọi con số đồng bộ với tất cả những gì đã phát hành trước đó, nên bạn không có nhiều bậc tự do; bạn có thể có vài phương án cấu trúc đường cong chi phí, nhưng chỉ một nhúm phương án thực sự có nghĩa trong bối cảnh mọi thứ bạn đã làm. Tuy nhiên, với một game mới, chẳng có ràng buộc nào cả; bạn có thể có hàng ngàn cách hợp lệ để thiết kế đường cong chi phí – nhiều hơn rất nhiều so với lượng thời gian bạn có để playtest. Khi làm một game mới, bạn sẽ cần nghiến răng chịu trận, tính toán ở bất cứ chỗ nào tính được, đưa ra phỏng đoán ban đầu tốt nhất có thể… rồi sớm đưa *một bản gì đó* vào tay người playtest càng nhanh càng tốt, để bạn có thật nhiều thời gian học cách cân bằng các hệ thống trong game của mình.

[197] Còn có một vấn đề khó chịu nữa khi thiết kế đường cong chi phí cho game mới: thay đổi đường cong chi phí rất *tốn kém* xét về mặt thời gian thiết kế. Làm ví dụ, giả sử bạn đang làm một bộ 200 lá bài cho một game CCG, và một trong những cơ chế mới bạn đưa vào là khả năng rút thêm bài, với 20 lá trong bộ dùng cơ chế này theo cách này hay cách khác. Giả sử lúc đầu bạn quyết định rút thêm một lá bài có lợi ích bằng 2, nhưng sau một hồi playtest thì rõ ràng thực ra nó phải có lợi ích bằng 3. Giờ bạn phải sửa lại *toàn bộ hai mươi* lá bài dùng cơ chế đó. Hãy nhớ rằng bạn *chắc chắn sẽ* tính sai, bởi *chưa bao giờ* có ai cân bằng game đúng ngay từ lần thử đầu tiên, và bạn có thể thấy việc liên tục chỉnh sửa đường cong chi phí đồng nghĩa với việc phải làm lại cả bộ bài hết lần này đến lần khác. Nếu bạn có thời gian vô hạn để playtest, bạn cứ việc thực hiện những thay đổi này thật tỉ mỉ, từng cái một cho tới khi cân bằng hoàn hảo. Tuy nhiên, trong thế giới thực, đây vẫn là một bài toán chưa có lời giải. Game CCG cân bằng nhất mà tôi từng tham gia phát triển là một game mà đường cong chi phí chỉ được xây dựng sau khi đã phát hành tới ba bộ bài; chính những bộ bài *mới hơn* phát hành sau khi chúng tôi suy ra được đường cong chi phí mới thực sự xuất sắc về mặt cân bằng (và chúng cũng rất hiệu quả về mặt thời gian phát triển, vì những lá cơ bản “chỉ thuần tuý áp công thức” thậm chí chẳng cần playtest). Kể từ đó, tôi đã thử phát triển các game mới với đường cong chi phí trong đầu ngay từ đầu, và tôi vẫn chưa có câu trả lời thoả đáng nào cho việc làm sao thực hiện điều này một cách hợp lý.

[198] Còn một bài toán chưa có lời giải nữa, mà tôi gọi là vấn đề “leo thang sức mạnh” (escalation of power), đặc thù ở những game vận hành lâu dài và liên tục bồi đắp nội dung theo thời gian – như CCG, MMO, các phần hậu bản cho phép nhập lại nhân vật cũ, game Facebook, các bản mở rộng cho game chiến thuật, v.v. Bất cứ game nào có nội dung mới được thêm vào theo thời gian, thay vì chỉ là một sản phẩm độc lập duy nhất. Vấn đề là, trong bất kỳ bộ nội dung nào, bạn đơn giản là sẽ không thể hoàn hảo. Không phải mọi đối tượng trong game của bạn đều sẽ cân bằng tuyệt đối dọc theo đường cong. Một vài thứ sẽ hơi nằm trên, số khác hơi nằm dưới. Dù mục tiêu của bạn là đưa mọi thứ càng sát đường cong chi phí càng tốt, bạn phải chấp nhận ngay từ bây giờ rằng một vài thứ sẽ tốt hơn mức đáng lẽ một chút… ngay cả khi sự chênh lệch đó chỉ là một sai số làm tròn nhỏ xíu.

[199] Theo thời gian, với một cộng đồng người chơi đủ lớn và đủ giỏi, những thứ mang lại lợi thế (dù lợi thế ấy nhỏ bé đến đâu) sẽ nổi lên hàng đầu và được sử dụng phổ biến hơn. Và người chơi sẽ thích nghi với một môi trường nơi những thứ mạnh nhất trong số những thứ mạnh nhất là thứ xuất hiện trong thi đấu cạnh tranh, rồi người chơi sẽ quen dần và coi *chính điều đó* là đường cong chi phí “tiêu chuẩn”.

[200] Biết được điều này, nhà thiết kế game đối mặt với một bài toán. Nếu bạn dùng đường cong chi phí “cũ” và tạo ra một bộ đối tượng mới cân bằng hoàn hảo (một cách kỳ diệu nào đó), sẽ chẳng ai dùng nó cả, bởi chẳng có thứ gì trong đó tốt bằng những thứ tốt nhất (nằm trên đường cong) từ các bộ trước. Để làm cho bộ mới trở nên khả dụng, bạn phải tạo ra một đường cong chi phí *mới* được cân bằng theo những đối tượng và chiến lược *tốt nhất* của các bộ trước. Điều này có nghĩa là, theo thời gian, mức sức mạnh của đường cong chi phí sẽ tăng lên. Nó có thể tăng nhanh hoặc chậm tuỳ vào việc bạn cân bằng tốt đến đâu, nhưng bạn sẽ thấy một mức độ “lạm phát sức mạnh” khác không theo thời gian.

[201] Điều này không nhất thiết là xấu, xét ở khía cạnh nó về cơ bản buộc người chơi phải tiếp tục mua đồ mới từ bạn để bắt kịp thời cuộc: rồi đến lúc các chiến lược cũ của họ, những thứ từng là chiến lược trội, sẽ tụt lại sau đường cong sức mạnh (power curve) và họ sẽ cần có đồ mới chỉ để duy trì khả năng cạnh tranh. Và nếu người chơi tiếp tục mua hàng của chúng ta đều đặn, đó là một điều tốt. Tuy nhiên, ranh giới ở đây rất mong manh, bởi khi người chơi cảm nhận rằng chúng ta đang *cố tình* tăng mức sức mạnh của game chỉ để *ép* họ mua đồ mới, điều đó trao cho họ một cái cớ để rời bỏ game của chúng ta và tìm thứ khác để làm. Về cơ bản, ta đang đưa ra một tối hậu thư, “mua hoặc nghỉ”, và làm vậy rất nguy hiểm vì rất nhiều người chơi sẽ chọn phương án “nghỉ”. Vì thế, vấn đề leo thang sức mạnh không phải là cái cớ cho lối thiết kế lười biếng; dù biết rằng đường cong chi phí sẽ tăng theo thời gian, ta vẫn muốn quá trình đó diễn ra chậm rãi và từ từ để những người chơi lâu năm không cảm thấy bị choáng ngợp, và tất nhiên ta muốn những thứ mới mình mang đến cho họ tự thân phải hấp dẫn (vì chơi chúng thấy vui, chứ không chỉ vì chúng mạnh bá đạo).

[202] **Nếu bạn đang làm một game ngay lúc này…**

[203] Nếu ngay lúc này bạn đang thiết kế một game, và game đó có bất kỳ cơ chế bắc cầu nào liên quan đến một chi phí tài nguyên duy nhất, hãy thử xem bạn có thể suy ra đường cong chi phí không. Bạn có lẽ chẳng cần tôi nhắc chuyện đó đâu, nhưng tôi cứ nói đấy, lêu lêu.

[204] Hãy nhớ rằng game của bạn vốn đã có sẵn một đường cong chi phí rồi, dù bạn có nhận thức được điều đó hay không. Hãy xem đây là cơ hội để hiểu rõ hơn về sự cân bằng trong game của mình.

[205] **Bài tập về nhà**

[206] Tôi sẽ đưa cho bạn ba lựa chọn cho “bài tập về nhà” tuần này. Trong mọi trường hợp, đều có hai mục đích ở đây. Thứ nhất, bạn sẽ được rèn kỹ năng suy ra đường cong chi phí cho một game có sẵn. Thứ hai, bạn sẽ được thực hành áp dụng đường cong đó để nhận diện các đối tượng (dù là lá bài, vũ khí, hay bất cứ thứ gì) quá mạnh hoặc quá yếu so với những đối tượng khác.

[207] *Lựa chọn 1: Thêm về Magic 2011*

[208] Nếu bạn cảm thấy hứng thú với phần phân tích được trình bày trên blog này, hãy tiếp tục nó. Tìm một danh sách spoiler của *Magic 2011* trên mạng (bạn hẳn không phải tìm khó khăn lắm đâu), và bắt đầu từ các phép tính ta đã xác định ở đây, hãy xây dựng phần còn lại của đường cong chi phí nhiều nhất có thể. Trong lúc làm, hãy chỉ ra những lá bài mà bạn cho là nằm trên hoặc nằm dưới đường cong. Để bạn tiện tham khảo, đây là phần toán ta hiện có (lưu ý rằng bạn có thể quyết định sửa lại một vài chỗ khi đánh giá các lá bài khác):

- [209] Chi phí mana: 1 (chi phí nền); 1 cho mỗi mana không màu; 2 cho mana có màu đầu tiên, và 3 cho mana có màu thứ hai.
- [210] Phần cộng thêm do chi phí cao: +1 chi phí nếu lá bài yêu cầu từ 4 mana trở lên (chỉ áp dụng cho Creature Đỏ, Xanh dương và Xanh lá); +1 chi phí nếu lá bài yêu cầu từ 5 mana trở lên (chỉ áp dụng cho Creature Trắng, Đen và Xanh lá – đúng vậy, Xanh lá nhận cả hai phần cộng thêm); và thêm +1 chi phí nữa cho mỗi điểm tổng mana yêu cầu vượt quá 5.
- [211] Chi phí đặc biệt: +1 chi phí cho kỹ năng đặc biệt Defender.
- [212] Lợi ích: 1 cho mỗi điểm Power và Toughness. 1 cho các Creature Đỏ và Xanh dương.
- [213] Lợi ích đặc biệt: +1 lợi ích cho Flying, First Strike, Trample, Lifelink, Haste, Swampwalk, Reach, Vigilance, Protection from White, Protection from Black. +2 lợi ích cho Deathtouch.

[214] Bạn cũng có thể tìm thấy nhiều bài đọc thú vị trong [kho lưu trữ các bài viết thiết kế của Mark Rosewater](http://www.wizards.com/magic/Magazine/Archive.aspx?tag=Making%20Magic&description=Making%20Magic) cho *Magic*, dù việc đãi ra những nội dung thiết kế tổng quát liên quan giữa biển bài viết bàn về các tiểu tiết của từng lá bài và bộ bài cụ thể có thể là một thử thách (và kho lưu trữ đó đồ sộ lắm đấy!).

[215] *Lựa chọn 2: D&D*

[216] Nếu CCG không phải gu của bạn, biết đâu bạn lại thích RPG. Hãy lấy bất kỳ ấn bản *Dungeons & Dragons Players Handbook* nào bạn đang có sẵn quanh đó, và lật đến phần liệt kê danh sách trang bị, đặc biệt là tất cả các vũ khí cơ bản trong game, kèm theo chi phí bằng Gold của chúng. Ở đây bạn sẽ cần dùng đến một chút xác suất (probability) nhẹ nhàng mà ta chưa bàn tới, để tính ra sát thương *trung bình* của từng loại vũ khí (gợi ý: nếu bạn tung một viên xúc xắc *n* mặt, giá trị trung bình của viên xúc xắc đó là (*n*+1)/2, và đúng vậy, điều đó có nghĩa là giá trị “trung bình” có thể là một phân số; nếu bạn tung nhiều viên xúc xắc, hãy tính trung bình cho từng viên riêng lẻ rồi cộng tất cả lại). Sau đó, hãy đối chiếu sát thương trung bình của vũ khí với chi phí bằng Gold, và thử tìm ra đường cong chi phí cho các loại vũ khí.

[217] Lưu ý rằng tuỳ theo ấn bản, một số vũ khí có thể có các “kỹ năng đặc biệt” như tầm đánh xa hơn, hoặc gây thêm sát thương lên một số loại kẻ địch nhất định. Hãy nhớ chỉ cố tìm ra phép tính cho một thứ khi bạn đã biết *tất cả trừ một* chi phí hoặc lợi ích, vì vậy hãy bắt đầu với các vũ khí cận chiến đơn giản và một khi đã có đường cong chi phí cơ bản, *khi đó* mới thử suy ra những thứ phức tạp hơn.

[218] Nếu bạn thấy việc này chẳng tốn mấy thời gian và muốn thêm thử thách, hãy lập luôn đường cong chi phí cho các loại giáp trong game, và xem bạn có tìm được mối liên hệ nào giữa sát thương và AC không.

[219] *Lựa chọn 3: Halo 3*

[220] Nếu chẳng có lựa chọn nào trong hai cái trên hấp dẫn bạn, hãy nhìn sang thể loại FPS, cụ thể là *Halo 3*. Lựa chọn này hơi khác một chút vì trong game không thực sự có một hệ thống *kinh tế* nào, nên không có một tài nguyên duy nhất nào dùng để *mua* bất cứ thứ gì. Tuy nhiên, có rất nhiều loại vũ khí, và mỗi vũ khí lại có hàng loạt chỉ số: tầm bắn hiệu quả, sát thương, tốc độ bắn, và đôi khi có thêm một kỹ năng đặc biệt như sát thương diện rộng hay khả năng cầm hai tay.

[221] Với bài tập này, hãy dùng sát thương mỗi giây (“dps”) làm tài nguyên chính của bạn. Bạn sẽ phải tìm một bản hướng dẫn FAQ (hoặc tự thử nghiệm bằng cách chơi game hay phân tích kỹ các video gameplay trên YouTube) để xác định dps cho từng loại vũ khí; để tính dps, lấy lượng sát thương nhân với tốc độ bắn (tính theo số phát bắn mỗi giây) là ra dps.

[222] Hãy quy chiếu mọi thứ khác về dps để thử tìm ra sự đánh đổi giữa dps với độ chính xác, tầm bắn, và từng kỹ năng đặc biệt. (Với một vài thứ như “độ chính xác” vốn khó định lượng dễ dàng, bạn có thể phải ước chừng một chút bằng cách tự bịa ra vài con số).

[223] Sau đó, hãy phân tích. Dựa trên đường cong chi phí của bạn, những vũ khí nào cho cảm giác nằm trên hoặc nằm dưới đường cong? Bạn sẽ thêm hoặc bớt bao nhiêu dps ở mỗi vũ khí để cân bằng nó? Và tất nhiên, điều này có khớp với trực giác của bạn (dù là từ việc chơi game, hay từ việc đọc bình luận trên các diễn đàn người chơi) hay không?
