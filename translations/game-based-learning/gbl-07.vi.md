# gbl-07

[580] # Chương 6 - Các dự án tiêu biểu của giảng viên

[581] ## Game Li[Fe] và phòng thoát hiểm (escape room) trong chương trình Kỹ thuật tích hợp

[582] Việc đưa học qua game (GBL) vào lớp học có thể khiến nhiều người cảm thấy e ngại. Chúng ta đều biết phương pháp này hiệu quả và trông rất thú vị, nhưng bắt đầu từ đâu? Tôi đã từng bước triển khai học qua game vào các học phần giáo dục kỹ thuật và đạt được nhiều thành công; có lúc chỉ áp dụng với một nhóm nhỏ sinh viên, có lúc lại triển khai ở quy mô lớp đông hơn.

[583] Tôi sẽ chia sẻ quy trình thiết kế và trải nghiệm của mình trong những bước đi đầu tiên với học qua game. Sau khi tìm hiểu các nguyên tắc và yếu tố của học qua game cùng nhà thiết kế giảng dạy Carrie Miller, tôi muốn xác định cách đưa phương pháp này vào các học phần của mình. Tôi chọn một mục tiêu học tập bao quát mà mọi sinh viên trong chương trình đều phải đạt được ở mỗi học kỳ: làm chủ các nguyên lý hoặc khái niệm cơ bản từ từng học phần trong chương trình. Sinh viên học dần một vài nguyên lý trong mỗi học phần và mỗi học kỳ đều phải làm bài kiểm tra tổng hợp kiến thức về các nguyên lý cơ bản này. Chúng tôi yêu cầu sinh viên phải học, vận dụng và ghi nhớ hơn 60 Nguyên lý cơ bản của ngành Kỹ thuật xuyên suốt bốn học kỳ cuối của bậc đại học, và hy vọng là cả sau khi ra trường. Nội dung này được đánh giá qua một kỳ thi vấn đáp kéo dài 30 phút trước hội đồng giảng viên, diễn ra bốn lần trong năm thứ 3 và năm thứ 4 (mỗi học kỳ một lần). Chúng tôi nhận thấy người học thường giữ các khái niệm này trong từng "ngăn kín" riêng biệt của học phần nơi chúng được dạy, rồi nhanh chóng "quên sạch" ngay sau đó. Khả năng gợi nhớ lại các khái niệm đã học từ những học kỳ trước của sinh viên rất yếu.

[584] Tôi muốn tạo ra một hoạt động củng cố trí nhớ dựa trên game để người học thực hành các nguyên lý cơ bản này ở những học kỳ sau khi mới học lần đầu. Việc truy xuất kiến thức thường xuyên giúp kiến thức trở nên "[bám chắc hơn](https://www.leahchanglearning.com/blog/what-makes-learning-or-training-sticky)" và cải thiện khả năng ghi nhớ dài hạn. Học qua game tỏ ra hoàn toàn phù hợp cho kiểu truy xuất và ôn luyện thường xuyên các khái niệm từ các học phần trước, đồng thời giúp sinh viên chuẩn bị cho Kỳ thi Nguyên lý cơ bản.

[585] Ý tưởng của tôi là chia sẻ các chiến lược học qua game với sinh viên và để chính các em tạo ra một game giúp bạn học có cơ hội ôn luyện các nguyên lý cơ bản này trong môi trường nhóm nhỏ, vui vẻ và ít áp lực. Cách làm này sẽ khuyến khích hoạt động truy xuất kiến thức xen kẽ và giãn cách đối với cả sinh viên thiết kế game lẫn bạn học tham gia chơi. Tôi mở một học phần tự chọn một tín chỉ về Học qua game và có ba sinh viên đăng ký.

[586] Tôi chia sẻ Các nguyên tắc về game của Gee (Gee’s Principles of Games) cùng một vài cuốn sách của Karl Kapp với nhóm nhỏ này. Chúng tôi cùng chơi một số game, thảo luận về các yếu tố game và tìm hiểu các nguyên tắc của học qua game. Tôi trình bày tầm nhìn về một Game ôn tập Nguyên lý cơ bản và các em đã nhận thử thách phát triển game đó. Ba sinh viên kỹ thuật đã động não, nghiên cứu các nền tảng trực tuyến và đưa ra rất nhiều ý tưởng cho đủ loại game khác nhau. Các em áp dụng Quy trình thiết kế kỹ thuật để nghiên cứu, phát triển ý tưởng, tranh luận, ra quyết định, xây dựng và thử nghiệm game. Quá trình này không phải lúc nào cũng êm ả, bởi các em bảo vệ ý tưởng của mình rất quyết liệt trong các buổi họp hai lần mỗi tuần! Nhờ vận dụng các kỹ năng giao tiếp và thương lượng đang được rèn luyện, các em thống nhất chọn dạng game bàn cờ (board game), trong đó người chơi di chuyển quân cờ về đích trên bàn cờ (tương tự CandyLand hay Life). Người chơi cần trả lời các câu hỏi về nguyên lý cơ bản để đi tiếp. Ban đầu, các em muốn làm ngay một ứng dụng hoặc dùng nền tảng kỹ thuật số, nhưng tôi đã gợi ý nên bắt đầu bằng một nguyên mẫu trên giấy để các sinh viên khác có thể dễ dàng nhìn thấy, cầm nắm và chơi thử.

