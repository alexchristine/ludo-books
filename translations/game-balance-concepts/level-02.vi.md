# Level 2: Quan hệ số học

Nguyên tác: https://gamebalanceconcepts.wordpress.com/2010/07/14/level-2-numeric-relationships/ (Ian Schreiber, CC BY 3.0)

[1] **Thông báo khoá học**

[2] Như đã hẹn tuần trước, việc đăng ký khoá học trả phí hiện đã đóng. Nếu bây giờ bạn mới tìm thấy blog này, tôi rất tiếc, nhưng dù sao thì bạn cũng chẳng muốn bắt đầu muộn hai tuần đâu. Nếu bạn đến muộn, lời khuyên tốt nhất tôi có thể dành cho bạn là hãy bắt đầu đọc blog này từ đầu và đuổi kịp tiến độ bất cứ lúc nào có thể.

[3] **Đọc thêm / Chơi thêm**

[4] Tuần này không có gì ngoài bài viết này… nhưng lát nữa bạn sẽ phải đọc thêm một chút cho phần “bài tập về nhà” (homework) để bù lại.

[5] **Chủ đề tuần này**

[6] Tuần này, tôi sẽ nói về các loại con số khác nhau mà bạn thấy trong game và cách phân loại chúng. Điều này sẽ rất quan trọng về sau, bởi bạn không thể thực sự biết cách cân bằng (balance) một game hay chọn ra những con số đúng nếu trước hết chưa biết mình đang làm việc với loại số nào. Đôi khi, một thay đổi cân bằng đơn giản chỉ là thay loại số này bằng loại số khác, nên hiểu rõ có những *loại* số nào và hình thành trực giác về cách chúng vận hành là điều chúng ta cần nắm trước mọi thứ khác.

[7] Cụ thể hơn, chúng ta sẽ khảo sát *mối quan hệ* giữa các con số. Các con số trong game không tồn tại tách biệt trong chân không. Chúng chỉ có ý nghĩa khi đặt trong mối liên hệ với nhau. Ví dụ, giả sử tôi nói với bạn rằng nhân vật chính trong một game gây ra 5 sát thương khi tấn công. Điều đó chẳng cho bạn biết gì cả, trừ phi bạn biết kẻ địch chịu được bao nhiêu sát thương trước khi gục ngã. Lúc này bạn có hai con số, Sát thương (Damage) và Điểm sinh lực (Hit Points), và mỗi con số chỉ có ý nghĩa khi gắn với con số kia.

[8] Hoặc, giả sử tôi nói rằng một thanh kiếm có giá 250 Gold. Điều đó chẳng có nghĩa lý gì, cho đến khi tôi bảo rằng người chơi (player) thường xuyên nhặt được những túi chứa hàng nghìn Gold nằm rải rác khắp vùng quê — khi ấy bạn sẽ biết thanh kiếm đó rẻ. Hoặc, tôi nói rằng người chơi chỉ nhận được tối đa 1 Gold khi thắng mỗi trận đánh — thế thì nó lại quá đắt. Ngay cả trong cùng một game, giá trị tương đối của một thứ cũng có thể thay đổi; có lẽ 250 Gold là cả một gia tài ở đầu game, nhưng về cuối game lại chỉ là tiền lẻ. Trong *World of Warcraft*, 1 Gold từng là một khoản kha khá, nhưng ngày nay phải tốn hàng chục hay hàng trăm Gold mới mua được những món đồ thực sự đỉnh.

[9] Nói vậy rồi, thì các con số có thể liên hệ với nhau theo những cách nào?

[10] **Quan hệ đồng nhất và tuyến tính**

[11] Loại quan hệ có lẽ là đơn giản nhất, thứ mà dân mê toán gọi là quan hệ *đồng nhất* (identity), là khi hai giá trị thay đổi theo cách hoàn toàn giống hệt nhau. Cộng thêm +1 vào giá trị này tương đương với cộng thêm +1 vào giá trị kia. Xét về mục đích cân bằng game (game balance), bạn có thể coi hai giá trị này là như nhau.

[12] Hẳn bạn sẽ nghĩ rằng trong trường hợp như vậy, cứ làm thành một giá trị duy nhất là xong, nhưng có những tình huống việc giữ hai giá trị khác nhau tình cờ có tỷ lệ quy đổi một-đổi-một lại rất hợp lý. Chẳng hạn, *Ultima III: Exodus* có Food, thứ mỗi nhân vật cần để không chết đói trong hầm ngục. Bạn không bao giờ nhặt được thực phẩm rơi ra từ quái, mà chỉ có thể mua từ người bán đồ ăn trong thị trấn. Food giảm dần theo thời gian và không có giá trị nào khác (cũng không thể bán hay đổi lấy thứ gì khác); mục đích duy nhất của nó là đóng vai trò như một dòng tiêu hao chậm rãi và liên tục lên tài nguyên (resource) của bạn. Mỗi nhân vật cũng có Gold, thứ họ kiếm được khi phiêu lưu. Khác với thực phẩm, Gold không bị hao hụt theo thời gian và rất đa dụng (versatile) (bạn có thể dùng để hối lộ lính canh, mua gợi ý, mua vũ khí hay giáp… hoặc mua Food). Dù đây rõ ràng là hai giá trị tách biệt phục vụ những mục đích rất khác nhau trong game, mỗi đơn vị Food lại có giá 1 Gold (10 Food tốn 10 Gold, 1000 Food tốn 1000 Gold, cứ thế tiếp tục). Food và Gold có quan hệ đồng nhất… dù trong trường hợp này là quan hệ một chiều, vì bạn có thể đổi Gold sang Food chứ không thể làm ngược lại.

[13] Trường hợp tổng quát hơn của quan hệ đồng nhất là quan hệ *tuyến tính* (linear), trong đó tỷ lệ quy đổi giữa hai giá trị là một hằng số. Nếu một phép hồi máu luôn tốn 5 MP và hồi chính xác 50 HP, thì giữa MP và HP có quan hệ tuyến tính 1-đổi-10. Nếu bạn có thể bỏ ra 100 Gold để nhận +1 Dexterity, thì giữa Gold và Dexterity có quan hệ tuyến tính 100-đổi-1. Cứ thế tiếp tục.

