=== FILE gbc-15 ===

<<<LEVEL 05 (tiếp)>>>

[52] Như ta đã thấy tuần trước, trực giác của con người nhìn chung cực kỳ tệ khi phải ước lượng tỷ lệ. Có lẽ bạn cũng đã nhận ra điều này với *Dragon Die* hay *Chuck-a-Luck*; xét theo trực giác, cả hai game dường như đều mang lại tỷ lệ thắng cao hơn thực tế. Nhiều người cũng hiểu sai về cách vận hành của xác suất, như ta đã thấy tuần trước với ngụy biện con bạc (gambler’s fallacy) — tức kỳ vọng rằng những sự kiện độc lập trước đó như các lần tung xúc xắc có khả năng ảnh hưởng tới những lần tung sau. Hãy cùng đào sâu vào những sai lầm tư duy này, cũng như hệ quả của chúng đối với người chơi và các nhà thiết kế game.

[53] *Thiên kiến chọn lọc (Selection Bias)*

[54] Khi được yêu cầu ước lượng tỷ lệ theo trực giác, trực giác của ta đến từ đâu? Lối tắt tư duy (heuristic) đầu tiên mà đa số mọi người sử dụng là kiểm tra khả năng gợi nhớ của trí nhớ: việc nhớ lại các sự kiện khác nhau dễ đến mức nào? Càng dễ nhớ ra nhiều ví dụ, ta càng cho rằng sự kiện đó dễ xảy ra hay có xác suất cao. Cách này thường cho kết quả khá ổn; nếu bạn tung một viên xúc xắc gian lận vài trăm lần và có vẻ nhớ rằng mặt số 4 xuất hiện nhiều hơn, nhiều khả năng trực giác của bạn về tần suất nó thực sự xuất hiện cũng khá sát. Như bạn có thể đoán, kiểu trực giác này sẽ sụp đổ mỗi khi một sự kiện hiếm gặp lại dễ nhớ hơn một sự kiện phổ biến.

[55] Tại sao sự kiện hiếm lại có thể dễ nhớ hơn sự kiện phổ biến? Trước hết, những sự kiện hiếm có tác động đủ mạnh thường hằn sâu trong tâm trí chúng ta (tôi cá là bạn có thể nhớ *chính xác* mình đã ở đâu khi những chiếc máy bay đâm vào toà tháp đôi). Đôi khi ta thấy các sự kiện hiếm xảy ra nhiều hơn sự kiện phổ biến do mức độ phủ sóng truyền thông. Ví dụ, nhiều người sợ chết vì tai nạn máy bay hơn là tai nạn ô tô, dù khả năng tử vong vì tai nạn ô tô cao hơn *rất nhiều*. Có vài lý do cho chuyện này, nhưng một trong số đó là bất cứ khi nào có máy bay rơi ở bất kỳ đâu, đó đều là tin tức quốc tế; ngược lại, tai nạn ô tô quá đỗi thường xuyên đến mức chẳng mấy khi được đưa tin… nên việc nhớ ra hàng loạt vụ rơi máy bay dễ hơn nhiều so với hàng loạt vụ tai nạn ô tô. Một ví dụ khác là xổ số; những người trúng số được truyền thông đưa tin rầm rộ trong khi hàng triệu người trượt thì không, khiến ta lầm tưởng rằng trúng số có xác suất cao hơn thực tế.

[56] Tất cả những chuyện này liên quan gì đến game? Trước hết, chúng ta có xu hướng nhớ những chiến thắng huy hoàng dễ hơn nhiều so với những thất bại bẽ bàng (một mánh khoé nữa của bộ não nhằm khiến cuộc sống dễ chịu hơn đôi chút). Con người có xu hướng mặc định rằng mình giỏi trên mức trung bình ở hầu hết mọi thứ, nên khi thiếu đi các số liệu thống kê thực tế, người chơi sẽ dễ đánh giá quá cao tỷ lệ thắng / kỹ năng của bản thân. Điều này rất nguy hiểm trong những game cho phép người chơi tự chọn độ khó hoặc tự chọn đối thủ. Nhìn chung, ta muốn người chơi giành chiến thắng ở một tỷ lệ phần trăm nhất định và tinh chỉnh độ khó của game theo đó; nếu người chơi chọn mức độ khó quá sức với mình, họ sẽ chật vật hơn và dễ nản chí bỏ cuộc. Khi nhận thức được xu hướng này, ta có thể tìm cách (chẳng hạn) đưa người chơi vào những trận đấu phù hợp với kỹ năng *thực sự* của họ — thông qua ghép trận tự động (automated matchmaking), điều chỉnh độ khó động (dynamic difficulty adjustment), hoặc các thủ thuật khác.