[587] Biết rằng việc tự viết câu hỏi trắc nghiệm là một cách học hiệu quả, tôi giao cho ba sinh viên này biên soạn những bộ câu hỏi đầu tiên cho game. Các câu hỏi được chia thành ba bộ bài theo cấp độ khó: cơ bản, trung bình và nâng cao. Các mức này tương ứng khá sát với các bậc tư duy sâu hơn trong Thang tư duy Bloom (Bloom’s Taxonomy) và mô hình Độ sâu kiến thức của Webb (Webb’s Depth of Knowledge). Việc soạn thẻ câu hỏi buộc các sinh viên thiết kế game phải nhớ lại và ôn tập kiến thức về các nguyên lý cơ bản — thế là mục tiêu của tôi đã hoàn thành! Các em còn bổ sung những tính năng thú vị như đặt cược (được ăn cả, ngã về không cho mỗi câu hỏi), hỗ trợ từ bạn chơi (các tình huống mở để tất cả người chơi cùng giải quyết) và nhiều loại ô khác nhau trên bàn cờ tương ứng với từng loại thẻ câu hỏi khác nhau. Trạng thái "chiến thắng" được xác định theo hai cách để tăng tính hoà nhập: lượt chơi tiếp tục cho đến khi tất cả người chơi đều đi hết bàn cờ, sau đó người có nhiều điểm nhất sẽ thắng. Điểm số được tích luỹ bằng chính các viên quặng taconite thật, vì bàn cờ mô phỏng bản đồ khu vực Minnesota nơi chúng tôi sinh sống — nơi khai thác taconite là ngành công nghiệp chủ lực. Trung tâm bàn cờ là Nhà máy (Plant), nơi đặt các viên quặng được mang ra đặt cược. Các quân cờ là toa tàu hoả, đống gỗ, đá và các vật phẩm liên quan đến khai thác mỏ. Các em cũng soạn Bản hướng dẫn và Luật chơi rồi in ra một bàn cờ cơ bản. Vai trò của tôi với tư cách giảng viên là điều phối, đặt câu hỏi gợi mở và nhắc nhở các em bám sát kế hoạch quản lý dự án để hoàn thành các sản phẩm đầu ra.

[588] Sau 8 tuần phát triển, nhóm đã tổ chức chơi thử game cùng bạn học và học phần kết thúc. Hoạt động đánh giá bao gồm bài chiêm nghiệm hàng tuần về quá trình học tập, các bài kiểm tra ngắn về nguyên tắc học qua game, cùng với việc phối hợp phát triển game, bàn cờ và hướng dẫn bằng văn bản thông qua quy trình phát triển lặp đi lặp lại.

[589] ![Sinh viên chơi thử phiên bản đầu tiên của game Nguyên lý cơ bản của ngành Kỹ thuật.](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture1-1-300x208.png)

[590] *Hình 13.* Sinh viên chơi thử phiên bản đầu tiên của game Nguyên lý cơ bản của ngành Kỹ thuật.

[591] Hai sinh viên mới từng tham gia chơi thử đã tỏ ra hứng thú và đăng ký học phần Học qua game kéo dài 8 tuần tiếp theo. Hai em này đã nâng game lên một tầm cao hoàn toàn mới. Các em cải tiến bàn cờ, tiếp tục chơi thử và chỉnh sửa luật chơi cùng hướng dẫn, thiết kế một chiếc hộp trông rất chuyên nghiệp cho bộ game và soạn thêm nhiều thẻ câu hỏi. Một lần nữa, mục tiêu giúp sinh viên ôn tập hệ thống kiến thức tích luỹ về các nguyên lý cơ bản của tôi lại đạt được!

[592] ![Nhóm sinh viên thứ hai đã cải tiến game, trong đó có việc thiết kế chiếc hộp đẹp mắt này để đựng thẻ bài và quân cờ.](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture2-1-294x300.png)

[593] *Hình 14.* Nhóm sinh viên thứ hai đã cải tiến game, trong đó có việc thiết kế chiếc hộp đẹp mắt này để đựng thẻ bài và quân cờ.

[594] ![Hai người học này cũng tạo ra một phiên bản cải biên của Game of Life với các câu hỏi về Six Sigma](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture3-1-300x177.png)

[595] *Hình 15*. Hai người học này cũng tạo ra một phiên bản cải biên của Game of Life với các câu hỏi về Six Sigma (một học phần khác mà các em đang theo học).

[596] Ngoài ra, hai sinh viên này còn tự thiết kế và tổ chức một sự kiện kéo dài 2 giờ cho các sinh viên khác trong chương trình. Bám sát mục tiêu "ôn tập các nguyên lý cơ bản" của tôi, sự kiện cho phép các nhóm nhỏ sinh viên di chuyển từ phòng này sang phòng khác, giải các câu đố và bài toán đố giúp các em thực hành phương trình, sơ đồ và ứng dụng của những nguyên lý cơ bản này. Hai sinh viên đã huy động nhiều giảng viên tình nguyện hỗ trợ sự kiện đầy lôi cuốn này, và khép lại bằng một màn thi Jeopardy sôi động trên sân khấu giữa hai đội thắng cuộc, có chuông bấm trả lời và giảng viên làm người dẫn chương trình.

[597] Đến nay, đã có 20 sinh viên tham gia phát triển các game này. Mười em đã viết bài chiêm nghiệm và tất cả đều cho biết trải nghiệm này giúp các em hiểu sâu hơn các khái niệm trên lớp. Các em rất thích tìm hiểu về phát triển game giáo dục và nhận ra nhiều điều khi tham gia tạo game học tập:

[598] #1: "Em thấy khi soạn câu hỏi cho thẻ bài, việc đó giúp bạn nghĩ đến nguyên lý được áp dụng xuyên suốt học phần. Khi phải nghĩ ra phần tình huống, em kết nối được nguyên lý với đời thực. Phần tuyệt nhất là khi chơi game và thấy mọi yếu tố ăn khớp với nhau như thế nào."

[599] #2: "Một số câu hỏi được viết từ trước giờ đây dễ giải hơn nhiều so với lần gần nhất em xem lại chúng. Việc viết ra đáp án cho những câu hỏi này thực sự giúp em củng cố gần như toàn bộ kiến thức đã học trong học phần Khởi nghiệp kỳ này. Đó là một cơ hội tuyệt vời để kết tinh kiến thức."

[600] #3: "Em thấy không chỉ việc nêu ra đáp án đúng mà cả việc tạo ra ba phương án sai cũng rất hữu ích. Đây là một cách tuyệt vời để làm mới lại thông tin trong học phần. Khi game hoàn thiện, nó sẽ cực kỳ hữu ích cho việc chuẩn bị các kỳ thi sắp tới."

[601] #4: Một sinh viên cùng bạn thiết kế một game bàn cờ mới về Six Sigma đã viết:

[602] "Ý tưởng cốt lõi của học qua game là dạy và học thông qua sự lặp lại, thất bại và chinh phục mục tiêu trong một môi trường ít áp lực... Các sinh viên khác thích game của chúng em đến mức không muốn dừng chơi... Quá trình tạo game cực kỳ vui. Em có cơ hội tìm hiểu sâu hơn về học qua game và lý do tại sao nó hiệu quả đến vậy, rồi lại được tự tay thiết kế và phát triển game của riêng mình! Trải nghiệm này vô cùng giá trị. Khi làm Thẻ hành động (Action Card) cho game, [bạn học] và em đã phải đọc rất nhiều và ôn kỹ từng giai đoạn của quy trình DMAIC. Đó là cách tuyệt vời để tự học kiến thức cho bản thân, đồng thời luôn nghĩ đến việc giúp những người khác học về Six Sigma sau này."

[603] Tôi mở học phần Học qua game khoảng mỗi năm một lần; sĩ số đăng ký lúc nào cũng nhỏ nhưng lại thường tạo ra tác động lớn tới những người học khác trong chương trình.

[604] ![Thang đo các kỹ thuật học tập chủ động.](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Active-Learning-Techniques-120x300.jpg)

[605] ![Thang đo các kỹ thuật học tập chủ động.](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Screen-Shot-2021-05-11-at-3.49.07-PM-150x300.png)

[606] *Hình 16:* Thang đo các kỹ thuật học tập chủ động. Phỏng theo Chris O’Neal và Tershia Pinder-Grover, Center for Research on Learning and Teaching, University of Michigan

[607] Hình 16 cho thấy các Phiên ôn tập chủ động như Game nằm về phía đầu phức tạp hơn của phổ Kỹ thuật học tập chủ động. Vì có yếu tố "chơi", sinh viên cảm thấy thoải mái và nhờ đó thường đạt được mức độ học sâu.

[608] Các nền tảng game khác mà chương trình chúng tôi sử dụng để ôn tập qua game bao gồm Kahoot! ([www.kahoot.com](http://www.kahoot.com/)), Quizlet (www.quizlet.com) và ứng dụng Anki ([https://apps.ankiweb.net/](https://apps.ankiweb.net/)). Quizlet hoạt động rất tốt qua Zoom hoặc các buổi họp trực tuyến khác. Tôi và các đồng nghiệp nhận thấy việc để sinh viên tự soạn câu hỏi cho một game Kahoot! dùng để ôn tập trên lớp hoặc cho các sự kiện giao lưu với học sinh trung học là vô cùng hữu ích. Đây là một cách có chủ đích để thúc đẩy việc học; việc xây dựng học liệu cho người khác là một phương pháp sư phạm có cơ sở thực chứng giúp học và ôn tập kiến thức hiệu quả.

[609] Và lại rất vui nữa!

[610] Mẹo hay để hướng dẫn sinh viên tự tạo game học tập:

[611] - Gắn kết nội dung game với kết quả học tập của học phần

[612] - Giới thiệu những kiến thức cơ bản về game giáo dục

[613] - Để sinh viên tự thiết kế game theo nhóm nhỏ

[614] - Lên kế hoạch cho một ngày chơi thử và để bạn học đóng góp phản hồi nhằm cải tiến game

[615] - Đánh giá dựa trên kỹ năng giao tiếp, làm việc nhóm và quá trình cải tiến lặp đi lặp lại; không nhất thiết chỉ đánh giá chất lượng sản phẩm cuối cùng.

[616] - Giữ không khí nhẹ nhàng và vui vẻ!

[617] Chúng tôi cũng phát triển các game cho những sự kiện quy mô toàn chương trình. Hai giảng viên chúng tôi đã xây dựng một sự kiện phòng thoát hiểm (escape room) nhằm hỗ trợ sinh viên ôn tập các Nguyên lý cơ bản từ khối kiến thức kỹ thuật. Vì kỳ thi vấn đáp về Nguyên lý cơ bản của ngành Kỹ thuật yêu cầu sinh viên giải thích và vẽ minh hoạ kiến thức kỹ thuật trên bảng trắng trước hội đồng giảng viên, nên game này đã mô phỏng kỳ thi đó theo một cách vui vẻ và ít áp lực.

[618] ![Sinh viên vận dụng kỹ năng vận động tinh để gấp một viên xúc xắc origami dùng trong game.](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture5-1-300x188.png)

[619] *Hình 17.* Sinh viên vận dụng kỹ năng vận động tinh để gấp một viên xúc xắc origami dùng trong game.

[620] ![Giải các bài toán Nguyên lý cơ bản tại các bảng trắng di động đặt quanh phòng](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture6-1-300x89.png)

[621] *Hình 18.* Sinh viên điểm danh với giảng viên để gửi lại điện thoại và nhận túi thẻ thưởng (token), sau đó bắt đầu giải các bài toán Nguyên lý cơ bản tại các bảng trắng di động bố trí quanh phòng.

[622] ![Sinh viên giơ tay gọi giảng viên đến kiểm tra bài làm](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture7-1-300x98.png)

[623] *Hình 19.* Động tác giơ tay báo hiệu khi sinh viên đã sẵn sàng để giảng viên đánh giá bài làm của mình.

[624] ![Các thẻ thưởng (token) mang màu sắc riêng được trao cho bài làm đạt chất lượng ở từng nhóm trong bốn mảng nội dung](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture8-1-300x132.png)

[625] *Hình 20.* Các thẻ thưởng (token) mang màu sắc riêng được trao cho bài làm đạt chất lượng ở từng nhóm trong bốn mảng nội dung (kỹ thuật cơ khí, kỹ thuật điện, khởi nghiệp và các nguyên lý mô hình hoá/phần mềm). Game giới hạn trong 1,5 giờ và phần thưởng được trao cho những sinh viên tích luỹ được nhiều thẻ thưởng nhất trong suốt game ôn tập.

[626] Phản hồi của sinh viên trong bài chiêm nghiệm viết sau game rất tích cực.

[627] - "Vừa thách thức vừa vui. Tập trung cao độ."

[628] - "Một cách học rất lôi cuốn và có tính cạnh tranh."

[629] - "Buộc mình phải tư duy phản xạ thật nhanh."

[630] - "Yếu tố game/vui vẻ tạo thêm động lực."

[631] - "Mới mẻ, khác biệt, tạo một chút áp lực cho chúng em. Em đã nhận diện và kiểm chứng rõ hơn điểm mạnh cũng như điểm yếu của mình. Các thầy cô làm rất tuyệt."

[632] ![Những sinh viên "chiến thắng" đầy phấn khởi trong game](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture9-1-300x168.png)

[633] *Hình 21.* Những sinh viên "chiến thắng" đầy phấn khởi trong game

[634] Tôi và các đồng nghiệp đã tổ chức bốn đợt của sự kiện game này trong vòng hai năm. Một số đợt được đầu tư khá công phu với các trạm chơi theo chủ đề và các giảng viên còn hoá trang tham gia.

[635] Để biết thêm chi tiết, xem Leung, E., & Pluskwik, E. (2018, June). Effectiveness of Gamification Activities in a Project-based Learning Classroom Paper presented at 2018 ASEE Annual Conference & Exposition, Salt Lake City, Utah. [https://peer.asee.org/30361](https://peer.asee.org/30361).

[636] Học qua game đã bổ sung thêm chiều kích học tập đồng đẳng, tương tác xã hội, giao tiếp và niềm vui cho chương trình của chúng tôi. Giảng viên cùng hoà mình vào cuộc chơi và thậm chí còn mặc đồ hoá trang trong một số sự kiện game. Chúng tôi sẽ tiếp tục phát triển các game học tập và thu hút sinh viên tham gia vào quy trình phát triển game nhờ rất nhiều lợi ích đã thấy từ cách học đầy hứng khởi và gắn kết này.

[637] ## Game mô phỏng Nhà đầu tư – Doanh nhân cho sinh viên khối ngành Kinh doanh

[638] **Giới thiệu**

[639] Game mà tôi phát triển cho lớp học là game Nhà đầu tư – Doanh nhân xoay quanh việc ra quyết định đầu tư hoặc huy động vốn thông qua đàm phán. Game minh hoạ và củng cố các khái niệm cũng như phép tính liên quan đến nợ vay, vốn cổ phần, rủi ro và lợi nhuận. Game được thiết kế cho học phần Tài chính doanh nghiệp trình độ 300 — học phần cốt lõi chung cho tất cả sinh viên chuyên ngành kinh doanh.

[640] Game yêu cầu chia lớp thành các nhóm nhà đầu tư và các nhóm doanh nhân, mỗi nhóm gồm hai sinh viên. Các nhóm nhà đầu tư đóng vai những nhà quản lý đầu tư chuyên về lĩnh vực năng lượng đến từ một công ty đầu tư mạo hiểm, còn các nhóm doanh nhân đóng vai những người có cơ hội khai thác một mỏ dầu tại một khu vực rộng lớn mới được phát hiện có trữ lượng dầu. Các doanh nhân đã đầu tư vào một mảnh đất nhưng cần tìm nguồn vốn tài trợ cho một giàn khoan. Cơ hội thành công có xác suất được ấn định cụ thể trong từng vòng chơi, và giá trị của dự án khi kết thúc sẽ khác nhau tuỳ thuộc vào việc thành công hay thất bại. Game diễn ra trong nhiều vòng; khi nhà đầu tư và doanh nhân đàm phán một thương vụ ở mỗi vòng, họ có thể chọn sử dụng vốn cổ phần hoặc nợ vay. Hồ sơ rủi ro và lợi nhuận giữa nợ vay và vốn cổ phần chắc chắn khác nhau, và mục tiêu của họ là tối đa hoá khoản thu kỳ vọng qua tất cả các vòng bằng tính toán và đàm phán. Lợi nhuận thực tế cũng sẽ được công bố vào cuối mỗi vòng khi giảng viên thông báo kết quả thành công hay thất bại cho từng thương vụ.

[641] Các tài liệu phát tay của game được đính kèm trong phần Phụ lục. Tôi đã đưa game này vào lớp "Các định chế và thị trường tài chính" trình độ 400 của mình trong học kỳ tháng 4 năm 2019, trước khi chính thức áp dụng ở các lớp Tài chính doanh nghiệp. Đó là một trải nghiệm thú vị cho cả sinh viên lẫn tôi, và nhìn chung, kết quả cũng như hiệu quả của game vượt xa kỳ vọng của tôi.

[642] **Kết quả học tập của game và học phần**

[643] Các kết quả học tập của game bao gồm:

[644] - Phân biệt được các kịch bản rủi ro và lợi nhuận (khoản thu) giữa nợ vay và vốn cổ phần

[645] - Tính toán được khoản thu kỳ vọng của nợ vay và vốn cổ phần dựa trên xác suất thành công cho trước

[646] - Ra quyết định lựa chọn giữa nợ vay hoặc vốn cổ phần dựa trên xác suất thành công và khả năng xảy ra bất cân xứng thông tin giữa nhà đầu tư và doanh nhân

[647] - Đàm phán được các thương vụ tài trợ vốn

[648] Đây cũng chính là các kết quả học tập ở bậc vận dụng hoặc bậc cao của học phần Tài chính doanh nghiệp, trong đó mục tiêu (3) và (4) là các kết quả học tập mở rộng của học phần. Tôi tin rằng chúng cũng liên quan đến kết quả học tập của một số học phần tài chính trình độ 400 khác, chẳng hạn như môn Các định chế và thị trường tài chính. Các học phần trình độ 400 đi sâu vào các chủ đề như định giá, vốn cổ phần tư nhân và thị trường tài chính.

[649] **Đánh giá việc học của sinh viên**

[650] Game diễn ra qua nhiều vòng đàm phán thương vụ. Ở mỗi vòng, từng nhóm doanh nhân được giao một xác suất thành công khác nhau, vì vậy sinh viên phải tính toán các kịch bản rủi ro và lợi nhuận trong vòng đó. Mỗi vòng kéo dài khoảng 8–10 phút, và vào cuối mỗi vòng, các thương vụ được báo cáo lại để tôi (giảng viên) ghi nhận. Một ảnh chụp bảng ghi nhận giao dịch được trình bày bên dưới. Thông tin này được cập nhật liên tục trong lúc chơi, và bảng tính có sẵn công thức để tự động tính lợi nhuận kỳ vọng cũng như lợi nhuận thực tế cho từng nhóm. Bảng tính được chiếu công khai cho sinh viên theo dõi trong suốt game nhằm so sánh kết quả giữa các nhóm, đồng thời giúp sinh viên đối chiếu con số của mình với màn hình để kiểm tra xem mình đã tính toán chính xác hay chưa.

[651] Kết thúc game, các nhóm chiến thắng được thưởng điểm cộng. Nhóm chiến thắng được xác định là những nhóm có tổng khoản thu kỳ vọng hoặc khoản thu thực tế tích luỹ cuối cùng cao hơn mức trung bình. Bên cạnh đó, việc học của sinh viên còn được đánh giá thông qua câu hỏi trong bài thi. Trong bài kiểm tra thứ ba của học kỳ này, tôi đã đưa vào ba câu hỏi trắc nghiệm sau (đáp án đúng được tô sáng màu vàng):

[652] =====================================================

[653] 1. Trong game Doanh nhân – Nhà đầu tư mà chúng ta đã chơi trên lớp, ta có thông tin sau. Một nữ doanh nhân đã đầu tư vào mảnh đất trị giá $100,000. Cô ấy không còn nguồn vốn nào khác và cần huy động vốn để mua một giàn khoan có chi phí $100,000. Xác suất thành công của mỏ dầu tiềm năng là 50%; nếu thành công, mỏ dầu sẽ có giá trị $480,000. Nếu thất bại, doanh nhân có thể bán đất và toàn bộ thiết bị với tổng số tiền $120,000. Giả sử đây là khoản đầu tư trong 1 năm. Mục tiêu của game đối với cả doanh nhân và nhà đầu tư trong game này là gì?

[654] 2. A) Tối đa hoá lợi nhuận cho cả nhà đầu tư và doanh nhân.

[655] 3. B) Tối thiểu hoá rủi ro cho cả nhà đầu tư và doanh nhân.

[656] 4. C) Tối đa hoá lợi nhuận kỳ vọng cho nhà đầu tư và tối thiểu hoá khoản trả lãi cho doanh nhân.

