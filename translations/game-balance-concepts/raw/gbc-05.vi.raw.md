=== FILE gbc-05 ===
<<<LEVEL 02 (tiếp)>>>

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