[57] *Thiên kiến vị kỷ (Self-Serving Bias)*

[58] Có một ngưỡng nhất định nơi một sự kiện tuy khó xảy ra nhưng vẫn khả dĩ, mà tại đó người chơi lại mặc định nó có khả năng xảy ra *cao hơn nhiều* so với thực tế. Trong bài diễn thuyết chính tại GDC năm nay của Sid Meier, từ kinh nghiệm của mình, ông đặt ngưỡng này vào khoảng 3:1 hoặc 4:1… nghĩa là nếu người chơi có cơ hội thắng từ 75 đến 80% trở lên, *và họ thực sự* thắng đúng bằng tỷ lệ phần trăm đó, họ vẫn sẽ thấy có gì đó sai sai, như thể mình đang thua nhiều hơn mức đáng ra phải chịu. Những người playtest của ông kỳ vọng sẽ thắng *gần như mọi lúc*, tôi đoán là khoảng 95% số lần, nếu màn hình hiển thị cơ hội thắng 75% hoặc 80%.

[59] Người chơi cũng mắc thiên kiến vị kỷ, điều có lẽ gắn liền với chuyện tôi vừa nói trước đó rằng ai cũng nghĩ mình trên mức trung bình. Vì vậy, trong khi người chơi *không* chấp nhận nổi việc thua 1/4 số lần khi nắm lợi thế thắng 75%, họ lại *hoàn toàn* thấy ổn khi *thắng* 1/4 số lần nếu đang ở thế *bất lợi* 1:3.

[60] *Thiên kiến quy kết (Attribution Bias)*

[61] Nhìn chung, người chơi dễ chấp nhận một phần thưởng ngẫu nhiên hơn nhiều so với một trở ngại hay hình phạt (punishment) ngẫu nhiên. Và thú vị là họ diễn giải hai kiểu sự kiện ngẫu nhiên này theo hai cách hoàn toàn khác nhau.

[62] Với một phần thưởng ngẫu nhiên, người chơi có xu hướng quy về bản thân, tin rằng họ xứng đáng nhận phần thưởng đó nhờ khả năng ra quyết định và chiến lược vượt trội khi chơi. Tất nhiên, có thể đó là một cú tung xúc xắc ăn may, nhưng chính họ mới là người *chọn* đi nước cờ dẫn đến cú tung xúc xắc đó, và *rủi ro có tính toán của họ đã được đền đáp*, thế nên rõ ràng đây là một quyết định sáng suốt từ phía họ.

[63] Với một trở ngại ngẫu nhiên, người chơi lại có xu hướng đổ lỗi ra bên ngoài; họ trách xúc xắc hay bài bạc, họ bảo mình chỉ là xui xẻo thôi. Nếu chuyện đó lặp lại quá nhiều, họ thậm chí có thể đi xa tới mức nói rằng mình không thích game này vì nó *không công bằng*. Nếu đủ gắn bó về mặt cảm xúc với ván chơi, chẳng hạn như trong một trò đánh bạc ăn tiền lớn, họ còn có thể tố người chơi khác gian lận! Với video game, phần logic và bộ sinh số ngẫu nhiên bị ẩn đi, nên ta còn chứng kiến nhiều hành vi kỳ quặc hơn nữa từ người chơi. Một số người chơi thực sự tin rằng AI đang lén xem dữ liệu game hoặc tự ý sửa các con số sau lưng họ và cố tình gian lận, bởi suy cho cùng nó là máy tính nên về lý thuyết nó làm thế được mà.

[64] Về cơ bản, con người đối diện với thất bại rất khác so với chiến thắng, cả trong game lẫn ngoài đời.

[65] *Hiệu ứng mỏ neo (Anchoring)*