[14] Lưu ý rằng tính đến lúc này chúng ta đang tạm bỏ qua các trường hợp mối quan hệ mang một phần yếu tố ngẫu nhiên (chẳng hạn phép hồi máu đó hồi trong khoảng từ 25 đến 75 HP, chọn ngẫu nhiên mỗi lần dùng). Tính ngẫu nhiên (randomness) là chủ đề ta sẽ đi sâu trong vài tuần nữa, nên hiện tại cứ tạm gạt nó sang một bên cho tiện.

[15] **Quan hệ luỹ thừa và tam giác**

[16] Đôi khi, quan hệ tuyến tính không phù hợp với game của bạn. Bạn có thể gặp mối quan hệ có lợi ích tăng dần hoặc giảm dần.

[17] Ví dụ, giả sử người chơi có thể chi tài nguyên để có thêm hành động trong một game chiến thuật theo lượt. Thêm một hành động có thể chỉ là một lợi thế nhỏ, nhưng thêm ba hay bốn hành động thì chẳng khác nào có nguyên một lượt chơi nữa — cảm giác nó mạnh hơn gấp nhiều lần so với 3 hay 4 lần một hành động đơn lẻ. Đây chính là lợi ích tăng dần: mỗi hành động mua thêm lại giá trị hơn hành động trước đó. Do vậy, bạn sẽ muốn *chi phí* (cost) của mỗi hành động thêm tăng lên khi người chơi mua càng nhiều.

[18] Hoặc, có thể bạn có một game mà người chơi có động lực tiêu hết tiền trong game ở mỗi lượt để theo kịp đối thủ, và việc tích trữ tiền mặt đi kèm chi phí cơ hội thực sự (tức là họ bỏ lỡ những cơ hội lẽ ra đã nắm được nếu đem tiêu số tiền đó). Trong trường hợp này, mua nhiều thứ cùng một lúc thực ra không tốt bằng mua lẻ từng món, nên việc giảm giá cho người chơi khi “mua sỉ” là hoàn toàn hợp lý. Ở đây ta có lợi ích giảm dần, khi mỗi món mua thêm lại kém hữu ích hơn món trước.

[19] Trong những trường hợp như vậy, bạn cần một quan hệ số học (numeric relationship) làm tăng hoặc giảm tỷ lệ quy đổi tuỳ theo bạn đổi nhiều hay ít trong một lần. Cách đơn giản nhất để làm điều này là quan hệ *luỹ thừa* (exponential): khi bạn cộng vào một giá trị, hãy nhân giá trị kia lên. Một ví dụ là nhân đôi: với mỗi +1 bạn thêm vào giá trị này, hãy *nhân đôi* giá trị kia. Cách này tạo ra mối quan hệ trong đó mua 1, 2, 3, 4 hoặc 5 đơn vị của một thứ sẽ tốn lần lượt là 1, 2, 4, 8 hoặc 16. Như bạn thấy đấy, các con số phình to lên rất nhanh khi làm kiểu này.

[20] Vì các con số lớn lên tới mức không thể kiểm soát rất nhanh, bạn phải cẩn thận khi dùng quan hệ luỹ thừa. Ví dụ, hầu như mọi lá bài trong bất kỳ game bài sưu tầm (Collectible Card Game) nào tôi từng chơi có chứa chữ “double” (nhân đôi) ở đâu đó (kiểu như một lá bài nhân đôi một chỉ số nào đó của lá bài khác) rốt cuộc đều trở nên quá mạnh. Nghĩ nhanh thì tôi chỉ nhớ ra đúng một ngoại lệ, và đó là một canh bạc được ăn cả ngã về không: nó nhân đôi sức tấn công của bạn, nhưng rồi khiến bạn thua ngay cuối lượt nếu vẫn chưa thắng! Bài học ở đây là phải hết sức, *hết sức* cẩn trọng khi sử dụng quan hệ luỹ thừa.

[21] Thế nếu bạn muốn một thứ tăng dần, nhưng không nhanh như luỹ thừa thì sao? Một mô thức phổ biến trong thiết kế game (game design) là quan hệ *tam giác* (triangular). Nếu bạn chưa quen với thuật ngữ này, ít nhất chắc bạn cũng từng thấy dãy số sau:

[22] 1, 3, 6, 10, 15, 21, 28, …

[23] Đó là dãy số tam giác kinh điển (gọi như vậy vì có nhiều cách biểu diễn trực quan nó bằng hình tam giác). Trong ví dụ lúc nãy của chúng ta, có thể hành động thêm đầu tiên tốn 1 tài nguyên; hành động tiếp theo tốn 2 (nâng tổng cộng dồn lên 3), hành động kế tiếp tốn 3 (tổng là 6), và cứ thế tiếp tục.

[24] Một điểm thú vị đáng chú ý ở dãy số tam giác là khi bạn nhìn vào hiệu số giữa từng cặp số liên tiếp. Hiệu giữa hai số đầu tiên (1 và 3) là 2. Hiệu giữa hai số tiếp theo (3 và 6) là 3. Hiệu tiếp theo (giữa 6 và 10) là 4. Như vậy các hiệu số liên tiếp có tính *tuyến tính*: chúng tuân theo quy luật 1, 2, 3, 4…

[25] Số tam giác thường là một lựa chọn khởi đầu khá tốt cho chi phí tăng dần. Còn nếu bạn muốn chi phí giảm dần, khi một thứ lúc đầu đắt rồi càng về sau càng rẻ thì sao? Trong trường hợp đó, hãy xác định món đầu tiên nên có giá bao nhiêu, rồi cho mỗi món sau rẻ hơn 1 đơn vị. Ví dụ, giả sử bạn quyết định món Widget đầu tiên có giá 7 Gold. Khi đó hãy thử cho món thứ hai giá 6 Gold (tổng là 13), món thứ ba giá 5 Gold (tổng là 18), cứ thế tiếp tục.

