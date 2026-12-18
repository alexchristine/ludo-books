---
title: "Game | Thế giới | Kiến trúc tính"
subtitle: "Những hướng tiếp cận liên ngành về cấu trúc và cơ chế, level và không gian, mỹ học và tri giác. Bản dịch tiếng Việt của Game | World | Architectonics"
author: ["Marc Bonner (chủ biên)"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác © 2021 các tác giả, Heidelberg University Publishing, giấy phép CC BY-SA 4.0. Bản dịch: Ludo School, chia sẻ theo CC BY-SA 4.0."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {.unnumbered}

Game | World | Architectonics (Heidelberg University Publishing, 2021) là tuyển tập liên ngành về thế giới game như một công trình kiến trúc: chúng được dựng nên thế nào, vận hành ra sao, được cảm nhận và trải nghiệm thế nào. Các tác giả đến từ nghiên cứu game, lịch sử nghệ thuật, kiến trúc, truyền thông, triết học và thực hành thiết kế.

Sau bài dẫn nhập của Marc Bonner, sách chia bốn phần. Phần một bàn về tính chân thực, tính lịch sử và thực hành văn hoá: trải nghiệm trong và về thế giới game, từ bản đồ mod nông trại tới nhiếp ảnh trong game. Phần hai bàn về thế giới mở, skybox, frustum culling, cảnh quan và điều nhịp bằng tầm nhìn. Phần ba bàn về level, mê cung, hành lang và những không gian tự phản chiếu. Phần bốn bàn về tri giác, xúc giác, thực tế ảo và những vùng nằm ngoài ranh giới của bản đồ.

Bản dịch giữ nguyên tên người, tên game, tên sách và tạp chí. Thư mục tài liệu tham khảo, danh mục game và nguồn hình ở cuối mỗi chương được giữ nguyên tiếng Anh để bạn đọc tra cứu. Sách có đủ hình và bảng của bản gốc, kèm nguồn như bản gốc; phần lớn là ảnh chụp game và tư liệu của bên thứ ba, thuộc quyền của các chủ sở hữu tương ứng.

Bản dịch tiếng Việt do Ludo School thực hiện, có đối chiếu với bản gốc, và được chia sẻ theo cùng giấy phép CC BY-SA 4.0: bạn được sao chép, chia sẻ và phỏng theo, kể cả cho mục đích thương mại, miễn là ghi công tác giả và Ludo School, và chia sẻ bản phỏng theo với cùng giấy phép. Giấy phép này không áp dụng cho các hình của bên thứ ba và cho bìa của ấn bản gốc.

Nguyên tác: https://heiup.uni-heidelberg.de/catalog/book/752


## Dẫn nhập: Tầm nhìn (prospect) hướng ra kiến trúc tính (architectonics) của game máy tính và các đặc tính thế giới của chúng

*Marc Bonner*

Tuyển tập này tập hợp các phiên bản viết hoàn chỉnh cũng như các nghiên cứu trường hợp mở rộng từ những bài tham luận tại hội thảo quốc tế kéo dài hai ngày “Kiến trúc tính của thế giới game — Về mỹ học và cơ chế, không gian và địa điểm, nhịp điệu và triết học” tổ chức tại Đại học Cologne vào tháng 3 năm 2019. Các tác giả đóng góp không chỉ đến từ khắp châu Âu mà còn đại diện cho nhiều ngành nghiên cứu đa dạng thông qua lĩnh vực chuyên môn của từng người. Kể ra một số — dù chưa phải tất cả — các lĩnh vực ấy, hội thảo đã đón tiếp các diễn giả từ nghiên cứu truyền thông và nghiên cứu game đến lịch sử nghệ thuật, từ nghiên cứu văn hoá và sử học công chúng đến nghiên cứu văn học, từ triết học và nghiên cứu âm thanh đến mỹ học và nghiên cứu thiết kế, kiến trúc cũng như thiết kế game. Việc quy tụ những cách tiếp cận đa diện xoay quanh các chủ đề về không gian, kiến trúc, nhận thức cũng như kiến tạo thế giới (worldbuilding) trong game máy tính và các đặc tính đặc thù phương tiện của chúng là một thách thức đầy lôi cuốn của cả hội thảo lẫn tuyển tập này. Do đó, các tác giả tập trung vào thế giới game số thông qua một hệ thống chương mục đa dạng, trải rộng từ nghiên cứu lý thuyết nền tảng đến các nghiên cứu trường hợp và các phân tích đọc kỹ. Bằng cách đó, họ bước ra khỏi những lối mòn quen thuộc của nghiên cứu truyền thông và nghiên cứu game, hướng trọng tâm vào các hiện tượng không gian, kiến trúc và mang hình thái thế giới trong văn hoá truyền thông số đương đại. Bởi vậy, cuốn sách không chỉ phù hợp với các học giả về game, truyền thông và văn hoá mà còn mở rộng diễn ngôn của các ngành lân cận bằng những phát hiện mới và các khía cạnh bổ sung.

Trong sự hiện diện phổ khắp mang tính số hoá, hình ảnh và lan truyền ngày nay, kiến trúc không còn nhất thiết phải hiện diện một cách vật thể nữa, mà “luôn đảm nhận vai trò trung giới thay vì tự thân là cứu cánh” (Pallasmaa 2011, 100). Wolfgang Sonne, cùng nhiều học giả khác, khẳng định rằng kiến trúc chỉ thực sự tồn tại trọn vẹn cùng với các hình ảnh, tranh vẽ, đồ hoạ, bản kết xuất, mô hình và mọi loại hình, định dạng trung giới hay biểu đạt nó (2011, 7). Đặc biệt, sự diễn hiện của kiến trúc và nhận thức về các không gian game ba chiều đan quyện chặt chẽ với nhau, bởi sự tương tác mang tính trình diễn trong các môi trường phi tuyến và sự dự phần vào không gian giữ vai trò then chốt. Từ đó, tuyển tập này khởi đi từ nhận định rằng kiến trúc cần được hiểu như một bản lề truyền thông (xem Bonner 2015a; 2015b; 2019). Lập trường này gợi liên hệ một cách phóng khoáng tới luận đề của Hans Hollein rằng mọi thứ đều là kiến trúc (1968). Theo đó, kiến trúc cần được nhìn nhận lại trong những khả năng truyền thông của nó, cũng như cách nó trung giới và điều tiết môi trường đối với người quan sát bằng việc mở ra những địa hạt hành động mới. Nó là một phương tiện chủ đạo (“Agens”) giúp thấu hiểu và tri giác thực tại cũng như các thế giới hư cấu của truyền thông đại chúng: kiến trúc với tư cách là phương tiện bao trùm “vẫn luôn hư cấu hoá thực tại và văn hoá bằng cách biến các bối cảnh sống của con người thành những hình ảnh và ẩn dụ về trật tự và đời sống lý tưởng hoá, thành những tự sự kiến trúc được hư cấu hoá” (Pallasmaa 2011, 19). Theo nghĩa hẹp hơn của tuyển tập này, điều đó cũng chỉ tới kiến trúc tính tương ứng giữa thực tại được xây dựng và các thế giới game số: như một bản lề truyền thông, kiến trúc hoà trộn nhiều lĩnh vực truyền thông và nghệ thuật khác nhau với đời sống thường nhật, gấp chồng chúng lên nhau và khiến chúng có thể bao hàm lẫn nhau (xem Bonner 2015a, 2015b, 2019 và chương trong tập sách này).

Từ điểm nhìn bao quát này, ý niệm về kiến trúc tính (architectonics) có thể được hiểu như những hàm ý kiến trúc của game máy tính nhằm giải quyết hai phương diện: (1) kiến trúc trong thế giới game theo nghĩa sự không gian hoá đặc thù phương tiện, các topos (mô-típ không gian) cấu trúc, bố cục kiến trúc và vai trò (mang tính bối cảnh bao quanh) của kiến trúc, cũng như (2) kiến trúc của chính bản thân game máy tính theo nghĩa tính hệ thống, cấu trúc, các logic đặc thù phương tiện cũng như cơ chế điều phối giữa nhiều thuật toán, cơ sở dữ liệu cùng sự dàn dựng nghe nhìn các thế giới game để được trình diễn trên màn hình. Lev Manovich mô tả quá trình này là sự chuyển mã giữa “tầng văn hoá” và “tầng máy tính” (2002, 45–46), trong khi Frieder Nake chứng minh đầy thuyết phục cấu tạo kép của hình ảnh số gồm hai phần là “bề mặt” (“Oberfläche”) và “hạ mặt” (“Unterfläche”) (2005, 44–48; 2008, 104–106) qua ví dụ về phần mềm đồ hoạ đầu tiên Sketchpad (1962) của Ivan Sutherland. Với những môi trường game ngày càng đồ sộ và phức tạp của game máy tính hiện nay, các thuật toán chỉ tính toán từng mảnh rời của thế giới game và các công trình trong đó nhằm lấp đầy trường nhìn của máy quay ảo. Nhiều kỹ thuật cùng lúc vận hành để dàn dựng một không gian game liền mạch về mặt nghe nhìn và qua đó tạo nên một thế giới mạch lạc.

Như vậy, thuật toán chính là hạ tầng hay khung sườn của kiến trúc tính đặc thù cho game máy tính, còn kiến trúc tính chỉ trạng thái phân mảnh và mang tính tiến trình của một cấu trúc ba chiều phi vật chất nhưng có thể điều hướng, luôn biến đổi không ngừng, cùng toàn bộ các bộ lọc, hiệu ứng, dữ liệu và vật thể được phân bổ vào đó. Juhani Pallasmaa định nghĩa kiến trúc là một phương tiện điều tiết thế giới, tổ chức và chi phối địa hạt hành động của nhân loại (2012, 68). Bởi thế, hoàn toàn không phải là bước nhảy khiên cưỡng khi liên kết cách hiểu nói trên về kiến trúc tính với tính hệ thống và hạ tầng của phần mềm. Theo Manovich, phần mềm “đã trở thành giao diện của chúng ta với thế giới, với người khác, với ký ức và trí tưởng tượng của chính mình — một ngôn ngữ phổ quát qua đó thế giới cất tiếng, và một động cơ phổ quát trên đó thế giới vận hành” (2013, 2).

Andri Gerber phát triển một cách hiểu tương tự về thuật ngữ kiến trúc tính bằng cách đặt nó trong bối cảnh việc Immanuel Kant sử dụng kiến trúc như một ẩn dụ để tư duy về triết học (2019). Kant quan tâm đến chính bản thân hệ thống của các công trình xây dựng, vượt lên trên những ẩn dụ sơ sài chỉ chú trọng vào các đặc tính hình ảnh (sđd., 137). Ông dùng kiến trúc không chỉ như một ẩn dụ để nắm bắt triết học mà còn như một cấu trúc của lý tính đặt trên nền móng vững chắc, điều này dẫn tới một vấn đề bản thể học: chỉ khi hoàn tất công trình thì sự vững chãi của nó mới được chứng minh (sđd., 138). Gerber nhận định rằng “[t]huật ngữ ‘kiến trúc tính’, hay ‘nghệ thuật của các hệ thống’, vì thế bao hàm tính bất khả của cái tiên nghiệm vốn cố hữu trong loại nỗ lực này” (nhấn mạnh trong nguyên bản, sđd.). Do đó, để thấu hiểu trọn vẹn kiến trúc cùng mọi tiêu chí của nó, nó phải được thiết kế, quy hoạch và xây dựng cùng một lúc. Trong thực tế, sự đồng thời ấy là điều bất khả thi. Xét trên phương diện thực hành kiến trúc, Gerber vì vậy kết luận rằng các công trình “luôn mang định mệnh trở thành phế tích” và kiến trúc tính của Kant “đồng nghĩa với một cách hiểu kiến trúc như điều gì đó bất khả và bất ổn” (sđd., 139).

Trong bối cảnh chơi game máy tính, mã nguồn, thuật toán và cơ sở dữ liệu của thế giới game hiện thân cho một bản thiết kế kèm theo các cấu kiện xây dựng tương ứng, hay nói một cách ẩn dụ, thế giới game có thể được hiểu như một phế tích với những mảnh vỡ tháo rời nằm trong “hạ mặt”. Đồng thời, các phần trong cấu trúc level hay địa hình của nó được băng qua và điều hướng bởi một nhân vật người chơi đang tri giác “bề mặt” của thế giới game thông qua điểm ảnh, kết cấu bề mặt, lưới đa giác cùng nhiều chiến lược dẫn đường và hệ thống ý nghĩa đa dạng. Sự kiến tạo hình ảnh của “‘hình ảnh-không gian’” (Günzel 2008, 172) được chi phối bởi trường nhìn hiện tại của nhân vật người chơi, bất kể nó do chính người chơi hay do phần mềm điều khiển. Vì thế, thế giới game chỉ được dàn dựng từng phần hay từng mảnh vỡ, tuỳ thuộc vào trạng thái game hiện hành hoặc vị trí của nhân vật người chơi. Vô số mạch vận hành đồng thời và phức tạp của game máy tính liên tục bện xoắn và tháo gỡ cấu trúc có thể tri giác bằng nghe nhìn của nó, dẫn đến những cặp lưỡng phân tồn tại song hành: được thiết kế/được lập trình, dựng lên/dỡ bỏ, sẵn có trước mắt/lưu trữ trong cơ sở dữ liệu, kiến tạo/giải cấu trúc, ở cận kề/ở cách xa nhân vật người chơi, đi vào/rời khỏi bộ nhớ đệm — đó chính là ‘bản chất’ của những kiến trúc phi vật chất trong/của các thế giới game số.

Hãy tạm lùi lại một bước khỏi điểm nhìn bao quát này để ngoái nhìn dòng thời gian: khi nghiên cứu game dần định hình như một ngành học độc lập, Espen Aarseth đã nhấn mạnh đặc tính không thể thiếu của thế giới game số khi tuyên bố rằng “[h]ơn cả thời gian […] [và] hơn cả hành động, sự kiện hay mục tiêu […] game tôn vinh và khám phá sự biểu đạt không gian như một mô-típ trung tâm và là lẽ tồn tại của mình” (2001, 161). Không lâu sau đó, Ernest Adams phác thảo những suy tư đầu tiên hướng tới việc tìm hiểu The Role of Architecture in Video Games (2002), còn Henry Jenkins sử dụng kiến trúc (hay phải chăng là kiến trúc tính?) như một ẩn dụ để phân loại các đặc tính và kiểu loại không gian game trong Game Design as Narrative Architecture (2004). Tiếp đó, hai ấn phẩm xuất phát từ các cựu học giả của ETH Zurich (Thuỵ Sĩ) đã mở rộng diễn ngôn xuyên ngành giữa lý thuyết và lịch sử kiến trúc, đô thị học và game máy tính: Space Time Play. Computer Games, Architecture and Urbanism: The Next Level (von Borries, Walz và Böttger 2007) và Towards a Ludic Architecture (Walz 2010). Cả hai công trình này đều cung cấp những cái nhìn tổng quan bước đầu và sau đó được phát triển sâu hơn qua chuyên khảo đầy thuyết phục An Architectural Approach to Level Design (2014) của Christopher W. Totten. Chủ đề về không gian game và các đặc tính của nó, cũng như những hàm ý kiến trúc trong/của game máy tính, vẫn giữ vai trò then chốt trong nghiên cứu game — điều được minh chứng qua các tuyển tập mới xuất bản gần đây như Ludotopia. Spaces, Places and Territories in Computer Games (Aarseth và Günzel 2019) và Architectonics of Games Spaces. The Spatial Logic of the Virtual and Its Meaning for the Real (Gerber và Götz 2019), cùng chuyên khảo Phantasmal Spaces, Archetypical Venues in Computer Games (2019) của Mathias Fuchs, bên cạnh vô số bài báo khoa học và kỷ yếu hội thảo khác.

Thuật toán, cơ sở dữ liệu, cấu trúc level và các địa hình phi tuyến chính là kiến trúc tính mang lại — tương tự như kiến trúc ngoài đời thực — “nền tảng cho nhận thức và chân trời của việc trải nghiệm cũng như thấu hiểu thế giới” (Pallasmaa 2012, 19, 44). Điều này cũng đúng với vai trò của không gian được thiết kế, tức kiến trúc trong/của game máy tính: Michael Nitsche khẳng định rằng “[c]ác sự kiện cần được người chơi xác lập và hiện thực hoá trong bối cảnh không-thời gian của chúng. […] Con mắt tất yếu của máy quay ảo khiến những không gian này mang tính điện ảnh, còn sự tương tác khiến chúng có thể tiếp cận được gần giống như các cấu trúc kiến trúc” (Nitsche 2008: 51, 58). Đồng điệu với quan điểm đó, Stephan Günzel hiểu game máy tính là phương tiện truyền thông cho phép “điều hướng nhân tạo” (2008, 172), một nhận định được bổ sung qua lời đúc kết của Gordon Calleja:

> Cần nhận thức rõ một khác biệt quan trọng giữa các cảnh quan mô phỏng mang tính ergodic và các biểu đạt cảnh quan phi ergodic. Dù người ta có thể tưởng tượng việc rong ruổi trong không gian được miêu tả ở một tác phẩm văn học, sự di chuyển ấy chỉ dừng lại ở hình dung trong tâm trí. Để đi từ điểm này sang điểm khác trong một thế giới game, người chơi phải thực sự tự điều hướng con đường của mình chứ không chỉ tưởng tượng ra nó (Calleja 2011, 74).

Do đó, tất cả đều xoay quanh sự chuyển động, băng qua, khám phá và điều hướng — bất kể đó là hoá thân (avatar) trong thế giới game được dàn dựng, hình ảnh số với bản thể kép của nó, hay các thuật toán và tập dữ liệu. Việc chơi game máy tính và trải nghiệm thế giới game phụ thuộc sâu sắc vào sự chiếm lĩnh không gian (chẳng hạn giải đố, thu thập vật phẩm, giải cứu công chúa, chinh phục đỉnh núi) và vào sự tiến triển qua các trạng thái game vốn thường được tạo nhịp bởi từng cửa sổ đơn lẻ hay màn hình cuộn, từng màn chơi riêng lẻ dẫn tới đấu trường đánh trùm, hoặc những “cảnh quan mở” liền mạch (Aarseth 2005, 505) dàn dựng một tính thế giới theo nghĩa thế tục/phi tôn giáo. Tất cả đều xoay quanh sự chuyển động, dù là di chuyển con trỏ trên không gian màn hình và nhấp vào các vật thể trong game thuộc “hình ảnh-không gian”, thực hiện các pha nhảy bục tốc độ cao hay parkour, bị cuốn vào một cuộc tấn công trực diện hay lên kế hoạch xâm nhập chiến lược bằng cách trinh sát, né tránh các NPC thù địch hoặc vùng không gian nguy hiểm thông qua lối chơi hành động lén lút. Vẫn từ điểm nhìn bao quát đã nêu trên, hoàn toàn nhất quán khi vận dụng định nghĩa của kiến trúc sư Thuỵ Sĩ Peter Zumthor về các công trình thực tại vật lý để làm sáng tỏ hơn nữa tính đồng thời và tính mong manh của kiến trúc tính game máy tính. Theo ông, kiến trúc là lớp vỏ và phông nền của dòng đời lướt qua, đồng thời là không gian chứa đựng nhịp điệu của sự chuyển động (2010, 12). Điểm tương đồng là hết sức rõ ràng: lớp vỏ và phông nền chính là các cấu trúc level có thể điều hướng, bước đi và chơi được, cùng với hình học level không thể bước vào nhưng góp phần tạo nên cảnh trí và skybox (hộp trời) bao quanh (để biết thêm về điều này, xem chương của tôi trong tập sách này). Nhân vật người chơi đại diện cho dòng đời lướt qua. Nhịp điệu chỉ các phương thức gameplay — những mô hình chuyển động và sự chiếm lĩnh không-thời gian bắt nguồn từ các cơ chế game đã được lập trình. Một lần nữa, tất cả đều xoay quanh sự chuyển động. Phương thức trải nghiệm không-thời gian phụ thuộc rất lớn vào “động lực giữa con người và môi trường” (Strange và Banning 2001, 75; về việc áp dụng cho truyền thông số, xem McArthur 2016, 6–11; Bonner 2019) được thiết lập bởi các cơ chế gameplay, tô-pô nhiệm vụ (quest) và các topos thể loại. Cuối cùng, khép lại vòng tròn lập luận, kiến trúc tính của game máy tính không chỉ quy chiếu đến các tiến trình chơi cũng như chính bản thân trò chơi mà còn đến hình ảnh số và các quy trình tạo ảnh do thuật toán chi phối của nó (Manovich 2002, 45, 46). Chính mối tương quan được giữ nhịp đến từng mili-giây ấy — vừa dàn dựng một góc nhìn phân mảnh hướng vào thế giới game được sân khấu hoá, vừa mở ra những hướng hành động có giới hạn bên trong nó — đã cấu thành nên kiến trúc tính của thế giới game. Dưới lăng kính Kant về ‘kiến trúc như một hệ thống’ và ‘mô hình tư duy’, Gerber kết luận: “[k]iến trúc tính […] là một trạng thái hơn là một đối tượng, một trạng thái biểu đạt tính bất khả của bản quy hoạch và thân phận phế tích không thể tránh khỏi. […] Theo một nghĩa nào đó, game điện tử đại diện cho cả sự tiến bộ lẫn tính bất khả, bởi nhịp độ của trò chơi không cho phép ngoái nhìn lại phía sau” (2019, 151).

Trong khi vẫn bám giữ tầm nhìn (prospect) từ điểm nhìn bao quát nay đã quen thuộc ấy, sẽ thật thú vị nếu ta hiểu kiến trúc tính của game máy tính ở một bình diện khái quát hơn về nhận thức và hiện tượng học, dưới ý niệm về một ‘thế giới’ — hay tính thế giới theo nghĩa thế tục. Theo cách này, “động lực giữa con người và môi trường” của game máy tính gắn kết không thể tách rời với khái niệm kể chuyện qua môi trường như một phương tiện cốt yếu trong thiết kế game, vốn “tích hợp một cách căn bản nhận thức của người chơi với việc chủ động giải quyết vấn đề, từ đó xây dựng sự gắn kết” (Smith và Worch 2010, 26). Khái niệm kiến tạo thế giới và cách hiểu các tác phẩm hư cấu hay tác phẩm nghệ thuật như những thế giới không hề mới mẻ đối với nghiên cứu văn học, văn hoá, truyền thông và nghiên cứu game (chẳng hạn Goodman 1978; Mitchell 1989; Fuller và Jenkins 1995; Pias 2000, 2017; Wöhler 2005; Finkelde 2007; Pietschmann 2009; Lukas 2013; Yacavone 2010, 2015; Gualeni 2015; Jones 2015; Wolf 2012, 2017; Ryan, Foote và Azaryahu 2016; Asendorf 2017; Reinhard 2018). Năm 1978, Nelson Goodman cho ra mắt Ways of Worldmaking, một công trình nền tảng quan trọng trong đó ông đào sâu vào năm tiến trình tham gia vào việc kiến tạo thế giới — hợp thành và phân giải; phân định trọng lượng; sắp đặt trật tự; lược bỏ và bổ sung; biến dạng (1978, 7–22). Ông định nghĩa việc kiến tạo thế giới là một sự “tái tạo” bởi nó “luôn khởi đi từ những thế giới vốn đã sẵn có trong tay” (sđd., 6) và kết luận:

> Hơn nữa, nếu các thế giới vừa được tạo ra bao nhiêu thì cũng được tìm thấy bấy nhiêu, thì tri nhận cũng vừa là tái tạo bao nhiêu thì cũng là tường thuật bấy nhiêu. Mọi tiến trình kiến tạo thế giới mà tôi đã bàn luận đều đi vào quá trình tri nhận. Như ta đã thấy, tri giác chuyển động thường đồng nghĩa với việc tạo sinh ra nó. Khám phá các quy luật bao hàm cả việc phác thảo chúng. Nhận diện các mô thức phần lớn là chuyện phát minh và áp đặt chúng. Thấu hiểu và sáng tạo luôn song hành cùng nhau (sđd., 22).

Nhảy vọt tới năm 2008, cách hiểu của Goodman về tính sáng tạo, việc kiến tạo thế giới và các đặc tính của thế giới tương hợp với ý niệm về game máy tính của Lars Zumbansen — người đã định nghĩa chúng một cách phê phán là những thế giới trải nghiệm động (“Dynamische Erlebniswelten”) trong bối cảnh diễn ngôn về xã hội sự kiện (2008, 21–32, 102). Như vậy, Zumbansen gián tiếp cộng hưởng với suy tư phê phán công phu của Goodman về mỹ học và “tính đúng đắn” của việc kiến tạo thế giới (1978, 91–133). Kể từ đó, ý tưởng hiểu thế giới game như những sản phẩm — hay ít nhất là đan xen chặt chẽ với chủ nghĩa tư bản hoặc chủ nghĩa tân tự do — đã được thúc đẩy qua nhiều nghiên cứu quan trọng (chẳng hạn Dyer-Whiteford và de Peuter 2009; Möring và Leino 2016; Bailes 2019). Gần đây thôi, Josef Köstlbauer, Eugen Pfister, Tobias Winnerling và Felix Zimmermann đã định nghĩa game máy tính là những cỗ máy thế giới (“Weltmaschinen”) với hàm nghĩa kép: một mặt, chúng sản sinh ra các thế giới ảo nơi người chơi hành động (và tương tác); mặt khác, chúng là những cỗ máy góp phần kiến tạo nên thế giới số hoá toàn cầu hoá được cho là ‘tươi đẹp’ trong thực tại của chúng ta (Köstlbauer et al. 2018, 9). Với cách tiếp cận này, họ chất vấn vị thế được cho là phi chính trị, tách biệt bên ngoài và độc lập khỏi địa điểm của các thế giới game số ngay trong thế giới thực chất đã toàn cầu hoá và số hoá phổ khắp mà ngành công nghiệp game là một phần trong đó. Các chủ biên kêu gọi tư duy lại vai trò và tác động của thế giới game trong xã hội đương đại (sđd.). Một cách vận dụng phê phán khác đối với khái niệm tính thế giới nhằm thấu hiểu, làm việc cùng và phân tích game máy tính dưới góc độ triết học — đặc biệt là chủ nghĩa hiện sinh và hiện tượng học — được Stefano Gualeni đưa ra (2017, 2019). Theo ông, các nhà thiết kế game cấu hình “chân trời khả năng” của người chơi trong một thế giới game cụ thể. Gualeni muốn nhấn mạnh khía cạnh “biên giới” hay sự giới hạn không gian vốn ăn sâu trong thuật ngữ này và phơi bày “quy mô tri giác và tương tác hữu hạn” bên trong một game máy tính (2017, 127). Do đó, khi trải nghiệm một thế giới game ‘lý tưởng’ với mọi khiếm khuyết, sự lặp lại của nó — bất kể mức độ tuyến tính hay phi tuyến tính ra sao — Gualeni còn viết về cảm giác một “nỗi chán chường thế giới” (“Weltschmerz”) nhất định bắt nguồn từ tính thế giới đặc thù phương tiện này (sđd., 117, 125, 131):

> Tôi cho rằng các môi trường số nên được hiểu đúng hơn như những công cụ hiện sinh: không phải như những bối cảnh nơi chúng ta theo đuổi hạnh phúc và sự thoả mãn trọn vẹn, mà như những phương tiện cho phép chúng ta thương thảo nhiều khía cạnh khác nhau trong sự tồn tại của mình (cả cá nhân lẫn tập thể), dưới những diện mạo mới mẻ và bất ngờ. […] [C]húng ta vốn gắn chặt về mặt bản chất với sự bất mãn, và luôn có thôi thúc nội tại muốn khám phá cũng như thử nghiệm những thế giới mới cùng những khả năng tồn tại xa lạ. Các môi trường ảo, theo những cách thức đặc thù của riêng chúng, có thể nói là mang lại chính những trải nghiệm và khả năng ấy. […] [C]húng góp phần vào cuộc đấu tranh hiện sinh của chúng ta, vừa cho phép ta vượt lên một số khía cạnh trong mối quan hệ thường nhật với thế giới hiện thực, vừa mở ra những cách thức mới để ta trải nghiệm và thấu hiểu chính sự bất toàn của bản thân mình (Gualeni 2019, 165).

### Về các chương trong tuyển tập này

Với những phát hiện trên, cấu tạo phức tạp mang tính đặc thù truyền thông của các thế giới game số đòi hỏi nghiên cứu liên ngành phê phán, vượt ra ngoài những khuôn khổ hạn hẹp của từng lĩnh vực nghiên cứu riêng lẻ. Các bài viết trong cuốn sách này nhằm chỉ ra các thế giới game số được cấu thành như thế nào và dưới những phương diện nào, cũng như cách chúng trở nên đáng tin hay bao trùm toàn diện, gây mất phương hướng hay bất an cho người chơi. Do đó, các chương sách không mấy quan tâm đến việc sử dụng hay mô tả một số phong cách kiến trúc nhất định hay các nguyên mẫu lịch sử theo nghĩa lịch sử mô-típ thuần tuý. Thay vào đó, các cấu trúc và cơ chế, các màn chơi và không gian, mỹ học và tri giác được nghiên cứu một cách tổng thể thông qua khái niệm kiến trúc tính (architectonics). Các chương này được chia thành bốn phần. Dù phần lớn các tác giả cùng lúc giải quyết nhiều chủ đề hoặc hướng tiếp cận và vì vậy có thể xếp vào nhiều hơn một trong bốn phần, cách phân nhóm này sẽ giúp tạo cấu trúc và mang lại cái nhìn tổng quan về tính chất liên ngành đa góc nhìn của những chủ đề trọng tâm trong tuyển tập — cụ thể là các hiện tượng mang tính không gian, kiến trúc tính và hình thái thế giới.

Phần một, “Tính chân thực, tính lịch sử và các thực hành văn hoá — Trải nghiệm trong và về thế giới game”, gồm ba hướng tiếp cận đa dạng về tri giác và trải nghiệm trong cũng như về các thế giới game, tập trung vào sự biểu đạt không gian, hình ảnh và sự chuyển thể của thực tại vật lý. Trong chương “Game số lịch sử như những trải nghiệm — Bầu không khí của quá khứ đáp ứng nhu cầu về tính chân thực như thế nào”, Felix Zimmermann hiểu các game máy tính lịch sử theo nghĩa rộng hơn của kinh tế trải nghiệm như những “emodities”, đặc biệt là khi xử lý quá khứ. Ông đặt các thuật ngữ như tính lịch sử, tính chân thực và độ chính xác — cùng các diễn ngôn tương ứng của chúng — vào bối cảnh phê phán gắn với khái niệm thẩm mỹ về bầu không khí. Bằng cách ấy, Zimmermann mở rộng lĩnh vực nghiên cứu game lịch sử sang những địa hạt mới thông qua việc đưa mỹ học và hiện tượng học vào phân tích. Ông cung cấp một phương pháp phân tích nhằm khảo sát thoả đáng các tình huống và môi trường trong bối cảnh lịch sử của game. Derek Price cũng quan tâm đến các thực hành di sản khi khảo sát một dạng nội dung do người dùng tạo đặc thù xoay quanh sự chuyển thể và biểu đạt các cảnh quan văn hoá cùng những nơi chốn có thực. Trong chương “Không gian và nơi chốn nông nghiệp: Nghiên cứu quy mô lớn các bản đồ do người dùng tạo cho Farming Simulator 15”, Price khảo sát các bản mod cũng như những hình ảnh mang tính quốc gia hay văn hoá đại chúng mà người chơi kiến tạo về các vùng miền, bằng cách thu thập và phân tích siêu dữ liệu cùng việc sử dụng các phương pháp ‘đọc từ xa (distant reading)’. Những phương thức đặc thù trong việc dàn dựng bản sắc quốc gia và vai trò của các địa hình riêng biệt trong mô phỏng quản trị nông nghiệp công nghiệp hoá đã dẫn đến những phát hiện gắn bó mật thiết với cộng đồng người chơi. Một dạng nội dung do người dùng tạo khác được Vladimir Rizov khảo sát trong chương thứ ba mang tựa đề “Nhiếp ảnh PlayStation: Hướng tới cách hiểu về nhiếp ảnh trong game”. Ông xem xét lại sự tái trung giới (remediation) của nhiếp ảnh trong game số khi khẳng định rằng nhiếp ảnh trong game phải được hiểu như sự tiếp nối của diễn ngôn nhiếp ảnh nói chung, và ở hình thái hiện tại, nhiếp ảnh là một “hành vi trung gian”. Hiểu theo cách đó, “bản thân các game máy tính […] là một sự tái trung giới căn bản của bức ảnh, của hình ảnh”. Nhờ vậy, Rizov khảo sát một cách phê phán nhiều diễn ngôn và thực hành nhiếp ảnh khác nhau trong cả thế giới game lẫn đời thực nhằm đề xuất một mô hình nghiên cứu và phân tích mới dựa trên hành động game (gamic action) và cơ chế nhiệm vụ (quest).

Bốn chương của phần hai, “Topos, địa hình và tô-pô — Các cấu trúc không gian của thế giới game”, tiếp tục đi sâu nghiên cứu các đặc tính của kiến trúc tính đặc thù truyền thông trong thế giới game số, tập trung vào cấu tạo không gian, tính hệ thống và các cơ chế của một tính thế giới (mang sắc thái thế tục). Trong phần thứ hai của chương “Sảnh hình thế giới: Về kiến trúc tính của skybox thế giới mở và những hàm ý ý thức hệ của thời-không thế giới mở”, Marc Bonner sử dụng khái niệm thời-không (chronotope) của Mikhail Bakhtin để đưa ra một mô hình phân tích hai chiều về động lực không-thời gian của game thế giới mở dưới hai phương diện địa hình và tô-pô. Ông phơi bày một sự chênh lệch quyền lực mang tính ý thức hệ giữa người chơi và nhà thiết kế/nhà phát triển, vốn được khắc ghi vào những cảnh quan mạch lạc của game thế giới mở và qua đó thể hiện trong sự dao động giữa các chế độ chơi khác nhau. Bonner đặt phát hiện này trong bối cảnh khái niệm không gian trơn láng và không gian có khía rãnh của Gilles Deleuze và Félix Guattari. Trước đó, Bonner trước tiên định nghĩa các game thế giới mở như những sảnh hình thế giới (world-shaped hall), viện dẫn Rainer Maria Rilke và Peter Sloterdijk qua ví dụ Cung điện Pha lê (Crystal Palace). Bằng cách ấy, Bonner mang lại cái nhìn thấu đáo về chính các cấu trúc và kiến trúc tính của game thế giới mở, nhấn mạnh chức năng của chúng như nền tảng cho các phân tích tương lai về thế giới game dưới góc độ điều nhịp bằng tầm nhìn. Dù đóng góp này có dung lượng gấp hơn hai lần các chương khác, nó không nhằm trở thành ‘phần cốt lõi chính’ của cuốn sách hay thể hiện một tuyên bố phân cấp nào nói chung. Điều này đơn giản xuất phát từ việc hai lý thuyết đan xen giữ vai trò then chốt trong dự án nghiên cứu ban đầu do DFG tài trợ (dự án đã làm nên hội thảo và tuyển tập này) có cơ hội được trình bày đầy đủ tại đây. Trong chương thứ hai của phần hai, “Quảng trường, khu chợ, quán rượu: Các không gian tranh chấp trong đô thị game nhập vai chơi đơn tân trung cổ”, Krista Bonello Rutter Giappone và Daniel Vella khám phá các nơi chốn và loại hình công trình cụ thể như những topos (mô-típ không gian) bên trong không gian đô thị “tân trung cổ” của các thế giới game. Hai tác giả khảo sát những cấu trúc quyền lực đương đại ẩn giấu bên trong hệ thống ký hiệu trung cổ tưởng chừng xa xôi. Họ kết nối bối cảnh tư tưởng của Christian Norberg-Schulz và Henri Lefebvre cùng nhiều học giả khác, nhằm không chỉ làm sáng tỏ vai trò của người chơi như một du khách mà còn chỉ ra những hàm ý chính trị của các đô thị trong game máy tính và mối liên hệ chặt chẽ của chúng với các diễn ngôn chính trị – xã hội đương đại ngoài đời thực. Trong chương “Hít thở cùng Breath of the Wild — Khái niệm độ thoáng (airness) trong một game thế giới mở”, Cornelia J. Schnaars thực hiện một nghiên cứu trường hợp nhằm làm nổi bật game Zelda mới nhất cùng khái niệm thiết kế về độ thoáng (airness) của Nintendo như một cách tiếp cận mới mẻ, thoát khỏi lối mòn đối với hiện tượng thế giới mở. Bà tập trung vào sự điều hướng, trải nghiệm và quyền chủ động (agency) tổng thể trong một thế giới game phi tuyến tính. Qua việc xác định ba khía cạnh đan cài vào nhau, Schnaars phát triển một cách hiểu về lối dàn dựng đặc thù sự tự do của người chơi, dựa trên thế cân bằng giữa gameplay do người chơi khởi xướng và gameplay do nhà phát triển dẫn dắt, cũng như tiềm năng của nó đối với thiết kế thế giới mở tương lai vượt ra ngoài loạt game Zelda. Đặt trong bối cảnh nghiên cứu của Schnaars và khái niệm điều nhịp bằng tầm nhìn của Bonner,

Rolf F. Nohr chỉ ra thêm một tầng lớp nữa của sự điều hướng và ra quyết định trong không gian game — phần khung xương cốt lõi của các thế giới game. Trong chương “Mê cung: Video game như phương tiện truyền thông của sự ra quyết định”, Nohr khảo sát một cách phê phán logic và cơ chế của mê lộ lẫn mê cung như dạng kiến trúc tính không gian lâu đời và vững chắc nhất nằm bên dưới hầu hết các cấu trúc màn chơi, và do đó bên dưới hầu hết các thế giới game. Ông khẳng định mê cung là hiện thân kiến trúc của “một dạng hệ thống hỗ trợ ra quyết định”, vốn nội tại trong các phương tiện truyền thông thuật toán và xã hội đương đại. Vì thế, Nohr đặt câu hỏi liệu những quyết định mà người chơi đưa ra trong mê cung của các khả năng có thực sự mang tính chủ quan hay không. Như một đặc trưng cốt lõi, mê cung qua đó định hình cấu tạo của không gian game với tư cách phương tiện truyền thông số. Phần đọc kỹ của Nohr về topos không gian quan trọng bậc nhất trong các cấu trúc màn chơi vì vậy tạo thành bước chuyển tiếp sang những khía cạnh trọng tâm của phần tiếp theo.

Tiếp nối sau đó, ba chương của phần ba, “Bản sắc, sự phản tư và những thách thức không gian — Điều hướng các thế giới game tự phản chiếu”, tập trung vào những cách sử dụng không gian và kiến trúc đặc thù truyền thông trong game máy tính dưới góc độ tiềm năng tự phản chiếu và/hoặc siêu phản chiếu của chúng. Phần lớn các chương này là những nghiên cứu trường hợp, không chỉ cho phép đọc kỹ một thế giới game nhất định mà còn minh hoạ rằng các game máy tính ngày nay chủ động nhận thức và đề cập tới chính cấu tạo truyền thông cũng như cấu tạo game của bản thân chúng, và kéo theo đó là vai trò của người chơi. Nối tiếp các đặc tính và phương tiện của mê cung trong chương của Nohr, Hans-Joachim Backe khảo sát sự lạ hoá không gian game và chức năng gây bất an cho người chơi trong chương “Mỹ học của các không gian game phi Euclid — Tính đa ổn định và tính thường tồn của vật thể trong Antichamber và P.T.”. Bằng cách tập trung vào cấu trúc hành lang hay lối đi như những đặc điểm kiến trúc và cấu trúc level quen thuộc, Backe kết hợp các diễn ngôn như nghiên cứu game, khoa học thần kinh và tâm lý học nhằm phân tích các ảo giác thị giác và nghịch lý không gian mà người chơi phải đối mặt. Ở đây, trải nghiệm mất phương hướng không chỉ phá vỡ những hành vi nền tảng vốn được người chơi hình thành từ trải nghiệm thực tại vật lý, mà còn trở thành yếu tố giải trí cốt lõi của những game máy tính như vậy. Trong chương “‘Tôi thích cách ta có thể nhìn thấy đáy vũ trụ từ căn phòng này.’ Kiến trúc thực–ảo trong The Beginner’s Guide của Davey Wreden”, Benjamin Beil quan tâm đến những cấu trúc level dang dở cùng sự phơi bày tính nhân tạo và tính sân khấu của không gian game nói chung. Trong phân tích phê phán của mình, Beil đặt vấn đề về vai trò của kiến trúc trong game, các glitch (lỗi hiển thị) của nó và quyền tác giả của nhà thiết kế game. Từ đó, ông khảo sát ý niệm về không gian game như một không gian triển lãm và như một vật thể — một nền văn hoá vật chất có phần đặc thù nằm xen giữa cái ảo và cái thực. Theresa Krampe đóng góp chương thứ ba của phần ba. Trong “Cỗ máy thế giới: Kiến tạo thế giới tự phản chiếu trong OneShot”, bà khảo sát mỹ học và cơ chế kiến tạo thế giới (worldbuilding) của game indie OneShot. Krampe phân tích một cách phê phán sự mở rộng của thế giới game vượt ra ngoài màn hình chơi game sang các cửa sổ được cho là ‘ngoài thế giới truyện’ trên màn hình máy tính. Bà hiểu sự (giải) kiến tạo thế giới game hai chiều này — thông qua việc phơi bày không gian game khép kín, mã nguồn và cơ sở dữ liệu — như một phần đại diện cho toàn thể (pars pro toto) cộng hưởng với tinh thần thời đại (Zeitgeist) và các đặc tính của game indie ngày nay. Nhờ đó, người chơi phải đối diện với các logic phần mềm của truyền thông số ở cả cấp độ công nghệ, tự sự lẫn nhận thức, và hệ quả là đối diện với chính vai trò của bản thân họ.

Khép lại tuyển tập, ba bài viết của phần bốn, “Âm thanh, công nghệ xúc giác và nghiên cứu nghệ thuật — Những hướng tiếp cận vượt ra ngoài rìa không gian game”, bổ sung một cách đáng kể cho các phần trước của cuốn sách cũng như cho cách hiểu về kiến trúc tính của game máy tính như đã định nghĩa ở trên. Chúng mở rộng chân trời của các hướng tiếp cận nghiên cứu liên ngành đối với không gian game, kiến trúc và các thế giới game. Trong chương mang tựa đề “Âm thanh không biên giới”, Marcus Erbe kêu gọi tập trung phân tích và qua đó trải nghiệm các thế giới game về mặt thẩm mỹ thông qua các tình huống nghe nhìn cùng những mối tương quan đi kèm giữa âm thanh và hình ảnh. Ông viện dẫn Michel Chion cùng nhiều tác giả khác nhằm cho thấy trạng thái của game máy tính với tư cách là phần mềm và một tiến trình luôn biến đổi, vốn “dễ nảy sinh đủ loại quan hệ ngoài ý muốn giữa hình ảnh và âm thanh”. Vì vậy, nghiên cứu thiết yếu của ông soi rọi ánh sáng mới vào cách hiểu về kiến trúc tính của thế giới game thông qua tiềm năng lẫn khiếm khuyết đặc thù truyền thông giữa hình ảnh và âm thanh được tri giác — hai yếu tố cùng nhau dàn dựng nên thế giới game. Carolin Höfler đi xa hơn việc phân tích bản thân các game máy tính để mang đến một nghiên cứu phê phán về vai trò của xúc giác trong nhiều lĩnh vực tương tác người–máy tính. Trong chương “Tiếp xúc hình ảnh. Các hành động xúc giác trong không gian ảo”, bà trình bày những phát triển kỹ thuật hiện nay cho phép tri giác và điều hướng thực tế ảo (VR) thông qua phản hồi xúc giác cũng như phản hồi siêu âm. Cách nhìn mới mẻ này về các không gian ảo giác không chỉ thúc đẩy ý niệm về một không gian số được trải nghiệm vượt ra ngoài vị thế tối thượng vốn có từ lâu của thị giác như giác quan thống trị, mà còn hé mở tiềm năng của thực tế ảo như một địa hạt đa giác quan mang tính xúc giác vượt lên trên thiết bị hiển thị gắn đầu. Höfler quan tâm đến không gian ngưỡng vốn cho phép các tương tác số–vật lý và từ đó tạo nên sự đắm chìm thân thể trong các không gian 3D. Bà lần ngược những phát triển sơ khai về tận lịch sử nghệ thuật khoảng năm 1900 cũng như trường phái Bauhaus cùng các nghiên cứu nghệ thuật của họ về hệ thống phản hồi chạm. Bà chất vấn những điều kiện và xu hướng phát triển kỹ thuật trong các game VR và môi trường nghiên cứu hiện nay bằng cách kết hợp đầy thuyết phục các diễn ngôn về kiến trúc, thiết kế, mỹ học và hiện tượng học. Một thành tựu then chốt trong nghiên cứu của Höfler là lời kêu gọi hướng tới các phương pháp thiết kế thay thế cho các bối cảnh thực tế ảo — hướng tới những kiến trúc xúc giác phế truất vị thế độc tôn của hình ảnh động trên màn hình kính VR, và hướng tới nhu cầu tự định vị lại của người dùng hay chủ thể tri giác trong địa hạt vật lý–ảo. Trong chương “Giấc mơ trong ngôi nhà phù thuỷ: Một hướng tiếp cận bí truyền đối với nghiên cứu game máy tính”, Thomas Hawranke cung cấp bản ghi chép buổi trình diễn diễn thuyết của ông tại hội thảo. Ông kết hợp nghiên cứu học thuật với hướng tiếp cận nghiên cứu nghệ thuật. Tiểu luận đa góc nhìn của ông xoay quanh cuộc chạm trán nổi tiếng với một toà nhà trong truyện ngắn The Dreams in the Witch House của H.P. Lovecraft, một cái nhìn tổng quan đặt trong bối cảnh về lịch sử khoa học và các lý thuyết không gian, cũng như vai trò của người chơi trong thế giới game cùng quyền chủ động của họ trong việc khai thác cạn kiệt hình học màn chơi. Hawranke vươn ra ngoài chân trời phân tích của nghiên cứu game khi không chỉ cung cấp những hình ảnh trực quan hoá cho các vấn đề và kiến trúc được đề cập, mà còn vật lộn với các thực hành thiết kế game và kiến trúc tính của không gian số thông qua lời kêu gọi nghiên cứu nghệ thuật và bí truyền mang tính phê phán. Ông kêu gọi người chơi thực hiện những hành vi lối chơi vượt rào để khảo sát từng ngóc ngách của thế giới game, qua đó khám phá vượt qua những ranh giới nhân tạo có chủ ý để tiến vào vùng chưa biết của địa hạt số — điều có thể mở ra những suy tư về chính bản thân người chơi và thậm chí về thân phận làm người của họ.

### Lời cảm ơn

Hội thảo cũng như ấn phẩm này được tài trợ bởi Quỹ Nghiên cứu Đức (DFG). Vì vậy, tôi xin bày tỏ lòng biết ơn tới hội đồng của Quỹ Nghiên cứu Đức vì đã phê duyệt dự án ban đầu của tôi mang tên “Các cấu trúc thế giới mở: Kiến trúc, cảnh quan đô thị và cảnh quan trong game máy tính” vào năm 2017 — dự án không chỉ giúp tôi có thể toàn tâm tập trung nghiên cứu về game thế giới mở, mà còn cho phép tổ chức hội thảo và xuất bản tuyển tập này.

Tôi cũng muốn gửi lời cảm ơn tới các đồng nghiệp hiện tại và trước đây tại Khoa Văn hoá Truyền thông và Sân khấu thuộc Đại học Cologne vì đã mang lại cho tôi một môi trường làm việc thật sự hiệu quả trong những năm tôi làm giảng viên, đồng thời cho tôi một mái nhà với tư cách nghiên cứu viên. Xin chân thành cảm ơn Pablo Abend, Benjamin Beil, Stephan Packard, Peter Scheinpflug, Hanns Christian Schmidt, Sascha Förster và Tanja Weber.

Hơn hết, tôi không sao cảm ơn cho đủ trợ lý của mình là Anh-Thu Nguyen, không chỉ vì đã hỗ trợ tổ chức hội thảo và xử lý hàng loạt thư từ trao đổi, mà còn vì đã đóng góp vô cùng đắc lực trong quá trình hiệu đính tất cả các bài viết cũng như dấn thân vào những bãi cạn hiểm trở của tiếng Anh–Anh và quy tắc chính tả của nó. Ngoài ra, tôi cũng xin cảm ơn những người phụ trách tại Heidelberg University Publishing đã giúp tuyển tập này thành hình, đặc biệt là Maria Effinger và Anja Konopka.

Bên cạnh đó, tôi xin cảm ơn vợ tôi là Nadine vì đã luôn ở bên tôi suốt bao năm qua, vừa là nhà phê bình quan trọng nhất của tôi, vừa vững vàng như bàn thạch trong những giai đoạn chật vật với đời sống học thuật.

Cuối cùng, tôi muốn bày tỏ lòng biết ơn tới tất cả các tác giả vì đã đóng góp các công trình nghiên cứu và hướng tiếp cận của họ trong hội thảo năm 2019, cũng như đã viết nên những chương sách không thể thiếu cho tuyển tập này. Cảm ơn các bạn vì sự lao động miệt mài và những chủ đề lôi cuốn, qua đó đặt từng viên gạch và lớp vữa xây dựng nên khung sườn của cuốn sách này.

Marc Bonner, tháng 3 năm 2021

**Tài liệu tham khảo**

*Tài liệu*

::: {.biblio}
Aarseth, Espen. 2001. “Allegories of Space: The Question of Spatiality in Computer Games.” In Cybertext Yearbook 2000, edited by Markku Eskelinen and Raine Koskimaa, 152–71. Nykykulttuurin tutkimuskeskuksen julkaisuja/Publications of the Research Centre for Contemporary Culture 68. Jyväskylä: University of Jyväskylä.
:::

::: {.biblio}
———. 2005. “From Hunt to Wumpus to EverQuest: Introduction to Quest Theory.” In Entertainment Computing—ICEC 2005 Conference Proceeding, Lecture Notes in Computer Science, edited by F. Kishino, Y. Kitamura, H. Kato, and N. Nagata. Sanda, Japan, September 19–21. Conference Proceedings, 496–506. Berlin, Heidelberg: Springer.
:::

::: {.biblio}
Aarseth, Espen, and Stephan Günzel, eds. 2019. Ludotopia: Spaces, Places and Territories in Computer Games. Bielefeld: transcript.
:::

::: {.biblio}
Adams, Ernest. 2002. “Designer’s Notebook: The Role of Architecture in Video Games”, gamasutra (Website), October 9. Accessed January 2, 2020. https://www.gamasutra. com/view/feature/131352/designers\_ notebook\_the\_role\_of\_.php.
:::

::: {.biblio}
Asendorf, Christoph. 2017. Planetarische Perspektiven: Raumbilder im Zeitalter der frühen Globalisierung. Paderborn, Leiden, Boston: Wilhelm Fink.
:::

::: {.biblio}
Bailes, Jon. 2019. Ideology and the Virtual City: Videogames, Power Fantasies and Neoliberalism. Winchester, Washington: Zero Books.
:::

::: {.biblio}
Bonner, Marc. 2015a. “Architektur als mediales Scharnier: Medialität und Bildlichkeit der raumzeitlichen Erfahrungswelten Architektur, Film und Computerspiel.” Image: Zeitschrift für interdisziplinäre Bildwissenschaft 21 (1): 5–22. Accessed January 2, 2020. http://www.gib.uni-tuebingen.de/own/journal/upload/5a74255757376eb4a 4602322c55a0458.pdf.
:::

::: {.biblio}
———. 2015b. “Ambiguous Play Pattern: A Philosophical Approach to the Refuge- Prospect Theory in Urban Open World Games by Merging Deleuze/Guattari and de Certeau.” In 9th International Conference on the Philosophy of Computer Games, Meaning and Computer Games. BTK Berlin, October 14–17. Conference Proceedings, 1–16. Accessed October 26, 2019. https://www.academia.edu/24458160/Ambiguous\_ Play\_Pattern\_A\_Philosophical\_Approach\_ to\_the\_Prospect-Refuge\_Theory\_in\_ Urban\_Open\_World\_Games\_by\_Merging\_ Deleuze\_Guattari\_and\_de\_Certeau.
:::

::: {.biblio}
———. 2019. “Piercing all Layers of the Anthroposphere—On Spatialization and Architectural Possibilism in Hitman.” In Architectonics of Game Space: The Spatial Logic of the Virtual and Its Meaning for the Real, edited by Andri Gerber and Ulrich Götz, 215–32. Munich: transcript.
:::

::: {.biblio}
Borries, Friedrich von, Steffen P. Walz, and Matthias Böttger, eds. 2007. Space Time Play: Computer Games Architecture and Urbanism; The Next Level. Basel, Boston, Berlin: Birkhäuser.
:::

::: {.biblio}
Calleja, Gordon. 2011. In-Game: From Immersion to Incorporation. Cambridge, London: MIT Press.
:::

::: {.biblio}
Dyer-Whiteford, Nick, and Greg de Peuter. 2009. Games of Empire: Global Capitalism and Video Games. Minneapolis, London: University of Minnesota Press.
:::

::: {.biblio}
Finkelde, Dominik. 2007. “Die Welt als Bild: Zur Domestizierung der Fremde durch den Kitsch im 19. Jahrhundert am Beispiel von Weltausstellung und Interieur.” KulturPoetik 7, (2): 166–78.
:::

::: {.biblio}
Fuchs, Mathias. 2019. Phantasmal Spaces: Archetypical Venues in Computer Games. New York, London, Oxford: Bloomsbury Academic.
:::

::: {.biblio}
Fuller, Mary, and Henry Jenkins. 1995. “Nintendo® and New World Travel Writing: A Dialogue.” In Cybersociety: Computer- Mediated Communication and Community, edited by Steven G. Jones, 57–72. Thousand Oaks: Sage Publications. Accessed January 2, 2020.: https://web.stanford. edu/class/history34q/readings/Cyberspace/FullerJenkins\_Nintendo.html.
:::

::: {.biblio}
Gerber, Andri, and Ulrich Götz, eds. 2019. Architectonics of Game Spaces: The Spatial Logic of the Virtual and Its Meaning for the Real. Munich: transcript.
:::

::: {.biblio}
Gerber, Andri. 2019. “The Architectonics of Game Spaces, Or, Why you should Play and Design Video Games to become a better Architect.” In Architectonics of Game Spaces. The Spatial Logic of the Virtual and Its Meaning for the Real, edited by Andri Gerber and Ulrich Götz, 135–52. Bielefeld: transcript.
:::

::: {.biblio}
Goodman, Nelson. 1978. Ways of Worldmaking. Indianapolis: Hackett.
:::

::: {.biblio}
Gualeni, Stefano. 2015. Virtual Worlds as Philosophical Tools: How to Philosophize with a Digital Hammer. London, New York, Shanghai: Palgrave Macmillan.
:::

::: {.biblio}
———. 2017. “Virtual Weltschmerz: Things to Keep in Mind While Building Experience Machines and Other Tragic Technologies.” In Experience Machines: The Philosophy of Virtual Worlds, edited by Mark Silcox, 113–33. London, New York: Rowman & Littlefield.
:::

::: {.biblio}
———. 2019. “Virtual World Weariness: On Delaying the Experiential Erosion of Digital Environments.” In Architectonics of Game Spaces: The Spatial Logic of the Virtual and Its Meaning for the Real, edited by Andri Gerber and Ulrich Götz, 153–65. Bielefeld: transcript.
:::

::: {.biblio}
Günzel, Stephan. 2008. “The Space-Image: Interactivity and Spatiality of Computer Games.” In Conference Proceedings of the Philosophy of Computer Games, edited by Stephan Günzel, Michael Liebe, and Dieter Mersch. Potsdam, May 8–10. Conference Proceedings, 170–89. Potsdam: Potsdam University Press. Accessed January 2, 2020. http://pub.ub.uni-potsdam.de/volltexte/2008/2456/.
:::

::: {.biblio}
Hollein, Hans. 1968. “Alles ist Architektur.” Bau: Schrift für Architektur und Städtebau 23 (1/2), 7–16. Accessed October 24, 2019. http://www.hollein.com/ger/Schriften/Texte/Alles-ist-Architektur.
:::

::: {.biblio}
Jenkins, Henry. 2004. “Game Design as Narrative Architecture.” In First Person: New Media as Story, Performance, and Game, edited by Noah Wadrip-Fruin and Pat Harrigan, 118–30. Cambridge, MA: MIT Press.
:::

::: {.biblio}
Jones, Ian Bryce. 2015. “Enough of a World: A Phenomenology of Videogame Weltlichkeit.” PhD thesis, University of Chicago. Accessed January 2, 2020. https://www.dropbox.com/s/eyzua69wnko a9dn/Jones%2C%20Ian%20-%20Enough %20of%20a%20World%20%28Spreads%2C %20Embedded%20Video%29.pdf?dl=0.
:::

::: {.biblio}
Köstlbauer, Josef, Eugen Pfister, Tobias Winnerling, and Felix Zimmermann, eds. 2018. Introduction to Weltmaschinen: Digitale Spiele als globalgeschichtliches Phänomen, 7–26. Vienna: Mandelbaum Verlag.
:::

::: {.biblio}
Lukas, Scott A. 2013. The Immersive Worlds Handbook: Designing Theme Parks and Consumer Spaces. New York, London: Focal Press.
:::

::: {.biblio}
Manovich, Lev. 2002. The Language of New Media. Cambridge, MA, London: MIT Press.
:::

::: {.biblio}
———. 2013. Software Takes Command. New York, London, Oxford: Bloomsbury Academic.
:::

::: {.biblio}
McArthur, John A. 2016. Digital Proxemics: How Technology Shapes the Ways We Move. New York, Bern, Frankfurt am Main: Peter Lang.
:::

::: {.biblio}
Mitchell, Timothy. 1989. “The World as Exhibition.” Comparative Studies in Society and History 31 (2): 217–36.
:::

::: {.biblio}
Möring, Sebastian, and Olli Tapio Leino. 2016. “Beyond Games as political education—neo-liberalism in the contemporary computer game form.” Journal of Gaming & Virtual Worlds 8 (1): 145–61. https://doi. org/10.1386/jgvw.8.2.145\_1.
:::

::: {.biblio}
Nake, Frieder. 2005. “Das doppelte Bild.” In Bildwelten des Wissens: Kunsthistorisches Jahrbuch für Bildkritik 3 (2): 40–50.
:::

::: {.biblio}
———. 2008. “Surface, Interface, Subface: Three Cases of Interaction and One Concept.” In Paradoxes of Interactivity. Perspectives for Media Theory, Human-Computer Interaction, and Artistic Investigations, edited by Uwe Seifert, Jin Hyun Kim and Anthony Moore, 92–109. Bielefeld: transcript.
:::

::: {.biblio}
Nitsche, Michael. 2008. Video Game Spaces: Image, Play, and Structure in 3D Worlds. Cambridge, MA, London: MIT Press.
:::

::: {.biblio}
Pallasmaa, Juhani. 2011. The Embodied Image: Imagination and Imagery in Architecture. Chichester: John Wiley.
:::

::: {.biblio}
———. 2012. The Eye of The Skin: Architecture and the Senses. Chichester: John Wiley.
:::

::: {.biblio}
Pias, Claus. 2000. Computer Spiel Welten. Zürich: Diaphanes.
:::

::: {.biblio}
———. 2017. Computer Game Worlds. Translated by Valentine A. Pakis. Zürich: Diaphanes.
:::

::: {.biblio}
Pietschmann, Daniel. 2009. Das Erleben virtueller Welten: Involvierung, Immersion und Engagement in Computerspielen. Boizenburg: Werner Hülsbusch.
:::

::: {.biblio}
Reinhard, Andrew. 2018. Archaeogaming: An Introduction to Archaeology in and of Video Games. New York, Oxford: Berghahn Books.
:::

::: {.biblio}
Ryan, Marie-Laure; Foote, Kenneth, and Maoz Azaryahu. 2016. Narrating Space / Spatializing Narrative: Where Narrative Theory and Geography Meet. Columbus: The Ohio State University Press.
:::

::: {.biblio}
Smith, Harvey, and Matthias Worch. 2010. “What Happened Here? Environmental Storytelling.” In Game Developers Conference 2010. San Francisco, March 9–13, Conference Proceedings. Accessed January 2, 2020. https://www.gdcvault.com/play/1012647/What-Happened-Here-Environmental.
:::

::: {.biblio}
Sonne, Wolfgang. 2011. Introduction to Die Medien der Architektur, 7–14. Berlin: Deutscher Kunstverlag.
:::

::: {.biblio}
Strange, C. Carney, and James H. Banning. 2001. Educating by Design: Creating Campus Learning Environments That Work, San Francisco: Jossey-Bass.
:::

::: {.biblio}
Totten, Christopher W. 2014. An Architectural Approach to Level Design. Boca Raton, London, New York: CRC Press.
:::

::: {.biblio}
Walz, Steffen P. 2010. Toward a Ludic Architecture: The Space of Play and Games. Pittsburgh: ETC Press.
:::

::: {.biblio}
Wolf, Mark J. P. 2012. Building Imaginary Worlds: The Theory and History of Subcreation. New York, London: Routledge.
:::

::: {.biblio}
———, ed. 2017. The Routledge Companion to Imaginary Worlds. New York, London: Routledge.
:::

::: {.biblio}
Wöhler, Karlheinz. 2005. Erlebniswelten: Herstellung und Nutzung touristischer Welten. Münster: LIT.
:::

::: {.biblio}
Yacavone, Daniel. 2010. “Film Worlds: Zur Neukonzeption von filmischer Repräsentation, Temporalität und Reflexivität.” Rabbit Eye: Zeitschrift für Filmforschung, no. 1, 109–20. Accessed January 2, 2020. http://www.rabbiteye.de/2010/1/yacavone\_film\_ worlds.pdf.
:::

::: {.biblio}
———. 2015. Film Worlds: A Philosophical Aesthetics of Cinema. New York, Chichester: Columbia University Press.
:::

::: {.biblio}
Zumbansen, Lars. 2008. Dynamische Erlebniswelten: Ästhetische Orientierungen in phantastischen Bildschirmspielen. Munich: kopaed.
:::

::: {.biblio}
Zumthor, Peter. 2010. Architektur denken. Basel: Birkhäuser.
:::

# 1. Tính chân thực, tính lịch sử và các thực hành văn hoá: Trải nghiệm trong và về thế giới game

## Game kỹ thuật số lịch sử như những trải nghiệm: Bầu không khí của quá khứ thoả mãn nhu cầu về tính chân thực như thế nào

*Felix Zimmermann*

Tóm tắt Trong chương này, game kỹ thuật số lịch sử được nhận diện như những sản phẩm của nền kinh tế trải nghiệm, có thể so sánh với các hình thức du lịch di sản hay tái hiện lịch sử sống (living history). Với tư cách đó, game kỹ thuật số lịch sử hướng tới việc thoả mãn nhu cầu về tính chân thực. Tiếp theo, tính chân thực được định nghĩa như một cảm giác hơn là một phẩm chất khách quan, và qua đó được tách biệt khỏi độ chính xác. Để gợi lên cảm giác này, một game như Assassin’s Creed Odyssey (Ubisoft Montreal, Quebec 2018) vận dụng các bầu không khí của quá khứ — một khái niệm mới được giới thiệu trong chương này. Cuối cùng, một khung phân tích sơ bộ nằm giữa hai cực tình huống (situations) và cấu hình (constellations) được đề xuất nhằm giúp các nhà nghiên cứu phân tích những bầu không khí như vậy.

Từ khoá Bầu không khí, tính chân thực, độ chính xác, hiện tượng học, sử học công chúng, trải nghiệm, du lịch, di sản, Assassin’s Creed Odyssey

### Dẫn nhập

Để hiểu điều gì khiến người chơi khắp thế giới quay trở lại với loạt game Assassin’s Creed (Ubisoft, 2007–2020) mỗi khi một phiên bản mới trong thương hiệu này ra mắt, tôi đã ghé qua nền tảng phân phối lớn Steam và xem trang cửa hàng của một trong những phiên bản gần đây nhất, Assassin’s Creed Odyssey (Ubisoft Montreal, Quebec 2018). Nền tảng này cho phép người chơi viết đánh giá cho những game họ đã chơi và xếp loại chúng là “Khuyên chơi” (Recommended) hoặc “Không khuyên chơi” (Not Recommended). Vào thời điểm viết bài này, nền tảng cung cấp hơn 33.000 bài đánh giá cho những ai quan tâm muốn tìm hiểu thêm về game — hoặc về những người chơi chúng.^1^ Điều tôi rút ra sau khi mới chỉ lướt qua bề mặt của kho ý kiến đồ sộ này là người chơi có những động cơ hết sức khác nhau khi chơi game này, và hệ quả là có những cách viết rất khác nhau về nó. Điều khơi dậy mối quan tâm của tôi với tư cách là một nhà sử học công chúng là cách người chơi mô tả sự gắn kết của họ với bối cảnh game — vốn kể lại một lịch sử giả tưởng về Chiến tranh Peloponnese và cho phép người chơi đi lại qua vô số hòn đảo Hy Lạp bằng đường bộ, cưỡi ngựa và đi thuyền. Chẳng hạn, trong một bài đánh giá được 1.995 người “thấy hữu ích”, người dùng “steve.marte” viết: “[đ]ược dạo bước trên những con phố của Athens, Argos và Elis giống như thực hiện một chuyến du hành ngược thời gian vậy. Thật kỳ diệu” (2019). Điều lập tức khiến tôi thấy kỳ lạ ở đây là một người rõ ràng không thể nào từng sống vào thế kỷ V TCN lại mô tả trải nghiệm của mình là “thực hiện một chuyến du hành ngược thời gian”. Có vẻ như Assassin’s Creed Odyssey có khả năng — ít nhất là theo cảm nhận của người chơi này — tạo ra một ảo giác thuyết phục về một thời đại khác, thứ trở nên có thể tiếp cận như một thế giới ảo. Ngoài ra, người dùng “ricmadeira” khẳng định rằng “Hy Lạp cổ đại thực sự sống dậy trong game này” (2018), trong khi “Makam” viết rằng “[t]ựa game thực sự mang lại cảm giác và lối chơi như thể bạn đang ở giữa lòng Hy Lạp cổ đại” (2018). Người chơi sau xác định “bầu không khí” của game là “thành tố tuyệt vời nhất trong tất cả” và nhận xét rằng “giống như mọi cuốn sách giáo khoa lịch sử về thời kỳ đó đều bước ra đời thực” (sđd.). Các bài đánh giá rõ ràng đều chia sẻ sự tán thưởng dành cho một dạng trải nghiệm tương ứng với hình dung của họ về cảm giác khám phá các hòn đảo Hy Lạp vào thời kỳ này. Cuối cùng, trong khi người dùng “Abz” đi đến kết luận rằng game “bám sát thần thoại Hy Lạp đúng theo truyền thuyết của nó […] khiến game càng chính xác về mặt lịch sử hơn” (2018), thì mặt khác, “Makam” lại khẳng định rằng “[n]ếu bạn thích bộ phim ‘300’, bạn cũng sẽ yêu thích game này” (2018). Dù điều gì cấu thành nên trải nghiệm được ca ngợi trong những bài đánh giá này đi nữa, nó dường như là sự pha trộn giữa những ảnh hưởng văn hoá đại chúng và những nội dung được xem là “chính xác về mặt lịch sử”.

Trong những trang tiếp theo, tôi sẽ cố gắng phác thảo một khung lý thuyết giúp các nhà nghiên cứu mô tả và mổ xẻ một cách thoả đáng trải nghiệm này về game. Nhằm mục đích đó, trước tiên tôi sẽ mô tả cách game kỹ thuật số lịch sử có thể được hiểu như một phần của “nền kinh tế trải nghiệm” theo phác thảo của Joseph Pine và James Gilmore (1998, 97) — điều thiết yếu để hiểu các hình thức tương tác đương đại với quá khứ. Sau đó, tôi sẽ tiếp tục giải thích cách những game này — với tư cách là những trải nghiệm về quá khứ — có thể được xem như một công cụ thoả mãn nhu cầu về tính chân thực. Theo đó, tôi sẽ cần làm rõ tính chân thực có nghĩa là gì trong bối cảnh game kỹ thuật số lịch sử và vì sao nó cần được tách biệt khỏi các quan niệm về độ chính xác. Tiếp theo, tôi sẽ lập luận rằng tính chân thực là một cảm giác được gợi lên thông qua việc tương tác với các bầu không khí của quá khứ. Cuối cùng, tôi sẽ đề xuất một khung phân tích sơ bộ^2^ nằm giữa hai cực tình huống (situations) và cấu hình (constellations) để phân tích những bầu không khí của quá khứ này khi chúng nảy sinh trong các thế giới game kỹ thuật số.

### Game kỹ thuật số lịch sử như những trải nghiệm

Năm 1998, Pine và Gilmore khẳng định rằng nền kinh tế phương Tây đã bước vào giai đoạn của một “nền kinh tế trải nghiệm đang nổi lên” (1998, 97), được định nghĩa bởi quan niệm rằng bản thân các trải nghiệm là những “sản phẩm kinh tế” xứng đáng áp dụng “phí vào cửa” để điều tiết việc tham gia vào chúng (sđd., 100). Họ mô tả giai đoạn vào cuối thế kỷ XX này như một thời kỳ quá độ, khi trải nghiệm chủ yếu được dùng để tăng cường tiềm năng tiêu thụ hàng hoá và dịch vụ. Tuy nhiên, điều họ hình dung là một nền kinh tế trải nghiệm phát triển trọn vẹn, nơi bản thân trải nghiệm có thể được bán độc lập với “những sản phẩm truyền thống” (sđd., 98). Giờ đây, khoảng hai mươi năm sau, có thể nói rằng họ đã dự đoán chính xác tầm quan trọng ngày càng gia tăng của quá trình hàng hoá hoá trải nghiệm trong thế kỷ XXI. Ý tưởng của họ tương đồng sâu sắc với khái niệm “emodities” của Eva Illouz — sự kết hợp giữa cảm xúc (emotions) và hàng hoá (commodities), và qua đó là sự nạp đầy cảm xúc vào hành vi tiêu dùng (2018, 23). Điều thú vị là Pine và Gilmore đã sớm gợi ý về tiềm năng của “các trò chơi tương tác”, theo cách gọi của họ, trong việc “mang lại những trải nghiệm ngày càng đắm chìm hơn” (1998, 99). Chính theo mạch tư duy này, tôi muốn nhìn nhận game kỹ thuật số lịch sử như một sản phẩm của nền kinh tế trải nghiệm, và theo đó là một sự hàng hoá hoá các trải nghiệm về quá khứ — tức là những emodities.

Ở đây, tôi lập luận rằng game kỹ thuật số lịch sử là những sản phẩm đặc biệt thành công của nền kinh tế trải nghiệm, bởi chúng là phương tiện thoả mãn nhu cầu về những trải nghiệm chân thực — vốn là một phần trong thân phận con người thời hậu kỳ hiện đại. Ở đây, tính hiện đại được hiểu như một “phản ứng […] trước tình trạng hiện đại hoá và những hệ quả của tiến bộ” (Boym 2001, 22). Nói rõ hơn: chính Jean Baudrillard là người khẳng định rằng nhân loại đã bước vào một “tinh vân siêu thực” trong thời kỳ hậu kỳ hiện đại (hay như một số người gọi là hậu hiện đại), với đặc trưng là “sự sụp đổ vào bên trong của phương tiện truyền thông và của cái thực” (1994, 82). Tính siêu thực (hyperreality) ở đây chỉ quan niệm rằng bản thân tính toàn vẹn của các biểu đạt bị đặt nghi vấn khi chúng không còn quy chiếu đến thực tại nữa mà quy chiếu về chính mình, rốt cuộc tạo ra một ảo giác về thực tại — “một cái thực không có cội nguồn” (sđd., 1) — và do đó là một cái siêu thực. Mục đích của tôi ở đây không phải là đi theo “chủ nghĩa bi quan ảm đạm” của Baudrillard (Dow 2013, 225), mà là chỉ ra một cách ít cực đoan hơn sự bất định ngày càng gia tăng trong các tương tác thường nhật của con người trên toàn thế giới, khi họ hoài nghi những thông tin họ tiếp nhận, những hình ảnh họ thấy hay những mối quan hệ họ có — một phần không nhỏ xuất phát từ sự thành công của các phương tiện truyền thông kỹ thuật số (Kerz 2017, 34). Thêm vào đó, như Zygmunt Bauman — một nhà quan sát phê phán về tính hiện đại — nhận xét, đó còn là sự thất bại của nhà nước trong việc hỗ trợ đầy đủ cho công dân, thay vào đó buộc họ phải đối mặt với những thách thức của cuộc sống bằng “những nguồn lực (trong phần lớn trường hợp là hết sức thiếu thốn) của riêng mình” (2017, 42). Cái được cho là tất yếu phải xem những người đồng trang lứa như đối thủ cạnh tranh trong cuộc chiến giành một chỗ đứng dưới ánh mặt trời đã bào mòn ngay cả sự chắc chắn căn bản vốn từng có thể tìm thấy trong tiếp xúc trực diện với người khác (MacCannell 1999, 91). Không đi sâu thêm vào chủ đề vốn rất rộng lớn này, nhằm phục vụ lập luận của mình, tôi muốn kết luận rằng cá nhân hiện đại phải đối diện với những điều chắc chắn trở nên mong manh, rạn vỡ, và do đó chịu đựng những “cảm giác thiếu hụt” (Vidon et al. 2018, 63). Như một phản ứng, cá nhân khao khát tìm lại cái thực, cái không qua trung gian, cái không bị lọc — hay nói ngắn gọn: cái chân thực (xem Zimmermann 2020).

Do đó, tính chân thực là một “khái niệm khủng hoảng” ngày càng có tầm quan trọng từ nửa sau thế kỷ XX và nổi bật ở chức năng kép được giả định của nó: vừa là triệu chứng của cuộc khủng hoảng vừa phác hoạ ở trên, vừa là phương thuốc chữa trị (Knaller và Müller 2006, 10–11). Khắc sâu trong cuộc tìm kiếm tính chân thực là hy vọng tìm thấy sự chắc chắn giữa một thời đại bất định. Khi tương lai hiện ra ảm đạm và đầy rẫy âu lo về triển vọng nghề nghiệp, những mối quan hệ bền lâu hay thậm chí cả khí hậu, cá nhân hiện đại tìm về quá khứ. Quá khứ ấy dường như không hề mất đi và vĩnh viễn bất khả tiếp cận, mà là một “bức ảnh chụp khoảnh khắc hoàn hảo” (Boym 2001, 49) có thể được tái dựng để mang cái chân thực trở lại hiện tại. Các thực hành di sản như du lịch di sản (Chhabra et al. 2003), tái diễn lịch sử (re-enactment) (Daugbjerg 2016) hay các bảo tàng tái hiện lịch sử sống (Kerz 2017) đều dốc sức cho công cuộc tái dựng này, nhằm “biến quá khứ thành thứ có thể đến tham quan được” (Macdonald 2013, 18). Nhờ vậy, chúng mở ra những trải nghiệm chân thực cho du khách — những người tận dụng sản phẩm này của một nền kinh tế trải nghiệm phát triển để thoả mãn nhu cầu của mình.

Tôi muốn nhấn mạnh vai trò của game kỹ thuật số như một hình thức tương tác với quá khứ mà ta chỉ có thể thấu hiểu khi đặt chúng trong bối cảnh của các thực hành di sản khác, và theo đó xem chúng là một dạng thức đặc thù của những thực hành ấy. Erik Champion đã thực hiện những nghiên cứu giá trị về vấn đề này khi khẳng định rằng game kỹ thuật số tham gia vào các quá trình của “di sản ảo” (2015, 95); tương tự, Adam Chapman cũng cho rằng một số game “có khả năng mở ra lối tiếp cận tới các trải nghiệm di sản” (2016, 177). Đi theo một hướng phần nào tương đồng, tôi muốn khẳng định rằng game kỹ thuật số lịch sử là những sản phẩm của nền kinh tế trải nghiệm hướng tới việc kiến tạo những trải nghiệm chân thực — điều dẫn tới câu hỏi một trải nghiệm chân thực đầy thuyết phục được hiện thực hoá như thế nào trong một game kỹ thuật số như Assassin’s Creed Odyssey.

### Tính chân thực như một cảm giác

Tính chân thực lịch sử được thảo luận sôi nổi và thường có phần quá âu lo trong bối cảnh game kỹ thuật số.^3^ Tuy nhiên, dù một số nhà nghiên cứu chỉ ra rằng “phương tiện trò chơi điện tử ngày càng coi tính chân thực và độ chính xác là hai khái niệm tách biệt chứ không phải hai mặt của cùng một đồng xu” (Sweeting 2019, 65), vẫn tồn tại sự nhầm lẫn đáng ngại về ranh giới giữa độ chính xác và tính chân thực. Chẳng hạn, trong nghiên cứu đầy lôi cuốn của mình, Tara Jane Copplestone viết rằng “độ chính xác” mang tính “quan hệ, chủ quan và phụ thuộc vào các bên liên quan, hình thức truyền thông được sử dụng và mục đích của bản tường thuật” (2017, 417) — một định nghĩa dường như phù hợp với thuật ngữ “tính chân thực” hơn. Ở đây, điều quan trọng là phải phân biệt giữa ‘tính chân thực của khách thể’ (object authenticity) một mặt và ‘tính chân thực của chủ thể’ (subject authenticity) mặt khác. Thuật ngữ đầu tiên đề cập đến việc kiểm chứng thực nghiệm về tính nguyên bản và có ý nghĩa quan trọng đối với các ngành khoa học bổ trợ của sử học hoặc đối với khảo cổ học khi truy tìm nguồn gốc của một hiện vật nhất định (Pirker và Rüdiger 2010, 14). Thuật ngữ thứ hai thường chỉ ý niệm sống thật với chính mình, hành động đúng theo bản chất thực của mình (Saupe 2016). Tôi muốn theo một nghĩa khác của ‘tính chân thực của chủ thể’, hay đúng hơn — để tránh nhầm lẫn — là một ‘tính chân thực chủ quan’ (subjective authenticity) vốn đã được tinh chỉnh hiệu quả trong ngành nghiên cứu du lịch (Wang 1999; Olsen 2002; Chhabra et al. 2003; Vidon et al. 2018). Đây không phải nơi để trình bày chi tiết vô số lý thuyết về dạng tính chân thực này vốn đã phát triển từ nửa sau thế kỷ XX. Tuy nhiên, điều quan trọng là cần lưu ý cách các chiều kích chủ quan của tính chân thực được lý thuyết hoá trong lĩnh vực nghiên cứu chuyên biệt này. Dựa trên Ning Wang, người từng mô tả tính chân thực như một “trạng thái hiện hữu của Tồn tại” (1999, 352), Kjell Olsen nhấn mạnh rằng những “cảm giác […] tương ứng được kiến tạo trong một quá trình xã hội” (2002, 164), qua đó ông khích lệ các nhà nghiên cứu chú ý đến những quá trình cho phép các cảm giác về tính chân thực như thế nảy sinh. Một cách khái quát, tôi cho rằng chỉ bằng cách vận dụng góc nhìn hướng tới quá trình như vậy — nhằm phơi bày các cấu trúc quyền lực, phương thức dàn dựng và mối quan hệ giữa các tác nhân — ta mới có thể kiểm soát được gánh nặng thuật ngữ đa nghĩa của khái niệm tính chân thực.^4^ Theo nghĩa này — và đây dường như là điểm đồng thuận chung của nghiên cứu về tính chân thực lịch sử — không thể tách bạch rạch ròi giữa các chiều kích khách quan và chủ quan của tính chân thực. Thay vào đó, nghiên cứu hiện nay tập trung vào cách những chiều kích này tương tác và đan quyện vào nhau (xem Sabrow và Saupe 2016, 11). Một cách thức để chúng tương tác chính là thông qua các bầu không khí của quá khứ, như tôi sẽ lập luận dưới đây. Khi tập trung vào thế giới game kỹ thuật số, tôi chịu ảnh hưởng từ những đóng góp giá trị của khái niệm “tính chân thực có chọn lọc” (selective authenticity) do Andrew J. Salvati và Jonathan M. Bullinger đề xuất (2013) cùng lý thuyết về “tính lịch sử cảm xúc” (affective historicity) của Tobias Winnerling (2014).

Nói rõ ra: không thể có tính chân thực của khách thể trong một game kỹ thuật số, bởi mọi vật thể, dù chi tiết đến đâu, luôn chỉ là một sự mô phỏng. Dẫu vậy, điều làm vấn đề thêm phức tạp là game kỹ thuật số thường quy chiếu tới tính chân thực của khách thể và tạo ra ảo giác rằng chúng có thể đạt tới dạng tính chân thực đó. Ở đây, thuật ngữ ‘độ chính xác’ một lần nữa trở nên quan trọng. Nó mô tả quá trình quy chiếu tới những vật thể chân thực về mặt khách thể — nghĩa là những vật thể trong thế giới thực đã được kiểm chứng — bằng cách mô phỏng chúng sát sao nhất có thể. Các kỹ thuật như bump mapping hay screen space reflections được sử dụng trong những game engine tiên tiến để hiện thực hoá sự mô phỏng này (xem chẳng hạn Bonner 2014, 219). Ngoài ra, độ chính xác cũng thường được dùng để mô tả mức độ tuân thủ của một game đối với những ‘sự kiện’ đã được khoa học lịch sử kiểm chứng. Như Copplestone chỉ ra, lý lẽ đằng sau điều này nằm ở uy quyền của hiện vật hay sự kiện đã được kiểm chứng và ở quyền năng của nó trong việc ngược lại xác chứng bối cảnh và tự sự của một game. Bà viết rằng “[đ]a số cả người chơi lẫn nhà sáng tạo trò chơi điện tử […] đều gắn kết các biểu đạt chính xác với uy quyền của những thành quả này” (Copplestone 2017, 421–22), và qua đó hé lộ một cấu trúc quyền lực quan trọng đang vận hành trong game kỹ thuật số. Vì thế, điều quan trọng là cần hiểu ý niệm về biểu đạt chính xác trong thế giới game kỹ thuật số như một quá trình chứng thực (authentication). Độ chính xác và tính chân thực không bao giờ là một. Chính cảm giác về tính chân thực mới là điều quyết định sau cùng và là yếu tố xác định liệu một người chơi cụ thể có chấp nhận một game cụ thể như một sự phô diễn chân thực về một thời kỳ nhất định hay không. Độ chính xác là một phương tiện nhằm gia tăng khả năng nảy sinh cảm giác về tính chân thực. Theo nghĩa này, và đặc biệt trong bối cảnh thế giới game kỹ thuật số, độ chính xác lệ thuộc vào tính chân thực — nó là yếu tố kích hoạt hoặc khuếch đại cho tính chân thực chứ không phải là mục đích tự thân.

Ở đây, tôi cần bổ sung rằng độ chính xác không mặc nhiên đồng nghĩa với việc tuân thủ hiện trạng nghiên cứu của các ngành khoa học lịch sử. Việc chính xác so với những hình dung về quá khứ thấm đẫm văn hoá đại chúng hay so với những kiến thức có thể đã lỗi thời học được ở trường — nói ngắn gọn là so với một “diễn ngôn sơ cấp” (Winnerling 2014, 159) — cũng có thể làm tăng cơ hội nảy sinh cảm giác về tính chân thực. Hơn nữa, ngoài độ chính xác, còn có những quá trình khác đang vận hành trong game kỹ thuật số lịch sử góp phần tạo nên cảm giác về tính chân thực. Cảm giác về tính chân thực thậm chí vẫn có thể nảy sinh ngay cả khi người tham gia vào một trải nghiệm cụ thể hoàn toàn ý thức được rằng không hề có hiện vật đã kiểm chứng nào hiện diện, hoặc tính chân thực của khách thể được giả định kia chỉ là ảo giác (Vidon et al. 2018, 62–63). Trong những trang tiếp theo của bài viết này, tôi muốn khẳng định rằng chính sự tương tác với những bầu không khí của quá khứ đầy thuyết phục mới là điều cho phép các cảm giác về tính chân thực nảy sinh.

### Bầu không khí của quá khứ

Bầu không khí của quá khứ là phương tiện quan trọng nhất có khả năng tạo ra cảm giác về tính chân thực. Hiểu được cách chúng được kiến tạo và cách chúng tác động đến người tham gia — hay trong trường hợp cụ thể này là người chơi — đồng nghĩa với việc hiểu được vì sao các trò chơi số mang đề tài lịch sử có thể trở thành những thực hành di sản có sức ảnh hưởng và thành công, bất chấp thực tế rằng chúng không thể triển khai tính chân thực vật thể “thật”. Như đã trình bày ở trên, tôi muốn hiểu tính chân thực như một cảm giác. Trong trường hợp của trò chơi số, cảm giác này có thể được mô tả sâu hơn là một cảm giác “như thể” đầy thuyết phục (Kerz 2017, 126), bởi địa vị là một bản mô phỏng của trò chơi số là điều không thể chối cãi, ngay cả đối với người chơi đắm chìm nhất. Do đó, như Konrad Wojnowski nhận định, trò chơi số “không mô phỏng một thế giới thực mà khiến chúng ta quen dần với chính bản mô phỏng như là thực” (2018, 91) — điều này, một lần nữa, không hàm ý rằng cảm giác về tính chân thực là bất khả thi. Trái lại, thông qua việc tạo ra các bầu không khí, bản mô phỏng hoàn toàn có thể đáp ứng những nhu cầu về tính chân thực.

Như Gernot Böhme viết, “Bầu không khí lấp đầy không gian; chúng toả ra từ sự vật, từ các tổ hợp sự vật và từ con người” (2017, 25). Khá tương đồng với Christina Kerz, tôi muốn hiểu bầu không khí như một phương tiện kết nối các chủ thể tri giác với môi trường xung quanh ở bình diện hiện tượng học (2017, 55–58). Như Kerz, khi dẫn lại Jean-Paul Thibaud, đã viết trong nghiên cứu sâu sắc của bà về địa điểm tái hiện lịch sử sống (living history) Colonial Williamsburg tại bang Virginia của Hoa Kỳ: “chúng ta không cảm nhận bản thân bầu không khí, mà tri giác một tình huống theo bầu không khí mà thân thể sống của chúng ta đang đắm chìm trong đó” (2016, 916). Điều này nhấn mạnh rằng bầu không khí có thể làm thay đổi sự đánh giá của chúng ta đối với một không gian nhất định — dù đó là không gian thực hay không gian ảo. Việc thực sự có thể tương tác với bầu không khí của các thế giới ảo đã được Marc Bonner (2014, 213) và chính tôi (Zimmermann 2019, 53–62) lập luận, dựa nhiều vào thảo luận hiện tượng học của Rune Klevjer về sự gắn kết giữa người chơi và hình đại diện (avatar) (2012). Để tránh sa vào một thảo luận dài dòng tại đây, tôi xin khẳng định rằng người chơi có khả năng mở rộng “không gian thân thể” của mình vào trong các thế giới ảo của trò chơi số (Klevjer 2012, 23).

Bầu không khí là một phương tiện được sử dụng để tạo ra những cảm giác nhất định trong những bối cảnh nhất định, chẳng hạn cảm giác về tính chân thực trong bối cảnh của các trò chơi số lịch sử. Chúng được kiến tạo bởi “những người lao động thẩm mỹ”, theo cách gọi của Böhme (2017, 73), vốn có thể chỉ bất kỳ ai tham gia vào quá trình sản xuất trò chơi số, bao gồm các hoạ sĩ thiết kế level và môi trường, cũng như các nhà thiết kế giao diện người dùng hay âm thanh. Bầu không khí của quá khứ là một biểu hiện đặc thù của phương tiện “bầu không khí”, được tạo ra nhằm đáp ứng nhu cầu về tính chân thực bằng cách thiết kế trò chơi sao cho nó mang lại thành công một bản mô phỏng thuyết phục về một thời gian và không gian cụ thể. Để nắm bắt bầu không khí về mặt phân tích, điều tối quan trọng là phải hiểu rằng chúng luôn được tri giác như một “ấn tượng tổng thể” (“Totaleindruck”) và chỉ có thể được mổ xẻ thành các bộ phận cấu thành về sau (Kerz 2017, 58). Do đó, quá trình phân tích có thể được mô tả như một sự chuyển dịch từ một tình huống nhất định sang một tổ hợp (constellation).

Để đưa ra một ví dụ về cách tiến hành phép phân tích tổ hợp: trên đường tiến về bến cảng Naxos trên hòn đảo cùng tên, người chơi Assassin’s Creed Odyssey bước vào một bầu không khí của quá khứ nhất định mà tôi muốn mô tả là êm đềm và ấm áp (tuỳ thuộc vào thời gian trong game và trạng thái của trò chơi). Bầu không khí này, được trải nghiệm như một ấn tượng tổng thể của tình huống, nhuốm màu cho sự tương tác với thế giới game mà người chơi không nhất thiết phải chủ động suy ngẫm về khung cảnh xung quanh (» Hình 1).

Rất khó có thể xác định chính xác người chơi đang làm gì, nghĩ gì hay cảm thấy gì khi đi tới ngã tư này trong game, và việc suy đoán về điều đó mà không tiến hành các nghiên cứu tiếp nhận và nghiên cứu người dùng công phu sẽ chỉ là một nỗ lực vô ích. Người chơi có thể đang chạy trốn khỏi lực lượng thù địch, họ có thể đang cố gắng chạy về tàu càng nhanh càng tốt, hoặc họ có thể đang tìm một nơi để tản bộ và ngắm hoàng hôn — đó là còn chưa tính đến những bối cảnh chơi khác nhau trong thế giới thực. Toàn bộ ý tưởng của phép phân tích tổ hợp là nhằm vượt qua những khả năng bất định mang tính

*Hình 1. Một tình huống. Đảo Naxos trong Assassin’s Creed Odyssey (Ubisoft 2018).*

![](img/cap-01.jpg)

*Hình 2. Một tổ hợp. Đảo Naxos trong Assassin’s Creed Odyssey (Ubisoft 2018).*

![](img/cap-02.jpg)

chủ quan này, để thay vào đó tập trung vào phía khách thể, tức các yếu tố chuyên biệt cấu thành nên bầu không khí đang xét. Phía khách thể này có thể được gọi là “tiềm năng bầu không khí” của một tình huống “mà mọi cá nhân đều có thể khám phá” (Kerz 2016, 916). Trọng tâm chính của khái niệm bầu không khí của quá khứ là xem “tiềm năng bầu không khí” này như một phương tiện hướng tới một mục đích: sự xác thực thế giới game.

Vì vậy, thay vì suy đoán xem một tình huống có thể được người chơi tri giác như thế nào hoặc không được tri giác ra sao, cần phải chuyển hoá tình huống này thành một tổ hợp và qua đó thay đổi góc nhìn đối với nó (xem Kerz 2017, 65; Schmitz 2018, 53). Phép phân tích tổ hợp cho phép các nhà nghiên cứu hiểu được cách một bầu không khí của quá khứ nhất định đã được những người lao động thẩm mỹ tương ứng kiến tạo ra sao. Mục tiêu của nó là làm sáng tỏ tay nghề tạo dựng một bầu không khí của quá khứ.

» Hình 2 cho thấy cách một cái nhìn phân tích đối với tình huống vừa nêu chuyển hoá nó thành một tổ hợp các yếu tố làm tăng hoặc giảm cơ hội hình thành một bầu không khí của quá khứ thành công. Ấn tượng tổng thể, vốn là phương thức vận hành của trải nghiệm bầu không khí, được tách giải thành một cái nhìn phân tích vào các chi tiết. Những yếu tố được đánh dấu bao gồm giao diện người dùng (màu đỏ), skybox (hộp trời) (màu vàng), kiến trúc (màu xám), một bức tượng cẩm thạch (màu ngọc lam), hệ thực vật (màu cam), các chất liệu bề mặt mặt đất khác nhau (màu xanh lá), các NPC đang nhảy múa (màu xanh dương) và hình đại diện (avatar) (màu nâu). Những yếu tố này (cùng với các yếu tố khác) tác động đến bầu không khí và, thông qua avatar, cho phép chính người chơi tác động lên nó — cũng như chuyển sang một tình huống khác theo ý muốn. Không đi quá sâu vào chi tiết tại đây, tôi muốn nêu một vài nhận xét bước đầu về chức năng và tầm quan trọng của một số yếu tố này: giao diện người dùng có khả năng gây tổn hại nghiêm trọng đến bầu không khí của quá khứ vì nó có thể được nhận diện là hoàn toàn ngoài thế giới truyện, do đó không thuộc về bản thân thế giới game. Tuy nhiên, điều đáng chú ý là Assassin’s Creed Odyssey sử dụng một giao diện người dùng tinh giản, khiến tôi giả định rằng tác động của nó lên các bầu không khí nảy sinh có thể coi là tối thiểu. Một điểm thú vị nữa là cách Assassin’s Creed Odyssey cho phép người chơi tuỳ chỉnh và thậm chí ẩn hoàn toàn giao diện, điều này có thể giúp những người chơi đặc biệt mong muốn dấn thân vào các trải nghiệm chân thực về quá khứ cá nhân hoá trò chơi theo nhu cầu của họ. Skybox ấn tượng của trò chơi cũng rất đáng quan tâm vì nó có xu hướng chỉ hiển thị những cảnh hoàng hôn đẹp nhất, qua đó phủ lên khung hình ảo một sắc đỏ ấm áp. Nhìn lại cách Svetlana Boym mô tả quá khứ như một “bức ảnh chụp hoàn hảo” (2001, 49), có thể thấy hợp lý rằng ngay cả vẻ hoàn mỹ siêu thực của cảnh hoàng hôn rực rỡ này cũng đóng một vai trò quan trọng trong việc kiến tạo một bầu không khí của quá khứ có khả năng xác thực thế giới game. Một yếu tố quan trọng khác, mà ảnh chụp màn hình này không thể truyền tải được, là âm thanh. Khi tương tác với trò chơi, người chơi sẽ được bao quanh bởi tiếng người nói chuyện hoà quyện với tiếng dế kêu từ xa trong khi lá cây gần đó xào xạc trong gió. Nhắc lại nhận định của Konrad Wojnowski rằng trò chơi “khiến chúng ta quen dần với chính bản mô phỏng như là thực” (2018, 91), tôi muốn nhấn mạnh ở đây rằng những cảnh quan âm thanh như vậy có giá trị vô cùng to lớn đối với bầu không khí của quá khứ nếu chúng muốn khơi gợi thành công cảm giác về tính chân thực, bởi người chơi không chỉ kỳ vọng quá khứ trông có vẻ hợp lý mà còn phải nghe có vẻ hợp lý nữa.^5^

Cuối cùng, kiến trúc nên được xem là một “phương tiện trong lòng một phương tiện: nó tạo nhịp điệu và điều tiết trải nghiệm của chúng ta về thế giới” (Bonner 2019, 216). Do đó, nó không tác động đến bầu không khí theo cách tương tự như âm thanh hay ánh sáng, mà đúng hơn là dung hợp những yếu tố này và dẫn hướng chúng. Kiến trúc quyết định cách người chơi di chuyển xuyên qua không gian, nó đưa ra “những gợi ý chuyển động” (Böhme 2017, 19),^6^ và qua đó trở thành một công cụ thiết yếu để những người lao động thẩm mỹ đảm bảo rằng các bầu không khí được trải nghiệm đúng như dự định — ít nhất là trong phần lớn thời gian. Cụ thể hơn khi liên hệ với tình huống được thể hiện ở » Hình 2: công trình đền thờ nhìn thấy ở bên phải có tiềm năng bầu không khí mạnh mẽ vì nó vận hành như một sự mô tả khá chính xác về một ngôi đền Hy Lạp cổ đại. Theo nghĩa này, nó hoạt động như một “nhà kho trang trí” (“decorated shed”) bởi nó phát huy tác dụng thông qua mặt tiền được thiết kế chuyên biệt của mình (xem chẳng hạn Böhme 2018, 139). Trái ngược với một số công trình khác trong game, kiến trúc đền thờ đang xét không thể đi vào bên trong và do đó có thể bị phê phán là một “vỏ rỗng” (Götz 2019, 206) hay thậm chí là một “giả kiến trúc” (“architectoid”) mà Götz nhận định là bám chặt vào “những sáo ngữ chủ yếu mang tính thị giác” (sđd., 205). Dẫu vậy, những “sáo ngữ” này vẫn đảm nhiệm một chức năng bầu không khí và đóng góp vào tiềm năng bầu không khí của tình huống. Đồng thời, và có lẽ còn quan trọng hơn nữa, công trình này tạo nhịp điệu cho trải nghiệm của người chơi và cho cách bầu không khí của quá khứ dần mở ra. Trong tình huống được minh hoạ, nó mở ra một tuyến tầm nhìn trực tiếp hướng về phía hoàng hôn và khuyến khích người chơi đi theo con đường tiến về bến cảng. Nó điều tiết các hiệu ứng ánh sáng và bóng đổ lên bầu không khí, đồng thời định trước (ở một mức độ nhất định) cách người chơi chuyển tiếp sang bầu không khí tiếp theo. Cuối cùng, công trình này còn có ý nghĩa như một “tô-pô mang tính trò chơi” (“ludic topology”) (Aarseth 2019, 131), chẳng hạn khi nó có thể đóng vai trò một điểm nhìn bao quát có thể leo lên được để người chơi quan sát toàn cảnh và qua đó dễ dàng tiếp xúc với tiềm năng bầu không khí của khu vực bến cảng Naxos.

Để kết lại phần phân tích ngắn gọn và còn khá sơ lược này: những mô tả được một người chơi — hay lý tưởng hơn là phần đông người chơi — đánh giá là chính xác có thể và thường là một phần của những tổ hợp như vậy. Nhưng một lần nữa, độ chính xác và tính chân thực không phải là một, và độ chính xác được cho là có ấy luôn chỉ là một phần của câu trả lời cho câu hỏi vì sao một trò chơi cụ thể được đánh giá cao về tính chân thực. Hơn bất cứ điều gì khác, chính ấn tượng tổng thể của một tình huống nhất định mới là thứ cần tương ứng với kỳ vọng của công chúng hoặc ít nhất được nhìn nhận là hợp lý. Nói ngắn gọn: tính hợp lý lấn át độ chính xác. Những điểm bất nhất hay thiếu chính xác lẻ tẻ sẽ trở nên không còn quan trọng khi chúng được bao bọc trong một bầu không khí của quá khứ đầy thuyết phục. Như Kerz viết, chúng ta tri giác một tình huống “theo bầu không khí” (2016, 916), và theo một bầu không khí của quá khứ thành công, đầy thuyết phục, những điểm bất nhất và thiếu chính xác lại được tri giác như những điều nhất quán và chính xác. Đó chính là sức mạnh của bầu không khí.

Tôi muốn nhấn mạnh một lần nữa rằng bầu không khí không bao giờ là một thành công được đảm bảo trước (Willner 2016, 66). Những người lao động thẩm mỹ đứng sau một trò chơi cụ thể — đặc biệt là các game AAA như Assassin’s Creed Odyssey — chắc chắn sẽ cố gắng mang đến những tình huống tương hợp với càng nhiều người chơi càng tốt, nhưng dẫu vậy: một người chơi am hiểu sâu sắc về giai đoạn lịch sử được khắc hoạ vẫn có thể chạm trán những điểm thiếu chính xác nghiêm trọng đến mức chúng ngăn cản một bầu không khí của quá khứ hình thành. Người dùng Steam “Czarina Kalinka” chẳng hạn đã viết rằng “[d]ù trông tuyệt đẹp, hầu hết các địa điểm đều có vẻ như được sao chép dán lại từ những tài nguyên cũ hơn và bạn sớm nhận ra rằng các ngôi đền đồ sộ đều y hệt nhau” (2019), đây sẽ là một lý do khả dĩ giải thích vì sao một bầu không khí của quá khứ có thể sụp đổ. Tương tự, một giao diện người dùng gây xao nhãng như đã đề cập ở trên, hay một glitch (lỗi hiển thị) trong thế giới game đều có thể làm tổn hại đến các bầu không khí đang hình thành. Ngoài ra, cần có thêm nhiều nghiên cứu hơn nữa về cách những người chơi với thái độ khác nhau đối với trò chơi và trong những bối cảnh chơi khác nhau phản ứng trước các tình huống khác nhau, cũng như liệu bầu không khí của quá khứ có được tri giác trong những bối cảnh ấy hay không và được tri giác như thế nào.

Trước khi tiến hành các nghiên cứu tiếp nhận và nghiên cứu người dùng, điều thiết yếu là phải thấu hiểu tay nghề tạo dựng nên những bầu không khí của quá khứ thành công. Để làm được điều này, tôi cho rằng các phân tích tổ hợp đối với những tình huống trong các trò chơi số lịch sử thành công là hướng đi khả thi phía trước. Việc bổ sung cho những phân tích này bằng các cuộc phỏng vấn phối hợp với những người lao động thẩm mỹ trong ngành công nghiệp game nhiều khả năng sẽ hé lộ một bộ công cụ kỹ thuật mà các bộ phận khác nhau trong quá trình phát triển game sử dụng để kiến tạo nên những bầu không khí (của quá khứ) đầy thuyết phục. Cuối cùng, điều này sẽ giúp chúng ta hiểu được hình thái và cấu trúc của các trò chơi số lịch sử đương đại cũng như sự thành công rộng khắp của chúng.

### Kết luận

“Như một chuyến du hành ngược thời gian” – “Hy Lạp cổ đại thực sự sống dậy” – “cảm giác và cách chơi như thể bạn đang ở ngay giữa lòng Hy Lạp cổ đại”: trong bài viết này, tôi lập luận rằng những đánh giá tích cực đó về trò chơi Assassin’s Creed Odyssey có thể được nắm bắt về mặt phân tích bằng cách nhìn nhận chúng như những tương tác thành công với các bầu không khí của quá khứ, vốn dẫn tới việc nảy sinh cảm giác về tính chân thực ở người đánh giá. Trong những trường hợp cụ thể này, dường như bản mô phỏng của trò chơi đã tác động đến cách người đánh giá suy nghĩ và cảm nhận về thời kỳ được khắc hoạ, cũng như những gì họ sẽ kỳ vọng ở các hình thức khắc hoạ khác trong tương lai. Hệ quả là Assassin’s Creed Odyssey hoàn toàn có thể được xác định là một sản phẩm thành công của nền kinh tế trải nghiệm, một thứ hàng hoá cảm xúc (emodity) (Illouz 2018), vốn đáp ứng các nhu cầu ngày càng gia tăng về tính chân thực trong xã hội hiện đại. Điều này, theo lập luận của tôi, mở ra một cách tư duy mới về sự thành công của loạt game Assassin’s Creed cũng như các trò chơi số lịch sử khác như một hình thức thực hành di sản mới đáp ứng nhu cầu về tính chân thực nhằm phục vụ lợi ích kinh tế của chính chúng. Đối với cách tiếp cận này, khái niệm bầu không khí của quá khứ giữ vai trò thiết yếu vì nó có thể giải thích một cách hợp lý cách các trò chơi số có khả năng khơi gợi cảm giác về tính chân thực bất chấp việc không thể trưng bày các hiện vật nguyên gốc đã được kiểm chứng. Việc tư duy lại những trò chơi này dưới lăng kính của tình huống và tổ hợp thiết lập nên một góc nhìn hiện tượng học mới mẻ về cách chúng được trải nghiệm. Trong khi nghiên cứu về các thực hành di sản khác đã khai thác một cách hiệu quả ý tưởng về sự gắn kết bầu không khí và trải nghiệm chủ quan về tính chân thực (xem Willner, Koch và Samida 2016), tiềm năng của nó vẫn chưa được vận dụng cho lĩnh vực “nghiên cứu game lịch sử” (xem Chapman et al. 2017). Với bài viết này, tôi hy vọng đã đóng góp những thuật ngữ và khái niệm vào “hệ thống ngôn ngữ phân tích” (“analytical langue”) (sđd., 367) của nghiên cứu game lịch sử, phù hợp để khai mở tiềm năng ấy.

**Chú thích**

1. Những bài đánh giá được nhắc tới trong văn bản này tất nhiên chỉ là một mẫu nhỏ trong tổng thể các bài đánh giá trên Steam. Dẫu vậy, tôi vẫn xem chúng là những manh mối có giá trị để củng cố cho lập luận của mình rằng trải nghiệm bầu không khí có ý nghĩa quan trọng đối với người chơi trò chơi số. Cần có thêm các nghiên cứu định tính sâu hơn.

2. Lý thuyết được phác thảo trong chương này được phát triển như một phần trong dự án tiến sĩ của tôi, vốn tập trung trực tiếp vào bầu không khí của quá khứ trong trò chơi số. Các lập luận được trình bày tại đây là kết quả từ giai đoạn nghiên cứu bước đầu của tôi.

3. Xem chẳng hạn cuộc thảo luận về các nhân vật nữ trong Battlefield V (EA DICE 2018) qua bài điểm lại của Owan Good 2018.

4. Ở một công trình khác, tôi đã gọi đây là “gánh nặng ngữ nghĩa” của tính chân thực (Zimmermann 2020, 11).

5. Rasmus Greiner cũng đi theo một hướng phần nào tương tự với khái niệm mà ông gọi là “quyển lịch sử âm thanh” (“sonic histosphere”) trong phân tích điện ảnh. Thuật ngữ này chỉ cách thức mà “thiết kế âm thanh mô hình hoá lịch sử, biến nó thành một đối tượng trải nghiệm hữu hình và thúc đẩy sự suy tư phê phán” (2018, 34).

6. Böhme xác định những “gợi ý chuyển động” (“Bewegungsanmutungen”) này là một dạng bầu không khí đặc thù (2001, 89).

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1: Screenshot by the author.
:::

::: {.biblio}
Fig. 2: Screenshot by the author; edited by the author. © 2019 Ubisoft Entertainment. All Rights Reserved. Assassin’s Creed, Ubisoft, and the Ubisoft logo are registered or unregistered trademarks of Ubisoft Entertainment in the US and/or other countries.
:::

*Danh mục game*

::: {.biblio}
Assassin’s Creed series (Ubisoft, 2007–2020).
:::

::: {.biblio}
Assassin’s Creed Odyssey (Ubisoft Montreal, Quebec, Ubisoft 2018).
:::

::: {.biblio}
Battlefield V (EA DICE, Electronic Arts 2018).
:::

*Tài liệu*

::: {.biblio}
Aarseth, Espen. 2019. “Ludoforming: Changing Actual, Historical or Fictional Topographies into Ludic Topologies.” In Ludotopia. Spaces, Places and Territories in Computer Games, edited by Espen Aarseth and Stephan Günzel, 127–40. Bielefeld: transcript.
:::

::: {.biblio}
Abz \[pseud.\]. 2018. Review of Assassin’s Creed Odyssey. Published online October 27. Accessed January 7, 2020. https://steam community.com/id/xabzzx/recommend ed/812140/.
:::

::: {.biblio}
Baudrillard, Jean. 1994. Simulacra and Simulation. Ann Arbor: The University of Michigan Press.
:::

::: {.biblio}
Bauman, Zygmunt. 2017. Retrotopia. Cambridge. Malden: Polity Press.
:::

::: {.biblio}
Böhme, Gernot. 2018. Ästhetischer Kapitalismus. 3rd ed. Berlin: Suhrkamp.
:::

::: {.biblio}
———. 2017. The Aesthetics of Atmospheres, edited by Jean-Paul Thibaud. London, New York: Routledge.
:::

::: {.biblio}
———. 2001. Aisthetik: Vorlesungen über Ästhetik als allgemeine Wahrnehmungslehre. München: Wilhelm Fink.
:::

::: {.biblio}
Bonner, Marc. 2019. “Piercing all Layers of the Anthroposphere. On Spatialization and Architectural Possibilism in Hitman.” In Architectonics of Game Spaces: The Spatial Logic of the Virtual and Its Meaning for the Real, edited by Andri Gerber and Ulrich Götz, 215–32. Bielefeld: transcript.
:::

::: {.biblio}
———. 2014. “Digitale Spielarchitektur und ihr leiblicher Raum: Über das affektive Erfahren des Spielers und den Transfer von Atmosphären gebauter Wirklichkeiten.” In Zwischen|Welten: Atmosphären im Computerspiel, edited by Christian Huberts and Sebastian Standke, 209–22. Glückstadt: Werner Hülsbusch.
:::

::: {.biblio}
Boym, Svetlana. 2001. The Future of Nostalgia. New York: Basic Books.
:::

::: {.biblio}
Champion, Erik. 2015. Critical Gaming: Interactive History and Virtual Heritage. Farnham: Ashgate.
:::

::: {.biblio}
Chapman, Adam, Anna Foka, and Jonathan Westin. 2017. “Introduction: what is historical game studies?” Rethinking History 21 (3): 358–71. Accessed September 5, 2019. https://doi.org/10.1080/13642529.2016.1 256638.
:::

::: {.biblio}
Chapman, Adam. 2016. Digital Games as History. How Videogames Represent the Past and Offer Access to Historical Practice. Milton Park, New York: Routledge.
:::

::: {.biblio}
Chhabra, Deepak, Robert Healy, and Erin Sills. 2003. “Staged Authenticity and Heritage Tourism.” Annals of Tourism Research 30 (3): 702–19. https://doi.org/10.1016/S0160- 7383(03)00044-6.
:::

::: {.biblio}
Copplestone, Tara Jane. 2017. “But that’s not accurate: the differing perceptions of accuracy in cultural-heritage videogames between creators, consumers and critics.” Rethinking History 21 (3): 415–38. https://doi.org/10.1080/13642529.2017.1256615.
:::

::: {.biblio}
Czarina Kalinka \[pseud.\]. 2019. Review for Assassin’s Creed Odyssey. Published online September 28. Accessed January 7, 2020. https://steamcommunity.com/id/Mush roomPit/recommended/812140/.
:::

::: {.biblio}
Daugbjerg, Mads. 2016. “‘As Real as It Gets’: Vicarious Experience and the Power of Things in Historical Reenactment.” In Doing History: Performative Praktiken in der Geschichtskultur, edited by Sarah Willner, Georg Koch, and Stefanie Samida, 151–71. Münster: Waxmann.
:::

::: {.biblio}
Dow, Douglas N. 2013. “Historical Veneers: Anachronism, Simulation, and Art History in Assassin’s Creed II.” In Playing with the Past: Digital Games and the Simulation of History, edited by Matthew Wilhelm Kapell, and Andrew B. R. Elliott, 215–31. New York, London: Bloomsbury.
:::

::: {.biblio}
Good, Owen S. 2018. “Battlefield 5 subreddit tells members it’s done with phony ‘historical accuracy’ arguments.” Published June 14. Accessed October 24, 2019. https://www.polygon.com/2018/6/14/17465314/battlefield-5-women-historical-accuracyreddit-banned.
:::

::: {.biblio}
Götz, Ulrich. 2019. “From Asteroids to Architectoids: Close Encounters between Architecture and Game Design.” In Architectonics of Game Spaces: The Spatial Logic of the Virtual and Its Meaning for the Real, edited by Andri Gerber and Ulrich Götz, 201–13. Bielefeld: transcript.
:::

::: {.biblio}
Greiner, Rasmus. 2018. “Sonic Histospheres: Sound Design and History.” Research in Film and History New Approaches: 1–34. https://doi.org/10.26092/elib/101.
:::

::: {.biblio}
Illouz, Eva. 2018. Introduction to Wa(h)re Gefühle: Authentizität im Konsumkapitalismus, 13–48. Berlin: Suhrkamp.
:::

::: {.biblio}
Kerz, Christina. 2017. Atmosphäre und Authentizität: Gestaltung und Wahrnehmung in Colonial Williamsburg, Virginia (USA). Stuttgart: Franz Steiner.
:::

::: {.biblio}
———. 2016. “Atmospheres and Authenticity: The Example of Colonial Williamsburg, Virginia (USA).” In Ambiances, tomorrow. Proceedings of 3rd International Congress on Ambiances. Volos, September 21–24. Conference Proceedings, 915–20. Accessed September 4, 2019. https://hal.archivesouvertes.fr/hal-01409728.
:::

::: {.biblio}
Klevjer, Rune. 2012. “Enter the Avatar: The Phenomenology of Prosthetic Telepresence in Computer Games.” In The Philosophy of Computer Games, edited by John Richard Sageng, Hallvard Fossheim, and Tarjei Mandt Larsen, 17–38. Dordrecht, Heidelberg, New York: Springer.
:::

::: {.biblio}
Knaller, Susanne, and Harro Müller. 2006. Introduction to Authentizität: Diskussion eines ästhetischen Begriffs, 7–16. Munich: Wilhelm Fink.
:::

::: {.biblio}
MacCannell, Dean. 1999. The Tourist: A new theory of the leisure class. Berkeley, Los Angeles, London: University of California Press.
:::

::: {.biblio}
Macdonald, Sharon. 2013. Memorylands: Heritage and Identity in Europe Today. Milton Park, New York: Routledge.
:::

::: {.biblio}
Makam \[pseud.\]. 2018. Review for Assassin’s Creed Odyssey. Published October 5. Accessed January 7, 2020. https://steam community.com/id/Makamm/recommend ed/812140/.
:::

::: {.biblio}
Olsen, Kjell. 2002. “Authenticity as a concept in tourism research.” Tourist Studies 2 (2): 159–82. https://doi.org/10.1177/14687970 2761936644.
:::

::: {.biblio}
Pine, B. Joseph, and James H. Gilmore. 1998. “Welcome to the Experience Economy.” Harvard Business Review 76 (4): 97–105.
:::

::: {.biblio}
Pirker, Eva Ulrike, and Mark Rüdiger. 2010. “Authentizitätsfiktionen in populären Geschichtskulturen: Annäherungen.” In Echte Geschichte: Authentizitätsfiktionen in populären Geschichtskulturen, edited by Eva Ulrike Pirker, 11–30. Bielefeld: transcript.
:::

::: {.biblio}
ricmadeira \[pseud.\]. 2018. Review for Assassin’s Creed Odyssey. Published online November 21. Accessed January 7, 2020. https://steamcommunity.com/id/ricmadeira/recommended/812140/.
:::

::: {.biblio}
Sabrow, Martin and Achim Saupe. 2016. “Historische Authentizität: Zur Kartierung eines Forschungsfeldes.” In Historische Authentizität, edited by Martin Sabrow and Achim Saupe, 7–28. Göttingen: Wallstein.
:::

::: {.biblio}
Saupe, Achim. 2016. “Authenticity.” Docupedia- Zeitgeschichte. https://doi.org/10.14765/zzf. dok.2.645.v1.
:::

::: {.biblio}
Salvati, Andrew J., and Jonathan M. Bullinger. 2013. “Selective Authenticity and the Playable Past.” In Playing with the Past: Digital Games and the Simulation of History, edited by Matthew Wilhelm Kapell and Andrew B. R. Elliot, 153–68. New York, London: Bloomsbury.
:::

::: {.biblio}
Schmitz, Hermann. 2018. Atmosphären. Freiburg im Breisgau: Karl Alber.
:::

::: {.biblio}
steve.marte \[pseud.\]. 2019. Review for Assassin’s Creed Odyssey. Last modified April 11. Accessed January 7, 2020. https://steamcommunity.com/profiles/76561198151273189/recommended/812140/.
:::

::: {.biblio}
Sweeting, James. 2019. “Authenticity: Depicting the Past in Historical Videogames.” In Transtechnology Research: Reader 2018–2019, edited by Michael Punt and Hannah Drayson, 62–83. Accessed September 05, 2019. http://www.transtechresearch.net/wp-content/uploads/2019/06/TTReader2018\_WebVersion.pdf.
:::

::: {.biblio}
Vidon, Elizabeth S., Jillian M. Rickly, and Daniel C. Knudsen. 2018. “Wilderness state of mind: Expanding authenticity.” Annals of Tourism Research 73 (November): 62–70. https://doi.org/10.1016/j.annals.2018.09.006.
:::

::: {.biblio}
Wang, Ning. 1999. “Rethinking authenticity in tourism experience.” Annals of Tourism Research 26, 2 (April): 349–70. https://doi. org/10.1016/S0160-7383(98)00103-0.
:::

::: {.biblio}
Willner, Sarah. 2016. „Atmosphären und Hierarchien der Geschichtserfahrung: Zum Verhältnis emotionaler Stile des Alpinismus und Konstruktionen prähistorischer Lebensrealitäten.“ In Doing History: Performative Praktiken in der Geschichtskultur, edited by Sarah Willner, Georg Koch, and Stefanie Samida, 63–80. Münster: Waxmann.
:::

::: {.biblio}
Willner, Sarah, Georg Koch, and Stefanie Samida, eds. 2016. Doing History: Performative Praktiken in der Geschichtskultur. Münster: Waxmann.
:::

::: {.biblio}
Winnerling, Tobias. 2014. “The Eternal Recurrence of All Bits: How Historicizing Video Game Series Transform Factual History into Affective Historicity.” Eludamos 8 (1): 151–70. Accessed September 5, 2019. https://www.eludamos.org/index.php/eludamos/article/view/vol8no1-10.
:::

::: {.biblio}
Wojnowski, Konrad. 2018. “Simulational Realism—Playing as Trying to Remember.” Art History & Criticism 14 (1): 86–98. https://doi.org/10.2478/mik-2018-0008.
:::

::: {.biblio}
Zimmermann, Felix. 2020. “Introduction: Approaching the Authenticities of Late Modernity.” In History in Games. Contingencies of an Authentic Past, edited by Martin Lorber and Felix Zimmermann, 9–22. Bielefeld: transcript.
:::

::: {.biblio}
———. 2019. Digitale Spiele als historische Erlebnisräume: Ein Zugang zu Vergangenheitsatmosphären im Explorative Game. Glückstadt: Werner Hülsbusch.
:::

## Không gian và nơi chốn nông nghiệp: Nghiên cứu các bản đồ do người dùng tạo cho Farming Simulator 15 ở quy mô lớn

*Derek Price*

Tóm tắt Chương này khảo sát mối quan hệ giữa các không gian ảo trong game máy tính Farming Simulator 15 (GIANTS Software 2014) với những cảnh quan văn hoá và nơi chốn có thật mà các bản đồ do người dùng tạo quy chiếu tới và biểu đạt. Chương lập luận rằng các học giả có thể đưa ra những nhận định có ý nghĩa về các xu hướng và khuynh hướng trong những bản chỉnh sửa do người dùng tạo, hay mod, bằng cách vận dụng các kỹ thuật ‘đọc từ xa (distant reading)’ vay mượn từ ngành Nhân văn số. Chương chứng minh cách thức thu thập và phân tích siêu dữ liệu về mod từ các trang web lưu trữ mod có thể giúp chúng ta hiểu rõ hơn về chính trị của sự biểu đạt văn hoá trong những trò chơi mà mod cấu thành một phần quan trọng của trải nghiệm chơi, đồng thời lập luận rằng phương pháp được đề xuất có thể bổ trợ và mang lại lợi ích cho các hướng tiếp cận học thuật khác khi nghiên cứu nội dung do người dùng tạo.

Từ khoá Nội dung do người dùng tạo, mod, nghiên cứu game, nhân văn số, đọc từ xa (distant reading), biểu đạt văn hoá, Farming Simulator

### Dẫn nhập

Các không gian và môi trường mô phỏng trong game máy tính luôn có mối quan hệ phức tạp với các thành phố, vùng miền, quốc gia và nền văn hoá có thật. Điều này thể hiện đặc biệt rõ trong lịch sử các trò chơi mô phỏng môi trường 3D. Ngay cả trước khi có đồ hoạ ‘chân thực như ảnh’, các nhà thiết kế của nhiều trò chơi đã nỗ lực tạo ra mối quan hệ chỉ dấu (indexical) giữa những không gian ảo trong game của họ với thế giới thực. Xu hướng này trong thiết kế game bắt đầu muộn nhất từ năm 1982 với sự ra mắt của Microsoft Flight Simulator 1.0 (Microsoft 1982), trò chơi bao gồm các skybox (hộp trời) được nạp riêng biệt của những thành phố Mỹ, được đánh dấu bằng các đặc trưng và địa danh dễ nhận diện như Tượng Nữ thần Tự do trong môi trường kết hợp New York/Boston còn sơ khai, nhằm nhấn mạnh mối liên hệ giữa trò chơi với thế giới thực.^1^ Trong những năm gần đây, loạt game Grand Theft Auto (DMA Design, Rockstar North 1997–2013) đã trở nên nổi tiếng nhờ mối quan hệ chặt chẽ giữa các bản đồ thế giới mở của nó với những thành phố ngoài đời thực. Như các nhà phê bình đã chỉ ra, bản đồ thế giới mở Los Santos của Grand Theft Auto V (Rockstar North 2013) phản chiếu một phần cảnh quan và kiến trúc của Los Angeles, vùng Bay Area cũng như địa hình xung quanh chúng (Sweet 2013).

Xu hướng tái tạo hoặc quy chiếu tới các nơi chốn và nền văn hoá có thật trong những không gian game kỹ thuật số này nằm trong một lịch sử lâu dài hơn của các hình thức biểu đạt hư cấu lẫn phi hư cấu vốn nỗ lực tái sản xuất thế giới thông qua phương tiện truyền thông. Nó cũng là một ví dụ về chính trị của sự biểu đạt, trong đó các nhà phát triển, cơ quan quản lý, đơn vị bản địa hoá và cả người chơi cùng hình dung, kiến tạo và thương lượng điều mà Rebecca Carlson và Jonathan Corliss gọi là “những huyền thoại về sự khác biệt văn hoá” (Carlson và Corliss 2011, 61). Nhưng đặc biệt trong những năm gần đây, khi khả năng tiếp cận các nguồn lực, kỹ năng và công cụ cần thiết để sản xuất môi trường 3D mô phỏng trở nên dễ đạt được hơn, nội dung do người dùng tạo dưới dạng các bản chỉnh sửa — thường gọi là mod — đã trở nên quan trọng không kém phiên bản ‘chính thức’ của nhà phát triển đối với trải nghiệm thế giới game của nhiều người chơi. Trải dài từ những tinh chỉnh thẩm mỹ nhỏ như các lớp ngoại hình (skin) tự tạo cho mô hình đa giác cho đến những cuộc đại tu toàn diện hệ thống và luật chơi cốt lõi của trò chơi, mod có thể được nhìn nhận như một hình thức chơi tự nguyện (Kow và Nardi 2010), một hình thức văn hoá tham dự (Postigo 2010), hay một hình thức lao động miễn phí mà Tiziana Terranova từng mô tả là vừa “được hiến tặng tự nguyện và không hưởng lương, vừa được tận hưởng lẫn bị bóc lột” (2013, 34).^2^ Các cộng đồng mod năng động biến đổi và làm mờ ranh giới của các phiên bản ‘chính thức’ của game máy tính thành những “tập hợp lắp ghép” (assemblages) do người dùng tạo (Taylor 2009), được cấu thành từ đóng góp của các nhà phát triển chuyên nghiệp, nghiệp dư lẫn người chơi theo sở thích.

Thực hành ‘làm mod’ đặt ra một thách thức đối với cách các nhà nghiên cứu khảo sát mối quan hệ giữa các không gian trong game máy tính với những nơi chốn và nền văn hoá có thật. Nếu một game máy tính không chỉ là phiên bản bán lẻ ‘chính thức’ do nhà phát triển phát hành, mà còn được cấu thành bởi một hệ sinh thái nội dung do người dùng tạo dưới dạng mod (cùng các phương tiện cận văn bản và siêu văn bản khác) mà chính người dùng tự kết hợp theo những cách khó lường, thì ta sẽ nghiên cứu sự biểu đạt các quốc gia và nền văn hoá của một trò chơi, một loạt game hay một thể loại cụ thể như thế nào, nhất là khi các cộng đồng làm mod năng động thường tạo ra hàng trăm thậm chí hàng nghìn bản mod riêng lẻ? Trong chương này, tôi sẽ đề xuất một phương pháp gọi là ‘đọc từ xa (distant reading)’, vay mượn từ ngành Nhân văn số, để nghiên cứu mod ở quy mô lớn nhằm giúp các nhà nghiên cứu trả lời câu hỏi này một cách có ý nghĩa. Để minh hoạ cho phương pháp này, tôi sẽ trình bày một nghiên cứu trường hợp về các bản đồ do người dùng tạo cho Farming Simulator 15 (GIANTS Software 2014), trong đó tôi thu thập và phân tích siêu dữ liệu nhằm hiểu cách những người làm mod mô tả các bản mod của họ trong mối liên hệ với các nơi chốn và nền văn hoá có thật. Trong phần tiếp theo, tôi sẽ trình bày hướng tiếp cận đa phương pháp để hiểu mod như những biểu đạt văn hoá, cung cấp bối cảnh về loạt game Farming Simulator (GIANTS Software 2008–2019), giải thích cách tôi tiến hành nghiên cứu trường hợp, và trình bày những phát hiện về việc các nền văn hoá và nơi chốn nào thường là nguồn cảm hứng nhiều nhất cho những người làm mod của Farming Simulator 15.

### Hướng tiếp cận đa phương pháp đối với mod như những biểu đạt văn hoá

Bên cạnh phương pháp nghiên cứu mod ở quy mô lớn mà tôi sẽ đề xuất dưới đây, nếu muốn hiểu mod như những biểu đạt văn hoá, chúng ta cũng cần xem xét các cấu trúc và hệ thống định hình các cộng đồng làm mod cùng sản phẩm của họ, những động cơ cá nhân và xã hội thúc đẩy làm mod như một thực hành, cũng như nhiều tầng nghĩa vốn có trong những đối tượng thẩm mỹ như mod. May mắn thay, đã có một kho tàng học thuật phong phú về nội dung do người dùng tạo mà chúng ta có thể kế thừa để hiểu sự sáng tạo mod, văn hoá làm mod và mỹ học của việc làm mod. Một trong những hướng tiếp cận nghiên cứu mod có thể được gọi là hướng tiếp cận ‘kinh tế chính trị’. Olli Sotamaa là đại diện tiêu biểu cho hướng này khi ông lập luận trong tiểu luận “‘Have Fun Working with Our Product!’: Critical Perspectives On Computer Game Mod Competitions” rằng bằng cách xem xét luật lệ và cấu trúc của các “cuộc thi làm mod”, chúng ta có thể hiểu rõ hơn các xu hướng trong nội dung do người dùng tạo (2005, 6). Lập luận của Sotamaa lần theo cách các nhà phát triển và nhà phát hành game sử dụng “các cuộc thi làm mod” để “định hướng sức sáng tạo của người chơi nghiệp dư bằng cách xác định điều gì là phù hợp, thích đáng và điều gì rõ ràng bị cấm” (sđd.) thông qua các quy định dự thi và các Thoả thuận Cấp phép Người dùng Cuối (End User License Agreements) mang tính ràng buộc nhằm hạn chế quyền của người tạo mod đối với tác phẩm của họ. Những hướng tiếp cận kinh tế chính trị như của Sotamaa hướng sự chú ý của chúng ta đến các tác động mang tính cấu trúc lên thực hành làm mod, và giúp ta nhận thức rõ cách những hệ thống tổ chức như một “cuộc thi làm mod” có thể tạo sinh và củng cố các hệ tư tưởng cả trong đề tài của mod lẫn trong phương thức sản xuất và lưu thông mod.

Các học giả cũng đã tiến hành nghiên cứu về mod thông qua việc khảo sát văn hoá của các cộng đồng làm mod và động cơ tạo mod của người làm mod. Hướng tiếp cận này thường sử dụng phỏng vấn, bảng hỏi và khảo sát nhằm tìm hiểu vì sao ngay từ đầu người làm mod lại tạo ra mod. Bài viết “Of Mods and Modders” (2007) của Hector Postigo và bài viết “When the Game Is Not Enough: Motivations and Practices Among Computer Game Modding Culture” (2010) của Sotamaa đều sử dụng các công cụ này để đo lường giá trị lao động của người làm mod và những động cơ đằng sau việc làm mod — trải rộng từ việc xem làm mod như một hình thức “nỗ lực nghệ thuật” và một cách xây dựng hồ sơ năng lực (portfolio) để gia nhập ngành công nghiệp game (Postigo 2007, 309–10), cho đến sự kết hợp giữa “chơi, hack, nghiên cứu, tự biểu đạt [và] hợp tác” (Sotamaa 2010, 246). Trong một nghiên cứu sau đó mang tựa đề “Computer Game Modders’ Motivations and Sense of Community: A Mixed-Methods Approach” (2014), Nathaniel Poor kết hợp các công cụ khảo sát định lượng đã được kiểm chứng như “Thang đo Cảm thức Cộng đồng Ngắn gọn (Brief Sense of Community Scale – BSCS)” do Peterson và cộng sự (2008) phát triển với các cuộc phỏng vấn định tính không chính thức để nghiên cứu động cơ và cảm thức về “cộng đồng” của người làm mod. Hướng tiếp cận phương pháp hỗn hợp của Poor mang lại những kết quả thú vị, đặt dấu hỏi đối với khẳng định của các nghiên cứu trước đó rằng nhiều người làm mod tạo ra mod nhằm tìm kiếm việc làm trong ngành công nghiệp game (2014, 1258). Sự tương tác giữa phương pháp định tính và định lượng trong các công trình của Postigo, Sotamaa và Poor rất giàu tính gợi mở, bởi nó giúp chúng ta hiểu vì sao người làm mod tạo ra mod và cho thấy cách các khảo sát quy nạp cùng nghiên cứu định lượng có thể đóng vai trò đối trọng với những cách tiếp cận lý thuyết suy diễn từ trên xuống.

Bên cạnh các nghiên cứu về kinh tế chính trị của việc làm mod và các khía cạnh xã hội của văn hoá làm mod, một số nghiên cứu tập trung vào bản thân thiết kế, đề tài và hình thức của mod, xem chúng như những đối tượng thẩm mỹ gợi mở và đáp ứng nhiều kiểu khát khao cũng như chủ thể tính khác nhau. Bài viết xuất bản trực tuyến “The Affectively Necessary Labour of Queer Mods” (2018) của Tom Welch áp dụng hướng tiếp cận thẩm mỹ đối với mod và khảo sát hai thực hành làm mod game máy tính khác nhau nhằm kháng cự lại “những thái độ bá quyền đối với giới và tính dục” (sđd.). Sử dụng ví dụ từ nhiều trò chơi điện tử thương mại phổ biến, Welch lập luận rằng những người làm mod đã kháng cự lại lối thiết kế game chuẩn hoá dị tính (heteronormative) bằng cách đưa nội dung và lối chơi queer vào thông qua các “tinh chỉnh diện mạo” làm biến đổi phương diện biểu đạt của game và các “chỉnh sửa cơ chế” làm thay đổi luật lệ cùng cấu trúc chơi để hình dung nên những chủ thể tính và khát khao queer khác biệt (sđd.). Hướng tiếp cận của Welch có giá trị với chúng ta ở đây bởi nó nhắc nhở rằng mod, cũng giống như các đối tượng thẩm mỹ khác, thực hiện công việc chính trị và kiến tạo trí tưởng tượng về những hình thức cụ thể của đời sống xã hội và cá nhân.

Tuy còn nhiều đóng góp học thuật quan trọng khác cho việc nghiên cứu nội dung do người dùng tạo cho game máy tính, ba hướng tiếp cận này cho thấy ba trọng tâm khác nhau trong nghiên cứu mod: nghiên cứu các cấu trúc khuyến khích những kiểu thực hành làm mod nhất định; nghiên cứu bản thân những người làm mod cùng thực hành và văn hoá làm mod xoay quanh một trò chơi hay trong một bối cảnh cụ thể; và nghiên cứu những ví dụ mod cụ thể làm bộc lộ các thực hành sáng tạo, chính trị và xã hội. Hướng tiếp cận của tôi trong nghiên cứu hiện tại được rút ra từ thực hành thu thập và phân tích siêu dữ liệu của ngành Nhân văn số. Nó tiếp nối những công trình như bài viết của Michael Black về lịch sử của Mozilla (2015), trong đó Black lập luận rằng “đọc kỹ” “không phù hợp với quy mô và phạm vi của phần mềm ứng dụng hiện đại” và “đọc từ xa” có thể giúp chúng ta “tự sự hoá” tốt hơn lịch sử các thực hành phát triển phần mềm (sđd.). Như tôi sẽ chứng minh trong nghiên cứu trường hợp của mình, tôi tin rằng đọc từ xa có thể giúp chúng ta hiểu lịch sử và các thực hành làm mod theo những cách củng cố cả ba hướng tiếp cận nghiên cứu mod vừa nêu: nó có thể đóng vai trò đối trọng và phép kiểm chứng thực nghiệm đối với các phê phán cấu trúc về sản xuất mod; nó có thể giúp các nhà nghiên cứu quan tâm đến khía cạnh xã hội của việc làm mod nhận diện những cá nhân và nhóm đặc biệt quan trọng trong một cộng đồng làm mod để tiếp tục nghiên cứu định lượng và định tính; và nó có thể đặt việc phân tích thẩm mỹ các bản mod cụ thể vào bối cảnh rộng hơn, giúp chúng ta hiểu những kiểu biểu đạt văn hoá nào là điển hình hay ngoại lệ trong hoạt động làm mod của một trò chơi, một loạt game hay một thể loại nhất định.

### Nghiên cứu trường hợp và phương pháp — Đọc từ xa đối với Farming Simulator 15

Để chứng minh cách thức đọc từ xa siêu dữ liệu về mod có thể giúp chúng ta trả lời các câu hỏi về việc game trung giới và biểu đạt các ý niệm về quốc gia và văn hoá như thế nào, tôi sẽ trình bày một nghiên cứu trường hợp về các bản đồ do người dùng tạo cho Farming Simulator 15. Loạt game Farming Simulator được phát triển bởi GIANTS Software, một nhà phát triển Thuỵ Sĩ ban đầu đặt trụ sở tại Zürich và sau đó mở rộng sang Erlangen (Đức) và Brno (Cộng hoà Séc). Loạt game bắt đầu vào năm 2008 với sự ra mắt của Landwirtschafts-Simulator 2008 (GIANTS Software 2008) và tiếp tục cho đến nay với hơn một tá phiên bản, cho tới game mới nhất là Farming Simulator 20 (GIANTS Software 2019). Trong loạt game này, người chơi vận hành thiết bị nông nghiệp công nghiệp và thực hiện nhiều loại công việc nhà nông khác nhau từ góc nhìn thứ nhất. Trò chơi có kết cấu mở và sở hữu những không gian ‘thế giới mở’ rộng lớn, nơi người chơi tự do gieo trồng, thu hoạch và bán nông sản để mua thêm ruộng đất và trang thiết bị nông nghiệp.

Qua nhiều phiên bản, loạt game Farming Simulator đã thay đổi cách định vị bối cảnh các bản đồ của mình trong mối liên hệ với các nơi chốn và nền văn hoá có thật. Những phiên bản đầu của loạt game chứa rất ít dấu hiệu rõ ràng chỉ báo một vùng miền, quốc gia hay nền văn hoá cụ thể nào,^3^ nhưng về sau, các nhà phát triển bắt đầu đón nhận những thiết kế bản đồ có sự quy chiếu rõ rệt tới những địa điểm có thật trên thế giới. Chẳng hạn, Farming Simulator 2013: Titanium Edition (GIANTS Software 2013) có hai bản đồ: Hagenstedt, với những đặc điểm cảnh quan như cối xay gió kiểu Hà Lan gợi lên bối cảnh châu Âu, và Westbridge Falls, bản đồ về một thị trấn nhỏ mang phong cách ‘miền Tây’ cắm đầy quốc kỳ Hợp chúng quốc Hoa Kỳ. Xu hướng này tiếp diễn trong Farming Simulator 15, nơi người chơi có cơ hội làm nông giữa những cánh rừng ‘Bắc Âu’ của bản đồ Bjornholm, hoặc thậm chí trên một ‘hợp tác xã nông nghiệp’ cũ mang tên Sosnovka, vốn có khả năng là một sự quy chiếu tới lịch sử chính trị và nông nghiệp của Cộng hoà Séc.^4^ Những xu hướng này trong các bản đồ chính thức do nhà phát triển GIANTS Software phát hành cho thấy sự đón nhận dần dần các quy chiếu tới những nơi chốn và nền văn hoá cụ thể — và qua đó là các cảnh quan văn hoá — với trọng tâm là bối cảnh châu Âu và Mỹ.

Như chính các nhà phát triển khẳng định, một phần thành công của loạt game Farming Simulator đến từ khả năng thu hút lượng lớn người làm mod. Vì GIANTS Software xây dựng game engine cho Farming Simulator tương thích với các ngôn ngữ kịch bản phổ biến như LUA và các định dạng tệp như .xml, ngay cả Farming Simulator 2008 cũng đã thu hút được một cộng đồng làm mod tương đối đông đảo, nhanh chóng bổ sung các loại máy kéo, cây trồng, hiệu ứng thời tiết và bản đồ mới vào trò chơi. Ngay cả những tìm kiếm sơ lược trên các trang web lưu trữ mod cho Farming Simulator cũng cho thấy người làm mod ngay từ sớm đã bắt đầu quy chiếu tới những nông trại, vùng miền, quốc gia và nền văn hoá cụ thể trong tiêu đề và phần mô tả bản đồ của họ. Tuy nhiên, câu hỏi liệu xu hướng này có trở thành chuẩn mực xuyên suốt loạt game hay không rất khó trả lời bằng cách đọc và ghi chép thủ công từng bản đồ riêng lẻ, bởi có hàng trăm thậm chí hàng nghìn bản đồ do người dùng tạo cho một số phiên bản của Farming Simulator.

Nhằm kiểm chứng liệu có tồn tại một khuynh hướng đáng kể ở các bản đồ do người dùng tạo trong việc quy chiếu tới hay biểu đạt các nơi chốn và nền văn hoá có thật hay không, tôi đã thu thập siêu dữ liệu về các bản đồ do người dùng tạo cho Farming Simulator 15 từ năm trang web lưu trữ mod khác nhau. Xét cả tư cách ví dụ cho phương pháp đọc từ xa lẫn một nghiên cứu về loạt game nói chung, Farming Simulator 15 là một trường hợp thử nghiệm tốt vì nhiều lý do. Như đã đề cập trước đó, việc làm mod luôn giữ vai trò quan trọng đối với loạt game này, và mod nhiều khả năng đã đóng vai trò lớn trong trải nghiệm trò chơi của nhiều người chơi. Thêm vào đó, loạt game Farming Simulator — và đặc biệt là Farming Simulator 15 — khá phổ biến trên toàn thế giới,^5^ dẫn đến một “hiệu ứng mạng lưới”, trong đó một cộng đồng làm mod sôi động thu hút đông đảo công chúng, và ngược lại điều này lại thu hút thêm nhiều người làm mod hơn nữa.^6^ Ngoài ra, xét về tính sẵn có của dữ liệu và độ ổn định của tập dữ liệu, Farming Simulator 15 rất lý tưởng: trò chơi vẫn đủ mới và đủ phổ biến để nhiều trang web tiếp tục lưu trữ dữ liệu và mod cho nó, song phần lớn ‘những người làm mod tích cực’ đã chuyển sang các game mới hơn trong loạt, đồng nghĩa với việc tập hợp các bản mod khả dĩ của Farming Simulator 15 tương đối ổn định.

Sau quá trình nghiên cứu và thử nghiệm lặp đi lặp lại trên diện rộng, tôi đã viết một loạt chương trình máy tính bằng ngôn ngữ Python nhằm tự động hoá việc thu thập siêu dữ liệu từ năm trang web lưu trữ mod khác nhau: ls-portal.eu (2019), ls2015.com (2019), fs15.lt (2019), farmingmods.net (2019) và farmingmod.com (2019).^7^ Tôi lựa chọn các trang web này dựa trên một số tiêu chí. Tôi chỉ chọn những trang web dành riêng cho các bản mod của loạt game Farming Simulator do GIANTS Software phát triển, đồng thời ưu tiên các trang lưu trữ nhiều mod hơn và cung cấp nhiều dữ liệu hơn về các bản mod đó. Hơn nữa, tôi chọn những trang web có nhiều lượt "thích" hơn trên trang Facebook của họ (nhằm chọn ra các trang web mod phổ biến), cũng như các trang có sự đa dạng về ngôn ngữ và tên miền để cố gắng thu thập dữ liệu từ nhiều nhóm người làm mod đến từ các khu vực địa lý khác nhau.

Một điều trở nên rõ ràng trong quá trình thu thập dữ liệu từ các trang web này là chúng thường lưu trữ cùng những bản mod giống nhau, cho thấy các trang này đang lấy dữ liệu từ những nguồn tương tự. Tuy nhiên, cũng có sự khác biệt rất lớn về mức độ chi tiết và tính toàn diện giữa các trang web khác nhau: cả farmingmod.com lẫn farmingmods.net đều có khoảng 3.000 trang con khác nhau dành cho các bản mod trong danh mục bản đồ, trong khi LS2015.com có ít nhất, chỉ với 310 URL riêng biệt cho các bản đồ do người dùng tạo. Một thách thức khác trong việc làm sạch và phân tích dữ liệu là tình trạng thiếu kiểm soát phiên bản trên các trang web mà tôi thu thập dữ liệu. Cả năm trang đều coi những bản đồ có tiêu đề như "Big Farm v1.0" và "Big Farm v2.0" là các bản đồ tách biệt và không liên quan đến nhau, cấp cho mỗi bản một trang riêng. Dù ban đầu tôi đã làm sạch dữ liệu thu thập được để loại trừ các bản cập nhật hoặc bản vá (ví dụ, chỉ tính Big Farm cùng toàn bộ các phiên bản kế tiếp của nó là một lần), nhưng trong các phân tích cuối cùng, tôi quyết định gộp cả các phiên bản mới của bản đồ vào tổng số bản đồ trên mỗi trang web. Lý do là người truy cập các trang web lưu trữ mod này vốn dĩ sẽ bắt gặp tiêu đề của những bản đồ đó với tần suất cao hơn — một thực tế có thể đã định hình cách cả người sản xuất lẫn người tiêu dùng mod hình dung về các "không gian" bản đồ trong Farming Simulator 15.

Cuối cùng, tôi đã thu thập các hạng mục dữ liệu sau từ cả năm trang web: tiêu đề mod, phần mô tả văn bản của mod và ngày mod được tải lên từng trang web cụ thể. Đáng tiếc là số lượt tải xuống không phải lúc nào cũng có sẵn, còn dữ liệu về tác giả hay ghi công thì thường bị thiếu hoặc khó phân tách, khiến việc truy ngược bản mod về các nhóm hay tác giả cụ thể, hoặc đưa ra nhận định xem những bản mod nào được người chơi đón nhận nhiều nhất, trở nên bất khả thi. Dựa trên lượng dữ liệu có thể thu thập được, tôi quyết định tiến hành phân tích với mục tiêu trả lời hai câu hỏi: —

> Câu hỏi 1: Liệu việc người làm mod mô tả bản đồ của họ như đại diện cho hoặc quy chiếu tới một nền văn hoá hay địa điểm có thật có phải là một thông lệ phổ biến không?

—

> Câu hỏi 2: Nếu người làm mod thực sự đóng khung bản đồ của họ như đại diện cho hoặc quy chiếu tới các địa điểm hay nền văn hoá cụ thể, thì những địa điểm và nền văn hoá nào là phổ biến nhất?

Tôi đã thu thập thông tin trên gần 8.000 trang web con từ cả năm trang web và tiến hành phân tích các mẫu thống kê của từng trang một cách riêng biệt. Lấy mẫu là quy trình cho phép rút ra những kết luận có giá trị thống kê về một tổng thể lớn mà không cần phải phân tích từng đơn vị trong tổng thể đó. Để tạo mẫu cho từng trang web, tôi đã sử dụng công cụ tính cỡ mẫu trực tuyến của Australian Bureau of Statistics (2018) và tính toán các mẫu ngẫu nhiên đơn giản từ tổng số mod của mỗi trang web với độ tin cậy 95% và khoảng tin cậy 0,05. Điều này có nghĩa là các mẫu của tôi có 95% khả năng phản ánh chính xác toàn bộ "tổng thể" mod trên mỗi trang web, với sai số cộng trừ năm phần trăm. Sau khi tạo xong một mẫu cho mỗi trang web, tôi tìm kiếm một chương trình, công cụ hoặc phương pháp có thể tự động nhận diện những từ ngữ trong tiêu đề và mô tả mod vốn quy chiếu đến một địa điểm hay nền văn hoá cụ thể. Mặc dù có một số chương trình được cho là thực hiện việc này tương đối chính xác, chẳng hạn thư viện Python "geograpy" hay Stanford Named Entity Recognizer (NER) của Stanford Natural Language Processing Group, các chương trình này hoặc quá thiếu chính xác, hoặc chỉ hoạt động với một số lượng ngôn ngữ hạn chế. Bởi tập dữ liệu của tôi bao gồm văn bản bằng nhiều ngôn ngữ khác nhau (tiếng Anh, Đức, Pháp, Bồ Đào Nha, Ba Lan, Nga và nhiều thứ tiếng khác), tôi đã phân tích thủ công tiêu đề và mô tả của từng bản mod, tra cứu tên bản đồ trên Google Maps để xem chúng có phải là thị trấn, thành phố, trang trại hay vùng miền có thật tại một quốc gia thực tế hay không, đánh dấu xem bản mod có quy chiếu tới một địa điểm hay nền văn hoá có thật hay không, và nếu có thì ghi chú đó là quốc gia nào.^8^ Sau khi hoàn tất phân tích này, tôi đã có thể trả lời cả hai câu hỏi đặt ra ban đầu. Đối với Câu hỏi 1, dữ liệu tôi thu thập được cho thấy việc người làm mod mô tả bản đồ của họ như đại diện cho hoặc quy chiếu tới một nền văn hoá hay địa điểm có thật là một thông lệ phổ biến. Như có thể thấy ở » Bảng 1, tuỳ từng trang web, xác suất một người làm mod mô tả bản đồ của mình quy chiếu đến một nền văn hoá hay địa điểm có thật dao động trong khoảng 54,4% – 70,0%. Điều này cho thấy tính chỉ dấu (indexicality) và tính đặc thù văn hoá có ý nghĩa quan trọng đối với những người sáng tạo mod, đồng thời tạo thành chuẩn mực trong việc làm bản đồ cho Farming Simulator 15.

Vì có thể trả lời khẳng định cho Câu hỏi 1, tôi cũng có thể đưa ra một câu trả lời có ý nghĩa cho Câu hỏi 2: "Nếu người làm mod thực sự đóng khung bản đồ của họ như đại diện cho hoặc quy chiếu tới các địa điểm hay nền văn hoá cụ thể, thì những địa điểm và nền văn hoá nào là phổ biến nhất?" Câu trả lời cho câu hỏi này cũng thay đổi tuỳ theo trang web, nhưng một xu hướng rõ rệt đã nổi lên: trên hầu hết mọi trang web, Đức và Ba Lan lần lượt đứng thứ nhất và thứ hai trong số các bối cảnh phổ biến nhất đối với bản đồ do người dùng tạo cho Farming Simulator 15. Tuy nhiên, những quốc gia xuất hiện cùng Đức và Ba Lan trong top năm lại khác nhau tuỳ từng trang web.

Chẳng hạn, biểu đồ trên (» Hình 1) so sánh năm quốc gia hàng đầu được nhắc đến trong tiêu đề và mô tả bản đồ trên ls-portal.eu với năm quốc gia hàng đầu trên farmingmod.com. Như có thể thấy, Ba Lan và Đức rõ ràng là hai lựa chọn được ưa chuộng nhất trên cả hai trang web, nhưng Vương quốc Anh và Pháp phổ biến hơn đôi chút trên farmingmod.com, trong khi Hà Lan và Nga đứng thứ ba và thứ tư trên ls-portal.eu.

*Bảng 1. Kết quả cho Câu hỏi 1 "Liệu việc người làm mod mô tả bản đồ của họ như đại diện cho hoặc quy chiếu tới một nền văn hoá hay địa điểm có thật có phải là một thông lệ phổ biến không?" (đồ hoạ của tác giả).*

| Trang web | Tổng số | Cỡ mẫu | Có (số lượng) | Không (số lượng) | Có (%) | Không (%) |
|---|---:|---:|---:|---:|---:|---:|
| LS2015.com | 310 | 172 | 114 | 58 | 66,3% | 33,7% |
| ls-portal.eu | 655 | 243 | 170 | 73 | 70,0% | 30,0% |
| fs15.lt | 802 | 265 | 177 | 88 | 66,8% | 33,2% |
| FarmingMod.com | 2943 | 340 | 191 | 149 | 56,2% | 43,8% |
| FarmingMods.net | 3105 | 342 | 186 | 156 | 54,4% | 45,6% |

*Hình 1. Biểu đồ so sánh các quốc gia phổ biến được nhắc đến trên ls-portal.eu và farmingmod.com.*

![](img/cap-04.jpg)

### Kết luận

Tự bản thân những phát hiện này đã cho thấy rõ ràng rằng những người làm mod tạo bản đồ cho Farming Simulator 15 thường chọn mô tả bản đồ của họ lấy bối cảnh ở Đức hoặc Ba Lan, điều đó có nghĩa là các khu vực Trung và Đông Âu mang một tầm quan trọng đặc biệt trong trí tưởng tượng của người làm mod về các không gian nông nghiệp trong Farming Simulator 15. Tuy nhiên, những kết quả thu được từ phương pháp đọc từ xa (distant reading) này có lẽ chỉ đạt đến ý nghĩa trọn vẹn nhất khi được đặt vào cuộc đối thoại với các phương pháp nghiên cứu kinh tế chính trị, khoa học xã hội và mỹ học. Ít nhất từ phiên bản Farming Simulator 2011 trở đi, GIANTS Software đã tổ chức các "cuộc thi làm mod" (mod-contest) cho từng phiên bản PC trong loạt game. Khi xem xét danh sách các tác phẩm thắng giải năm 2015, chúng ta thấy những xu hướng tương đồng với các phát hiện siêu dữ liệu của chúng tôi: những bản đồ và thương hiệu máy móc gắn với Đức, Ba Lan, Hoa Kỳ và các quốc gia châu Âu khác chiếm tỷ lệ nổi bật trong số các bản mod đoạt giải. Các nghiên cứu sâu hơn về kinh tế chính trị của hoạt động làm mod cho Farming Simulator có thể vận dụng phương pháp đọc từ xa này để kiểm chứng xem liệu luật lệ, cơ cấu và giải thưởng của các cuộc thi làm mod đó có tạo ra những vòng phản hồi vật chất và xã hội khuyến khích người làm mod lấy một số địa danh quốc gia và khu vực nhất định làm nguồn cảm hứng cho bản đồ của mình hay không. Các phát hiện siêu dữ liệu của chúng tôi cũng mang ý nghĩa quan trọng đối với việc nghiên cứu các cộng đồng làm mod Farming Simulator. Bất chấp thực tế rằng những phiên bản đầu tiên của Farming Simulator do một đội ngũ người Thuỵ Sĩ và Đức phát triển, sự phổ biến của các bản đồ "Ba Lan" gợi ý rằng các nghiên cứu khoa học xã hội tiếp theo về cộng đồng làm mod xung quanh Farming Simulator nên khảo sát tầm quan trọng của cả cộng đồng làm mod Đức lẫn cộng đồng làm mod Ba Lan.

Các phát hiện của chúng tôi cũng hàm chứa những gợi mở quan trọng ở bình diện mỹ học. Khi khám phá các không gian nông thôn trong game của nhiều bản đồ do người dùng tạo, ta thường khó phân biệt được sự khác nhau giữa bản đồ "Đức", "Ba Lan", "Pháp" hay bất kỳ loại bản đồ nào khác: phần lớn các bản đồ đều được cấu thành từ những cảnh quan nông thôn với những cánh đồng rộng lớn, thoáng đãng, những ngọn đồi thoai thoải, đường nhựa và đường đất, các cụm cây, vài ngôi nhà hoặc khu chung cư nhỏ, cùng các cửa hàng và điểm thu mua vốn đóng vai trò quan trọng trong mô phỏng nông nghiệp của trò chơi. Trừ khi người chơi có trải nghiệm thực tế tại một địa điểm nhất định, bên trong các bản đồ do người dùng tạo hầu như có rất ít dấu hiệu cho thấy chúng được thiết kế để quy chiếu tới những địa điểm cụ thể ngoài đời thực. Tuy vậy, dưới ánh sáng từ kết quả của phương pháp đọc từ xa mà chúng tôi sử dụng — vốn cho thấy người làm mod thường đóng khung bản đồ của họ trong sự quy chiếu đến các địa điểm thực tế — những chi tiết nhỏ trong bản đồ như biển báo giao thông và bảng quảng cáo, được thiết kế mô phỏng theo phiên bản ngoài đời thực, lại mang tầm quan trọng mỹ học gia tăng với tư cách là những dấu hiệu của tính đặc thù văn hoá và tính chân thực. Theo cách này, chúng ta có thể thấy rằng các không gian mộc mạc, nông thôn trong bản đồ do người dùng tạo thường thấm đẫm những cách hiểu chính trị và văn hoá rộng lớn hơn về tính địa phương, tính khu vực và tính quốc gia, đồng thời là một ví dụ tiêu biểu cho điều mà Carlson và Corliss gọi là quá trình sản xuất "các thần thoại văn hoá" (2011). Trong quá trình này, những người lao động văn hoá, chẳng hạn người làm mod, kiến tạo nên các thần thoại về tính đặc thù văn hoá thông qua các đối tượng mỹ học — bằng cách tạo ra tác phẩm về chính vùng miền hay quốc gia của họ để phục vụ nhu cầu tiêu thụ ở nước ngoài, hoặc xây dựng các thần thoại về những vùng đất "ngoại quốc" từ những chất liệu sẵn có trong bối cảnh văn hoá – xã hội của riêng mình. Phân tích siêu dữ liệu của chúng tôi củng cố cho các phân tích mỹ học về bản đồ do người dùng tạo bằng cách hướng sự chú ý của chúng ta đến ý nghĩa chính trị của việc đóng khung các không gian số theo các phạm trù địa phương, khu vực và quốc gia.

Dĩ nhiên, người ta còn có thể đặt ra nhiều câu hỏi khác về thực hành và văn hoá làm mod thông qua phương pháp dựa trên dữ liệu này, nhưng nghiên cứu trường hợp này nhằm minh hoạ cách phương pháp đọc từ xa có thể bổ trợ cho nhiều hướng tiếp cận khác nhau trong việc nghiên cứu cấu trúc, văn hoá và mỹ học của hoạt động làm mod. Mặc dù nghiên cứu này tập trung vào các bản đồ do người dùng tạo, phương pháp này cũng có thể được sử dụng để nghiên cứu các hình thức truyền thông cận văn bản và siêu văn bản khác vốn thường định hình cách chúng ta tương tác với game máy tính, chẳng hạn như wiki, diễn đàn và các hình thức văn bản xã hội khác do người dùng tạo. Việc phát triển sâu hơn phương pháp này sẽ đòi hỏi các học giả phải xử lý tầm quan trọng của những hình thức truyền thông khác ngoài văn bản, như ảnh chụp màn hình và video — những phương tiện mà người làm mod dùng để giới thiệu tác phẩm và truyền đạt nội dung bản mod của họ. Nhưng ngay cả trong phạm vi ứng dụng hẹp mà tôi đã trình bày ở đây, tôi tin rằng cách tiếp cận dựa trên dữ liệu này để nghiên cứu các bản chỉnh sửa ở quy mô lớn là một đóng góp giá trị với khả năng ứng dụng rộng rãi cho cách chúng ta hiểu về mod, văn hoá của người làm mod và những đối tượng truyền thông sáng tạo mà họ tạo ra.

**Chú thích**

1. Để biết thêm thông tin về cấu thành của skybox (hộp trời) và khái niệm sảnh hình thế giới (world-shaped hall), sự chuyển thể các khu vực thực tế về mặt vật lý, các quần xã (biome) hay địa hình của thế giới, xem chương của Bonner trong tập sách này.

2. Để tìm hiểu thêm về mối quan hệ giữa lao động và sự chơi, đặc biệt liên quan đến game máy tính, xem Kücklich, 2005.

3. Tuy nhiên, bản đồ của Farming Simulator 2008 thực sự có một nhà máy bia nơi bạn có thể bán nông sản, nhiều tuabin gió và hai nhà thờ, gợi lên một bối cảnh kinh tế, tôn giáo và văn hoá nhất định nơi bia, Kitô giáo và các nguồn điện bền vững giữ vai trò quan trọng.

4. Tôi đưa ra giả định này dựa trên việc bản đồ có sự xuất hiện của các thương hiệu máy kéo đến từ Cộng hoà Séc và dựa trên lịch sử nông nghiệp của Cộng hoà Séc/Tiệp Khắc. Để tìm hiểu thêm về lịch sử này, xem Miller 1999.

5. Theo bài tường thuật của VICE, Farming Simulator 15 đã bán được "3 triệu bản trong hai năm" (Maiberg 2016).

6. Để tìm hiểu thêm về "hiệu ứng mạng lưới" (network effect), xem Srnicek (2016, location 668).

7. Xin lưu ý, "fs" là viết tắt của "Farming Simulator" còn "ls" là viết tắt của tựa tiếng Đức của trò chơi, "Landwirtschafts-Simulator". Tôi không thể thu thập dữ liệu từ nền tảng ModHub chính thức của GIANTS Software, vì có vẻ họ chỉ lưu trữ mod cho các phiên bản mới hơn là Farming Simulator 17 (GIANTS Software 2016) và Farming Simulator 19 (GIANTS Software 2018). Trong một phiên bản tương lai của dự án này, tôi có thể cân nhắc thử sử dụng Internet Archive để thu thập thêm dữ liệu từ nền tảng mod "chính thức" này.

8. Cũng xin lưu ý thêm rằng tôi có trình độ đọc hiểu xuất sắc đối với tiếng Anh và tiếng Đức, và trình độ đọc hiểu cơ bản đối với tiếng Pháp và tiếng Tây Ban Nha. Mặc dù phương pháp này vẫn tỏ ra hiệu quả đến bất ngờ với những ngôn ngữ mà tôi không thông thạo, có thể vẫn tồn tại một vài sai sót trong quá trình đếm của tôi, nhưng tôi không cho rằng chúng đủ đáng kể để phủ nhận phương pháp hay các phát hiện của tôi.

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1: Graphic by the author.
:::

*Danh mục game*

::: {.biblio}
Farming Simulator series (GIANTS Software, GIANTS Software, Focus Interactive, Astragon 2008–2019).
:::

::: {.biblio}
Farming Simulator/Landwirtschafts-Simulator 2008 (GIANTS Software, GIANTS Software, Focus Interactive, Astragon 2008).
:::

::: {.biblio}
Farming Simulator 2013: Titanium Edition (GIANTS Software, GIANTS Software, Focus Interactive, Astragon 2013).
:::

::: {.biblio}
Farming Simulator 15 (GIANTS Software, GIANTS Software, Focus Interactive, Astragon 2014).
:::

::: {.biblio}
Farming Simulator 17 (GIANTS Software, GIANTS Software, Focus Interactive, Astragon 2016).
:::

::: {.biblio}
Farming Simulator 19 (GIANTS Software, GIANTS Software, Focus Interactive, Astragon 2018).
:::

::: {.biblio}
Farming Simulator 20 (GIANTS Software, GIANTS Software, Focus Interactive, Astragon 2019).
:::

::: {.biblio}
Grand Theft Auto series (DMA Design, Rockstar North, Rockstar Games 1997–2013).
:::

::: {.biblio}
Grand Theft Auto V (Rockstar North, Rockstar Games 2013).
:::

::: {.biblio}
Microsoft Flight Simulator 1.0 (Microsoft, Microsoft 1982).
:::

*Tài liệu*

::: {.biblio}
Australian Bureau of Statistics. 2018. “Sample Size Calculator.” Last modified August 30. https://www.abs.gov.au/websitedbs/D3310114.nsf/home/Sample+Size+ Calculator.
:::

::: {.biblio}
Black, Michael L. 2015. “A Textual History of Mozilla: Using Topic Modeling to Trace Sociocultural Influences on Software Development.” Digital Humanities Quarterly 9 (3). Accessed November 28, 2019. http://www.digitalhumanities.org/dhq/vol/9/3/000224/000224.html.
:::

::: {.biblio}
Carlson, Rebecca, and Jonathan Corliss. 2011. “Imagined Commodities: Video Game Localization and Mythologies of Cultural Difference.” Games and Culture 6, no. 1 (January): 61–82. Accessed November 28, 2019. https://doi.org/10.1177/1555412010377322.
:::

::: {.biblio}
Farmingmods.net. 2019. Last modified December 3. https://farmingmods.net/.
:::

::: {.biblio}
Farmingmod.com. 2019. “Farming simulator modification.” Last modified December 15. https://www.farmingmod.com/.
:::

::: {.biblio}
FS15.LT. 2019. Last modified November 24. https://fs15.lt/en/.
:::

::: {.biblio}
Kow, Yong Ming, and Bonnie Nardi. 2010. “Who Owns the Mods?” First Monday 15 (5). https://doi.org/10.5210/fm.v15i5.2971.
:::

::: {.biblio}
Kücklich, Julian. 2005. “FCJ-025 Precarious Playbour: Modders and the Digital Games Industry.” The Fibreculture Journal no. 5. Accessed January 15, 2020. http://five.fibreculturejournal.org/fcj-025-precarious-playbour-moddersand-the-digital-games-industry/.
:::

::: {.biblio}
LS2015.com. 2019. Last modified December 2. https://www.ls2015.com/.
:::

::: {.biblio}
LS-Portal.eu. 2019. Last modified October 17. https://ls-portal.eu/.
:::

::: {.biblio}
Maiberg, Emmanuel. 2016. “‘Farming Simulator 17’ Is the Fastest Selling Farming Simulator Yet.” vice (Website), November 26. Accessed November 28, 2019. https://www.vice.com/en\_us/article/kb7k49/farming-simulator-17-is-a-hit.
:::

::: {.biblio}
Miller, Daniel E. 1999. “Collectivization in the 1970s and 1980s in Zamagurie, Slovakia.” Agricultural History 73 (3): 281–302.
:::

::: {.biblio}
Peterson, N. Andrew, Paul W. Speer, and David W. McMillan. 2008. “Validation of a Brief Sense of Community Scale: Confirmation of the Principal Theory of Sense of Community.” Journal of Community Psychology 36 (1): 61–73. https://doi.org/10.1002/jcop.20217.
:::

::: {.biblio}
Poor, Nathaniel. 2014. “Computer Game Modders’ Motivations and Sense of Community: A Mixed-Methods Approach.” New Media & Society 16 (8): 1249–67. https://doi.org/10.1177/1461444813504266.
:::

::: {.biblio}
Postigo, Hector. 2007. “Of Mods and Modders: Chasing Down the Value of Fan-Based Digital Game Modifications.” Games and Culture 2, no. 4 (October): 300–13. https://doi.org/10.1177/1555412007307955.
:::

::: {.biblio}
———. 2010. “Modding to the Big Leagues: Exploring the Space between Modders and the Game Industry.” First Monday 15 (5). Accessed November 28, 2019. https://doi.org/10.5210/fm.v15i5.2972.
:::

::: {.biblio}
Sotamaa, Olli. 2005. “‘Have Fun Working with Our Product!’: Critical Perspectives On Computer Game Mod Competitions.” In Proceedings of the 2005 DiGRA Conference: Changing Views—Worlds in Play. Vancouver, June 16–20. Conference Proceedings, 1–10. Accessed November 28, 2019. http://www.digra.org/digital-library/publications/have-fun-working-with-ourproduct-critical-perspectives-on-computergame-mod-competitions/.
:::

::: {.biblio}
———. 2010. “When the Game Is Not Enough: Motivations and Practices Among Computer Game Modding Culture.” Games and Culture 5, no. 3 (July): 239–55. https://doi.org/10.1177/1555412009359765.
:::

::: {.biblio}
Srnicek, Nick. 2016. Platform Capitalism. New York: John Wiley. Kindle Edition.
:::

::: {.biblio}
Sweet, Sam. 2013. “Idling in Los Santos.” New Yorker, September 20, 2013. Accessed November 28, 2019. https://www.newyorker.com/culture/culture-desk/idling-in-los-santos.
:::

::: {.biblio}
Taylor, T. L. 2009. “The Assemblage of Play.” Games and Culture 4, no. 4 (October): 331–39. https://doi.org/10.1177/1555412009343576.
:::

::: {.biblio}
Terranova, Tiziana. 2006. “Free Labor.” In Digital Labor: The Internet as Playground and Factory, edited by Trebor Scholz, 33– 68. New York, London: Routledge.
:::

## Nhiếp ảnh PlayStation: Hướng tới cách hiểu về nhiếp ảnh trong game

*Vladimir Rizov*

Tóm tắt Quá trình tái trung giới (remediation) nhiếp ảnh trong trò chơi điện tử ngày càng được tích hợp sâu rộng hơn vào gameplay, và do đó xứng đáng được thảo luận sâu hơn. Trong chương này, tôi đề xuất xem nhiếp ảnh trong game là sự tiếp nối của diễn ngôn nhiếp ảnh, và cho rằng những đặc thù về công nghệ lẫn thực hành của nó có thể được lý giải thông qua việc bàn luận các tri thức hiện có về nhiếp ảnh. Mục tiêu của tôi là tránh một cách nhìn bản chất luận về nhiếp ảnh và thảo luận sự tái trung giới của nó trong trò chơi điện tử như một sự tiếp nối của nhiếp ảnh nói chung. Hơn nữa, tôi khẳng định rằng tự sự giữ vai trò hết sức quan trọng trong việc khái niệm hoá và thấu hiểu sự tái trung giới nhiếp ảnh trong các thế giới game kỹ thuật số. Cuối cùng, tôi đề xuất một mô hình xây dựng trên những cách hiểu hiện nay về hành động game (gamic action) và tự sự, nhằm phân loại nhiếp ảnh trong game và tạo nền tảng cho các nghiên cứu trong tương lai.

Từ khoá Nhiếp ảnh trong game, hành động game, phối cảnh, tái trung giới

### Nhiếp ảnh trong game

Nhiếp ảnh trong game là thực hành tạo ra hình ảnh về các thế giới game—thông qua các công cụ sẵn có được tích hợp trong game, các cơ chế phần cứng (chẳng hạn như Ansel của Nvidia), việc chỉnh sửa game, hoặc thậm chí chụp ảnh trực tiếp màn hình. Thực hành này đang ngày càng trở nên phổ biến trong một trong những phương tiện truyền thông rộng khắp nhất của xã hội đương đại—trò chơi điện tử—và cần được định vị trong lịch sử cũng như diễn ngôn của nhiếp ảnh. Mục đích của chương này đơn giản và gồm hai vế: thứ nhất, tôi lập luận rằng nhiếp ảnh không chỉ là một thực hành sản xuất hình ảnh mà thực chất là một diễn ngôn đòi hỏi một bối cảnh để vận hành; thứ hai, tôi khẳng định rằng nhiếp ảnh trong game (từ đây gọi tắt là VGP) cần được hiểu dưới góc độ hành động game (gamic action) và tự sự theo nghĩa trong công trình nghiên cứu về game của Alexander R. Galloway (2006). Tôi cho rằng VGP, cũng giống như các hình thức nhiếp ảnh truyền thống, là một diễn ngôn giữ vị trí trung tâm đối với cách chúng ta hiểu về trò chơi điện tử, việc sử dụng phối cảnh và quá trình sản xuất hình ảnh. Trong lập luận của mình, tôi sẽ chỉ ra một số điểm tương đồng giữa thứ sẽ được gọi là nhiếp ảnh truyền thống dựa trên máy ảnh và nhiếp ảnh trong game. Suy cho cùng, điều cốt yếu không phải là những khác biệt hay bước tiến của VGP nằm ở đâu, mà là nó có thể cho chúng ta biết điều gì về nhiếp ảnh nói chung. Để làm được điều này, tôi đề xuất một mô hình nhằm lý giải VGP (xem thêm Rizov 2017).

### Nhiếp ảnh trong game, logic mỹ học và tự sự

Số lượng các công trình học thuật trong lĩnh vực này vẫn còn hạn chế (Poremba 2007; Giddings 2013; Moore 2014; Rokošný 2018; Gerling 2018; Möring và de Mutiis 2018), nhưng đã có những nỗ lực bàn luận về bản thể luận của VGP (Giddings 2013) cũng như thực hành và mối quan hệ của nó với các hình thức nhiếp ảnh truyền thống dựa trên máy ảnh (Poremba 2007). Gần đây nhất, Sebastian Möring và Marco de Mutiis (2018) đã đề xuất một mô hình nhằm lý giải VGP trong mối tương quan với điều kiện gameplay của một trò chơi cụ thể. Cindy Poremba đã tinh tế nhận ra những nét song song giữa môi trường trò chơi điện tử với các quan niệm về người chụp ảnh như điều mà Susan Sontag mô tả là “một du khách trong thực tại của người khác” (2008, 33). Hơn nữa, Poremba còn khảo sát các hình thức mà sự tái trung giới phương tiện nhiếp ảnh mang lại trong trò chơi điện tử, cũng như ý nghĩa của chúng trong không gian game. Bà thực hiện điều này với sự chú ý tới “niềm vui khi kiến tạo thành công diện mạo của một bức ảnh chuyên nghiệp” (Poremba 2007, 56).

Poremba xác lập một sự phân biệt quan trọng: khi bàn đến sự tái trung giới nhiếp ảnh trong trò chơi điện tử, môi trường thực tế hầu như không mấy hệ trọng. Nói cách khác, nhiếp ảnh ‘thực tế’ không nhất thiết xoay quanh hiện thực; việc nó được coi là ‘mang tính chỉ dấu’ (indexical), như Jacques Rancière chỉ ra (2004, 33), chỉ là một sự chuyển dịch mang tính lịch sử trong diễn ngôn. Tương tự cuộc thảo luận của Olli Leino về khái niệm “điều kiện gameplay” (2009), nếu ta xem xét game, ta phải nhìn vào người chơi. Do đó, nếu ta xem xét VGP, ta phải nhìn vào nhiếp ảnh gia trong game. Hiểu theo cách này, sự tái trung giới thành công của nhiếp ảnh trong trò chơi điện tử có thể được nhìn nhận từ các cân nhắc mang tính thực hành, và vì vậy được quyết định bởi mức độ mà các hành động nhiếp ảnh được chuyển dịch sang không gian ảo, chứ không phải bởi độ giống thật của cái ảo. Như Poremba đã đặt phép song song với các game bắn súng bạo lực:

> Xét về niềm thích thú của thực hành nhiếp ảnh, tính hiện thực tương đối của không gian game ít quan trọng hơn khả năng làm chủ chiến lược, sự khám phá và kỹ năng—những yếu tố cốt lõi tạo nên niềm vui khi kiến tạo thành công diện mạo của một bức ảnh chuyên nghiệp (cũng giống như những kỹ năng tương tự trong các game bắn súng truyền thống tái tạo lại niềm vui và sự phấn khích của những màn đấu súng điện ảnh, phần lớn tách rời khỏi thực tế của việc giết chóc) (Poremba 2007, 56).

Dù mối quan tâm chính của tôi ở đây không phải là niềm thích thú của thực hành nhiếp ảnh, Poremba đã chỉ ra rằng thành công của sự tái trung giới nhiếp ảnh nằm ở những lựa chọn thực hành và các khả dụng tính (affordance) của nó. Cách hiểu của bà đặt nhiếp ảnh với tư cách một thực hành lên hàng đầu, còn cơ chế vận hành vật chất và công nghệ của nó—tức là việc nó có dựa trên một thiết bị cảm quang hay không—chỉ là thứ yếu. Đi theo hướng tiếp cận này, tôi phát triển từ tấm gương của Rancière trong việc bác bỏ “một trong những luận điểm chủ đạo của chủ nghĩa hiện đại: [rằng] sự khác biệt giữa các loại hình nghệ thuật gắn liền với sự khác biệt về điều kiện công nghệ hay phương tiện hoặc chất liệu đặc thù của chúng” (2004, 31). Từ đó, tôi lập luận rằng nhiếp ảnh “không được xác lập như một nghệ thuật dựa trên bản chất công nghệ của nó” (sđd., 33), mà đúng hơn, nó đã được định hình như một diễn ngôn dưới cái mà Rancière gọi là “một logic mỹ học của một phương thức khả kiến” (sđd., 34). Nói cách khác, nhiếp ảnh không chỉ đơn thuần là một thực hành tạo ra hình ảnh mà còn là giao điểm của hiện thực vật chất, các quy ước thẩm mỹ và các quan hệ xã hội.

Theo nghĩa này, tôi cho rằng sự biến chuyển từ nhiếp ảnh sang VGP phải được hiểu là một sự tiếp nối, chứ không phải một sự đứt gãy, của logic mỹ học nói trên. Những biểu hiện của ‘phương thức khả kiến’ này đã tồn tại từ lâu và chỉ bị phóng đại thêm trong bối cảnh của cái ảo. Chẳng hạn, theo Vivian Sobchack, nói rộng ra, nhiếp ảnh có thể được hiểu như một phương thức của “tính khả kiến chưa từng có tiền lệ”, gắn bó mật thiết với logic văn hoá bá quyền của chủ nghĩa tư bản ở bất kỳ thời điểm nào (nhấn mạnh trong nguyên bản, 2016, 96). Theo nghĩa ấy, nhiếp ảnh cũng gắn kết sâu sắc với một chế độ thực dân biến đối tượng thành ‘kẻ khác’ (othering), và đan cài chặt chẽ với điều mà Jean-Louis Comolli mô tả là “một sự mở rộng về mặt địa lý của trường khả kiến và trường khả biểu: […] toàn bộ thế giới trở nên có thể nhìn thấy cùng lúc với việc nó trở nên có thể bị chiếm đoạt [sic]” (Comolli, dẫn theo Sobchack 2016, 96). Nói một cách đơn giản, bản thân nhiếp ảnh ngay từ đầu đã đặt nền tảng trên một mối quan hệ bất bình đẳng giữa người chụp ảnh và đối tượng được chụp, biểu hiện chủ yếu qua việc đối tượng không có quyền kiểm soát đối với sự lưu hành hình ảnh của chính mình (Azoulay 2019). Đối với lập luận của tôi về VGP, điều quan trọng cần nhấn mạnh là chiếc máy ảnh vẫn luôn là công cụ của giới có đặc quyền trong quá trình khuất phục, kiểm soát và tái sản xuất chúng (xem Rizov 2020a). Ở một bình diện, VGP duy trì logic của tính khả kiến chưa từng có tiền lệ bằng cách góp phần vào sự trỗi dậy của nhiếp ảnh ảo (ở đây được hiểu rộng là mọi hoạt động nhiếp ảnh diễn ra trong một môi trường kỹ thuật số), qua đó cho phép nhiếp ảnh thực dân hoá và vận hành trong một không gian mới—thế giới game. Ở bình diện khác, VGP tiếp nối logic mỹ học này thông qua việc vận dụng các kỹ thuật nhiếp ảnh vốn bắt rễ trong lịch sử của chính những thực hành thực dân ấy. Liên quan đến khía cạnh sau của tính liên tục này, Solomon-Godeau khẳng định rằng chiếc máy ảnh gắn liền với “sự thống trị, chiếm hữu, chiếm đoạt và xâm lược” (1991, 181). Tính liên tục này thể hiện rõ nét trong VGP; ví dụ, chiếc máy ảnh trở thành một công cụ bị vũ khí hoá như trong Bioshock (2k Boston 2007), hoặc nhân vật đại diện chỉ đơn giản là chụp ảnh môi trường xung quanh, như các cúp thưởng dành cho ảnh tự sướng kiểu du khách trong Watch Dogs 2 (Ubisoft 2016).

Khảo sát việc sử dụng nhiếp ảnh trong trò chơi điện tử từ một góc nhìn thuần tuý mang tính game chắc chắn sẽ bỏ sót các khía cạnh diễn ngôn của nó. Không còn nghi ngờ gì nữa, “game là hành động” (nhấn mạnh trong nguyên bản, Galloway 2006, 2) và, theo Espen Aarseth, chúng “vừa là đối tượng vừa là quá trình […] chúng không thể được đọc như văn bản hay được nghe như âm nhạc, chúng phải được chơi” (nhấn mạnh do tác giả thêm vào, 2001, không số trang). Tuy nhiên, để hiểu đúng ý nghĩa của một hành động cụ thể, cần có nhận thức về bối cảnh nơi ý nghĩa của chúng được thực thi và thương lượng.^2^ Như Galloway chỉ ra, hành động game tất yếu đắm mình trong một “thế giới toàn thể của hành động tự sự” (2006, 7), hay thế giới truyện (diegesis). Xét theo công trình của Paul Ricœur, thế giới của hành động tự sự này là một dạng kiến tạo cốt truyện (emplotment) trong trò chơi điện tử, thứ “cho phép nắm bắt đồng thời một cách trực giác […] những yếu tố vốn dĩ dị biệt” (Dowling 2011, 5). Bằng cách khám phá sự hội tụ hoặc sự phân kỳ hoàn toàn giữa hành động game và tự sự, một thế giới game có thể được thấu hiểu trọn vẹn thông qua “tính khả biến không ngừng trong đó, dường như, rốt cuộc mọi thứ vẫn giữ nguyên như cũ” (nhấn mạnh trong nguyên bản, Bown 2017, 9).

Sự tái trung giới nhiếp ảnh trong trò chơi điện tử vẫn là một vấn đề chưa được khai thác đúng mức, chính xác là trong mối liên hệ với cách nó trần thuật hành động—trong trường hợp này là hành động nhiếp ảnh. Chẳng hạn, trong khi Möring và de Mutiis đề xuất một mô hình về “các loại hình nhiếp ảnh trong trò chơi điện tử” gắn với khái niệm “điều kiện gameplay” của Leino (2018, 74), tôi đề xuất một hệ thống phân loại đặt hành động và tự sự/thế giới truyện làm các khái niệm trung tâm. Việc Möring và de Mutiis tập trung vào điều kiện gameplay có xu hướng đề cao sự phân biệt “giữa các cách tiếp cận dựa trên thực hành và các cách tiếp cận lấy nội dung làm trung tâm” trong việc tái trung giới nhiếp ảnh (sđd., 77)—điều mà theo lập luận của tôi là không chạm tới được một cách thực chất sự bền bỉ của diễn ngôn nhiếp ảnh trong VGP.

Cụ thể, một cách tiếp cận nhằm lý giải VGP mà phớt lờ vai trò của tự sự rất dễ bỏ qua tính đa nguyên và sắc thái tinh tế của diễn ngôn nhiếp ảnh trong cuộc thảo luận của mình. Việc chỉ liệt kê đơn thuần các thuật ngữ nhiếp ảnh hay các khả dụng tính của máy ảnh hiện diện trong VGP sẽ bỏ qua bối cảnh mà chúng thường được hiểu, cũng như vai trò mà chúng đảm nhiệm trong tự sự của một trò chơi điện tử. Ví dụ, vai trò của nhiếp ảnh trong Red Dead Redemption 2 (Rockstar Games, 2018; từ đây gọi tắt là RDR2) phức tạp hơn nhiều so với mối quan hệ của nó với điều kiện gameplay. Cụ thể hơn, nhiếp ảnh là một phần trung tâm trong bức chân dung lịch sử mà trò chơi khắc hoạ về miền Tây hoang dã cũng như những biến chuyển xã hội mà quá trình công nghiệp hoá mang lại vào thời điểm chuyển giao cuối thế kỷ XIX (về RDR2 trong mối liên hệ với độ chính xác lịch sử của nó, xem Rizov 2020b). Điều này thể hiện qua tám trường hợp riêng biệt, nhưng chưa phải tất cả: a) ở màn hình tải game, vốn hiển thị một quá trình tráng rửa ảnh được tua nhanh; b) ở việc trò chơi sử dụng máy ảnh lỗ kim (pinhole camera) (với các khả dụng tính sai lệch niên đại—tức tốc độ màn trập, thiết lập khẩu độ và do đó là thời gian phơi sáng, v.v. vốn bất khả thi vào thời bấy giờ); c) trò chơi cho phép người chơi được một nhiếp ảnh gia trong game chụp ảnh tại một hiệu ảnh phản ánh đúng thời kỳ đó; d) ở việc trò chơi truyền tải lịch sử nhiếp ảnh^3^ thông qua một loạt thẻ sưu tầm; e) trong một nhiệm vụ (quest) xoay quanh việc giúp đỡ một nhiếp ảnh gia phong cảnh; f) một mẫu quảng cáo trong danh mục mua sắm; g) tuỳ chọn tự chụp chân dung của chiếc máy ảnh lỗ kim trong game; và h) menu tạm dừng (» Hình 1).

Dù các hình 1a đến 1h gắn trực tiếp với gameplay, hình 1a có thể được xem là sự tạm đình chỉ gameplay, hay một điều kiện tiền-gameplay của trò chơi dưới hình thức màn hình tải game. Tuy nhiên, ví dụ ở hình 1a đóng góp đáng kể vào trải nghiệm của các thực hành VGP, hay các khả dụng tính gameplay, đằng sau các hình 1b–1h. Cụ thể, 1a thiết lập thế giới của RDR2 vừa là thứ cần được chụp ảnh, vừa là thứ có thể được chụp ảnh. Bằng cách này, màn hình tải game trực tiếp mô phỏng quá trình tráng rửa một bức ảnh được tua nhanh, đồng thời định hình hình thức tương tác với trò chơi được mở ra cho người chơi. Điều này cũng có ý nghĩa ở cấp độ tự sự, vì nó đóng khung thế giới của trò chơi trong mối tương quan với một diễn ngôn (nhiếp ảnh) về tính lịch sử, vốn đan cài sâu sắc với mạch ngầm thực dân trong công cuộc công nghiệp hoá miền Tây hoang dã.

Với nhận định đó, sự tái trung giới nhiếp ảnh trong trò chơi điện tử cần được hiểu rộng hơn chứ không chỉ là thực hành chụp ảnh hay nội dung của các bức ảnh như Möring và de Mutiis lập luận (2018, 77), mà còn gắn bó mật thiết với diễn ngôn nhiếp ảnh và việc sử dụng bức ảnh như “một vật thể trong một bối cảnh” (Sontag 2008, 82). Đây không phải là một quan điểm mới trong lý thuyết nhiếp ảnh. Alan Sekula đã đề cập đến tính bất định về nghĩa của một bức ảnh khi lập luận rằng “mọi thông điệp nhiếp ảnh tất yếu đều do bối cảnh quy định” (2016, 4); John Tagg khẳng định rằng nhiếp ảnh không có bản sắc riêng của chính nó (1988, 63), và mọi cách hiểu về nó tất yếu sẽ biến thiên tuỳ theo các diễn ngôn và các quan hệ quyền lực chi phối nó (xem Edwards

*Hình 1. Red Dead Redemption 2, các hình thức tái trung giới nhiếp ảnh: (1a) trên cùng bên trái, màn hình tải game; (1b) trên cùng bên phải, ảnh chụp bằng máy ảnh trong game; (1c) hàng thứ hai bên trái, ảnh chân dung chụp tại hiệu ảnh; (1d) hàng thứ hai bên phải, thẻ sưu tầm; (1e) hàng thứ ba bên trái, đoạn phim cắt cảnh trong nhiệm vụ của nhiếp ảnh gia; (1f) hàng thứ ba bên phải, quảng cáo đèn chiếu thần kỳ (magic lantern); (1g) ảnh tự chụp chân dung bằng máy ảnh trong game; (1h) menu tạm dừng.*

![](img/cap-05.jpg)

2001, 11). Nói một cách đơn giản, hình 1a, tuy không phải là một phần của gameplay, nhưng lại là một phần của tự sự, và vì thế, nó định hình điều kiện gameplay của VGP trong RDR2. Hơn nữa, các hình 1b–1h càng củng cố thêm luận điểm rằng nhiếp ảnh vừa là một công cụ trong thế giới (nơi nhiếp ảnh là điều diễn ra bên trong thế giới và tự sự của trò chơi), vừa là một diễn ngôn định hình sự tương tác với trò chơi. Việc RDR2 có phải là một mộng tưởng thực dân hay không nằm ngoài phạm vi của chương này. Tuy nhiên, cần lưu ý rằng nó chắc chắn bộc lộ những đặc trưng của một mộng tưởng như thế—thế giới mở, vừa đang bị công nghiệp hoá làm biến dạng vừa còn những nơi chưa có dấu chân con người, mang đậm nỗi hoài niệm và cho thấy nỗi âu lo của nhiếp ảnh trước sự trôi đi của lịch sử cũng như sự bất lực của nó trong việc ghi chép lại những biến đổi ấy (Edwards 2001).

Cách thể hiện diễn ngôn nhiếp ảnh của RDR2, dù phức tạp và toàn diện, song không hoàn toàn là một ngoại lệ. Những game như Life is Strange: Episode 1 (Dontnod Entertainment 2015), Firewatch (Campo Santo 2016) hay 1979 Revolution: Black Friday (iNK Stories 2016) đều tham gia vào những quá trình tái trung giới (remediation) nhiếp ảnh, ở các mức độ khác nhau, gắn kết với tính vật chất của thực hành nhiếp ảnh cũng như khía cạnh phản tư của nó. Trong Life is Strange, người chơi chỉ đơn thuần được nhắc đưa ra quyết định nhị nguyên xem ngay từ đầu có chụp ảnh hay không. Trong Firewatch, nhân vật đại diện được trao một chiếc máy ảnh dùng một lần (một lần nữa, không đòi hỏi những cân nhắc công nghệ mang tính thực hành, rất giống với việc sử dụng máy ảnh dùng một lần ngoài đời thực) và người chơi thậm chí còn có khả năng lựa chọn in những bức ảnh chụp trong game ra thành ảnh ‘thật’. Trong 1979 Revolution: Black Friday, vai trò của nhiếp ảnh trong cuộc cách mạng Iran năm 1979 chiếm vị trí trung tâm trong tự sự của game — đến mức nhân vật đại diện chính là một nhiếp ảnh gia. Điểm thú vị nhất ở đây là việc sử dụng các bức ảnh như những vật thể mang tính vật chất và xã hội bắt rễ sâu trong lịch sử. Nhân vật chính được thúc đẩy chụp những bức ảnh mô phỏng lại các bức ảnh lịch sử về sự kiện năm 1979 tại Tehran, qua đó đặt phiên bản VGP của 1979 Revolution: Black Friday bám rễ vững chắc vào diễn ngôn lịch sử về nhiếp ảnh tư liệu và sư phạm.

Trên cơ sở đó, tôi đề xuất một cách hiểu về VGP dựa trên khái niệm hành động nhiếp ảnh và diễn ngôn nhiếp ảnh. Tiếp nối cách khung hoá VGP của Poremba như bao gồm “chiến lược, khám phá và kỹ năng” (2007, 56), cách hiểu này nhìn nhận nhiếp ảnh không chỉ đơn thuần là một phương tiện truyền thông dựa trên công nghệ. Để làm được điều này, tôi dựa vào cách định thức mang tính kiến tạo của Max Weber về ‘hành động xã hội’: “Hành vi như vậy là hành động ‘xã hội’ khi ý nghĩa mà chủ thể hay các chủ thể hành động hướng tới có liên hệ với hành vi của những người khác, và hành động ấy được định hướng theo mối liên hệ đó” (2019, 79).

Với tinh thần đó, hành động nhiếp ảnh cần được hiểu là hành động mà ý nghĩa của thực hành — tức chiến lược, sự khám phá và kỹ năng — gắn liền với khả dụng tính (affordance) của việc ghi hình nhiếp ảnh. Trong trường hợp của VGP, điều quan trọng cần lưu ý là điều kiện gameplay của các game nên được hiểu như luôn mang tiềm năng nhiếp ảnh. Hiểu theo cách này, các biểu hiện chơi VGP không phải là “lối chơi biến đổi” như Möring và de Mutiis khẳng định (2018, 81), mà đúng hơn là một dấu hiệu rõ rệt cho thấy mức độ đan xen sâu sắc giữa video game và nhiếp ảnh, cũng như giá trị của khái niệm trung giới nhiếp ảnh (photomediation) (Zylinska 2016). Hơn nữa, cách định thức của Weber còn làm rõ rằng hành động xã hội thực chất có tính tổ chức và tồn tại những “cấu trúc cô đọng và duy trì những hành động ngẫu nhiên thành các tiến trình xã hội bền vững” (Tribe 2019, 75). Cách thức thấu hiểu những cấu trúc ấy chính là mục tiêu của phần tiếp theo.

### Mô hình

Để khám phá sự tương tác qua lại giữa tự sự và hành động, tôi sẽ đưa ra một mô hình khảo sát điểm hội tụ và phân kỳ giữa chúng. Để thực hiện điều này, tôi dựa trên mô hình hành động game (gamic action) của Galloway, trong đó ông đưa ra một bảng phân loại học sử dụng cả tự sự lẫn hành động (2006). Sự nhấn mạnh vào hành động — tức là nhìn nhận video game như “một phương tiện dựa trên hành động” (nhấn mạnh trong bản gốc, sđd., 3) — giúp phân biệt giữa các quyền chủ động (agency) ở cấp độ máy và ở cấp độ người điều khiển (operator). Chẳng hạn, trích lời Galloway: “[C]hiến thắng Metroid Prime là hành động của người điều khiển, nhưng thua cuộc lại là hành động của máy” (sđd., 5). Mặc dù hai hành động này biểu hiện như “một hiện tượng duy nhất, thống nhất” (sđd.), sự phân biệt ở cấp độ phân tích vẫn tỏ ra rất hữu ích. Hơn nữa, các hành động — dù do máy hay người điều khiển thực hiện — đều mang ý nghĩa khác nhau trong mối quan hệ với tự sự. Theo công trình của Galloway, tôi sử dụng hai thuật ngữ thuộc thế giới truyện (diegetic) và ngoài thế giới truyện (nondiegetic) để lý giải điều này — “[t]hế giới truyện của một video game là toàn bộ thế giới hành động tự sự của game đó” (sđd., 7). Ví dụ, ta có thể phân biệt giữa một hành động di chuyển (một hành động của người điều khiển thuộc thế giới truyện) do người chơi thực hiện, với một hành động môi trường nền (ambience act) được định sẵn bằng thuật toán để diễn ra chừng nào game còn đang chạy (một hành động của máy thuộc thế giới truyện). Như có thể thấy trong mô hình của Galloway, cả hai hành động đều diễn ra trong thế giới truyện của game nhưng bắt nguồn từ một quyền chủ động khác nhau (» Hình 2).

Trên cơ sở khái niệm hành động game này, tôi đề xuất một cách hiểu tương tự đối với quá trình tái trung giới nhiếp ảnh trong video game. Hành động nhiếp ảnh có thể được tích hợp sẵn vào thế giới game, hoặc nằm bên ngoài nó và chỉ có thể thực hiện được bằng cách hack; nó có thể được tích hợp vào thế giới truyện — tức “toàn bộ thế giới hành động tự sự” (Galloway 2006, 7) — của thế giới ấy, hoặc được tích hợp vào bản thân game nhưng không thuộc thế giới truyện của game (» Hình 3). Chẳng hạn, những ví dụ tương phản trong số các game đã nêu là RDR2 và Life is Strange: Episode 1; ở game thứ nhất, người chơi có thể tuỳ ý sử dụng máy ảnh (một khi đã nhận được nó trong cốt truyện), trong khi ở game thứ hai, người chơi chỉ có thể thực hiện việc chụp ảnh khi được hệ thống gợi nhắc.

Xét về hành động ngoài thế giới truyện, quá trình tái trung giới nhiếp ảnh trở nên phức tạp hơn đôi chút. Chẳng hạn, các biểu hiện hành động nhiếp ảnh của máy nằm ngoài thế giới truyện được thực hiện thông qua một chế độ chụp ảnh (photo mode) bổ trợ tích hợp sẵn trong game (ví dụ như trong Control (Remedy Entertainment 2019)), nhưng không phải là một phần của hành động tự sự. Để truy cập chế độ chụp ảnh, người điều khiển phải tạm ngưng video game bằng cách tạm dừng, và thông qua cái mà Galloway gọi là một “hành động menu” (menu act) (2006, 37) để bước vào chế độ chụp ảnh. Cách phân loại chế độ chụp ảnh như vậy thoạt nhìn có vẻ hơi mâu thuẫn xét theo biểu đồ của Galloway (» Hình 2), bởi nó đòi hỏi một hành động của người điều khiển để truy cập vào thứ về bản chất là một hành động của máy. Mặc dù chế độ chụp ảnh có vẻ là một hành động do người điều khiển khởi phát, ở đây tôi phân biệt giữa hành động do người điều khiển khởi phát nhưng tích hợp trong máy, với hành động do người điều khiển khởi phát nhưng nằm ngoài máy. Để làm rõ điều này, cần phải hiểu ví dụ về sự hội tụ của quá trình tái trung giới nhiếp ảnh ngoài thế giới truyện từ phía người điều khiển — cụ thể là việc làm mod và hack video game với mục đích tạo ra hình ảnh (» Bảng 1). Trong khi Galloway dường như giả định rằng các hành động game chỉ diễn ra bên trong game, tôi nhấn mạnh những trường hợp mà kịch bản game bị buộc ngừng chạy nhưng vẫn mang tính một hành động game

*Hình 2. Sơ đồ của Alexander R. Galloway về thế giới truyện và hành động.*

![](img/cap-06.jpg)

*Hình 3. Điều chỉnh mô hình của Galloway (» Hình 2) trong mối liên hệ với nhiếp ảnh trong game.*

![](img/cap-07.jpg)

về mặt chủ đích, chẳng hạn thông qua việc làm mod cho một game. Theo định nghĩa về hành động nhiếp ảnh đối với VGP đã đề xuất ở trên, việc can thiệp vào game — chẳng hạn như chỉnh sửa tệp tin, khiến game không thể chơi được ở độ phân giải cao — thực chất là dấu hiệu của thực hành nhiếp ảnh và của những chiến lược triển khai thực hành này vào bối cảnh video game. Những người thực hành VGP như Duncan Harris, Leonardo Sang hay K Putt đều tham gia đúng vào thực hành này. Hệ thống phân loại học được trình bày trong phần này vẫn đang trong quá trình hoàn thiện và sẽ tiếp tục được cập nhật cùng với các nghiên cứu lịch sử sâu hơn về phương tiện video game. Bảng trên minh hoạ chi tiết hơn về hành động game nhiếp ảnh cùng các ví dụ tiêu biểu.

### Lời kết

Thực tế rằng một bức ảnh là một đối tượng được cấu thành về mặt diễn ngôn là một điểm quan trọng cần được nhấn mạnh lại. Thật dễ bị cuốn theo giả định rằng điều này chỉ ra sự tương đương giữa cả hai loại hình nhiếp ảnh. Người ta thậm chí có thể liên hệ song song với điện ảnh, và cụ thể hơn là bộ phim Rear Window của Alfred Hitchcock (Mỹ 1954). Chính vì tình trạng bất động của nhân vật chính, như Sontag kể lại, mà anh ta buộc phải ghi lại những gì mình nhìn thấy bằng một chiếc máy ảnh; chính xác hơn, vì bị tước mất khả năng hành động, anh ta cảm thấy “việc chụp ảnh thậm chí còn trở nên quan trọng hơn. Ngay cả khi không tương thích với sự can thiệp theo nghĩa vật lý, việc sử dụng máy ảnh vẫn là một hình thức tham gia” (2008, 8). Xét theo góc độ VGP, việc sử dụng máy ảnh vẫn là đang chơi game, chẳng kém gì việc đó là một hành động nhiếp ảnh.

*Bảng 1. Hành động game nhiếp ảnh. Diễn giải mô hình qua các ví dụ (đồ hoạ của tác giả).*

| Loại hành động | Mô tả | Hình thái hành động | Tính chất hành động | Ví dụ tiêu biểu |
|------------|--------------------------|----------|----------|------------|
| Hành động người điều khiển thuộc thế giới truyện | Nhân vật đại diện sở hữu thiết bị nhiếp ảnh có thể sử dụng tuỳ ý. | Chơi tự do | Tuỳ chọn | Loạt game Watch Dogs, Red Dead Redemption 2, Firewatch |
| Hành động máy thuộc thế giới truyện | Người điều khiển buộc phải thực hiện một hành động game nhiếp ảnh để tiến triển trong game. | Chơi định sẵn (Quy trình) | Bắt buộc | Life is Strange, 1979 Revolution: Black Friday, Pokémon Go |
| Hành động máy ngoài thế giới truyện | Chế độ chụp ảnh tích hợp sẵn, chỉ truy cập được bằng cách tạm ngưng thế giới truyện của game. | Mã nguồn | Do người điều khiển khởi phát, tích hợp trong game | Horizon: Zero Dawn, Forza Horizon 3, Control |
| Hành động người điều khiển ngoài thế giới truyện | Tạm ngưng mã game đang chạy để sửa đổi game nhằm tạo ra hình ảnh. | Hack | Do người điều khiển khởi phát, nằm ngoài game | Duncan Harris, Leonardo Sang, K Putt, Ansel của Nvidia |

Nhiếp ảnh cấu thành nên, đồng thời được cấu thành từ khía cạnh mang tính chính trị này của ‘phương thức khả kiến’, vốn giữ vai trò trung tâm trong việc thấu hiểu “chế độ chân lý”^4^ của thời cuộc hiện nay (Fontcuberta 2014, 7). Quan trọng hơn, người chụp ảnh chính là động lực chủ chốt của sự mở rộng tính khả kiến này. Theo lời Sontag, “[n]gười chụp ảnh luôn cố gắng thuộc địa hoá những trải nghiệm mới hoặc tìm ra những cách nhìn mới đối với các chủ thể quen thuộc — nhằm chống lại sự nhàm chán. Bởi sự nhàm chán chỉ là mặt trái của niềm say mê: cả hai đều phụ thuộc vào việc đứng bên ngoài thay vì ở bên trong một tình huống, và cái này dẫn tới cái kia” (2008, 33).

Để nêu thêm một luận điểm khác liên quan đến video game và các quá trình trung giới nhiếp ảnh, VGP chính là điểm hội tụ giữa quan sát và hành động trong trải nghiệm. Có thể nói rằng nhiếp ảnh, ngay cả ở hình thức phi ảo hiện nay bên ngoài video game, đã trở thành một hành động trung gian. Người ta không còn tiêu dùng mà không trung giới hoá chính hành vi tiêu dùng ấy; người ta không còn trải nghiệm trừ phi sự hiện diện của bản thân được phô bày ra thành khả kiến; v.v. Chính bản thân phương tiện video game có thể được hiểu như một sự trung giới hoá hành động; trong trường hợp này, VGP mang ý nghĩa đặc biệt tiêu biểu. Dù việc bản thể luận hoá sự khác biệt về mặt công nghệ có thể rất hấp dẫn, trong bài viết này tôi đã đi theo cách định thức của Comolli về điện ảnh như một ‘cỗ máy của cái khả kiến’ và cố gắng áp dụng nó vào trường hợp của VGP, nơi mà: “Nếu cỗ máy xã hội sản xuất ra các biểu trưng, thì nó cũng tự sản xuất ra chính mình từ các biểu trưng — thứ biểu trưng vận hành đồng thời với tư cách là phương tiện, chất liệu và điều kiện của tính xã hội” (1980, 121).

Như vậy, chúng ta đi tới luận điểm mang tính bản thể luận về VGP — bản thân video game là một sự tái trung giới căn bản đối với bức ảnh, đối với hình ảnh. Ý nghĩa của VGP không nằm ở việc nó vượt ra ngoài hình ảnh, hay nằm ở sự thuần khiết đã bị từ bỏ của hình ảnh ánh sáng nguyên bản, mà nằm ở sự vật hoá căn bản và mang tính bản thể luận đối với hình ảnh, đến mức người ta không còn nói về “những thực tại được hiểu dưới dạng hình ảnh [mà là] những thực tại được hiểu chính là hình ảnh, là ảo ảnh” (nhấn mạnh của tác giả, Sontag 2008, 119). Rốt cuộc, để vang vọng lời của Sontag thêm một lần nữa, nhiếp ảnh trong game cho chúng ta thấy rằng chúng ta là những du khách trong các thế giới ảo (sđd., 44).

**Chú thích**

1. Xin gửi lời cảm ơn đến Patrick Rupert-Kruse và Lars C. Grabbe vì đã mang lại cơ hội đầu tiên để trình bày về chủ đề này tại hội thảo Moving Images ở Kiel năm 2017, nơi Derrick de Kerckhove đã ân cần dành cho tôi những phản hồi đầy khích lệ.

2. Người ta không khỏi liên tưởng đến tiểu thuyết Quesadillas (2013) của nhà văn Juan Pablo Villalobos và khoảnh khắc Orestes, nhân vật chính, bắt gặp một chiếc máy chơi game Atari: “Thế giới được cai trị bởi một đám môn đồ Aristotle tẻ nhạt đến khó tin. Tôi không hiểu niềm vui nằm ở đâu ngoài việc kiểm chứng rằng thiết bị ấy luôn làm đúng những gì ta ra lệnh. Phải chăng đó là nghịch lý của việc phát minh ra một cỗ máy kỳ quặc mà những mộng tưởng của nó lại dùng để kiểm chứng các quy luật của thực tại?” (sđd., 42)

3. Loạt thẻ sưu tầm liệt kê hàng loạt phát minh công nghệ của thế kỷ XIX gợi lên một đại tự sự rộng lớn hơn về công nghiệp hoá và vai trò của nó trong sự chuyển hoá của miền Viễn Tây Hoang Dã. Nhìn rộng hơn, điểm này phản ánh vai trò trung tâm mà diễn ngôn nhiếp ảnh (với tư cách là một phương tiện dựa trên công nghệ) có thể đảm nhiệm trong cách chúng ta hiểu về lịch sử và tiến bộ.

4. Như đã lưu ý, VGP là sự tiếp nối của một phương thức khả kiến vốn được nhiếp ảnh khởi xướng vào thập niên 1840 và, do đó, VGP chỉ là sự khuếch đại thêm những đặc tính vốn đã nội tại trong nhiếp ảnh. Ở phiên bản hiện tại, phương thức khả kiến này không còn bị ràng buộc vào ý niệm về bằng chứng nữa, và trích lời W.J.T. Mitchell: “hình ảnh không còn được bảo đảm như là chân lý thị giác” (2015, 49). Tuy vậy, như nhiếp ảnh gia Joan Fontcuberta từng khẳng định: “những sản phẩm của máy ảnh là các chất liệu […] mang lấy […] một giá trị biểu tượng mà chúng ta rất nên phân tích khi cố gắng đánh giá các chế độ chân lý mà mỗi xã hội tự ấn định cho mình” (2014, 7).

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1: Screenshots by the author, Rockstar Games 2018.
:::

::: {.biblio}
Fig. 2: Galloway 2006, 37.
:::

::: {.biblio}
Fig. 3: Graphic by the author.
:::

*Danh mục game*

::: {.biblio}
1979 Revolution: Black Friday (iNK Stories, iNK Stories 2016).
:::

::: {.biblio}
Bioshock (2K Boston, 2K Games 2007).
:::

::: {.biblio}
Control (Remedy Entertainment, 505 Games 2019).
:::

::: {.biblio}
Firewatch (Campo Santo, Panic 2016).
:::

::: {.biblio}
Forza Horizon 3 (Turn 10 Studios, Playground Games, Xbox Game Studios 2016).
:::

::: {.biblio}
Horizon Zero Dawn (Guerilla Games, Sony Interactive Entertainment 2017).
:::

::: {.biblio}
Life is Strange: Episode 1 (Dontnod Games, Square Enix 2015).
:::

::: {.biblio}
Neko Atsume: Kitty Collector (Hit-Point, 2014).
:::

::: {.biblio}
Pokémon Go (Niantic/The Pokémon Company, 2016).
:::

::: {.biblio}
Red Dead Redemption 2 (Rockstar Studios, Rockstar Games 2018).
:::

::: {.biblio}
Watch Dogs series (Ubisoft Montreal, Ubisoft 2014–).
:::

*Danh mục phim*

::: {.biblio}
Rear Window (D: Alfred Hitchcock, US 1954).
:::

*Tài liệu*

::: {.biblio}
Aarseth, Espen. 2001. “Computer Game Studies, Year One.” Game Studies 1 (1). Accessed November 21, 2019. http://gamestudies.org/0101/editorial.html.
:::

::: {.biblio}
Azoulay, Ariella Aïsha. 2019. Potential History: Unlearning Imperialism. London: Verso Books.
:::

::: {.biblio}
Barthes, Roland. 1982. Camera Lucida: Reflections on Photography. New York: Hill and Wang.
:::

::: {.biblio}
Bown, Alfie. 2017. The PlayStation Dreamworld. London: Polity.
:::

::: {.biblio}
Comolli, Jean-Louis. 1980. “Machines of the Visible.” In The Cinematic Apparatus, edited by Teresa de Lauretis and Stephen Heath, 121–42. New York: St. Martin’s Press.
:::

::: {.biblio}
Dowling, William. 2011. Ricoeur on Time and Narrative: An Introduction to “Temps et récit.” Notre Dame, IN: University of Notre Dame Press.
:::

::: {.biblio}
Edwards, Elizabeth. 2001. Raw Histories: Photographs, Anthropology and Museums. Oxford: Berg.
:::

::: {.biblio}
Fontcuberta, Joan. 2014. Pandora’s Camera: Photogr@phy After Photography. London: MACK Books.
:::

::: {.biblio}
Galloway, Alexander R. 2006. Gaming: Essays on Algorithmic Culture. Minneapolis, London: MIT Press.
:::

::: {.biblio}
———. 2012. The Interface Effect. London: MIT Press.
:::

::: {.biblio}
Gerling, Winfried. 2018. “Photography in the Digital: Screenshot and in-game photography.” Photographies 11 (2–3): 149–167.
:::

::: {.biblio}
Giddings, Seth. 2013. “Drawing Without Light: Simulated Photography in Videogames.” In The Photographic Image in Digital Culture, edited by Martin Lister, 1–14. London, New York: Routledge.
:::

::: {.biblio}
Leino, Olli Tapio. 2009. “Understanding Games as Played: Sketch for a first-person perspective for computer game analysis.” In Proceedings of the Philosophy of Computer Games Conference 2009. Oslo University, August 13–15, Conference Proceedings. Accessed November 2019. https://www.academia.edu/476471/Under standing\_Games\_as\_Played\_Sketch\_for\_a\_ first-person\_perspective\_for\_computer\_ game\_analysis.
:::

::: {.biblio}
Mitchell, W.J.T. 2015. Image Science: Iconology, Visual Culture, and Media Aesthetics. Chicago, London: University of Chicago Press.
:::

::: {.biblio}
Moore, Christopher. 2014. “Screenshots as Virtual Photography: Cybernetics, Remediation, and Affect.” In Advancing Digital Humanities, edited by Paul Longley Arthur and Katherine Bode, 141–60. Basingstoke, London: Palgrave Macmillan.
:::

::: {.biblio}
Möring, Sebastian, Marco de Mutiis. 2018. “Camera Ludica: Reflections on Photography in Video Games.” In Intermedia Games—Games Inter Media: Video Games and Intermediality, edited by Michael Fuchs and Jeff Thoss, 69–93. New York: Bloomsbury.
:::

::: {.biblio}
Poremba, Cindy. 2007. “Point and Shoot: Remediating Photography in Gamespace.” Games and Culture 2 (1): 49–58.
:::

::: {.biblio}
Rancière, Jacques. 2004. The Politics of Aesthetics: The Distribution of the Sensible. London, New York, Continuum.
:::

::: {.biblio}
Rizov, Vladimir. 2017. “Photography in Video Games.” In Bewegtbilder 2017—Medialität Multimodalität Materialität—Tag 2, Conference at the University of Applied Science Kiel, May 4–5. YouTube video, 6:40:57. Uploaded by Interdisziplinäres Labor für Immersionsforschung. Streamed live on May 5. Accessed November 24, 2019. https://youtu.be/Pr5NFFULMdQ.
:::

::: {.biblio}
———. 2020a. “The Photographic City: Modernity and the Origin of Urban Photography.” City 23 (6): 774–91.
:::

::: {.biblio}
———. 2020b. “Narrative Redemption: A Commentary on McGregor’s Narrative Justice.” The Journal of Aesthetic Education 54 (4, forthcoming).
:::

::: {.biblio}
Rokošný, Ivan. 2018. “Screenshot as an Art: An Aesthetics of In-Game Photography.” Marketing Identity 6 (1–2): 220–31.
:::

::: {.biblio}
Sekula, Alan. 2016. Photography Against the Grain: Essays and Photo Works 1973–1983. London: MACK Books.
:::

::: {.biblio}
Sobchack, Vivian. 2016. “The Scene of the Screen: Envisioning Photographic, Cinematic, and Electronic ‘Presence.’” In POST-CINEMA: Theorizing 21st-Century Film, edited by Shane Denson and Julia Leyda, 88–128. Falmer: Reframe Books.
:::

::: {.biblio}
Solomon-Godeau, Abigail. 1991. Photography at the Docks: Essays on Photographic History, Institutions, and Practices. Minneapolis: University of Minnesota Press.
:::

::: {.biblio}
Sontag, Susan. 2008. On Photography. New York: Rosetta Books.
:::

::: {.biblio}
Tagg, John. 1988. The Burden of Representation: Essay on Photographies and Histories. Minneapolis: University of Minnesota Press.
:::

::: {.biblio}
Tribe, Keith. 2019. “Overview of Chapter One.” In Economy and Society, by Max Weber, 74–76. Edited and translated by Keith Tribe. Cambridge, MA, London: Harvard University Press.
:::

::: {.biblio}
Villalobos, Juan Pablo. 2013. Quesadillas. Translated by Rosalind Harvey. London: And Other Stories.
:::

::: {.biblio}
Weber, Max. 2019. Economy and Society, edited and translated by Keith Tribe. Cambridge, MA, London: Harvard University Press.
:::

::: {.biblio}
Zylinska, Joanna. 2016. Introduction to Photomediations: A Reader, edited by Joanna Zylinska and Kamila Kuc, 7–17. London: Open University Press.
:::

# 2. Các topos, địa hình và tô-pô: Những cấu trúc không gian của thế giới game

## Sảnh hình thế giới: Về kiến trúc tính của skybox thế giới mở và những hàm ý ý thức hệ của thời-không thế giới mở

*Marc Bonner*

Tóm tắt Chương này là một nghiên cứu xuyên ngành về kiến trúc tính (architectonics) của các game thế giới mở với mục tiêu kép. Thứ nhất, không gian nội tại của game thế giới mở và chức năng của chúng với tư cách không gian ảo ảnh sẽ được phân tích dựa trên các khía cạnh công nghệ và cấu trúc của skybox (hộp trời) cùng cảnh quan bên trong phi tuyến tính của nó. Qua đó, game thế giới mở sẽ được định nghĩa là sảnh hình thế giới (world-shaped hall). Thứ hai, các động lực không-thời gian bên trong sảnh hình thế giới—cụ thể là sự chênh lệch quyền lực giữa những lộ trình hành động do người chơi khởi xướng với các hệ thống dẫn đường và chiến lược điều phối do nhà phát triển thiết lập—sẽ được khảo sát. Chúng hiện thân cho tô-pô và địa hình của cái sẽ được định nghĩa là thời-không thế giới mở (open world chronotope). Theo đó, sảnh hình thế giới và thời-không thế giới mở có mối quan hệ tương hỗ và định hình nên những đặc trưng đặc thù về mặt truyền thông của game thế giới mở. Từ đây, chương này đặt nền tảng cho các nghiên cứu sâu hơn về game thế giới mở nói riêng và không gian game nói chung.

Từ khoá Thế giới mở, skybox, sảnh hình thế giới, kiến trúc, Crystal Palace, thời-không (chronotope), không-thời gian, ý thức hệ, thiết kế game, Deleuze và Guattari, Bakhtin

### Dẫn nhập—Về kiến trúc tính của skybox

Skybox bao bọc thế giới game được sắp đặt theo không gian ba chiều bằng khối lập phương hoặc khối cầu của nó. Xét về chức năng và cấu trúc, đây là một loại hình kiến trúc mà Hans Hollein từng kêu gọi ngay từ năm 1968: theo ông, bản thân kiến trúc cần được tái định khung, đồng thời chất liệu và phương tiện của nó phải được mở rộng. Động lực then chốt phải là hiệu ứng thông tin (“Informationseffekt”), thứ cho phép trải nghiệm kiến trúc thông qua các phương tiện truyền thông khác (1968). Ở đây, Hollein đặt ví dụ về màn hình hiển thị trực diện (HUD) của phi công tiêm kích vào bối cảnh như một công trình có kích thước tối thiểu, bao bọc trực tiếp một môi trường toàn cầu. Một nền kiến trúc như vậy mở rộng các giác quan tiếp nhận của con người thông qua những kết nối viễn thông, nhằm truyền tải tức thời những khu vực rộng lớn và xa xôi đến phi công. Theo Hollein, nhân loại luôn sử dụng kiến trúc để khuếch đại phạm vi hành động của mình cả về thể chất lẫn tâm lý, và qua đó điều tiết môi trường xung quanh thành một nhân sinh quyển (anthroposphere). Cùng năm với lời kêu gọi cấp tiến của Hollein về việc tư duy lại kiến trúc, Ivan Sutherland giới thiệu thiết bị hiển thị gắn đầu đầu tiên, Sword of Damocles, mở ra một trải nghiệm hoàn toàn mới về các thế giới ba chiều. Hai bước tiến này, cùng nhiều thành tựu khác, tạo nên nền móng cho kính thực tế ảo (VR) ngày nay cũng như cho các thế giới game kỹ thuật số phức tạp.

Thú vị thay, hầu hết các thế giới game đều sử dụng một “hệ thống dẫn đường thông tin” (Rotzetter 2018, 173) dưới dạng thực tế tăng cường (AR) hoặc các giao diện mô phỏng HUD nhằm giúp người chơi định hướng bên trong các cấu trúc level.^1^ Điều này càng đúng hơn đối với những kiến trúc phi tuyến tính rộng lớn của game thế giới mở.^2^ Lev Manovich, cùng nhiều học giả khác, nhấn mạnh việc điều hướng không gian như một điểm khu biệt cốt yếu so với các phương tiện truyền thông cũ hơn (2002, 183): “[T]hời gian đã trở thành một hình ảnh phẳng hay một cảnh quan, một thứ để ngắm nhìn hay điều hướng băng qua. Nếu có một tu từ học hay mỹ học mới nào khả dĩ ở đây, nó có thể ít liên quan đến việc sắp đặt thời gian bởi một nhà văn hay một nhà hùng biện, mà gắn nhiều hơn với sự lang thang trong không gian” (sđd., 78).^3^

Dù skybox được kiến tạo như một khối lập phương hoặc khối cầu, từ góc nhìn của người chơi bên trong thế giới game, nó lại được trải nghiệm như một khoảng mênh mông dường như vô định. Đặc biệt vào buổi bình minh của các thế giới game ba chiều trong thập niên 1990—chẳng hạn Quake (id Software 1996), Half-Life (Valve Corporation 1998) hay Unreal Tournament (Digital Extremes/Epic Games 1999)—do những giới hạn kỹ thuật, skybox có thể dễ dàng bị nhận diện tách biệt khỏi các bề mặt chất liệu chi tiết hơn và những lưới đa giác giàu tính điêu khắc hơn của cấu trúc level chủ động.^4^ Trong các thế giới game ấy, skybox hiện lên với điểm ảnh thô ráp, bảng màu hạn chế, và các mặt của nó chỉ là những lớp phẳng hai chiều. Trong các trò chơi máy tính ngày nay, việc mô phỏng thời tiết động, chu kỳ ngày và đêm, công nghệ tạo mây thể tích cùng với các cấu trúc level thụ động ba chiều mang tính tạo hình—như các dãy núi, bụi rậm dày đặc hay đại dương bất tận—đã che mờ đi skybox và chức năng biên giới thế giới của nó (» Hình 1). Bởi vậy, một cấu trúc level thụ động vận hành tương tự như địa hình giả (faux terrain) quen thuộc trong tranh toàn cảnh (panorama) hay mô hình sa bàn (diorama) (Jost 2015, 42). Với tư cách một khu vực không thể đi vào được thiết định sẵn và chứa đầy các vật thể mang tính điêu khắc, nó đóng vai trò trung gian giữa cấu trúc level chủ động và skybox toàn cảnh khổ lớn nhằm che giấu mối nối giữa hai bên bằng cách dàn dựng một sự chuyển tiếp mượt mà. Theo Kilian Jost, bằng cách đó, ảo ảnh về sự vô tận và sự xoá nhoà các đường biên được tạo lập (sđd.).

Skybox chứa đựng thế giới game đồng thời gợi ra một sự mênh mông vô định như là tính thế giới (theo nghĩa phi tôn giáo) thông qua các topos (mô-típ không gian) về những đường chân trời đầy sức gợi, các rặng núi hay

*Hình 1. Nguyên lý skybox bao gồm cấu trúc level chủ động và thụ động.*

![](img/cap-09.jpg)

những đường chân trời đô thị.^5^ Gần đây nhất, một số thế giới game như Titanfall 2 (Respawn Entertainment 2016) hay Prey (Arkane Studios 2017)^6^, cùng nhiều game khác, đã dàn dựng một cách hiển lộ bản chất được kiến tạo của nguyên lý skybox. Ở đây, người chơi trải nghiệm không gian game như một không gian ảo ảnh và một tình huống mô phỏng lộ liễu nhằm suy tư về cái gì là thực, trên cả bình diện hư cấu lẫn bình diện ảo.^7^ Bằng cách ấy, những thế giới game này trở nên mang tính siêu quy chiếu khi khảo sát và làm nổi bật chính địa vị cũng như thuộc tính của mình ở cấp độ siêu hình thức, thông qua các topos khoa học viễn tưởng. Đặc biệt, màn chơi đơn Into The Abyss của Titanfall 2 dàn dựng một cơ sở ngầm vĩ cuồng mang tên World Foundry; tựa như một quái vật lai ghép giữa dây chuyền lắp ráp kiểu Ford và một cửa hàng IKEA với các khu vực theo chủ đề, cơ sở này lắp ráp những ngôi nhà tiền chế thành các khu đô thị cho các thuộc địa ngoài hành tinh. Sau khi vượt qua khối hình học chuyển động của dây chuyền lắp ráp, người chơi còn chiến đấu bên trong và xung quanh các căn phòng hay còn gọi là các vòm mô phỏng của IMC Dynamic Testing Facility (» Hình 2). Được xây dựng phục vụ mục đích huấn luyện, chúng bao bọc các mảng địa hình đô thị tiền chế và được cấu thành từ những tấm lục giác công nghệ cao dùng để chiếu lên một cảnh quan xanh mướt rộng lớn kèm bầu trời xanh phủ mây đầy sáo mòn. Những hình chiếu này không chỉ bị biến dạng rõ rệt do thể tích hình cầu hay hình lập phương của các không gian nhỏ hẹp, mà còn trông giống hệt hình nền máy tính của các hệ điều hành cũ, thiếu vắng chi tiết và chiều sâu màu sắc. Do đó, chúng tạo nên sự tương phản gay gắt với hệ thống hang động tối tăm và kiến trúc nhà máy bao quanh, qua đó quy chiếu trực tiếp đến những thuộc tính và khiếm khuyết của các skybox (đời cũ). Khi trải nghiệm các vòm này từ bên trong rồi đi xuyên vào chúng qua những hốc tường, người chơi thu nhận được nhiều góc nhìn khác nhau về đặc tính nội thất lẫn ngoại thất của các vòm mô phỏng—vốn cũng chính là hiện thân của không gian nội tại trong game. Tình huống giả lập hay mô phỏng còn được dàn dựng thông qua cảnh các vòm đang tải bầu trời nhiều mây và cảnh quan xanh lên các tấm màn hình, cùng những tấm bị vỡ treo lủng lẳng trên skybox trong game. Thêm vào đó, người chơi có thể bắt gặp những dòng chữ “illegal view” (góc nhìn trái phép) hiện lên trên các cảnh quan được chiếu khi nhìn vào các ngóc ngách của vòm mô phỏng hoặc khi bắn vào các tấm màn hình gây ra sự cố chớp nhoáng.

*Hình 2. Trưng bày các thuộc tính của skybox trong Titanfall 2.*

![](img/cap-10.jpg)

*Hình 3. Nguyên lý frustum culling trong Horizon Zero Dawn.*

![](img/cap-11.jpg)

Với tư cách một nền kiến trúc bao trùm tất cả, skybox vì thế đứng trong truyền thống của những ảo ảnh thị giác khác đã được xác lập qua nhiều thế kỷ trong hội hoạ, kiến trúc, sân khấu và điện ảnh (Günzel 2015, 66). Ở đây, có thể đặt vào cùng bối cảnh những bức tranh trompe-l'œil (hội hoạ đánh lừa thị giác) thời Baroque của Andrea Pozzo cũng như tranh phông nền (matte painting) trong sản xuất phim tương tự (analogue). Loại sau phụ thuộc vào những điểm đặt máy quay cố định được xác định trước nhằm gợi ra chiều sâu và bề rộng không gian.^8^ Bởi người chơi có thể điều hướng không gian game một cách ít nhiều tự do và qua đó tự mình lựa chọn nối tiếp nhiều góc nhìn khác nhau, skybox cho phép một dạng góc nhìn toàn vòng đảo ngược (inverse in-the-round) bên trong các ranh giới của nó.

Tiếp theo đây, nghiên cứu sẽ tập trung vào các game thế giới mở. Dưới hình thức những quần đảo được đại dương bao bọc, những thung lũng núi dốc đứng hay những cảnh quan đô thị xếp tầng, chúng phô bày những cấu trúc level liên kết lớn nhất và kéo theo đó là những skybox chứa đầy các điểm đáng chú ý (POI)^9^, các cụm địa điểm cũng như mạng lưới đường sá và lối đi.^10^ Rolf F. Nohr nhận định những không gian game như vậy—vốn có địa hình được thiết kế nhằm đạt tới độ mở tối đa và bố cục bao quát—là một dạng sùng bái không gian: “Raumfetischismus” (2013, 7, 18).^11^ Theo ông, cảnh quan khi ấy trở thành một mục đích tự thân, một động lực độc lập của việc kiến tạo thế giới (worldbuilding), thiết kế game và sự chơi (sđd.).

Nhằm thiết lập một sự dàn dựng nghe nhìn trôi chảy cho thế giới game bất chấp các giới hạn về kỹ thuật và phần cứng, nhiều thuật toán điều tiết sự xuất hiện và chất lượng của các vật thể trong game ở các khoảng cách khác nhau cũng như tầm nhìn trong thế giới mở. Vì vậy, do quy trình frustum culling (loại bỏ vật thể ngoài khung nhìn), thế giới game chỉ tồn tại thoáng chốc trong phạm vi trường nhìn của máy quay ảo (» Hình 3). Quy trình này tính toán những lưới đa giác, hiệu ứng, âm thanh và cơ chế nào sẽ được hiển thị và khởi chạy tại thời điểm đó. Trong các trò chơi máy tính thời kỳ đầu như Grand Theft Auto III (Rockstar North 2001), một cú xoay nhanh máy quay ảo buộc game engine phải tạo ra các vật thể đột ngột hiện lên (pop-up) và kéo theo sự chậm trễ trong việc tải bề mặt chất liệu cùng đa giác ở vùng lân cận. Trong các game có đường tầm nhìn dài, hiệu ứng sương mù (fogging) là một phương pháp dùng để che giấu những trục trặc về pop-up và tải dữ liệu như vậy. Ở các game thế giới mở ngày nay, sự hiển thị mượt mà đạt được nhờ quy trình mức độ chi tiết (LOD) “phụ thuộc vào góc nhìn” (Cudworth 2016, 127–42).^12^

Chẳng hạn, phương pháp truyền phát dữ liệu liên tục (data streaming) này điều phối bốn mô hình riêng biệt với dung lượng chi tiết khác nhau cùng đại diện cho đúng một toà nhà, tuỳ thuộc vào khoảng cách của người chơi tới nó. Khi nhìn từ xa, toà nhà có thể chỉ là một ảnh bitmap đơn giản, nhưng khi lại gần, một mô hình 3D ít đa giác (low-poly) sẽ thay thế ảnh bitmap ở một cự ly nhất định. Quá trình chuyển tiếp dần của LOD này lặp lại cho đến khi đạt tới mô hình phức tạp và giàu tính điêu khắc nhất của toà nhà lúc người chơi ở cự ly gần hoặc đứng ngay trước mặt, khi cần kích hoạt phần nội thất có thể đi xuyên qua hay các tương tác nói chung (xem Manovich 2002, 206). Hệ quả là, thế giới game chỉ tồn tại như một thực thể nhất quán ở tầng mã nguồn, và giả lập thành một thể liên tục không-thời gian trước mắt người chơi thông qua truyền phát dữ liệu liên tục và các giao diện AR.

Tương tự Hollein, Juhani Pallasmaa định nghĩa kiến trúc là một phương tiện điều tiết thế giới, thứ tổ chức và chi phối phạm vi hành động của nhân loại (2012, 68). Theo nghĩa đó của Pallasmaa, không gian nội tại của game là khả dụng tính (affordance) thuần tuý hay một sự dàn dựng của nhiều lời mời gọi hành động, ở chỗ nó vượt thoát khỏi bản thể luận hình học và đo đạc được để hướng tới tính nơi chốn (placeness).^13^ Đặc biệt, tính thế giới của game thế giới mở có thể được chia thành ba kiểu địa hình cơ bản, đồng thời làm nền tảng cho sự chuyển dụng mang tính đặc thù truyền thông đối với khái niệm thời-không (chronotope) của Mikhail Bakhtin (2014): cấu trúc thế giới mở nông thôn—như Far Cry 3 (Ubisoft Montreal 2012), Horizon Zero Dawn (Guerilla Games 2017) hay Red Dead Redemption 2 (Rockstar Studios 2018)—tập trung dàn dựng một vùng hoang dã kẻ sọc^14^ như một bức hoạ thiên nhiên được lãng mạn hoá, nguyên sơ và/hoặc hiểm trở với các quần xã (biome)^15^ đa dạng, còn số ít khu định cư hay công trình đơn lẻ chỉ đóng vai trò thứ yếu. Ở đây, trải nghiệm cảnh quan tự nhiên cũng như cảnh quan văn hoá cùng địa hình nhấp nhô của chúng chính là mục đích tự thân. Hơn nữa, giống như ý niệm của Hollein về một nền kiến trúc tương lai, hầu hết các game thế giới mở gom tụ những quần xã xa xôi về cùng một địa điểm (xem Bonner 2018). Cấu trúc thế giới mở đô thị—như trong Assassin’s Creed: Unity (Ubisoft Montreal 2014), Tom Clancy’s The Division (Massive Entertainment 2016) hay Marvel’s Spider-Man (Insomniac Games 2018)—dàn dựng một cảnh quan đô thị liền mạch có thể chú trọng vào chiều thẳng đứng và cơ chế parkour. Tương tự các quần xã của kiểu nông thôn, thế giới mở đô thị kết hợp nhiều phong cách kiến trúc khác nhau cho từng quận hay khu phố riêng biệt. Phần lớn thành phố được khắc hoạ là một sự chưng cất đặc thù theo phương tiện truyền thông hoặc một trích dẫn phóng khoáng từ một đô thị quốc tế có thực ngoài đời (xem Bonner 2015). Cấu trúc thế giới mở đô thị–nông thôn (rurban)^16^—như Grand Theft Auto V (Rockstar North 2013), The Witcher 3: Wild Hunt (CD Projekt Red 2015) hay Assassin’s Creed Origins (Ubisoft Montreal, Quebec 2017)—tạo thành hỗn hợp lai ghép giữa hai kiểu trên. Chúng có thể cân bằng giữa những cảnh quan đô thị rộng lớn, chi tiết trong game với vùng hoang dã nguyên sơ hoặc thiên nhiên đồng quê được điêu khắc phong phú. Vì thế, các thế giới game thuộc kiểu này dàn dựng rõ nét nhất ranh giới hoang dã theo nghĩa của cặp đối lập con người–tự nhiên/đô thị–nông thôn.

### Skybox thế giới mở—Từ ẩn dụ hang động đến sảnh hình thế giới

Markus Rautzenberg đã so sánh đầy thuyết phục sự cấu thành kiến trúc tính của thế giới game và skybox của chúng với cấu trúc hang động, thông qua việc viện dẫn ngụ ngôn hang động của Plato và cách diễn giải đảo ngược ngụ ngôn ấy của triết gia Hans Blumenberg (Rautzenberg 2015). Ông lập luận rằng, bất chấp những không gian game phi tuyến tính rộng lớn có thể đi lại tự do (như trong game thế giới mở), các thế giới game ngày nay vẫn không thể thoát khỏi hay lẩn tránh hang động—tức thiên cầu bao bọc bất khả xâm phạm của skybox (sđd., 250). Với Rautzenberg, skybox là biên giới cuối cùng của thế giới, ngăn cấm mọi sự khám phá vượt ra ngoài nó. Do đó, mọi thế giới game ba chiều đều diễn ra bên trong hang động, bất kể thế giới được khắc hoạ và hệ thống ký hiệu của nó là gì. Ông đặt lập luận của mình trên quan sát rằng hai yếu tố chơi cốt yếu nhất—khám phá và vẽ bản đồ—cũng là những thành tố không thể thiếu của khoa học nghiên cứu hang động, tức hang động học (speleology) (sđd., 251). Rautzenberg thấy quan điểm mình được củng cố qua ví dụ về các hệ thống CAVE (Cave Automated Virtual Environment) với phép chiếu ngược lên nhiều mặt của một căn phòng khép kín (sđd.). Được trang bị trọn bộ công nghệ theo dõi chuyển động (ghi hình chuyển động, kính thực tế ảo), chúng vận hành như những bức tranh toàn cảnh ba chiều trong nghiên cứu và thiết kế có sự hỗ trợ của máy tính. Khi so sánh với các bản quét 3D của những cấu trúc hang động rẽ nhánh phức tạp và dạng mê lộ (xem Zlot and Bosse 2014), ẩn dụ của Rautzenberg tỏ ra đặc biệt phù hợp với các cấu trúc level tuyến tính hoặc ít nhiều phân nhánh như trong Quake, Half-Life, Bioshock (2K Boston 2007) hay kiến trúc thô mộc phức tạp của Control (Remedy Entertainment 2019). Tuy nhiên, trong bối cảnh kiến trúc tính của game thế giới mở, ẩn dụ hang động chỉ đúng ở một tầng rất sơ đẳng của các đặc trưng đặc thù truyền thông và do vậy là chưa thoả đáng.

Để làm rõ tiềm năng của góc nhìn toàn vòng đảo ngược ở skybox thế giới mở, việc khảo sát bức bích hoạ trần nhà Apollo and the Continents của Giovanni Battista Tiepolo tại dinh thự Würzburg là rất hữu ích. Hoàn thành năm 1753, tác phẩm phủ kín một vòm trần không cột đỡ dài 30 mét và rộng 18 mét, và chỉ có thể được tri nhận trọn vẹn bằng cách nhiều lần thay đổi góc nhìn của chính mình, theo cả phương ngang lẫn phương đứng, trong không gian cầu thang lớn. Sự nối tiếp và kết hợp các góc nhìn trong lúc bước lên hoặc bước xuống thúc đẩy hành vi khám phá của người xem. Christoph Asendorf hiểu bức bích hoạ của Tiepolo như một bức tranh toàn cảnh toàn cầu (“gesamtirdisches”), một vòm trời ảo mang lại góc nhìn mắt chim đảo ngược (2017, 241). Để phục vụ cho ảo ảnh không gian, một skybox không nên để lộ kích thước thể tích thực sự và dạng hình học của nó. Các skybox trong những thế giới game 3D sơ khai từng phá vỡ ảo ảnh này bởi độ nghiêng lộ liễu ở phiên bản hình lập phương nơi hai mặt phẳng bầu trời giao nhau, hoặc bởi những đám mây bị uốn cong quá mức ở phiên bản hình cầu.

Điều này dẫn tới công trình Crystal Palace thuộc Triển lãm Thế giới năm 1851 do Joseph Paxton xây dựng tại Hyde Park, London. Cấu trúc của toà nhà đã mê hoặc những người chứng kiến bằng thiết kế trong suốt và phi vật chất hoá. Như một dạng nhà kính khổng lồ mang tham vọng vĩ cuồng, công trình dựa trên hệ thống mô-đun được quy định bởi tấm kính sản xuất hàng loạt lớn nhất có thể chế tạo vào thời điểm đó. Vì thế, cấu trúc này gợi nhớ đến hệ lưới Descartes—vốn cũng là xương sống của các thế giới game kỹ thuật số. Kích thước của bộ khung chịu lực thanh mảnh lên tới 563 mét chiều dài, 124 mét chiều rộng và 32 mét chiều cao. Nhà sử học kiến trúc Siegfried Giedion mô tả khu vực trải nghiệm phi tuyến tính này như một loại hình công trình chưa từng có tiền lệ trong thế kỷ XIX (2007, 179–83). Phần lớn các ấn tượng về công trình đều ca ngợi hiệu ứng ảo ảnh của nó. Nhân chứng Lothar Bucher đã viết về trải nghiệm không gian nội thất nơi đây như sau:

> Chúng ta nhìn thấy một mạng lưới đường nét tinh tế, vắng bóng mọi dấu hiệu cho phép hình dung ra khoảng cách giữa mắt người và kích thước thực sự. Những bức tường bên quá xa nhau để có thể thu trọn vào một ánh nhìn duy nhất, và thay vì chạm vào một bức tường đối diện, ánh mắt lang thang dọc theo một phối cảnh vô tận rồi tan biến vào làn sương mờ. Chúng ta không biết liệu công trình đang lơ lửng cách đầu mình một trăm hay một nghìn bộ, hay liệu trần nhà là một bề mặt phẳng hay được hợp thành từ nhiều mái nhỏ, bởi sự vắng mặt của những bóng đổ—thứ đáng lẽ sẽ giúp ta hiểu được các ấn tượng của dây thần kinh thị giác (tác giả dịch từ tiếng Đức, Bucher 1851, 10).^17^

Trải nghiệm này không chỉ phản chiếu những phương diện cốt yếu trong công năng của skybox mà còn phơi bày bản chất của game thế giới mở với tư cách một sự mô phỏng tính thế giới. Ánh nắng, bầu trời và cảnh quan xung quanh xuyên thấm qua cấu trúc bằng kính vào bên trong Crystal Palace, cùng nhau kiến tạo nên một thể liên tục không gian với những kích thước mơ hồ. Bằng cách ấy, nền kiến trúc này hoà trộn nội thất và ngoại thất qua ánh sáng ban ngày, gợi lên sự rộng mở và mênh mông. Dù không gian bên trong không thể được nắm bắt trọn vẹn từ một điểm nhìn duy nhất, môi trường ấy đồng thời vẫn bị bao bọc trong một không gian có thể đo đạc và kiểm soát được. Diện tích sàn của toà nhà lên tới 70.000 mét vuông và kết hợp nhiều quần xã khác nhau với cả những cây cổ thụ trưởng thành. Asendorf đặt Crystal Palace vào cùng mạch với tranh toàn cảnh, sở thú, bảo tàng và vườn bách thảo—những công trình có chức năng làm vỏ bọc để gom tụ toàn bộ Trái Đất. Ông chỉ rõ rằng những kiến trúc như vậy mô phỏng các lát cắt của thế giới (“Weltausschnitte”), bất chấp khoảng cách thực tế giữa chúng ngoài đời xa xôi đến đâu (Asendorf 2017, 437–38). Nhờ thế, các phần hay các vùng miền của Trái Đất được tổng hợp thành một tấm ghép nối tạo nên không gian trải nghiệm mạch lạc.

Trong bối cảnh này, Asendorf tiếp tục chủ đề hoá vai trò của Crystal Palace bằng cách đưa vào những nhận xét của triết gia Peter Sloterdijk về các hàm ý địa-chính trị của công trình nói trên. Cho công trình phê phán triết học của mình về toàn cầu hoá, Sloterdijk mượn thuật ngữ không gian thế giới nội tại (“Weltinnenraum”) từ bài thơ năm 1914 của Rainer Maria Rilke mang tựa Es winkt zu Fühlung fast aus allen Dingen (Sloterdijk 2005, 307–9; Rilke 1986, 878–79). Trong cách tiếp cận hiện tượng học về sự hợp nhất với cái phi nhân, Rilke sử dụng khái niệm không gian thế giới nội tại để biểu đạt mối tương liên giữa mọi thực thể và sự kiện trong vũ trụ, qua đó bác bỏ nhị nguyên luận lấy con người làm trung tâm giữa con người và tự nhiên (Fischer 2015, 205). Trên cơ sở đó, Sloterdijk đặt ra thuật ngữ sảnh hình thế giới (“weltförmige Halle”), lập luận rằng kích thước của Crystal Palace bao trùm và rộng lớn đến mức không còn nhu cầu nào phải bước ra khỏi nó nữa (2005, 307–9). Theo nghĩa này, Dominik Finkelde nhận định các kỳ triển lãm thế giới thế kỷ XIX bị chi phối bởi gu thẩm mỹ đẹp như tranh (picturesque chic) và phô trương việc dàn dựng các vùng đất xa xôi như những bản sao hay bản phục dựng dưới dạng các bối cảnh có thể bước đi bên trong. Với ông, triển lãm thế giới là một phương tiện chiếm hữu bằng cách tước bỏ hào quang khỏi những vùng đất xa xôi và mang chúng hoặc các hiện vật của chúng đến trước công chúng đại chúng (Finkelde 2007, 168; xem thêm Mitchell 1989). Crystal Palace do đó là kiến trúc của một vương quốc công nghiệp hoá lý tưởng, hiện thân cho tinh thần thương mại toàn cầu hoá và quyền lực đế quốc. Cũng giống như cách Sloterdijk tách thuật ngữ và chủ ý của Rilke về một trải nghiệm thế giới mang tính hiện tượng học để dùng nó cho việc phê phán toàn cầu hoá, ở đây, sảnh hình thế giới đến lượt nó sẽ được chuyển dụng để mô tả tính thế giới đặc thù truyền thông của các game thế giới mở cùng skybox của chúng. Nói cách khác, các cấu trúc thế giới mở là những kiến trúc kỹ thuật số có chức năng gom tụ và tổng hợp những phần hay quần xã xa xôi của thế giới, và vì thế vượt xa các cấu trúc level dễ quản lý của những thế giới game 3D tuyến tính với các skybox được tải riêng lẻ. Sau cùng, kiến trúc tính của game thế giới mở không phải là hang động, mà là những sảnh hình thế giới. Asendorf định nghĩa Crystal Palace như một nguyên mẫu kiến trúc của khái niệm không gian thế giới nội tại:

> Một không gian-thế giới nội tại được đặc trưng bởi những yếu tố sơ khởi bộ phận được tổng hợp lại. Sự xuất hiện của một không gian như vậy có điều kiện tiên quyết là một giai đoạn phát triển văn minh nhất định (cùng ý chí tương ứng), cho phép vận chuyển từng vật thể đơn lẻ hoặc toàn bộ những lát cắt thế giới có tính liên kết từ nơi xuất xứ của chúng đến bất kỳ địa điểm nào được chọn tuỳ ý, nhằm trưng bày cũng như tái tổ hợp chúng tại đó. Trong những trường hợp cực đoan, vẻ bề ngoài của một hệ thống hoàn chỉnh được gợi lên. Điều này đặc biệt đúng với các phương thức tái hiện giàu sự đắm chìm: khi bị cuốn vào một không gian dàn dựng công phu không có ranh giới hay ngoại giới có thể tri giác được, người xem có thể không còn phân biệt nổi giữa cái được dàn dựng và cái thực. [...] Crystal Palace [...] hiện lên như một vũ trụ nhân tạo [và] như kết quả của sự đảo ngược không gian, nó mang lại khả năng tiêu thụ hoặc hiện thực hoá những vật thể vốn dĩ xa xôi ngay tại chính nơi chốn của mình (tác giả dịch từ tiếng Đức, Asendorf 2017, 437).^18^

Điều này cũng đúng với các thể liên tục không gian mạch lạc và có thể tự do định hướng trong game thế giới mở: các nhà phát triển game tổng hợp những khía cạnh hoặc bộ phận của Trái Đất thành các tài sản rời rạc trong cơ sở dữ liệu của trò chơi điện tử, rồi tái tổ hợp những vật thể đơn lẻ hoặc toàn bộ các quần xã (biome), cảnh quan đô thị hay kiến tạo địa chất mang tính biểu tượng thành một cấu trúc level chủ động có thể chơi và băng qua dưới dạng một địa hình phi tuyến tính đầy ắp các điểm thu hút (POI) cùng các khả dụng tính (affordance) mang tính trò chơi. Theo nghĩa của Gilles Deleuze và Félix Guattari, việc quản trị tính thế giới này trong thiết kế game có thể được định nghĩa là một sự phân đoạn cứng hoá của thế giới game (1992, 286), mà về sau sẽ được phân loại là không gian phân rãnh. Thông thường, và đặc biệt là trong các game thế giới mở bối cảnh nông thôn, sự phân đoạn cứng hoá này được ngụy trang thành sự phân đoạn trơn tru của các xã hội nguyên thuỷ hay cảnh quan tự nhiên (sđd.), điều mà tôi đã định nghĩa là vùng hoang dã phân rãnh (Bonner 2018).

Chẳng hạn, thế giới game của Horizon Zero Dawn là một thung lũng núi phân nhánh rộng lớn với những cao nguyên nằm giữa các bang liên bang Wyoming, Colorado và Utah của Hoa Kỳ. Bằng cách cải biên các đặc trưng của những vùng sinh thái và vườn quốc gia nổi tiếng như Yellowstone hay Bryce Canyon, địa hình này được nạp đầy giá trị biểu tượng. Game thế giới mở là một kiến trúc mang hiệu ứng đảo ngược nói trên khi nó quy tụ những nơi chốn xa xôi về ngay chính địa điểm của nhân vật người chơi. Địa điểm sau này cần được hiểu theo hai nghĩa: thứ nhất, là điểm hành động được dàn dựng bằng nghe nhìn của nhân vật đại diện trong thung lũng núi khép kín có thể đi lại được, và thứ hai, là không gian vật lý có thực của người chơi.^19^ Một đặc trưng mang tính đặc thù truyền thông khác có thể được làm sáng tỏ qua game đua xe thế giới mở Forza Horizon 3 (Playground Games 2016). Trong skybox (hộp trời) của game, một khu vực nhỏ thuộc đông nam nước Úc — bao phủ một phần bang New South Wales ngoài thực tế — được dàn dựng trọn vẹn với các quần xã chuyển đổi đột ngột cùng một mạng lưới đường phố và lối đi phức tạp. Các thành tố của nó là những vùng đất và địa hình lấy từ các khu vực xa xôi của nước Úc như quần xã sa mạc ở Northern Territory gần Uluru, hay những vách đá vôi mang tính biểu tượng cùng các khối đá đơn nguyên gồ ghề được biết đến với tên gọi 12 Apostles ở Port Campbell National Park thuộc bang Victoria. Trong game, địa danh sau lại nằm ở bờ biển phía đông ngay phía trên bán đảo của Cape Byron State Conservation Area thay vì bờ biển phía nam. Quần xã rừng mưa nhiệt đới của Daintree National Park được dời từ mũi phía bắc bang Queensland xuống các cao nguyên nội địa phía nam. Gần giống như các phân khu trong công viên chủ đề hay vườn cảnh quan, việc tái tổ hợp thành một tô-pô mới này có chức năng mang lại nhiều sự đa dạng hơn và từ đó tạo ra nhiều "niềm vui" hay tính giải trí hơn cho cả hoạt động tự do đi lại lẫn các chặng đua có mục tiêu.

Các nhận xét của Finkelde về những cuộc triển lãm thế giới có thể được đặt vào bối cảnh ở đây một lần nữa. Ông nhấn mạnh rằng những vật thể tự nhiên và nhân tạo nằm rải rác khắp toàn cầu được hoà trộn vào những hình thái mới và do đó bị kiểm soát. Trung tâm, với tư cách nơi tái tổ hợp và quy tụ, trở thành nơi tổng quan ("Zentrum als Ort der Zusammenschau", Finkelde 2007, 170; xem thêm Mitchell 1989). Những nơi chốn xa xôi trở nên có thể ghé thăm và sử dụng một cách thường trực (sđd.). Theo đó, Crystal Palace cũng như skybox của thế giới mở cùng địa hình bên trong nó đều hoàn thiện ảo giác về tính thế giới. Một bên là sảnh hình thế giới (world-shaped hall) dạng tương tự của đế quốc Anh và chủ nghĩa đế quốc của nó, bên kia là sảnh hình thế giới của truyền thông số và nền giải trí hậu hiện đại. Dẫn chiếu Walter Benjamin, Finkelde lập luận rằng cái xa xôi, cái kỳ lạ và cái chưa biết của các triển lãm thế giới (ví dụ Crystal Palace), cũng như những hiểm nguy và cuộc phiêu lưu được dàn dựng của chúng, đã bị thuần hoá bởi không gian nội thất của người thị dân (sđd., 177). Ngày nay, những không gian nội thất này cũng bao gồm việc chơi các game thế giới mở và xem trực tuyến vô số phim tài liệu về động vật hoang dã và thiên nhiên. Hơn nữa, người chơi còn có lợi thế được thưởng ngoạn cảnh quan mà không tốn chút công sức hay đối mặt với hiểm nguy thực sự nào. Theo Jost, khía cạnh này vốn đã được Gérard de Lairesse nêu bật từ năm 1707 khi bàn về những căn phòng có chủ đề và được vẽ phủ kín trong các căn hộ (Jost 2015, 54). Một căn phòng như vậy mang đến những "chuyến du hành tại ghế bành" hay, như Benjamin viết, là một lô ghế trong "nhà hát thế giới" (1983, 52). Theo Benjamin, người thị dân muốn được giải trí trong những ảo tưởng của chính mình. Huyễn ảnh của không gian nội thất biểu thị một vũ trụ đối với cư dân sống trong đó (sđd.). Trong trường hợp của người chơi, trải nghiệm nghe nhìn của sảnh hình thế giới tạo ra một nhà hát thế giới mang tính trò chơi, đặc thù cho phương tiện truyền thông. Môi trường toàn cầu lập tức được bao bọc và dẫn dòng thông qua viễn thông. Tất cả các khía cạnh trên đều không thể thiếu đối với nghiên cứu tiếp theo về thời-không thế giới mở, khái niệm của Bakhtin, và những hàm ý ý thức hệ của các nhà phát triển game.

### Thời-không thế giới mở — Về lý thuyết của Bakhtin và các thế giới game phi tuyến tính

Với khái niệm thời-không (chronotope), Mikhail Bakhtin đã thiết lập một cấu trúc quy phạm không-thời gian nhằm phân tích trải nghiệm về thế giới trong các tác phẩm văn học và đặc trưng thể loại của chúng (2014). Năm 1975, ông định nghĩa thời-không là mối tương quan của các quan hệ không gian–thời gian trong những thể loại cụ thể như tiểu thuyết Hy Lạp hay tiểu thuyết hiệp sĩ, và nhấn mạnh rằng thời gian trở nên đặc quánh lồng ghép còn không gian gia tăng cường độ (sđd., 7). Không gian được lấp đầy bằng lô-gíc và quan hệ nhân quả theo dòng thời gian. Vì lý thuyết của Bakhtin bắt nguồn từ nghiên cứu văn học, ông tập trung vào các chiều kích không-thời gian của một thế giới được trần thuật, cách dàn dựng và các biến cố của nó. Động cơ ban đầu của ông là ý tưởng rằng các tác phẩm văn học cần tiếp thu những khía cạnh của không gian thực và thời gian thực để dàn dựng nên một thế giới (sđd.). Điều này cũng đúng với bất kỳ tác phẩm hư cấu nào khác như phim ảnh, hội hoạ hay trò chơi điện tử. Chẳng hạn, Espen Aarseth nhấn mạnh rằng

> game và câu chuyện dường như chia sẻ một số yếu tố, cụ thể là một thế giới, các tác nhân, vật thể và biến cố của nó. […] [Thế giới game] khác với cái gọi là thế giới hư cấu ở chỗ chúng […] có một độ trải rộng cụ thể, đo đếm được mà một tác nhân độc lập có thể trực tiếp khám phá. Thế giới hư cấu phụ thuộc vào trí tưởng tượng, trong khi thế giới game có sự tồn tại khách quan, ngay cả khi chúng chỉ tồn tại thông qua bộ máy tính toán (Aarseth 2012, 2–3).

Nhà sử học nghệ thuật Wolfgang Kemp đã vận dụng khái niệm thời-không để phân tích cấu trúc của các bức hoạ từ thời kỳ đầu Phục Hưng trở đi (1996). Ông đặt ra các hình thái đặc thù theo phương tiện như thời-không cung điện hay thời-không đóng đinh và nhấn mạnh sự phân biệt giữa không gian hành động như quỹ đạo với không gian tri giác như tính hướng tầm nhìn (sđd., 99). Ông minh hoạ điều này bằng bức St. John Altarpiece (1455) tinh xảo của Rogier van der Weyden, vốn được cấu trúc thành nhiều phân đoạn không gian và nội thất lồng vào nhau. Quỹ đạo và tính hướng tầm nhìn dường như đan quyện trong các game cuộn thị sai (parallax scrolling) như Inside (Playdead 2016) hay Planet Alpha (Planet Alpha ApS 2018), những trò chơi gợi mở câu chuyện và thế giới của chúng thông qua khung cảnh nền và các chi tiết phụ trợ tự sự (*ancillae narrationis*), trong khi "cốt truyện" chỉ diễn ra trong một không gian hai chiều như một trục định hướng. Để mô tả các biến cố vượt ra ngoài phần kiến trúc đóng khung, cảnh quan và những con đường trở thành tiêu điểm. Kemp nói đến việc nén viễn vọng thời gian và không gian bằng cách sử dụng chênh lệch độ cao, các tầm nhìn (prospect) và điều chỉnh tỷ lệ của các vật thể ở xa (1996, 162–64). Tính hướng tầm nhìn và sự nén viễn vọng đạt đến đỉnh điểm ở đường chân trời với tư cách những nét cốt lõi của trải nghiệm cảnh quan. Có thể thấy điều này trong sự chuyển bậc mẫu mực của tầm nhìn từ Golgotha tới Jerusalem trong bức Predella San Zeno Altarpiece Verona, Crucifixion (1457–1459) của Andrea Mantegna. Theo lý thuyết tầm nhìn–nơi trú ẩn (prospect–refuge) của Jay Appleton, một địa hình như vậy được định nghĩa là cảnh quan trội về tầm nhìn (1975, 74, 146), vốn cũng là một đặc trưng then chốt trong game thế giới mở. Ông định nghĩa đường chân trời là một điểm nhìn bao quát thứ cấp, khơi gợi những suy đoán và sự tò mò về cảnh quan phía bên kia nó (sđd., 90). Theo Jeff Malpas, người ta tiếp cận một môi trường và các điểm thu hút của nó thông qua đường chân trời. Vì vậy, đường chân trời không chỉ là một đường thẳng ở tít đằng xa mà là một ranh giới uyển chuyển, chủ động:

> Cảm giác "ở bên trong" thuộc về cảnh quan bắt nguồn từ cách hiểu cảnh quan như một phương thức của nơi chốn, […] như cái sở hữu một tính nội tại thiết yếu. […] Cảnh quan mở ra trong phạm vi đường chân trời của nó, được định hướng trong tương quan với việc đi vào và rời khỏi nó, đồng thời được định hình bởi và thông qua những hành trình khả dĩ bên trong nó. […] Chỉ trong một đường chân trời mới có thể thực hiện một hành trình; chỉ trong các ranh giới mới có thể tồn tại khoảng giữa; chỉ trong các ranh giới mới có thể tồn tại vô hạn, mới có thể mở ra cái không giới hạn (nhấn mạnh trong nguyên bản, Malpas 2018, 3–6).

Ở một nghiên cứu khác, tôi đã định nghĩa quá trình di chuyển liên tục từ đường chân trời này sang đường chân trời khác, từ đồi lên đỉnh núi tới sườn thung lũng, từ những gờ đá đến các tháp canh này là điều nhịp bằng tầm nhìn, và mô tả nó là yếu tố thiết yếu để tạo nhịp cho những chưng cất mang tính công thức về thực tại trong các game thế giới mở mạch lạc (xem Bonner 2018).

Lấy một ví dụ: trong Horizon Zero Dawn, trái ngược với The Witcher 3: Wild Hunt hay loạt game Assassin’s Creed, hầu hết các tháp canh không thể trèo lên được nhưng vẫn đóng vai trò như những điểm thu hút định hướng theo nghĩa điểm nhìn bao quát thứ cấp của Appleton. Ngoài ra, các tháp này chủ yếu được đặt trên những gờ đá, vách đá hoặc sống núi như những sự nhân đôi tầm nhìn (1975, 121–23). Nhờ những đường ngắm được "đúc khuôn" vào cấu trúc hình học của level, nhân vật người chơi có thể "tình cờ" nhìn thấy một ngọn tháp xa xôi qua một khoảng trống trên vách đá của một con đèo phủ tuyết không mấy dễ thấy, trong lúc khám phá gần khu định cư Hunter’s Gathering tại thung lũng núi Valleymeet — nơi kết hợp giữa quần xã rừng phương bắc và quần xã núi cao (» Hình 4). Tiểu vùng này

*Hình 4. Điều nhịp bằng tầm nhìn trong Horizon Zero Dawn như một cách phi tuyến tính, không bắt buộc để dẫn dắt người chơi đến những vùng đất mới của thế giới game.*

![](img/cap-12.jpg)

đóng vai trò như một trong số nhiều lối chuyển tiếp khả dĩ giữa các phân khu lớn hơn của thế giới game. Nora Sacred Lands đánh dấu các vùng khởi đầu ở một phần ba phía đông của thế giới mở, trong khi các quần xã sa mạc và rừng mưa nhiệt đới của Carja Sundom nằm ở hai phần ba phía tây. Khu vực sau chủ yếu được dạo quanh ở các giai đoạn muộn hơn trong lượt chơi. Tại thời điểm này, người chơi có thể đi theo nhiệm vụ (quest) kế tiếp, ghé qua nhiều điểm thu hút khác nhau ở Valleymeet, hoặc lần theo mốc cảnh quan vừa lọt vào tầm mắt — công trình cũng phô bày ngôn ngữ kiến trúc còn xa lạ của nền văn hoá Carja. Băng qua con đèo phủ tuyết và tiến gần đến điểm nhìn bao quát thứ cấp hiện thân nơi ngọn tháp sẽ dẫn nhân vật người chơi tới những toàn cảnh không ngừng biến đổi của Carja Sundom, với quần xã sa mạc mênh mông làm bối cảnh cho các nhiệm vụ về sau. Khi chạm tới tháp canh và gờ đá bao quanh biên giới phía đông của quần xã sa mạc, thế giới game còn mở ra nhiều tầm nhìn khác nhau trong những đường chân trời đang chuyển dịch, từ các sống núi cao sang những vách đá khô cằn dựng đứng và các khối đá đơn nguyên. Lối điều nhịp bằng tầm nhìn cụ thể và mang tính tuỳ chọn này giới thiệu nhân vật người chơi với những kiến tạo địa chất đầy biểu cảm vốn nổi tiếng từ các vườn quốc gia tại bang Utah ngoài thực tế, và qua đó dẫn vào vương quốc của Sun Carja. Bằng cách nối chuỗi các điểm nhìn bao quát, mốc cảnh quan và đường ngắm cụ thể trong thế giới game xuyên qua các quần xã và địa hình biến đổi, "tính nội tại" của cảnh quan trở thành một mục đích tự thân. Điểm ở xa trở thành vùng lân cận và nhờ thế, điều nhịp bằng tầm nhìn làm nổi bật rõ rệt hơn những đặc tính của thế giới mở với tư cách một sảnh hình thế giới. Như sẽ được thảo luận sau đây, nó cũng vận hành như một công cụ thiết kế trung gian giữa phương thức chiếm lĩnh không gian game kiểu trơn và kiểu phân rãnh.

### Tô-pô của thời-không thế giới mở — Trải nghiệm cảnh quan

### và tự do đi lại như thời gian bất tận

Với những phát hiện vừa nêu, tôi đã đi vào ngay giữa khía cạnh đầu tiên trong hai khía cạnh mà tôi sẽ dùng để định nghĩa thời-không thế giới mở. Trong các game thế giới mở, trải nghiệm về một cảnh quan bao la trở thành một mục đích tự thân — điều vốn đã được làm rõ ở trên là sự sùng bái không gian (Nohr 2013, 7–8, 18). Điều này đưa chúng ta đến một điểm then chốt: Bakhtin nhấn mạnh rằng thời gian là tác nhân quyết định của thời-không văn học. Theo cách đó, không gian gia tăng cường độ và được cuốn vào câu chuyện. Các đặc trưng của thời gian được hé lộ trong không gian, nhờ vậy không gian được lấp đầy bằng tính nhân quả và trở nên có chiều sâu kích thước (2014, 7–8). Gabriel Zoran chỉ ra rằng thời-không văn học được cấu thành bởi những "hướng xác định", những trục cố định như các chặng đường, những điểm xuất phát cố định và những chuỗi tiếp nối địa điểm cố định (1984, 318–19). Điều này không đúng với các không gian game có thể tự do khám phá cùng mạng lưới nơi chốn của chúng, như trong các cấu trúc thế giới mở nông thôn, đô thị và nông-đô thị (rurban) đã phác thảo ở trên. Trên thực tế, tôi cho rằng trong bối cảnh khoảng không gian mạch lạc (phần lớn) phi tuyến tính của game thế giới mở, chính không gian mới là tác nhân quyết định nhất. Một mặt, tôi đặt luận điểm này trên khái niệm vùng của Tim Ingold, mà ông định nghĩa là những nơi chốn tồn tại "như các nút trong một ma trận chuyển động" (2011, 219). Điều này đan quyện chặt chẽ với lý thuyết của Malpas về tính nội tại của cảnh quan cũng như khái niệm điều nhịp bằng tầm nhìn của tôi. Ingold nói về "tìm đường" (wayfinding) như thực hành không gian tương ứng làm mở ra "một trường quan hệ được thiết lập thông qua sự đắm chìm của chủ thể hành động–tri giác trong một bối cảnh môi trường nhất định" (sđd., 220). Ông kết luận rằng "tri thức mang tính vùng miền: nó được bồi đắp bằng cách di chuyển dọc theo những con đường dẫn vòng quanh, hướng tới hoặc rời xa các nơi chốn, từ hoặc đến những nơi chốn khác. Được hình dung như tổng thể của […] những chuyển động từ nơi này sang nơi khác" (sđd., 229). Điều này khớp với khái niệm không gian trơn (smooth space) của Deleuze và Guattari với tư cách không gian tô-pô của các xung cảm, véc-tơ và sự chiếm lĩnh (1992, 496, 663). Cả hai tác giả đều hiểu sự chiếm lĩnh không gian một cách trơn tru là một quá trình tri giác cận cảnh và coi không gian trơn là không gian xúc giác (sđd., 682). Theo đó, các phương thức chơi như tự do đi lại và khám phá sẽ sản sinh ra một không gian trơn ngay bên trong sự phân đoạn cứng hoá của không gian phân rãnh — vốn là không gian địa hình của tầm nhìn tầm xa, các phép đo đạc và những chặng đường cố định (sđd., 496, 523, 524, 663, 664, 666, 682). Dù không gian phân rãnh được đặc trưng là không gian quang học, cả không gian trơn lẫn không gian phân rãnh đều được tri giác theo các phương thức xúc giác cũng như thông qua cái nhìn chăm chú với tư cách thực hành (thị giác) chi phối (sđd., 682). Do đó, điều nhịp bằng tầm nhìn của game thế giới mở, với tư cách nguyên lý thiết kế chi phối, phải được hiểu là cầu nối trung gian giữa phương thức chiếm lĩnh không gian trơn và phân rãnh.

Mặt khác, tôi dẫn chiếu Gordon Calleja, người gián tiếp xác nhận giả định của tôi khi nhấn mạnh tầm quan trọng của chức năng hàng đầu ở một thế giới game là dàn dựng cảm giác "cư ngụ trong một nơi chốn" thay vì chỉ đem lại sự tri giác về một bản tái hiện nơi chốn đó (2011, 43):

> Có một sự khác biệt quan trọng cần nhận thức rõ giữa các cảnh quan mô phỏng mang tính ergodic và sự tái hiện phi ergodic về cảnh quan. Dù người ta có thể tưởng tượng việc đi dạo quanh không gian được tái hiện trong một tác phẩm văn học, sự băng qua đó chỉ giới hạn ở hình ảnh tâm trí. Để di chuyển từ điểm này sang điểm khác trong một thế giới game, người chơi phải thực sự định hướng con đường của mình theo nghĩa đen, chứ không đơn thuần tưởng tượng ra nó (sđd., 74).

Những khu vực rộng mở cho phép nhiều cách tiếp cận và phương thức chơi khác nhau đối với các nhiệm vụ. Điểm mấu chốt nằm ở những phương thức khác nhau trong việc tri giác không gian, hiện hữu trong không gian hay chính là không gian theo nghĩa của Deleuze và Guattari (1992, 657–94; xem Bonner 2015, 2018). Nói như vậy, cần phải thiết lập nền tảng cho thời-không thế giới mở như một trải nghiệm thế giới theo nghĩa của sảnh hình thế giới. Trong phần tiếp theo, trọng tâm sẽ đặt vào hai khía cạnh cốt lõi của thời-không thế giới mở: (1) tô-pô (không gian trơn) theo nghĩa trải nghiệm cảnh quan, tự do đi lại, điều nhịp bằng tầm nhìn và thời gian bất tận, và (2) địa hình (không gian phân rãnh) hiện thân qua các cấu trúc nhiệm vụ, hệ thống phân cấp biểu tượng, vòng lặp gameplay và thời gian theo hồi đoạn như sự phân đoạn cứng hoá được quản trị.^20^ Liên quan đến hai phạm trù này, tôi kết hợp các đặc trưng của thời-không cũng như không gian trơn và không gian phân rãnh với các đặc trưng của texte fleuve^21^ nhằm đạt được một mô hình thích đáng cho việc phân tích game thế giới mở. Theo hiểu biết của tôi, cho đến nay mới chỉ có một công trình nghiên cứu phân tích chuyên sâu về chính trị học của thời gian trong game thế giới mở và mối quan hệ nghịch lý giữa các nhiệm vụ rời rạc, ảo giác về quyền chủ động (agency) chịu áp lực thời gian của chúng, với hoạt động tự do đi lại và khám phá tưởng chừng vô tận: trong luận án tiến sĩ của mình, Sophie Marie Bargues Rollins phân tích các game thế giới mở bằng cách đặt texte fleuve và bộ tiểu thuyết bảy tập À la recherche du temps perdu (1913–1927) của Marcel Proust vào cùng bối cảnh:

> Có hai khía cạnh chính của thời gian trường diễn: thứ nhất, thời gian bất tận hay tính bất tận, tính thời gian không có hồi kết mà khía cạnh thứ hai dựa vào và vận hành bên trong nó. Khía cạnh thứ hai này là thời gian theo hồi đoạn hay tính hồi đoạn — thứ thời gian tự sự có giới hạn của những khởi đầu và kết thúc, của câu chuyện, của hành động, của nhiệm vụ. […] Thời gian theo hồi đoạn trong texte fleuve tồn tại đan quyện với thứ thời gian "nền" bất tận của tính bất tận. Thời gian theo hồi đoạn trồi lên từ thời gian bất tận, được người kể chuyện và người đọc rút ra từ thời gian bất tận trong quá trình tri giác và tổ chức tính bất tận của người đọc (nhấn mạnh trong nguyên bản, Bargues Rollins 2015, 46, 48).

Ngay từ năm 2005, Aarseth đã bình luận về các phương thức chơi khác nhau và chính trị học của thời gian:

> Cuối cùng, chúng ta có những trò chơi với các cảnh quan hoàn toàn mở; ở đó thách thức của việc định hướng chủ yếu là vấn đề di chuyển an toàn chứ không phải giải mê lộ. Một ví dụ gần đây là Morrowind (2002), nơi trò chơi bao gồm một thế giới/level khổng lồ, liên tục (cùng một số "hầm ngục" dưới lòng đất) và nhân vật đại diện có thể di chuyển theo bất kỳ hướng nào, miễn là có thể khuất phục các quái vật trên đường đi. Trong Morrowind, rốt cuộc chúng ta có thể phát hiện ra các yếu tố cốt truyện dưới dạng một "nhiệm vụ trung tâm" mà người ta được tự do theo đuổi, nhưng với cảnh quan mở như vậy, người chơi có thể chơi suốt một thời gian rất dài và làm bất cứ điều gì mình muốn (nhấn mạnh trong nguyên bản, Aarseth 2005, 505).

Dù tô-pô của các thế giới mở có phi tuyến tính đến đâu và các đơn vị thời gian đan xen có đa dạng đến thế nào, chúng vẫn tạo nên một chuỗi gameplay tuyến tính nhờ sự dao động của người chơi giữa việc tự do đi lại và hoàn thành một chuỗi nhiệm vụ. Chính sự mơ hồ và việc lựa chọn đã đánh dấu nét riêng biệt của game máy tính cũng như quá trình kiến tạo nơi chốn. Bakhtin lập luận rằng một số đề tài hay thể loại văn học nhất định, chẳng hạn như tiểu thuyết Hy Lạp, tuy thực sự cần đến những không gian rộng lớn và nhiều địa điểm để dàn dựng sự khám phá, trốn chạy, truy đuổi và đối đầu, nhưng lại vận hành trên những phông nền có thể hoán đổi cho nhau. Khi đó, cuộc phiêu lưu có thể được dịch chuyển địa điểm—chuyện xảy ra ở Ai Cập cũng có thể xảy ra ở Byzantium—bởi tinh thần nơi chốn (genius loci) không đóng vai trò gì đối với các sự kiện (2014, 23–27). Xét đến các phiên bản phát hành thường niên như loạt game Far Cry và Assassin’s Creed, lập luận này không áp dụng cho các game thế giới mở, nơi tinh thần nơi chốn vận hành theo chiều ngược lại: kiến tạo nơi chốn, tức tính nội thất của cảnh quan theo nghĩa sảnh hình thế giới (world-shaped hall), dường như quan trọng đối với các thế giới game kỹ thuật số hơn là đối với các thế giới văn học. Điều này cũng được Aarseth khẳng định: lấy Far Cry (Crytek 2004) và Faible (Lionhead Studios 2004) làm ví dụ, ông tự hỏi liệu một cảnh quan thú vị tràn ngập nhiệm vụ có đủ cho một game máy tính hay không, ngay cả khi nó tích hợp những nhân vật một chiều và lối chơi rập khuôn, thừa thãi (2005, 505).

Thêm vào đó, trong luận án tiến sĩ của mình, Dan Pinchbeck từ TheChineseRoom bàn về tầm quan trọng của môi trường trong các thế giới game và quy mô của nó nhằm dàn dựng một sự nhất quán sinh thái chân thực. Theo ông, các game thế giới mở có thể được phân loại là sự pha trộn giữa quy mô “quốc gia” và “toàn cầu”, sử dụng một trường không gian liên tục rộng lớn, di chuyển nhanh, di chuyển bằng phương tiện cũng như các cấu trúc chuyển tiếp chân thực giữa những quần xã (biome) hay vùng chủ đề khác nhau (2009, 117–20). Ông coi môi trường là một “tập hợp các vật thể trong bối cảnh vận hành như một thực thể khái niệm đơn nhất, chứa đựng một số lượng đáng kể các khả dụng tính (affordance) của gameplay hoặc có một khoảng thời lượng cấu thành một phần quan trọng của tổng thể gameplay” (sđd., 96tt.). Nhiều môi trường như vậy lại hợp thành một “tổ hợp môi trường” có thể “tiếp cận được trong một khu vực phi tuyến tính”, nơi nhiều tổ hợp môi trường tiếp giáp lẫn nhau (sđd., 97). Về cơ bản, ông đang mô tả cấu tạo của sảnh hình thế giới—điều thể hiện rõ rệt nhất trong ý tưởng kiểu công viên giải trí nhằm dàn dựng các không gian chủ đề hay quần xã tương phản hoặc riêng biệt ngay sát cạnh nhau, như hòn đảo trong The Witness (Jonathan Blow/Thekla 2016) hay trong Fortnite Chapter 2 (Epic Games/People Can Fly 2019). Tuy nhiên, các quần xã hay tổ hợp môi trường đa dạng cũng có thể được sử dụng nhằm ngụy trang cho những nhiệm vụ lặp đi lặp lại.

Cũng có những ví dụ về các tổ hợp môi trường gắn kết hơn nhiều. Trong thung lũng núi hư cấu mang tên Hope County thuộc bang Montana của Hoa Kỳ trong Far Cry 5 (Ubisoft Montreal/Toronto 2018), người chơi lang thang qua sự pha trộn giữa quần xã núi cao ôn đới, quần xã rừng phương bắc (Woodward 2009, 6, 8) và các cảnh quan văn hoá gợi nhớ vùng Rocky Mountains vốn có thể trải nghiệm ngoài đời thực ở Montana, Wyoming hay Colorado. Cấu trúc thế giới mở nông thôn này bao gồm ba tổ hợp môi trường, chủ yếu phân biệt với nhau qua cách sử dụng chiều thẳng đứng cũng như hệ động thực vật: Holland River phần lớn là đồng bằng với nền nông nghiệp công nghiệp hoá cùng những môi trường trang trại và cánh đồng lặp lại; Whitetail Mountains dàn dựng một vùng hoang dã có rào chắn như một công viên quốc gia với đầy đủ các căn nhà gỗ và những đỉnh núi dốc biệt lập; còn Henbane River giống như sự kết hợp giữa hai vùng trước đó. Người chơi có thể chiếm lĩnh các khu vực theo chiều kim đồng hồ bằng cách hoàn thành nhiệm vụ, hoặc tự do di chuyển khắp thế giới và tình cờ bắt gặp các mục tiêu cùng sự kiện.

Chỉ rất ít game thế giới mở đủ can đảm đặt người chơi đối diện với vùng hoang dã như một không gian mênh mông trống trải không có nhiệm vụ, NPC thù địch hay các khả dụng tính khác. Metal Gear Solid 5: The Phantom Pain (2015), No Man’s Sky (2016–) và The Legend of Zelda: Breath of the Wild (2017) phần nào dàn dựng ý niệm về những dãy núi hẻo lánh, đài nguyên nhấp nhô, đồng cỏ và sa mạc khô cằn.^22^ Tại thời điểm viết bài này, Red Dead Redemption 2 đại diện cho đỉnh cao của các game thế giới mở dòng chính tập trung vào những cảnh quan tinh xảo, qua đó dàn dựng địa hình dường như tựa một không gian trơn vô hướng (Deleuze và Guatarri 1992, 663), hầu như không có nhiệm vụ, hộp chiến lợi phẩm (loot box) và những thứ tương tự.^23^ Ở đó có những đỉnh núi biệt lập như Mount Shaun cùng thung lũng nên thơ kế cận của Little Creek River ở phía bắc vùng West Elizabeth; những đồng cỏ nhấp nhô của The Heartland ở vùng New Hanover hay phần phía đông của Ambarino, đặc biệt là các khối đá đầy gợi cảm ở Grizzlies East. Bốn khu vực phía tây của vùng New Austin là phiên bản được làm lại từ quần xã sa mạc đa dạng của phần game trước. Vùng này chiếm tới một phần ba thế giới game của Red Dead Redemption 2 và ngoại trừ hai khu định cư, động vật hoang dã, một trại cướp hẻo lánh hay vài cuộc chạm trán ngẫu nhiên, nơi đây hoàn toàn vắng bóng nhiệm vụ. Chỉ có xương rồng, cây Joshua (gần Gaptooth Ridge), những đồi cát cùng các kiến tạo sa thạch đa dạng mang nhiều sắc độ vàng, nâu đất, đỏ và nâu tạo nên địa hình gồ ghề. Vùng Miền Tây Hoang Dã này là một sảnh hình thế giới ở dạng thuần khiết nhất, hầu như tách khỏi các chế độ chơi đậm tính ludic và hướng tới mục tiêu. Một ví dụ gần đây khác về trải nghiệm quần xã sa mạc (Woodward 2009, 17–19) cùng các dạng địa chất khác nhau của nó là thế giới Ai Cập cổ đại trong Assassin’s Creed Origins (» Hình 5). Một số tổ hợp môi trường chẳng có gì ngoài cát và đá, vách dựng và những dãy núi tầng tầng lớp lớp cùng các cơn bão cát bất chợt làm giảm tầm nhìn. Khi băng qua một vùng như vậy, nhân vật đại diện Bayek nhìn thấy ảo giác về một bụi cây biết nói hay người con trai quá cố của mình. Đặc biệt ở phía nam của bản đồ thế giới, nhiều quần xã sa mạc nối tiếp nhau và chỉ rất ít nơi có hang thú săn mồi hay trại cướp đóng vai trò địa điểm nhiệm vụ tuỳ chọn thông thường. Phản chiếu cái chết của người con trai và nỗi cô độc trên con đường báo thù của Bayek, khi anh và vợ ngày càng xa cách sau mỗi nhiệm vụ chính hoàn thành, quần xã sa mạc trở thành một ẩn dụ hoàn hảo gợi nên nhịp độ chậm rãi hơn để chiêm nghiệm giữa những nhiệm vụ lặp đi lặp lại.

Cách hiểu của Bakhtin về thời-không mục đồng (idyllic chronotope) cho thấy một số khía cạnh áp dụng được cho thời-không thế giới mở như một vi thế giới có giới hạn về không gian và tự cung tự cấp theo nghĩa của thuật ngữ tiếng Latinh domum (2014, 160). Điều này đặc biệt đúng với các game thế giới mở nơi tổ hợp môi trường khởi đầu—dù có thể rải rác những không gian nguy hiểm và NPC thù địch—vẫn gợi lên một bầu không khí thân thuộc và gần gũi, như Kaer Morhen của Geralt với quần xã rừng phương bắc gợi nhắc huyền thoại dãy Alps của Thụy Sĩ trong The Witcher 3: Wild Hunt, thung lũng núi khép kín The Embrace của Aloy trong Horizon Zero Dawn, hay thậm chí quê hương Siwa nên thơ của Bayek.

Trong khi Aarseth cho rằng hạng mục thế giới game “cảnh quan mở” hoàn toàn xoay quanh việc định hướng an toàn và sinh tồn, Ben Bunting lại nhấn mạnh niềm vui của việc lạc lối như một yếu tố nội tại của thế giới mở. Khi đó, các mối nguy hiểm phải có thể kiểm soát được và tuân theo một hệ thống quy tắc để gợi nên một kết cục có thể dự liệu (2012, 66–69). Ngoài ra, Calleja nêu bật

*Hình 5. Quần xã sa mạc White Desert trong Assassin’s Creed Origins vận hành như một trải nghiệm cảnh quan mang tính tái tạo và là sự cô đọng của sa mạc White Desert ngoài đời thực tại Ai Cập.*

![](img/cap-13.jpg)

tầm quan trọng của việc khám phá, tự vạch ra lộ trình riêng “xuyên qua một khoảng không địa lý rộng lớn” và đối mặt với thử thách khi băng qua cảnh quan đầy mơ hồ mà không phải lúc nào cũng sở hữu một “góc nhìn toàn tri” (2011, 75). Sự bao la của thời-không thế giới mở vẫn phải nằm trong tầm kiểm soát, điều đạt được nhờ “hệ thống dẫn hướng tương tác” và “hệ thống dẫn hướng không gian” (Rotzetter 2018, 175–77) được hiện thân ngay trong địa hình, chẳng hạn như kỹ thuật điều nhịp bằng tầm nhìn đã đề cập ở trên. Tất cả những yếu tố này hợp lại thành thời gian phiêu lưu mang tính tô-pô và do người chơi khởi phát của sảnh hình thế giới trong các game thế giới mở—thứ thời gian tách xa các tuyến nhiệm vụ gấp rút về thời gian ở chỗ “không chỉ sức mạnh cảm xúc từ vẻ đẹp thẩm mỹ [của nó], mà cả thực hành được trình diễn nhằm khám phá các ranh giới kỹ thuật và địa hình [của nó]” đều vô cùng lôi cuốn (Calleja 2011, 77). Trong bối cảnh này, Bunting viết về “gameplay như một thực hành không gian” và về việc

> khích lệ người chơi cảm nhận sức hấp dẫn thẩm mỹ của cảnh quan, trải nghiệm cảm giác thành tựu khi đã leo lên những ngọn núi cao và khám phá những hang động sâu thẳm, đồng thời gắn bó với từng chi tiết của vùng đất ảo ‘của riêng họ’ theo cách rất giống cách một người đi bộ đường dài gắn bó với từng chi tiết của một cung đường mòn mà họ thường xuyên quay lại. […] Thực hành không gian này sau đó mở ra trải nghiệm về sự hoang sơ thông qua việc hoà quyện với cơ chế sinh tồn của game (2012, 146).

Thời gian không ngừng nghỉ cũng được tích hợp vào cách thế giới game khắc hoạ đời sống thường nhật. Chẳng hạn, The Witcher 3: Wild Hunt dàn dựng đời sống đô thị của người bán hàng rong hay kẻ làm thuê cũng như đời sống nông thôn của người nông dân một cách hết sức chi tiết và xuyên suốt cả ban đêm. Grand Theft Auto V chỉ làm điều này một cách rời rạc và rất sơ sài. Bakhtin bàn về hiện tượng đời sống thường nhật tĩnh tại không có sự tiến triển này thông qua các ví dụ từ tiểu thuyết phiêu lưu Hy Lạp của nhà văn Apoleius và tác phẩm Madame Bovary của Gustave Flaubert (Bakhtin 2014: 55, 185). Với tác phẩm sau, ông nhấn mạnh đến thị trấn tỉnh lẻ, nơi không có biến cố mới nào xảy ra mà chỉ có những sự việc lặp đi lặp lại. Đặc biệt, những đoạn độc thoại và chuỗi hành động lặp vòng của các NPC rất khớp với mô tả này, và có thể được trải nghiệm trong các cấu trúc thế giới mở nông thôn cũng như bán đô thị (rurban), lẫn trong những màn dàn dựng công phu về các dinh thự mang tính biểu trưng nhiều tầng, lồng ghép vào nhau cùng những hàm ý xã hội của chúng trong Dishonored 2 (Arkane Studios 2016), theo nghĩa thời-không cung điện của Kemp (1996, 119–45). Ngoài ra, vai trò của các chu kỳ ngày và đêm rút gọn trong skybox (hộp trời) của các game thế giới mở là không thể thiếu, không chỉ đối với tính thế giới và thời gian không ngừng nghỉ của nó mà còn đối với những phong cách chơi thay đổi rõ rệt mà giai đoạn ngày và đêm có thể đòi hỏi.^24^ Hiệu ứng này càng trở nên tối quan trọng hơn khi tích hợp mô phỏng thời tiết động, tạo mây thể tích và độ cao mặt trời thay đổi linh hoạt, như trong các cấu trúc thế giới mở nông thôn gần đây như Horizon Zero Dawn và Red Dead Redemption 2 (xem Schneider 2018; Bauer 2019).^25^

### Địa hình của thời-không thế giới mở—Mạng lưới nhiệm vụ và vòng lặp gameplay như thời gian phân đoạn

Aarseth định nghĩa nhiệm vụ (quest) là “một trò chơi có mục tiêu cụ thể và có thể đạt được” (2005, 497). Theo đó có ba loại nhiệm vụ chính: “hướng tới địa điểm” như đi hết một chặng đường hay thoát khỏi mê cung, “hướng tới thời gian” như phòng thủ một khu vực trong khoảng thời gian nhất định hay giải các câu đố giới hạn thời gian, và “hướng tới mục tiêu” như thu thập vật phẩm X từ NPC A. Những loại này sau đó được kết hợp với nhau (sđd., 498). Ở đây, tôi cho rằng các nhiệm vụ “Địa điểm & Mục tiêu” là phổ biến nhất trong game thế giới mở. Điều này được xác nhận bởi các kết quả nghiên cứu của Sarah Zimmerdahl Josefsen dựa trên phân tích của bà về 1.119 nhiệm vụ trong ba game thế giới mở (2018, 40). Đó có thể là những hộp chiến lợi phẩm tuỳ chọn và vật phẩm sưu tầm ẩn giấu trong địa hình; các nhiệm vụ phụ/địa điểm nhiệm vụ như chiếm lĩnh nhiều tiền đồn hay leo lên các tháp vô tuyến trong Far Cry 3, hoặc chiếm lĩnh pháo đài, trại cướp, mỏ đá, lăng mộ và phế tích cũng như các cuộc chạm trán ngẫu nhiên và việc đồng bộ hoá tại các điểm nhìn bao quát rải đều trong Assassin’s Creed Origins; hay các nhiệm vụ chính như thực hiện một phi vụ cướp trong Grand Theft Auto V hoặc giải quyết nhiệm vụ Bloody Baron đan xen nhiều tầng lớp trong The Witcher 3: Wild Hunt, vốn bao gồm các tuyến nhiệm vụ phân mảnh tại nhiều địa điểm khác nhau trong thế giới game. Hơn nữa, nhiều loại nhiệm vụ, sự kiện và khả dụng tính có thể được bó gộp và cấu trúc hoá thành các vòng lặp gameplay cốt lõi đặc trưng, như “vòng lặp điều tra” (investigation loop)^26^—mô hình do Gregory Belacel và Patrice Désilets cùng các cộng sự phát triển cho phần Assassin’s Creed đầu tiên (Ubisoft Montreal 2007) nhằm cho phép người chơi leo tháp, mở ra một khung cảnh thưởng nhãn, đồng thời hé lộ các nhiệm vụ và điểm đáng chú ý (POI) ở vùng lân cận ngọn tháp. Mô thức chơi này được tiếp tục phát triển qua các phiên bản kế tiếp của loạt game. Kể từ đó, nguyên lý tháp–khu vực của “vòng lặp điều tra” đã trở thành một topos (mô-típ không gian) thế giới mở của cái gọi là ‘công thức Ubisoft’ và được tiếp thu như một cơ chế gameplay lặp đi lặp lại trong hầu hết các game thế giới mở khác theo cách này hay cách khác (Bonner 2019b).

Aarseth cũng nhấn mạnh rằng các nhiệm vụ phân bố trong một “cảnh quan mở” có thể lồng ghép vào nhau và diễn ra đồng thời (2005, 499): “Nhiệm vụ là công cụ kiểm soát chủ yếu của nhà thiết kế game đối với chương trình hành động của người chơi, buộc họ phải thực hiện những hành động nhất định mà nếu không họ có thể sẽ chẳng chọn, từ đó thu hẹp không gian khả năng do các quy tắc game và cảnh quan mang lại” (sđd., 503). Việc các nhiệm vụ chính này mang tính “mở, có thể lựa chọn hay được sắp đặt sẵn” tuỳ thuộc vào kịch pháp của các nhà thiết kế (sđd.). Theo Aarseth, các thế giới game như Star Wars: Knights of the Old Republic (Bioware 2003) hay The Elder Scrolls IV: Oblivion (Bethesda Game Studios 2006) có thể được xếp vào loại “game nhiệm vụ kiểu ‘phần nhân béo ngậy ở giữa’ (creamy middle)” vì người chơi có thể chọn “giữa các hạt nhân chính” còn các vệ tinh thì “linh hoạt” (2012, 3). Josefsen mở rộng nhận định về nhiệm vụ thế giới mở: “Hơn nữa, game thế giới mở không áp đặt một trải nghiệm bị ràng buộc về thời gian; thay vào đó, người chơi có thể khám phá toàn bộ thế giới theo trình tự và khung thời gian mà họ ưa thích” (2018, 22). Bà minh hoạ cấu trúc này bằng phiên bản điều chỉnh từ “siêu cấu trúc hình thoi” (diamond superstructure) của Smith và cộng sự, thứ mà họ hiểu là một giải pháp thiết kế điều tiết nhằm “mang lại cho người chơi cảm giác tự do trong khi vẫn áp đặt một cốt truyện chặt chẽ. […] Trung tâm nhiệm vụ đơn nhất không nhất thiết phải đại diện cho một địa điểm đơn lẻ có thật trong thế giới game, mà chỉ cần là một trạng thái game đơn nhất nơi mọi nhiệm vụ đều sẵn sàng cho người chơi” (2011). Khi đó, các nhiệm vụ được nhúng vào không gian trung tâm của địa hình thế giới mở và chờ đợi người chơi kích hoạt rồi hoàn thành trong thời gian phân đoạn, trong khi họ vẫn có thể tự do đi lại và khám phá trong tô-pô thế giới mở mà không chịu bất kỳ giới hạn thời gian nào. Như vậy, các nhiệm vụ, hộp chiến lợi phẩm, cuộc chạm trán ngẫu nhiên, vật phẩm sưu tầm cùng đặc tính phân đoạn của chúng được nhúng vào như một mạng lưới địa hình có khía rãnh (striated) bên trong các đặc trưng tô-pô tưởng chừng trơn mịn (smooth) thuộc thời gian không ngừng nghỉ của thời-không thế giới mở. Phần lớn chúng được biểu thị bằng các biểu tượng, ký hiệu hình tượng hay dấu chấm hỏi chỉ định những loại nhiệm vụ hoặc khả dụng tính cụ thể trên bản đồ thế giới và/hoặc trên giao diện. Chẳng hạn, góc nhìn phóng cận một khu vực ở vùng Elis phía tây bản đồ thế giới của Assassin’s Creed Odyssey cho thấy vô số dấu chấm hỏi phủ kín mọi điểm đáng chú ý (POI), gần như không chừa chỗ cho sự khám phá do người chơi tự khởi phát. Bên cạnh đó, những cụm hình thoi kèm dấu chấm than hiện thân cho tính cấp bách của các nhiệm vụ cần phải giải quyết (» Hình 6). Ngoài bảy loại biểu tượng và ký hiệu hình tượng điều tiết thứ bậc cũng như hành động của các nhiệm vụ chính, phụ và tuỳ chọn, cấu trúc địa hình của Assassin’s Creed Odyssey còn được cấu thành bởi 26 loại địa điểm nhiệm vụ khác nhau, các kiến trúc nhiệm vụ nhiều tầng, cũng như bảy loại nhiệm vụ gắn với một NPC (một số trong đó liên tục di chuyển trong một khu vực), cùng nhiều yếu tố khác. Tuy nhiên, nhiều loại vật phẩm sưu tầm chủ yếu lại nằm lồng bên trong một trong các địa điểm nhiệm vụ, và điều này cũng đúng với một số loại nhiệm vụ xoay quanh NPC. Ở đây, các giao diện kiểu thực tế tăng cường (AR) cũng đánh dấu cấp độ địa hình (không gian có khía rãnh) của thời-không thế giới mở, qua đó khuếch đại độ chênh lệch quyền lực giữa việc tự do đi lại và việc hoàn thành vô vàn nhiệm vụ.^27^ Trong những trường hợp mục tiêu là níu chân người chơi trong thế giới game càng lâu càng tốt, “hệ thống dẫn hướng tương tác” và “hệ thống dẫn hướng tự sự” (Rotzetter 2018) rút cục lại trở thành kiểu dắt tay mang tính ‘phụ huynh’ quá mức gò bó. Điều này có thể tạo ra những thế giới game nhồi nhét quá tải và gây cảm giác choáng ngợp ở người chơi, khiến họ đầu hàng trước viễn cảnh có quá nhiều thứ phải hoàn thành mà lại quá ít không gian để tự mình khám phá, phát hiện theo cách riêng và qua đó trải nghiệm tính thế giới.^28^ Chẳng hạn,

*Hình 6. Góc nhìn phóng cận vào bản đồ thế giới của Assassin’s Creed Odyssey. Các dấu chấm hỏi không chừa chỗ cho sự khám phá do người chơi tự khởi phát, còn những cụm dấu chấm than hiện thân cho tính cấp bách của các nhiệm vụ cần phải giải quyết.*

![](img/cap-14.jpg)

trong khi bản đồ thế giới 3D về Paris của Assassin’s Creed Unity chồng lấp lên địa hình đô thị hàng loạt bản sao của tới 53 loại biểu tượng và ký hiệu hình tượng khác nhau, người chơi vẫn có thể khám phá cảnh quan đô thị theo chế độ tô-pô do người chơi tự khởi phát như một sự chiếm lĩnh không gian, chính bởi sự quá tải về thị giác và thông tin này (» Hình 7). Hệ tư tưởng về thời gian phân đoạn và thời gian không ngừng nghỉ của văn bản dòng chảy (texte fleuve) phản ánh nỗ lực vật lộn của các nhà thiết kế game nhằm đạt tới một độ chênh lệch quyền lực cân bằng bên trong thế giới mở. Thêm vào đó, nó hoàn toàn ăn khớp với thời gian phiêu lưu của tiểu thuyết Hy Lạp và tiểu thuyết hiệp sĩ theo định nghĩa của Bakhtin. Theo ông, những cuộc phiêu lưu—trong ngữ cảnh của chúng ta là các sự kiện hay nhiệm vụ—được kết nối theo một chuỗi nối tiếp có thể vô tận, không có giới hạn nội tại và do đó nằm ngoài trường thời gian liên tục. Chúng mang tính phân mảnh, phân đoạn và vượt ra ngoài một không-thời gian nhất quán (Bakhtin 2014, 17).

*Hình 7. Góc nhìn thu nhỏ cảnh quan đô thị Paris của Assassin’s Creed Unity với đầy đủ hầu hết các biểu tượng đánh dấu độ chênh lệch quyền lực.*

![](img/cap-15.jpg)

> Chủ đạo […] là những mô tả hay trình hiện về một thế giới vừa phân mảnh vừa có khả năng vô hạn về độ trải rộng không gian và/hoặc thời gian […]; Texte fleuve phơi bày trước mắt chúng ta một thế giới tan vỡ (và đang làm tan vỡ), một thế giới trong từng mảnh vỡ, một thế giới được kiến tạo từ các mảnh vỡ rồi lại rơi rụng trở về thành chúng. Trong đó có nhiều sự vô tận, chứ không chỉ một, bởi texte fleuve quan tâm đến việc phô bày cái đa số trong cái đơn nhất, và cái đơn nhất trong cái đa số; […] Nó vừa là một mạng lưới các mảnh vỡ, vừa đồng thời là một dòng chảy liên tục (nhấn mạnh trong nguyên bản, Bargues Rollins 2015, 2, 8, 45).

Những nhận xét này cho phép đặt vấn đề trong mối liên hệ với cách Lev Manovich mô tả game máy tính như những cơ sở dữ liệu được điều khiển bởi các chuỗi thuật toán (2007, 42). “Tính mô-đun” và “tính biến thiên” là những đặc trưng then chốt trong thiết kế game, và các mô thức không gian lặp lại là công cụ hữu hiệu để giao tiếp với người chơi.

### Kết luận

Sự đảo ngược không gian của thế giới trong skybox (hộp trời) cùng sự co rút hay chưng cất một vùng không gian rộng lớn thành một sảnh hình thế giới (world-shaped hall) không chỉ tương ứng với khái niệm của Asendorf mà còn hưởng ứng lời kêu gọi của Hollein về một lý tưởng mới của kiến trúc được truyền thông hoá—thứ tổng hợp những miền đất xa xôi và đặt chúng vào ngữ cảnh ngay tại chính nơi chốn của người trải nghiệm (Hollein 1968, Asendorf 2017, 437). Calleja kết luận rằng “[k]hao khát khám phá những vùng đất mới vốn là một phần cố hữu trong bản chất con người từ thuở sơ khai của giống loài […]. Những nơi chúng ta khao khát nhất là những nơi khác biệt với môi trường thường nhật xung quanh mình, đặc biệt khi được truyền thông quảng bá và phổ biến rộng rãi” (2011, 73). Theo nghĩa đó, các game thế giới mở có thể được hiểu như một sự tiếp nối kỹ thuật số của các không gian nội-thế-giới như các kỳ triển lãm thế giới, công viên chủ đề, vườn cảnh quan, sở thú và tranh toàn cảnh (panorama).

Việc hiểu không gian nội tại của các game thế giới mở như một sảnh hình thế giới giúp ta nắm bắt bản thể luận đặc thù của phương tiện này như một không gian ảo ảnh mang tính thế giới trần tục (worldliness) dưới nhiều khía cạnh. Cách tiếp cận đó không chỉ bao hàm chính kiến trúc tính (architectonics) của skybox và các cảnh quan, cũng như tính kiến tạo và các hệ thống ký hiệu của chúng, mà còn chỉ ra những hàm ý địa chính trị, tư bản chủ nghĩa và đế quốc chủ nghĩa của các topos (mô-típ không gian) thế giới mở—tương đồng với phê phán của Sloterdijk đối với thực tại hiện hành—vốn vẫn còn khắc sâu trong phần lớn các thế giới game. Trên cơ sở này, việc khảo sát động lực học không-thời gian giữa nhân vật người chơi và môi trường có thể được đào sâu hơn với khái niệm thời-không thế giới mở dưới các khía cạnh hành vi chơi, thiết kế game, và qua đó là hệ tư tưởng của các cơ chế game đặc thù cho dòng game thế giới mở. 1.

> Để hình thành khái niệm thời-không thế giới mở, cần phải kết hợp lý thuyết thời-không (chronotope) với khái niệm không gian trơn và không gian khía rãnh, cùng chính trị học về thời gian của lý thuyết texte fleuve. Tuy nhiên, điểm khác biệt lớn nhất so với thời-không văn học của Bakhtin trong bối cảnh game thế giới mở là sự dịch chuyển từ thời gian sang không gian với tư cách tác nhân then chốt và chi phối. Quyền chủ động (agency) của người chơi là tiêu điểm đặc thù phương tiện của “những cảnh quan mở” và “những chân trời khả thể”. Dù Bakhtin nhấn mạnh tầm quan trọng của mối phụ thuộc lẫn nhau giữa thời-không văn học và các thể loại văn học, đối với game thế giới mở và liên hệ tới sảnh hình thế giới, tôi muốn đề xuất rằng thế giới mở không phải là một thể loại, mà là một phương thức dàn dựng một thể liên tục không-thời gian đặc thù của phương tiện—một tính thế giới chỉ có thể tồn tại trong game thế giới mở, độc lập với các “bối cảnh thể loại” (Rauscher 2012, 19) như kỳ ảo, khoa học viễn tưởng, phản địa đàng phê phán, hậu tận thế, viễn Tây và những bối cảnh tương tự.

2.

> Đó là thời gian bất tận của việc tự do đi lại như một trải nghiệm cảnh quan do người chơi dàn dựng trong cấu trúc tô-pô thế giới mở phi tuyến có thể di chuyển xuyên qua, đối sánh với thời gian theo từng hồi của việc lựa chọn và hoàn thành các tuyến nhiệm vụ (quest) vốn được các nhà phát triển khắc ghi như địa hình thế giới mở. Vì vậy, thời-không thế giới mở phụ thuộc vào sự dao động giữa các phương thức chơi. Bargues Rollins hiểu hai khía cạnh này là “tự sự từ không gian” và “tự sự từ nhiệm vụ” (nhấn mạnh trong nguyên tác, 2015, 31). Kết quả là chúng ta đã khép lại một vòng tròn trọn vẹn, bởi theo Bakhtin, bên trong một thời-không văn học có hai thời-không khác nhau cần phải đồng bộ hoá để tạo nên thế giới hư cấu: thời-không của người đọc—ở đây là người chơi—và thời-không của nhà văn—ở đây là nhà phát triển game (Frank and Mahlke 2014, 206). Theo đó, trải nghiệm về sảnh hình thế giới cùng những hàm ý của nó phụ thuộc vào mức độ hay chất lượng của sự đồng bộ hoá này.

Tất cả các khía cạnh nêu trên mở ra những hướng đi cho các nghiên cứu tương lai nhằm xem xét kỹ hơn các khía cạnh hệ tư tưởng mà các biểu đạt không gian đảm nhận trong không gian game thế giới mở. Tóm lại, khi trải nghiệm sảnh hình thế giới và các hàm ý hệ tư tưởng của nó—tức sự chênh lệch quyền lực mang tính địa hình của các nhà phát triển được khắc ghi như không gian khía rãnh, cũng như phê phán địa chính trị đã nêu về chủ nghĩa đế quốc và chủ nghĩa tư bản theo nghĩa của Sloterdijk—người chơi game thế giới mở có thể được định nghĩa như những kẻ du mục theo nghĩa của Deleuze và Guattari (1992, 481–586).^29^ Theo hai ông, kẻ du mục với tư cách cỗ máy chiến tranh (nhân vật người chơi và quyền chủ động của cô/anh ta) vốn độc lập với bộ máy nhà nước (mạng lưới địa hình của nhà phát triển game, sự phân đoạn cứng nhắc và các cấu trúc nhiệm vụ), nhưng bộ máy nhà nước lại thu nạp và vận dụng cỗ máy chiến tranh thông qua quá trình thể chế hoá bằng các cơ chế game và tuyến nhiệm vụ của mình (sđd., 483, 486, 678). Người chơi liên tục dao động giữa cách chiếm dụng trơn (tự do đi lại, khám phá, thời gian bất tận) và cách chiếm dụng khía rãnh (giải quyết nhiệm vụ, hướng đích, vòng lặp gameplay, thời gian theo từng hồi) đối với thời-không thế giới mở. Đó là sự đối lập giữa việc dạo bước phi tuyến vì chính bản thân nó với sự lặp lại, tái diễn và các trục cố định như những quãng đường định sẵn (sđd., 511). Chuỗi hành động của kẻ du mục hiện thân cho một “hình thức tĩnh tại của quá trình”, một sự “tái lãnh thổ hoá” ngay trong khi đang “giải lãnh thổ hoá” các địa điểm nhiệm vụ, các điểm quan tâm (POI) và các vòng lặp gameplay (sđd., 524–25). Chính ở đó ẩn chứa tiềm năng hệ tư tưởng của quyền chủ động khởi phát từ người chơi trong game thế giới mở, dẫu cho sự tự do và mênh mông được dàn dựng—tức phương thức chơi trơn—vốn đã được các nhà phát triển định sẵn từ trước (xem Bonner 2018). Đó là lý do thời-không thế giới mở đặt trọng tâm vào khía cạnh không gian—trải nghiệm cảnh quan như một mục đích tự thân.

**Chú thích**

1. Theo Francine Rotzetter, “hệ thống dẫn đường cung cấp thông tin” cho người chơi biết vị trí của họ trong thế giới game cũng như mối tương quan và khoảng cách tới điểm mốc định hướng (waypoint) tiếp theo hoặc tới các điểm quan tâm nói chung. Nhờ vậy, nó tác động đến phạm vi hành động. Hệ thống này sử dụng các biểu tượng, giao diện, bản đồ (nhỏ), v.v. Để biết thêm về hệ thống này cùng năm loại hệ thống dẫn đường phi ngôn từ khác, xem Rotzetter 2018.

2. Xem Bonner 2018.

3. Điều này cũng sẽ rất quan trọng đối với các lập luận sau này trong bối cảnh khái niệm thời-không (chronotope), cũng như các công trình của Tim Ingold (2011) và Gordon Calleja (2011).

4. Thuật ngữ cấu trúc level chủ động (active level structure) chỉ toàn bộ các không gian, khối thể tích và vật thể của một thế giới game mà người chơi di chuyển xuyên qua, tương tác cùng và chiếm dụng. Những khu vực có thể đi lại này được các nhà thiết kế xác định thông qua lưới dẫn đường (navigation mesh) và đồng thời giúp tổ chức việc tìm đường của các nhân vật không phải người chơi (NPC).

5. Khái niệm tính thế giới hay chất thế giới (worldliness hay worldness; tiếng Đức: “Weltlichkeit”, “Welthaftigkeit”) ban đầu được Lisbeth Klastrup (2003) đưa vào nghiên cứu game. Bà sử dụng thuật ngữ “worldness” nhằm nắm bắt và mô tả các sự kiện được trải nghiệm cộng tác cùng những hành động chia sẻ bên trong thế giới của các game trực tuyến nhiều người chơi quy mô lớn (MMOG). Đối với bà, chất thế giới chủ yếu được cấu thành từ các khía cạnh của những thế giới game trực tuyến nhất quán và sự chơi như hoạt động tham gia chia sẻ bên trong thế giới ấy (2009). Gần đây, Torill Elvira Mortensen và Kristine Jørgensen đã điều chỉnh khái niệm của Klastrup để phân tích những trải nghiệm vượt rào trong các thế giới game chơi đơn (2020, 58, 100, 104, 149). Cả hai tác giả dùng khái niệm worldness để định nghĩa thế giới game như một môi trường vận hành theo những logic đặc thù của phương tiện, trở nên chân thực đối với người chơi và khơi gợi việc khám phá các ranh giới của thế giới game (sđd., 149). Khác với Klastrup, khái niệm tính thế giới ở đây phần nào đi theo hướng tiếp cận của Mortensen và Jørgensen, vì nó bao quát một số khía cạnh về tính thế giới của game thế giới mở như một trải nghiệm chơi đơn. Khi đó, tính thế giới có nghĩa là tri giác và điều hướng qua một mạng lưới địa điểm mạch lạc, phi tuyến, dàn dựng một địa hình rộng lớn tràn ngập cảnh quan tự nhiên lẫn văn hoá, và qua đó hiện thân cho một thế giới quan nhất định về cặp nhị nguyên con người–tự nhiên.

6. Để tìm hiểu thêm về Prey, câu chuyện phức tạp của nó về cái tôi và kẻ khác cũng như các phẩm chất siêu tham chiếu, xem Backe 2018.

7. Để xem một góc nhìn khác về chủ đề này trong một game độc lập (indie), xem chương của Beil trong tập sách này.

8. Trong suốt lịch sử điện ảnh có hàng loạt ví dụ khiến khán giả tin rằng các công trình trên màn bạc là kiến trúc có thực ngoài đời. Trong số những ví dụ nổi tiếng nhất là ngôi nhà Vandamm được cho là xây dựng trên núi Mount Rushmore trong North by Northwest (Đạo diễn: Alfred Hitchcock, Mỹ 1959) hay những đại sảnh đồ sộ, phức tạp đầy cuồng vĩ của Death Star trong Star Wars Episode IV: A New Hope (Đạo diễn: George Lucas, Mỹ/Anh 1977).

9. Các điểm quan tâm (point of interest – POI) chỉ những điểm mốc định hướng hoặc điểm quy chiếu, thường được hiện thân qua các công trình theo phương thẳng đứng, những thắng cảnh gợi cảm hứng hay các kiến tạo địa hình đặc trưng. Những địa điểm này là các nút cố định trong cấu trúc tô-pô của thế giới game và tích hợp các nhân vật giao nhiệm vụ, nhiệm vụ, vật phẩm, thông tin bổ sung, điểm di chuyển nhanh hoặc chỉ dẫn định hướng.

10. Một trong những game máy tính đầu tiên mô tả thế giới game ba chiều và làm rõ tính đặc thù kỹ thuật số của không gian nội tại trong game ngay từ đầu là Battlezone (Atari 1980). Người chơi lái xe tăng ở góc nhìn thứ nhất băng qua một cảnh quan đồ hoạ vector thưa thớt, nhưng không bao giờ có thể tiến tới dãy núi ở đường chân trời, bất kể họ lái về phía đó bao lâu đi nữa. Do đó, Battlezone cho thấy các định luật Euclid phải được lập trình riêng cho từng khía cạnh cụ thể của trải nghiệm thế giới game máy tính nhằm dàn dựng các logic không gian.

11. Xem thêm chương của Nohr trong tập sách này.

12. Đây chính là những cơ chế được đề cập trong phần dẫn nhập của tuyển tập này nhằm khắc hoạ kiến trúc tính (architectonics) của các thế giới game – tính đồng thời của chúng vừa là những phế tích đa giác thấp (low-poly), vừa là những công trình kiến trúc được dựng nên để có thể di chuyển bên trong, vừa là các tập dữ liệu được lưu trữ trong mã nguồn và cơ sở dữ liệu.

13. Ở đây có thể phân biệt giữa thuyết tất định kiến trúc, thuyết xác suất kiến trúc hoặc thuyết khả thể kiến trúc (Strange and Banning 2011, 13–14). Để xem cách vận dụng các phạm trù này vào phân tích game và đặt chúng vào ngữ cảnh của một diễn ngôn rộng lớn hơn về tri giác không gian, xem Bonner 2019a.

14. Để biết thêm về khái niệm vùng hoang dã khía rãnh (striated wilderness), xem Bonner 2018.

15. Một quần xã (biome) là một khu vực địa lý sinh học, chỉ mối tương quan và sự phụ thuộc lẫn nhau giữa hệ thực vật, hệ động vật, nấm và vi sinh vật với điều kiện thổ nhưỡng và khí hậu theo một tổ hợp nhất định trong một vùng lãnh thổ cụ thể trên Trái Đất, chẳng hạn như quần xã núi cao, quần xã xavan nhiệt đới hoặc quần xã rừng phương bắc (xem Woodward 2009, 1–36).

16. Đô-nông hoá (Rurbanism) là một thuật ngữ của đô thị học, chỉ kiểu cư trú mật độ cao làm mờ đi ranh giới rõ rệt giữa khu vực đô thị và nông thôn. Thuật ngữ này được dùng nhằm tư duy lại xã hội hậu công nghiệp hoặc hậu nông nghiệp vốn đã định hình, cũng như vượt qua cặp nhị nguyên con người–tự nhiên lâu đời.

17. “Chúng ta nhìn thấy một mạng lưới tinh tế gồm các đường nét, nhưng hoàn toàn không có điểm tựa nào để hình dung được khoảng cách từ mắt tới vật hay kích thước thực sự của nó. Các bức tường bên nằm quá xa để có thể bao quát trong cùng một ánh nhìn, và thay vì lướt qua một bức tường đối diện, ánh mắt lại men lên theo một phối cảnh vô tận tan biến vào trong làn sương mờ. Chúng ta không biết mạng lưới ấy đang lơ lửng cách trên đầu mình một trăm hay một nghìn bộ, cũng không biết trần nhà phẳng hay được tạo thành từ vô số mái nhỏ, bởi ở đây hoàn toàn vắng bóng sự đổ bóng—thứ vốn dĩ giúp tâm hồn thấu hiểu những ấn tượng từ dây thần kinh thị giác” (Bucher 1851, 10).

18. “Tuy nhiên, đặc trưng của một không gian nội-thế-giới (Weltinnenraum) là ở đó các cách tiếp cận cục bộ đều được tổng hợp lại. Sự hình thành của một không gian như vậy đòi hỏi tiền đề là một trình độ phát triển (và ý chí) văn minh cho phép đưa bất kỳ vật thể nào, hay cả những lát cắt thế giới hoàn chỉnh tự thân, từ vị trí nguyên gốc đến bất kỳ nơi nào khác để trưng bày hoặc tái tổ hợp tại đó. Trong trường hợp cực đoan, điều đó tạo nên ảo giác về một thực thể trọn vẹn tự thân. Điều này đặc biệt đúng với các phương thức trình diễn mang tính đắm chìm; người xem khi đắm mình trong một không gian được dàn dựng công phu, không biên giới và không có ngoại giới hữu hình, sẽ hầu như không thể phân biệt những gì được phô bày với thực tại. [...] Cung Pha Lê (Crystal Palace) [...] hiện ra như một vũ trụ nhân tạo [và], như hệ quả của một sự đảo ngược không gian, mang lại khả năng tiêu thụ hay hiện diện hoá ngay tại chỗ của chính mình những gì vừa mới đây còn xa xôi cách trở” (Asendorf 2017, 437).

19. Để biết thêm về mối quan hệ người chơi–avatar trong các game góc nhìn thứ nhất và thứ ba dưới các khía cạnh hiện tượng học của Maurice Merleau-Ponty, xem Klevjer 2012, 17–38.

20. Tô-pô chỉ các mối quan hệ hình học và vị trí giữa các vật thể hay các điểm vốn có thể không hiển hiện trực quan. Cấu trúc phân cấp hoặc mang tính hệ tư tưởng này được hiện thân thông qua một địa hình được dàn dựng bằng thị giác. Mặc dù tô-pô là cấu trúc của mọi chức năng và khả dụng tính (affordance), người chơi lại tương tác với nó thông qua địa hình được truyền thông hoá vốn được chiếm dụng trong các cảnh quan thế giới mở. Để biết thêm thông tin về các đặc tính phân biệt giữa địa hình và tô-pô trong game máy tính, xem Günzel 2016.

21. Sophie Marie Bargues Rollins làm rõ texte fleuve như một loại văn bản “nỗ lực rõ rệt nhất để vượt qua tính hữu hạn” và “không bị giới hạn ở một phương tiện, một thể loại hay một hình thức nào” (2015, 2). Các đặc trưng của nó là “những miêu tả hay trình hiện về một thế giới vừa phân mảnh vừa có khả năng mở rộng vô hạn về không gian và/hoặc thời gian”, “việc triển khai một sự tái tổ hợp tiềm tàng vô tận các mảnh vỡ của văn bản”, “các mạng lưới vô tận” và “sự biểu đạt hoặc khơi gợi khát khao (vốn luôn bất thành) về tri thức toàn diện đối với thế giới” (sđd.). Bà so sánh quy mô trải dài hoặc rộng lớn của texte fleuve với các game thế giới mở ngày nay cùng các vòng lặp gameplay của chúng, cũng như với kỹ thuật lặp tự sự của Proust (sđd., 8).

22. Về khái niệm độ thoáng (airness) của Nintendo với tư cách một ý niệm thiết kế của The Legend of Zelda: Breath of the Wild, xem chương của Cornelia J. Schnaars trong tập sách này.

23. Quần xã sa mạc hay đài nguyên là ví dụ hoàn hảo cho một không gian trơn vô hướng, nơi những kẻ du mục lang thang giữa nhiều địa điểm mang đặc tính biến đổi (chẳng hạn những cồn cát và thảm thực vật dịch chuyển). Ngược lại, không gian trơn có hướng được thực hành và trải nghiệm bởi những cư dân du mục vùng quần đảo như ở Nam Thái Bình Dương. Họ di chuyển trong một cụm đảo cố định, điều hướng qua các vùng nước nông sâu, các luồng gió theo mùa và các dòng hải lưu tuần hoàn (xem Deleuze and Guattari 1992, 663–65).

24. Điều này có thể bao gồm những yếu tố cơ bản như các mô thức di chuyển và hành vi băng qua địa hình khác nhau do sự thay đổi về tầm nhìn xa hoặc điều kiện quan sát tổng thể, cũng như những chiến lược chiếm dụng không gian riêng biệt do có nhiều kẻ địch hơn hoặc các loại kẻ địch khác nhau vào ban đêm. Đặc biệt, Tom Clancy’s The Division 2 (Massive Entertainment 2018) và Red Dead Redemption 2 đã dàn dựng thành công khung cảnh ban đêm rất tối. Game sau còn dàn dựng một thứ bóng tối đặc trưng trong những cơn mưa bão. Ngoài ra, phần lớn các robot trong Horizon Zero Dawn có độ dễ nhìn khá cân bằng so với kích thước của chúng, trong khi vào ban đêm, các nguồn sáng trên người chúng nổi bật hẳn lên giữa khung cảnh u ám hơn. Điều này lại đảo ngược với các NPC thù địch trong Assassin’s Creed Origins hay Odyssey (Ubisoft Montreal, Quebec 2018): trong khi hầu hết kẻ địch mặc trang bị sặc sỡ, sáng bóng rất dễ nhận ra vào ban ngày bên ngoài các khu định cư và cảnh quan đô thị, thì chính những NPC đó có thể chỉ nhìn thấy được ở cự ly gần vào ban đêm, trừ khi chúng cầm đuốc.

25. Vai trò của các khía cạnh sinh thái và không gian bao quanh (ambiance) của tính thế giới vẫn cần được nghiên cứu sâu sắc hơn trong các công trình tương lai. Về chủ đề không gian bao quanh và bầu không khí cũng như đặc điểm của dòng game gọi là walking simulator (game đi bộ khám phá), xem Zimmermann and Huberts 2019. Ngoài ra, về tính chân thực và bầu không khí, xem chương của Felix Zimmermann trong tập sách này.

26. “Vòng lặp điều tra” nguyên bản bao gồm các hành động và nhiệm vụ sau: leo lên và đồng bộ hoá các ngọn tháp để xoá tan sương mù chiến tranh (fog of war) khỏi một khu vực, tiếp theo là nghe lén, móc túi và thẩm vấn các NPC để thu thập thông tin về mục tiêu của Altair trước khi bắt đầu nhiệm vụ ám sát (Bonner 2019b). Trong Far Cry 3, việc leo lên và đồng bộ hoá một tháp phát thanh sẽ làm tan biến sương mù chiến tranh và giới thiệu các POI cùng địa điểm nhiệm vụ lân cận thông qua một đoạn quay lướt qua từ trên cao (fly-through).

27. Deleuze và Guattari định nghĩa không gian khía rãnh thông qua trọng tâm của nó vào các quan hệ địa hình và từ đó là các quan hệ đo lường, vì nó tập trung vào những đặc điểm thị giác và tầm nhìn xa của cảnh quan với mục tiêu vượt qua chúng bằng những quãng đường cố định hiệu quả nhất (1992, 682–84). Tầm nhìn xa trong các game thế giới mở được hiện thân qua ý niệm thiết kế điều nhịp bằng tầm nhìn (prospect pacing), cho phép nhiều góc quan sát khác nhau hướng về các POI từ vô số điểm nhìn bao quát và dàn dựng tính thế giới bằng các tầm nhìn (prospect) toàn cảnh. Ngoài ra, các giao diện giống AR thường có bộ đếm liên tục cập nhật khoảng cách còn phải đi tới điểm mốc định hướng tiếp theo được đánh dấu, đồng thời đánh dấu các địa điểm nhiệm vụ, POI, NPC thù địch, điểm lưu game hoặc thảo mộc có thể thu thập ngay trong không gian màn hình.

28. Tom Clancy’s Ghost Recon Breakpoint (Ubisoft Paris 2019) là một ví dụ tiêu cực gần đây về dòng game bắn súng nhặt đồ (loot shooter) theo mô hình ‘game như một dịch vụ’ (games as a service). Dù hòn đảo hư cấu phi tuyến Aurora ở Thái Bình Dương là sự kết hợp sáng tạo giữa quần xã (biome) đặc trưng của Hawaii và vẻ gồ ghề Bắc Âu của Iceland, quyết định của các nhà phát triển nhằm kết hợp mọi chiến lược lôi cuốn mang tính địa hình từ nhiều game thế giới mở khác của Ubisoft đã tạo ra một sự chênh lệch quyền lực tuyệt đối nghiêng về các cấu trúc nhiệm vụ và nhặt đồ của nhà phát triển. Sảnh hình thế giới ở đây trở thành một phông nền tầm thường, các vòng lặp gameplay và dòng chảy riêng rẽ của chúng va đập nhau tạo thành một trải nghiệm game rời rạc. Để xem một phê phán tổng quát về công thức Ubisoft cũng như sự thống trị hay tập trung quá mức vào nhiệm vụ và hệ tư tưởng thiết kế game, xem chẳng hạn Gamwell 2018.

29. Khái niệm kẻ du mục như cách Deleuze và Guattari xác lập với tư cách một cỗ máy chiến tranh phi nhà nước là một khái niệm nhiều vấn đề, neo chặt trong các diễn ngôn thực dân thông qua góc nhìn của người da trắng đối với các nền văn hoá bản địa tương ứng, vốn ban đầu biện minh cho sự chiếm đoạt đất đai cũng như thông qua “sự vay mượn nhân học” (Miller 1993: 19). Sau đó, khái niệm này đã vấp phải sự phê phán trong lý thuyết hậu thực dân và nghiên cứu bản địa gần đây (xem Byrd 2011: 13–21; King 2019: 98ff.). Trong quá trình khảo sát sâu hơn về thời-không thế giới mở và khái niệm người chơi như kẻ du mục trong chuyên khảo sắp xuất bản của tôi về game thế giới mở, hình tượng kẻ du mục của Deleuze và Guattari sẽ được suy xét phê phán trong nhiều diễn ngôn khác nhau nhằm đặt nó vào đúng ngữ cảnh và điều chỉnh phù hợp cho nghiên cứu của tôi về vai trò người chơi trong game thế giới mở cùng các hàm ý hệ tư tưởng của chúng. Tôi xin cảm ơn Cameron Kunzelman vì những góp ý và vì đã chỉ ra cho tôi các phê phán gần đây liên quan đến ý niệm kẻ du mục của Deleuze và Guattari.

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1: Graphic by the author.
:::

::: {.biblio}
Fig. 2: Image by David Shaver 2016. http://www.davidshaver.net/images/boomtown/0.jpg.
:::

::: {.biblio}
Fig. 3. Still from documentary: VPRO Documentary. 2017. “Horizon Zero Dawn—The making of the game (2017).” YouTube video 47:09. April 16. Accessed October 25, 2019. https://www.youtube.com/watch?v=A0eaGRcdwpo.
:::

::: {.biblio}
Fig. 4. Screenshots by the author, Guerilla Games 2017.
:::

::: {.biblio}
Fig. 5: Screenshot by the author, Ubisoft 2017.
:::

::: {.biblio}
Fig. 6: Screenshot by the author, Ubisoft 2018.
:::

::: {.biblio}
Fig. 7: Screenshot by the author, Ubisoft 2014.
:::

*Danh mục game*

::: {.biblio}
Assassin’s Creed (Ubisoft Montreal, Ubisoft 2007).
:::

::: {.biblio}
Assassin’s Creed Unity (Ubisoft Montreal, Ubisoft 2014).
:::

::: {.biblio}
Assassin’s Creed Origins (Ubisoft Montreal, Quebec, Ubisoft 2017).
:::

::: {.biblio}
Assassin’s Creed Odyssey (Ubisoft Montreal, Quebec, Ubisoft 2018).
:::

::: {.biblio}
Battlezone (Atari, Atari 1980).
:::

::: {.biblio}
Bioshock (2K Boston, 2K Games 2007).
:::

::: {.biblio}
Control (Remedy Entertainment, 505 Games 2019).
:::

::: {.biblio}
Dishonored 2 (Arkane Studios, Bethesda Softworks 2016).
:::

::: {.biblio}
The Elder Scrolls IV: Oblivion (Bethesda Game Studios, 2K Games/Ubisoft 2006).
:::

::: {.biblio}
Faible (2004 Lionhead Studios, Microsoft Game Studios 2004).
:::

::: {.biblio}
Far Cry (Crytek, Ubisoft 2004).
:::

::: {.biblio}
Far Cry 3 (Ubisoft Montreal, Ubisoft 2012).
:::

::: {.biblio}
Far Cry 5 (Ubisoft Montreal, Toronto, Ubisoft 2018).
:::

::: {.biblio}
Fortnite Chapter 2 (Epic Games/People Can Fly, Epic Games 2019).
:::

::: {.biblio}
Forza Horizon 3 (Playground Games/Turn 10 Studios, Microsoft Studios 2016).
:::

::: {.biblio}
Grand Theft Auto III (Rockstar North, Rockstar Games 2001).
:::

::: {.biblio}
Grand Theft Auto V (Rockstar North, Rockstar Games 2013).
:::

::: {.biblio}
Half-Life (Valve Corporation, Sierra Entertainment 1998).
:::

::: {.biblio}
Horizon Zero Dawn (Guerilla Games, Sony Interactive Entertainment 2017).
:::

::: {.biblio}
Inside (Playdead, Playdead 2016).
:::

::: {.biblio}
The Legend of Zelda: Breath of the Wild (Nintendo, Nintendo 2017).
:::

::: {.biblio}
Marvel’s Spider-Man (Insomniac Games, Sony Interactive Entertainment 2018).
:::

::: {.biblio}
Metal Gear Solid 5: The Phantom Pain (Kojima Productions, Konami Digital Entertainment 2015).
:::

::: {.biblio}
No Man’s Sky (Hello Games, Sony Interactive Entertainment 2016-).
:::

::: {.biblio}
Planet Alpha (Planet alpha ApS, Team 17, 2018).
:::

::: {.biblio}
Prey (Arkane Studios, Bethesda Game Studios 2017).
:::

::: {.biblio}
Quake (id Software, GT Interactive 1996).
:::

::: {.biblio}
Red Dead Redemption 2 (Rockstar Studios, Rockstar Games 2018).
:::

::: {.biblio}
Star Wars: Knights of the Old Republic (Bioware, Lucas Arts 2003).
:::

::: {.biblio}
Titanfall 2 (Respawn Entertainment, Electronic Arts 2016).
:::

::: {.biblio}
Tom Clancy’s Ghost Recon Breakpoint (Ubisoft Paris, Ubisoft 2019).
:::

::: {.biblio}
Tom Clancy’s The Division (Massive Entertainment, Ubisoft 2016).
:::

::: {.biblio}
Tom Clancy’s The Division 2 (Massive Entertainment, Ubisoft 2018).
:::

::: {.biblio}
Unreal Tournament (Digital Extremes/Epic Games, GT Interactive 1999).
:::

::: {.biblio}
The Witcher 3: Wild Hunt (CD Projekt Red, CD Projekt Red 2015).
:::

::: {.biblio}
The Witness (Jonathan Blow/Thekla, Thekla 2016).
:::

*Danh mục phim*

::: {.biblio}
North by Northwest (D: Alfred Hitchcock, US 1959).
:::

::: {.biblio}
Star Wars Episode IV: A New Hope (D: George Lucas, US/GB 1977).
:::

*Tài liệu*

::: {.biblio}
Aarseth, Espen. 2005. “From Hunt to Wumpus to EverQuest: Introduction to Quest Theory.” In Entertainment Computing: ICEC 2005: 4th International Conference, edited by F. Kishino, Y. Kitamura, H. Kato, and N. Nagata, 496–506. Lecture Notes in Computer Science 3711. Berlin, Heidelberg: Springer.
:::

::: {.biblio}
———. 2012. “A Narrative Theory of Games.” In Foundations of Digital Games: FDG 12. Raleigh, NC, May 29—June 1, Conference Proceedings, 129–133. Accessed October 24, 2019. https://www.researchgate.net/publication/254006015\_A\_narrative\_theory\_of\_games.
:::

::: {.biblio}
Adams, Ernest. 2002. “Designer’s Notebook: The Role of Architecture in Video Games.” gamasutra (Website), October 9. Accessed October 24, 2019. https://www.gamasutra. com/view/feature/131352/designers\_notebook\_the\_role\_of\_.php.
:::

::: {.biblio}
Appleton, Jay. 1975. The Landscape Experience. Chichester, New York: Wiley.
:::

::: {.biblio}
Asendorf, Christoph. 2017. Planetarische Perspektiven: Raumbilder im Zeitalter der frühen Globalisierung. Paderborn, Leiden, Boston: Wilhelm Fink.
:::

::: {.biblio}
Backe, Hans-Joachim. 2018. “Metareferentiality through in-game images in immersive simulation games.” In 13th International Conference on the Foundations of Digital Games 2018, Malmö, August 7–10, Conference Proceedings, 1–10. Accessed November 6, 2019. https://dl.acm.org/citation.cfm? doid=3235765.3235799.
:::

::: {.biblio}
Bakhtin, Mikhail M. 2014. Chronotopos. Berlin: Suhrkamp.
:::

::: {.biblio}
Bargues Rollins, Sophie Marie. 2015. “The Text Fleuve and Infinity: The Play of Finitude and Endlessness in Proust, Woolf, and the Open World Video Game.” PhD diss., UC Santa Cruz. Accessed October 24, 2019. http://escholarship.org/uc/item/4226j9n9.
:::

::: {.biblio}
Bauer, Fabian. 2019. “Creating The Atmospheric World of Red Dead Redemption 2: A complete and integrated solution.” In 46th International Conference and Exhibition on Computer Graphics & Interactive Techniques, SIGGRAPH 2019. Los Angeles, July 28–August 1, Conference Proceedings. Accessed October 30, 2019. http://advances. realtimerendering.com/s2019/index.htm.
:::

::: {.biblio}
Benjamin, Walter. 1983. Passagenwerk. Frankfurt am Main: Suhrkamp.
:::

::: {.biblio}
Bonner, Marc. 2015. “Ambiguous Play Pattern: A Philosophical Approach to the Refuge- Prospect Theory in Urban Open World Games by Merging Deleuze/Guattari and de Certeau.” In 9th International Conference on the Philosophy of Computer Games, Meaning and Computer Games, BTK Berlin, October 14–17. Conference Proceedings, 1–16. Accessed October 26, 2019. https://www.academia.edu/24458160/Ambiguous\_Play\_Pattern\_A\_Philosophical\_ Approach\_to\_the\_Prospect-Refuge\_Theory\_ in\_Urban\_Open\_World\_Games\_by\_ Merging\_Deleuze\_Guattari\_and\_de\_Certeau.
:::

::: {.biblio}
———. 2018. “On Striated Wilderness and Prospect Pacing: Rural Open World Games as Liminal Spaces of the Man-Nature Dichotomy.” In Proceedings of the 2018 DiGRA International Conference: The Game is the Message, University of Turin, July 25–28, Conference Proceedings, 1–18. Accessed October 24, 2019. http://www. digra.org/digital-library/publications/on-striated-wilderness-and-prospect-pacingrural-open-world-games-as-liminal-spacesof-the-man-nature-dichotomy/.
:::

::: {.biblio}
———. 2019a. “Piercing all Layers of the Anthroposphere—On Spatialization and Architectural Possibilism in Hitman.” In Architectonics of Game Spaces: The Spatial Logic of the Virtual and Its Meaning for the Real, edited by Andri Gerber and Ulrich Götz, 215–32. München: transcript.
:::

::: {.biblio}
———. 2019b. Interview with Gregory Belacel via E-Mail, September 11–October 3.
:::

::: {.biblio}
Bucher, Lothar. 1851. Kulturhistorische Skizzen aus der Industrieausstellung aller Völker. Frankfurt am Main: Lizius. http://mdznbn-resolving.de/urn:nbn:de:bvb:12-bsb 10434762-1.
:::

::: {.biblio}
Bunting, Ben S. 2012. “Alternative Wildernesses. Finding Wildness in 21st Century America.” PhD diss., Washington State University. Accessed October 30, 2019. https://research.libraries.wsu.edu/xmlui/bitstream/handle/2376/4095/Bunting\_ wsu\_0251E\_10409.pdf?sequence=1.
:::

::: {.biblio}
Byrd, Jodi A. 2011. The Transit of Empire: Indigenous Critiques of Colonialism. Minneapolis, London: University of Minnesota Press.
:::

::: {.biblio}
Calleja, Gordon. 2011. In-Game: From Immersion to Incorporation, Cambridge, MA, London: MIT Press.
:::

::: {.biblio}
Cudworth, Ann Latham. 2016. Extending Virtual Worlds. Boca Raton: CRC Press.
:::

::: {.biblio}
Deleuze, Gilles, and Félix Guattari. 1992. Tausend Plateaus: Kapitalismus und Schizophrenie, translated from French by Gabriele Ricke and Ronald Voullié, Berlin: Merve.
:::

::: {.biblio}
Finkelde, Dominik. 2007. “Die Welt als Bild: Zur Domestizierung der Fremde durch den Kitsch im 19. Jahrhundert am Beispiel von Weltausstellung und Interieur.” KulturPoetik 7 (2): 166–78.
:::

::: {.biblio}
Fischer, Luke. 2015. The Poet as Phenomenologist: Rilke and the New Poems, New York, London, New Delhi: Bloomsbury.
:::

::: {.biblio}
Frank, Michael C., and Kirsten Mahlke. 2014. Afterword to Chronotopos, by Mikhail M. Bakhtin, 201–42. Berlin: Suhrkamp.
:::

::: {.biblio}
Gamwell, Chase. 2018. “Ubisoft and the Open World Formula.” Imperium News, April 28. Accessed October 30, 2019. https://imperi um.news/ubisoft-open-world-formula/.
:::

::: {.biblio}
Giedion, Siegfried. 2007. Raum Zeit Architektur. Die Entstehung einer neuen Tradition. Basel: Birkhäuser.
:::

::: {.biblio}
Günzel, Stephan. 2015. “Von der Illusion zur Involvierung. Geschichte und Systematik der Begriffe Präsenz und Immersion.” In Jahrbuch immersiver Medien 2015: Die mediatisierte Gesellschaft; Leben und Arbeiten mit immersiven Medien, edited by Department of immersive Media and University of Applied Sciences Kiel, 65–76. Marburg: Schüren.
:::

::: {.biblio}
———. 2016. “Topologie des Spiels: Regeln, Dinge, Milieu.” In Räume und Medien des Regierens, edited by Friedrich Balke and Maria Muhle, 104–21. Paderborn: Wilhelm Fink.
:::

::: {.biblio}
Hollein, Hans. 1968. “Alles ist Architektur.” Bau: Schrift für Architektur und Städtebau 23 (1/2). Accessed October 24, 2019. http://www.hollein.com/ger/Schriften/Texte/Alles-ist-Architektur.
:::

::: {.biblio}
Ingold, Tim. 2011. The Perception of the Environment: Essays on Livelihood, Dwelling and Skill. London, New York: Routledge.
:::

::: {.biblio}
Josefsen, Sarah Zimmerdahl. 2018. “Quest and Open World Quest Games: From the Perspective of Game Studies, Designers and Players.” Master thesis, ITU Copenhagen.
:::

::: {.biblio}
Jost, Kilian. 2015. “‘mehr als ein blosses Kunstwerk \[…\] ein Werk der Wissenschaft’: Alpenmotive als Bildungserlebnis.” In Konstruierte Bergerlebnisse: Wasser, Alpenszenarien, illuminierte Natur, edited by Uta Hassler, Julia Berger, and Kilian Jost, 32–77. Munich: Hirmer.
:::

::: {.biblio}
Kemp, Wolfgang. 1996. Die Räume der Maler: Zur Bilderzählung seit Giotto. München: C.H. Beck.
:::

::: {.biblio}
King, Tiffany Lethabo. 2019. The Black Shoals. Offshore Formations of Black and Native Studies. Durham, London: Duke University Press.
:::

::: {.biblio}
Klastrup, Lisbeth. 2003. “Towards a Poetics of Virtual Worlds—Multi-User Textuality and the Emergence of Story.” PhD diss., IT University of Copenhagen.
:::

::: {.biblio}
———. 2009. “The Worldness of EverQuest: Exploring a 21st Century Fiction.” Game Studies 9 (1). Accessed May 18, 2020. http://gamestudies.org/0901/articles/klastrup.
:::

::: {.biblio}
Klevjer, Rune. 2012. “Enter the Avatar: The Phenomenology of Prosthetic Telepresence in Computer Games.” In The Philosophy of Computer Games, edited by John Richard Sageng, Hallvard Fossheim and Tarjei Mandt Larsen, 17–38. Philosophy of Engineering and Technology 7. Dordrecht, Heidelberg, New York: Springer.
:::

::: {.biblio}
Malpas, Jeff. 2018. “The Interiority of Landscape: Gate, Journey, Horizon.” In Flow: Interior, Landscape, and Architecture in the Era of Liquid Modernity, edited by Penny Sparke, Patricia Brown, Patricia Lara- Betancourt, Gini Lee, and Mark Taylor, 149–58. London, Oxford, New York: Bloomsbury. Accessed October 24, 2019. Pre-print version: https://www.academia. edu/23591898/The\_Interiority\_of\_Land scape\_Gate\_Journey\_Horizon.
:::

::: {.biblio}
Manovich, Lev. 2002. The Language of New Media. Cambridge, London: MIT Press.
:::

::: {.biblio}
Miller, Christopher L. 1993. “The Postidentitarian Predicament in the Footnotes of A Thousand Plateaus: Nomadology, Anthropology, and Authority.” Diacritics 23 (3): 6–35. https://doi.org/10.2307/465398.
:::

::: {.biblio}
Mitchell, Timothy. 1989. “The World as Exhibition.” Comparative Studies in Society and History 31 (2): 217–36.
:::

::: {.biblio}
Mortensen, Torill Elvira, and Kristine Jørgensen. 2020. The Paradox of Transgression in Games. London, New York: Routledge.
:::

::: {.biblio}
Nohr, Rolf F. 2013. “Raumfetischismus. Topografien des Spiels.” Repositorium Medienkulturforschung 3:2–24. Berlin: Avinus. Accessed October 24, 2019. http://repositorium.medienkulturfor schung.de/nohr-2013-raumfetischismus/.
:::

::: {.biblio}
Pallasmaa, Juhani. 2012. The Eye of the Skin: Architecture and the Senses. Chichester: John Wiley.
:::

::: {.biblio}
Pinchbeck, Dan. 2009. “Story as function of gameplay in First Person Shooters and an analysis of FPS diegetic content 1998–2007.” PhD diss., University of Portsmouth. Accessed October 24, 2019. https://researchportal.port.ac.uk/portal/files/6033550/Dan\_Pinchbeck\_PhD\_2009. pdf.
:::

::: {.biblio}
Rauscher, Andreas. 2012. Spielerische Fiktionen: Genrekonzepte in Videospielen. Marburg: Schüren.
:::

::: {.biblio}
Rautzenberg, Markus. 2015. “Caves, Caverns and Dungeons. Für eine speläologische Ästhetik des Computerspiels.” In New Game Plus: Perspektiven der Game Studies; Genres—Künste—Diskurse, edited by Benjamin Beil, Gundolf S. Freyermuth, and Lisa Gotto, 245–66. Bild und Bit 3. Bielefeld: transcript.
:::

::: {.biblio}
Rilke, Rainer Maria. 1986. “Es winkt zu Fühlung fast aus allen Dingen.” In Die Gedichte, edited by Ernst Zinn, 878–79. Frankfurt am Main: Insel-Verlag.
:::

::: {.biblio}
Rotzetter, Francine. 2018. “Nonverbal Guidance Systems: Seamless Player-leading in Openworld Games.” In Games and Rules: Game Mechanics for the Magic Circle, edited by Beat Suter, Mela Kocher, and René Bauer, 169–89. Bielefeld: transcript.
:::

::: {.biblio}
Schneider, Andrew. 2018. “NUBIS: Realtime Volumetric Cloudscapes in a Nutshell.” In Eurographics Conference 2018. Delft, April 16–20, Conference Proceedings. Accessed October 30, 2019. https://www.guerrillagames.com/read/nubis-realtime-volumetriccloudscapes-in-a-nutshell.
:::

::: {.biblio}
Sloterdijk, Peter. 2005. Im Weltinnenraum des Kapitals: für eine philosophische Theorie der Globalisierung. Frankfurt am Main: Suhrkamp.
:::

::: {.biblio}
Smith, Gillian et. al. 2011. “RPG Design Patterns” (Website), last modified June 12. Accessed October 30, 2019. https://rpgpatterns.soe.ucsc.edu/doku. php?id=patterns:diamond\_superstructure.
:::

::: {.biblio}
Strange, C. Carney, and James H. Banning. 2001. Educating by Design: Creating Campus Learning Environments That Work, San Francisco: Jossey-Bass, Wiley.
:::

::: {.biblio}
Woodward, Susan L. 2009. Introduction to Biomes. Westport, London: Greenwood Press.
:::

::: {.biblio}
Zimmermann, Felix, and Christian Huberts. 2019. “From Walking simulator to Ambience action Games: A Philosophical Approach to a Misunderstood Genre.” Press Start 5 (2): 29–50. Accessed November 12, 2019. https://press-start.gla.ac.uk/index.php/press-start/article/view/126.
:::

::: {.biblio}
Zlot, Robert, and Michael Bosse. 2014. “Three-Dimensional Mobile Mapping of Caves.” Journal of Cave and Karst Studies 76 (3): 191–206. https://doi.org/10.4311/2012EX0287.
:::

::: {.biblio}
Zoran, Gabriel. 1984. “Towards a Theory of Space in Narrative.” Poetics Today 5 (2): 309–35.
:::

## Quảng trường, khu chợ, quán rượu: Những không gian tranh chấp trong các thành phố game nhập vai tân trung cổ chơi đơn

*Krista Bonello Rutter Giappone, Daniel Vella*

Tóm tắt Chương này khảo sát các không gian đô thị trong game nhập vai kỳ ảo chơi đơn từ góc độ cách biểu đạt mang đậm màu sắc hoài niệm tân trung cổ của chúng, tập trung vào ý nghĩa của ba địa điểm tiêu biểu thường xuyên xuất hiện—quảng trường, khu chợ và quán rượu—với tư cách là những địa bàn tiềm tàng sự tranh chấp. Các game được chọn để phân tích chuyên sâu bao gồm Baldur’s Gate (Bioware 1998), The Elder Scrolls V: Skyrim (Bethesda Game Studios 2011) và The Witcher 3: Wild Hunt (CD Projekt Red 2015). Chúng tôi xác định ba hướng tiếp cận có liên hệ mật thiết với nhau để đọc giải ý nghĩa của những không gian đô thị tân trung cổ trong các game này. Thứ nhất là yếu tố hoài niệm—chẳng hạn được thể hiện qua việc gợi lên một thế giới được cấu trúc dựa trên sự phân chia nhị nguyên nông thôn–đô thị vốn đã mất đi trong đại đô thị đương đại. Thứ hai là năng lực phê phán của chúng khi đóng vai trò chất vấn các cấu trúc quyền lực đương thời. Điểm thứ ba là việc đóng khung các cấu trúc quyền lực này trong một địa hạt tân trung cổ có thể dẫn đến tâm thế tự mãn, an tâm với khoảng cách của chúng ta đối với các địa hạt “trung cổ” đang được đề cập.

Từ khoá Tân trung cổ, kỳ ảo, game nhập vai, thành phố, hoài niệm, luật pháp, lịch sử

### Dẫn nhập

Chương này tiếp tục khảo sát các không gian đô thị trong game nhập vai (RPG) kỳ ảo chơi đơn xét trên phương diện cách biểu đạt giả lịch sử mang tính hoài niệm của chúng, tập trung vào ý nghĩa của ba địa điểm tiêu biểu xuất hiện lặp đi lặp lại: quảng trường, khu chợ và quán rượu. Những game được lựa chọn để phân tích chuyên sâu trong bài viết này gồm Baldur’s Gate (Bioware 1998), The Elder Scrolls V: Skyrim (Bethesda 2011) và The Witcher 3: Wild Hunt (CD Projekt Red 2015). Các game này được chọn bởi tính điển hình của chúng; ở một mức độ đáng kể, những nhận định mà chúng tôi đưa ra đều có thể khái quát hoá cho cả một thể loại vốn vận hành dựa trên sự quen thuộc với các mô-típ bối cảnh của nó.

Khảo sát này dựa trên nền tảng nhận thức rằng đây là những game được sản xuất và tiêu thụ trong bối cảnh chủ nghĩa tân tự do phương Tây đương đại (Möring and Leino 2016). Trong bối cảnh đó, các địa hạt kỳ ảo của những game này—đặc biệt là cách biểu đạt các không gian đô thị gợi nhớ đến bầu không khí chung, dù không phải các chi tiết lịch sử cụ thể, của thời Trung cổ châu Âu—có thể được xem là những tác phẩm thuộc “chủ nghĩa tân trung cổ kỳ ảo”. Như Umberto Eco gợi ý, điều này vừa khơi dậy một nỗi hoài niệm hậu hiện đại về một quá khứ tưởng tượng, vừa mở ra tiềm năng phê phán xuất phát từ nhận thức rằng “mọi vấn đề của thế giới phương Tây đều nảy sinh từ thời Trung cổ” (1986, 64). Do đó, chủ nghĩa tân trung cổ gợi lên một thời Trung cổ tưởng tượng được chắp ghép từ “những mảnh ghép trung cổ (bản thân chúng cũng được hư cấu)” (Lukes 2014, 3), hơn là một sự tái hiện chính xác về mặt lịch sử; và—như sẽ thấy rõ trong quá trình phân tích của chúng tôi—nó có xu hướng thu nạp những yếu tố đặc trưng cho thời cận đại sớm hơn là thời trung cổ, phản ánh một ranh giới vốn dĩ đã mờ nhoà trong lịch sử.

Kế thừa những quan sát trước đây của chúng tôi về các kiểu tổ chức không gian điển hình của thành phố RPG tân trung cổ (Vella and Bonello Rutter Giappone 2018), chương này khảo sát các địa điểm định hình nên đặc trưng của những thành phố ấy xét trên phương diện tính bất ổn và khả năng thương lượng về mặt chính trị mà mô tả của Eco về chủ nghĩa tân trung cổ đã gợi mở.

### Hoài niệm và thành phố RPG kỳ ảo

Như một điểm khởi đầu, sẽ rất hữu ích khi đặt câu hỏi: trong bối cảnh xã hội tư bản đương đại, trí tưởng tượng tân trung cổ đáp ứng mục đích gì? Với J.R.R. Tolkien, “sự thoát ly vào cổ xưa”—mà chúng ta có thể coi chủ nghĩa tân trung cổ là một ví dụ đặc biệt phổ biến—là một nỗi hoài niệm gắn liền với sự khước từ bối cảnh hiện đại công nghiệp hoá cùng nền công nghệ biến đổi nhanh chóng của nó: “sự lên án, chí ít ẩn tàng ngay trong sự im lặng đơn thuần của văn chương ‘thoát ly’, đối với những thứ mang danh tiến bộ như nhà máy, hay súng máy và bom đạn vốn dường như là những sản phẩm tự nhiên và tất yếu nhất, thậm chí có thể nói là ‘không thể cưỡng lại’, của chúng” (Tolkien 2006, 150). Tất nhiên, “truyện thần tiên” cũng là “sản phẩm” của đời sống hiện đại không kém gì “nhà máy” và “súng máy”—“nó là một phần của căn bệnh cốt lõi trong thời đại ấy” (sđd., 151). Theo Tolkien, điều ẩn tàng trong “truyện thần tiên” không chỉ đơn thuần là chủ nghĩa thoát ly giúp hiện tại trở nên dễ chịu hơn, mà còn là một sự phê phán đối với hiện trạng.

Không cần phải nói, bối cảnh RPG kỳ ảo truyền thống không phải là một cuộc thoát ly vào cõi mộng ảo lơ lửng tách rời hoàn toàn khỏi thời điểm đương đại. Có một tính điển hình nhất định trong viễn cảnh đời sống được trình hiện tại các thành phố đa dạng mà người chơi bắt gặp trong những game bàn đến ở đây; viễn cảnh ấy xuất phát từ những giả định về quá khứ tiền công nghiệp của chính chúng ta cũng như trải nghiệm sống của chính chúng ta về đô thị, được khúc xạ qua tính khuôn mẫu thể loại của dòng kỳ ảo và tái cấu trúc sao cho phù hợp với một thế giới hư cấu. Tuy vậy, một khát khao hoài niệm nào đó vẫn còn vương vấn, gợi lên khả năng về một sự tương hợp nhất định giữa “quá khứ” và “kỳ ảo”. Cùng với Linda Hutcheon (2000, 195), chúng tôi hiểu hoài niệm hiếm khi gợi lại “quá khứ như đã thực sự trải qua [mà đúng hơn là] quá khứ như được tưởng tượng”.^1^

Chúng tôi xác định ba hướng tiếp cận có liên hệ mật thiết với nhau để đọc giải ý nghĩa của các không gian đô thị tân trung cổ trong những game này. Hướng thứ nhất là nỗi khao khát—vốn cố hữu trong một hình dung tưởng tượng về quá khứ—đối với một lý tưởng được cho là đã đánh mất, điều mà Svetlana Boym gọi là “hoài niệm phục nguyên” (2001, xviiii). Điều này chẳng hạn được thể hiện qua việc gợi lên một thế giới được cấu trúc dựa trên sự phân chia nhị nguyên nông thôn–đô thị vốn đã mất đi trong đại đô thị đương đại (Lefebvre 2003, 11), khiến cho các không gian nông thôn trong game trở thành địa bàn cho kiểu hoài niệm đồng nội (Martin 2011). Cơ chế vận hành của dạng hoài niệm này có thể được nhận diện qua mong muốn—có thực hay được giả định—từ phía người chơi trong việc trải nghiệm cảm giác cư ngụ bên trong các địa hạt kỳ ảo của game, cảm giác “đang ở đó” thông qua một quá trình nhận thức mang tính hoà nhập (Calleja 2011, 169).

Hướng thứ hai là năng lực phê phán của những không gian tân trung cổ tưởng tượng này khi đóng vai trò chất vấn các cấu trúc quyền lực về pháp lý, chính trị, tôn giáo và tài chính. Ở đây, chúng tôi vận dụng mô tả của Boym về “hoài niệm phản tư”—khác với hoài niệm phục nguyên, nó không tìm kiếm một sự quay trở lại thực sự, mà thay vào đó “nuôi dưỡng chính mình trong [...] bản thân nỗi khao khát ấy” (2001, xviii). Do vậy, về bản chất nó mang tính quan hệ hơn là tuyệt đối, kết nối cái “bây giờ” với cái “ngày ấy”, cái “ở đây” với cái “ở kia”—trong trường hợp này, “ngày ấy” là điều được tưởng tượng (và khao khát) ở hiện tại, còn “bây giờ” được nhìn qua lăng kính của ngày ấy. Với Boym, hoài niệm phản tư cho thấy rằng “nỗi khao khát và tư duy phê phán không hề đối lập nhau”. Người ta cư ngụ trong nhiều không gian và thời gian cùng một lúc, sao cho mỗi bối cảnh đều soi chiếu và bình luận một cách đầy tính chơi đùa lên (các) bối cảnh kia (sđd., 50). Theo nghĩa này, hiện tượng học của việc chơi game kỹ thuật số có thể coi là khiến loại hình này trở thành một phương tiện lý tưởng cho trải nghiệm hoài niệm phản tư của Boym. Nhờ vào “cấu trúc góc nhìn kép của sự nhập cuộc vào trò chơi” (Vella 2015, 55), người chơi, ngay trong khoảnh khắc chơi, vừa chiếm giữ một lập trường bên trong lại vừa đứng bên ngoài thế giới game—hệt như cách hoài niệm mang lại một “bức ảnh phơi sáng kép” (Boym 2001, xiv). Do đó, người chơi luôn vừa hoà nhập vào thế giới game vừa giữ khoảng cách với nó. Trải nghiệm chơi một game điện tử làm nổi bật mối quan hệ giữa nhiều thời-không, cũng như tiềm năng phê phán vốn nằm ngay trong khoảng cách cấu trúc nên mối quan hệ ấy.

Tuy nhiên, để cân nhắc thêm giới hạn của tiềm năng phê phán này, hướng thứ ba cần lưu ý là việc đóng khung những cấu trúc quyền lực ấy trong một địa hạt tân trung cổ có thể không dẫn đến sự phê phán thời điểm đương đại, mà ngược lại, tạo ra cảm giác an tâm tự mãn trước khoảng cách cũng như sự ưu việt được mặc định của chúng ta so với những địa hạt đó—đồng thời cho phép chúng ta tận hưởng chuyến ghé thăm với tư cách một “du khách” trong thế giới ấy (Murray 1997, 106–12).

### Quảng trường

Trong các thành phố tân trung cổ mà chúng ta bắt gặp, quảng trường theo nghĩa đen giữ một chức năng trung tâm: nó là trái tim và tiêu điểm của thành phố. Với tư cách đó, nó mang đến lời hứa hẹn về một không gian cộng đồng, kiểu không gian mà David Harvey nhận thấy có một nỗi khao khát hoài niệm hướng về:

> Tính trung tâm truyền thống của thành phố đã bị phá huỷ. Nhưng vẫn tồn tại một thôi thúc và nỗi khao khát phục hồi nó, liên tục trỗi dậy để tạo ra những hệ quả chính trị sâu rộng [...]. Bằng cách nào khác và ở đâu khác nữa chúng ta có thể tụ họp lại để cất lên tiếng kêu và yêu sách chung của mình? (Harvey 2012, xvii).

Quảng trường—nơi các con phố với tư cách là những lối đi lại hội tụ—quy tụ những tiếng nói, tầng lớp xã hội, sắc tộc và lợi ích khác biệt cấu thành nên kết cấu đô thị: “quảng trường thực hiện chức năng tụ họp của khu định cư. Nó đại diện cho ý nghĩa của việc cùng nhau tụ hội” (Norberg-Schulz 1985, 61). Theo nghĩa ấy, nỗi hoài niệm về quảng trường, ở một cấp độ nào đó, đại diện cho nỗi hoài niệm về một nguyên lý tổ chức rõ ràng hơn—một điểm tựa để tập hợp xung quanh hoặc đứng lên chống lại, qua đó mở ra khả năng phản kháng.

Tuy nhiên, thông thường, quảng trường đồng thời cũng là nơi luật pháp và chính quyền trung ương khẳng định sự hiện diện và phô trương quyền lực một cách ngoạn mục—các quảng trường thường được định hình bởi “một hoặc nhiều công trình công cộng chiếm ưu thế” nhằm củng cố vị thế trung tâm của chúng (Norberg-Schulz 1985, 59–60).^2^ Trong cảnh quan đô thị tân trung cổ, các quảng trường thường đặt một đoạn đầu đài hoặc bục hành hình công khai ở vị trí nổi bật—gợi lên một cách thực thi quyền uy tàn bạo hơn (» Hình 1). Rất đáng chú ý là ngay khi nhiệm vụ chính của The Witcher 3: Wild Hunt dẫn người chơi đến thành phố lớn nhất trong game, Novigrad, người chơi lập tức được điều hướng tới Hierarch Square, quảng trường quan trọng nhất của thành phố. Trật tự bá quyền thống trị của thành phố hiện ra trọn vẹn: nhân vật người chơi Geralt chứng kiến các Witch Hunters tiến hành thiêu sống công khai các pháp sư, đại diện cho quyền lực tôn giáo và—do mối liên kết chặt chẽ giữa họ với Vua Radovid—cả quyền lực chính trị. Quyền lực không chỉ được khắc ghi lên kiến trúc xung quanh mà còn trực tiếp lên thân xác của kẻ bị kết án (xem Foucault 1977, 3–31), trong “nghi lễ giá treo cổ” mang tính thiết lập quyền lực (Lawson 1988, 148). Chức năng này của quảng trường cũng có thể thấy trong Hình 1, nơi “những cuốn sách dị giáo” bị gom lại và thiêu huỷ ngay tại Hierarch Square.

Thế nhưng, quảng trường cũng chính là nơi Geralt được giới thiệu với những tên trộm thuộc thế giới ngầm do King of Beggars đứng đầu, đại diện cho các không gian phản kháng bí mật. Điều này chẳng có gì đáng ngạc nhiên: chân đoạn đầu đài—như Michel Foucault chỉ ra (1977, 53–62)—cũng là địa điểm để bất đồng chính kiến công khai cất tiếng và phô bày, ngay cả khi nó cung cấp sân khấu cho màn trình diễn quyền lực chính thống.^3^

*Hình 1. Giàn hoả thiêu sách cấm được bày ra công khai, kêu gọi sự chung tay của cộng đồng (“hãy giao nộp sách dị giáo!”) nhằm củng cố quyền lực tôn giáo (và chính trị) hiện hành tại Hierarch Square, trong The Witcher 3: Wild Hunt.*

![](img/cap-16.jpg)

Điều thú vị là các vụ hành quyết đôi khi còn đóng vai trò như những cột mốc ranh giới đáng chú ý, một kiểu nghi thức nhập môn vào “luật pháp” của các thành phố với tư cách trung tâm văn minh.^4^ Cũng giống như việc Geralt được dẫn đến Hierarch Square để chứng kiến các vụ hoả thiêu, màn mở đầu của The Elder Scrolls V: Skyrim cho thấy nhân vật người chơi bị giải đến thớt hành hình ở thị trấn Helgen.^5^ Sau đó, khi bước vào Solitude, thủ phủ của vùng Haafingar Hold trong thế giới game, một vụ hành quyết phiến quân sẽ lập tức được kích hoạt. Quest for Infamy (Infamous Quests 2014)—một bản nhại đầy trìu mến của Quest for Glory (Sierra On-Line 1989)—cũng đưa ra lời mời đi xem một vụ hành quyết tại Volksville Square ngay khi người chơi đặt chân vào thành phố (» Hình 2). Các sự kiện sẽ không thể tiếp diễn cho đến khi người chơi đi tới địa điểm được chỉ định. Bằng cách đó, người chơi bị buộc phải tham gia vào “cảnh tượng đoạn đầu đài”, theo cách gọi của Foucault (1977, 32–72).

Bằng cách đẩy người chơi vào vị trí nhân chứng bắt buộc, như trong Hình 2, cảnh tượng ấy dường như vắt kiệt một sự thừa nhận ngầm và sự chấp thuận hoặc xác nhận đối với các ranh giới của trật tự xã hội. Jacques Derrida chỉ ra: “Cả cảnh tượng lẫn khán giả đều là điều bắt buộc. Nhà nước, thành bang, toàn bộ nền chính trị, cộng đồng đồng bào [...] phải hiện diện và làm chứng, phải công khai xác chứng rằng cái chết đã được thi hành hoặc giáng xuống, phải tận mắt nhìn kẻ bị kết án chết đi” (2014, 2). Bạo lực được hợp thức hoá bởi chính những người đứng ra làm chứng; đồng thời, bộ máy quyền lực tự khẳng định mình một cách thái quá và phơi bày bản thân rõ rệt nhất—và kết quả là, cũng dễ bị tranh chấp nhất. Khó có thể đánh giá thấp tầm quan trọng của hành vi chứng kiến bị triệu gọi này—nó vừa mời gọi lại vừa khoanh vùng khả năng bất đồng chính kiến. Cảnh hành quyết tại Solitude trong The Elder Scrolls V: Skyrim chứng tỏ sự hiện diện của những mạch ngầm bất mãn và phản đối âm ỉ—không chỉ ở bản thân kẻ bị kết án mà còn qua những phản ứng của các NPC mà người chơi tình cờ nghe được trước hình phạt. Ngay cả NPC Đội trưởng Aldis, chính người đại diện cho quyền lực chính thống, cũng bày tỏ sự tiếc nuối. Bởi các “đoạn phim cắt cảnh” nói chung không tước đoạt quyền chủ động (agency) của người chơi trong The Elder Scrolls V: Skyrim, người chơi có thể can thiệp để ngăn chặn vụ hành quyết này và giải cứu tử tù Roggvir. Tuy nhiên, các đoạn hội thoại và diễn biến xung quanh vẫn cứ tiếp diễn y như thể vụ hành quyết đã xảy ra. Hơn nữa, Roggvir được lập trình để phải chết, và dù thế nào nhân vật này cũng sẽ chết—thậm chí chết mà chẳng rõ lý do dù đám lính gác và đao phủ đã bị hạ gục. Như vậy, người ta có thể “bẻ lái” tiến trình công lý, nhưng chẳng mang lại hiệu quả thực chất nào—cũng giống như những cuộc xô xát quanh đoạn đầu đài có thể phô diễn sự phản kháng chống lại nhà cầm quyền, nhưng rồi vẫn bị kiềm chế. Có thể cho rằng, việc hệ thống của game không duy trì các hệ quả từ sự can thiệp này càng làm nổi bật tính cứng nhắc của chính các cấu trúc quyền lực trong game cũng như những giới hạn mà chúng áp đặt lên người chơi.^6^

Trong tình huống này cũng như những tình huống khác, nhân vật người chơi nhìn chung được định vị ở thế không hoàn toàn đồng thuận với luật pháp—tối thiểu là sở hữu một mức độ tự chủ (hàm ẩn) nhất định. Tuy nhiên, để có thể đi lại trong thành phố, ngay cả nhân vật người chơi cũng phải phục tùng luật pháp. Chẳng hạn, bị phát hiện ăn trộm sẽ khiến lính gác trở nên thù địch trong cả ba game. Gợi ý rằng một người có thể chịu sự chi phối của luật pháp, buộc phải chấp nhận uy quyền của nó, nhưng lại không đồng nhất bản thân với nó được suy ngẫm trong cả The Witcher 3: Wild Hunt lẫn The Elder Scrolls V: Skyrim. Trong game sau, rốt cuộc người chơi có thể chọn đứng về phía quân nổi dậy, lật đổ quyền lực Đế chế. Trong Baldur’s Gate cũng vậy, người chơi có thể gia nhập Thieves’ Guild và lẩn tránh Flaming Fist trong các nhiệm vụ của Thieves’ Guild, cũng như bị “truy nã” trong một

*Hình 2. Triệu gọi nhân chứng, trong Quest for Infamy.*

![](img/cap-17.jpg)

phần ngắn của nhiệm vụ chính (danh tiếng quá thấp cũng sẽ khiến nhóm của người chơi bị luật pháp “truy nã”).

Vậy nên, bất chấp gợi ý về khả năng phản kháng vốn cố hữu trong tính cộng đồng đầy hoài niệm của quảng trường, sự tàn bạo được phô bày lại gợi nhắc về một thời đại mà “logic của hình phạt mang tính răn đe thị chúng” (Hindle 2002, 121) là nền tảng của việc thực thi pháp luật. Những trường hợp như vậy mang lại sự an ủi cho khác biệt không thể dung hoà vốn vẫn ngăn cách chúng ta với viễn cảnh tân trung cổ.^7^ Trong khi cả Derrida lẫn Foucault đều tìm cách chất vấn ý niệm về “tiến bộ” này, các game ấy dường như lại trao một phần thưởng mang tính đền bù—thông qua lời nhắc nhở về một thời đại có vẻ tàn bạo hơn—cho việc chúng ta không được sống trong viễn cảnh thơ mộng của một thế giới tân trung cổ: một sự chấp nhận đầy dễ chịu đối với khoảng cách ấy.

Điều này gợi lên một mạch nguồn khác của “chủ nghĩa tân trung cổ”, vốn viện đến một “Kẻ Khác” hèn mạt và tàn bạo mà khi đặt đối chiếu với nó, “bá quyền phương Tây đương đại” dường như nổi lên như một lẽ chính đáng, “luôn luôn đúng” (Lukes 2014, 4). Các game thương lượng giữa hai dòng chủ nghĩa tân trung cổ mà Daniel Lukes xác định, vốn tương ứng một phần với hai cách cảm nhận đối lập kiểu tân trung cổ về thời trung cổ lịch sử: một mặt là “thời đại của nhiều cuộc phục hưng và canh tân”, mặt khác là một “quá khứ tăm tối và hỗn loạn” (Çetiner-Öktem 2009, 52).

### Khu chợ

Khu chợ tân trung cổ gợi nhớ đến viễn kiến kiểu Bakhtin về sức sống mang tính dân chủ hoá, gắn liền với khu chợ như một trung tâm cho sự tham gia tập thể và hoà trộn trong đời sống xã hội của thành phố (1984). Quả thực, khu chợ thường không tách bạch rõ ràng với quảng trường, dù (các) địa điểm này có thể được phân biệt về mặt chức năng. Giống như quán rượu, khu chợ có xu hướng trở thành nơi diễn ra các hoạt động giải trí và biểu diễn. Waukeen’s Promenade trong Baldur’s Gate 2: Shadows of Amn (BioWare 2000) có cả một rạp xiếc. Trong chương DLC The Witcher 3: Wild Hunt—Blood and Wine (CD Projekt Red 2016), một khi Geralt hoàn thành nhiệm vụ phụ Of Shears and a Witcher, người chơi sẽ bắt gặp nhà thơ giao nhiệm vụ Le Papillon tại khu chợ của Beauclair đang lớn tiếng ngâm vịnh những chiến công của Geralt trước đám đông. Một lần nữa, kết cục của nhiệm vụ phụ A Portrait of the Witcher as an Old Man là bức chân dung nhân vật người chơi được trưng bày trước dòng người đông đúc nơi khu chợ.^8^ Như Bakhtin gợi ý, “lễ hội nơi khu chợ” đã “đối lập với [...] trật tự và hệ tư tưởng hiện hành bất biến, đồng thời nhấn mạnh yếu tố thay đổi và đổi mới” (sđd., 81). Điều này một lần nữa minh chứng cho nỗi hoài niệm về một thời đại đối lập với tính đồng nhất đơn thanh của siêu thị tư bản hậu kỳ (Alexander et al. 1977, 247).

Tuy nhiên, bất chấp khoảng không gian đa dạng vốn được ca ngợi, các khu chợ ở những game này vẫn cho thấy nhiều điểm tương đồng ổn định hơn là khác biệt—cả về mặt thị giác lẫn cách vận hành. Nhân vật người chơi nhiều khả năng sẽ tìm đến và thường xuyên quay lại khu chợ để đổi chiến lợi phẩm lấy trang bị mới. Tại chợ thành phố, người ta có thể bắt gặp mật độ thương nhân chuyên biệt cao hơn so với các ngôi làng nơi tỉnh lẻ.

Khu chợ đặt ra một thách thức mang đậm tính tư bản đối với sự ổn định. Trong các game này, khu chợ đảm nhiệm một chức năng kép. Nó là đầu mối kết nối nhân vật người chơi vào hệ thống tiền tệ và trao đổi đặc trưng của thương mại; do đó, nó gợi lên những giao dịch của thị trường tư bản mà bản thân game cũng là một sản phẩm trong đó. Ta có thể nhớ lại cách Lukes mô tả chủ nghĩa tân trung cổ như “thế giới toàn thể nơi mọi thứ đều khác lạ đến sửng sốt nhưng đồng thời lại quen thuộc một cách kỳ quái” (2014, 5). Người chơi vốn đã nắm rõ các quy tắc chi phối những cuộc trao đổi ấy và áp dụng cùng một lô-gíc trong cả hai bối cảnh. Đồng thời, người ta cũng có thể tìm thấy những phương thức “ngầm” để lách khỏi hệ thống tư bản này. Chẳng hạn, các Thieves’ Guild trong The Elder Scrolls V: Skyrim và Baldur’s Gate cung cấp một mạng lưới thay thế—một lối thoát khỏi những quy tắc trao đổi thông thường, thông qua mạng lưới tiêu thụ đồ gian của riêng họ, cùng hành vi móc túi hay trộm cắp.

Có thể lập luận rằng điều chúng ta bắt gặp trong những game này là hình dung về một thành phố đang ở ngưỡng chuyển mình từ phong kiến sang tư bản—một cấu trúc gần với thời “cận đại sơ kỳ”, nơi quyền lực chính trị và quyền lực kinh tế không còn hoàn toàn trùng khớp, và nơi thương mại, các cơ sở kinh doanh nhỏ lẻ cùng một thị trường đang chớm nở nổi lên như những trung tâm quyền uy và sức mạnh kinh tế cạnh tranh bên cạnh các thiết chế truyền thống thuộc một cấu trúc nguyên khối hơn (xem Higgins 1997, 81). Những thiết chế truyền thống ấy được biểu hiện trực quan qua vẻ uy nghi của một số công trình kiến trúc như muốn báo hiệu sự ổn định, trong khi các cửa hiệu và sạp chợ mọc lên dày đặc xung quanh—nơi nhà nước hiện ra “không phải như một tổng thể tĩnh tại [...] mà đa dạng và biến đổi, là địa điểm của những mâu thuẫn sâu sắc” (Sinfield 1985, 265).

Dù khu chợ—cùng tiềm năng lật đổ mang tính lễ hội hoá trang (carnivalesque) của nó—thường được giới hạn trong một không gian xác định—Waukeen’s Promenade trong Baldur’s Gate 2 được bao tường rõ rệt, còn khu chợ của thành phố Riften trong The Elder Scrolls V: Skyrim được bao bọc bởi các công trình kiến trúc xung quanh—ở một số game, ranh giới phân định này lại kém rạch ròi hơn. Lô-gíc của thị trường đôi khi được thấy đã thâm nhập sang những lĩnh vực khác. Thương mại là nhân tố quyết định then chốt trong việc tổ chức các quan hệ quyền lực ở Baldur’s Gate—không chỉ bên trong thành phố chính (nơi khu chợ tương đối phân tán dưới dạng các cửa hàng rải rác) mà cả trong mạng lưới quan hệ giữa các thị trấn và thành phố khắp thế giới game—thể hiện qua tuyến nhiệm vụ chính xoay quanh những hoạt động thương mại thâu tóm quyền lực đầy ám muội của Iron Throne dưới trướng Sarevok.

Về mặt lịch sử, quyền lực kinh tế đan xen chặt chẽ với các dạng quyền lực khác, chẳng hạn như sự phô diễn sức mạnh quân sự hay pháp lý: “Tường thành hiển nhiên có chức năng quân sự. [...] Nhưng tường thành còn có những chức năng khác nữa, bởi hệ thống công sự được dựng lên phần lớn nhằm trao cho giới chức thành phố một mức độ kiểm soát đối với dòng chảy hàng hoá và con người ra vào cộng đồng của họ” (Friedrichs 1995, 22). Tại Anh, quyền tổ chức chợ của một thị trấn phụ thuộc vào việc nơi đó có dựng gông cùm bêu riếu tại khu chợ hay không (Andrews 1896, 202).^9^ Friedrich Nietzsche nhấn mạnh mối liên hệ mật thiết giữa luật hình sự và thương mại—cho rằng chính luật thương mại đã đặt ra khuôn mẫu (2012; xem thêm Derrida 2014, 153–54). Ta thấy ý niệm này được phản ánh trong Baldur’s Gate, nơi Flaming Fist Headquarters—về bản chất là một lực lượng cảnh sát tư nhân hoá gồm toàn lính đánh thuê—toạ lạc trong cùng một khu phố (South West) với Merchants’ League Estate.

### Quán rượu

Địa điểm đô thị thứ ba chúng tôi bàn đến ở đây—quán rượu—là không gian nơi các thế lực cạnh tranh giữa quyền uy truyền thống có tôn ti trật tự và thị trường gặp gỡ nhau trong bầu không khí hội hè thân mật hoặc đôi khi là những cuộc ẩu đả. Quả thực, nếu quảng trường đôi lúc dàn dựng xung đột giữa các trung tâm quyền lực khác nhau, thì trong quán rượu, chúng dường như “hoà thuận” với nhau ít va chạm hơn. Các quan hệ quyền lực trong quán rượu nhìn chung có vẻ dễ thương lượng hơn—thậm chí mang tính bình đẳng theo chiều ngang. Trên thực tế, quán rượu là những vùng đệm chịu sự chi phối của một trật tự khác—nơi kẻ phạm pháp và công dân tuân thủ pháp luật đều được tiếp đón ngang nhau: “quán bia gần như đặt ra một thách thức mang tính thiết chế đối với tham vọng của chính quyền về một xã hội trật tự quy củ” (Sharpe 1977, 102). Chẳng hạn, trong Baldur’s Gate, lực lượng Flaming Fist dưới quyền NPC Officer Vai đặt đại bản doanh tại quán rượu Jovial Juggler ở Beregost, trả tiền thưởng cho da đầu của bọn cướp. Đồng thời, trong các game đang xét, sự nới lỏng các quy tắc ứng xử xã hội còn mở rộng sang phạm vi những hành vi mà người chơi được phép thực hiện. Trong khi đánh nhau trong địa phận thành phố ở The Elder Scrolls V: Skyrim thường sẽ bị lính canh thành phố trách phạt, thì ẩu đả tay đôi lại được cho phép ở một số quán rượu. Baldur’s Gate 2 thậm chí còn đi xa đến mức có cả những “hố đấu” (fighting pits).

Đây thường là nơi nghỉ ngơi và hồi phục, nơi người chơi lui về khi cạn máu—cho phép một khoảng lặng tạm thời giữa tiến trình của nhiệm vụ (quest). Chẳng hạn, nghỉ ngơi trong Baldur’s Gate là một trong những cách chính để hồi lại sinh lực đã mất, trong khi ở The Elder Scrolls V: Skyrim, nghỉ tại quán trọ mang lại trạng thái “Well Rested”, giúp tăng điểm kinh nghiệm. Khi viết về hình tượng quán rượu kịch tính nổi tiếng bậc nhất trong Henry IV, Parts 1 and 2 của William Shakespeare—những vở kịch vốn đầy rẫy chiến tranh và bạo lực—Marjorie Garber lưu ý mối liên hệ của quán rượu với “tính phi thời gian”, “khoái lạc” và “hỗn loạn”, hàm chứa cảm giác vô hại không hệ lụy, đối lập với guồng quay nghiệt ngã của lịch sử xét về “ý thức thời gian” (2004, 325). Quán rượu là không gian nơi nhịp độ có thể khác biệt—đó cũng là nơi người ta thường có thể chiêu mộ bạn đồng hành mới, nghe hát rong, chơi các mini-game (như Gwent trong The Witcher 3: Wild Hunt), nghe tin đồn, nhận nhiệm vụ và tham gia thử thách ẩu đả. Điều này gợi lên một không gian tự do của sự chơi, nơi dung chứa tính linh hoạt: “Trong văn hoá đại chúng thời cận đại sơ kỳ cũng có yếu tố vui chơi (ludic), được biểu đạt qua nhiều hình thức vượt rào, đảo ngược trật tự xã hội và phóng túng” (Bristol 1997, 234). Tuy nhiên, cũng giống như ở khu chợ, sự tự do này lại được kiến tạo và nâng đỡ bởi một hệ thống giao dịch thương mại—chẳng hạn, tin đồn không hề được chủ quán trọ và chủ quán rượu trong Baldur’s Gate tiết lộ miễn phí mà được trao đổi theo cơ chế mua bán—nơi người chơi có thể mua những thức uống đắt tiền hơn để tăng cơ hội nhận được thông tin mở ra một nhiệm vụ phụ.

Quán rượu thường mang tính địa phương cao hơn và gắn bó mật thiết với từng khu phố, khiến nó trông như chốn nương náu của xóm giềng, vừa gắn kết cộng đồng vừa chào đón khách lữ hành ghé qua—kiểu địa điểm có khả năng khơi gợi cảm giác thuộc về đầy hoài niệm và ấm áp. Tuy nhiên, khía cạnh mang tính địa phương này cũng làm nổi bật các phân biệt xã hội, chẳng hạn như phân hoá kinh tế–xã hội. Tại Novigrad trong The Witcher 3: Wild Hunt chẳng hạn, sự tương phản giữa khu thượng lưu phía tây Gildorf và khu ổ chuột phía đông thành phố mang tên The Bits—vốn bị Gildorf che khuất theo đúng nghĩa đen—được hiện thân qua sự đối lập giữa vẻ xa hoa phô trương của quán rượu kiêm nhà thổ Passiflora với quán trọ tồi tàn, mờ ám Nowhere Inn.^10^ Tương tự, quán Copper Coronet đầy tai tiếng ở khu Docks của Athkatla khác biệt rõ rệt so với Mithrest Inn tại Waukeen Promenade trong Baldur’s Gate 2. Những ví dụ này cũng cho thấy việc san phẳng trật tự xã hội mà ta đã xem xét ở trên như một đặc trưng của quán rượu vẫn có những giới hạn nhất định.

### Kết luận

Ba địa điểm mà chúng tôi vừa xem xét—quảng trường, khu chợ và quán rượu—là những không gian điển hình của thành phố trong game nhập vai (RPG) giả tưởng. Dù chúng tôi không đi sâu phân tích ở đây, thiết kế của Val Royeaux, kinh đô Đế chế Orlesian trong Dragon Age: Inquisition, thể hiện tính điển hình này một cách cô đọng (» Hình 3). Thành phố được tinh giản xuống còn những yếu tố được chọn làm cốt lõi—quảng trường chợ nằm ở trung tâm, và các biểu tượng quyền lực chính thống được lồng ghép vào đó; tầm quan trọng về chính trị và thương mại của nó trong thế giới này

được đánh dấu, chẳng hạn, bằng các tấm bia trên tượng đài hướng tới du khách và khách tham quan—gợi mở ngay trong thế giới truyện về vị thế của nơi đây như một chốn giao thương và du lịch văn hoá, đồng thời bổ sung bối cảnh truyền thuyết (lore) cho người chơi. Giá treo cổ sừng sững giữa quảng trường chợ, và là chi tiết trung tâm trong một nhiệm vụ đồng hành về sau, nơi thẩm quyền xét xử của nhân vật người chơi (trực tiếp đóng vai quan toà trong Inquisition) cạnh tranh công khai với thẩm quyền chính thống. Khu chợ vươn những xúc tu của nó ra chi phối các khu vực khác của thành phố. Các quán cà phê/quán rượu được đặt nổi bật ở tiền cảnh thị giác.^11^

*Hình 3. Quảng trường chợ Val Royeaux trong Dragon Age: Inquisition.*

![](img/cap-18.jpg)

Ba địa điểm này đại diện cho những cấu hình khác nhau và cạnh tranh nhau của các quan hệ quyền lực chi phối không gian xã hội trong trí tưởng tượng tân trung cổ. Bằng cách lần theo những quan hệ quyền lực ấy, chúng ta có thể nhận diện các sắp đặt đối trọng giữa một bên là những cấu trúc quyền lực phong kiến tập quyền thời Trung cổ, và bên kia là các thế lực đang trỗi dậy của tư bản và thị trường.

Nhân vật người chơi thực sự là một chủ thể tham dự vào các quan hệ quyền lực này—được đặt vào vị trí chứng nhân cho các vụ hành quyết tại Hierarch Square trong The Witcher 3: Wild Hunt, tham gia các giao dịch ngoài chợ, so tài trong những cuộc ẩu đả quán rượu ở The Elder Scrolls V: Skyrim, vân vân. Đồng thời, dù những không gian này có thể đại diện cho nỗi hoài niệm về các không gian và đời sống cộng đồng, nhân vật người chơi gần như tất yếu vẫn là một kẻ ngoại cuộc (Vella and Bonello Rutter Giappone 2018). Điều này phản ánh chính vị thế của người chơi như một khách viếng thăm—tham dự vào thế giới game nhưng không thuộc về nó. Chính sự tồn tại kép này tương thích với tính nhị nguyên nội tại mà Boym nhận diện trong hoài niệm phản tư (reflective nostalgia): người chơi được thu nạp như một người tham dự vào các lãnh địa tân trung cổ của game, nhưng đồng thời cũng có khả năng chiêm nghiệm chúng từ bên ngoài.

Những không gian được xem xét ở đây, chính bởi chúng đầy tính tranh chấp và do đó vốn đã sẵn sàng dung chứa tính dị biệt trong một nơi gặp gỡ tập thể, cũng là nơi nhân vật người chơi trong vai một “kẻ lạ mặt” có thể cảm thấy tự nhiên như ở nhà nhất—sự hiếu khách của quán rượu, cuộc trao đổi văn hoá và hàng hoá ngoài khu chợ, cùng những tụ họp trên quảng trường. Nhờ vậy, người chơi “du khách” được dự phần vào chiều kích tham dự của đời sống đô thị vốn được khao khát trong hoài niệm.

Điều này cũng chỉ ra một nghịch lý định khung mối quan hệ liên bối cảnh: trí tưởng tượng đầy hoài niệm ấy—được Tolkien định hình như một liều thuốc giải (mang lại cả lối thoát ly lẫn khả năng phê phán hoặc bất đồng) đối với tính hiện đại (và ta có thể bổ sung thêm, cả tính hậu hiện đại)—bản thân nó lại được trung giới và tạo điều kiện bởi các tiến bộ công nghệ, và tất nhiên, bởi hệ thống tư bản, sản xuất công nghiệp cùng các thực hành lao động vốn gắn chặt với, và làm nên, các công nghệ cũng như quy trình sản xuất của ngành phát triển game thương mại. Khoảng cách hoài niệm được tạo ra có thể khiến chúng ta trở thành những người tiêu dùng ngoan ngoãn của một giấc mơ quá khứ bị hàng hoá hoá (một giấc mơ tái dàn dựng bước chuyển “lịch sử” sang các điều kiện kinh tế và xã hội của chủ nghĩa tư bản), và (thường là cùng lúc đó) thôi thúc chúng ta phê phán hiện tại bằng cách suy ngẫm về những gì dường như đã mất—trớ trêu thay, lại thông qua chính việc tiêu thụ các sản phẩm và tham gia vào các thực hành văn hoá, công nghệ của thời khắc tân tự do đương đại mà chúng ta đang nằm trong đó.

**Chú thích**

1. Về các khái niệm “tính chân thực” và “độ chính xác” trong bối cảnh một quá khứ được dàn dựng trong game máy tính, xem chương của Felix Zimmermann trong tập sách này.

2. Điều Derrida gọi là nền tảng “thần học–chính trị” của luật hình sự (2014, 4) có đối trọng của nó trong động lực học đô thị—các khía cạnh “chuyên chế và [...] thần thánh” (Mumford 1961, 60), mà Lewis Mumford nhìn nhận như một thế cân bằng giữa tự do và kiểm soát, định hình thành sự phân bổ quyền lực giữa lâu đài, đền thờ, cộng đồng địa phương và khu chợ với tư cách các trung tâm tổ chức.

3. V.A.C. Gatrell, khi viết về lịch sử hình phạt giai đoạn sau tại Anh (thế kỷ XVIII đến XIX—một thời kỳ chuyển giao khác, bề ngoài hướng tới “cải cách”), xác định chính tính phức tạp bất ổn và không thể kiềm chế trong phản ứng của đám đông là nguyên nhân chủ yếu khiến các vụ hành quyết bị rút khỏi tầm mắt/không gian công cộng và dời vào “sau những bức tường nhà tù” (1994, viii, 608–10). Quảng trường Place de Grève có thật ngoài đời ở Paris vừa là nơi diễn ra các vụ hành quyết đầy ngoạn mục, như vụ hành quyết Damiens (sự kiện Foucault dùng để mở đầu cuốn Discipline and Punish (1977)), vừa là địa điểm phản kháng và biểu tình (do đó “grève” trở thành từ tiếng Pháp chỉ “đình công” như một hành động tập thể). Các không gian hành quyết thường là nơi đám đông tụ tập, kéo theo cả những kẻ kiếm sống nhờ đám đông—trớ trêu thay, bao gồm cả bọn móc túi và cắt hầu bao (Cockburn 1977, 64).

4. Tường thành và quảng trường hội tụ thành những địa điểm tranh chấp quyền lực hiện hữu rõ rệt—các màn phô diễn “công lý” xử nhanh được đặt ngay tại các cửa ngõ vào Novigrad, cũng như tại quảng trường chính của thành phố. Điều này có đối trọng trong lịch sử—chẳng hạn ở Malta thời cận đại sơ kỳ, thi thể bị chặt xẻ của tử tù thường được phơi dọc tường thành sau khi hành quyết (Zammit 2016, 107). Cổng thành, cầu và các mốc ranh giới khác cũng là những nơi trưng bày tương tự ở Anh (xem Laurence 1960, 35).

5. Thực vậy, việc (các) nhân vật người chơi trong game nhập vai trên máy tính mở đầu với thân phận tù nhân hoặc đang đối mặt với hình phạt là một mô-típ đã định hình vững chắc. Những game áp dụng cách tiếp cận này gồm có: Gothic (Piranha Bytes 2001), The Elder Scrolls IV: Oblivion (Bethesda Game Studios 2006), Two Worlds II (Reality Pump 2010), Dark Souls (From Software 2011), The Witcher 2: Assassins of Kings (CD Projekt Red 2011), The Elder Scrolls V: Skyrim, Legend of Grimrock (Almost Human 2012) và Dragon Age: Inquisition (BioWare 2014). Cách mở đầu này tạo ra một tình huống mà người chơi phải xoay xở trong một môi trường lập tức thù địch trước khi đến được nơi an toàn, đồng thời thu nhặt trang bị khởi đầu và học các kỹ năng cơ bản trên đường đi. Nhờ vậy, người chơi cũng được dẫn nhập vào các luật lệ của trò chơi—một cách nghịch lý—thông qua chính quá trình mà người chơi rũ bỏ xiềng xích giam cầm.

6. Mateusz Felczak bàn về hai nguồn gốc của pháp luật và cuộc cạnh tranh giành “độc quyền bạo lực” trong Baldur’s Gate theo khung lý thuyết của Benjamin; luật lệ của game theo đó kìm chế quyền tự chủ lập pháp của nhân vật người chơi (2016).

7. Gatrell viết đầy mỉa mai về kiểu tạo khoảng cách dễ chịu ấy: “Nó ngụ ý rằng thời đại chúng ta chẳng mấy liên hệ với thời ấy; tiến bộ trong lĩnh vực này cũng như các lĩnh vực khác đã đạt được. [...] Sao những con người kia có thể làm thế với nhau được nhỉ? Từ bấy đến nay chúng ta đã tiến xa biết chừng nào!” (1994, 11).

8. Tại London thời cận đại sơ kỳ, không gian đô thị cổ xưa dành cho đời sống và sự tham dự cộng đồng từng cùng tồn tại một thời gian với một “ngành công nghiệp văn hoá nguyên mẫu”, nơi đời sống xã hội mang tính tham dự truyền thống phải đối mặt với một “thách thức đáng kể” từ sự xuất hiện của “người tiêu dùng văn hoá” (Bristol 1997, 244). The Witcher 3: Wild Hunt một lần nữa gợi nhớ thời kỳ chuyển giao và các truyền thống giao thoa—nơi biểu diễn diễn ra trước khán giả trả tiền (đôi khi lên tiếng hưởng ứng ồn ào) tại quán rượu, khu chợ, nhưng cũng có cả ở một không gian chuyên biệt tách rời. Ở nhiều thời điểm khác nhau, Geralt vừa ngồi dưới hàng ghế khán giả vừa trực tiếp tham gia biểu diễn (chẳng hạn trong nhiệm vụ chính The Play’s the Thing).

9. Các vụ hành quyết tại Anh thường diễn ra trùng vào ngày họp chợ (Gatrell 1994, 58).

10. Trong The Witcher 3: Wild Hunt, sự đa dạng và cá tính riêng biệt của các quán rượu khác nhau thậm chí còn dẫn đến một danh sách gợi ý theo phong cách du ký đầy hóm hỉnh (MacLeod 2018).

11. Tuy nhiên, khả năng khám phá Val Royeaux của người chơi trong game này phần lớn chỉ giới hạn ở các khu vực giàu có hơn.

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1: Screenshot by the authors (CD Projekt Red 2015).
:::

::: {.biblio}
Fig. 2: Screenshot by the authors (Phoenix Online Publishing 2014).
:::

::: {.biblio}
Fig. 3: Screenshot by the authors (Electronic Arts 2014).
:::

*Danh mục game*

::: {.biblio}
Baldur’s Gate (BioWare, Interplay Entertainment 1998).
:::

::: {.biblio}
Baldur’s Gate II: Shadows of Amn (BioWare, Interplay Entertainment 2000).
:::

::: {.biblio}
Dark Souls (From Software, Bandai Namco Games, 2011).
:::

::: {.biblio}
Dragon Age: Inquisition (BioWare, Electronic Arts 2014).
:::

::: {.biblio}
The Elder Scrolls IV: Oblivion (Bethesda Game Studios, Bethesda Softworks 2006).
:::

::: {.biblio}
The Elder Scrolls V: Skyrim (Bethesda Game Studios, Bethesda Softworks 2011).
:::

::: {.biblio}
Gothic (Piranha Bytes, Egmont Interactive, THQ 2001).
:::

::: {.biblio}
Legend of Grimrock (Almost Human Games, Almost Human Games 2012).
:::

::: {.biblio}
Quest for Glory: So You Want to Be a Hero (Sierra On-Line, Sierra On-Line 1989).
:::

::: {.biblio}
Quest for Infamy (Infamous Quests, Phoenix Online Publishing 2014).
:::

::: {.biblio}
Two Worlds II (Reality Pump, TopWare Interactive, 2010).
:::

::: {.biblio}
The Witcher 2: Assassins of Kings (CD Projekt Red, CD Projekt Red 2011).
:::

::: {.biblio}
The Witcher 3: Wild Hunt (CD Projekt Red, CD Projekt Red 2015).
:::

::: {.biblio}
The Witcher 3: Wild Hunt—Blood and Wine, DLC Chapter (CD Projekt Red, CD Projekt Red 2016).
:::

*Tài liệu*

::: {.biblio}
Alexander, Christopher, Sara Ishikawa, and Murray Silverstein. 1977. A Pattern Language: Towns, Buildings, Construction. New York: Oxford University Press.
:::

::: {.biblio}
Andrews, William. 1896. “People in the Pillory.” In The Lawyer: In History, Literature, and Humour, edited by William Andrews, 202–14. London: William Andrews, The Hull Press.
:::

::: {.biblio}
Bakhtin, Mikhail. 1984. Rabelais and His World. Translated by Hélène Iswolsky. Bloomington, IN: Indiana University Press.
:::

::: {.biblio}
Boym, Svetlana. 2001. The Future of Nostalgia. New York: Basic Books.
:::

::: {.biblio}
Bristol, Michael D. 1997. “Theater and Popular Culture.” In A New History of Early English Drama, edited by John D. Cox and David Scott Kastan, 231–49. New York: Columbia University Press.
:::

::: {.biblio}
Calleja, Gordon. 2011. In-Game: From Immersion to Incorporation. Cambridge, MA, London: MIT Press.
:::

::: {.biblio}
Çetiner-Öktem, Züleyha. 2009. “Dreaming the Middle Ages: American Neomedievalism in A Knight’s Tale and Timeline.” Interactions 18 (1): 43–56.
:::

::: {.biblio}
Cockburn, J.S. 1977. “The Nature and Incidence of Crime in England 1559–1625: A Preliminary Survey.” In Crime in England 1550–1800, edited by J. S. Cockburn, 49–71. London: Methuen.
:::

::: {.biblio}
Derrida, Jacques. 2014. The Death Penalty. Translated by Peggy Kamuf. Vol. 1. Chicago: Chicago University Press.
:::

::: {.biblio}
Eco, Umberto. 1986. “Dreaming of the Middle Ages.” In Travels in Hyperreality. Translated by William Weaver, 61–72. London: Picador.
:::

::: {.biblio}
Felczak, Mateusz. 2016. “Justice and Violence: the Study of Gameplay in the Infinite Engine cRPGs.” Paper presented at the Philosophy of Computer Games Conference, University of Malta, November 1–4. Conference Proceedings. Accessed November 13, 2019. https://www.academia. edu/36384248/Justice\_and\_Violence\_the\_ Study\_of\_Gameplay\_in\_the\_Infinite\_ Engine\_cRPGs.
:::

::: {.biblio}
Friedrichs, Christopher R. 1995. The Early Modern City 1450-1750. New York and London: Routledge.
:::

::: {.biblio}
Foucault, Michel. 1977. Discipline and Punish: The Birth of the Prison. Translated by Alan Sheridan. London: Penguin Books.
:::

::: {.biblio}
Garber, Marjorie. 2004. “Henry IV, Part I.” In Shakespeare After All, 313–42. New York: Anchor Books.
:::

::: {.biblio}
Gatrell, V.A.C. 1994. The Hanging Tree: Execution and the English People 1770–1868. Oxford: Oxford University Press.
:::

::: {.biblio}
Harvey, David. 2012. Rebel Cities: From the Right to the City to the Urban Revolution. New York: Verso.
:::

::: {.biblio}
Higgins, Anne. 1997. “Streets and Markets.” In A New History of Early English Drama, edited by John D. Cox and David Scott Kastan, 77–92. New York: Columbia University Press.
:::

::: {.biblio}
Hindle, Steve. 2002. The State and Social Change in Early Modern England, 1550– 1640. Basingstoke: Palgrave Macmillan.
:::

::: {.biblio}
Hutcheon, Linda. 2000. “Irony, Nostalgia and the Postmodern.” In Methods for the Study of Literature as Cultural Memory, edited by Raymond Vervliet and Annemarie Estor, 189–207. Amsterdam: Rodopi.
:::

::: {.biblio}
Laurence, John. 1960. The History of Capital Punishment. New Jersey: Citadel Press.
:::

::: {.biblio}
Lawson, P.G. 1988. “Lawless Juries? The Composition and Behaviour of Hertfordshire Juries, 1573–1624.” In Twelve Good Men and True: The Criminal Trial Jury in England, 1200–1800, edited by J. S. Cockburn and Thomas A. Green, 117–57. New Jersey: Princeton University Press.
:::

::: {.biblio}
Lefebvre, Henri. 2003. The Urban Revolution. Translated by Robert Bononno. Minneapolis: University of Minnesota Press.
:::

::: {.biblio}
Lukes, Daniel. 2014. “Comparative neomedievalisms: A little bit medieval.” postmedieval: a journal of medieval cultural studies 5 (1): 1–9.
:::

::: {.biblio}
MacLeod, Riley. 2018. “Every Bar in The Witcher 3, Reviewed.” Kotaku (Website), July 24. Accessed November 13, 2019. https://kotaku.com/every-bar-in-the-witcher- 3-reviewed-1823135241.
:::

::: {.biblio}
Martin, Paul. 2011. “The Pastoral and the Sublime in The Elder Scrolls IV: Oblivion.” Game Studies 11 (3). Accessed November 13, 2019. http://gamestudies.org/1103/articles/martin.
:::

::: {.biblio}
Möring, Sebastian, and Olli Tapio Leino. 2016. “Beyond games as political education—neo-liberalism in the contemporary computer game form.” Journal of Gaming and Virtual Worlds 8 (2): 145–61. https://doi.org/10.1386/jgvw.8.2.145\_1.
:::

::: {.biblio}
Mumford, Lewis. 1961. The City in History: Its Origins, its Transformations and its Prospects. San Diego: Harcourt.
:::

::: {.biblio}
Murray, Janet H. 1997. Hamlet on the Holodeck: The Future of Narrative in Cyberspace. New York: Simon and Schuster.
:::

::: {.biblio}
Nietzsche, Friedrich. 2012. “Second Essay: Guilt, Bad Conscience and Related Matters.” In On the Genealogy of Morals. Translated by Ian Johnston, 39–78. Cranston: Angelnook Publishing.
:::

::: {.biblio}
Norberg-Schulz, Christian. 1985. The Concept of Dwelling: On the Way to Figurative Architecture. New York: Rizzoli.
:::

::: {.biblio}
Sharpe, J.A. 1977. “Crime and Delinquency in an Essex Parish 1600–1640.” In Crime in England 1550–1800, edited by J.S. Cockburn, 90–109. London: Methuen.
:::

::: {.biblio}
Sinfield, Alan. 1985. “Power and Ideology: An Outline Theory and Sidney’s Arcadia.” English Literary History 52 (2): 259–77.
:::

::: {.biblio}
Tolkien, J. R. R. 2006. “On Fairy-Stories.” In The Monsters and the Critics and Other Essays, edited by Christopher Tolkien, 109–61. London: HarperCollins.
:::

::: {.biblio}
Vella, Daniel. 2015. “The Ludic Subject and the Ludic Self: Analyzing the ‘I-in-the- Gameworld.’” PhD diss., IT University of Copenhagen.
:::

::: {.biblio}
Vella, Daniel, and Krista Bonello Rutter Giappone. 2018. “The City in Singleplayer Fantasy Role Playing Games.” In Proceedings of the 2018 DiGRA International Conference: The Game is the Message, University of Turin, July 25–28, Conference Proceedings. Accessed November 13, 2019. http://www.digra.org/digital-library/publications/the-city-in-singleplayerfantasy-role-playing-games/.
:::

::: {.biblio}
Zammit, William. 2016. Kissing the Gallows: A Cultural History of Crime, Torture and Punishment in Malta, 1600–1798. Malta: BDL Books.
:::

## Hít thở khí trời hoang dã: Khái niệm độ thoáng (airness) trong cách tiếp cận game thế giới mở của Nintendo

*Cornelia J. Schnaars*

Tóm tắt Với The Legend of Zelda: Breath of the Wild (Nintendo 2017), công ty game Nhật Bản Nintendo đã phát hành một game kết hợp giữa một thế giới game rộng lớn với các cơ chế trao quyền mạnh mẽ. Dưới khái niệm độ thoáng (airness), bài viết này chắt lọc cách tiếp cận của Nintendo thành những khía cạnh cốt lõi trải rộng toàn diện trên các bình diện tự sự, không gian và cơ chế. Nhờ các hình thức dẫn dắt người chơi tinh tế trong cả thiết kế cảnh quan lẫn thiết kế nhiệm vụ (quest), người chơi phải chủ động quan sát, xem xét và di chuyển để khám phá không gian game. Môi trường đầy rẫy các câu đố và mối nguy hiểm, khiến việc thấu hiểu những hệ thống tương tác phức tạp với các yếu tố của thế giới game trở nên thiết yếu. Trên cơ sở tham chiếu các lý thuyết về không gian game và thiết kế game, bài viết sẽ thảo luận rằng—dựa trên một khung tự sự tối giản—vô vàn khả năng điều hướng và thao tác với thế giới game đã được vận dụng hiệu quả nhằm khuyến khích quyền chủ động (agency) của người chơi.

Từ khoá The Legend of Zelda, độ thoáng (airness), không gian game, thế giới mở, điều nhịp bằng tầm nhìn, cảnh quan như sân chơi, không gian như toan vẽ

### Dẫn nhập

Phần tiếp theo được mong đợi từ lâu trong loạt game The Legend of Zelda mang tựa đề Breath of the Wild (Nintendo 2017) đã xử lý một cách đầy gợi mở một số vấn đề liên quan đến thiết kế game thế giới mở.^1^ Đội ngũ phát triển gọi nguyên lý thiết kế đằng sau game này là “open-air” (ngoài trời), nỗ lực tạo nên một thế giới nơi hầu như không có gì bị cấm cản đối với người chơi (Anonymous, Nintendo 2017). Luận điểm của bài viết này là thuật ngữ độ thoáng (airness) về cơ bản mô tả việc nhấn mạnh vào khám phá thay vì dẫn dắt người chơi, điều có thể được quy về trạng thái ít bị gò bó trên diện rộng—hay đúng hơn là sự cân bằng phù hợp giữa tự do và ràng buộc.

Bài viết đề xuất rằng—dựa trên một khung tự sự phần lớn không đáng kể và có thể tiếp cận một cách tuỳ chọn—khái niệm độ thoáng về cơ bản bao gồm ba đặc trưng khuyến khích quyền chủ động của người chơi: (1) Hệ thống nhiệm vụ không gò bó người chơi. Do đó, các điểm định vị (waypoint) không tạo thành một trật tự tuyến tính về thời gian và không gian mà chỉ cung cấp nội dung tuỳ chọn để khám phá. Ngoài ra, nhiều nhiệm vụ đòi hỏi sự tương tác trực tiếp với thế giới game, cảnh quan của nó và bản đồ địa hình để tìm ra địa điểm; (2) thiết kế thế giới và các kiểu di chuyển sẵn có cũng khuyến khích việc khám phá: đặc biệt, cơ chế leo trèo và lượn dù đóng vai trò thiết yếu cho việc khám phá thế giới; và (3) các ‘hệ thống vật lý và hoá học’ phức tạp, bao gồm cả các năng lực rune của nhân vật đại diện (avatar),^2^ vốn điều phối sự tương tác giữa các vật thể (tương ứng với các quy luật vật lý giả định và bốn nguyên tố tự nhiên), khuyến khích người chơi sử dụng và thao tác với môi trường một cách sáng tạo. Nhờ vậy, game mở ra những khả năng tưởng chừng vô tận để người chơi tiếp cận các tình huống khác nhau.

Dựa trên các điểm cốt lõi này, bài viết vận dụng các khái niệm từ những ngành như nghiên cứu game, thiết kế game, xã hội học và địa lý nhân văn để lập luận rằng độ thoáng của BotW dường như vận hành như một phản ma trận (counter-matrix) đối với thiết kế game thế giới mở từ trước đến nay. Thiết kế truyền thống này từ lâu đã tuân theo những nguyên tắc vốn khét tiếng dưới cái tên chung là ‘công thức Ubisoft’, bởi hãng game này là một trong những nhà phát triển lớn đầu tiên sử dụng vòng lặp gameplay cốt lõi gồm việc giải phóng và mở khoá từng khu vực riêng biệt cùng vô số biểu tượng cố định xuất hiện dày đặc cả trong thế giới game rộng lớn lẫn trên tấm bản đồ dần mở ra (Sterling 2018, TC 00:03:12–00:03:34).^3^ Tuy nhiên, các game thế giới mở phát hành gần đây ngày càng khước từ tính công thức này, với những ví dụ tiêu biểu như Red Dead Redemption 2 (Rockstar Studios 2018) và Horizon Zero Dawn (Guerrilla Games 2017). Những game ít bị “Ubisoft hoá” (sđd.) hơn này đóng vai trò làm phông nền đối chiếu với BotW, nhằm minh hoạ rõ độ thoáng của Nintendo thực sự khác biệt ở điểm nào.

### Khái niệm độ thoáng

Khái niệm độ thoáng bắt nguồn từ một quyết định thiết kế mang tính cốt yếu: để phần tự sự lùi về hậu cảnh. Câu chuyện trong BotW diễn ra song song với hành động chơi game thực tế thông qua các đoạn cắt cảnh chỉ được kích hoạt nếu người chơi cất công tìm ra địa điểm chụp những bức ảnh lưu niệm của Zelda. Nhìn chung, người chơi không bị ép phải xem đi xem lại các đoạn cắt cảnh trong suốt quá trình chơi,^4^ và chỉ bị dẫn vào những mạch chơi tuyến tính hơn nếu họ quyết định chinh phục các titan ở từng khu vực tương ứng, bởi việc này đòi hỏi một mức độ giao tiếp và tương tác nhất định với các chủng tộc bản địa. Tuy nhiên, vì những tuyến truyện này đều mang tính tuỳ chọn đối với việc hoàn thành game, phần tự sự bắt buộc được dàn dựng nhìn chung chỉ gói gọn trong câu chuyện anh hùng về một chàng trai giải cứu công chúa khỏi cái ác.

Trong khi thế mạnh của một game chú trọng tự sự như Red Dead Redemption 2 nằm ở một nhân vật chính được khắc hoạ đầy thuyết phục mà người chơi có thể đồng cảm, thì Link được chủ ý giữ lại như một chiếc vỏ gần như trống rỗng để người chơi phóng chiếu cá tính của chính mình vào đó. Với tư cách một vật đại diện giả thể (prosthetic proxy) khá trống trơn, cậu tạo điều kiện cho một sự hiện diện từ xa mang tính chủ quan và nhập thân bên trong thế giới game (Klevjer 2012, 28), qua đó thúc đẩy cách tiếp cận mang tính khám phá đối với việc mỗi cá nhân tự chiếm lĩnh không gian game.

Dựa trên phông nền tự sự như một giàn giáo tuỳ chọn, có ba yếu tố trung tâm tạo nên khái niệm độ thoáng của BotW, sẽ được thảo luận trong các tiểu mục tiếp theo. Hai trong số đó xoay quanh sự hệ thống hoá và chiếm lĩnh không gian game: thiết kế nhiệm vụ không gò bó kết hợp với tính năng bản đồ giúp củng cố tính tự chủ của người chơi, và thiết kế cảnh quan của thế giới game kết hợp với các cơ chế di chuyển sẵn có của nhân vật đại diện giúp tạo điều kiện cho việc vượt qua không gian theo hướng khám phá. Hai khía cạnh này phụ thuộc lẫn nhau nên khó tách bạch hoàn toàn. Để trình bày sáng rõ, chúng sẽ được đề cập riêng rẽ. Khía cạnh cốt yếu cuối cùng của độ thoáng liên quan đến các hệ thống đan cài trong việc sử dụng và thao tác với thế giới game, qua đó hiện thực hoá một không gian khả năng rộng lớn cho các tương tác và phong cách chơi có thể thực hiện trong game.

#### Khoảng thở: Sự hệ thống hoá không gian game

Khía cạnh đầu tiên của độ thoáng trong BotW liên quan đến cấu trúc thiết kế nhiệm vụ vốn đặt ra rất ít giới hạn cho người chơi. Kết hợp với tính năng bản đồ cho phép người chơi sáng tạo khám phá các nhiệm vụ dựa trên địa hình, các nhiệm vụ vừa có thể dẫn hướng người chơi, vừa vẫn cho phép cách tiếp cận tìm đường chủ động. Nếu một game sở hữu cốt truyện phong phú, việc điều hướng của người chơi sẽ bị hạn chế hơn, bởi các điểm nút cốt truyện cần được neo vào những cấu trúc không gian cụ thể (Aarseth 2005, 505).^5^ Nhờ phần tự sự không mấy nặng nề của BotW, quyền chủ động của người chơi trong quá trình làm nhiệm vụ không cần phải bị bó hẹp quá mức. Trong nhiều game thế giới mở, sau khi nhận một nhiệm vụ, một số tính năng nhất định sẽ bị ẩn đi và chỉ những hành động cần thiết cho nhiệm vụ đó mới được phép thực hiện.^6^ Tương tự, các chướng ngại tự nhiên như núi dốc, vách đá hay tuyết dày thường chặn các lối đi về những hướng mà người chơi không được phép rẽ sang. “‘Hệ thống dẫn hướng không gian’ này có thể dẫn dắt người chơi bằng cách giới hạn quyền tự do di chuyển của họ” (Rotzetter 2018, 177). Tuy nhiên, người chơi có thể thấy rất khó chịu khi phát hiện ra một đối tượng thú vị (dù là một công trình, một con vật hay một địa mạo cảnh quan) cách đó không xa mà họ muốn lại gần xem xét, nhưng lại không được phép rời khỏi bán kính nhiệm vụ nếu không nhiệm vụ sẽ bị tính là thất bại.^7^ Trong Assassin’s Creed Odyssey (Ubisoft Montreal, Quebec 2018), người chơi không thể bỏ dở một số nhiệm vụ chính một khi đã kích hoạt chúng. Marvel’s Spider-Man (Insomniac Games 2018) thậm chí còn đóng khung một số nhiệm vụ như những thực thể biệt lập hơn nữa ở chỗ chúng thường chỉ kích hoạt khi nhân vật đại diện bước vào một bán kính định sẵn và một số khu vực nhất định không thể đi vào (hay quay lại) bên ngoài nhiệm vụ; trái lại, trong BotW, người chơi không bao giờ bị nhốt trong một ‘bong bóng nhiệm vụ’. Điều này cho phép họ theo đuổi đồng thời nhiều nhiệm vụ (phụ) khác nhau.^8^ Bên cạnh đó, các dấu hiệu nhiệm vụ định sẵn trên bản đồ thường chỉ chỉ ra vị trí của nhân vật gắn với nhiệm vụ, chứ không phải nơi cần hoàn thành nó. Địa điểm hoàn thành thường tự thân là một câu đố và đòi hỏi sự khảo sát kỹ lưỡng các cấu trúc cảnh quan để khám phá ra nơi cần tìm. Tổng hợp lại, khía cạnh đầu tiên của độ thoáng trong BotW đã xoá bỏ tính tuyến tính trong trình tự nhiệm vụ—điều vốn vẫn hiện diện rất rõ ở các thế giới mở khác.

Song song với đó, việc trèo lên các ngọn tháp để mở khoá một vùng bản đồ với đủ loại biểu tượng nhiệm vụ phụ và vật phẩm sưu tầm từ lâu đã là phần mang tính biểu trưng nhất của ‘công thức Ubisoft’.^9^ Trong BotW, các ngọn tháp đóng vai trò là những mốc địa hình lặp đi lặp lại giữa cảnh quan đồi núi mênh mông và vẫn cần phải leo lên, nhưng có hai điểm khác biệt: thứ nhất, mỗi ngọn tháp đều đặt ra một dạng câu đố môi trường nào đó (thông qua độ cao, vực sâu, bụi gai, bùn chết chóc hay kẻ địch), khiến chúng không bao giờ có thể dễ dàng bị chinh phục (» Hình 1).

Thứ hai, khu vực tương ứng trên bản đồ chỉ được mở khoá ở lớp thông tin địa hình, và sự vắng bóng của các biểu tượng mang tính quyết định ở đây. Trong sự giản dị của nó cùng một hộp con dấu biểu tượng sẵn trong tay, tấm bản đồ thuyết phục người chơi tự khái niệm hoá hệ thống của riêng mình để lần theo những địa hình đầy hứa hẹn và tự tay đánh dấu các vị trí tương ứng (» Hình 2).

*Hình 1. Mỗi ngọn tháp đều đặt ra những thử thách dưới dạng kẻ địch hoặc mối nguy môi trường. Ridgeland Tower được canh giữ bởi nhiều kẻ địch mang điện tích và đồng thời bị bao quanh bởi vùng nước rút cạn thể lực của Link.*

![](img/cap-19.jpg)

Theo Marc Bonner, việc sử dụng các điểm định vị để đánh dấu đích đến trên bản đồ “cho phép một cuộc băng qua cảnh quan rộng lớn có định hướng mục tiêu và mang tính chơi” (2018, 8). Bonner áp dụng sự phân biệt của Gilles Deleuze và Félix Guattari giữa không gian trơn (smooth space) và không gian có rãnh (striated space) vào trò chơi điện tử khi khẳng định rằng việc sử dụng các giao diện và bản đồ thuộc thế giới truyện hay ngoài thế giới truyện đi kèm với sự tập trung gia tăng vào các mục tiêu và tiến độ (sđd.). Do đó, không gian được tri nhận như là không gian có rãnh. Tuy nhiên, khi chú trọng vào quãng đường nằm giữa các điểm định vị và không sử dụng các công cụ hệ thống hoá nó, sự tri nhận và di chuyển qua không gian trở nên trơn láng (sđd., 9). Dù việc dùng bản đồ với các dấu đánh dấu và cột sáng định vị (beacon) tuỳ biến giữ vai trò trung tâm trong BotW, việc vượt qua không gian game như một không gian trơn cũng được khuyến khích mạnh mẽ không kém. Vị trí chính xác của các đền thờ (shrine) và nhiều nhiệm vụ khác thường tự thân là những câu đố và phải được suy luận dựa trên việc quan sát kỹ lưỡng môi trường xung quanh. Điều này dẫn tới một sự gắn kết liên tục với cảnh quan ngay trước mắt, gần với “một thực hành của tính hoang dã” (sđd.).^10^ Trọng tâm nằm ở sự tri nhận

*Hình 2. Người chơi có thể lựa chọn giữa chín biểu tượng con dấu khác nhau cũng như năm cột sáng định vị, trong đó các cột sáng này có thể nhìn thấy qua ống nhòm ngay bên trong thế giới game.*

![](img/cap-20.jpg)

môi trường xung quanh trực tiếp và sự chiếm lĩnh không gian game bằng chính đôi tay của Link cũng như sự sắc sảo trong tư duy của người chơi.^11^

Về phương diện này, Adam Chapman phân biệt giữa các game thiết kế không gian như “khu vườn tự sự” (narrative gardens) hay như “cấu trúc toan vẽ” (canvas structure) (2016, 101–5). Ông xếp các game thế giới mở như Assassin’s Creed (Ubisoft Montreal 2007) và Red Dead Redemption (Rockstar San Diego 2010) vào nhóm khu vườn tự sự, nơi người chơi được trao quyền tự do không gian để khám phá câu chuyện được bày ra trước mắt họ (2016, 103). Tuy vậy, chúng cũng điều hướng con đường của người chơi bằng cách đặt ra những ràng buộc về tự sự hoặc cơ chế, chẳng hạn như thời điểm xuất hiện của nhiệm vụ hay sự phụ thuộc vào tiến độ của người chơi liên quan đến một số vật phẩm và điểm kinh nghiệm nhất định.

BotW chủ yếu sử dụng các mối đe doạ từ môi trường (những rặng núi cao, những con sông rộng), thời tiết, tác động khí hậu (sa mạc, cảnh quan tuyết phủ và nước băng giá) cùng các môi trường thù địch khác (lâu đài Hyrule) để ngăn bước những người chơi thiếu kinh nghiệm. Game hầu như không bao giờ bảo với người chơi rằng họ không thể đi đến một nơi nào đó nếu họ muốn. Ở khía cạnh này, Francine Rotzetter nhận xét rằng BotW vận dụng cái gọi là hệ thống dẫn hướng tương tác, vốn

> sử dụng trí tò mò và động lực của người chơi để dẫn dắt họ. Chính vì thế, người chơi không nhận ra các chiến lược định hướng của nhà thiết kế và sống trong ảo giác rằng mình đang tự quyết định theo cách riêng. […] ‘Hệ thống dẫn hướng tương tác’ không giới hạn khả năng cơ động của người chơi. Nó vận hành bằng những yếu tố như các quyết định dựa trên động cơ (mối đe doạ/sự cám dỗ, các con đường và biển chỉ dẫn) [sic!] (2018, 175).

Xét đến kiểu dẫn dắt người chơi được nguỵ trang như vậy, việc vượt qua không gian game như một không gian trơn ở một mức độ nào đó có thể bị bóc trần là một ảo giác. Chapman ví những game sử dụng cấu trúc không gian như toan vẽ với “những mảnh đồng cỏ hoang sơ chứa sẵn các tài nguyên cơ bản cho một khu vườn, nhưng đang chờ đợi một người làm vườn (người chơi) định hình và quyết định biểu đạt tự sự không gian chính xác của nó bằng nhiều công cụ khác nhau được cung cấp” (2016, 104). Dù cấu trúc này thường phù hợp nhất với các game xây dựng thành phố, khái niệm này cũng vừa vặn với BotW bởi game không có nhiều tự sự chính để trải nghiệm. Thay vào đó, người chơi tự tạo ra một khung tự sự từ các yếu tố tìm được theo một trật tự tuỳ ý, và chính điều đó thúc đẩy tiến trình của trò chơi. Xét về mặt khám phá, BotW dựa trên nguyên lý gợi mở chứ không phải việc hoàn thành một danh sách đầu việc. Theo nghĩa này, tấm bản đồ, và rộng hơn là toàn bộ không gian game, cũng có thể được phân tích như một cấu trúc toan vẽ để người chơi lấp đầy bằng lối chơi của riêng mình và kiến tạo nên một câu chuyện từ những nhiệm vụ được cung cấp cùng trải nghiệm cá nhân của họ.

#### Không gian để khám phá: Sự chiếm lĩnh không gian game

Xuất phát từ giả định rằng việc điều hướng qua không gian game phụ thuộc vào thiết kế cảnh quan cụ thể cũng như các phương thức di chuyển được mở ra, bài viết lập luận rằng với tư cách đặc trưng thứ hai của độ thoáng trong BotW, cả hai khía cạnh này đều đan quyện vào nhau nhằm hiện thực hoá hoạt động khám phá tự do tối đa có thể. Điều này bao gồm khả năng vươn tới mọi địa điểm có thể nhìn thấy, khiến leo trèo trở thành một trong những cơ chế quan trọng nhất của gameplay. Với khả năng trèo lên đúng nghĩa mọi bề mặt thẳng đứng kết hợp với lượn dù và bơi lội chừng nào thể lực của Link còn cho phép, người chơi được trao những lựa chọn dường như vô tận trong việc tìm đường, so với các game thế giới mở khác như Red Dead Redemption 2, Horizon Zero Dawn hay Assassin’s Creed Odyssey, nơi chuyển động của nhân vật đại diện bị khắc chặt hơn nhiều vào cấu trúc hình học của cảnh quan. Xét theo sự phân loại của Aarseth về các nhiệm vụ trong thế giới game, BotW dường như là game đầu tiên thể hiện về mặt cấu trúc một “cảnh quan mở” thực thụ (2005, 499), nơi người chơi có thể tự do đi lại một cách tương đối phóng khoáng và việc điều hướng ít bị trói buộc bởi các trung tâm nhiệm vụ hơn là bởi các mối nguy môi trường. Vì vậy, xét về trải nghiệm cảnh quan, những game như Red Dead Redemption 2 thiên về việc dao động giữa thuyết xác suất kiến trúc (architectural probabilism)—khi một số tuyến đường có khả năng được người chơi lựa chọn cao hơn những tuyến khác—và thuyết tất định kiến trúc (architectural determinism)—khi lựa chọn điều hướng hết sức ít ỏi (Bonner 2019, 219–21). BotW có lẽ tiến gần nhất tới đầu bên kia của phổ này trong việc “làm chủ thuyết khả năng kiến trúc (architectural possibilism)” (sđd., 232).

Dựa trên nhiều kiểu di chuyển đa dạng của nhân vật đại diện, thiết kế thế giới của BotW buộc phải tuân theo những nguyên lý thiết kế nhất định, một trong số đó là quy tắc tam giác: các yếu tố cảnh quan như khối đá, núi non, đồi gò, cũng như các công trình nhân tạo và mốc địa danh như lâu đài Hyrule đều được thiết kế mang hình dáng đại khái giống hình tam giác, hình chữ nhật hoặc hình thang với kích thước biến thiên (Wuollett 2017; Kohler 2017) (» Hình 3).

Điều này đảm bảo rằng tầm nhìn của người chơi luôn bị che khuất, và họ phải liên tục quyết định nên đi vòng qua một chướng ngại vật hay trèo vượt qua nó. Dù chọn cách nào, thường sẽ có một kho báu ẩn giấu hoặc một khung cảnh đẹp đẽ đáng giá chờ đợi được khám phá như một dạng phần thưởng ngoại tại. Theo tinh thần của độ thoáng và thuyết khả năng kiến trúc, người chơi phải đưa ra các quyết định chủ động trong khi vượt qua cảnh quan, đi kèm với cảm giác tự do và tự chủ gia tăng. Đối lập với tính chủ động này, sự thụ động của người chơi có thể được xem là hiện thân tiêu biểu cho một phương thức tiếp nhận mang tính du lịch hơn trong nhiều game thế giới mở. Bằng việc chỉ định sẵn các đích đến trên bản đồ, việc tìm kiếm địa điểm trong thế giới game trở thành một chuyến đi thụ động giữa hai điểm. Lối giả khám phá dưới dạng lướt qua các địa điểm đáng chú ý này theo đó có thể được liên hệ với khái niệm cái nhìn du khách (tourist gaze) của John Urry. Về cốt lõi, nó mô tả một cách nhìn vào cảnh quan tự nhiên và cảnh quan đô thị khác biệt với cái nhìn trong đời sống thường nhật (1990, 2–3). Dù bản thân việc nhìn ngắm có thể được xem là một hoạt động khá cá nhân, trong khuôn khổ du lịch, đông đảo con người lại chịu sự dẫn dắt mạnh mẽ bởi các chế độ nhìn ngắm của ngành công nghiệp du lịch phương Tây và truyền thông đại chúng.^12^ Sự thụ động của cái nhìn du khách có thể được quan sát thấy trong nhiều game thế giới mở, khiến trải nghiệm về thế giới game thực sự thường bị đẩy lùi vào hậu cảnh.^13^ Điều này bổ trợ cho phát biểu của đội ngũ phát triển Nintendo tại hội nghị Game Developers Conference

*Hình 3. Cảnh quan được kiến tạo có cân nhắc đến quy tắc tam giác, qua đó không ngừng tạo động lực để người chơi tiến xa hơn nữa (các hình khối do tác giả vẽ thêm nhằm mục đích minh hoạ).*

![](img/cap-21.jpg)

2017, nơi đạo diễn game Hidemaro Fujibayashi giải thích rằng ông muốn thoát khỏi sự thụ động để hướng tới một trải nghiệm gameplay chủ động, trong đó người chơi có khả năng tự đi theo con đường của riêng mình (Fujibayashi, Takizawa, and Dohta 2017, TC 00:12:25–00:15:08). Với BotW, bản thân hành trình chính là phần thưởng, và việc chủ động tìm đường trở thành nhiệm vụ chính. Do đó, tính chủ động của người chơi là một phần cốt lõi trong khái niệm độ thoáng của Nintendo.

Thiết kế thế giới của BotW nhịp điệu hoá đáng kể chuyển động của người chơi thành một vòng lặp gameplay gồm ngắm nhìn và di chuyển: những ngọn núi đồ sộ hoặc những ngọn đồi nhỏ trước mặt hình đại diện (avatar) chắn ngang tầm mắt, nhưng thường để lộ vài điểm thu hút sự chú ý, như các đền thờ (shrine) hay ngọn tháp, hiện lên ở đằng xa. Người chơi có thể chọn leo lên một ngọn núi để có cái nhìn bao quát tốt hơn. Trên đỉnh núi, một khung cảnh khoáng đạt đáng giá thường đang chờ đón, hay đi kèm với một câu đố lấy hạt Korok.^14^ Trong khung lý thuyết tầm nhìn–nơi trú ẩn (prospect–refuge) của Jay Appleton, những điểm nhìn bao quát sơ cấp như vậy mở rộng trường thị giác tới các điểm nhìn bao quát thứ cấp tiềm năng khác, vốn hứa hẹn những tầm nhìn (prospect) khác biệt hoặc thậm chí tốt hơn (1975, 89).^15^ Người chơi có thể dùng chiếc dù lượn để bay về phía một trong số các điểm đó, đồng thời phát hiện thêm nhiều đặc điểm cảnh quan khác trên đường đi. Mỗi địa điểm mới lại bao quanh người chơi bằng những khối địa hình cảnh quan che khuất tầm mắt, từ đó khiến việc tìm kiếm điểm nhìn bao quát tiếp theo trở nên cần thiết.

Cái nhìn ngắm vì thế được dẫn dắt một cách tinh tế, nhưng không thụ động như cái nhìn của du khách. Mô thức chơi gồm ngắm nhìn và khám phá này có thể được mô tả chính xác hơn bằng khái niệm mà Bonner gọi là điều nhịp bằng tầm nhìn (prospect pacing): “Sự điều hướng liên tục từ đường chân trời này đến đường chân trời khác, từ đồi lên đỉnh núi rồi sang triền thung lũng, từ những gờ đá tới các tháp canh không chỉ thiết yếu đối với trải nghiệm cảnh quan (vườn cảnh) và thiên nhiên hoang dã, mà còn đối với việc tạo nhịp cho các game thế giới mở có tính gắn kết, điều có thể được định nghĩa là điều nhịp bằng tầm nhìn” (2018, 5). Điểm cốt yếu ở đây là một cơ chế gây phân tâm liên tục đang vận hành, khi người chơi gần như tự động bị cuốn lệch khỏi lộ trình ban đầu bởi cấu trúc tổng thể của thế giới game (» Hình 4).

*Hình 4. Góc nhìn từ đỉnh núi chỉ ra các điểm nhìn bao quát thứ cấp ở đằng xa (được khoanh tròn), vốn hứa hẹn những không gian tầm nhìn cũng như nhiều yếu tố thu hút phân tâm khác nhau trên đường đi (các hình khoanh do tác giả vẽ nhằm mục đích minh hoạ).*

![](img/cap-22.jpg)

#### Những việc có thể làm: Tương tác trong không gian game

Bên cạnh hai đặc trưng liên quan trực tiếp đến việc hệ thống hoá và chiếm lĩnh không gian game, khía cạnh thứ ba của độ thoáng (airness) liên quan đến sự tương tác với các vật thể bên trong không gian đó. Đáng chú ý là nhiều game thế giới mở cung cấp cho người chơi một tính năng cho phép quét môi trường xung quanh để tìm tài nguyên, dấu vết và kẻ địch.^16^ Không phải ngoại lệ, BotW mang đến các năng lực cổ ngữ (ancient rune) Magnesis và Stasis giúp làm nổi bật những vật thể có thể tương tác (và kẻ địch) trong môi trường. Tuy nhiên, chúng không vận hành như một công cụ chỉ trỏ đơn thuần mà bao hàm những tính năng tinh vi hơn dựa trên “hệ thống vật lý” của game. Cùng với cổ ngữ Cryonis, tính năng bom hai dạng, và một thứ cũng phức tạp không kém được gọi là “hệ thống hoá học” (Fujibayashi, Takizawa, và Dohta 2017, TC 00:38:16–00:46:55) liên quan đến các nguyên tố tự nhiên, người chơi được trao vô vàn lựa chọn để thao tác với môi trường và tiếp cận các tình huống. “Hệ thống vật lý”, vốn dựa trên engine Havok Physics, tác động lên các vật thể về mặt va chạm và chuyển động, trong khi “hệ thống hoá học” xử lý sự biến đổi trạng thái — chẳng hạn nguyên tố lửa có thể thiêu cháy các vật thể làm từ vật liệu dễ cháy như vũ khí bằng gỗ, thực phẩm, hay chính Link (sđd.). Quan trọng hơn, các hệ thống này tương tác qua lại với nhau theo nhiều cách và có thể được vận dụng cho các câu đố trong đền thờ cũng như trên toàn bộ thế giới bên ngoài để chiến đấu, vượt khoảng cách, hay giải các câu đố môi trường khác.^17^ Chính tính toàn diện và không bị giới hạn mang tính hệ thống này làm nên sự độc đáo trong tương tác của BotW:

> Trong hầu hết các game, các nhà thiết kế định nghĩa thủ công một số lượng kết quả hoặc tương tác nhất định và cho phép người chơi chọn một trong số đó, điều này hạn chế tự do tương tác của người chơi và loại bỏ khả năng nảy sinh lối chơi đột sinh (emergent gameplay). Về mặt lý thuyết, trải nghiệm thú vị hơn sẽ đến với người chơi khi họ có nhiều tự do hơn trong việc quyết định cách tương tác với môi trường (Sweetser và Johnson 2004, 322).

Qua đó, người chơi trở nên gắn kết khi luôn phải suy nghĩ về cách giải một câu đố hoặc vượt qua một chướng ngại theo những phương thức hoàn toàn mới. Việc đi qua nhiều chế độ trải nghiệm thế giới game khác nhau trong lúc chơi cũng mang lại lợi ích cho người chơi. Luân phiên giữa chế độ văn hoá và chế độ sinh học, cảnh quan trong thế giới game điện tử có thể hoặc được tri giác và thưởng lãm vì vẻ đẹp của nó (cảnh quan như hình ảnh), hoặc được điều hướng phục vụ cho sự sinh tồn của chính mình (cảnh quan như môi trường) (Liboriussen 2008, 148). Chế độ thứ nhất ngày càng được phản ánh rõ nét dưới hình thức nhiếp ảnh trong game. Bởi việc sử dụng hệ thống vật lý trong BotW không phải lúc nào cũng nhằm mục đích sinh tồn và tiến triển cốt truyện, một phạm trù thứ ba — cảnh quan như sân chơi — dường như hoàn toàn khả dĩ cho kiểu tương tác này của người chơi, nơi họ thích thú nghịch ngợm với các cơ chế phức tạp của BotW ngay cả sau khi các nhiệm vụ đã hoàn tất (» Hình 5).

Phải thừa nhận rằng điều này tiệm cận với chế độ văn hoá, bởi các video và hướng dẫn thử nghiệm cơ chế thường được chia sẻ trên các nền tảng cộng đồng tương tự như những ảnh chụp màn hình đáng nhớ.^18^ Như Miguel Sicart chỉ ra, hệ thống luật chơi của một game tạo nên một không gian khả thể cho những tương tác tiềm năng (2008). Không gian này có thể trở nên tiêu cực nếu kỳ vọng của người chơi về những gì họ có thể làm và liệu họ có được tưởng thưởng cho điều đó hay không không được đáp ứng (Doan 2017). Với các hệ thống lồng ghép đa dạng của BotW, Nintendo đã thành công trong việc lấp đầy

*Hình 5. Các năng lực cổ ngữ mang lại khả năng ứng dụng vô cùng phong phú, biến Hyrule thành một cảnh quan như sân chơi. Ở đây, năng lực Magnesis được dùng để đưa một phương tiện tự chế bay cao lên không trung.*

![](img/cap-23.jpg)

không gian khả thể tiêu cực ở mức độ lớn bằng cách cung cấp vô số phương án tiếp cận vấn đề cùng những bí mật tưởng thưởng người chơi khi giải quyết được chúng, qua đó củng cố cảm giác tự chủ năng lực (self-efficacy). Chẳng hạn, người chơi có thể đốt cháy ớt cay để tạo ra luồng khí nóng đẩy chiếc dù lượn của Link bay vút lên cao. Nguyên tắc không thông báo tường minh cho người chơi biết điều gì là khả thi có thể khơi gợi cảm giác về cái cao cả — một thứ khác biệt với cái cao cả nảy sinh khi choáng ngợp trước thiên nhiên hùng vĩ. Daniel Vella lập luận về khái niệm cái cao cả mang tính chơi (ludic sublime): “Ngay cả sau khi quá trình chơi kéo dài đã dẫn tới sự tinh thông game, vẫn luôn còn ít nhất một kẽ hở cho khả năng bất ngờ và những khám phá sâu hơn nữa — và hệ quả là sự thấu hiểu mang tính vũ trụ của người chơi đối với game […] không bao giờ có thể khép lại hoàn toàn” (2015). Người chơi được truyền cảm hứng để gắn bó lâu dài với cả thế giới nội tại của game lẫn các cơ chế chơi, đồng thời khám phá những cơ chế đầy vui nhộn như cơn bão cucco.^19^ Những cơ chế ấy hoàn toàn không mang tính thiết yếu, cũng chẳng quá đỗi hữu ích, nhưng chúng đóng vai trò như phần thưởng cho sự khám phá xuất phát từ động lực nội tại và có thể tạo nên cảm nhận mạnh mẽ hơn về sự tự biểu đạt và quyền chủ động (agency) của người chơi. Khái niệm độ thoáng (airness) theo đó biểu hiện qua nhiều khía cạnh đan cài lẫn nhau, bao gồm một không gian khả thể rộng lớn và mức hình phạt thấp đối với việc thử và sai.^20^

Do BotW mang đến nhiều khả năng đa dạng để tiếp cận các mục tiêu hay tình huống cụ thể, ngay cả những khoảnh khắc tưởng chừng không có phần thưởng vẫn có thể thúc đẩy người chơi như những thử thách tự đặt ra.^21^ Vì vậy, việc lấp đầy không gian khả thể tiêu cực phụ thuộc vào sự cân bằng giữa động lực ngoại tại và động lực nội tại. Chẳng hạn, rương kho báu trong các đền thờ và doanh trại kẻ địch đóng vai trò như động lực ngoại tại. Bởi sau một thời gian chơi, những phần thưởng này hiếm khi còn được xem là giá trị, nên thường chính động lực nội tại của người chơi đã thôi thúc họ cứ tiến tới đó hoặc thử nghiệm xem liệu một điều hoàn toàn không liên quan đến tiến trình game có hoạt động hay không. Tính chất sandbox (hộp cát) với cảnh quan như sân chơi này cũng giúp BotW trở thành nền tảng cho vô số lượt chơi sáng tạo, chẳng hạn như lượt chơi thuần chay (vegan run) của Michelle Westerlaken (Westerlaken 2017; Farca, Lehner và Navarro-Remesal 2018, 6).

### Kết luận

Phân tích ở trên đã cho thấy khái niệm độ thoáng (airness) của BotW biểu thị sự khám phá được thực hiện vì chính bản thân sự khám phá, chứ không chỉ đơn thuần là di chuyển giữa các điểm mốc định sẵn được cấu trúc xoay quanh một vòng cung tự sự. Tự sự đóng khung các sự kiện, nhưng phần lớn lùi về hậu cảnh. Tiền đề này cho phép ba khía cạnh của độ thoáng mở ra trọn vẹn trong trải nghiệm chơi của BotW. Cả các nhiệm vụ (quest) phần lớn mang tính tuỳ chọn lẫn tấm bản đồ địa hình dùng để cá nhân hoá việc hệ thống hoá không gian game đều không hề bó buộc người chơi. Trái lại, dưới hình thức một cấu trúc khung toan (canvas), thế giới mở của Hyrule khuyến khích người chơi đi theo con đường riêng và tập trung vào nội dung game theo nhịp độ của chính họ. Tương tự, thiết kế thế giới khơi gợi một lối băng qua không gian khá cá nhân, trực tiếp và sự chiêm nghiệm khám phá không gian theo nghĩa của điều nhịp bằng tầm nhìn. Dù nhịp điệu hoá cái nhìn và chuyển động, thiết kế ấy vẫn thúc đẩy việc ra quyết định chủ động nhờ các cơ chế di chuyển của hình đại diện. Ở khía cạnh này, thiết kế không gian — bao gồm quy tắc tam giác và những ràng buộc dưới dạng mối đe doạ khí hậu — kiến tạo nên một hệ thống dẫn dắt mang tính tương tác ít gây áp đặt hơn các hình thức dẫn dắt người chơi trong không gian khác. Động lực nội tại trở thành động lực cốt lõi để tiến triển trong game. Điều này được hỗ trợ bởi các “hệ thống vật lý và hoá học” phức tạp cho phép người chơi kích hoạt những tương tác giữa các vật thể và nguyên tố, qua đó đồng thời tạo nên một cảnh quan như sân chơi để thử nghiệm nhiều chiến lược giải đố và xử lý tình huống chiến đấu khác nhau. Việc giữ cho không gian khả thể tiêu cực ở mức tối thiểu tỏ ra vô cùng hiệu quả bởi người chơi hiếm khi phải thất vọng về kỳ vọng của mình, và ngay cả sau nhiều giờ chơi, vẫn luôn còn những bí mật chờ được hé lộ. Tất cả những khía cạnh then chốt này của độ thoáng đã nâng tầm quyền chủ động và quyền năng ra quyết định của người chơi trên nhiều phương diện, đồng thời biến Hyrule thành một chốn đầy ắp cơ hội, nơi không chỉ có phong cảnh để khám phá mà còn có thật nhiều không khí để hít thở, cho phép người chơi tự mình phát hiện mọi điều có thể làm.

**Chú thích**

1. Từ đây về sau, The Legend of Zelda: Breath of the Wild sẽ được viết tắt là “BotW”.

2. Các năng lực cổ ngữ bao gồm Magnesis (di chuyển vật thể kim loại), Stasis (đóng băng vật thể trong thời gian và tích trữ động năng), Cryonis (tạo khối băng trồi lên từ mặt nước), và bom hình cầu/hình vuông (phát nổ).

3. Bởi các cấu trúc thế giới mở tương tự nhau này thậm chí lan rộng sang các thương hiệu game khác, Sterling đã đặt ra thuật ngữ “Ubisoft hoá” (“ubification”) (2018).

4. Sau khi rời khỏi khu vực hướng dẫn, đoạn phim cắt cảnh duy nhất có thể bỏ qua là màn dàn dựng trăng máu (blood moon), một cơ chế được dùng để hồi sinh các kẻ địch đã bị tiêu diệt sau một khoảng thời gian nhất định.

5. Chẳng hạn, Red Dead Redemption 2 dường như cần một sự định hướng khá chặt chẽ đối với nội dung tự sự, bởi thế giới nội tại của game và bản đồ thay đổi tương ứng theo diễn biến câu chuyện.

6. Ví dụ, trong một nhiệm vụ cụ thể ở Red Dead Redemption 2, nhân vật người chơi chỉ có thể đóng yên và trèo lên ngựa chứ không thể chải lông hay cho ngựa ăn nữa. Tương tự, việc lưu game thủ công không được phép trong lúc làm nhiệm vụ. Hạn chế tương đương duy nhất trong BotW là sự tương tác bên trong các đền thờ, nơi nhìn chung không thể leo trèo lên tường và các cấu trúc khác. Nếu không, việc thiết kế câu đố hẳn đã trở nên khó khăn hơn nhiều.

7. Khác với BotW, Red Dead Redemption 2 chỉ cung cấp một loại ký hiệu duy nhất để đánh dấu trên bản đồ, điều này khiến việc nhận diện các địa điểm khác nhau về sau trở nên rắc rối hơn.

8. Chẳng hạn, một nhiệm vụ đền thờ trong BotW yêu cầu người chơi có mặt tại một địa điểm nhất định vào một thời điểm nhất định, cụ thể là khi trăng máu mọc. Vì thời điểm xuất hiện trăng máu không thể biết trước chính xác, người chơi nên tiếp tục làm các việc khác cho đến khi phát hiện những dấu hiệu đầu tiên của trăng máu (các hạt màu đỏ và đen trong không khí cùng một hiệu ứng âm thanh đặc trưng), rồi mới di chuyển thật nhanh tới địa điểm đó — vốn nên được đánh dấu sẵn trên bản đồ từ trước.

9. Trong Far Cry 5, Ubisoft từ bỏ tính năng leo tháp và tự phản chiếu khi ám chỉ sự lặp lại nhàm chán của nó: khi nhân vật chính phải trèo lên một tháp phát sóng, một NPC thông báo với cả nhân vật chính lẫn người chơi rằng họ sẽ không phải trèo thêm bất kỳ ngọn tháp nào nữa.

10. Ít nhất có thể khẳng định điều này đối với lối chơi sử dụng chế độ gọi là pro HUD-mode của BotW, chế độ ẩn toàn bộ các thành tố giao diện ngoài thế giới truyện (ngoại trừ thanh máu dưới dạng các biểu tượng trái tim).

11. Rõ ràng, trong trường hợp của BotW, sự tiến triển không đạt được thông qua việc phát triển chỉ số nhân vật người chơi hay lên cấp, mà thông qua hiểu biết của người chơi về các hệ thống và năng lực của game. Như Farca, Lehner, và Navarro-Remesal chỉ ra, thiên nhiên và khí hậu đầy đe doạ trong BotW thậm chí có thể khơi gợi một trải nghiệm về cái cao cả (2018, 2). Sa mạc Gerudo là một môi trường đặc biệt khắc nghiệt, nơi nhiệt độ cực đoan và các cơn bão cát thậm chí còn vô hiệu hoá bản đồ, khiến người chơi — vốn quen dựa dẫm vào bản đồ — có thể rơi vào trạng thái mất phương hướng và căng thẳng. “Sự mênh mông của không gian game và những mê lộ của nó, tính Khác (Otherness) của các nhân vật và quái vật, cùng sự mờ đục của các cơ chế game — tầm nhìn hạn chế, sự thiếu vắng bản đồ, mối hiểm nguy thường trực từ nóng bức hay giá lạnh khiến người chơi chẳng bao giờ an tâm khám phá — biến Gerudo Desert gần như thành một ví dụ kinh điển về cách game có thể khơi gợi phản ứng cảm xúc và thẩm mỹ của cái cao cả” (sđd., 18). Như vậy, sự giới hạn tri thức do tấm bản đồ trục trặc gây ra trở thành một cơ chế tạm thời tước lại tiến trình của người chơi bằng cách nhắc nhở họ không được ỷ lại vào các thành tố giao diện dùng để hệ thống hoá thế giới game.

12. Về mặt văn hoá, các chế độ nhìn ngắm còn bắt nguồn từ xa hơn nữa, khi con người lần đầu tiếp xúc với những khung cảnh toàn cảnh (panoramic vista) trong các khu vườn cảnh quan nhân tạo (xem Cosgrove 2003).

13. Chẳng hạn, chế độ du lịch trong Assassin’s Creed Syndicate (Ubisoft Montreal, Quebec 2015) phô bày điều này một cách lộ liễu khi khuyến khích người chơi đắm chìm vào hoạt động ngắm cảnh thụ động, gợi nhớ đến những thước phim phantom ride (góc nhìn gắn mũi tàu) cuối thế kỷ XIX với máy quay đặt ở đầu đoàn tàu hoả.

14. Hạt Korok là những vật phẩm sưu tầm có thể dùng để mở khoá thêm ô chứa đồ trong túi trang bị. Các Korok xuất hiện khắp Hyrule, mỗi Korok thuộc về một trong số vài loại câu đố như nhận diện quy luật. Ví dụ, có ba cây táo và một cây trong số đó có nhiều quả hơn hai cây còn lại. Người chơi cần hái bớt những quả táo thừa để khớp với bố cục của hai cây kia.

15. Lý thuyết của Appleton đề cập đến hành vi cố hữu của con người trong việc tìm kiếm và đánh giá cảnh quan về mặt thẩm mỹ theo một nền tảng biểu tượng ba chiều: những không gian tầm nhìn có thể được đánh giá từ những không gian trú ẩn, nơi con người có thể giữ mình an toàn và ẩn khuất trước nhiều loại mối nguy khác nhau (1975, 73, 82). Christopher W. Totten đã thừa nhận nguyên lý này trong thiết kế game (2014, 211–12).

16. Witcher Senses trong The Witcher 3: Wild Hunt (CD Projekt Red 2015), thiết bị Focus trong Horizon Zero Dawn, Eagle Vision trong loạt game Assassin’s Creed, Eagle Eye trong Red Dead Redemption 2, NetHack View trong Watch Dogs (Ubisoft Montreal 2014), và chức năng quét trong Marvel’s Spider-Man.

17. Điều này phá vỡ các quy ước của loạt game The Legend of Zelda, bởi trong các phiên bản trước, người chơi thường được cung cấp những vật phẩm chủ yếu chỉ cần thiết cho một hệ thống hầm ngục (dungeon) cụ thể duy nhất.

18. Ở điểm này, ranh giới giữa lối chơi có chủ đích và lối chơi vượt rào trở nên mờ nhạt, bởi cổ ngữ Stasis được sử dụng dày đặc trong các màn chơi tốc độ (speedrun) nhằm giúp người chơi vượt qua những khoảng cách lớn cực kỳ nhanh chóng. Aarseth gọi những thực hành chơi không nằm trong ý định và dự liệu của nhà phát triển là mang tính vượt rào (transgressive), đối lập với hình dung và kỳ vọng của nhà phát triển về người chơi như một “người chơi hàm ẩn” (implied player) (2007, 132).

19. Nếu hình đại diện đang ôm một con gà cucco khi bị kẻ địch tấn công, con cucco đó có thể triệu hồi cả một đàn gà và trong trường hợp lý tưởng, chúng sẽ lao vào tấn công kẻ địch.

20. Chẳng hạn, trong Red Dead Redemption 2, chiến đấu có thể trở nên khá lặp lại và thiếu sáng tạo. Dù có sẵn nhiều loại vũ khí khác nhau, vẫn tồn tại những cơ chế khiến người chơi nản lòng khi muốn theo đuổi lối chiến đấu sáng tạo hơn: sau màn hình thua cuộc (game-over) ngoài phạm vi nhiệm vụ, nhân vật người chơi sẽ không hồi sinh lại ở cùng vị trí cũ, con ngựa có thể đã chết vĩnh viễn trong quá trình đó, và thậm chí tiền cũng bị trừ đi. Hệ quả là người chơi theo đúng nghĩa đen phải trả giá cho sự táo bạo.

21. Graeme Kirkpatrick chắt lọc bản chất của một game điện tử thành “một thử thách được lựa chọn tự do và được quy định thông qua những luật lệ không thiết yếu” (2013, 42). Có thể lập luận rằng những game được giới phê bình ca ngợi và thành công vang dội về mặt thương mại như Minecraft (Mojang 2009) và Grand Theft Auto V (Rockstar North 2013) trở nên phổ biến đến vậy không phải nhờ giá trị tự sự, mà bởi chúng mang lại những thế giới rộng lớn, sống động mang tính chất sandbox, khuyến khích người chơi sáng tạo trong suốt một thời gian dài. Hai game này nằm trong nhóm ba game bán chạy nhất thế giới (Sirani 2019).

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1–5: Screenshots by the author (Wii U, Nintendo 2017).
:::

*Danh mục game*

::: {.biblio}
Assassin’s Creed series (Ubisoft 2007-2020).
:::

::: {.biblio}
Assassin’s Creed (Ubisoft Montreal, Ubisoft 2007).
:::

::: {.biblio}
Assassin’s Creed Odyssey (Ubisoft Montreal, Quebec, Ubisoft 2018).
:::

::: {.biblio}
Assassin’s Creed Syndicate (Ubisoft Montreal, Quebec, Ubisoft 2015).
:::

::: {.biblio}
Far Cry 5 (Ubisoft Montreal, Toronto, Ubisoft 2018).
:::

::: {.biblio}
Grand Theft Auto V (Rockstar North, Rockstar Games 2013).
:::

::: {.biblio}
Horizon Zero Dawn (Guerilla Games, Sony Interactive Entertainment 2017).
:::

::: {.biblio}
The Legend of Zelda: Breath of the Wild (Nintendo, Nintendo 2017).
:::

::: {.biblio}
The Legend of Zelda series (Nintendo, Nintendo 1986-2019).
:::

::: {.biblio}
Marvel’s Spider-Man (Insomniac Games, Sony Interactive Entertainment 2018).
:::

::: {.biblio}
Minecraft (Mojang, Microsoft Studios, Mojang, Microsoft Studios 2009).
:::

::: {.biblio}
Red Dead Redemption (Rockstar San Diego, Rockstar Games 2010).
:::

::: {.biblio}
Red Dead Redemption 2 (Rockstar Studios, Rockstar Games 2018).
:::

::: {.biblio}
Watch Dogs (Ubisoft Montreal, Ubisoft 2014).
:::

::: {.biblio}
The Witcher 3: Wild Hunt (CD Projekt Red, CD Projekt Red 2015).
:::

::: {.biblio}
Watch Dogs (Ubisoft Montreal, Ubisoft 2014).
:::

*Tài liệu*

::: {.biblio}
Aarseth, Espen. 2005. “From Hunt the Wumpus to EverQuest: Introduction to Quest Theory.” In Entertainment Computing—ICEC 2005: 4th International Conference, edited by F. Kishino, Y. Kitamura, H. Kato, and N. Nagata. Sanda, September 19–21. Conference Proceedings, 496–506. Lecture Notes in Computer Science Berlin 3711. Heidelberg: Springer.
:::

::: {.biblio}
———. 2007. “I Fought the Law: Transgressive Play and The Implied Player.” In Situated Play: Proceedings of the DIGRA 2007 Conference, Tokyo, September 24–28, Conference Proceedings, 130–33. Accessed October 24, 2019. http://www.digra.org/digital-library/publications/i-foughtthe-law-transgressiveplay-and-the-implied-player/.
:::

::: {.biblio}
Anonymous, Nintendo. 2017. “The Making of The Legend of Zelda: Breath of the Wild Video—Open-Air Concept.” YouTube video 10:41, posted March 14. Accessed September 26, 2019. https://www.youtube. com/watch?v=vLMGrmf4xaY.
:::

::: {.biblio}
Appleton, Jay. 1975. The Experience of Landscape. Chichester, New York: Wiley.
:::

::: {.biblio}
Bonner, Marc. 2019. “Piercing all Layers of the Anthroposphere: On Spatialization and Architectural Possibilism in Hitman.” In Architectonics of Game Spaces: The Spatial Logic of the Virtual and Its Meaning for the Real, edited by Andri Gerber and Ulrich Götz, 215–32. Munich: transcript.
:::

::: {.biblio}
———. 2018. “On Striated Wilderness and Prospect Pacing: Rural Open World Games as Liminal Spaces of the Man-Nature Dichotomy.” Proceedings of the 2018 DiGRA International Conference: The Game is the Message, University of Turin, July 25–28, Conference Proceedings, 1–18. Accessed October 24, 2019. http://www.digra.org/digital-library/publications/on-striatedwilderness-and-prospect-pacing-rural-openworld-games-as-liminal-spaces-of-the-mannature-dichotomy/.
:::

::: {.biblio}
Chapman, Adam. 2016. Digital Games as History. How Videogames Represent the Past and Offer Access to Historical Practice. New York: Routledge.
:::

::: {.biblio}
Cosgrove, Denis. 2003. “Landscape and the European Sense of Sight: Eyeing Nature.” In Handbook of Cultural Geography, edited by Kay Anderson, Mona Domosh, Steve Pile, and Nigel Thrift, 249–68. London: Sage Publications.
:::

::: {.biblio}
Doan, Daniel. 2017. “How to Use Negative Possibility Space to Improve Your Game’s Design.” The Game Development Library, by Black Shell Media, July 14. Accessed October 27, 2019. https://gamedevlibrary.com/how-to-usenegative-possibility-space-to-improve-yourgames-design-779ae7a58e5c.
:::

::: {.biblio}
Farca, Gerald, Alexander Lehner, and Victor Navarro-Remesal. 2018. “Regenerative Play and the Experience of the Sublime in The Legend of Zelda: Breath of The Wild.” Paper presented at the Philosophy of Computer Games Conference 2018 as part of the Triple Game Studies Conference, ITU Copenhagen, August 13–15.
:::

::: {.biblio}
Fujibayashi, Hidemaro, Takuhiro Dohta, and Satoru Takizawa. 2017. “Breaking Conventions with The Legend of Zelda: Breath of the Wild.” Game Developers Conference 2017, San Francisco, February 27–March 3, Conference Proceedings. Accessed October 27, 2019. https://www. gdcvault.com/play/1024562/Changeand-Constant-Breaking-Conventions.
:::

::: {.biblio}
Kirkpatrick, Graeme. 2013. Computer Games and the Social Imaginary. Cambridge: Polity.
:::

::: {.biblio}
Klevjer, Rune. 2012. “Enter the Avatar: The Phenomenology of Prosthetic Telepresence in Computer Games.” In The Philosophy of Computer Games, edited by John Richard Sageng, Hallvard Fossheim, and Tarjei Mandt Larsen, 17–38. Dordrecht, Heidelberg, New York: Springer.
:::

::: {.biblio}
Kohler, Chris. 2017. “Breath of the Wild’s Biggest Design Secret: Lots of Triangles.” Kotaku (Website), October 3. Accessed January 19, 2020. https://kotaku.com/breath-of-the-wilds-biggest-design-secretlots-of-tria-1819113140.
:::

::: {.biblio}
Liboriussen, Bjarke. 2008. “The Landscape Aesthetics of Computer Games.” In Conference Proceedings of the Philosophy of Computer Games 2008, edited by Stephan Günzel, Michael Liebe, and Dieter Mersch. Potsdam, May 8–10. Conference Proceedings, 144–155. Potsdam: Potsdam University Press. Accessed January 19, 2020. https://www.researchgate.net/publication/261555002\_The\_Landscape\_Aesthetics\_ of\_Computer\_Games.
:::

::: {.biblio}
Rotzetter, Francine. 2018. “Nonverbal Guidance Systems: Seamless Player-leading in Openworld Games.” In Games and Rules: Game Mechanics for the “Magic Circle,” edited by Beat Suter, Mela Kocher, and René Bauer, 169–89. Bielefeld: transcript.
:::

::: {.biblio}
Sicart, Miguel. 2008. “Defining Game Mechanics.” Game Studies 2, December. Accessed January 19, 2020. http://gamestudies.org/0802/articles/sicart.
:::

::: {.biblio}
Sirani, Jordan. 2019. “Top 10 Best-Selling Video Games of All Time.” IGN (Website), April 19. Accessed October 30, 2019. https://www.ign.com/articles/2019/04/19/top-10-best-selling-video-games-of-all-time.
:::

::: {.biblio}
Sterling, Jim. 2018. “Ubification (The Jimquisition).” YouTube video 17:49, posted April 2. Accessed October 27, 2019. https://www.youtube.com/watch?v= bYfYLR2PL68.
:::

::: {.biblio}
Sweetser, Penelope, and Daniel Johnson. 2004. “Player-Centred Game Environments: Assessing Player Opinions, Experiences, and Issues.” In Entertainment Computing—ICEC 2004: 3rd International Conference, edited by Matthias Rauterberg. Eindhoven, September 1–3, Conference Proceedings, 321–32. Lecture Notes in Computer Science 3166. Berlin, Heidelberg: Springer.
:::

::: {.biblio}
Totten, Christopher W. 2014. An Architectural Approach to Level Design. Boca Raton, London, New York: CRC Press.
:::

::: {.biblio}
Urry, John. 1990. The Tourist Gaze: Leisure and Travel in Contemporary Societies. London: Sage Publications.
:::

::: {.biblio}
Vella, Daniel. 2015. “No Mastery Without Mystery: Dark Souls and the Ludic Sublime.” Game Studies 1, July. Accessed January 19, 2020. http://gamestudies.org/1501/articles/vella.
:::

::: {.biblio}
Westerlaken, Michelle. 2017. “Self-Fashioning in Action: Zelda’s Breath of the Wild Vegan Run.” Paper presented at the Philosophy of Computer Games Conference, Kraków, Poland, November 28—December 1. Accessed January 19, 2020. https://gamephilosophy2017.files.wordpress. com/2017/11/westerlaken\_pocg17.pdf.
:::

::: {.biblio}
Wuollett, Nicholas. 2017. “Zelda BotW CEDEC 2017 English Summary,” Compilated Twitter Posts of Matt Walker on the Presentation by Fujibayashi Hideyuro and Makoto Yonezu at Computer Entertainment Developers Conference 2017, October 3, last updated October 4, 2017. Accessed January 24, 2020. https://drive.google.com/file/d/0Bz\_ UmRDesMyvQkdOWV9rVjlKaDQ.
:::

## Mê cung: Game kỹ thuật số như phương tiện ra quyết định

*Rolf F. Nohr*

Tóm tắt Mê cung là một ẩn dụ, một ‘nguyên mẫu’ và một thực hành học (praxeology) của trò chơi. Nó là một cấu tạo lưỡng nghĩa, vừa mang lại sự định hướng vừa gây mất phương hướng. Nó khơi gợi việc tìm đường đồng thời chặn đứng con đường (tuyến tính). Nó giới hạn chủ thể và vận hành như một cỗ máy huấn luyện (hay: uốn nắn), nhưng đồng thời lại kích thích sự bứt phá và đột phá. Nó là ẩn dụ cho trải nghiệm cá nhân trước những đòi hỏi quá tải, và coi mê lộ như một hàm chức năng của trật tự. Game máy tính cần được hiểu như một mê cung thường trực. Bài viết này tập trung vào hình tượng và thực hành ra quyết định. Do đó, trung tâm của game kỹ thuật số không phải là bất kỳ dạng tự sự đang mở ra nào, mà là lao động của chủ thể người chơi với thuật toán—nỗ lực không ngừng nhằm thấu hiểu các thuật toán và ‘vận hành’ chúng một cách chính xác để giành chiến thắng trong trò chơi.

Từ khoá Mê cung, quyết định, không gian game, văn hoá thuật toán

### Dẫn nhập

Khởi đi từ ý niệm rằng game kỹ thuật số tồn tại trong một dạng quan hệ mang tính ‘bái vật’ với không gian và tô-pô (xem Nohr 2006), bài viết này sẽ suy ngẫm về hình tượng mê cung trong mối liên hệ với game máy tính. Tôi muốn lập luận rằng trật tự không gian của mê cung không chỉ là một trật tự thực dụng của không gian trong mối quan hệ với trò chơi (theo nghĩa giới hạn, dẫn dắt hay điều hướng hành động), mà còn là một kiến trúc theo nghĩa chuyển dịch và vật chất hoá quá trình ra quyết định, như có thể thấy qua góc nhìn từ trên xuống đối với thế giới game của Pac-Man (Namco 1980) (» Hình 1). Chương này sẽ tập trung chủ yếu vào kiến trúc của quyết định—thứ được mã hoá vào cấu hình không gian—và ít tập trung hơn vào bản thân tính không gian của trò chơi. Ý niệm rằng không gian game được thiết kế và cấu trúc theo nhiều cách khác nhau không phải là điều mới mẻ, và việc tạo ra ‘tính bí ẩn hoá’ cho nó bằng mê cung và mê lộ cũng vậy. Vì thế, thay vì coi mê cung là những kiến trúc thuần tuý trong không gian game, tôi muốn hiểu chúng như những kỹ thuật kiến tạo chủ thể. Mê cung là một ẩn dụ trung tâm của trò chơi. Nó là một cấu tạo lưỡng nghĩa của cả sự định hướng lẫn mất phương hướng. Nó mời gọi người ta tìm đường, đồng thời chặn đứng con đường (thẳng). Nó giới hạn chủ thể và là một công cụ huấn luyện—nhưng cũng kích thích sự lật đổ và giải phóng. Nó là ẩn dụ cho trải nghiệm cá nhân về tình trạng quá tải (như Theseus) cũng như cho trải nghiệm làm hiển lộ một trật tự siêu cá nhân (như Ariadne). Tuy nhiên, ở đây tôi muốn lập luận rằng mê cung cần được hiểu như một kiến trúc của quyết định. Nó là thực tại được vật chất hoá của một tính hợp lý ra quyết định mang tính thuật toán đặc thù. Vì vậy, luận điểm trung tâm của chương này là (một số) trò chơi điện tử cần được hiểu như một mê cung thường trực và do đó như những ‘cỗ máy huấn luyện ra quyết định’.

*Hình 1. Mê cung như thế giới game trong Pac-Man.*

![](img/cap-24.jpg)

### Chủ nghĩa bái vật không gian

Các trò chơi dường như bị chi phối một cách nổi bật bởi bản đồ, những không gian khép kín hay những cảnh quan trải rộng mời gọi người ta dạo bước xuyên qua chúng. Trò chơi—và đây hiển nhiên là một trong những chủ đề trung tâm của cuốn sách này—dường như sử dụng không gian như khoảnh khắc cốt lõi của tự sự và chức năng của nó. Làm chủ không gian game chính là ‘lao động ergodic’ (Aarseth 1997) giúp đưa bản thân việc chơi game máy tính (như một trải nghiệm) vào hiện hữu. Nhưng ‘lao động với không gian game’ này xứng đáng được phân tích kỹ lưỡng hơn—đơn giản là vì mối tương quan rất đặc thù giữa luật chơi, thế giới game và gameplay tạo thành những tính hợp lý hành động khác nhau và đặc thù qua những cách biểu đạt khác nhau. Mỗi kiến trúc cụ thể của không gian game đều có tính hợp lý (mang tính diễn ngôn) riêng của nó. Đối với mê cung, có một phương thức hành động (hay trải nghiệm) rất đặc thù dường như giữ vai trò trung tâm ở đây: phương thức khám phá. Theo ý niệm về lao động ergodic, việc chơi một trò chơi điện tử (và đặc biệt là tương tác với tô-pô của nó) gắn bó sâu sắc với phương thức hành động. Để phục vụ cho lập luận của mình, chúng ta sẽ xem xét phương thức khám phá trong điều kiện của một không gian bị che giấu và cản trở. Thể loại game phiêu lưu không phải là thể loại duy nhất bị chi phối bởi “cử chỉ”^1^ khám phá không gian. Những cánh cửa và lối đi mới liên tục mở ra thêm những địa hình được xây dựng tuyến tính, quanh co hoặc dạng mê cung, vốn ban đầu tự trình hiện như những ‘khoảng trắng’, như những không gian trừu tượng bị bao phủ bởi cái gọi là ‘sương mù chiến tranh’ (fog of war). Chính hành động không gian của người chơi—việc bước đi, làm chủ, chiến đấu hay giải đố—biến đổi những không gian trừu tượng này thành một cảnh quan cảm tính. Trong các game bắn súng góc nhìn thứ nhất và thứ ba, tình hình thường cũng tương tự. Ở đây, những không gian rối rắm này đơn giản là phải bị chiếm hữu: một khi đã được giải phóng khỏi các NPC thù địch, một không gian khi ấy không chỉ được phát hiện trong địa hình của trò chơi mà còn bị chinh phục (Gunzenhäuser 2002, 6). Tóm lại: tính vật chất của không gian game vốn thực chất là vô hình—điều cần thiết để hình thành hàng hoá—đã bái vật hoá trò chơi (và không gian của nó), biến nó thành một thứ tưởng chừng như tự nhiên (Nohr 2006). Theo tôi, đặc biệt là điểm cuối cùng này—sự tự nhiên hoá trò chơi (và không gian game)—có thể được chứng minh bằng cách quan sát kỹ lưỡng mê cung.

### Thực dụng học của mê cung

Dưới đây, tôi muốn tập trung vào một cấu trúc rất đặc thù, và—theo tôi—mang tính mô hình mẫu cũng như tính thiết chế (dispositive), vốn mang tính không gian nhưng cũng vượt ra ngoài không gian (game) và địa hình: đó là mê cung. Những đặc điểm cốt lõi của một mê cung là gì? Tôi muốn định nghĩa mê cung như sau:

—

Một số lượng hữu hạn các lối đi dẫn từ lối vào tới một đích đến; —

Các lối đi được tổ chức theo một cấu trúc (ít nhiều) nhị phân; —

> Đích đến là một lời hứa: khi bước vào mê cung, thường không rõ điều gì đang chờ đợi chúng ta ở cuối con đường;

—

> Lối đi của mê cung được tổ chức như một đường vòng: một mê cung chứa đựng khoảng cách tối đa trong giới hạn khép kín của nó;

—

> Mê cung khơi gợi sự bất định: ngõ cụt luôn có thể xảy ra, đường vòng là điều dễ gặp, và việc chạm tới đích đôi khi đơn giản chỉ có nghĩa là phải quay đầu trở lại;

—

Mê cung là một bài toán bí ẩn của không gian; —

> Mê cung biến đổi không gian trừu tượng, được tính toán thành một thứ có thể được trải nghiệm một cách chủ quan.

Trong tiếng Anh, hai thuật ngữ ‘labyrinth’ (mê cung) và ‘maze’ (mê lộ) phần lớn được dùng đồng nghĩa với nhau. Tuy nhiên, do lịch sử lâu dài của việc biểu đạt Mê cung thần thoại theo dạng đơn lộ (unicursal), nhiều học giả đương đại tuân theo sự phân biệt giữa hai khái niệm này (chẳng hạn Kern 2000, 53ff). Trong cách dùng chuyên biệt này, thuật ngữ ‘mê lộ’ dùng để chỉ một câu đố phức tạp, phân nhánh, đa lộ (multicursal) với các lựa chọn về lối đi và phương hướng, trong khi một ‘mê cung’ đơn lộ chỉ có một con đường duy nhất dẫn tới trung tâm. Theo nghĩa này, một mê cung có lộ trình rành mạch đi vào trung tâm và quay ra mà không đặt ra thách thức định hướng nào (chẳng hạn Saward 2017). Tôi sẽ bỏ qua sự phân biệt—vốn khá quan trọng—này, bởi nó phân loại cái nhìn tổng quan chứ không phải quá trình sử dụng: khi bước vào một mê cung, thoạt đầu người ta không biết mình đang bước vào một không gian gấp khúc đa lộ hay đơn lộ. Tri thức này chỉ xuất hiện sau khi (hoặc trong trường hợp tốt nhất là: trong khi) sử dụng mê cung. Và ở đây, tôi chủ yếu quan tâm đến mê cung trong quá trình sử dụng. Khi chỉ ra ý niệm về mê cung trong quá trình sử dụng, chúng ta nhấn mạnh đặc tính trình diễn (performative) của nó. Mê cung là một kiến trúc làm cho các quyết định trở nên rạch ròi. Trái hay phải, có hay không. Mê cung trong game biến người chơi thành Theseus, trang bị sợi chỉ của Ariadne và một thanh kiếm, đi tìm Minotaur. Mê cung là sự giản lược và chọn lọc. Về bản chất, mê cung là một mục đích luận.^2^ Mê cung tổ chức hành động của người chơi theo một mục đích. Nó dẫn hướng con đường và hành động về phía một ý nghĩa duy nhất: trận đánh trùm chống lại Minotaur ở cuối con đường. Thêm vào đó, mê cung gợi lên một khái niệm rõ ràng về chủ thể. Chủ thể bị mê cung kiểm soát—hoặc bị xử lý bởi địa hình của nó. Và sự rõ ràng thuần khiết của mê cung (cả tô-pô lẫn kiến trúc của nó) phản chiếu quá trình xử lý ẩn giấu, sự tính toán và cả thuật toán đang vận hành ‘đằng sau’ ‘giao diện’ của mê cung trong game.

### Thực dụng học của việc ra quyết định

Nếu chỉ tập trung duy nhất vào bình diện hành động của trò chơi (và mê cung), chúng ta tạm thời bỏ qua các thành tố khác của hành vi chơi game (chẳng hạn bình diện mỹ học). Tuy nhiên, tôi cho rằng điều này có ý nghĩa bởi theo tôi, chính ở bình diện hành động này mà khoảnh khắc tác động trung tâm của trò chơi được tạo ra (hiệu ứng chủ thể), và do đó các vấn đề về mỹ học, tự sự hay sự đắm chìm rốt cuộc đều là những vấn đề thuộc về thực tại hành động của người chơi. Bình diện hành động này được định hình một cách cốt lõi bởi không gian mang tính mê cung vốn thấm đẫm thuật toán. Kiến trúc đích thực của mê cung vì vậy là một dạng hệ thống hỗ trợ ra quyết định. Mê cung dàn dựng việc ra quyết định như khoảnh khắc trung tâm của tiến trình chơi game: trước mỗi cánh cửa, cùng một câu hỏi lại nảy sinh: trái, hay phải? Về nguyên tắc, mê cung dàn dựng quá trình ra quyết định như một hành vi hành động thường được tổ chức dưới dạng nhị phân và hướng tới một mục tiêu cuối cùng. Chẳng hạn, The Stanley Parable (Galactic Café 2013) là một trong những màn nhại hài hước nhất về logic nhị phân này (» Hình 2). Hành vi hành động này quyết định trò chơi về mặt thực chất chứ không chỉ về mặt hình thức. Ý niệm chính về việc ra quyết định trong mê cung cần được hiểu theo nghĩa rộng hơn như một công nghệ truyền thông báo trước bản chất vận hành của văn hoá kỹ thuật số.

Theo nghĩa đó, một số quy trình hình thức trong truyền thông kỹ thuật số phải được đọc như các quy trình kỷ luật, buộc người dùng rơi vào một phương thức ra quyết định đặc thù, tương tự như quyết định trong mê cung. Ở đây, các quyết định bị thu hẹp—bởi những giới hạn của mã lệnh và thuật toán—vào một không gian khả thể chật hẹp và rạch ròi. Đây chính là nơi khai sinh tình trạng không có lựa chọn thay thế (“Alternativlosigkeit”). Việc sử dụng các hệ thống hỗ trợ ra quyết định được trung giới hoá như vậy diễn ra trong những điều kiện do thuật toán xác định. Nhà lý thuyết truyền thông người Đức Hartmut Winkler nói về những quyết định bị “đóng đường hầm” (tác giả dịch từ tiếng Đức, 2016, 218), vốn được định hình sẵn và bị giới hạn trong một không gian chuẩn bị quyết định đã được lập trình, biến máy tính thành một phương tiện của chữ ‘hoặc’:

> Sự hiện thực hoá cơ bản nhất của chữ ‘hoặc’ là công tắc […]; và đây là nền tảng của toàn bộ phần cứng máy tính—ban đầu là bóng bán dẫn chuyển mạch, rồi sau đó kết hợp thành các mạch tích hợp. Các bộ xử lý máy tính ngày nay là những hệ thống gồm hàng tỷ công tắc, có đặc điểm là chúng không chỉ đóng ngắt các dòng tín hiệu mà bản thân chúng cũng bị đóng ngắt bởi các dòng tín hiệu […]. Về phương diện này, không có gì đáng ngạc nhiên khi chữ ‘hoặc’ gần gũi với máy tính hơn chữ ‘và’; và cùng với công tắc, hình ảnh những con đường và ngã rẽ một lần nữa quay trở lại […] bởi một hạng mục chỉ có thể được chuyển mạch nếu trước đó nó đã được cài đặt như một công tắc/phần cứng (tác giả dịch từ tiếng Đức, sđd., 221).^3^

*Hình 2. “Khi Stanley đi tới hai cánh cửa đang mở, anh ta bước vào cánh cửa bên trái” (Galactic Café 2013).*

![](img/cap-25.jpg)

Winkler chỉ ra cách việc ra quyết định trong mê cung như một ‘phương tiện truyền thông’ tước bỏ khỏi quá trình ra quyết định các chiều kích thực hành học và nhận thức luận của nó. Tự do lựa chọn trong game máy tính tương tự như lời hứa về tự do lựa chọn của người tiêu dùng (như trong mua sắm trực tuyến):

> Nó trở thành một sự cưỡng bách máy móc khi liên tục phải lựa chọn một cách ‘tự do’. Ý niệm tư duy là: Ai cũng muốn được thông tin đầy đủ, ai cũng muốn được ‘tự do’, được lựa chọn giữa 8.448 chiếc quần jeans, bàn chải đánh răng, gói bảo hiểm khác nhau v.v.… (tác giả dịch từ tiếng Đức, Schröter 2015, 131).^4^

Điều thú vị là người chơi một game dạng mê cung bị đẩy vào một không gian quyết định tương tự (nhưng đồng thời mang tính thuật toán—xem bên dưới). Tuy nhiên, quyết định trong game khác biệt căn bản với hành vi lựa chọn khi mua sắm trên Amazon. Trong game kỹ thuật số, mọi quyết định đều có hệ quả tức thì.

### Quyết định: Giới hạn, trì hoãn, hợp lý hoá

Chúng ta có thể mô tả tính hợp lý của những quyết định được khơi gợi bởi lối đi mê cung trong trò chơi như thế nào? Ý niệm (mang tính diễn ngôn) đặc thù về việc ra quyết định mà chúng ta đối mặt trong các thực tại kỹ thuật số là ý niệm về kỹ thuật văn hoá (“Kulturtechnik”). Nói chính xác hơn: ra quyết định là một chiến lược để đối phó với những thực tại phức tạp. Điều này chủ yếu là vì mỗi xã hội đều phát triển những kỹ thuật văn hoá nhất định để ứng phó với tính phức tạp. Một mô tả chính xác hơn về kỹ thuật văn hoá của việc ra quyết định có thể được tóm gọn như sau: đưa ra một quyết định luôn có nghĩa là loại trừ các lựa chọn thay thế. Định nghĩa thực dụng này là phần cơ bản của hầu hết các lý thuyết quyết định: trong khuôn khổ lý thuyết quyết định, thuật ngữ ‘quyết định’ được định nghĩa rộng đến mức bao hàm mọi hành vi lựa chọn. Nói chung, quyết định là “việc chọn lựa (ít nhiều có ý thức) một trong nhiều phương án hành động khả dĩ” (Laux 2005, 1). Về mặt lý tưởng, điều này có nghĩa là rút gọn một tập hợp các hướng hành động khả dĩ dựa trên một trật tự tri thức cụ thể trong một quy trình hợp lý đến điểm ‘không còn lựa chọn thay thế’. Sự rút gọn này cùng với ‘mô phỏng’ mang tính hoạch định về các hành động và hệ quả sẽ xác định những phương án hành động ‘đúng đắn’. Một cách tiếp cận như vậy—vốn rõ ràng quy chiếu đến một khái niệm rất cụ thể về tính hợp lý—là một thiết lập mang tính diễn ngôn. Mặt khác, theo Niklas Luhmann, lối tư duy này bao hàm một sự chuyển hoá có định hướng theo thời gian đối với các thực tại tri giác (2018, 122–46). Một khi quyết định đã được đưa ra, nó loại bỏ các lựa chọn thay thế từng hiện hữu tại thời điểm ra quyết định—nó xoá bỏ quá khứ.

> Do đó, mẫu số chung của tính tự sinh (autopoiesis) trong việc ra quyết định là sự bất định, sự bất định đi kèm viễn cảnh của sự bất định. Trong phần tiếp theo, vì vậy chúng tôi cũng sẽ nói về sự hấp thụ bất định—không chỉ theo nghĩa sự bất định ngày càng bị giảm thiểu mà còn theo nghĩa sự bất định đồng thời được tích tụ thêm, và qua đó được làm mới. […] Như vậy, bằng cách cố định kết quả của quá khứ như một lựa chọn thay thế, một quyết định tạo ra một tương lai bất định. Bằng cách trình hiện đồng thời một tính đa bội các khả năng, nó tạo ra sự vô tri về việc mọi thứ sẽ tiếp diễn ra sao (sđd., 132).

Sự hồi cố phóng đại quyết định mà chúng ta đã đưa ra thành một quyết định được hợp thức hoá một cách hợp lý—dựa trên sự vắng mặt của các lựa chọn thay thế (trước đây). Tuy nhiên, một tính hợp lý quyết định như vậy trong trò chơi chỉ mang tính mong manh. Chúng ta đều nhận thức rõ những hiệu ứng kết luận như vậy của các quyết định trọng đại mà mình phải đưa ra trong game. Chẳng hạn: Cứu ai khi chơi màn chơi Virmire trong Mass Effect (BioWare 2007)? Mass Effect chắc chắn là một trong những loạt game máy tính (2007–2012) trong những năm gần đây ngay từ đầu đã nỗ lực khiến người chơi ý thức được các quyết định của họ trong game quan trọng đến mức nào và những quyết định ấy (được cho là) sẽ kéo theo hệ quả gì. Dĩ nhiên, phần lớn điều này chẳng qua chỉ là tiếp thị khéo léo: rất ít tình huống ra quyết định được dàn dựng công phu thực sự làm thay đổi đáng kể gameplay thực tế. Tuy vậy, loạt game này luôn dàn dựng thành công các quyết định cá nhân như những trải nghiệm có ý nghĩa. Ví dụ, tại thời điểm vừa nêu trong game, nơi avatar của người chơi là Shepard phải quyết định xem sẽ cứu ai trong hai NPC: Kaidan Alenko hay Ashley Williams. Toàn bộ cách dàn dựng dồn dập hành động của level này dồn người chơi vào một tình thế mà họ gần như bị thôi thúc một cách cưỡng bức phải tìm cách cứu cả hai nhân vật. Suốt nhiều giờ chơi trước đó, người chơi đã dành rất nhiều thời gian bên cả hai người họ: Họ được thiết kế đầy thiện cảm và có thể đã được người chơi phát triển và cá nhân hoá thông qua việc lên cấp và đạt thành tựu. Và đột nhiên, hệ thống mê cung của level buộc người chơi phải quyết định hy sinh ai trong hai NPC được mình chăm chút đó. Quyết định trọng đại này được dàn dựng thành một quyết định về hướng chạy: nếu avatar Shepard chạy sang trái, anh ta cứu người này, nếu chạy sang phải, nhân vật kia sẽ sống sót (» Hình 3). Dù cố gắng chạy nhanh đến đâu về hướng còn lại sau khi đã cứu một nhân vật, Shepard cũng chỉ có thể bất lực chứng kiến cái chết của người kia. Ở đây, hành vi ra quyết định bị đẩy lên thành một sự hy sinh đầy kịch tính, đặt người chơi vào một tình thế kiểu Cựu Ước: đứng vào vị trí của Abraham, người chơi phải hiến tế một trong hai đứa con Isaac của mình—luôn nuôi hy vọng rằng lần này giọng nói của Thượng đế cũng sẽ ngăn cuộc hiến tế vào giây

*Hình 3. Quyết định cứu ai trong màn chơi Virmire của Mass Effect.*

![](img/cap-26.jpg)

cuối cùng—cho đến khi người chơi buộc phải nhận ra rằng, vào thời điểm này, trò chơi là một vị Thượng đế không hề hứng thú với hành động thử nghiệm.

Một tình huống ra quyết định như ‘thế lưỡng nan Virmire’ mô tả ở trên điển hình đến mức nào? Xét ở một vài phương diện, nó rất điển hình. Game máy tính trong quá trình phân hoá về mặt lịch sử và mỹ học dường như ngày càng đưa hành vi ra quyết định vào vị trí trung tâm như một yếu tố cốt lõi của cấu trúc văn bản và hình thức, một xu hướng gần đây được mô tả là “bước ngoặt quyết định” (decision turn) (Schöffmann, Unterhuber và Schellong 2016). Hãy nghĩ đến những nỗ lực rất cao về mặt hình thức, tự sự và diễn ngôn mà các nhà phát triển như BioWare hay Telltale đã triển khai trong các game của họ nhằm gợi ra tính không thể đảo ngược của các quyết định, cũng như việc ghi nhận và đánh giá các quyết định dường như quan trọng đến nhường nào đối với những game như loạt The Walking Dead (Telltale Games 2012–2019) hay Life is Strange (Dontnod Entertainment 2015). Nỗ lực triển khai và định lượng việc ra quyết định trong game nhắm tới một khía cạnh đơn giản của thiết kế game và chức năng game: hành động thử nghiệm. Ban đầu, mọi quyết định trong game dường như đều có thể đảo ngược. Mọi người chơi đều có thể hồi sinh (respawn), quay ngược về điểm lưu gần nhất và huỷ bỏ mọi thứ. Cho đến nay, tính hợp lý ra quyết định vốn đặc trưng cho game kỹ thuật số suốt một thời gian dài từng (và vẫn) là sự lưỡng nghĩa giữa những quyết định có thể đảo ngược (và vì thế trông có vẻ trọng đại) với những quyết định vụn vặt và do đó triệt tiêu khả năng đảo ngược. Chúng trở nên không thể đảo ngược bởi tính thứ yếu của mình. Và những quyết định thứ yếu, vụn vặt này, theo ý niệm của tôi, được mã hoá vào cấu trúc lối đi của mê cung. Chính số lượng thuần tuý về mặt định lượng của các quyết định khiến chuỗi quyết định dạng mê cung rốt cuộc trở thành một hành vi mang tính mục đích luận. Ngay cả trước khi đặt bước chân đầu tiên vào một mê cung phức tạp, tôi có thể quyết định cứ gặp ngã rẽ là rẽ trái, với hy vọng sẽ tới được đích theo cách đó. Nhưng tôi sẽ không tải lại game ở mọi ngã rẽ hay bắt đầu lại từ đầu. Nói chung, chỉ có hai phương án hành động: hoặc đi xuyên qua mê lộ một cách hết sức có kế hoạch và chiến lược bằng cách tuân theo một phương án định sẵn, hoặc cố gắng tìm lối ra theo kiểu thử-và-sai. Phần lớn thời gian, phương án hành động đã chọn bị phá ngang bởi các tác nhân gây căng thẳng trong game: kẻ địch tấn công. Tuy vậy, việc đi xuyên qua một mê cung, bất kể là một cuộc dạo chơi thư thái hay một màn chạy đua bão táp, đều là một chuỗi dài các quyết định vụn vặt. Bằng cách biến chúng thành không thể đảo ngược, tôi biến những quyết định vụn vặt thành một cỗ máy thuật toán. Nhưng cỗ máy quyết định mà tôi đang biến thành không được kỳ vọng thực hiện những hành động mang tính trình diễn. Và điều này không chỉ vì mọi hành động trong game luôn chỉ là một hành động biểu tượng, mà còn vì các quyết định vụn vặt đó về cơ bản không thể được đưa ra. Mọi quyết định thực sự trong mê cung đều đã được ấn định trước. Theo Hartmut Winkler (2016, 218f), tôi muốn tách biệt hai không gian cụ thể liên quan đến việc ra quyết định: một không gian khả thể và ‘sự chuẩn bị quyết định’, nơi các phương án quyết định được làm cho có thể nhận diện trong khuôn khổ một thao tác diễn ngôn tại một ‘không gian chuẩn bị’, và bản thân ‘không gian quyết định’ (các thuật ngữ do tác giả dịch từ tiếng Đức). Đối với mê cung, điều này có vẻ hiển nhiên: ‘sự chuẩn bị quyết định’ là quyết định mang tính khái niệm nhằm nhận diện một mê cung đúng với bản chất của nó, bước vào đó và biết rằng người ta có thể và nên đi xuyên qua nó. Hành vi (hay không gian) ra quyết định thực sự chính là câu hỏi (lặp đi lặp lại): sang phải hay sang trái? Nhưng sự phân chia này liên hệ thế nào với hành vi ra quyết định ở màn chơi Virmire? Người chơi muốn cứu cả hai NPC, nhưng hệ thống game (thuật toán) đã ấn định trước các quyết định của nó theo cách khác: Shepard chỉ có thể cứu một thực thể phần mềm đã được xác định. Không gian quyết định thực sự bị giới hạn theo một cách khác với những gì người chơi muốn giả định. Sự xúc phạm đối với người chơi này (về điều này—hơn một chục năm sau khi trò chơi ra mắt—nhiều diễn đàn game trên internet vẫn cung cấp những lời bàn luận hết sức sinh động) chính là trải nghiệm buộc phải bước vào một không gian khả thể khác với những gì người ta từng giả định từ góc nhìn của quyền tự quyết tưởng tượng. Không gian quyết định thực sự bị giới hạn và ấn định trước nhiều hơn so với những gì cái ‘tôi’ tự do từng giả định. Nhưng thực chất, xung đột (hay sang chấn) xảy ra ở đây là một phần nội tại của game kỹ thuật số, vốn luôn bị ấn định trước bởi các thuật toán. Mọi không gian chuẩn bị quyết định đều được mã hoá vào thuật toán và chủ thể bao giờ cũng chỉ bước vào không gian quyết định đã bị giới hạn. Tóm lại: trong game máy tính, bạn không quyết định liệu có bước vào một mê cung hay không và bước vào bằng cách nào—bạn bị ném vào một mê cung mà mọi ngã rẽ đều đã bị xây gạch bịt kín và bạn bị kéo đi qua một đường hầm được thiết kế đẹp mắt như thể chạy trên đường ray. Ở đây không thể đưa ra những quyết định (sai lầm). Nếu bạn thất bại, đơn giản là bạn quá ngốc đến mức không biết đi thẳng. Không gian ra quyết định chỉ trở thành một không gian hợp lý thông qua quá trình ấn định trước đi trước đó, trong đó chủ thể ra quyết định có thể lựa chọn giữa các khả năng đã được chọn lọc sẵn và ấn định trước. Nhưng game máy tính hoàn toàn giao phó quá trình ấn định trước này cho hệ thống thuật toán, nghĩa là tính hợp lý của quyết định thấm đẫm logic của phép tính chứ không phải của ý chí tự do. Nhờ sự ấn định trước, diễn ngôn thuật toán qua đó bảo đảm trường chọn lọc bằng cách thu hẹp tính ngẫu nhiên của thực tại đến mức nó xác định ra một trường quyết định hợp lý để ngay từ đầu chủ thể có thể trở nên chủ động. Áp dụng vào game máy tính, điều này có nghĩa là hành trình đi xuyên qua mê cung thực tế mở ra một không gian khả thể, và bản thân thiết kế game thực sự phải được đọc như một sự ấn định trước các cây quyết định. Điểm mấu chốt là sự ấn định trước này chỉ trở nên hiển nhiên và đầy kịch tính đến vậy trong những ví dụ (hiếm hoi) như khoảnh khắc Mass Effect đã nêu ở trên. Thường xuyên hơn nhiều, chúng ta—một cách đầy tính chơi—chấp nhận sự hạn chế đối với năng lực hành động của mình bởi sự ấn định trước cứng nhắc của thiết kế game như điều hiển nhiên và tự nhiên. Sự ấn định trước này được tổ chức và ổn định hoá bởi áp lực phải hành động vốn nội tại trong mọi trò chơi. Chỉ ai hành động mới chơi; chỉ khi có hành động mới có trò chơi. Một ví dụ điển hình cho điều này là một khoảnh khắc tưởng chừng ngắn ngủi trong Portal 2 (Valve Corporation 2011), khi NPC Wheatley thúc giục người chơi một cách ít nhiều lộ liễu hãy nhấn chiếc nút đỏ được làm nổi bật trong cấu trúc level (» Hình 4):

> Wheatley: *ho* Nút bấm. Wheatley: *ho* Nút bấm. Nút bấm. Wheatley: *ho ho* Bấmnútđi. Wheatley: *ho* bấm nút đi. Wheatley: *ho* Bấm cái nút đi, được không?” (sđd.)

Cấu trúc thuật toán của game máy tính tạo ra một sự thôi thúc hành động đầy áp đảo. Dường như gần như không thể né tránh lời kêu gọi hành động được gợi lên từ một nút bấm phát sáng dịu nhẹ, hiện rõ mồn một và là đối tượng hình ảnh duy nhất có thể thao tác trong một căn phòng khoá kín. Làm sao ta có thể không hành động ở đây? Việc bấm nút không chỉ đồng nghĩa với việc đưa ra một quyết định (tầm thường) trong một bối cảnh tự sự hay tô-pô, mà còn đồng nghĩa với việc ra quyết định chơi tiếp: mở cánh cửa kế tiếp, bước vào căn phòng kế tiếp, đập vỡ chiếc thùng gỗ kế tiếp, hạ gục kẻ địch kế tiếp. Những quyết định tầm thường có mối liên hệ chặt chẽ với bản thân hành vi hành động. Ra quyết định là nhiệm vụ mang tính chủ thể làm cho game máy tính trở nên sống động. Ra quyết định chính là hành động. Và hành động dẫn đến phần thưởng: Ai bấm nút sẽ được tiếp tục chơi, sẽ tiếp tục đưa ra các quyết định. Kẻ hành động sẽ được bước qua cánh cửa đang mở, kẻ hành động sẽ giành được điểm cao, thành tựu, mạng chơi bổ sung. Kẻ hành động thì đã quyết định rồi.

*Hình 4. Bấm nút hay không bấm nút trong Portal 2.*

![](img/cap-27.jpg)

Như Luhmann từng lập luận: Hành vi ra quyết định loại trừ các phương án thay thế của nó (2018, 134f). Nếu tôi đi sang trái, cánh cửa bên trái sẽ đóng sập lại vĩnh viễn sau lưng tôi, còn cánh cửa bên phải sẽ biến mất (miễn là tôi không quay lại điểm lưu game gần nhất). Chúng không được thiết kế để trở thành một hành động thử-và-sai (xem Nohr 2013). Như đã chỉ ra trước đó, sự ‘thẩm thấu’ mang tính quyết định (về mặt hệ tư tưởng) của mê cung diễn ra thông qua việc tạo ra các mô hình và thuật toán nhằm bảo đảm sự kiểm soát đối với chủ thể chơi trong địa hình. Sự kiểm soát này không chỉ giới hạn lộ trình mà còn giới hạn quyền tự do lựa chọn của chủ thể, bằng cách thu hẹp các khả năng ra quyết định thông qua việc quản trị cứng nhắc các khuynh hướng ra quyết định được tiền định sẵn. Tính duy lý đặc thù làm nền tảng cho khái niệm quyết định được dùng ở đây gắn bó mật thiết với khái niệm tính duy lý địa hình của mê cung. Tuy nhiên, tất nhiên là ở đó có một khác biệt cốt yếu: trong game máy tính, chúng ta phải ra quyết định, và các quyết định của chúng ta sẽ mang lại những hệ quả mang tính biểu tượng (chẳng hạn Kaidan hoặc Ashley sẽ chết ngay lập tức, nhưng chẳng có ai thực sự bị tổn hại). Thế nhưng, trong đời sống thường nhật thì không như vậy: ở đây, hệ quả của các quyết định bị trì hoãn vô tận. Nếu người ta quyết định xây dựng một sân bay (chẳng hạn ở Berlin), người ta sẽ chẳng bao giờ thực sự trải nghiệm được hệ quả của quyết định ấy. Còn nếu quyết định xây một sân bay trong SimCity (Maxis 1989), nó được hoàn thành chỉ bằng một cú nhấp chuột.^5^ Hay như lời trích dẫn Gilles Deleuze trong tiểu luận Notes on the control society của ông: “Trong các xã hội kỷ luật, người ta luôn phải bắt đầu lại từ đầu (từ trường học đến doanh trại, từ doanh trại đến nhà máy), còn trong các xã hội kiểm soát, người ta chẳng bao giờ hoàn tất bất cứ điều gì […]” (1992, 5). Phải chăng chính gợi ý về năng lực hành động này đã khiến chúng ta chấp nhận những giới hạn trong các quyết định của mình? Phải chăng chúng ta sẵn sàng từ bỏ quyền tự do đi bất cứ đâu mình muốn, để rốt cuộc đối mặt với lựa chọn giải cứu Ariadne hay bị quái vật ăn thịt? Phải chăng lời hứa hẹn của ‘hoặc cái này–hoặc cái kia’ lại hữu hiệu đến thế bởi vì trong ‘đời thực’, tự do lựa chọn chỉ đồng nghĩa với việc chọn giữa 8.448 chiếc quần jeans khác nhau?

### Đúc kết

Hãy để tôi gom lại những ý tưởng rời rạc này: trong game máy tính tồn tại một mối quan hệ mang tính ‘bái vật’ đối với không gian và địa hình (cũng như đối với tô-pô). Mê cung là ẩn dụ trung tâm và là một hành động học (praxeology) đối với game máy tính. Chủ thể chơi/đi bộ được xử lý xuyên qua địa hình của mê cung. Tuy nhiên, tác động của mê cung không phải là một hiệu ứng không gian—nó ít nhiều là một ẩn dụ đắt giá cho một quan hệ quyền lực mang tính quản trị nhất định. Yếu tố then chốt nằm ở việc chuyển hoá quá trình ra quyết định thành một khái niệm dựa trên hành động. Đối với người chơi, hành động này dường như đã được tự nhiên hoá: việc đưa ra những quyết định rạch ròi và xoay xở với một lượng khổng lồ các tình huống quyết định tầm thường có vẻ hết sức bình thường đối với cư dân của các nền văn hoá số. Ý niệm (mang tính diễn ngôn) đặc thù về việc ra quyết định mà chúng ta đối mặt trong các thực tại số chính là một kỹ thuật văn hoá. Ra quyết định dưới áp lực luôn đồng nghĩa với việc loại trừ các phương án thay thế. Do đó, tính duy lý quyết định thực sự làm nên nét riêng của game chính là tính lưỡng nghĩa giữa những quyết định được cho là có thể đảo ngược (và vì thế có vẻ mang tính thực chất) với những quyết định tầm thường và do đó thoát khỏi khả năng đảo ngược. Vì vậy, việc ra quyết định trong game máy tính mang tính tức thời và có hệ quả. Dù cho, hay chính bởi vì, game mang tính biểu tượng, nó khác biệt về căn bản so với đời sống. Mê cung trong game do đó là một phần của một dạng hệ thống hỗ trợ ra quyết định (DSS).^6^ Các DSS tin học hiện nay vận hành dựa trên sự ‘loại bỏ tính chủ thể phi lý tính’ (dù không được phô bày một cách cực đoan)—ít nhất là theo nghĩa chủ thể ra quyết định được kết nối vào một hệ thống điều tiết và điều chỉnh quá trình xử lý quyết định. Mê cung với tư cách là DSS bắt nguồn từ một mạch khảo cổ học và phả hệ học kéo dài từ quá trình phát triển phần cứng và phần mềm trong thập niên 1950 đến 1970. Tại đây, nhiều tác nhân khác nhau đã khám phá một nhận thức luận về việc ra quyết định, vốn được kích hoạt đặc biệt bởi logic thuật toán của máy tính, nhất là năng lực mô phỏng các không gian hành động của nó, bất kể chúng ở đâu và là gì. Như có thể dự đoán, phức hợp quân sự–công nghiệp (chẳng hạn tập đoàn RAND Corporation) quan tâm đến việc giành chiến thắng trong chiến tranh và kiếm tiền. Nhưng khi nhận thức luận này lan rộng khắp các xã hội công nghiệp hoá, một sự dịch chuyển diễn ngôn bắt đầu diễn ra trong nhiều ‘không gian hành động’ tiếp giáp khác—một sự dịch chuyển mang đặc trưng là sự lai ghép các quá trình thao tác hoá về quân sự, kinh tế, sư phạm và tâm lý học, được thiết kế để hợp nhất và tự nhiên hoá việc máy tính hoá quá trình ra quyết định của con người. Rất nhiều nhân vật tiên phong, thiết chế, bộ phận của phức hợp quân sự–kinh tế và các ngành khoa học khác nhau đều có thể được hiểu là đã góp phần—cả ở bình diện cá nhân lẫn tập thể—vào sự trỗi dậy của một nhận thức luận phổ biến và được tán dương rộng rãi, bị chi phối bởi ý niệm cốt lõi về một tính duy lý kiểm soát khách quan. Nhận thức luận này đã diễn giải vô số cách thức để chắt lọc các giá trị nhân văn, xã hội, kinh tế và thậm chí cả văn hoá từ việc chuyển hoá tính ngẫu nhiên và tính phản ứng (tức tính chủ thể) thành các quy trình có thể tính toán được—dù không hoàn hảo tuyệt đối nhưng vẫn tự nhận có khả năng điều hướng xác suất về phía bất kỳ mục đích mong muốn nào (để đi sâu hơn vào câu chuyện ngắn gọn này, xem Nohr 2019a; 2019b). Theo một nghĩa nào đó, nhiều loại game máy tính có thể được đọc như các DSS, tức những hệ thống được cho là hỗ trợ chủ thể bằng cách giới hạn chẳng hạn như sự lựa chọn giữa một số khả năng hoặc các bậc phức tạp. Song chúng cũng hỗ trợ các chủ thể–người chơi tự định vị mình trong một trật tự duy lý đặc thù được thiết kế để thu hẹp nghiêm ngặt phạm vi xử lý quyết định. Những quyết định mà người chơi đưa ra trong mê cung các khả năng của họ không còn mang tính chủ quan nữa. Người chơi giờ đây là một phần của một thuật toán quyết định. Và thuật toán này không thể bị kiểm soát—trái lại, nó hướng tới sự kiểm soát bá quyền đối với chủ thể. Sự nhấn mạnh vào tính thuật toán này cũng có thể bắt gặp trong các công trình của Alexander Galloway (chẳng hạn 2006). Ý tưởng phương pháp luận của ông nhằm thấu hiểu máy tính (và game máy tính) như những công nghệ và phương tiện truyền thông dẫn dắt của một cái gọi là “văn hoá thuật toán” đương đại. Galloway cũng xác định xã hội kiểm soát kiểu Deleuze là nguyên lý dẫn đạo của nó. Game máy tính bái vật hoá phương thức kiểm soát: cả về mặt tự sự lẫn thông qua logic nội tại của thông tin. Trọng tâm của game kỹ thuật số không phải là bất kỳ mạch tự sự nào đang mở ra, mà là lao động của chủ thể chơi cùng với thuật toán—nỗ lực không ngừng nhằm thấu hiểu các thuật toán và ‘vận hành’ chúng một cách chuẩn xác để giành chiến thắng trong game. Theo quan điểm của tôi, các mê cung trong game chính là kiến trúc vật chất của thuật toán.

**Chú thích**

1. Vilém Flusser đã phát triển khái niệm cử chỉ (gesture) như cách chủ thể biểu đạt sự tồn tại-trong-thế-giới của mình thông qua một loạt chuyển động và hành động. Đối với ông, cử chỉ là “những chuyển động của cơ thể và, theo nghĩa rộng hơn, những chuyển động của các công cụ gắn liền với cơ thể” (Flusser 2014, 1). Những chuyển động này là sự biểu đạt của ý hướng—chẳng hạn như đưa máy ảnh lên trước mặt để chụp một bức ảnh. Các hành động đi bộ, khám phá, lái xe và leo trèo trong game máy tính cũng có thể được hiểu như những cử chỉ, như sự biểu đạt của một ý hướng. Đó là ý hướng hành động, một hành động ngay từ đầu đã làm cho game hiện hữu. Theo một nghĩa nào đó, toàn bộ văn bản này đều xoay quanh cử chỉ hành động trong môi trường của game máy tính như một hình thức biểu đạt mang tính chủ thể.

2. Miễn là bạn hiểu mục đích luận (teleology) như một lý do hay sự giải thích cho một điều gì đó xét theo chức năng hướng tới điểm kết thúc, mục đích hay mục tiêu của nó. Mọi con đường và mọi mê cung đều có telos của riêng nó (hiểu telos ấy là điểm kết thúc, hay một mục đích) và logos của riêng nó (hiểu logos đó là lý do để bước vào mê cung hay bắt đầu hành trình của bạn). Thứ mục đích luận đặc biệt này của mê cung chỉ được định hình bởi mê cung trong game máy tính: chỉ ở đây ta mới có khái niệm áp lực phải hành động. Không hành động—không có game. Không có ý chí giành chiến thắng trong game—không có mục đích luận của mê cung. Chàng Theseus của một game máy tính có động lực nội tại để tìm kiếm chiếc cúp Ariadne-Trophy của mình và do đó trở thành chủ thể của một thứ mục đích luận gần như mang tính Aristotle.

3. Nguyên văn: “Cách triển khai đơn giản nhất của ‘Hoặc’ là công tắc […]; và công tắc này—thoạt đầu dưới dạng bóng bán dẫn chuyển mạch, rồi sau đó được hợp nhất thành các mạch tích hợp—nằm ở nền tảng của mọi phần cứng máy tính. Các bộ vi xử lý máy tính là những hệ thống ngày nay gồm hàng tỷ công tắc, mang đặc điểm riêng biệt là chúng không chỉ đóng ngắt các dòng tín hiệu mà còn bị chính các dòng tín hiệu đóng ngắt […] Xét ở khía cạnh đó, chẳng có gì đáng ngạc nhiên khi chữ ‘Hoặc’ gần gũi với máy tính hơn là chữ ‘Và’; và cùng với chiếc công tắc, hình ảnh của những con đường và ngã rẽ cũng quay trở lại […] bởi vì chỉ có thể đóng ngắt những gì trước đó đã được triển khai dưới dạng công tắc/phần cứng.”

4. Nguyên văn: “Việc liên tục phải lựa chọn một cách ‘tự do’ trở thành một sự cưỡng bức mang tính máy móc. Hình ảnh của tư duy là: Ai cũng muốn được cập nhật thông tin, ai cũng muốn—để được ‘tự do’—lựa chọn giữa 8.448 chiếc quần jeans, bàn chải đánh răng, gói bảo hiểm khác nhau và đủ thứ khác nữa, ai cũng muốn liên tục chọn lọc.”

5. Winkler và Adelmann phác thảo một lý thuyết hành động về game máy tính bằng cách dẫn chiếu khái niệm văn hoá của Norbert Elias và mô tả hành động trong game máy tính như một dạng bù đắp cho ‘độ trễ giữa hành động và hiệu quả’ vốn đi kèm với quá trình hiện đại hoá (2014).

6. Cấu hình của DSS có thể được tìm thấy trong chương trình General Problem Solver (GPS) của Herbert Simons và Allen Newell từ năm 1957, cũng như trong công trình của các nhà nghiên cứu như Doug Engelbart, một trong những người tiên phong về máy tính cá nhân. Trong các tài liệu thời kỳ này, thật thú vị khi quan sát cách nhiều bên liên quan cả ở trung tâm lẫn ngoại biên đã hân hoan giương cao ngọn cờ của việc ra quyết định được lập trình hoá (xem thêm Haigh 2007, 59).

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1: Namco 1980 under fair use (uploaded by ‘CountingPine’, June 28, 2007); https://upload.wikimedia.org/wikipedia/en/5/59/Pac-man.png.
:::

::: {.biblio}
Fig. 2: Uploaded by Aley ‘The Animist’ Duncan, January 27, 2014, http://theanimistblog.files.wordpress.com/2014/01/choice.jpg.
:::

::: {.biblio}
Fig. 3: Uploaded by “The Sword Emperor” March 7, 2012, BioWare 2008, https://theswordemperor.files.wordpress.com/2012/03/save-kaidan.png.
:::

::: {.biblio}
Fig. 4: Screenshot by the author (Valve Corporation 2011).
:::

*Danh mục game*

::: {.biblio}
Life is Strange (Dontnod Entertainment, Square Enix 2015).
:::

::: {.biblio}
Mass Effect (BioWare, Electronic Arts 2007).
:::

::: {.biblio}
Mass Effect series (BioWare, Electronic Arts 2007–2012).
:::

::: {.biblio}
Portal 2 (Valve Corporation, Valve Corporation 2011).
:::

::: {.biblio}
SimCity (Maxis, Maxis 1989).
:::

::: {.biblio}
Tetris (Alexey Leonidovich Pajitnov1984).
:::

::: {.biblio}
The Walking Dead series (Telltale Games, Telltale Games 2012–2019).
:::

*Tài liệu*

::: {.biblio}
Aarseth, Espen. 1997. Cybertext : Perspectives on Ergodic Literature. Baltimore: Johns Hopkins University Press.
:::

::: {.biblio}
Adelmann, Ralf, and Hartmut Winkler. 2014. “Kurze Ketten: Handeln und Subjektkonstitution in Computerspielen.” In Diskurse des strategischen Spiels: Medialität, Gouvernementalität, Topografie, edited by Stefan Böhme, Rolf F. Nohr and Serjoscha Wiemer, 69–82. Münster: Lit-Verlag.
:::

::: {.biblio}
Deleuze, Gilles. 1992. “Postscript on the Societies of Control.” October, no. 59, 3–7.
:::

::: {.biblio}
Fernández-Vara, Clara. 2007. “Labyrinth and Maze: Video Game Navigation Challenge.” In Space Time Play: Computer Games, Architecture and Urbanism; The Next Level, edited by Friedrich Borries, Matthias Böttger and Steffen P. Walz, 74–87. Basel: Birkhäuser.
:::

::: {.biblio}
Flusser, Vilém. 2014. Gestures. Minneapolis: University of Minnesota Press.
:::

::: {.biblio}
Galloway, Alexander R. 2006. Gaming: Essays on Algorithmic Culture. Minneapolis, London: University of Minnesota Press.
:::

::: {.biblio}
Gunzenhäuser, Randi. 2002. “Raum, Zeit und Körper in Actionspielen: Max Payne.” Dichtung Digital, March 22, 1–8. Accessed November 15, 2019. http://www.dichtung-digital.de/2002/03/22-gunzenhaeuser/index3.htm.
:::

::: {.biblio}
Haigh, Tomas. 2007. “‘A Veritable Bucket of Facts’: Ursprünge des Datenbankmanagementsystems.” In Daten, edited by David Gugerli, Malte Hagner, Michael Hampe, Barbara Orland, Philip Sarasin and Jakob Tanner, 57–98. Nach Feierabend: Züricher Jahrbuch für Wissensgeschichte 3. Berlin: Diaphanes.
:::

::: {.biblio}
Kern, Hermann. 2000. Through the Labyrinth: Designs and Meanings over 5,000 Years. London: Prestel.
:::

::: {.biblio}
Laux, Helmut. 2005: Entscheidungstheorie. Berlin: Springer.
:::

::: {.biblio}
Luhmann, Niklas. 2018. Organization and Decision, edited by Dirk Baecker and R. Barrett. Cambridge: Cambridge University Press.
:::

::: {.biblio}
Matthews, Victor H. 2001. Mazes and Labyrinths: Their History and Development. New York: Dover Publications.
:::

::: {.biblio}
Nohr, Rolf F. 2006. “Raumfetischismus: Topografien des Spiels.” In Computer/Spiel/Räume: Materialien zur Einführung in die Computer Game Studies, edited by Klaus Bartels and Jan-Noël Thon. Hamburger Hefte zur Medienkultur, no. 6, 61–81. Hamburg: Institut für Medien und Kommunikation, Universität Hamburg.
:::

::: {.biblio}
———. 2013. “Restart After Death: ‘Selfoptimizing,’ ‘Normalism’ and ‘Re-Entry’ in Computer Games.” In The Game Culture Reader, edited by Marc Ouellette and Jason Thompson, 66–85. Newcastle upon Tyne: Cambridge Scholars Publishing.
:::

::: {.biblio}
———. 2019a: Unternehmensplanspiele 1955–1975: Die Herstellung unternehmerischer Rationalität im Spiel. Unter Mitarbeit von Tobias Conradi, Tim Glaser, Kerstin Hoffmann und Theo Röhle. Münster: Lit-Verlag.
:::

::: {.biblio}
———. 2019b: “The Development of Decision Support Systems in the 1960s as Antecedent of ‘AI-Rationality.’” Eludamos, 10, 1. Accessed November 15, 2019. https://www.eludamos.org.
:::

::: {.biblio}
Saward, Jeff. 2017. “Mazes or Labyrinths ... What’s the difference & what types are there?” labyrinthos, 1–11. Accessed November 15, 2019. http://www.labyrinthos.net/Labyrinth%20Typology.pdf.
:::

::: {.biblio}
Schmeling, Manfred. 1987. Der labyrinthische Diskurs: Vom Mythos zum Erzählmodell. Bodenheim: Ätheneum.
:::

::: {.biblio}
Schöffmann, Andreas, Tobias Unterhuber, and Marcel Schellong, eds. 2016. I’ll remember this: Funktion, Inszenierung und Wandel von Entscheidung im Computerspiel. Glückstadt: Hülsbusch.
:::

::: {.biblio}
Schröter, Jens. 2015. “8448 verschiedene Jeans: Zu Wahl und Selektion im Internet.” In Paradoxien der Entscheidung: Wahl/Selektion in Kunst, Literatur und Medien, edited by Friedrich Balke, Gregor Schwering, and Urs Stäheli, 117–38. Bielefeld: transcript.
:::

::: {.biblio}
Winkler, Hartmut. 2016. “Don’t be a Maybe: Entscheidungslust, Entscheidungsdruck und Entscheidungsnot unter den Bedingungen der Moderne.” In Medien der Entscheidung, edited by Tobias Conradi, Florian Hoof, and Rolf F. Nohr, 209–25. Münster, Berlin: Lit-Verlag.
:::

# 3. Bản sắc, sự phản tư và những thử thách không gian: Điều hướng các thế giới game tự phản chiếu

## Mỹ học của các không gian game phi Euclid: Tính đa ổn định và tính thường tồn của vật thể trong Antichamber và P.T.

*Hans-Joachim Backe*

Tóm tắt Trong những năm gần đây, ngày càng có nhiều game tạo ra những không gian khác biệt triệt để so với trải nghiệm không gian của chúng ta trong thực tại. Các game kỹ thuật số đã sử dụng những thao tác dịch chuyển avatar ngấm ngầm và tái cấu trúc không gian game theo kiểu bán kịch bản với hiệu quả đáng kinh ngạc. Thường được gọi là phi Euclid, những môi trường ảo như vậy đưa ra tiền cảnh các nguyên lý điều hướng vốn hầu như khó nhận thấy trong điều kiện thông thường. Dựa trên các lý thuyết đã được xác lập vững chắc về tính không gian trong game, khoa học thần kinh và tâm lý học phát triển, bài viết này khảo sát cách hai ví dụ nổi tiếng và cực đoan nhất — Antichamber (Demruth 2013) và P.T. (7780s Studios [Kojima Productions] 2014) — lạ hoá các không gian game cùng cách thức điều hướng trong đó. Kết quả là việc nhận diện các nguyên lý mỹ học chung của không gian game phi Euclid: chúng gợi lên cảm giác mất phương hướng và bất lực ở mức căn bản bằng cách che giấu những thông tin mà từ thuở nhỏ chúng ta đã học cách dựa vào trong thực tại cho các quá trình nhận thức cơ bản.

Từ khoá Mỹ học, tính đa ổn định, không gian game, hiện tượng học, thiết kế game, khoa học thần kinh, game kinh dị

### Dẫn nhập

Tính không gian đã được xác định là một trong những vấn đề cốt lõi của game kỹ thuật số ngay từ những văn bản nền tảng của ngành nghiên cứu game. Janet Murray (1998) đánh giá tính không gian là một trong bốn đặc tính phân biệt của môi trường ảo, trong khi với Espen Aarseth, tính không gian thậm chí còn là “lẽ tồn tại” (raison d’être) của game máy tính (nhấn mạnh trong nguyên bản, 2001, 161). Không có gì đáng ngạc nhiên khi nghiên cứu game đã xây dựng nhiều bảng phân loại (ví dụ Nitsche 2008; Günzel 2008) và bản thể luận (Fernández-Vara, Zagal, và Mateas 2007) về các môi trường ảo, đồng thời đi sâu vào mỹ học của chúng (Švelch 2008, 214; Fernández-Vara 2011). Các hướng tiếp cận khác đặt mối quan hệ thể chất và tâm lý giữa người chơi với môi trường ảo vào vị trí trung tâm. Những vấn đề về tính nhập thân và sự đắm chìm tỏ ra đặc biệt xác đáng, cả ở cấp độ cá nhân (Taylor 2003) lẫn cấp độ tập thể (Babic 2007), bởi trải nghiệm môi trường ảo không giống với trải nghiệm thực tại hay các lối mô tả không gian truyền thống. Người chơi game kỹ thuật số “trải nghiệm một hiện tượng không thể có trong không gian tưởng tượng truyền thống, cụ thể là trải nghiệm chuyển động như sự điều hướng. […] Do đó, […] game máy tính được đặc trưng bởi việc chúng trình hiện một sự điều hướng nhân tạo” (Günzel 2008, 172).

Hệ quả là một nghịch lý chung cho mọi nghiên cứu về môi trường ảo. Được đặc trưng bởi “những khác biệt căn bản” (Nitsche 2008, 3) so với những gì chúng ta gặp trong thực tại, chúng không phải là không gian mà là sự biểu đạt về không gian — bản thân sự biểu đạt ấy không mang tính không gian, mà mang tính biểu tượng và dựa trên quy tắc, hay nói cách khác, là những “phúng dụ về không gian”, “một đồ hình ba chiều được thiết kế cẩn trọng nhằm mang lại thử thách cân bằng cho người chơi” (Aarseth 2001, 168). Tuy nhiên, bất chấp những khác biệt bản chất đó, người chơi vẫn không thể tránh khỏi việc tiếp cận chúng dựa trên những điểm tương đồng (được cảm nhận) với thực tại. Game không phát minh lại các khuôn mẫu sử dụng không gian mà tái sử dụng, tái áp dụng và tái cấu trúc những khuôn mẫu cơ bản xuất hiện trong đời thực. Những tình huống cốt yếu của sự chơi tương ứng với các cấu hình không gian quen thuộc, bởi mọi môi trường đều được trải nghiệm dựa trên những gì chúng ta làm trong đó (McGregor 2007). Quan sát thực nghiệm cho thấy lý thuyết kiến trúc và các biện pháp hỗ trợ điều hướng ngoài đời thực chuyển dịch rất tốt sang môi trường ảo (Totten 2014) đã được lý thuyết hoá thành “trải nghiệm nền tảng chung về cách tri thức không gian của chúng ta hình thành cả bên trong lẫn bên ngoài trò chơi điện tử” (Fraser 2011, 102).

Cơ chế chuyển giao tri thức từ cái thực sang cái ảo vận hành chính xác như thế nào hiếm khi được đưa ra tiền cảnh, trong khi rõ ràng hầu hết các game đều nỗ lực khiến quá trình này diễn ra không chút gắng sức. Thế nhưng khi đối mặt với những môi trường ảo lệch khỏi các thông số của thực tại theo những cách thức căn bản, sự khác biệt trở nên không thể nhầm lẫn. Sự tách rời khỏi đời thực nổi tiếng nhất và được nghiên cứu kỹ lưỡng nhất là việc sử dụng cổng dịch chuyển (portal), bước nhảy không gian (warp) hay lỗ sâu (wormhole) (Gazzard 2009; Leirfall 2013), tức những phương thức vượt qua không gian vốn đã được lý thuyết hoá cũng như khắc hoạ trong hư cấu, nhưng không có gì tương đương trong thực tại. Di chuyển theo cách này phá vỡ tính trôi chảy tuần tự của lộ trình, tạm thời tước đi quyền kiểm soát điều hướng của người chơi, và đặt dấu hỏi lên tính nhất quán của thời gian, không gian và quan hệ nhân quả (Gazzard 2009, 2). Trong Portal (Valve Corporation 2007), ví dụ điển hình cho các game có môi trường như vậy, việc sử dụng cổng dịch chuyển là nguyên lý gameplay trung tâm, và theo đó tuân theo các quy tắc tĩnh tại, có thể dự đoán được, rút ra khá trung thành từ vật lý ngoài đời thực. Các không gian của Portal chỉ biến đổi theo những cách tương thích với trải nghiệm không gian của chúng ta trong thực tại, và nhìn chung đều diễn ra ngay trước mắt người chơi với nguyên nhân tái cấu trúc (pít-tông, đường ray, thanh trượt) được phơi bày rõ ràng.

Một số game đặt người chơi trước những tình huống không gian khác biệt về mặt nhận thức so với các không gian gặp trong đời thực, và hiện ra như thể vô đặc tính hoặc bất định. Làm như vậy, chúng không chỉ lạ hoá sự chuyển động, mà còn lạ hoá chính không gian. Môi trường game của hai ví dụ được chọn — P.T. (7780s Studios [Kojima Productions] 2014) và Antichamber (Demruth 2013) — đôi khi được gọi là phi Euclid nhằm chỉ rõ sự chệch hướng của chúng khỏi không gian đời thực.

Logic không gian do Euclid đề xuất không chỉ đặt nền móng cho hình học, mà còn là gốc rễ của quan niệm xem không gian như một vật chứa trung tính, tĩnh tại mà mọi sự vật diễn ra bên trong. Trong toán học, “phi Euclid” chỉ những biến phức tạp sinh ra bởi các mặt cong, nơi tổng các góc của một tam giác lớn hơn 180 độ (Hartshorne 2000). Các không gian ảo phi Euclid lại chệch khỏi các quy luật hình học giản đơn theo một cách khác. Phần lớn các game đều sử dụng những thủ thuật tái cấu trúc không gian game, khiến những thứ vốn không nối liền nhau trông như kết nối với nhau, và dịch chuyển tức thời avatar, chủ yếu nhằm tối ưu hoá hiệu năng, nhưng luôn làm điều đó mà không gây chú ý. Các game được bàn ở đây dùng chính những kỹ thuật ấy, song thay vì che giấu chúng để không gian game trông giống thực tại hơn bản chất thật của nó, chúng lại làm điều ngược lại: thay vì giúp hành trình của avatar diễn ra suôn sẻ, chúng khiến nhân vật đi lòng vòng. Những không gian này tạo ra một dạng thử thách nhận thức rất đặc thù và nguyên sơ. Chúng khác biệt về mặt bản thể, nhưng theo một cách không thể nhận ra ngay lập tức, và điều đó làm suy yếu khả năng vận dụng các nhận thức luận không gian căn bản mà con người đã lĩnh hội từ thuở sơ sinh. Vì vậy, điều chúng ta bắt gặp trong các môi trường game này vượt xa sự mất phương hướng hay thậm chí bất hoà nhận thức (Cooper 2007). Đó là sự quay ngược về một giai đoạn trong quá trình phát triển của trẻ nhỏ trước khi hình thành tính thường tồn của vật thể.

Trong phần tiếp theo, tôi sẽ phác thảo ngắn gọn những thử thách mà hai ví dụ này đặt ra và thảo luận các khái niệm liên quan trong nghiên cứu game, đặc biệt là tính bất định và quyền chủ động (agency). Sau khi xác định những thách thức lý thuyết đó, tôi sẽ đi sâu hơn vào nhận thức luận không gian, chỉ ra rằng luôn tồn tại những thách thức lặp đi lặp lại do tính đa ổn định không gian gây ra, cũng như những chiến lược phổ quát mà con người phát triển từ rất sớm để ứng phó với chúng. Tiếp đó, tôi sẽ quay lại hai ví dụ trên để phân tích cách chúng làm suy yếu các chiến lược ấy và cách điều này tạo nên một cảm giác bất an hết sức đặc thù ở người chơi.

### Không gian thử thách bậc hai

Hai game kỹ thuật số được lựa chọn cho bài viết này hoàn toàn không phải là những ví dụ duy nhất thể hiện các đặc điểm được thảo luận ở đây, song chúng duy trì các đặc điểm ấy xuyên suốt toàn bộ gameplay; và trong khi một game đặt tính không gian của mình vào bối cảnh của các diễn ngôn về sự điên loạn, hiện tượng siêu nhiên và sự suy giảm năng lực nhận thức, thì game kia lại trình bày những môi trường luôn biến đổi của nó như một điều hiển nhiên.^1^

P.T. được phát hành độc quyền trên PlayStation Store của Sony như một phần trong chiến dịch quảng bá bí ẩn. Rốt cuộc, người chơi nhận ra rằng P.T. là viết tắt của “playable teaser” (bản giới thiệu có thể chơi được) và là bản xem trước cho một game Silent Hill mới.^2^ Trong lối chơi tối giản của nó, người chơi điều khiển một avatar ở góc nhìn thứ nhất với năng lực giới hạn ở việc đi bộ và tương tác tối thiểu. Xuất hiện trong một căn phòng bê tông trống trơn chỉ có một cánh cửa, người chơi bước vào một hành lang hình chữ L đi ngang qua cửa trước bị khoá của ngôi nhà họ đang ở, và kết thúc ở một căn phòng vô đặc tính giống với căn phòng lúc khởi đầu game. Trong căn phòng này, một đoạn cầu thang ngắn dẫn xuống một cánh cửa khác. Bước qua cánh cửa đó, người chơi thấy avatar của mình quay trở lại đúng lối vào của hành lang hình chữ L. Toàn bộ gameplay của P.T. diễn ra trong vòng lặp không gian kỳ quái này, được biến tấu thông qua các cánh cửa bị khoá có thể mở ra bằng cách giải những câu đố ngày càng bí hiểm, bao quanh bởi các chi tiết rùng rợn, một cảnh quan âm thanh ám ảnh và thỉnh thoảng là những cú jump scare. Tuy nhiên, nền tảng cho tính chất ác mộng của toàn bộ trải nghiệm chính là không gian gây bất an dường như tự khép vòng trở lại chính nó.

Antichamber, ví dụ thứ hai, cũng là một game góc nhìn thứ nhất như P.T., hay có lẽ chính xác hơn là giống Portal, game mà nó chia sẻ cách chiếm dụng ẩn dụ khẩu súng cho những mục đích khác biệt. Người chơi bị mắc kẹt trong một mê cung gồm những hành lang trắng trơn vô đặc tính, được trang bị một công cụ giống khẩu súng cho phép họ thao tác với những khối lập phương nhỏ có màu sắc. Không chỉ các bức tường trắng không hoa văn hầu như không cung cấp điểm mốc nào để định hướng, mà tường và sàn nhà còn bất định, có thể hiện ra hoặc biến mất vì nhiều lý do, bao gồm cả việc chúng có đang bị nhìn vào hay không. Gameplay xoay quanh việc điều hướng qua các hành lang mê cung luôn biến hình và kích hoạt các cơ cấu, thang máy, cửa ra vào bằng cách sử dụng các khối lập phương màu nhỏ, chẳng hạn để mở cửa. Một trong những câu đố đầu tiên của game là một cầu thang. Bất kể người chơi đi theo lối xuống bên trái chìm trong ánh sáng đỏ thẫm, hay lối lên bên phải được chiếu sáng bằng ánh sáng xanh lam, avatar cuối cùng đều đi vào một hành lang thẳng, rồi sau ba khúc rẽ vuông góc lại quay về đúng cầu thang ấy (» Hình 1). Lời giải cho câu đố là quay đầu lại và bước ngược trở ra, bởi sau khi đi qua cầu thang một lần, lối đi phía sau avatar đã thay đổi và giờ dẫn tới một cổng vòm màu xanh lục sáng khác hẳn. Antichamber đạt được điều này cũng như vô số hiệu ứng gây choáng ngợp khác bằng cách dịch chuyển tức thời avatar theo cách người chơi không hề hay biết — một kỹ thuật được dùng trong vô vàn game khác như công cụ tiện lợi cho các nhà phát triển. Thế nhưng, nơi các game khác dùng kỹ thuật này một cách kín đáo nhất có thể, Antichamber lại dùng nó để lạ hoá triệt để sự chuyển động và tính không gian. Xuyên suốt chiều dài chiến dịch của mình, Antichamber phơi bày tính nhân tạo của môi trường game cũng như thực tế rằng bản thân việc đi qua chúng có thể là một thử thách lớn. Ở đây, tính không gian thực sự là “lẽ tồn tại” (raison d’être) của game.

Tất nhiên, các không gian trong P.T. và Antichamber không trở nên khác thường chỉ vì chúng đặt ra thử thách cho người chơi. Không gian thử thách là khuôn mẫu đầu tiên trong sáu khuôn mẫu sử dụng không gian trong môi trường kỹ thuật số do Georgia Leigh McGregor xác định, và chúng hiện diện khắp nơi trong các game thuộc mọi thể loại: “Các vấn đề điều hướng và chướng ngại vật môi trường, dù đòi hỏi phản ứng vật lý mô phỏng từ avatar của người chơi hay một lời giải trí tuệ, đều là các cấu hình của không gian thử thách” (2007, 540).

Điểm khác biệt nằm ở cách chúng kiến tạo thử thách. Greg Costikyan đã xác định 11 loại hình bất định khác nhau trong game, bốn trong số đó xuất hiện trong không gian của hai ví dụ này. Tính phức tạp phân tích hiện diện ở đây, cũng như trong hầu hết các không gian thử thách, bởi đôi khi các không gian cần được tiếp cận như những câu đố, theo nghĩa nhiều yếu tố

*Hình 1. Cầu thang ban đầu trong Antichamber.*

![](img/cap-28.jpg)

cần được đánh giá cả riêng lẻ lẫn trong mối tương quan với nhau để đi tới một tổ hợp duy nhất, không hề hiển nhiên. Hiếm gặp hơn một chút đối với các không gian thử thách là thông tin bị che giấu, điều mà theo Costikyan thường đạt được nhất thông qua sương mù chiến tranh (fog of war). Với ông, việc điều hướng các môi trường như vậy là một cuộc “khám phá — nhưng là khám phá các thông số của hệ thống chứ không phải của không gian vật lý” (2013, 93). Điều phân biệt các không gian trong hai game ví dụ với những cách sử dụng sương mù chiến tranh truyền thống là hoạt động khám phá của người chơi không hề làm thay đổi cách thế giới được trình hiện. Việc đi tới hiểu biết về cách điều hướng những lối đi cụ thể theo truyền thống luôn song hành với việc hiện hữu hoá quá trình nhận thức luận này trên một tấm bản đồ hoặc ngay trong bản thân thế giới — điều không xảy ra trong cả P.T. lẫn Antichamber, ít nhất là không theo cách minh bạch. Qua đó, hai game này bổ sung thêm yếu tố bất định về tri giác, tức “sự khó khăn trong việc tri giác chuyện gì đang diễn ra trong không gian game” (sđd., 101). Ngay cả khi khả năng tri giác sự vật không bị chủ động cản trở, nhiều yếu tố trong game vẫn mang đặc trưng của tính ngẫu biến ký hiệu học, buộc người chơi phải thực hiện công việc thông diễn đáng kể để lý giải sự mơ hồ của các dấu hiệu. Vì thế, trong khi ở hầu hết các game “[n]hiều lối đi, cảnh quan rộng mở và bố cục quanh co đòi hỏi người chơi phải xoay xở và ghi nhớ các cấu hình không gian” (McGregor 2007, 540), thì P.T. và Antichamber lại được thiết kế nhằm làm phức tạp hoá và thậm chí chống lại những chiến lược giải quyết vấn đề cơ bản ấy.

Thực tế, ngay cả việc điều hướng cơ bản cũng bị làm cho phức tạp trong cả hai game. Trong P.T., không thể nào biết liệu mình đang đi vòng tròn hay đang đi qua một chuỗi không gian gần như giống hệt nhau. Antichamber còn đẩy điều này đi xa hơn bằng cách gán ý nghĩa cho những thông số vốn dĩ vô thưởng vô phạt, chẳng hạn khi một ngưỡng cửa chỉ có thể vượt qua khi đi giật lùi. Ở cả hai game, môi trường đều giữ lại những thông tin về tính không gian vốn được mặc nhiên coi là hiển nhiên, và vì thế trở nên khó “đọc”, theo nghĩa “người chơi cần thông tin chính xác về trạng thái của mình trong game và sẽ đưa ra lựa chọn dựa trên thông tin đó” (Sicart 2013, 87). Vòng phản hồi gồm việc tiếp nhận cập nhật về trạng thái game rồi hành động dựa trên đó đã được Murray xác định đầy ảnh hưởng là nguồn gốc của quyền chủ động (agency) trong môi trường ảo — “năng lực thoả mãn khi thực hiện hành động có ý nghĩa và chứng kiến kết quả từ những quyết định và lựa chọn của chúng ta” (1998, 126). Nhà thiết kế game Paolo Pedercini gợi ý rằng cấp độ thấp nhất và là điều kiện tiên quyết của mọi cảm giác sâu sắc hơn về quyền chủ động chính là khả năng kiểm soát chuyển động có chủ đích: “Miễn là người chơi cảm thấy mình kiểm soát được các chuyển động trong không gian, thì ngay cả lối tự sự tuyến tính nhất và thiết kế level gò bó nhất vẫn mang lại đủ quyền chủ động. Ở một khía cạnh nào đó, đó là điều chúng ta vẫn luôn kỳ vọng từ các game chính thống” (Pedercini trong Sicart 2013, 104). Việc tước bỏ hay làm nhiễu loạn quyền chủ động đã được nhận diện là một chiến lược mỹ học mạnh mẽ trong game kỹ thuật số (Habel và Kooyman 2013; Wilson 2003), song sự tước quyền nhận thức ở P.T. và Antichamber không giống với sự ức chế do cơ chế điều khiển trục trặc hay các cơ chế game mang tính lao động cực nhọc mà các game khác sử dụng (Johnson 2015). Ở đây, người chơi ít gặp “những khoái cảm nhân bản của sự thiếu vắng quyền chủ động, của việc bị kiểm soát, bị tác động” (Giddings và Kennedy 2008, 30) hơn là một cảm giác mất phương hướng ở mức căn bản.

### Nhận thức luận không gian, tính đa ổn định và tính thường tồn của vật thể

Thế nhưng, đâu là những nguyên lý thường thấy trong game kỹ thuật số mà P.T. và Antichamber chệch hướng khỏi? Trải nghiệm không gian trong các thế giới kỹ thuật số, cũng như trải nghiệm thời gian, không bao giờ đẳng cấu với thực tại. Cho đến tận ngày nay, tính quy ước cao độ vẫn chi phối việc thiết kế không gian game ngay cả trong thực tế ảo. Các thế giới game kỹ thuật số vẫn thường đặt lên tiền cảnh những điểm tương đồng với kiến trúc, chuyển động và hành vi xã hội ngoài đời thực. Cảm giác hiện diện không gian “được hiểu rõ nhất là cảm giác hiện hữu về mặt thể chất trong một môi trường ảo […] hoặc tương tác với các vật thể ảo như thể chúng có những thuộc tính vật lý thực sự” (Tamborini và Bowman 2010, 88). Nói cách khác, một không gian ảo là sự kết hợp giữa tính khái quát của các cấu trúc phân khớp không gian nền tảng (hình–nền, đặc–rỗng) và tính đặc thù giàu sức biểu đạt, giao tiếp của một môi trường ảo được đắp nặn hoàn chỉnh (Totten 2014, 104–12). Vế trước tổ chức và dẫn dắt gameplay, trong khi vế sau kiến tạo ý nghĩa và bầu không khí, biến một không gian thành một nơi chốn một cách hiệu quả: “Một thế giới có cảm nhận về nơi chốn được định hình đúng đắn là một thế giới mà người chơi có thể học cách sử dụng” (sđd., 323). Hai kiểu phân khớp không gian này khác nhau về mặt nhận thức luận: kiểu thứ nhất được chúng ta tiếp cận theo truyền thống Euclid như một cái tuyệt đối, như một vật chứa, như “sự sắp xếp của các vật thể, một nền hình học của bản thân sự vật” (Babic 2007, 2). Kiểu thứ hai, tức các chi tiết của môi trường, được xử lý như một không gian quan hệ theo mô tả của Henri Lefebvre, trong đó không gian không tồn tại tiên nghiệm (a priori), “mà chỉ tồn tại thông qua ngữ cảnh do các mối quan hệ và tương tác giữa những tác nhân và vật thể bên trong tạo nên” (nhấn mạnh trong nguyên bản, sđd., 2).

Trong một trong số ít các công trình chuyên khảo về nhận thức luận không gian trong game số, Benjamin Fraser đề xuất rằng “phương thức nhận thức luận của trò chơi điện tử cũng chính là phương thức nhận thức luận của thực tại” (Fraser 2011, 95). Ông lập luận rằng cần hiểu nhận thức luận không gian trong các môi trường game số như một dạng mētis — khái niệm Hy Lạp cổ đại chỉ tri thức hiện thân, ẩn tàng về các thực hành vốn chỉ có thể học được qua trải nghiệm, không phải qua nghiên cứu sách vở. Fraser thậm chí còn tuyên bố: “tồn tại một trải nghiệm nền tảng chung về cách tri thức của chúng ta về không gian hình thành cả bên trong lẫn bên ngoài trò chơi điện tử. […] [P]hương pháp mà qua đó ta kiến tạo tri thức về không gian trò chơi điện tử thực chất chính là phương pháp mà qua đó ta kiến tạo tri thức về không gian đô thị trong ‘thế giới thực’” (sđd., 102–3).

Trong khi Fraser nhấn mạnh những điểm tương đồng giữa nhận thức luận của chúng ta về không gian thực và không gian ảo, Bjarke Liboriussen lại gợi ý rằng xét về mặt hiện tượng học, các cảnh quan của game được trải nghiệm đồng thời như những môi trường và như những hình ảnh (2008). Ông dựa vào Jean Piaget để phân biệt ba cấp độ không gian tính khác biệt về mặt hiện tượng học: ở cấp độ cơ bản nhất, được gọi là không gian tô-pô, một môi trường được tri giác trực tiếp; nếu chỉ riêng tri giác là chưa đủ, tri giác sẽ được bổ sung bằng trí tưởng tượng trong một không gian xạ ảnh nhằm tạo ra ý niệm về một nơi chốn; ở cấp độ trừu tượng cao hơn nữa, không gian mê-tric của một cảnh quan được tạo dựng thuần tuý thông qua trí tưởng tượng (theo thuật ngữ của Piaget) hay lập bản đồ nhận thức (theo cách cập nhật khái niệm của Liboriussen) (Liboriussen 2008, 152).

Tổng hợp những suy ngẫm này lại, việc thấu hiểu và định hướng trong các không gian game giữ vai trò thiết yếu đối với việc thực thi quyền chủ động (agency) bên trong chúng, và người chơi xử lý các không gian này theo cách tương đồng với cả trải nghiệm thực tế lẫn các mô tả mô phỏng thực tại của họ. Khả năng xử lý không gian của game số lý giải vì sao “cảm nhận về tính hiện thân của tôi có thể được phân bổ qua cả hai phía của mặt kính” (Keogh 2018, 4–5) để hình thành một “tính hiện thân hỗn hợp trong và như một phần của màn trình diễn trò chơi điện tử” (sđd., 28). Tính hiện thân trong một thế giới game, đặc biệt là từ góc nhìn thứ nhất như ở cả hai ví dụ, “có thể được gọi là ‘hoạt động toàn thân’. Điều này có nghĩa là con người chúng ta có nhiều chiều kích tri giác; rằng các hành động vận động–cảm giác mang tính sơ khởi và hàm ẩn trong mọi hoạt động của chúng ta; và đây chính là cơ sở cho điều mà ta coi là sự mở ra hay mối quan hệ của mình với bất kỳ môi trường ‘thực’ nào” (Ihde 2012, 134). Với nhà hậu hiện tượng học Don Ihde, “tính đẳng cấu tri giác” (sđd., 136) là chìa khoá cho các môi trường mô phỏng thành công, chẳng hạn như trong các hệ thống mô phỏng bay. Ihde cho rằng chúng ta chuyển đổi sự chú ý một cách vô thức qua lại giữa tính hiện thân ảo và tính hiện thân thực theo một dạng thức khá cổ điển của tính song ổn định.

Tuy nhiên, còn có hai dạng thức khác của tính đa ổn định đang vận hành trong quá trình điều hướng các không gian game. Người chơi ‘đọc’ môi trường để tìm kiếm các manh mối về phương hướng và hành vi, trong đó chiều kích thẩm mỹ của các yếu tố thường là thứ khiến các vị trí và lối đi trở nên dễ nhớ, đồng thời các kiểu kể chuyện qua môi trường (Jenkins 2004) hay kể chuyện chỉ xuất (Fernández-Vara 2011) khác nhau truyền tải thông tin vừa có thể soi sáng quá khứ hư cấu lẫn quá khứ thực tế của một thế giới game, vừa cung cấp cho người chơi những gợi ý chiến lược quý giá. Cả hai chiến lược này đều gắn bó chặt chẽ hơn với các dạng tính đa ổn định thẩm mỹ hơn là các dạng chức năng mà Ihde tập trung phân tích. Khoa học nhận thức chỉ ra rằng cả sự mơ hồ về thị giác lẫn ngữ nghĩa đều được giải quyết thông qua sự dao động của tiêu điểm chú ý (Yevin 2006, 79). Trong nghệ thuật và văn chương, sự mơ hồ bắt nguồn từ những tầng nghĩa phân kỳ — thậm chí thường đối lập nhau — được tạo sinh từ cùng một cấu hình ký hiệu, nhưng “theo quy luật chung của tri giác về các mô thức mơ hồ, một sự dao động trong chú ý của chúng ta diễn ra, và ta lần lượt nhìn thấy hoặc người diễn viên, hoặc vai diễn của anh ta” (sđd., 81). Do đó, tính đa ổn định thị giác và ngữ nghĩa của mỹ học truyền thống là việc tri giác một vật thể tĩnh tại theo những cách thức khác nhau, cùng hiện diện một cách khách quan và vì thế đều chính đáng như nhau. Trong tính song ổn định của sự nhập thể luân phiên giữa cơ thể thực và cơ thể ảo, cả cơ thể người chơi lẫn cấu hình mối quan hệ của họ với thế giới ảo nhìn chung đều tĩnh tại và đáng tin cậy.

Các không gian phi Euclid trong game số bộc lộ thêm một dạng tính đa ổn định không gian nữa: ở đó, các lộ trình điều hướng không đẳng cấu với môi trường được tri giác, và các vật thể thay đổi khi được tương tác hoặc thậm chí chỉ khi bị nhìn vào. Quay lại với các ví dụ: P.T. buộc người chơi lặp đi lặp lại việc bước qua một hành lang có vẻ vừa đồng nhất vừa không đồng nhất với chính nó. Ở cấp độ căn bản nhất, đây là một biến thể đơn giản của logic Euclid: hành lang của P.T. dường như giữ nguyên hình dáng và cấu trúc trong khi những gì chứa bên trong nó thay đổi — không gian tỏ ra như một vật chứa trung tính. Đi dọc hành lang, rẽ qua góc ngoặt duy nhất của nó, bước ra cánh cửa ở đầu bên kia, người chơi thấy mình bước qua cánh cửa đó để quay trở lại đúng cái hành lang có vẻ y hệt ban đầu (» Hình 2). Dù gây mất phương hướng, sự dịch chuyển vị trí này vẫn có thể được bỏ qua như một phép dịch chuyển tức thời ngầm đưa người chơi về lại lối vào. Tuy nhiên, có hai yếu tố làm phức tạp thêm vấn đề. Thứ nhất là các hành lang luôn có cùng bố cục, nhưng lại khác nhau về trang trí và đồ đạc nội thất. Điều này có thể được lý giải theo phương diện thời gian — những thay đổi này xảy ra trong khoảng thời gian di chuyển từ lối ra trở về lối vào — hoặc theo phương diện không gian — không chỉ có một, mà có nhiều hành lang.

Yếu tố phức tạp thứ hai là đoạn cầu thang ngắn ở cuối hành lang, dẫn xuống một căn phòng tầng hầm không có cửa sổ. Người chơi đều đi xuống mỗi khi đến cuối hành lang, đồng nghĩa với việc bất kể họ tri giác đây là một hay nhiều hành lang, lộ trình của nhân vật người chơi là một vòng xoắn ốc đi xuống (» Hình 3). Điều này không chỉ mang ý nghĩa biểu tượng — trong thế giới siêu nhiên của P.T., thật khó để không hiểu chuyển động này như sự sa chân xuống cõi điên loạn hay địa ngục — mà còn góp phần tạo nên cảm giác mất phương hướng mà không gian này khơi gợi. Ba cách hình dung về không gian — một hành lang đồng nhất biến đổi theo thời gian, nhiều hành lang gần như y hệt cùng nằm trong một không gian, và một vòng xoắn ốc đi xuống gồm các vòng lặp của cùng một căn phòng — chính là ba trạng thái của một vật thể đa ổn định.

*Hình 2. Hành lang đơn lẻ trong P.T.*

![](img/cap-29.jpg)

Khoang cầu thang trong Antichamber vận hành tương tự, đưa người chơi trở lại đúng điểm xuất phát sau khi đi xuống hoặc đi lên. Dù lộ trình điều hướng và không gian được tri giác trong cả hai trường hợp đều hoàn toàn không đẳng cấu, hình học không gian ở đây ít gây lạ hoá hơn so với P.T. Tại đây, người chơi rẽ qua ba góc ngoặt trước khi quay lại điểm ban đầu, nhờ đó ít nhất vẫn bảo toàn được tính định hướng chính xác. Trong khi P.T. làm người chơi bất an thông qua những thay đổi đôi khi rất nhỏ nhặt trong cách bài trí nội thất giữa các phiên bản hành lang khác nhau, Antichamber lại lược bỏ mọi chi tiết. Những bức tường trắng không vân bề mặt khiến ta không thể phân biệt bức này với bức kia, biến những ánh đèn màu điểm xuyết thành các dấu hiệu trừu tượng, rành mạch cho tính đặc thù. Những yếu tố duy nhất trong thế giới game mà người chơi có quyền chủ động (agency) trực tiếp tác động lên là các khối lập phương nhiều màu, có thể dùng cho nhiều mục đích, từ kích hoạt công tắc đến xây tường hay bục đỡ. Tuy vậy, chúng lại cực kỳ thiếu tính thường tồn và bốc hơi trong nhiều tình huống. Thậm chí một số bức tường, sàn và trần nhà còn có độ rắn chắc thay đổi tuỳ thuộc vào việc, chẳng hạn, người chơi có đang nhìn vào chúng hay không. Phần lớn các cánh cửa trong game sẽ đóng lại sau lưng avatar, nhưng trong nhiều trường hợp, gần như không thể xác định được khi nào

*Hình 3. Chuỗi hành lang tạo thành vòng xoắn ốc đi xuống trong P.T.*

![](img/cap-30.jpg)

ngưỡng cửa của chúng bị vượt qua, tức là avatar có thể tiến sâu vào hành lang đến mức nào một cách an toàn trước khi lối quay lại bị chặn đứng. Cách duy nhất để nắm bắt các chi tiết hình học trong trường hợp này là giữ ánh nhìn cố định vào cánh cửa và di chuyển từng bước nhỏ nhất có thể, rồi cuối cùng đánh dấu điểm không thể quay đầu hoặc chèn cánh cửa bằng một trong các khối lập phương mà người dùng có thể thao tác trong game. Chỉ đến lúc đó người chơi mới có thể cảm thấy an tâm khi quay lưng avatar lại với cánh cửa đang xét, nhờ đã tái khẳng định được tính thường tồn của vật thể. Tuy nhiên, tất cả những hành động này chỉ tạo ra thứ có thể gọi bằng một cách nói nghịch hợp là tính thường tồn tạm thời, bởi chính các vật thể trong game mà người chơi điều khiển — những khối lập phương — vốn không thường tồn, sẽ bị xoá khỏi hành trang của avatar tại những không gian trung chuyển kiểu khoang khoá khí, và quan trọng hơn, sẽ bị đặt lại về vị trí ban đầu mỗi khi avatar hồi sinh (vốn diễn ra rất thường xuyên).

Hệ quả của sự kết hợp giữa tính phi đặc trưng và sự biến đổi liên tục này là một dạng thức của tính đa ổn định khác biệt về căn bản so với các dạng thức thị giác và ngữ nghĩa — những dạng vốn dựa trên việc tri giác một vật thể tĩnh tại theo những cách thức khác nhau nhưng đều có nghĩa như nhau. Hiệu ứng gây bất an sâu sắc của các môi trường này bắt nguồn từ một sự mơ hồ không thể giải quyết bằng các phương pháp quen thuộc, bởi tính đa ổn định của vật thể không mang tính tri giác mà mang tính bản thể học.

Nói cách khác, các vật thể bắt gặp trong những không gian game phi Euclid thiếu vắng tính thường tồn, và qua đó đảo lộn một trong những nguyên lý đầu tiên mà con người nương tựa trong “nỗ lực bảo toàn trật tự và tính mạch lạc trong thế giới” (Moore và Meltzoff 1999, 641). Tính thường tồn của vật thể nhìn chung được cho là hình thành ở con người vào năm tuổi thứ hai,^3^ thời điểm trẻ nhỏ bắt đầu “phân tích nhiều biểu hiện khác nhau như những hiện thân của cùng một cá thể nền tảng […] Cả việc phân loại các nhóm thực thể lẫn việc lần theo căn tính của các cá thể xuyên suốt thời gian và không gian đều hữu hiệu trong việc tách lọc các yếu tố bất biến và giản lược tính đa bội bề ngoài” (sđd.). Các quá trình nhận thức nhằm phân tích thế giới để nhận diện biến số và bất biến phức tạp đến mức chúng đặt nền móng cho nhiều quá trình nhận thức bậc cao mà mãi về sau ta mới học được: “Trẻ nhỏ ban đầu không hiểu rằng các vật thể vật chất, với tư cách là vật thể, mang tính thường tồn, mà đúng hơn là khám phá ra rằng có những phép biến đổi nhất định bảo toàn được tính thường tồn” (sđd., 642). Trong số những phát triển nhận thức có liên hệ với điều này có sự thấu hiểu về quan hệ nhân quả cũng như về quyền chủ động (agency) của người khác (Piaget 2013, 378).

Xét trong các ví dụ nêu trên, tính thường tồn của vật thể bị xói mòn một cách hữu hình khi người chơi phải giữ ánh nhìn của avatar hướng thẳng vào một vật thể để đảm bảo nó không biến mất — chính xác là điều mà từ thuở ấu thơ ta đã học rằng không cần thiết và dứt khoát không phải một hành vi hàm chứa quyền chủ động (agency). Các không gian này đa ổn định về mặt bản thể học, biến chuyển từ cấu hình không gian này sang cấu hình không gian khác, thách thức giả định của Euclid về tính ổn định không gian. Vì căn tính của vật thể, quan hệ nhân quả và quyền chủ động (agency) hiển nhiên gắn kết sâu sắc với tính thường tồn của vật thể, mỹ học chung của các thế giới game phi Euclid hiện lên rõ nét. Các game phi Euclid kết nối những yếu tố này thông qua không gian của chúng và làm lung lay một số quy tắc kinh nghiệm (heuristics) nền tảng nhất để kiến tạo ý nghĩa mà ta đã lĩnh hội từ thời thơ ấu. Chúng đặt người chơi đối diện với những môi trường không thường tồn, thiếu vắng các đặc điểm nhận diện riêng biệt, và do đó khiến ngay cả việc xác định vị trí xuất phát của avatar cũng trở nên khó khăn, chứ chưa nói đến việc điều hướng qua các môi trường phức tạp. Chuyển động có chủ đích bị tổn hại, dẫn đến sự đánh mất quyền chủ động (agency) (Sicart 2013, 104).

### Kết luận

Khi các không gian game tước bỏ khả năng điều hướng đáng tin cậy của người chơi bằng cách khước từ những quy luật bất biến, chúng không chỉ làm suy yếu một trong những khía cạnh nền tảng nhất của game — sự điều hướng không gian — mà còn cản trở năng lực suy luận nói chung của người chơi. Mặc dù Antichamber cho phép người chơi tìm ra các lời giải logic cho cấu hình không gian của nó (bằng cách tư duy vượt ra ngoài chiếc hộp theo cả nghĩa bóng quen thuộc lẫn nghĩa đen hoàn toàn xác thực trong trường hợp này), game vẫn đưa thêm một tầng khó khăn vào quá trình ấy khi gợi mở cho người chơi rằng không chỉ các mô thức hành vi đã định hình sẵn có thể không còn áp dụng được, mà cả những phương pháp ta từng dùng để hình thành chúng từ thuở nhỏ (vốn là nền tảng cho toàn bộ tư duy lý tính của ta) cũng có thể không còn đúng nữa. Ngay cả khi chẳng có chút tương đồng bề ngoài nào với thứ ta thường gọi là game kinh dị, đây vẫn là một trạng thái bất an sâu thẳm có tiềm năng khơi dậy nỗi kinh hoàng siêu phàm nơi người chơi — một tiềm năng đã được hiện thực hoá trọn vẹn trong P.T. với hiệu ứng rùng rợn.

Khi tước đi khả năng tin cậy vào tính thường tồn của vật thể ở chúng ta, các game được bàn luận ở đây không chỉ dừng lại ở việc tạo nên một hành trình điều hướng giàu tính chơi đùa trong các không gian game. Chúng vượt xa sự bất hoà nhận thức trong việc lạ hoá không gian và ném ngược nhận thức của chúng ta trở về một giai đoạn đã qua trong sự phát triển của trẻ nhỏ, tước đoạt khỏi ta một số phương tiện thiết yếu nhất, căn bản nhất và được nương tựa nhiều nhất để ứng xử với thế giới. Khi đặt ta trước những không gian khước từ thành tựu nhận thức sơ khởi của mình là tính thường tồn của vật thể, chúng chỉ để lại cho ta phương pháp thử và sai — giai đoạn liền trước đó trong sự phát triển của trẻ — và về sau buộc ta phải thực hiện việc lập bản đồ tinh thần phi Euclid, vượt thoát khỏi những năng lực điều hướng đã định hình sẵn để đạt tới một cảm giác mãn nguyện nâng cao hơn. Bởi vậy, bất chấp sự khác biệt giữa chúng, cả hai ví dụ đều chia sẻ một mỹ học chung: sự lạ hoá nhận thức căn bản.

**Chú thích**

1. Tôi áp dụng cùng cách tiếp cận này và nhiều lý thuyết tương tự cho các ví dụ khác trong một bài nghiên cứu tập trung vào tiềm năng thẩm mỹ của các không gian phi Euclid bên ngoài bối cảnh tự sự của thể loại kinh dị và nỗi sợ hãi hiện sinh (Backe 2020).

2. Vì những lý do không được tiết lộ, Konami đã quyết định gỡ bỏ P.T. khỏi PlayStation Store — nguồn phân phối duy nhất — tạo ra một tiền lệ cho việc một nhà phát hành lớn tìm cách xoá sổ một game khỏi diễn ngôn công chúng, biến game thành một truyền thuyết đô thị và khiến những chiếc máy PlayStation có cài sẵn game dài 30 phút này trở thành món đồ sưu tầm với mức giá tăng vọt.

3. Hiện vẫn có những tranh luận về độ tuổi trung bình và cách thức đạt được tính thường tồn của vật thể. Trước những thách thức phương pháp luận khó tránh khỏi (Krøjgaard 1998) của chủ đề này, “[t]ính thường tồn của vật thể ở trẻ nhỏ vẫn là một bí ẩn sau bốn thập kỷ nghiên cứu” (Moore và Meltzoff 1999, 623).

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1: Screenshot by the author (Demruth 2013).
:::

::: {.biblio}
Fig. 2–3: Graphic by the author.
:::

*Danh mục game*

::: {.biblio}
Antichamber (Alexander Bruce/Demruth, Demruth 2013).
:::

::: {.biblio}
P.T. (7780s Studios \[Kojima Productions\], Konami 2014).
:::

::: {.biblio}
Portal (Valve Corporation, Valve Corporation 2007).
:::

*Tài liệu*

::: {.biblio}
Aarseth, Espen. 2001. “Allegories of Space: The Question of Spatiality in Computer Games.” In Cybertext Yearbook 2000, edited by Markku Eskelinen and Raine Koskimaa, 152–71. Nykykulttuurin tutkimuskeskuksen julkaisuja/Publications of the Research Centre for Contemporary Culture 68. Jyväskylä: University of Jyväskylä.
:::

::: {.biblio}
Babic, Edvin. 2007. “On the Liberation of Space in Computer Games.” Eludamos 1 (1). Accessed November 15, 2019. https://eludamos.org/index.php/eludamos/article/view/4/6.
:::

::: {.biblio}
Backe, Hans -Joachim. 2020. “Spaces of Allegory: Non-Euclidean Spatiality as a Ludo-Poetic Device.” In Proceedings of DiGRA 2020. Conference Proceedings. Accessed November 5, 2020. http://www.digra.org/digital-library/publications/spaces-of-allegory-non-euclideanspatiality-as-a-ludo-poetic-device/.
:::

::: {.biblio}
Cooper, Joel. 2007. Cognitive Dissonance: Fifty Years of a Classic Theory. Reprint. Los Angeles, London, New Delhi: SAGE Publications.
:::

::: {.biblio}
Costikyan, Greg. 2013. Uncertainty in Games. Playful thinking series. Cambridge, MA, London: MIT Press.
:::

::: {.biblio}
Fernández-Vara, Clara. 2011. “Game Spaces Speak Volumes Indexical Storytelling.” In Proceedings of DiGRA 2011 International Conference: Think Design Play. Hilversum, September 14–17, Conference Proceedings. Accessed November 15, 2019. http://www. digra.org/wp-content/uploads/digital-library/Game-Spaces-Speak-Volumes.pdf.
:::

::: {.biblio}
Fernández-Vara, Clara, José Pablo Zagal, and Michael Mateas. 2007. “13. Evolution of Spatial Configurations in Videogames.” In Worlds in Play: International Perspectives on Digital Games Research, edited by Suzanne de Castell and Jennifer Jenson, 159–68. New York: Peter Lang Publishing.
:::

::: {.biblio}
Fraser, Benjamin. 2011. “Why the Spatial Epistemology of the Video Game Matters: Metis, Video Game Space and Interdisciplinary Theory.” Journal of Gaming & Virtual Worlds 3 (2): 93–106.
:::

::: {.biblio}
Gazzard, Alison. 2009. “Teleporters, Tunnels & Time: Understanding Warp Devices in Videogames.” In Breaking New Ground: Innovation in Games, Play, Practice and Theory; Proceedings of the 2009 Digital Games Research Association Conference, edited by Barry Atkins, Helen Kennedy, and Tanya Krzywinska. London, September 1–4, Conference Proceedings. Accessed November 15, 2019. http://www.digra.org/digital-library/publications/teleporterstunnels-time-understanding-warp-devicesin-videogames/.
:::

::: {.biblio}
Giddings, Seth, and Helen Kennedy. 2008. “Little Jesuses and Fuck-Off Robots: On Cybernetics, Aesthetics and Not Being Very Good at Lego Star Wars.” In Pleasures of Computer Gaming: Essays on Cultural History, Theory, and Aesthetics, edited by Melanie Swalwell and Jason Wilson, 13–32. Jefferson: McFarland. Accessed November 15, 2019. http://eprints.uwe.ac.uk/8360/2/fuckoff\_robots.pdf.
:::

::: {.biblio}
Günzel, Stephan. 2008. “The Space-Image. Interactivity and Spatiality of Computer Games.” In Conference Proceedings of the Philosophy of Computer Games 2008, edited by Stephan Günzel, Michael Liebe, and Dieter Mersch. Potsdam, May 8–10, 2008, Conference Proceedings, 170–89. Potsdam: Potsdam University Press. Accessed November 15, 2019. https://publishup.unipotsdam.de/opus4-ubp/frontdoor/deliver/index/docId/2555/file/digarec01\_10.pdf.
:::

::: {.biblio}
Günzel, Stephan, Michael Liebe, and Dieter Mersch, eds. 2008. Conference Proceedings of the Philosophy of Computer Games 2008. Potsdam, May 8-10, Conference Proceedings. Potsdam: Potsdam University Press. Accessed November 15, 2019. https://publishup.uni-potsdam.de/opus4- ubp/frontdoor/index/index/docId/2550.
:::

::: {.biblio}
Habel, Chad, and Ben Kooyman. 2013. “Agency Mechanics: Gameplay Design in Survival Horror Video Games.” Digital Creativity 25 (1): 1–14. https://doi.org/10.1 080/14626268.2013.776971.
:::

::: {.biblio}
Hartshorne, Robin. 2000. Geometry: Euclid and Beyond. Undergraduate Texts in Mathematics. New York: Springer.
:::

::: {.biblio}
Ihde, Don. 2012. Experimental Phenomenology: Multistabilities. 2nd ed. Albany: State University of New York Press.
:::

::: {.biblio}
Jenkins, Henry. 2004. “Game Design as Narrative Architecture.” In First Person: New Media as Story, Performance, and Game, edited by Noah Wardrip-Fruin and Pat Harrigan, 118–30. Cambridge: MIT Press.
:::

::: {.biblio}
Johnson, Daniel. 2015. “Animated Frustration or the Ambivalence of Player Agency.” Games and Culture 10 (6): 593–612. https://doi.org/10.1177/1555412014567229.
:::

::: {.biblio}
Keogh, Brendan. 2018. A Play of Bodies. How We Perceive Videogames. Cambridge: MIT Press.
:::

::: {.biblio}
Krøjgaard, Peter. 1998. “Forskningen vedrørende objektpermanens: Et ‘review’ af de undersøgelser, der anvender velkendte objekter/Research on Object Permanence: A Review of Studies that Use Familiar Objects.” Nordisk Psykologi 50 (4): 258–79. https://doi.org/10.1080/00291463.1998.1 1863931.
:::

::: {.biblio}
Leirfall, Anita. 2013. “Computer Game Space as Directional Space: How to Orient Myself in Computer Game Space?” In Proceedings of the Philosophy of Computer Games 2013, Computer Game Space: Concept, Form and Experience. Bergen, October 2–4, Conference Proceedings. Accessed November 15, 2019. https://gamephilosophy2013.w.uib.no/files/2013/09/CG\_Space\_as\_Directional\_ Space\_Leirfall\_Oct2013.pdf.
:::

::: {.biblio}
Liboriussen, Bjarke. 2008. “The Landscape Aesthetics of Computer Games.” In Conference Proceedings of the Philosophy of Computer Games 2008, edited by Stephan Günzel, Michael Liebe, and Dieter Mersch. Potsdam, May 8–10, Conference Proceedings, 144–55. Potsdam: Potsdam University Press. Accessed November 15, 2019. https://publishup.uni-potsdam.de/frontdoor/index/index/docId/2557.
:::

::: {.biblio}
McGregor, Georgia Leigh. 2007. “Situations of Play: Patterns of Spatial Use in Videogames.” In Situated Play: Proceedings of the Third International Conference of the Digital Games Research Association, edited by Akira Baba. Tokyo, September 24–28, Conference Proceedings, 537–45. Accessed November 15, 2019. http://www.digra.org/digital-library/publications/situations-ofplay-patterns-of-spatial-use-in-videogames/.
:::

::: {.biblio}
Moore, M. Keith, and Andrew N. Meltzoff. 1999. “New Findings on Object Permanence: A Developmental Difference between Two Types of Occlusion.” The British Journal of Developmental Psychology 17 (4): 623–44. https://doi.org/10.1348/026151099165410.
:::

::: {.biblio}
Murray, Janet Horowitz. 1998. Hamlet on the Holodeck: The Future of Narrative in Cyberspace. Cambridge: MIT Press.
:::

::: {.biblio}
Nitsche, Michael. 2008. Video Game Spaces: Image, Play, and Structure in 3D Worlds. Cambridge, MA: MIT Press.
:::

::: {.biblio}
Piaget, Jean. 2013. Construction of Reality in the Child. Milton Park: Routledge.
:::

::: {.biblio}
Sicart, Miguel. 2013. Beyond Choices: The Design of Ethical Gameplay. Cambridge, MA: MIT Press.
:::

::: {.biblio}
Švelch, Jaroslav. 2008. “What You Can’t See Is What You Don’t Get.” In Proceedings of the 2008 Conference on Future Play Research, Play, Share—Future Play ‘08, edited by Bill Kapralos, Mike Katchabaw, and Jay Rajnovich. Toronto, November 3–5, Conference Proceedings, 212–15. New York, NY: ACM Press. https://dl.acm. org/citation.cfm?doid=1496984.1497026.
:::

::: {.biblio}
Tamborini, Ron, and Nicholas D. Bowman. 2010. “Presence in Video Games.” In Immersed in Media: Telepresence in Everyday Life, edited by Cheryl C. Bracken and Paul Skalski, 87–109: New York, London: Routledge.
:::

::: {.biblio}
Taylor, Laurie N. 2003. “When Seams Fall Apart: Video Game Space and the Player.” Game Studies: The International Journal of Computer Game Research 3 (2). Accessed November 15, 2019. http://www.gamestudies.org/0302/taylor/.
:::

::: {.biblio}
Totten, Christopher W. 2014. An Architectural Approach to Level Design. Boca Raton: CRC Press.
:::

::: {.biblio}
Wilson, Laetitia. 2003. “Interactivity or Interpassivity: A Question of Agency in Digital Play.” In MelbourneDAC, the 5th International Digital Arts and Culture Conference, edited by Adrian Miles. Melbourne, May 19–23, Conference Proceedings. Accessed November 15, 2019. https://www.academia.edu/1367070/Interactivity\_or\_interpassivity\_A\_question\_ of\_agency\_in\_digital\_play.
:::

::: {.biblio}
Yevin, Igor. 2006. “Ambiguity in Art.” ComPlexUs 3 (1–3): 74–82. 2019. https://doi.org/10.1159/000094190.
:::

## “Tôi thích cách bạn có thể nhìn thấy đáy của vũ trụ từ căn phòng này.”: Kiến trúc Thực–Ảo trong The Beginner’s Guide của Davey Wreden

*Benjamin Beil*

Tóm tắt The Beginner’s Guide (Everything Unlimited Ltd. 2015) là game tiếp theo của Davey Wreden sau The Stanley Parable (Galactic Café 2013), tác phẩm từng được giới phê bình đánh giá rất cao. Đây là một tập hợp các game thử nghiệm dang dở do một nhà phát triển tên là Coda tạo ra. Davey Wreden dẫn dắt người chơi đi qua những mảnh game này nhằm khám phá tính cách của Coda. Thoạt nhìn, The Beginner’s Guide là một sự giải cấu trúc đối với kiến trúc game: game không cố che giấu tính nhân tạo của bối cảnh, sử dụng các mô hình đa giác và texture hết sức cơ bản, thậm chí phơi bày cả những bất thường và glitch (lỗi hiển thị) trong cấu trúc màn chơi của nó. Nhưng nhìn kỹ hơn, vai trò của những vết nứt trong kết cấu thế giới hư cấu của game dường như phức tạp hơn nhiều, khi một số glitch hoá ra lại là những sự tái sắp đặt được kiến tạo cẩn thận giữa góc nhìn bên trong và bên ngoài đối với thế giới game. Theo cách đó, khám phá thực sự dường như nằm ở chỗ: game không chỉ là những thế giới hư cấu mà còn là những vật thể tự thân — và bằng cách nhấn mạnh, đón nhận bản chất là những vật thể được kiến tạo của mình, những thế giới hư cấu rạn vỡ ấy lại trở nên phần nào thực hơn.

Từ khoá The Beginner’s Guide, game indie, quyền tác giả, thực, ảo, hư cấu

### Thay cho lời dẫn nhập: Phần dẫn nhập của The Beginner’s Guide

The Beginner’s Guide (Everything Unlimited Ltd. 2015) mở đầu bằng một màn hình trắng và một đoạn độc thoại thuyết minh dài:

> Xin chào, cảm ơn bạn rất nhiều vì đã chơi The Beginner’s Guide. Tên tôi là Davey Wreden, tôi là người viết kịch bản cho The Stanley Parable, và trong khi game đó kể một câu chuyện khá phi lý, thì hôm nay tôi sẽ kể cho bạn nghe về một chuỗi sự kiện diễn ra từ năm 2008 đến năm 2011. Chúng ta sẽ cùng xem những game do một người bạn của tôi tên là Coda tạo ra. Những game này có ý nghĩa rất lớn đối với tôi. Tôi gặp Coda vào đầu năm 2009, vào lúc tôi đang thực sự chật vật với vài chuyện cá nhân, và tác phẩm của cậu ấy đã mở ra cho tôi một hướng đi đầy sức mạnh; tôi thấy đó là một điểm quy chiếu tuyệt vời cho kiểu tác phẩm sáng tạo mà tôi muốn làm (sđd.).

Màn hình trắng mờ dần rồi hiện ra hình ảnh đa giác thấp (low-polygon) của một thị trấn sa mạc vùng Trung Đông. Hầu hết người chơi sẽ thấy gợi nhớ đến một game bắn súng nhiều người chơi thông thường, dù khẩu súng góc nhìn thứ nhất đặc trưng ở cạnh dưới màn hình đã biến mất. Thậm chí, một số người chơi có thể nhận ra rằng màn chơi đầu tiên của The Beginner’s Guide là phiên bản tái tạo (có chỉnh sửa đôi chút) bản đồ de_dust mang tính biểu tượng của Counter-Strike (Valve 2000), với bố cục gồm những hành lang khép kín thành vòng và các khoảng sân đơn lẻ (» Hình 1).

> Vậy nhé, để bắt đầu, đây theo tôi là game đầu tiên cậu ấy từng làm, đó là một màn chơi cho Counter-Strike — nhân tiện thì bạn có thể đi dạo quanh đây — và phần lớn chỉ là Coda đang học những kiến thức cơ bản về việc xây dựng một môi trường 3D. Nhưng điều tôi thích là dù cậu ấy khởi đầu từ thẩm mỹ đơn giản của một thị trấn sa mạc, sau đó cậu ấy lại rải những khối trừu tượng sặc sỡ và những thùng gỗ lơ lửng phi lý này khắp màn chơi, […] (Everything Unlimited Ltd. 2015).

*Hình 1. The Beginner’s Guide, Dẫn nhập.*

![](img/cap-31.jpg)

Nếu người chơi chọn đi dạo quanh bản đồ — điều vốn không bắt buộc, bởi game vẫn tiếp diễn mà không cần bất kỳ thao tác nào — họ thực sự có thể phát hiện ra những chiếc hộp lơ lửng, những mảng texture bị thiếu và các texture giữ chỗ (placeholder) mang màu sắc chói sáng không hề ăn nhập với thẩm mỹ chủ đề thị trấn sa mạc mà Wreden mô tả (» Hình 2). Liệu những yếu tố này có phải là một phần của câu đố nào đó không? Bí ẩn xung quanh các lỗi thị giác này lập tức được lời thuyết minh của Wreden giải đáp:

> […] và dĩ nhiên, điều đó phá vỡ ảo giác rằng nơi này THỰC SỰ là một thị trấn sa mạc, để rồi màn chơi này trở thành một kiểu danh thiếp từ người tạo ra nó, một lời nhắc rằng trò chơi điện tử này được kiến tạo bởi một con người bằng xương bằng thịt. Và nó khiến bạn phần nào tự hỏi: Điều gì đã diễn ra trong đầu cậu ấy khi cậu ấy xây dựng nơi này? Đó là điều tôi thích ở tất cả các game của Coda. Không phải vì tất cả chúng đều hấp dẫn với tư cách là game, mà vì tất cả chúng đều sẽ cho chúng ta lối tiếp cận tới người tạo ra chúng. Tôi muốn chúng ta nhìn xuyên qua bản thân các game, tôi muốn biết con người này thực sự là ai, và đó chính xác là điều chúng ta sẽ làm ở đây. Thế là, vào năm 2008, Coda bắt đầu làm những game này, và cậu ấy chẳng bao giờ phát hành bất kỳ tựa nào trong số đó. Cậu ấy không đăng chúng lên internet, cậu ấy chỉ làm ra rồi lập tức bỏ mặc chúng, để chúng nằm mãi trong máy tính của mình. Và tôi nghĩ cậu ấy thực sự ý thức rất rõ hình ảnh ẩn sĩ của bản thân; có lần cậu ấy đùa cợt đổi tên thùng rác trên máy tính thành “Thư mục Game Quan trọng”. Thế đấy, bạn biết không, cách cậu ấy làm việc chỉ đơn giản là vậy: cậu ấy có xu hướng sản xuất chúng liên tiếp hết cái này đến cái khác mà thậm chí chẳng dừng lại để cố hiểu mình vừa làm ra cái gì, cho tới khi bỗng một ngày cậu ấy dừng hẳn. Năm 2011 là dấu chấm hết, cậu ấy làm game cuối cùng của mình và từ đó đến nay chưa làm thêm tựa nào nữa. Và đó là lý do tôi nhân cơ hội này tập hợp toàn bộ tác phẩm của cậu ấy lại, bởi tôi thấy những game của cậu ấy đầy sức mạnh và thú vị, và tôi muốn tuyển tập này đến được với cậu ấy để biết đâu sẽ khích lệ cậu ấy bắt đầu sáng tác trở lại. Và nếu những người chơi game này như bạn cũng tình cờ thấy tác phẩm của cậu ấy thú vị, thì tôi tin chắc điều đó sẽ gửi đi một thông điệp khích lệ mạnh mẽ hơn nữa tới

*Hình 2. The Beginner’s Guide, Dẫn nhập.*

![](img/cap-32.jpg)

> Coda. Vậy nên, cảm ơn bạn đã đồng hành cùng tôi trong hành trình này; nếu bạn có cách diễn giải riêng nào mà tôi chưa nhắc tới ở đây, hoặc nếu bạn chỉ cần liên hệ, bạn có thể gửi email cho tôi theo địa chỉ daveywreden@gmail.com (sđd.).

Một màn hình đen khép lại màn chơi đầu tiên của The Beginner’s Guide, và dòng chữ “Đang tải — Tháng 11 năm 2008” dẫn sang nguyên mẫu tiếp theo của Coda (vốn sẽ là đối tượng phân tích của bài tiểu luận này ngay sau đây).

> Được rồi, phần giới thiệu sơ qua thế là đủ, hãy cùng xem game thực thụ đầu tiên của Coda. Trong lúc mỗi game đang tải, tôi sẽ cho bạn thấy thời điểm nó được hoàn thành; tựa đầu tiên này được làm vào tháng 11 năm 2008.

### Một game không muốn bị viết về

The Beginner’s Guide là một tạo tác kỳ lạ. Một cách mô tả xác đáng nhưng có lẽ chưa đầy đủ về game này là: đây là một tác phẩm nghệ thuật mang tính tự phản chiếu cao độ của nhà thiết kế game Davey Wreden, tác giả game indie đình đám The Stanley Parable (Galactic Café 2013). Cũng giống như The Stanley Parable, The Beginner’s Guide xoay quanh một ý tưởng trung tâm: cuộc đối đầu giữa hai cấp độ phát ngôn tự sự khác nhau, hai thẩm quyền tự sự. The Stanley Parable dàn dựng cuộc tranh chấp giữa người chơi và một người kể chuyện thuyết minh (vốn có thể được diễn giải như người kể chuyện mang quyền uy tác giả, hoặc thậm chí là chính tác giả). The Beginner’s Guide (tưởng chừng) bổ sung thêm một tầng nữa vào cấu trúc này. Khác với The Stanley Parable, người kể chuyện thuyết minh ở đây ngay từ đầu đã tự xưng là Davey Wreden, và theo một nghĩa nào đó không còn là chủ nhân của thế giới game nữa, mà chỉ là một kẻ trung gian. Người sáng tạo ra thế giới ấy là một ai khác — một nhà thiết kế game tên là Coda. Vì vậy, The Beginner’s Guide vừa phức tạp hơn vừa giản lược hơn so với người tiền nhiệm nổi tiếng của nó. Sự đan xen giữa các tầng tự sự trở nên mù mờ hơn do tính “quyền tác giả kép”. Tuy nhiên, bản thân trải nghiệm chơi lại trực tiếp hơn và đi theo một lộ trình tuyến tính. Trái ngược với The Stanley Parable, The Beginner’s Guide không có nhiều kết thúc; tính tương tác bị giới hạn trong việc di chuyển ít nhiều tự do qua từng nguyên mẫu. Người chơi chỉ là một vị khách tham quan, một khán giả đứng ngoài cuộc tranh chấp giữa Wreden và Coda.

The Beginner’s Guide (tưởng chừng) dễ giải thích nhưng lại khó tóm tắt. Mô-típ chính của game có thể nhận diện ngay lập tức, như phần mô tả màn chơi đầu tiên đã cho thấy. Tuy nhiên, toàn bộ game có cấu trúc phân tập, mỗi màn chơi là một nguyên mẫu game khác nhau (ít nhiều đã hoàn thiện). Tất cả các tập đều xoay quanh những chủ đề tương tự, nhưng lại hết sức đa dạng về thẩm mỹ lẫn cơ chế game. Do đó, The Beginner’s Guide mang đến một kiểu cốt truyện và thậm chí một kiểu niên đại, bởi các nguyên mẫu được sắp xếp theo thời điểm sáng tác. Dẫu vậy, cấu trúc tự sự của game nhiều lắm cũng chỉ mang tính lặp lại. Cuộc đối đầu giữa Wreden và Coda lại bắt đầu lại từ đầu ở mỗi màn chơi, mỗi nguyên mẫu — và luôn bỏ ngỏ, dang dở, hệt như những thử nghiệm đầy tính chơi của Coda.

Giống như The Stanley Parable, The Beginner’s Guide không chỉ tự giải thích mà còn tự thách thức và tự lý thuyết hoá chính mình như một tạo tác. Điều này biến game thành một đối tượng gần như bất khả đối với một nghiên cứu học thuật. Theo một cách nào đó, Davey Wreden đã đi trước đón đầu mọi phân tích về tác phẩm nghệ thuật của mình — hay như Laura Hudson nhận định: “The Beginner’s Guide là một game không muốn bị viết về” (nhấn mạnh trong nguyên bản, Hudson 2015).^1^ Mỗi mô-típ — mà trước hết là chủ đề quyền tác giả — đều được gọi tên rành mạch và lập tức bị giải cấu trúc. Vì vậy, phần dẫn nhập của The Beginner’s Guide không chỉ là lời giới thiệu cho game, mà tự thân nó đã là một bài phân tích — đó là lý do nó được dẫn lại ở đây chỉ với đôi chút bổ sung tối thiểu.

Nhưng vậy thì còn lại gì cho một cách diễn giải The Beginner’s Guide theo hướng nghiên cứu văn hoá? Về cơ bản, chỉ còn một kiểu “vạch trần”, một cái nhìn xuyên ra sau cuộc tranh luận thuyết minh hoa mỹ kia, bởi game có xu hướng cường điệu hoá một cách kịch tính. Trong khi The Stanley Parable chủ yếu dựa vào những tiểu phẩm tự sự hài hước và phi lý, The Beginner’s Guide lại thường quá nghiêm trọng hoá bản thân. Điều này ít đúng hơn với Coda — người chỉ hiện diện qua các nguyên mẫu của mình — nhưng lại càng đúng với Wreden, người dần trở thành nhân vật chính (hay đúng hơn là nhân vật phản diện) thực sự của câu chuyện theo diễn tiến của game. Wreden dường như bị ám ảnh bởi ý niệm rằng những game của Coda “sẽ cho chúng ta lối tiếp cận tới người tạo ra chúng” (Everything Unlimited Ltd. 2015). Và thế là anh làm đúng những gì mình tuyên bố trong phần dẫn nhập: “Tôi muốn chúng ta nhìn xuyên qua bản thân các game, tôi muốn biết con người này thực sự là ai […]” (sđd.). Thế nhưng, dĩ nhiên chẳng có Coda nào để tìm thấy ở “phía sau các game” cả, mà chỉ có Wreden, cuộc chiến giữa Wreden với Coda, và trên hết là cuộc chiến của Wreden với chính bản thân mình.

Phần dẫn nhập của game vì thế hoá ra là một dấu vết giả. Thoạt nhìn, chủ đề chính của The Beginner’s Guide có vẻ rõ ràng: Coda là ai? Coda có thật không? Wreden có phải là Coda không? Hơn nữa, cuộc tranh luận về quyền tác giả dĩ nhiên lập tức chi phối toàn bộ game. Trên một số diễn đàn, thậm chí còn có những cuộc thảo luận xoay quanh việc liệu Wreden có thực sự đánh cắp các game của Coda hay không và việc phát hành thương mại game này có hợp pháp chút nào không. Trên nền tảng phân phối kỹ thuật số Steam, một người dùng có tên “They Call Me ‘Mal’” viết với giọng hơi lo lắng: “Tôi hy vọng chuyện này là giả” (“They Call Me ‘Mal’” 2015) — và nhận được một câu trả lời vừa sâu sắc vừa hoàn toàn vô nghĩa từ người dùng “ed”: “Game này chỉ có thật theo nghĩa ẩn dụ mà thôi” (sđd.). “ed” đang ám chỉ cuộc khủng hoảng sáng tác của Davey Wreden (“Davey ngoài đời thật”), vốn được cho là nguồn gốc ra đời của The Beginner’s Guide: “Nếu bạn đọc blog của Davey ngoài đời thật về những gì anh ấy đã trải qua sau khi phát hành The Stanley Parable, thì mọi chuyện quá rõ ràng” (sđd.).

Phải thừa nhận rằng việc đồng nhất người kể chuyện với tác giả có vẻ hiển nhiên (và không nhất thiết là sai). Tuy nhiên, xét từ góc độ nghiên cứu văn hoá — lĩnh vực từ lâu đã tuyên bố cái chết của tác giả (Barthes 1977 [1967]; Foucault 2000 [1969]) — thì câu hỏi về quyền tác giả nhẹ nhất là nhàm chán, còn nặng nhất là gây lạc hướng.^2^ Trong khi The Stanley Parable đã thành công khi bổ sung những khía cạnh thú vị cho ý niệm này bằng cách dàn dựng cuộc tranh chấp quyền tác giả thành một xung đột tương tác phi lý giữa người kể chuyện và người chơi, thì The Beginner’s Guide lại đẩy cuộc tranh luận đó vào phần phi tương tác của tự sự. Xét ở phương diện này, The Beginner’s Guide rất giàu tính giải trí nhưng cũng hoàn toàn thiếu độc đáo, bởi về cơ bản nó chỉ mô phỏng lại mọi tự sự hậu hiện đại từng châm ngòi cho cuộc tranh luận này từ khoảng bốn mươi năm trước.^3^

Quan trọng hơn, việc tập trung vào câu hỏi quyền tác giả hoàn toàn không công bằng với game. Bởi dù người kể chuyện thuyết minh liên tục chủ đề hoá một cách rõ rệt những động cơ của Coda, Wreden đồng thời cũng là một người kể chuyện không đáng tin cậy, kẻ chỉ muốn khiêu khích và đánh lạc hướng người chơi bằng cách lặp đi lặp lại câu hỏi về quyền tác giả: “Bất chấp mọi cuộc tranh luận, tuyên bố và cáo buộc, đây là một câu hỏi mà The Beginner’s Guide hoàn toàn không hề quan tâm” (Martin 2015). Cuộc tranh luận về quyền tác giả chỉ là một mồi nhử đánh lạc hướng, một trò đùa được Wreden dàn dựng lại ở mỗi tập và mỗi nguyên mẫu.

Tuy nhiên, trong khi xung đột bề mặt giữa Wreden và Coda ngày càng trở nên lố bịch theo diễn tiến của trò chơi, The Beginner’s Guide cũng lộ diện như một game chứa đựng những luận điểm trầm lắng và tinh tế hơn nằm ngoài cuộc tranh luận thuyết minh ồn ào ấy. Điều này thể hiện đặc biệt rõ qua kiến trúc màn chơi phi truyền thống của game, vốn xử lý câu hỏi về tác phẩm và tác giả theo một cách khác. Khi nhắc đến những lỗi hiển hiện trong kiến trúc màn chơi của bản đồ Counter-Strike nói trên, Wreden lập luận rằng màn chơi đó là “một kiểu danh thiếp từ người tạo ra nó, một lời nhắc rằng trò chơi điện tử này được kiến tạo nên” (Everything Unlimited Ltd. 2015). Theo cách này, câu hỏi không còn là: Coda có thật không? Mà là: Game này có thật không? The Beginner’s Guide quay trở lại câu hỏi ấy nhiều lần. Thoạt nhìn, game đơn thuần trình diễn một sự giải cấu trúc đối với kiến trúc game. Các nguyên mẫu khác nhau không hề cố che giấu tính nhân tạo của bối cảnh, chúng sử dụng các mô hình đa giác và texture hết sức cơ bản, và lời thuyết minh của Wreden thậm chí còn phơi bày những bất thường cùng các glitch. Thế nhưng, nhìn kỹ hơn, vai trò của những vết nứt trong kết cấu thế giới hư cấu của game dường như phức tạp hơn nhiều, khi một số glitch hoá ra lại là những sự tái sắp đặt được kiến tạo cẩn thận, mở ra một góc nhìn mới, một viễn cảnh mới đối với thế giới phân mảnh này.

Do cấu trúc phân tập của game, việc xem xét tất cả các biến thể khác nhau của những kiến trúc màn chơi tự phản chiếu này trong một bài tiểu luận ngắn là điều nan giải (và nhàm chán); vì vậy, bài viết sẽ chỉ bàn thêm một ví dụ nữa: Escape from Whisper, màn chơi thứ hai của game, nối tiếp ngay sau phần dẫn nhập. Như trước, phần phân tích này cũng chỉ là một sự thuật lại có mở rộng đôi chút các sự kiện trong game, bởi một lần nữa, chẳng có nhiều điều để bổ sung thêm vào những mô tả và diễn giải của chính Wreden.

### Đáy của vũ trụ

Màn hình đen khép lại phần dẫn nhập của game dẫn tới một căn phòng trắng sáng rực với một cánh cửa mở ra hành lang tối (» Hình 3). Ngay khi người chơi bước vào khu vực này, tiếng còi báo động vang lên. Một giọng nữ cảnh báo người chơi qua loa phát thanh: “Whisper Machine đã kích hoạt. Tàu sắp bị phá huỷ.” Một số màn hình trên tường cũng truyền tải thông điệp tương tự kèm thêm dòng chữ: “Sơ tán ngay lập tức.” Khác với bản đồ Counter-Strike, không có quy chiếu rõ ràng nào cho kiến trúc màn chơi trong phân đoạn này, nhưng những hành lang khuôn mẫu của một trạm không gian dẫu sao vẫn có thể mang lại cảm giác khá quen thuộc với phần lớn người chơi. Giống như mọi màn chơi khác trong game, Escape from Whisper được thể hiện ở góc nhìn thứ nhất, và lần này, nguyên mẫu game thậm chí còn có một khẩu súng có thể bắn được — dù chẳng hề có mục tiêu nào trong màn chơi này.

Người chơi có thể di chuyển tự do qua các hành lang của trạm không gian. Vài giây sau khi bước vào trạm không gian, lời bình thuyết minh của Wreden bắt đầu vang lên:

> Game này có tên là “Escape from Whisper”, và đây là một trong những game có phần khuôn mẫu nhất mà bạn sẽ thấy từ Coda. Trông cứ như game này đã bị bỏ dở

*Hình 3. The Beginner’s Guide, Escape From Whisper.*

![](img/cap-33.jpg)

> giữa chừng quá trình phát triển. Chẳng hạn, bạn có khẩu súng này — thứ khiến bạn nghĩ hẳn phải có quái vật hay kẻ thù đâu đó — nhưng rồi rõ ràng là chẳng có kẻ thù nào ở bất cứ đâu cả. Bạn thậm chí còn không thể nạp đạn khi bắn hết đạn nữa. Nhưng rốt cuộc, chúng ta không thực sự biết được, biết đâu Coda lại nghĩ rằng thực ra nó đã hoàn chỉnh ngay trong chính dáng vẻ hiện tại của nó, và tôi nghĩ chúng ta nên bàn về các game của cậu ấy dựa trên những gì chúng hiện có hơn là những gì chúng không có (Everything Unlimited Ltd. 2015).

Một điểm khác biệt nữa so với màn chơi Counter-Strike là lần này người chơi không thể hoàn toàn đứng yên không làm gì. Để thúc đẩy mạch truyện và kích hoạt lời bình thuyết minh tiếp theo của Wreden, người chơi phải đi tới những vị trí nhất định trên trạm không gian. Thoạt nhìn, trạm không gian có vẻ rộng lớn và phức tạp hơn thực tế, bởi hầu hết các ngã rẽ đều là đường cụt và hầu hết các cánh cửa đều đóng kín — thực chất chỉ có duy nhất một lối đi tuyến tính.

Sau vài phút, người chơi đi đến một hành lang có khung cửa sổ lớn (» Hình 4). Tầm nhìn ra bên ngoài không chỉ cho thấy những vì sao bao quanh trạm không gian mà còn lộ ra một lỗi (tưởng chừng là lỗi) trong kiến trúc màn chơi. Ở đáy của skybox (hộp trời) bao quanh màn chơi, lớp texture bị thiếu mất. Thay vì những vì sao và khoảng tối đen của không gian vũ trụ, ta nhìn thấy một bề mặt

*Hình 4 và 5. The Beginner’s Guide, Escape From Whisper.*

![](img/cap-34.jpg)

màu xám đậm (» Hình 5).^4^ Wreden bình luận về khung cảnh này bằng một câu nói đáng chú ý: “Tôi thích cách bạn có thể nhìn thấy đáy của vũ trụ từ căn phòng này” (Everything Unlimited Ltd. 2015).

Cánh cửa ở cuối hành lang dẫn tới một mê cung.^5^ Cũng giống như thứ vũ khí trước đó ngụ ý một thử thách gameplay nhưng rốt cuộc lại hoá ra vô dụng, kỳ vọng của người chơi một lần nữa bị hụt hẫng. Wreden phản ứng như sau: “Hoá ra trên trạm không gian này có cả một mê cung! Tôi — hè, ừ thì, tôi cũng chịu. Thực sự chẳng có lý do nào cho nó mà tôi từng tìm ra được, nên để tiết kiệm thời gian tôi sẽ cho bạn nhảy cóc qua luôn” (Everything Unlimited Ltd. 2015). Ngay sau khi bước vào mê cung, người chơi được dịch chuyển tức thời tới cuối mê cung. Người chơi sau đó bước vào một căn phòng nơi có thể nhìn thấy một luồng sáng qua ô cửa sổ: đó là Whisper Machine (» Hình 6). Giọng của Wreden bình luận: “Được rồi, đây mới là phần thú vị. Game có mạch truyện về Whisper Machine và việc phải tắt nó đi, và rồi bạn đến được phòng động cơ” (sđd.).

Giọng thuyết minh của anh tạm dừng trong giây lát để người chơi có thể lắng nghe chỉ dẫn từ giọng nữ trong thông báo báo động ở đầu màn chơi. Lúc này, giọng nói ấy hướng thẳng tới người chơi:

> Này, người đằng kia, trong phòng động cơ. Bạn có thể cứu tất cả chúng tôi! Chùm tia đó đang cấp năng lượng cho Whisper Machine. Chúng ta có thể làm gián đoạn nó bằng cách đưa vào một tín hiệu nhiệt đủ lớn. Nếu bạn ... cơ thể bạn có thể chặn chùm tia đó. Đòi hỏi thế này thật quá sức, nhưng vì mạng sống của tất cả chúng tôi, bạn có làm không? Bạn có thể hy sinh bản thân mình không? (sđd.)

*Hình 6. The Beginner’s Guide, Escape From Whisper.*

![](img/cap-35.jpg)

Sau khẩu súng và mê cung, cơ chế game thứ ba này — một quyết định đạo đức đầy ý nghĩa — cũng hoá ra là giả. Nếu người chơi chần chừ không chịu bước vào chùm tia một lúc, Wreden liền can thiệp: “Đáng tiếc đây không phải điểm rẽ nhánh; lựa chọn duy nhất là bước vào chùm tia” (sđd.). ‘Điểm rẽ nhánh’ của màn chơi thực ra nằm ở chỗ khác. Khi người chơi bước vào chùm tia, góc nhìn thứ nhất nghiêng sang một bên rồi đổ sụp xuống sàn. Tuy nhiên, cái chết của nhân vật người chơi không phải là hồi kết cho chuyến tham quan có hướng dẫn của Wreden qua màn chơi Escape from Whisper.

> Để tôi tạm dừng ở đây một giây nhé. Điều bạn vừa trải qua — bước vào chùm tia rồi chết — có lẽ là điều Coda dự định ban đầu khi phát triển màn chơi này. Nhưng khi anh ấy biên dịch và chạy thử lần đầu tiên, có gì đó trục trặc, có một lỗi phần mềm ở đâu đó, và kết quả lại diễn ra thế này (sđd.).

Trò chơi được đặt lại từ đầu, và người chơi lại phải bước vào chùm tia một lần nữa. Thế nhưng thay vì hoạt ảnh chết, lần này avatar đột ngột bắt đầu bay lơ lửng rồi xuyên qua trần phòng động cơ. Góc nhìn từ bên ngoài cho thấy trạm không gian thực chất chẳng phải trạm không gian nào cả, mà chỉ là một chuỗi các căn phòng và hành lang, bao quanh bởi một skybox (hộp trời) thiếu kết cấu mặt sàn (» Hình 7).

> Chùm tia khiến bạn bắt đầu bay lơ lửng. Và đây là một khoảnh khắc quan trọng với anh ấy. Bởi đúng là về mặt kỹ thuật, đây là một glitch (lỗi hiển thị), nhưng Coda lại nhận ra một điều gì đó mang tính nhân bản trong nó, chẳng hạn như cảm giác nhỏ bé của ta trước một hệ thống hỗn loạn lớn lao hơn, hoặc trạng thái lơ lửng này có thể là thế giới bên kia, một chốn bình yên đặt cạnh tất cả sự cuồng loạn mà bạn vừa phải băng qua. Tôi thậm chí cũng không biết, tôi chẳng rõ anh ấy đã nghĩ gì, nhưng có một điều rõ ràng là sau khi làm ra thứ này, có điều gì đó đã ghim chặt trong đầu anh ấy, anh ấy muốn tạo thêm nhiều thiết kế thật kỳ quặc và mang tính thử nghiệm như vậy nữa. Thế là anh ấy dừng dự án này lại và chuyển sang hàng loạt trò chơi nhỏ xíu đi theo đủ mọi hướng (Everything Unlimited Ltd. 2015).

*Hình 7. The Beginner’s Guide, Escape From Whisper.*

![](img/cap-36.jpg)

Cùng với những lời này và góc nhìn từ bên ngoài, Escape from Whisper khép lại. Một lần nữa, việc mô tả trường đoạn này tỏ ra đầy khó khăn bởi lời bình thuyết minh tự phản chiếu can thiệp vào sự biểu đạt vốn đã khá phức tạp của kiến trúc màn chơi cùng những lỗi sai và khoảng hở được sắp đặt đầy chủ ý trong đó.

Dù kết cấu skybox bị thiếu (“đáy của vũ trụ”) và góc nhìn kết thúc về trạm không gian từ bên ngoài rốt cuộc chỉ là những vết nứt trên bề mặt ảo giác của kiến trúc màn chơi, vẫn dễ nhận thấy rằng những lỗi này được dàn dựng công phu hơn nhiều so với trong màn chơi Counter-Strike. Một lần nữa, Wreden đón đầu cách diễn giải thứ nhất về những vết nứt ấy ngay trong lời thuyết minh của mình. Anh đặt câu hỏi liệu Escape from Whisper phải chăng đơn giản là một trò chơi dang dở — “Trông có vẻ như trò chơi này đã bị bỏ dở giữa chừng khi đang phát triển” (sđd.) — nhưng rồi nhấn mạnh rằng những lỗi này là một phần của trò chơi và thậm chí định nghĩa chính trò chơi đó: “Tôi nghĩ chúng ta nên nói về các trò chơi của anh ấy theo đúng bản chất hiện có của chúng, thay vì những gì chúng không có” (sđd.). Cách tiếp cận này cũng định hình nhận xét tiếp theo trong lời thuyết minh của anh. Khi Wreden chỉ cho người chơi thấy phần kết cấu skybox bị thiếu, anh nói: “Tôi rất thích việc bạn có thể nhìn thấy đáy của vũ trụ từ căn phòng này.” Tất nhiên, câu đó có thể chỉ nghe như một lời bông đùa, nhưng cách dùng từ của Wreden lại hết sức đáng chú ý. Tại sao anh lại nói là vũ trụ, trong khi hoàn toàn có thể nói là trò chơi hay màn chơi?

### Đi đến tận đáy (của đáy vũ trụ)

Để xem xét kỹ hơn cách dùng từ đầy thú vị của Wreden, phân tích cần lùi lại một bước, cụ thể là quay về câu hỏi lời thuyết minh và thế giới game có mối quan hệ với nhau như thế nào. Cách tiếp cận thứ nhất có thể xem lời thuyết minh của Wreden đơn thuần như một dạng bình luận âm thanh (audio commentary), vốn đôi khi xuất hiện dưới dạng một bản thu bổ sung trên đĩa DVD hay Blu-ray phát hành phim ảnh, và cũng có (dù rất hiếm) trong lĩnh vực trò chơi điện tử. Chẳng hạn, các tập Half-Life 2 (Valve 2006/2007) hay các game Portal (Valve 2007/2011) cung cấp một chế độ chơi thay thế, trong đó có những bong bóng thoại lơ lửng rải rác khắp thế giới game. Khi người chơi nhấp vào các bong bóng này, họ có thể nghe những giai thoại ngắn từ đội ngũ phát triển, thường tương ứng với phân đoạn mà người chơi đang đi qua. Trong những ví dụ này cũng như các trường hợp khác, bình luận âm thanh luôn là một chế độ thay thế, một lớp bổ sung được phủ lên trên thế giới game (hư cấu). Tuy nhiên, trong trường hợp của The Beginner’s Guide, ‘trò chơi’ và ‘lời bình của nó’ lại đan quyện mật thiết vào nhau. Không có trò chơi nào tách rời khỏi lời thuyết minh — ít nhất là không có trò chơi nào có thể chơi được.

Một cách tiếp cận khác là xem phần trình bày của Wreden về các trò chơi của Coda như một hình thức tái trung giới (remediation) (Bolter and Grusin 1999), tức một trò chơi nằm trong một trò chơi. Việc các game có khả năng tích hợp nhiều phương tiện truyền thông khác nhau vào thế giới game của chúng, và sự tích hợp đó có thể mang tính tự phản chiếu ít hay nhiều, không phải là hiện tượng mới.^6^ Chẳng hạn, thế giới game của Grand Theft Auto V (Rockstar North 2013) chứa đựng hàng loạt loại hình truyền thông khác: sách, tranh vẽ, đài phát thanh (trên ô tô), ti-vi và điện thoại thông minh. Ở một vài khoảnh khắc, Grand Theft Auto V còn tiến thêm một bước khi không chỉ tái tạo phong cách nghe nhìn của một phương tiện khác, mà còn tìm cách mô phỏng một thực hành truyền thông cụ thể, như đi xem phim hay chụp ảnh đường phố (PetaPixel 2013). Tuy vậy, ngay cả khi một trò chơi điện tử tích hợp một trò chơi điện tử khác vào thế giới game của mình, điều đó cũng không tự động phá vỡ bức tường thứ tư. Jesper Juul gọi các trò chơi nằm trong trò chơi này là “trò chơi được dàn dựng” (staged games) (2005, 132), “một trường hợp đặc biệt trong đó một trò chơi trừu tượng hoặc mang phần nào tính biểu trưng được chơi bên trong một thế giới công phu hơn” (sđd.). Người chơi Grand Theft Auto V có thể chơi trò chơi điện tử QUB3D, một dạng Tetris 3D, trên máy chơi game thùng đặt trong thế giới game. Các ví dụ khác bao gồm việc chơi Maniac Mansion (Lucasfilm Games 1987) trong Day of the Tentacle (LucasArts 1993), hay Lost Vikings (Silicon & Synapse 1993) trong StarCraft II: Wings of Liberty (Blizzard Entertainment 2010). Tuy nhiên, định nghĩa của Juul về trò chơi được dàn dựng dường như không áp dụng được cho các trò chơi của Coda trong The Beginner’s Guide. Các bản mẫu (prototype) của Coda không phải là những trò chơi “được chơi bên trong một thế giới công phu hơn”; chính chúng là thế giới đó.

Cả hai nỗ lực lý giải trên vì thế đều tỏ ra chưa đủ. Trong trường hợp bình luận âm thanh, lời thuyết minh của Wreden và các trò chơi của Coda sẽ tách bạch rõ ràng; còn trong trường hợp trò chơi được dàn dựng và các kiểu đan cài liên phương tiện khác, tuy không có sự tách bạch rạch ròi nhưng lại có một thứ bậc rõ ràng giữa hai lớp. Thế nhưng, The Beginner’s Guide dường như xoay quanh việc làm mờ đi chính những ranh giới và thứ bậc ấy. Những lỗi trong kiến trúc của thế giới game không vận hành như một sự gián đoạn. Kết cấu bị thiếu và lỗi xuyên vật thể (clipping error) trở thành một hình thức biểu đạt nghệ thuật — “thứ từng cản trở tính trong suốt của phương tiện như một sự méo mó nhận thức nay trở thành một chiến lược thẩm mỹ” (Rautzenberg 2009, 236).

Do đó, cách tiếp cận thứ ba là xem các bản mẫu của Coda không phải là những trò chơi-trong-trò chơi, mà là những thế giới-trong-thế giới. Về chủ đề tính siêu quy chiếu (metareferentiality), Hans-Joachim Backe đã khảo sát kỹ các hình ảnh (tranh vẽ, ảnh chụp, áp phích) trong thế giới game của Dishonored 2 (Arkane Studios 2016) và Prey (Arkane Studios 2017) trong tiểu luận Metareferentiality Through In-game Images in Immersive Simulation Games (2018). Cả hai game đều đưa người chơi vào các thế giới truyện đan cài, chứa đựng các cấu trúc mise-en-abyme (lồng ghép tự quy chiếu) và các phép vượt tầng (metalepsis) (Harpold 2007). Bên trong các thế giới ‘sơ cấp’ của chúng tồn tại những thế giới ‘thứ cấp’ khác được lý giải bằng phép thuật (Dishonored 2) hoặc một dạng công nghệ buồng mô phỏng toàn ảnh holodeck (Prey).

Đáng tiếc, đây không phải chỗ để phân tích chi tiết cách tiếp cận hết sức thú vị của Backe. Bài viết này chỉ bàn đến phần kết luận (đã được rút gọn rất nhiều) trong văn bản của ông, nơi ông lập luận rằng Dishonored 2 và Prey sử dụng các cấu trúc thế giới-trong-thế giới như một chiến lược biểu đạt nghệ thuật. Đặc biệt, Prey — game đan cài các thế giới game của mình qua nhiều tầng lớp — rất đáng quan tâm ở đây:

> Prey […] phơi bày tính giả tạo của thế giới ảo trong nó, chỉ để khẳng định tính chân thực của những phản ứng mà nó khơi gợi. [Trò chơi] đưa lên tiền cảnh và lạ hoá chính sự biểu đạt nghe nhìn của bản thân, thậm chí đi xa tới mức phủ nhận tầm quan trọng và tính thực tại của mọi sự kiện trong đó. […] Người chơi nhận thức được rằng mọi thứ chỉ là một trò chơi, hay một trò chơi trong một trò chơi, hay một trò chơi trong một trò chơi trong một trò chơi (nhấn mạnh trong nguyên bản, Backe 2018, 9–10).

Trong Prey, việc nhận ra rằng một số thế giới game không phải ‘thật’ mà chỉ là các mô phỏng (nằm trong mô phỏng, nằm trong mô phỏng …) không dẫn đến sự đứt gãy trong ảo giác tự sự của trò chơi. Trái lại, sự đan cài của những thế giới ảo khác nhau lại tỏ ra là mô-típ tự sự chính yếu của Prey.

> Lời siêu bình luận (metacommentary) của trò chơi không bắt nguồn từ việc phá vỡ bức tường thứ tư. Thay vào đó, nó bóc tách các tầng lớp của cấu trúc mise-en-abyme gồm những môi trường mô phỏng lồng vào nhau cho tới khi, sau cùng, chạm tới cái có vẻ là tầng ‘thực tế’ (actual) hay ngoài cùng. Chính thông qua sự khiêu khích khi tuyên bố mọi hành động trong game đều phi thực tế, người chơi tinh ý được thúc đẩy suy ngẫm về ‘tính thực tế’ nói chung của các hành động trong game, và nhận ra rằng Prey đang đặt vấn đề về việc một thứ gì đó trong game có nghĩa là gì khi nó là thật, ảo, hay hư cấu (nhấn mạnh trong nguyên bản, sđd., 9).

Với phép chia ba ở cuối đoạn trích trên, Backe quy chiếu tới một tiểu luận của Espen Aarseth mang nhan đề đầy gợi mở Doors and Perception: Fiction vs. Simulation in Games, trong đó tác giả lập luận rằng “nội dung game có ít nhất ba tầng bản thể luận khác nhau: cái thật (the real), cái ảo (the virtual) và cái hư cấu (the fictional)” (2007, 3). Ví dụ ông đưa ra là rồng, mê cung và những cánh cửa — hay chính xác hơn là các loại cửa khác nhau trong Return to Castle Wolfenstein (Gray Matter Interactive 2001):

> Hầu hết các cánh cửa [trong Return to Castle Wolfenstein] chỉ đơn thuần là lớp kết cấu dán trên tường trông giống cửa, nhưng chức năng hoàn toàn mang tính trang trí. Những cánh cửa khác thực sự vận hành như một cánh cửa; chúng có thể được mở ra, đóng lại, nhìn xuyên qua, đi xuyên qua và bắn xuyên qua (sđd.).

Loại cửa thứ nhất mang tính hư cấu, còn loại thứ hai mang tính ảo, bởi nó là

> một mô hình động quy định hành vi của nó và phản hồi lại thao tác đầu vào của chúng ta. Chính hành vi mô hình này làm nó khác biệt với một hư cấu, bởi ta có thể hiểu biết sự mô phỏng một cách mật thiết hơn nhiều so với cách ta hiểu biết sự hư cấu (sđd., 1).^7^

Hệ thống thuật ngữ này giờ đây cho phép mô tả công phu hơn trường đoạn cuối cùng của màn chơi Escape from Whisper:

—

> Thứ nhất, trò chơi chứa đựng một số yếu tố hư cấu (bối cảnh khoa học viễn tưởng);

—

Thứ hai, có các yếu tố ảo (những cánh cửa mở được, một khẩu súng vô dụng); —

> Thứ ba, màn chơi chứa đựng một mê cung vừa ảo vừa thật — ảo theo nghĩa vật lý, nhưng thật theo nghĩa khái niệm (bởi nó là một trò chơi vận hành theo luật lệ). Có vẻ thật trớ trêu khi Wreden buộc người chơi bỏ qua mê cung, tức ‘phần game’ của bản mẫu;

—

> Thứ tư, góc nhìn toàn cảnh từ trên cao (bird’s eye view) ở cuối màn chơi dường như vượt ra ngoài cả ba phạm trù “thật”, “ảo” và “hư cấu”.

Góc nhìn trạm không gian từ bên ngoài vừa là một glitch vừa không phải là một glitch. Nó nhấn mạnh — hay đúng hơn là ôm trọn — trò chơi và thế giới của nó như một đối tượng được kiến tạo. Ở một khía cạnh nào đó, nó phần nào đẩy trò chơi từ địa hạt “ảo” hướng về phía “thật” — dẫu tất nhiên nó không bao giờ chạm tới cái “thật”. Cách diễn giải như vậy chắc chắn còn đáng tranh luận, nhưng nó cung cấp một lời giải thích vì sao đoạn kết của màn chơi không đơn thuần bị cảm nhận như một lỗi kỹ thuật, một sự phá vỡ ảo giác tự sự. Hầu hết người chơi đều quen thuộc với cảnh tượng một avatar đột ngột rơi xuyên qua thế giới game hoặc lơ lửng bên trên thế giới do lỗi xuyên vật thể. Một mặt, những khung cảnh này chỉ đơn giản được coi là lỗi của game engine, nhưng mặt khác, từ đó đến nay chúng đã phát triển một đời sống thẩm mỹ riêng biệt (Bainbridge and Bainbridge 2007; Berry and Dieter 2015).^8^ The Beginner’s Guide tìm cách tích hợp thứ thẩm mỹ glitch này vào phần hư cấu của nó — hoặc có lẽ ngược lại mới đúng. Nhờ vậy, trò chơi trở thành một nghiên cứu tự phản chiếu và giàu chất thơ về chính tính ảo của nó, hay đúng hơn là về tính ảo của các đối tượng bên trong nó.

> Tuy nhiên, sự giả tạo này không phục vụ cho một cú lừa; nó chính là bản thân sự vật. Wreden dùng những lời nói dối, sự đánh lừa, trò bịp và cách dẫn lạc hướng của mình để phục vụ một dạng chân lý nào đó. […] Bất kể chúng do Wreden hay Coda tạo ra, những trò chơi này đều là những đối tượng tự thân, mỗi trò chơi vừa có một thực tại nội tại — các hệ thống và luật lệ của chúng — vừa có một thực tại ngoại tại — bản chất của chúng như những đối tượng được kiến tạo, những phương thức biểu đạt, và sau cùng là những trò chơi. Đó mới là điều mặc khải đích thực của The Beginner’s Guide (Martin 2015).

Theo cách này, The Beginner’s Guide có lẽ được mô tả chính xác nhất như một bảo tàng. Tuy nhiên, không đơn thuần là một bảo tàng ảo, bởi các trò chơi của Coda không phải là những hiện vật trưng bày thông thường.^9^ The Beginner’s Guide đúng hơn là một bảo tàng mỉa mai (ironic museum) (Bann 1978), một bảo tàng tự phơi bày bản thân là thứ được kiến tạo và lắp ghép. Bảo tàng mỉa mai hiện thực hoá sự đồng tồn tại bình đẳng giữa các lớp trình bày và diễn giải khác nhau. The Beginner’s Guide cho phép các hiện vật trưng bày của nó không ngừng dao động giữa cái thật, cái ảo và cái hư cấu — và nhân tiện, cho thấy rằng trò chơi điện tử là một phương tiện biểu đạt. Không phải không mang một nét mỉa mai nào đó khi trong trường hợp này, Davey Wreden quả thực không phải là tác giả mà là người giám tuyển (curator), điều có vẻ như là một vai trò mới đầy thú vị trong các lĩnh vực thiết kế game và nghiên cứu game.

**Chú thích**

1. Tất nhiên, nhiều tác giả đã chứng minh điều hoàn toàn ngược lại, xem thêm chẳng hạn Backe and Thon 2019.

2. Cần lưu ý rằng điều này liên quan đến câu hỏi tác giả xuất hiện trong văn bản như thế nào và dưới hình thức nào. Địa vị cận văn bản (paratextual) của một số nhà thiết kế game — chẳng hạn Shigeru Miyamoto hay Hideo Kojima — với tư cách các tác giả lớn (auteur) hay ngôi sao lại là một cuộc tranh luận khác (Aarseth 2005; Demirbaş 2008).

3. Nguồn cảm hứng rõ rệt nhất có lẽ là Adaptation (đạo diễn: Spike Jonze, Mỹ 2002), một bộ phim tự phản chiếu do Charlie Kaufmann viết kịch bản (tác giả kịch bản của bộ phim tự phản chiếu Being John Malkovich, đạo diễn: Spike Jonze, Mỹ 1999). Adaptation kể câu chuyện về một nhà biên kịch (tên là Charlie Kaufmann) đang cố gắng (và tất nhiên là thất bại) chuyển thể cuốn sách The Orchid Thief (1998). Người chơi The Beginner’s Guide thậm chí có thể tìm thấy một phiên bản của The Orchid Thief trên giá sách ở Chương 10 của trò chơi.

4. Để tìm hiểu sâu hơn về nguyên lý skybox, xem chương của Bonner trong tập sách này.

5. Để có một khảo sát phê phán về vai trò của mê cung trong thế giới game kỹ thuật số, xem chương của Nohr trong tập sách này; về hành lang như một đặc trưng không gian cũng như việc sử dụng nó như một mô-típ tu từ (trope) và câu đố không gian, xem chương của Backe trong tập sách này.

6. Gundolf S. Freyermuth đã đặt ra thuật ngữ “tính liên phương tiện chuyên sâu” (intensive transmediality) (2014, 141–42) cho hình thức tích hợp này. Về chủ đề này, xem thêm bài tiểu luận xuất sắc của Ewan Kirkland về Resident Evil’s Typewriter (2009).

7. Hệ thống thuật ngữ này dường như có thể so sánh với “mô hình bậc hai” (second-order model) mà Rune Klevjer mô tả trong cách tiếp cận hiện tượng học của ông: “Các đối tượng ảo thời gian thực là những mô hình bậc hai — các mô hình thị giác của những mô hình thuật toán — xuất hiện trong trải nghiệm như các mô hình cụ thể bậc một thuộc loại giả vật lý. Những đối tượng ảo như vậy vừa đồng thời là thực thể thuật toán vừa là đối tượng hữu hình” (Klevjer 2019, 732).

8. Về một cách tiếp cận nghiên cứu nghệ thuật đối với những góc nhìn và tình huống vượt ra ngoài giới hạn bản đồ (out-of-bounds) như vậy, xem chương của Hawranke trong tập sách này.

9. Một bảo tàng ảo chỉ đơn giản sử dụng một không gian ảo (thường là World Wide Web) làm không gian trưng bày, chẳng hạn triển lãm mod nghệ thuật nổi tiếng của Anne-Marie Schleiner mang tên Cracking the Maze: Game Plug-ins and Patches as Hacker Art (1999). Xem thêm Niewerth 2018.

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1–7: Screenshots by the author, Everything Unlimited Ltd. 2015
:::

*Danh mục game*

::: {.biblio}
The Beginner’s Guide (Everything Unlimited Ltd., Everything Unlimited Ltd. 2015).
:::

::: {.biblio}
Counter-Strike (Valve, Valve, Sierra Games 2000).
:::

::: {.biblio}
Day of the Tentacle (LucasArts, LucasArts 1993).
:::

::: {.biblio}
Dishonored 2 (Arkane Studios, Bethesda Softworks 2016).
:::

::: {.biblio}
Grand Theft Auto V (Rockstar North, Rockstar Games 2013).
:::

::: {.biblio}
Half-Life 2 Episode 1 and 2 (Valve Corporation, Valve Corporation 2006–2007).
:::

::: {.biblio}
Lost Vikings (Silicon & Synapse, Interplay, Blizzard Entertainment 1993).
:::

::: {.biblio}
Maniac Mansion (Lucasfilm Games, Lucasfilm Games 1987).
:::

::: {.biblio}
Portal (Valve Corporation, Valve Corporation 2007).
:::

::: {.biblio}
Portal 2 (Valve Corporation, Valve Corporation 2011).
:::

::: {.biblio}
Prey (Arkane Studios, Bethesda Game Studios 2017).
:::

::: {.biblio}
Return to Castle Wolfenstein (Gray Matter Interactive, Activision 2001).
:::

::: {.biblio}
The Stanley Parable (Galactic Café, Galactic Café 2013).
:::

::: {.biblio}
StarCraft II: Wings of Liberty (Blizzard Entertainment, Blizzard Entertainment 2010).
:::

*Danh mục phim*

::: {.biblio}
Adaptation (D: Spike Jonze, US 2002).
:::

::: {.biblio}
Being John Malkovich (D: Spike Jonze, US 1999).
:::

*Tài liệu*

::: {.biblio}
Aarseth, Espen. 2005. “The Game and Its Name: What is a Game Auteur?” In Visual Authorship: Creativity and Intentionality in Media, edited by Torben Grodal et al., 261–69. Copenhagen: Museum Tusculanum Press.
:::

::: {.biblio}
———. 2007. “Doors and Perception: Fiction vs. Simulation in Games.” Intermédialités 9: 35–44. https://doi.org/10.7202/1005528ar.
:::

::: {.biblio}
Backe, Hans-Joachim. 2018. “Metareferentiality Through In-game Images in Immersive Simulation Games.” In Proceedings of Foundations of Digital Games (FDG18). Malmö, August 7–10, Conference Proceedings. https://doi.org/10.1145/3235765.3235799.
:::

::: {.biblio}
Backe, Hans-Joachim, and Jan-Noël Thon. 2019. “Playing with Identity Authors, Narrators, Avatars, and Players in The Stanley Parable and The Beginner’s Guide.” DIEGESIS. Interdisciplinary E-Journal for Narrative Research 8 (2): 1–25.
:::

::: {.biblio}
Bainbridge, Wilma A., and William S. Bainbridge. 2007. “Creative Uses of Software Errors: Glitches and Cheats.” Social Science Computer Review 25 (1): 61–77.
:::

::: {.biblio}
Bann, Stephen. 1978. “Historical Text and Historical Object: The Poetics of the Musée de Cluny.” History and Theory 17 (3): 251–66.
:::

::: {.biblio}
Barthes, Roland. (1967) 1977. “The Death of the Author.” In Image Music Text, edited by Stephen Heath, 142–48. New York: Hill and Wang.
:::

::: {.biblio}
Berry, David M., and Michael Dieter, eds. 2015. Postdigital Aesthetics: Art, Computation and Design. Basingstoke: Palgrave Macmillan.
:::

::: {.biblio}
Bolter, Jay David, and Richard Grusin. 1999. Remediation: Understanding New Media. Cambridge, MA: MIT Press.
:::

::: {.biblio}
Demirbaş, Yavuz Kerem. 2008. “Towards a New Understanding of Games: Auteur Game Criticism.” Accessed December 7, 2019. https://epdf.pub/towards-a-new-under standing-of-games-auteur-game-criticism. html.
:::

::: {.biblio}
Foucault, Michel. (1969) 2000. “What Is an Author?” In Modern Criticism and Theory: A Reader, edited by David Lodge, and Nigel Wood, 174–87. Harlow: Longman.
:::

::: {.biblio}
Freyermuth, Gundolf S. 2014. “Transmedia- Welten. Zehn Thesen.” In Organisierte Phantasie: Medienwelten im 21. Jahrhundert, edited by Jochen Hörisch, and Uwe Kammann, 137–47. Munich: Wilhelm Fink.
:::

::: {.biblio}
Harpold, Terry. 2007. “Screw the Grue: Mediality, Metalepsis, Recapture.” Game Studies 7 (1). Accessed December 7, 2019. http://gamestudies.org/0701/articles/harpold.
:::

::: {.biblio}
Hudson, Laura. 2015. “The Beginner’s Guide Is a Game That Doesn’t Want to Be Written About.” BoingBoing, October 2, accessed December 7, 2019. https://boingboing.net/2015/10/02/the-beginners-guide-is-a-gam.html.
:::

::: {.biblio}
Juul, Jesper. 2005. Half-Real: Video Games Between Real Rules and Fictional Worlds. Cambridge, MA: MIT Press.
:::

::: {.biblio}
Kirkland, Ewan. 2009. “Resident Evil’s Typewriter Survival Horror and Its Remediations.” Games and Culture 4 (2): 115–26.
:::

::: {.biblio}
Klevjer, Rune. 2019. “Virtuality and Depiction in Videogame Representation.” Games and Culture 14 (7/8): 724–41. https://doi. org/10.1177/1555 412017727688.
:::

::: {.biblio}
Martin, Gareth Damian. 2015. “The Reality Hunger of Davey Wreden.” Kill Screen (Website), October 21. Accessed December 7, 2019. https://killscreen.com/previously/articles/reality-hunger-davey-wreden/.
:::

::: {.biblio}
Niewerth, Dennis. 2018. Dinge—Nutzer—Netze: Von der Virtualisierung des Musealen zur Musealisierung des Virtuellen. Bielefeld: transcript.
:::

::: {.biblio}
PetaPixel. 2013. “Street Photographer Takes His Craft into the Video Game World of GTA V.” PetaPixel (blog), October 17. Accessed December 7, 2019. https://petapixel.com/2013/10/17/streetphotographer-takes-craft-video-gameworld-gta-v/.
:::

::: {.biblio}
Rautzenberg, Markus. 2009. Die Gegenwendigkeit der Störung. Zurich: Diaphanes.
:::

::: {.biblio}
Schleiner, Anne-Marie. 1999. “Cracking the Maze: Game Plug-ins and Patches as Hacker Art.” Accessed December 7, 2019. http://switch.sjsu.edu/archive/Cracking theMaze/note.html.
:::

::: {.biblio}
“They Call Me ‘Mal’”. 2015. “I hope this is fake,” comment to a discussion on steam, posted October 8. Accessed December 7, 2019. https://steamcommunity.com/app/303210/discussions/0/487870763299967332/.
:::

## Cỗ máy Thế giới: Kiến tạo thế giới tự phản chiếu trong OneShot

*Theresa Krampe*

Tóm tắt Kiến tạo thế giới (worldbuilding) trong trò chơi điện tử thường gắn liền với việc tạo ra các môi trường ảo đầy sức đắm chìm. Tuy nhiên, trong game phiêu lưu giải đố độc lập OneShot (Little Cat Feet 2016), kiến tạo thế giới lại trở thành chủ đề trung tâm của trò chơi theo một phương thức giàu tính tự quy chiếu. OneShot mở ra một vũ trụ đa tầng, nơi không chỉ các nhân vật và người chơi mà dường như chính mã nguồn của game cũng di chuyển tự do giữa các tầng bản thể. Bằng cách hướng sự chú ý vào mỹ học cũng như cơ chế của việc kiến tạo thế giới và giải kiến tạo chính kiến trúc thế giới game của mình, OneShot mời gọi sự suy tư về mối quan hệ giữa hư cấu và tính toán, giữa cái ảo và cái thực.

Từ khoá Kiến tạo thế giới (worldbuilding), trò chơi điện tử, tính tự phản chiếu, phép vượt tầng (metalepsis), sự đắm chìm

### Dẫn nhập

Các nhà nghiên cứu từ khoa học nhận thức đến tự sự học xuyên truyền thông đều nhất trí rằng kiến tạo thế giới bằng trí tưởng tượng là một hoạt động vốn dĩ tự nhiên đối với con người và giúp chúng ta thấu hiểu ‘thế giới thực’ (xem Holland 2009; Wolf 2012; Ryan 2015a). Chúng ta gắn kết với những thế giới hư cấu hiện ra qua nhiều phương tiện truyền thông khác nhau, hoặc tự dựng nên những thế giới tưởng tượng của riêng mình, bởi chúng ta tìm thấy niềm vui trong trải nghiệm được đưa sang một thực tại khác. Cùng với sự trỗi dậy của tự sự học nhận thức, sự gắn kết với các thế giới hư cấu còn được liên hệ với sự phát triển năng lực thấu cảm, thay đổi thái độ và nâng cao lý thuyết tâm trí (Mar and Oatley 2008; Kidd and Castano 2013; Nünning 2014; Fitzgerald and Green 2017).

Dù hiện nay có thể thấy mức độ phổ biến của hoạt động kiến tạo thế giới đang gia tăng trên mọi phương tiện truyền thông (xem Wolf 2012), trò chơi điện tử dường như nắm giữ một vị thế đặc quyền khi nói đến việc tạo ra các môi trường mô phỏng công phu mà người chơi có thể bước vào. Tính tương tác của chúng cho phép tiếp cận gần như trực tiếp tới các vật thể và cá thể hiện diện trong không gian game. Những khả dụng tính (affordance) công nghệ như thiết kế địa lý 3D chi tiết, khả năng phản hồi tức thì trước thao tác của người dùng, công nghệ ghi lại chuyển động và đồ hoạ tả thực như ảnh chụp càng góp phần kiến tạo một trải nghiệm tiệm cận sự trực tiếp trong suốt (Bolter and Grusin 2000, 21–24). Gần như nghịch lý, những môi trường trong game này vừa được trung gian hoá một cách triệt để vừa mang tính không gian sâu sắc. Chúng là sản phẩm của một kiến trúc tin học phức tạp—phần lớn vẫn ẩn khuất khỏi tầm mắt người chơi—thế nhưng lại được trải nghiệm như những thế giới có thể cư trú theo nghĩa gần như vật lý. Như Marie-Laure Ryan đã viết trong chuyên khảo đồng tác giả xuất bản năm 2016, Narrating Space/Spatializing Narrative: “[C]húng ta đã hình thành thói quen nghĩ về máy tính như những cỗ máy đưa ta vào một thực tại tách biệt—một địa hạt được hình dung bằng các ẩn dụ không gian” (Ryan et al. 2016, 101). Cảnh quan và kết cấu bề mặt của trò chơi, các vật thể và cư dân trong đó, cùng các khả dụng tính cho phép khám phá và tương tác với thế giới đều góp phần tạo nên một “cảm giác về nơi chốn gắn kết người chơi với các thế giới ảo” (sđd., 114).

Chương này tiếp cận vấn đề trò chơi điện tử với tư cách là các hiện tượng thế giới cũng như cảm giác đắm chìm của người chơi thông qua việc phân tích OneShot (Little Cat Feet 2016), một game độc lập phơi bày một cách đầy tự ý thức chính những cơ chế nền tảng của hoạt động kiến tạo thế giới tự sự và kiến tạo thế giới trò chơi bên trong nó. OneShot có thể được mô tả là một game phiêu lưu giải đố góc nhìn từ trên xuống. Vốn được phát triển vào năm 2014 dưới dạng phần mềm miễn phí bằng RPG Maker 2003, trò chơi đã được mở rộng và phát hành lại trên Steam vào năm 2016. Câu chuyện của OneShot theo chân Niko, một đứa trẻ bị lạc vào một thế giới xa lạ, trong nhiệm vụ (quest) của em^1^ nhằm đưa “mặt trời” của thế giới ấy—một chiếc bóng đèn—trở về vị trí ban đầu trên đỉnh một ngọn tháp ở trung tâm thế giới. Lối chơi chủ yếu xoay quanh việc giải đố nhờ sự trợ giúp của các nhân vật, vật phẩm hoặc môi trường. Một số câu đố—và đây mới thực sự là nét đáng chú ý trong lối chơi của OneShot—thậm chí còn vượt ra ngoài cửa sổ game: chúng đòi hỏi người chơi không chỉ tương tác với thế giới truyện (diegetic) của game, mà còn với những phần thuộc kiến trúc tin học của trò chơi nằm bên ngoài thế giới truyện ấy, chẳng hạn như nội dung lưu trữ trong hệ thống tệp tin của máy tính.

Trong phần tiếp theo, trước hết tôi sẽ giới thiệu một khung lý thuyết nhằm tìm hiểu thế giới game của OneShot. Lấy cảm hứng từ lý thuyết thế giới khả hữu cũng như các hướng tiếp cận nhận thức về sự đắm chìm, khung lý thuyết này tỏ ra đặc biệt hứa hẹn để bàn luận về các tầng lồng ghép phức tạp và những sự vi phạm mang tính vượt tầng (metaleptic) vốn là đặc trưng trong nghiên cứu trường hợp của tôi. Sau đó, các chiến lược kiến tạo thế giới được vận dụng trong trò chơi sẽ được phân tích chi tiết hơn, tập trung vào cách thức OneShot không chỉ hướng sự chú ý vào các chiến lược xây dựng một thế giới game hư cấu, mà còn vào kiến trúc thuộc lớp cấu trúc của nó: các cơ chế, tệp dữ liệu và những ẩn dụ không gian của các giao diện người dùng trên máy tính.

### Kiến tạo thế giới và sự đắm chìm trong trò chơi điện tử

Trong trò chơi điện tử, thậm chí còn hơn cả ở các phương tiện truyền thông khác, kiến tạo thế giới gắn liền với lý tưởng về sự đắm chìm toàn thân và việc tạo ra những môi trường ảo mà người chơi có thể bước vào. Đối với ngành công nghiệp trò chơi điện tử và đối tượng khán giả mục tiêu của nó, sự đắm chìm cũng đã trở thành một dạng từ khoá thời thượng dùng để quảng bá cho một trải nghiệm chơi game đặc biệt cuốn hút và thú vị. Tuy nhiên, khi đi vào mô tả khoa học một cách có hệ thống, sự đắm chìm vẫn nổi tiếng là khái niệm khó nắm bắt, và các lý thuyết về nó bị phân tán qua nhiều truyền thống ngành học khác nhau. Được hiểu theo nhiều cách khác nhau—là một trải nghiệm, một quá trình tâm trí hay một hiện tượng nảy sinh từ sự tương tác giữa tạo tác và người tiếp nhận—sự đắm chìm thường gắn với cảm giác tập trung cao độ và đánh mất nhận thức về môi trường vật lý (thực tế) xung quanh khi gắn kết với một thế giới tưởng tượng (Murray 1997; Gerrig 1999; Ermi and Mäyrä 2005; Ryan 2015a).

Mở rộng ý niệm về sự đắm chìm như một sự dịch chuyển từ thế giới này sang thế giới khác, Marie-Laure Ryan đề cập đến quá trình “tái định tâm hư cấu” của người tiếp nhận vào một thế giới khả hữu: một vũ trụ thay thế thường mang tính hư cấu, bao gồm một môi trường có thể cư trú với các vật thể, cá thể và sự kiện (2015a, 63). Các thế giới tưởng tượng thường sai lệch khỏi thế giới thực tại theo những cách thú vị, nhưng những sáng tạo đó không hề ngẫu nhiên. Ngay cả những thế giới kỳ ảo cũng phải giữ được tính hợp lý và tuân theo một lô-gíc nội tại nhất quán nếu muốn duy trì độ tin cậy (Wolf 2012, 33–43). Khi đang đắm mình trong quá trình chơi (hoặc đọc/xem), thế giới hư cấu có thể trở thành hệ quy chiếu chính của người chơi (người đọc/người xem), khiến họ trải nghiệm nó như thể là thực tại trong suốt thời gian ở trong đó (Ryan 2015a, 73).

OneShot giới thiệu thế giới của mình qua góc nhìn của nhân vật chính Niko, một đứa trẻ một ngày nọ tỉnh dậy trên một chiếc giường lạ lẫm trong một thế giới còn lạ lẫm hơn, để rồi biết rằng em được kỳ vọng sẽ trở thành vị cứu tinh của thế giới đó. Ban đầu, người chơi và Niko chia sẻ cùng một mức độ hiểu biết về thế giới—hay đúng hơn là sự thiếu hiểu biết về nó—và do đó cùng chia sẻ cảm giác xa lạ lẫn mất phương hướng. Điều này tạo ra một tiền đề lý tưởng cho quá trình khám phá dần dần thế giới game và các lô-gíc nội tại của nó, đặc biệt là những điểm khác biệt so với thế giới thực tại. Cuộc dịch chuyển bất ngờ của Niko từ nhà em vào thế giới game thậm chí còn phản chiếu chính quá trình tái định tâm của người chơi từ thế giới thực tại vào thế giới hư cấu của trò chơi.

Niko đóng vai trò là nhân vật người chơi theo nghĩa em có thể được người chơi điều khiển, nhưng trò chơi lại nhấn mạnh tư cách là một thực thể hư cấu của em hơn là một sự phóng chiếu đơn thuần cho quyền chủ động (agency) của người chơi trong thế giới game (về nhân vật người chơi, xem Vella 2016, 80 và nhiều chỗ khác). Do đó, quyền chủ động của người chơi trải rộng qua nhiều tầng bản thể trong trò chơi. Thứ nhất, người chơi có thể khám phá và tương tác với địa lý hai chiều của thế giới hư cấu bên trong game thông qua Niko. Tuy nhiên, thay vì nhập thân vào Niko như một hình tượng đại diện (avatar), người chơi được định vị là vị Thần của thế giới đó—một thực thể lên tiếng và tác động từ một tầng cao hơn xuống thế giới hư cấu, đồng thời dẫn dắt thiêng liêng cho người anh hùng trong nhiệm vụ của em. Thứ hai, như chúng ta sẽ thấy ở phần sau của chương này, trò chơi làm nổi bật quyền tiếp cận của người chơi đối với chính kiến trúc của game, tức là đối với các thành phần và tiến trình ở tầng tính toán vốn là điều kiện tiên quyết khiến trò chơi có thể chơi được.

Việc OneShot nhấn mạnh ranh giới giữa người chơi và nhân vật chính gợi vang ý niệm về các nhân vật như những ‘cá thể khả hữu’ vốn được đề xuất trong các lý giải tự sự học và nhận thức về kiến tạo thế giới (chẳng hạn Vella 2016, 80, dẫn lại Margolin 1990). Sử dụng khái niệm mô phỏng tâm trí, Ryan giải thích cách người tiếp nhận xây dựng các mô hình tâm trí về thế giới hư cấu mà họ bắt gặp dựa trên những tín hiệu do văn bản hay tạo tác cung cấp cũng như tri thức về thế giới thực của chính họ. Theo ý tưởng này, chúng ta có thể giả định rằng người chơi cũng xây dựng những mô hình tâm trí về bối cảnh, sự kiện và nhân vật mà họ gặp trong game. Những mô hình này có thể được hình dung như các bản mô phỏng động về một thế giới hư cấu, hỗ trợ việc hiểu các lô-gíc nội tại của thế giới đó, tiến triển tự sự của nó, đồng thời giúp người chơi theo dõi trạng thái tổng thể của thế giới (Ryan 2015a, 79). Từ bản chất là các mô phỏng tâm trí, hệ quả là thế giới và cư dân của nó được hình dung như đang tồn tại độc lập với những ký hiệu (ngôn từ, âm thanh, hình ảnh) đã sản sinh ra chúng (sđd., 62–63). Dù vẫn nhận thức được tính hư cấu của trò chơi, người đọc hay người chơi vẫn tri giác thế giới game gần giống như một không gian địa lý thực tế, và thậm chí có thể tự đặt mình bằng trí tưởng tượng vào trong tâm trí các nhân vật, chia sẻ góc nhìn, suy nghĩ và cảm xúc của họ (chẳng hạn Zunshine 2006; Kidd and Castano 2013; Nünning 2014). OneShot củng cố cách hiểu như vậy bằng cách khắc hoạ rõ ràng Niko như một nhân vật có tâm trí riêng, thậm chí có cả một cuộc sống bên ngoài thế giới game nơi em chịu sự điều khiển của người chơi.

Cho đến lúc này, tôi phần lớn vẫn đồng nhất khái niệm thế giới game với một thế giới hư cấu tình cờ nằm bên trong một trò chơi. Điều này cần được làm rõ thêm. Như Sebastian Domsch (2013) và các học giả khác đã chỉ ra một cách xác đáng, các thế giới game không đồng nhất với những thế giới hư cấu mà ta bắt gặp, chẳng hạn, trong một cuốn tiểu thuyết. Nảy sinh từ sự tương tác qua lại giữa nhiều thành tố—bao gồm lối chơi tương tác, kịch bản tự sự, cơ chế, thuật toán và trình diễn nghe nhìn—các thế giới game khác biệt với những thế giới thứ cấp mang tính ‘quy ước’ hơn ở ít nhất ba phương diện cốt yếu.

Thứ nhất, thế giới game vận hành dựa trên quy tắc. Do đó, mô hình tâm trí của người chơi phải bao quát cả thế giới truyện lẫn trò chơi với tư cách một môi trường vật lý mô phỏng dựa trên các thuật toán và quy tắc toán học (xem thêm Nitsche 2008, 8; xem thêm Buselle and Bilandzic 2017, 19). Những phương diện mà thế giới truyện khác biệt với bối cảnh thế giới thực tại của người tiếp nhận được định nghĩa bởi các quy tắc văn bản. Trong thế giới của OneShot, chẳng hạn, việc các robot chạy bằng những chiếc lọ đựng đầy tôm phát sáng và có thể đạt được ý thức là một sự thật hiển nhiên. Các quy ước thể loại có thể bổ sung thêm nhiều quy tắc và đặc tả khác. Tuyến tự sự chính của OneShot tuân theo cốt truyện nhiệm vụ nguyên mẫu xoay quanh hành trình đầy chướng ngại của người anh hùng hướng tới một đích đến. Dưới sự dẫn dắt của người chơi, nhân vật chính Niko được giao trọng trách đưa mặt trời của thế giới trở về đúng vị trí ban đầu ở ngay trung tâm bản đồ. Trái lại, các quy tắc được mã hoá quy định những khả dụng tính và giới hạn trong tương tác trò chơi của người chơi với game. Trong OneShot, chính môi trường—hay đúng hơn là năng lực của Niko khi đặt trong tương quan với các quy tắc chi phối thế giới game—thường tạo nên những thử thách chơi chủ yếu. Chẳng hạn, Niko có thể di chuyển theo phương ngang và phương dọc, nhưng không thể đi qua các ô vuông biểu thị mặt nước hay vực thẳm. Thường thì những quy tắc này cũng được phú cho ý nghĩa tự sự, ví dụ như việc Niko—khác với một số NPC—không biết bơi hay không thể bay (xem thêm Domsch 2013, 18–22). Với tư cách là những ràng buộc mang tính kiến tạo, các quy tắc được mã hoá cho phép tạo ra các câu đố không gian như mê cung, mê lộ, hoặc các thử thách giải quyết vấn đề như tìm và sửa một chiếc thuyền để Niko có thể băng qua mặt nước.

Thứ hai, vì thế giới game thường phản hồi trước các thao tác đầu vào của người chơi, người chơi phải cân nhắc cả những quyết định và hệ quả trước đó lẫn các khả dụng tính vẫn còn mở ra cho mình (Caracciolo 2014, 20, 161). Do vậy, việc theo dõi trạng thái của một thế giới game tương tác đòi hỏi phải xây dựng một hệ mô hình động thứ hai, luôn cần được cập nhật liên tục và có thể khác biệt đáng kể giữa các lượt chơi. Ngay cả khi người chơi không trực tiếp thực hiện thao tác đầu vào, những hoạt động như hoạch định chiến lược vẫn có thể cấu thành những hình thức gắn kết tương tác với thế giới đó (Calleja 2011, 41–42).

Thứ ba, theo Espen Aarseth (2001; 2019), kiến tạo thế giới trong game trước hết và quan trọng nhất liên quan đến việc biểu đạt, hiện thực hoá và thương lượng không gian.^2^ Đặc biệt là khi đạt được sự hiện diện nhập thân trong thế giới game thông qua một hình tượng đại diện, người chơi có thể trải nghiệm sự định hướng cơ thể của mình trong không gian gần như thể họ đang tương tác với thế giới thực tại (Calleja 2011, 75). Khác với việc quan sát thụ động chuyển động xuyên qua không gian trong điện ảnh phi tương tác, chuyển động trong trò chơi điện tử được trải nghiệm như quá trình điều hướng, và các vật thể lẫn môi trường có thể phản ứng trước sự hiện diện và hành động của người chơi (xem thêm Günzel 2008, 171–72, 180–81). Thay vì chỉ tiếp xúc với không gian như một biểu đạt, người chơi có thể cư trú trong không gian game và trải nghiệm cảm giác ‘đang ở đó’, hay sự hiện diện. Những người chơi gắn kết sâu sẽ bắt đầu dựng nên các bản đồ nhận thức về môi trường xung quanh, bao gồm những tuyến đường và mốc định hướng dễ nhận diện, hay vị trí của các vật thể và NPC có liên quan. Khi địa lý của thế giới game ngày càng trở nên quen thuộc, “một cảm giác thoải mái và thuộc về sẽ lắng đọng, tạo nên sự gắn bó giữa người chơi và môi trường game” (Calleja 2011, 87), và điều này đến lượt nó lại thúc đẩy sự đắm chìm của người chơi.

Tóm lại, trong phạm vi của chương này, kiến tạo thế giới trong game chỉ sự tương tác giữa các tín hiệu thị giác, thính giác, ngôn từ, lối chơi và cơ chế với các hoạt động nhận thức của người chơi; tất cả đều góp phần tạo nên ảo giác về một thế giới hư cấu nhất quán. Thông thường, sự trình hiện (và tái trình hiện) thế giới ở một mức độ nào đó được định hình bởi hành vi của người chơi và phản ứng linh hoạt trước các quyết định của họ. Gắn bó chặt chẽ với kiến tạo thế giới là khái niệm sự đắm chìm: trạng thái cảm thấy bản thân được đưa vào một thế giới game như thế.

### Những thế giới (bất) khả hữu của OneShot

Như đã gợi mở ở trên, hoạt động kiến tạo thế giới trong hư cấu có thể được hình dung bằng cách vận dụng lý thuyết thế giới khả hữu qua sự điều chỉnh của Ryan. Một thế giới thực (giả định) được bao quanh bởi các thế giới khả hữu: những thế giới không hiện thực nhưng bằng cách nào đó có thể hình dung được của giấc mơ, khát khao và câu chuyện. Khi gắn kết với thế giới truyện của một trò chơi, người chơi có thể tái định tâm từ phiên bản cá nhân về thế giới thực tại của mình sang thế giới khả hữu của trò chơi đó. Trong trạng thái đắm chìm, người chơi trải nghiệm thế giới game ‘như thể’ nó là thực tại. Đến lượt mình, thế giới game lại được bao quanh bởi các thế giới khả hữu từ giấc mơ, khát khao hay câu chuyện của các nhân vật, giúp tạo nên những thế giới đa tầng phức tạp mà không phá vỡ sự đắm chìm (Ryan 2015a, 70–75). Tuy nhiên, trong OneShot, sự cùng tồn tại của các thế giới song song, sự hiện diện của nhiều tầng lồng ghép và mối đan xen phức tạp giữa các tầng bản thể trong cùng một tác phẩm (xem Ryan 2015b, 22) kéo theo hàng loạt vấn đề lô-gíc mà Ryan (2013) xác định là đặc trưng của các thế giới bất khả hữu. Nổi bật nhất trong số đó là tính mâu thuẫn và tính bất khả về mặt bản thể. Trong trò chơi điện tử, mâu thuẫn có thể phát sinh ngay khi một game được chơi nhiều hơn một lần, bởi các chi tiết của thế giới có thể khác nhau giữa các lượt chơi. Thông thường, cả người chơi lẫn trò chơi đều bỏ qua điều này để bảo toàn sự đắm chìm trong từng lượt chơi riêng lẻ. Ngược lại, OneShot trực diện đối thoại với khả năng cùng tồn tại của nhiều phiên bản khác nhau của cùng một thế giới.

Một khi ta gỡ rối được các tầng lồng ghép phức tạp của nó, có thể nói vũ trụ của OneShot chủ yếu bao gồm “Thế giới” (“the World”), chỉ thế giới mà Niko và người chơi thấy mình đang ở đó ngay từ đầu game. “Thế giới” này là nơi sinh sống của những “NPC thông thường [có] ký ức không tồn tại vượt quá phạm vi một phiên chơi” (OneShot: Solstice, Little Cat Feet 2017). Mọi phiên bản của “Thế giới” đều được lồng ghép trong một tự sự khung bao trùm nằm ở một cấp độ bản thể cao hơn, nơi Tác giả (Author) bí ẩn được xác định là đấng sáng tạo của “Thế giới”. Trong những ghi chép mà Tác giả (hư cấu) để lại trong “Thế giới”, ta có thể tìm thấy thông tin về việc ông áp dụng “thuyết đa vũ trụ”. Theo các ghi chú của ông, những phiên bản thay thế của “Thế giới” được tạo ra theo quy luật xác suất, giống như “việc tung xúc xắc” (nhật ký của tác giả, tr. 6; OneShot). Một số nhân vật dường như tồn tại xuyên suốt các tầng: họ xuất hiện trong thế giới được lồng ghép nhưng lại nhận thức được tính lặp lại của nó, cũng như việc nó được lồng trong một thế giới khung. Khi đề cập đến thực tế rằng một trò chơi có thể được chơi nhiều hơn một lần, và thế giới game thay đổi qua mỗi lượt chơi, OneShot đã mỉa mai lật ngược chính tiền đề của mình: “bạn chỉ có một cơ hội duy nhất” (“you only have one shot”).

Bản chất kỹ thuật số của “Thế giới” càng trở nên rõ nét hơn trong chương DLC Solstice, vốn bổ sung nội dung mang đậm tính tự phản chiếu vào các phiên bản chơi lại (new game plus) của OneShot. Không chỉ có những nhân vật cụ thể giờ đây tỏ ra nhận thức được việc người chơi đã “vượt qua thành công giới hạn ‘một cơ hội duy nhất’” để chơi lại game, mà họ thậm chí còn dường như ý thức được các quá trình công nghệ, tự sự và nhận thức của việc kiến tạo thế giới (worldbuilding) vốn cần thiết để “Thế giới” có thể hình thành ngay từ đầu. Như Prototype, một nhân vật trong OneShot: Solstice, giải thích:

> Prototype: [“Thế giới”] thực sự không tồn tại trừ khi Theresa^3^ khởi chạy chương trình.

> Niko: Chương… trình sao?

> Prototype: Cỗ máy Thế giới (The World Machine). Một Trình mô phỏng Vũ trụ chạy trên máy tính của Theresa. Tất cả chúng ta đang ở trong đó ngay lúc này.

> Niko: VẬY CHÚNG TA KHÔNG CÓ THẬT SAO? […]

> Prototype: Hãy nghĩ về nó giống như… một giấc mơ của cậu vậy. Khi cậu tỉnh dậy thì nó biến mất. Nhưng khác với giấc mơ, thế giới này có một vị trí vật lý bên trong một chiếc máy tính, do Theresa vận hành. (OneShot: Solstice 2017)

OneShot tự phản chiếu khi đóng khung chính thế giới game của mình như một mô phỏng trên máy tính và qua đó hướng sự chú ý vào tính trung giới của nó. Có vẻ như chính tiền đề của trò chơi là xây dựng một ẩn dụ về việc kiến tạo thế giới trong truyền thông kỹ thuật số. Lời giải thích của Prototype thậm chí còn ăn khớp với các lý thuyết nhận thức gần đây về sự gắn kết của người chơi với thế giới game. “Cỗ máy Thế giới” không thể “vận hành độc lập” mà “đòi hỏi năng lực xử lý tinh thần của một con người thực sự từ một vũ trụ khác” để gợi hiện nên một thế giới thứ cấp đầy đắm chìm.

Cấu trúc đa vũ trụ nhiều tầng phức tạp của thế giới game OneShot mở đường cho một vấn đề logic khác: sự vượt rào qua các ranh giới thế giới bằng phép vượt tầng (metalepsis). Là một dạng bất khả về mặt bản thể, phép vượt tầng mô tả sự dịch chuyển nghịch lý từ bình diện bản thể này sang bình diện bản thể khác. Điều này có thể diễn ra dưới hình thức dịch chuyển vật lý của nhân vật từ thế giới này sang thế giới khác ở một cấp độ lồng ghép tự sự cao hơn hoặc thấp hơn (phép vượt tầng bản thể — ontological metalepsis), hoặc việc các nhân vật thể hiện nhận thức về những thế giới khác nhau này và/hoặc trò chuyện xuyên qua ranh giới của chúng (phép vượt tầng nhận thức — epistemological metalepsis) (ví dụ Nelles 1992, 94; Kukkonen 2011, 1–2). Do đó, lời giải thích của Prototype ở trên có thể được khái niệm hoá là phép vượt tầng nhận thức, trong khi việc Niko bị đưa đến “Thế giới” là một trường hợp của phép vượt tầng bản thể. Ngay cả bản thân người chơi cũng vượt tầng xuyên qua ranh giới giữa cái thực và cái hư cấu để đạt được sự hiện diện trong thế giới game với tư cách là vị thần của nó. Niko, cũng như một vài NPC, nhận thức được sự hiện diện của người chơi và quyền kiểm soát mà cô thực thi lên thế giới game. Đôi khi, Niko còn trực tiếp nói chuyện với người chơi, xin cô sự dẫn dắt hoặc an ủi.

Dù phép vượt tầng có thể kéo người chơi vào sâu hơn trong thế giới game, hỗ trợ việc xây dựng các mô hình tinh thần và qua đó gia tăng sự đắm chìm (Klimek 2009, 183–84),^4^ các chức năng có lẽ phổ biến hơn của nó lại gắn liền với tính tự phản chiếu. Theo nghĩa này, việc trò chơi trực tiếp đối thoại với người chơi và làm mờ các ranh giới bản thể trở thành phương tiện cho một siêu bình luận về thiết kế game, đồng thời khuyến khích sự suy tư về vị thế bản thể của các thế giới game nói chung. Chẳng hạn, việc sử dụng ẩn dụ về sự dẫn dắt thần thánh cũng có thể được đọc như một cách đặt vấn đề đối với vị thế tựa Chúa trời và quyền năng của người chơi lên các thế giới trong trò chơi điện tử. Hơn nữa, việc trò chơi phơi bày rõ ràng tính hư cấu của thế giới mình đe doạ phá vỡ ảo giác thẩm mỹ về sự đắm chìm trong một thế giới thứ cấp. Khi biết rằng thế giới của OneShot được mô phỏng bởi một chiếc máy tính, Niko bộc lộ cảm giác bị phản bội và thậm chí tuyệt vọng: “Tớ thậm chí còn phải cứu cái gì nữa nếu mọi thứ chỉ là… GIẢ TẠO?! […] [quay sang người chơi:] Tại sao bạn cứ đưa tớ trở lại [“Thế giới”] mãi vậy? Theresa… chẳng phải bạn được cho là một vị thần nhân từ sao?” (OneShot: Solstice 2017). Một cách hàm ẩn, trò chơi ở đây gợi nhắc đến những dè dặt phổ biến đối với việc chơi game, chẳng hạn như “niềm tin ngây thơ” và thái độ thoát ly thực tại của người chơi vốn đi kèm với sự đắm chìm, hay hoạt động chơi có vẻ vô ích và không sinh lợi. Tuy nhiên, nó cũng đặt ra những câu hỏi khó chịu hơn nhiều liên quan đến các hàm ý đạo đức trong trải nghiệm cảm xúc của người chơi — người suy cho cùng vẫn thu được đủ khoái cảm thẩm mỹ từ nỗi đau khổ của một nhân vật dễ bị tổn thương để “cứ đưa [họ] trở lại mãi” (sđd.).^5^ Nếu mở rộng cách diễn giải hơn nữa, đoạn thoại này còn ám chỉ đến một dạng âu lo hiện sinh thường gắn với phép vượt tầng, đó là mối nghi ngờ rằng trong một chuỗi nối tiếp có khả năng vô tận của các thế giới lồng ghép, thế giới thực của chính chúng ta có thể cũng chỉ là một “đồ giả” khác.

### Phá vỡ khung hình: Kiến tạo thế giới tự phản chiếu

Trong OneShot, sự vượt rào bằng phép vượt tầng không chỉ giới hạn ở cấp độ thế giới truyện mà còn liên quan đến giao diện game và các cơ chế của nó. Khi đắm chìm trong một thế giới game, người chơi thường tập trung sự chú ý vào bình diện trung giới của thế giới hư cấu cùng các cảnh quan, vật thể, nhân vật hay sự kiện của nó. Ngược lại, cấp độ mã nguồn vẫn “ẩn giấu trừ khi nó nhảy vọt ra tiền cảnh và gây ra những hành vi bất ngờ” (Nitsche 2008, 26). Tuy nhiên, OneShot lại đưa cấp độ sau ra phía trước, phô bày chính tính chất game của mình và hướng tới người chơi trong vai trò lai ghép: vừa là một sự hiện diện trong thế giới game, vừa là người vận hành một chiếc máy tính.

Như những nhận xét của Niko và Prototype được dẫn ở phần trước đã gợi ý, trò chơi nhấn mạnh tính vật chất và tính định vị của thế giới game như một mô phỏng kỹ thuật số có “một vị trí vật lý bên trong một chiếc máy tính” (OneShot: Solstice 2017). Mô-típ này được tô đậm thông qua các yếu tố gameplay vươn ra ngoài thế giới truyện của game và những câu đố chỉ có thể giải quyết bằng cách tương tác đồng thời với cả thế giới game hư cấu lẫn giao diện của chiếc máy tính thực. Chẳng hạn, mật khẩu cho chiếc máy tính trong game có thể được tìm thấy trong một tệp tài liệu giấu giữa các tệp game “thông thường” của OneShot (» Hình 1).

Trong một ví dụ đặc biệt ấn tượng gần cuối game, người chơi được yêu cầu giúp Niko đi qua một mê cung gồm các căn phòng và cánh cửa. Trong khi trước phân cảnh này, không gian game vốn được trình bày một cách liên tục, thì mê cung này lại được hiển thị theo từng khung hình rời rạc. Thay vì tuân theo logic của không gian địa lý, nó đi theo logic tính toán của các game phiêu lưu dựa trên văn bản, nơi không gian trở thành một mạng lưới các nút hoặc các phòng được kết nối bằng các liên kết (xem thêm Fernández-Vara 2007, 75–76). Các phương hướng như trái/phải hay bắc/nam trở nên vô nghĩa: nếu Niko bước vào một cánh cửa bên

*Hình 1. Tìm kiếm manh mối trong thư mục tài liệu của hệ thống giao diện máy tính thực tế.*

![](img/cap-37.jpg)

phải, họ không đi về hướng đông mà đi theo một liên kết có thể dẫn đến bất kỳ căn phòng nào sẵn có, bao gồm cả căn phòng họ vừa rời đi. Bằng cách làm mất phương hướng người chơi và đặt “tính gián đoạn của truyền thông kỹ thuật số” lên trên “những ảo giác về không gian thực” (Aarseth 2001, 164), trò chơi thách thức người chơi tư duy vượt ra ngoài cấp độ biểu trưng của game để tính đến cả tính vật chất kỹ thuật số đặc thù của nó.

“Bản đồ” duy nhất cho không gian “không thể vẽ bản đồ” này (Fernández-Vara 2007, 75–76) được lưu trữ ngoài màn hình dưới dạng mã lệnh mà chương trình có thể đọc được, nhưng người chơi bình thường thì không. Tuy nhiên, trò chơi cài sẵn một ứng dụng chương trình thứ hai (tệp .exe được đánh dấu bằng biểu tượng hình cỏ bốn lá; » Hình 1) trong thư mục tài liệu của máy tính, có chức năng dịch ngược logic tính toán thành những ký hiệu trực quan mà trí óc con người có thể đọc hiểu. Khi người chơi khởi chạy chương trình thứ hai, một cửa sổ bán trong suốt sẽ mở ra. Việc chồng nó lên cửa sổ chính của game sẽ chỉ ra con đường đúng (» Hình 2). Để tiến triển trong game cả về mặt không gian lẫn tự sự, người chơi cần ghép nối các mảnh thông tin được lưu trữ ở nhiều vị trí khác nhau trên máy tính — bao gồm nhưng không giới hạn trong thế giới game hư cấu. Do đó, câu đố này có thể được đọc như một ẩn dụ về cách nhiều thành phần (hình ảnh, văn bản, giao diện, hệ điều hành, dữ liệu, mã nguồn,…) phối hợp với nhau để tạo ra các khả dụng tính (affordance) có ý nghĩa cho việc điều hướng các không gian của một thế giới game.

Việc mổ xẻ thế giới game thành các thành phần cấu tạo nên một thái cực gần như đối lập hoàn toàn với việc kiến tạo thế giới đầy đắm chìm. Khi ảo giác thẩm mỹ tan vỡ, người chơi

*Hình 2. Các cửa sổ game chồng lên nhau trong OneShot.*

![](img/cap-38.jpg)

bị “đá văng” khỏi thế giới game; bị nhắc nhở rằng những gì được biểu trưng trước mắt chúng ta như một thế giới mạch lạc thực chất là sản phẩm của mã nguồn và các thuật toán được hiện thực hoá thông qua năng lực xử lý của máy tính. Ngay cả những “tệp” game mà người chơi được yêu cầu tương tác cũng là những ẩn dụ không gian có chức năng phiên dịch giữa ngôn ngữ toán học của hệ điều hành và tâm trí người dùng. Những ẩn dụ này — mà nổi bật nhất có lẽ là màn hình nền (desktop) — đã bị tự nhiên hoá đến mức trở nên vô hình. Đến lượt mình, OneShot phi tự nhiên hoá các quá trình tham gia vào việc xây dựng những thế giới khác nhau của không gian ảo, và qua đó khiến chúng trở nên hữu hình không chỉ với nhà thiết kế mà còn với cả người chơi.

Như vậy, các hành vi vượt tầng trong OneShot không chỉ vận dụng những cấp độ lồng ghép tự sự khác nhau về mặt bản thể, mà còn diễn ra tại giao điểm giữa thế giới truyện của game và “thế giới” của sự tính toán. Những sự vượt rào này diễn ra và trở nên hữu hình thông qua các giao diện người dùng đồ hoạ của máy tính, mà chức năng, mỹ học và các tương tác phức tạp nhiều tầng của chúng đến lượt lại trở thành đối tượng cho sự chú ý và suy tư của người chơi. Tiền đề tự sự của trò chơi về một thế giới nằm trong vòng lặp huỷ diệt và tái tạo tìm thấy sự tiếp nối về mặt chủ đề ở cấp độ siêu tự sự. OneShot tự quy chiếu khi trình bày một thế giới game luân phiên giữa sự kiến tạo thông qua worldbuilding và sự giải kiến tạo bằng cách phá vỡ ảo giác mang tính siêu quy chiếu. Ở cuối OneShot: Solstice, ngay cả ẩn dụ về sự dịch chuyển của người chơi cũng khép lại một vòng tròn trọn vẹn khi Niko bước ra khỏi cửa sổ game, băng qua màn hình nền và dường như biến mất ra ngoài khung màn hình.

### Kết luận

Giấc mơ về công nghệ kỹ thuật số, và đặc biệt là về máy tính như những “Cỗ máy Thế giới” (OneShot: Solstice 2017), đã đồng hành cùng sự phát triển của trò chơi điện tử và thực tế ảo (VR) ngay từ thuở sơ khai. Như Brenda Laurel đã diễn đạt trong Computers as Theatre, việc sử dụng các ẩn dụ không gian làm cơ sở cho thiết kế giao diện đã nuôi dưỡng ý niệm về máy tính như một đại diện của một thế giới ảo, hơn là một công cụ (đơn thuần) (2013 [1991], 151). Nhiều trò chơi, đặc biệt là các game thế giới mở và phiêu lưu, chủ yếu xoay quanh việc điều hướng, khám phá và tự sự hoá không gian, biến các môi trường 2D hoặc 3D tương tác thành những thế giới khả hữu hoàn chỉnh mà người chơi có thể cư ngụ, và trải nghiệm chúng một cách sâu sắc về mặt không gian. Thực tế rằng những vũ trụ khả hữu này lại được xây dựng trên một kiến trúc tính toán gồm mã nguồn, chương trình, dữ liệu hay các liên kết thường được che giấu kỹ lưỡng dưới nhiều lớp biểu trưng, để tránh làm xáo trộn sự đắm chìm của người chơi vào thế giới. Tuy nhiên, gần đây dường như đang xuất hiện một xu hướng, đặc biệt trong các game độc lập, nhằm phơi bày kiến trúc tính toán này như một phần của sự suy tư về các quá trình tự sự, nhận thức và tin học của việc kiến tạo thế giới vốn đặc trưng cho thể loại này.^6^

OneShot đáp lại cả hai xu hướng này — kiến tạo thế giới đầy đắm chìm và tính tự quy chiếu — bằng cách bổ sung một siêu bình luận vào phần trình bày một thế giới truyện kỳ ảo. Một mặt, trò chơi mang đến một môi trường hấp dẫn và nhiều tầng lớp để người chơi khám phá, thao tác và cư ngụ. Nó thậm chí còn diễn xuất sự dịch chuyển (mang tính ẩn dụ) của người chơi từ bình diện bản thể của thế giới thực sang thế giới lồng ghép của game, điều vốn tạo nên tiền đề cho lối chơi đắm chìm. Mặt khác, bằng cách hướng sự chú ý vào tính hư cấu của thế giới truyện, sự phụ thuộc của nó vào luật lệ và cơ chế, cũng như vào các ẩn dụ không gian cấu trúc nên kiến trúc vô hình của mã nguồn và dữ liệu game, OneShot tự phản chiếu khi đề cập đến chính tính vật chất kỹ thuật số của mình và những cách thức mà điều này tác động đến việc xây dựng thế giới game nói trên. Do đó, bên cạnh việc là một game phiêu lưu giải đố trình bày một cốt truyện nhiệm vụ (quest) khá truyền thống, OneShot còn là một siêu game (metagame) thảo luận những khái niệm trung tâm của thiết kế game. Trong bối cảnh của tập sách này, OneShot vì thế được hiểu tốt nhất như một lời bình luận đầy tự ý thức về vai trò của trò chơi điện tử như những hiện tượng thế giới, và từ đó mang lại một góc nhìn phê bình giàu sức gợi về kiến trúc tính (architectonics) của các thế giới game.

**Chú thích**

1. Vì Niko không bao giờ được xác định giới tính trong game, tôi sẽ dùng đại từ số ít “they” để chỉ nhân vật này.

2. Xem thêm chương của Marc Bonner trong tuyển tập này.

3. Trò chơi tự động sử dụng tên người dùng mặc định của máy tính để gọi người chơi.

4. Trong OneShot, chẳng hạn, khả năng giao tiếp trực tiếp và dường như không qua trung gian tạo điều kiện cho những khoảnh khắc gắn kết giữa người chơi và nhân vật chính, đồng thời khiến Niko trở nên có vẻ thật hơn một nhân vật hư cấu thông thường. Sự ngây thơ và phụ thuộc của họ vào người chơi càng giúp ta trải nghiệm Niko như một cá thể, thay vì một chuỗi mã lệnh. Người chơi — những người suy cho cùng nắm quyền kiểm soát các di chuyển và quyết định của Niko — có thể cảm thấy một tinh thần trách nhiệm và sự gắn bó cảm xúc cao độ hơn đối với nhân vật này.

5. Fritz Breithaupt sử dụng thuật ngữ “bạo dâm đồng cảm” (“empathic sadism”) để mô tả “mặt tối” này của sự gắn kết tự sự (2015, 441–444).

6. Ví dụ như The Stanley Parable (Davey Wreden, Galactic Café 2013), Pony Island (Daniel Mullins Games 2015), Undertale (tobyfox 2015), Doki Doki Literature Club (Team Salvato 2017), hay Break the Game (Fredholm 2019).

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1–2: Screenshot by the author (Degica 2016).
:::

*Danh mục game*

::: {.biblio}
Break the Game (Simon Fredholm, Simon Fredholm 2019)
:::

::: {.biblio}
Doki Doki Literature Club (Team Salvato, Team Salvato 2017)
:::

::: {.biblio}
OneShot (Little Cat Feet, Degica 2016).
:::

::: {.biblio}
OneShot: Solstice, DLC Chapter (Little Cat Feet, Degica 2017).
:::

::: {.biblio}
Pony Island (Daniel Mullins Games, Daniel Mullins Games 2015).
:::

::: {.biblio}
The Stanley Parable (Davey Wreden, Galactic Café 2013).
:::

::: {.biblio}
Undertale (tobyfox, tobyfox 2015).
:::

*Tài liệu*

::: {.biblio}
Aarseth, Espen. 2001. “Allegories of Space: The Question of Spatiality in Computer Games.” In Cybertext Yearbook 2000, edited by Markku Eskelinen and Raine Koskimaa, 152–71. Nykykulttuurin tutkimuskeskuksen julkaisuja/Publications of the Research Centre for Contemporary Culture 68. Jyväskylä: University of Jyväskylä.
:::

::: {.biblio}
———. 2019. “Ludoforming: Changing Actual, Historical or Fictional Topographies into Ludic Topologies.” In Ludotopia: Spaces, Places and Territories in Computer Games, edited by Espen Aarseth and Stefan Günzel. 127–40. Bielefeld: transcript.
:::

::: {.biblio}
Bilandzic, Helena, and Rick Buselle. 2017. “Beyond Metaphors and Traditions: Exploring the Conceptual Boundaries of Narrative Engagement.” In Narrative Absorption, edited by Frank Hakemulder, Moniek M. Kuijpers, Ed S. H. Tan, Katalin Bálint, and Miruna M. Doicaru, 11–28. Amsterdam, Philadelphia: John Benjamins.
:::

::: {.biblio}
Bolter, Jay, and Richard Grusin. (1999) 2000. Remediation: Understanding New Media. Cambridge, MA, London: MIT Press.
:::

::: {.biblio}
Breithaupt, Fritz. 2015. “Empathic Sadism: How Readers Get Implicated.” In The Oxford Handbook of Cognitive Literary Studies, edited by Lisa Zunshine, 440–60. Oxford: OUP.
:::

::: {.biblio}
Calleja, Gordon. 2011. In-Game: From Immersion to Incorporation. Cambridge, MA, London: MIT Press.
:::

::: {.biblio}
Caracciolo, Marco. 2014. The Experientiality of Narrative: An Enactivist Approach. Narratologia 43. Berlin, Boston: De Gruyter.
:::

::: {.biblio}
Domsch, Sebastian. 2013. Storyplaying: Narrative and Agency in Videogames. Berlin, Boston: De Gruyter.
:::

::: {.biblio}
Ermi, Laura, and Frans Mäyrä. 2005. “Fundamental Components of the Gameplay Experience: Analysing Immersion.” In Proceedings of the 2005 DiGRA International Conference: Changing Views: Worlds in Play, edited by Suzanne de Castell und Jennifer Jenson. Vancouver, June 16–20, Conference Proceedings, 15–27. http://www.digra.org/wp-content/uploads/digital-library/06276.41516.pdf.
:::

::: {.biblio}
Fernández-Vara, Clara. 2007. “Labyrinth and Maze: Video Game Navigation Challenges.” In Space Time Play: Computer Games, Architecture and Urbanism; The Next Level, edited by Friedrich v. Borries, Matthias Böttger, and Steffen P. Walz, 74–77. Basel: Birkhäuser.
:::

::: {.biblio}
Fitzgerald, Kaitlin, and Melanie C. Green. 2017. “Narrative Persuasion: Effects of Transporting Stories on Attitudes, Beliefs, and Behaviours.” In Narrative Absorption, edited by Frank Hakemulder, Moniek M. Kuijpers, Ed S. H. Tan, Katalin Bálint, and Miruna M. Doicaru, 49–67. Amsterdam, Philadelphia: John Benjamins.
:::

::: {.biblio}
Gerrig, Richard. 1993. Experiencing Narrative Worlds. Boulder: Taylor and Francis.
:::

::: {.biblio}
Günzel, Stephan. 2008. “The Space-Image: Interactivity and Spatiality of Computer Games.” In Conference Proceedings of the Philosophy of Computer Games, edited by Stephan Günzel, Michael Liebe, and Dieter Mersch. University of Potsdam, May 8-10, Conference Proceedings, 170–89: Potsdam: Potsdam University Press. https://publishup. uni-potsdam.de/opus4-ubp/frontdoor/deliver/index/docId/2550/file/digarec01.pdf.
:::

::: {.biblio}
Holland, Norman N. 2009. Literature and the Brain. Gainesville: PsyArt Foundation.
:::

::: {.biblio}
Kidd, David Comer, and Emanuele Castano. 2013. “Reading Literary Fiction Improves Theory of Mind.” Science 342: 377–80.
:::

::: {.biblio}
Klimek, Sonja. 2009. “Metalepsis and Its (Anti-)Illusionist Effect in the Arts, Media and Role-Playing Games.” In Metareference Across Media: Theory and Case Studies; Dedicated to Walter Bernhart on the Occasion of His Retirement, edited by Werner Wolf, 169–87. Studies in Intermediality 4. Amsterdam: Rodopi.
:::

::: {.biblio}
Kukkonen, Karin. 2011. “Metalepsis in Popular Culture: An Introduction.” In Metalepsis in Popular Culture, edited by Karin Kukkonen and Sonja Klimek, 1–21. Narratologia 28. Berlin: de Gruyter.
:::

::: {.biblio}
Laurel, Brenda. (1991) 2014. Computers as Theatre. 2nd ed. Upper Saddle River: Addison-Wesley.
:::

::: {.biblio}
Mar, Raymond A., and Keith Oatley. 2008. “The Function of Fiction Is the Abstraction and Simulation of Social Experience.” Perspectives on Psychological Science 3: 173–92.
:::

::: {.biblio}
Murray, Janet Horowitz. 1997. Hamlet on the Holodeck: The Future of Narrative in Cyberspace. Cambridge, MA: MIT Press.
:::

::: {.biblio}
Nelles, William. 1992. “Stories within Stories: Narrative Levels and Embedded Narrative.” Studies in the Literary Imagination 25 (1): 79–96.
:::

::: {.biblio}
Nitsche, Michael. 2008. Video Game Spaces: Image, Play, and Structure in 3D Game Worlds. Cambridge, MA: MIT Press.
:::

::: {.biblio}
Nünning, Vera. 2014. Reading Fictions, Changing Minds: The Cognitive Value of Fiction. Heidelberg: Winter.
:::

::: {.biblio}
Ryan, Marie-Laure. 2013. “Impossible Worlds and Aesthetic Illusion.” In Immersion and Distance: Aesthetic Illusion in Literature and Other Media, edited by Werner Wolf, Walter Bernhart, and Andreas Mahler, Vol. 6 of Studies in Intermediality (SIM), 129–46. Amsterdam: Rodopi.
:::

::: {.biblio}
———. 2015a. Narrative as Virtual Reality 2: Revisiting Immersion and Interactivity in Literature and Electronic Media. 2nd ed. Baltimore: Johns Hopkins UP.
:::

::: {.biblio}
———. 2015b. “Texts, Worlds, Stories.” In Narrative Theory, Literature, and New Media, edited by Mari Hatavara, Matti Hyvärinen, Maria Mäkelä, and Frans Mäyrä, 13–28. New York: Routledge.
:::

::: {.biblio}
———, Kenneth Foote, and Maoz Azaryahu. 2016. Narrating Space/Spatializing Narrative: Where Narrative Theory and Geography Meet. Columbus: Ohio State UP.
:::

::: {.biblio}
Vella, Daniel. 2016. “A Structural Model for Player-Characters as Semiotic Constructs.” ToDiGRA 2 (2): 79–121.
:::

::: {.biblio}
Wolf, Mark J. P. 2012. Building Imaginary Worlds: The Theory and History of Subcreation. New York: Routledge.
:::

::: {.biblio}
Zunshine, Liza. 2006. Why We Read Fiction: Theory of Mind and the Novel. Columbus: Ohio State UP.
:::

# 4. Âm thanh, công nghệ xúc giác (haptics) và nghiên cứu nghệ thuật: Các cách tiếp cận vượt ra ngoài bờ rìa không gian game

## Âm thanh không biên giới

*Marcus Erbe*

Tóm tắt Vì nhiều lý do kỹ thuật và thực tiễn khác nhau, nhiều game trên nền tảng PC cho phép người dùng chuyển đổi giữa các chế độ hiển thị khác nhau. Một trong số đó là chế độ cửa sổ (windowed mode), nơi phương diện thị giác của việc chơi game—trái ngược với sự khuếch tán liên tục trong không gian của âm thanh—trở thành một trải nghiệm bị đóng khung rõ rệt thông qua hình ảnh của một màn hình nằm trong một màn hình khác. Tình huống đặc thù này gợi nhớ đến những suy tư lý thuyết của Michel Chion về các mối quan hệ không gian giữa hình ảnh và âm thanh trong điện ảnh, theo đó âm thanh có bản chất lan toả rộng hơn so với hình ảnh động. Trong bài viết này, tôi đặt câu hỏi liệu điều tương tự có đúng với các tình huống nghe nhìn trong video game hay không. Ghi nhớ rằng game kỹ thuật số là phần mềm và do đó dễ phát sinh đủ loại mối quan hệ ngoài ý muốn giữa hình ảnh và âm thanh, tôi sẽ đặc biệt chú ý đến những cấu hình trục trặc như vậy. Tuy nhiên, thay vì nhìn nhận chúng dưới góc độ tiêu cực, tôi lập luận rằng cần dành sự quan tâm nhiều hơn cho các lỗi âm thanh trong những phân tích về tri giác đối với game.

Từ khoá Tính nghe nhìn, quan hệ không gian, phân tích, lỗi âm thanh

### Dẫn nhập

Bất cứ khi nào một người dùng PC khởi động một video game hiện đại và truy cập mục đồ hoạ trong trình đơn cài đặt, họ sẽ được lựa chọn giữa ba chế độ hiển thị, thường gọi là chế độ toàn màn hình (fullscreen), chế độ cửa sổ (windowed) và chế độ cửa sổ không viền (windowed borderless). Điểm đặc thù nằm ở chế độ cửa sổ, nơi phương diện thị giác của việc chơi game hiện rõ ra như một trải nghiệm bị đóng khung khi người chơi nhìn thấy một màn hình (được giới hạn bởi khung cửa sổ của ứng dụng đang chạy) nằm bên trong một màn hình khác (được xác định bởi viền hiển thị của màn hình máy tính, TV, v.v.). Ngay cả hai chế độ hiển thị còn lại cũng chỉ tạo ra ảo giác rằng đã bớt đi một lớp đóng khung, bởi chúng khiến các thanh viền bao quanh nội dung cửa sổ không còn phân biệt được với phần còn lại của ứng dụng phần mềm.

Nhưng tại sao tôi lại mở đầu một bài viết có từ “âm thanh” ngay trong nhan đề bằng cách đề cập đến một quy trình kỹ thuật thuần tuý mang tính thị giác và cũng khá nhàm chán? Sau khi chứng kiến cảnh phóng to và thu nhỏ các cửa sổ game đến hàng trăm lần đúng nghĩa đen, đến một lúc nọ tôi chợt nhớ tới những gì Michel Chion đã viết về các mối quan hệ không gian giữa hình ảnh và âm thanh trong loại hình truyền thông ‘láng giềng’ là điện ảnh. Giả định rằng nhận định sau đây cũng có ý nghĩa nhất định đối với video game, tôi xin trích dẫn đoạn văn liên quan từ cuốn sách nền tảng Audio-vision: Sound on Screen của Chion:

> Nếu chúng ta có thể nói về một cảnh nghe nhìn, thì đó là bởi không gian của cảnh quay có ranh giới, nó được cấu trúc bởi các cạnh của khung hình thị giác. Âm thanh điện ảnh là thứ được chứa đựng hoặc không được chứa đựng trong một hình ảnh; không có nơi chốn riêng cho các âm thanh, không có cảnh thính giác nào tồn tại sẵn từ trước trong bản thu âm […] (nhấn mạnh theo nguyên tác, Chion 1994, 68).

Tiếp nối mạch tư duy này, có thể lập luận rằng không giống như nội dung hữu hình của một bộ phim, mọi hiện tượng âm thanh của nó ở một mức độ nào đó đều ‘không biên giới’, bởi chúng phải được phóng chiếu—qua hệ thống loa—vào một không gian ba chiều thay vì được chiếu lên một bề mặt vốn chỉ chiếm một phần nhỏ trong không gian ấy. Tuy vậy, chính bề mặt này—hay nói chính xác hơn, tất cả những gì đang diễn ra trong phạm vi giới hạn của màn ảnh—lại là thứ cho phép những yếu tố nhất định tách ra từ tổng thể khuếch tán trong không gian của âm thanh điện ảnh để có được căn tính không gian cụ thể của mình. Một lần nữa, theo lời của Chion:

> Các âm thanh làm gì khi được đặt cùng với hình ảnh điện ảnh? Chúng tự bố trí mình trong mối tương quan với khung hình và nội dung của nó. Một số được tiếp nhận như những âm thanh đồng bộ và trong khung hình, số khác lại lang thang trên bề mặt và dọc theo các đường biên như âm thanh ngoài khung hình. Và vẫn có những âm thanh khác tự định vị rõ ràng bên ngoài thế giới truyện, trong một hố nhạc tưởng tượng (âm nhạc ngoài thế giới truyện), hoặc trên một kiểu ban công nào đó, nơi cư ngụ của lời thuyết minh. Nói ngắn gọn, chúng ta phân loại âm thanh dựa trên mối quan hệ với những gì chúng ta thấy trong hình ảnh, và sự phân loại này liên tục chịu sự điều chỉnh, tuỳ thuộc vào những thay đổi trong những gì ta nhìn thấy (Chion 1994, 68).

Do đó, rõ ràng chúng ta có thể vạch ra một sự phân biệt cơ bản giữa một bên là những âm thanh gắn chặt vào nhân vật, đồ vật và hành động nhờ sự ghép cặp nghe nhìn chính xác trong quá trình dựng phim, và bên kia là một nhóm âm thanh khác có khả năng mở rộng không gian điện ảnh ra vượt ngoài phần hữu hình. Ở đây, ta có thể nghĩ đến những dấu hiệu âm thanh như tiếng chim hót, tiếng gió hú, hay lớp tạp âm nền tinh tế được lồng vào những địa điểm nhất định—tất cả đều góp phần định hình cảm giác không gian của một cảnh phim. Ngoài ra còn có những âm thanh không có nguồn phát hữu hình, chẳng hạn như những giọng nói vô hình hay những tiếng va đập đột ngột bên ngoài không gian cảnh quay, có thể kích hoạt một quá trình tìm kiếm thính giác chủ động từ phía người tiếp nhận để truy tìm nguyên nhân của chúng. Đúng như dự đoán, tình huống vừa phác thảo trên thực tế phức tạp hơn nhiều, đặc biệt là khi nghệ thuật hoà âm (mixing) nhập cuộc. Bằng cách xếp lớp và xử lý cẩn thận các chất liệu âm thanh, phóng đại đặc tính của yếu tố này và tiết chế đặc trưng của yếu tố khác, người ta có thể liên tục dịch chuyển các đường biên của không gian thính giác cảm nhận được trong tương quan với nội dung thị giác của bộ phim. Những thao tác điều chỉnh tỷ lệ như vậy thực tế có thể tác động lên mọi loại âm thanh, kể cả những âm thanh có vật đối chiếu rõ ràng trên màn ảnh và thông thường vốn không mấy nổi bật. Để minh hoạ bằng một ví dụ, chúng ta hãy xem xét kỹ hơn trường đoạn rượt đuổi trong Blade Runner (Đạo diễn: Ridley Scott, US/GB/HK 1982) mà Chion chỉ nhắc thoáng qua (xem thêm Chion 1994, 191). Cảnh phim mở đầu bằng một bố cục âm học rộng lớn với sự chiếm lĩnh của hàng loạt âm thanh môi trường nhằm khắc hoạ sự ồn ã, náo nhiệt của thành phố xung quanh khi nhân vật chính Rick Deckard chuẩn bị truy lùng và cuối cùng bắn hạ người nhân bản Zhora Salome. Trong sự tương phản có chủ đích với mức độ căng thẳng leo thang của cuộc truy đuổi tiếp đó, phông nền âm thanh bao la này dần nhường chỗ cho sự kết hợp giữa âm nhạc êm dịu và nhiều sự kiện âm thanh được nhấn mạnh. Âm thanh nội tại được ngoại hiện hoá là tiếng nhịp tim cho thấy cuộc giằng co với cái chết của nhân vật nữ, nhưng đồng thời cũng có thể được diễn giải như nền tảng tiết tấu cho phần nhạc đệm. Những phát súng cũng như tiếng kính vỡ được ban cho một không gian riêng nhờ kỹ thuật lọc âm và tạo vang. Ấn tượng thính giác này chắc chắn càng được củng cố bởi việc sử dụng đồng thời hình ảnh quay chậm (slow-motion).

### Tính không gian nghe nhìn trong video game

Xuất phát từ tình huống điện ảnh vừa mô tả, tôi muốn đặt câu hỏi liệu có thể tìm thấy những cách dàn dựng tính không gian nghe nhìn tương tự, hay hoàn toàn khác biệt, trong một loại hình truyền thông phụ thuộc hoàn toàn vào các tiến trình điện toán để kiến tạo thế giới ảo hay không. Khi làm điều đó, tôi phải thận trọng để không đánh đồng phim ảnh và game một cách vô điều kiện. Xét cho cùng, biểu hiện cụ thể của một game kỹ thuật số phân tách thành vô số biến thể mang tính cá nhân hoá. Khác với việc xem một bộ phim nơi hình ảnh và âm thanh đã được cố định dọc theo một trục thời gian xác định rõ ràng, chân trời nghe nhìn của một video game thường là kết quả của sự tương tác giữa một miền khả năng cho sẵn và một chuỗi quyết định do từng cá nhân đưa ra. Tuy nhiên, chính bản chất phần mềm của game kỹ thuật số lại khiến chúng dễ bị tổn thương trước đủ loại mối quan hệ ngoài ý muốn giữa hình ảnh và âm thanh. Vậy sự lệch pha giữa các yếu tố nói trên ảnh hưởng như thế nào đến tri giác về các ranh giới không gian của một game?

Với những cân nhắc này trong đầu, tôi đã phân tích một số video ghi lại quá trình chơi của chính mình trong khoảng thời gian từ tháng 12 năm 2016 đến tháng 11 năm 2019.^1^ Điều nhanh chóng lộ rõ là bất chấp những khác biệt giữa sản xuất phim và phát triển video game, cũng như bất kể những dị biệt về mặt truyền thông liên quan đến quyền chủ động (agency) của công chúng, cả sự giãn nở lẫn sự co rút mang dáng dấp điện ảnh của không gian cảm nhận được đều có thể quan sát thấy trong sự tương tác giữa hình ảnh và âm thanh của game. Chẳng hạn, ta bắt gặp topos nhịp tim trong Blade Runner và vô số bộ phim khác được hiện thực hoá theo cách tương tự trong màn chơi mở đầu của Destiny 2 (Bungie 2017). Khi thanh máu gần như cạn kiệt, người chơi buộc phải tuân theo nhịp độ chậm lại của game sau khi bị thương nặng trong giao chiến. Do phần nhạc nền được phối khí dày dặn đã ngừng lại ngay trước đó, những tiếng đập âm trầm cực thấp và đều đặn còn sót lại có thể được cảm nhận như một kiểu hành khúc tang lễ được giản lược về mặt sáng tác. Tuy vậy, có thể khẳng định một cách chắc chắn rằng những nhịp đập gần ngưỡng hạ âm ấy trước hết gắn liền với tình trạng thể chất của nhân vật đại diện (avatar)—một ấn tượng càng được củng cố bởi những cú co giật tương ứng của không gian hình ảnh, dường như biểu thị sự co thắt của cơ tim. Game giải đố–đi cảnh (puzzle-platformer) Inside (Playdead 2016) lại đặt chúng ta trước một tình huống hơi khác, nơi nhịp tim đầy lo âu của avatar—một cậu bé đi lạc trong thế giới kỳ lạ và thù địch—chuyển hoá từ một âm thanh nội tại lớn bất thường thành một bè nhạc. Từ khoảnh khắc này trở đi, người chơi phải lắng nghe chăm chú và phản ứng trong khuôn khổ một trò chơi nhịp điệu nhỏ, đồng thời lồng ghép cả một chuỗi tiếng bước chân vào kết cấu âm nhạc. Dù sự phóng đại âm học của tiếng tim đập tuân theo một khuôn mẫu điện ảnh định sẵn, lời mời gọi người chơi kết nối thủ công với âm thanh lại nằm ngoài khả năng của điện ảnh.

Người ta cũng có thể bắt gặp những cấu hình không thể quy hẳn về thế giới điện ảnh hay địa hạt của game, mà đúng hơn là bám theo truyền thống nghệ thuật phát thanh, xét ở chỗ thời gian và không gian gần như hoàn toàn được gợi lên bằng âm thanh. Điều đó xảy ra ở phần mở đầu của bản sử thi thời Đồ Đá Far Cry Primal (Ubisoft Montreal 2016), game đưa người chơi trở về thời kỳ Đồ Đá Giữa tại Trung Âu. Hành trình du hành thời gian ảo bắt đầu bằng thính giác. Trong khi các con số năm tháng cuộn trôi trên màn hình ngoài ra đen kịt, vô số cảnh quan âm thanh chồng lớp lên nhau hiện ra trước đôi tai người chơi. Chúng bao gồm những mảnh ngôn ngữ được lắp ghép từ khắp nơi trên thế giới, các hiện vật âm thanh của giao tiếp nhân loại, giao thông vận tải và chiến tranh, cũng như những mẩu âm nhạc vụn vặt. Tiếng chuông điện thoại di động nhường chỗ cho hàng loạt thông điệp vô tuyến và tín hiệu Morse. Tiếng chuông nhà thờ gọi người đi lễ ngân vang; theo sau đó là tiếng trống nghi lễ. Tiếng ồn của tàu điện ngầm tiến vào nhà ga nối tiếp bằng tiếng phì phò của đầu máy hơi nước, tiếng lộc cộc của những cỗ xe gỗ, và tiếng vó ngựa phi nước đại. Những loạt đạn súng máy hoá thành tiếng gươm giáo chạm nhau, rồi biến dạng thành tiếng mũi tên vun vút và tiếng dây ná rít gió. Trong bước chuyển sang thế kỷ mười bốn, một khúc hợp xướng bình ca Gregorian vụt hiện, rồi bị thay thế bởi âm sắc giọng mũi của một cây kèn ô-boa cổ đại, và sau đó là một bài tụng ca cổ sơ. Tất cả những mảnh âm thanh bé nhỏ ấy đánh dấu các giai đoạn văn minh. Càng tiến gần đến mốc thời gian đích, các sự kiện âm học càng trở nên mù mờ. Những tiếng vù vù khó định dạng và những đợt bùng nổ âm trầm trừu tượng dần chiếm ưu thế cho đến khi màn đếm ngược thực sự kết thúc bằng một tiếng nổ trầm đục vào thiên niên kỷ thứ mười trước Công nguyên. Khá thú vị là những âm thanh mờ tối cuối cùng này—vốn đại diện cho một nền văn hoá thính giác nguyên thuỷ chưa được biết đến—chỉ dần được thổi hồn sự sống trong suốt quá trình chơi game, khi sự phát triển nối tiếp của ngôi làng thời Đồ Đá mà người chơi chịu trách nhiệm được phản ánh qua hoạt động âm nhạc ngày càng gia tăng của cư dân trong làng.

Ở quy mô nhỏ hơn nhiều so với ví dụ trước, cả dòng chảy thời gian lẫn hành trình băng qua không gian đôi khi được làm cho nghe thấy được ngay trên các màn hình tải (loading screen), như trường hợp hệ thống di chuyển nhanh trong Tom Clancy’s The Division (Massive Entertainment 2016). Dù các đoạn nhạc và hiệu ứng âm thanh trong những tình huống như vậy chủ yếu phục vụ mục đích che lấp những quãng gián đoạn trong dòng chảy của game (xem thêm Summers 2016, 20), các nhà phát triển ở đây đã thành công trong việc chuyển hoá cảnh quan mùa đông của game thành những tiếng động di chuyển nhằm gợi lên một bước đi xuyên qua địa hình phủ đầy tuyết giữa những cơn gió băng giá, ngay cả khi game thực chất đang tạm dừng.

### Băng qua các không gian (và vật lộn với thời gian)

Cho đến điểm này, chúng ta đã thấy rằng các nhà sáng tạo video game, rất giống với các nhà làm phim, đều rất thành thạo trong việc vận dụng những tổ hợp hình ảnh và âm thanh khác nhau nhằm khiến ta quên đi rằng các không gian và nơi chốn nội tại của một game thực chất ở bên ngoài bị giới hạn trong một mặt phẳng hình học kèm theo vài bộ chuyển đổi điện–âm, dù là loa hay tai nghe. Hoàn toàn có thể tác động vào tỷ lệ cảm nhận được của các không gian đang hiển thị thông qua những thủ thuật nghe nhìn, và qua đó gợi lên một phổ cảm giác rộng lớn từ nỗi khiếp sợ tột độ đến sự tự do mênh mông, thậm chí có lẽ làm lung lay hoàn toàn nhận thức luận không gian của chúng ta. Việc bản thân chúng ta có thể tự điều hướng trong các thế giới được biểu đạt của game, cùng việc nhịp độ cũng như phạm vi của chuyển động này có thể biến thiên theo từng khoảnh khắc, có thể bổ sung thêm một tầng nghĩa nữa.^2^

Điều nảy ra ngay trong tâm trí ở ngữ cảnh này là tình huống chơi game kinh điển: chạy đua với thời gian. Một phương tiện đơn giản để phản ánh bằng âm nhạc những khoảnh khắc mối đe doạ gia tăng, đặc biệt là khi chơi dưới áp lực thời gian, là tăng tốc độ (tempo) bản nhạc hoặc để game engine chuyển cắt sang một bản nhạc thứ hai được sáng tác dồn dập hơn. Trong Far Cry 5 (Ubisoft Montreal, Toronto 2018), các nhà thiết kế âm thanh đã đi theo một hướng khác bằng cách tạo ra một phiên bản bị kéo giãn thời gian đến mức cực đoan của ca khúc doo-wop mùi mẫn Only You (1955) do nhóm The Platters trình bày. Về mặt cốt truyện, avatar—sau khi bị tiêm chất gây ảo giác—đang bị giam hãm trong thời gian. Tương ứng với điều đó, người chơi bị kết án phải lặp đi lặp lại màn chơi hết lần này đến lần khác cho đến khi cuối cùng đủ kỹ năng để tiếp cận phần còn lại của game. Do vậy, bản nhạc bị kéo dài lê thê của The Platters nắm bắt một cách hoàn hảo cả phương diện tự sự lẫn sự giam cầm tạm thời của người chơi.

Trong những trường hợp khác, một số tổ hợp âm thanh nhất định có tác dụng thiết lập ít nhất một mối kết nối thính giác tới những khu vực trong thế giới game vốn hoàn toàn không thể tiếp cận hoặc chưa thể bước vào. Trong chương đầu tiên của Uncharted: The Lost Legacy (Naughty Dog 2017), người chơi bước lên các mái nhà của một thành phố Ấn Độ không rõ tên, nơi chiến tranh đang hoành hành. Mặc dù các khu vực giao tranh ác liệt của thành phố vẫn nằm ngoài tầm tiếp cận của người chơi, góc máy tại thời điểm này mời gọi ta chú tâm một lúc vào những diễn biến ở phía xa. Thứ thu hút sự chú ý nhiều nhất và mở rộng đáng kể giới hạn của không gian có thể trải nghiệm chính là những tiếng nổ vọng lại từ đằng xa, tiếng còi hú réo rắt cùng nhiều tiếng động chiến sự khác. Đồng thời, sự tích tụ của những âm thanh tương đối mờ nhạt này đánh dấu khúc dạo đầu cho cuộc rượt đuổi chói tai trên các mái nhà diễn ra ngay sau đó, khi nhân vật người chơi Chloe Frazer bất ngờ bị xả súng từ mọi phía.

### Một phép so sánh hóc búa

Như đã đề cập trước đó, tôi hoàn toàn nhận thức được thực tế đầy vấn đề rằng cốt lõi của những quan sát của tôi về tính nghe nhìn của video game lại đặt trên nền tảng một cuốn sách bàn về âm thanh trong điện ảnh. Tuy nhiên, bất kỳ sự so sánh nào giữa phim tự sự và game kỹ thuật số sẽ chỉ thoả đáng nếu một game—hoặc ít nhất là một số phần của nó—tự trình hiện theo tinh thần của điện ảnh. Và ngay cả khi ấy, những game như vậy vẫn có thể khác biệt đáng kể so với phim ảnh ở cấu trúc âm học nội tại của chúng. Khi lắng nghe kỹ Assassin’s Creed Syndicate (Ubisoft Quebec 2015), tôi nhận thấy một mức độ chi tiết cao khác thường trong thiết kế âm thanh. Trái ngược với thông lệ điện ảnh vốn chỉ dựa vào một vài âm thanh điển hình hoá để khắc hoạ đặc trưng của không gian và địa điểm (Chion 1994, 74–75), các môi trường âm học trong game này dày đặc đến cực độ. Trong nỗ lực mang lại tính chân thực cho London thời Victoria ở đỉnh cao của Cách mạng Công nghiệp, gần như mọi người qua đường, mọi cỗ xe ngựa, từng tiếng vó ngựa, thực chất là mọi chủ thể và vật thể có khả năng phát ra âm thanh đều được gán những sự kiện âm học riêng biệt. Tuỳ thuộc vào địa điểm, người chơi sẽ đối diện với những tình huống mà đồng thời người rao hàng ngoài chợ mời chào hàng hoá, chim chóc líu lo, một đầu máy hơi nước rời nhà ga, còi tàu thuỷ rền vang từ sông Thames gần đó, khách bộ hành trò chuyện rôm rả, ngựa phi nước đại trên mặt đường nhựa, và các động cơ hơi nước khởi động ầm ĩ. Trong lúc ấy, nhân vật người chơi lại đang tham gia một cuộc đối thoại với người giao nhiệm vụ (quest) tiếp theo. Khả năng nghe rõ tương đối tốt của những khối tụ âm thanh như vậy có được là nhờ cường độ và vị trí của mọi tài nguyên âm thanh (audio assets) đều do game engine quản lý theo góc xoay ngang (panning) của camera ảo và vị trí của avatar (điều này có thể gây ra một số trục trặc trong vài trường hợp cá biệt, như tôi sẽ giải thích ở phần sau của bài viết liên quan đến Red Dead Redemption 2).

Hơn nữa, khi nhắc đến phim ảnh và game trong cùng một hơi thở, chúng ta cần nhớ rằng trò chơi điện tử thiên về tự sự không phải là quy chuẩn duy nhất. Các game chiến thuật theo lượt hay game giải trí nhẹ (casual game) như Fated Kingdom (GameLiberty 2019) và The Elder Scrolls: Legends (Dire Wolf Digital 2017) đánh dấu sự tiếp nối của trò chơi bàn cờ và bài lá bằng những phương tiện khác. Nếu chúng vẫn chứa các phân đoạn tự sự, những phân đoạn này thường được truyền tải theo phong cách truyện tranh thay vì sử dụng kỹ thuật quay phim ảo. Nhiều tác phẩm kinh điển của trò chơi điện tử, chẳng hạn như Pong (Atari 1972) và Tetris (Alexey Leonidovich Pajitnov 1984), hoàn toàn không cần kể bất kỳ câu chuyện nào. Pokémon Go (Niantic 2016) và các game tương tự sử dụng GPS để tái tạo mô hình trò chơi săn tìm kho báu, còn cách dàn dựng của các game mô phỏng thể thao ngày nay lại dựa trên kịch pháp của các chương trình truyền hình trực tiếp. Trong cách trình bày của những game phi tự sự, ta chỉ có thể phát hiện một vài dấu vết của thực hành mang ảnh hưởng điện ảnh, đặc biệt là trong lĩnh vực thiết kế âm thanh. Chẳng hạn, khi một lá bài ảo được đánh ra trong game thẻ bài sưu tầm kỹ thuật số Hearthstone (Blizzard Entertainment 2014), nhân vật được vẽ trên đó lập tức khẳng định sự hiện diện ồn ã bằng một tiếng hô xung trận. Vào những lúc khác, một đám đông khán giả vô hình bỗng vỡ oà trong tiếng reo hò, qua đó mở rộng ranh giới của bàn chơi hữu hình.

Hành trình tìm kiếm những khung lý thuyết mới hơn, nhấn mạnh tính đặc thù của âm thanh game trong thế đối sánh với các truyền thống âm thanh do điện ảnh khai sinh, tất yếu dẫn ta đến chương sách sâu sắc Emphatic and Ecological Sounds in Gameworld Interfaces của Kristine Jørgensen trong tuyển tập The Routledge Companion to Screen Music and Sound (2017). Theo đuổi quan điểm rằng thế giới game nên được nhìn nhận như những hệ sinh thái sống động (Jørgensen 2017, 72, 75), nơi âm thanh—giống như trong thế giới thực—báo hiệu những biến đổi động trong môi trường, Jørgensen đề xuất một mô hình tương tác–giao tiếp bằng âm thanh. Nói ngắn gọn, bà phân biệt giữa âm thanh sinh thái (ecological sounds), thứ mà người chơi cảm nhận ít nhiều chân thực như được “tạo ra bởi một nguồn cụ thể bên trong môi trường thế giới game” (sđd., 79), và âm thanh nhấn mạnh (emphatic sounds). Loại sau có mục đích chính là thông báo cho người chơi về những vấn đề liên quan đến cơ chế gameplay, chẳng hạn sự chuyển đổi của âm nhạc báo hiệu kẻ địch đang tiến đến hay các tín hiệu phản hồi khác nhau khi nhấp duyệt qua kho đồ.^3^ Jørgensen tiếp tục đánh giá xem cả âm thanh sinh thái lẫn âm thanh nhấn mạnh đều “được thúc đẩy bởi tính mạch lạc hư cấu hay tính mạch lạc trò chơi” (sđd.), qua đó bà hướng đến việc thay thế sự phân biệt phổ biến giữa các sự kiện thuộc thế giới truyện và ngoài thế giới truyện. Mặc dù các phạm trù phân tích của bà đặc biệt phù hợp để mô tả khía cạnh chức năng của từng âm thanh đơn lẻ và cách người dùng phản ứng với chúng, những phẩm chất vật chất của âm thanh lại phần lớn bị bỏ qua.

Trong một bài viết về cách khắc hoạ chốn hoang dã trong trò chơi điện tử, Marc Bonner đã trích lời giám đốc nghệ thuật Jan-Bart van Beek: “Thế giới game luôn là những phiên bản kiểu Disney của thế giới thực. Mọi thứ đều nhỏ hơn. Nếu một ngọn núi cao 3000 m, chúng tôi làm nó cao 300 m” (Bonner 2018, 17). Và ta cần nói thêm rằng âm thanh thường được dùng để làm cho mọi thứ trông có vẻ to lớn trở lại. Chẳng hạn, kích thước tựa như con rối của các nhân vật trong loạt game Dragon Age (BioWare 2009–2014) hầu như không đủ hiệu quả để mang lại cho người chơi cảm giác uy lực trong chiến đấu. Thay vào đó, cảm giác này đạt được nhờ tính chất bùng nổ, vang dội quá mức của những nhát kiếm và sự dâng trào âm học của các phép thuật khi được thi triển, kết hợp với sự khuếch đại ầm vang ở dải tần thấp. Cùng với âm sắc cụ thể của những yếu tố vừa mô tả, các phạm trù mỹ học bắt đầu phát huy vai trò, vượt xa những khía cạnh thuần tuý chức năng của âm thanh.

### Tính hữu ích của lỗi (bug)

Vì Jørgensen hiểu game trước hết như những hệ sinh thái sống động, khung lý thuyết của bà phù hợp nhất với các thế giới game thực sự mô phỏng môi trường sống và cảnh quan tự nhiên. Hơn nữa, việc quan niệm game như hệ sinh thái kéo theo ý niệm về một môi trường nơi mọi thứ luôn có mối liên hệ đầy ý nghĩa với nhau. Do đó, không có gì ngạc nhiên khi mô hình chức năng của Jørgensen tập trung vào các mối quan hệ trực diện giữa âm thanh, hình ảnh và hành động của người chơi. Điều này thực chất để lại rất nhiều dư địa để bàn về mọi sự mơ hồ nảy sinh từ nét dễ mắc lỗi và sự bất toàn đầy duyên dáng của phương tiện này. Tôi muốn lập luận rằng lỗi (bug) và glitch (lỗi hiển thị) là một phần không thể tách rời của trải nghiệm chơi game. Ta có thể thường xuyên bắt gặp điều này trên YouTube khi các nhà sáng tạo nội dung vô cùng thích thú tổng hợp những pha đổ vỡ của vật lý và hình học trong game. Không rõ vì lý do gì, lỗi âm thanh lại hiếm khi trở thành đối tượng ở đây, dù xét về mặt phân tích chúng có thể rất đáng lưu tâm, bởi những khiếm khuyết của các sản phẩm truyền thông cũng cho phép rút ra kết luận về bản chất của chính chúng.^4^

Khá phổ biến là những tình huống trong đó các tín hiệu âm thanh bị lỗi hoặc mức âm lượng bất hợp lý làm lung lay cảm nhận không gian vốn được dự định ban đầu. Trong Far Cry New Dawn (Ubisoft Montreal 2019), chẳng hạn, tôi đã có dịp chứng kiến sự xuất hiện ngoài ý muốn của một không gian siêu thực trong quá trình chuyển tiếp từ bên ngoài vào bên trong. Điều này xảy ra khi tôi—hay avatar của tôi—đi từ ngoài trời vào một đường hầm cao tốc bị sập có một chiếc xe buýt cháy rụi nằm bên trong. Ngay khi tôi bước xuyên qua xác chiếc xe buýt, tiếng chim hót ríu rít và tiếng côn trùng vo ve lập tức thay thế cho tạp âm nền lan toả của đường hầm. Cảnh quan âm thanh ấy, như thể xuất hiện bên trong chiếc xe buýt theo một cách đầy ma thuật, giống hệt những âm thanh tự nhiên tôi vừa nghe ngay trước cửa hầm. Giờ đây, nó bất ngờ lặp lại trong một không gian bất khả thi. Một ví dụ gây bối rối tương tự có thể tìm thấy trong Shadow of the Tomb Raider (Eidos Montreal 2018). Trong một số trường hợp nhất định, Lara Croft và một trong những người đối thoại với cô bị tách biệt nhau về mặt âm học, dù cả hai đang đứng nói chuyện tại cùng một chỗ. Nhiều khả năng nguyên nhân là do một thuật toán tạo độ vang (reverb) được triển khai sai cách, khiến các đặc tính âm học của hang động nơi cuộc trò chuyện diễn ra chỉ tác động lên một trong hai giọng nói.

Một trường hợp tiêu biểu khác có thể tìm thấy trên mạng (Morgue & Mufasa 2018) cho thấy những cấu hình âm thanh hoàn toàn không thể lý giải được có thể làm gián đoạn mạch chơi của một game như thế nào. Yếu tố gây nhiễu lần này là một cuộc đấu súng ngoài khung hình trong một phiên chơi nhiều người của Fallout 76 (Bethesda Game Studios 2018), vốn dĩ phải được nghe từ xa. Thay vào đó, nó giáng xuống một trong những người chơi xuất hiện trong đoạn video trực tuyến với cường độ chói tai và khiến anh ta mất phương hướng. Sau khi biết được từ người đồng đội co-op rằng chỉ một mình anh nghe thấy những tiếng ồn đánh lạc hướng đó, anh ta dành vài phút tiếp theo lùng sục khắp môi trường xung quanh để tìm nguồn phát âm thanh nhưng chẳng bao giờ thấy. Ngay cả khi chỉ là kết quả của một trục trặc kỹ thuật, tính bất khả thoát của tình huống âm thanh ẩn nguồn (acousmatic) này minh hoạ rất rõ tiềm năng thực sự trở nên ‘không biên giới’ của âm thanh game. Điều này càng tỏ ra đúng đắn khi cuối cùng người chơi ngước nhìn lên bầu trời và đùa rằng nguồn gốc của những tiếng ồn kia nằm ở trên đó.

Từ những lỗi (bug) hiển nhiên như vừa mô tả, chúng ta có thể phân biệt với những sự bất nhất về mặt nghe nhìn hiện diện trong game đơn giản vì một số tính năng nhất định đã không được triển khai.^5^ Tôi sẽ làm rõ sự khác biệt này thông qua hai màn trình diễn âm nhạc trong Horizon Zero Dawn (Guerrilla Games 2017). Màn đầu tiên diễn ra trong một quán rượu ở Meridian, nơi một ban nhạc thường trực biểu diễn góp vui cho thực khách.^6^ Đôi khi, màn trình diễn có thể vướng phải một lỗi rõ rệt khi đoạn mã lệnh yêu cầu các nhạc công chơi nhạc cụ không được thực thi đúng cách. Vì thế, các hoạt ảnh tương ứng bị triệt tiêu ngay từ đầu, mặc dù tiếng nhạc vẫn tiếp tục vang lên (» Hình 1). Tại cùng thành phố đó, người chơi có thể bước vào một quảng trường nhà thờ, nơi các Carja Sun-Priests tụ họp để ngâm tụng một bài thánh ca. Tuy nhiên, màn biểu diễn thanh nhạc này trông có vẻ dang dở vì các tu sĩ hát mà miệng vẫn ngậm chặt. Do khả năng họ truyền giọng nói bằng thần giao cách cảm vào tâm trí avatar Aloy là cực kỳ thấp, và cũng bởi cảnh này luôn diễn ra y hệt nhau, ta có thể yên tâm giả định rằng quy trình sản xuất đơn giản đã không dự trù việc gán hoạt ảnh khuôn mặt cho các nhân vật không do người chơi điều khiển (NPC) khi họ hát.

Những ví dụ như vậy là dấu hiệu rõ ràng cho thấy các giới hạn hiện tại trong việc tạo dựng những tương ứng nghe nhìn giàu sức thuyết phục về mặt thẩm mỹ trong game. Đôi khi, chính kiến trúc của các công cụ phát triển mới là thứ dẫn đến những ấn tượng giác quan gây khó chịu. Khi cùng avatar Arthur Morgan ghé thăm Saint Denis Vaudeville Theatre trong Red Dead Redemption 2 (Rockstar Studios 2018) để thưởng thức một tiết mục múa can-can, tôi nhận thấy một hành vi kỳ lạ của game engine khi cố gắng điều chỉnh âm học theo các góc độ lắng nghe đang thay đổi. Khi đẩy cần điều khiển (thumbstick) của tay cầm sang trái hoặc sang phải, một bộ lọc âm thanh được áp vào bản nhạc khiến các thành phần tần số cao dần biến mất theo mức độ xoay camera ngày càng lớn, chỉ còn lại một thứ âm thanh khá đục và tối. Kiểu ánh xạ dữ liệu này khiến tôi tự hỏi các lập trình viên thực sự định mô phỏng điểm nghe của ai. Chắc chắn đó không thể là điểm nghe của Morgan hay người bạn đồng hành, bởi cả hai nhân vật gần như ngồi bất động trên ghế, vậy tại sao

*Hình 1. Thiếu hoạt ảnh biểu diễn trong Horizon Zero Dawn.*

![](img/cap-39.jpg)

đặc tính âm học xung quanh họ lại thay đổi đột ngột đến thế? Và chắc chắn đó cũng không phải là của tôi, bởi tôi vẫn đang nhìn thẳng vào màn hình. Thực tế, cảm giác như thể thực thể vô hình mà chúng ta gọi là camera ảo đang mang đôi tai của tôi trên nó, nhưng theo một cách vặn vẹo về mặt vật lý. Trước hết, việc xoay một cơ thể người thật chẳng bao giờ làm biến đổi kết cấu của bản nhạc đang vang lên nhiều đến vậy. Thứ hai, những thay đổi đó chỉ xảy ra khi camera xoay quanh trục y, trong khi việc nghiêng chiếc đầu nhân tạo lên xuống lại hoàn toàn không có chút tác động nào lên dải tần số. Xét từ góc độ kỹ thuật, ở đây chúng ta đang đối diện với việc áp dụng âm thanh định vị (positional audio) trên diện rộng—thứ vốn thường giúp phân biệt giữa các sự kiện âm thanh khi điều khiển avatar, nhưng trong bối cảnh cụ thể này lại tạo ra một không gian lắng nghe phần nào bất khả thi.

Điều này đưa tôi quay lại điểm khởi đầu của cuộc khảo sát: nếu những sự lệch pha đáng kể như vậy giữa cái nhìn thấy và cái nghe thấy xuất hiện trong cấu trúc của một bộ phim có tiếng, chúng là những biện pháp tu từ có chủ đích vốn đã phát triển suốt nhiều thập kỷ bên trong một ngôn ngữ nghe nhìn. Bất kể nguồn âm được sử dụng có tương ứng với các sự kiện âm thanh của thế giới được kể hay thứ ta nghe thấy chỉ đơn thuần giả làm điều gì đó không có thực, về nguyên tắc người xem vẫn sẵn sàng chấp nhận hình hài âm thanh cuối cùng của phim như kết quả của những quyết định nghệ thuật có tính toán. Ngược lại, game kỹ thuật số—dù phần lớn chia sẻ chung các điều kiện trình chiếu với những sản phẩm nghe nhìn điện ảnh—lại là những hình thức linh hoạt về thời gian và không gian, sau cùng phải được hiện thực hoá dưới dạng phần mềm.^7^ Chính vì vậy, chúng luôn đứng trước nguy cơ bị cảm nhận là bất toàn hoặc phần nào dang dở mỗi khi khung kỹ thuật làm nền tảng cho chúng bắt đầu trục trặc. Thế nhưng, khả năng đùa nghịch với chính những sự bất toàn ấy biết đâu lại là một trong những yếu tố khiến việc chơi trò chơi điện tử trở nên cuốn hút đến vậy.

**Chú thích**

1. Tình huống chơi game thực tế ảo (VR) với kính đeo đầu (head-mounted display) cố ý không được đề cập trong bài viết này. Trong bối cảnh đang xét, chủ đề đó xứng đáng có một cuộc khảo sát riêng, bởi những quan niệm truyền thống về trình chiếu—hay đúng hơn là về một không gian thị giác khép kín—đang bắt đầu rạn vỡ trước hình thức chiếu bao quanh toàn vòng.

2. Về sự dàn dựng độ rộng lớn của các game thế giới mở và thời-không (chronotope) của chúng, tức hệ tư tưởng nằm giữa sự tự do đi lại do người chơi khởi xướng và trải nghiệm được dẫn dắt theo các chuỗi nhiệm vụ (quest) do nhà phát triển thiết kế, xem chương của Bonner trong tập sách này.

3. Một dạng lai thú vị giữa âm thanh sinh thái và âm thanh nhấn mạnh có thể tìm thấy trong Ghost of Tsushima (Sucker Punch Productions 2020). Game thế giới mở này có một số loài thú nhỏ đóng vai trò dẫn dắt người chơi đến những điểm đáng chú ý cụ thể. Vì rất khó phát hiện những sinh vật bé nhỏ này bằng mắt thường giữa thảm thực vật dày đặc của game, việc nghe thấy tiếng kêu đặc trưng của chúng gần như tự động kích hoạt phản xạ tìm kiếm và cuối cùng đưa người chơi đi đúng hướng.

4. Một vấn đề phương pháp luận khi phân tích các lỗi (bug) là chúng không phải lúc nào cũng có thể tái lập được, hoặc chỉ xuất hiện trong một bản dựng (build) cụ thể của game.

5. Hoặc đơn giản vì một số tín hiệu âm thanh bị xử lý có độ trễ về thời gian. Trong phần mở đầu của Star Wars Jedi: Fallen Order (Respawn Entertainment 2019), nhân vật của người chơi phải chiến đấu mở đường qua một đoàn tàu chở hàng đang chạy. Như có thể dự đoán, tiếng động cơ và tiếng chạy tàu thay đổi rõ rệt ngay khi đoàn tàu lao qua một đường hầm. Tuy nhiên, đặc tính âm học của cảnh quan thoáng đãng bên ngoài lại bị kéo theo vào trong đường hầm trong một khoảnh khắc ngắn, và khi tàu ra khỏi hầm, phải mất một lúc đặc tính âm học trong hầm mới chuyển trở lại bình thường. Vì quá trình này lặp đi lặp lại nhiều lần, sự mô phỏng chưa đạt ở các bước chuyển tiếp âm học trở nên đặc biệt dễ nhận thấy.

6. Về vai trò của các quán rượu, khu chợ và quảng trường trong game nhập vai (RPG), xem chương của Bonello Rutter Giappone và Vella trong tập sách này.

7. Để có một thảo luận đầy đủ hơn về sự khác biệt này và các hệ quả của nó, xem Erbe 2018.

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1: Screenshot by the author (Sony Interactive Entertainment 2017).
:::

*Danh mục game*

::: {.biblio}
Assassin’s Creed Syndicate (Ubisoft Quebec, Ubisoft 2015).
:::

::: {.biblio}
Destiny 2 (Bungie, Activision 2017).
:::

::: {.biblio}
Dragon Age series (BioWare, Electronic Arts 2009–2014).
:::

::: {.biblio}
The Elder Scrolls: Legends (Dire Wolf Digital, Bethesda Softworks 2017).
:::

::: {.biblio}
Fallout 76 (Bethesda Game Studios, Bethesda Softworks 2018).
:::

::: {.biblio}
Far Cry 5 (Ubisoft Montreal, Toronto, Ubisoft 2018).
:::

::: {.biblio}
Far Cry New Dawn (Ubisoft Montreal, Ubisoft 2019).
:::

::: {.biblio}
Far Cry Primal (Ubisoft Montreal, Ubisoft 2016).
:::

::: {.biblio}
Fated Kingdom (GameLiberty, GameLiberty 2019).
:::

::: {.biblio}
Ghost of Tsushima (Sucker Punch Productions, Sony Interactive Entertainment 2020).
:::

::: {.biblio}
Hearthstone (Blizzard Entertainment, Blizzard Entertainment 2014).
:::

::: {.biblio}
Horizon Zero Dawn (Guerrilla Games, Sony Interactive Entertainment 2017).
:::

::: {.biblio}
Inside (Playdead, Playdead 2016).
:::

::: {.biblio}
Pokémon Go (Niantic, Niantic 2016).
:::

::: {.biblio}
Pong (Atari, Atari 1972).
:::

::: {.biblio}
Red Dead Redemption 2 (Rockstar Studios, Rockstar Games 2018).
:::

::: {.biblio}
Shadow of the Tomb Raider (Eidos Montreal, Square Enix 2018).
:::

::: {.biblio}
Star Wars Jedi: Fallen Order (Respawn Entertainment, Electronic Arts 2019).
:::

::: {.biblio}
Tetris (Alexey Leonidovich Pajitnov 1984).
:::

::: {.biblio}
Tom Clancy’s The Division (Massive Entertainment, Ubisoft 2016).
:::

::: {.biblio}
Uncharted: The Lost Legacy (Naughty Dog, Sony Interactive Entertainment 2017).
:::

*Danh mục phim*

::: {.biblio}
Blade Runner (D: Ridley Scott, US/GB/HK 1982).
:::

*Danh mục âm nhạc*

::: {.biblio}
The Platters. Only You (And You Alone). Mercury Records, 1955.
:::

*Tài liệu*

::: {.biblio}
Bonner, Marc. 2018. “Die gekerbte Wildnis: Inszenierungen vermeintlich unberührter Umwelt in digitalen Spielwelten.” Paidia: Zeitschrift für Computerspielforschung. Published February 28. Accessed November 17, 2019. http://www.paidia.de/die-gekerbte-wildnisinszenierungen-vermeintlich-unberuehrterumwelt-in-digitalen-spielwelten/.
:::

::: {.biblio}
Chion, Michel. 1994. Audio-vision: Sound on Screen. Edited and translated by Claudia Gorbman. New York: Columbia University Press.
:::

::: {.biblio}
Erbe, Marcus. 2018. “Flüchtigkeit und Kontingenz: Die audiovisuelle Gestaltung digitaler Spiele in Relation zum Film.” In Filmmusik: Ein alternatives Kompendium, edited by Frank Hentschel and Peter Moormann, 277–301. Wiesbaden: Springer VS.
:::

::: {.biblio}
Jørgensen, Kristine. 2017. “Emphatic and Ecological Sounds in Gameworld Interfaces.” In The Routledge Companion to Screen Music and Sound, edited by Miguel Mera, Ronald Sadoff and Ben Winters, 72–84. London, New York: Routledge.
:::

::: {.biblio}
Morgue & Mufasa. 2018. “RIP Headphone Users FALLOUT 76 Sound Bug.” YouTube video, 3:47. Posted November 4. Accessed November 17, 2019. https://www.youtube. com/watch?v=5g1eyXTYp1Q.
:::

::: {.biblio}
Summers, Tim. 2016. Understanding Video Game Music. Cambridge: Cambridge University Press.
:::

## Tiếp xúc hình ảnh: Các hành động xúc giác trong không gian ảo

*Carolin Höfler*

Tóm tắt Kể từ đầu thế kỷ XXI, xúc giác một lần nữa trải qua một giai đoạn bùng nổ mang tính cương lĩnh. Nhiều hướng tiếp cận trong các lĩnh vực tương tác người–máy, thực tế ảo và thiết kế game đang nâng tầm việc tôn vinh giác quan xúc giác trong lý thuyết nghệ thuật và mỹ học lên thành giác quan đích thực của thực tại. Những nỗ lực công nghệ truyền thông hiện nay được dẫn dắt bởi mục tiêu tăng cường nhận thức thị giác về các thế giới 3D kỹ thuật số thông qua các ấn tượng xúc giác tương ứng và bổ trợ. Việc chạm vào các hình khối và cấu trúc vật chất ngày càng trở nên quan trọng, đặc biệt khi người tiếp nhận đeo kính hiển thị gắn đầu (head-mounted display) không có khả năng tiếp cận bằng thị giác đối với những vật thể đang được nhận diện bằng xúc giác. Nhưng cách nhìn nhận nào về các giác quan và những đặc thù của chúng đang thúc đẩy và định hình những phát triển này? Quan niệm không gian nào nằm bên dưới các môi trường hình ảnh xúc giác? Bài viết này lấy sự nổi bật của các chất liệu xúc giác trong các game VR và các thử nghiệm hiện nay làm điểm khởi đầu để suy ngẫm về những hứa hẹn và nỗi thất vọng của các hệ thống phản hồi cảm giác. Dựa trên các hướng tiếp cận đa giác quan được phát triển tại Bauhaus ở Dessau trong thập niên 1920, bài viết thảo luận về các thiết kế thay thế cho những trường hành động vật lý–ảo.^1^

Từ khoá Thực tế ảo, sự đắm chìm, hình ảnh xúc giác, các phương thức cảm giác, thông tin xúc giác, trải nghiệm không gian, hệ thống phản hồi, tương tác kỹ thuật số–vật lý, hiện thân ảo, thuyết hiện hành (enactivism)

### Trompe-corps

Facebook, Samsung, Google và HTC đang tiến mạnh vào thị trường đại chúng với các dòng kính thực tế ảo mới, hứa hẹn mang lại cho người dùng sự say mê trọn vẹn trong những thế giới thị giác đầy đắm chìm. Với sự trợ giúp của thế hệ kính hiển thị gắn đầu mới nhất, các thông điệp quảng cáo đều đồng nhất: các thực tại ảo cuối cùng cũng đang trở nên ‘thực’ (xem Höfler 2018). Đặc biệt, sự kết hợp của hai quy trình kỹ thuật mang lại lý do để kỳ vọng vào sự gia tăng tính thực: ấn tượng thị giác lập thể và khả năng theo dõi chuyển động đầu không độ trễ. Chúng truyền tải cảm giác đang ở cùng các sự vật và tương tác với chúng, không phải đứng trước một hình ảnh mà là ở bên trong một không gian thị giác.

Hơn bao giờ hết, diễn ngôn về sự hợp nhất liền mạch giữa không gian vật lý thực và không gian do máy tính tạo ra trong một thực tế hỗn hợp đang chi phối các lĩnh vực nghiên cứu và phát triển về tương tác người–máy, thực tế ảo và thực tế tăng cường cũng như thiết kế game và thiết kế tương tác. Trong một thực tế hỗn hợp như vậy, hoặc môi trường vật lý được làm giàu thêm bằng thông tin ảo—như trong các kịch bản thực tế tăng cường—hoặc môi trường ảo được tăng cường bằng thông tin vật lý—như trong các ứng dụng thực tế ảo hoạt động với phản hồi xúc giác. Cả hai biểu hiện này đều tạo thành các giai đoạn trung gian trong “chuỗi liên tục thực tại–ảo” (reality-virtuality-continuum) như hai nhà nghiên cứu Paul Milgram và Fumio Kishino đã mô tả trong các công trình của họ vào đầu thập niên 1990 (Milgram et al. 1994, 283).

Diễn ngôn về sự hợp nhất sâu rộng giữa thế giới ảo và thế giới vật lý tập trung vào tính chỉnh thể của không gian tổng thể được mở rộng, vốn chủ yếu được cảm nhận qua thị giác. Trong những phát triển hiện tại, cái nhìn toàn thể về không gian này cần được hỗ trợ bởi các nhận thức giác quan khác. Điểm chung của các tác phẩm sắp đặt và thử nghiệm VR mới là mối quan hệ của chúng với cơ thể của người tiếp nhận—cơ thể giờ đây không còn chỉ đóng vai trò một người quan sát đơn thuần mà phải trải nghiệm khung cảnh ảo bằng toàn bộ thân xác mình (xem chẳng hạn Nori 2017). Thế giới ảo, nơi người tiếp nhận đeo kính VR trên đầu di chuyển qua, một mặt được đẩy mạnh cường độ thông qua việc sử dụng các yếu tố của thế giới thực, mặt khác lại được kiến tạo để trông còn mãnh liệt hơn cả thế giới vật lý. Để đạt được trạng thái ý thức với nhận thức được cường điệu hoá này, các khía cạnh của môi trường 3D ảo được vật chất hoá về mặt vật lý và tích hợp vào bối cảnh VR.

Một tác phẩm tìm cách đào sâu nhận thức cảm tính theo hướng này là Richie’s Plank Experience của tập thể phát triển game người Úc Toast VR (xem Toast VR 2016), như thấy ở » Hình 1. Với chiếc kính VR trên đầu, người tiếp nhận thấy mình đang ở trong một thành phố lớn và bước vào thang máy ảo của một toà nhà chọc trời. Cửa mở ra ở độ cao chót vót phía trên đường chân trời. Một thanh xà nhô ra trên vực thẳm. Trong căn phòng trưng bày vật lý, thực chất chỉ có một tấm ván gỗ đặt trên sàn để người đeo kính giữ thăng bằng.

Thế nhưng thông qua những hình ảnh mà người đeo nhìn thấy qua kính, có vẻ như anh ta đang bước ra một tấm ván gỗ không được cố định đầy nguy hiểm đến tính mạng, đặc biệt khi có một chiếc quạt đang thổi gió thẳng vào mặt anh ta. Anh ta nhìn xuống vực sâu chóng mặt qua chiếc kính, trong khi gió thổi ngày càng mạnh hơn (» Hình 2). Cơ thể phản ứng một cách mạnh mẽ. Người đeo kính dò dẫm đưa chân về phía vực thẳm—mặt sàn vốn vững chắc và ổn định, nhưng hình ảnh lại cho anh ta thấy mình đang rơi xuống. Toast VR, Richie’s Plank Experience, 2016.

*Hình 1. Khung cảnh sắp đặt, Frankfurter Kunstverein.*

![](img/cap-40.jpg)

*Hình 2. Game thực tế ảo, ảnh chụp màn hình.*

![](img/cap-41.jpg)

Hiện nay, hàng loạt dự án VR đang được phát triển nhằm kích thích không chỉ những gì mắt thấy mà cả những gì mọi giác quan cảm nhận, chẳng hạn như Swing VR của Christin Marczinzik, Thi Binh Minh Nguyen và Felix Herbst, trong đó bạn ngồi trên một chiếc xích đu với kính VR và ngắm nhìn một cảnh quan kỳ ảo (xem 2015). Bạn càng đánh đu mạnh, bạn càng bay cao. Sự nhập cuộc của người xem vào khung cảnh không gian hư cấu ở đây không chỉ đạt được nhờ những hình ảnh đắm chìm mà còn thông qua các chuyển động vật lý dùng để điều khiển hình ảnh. Ai đang điều khiển ai hay điều gì, và đâu là nguyên nhân, đâu là kết quả trong mối quan hệ giữa con người và máy móc không còn có thể phân định rạch ròi được nữa. Tiền thân của một trải nghiệm dao động như vậy có thể được tìm thấy trong các tác phẩm sắp đặt tương tác được trải nghiệm bằng toàn bộ nỗ lực thể chất. Trong “Run Motherfucker Run” của Marnix de Nijs (2001/2004), người xem theo đúng nghĩa đen đã đi bộ xuyên qua một bộ phim được trình chiếu (» Hình 3).

*Hình 3. Marnix de Nijs, Run Motherfucker Run, 2001/2004. Khung cảnh sắp đặt, Frankfurter Kunstverein.*

![](img/cap-42.jpg)

Chuyển động thể chất của người xem trên một chiếc máy chạy bộ kích hoạt nhiều kịch bản khác nhau, khi cô tự quyết định con đường mình muốn đi bên trong không gian thị giác. Màn chiếu cho thấy sự kết hợp giữa phim quay thực và hình ảnh 3D về một môi trường đô thị u ám, khiến cuộc chạy giống như một cuộc đào tẩu. Nếu người dùng đột ngột dừng chạy, băng chuyền vẫn tiếp tục chuyển động sẽ hất ngã cô xuống sàn. Chiếc máy chạy bộ với tư cách là thiết bị đầu vào trung tâm dẫn đến một hình thức huy động thể chất đặc biệt. Hình ảnh đặt ngay trước mặt người xem, làm thu hẹp khoảng cách giữa chủ thể và khách thể, giữa người đang xem và những thứ được xem, khiến chính cơ thể đang (phản) ứng trở thành một phương tiện trung gian cho trí tưởng tượng cá nhân và sự tự đánh lừa của chính nó.

Như nhà phê bình kiến trúc Niklas Maak gần đây đã nhận xét, tất cả những tác phẩm sắp đặt truyền thông này đều nhằm cường điệu hoá nhận thức cơ thể và đẩy lùi tri thức về môi trường cũng như tình huống vật lý thực: “Tiếp nối ‘Trompe-l’œil’ cổ điển là ‘Trompe-corps’” (dịch từ tiếng Đức bởi tác giả, Maak 2018). Nhưng liệu các kịch bản đó có thực sự chỉ dừng lại ở việc đánh lừa cơ thể người tiếp nhận, như trong việc tái hiện những độ cao khủng khiếp? Phải chăng đây cũng là vấn đề sử dụng cơ thể để tái thiết lập mối quan hệ với thế giới vật lý? Những tác phẩm như Richie’s Plank Experience hay Swing VR không chỉ nhằm đánh lừa cơ thể thông qua hình ảnh mà còn nhằm hiện thực hoá hình ảnh thông qua cơ thể. Hình ảnh trải qua quá trình hiện thực hoá khi người xem đứng trên một tấm ván thật hay ngồi trên một chiếc xích đu thật, chẳng hạn, ngay cả khi những vật thể này được biểu đạt khác đi về mặt thị giác và không gian. Các nhận thức cảm giác và vận động, những trải nghiệm về sự thăng bằng và mất thăng bằng ràng buộc cơ thể trở lại với không gian vật lý. Tuy nhiên, ánh nhìn vẫn được giải phóng hoàn toàn, và điều này lại càng được củng cố bởi các nhận thức giác quan khác, như cảm giác gió thổi trong không khí. Theo cách đó, thế giới hình ảnh kỹ thuật số kích hoạt những phản ứng thể chất dữ dội. Ký ức về một trải nghiệm trong không gian ảo thường mãnh liệt hơn ký ức về một sự kiện trong không gian vật lý. Tham gia vào những hình ảnh động tương tác, cơ thể—theo nghĩa của thuyết hiện hành (enactivism)—chủ động kiến tạo một trải nghiệm trong không gian ảo vốn không được lưu giữ như một sự tưởng tượng ảo mà như một trải nghiệm có thật (xem Breyer 2016, 43). Điều này làm dịch chuyển những ý nghĩa mà người tiếp nhận gán cho các ấn tượng cảm giác vật lý và các ấn tượng cảm giác qua trung giới.

Từ đây, câu hỏi đặt ra là nhận thức sẽ thay đổi như thế nào khi không gian vật lý nơi người đeo kính đang đứng không bị thay thế bởi các thế giới thị giác hư cấu, mà được kiến tạo bằng kỹ thuật số và có thể được quan sát, điều khiển thông qua kính VR? Tương tự, nhận thức cũng có thể thay đổi khi các khía cạnh của không gian ảo được tái tạo về mặt vật lý và do đó được trải nghiệm bằng xúc giác. Khi ấy, một chiếc kính VR mang lại cảm giác như thể nó trong suốt, cho phép người dùng nhìn vào một mô hình kỹ thuật số lập thể, chân thực như ảnh chụp của chính môi trường xung quanh họ. Chỉ có sự so sánh đối chiếu giữa không gian thị giác ảo và không gian mô hình vật lý mới mang lại những cái nhìn sâu sắc về cấu trúc của thực tại và các thế giới ảo, như Ken Perlin—nhà khoa học máy tính và người sáng lập Media Research Lab tại New York University—gần đây đã thảo luận (xem Munich ACM SIGGRAPH 2015). Những điều kiện mới của nhận thức con người trong mối quan hệ với các thực tại được kiến tạo về mặt kỹ thuật trở nên rõ nét chủ yếu thông qua việc đánh giá các phương án nhận thức thay thế.

### Những không gian đối thoại

Hiện nay, các công viên thực tế ảo đang được xây dựng trong lĩnh vực giải trí và game, cho phép thực hiện chính sự so sánh nhận thức như vậy. Năm 2016, công ty khởi nghiệp Mỹ với cái tên đầy ẩn ý The Void đã xây dựng một công viên giải trí cùng tên tại Pleasant Grove, Utah, nơi các thành phần của những không gian chơi ảo được vật chất hoá về mặt vật lý (xem Gruber 2015). Khách tham quan đeo kính dữ liệu có tên Rapture HMD với hai màn hình cong độ phân giải cực cao, tích hợp tai nghe và micro. Họ cũng mặc áo vest và đeo găng tay chứa nhiều cảm biến dùng cho phản hồi xúc giác và theo dõi cơ thể. Với phần cứng gắn trên người, họ đi qua một tổ hợp các căn phòng được xây dựng vật lý, vốn cũng được trang bị hàng loạt cảm biến chuyển động và tương tác. Trung tâm của The Void là một khu vực chơi gọi là Gaming Pod, một hệ thống hành lang có diện tích lên tới 330 mét vuông, nơi người chơi có thể di chuyển tự do mà không lo va phải chướng ngại vật (» Hình 4).

*Hình 4. Mô hình khu vực chơi tại công viên giải trí VR The Void, Pleasant Grove, Utah.*

![](img/cap-43.jpg)

Các ranh giới và vật thể vật lý của khu vực chơi là những phần không thể tách rời của các không gian thị giác được kiến tạo kỹ thuật số. Kiến trúc game thực tế được mô hình hoá kỹ thuật số và tích hợp như một hình ảnh trực quan vào kính VR, nơi nó được phủ lên bằng các hình ảnh động tương tác gồm vân bề mặt và các hình khối 3D. Những hình chiếu này chỉ xuất hiện trong không gian ảo, trong khi các hành động của người chơi lại diễn ra đồng thời trong cả không gian vật lý lẫn không gian ảo. Trong bối cảnh này, khách tham quan—được trang bị màn hình hiển thị và thiết bị đeo—can thiệp cả về mặt vật lý lẫn kỹ thuật số vào diễn biến của game và thăm dò điều khiển các hình ảnh động được chiếu lên các bề mặt không gian kỹ thuật số. Để cuốn người chơi sâu hơn nữa vào quá trình kiến tạo thực tại vật lý–kỹ thuật số, các trang thiết bị chuyên dụng đảm bảo họ có thể cảm nhận được sức nóng, cái lạnh, độ ẩm, độ rung hay sự chênh lệch độ cao, ngửi thấy mùi hương và chạm vào các vật thể.

Lời hứa của The Void nằm ở hệ thống hình ảnh đắm chìm toàn diện, một sự mở rộng của những hình ảnh tại chỗ vào chiều sâu không gian, nơi nhận thức thị giác được tăng cường bởi các ấn tượng cảm giác tương ứng và bổ trợ trong không gian vật lý. Nhưng cách nhìn nhận nào về các giác quan và những đặc thù của chúng đang thúc đẩy và định hình lời hứa này? Điều gì sẽ xảy ra với nhận thức, sự định hướng và việc điều hướng khi các hình ảnh kỹ thuật số thời gian thực tái hiện không gian xung quanh nhưng lại tước đi cái nhìn trực tiếp vào không gian đang được cảm nhận bằng xúc giác? Vậy sẽ ra sao nếu không gian thị giác (“Sehraum”) và không gian xúc giác vật lý (“Tastraum”) bị tách rời khỏi nhau nhưng đồng thời lại được tái hợp nhất bởi những hình ảnh động kỹ thuật số tạo ra theo thời gian thực về không gian xung quanh? Có những mối phụ thuộc và tương quan nào giữa cái “ở đây” vật lý và cái “ở kia” mang tính hình ảnh? Những hình thức quy gán nào sẽ hình thành khi không gian được mô tả bằng hình ảnh khớp với kích thước của không gian xung quanh được xây dựng vật lý, nhưng lại mang những phẩm chất vật liệu và xúc giác khác? Những dịch chuyển nhận thức và hiệu ứng tỷ lệ nào nảy sinh khi—như trong The Void—một kiến trúc bối cảnh gồm các hình khối đơn giản và chất liệu rắn chắc được sờ nắn, nhưng thứ được nhìn thấy lại là một không gian có mật độ, độ linh hoạt, ánh sáng và thông tin dày đặc? Liệu nhận thức có thể bị thay thế bởi trí tưởng tượng?

### Các giác quan về tính thực

Các môi trường vật lý–kỹ thuật số như The Void dựa trên một mô hình cấu trúc giác quan mang tính chỉnh thể, theo đó các giác quan—mỗi giác quan thuộc về một trường nhận thức cụ thể—thực hiện các chức năng tổng hợp trong việc kiến tạo không gian. Chính quan niệm truyền thống về tính thống nhất và trọng số của các giác quan này ngày nay đang định hình việc sử dụng và diễn giải các quy trình thực tế ảo. Mặc dù các nhận thức cảm giác được liên kết chặt chẽ với nhau, các môi trường VR vật lý–kỹ thuật số—đặc biệt trong lĩnh vực game và giải trí—vẫn dựa trên một mô hình nhận thức trong đó thị giác đóng vai trò trung tâm và xếp hạng cao hơn các hình thức nhận thức giác quan khác. Điều này thể hiện, chẳng hạn, ở việc các vật thể vật lý và ranh giới phòng bị giản lược thành các đường bao đơn giản, trong khi các hình ảnh động tương tác lại gia tăng về độ chi tiết và độ phức tạp. Phương pháp thị giác lập thể dựa trên màn hình, vốn nhằm nâng cao và cường điệu hoá nhận thức thị giác, do đó có thể được xem như một điểm khởi đầu khả dĩ cho việc tái khái niệm hoá và mở rộng triệt để hệ thống thứ bậc truyền thống của các giác quan với thị giác ở đỉnh cao (xem Fehrenbach 2011). Sơ đồ phân loại dành sự ưu tiên cho thị giác này giờ đây được thúc đẩy và chi phối bởi việc sử dụng và diễn giải các kỹ thuật hiển thị di động.

Cuộc tranh luận được khơi lại về sự tương tác giữa hoạt động thể chất và hoạt động nhận thức trong trải nghiệm không gian có thể được hiểu như sự tiếp nối của một mạch truyền thống bắt đầu từ mỹ học duy cảm thế kỷ XVIII. Trong mạch truyền thống này, các nhà lý thuyết và kiến trúc sư đã phát triển một góc nhìn về không gian vốn chỉ tồn tại trong sự phụ thuộc vào người tiếp nhận và tổng thể các xung lực nhận thức lẫn cảm xúc của họ (xem Gleiter 2008, 113–26). Điều này được xác định bởi ý niệm về sự hợp nhất cảm xúc giữa chủ thể và khách thể trong nhận thức thẩm mỹ, mà Robert Vischer đã đặt tên là “sự thấu cảm” (“Einfühlung”) vào năm 1872 (Vischer 1873, VII; 18–33). Thay vì tiếp tục các quy trình truyền thống về biểu đạt, trang trí và hình tượng học, mục tiêu đặt ra là tái khái niệm hoá kiến trúc trong bối cảnh của nhận thức cộng cảm, thị giác–xúc giác. Những hiểu biết sâu sắc về sự chuyển đổi góc nhìn này đã được cung cấp qua các tiểu luận Prolegomena zu einer Psychologie der Architektur (Lời mở đầu cho một tâm lý học về kiến trúc) của Heinrich Wölfflin năm 1886 (xem 1946), Ueber den Werth der Dimensionen im menschlichen Raumgebilde (Về giá trị của các chiều kích trong kiến tạo không gian con người) của August Schmarsow (xem 1896), và Das räumliche Sehen (Thị giác không gian) của Paul Klopfer (xem 1919). Thay cho một nguyên lý không gian cố định, một nguyên lý động được sử dụng ở đây, theo đó không gian được kiến tạo ngay tại khoảnh khắc nhận thức. Ý niệm về một người tiếp nhận đang di chuyển và chủ động được xem là tiền đề cho kiểu hình thành không gian này. Theo Schmarsow, không gian được tạo ra từ một chuỗi liên kết các hình ảnh tinh thần, từ chuyển động thể chất, trong quá trình chuyển tiếp từ “không gian xúc giác” sang “không gian thị giác” (1896, 50, 54–55). Một cách hệ thống hơn và loại bỏ chủ nghĩa tâm lý, triết gia Edmund Husserl đã khái quát hoá khái niệm về sự kết nối cảm giác–vận động của mọi giác quan và sự kiến tạo cảm tính–thân xác của nhận thức. Hiện tượng học hiện đại về không gian, như Husserl đã thiết lập trong các bài giảng của ông vào đầu thế kỷ XX, giả định rằng ấn tượng về không gian gắn liền với ý thức về chuyển động cơ thể của chính mình và là kết quả của một chuỗi nhận thức trong trạng thái chuyển động (xem 1973, 155–56).

Tham chiếu đến các hướng tiếp cận hiện tượng học và tâm lý học này của nửa đầu thế kỷ XX, triết gia người Hungary Alexander Gosztonyi đã cố gắng định nghĩa các đặc trưng của từng giác quan riêng lẻ trong tác phẩm Grundlagen der Erkenntnis (Nền tảng của tri thức) năm 1972 (xem 1972, 67–97). Ông không chỉ xem xét năm giác quan cổ điển gồm thị giác, thính giác, xúc giác, khứu giác và vị giác mà còn cả “các giác quan về cảm giác cơ thể”, trong đó “cảm giác rung động, cảm giác nhiệt độ, cảm giác thăng bằng, cảm giác trọng lực và cảm thụ bản thể (proprioception)” là quan trọng nhất (sđd., 67–68). Mối quan tâm của ông hướng đến câu hỏi làm thế nào các giác quan khác nhau cạnh tranh hoặc liên kết với nhau.

Mang tính cấu thành đối với cách hiểu sinh lý–duy lý đang thịnh hành trong tương tác người–máy, thực tế ảo và thực tế tăng cường cũng như thiết kế game và thiết kế tương tác là sự nhấn mạnh của Gosztonyi trên hết vào “giá trị thực” (“Wirklichkeitswert”), thứ mà mỗi giác quan đều sở hữu theo hai cách. Mỗi giác quan đều có một “giá trị thực tại” (“Realitätswert”) và một “giá trị hiển nhiên” (“Evidenzwert”) (sđd., 68). Theo Gosztonyi, xúc giác, với tư cách là một giác quan gần (“Nahsinn”), có giá trị thực tại cao vì nó cho phép trải nghiệm lực cản vật chất, trong khi thị giác có giá trị thực tại thấp. Thị giác, với tư cách là một giác quan xa (“Fernsinn”), lại có giá trị hiển nhiên cao vì nó có khả năng cung cấp một cái nhìn bao quát và sự thấu hiểu về các mối quan hệ hình thức. Theo Gosztonyi, chính sự tương tác qua lại giữa giá trị thực tại và giá trị hiển nhiên quyết định mức độ thực của môi trường được nhận thức.

Dù Gosztonyi xem các mối quan hệ tương hỗ giữa các giác quan là điều kiện tiên quyết cho việc kiến tạo thực tại, ông vẫn giả định một trật tự thứ bậc giữa các giác quan: “Xúc giác không giữ vai trò chi phối. [...] Kẻ nhìn sẽ đặt những vật được chạm vào vị thế phụ thuộc, xếp hạng các phẩm chất và hình thái xúc giác, đồng thời sắp đặt chúng theo trật tự của trường nhìn nơi mình” (tác giả dịch từ tiếng Đức, sđd., 81). Những quan niệm truyền thống như vậy về tính đặc thù và thứ bậc giữa tri giác thị giác và tri giác xúc giác–cảm chạm vẫn tiếp tục tác động đến các cuộc thảo luận về thực tại vật lý và thực tế ảo. Quan niệm coi xúc giác như một giác quan có phần cô đọng về áp lực — thứ càng tạo sinh mạnh mẽ hơn cảm nhận về thực tại — hiện đang chi phối việc thiết kế các thiết bị di động và các môi trường tương tác có giao diện vật lý cung cấp phản hồi xúc giác. Trái ngược với các hình thái thị giác, các hình thái xúc giác mới chỉ được phát triển một cách yếu ớt.

### Bước đi theo vòng tròn

Những sự đan xen mới mẻ giữa “hình thái tồn tại” (“Daseinsform”) mang tính vật lý của không gian xúc giác và “hình thái tác động” (“Wirkungsform”) mang tính kỹ thuật số của không gian thị giác trong các môi trường thực tế ảo (VR) vật lý–kỹ thuật số làm thay đổi căn bản quan niệm và thiết kế không gian kiến trúc (Schmarsow 1896, 50). Mối quan tâm thiết kế ngày càng tập trung vào việc kiến tạo những trường hành động chuyên biệt, được tạo thành từ sự tương tác giữa cơ thể người, các vật thể kỹ thuật và môi trường vật lý. Một mặt, các không gian được xây dựng được kết nối với cơ thể và đồ vật thông qua chip, thẻ định danh và cảm biến; mặt khác, chúng được thiết kế hướng đến những tri giác giác quan cụ thể. Điều này có nghĩa là các bề mặt định hình không gian và vật thể trong bối cảnh vật lý được tạo tác sao cho những tri giác giác quan, trải nghiệm không gian và hành vi được giả định hay mong muốn có thể nảy sinh trong không gian ảo. Câu hỏi định hướng thiết kế khi đó nhắm tới các thông số mà không gian vật lý phải đáp ứng để người đeo kính VR chấp nhận không gian ảo là có thật. Làm thế nào để thiết kế, kiến tạo và sắp đặt một không gian vật lý cùng hình thái của nó sao cho ấn tượng về sự đắm chìm giác quan và cảm xúc, cũng như ấn tượng về khả năng kiểm soát và can thiệp vào các môi trường ảo có thể được củng cố và đạt tới mức tốt nhất?

Câu hỏi này dựa trên giả định rằng người đeo thiết bị hiển thị gắn đầu sẽ chấp nhận cái ảo như một môi trường vật lý, đặc biệt khi họ có thể di chuyển trong đó một cách tự nhiên nhất có thể. Thế nhưng tri giác vật lý đôi khi lại mang tính đánh lừa khi người tiếp nhận không được nhìn thấy không gian mà mình đang cảm nhận bằng xúc giác. Những trải nghiệm vật lý khác có thể bị làm suy giảm bởi tri giác thị giác được tăng cường: có thể tồn tại sự khác biệt lớn giữa lộ trình thực sự đi qua và lộ trình đồng thời được thực hiện trong thế giới ảo mà người tiếp nhận không hề hay biết.

Chính sự lệch pha giữa chuyển động vật lý và chuyển động ảo này là động lực đứng sau phương pháp bước đi chuyển hướng (redirected walking), vốn dựa trên giả định rằng người đeo kính VR tương đối kém nhạy với các khúc rẽ khi bước đi và gặp khó khăn trong việc ước lượng khoảng cách trong thế giới ảo (xem Steinicke 2016, 59–86). Khi bịt mắt hoặc đeo kính VR để bước thẳng về phía trước, người tham gia thường sẽ đi thẳng kèm lệch nhẹ sang phải hoặc sang trái mà không nhận ra. Những quan sát này được vận dụng vào việc xây dựng các môi trường VR vật lý–kỹ thuật số, đặc biệt khi diện tích đi lại vật lý bị giới hạn so với sự rộng lớn của không gian ảo. Khi ấy, người đeo kính sẽ được dẫn đi vòng qua một góc về mặt vật lý, trong khi vẫn tin rằng mình đang đi thẳng trong thế giới ảo. Hiện nay, vẫn cần một bán kính khoảng 22 mét để người đeo kính không nhận ra rằng mình thực chất đang đi theo vòng tròn (xem sđd., 77).

Một cấu hình không gian điển hình liên tục chuyển hướng bước đi là Unlimited Corridor, do các kỹ sư và nhà khoa học máy tính tại University of Tokyo phát triển hợp tác với công ty Mỹ Unity Technologies vào năm 2016 (xem Matsumoto et al. 2016a và 2016b). Trong sắp đặt không gian này, người đeo kính luôn chạm một tay vào bức tường hành lang nhằm gia tăng độ đáng tin cậy của môi trường ảo (» Hình 5).

Các ngã rẽ và giao lộ ảo được tái tạo về mặt vật lý bằng một hành lang bổ sung ở chính giữa. The Void cũng áp dụng nguyên lý bước đi chuyển hướng. Nhà ảo thuật trưởng Curtis Hickman đã phát triển một hành lang vô tận tương tự cho khu giải trí VR arcade này (xem » Hình 4). Nếu nhiều người đeo kính cùng sử dụng hệ thống đồng thời, họ sẽ được điều hướng thông qua cảm biến chuyển động và hình ảnh để đảm bảo không va vào nhau. Những cánh cửa ảo đóng vai trò như các rào chắn. Một biến thể đa hướng của Unlimited Corridor là thiết bị mang tên VirtuSphere, vốn ban đầu được quân đội Mỹ sử dụng cho mục đích huấn luyện (» Hình 6).

*Hình 5. Keigo Matsumoto & Team, Unlimited Corridor, University of Tokyo.*

![](img/cap-44.jpg)

*Hình 6. VirtuSphere, Mounted Warfare TestBed tại Fort Knox, Kentucky.*

![](img/cap-45.jpg)

Đây là một quả cầu xoay có thể bước vào bên trong, đường kính ba mét, đặt trên các con lăn. Bất cứ ai bước vào trong đều có thể đi về mọi hướng mà không hề rời khỏi vị trí cũ. Với sự hỗ trợ của thiết bị hiển thị gắn đầu, các đối tượng thử nghiệm được đưa vào những thế giới ảo nơi họ có thể tự do di chuyển. Các cảm biến đặt bên dưới quả cầu ghi nhận từng bước chân và truyền dữ liệu lên màn hình hiển thị. Nhìn từ góc độ này, quả cầu chính là một bộ điều khiển khổng lồ có thể vận hành bằng đôi chân. Ba quả cầu như vậy được đặt tại một sòng bạc ở Las Vegas, và một quả cầu khác đặt tại University of Bremen thuộc Department of Cognitive Neuroinformatics phục vụ nghiên cứu về khả năng định hướng của con người trong không gian ảo và không gian vật lý (xem Cognitive Neuroinformatics 2016). Hệ thống thử nghiệm này cũng dựa trên giả định rằng người dùng VR được đề cập có thể định hướng tốt nhất trong những thế giới ảo xa lạ khi tiếp nhận càng nhiều ấn tượng giác quan càng tốt. Bên cạnh cảm giác bước đi và hình ảnh trước mắt, âm thanh và mùi hương cũng được bổ sung. Kiểu quả cầu chuyển động này bị chi phối bởi một hệ tư tưởng cho rằng tri giác không gian và chuyển động không gian đi theo các ấn tượng giác quan. Các bối cảnh VR vật lý–kỹ thuật số hiện nay trong ngành công nghiệp game và giải trí tương tác đều chịu sự định hình của quan niệm này. Điều càng đáng kinh ngạc hơn là các đặc tính vật chất và xúc giác của không gian xây dựng thực cũng như các vật thể vật lý lại ít được tính đến đến nhường nào trong những bối cảnh như vậy.

### Cái nhìn xúc giác

Cách xử lý phản hồi xúc giác trong các ứng dụng VR tiên tiến phản ánh sự phân cực của những cuộc tranh luận về xúc giác cả trong triết học châu Âu lẫn trong nghiên cứu khoa học về giác quan này (xem Harrasser 2017, 8–9). Một mặt, xúc giác bị hạ thấp giá trị để nhường chỗ cho thị giác và bị đặt dưới quyền thị giác, dựa trên giả định rằng xúc giác gắn liền với vô số biến điệu cảm xúc và rằng sự tiếp chạm khơi gợi những phản ứng đặc biệt dữ dội, khó kiểm soát. Mặt khác, tồn tại một thứ siêu hình học về sự chạm — trong bối cảnh này, Jacques Derrida gọi là “siêu hình học lấy xúc giác làm trung tâm” (“haptocentric metaphysics”) (2000, 179–80) — nơi xúc giác giữ một vị thế đặc quyền trong khả năng tiếp cận thực tại. Xúc giác gắn liền một cách phản xạ với tính chân thực. Sự chạm vận hành như cấp độ xác tín cuối cùng, theo nghĩa điều gì chạm vào tôi thì điều đó là thật. Các thiết bị mới cũng gắn kết với lời hứa hẹn về thực tại này: nhằm gia tăng mức độ thực tại của một môi trường 3D được trải nghiệm qua kính thực tế ảo, hãng công nghệ Mỹ Microsoft gần đây đã phát triển Haptic Revolver (xem Whitmire et al. 2018). Với thiết bị cầm tay này, người đeo màn hình hiển thị trong một ván bài poker ảo có thể cảm nhận nhiều loại vật liệu khác nhau, từ lá bài, phỉnh nhựa cho tới thảm nỉ (» Hình 7).

Như có thể thấy ở đây, Haptic Revolver chứa một bánh xe nhỏ có khả năng xoay và được phủ nhiều kết cấu bề mặt vật liệu khác nhau. Khi người đeo màn hình hiển thị vươn tay chạm vào một lá bài trong không gian ảo, bánh xe xoay phần vật liệu tương ứng xuống dưới ngón trỏ của họ, mang lại cho người chơi ấn tượng như đang chạm vào một lá bài vật lý trượt trên mặt bàn. Như vậy, chuyển động bị dịch chuyển từ bàn tay sang vật liệu và cảm giác tiếp chạm chỉ được tái tạo một cách thiếu chính xác.

Khuynh hướng ưu tiên hình ảnh hơn vật chất còn đi xa hơn nữa: với các hệ thống phản hồi xúc giác mới mẻ, các đặc tính xúc giác–cảm chạm của một vật thể được tách rời khỏi hình thái vật lý và tính vật chất của nó để chuyển hoá thành các xung áp suất không khí hoặc tín hiệu siêu âm. Chẳng hạn, khi kết hợp với hệ thống điều khiển bằng cử chỉ, thiết bị AIREAL của Disney Research cho phép người đeo kính VR cảm nhận được sự chạm từ các vật thể ảo trong không gian — chẳng hạn một con bướm được chiếu lên cánh tay ảo của người đeo (xem Sodhi et al. 2013, 7; Rupert-Kruse 2018, 203–5). Để khơi gợi những cảm giác xúc giác này, các xoáy khí được tạo ra bên trong thiết bị rồi bắn về phía người dùng với cường độ, tầm xa và kích thước khác nhau (» Hình 8).

*Hình 7. Tay cầm thực tế ảo Haptic Revolver của Microsoft, 2018.*

![](img/cap-46.jpg)

“Xoáy khí là một vòng không khí thường có hình xuyến và có khả năng di chuyển với tốc độ cao trên những khoảng cách lớn. Không giống luồng khí chảy tầng vốn nhanh chóng phân tán, xoáy khí có thể giữ nguyên hình dạng và cấu trúc của mình” (Sodhi et al. 2013, 3). Ngược lại, UltraHaptics tạo phản hồi xúc giác bằng sóng siêu âm (xem Carter et al. 2013, 2–4). Khi người dùng đưa bàn tay lướt qua một dãy loa nhỏ, họ có cảm tưởng như đang chạm vào các bề mặt ba chiều. Các loa nhỏ phát ra những tín hiệu siêu âm đặc thù được cảm nhận như những rung động nhẹ trên da. Tham vọng của những công nghệ như vậy là gia tăng mức độ thực tại của những gì đang được biểu đạt. Nhưng loại tri giác thực tại nào được phác ra khi các vật thể và bề mặt ảo tưởng chừng chạm tới được lại không mang bất kỳ lực cản xúc giác nào? Thay vì đan cài sâu sắc giữa cái hình ảnh và cái vật chất, cái vật lý lại khuếch tán vào trong cái ảo để phục vụ một màn trình diễn liên tục tái cấu hình mối quan hệ tiềm tàng giữa thực tại vật lý và thực tế ảo.

*Hình 8. Thiết bị AIREAL phát ra một vòng không khí gọi là xoáy khí, có thể truyền các lực vật lý mà người dùng cảm nhận được trong không khí tự do, 2013.*

![](img/cap-47.jpg)

### Cảm giác đang ở đây

Thực hành phổ biến hiện nay — đặt hành động trong thực tế ảo xoay quanh thị giác, rồi chỉ đơn thuần tăng cường nó bằng các ấn tượng xúc giác phù hợp — tỏ ra quá sơ lược. Việc đề cao thị giác một cách hời hợt đã không nhận ra sự đan quyện đa tầng giữa các ấn tượng giác quan cũng như hiệu ứng khiêu khích của xúc giác (xem Harrasser 2017, 8–9). Điều này dẫn tới sự hình thành những quan niệm hết sức giản lược về sự tương tác giữa tri giác vật lý và tri giác ảo. Tuy nhiên, điều đáng quan tâm ở đây lại chính là tiềm năng của cái xúc giác và cảm chạm trong việc kiến tạo những mối quan hệ phức tạp và đa trị.

Chính thực tế rằng các nghiên cứu xúc giác thực nghiệm trong nghệ thuật đầu thế kỷ XX đã tiếp cận xúc giác như một trung gian nối kết các giác quan là động lực để viện dẫn chúng ở đây (xem Höfler 2019). Không phải ngẫu nhiên mà Haptic Revolver của Microsoft lại gợi nhớ đến chiếc trống xúc giác xoay mà Rudolf Marwitz đã thiết kế năm 1928 trong khoá học sơ cấp tại Bauhaus ở Dessau (» Hình 9).

Trước hết, chính bậc thầy Bauhaus kiêm nhiếp ảnh gia László Moholy-Nagy là người đã sử dụng các bảng và bánh xe xúc giác được thiết kế chuyên biệt để rèn luyện các kỹ năng xúc giác (xem 1929, 21–32). Bằng các ngón tay, người ta có thể phân biệt các vật liệu sắp xếp trên đó dựa theo kết cấu bề mặt, trong khi việc phân biệt bằng mắt lại rất khó khăn (» Hình 10). Thông qua việc nắm bắt và sờ chạm, một hình dung vi cấu trúc về đồ vật và vật liệu có thể được hình thành — dày đặc và chính xác hơn bất kỳ sự biểu đạt thị giác nào.

*Hình 9. Rudolf Marwitz (Bauhaus, học kỳ 2), Trống xúc giác xoay, 1928.*

![](img/cap-48.jpg)

*Hình 10. Thomas Flake (Bauhaus, học kỳ 2), Bảng xúc giác gồm bốn hàng giấy nhám và sơ đồ tương ứng, 1928.*

![](img/cap-49.jpg)

Trong những thực nghiệm xúc giác như vậy, bàn tay vận hành như một phương tiện nhận biết, khám phá và trải nghiệm, qua đó thách thức địa vị tối thượng truyền thống của đôi mắt trong tri giác và tri thức. Góc nhìn này nắm bắt các vật liệu và cấu trúc không phải như những hình thái tri giác tĩnh tại, mà như các yếu tố của những dòng liên tục được trải nghiệm. Các tấm vật liệu cố ý làm mờ ranh giới giữa quang học và xúc giác, cho phép một dạng hình ảnh xúc giác hiện ra. Cảm giác sờ chạm và cái nhìn biết cảm nhận cùng củng cố niềm tin vào tính hiện thực của đồ vật và hình ảnh.

Các nhà phát triển công nghệ xúc giác (haptics) cho môi trường ảo cũng lấy sức mạnh mang lại sự hiện diện này của xúc giác làm điểm xuất phát. Tuy nhiên, các nghiên cứu xúc giác tại Bauhaus hướng tới việc thiết kế những thực tại giác quan, trong khi phần lớn các ứng dụng VR lại cố tình tạo ra những ảo giác giác quan. Việc kiến tạo các ảo ảnh ảo vẫn mang đậm dấu ấn của thứ bậc và sự phân mảnh truyền thống giữa các giác quan: người tiếp nhận khi đeo kính VR vẫn đặt cảm giác vật lý lệ thuộc vào các hình thái thị giác ảo.

Với cách nhìn ấy, các thực nghiệm thiết kế từ khoá học sơ cấp của Moholy-Nagy mở ra một cương lĩnh gần như mang tính lật đổ. Bởi chúng không chỉ tập trung huy động toàn bộ các phương thức giác quan mà còn nhắm tới một hành vi tri giác đặt lại vấn đề đối với thứ bậc truyền thống của các giác quan. Với sự từ bỏ thứ bậc giác quan như vậy, một sự tái định hướng mang tính kiến tạo cho thiết kế ảo cũng có thể diễn ra: thoát khỏi nỗi cưỡng bách phải tạo ra một bản biểu đạt thực tại giống thật đến mức đánh lừa, để tiến tới nỗ lực mở ra một sự giao tiếp trực tiếp giữa các cơ thể và vật liệu — đồng thời làm lộ rõ tính trung gian của chúng. Trong bước chuyển hệ hình này, những cách tiếp cận chủ động tránh sự phân cực mà thay vào đó khai thác tính chất trung giới của xúc giác sẽ tiến vào trung tâm chú ý. Trong quá trình đó, không chỉ vật liệu mà cả làn da với tư cách một phương tiện truyền dẫn cũng được đặt vào tiêu điểm — làn da tiếp xúc với thế giới vật lý và thế giới ảo bằng cách hình thành một đường biên với nó, vươn ra để thu nhận tín hiệu (xem Harrasser 2017, 7). Một cách tiếp cận được thiết kế theo hướng này mở ra những phương thức ứng xử với các sự vật vật lý–vật chất trong bối cảnh VR, không chỉ xem chúng là những vật mang nghĩa thụ động hay những nhân chứng câm lặng của biểu đạt thị giác, mà thừa nhận sự cồng kềnh khó khuất phục và đời sống riêng của chúng. Khi ấy, xúc giác cũng có thể trở thành cú hích và sự khiêu khích cho những trải nghiệm xúc giác ngoài dự kiến, làm biến dạng hành động có chủ đích, có mục tiêu và tạo sinh các độ lệch (xem Rheinberger 2016, 42, 45, 64). Theo góc nhìn này, không gian của thị giác trước hết được sinh thành như không gian của xúc giác.

Trước tính chất dò dẫm và thực nghiệm của xúc giác, câu hỏi đặt ra nữa là những lựa chọn thay thế nào cho sự đắm chìm cơ thể trong không gian 3D có thể được phát triển. Có thể có những chiến lược truyền thông nào trong việc ứng xử với thực tế ảo nhằm làm suy yếu sự chìm ngập vào các môi trường đắm chìm, qua đó đem lại tính minh bạch về những kỹ thuật mà người dùng đang chịu sự chi phối? Làm thế nào để ứng xử với sự phân mảnh ngay trong lòng một môi trường đắm chìm? Những chiến lược thâm nhập và phá vỡ như vậy dựa trên một lối tư duy nhằm vượt qua các đối lập truyền thống giữa thân xác và tâm trí, đồng thời lý giải các tri giác giác quan không theo lối cá nhân–thứ bậc mà cũng không theo lối tập thể–toàn thể luận. Theo góc nhìn này, nhìn, nghe và cảm nhận không được hiểu là những năng lực bẩm sinh tự nhiên mà là những thực hành mang tính trung giới (xem Ochsner/Stock 2016, 9). Một cách tiếp cận như vậy đòi hỏi những mô hình và tự sự khác về thiết kế vật lý và vật chất trong bối cảnh VR, khác với những mô hình chỉ coi đó là vật mang hình ảnh hay bộ khuếch đại tri giác. Cần phải hình dung và thiết kế những kiến trúc và vật thể xúc giác không liên tục xác nhận trải nghiệm đặc trưng của việc tồn tại bên trong một môi trường ảo (cảm giác đang ở đó — sense of being there), mà trái lại vô hiệu hoá nó bằng cách tạo ra cảm giác hiện diện trong không gian vật lý (cảm giác đang ở đây — sense of being here). Bằng cách ấy, chúng có thể tạo ra những tri giác và ý nghĩa vượt ra ngoài những hình ảnh động của màn hình hiển thị — những thứ mà người tiếp nhận trước hết phải diễn giải trong tương quan với các không gian 3D được tri giác; và không liên tục dựa vào sự khẳng định cùng tác động cảm xúc, mà dựa vào sự nhiễu loạn và hoài nghi. Vậy nên, điều cần thiết là một lối thiết kế cho cái vật lý–ảo “không dung thứ cho sự đơn nghĩa” (Harrasser 2017, 12).

**Chú thích**

1. Vấn đề về các mối quan hệ tương hỗ giữa không gian thị giác và không gian xúc giác trong các bối cảnh VR từng là chủ đề tại hội thảo liên ngành Mit weit geschlossenen Augen. Virtuelle Realitäten entwerfen (Mắt nhắm nghiền. Thiết kế các thực tế ảo), ngày 31 tháng 5 — 1 tháng 6 năm 2017, tại KISD—Köln International School of Design thuộc TH Köln, do Carolin Höfler và Philipp Reinfeld tổ chức với sự hợp tác của Institute of Media and Design thuộc TU Braunschweig. Một tuyển tập từ hội thảo này sẽ sớm được Wilhelm Fink Verlag xuất bản.

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1, 3: Photo by Norbert Miguletz (Frankfurter Kunstverein 2017).
:::

::: {.biblio}
Fig. 2: Screenshot by Toast VR 2016.
:::

::: {.biblio}
Fig. 4: Photo by Tom Connors 2015. Accessed January 1, 2020. https://www.theverge.com/2016/7/1/12058614/vr-theme-parks-disney-six-flags-the-void-ghostbusters-virtual-reality.
:::

::: {.biblio}
Fig. 5: Photo by Unlimited Corridor Team 2016. Accessed January 1, 2020. http://www.cyber.t.u-tokyo.ac.jp/~matsumoto/image/uc/uc\_web.jpg.
:::

::: {.biblio}
Fig. 6: Photo by Paul Monday 2007. Accessed January 1, 2020. https://en.wikipedia.org/wiki/VirtuSphere#/media/File:Virtusphere.jpg.
:::

::: {.biblio}
Fig. 7: Photo by Microsoft 2018. Accessed January 1, 2020. https://www.microsoft.com/en-us/research/publication/haptic-revolver-reconfigurable-virtual-reality-controller.
:::

::: {.biblio}
Fig. 8: Photo by Rajinder Sodhi/Disney Research (Sodhi et al. 2013, 1).
:::

::: {.biblio}
Fig. 9, 10: Photo by Clasen/Dessau (Moholy-Nagy 1929, 25, Fig. 5 and 28, Fig. 8).
:::

*Tài liệu*

::: {.biblio}
Breyer, Thiemo. 2016. “Philosophie der Verkörperung: Grundlagen und Konzepte.” In Verkörperung als Paradigma theologischer Anthropologie, edited by Gregor Etzelmüller and Annette Weissenrieder, 29–50. Theologische Bibliothek Töpelmann 172. Berlin, Boston: De Gruyter. Carter, Tom, Sue Ann Seah, Benjamin Long, Bruce Drinkwater, and Sriram Subramanian. 2013. “UltraHaptics: Multi-Point Mid-Air Haptic Feedback for TouchSurfaces.” UIST ‘13: Proceedings of the 26th Annual ACM Symposium on User Interface Software and Technology. St. Andrews, October 8–11, Conference Proceedings, 505–14. Cognitive Neuroinformatics, working group at the University of Bremen. 2016. “Räumliche Exploration (VirtuSphere).” Accessed January 1, 2020. http://www.cognitiveneuroinformatics.com/de/forschung/projekte/raeumliche-exploration. Derrida, Jacques. 2000. Le toucher. Jean-Luc Nancy. Paris: Éditions Galilée. Fehrenbach, Frank. 2011. “Der Fürst der Sinne: Macht und Ohnmacht des Sehens in der Italienischen Renaissance.” In Sehen und Handeln, edited by Horst Bredekamp and John M. Krois, 141–54. Berlin: Akademie. https://doi.org/10.11588/artdok.00002398. Gleiter, Jörg H. 2008. Architekturtheorie heute. ArchitekturDenken 1. Bielefeld: transcript. Gosztonyi, Alexander. 1972. Grundlagen der Erkenntnis. Munich: C. H. Beck. Gruber, Angela. 2015. “Virtual Reality Theme Park: The Void—der erste virtuelle Freizeitpark.” Die Zeit, June 8. Accessed January 1, 2020. http://www.zeit.de/digital/games/2015- 06/virtual-reality-the-void-freizeitpark/komplettansicht. Harrasser, Karin. 2017. “Einführung.” In Auf Tuchfühlung: Eine Wissensgeschichte des Tastsinns, edited by Karin Harrasser, 7–13. Frankfurt am Main, New York: Campus. Höfler, Carolin. 2018. “Sense of Being Here: Feedback Spaces Between Vision and Haptics.” In: Image—Action—Space. Situating the Screen in Visual Practice, edited by Luisa Feiersinger, Kathrin Friedrich, and Moritz Queisner. Berlin, Boston, De Gruyter: 159–76. ———. 2019. “In conversation.” In: design rehearsals: conversations about bauhaus lessons, edited by Regina Bittner and Katja Klaus, 40–1. Edition Bauhaus 57. Leipzig: Spector Books. Husserl, Edmund. 1973. Ding und Raum. Vorlesungen 1907. Husserliana 16, edited by Ulrich Claesges. Den Haag: Martinus Nijhoff. Klopfer, Paul. 1919. “Das räumliche Sehen.” Zeitschrift für Ästhetik und Allgemeine Kunstwissenschaft 13: 135–49. Maak, Niklas. 2018. “Kunst und virtuelle Realität: Der schwindelnde Körper.” Frankfurter Allgemeine Zeitung, January 5. Accessed January 1, 2020. http://plus.faz.net/feuilleton/2018-01-05/der-schwindelnde-koerper/99295.html. Marczinzik, Christin, Thi Binh Minh Nguyen, and Felix Herbst. 2015. “SWING VR: An Immersive VR Experience.” Last modified 2019. Accessed January 1, 2020. https://christin-marczinzik.de/portfolio/swing-vr; https://swing-vr.com. Matsumoto, Keigo, Yuki Ban, Takuji Narumi, Yohei Yanase, Tomohiro Tanikawa, and Michitaka Hirose. 2016a. “Unlimited Corridor: Redirected Walking Techniques Using Visuo-Haptic Interaction.” In SIGGRAPH ‘16: Proceeding ACM SIGGRAPH 2016 Emerging Technologies. Anaheim, July 24–28, Conference Proceedings, 20: 1–2. https://doi.org/10.1145/2929464.2929482. ———. 2016b. “Unlimited Corridor: Redirected Walking Techniques Using Visuo-Haptic Interaction.” YouTube video, 3:00. Posted by Keigo Matsumoto, May 5, 2016. Accessed January 1, 2020. https://www.you tube.com/watch?v=THk92rev1VA. Milgram, Paul, Haruo Takemura, Akira Utsumi, and Fumio Kishino. 1994. “Augmented Reality: A class of displays on the realityvirtuality continuum.” Proceedings of SPIE —The International Society for Optical Engineering, Vol. 2351: Telemanipulator and Telepresence Technologies. Boston, October 31—November 1, Conference Proceedings, 282–92. Moholy-Nagy, László. 1929. von material zu architektur. bauhausbücher 14, edited by Walter Gropius and László Moholy-Nagy. Munich: Albert Langen. Munich ACM SIGGRAPH Chapter. 2015. “Ken Perlin—Prototyping the Future.” vimeo video, 39:25. Posted November 9, 2015. Accessed January 1, 2020. https://vimeo.com/145127565. Nijs, Marnix de. 2001/2004. “Run Motherfucker Run” (Website). Accessed January 1, 2020. http://www.marnixdenijs.nl/run-motherfucker-run.htm. Nori, Franziska. 2017. “Perception is Reality: On the Construction of Reality and Virtual Worlds.” Exhibition (Frankfurt am Main, Frankfurter Kunstverein, October 7, 2017– January 7, 2018). Accessed January 1, 2020. https://www.fkv.de/en/exhibition/perceptionis-reality-on-the-construction-of-realityand-virtual-worlds/. Ochsner, Beate, and Robert Stock. 2016. Foreword to senseAbility: Mediale Praktiken des Sehens und Hörens, 9–15. Bielefeld: transcript. Rheinberger, Hans-Jörg. 2016. Der Kupferstecher und der Philosoph: Albert Flocon trifft Gaston Bachelard. Zurich, Berlin: diaphanes. Rupert-Kruse, Patrick. 2018. “Technologien der Verkörperung: Realitätsmaschinen und digitale Sinnlichkeit.” In Mediale Räume, edited by Stephan Günzel. DesignWissen 2, 191–206. Berlin: Kadmos. Schmarsow, August. 1896. “Ueber den Werth der Dimensionen im menschlichen Raumgebilde.” Berichte über die Verhandlungen der Königlich Sächsischen Gesellschaft der Wissenschaften zu Leipzig. Philologisch- Historische Classe 48: 44–61. https://doi. org/10.11588/artdok.00001887. Sodhi, Rajinder, Ivan Poupyrev, Matthew Glisson, and Ali Israr. 2013. “AIREAL: Interactive Tactile Experiences in Free Air.” ACM Transactions on Graphics 32, no. 4 (July), 134: 1–10. https://doi. org/10.1145/2461912.2462007. Steinicke, Frank. 2016. Being Really Virtual: Immersive Natives and the Future of Virtual Reality. Cham: Springer. Toast VR. 2016. “Richie’s Plank Experience” (Game Website). Accessed January 1, 2020. https://toast.gg. Vischer, Robert. 1873. Über das optische Formgefühl: Ein Beitrag zur Ästhetik. Leipzig: Hermann Credner. Whitmire, Eric, and Hrvoje Benko, Christian Holz, Eyal Ofek, Mike Sinclair. 2018. “Haptic Revolver: Touch, Shear, Texture, and Shape Rendering on a Reconfigurable Virtual Reality Controller.” In CHI ‘18: Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems. Montréal, April 21–26, Conference Proceedings, 86: 1–12. Wölfflin, Heinrich. 1946. “Prolegomena zu einer Psychologie der Architektur (1886).” In Kleine Schriften (1886–1933), edited by Joseph Gantner, 13–47. Basel: Benno Schwabe.
:::

## Mơ trong Ngôi nhà Phù thuỷ: Một cách tiếp cận bí truyền đối với nghiên cứu game máy tính

*Thomas Hawranke*

Tóm tắt Văn bản dưới đây là bản chép lời rút gọn từ buổi diễn thuyết–trình diễn Dreaming in the Witch House của tôi, xoay quanh truyện ngắn The Dreams in the Witch House do nhà văn Mỹ H. P. Lovecraft sáng tác năm 1932. Bài diễn thuyết tập trung vào chủ đề nghiên cứu, trong đó kiến trúc ngôi nhà phù thuỷ của Lovecraft đóng vai trò chất xúc tác cho nhiều chiến lược khác nhau nhằm tìm ra những điều ẩn giấu và bất ngờ. Bằng cách kết hợp nỗ lực của các nhân vật trong truyện Lovecraft với nhiều hành vi khó lường của người chơi trong trò chơi điện tử, bài diễn thuyết lập luận hướng tới ý niệm về một lối nghiên cứu game máy tính mang tính bí truyền. Trong bối cảnh buổi diễn thuyết, các trích đoạn văn bản của Lovecraft được phát lại dưới dạng âm thanh. Giọng nữ thu âm sẵn vừa đóng vai người kể chuyện, vừa là đối tác đối thoại.

Từ khoá Nghiên cứu nghệ thuật, nghiên cứu game máy tính, không gian game, hành vi chơi, tạo glitch (glitching), H. P. Lovecraft

### Nỗi sợ điều chưa biết

> Chàng đang ở trong thành phố Arkham bất biến, bị ám ảnh bởi những huyền tích, với những mái kiểu gambrel san sát, nghiêng ngả và oằn xuống trên những căn gác mái nơi các phù thuỷ từng ẩn náu khỏi quân lính của Nhà vua vào những ngày tháng xưa cũ tăm tối của Thuộc địa. Cũng chẳng nơi nào trong thành phố ấy thấm đẫm ký ức ghê rợn hơn căn phòng đầu hồi đang dung thân cho chàng—bởi chính ngôi nhà này và căn phòng này xưa kia cũng từng dung thân cho mụ Keziah Mason già nua, kẻ có cuộc đào thoát cuối cùng khỏi nhà tù Salem mà chưa một ai từng lý giải nổi (Lovecraft và Joshi 2004, 300).

Những suy tư sau đây xoay quanh hình học và kiến trúc mà H. P. Lovecraft đã gợi dựng trong truyện ngắn The Dreams in the Witch House viết năm 1932 (2004, 300–34). Ngôi nhà phù thuỷ, với bầu không khí ngột ngạt, những góc xiên lệch, những vùng bất an và an toàn của nó, sẽ đóng vai trò điểm khởi đầu, như một không gian chuyển tiếp của tri thức, một nơi lưu giữ tri thức bị cấm đoán, một địa điểm kích thích những chuyến du hành xuyên không gian và thời gian giấc mơ.

Ngôi nhà phù thuỷ là một phòng thí nghiệm, một căn bếp giả kim nơi nhân vật chính khám phá điều chưa biết. “Cái mới vốn bất định, theo định nghĩa thì không thể dự đoán trước, nên chỉ có thể khơi gợi nó ở một mức độ hạn chế. Cái thực sự mới phải tự xảy ra, và người ta cần tạo lập những điều kiện để nó xảy ra” (tác giả dịch từ tiếng Đức, Rheinberger 2007).^1^

Dẫu vậy, điều chưa biết luôn gắn liền với nỗi sợ hãi. Chúng ta không biết rõ nó, và trái ngược với phòng thí nghiệm khoa học vốn có khả năng kiểm soát và tái lập, những nỗi sợ này chi phối không gian ngôi nhà phù thuỷ cũng như nhận thức cá nhân của chúng ta. “Nỗi sợ khiến tương lai trở nên bất định” (Hull 2006, 12). Tuy nhiên, nó cũng thúc đẩy quá trình nghiên cứu: chúng ta phải nuôi dưỡng lòng can đảm và dám dấn thân để vượt qua nỗi sợ của chính mình mà thám hiểm tình huống ấy.

*Hình 1. Hình ảnh tái hiện ngôi nhà phù thuỷ trong CryEngine Sandbox Editor.*

![](img/cap-50.jpg)

> Gilman không thể nói rõ mình kỳ vọng tìm thấy gì ở đó, nhưng chàng biết mình muốn có mặt trong toà nhà nơi một cơ duyên nào đó đã ít nhiều đột ngột ban cho một bà lão tầm thường của thế kỷ mười bảy cái nhìn thấu suốt vào những tầng sâu toán học có lẽ còn vượt xa cả những đào sâu hiện đại tối tân nhất của Planck, Heisenberg, Einstein và de Sitter (Lovecraft và Joshi 2004, 301).

Ngôi nhà phù thuỷ tồn tại ở ngưỡng cửa của thế kỷ XX, vào thời điểm nhà khoa học người Anh Lord Kelvin tuyên bố rằng trong vật lý học chẳng còn gì để khám phá nữa (Paul Davies, Superstring: A Theory of Everything?, 1988, trích trong Ingwersen 2014, 46). Tâm thế chắc chắn tuyệt đối này—cảm giác như đã thấu tỏ hoàn toàn một ngành học hay cả thế giới—bắt nguồn từ một thời đại mà mọi thứ đang biến chuyển tận gốc rễ, đặc biệt trong khoa học tự nhiên. Thuyết tương đối của Albert Einstein đã mở rộng không gian Descartes thêm một chiều thứ tư. Độ cong của không gian thông qua không-thời gian đã đoạn tuyệt triệt để với hình học Euclid. Đồng thời, các nhà toán học khác cũng đưa ra những mô hình phản biện lại các học thuyết đã định hình: hình học hyperbol của János Bolyai, hay hình học vi phân của Nicolai Lobachevsky và Bernhard Riemann đã cung cấp bằng chứng bác bỏ những khẳng định lâu đời của Euclid. Những phát kiến khoa học này khiến lĩnh vực toán học phân nhánh thành hai con đường: một con đường quen thuộc với vô số lời giải thích sẵn có, và con đường kia mở ra cánh cổng dẫn vào điều chưa biết, một địa hạt còn chưa được nghiên cứu. Trên con đường thứ hai ấy, chúng ta không phải đang ở điểm cuối mà chỉ mới ở vạch xuất phát của hành trình.

Đối với người ngoại đạo, những ý niệm đa dạng về không-thời gian có thể tỏ ra khó nắm bắt, bởi ngôn ngữ khoa học vốn ưu ái những người trong cuộc. Vấn đề diễn ngôn này càng làm giới khoa học trở nên xa cách với đời sống thường nhật. Những phát hiện hay phương pháp mới—vốn đã có vẻ kỳ lạ ngay cả với các nhà nghiên cứu khác—lại càng bị thần bí hoá trong nhận thức của công chúng ngoài giới khoa học. Toán học, hay ít nhất là địa hạt nghiên cứu của nó, đặt nghi vấn vào chính những nền tảng tồn tại của chúng ta. Đó là một nỗi kinh hoàng hiện diện khắp nơi, không bị ràng buộc bởi bất kỳ chiều kích nào mà ngược lại, du hành xuyên qua chúng cho đến khi cuối cùng gõ cửa ngôi nhà phù thuỷ của chúng ta.

“Theo lô-gic này, cảm giác kinh hoàng trải qua trước cái dị dạng, cái vô tận hay cái siêu nhiên bắt nguồn từ một cuộc khủng hoảng nhận thức luận, một sự bất lực trong việc tạo nghĩa” (Ingwersen 2014, 46). Bởi vậy, ngôi nhà phù thuỷ đứng ở ngưỡng cửa dẫn tới một điều gì đó khác biệt, một nơi chốn ngưỡng (liminal) nơi các đường song song của những không gian và thời gian khác nhau gặp gỡ. Điều chưa biết và cái mới vẫy gọi chúng ta và đòi hỏi được khám phá—bất kể cái giá phải trả cao đến đâu. Giờ đây, chúng ta bước vào ngôi nhà phù thuỷ, cảm nhận trạng thái kiến trúc của nó, những góc cạnh và xó xỉnh, tiếng ván sàn kẽo kẹt, cùng những gì ẩn giấu, bí mật và chưa biết đang trú ngụ bên trong.

> Căn phòng của Gilman có kích thước khá rộng nhưng mang hình dáng bất cân xứng kỳ quặc; bức tường phía bắc nghiêng rõ rệt vào trong từ đầu ngoài vào đầu trong, trong khi trần nhà thấp cũng dốc nhẹ xuống theo cùng hướng đó. Ngoại trừ một hang chuột lộ rõ và dấu vết của vài hang khác đã bị bịt kín, không hề có lối vào—cũng chẳng có dấu hiệu nào của một lối vào trước kia—dẫn tới khoảng không ắt phải tồn tại giữa bức tường nghiêng ấy và bức tường thẳng bên ngoài ở mặt bắc ngôi nhà, dù nhìn từ bên ngoài vẫn thấy chỗ một khung cửa sổ đã bị đóng ván bịt kín từ một thuở rất xa xưa (Lovecraft và Joshi 2004, 302).

### Ngôi nhà phù thuỷ

Trong Dreams in the Witch House của Lovecraft, chính toà nhà được lấy làm nhan đề truyện đóng vai trò chất xúc tác cho tri thức. Ngôi nhà phù thuỷ đẩy nhân vật chính Gilman vào trạng thái mê sảng. Trong những ảo ảnh lên cơn sốt, chàng mơ thấy mình lạc vào xứ sở giấc mơ (dreamlands), một nơi chỉ có thể bước vào thông qua giấc mơ vì nó tách biệt khỏi thế giới của chúng ta. Cũng như trong các truyện trước đó của Lovecraft, chính năng lực này cho phép các nhân vật của ông du hành xuyên không gian và thời gian. Ngôi nhà phù thuỷ và căn phòng học của Gilman cất giữ những tri thức không thể hình dung nổi, nhưng hào quang tăm tối của kiến trúc cũng gây ra tác động đe doạ lên tâm trí chàng. Chính trong trạng thái mong manh ấy, Gilman bắt đầu mơ. Nỗi sợ của chàng chỉ chịu thua trước thôi thúc khôn nguôi hướng tới tri thức.

*Hình 2. Đầu hồi của ngôi nhà phù thuỷ.*

![](img/cap-51.jpg)

Ngôi nhà phù thuỷ là một địa hạt bất an. Nếu mái ấm vốn dĩ phải mang lại sự chở che, thì ngôi nhà phù thuỷ lại hiện lên như một mối đe doạ thường trực đối với nhân vật chính. Các nhân vật của Lovecraft không tìm thấy lối tiếp cận điều chưa biết trong sự tiện nghi và an toàn, mà trong trạng thái bất định triền miên giữa thức và mơ, giữa tồn tại và hư vô, giữa lý trí và điên loạn. Sự bất định này được truyền sang người đọc thông qua chính ngôn ngữ được sử dụng. Nhà toán học Thomas Hull mô tả điều đó như sau: “Nỗi kinh hoàng vũ trụ của Lovecraft vì thế đạt được nhờ những thủ pháp mà ông hy vọng sẽ mang lại cảm giác hoàn toàn xa lạ và bất khả tri cho người đọc. Tâm trạng này được chủ đích kiến tạo trong một lãnh địa lạ lẫm và bất an […]” (Hull 2006, 10).

Hành trình tìm kiếm tri thức của nhân vật chính—được miêu tả trong truyện như niềm thôi thúc hướng tới các vì sao, như bước tiến điên cuồng hay sự vượt qua nỗi sợ của chính mình—được đặt song hành với tiến trình khám phá cốt truyện của người đọc. Cuộc truy tầm cái mới, truy tầm một địa hình mới, một nền toán học mới, một chân lý tối hậu hay điểm tận cùng của lịch sử, và đôi khi cả sự minh mẫn của chính tâm trí mình, chính là động lực phía sau các truyện ngắn của Lovecraft.

Nhà sử học khoa học Hans-Jörg Rheinberger mô tả hai cách thức—ngoại truyền và bí truyền—mà nghệ sĩ làm việc trong không gian khép kín của phòng thí nghiệm khoa học. Cách tiếp cận ngoại truyền trong ngữ cảnh này đề cập đến việc nghệ sĩ chiếm dụng các vật liệu sẵn có trong phòng thí nghiệm, chẳng hạn như hình ảnh, âm thanh, vật thể, v.v. Trong tình huống này, các nhà khoa học chỉ còn là khán giả thuần tuý—không hề có sự trao đổi nhận thức luận hay mỹ học nào giữa nghệ thuật và khoa học. Ngược lại, cách tiếp cận bí truyền nỗ lực chắt lọc các hiệu ứng từ chính vật liệu hiện hữu. Do đó, nghệ sĩ và nhà khoa học cùng nhau thiết kế và xây dựng các bố cục thí nghiệm để vượt qua sức kháng cự của vật liệu. Họ kiến tạo những tình huống mà từ đó một điều gì đó mới mẻ có thể nảy sinh, trong đó cái mới không thể lường trước—và vì thế chạm tới điều chưa biết qua một tiến trình tựa như giấc mơ (Rheinberger 2015, 311–14).

Trong cách tiếp cận nghiên cứu bí truyền của mình, Gilman tìm cách vượt qua sức kháng cự của kiến trúc và hào quang tăm tối của nó. Gilman tìm kiếm một điều gì đó mà không hề biết nó là gì. Chàng phơi mình ra trước ảnh hưởng của ngôi nhà phù thuỷ. Ánh nhìn kiên định và bền bỉ của Gilman hướng vào từng ngóc ngách bên trong nội thất cuối cùng đã hé lộ bước chuyển tới một sự thấu thị sâu xa.

> Thời gian dần trôi, sự đắm chìm của chàng vào bức tường và trần nhà bất cân xứng trong phòng ngày càng tăng lên; bởi chàng bắt đầu đọc ra ở những góc cạnh kỳ quặc ấy một ý nghĩa toán học dường như hé mở những manh mối mơ hồ về mục đích của chúng. Chàng ngẫm nghĩ, mụ Keziah già nua hẳn có những lý do cực kỳ xác đáng khi sống trong một căn phòng đầy những góc kỳ lạ; chẳng phải chính nhờ một vài góc nhất định mà mụ từng tuyên bố đã bước ra khỏi ranh giới của thế giới không gian mà chúng ta biết hay sao? Mối quan tâm của chàng dần chuyển hướng khỏi những khoảng không sâu thẳm chưa ai dò thấu phía sau những bề mặt nghiêng lệch ấy […] (Lovecraft và Joshi 2004, 303).

Trong The Poetics of Space, triết gia người Pháp Gaston Bachelard dành trọn một chương cho góc nhà. Ông viết:

> [M]ọi góc trong một ngôi nhà, mọi góc cạnh trong một căn phòng, mọi tấc không gian biệt lập nơi ta thích ẩn mình hay thu về với chính mình, đều là biểu tượng của sự cô độc đối với trí tưởng tượng; nghĩa là nó chính là mầm mống của một căn phòng, hay của một ngôi nhà. […] một góc “được sống trong đó” có xu hướng khước từ và kìm giữ, thậm chí che giấu sự sống. Góc ấy trở thành sự phủ định Vũ trụ. Trong góc riêng của mình, người ta không tự nói chuyện với chính mình. Khi hồi tưởng những giờ phút ta đã trải qua trong những góc riêng ấy, trước hết hãy nhớ về sự im lặng, sự im lặng của những suy nghĩ trong ta. Đã vậy, cớ sao lại đi mô tả hình học của một nỗi cô độc nghèo nàn đến thế? (Bachelard 1994, 136–37).

Trái ngược với mô tả của Bachelard, góc phòng học trong ngôi nhà phù thuỷ trở thành tâm điểm cho sự suy tưởng của Gilman về những hình học nghịch đảo, và theo đó là thuyết tương đối, khoa học cùng huyền học đang lồng ghép bên trong. Trong các truyện ngắn trước đó của Lovecraft, những hình khối hình học này đã sống dậy và đóng vai trò phương tiện chuyên chở tính bất định và tính bất khả hình dung. Những góc nhà của Lovecraft thôi miên và nuốt chửng người nhìn. Tiếp nối Bachelard, những góc nhà ấy trở thành một thứ gì đó hữu hình, chạm vào được.

*Hình 3. Cận cảnh góc đầu hồi.*

![](img/cap-52.jpg)

> Cơn sốt não nhẹ cùng những giấc mơ bắt đầu vào đầu tháng Hai. Rõ ràng từ một dạo trước đó, những góc kỳ lạ trong căn phòng của Gilman đã gây ra một tác động lạ lùng, gần như thôi miên lên chàng; và khi mùa đông ảm đạm càng lấn sâu, chàng nhận thấy mình cứ nhìn chằm chằm ngày càng chăm chú hơn vào cái góc nơi trần nhà dốc xuống gặp bức tường nghiêng vào trong (Lovecraft và Joshi 2004, 303).

Những góc của ngôi nhà phù thuỷ nối liền các lằn ranh mong manh giữa thế giới ta biết và điều chưa biết. Để vượt qua tính vật chất của nó ở phía bên này, cần tới những kỹ thuật mơ. Thôi thúc của Gilman muốn đi vào trong góc ấy—nói cách khác, tạo ra một bước chuyển siêu việt bằng cách tập trung vào các hình khối hình học—được kể lại qua những mảnh rời. Thực tế, bản thân Gilman cũng không thể chắc chắn liệu mình đã bước vào góc đó rồi mà chỉ không còn nhớ trải nghiệm ấy hay chưa. Nếu các nhân vật của Lovecraft vượt qua ngưỡng cửa này, những chiều kích mới sẽ tự hé lộ. Tuy nhiên, thường chẳng rõ làm sao họ có thể rời khỏi những góc ấy một lần nữa, như Bachelard viết: “Nhưng có những góc mà người ta không thể thoát ra được” (1994, 144).

*Hình 4. Ngoại thất ngôi nhà phù thuỷ.*

![](img/cap-53.jpg)

### Xứ sở giấc mơ

“Từ sâu thẳm góc phòng của mình, kẻ mộng mơ nhìn thấy một ngôi nhà cũ hơn, một ngôi nhà ở một vùng đất khác, qua đó tạo nên một sự tổng hợp giữa ngôi nhà thời thơ ấu và ngôi nhà trong mơ” (Bachelard 1994, 142). Hình học của ngôi nhà phù thuỷ trở thành một tác nhân đầy quyền năng trong câu chuyện khi nó khơi gợi cảm giác sốt mê man trong cơ thể Gilman và kích thích những giấc mơ của anh. Trong các câu chuyện của Lovecraft, các nhân vật chuyển tâm trí của họ vào những cơ thể xa lạ của những sinh vật phi nhân loại. Sự tan rã của chính cơ thể mình trong những giấc mơ sốt mê man giúp vượt qua ranh giới giữa các chiều không gian và các cơ thể, mở ra một trải nghiệm mang tính xa lạ hoá.

> Những giấc mơ của Gilman chủ yếu gồm những cú lao xuống các vực thẳm vô tận của thứ ánh sáng chạng vạng mang màu sắc không thể lý giải và âm thanh hỗn loạn đến khó hiểu; những vực thẳm mà các đặc tính vật chất và trọng lực của chúng, cũng như mối liên hệ của chúng với bản thể của chính anh, anh thậm chí không thể bắt đầu giải thích nổi. Anh không đi bộ hay leo trèo, không bay hay bơi, không bò hay trườn; ấy vậy mà luôn trải nghiệm một phương thức chuyển động nửa tự nguyện nửa ngoài ý muốn. Về tình trạng của chính mình, anh không thể phán đoán rõ ràng, vì tầm nhìn về cánh tay, đôi chân và thân mình dường như luôn bị cắt đứt bởi một sự xáo trộn kỳ quặc nào đó về phối cảnh; nhưng anh cảm thấy rằng cấu trúc vật lý và các năng lực của mình bằng cách nào đó đã được biến đổi kỳ diệu và phóng chiếu một cách xiên lệch—dù không phải là không có một mối liên hệ quái dị nào đó với tỷ lệ và đặc tính bình thường của anh (Lovecraft và Joshi 2004, 304).

Trong các tự sự của Lovecraft, chỉ có việc mơ mới có thể dẫn đến sự thấu hiểu về hình học phi Euclid. Bản thân việc mơ trở thành một môn khoa học, sự chuyển đổi giữa trạng thái thức và ngủ hoà quyện thành một mối cộng sinh có phương pháp giúp việc du hành thực sự xuyên không gian và thời gian trở nên khả thi. Các nhân vật du hành đến những nơi xa xôi để thu nhận tri thức và từ đó hiểu rõ hơn về thế giới nơi họ xuất thân. Họ thực hiện những chuyến khảo sát từ các góc tường của ngôi nhà phù thuỷ, đến những đỉnh núi phủ tuyết của dãy núi điên loạn, và xuống tận đáy biển sâu trong thành phố xác chết ác mộng R’lyeh. Trong một chuyến thám hiểm trong mơ, Gilman nhìn thấy một cảnh quan rừng rậm rộng lớn sau khi bước vào. Bản thân anh đang đứng trên đỉnh một toà nhà. Mọi thứ anh thấy và nghe đều xa lạ, với ba mặt trời toả sáng trên đầu.

> Khi Gilman đứng dậy, những viên gạch lát terasa nóng rát dưới bàn chân trần của anh. Anh hoàn toàn đơn độc, và hành động đầu tiên của anh là bước tới lan can và nhìn xuống một cách chóng mặt vào thành phố Cyclopean vô tận cách gần hai nghìn feet bên dưới. Khi lắng nghe, anh nghĩ có một sự hỗn loạn có nhịp điệu của những tiếng sáo âm nhạc mơ hồ trải rộng trên nhiều âm vực vọng lên từ những con phố hẹp bên dưới, và anh ước mình có thể nhận ra cư dân của nơi này. Cảnh tượng ấy khiến anh choáng váng sau một lúc, đến nỗi anh hẳn đã ngã xuống mặt đường nếu không theo bản năng bám lấy lan can bóng loáng. Bàn tay phải của anh đặt lên một trong những bức tượng nhỏ nhô ra, cú chạm dường như giúp anh đứng vững lại đôi chút. Tuy nhiên, lực đó là quá mạnh đối với sự tinh xảo kỳ lạ của phần kim loại, và bức tượng nhỏ đầy gai nhọn gãy rời dưới nắm tay anh. Vẫn còn nửa mê nửa tỉnh, anh tiếp tục nắm chặt nó trong khi tay kia bám vào một khoảng trống trên thanh vịn nhẵn bóng (Lovecraft và Joshi 2004, 314).

Giấc mơ kết thúc đột ngột, và Gilman thấy mình đầm đìa mồ hôi trên giường trở lại trong ngôi nhà phù thuỷ. Một thời gian sau, anh tìm thấy bức tượng nhỏ nói trên dưới gầm giường. Nó cũng đã sống sót sau cuộc hành trình xuyên không gian và thời gian. Gilman trình bày hiện vật này cho cộng đồng khoa học nhưng họ không thể tìm ra câu trả lời cho những thắc mắc của anh. Chỉ có kẻ mộng mơ mới biết về nguồn gốc của nó, nền khoa học truyền thống với những quy trình đã được thiết lập và các phương pháp tĩnh tại không thể đưa ra bất kỳ câu trả lời nào. Những chuyến du hành qua các vùng đất mộng là những cuộc thám hiểm vào cõi chưa biết. Chúng là những chuyến thực địa đến những hành tinh xa xôi, vào những chiều không gian khác hoặc vào những dòng thời gian thay thế của hành tinh chúng ta. Trong những cuộc thám hiểm này, chúng ta bắt gặp những mảnh vỡ kỳ lạ của sự bất quen thuộc. Chúng ta phải gạt bỏ những gì quen thuộc. Chỉ bằng cách đi theo những ấn tượng và trực giác của mình, chúng ta mới có thể khám phá ra cái mới, từng bước một.

*Hình 5. Ảnh chụp từ bên dưới bản đồ trong Grand Theft Auto V (OoB 2018, Thomas Hawranke).*

![](img/cap-54.jpg)

### Các lối thoát của ngôi nhà phù thuỷ như một hành vi chơi vượt rào

Chúng ta phải xây dựng những ngôi nhà phù thuỷ của riêng mình như những biện pháp dự phòng để triệu hồi những sự kiện không thể lường trước, như những cỗ máy tạo ra sự bất ngờ và những cỗ máy sản sinh tương lai: “Mỗi nghệ sĩ làm việc trong bóng tối và chỉ được dẫn lối bởi các đường hầm và giếng mỏ của những tác phẩm đi trước, lần theo một mạch quặng với hy vọng khám phá ra một mỏ vàng. Tuy nhiên, đồng thời, anh ta phải lo sợ rằng mạch quặng đó có thể đã cạn kiệt vào ngày mai” (tác giả dịch từ tiếng Đức, Rheinberger 2007).^2^ Do đó, nghiên cứu bí truyền có lẽ có thể vươn tới tương lai bằng cách phớt lờ những đường hầm và giếng mỏ có sẵn của các tác phẩm đi trước, thay vào đó khai phá những lối đi mới bên trong khu mỏ của chính chúng ta. Vấn đề không nằm ở việc đi theo những lối mòn của quá khứ mà là bước vào quá khứ thông qua các góc tường của những ngôi nhà phù thuỷ của chúng ta và khám phá những lối thoát mới hướng tới hiện tại và tương lai.

Tại thời điểm này, tôi muốn đề xướng ý tưởng về nghiên cứu bí truyền cho lĩnh vực trò chơi điện tử. Chúng ta nên tạo ra những ngôi nhà phù thuỷ của riêng mình bên trong các không gian game, thiền định trong những góc khuất của kiến trúc của chúng và dạo bước qua các cảnh quan của chúng một cách không mục đích. Giờ đây, để minh hoạ rõ hơn cho các ý tưởng của mình, tôi muốn phác thảo ba lối thoát khả dĩ của ngôi nhà phù thuỷ làm ví dụ.

#### Chứng quên (Amnesia)

Một trong những lối thoát này đưa chúng ta vào những chuyến thám hiểm mà trong đó ta không đi theo cốt truyện của game, cũng không khuất phục trước các bầu không khí và hiệu ứng mang tính đắm chìm của thế giới game. Game máy tính cố gắng lôi kéo chúng ta vào những sự kiện được thiết kế sẵn, khiến ta phải quan tâm đến các vật thể, con người, kiến trúc và cảnh quan. Nhưng chúng ta không nên quan tâm. Thay vào đó, sự nghiêm túc thiêng liêng của sự chơi (xem Huizinga 1980, 20) được thay thế bằng sự thôi thúc không thể kìm nén để tìm kiếm điều gì đó mới mẻ, để gợi lên những thứ chưa người chơi nào từng thấy trước đây. Khát khao hướng tới cái chưa biết, sự thôi thúc khám phá, tạo ra một động lực kéo chúng ta vào những con đường chưa được trải nhựa, dẫn ta ra vùng ngoại vi và cho phép ta ngắm nhìn những cảnh quan xa xôi và dang dở của mọi thế giới game.^3^

Một cảnh quan không có nội dung. Chúng ta bay xuyên qua các tay cầm điều khiển, các chữ thập toạ độ, các vật thể giữ chỗ, các hộp kích hoạt, các bộ kiểm tra va chạm, và bay bên trên mạng lưới của kiến trúc level. Trong thế giới này, mọi kết nối tới nội dung của nó đã bị cắt đứt. Nơi từng có cây cối và thực vật đứng đó, giờ đây chỉ còn thấy những khối cầu màu trắng. Tính vật chất của thế giới đã bị thay thế bởi yêu cầu phải thay thế chính nó. Cảnh quan này bị tách rời khỏi các liên kết cơ sở dữ liệu của nó, khỏi các vật thể, kịch bản mã lệnh và vân bề mặt. Trong sự vắng mặt này, những thứ từng bị che khuất nhưng dù sao vẫn là các thành phần thiết yếu của nó lại hiện ra. Theo cách đó, cấu trúc của thế giới game được giải phóng khỏi các ranh giới mang tính trò chơi của nó, khỏi hệ thống ký hiệu bị chi phối bởi gameplay. Thông qua góc nhìn thay thế này về cái quen thuộc, chúng ta tìm thấy những điều mới mẻ, những điểm khởi đầu mới và những góc độ mới để lạc lối vào đó.

#### Những cuộc thiền định (Meditations)

Áp dụng lối thoát thứ hai, chúng ta tập trung vào các hình khối, các góc cạnh và tốc độ của chính mình. Nhịp đập của cỗ máy tạo nên tiết tấu. Nếu ta va chạm vào các góc của đa giác với một nhịp độ lệch pha, ta sẽ thành công trong việc thực hiện bước chuyển tiếp. Ta nhìn thấy thế giới từ bên ngoài, từ góc nhìn của nhà thiết kế. Chỉ với một bước chân, ta xuyên qua những bức tường, ngọn núi và sàn nhà, lơ lửng trên không trung hoặc đứng trên một địa hình không có vân bề mặt. Ta bước đi dọc theo mặt dưới của thế giới hoặc nhìn vào khoảng không vô định. Việc bước vào những góc cạnh này khiến chúng trở nên có thể trải nghiệm được. Ta tận dụng điều đó làm lợi thế, ta rút ngắn, ta bỏ qua, ta gây ra những sai sót.

*Hình 6. Kiến trúc level, nơi liên kết với lớp nội dung bị xoá bỏ (The grid, the lib and the best of all possible worlds 2019, Thomas Hawranke).*

![](img/cap-55.jpg)

> Những vực thẳm chẳng hề trống rỗng chút nào, mà chật kín những khối vật chất mang sắc màu xa lạ với những góc cạnh không thể tả xiết, một số trong đó trông có vẻ hữu cơ trong khi số khác lại có vẻ vô cơ. Một vài vật thể hữu cơ có xu hướng đánh thức những ký ức mơ hồ sâu thẳm trong tâm trí anh, mặc dù anh không thể hình thành bất kỳ ý niệm tỉnh táo nào về việc chúng đang nhại lại hay gợi nhớ đến điều gì. Trong những giấc mơ sau đó, anh bắt đầu phân biệt được các hạng mục riêng biệt mà các vật thể hữu cơ dường như được phân chia vào, và mỗi hạng mục dường như liên quan đến một kiểu mẫu hành vi và động cơ cơ bản hoàn toàn khác biệt. Trong số các hạng mục này, một hạng mục dường như bao gồm những vật thể có chuyển động ít phi lý và ít lạc lõng hơn một chút so với các thành viên của những hạng mục khác (Lovecraft và Joshi 2004, 304).

*Hình 7. Không gian ngoài ranh giới trong Grand Theft Auto V (OoB 2018, Thomas Hawranke).*

![](img/cap-56.jpg)

#### Nhảy đầu hồi (Gable Jumping)

Để bước vào các góc tường của ngôi nhà phù thuỷ của chúng ta, ta phải phát triển những hình thức thực hành không gian thay thế trong game máy tính. Đây có thể là lối thoát thứ ba. Đôi khi đó là con đường trực tiếp, đôi khi là một chuyển động giật lùi. Những hành động như Strafe-jumping hay Accelerated Backhopping triệt tiêu vật lý của game và cho phép ta khám phá ranh giới của cơ chế game và thế giới game:^4^

> Accelerated Back Hopping (viết tắt là ABH) là một glitch (lỗi hiển thị), và nó là phương thức di chuyển chính trong các game sử dụng OrangeBox Engine. […] Khi tốc độ của bạn vượt quá giới hạn, theo mặc định game giả định rằng bạn luôn di chuyển về phía trước nên game sẽ tăng tốc bạn về phía sau để giảm tốc độ xuống mức ngưỡng. Tuy nhiên, nếu bạn đang di chuyển lùi khi game giới hạn tốc độ của bạn, game sẽ cố gắng làm bạn chậm lại bằng cách cộng thêm tốc độ lùi,

*Hình 8. Giải thích về Strafe-jumping như một phần của chuyển động Accelerated Backhopping (ảnh chụp màn hình của tác giả, Matt's Ramblings 2018).*

![](img/cap-57.jpg)

> kết quả là làm tăng tốc cho bạn. […] Lượng tốc độ lùi mà game áp dụng lên bạn dựa trên tốc độ của bạn khi bạn nhảy, vì vậy bạn đi càng nhanh, bạn sẽ nhận được càng nhiều tốc độ. […] Nhảy về phía trước, quay người lại trên không và nhảy ngay khi bạn tiếp đất. Khuyến nghị không giữ phím S hoặc W (hoặc các phím tương ứng để tiến và lùi) trong khi thực hiện ABH. Việc gán lệnh +jump vào con lăn chuột hoặc sử dụng một đoạn mã nhảy được khuyến nghị vì nó giúp việc căn thời điểm nhảy dễ dàng hơn nhiều (Source Runs Team 2018).

### Nghiên cứu game máy tính bí truyền

Người ta có thể hiểu nghiên cứu game máy tính bí truyền như một cách tiếp cận tương tự với cuộc nghiên cứu của các nhân vật trong truyện Lovecraft: Để tìm thấy điều gì đó mới mẻ, chúng ta phải tạo ra một môi trường xung quanh xa lạ và bất định, đánh đổi sự thoải mái của ngôi nhà mình lấy những góc cạnh đầy đe doạ của đầu hồi ngôi nhà phù thuỷ. Trong trạng thái lo âu bồn chồn này, suy nghĩ của ta sẽ không nghỉ ngơi mà cộng hưởng một cách sốt sắng với các yếu tố của thế giới game. Trong trạng thái chuyển động vĩnh cửu này, những điều không thể tưởng tượng và không thể gọi tên hy vọng sẽ trồi lên từ chiều sâu. Nghiên cứu game máy tính bí truyền không thể bị gò bó bởi các quy chuẩn và quy định, nó phải hoang dã, tự do và sử dụng mọi nguồn lực mà người ta có thể tìm thấy. Ngay từ năm

*Hình 9. Glitch (lỗi hiển thị) cảnh quan, sau khi can thiệp vào dữ liệu của CryEngine.*

![](img/cap-58.jpg)

2003, Espen Aarseth đã tuyên bố ý tưởng sử dụng mọi thứ chúng ta có thể tìm thấy trong nghiên cứu trò chơi điện tử (2003, 7). Theo ông, điều đó có thể tạo ra tri thức ở những nơi không ai khác dám nhìn vào. Tiềm năng không nằm ở nghiên cứu có kỷ luật, như việc áp dụng các phương pháp và quy tắc, mà trích lời Hito Steyerl, nằm ở sự bất tuân nhận thức luận và nghiên cứu vô kỷ luật (2010). Do đó, tôi đề xuất rằng tất cả chúng ta nên thực hiện những chuyến khảo sát vào cõi chưa biết, vào các góc cạnh và kiến trúc của thế giới game—vào những hình học đảo ngược của chính những ngôi nhà phù thuỷ của chúng ta—và bước vào, nán lại, thiền định, trải nghiệm, tích luỹ và chiêm nghiệm.

**Chú thích**

1. “[…] cái gì thực sự mới, theo định nghĩa là không thể lường trước được, do đó nó cũng chỉ có thể được tạo ra ở mức độ hạn chế. Cái gì thực sự mới thì phải tự xuất hiện, và người ta phải tạo ra các điều kiện để nó có thể tự xuất hiện” (Rheinberger 2007).

2. “Mỗi nghệ sĩ làm việc trong bóng tối và chỉ được dẫn lối bởi các đường hầm và giếng mỏ của những tác phẩm đi trước, trong khi anh ta lần theo một mạch quặng với hy vọng chạm tới một mỏ vàng. Tuy nhiên, đồng thời anh ta phải lo sợ rằng mạch quặng đó có thể đã cạn kiệt vào ngày mai” (Rheinberger 2007).

3. Về cấu tạo cấu trúc của thế giới game và ý tưởng điều nhịp bằng tầm nhìn, xem thêm chương của Bonner trong tập sách này.

4. Strafe-jumping và Accelerated Backhopping là những thực hành không gian cụ thể do người chơi phát triển, sử dụng các sai sót trong phép tính vật lý của trò chơi điện tử để giành lợi thế.

**Tài liệu tham khảo**

*Nguồn hình*

::: {.biblio}
Fig. 1–4: Screenshot and content by the author, 2019.
:::

::: {.biblio}
Fig. 5: OoB (Thomas Hawranke 2018).
:::

::: {.biblio}
Fig. 6: The grid, the lib and the best of all possible worlds (Thomas Hawranke 2019).
:::

::: {.biblio}
Fig. 7: OoB (Thomas Hawranke 2018).
:::

::: {.biblio}
Fig. 8: Matt’s Ramblings. 2018. “Strafe-Jumping Physics Explained.” In youtube.com, February 28. Accessed October 10, 2019. https://www.youtube.com/watch?v=rTsXO6Zicls.
:::

::: {.biblio}
Fig. 9: Screenshot by the author, 2019.
:::

*Tác phẩm nghệ thuật*

::: {.biblio}
OoB (Thomas Hawranke 2018). Accessed January 28, 2019. http://thomashawranke.com/OOB.html.
:::

::: {.biblio}
The grid, the lib and the best of all possible worlds (Thomas Hawranke 2019). Accessed January 28, 2019. https://vimeo.com/321028672.
:::

*Danh mục game*

::: {.biblio}
CryEngine (CryTek 2013–19).
:::

::: {.biblio}
Grand Theft Auto V (Rockstar North, Rockstar Games 2015).
:::

*Tài liệu*

::: {.biblio}
Aarseth, Espen. 2003. “Playing research: Methodological approaches to game analysis.” In Proceedings of DAC 2003, Melbourne, August 28–29, Conference Proceedings. Accessed March 05, 2019. http://www.bendevane.com/VTA2012/herrstubbz/wp-content/uploads/2012/01/02.GameApproaches2.pdf.
:::

::: {.biblio}
Bachelard, Gaston. 1994. The Poetics of Space. Boston: Beacon Press.
:::

::: {.biblio}
Huizinga, Johan. 1980. Homo Ludens: A Study of the Play-Element in Culture. Reprint. International Library of Sociology. Kettering, London: Routledge & Kegan Paul.
:::

::: {.biblio}
Hull, Thomas. 2006. “H. P. Lovecraft: A Horror in Higher Dimensions.” Math Horizons 13 (3): 10–12.
:::

::: {.biblio}
Ingwersen, Moritz. 2014. “Monstrous Geometries in the Fiction of H. P. Lovecraft.” In Places of Monstrosity, edited by Craig Douglas and Rosalea Monacella, 45–55. Oxford: Interdisciplinary Press.
:::

::: {.biblio}
Lovecraft, Howard Phillips, and Sunand T. Joshi, eds. 2004. The Dreams in the Witch House and Other Weird Stories (Kindle Edition). Penguin classics. New York, NY: Penguin Books.
:::

::: {.biblio}
Matt’s Ramblings. 2018. “Strafe-Jumping Physics Explained.” YouTube video, 4:20, February 28. Accessed October 10, 2019. https://www.youtube.com/watch?v= rTsXO6Zicls.
:::

::: {.biblio}
Rheinberger, Hans-Jörg. 2007. “Man weiss nicht genau, was man nicht weiss: Über die Kunst, das Unbekannte zu erforschen.” Neue Züricher Zeitung, May 5, accessed September 20, 2019. http://www.nzz.ch/articleELG88-1.354487.
:::

::: {.biblio}
———. 2015. “Das Labor.” In Künstlerische Forschung: Ein Handbuch, edited by Jens Badura, 311–14. Zürich, Berlin: Diaphanes.
:::

::: {.biblio}
Source Runs Team. 2018. “Accelerated Back Hopping.” Accessed March 10, 2019. https://wiki.sourceruns.org/wiki/Accelerated\_Back\_Hopping.
:::

::: {.biblio}
Steyerl, Hito. 2010. “Ästhetik des Widerstands? Künstlerische Forschung als Disziplin und Konflikt.” Accessed March 05, 2019. https://transversal.at/transversal/0311/steyerl/de.
:::

## Các tác giả

Hans-Joachim Backe tốt nghiệp Thạc sĩ Văn học so sánh, Văn học Anh và Mỹ, đồng thời nhận bằng Tiến sĩ Văn học so sánh tại Đại học Saarland, Saarbrücken, Đức. Đề tài luận án tiến sĩ của ông là “Structures and Functions of Narrative in Computer Games”. Hiện ông là Phó Giáo sư tại Center for Computer Games Research thuộc IT University, Copenhagen. Từ năm 2008 đến 2013, ông là Trợ lý Giáo sư (*Wissenschaftlicher Mitarbeiter*) tại Khoa Văn học so sánh, Đại học Ruhr, Bochum. Trước đó, ông giảng dạy tại Đại học Saarland. Ông là đồng chủ nhân Giải thưởng Tưởng niệm Anna Balakian năm 2010 của International Comparative Literature Association (ICLA). Ông từng giữ chức chủ tịch ICLA Research Committee on Comparative Literature in the Digital Age và là thành viên của cả German Association for Comic Studies (ComFor e.V.) lẫn Nhóm nghiên cứu về Truyện tranh thuộc German Association for Media Studies. Bên cạnh nghiên cứu truyền thông so sánh với trọng tâm là nghiên cứu game và nghiên cứu truyện tranh, các hướng nghiên cứu của ông còn bao gồm lý thuyết văn học và văn học từ thế kỷ 19 đến thế kỷ 21.

Benjamin Beil tốt nghiệp ngành nghiên cứu truyền thông tại Đại học Siegen. Năm 2009, ông nhận bằng tiến sĩ với đề tài “First Person Perspectives – Point of View and Character-Centered Narrative Forms in Film and Video Games”. Ông là Giáo sư Nghiên cứu Truyền thông và Văn hoá Số tại Khoa Văn hoá Truyền thông và Sân khấu, Đại học Cologne, Đức. Từ năm 2011 đến 2012, ông là trợ lý nghiên cứu trong dự án “The Television Series as Reflection and Projection of Media Change” do German Research Foundation (DFG) tài trợ. Từ năm 2010 đến 2011, ông là nghiên cứu sinh sau tiến sĩ của Fritz Thyssen Foundation với dự án “Avatar Images – Avatar as Image. On the Pictoriality of Contemporary Video Games”. Từ năm 2008 đến 2010, ông tham gia dự án “Virtualization of Sculpture: Reconstruction, Presentation, Installation” (DFG, Đại học Siegen). Các hướng nghiên cứu của ông bao gồm nghiên cứu game, tính liên phương tiện và xuyên phương tiện, phim truyền hình nhiều tập và các nền văn hoá tham gia.

Marc Bonner tốt nghiệp ngành lịch sử nghệ thuật, lịch sử cận hiện đại và khoa học thông tin tại Đại học Saarland. Năm 2013, ông nhận bằng tiến sĩ với đề tài “Architecture of Distant Worlds – Santiago Calatrava’s Sculptural Understanding of Architecture and the Graphic Quality of his Buildings and Interdependency with Advertising, Film, Music, Computer Games and Fashion”. Hiện ông đang chủ trì dự án nghiên cứu kéo dài năm năm với đề tài “Open World Structures: Architecture, City- and Natural Landscape as well as Eco-Critical Implications in Computer Games” do German Research Foundation (DFG) tài trợ, kết thúc vào năm 2022. Từ năm 2013 đến 2017, ông là giảng viên tại Khoa Văn hoá Truyền thông và Sân khấu, Đại học Cologne. Từ năm 2009 đến 2013, ông giảng dạy tại Đại học Saarland, thuộc Viện Lịch sử Nghệ thuật và một phân khoa Cử nhân chuyên biệt về Nghiên cứu Châu Âu. Các hướng nghiên cứu của ông bao gồm lịch sử và lý thuyết kiến trúc thế kỷ 19, 20 và 21, cũng như sự biểu đạt và vận dụng mang tính thời-không đối với kiến trúc, cảnh quan đô thị và cảnh quan thiên nhiên trong game máy tính, cùng kiến trúc tính (architectonics) của chính không gian game. Ngoài ra, ông còn quan tâm đến không gian điện ảnh, đặc biệt là phim khoa học viễn tưởng, và các hàm ý phê bình sinh thái của game thế giới mở. Nhờ đó, ông tiếp cận vấn đề tương quan xuyên ngành giữa kiến trúc, điện ảnh và game máy tính bằng cách kết hợp nhiều lĩnh vực như đô thị học, triết học, lý thuyết cảnh quan và nhân địa lý học.

Marcus Erbe là phó giáo sư tập sự ngành nghiên cứu âm thanh tại Đại học Cologne, Đức. Ông có bằng thạc sĩ về âm nhạc học, Đức ngữ học và sư phạm, đồng thời từng là nghiên cứu viên của trung tâm nghiên cứu hợp tác Media and Cultural Communication. Luận án tiến sĩ của ông về vấn đề ký âm nhạc điện-thanh đã giành giải thưởng của Offermann-Hergarten Foundation. Trước vị trí hiện tại, ông là giảng viên trong lĩnh vực âm nhạc đương đại. Năm 2018, ông là giáo sư thỉnh giảng tại Đại học Münster. Tiếp nối các nghiên cứu về những giọng nói vượt rào trong nhiều loại hình nghệ thuật, gần đây ông đã khởi động một dự án nghiên cứu cùng Grimme Institute về các hàm ý văn hoá của giọng nói được kiến tạo trong và thông qua truyền thông. Các lĩnh vực khảo cứu khác của ông bao gồm tính nghe nhìn, nghiên cứu game, nghệ thuật âm thanh và phát thanh, cũng như văn hoá đại chúng và âm nhạc đại chúng. Erbe cũng là giám đốc chuỗi sự kiện Raum-Musik [Âm nhạc Không gian] và phụ trách Sound Studio tại Đại học Cologne.

Krista Bonello Rutter Giappone có bằng đại học đầu tiên về Luật và Văn học, và nhận bằng Tiến sĩ tại Đại học Kent (Canterbury) năm 2013. Hiện bà là giảng viên cao cấp thỉnh giảng tại Đại học Malta, đồng thời là nghiên cứu viên của Centre for Critical Thought thuộc Đại học Kent. Trước đó, bà từng là trợ giảng tại School of Arts thuộc Đại học Kent và là giáo sư thỉnh giảng tại Đại học Jagiellonian (Krakow), nơi bà giảng dạy các học phần về trò chơi điện tử, di sản văn hoá và lịch sử. Bà là Hội viên của Higher Education Academy (Vương quốc Anh). Bà có nhiều công bố trong lĩnh vực nghiên cứu game, bao gồm một bài viết về yếu tố hài kịch trong game phiêu lưu (*Game Studies*), và gần đây đã hợp tác với Daniel Vella thực hiện hai công trình về các thành phố tân trung cổ trong game. Bà là tác giả chuyên khảo *The Punk Turn in Comedy* (Palgrave Macmillan) và đồng chủ biên tuyển tập *Comedy and Critical Thought* (Rowman and Littlefield International), xuất bản năm 2018. Hiện bà đang đồng chủ biên một tuyển tập về hài kịch và game.

Thomas Hawranke tốt nghiệp ngành Truyền thông Nghe nhìn tại Academy of Media Arts Cologne (KHM) và có bằng Tiến sĩ Nghệ thuật Truyền thông tại Bauhaus University Weimar. Trong dự án tiến sĩ “Modding – Artistic Research in Video Games”, ông kết nối các phương pháp nghiên cứu tiểu văn hoá trong thực hành làm mod với các góc nhìn nghiên cứu game truyền thống. Những phẩm chất nhận thức luận nảy sinh từ thực hành này được chuyển hoá thành một phương pháp nghiên cứu nghệ thuật ngay trong game. Là thành viên của tập thể nghệ sĩ susigames, ông từng nhận học bổng nghiên cứu nghệ thuật về game máy tính của Centre for Art and Media (ZKM) Karlsruhe. Năm 2009, ông đồng sáng lập Paidia Institute, một tập thể tập trung vào nghiên cứu dựa trên thực hành ở giao điểm giữa khoa học, nghệ thuật và công nghệ. Ông là giảng viên và nghiên cứu viên sau tiến sĩ tại KHM, nơi ông giảng dạy các khoá học về nghệ thuật sắp đặt, nghiên cứu nghệ thuật, nghệ thuật game và nghiên cứu quan hệ người–động vật. Hướng nghiên cứu hiện tại của ông tập trung vào sự biểu đạt của các tác nhân động vật trong trò chơi điện tử và các tiểu văn hoá bàn luận về những vấn đề đạo đức xoay quanh mối quan hệ người–động vật. Thực hành nghệ thuật của ông mang tính xuyên phương tiện, kết hợp nhiều công nghệ khác nhau như trò chơi điện tử, phim analog và kỹ thuật số, vi điều khiển và các hệ thống thực tế tăng cường công nghệ thấp.

Carolin Höfler là Giáo sư Lý thuyết và Nghiên cứu Thiết kế tại TH Köln – University of Applied Sciences, Cologne International School of Design. Bà theo học lịch sử nghệ thuật, văn học Đức hiện đại, sân khấu và điện ảnh (Thạc sĩ) cũng như kiến trúc (bằng Kỹ sư/Kiến trúc sư Đại học Kỹ thuật) tại các trường đại học ở Cologne, Vienna và Berlin. Trong luận án tiến sĩ hoàn thành tại Humboldt-Universität zu Berlin, bà khảo sát lịch sử và lý thuyết của thiết kế tính toán trong kiến trúc (*Form und Zeit. Computerbasiertes Entwerfen in der Architektur*). Từ năm 2003 đến 2013, bà giảng dạy và nghiên cứu tại Technische Universität Braunschweig, Institute of Media and Design (Trợ lý Giáo sư từ năm 2009). Từ năm 1998, bà tham gia các đề tài theo dự án trong nhóm “oza _studio for architecture and scenography” tại Berlin. Các hướng nghiên cứu của bà bao gồm thực hành, khái niệm và phương tiện trong kiến trúc và thiết kế; hình thái số; vật chất được trung giới; sự bão hoà truyền thông của không gian công cộng và đô thị học phi chính thức. Các công bố gần đây: Nathalie Bredella, Carolin Höfler (chủ biên): *The agency of digital tools*, *arq: Architectural Research Quarterly*, Tập 21, Số 1. New York: Cambridge University Press 2017; Carolin Höfler: “Grow | Degrow: Becoming Materials between Excess and Calculation”, trong: Nikola Doll, Horst Bredekamp, Wolfgang Schäffner (chủ biên): *+ultra. knowledge & gestaltung*. Leipzig: Seemann Henschel 2017, 192–200; Carolin Höfler: “Unwiederholbare Experimente. Entwerfen zwischen Grenzziehung und Überschreitung”, trong: Séverine Marguin, Henrike Rabe, Wolfgang Schäffner, Friedrich Schmidgall (chủ biên): *Experimentieren. Einblicke in Praktiken und Versuchsaufbauten zwischen Wissenschaft und Gestaltung*. Berlin: transcript 2019, 247–262.

Theresa Krampe có bằng Thạc sĩ ngành National and Transnational Studies tại Đại học Münster. Nghiên cứu thạc sĩ của bà, trong đó một phần đã được công bố trên *Game Studies* (2018), tập trung vào mỹ học chính trị của các game nhập vai đương đại từ góc nhìn nghiên cứu game queer. Từ năm 2017 đến 2018, bà cũng là giảng viên lý thuyết văn học. Năm 2018, bà chuyển sang Đại học Justus-Liebig Giessen, nơi bà đang là nghiên cứu sinh tiến sĩ tại International Graduate Centre for the Study of Culture (GCSC). Bà cũng là thành viên của chương trình Tiến sĩ Literary and Cultural Studies (IPP) và nhận học bổng của German Academic Scholarship Foundation. Dự án tiến sĩ của bà tập trung vào các hình thức và chức năng của tính siêu quy chiếu trong trò chơi điện tử đương đại. Các mối quan tâm nghiên cứu khác của bà bao gồm kể chuyện, kiến tạo thế giới (worldbuilding) và sự đắm chìm trong trò chơi điện tử cũng như xuyên phương tiện. Ngoài ra, bà còn quan tâm đến chính trị bản sắc và văn hoá đại chúng, đặc biệt là sự kiến tạo các bản sắc dân tộc, giới và tính dục.

Rolf F. Nohr là giáo sư mỹ học truyền thông / văn hoá truyền thông tại University of Arts, Braunschweig và là Nghiên cứu viên Liên kết Bên ngoài tại College of Humanities thuộc Đại học Arizona. Ông tốt nghiệp ngành Nghiên cứu Điện ảnh, Truyền hình và Sân khấu, Xã hội học và Triết học năm 1999 tại Đại học Ruhr Bochum và nhận bằng tiến sĩ với đề tài “Maps in Television. The Production of Positioning”. Sau đó, ông là Trợ lý Nghiên cứu tại SFB 427: “Media and cultural communication” (Đại học Cologne). Ông từng chủ nhiệm các dự án nghiên cứu “Play strategy. Control techniques and strategic action” và “Business games as a cultural technique”, đồng thời là thành viên của trường đào tạo sau đại học “The Dispositive of the Photographic”. Ông là chủ biên tủ sách “Medien’Welten. Braunschweig Publications on Media Culture”. Các hướng nghiên cứu của ông bao gồm lịch sử và lý thuyết game, các phương pháp phân tích diễn ngôn phê phán, triết học không gian, nghiên cứu nhạc metal và nhiếp ảnh Polaroid. Xem thêm tại: http://nuetzliche-bilder.de/.

Derek Price là nghiên cứu sinh tiến sĩ ngành Đức ngữ học và Nghiên cứu Truyền thông tại Đại học Vanderbilt. Trong năm học 2018/2019, ông nhận học bổng nghiên cứu Fulbright gắn với Universität zu Köln, nơi ông thực hiện luận án “Machines with a Soul of Their Own: Simulator Games in Germany between Art, Industry, and Player Practices.” Dự án của ông khảo sát cách thức và lý do các game mô phỏng về máy móc công nghiệp và lao động trở nên phổ biến ở Đức và ngoài nước Đức, cũng như vai trò của người chơi, nhà phát triển và nhà phát hành Đức trong thể loại độc đáo này. Derek cũng là người sáng lập kiêm đồng dẫn chương trình podcast “Scholars At Play”, chuyên bàn luận phê phán về game trong xã hội và giới học thuật.

Vladimir Rizov là giảng viên tại Khoa Xã hội học, Chính sách Xã hội và Tội phạm học thuộc Đại học Southampton. Ông nghiên cứu lịch sử nhiếp ảnh tài liệu trong mối liên hệ với nghiên cứu đô thị, sự phát triển của nhiếp ảnh trong game, và sự biểu đạt trên điện ảnh về kiểm soát tội phạm. Ông đã có bài công bố trên *CITY*, *Theory, Culture & Society* và *The Journal of Aesthetic Education*. Hiện ông đang thực hiện một chuyên khảo đồng tác giả về kiểm soát tội phạm và điện ảnh cho nhà xuất bản Palgrave Macmillan, đồng thời phát triển một dự án về Henri Lefebvre, không gian đô thị và văn hoá thị giác. Gần đây, ông nhận được tài trợ từ Web Science Institute thuộc Đại học Southampton để nghiên cứu về nhiếp ảnh trong game và lối chơi phản tư.

Cornelia J. Schnaars nhận bằng cử nhân ngành Văn hoá Truyền thông và Anh ngữ học tại Đại học Cologne năm 2018. Hiện bà là học viên cao học ngành Nghiên cứu Truyền thông tại Đại học Erlangen-Nuremberg. Bên cạnh hội thảo quốc tế “Architectonics of Game Worlds” vào tháng 3 năm 2019, bà còn trình bày tham luận tại “Young Academics Workshop” trong khuôn khổ hội nghị “Clash of Realities Conference” các năm 2017 và 2018. Các hướng nghiên cứu của bà bao gồm mỹ học và cấu trúc của thế giới game cũng như các cơ chế game mang ý nghĩa tự sự hoặc cảm xúc. Ngoài ra, bà đặc biệt quan tâm đến mỹ học và cơ chế của game kinh dị nói chung và những nét đặc thù của thể loại kinh dị sinh tồn nói riêng, cũng như (các quy ước của) kinh dị xuyên phương tiện.

Daniel Vella là giảng viên tại Institute of Digital Games thuộc Đại học Malta, nơi ông giảng dạy về các đặc tính hình thức của game số, trải nghiệm người chơi và tự sự trong game. Sau khi hoàn thành các bằng đại học về Truyền thông và Văn học Anh tại Đại học Malta, ông theo học tiến sĩ tại IT University of Copenhagen và nhận bằng tiến sĩ năm 2015 với luận án “The Ludic Subject and the Ludic Self: Analyzing the I-in-the-Gameworld.” Các đề tài nghiên cứu của ông bao gồm hiện tượng học về trải nghiệm người chơi, lý thuyết mỹ học và game số, tính chủ thể, bản sắc và sự tồn tại trong các thế giới ảo, tính tự sự và tính hư cấu trong game, cùng triết học và thi pháp về nơi chốn trong game. Công trình của ông đã được đăng trên nhiều tạp chí quốc tế và tuyển tập nghiên cứu, gồm *Game Studies*, *CounterText*, *Journal of Virtual Worlds Research*, *Techné: Research in Philosophy and Technology*, và gần đây là *Ludotopia: Space, Place and Territory in Computer Games* (transcript 2019). Ông là đồng tác giả cuốn *Virtual Existentialism: Meaning and Subjectivity in Virtual Worlds* (Palgrave 2020). Ông cũng hoạt động với tư cách biên kịch và nhà thiết kế tự sự cho board game, gần đây nhất là tham gia thực hiện *Posthuman Saga* (Mighty Boards, 2019).

Felix Zimmermann là nghiên cứu sinh tiến sĩ tại a.r.t.e.s. Graduate School for the Humanities Cologne thuộc Đại học Cologne. Nghiên cứu của ông tập trung vào những tiếp xúc mang tính trải nghiệm với quá khứ, đặc biệt là tiềm năng tạo bầu không khí của game số và các hàm ý của nó đối với những câu hỏi về tính chân thực. Ông cũng quan tâm đến sự biểu đạt về thảm hoạ Holocaust và các tội ác khác của Đức Quốc xã trong game số. Ông là thành viên nhóm làm việc “Geschichtswissenschaft und Digitale Spiele” (Khoa học Lịch sử và Game Số [AKGWDS]). Các công bố của ông bao gồm tuyển tập *History in Games. Contingencies of an Authentic Past* (cùng Martin Lorber, 2020), bài báo tạp chí có phản biện “From Walking Simulator to Ambience Action Game – A philosophical approach to a misunderstood genre” (cùng Christian Huberts, 2019), và luận văn thạc sĩ *Digitale Spiele als historische Erlebnisräume. Ein Zugang zu Vergangenheitsatmosphären im Explorative Game* (2019).