[66] Một kiểu hiểu sai tỷ lệ nữa của con người là hiện tượng gọi là *hiệu ứng mỏ neo*. Ý tưởng ở đây là bất kể con số đầu tiên mà người ta nhìn thấy là gì, họ sẽ bám chặt vào nó và đánh giá nó quá cao. Chẳng hạn, nếu bạn bước vào một sòng bài và nhìn vào bất kỳ chiếc máy đánh bạc (slot machine) ngẫu nhiên nào, thứ to nhất, đập vào mắt nhất trên đó có lẽ là số xu bạn có thể thắng khi nổ hũ (jackpot). Chính vì người ta nhìn vào con số đó và tập trung vào nó, họ nảy sinh cảm giác rằng cơ hội thắng của mình lớn hơn nhiều so với thực tế.

[67] Sid Meier đã nhắc đến một khía cạnh thú vị của hiện tượng này trong bài diễn thuyết chính của ông. Những người playtest — chính những người vốn hoàn toàn vui vẻ chấp nhận thua 1/3 số lần khi có lợi thế 2:1 đúng như lý thuyết — lại cảm thấy game không công bằng nếu họ thua 1/3 số lần khi có lợi thế 20:10. Tại sao? Bởi vì con số đầu tiên họ nhìn thấy là số 20, trông có vẻ là một con số lớn nên họ thấy mình đang nắm rất nhiều sức mạnh… và nó có cảm giác lớn hơn 10 rất nhiều, nên họ nghĩ mình phải có lợi thế áp đảo. (Tất nhiên, nếu ở thế bất lợi 10:20, họ lại hoàn toàn vui vẻ chấp nhận thắng 1 trong 3 lần.)

[68] Điều này cũng có nghĩa là một người chơi sở hữu, giả sử, một lượng sát thương cơ bản nhỏ cộng thêm hàng tá chỉ số thưởng thêm có thể sẽ đánh giá thấp tổng lượng sát thương mình thực sự gây ra.

[69] *Ngụy biện con bạc (The Gambler’s Fallacy)*

[70] Giờ ta quay lại với ngụy biện con bạc: con người kỳ vọng các con số ngẫu nhiên phải *trông có vẻ* ngẫu nhiên. Những chuỗi kết quả dài lặp lại khiến người ta lo lắng và nghi ngờ liệu các con số đó có thực sự ngẫu nhiên hay không.

[71] Một con số thống kê tôi tìm thấy trong tài liệu nghiên cứu cho biết rằng nếu bạn yêu cầu một người tự nghĩ ra trong đầu một danh sách tung đồng xu “ngẫu nhiên”, kết quả họ đưa ra thường không hề ngẫu nhiên cho lắm. Cụ thể, nếu kết quả trước đó của họ là Ngửa, họ có 60% khả năng chọn Sấp cho lần tiếp theo, và ngược lại (điều này giả định bạn chỉ bảo họ tự *đọc* “Ngửa” hoặc “Sấp” từ trong đầu khi được yêu cầu tạo ra một kết quả “ngẫu nhiên”, chứ không phải họ đang tung đồng xu thật). Trong một chuỗi vỏn vẹn 10 lần tung đồng xu, thực ra khả năng xuất hiện 4 lần Ngửa hoặc 4 lần Sấp liên tiếp là khá cao (vì xác suất ra 4 lần liên tiếp là 1 trên 8), nhưng nếu bạn bảo ai đó tự đọc ra mười số “ngẫu nhiên” chỉ gồm 0 hoặc 1 từ trong đầu, nhiều khả năng họ thậm chí còn không cho bạn nổi 3 số giống nhau liên tiếp.

[72] Điều này có thể đánh lạc hướng người chơi theo những cách ít lộ liễu hơn. Đây là một ví dụ nữa, cũng lấy từ bài diễn thuyết của Sid. Còn nhớ chuyện người chơi cảm thấy lợi thế 3:1 nghĩa là họ gần như chắc thắng, nhưng lại chấp nhận được việc thua một màn đọ sức 2:1 khoảng 1/3 số lần chứ? Hoá ra nếu họ thua *hai* màn đọ sức 2:1 *liên tiếp*, rất nhiều người sẽ cảm thấy sai sai; họ không kỳ vọng những sự kiện ít xảy ra lại lặp lại nhiều lần liền nhau, dù theo quy luật xác suất thì chuyện đó hoàn toàn phải xảy ra.

[73] Đây là một ví dụ khác cho thấy tại sao với tư cách nhà thiết kế game, chúng ta cần đặc biệt lưu tâm đến chuyện này. Giả sử bạn thiết kế một video game có chuỗi tung đồng xu công bằng như một phần của cơ chế cốt lõi (core mechanics) — có thể dùng để quyết định ai đi trước ở mỗi lượt, hay đại loại thế. Xác suất cho bạn biết rằng cứ 1 trên mỗi 32 ván chơi, *sáu lần tung đồng xu đầu tiên* sẽ cho ra kết quả *giống hệt* nhau. Nếu người chơi chứng kiến điều này ngay trong lần đầu làm quen với game của bạn, họ có thể thấy sự kiện này phi lý đến mức bộ sinh số “ngẫu nhiên” trong game kiểu gì cũng bị lỗi. Nếu đồng xu nghiêng về phía họ, họ sẽ chẳng phàn nàn gì… nhưng khi hiện tượng hồi quy về giá trị trung bình (regression to the mean) bắt đầu phát huy tác dụng và họ thua một nửa số lần đúng như lẽ ra phải thế, họ sẽ bắt đầu cảm thấy game đang gian lận, và phải mất một lúc lâu họ mới bỏ được ấn tượng ban đầu (sai lầm) rằng mình dễ thắng khi tung xu hơn. Tệ hơn nữa, nếu người chơi dính sáu ván thua liên tiếp ngay từ đầu, bạn cứ cá đi là họ gần như chắc chắn sẽ nghĩ game của bạn không công bằng. Để thấy vấn đề này có thể lớn tới mức nào, hãy giả sử game của bạn thành công ở mức vừa phải, bán được 3.2 triệu bản. Khi đó, sẽ có *một trăm nghìn* người chơi gặp phải chuỗi 6 lần giống hệt nhau ngay trong trải nghiệm đầu tiên ở ván đầu tiên của họ. Chừng đó là rất nhiều người chơi sẽ nghĩ game của bạn không công bằng đấy!

[74] Ngụy biện con bạc là thứ chúng ta có thể tận dụng với tư cách game thủ. Người ta cho rằng những chuỗi lặp dài trông không ngẫu nhiên, nên khi cố “chơi một cách ngẫu nhiên”, thực tế họ lại đổi lựa chọn thường xuyên hơn mức lẽ ra phải có. Trước một đối thủ không phải cỡ vô địch, bạn có thể thắng hơn một nửa số ván *Oẳn tù tì* (Rock-Paper-Scissors) chỉ nhờ biết điều này. Hãy khăng khăng đòi chơi kiểu thắng 3 trong 5 ván, hay 4 trong 7 ván, hoặc tương tự. Vì bạn biết đối thủ ít có khả năng ra lặp lại nước vừa đánh, ở các ván tiếp theo bạn hãy ra thứ vốn thua *nước trước đó* của đối thủ, bởi đối thủ nhiều khả năng sẽ không ra cùng một thứ hai lần liên tiếp, nên khả năng cao bạn sẽ không thua (tệ nhất cũng chỉ hoà).

[75] *Ngụy biện bàn tay nóng (The Hot-Hand Fallacy)*

[76] Có một biến thể của Ngụy biện con bạc chủ yếu áp dụng cho thể thao và các game hành động khác. Ngụy biện *bàn tay nóng* có tên như vậy vì trong môn *bóng rổ*, người hâm mộ bắt đầu nảy ra ý nghĩ rằng nếu một cầu thủ ném vào rổ hai hoặc ba quả liên tiếp, họ đang “vào cầu” và nhiều khả năng sẽ tiếp tục ghi điểm mà không ném trượt. (Ta thậm chí còn thấy điều này trong các game thể thao như *NBA Jam*, nơi trạng thái “bốc cháy” (on fire) thực sự là một cơ chế mang lại cho người chơi lợi thế về tốc độ và độ chính xác… cùng vài hiệu ứng cực ngầu như làm rổ phát nổ trong một quả cầu lửa hạt nhân.)

[77] Khi các nhà lý thuyết xác suất xem xét điều này, phản ứng đầu tiên của họ là mỗi cú ném là một sự kiện độc lập, giống như tung xúc xắc, nên chẳng có lý do gì các cú ném trước lại ảnh hưởng chút nào đến các cú ném sau. Họ dự đoán rằng một cầu thủ sẽ có xác suất ném trúng *y hệt nhau*, *bất kể* chuyện gì đã xảy ra ở những lần ném trước của cầu thủ đó.

