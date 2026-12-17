# odn-33

[1] ## RepRap

[2] ## **RepRap** Tính khả thi của thiết kế mở

[3] Erik de Bruijn

[4] **Hệ thống chế tạo số RepRap có thể in 3D một phần lớn các bộ phận của chính nó. Thực tế, nó tự tái tạo được gần 90% những bộ phận cơ khí thực sự quan trọng — vốn chứa đựng phần lớn tri thức thiết kế. 10% còn lại là đầu phun nhiệt và các bảng mạch điện tử chính dùng để điều khiển động cơ.**

[5] Điều này cho phép một cộng đồng phi tập trung tự sản xuất độc lập các bộ phận vật lý dựa trên những thiết kế số được chia sẻ qua internet. Bên cạnh việc cải tiến thiết bị, những người dùng đổi mới sáng tạo còn phát triển các hạ tầng cộng tác chuyên biệt. Ví dụ về các hạ tầng này gồm có Thingiverse, một nền tảng chia sẻ thiết kế trên web, và CloudSCAD, một công cụ tạo mô hình CAD 3D khối đặc trên web.

[6] Trong khi phát triển phần mềm mã nguồn mở đã được nghiên cứu sâu rộng, người ta vẫn biết khá ít về tính khả thi của chính mô hình phát triển ấy khi áp dụng cho thiết kế một vật thể vật lý. Để lấp đầy khoảng trống tri thức này, một nghiên cứu tình huống kết hợp khảo sát cộng đồng RepRap đã được thực hiện (n=386). ^(1)

[7] Công nghệ máy in 3D mở đang đạt mức độ đón nhận và phát triển rất đáng kể, ngay cả khi so sánh với doanh số bán máy của những nhà cung cấp lớn nhất trong ngành công nghiệp đã 25 năm tuổi này. Các thành viên cộng đồng RepRap đang dành từ 145 đến 182 nhân sự toàn thời gian tương đương và đã chi từ 382.000 đến 478.000 đô la Mỹ chỉ riêng cho hoạt động đổi mới sáng tạo. Với chu kỳ tăng gấp đôi sau mỗi sáu tháng của dự án RepRap, hoàn toàn có khả năng mức độ phổ cập và tốc độ đổi mới mang tính đột phá của nó sẽ vượt qua ngành công nghiệp đương nhiệm.

[8] Thiết kế mở và phần mềm mã nguồn mở cũng có nhiều điểm tương đồng. Thông tin thiết kế có thể được mã hoá số và truyền tải rất giống mã phần mềm. Động lực phát triển hoặc cải tiến một phần mềm hay một vật thể vật lý một phần có thể bắt nguồn từ khả năng hưởng lợi khi trực tiếp sử dụng nó. Trong bối cảnh nghiên cứu này, một điểm tương đồng quan trọng khác là ở cả phần mềm mã nguồn mở lẫn thiết kế mở, các công cụ để thực hành phát triển mã nguồn mở cũng thường do chính người dùng phát triển.

[9] Trong cộng đồng, tỷ lệ chỉnh sửa phần cứng cao hơn so với phần mềm, và điều bất ngờ là những chỉnh sửa phần cứng được kỳ vọng là tương đối dễ để người khác tái tạo hơn. Mức độ cộng tác ở phần mềm cũng cao hơn so với phần cứng.

[10] Thiết kế vật lý mã nguồn mở, còn gọi là thiết kế mở, khác với phần mềm mã nguồn mở ở chỗ nó mang hình thái hiện hữu vật lý. Điều này kéo theo những hệ quả đối với việc phổ biến tri thức liên quan cũng như khâu hậu cần của hình thái ấy, khiến nhiều nhà quan sát cho rằng thiết kế mở khác biệt về bản chất. Hơn nữa, phần mềm mã nguồn mở (OSS) còn khác với thiết kế mở ở mức độ hoàn thiện của các giấy phép.

[11] ### Chế tạo cá nhân

