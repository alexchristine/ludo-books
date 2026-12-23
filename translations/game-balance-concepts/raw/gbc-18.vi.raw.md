=== FILE gbc-18 ===

<<<LEVEL 06>>>

# Level 6: Cân bằng theo tình huống

Nguyên tác: https://gamebalanceconcepts.wordpress.com/2010/08/11/level-6-situational-balance/ (Ian Schreiber, CC BY 3.0)

[1] **Tài liệu đọc / Game chơi thử**

[2] Tuần này không có (ngoài bài blog này).

[3] **Đáp án câu hỏi tuần trước**

[4] Nếu bạn muốn kiểm tra lại đáp án của mình từ tuần trước:

[5] *Phân tích thuật toán xáo bài*

[6] Với một bộ bài 3 lá, có sáu kết quả xáo bài khác nhau, tất cả đều có khả năng xảy ra ngang nhau. Nếu các lá bài là A, B và C, thì sáu kết quả đó là: ABC, ACB, BAC, BCA, CAB, CBA. Do đó, với một bộ xáo bài thực sự ngẫu nhiên, chúng ta kỳ vọng có sáu kết quả (hoặc bội số của sáu), với mỗi kết quả có xác suất ngang nhau.

[7] *Phân tích Thuật toán \#1:*

[8] Đầu tiên, bạn chọn một trong ba lá bài vào vị trí dưới cùng (A, B hoặc C). Tiếp theo, bạn chọn một trong hai lá còn lại vào vị trí giữa (nếu bạn đã chọn A ở dưới cùng, thì bạn sẽ chọn giữa B và C). Cuối cùng, lá bài còn lại được đặt lên trên cùng (không cần lựa chọn). Đây là các phép thử độc lập, (giả) ngẫu nhiên (pseudorandom) và tách biệt nhau, nên để đếm số trường hợp chúng ta nhân lại: 3x2x1 = 6. Nếu bạn thực sự đi qua từng bước để liệt kê cả sáu khả năng, bạn sẽ thấy chúng khớp đúng với sáu kết quả ở trên. Thuật toán này là chính xác, và thực tế là một trong hai cách "chuẩn" để xáo một bộ bài. (Thuật toán còn lại là sinh một số giả ngẫu nhiên cho từng lá bài, rồi sắp xếp các lá bài theo thứ tự các số đó. Cách thứ hai này là cách dễ nhất để xáo ngẫu nhiên một danh sách trong Excel, bằng cách dùng RAND(), RANK() và VLOOKUP().)

[9] *Phân tích Thuật toán \#2:*

[10] Trước hết, nếu một lần xáo đã thực sự ngẫu nhiên, thì việc lặp lại nó 50 lần cũng chẳng làm nó ngẫu nhiên hơn chút nào, nên đây chỉ là sự lãng phí tài nguyên máy tính. Còn nếu lần xáo đó *không* ngẫu nhiên, thì việc lặp lại có thể làm nó tốt hơn trước hoặc không, và tốt hơn hết bạn nên sửa thuật toán cốt lõi thay vì cố che đậy nó.

[11] Thế còn vòng lặp bên trong thì sao? Đầu tiên chúng ta chọn một trong ba lá bài đặt xuống dưới cùng, rồi một trong ba lá đặt ở giữa, và rồi một trong ba lá đặt lên trên cùng. Như trước, đây là các phép thử độc lập tách biệt, nên chúng ta nhân 3x3x3 = 27.

[12] Ngay lập tức chúng ta biết chắc chắn có vấn đề, vì 27 không chia hết cho 6. Do đó, chẳng cần đi xa hơn chút nào, chúng ta đã *biết* rằng một số cách xáo chắc chắn có khả năng xảy ra cao hơn những cách khác. Vậy nên dừng lại ngay tại đây và tuyên bố thuật toán này "có lỗi" là hoàn toàn hợp lý. Nếu đủ quyết tâm, bạn có thể lần theo thuật toán này cả 27 lần để tìm ra tất cả các kết quả, và chỉ ra *những* cách xáo nào có xác suất cao hơn hay thấp hơn, và chênh lệch bao nhiêu. Một người chơi thi đấu nghiêm túc, khi biết thuật toán này, thậm chí có thể chạy một mô phỏng như vậy cho bộ bài lớn hơn để giành lấy một lợi thế cạnh tranh nhỏ.