[26] Lưu ý rằng trong trường hợp này, rốt cuộc bạn sẽ chạm đến điểm mà mỗi món kế tiếp có giá bằng không (thậm chí âm), nghe hơi nực cười. Thực ra đây là chuyện rất thường gặp trong cân bằng game: khi bạn dùng một công thức toán học, sự cân bằng sẽ bị phá vỡ ở các ngưỡng cực trị toán học. Giải pháp thiết kế là đặt ra các giới hạn cứng cho công thức, sao cho bạn không bao giờ chạm tới những ngưỡng cực trị đó. Trong ví dụ Widget ở trên, có lẽ đơn giản là không cho người chơi mua quá 3 hoặc 4 Widget cùng một lúc.

[27] **Các quan hệ số học khác**

[28] Dù quan hệ tuyến tính và tam giác nằm trong số những dạng phổ biến nhất trong game, chúng không phải là những lựa chọn duy nhất. Thực tế, có vô số quan hệ số học khả dĩ. Nếu không có quan hệ quen thuộc nào phù hợp với game của bạn, hãy tự tạo ra quan hệ riêng cho mình!

[29] Có thể bạn có những đỉnh chi phí nhất định, nơi một số ngưỡng cụ thể đắt hơn những ngưỡng khác vì chúng có ý nghĩa đặc biệt trong game. Ví dụ, nếu mọi thứ trong game của bạn đều có 5 điểm sinh lực (hit points), thì giữa việc gây 4 sát thương và 5 sát thương thực sự có một khác biệt khổng lồ, nên điểm sát thương thứ 5 đó hẳn sẽ tốn chi phí cao hơn nhiều so với mức bạn thường dự đoán. Bạn cũng có thể tạo ra các dao động, trong đó vài mốc số lượng cụ thể đặc biệt rẻ (hoặc đắt). Bạn có thể tạo ra bất kỳ tỷ lệ nào giữa hai giá trị mà bạn muốn… nhưng hãy làm vậy khi đã hiểu rõ tác động của nó lên trải nghiệm chơi!

[30] **Các mối quan hệ trong hệ thống**

[31] Các giá trị đơn lẻ trong game thường tồn tại bên trong những hệ thống lớn hơn. Bằng cách phân tích tất cả các con số khác nhau cùng mối quan hệ giữa chúng trong các hệ thống của game, ta có thể thu được nhiều hiểu biết sâu sắc về cách game đó được cân bằng.

[32] Hãy lấy một ví dụ đơn giản: tựa game *Dragon Warrior* đầu tiên trên hệ máy NES. Trong hệ thống chiến đấu của game, bạn có bốn chỉ số chính: Hit Points (HP), Magic Points (MP), Attack và Defense. Đây là một game đánh tiêu hao; bạn khám phá các khu vực trong game, và cứ đi vài bước lại bị kẻ địch tấn công. Bạn thua nếu HP của mình bị giảm về không.

[33] Tất cả những con số này liên hệ với nhau thế nào? Các trận đụng độ ngẫu nhiên liên hệ với HP: mỗi trận đụng độ làm giảm HP (bạn cũng có thể nói theo chiều ngược lại: bằng cách đi loanh quanh và lao vào các trận đánh, về cơ bản bạn đang đổi HP lấy các trận đụng độ). Đây là một mối quan hệ nghịch biến, vì càng nhiều trận đụng độ thì HP càng ít đi.

[34] Có một mối quan hệ thuận giữa HP và Defense: Defense càng cao, bạn càng chịu ít sát thương hơn, nghĩa là HP của bạn trụ được lâu hơn. Xét về hiệu quả, tăng Defense tương đương với việc tự cộng thêm cho mình một lượng lớn HP.

[35] Trớ trêu thay, ta cũng thấy mối quan hệ y hệt như vậy giữa HP và Attack. Chỉ số Attack càng cao, bạn càng hạ gục kẻ địch nhanh hơn. Hạ gục kẻ địch nhanh hơn nghĩa là nó có ít cơ hội gây sát thương lên bạn hơn, nên bạn mất ít máu hơn. Do đó, với Attack cao hơn, bạn có thể sống sót qua nhiều trận đánh hơn.

[36] MP là một trường hợp thú vị, bởi bạn có thể dùng nó cho rất nhiều việc. Có những phép hồi máu chuyển đổi trực tiếp MP thành HP. Có những phép tấn công gây sát thương (hy vọng là cao hơn đòn đánh thường của bạn); giống như chỉ số Attack cao hơn, chúng kết thúc trận đấu sớm hơn, tức là giúp bảo toàn HP của bạn. Có những phép cường hoá/làm suy yếu (buff/debuff) cũng giảm lượng sát thương bạn phải nhận trong trận. Có những phép dịch chuyển tức thời đưa bạn vượt qua quãng đường dài để khỏi phải đụng độ dọc đường, nên một lần nữa chúng lại có tác dụng bảo toàn HP. Vì vậy, dù MP rất đa dụng, hầu như mọi công dụng của nó đều xoay quanh việc chuyển đổi nó (trực tiếp hoặc gián tiếp) thành HP.

[37] Nếu vẽ tất cả ra giấy, bạn sẽ thấy mọi thứ — Attack, Defense, MP, các trận đụng độ quái vật — đều liên kết trực tiếp với HP. Với tư cách là điều kiện thua của game, các nhà thiết kế game (game designer) đã đặt chỉ số HP ở ngay trung tâm của mọi thứ! Đây là một kỹ thuật phổ biến: biến một tài nguyên duy nhất thành trung tâm của tất cả các tài nguyên còn lại, và tốt nhất là nên biến tài nguyên trung tâm này thành điều kiện thắng hoặc điều kiện thua của game.