[12] Trong nghiên cứu, sự chú ý đặc biệt được dành cho vai trò của năng lực mà chế tạo số mang lại, cùng tác động của chúng đến khả năng cộng tác. Năng lực này ảnh hưởng tới chi phí phát triển, sản xuất, tái tạo và phân phối các đổi mới mang hình thái vật lý. Tuy tri thức ẩn gắn trong tạo tác có ảnh hưởng đến nơi diễn ra hoạt động đổi mới, những hệ quả của ‘tính hiện thân vật lý’ này vẫn có thể được giảm nhẹ. Kết quả khảo sát cho thấy mức độ chia sẻ, cộng tác và thậm chí cả khả năng tái tạo theo cảm nhận đối với phần cứng đều cao hơn khi so với phần mềm. Điều này củng cố nhận định rằng các công cụ chế tạo cá nhân có thể đóng vai trò quan trọng trong việc thúc đẩy hoạt động phân tán của thiết kế mở.

[13] Thông qua Thingiverse, 1.486 thiết kế vật thể vật lý đã được chia sẻ trong sáu tháng qua. Đồng thời, hơn 10.000 vật thể đã được các máy móc của thành viên tự chế tạo độc lập. Dù con số này vốn đã rất đáng kể, mức độ hoạt động ấy vẫn đang thể hiện đặc trưng tăng trưởng theo cấp số nhân tương tự.

[14] Bằng cách cung cấp công cụ, hạ tầng và các động lực khuyến khích, cộng đồng RepRap vận dụng phương pháp luận phát triển mã nguồn mở để thiết kế các vật thể vật lý, đạt được thành công lớn và thúc đẩy quá trình dân chủ hoá hoạt động này. Khả năng mở rộng của hiện tượng này kéo theo nhiều hệ quả. Việc sở hữu bản thiết kế số của một sản phẩm ngày càng trở nên hấp dẫn hơn so với việc phải tìm mua vật thể vật lý. Một phần nguyên nhân nằm ở khâu hậu cần của vật thể vật lý, bao gồm thời gian chờ giao hàng và chi phí vận chuyển.

[15] Nhiều thành viên cộng đồng RepRap sở hữu năng lực chế tạo mà người bình thường chưa có điều kiện tiếp cận. Dù điều này phần nào giới hạn tính phổ quát hiện tại của các phát hiện nghiên cứu, có nhiều cơ sở để kỳ vọng khả năng cao là trong tương lai gần, mỗi cá nhân sẽ tiếp cận được chế tạo số. Sự phát triển và phổ cập nhanh chóng của những công nghệ chế tạo ngày càng phải chăng nhưng mạnh mẽ và hữu ích hơn, kết hợp với logic càng chia sẻ càng tăng giá trị (anti-rival) của thiết kế mở, cho phép quá trình phát triển cộng tác do người dùng làm chủ tạo ra những tác động sâu rộng đối với việc cung ứng hàng hoá trong xã hội.