[13] **Tuần này**

[14] Tuần này là một tuần đặc biệt. Chúng ta đã dành hai tuần gần đầu khoá học để nói về việc cân bằng các game bắc cầu (transitive), rồi hai tuần tiếp theo để nói về xác suất (probability). Tuần này chúng ta sẽ kết nối cả hai thứ đó lại với nhau, và thắt một chiếc nơ thật đẹp lên trên.

[15] Tuần này nói về cân bằng theo tình huống (situational balancing). Cân bằng theo tình huống là gì? Ý tôi là đôi khi chúng ta có những thứ mang tính bắc cầu, kiểu kiểu vậy, nhưng giá trị của chúng lại thay đổi theo thời gian hoặc phụ thuộc vào tình huống.

[16] Một ví dụ là sát thương diện rộng. Bạn sẽ kỳ vọng một thứ gây 500 sát thương lên nhiều kẻ địch cùng lúc phải có giá trị hơn một thứ chỉ gây 500 sát thương lên một mục tiêu đơn lẻ, nếu mọi yếu tố khác đều như nhau. Nhưng nó có giá trị hơn *bao nhiêu*? Chà, còn tuỳ. Nếu bạn chỉ đang đánh với một kẻ địch duy nhất, một đấu một, thì nó *chẳng* có giá trị hơn chút nào. Nếu bạn đang đánh với năm mươi kẻ địch tụm lại thành một bầy đông nghịt, thì nó có giá trị gấp *50x*. Có thể ở vài đoạn trong game của bạn có những bầy 50 kẻ địch, còn những lúc khác bạn chỉ đánh một con trùm đơn độc. Làm sao bạn cân bằng một thứ như thế?

[17] Hoặc hãy xét một hiệu ứng phụ thuộc vào *những gì đối thủ của bạn làm*. Chẳng hạn, có một lá bài trong *Magic: the Gathering* tên là *Karma*, gây 1 sát thương cho đối thủ mỗi lượt ứng với mỗi lá Swamp của họ đang trên bàn. Đối đầu với một người chơi có 24 lá Swamp trong bộ bài, chỉ riêng lá bài này thôi cũng có thể tiễn họ chết chắc, chết cực nhanh. Đối đầu với một người chơi chẳng có lá Swamp nào, lá bài này hoàn toàn vô dụng. (Ờ thì, nó vô dụng *trừ khi* bạn có *những* lá bài khác trong bộ bài có thể biến đất của họ thành Swamp, trong trường hợp đó giá trị của *Karma* lại phụ thuộc vào khả năng bạn kết hợp nó với các hiệu ứng bài khác mà bạn có thể rút được hoặc không.) Dù trong trường hợp nào, khả năng gây sát thương của lá bài này cũng thay đổi từ lượt này sang lượt khác và từ ván này sang ván khác.

[18] Hoặc hãy nghĩ đến các hiệu ứng hồi máu trong hầu hết các game: chúng hoàn toàn vô dụng nếu bạn đang đầy máu sẵn rồi, nhưng lại có thể tạo ra ranh giới giữa thắng và thua nếu bạn đang đánh một con quái sắp chết, còn bản thân bạn cũng sắp chết, và bạn cần vắt thêm đúng một hành động nữa để hạ gục nó trước khi nó hạ gục bạn.

