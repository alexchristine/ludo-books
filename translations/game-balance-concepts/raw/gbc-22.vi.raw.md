=== FILE gbc-22 ===

<<<LEVEL 07>>>

# Level 7: Thăng tiến, Tiến trình và Nhịp độ

Nguyên tác: https://gamebalanceconcepts.wordpress.com/2010/08/18/level-7-advancement-progression-and-pacing/ (Ian Schreiber, CC BY 3.0)

[1] **Tài liệu đọc/Chơi thử**

[2] Tuần này không có (ngoài bài blog này).

[3] **Đáp án cho câu hỏi tuần trước**

[4] Nếu bạn muốn đối chiếu đáp án tuần trước của mình:

[5] Thú thật là tôi không biết *chắc chắn* đây có phải đáp án đúng hay không. Về lý thuyết, tôi có thể viết một chương trình vét cạn (brute-force) cho cả mười hai tháp – nếu mỗi tháp là Swarm, Boost hoặc Không có gì (tức là không xây tháp ở vị trí đó), thì "chỉ" có 3^12 khả năng – nhưng hiện tại tôi không có thời gian làm việc đó. Nếu ai tìm ra lời giải tốt hơn, cứ thoải mái đăng lên đây nhé!

[6] Khi tự mày mò bằng tay trong một bảng tính (spreadsheet), phương án tốt nhất tôi tìm được là cả hàng trên và hàng dưới đều gồm bốn tháp Swarm, còn hàng giữa đặt bốn tháp Boost, cho ra tỷ lệ sát thương/chi phí (cost) là 1.21.

[7] Hai tháp Boost ở giữa cộng +50% sát thương cho sáu tháp Swarm xung quanh, qua đó mỗi tháp mang lại lượng sát thương cộng thêm là 1440, trong khi hai tháp Boost ở hai bên hỗ trợ bốn tháp Swarm, mỗi tháp cộng thêm 960 sát thương. Như vậy tính trung bình, các tháp Boost mang lại 1200 sát thương với chi phí 500, tức tỷ lệ sát thương/chi phí là 2.4.

[8] Mỗi tháp Swarm gây ra 480 sát thương (x8 = 3840 sát thương tổng cộng). Mỗi tháp tốn 640 chi phí, tức tỷ lệ sát thương/chi phí của từng tháp là 0.75. Dù kém hiệu quả hơn nhiều so với tháp Boost, các tháp Swarm vẫn rất đáng có; xoá bớt bất kỳ tháp nào trong số đó sẽ làm các tháp Boost xung quanh kém hiệu quả đi, nên khi kết hợp lại, các tháp Swarm vẫn hiệu quả về chi phí hơn là không có gì.

[9] Tuy nhiên, tháp Boost vẫn hiệu quả về chi phí hơn *rất nhiều* so với tháp Swarm (và nếu bạn xét các loại tháp khác, tháp Boost chắc chắn là loại tháp hiệu quả về chi phí nhất trong game, không cần bàn cãi, với giả định có nhiều tháp nâng cấp tối đa vây quanh nó). Theo tôi, thứ duy nhất ngăn tháp Boost trở thành chiến lược trội (dominant strategy) ở trình độ chơi cao nhất là bạn không có đủ tiền mặt để khai thác hết sức mạnh của chúng. Một ván chơi thông thường kéo dài 40 màn có thể chỉ cho bạn khoảng vài nghìn đô la, hoàn toàn không đủ để xây một đội hình hủy diệt toàn tháp nâng cấp tối đa. Hoặc biết đâu đấy, đây lại là cơ hội để bạn khám phá ra những chiến lược trội mới mà từ trước tới nay chưa ai phát hiện ra…

[10] **Tuần này**

[11] Trong giáo trình, tuần này được ghi là "thăng tiến (advancement), tiến trình (progression) và nhịp độ (pacing) cho game chơi đơn", nhưng tôi đã đổi ý. Rất nhiều game đều có *một dạng* thăng tiến và nhịp độ nào đó, kể cả game nhiều người chơi. Có những game nhiều người chơi phối hợp (co-op), như game RPG trên bàn *Dungeons & Dragons*, game action-RPG trên console *Baldur’s Gate: Dark Alliance* hay game PC *Left 4 Dead*. Ngay cả trong các game nhiều người chơi đối kháng, một số game vẫn cho người chơi phát triển tiến trình và mạnh dần lên trong lúc chơi: người chơi có thêm bài đất và tung ra các phép thuật mạnh hơn khi một ván *Magic: the Gathering* diễn ra, còn trong *Starcraft*, người chơi triển khai những đơn vị mạnh hơn ở giai đoạn cuối trận. Ngoài ra còn có các MMO như *World of Warcraft* rõ ràng tích hợp tiến trình như một cơ chế (mechanics) cốt lõi của game, ngay cả trên các máy chủ PvP. Vì vậy, bên cạnh trải nghiệm chơi đơn như một tựa game *Final Fantasy* điển hình, chúng ta sẽ bàn về cả những thứ này nữa: về cơ bản, làm sao để cân bằng (balance) các cơ chế tiến trình?