[78] Khoan đã nào, người hâm mộ *bóng rổ* lên tiếng. Ai bảo đó là những sự kiện hoàn toàn độc lập? Tâm lý đóng vai trò quan trọng trong phong độ thể thao chứ. Biết đâu cầu thủ tự tin hơn sau khi ném thành công vài quả, và điều đó giúp họ chơi hay hơn. Biết đâu tiếng cổ vũ của khán giả tiếp thêm cho họ chút năng lượng tinh thần. Biết đâu những quả ném trước đó là dấu hiệu cho thấy cầu thủ đang tập trung cao độ vào trận đấu và đạt trạng thái dòng chảy (flow state) cực kỳ vững vàng, khiến họ dễ tiếp tục thi đấu tốt hơn. Ai mà biết được?

[79] Cũng có lý, các nhà lý thuyết xác suất đáp, thế là họ đi xem xét số liệu thống kê thực tế từ hàng loạt trận đấu để kiểm tra xem các quả ném vào trước đó có giá trị dự báo nào cho phong độ sau đó không.

[80] Hoá ra cả các nhà lý thuyết lẫn người hâm mộ thể thao đều sai. Nếu một cầu thủ ném vào vài quả liên tiếp, điều đó lại làm tăng nhẹ khả năng họ *ném trượt* ở lượt tiếp theo — chuỗi ghi điểm càng dài, khả năng trượt càng lớn (so với mức kỳ vọng theo ngẫu nhiên). Tại sao? Tôi không nghĩ ta biết chắc chắn, nhưng nhiều khả năng là do một tác động tâm lý tiêu cực nào đó. Có thể cầu thủ thấm mệt. Có thể đội bạn thấy cầu thủ đó nguy hiểm hơn nên kèm cặp quyết liệt hơn mỗi khi họ cầm bóng. Có thể tiếng reo hò của đám đông làm gián đoạn trạng thái dòng chảy của cầu thủ, hoặc có thể cầu thủ trở nên quá tự tin và bắt đầu mạo hiểm một cách không cần thiết.

[81] Dù thế nào đi nữa, đây là điều gây bất lợi cho ta mỗi khi người chơi có thể tích luỹ chuỗi thắng trong game — nhất là nếu ta gắn nó với các phần thưởng xã hội, chẳng hạn như thành tựu (achievement), cúp (trophy) hay bảng xếp hạng đặc biệt tôn vinh người chơi có chuỗi thắng dài. Tại sao điều này lại nguy hiểm? Bởi ở trường hợp tốt nhất, *ngay cả khi mỗi ván chơi thực sự là một sự kiện ngẫu nhiên độc lập*, ta biết rằng một chuỗi thắng là chuyện bất thường. Nếu phong độ tổng thể của người chơi nằm trên một dạng đường cong xác suất nào đó — thường là đường cong hình chuông (bell curve) — và họ tình cờ đạt phong độ cao bất thường trong một ván hay một phiên chơi nào đó, nhiều khả năng ván tiếp theo của họ sẽ rơi xuống vị trí thấp hơn trên đường cong. Người chơi có thể lầm tưởng rằng kỹ năng của mình đã tiến bộ vượt bậc; khi bắt đầu thua lại, họ sẽ thấy ức chế, bởi họ *biết* mình có thể làm tốt hơn thế. Thành ra, khi chuỗi thắng tất yếu chấm dứt, toàn bộ trải nghiệm đó bị nhuốm màu tiêu cực trong tâm trí người chơi. Cứ như thể nhà thiết kế đã cố tình dựng nên một hệ thống tự động trừng phạt người chơi sau mỗi lần thưởng vậy.

[82] **Houston, chúng ta gặp rắc rối rồi…**

[83] Tóm lại, đây là những vấn đề mà các nhà thiết kế chúng ta phải đối mặt khi người chơi tiếp xúc với hệ thống ngẫu nhiên trong game:

- [84] Thiên kiến chọn lọc: những sự kiện ít xảy ra nhưng đáng nhớ bị nhìn nhận là dễ xảy ra hơn thực tế.
- [85] Thiên kiến vị kỷ: một “trận thua khó xảy ra” bị diễn giải thành “trận thua gần như bất khả thi” khi tỷ lệ nghiêng về phía người chơi. Tuy nhiên, một “trận thắng khó xảy ra” vẫn được diễn giải đúng là “trận thắng khó xảy ra nhưng vẫn khả dĩ” khi tỷ lệ bất lợi cho người chơi.
- [86] Thiên kiến quy kết: kết quả ngẫu nhiên tích cực được cho là nhờ kỹ năng của người chơi; kết quả ngẫu nhiên tiêu cực bị cho là do xui xẻo (hoặc tệ hơn, do gian lận).
- [87] Hiệu ứng mỏ neo: người chơi đánh giá quá cao con số đầu tiên hoặc con số lớn nhất họ nhìn thấy.
- [88] Ngụy biện con bạc: cho rằng một chuỗi kết quả giống hệt nhau sẽ làm *giảm* khả năng chuỗi đó tiếp tục.
- [89] Ngụy biện bàn tay nóng: cho rằng một chuỗi kết quả giống hệt nhau sẽ làm *tăng* khả năng chuỗi đó tiếp tục.

[90] Bài học ở đây là nếu bạn hiển thị xác suất *thực tế* của game cho người chơi, và game của bạn tạo ra những con số ngẫu nhiên công bằng, *người chơi sẽ phàn nàn* vì theo họ và sự hiểu biết sai lệch của họ về xác suất, *game mang lại cảm giác sai sai*.

[91] Là nhà thiết kế, ta làm gì trước chuyện này? Ta có thể than thở với nhau rằng mấy người chơi ngốc nghếch của mình ai nấy đều dốt toán. Nhưng liệu có cách nào để tận dụng kiến thức này nhằm làm ra những game hay hơn không?

[92] **Khi nhà thiết kế hoá ác**

[93] Một cách phản ứng trước kiến thức này là khai thác nó để rút những khoản tiền khổng lồ từ túi người khác. Các nhà thiết kế game ngả sang Mặt Tối của Thần Lực (Dark Side of the Force) thường đầu quân cho ngành cờ bạc, tiếp thị và quảng cáo, hoặc chiến lược chính trị. (Tôi nói vậy và xin cáo lỗi trước với bất kỳ nhà thiết kế lương thiện nào tình cờ làm việc trong những ngành này.)

[94] *Cờ bạc*

[95] Xổ số và sòng bài thường xuyên tận dụng thiên kiến chọn lọc bằng cách quảng bá rầm rộ những người thắng giải, khiến người ta cảm thấy cơ hội trúng thưởng cao hơn thực tế. Một chiêu khác mà họ có thể dùng nếu kém lương thiện hơn là cài đặt máy để tạo ra kết quả *suýt trúng* thường xuyên hơn mức xác suất ngẫu nhiên dự đoán, chẳng hạn như hiện ra hai biểu tượng Bar rồi một ô trống trên máy đánh bạc, hoặc ra bốn trong năm lá của bộ Royal Flush trong game video poker. Những kết quả này tạo cho người chơi ảo giác rằng họ đang ở sát chiến thắng thường xuyên hơn thực tế, làm tăng sự phấn khích và kỳ vọng sắp nổ hũ, khiến họ dễ tiếp tục chơi hơn.

[96] *Tiếp thị và Quảng cáo*

[97] Dân tiếp thị suốt ngày dùng nguyên lý hiệu ứng mỏ neo để thay đổi kỳ vọng của chúng ta về giá cả. Chẳng hạn, siêu thị gần nhà bạn có thể dán đầy những nhãn giảm giá cỡ lớn khắp nơi để thu hút sự chú ý của bạn vào mức giá thấp của một vài mặt hàng chọn lọc, và bộ não của ta sẽ mặc định rằng các món đồ khác xung quanh *cũng* rẻ hơn tương ứng… dù thực tế chẳng phải vậy.

[98] Một ví dụ khác về hiệu ứng mỏ neo là một đại lý ô tô có thể đặt hai mẫu xe gần như giống hệt nhau cạnh nhau, một chiếc dán giá niêm yết cực cao còn chiếc kia giá thấp hơn (nhưng vẫn cao). Khách mua nhìn thấy mức giá lớn đầu tiên và neo vào đó, rồi họ nhìn sang mức giá thấp hơn và cảm thấy *khi so sánh* thì mình đang mua được một món hời thật sự… dù thực chất họ vẫn đang bị chặt chém.

[99] *Chiến lược chính trị*