[19] Trong mỗi trường hợp trên, việc tìm ra chi phí đúng trên đường cong chi phí (cost curve) phụ thuộc vào tình huống bên trong game, đó là lý do tôi gọi nó là cân bằng *theo tình huống*. Vì vậy một yếu tố có thể cân bằng, hoặc quá yếu (underpowered) hay quá mạnh (overpowered), tất cả đều tuỳ thuộc vào bối cảnh. Làm sao chúng ta cân bằng một thứ buộc phải có chi phí cố định, dù nó mang lại lợi ích thay đổi? Câu trả lời ngắn gọn là, chúng ta dùng xác suất để tính ra *giá trị kỳ vọng* (expected value) của thứ đó — và đó cũng là lý do tôi đã dành hai tuần xây nền cho tất cả những điều này. Còn câu trả lời dài dòng là… chuyện phức tạp lắm, nên tôi mới dành hẳn một phần mười khoá học này cho chủ đề này.

[20] **Playtest: Giải pháp tối thượng?**

[21] Thực ra có rất nhiều phương pháp khác nhau để cân bằng theo tình huống. Tiếc là vì câu trả lời cho "nó có giá trị bao nhiêu?" luôn là "còn tuỳ!", nên cách tiếp cận tốt nhất vẫn là playtest kỹ lưỡng để tìm xem các tình huống khác nhau rơi vào đâu trên đường cong chi phí của bạn. Nhưng như đã nói trước đây, trong Thế giới Thực chúng ta không phải lúc nào cũng có ngân sách playtest vô hạn, và ngay cả khi *có* ngân sách vô hạn thì ta vẫn phải bắt đầu từ *một chỗ nào đó*, nên ít nhất ta cũng cần đưa ra dự đoán tốt nhất có thể — và có vài cách để làm điều đó. Thế nên "playtest, playtest, playtest" là một lời khuyên hay và là một câu trả lời đơn giản, nhưng chưa phải câu trả lời trọn vẹn.

[22] **Một ví dụ đơn giản: d20**

[23] Hãy bắt đầu với một tình huống rất đơn giản. Đây thực sự là một câu tôi từng được hỏi trong một buổi phỏng vấn xin việc (và đúng, tôi đã đậu), nên tôi biết chắc nó phải có ích cho việc gì đó.

[24] Sau đây là một phiên bản đã được đơn giản hoá rất, *rất* nhiều của hệ thống chiến đấu d20, vốn được dùng trong *D&D* 3.0 trở lên. Cách hoạt động như sau: mỗi nhân vật có hai chỉ số, Base Attack Bonus (hay "BAB", mặc định là 0) và Armor Class (hay "AC", mặc định là 10). Mỗi vòng, mỗi nhân vật được thực hiện một đòn tấn công vào một đối thủ. Để tấn công, họ tung 1d20, cộng thêm BAB của mình, rồi so sánh tổng với AC của mục tiêu. Nếu tổng của người tấn công lớn hơn hoặc bằng, họ đánh trúng và gây sát thương; nếu không, họ đánh trượt và chẳng có gì xảy ra thêm. Vậy theo mặc định khi không có điểm cộng nào, bạn sẽ đánh trúng khoảng 55% số lần.

[25] Câu hỏi đặt ra là: BAB và AC có cân bằng nhau không? Tức là, nếu tôi cho bạn thêm +1 vào đòn tấn công, điều đó có tương đương với +1 AC không? Hay một trong hai thứ mạnh hơn thứ kia? Nếu lúc này tôi đang phỏng vấn tuyển bạn vào làm, bạn sẽ trả lời thế nào? Hãy nghĩ thử một lát trước khi đọc tiếp.

[26] *Đâu là tài nguyên trung tâm?*

[27] Đây là lời giải của tôi (lời giải của bạn có thể khác). Đầu tiên, tôi nhận ra mình không biết bạn gây bao nhiêu sát thương, hay bạn có bao nhiêu máu (tức là bạn chịu được bao nhiêu đòn đánh trúng, và bạn phải đánh trúng kẻ khác bao nhiêu lần để hạ gục nó). Nhưng giả sử những thứ này bằng nhau (hoặc tương đương nhau), thì chuyện đó thực ra không quan trọng. Dù bạn phải đánh trúng kẻ địch 1 lần, 5 lần hay 10 lần để hạ gục nó, miễn là bạn cũng dễ bị tổn thương ngang ngửa như thế, bạn sẽ đánh trúng kẻ địch theo một tỷ lệ phần trăm nhất định. Và chúng cũng sẽ đánh trúng bạn theo một tỷ lệ phần trăm nhất định. Suy cho cùng thì thế này: bạn muốn tỷ lệ đánh trúng của mình cao hơn của chúng. Tỷ lệ đánh trúng chính là tài nguyên trung tâm mà mọi thứ phải được cân bằng theo.