[38] Giờ có thêm một điểm thú vị nữa ở đây: hệ thống chiến đấu tương tác với hai hệ thống khác trong game thông qua các trận đụng độ quái vật. Sau khi hạ gục một con quái, bạn nhận được hai thứ: Gold và điểm kinh nghiệm (XP). Hai thứ này lần lượt tương tác với hệ thống kinh tế và hệ thống lên cấp (leveling) trong game.

[39] Hãy xem xét hệ thống lên cấp trước. Tích luỹ đủ XP là bạn sẽ lên cấp, giúp tăng toàn bộ chỉ số (HP, MP, Attack và Defense). Như bạn thấy, điều này tạo ra một vòng phản hồi (feedback loop): đánh bại kẻ địch giúp bạn lên cấp, lên cấp làm tăng chỉ số, nhờ đó bạn lại đánh bại được nhiều kẻ địch hơn. Và thực tế, đây *sẽ* trở thành một vòng phản hồi dương (positive feedback loop) khiến người chơi đạt tới ngưỡng sức mạnh cao rất nhanh, nếu không có một lực đối trọng nào đó trong game. Lực đối trọng ấy thể hiện dưới dạng quan hệ XP-trên-cấp độ tăng dần, nghĩa là bạn cần ngày càng nhiều XP hơn để lên một cấp. Một lực đối trọng khác là thời gian của người chơi; dù người chơi *có thể* đạt cấp tối đa chỉ bằng cách đứng mãi ở những khu vực đầu game đánh đám quái yếu nhất, tốc độ tăng trưởng quá chậm đến mức họ có động lực chấp nhận rủi ro để lên cấp nhanh hơn một chút.

[40] Xét hệ thống kinh tế, Gold được dùng cho một vài mục đích. Công dụng chính của nó là mua trang bị giúp tăng vĩnh viễn Attack hoặc Defense cho người chơi, qua đó về bản chất là quy đổi Gold thành HP cộng thêm vĩnh viễn. Gold cũng có thể dùng để mua vật phẩm tiêu hao, phần lớn có tác dụng tương tự một số phép thuật nhất định, nên bạn có thể (ở mức hạn chế, vì túi đồ chỉ có vài ô) quy đổi Gold thành MP tạm thời. Ở đây ta thấy một vòng phản hồi khác: đánh quái kiếm được Gold, người chơi dùng Gold để tăng chỉ số, giúp họ đánh bại được nhiều quái hơn nữa. Trong trường hợp này, thứ ngăn nó trở thành một vòng phản hồi dương là nó bị giới hạn bởi tiến trình (progression): bạn chỉ có một danh sách trang bị hạn chế để mua, và những món đắt tiền hơn đòi hỏi bạn phải đi tới những khu vực mà đầu game bạn chưa đủ mạnh để đặt chân tới. Và dĩ nhiên, một khi đã mua được bộ trang bị đắt nhất game, số Gold dư ra cũng chẳng giúp ích được bao nhiêu.

[41] Một vòng lặp khác gắn liền với hệ thống kinh tế chính là bản thân tiến trình game. Nhiều khu vực trong game nằm sau những cánh cửa khoá, và để mở chúng bạn phải dùng Gold mua chìa khoá phép thuật. Bạn đánh quái, kiếm Gold, dùng nó mua Keys, rồi dùng những chiếc chìa khoá đó mở ra các khu vực mới có quái mạnh hơn (những con quái sau đó lại cho bạn nhiều Gold/XP hơn nữa). Tất nhiên, chính vòng lặp này cũng bị giới hạn bởi chỉ số của người chơi; mở khoá một khu vực mới đầy những con quái quá mạnh không xử lý nổi thì cũng chẳng giúp ích gì nhiều cho người chơi.

[42] Một nhà thiết kế sẽ cân bằng mọi thứ trong tất cả các hệ thống này như thế nào? Bằng cách quy tất cả mọi thứ về giá trị trung tâm là HP, rồi đem so sánh.

[43] Ví dụ, giả sử bạn có một phép hồi máu và một phép gây sát thương, và bạn muốn biết phép nào tốt hơn. Hãy tính lượng HP mà người chơi sẽ không bị mất nhờ dùng phép gây sát thương để kết thúc trận đánh sớm hơn, rồi so sánh với lượng HP thực sự được hồi lại bởi phép hồi máu. Hoặc, giả sử bạn muốn biết giữa một thanh kiếm cụ thể và một món giáp cụ thể thì cái nào tốt hơn. Một lần nữa, hãy tính xem mỗi món giúp bạn tiết kiệm được bao nhiêu HP cộng thêm.

[44] Nói thế không có nghĩa là mọi thứ trong game phải bằng chằn chặn nhau thì mới cân bằng. Ví dụ, bạn có thể muốn các phép học được ở giai đoạn sau của game có hiệu quả chi phí cao hơn, để người chơi có lý do sử dụng chúng. Bạn cũng có thể muốn những trang bị đắt tiền hơn có hiệu quả chi phí *thấp hơn*, nhằm buộc người chơi thực sự phải bỏ công sức ra để có được chúng. Tuy nhiên, *tại bất kỳ thời điểm nào* trong game, hẳn bạn sẽ muốn các lựa chọn sẵn có lúc đó ít nhất cũng tương đối cân bằng với nhau. Chẳng hạn, nếu người chơi đến một thị trấn mới với vài món trang bị mới, bạn sẽ kỳ vọng chúng có tỷ lệ HP-trên-chi phí xấp xỉ ngang nhau.

[45] **Một ví dụ khác**

[46] Có thể bạn sẽ tự hỏi: nếu kiểu phân tích này hiệu quả với một game nặng về chỉ số như RPG, thì nó có hữu ích cho các thể loại game khác không? Câu trả lời là có. Hãy cùng xem xét một tựa game hành động, phiên bản *Super Mario Bros.* gốc (nổi tiếng từ bản máy thùng arcade và bản NES).

