# ptg-20

[1] *Hình 5: DEAD CELLS cho thấy chiếc rương Twitch nằm ngay cạnh người chơi và nhân vật “Captain Chicken” có hiển thị tên người dùng của thành viên khán giả*

[2] Nguồn: Ảnh chụp màn hình: Brandis/Bozkurt

[3] DEAD CELLS cung cấp nhiều hình thức tham gia khác nhau cho khán giả, qua đó hướng đến việc đáp ứng đồng thời nhiều kiểu người chơi thuộc nhóm khán giả. Trong khi một số người có thể thích tham gia trực tiếp vào buổi phát trực tiếp bằng cách xuất hiện trong vai nhân vật đồng hành — điều cũng đi kèm với kỳ vọng tham gia tích cực và nổi bật hơn vào cuộc trò chuyện trong khung chat — thì những người khác lại thích tham gia một cách thầm lặng hơn thông qua việc bỏ phiếu ở các tình huống khác nhau mà không phải ràng buộc với bất kỳ trách nhiệm nào. Chế độ streamer của DEAD CELLS vẫn là một trải nghiệm nhẹ nhàng đối với khán giả, với các khả năng tương tác còn hết sức hạn chế. Dẫu vậy, nó đã gợi mở những tiềm năng có thể đạt được thông qua việc sử dụng Twitch API.

[4] ### KHẢ DỤNG TÍNH

[5] Thiết kế game theo truyền thống thường tập trung vào người chơi khi nỗ lực tạo ra những hệ thống hấp dẫn và thú vị để chơi. Nếu một nhà thiết kế muốn tạo ra một game hướng tới việc phát trực tiếp (livestream), họ còn phải cân nhắc thêm việc làm thế nào để buổi phát sóng game trở nên cuốn hút đối với một tập thể khán giả không trực tiếp tác động lên chính lối chơi. Hơn nữa, khán giả cũng nhận thức được sự hiện diện của nhau và có thể tương tác, phản hồi ngay cả ngoài phạm vi của game, tức là trong khung chat. Trong trường hợp của chơi cùng khán giả (Audience Gaming), hai yếu tố thiết kế này giao thoa với nhau, bởi khán giả có thể đồng thời vừa là người chơi vừa là người xem, hoặc chuyển đổi qua lại giữa hai vai trò này một cách mượt mà. Điều này dẫn đến ba khả dụng tính (affordance) cốt lõi của chơi cùng khán giả:

[6] Lối chơi có thể trình diễn (Performable Gameplay): Để hình thức chơi cùng khán giả có thể diễn ra, một game kỹ thuật số phải hỗ trợ việc phát trực tiếp. Nhìn chung, điều này áp dụng cho bất kỳ game nào có thể được ghi hình và phát sóng. Cụ thể hơn, nó có nghĩa là các hệ thống của game có thể được vận dụng để tạo nên một màn trình diễn thú vị. Điều này đặc biệt đúng với những game cho phép lối chơi mở và nhiều hình thức tương tác đa dạng — chính điều đó khiến việc theo dõi trở nên lôi cuốn vì diễn biến không dễ bị đoán trước. Ví dụ tiêu biểu có thể kể đến các game nhiều người chơi như LEAGUE OF LEGENDS (2009) hay các game sandbox như MINECRAFT (2011).

[7] Tác động của khán giả (Audience Impact): Khán giả phải có khả năng giao tiếp trực tiếp với hệ thống của game mà streamer không thể can thiệp vào quá trình giao tiếp này. Streamer vẫn nắm quyền kiểm soát tình huống, nhưng không thể lúc nào cũng kiểm duyệt hay xác nhận mọi tương tác của khán giả với game. Điều này cũng đồng nghĩa rằng chơi cùng khán giả luôn đòi hỏi và mở ra một bối cảnh nhiều người chơi.

[8] Lối chơi bất đối xứng (Asymmetrical Gameplay): Trong bối cảnh chơi cùng khán giả, cả streamer lẫn khán giả đều đóng vai trò là người chơi của game. Tuy nhiên, các phương thức tương tác với game lại tạo ra những quyền chủ động (agency) khác nhau dựa trên vai trò của mỗi bên. Streamer luôn là người kiểm soát game vì họ là chủ phòng của phiên chơi và điều khiển chính buổi phát trực tiếp. Khán giả luôn hành động trên nền tảng đó và ngay từ đầu chỉ có thể tác động đến những gì mà streamer và game cho phép. Đây được gọi là “lối chơi bất đối xứng”. Jesse Schell phân biệt giữa “game đối xứng” và “game bất đối xứng” bằng cách xem xét các khả năng hành động của người chơi trong một game. Trong các game đối xứng, sự cân bằng phân bổ đồng đều các khả năng hành động giữa các tác nhân khác nhau có năng lực hành động trong hệ thống game. Còn trong một game bất đối xứng, các tác nhân khác nhau được trao những khả năng hành động khác nhau, qua đó tạo nên lối chơi phức tạp và đa dạng hơn.^11^

[9] ### CÁ NHÂN VÀ NHÓM XÃ HỘI

[10] Đối với chơi cùng khán giả, điều cốt yếu là phải phân biệt giữa việc trao quyền cho cá nhân với tư cách một người chơi và cho một nhóm xã hội với tư cách một tập thể người chơi. Điều này có nghĩa là có hai dạng quyền chủ động vốn gắn liền với hình thức tương tác này, được Seering và các cộng sự mô tả là “quyền chủ động cá nhân” (individual agency) và “quyền chủ động xã hội” (social agency).^12^

[11] “Quyền chủ động cá nhân” rất quan trọng đối với từng người chơi riêng lẻ, những người phải tin rằng mình có thể tác động đến các hệ thống của game và qua đó ảnh hưởng đến kết cục của ván chơi thông qua các thao tác đầu vào của bản thân. Đối với các nhà thiết kế game, điều này có thể đồng nghĩa với việc mang đến một chuỗi những quyết định thú vị — cách mà Sid Meier ưa dùng để tư duy về thiết kế game.^13^ Tuy nhiên, “quyền chủ động cá nhân” không chỉ gắn với hành vi đơn giản là có quyền lựa chọn. Tannenbaum và Tannenbaum mở rộng ý tưởng này bằng cách mô tả quyền chủ động trong game thông qua việc tập trung vào quá trình kiến tạo ý nghĩa của người chơi:

[12] > “Trong trường hợp này, quyền chủ động không phải là việc chọn giữa các phương án, mà đúng hơn là việc bày tỏ chủ đích và nhận lại một phản hồi thoả đáng đối với chủ đích ấy. Sự dấn thân theo nghĩa này có thể là một quá trình thuần tuý về mặt nhận thức, hoặc cũng có thể bao gồm các hành động của người chơi.”^14^

[13] “Quyền chủ động xã hội” mô tả quá trình một nhóm cùng kiến tạo nên bản sắc chung và hành động trong khuôn khổ những quy tắc xã hội nhất định. Đối lập với “quyền chủ động cá nhân” trong game, “quyền chủ động xã hội” xoay quanh vai trò mà một cá nhân đảm nhận trong một nhóm xã hội lớn hơn, cùng tầm ảnh hưởng kế tiếp mà nhóm đó có thể tạo ra nhờ quy mô của mình. Đối với chơi cùng khán giả, một yếu tố thiết yếu là streamer có thể tạo dựng bản sắc cho khán giả và cùng với khán giả của mình, nhằm thúc đẩy sự gắn kết và tham gia tích cực. “Các nhà thiết kế có thể cân nhắc trao cho người tham gia quyền chủ động xã hội như một hình thức gắn kết thay thế hoặc bổ trợ, nơi sự hợp tác dẫn đến sức mạnh tập thể và phần thưởng tập thể.”^15^

[14] Như vậy, “quyền chủ động xã hội” kết nối toàn bộ các khả dụng tính của chơi cùng khán giả. Lối chơi bất đối xứng cùng nhu cầu tạo ra tác động từ phía khán giả đòi hỏi các nhà thiết kế game và streamer phải tạo điều kiện cho sự hình thành của các nhóm xã hội nhằm củng cố cảm giác về bản sắc — nói ngắn gọn là cảm giác thuộc về một nhóm có sức ảnh hưởng. Chơi cùng khán giả mở rộng mô hình hình thành nhóm vốn có trước đây — vốn chỉ dựa trên tương tác trong khung chat và việc cùng nhau theo dõi một streamer (cộng đồng người hâm mộ / fandom) — bằng cách đưa vào trải nghiệm chơi game một động lực quyền lực phức tạp hơn giữa streamer, game và khán giả. Điều này thể hiện đặc biệt rõ khi đặt trong sự so sánh với các trải nghiệm nhiều người chơi cổ điển, vốn chú trọng vào sự công bằng và cân bằng. Thay vào đó, những khả năng và phương thức tương tác khác biệt mà streamer và khán giả nắm giữ để tác động lên hệ thống của game lại hoàn toàn phù hợp để khai phá tiềm năng của lối chơi bất đối xứng.

[15] Như đã mô tả ở trên, tồn tại nhiều kiểu streamer khác nhau. Chúng tôi tập trung phân tách họ dựa trên số lượng khán giả theo dõi nhằm làm nổi bật phạm vi quy mô khác nhau mà các game dành cho khán giả có thể hướng đến. Một game như DARWIN PROJECT phù hợp hơn với bầu không khí sân vận động cùng đông đảo người xem ẩn danh tham gia. Ngược lại, DEAD CELLS vừa cho phép từng thành viên khán giả riêng lẻ tạo ảnh hưởng trực tiếp bằng cách vào vai một nhân vật phụ nhỏ trong game, vừa mở ra khả năng để toàn bộ khán giả cùng bỏ phiếu về các sự kiện. Những tuỳ chọn này khiến game trở nên hấp dẫn đối với cả những nhóm khán giả nhỏ lẫn lớn.

[16] ### KẾT LUẬN

[17] Twitch và các dịch vụ phát trực tiếp khác mang đến cho các nhà thiết kế game, streamer và người chơi những hình thức biểu đạt mang tính vui chơi mới thông qua việc khai phá các kênh giao tiếp mới, cho phép khán giả tác động lên lối chơi theo nhiều cách khác nhau. Các hình thức này trải dài từ những lượt bỏ phiếu đơn giản về một số sự kiện nhất định trong game cho đến việc khán giả trở thành một phần thiết yếu trong tiến trình của game.

[18] Tiềm năng và thành công của chơi cùng khán giả xoay quanh ba khả dụng tính cốt lõi của nó: lối chơi có thể trình diễn, tác động của khán giả và lối chơi bất đối xứng. Đặc biệt, yếu tố sau cùng, với tiềm năng tạo ra những tình huống nhiều người chơi phức tạp, đã mở rộng trải nghiệm chơi game sang các không gian xã hội bao quanh nó bằng cách trao cho mọi tác nhân tham gia (game, streamer và khán giả) một kênh giao tiếp trực tiếp với nhau. Điều này không chỉ mở rộng phạm vi của các game nhiều người chơi cổ điển với những người chơi riêng lẻ, mà còn mở rộng cả hoạt động phát sóng và thảo luận về lối chơi thông qua các dịch vụ phát trực tiếp.

[19] Sự phân bổ quyền lực giữa streamer và khán giả trong chơi cùng khán giả luôn ở trạng thái mất cân bằng, bởi streamer nắm toàn quyền kiểm soát về mặt kỹ thuật đối với buổi phát trực tiếp và khung chat của mình. Họ có thể kích hoặc cấm các thành viên khán giả tuỳ ý và nhìn chung giữ quyền uy tối cao đối với buổi phát sóng. Tuy nhiên, họ cũng phụ thuộc vào khán giả và thiện chí của khán giả. Nếu streamer không đối xử tôn trọng với khán giả, khán giả có thể rời đi, và trong trường hợp các streamer chuyên nghiệp, điều đó thậm chí còn đe doạ đến nguồn thu nhập của họ. Những hình thức bất tuân khác cũng hoàn toàn có thể xảy ra.

[20] Trong chơi cùng khán giả, hai phạm vi của “quyền chủ động cá nhân” và “quyền chủ động xã hội” va chạm với nhau và phải được đáp ứng đồng thời. Cấu trúc và các hệ thống của game phải hỗ trợ một streamer cá nhân đang chơi game, đồng thời hỗ trợ một tập thể khán giả đang tương tác với game và với chính streamer đó. Đối với công việc thiết kế game, điều này đồng nghĩa với việc cần cân nhắc và khai phá một phổ tương tác rộng lớn hơn. Hiện tại, các tương tác này vẫn chịu sự quy định của Twitch API và còn giới hạn ở những hình thức tham gia đơn giản của khán giả như bỏ phiếu hay các vai trợ thủ giản đơn như chú gà trong DEAD CELLS. Sự phân bổ quyền lực bất bình đẳng vốn có giữa streamer và khán giả hứa hẹn sẽ là mảnh đất màu mỡ cho những thử nghiệm phức tạp hơn trong tương lai.

[21] **Chú thích**

[22] 1. Gandolfi, Enrico: “To Watch or to Play, It Is in the Game: The Game Culture on Twitch.tv Among Performers, Plays and Audiences,” in: Journal of Gaming & Virtual Worlds, Volume 8 Number 1 (2016), pp. 63-82.

[23] 2. Xem thêm Scully-Blaker, Rainforest et al.: “Playing Along and Playing for on Twitch: Livestreaming From Tandem Play to Performance,” in: Bui, Tung (ed.), Proceedings of the 50th Hawaii International Conference on System Sciences, ScholarSpace/AIS Electronic Library 2017, pp. 2026-2035.

[24] 3. Schenke, Gerald: The Design Space of Interactive Live Stream Gaming. A Theoretical and Practical Investigation, luận văn thạc sĩ chưa xuất bản, Cologne 2018, p. 24.

[25] 4. Hoạt động phát trực tiếp video có mối liên hệ mật thiết với các sự kiện thể thao điện tử (esports). Năm 2005, các sự kiện do Electronic Sports League (nay gọi là ESL) tổ chức lần đầu tiên được phát sóng trên truyền hình công cộng, trên kênh GIGA tại Đức (“20 Years of Esports,” ESLgaming; https://about. eslgaming.com/20-years/). Những diễn biến gần đây hơn cho thấy các tập đoàn lớn đang đầu tư mạnh tay vào lĩnh vực kinh doanh phát trực tiếp: Amazon mua lại Twitch.tv vào năm 2014 (MacMillan, Douglas/Bensinger, Greg: “Amazon to Buy Video Site Twitch for $970 Million,” The Wall Street Journal, August 26, 2014; https://online.wsj.co m/articles/amazon-to-buy-video-site-twitch-for-more-than-1-billion-1408988885), Twitter thâu tóm công ty khởi nghiệp dịch vụ phát trực tiếp Periscope vào năm 2015 (Koh, Yoree/Rusli, Evelyn M.: “Twitter Acquires Live-Video Streaming Startup Periscope,” The Wall Street Journal, March 9, 2015; https://www.wsj.com/articles/twitter-ac quires-live-video-streaming-startup-periscope-1425938498), và Google ra mắt YouTube Gaming vào năm 2015 (Dredge, Stuart: “Google Launches YouTube Gaming to Challenge Amazon-owned Twitch,” The Guardian, August 26, 2015; https://www.theguardian.com/technology/2015/aug/26/youtube-gaming-live-we bsite-apps). Nhìn chung, lượng người xem phát trực tiếp đã tăng trưởng đều đặn, chạm tới những con số khổng lồ trong các sự kiện phổ biến (Handrahan, Matthew: “The International 2017 Reached 5m Peak Concurrent Viewers,” gamesindustry.biz, August 14, 2017; https://www.gamesindustry.biz/articles/2017-08-14-the -international-2017-reached-5m-peak-concurrent-viewers; Fanelli, Jason: “Overwatch League Claims Record Viewer Numbers in 2019 Season,” Twin Galaxies, October 3, 2019; https://www.twingalaxies.com/feed_details.php/5903/overwatc h-lea gue-claims-record-viewer-numbers-in-2019-season/).

[26] 5. Xem thêm Smith, Thomas P. B./Obrist, Marianna/Wright, Peter: “Live-streaming Changes the (Video) Game,” in: Proceedings of the 11th European Conference on Interactive TV and Video – EurolTV ’13 (2013), pp. 131-138.

[27] 6. Xem thêm “Twitch Viewers Statistics,” TwitchTracker; https://twitchtracker.com/statisti cs/viewers

[28] 7. Xem thêm Astromoff, Kathy: “Twitch Extensions and Twitch API – Now Live!,” blog. twitch.tv, September 12, 2017; https://blog.twitch.tv/en/2017/09/12/twitch-extens ions-and-twitch-api-now-live-768d304162d9

[29] 8. Xem thêm Flores-Saviaga, Claudia et. al: “Audience and Streamer Participation at Scale on Twitch,” in: Atzenbeck, Claus/Rubart, Jessica (eds.), HT ’19: Proceedings of the 30th ACM Conference on Hypertext and Social Media, New York: The Association for Computing Machinery 2019, pp. 277-278.

[30] 9. Xem thêm “TPP Victory! The Thundershock Heard Around the World,” blog.twitch.tv, March 1, 2014; https://blog.twitch.tv/en/2014/03/01/tpp-victory-the-thundershoc k-heard-around-the-world-3128a5b1cdf5

[31] 10. Xem thêm sđd.

[32] 11. Xem thêm Schell, Jesse: The Art of Game Design. A Book of Lenses, Boca Raton/London/New York: CRC Press 2015, p. 203.

[33] 12. Seering, Joseph et al.: “Audience Participation Games: Blurring the Line Between Player and Spectator,” in: Mival, Oli (ed.), DIS 2017: Proceedings of the 2017 Conference on Designing Interactive Systems, New York: The Association for Computing Machinery, pp. 429-440, ở đây tr. 436-437.

[34] 13. Xem thêm Meier, Sid: “Interesting Decisions,” GDCVault, March 2012; https://www.gd cvault.com/play/1015756/Interesting

[35] 14. Tanenbaum, Karen/Tanenbaum, Theresa: “Commitment to Meaning: A Reframing of Agency in Games,” in: Penny, Simon (ed.), DAC 09: Proceedings of the Digital Arts and Culture Conference, Irvine, CA: University of California 2009; https://escholarship.org/uc/item/6f49r74n

[36] 15. J. Seering et al.: Audience Participation Games, p. 436.

[37] <<BIBLIO 5>>