[12] **Khoan đã, cân bằng là gì ấy nhỉ?**

[13] Trước hết, cũng đáng nhắc lại xem "cân bằng" thực sự *có nghĩa là gì* trong bối cảnh này. Như tôi đã nói ở phần mở đầu khoá học, xét về mặt tiến trình, có ba điều cần cân nhắc:

1.  [14] Mức độ khó có phù hợp với đối tượng người chơi không, hay nhìn chung game quá khó hoặc quá dễ?
2.  [15] Khi người chơi tiến sâu vào game, chúng ta kỳ vọng game sẽ khó dần lên để bù đắp cho trình độ kỹ năng ngày càng tăng vì họ đang chơi giỏi hơn; độ khó có tăng với tốc độ hợp lý không, hay tăng quá nhanh đến mức quá khó (dẫn đến ức chế), hoặc tăng quá chậm (dẫn đến nhàm chán trong lúc người chơi chờ game trở nên thử thách trở lại)?
3.  [16] Nếu nhân vật đại diện của bạn mạnh lên – dù là nhờ tìm thấy vật phẩm mới như vũ khí, công cụ hay món đồ chơi tốt hơn, học được kỹ năng đặc biệt mới, hay chỉ đơn giản là được tăng trực tiếp các chỉ số như Hit Points hay Damage – thì bạn có nhận được những thứ này với tốc độ hợp lý so với mức tăng sức mạnh của kẻ địch không? Hay bạn mạnh lên quá nhanh (khiến phần còn lại của game trở nên tầm thường sau một mốc nào đó), hoặc mạnh lên quá chậm (đòi hỏi phải cày (grinding) một cách vô hồn rất nhiều để bù lại, kéo dài game một cách gượng ép bằng cái giá là bắt người chơi chơi đi chơi lại những nội dung mà họ đã thành thạo)?

[17] Chúng ta sẽ lần lượt xem xét từng điều một.

[18] **Lý thuyết dòng chảy (Flow Theory)**

