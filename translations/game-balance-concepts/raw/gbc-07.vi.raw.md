=== FILE gbc-07 ===

<<<LEVEL 03 (tiếp)>>>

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
