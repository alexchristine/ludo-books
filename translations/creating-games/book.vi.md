---
title: "Tạo ra game"
subtitle: "Bản dịch tiếng Việt của Creating Games"
author: ["Cathie LeBlanc", "Ian Schreiber"]
lang: vi
toc-title: "Mục lục"
rights: "CC BY 4.0. Nguyên tác © Cathie LeBlanc, có phần chuyển thể từ Game Design Concepts © 2009 Ian Schreiber (CC BY 3.0). Bản dịch: Ludo School."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {.unnumbered}

*Creating Games* là giáo trình mở của Cathie LeBlanc (Đại học Plymouth State, Hoa Kỳ), phát hành theo giấy phép Creative Commons Ghi công 4.0 (CC BY 4.0). Phần lớn nội dung được phối lại và chuyển thể từ khoá học *Game Design Concepts* (2009) của Ian Schreiber, phát hành theo giấy phép CC BY 3.0; Ludo Lab cũng có bản dịch đầy đủ của khoá học đó với tên *Các khái niệm thiết kế game*. Phần V cuối sách là các bài phân tích game do sinh viên của tác giả viết.

Bản dịch tiếng Việt do Ludo School thực hiện: Gemini dịch lượt đầu theo bảng thuật ngữ chung, Claude đối chiếu với bản gốc và biên tập. Bản dịch phát hành theo giấy phép CC BY 4.0, ghi công Cathie LeBlanc và Ian Schreiber. Một số đường dẫn trong sách trỏ về tài liệu gốc và có thể đã không còn.