[657] 5. D) Tối thiểu hoá khoản lỗ kỳ vọng cho nhà đầu tư và tối đa hoá lợi nhuận cho doanh nhân.

[658] 1. Tiếp theo câu hỏi trước về game trên lớp chúng ta đã chơi, nếu một nhà đầu tư bỏ ra $100,000 để đổi lấy 40% vốn cổ phần, khoản thu kỳ vọng của nhà đầu tư đó là bao nhiêu?

[659] 2. A) $100,000

[660] 3. B) $120,000

[661] 4. C) $150,000

[662] 5. D) $180,000

[663] 1. Tiếp theo Câu hỏi 48, điều nào sau đây chúng ta đã quan sát thấy khi chơi càng nhiều vòng của game?

[664] 2. A) Tổng lợi nhuận thực tế tiến gần hơn tới tổng lợi nhuận kỳ vọng của mỗi nhóm xét theo mức trung bình.

[665] 3. B) Tổng lợi nhuận kỳ vọng giảm đi đối với mỗi nhóm xét theo mức trung bình do hành vi chấp nhận rủi ro.

[666] 4. C) Các doanh nhân có xu hướng chọn vốn cổ phần nhiều hơn nếu xác suất thành công cao.

[667] 5. D) Tất cả các phương án trên.