[47] Chúng ta có những loại tài nguyên nào trong *Mario*? Có mạng sống, đồng xu, và thời gian (từ đồng hồ đếm ngược). Còn có cả điểm số nữa. Và rồi còn các đối tượng bên trong game — các khối gạch chứa xu, kẻ địch, v.v. — những thứ đôi khi có lợi hoặc bất lợi cho bạn tuỳ vào tình huống. Hãy bắt đầu phân tích các mối quan hệ này.

- [48] **Đồng xu:** có mối quan hệ 100-đổi-1 giữa Đồng xu và Mạng sống, vì thu thập 100 đồng xu sẽ thưởng thêm một mạng sống. Có mối quan hệ 1-đổi-200 giữa Đồng xu và Điểm số, vì nhặt một đồng xu cho 200 điểm. Có mối quan hệ giữa Khối gạch chứa xu và Đồng xu, ở chỗ mỗi khối gạch cho bạn một số lượng đồng xu nhất định.
- [49] **Thời gian:** có mối quan hệ 100-đổi-1 giữa Thời gian và Điểm số, vì bạn nhận được điểm thưởng thời gian ở cuối mỗi màn chơi. Ngoài ra còn có mối quan hệ nghịch biến giữa Thời gian và Mạng sống, vì hết thời gian sẽ khiến bạn mất một mạng.
- [50] **Kẻ địch:** có mối quan hệ giữa Kẻ địch và Điểm số, vì hạ gục kẻ địch cho bạn từ 100 đến 1000 điểm (tuỳ loại kẻ địch). Có mối quan hệ nghịch biến giữa Kẻ địch và Mạng sống, vì đôi khi một kẻ địch sẽ khiến bạn mất một mạng. (Ở một vài màn chơi chọn lọc có thể có mối quan hệ *thuận* giữa Kẻ địch và Mạng sống, khi dẫm đủ số kẻ địch trong một chuỗi combo sẽ tặng thêm mạng, nhưng đó là trường hợp đặc biệt.)
- [51] **Mạng sống:** có một mối quan hệ kỳ lạ giữa Mạng sống và mọi thứ còn lại, bởi mất một mạng sẽ đặt lại toàn bộ Đồng xu, Thời gian và Kẻ địch trong một màn chơi. Lưu ý rằng vì Đồng xu cho bạn thêm Mạng sống, còn mất một Mạng sống lại đặt lại Đồng xu, nên bất kỳ màn chơi nào có hơn 100 Đồng xu đều sẽ tạo ra một vòng phản hồi dương, nơi bạn có thể cố tình chết, gom hơn 100 Đồng xu, rồi lặp đi lặp lại để có vô hạn mạng. Bản *Super Mario Bros.* gốc không có màn nào như vậy, nhưng *Super Mario 3* thì có.
- [52] **Mối quan hệ giữa Mạng sống và Điểm số:** Không có liên kết *trực tiếp* nào giữa Mạng sống và Điểm số. Tuy nhiên, mất một Mạng sống sẽ đặt lại hàng loạt thứ mang đến cơ hội ghi điểm, nên một cách gián tiếp bạn có thể quy đổi Mạng sống thành Điểm số. Điều thú vị là chuyện này không xảy ra theo chiều ngược lại; khác với những game máy thùng arcade khác thời bấy giờ, bạn không thể kiếm thêm Mạng sống bằng cách đạt Điểm số đủ cao.

[53] Nhìn vào những mối quan hệ này, ta thấy Điểm số thực chất chính là tài nguyên trung tâm trong *Super Mario Bros.* vì mọi thứ đều gắn liền với Điểm số. Điều này rất hợp lý trong bối cảnh các game arcade đời đầu, khi điều kiện thắng không phải là “phá đảo game”, mà là “đạt điểm cao nhất”.

[54] Bạn sẽ cân bằng những tài nguyên này với nhau như thế nào? Có một vài cách. Bạn có thể tính xem người chơi tiêu diệt bao nhiêu kẻ địch và mức độ rủi ro tương đối của chúng (tức là kẻ địch nào khó diệt hơn và kẻ địch nào dễ hạ gục bạn hơn). Hãy so sánh điều đó với số đồng xu bạn tìm thấy trong một màn chơi điển hình, cũng như lượng thời gian còn lại thông thường khi bạn hoàn thành màn chơi. Sau đó, bạn có thể thay đổi lượng điểm trao cho người chơi từ mỗi yếu tố này (tạo ra thay đổi toàn cục trong suốt game), hoặc thay đổi số lượng đồng xu và kẻ địch, lượng thời gian, hay độ dài của một màn chơi (tạo ra thay đổi cục bộ trong từng màn riêng lẻ). Bất kỳ kỹ thuật nào trong số này đều có thể được dùng để điều chỉnh tổng điểm kỳ vọng của người chơi, cũng như mức độ đóng góp của từng hoạt động (nhặt xu, dẫm kẻ địch, hoàn thành nhanh) vào điểm số cuối cùng.

[55] Khi thiết kế một game, hãy nhớ rằng bạn *có thể* điều chỉnh lại các tài nguyên của mình, thậm chí loại bỏ hẳn một tài nguyên hoặc đổi tài nguyên trung tâm sang thứ khác. Dòng game *Mario* đã vượt qua thay đổi này rất ngoạn mục; các phần tiếp theo sau bản gốc đã loại bỏ hoàn toàn Điểm số, và về sau mọi thứ đều xoay quanh Mạng sống.

[56] **Tương tác giữa các mối quan hệ**

[57] Khi bạn tạo thành các chuỗi hoặc vòng lặp gồm những tài nguyên và mối quan hệ giữa chúng, các mối quan hệ đó sẽ chồng chất lên nhau. Chúng có thể cộng hưởng để trở nên mạnh mẽ hơn, hoặc triệt tiêu lẫn nhau (hoàn toàn hay một phần).

[58] Chúng ta vừa thấy một ví dụ cho điều này trong dòng game *Mario*, với Mạng sống và Đồng xu. Nếu bạn có một màn chơi chứa 200 Đồng xu, thì mối quan hệ 100 Đồng xu đổi 1 Mạng sống kết hợp với 1 Mạng sống đổi 200 Đồng xu trong màn chơi đó, tạo ra hiệu ứng nhân đôi khi bạn chuyển hoá 1 Mạng sống thành 2 Mạng sống chỉ trong một lần lặp (iteration).

[59] Đây là một ví dụ khác, từ tựa game PS2 *Baldur’s Gate: Dark Alliance*. Trong game hành động nhập vai (action-RPG) này, bạn nhận XP khi đánh bại kẻ địch, và đến lượt nó việc này giúp bạn lên cấp. Mối quan hệ XP-trên-Cấp độ có dạng tam giác: lên từ cấp 1 lên cấp 2 cần 1000 XP, từ cấp 2 lên cấp 3 tốn 2000 XP, lên cấp 4 tốn 3000 XP, và cứ thế tiếp tục.

[60] Mỗi lần lên cấp, bạn nhận được một số điểm nâng cấp để đầu tư vào các kỹ năng đặc biệt. Những điểm này cũng tuân theo tiến trình tam giác: ở cấp 2 bạn nhận 1 điểm nâng cấp; ở cấp 3 bạn nhận 2 điểm; cấp tiếp theo cho bạn 3 điểm, rồi cấp kế tiếp cho 4 điểm, và cứ thế tiếp tục.

[61] Tuy nhiên, các mối quan hệ này nối chuỗi lại với nhau, vì XP mang lại Cấp độ còn Cấp độ lại mang lại Điểm nâng cấp. Do XP mới là tài nguyên thực sự mà người chơi kiếm được, thứ chúng ta quan tâm là tỷ lệ XP-trên-Điểm nâng cấp, và hai mối quan hệ tam giác thực chất lại *triệt tiêu* lẫn nhau để tạo thành một quan hệ tuyến tính là 1000 XP đổi 1 Điểm nâng cấp. Dù việc trao những điểm nâng cấp này được chia nhịp theo các mốc lên cấp, tính trung bình bạn vẫn đang kiếm chúng theo một tỷ lệ XP không đổi.

[62] Vậy Thời gian (hiểu là lượng thời gian người chơi bỏ ra cho game) nằm ở đâu trong bức tranh này? Nếu người chơi cứ đánh đi đánh lại cùng một loại kẻ địch để lấy cùng một mức phần thưởng (reward) XP, lượng thời gian cần để lên một cấp sẽ tăng theo dạng tam giác (và tính trung bình, lượng thời gian để kiếm mỗi Điểm nâng cấp sẽ không đổi). Tuy nhiên, giống như hầu hết các game RPG khác, game có một hệ thống tăng dần phần thưởng XP khi người chơi chiến đấu với những con quái mạnh hơn. Đường cong tăng XP này không tăng nhanh bằng tiến trình tam giác của việc lên cấp, nghĩa là nó không *hoàn toàn* triệt tiêu hiệu ứng tam giác, nhưng có làm giảm bớt nó *một phần* — nói cách khác, bạn lên cấp nhanh hơn một chút ở đầu game và chậm hơn về cuối game, nhưng thời gian chơi giữa các lần lên cấp không tăng nhanh như một quan hệ tam giác.

[63] Tuy nhiên, hãy lưu ý cách điều này tương tác với Điểm nâng cấp. Vì tỷ lệ XP-trên-Điểm nâng cấp là tuyến tính, còn người chơi lại nhận được lượng XP ngày càng nhiều trên mỗi đơn vị thời gian, thực tế họ đang có được *tốc độ tăng dần* khi kiếm Điểm nâng cấp!

[64] Kiểu hệ thống này tạo ra vài hiệu ứng khá thú vị. Bằng cách thay đổi tốc độ nhận XP (tức là chính xác thì phần thưởng XP khi hạ gục kẻ địch tăng *nhanh đến mức nào*), bạn có thể thay đổi cả tốc độ lên cấp lẫn tốc độ nhận Điểm nâng cấp. Nếu phần thưởng XP tăng nhanh hơn nhịp tam giác của chính các cấp độ, người chơi thực ra sẽ lên cấp *nhanh hơn* khi game tiến triển. Nếu phần thưởng XP tăng chậm hơn tốc độ tăng yêu cầu lên cấp, người chơi sẽ lên cấp nhanh hơn ở đầu game và chậm hơn về cuối game (đây thường là điều bạn mong muốn, vì nó trao cho người chơi phần thưởng dồn dập lúc mới bắt đầu rồi giãn dần ra khi họ đã gắn bó để chơi tiếp). Nếu phần thưởng XP tăng với đúng cùng một tốc độ, người chơi sẽ lên cấp với nhịp độ ít nhiều không đổi.

[65] Giả sử bạn quyết định để người chơi lên cấp nhanh hơn ở đầu game và chậm hơn ở cuối game, nhưng bạn không bao giờ muốn họ phải mất hơn một tiếng đồng hồ giữa hai lần lên cấp. Bạn sẽ cân bằng hệ thống XP thế nào? Đơn giản thôi: xác định xem họ sẽ ở cấp bao nhiêu vào cuối game, điều chỉnh lượng XP nhận được sao cho mất khoảng một tiếng để lên một cấp tại thời điểm đó, rồi tính ngược trở về từ đó.

[66] Hãy chú ý một đặc tính hữu ích nữa của hệ thống lên cấp này: nó tạo ra một vòng phản hồi âm (negative feedback loop) giữ người chơi trong một khoảng cấp độ hẹp tại mỗi giai đoạn của game. Hãy xét hai tình huống:

- [67] **Vượt cấp (Over-leveling):** Người chơi đã cày cấp (grinding) rất nhiều và giờ đây quá mạnh so với kẻ địch ở khu vực hiện tại. Một mặt, họ có thể hạ gục kẻ địch xung quanh nhanh hơn, nên không cần nán lại khu vực đó quá lâu. Mặt khác, lượng XP thu được chẳng đáng là bao nếu cấp của họ đã cao sẵn; họ khó mà lên thêm được nhiều cấp nếu chỉ đánh đám kẻ địch yếu hơn. Cấp độ tối đa người chơi có thể đạt tới thực chất bị giới hạn bởi đường cong phần thưởng XP.
- [68] **Thiếu cấp (Under-leveling):** Ngược lại, hãy giả sử người chơi đã đi rất nhanh qua game và hiện có cấp độ thấp hơn kẻ địch trong khu vực hiện tại. Trong trường hợp này, lượng XP nhận được sẽ tương đối cao (so với cấp độ của người chơi), và người chơi chỉ cần đánh bại vài kẻ địch là đã lên cấp nhanh chóng.

[69] Trong cả hai trường hợp, hệ thống của game đều đẩy cấp độ người chơi về một khoảng hẹp nằm giữa hai thái cực. Việc cân bằng hệ thống chiến đấu để mang lại mức độ thử thách phù hợp sẽ dễ dàng hơn *rất nhiều* khi bạn biết trước người chơi sẽ ở cấp độ nào trong từng chặng đường!

[70] **Cách các mối quan hệ tương tác**

[71] Làm thế nào để biết hai quan hệ số học sẽ chồng chất lên nhau ra sao? Dưới đây là bảng tra cứu nhanh:

- [72] Hai quan hệ tuyến tính kết hợp với nhau: nhân chúng lại. Nếu bạn có thể đổi 1 Tài nguyên A lấy 2 Tài nguyên B, và 1 Tài nguyên B lấy 5 Tài nguyên C, thì giữa A và C có tỷ lệ quy đổi 1-đổi-10 (2×5).
- [73] Quan hệ tuyến tính kết hợp với một quan hệ tăng dần (tam giác hoặc luỹ thừa): quan hệ tăng dần chỉ đơn thuần được nhân với một con số lớn hơn, còn bản chất của đường cong vẫn giữ nguyên.
- [74] Quan hệ tuyến tính triệt tiêu một quan hệ tăng dần: nếu tỷ lệ quy đổi tuyến tính đủ lớn, nó có thể lấn át ở giai đoạn đầu, nhưng rốt cuộc quan hệ tăng dần sẽ vượt qua nó. Chính xác hai đường cong cắt nhau ở đâu và khi nào game chuyển dịch từ bên này sang bên kia phụ thuộc vào các con số cụ thể, và việc tinh chỉnh chúng có thể tạo ra một bước ngoặt chiến thuật thú vị cho người chơi.
- [75] Hai quan hệ tăng dần kết hợp với nhau: bạn sẽ thu được một quan hệ tăng dần thậm chí còn nhanh hơn cả từng quan hệ riêng lẻ.
- [76] Hai quan hệ tăng dần triệt tiêu lẫn nhau: tuỳ thuộc vào từng mối quan hệ cụ thể. Nhìn chung, quan hệ luỹ thừa sẽ lấn át quan hệ tam giác (chuyện này xảy ra nhanh cỡ nào phụ thuộc vào các con số cụ thể được dùng). Hai quan hệ giống hệt nhau (chẳng hạn hai quan hệ tam giác thuần tuý) sẽ triệt tiêu lẫn nhau để tạo thành quan hệ tuyến tính hoặc đồng nhất.

[77] **Nếu hiện tại bạn đang làm một tựa game…**

[78] Bạn đang tự thiết kế game ngay lúc này chứ? Hãy thử cách này: liệt kê mọi tài nguyên hoặc con số trong game của bạn ra một tờ giấy. Khoanh mỗi thứ vào một ô vuông rồi trải đều các ô ra. Sau đó, vẽ mũi tên nối giữa từng cặp ô có mối quan hệ trực tiếp trong game của bạn, và ghi nhãn lên mũi tên đó loại quan hệ tương ứng (tuyến tính, tam giác, luỹ thừa, v.v.).

[79] Hãy dùng sơ đồ này để nhận diện một vài điểm đáng lưu ý trong khâu cân bằng game của bạn:

- [80] Bạn có thấy vòng lặp nào mà một tài nguyên có thể đổi sang thứ khác, rồi có thể sang thứ khác nữa, rồi quay lại chính tài nguyên ban đầu không? Nếu làm vậy mà bạn thu về nhiều tài nguyên ban đầu hơn lượng bỏ ra, có lẽ bạn vừa phát hiện ra một vòng phản hồi dương trong game của mình.
- [81] Bạn có thấy một tài nguyên trung tâm mà mọi thứ khác dường như đều gắn vào không? Nếu có, tài nguyên trung tâm đó là điều kiện thắng hay điều kiện thua, hay trông nó hơi tuỳ tiện? Nếu chưa có, liệu có hợp lý không nếu *tạo ra* một tài nguyên trung tâm mới, chẳng hạn bằng cách thêm các mối quan hệ mới giữa những tài nguyên hiện có?

[82] Sau đó, bạn có thể dùng sơ đồ này để dự đoán những thay đổi đối với lối chơi. Nếu bạn thay đổi bản chất của một mối quan hệ, bạn có thể đoán khá chuẩn xem những mối quan hệ nào khác sẽ thay đổi theo, và điều đó sẽ ảnh hưởng thế nào tới tổng thể các hệ thống trong game.

[83] Nếu game của bạn là game chơi đơn có một hệ thống tiến trình nào đó, thì “Thời gian” (tức lượng thời gian người chơi thực sự bỏ ra để chơi game) nên là một trong các tài nguyên của bạn, và bạn có thể dùng sơ đồ để xem liệu phần thưởng cùng sức mạnh người chơi thu được khi chơi được kỳ vọng sẽ tăng, giảm hay giữ nguyên theo thời gian.

[84] **Bài tập về nhà**

[85] Đây là thử thách cân bằng game của bạn trong tuần này. Trước hết, hãy chọn một tựa game chơi đơn bất kỳ mà bạn đã chơi, nắm rõ và có cơ chế (mechanics) tiến trình. Ví dụ về các game có tiến trình là game hành động phiêu lưu (*Zelda*), hành động nhập vai (*Diablo*), RPG (*Final Fantasy*) hoặc MMORPG (*World of Warcraft*). Tôi khuyên bạn nên chọn một tựa game tương đối đơn giản, chẳng hạn game thời NES trở về trước. Bạn sẽ phân tích các con số trong tựa game này, và như bạn đã thấy từ những ví dụ trước đây, ngay cả những game đơn giản cũng có thể sở hữu những hệ thống khá phức tạp.