[28] Nếu cả tôi và kẻ địch đều có 5% cơ hội đánh trúng nhau, thì trung bình cả hai chúng tôi sẽ rất hiếm khi đánh trúng nhau. Nếu cả hai đều có 95% cơ hội đánh trúng nhau, chúng tôi sẽ đánh trúng nhau gần như mọi lượt. Nhưng dù thế nào, chúng tôi cũng ăn miếng trả miếng với tần suất ngang nhau, nên chẳng bên nào có lợi thế thực sự so với bên kia.

[29] *Dùng tài nguyên trung tâm để suy ra cân bằng*

[30] Vậy AC và BAB có cân bằng không? +1 BAB cho tôi +5% cơ hội đánh trúng, còn +1 AC cho tôi -5% vào cơ hội đánh trúng của đối thủ, nên nếu tôi chỉ đánh một mình với một đối thủ duy nhất, một đấu một, thì cả hai đúng là tương đương nhau. Dù chọn cách nào, tỷ lệ đánh trúng *tương đối* giữa hai bên đều thay đổi đúng bằng một lượng như nhau. (Một ngoại lệ là nếu tỷ lệ đánh trúng của bên nào đó vượt trên 100% hoặc tụt xuống dưới 0%, khi ấy các điểm cộng thêm chẳng còn tác dụng gì nữa. Có lẽ đây là lý do mức mặc định là +0 BAB, 10 AC, để phải cần *rất nhiều* điểm cộng và cực kỳ khó chạm tới ngưỡng đó. Tạm thời hãy bỏ qua trường hợp cực đoan này.)

[31] Thế nếu tôi *không* đánh một đấu một thì sao? Nếu nhân vật của tôi đi một mình, và có tới *bốn* kẻ địch vây quanh thì sao? Lúc này tôi chỉ được tấn công một lần ứng với mỗi *bốn* lần kẻ địch tấn công, nên +1 AC lúc này mạnh hơn nhiều, vì tôi có số lần tung liên quan đến AC nhiều gấp bốn lần số lần tung liên quan đến BAB.

[32] Hoặc ngược lại thì sao, tôi ở trong một nhóm bốn nhà thám hiểm hội đồng một gã khổng lồ đơn độc? Ở đây, giả sử gã khổng lồ mỗi lần chỉ đánh được một người trong chúng tôi, thì +1 BAB mạnh hơn vì cả bốn người chúng tôi đều tấn công mỗi vòng, nhưng chỉ một người trong số đó thực sự bị tấn công.

[33] Trên thực tế, trong hầu hết các ván *D&D*, các GM rất thích đặt nhóm nhà thám hiểm của mình vào những tình huống bị áp đảo về quân số; làm vậy nghe có vẻ hoành tráng hơn. (Ít nhất đó là theo kinh nghiệm của tôi.) Điều này có nghĩa là trong thực chiến hằng ngày, AC mạnh hơn BAB; hai chỉ số này *không* tương đương nhau trên đường cong chi phí, dù bản thân game lại cư xử như thể chúng ngang hàng.

[34] Nào, như tôi đã nói, đây chỉ là một sự đơn giản hoá quá mức; nó hoàn toàn không phản ánh sự cân bằng *thực sự* của *D&D*. Nhưng ta vẫn thấy được một điều thú vị ngay cả từ hệ thống cực kỳ đơn giản này: giá trị của tấn công cao hơn nếu bạn đông hơn đối thủ, còn giá trị của phòng thủ cao hơn nếu bạn ít hơn đối thủ. Và nếu ta gắn các giá trị chi phí và lợi ích bằng số vào tỷ lệ đánh trúng, ta thậm chí có thể tính được những giá trị này mạnh hơn *bao nhiêu*, dưới dạng một hàm theo mức độ bạn áp đảo hay bị áp đảo về số lượng.