[668] =====================================================

[669] **Trải nghiệm game và tổng kết**

[670] Buổi chơi game trong lớp của tôi vào tháng 4 vừa qua là một trải nghiệm tuyệt vời cho cả sinh viên lẫn tôi. Game diễn ra tổng cộng sáu vòng và vận hành rất trơn tru, vượt ngoài mong đợi của tôi. Tiết học kéo dài 75 phút; tôi dành 10–15 phút đầu để giải thích luật chơi và chia nhóm sinh viên. Sau đó, mỗi vòng chơi diễn ra trong 8–10 phút. Cuối cùng, tôi dành 5 phút cuối giờ để đưa ra nhận xét tổng kết. Sinh viên tham gia rất nhiệt tình xuyên suốt game, và sau giờ học có hai sinh viên chia sẻ với tôi rằng các em rất thích hoạt động này và học được rất nhiều điều. Dưới đây là hai bức ảnh tôi chụp trong giờ học, ghi lại quá trình sinh viên tính toán, đàm phán thương vụ và đối chiếu kết quả của mình với phiên bản của tôi (được hiển thị trên màn hình).

[671] ![Bảng tính nhà đầu tư phiên bản của giảng viên](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture1-2-300x226.png)

[672] *Hình 22.* Bảng tính nhà đầu tư phiên bản của giảng viên