Ảnh bìa: *Trò chơi của trẻ em* (Jeux d'enfants), tranh in thạch bản của Édouard Vuillard, 1897, Art Institute of Chicago, phạm vi công cộng (CC0).

Nguyên tác: https://pressbooks.usnh.edu/creatinggames/ · Giấy phép: https://creativecommons.org/licenses/by/4.0/



# Giấy phép Creative Commons

Cuốn sách này là sự kết hợp giữa tài liệu được phối lại và chuyển thể từ [khoá học thiết kế game](https://gamedesignconcepts.wordpress.com/2009/04/21/syllabus-and-schedule/) của Ian Schreiber giảng dạy vào mùa hè năm 2009 cùng với nội dung nguyên gốc của Cathie LeBlanc.

*Creating Games* của [Cathie LeBlanc](https://pressbooks.usnh.edu/creatinggames) được cấp phép theo [Giấy phép Quốc tế Creative Commons Ghi công 4.0](http://creativecommons.org/licenses/by/4.0/).

Dựa trên tác phẩm tại [https://gamedesignconcepts.wordpress.com/](https://gamedesignconcepts.wordpress.com/) ([Game Design Concepts](https://gamedesignconcepts.wordpress.com/) của [Ian Schreiber](https://gamedesignconcepts.wordpress.com/)) được cấp phép theo [Giấy phép Hoa Kỳ Creative Commons Ghi công 3.0](http://creativecommons.org/licenses/by/3.0/us/).

Bạn được tự do chia sẻ, sao chép, phân phối và truyền tải bất kỳ nội dung nào trong cuốn sách này, cũng như chuyển thể hoặc thay đổi nội dung, với điều kiện bạn phải ghi công tác phẩm cho *Game Design Concepts* của Ian Schreiber và *Creating Games* của Cathie LeBlanc.

Ảnh bìa bởi Cathie LeBlanc

# Lời giới thiệu

Tôi đã giảng dạy khoá học mang tên *Creating Games* từ năm 2008. Khoá học này đáp ứng yêu cầu về Tư duy Sáng tạo trong chương trình Giáo dục Đại cương của chúng tôi, vì vậy nó tập trung vào quy trình sáng tạo khi áp dụng vào thiết kế và phát triển game. Khoá học đã phát triển đáng kể kể từ lần đầu tôi bắt đầu giảng dạy. Suy nghĩ của tôi về khoá học cũng đã thay đổi rất nhiều kể từ những ngày đầu đó. Tuy nhiên, ngay từ đầu, khoá học đã được xây dựng dựa trên dự án với phần lớn thời lượng học kỳ dành riêng cho việc phát triển một board game nguyên bản.

Qua nhiều năm, tôi đã sử dụng nhiều giáo trình khác nhau để hỗ trợ cho khoá học. Những giáo trình này rất tuyệt vời và hữu ích, nhưng khi suy nghĩ của riêng tôi về tài liệu giảng dạy ngày càng phát triển, tôi dần chắt lọc những điểm mà tôi cho là quan trọng nhất từ các giáo trình đó, đồng thời bổ sung và biên tập ngày càng nhiều, để rồi ngày càng ít phụ thuộc vào sách giáo khoa trong quá trình giảng dạy. Tôi cũng nhận ra rằng khi học phí, chi phí ăn ở tại trường công lập của tôi ngày càng tăng, khoản chi phí mua giáo trình phát sinh thêm đã trở thành rào cản ngày càng lớn đối với việc sinh viên có thể tham gia trọn vẹn vào trải nghiệm học tập trên lớp. Tôi cũng bắt đầu quan tâm đặc biệt đến OER (Tài nguyên Giáo dục Mở) nói riêng và các thực hành sư phạm mở nói chung, cũng như những cách thức giúp chúng ta xoá bỏ các rào cản đối với giáo dục. Vào mùa xuân năm 2020, lớp học của tôi chuyển từ khoá học 3 tín chỉ sang khoá học 4 tín chỉ nên tôi cần phải suy nghĩ lại khá nhiều về cấu trúc môn học. Những thực tế khách quan này hội tụ lại khiến tôi quyết định sẽ không yêu cầu sinh viên phải mua giáo trình nữa mà thay vào đó tự biên soạn bộ tài liệu của riêng mình.

Khi bắt đầu công việc biên soạn tài liệu riêng, tôi đã làm một việc mà chính tôi cũng hơi sốc vì trước đây chưa từng làm — tôi tìm kiếm các tài liệu giáo dục mở mà những người khác đã tạo ra trước mình. Tôi đã sử dụng các tài liệu trực tuyến trong nhiều năm nhưng chúng thường đến từ những nơi như trang web của [Game Developers Conference](https://gdconf.com/) và các kênh YouTube như [Extra Credits](https://www.youtube.com/user/ExtraCreditz). Có rất nhiều tài liệu tuyệt vời về thiết kế game trên mạng. Nhưng tôi lại chưa từng tìm kiếm các tài liệu mang tính giáo dục thực thụ. Vì vậy, tôi cảm thấy vô cùng may mắn và biết ơn khi tìm thấy thử nghiệm trực tuyến của Ian Schreiber trong việc giảng dạy thiết kế game. Khoá học của anh ấy tập trung vào việc phát triển một board game thực tế giống hệt như khoá học của tôi. Anh ấy thậm chí còn đặt ra một số ràng buộc giống tôi — ví dụ, cả hai chúng tôi đều quy định không được làm game đố vui (trivia game) cho dự án game, và vì những lý do tương tự nhau. Tôi đưa vào khoá học của mình hầu hết các nội dung với trọng tâm tương tự như anh ấy. Tôi sắp xếp trình tự hơi khác một chút và dùng một vài ví dụ khác đi, nhưng tài liệu của Ian khớp với cách tôi giảng dạy khoá học của mình một cách đáng kinh ngạc.

Điểm khác biệt lớn nhất giữa khoá học trực tuyến của Ian và giáo trình này là khoá học của anh ấy đứng độc lập, còn giáo trình này thì không. Tôi muốn tạo ra một cuốn sách giáo khoa để hỗ trợ lớp học trực tiếp của mình trong khi tài liệu của anh ấy được thiết kế để trở thành một khoá học trực tuyến hoàn chỉnh. Dẫu vậy, tôi sẽ chia sẻ miễn phí các tài liệu mà tôi sử dụng trong khoá học khi tôi hoàn thiện chúng. Như tôi đã nói, việc chuyển từ 3 lên 4 tín chỉ đòi hỏi phải cơ cấu lại khoá học đôi chút nên tôi sẽ cập nhật phần giới thiệu này với đường dẫn tới toàn bộ khoá học của mình khi nó sẵn sàng. Trong lúc chờ đợi, tôi rất hài lòng với giáo trình này và mong chờ được sử dụng nó cùng các sinh viên của mình.

Xin đừng ngần ngại gửi phản hồi cho tôi nếu bạn có bất kỳ góp ý nào.

Cathie

# Phần I. Tư duy sáng tạo {.unnumbered .part}

# Tư duy Sáng tạo trong Chương trình Giáo dục Đại cương của PSU

Khoá học mà tôi biên soạn cuốn sách này dành cho là CMDI1105, *Creating Games*, thuộc chương trình Giáo dục Đại cương của Đại học Bang Plymouth (PSU). Nó đáp ứng yêu cầu mọi sinh viên tại PSU phải học ít nhất một khoá học khám phá về tư duy sáng tạo. Dưới đây là phần mô tả về Định hướng Tư duy Sáng tạo (CTDI) trong chương trình Giáo dục Đại cương.

> Con người cần phải sáng tạo để phát triển mạnh mẽ trong thế giới phức tạp và không ngừng biến đổi của chúng ta. Con người cần hiểu các quy trình sáng tạo dẫn đến việc hình thành ý tưởng và tham gia vào những cách diễn giải mới đối với các ý tưởng hiện có. Các khoá học Tư duy Sáng tạo khuyến khích sinh viên nhận ra cái đẹp dưới nhiều biểu hiện đa dạng và nhận thức được các yếu tố hình thức của sự biểu đạt sáng tạo. Những khoá học này cũng khuyến khích sinh viên nhìn nhận bản thân là những thực thể sáng tạo, trân trọng sự sáng tạo ở người khác và coi sáng tạo là một thành tố thiết yếu trong mọi lĩnh vực nỗ lực của con người. Trong các khoá học này, sinh viên phát triển và đề cao sự kiên trì cũng như khả năng chấp nhận sự mơ hồ. Sinh viên được thử thách để cảm thụ các hình thức thẩm mỹ, sử dụng trí tưởng tượng, đồng thời phát triển các kỹ năng và thái độ giúp sự sáng tạo đơm hoa kết trái: tính độc lập và không rập khuôn, khả năng tổ chức và tái tổ chức thông tin, cùng sự tự tin để suy nghĩ theo những lối đi mới. Các khoá học Tư duy Sáng tạo nhấn mạnh vào các kỹ năng tư duy phản biện, đọc, viết, nghe và nói, cũng như làm việc với công nghệ thông tin.

CMDI1105 mang đến cho sinh viên cơ hội thấu hiểu tư duy sáng tạo và các quy trình sáng tạo bằng cách đưa họ vào việc kiến tạo board game và card game. Chúng ta tìm hiểu về các yếu tố hình thức của game và nhận diện cách mỗi yếu tố vận hành bên trong hệ thống game. Chúng ta học về quy trình thiết kế game — một quy trình sáng tạo mang tính chu kỳ, trong đó chúng ta động não tìm ý tưởng, chọn một ý tưởng (hoặc nhiều hơn nếu định kết hợp chúng), phát triển một bản mẫu, playtest bản mẫu đó, chiêm nghiệm về các phản hồi từ buổi playtest, và sau đó lại động não tìm ý tưởng về cách đáp lại những phản hồi đó, bắt đầu lại toàn bộ quy trình từ đầu. Thông qua quy trình sáng tạo này, chúng ta sẽ đối mặt với những thử thách buộc phải vượt qua bằng những cách thức sáng tạo. Và sau cùng, tôi hy vọng chúng ta có thể tạo ra những game mà chính mình thấy vui và tự hào.

# Nuôi dưỡng sự sáng tạo

Sáng tạo có thể mang lại cảm giác rất khó định nghĩa. Nó có vẻ hiếm hoi và bí ẩn, và ngay cả khi chính chúng ta trải nghiệm nó, ta cũng thường không thể giải thích điều đó đã xảy ra như thế nào. Chính vì thế, ta dễ bị cám dỗ mà cho rằng sáng tạo là thứ cứ nhìn thấy là biết, và bạn chỉ có thể là bẩm sinh đã có hoặc không bao giờ có. Nhưng trong vài thập kỷ qua, sáng tạo đã trở thành đối tượng của nhiều nghiên cứu khoa học bền bỉ. [Nick Skillicorn](https://www.improvides.com/) đã tóm tắt một phần của các nghiên cứu này trong một [bài viết](https://www.ideatovalue.com/crea/nickskillicorn/2021/05/what-is-creativity-the-definition-history-and-science-of-creativity/) về sự sáng tạo trên trang web *Idea to Value.* Anh viết: “Vì vậy vào năm 2012, tạp chí [Creativity Research Journal](https://www.tandfonline.com/doi/full/10.1080/10400419.2012.650092?casa_token=07ko3R0diqkAAAAA:B1N-lny8VZDRv0QMo8FptzkWBkjEKdWuHCZetnZb-vJ6nIthGjlNyw4-AO2St-khrW6Qbz7eGT4V) do [Tiến sĩ Mark Runco](https://www.ideatovalue.com/innovationandcreativitysummit/day-3-dr-mark-runco-latest-research-telling-us-creativity/) chủ biên đã thiết lập các thông số cho một định nghĩa chuẩn về sự sáng tạo. Họ xác định rằng sự sáng tạo trong mọi trường hợp, bất kể đối tượng được đánh giá là gì, đều cần hội tụ hai tiêu chí: **tính độc đáo** và **tính hiệu quả**.”

Điều này có nghĩa là gì? Nếu một ý tưởng hoặc tác phẩm có tính độc đáo, nó khác biệt với những gì đã có trước đó. Nó mới mẻ theo một cách nào đó. Nó không nhất thiết phải thay đổi thế giới nhưng cần mang lại điều gì đó mới mẻ cho bối cảnh mà ý tưởng hoặc tác phẩm đó được sử dụng. Và nếu ý tưởng hoặc tác phẩm có tính hiệu quả, nó hữu ích hoặc có giá trị đối với người tiếp nhận theo một cách nào đó. Ý tưởng hoặc tác phẩm đó có thể mang lại những góc nhìn sâu sắc mới, khơi gợi cảm xúc, hoặc gia tăng cảm giác vui sướng hay tiến bộ ở người tiếp nhận. Tác phẩm hoặc ý tưởng đòi hỏi phải có cả hai yếu tố này, tính độc đáo và tính hiệu quả, thì mới được coi là sáng tạo.

Những thập kỷ nghiên cứu gần đây cũng giúp xoá bỏ một số lầm tưởng về sự sáng tạo. Chẳng hạn, sáng tạo không chỉ là thứ bạn sinh ra đã có hoặc không có. Ai cũng có tiềm năng sáng tạo và như [Skillcorn](https://www.improvides.com/) đã [viết](https://www.ideatovalue.com/crea/nickskillicorn/2021/05/what-is-creativity-the-definition-history-and-science-of-creativity/), “bất kể hiện tại bạn cảm thấy mình sáng tạo đến đâu, bạn thực sự có thể cải thiện khả năng sáng tạo của mình nếu biết rèn luyện tư duy.”

Vậy làm thế nào để chúng ta tự nuôi dưỡng sự sáng tạo trong chính mình? Trong cuốn *[Big Book of Creativity Games](http://www.ideashub.eu/wp-content/uploads/2019/02/The_Big_Book_of_Creativity_Games_Ulrich.pdf)*, Tiến sĩ Robert Epstein giải thích rằng lý thuyết và nghiên cứu về tính sinh tạo (generativity) chứng minh rằng các ý tưởng mới đến từ sự kết hợp của các ý tưởng cũ, và hành vi sáng tạo ở các cá nhân là “có trật tự và có thể dự đoán được” (tr. 5). Nghiên cứu về tính sinh tạo chỉ ra rằng có bốn kỹ năng và khuynh hướng cốt lõi mà những người sáng tạo đã phát triển. Tin vui là bất kỳ ai cũng có thể rèn luyện những kỹ năng và khuynh hướng này.

- Những người sáng tạo đã học cách **nắm bắt** và lưu giữ các ý tưởng mới của họ mà không đánh giá hay phán xét chúng ngay từ đầu. Họ nhận ra rằng ý tưởng rất chóng qua và việc viết chúng ra hoặc ghi âm lại giúp họ có thể tham khảo trong tương lai. Nghiên cứu cho thấy chỉ riêng kỹ năng này đã có thể thúc đẩy năng suất sáng tạo lên gấp mười lần (tr. 6).

- Những người sáng tạo **thử thách** bản thân đến mức thất bại ở một nhiệm vụ nào đó. Sự thất bại này sẽ khiến các ý tưởng và hành vi cũ cạnh tranh với nhau để cố gắng đạt được thành công. Và “khi các hành vi cạnh tranh với nhau, những hành vi mới sẽ ra đời.” Nói cách khác, thất bại thúc đẩy sự sáng tạo. Tuy nhiên, nghiên cứu về tính sinh tạo cũng chỉ ra rằng thất bại có thể cản trở sự sẵn sàng chấp nhận rủi ro của một người, từ đó bóp nghẹt sự sáng tạo. Vì vậy, cảm giác thất bại và thất vọng cần được kiểm soát một cách cẩn trọng (tr. 7).

- Những người sáng tạo **mở rộng** nền tảng kiến thức của mình để có một kho tàng hành vi, ý tưởng, tri thức... phong phú hơn nhằm khai thác. Ví dụ, nếu muốn sáng tạo game, bạn nên chơi nhiều thể loại game khác nhau. Nhưng bạn cũng nên đọc tiểu thuyết, xem phim, nghe tin tức, nghiên cứu kiến trúc và vân vân và vân vân. Tất cả những kiến thức này sẽ trở thành chất liệu cho game tiếp theo của bạn (tr. 7).

- Những người sáng tạo **bao quanh** mình bằng nguồn cảm hứng sáng tạo. Bằng cách quản lý môi trường vật chất và xã hội để kích thích các ý tưởng cạnh tranh lẫn nhau (xem mục 2 ở trên), những người sáng tạo đẩy nhanh và định hướng quy trình sáng tạo (tr. 7). Một số công ty đã thiết lập môi trường làm việc để khơi dậy sự sáng tạo ở nhân viên. Ví dụ, Google đã thiết kế trụ sở chính giống như một [công viên giải trí cho trẻ em](https://metro.co.uk/2018/03/16/took-tour-googles-magic-happens-dreamy-imagine-7337482/) thay vì một toà nhà văn phòng thông thường. Nhiều nghệ sĩ vây quanh mình bằng những nghệ sĩ khác để khơi nguồn sáng tạo. Chẳng hạn, [nhóm Bloomsbury](https://en.wikipedia.org/wiki/Bloomsbury_Group) ở Anh đã sản sinh ra một số lượng lớn các nhà văn, hoạ sĩ và nhà tư tưởng có tầm ảnh hưởng lớn, bao gồm Virginia Woolf, E.M. Forster, Vanessa Bell và John Maynard Keynes. Đặt bản thân vào một môi trường vật chất và xã hội giàu tính sáng tạo có thể khơi dậy khả năng sáng tạo của bạn.

Bước đầu tiên để khơi thông dòng chảy sáng tạo của bạn là bắt đầu mang theo một cuốn sổ tay (hoặc một mảnh giấy hay ứng dụng ghi chú trên điện thoại) bên mình đi khắp mọi nơi và viết ra những ý tưởng bạn có. Ngay cả khi một ý tưởng có vẻ không có giá trị hay không khả thi đối với bạn, cứ viết nó ra. Danh sách ý tưởng này sẽ là nguồn chất liệu cho sự sáng tạo của bạn trong lớp học này và xa hơn nữa.



# Phần II. Game là gì? {.unnumbered .part}

# Định nghĩa của Costikyan

Trong những năm gần đây, rất nhiều người đã cố gắng định nghĩa xem game là gì. Không định nghĩa nào trong số này là hoàn hảo nhưng mỗi định nghĩa đều có điểm mạnh và điểm yếu riêng. Một trong những nỗ lực định nghĩa đầu tiên đến từ Greg Costikyan vào năm 1994. Ông đã viết bài báo có tầm ảnh hưởng lớn “[I Have No Words and I Must Design](http://classes.dma.ucla.edu/Winter15/157/wp-content/ihavenowords.pdf)” cho *Interactive Fantasy #2*, một tạp chí của Anh về các game nhập vai. Tôi đã tóm tắt bài viết của Costikyan [trước đây](https://cathieleblanc.com/2010/06/02/the-post-in-which-i-get-philosophical/) bởi vì nó đại diện cho một nỗ lực ban đầu nhằm định nghĩa game và bởi vì nó tương đối dễ hiểu.

Costikyan nói rằng một hoạt động phải có sáu yếu tố để được coi là một game. Nếu thiếu bất kỳ yếu tố nào trong sáu yếu tố đó, nó là một thứ gì khác chứ không phải game, có lẽ là một hình thức chơi nào đó khác, nhưng không phải game. Sáu yếu tố của ông bao gồm: vật đại diện (tokens), mục tiêu, sự đối kháng (opposition), việc ra quyết định, thông tin và quản lý tài nguyên.

Một game phải có **vật đại diện trong game (game tokens)**. Ý ông là phải có thứ gì đó bên trong game đại diện cho người chơi và vị thế của người chơi trong game. Ví dụ, trong *Monopoly*, quân cờ của người chơi (mũ chóp cao, xe đua, con ngựa, v.v.) là một vật đại diện trong game vì nó đại diện cho người chơi. Nhưng các thẻ bài ghi nhiều bất động sản khác nhau mà người chơi sở hữu (Broadway, Marvin Garden, Illinois Ave, v.v.) cũng là vật đại diện trong game vì chúng cũng đại diện cho vị thế của người chơi trong game. Ngoài ra, tiền giả mà người chơi có thể hiện việc người chơi giàu hay nghèo và do đó cũng là vật đại diện trong game. Trong một số game, như bóng rổ, cơ thể của người chơi chính là một trong các vật đại diện trong game.

Một game phải có một **mục tiêu**, thứ gì đó mà người chơi phấn đấu đạt được. Ví dụ, trong *Monopoly*, mục tiêu là trở thành người chơi cuối cùng còn tiền hay nói cách khác là làm phá sản tất cả người chơi khác. Trong *War*, mục tiêu là thu thập toàn bộ lá bài trong bộ bài. Đây là yếu tố khiến một số hoạt động mà chúng ta thường coi là game lại không phải là game theo quan điểm của Costikyan. Chẳng hạn, *SimCity* và *The Sims* không phải là game theo Costikyan vì chúng không có mục tiêu do game đặt ra. Người chơi có thể tự tạo ra mục tiêu để phấn đấu nhưng bản thân game không áp đặt điều đó lên người chơi.

Một game phải có **sự đối kháng (opposition)**, thứ gì đó cản trở người chơi đạt được mục tiêu của họ. Trong một [phiên bản sau này của bài viết](http://www.costik.com/nowords2002.pdf), Costikyan đổi tên yếu tố này thành **sự đấu tranh (struggle)**. Nghĩa là, người chơi phải có một chướng ngại vật mà họ phải nỗ lực vượt qua để đạt được mục tiêu. Đây là một phát biểu đơn giản nhưng sâu sắc. Khi bước vào địa hạt của game, người chơi đồng ý cố gắng đạt được mục tiêu của game theo một cách thức có phần vòng vèo. Người tham gia trò *War* sẽ không chỉ chộp lấy tất cả các lá bài trong bộ bài mà thay vào đó sẽ tuân thủ luật chơi của game và cố gắng vượt qua những chướng ngại vật mà luật chơi đặt ra trên đường đi của họ. Sự đối kháng trong một game thường đến từ luật chơi của game cũng như bất kỳ đối thủ nào đang cố gắng đạt được cùng mục tiêu đó. Ví dụ, trong *Monopoly*, những người chơi đối thủ là một phần của sự đối kháng, một trong những chướng ngại vật cản đường người chơi đạt đến mục tiêu. Nhưng cạnh tranh chỉ là một cách để thêm sự đối kháng vào game. Luật chơi quy định người chơi chỉ có thể di chuyển quân cờ khi đổ xúc xắc vào lượt của mình cũng là một phần của sự đối kháng, giống như luật chơi quy định người chơi chỉ có thể mua một bất động sản mà họ dừng chân tới và chưa thuộc sở hữu của người chơi khác. Trên thực tế, tất cả luật chơi của game đều là một phần của sự đối kháng. Trò chơi bài *Solitaire* là một ví dụ điển hình về một game không có người chơi đối thủ, không có sự cạnh tranh, nhưng vẫn có sự đối kháng dưới hình thức các luật chơi buộc người chơi phải nỗ lực đấu tranh để đạt được mục tiêu.

Một game cũng phải có **việc ra quyết định**. Đây có lẽ là đặc điểm quan trọng nhất của một game. Người chơi phải được trao một loạt các lựa chọn, mỗi lựa chọn đều tác động đến cơ hội đạt được mục tiêu trước đối thủ của họ. Thực tế, Costikyan sẽ không coi trò chơi bài *War* là một game vì không có việc ra quyết định nào ở đây. Trong *War*, người chơi chỉ đơn giản là lật ngẫu nhiên một lá bài chưa biết từ bộ bài của mình và hy vọng điều tốt đẹp nhất. Việc ra quyết định cho phép người chơi kiểm soát vận mệnh của mình (ở một mức độ nào đó). Thông qua việc ra quyết định, người chơi thể hiện cá tính, một chiến lược để giành chiến thắng trong game.

Để đưa ra những quyết định tốt, người chơi phải được cung cấp một số **thông tin** làm cơ sở cho những quyết định đó. Để hiểu khái niệm này, hãy nghĩ về trò *War* (một lần nữa, Costikyan sẽ không coi đây là một game). Người chơi trong game này không có bất kỳ cơ hội ra quyết định nào. Người chơi chỉ đơn giản là lật một lá bài và hy vọng điều may mắn. Nhiều sinh viên, khi được yêu cầu thêm yếu tố ra quyết định vào game này, đã đề xuất chia bộ bài của người chơi thành hai tụ và người chơi phải quyết định xem sẽ lật bài từ tụ nào. Nếu tất cả các lá bài đều úp xuống, không có quyết định thực sự nào được thêm vào game vì người chơi không được cung cấp thông tin gì về nội dung của mỗi tụ bài. Thông tin về việc lá bài nào nằm ở trên cùng của mỗi tụ có tồn tại nhưng nó bị ẩn khỏi người chơi. Thực chất, toàn bộ thông tin trong game đều bị giấu kín khỏi người chơi. Người chơi phải đưa ra một lựa chọn ngẫu nhiên về việc rút bài từ tụ nào. Lựa chọn ngẫu nhiên này không đại diện cho một *quyết định có ý nghĩa*. Người chơi chỉ đang đoán mò. Vì vậy, để có một quyết định có ý nghĩa, người chơi phải được cung cấp ít nhất MỘT SỐ thông tin. Trong *cờ vua*, người chơi được cung cấp *thông tin hoàn hảo*, nghĩa là không có thông tin nào bị giấu khỏi người chơi. Mặt khác, trong một game như *Texas Hold ‘Em*, người chơi được cung cấp *thông tin không hoàn hảo*. Nghĩa là, một số thông tin người chơi biết trong khi một số thông tin khác thì không. Điều này đôi khi còn được gọi là *thông tin hỗn hợp*.

Cuối cùng, người chơi phải được trao cơ hội **quản lý tài nguyên**. Tài nguyên là thứ người chơi sử dụng để đạt được mục tiêu của game. Ví dụ, trong *Monopoly*, một trong những tài nguyên của người chơi là ô đất mà họ đi vào. Nếu ô đất đó chưa được mua, người chơi có thể sử dụng thông tin họ có về việc ai đang sở hữu gì, giá của từng bất động sản, liệu họ có tạo được thế độc quyền khi mua bất động sản đó hay không, v.v., để quyết định xem có nên mua bất động sản này hay không. Mối quan hệ giữa việc ra quyết định, thông tin và quản lý tài nguyên là một mối quan hệ mật thiết, khó có thể tách rời.

Chương này được chuyển thể từ bài đăng blog ngày 2 tháng 6 năm 2010 của tôi “[The Post in Which I Get Philosophical](https://cathieleblanc.com/2010/06/02/the-post-in-which-i-get-philosophical/).”

# Làm thế nào để cải thiện một game

Hãy nhớ lại rằng Greg Costikyan đã nêu rõ sáu yếu tố mà một hoạt động phải có nếu muốn được coi là một game. Trong bài viết của mình, “[I Have No Words and I Must Design](http://classes.dma.ucla.edu/Winter15/157/wp-content/ihavenowords.pdf),” ông cũng trình bày rõ một số điều chúng ta có thể cân nhắc thêm vào game nếu muốn thu hút người chơi một cách trọn vẹn hơn.

***Sự đa dạng của các tình huống chạm trán (Variety of Encounter)***

Khi chơi game, chúng ta thường lặp đi lặp lại một số hành động nhất định. Hành động mà người chơi lặp lại thường xuyên nhất được gọi là **cơ chế cốt lõi (core mechanic)** (sẽ được thảo luận kỹ hơn ở một chương sau). Ví dụ, cơ chế cốt lõi trong *Monopoly* là chúng ta đổ xúc xắc và di chuyển quân cờ của mình bấy nhiêu ô trên bàn cờ. Một số khả năng hành động khác nhau sẽ nảy sinh khi chúng ta dừng chân ở một ô cụ thể. Nếu bất động sản mà ô đó đại diện chưa thuộc sở hữu của ai, chúng ta có một quyết định cần đưa ra: ta có nên mua bất động sản đó không? Nếu bất động sản đã có chủ, chúng ta phải trả tiền thuê cho chủ sở hữu. Nếu ô đó không phải là bất động sản, chúng ta phải làm theo hướng dẫn trên ô—ví dụ như bốc một thẻ Khí vận (Community Chest) hoặc đi thẳng vào tù. Costikyan gọi đây là **sự đa dạng của các tình huống chạm trán (variety of encounter)**.

Nếu sự đa dạng của các tình huống chạm trán không đủ lớn, game sẽ nhanh chóng trở nên nhàm chán. Hãy nghĩ về trò *Tic Tac Toe* chẳng hạn. Trẻ nhỏ thường rất thích trò này cho đến khi chúng đột nhiên chán ngấy. Đó là bởi vì thực tế có rất ít sự đa dạng của các tình huống chạm trán, và một khi trẻ em học được các quy luật để chơi game một cách tối ưu sao cho ván đấu luôn kết thúc với tỷ số hoà, chúng sẽ thấy chán và không muốn chơi nữa. Chúng ta có thể dễ bị cám dỗ khi cho rằng nguyên nhân là do cơ chế cốt lõi chỉ là một hành động đơn giản—đánh dấu ký hiệu của bạn vào một ô. Nhưng việc có sự đa dạng tốt về các tình huống chạm trán không phải lúc nào cũng đồng nghĩa với việc cơ chế cốt lõi phải nhiều hơn một hành động đơn giản. *Tic Tac Toe* trở nên nhàm chán bởi vì một khi người chơi đánh dấu ký hiệu của họ vào một ô, chỉ có một số lượng hạn chế các khả năng cho những gì xảy ra tiếp theo. Chỉ có một số lượng cấu hình khá nhỏ trên bàn cờ 3×3 và sau khi chơi game được một thời gian, bạn đã nhìn thấy tất cả những cấu hình đó vô số lần rồi.

Hãy đối chiếu điều này với *cờ vua*, trò chơi cũng chỉ có một hành động đơn giản làm cơ chế cốt lõi—di chuyển một trong các quân cờ của bạn đến một vị trí mới trên bàn cờ. Giống như *Tic Tac Toe*, *cờ vua* là một game có thông tin hoàn hảo, nghĩa là không có thông tin nào về game bị ẩn khỏi người chơi. Giống như *Tic Tac Toe*, không có yếu tố ngẫu nhiên nào trong *cờ vua*. Tuy nhiên, *cờ vua* là một game mất cả đời để tinh thông và cung cấp nguồn tư liệu vô tận cho việc phân tích. Không ai từng nói điều tương tự về *Tic Tac Toe*. Đó là bởi vì sự đa dạng của các tình huống chạm trán trong *cờ vua* cao hơn nhiều so với *Tic Tac Toe*. Sự đa dạng về luật chơi di chuyển khi mỗi quân *cờ vua* đi theo một cách khác nhau, bàn cờ lớn hơn nhiều, và mục tiêu bắt giữ quân Vua tạo ra sự đa dạng về tình huống chạm trán cao hơn hẳn trong *cờ vua* so với *Tic Tac Toe*. Những yếu tố này có nghĩa là số lượng cấu hình khả dĩ của game sau khi một người chơi thực hiện lượt đi của mình là cực kỳ lớn, và do đó phải mất cả đời chơi để có thể chạm trán hết mọi khả năng. Như Costikyan nói, “[N]gười chơi thích chạm trán với những điều bất ngờ.” Đây chính là bản chất của sự đa dạng của các tình huống chạm trán.

Khi suy nghĩ về sự đa dạng của các tình huống chạm trán trong một game, Costikyan bảo chúng ta hãy đặt những câu hỏi như: Người chơi chạm trán với những gì trong game này? Có đủ thứ để họ khám phá và phát hiện không? Điều gì tạo nên sự đa dạng? Làm thế nào chúng ta có thể gia tăng sự đa dạng của các tình huống chạm trán?

***Ngoại giao (Diplomacy)***

Không phải mọi thứ trong game đều cần phải hoàn toàn có lợi cho người chơi này trong khi hoàn toàn bất lợi cho người chơi khác. Costikyan lập luận rằng “Bất cứ khi nào có nhiều người chơi tham gia, các game sẽ trở nên hấp dẫn hơn nếu chúng cho phép và khuyến khích **ngoại giao**.” Ngoại giao là ý tưởng rằng người chơi có thể kết hợp nỗ lực của họ trong một số hành động cùng có lợi. Điều này có thể liên quan đến một cuộc trao đổi có lợi cho cả hai bên hoặc cùng hợp sức chống lại một đối thủ chung. Quyết định có nên tham gia vào một liên minh tạm thời hay không vốn dĩ đã rất lôi cuốn. Khi các liên minh hình thành rồi tan rã, game trở nên thú vị hơn.

Ví dụ, trong *Monopoly*, hai người chơi có thể trao đổi bất động sản để mỗi người đều tạo được một thế độc quyền. Thiệt hại do đối thủ giành được thế độc quyền gây ra được bù đắp bằng việc người chơi tự giành được thế độc quyền của riêng mình. Cả hai bên đều hưởng lợi từ cuộc trao đổi mặc dù cả hai bên cũng chịu thiệt hại nhất định. *Monopoly* cho phép kiểu giao dịch này nhưng luật chơi của game thực sự không khuyến khích nó. Game có thể sẽ hấp dẫn hơn nếu luật chơi được thay đổi để khuyến khích việc giao dịch và mặc cả.

Costikyan bảo chúng ta hãy đặt những câu hỏi như: Người chơi có thể giúp đỡ hoặc cản trở lẫn nhau như thế nào? Họ có động lực gì để làm như vậy? Họ có thể trao đổi những tài nguyên nào?

***Màu sắc (Color)***

Tại sao trò chơi bài *War* lại được gọi là *War* (Chiến tranh)? (Tạm thời bỏ qua thực tế là Costikyan sẽ không coi nó là một game vì nó không cung cấp cơ hội ra quyết định nào cho người chơi.) Mỗi vòng lật lá bài trên cùng của bộ bài là một trận chiến giữa hai lá bài với lá bài có thứ hạng cao hơn sẽ thắng trận. Khi hai lá bài có thứ hạng bằng nhau, mỗi người chơi phải mạo hiểm đặt cược thêm nhiều lá bài hơn nữa trong cái mà luật chơi gọi là một cuộc “chiến tranh”. Nhưng phép ẩn dụ chiến tranh trong game này không đi xa hơn thế. Điều gì sẽ xảy ra nếu chúng ta mở rộng phép ẩn dụ đó bằng cách sử dụng một bộ bài có hình vẽ các loại binh lính khác nhau, mỗi loại có một cấp bậc cụ thể? Một bộ bài như vậy, mặc dù về mặt chức năng tương đương với bộ bài thông thường, nhưng lại thêm **màu sắc** cho game.

Màu sắc là tập hợp những thứ trong game giúp người chơi đắm chìm vào chủ đề mà game đang nói tới. Màu sắc góp phần tạo nên bối cảnh hoặc cảm giác về không gian trong game. Những chi tiết này làm tăng sức hấp dẫn về mặt cảm xúc cho game. Ví dụ, *Monopoly* thực chất không nói về điều gì cụ thể cả. Nhưng việc gọi các ô trên bàn cờ là *bất động sản* và đặt cho mỗi ô một địa danh có thật mang lại cho người chơi cảm giác rằng game đang nói về việc mua bán bất động sản. Tiền giấy, nhà cửa và khách sạn bằng nhựa, việc thu tiền thuê nhà, v.v. làm tăng thêm cảm giác rằng game là về bất động sản. Tất cả những điều này là một phần màu sắc của game và giúp gắn kết người chơi về mặt cảm xúc.

Costikyan bảo chúng ta hãy đặt những câu hỏi sau về màu sắc: Game gợi lên tinh thần, bầu không khí và sự hoành tráng của bối cảnh như thế nào? Bạn có thể làm gì để khiến nó nhiều màu sắc hơn?

***Nhận diện vị thế (Position Identification)***

Bạn đã bao giờ là khán giả của một môn thể thao đồng đội và thốt lên “Chúng ta thắng rồi!” khi đội đó giành chiến thắng chưa? Nếu rồi, bạn đã hiểu điều mà Costikyan gọi là **nhận diện vị thế (position identification)**. Để củng cố một game, để gia tăng tác động cảm xúc của nó, hãy khuyến khích người chơi đồng nhất bản thân với “phe” của họ trong game.

Một cách để khuyến khích người chơi đồng nhất với phe của mình là cho phép họ điều khiển một vật đại diện duy nhất trong game. Ví dụ, một số người chơi gắn bó khá sâu sắc với quân cờ cụ thể mà họ sử dụng trong *Monopoly*. Nhưng điều đó có thể khó khăn hơn khi người chơi điều khiển nhiều vật đại diện. Ví dụ, trong *cờ vua*, rất ít người chơi cảm thấy buồn bã khi họ mất một quân tốt. Nhưng trong *cờ vua*, mỗi bên có một màu riêng cho các quân cờ của mình để giúp họ nhận diện rõ ràng phe của họ. Ngoài ra, *cờ vua* không đẩy phép ẩn dụ của các quân cờ lên mức độ chi tiết làm suy yếu sự tập trung của người chơi vào mục tiêu tổng thể. Chẳng hạn, dù một quân cờ được gọi là quân mã (kỵ sĩ), người chơi không phải lo lắng về việc liệu quân mã đó có được cho ăn đủ no hay không. Thay vào đó, góc nhìn của người chơi trong game tập trung vào việc sử dụng các đặc tính riêng biệt của quân mã để bắt vua đối phương. Để làm cho game mạnh mẽ hơn, nhà thiết kế game nên suy nghĩ về cách giúp người chơi nhận diện rõ ràng góc nhìn của họ bên trong game.

Costikyan bảo chúng ta hãy đặt những câu hỏi sau: Bạn có thể làm gì để khiến người chơi quan tâm đến vị thế của mình? Có vật đại diện đơn lẻ nào trong game quan trọng hơn những vật khác đối với người chơi không, và có thể làm gì để củng cố sự đồng nhất với nó? Nếu không, sức hấp dẫn cảm xúc tổng thể của vị thế đó là gì, và có thể làm gì để tăng cường sức hấp dẫn đó? Người chơi “là” ai trong game? Góc nhìn của họ là gì?

***Những cách khác để củng cố một game***

Costikyan cũng nói về mô phỏng (simulation), nhập vai (role-playing) và giao tiếp xã hội (socializing) như những cách để cải thiện một game. Mô phỏng nghĩa là để game mô phỏng một số tình huống trong thế giới thực. Nhập vai là một cách cụ thể để gia tăng sự nhận diện vị thế của người chơi bằng cách để họ đóng một vai trò cụ thể. Giao tiếp xã hội là khuyến khích người chơi tương tác với nhau khi họ chơi game. Bạn có thể đọc thêm về những điều này trong [bài viết gốc](http://classes.dma.ucla.edu/Winter15/157/wp-content/ihavenowords.pdf) của Costikyan.

Chương này được viết riêng cho cuốn sách này.

# Chất lượng của việc ra quyết định

Như Costikyan đã chỉ ra trong *I Have No Words*, chúng ta thường dùng từ thời thượng “tính tương tác” (interactivity) khi mô tả game trong khi thực chất ý chúng ta muốn nói là “việc ra quyết định”. Về bản chất, các quyết định chính là những gì người chơi *làm* trong một game. Loại bỏ tất cả các quyết định và bạn sẽ có một bộ phim hoặc một hoạt động tuyến tính nào đó khác, chứ không phải một game. Có hai ngoại lệ quan trọng, những hoạt động hoàn toàn không có quyết định nào nhưng chúng ta vẫn dùng từ “game” để mô tả chúng: một số game trẻ em và một số trò cờ bạc. Đối với các trò cờ bạc, việc thiếu vắng quyết định là điều có thể chấp nhận được một cách hợp lý. “Niềm vui” của trò chơi đến từ cảm giác hồi hộp khi có khả năng thắng hoặc thua những khoản tiền lớn; loại bỏ khía cạnh đó đi và hầu hết các trò cờ bạc thiếu vắng quyết định sẽ đột ngột mất đi sức hút. Ở nhà khi chỉ chơi bằng phỉnh (chips), bạn sẽ chơi những game như *Blackjack* hay *Poker* vốn có những quyết định thực sự trong đó; bạn có lẽ sẽ không chơi *Craps* hay máy đánh bạc (slot machine) nếu không dính dáng đến tiền bạc.

Bạn có thể tự hỏi, điều gì ở các game trẻ em khiến chúng hoàn toàn không có quyết định nào mà vẫn được chấp nhận? Chúng ta sẽ bàn tới điều đó ngay sau đây.

Ngoại trừ hai ngoại lệ đó, hầu hết các game đều có một hình thức ra quyết định nào đó, và chính tại đây một game có thể được làm cho thú vị hơn hoặc kém thú vị đi. Sid Meier từng được trích dẫn là đã nói rằng một game hay là một chuỗi các quyết định thú vị (hoặc đại loại thế), và điều đó có phần đúng. Nhưng điều gì làm cho một quyết định trở nên “thú vị”? *Battleship* là một game có rất nhiều quyết định nhưng lại không đặc biệt thú vị đối với hầu hết người lớn; tại sao vậy? Điều gì làm cho các quyết định trong *Settlers of Catan* thú vị hơn *Monopoly*? Quan trọng nhất, làm thế nào bạn có thể tự thiết kế các game của riêng mình để có những quyết định thực sự lôi cuốn?

**Những điều không nên làm**

Trước khi mô tả các loại quyết định tốt, cần giải thích một số loại quyết định **không thú vị** thường gặp trong game. Lưu ý rằng thuật ngữ ở đây (hiển nhiên, vô nghĩa, mù quáng) là của riêng tôi, chứ không phải thuật ngữ “chính thức” của ngành công nghiệp game. Ít nhất là chưa phải.

- **Quyết định vô nghĩa (Meaningless decisions)** có lẽ là loại tệ nhất: có một lựa chọn cần đưa ra, nhưng nó không có tác động gì đến lối chơi. Nếu bạn có thể đánh một trong hai lá bài nhưng cả hai lá đều giống hệt nhau, thì đó thực sự chẳng phải là một lựa chọn. Những quyết định này đôi khi còn được gọi là *quyết định rỗng (hollow decisions)*.

- **Quyết định hiển nhiên (Obvious decisions)** ít nhất cũng có tác động đến game, nhưng rõ ràng chỉ có một câu trả lời đúng, vì vậy nó thực sự chẳng phải là một lựa chọn đáng kể. Hầu hết thời gian, số lượng xúc xắc cần đổ trong board game *RISK* rơi vào loại này; nếu bạn đang tấn công với 3 đạo quân trở lên, bạn có một “quyết định” là nên đổ 1, 2 hay 3 viên xúc xắc… nhưng tỷ lệ thắng của bạn cao hơn khi đổ cả 3 viên, vì vậy nó không hẳn là một quyết định ngoại trừ trong những trường hợp rất đặc biệt. Một ví dụ tinh tế hơn sẽ là một game như *Trivial Pursuit*. Mỗi lượt bạn được đưa cho một câu hỏi đố vui, và nếu biết câu trả lời đúng, có thể nói rằng bạn có một quyết định: nói ra câu trả lời đúng, hoặc không. Ngoại trừ việc chẳng bao giờ có lý do gì để *không* nói ra câu trả lời đúng nếu bạn biết nó. Niềm vui của game đến từ việc khoe kiến thức đố vui uyên bác của bạn, chứ không phải từ việc thực hiện bất kỳ nước đi chiến lược xuất sắc nào. Tôi nghĩ đây cũng là lý do tại sao các chương trình đố vui như *Jeopardy!* xem thì vui hơn là chơi.

- **Quyết định mù quáng (Blind decisions)** có tác động đến game, và câu trả lời không hề hiển nhiên, nhưng giờ đây lại nảy sinh một vấn đề khác: người chơi không có đủ kiến thức để đưa ra quyết định, vì vậy nó về cơ bản là ngẫu nhiên, một sự đoán mò hơn là một quyết định. Chơi *Oẳn tù tì (Rock-Paper-Scissors)* với một đối thủ hoàn toàn ngẫu nhiên rơi vào loại này; lựa chọn của bạn ảnh hưởng đến kết cục của game, nhưng bạn không có cách nào biết được nên chọn gì. Những quyết định này đôi khi còn được gọi là *quyết định thiếu thông tin (uninformed decisions)*.

Nhìn chung, những loại quyết định này không mấy vui vẻ. Chúng không đặc biệt thú vị. Cả ba đều đại diện cho sự lãng phí thời gian của người chơi. Quyết định vô nghĩa có thể được loại bỏ, quyết định hiển nhiên có thể được tự động hoá, và quyết định mù quáng có thể được ngẫu nhiên hoá mà hoàn toàn không ảnh hưởng gì đến kết cục của game.

Trong bối cảnh này, bỗng nhiên thật dễ hiểu tại sao có quá nhiều game lại không đặc biệt lôi cuốn.

**Điều gì tạo nên những quyết định tốt?**

Giờ chúng ta đã biết điều gì tạo nên những quyết định *yếu kém*, câu trả lời dễ nhất là “đừng làm thế!” Nhưng chúng ta có thể đi xa hơn một chút. Nhìn chung, những quyết định *thú vị* liên quan đến một dạng **đánh đổi (tradeoff)** nào đó. Nghĩa là, bạn từ bỏ một thứ để đổi lấy một thứ khác. Những điều này có thể mang nhiều hình thức khác nhau. Dưới đây là một vài ví dụ (một lần nữa tôi sử dụng thuật ngữ tự đặt của riêng mình ở đây):

- **Trao đổi tài nguyên (Resource trades)**. Bạn từ bỏ một thứ để đổi lấy một thứ khác, trong đó cả hai đều có giá trị. Thứ nào có giá trị *hơn*? Đây là một phán đoán về giá trị, và khả năng đánh giá hoặc dự đoán chính xác giá trị của người chơi chính là yếu tố định đoạt kết cục của game.

- **Rủi ro đối đầu phần thưởng (Risk versus reward)**. Một lựa chọn an toàn. Lựa chọn kia có phần thưởng tiềm năng lớn hơn, nhưng cũng có rủi ro thất bại cao hơn. Việc bạn chọn an toàn hay mạo hiểm phụ thuộc một phần vào việc bạn đang ở trong tình thế tuyệt vọng đến mức nào, và một phần vào phân tích của bạn xem nó an toàn hay nguy hiểm *đến đâu*. Kết cục được quyết định bởi lựa chọn của bạn, cộng thêm một chút may mắn… nhưng qua một số lượng lựa chọn đủ lớn, yếu tố may mắn có thể cân bằng lại và người chơi có kỹ năng tốt hơn nhìn chung sẽ giành chiến thắng. (Hệ quả: nếu bạn muốn có nhiều yếu tố may mắn hơn trong game của mình, hãy giảm tổng số lượng quyết định.)

- **Lựa chọn hành động (Choice of actions)**. Bạn có vài việc tiềm năng có thể làm, nhưng bạn không thể làm tất cả. Người chơi phải chọn những hành động mà họ cảm thấy quan trọng nhất tại thời điểm đó.

- **Ngắn hạn đối đầu dài hạn (Short term versus long term)**. Bạn có thể có một thứ ngay bây giờ, hoặc một thứ tốt hơn về sau. Người chơi phải cân bằng giữa nhu cầu trước mắt với các mục tiêu dài hạn.

- **Thông tin xã hội (Social information)**. Trong các game cho phép lừa gạt (bluffing), thoả thuận và đâm sau lưng, người chơi phải chọn giữa việc chơi trung thực hay không trung thực. Sự không trung thực có thể giúp bạn thu lợi nhiều hơn trong thoả thuận hiện tại, nhưng có thể khiến những người chơi khác ít muốn giao dịch với bạn hơn trong tương lai. Trong một game phù hợp (hoặc không phù hợp), việc đâm sau lưng đối thủ có thể dẫn đến những hậu quả rất tiêu cực ngoài đời thực.

- **Tình thế tiến thoái lưỡng nan (Dilemmas)**. Bạn phải từ bỏ một trong số nhiều thứ. Thứ nào là thứ bạn có thể chấp nhận mất nhất?

Hãy chú ý đến sợi chỉ đỏ xuyên suốt ở đây. Tất cả những quyết định này đều liên quan đến việc người chơi phán đoán giá trị của một thứ gì đó, nơi các giá trị luôn biến đổi, không phải lúc nào cũng chắc chắn, và không hề hiển nhiên.

Lần tới khi bạn chơi một game mà bạn thực sự thích, hãy nghĩ xem bạn đang đưa ra những loại quyết định nào. Nếu bạn có một game cụ thể nào đó mà bạn cực kỳ *không* thích, hãy nghĩ về những quyết định được đưa ra ở đó nữa. Bạn có thể khám phá ra điều gì đó về bản thân mình, xét về những kiểu quyết định mà bạn thích thực hiện.

**Quyết định cảm xúc (Emotional Decisions)**

Có một nhóm quyết định rất hữu ích để xem xét: những quyết định có tác động cảm xúc lên người chơi. Quyết định liệu có nên cứu đồng đội của bạn (trong khi tiêu tốn một số vật tư quý giá) hay bỏ mặc anh ta chết (có khả năng tự tước đi sự trợ giúp từ AI về sau) trong *Far Cry* là một quyết định về tài nguyên, nhưng nó cũng được thiết kế để trở thành một quyết định cảm xúc – và chắc chắn, một quyết định y hệt được đưa ra trên chiến trường ngoài đời thực sẽ không chỉ dừng lại ở việc phân tích các nguồn lực sẵn có và xác suất. Tương tự, đa số người chơi không chơi xuyên suốt một game có các lựa chọn đạo đức (như *Knights of the Old Republic* hay *Fable*) theo hướng thuần ác – không phải vì “ác” là một chiến lược kém tối ưu, mà bởi vì ngay cả trong một thế giới mô phỏng hư cấu, nhiều người không thể chịu nổi ý nghĩ tra tấn và giết hại những người ngoài cuộc vô tội.

Hoặc hãy xem xét một quyết định phổ biến được đưa ra khi bắt đầu nhiều board game: bạn chọn màu gì? Màu sắc thường chỉ là cách để nhận diện duy nhất các quân cờ của người chơi trên bàn cờ, và không ảnh hưởng gì đến lối chơi. Tuy nhiên, nhiều người có một màu yêu thích mà họ luôn chọn chơi, và có thể trở nên khá gắn bó về mặt cảm xúc với màu “của họ”. Có thể khá giải trí khi hai người chơi vốn “luôn” chọn màu Xanh lá lần đầu chơi cùng nhau và bắt đầu tranh cãi xem ai sẽ được làm màu Xanh lá. Nếu màu sắc của người chơi không ảnh hưởng đến lối chơi, thì đó là một quyết định vô nghĩa. Do đó, lẽ ra nó *phải* không thú vị, thế nhưng một số người chơi lại nghịch lý thay thấy nó khá có ý nghĩa. Lý do là vì họ có sự đầu tư cảm xúc vào kết cục đó. Nói như vậy không có nghĩa là bạn có thể che đậy một game dở bằng cách thêm thắt cảm xúc một cách giả tạo; mà đúng hơn, với tư cách là một nhà thiết kế game, hãy nhận thức được những quyết định nào mà người chơi của bạn dường như phản ứng lại ở cấp độ cảm xúc.

Chương này được chuyển thể từ [Level 7](https://gamedesignconcepts.wordpress.com/2009/07/20/level-7-decision-making-and-flow-theory/) trong khoá học *Game Design Concepts* của Ian Schreiber.

# Các yếu tố hình thức của game

Định nghĩa về game của Costikyan là một trong những nỗ lực đầu tiên nhằm định nghĩa một cách hình thức những viên gạch xây dựng cơ bản nhất của một game. Nhưng có những khía cạnh của game mà định nghĩa của ông không nắm bắt được. Rất nhiều người khác đã trình bày ý tưởng của họ về những viên gạch xây dựng này. Không cách diễn đạt nào trong số này là hoàn hảo nhưng bằng cách xem xét tất cả chúng, chúng ta có thể thấy một số chủ đề nổi lên có thể soi sáng những loại yếu tố mà chúng ta cần tạo ra với tư cách là nhà thiết kế game nếu muốn làm ra game.

Chúng ta gọi những viên gạch xây dựng cơ bản này là “các yếu tố hình thức” (formal elements), không phải vì chúng có liên quan gì đến việc mặc vest thắt cà vạt, mà bởi vì chúng mang tính “hình thức” theo nghĩa toán học và khoa học: thứ gì đó có thể được định nghĩa một cách tường minh. Một số nhà thiết kế game gọi chúng là “nguyên tử” — theo nghĩa đây là những phần nhỏ nhất của một game có thể được cô lập và nghiên cứu riêng lẻ.

Những gì tiếp theo đây là một số thành phần của game, và một số điều các nhà thiết kế game có thể cân nhắc khi xem xét các yếu tố hình thức này. Bạn sẽ lưu ý rằng Costikyan đã đề cập đến một số yếu tố trong số này rồi. Nhưng danh sách các yếu tố hình thức chi tiết hơn này là thứ chúng ta sẽ sử dụng trong các phân tích của mình cho phần còn lại của lớp học này.

Chúng ta sẽ bắt đầu với những yếu tố mà Costikyan đã định nghĩa vốn xuất hiện trong rất nhiều danh sách các yếu tố hình thức của những người khác:

**Mục tiêu (Objectives / goals)**

Mục đích của game là gì? Người chơi đang cố gắng làm gì? Đây thường là một trong những điều đầu tiên bạn có thể tự hỏi khi thiết kế một game, nếu bạn đang bế tắc và không biết bắt đầu từ đâu. Một khi bạn đã biết mục tiêu, nhiều yếu tố hình thức khác dường như sẽ tự định hình cho bạn. Một số mục tiêu phổ biến (một lần nữa, đây không phải là danh sách đầy đủ):

- Bắt giữ/tiêu diệt (Capture/destroy). Loại bỏ tất cả quân cờ của đối thủ khỏi game. *Cờ vua* và *Stratego* là một số ví dụ nổi tiếng nơi bạn phải tiêu diệt lực lượng đối phương để giành chiến thắng.

- Kiểm soát lãnh thổ (Territorial control). Trọng tâm không nhất thiết là tiêu diệt đối thủ, mà là kiểm soát những khu vực nhất định trên bàn cờ. *RISK* và *Diplomacy* là các ví dụ.

- Thu thập (Collection). Trò chơi bài *Rummy* và các biến thể của nó liên quan đến việc thu thập các bộ bài để chiến thắng. *Bohnanza* liên quan đến việc thu thập các bộ đậu. Nhiều video game đi cảnh (platformer) (như loạt game *Spyro*) bao gồm các màn chơi nơi bạn phải thu thập một số lượng vật phẩm nhất định nằm rải rác khắp màn chơi.

- Giải đố (Solve). Board game *Clue* (hoặc *Cluedo*, tuỳ thuộc vào nơi bạn sống) là một ví dụ về game có mục tiêu là giải một câu đố. Những ví dụ ít được biết đến hơn (nhưng thú vị hơn) là *Castle of Magic* và *Sleuth*.

- Rượt đuổi/đua/trốn thoát (Chase/race/escape). Nhìn chung, bất cứ thứ gì mà bạn chạy hướng tới hoặc chạy trốn khỏi một thứ gì đó; trò chơi sân trường *Đuổi bắt (Tag)* và video game *Super Mario Bros.* là các ví dụ.

- Sắp xếp không gian (Spatial alignment). Một số game liên quan đến việc định vị các yếu tố làm mục tiêu, bao gồm các game phi kỹ thuật số *Tic-Tac-Toe* và *Pente* cùng video game *Tetris*.

- Xây dựng (Build). Ngược lại với “tiêu diệt” — mục tiêu của bạn là phát triển nhân vật của mình hoặc xây dựng tài nguyên của bạn đến một mức độ nhất định. *The Sims* có các yếu tố mạnh mẽ của dạng này; board game *Settlers of Catan* cũng là một ví dụ.

- Phủ định một mục tiêu khác (Negation of another goal). Một số game kết thúc khi một người chơi thực hiện một hành động bị cấm bởi luật chơi, và người chơi đó thua cuộc. Ví dụ là các game khéo léo thể chất *Twister* và *Jenga*.

**Tài nguyên và quản lý tài nguyên (Resources and resource management)**

“Tài nguyên” là một phạm trù rộng, và chúng ta sử dụng nó trong văn bản này để chỉ mọi thứ nằm dưới sự kiểm soát của một người chơi đơn lẻ. Rõ ràng điều này bao gồm các tài nguyên tường minh (gỗ và lúa mì trong *Settlers of Catan*, máu, mana và tiền tệ trong *World of Warcraft*), nhưng điều này cũng có thể bao gồm những thứ khác dưới sự kiểm soát của người chơi:

- Lãnh thổ trong *RISK*

- Số câu hỏi còn lại trong *Twenty Questions*

- Các vật phẩm có thể nhặt được trong video game (vũ khí, vật phẩm tăng sức mạnh)

- Thời gian (thời gian trong game, hoặc thời gian thực, hoặc cả hai)

- Thông tin đã biết (như những nghi phạm mà bạn đã loại trừ trong *Clue*)

Người chơi kiểm soát những loại tài nguyên nào? Những tài nguyên này được thao tác như thế nào trong quá trình chơi? Đây là điều mà nhà thiết kế game phải định nghĩa một cách tường minh.

**Việc ra quyết định (Decision-making)**

Việc ra quyết định cho phép người chơi kiểm soát vận mệnh của mình (ở một mức độ nào đó). Thông qua việc ra quyết định, người chơi thể hiện cá tính, một chiến lược để giành chiến thắng trong game. Bởi vì việc ra quyết định là một yếu tố then chốt của bất kỳ game nào, tôi đã viết một chương hoàn toàn riêng biệt về nó. (Xem chương trước của tài nguyên giáo dục mở OER này.)

**Thông tin (Information)**

Có bao nhiêu phần của trạng thái game hiển thị cho mỗi người chơi? Việc thay đổi lượng thông tin cung cấp cho người chơi có tác động mạnh mẽ đến game, ngay cả khi tất cả các yếu tố hình thức khác đều giống nhau. Một số ví dụ về cấu trúc thông tin trong game:

- Một số ít game cung cấp thông tin toàn phần, nơi tất cả người chơi đều nhìn thấy toàn bộ trạng thái game mọi lúc. *Cờ vua* và *cờ vây* là những ví dụ board game kinh điển. Những game này được gọi là có *thông tin hoàn hảo*.

- Game có thể bao gồm một số thông tin mang tính riêng tư đối với từng cá nhân. Hãy nghĩ đến *Poker* và các game bài khác nơi mỗi người chơi có một tụ bài trên tay mà chỉ mình họ có thể thấy.

- Một người chơi có thể có thông tin đặc quyền của riêng họ, trong khi những người chơi khác thì không. Điều này phổ biến trong các cấu trúc người chơi một-chống-nhiều, như *Scotland Yard*.

- Bản thân game có thể chứa thông tin bị giấu khỏi tất cả người chơi. Các game như *Clue* và *Sleuth* thực sự có điều kiện chiến thắng là một người chơi khám phá ra thông tin ẩn giấu này.

- Những cấu trúc này có thể được kết hợp. Nhiều game máy tính “chiến thuật thời gian thực” sử dụng cái gọi là “sương mù chiến tranh” (fog of war), nơi một số khu vực nhất định trên bản đồ bị che khuất đối với bất kỳ người chơi nào không có đơn vị quân trong tầm nhìn. Do đó, một số thông tin bị ẩn khỏi tất cả người chơi. Ngoài ra, người chơi không thể nhìn thấy màn hình của nhau, vì vậy mỗi người chơi không biết thông tin nào đang có sẵn và không có sẵn đối với đối thủ của họ.

Bây giờ hãy nói về một số yếu tố hình thức không xuất hiện trong định nghĩa về game của Costikyan.

**Người chơi (Players)**

Game hỗ trợ bao nhiêu người chơi? Liệu đó phải là một con số chính xác (chỉ 4 người chơi), hay một con số biến thiên (2 đến 5 người chơi)? Người chơi có thể tham gia hoặc rời đi giữa chừng khi đang chơi không? Điều này ảnh hưởng đến cuộc chơi như thế nào?

Mối quan hệ giữa những người chơi là gì: có các đội, hay là các cá nhân? Các đội có thể không đều nhau không? Dưới đây là một số ví dụ về cấu trúc người chơi; đây hoàn toàn không phải là danh sách đầy đủ:

- Độc diễn / Chơi đơn (Solitaire - 1 người chơi đấu với hệ thống game). Các ví dụ bao gồm trò chơi bài *Klondike* (đôi khi chỉ được gọi là “Solitaire”) và video game *Minesweeper*.

- Đối kháng trực diện (Head-to-head - 1 người chơi đấu với 1 người chơi). *Cờ vua* và *cờ vây* là những ví dụ kinh điển.

- “PvE” (nhiều người chơi đấu với hệ thống game). Điều này phổ biến trong các game MMO như *World of Warcraft*. Một số board game hợp tác thuần tuý cũng tồn tại, chẳng hạn như *Knizia’s Lord of the Rings*, *Arkham Horror*, và *Pandemic*.

- Một-chống-nhiều (One-against-many - 1 người chơi đấu với nhiều người chơi). Board game *Scotland Yard* là một ví dụ tuyệt vời về điều này; nó đặt một người chơi đơn lẻ trong vai Mr. X đối đầu với một đội thám tử.

- Hỗn chiến tự do (Free-for-all - 1 người chơi đấu với 1 người chơi đấu với 1 người chơi đấu với …). Có lẽ là cấu trúc người chơi phổ biến nhất cho các game nhiều người chơi, điều này có thể được tìm thấy ở khắp mọi nơi, từ board game như *Monopoly* đến chế độ chơi “multiplayer deathmatch” trong hầu hết các video game bắn súng góc nhìn thứ nhất.

- Các cá nhân riêng lẻ đấu với hệ thống (1 người chơi đấu với một loạt người chơi khác). Trò chơi sòng bạc *Blackjack* là một ví dụ, nơi “Nhà cái” đóng vai một người chơi đơn lẻ đấu với vài người chơi khác, nhưng những người chơi khác đó không ảnh hưởng nhiều đến nhau và không thực sự giúp đỡ, cản trở hay đấu lại lẫn nhau.

- Thi đấu đồng đội (Team competition - nhiều người chơi đấu với nhiều người chơi [đấu với nhiều người chơi…]). Đây cũng là một cấu trúc phổ biến, xuất hiện trong hầu hết các môn thể thao đồng đội, các game bài như *Bridge* và *Spades*, các game trực tuyến theo đội như chế độ “Cướp cờ” (Capture the Flag) từ các game bắn súng góc nhìn thứ nhất, và vô số game khác.

- Kẻ săn mồi - Con mồi (Predator-Prey). Người chơi tạo thành một vòng tròn (thực hoặc ảo). Mục tiêu của mọi người là tấn công người chơi bên trái mình, và tự vệ trước người chơi bên phải mình. Trò chơi đại học *Assassination* và game thẻ bài giao đấu *Vampire: the Eternal Struggle* đều sử dụng cấu trúc này.

- Ngôi sao năm cánh (Five-pointed Star). Lần đầu tiên tôi thấy cấu trúc này là trong một biến thể *Magic: the Gathering* dành cho năm người chơi. Mục tiêu là loại bỏ cả hai người chơi *không* ngồi ngay cạnh bạn ở hai bên.

**Tương tác người chơi (Player Interaction)**

Đây là một khía cạnh thường bị bỏ qua nhưng cực kỳ quan trọng của game cần được xem xét. Người chơi tương tác với nhau như thế nào? Họ có thể ảnh hưởng lẫn nhau ra sao? Dưới đây là một số ví dụ về tương tác người chơi

- Xung đột trực tiếp (“Tôi tấn công bạn”)

- Đàm phán (“Nếu bạn hỗ trợ tôi tiến vào Biển Đen, tôi sẽ giúp bạn vào Cairo ở lượt sau”)

- Giao dịch (“Tôi sẽ đưa bạn một gỗ để đổi lấy lúa mì của bạn”)

- Chia sẻ thông tin (“Tôi đã xem ô đó ở lượt trước và tôi nói cho bạn biết, nếu bạn bước vào đó một cái bẫy sẽ kích hoạt”)

**Luật chơi (cơ chế)**

Có ba loại luật chơi: *thiết lập (setup)* (những việc bạn làm một lần vào đầu game), *tiến trình chơi (progression of play)* (những gì diễn ra trong suốt game), và *phân giải (resolution)* (những điều kiện nào khiến game kết thúc, và kết cục được xác định như thế nào dựa trên trạng thái game).

Một số luật chơi mang tính tự động: chúng được kích hoạt tại một thời điểm nhất định trong game mà không cần lựa chọn hay tương tác của người chơi (“Rút một lá bài vào đầu lượt của bạn” hoặc “Đồng hồ đếm ngược điểm thưởng giảm 100 điểm mỗi giây”). Các luật chơi khác định nghĩa những lựa chọn hoặc hành động mà người chơi có thể thực hiện trong game, và tác động của những hành động đó lên trạng thái game.

Hãy đào sâu hơn. Cuốn *Rules of Play* của Salen & Zimmerman phân loại ba kiểu luật chơi, mà họ gọi là luật vận hành (operational), luật cấu thành (constituative) và luật ngầm định (implied) (đây không phải là các thuật ngữ chuẩn trong ngành, vì vậy khái niệm quan trọng hơn thuật ngữ trong trường hợp này). Để minh hoạ, hãy xem xét luật chơi của *Tic-Tac-Toe*:

- Người chơi: 2

- Thiết lập: Vẽ một lưới 3×3. Chọn một người chơi đi trước với ký hiệu X. Đối thủ của họ được chỉ định là O.

- Tiến trình chơi: Đến lượt bạn, đánh dấu một ô trống bằng ký hiệu của bạn. Lượt chơi sau đó chuyển sang đối thủ.

- Phân giải: Nếu bạn có 3 ký hiệu của mình nằm trên một hàng (ngang, dọc hoặc chéo), bạn thắng. Nếu bàn cờ đã kín ô và không có người chiến thắng, ván đấu hoà.

Đây là những gì *Rules of Play* gọi là luật “vận hành”. Hãy nghĩ một chút: đây có phải là những luật chơi duy nhất của game không?

Thoạt nhìn, có vẻ là vậy. Nhưng nếu tôi đang thua và đơn giản là từ chối thực hiện lượt đi tiếp theo thì sao? Luật chơi không đưa ra giới hạn thời gian một cách tường minh, vì vậy tôi có thể “câu giờ” vô thời hạn để tránh thua mà vẫn hoạt động trong khuôn khổ “luật chơi” như cách chúng thường được phát biểu. Tuy nhiên, trong thực tế chơi, một giới hạn thời gian hợp lý được ngầm hiểu. Đây không phải là một phần của luật chơi hình thức (vận hành) của game, nhưng nó vẫn là một phần của cái mà *Rules of Play* gọi là luật “ngầm định”. Điểm mấu chốt ở đây là có một dạng khế ước xã hội bất thành văn nào đó mà người chơi xác lập khi chơi một game, và những điều này được ngầm hiểu ngay cả khi không được nêu ra.

Ngay cả bên trong các luật chơi hình thức cũng có hai tầng lớp. Bàn cờ 3×3 và các ký hiệu “X” và “O” mang tính đặc thù cho cái mà Costikyan gọi là *màu sắc* của game này, nhưng bạn có thể tước bỏ chúng đi. Bằng cách định khung lại các ô vuông thành các con số từ 1 đến 9 và biến sự sắp xếp không gian thành một thuộc tính toán học, bạn có thể tạo ra trò *Three-to-Fifteen*. Trong khi *Tic-Tac-Toe* và *Three-to-Fifteen* có cách triển khai và diện mạo khác nhau, các luật chơi trừu tượng bên dưới lại giống hệt nhau. Chúng ta thường không suy nghĩ theo những thuật ngữ trừu tượng này khi nghĩ về “luật chơi” nhưng chúng vẫn ở đó, bên dưới bề mặt. *Rules of Play* gọi đây là luật “cấu thành”.

Việc phân biệt giữa ba loại luật chơi này có hữu ích không? Tôi nghĩ việc nhận thức được chúng là rất quan trọng vì hai lý do:

- Sự phân biệt giữa luật “vận hành” và luật “cấu thành” giúp chúng ta hiểu tại sao một game lại vui trong mối tương quan với các game khác. Trò chơi máy thùng kinh điển *Gauntlet* có lối chơi cực kỳ giống với game bắn súng góc nhìn thứ nhất *DOOM*; sự khác biệt lớn nhất là vị trí của góc quay camera. Đối với những bạn chơi board game hiện đại, một phát biểu tương tự là *Puerto Rico* cực kỳ giống với *Race for the Galaxy*. Sự tương đồng có thể không rõ ràng ngay lập tức vì các game trông quá khác nhau trên bề mặt, trừ khi bạn suy nghĩ theo khía cạnh trạng thái game và luật chơi.

- Nhiều game bắn súng góc nhìn thứ nhất có một luật chơi mà khi một người chơi bị hạ gục, họ sẽ xuất hiện lại (“respawn”) tại một vị trí cụ thể đã biết trước. Một người chơi khác có thể đứng gần vị trí đó và hạ gục bất kỳ ai vừa hồi sinh trước khi họ kịp có cơ hội phản ứng. Điều này được gọi là “canh điểm hồi sinh” (spawn-camping) và có thể gây khá ức chế cho người phải hứng chịu nó. Liệu canh điểm hồi sinh có phải là một phần của game không (vì nó được luật chơi cho phép)? Đó là chiến lược giỏi, hay là gian lận? Điều này tuỳ thuộc vào người bạn hỏi, vì nó là một phần của luật “ngầm định” của game. Khi hai người chơi vận hành theo các luật ngầm định khác nhau, cuối cùng bạn sẽ thấy một người chơi buộc tội người kia gian lận (hoặc chỉ là “chơi bẩn”) trong khi người chơi kia sẽ phòng thủ và nói rằng họ đang chơi đúng luật, và chẳng có lý do gì để họ tự làm khó mình khi họ đang chơi để giành chiến thắng. Bài học ở đây là điều quan trọng đối với nhà thiết kế game là phải định nghĩa càng nhiều luật chơi này càng tốt, để tránh các cuộc tranh cãi về luật trong khi chơi.

**Trạng thái game (Game State)**

Một số thứ “giống như tài nguyên” không thuộc sở hữu của một người chơi đơn lẻ nào, nhưng vẫn là một phần của game: các bất động sản chưa có chủ trong *Monopoly*, các lá bài chung trong *Texas Hold ‘Em*. Tất cả mọi thứ trong game gộp lại, bao gồm tài nguyên hiện tại của người chơi và mọi thứ khác tạo nên một bức ảnh chụp nhanh của game tại một thời điểm duy nhất được gọi là *trạng thái game*.

Trong board game, việc định nghĩa tường minh trạng thái game không phải lúc nào cũng cần thiết, nhưng đôi khi rất hữu ích để suy ngẫm. Xét cho cùng, một cách để nghĩ về luật chơi là chúng chính là phương tiện giúp biến đổi game từ trạng thái game này sang trạng thái game khác.

Trong video game, ai đó bắt buộc phải định nghĩa trạng thái game, bởi vì nó bao gồm toàn bộ dữ liệu mà máy tính phải theo dõi. Thông thường nhiệm vụ này rơi vào tay một lập trình viên, nhưng nếu nhà thiết kế game có thể định nghĩa tường minh toàn bộ trạng thái game, điều đó có thể hỗ trợ rất nhiều cho sự thấu hiểu về game của đội ngũ lập trình.

**Trình tự lượt chơi (Sequencing)**

Người chơi thực hiện hành động của họ theo thứ tự nào? Cuộc chơi trôi chảy từ hành động này sang hành động khác ra sao? Các game có thể vận hành khác nhau tuỳ thuộc vào cấu trúc lượt được sử dụng:

- Một số game thuần tuý theo lượt (turn-based): tại bất kỳ thời điểm nào cũng chỉ là “lượt” của một người chơi duy nhất mà trên đó họ có thể thực hiện hành động. Khi họ hoàn tất, sẽ đến lượt của người khác. Hầu hết các board game kinh điển và game chiến thuật theo lượt hoạt động theo cách này.

- Các game khác cũng theo lượt, nhưng với lối chơi đồng thời (mọi người thực hiện lượt của mình cùng một lúc, thường bằng cách viết ra hành động của họ hoặc đánh úp một thẻ hành động xuống rồi lật ngửa đồng thời). Board game *Diplomacy* hoạt động như thế này. Cũng có một biến thể *cờ vua* thú vị nơi người chơi viết ra nước đi của mình đồng thời rồi mới phân giải (hai quân cờ cùng tiến vào một ô trong cùng một lượt sẽ bị bắt cả hai), điều này làm tăng thêm sự căng thẳng cho game.

- Vẫn có những game khác diễn ra theo thời gian thực (real-time), nơi các hành động được thực hiện nhanh nhất có thể tuỳ khả năng của người chơi. Hầu hết các video game thiên về hành động đều rơi vào nhóm này, nhưng ngay cả một số game phi kỹ thuật số (chẳng hạn như các trò chơi bài *Spit* hoặc *Speed*) cũng hoạt động theo cách này.

- Còn có các biến thể bổ sung khác. Đối với một game theo lượt, người chơi thực hiện lượt của họ theo thứ tự nào? Thực hiện lượt theo chiều kim đồng hồ là phổ biến. Thực hiện lượt theo chiều kim đồng hồ rồi bỏ qua người chơi đầu tiên (để giảm lợi thế đi trước) là một sự điều chỉnh được tìm thấy trong nhiều board game hiện đại. Tôi cũng từng thấy những game mà thứ tự lượt được ngẫu nhiên hoá cho mỗi vòng chơi, hoặc nơi người chơi trả bằng các tài nguyên khác trong game để đổi lấy đặc quyền đi trước (hoặc đi sau cùng), hoặc nơi thứ tự lượt được quyết định bởi thứ hạng của người chơi (người chơi đang dẫn đầu sẽ đi trước hoặc đi sau cùng).

- Các game theo lượt có thể được điều chỉnh thêm bằng cách bổ sung một giới hạn thời gian tường minh, hoặc một hình thức áp lực thời gian nào đó khác.

**Chủ đề (hoặc tự sự, cốt truyện nền, hoặc bối cảnh)**

Những thuật ngữ này thực sự có ý nghĩa riêng biệt đối với những người viết truyện chuyên nghiệp, nhưng đối với mục đích của chúng ta, chúng được dùng thay thế cho nhau để chỉ những phần của game hoàn toàn không ảnh hưởng trực tiếp đến lối chơi.

Nếu nó không quan trọng xét về mặt lối chơi, tại sao lại phải bận tâm đến điều này làm gì? Có hai lý do chính. Thứ nhất, bối cảnh cung cấp cái mà Costikyan gọi là “màu sắc” trong game, thứ giúp người chơi kết nối về mặt cảm xúc với game. Hầu hết mọi người thấy khó có thể thực sự quan tâm đến những quân tốt trên bàn cờ vua theo cách họ quan tâm đến nhân vật *Dungeons & Dragons* của mình. Và mặc dù điều này không nhất thiết làm cho một game “hay hơn” game khác, nó giúp người chơi dễ dàng đầu tư cảm xúc vào game hơn.

Lý do thứ hai là một chủ đề được lựa chọn khéo léo có thể giúp game dễ học và dễ chơi hơn, bởi vì các luật chơi trở nên hợp lý. Các luật di chuyển quân cờ trong *cờ vua* không có mối liên hệ nào với chủ đề và do đó phải được người học chơi ghi nhớ máy móc. Ngược lại, các vai trò trong board game *Puerto Rico* có một số mối liên hệ với chức năng của chúng trong game: thợ xây cho phép bạn xây dựng các công trình, thị trưởng tuyển mộ thêm thực dân mới, thuyền trưởng chuyển hàng hoá về Cựu Thế Giới, v.v. Rất dễ để nhớ hầu hết các hành động làm gì trong game, bởi vì chúng có mối liên hệ nhất định với chủ đề của game.

Chương này được chuyển thể từ [Level 3](https://gamedesignconcepts.wordpress.com/2009/07/06/level-3-formal-elements-of-games/) trong khoá học *Game Design Concepts* của Ian Schreiber.

# Điểm yếu của các định nghĩa

Định nghĩa nào trong số các định nghĩa trước đó là đúng?

Không định nghĩa nào hoàn hảo cả. Nếu bạn cố gắng tự đưa ra định nghĩa của riêng mình, nó cũng có khả năng sẽ không hoàn hảo. Dưới đây là một vài trường hợp ngoại lệ phổ biến thường gây ra rắc rối cho các định nghĩa:

- **Câu đố (Puzzles)**, chẳng hạn như ô chữ, Sudoku, khối Rubik, hoặc câu đố logic. Đây có phải là game không? Điều đó tuỳ thuộc vào định nghĩa. Salen & Zimmerman nói rằng chúng là một *tập hợp con* của game nơi có một tập hợp các câu trả lời đúng. Costikyan nói rằng chúng không phải là game, mặc dù chúng có thể được chứa đựng bên trong một game.

- **Game nhập vai (Role-playing games)**, chẳng hạn như *Dungeons & Dragons*. Chúng có ngay từ “game” trong tên gọi, thế nhưng chúng thường không được coi là game (ví dụ, bởi vì chúng thường không có kết cục cuối cùng hay sự phân giải, không có thắng hay thua).

- **Sách tự chọn lối đi (Choose-your-own-adventure books)**. Những cuốn sách này nhìn chung không được coi là game; bạn nói rằng bạn đang “đọc” một cuốn sách, chứ không phải đang “chơi” nó. Ấy vậy mà, nó lại khớp với hầu hết các tiêu chí của phần lớn các định nghĩa về game. Để mọi thứ còn gây bối rối hơn nữa, nếu bạn lấy một trong những cuốn sách này, thêm vào một “tờ nhân vật” (character sheet) xé rời có vài chỉ số bằng số, đưa thêm các “kiểm tra kỹ năng” (skill checks) ở một số trang nơi bạn đổ xúc xắc đối chiếu với một chỉ số, và gọi nó là một “mô-đun phiêu lưu” (adventure module) thay vì một “cuốn sách tự chọn lối đi”, thì lúc này chúng ta lại gọi nó là một game!

- **Câu chuyện (Stories)**. Game có phải là câu chuyện không? Một mặt, hầu hết các câu chuyện đều tuyến tính, trong khi game có xu hướng năng động hơn. Mặt khác, hầu hết các game đều có một dạng câu chuyện hoặc tự sự nào đó bên trong; chúng ta thậm chí còn có những nhà viết truyện chuyên nghiệp làm việc trong các dự án video game trị giá hàng triệu đô-la. Và thậm chí xa hơn thế nữa, một người chơi có thể kể một câu chuyện về trải nghiệm chơi game *của chính họ* (“để tôi kể cho bạn nghe về ván cờ vua tối qua tôi chơi, tuyệt vời lắm”). Hiện tại, hãy ghi nhớ rằng các khái niệm **câu chuyện** và **game** có liên quan đến nhau theo nhiều cách, và chúng ta sẽ khám phá điều này kỹ lưỡng hơn ở phần sau của khoá học.

Chương này được chuyển thể từ [Level 1](https://gamedesignconcepts.wordpress.com/2009/06/29/level-1-overview-what-is-a-game/) trong khoá học *Game Design Concepts* của Ian Schreiber.



# Phần III. Phân tích game cho người thiết kế game {.unnumbered .part}

# Phân tích phê bình về game

Phân tích phê bình là gì, và tại sao chúng ta lại quan tâm đến nó?

Phân tích phê bình không chỉ đơn thuần là một bài đánh giá game. Chúng ta không quan tâm đến việc game được mấy trên năm sao, hay chấm điểm từ 0 đến 10, hay liệu game có “vui” hay không (dù từ *đó* có nghĩa là gì đi nữa), hay giúp người tiêu dùng quyết định có nên mua game đó hay không.

Phân tích phê bình cũng không chỉ có nghĩa là liệt kê những điểm sai sót của game. Từ “phê bình” (critical) trong ngữ cảnh này không mang nghĩa “vạch lá tìm sâu” mà là một cái nhìn thấu đáo và không thiên kiến về game.

Phân tích phê bình rất hữu ích khi thảo luận hoặc so sánh các game với nhau. Bạn có thể nói “Tôi thích game bài *Bang!* vì nó vui” nhưng câu nói đó chẳng giúp ích gì cho chúng ta, với tư cách là những nhà thiết kế, trong việc học hỏi *tại sao* nó lại vui. Chúng ta phải xem xét các bộ phận cấu thành của game và cách chúng tương tác với nhau để hiểu từng bộ phận liên hệ thế nào với trải nghiệm người chơi. Càng phân tích nhiều game mình chơi, chúng ta càng hiểu rõ điều gì làm nên một game *hay*.

Phân tích phê bình cũng hữu ích khi xem xét chính những sản phẩm đang trong quá trình thực hiện của chúng ta. Với một game mà bạn đang phát triển, làm sao bạn biết nên thêm hay bớt thứ gì để làm cho nó tốt hơn?

Có nhiều cách để phân tích phê bình một game, nhưng dưới đây là quy trình ba bước mà chúng ta có thể bắt đầu:

- Mô tả các yếu tố hình thức của game. Đừng vội diễn giải ở bước này, chỉ cần nêu rõ những gì đang hiện hữu. Hãy xem danh sách câu hỏi bên dưới để hình dung cách mô tả các yếu tố hình thức.

- Mô tả kết quả của các yếu tố hình thức khi được đưa vào vận hành. Các yếu tố khác nhau tương tác như thế nào? Quá trình chơi game diễn ra ra sao? Nó có hiệu quả không?

- Cố gắng hiểu tại sao nhà thiết kế lại chọn những yếu tố đó mà không phải những yếu tố khác. Tại sao lại là cấu trúc người chơi cụ thể này, và tại sao lại là bộ tài nguyên đó? Điều gì sẽ xảy ra nếu nhà thiết kế lựa chọn khác đi?

Một số câu hỏi cụ thể để tự vấn khi bạn mô tả các yếu tố hình thức của một game:

- Mô tả game bằng cách trả lời các câu hỏi sau: Tên của game là gì? Đối tượng người chơi của game là ai? (Tức là game được thiết kế cho ai? Thường là một độ tuổi nhất định.) Cần những vật liệu gì để chơi game?

- Mục tiêu tổng thể của game là gì? Nghĩa là người chơi đang cố gắng đạt được điều gì?

- Người chơi có những tài nguyên nào nằm trong tầm kiểm soát của họ? Hãy liệt kê đầy đủ các tài nguyên này.

- Người chơi có những cơ hội ra quyết định nào? Hãy liệt kê đầy đủ các quyết định này. Những quyết định nào cho phép người chơi quản lý tài nguyên của họ? Khi trả lời câu hỏi này, hãy quay lại danh sách tài nguyên của bạn và giải thích quyết định đó liên quan như thế nào đến việc *quản lý* một tài nguyên cụ thể.

- Người chơi có thể sử dụng loại thông tin nào để đưa ra quyết định trong game? Với mỗi mẩu thông tin bạn liệt kê, ai có quyền tiếp cận nó? Thông tin đó được công khai cho tất cả người chơi, chỉ dành cho một nhóm người chơi nhất định hay bị ẩn khỏi tất cả người chơi? Quyết định nào sử dụng mẩu thông tin nào?

- Có bao nhiêu người có thể chơi game này? Mối quan hệ giữa những người chơi đó là gì?

- Người chơi tương tác với nhau như thế nào? Họ có thể ảnh hưởng đến màn thể hiện của nhau trong game bằng cách nào?

- Luật thiết lập (setup rules) của game là gì? Luật tiến triển (progression rules) là gì? Luật phân định kết quả (resolution rules) là gì?

- Có phần nào của trạng thái game mà người chơi biết và có khả năng tận dụng để tạo lợi thế hoặc gây bất lợi cho mình không?

- Trình tự hành động trong game là gì? Game có chơi theo lượt không? Người chơi thực hiện hành động theo thứ tự nào? Cuộc chơi trôi chảy từ hành động này sang hành động khác ra sao?

Khi đọc qua các chương khác trong tài nguyên giáo dục mở (OER) này, bạn sẽ học thêm nhiều cách tiếp cận để tư duy về game. Việc tự đặt câu hỏi dựa trên các khung phân tích đa dạng này sẽ giúp bạn hiểu rõ hơn mình có thể thay đổi điều gì ở game của mình để làm cho nó tốt hơn.

Chương này được chuyển thể từ [Level 3](https://gamedesignconcepts.wordpress.com/2009/07/06/level-3-formal-elements-of-games/) trong khoá học *Game Design Concepts* của Ian Schreiber, với nội dung gốc được bổ sung bởi Cathie LeBlanc

# Game dưới góc độ hệ thống

Sau khi đọc chương về các yếu tố hình thức, bạn cần lưu ý hai điều.

Thứ nhất, nếu bạn thay đổi dù chỉ một yếu tố hình thức, nó có thể tạo ra một game *rất* khác. Mỗi yếu tố hình thức của một game đều đóng góp sâu sắc vào trải nghiệm người chơi. Khi thiết kế game, hãy cân nhắc kỹ từng yếu tố này và đảm bảo mỗi yếu tố đều là một lựa chọn có chủ đích.

Thứ hai, lưu ý rằng các yếu tố này có mối liên hệ qua lại với nhau, và việc thay đổi một yếu tố có thể ảnh hưởng đến các yếu tố khác. Luật chơi chi phối những thay đổi trong Trạng thái game. Thông tin đôi khi có thể trở thành một Tài nguyên. Trình tự hành động có thể dẫn đến các kiểu Tương tác người chơi khác nhau. Việc thay đổi số lượng Người chơi có thể ảnh hưởng đến loại Mục tiêu có thể thiết lập. Và cứ thế.

Chính vì bản chất liên kết qua lại của các bộ phận này, bạn có thể hình dung bất kỳ game nào như một **hệ thống**. (Một định nghĩa trong từ điển của từ “hệ thống” là: sự kết hợp của các sự vật hoặc bộ phận tạo thành một chỉnh thể phức tạp.)

Thực tế, một game đơn lẻ có thể chứa nhiều hệ thống. *World of Warcraft* có hệ thống chiến đấu, hệ thống nhiệm vụ, hệ thống bang hội, hệ thống trò chuyện, v.v…

Một đặc tính khác của hệ thống là rất khó để hiểu đầy đủ hoặc dự đoán chúng chỉ bằng cách định nghĩa; bạn sẽ có được sự thấu hiểu sâu sắc hơn nhiều khi quan sát hệ thống đó vận hành. Hãy xem xét hệ thống vật lý của chuyển động ném xiên. Có một phương trình toán học để định nghĩa quỹ đạo của một quả bóng được ném đi, và bạn thậm chí có thể dự đoán hành vi của nó… nhưng toàn bộ vấn đề sẽ trở nên dễ hiểu hơn rất nhiều nếu bạn tận mắt thấy ai đó thực sự ném một quả bóng.

Game cũng giống như vậy. Bạn có thể đọc luật chơi và định nghĩa tất cả các yếu tố hình thức của một game, nhưng để thực sự hiểu một game, bạn cần phải chơi nó, thường là nhiều hơn một lần. Bạn cần thấy các mảnh ghép khác nhau của hệ thống game tương tác với nhau như thế nào trong các trạng thái game khác nhau. Chỉ khi đó bạn mới có thể hiểu hệ thống game có thể được cải thiện ra sao.

Chương này được chuyển thể từ [Level 3](https://gamedesignconcepts.wordpress.com/2009/07/06/level-3-formal-elements-of-games/) trong khoá học *Game Design Concepts* của Ian Schreiber.

# Cơ chế, Động lực và Thẩm mỹ

Trong chương này, chúng ta sẽ xem xét điều gì làm nên một luật chơi *tốt* trái ngược với một luật chơi *tệ*. Chúng ta cũng sẽ xem xét các *loại* luật chơi khác nhau tạo nên bảng màu của một nhà thiết kế game và những gì chúng ta có thể tìm kiếm khi phân tích game. Cuối cùng, chúng ta sẽ xem xét mối quan hệ giữa luật chơi và trải nghiệm người chơi.

Một trong số ít bài báo học thuật đạt được độ phủ sóng rộng rãi trong ngành công nghiệp game là *[MDA Framework](http://www.cs.northwestern.edu/~hunicke/MDA.pdf)* của LeBlanc (không có họ hàng gì với tôi!), Hunicke và Zabek. Có lẽ một phần là nhờ các tác giả đều là những nhà thiết kế game giàu kinh nghiệm. Có hai phần trong bài báo này khiến nó thực sự có tầm ảnh hưởng. Phần đầu tiên là khái niệm hoá Cơ chế/Động lực/Thẩm mỹ (MDA), mang đến một cách tư duy về mối quan hệ giữa luật chơi với trải nghiệm người chơi, cũng như mối quan hệ giữa người chơi và nhà thiết kế. Phần thứ hai là “8 loại niềm vui” mà chúng ta sẽ thảo luận ở một chương sau.

LeBlanc *và cộng sự* định nghĩa một game dựa trên Cơ chế (Mechanics), Động lực (Dynamics) và Thẩm mỹ (Aesthetics):

- Cơ chế là từ đồng nghĩa với “luật chơi” của game. Đây là những ràng buộc mà game vận hành bên trong đó. Game được thiết lập như thế nào? Người chơi có thể thực hiện những hành động gì, và những hành động đó tác động ra sao đến trạng thái game? Khi nào game kết thúc, và kết cục được phân định như thế nào? Những điều này được định nghĩa bởi cơ chế.

- Động lực (dynamics) mô tả *quá trình chơi* của game khi luật chơi được đưa vào vận hành. Những chiến thuật nào nảy sinh từ luật chơi? Người chơi tương tác với nhau như thế nào?

- Thẩm mỹ (theo nghĩa của MDA) không ám chỉ các yếu tố hình ảnh của game, mà là *trải nghiệm người chơi* đối với game: tác động mà động lực (dynamics) mang lại cho chính người chơi. Game có “vui” không? Việc chơi có gây ức chế, nhàm chán hay thú vị không? Quá trình chơi có lôi cuốn về mặt cảm xúc hay trí tuệ không?

Trước khi bài báo *MDA Framework* được viết ra, các thuật ngữ “cơ chế” và “động lực (dynamics)” đã được các nhà thiết kế sử dụng phổ biến. Thuật ngữ “thẩm mỹ” theo nghĩa này thì chưa, nhưng đã được sử dụng nhiều hơn trong những năm gần đây.

**Quy trình thiết kế**

Sau khi đã nắm rõ các định nghĩa, tại sao điều này lại quan trọng? Đây là một trong những điểm mấu chốt của bài báo MDA. Nhà thiết kế game chỉ tạo ra Cơ chế một cách trực tiếp. Động lực (dynamics) nảy sinh từ Cơ chế, và Thẩm mỹ phát sinh từ Động lực (dynamics). Nhà thiết kế game có thể *muốn* thiết kế trải nghiệm người chơi, hoặc ít nhất đó có thể là mục tiêu tối hậu mà nhà thiết kế hướng tới… nhưng với tư cách là nhà thiết kế, chúng ta bị giới hạn ở việc xây dựng luật chơi cho game và hy vọng rằng trải nghiệm mong muốn sẽ nảy sinh từ các luật chơi của mình.

Đây là lý do tại sao thiết kế game đôi khi được gọi là một **bài toán thiết kế bậc hai** (second-order design problem): bởi vì chúng ta không định nghĩa giải pháp, mà chúng ta định nghĩa thứ tạo ra một thứ khác, và thứ khác đó mới tạo ra giải pháp. **Đây là lý do tại sao thiết kế game lại khó**. Hoặc ít nhất, đó là một lý do. Thiết kế không chỉ là việc nảy ra một “Ý tưởng vĩ đại” cho một game; mà là việc đưa ra một bộ luật chơi để hiện thực hoá ý tưởng đó, trong khi hai phần ba sản phẩm cuối cùng (Động lực (dynamics) và Thẩm mỹ) lại không nằm dưới sự kiểm soát trực tiếp của chúng ta.

**Quy trình chơi**

Các nhà thiết kế bắt đầu với Cơ chế và đi theo chúng khi chúng phát triển hướng ra ngoài thành Thẩm mỹ. Bạn có thể hình dung một game như một quả cầu, với Cơ chế ở phần lõi, Động lực (dynamics) bao quanh nó, và Thẩm mỹ ở lớp bề mặt, mỗi lớp phát triển từ lớp nằm bên trong nó. Một điều mà các tác giả của MDA chỉ ra là đây *không phải* cách game được trải nghiệm dưới góc nhìn của người chơi.

Người chơi nhìn thấy bề mặt trước tiên – chính là Thẩm mỹ. Họ có thể *nhận thức* được Cơ chế và Động lực (dynamics), nhưng thứ thực sự tạo ấn tượng tức thì và dễ hiểu nhất chính là Thẩm mỹ. Đây là lý do tại sao, ngay cả khi hoàn toàn không có kiến thức hay đào tạo về thiết kế game, *bất kỳ ai* cũng có thể chơi một game và cho bạn biết họ có đang có khoảng thời gian vui vẻ hay không. Họ có thể không diễn đạt được *tại sao* họ thấy vui hoặc *điều gì* làm cho game “hay” hay “dở”… nhưng bất kỳ ai cũng có thể nói ngay cho bạn biết một game khiến họ cảm thấy thế nào.

Nếu người chơi dành đủ thời gian cho một game, họ có thể học cách cảm nhận Động lực (dynamics) của game và lúc này trải nghiệm của họ phát sinh từ đó. Họ có thể nhận ra mình thích hay không thích một game vì những kiểu tương tác cụ thể mà họ đang có với game và/hoặc với những người chơi khác. Và nếu người chơi dành nhiều thời gian hơn nữa cho game đó, cuối cùng họ có thể nắm bắt đủ vững về Cơ chế để thấy được Động lực (dynamics) đang nảy sinh từ chúng như thế nào.

Nếu một game là quả cầu được thiết kế từ trong ra ngoài, thì nó lại được *chơi* từ ngoài vào trong. Đây là một trong những điểm mấu chốt của MDA. Nhà thiết kế tạo ra Cơ chế và mọi thứ tuôn chảy hướng ra ngoài từ đó. Người chơi trải nghiệm Thẩm mỹ và sau đó trải nghiệm của họ chảy ngược vào trong. Là nhà thiết kế, chúng ta phải nhận thức được **cả hai** cách tương tác này với một game. Nếu không, chúng ta rất dễ tạo ra những game chỉ vui với nhà thiết kế chứ không vui với người chơi.

**Một ví dụ về MDA trong thực tế**

Trong một video game Bắn súng góc nhìn thứ nhất (FPS), một cơ chế phổ biến là việc người chơi có các “điểm hồi sinh” (spawn points) – những vị trí cố định trên bản đồ nơi họ xuất hiện trở lại sau khi bị hạ gục. Điểm hồi sinh là một **cơ chế**. Điều này dẫn đến **động lực (dynamics)** là một người chơi có thể ngồi rình ngay cạnh điểm hồi sinh và hạ gục bất kỳ ai ngay khi họ vừa xuất hiện trở lại. Và cuối cùng, **thẩm mỹ** nhận được có thể là sự ức chế trước viễn cảnh vừa quay lại cuộc chơi đã bị hạ gục ngay lập tức.

Giả sử bạn đang thiết kế một game FPS mới và nhận thấy thẩm mỹ ức chế này trong game của mình, và bạn muốn khắc phục điều này để game bớt gây ức chế hơn. Bạn không thể đơn giản thay đổi thẩm mỹ của game để “làm cho nó vui hơn” – đây có thể là mục tiêu của bạn, nhưng nó không phải thứ nằm trong tầm kiểm soát trực tiếp của bạn. Bạn thậm chí không thể thay đổi trực tiếp động lực (dynamics) canh điểm hồi sinh (spawn camping); bạn không thể bảo người chơi phải tương tác với game của bạn thế nào, ngoại trừ thông qua cơ chế. Vì vậy, thay vào đó, bạn phải thay đổi cơ chế của game – có thể bạn thử cho người chơi hồi sinh ở các vị trí ngẫu nhiên thay vì các khu vực cố định – và sau đó bạn hy vọng rằng thẩm mỹ mong muốn sẽ nảy sinh từ thay đổi cơ chế của mình.

Làm sao bạn biết thay đổi của mình có hiệu quả không? Playtest, tất nhiên rồi!

Làm sao bạn biết nên thực hiện thay đổi *nào*, nếu tác động của các thay đổi cơ chế khó đoán trước đến vậy? Chúng ta sẽ đi vào một số mẹo và thủ thuật cơ bản sau. Hiện tại, cách rõ ràng nhất là trực giác của nhà thiết kế. Bạn càng thực hành nhiều, càng thiết kế nhiều game, càng thay đổi luật chơi nhiều rồi playtest và quan sát tác động của những thay đổi đó, bạn sẽ càng giỏi hơn trong việc đưa ra những thay đổi đúng đắn khi phát hiện vấn đề… và đôi khi, thậm chí tạo ra đúng cơ chế ngay từ đầu. Có rất ít thứ thay thế được kinh nghiệm… và tình cờ thay, đó là lý do tại sao phần lớn khoá học này đòi hỏi bạn phải nhấc mông lên và bắt tay vào làm game :).

**Cơ chế, Động lực và Độ phức tạp**

Nhìn chung, việc bổ sung thêm cơ chế, hệ thống mới, đối tượng game mới và những cách thức mới để các đối tượng tương tác với nhau (hoặc để người chơi tương tác với game) sẽ dẫn đến độ phức tạp cao hơn trong động lực (dynamics) của game. Ví dụ, hãy so sánh *cờ vua* và *cờ đam* (Checkers). *Cờ vua* có sáu loại quân cờ (thay vì hai) và số lượng hành động mỗi quân cờ có thể thực hiện cũng nhiều hơn, nên cuối cùng nó có chiều sâu chiến thuật lớn hơn.

Độ phức tạp cao hơn là tốt hay xấu? Còn tuỳ. *Tetris* là một game rất đơn giản nhưng vẫn cực kỳ thành công. Một số game đơn giản đến mức không còn vui nữa khi vượt qua một độ tuổi nhất định, như *Tic-Tac-Toe*. Những game khác lại quá phức tạp so với mức cần thiết, và sẽ hay hơn nếu hệ thống của chúng được đơn giản hoá và tinh gọn lại một chút.

Có phải cơ chế phức tạp hơn thì *luôn* dẫn đến động lực (dynamics) phức tạp hơn không? Không – có những trường hợp cơ chế rất đơn giản lại tạo ra độ phức tạp cực cao (như trường hợp của *cờ vua*). Và có những trường hợp khác cơ chế cực kỳ rắc rối, nhưng động lực (dynamics) lại đơn giản (hãy tưởng tượng một phiên bản cải biên của game bài trẻ em *War* mà không chỉ dừng lại ở việc so sánh các con số, mà còn phải tra cứu trên các bảng “phân định giao tranh” phức tạp). Cách tốt nhất để đánh giá độ phức tạp, như bạn có thể đoán ra, là chơi thử game.

**Vòng phản hồi**

Một loại động lực (dynamics) thường thấy trong game và xứng đáng được đặc biệt chú ý được gọi là **vòng phản hồi**. Có hai loại: **vòng phản hồi dương** (positive feedback loops) và **vòng phản hồi âm** (negative feedback loops). Các thuật ngữ này được vay mượn từ các lĩnh vực khác như hệ thống điều khiển và sinh học, và chúng mang cùng một ý nghĩa trong game như ở những nơi khác.

Một vòng phản hồi dương có thể được hình dung như một mối quan hệ củng cố lẫn nhau. Một điều gì đó xảy ra khiến chính điều đó lại xảy ra lần nữa, rồi lại khiến nó xảy ra thêm lần nữa, mạnh hơn sau mỗi lần lặp – giống như một quả cầu tuyết ban đầu nhỏ xíu trên đỉnh đồi và càng lăn càng lớn hơn, nhanh hơn khi cuốn thêm nhiều tuyết.

Ví dụ, có một game bắn súng ít người biết trên hệ máy NES tên là *The Guardian Legend*. Sau khi phá đảo game, bạn sẽ mở khoá được một chế độ chơi phụ đặc biệt. Trong chế độ này, bạn được thưởng các vật phẩm tăng sức mạnh (power-ups) ở cuối mỗi màn chơi dựa trên điểm số của mình: điểm càng cao, bạn càng nhận được nhiều vật phẩm tăng sức mạnh cho màn tiếp theo. Đây là một vòng phản hồi dương: nếu bạn đạt điểm cao, nó cho bạn nhiều vật phẩm tăng sức mạnh hơn, giúp bạn dễ dàng đạt điểm cao hơn nữa ở màn sau, từ đó lại cho bạn nhiều vật phẩm tăng sức mạnh hơn nữa, và cứ thế tiếp diễn.

Lưu ý rằng trong trường hợp này, điều ngược lại cũng đúng. Giả sử bạn đạt điểm thấp. Khi đó bạn nhận được ít vật phẩm tăng sức mạnh hơn ở cuối màn đó, khiến bạn khó chơi tốt ở màn tiếp theo hơn, đồng nghĩa với việc bạn có thể sẽ đạt điểm thậm chí còn thấp hơn, và cứ thế cho đến khi bạn bị bỏ lại quá xa đến mức gần như không thể đi tiếp được nữa.

Điều thường gây nhầm lẫn cho mọi người là *cả hai* kịch bản này đều là *vòng phản hồi dương*. Điều này nghe có vẻ phản trực giác; ví dụ thứ hai trông rất “tiêu cực” (negative), vì người chơi đang chơi kém và nhận được ít phần thưởng hơn. Nó mang tính “dương” (positive) theo nghĩa là các tác động ngày càng tăng lên về mặt cường độ sau mỗi lần lặp.

Có ba đặc tính của vòng phản hồi dương mà các nhà thiết kế game cần lưu ý:

- Chúng có xu hướng làm mất ổn định game, khi một người chơi ngày càng vượt lên xa hơn (hoặc tụt lại phía sau xa hơn).

- Chúng khiến game kết thúc nhanh hơn.

- Chúng đặt trọng tâm vào giai đoạn đầu game, vì tác động của các quyết định đầu game sẽ được khuếch đại theo thời gian.

Các vòng phản hồi thường có hai bước (như trong ví dụ *The Guardian Legend* của tôi) nhưng chúng có thể có nhiều bước hơn. Ví dụ, một số game Chiến thuật thời gian thực (RTS) có vòng phản hồi dương gồm bốn bước: người chơi khám phá bản đồ, giúp họ tiếp cận nhiều tài nguyên hơn, giúp họ mua công nghệ tốt hơn, giúp họ xây dựng các đơn vị quân mạnh hơn, giúp họ khám phá hiệu quả hơn (lại giúp họ tiếp cận nhiều tài nguyên hơn… và chu kỳ lặp lại). Vì vậy, việc phát hiện một vòng phản hồi dương không phải lúc nào cũng dễ dàng.

Dưới đây là một số ví dụ khác về vòng phản hồi dương mà bạn có thể quen thuộc:

- Hầu hết các game “4X”, chẳng hạn như dòng game *Civilization* và *Master of Orion*, thường được xây dựng xoay quanh các vòng phản hồi dương. Khi bạn phát triển nền văn minh của mình, nó giúp bạn tạo ra tài nguyên nhanh hơn, từ đó giúp bạn phát triển nhanh hơn. Đến lúc bạn bắt đầu xung đột thực sự với đối thủ, một người chơi thường đã vượt lên quá xa đến mức cuộc đối đầu không còn mấy cân sức nữa, bởi vì vòng phản hồi dương cốt lõi vận hành game đồng nghĩa với việc người nào bứt phá sớm từ đầu sẽ bỏ xa đối thủ *hơn rất nhiều* ở giai đoạn cuối game.

- Các board game có cơ chế chính là xây dựng phát triển, chẳng hạn như *Settlers of Catan*. Trong những game này, người chơi dùng tài nguyên để nâng cấp khả năng sản xuất tài nguyên của mình, từ đó mang lại cho họ nhiều tài nguyên hơn.

- Môn thể thao vận động *Bóng bầu dục* (Rugby) có một vòng phản hồi dương nhỏ: khi một đội ghi điểm, họ lại được quyền giao bóng tiếp, điều này làm tăng nhẹ khả năng họ sẽ ghi điểm lần nữa. Lợi thế do đó được trao cho đội vừa giành được lợi thế. Điều này trái ngược với hầu hết các môn thể thao khác, vốn trao bóng cho đội đối phương sau một pha ghi điểm thành công.

Đúng như dự đoán, vòng phản hồi âm trái ngược với vòng phản hồi dương ở hầu hết mọi khía cạnh. Vòng phản hồi âm là một mối quan hệ cân bằng. Khi một điều gì đó xảy ra trong game (chẳng hạn như một người chơi giành được lợi thế trước những người khác), vòng phản hồi âm sẽ khiến điều tương tự khó xảy ra lần nữa hơn. Nếu một người chơi vươn lên dẫn đầu, vòng phản hồi âm sẽ giúp các đối thủ dễ đuổi kịp hơn (và khiến người chơi đang thắng khó nới rộng khoảng cách dẫn trước hơn).

Ví dụ, hãy xem xét một game đua xe kiểu “Kart” như *Mario Kart*. Trong các game đua xe, cuộc chơi sẽ thú vị hơn nếu người chơi ở giữa một nhóm xe hơn là khi họ bỏ xa phía trước hoặc tụt lại quá sâu phía sau một mình (suy cho cùng, sẽ có nhiều tương tác hơn nếu đối thủ ở gần bạn). Do đó, tiêu chuẩn *mặc định* trong thể loại này là thêm vào một vòng phản hồi âm: khi người chơi vượt lên dẫn trước cả đoàn, các đối thủ bắt đầu “gian lận”, nhặt được các vật phẩm tăng sức mạnh xịn hơn và nhận được những cú bứt tốc phi lý để giúp họ đuổi kịp. Điều này khiến người chơi khó duy trì hoặc nới rộng vị trí dẫn đầu hơn. Vòng phản hồi cụ thể này đôi khi được gọi là “dây thun” (rubber-banding) vì những chiếc xe hành xử như thể được nối với nhau bằng dây thun, kéo cả người dẫn đầu lẫn người tụt hậu về lại giữa đoàn đua.

Tương tự, điều ngược lại cũng đúng. Nếu người chơi tụt lại phía sau, họ sẽ nhặt được các vật phẩm tăng sức mạnh tốt hơn và các đối thủ sẽ chạy chậm lại để cho phép người chơi đuổi kịp. Điều này khiến một người chơi đang bị dẫn trước khó tụt lại sâu hơn nữa. Một lần nữa, cả hai trường hợp này đều là ví dụ về vòng phản hồi *âm*; từ “âm” (negative) ám chỉ việc một động lực (dynamics) trở nên yếu đi sau mỗi lần lặp, và không liên quan gì đến việc nó có tác động tích cực hay tiêu cực đến vị thế của người chơi trong game.

Vòng phản hồi âm cũng có ba đặc tính quan trọng:

- Chúng có xu hướng làm ổn định game, khiến người chơi có xu hướng quy tụ về giữa đoàn.

- Chúng khiến game kéo dài hơn.

- Chúng đặt trọng tâm vào giai đoạn cuối game, vì tác động của các quyết định đầu game sẽ bị giảm bớt theo thời gian.

Một số ví dụ về vòng phản hồi âm:

- Hầu hết các môn thể thao vận động như *Bóng đá* (Football) và *Bóng rổ* (Basketball), nơi sau khi đội của bạn ghi điểm, bóng được giao cho đội đối phương và sau đó họ được trao cơ hội ghi điểm. Điều này làm giảm khả năng một đội duy nhất cứ ghi điểm hết lần này đến lần khác.

- Board game *Starfarers of Catan* có một vòng phản hồi âm mà ở đó mọi người chơi có ít hơn một số điểm chiến thắng nhất định sẽ nhận được một tài nguyên miễn phí vào đầu lượt của họ. Ở giai đoạn đầu, điều này ảnh hưởng đến tất cả người chơi và đẩy nhanh nhịp độ đầu game. Về sau trong game, khi một số người chơi vượt lên và chạm ngưỡng điểm chiến thắng, những người chơi tụt lại phía sau vẫn tiếp tục nhận được tài nguyên thưởng. Điều này giúp những người chơi đang bám đuổi dễ bắt kịp hơn.

**Sử dụng vòng phản hồi**

Vòng phản hồi là tốt hay xấu? Chúng ta nên cố gắng đưa chúng vào, hay nên tránh chúng? Như với hầu hết các khía cạnh của thiết kế game, điều đó còn tuỳ thuộc vào tình huống. Đôi khi, nhà thiết kế sẽ cố tình thêm vào các cơ chế tạo ra vòng phản hồi. Những lúc khác, một vòng phản hồi được phát hiện trong quá trình chơi và nhà thiết kế phải quyết định xem nên làm gì với nó (nếu cần).

Vòng phản hồi dương có thể khá hữu ích. Chúng kết thúc game nhanh chóng khi một người chơi bắt đầu nổi lên như người chiến thắng, mà không khiến giai đoạn cuối game trở nên lê thê, kéo dài. Mặt khác, vòng phản hồi dương có thể gây ức chế cho những người chơi đang cố gắng đuổi kịp người dẫn đầu và bắt đầu cảm thấy mình không còn cơ hội nào nữa.

Vòng phản hồi âm cũng có thể hữu ích, ví dụ để ngăn chặn một chiến thuật áp đảo từ sớm và giữ cho người chơi cảm thấy họ luôn có cơ hội chiến thắng. Mặt khác, chúng cũng có thể gây ức chế, vì những người chơi làm tốt ở giai đoạn đầu có thể cảm thấy mình đang bị trừng phạt vì đã thành công, đồng thời cảm thấy những người chơi tụt lại phía sau dường như lại được thưởng vì chơi kém.

Điều gì làm cho một vòng phản hồi cụ thể trở nên “tốt” hay “xấu” dưới góc nhìn của người chơi? Điều này còn gây tranh cãi, nhưng dường như phần lớn nằm ở nhận thức của người chơi về sự công bằng. Nếu người chơi có cảm giác game đang can thiệp một cách giả tạo để giúp một người chơi giành chiến thắng khi họ không xứng đáng, nó có thể bị người chơi nhìn nhận tiêu cực. Làm sao bạn biết người chơi sẽ cảm nhận game như thế nào? Playtest, tất nhiên rồi.

**Loại bỏ vòng phản hồi**

Giả sử bạn phát hiện một vòng phản hồi trong game của mình và muốn loại bỏ nó. Bạn làm điều đó bằng cách nào? Có hai cách.

Cách thứ nhất là ngắt chính vòng phản hồi đó. Tất cả các vòng phản hồi (dương và âm) đều có ba thành phần:

- Một “bộ cảm biến” (sensor) theo dõi trạng thái game;

- Một “bộ so sánh” (comparator) quyết định có hành động hay không dựa trên giá trị được bộ cảm biến theo dõi;

- Một “bộ kích hoạt” (activator) điều chỉnh trạng thái game khi bộ so sánh quyết định làm như vậy.

Ví dụ, trong ví dụ vòng phản hồi âm của game đua xe kart ở trên, “bộ cảm biến” là khoảng cách người chơi đang dẫn trước hoặc tụt lại so với phần còn lại của đoàn đua; “bộ so sánh” kiểm tra xem người chơi có đang vượt trước hoặc tụt lại xa hơn một giá trị ngưỡng nhất định hay không; và “bộ kích hoạt” làm cho các xe đối thủ tăng tốc hoặc giảm tốc tương ứng, nếu người chơi ở quá xa phía trước hoặc phía sau. Tất cả những thứ này có thể tạo thành một cơ chế duy nhất (“Nếu người chơi dẫn trước tất cả đối thủ hơn 300 mét, hãy nhân tốc độ của tất cả những người khác lên 150%”). Trong các trường hợp khác, có thể có ba hoặc nhiều cơ chế riêng biệt tạo nên vòng phản hồi, và việc thay đổi bất kỳ cơ chế nào trong số đó sẽ làm biến đổi bản chất của vòng lặp.

Chương này được chuyển thể từ [Level 5](https://gamedesignconcepts.wordpress.com/2009/07/13/level-5-mechanics-and-dynamics/) trong khoá học *Game Design Concepts* của Ian Schreiber.

# Điều gì làm cho một game trở nên “vui”?

Hãy nói một chút về khái niệm khó nắm bắt mang tên “vui” này. Người ta bảo chúng ta rằng game thì phải vui. Vai trò của nhà thiết kế game, trong hầu hết các trường hợp, là lấy một game và làm cho nó vui. Lưu ý rằng chúng ta thường đặt từ “vui” trong dấu ngoặc kép, một cách có chủ đích. Lý do là “vui” không phải một từ đặc biệt hữu ích đối với các nhà thiết kế game. Chắc chắn là theo bản năng chúng ta biết nó có nghĩa là gì, nhưng bản thân từ này chẳng cho chúng ta biết làm thế nào để *tạo ra* niềm vui. Vui là gì? Nó đến từ đâu? Ngay từ đầu, điều gì khiến game trở nên vui?

Những quyết định thú vị có vẻ như là thứ mang lại niềm vui. Tất cả chỉ có vậy thôi sao? Không hoàn toàn, vì điều đó không giải thích được *tại sao* những loại quyết định này lại vui. Hoặc tại sao những quyết định *không thú vị* vẫn mang lại niềm vui cho trẻ nhỏ. Để tìm câu trả lời, chúng ta tìm đến Raph Koster và cuốn sách đầy tầm ảnh hưởng *[Theory of Fun](https://www.amazon.com/Theory-Game-Design-Raph-Koster/dp/1449363210)* của ông.

Phần lớn nội dung trong *Theory of Fun* của Koster đúc kết lại thành điều này: **niềm vui của game đến từ việc làm chủ kỹ năng**. Đây là một tuyên bố khá táo bạo, bởi vì nó đánh đồng “vui” với “học hỏi”… mà chúng ta thường nghĩ “học hỏi” gắn liền với “trường học” và nhiều người trong chúng ta cho rằng trường học là nơi *chẳng* vui chút nào. Vì vậy, điều này cần được giải thích đôi chút.

*Theory of Fun* dựa nhiều vào công trình của nhà tâm lý học Mihaly Csikszentmihalyi (được phát âm y như cách viết, phòng trường hợp bạn thắc mắc), người đã nghiên cứu về cái mà ông gọi là trạng thái tinh thần “dòng chảy (flow)” (đôi khi chúng ta gọi là đang ở “trong dòng chảy” hay “nhập tâm xuất thần” - in the zone). Đây là trạng thái tập trung chú ý cao độ, nơi bạn gạt bỏ mọi thứ ngoại trừ nhiệm vụ mình đang dồn tâm trí vào, bạn đạt hiệu suất cực cao, và não bộ tiết ra một lượng chất dẫn truyền thần kinh tạo cảm giác sảng khoái – việc ở trong trạng thái dòng chảy (flow) thực sự là một sự hưng phấn tự nhiên.

Csikszentmihalyi đã xác định ba điều kiện cần thiết để trạng thái dòng chảy (flow) tồn tại:

- Bạn phải đang thực hiện một **hoạt động đầy thử thách** đòi hỏi **kỹ năng**.

- Hoạt động đó phải cung cấp **mục tiêu rõ ràng** và **phản hồi**.

- Kết cục là **không chắc chắn** nhưng có thể bị **tác động** bởi hành động của bạn. (Csikszentmihalyi gọi đây là “nghịch lý của sự kiểm soát”: bạn kiểm soát hành động của mình và điều đó mang lại cho bạn sự kiểm soát gián tiếp đối với kết cục, nhưng bạn không có sự kiểm soát *trực tiếp* đối với kết cục.)

Nếu ngẫm nghĩ kỹ, bạn sẽ thấy những điều kiện này hoàn toàn có lý. Ngay từ đầu, tại sao não bộ của bạn lại cần bước vào trạng thái dòng chảy (flow), chặn đứng mọi kích thích bên ngoài và siêu tập trung sự chú ý vào một hoạt động duy nhất? Nó chỉ làm điều này nếu cần thiết để hoàn thành xuất sắc nhiệm vụ. Cần phải có những điều kiện gì để trạng thái dòng chảy (flow) tạo nên sự khác biệt giữa thành công và thất bại? Hãy xem lại bên trên – bạn cần có khả năng tác động đến hoạt động đó thông qua kỹ năng của mình để hướng tới một mục tiêu đã biết.

Csikszentmihalyi cũng đưa ra năm hệ quả của việc ở trong trạng thái dòng chảy (flow):

- Sự hoà nhập giữa hành động và nhận thức: hành động/phản ứng diễn ra tự phát, vô thức. Nói cách khác, bạn bật chế độ lái tự động, làm mọi việc mà không cần suy nghĩ về chúng. (Thực tế là não bộ của bạn đang vận hành nhanh hơn tốc độ của suy nghĩ – hãy nghĩ về một lần bạn chơi một game như *Tetris* và bước vào trạng thái dòng chảy (flow), rồi đến một lúc nào đó bạn chợt nhận ra mình đang chơi cực kỳ tốt, và rồi bạn tự hỏi làm sao mình có thể theo kịp những khối gạch đang rơi nhanh như vậy, và ngay khoảnh khắc bạn bắt đầu suy nghĩ về điều đó thì các khối gạch *thực sự* di chuyển quá nhanh và bạn thua cuộc. Hoặc có lẽ chỉ mình tôi bị vậy.)

- Tập trung vào các nhiệm vụ trước mắt: sự tập trung hoàn toàn, không hề sao nhãng. Bạn không nghĩ về những đánh đổi dài hạn hay các nhiệm vụ khác; tâm trí bạn nằm trọn ở hiện tại, bởi vì nó *buộc* phải như vậy.

- Mất nhận thức về bản thân, mất đi cái tôi. Khi ở trong trạng thái dòng chảy (flow), bạn hoà làm một với môi trường xung quanh (theo kiểu Thiền định, tôi đoán vậy).

- Có sự biến dạng về cảm nhận thời gian. Kỳ lạ thay, điều này có thể diễn ra theo cả hai chiều. Trong một số trường hợp, như ví dụ *Tetris* của tôi, thời gian dường như chậm lại và mọi thứ có vẻ diễn ra như quay chậm. (Thực chất, điều đang xảy ra là não bộ của bạn hoạt động hiệu quả đến mức nó xử lý *nhanh hơn*; mọi thứ khác vẫn diễn ra ở tốc độ cũ, nhưng bạn đang nhìn nhận sự việc từ hệ quy chiếu của riêng mình.) Những lúc khác, thời gian dường như trôi nhanh hơn; một ví dụ phổ biến là ngồi xuống chơi game “chỉ năm phút thôi”… và rồi sáu tiếng đồng hồ sau, bạn chợt nhận ra mình đã đốt sạch cả buổi tối.

- Bản thân trải nghiệm của hoạt động đó là một mục đích tự thân; nó được thực hiện vì chính bản thân nó chứ không phải vì một phần thưởng bên ngoài. Một lần nữa, điều này củng cố cho toàn bộ khái niệm “ở ngay tại đây và lúc này”, vì bạn không ở trong trạng thái tinh thần có thể nghĩ xa đến thế.

**Trạng thái dòng chảy (flow) trong game**

Đơn giản hoá một chút, chúng ta biết rằng để ở trong trạng thái dòng chảy (flow), một hoạt động phải mang tính **thử thách**. Nếu nó quá dễ, não bộ chẳng có lý do gì để lãng phí thêm chu kỳ xử lý tinh thần, vì một kết cục tích cực đã được đảm bảo sẵn. Nếu nó quá khó, não bộ *vẫn* chẳng có lý do gì để cố gắng hết sức, vì nó biết đằng nào mình cũng sẽ thất bại. Mục tiêu là chạm tới điểm ngọt (sweet spot) nơi người chơi có thể thành công… nhưng chỉ khi họ nỗ lực hết mình. Bạn sẽ thường thấy một biểu đồ trông như thế này để minh hoạ:

![](img/czikszentmihalyi.jpg)

Tất cả những gì biểu đồ này nói lên là nếu bạn có trình độ kỹ năng cao mà được giao một nhiệm vụ dễ, bạn sẽ chán; nếu bạn có trình độ kỹ năng thấp mà được giao một nhiệm vụ khó, bạn sẽ ức chế; nhưng nếu mức độ thử thách của một hoạt động tương xứng với trình độ kỹ năng hiện tại của bạn… trạng thái dòng chảy (flow) xuất hiện! Và điều này rất tốt cho game, bởi vì đây chính là nơi phần lớn niềm vui của game bắt nguồn.

Lưu ý rằng “dòng chảy (flow)” và “vui” không phải là hai từ đồng nghĩa, mặc dù chúng có liên quan đến nhau. Bạn có thể ở trong trạng thái dòng chảy (flow) mà không cần chơi game (và thực tế là không hề thấy vui). Ví dụ, một nhân viên văn phòng có thể bước vào trạng thái dòng chảy (flow) khi điền một loạt biểu mẫu. Họ có thể đang vận hành ở ngưỡng giới hạn khả năng của mình để điền các biểu mẫu hiệu quả nhất có thể, nhưng có thể không có sự học hỏi thực sự nào diễn ra, và quá trình đó có thể không vui, mà chỉ đơn thuần mang tính thiền định.

**Một vấn đề nhỏ**

Khi bạn đối mặt với một nhiệm vụ đầy thử thách, bạn sẽ giỏi lên ở nhiệm vụ đó. Nó vui bởi vì bạn đang *học hỏi*, nhớ chứ? Vì vậy, hầu hết mọi người bắt đầu một hoạt động (như chơi một game) với trình độ kỹ năng thấp, và nếu game cung cấp những nhiệm vụ dễ, thì mọi chuyện vẫn ổn. Nhưng điều gì xảy ra khi người chơi đạt được một mức độ thành thạo nhất định? Nếu họ cứ tiếp tục nhận được những nhiệm vụ dễ y hệt như vậy, game sẽ trở nên nhàm chán. Về cơ bản, đây chính là điều xảy ra trong *Tic-Tac-Toe* khi một đứa trẻ bước qua giai đoạn bắt đầu hiểu được chiến thuật của trò chơi.

Nhân tiện, giờ chúng ta đã có thể trả lời câu hỏi trước đó: tại sao các game dành cho trẻ em vẫn thành công dù thiếu vắng việc ra quyết định có ý nghĩa? Câu trả lời là trẻ nhỏ vẫn đang học những kỹ năng quý giá từ các game này: cách gieo xúc xắc, di chuyển quân cờ trên bàn, quay vòng quay, chơi theo lượt, đọc và tuân theo luật chơi, xác định khi nào game kết thúc và ai thắng, v.v. Những kỹ năng này không phải bẩm sinh mà phải được dạy và học thông qua việc chơi lặp đi lặp lại. Khi đứa trẻ làm chủ được những kỹ năng này, đó cũng là lúc những game không có sự lựa chọn không còn giữ được sức hấp dẫn lâu dài nữa.

Lý tưởng nhất, với tư cách là một nhà thiết kế game, bạn muốn game của mình có giá trị chơi lại lâu bền hơn một chút so với *Tic-Tac-Toe*. Bạn có thể làm gì? Game cung cấp một số giải pháp. Trong đó có:

- Tăng dần độ khó khi game tiến triển (đôi khi chúng ta gọi đây là “nhịp độ” - pacing của game). Khi người chơi giỏi lên, họ được tiếp cận với các màn chơi hoặc khu vực khó hơn trong game. Điều này rất phổ biến ở các video game chia theo màn chơi.

- Các mức độ khó hoặc điểm chấp (handicaps), nơi những người chơi giỏi hơn có thể chọn đối mặt với những thử thách khó khăn hơn.

- Điều chỉnh độ khó động (“DDA” - Dynamic difficulty adjustment), một loại vòng phản hồi âm đặc biệt trong đó game tự điều chỉnh độ khó trong quá trình chơi dựa trên màn thể hiện của người chơi.

- Đối thủ là con người. Chắc chắn rồi, bạn có thể chơi game giỏi lên… nhưng nếu đối thủ của bạn cũng đang giỏi lên, game vẫn có thể duy trì tính thử thách nếu nó có đủ chiều sâu. (Điều này có thể thất bại nếu trình độ kỹ năng của những người chơi khác nhau bị lệch pha. Tôi thích chơi game với vợ mình, và cả hai thường bắt đầu ở cùng một trình độ kỹ năng với bất kỳ game mới nào thực sự cuốn hút cả hai… nhưng rồi đôi khi, một trong hai người chơi game đó quá nhiều và trở nên giỏi hơn người kia đến mức game thực sự bị phá hỏng đối với chúng tôi. Nó không còn là một thử thách nữa.)

- Các thử thách chuyên sâu do người chơi tạo ra, chẳng hạn như các màn chơi mới do người chơi tự làm bằng công cụ tạo màn.

- Nhiều tầng lớp thấu hiểu (cái triết lý “một phút để học, cả đời để tinh thông” mà rất nhiều game chiến thuật hướng tới). Bạn có thể học cách chơi *cờ vua* trong vài phút, vì chỉ có sáu loại quân cờ khác nhau… nhưng một khi đã nắm vững điều đó, bạn bắt đầu tìm hiểu xem quân cờ nào mạnh nhất và hữu ích nhất trong các tình huống khác nhau, rồi bạn bắt đầu thấy mối quan hệ giữa quân cờ, thời gian và kiểm soát không gian, và sau đó bạn có thể nghiên cứu các thế khai cuộc kinh điển cùng những ván đấu nổi tiếng, và cứ thế đi sâu mãi vào hang thỏ.

- Game *[flOw](http://www.jenovachen.com/flowingames/implementations/flowing/core.html)* của Jenova Chen đưa ra một giải pháp độc đáo cho vấn đề này: cho phép người chơi tự thay đổi mức độ khó ngay trong khi chơi dựa trên hành động của họ. Bạn thấy chán ư? Hãy lặn sâu xuống vài tầng và nhịp độ hành động sẽ tăng lên rất nhanh. Bạn thấy choáng ngợp ư? Hãy bơi ngược lên các tầng nông hơn, dễ hơn (hoặc game sẽ tự động đẩy bạn lùi lại nếu cần).

Chương này được chuyển thể từ [Level 7](https://gamedesignconcepts.wordpress.com/2009/07/20/level-7-decision-making-and-flow-theory/) trong khoá học *Game Design Concepts* của Ian Schreiber.

# Các loại niềm vui

Ở chương trước, chúng ta đã phát hiện ra rằng “vui” thực chất chỉ là một cách gọi khác của “học hỏi” và việc đưa người chơi vào trạng thái dòng chảy (flow) chính là nơi khởi nguồn của thứ “niềm vui” khó nắm bắt này. Hiện tại chúng ta đã có ý niệm về việc *cái gì* là vui, nhưng sẽ rất hữu ích nếu biết *tại sao* những thứ này lại vui. Liệu có những loại niềm vui mới nào đang chờ được khám phá không?

Trong bài báo *MDA Framework,* LeBlanc và cộng sự đã liệt kê 8 loại niềm vui. Đó là:

- **Cảm giác** (Sensation). Game có thể tác động trực tiếp vào các giác quan. Hãy nghĩ đến phần nghe nhìn “đã mắt sướng tai” của video game; cảm giác xúc giác của những con đường và ngôi nhà bằng gỗ trong *Settlers of Catan*; hay sự vận động thể chất khi chơi thể thao, *Dance Dance Revolution*, hoặc bất kỳ game nào trên hệ máy Nintendo *Wii*.

- **Tưởng tượng** (Fantasy). Game có thể mang đến một thế giới giả tưởng (một số người bi quan có thể gọi đó là “thoát ly thực tại”) thú vị hơn thế giới thực.

- **Tự sự** (Narrative). Game có thể bao gồm các câu chuyện, thuộc loại được cài cắm sẵn bởi nhà thiết kế, hoặc loại tự nảy sinh được tạo ra thông qua hành động của người chơi.

- **Thử thách** (Challenge). Một số game, đặc biệt là các game thùng (arcade) cổ điển, thể thao chuyên nghiệp và một số board game có tính cạnh tranh cao như *cờ vua* và *cờ vây*, có được niềm vui phần lớn từ sự kịch tính của cuộc tranh tài. Ngay cả các game chơi đơn như *Minesweeper* hay các hoạt động như leo núi cũng mang lại niềm vui chủ yếu từ việc vượt qua một thử thách khó khăn.

- **Gắn kết cộng đồng** (Fellowship). Nhiều game có yếu tố xã hội rất cao. Chỉ riêng điều này có lẽ là lý do khiến nhiều board game của Mỹ như *Monopoly* vẫn tiếp tục bán được hàng triệu bản mỗi năm, bất chấp những quyết định tẻ nhạt và cơ chế buồn chán. Không phải bản thân game, mà chính là sự tương tác xã hội với gia đình mới là điều mọi người nhớ về một cách trìu mến từ thời thơ ấu.

- **Khám phá** (Discovery). Điều này hiếm thấy trong board game, nhưng có thể bắt gặp ở các game thiên về thám hiểm như *Tikal* và *Entdecker*. Nó phổ biến hơn trong các video game phiêu lưu và nhập vai, đặc biệt là các game thuộc dòng *Zelda* và *Metroid*.

- **Biểu đạt** (Expression). Với khái niệm này, các tác giả MDA muốn nói đến khả năng thể hiện bản thân thông qua lối chơi. Ví dụ bao gồm các game như *Charades* (Đoán chữ) hoặc *Poker*, nơi cách bạn diễn xuất/thể hiện cũng quan trọng ít nhất là ngang bằng với những hành động khác bạn thực hiện trong game; *Dungeons & Dragons*, nơi nhân vật bạn tạo ra phần lớn là sự biểu đạt ý tưởng cá nhân của chính bạn; hoặc các video game thế giới mở và mô phỏng như *The Sims*, *Grand Theft Auto*, *Oblivion* hay *Fable*, vốn chủ yếu tập trung vào việc trao cho người chơi công cụ cần thiết để tạo ra trải nghiệm tuỳ chỉnh của riêng họ.

- **Đắm chìm theo thói quen** (Submission). Loại niềm vui này nắm bắt ý tưởng coi game như một thú vui dài hơi thay vì một sự kiện đơn lẻ. Hãy nghĩ đến metagame và hệ thống giải đấu trong *Magic: the Gathering*, yêu cầu của một bang hội buộc thành viên phải có mặt trong các buổi họp định kỳ ở *World of Warcraft*, hay thậm chí là việc chơi game như một nghi thức tại các buổi tụ họp board game hoặc nhập vai trên bàn hàng tuần.

Đây không phải là những lựa chọn rạch ròi kiểu “có tất cả hoặc không có gì”. Game có thể chứa đựng nhiều loại niềm vui, với tỷ trọng khác nhau.

Tại sao không tạo ra một game có đủ cả tám loại niềm vui? Chẳng phải đó sẽ là chén thánh của làng game, một game vui cho tất cả mọi người sao? Tiếc là không. Chỉ vì đây là những loại niềm vui khác nhau không có nghĩa là *ai* cũng thấy *cả tám* thứ này đều vui. Không chỉ các game khác nhau mang lại những tổ hợp và tỷ trọng tương đối khác nhau của các loại niềm vui, mà những người chơi khác nhau cũng thấy những tổ hợp khác nhau vui nhiều hay vui ít hơn những người khác. Ví dụ, một số người thấy *cờ vua* vui trong khi nhiều người khác thì không; Thẩm mỹ “vui” không phát sinh từ một mình game, mà từ sự kết hợp giữa game và người chơi.

Liệu tám loại này có phải là những loại niềm vui *duy nhất* không? Không; ngay cả các tác giả cũng thừa nhận danh sách trên chưa đầy đủ. Có rất nhiều hệ thống phân loại ngoài kia để xác định các loại niềm vui khác nhau, bao gồm [bốn chìa khoá niềm vui](http://xeodesign.com/whyweplaygames.html) của Nicole Lazzaro, hay [mười bốn hình thái của niềm vui](http://www.gamasutra.com/features/20011012/garneau_01.htm) của Pierre-Alexandre Garneau. Ngay cả 8 loại niềm vui từ bài báo MDA cũng còn gây tranh cãi. Việc tách biệt Tưởng tượng và Tự sự có thực sự ý nghĩa không, hay chúng chỉ là hai cách nhìn nhận cùng một loại niềm vui? Đắm chìm theo thói quen có thực sự là một loại niềm vui, hay nó là thứ xảy ra khi bạn có một game đủ lôi cuốn để đạt đến vị thế một “thú vui” – nó là *nguyên nhân* hay *hệ quả*? Chính xác thì điều gì được tính là “biểu đạt” và điều gì thì không?

Và toàn bộ câu chuyện “vui là học hỏi, học hỏi là vui” từ chương trước nằm ở đâu trong cuộc thảo luận này?

**Tiến hoá (không có Pokemon)**

Trong *[Natural Funativity](http://www.gamasutra.com/features/20041110/falstein_01.shtml)*, Noah Falstein trả lời câu hỏi này bằng cách làm một chuyến du hành ngược về thời tiền sử sơ khai, khi loài người còn ở giai đoạn săn bắt hái lượm. Người nguyên thuỷ phải học rất nhiều kỹ năng để sinh tồn và duy trì nòi giống. Nếu chúng ta thấy việc học một số kỹ năng nhất định là vui, chúng ta sẽ có nhiều khả năng luyện tập chúng hơn, và do đó có nhiều khả năng sinh tồn, sinh sản và truyền lại gen của mình cho thế hệ sau hơn. Theo thời gian, những thứ giúp chúng ta dễ sinh tồn nhất rốt cuộc lại trở thành những thứ mà ngày nay chúng ta thấy “vui”. Tuy nhiên, không phải tất cả các kỹ năng săn bắt hái lượm nguyên thuỷ đều nhất thiết còn *hữu ích* ngày nay, nhưng bộ gen của chúng ta chưa có đủ thời gian để bắt kịp với công nghệ hiện đại.

Nói ngắn gọn: **nếu một người tiền sử thấy thứ gì đó hữu ích, bạn sẽ thấy nó vui.**

Falstein đề xuất ba loại niềm vui: “niềm vui thể chất” (hữu ích cho mọi kỳ tích thể chất giúp chúng ta chiến đấu hoặc thoát khỏi nguy hiểm), “niềm vui trí tuệ” (phần giải quyết vấn đề trong não bộ đã mang lại cho chúng ta những thứ hữu ích như bánh xe và lửa), và “niềm vui xã hội” (lợi ích của việc tụ họp thành bầy đàn để cùng sinh tồn… và tất nhiên, duy trì nòi giống).

Chúng ta có thể áp dụng quy trình tư duy tiến hoá này cho bất kỳ “loại niềm vui” nào. Hãy cùng xem xét một số loại trong 8 loại niềm vui của MDA trong bối cảnh này:

- Cảm giác bao gồm vận động thể chất (tốt cho việc phát triển cơ bắp) và nhìn ngắm, lắng nghe những thứ thú vị (tốt cho việc phát hiện cơ hội hoặc mối nguy hiểm).

- Tưởng tượng cho phép phần não bộ phụ trách các kịch bản giả định “nếu-thì” trở nên mạnh mẽ hơn, giúp chúng ta nảy ra những ý tưởng mới lạ.

- Tự sự rất hữu ích để truyền lại thông tin và kinh nghiệm sống còn cho những người khác trong nhóm của bạn, làm tăng cơ hội sống sót cho *tất cả* mọi người.

- Thử thách là một cách thuận tiện để những người khác nhau thể hiện sự áp đảo lẫn nhau một cách tương đối an toàn – “Tôi có thể ném hòn đá này xa hơn anh” hữu ích hơn nhiều so với “hãy đánh nhau đến chết” nếu bạn đang cố gắng xây dựng một bộ lạc.

- Gắn kết cộng đồng mở ra khả năng tìm kiếm các nguồn thức ăn mới (một mình bạn có thể bị giết khi săn một con thú lớn, nhưng cả nhóm cùng hợp sức thì có thể hạ gục nó). Cũng khá khó để truyền lại vật chất di truyền của bạn cho thế hệ sau nếu bạn chỉ có một mình.

- Khám phá là thứ khiến chúng ta muốn thám hiểm vùng lãnh thổ lân cận. Càng biết nhiều về lãnh thổ, chúng ta càng có nhiều nơi tiềm năng để tìm kiếm thức ăn và chỗ trú ẩn.

- Biểu đạt có lẽ xuất phát từ cùng một phần trong chúng ta vốn được lập trình sẵn để giao tiếp thông qua ngôn ngữ. Ngôn ngữ, và giao tiếp nói chung, là những thứ khá hữu ích.

- Đắm chìm theo thói quen trong nhiều trường hợp là một dạng niềm vui xã hội vì chúng ta tham gia vào các thú vui chơi game này cùng với người khác. Nhưng một số trường hợp lại không rơi vào nhóm này. Có lẽ đắm chìm theo thói quen thực sự *là* hệ quả của niềm vui chứ không phải nguyên nhân.

**Khám phá những loại niềm vui mới**

Chúng ta có thể làm điều này theo chiều ngược lại. Thay vì lấy một thứ đang vui và truy ngược nó về phần não bò sát của chúng ta, chúng ta có thể cô lập những kỹ năng mà tổ tiên săn bắt hái lượm của mình có thể đã cần để sinh tồn, rồi dùng điều đó để suy ra những gì chúng ta sẽ thấy vui. Ví dụ, dưới đây là một số hoạt động thường thấy trong game:

- **Sưu tầm** (Collection). Đây là phần “hái lượm” trong săn bắt-hái lượm, nên bạn sẽ kỳ vọng nó mang lại niềm vui. Và đúng là như vậy. Trước khi video game trở nên phổ biến khắp nơi, thú vui phổ biến nhất thế giới là sưu tầm tem. Trong nhiều board game, bạn thu thập tài nguyên hoặc thẻ bài. Người chơi Trading Card Game thì sưu tầm thẻ bài. Trong thế giới video game, chúng ta đã sưu tầm mọi thứ kể từ khi Mario lần đầu tiên đi ăn tiền xu.

- **Tư duy không gian** (Spatial Reasoning). Người nguyên thuỷ cần phải tính toán các mối quan hệ không gian để chế tạo những công cụ hữu ích (ví dụ, nếu muốn tìm một cành cây lớn để làm thang hoặc cầu thô sơ, bạn cần ước lượng được độ dài; nếu muốn ghép hai mảnh gỗ lại với nhau, bạn cần hình dung ra cách làm cho chúng khớp vào nhau). Rất nhiều game tận dụng các mối quan hệ không gian, từ *Tetris* đến *Pente*.

- **Thăng tiến** (Advancement). Đây là một dạng siêu kỹ năng, kỹ năng học các kỹ năng mới, điều hiển nhiên rất hữu ích với một người nguyên thuỷ cần phải học rất nhiều kỹ năng. Chúng ta thấy điều này được hình thức hoá trong game mọi lúc, từ Điểm kinh nghiệm và Cấp độ lộ thiên cho đến việc tìm vật phẩm mới hoặc mua vũ khí mới mang lại chỉ số tốt hơn hay năng lực mới.

- **Tìm lối tắt** (Finding Shortcuts). Việc tìm ra những cách mới lạ, chưa từng được khám phá để giải quyết vấn đề theo hướng tốn ít công sức hơn bình thường đã giúp người nguyên thuỷ tiết kiệm năng lượng; theo nghĩa đó, sự lười biếng có thể là một đức tính tốt. Trớ trêu thay, trong game, điều này thường biểu hiện dưới dạng cố tình phá luật và gian lận.

- **Phá đám** (Griefing). Giống như các hình thức cạnh tranh khác, việc hạ bệ người khác là một cách để thể hiện sự thống trị và vượt trội so với đồng loại. (Đúng vậy, một số người trong chúng ta thấy điều đó thật phiền phức và trẻ con, nhưng người tiền sử đâu có nổi tiếng về sự tinh tế trong cảm xúc.)

Chương này được chuyển thể từ [Level 8](https://gamedesignconcepts.wordpress.com/2009/07/23/level-8-kinds-of-fun-kinds-of-players/) trong khoá học *Game Design Concepts* của Ian Schreiber.

# Các kiểu người chơi

Trong bài viết “Hearts, Clubs, Diamonds, Spades: Players Who Suit MUDS,” Richard Bartle đã xác định 4 kiểu người chơi. Cũng giống như các loại niềm vui (và các định nghĩa về game), chúng ta thấy không thiếu người sẵn sàng đưa ra lý thuyết của riêng họ về các kiểu người chơi. Vậy tại sao lại đọc Bartle mà không phải một ai khác? Thứ nhất, bài viết của Bartle là bài tiểu luận đầu tiên thuộc thể loại này nhận được sự quan tâm và chấp nhận rộng rãi, nên nó có tầm quan trọng về mặt lịch sử; thứ hai, bởi vì có những khía cạnh nhất định trong đó rất đáng để mổ xẻ thú vị.

Hãy cùng xem xét bốn kiểu người chơi được đề xuất trong một MUD (hoặc MMO):

- **Người chinh phục** (Achievers) thấy thích thú khi gia tăng sức mạnh, thăng cấp, và nhìn chung là “chiến thắng” game (trong chừng mực mà một game trực tuyến kéo dài bất tận có thể được “chiến thắng”).

- **Người khám phá** (Explorers) muốn thám hiểm thế giới, xây dựng bản đồ tư duy về các khu vực khác nhau trong đầu, và nhìn chung là tìm hiểu xem có gì xung quanh mình.

- **Người giao lưu** (Socializers) sử dụng game như một phương tiện xã hội. Họ chơi vì sự tương tác với những người chơi khác. Các hệ thống gameplay chỉ là một cái cớ thuận tiện để tụ họp và chơi cùng bạn bè.

- **Kẻ phá hoại** (Killers - ngày nay chúng ta gọi họ là “griefers”) tìm thấy niềm vui từ việc phá hỏng niềm vui của người khác.

Động lực của mỗi kiểu người chơi là gì? Tại sao họ lại làm những gì họ làm? Điều này liên hệ ngược trở lại với các loại niềm vui khác nhau.

Khi so sánh danh sách các kiểu người chơi của Bartle với 8 loại niềm vui của MDA, chúng ta thấy những điểm tương đồng. Người chinh phục ưa chuộng niềm vui Thử thách. Người khám phá dường như thích niềm vui Khám phá. Người giao lưu thì xoay quanh niềm vui Gắn kết cộng đồng. Còn Kẻ phá hoại… à thì, họ không khớp với một loại niềm vui cụ thể nào trong MDA, nhưng niềm vui Phá đám mà chúng ta vừa đề xuất bổ sung dường như rất phù hợp.

Các hệ thống phân loại kiểu người chơi khác cũng cho thấy những mối tương quan tương tự: mỗi “kiểu người chơi” thực chất là một loại niềm vui, hoặc một tổ hợp của nhiều loại niềm vui, được nhân cách hoá lên. Hai khái niệm này (kiểu người chơi và loại niềm vui) thực chất là cùng một khái niệm được diễn đạt theo những cách khác nhau.

Điều này gợi ý rằng bạn có thể bắt đầu từ một danh sách các loại niềm vui, và phát minh ra các kiểu người chơi mới dựa trên một sự kết hợp nào đó của các loại niềm vui. Game đua xe kết hợp niềm vui Cảm giác và Thử thách; chúng ta có thể đề xuất kiểu người chơi “Tay đua” là kiểu người thích những thể loại game này. Và sau đó chúng ta có thể phỏng đoán rằng các game khác, chẳng hạn như “Thể thao mạo hiểm”, có thể hấp dẫn cùng kiểu người chơi này vì chúng có “dấu ấn niềm vui” tương tự.

Bạn cũng có thể đi theo chiều ngược lại. Nếu bạn cô lập được một kiểu người chơi mới (tức là một khuôn mẫu lối chơi xuất hiện ở một tỷ lệ đáng kể những người playtest của bạn), bằng cách nghiên cứu kiểu người chơi đó và những gì họ đang làm, bạn có thể khám phá ra những loại niềm vui mới.

**Cái nào có trước?**

Nếu chúng ta có thể đi qua đi lại giữa kiểu người chơi và loại niềm vui, chúng ta có thể tự hỏi liệu đây có phải là bài toán con gà và quả trứng kinh điển hay không. Bắt đầu từ người chơi hay bắt đầu từ niềm vui thì tốt hơn?

Hãy cân nhắc điều này: với tư cách là nhà thiết kế game, chúng ta tạo ra luật chơi (cơ chế). Luật chơi tạo ra động lực (dynamics) của quá trình chơi khi được đưa vào vận hành, và những thứ đó gây ra thẩm mỹ về niềm vui nơi người chơi. Những thứ chúng ta tạo ra là nguyên nhân gốc rễ của niềm vui. Do đó, chính *các loại niềm vui* mới là mối quan tâm lớn nhất của chúng ta.

Chúng ta không tạo ra người chơi. (Chà, những ai làm cha mẹ trong số chúng ta có thể nói là họ có tạo ra, nhưng bạn hiểu ý tôi mà.) Là nhà thiết kế game, luật chơi của chúng ta không tạo ra người chơi mới hay các kiểu người chơi mới. Do đó, bất kỳ danh sách kiểu người chơi nào cũng chỉ hữu ích trong chừng mực nó tương quan với các loại niềm vui.

Chương này được chuyển thể từ [Level 8](https://gamedesignconcepts.wordpress.com/2009/07/23/level-8-kinds-of-fun-kinds-of-players/) trong khoá học *Game Design Concepts* của Ian Schreiber.



# Phần IV. Thiết kế game {.unnumbered .part}

# Thiết kế game là gì?

Chúng ta dùng từ “thiết kế” rất nhiều trong tài liệu này, và không may đây lại là một thuật ngữ hơi bị lạm dụng, vì vậy chúng ta phải làm rõ ý nghĩa của từ thiết kế mà mình nhắc tới. Như Ian Schreiber và Brenda Braithwaite đã nói trong cuốn sách *[Challenges for Game Designers](https://www.amazon.com/exec/obidos/ASIN/158450580X/acmorg-20)*, thiết kế game là việc tạo ra luật chơi và nội dung của một game. Nó **không** bao gồm lập trình, mỹ thuật hay hoạt hoạ, tiếp thị, hay bất kỳ nhiệm vụ nào trong vô vàn công việc khác cần thiết để làm ra một game. Tất cả những công việc này gộp chung lại có thể gọi là “phát triển game”, và thiết kế game là một phần của quá trình phát triển.

**Nhiều loại hình thiết kế game**

Như đã đề cập trong *Challenges*, có rất nhiều công việc gắn liền với thiết kế game: thiết kế hệ thống, thiết kế màn chơi, thiết kế nội dung, thiết kế giao diện người dùng, xây dựng thế giới và viết cốt truyện. Bất kỳ mảng nào trong số này cũng có thể viết thành vài cuốn giáo trình dày cộp, nên tài liệu này sẽ *không* đi sâu toàn diện vào tất cả các khía cạnh của thiết kế game. Phần lớn khoá học này tập trung vào **thiết kế hệ thống** (đôi khi còn được gọi là “thiết kế các hệ thống” hoặc “thiết kế hệ thống cốt lõi”).

Thiết kế hệ thống là việc định nghĩa các luật chơi cơ bản của game. Các quân cờ hay thành phần gồm những gì? Bạn có thể điều khiển những gì? Bạn có thể thực hiện những hành động nào trong lượt của mình (nếu game có “lượt”)? Điều gì xảy ra khi bạn thực hiện từng hành động, và nó ảnh hưởng đến trạng thái game như thế nào? Nhìn chung, thiết kế hệ thống là việc tạo ra ba thứ:

- Luật chơi cho phần thiết lập. Game bắt đầu như thế nào?

- Luật chơi cho diễn tiến cuộc chơi. Khi game đã bắt đầu, người chơi có thể làm gì, và điều gì xảy ra khi họ hành động?

- Luật chơi cho phần phân định kết cục. Điều gì (nếu có) khiến game kết thúc? Nếu game có kết cục (chẳng hạn như thắng hoặc thua), kết cục đó được xác định ra sao?

**Nhà thiết kế game là gì?**

Như bạn có thể thấy, thiết kế game là một lĩnh vực vô cùng rộng lớn. Các nhà thiết kế game chuyên nghiệp đôi khi gặp khó khăn khi giải thích công việc của mình cho gia đình và bạn bè. Một phần lý do là vì họ làm quá nhiều thứ. Dưới đây là một số phép so sánh tôi từng bắt gặp khi cố gắng giải thích cảm giác làm một nhà thiết kế game là như thế nào:

- Nhà thiết kế game là **nghệ sĩ**. Thuật ngữ “nghệ thuật” cũng khó định nghĩa y như từ “game”… nhưng nếu game có thể là một hình thức nghệ thuật (ít nhất là theo định nghĩa của Costikyan mà ta đã thấy), thì các nhà thiết kế sẽ là nghệ sĩ.

- Nhà thiết kế game là **kiến trúc sư**. Kiến trúc sư không trực tiếp xây nên các công trình vật lý; họ tạo ra bản vẽ thiết kế. Các nhà thiết kế video game cũng tạo ra các “bản vẽ thiết kế” được gọi là “tài liệu thiết kế” (design docs). Các nhà thiết kế board game cũng tạo ra “bản vẽ thiết kế” — dưới dạng các bản mẫu — sau đó được các nhà phát hành sản xuất hàng loạt.

- Nhà thiết kế game là **chủ tiệc**. Với tư cách là nhà thiết kế, chúng ta mời người chơi bước vào không gian của mình và cố gắng hết sức để mang lại cho họ khoảng thời gian vui vẻ.

- Nhà thiết kế game là **nhà khoa học nghiên cứu**. Như tôi sẽ bàn kỹ hơn ở phần sau của chương này, chúng ta tạo ra game theo cách thức rất gần với phương pháp khoa học.

- Nhà thiết kế game là **những vị thần**. Chúng ta tạo ra các thế giới, và tạo ra các quy luật vật lý chi phối những thế giới đó.

- Nhà thiết kế game là **luật sư**. Chúng ta tạo ra một bộ luật chơi mà người khác phải tuân theo.

- Nhà thiết kế game là **nhà giáo dục**. Như chúng ta sẽ thấy sau này khi bắt đầu đọc cuốn *Theory of Fun*, giải trí và giáo dục có mối liên hệ chặt chẽ với nhau, và game (ít nhất là đôi khi) mang lại niềm vui bởi vì chúng đòi hỏi việc học các kỹ năng mới.

Nếu thiết kế game hội tụ tất cả những điều này, nó sẽ nằm ở đâu trong chương trình giảng dạy bậc đại học? Nó có thể hợp lý khi đặt ở khoa giáo dục, hoặc mỹ thuật, hoặc kiến trúc, hoặc thần học, hoặc quản lý giải trí, hoặc luật, hoặc kỹ thuật, hoặc khoa học ứng dụng, hoặc hàng tá chuyên ngành khác.

Nhà thiết kế game có phải là tất cả những thứ này không? Hay không phải thứ nào cả? Điều này vẫn còn bỏ ngỏ để thảo luận, nhưng rõ ràng thiết kế game mang *yếu tố* của nhiều lĩnh vực khác, song bản thân nó vẫn là một lĩnh vực độc lập. Và bạn có thể thấy lĩnh vực này rộng lớn đến nhường nào! Khi ngành thiết kế game phát triển, có thể một ngày nào đó các nhà thiết kế game sẽ chuyên môn hoá sâu đến mức “thiết kế game” sẽ giống như lĩnh vực “khoa học” — sinh viên sẽ cần chọn một chuyên ngành hẹp (Hoá học, Sinh học, Vật lý, v.v.) chứ không chỉ đơn thuần là “học chuyên ngành Khoa học”.

**Nói về Khoa học…**

Một game được thiết kế như thế nào? Có rất nhiều phương pháp.

Về mặt lịch sử, phương pháp thiết kế đầu tiên được biết đến là phương pháp **thác nước** (waterfall): đầu tiên bạn thiết kế toàn bộ game trên giấy, sau đó triển khai nó (bằng cách lập trình đối với video game, hoặc tạo ra bàn cờ và quân cờ đối với game phi kỹ thuật số), tiếp theo bạn kiểm thử để đảm bảo luật chơi vận hành trơn tru, thêm thắt trau chuốt đồ hoạ cho đẹp mắt, rồi phát hành.

![](img/waterfall.jpg)

Phương pháp này gọi là thác nước vì giống như nước chảy trên thác, bạn chỉ có thể đi theo một chiều. Nếu bạn đang bận rộn làm phần đồ hoạ hoàn thiện cho game và chợt nhận ra một luật chơi cần phải thay đổi, thì thật không may — phương pháp này không có cách nào để quay ngược lại bước thiết kế một khi bạn đã làm xong bước đó.

Đến một thời điểm nào đó, có người nhận ra rằng ít nhất nên có *tuỳ chọn* quay ngược lại để sửa chữa mọi thứ ở các bước trước đó, và đã tạo ra thứ đôi khi được gọi là phương pháp tiếp cận **lặp**. Giống như phương pháp thác nước, đầu tiên bạn thiết kế game, sau đó triển khai, rồi đảm bảo nó hoạt động. Nhưng sau bước này, bạn thêm một bước đánh giá game. Hãy chơi thử, quyết định xem điểm nào tốt và điểm nào cần thay đổi. Và rồi, đưa ra quyết định: bạn đã làm xong chưa, hay nên quay lại bước thiết kế và thực hiện một vài điều chỉnh? Nếu bạn quyết định game đã đủ tốt, thì thế là xong. Nhưng nếu bạn phát hiện ra một số điểm cần sửa, giờ đây bạn sẽ quay lại bước thiết kế, tìm cách giải quyết các vấn đề đã xác định, triển khai những thay đổi đó, rồi đánh giá lại. Tiếp tục làm như vậy cho đến khi game sẵn sàng.

![](img/iterative.jpg)

Nếu quy trình này nghe quen thuộc, đó là vì nó ít nhiều chính là [Phương pháp Khoa học](http://en.wikipedia.org/wiki/Scientific_method):

- Đưa ra quan sát. (“Kinh nghiệm chơi/làm game của tôi cho thấy một số loại cơ chế nhất định mang lại niềm vui.”)

- Đưa ra giả thuyết. (“Tôi nghĩ rằng bộ luật chơi cụ thể mà tôi đang viết đây sẽ tạo nên một game thú vị.”)

- Tạo ra thí nghiệm để chứng minh hoặc bác bỏ giả thuyết. (“Hãy tổ chức một buổi playtest cho game này và xem nó có vui hay không.”)

- Tiến hành thí nghiệm. (“Chơi thôi!”)

- Diễn giải kết quả thí nghiệm, hình thành một tập hợp các quan sát mới. Quay lại bước đầu tiên.

Với các game phi kỹ thuật số (game thẻ bài và board game), quy trình này hoạt động rất ổn vì có thể thực hiện nhanh chóng. Với video game, vẫn tồn tại một vấn đề: việc triển khai (tức lập trình và gỡ lỗi) rất tốn kém và mất nhiều thời gian. Nếu mất 18 tháng để lập trình xong bản đầu tiên của game mà bạn chỉ có quỹ thời gian hai năm, bạn sẽ không còn nhiều thời gian để playtest và chỉnh sửa game.

Nhìn chung, **bạn càng lặp nhiều lần, game hoàn thiện của bạn sẽ càng hay.**

Do đó, bất kỳ quy trình thiết kế game nào cũng nên bao gồm việc lặp (tức là đi qua trọn vẹn một chu trình thiết kế, triển khai và đánh giá) càng nhiều càng tốt, và bất cứ điều gì giúp bạn lặp nhanh hơn thường sẽ dẫn đến một game hay hơn ở chặng cuối. Vì lẽ đó, các nhà thiết kế video game thường làm bản mẫu trên giấy trước, và chỉ huy động lập trình viên vào cuộc khi họ đã tự tin rằng các luật chơi cốt lõi thực sự vui. Chúng ta gọi đây là **làm mẫu nhanh**.

![](img/iterativerapidprototyping1.jpg)

**Lặp và Rủi ro**

Game gắn liền với nhiều loại rủi ro. Có **rủi ro thiết kế**, tức rủi ro game sẽ không vui và mọi người không thích nó. Có **rủi ro triển khai**, tức khả năng đội ngũ phát triển không thể xây dựng được game chút nào, ngay cả khi luật chơi rất vững chắc. Có **rủi ro thị trường**, tức khả năng game rất tuyệt vời nhưng chẳng ai mua cả. Vân vân và mây mây.

Mục đích của việc lặp là giảm thiểu rủi ro thiết kế. Bạn càng lặp nhiều lần, bạn càng có thể chắc chắn rằng luật chơi của game mình hiệu quả.

Tất cả điều này quy về một điểm quan trọng: rủi ro thiết kế của game bạn càng lớn (tức là nếu luật chơi của bạn chưa qua thử nghiệm và kiểm chứng), bạn càng cần phải lặp nhiều. Phương pháp lặp không quá thiết yếu đối với những game có cơ chế phần lớn được lấy từ một game thành công khác; các phần hậu bản (sequel) và bản mở rộng của những game nổi tiếng là ví dụ về những tình huống mà phương pháp Thác nước có thể hoạt động ổn.

Dẫu vậy, hầu hết các nhà thiết kế game đều ấp ủ khát vọng tạo ra những game mới mẻ, sáng tạo và mang tính đột phá.

**Tại sao khoá học này lại là phi kỹ thuật số…**

Dù sao thì một số bạn cũng thích làm board game hơn, nên các bạn không bận tâm video game được làm ra như thế nào. Nhưng đối với những bạn khao khát làm video game, hẳn các bạn từng thắc mắc tại sao tài liệu này lại tập trung vào việc làm board game và game thẻ bài. Giờ thì bạn đã biết: đó là vì việc lặp trên bìa cứng nhanh hơn và rẻ hơn.

Ở phần sau của tài liệu này, chúng ta sẽ thảo luận chi tiết về các phương pháp làm bản mẫu trên giấy, cho cả board game truyền thống lẫn nhiều thể loại video game khác nhau.

Có một lý do khác khiến chúng ta tập trung chủ yếu vào board game và game thẻ bài. Đây là khoá học về **thiết kế hệ thống**, tức là tạo ra luật chơi cho game. Trong board game, luật chơi được phơi bày trần trụi. Chắc chắn là có một vài thành phần vật lý, nhưng trải nghiệm chơi gần như được quyết định hoàn toàn bởi luật chơi và sự tương tác giữa người chơi với nhau. Nếu luật chơi không hấp dẫn, game sẽ không vui, vì vậy làm việc trên chất liệu này tạo ra sự kết nối rõ ràng giữa luật chơi và trải nghiệm của người chơi.

Điều này không hẳn đúng trong video game. Nhiều video game sở hữu công nghệ ấn tượng (chẳng hạn như các engine vật lý chân thực) cùng đồ hoạ và âm thanh bắt mắt, những thứ có thể che lấp sự thật rằng lối chơi rất nhạt nhẽo. Video game cũng mất nhiều thời gian hơn để thực hiện do khâu lập trình và tạo tài nguyên mỹ thuật/âm thanh.

Mối liên hệ giữa luật chơi và trải nghiệm người chơi cũng bị làm mờ đi trong các game nhập vai trên bàn (tabletop RPG). Hãy nhớ rằng một game RPG về bản chất là một bài tập kể chuyện hợp tác (với một hệ thống luật chơi đặt ra ranh giới cho những gì có thể và không thể xảy ra). Do đó, một hệ thống tuyệt vời có thể bị phá hỏng bởi những người chơi có kỹ năng kể chuyện và ứng biến kém, và một hệ thống yếu kém có thể được cứu vãn bởi những người chơi khéo léo. Vì vậy, chúng ta sẽ tránh xa các thể loại game này.

Chương này được chuyển thể từ [Level 2](https://gamedesignconcepts.wordpress.com/2009/07/02/level-2-game-design-iteration-and-rapid-prototyping/) của khoá học *Game Design Concepts* của Ian Schreiber.

# Quy trình thiết kế: Ý tưởng game

Một cách để tạo ra game là lấy một mớ yếu tố, ném chúng lại với nhau và gọi đó là một game. Kết quả của kiểu thiết kế này có thể đoán trước là hên xui. Một vài game tạo ra theo quy trình như vậy có thể tạm ổn nhưng phần lớn sẽ rất tệ.

Liệu có quy trình nào có thể tuân theo để dẫn đến những game *hay hơn* không? Có quy trình lặp mà chúng ta đã thấy ở chương trước, nhưng chúng ta chưa đi sâu vào chi tiết của bất kỳ bước lặp nào (thiết kế, playtest, đánh giá). Chính xác thì làm thế nào để bạn nảy ra một thiết kế ban đầu? Đâu là cách hiệu quả nhất để playtest? Khi đánh giá một game, bạn tìm kiếm điều gì, và làm sao bạn biết cần phải thay đổi cái gì? Đây là những điều chúng ta sẽ quan tâm trong suốt phần còn lại của chương mục này trong tài liệu.

**Hình thành ý tưởng**

Điều đầu tiên xảy ra trong một thiết kế là bạn phải nảy ra phần cốt lõi cơ bản của một ý tưởng. Nó không nhất thiết phải thành hình hoàn chỉnh, mà chỉ là một khái niệm nền tảng. Có rất nhiều điểm xuất phát khác nhau cho thiết kế của một game. Dưới đây là một vài ví dụ, không theo thứ tự cụ thể nào:

- Bắt đầu với **“thẩm mỹ” cốt lõi** — bạn muốn người chơi cảm thấy thế nào? Bạn muốn họ phản ứng ra sao? Trải nghiệm của người chơi nên như thế nào? Sau đó làm ngược lại từ trải nghiệm người chơi để tìm ra một bộ luật chơi sẽ đạt được tính thẩm mỹ mong muốn. Hãy nghĩ về trải nghiệm tuyệt vời nhất bạn từng có khi chơi một game; những luật chơi nào đã dẫn đến trải nghiệm đó?

- Bắt đầu với một **luật chơi** hoặc **hệ thống** mà bạn quan sát thấy trong cuộc sống hàng ngày, đặc biệt là hệ thống đòi hỏi mọi người phải đưa ra những quyết định thú vị. Hãy nhìn thế giới xung quanh bạn; bạn thấy những hệ thống nào có thể làm thành game hay?

- Bắt đầu với một **thiết kế sẵn có, đã được kiểm chứng**, sau đó thực hiện các chỉnh sửa để cải thiện nó (phương pháp “sao chép và tinh chỉnh”). Điều này thường xảy ra khi làm phần hậu bản và chuyển hệ (port) của các game hiện có. Hãy nghĩ về một game mà bạn thấy có tiềm năng, nhưng chưa đẩy trải nghiệm đi xa hết mức có thể; bạn sẽ làm cho nó hay hơn bằng cách nào?

- Bắt đầu với **công nghệ**, chẳng hạn như một game engine mới (đối với video game) hoặc một loại quân cờ đặc biệt (như phần đế xoay được cho các mô hình thu nhỏ). Tìm cách tận dụng nó trong một game. Bạn có những món đồ nào nằm lăn lóc quanh không gian sống của mình mà chưa bao giờ được dùng trong board game trước đây, nhưng sẽ trở thành những “mảnh ghép” game tuyệt vời?

- Bắt đầu với **chất liệu** từ các nguồn khác, chẳng hạn như mỹ thuật có sẵn hoặc các cơ chế game từng bị loại khỏi các dự án khác. Thiết kế một game để tận dụng chúng. Bạn có một bộ hồ sơ năng lực mỹ thuật (art portfolio), hoặc những bản thiết kế game cũ mà bạn chưa biến thành sản phẩm hoàn chỉnh không? Còn các tác phẩm thuộc phạm vi công cộng, chẳng hạn như nghệ thuật thời Phục Hưng thì sao? Bạn có thể thiết kế một game xoay quanh những thứ này như thế nào?

- Bắt đầu với một **cốt truyện** và sau đó thiết kế luật chơi cho phù hợp, tạo nên một game dẫn dắt bởi cốt truyện. Những loại câu chuyện nào hoạt động tốt trong game?

- Bắt đầu với **nghiên cứu thị trường**: có lẽ bạn biết rằng một nhóm nhân khẩu học nhất định đang chưa được phục vụ đầy đủ, và muốn thiết kế một game dành riêng cho họ. Hoặc có thể bạn chỉ biết rằng một thể loại nhất định đang “hot” ngay lúc này, và không có game lớn nào thuộc thể loại đó ra mắt trong một khoảng thời gian nhất định, vì vậy đây là một cơ hội. Làm thế nào để bạn biến kiến thức này thành một game chơi được?

- Kết hợp nhiều yếu tố trong số này. Ví dụ, bắt đầu đồng thời với **thẩm mỹ cốt lõi** và **cốt truyện**, bạn có thể tạo ra một game mà ở đó câu chuyện và lối chơi hoà quyện chặt chẽ với nhau.

Khi bạn nghĩ ra những ý tưởng mới cho game, bạn thường có những loại ý tưởng nào? Điểm xuất phát của bạn là gì? Điều này nói lên gì về bạn với tư cách là một nhà thiết kế, và những thể loại game bạn có khả năng tạo ra?

**Các phương pháp hình thành ý tưởng khác**

Nếu bạn đang bị mắc kẹt với chứng “bí ý tưởng thiết kế” (phiên bản thiết kế game của chứng “bí ý tưởng viết lách”), có một số chiến lược bạn sẽ thấy được nhắc đến ở nhiều nơi. Dưới đây là một vài cách:

- Lưu giữ một bộ sưu tập cố định tất cả các ý tưởng của bạn về game, cơ chế, cốt truyện và mọi thứ khác. Thỉnh thoảng hãy xem lại nó để xem có thứ gì từ nhiều năm trước mà bạn có thể sử dụng không. Bổ sung vào đó bất cứ khi nào một ý tưởng loé lên trong đầu mà bạn chưa thể dùng ngay lập tức, nhưng muốn quay lại với nó sau.

- Nghĩ về một điều gì đó ngẫu nhiên. Cố gắng tìm cách tích hợp nó vào game của bạn.

- Nghiên cứu thêm. Tìm hiểu sâu hơn về một khía cạnh nào đó của game, và nhiều khả năng bạn sẽ tìm thấy những ý tưởng mới.

- Quay về những điều cơ bản. Nghĩ về các yếu tố hình thức của game bạn. Mục tiêu của người chơi là gì? Luật chơi? Tài nguyên? Vân vân. Lưu ý rằng dù sao bạn cũng sẽ cần định nghĩa những thứ này để có được một game, vì vậy bằng cách tập trung vào từng thứ một, nó có thể gợi mở cho bạn những câu hỏi mới cần trả lời.

- Động não (brainstorming) có bài bản, một mình hoặc theo nhóm. Một số người rất tin tưởng phương pháp này, trong khi những người khác nói rằng kết quả của nó rất đáng ngờ. Điều tốt nhất tôi có thể nói là kết quả của nó cực kỳ khó đoán… giống như hầu hết các hoạt động nghiên cứu và phát triển (R&D).

- Tư duy phản biện về game. Bạn có thể có cuốn giáo trình thiết kế game này chứa đựng một phần những gì tôi đã học được qua nhiều năm, nhưng bạn nên tự viết cuốn sách của *chính mình* trong suốt cuộc đời (dù bạn có xuất bản nó hay không, ít nhất hãy giữ cho riêng mình). Khi bạn khám phá ra điều gì đó hiệu quả hoặc không hiệu quả trong một game và bạn nghĩ mình có thể xác định nguyên nhân gốc rễ như một “quy luật” (hoặc ít nhất là một nguyên tắc chỉ dẫn) của thiết kế game có thể áp dụng rộng rãi, hãy viết nó ra! Nếu bạn không biết tại sao, cũng hãy viết *điều đó* ra, và định kỳ quay lại với nó cho đến khi tìm ra câu trả lời.

- Chơi thật nhiều game! Nhưng… hãy chơi với tư cách là một *nhà thiết kế* chứ không chỉ là một người chơi. Đừng chỉ chơi để tận hưởng. Thay vào đó, hãy chơi một cách có tư duy phản biện. Tự hỏi bản thân rằng nhà thiết kế của game đã đưa ra những lựa chọn nào, tại sao bạn nghĩ những lựa chọn đó được đưa ra, và liệu chúng có hiệu quả hay không. Hãy chơi những game thuộc các thể loại bạn không thích hoặc chưa bao giờ thử, và cố gắng tìm hiểu xem tại sao người khác lại thấy chúng vui. Ngoài ra, đọc các sách hướng dẫn mẹo chơi (hint guides) đã xuất bản cũng rất hữu ích — về cơ bản chúng là những tài liệu thiết kế được trau chuốt, trình bày chi tiết toàn bộ các hệ thống của một game!

- Và cuối cùng, hãy thực hành. Bắt tay vào làm các dự án của riêng bạn. Bạn càng làm nhiều game, bạn sẽ càng giỏi làm game hơn… giống như bất kỳ loại hình nghệ thuật nào khác.

Chương này được chuyển thể từ [Level 4](https://gamedesignconcepts.wordpress.com/2009/07/09/level-4-the-early-stages-of-the-design-process/) của khoá học *Game Design Concepts* của Ian Schreiber.

# Công cụ thiết kế trừu tượng hình thức

Trong bài viết trên Gamasutra mang tên *[Formal Abstract Design Tools](https://www.gamasutra.com/view/feature/131764/formal_abstract_design_tools.php)*, Doug Church ủng hộ việc tạo ra một bộ công cụ thiết kế để làm game. Đầu tiên, ông đề cập đến ba khía cạnh của game rất đáng để đưa vào hộp công cụ thiết kế của chúng ta:

- **Ý định của người chơi** (Player intention) được định nghĩa là khả năng người chơi tự vạch ra và thực hiện các kế hoạch cũng như mục tiêu của riêng họ. Chúng ta sẽ quay lại vấn đề này ở phần sau của tài liệu, nhưng hiện tại chỉ cần nhận ra rằng trong nhiều game, việc cho phép người chơi hình thành một kế hoạch hành động có thể rất quan trọng.

- **Hệ quả có thể nhận biết** (Perceivable consequence) được định nghĩa trong bài đọc là phản ứng rõ ràng của game đối với hành động của người chơi. Sự rõ ràng là yếu tố then chốt ở đây: nếu game có phản ứng nhưng bạn không biết trạng thái game đã thay đổi như thế nào, thì bạn có thể gặp khó khăn trong việc liên kết hành động của mình với hệ quả của những hành động đó. “Hệ quả có thể nhận biết” được biết đến rộng rãi hơn qua một cái tên phổ biến: **phản hồi**.

- **Câu chuyện** (Story) là mạch tự sự của game. Lưu ý rằng một game có thể chứa hai loại câu chuyện khác nhau: câu chuyện “cài cắm sẵn” (embedded — do nhà thiết kế tạo ra) và câu chuyện “tự nảy sinh” (emergent — do người chơi tạo ra). Câu chuyện tự nảy sinh xảy ra, chẳng hạn, khi bạn kể cho bạn bè nghe về một ván game bạn vừa chơi gần đây và những gì đã diễn ra với bạn trong lúc chơi: “Tớ đã chiếm trọn cả châu Phi, nhưng mãi không tài nào đuổi được người chơi Xanh dương ra khỏi Zaire.” Câu chuyện cài cắm sẵn là thứ chúng ta thường nghĩ đến như là “cốt truyện” của game: “Bạn vào vai một hiệp sĩ dũng cảm dấn thân vào lâu đài của một tên phù thuỷ độc ác.” Luận điểm của Church là câu chuyện *cài cắm sẵn* cạnh tranh trực tiếp với ý định và hệ quả — nghĩa là, game càng đi “theo đường ray định sẵn” (on rails), người chơi càng ít có khả năng tác động đến kết cục. Phát biểu này là một cách diễn đạt rõ ràng hơn cho điều Costikyan muốn nói trong “I Have No Words” khi ông khẳng định rằng game không phải là những câu chuyện.

Dưới đây là một ví dụ về lý do tại sao ý định của người chơi và hệ quả có thể nhận biết lại quan trọng. Hãy xem xét tình huống này: bạn đang chơi một game bắn súng góc nhìn thứ nhất. Bạn đi tới một bức tường có gắn công tắc. Bạn gạt công tắc. Chẳng có gì xảy ra cả. Chà, thực ra thì *có* chuyện gì đó đã xảy ra, nhưng game không cho bạn bất kỳ dấu hiệu nào cho thấy *điều gì* đã xảy ra. Có thể một cánh cửa ở đâu đó khác trong màn chơi đã mở. Có thể bạn vừa thả một bầy quái vật vào khu vực này, và bạn sẽ đụng độ chúng ngay khi bước ra khỏi căn phòng hiện tại. Có thể có một loạt công tắc, và tất cả chúng phải ở *đúng tổ hợp* bật và tắt (hoặc phải được kích hoạt theo đúng thứ tự) để mở ra lối đi tới cửa thoát màn chơi. Nhưng bạn chẳng có cách nào để biết, và thế là bạn cảm thấy bực bội vì giờ đây mình phải lục soát kỹ lưỡng mọi ngóc ngách từng đi qua… chỉ để xem cái công tắc đó có tác dụng gì không.

Bạn có thể khắc phục điều này bằng cách nào? Hãy bổ sung phản hồi tốt hơn. Một cách là cung cấp bản đồ cho người chơi, và hiển thị cho họ một vị trí trên bản đồ khi công tắc được gạt. Hoặc chiếu một đoạn phim cắt cảnh ngắn cho thấy một cánh cửa đang mở ra ở đâu đó. Tôi chắc rằng bạn cũng có thể nghĩ ra nhiều phương pháp khác nữa.

Ở một khía cạnh khác, Church cũng đính kèm một ghi chú thú vị ở cuối bài viết về việc ông coi trọng giai đoạn thử nghiệm beta như thế nào, và một nửa số độc giả của ông thấy hai trang đầu hơi chậm, vì vậy hãy bắt đầu đọc từ trang 3 nếu bạn thuộc nhóm một nửa đó. Đây chính là một ví dụ về việc **lặp** trong quá trình thiết kế bài tiểu luận này, đúng theo kiểu mà chúng ta đã bàn luận.

Ghi chú này có lẽ mang một phần ý đùa vui, nhưng hãy cứ nhìn nhận nó theo nghĩa đen. Có một vấn đề nhỏ với cách khắc phục này: bạn không hề nhìn thấy dòng ghi chú đó cho đến khi bạn đã đọc hết từ đầu đến cuối bài viết, và lúc đó thì đã quá muộn để làm gì rồi. Nếu Church thực hiện lặp trên thiết kế của mình lần thứ hai, bạn sẽ gợi ý ông ấy nên làm gì?

Chương này được chuyển thể từ [Level 3](https://gamedesignconcepts.wordpress.com/2009/07/06/level-3-formal-elements-of-games/) của khoá học *Game Design Concepts* của Ian Schreiber.

# Quy trình thiết kế: Làm bản mẫu

Hãy nhớ rằng, bạn càng có thể lặp nhiều lần trên ý tưởng của mình, game hoàn thiện sẽ càng hay. Một khi bạn đã có một ý tưởng cơ bản, bước tiếp theo là đưa nó vào dạng chơi được càng nhanh và càng rẻ càng tốt. Điều đó sẽ giúp bạn có tối đa thời gian để playtest và lặp.

Như đã đề cập lần trước, việc lặp là quan trọng nhất đối với những phần trong game của bạn có **rủi ro thiết kế** cao. Đối với các game “sao chép và tinh chỉnh”, nơi bạn chủ yếu lấy lối chơi từ một game sẵn có, việc làm mẫu nhanh ít quan trọng hơn. Điều này không có nghĩa là các game “nhái” không hưởng lợi từ việc lặp, mà đơn giản là bạn nên sử dụng nó một cách có chọn lọc ở những khu vực mà bạn *thực sự* đổi mới.

**Các “quy luật” của việc làm bản mẫu**

Hãy nhớ rằng toàn bộ mục đích của việc làm bản mẫu là tối đa hoá số lượng chu kỳ lặp. Hệ quả tất yếu: hãy làm mọi thứ có thể để giảm thời gian cần thiết cho mỗi lần lặp. Giờ đây, hãy xem xét việc mỗi chu kỳ lặp thường bao gồm bốn bước: thiết kế, làm bản mẫu, playtest và đánh giá. Trong số các bước này, bạn có thể tiết kiệm thời gian ở đâu?

- Bạn không thể thực sự rút ngắn thời gian thiết kế luật chơi của game mà không làm tổn hại đến mục tiêu của mình. Bạn không thể hối thúc sự sáng tạo.

- Bạn *có thể* giảm thời gian dành cho việc playtest bằng cách lên lịch hiệu quả và thiết kế các buổi playtest nhằm thu được lượng thông tin tối đa trong thời gian chơi tối thiểu… nhưng việc này có một giới hạn tự nhiên, và vượt qua một ngưỡng nhất định, bạn không thể chơi lướt qua game một cách vội vã được.

- Bước đánh giá không mất nhiều thời gian lắm; bạn chỉ đưa ra một quyết định có/không đơn giản xem game đã “xong” hay “đủ tốt” chưa dựa trên kết quả playtest. Chẳng thu được lợi ích gì nhiều nếu cố đẩy nhanh bước này thêm nữa.

- Vậy thì, chỉ còn lại việc giảm thời gian tạo ra một bản mẫu.

Một số điều cần ghi nhớ khi xây dựng một bản mẫu chơi được:

- Làm nó càng nhanh càng tốt. Cắt bớt công đoạn rườm rà. Làm nó xấu xí và rẻ tiền nhất có thể miễn là vẫn dùng được.

- Tối thiểu hoá những gì bạn cần xây dựng. Chỉ làm những gì tuyệt đối cần thiết để đánh giá game của bạn. Nếu bạn đang cố thử nghiệm một hệ thống chiến đấu mới, bạn không cần phải xây dựng toàn bộ hệ thống khám phá bản đồ. Nếu bạn đang làm một game thẻ bài, việc viết tay lên thẻ ghi chú (index cards) nhanh hơn nhiều so với việc gõ mọi thứ vào Powerpoint, in lên giấy bìa dày và cắt thủ công toàn bộ. Có thời điểm và nơi chốn thích hợp để làm ra những thành phần đẹp mắt, và giai đoạn đầu của thiết kế game **không phải** là thời điểm hay nơi chốn đó.

- Làm cho bản mẫu của bạn dễ thay đổi. Bạn **chắc chắn sẽ** tìm thấy vấn đề khi playtest, vì vậy hãy làm cho nó dễ điều chỉnh ngay tại chỗ.

Tất cả những nguyên tắc chỉ dẫn này đều đẩy các nhà thiết kế về một hướng tất yếu…

**Làm bản mẫu trên giấy**

Bạn có thể gọi nó là bản mẫu “giấy” hay “bìa cứng” hay “phi kỹ thuật số” hay “analog” hay bất cứ tên gọi nào khác, nhưng ý tưởng cốt lõi là có một game vật lý trên bàn chơi được mà không cần máy tính (hoặc ít nhất là không cần viết mã lập trình). Lập trình rất tuyệt vời và mạnh mẽ nhưng nó cũng chậm chạp và tốn kém so với bản mẫu trên giấy. Dưới đây là một số ưu điểm của việc làm bản mẫu trên giấy:

- Nó rẻ. Hầu hết các hệ thống có thể được làm mẫu chỉ với một cây bút chì và vài tờ giấy, mặc dù tôi sẽ đưa ra gợi ý về các thành phần khác cho những bạn có chút kinh phí để chi tiêu.

- Nó nhanh. Bạn không phải loay hoay với việc lập trình, bố cục hay đồ hoạ. Chỉ cần viết vài chữ lên một mẩu giấy nháp.

- Nó dễ thay đổi. Không thích một con số nào đó của bạn? Tẩy nó đi và viết vào một số mới.

- Không có cảm giác tội lỗi khi vứt bỏ nó. Bạn nảy ra một ý tưởng không hiệu quả? Ôi dào, bạn mất hẳn nửa tiếng đồng hồ. Chuyện nhỏ. Nó giống như việc vẽ người que vậy: nếu nỗ lực vẽ người que đầu tiên của bạn không ổn, nó cũng chỉ mất của bạn vài giây, nên cứ gạch bỏ và thử lại.

- Giấy có thể được dùng để mô hình hoá hầu hết các hệ thống lối chơi. Đúng vậy, kể cả hầu hết những hệ thống mà ta thường mặc định là đặc thù riêng của video game.

- Bằng cách tạo ra thứ gì đó *chơi được*, bạn buộc phải thực sự **thiết kế các hệ thống**. Không còn kiểu nói suông qua loa kiểu “game này sẽ có 50 lá bài chưa xác định”. Bạn phải thực sự làm công việc của một nhà thiết kế game, và thiết kế ra game!

**Hạn chế của bản mẫu trên giấy**

Bản mẫu trên giấy thực sự có một số hạn chế mà bạn nên lưu ý:

- Chúng không phải lúc nào cũng xử lý được các cơ chế đòi hỏi “phản xạ nhanh” (dựa trên sự khéo léo hoặc căn thời gian chuẩn xác)… mặc dù cần lưu ý rằng có rất nhiều game phi kỹ thuật số dựa trên sự khéo léo. Hãy xem xét sự tương đồng và khác biệt giữa dòng video game *[Street Fighter](http://en.wikipedia.org/wiki/Street_Fighter_2)* và game đấu bài thời gian thực *[Brawl](http://en.wikipedia.org/wiki/Brawl_(game))* của James Ernest. Một số thứ chuyển thể rất mượt… những thứ khác thì không hẳn.

- Thông tin bị ẩn đối với cả hai người chơi nhưng vẫn đòi hỏi việc ghi chép theo dõi, chẳng hạn như cơ chế “Sương mù chiến tranh” (Fog of War) phổ biến trong các video game Chiến thuật Thời gian thực. Một lần nữa, lưu ý rằng đôi khi điều này có thể được giải quyết bằng đường vòng — trò chơi trẻ em kinh điển *Battleship* có cơ chế “giống sương mù chiến tranh”, và board game *Clue* có thông tin được giấu kín khỏi tất cả người chơi.

- Các phép tính cực kỳ phức tạp sẽ rất tẻ nhạt khi làm trên giấy, và những hệ thống sử dụng chúng có thể phù hợp hơn để “làm bản mẫu” trong một phần mềm bảng tính như *Excel*. Tuy nhiên, nếu các hệ thống phức tạp đó là một phần cốt lõi và bắt buộc của game, đó có thể là dấu hiệu cho thấy “máy tính đang vui hơn người chơi” (trích lời Sid Meier), và có lẽ việc đơn giản hoá bớt sẽ giúp game dễ tiếp cận hơn.

- Những thứ “đã mắt” như mỹ thuật và hoạt hoạ chất lượng cao rõ ràng không dễ làm mẫu bằng hình vẽ người que và thẻ bài viết tay. Nhưng mặt khác, những thứ này không phải là một phần của cơ chế game. Nếu game của bạn dựa dẫm vào hình ảnh thay vì hệ thống, đó là dấu hiệu cho thấy bạn chưa làm đủ tốt vai trò của một nhà thiết kế hệ thống.

- Bản mẫu trên giấy không thực sự phù hợp để kiểm thử giao diện người dùng (UI) của một video game. Giao diện máy tính mang tính động, trong khi giấy thì tĩnh. Bạn có thể hình dung sơ bộ về bố cục trực quan qua vài bản phác thảo trên giấy, nhưng để biết nó thực sự được sử dụng trên máy tính như thế nào, bạn sẽ cần một bản mẫu kỹ thuật số.

Như bạn có thể thấy, ưu điểm của việc làm bản mẫu trên giấy mang tính tổng quát rộng rãi còn hạn chế của nó chỉ mang tính đặc thù, vì vậy khả năng làm mẫu trên giấy là một kỹ năng quan trọng mà bất kỳ nhà thiết kế game nào cũng cần trau dồi, dù họ làm việc trong mảng video game, board game hay bất kỳ thể loại nào ở giữa.

**Làm bản mẫu cho các hệ thống thời gian thực**

Đối với một game theo lượt như *Battleship*, một bản mẫu phi kỹ thuật số khá dễ để lắp ghép. Vậy nếu bạn muốn làm bản mẫu cho một video game Bắn súng Góc nhìn thứ nhất như *Halo* thì sao? Có bất kỳ cách *khả thi* nào để làm điều đó trên giấy không, khi mà phần lớn thời gian trong game là chạy quanh và bắn phá theo thời gian thực? Câu trả lời là có, hoàn toàn được. Dưới đây là một vài gợi ý:

- Một “lượt” của board game tương đương với một khoảng thời gian nhất định (chẳng hạn 3 giây) của lối chơi thời gian thực.

- Đối với các cơ chế “phản xạ nhanh” như né đòn và độ chính xác vốn đòi hỏi căn thời gian chuẩn xác, người chơi sẽ thành công hoặc thất bại dựa trên độ khó của hành động và kỹ năng của người chơi. Điều này có thể được mô hình hoá bằng một lượt tung xúc xắc ngẫu nhiên. Lưu ý rằng mặc dù hệ thống của video game hoàn toàn không ngẫu nhiên chút nào, nó vẫn có thể coi như ngẫu nhiên dưới góc nhìn của *đối thủ*: nếu tôi bắn bạn và bạn né thành công hoặc thất bại, tôi chẳng có quyền kiểm soát gì đối với việc đó cả.

- Nhiều game thời gian thực diễn ra trên một bản đồ 3D mở không chia thành các “ô”. Điều này không ngăn cản bạn tạo ra một bàn cờ có chia ô để thay thế.

**Một lưu ý ngắn về các loại lưới (Grids)**

Có nhiều cách để tạo ra một bàn cờ, nhưng dưới đây là ba cách phổ biến giúp bạn bắt đầu:

- Chia nhỏ thành lưới ô vuông. Lưới ô vuông dễ điều hướng và quen thuộc với hầu hết người chơi, nên chúng sẽ không làm nản lòng những người chơi phổ thông như một số phương pháp khác. Đối với các bàn cờ có nhiều chướng ngại vật và thử thách di chuyển, lưới ô vuông là lựa chọn lý tưởng vì rất dễ chặn một lối đi: chỉ một ô vuông không thể đi qua cũng buộc bạn phải đi vòng một quãng khá xa để sang phía bên kia. Nhược điểm của ô vuông là bạn chắc chắn sẽ đụng phải vấn đề về di chuyển đường chéo: đi chéo được tính là một ô hay hai ô? Một ô thì cảm giác quá nhanh; hai ô thì cảm giác quá chậm. (Giá trị thực tế là căn bậc hai của 2, tức khoảng 1,4 ô… nhưng nếu bạn đang làm việc với các giá trị số nguyên thì rõ ràng con số này không dùng được.)

- Chia nhỏ thành lưới lục giác (hexes). Lưới lục giác có một số đặc tính toán học rất đẹp, ở chỗ một mục tiêu cách xa 3 ô lục giác thì *luôn* cách đúng bấy nhiêu ô, bất kể bạn chọn con đường nào trong số nhiều lối đi; điều này giải quyết được vấn đề “di chuyển theo đường chéo nhanh cỡ nào” của lưới ô vuông. Về mặt hạn chế, bàn cờ lục giác khiến việc đi vòng qua chướng ngại vật trở nên dễ dàng hơn nhiều, nên sự di chuyển ít bị gò bó hơn. Điều này có thể đáng mong muốn hoặc không, tuỳ thuộc vào bản chất game của bạn. Ngoài ra, lưới lục giác trông khá “hàn lâm/mọt sách” (geeky) và có khả năng làm nản lòng những người chơi chưa có nhiều kinh nghiệm với phong cách chơi này.

- Không gian mở, không bàn cờ. Thay vào đó, hãy dùng thước dây và di chuyển các quân cờ của bạn một số inch (hoặc centimet, hay đơn vị gì tuỳ ý) nhất định mỗi lượt. Cách này mang lại sự di chuyển mượt mà và chính xác nhất, mặc dù nó có nhiều nhược điểm tương tự như bản đồ lục giác, và cũng dễ bị ảnh hưởng nếu ai đó vô tình chạm vào bàn làm các quân cờ xê dịch khỏi vị trí ban đầu.

**Thêm tính năng so với Giữ cho đơn giản**

Nhiều bản mẫu giai đoạn đầu rất dễ làm người ta nôn nóng muốn nhồi nhét thêm các tính năng phụ, chẳng hạn như máu, đạn dược và nhiều loại tài nguyên khác. Tại sao không bắt đầu với tất cả các hệ thống phụ này đã được đặt sẵn vào vị trí, thay vì chỉ bắt đầu với hệ thống cốt lõi đơn giản? Có một vài lý do để bắt đầu với một bộ luật chơi cốt lõi đơn giản rồi mới thêm dần từng luật một, thay vì cố gắng thiết kế toàn bộ game trong một nỗ lực lớn duy nhất:

- Nếu các luật chơi cốt lõi, cơ bản không hoạt động, thì việc chồng thêm các luật phụ lên trên nhìn chung cũng sẽ không làm nó hoạt động được. Hãy làm cho phần cơ bản vận hành trơn tru trước đã, *trước khi* bạn bắt đầu thêm sự phức tạp.

- Thực tế là, nếu bạn xây dựng các luật phụ trên một nền móng không vững chắc, những vấn đề thực sự nằm bên dưới thiết kế của bạn có thể bị che khuất! Có thể bạn *cảm thấy* có gì đó sai sai, nhưng nếu có quá nhiều hệ thống, tài nguyên và vật thể trong game, sẽ rất khó để phân biệt liệu bạn đang gặp vấn đề với cơ chế cốt lõi, hay sự cân bằng của một tài nguyên cụ thể, hay thiết kế bản đồ, hay một thứ gì khác.

Ở giai đoạn đầu của quy trình thiết kế, nhìn chung tốt hơn là giữ mọi thứ càng đơn giản càng tốt. Đối với mỗi luật chơi, cơ chế, vật thể hoặc tài nguyên mà bạn muốn đưa vào, hãy tự hỏi: thứ này có *thực sự* cần thiết *ngay lúc này* không? Ở thời điểm này, hãy để sự lười biếng lấn át sự sáng tạo của bạn. Thêm một thứ gì đó vào thiết kế dễ hơn nhiều so với việc loại bỏ nó đi, vì vậy hãy chỉ thêm mức tối thiểu có thể để có được một game vận hành và chơi được.

Nếu bạn gặp khó khăn với việc này, hãy thử viết ra một danh sách tất cả các ý tưởng bạn có và muốn đưa vào game, sau đó gạch bỏ càng nhiều càng tốt. Tự hỏi xem những mục còn lại trong danh sách có tạo thành một game hoàn chỉnh, chơi được hay không. Nếu có, hãy cố gắng gạch bỏ thêm nữa, cho đến khi bạn hoàn toàn không thể gạch thêm được nữa.

Việc chia sẻ ý tưởng của bạn với một nhà thiết kế khác — người không có sự gắn bó cá nhân và tình cảm với ý tưởng cưng của bạn — cũng có thể giúp ích. Hãy mời họ thẳng tay quyết định xem luật chơi nào của bạn có thể vứt bỏ. Trong khuôn khổ khoá học này, bạn có thể đề nghị trao đổi với bất kỳ đồng nghiệp nào ở gần bạn: bạn xem bản mẫu của tôi, tôi sẽ xem bản mẫu của bạn!

**Tiến về phía trước**

Một khi bạn đã có lối chơi cốt lõi và nó *hoạt động*, lúc đó bạn có thể thêm các tính năng mới. Cám dỗ ở thời điểm này là thêm vào tất cả mọi thứ bạn từng nghĩ ra ban đầu. Hãy cưỡng lại cám dỗ này. Thay vào đó, hãy thêm *một* tính năng mới, và playtest lại cho đến khi tính năng mới đó hoạt động ổn, hoặc bạn quyết định rằng nó không hiệu quả và cần phải loại bỏ.

Tại sao không thêm tất cả cùng một lúc? Bởi vì mỗi thứ mới bạn thêm vào đều có thể tiềm ẩn vài vấn đề. Nếu bạn chỉ thêm một luật mới và một hệ thống trọng yếu của game bị hỏng trong lúc playtest, bạn biết *chính xác* vấn đề nằm ở đâu, vì bạn chỉ thay đổi một thứ duy nhất. Nếu bạn thêm mười luật mới và có thứ gì đó bị hỏng, sẽ khó hơn nhiều để khoanh vùng xem luật nào (hoặc tổ hợp luật nào) đã gây ra vấn đề. Nhân tiện, phần này khá giống với lập trình: nếu bạn viết mã theo từng đoạn nhỏ rồi kiểm thử đơn vị (unit test), việc tìm lỗi sẽ dễ hơn nhiều so với việc viết mười nghìn dòng mã giữa các lần kiểm thử.

Đúng vậy, việc này rất tẻ nhạt. Bạn phải playtest, rồi sửa một luật, rồi playtest lại, rồi sửa một luật khác, và cứ làm như vậy hàng chục (thậm chí hàng trăm) lần. Vài buổi playtest đầu tiên thì vui đấy, nhưng bạn sẽ nhanh chóng phát ngán toàn bộ công việc này. Đây là một phần của quy trình thiết kế. Đôi khi, thiết kế game là một công việc vất vả và chẳng mấy vui vẻ. Đây là điều bạn cần chấp nhận nếu có khát vọng trở thành một nhà thiết kế chuyên nghiệp. Chỉ cần nhớ rằng mục đích của việc này là tạo ra một game *thực sự* vui, và nếu nó chưa đạt đến mức đó, thì đó chính là động lực để bạn thay đổi điều gì đó và playtest lại cho đến khi chạm tới mục tiêu.

Chương này được chuyển thể từ [Level 4](https://gamedesignconcepts.wordpress.com/2009/07/09/level-4-the-early-stages-of-the-design-process/) của khoá học *Game Design Concepts* của Ian Schreiber.



# Quy trình thiết kế: Playtest

Từ “playtest”, cũng giống như từ “game”, bị lạm dụng quá mức và có thể mang những ý nghĩa khác nhau đối với những người khác nhau. Nhìn chung, thuật ngữ này bao trùm bất kỳ hoạt động nào mà bạn đang chơi một game đang trong quá trình phát triển nhằm mục đích cải thiện nó. Nhưng các buổi playtest khác nhau có thể có những mục tiêu khác nhau, và điều quan trọng là bạn phải biết mục tiêu của mình là gì trước khi bắt tay vào làm bất cứ điều gì.

Các khái niệm trong phần mô tả những loại hình playtest khác nhau dưới đây quan trọng hơn nhiều so với tên gọi của chúng.

*Kiểm thử lỗi (hay Đảm bảo chất lượng - QA)*

Mục đích của QA là tìm ra các sai sót trong cách vận hành của game so với thiết kế của nó. Yếu tố “vui” không nằm trong phương trình này. Nếu nhà thiết kế nói rằng game phải làm điều A nhưng thực tế nó lại làm điều B (ngay cả khi điều B mà game *đang* làm có thể vượt trội hơn), thì đó vẫn là một lỗi cần được xác định.

Thông thường, chúng ta nghĩ kiểm thử lỗi là việc dành riêng cho video game. Board game cũng có một loại kiểm thử tương ứng, trong đó mục đích là tìm ra các lỗ hổng trong luật chơi và những ngõ cụt trong lối chơi – những khoảng trống trong game mà nhà thiết kế chưa lường tới.

*Kiểm thử nhóm tiêu điểm (Focus Testing)*

Trong một buổi kiểm thử nhóm tiêu điểm, bạn tập hợp những người chơi thuộc nhóm nhân khẩu học của đối tượng mục tiêu nhằm xác định xem game đáp ứng nhu cầu của họ tốt đến mức nào. Việc này thường được thực hiện cho mục đích tiếp thị, nhưng nếu có sự tham gia của các nhà thiết kế game, nó cũng có thể giúp làm cho game trở nên thú vị hơn đối với nhóm nhân khẩu học cụ thể đó.

*Kiểm thử tính khả dụng (Usability Testing)*

Trong một buổi kiểm thử tính khả dụng, người chơi được giao những nhiệm vụ cụ thể cần hoàn thành nhằm xem liệu họ có hiểu cách điều khiển game hay không. Việc này được thực hiện thường xuyên trong ngành công nghiệp phần mềm nói chung để đảm bảo một phần mềm dễ học và dễ sử dụng. Video game cũng có thể tận dụng phương pháp này, và kết quả từ một buổi kiểm thử tính khả dụng có thể dùng để thay đổi cơ chế điều khiển hoặc chỉnh sửa các màn chơi đầu tiên nhằm hướng dẫn cách điều khiển hiệu quả hơn.

Trong board game, tính khả dụng còn quan trọng gấp đôi, vì không có máy tính nào phản hồi thao tác của người chơi giúp bạn cả. Nếu bạn hiểu nhầm cách hoạt động của nhà cửa trong *Monopoly* và đặt chúng lên các ô Khí vận (Community Chest), trò chơi sẽ không ngăn bạn lại. Bằng cách quan sát những người chơi đang cố gắng chơi thử game của bạn, bạn có thể học được rất nhiều về cách thiết kế các mảnh ghép khác nhau của game sao cho chúng dễ dùng và trực quan.

*Kiểm thử cân bằng (Balance Testing)*

Một game thú vị có thể nhanh chóng trở nên nhàm chán nếu tồn tại một dạng khai thác lỗ hổng lối chơi (exploit) nào đó cho phép người chơi bỏ qua hầu hết các lựa chọn thú vị trong game. Nếu chỉ có duy nhất một chiến thuật có thể giành chiến thắng và cuộc chơi chỉ là chuyện xem người chơi nào tuân theo chiến thuật đó tốt nhất, thì game sẽ không hấp dẫn bằng việc có nhiều con đường dẫn đến chiến thắng. Tương tự, nếu một người chơi có lợi thế rõ rệt hơn những người khác, việc nhận diện điều đó là rất quan trọng để người chơi không cảm thấy game thiếu công bằng. Mục đích của loại kiểm thử này là xác định sự mất cân bằng trong game để nhà thiết kế có thể khắc phục chúng.

*Kiểm thử độ vui (Fun Testing)*

Một game có thể dễ sử dụng, cân bằng và vận hành trơn tru nhưng vẫn kém hấp dẫn. Cái “yếu tố vui” khó nắm bắt đó có thể khó để thiết kế một cách có chủ đích, nhưng khi mọi người chơi game thì việc họ có đang vui hay không lại khá rõ ràng. Một số khía cạnh của game có thể vui hơn những khía cạnh khác, vì vậy việc tìm ra những phần nào của game cần được giữ nguyên… chứ không chỉ những phần cần thay đổi cũng rất quan trọng.

Tất cả các hình thức kiểm thử này đều có một số điểm chung. Các thực hành tốt nhất cũng tương tự nhau nếu không muốn nói là giống hệt. Tất cả đều quan trọng đối với sự thành công của một dự án. Vậy tại sao phải phân biệt chúng?

Lý do là vì mỗi loại hình phù hợp với những giai đoạn hoàn thiện khác nhau của một dự án. Mỗi loại kiểm thử có những mục tiêu khác nhau, và bạn cần biết mục tiêu của mình là gì trước khi có thể đạt được nó.

**Trình tự tác động**

Khi nào bạn nên thực hiện loại playtest nào? Bạn thực hiện chúng theo trình tự nào? Phần lớn phụ thuộc vào dự án cụ thể của bạn, nên một phần việc này sẽ tuỳ thuộc vào phán đoán của bạn với tư cách là nhà thiết kế. Tuy nhiên, vẫn có một số nguyên tắc chỉ dẫn.

- Rất sớm trong dự án, bạn cần đảm bảo dự án của mình sẽ đáp ứng được các mục tiêu thiết kế (thường thì “mục tiêu thiết kế” là làm ra một game chơi vui). Việc kiểm thử độ vui là cần thiết để đảm bảo bạn không tốn nhiều thời gian xây dựng trên một nền móng sai lầm. Nếu bạn đang làm một game cho một thị trường cụ thể, kiểm thử nhóm tiêu điểm cũng có thể được thực hiện ở giai đoạn đầu, đơn giản là để hỏi đối tượng mục tiêu xem một game với ý tưởng cụ thể như vậy có nghe hấp dẫn với họ chút nào không.

- Một khi bạn biết mình đã nắm được thứ gì đó giá trị, bạn cần củng cố các cơ chế. Thiết kế toàn bộ game, đảm bảo mọi chi tiết đều được chăm chút. Kiểm thử để tìm “lỗi”. (Lưu ý rằng kiểm thử lỗi trong các dự án phần mềm thường được thực hiện liên tục xuyên suốt dự án, tăng dần cường độ về cuối. Tuy nhiên, các game phi kỹ thuật số dễ “gỡ lỗi” hơn, và một “lỗi” có thể làm gián đoạn ngay lập tức một buổi playtest, vì vậy việc có một bộ luật chơi hoàn chỉnh ngay từ đầu quy trình là rất quan trọng đối với chúng ta.)

- Một khi game đã vui và thiết kế đã hoàn chỉnh, hãy chuyển dần từ kiểm thử độ vui sang kiểm thử cân bằng game. Đảm bảo rằng mọi giá trị số học và năng lực của người chơi đều nằm ở mức bạn mong muốn.

- Khi game đã vận hành ổn định và cân bằng, ở giai đoạn cuối, bạn sẽ muốn nghĩ nhiều hơn về tính khả dụng của game. Khi thay đổi tính khả dụng, bạn không thay đổi bất kỳ cơ chế nào, mà chỉ thay đổi cách các cơ chế đó được trình bày trực quan cho người chơi. Đây là một bước quan trọng nhưng thường bị bỏ qua. Nếu bạn từng gặp một game mà bạn chỉ có thể học cách chơi thông qua việc được người chơi khác chỉ dẫn (thay vì tự đọc luật chơi), đó chính là kiểu thất bại về tính khả dụng mà bạn muốn tránh trong các dự án của mình. Bạn cũng có thể thực hiện thêm kiểm thử nhóm tiêu điểm vào thời điểm này, để đảm bảo chủ đề và các yếu tố hình ảnh của game thu hút được đối tượng mục tiêu.

Hãy nhớ rằng, đây chỉ là những nguyên tắc chỉ dẫn. Ví dụ, nếu việc game của bạn được đón nhận nồng nhiệt bởi một nhóm nhân khẩu học cụ thể là cực kỳ quan trọng, bạn có thể phải thực hiện kiểm thử nhóm tiêu điểm xuyên suốt mọi giai đoạn của dự án. Đừng để trình tự này trở thành ông chủ sai khiến bạn.

**Các nhóm người playtest khác nhau**

Cũng như có nhiều loại kiểm thử khác nhau, có nhiều nhóm người kiểm thử khác nhau. Mỗi nhóm người kiểm thử có điểm mạnh và điểm yếu riêng, và một số nhóm quan trọng đối với một vài loại kiểm thử nhất định hơn những nhóm khác.

- Chính bản thân bạn. Bạn là người playtest giá trị nhất của chính mình. Đừng quên khả năng tự mình chơi thử game của bạn. Bạn hiểu game của mình hơn bất kỳ ai.

- Các nhà thiết kế game khác. Nếu bạn đủ may mắn để quen biết cá nhân một vài nhà thiết kế game giỏi khác, bạn có thể thực hiện những buổi kiểm thử cực kỳ hữu ích thông qua họ. Họ có khả năng phân tích game của bạn một cách phản biện và đề xuất các giải pháp thiết kế. (Nếu bạn không quen nhà thiết kế chuyên nghiệp nào, có lẽ ít nhất bạn cũng có thể kết nối với những học viên khác trong khoá học này.)

- Bạn bè thân thiết, gia đình và người tâm giao. Những người thân cận sẵn lòng dành thời gian để kiểm thử game của bạn rất hữu ích. Họ dễ tiếp cận và có thể thu xếp thời gian như một sự giúp đỡ dành cho bạn. Hãy trân trọng họ, và đừng lạm dụng lòng tốt của họ. Lưu ý rằng những người này có thể không rơi vào bất kỳ nhóm nào khác, nên dù họ rất tốt cho các buổi kiểm thử giai đoạn đầu, họ có thể không phù hợp cho các buổi kiểm thử chuyên sâu hơn về lỗi hoặc cân bằng vì họ có thể không biết phải tìm kiếm điều gì.

- Game thủ giàu kinh nghiệm. Những người chơi game lão luyện rất giỏi trong việc tìm ra các lỗ hổng khai thác và chiến thuật áp đảo trong game, và rất phù hợp cho việc kiểm thử cân bằng.

- Người lạ hoàn toàn. Những người thuộc đối tượng mục tiêu của bạn rất phù hợp cho kiểm thử nhóm tiêu điểm và kiểm thử tính khả dụng, và họ tuyệt đối thiết yếu khi kiểm thử độ vui. Tuy nhiên, việc tìm kiếm họ có thể hơi khó khăn, bởi phần lớn chúng ta không có bản tính tự nhiên là cứ bước tới chỗ một người chưa từng gặp mặt và nhờ họ chơi thử một game.

**Trình tự mức độ thân quen**

Nhìn chung, bạn sẽ muốn đi qua các nhóm người kiểm thử theo trình tự từ thân quen đến ít thân quen hơn. Hãy kiểm thử với chính mình trước, sau đó với bạn bè thân thiết, rồi đến những người quen hữu ích (vì họ là nhà thiết kế, game thủ, hoặc thuộc thị trường mục tiêu), và cuối cùng là với người lạ.

Nếu bạn cho người khác xem tác phẩm của mình quá sớm, nhiều khả năng nó vẫn đang ở trạng thái quá thô sơ với vô số lỗi thiết kế và lỗ hổng trong luật chơi, điều này sẽ làm lãng phí thời gian và gây ức chế cho họ, mà bạn thì muốn đối xử với những người playtest của mình tốt hơn thế. Ngoài ra, nếu bạn bắt đầu playtest với người lạ quá sớm trong quy trình, bạn có thể không nhận được phản hồi hữu ích – chẳng hạn, nếu bản mẫu game của bạn đang ở trạng thái thô với đồ hoạ và thành phần sơ sài, những người playtest có thể bận nhận xét về chất lượng tồi tệ của các quân cờ đến mức không thể tập trung vào lối chơi.

Đến đây, bạn có thể bị cám dỗ việc tự mình làm *tất cả* các buổi playtest, để không phải phụ thuộc vào người khác hay phải theo dõi lịch trình của họ. Trên thực tế, nhà thiết kế rồi sẽ trở nên quá gắn bó với dự án của chính mình và *quá* quen thuộc với các hệ thống của game đến mức có thể bỏ sót một số lỗi rất hiển nhiên. Nếu bạn giữ nguyên một nhóm người playtest đủ lâu, họ cũng sẽ mắc phải vấn đề tương tự. Bạn cần liên tục đưa những đôi mắt mới mẻ vào nhìn nhận game của mình xuyên suốt dự án.

Chương này được chuyển thể từ [Level 12](https://gamedesignconcepts.wordpress.com/2009/08/06/level-12-solo-testing/) của khoá học *Game Design Concepts* của Ian Schreiber.

# Quy trình thiết kế: Bàn thêm về playtest

Trong giai đoạn đầu của việc playtest, khi bạn đang chơi game cùng đội ngũ của mình, dưới đây là một số điều bạn nên tìm kiếm:

*Game có đáp ứng được các mục tiêu thiết kế của bạn không?*

Nó có vui không, ít nhất là đối với bạn? Mặc dù phần lớn thời gian bạn không phải là người playtest lý tưởng để đánh giá tính hiệu quả, nhưng nếu chính bạn còn không thấy vui thì hầu hết những người khác có lẽ cũng vậy.

*Có bất kỳ lỗ hổng nào trong luật chơi không?*

Một “lỗ hổng” là tình huống mà luật chơi đơn giản là không nói rõ phải tiếp tục như thế nào. Ví dụ, có lẽ một trong các luật chơi của bạn quy định rằng quân đội của người chơi này có thể tấn công quân đội của người chơi kia, nhưng bạn vẫn chưa có luật để phân định kết quả trận đánh. Điều gì xảy ra trong trường hợp này? Trên thực tế, điều xảy ra là người chơi ngồi chờ xung quanh trong khi nhà thiết kế vắt óc nghĩ xem phải làm gì!

Lấy ví dụ, hãy xem xét bộ luật chơi sau đây cho trò Cờ ca-rô (Tic-Tac-Toe) chơi trên lưới 4×4:

- Người chơi: 2

- Mục tiêu: Tạo thành một đường thẳng gồm các ký hiệu.

- Thiết lập: Vẽ một lưới ô vuông 4×4.

- Diễn tiến cuộc chơi: Đến lượt mình, đặt ký hiệu của bạn (“X” hoặc “O”) vào một ô vuông trống.

- Phân định kết cục: Nếu một trong hai người chơi trong lượt của mình có một hàng gồm bốn ký hiệu của họ nằm trên một đường thẳng (ngang, dọc hoặc chéo), họ thắng.

Nếu bạn cố gắng chơi trò này chỉ bằng cách làm theo đúng luật, bạn sẽ nhanh chóng nhận ra rằng mình thậm chí còn không thể bắt đầu – chẳng chỗ nào nói người chơi nào là X hay O, hoặc ai đi lượt đầu tiên! Để khắc phục điều này, bạn sẽ phải thêm một quy định để xử lý. Ví dụ:

Thiết lập: Vẽ một lưới ô vuông 4×4. Chọn một người chơi đi trước, người này được gán ký hiệu “X”. Người chơi còn lại nhận ký hiệu “O”.

*Có bất kỳ ngõ cụt nào không?*

Một “ngõ cụt” là trạng thái game mà ở đó không còn cách nào để tiếp tục tiến triển thêm nữa, nhưng game vẫn chưa được phân định kết cục. Hãy xem xét bộ luật *Cờ ca-rô 4×4* đã chỉnh sửa ở trên của chúng ta. Giả sử cả hai người chơi điền kín tất cả các ô vuông trên bàn cờ mà không ai giành chiến thắng. Tại thời điểm này, game không thể tiếp tục, vì luật chơi nói rằng người chơi phải đặt ký hiệu của họ vào một ô vuông trống. Không còn ô vuông trống nào nữa, nên người chơi không thể thực hiện lượt đi. Nhưng cũng không có sự phân định kết cục, vì không người chơi nào thắng cả. Trong trường hợp này, một luật chơi mới sẽ phải được thêm vào (chẳng hạn như: ở phần phân định kết cục, nếu không người chơi nào có thể thực hiện nước đi hợp lệ và chưa ai thắng, thì ván đấu kết thúc hoà).

*Có luật chơi nào chưa rõ ràng không?*

Việc chúng ta tự mặc định những thứ có sẵn trong đầu là điều tự nhiên, đến mức chúng ta thường quên viết chúng ra trong bộ luật chơi. Hãy cố gắng rà soát lại luật chơi của bạn và xem liệu có điều gì bạn đang tự ngầm hiểu mà người chơi của bạn có thể không hiểu hay không.

*Có bất kỳ lỗ hổng khai thác luật chơi quá rõ rệt nào không?*

Có tồn tại một chiến thuật đơn lẻ nào giúp giành chiến thắng dễ dàng không? Hãy cố gắng tìm ra nó. Sẽ đỡ xấu hổ hơn nhiều nếu chính bạn tìm ra và sửa nó, thay vì để nó bị phát hiện bởi những người playtest (hoặc tệ hơn, bởi người chơi của bạn *sau khi* bạn phát hành game). Sự thiếu rõ ràng và các lỗ hổng khai thác thường khó tìm thấy trong chính game của bạn; suy cho cùng, bạn đã cố gắng thiết kế game này để không mắc bất kỳ vấn đề nào mà. Dẫu vậy, hãy nỗ lực một cách trung thực, và đôi khi bạn sẽ được đền đáp bằng việc phát hiện và sửa chữa sai sót từ sớm (điều này tiết kiệm *rất nhiều* thời gian về lâu dài, giúp bạn có thêm thời gian để lặp trên các phần khác của thiết kế).

Bạn có thể nghĩ rằng việc tìm kiếm lỗ hổng khai thác là việc nên làm ở giai đoạn sau của dự án khi cân bằng game. Đôi khi đúng là như vậy. Đó là vấn đề về mức độ. Nếu một lỗ hổng khai thác mạnh *đến mức* và rõ rệt *đến mức* nó ngăn cản các buổi playtest cung cấp cho bạn thông tin thực chất về game, hãy sửa nó ngay bây giờ.

Tại thời điểm này của dự án, bạn nên có một bản mẫu chơi được của game, cùng một bộ luật chơi. Bạn nên đã tự mình playtest cùng đội ngũ của mình ít nhất một lần, xác định được bất kỳ vấn đề quá hiển nhiên nào, và đã lặp trên thiết kế của mình. Bạn nên tiếp tục làm điều này cho đến khi thiết kế đạt đến điểm mà bạn tự tin rằng có thể chơi trọn vẹn từ đầu đến cuối mà không cần phải thực hiện những thay đổi lớn.

Một khi bạn đạt đến điểm đó, mục tiêu của bạn chuyển từ “làm cho game này vận hành được” sang “đảm bảo các cơ chế cốt lõi thực sự vui” (hoặc bất cứ mục tiêu thiết kế nào của bạn, nếu không phải là “vui”). Ai sẽ là những người playtest tốt nhất để giúp bạn việc này?

Người chơi thông thường (chẳng hạn như bạn bè và gia đình, hoặc thậm chí người lạ hoàn toàn) chỉ hữu ích ở mức độ hạn chế tại đây. Bằng cách quan sát họ, bạn có thể xác định liệu họ có đang có khoảng thời gian vui vẻ hay không và liệu game của bạn có đang đạt được các mục tiêu thiết kế hay không. Tuy nhiên, nếu có vấn đề phát sinh, một người chơi điển hình sẽ không thể đưa cho bạn phản hồi hữu ích nào khác ngoài “nó tuyệt lắm” hoặc “nó chán ngắt”. Việc xác định và khắc phục vấn đề sẽ hoàn toàn phụ thuộc vào bạn với tư cách là nhà thiết kế. Do đó, có thể sử dụng người kiểm thử thông thường nếu cần thiết, nhưng tính hữu ích của họ bị giới hạn.

Tốt hơn nhiều là playtest với các nhà thiết kế game khác. Các nhà thiết kế game cũng có thể cho bạn biết game có vui không, *và* họ có thể đưa ra gợi ý về việc điểm nút vấn đề nằm ở đâu cũng như có thể thay đổi gì để làm cho game của bạn hay hơn. Bạn thường có thể có những cuộc thảo luận tuyệt vời sau khi chơi xong game, về thiết kế của game bạn và đôi khi về thiết kế game nói chung. Những cuộc thảo luận kiểu này rất quan trọng, và game của bạn có thể hay lên nhanh hơn nhiều nhờ có chúng.

**Trở thành một nhà thiết kế xuất sắc**

Khi người khác playtest game của bạn, hãy ghi nhớ những điều sau:

- Game của bạn không hoàn hảo. Nếu game của bạn hoàn hảo, bạn đã chẳng cần phải playtest.

- Chắc chắn sẽ có vấn đề. Mục tiêu của việc playtest là tìm ra và loại bỏ những vấn đề đó. Nếu tất cả những gì buổi playtest của bạn làm được chỉ là xác nhận rằng game của bạn hoàn hảo, bạn vừa lãng phí thời gian của chính mình và của tất cả mọi người.

- Phát hiện ra vấn đề trong một buổi playtest quy mô nhỏ tốt hơn nhiều so với việc để chúng bị phát hiện sau khi game đã được in ấn và chuyển đến tay hàng triệu người chơi.

- Nếu một trong những người playtest tìm ra một vấn đề lớn trong game của bạn, họ đã trao cho bạn một món quà tuyệt vời. Đừng tỏ ra thù địch hay phòng thủ; hãy tỏ lòng biết ơn.

- Khi một vấn đề được người playtest chỉ ra, mục tiêu của bạn không phải là dùng lời lẽ để bảo vệ game của mình hay giải thích tại sao người playtest đó sai. Thứ nhất, ngay cả khi người playtest của bạn *đúng là* “sai”, điều đó có lẽ có nghĩa là rất nhiều người chơi khác cũng sẽ “sai” theo cách tương tự, và bạn không thể tự đóng gói bản thân vào trong hộp game để đi giải thích Tầm nhìn Vĩ đại của mình cho tất cả mọi người. Thứ hai, có lẽ người playtest đã đúng – họ đang nhìn game của bạn qua đôi mắt tươi mới, và nhiều khả năng có cái nhìn khách quan, không thiên kiến về game.

- Nếu những người playtest thực sự chỉ ra vấn đề, phản ứng đúng đắn là ghi chép vấn đề đó vào sổ tay của bạn… và sau đó thảo luận về các mục tiêu thiết kế của bạn với những người playtest để bạn có thể thu thập thêm ý tưởng về cách bảo toàn mục tiêu trong khi thay đổi game.

- Không phải ai cũng khéo léo trong giao tiếp. Đôi khi mọi người sẽ nói những điều về game của bạn (hoặc thậm chí về cá nhân bạn) nghe cực kỳ cay nghiệt. Đôi khi mọi người sẽ chế giễu game của bạn, hoặc chế nhạo hay mắng mỏ bạn vì một vấn đề trong thiết kế. Hãy nhớ rằng, bất kể nó được truyền đạt theo cách nào, đây vẫn là những nội dung cực kỳ hữu ích.

- Cần một người có bản lĩnh vững vàng để nghe một câu nói kiểu như “game của bạn tệ hại, nó là game dở nhất tôi từng chơi, và suy rộng ra thì *bạn* cũng tệ hại và chẳng hơn gì một thứ chật đất” mà vẫn chân thành đáp lại được rằng: “Bạn vừa giúp tôi xác định được một vài lỗ hổng lớn trong game của mình. **Cảm ơn bạn.**” Đạt đến ngưỡng mà trong cuộc sống bạn đủ mạnh mẽ về mặt cảm xúc để có một cuộc đối đáp như thế nên là một trong những mục tiêu dài hạn của bạn với tư cách là một nhà thiết kế game. Bạn không nhất thiết phải đạt được điều đó ngay bây giờ. Bản thân tôi cũng chưa được như vậy. Nhưng tôi từng chứng kiến một cuộc đối đáp như thế từ một nhà thiết kế vĩ đại, và nó khiến tôi nhận ra mình còn phải đi một chặng đường dài đến nhường nào.

**Điều hành một buổi playtest hiệu quả**

Nếu bạn muốn những người playtest tiếp tục quay lại với các thiết kế tương lai của mình, hãy tôn trọng thời gian của họ hết mức có thể. Dưới đây là một số điều cần lưu ý:

- Trước khi cho người chơi khác xem game của bạn, hãy đảm bảo bạn nhớ nằm lòng các luật chơi để không phải giở ra tra cứu. Hãy thử tự giải thích toàn bộ luật chơi cho chính mình trước gương để chắc chắn bạn làm được. Điều này sẽ tiết kiệm thời gian, nếu bạn chỉ mất vài phút để giải thích thay vì cả nửa tiếng đồng hồ.

- Nếu bạn đã biết sẵn là có vấn đề (và chỉ là chưa có giải pháp) hoặc nếu bạn có những mục tiêu thiết kế cụ thể ngoài việc “làm ra một game vui”, hãy cho những người playtest biết trước điều này. Nó sẽ giúp họ nhạy bén hơn với các giải pháp tiềm năng.

- Kết thúc buổi playtest sớm nhất có thể. Nếu bạn đã thu nhận được lượng thông tin hữu ích tối đa có thể sau nửa giờ chơi, hãy dừng lại ở đó (ngay cả khi một ván game trọn vẹn kéo dài tới ba tiếng). Hãy nhớ rằng mục đích của buổi playtest là để xác định vấn đề, chứ không phải để “chơi game”. Nếu bạn không còn phát hiện thêm vấn đề nào nữa, bạn đang lãng phí thời gian của mọi người.

- Mang theo sổ tay playtest và ghi chép cẩn thận. Bạn *chắc chắn sẽ* quên sạch mọi thứ diễn ra, bất kể kết quả playtest lúc đó có vẻ hiển nhiên đến mức nào, vì vậy hãy đảm bảo bạn viết xuống từng mẩu thông tin mà bạn không muốn đánh mất.

**Trở thành một người playtest xuất sắc**

Dưới đây là một số điều bạn nên ghi nhớ khi kiểm thử game của người khác:

- Khi kiểm thử, hãy dành cho nhà thiết kế và game sự chú tâm trọn vẹn của bạn. Suy cho cùng, bạn cũng muốn người khác dành sự lịch thiệp tương tự cho game của mình mà.

- Đừng bỏ về giữa chừng buổi kiểm thử. Bên cạnh việc bất lịch sự, điều đó có thể làm sai lệch kết quả (không phải game nào cũng xử lý êm đẹp được khi một người chơi rời đi). Tối thiểu, nếu bạn biết mình có quỹ thời gian hạn hẹp hoặc có thể bị gọi đi giữa chừng ván đấu, hãy báo trước cho mọi người biết để họ có phương án xử lý phù hợp.

- Hãy chi tiết nhất có thể. Đừng chỉ nói rằng game “vui” hay “chán”, hãy cố gắng phân tích tại sao. Tại thời điểm này, bạn đã có đủ nền tảng kiến thức để đưa ra những phản hồi có giá trị. Hãy tận dụng các kỹ năng thiết kế của bạn!

- Dành một khoảng thời gian sau khi chơi để thảo luận với những người kiểm thử khác và nhà thiết kế. Trò chuyện về trải nghiệm chơi của bạn, và việc nó liên quan đến các cơ chế như thế nào.

- Hãy nhớ rằng có rất nhiều mục tiêu playtest khả dĩ. Bạn đang chơi để xem game có vui không? Bạn đang chơi để giành chiến thắng? Bạn đang chơi để tìm lỗ hổng trong luật chơi? Hãy chơi sao cho phù hợp. Chúng ta vốn quá quen với việc chơi game theo phong cách cá nhân của riêng mình, nên có thể sẽ khó để nhớ rằng còn có những cách chơi khác. Hãy luôn ghi nhớ các mục tiêu của buổi playtest trong đầu.

- Hãy lịch sự. Tấn công *game* một cách không thương tiếc, nhưng đừng tấn công *nhà thiết kế*.

Chương này được chuyển thể từ [Level 12](https://gamedesignconcepts.wordpress.com/2009/08/06/level-12-solo-testing/) và [Level 13](https://gamedesignconcepts.wordpress.com/2009/08/10/level-13-playing-with-designers/) của khoá học *Game Design Concepts* của Ian Schreiber.

# Một lưu ý về Sở hữu trí tuệ

Đến thời điểm này, một số bạn có thể đang nghĩ rằng bằng việc nói về game của mình trên lớp hoặc đăng game lên mạng, bạn đang đối mặt với rủi ro bị ai đó Đánh Cắp Ý Tưởng Tuyệt Vời Của Mình. Làm thế nào bạn có thể tự bảo vệ mình khỏi mối đe doạ có kẻ lấy mất ý tưởng cơ bản của bạn, biến nó thành một game hoàn chỉnh, bán được tiền, và để bạn trắng tay?

Một trong những học viên tham gia khoá học của Ian Schreiber, Dan Rosenthal, đã viết [một bài báo trình bày chi tiết những kiến thức cơ bản về luật IP (sở hữu trí tuệ) liên quan đến game](http://gamedesignconcepts.pbworks.com/Legal-Issues-for-Game-Developers). Bài viết thừa nhận là tập trung vào luật pháp Hoa Kỳ, nhưng ý tưởng cốt lõi (rất đáng để nhắc lại ở đây) thì vẫn đúng đắn bất kể bạn đang ở đâu:

> *Hãy nhớ rằng, ý tưởng không được bảo hộ bản quyền, không được đăng ký nhãn hiệu, không thể giữ làm bí mật thương mại, và việc đăng ký bằng sáng chế thì vừa khó khăn vừa tốn kém đến mức không tưởng. Dù sao bạn cũng không thể bảo vệ chúng, và bạn không nên cố làm điều đó — thay vào đó, bạn nên cố gắng nghĩ ra những ý tưởng mới, và bắt tay vào hiện thực hoá những ý tưởng hay. Đừng hoảng loạn khi bạn thấy những sự kiện như Game Jam, hay khoá học này và nghĩ rằng “Ian bảo tôi nên đăng tác phẩm của mình lên diễn đàn thảo luận, nhưng tôi vừa nghĩ ra một Ý Tưởng Tuyệt Vời(tm) và tôi không muốn người khác ăn cắp nó.” Ý tưởng là thứ nhan nhản trong ngành game, và giá trị của ý tưởng chẳng là gì so với giá trị của việc hiện thực hoá ý tưởng đó, chuyên môn cùng sự lao động miệt mài của bạn để phát triển nó thành thứ giúp bạn kiếm ra tiền thật. Nhưng quan trọng nhất, ngành công nghiệp của chúng ta có tính kết nối ngang rất cao, rất gắn bó và rất cởi mở hợp tác. Bạn sẽ thấy mọi người chia sẻ ý tưởng của họ tại GDC, thực hiện các dự án hợp tác giữa các studio, hoặc lấy cảm hứng từ cơ chế của một game để cải thiện một game khác. Đừng chống lại điều đó. Đó là cách mọi thứ vận hành, và bằng cách đón nhận bầu không khí cởi mở đó, bạn sẽ gặt hái được nhiều thành quả hơn nhiều.*

Chương này được chuyển thể từ [Level 3](https://gamedesignconcepts.wordpress.com/2009/07/06/level-3-formal-elements-of-games/) của khoá học *Game Design Concepts* của Ian Schreiber.



# Phần V. Sinh viên nói gì {.unnumbered .part}

# Đào sâu vào bên trong game Go Fish

Go Fish là một trò chơi rất phổ biến dành cho trẻ em. Nhưng ở game này có nhiều thứ hơn là chỉ hỏi xin những lá bài ngẫu nhiên. Có một động lực (dynamics) ẩn sau trò chơi này và nhiều ý nghĩa sâu xa hơn thế. Nếu thực sự phân tích game Go Fish, ta sẽ thấy có nhiều phần của trò chơi này mà các game phức tạp và trưởng thành cũng có điểm tương đồng. Trong bài phân tích này, tôi đã nêu ra các định nghĩa quan trọng từ David Parlett, Clark C. Abt và Bernard Suits. Định nghĩa của họ về game chỉ ra những gì một game nên có, những gì cần ngăn chặn không cho xảy ra, và những gì nên diễn ra trong lúc bạn chơi một game nào đó. Tôi sử dụng những định nghĩa này vì tất cả chúng đều liên quan đến game Go Fish và chứa đựng nhiều yếu tố mà Go Fish sở hữu.

Tên của game là Go Fish. Đối tượng hướng đến và bản thân trò chơi được thiết kế dành cho trẻ em. Nó được tạo ra theo cách này để trở thành một trò chơi bài đơn giản cho trẻ nhỏ dễ hiểu. Dụng cụ duy nhất cần thiết để chơi trò này là một bộ bài tây, bỏ đi các lá joker. **Trò chơi diễn ra theo lượt. Một lượt chơi điển hình bao gồm việc một người chơi hỏi các đối thủ xem họ có một lá bài nhất định mà người hỏi đang giữ hay không, nếu đối thủ có lá bài đó, họ bắt buộc phải đưa nó cho người hỏi.** Người chơi tiếp tục hỏi những người chơi khác bất kỳ lá bài nào họ đang có cho đến khi họ gom được một “book” hay một bộ bốn lá đồng số để hạ xuống bàn. Nếu đối thủ nói “Go Fish”, người chơi đó phải bốc một lá bài lên và lượt chơi chuyển sang người tiếp theo. Người chơi có nhiều bộ bốn lá nhất sẽ thắng trò chơi.

“Một game có ‘mục đích và phương tiện’: một mục tiêu, một kết cục và một tập hợp các luật chơi để đạt được điều đó.” David Parlett đã nói như vậy về việc các game đều có điểm kết thúc, nơi trò chơi khép lại và có người giành chiến thắng. Để **chiến thắng một game, bạn cần có mục tiêu, kết cục và luật chơi để hoàn thành trò chơi.** Mục tiêu của trò chơi là thu thập được nhiều bộ bốn lá nhất. Người chơi có nhiều bộ bốn lá nhất sẽ thắng, bạn cần có nhiều bộ hơn đối thủ để giành chiến thắng.

Go Fish là một game dễ chơi. Luật chơi rất đơn giản, bạn dùng một bộ bài đầy đủ, bỏ các lá joker, mỗi người chơi bắt đầu với năm lá bài, **lần lượt từng người chơi hỏi đối thủ những lá bài mà chính họ đang có, nếu bạn không có một lá bài cụ thể nào đó, bạn không được phép hỏi xin nó. Một khi bạn có một nhóm bốn lá bài giống nhau, bạn đặt chúng xuống bàn.** Bạn tiếp tục hỏi xin bài cho đến khi ai đó không có lá bài bạn đang tìm và họ nói “Go Fish”, khi đó lượt chơi chuyển sang người tiếp theo. Bạn có thể hỏi bất kỳ ai và không cần theo thứ tự nào cả. Go Fish chứa đựng tất cả các yếu tố trong định nghĩa trên: Go Fish có điểm kết thúc, khi chồng bài bốc đã hết, người chơi có nhiều bộ bốn lá nhất sẽ thắng. Trò chơi có mục tiêu là lấy được nhiều bộ bốn lá nhất, kết cục là đích đến cuối cùng và điều bạn đang cố gắng đạt được, và có một hệ thống luật chơi quy định những gì bạn được làm hoặc không được làm trong game Go Fish.

“Một game là một hoạt động bao gồm các quyết định của người chơi, nhằm tìm kiếm các mục tiêu trong một ‘bối cảnh giới hạn’ [tức là luật chơi].” Clark C. Abt đã viết điều này về việc **các game gắn liền với việc ra quyết định và người chơi tìm kiếm mục tiêu trong khuôn khổ bối cảnh giới hạn hoặc luật chơi.** Game Go Fish dựa trên các quyết định của người chơi. Việc đưa ra quyết định nên gọi tên lá bài nào và chọn hỏi người chơi nào khiến trò chơi trở nên hấp dẫn.

Trong Go Fish có một bối cảnh rất giới hạn. Có một hệ thống luật chơi bạn bắt buộc phải tuân theo để hoàn thành mục tiêu của game. Ví dụ, bạn không thể hỏi ai đó lá bài 5 nếu bản thân bạn không có lá bài đó. **Các luật chơi được đặt ra để bạn nắm được những gì mình có thể hoặc không thể làm.** Bạn không hề biết người chơi nào đang giữ lá bài nào và điều đó khiến việc ra quyết định trở nên khó khăn. Go Fish là một hoạt động thú vị mà **tất cả người chơi đều phải đưa ra quyết định trong mỗi lượt.** Bối cảnh bị giới hạn, điều người chơi có thể làm là lắng nghe xem đối thủ của họ đang cần những lá bài nào. Nếu họ đang hỏi xin những lá bài mà bạn có, thì khi đến lượt của họ, hãy hỏi lại chính lá bài mà trước đó họ đã muốn lấy. Trong Go Fish có “bối cảnh giới hạn” nằm bên trong luật chơi để bạn luôn có điều phải suy tính khi thực hiện nước đi của mình.

“Một game là một ‘nỗ lực tự nguyện nhằm vượt qua những trở ngại không cần thiết.’” Bernard Suits đã đưa ra định nghĩa này. **Khi chơi game, bạn cần phải vượt qua các trở ngại trên đường đi.** Ví dụ, bạn phải kiếm được nhiều bộ bốn lá hơn đối thủ để giành chiến thắng. Bạn phải cố gắng hết sức để tránh những hành động của đối thủ có thể ảnh hưởng đến tiến trình chiến thắng của mình.

Trong Go Fish, bạn không thể lấy hết bài của mọi người chỉ trong một lượt. Mọi người thay phiên nhau hỏi những người chơi khác xem họ có một lá bài cụ thể nào đó không, và nếu họ không có, người chơi đối diện sẽ nói “Go Fish” và bạn phải bốc một lá bài từ chồng bài. **Nếu một trong các đối thủ hỏi xin một lá bài mà bạn đang giữ, điều đó khiến bạn khó thắng trò chơi hơn. Điều này khiến bạn muốn nỗ lực nhiều hơn để giành chiến thắng. Những trở ngại bạn đối mặt trong Go Fish sẽ thúc đẩy bạn sử dụng chiến thuật và nghĩ ra cách để gia tăng cơ hội chiến thắng của mình.** Đó chính là điều làm cho Go Fish trở nên đầy thử thách hơn.

Luật chơi tác động trực tiếp đến game. Các luật chơi liên kết với nhau vì chúng ngáng đường để ngăn không cho trò chơi trở nên quá dễ thắng và **chúng chính là những trở ngại không cần thiết trong game**. Luật chơi cố tình tạo ra sự kém hiệu quả. Go Fish mang tính tự nguyện, nó cũng có các mục tiêu và luật chơi. Nỗ lực nằm ở cách bạn muốn sử dụng các nước đi của mình, bạn muốn tận dụng tối đa lượt chơi của bản thân. **Bạn cần có một chiến thuật khi đến lượt mình, điều này tạo ra sự nỗ lực.** Tuỳ thuộc vào nước đi của đối thủ, bạn phải thay đổi chiến thuật dựa trên những gì họ làm. Trò chơi mang tính tự nguyện, và luật chơi là những trở ngại không cần thiết. Chính luật chơi làm cho game trở nên vui vẻ, đầy thử thách, khiến bạn phải bỏ nhiều công sức hơn và đáng chơi hơn. Những trở ngại không cần thiết chính là luật chơi vì chúng làm cho game khó hơn và không dễ dàng để chiến thắng.

Như bạn có thể thấy, Go Fish tương thích chặt chẽ với các định nghĩa về game. Có nhiều điều ở Go Fish hơn hầu hết mọi người vẫn nghĩ. Có nhiều phần ở Go Fish khiến nó trở nên phức tạp và lôi cuốn hơn. Go Fish sở hữu nhiều yếu tố mà nhiều game khác không có. Có nhiều luật chơi trong Go Fish. Có các mục tiêu và những trở ngại không cần thiết phải đối mặt khi chơi Go Fish. Có những kết cục có thể làm thay đổi cục diện trò chơi. Để chơi Go Fish, bạn cần đưa ra các quyết định nhằm duy trì diễn biến trò chơi và mang lại cho game một hồi kết hay mục đích. Nhìn chung, game Go Fish hấp dẫn hơn bạn tưởng nhiều. Có đầy đủ luật chơi, mục tiêu, kết cục và trở ngại để coi Go Fish là một game thực thụ.

# Một game đúng nghĩa từ cốt lõi: Phân tích “Go Fish”

Tên của game tôi sắp phân tích là “Go Fish”. Trò chơi này được thiết kế cho bất kỳ ai muốn giết thời gian với một trò chơi bài đơn giản. Nó cũng đòi hỏi từ hai người chơi trở lên. Những người chơi trò này có lẽ cần phải biết đọc các con số. Chính vì vậy, game “Go Fish” điển hình gợi ý người chơi nên từ bốn tuổi trở lên. Một bộ bài tây thông thường, hay bộ bài “tiêu chuẩn”, được sử dụng. “Go Fish” là một game theo lượt, nghĩa là mỗi người chơi có một lượt đi cố định. Một lượt chơi điển hình bắt đầu bằng việc người chơi hỏi bất kỳ người chơi nào khác xem họ có một lá bài cụ thể hay không. Người chơi hỏi xin lá bài đó cũng phải đang giữ lá bài cùng số này trước khi hỏi. Nếu người chơi kia thực sự có lá bài đó, họ sẽ đưa nó cho người hỏi và người chơi ban đầu được quyền hỏi tiếp các lá bài khác (có thể hỏi lại chính người đó hoặc hỏi một người khác). Việc này tiếp diễn cho đến khi người chơi kia không có lá bài mà người chơi ban đầu hỏi xin. Một khi điều này xảy ra, người chơi đó được bảo là “Go Fish” và họ cần bốc một lá bài từ chồng bài.

Định nghĩa về game của Clark C. Abt viết: “Một game là một hoạt động bao gồm các quyết định của người chơi, nhằm tìm kiếm các mục tiêu trong một ‘bối cảnh giới hạn’”. Trong “Go Fish”, “các quyết định của người chơi” sẽ là việc người chơi cân nhắc xem nên hỏi ai để xin bài hoặc nên lắng nghe ai. Họ cũng cần quyết định xem nên hỏi những lá bài nào trên tay mình và nên hỏi từng lá vào thời điểm nào. “Các mục tiêu” mà người chơi tìm kiếm là thu thập được một bộ bốn lá bài có cùng giá trị từ những lá bài họ sở hữu. Ví dụ, nếu người chơi có bốn lá bài mang số ba, họ sẽ muốn gom chúng lại đặt xuống bàn. Họ sẽ muốn thu thập hết các bộ bốn lá từ toàn bộ bài của mình trước khi những người chơi khác kịp làm điều đó. “Bối cảnh giới hạn” mà định nghĩa của Abt nhắc tới đơn giản chính là thứ chúng ta gọi là luật chơi. Trong “Go Fish” có một vài luật chơi đơn giản. Mỗi người chơi được chia năm lá bài trừ khi chỉ có hai người chơi, trong trường hợp đó họ được chia bảy lá. Phần còn lại của bộ bài được đặt ở giữa bàn để mọi người cùng bốc. Người chơi đang trong lượt chỉ được hỏi xin các lá bài từ người chơi khác nếu chính họ cũng có lá bài đó. Người chơi không được phép nhìn bài của người chơi khác. Khi một người chơi có được một bộ bốn lá (bốn lá bài cùng giá trị), họ phải đặt ngửa những lá bài đó ra trước mặt mình. Khi một người chơi giải phóng hết toàn bộ bài trên tay thành các bộ bốn lá, họ thắng. “Go Fish” chứa đựng mọi yếu tố của định nghĩa đặc thù này.

Định nghĩa từ cuốn sách Rules of Play của Katie Salen và Eric Zimmerman viết như sau. Game là một “hệ thống trong đó người chơi tham gia vào một xung đột nhân tạo, được định nghĩa bởi các luật chơi, và dẫn đến một kết cục có thể lượng hoá được.” Thoạt nhìn, có vẻ như “Go Fish” không rơi vào định nghĩa này, nhưng tiếng Anh là một ngôn ngữ thú vị, khiến cho “Go Fish” thực chất lại khớp hoàn hảo với định nghĩa này. Bản thân trò chơi, được chi phối bởi các luật chơi và lượt đi, chính là một “hệ thống”. “Xung đột nhân tạo” trong trường hợp này là cuộc cạnh tranh giữa những người chơi để giành được nhiều bộ bốn lá nhất. Đơn giản hơn nữa, “xung đột” có thể chỉ là việc cố gắng đánh hết bài trên tay càng nhanh càng tốt trong khi vẫn tuân thủ luật chơi. Nói về luật chơi, “Go Fish” được định nghĩa bởi một nhúm nhỏ các quy tắc. Mỗi người chơi được chia năm lá bài nếu có nhiều hơn hai người chơi và bảy lá nếu chỉ có hai người chơi. Người chơi không được phép nhìn bài của người khác hoặc nói dối về những lá bài mình có. Họ chỉ được hỏi người chơi khác xin bài trong lượt của mình nếu chính họ cũng có con số đó. Khi người chơi có một bộ bốn lá, họ phải đặt ngửa nó lên bàn trước mặt mình. Người chơi phải “go fish” (bốc một lá bài từ chồng bài) khi người chơi kia không có lá bài giống như họ. Một người chơi chiến thắng khi trên tay họ hết bài và tất cả bài của họ đều đã xếp thành các bộ bốn lá. Kết cục có thể lượng hoá được chính là số lá bài mà người chơi xếp được thành các bộ bốn lá. Có một số lượng lá bài hữu hạn và đo đếm được mà họ có thể thực hiện điều này.

Game là một “loại hình nghệ thuật” trong đó người chơi – những người tham gia vào trò chơi – “đưa ra các quyết định nhằm quản lý tài nguyên thông qua các thẻ bài/vật đại diện (game token) để theo đuổi một mục tiêu.” Đây là định nghĩa của Greg Costikyan. Đây là một định nghĩa có vẻ đơn giản và áp dụng được cho bất kỳ game nào chúng ta có thể nghĩ tới, tuy nhiên, ta sẽ thấy định nghĩa này phức tạp hơn nhiều khi xem xét kỹ lưỡng. Để xác định xem một game có phải là một “loại hình nghệ thuật” hay không, trước tiên ta cần định nghĩa nghệ thuật là gì. “Nghệ thuật” là thứ có thể mang nhiều hình thái – vật chất hoặc phi vật chất – với mục đích khơi gợi một cảm xúc từ người thưởng thức. Cảm xúc này có thể là tiêu cực, tích cực hoặc trung tính. Thông thường, tôi cho rằng người nghệ sĩ cần có chủ ý rằng thứ họ đang tạo ra là nghệ thuật, tuy nhiên, chúng ta hiếm khi biết được liệu tác giả của một game có chủ ý biến nó thành nghệ thuật hay không. Do đó, tôi bỏ qua phần này. Nếu dùng định nghĩa này về nghệ thuật, thì “Go Fish” thực sự là một “loại hình nghệ thuật” vì một trong những mục đích của trò chơi là gợi lên niềm vui hoặc sự thích thú từ nó. Phần tiếp theo của định nghĩa này là “ra quyết định”. Có rất nhiều quyết định người chơi phải đưa ra trong khi chơi game này. Người chơi phải quyết định nên hỏi lá bài nào, khi nào nên hỏi chúng, và liệu họ có nên lắng nghe những người chơi khác đang hỏi xin con số nào hay không (điều này đi sâu vào chiến thuật liên quan đến trò chơi này). Các vật đại diện trong game (game token) là thứ thể hiện trạng thái của người chơi trong một game nhất định. “Các vật đại diện trong game” trong trường hợp của “Go Fish” chính là những lá bài mà người chơi sở hữu. Điều này bao gồm cả những lá bài trên tay người chơi cũng như bất kỳ lá bài nào họ gom lại để tạo thành các bộ bốn lá. Những thứ này được coi là vật đại diện vì chúng cho biết người chơi đang thể hiện tốt đến mức nào trong game. “Tài nguyên” sẽ là chồng bài chung ở giữa bàn và bài trên tay của những người chơi khác. Có ba mục tiêu trong “Go Fish”. Mục tiêu đầu tiên là tạo ra các bộ bốn lá (nhóm bốn lá) có cùng con số. Mục tiêu thứ hai là dọn sạch bài trên tay bằng cách thực hiện mục tiêu đầu tiên. Mục tiêu thứ ba là hoàn thành mục tiêu một và hai trước những người chơi khác. Biết được điều này, ta có thể thấy “Go Fish” là một game theo định nghĩa của Costikyan.

Việc đi qua tất cả những định nghĩa này và đối chiếu chúng với “Go Fish” đã khiến tôi nhận ra rằng “Go Fish” có lẽ sẽ đứng vững trước bất kỳ định nghĩa khả thi nào về game. Dù nhìn nhận theo cách nào, “Go Fish” vẫn sẽ luôn được coi là một game. Tôi cảm thấy sẽ rất khó để ai đó chứng minh được nó không phải là một game. Điều này cũng khiến tôi tự hỏi có bao nhiêu trò chơi có thể được coi là game khi đem so sánh với một định nghĩa. Suy rộng ra từ đây, liệu một game có còn là game nếu nó không khớp hoàn toàn với định nghĩa hay không?

# Hiểu rõ hơn về game War

Trò chơi War là một game dành cho mọi lứa tuổi cùng chơi. Trò chơi này rất đơn giản, bạn sử dụng một bộ bài tây, một nửa bộ bài chia cho một người chơi và nửa còn lại chia cho đối thủ. Cả hai người chơi lật bài cùng một lúc và người có lá bài cao hơn sẽ lấy cả lá bài của mình lẫn lá bài của đối thủ. Trong bài phân tích này, tôi sẽ thảo luận xem game War nói về điều gì. Tôi sẽ nói về cách chơi game, những gì bạn cần dùng để chơi, đối tượng người chơi là ai, và các yếu tố của một game mà Costikyan nêu ra trong bài viết của ông. Tôi sẽ chỉ ra điểm yếu của War và cách nó khớp với sáu yếu tố game của Costikyan.

Tên của game là War. Đối tượng hướng đến của trò chơi có thể là bất kỳ ai. War rất đơn giản và rất dễ nắm bắt. Trò chơi có thể phù hợp cho trẻ nhỏ, trẻ lớn hơn hoặc người lớn. War là một game vui vẻ dành cho mọi lứa tuổi. Dụng cụ cần thiết cho War là một bộ bài đầy đủ, trừ các lá joker. Người chia bài phải chia bài cho cả hai người chơi sao cho một người có nửa bộ bài và người kia có nửa bộ bài còn lại. Ngoài ra bạn không cần thêm bất kỳ dụng cụ nào khác.

Khi xét đến game War, nó được coi là chơi theo lượt. Trò chơi diễn ra theo từng vòng, cả hai người chơi lật ngửa lá bài trên cùng của mình để xem ai thắng trong vòng đó, người thắng vòng sẽ lấy cả hai lá bài vừa lật, sau đó hai người chơi tiếp tục lượt mới và cứ thế lặp lại. Người chơi cứ lật bài cho đến khi chồng bài ban đầu của họ hết sạch, sau đó họ dùng chính chồng bài mà mình đã thắng được để tiếp tục chơi. War là một game dễ chơi, lá Át (Ace) là lá cao nhất và thắng mọi lá khác, lá Già (King) cao thứ nhì và thắng mọi lá trừ lá Át, và cứ thế giảm dần. **Lá bài số hai không thắng được lá nào trừ khi xảy ra một trận Chiến (War).** **Một trận Chiến là khi cả hai người chơi lật ra hai lá bài giống hệt nhau.** Khi điều đó xảy ra, cả hai người chơi đặt úp xuống ba lá bài và lật ngửa lá thứ tư lên, ai có lá bài cao hơn sẽ lấy toàn bộ số bài vừa đặt xuống. Một khi một trong hai người chơi hết sạch bài để đánh và không còn bất kỳ lá bài nào thắng được từ các vòng trước, người đó sẽ thua và người chơi còn lại giành chiến thắng.

Vào năm 1994, Greg Costikyan đã viết một bài báo mang tên “I Have No Words and I Must Design”. Trong bài viết này, ông giải thích sáu yếu tố của một game, **sáu yếu tố đó là: vật đại diện (tokens), mục tiêu (goal(s)), sự đối kháng (opposition), việc ra quyết định (decision-making), thông tin (information) và quản lý tài nguyên (managing resources).** Costikyan nói rằng một hoạt động phải có đủ sáu yếu tố này mới được coi là một game, nếu thiếu vắng sáu yếu tố đó, hoạt động ấy không phải là game.

Theo Costikyan, ý nghĩa của sáu yếu tố này như sau. **Vật đại diện trong game là thứ tượng trưng cho người chơi và trạng thái của người chơi bên trong game.** Ví dụ, trong cờ tỷ phú Monopoly, tiền giả đại diện cho mức độ giàu hay nghèo của một người. **Mục tiêu là thứ mà người chơi đang phấn đấu để đạt tới.** Trong Monopoly, mục tiêu là trở thành người chơi cuối cùng còn tiền hoặc làm phá sản tất cả những người chơi khác. **Sự đối kháng là thứ ngáng đường không cho người chơi chạm tới mục tiêu của họ.** Sự đối kháng cũng chính là cuộc đấu tranh trong game, là trở ngại bạn phải vượt qua để giành chiến thắng và đạt được mục tiêu.

Có nhiều yếu tố quan trọng trong War, nhưng **việc ra quyết định là đặc điểm quan trọng nhất của một game. Người chơi phải được đặt trước một chuỗi các lựa chọn có tác động đến cơ hội đạt được mục tiêu của họ. Để đưa ra những quyết định này, bạn cần phải có một dạng thông tin nào đó.** Trong cờ vua, người chơi được cung cấp thông tin hoàn hảo, nghĩa là không có gì bị che giấu khỏi đối thủ. Cuối cùng là quản lý tài nguyên. **Tài nguyên là thứ người chơi sử dụng để hoàn thành game.** Trong Monopoly, tài nguyên chính là các ô đất bạn đi vào. Bằng cách sử dụng thông tin, người chơi có thể biết liệu ô đất đó đã có người mua hay chưa, từ đó dùng tiền để mua nó. Vật đại diện, mục tiêu, sự đối kháng, việc ra quyết định, thông tin và quản lý tài nguyên là sáu yếu tố mà một hoạt động bắt buộc phải có để được coi là một game.

Theo định nghĩa của Costikyan, điểm yếu lớn duy nhất của War nằm ở việc ra quyết định. Định nghĩa này nêu rõ: “Game là một ‘loại hình nghệ thuật’ trong đó những người tham gia, được gọi là Người chơi, đưa ra các quyết định nhằm quản lý tài nguyên thông qua các vật đại diện trong game để theo đuổi một mục tiêu.” Không hề có việc ra quyết định nào ở đây vì bạn lật các lá bài trong chồng bài của mình khi chúng đang úp mặt, nên bạn hoàn toàn mù tịt về việc mình đang có những lá bài gì.

Điểm yếu lớn về việc ra quyết định trong War gây ảnh hưởng đến các yếu tố khác. Định nghĩa nói rằng người chơi đưa ra quyết định để quản lý tài nguyên của họ thông qua các vật đại diện trong game. **Trong War, trò chơi không có việc ra quyết định, bạn lật bài một cách ngẫu nhiên để xem ai có lá bài cao hơn.**

**Bạn không thể quản lý tài nguyên của mình vì một lần nữa, bạn đang lật bài ngẫu nhiên,** bạn không hề biết lá bài tiếp theo mình sẽ lật là gì. Bạn cũng không có quyền kiểm soát đối với lá bài mà đối thủ lật lên. Cuối cùng, **War có chứa các vật đại diện trong game.** Số lượng lá bài bạn có trong chồng bài quyết định việc bạn đang chơi tốt hay tệ trong game; **nó đại diện cho trạng thái của bạn**. War có một mục tiêu. **Bạn cần toàn bộ số bài trong bộ bài để chiến thắng.** Một khi đối thủ của bạn hết bài, trò chơi kết thúc. Sự đối kháng chính là đối thủ của bạn, **War là một cuộc đối đầu trực diện, một người chơi chống lại người kia.** Không có thông tin nào trong War cả. Bạn không biết mình có những lá bài gì và cũng chẳng biết đối thủ của bạn có những lá bài gì. Khi không có bất kỳ thông tin nào, ngay từ đầu đã chẳng có quyết định nào để mà đưa ra. Việc ra quyết định là điểm yếu lớn duy nhất trong game War. Nó cũng ảnh hưởng đến các yếu tố quản lý tài nguyên và vật đại diện trong game.

Như bạn có thể thấy, War là một game dành cho mọi lứa tuổi và nó rất đơn giản. Luật chơi dễ hiểu và bạn có thể chơi cùng bất kỳ ai. Trong bài phân tích về War, tôi đã thảo luận về luật chơi của War, các dụng cụ cần thiết và cách War được coi là dựa trên luật chơi. Tôi đã phân tích sáu yếu tố của Costikyan bắt buộc phải có để một hoạt động được xem là một game. Nếu một hoạt động không bao gồm vật đại diện, mục tiêu, sự đối kháng, việc ra quyết định, thông tin và quản lý tài nguyên, thì nó không phải là game. Điểm yếu lớn của War là việc ra quyết định, và điều đó cũng làm ảnh hưởng đến các yếu tố quản lý tài nguyên cùng vật đại diện trong game. Theo Costikyan, War không phải là một game. Nhìn chung, War là một hoạt động giải trí thú vị để chơi cùng bất kỳ ai và có những yếu tố hay ho khiến nó trở nên vui vẻ và đáng tận hưởng.

# War có ích lợi gì? Hoá ra vẫn chẳng có gì

Các trò chơi bài là một cách tuyệt vời để giết thời gian và giao lưu xã hội. Nhưng sẽ thế nào nếu tôi nói với bạn rằng không phải mọi trò chơi bài đều thực sự là game? Các định nghĩa về game mang đủ mọi hình hài và kích cỡ, mỗi định nghĩa lại làm thay đổi ý nghĩa của việc được gọi là một game. Định nghĩa của Greg Costikyan bao gồm nhiều mảnh ghép, tất cả đều cực kỳ quan trọng đối với hệ thống của một game. Tôi sẽ dùng định nghĩa của ông ấy để phân tích trò chơi bài mang tên “War”.

“War” là một trò chơi bài được chơi bằng một bộ bài “tiêu chuẩn” duy nhất. Số lượng người chơi trong “War” chỉ là hai người. Độ tuổi khuyến nghị thông thường là từ ba tuổi trở lên. Người chơi chỉ cần biết đếm hoặc nhận biết con số nào lớn hơn số nào. Bộ bài được chia thành hai nửa bằng nhau và phát cho mỗi người chơi. Trò chơi diễn ra theo từng vòng thay vì theo lượt. Cả hai người chơi đồng thời lật ngửa một lá bài từ chồng bài tương ứng của họ. Người chơi nào có lá bài giá trị cao hơn sẽ lấy được lá bài của người chơi kia. Những lá bài này sau đó được đặt xuống dưới đáy chồng bài của người thắng. Nếu hai lá bài có cùng giá trị hoặc thứ hạng, thì đó là “chiến tranh” (war). Khi điều này xảy ra, cả hai người chơi đặt một lá bài úp xuống và một lá bài lật ngửa lên. Nếu lại tiếp tục hoà nhau thành chiến tranh lần nữa, họ lặp lại thao tác này cho đến khi một trong hai người có lá bài thứ hạng cao hơn. Người chơi nào có lá bài thứ hạng cao hơn sẽ được lấy toàn bộ số bài từ trận chiến đó và đặt xuống dưới đáy chồng bài của mình. Trò chơi lặp lại như vậy cho đến khi một người chơi gom được tất cả các lá bài và giành chiến thắng.

Định nghĩa về game của Costikyan xoay quanh sáu yếu tố chính. Các yếu tố này là vật đại diện trong game, mục tiêu, sự đối kháng/đấu tranh, việc ra quyết định, quản lý tài nguyên và thông tin. Mọi game đều đòi hỏi phải có những yếu tố này. Nếu thiếu một yếu tố, nó sẽ không được coi là một game. Tôi sẽ đi sâu hơn vào ý nghĩa của từng yếu tố này khi đứng độc lập cũng như khi đặt trong bối cảnh của trò chơi bài “War”.

Vật đại diện trong game là bất kỳ thực thể nào mà người chơi có thể thao tác trực tiếp. Những thực thể này thể hiện mức độ thể hiện tốt hay kém của người chơi trong game. Tuỳ thuộc vào từng game, vật đại diện có thể là những lá bài của người chơi, nhân vật của họ, hoặc một thứ gì đó đại diện cho người chơi. Trong “War”, thứ này chính là chồng bài của người chơi. Lý do là vì chồng bài thể hiện người chơi đang làm tốt đến đâu trong game. Nếu chồng bài dày hơn, nghĩa là họ đang thắng thế. Nếu nó mỏng đi, nghĩa là họ đang thua cuộc. Tài nguyên là những thứ bạn có thể sử dụng hoặc thu thập trong game. Chúng giúp bạn hoàn thành các mục tiêu của mình. Trong “War”, tài nguyên của bạn là toàn bộ các lá bài trong game. Theo định nghĩa của Costikyan, bạn phải có khả năng quản lý những tài nguyên này bằng cách sử dụng (các) vật đại diện trong game của mình. Mặc dù người chơi “sử dụng” nửa bộ bài tương ứng của họ, nhưng không hề có quyết định nào được đưa ra đối với các tài nguyên này cả. Mọi thứ đều thẳng tuột và chỉ có duy nhất một việc bạn có thể làm với tài nguyên của mình. Vì không có lựa chọn nào để đưa ra đối với tài nguyên, nên không hề có sự quản lý nào ở đây cả. Đây là một trong những điểm trừ của “War”.

Thông tin là một thứ thú vị trong “War” bởi vì cả hai người chơi luôn nắm giữ lượng thông tin như nhau. Mỗi người chơi đều biết toàn bộ luật chơi, các loại bài, và giá trị của lá bài mà cả hai rút ra trong bất kỳ vòng nào. Có tồn tại thông tin ẩn (không biết lá bài tiếp theo trong mỗi chồng bài là gì), nhưng chính trò chơi đang giấu thông tin đó khỏi người chơi chứ không phải người chơi giấu giếm lẫn nhau.

Mục tiêu là thứ mà người chơi nỗ lực hướng tới trong một game. Trong “War”, mục tiêu duy nhất là thu thập toàn bộ các lá bài trong cả bộ bài gốc. Sự đối kháng đối với mục tiêu này không phải là người chơi kia, như người ta vẫn lầm tưởng ở một game hai người chơi, mà thực chất chính là hệ thống của trò chơi hoặc sự may rủi. Tôi nói vậy là vì người chơi không hề đưa ra bất kỳ quyết định nào hay thực sự kiểm soát được nhiều thứ đang diễn ra trong game. Không người chơi nào có quyền kiểm soát đối với việc ai thắng hay ai thua.

Điều này dẫn tôi đến khía cạnh quan trọng nhất của “War”: nó không có việc ra quyết định. Trò chơi hoàn toàn thiếu vắng khả năng cung cấp yếu tố này. Việc duy nhất người chơi làm là lật ngửa một lá bài lên rồi đưa nó đi hoặc lấy lá bài của đối thủ tuỳ thuộc vào giá trị của lá bài. Theo Costikyan, đây sẽ là điểm yếu lớn nhất trong “game” này. Chính vì thực tế là không có việc ra quyết định, việc quản lý tài nguyên trở nên cực kỳ đơn giản. Các mục tiêu mang lại cảm giác vô nghĩa vì mọi thứ đều phó mặc cho may rủi. Không có bất kỳ chiến thuật nào dính dáng tới ở đây cả, bởi người chơi cần có khả năng quyết định mọi thứ thì mới tạo ra được chiến thuật. “Game” này rốt cuộc không còn vui nữa chính vì sự thiếu hụt khả năng ra quyết định này.

“War” từng là một trò chơi cực kỳ vui khi tôi còn là một đứa nhóc. Tôi từng ngồi trên giường chơi nó hàng giờ liền với anh chị em của mình. Giờ đây khi đã lớn hơn, tôi thực sự không thể hình dung nổi mình sẽ chơi nó quá mười phút, chứ đừng nói là hơn một tiếng đồng hồ. Tôi hẳn đã tự hỏi tại sao nhưng sau khi phân tích nó, tôi nhận ra đó là vì sự thiếu vắng việc ra quyết định. Biết được điều này, tôi phải tự hỏi có bao nhiêu trò chơi trẻ em thành công mà bên trong chúng lại không hề có yếu tố ra quyết định.

# Những nền tảng quan trọng

Mọi thứ đều dễ dàng hơn khi có một khuôn mẫu hoặc nền tảng để dựa vào mà làm việc. Điều tương tự cũng đúng với thiết kế game. Như chúng ta đã thấy ở các chương khác của giáo trình này, thiết kế một game là công việc vất vả đòi hỏi sự thấu hiểu sâu sắc về nhiều lĩnh vực. Lý thuyết MDA, có thể tìm thấy [tại đây](https://users.cs.northwestern.edu/~hunicke/MDA.pdf), cung cấp cho chúng ta một nền tảng vững chắc để phát triển game. MDA là viết tắt của cơ chế (mechanics), động lực (dynamics) và thẩm mỹ (aesthetics). Việc phân tách game theo cách này giúp việc xây dựng và phân tích chúng trở nên dễ dàng hơn. Lý do nó dễ dàng hơn là bởi phương pháp này tiếp cận việc thiết kế một game từ cả hai phía: người chơi và nhà thiết kế.

Vậy tôi muốn nói gì khi nhắc đến cơ chế, động lực (dynamics) và thẩm mỹ? Cơ chế là các luật chơi của hệ thống giúp game vận hành; động lực (dynamics) là những kết cục phức tạp mà người ta nhận được từ việc các luật chơi hệ thống tương tác với người chơi; và thẩm mỹ là cách người chơi trải nghiệm game (liệu một game có được coi là vui hay không). Từng mảnh ghép này đều có sự liên kết chặt chẽ với nhau. Đây là điều mà các nhà thiết kế game cần cân nhắc kỹ lưỡng khi bắt tay vào làm một game. Cách người chơi trải nghiệm game bị tác động bởi động lực (dynamics) của game và động lực (dynamics) của game lại bị chi phối bởi các luật chơi nền tảng của hệ thống. Các nhà thiết kế cần tạo ra một trải nghiệm cụ thể cho người chơi (thẩm mỹ) bằng cách làm việc từ đầu bên kia (cơ chế).

Để hiểu cách một game bạn thiết kế vận hành như thế nào, bạn cần thấu hiểu nó ở mọi cấp độ. MDA là một cách giúp hiểu được tất cả những yếu tố này kết nối với nhau ra sao. Đó là một phương pháp nhằm cố gắng khắc phục việc không biết trước được người chơi sẽ trải nghiệm game của bạn như thế nào. Nhớ lúc tôi nói các nhà thiết kế làm việc từ phía cơ chế để đạt được tính thẩm mỹ chứ? Điều đó khiến thiết kế game trở nên cực kỳ hóc búa vì chúng ta không biết người chơi sẽ trải nghiệm trò chơi ra sao. Đó là lý do tại sao playtest lại là một phần quan trọng đến vậy của thiết kế game. Đó cũng là lý do tại sao MDA lại quan trọng đến thế.

Bạn sử dụng MDA như thế nào? Liệu có phải chỉ là vấn đề hiểu nó là gì hay không? Có và không. Hiểu MDA là gì có thể hữu ích, nhưng đó chưa phải là tất cả của thiết kế game. Chúng ta có thể sử dụng MDA như một công cụ. Mỗi phần của MDA có thể được dùng như một lăng kính để nhìn nhận một game thông qua đó. Ví dụ, nếu chúng ta nhìn một game qua lăng kính cơ chế, ta sẽ thấy một game rất khác so với khi nhìn nó qua lăng kính thẩm mỹ. Các nhà thiết kế cần xem xét tất cả những lăng kính này từ cả góc độ người chơi lẫn góc độ nhà thiết kế.

Những lăng kính này có ý nghĩa gì? Thẩm mỹ, như đã đề cập trước đó, là cách người chơi trải nghiệm game. Game có vui không? Làm sao chúng ta biết game có vui hay không? Để trả lời câu hỏi này, chúng ta ngừng sử dụng từ “vui” và dùng những từ ngữ mang tính mô tả hơn giúp phân tách thuật ngữ “thẩm mỹ”. Thẩm mỹ có thể mang nghĩa là cảm giác (sự khoái cảm giác quan), giả tưởng (nhập vai tưởng tượng), tự sự (kịch tính, cốt truyện), thử thách (các trở ngại), đồng đội/gắn kết (tương tác xã hội), khám phá (vùng đất chưa biết, thám hiểm), biểu đạt (tự khám phá bản thân), hoặc phục tùng/giải khuây (một cách để giết thời gian). Một game sẽ “vui” nếu nó có một, hoặc sự kết hợp của những yếu tố này. Hầu hết các game đều có sự kết hợp của chúng. Ví dụ, Final Fantasy có yếu tố giả tưởng, tự sự (cốt truyện, kịch tính, v.v.), biểu đạt (tự khám phá bản thân cùng các nhân vật và có lẽ cả chính người chơi), khám phá (người chơi thám hiểm một thế giới rộng lớn chưa từng biết đến ở thời điểm ban đầu), thử thách (có rất nhiều trở ngại như quái vật), và giải khuây (game có thể được chơi chỉ để giết thời gian. Nó cũng có các mini game “vô tri” bên trong các phần chơi lớn hơn). Để người chơi tận hưởng được game, điều quan trọng nữa là game phải có một điều kiện thắng rõ ràng.

Động lực (dynamics) là cách các luật chơi tương tác với người chơi. Động lực (dynamics) sẽ quyết định phần lớn trải nghiệm của người chơi, do đó bạn muốn động lực (dynamics) phải càng cụ thể càng tốt. Hãy nhớ rằng, sẽ luôn có những động lực (dynamics) không lường trước được. Một trong những cách bạn có thể hiểu được động lực (dynamics) là thông qua các hệ thống phản hồi. Chúng có thể cho chúng ta biết cần phải thay đổi điều gì trong thiết kế của một game. Ví dụ, trong board game Monopoly, bạn có một hệ thống phản hồi lặp đi lặp lại như thế này: Tung xúc xắc, đi vào ô đất của chính bạn hoặc của người khác, trả tiền hoặc nhận tiền (thắng/thua), rồi lại tung xúc xắc. Nhìn nhận trò chơi như một hệ thống phản hồi cho chúng ta thấy một người chơi đang nghèo trong Monopoly dễ dàng tiếp tục nghèo mãi như thế nào.

Cơ chế là các luật chơi và hệ thống giúp game vận hành. Cơ chế sẽ tạo ra động lực (dynamics) khi tương tác với người chơi. Ví dụ, trong một game đánh bài, bạn có thể có các cơ chế như xào bài, ăn bài theo lượt (trick-taking) và đặt cược. Điều này sẽ tạo ra động lực (dynamics) lừa phỉnh (bluffing). Việc điều chỉnh cơ chế chắc chắn sẽ làm thay đổi động lực (dynamics) của game. Đây là một lý do lớn giải thích tại sao việc playtest và tinh chỉnh một game lại quan trọng đến vậy.

Như chúng ta có thể thấy, việc thay đổi một khía cạnh nhỏ trong thiết kế của một game có thể làm thay đổi toàn bộ trò chơi. Đây là lý do tại sao MDA lại quan trọng và hữu ích đến thế. Bằng cách nhìn qua từng lăng kính, ta có thể thấy một cách sâu sắc những quyết định của mình dành cho game có thể tạo ra tác động gì. Những hướng dẫn mang tính cấu trúc, hình thức không phải lúc nào cũng cần thiết cho mọi thứ, nhưng nó chắc chắn rất hữu ích cho thiết kế game.