[35] **Ý nghĩa đối với thiết kế game**

[36] Nếu bạn đang thiết kế một game mà bạn biết trước người chơi sẽ chạm trán những gì – chẳng hạn một game FPS hay RPG có các màn chơi được thiết kế thủ công – thì bạn có thể dùng hiểu biết của mình về những thử thách sắp tới để cân bằng các chỉ số. Trong hệ thống d20 đơn giản hoá của chúng ta chẳng hạn, nếu bạn biết người chơi chủ yếu đánh các trận bị áp đảo về quân số, bạn có thể điều chỉnh AC trên đường cong chi phí sao cho nó có giá trị cao hơn và vì thế tốn chi phí hơn.

[37] Một việc khác bạn có thể làm, nếu bạn muốn AC và BAB tương đương và cân bằng với nhau, là thay đổi sự pha trộn giữa các cuộc chạm trán trong game sao cho người chơi bị áp đảo khoảng một nửa thời gian, và áp đảo kẻ địch khoảng một nửa thời gian. Ngoài việc làm các chỉ số cân bằng hơn, cách này còn tăng thêm giá trị chơi lại cho game của bạn: đi hết game với BAB cao sẽ mang lại một trải nghiệm rất khác so với đi hết game với AC cao; trong mỗi trường hợp, một số cuộc chạm trán sẽ khó hơn nhiều so với những cuộc khác, mang lại cho người chơi một góc nhìn khác và mức độ thử thách khác trong từng trận đấu.

[38] **Chi phí chuyển đổi**

[39] Điều gì xảy ra nếu *D&D* hoạt động theo kiểu bạn có thể tự do chuyển đổi AC sang BAB ở đầu mỗi trận chiến, và ngược lại? Đột nhiên chúng gần như tương đương với nhau, và bỗng chốc một điểm thưởng +1 cho *bất kỳ chỉ số nào trong hai cái đó* lại trở nên mạnh mẽ và đa dụng (versatile) hơn nhiều so với bất kỳ điểm thưởng nào khác trong phần còn lại của game.

[40] Được rồi, có thể bạn chẳng làm được thế trong *D&D* thật, nhưng có rất nhiều game cho phép bạn đổi qua lại giữa thứ theo tình huống này với thứ theo tình huống khác. Game bắn súng góc nhìn thứ nhất (FPS) là một ví dụ phổ biến, nơi bạn có thể mang theo nhiều vũ khí cùng lúc: có thể là một khẩu súng phóng tên lửa để trị mục tiêu lớn di chuyển chậm hoặc đám đông kẻ địch, một khẩu súng bắn tỉa dùng ở tầm xa cho mục tiêu đơn lẻ, và một con dao cho cận chiến. Mỗi vũ khí này hữu ích *theo tình huống* ở một số thời điểm, nhưng miễn là bạn có thể chuyển từ khẩu này sang khẩu khác với độ trễ tối thiểu, thì *tổng hợp* năng lực của các vũ khí mới là thứ quan trọng chứ không phải giới hạn của *từng* vũ khí riêng lẻ.

[41] Nói vậy, giả sử chúng ta tăng chi phí chuyển đổi vũ khí lên cao hơn, chẳng hạn mất 10 giây trễ để cất một vũ khí vào ba lô rồi lấy vũ khí khác ra (nghĩ kỹ thì nghe thực tế hơn hẳn – ý tôi là, nghiêm túc đấy, nếu bạn vác theo mười khẩu súng hạng nặng bên người mà đổi được ngay không chút chậm trễ, thì chính xác là bạn nhét hết đống đó vào đâu?). Đột nhiên những giới hạn của từng vũ khí riêng lẻ đóng vai trò lớn hơn nhiều, và một khẩu vũ khí đa năng duy nhất có thể rốt cuộc lại mạnh hơn cả một "bàn tiệc" vũ khí theo tình huống. Nhưng ngược lại, nếu bạn cho đổi vũ khí tức thời theo thời gian thực, thì một đống vũ khí mà mỗi món là công cụ hoàn hảo cho một tình huống cụ thể sẽ tốt hơn nhiều so với một vũ khí kiểu biết tuốt mà chẳng giỏi thứ nào.