[19] Nếu bạn chưa quen với khái niệm "dòng chảy" (flow), hãy đọc thêm [tại đây từ khoá học mùa hè năm ngoái](http://gamedesignconcepts.wordpress.com/2009/07/20/level-7-decision-making-and-flow-theory/). Về cơ bản, lý thuyết này nói rằng nếu game quá khó so với trình độ kỹ năng của bạn thì bạn sẽ ức chế, nếu quá dễ thì bạn sẽ chán, nhưng nếu bạn được thử thách ở đỉnh cao năng lực của mình thì bạn sẽ thấy game cuốn hút và thường là vui hơn, và một trong những mục tiêu của chúng ta với tư cách nhà thiết kế game (game designer) là mang lại mức độ thử thách phù hợp cho người chơi.

[20] Có hai vấn đề ở đây. Thứ nhất, không phải người chơi nào cũng bước vào game với cùng một trình độ kỹ năng, nên thứ quá dễ với người này lại quá khó với người khác. Làm sao để bạn mang lại cùng một trải nghiệm cho tất cả người chơi mà vẫn đảm bảo nó cân bằng cho tất cả họ?

[21] Thứ hai, khi người chơi tiến sâu vào game, họ sẽ chơi giỏi hơn, nên ngay cả khi mức độ thử thách của game giữ nguyên không đổi, thực tế nó vẫn sẽ trở nên *dễ hơn* đối với người chơi.

[22] Chúng ta giải quyết những vấn đề này như thế nào? Chà, đó chính là phần lớn nội dung của tuần này.

[23] **Tại sao lại cần cơ chế tiến trình?**

[24] Tuy nhiên, trước khi đi tiếp, cũng đáng đặt câu hỏi: ngay từ đầu thì mục đích đằng sau các cơ chế tiến trình là gì? Nếu chúng ta dành hẳn một phần mười khoá học này cho tiến trình trong game, thì cơ chế tiến trình hẳn phải là một công cụ thiết kế hữu ích và đáng để bàn luận. Nó hữu ích cho việc gì?

[25] *Kết thúc game*

[26] Trong hầu hết các trường hợp, mục đích của tiến trình là đưa game đi đến hồi kết. Đặc biệt với các game ngắn hơn, ý tưởng là tiến trình giúp đảm bảo ván chơi kết thúc trong một khung thời gian hợp lý. Vì vậy, dù bạn đang làm một game dự kiến kéo dài 3 phút (như game arcade đầu thập niên 80), 30-60 phút (như board game gia đình), 3 đến 6 giờ (như wargame chiến lược) hay 30 đến 300 giờ (như RPG trên console), nguyên tắc vẫn là một số game có thời lượng mong muốn, và nếu bạn biết thời lượng đó là bao lâu, tiến trình bắt buộc sẽ đẩy game đi tiếp để đảm bảo nó thực sự kết thúc trong khoảng thời gian mong muốn. Chúng ta sẽ nói thêm về thời lượng game tối ưu ở phần sau của bài viết này.

[27] *Phần thưởng (reward) và huấn luyện cho giai đoạn hậu tiến trình (elder game)*

[28] Trong một vài trường hợp đặc thù, game không có điểm kết thúc (MMO, Sims, RPG trên bàn, hay các game Facebook dựa trên tiến trình), nên tiến trình được dùng như một cấu trúc phần thưởng và một trình mô phỏng huấn luyện ở giai đoạn đầu game thay vì là cách để *kết thúc* game. Điều này có một vấn đề hiển nhiên mà ta có thể thấy ở hầu hết các game dạng này: đến một thời điểm nào đó, việc tiến triển thêm không còn ý nghĩa nữa. Người chơi đã thấy hết mọi nội dung cần thấy trong game, họ đã chạm trần cấp độ, mở khoá toàn bộ kỹ năng đặc biệt trong cây kỹ năng, đẩy chỉ số lên tối đa, hay đại loại thế. Trong hầu hết mọi trường hợp, khi chạm đến ngưỡng này, người chơi buộc phải tìm việc khác để làm, và xuất hiện một bước chuyển gắt sang thứ đôi khi được gọi là "elder game", nơi mục tiêu chuyển từ tiến trình sang *một thứ khác*. Với những người chơi vốn quen lấy tiến trình làm mục tiêu – vì đó là thứ game đã rèn cho họ suốt từ đầu – bước chuyển này có thể gây hụt hẫng. Những người thích tiến trình ở đầu game có thể không thích các hoạt động elder game bằng vì chúng quá khác biệt (và ngược lại, một số người lẽ ra sẽ *rất mê* elder game lại chẳng bao giờ chạm tới được vì không đủ kiên nhẫn vượt qua guồng quay tiến trình).

[29] *Điều gì xảy ra trong elder game?*

[30] Trong các game mô phỏng (Sim) và *FarmVille*, elder game là sự thể hiện nghệ thuật: làm cho nông trại của bạn thật đẹp hoặc thú vị để bạn bè ngắm nhìn, hay tự dàn dựng các câu chuyện hoặc tiểu phẩm riêng với các nhân vật sim của mình.

[31] Trong các MMO, elder game là những màn đột kích (raid) cấp cao đòi hỏi sự phối hợp chặt chẽ giữa một nhóm đông người, hoặc các khu vực PvP nơi bạn chiến đấu với người chơi khác theo thể thức một chọi một hay theo đội, hoặc khám phá khía cạnh xã hội của game như đảm nhận vai trò điều phối hay lãnh đạo trong một Guild.

[32] Trong các game RPG trên bàn, elder game thường là tìm một cách trọn vẹn để cho nhân vật của bạn giải nghệ và khép lại câu chuyện sao cho đủ thoả mãn – điều này khá thú vị vì trong những game này, "elder game" thực chất lại là hành trình đi tìm cách kết thúc game!

[33] *Điều gì xảy ra với những game có kết thúc?*

[34] Trong những game mà tiến trình *thực sự* đưa game đến hồi kết, cũng tồn tại một vấn đề: nhìn chung, nếu bạn mạnh lên xuyên suốt game và điều đó đóng vai trò như phần thưởng cho người chơi, thì game lại kết thúc ngay đúng lúc bạn chạm đến đỉnh cao sức mạnh. Điều này có nghĩa là bạn chẳng được tận hưởng cảm giác đứng trên đỉnh thế giới bao lâu. Còn nếu bạn *mất dần* sức mạnh xuyên suốt game – điều có thể xảy ra trong những game như *Chess* – thì đến cuối trận bạn chỉ thấy như mình bị nghiền nát suốt cả trải nghiệm, cũng chẳng khá khẩm hơn là bao.

[35] Peter Molyneux từng chỉ ra khiếm khuyết này khi nói về tựa game sắp ra mắt *Fable 3*, nơi ông khẳng định bạn sẽ chạm đỉnh sức mạnh từ sớm, thành công trong việc cai trị thế giới, rồi phải dành phần còn lại của game để thực hiện những lời hứa bạn đã đưa ra để đạt tới ngôi vị đó… nghe thì là một câu khẩu hiệu rất kêu, nhưng thực chất tất cả những gì ông đang nói chỉ là lấy mô hình tiến trình RPG trên console tiêu chuẩn, rút ngắn nó lại và gắn thêm một elder game; điều đó có nghĩa là *Fable 3* sẽ thành công hay thất bại hoàn toàn tùy thuộc vào khả năng mang lại một trải nghiệm elder game vững chắc mà vẫn thu hút chính nhóm người chơi vốn thích thú với hành trình chạm đến điểm đó ngay từ đầu. Tôi không nói là điều đó bất khả thi, nhưng ông ấy sẽ phải làm việc cực kỳ vất vả đấy. Trong cuộc phỏng vấn tôi xem, nghe giọng ông ấy có vẻ như đang coi đây là một cách sửa đơn giản cho một vấn đề muôn thuở, nhưng như ta thấy ở đây, thực ra nó chỉ là thay thế một bài toán thiết kế khó bằng một bài toán khó khác mà thôi. Tôi rất mong chờ xem ông ấy có giải được không… bởi nếu ông làm được, điều đó sẽ có ứng dụng cực lớn cho các MMO, *FarmVille* và mọi game có elder game nằm giữa hai thái cực đó.

[36] **Hai loại tiến trình**

[37] Tiến trình thường vận hành khác nhau trong game PvP so với game PvE. Trong PvP (bao gồm cả PvP nhiều người chơi như "deathmatch" lẫn game chơi đơn đấu với đối thủ AI), bạn đang cố thắng một người chơi khác, dù là người thật hay AI, nên ý nghĩa tiến trình của bạn mang tính *tương đối* so với tiến trình của đối thủ. Trong game PvE (bao gồm cả game chơi đơn lẫn nhiều người chơi phối hợp), bạn tiến triển qua game để cố vượt qua thử thách và đạt đến một trạng thái kết thúc nào đó, nên với đa số các game này, sự tiến bộ của bạn được nhìn nhận theo nghĩa *tuyệt đối*. Đó thực sự là sự phân biệt cốt lõi mà tôi muốn nhấn mạnh: những game tập trung vào sức mạnh tương đối giữa các bên, hay sức mạnh tuyệt đối so với các hệ thống cốt lõi của game. Tôi chỉ dùng "PvP" và "PvE" làm cách gọi tắt ở đây, và nếu tôi có lỡ miệng gọi PvP là "nhiều người chơi" và PvE là "chơi đơn", thì chỉ là vì đó là những khuôn mẫu thiết kế phổ biến nhất mà thôi.

[38] **Mức độ thử thách trong PvE**

[39] Khi bạn tiến triển qua hàng loạt thử thách trong một game, làm sao để theo dõi mức độ thử thách mà người chơi đang cảm nhận, từ đó biết được nó đang tăng quá nhanh hay quá chậm, và tổng mức độ thử thách đã vừa vặn hay chưa?

[40] Đây thực ra là một câu hỏi hóc búa, bởi "độ khó" mà người chơi cảm nhận ở đây không chỉ được tạo nên từ một yếu tố, mà thực chất là sự kết hợp của *bốn* yếu tố, nhưng người chơi lại chỉ trải nghiệm nó như một cảm giác duy nhất: "mình có đang bị thử thách không?". Nếu ta cố đo lường cảm nhận của người chơi về mức độ thử thách, thì cũng giống như bảng điều khiển xe hơi của bạn lấy lượng xăng, tốc độ hiện tại và số vòng tua máy rồi nhân tất cả lại với nhau thành một chỉ số "hạnh phúc" duy nhất, và bạn chỉ có đúng con số này để nhìn vào mà đoán xem thứ gì đang làm nó tăng hay giảm.

[41] *Bốn thành phần của độ khó cảm nhận*

[42] Trước hết là trình độ kỹ năng của người chơi trong game. Người chơi càng giỏi game, các thử thách sẽ càng có vẻ dễ hơn, bất kể mọi yếu tố khác.

[43] Thứ hai là mức sức mạnh của người chơi trong game. Ngay cả khi người chơi không giỏi game lắm, việc nhân đôi Hit Points vẫn giúp họ sống sót lâu hơn, tăng chỉ số Attack sẽ giúp họ tiêu diệt mục tiêu hiệu quả hơn, trao cho họ một chiếc Hook Shot cho phép họ tới được những nơi mới mà trước đây không thể tới, v.v.

[44] Thứ ba và thứ tư là mặt đối lập của cả hai yếu tố trên, tức là cách game tạo ra thử thách cho người chơi. Game có thể tạo ra các thử thách *dựa trên kỹ năng*, đòi hỏi người chơi phải nâng cao trình độ kỹ năng trong game, chẳng hạn bằng cách giới thiệu kẻ địch mới có AI tốt hơn khiến chúng khó bị đánh trúng hơn. Hoặc game có thể đưa ra các thử thách *dựa trên sức mạnh*, bằng cách tăng hit points, sức tấn công hoặc các chỉ số khác của kẻ địch trong game (hoặc đơn giản là thêm *nhiều* kẻ địch hơn trong một khu vực) mà không thực sự làm kẻ địch khôn ngoan hay tinh vi hơn.

[45] *Kỹ năng và sức mạnh có thể thay thế cho nhau*

[46] Ở một mức độ nào đó, bạn có thể hoán đổi giữa kỹ năng và sức mạnh, dù là ở phía người chơi hay phía thử thách. Chúng ta làm điều này suốt ở phía thử thách: cộng thêm hit points hoặc tốc độ sinh tài nguyên (resource), hoặc chỉ dùng đúng AI cũ nhưng thổi phồng các con số lên, rồi kỳ vọng rằng người chơi sẽ phải tự nâng chỉ số của mình lên *hoặc* thể hiện trình độ kỹ năng cao hơn để bù lại. Hoặc một người chơi thấy game quá dễ có thể tự thử thách bản thân bằng cách bỏ qua không nhặt hết các vật phẩm tăng sức mạnh (power-up) trong game, tự giảm sức mạnh của mình và dựa vào trình độ kỹ năng cao để bù đắp (tôi chắc rằng ít nhất *một vài* bạn đã từng thử phá đảo bản *Zelda* gốc chỉ với thanh kiếm gỗ để xem liệu có làm được không). Việc tạo ra một AI mạnh hơn để thử thách người chơi khó khăn và tốn kém hơn rất nhiều, nên rất ít game làm vậy (dù khi họ làm được thì kết quả thường ngoạn mục – tôi đang nghĩ đến *Gunstar Heroes* như một ví dụ tiêu biểu).

[47] Dù sao đi nữa, chúng ta có thể hình dung mức độ thử thách là lấy tổng thử thách kỹ năng và thử thách sức mạnh của game trừ đi tổng kỹ năng và sức mạnh của người chơi. Hiệu số này cho ta mức độ khó *cảm nhận* của người chơi. Vì vậy, khi bất kỳ yếu tố nào trong số này thay đổi, người chơi sẽ cảm thấy game khó lên hoặc dễ đi. Viết dưới dạng toán học, ta có phương trình sau:

[48] PerceivedDifficulty = (SkillChallenge + PowerChallenge) – (PlayerSkill + PlayerPower)

[49] *Ví dụ: thử thách cảm nhận giảm đi một cách tự nhiên*

[50] Chúng ta dùng thông tin này như thế nào? Hãy xét kỹ năng của người chơi – thứ nhìn chung sẽ tăng dần theo thời gian. Điều này rất đáng lưu ý, bởi nó có nghĩa là nếu *mọi yếu tố khác đều giữ nguyên*, tức là mức sức mạnh của người chơi và tổng thể thử thách trong game không đổi, thì theo thời gian người chơi sẽ cảm thấy game đang dễ dần đi, và rốt cuộc sẽ trở nên quá dễ. Để giữ sự chú ý của người chơi một khi họ đã giỏi hơn, mọi game *đều phải* khó lên theo một cách nào đó. (Hay ít nhất là mọi game mà kỹ năng của người chơi có thể cải thiện. Có một số game hoàn toàn không có yếu tố kỹ năng, và chúng được ngoại lệ ở đây.)

[51] *Thay đổi kỹ năng người chơi*

[52] Lúc này, bạn có thể nghĩ rằng đường cong kỹ năng của người chơi nằm ngoài tầm kiểm soát của chúng ta. Xét cho cùng, người chơi đến với game với những trình độ kỹ năng có sẵn khác nhau, và họ học hỏi với tốc độ khác nhau. Tuy nhiên, với tư cách là nhà thiết kế, chúng ta thực sự *có* một phần quyền kiểm soát đối với điều này, dựa trên các cơ chế của mình:
