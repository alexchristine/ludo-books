=== FILE gbc-09 ===

<<<LEVEL 03 (tiếp)>>>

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
