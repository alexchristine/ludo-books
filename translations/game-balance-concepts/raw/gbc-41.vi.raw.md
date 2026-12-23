=== FILE gbc-41 ===

<<<LEVEL 10 (tiếp)>>>

[202] Cũng như mọi thứ khác trong thiết kế game, tất cả đều xoay quanh việc hiểu rõ mục tiêu thiết kế, tức điều mà bạn muốn người chơi trải nghiệm. Nhưng nếu bạn muốn họ trải nghiệm một game công bằng — điều ít nhất là đúng trong *hầu hết* các game — thì đó chính là chức năng của cân bằng. Thực tế, những game duy nhất tôi có thể nghĩ ra mà bạn *không* muốn có sự cân bằng là những game có lối chơi cốt lõi được xây dựng riêng xoay quanh việc đùa nghịch với khái niệm công bằng và bất công.

[203] **Nếu bạn đang làm một game ngay lúc này…**

[204] Ừm, trong trường hợp đó có lẽ bạn đã và đang dùng Excel rồi, nên cũng chẳng còn nhiều thứ tôi có thể giao cho bạn làm để rèn luyện mấy kỹ năng đó mà bạn chưa làm cả.

[205] Nếu game của bạn có cấu trúc nhiều người chơi kiểu mạnh ai nấy đấu, hãy tự hỏi xem liệu có vấn đề nào trong số những vấn đề đã nêu trong bài này (co cụm phòng thủ, hội đồng người dẫn đầu, kìm sức, chọn vua, bị loại từ sớm) có thể xuất hiện hay không, rồi quyết định xem phải làm gì (nếu có) với chúng.

[206] Nếu game của bạn có một hệ thống kinh tế, hãy phân tích nó. Người chơi có thể giao dịch với nhau không? Có đấu giá không? Nếu bạn thêm hoặc bỏ những thứ này đi thì sẽ tác động đến game như thế nào? Có cách vận hành thay thế nào khác cho hệ thống kinh tế hiện tại mà bạn chưa từng cân nhắc không?

[207] **Bài tập về nhà**

[208] Vì đây đã là cuối khoá học nên có hai cách tiếp cận. Một là bảo rằng chẳng có “bài tập về nhà” gì hết, vì ơ kìa, khoá học xong rồi mà! Nhưng làm vậy thì đúng là kiểu thiết kế lười biếng về phía tôi.

[209] Thay vào đó, hãy để tôi đặt ra cho bạn một thử thách dài hơi hơn, gom góp tất cả mọi thứ chúng ta đã bàn ở đây. Hãy làm một game, rồi áp dụng tất cả các bài học về cân bằng game mà bạn có thể. Dành một tháng cho nó, hoặc có thể lâu hơn nếu cuối cùng nó hoá ra thú vị, và thế là bạn sẽ có ngay một sản phẩm để thêm vào hồ sơ năng lực thiết kế game của mình. Tất nhiên, bạn có muốn làm hay không là tuỳ ở bạn.

[210] Vài gợi ý:

- [211] Thiết kế bộ bài cơ bản cho một game thẻ bài giao dịch (trading-card game) nguyên bản. Tôi thường khuyên sinh viên tránh xa mấy dự án kiểu này, vì các game TCG có lượng nội dung khổng lồ, nên hãy giới hạn phạm vi ở đây một chút:
  - [212] Thiết kế một bản mở rộng cho một TCG đã có sẵn. Đầu tiên, dùng hiểu biết của bạn về game hiện có để suy ra một đường cong chi phí. Sau đó, đưa nó vào Excel, rồi dùng nó để tạo ra và cân bằng một bộ bài mới. Tạo ra một hoặc hai cơ chế mới mà bạn cần xác định chi phí cho chúng trên đường cong, rồi tự playtest để tìm ra xem cơ chế mới đó thực sự đáng giá bao nhiêu. Làm một bộ nhỏ thôi, khoảng 50 đến 80 lá bài.
- [213] Hoặc, nếu bạn có thêm chút thời gian và muốn làm cả một ít công việc thiết kế hệ thống lẫn cân bằng:
  - [214] Làm một game trọn gói độc lập, với từ 100 lá bài trở xuống. Hãy tham khảo những game như *Dominion*, *Roma* hay *Ascension* — chúng vận hành giống TCG nhưng không đòi hỏi sưu tầm, mà thay vào đó để người chơi xây dựng bộ bài hoặc bài trên tay ngay trong lúc chơi.
  - [215] Ngay khi hoàn thiện các cơ chế cốt lõi, hãy lập một đường cong chi phí cho game. Đưa đường cong đó vào một bảng tính Excel rồi dùng nó để tạo ra và cân bằng từng lá bài riêng lẻ.
  - [216] Playtest game với bạn bè và thách họ “phá vỡ” game bằng cách tìm ra các lỗ hổng khai thác (exploit) và chiến lược tối ưu. Điều chỉnh đường cong chi phí (và các lá bài) của bạn cho phù hợp, rồi lặp lại quy trình đó.