[16] → [reprap.org](http://reprap.org "http://reprap.org")

[17] 1.  Erik de Bruijn thực hiện nghiên cứu có nhan đề ‘On the viability of the Open Source Development model for the design of physical object: Lessons learned from the RepRap project’ cùng với Jeroen de Jong (EIM và Erasmus University Rotterdam) và Eric von Hippel (MIT Sloan School of Management). Có sẵn trực tuyến tại [thesis.erikdebruijn.nl/master/MScThesis-ErikDeBruijn-2010.pdf](http://thesis.erikdebruijn.nl/master/MScThesis-ErikDeBruijn-2010.pdf "http://thesis.erikdebruijn.nl/master/MScThesis-ErikDeBruijn-2010.pdf"), truy cập ngày 19 tháng 11 năm 2010. ↩

[18] ## Shareable

[19] ## **Shareable** Thiết kế mở cho nền kinh tế tiếp cận

[20] Neal Gorenflo

[21] **Giống như mọi đổi mới sáng tạo khác, bản thân thiết kế mở không tốt cũng chẳng xấu. Giá trị xã hội của nó phụ thuộc hoàn toàn vào cách nó được sử dụng. Nó có thể phục vụ lợi ích chung, hoặc cũng có thể bị dùng để huỷ hoại những cộng đồng con người và hệ sinh thái mà chúng ta nương tựa để sinh tồn.**

[22] Viễn cảnh sau không chỉ bi thảm mà còn thật nhàm chán. Chúng ta xứng đáng với một câu chuyện hay hơn thế! Loài người đã tích luỹ tới 2,5 năm nợ sinh thái. ^(1) Và khoản nợ ấy đang phình to chóng mặt — năm nay ước tính chúng ta sẽ tiêu thụ 150% lượng tài nguyên mà Trái Đất có thể tái tạo. ^(2) Bất chấp mức độ tiêu xài hoang phí ấy, vẫn còn một tỷ bạn đồng hành cùng chúng ta trên Con tàu vũ trụ Trái Đất đang sống trong cảnh cùng cực. Đúng là một THẤT BẠI THẢM HẠI!

[23] Vậy câu hỏi đặt ra là: bạn có thể góp phần đảo ngược món nợ sinh thái và đưa một tỷ người thoát nghèo bằng cách nào? Đây mới là thử thách xứng tầm với tài năng sáng tạo phi thường của bạn. Tất nhiên, bạn vẫn còn thời gian để in bức tượng Obi-Wan Kenobi bằng chiếc máy in 3D của mình, nhưng cũng hãy dành chút thời gian cho CHIẾN THẮNG NGOẠN MỤC này nữa! Chẳng lẽ bạn không nghĩ loài người còn những chân trời thú vị hơn để hướng tới thay vì diệt vong sao? Hãy cùng nhìn vấn đề ở cấp độ sản phẩm để phác ra một lộ trình khả dĩ.

[24] Điều hiển nhiên là chúng ta không cần thêm đồ đạc. 99% những thứ con người làm ra trở thành rác thải chỉ sau sáu tháng. ^(3) Và phần lớn đồ đạc của chúng ta đều nằm không hầu hết thời gian. Chẳng hạn: ô tô nằm yên trung bình 22 giờ mỗi ngày; máy khoan điện tổng cộng chỉ được dùng trung bình 20 phút; phần lớn máy cắt cỏ chỉ được dùng 4 giờ mỗi năm. ^(4)

[25] ### Học hỏi từ mô hình chia sẻ xe

[26] Vậy chúng ta có thể làm gì với thực trạng này? Mô hình chia sẻ xe mang đến một gợi ý. Dĩ nhiên rồi, chúng ta nên chia sẻ! Các số liệu về chia sẻ xe cho thấy sự chuyển biến tích cực có thể đến từ một nền kinh tế tiếp cận — nơi sản phẩm trở thành dịch vụ mà người dùng tiếp cận theo nhu cầu. Một nghiên cứu năm 2010 ^(5) trên hơn 6.000 thành viên chia sẻ xe ở Bắc Mỹ cho thấy 51% người tham gia vốn không sở hữu ô tô nhưng muốn có quyền sử dụng khi cần. Gần một phần tư số thành viên đã từ bỏ xe riêng, tổng cộng 1.400 chiếc. Một nghiên cứu năm 2004 của UC Berkeley về City Carshare ^(6) phát hiện các thành viên lái xe ít hơn 47% sau khi tham gia và cắt giảm được 700.000 pound khí thải CO2. Nếu bạn băn khoăn liệu chia sẻ xe có làm tình hình tệ hơn vì giúp nhiều người tiếp cận ô tô hơn hay không, hãy cân nhắc rằng tỷ lệ trung bình giữa xe và người dùng trong các hệ thống chia sẻ xe Bắc Mỹ là 1:24. ^(7) Hãy so sánh con số đó với tình trạng sở hữu xe tại Mỹ, nơi số ô tô nhiều hơn số người lái với tỷ lệ 1,2 trên 1. ^(8) Và lợi ích vẫn chưa dừng lại ở đó — các công ty chia sẻ xe ^(9) đang hợp tác với những công ty đi chung xe nhằm tăng số hành khách trên mỗi lượt thuê xe.

[27] Tôi không biết có đổi mới sáng tạo nào khác vừa mở rộng khả năng tiếp cận tài nguyên *vừa* giảm dấu chân môi trường như vậy. Các cuộc khủng hoảng môi trường và năng lượng khiến một số người nghĩ rằng chúng ta phải thắt lưng buộc bụng để sinh tồn. Chia sẻ mang đến một câu chuyện tốt đẹp hơn — nó cho thấy chúng ta vẫn có thể sống tốt mà vẫn giảm được dấu chân môi trường của mình.

[28] Nhưng tác động của nó còn vượt xa những mối bận tâm vật chất. Nghiên cứu cho thấy ^(10) việc chia sẻ giúp chúng ta hạnh phúc hơn và có thể kéo dài tuổi thọ. Ngoài ra, nghiên cứu New Sharing Economy ^(11) do Shareable Magazine ^(12) và Latitude Research ^(13) thực hiện chỉ ra rằng những người tham gia chia sẻ xe cũng chia sẻ trên nhiều lĩnh vực hơn hẳn so với người không chia sẻ xe — 11 so với 8. Chia sẻ không chỉ mang lại nhiều lợi ích mà còn sinh ra thêm nhiều sự chia sẻ khác. Đúng là một cú hack đầy tinh tế.

[29] Tin vui còn tiếp tục — các doanh nhân đang áp dụng khuôn mẫu chia sẻ xe vào đủ loại tài sản, bao gồm chỗ đỗ xe, ^(14) máy bay và thuyền, ^(15) ống kính máy ảnh, ^(16) sách giáo khoa, ^(17) quần áo trẻ em, ^(18) túi xách, ^(19) phòng trống ^(20) và nhà ở, ^(21) không gian văn phòng, ^(22) đồ dùng gia đình, ^(23) cùng rất nhiều thứ khác nữa. ^(24) Hơn thế nữa, nghiên cứu New Sharing Economy cho thấy tương lai rộng mở của việc chia sẻ — 75% người tham gia cảm thấy mức độ chia sẻ tài sản vật chất của họ sẽ tăng lên trong năm năm tới. Rachel Botsman, ^(25) tác giả cuốn *Collaborative Consumption*, ^(26) tin rằng nền kinh tế tiếp cận có thể đạt quy mô lớn ngang ngửa cuộc Cách mạng Công nghiệp.

[30] Vì vậy, tôi mời bạn cùng chung tay xây dựng nền kinh tế tiếp cận. Ngoài bức tượng Obi-Wan Kenobi kia ra, có lẽ chẳng còn cách nào xứng đáng hơn để phát huy tài năng của bạn.

[31] → [shareable.net/](http://shareable.net/ "http://shareable.net/")

[32] 1.  liên kết: [www.footprintnetwork.org/en/index.php/GFN/page/glossary/#ecologicaldebt](http://www.footprintnetwork.org/en/index.php/GFN/page/glossary/#ecologicaldebt "http://www.footprintnetwork.org/en/index.php/GFN/page/glossary/#ecologicaldebt") ↩
2.  liên kết: [www.footprintnetwork.org/en/index.php/GFN/page/earth_overshoot_day](http://www.footprintnetwork.org/en/index.php/GFN/page/earth_overshoot_day "http://www.footprintnetwork.org/en/index.php/GFN/page/earth_overshoot_day") ↩
3.  liên kết: [dangerousintersection.org/2010/08/24/beware-annie-leonards-depressing-presentation-about-all-of-our-stuff-unless-youre-ready-to-implement-big-changes/](http://dangerousintersection.org/2010/08/24/beware-annie-leonards-depressing-presentation-about-all-of-our-stuff-unless-youre-ready-to-implement-big-changes/ "http://dangerousintersection.org/2010/08/24/beware-annie-leonards-depressing-presentation-about-all-of-our-stuff-unless-youre-ready-to-implement-big-changes/") ↩
4.  liên kết: [www.amazon.co.uk/Whats-Mine-Yours-Collaborative-Consumption/dp/B003VIWNEO](http://www.amazon.co.uk/Whats-Mine-Yours-Collaborative-Consumption/dp/B003VIWNEO "http://www.amazon.co.uk/Whats-Mine-Yours-Collaborative-Consumption/dp/B003VIWNEO") ↩
5.  liên kết: [www.carsharing.net/library/Martin-Shaheen-Lidicker-TRR-10-3437.pdf](http://www.carsharing.net/library/Martin-Shaheen-Lidicker-TRR-10-3437.pdf "http://www.carsharing.net/library/Martin-Shaheen-Lidicker-TRR-10-3437.pdf") ↩
6.  liên kết: [www.citycarshare.org/pressrelease_01-12-04.do](http://www.citycarshare.org/pressrelease_01-12-04.do "http://www.citycarshare.org/pressrelease_01-12-04.do") ↩
7.  Go To 2040 Regional Comprehensive Plan Strategy Analysis, [bit.ly/ci4RHo](http://bit.ly/ci4RHo "http://bit.ly/ci4RHo") ↩
8.  liên kết: [en.wikipedia.org/wiki/Passenger_vehicles_in_the_United_States”](http://en.wikipedia.org/wiki/Passenger_vehicles_in_the_United_States\ "http://en.wikipedia.org/wiki/Passenger_vehicles_in_the_United_States\") \l “Vehicle_and_population_ratios\_.28millions.29_since_1960 ↩
9.  liên kết: [www.zimride.com/zipcar](http://www.zimride.com/zipcar "http://www.zimride.com/zipcar") ↩
10. liên kết: [shareable.net/blog/seven-ways-that-sharing-can-make-you-happy-and-healthy](http://shareable.net/blog/seven-ways-that-sharing-can-make-you-happy-and-healthy "http://shareable.net/blog/seven-ways-that-sharing-can-make-you-happy-and-healthy") ↩
11. liên kết: [shareable.net/blog/the-new-sharing-economy](http://shareable.net/blog/the-new-sharing-economy "http://shareable.net/blog/the-new-sharing-economy") ↩
12. liên kết: [shareable.net](http://shareable.net "http://shareable.net") ↩
13. liên kết: [www.life-connected.com/](http://www.life-connected.com/ "http://www.life-connected.com/") ↩
14. liên kết: [www.parkatmyhouse.com/uk/](http://www.parkatmyhouse.com/uk/ "http://www.parkatmyhouse.com/uk/") ↩
15. liên kết: [sharezen.com/](http://sharezen.com/ "http://sharezen.com/") ↩
16. liên kết: [www.borrowlenses.com/](http://www.borrowlenses.com/ "http://www.borrowlenses.com/") ↩
17. liên kết: [www.chegg.com/](http://www.chegg.com/ "http://www.chegg.com/") ↩
18. liên kết: [www.thredup.com/](http://www.thredup.com/ "http://www.thredup.com/") ↩
19. liên kết: [www.bagborroworsteal.com/](http://www.bagborroworsteal.com/ "http://www.bagborroworsteal.com/") ↩
20. liên kết: [www.couchsurfing.org/](http://www.couchsurfing.org/ "http://www.couchsurfing.org/") ↩
21. liên kết: [www.airbnb.com/](http://www.airbnb.com/ "http://www.airbnb.com/") ↩
22. liên kết: [en.wikipedia.org/wiki/Coworking](http://en.wikipedia.org/wiki/Coworking "http://en.wikipedia.org/wiki/Coworking") ↩
23. liên kết: [rentalic.com/](http://rentalic.com/ "http://rentalic.com/") ↩
24. liên kết: [us.zilok.com/](http://us.zilok.com/ "http://us.zilok.com/") ↩
25. liên kết: [www.rachelbotsman.com/](http://www.rachelbotsman.com/ "http://www.rachelbotsman.com/") ↩
26. liên kết: [www.collaborativeconsumption.com/](http://www.collaborativeconsumption.com/ "http://www.collaborativeconsumption.com/") ↩

[33] ## Thingiverse

[34] ## **Thingiverse** Cách internet, sự chia sẻ và chế tạo số đang mở ra làn sóng phần cứng mã nguồn mở mới

[35] Zach Smith

[36] **Thingiverse.com ra đời vào một buổi chiều thứ Bảy thảnh thơi cuối tháng 10 năm 2008. Lúc đó tôi đang ở hackerspace địa phương, NYC Resistor, cùng cậu bạn Bre Pettis. Như thường lệ, chúng tôi đang mày mò chiếc máy RepRap của mình và mơ về ngày in 3D hiện diện khắp mọi nơi. Vừa làm, chúng tôi vừa tán gẫu xem sẽ tuyệt thế nào nếu bạn có một chiếc máy in 3D làm ra được bất cứ thứ gì bạn muốn. Chúng tôi nhất trí rằng một trong những điều thú vị nhất chính là có thể tải các bản thiết kế từ internet về, để rồi máy in 3D biến chúng thành những đồ vật thật ngoài đời.**

[37] Sau đó chúng tôi tự hỏi điều ấy trông sẽ ra sao. Chúng tôi tìm nhanh trên Google và phát hiện hầu hết các kho mô hình 3D trên mạng đều bị khoá sau tường thu phí. Chúng tôi vừa sốc vừa bất bình; tương lai của chế tạo số lẽ ra phải giải phóng chúng ta khỏi sự kìm kẹp của chi phí phân phối khi chúng ta đưa các phương thức của phần mềm tự do vào phần cứng. Vốn là kiểu người thích hành động hơn lời nói, chúng tôi bắt tay xây dựng một trang web phản ánh chính tương lai mà mình mong muốn.

[38] Thingiverse được xây dựng ngay từ đầu như một không gian để mọi người tự do chia sẻ các thiết kế số cho vật thể vật lý. Chúng tôi thiết kế trang web sao cho rộng mở hết mức có thể. Nó chấp nhận gần như mọi tệp số, miễn đó là thiết kế của một vật thể vật lý thực thụ. Thực tế, phần lớn những thiết kế đầu tiên trên trang là các bản vẽ vector dùng cho máy cắt laser. Về sau, chúng tôi mở rộng hỗ trợ thêm mô hình 3D, mạch điện tử và các thiết kế dành cho máy CNC.

[39] Khi bộ khung sơ khai đã vào guồng, chúng tôi bắt đầu bổ sung những tính năng khuyến khích thiết kế mở và cộng tác. Bước đầu tiên là một hệ thống cấp phép cho phép người dùng nêu rõ ràng loại giấy phép áp dụng cho các tệp được đăng tải. Các nhà thiết kế có thể chọn từ nhiều giấy phép khác nhau, bao gồm Creative Commons, GPL, LGPL, BSD và phạm vi công cộng. Thông tin giấy phép thậm chí còn có sẵn ở định dạng máy đọc được ngay trên trang. Chúng tôi cũng muốn thúc đẩy sự cộng tác bằng cách tích hợp hệ thống thiết kế phái sinh, cho phép mọi người tải lên các phiên bản chỉnh sửa của một thiết kế. Tính năng này nhanh chóng được yêu thích vì giúp các thiết kế chỉnh sửa dễ dàng ghi công tác giả gốc, đồng thời tạo ra một cấu trúc cây trực quan hiển thị toàn bộ các thiết kế phái sinh hiện có. Đây là thắng lợi cho cả các nhà thiết kế lẫn những người muốn cải tiến các thiết kế sẵn có. Nhà thiết kế được ghi nhận công sức ban đầu, còn người dùng thì dễ dàng tìm thấy những phiên bản thiết kế mới nhất.

[40] Kết quả là Thingiverse hiện là mái nhà của gần 4.000 vật thể mã nguồn mở. Trang có hơn 5.000 người dùng tích cực và gần 1 triệu lượt tải xuống trên toàn bộ các tệp thiết kế. Nơi đây quy tụ vô vàn dự án phần cứng mã nguồn mở đa dạng. Trên Thingiverse, bạn có thể tải về dụng cụ mở nắp chai mã nguồn mở, tượng điêu khắc, robot, đồ chơi, công cụ và thậm chí cả máy in 3D. Đây là kho lưu trữ phần cứng mã nguồn mở lớn nhất trên internet và là một nơi tuyệt vời để bạn chia sẻ những món đồ của mình với thế giới.

[41] → [www.thingiverse.com](http://www.thingiverse.com "http://www.thingiverse.com")