[42] Bài học ở đây là gì? Chúng ta có thể tác động vào sự cân bằng theo tình huống của một game chỉ bằng cách chỉnh sửa chi phí chuyển đổi giữa các công cụ, vũ khí, cách phân bổ chỉ số hoặc chiến lược tổng thể khác nhau.

[43] Về lý thuyết chung thì ổn rồi đấy, nhưng các con số thực tế vận hành ra sao? Hãy cùng xem…

[44] **Ví dụ: Không thể chuyển đổi**

[45] Hãy xét một trường hợp cực đoan, khi bạn *hoàn toàn* không thể chuyển đổi chiến lược. Một ví dụ có thể là một game RPG nơi bạn chỉ được phép mang một vũ khí và trang bị một bộ giáp tại một thời điểm, và cứ mỗi khi bạn nhận món mới thì món cũ tự động bị vứt bỏ. Ở đây, phép tính khá thẳng thắn, vì đây là lựa chọn duy nhất của bạn, nên ta phải xét nó trên toàn bộ mọi tình huống. Nó rất giống một phép tính giá trị kỳ vọng.

[46] Vậy, bạn hãy tự hỏi: trong những tình huống nào thì vật phẩm này có giá trị lớn hơn hoặc nhỏ hơn, và chênh lệch bao nhiêu? Bạn gặp những tình huống đó thường xuyên đến mức nào? Nhân lên rồi cộng tất cả lại.

[47] Đây là một ví dụ đơn giản, có phần dàn dựng để minh hoạ phép toán: giả sử bạn có một thanh kiếm gây sát thương gấp đôi lên Rồng. Giả sử 10% các trận chiến có ý nghĩa trong game của bạn là đánh với Rồng. Hãy giả định rằng trong game này, sát thương có quan hệ tuyến tính (linear) với đường cong chi phí của bạn, nên nhân đôi sát thương của một thứ sẽ làm nó tốt lên đúng gấp đôi.

[48] Vậy, 90% thời gian thanh kiếm này bình thường, 10% thời gian nó tốt gấp đôi. 90%\*1.0 + 10%\*2.0 = 110% chi phí. Do đó trong trường hợp này, "sát thương gấp đôi lên rồng" là hệ số điều chỉnh +10% vào chi phí cơ bản.

[49] Một ví dụ khác: bạn có một thanh kiếm mạnh gấp 1.5x các thanh kiếm khác cùng hạng, nhưng nó chỉ gây một nửa sát thương lên Troll. Và hãy giả định thêm rằng một nửa sát thương thực sự là một gánh nặng khổng lồ; nó tước mất nguồn gây sát thương chính của bạn, buộc bạn phải dựa vào các nguồn khác kém hiệu quả hơn, và làm tăng mạnh khả năng bạn sẽ chết thảm nếu đụng độ một con troll vào lúc không hay. Nên trong trường hợp này, cứ cho rằng "một nửa sát thương" thực sự biến thanh kiếm thành một *điểm trừ ròng*. Nhưng cũng hãy giả sử troll khá hiếm, chỉ khoảng 5% số cuộc chạm trán trong game là gặp troll.

[50] Vậy nếu một thanh kiếm thông thường ở cấp độ này có lợi ích là 100 (theo đường cong chi phí hiện có của bạn), thì thanh kiếm mạnh gấp 1.5x sẽ có lợi ích là 150, và có lẽ một thanh kiếm *không phát huy tác dụng* thực tế lại mang một *chi phí* là 250, vì bị tóm gọn đúng lúc "hạ kiếm", nói theo kiểu ví von, thực sự chí mạng đến vậy. Phép toán cho ra: 95%\*150 + 5%\*(-250) = 130. Vậy thanh kiếm này có lợi ích là 130, hay cao hơn 30% so với một thanh kiếm thông thường.