- [217] Hoặc, tìm một game chiến thuật theo lượt hay thời gian thực trên máy tính có tích hợp sẵn công cụ mod nào đó. Bắt tay vào xử lý phần cân bằng:
  - [218] Trước tiên, hãy chơi game một chút và dùng trực giác của bạn để phân tích độ cân bằng. Có đơn vị, chiến lược hay đối tượng nào quá mạnh hoặc quá yếu không? Dạo quanh các diễn đàn trực tuyến xem những người chơi khác có cảm thấy giống vậy không, hay chẳng qua bạn chỉ đang dùng những chiến lược khác mà thôi. Một khi đã xác định được một hoặc nhiều điểm mất cân bằng, hãy phân tích game bằng toán học với mọi công cụ trong tay để tìm ra chính xác những con số nào cần thay đổi, và thay đổi bao nhiêu. Mod game rồi playtest để xem vấn đề đã được giải quyết chưa.
  - [219] Với một dự án nặng đô hơn, hãy dùng công cụ mod để xoá sạch cả một phần lối chơi và bắt đầu thiết kế lại một phần mới hoàn toàn từ đầu. Ví dụ, bạn có thể thiết kế hẳn một bộ nâng cấp công nghệ hoàn toàn mới cho *Civilization*, hoặc một dàn đơn vị mới cho *Starcraft*. Cứ dùng đồ hoạ có sẵn nếu bạn muốn, nhưng hãy thay đổi bản chất lối chơi. Sau đó, bắt tay vào cân bằng hệ thống mới của bạn.
- [220] Nếu bạn thích game RTS nhưng lại khoái chơi trên bàn hơn, hãy thử thiết kế một game mô hình (miniatures game). Hầu hết game mô hình đều khá đắt đỏ (suy cho cùng bạn phải mua và sơn cả đống mô hình mà), nên hãy tự thách thức bản thân làm sao cho thật rẻ. Dùng những chồng ô vuông bằng bìa cứng do chính bạn tự ghép và cắt ra. Với thành phần rẻ như thế, bạn thậm chí có thể thêm cả các yếu tố kinh tế và sản xuất của thể loại RTS vào nếu thích.
  - [221] Trước hết, hãy xem qua cơ chế của một vài game mô hình có sẵn, vốn thường khá phức tạp. Bạn có thể đơn giản hoá cơ chế chiến đấu ở đâu để giữ khối lượng công việc trong tầm kiểm soát? Hãy thử rút gọn game xuống còn một bộ cơ chế di chuyển và tấn công đơn giản kèm theo chừng một nhúm kỹ năng đặc biệt. (Tất nhiên, để thử thách nhẹ nhàng hơn, bạn chỉ cần làm một bản mở rộng cho một game mô hình có sẵn mà bạn vốn đã chơi.)
  - [222] Giống như các dự án khác, hãy tạo một đường cong chi phí cho tất cả thuộc tính và kỹ năng của các quân cờ, rồi dùng Excel để tạo và cân bằng một tập hợp các loại đơn vị. Giữ quy mô nhỏ thôi, khoảng 5 đến 10 đơn vị khác nhau; bạn sẽ thấy chỉ bấy nhiêu thôi cũng đã đủ khó để cân bằng rồi. Hãy cân nhắc thêm một số quan hệ bất bắc cầu (intransitive) giữa các đơn vị để đảm bảo không có chiến lược đơn lẻ nào mạnh vượt trội hoàn toàn so với chiến lược khác. Nếu cuối cùng bạn thực sự thích game này, bạn có thể tạo thêm một bộ đơn vị khác có cùng quy mô cho một “phe” mới và thử cân bằng bộ thứ hai với bộ thứ nhất.
  - [223] In ra một bộ thành phần giá rẻ, rồi playtest và thực hiện các vòng lặp cho thiết kế của bạn.
- [224] Hoặc, nếu bạn thích game RPG trên bàn (tabletop RPG), hãy phân tích hệ thống chiến đấu (hoặc giải quyết xung đột) của tựa game yêu thích để tìm ra các điểm mất cân bằng, rồi đề xuất những thay đổi về luật chơi để khắc phục. Với một dự án dài hơi hơn, hãy tự thiết kế hệ thống chiến đấu nguyên bản của riêng bạn, để thay thế cho một game RPG sẵn có hoặc cho một game RPG nguyên bản đặt trong một thế giới game do bạn tự tạo. Để tự thử thách mình và kiểm soát tốt phạm vi, hãy đặt giới hạn số trang: tối đa mười trang mô tả luật chơi, và toàn bộ phải có thể gói gọn trong một bản tóm tắt dài đúng một trang. Hãy playtest hệ thống đó với nhóm chơi tabletop RPG thường xuyên của bạn nếu bạn có (còn nếu bạn *không* có, có lẽ bạn nên cân nhắc chọn một dự án khác thay thế).

[225] **Tài liệu tham khảo**

[226] Tôi thấy hai bài blog sau rất hữu ích để tham khảo khi viết lần lượt về đấu giá và các cơ chế nhiều người chơi:

[227] <http://jergames.blogspot.com/2006/10/learn-to-love-board-games-again100.html#auctions>

[228] và

[229] <http://pulsiphergamedesign.blogspot.com/2007/11/design-problems-to-watch-for-in-multi.html>

[230] **Lời kết…**

[231] Tôi chỉ muốn nói rằng việc tổng hợp tất cả những kiến thức này trong suốt mùa hè vừa qua là một trải nghiệm tuyệt vời đối với tôi, và tôi hy vọng bạn đã tận hưởng hành trình đồng hành cùng tôi.

[232] Có thể bạn đang thắc mắc liệu tôi có làm thêm một dự án nào giống thế này trong tương lai không. Bạn cứ cá chắc câu trả lời sẽ là có đi, dù tất nhiên tôi vẫn chưa biết chính xác nó sẽ là gì. Hãy đón chờ thông báo ở đây khi tôi chuẩn bị các khoá học cho Mùa hè 2011, nếu bạn muốn tham gia.

[233] Chúc vui vẻ,

[234] – Ian Schreiber