[86] Trong những game này, có một dạng tiến trình nào đó giúp người chơi nhận thêm kỹ năng mới và/hoặc cải thiện chỉ số theo thời gian. Khi người chơi tiến xa hơn, kẻ địch cũng mạnh hơn; một lần nữa, điều này có thể chỉ đơn giản là chúng có chỉ số cao hơn, hoặc chúng cũng có thêm những kỹ năng mới đòi hỏi chiến lược và chiến thuật tốt hơn để đánh bại.

[87] Hãy bắt đầu bằng cách tự hỏi bản thân câu hỏi này: nhìn chung, đường cong độ khó của game như thế nào? Nó có khởi đầu dễ dàng rồi tăng dần độ khó một cách chậm rãi không? Hay bạn nhận thấy một hoặc nhiều mô thức không mong muốn sau đây:

- [88] Một chuỗi cấp độ có vẻ trôi qua rất chậm chạp, bởi lúc đó người chơi quá yếu (underpowered) và không tăng sức mạnh đủ nhanh để bù đắp, khiến bạn phải cày rất lâu tại một chỗ.
- [89] Một cú tăng vọt đột ngột về độ khó ở một hầm ngục có những kẻ địch khó nhằn hơn hẳn so với các khu vực ngay trước hoặc ngay sau nó.
- [90] Một hầm ngục dễ hơn nhiều so với ý đồ ban đầu, cho phép bạn càn quét qua rất nhanh vì bạn đã mạnh hơn đám quái ở đó rất nhiều vào thời điểm thực sự đặt chân tới.
- [91] Điểm khó nhất trong game không nằm ở đoạn cuối mà lại ở đâu đó lưng chừng giữa game. Có lẽ bạn đã kiếm được một món vũ khí, đồng minh hoặc kỹ năng đặc biệt nào đó *thực sự* mạnh, khiến bạn gần như bất khả chiến bại từ lúc đó cho tới tận cuối game.

[92] Tính đến đây, tất cả những gì bạn làm mới chỉ là dùng trí nhớ và trực giác, và hẳn chỉ mất vài giây để bạn nhớ lại những khoảnh khắc thắng oanh liệt hay những đoạn cày ải kinh hoàng đáng nhớ trong tựa game mình chọn. Rèn luyện trực giác là điều hữu ích, nhưng còn tuyệt hơn nữa nếu bạn củng cố trực giác đó bằng toán học. Vì vậy, sau khi đã ghi ra những phỏng đoán theo trực giác của mình về những điểm game trở nên mất cân bằng (unbalanced), hãy bắt đầu phân tích.

[93] Đầu tiên, hãy tìm một tài liệu hướng dẫn chơi hoặc bản FAQ liệt kê đầy đủ các con số của game. Một lượt tìm kiếm trên mạng có thể mang về những bài hướng dẫn chi tiết đến bất ngờ, chỉ rõ từng con số, từng tài nguyên trong game và chính xác cách chúng liên hệ với nhau.

[94] Tiếp theo, hãy lập danh sách trên giấy tất cả các tài nguyên trong game. Dựa vào bản FAQ làm tài liệu tham chiếu, hãy thể hiện toàn bộ mối quan hệ giữa các tài nguyên đó (vẽ mũi tên nối chúng với nhau và ghi nhãn loại quan hệ lên từng mũi tên). Từ sơ đồ này, bạn có thể nhận ra chính xác chuyện gì đã xảy ra.

[95] Ví dụ, có lẽ bạn cảm thấy mình lên cấp rất nhiều trong một hầm ngục nào đó, thu được rất nhiều sức mạnh chỉ trong thời gian ngắn. Trong trường hợp đó, bạn có thể bắt đầu bằng việc xem xét hệ thống lên cấp: biết đâu có một khoảng cấp độ nhất định mà lượng XP yêu cầu để lên cấp thấp hơn nhiều so với phần còn lại của đường cong tiến trình. Bạn cũng có thể xem hệ thống phần thưởng chiến đấu: có thể đơn giản là bạn nhận được nhiều XP hơn dự kiến từ kẻ địch trong hầm ngục đó.

[96] Một ví dụ khác, có lẽ game bỗng trở nên quá dễ sau khi bạn tìm thấy một món vũ khí cực mạnh. Trong trường hợp này, bạn sẽ xem xét hệ thống chiến đấu: đối chiếu lượng sát thương bạn gây ra với lượng sát thương kẻ địch chịu được, như hai đường cong tách biệt xuyên suốt game, và nhận diện cú nhảy vọt đột ngột về sức mạnh khi bạn có được món vũ khí đó. Bạn có thể thấy một cách trực quan mối tương quan giữa mức sức mạnh của mình so với kẻ địch theo thời gian.

[97] Cuối cùng, nếu bạn thực sự phát hiện ra những điểm mất cân bằng của game từ góc nhìn này, bạn sẽ có thể dùng các con số và đường cong của mình để đề xuất ngay một phương án chỉnh sửa. Bạn không chỉ biết chính xác tài nguyên *nào* cần thay đổi, mà còn biết cần thay đổi *bao nhiêu*.

[98] Bài tập này có lẽ sẽ ngốn của bạn vài tiếng đồng hồ, vì việc nghiên cứu một tựa game và phân tích các con số không phải là việc nhẹ nhàng (kể cả với một game đơn giản). Tuy nhiên, sau khi làm xong, bạn sẽ thấy thoải mái hơn nhiều trong việc nhận diện các tài nguyên và mối quan hệ trong game, đồng thời biết cách vận dụng hiểu biết về hệ thống của game để cải thiện sự cân bằng cho những hệ thống ấy.