[673] ![Sinh viên chơi game mô phỏng Nhà đầu tư – Doanh nhân](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture2-2-300x237.png)

[674] *Hình 23.* Sinh viên chơi game mô phỏng Nhà đầu tư – Doanh nhân

[675] [Phụ lục I: Tài liệu phát tay cho các nhóm nhà đầu tư trong game mô phỏng Nhà đầu tư – Doanh nhân](https://mlpp.pressbooks.pub/gamebasedlearning/back-matter/appendix/)

[676] [Phụ lục II: Tài liệu phát tay cho các nhóm doanh nhân trong game mô phỏng Nhà đầu tư – Doanh nhân](https://mlpp.pressbooks.pub/gamebasedlearning/back-matter/appendix-ii-handout-to-entrepreneur-groups/)

[677] ## Game thẻ bài về danh pháp cho môn Hoá học

[678] Từ trước đến nay, sinh viên thường gặp rất nhiều khó khăn với danh pháp — tức việc gọi tên và viết công thức các hợp chất — trong học phần Hoá học 100. Chem 100, *Chemistry and Society*, là một học phần kéo dài một học kỳ gồm 4 tín chỉ thuộc khối kiến thức giáo dục đại cương, với khoảng 70% sinh viên đăng ký là sinh viên chuyên ngành giáo dục tiểu học hoặc giáo dục đặc biệt. Sĩ số tối đa của lớp là 96 và học phần thường đạt gần mức tối đa này.

[679] Khái niệm danh pháp xuất hiện hai lần trong học phần. Lần đầu tiên nằm trong nội dung ôn tập cho bài thi thứ hai trong số bốn bài thi của môn học. Sinh viên được yêu cầu viết tên và công thức của các hợp chất nhị nguyên (hợp chất hai nguyên tố). Trước đó, sinh viên đã học về bảng tuần hoàn và ghi nhớ tên một số nguyên tố. Lần thứ hai nằm trong nội dung của bài thi thứ tư. Lần này, sinh viên phải viết tên và công thức của các hợp chất hữu cơ. Tôi đã thử nhiều phương pháp giảng dạy khác nhau để giúp sinh viên nắm vững các quy tắc và khái niệm về danh pháp. Tôi đã dùng bài giảng truyền thống và hoạt động [Học tập khám phá có hướng dẫn theo quy trình](https://pogil.org/) (POGIL). Dù hoạt động POGIL hiệu quả hơn so với giảng bài truyền thống, tôi vẫn chưa hài lòng với mức độ thành công của sinh viên. Các em vẫn loay hoay khi viết tên và công thức cho các hợp chất nhị nguyên và hợp chất hữu cơ. Tôi tiếp tục tìm cách hỗ trợ sinh viên với nội dung này. Trong mùa hè và mùa thu năm 2018, tôi đã phát triển các game thẻ bài để giúp sinh viên tiếp cận các khái niệm về danh pháp.

[680] Sinh viên trong lớp tôi vốn thường xuyên làm việc nhóm, nên việc hoạt động theo nhóm khi chơi game không có gì xa lạ. Các nhóm cũng nộp "bài tập về nhà" trong mỗi buổi học. Vì hoạt động game đầu tiên diễn ra vào khoảng tuần thứ sáu của học kỳ, sinh viên đã quen thuộc với các thành viên trong nhóm nên tôi không phải mất thời gian giúp các em làm quen với làm việc nhóm.

[681] **Triển khai trên lớp**

[682] Đối với hợp chất nhị nguyên, tôi trình bày một "bài giảng" ngắn về các khái niệm chung của danh pháp. Sau đó, sinh viên làm việc theo nhóm, luân phiên trải qua ba biến thể game thẻ bài. Ba biến thể này tương ứng với ba loại hợp chất nhị nguyên khác nhau mà chúng tôi học trong học phần. Mỗi nhóm bốn sinh viên được phát một bộ thẻ liệt kê nhiều loại ion khác nhau. Sinh viên làm theo một bộ hướng dẫn giúp các em viết tên của nhiều công thức hoá học khác nhau. Cách này rất hiệu quả đối với hợp chất ion, còn với hợp chất phân tử, game được điều chỉnh lại cho phù hợp với các quy tắc gọi tên đã quy định cho loại hợp chất này.

[683] ![Hướng dẫn chơi game thẻ bài danh pháp](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture1-3-225x300.png)

[684] *Hình 24*. Hướng dẫn chơi game thẻ bài danh pháp

[685] ![Bộ thẻ hợp chất nhị nguyên số 1](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture2-3-300x225.png)

[686] *Hình 25.* Bộ thẻ hợp chất nhị nguyên số 1

[687] ![Bộ thẻ hợp chất nhị nguyên số 2](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture3-2-225x300.png)

[688] *Hình 26.* Bộ thẻ hợp chất nhị nguyên số 2

[689] Đối với hợp chất hữu cơ, sinh viên được phát các thẻ ghi nhiều nguyên tử carbon, nguyên tử hydrogen và các loại liên kết khác nhau. Các em cũng được phát các thẻ ghi tên hợp chất hữu cơ. Mục tiêu của game này là dùng các thẻ để lắp ghép cấu trúc của hợp chất hữu cơ tương ứng.

[690] **![Bộ thẻ và hướng dẫn chơi hợp chất hữu cơ. Các thẻ gồm nhiều nguyên tử carbon, nguyên tử hydrogen và các loại liên kết khác nhau.](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture4-1-300x226.png)**

[691] *Hình 27.* Bộ thẻ và hướng dẫn chơi hợp chất hữu cơ.

[692] ![Thẻ hợp chất hữu cơ và thẻ nguyên tử](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture5-2-225x300.png)

[693] *Hình 28.* Thẻ hợp chất hữu cơ và thẻ nguyên tử

[694] **![Cận cảnh thẻ hợp chất hữu cơ và thẻ nguyên tử](https://mlpp.pressbooks.pub/app/uploads/sites/919/2021/04/Picture6-2-300x225.png)**

[695] *Hình 29.* Cận cảnh thẻ hợp chất hữu cơ và thẻ nguyên tử

[696] **Kết quả của trải nghiệm game**

[697] Quan sát của tôi trong những ngày sinh viên chơi game cho thấy mức độ tham gia, gắn kết của các em rất cao, thể hiện qua việc thảo luận sôi nổi về danh pháp, tận dụng cả bàn đầu lớp lẫn sàn nhà và tự lập nhóm theo bất kỳ cách nào thuận tiện nhất; sinh viên chủ động hỏi xin từng biến thể tiếp theo trong suốt buổi học. Các em nhận xét rằng mình rất thích game này và đã học được cách viết tên cũng như công thức của các hợp chất.

[698] Dù hướng dẫn cho từng biến thể game đều được cung cấp sẵn, sinh viên vẫn được tự do sử dụng bộ game theo cách phù hợp nhất với mình. Một số nhóm chơi đúng theo luật đã viết, một số nhóm khác lại điều chỉnh luật như cùng làm việc theo nhóm thay vì thi đấu cá nhân — thiên về hợp tác hơn là cạnh tranh. Game hợp chất hữu cơ được chơi khoảng bảy tuần sau loạt game đầu tiên, và sinh viên bắt nhịp rất nhanh với học liệu mà hầu như không cần giải thích nhiều. Một lần nữa, mức độ tham gia, gắn kết rất cao lại được ghi nhận, với rất nhiều cuộc thảo luận, giải thích cho nhau, tra cứu vở ghi để kiểm chứng đáp án, hỏi ý kiến giảng viên và chia sẻ giữa các nhóm.

[699] **Hướng phát triển trong tương lai**

[700] Tôi vẫn đang tiếp tục chỉnh sửa và hoàn thiện các game này. Phản hồi từ sinh viên có đề xuất làm kích thước thẻ nhỏ hơn cho bộ hợp chất nhị nguyên, vì các em gặp khó khăn khi trải các thẻ cỡ lớn trên diện tích mặt bàn hạn chế ở một phòng học. Tôi tiếp tục sử dụng game danh pháp và game hoá hữu cơ trong học phần Chem 100, đồng thời mở rộng việc áp dụng các game này sang học phần Chem 191 — Chemistry Applications. Chem 191 dành cho sinh viên các chuyên ngành kỹ thuật xây dựng, kỹ thuật điện và kỹ thuật cơ khí — một nhóm đối tượng người học rất khác so với Chem 100.
