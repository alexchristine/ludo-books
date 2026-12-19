---
title: "Sổ tay serious game"
subtitle: "Hướng dẫn nhập môn sử dụng và thiết kế serious game. Bản dịch tiếng Việt của Serious Games Cookbook"
author: ["Matthew Whitby", "Feng Mao", "Katarzyna Stawarz", "Shasta Marrero", "Jo Lindsay Walton"]
lang: vi
toc-title: "Mục lục"
rights: "Nguyên tác © 2024 các tác giả, University of Warwick Press, giấy phép CC BY-NC 4.0. Bản dịch: Ludo School, chia sẻ theo CC BY-NC 4.0."
publisher: "Ludo School · Ludo Lab"
---

# Về bản dịch này {.unnumbered}

Serious Games Cookbook là sổ tay thực hành của GamEngage, mạng lưới các nhà nghiên cứu, nhà phát triển và người thực hành dùng serious game cho thích ứng với biến đổi khí hậu và xây dựng khả năng chống chịu. Sách đi qua hai vai trò: người sử dụng serious game (chọn mục tiêu, chọn game, điều phối buổi chơi) và nhà thiết kế serious game (nội dung và chủ đề, cơ chế chính là thông điệp, luôn nghĩ đến người chơi, chiến lược thay đổi thái độ). Mỗi phần có tình huống ví dụ, nhiệm vụ, câu hỏi cần cân nhắc và game ví dụ.

Tác giả: Matthew Whitby, Feng Mao, Katarzyna Stawarz, Shasta Marrero và Jo Lindsay Walton. Minh hoạ: Miranda Bennett Margrave.

Bản dịch giữ nguyên tên game, tên người và tên tổ chức; danh mục tài liệu tham khảo ở cuối sách giữ nguyên tiếng Anh. Sách có tranh minh hoạ của bản gốc. Sách có đủ 14 hình chụp game của bản gốc, kèm nguồn như bản gốc; các hình này thuộc quyền của chủ sở hữu tương ứng và không thuộc giấy phép của bản dịch.

Bản dịch tiếng Việt do Ludo School thực hiện và chia sẻ theo cùng giấy phép CC BY-NC 4.0: bạn được sao chép, chia sẻ và phỏng theo cho mục đích phi thương mại, miễn là ghi công tác giả và Ludo School, dẫn link giấy phép và nêu rõ những thay đổi.

Trích dẫn nguyên tác: Whitby, M., Mao, F., Stawarz, K., Marrero, S. & Walton, J.L. (2024) Serious Games Cookbook: A beginner's guide to using and designing serious games. University of Warwick Press. https://doi.org/10.31273/978-1-911675-13-6


# Giới thiệu

Chúng tôi xin giới thiệu *Serious Games Cookbook*, một tài liệu bao gồm hướng dẫn chi tiết về cách sử dụng serious game (game nghiêm túc), đồng thời nêu bật những khía cạnh quan trọng cần cân nhắc khi bạn tự thiết kế game cho riêng mình. Mọi nội dung trong Sổ tay đều hướng tới hai mục tiêu trọng tâm của tài liệu này:

1. Cung cấp một nguồn tài liệu để các nhà nghiên cứu, nhà phát triển và người thực hành bắt đầu sử dụng hoặc tự thiết kế serious game của riêng mình.
2. Mở rộng cuộc thảo luận về cách thiết kế serious game phục vụ thích ứng với biến đổi khí hậu và xây dựng khả năng chống chịu.

Serious Games Cookbook được xây dựng để đóng vai trò như chất keo kết nối mang tính thiết kế giữa chuyên môn lĩnh vực và hoạt động phát triển (Bảng 1). Bạn có kiến thức chuyên sâu về thích ứng với biến đổi khí hậu hoặc kỹ năng phát triển phần mềm, nhưng lại chưa chắc chắn về cách sử dụng hay thiết kế serious game sao cho hiệu quả? Vậy thì Sổ tay này được tạo ra dành cho bạn. Bảng sau thể hiện rõ nhất các nhóm độc giả mục tiêu của Sổ tay:

::: {.tabcap}
*Bảng 1. Các nhóm độc giả mục tiêu của Serious Games Cookbook.*
:::

| Chuyên môn | Sử dụng & Thiết kế | Phát triển |
| --- | --- | --- |
| Những người có kiến thức chuyên ngành, muốn khám phá cách ứng dụng kiến thức đó vào trong game. | Những người muốn bắt đầu sử dụng serious game hoặc có kế hoạch tự thiết kế game cho riêng mình sẽ khai thác được nhiều giá trị nhất từ Serious Games Cookbook. | Những người có kiến thức về phát triển phần mềm/sản phẩm, muốn tạo ra một thứ gì đó cho một mục đích cụ thể. |

Thiết kế serious game là một kỹ năng mà Sổ tay dự định hướng dẫn từng bước, bắt đầu từ việc sử dụng một serious game cho đến khi tự tay tạo ra game của riêng bạn. Nhìn chung, chúng tôi hy vọng sẽ truyền cảm hứng và trao quyền để độc giả của Sổ tay tương tác một cách ý nghĩa với serious game, không chỉ trong lĩnh vực thích ứng với biến đổi khí hậu hay xây dựng khả năng chống chịu, mà còn ở nhiều lĩnh vực rộng lớn hơn.

#### Ghi chú: Serious Game là gì?

Serious game là những trò chơi được thiết kế cho mục đích vượt ra ngoài giải trí đơn thuần (ví dụ: đào tạo, quảng cáo, mô phỏng hoặc giáo dục) (Susi et al., 2007). Chúng tận dụng sức hấp dẫn lôi cuốn của trò chơi để thu hút người chơi phục vụ một mục đích cụ thể (Corti, 2006), chẳng hạn như làm cho việc học trở nên thú vị hơn hoặc giàu tính chiêm nghiệm hơn (Iacovides & Cox, 2015), bồi đắp tư duy hệ thống và kỹ năng giải quyết vấn đề (Varma and Liu, 2022), khuyến khích sự thấu cảm thông qua một góc nhìn mới (Flanagan, 2007), cho phép người chơi khám phá những tình huống bất khả thi về mặt vật lý (Squire & Jenkins, 2003), và giúp họ cùng nhau xây dựng những chiến lược khả thi nhằm đạt được tương lai mong muốn (Mochizuki et al., 2021).

## Cách sử dụng Serious Games Cookbook này

Đúng như tên gọi, cách tốt nhất để mô tả Serious Games Cookbook là xem nó như một cuốn "sổ tay công thức", cung cấp thông tin và hướng dẫn để bạn bắt đầu sử dụng hoặc thiết kế serious game. Sổ tay tập trung vào chủ đề biến đổi khí hậu, nhưng các nguyên lý trong đó có thể được áp dụng cho bất kỳ lĩnh vực nào. Các phần được sắp xếp theo trình tự để dẫn dắt bạn từng bước, kế thừa những bài học đã được trình bày ở các phần trước. Sổ tay được chia thành hai vai trò cốt lõi, mỗi vai trò tập trung vào một cách tiếp cận khác nhau đối với serious game.

::: {.tabcap}
*Bảng 2. Các vai trò trong Serious Games Cookbook.*
:::

| Người sử dụng | Nhà thiết kế |
| --- | --- |
| Người sử dụng là bất kỳ ai mong muốn dùng serious game để hỗ trợ cho mục tiêu của mình. Nhóm này có thể bao gồm các nhà giáo dục, nhà nghiên cứu hoặc người điều phối. | Nhà thiết kế là bất kỳ ai mong muốn phát triển một serious game, từ các ứng dụng kỹ thuật số phổ biến rộng rãi cho đến các board game (trò chơi bàn cờ) vật lý được thiết kế riêng (và mọi hình thức nằm giữa hai thái cực đó). |

Bạn có thể theo dõi Serious Games Cookbook như một hành trình đi từ vai trò này sang vai trò kia. Trọng tâm bắt đầu bằng việc hướng dẫn bạn cách sử dụng serious game, rồi đi suốt chặng đường cho tới khi bạn bắt tay vào thiết kế game của riêng mình. Sổ tay được chia thành bảy "khía cạnh cần cân nhắc", mỗi khía cạnh đại diện cho một chủ đề cụ thể mà bạn nên tập trung vào vì:

1. Chúng tác động trực tiếp đến cách một serious game nên được sử dụng hoặc thiết kế.
2. Chúng giúp định hình việc sử dụng và thiết kế serious game sao cho có sức tác động mạnh mẽ hơn và hấp dẫn hơn.

Mỗi khía cạnh cần cân nhắc bao gồm:

- ***Tổng quan.*** Giải thích chủ đề đó là gì và vì sao nó đáng để cân nhắc, kèm theo các tài liệu nghiên cứu liên quan.
- ***Tình huống ví dụ.*** Chủ đề được khám phá thông qua một ví dụ hư cấu ngắn gọn, trong đó ai đó đang sử dụng hoặc phát triển một serious game trong những bối cảnh khác nhau.
- ***Nhiệm vụ.*** Một nhiệm vụ có định hướng nhằm chuyển hóa các thông tin cốt lõi của chủ đề thành hành động sử dụng hoặc phát triển serious game.
- ***Câu hỏi cần cân nhắc.*** Tập hợp những câu hỏi trọng tâm mà qua quá trình tìm cách trả lời chúng, bạn sẽ hoàn thành được nhiệm vụ.
- ***Game ví dụ.*** Mỗi phần kết thúc bằng việc giới thiệu và tôn vinh một số trò chơi thể hiện xuất sắc chủ đề đó.

## Tổng quan nội dung

Serious Games Cookbook này gồm ba chương. Sau phần Giới thiệu, hai chương tiếp theo lần lượt đề cập đến việc sử dụng (Bảng 3) và thiết kế (Bảng 4) serious game.

::: {.tabcap}
*Bảng 3. Nội dung trong chương Sử dụng Serious Game.*
:::

| Danh mục | Mô tả |
|------|--------------|
| *Mục tiêu của cuộc chơi* | Khi quyết định sử dụng một serious game (dù trong bối cảnh giáo dục hay nghiên cứu), những mục tiêu bạn muốn người chơi đạt được trong lúc chơi sẽ quyết định bạn nên dùng game nào và vì sao. |
| *Lựa chọn game* | Làm thế nào để xác định nên sử dụng game nào? Đôi khi kết quả tốt nhất lại đến từ việc lấy những trò chơi sẵn có (dù là serious game hay không) rồi điều chỉnh hoặc định khung lại nội dung cho phù hợp hơn với thông điệp cốt lõi của bạn. Khía cạnh cân nhắc này bắt đầu bắc nhịp cầu nối giữa việc sử dụng serious game và việc thử tạo ra chúng. |
| *Điều phối game* | Sử dụng serious game không chỉ dừng lại ở việc chơi game, và chính cách trò chơi được giới thiệu với người chơi sẽ định hình kỳ vọng cũng như thái độ của họ khi bước vào buổi chơi. Tương tự, những gì diễn ra sau khi chơi đóng vai trò quan trọng trong việc khuyến khích suy ngẫm sau cuộc chơi hoặc đưa ra danh sách các bước tiếp theo khả thi. |

::: {.tabcap}
*Bảng 4. Nội dung trong chương Thiết kế Serious Game.*
:::

| Danh mục | Mô tả |
|------|--------------|
| *Nội dung & chủ đề của game* | Một trong những lựa chọn đầu tiên cần đưa ra khi tạo một trò chơi là xác định dạng nội dung (từ hiện thực đến giả tưởng) và cách khai thác chủ đề (từ tường minh đến trừu tượng). |
| *Cơ chế chính là thông điệp* | Người chơi tương tác với trò chơi thông qua các cơ chế của nó, vì vậy các hệ thống của game nên hỗ trợ hoặc thể hiện trực tiếp thông điệp và chủ đề mà bạn muốn truyền tải. |
| *Luôn nghĩ đến người chơi* | Trong suốt quá trình phát triển game, bạn phải liên tục nhắc nhở bản thân về nhóm người chơi mục tiêu và cách mỗi quyết định thiết kế có thể tác động đến trải nghiệm tổng thể của người chơi. |
| *Các chiến lược thay đổi thái độ* | Khi tạo một trò chơi nhằm giúp người chơi hiểu về một chủ đề, có nhiều chiến lược có thể được lồng ghép vào game để khuyến khích sự chiêm nghiệm hoặc sự chuyển dịch về niềm tin và thái độ. |

![](img/ill-vac.png){.vix}

## Bối cảnh ra đời của serious game

Trước khi đi sâu vào việc sử dụng hay thiết kế serious game, sẽ rất hữu ích nếu bạn hiểu về nhiều năm nghiên cứu đã tạo nền tảng giúp serious game phát triển mạnh mẽ. Nhưng rốt cuộc "serious game" là gì? Nghe có vẻ mâu thuẫn, bởi trò chơi vốn được kỳ vọng là phải vui. Một serious game hay thường *có* vui, nhưng nó không *chỉ* có vui. Cách hiểu được đồng thuận rộng rãi là serious game là những trò chơi được sử dụng cho các mục đích khác ngoài giải trí đơn thuần (Susi et al., 2007). Một vấn đề của định nghĩa này là không phải lúc nào cũng dễ dàng dán nhãn một trò chơi là "nghiêm túc" hay không: để biết một trò chơi có mục đích phi giải trí hay không đòi hỏi phải biết ý đồ của nhà thiết kế game (Laamarti et al., 2014). Tuy nhiên, nếu chính chúng ta là người thiết kế trò chơi — như điều mà Serious Games Cookbook hướng tới giúp bạn thực hiện — thì chúng ta đang chủ đích tạo ra các serious game.

Sự quan tâm dành cho serious game bắt nguồn từ khả năng tác động tích cực đến quá trình phát triển nhiều kỹ năng khác nhau ở người chơi, đồng thời cho phép người học trải nghiệm những tình huống bất khả thi trong đời thực vì lý do an toàn, chi phí, thời gian, v.v. (Corti, 2006; Squire & Jenkins, 2003; Susi et al., 2007), với tiềm năng giúp con người nhận thức rõ hơn về hoàn cảnh và thách thức thực tế của mình, hình dung những cách thức đạt được tương lai mong muốn và lập kế hoạch cho các bước đi nhằm chạm tới tương lai đó. Sự kết hợp các lợi thế này đã dẫn đến việc ứng dụng serious game trong giáo dục, đào tạo, quảng cáo, giao tiếp liên cá nhân và phát triển bền vững, mới chỉ kể sơ qua một vài lĩnh vực.

Lịch sử của serious game gắn liền một cách mật thiết với ngành nghiên cứu về sự chơi, có thể truy ngược về thời Plato (và thậm chí xa hơn nữa), người từng đề xuất rằng việc củng cố các hành vi trong trò chơi của trẻ em sẽ củng cố những hành vi tương tự khi trưởng thành (Wilkinson, 2016). Ủng hộ mối liên hệ giữa chơi và học, Jean Piaget nhận định rằng "chơi là công việc của tuổi thơ". Các nhà kinh tế học và khoa học chính trị bắt đầu quan tâm đến trò chơi như những mô hình mô phỏng hành vi con người vào khoảng giữa thế kỷ 20, dẫn đến sự ra đời của lý thuyết trò chơi. Mildred Parten, Johan Huizinga và Roger Caillois cũng nằm trong số những học giả nghiên cứu sự chơi từ góc độ xã hội học, lịch sử và văn hóa (Kudrowitz & Wallace, 2010), trước khi ngành nghiên cứu trò chơi (game studies hay "ludology") nổi lên vào thập niên 1980 khi máy tính và trò chơi kỹ thuật số ngày càng phổ biến. Dù rất khó xác định chính xác đâu là "serious game" đầu tiên, chúng ta có thể thấy serious game bắt nguồn từ một lịch sử lâu dài của việc lý thuyết hóa mối quan hệ giữa chơi và học. Bản thân thuật ngữ "serious games" được ghi nhận là do Clark Abt đặt ra khi ông làm việc tại một phòng thí nghiệm nghiên cứu của Hoa Kỳ trong thời kỳ Chiến tranh Lạnh (Abt, 1987). Công trình của Abt nhằm sử dụng trò chơi cho cả đào tạo lẫn giáo dục (Djaouti, 2011), mở đường cho sự phát triển của lĩnh vực serious game như chúng ta biết ngày nay.

Cũng đáng lưu ý một số thuật ngữ khác có phần giao thoa với "serious game". Chẳng hạn, "edutainment" (giáo dục kết hợp giải trí) là bất kỳ phương tiện truyền thông nào vừa mang tính giáo dục vừa tạo hứng thú (Colace et al., 2006); ngược lại, "serious game" chỉ đề cập đến trò chơi và bao gồm cả những mục đích khác ngoài giáo dục. Ngoài ra còn có "gamification" (game hóa), thường mang nghĩa sử dụng các yếu tố thiết kế game trong các bối cảnh phi game (Deterding et al., 2011), trái ngược với serious game vốn tập trung rõ ràng vào bối cảnh trò chơi. Sự khác biệt giữa gamification và serious game còn nằm ở cách thức đạt được "một mục tiêu". Gamification hàm ý sự cạnh tranh gắn với các mục tiêu cá nhân, trong khi việc chơi serious game thiên về sự hợp tác và giao tiếp để đạt được một mục tiêu chung. Cuối cùng là các trò chơi có mục đích — games with a purpose (GWaP) — nhằm giải quyết các bài toán mở quy mô lớn bằng cách huy động trí tuệ tập thể của con người (thông qua trò chơi). Tuy nhiên, chúng tôi cho rằng serious game khác với GWaP ở đối tượng cuối cùng hưởng lợi từ việc chơi. Serious game hướng đến việc người chơi rời khỏi trải nghiệm với một giá trị thu nhận được cho bản thân, trong khi với GWaP, chính các nhà phát triển hoặc các bên liên quan mới là người hưởng lợi từ việc trò chơi được chơi. Một số ví dụ về GWaP bao gồm Foldit (https://fold.it/) và Quick, Draw! (https://quickdraw.withgoogle.com/).

Vậy là bạn đã có một bức tranh khái lược về bối cảnh của serious game, từ nền tảng triết học cho đến lịch sử hình thành. Chúng tôi khuyến khích bạn tìm đọc bất kỳ tài liệu tham khảo nào được dẫn để hiểu sâu hơn về lĩnh vực này, tuy nhiên với mục đích của Serious Games Cookbook thì chừng đó đã đủ để bạn nắm bắt mạch nội dung. Đây là một thời điểm vô cùng hào hứng để tham gia vào lĩnh vực serious game, không chỉ vì tất cả những lợi ích mà chúng mang lại mà còn bởi tốc độ mở rộng nhanh chóng của ngành. Ví dụ, thị trường serious game được ước tính sẽ đạt 17,39 tỷ USD vào năm 2026 (ReportLinker, 2022). Thêm vào đó, trên phương diện nghiên cứu, số lượng công trình công bố đã tăng theo cấp số nhân kể từ thập niên 2010 (Laamarti et al., 2014). Lĩnh vực serious game vẫn đang tiếp tục phát triển, và với cuốn Sổ tay này, chúng tôi hy vọng có thể khích lệ bạn chung tay đóng góp bằng cách sử dụng và tự thiết kế trò chơi của riêng mình.

![](img/ill-soc.png){.vix}

# Sử dụng Serious Game

Khi chúng tôi nhắc đến người sử dụng serious game, chúng tôi không nói đến người chơi mà là các nhà nghiên cứu, người thực hành và người điều phối — những người đưa trò chơi vào để tổ chức chơi. Serious Games Cookbook phác thảo một số cách tiếp cận để bắt đầu sử dụng serious game, từ việc thấu hiểu các mục tiêu của cuộc chơi khác nhau, những yếu tố cần cân nhắc khi lựa chọn game, cho đến cách lồng ghép trò chơi vào những hoạt động rộng hơn.

![](img/ill-su-dung.png){.vix}

## Quy trình sử dụng một serious game

Chúng tôi vừa điểm qua một vài lợi ích của việc sử dụng serious game, cũng như cách chúng có thể trở nên hấp dẫn, thú vị và giàu tính chiêm nghiệm hơn đối với người chơi. Nhưng làm thế nào để bạn đi từ sự tò mò về serious game đến việc áp dụng chúng vào thực tế? Nhìn chung, quy trình sử dụng một serious game được chia thành năm bước:

- ***Xác định mục tiêu.*** Làm rõ điều bạn muốn đạt được khi sử dụng một serious game, đối tượng mục tiêu của bạn là ai, và các yếu tố bối cảnh khác (ví dụ: không gian tổ chức, quy mô người tham gia, giới hạn thời gian).
- ***Tìm kiếm một game.*** Giờ đây, bạn cần chọn một trò chơi phù hợp với mục tiêu của cuộc chơi mà bạn đã xác định. Việc này có thể bao gồm tìm kiếm qua nhiều cơ sở dữ liệu khác nhau, hoặc có thể là tự tạo game của riêng bạn (được trình bày chi tiết trong phần dành cho Nhà thiết kế). Trong một số trường hợp, một trò chơi có sẵn có thể cần được điều chỉnh đôi chút để khớp hơn với mục tiêu của bạn.
- ***Lập kế hoạch điều phối.*** Khi đã chọn được game, hãy lên kế hoạch cách tích hợp trò chơi vào bài giảng, hội thảo hoặc sự kiện của bạn. Việc điều phối bao gồm tất cả mọi thứ diễn ra trước và sau khi chơi.
- ***Tổ chức buổi chơi.*** Mọi thứ đã được lên kế hoạch và chuẩn bị xong xuôi, giờ là lúc bắt đầu chơi!
- ***Nhìn lại & điều chỉnh.*** Sau buổi chơi, hãy xem xét quá trình điều phối trò chơi đã diễn ra như thế nào (ví dụ: điều gì hiệu quả và đâu là điểm cần cải thiện). Bạn có đạt được mục tiêu đề ra không? Buổi chơi có thể được điều chỉnh ra sao để tốt hơn nữa?

Các phần tiếp theo của Serious Games Cookbook sẽ hướng dẫn bạn từ bước (1) Xác định mục tiêu đến bước (3) Lập kế hoạch điều phối; sau cột mốc đó, phần còn lại tùy thuộc vào bạn!

## Mục tiêu của cuộc chơi

### Tổng quan

Để khai thác tối đa giá trị khi sử dụng một serious game, trước tiên bạn cần hiểu thật rõ vì sao mình dùng trò chơi và bạn muốn người chơi thu nhận được gì từ trải nghiệm đó. Một trong những thế mạnh của serious game là khả năng ứng dụng cho nhiều mục tiêu đa dạng, bao gồm (nhưng không giới hạn ở) đào tạo, giáo dục, quản lý và nâng cao nhận thức xã hội.

Sự kết hợp giữa câu hỏi "vì sao" và "cái gì" khi sử dụng một serious game tạo nên mục tiêu của cuộc chơi — tức là sự thấu hiểu về mục đích và đích đến của việc chơi một trò chơi. Để giúp bạn xác định mục tiêu của cuộc chơi, chúng tôi đã nêu bật bốn lĩnh vực ứng dụng serious game cùng ví dụ về kết quả mong muốn cho từng lĩnh vực (Bảng 5).

::: {.tabcap}
*Bảng 5. Các lĩnh vực sử dụng serious game.*
:::

| Giáo dục | Giải quyết vấn đề |
| --- | --- |
| Serious game mang lại cơ hội để người chơi học tập qua trải nghiệm bằng cách trực tiếp chơi với những khái niệm mới. Kết quả mong muốn là người chơi rời buổi chơi với sự hiểu biết sâu sắc hơn về cách một sự việc vận hành hoặc có thêm kinh nghiệm áp dụng một kỹ năng mới. | Mục tiêu giải quyết vấn đề tập trung vào việc thử nghiệm và khám phá những cách thức khác nhau để xử lý một vấn đề thông qua trò chơi. Kết quả mong muốn là người chơi xác định được các bước tiếp theo khả thi để giải quyết vấn đề hoặc áp dụng một kỹ năng mới vào việc giải quyết vấn đề. |
| **Nâng cao nhận thức** | **Nghiên cứu** |
| Nâng cao nhận thức có nhiều điểm tương đồng với giáo dục, tuy nhiên lại phù hợp hơn ở ngoài khuôn khổ lớp học để tiếp cận công chúng rộng lớn hơn. Kết quả mong muốn của nâng cao nhận thức là người chơi rời đi sau khi đã suy ngẫm về những chủ đề mà bình thường họ sẽ không bao giờ nghĩ tới, và/hoặc tiếp nhận một góc nhìn hay thái độ mới trước những thách thức đang nổi lên. | Bối cảnh hướng đến nghiên cứu có thể bao gồm việc nghiên cứu cách một serious game vận hành trong những bối cảnh khác hoặc cách người chơi phản ứng trong lúc chơi. Kết quả mong muốn cho nghiên cứu thiên về đầu ra hơn, tức là người chơi có thể cung cấp dữ liệu (ví dụ: dưới dạng phản hồi, phỏng vấn, v.v.). |

Khi xác định kết quả mong muốn cho người chơi, việc xác định chính xác đối tượng mục tiêu của bạn là ai vô cùng quan trọng. Họ là một lớp học sinh hay một phòng họp gồm các chuyên gia? Đối tượng tham gia chi phối mục tiêu của cuộc chơi chẳng kém gì lý do bạn muốn sử dụng serious game. Sự lệch pha giữa mục tiêu và đối tượng tham gia sẽ khiến tiềm năng của serious game rốt cuộc bị lãng phí.

### Tình huống ví dụ: Xác định mục tiêu của cuộc chơi

Để đưa ra một ví dụ rõ ràng hơn về cách serious game có thể được ứng dụng trong từng bối cảnh trong số bốn bối cảnh gợi ý, dưới đây là bốn tình huống liên quan đến biến đổi khí hậu:

- ***Giáo dục.*** Một lớp học có thể sử dụng serious game để giáo dục học sinh về những hệ quả thảm khốc khi con người không thích ứng kịp với khí hậu đang thay đổi. Một trò chơi có thể cho phép học sinh trải nghiệm mô phỏng các tình huống nguy hiểm đó, cũng như tìm hiểu những gì có thể làm để xây dựng khả năng chống chịu.
- ***Giải quyết vấn đề.*** Một buổi hội thảo dành cho các nhà hoạch định chính sách có thể sử dụng serious game để khám phá các giải pháp cải tạo công trình nhằm giảm thiểu tác động của các tình huống khẩn cấp về khí hậu.
- ***Nâng cao nhận thức.*** Một thư viện tổ chức ngày hội mở về môi trường có thể sử dụng một trò chơi nhịp độ nhanh để nâng cao nhận thức về sự khác biệt trong tác động môi trường của các phương thức giao thông khác nhau.
- ***Nghiên cứu.*** Một dự án nghiên cứu có sử dụng serious game có thể đánh giá thái độ đối với biến đổi khí hậu thay đổi ra sao trước và sau khi chơi. Hoặc, họ có thể quan tâm đến mức độ hiệu quả của serious game đó trong việc giáo dục, giải quyết vấn đề hay nâng cao nhận thức cho người chơi.

Xác định mục tiêu của cuộc chơi (tức câu hỏi "vì sao" và "cái gì") là bước đi đầu tiên, bởi nó tác động trực tiếp đến việc bạn chọn loại serious game nào cũng như cách bạn điều phối trò chơi trong buổi chơi. Việc sử dụng serious game vẫn có những mặt trái (ví dụ: người chơi quá chú tâm vào việc chơi hơn là nội dung), nhưng việc hiểu chính xác vì sao bạn dùng trò chơi có thể giúp bạn tránh được những cạm bẫy phổ biến hơn.

### Nhiệm vụ

Xem lại bốn lĩnh vực gợi ý cho việc sử dụng serious game và cân nhắc xem lĩnh vực nào phù hợp nhất với bạn. Hãy dùng mục "Câu hỏi cần cân nhắc" bên dưới để hỗ trợ cho quá trình này.

### Câu hỏi cần cân nhắc

- Vì sao bạn muốn sử dụng một serious game?
- Bạn muốn người chơi mang theo điều gì khi rời buổi chơi?
- Bản thân bạn muốn thu được gì từ buổi chơi?
- Đối tượng mục tiêu của bạn là ai?
  - Họ có thể mong muốn nhận được gì từ buổi chơi?
  - Điều đó có khác với mong muốn của bạn không?

### Game ví dụ

***Climania - Climate Action Game project.*** Climania được thiết kế vừa là công cụ gắn kết cộng đồng vừa là công cụ giáo dục nhằm cung cấp thông tin cho người chơi về cách môi trường xây dựng chịu tác động trong các tình huống khẩn cấp về khí hậu. Trò chơi được phát triển như một phần của một dự án **NGHIÊN CỨU (RESEARCH)**, nhưng tùy vào đối tượng tham gia, nó hoàn toàn có thể dễ dàng ứng dụng trong các bối cảnh **GIÁO DỤC (EDUCATION)**, **GIẢI QUYẾT VẤN ĐỀ (PROBLEM SOLVING)** hoặc **NÂNG CAO NHẬN THỨC (RAISING AWARENESS)** (Hình 1).

![](img/fig-01.jpg)

*Hình 1. Climania. Một trò chơi vật lý của Shtebunaev và Carter. Ảnh lấy từ: https://carboncopy.eco/initiatives/climania-the-climate-action-board-game.*

***Alba: A Wildlife Adventure - UsTwo games.*** Alba là một trò chơi phiêu lưu thế giới mở, trong đó người chơi khám phá thế giới để giải cứu động vật hoang dã, dọn dẹp rác thải và lập danh mục các loài động vật. Vì mang lại một trải nghiệm giàu tính vui chơi hơn, Alba phù hợp hơn với mục tiêu **NÂNG CAO NHẬN THỨC** về tác động của việc xả rác hoặc **GIÁO DỤC** về các loài động vật khác nhau, hơn là bất kỳ mục tiêu của cuộc chơi nào khác (Hình 2).

![](img/fig-02.jpg)

*Hình 2. Alba: A Wildlife Adventure. Một trò chơi máy tính của Ustwo Games. Ảnh chụp màn hình lấy từ: https://www.albawildlife.com/.*

## Chọn trò chơi

### Tổng quan

Khi đã hiểu rõ hơn lý do muốn sử dụng serious game (game nghiêm túc) và kết quả mình hướng tới, giờ là lúc bước vào phần thú vị: chọn trò chơi để sử dụng. Ngay cả khi có rất nhiều trò chơi để lựa chọn (như được nêu trong phần Ghi chú: Các nguồn tìm kiếm trò chơi), việc chọn ra trò chơi phù hợp nhất với mục tiêu của cuộc chơi vẫn đầy thách thức. Đó là lý do chúng tôi đưa ra bốn yếu tố cần ghi nhớ khi xác định xem một trò chơi cụ thể có phù hợp với bạn hay không (Bảng 6).

::: {.tabcap}
*Bảng 6. Các yếu tố cần cân nhắc khi chọn trò chơi.*
:::

| **Mức độ liên quan** | **Số lượng người chơi** |
| --- | --- |
| Mức độ liên quan là mức độ kết nối của trò chơi với mục tiêu hoặc thông điệp bạn muốn truyền tải. Đối chiếu trò chơi ngược lại với mục tiêu của cuộc chơi mà bạn mong muốn là cách nhanh nhất để đánh giá mức độ liên quan của nó. | Số lượng người chơi bao gồm số người tối thiểu và tối đa cần thiết. Việc xác định đối tượng mục tiêu sẽ giúp bạn hình dung rõ hơn mình cần đáp ứng cho bao nhiêu người chơi. |
| **Thời lượng** | **Độ phức tạp** |
| Thời lượng thường là khoảng thời gian cần thiết để người chơi bắt đầu và hoàn thành trò chơi. Tuy nhiên, bạn luôn cần tính thêm thời gian thiết lập trò chơi, thời gian hướng dẫn người chơi nắm được các quy tắc cơ bản, cũng như thời gian thu dọn trò chơi sau khi kết thúc. | Độ phức tạp của một trò chơi mô tả mức độ đơn giản khi chơi (ví dụ: từ Cờ đam đến Cờ vua). Độ phức tạp có tác động trực tiếp đến thời lượng, vì các trò chơi phức tạp hơn thường mất nhiều thời gian hơn để hướng dẫn hoặc thiết lập. |

Trong một số trường hợp, bạn có thể tìm thấy một trò chơi gần như hoàn hảo, nhưng lại đề xuất quá ít người chơi hoặc có thời lượng quá dài so với buổi chơi dự kiến. Bạn luôn có thể thử điều chỉnh trò chơi, dù có một số trò chơi (thường là trò chơi kỹ thuật số) không thể chỉnh sửa được. Ví dụ, nếu bạn cần thêm người chơi cho một board game (trò chơi bàn cờ) dành cho bốn người, bạn có thể biến nó thành trò chơi theo đội, nơi bốn đội gồm ba người chơi cùng phối hợp với nhau. Ngoài ra, nếu một trò chơi có thời lượng dài hơn mong muốn, bạn có thể điều chỉnh cách trò chơi giới hạn số lượt chơi tối đa hoặc tốc độ người chơi nhận/mất tài nguyên (tùy thuộc vào cơ chế của từng trò chơi cụ thể).

Những trò chơi rất cơ bản thường dễ điều chỉnh hơn vì chúng có ít thành phần vận hành hơn — đó là lý do *Snakes & Ladders* đã được điều chỉnh rất nhiều lần để phù hợp hơn với các chủ đề khác nhau. Tuy nhiên, trước khi thực hiện bất kỳ thay đổi lớn nào, bạn cần hiểu rõ cách trò chơi vận hành để đảm bảo những thay đổi đó không làm "hỏng" trò chơi. Trong một số trường hợp, bạn có thể liên hệ với nhà thiết kế của trò chơi để xin lời khuyên về cách điều chỉnh trò chơi cho phù hợp hơn với nhu cầu của mình. Cũng hãy cân nhắc lượng thời gian cần đầu tư để điều chỉnh một trò chơi — thông thường bạn sẽ tốn nhiều thời gian chỉnh sửa trò chơi hơn cả thời gian chơi nó!

Cách nhanh nhất để biết một trò chơi có truyền tải tốt thông điệp của bạn hay không là tự mình chơi thử toàn bộ trò chơi đó (nhiều lần nếu có thể). Một lợi ích khác của việc tự chơi là nó giúp việc dẫn dắt cuộc chơi hoặc hướng dẫn người khác chơi trở nên dễ dàng hơn.

#### Ghi chú: Các nguồn tìm kiếm trò chơi

Khi sự quan tâm dành cho serious game ngày càng tăng, nhiều tổ chức đã tạo ra các bộ sưu tập serious game. Đây là những nguồn tài nguyên tuyệt vời giúp bạn tìm được trò chơi phù hợp với mục tiêu của mình. Chúng tôi không thể liệt kê hết mọi nguồn hiện có, nhưng bốn cơ sở dữ liệu sau đây sở hữu kho serious game lớn nhất:

**The Serious Games Typology Project.** Dự án này do The Business Team phát triển nhằm xây dựng một danh mục toàn cầu về serious game. Cơ sở dữ liệu này lưu trữ hơn 400 serious game, mỗi trò chơi đều được đánh giá theo các tiêu chí: Quản trị hoạt động (Activity Admin), Người tham gia/Mối quan hệ (Participants/Relationships), Hệ thống vận hành/Mô hình (Engine/Model), Giao diện (Interface) và Kết quả đầu ra (Outcomes). Liên kết: https://typology.seriousgames.online/index.html#/start page

**Games for Change (G4C).** G4C là một tổ chức phi lợi nhuận tập trung hỗ trợ các nhà phát triển và tổ chức sử dụng serious game vì sự thay đổi xã hội. Họ đã tuyển chọn danh sách hơn 150 trò chơi kỹ thuật số và phi kỹ thuật số, cho phép người chơi khám phá các vấn đề xã hội đương đại. Liên kết: https://www.gamesforchange.org/games/

**Gamepedia.** Games4Sustainability là một nền tảng do Centre for Systems Solutions (https://systemssolutions.org/) phát triển và vận hành nhằm hỗ trợ lan tỏa các thông điệp về phát triển bền vững thông qua trò chơi. Bên cạnh blog của mình, họ còn duy trì Gamepedia với hơn 100 trò chơi và mô phỏng được phân loại theo các Mục tiêu Phát triển Bền vững (Sustainable Development Goals). Liên kết: https://games4sustainability.org/gamepedia/

**Science Game Centre.** Science Game Center cung cấp một bộ sưu tập các trò chơi dùng để giáo dục các chủ đề về toán học và khoa học. Hơn 120 trò chơi tại đây được đánh giá công khai theo các tiêu chí: Tính thú vị (Fun), Tính khoa học (Science) và Hiệu quả giảng dạy (Teaching Effectiveness). Liên kết: https://www.sciencegamecenter.org/games

### Tình huống ví dụ: Điều chỉnh Snakes & Ladders

Hãy lấy ví dụ trò chơi kinh điển *Snakes & Ladders*, vốn chỉ cần một bàn cờ 10x10, một viên xúc xắc sáu mặt và vài quân cờ đại diện cho người chơi. Một số ô trên lưới đẩy người chơi tiến lên phía trước (thang), trong khi những ô khác kéo họ lùi lại (rắn), nhưng ở dạng nguyên bản, trò chơi này gần như không liên quan gì đến biến đổi khí hậu. Hãy đổi đích đến thành tính bền vững năng lượng. Nếu chúng ta đổi các chiếc thang thành những nhà cung cấp năng lượng thân thiện với môi trường và các con rắn thành việc đốt nhiên liệu hóa thạch, thì rất nhanh chóng chúng ta đã có một phiên bản *Snakes & Ladders* tập trung vào biến đổi khí hậu. Các nguồn năng lượng thân thiện với môi trường sẽ được người chơi nhìn nhận là có lợi cho lối chơi, trong khi việc đốt nhiên liệu hóa thạch là điều nên tránh.

*Climate Change Snakes & Ladders* là một trò chơi đã có sẵn, do Urban: Nature Project phát triển. Các nhà thiết kế của dự án muốn tìm một trò chơi có thời lượng ngắn, phù hợp với các nhóm nhỏ và quan trọng nhất là dễ hiểu. Bạn có thể xem dự án này như một nguồn cảm hứng về việc một trò chơi đơn giản có thể được điều chỉnh dễ dàng ra sao để phục vụ một mục tiêu của cuộc chơi khác. Liên kết đến trò chơi: https://www.nhm.ac.uk/schools/teaching-resources/key-stage-3/climate-change-and-biodiversity/game-climate-change-snakes-and-ladders.html

### Nhiệm vụ

Hãy tìm một trò chơi và chơi thử (ngay cả khi bạn phải tự điều khiển nhiều người chơi cùng lúc). Sau khi chơi xong, hãy đánh giá mức độ liên quan, số lượng người chơi, thời lượng và độ phức tạp của trò chơi đó xem có phù hợp với mục tiêu của cuộc chơi hay không. Sử dụng phần "Câu hỏi cần cân nhắc" dưới đây để hỗ trợ bạn.

### Câu hỏi cần cân nhắc

- Chủ đề của trò chơi có mức độ liên quan như thế nào với thông điệp bạn dự định truyền tải?
  - Có thể điều chỉnh chủ đề của trò chơi như thế nào để nó trở nên liên quan hơn?
- Số lượng người chơi được khuyến nghị có phù hợp với nhu cầu của bạn không?
  - Có thể chơi nhiều ván song song cùng lúc không?
  - Ngoài ra, có thể điều chỉnh trò chơi như thế nào để phù hợp với số lượng người chơi của bạn?
- Thời lượng ước tính có phù hợp với nhu cầu của bạn không?
  - Có một phần cụ thể nào của trò chơi mà bạn có thể tập trung vào không?
  - Có thể điều chỉnh trò chơi như thế nào để thời lượng nhanh hơn hoặc dài hơn?
- Độ phức tạp của trò chơi có phù hợp với đối tượng mục tiêu của bạn không?
  - Mất bao lâu để hướng dẫn người chơi mới nắm được các quy tắc cơ bản?
  - Bạn có thể điều chỉnh trò chơi như thế nào để tăng hoặc giảm độ phức tạp?

### Game ví dụ

**Earth Opoly - Late for the Sky.** *Earth Opoly* về cơ bản là một phiên bản điều chỉnh của *Monopoly*, giữ nguyên mức **ĐỘ PHỨC TẠP (COMPLEXITY)** thấp (phù hợp cho độ tuổi 8+), nhưng được điều chỉnh để trở nên **LIÊN QUAN (RELEVANT)** hơn với các thực hành thân thiện với Trái Đất. Trò chơi đáp ứng từ 2 đến 6 **NGƯỜI CHƠI (PLAYERS)**, kèm theo bộ luật thay thế cho **THỜI LƯỢNG (DURATION)** kéo dài 1 giờ. Những người chơi đã quen thuộc với *Monopoly* sẽ nhanh chóng nắm bắt được luật chơi, trong khi những điểm khác biệt sẽ thu hút sự chú ý của họ vào thông điệp mà *Earth Opoly* muốn truyền tải (Hình 3).

![](img/fig-03.jpg)

*Hình 3. EarthOpoly. Trò chơi vật lý của Late for the Sky. Nguồn ảnh: https://boardgamegeek.com/image/1013879/earthopoly.*

**Ludwig - ovos.** *Ludwig* là một trò chơi phiêu lưu một người chơi, trong đó người chơi khám phá các hình thức sản xuất năng lượng khác nhau, từ đốt cháy nhiên liệu cho đến các phương pháp tái tạo. Trò chơi này rất **LIÊN QUAN** cho việc giảng dạy về phát triển bền vững và sinh thái học; tuy nhiên, vì đây là trò chơi **MỘT NGƯỜI CHƠI (SINGLE-PLAYER)** với **THỜI LƯỢNG** ước tính lên tới tám giờ, nó có thể không hữu ích trong hầu hết các bối cảnh. Thay vào đó, một buổi chơi có người dẫn dắt có thể tập trung vào một phần cụ thể (và liên quan hơn) của trò chơi (Hình 4).

![](img/fig-04.jpg)

*Hình 4. Ludwig. Trò chơi máy tính của ovos. Ảnh chụp màn hình từ: https://ovos.at/en/projekte/knowledge-rules-the-game/.*

## Điều phối trò chơi

### Tổng quan

Giờ đây bạn đã cân nhắc lý do muốn sử dụng serious game và có thể đã chọn được vài trò chơi phù hợp với nhu cầu của mình, nhưng làm thế nào để xây dựng một buổi chơi xoay quanh một trò chơi? Để khai thác tối đa giá trị của serious game, bạn cần điều phối chúng trong khuôn khổ một buổi hoạt động rộng hơn. Các hoạt động điều phối tốt nhất nên được chia thành hai nhóm: (1) những hoạt động diễn ra trước khi chơi và (2) những hoạt động diễn ra sau khi chơi.

Nhằm hỗ trợ bạn điều phối trò chơi đã chọn trong một buổi chơi, chúng tôi trình bày ba ví dụ cho cả giai đoạn trước và sau khi chơi trong Bảng 7. Bạn có thể sử dụng bất kỳ số lượng hoặc sự kết hợp hoạt động nào tùy theo đối tượng mục tiêu, thời gian và nguồn lực sẵn có.

::: {.tabcap}
*Bảng 7. Các cách điều phối trò chơi.*
:::

| Hoạt động trước khi chơi | Hoạt động sau khi chơi |
| --- | --- |
| **Cung cấp bối cảnh.** Tùy thuộc vào đối tượng mục tiêu, bạn có thể sẽ không thể chỉ đơn giản đưa trò chơi ra mà không cung cấp trước một số bối cảnh hoặc thông tin bổ sung về mục tiêu hay chủ đề bạn chọn. Tốt nhất hãy cân nhắc xem người chơi cần những thông tin gì để thu được nhiều giá trị nhất từ buổi chơi. | **Bài tập chiêm nghiệm.** Sau khi chơi xong, điều quan trọng là phải dành không gian chiêm nghiệm để người chơi suy ngẫm sâu sắc về những gì họ vừa được học. Một số bài tập chiêm nghiệm có thể bao gồm việc chia sẻ một bài học cốt lõi từ trò chơi, viết một đoạn tóm tắt ngắn về trải nghiệm của mình, hoặc thảo luận cách bài học của trò chơi có thể áp dụng vào đời sống cá nhân. |
| **Thảo luận có trọng tâm.** Một cuộc thảo luận có trọng tâm là cơ hội tuyệt vời để mời người tham gia chia sẻ trải nghiệm cá nhân gắn liền với các khía cạnh cụ thể của chủ đề. Hoạt động thảo luận có thể tạo ra một sự so sánh thú vị về cảm nhận của người chơi trước và sau khi trải nghiệm trò chơi. | **Xác lập các bước tiếp theo.** Nếu mục tiêu dự kiến của bạn liên quan đến thay đổi hành vi, việc khuyến khích người chơi liệt kê các bước tiếp theo sẽ giúp họ thấy rõ bài học từ trò chơi áp dụng vào đời sống hằng ngày như thế nào. Bạn nên nhấn mạnh rằng mỗi bước cần mang tính khả thi và có thể thực hiện được, nhằm tăng khả năng chúng được áp dụng vào thực tế. |
| **Hoạt động mồi (priming).** Mồi (priming) là kỹ thuật tác động đến hành vi hoặc suy nghĩ của một người ở thời điểm sau đó. Ví dụ, việc trình bày một bài thuyết trình liệt kê các lợi ích của việc tái chế ngay trước khi người chơi tham gia một trò chơi về tái chế có thể khiến họ có xu hướng ủng hộ tái chế hơn trong các hành động trong game. Khi cân nhắc một hoạt động mồi, bạn cần ghi nhớ mình đang mồi người chơi làm điều gì và đảm bảo điều đó nhất quán với thông điệp cốt lõi của trò chơi bạn đang sử dụng. | **Chơi lặp lại.** Chơi lặp lại là việc khuyến khích người chơi quay lại với trò chơi, có thể là sau khi họ đã được cung cấp thêm thông tin mới. Chèn một quãng nghỉ giữa các lần chơi sẽ tạo điều kiện cho một phần tổng kết sau chơi ngắn gọn về những gì đã diễn ra, từ đó định hướng người chơi đưa ra những lựa chọn cân nhắc hơn hoặc có cơ sở hơn ở các lần chơi sau. Kỹ thuật này đặc biệt hiệu quả với những trò chơi có trạng thái thắng/thua rõ ràng, nơi nếu người chơi thất bại ở lần đầu, họ có thể áp dụng thông tin mới để giành chiến thắng. |

Một điều cần cân nhắc khi điều phối trò chơi là mức độ điều phối mà trò chơi đó đòi hỏi. Một số trò chơi sẽ cần điều phối nhiều hơn những trò chơi khác — chẳng hạn như cách một số trò chơi xã hội khuyến khích sự có mặt của người dẫn dắt, trong khi các trò chơi kỹ thuật số thường mang tính trải nghiệm độc lập hơn. Điều cuối cùng bạn muốn là bất kỳ hoạt động nào làm suy yếu hoặc đưa ra thông tin mâu thuẫn với những gì trò chơi đang cố gắng truyền tải. Đặc biệt, nếu trải nghiệm trò chơi xoay quanh một tình tiết bất ngờ lớn, hoạt động điều phối tuyệt đối không được tiết lộ điều đó trước khi chơi, mà chỉ nên khám phá hoặc chiêm nghiệm về nó sau khi chơi.

Ngay cả trong từng loại hoạt động, cũng có hàng chục cách tiếp cận khác nhau có thể tùy chỉnh để phù hợp nhất với mục tiêu của cuộc chơi, nguồn lực sẵn có hoặc phong cách trình bày riêng của bạn. Bên cạnh đó, mỗi nhóm người chơi sẽ cởi mở hơn với những dạng hoạt động khác nhau, vì vậy việc kết hợp đa dạng nhiều hoạt động thường được khuyến khích. Nhìn chung, hãy luôn ghi nhớ thông điệp bạn muốn người chơi mang về, và dùng cách điều phối trò chơi để nâng cao trải nghiệm chơi hết mức có thể.

### Tình huống ví dụ: Điều phối Earth Opoly

Giả sử một giáo viên muốn sử dụng *Earth Opoly* trong lớp học như một phương tiện để dạy học sinh nhỏ tuổi về tất cả những cách khác nhau để chăm sóc hành tinh. Giáo viên lo ngại rằng nếu học sinh bắt đầu chơi ngay lập tức, các em có thể quên mất lý do vì sao mình đang chơi. Để khắc phục điều này, giáo viên đưa vào một **HOẠT ĐỘNG MỒI (PRIMING ACTIVITY)** nhằm cung cấp cho học sinh những khía cạnh cụ thể cần chú ý. Khi trò chơi kết thúc, giáo viên có thể tổ chức một **BÀI TẬP CHIÊM NGHIỆM (REFLECTIVE EXERCISE)**, nơi học sinh liệt kê những cách khác nhau để chăm sóc Trái Đất.

### Nhiệm vụ

Với một hoặc nhiều trò chơi đã chọn, hãy cân nhắc xem những loại hoạt động trước và sau khi chơi nào sẽ hỗ trợ tốt nhất cho thông điệp cốt lõi của bạn hoặc của trò chơi. Sử dụng phần "Câu hỏi cần cân nhắc" dưới đây để hỗ trợ bạn.

### Câu hỏi cần cân nhắc

- Người chơi có thể cần những thông tin và bối cảnh nào mà bản thân trò chơi không cung cấp?
  - Có thông tin nào sẽ tạo ra tác động mạnh mẽ hơn nếu được tiết lộ sau khi chơi không?
- Bạn có thể khuyến khích người chơi suy ngẫm hoặc thảo luận về trải nghiệm của chính họ trước khi chơi bằng cách nào?
- Làm thế nào để mồi (priming) người chơi suy nghĩ về một chủ đề theo một hướng nhất định?
  - Điều này có thể ảnh hưởng như thế nào đến cách họ chơi trò chơi?
- Những chủ đề nào trong trò chơi có thể cần gợi mở thêm để người chơi chiêm nghiệm?
- Bạn có mong muốn người chơi rời khỏi buổi chơi với các bước tiếp theo có thể hành động ngay không?
  - Bạn có thể khuyến khích người chơi suy nghĩ về việc cần làm tiếp theo bằng cách nào?
- Người chơi có nhận được lợi ích từ việc chơi lại trò chơi không (có thể là với những góc nhìn hoặc hiểu biết mới)?

### Game ví dụ

**Never Alone (Kisima Ingitchuna) - Upper One Games và E-Line Media.** *Never Alone* là một trò chơi giải đố đi cảnh (puzzle platformer) khám phá chân thực văn hóa dân gian của người bản địa Inupiat ở Alaska và mối gắn kết của họ với thế giới xung quanh. Trước khi chơi, sẽ rất hữu ích nếu người chơi được **CUNG CẤP BỐI CẢNH (PROVIDED CONTEXT)** về cách *Never Alone* kể lại trải nghiệm sống thực tế của cộng đồng người bản địa Alaska. Mỗi thước phim ngắn được chia sẻ trong game là một cơ hội để người chơi **CHIÊM NGHIỆM (REFLECT)** về sự khác biệt giữa trải nghiệm của họ với cộng đồng này (Hình 5).

![](img/fig-05.jpg)

*Hình 5. Never Alone (Kisima Ingitchuna). Trò chơi máy tính của Upper One Games. Ảnh chụp màn hình từ: http://neveralonegame.com/game/.*

**The Climate Game - The Financial Times & Infosys.** *The Climate Game* là một trò chơi chiến lược, trong đó người chơi phải nỗ lực đưa lượng khí thải toàn cầu về mức phát thải ròng bằng không (net zero) vào năm 2050. Mỗi vòng chơi đưa ra nhiều lựa chọn và tài nguyên cần cân bằng (ví dụ: nỗ lực, CO₂ và số năm). Bạn có thể thực hiện một **HOẠT ĐỘNG MỒI** để nhấn mạnh tác hại của mức phát thải toàn cầu cao, đồng thời gợi mở trước một số cách để cắt giảm khí thải. Ngoài ra, **CHƠI LẶP LẠI (REPEATED PLAY)** sẽ cho phép người chơi cải thiện điểm số tổng thể và có khả năng đạt tới mức phát thải ròng bằng không (Hình 6).

![](img/fig-06.jpg)

*Hình 6. The Climate Game. Trò chơi trên web của The Financial Times. Ảnh chụp màn hình từ: https://ig.ft.com/climate-game/.*

## Danh sách kiểm tra cho người sử dụng

::: {.tabcap}
*Bảng 8. Danh sách kiểm tra các nhiệm vụ cho người sử dụng.*
:::

| Nhiệm vụ | Đã xong |
| --- | --- |
| Xem lại bốn mục tiêu của cuộc chơi được đề xuất cho một serious game và cân nhắc xem mục tiêu nào phù hợp nhất với bạn. | |
| Tìm một trò chơi và chơi thử (ngay cả khi bạn phải tự điều khiển nhiều người chơi cùng lúc). Sau khi chơi xong, đánh giá mức độ liên quan, số lượng người chơi, thời lượng và độ phức tạp của trò chơi đó xem có phù hợp với mục tiêu của cuộc chơi của bạn hay không. | |
| Với một hoặc nhiều trò chơi đã chọn, cân nhắc xem những loại hoạt động trước và sau khi chơi nào sẽ hỗ trợ tốt nhất cho thông điệp cốt lõi của bạn hoặc của trò chơi. | |

# Thiết kế Serious Game

Làm thế nào để thiết kế một serious game? Cuốn *Serious Games Cookbook* hy vọng sẽ cung cấp cho các nhà nghiên cứu, người thực hành và người điều phối muốn sáng tạo trò chơi những công cụ cần thiết để bắt đầu thiết kế trò chơi của riêng mình. Phần dành cho Nhà thiết kế tập trung hỗ trợ việc thiết kế nội dung, chủ đề và cơ chế của một serious game, song hành cùng các chiến lược cân nhắc trải nghiệm của người chơi và nâng cao khả năng làm thay đổi thái độ của trò chơi.

![](img/ill-thiet-ke.png){.vix}

Cần lưu ý rằng một trong những cách hiệu quả nhất để hiểu về thiết kế serious game đơn giản là chơi chúng. Nếu bạn đã theo dõi từ phần cân nhắc dành cho Người sử dụng, bạn hẳn đã được trang bị đầy đủ kiến thức về cách sử dụng serious game để bắt đầu tự thiết kế trò chơi cho mình. Trước khi đọc sâu hơn, hãy đảm bảo rằng bạn đã dành đủ thời gian để chơi/sử dụng nhiều serious game khác nhau (càng nhiều càng tốt!).

## Quy trình thiết kế một serious game

Đối với serious game (game nghiêm túc), việc thiết kế bao gồm cân nhắc tính thẩm mỹ, chủ đề, nội dung và cơ chế của một trò chơi nhằm phục vụ một mục đích cụ thể (ví dụ như giáo dục, giải quyết vấn đề, nâng cao nhận thức hoặc nghiên cứu). Nói chung, có năm bước để thiết kế một serious game:

1. **Thiết lập mục tiêu.** Trước khi thiết kế bất cứ thứ gì, bạn cần có ý tưởng rõ ràng về điều bạn muốn người chơi đọng lại sau trải nghiệm, hoặc chính xác là trò chơi có thể được dùng để làm gì (hướng dẫn cho bước này có trong mục *Người sử dụng: Mục tiêu của cuộc chơi*).
2. **Làm rõ nội dung & chủ đề.** Khi đã có ý tưởng về điều bạn muốn trò chơi đạt được, bạn có thể cân nhắc nội dung và chủ đề của trò chơi có thể bao gồm những gì (ví dụ: vật liệu game, bối cảnh chơi, cách khám phá chủ đề và bối cảnh thế giới).
3. **Tạo nguyên mẫu các cơ chế.** Hãy nghĩ ra một số cơ chế nguyên mẫu cho trò chơi của bạn. Ban đầu, những cơ chế này có thể mang tính phỏng đoán về việc điều gì sẽ hấp dẫn và hiệu quả. Một cách tiếp cận tốt thường là điều chỉnh các cơ chế từ những trò chơi có sẵn. Ban đầu, bạn có thể muốn tập trung phát triển một "cơ chế cốt lõi": một hoạt động chơi thiết yếu mà người chơi thực hiện lặp đi lặp lại trong suốt trò chơi (Salen and Zimmerman 2003). Hãy cố gắng đảm bảo rằng cơ chế cốt lõi thể hiện được thông điệp dự kiến của trò chơi.
4. **Chơi thử & tinh chỉnh.** Khi đã tạo nguyên mẫu cho một cơ chế cốt lõi, bạn có thể bắt đầu chơi thử để xem người chơi phản ứng như thế nào. Việc chơi thử giúp làm nổi bật điều gì hiệu quả và điều gì không hiệu quả. Đôi khi, các tinh chỉnh được khơi gợi từ việc nhớ lại trải nghiệm người chơi hoặc tập trung vào cách trò chơi có thể dịch chuyển thái độ của người chơi tốt hơn.
5. **Lặp lại cho đến khi phát hành.** Một trò chơi có thể được chơi thử và tinh chỉnh vô tận (nếu không bị giới hạn thời gian), nhưng nếu các buổi chơi thử cho thấy trò chơi đã truyền tải thành công thông điệp của bạn thì đã đến lúc an toàn để phát hành trò chơi. Như người ta vẫn nói, "cầu toàn là kẻ thù của cái tốt".

Các phần tiếp theo giả định rằng bạn đã thiết lập được mục tiêu (xem mục *Người sử dụng: Mục tiêu của cuộc chơi*) hoặc thông điệp mà bạn muốn trò chơi của mình truyền tải, và tập trung hướng dẫn các nhà thiết kế ở bước (2) làm rõ nội dung & chủ đề, (3) tạo nguyên mẫu các cơ chế, và (4) chơi thử & tinh chỉnh.

#### Ghi chú: Công cụ phát triển

Cuốn *Serious Games Cookbook* tập trung nhiều hơn vào việc hỗ trợ độc giả thiết kế serious game (ví dụ: lập kế hoạch các tính năng), thay vì các khía cạnh kỹ thuật của quá trình phát triển. Hiện có rất nhiều công cụ khác nhau hỗ trợ phát triển game (một số được thiết kế riêng cho từng thể loại game cụ thể), mỗi công cụ đều có ưu điểm hoặc hạn chế riêng. Có quá nhiều thứ để có thể đề cập hết trong cuốn Sổ tay này, tuy nhiên dưới đây là một số gợi ý công cụ phát triển game làm điểm khởi đầu:

**Trên bàn (Tabletop).** Phương pháp nhanh nhất và dễ nhất để phát triển một trò chơi là làm ở dạng vật lý, bởi bạn có thể thiết kế trò chơi chỉ bằng những mẩu giấy và vài vật đại diện (token) có sẵn (ví dụ: quân cờ, mô hình Lego, hay thậm chí là đồng xu). Bạn có thể tìm thấy đủ loại mẫu in sẵn, tài nguyên mỹ thuật và nhiều thứ khác trên mạng (ví dụ: https://boardgamedesignlab.com/tools-resources/). Ngoài ra còn có các công cụ khác giúp tạo phiên bản kỹ thuật số cho board game (trò chơi bàn cờ), cho phép chơi từ xa (ví dụ: https://playingcards.io/).

**Twine.** Twine là một công cụ mã nguồn mở dùng để kể các câu chuyện tương tác, phi tuyến tính. Trò chơi có thể được phát triển thông qua ứng dụng máy tính hoặc ngay trong trình duyệt bạn chọn. Bên cạnh đó, trò chơi được xuất bản dưới định dạng HTML, cho phép chạy trên hầu hết các trình duyệt. Twine rất dễ làm quen và phù hợp để tạo các trò chơi thuần văn bản. Với một chút kiến thức về HTML và Javascript, bạn cũng có thể tích hợp thêm hình ảnh. Liên kết: https://twinery.org/.

**GameMaker Studio.** GameMaker là một công cụ phát triển hoàn chỉnh để làm game 2D, được sử dụng bởi các nhà phát triển độc lập, các studio chuyên nghiệp và các nhà giáo dục trên toàn thế giới. Trò chơi có thể được phát triển bằng GML visual (một ngôn ngữ lập trình trực quan dạng kéo và thả), và xuất bản để chạy trên nhiều hệ điều hành, trình duyệt và máy chơi game (console). Liên kết: https://gamemaker.io/en/gamemaker

**Unity.** Unity là một trong những nền tảng phát triển phổ biến nhất thế giới để tạo các trò chơi đa nền tảng 2D và 3D cũng như các trải nghiệm tương tác. Engine này chủ yếu sử dụng ngôn ngữ lập trình C#, hỗ trợ phát triển đa nền tảng cho thiết bị di động, máy tính để bàn và máy chơi game. Bạn có thể mua các công cụ và tài nguyên (asset) trên Unity Asset Store để giảm độ dốc khi học (ví dụ: để bạn không phải tự làm toàn bộ hoạt ảnh). Tuy nhiên, nếu bạn mới làm quen với Unity, bạn có thể thấy có rất nhiều thứ phải học trước khi có thể tiến gần đến việc hiện thực hóa tầm nhìn của mình. Vì vậy, bạn có thể cân nhắc hợp tác với một lập trình viên đã có sẵn kỹ năng Unity. Liên kết: https://unity.com/

## Nội dung & chủ đề của game

### Tổng quan

Khi phát triển một serious game, có nhiều khía cạnh cần được cân nhắc ngay từ đầu. Để hỗ trợ thu hẹp loại trò chơi bạn muốn tạo ra, chúng tôi giới thiệu "bốn trục sáng tạo nội dung game". Mỗi trục trình bày một cách tiếp cận khác nhau khi tạo ra một trò chơi, bao gồm:

- **Trục vật liệu.** Trục đầu tiên khám phá sự khác biệt giữa việc phát triển một trò chơi vật lý hay một trò chơi kỹ thuật số. Trò chơi vật lý mang lại lợi ích và sự quen thuộc của một board game, trong khi trò chơi kỹ thuật số có thể tiếp cận nhiều người chơi hơn và thể hiện các mô phỏng tốt hơn (Bảng 9).
- **Trục bối cảnh chơi.** Trục này yêu cầu bạn cân nhắc cách trò chơi có thể được chơi: bởi từng người chơi riêng lẻ hay trong một bối cảnh xã hội. Bối cảnh chơi cá nhân cho phép tạo ra trải nghiệm game được điều chỉnh sát hơn cho từng người, trong khi trò chơi xã hội hỗ trợ tốt hơn cho việc thảo luận hoặc tranh luận (Bảng 10).
- **Trục khám phá chủ đề.** Trục này mô tả cách đối tượng hoặc chủ đề cốt lõi của trò chơi được khám phá: theo hướng tường minh hay trừu tượng. Cách đề cập trừu tượng để người chơi tự diễn giải mối liên hệ với tính bền vững, trong khi cách đề cập tường minh có thể chỉ thẳng vào chủ đề đang bàn (Bảng 11).
- **Trục bối cảnh thế giới.** Trục này mô tả bối cảnh của trò chơi: liệu nó dựa hoàn toàn vào hiện thực, sử dụng các yếu tố giả tưởng, hay trình bày một thế giới hoàn toàn giả tưởng. Thế giới càng hiện thực thì người chơi càng dễ đồng cảm, nhưng một thế giới giả tưởng lại dễ tiếp cận hơn khi khám phá các chủ đề nhạy cảm (Bảng 12).

![](img/ill-rua.png){.vix}

::: {.tabcap}
*Bảng 9. Trục vật liệu trong bốn trục sáng tạo nội dung game.*
:::

| Game vật lý | Game kỹ thuật số |
| --- | --- |
| Game vật lý thường yêu cầu người chơi có mặt trực tiếp xung quanh một bàn cờ, bộ bài hoặc không gian chơi (mặc dù một số game vật lý cũng có thể chơi từ xa, ví dụ như qua Zoom). Game vật lý có xu hướng mang lại trải nghiệm mang tính xã hội nhiều hơn.<br /><br />Game vật lý nhìn chung cũng nhanh phát triển hơn, vì không đòi hỏi game engine hay lập trình. Tuy nhiên, một số game vật lý phụ thuộc vào các tài nguyên thiết kế riêng (ví dụ: token, thẻ bài hoặc bàn cờ đặt làm riêng) đòi hỏi kỹ năng kỹ thuật để sản xuất. Các game vật lý khác có thể dựa trên những vật liệu phổ thông hơn (ví dụ: xúc xắc, bộ bài tây thông thường, giấy và bút). | Bất kỳ trò chơi nào được chơi trên thiết bị điện tử (ví dụ: máy chơi game, máy tính hoặc điện thoại) đều là game kỹ thuật số. Định dạng kỹ thuật số phù hợp hơn để mô phỏng các tình huống phức tạp, và với khả năng kết nối mạng, nó cho phép người chơi cùng chia sẻ một trải nghiệm dù không ở trong cùng một căn phòng.<br /><br />Mặc dù game kỹ thuật số có thể dễ tiếp cận hơn trong nhiều bối cảnh đa dạng, quá trình phát triển thường đòi hỏi nhiều kỹ năng kỹ thuật hơn so với game vật lý (ví dụ: lập trình, mạng máy tính hoặc thiết kế web). |

::: {.tabcap}
*Bảng 10. Trục bối cảnh chơi trong bốn trục sáng tạo nội dung game.*
:::

| Cá nhân | Xã hội |
| --- | --- |
| Bất kỳ trò chơi nào được thiết kế để một người chơi duy nhất trải nghiệm trong bối cảnh cá nhân. Game cá nhân có lợi thế là cho phép người chơi tùy chỉnh trải nghiệm tốt hơn và thường đòi hỏi ít công tác tổ chức hơn nhiều để bắt đầu chơi.<br /><br />Trò chơi mang tính trải nghiệm một người chơi đòi hỏi nhiều hơn từ cả hai phía (tức là trò chơi và người chơi). Trò chơi cần đáp ứng được các mục tiêu của dự án mà không cần hướng dẫn từ bên ngoài, trong khi người chơi phải tự duy trì động lực để chơi. | Game xã hội là bất kỳ trò chơi nào có sự tham gia của nhiều hơn một người chơi, dù trong bối cảnh cạnh tranh hay hợp tác. Với nhiều người hơn, trò chơi có thể khuyến khích sự thảo luận hoặc tranh luận xoay quanh một chủ đề cụ thể như một phần của cuộc chơi.<br /><br />Vì có sự tham gia của nhiều người, game xã hội đòi hỏi một chút công tác điều phối/lập kế hoạch và có thể cần một người đóng vai trò điều hành (moderator), đặc biệt đối với nhóm đông. Thêm vào đó, một số game xã hội có thể dẫn đến việc những người chơi kém tự tin hoặc ít kỹ năng hơn bị bỏ lại phía sau. |

::: {.tabcap}
*Bảng 11. Trục khám phá chủ đề trong bốn trục sáng tạo nội dung game.*
:::

| Chủ đề trừu tượng | Chủ đề tường minh |
| --- | --- |
| Chủ đề trừu tượng cho phép các mục tiêu của trò chơi được xử lý một cách kín đáo, điều này có thể đặt người chơi vào tâm thế cởi mở hơn khi tiếp nhận thông tin mới hoặc trái chiều.<br /><br />Một hạn chế rõ ràng khi sử dụng chủ đề trừu tượng là chúng phụ thuộc vào việc người chơi diễn giải đúng, nghĩa là có khả năng họ hoàn toàn bỏ lỡ thông điệp hoặc rời khỏi cuộc chơi với một cách hiểu có vấn đề. | Chủ đề tường minh đảm bảo người chơi hoàn toàn nhận thức được trò chơi nói về điều gì và đang cố gắng dạy điều gì. Một chủ đề rõ ràng giúp người chơi dễ dàng đối diện với cảm xúc của bản thân hoặc chiêm nghiệm về hiểu biết hiện tại của họ đối với chủ đề đó.<br /><br />Một nhược điểm tiềm ẩn của cách tiếp cận tường minh là người chơi có thể nảy sinh tâm lý kháng cự trước các nỗ lực thuyết phục, dẫn đến việc tin rằng bản thân họ miễn nhiễm một cách đặc biệt trước những hệ quả tiêu cực được trình bày (Oliver et al., 2016). |

::: {.tabcap}
*Bảng 12. Trục bối cảnh thế giới trong bốn trục sáng tạo nội dung game.*
:::

| Bối cảnh hiện thực | Bối cảnh giả tưởng |
| --- | --- |
| Đúng như tên gọi, bối cảnh hiện thực trình bày thế giới game giống hệt (hoặc rất giống) với thực tế. Một trò chơi lấy bối cảnh Trái Đất năm năm sau trong tương lai vẫn được coi là bối cảnh hiện thực, vì nó dựa trên Trái Đất.<br /><br />Người chơi có nhiều khả năng đồng cảm hơn với bối cảnh hiện thực, vì họ dễ dàng liên hệ từ những trải nghiệm quá khứ của chính mình. Tuy nhiên, nếu người chơi không có trải nghiệm nào liên quan, điều này có thể gây ra tác dụng ngược. | Bối cảnh giả tưởng có thể là bất cứ thứ gì, từ một hành tinh chưa được khám phá, các chiều không gian khác, những thế giới có phép thuật, cho đến những thế giới do robot thống trị. Các chủ đề phức tạp có thể trở nên dễ tiếp cận hơn trong một thế giới giả tưởng, vì các mối liên hệ với tình huống đời thực được làm mờ đi.<br /><br />Tương tự như việc dùng chủ đề trừu tượng, bối cảnh giả tưởng dễ tiếp cận hơn, nhưng có khả năng khiến việc kết nối trò chơi với các ví dụ ngoài đời thực trở nên khó khăn hơn đối với người chơi. |

Cần nhấn mạnh rằng mỗi trục không phải là một lựa chọn nhị phân kiểu một trong hai; trên thực tế, mỗi trục nên được xem là một phổ liên tục có thể điều chỉnh xuyên suốt trò chơi để tạo hiệu quả. Ví dụ, bạn có thể thiết kế một trò chơi yêu cầu tất cả người chơi làm việc cá nhân trên một game kỹ thuật số trước khi trò chơi chuyển sang một nhiệm vụ xã hội mang tính hợp tác ở dạng vật lý. Hoặc trò chơi của bạn có thể đề cập đến các chủ đề quản lý nguồn nước bằng những chủ đề trừu tượng trong một thế giới giả tưởng (ví dụ: dòng dung nham vũ trụ hay các chất lỏng phép thuật của phù thủy), rồi sau đó chuyển sang bộc lộ tường minh các chủ đề đồng thời loại bỏ các yếu tố giả tưởng.

Nhìn chung, vị trí trò chơi của bạn nằm trên bốn trục sáng tạo nội dung game có tác động đáng kể đến các loại cơ chế phù hợp nhất với mục tiêu của bạn cũng như trải nghiệm tổng thể của người chơi. Các trục vật liệu game và bối cảnh chơi định hình cách người chơi gắn kết với trò chơi, trong khi các trục khám phá chủ đề và bối cảnh thế giới quyết định cách các chủ đề hoặc mục tiêu nền tảng của trò chơi được trình bày tới người chơi. Không có một cách tiếp cận duy nhất nào là đúng, vì những trò chơi có bối cảnh trừu tượng/giả tưởng hơn giúp tránh việc người chơi phản ứng tiêu cực trước các nỗ lực thuyết phục (Knowles & Linn, 2004), trong khi việc thể hiện tường minh hơn với các chủ đề lại cho phép người chơi đối diện với cảm xúc của chính mình về chủ đề đó hoặc liên hệ với trải nghiệm của bản thân (Bopp et al., 2016). Hoàn toàn có khả năng cách xử lý chủ đề, vật liệu game và bối cảnh của trò chơi sẽ cần thay đổi trong quá trình phát triển, và điều này luôn nằm trong tầm kiểm soát nếu bạn luôn ghi nhớ các mục tiêu của dự án.

#### Ghi chú: Tài liệu thiết kế game bổ sung

Mặc dù cuốn *Serious Games Cookbook* cung cấp các chủ đề cốt lõi cần cân nhắc, nghệ thuật thiết kế game quá rộng lớn để có thể bao quát hết mọi khía cạnh và chi tiết phức tạp; tuy nhiên, dưới đây là một số tài liệu gợi ý đọc thêm về các nguyên lý nền tảng của thiết kế game:

**The Art of Game Design: Book of Lenses - Jesse Schell.** *The Art of Game Design* bao quát các nguyên lý nền tảng của thiết kế game, cung cấp hơn 100 "thấu kính" khác nhau để nhìn nhận thiết kế của một trò chơi cùng với những câu hỏi quan trọng cần cân nhắc. Cuốn sách được coi là nền tảng cốt lõi của lĩnh vực thiết kế, giúp phát triển các trò chơi tốt hơn một cách nhanh chóng hơn.

**Rules of Play: Game Design Fundamentals - Katie Salen & Eric Zimmerman.** *Rules of Play* trình bày mười tám khung khái niệm, bao gồm việc nhìn nhận game như các hệ thống thông tin, bối cảnh của hoạt động chơi xã hội và không gian của sự phản kháng văn hóa. Cuốn sách được viết để áp dụng cho các học giả nghiên cứu game, nhà phát triển và nhà thiết kế tương tác.

**Persuasive Games: The Expressive Power of Video Games - Ian Bogost.** *Persuasive Games* khám phá cách trò chơi có thể khuyến khích sự thay đổi xã hội dài hạn trong các bối cảnh chính trị, quảng cáo và học tập (trong đó bối cảnh học tập liên quan mật thiết nhất ở đây). Cuốn sách giải thích cách trò chơi có thể và đã được sử dụng để trình bày các lập luận và cuối cùng là thuyết phục người chơi của chúng.

**Building Blocks of Tabletop Game Design: An Encyclopaedia of Mechanisms - Geoffry Engelstein & Isaac Shalev.** *Building Blocks of Tabletop Game Design* là một nguồn tài liệu tổng hợp hàng trăm cơ chế của trò chơi trên bàn, trình bày chi tiết cách chúng có thể được sử dụng và tác động của chúng đến lối chơi. Trong khi các cuốn sách khác đề cập đến kỹ năng thiết kế, cuốn sách này tập trung cụ thể vào việc truyền cảm hứng cho thiết kế trò chơi trên bàn.

### Tình huống ví dụ: Khuyến khích tái chế trong lớp học

Một giáo viên đặt mục tiêu phát triển một serious game khuyến khích học sinh đóng vai trò tích cực hơn trong việc tái chế. Trường của họ có hơn 300 học sinh nhưng không có tiết học trống trong thời khóa biểu để tổ chức các buổi hội thảo hay bài giảng về vấn đề này. Vì vậy, họ quyết định phát triển một **GAME KỸ THUẬT SỐ (DIGITAL GAME)**, loại mà học sinh có thể chơi **CÁ NHÂN (INDIVIDUALLY)** trên điện thoại của mình. Họ cũng tạo ra các phần thưởng khuyến khích bên ngoài để tăng cơ hội có nhiều học sinh tham gia chơi hơn.

Vì mục tiêu là khuyến khích tái chế ngay tại chính ngôi trường của mình, giáo viên dự định sử dụng một **BỐI CẢNH HIỆN THỰC (REALISTIC SETTING)** dựa trên khuôn viên trường với các **CHỦ ĐỀ TƯỜNG MINH (EXPLICIT THEMES)** hơn về lợi ích của việc tái chế và hậu quả của việc xả rác bừa bãi. Ngay cả khi chưa có một ý tưởng rõ ràng về hình hài cụ thể của trò chơi, người giáo viên đã có hiểu biết tốt hơn về những loại nội dung game nào sẽ phù hợp nhất với nhu cầu mục tiêu của mình.

### Nhiệm vụ

Hãy cân nhắc từng trục trong bốn trục, xây dựng dựa trên loại trò chơi bạn muốn làm, và so sánh xem trò chơi có thể thay đổi như thế nào khi đặt ở mỗi đầu của từng trục. Sử dụng phần "Câu hỏi cần cân nhắc" dưới đây để hỗ trợ bạn.

### Câu hỏi cần cân nhắc

- Bạn hình dung mọi người sẽ chơi trò chơi của mình như thế nào? (ví dụ: ở nhà, trên lớp, hay như một phần của hoạt động nhóm)
- Bạn có sẵn những nguồn lực nào để làm một trò chơi vật lý hoặc kỹ thuật số?
- Thông điệp bạn muốn truyền đạt về mục tiêu của mình là gì?
- Bạn coi trọng yếu tố nào hơn: tính dễ tiếp cận hay khả năng đồng cảm?
- Mục tiêu của bạn có thể được khám phá thông qua các chủ đề trừu tượng như thế nào?
- Một ví dụ hiện thực về mục tiêu của bạn trong thực tiễn là gì?
- Mục tiêu của bạn có thể được khám phá trong một bối cảnh giả tưởng như thế nào?

### Game ví dụ

**Beyond Blue - E-Line Media & BBC Studios.** Beyond Blue là một **GAME KỸ THUẬT SỐ** mang tính **HIỆN THỰC (REALISTIC)**, trong đó người chơi **CÁ NHÂN (INDIVIDUAL)** khám phá các đại dương trên Trái Đất qua lăng kính của một nhà thám hiểm biển sâu kiêm nhà khoa học. Trò chơi tập trung tái hiện một dự án nghiên cứu ngoài đời thực, thay vì một hành trình giả tưởng như Abzu (Summers, 2018), làm nổi bật một cách **TƯỜNG MINH (EXPLICITLY)** những vấn đề môi trường mà các vùng biển trên Trái Đất đang phải đối mặt (Hình 7).

![](img/fig-07.jpg)

*Hình 7. Beyond Blue. Một trò chơi máy tính của E-Line Media. Ảnh chụp màn hình lấy từ: https://www.beyondbluegame.com/.*

**ClimeOut - Snowflake Education.** ClimeOut là một **GAME VẬT LÝ (PHYSICAL GAME)** mang tính **XÃ HỘI (SOCIAL)**, trong đó các đội người chơi thi đấu với nhau trong một trong ba thể thức đối đầu: (1) Đố vui (Quiz): các câu hỏi dựa trên dữ kiện thực tế xoay quanh chủ đề khí hậu, (2) Thuật ngữ (Glossary): thi xem ai giải thích thuật ngữ khí hậu cho đồng đội nhanh nhất, và (3) Giải đố (Puzzle): thi xem ai điền chỗ trống và giải thích một biểu đồ, đồ thị hoặc chuỗi sự kiện nhanh nhất. Chủ đề ứng phó với biến đổi khí hậu được thể hiện **HIỆN THỰC** và **TƯỜNG MINH (EXPLICIT)** nhất có thể (Hình 8).

![](img/fig-08.jpg)

*Hình 8. ClimeOut. Một trò chơi vật lý của Snowflake Education. Hình ảnh lấy từ: https://snowflakeeducation.com/products/climeout-climate-change-learning-package-6-game-pieces.*

## Cơ chế chính là thông điệp

### Tổng quan

Bên cạnh việc xác định thông điệp cốt lõi, chủ đề và nội dung cho một serious game, bước tiếp theo có thể coi là quan trọng nhất: thiết kế các cơ chế của trò chơi. Cơ chế của một trò chơi là các quy tắc hoặc hệ thống mà người chơi tương tác để chơi. Khái niệm "cơ chế chính là thông điệp" là một cách tiếp cận thiết kế game trong đó các cơ chế thể hiện thông điệp dự kiến của trò chơi ở mức tối đa có thể (Brathwaite & Sharpe, 2010).

Để lấy một ví dụ đơn giản hóa, nếu một trò chơi có cơ chế thưởng cho người chơi tiền tệ trong game cho mỗi chai nhựa được tái chế, thì thông điệp khuyến khích tái chế được hỗ trợ và thúc đẩy bởi chính các cơ chế trong game. Tuy nhiên, mọi khía cạnh của trò chơi đều cần được thiết kế xoay quanh thông điệp cốt lõi, nếu không, các hệ thống mới được đưa vào có thể nhấn mạnh một thông điệp khác (hoặc tệ hơn là trái ngược hoàn toàn).

Mở rộng từ ví dụ trước, nếu cũng chính trò chơi đó lại thưởng cho người chơi nhiều tiền tệ trong game hơn khi vứt bỏ chai nhựa so với khi tái chế chúng, thì ngay lập tức thông điệp cốt lõi của trò chơi bị phá vỡ. "Ludonarrative dissonance" (bất hòa cơ chế – tự sự) là một thuật ngữ phổ biến dùng để mô tả tình trạng các cơ chế của một trò chơi dường như mâu thuẫn với thông điệp hoặc câu chuyện dự kiến của trò chơi đó (Despain & Ash, 2016).

Một cách để thiết kế cơ chế thể hiện thông điệp của trò chơi là cân nhắc giữa cách tiếp cận lấy cốt truyện làm trọng tâm hoặc lấy hệ thống làm trọng tâm (Bảng 13). Cách tiếp cận lấy cốt truyện làm trọng tâm chú trọng trình bày một câu chuyện cho người chơi, trong khi cách tiếp cận lấy hệ thống làm trọng tâm trình bày một mô phỏng nơi người chơi có thể thử nghiệm. Một lần nữa, các cách tiếp cận này không nên bị coi là nhị phân và thiết kế của bạn có thể nằm ở khoảng giữa của phổ liên tục giữa hai đầu này.

Nhìn chung, người chơi tận dụng các cơ chế của trò chơi để đạt được mục tiêu của họ. Trong một trò chơi lấy cốt truyện làm trọng tâm, họ đưa ra những lựa chọn mà họ kỳ vọng sẽ dẫn mình tới một cái kết mong muốn, trong khi ở một trò chơi lấy hệ thống làm trọng tâm, họ thực hiện những hành động dẫn họ tới một kết quả dự kiến. Như đã đề cập trước đó, cần đặc biệt cẩn trọng để đảm bảo các cơ chế không vô tình khuyến khích thông điệp sai lệch, nhất là khi trò chơi của bạn có một trạng thái chiến thắng (win state) được xác định rõ ràng. Một giải pháp là cân nhắc xem lối chơi "tối ưu" sẽ như thế nào: nếu cách chơi tối ưu trong một trò chơi về bảo vệ cây xanh lại là chặt hạ tất cả chúng, thì các cơ chế đang thể hiện sai thông điệp.

::: {.tabcap}
*Bảng 13. Các cách tiếp cận để truyền tải thông điệp.*
:::

| Lấy cốt truyện làm trọng tâm | Lấy hệ thống làm trọng tâm |
| --- | --- |
| Các trò chơi lấy cốt truyện làm trọng tâm cố gắng sử dụng một trải nghiệm tự sự lôi cuốn và hấp dẫn cao (ví dụ: nhân vật, bối cảnh hoặc sự kiện) để truyền tải thông điệp cốt lõi tới người chơi. Do đó, các cơ chế trong trò chơi tồn tại nhằm hỗ trợ việc kể chuyện (và gián tiếp truyền tải thông điệp).<br /><br />Một lựa chọn mang tính tự sự là ví dụ về một cơ chế lấy cốt truyện làm trọng tâm. Sức mạnh đằng sau cách tiếp cận lấy cốt truyện làm trọng tâm cho phép người chơi được đặt vào những trải nghiệm mới hoặc nhìn nhận một sự kiện qua lăng kính của người khác. | Các trò chơi lấy hệ thống làm trọng tâm thường gần với các mô phỏng hoặc trò chơi sandbox hơn, trong đó người chơi có nhiều cơ chế để tác động lên trò chơi theo những cách khác nhau, và cách trò chơi phản hồi chính là "hệ thống" của nó.<br /><br />Lợi ích của cách tiếp cận lấy hệ thống làm trọng tâm là người chơi có thể chủ động khám phá cách hệ thống vận hành thông qua việc thử nghiệm. Ví dụ, với một cơ chế cho phép người chơi đặt các con đập dọc theo một dòng sông, cách các hệ thống của trò chơi phản hồi lại vị trí đặt đập có thể cho thấy người chơi đã thực hiện một hành động mong muốn hay không mong muốn (ví dụ: gây ngập lụt khu dân cư hoặc hạn hán). |

![](img/ill-ong.png){.vix}

#### Ghi chú: Hợp tác hay Cạnh tranh?

Có rất nhiều điều khác cần cân nhắc khi thiết kế cơ chế cho một trò chơi xã hội hoặc nhiều người chơi, đặc biệt là việc nên tạo ra một trải nghiệm hợp tác hay cạnh tranh. Một trò chơi hợp tác có thể gắn kết người chơi bằng một mục tiêu chung, trong khi một trò chơi cạnh tranh đặt người chơi vào thế đối đầu nhau. Mỗi cách tiếp cận đều có những lợi ích riêng, mặc dù các trò chơi cạnh tranh ít phổ biến hơn nhiều trong lĩnh vực serious game.

Ví dụ, bạn có thể nâng cao nhận thức về tác động của lòng tham doanh nghiệp đối với tính bền vững thông qua một trò chơi cạnh tranh, hoặc cho thấy những hành động nhỏ tích tụ thành tác động lớn hơn như thế nào thông qua một trò chơi tập trung nhiều hơn vào sự hợp tác. Dưới đây là một số ví dụ về các cơ chế có khả năng khuyến khích sự hợp tác hoặc tính cạnh tranh ở người chơi:

Cơ chế hợp tác có thể bao gồm:

- Tất cả người chơi cùng thắng hoặc cùng thua trò chơi.
- Người chơi có khả năng chia sẻ thông tin và tài nguyên với nhau.
  - Hoặc có thể tất cả người chơi cùng chia sẻ chung một kho tài nguyên.
- Các hành động đòi hỏi nhiều hơn một người chơi mới có thể hoàn thành.

Cơ chế cạnh tranh có thể bao gồm:

- Chỉ một người chơi duy nhất có thể giành chiến thắng.
- Người chơi nhận được điểm số hoặc lợi ích từ việc thực hiện các hành động gây tác động tiêu cực đến người chơi khác, chẳng hạn như:
  - Đánh cắp hoặc ngăn cản người chơi khác tiếp cận tài nguyên.
  - Trực tiếp gây hại cho các token của người chơi khác (ví dụ: phá hủy công trình, gây sát thương máu).
  - Che giấu thông tin với những người chơi khác.

Những cơ chế này khá trừu tượng vì chúng có thể được áp dụng rộng rãi cho nhiều trò chơi thay vì một trò chơi cụ thể, nhưng bạn có thể thấy cách chúng đóng vai trò như những nguyên lý nền tảng định hướng cho việc thiết kế game. Cũng có khả năng tạo ra một trò chơi kết hợp giữa hợp tác và cạnh tranh, chẳng hạn một trò chơi trong đó các đội người chơi cạnh tranh với nhau, hoặc một trò chơi khởi đầu với trọng tâm cạnh tranh trước khi các hệ thống thay đổi để khuyến khích sự hợp tác.

Điều gì xảy ra nếu bạn không thể nghĩ ra một cơ chế cốt lõi? Hãy tìm cảm hứng từ các trò chơi khác. Ví dụ, hãy nghĩ về trò chơi bài Blackjack. Nó sử dụng cơ chế "thử vận may" (push your luck) vốn thực sự phổ biến trong rất nhiều trò chơi. Nếu bạn được chia một tụ bài có giá trị 16 hoặc 17 điểm, bạn sẽ dừng lại, hay mạo hiểm rút thêm một lá bài nữa — và mất tất cả nếu vượt quá 21? Làm thế nào bạn điều chỉnh cơ chế này cho một game chủ đề khí hậu như thế nào? Có lẽ việc "thử vận may" có thể là chờ đợi một công nghệ khí hậu giảm giá thêm nữa trước khi áp dụng nó. Bằng cách này, bạn có thể bắt đầu từ một vài cơ chế đơn giản, rồi biến tấu và kết nối chúng lại để tạo nên những tựa game đầy kích thích với chiều sâu chiến lược.

Nhìn chung, cơ chế của game chính là yếu tố làm nên sự khác biệt giữa phương tiện game với truyền hình, phim ảnh hay sách báo — đó là lý do chúng cần được tận dụng tối đa để truyền tải thông điệp của bạn. Đối với những game phức tạp hơn (ví dụ: những game có nhiều cơ chế liên kết với nhau), việc dành thời gian đảm bảo từng cơ chế đều phục vụ một cách phù hợp cho thông điệp cốt lõi lại càng trở nên quan trọng hơn bao giờ hết.

### Tình huống ví dụ: Khắc họa cuộc sống của một nhà hoạt động vì biến đổi khí hậu

Một người muốn tạo ra một tựa game giúp người chơi hiểu rõ ý nghĩa của việc trở thành một nhà hoạt động vì biến đổi khí hậu; họ đã chốt ý tưởng cho một game **KỸ THUẬT SỐ (DIGITAL)**, chơi **CÁ NHÂN (INDIVIDUAL)**, thể hiện chủ đề một cách **TƯỜNG MINH (EXPLICIT)** trong một thế giới **HIỆN THỰC (REALISTIC)**.

Họ cân nhắc rằng cách tiếp cận thuần túy theo cốt truyện có thể đặt bạn vào vị trí của nhà hoạt động đó, nơi các cơ chế xoay quanh việc đưa ra những lựa chọn mà họ phải đối mặt hằng ngày. Nhà hoạt động này có thể là một nhân vật có tên tuổi cụ thể, đưa tựa game nghiêng nhiều hơn về thể loại truyện tương tác (interactive fiction).

Ngược lại, cách tiếp cận theo hệ thống có thể tái hiện trải nghiệm của nhà hoạt động dưới dạng bản đồ của một địa điểm, nơi các nguồn lực như tiền bạc và mức độ tiếp cận cộng đồng cần được tận dụng để đạt được những mục tiêu nhất định. Các cơ chế có thể bao gồm việc lập kế hoạch và xây dựng chiến lược cho các sự kiện truyền thông cộng đồng, nghiêng nhiều hơn về các thể loại game chiến thuật.

### Nhiệm vụ

Hãy thiết kế cơ chế cốt lõi cho tựa game của bạn, tập trung vào việc người chơi sẽ làm gì và hành động đó thể hiện thông điệp bạn muốn truyền tải như thế nào. Hãy sử dụng phần "Câu hỏi cần cân nhắc" dưới đây để hỗ trợ bạn.

### Câu hỏi cần cân nhắc

- Có tựa game nào hiện có mà bạn có thể mượn và điều chỉnh cơ chế của chúng không?
- Bạn có thể tạo ra một cơ chế nắm bắt được thông điệp từ mục tiêu của mình bằng cách nào?
- Cơ chế đó có thể dạy người chơi điều gì về mục tiêu của bạn?
- Cơ chế đó khuyến khích người chơi làm gì? Điều này có phải là điều bạn mong muốn không?
- Làm thế nào để mở rộng cơ chế đó nhằm mang lại một trải nghiệm định hướng cốt truyện? Hoặc có thể là một trải nghiệm định hướng hệ thống?

### Game ví dụ

**New Shores: A Game for Democracy – Centre for Systems Solutions.** *New Shores* là một tựa game nhiều người chơi muốn truyền tải cách việc khai thác tài nguyên trên đảo có thể thúc đẩy tăng trưởng kinh tế hoặc xã hội, tuy nhiên nếu khai thác không giới hạn thì sẽ phá vỡ cân bằng môi trường. Để tránh số lượng thiên tai ngày càng gia tăng, người chơi có thể sử dụng các nỗ lực dân chủ để cân bằng giữa tăng trưởng và những mối nguy môi trường. Về mặt cơ chế, game đi theo hướng **ĐỊNH HƯỚNG HỆ THỐNG (SYSTEMS DRIVEN)**: các tài nguyên như than đá mang lại nhiều giá trị hơn nhưng lại tác động tiêu cực đến sức khỏe của hòn đảo, trong khi người chơi có thể chia sẻ tài nguyên, áp đặt các biện pháp trừng phạt lên người chơi khác và giao tiếp để thiết lập nền dân chủ của riêng mình (Hình 9).

![](img/fig-09.jpg)

*Hình 9. New Shores: A Game for Democracy. Một game trên nền tảng web của Centre for Systems Solutions (https://newshores.crs.org.pl/). Ảnh chụp màn hình lấy từ: https://games4sustainability.org/gamepedia/new-shores/*

**Lumino City – State of Play & Noodlecake Studios.** *Lumino City* là một tựa game giải đố đi cảnh (puzzle platformer), trong đó người chơi di chuyển qua một thế giới được chế tác thủ công từ bìa cứng, giấy, đèn nhỏ và động cơ. Trọng tâm của game là trải nghiệm **ĐỊNH HƯỚNG CỐT TRUYỆN (STORY DRIVEN)**, nhưng mỗi cơ chế trong game đều hàm chứa thông điệp về việc ứng dụng công nghệ tái tạo thông qua việc đòi hỏi mỗi câu đố phải cung cấp năng lượng cho một khu vực bằng các phương pháp bền vững. Thông điệp cốt lõi càng được củng cố thêm nhờ một cuốn "cẩm nang bỏ túi" cung cấp thông tin về các ứng dụng của năng lượng tái tạo (Hình 10).

![](img/fig-10.jpg)

*Hình 10. Lumino City. Một game máy tính của State of Play. Ảnh chụp màn hình lấy từ: https://www.stateofplaygames.com/luminocity*

## Nhớ đến người chơi

### Tổng quan

Cho đến lúc này, chúng tôi đã tập trung vào tất cả các yếu tố thiết kế khác nhau của một tựa game, nhưng bạn không bao giờ được quên mất người chơi. Sau cùng, chính người chơi mới là người trực tiếp tương tác với tựa game của bạn và mọi quyết định thiết kế đều tác động đến trải nghiệm của họ. Có một phương pháp thiết kế game gọi là *thiết kế lấy người chơi làm trung tâm* (player-centred design), phương pháp này thừa nhận rằng game sinh ra là để chơi và điều chỉnh thiết kế sao cho phù hợp nhất với người chơi (Kumar et al., 2020). Không gì có thể thay thế được phản hồi trực tiếp từ những người chơi thử game của bạn; tuy nhiên, chúng tôi xin giới thiệu bốn khía cạnh trọng tâm trong trải nghiệm người chơi cần chú ý (Bảng 14). Mỗi khía cạnh xem xét những gì người chơi có thể làm trong game, cảm giác của họ trong lúc chơi, hoặc những điểm mà nếu không được chăm chút đầy đủ sẽ dẫn đến trải nghiệm kém thú vị hơn.

::: {.tabcap}
*Bảng 14. Các khía cạnh trọng tâm về người chơi.*
:::

| **Quyền chủ động của người chơi** | **Khả năng đồng cảm của người chơi** |
| --- | --- |
| Quyền chủ động của người chơi (player agency) là mức độ người chơi có thể tác động đến game thông qua các lựa chọn hoặc hành động của mình. Sức mạnh của game nằm ở việc trao cho người chơi quyền chủ động trong những tình huống phức tạp hoặc đầy thách thức, cho phép họ đưa ra quyết định và suy ngẫm về hệ quả của chúng (Khaled, 2018). Khi người chơi cảm thấy mình không có quyền chủ động, họ sẽ khó kết nối với trải nghiệm hơn vì không thể tạo ra thay đổi nào có ý nghĩa. | Khả năng đồng cảm (relatability) là mức độ người chơi có thể kết nối trải nghiệm của chính mình với những gì game đang thể hiện (Ryan et al., 2006). Khả năng đồng cảm mạnh mẽ sẽ tạo nên sự cộng hưởng cá nhân sâu sắc hơn, giúp tựa game trở nên giàu ý nghĩa hơn. Khả năng đồng cảm của một trải nghiệm có thể được cải thiện khi những trải nghiệm trong quá khứ của người chơi (hoặc các sự kiện tương tự) xuất hiện trong game, từ đó khơi gợi sự thấu cảm hoặc điểm chung. |
| **Phản hồi cho người chơi** | **Sự thích thú của người chơi** |
| Phản hồi cho người chơi (player feedback) có hai nghĩa. Nghĩa thứ nhất là game thường xuyên cung cấp cho người chơi phản hồi về các hành động của họ (ví dụ: thanh chỉ số thay đổi, tài nguyên tăng lên, hoặc phản ứng của nhân vật). Nếu không có phản hồi, làm sao có thể kỳ vọng người chơi điều chỉnh lối chơi hay học cách làm điều đúng đắn? Nghĩa thứ hai hiểu theo đúng nghĩa đen là thu thập phản hồi từ người chơi: hãy đưa các bản thiết kế hoặc nguyên mẫu game ban đầu cho những người chơi tiềm năng xem và lắng nghe xem họ thích/không thích điều gì. | Chúng ta nên muốn người chơi cảm thấy thích thú với tựa game mình tạo ra. Một phần lý do sử dụng phương tiện game là để khuyến khích việc học đi đôi với niềm vui. Nhưng hãy nhớ rằng sự thích thú có rất nhiều sắc thái, đặc biệt là khi xử lý những chủ đề gai góc như biến đổi khí hậu. Nếu người chơi không tìm thấy chút thích thú nào trong tựa game họ đang chơi, thì khả năng họ ghi nhớ bất kỳ thông điệp nào sau khi rời đi sẽ thấp hơn rất nhiều. |

Cả hai khía cạnh quyền chủ động và phản hồi đều gắn liền với khái niệm "lựa chọn có ý nghĩa" (meaningful choice). Người chơi tin rằng một tựa game có lựa chọn có ý nghĩa nếu nó bao gồm một trong ba yếu tố cốt lõi: đạo đức, hệ quả, và tính xã hội (liên quan đến các nhân vật khác) (Iten, et al., 2017). Lựa chọn mang tính đạo đức đòi hỏi người chơi phải cân nhắc niềm tin hoặc giá trị cá nhân của mình trong một tình huống tiến thoái lưỡng nan nào đó. Yếu tố hệ quả gắn liền với phản hồi, trong đó người chơi có thể thấy hành động của mình đã tác động đến game ra sao.

Yếu tố xã hội của các lựa chọn có ý nghĩa có thể kết nối với trọng tâm về khả năng đồng cảm, nơi một lựa chọn trở nên có ý nghĩa hơn nếu người chơi có thể chủ động liên hệ hoặc thấu cảm với các nhân vật liên quan. Thiết kế thấu cảm (empathetic design) là một cách tiếp cận khác tập trung vào việc sử dụng sức mạnh của sự đồng nhất để giúp người chơi đồng cảm với các tình huống, bao hàm cả bốn khía cạnh trọng tâm về người chơi. Farber & Schrier (2017) đã tóm tắt những giới hạn và điểm mạnh của việc sử dụng game kỹ thuật số như những "cỗ máy thấu cảm" và đưa ra một danh sách các khuyến nghị cho các nhà thiết kế game (xem Farber & Schrier, 2017 để biết danh sách đầy đủ).

Khi thiết kế bất kỳ tựa game nào, bạn rất dễ bị cuốn vào việc xây dựng cơ chế hoặc quá tập trung vào thông điệp của game mà cuối cùng lại quên mất người chơi. Hy vọng rằng chúng tôi đã giúp bạn thấm nhuần tầm quan trọng của việc luôn nhớ đến người chơi, cũng như cung cấp công cụ để đánh giá xem mỗi quyết định thiết kế có thể ảnh hưởng thế nào đến trải nghiệm tổng thể của họ.

#### Ghi chú: Thu thập phản hồi từ người chơi

Không thể nói quá về tầm quan trọng của việc chơi thử và thu thập phản hồi từ người chơi. Bất cứ khi nào bạn có một phiên bản chơi được của game hoặc thực hiện những thay đổi đáng kể trong thiết kế, đó sẽ là thời điểm lý tưởng để bắt đầu thu thập phản hồi. Có rất nhiều loại phản hồi khác nhau, mỗi loại phù hợp hơn để thu thập ở những giai đoạn phát triển khác nhau. Một số hình thức thu thập phản hồi từ người chơi bao gồm:

**Phản hồi về tiền đề (Premise Feedback).** Giải thích tiền đề và các cơ chế của game cho những người chơi tiềm năng để lắng nghe suy nghĩ của họ. Hình thức phản hồi sớm này giúp bạn biết liệu ý tưởng của mình tối thiểu có tạo được sự hào hứng hay nghe có vẻ hấp dẫn với đối tượng mục tiêu hay không.

**Phản hồi nội bộ (Internal Feedback).** Tập hợp các thành viên khác trong nhóm phát triển, bạn bè hoặc gia đình để chơi thử game. Việc này giúp bạn phát hiện ra những phần trong game gây khó hiểu, những phần thú vị, hoặc những chỗ hiện chưa vận hành đúng như dự định.

**Phản hồi qua chơi thử (Playtest Feedback).** Tiếp cận đối tượng mục tiêu để họ trải nghiệm bản nguyên mẫu trên giấy hoặc bản nguyên mẫu sơ khai của game. Lắng nghe và quan sát cách người chơi tương tác, hỗ trợ họ khi cần thiết, và hỏi xem họ thích/không thích điều gì.

**Chơi thử mù (Blind Playtest).** Cho chơi thử game bằng cách gửi một bản sao cho đối tượng mục tiêu và để họ tự sử dụng với càng ít sự hướng dẫn từ bên ngoài càng tốt. Chơi thử mù mô phỏng sát nhất cách game của bạn sẽ được sử dụng trong thực tế — tức là thường phải vận hành trơn tru mà không cần sự có mặt của nhà thiết kế.

Để đảm bảo trải nghiệm của người chơi được tính đến xuyên suốt quá trình thiết kế, việc tổ chức các buổi chơi thử và cân nhắc phản hồi của người chơi thử trở thành một bước then chốt. Game là những hệ thống phức tạp, và không có cách nào để dự đoán chắc chắn một tựa game sẽ vận hành ra sao ngoài việc thực sự đem nó ra thử nghiệm. Những luật chơi đơn giản có thể tạo ra lối chơi phức tạp đến bất ngờ. Hơn nữa, người chơi sở hữu trí tưởng tượng vô hạn: họ có thể nghĩ ra những chiến thuật mà bạn chưa từng mơ tới, hoặc diễn giải luật chơi theo những cách kỳ lạ nhưng lại hoàn toàn hợp lý đối với họ.

Có rất nhiều kiểu chơi thử khác nhau và nhiều loại phản hồi khác nhau (xem thêm *Ghi chú: Thu thập phản hồi từ người chơi*). Bạn có thể chơi trọn vẹn cả game từ đầu đến cuối, hoặc chỉ tập trung vào một hay hai giai đoạn. Bạn có thể tách riêng một hệ thống con hay một khía cạnh cụ thể của game ra để kiểm tra. Bạn có thể chơi "đúng chuẩn" với đủ số lượng người chơi, hoặc chơi với ít người hơn dự kiến, và/hoặc lược bỏ bớt một số yếu tố để tập trung vào những yếu tố khác. Tất cả những hoạt động này đều có thể mang lại tri thức hữu ích để định hướng cho vòng lặp thiết kế tiếp theo của game.

Một thói quen tốt là đặt ra một (hoặc nhiều) mục tiêu cho mỗi buổi chơi thử. Mục tiêu có thể linh hoạt hoặc rất cụ thể, ví dụ:

- "Tôi sẽ chỉ chơi trọn vẹn cả game xem chuyện gì xảy ra. Tôi đang rất hào hứng và muốn biết cảm giác chơi ra sao. Chính tôi sẽ làm một người chơi. Lần này tôi sẽ không bận tâm đến việc ghi hình hay ghi chép gì cả."
- "Tôi muốn biết luật chơi đã đủ rõ ràng chưa. Tôi sẽ mời vài người chơi thử đến chơi, và tôi sẽ im lặng quan sát trong ít nhất mười phút đầu tiên mà không đưa ra bất kỳ gợi ý hay chỉnh sửa nào. Tôi sẽ ghi chép lại, nhưng tôi nghĩ người chơi sẽ thấy thoải mái hơn nếu tôi không ghi hình họ."
- "Tôi muốn kiểm tra các cơ chế cho hành động trực tiếp. Tôi nghĩ cách tốt nhất là chơi game từ đầu đến cuối, nhưng bất cứ khi nào người chơi vai Nhà hoạt động môi trường sử dụng nước đi hành động trực tiếp, chúng tôi sẽ chạy lại tình huống đó vài lần, tung lại xúc xắc và thử hết tất cả các phản ứng khác nhau của Công ty Dầu khí."
- "Tôi đang chơi thử hệ thống con quản lý kho đồ cho tựa game kỹ thuật số của mình. Tôi sẽ thêm thật nhiều vật phẩm tạm thời vào game để có thể kiểm tra nhanh hơn."

Tuy nhiên, không phải lúc nào bạn cũng có thể thực hiện tất cả các buổi chơi thử lý tưởng như mong muốn. Ví dụ, chuyện gì sẽ xảy ra nếu bạn là một nhà thiết kế độc lập, đang tạo ra một game trên bàn (analogue game) cho một nhóm đông người chơi trong quỹ thời gian eo hẹp? Khi đó, bạn có thể áp dụng một số giải pháp tình thế, chẳng hạn như:

- "Chơi thử" các khía cạnh của game ngay trong đầu, bằng cách hình dung thật cẩn thận những gì từng người chơi có thể làm.
- Xây dựng game của bạn dựa trên một tựa game đã có sẵn, để tận dụng thành quả chơi thử vốn đã được đúc kết sẵn trong các cơ chế của nó.
- Điều chỉnh game ngay trong lúc chơi nếu có thứ gì đó không ổn. Nếu làm vậy, hãy chú ý quản lý kỳ vọng của người chơi sao cho trải nghiệm mang lại cảm giác như một cuộc thử nghiệm hợp tác đầy thú vị. Nếu người chơi không hiểu mục đích của việc thay đổi luật, họ có thể cảm thấy điều đó đơn thuần là bất công.
- Dù chuyện gì xảy ra, hãy nhớ tự mình tận hưởng niềm vui! Thất bại là một phần của việc làm game cũng như chơi game. Đó có thể là cơ hội để học hỏi và để cười cùng nhau.

Phản hồi của người chơi thử rất quý giá, và bạn nên luôn lắng nghe kỹ lưỡng cũng như tiếp nhận một cách nghiêm túc. Nhưng suy cho cùng, đừng cảm thấy mình bắt buộc phải đưa mọi góp ý nhận được vào game. Sẽ có những góp ý tệ bên cạnh những góp ý hay. Cũng có thể có những góp ý bản thân chúng rất hay, nhưng lại kéo tựa game đi chệch khỏi những mục tiêu bạn đang hướng tới. Bạn luôn có thể thử dò hỏi thêm người chơi thử để hiểu rõ hơn nguồn gốc sự không hài lòng của họ (hoặc tiềm năng mà họ cảm nhận được ở tựa game), rồi suy nghĩ về những cách giải quyết thay thế.

### Tình huống ví dụ: Thử nghiệm tác động của lượng phát thải gia tăng đối với khí hậu

Một lập trình viên kỹ thuật được giao nhiệm vụ phát triển một tựa game cho phép người chơi (những người làm việc trong chính phủ) thử nghiệm tác động của việc lượng phát thải toàn cầu gia tăng. Họ quyết định làm một **BOARD GAME XÃ HỘI (SOCIAL BOARD GAME)** theo hướng **ĐỊNH HƯỚNG HỆ THỐNG (SYSTEMS DRIVEN)**, đặt trong bối cảnh thế giới **HIỆN THỰC (REALISTIC)** với các chủ đề rất **TƯỜNG MINH (EXPLICIT)** về biến đổi khí hậu.

Ở phiên bản hiện tại của game, vào cuối mỗi lượt, lượng phát thải toàn cầu tiếp tục tăng lên và tác động đến toàn bộ bàn chơi. Tuy nhiên, người chơi không có cách nào để làm chậm đà tăng này, và những hành động họ có thể thực hiện lại không mang đến **PHẢN HỒI (FEEDBACK)** rõ ràng nào về ý nghĩa của chúng, dẫn đến việc thiếu hụt **QUYỀN CHỦ ĐỘNG (AGENCY)**. Một giải pháp là đặt một thanh theo dõi vật lý biểu thị tổng lượng phát thải toàn cầu ngay trên bàn chơi, có thể tăng hoặc giảm tùy theo trạng thái của game, kết hợp với việc cho phép người chơi thực hiện các hành động (ví dụ: hy sinh thẻ bài hoặc tài nguyên, hoặc một cơ chế nào khác) để kéo thanh theo dõi phát thải đi xuống, qua đó cung cấp ngay lập tức **QUYỀN CHỦ ĐỘNG** và **PHẢN HỒI** cho những lựa chọn đó.

### Nhiệm vụ

Hãy tưởng tượng bạn đang chơi phiên bản hoàn chỉnh của ý tưởng game mình thiết kế; hãy cân nhắc xem thiết kế hiện tại tác động thế nào đến cảm giác về quyền chủ động (agency), khả năng đồng cảm, phản hồi nhận được hay sự thích thú tổng thể trong quá trình chơi. Sử dụng phần "Câu hỏi cần cân nhắc" dưới đây để hỗ trợ bạn.

### Câu hỏi cần cân nhắc

- Thiết kế của bạn mang lại cho người chơi cảm giác đầy đủ về quyền chủ động (agency) bằng cách nào?
  - Người chơi có thể đưa ra những quyết định có ý nghĩa không?
  - Quyền chủ động có thể bị giới hạn để tạo hiệu ứng không? Và liệu có nên làm vậy không?
- Những yếu tố nào trong thiết kế của bạn cho phép người chơi đồng cảm với thế giới, nhân vật hoặc các thử thách?
  - Bạn có thể cho phép người chơi đưa chính trải nghiệm của họ vào game bằng cách nào?
- Thiết kế của bạn cung cấp phản hồi cho người chơi về các hành động của họ như thế nào?
- Thiết kế của bạn giúp người chơi tận hưởng tựa game bằng cách nào?
  - Sự thích thú đó thiên về tính vui nhộn hay tính gợi mở suy ngẫm?
- Bạn hy vọng sẽ hiểu rõ hơn điều gì sau buổi chơi thử này?
- Vai trò của bạn trong suốt buổi chơi thử là gì?
- Bạn sẽ ghi nhận thông tin hữu ích từ buổi chơi thử bằng cách nào?
- Tựa game có lôi cuốn người chơi không?
  - Người chơi có đang cảm thấy vui không?
  - Người chơi có đang bị cuốn hút theo những cách khác không?
  - Nếu có người chiến thắng, mất bao lâu thì người thắng cuộc trở nên rõ ràng?
- Khi tôi sửa vấn đề này, nó sẽ ảnh hưởng đến những yếu tố nào khác?

### Game ví dụ

**Fate of the World – Red Redemption.** *Fate of the World* là một tựa game chiến thuật theo lượt **ĐỊNH HƯỚNG HỆ THỐNG**, trong đó người chơi phải quản lý nhu cầu toàn cầu song song với việc bảo vệ khí hậu Trái Đất. Cứ sau vài lượt, người chơi lại đối mặt với những tình huống biến động cần phải ứng phó. Người chơi có **QUYỀN CHỦ ĐỘNG** lựa chọn từ hàng loạt phương án (được thể hiện dưới dạng các lá bài) và sau đó nhận được **PHẢN HỒI** về cách những lựa chọn ấy tác động đến dân số, khí hậu, năng lượng, v.v. (Hình 11).

![](img/fig-11.jpg)

*Hình 11. Fate of the World. Một game máy tính của Red Redemption. Ảnh chụp màn hình lấy từ: https://store.steampowered.com/app/80200/Fate_of_the_World/*

**Plasticity – Plasticity Games.** *Plasticity* là một tựa game giải đố đi cảnh **ĐỊNH HƯỚNG CỐT TRUYỆN (STORY DRIVEN)** lấy bối cảnh một thế giới bị bao phủ bởi rác thải nhựa. Game xoay quanh hành trình đầy cảm xúc khi rời xa mái ấm — điều mà hầu hết mọi người đều có thể **ĐỒNG CẢM (RELATE)** theo cách này hay cách khác. Nhưng khi game tiến triển, **QUYỀN CHỦ ĐỘNG** của người chơi trong việc đưa ra những lựa chọn có ý nghĩa sẽ thay đổi cả lối chơi lẫn thế giới xung quanh (tạo ra **PHẢN HỒI**) (Hình 12).

![](img/fig-12.jpg)

*Hình 12. Plasticity. Một game máy tính của Plasticity Games. Ảnh chụp màn hình lấy từ: https://store.steampowered.com/app/1069360/Plasticity/.*

## Chiến lược thay đổi thái độ

### Tổng quan

Đến giai đoạn này, hẳn bạn đã có một ý tưởng vững chắc về thông điệp mà tựa game của mình muốn truyền tải, các cơ chế để hỗ trợ thông điệp đó, cũng như cách tiếp cận luôn đặt trải nghiệm người chơi lên hàng đầu. Bước tiếp theo là gì? Chúng tôi muốn cung cấp một số chiến lược nhằm gia tăng cơ hội để người chơi rời khỏi tựa game của bạn với một thái độ đã thay đổi hướng về các mục tiêu bạn đề ra.

Các nhà nghiên cứu đặc biệt quan tâm đến việc tìm ra những chiến lược giúp thay đổi thái độ của con người theo hướng hành vi vị xã hội hơn, do đó có rất nhiều cách tiếp cận khác nhau (và đôi khi mâu thuẫn với nhau). Nhằm hỗ trợ bạn trong quá trình thiết kế game, chúng tôi đã chắt lọc lại còn bốn chiến lược (Bảng 15). Khi được lồng ghép vào game, mỗi chiến lược sẽ giúp tăng thêm khả năng người chơi rời khỏi cuộc chơi với một góc nhìn mới hoặc một thái độ đã chuyển biến.

::: {.tabcap}
*Bảng 15. Các chiến lược thay đổi thái độ.*
:::

| **Đan xen nội dung** | **Đặt câu hỏi thay vì đưa câu trả lời** |
| --- | --- |
| Giống như cách một chủ đề **TRỪU TƯỢNG (ABSTRACT)** hơn hay bối cảnh **GIẢ TƯỞNG (FANTASY)** có thể làm cho một đề tài trở nên dễ tiếp cận hơn, việc đặt thông điệp cốt lõi xen kẽ với những nội dung nằm ngoài thông điệp cũng mang lại hiệu quả tương tự. Trong game, điều này có thể được thể hiện bằng cách đan xen những khoảnh khắc chơi thuần túy với thông tin được truyền tải qua lời thoại hoặc hình ảnh. | Khi nói đến việc thay đổi thái độ, một trong những khía cạnh quan trọng nhất là cho phép người chơi tự chiêm nghiệm về thông điệp đang được trình bày. Sẽ hiệu quả hơn nếu bạn đặt ra những câu hỏi xoay quanh mục tiêu của mình, qua đó khuyến khích người chơi suy ngẫm, tự nhận thức và có tư duy phản biện đối với những gì họ được nghe kể. |
| **Nhập vai** | **Lặp lại** |
| Nhập vai (roleplaying) là hành động hóa thân thành một con người hoặc một nhân vật nào đó. Khi một tựa game khuyến khích người chơi nhập vai vào người khác, thái độ của họ có cơ hội thay đổi khi được trải nghiệm một tình huống từ góc nhìn của đối phương. Việc nhìn thấy và thấu hiểu góc nhìn tương phản này có thể khơi gợi sự tự vấn bên trong hoặc giúp người chơi biết thêm về những chủ đề họ chưa từng cân nhắc. Bạn thậm chí không cần phải cho họ nhập vai một cá nhân cụ thể, mà có thể là một nghề nghiệp (ví dụ: nhà khoa học, nhà lãnh đạo thế giới, hoặc nhà bảo tồn). | Bất kỳ cách tiếp cận nào nhằm thay đổi thái độ của người chơi đều cần được củng cố bằng sự lặp lại của thông điệp cốt lõi (Devine, 1989). Trong một số game, việc quay trở lại với thông điệp có thể khá thách thức, nhưng khi kết hợp với chiến lược **ĐAN XEN NỘI DUNG (INTERMIXING CONTENT)**, mỗi lần người chơi quay lại với phần nội dung mang thông điệp chính là một ví dụ của sự lặp lại. Cần đạt được sự cân bằng tinh tế, bởi lặp lại quá nhiều có thể gây cảm giác áp đặt hoặc nhàm chán cho người chơi. Thông điệp cốt lõi nên được lặp lại theo nhiều cách khác nhau (ví dụ: qua cơ chế hoặc thông tin). |

Các chiến lược được gợi ý ở trên đều lấy cảm hứng từ hướng dẫn của Khaled về thiết kế game chiêm nghiệm (reflective game design) (Khaled, 2018) hoặc công trình của Kaufman và Flanagan về "thiết kế nhúng" (embedded design) (Kaufman & Flanagan, 2015). Thiết kế game chiêm nghiệm hướng tới việc khuyến khích thay đổi thái độ bằng cách cho phép người chơi khám phá các khả năng, chứng kiến hệ quả, và lý tưởng nhất là tự suy ngẫm về hành vi của chính mình. Thiết kế nhúng, đúng như tên gọi của nó, tập trung đảm bảo rằng thông điệp cốt lõi của một game thuyết phục được thể hiện xuyên suốt toàn bộ tựa game (điều mà chúng tôi đã trình bày trong mục *Cơ chế chính là thông điệp*). Những chiến lược này được chọn lọc nổi bật vì chúng được đánh giá là giúp thay đổi thái độ bằng chính phương tiện game một cách đặc thù, thay vì những phương pháp chung chung.

Chẳng hạn, để đạt được các mục tiêu về khí hậu, việc thay đổi hành vi là điều cần thiết trong các lĩnh vực như giao thông, tiêu dùng, sử dụng năng lượng và chế độ ăn uống. Nghiên cứu cho thấy chỉ riêng thông tin thôi là chưa đủ để thúc đẩy thay đổi hành vi (House of Lords 2022). Một số nghiên cứu gợi ý rằng sự thuyết phục đạt hiệu quả cao nhất khi đó là sự tự thuyết phục, diễn ra sau khi hành vi đã bắt đầu chuyển dịch (De Meyer et al. 2020). Điều này tạo ra một nghịch lý nhỏ: làm sao hành vi có thể thay đổi nếu mọi người vẫn chưa bị thuyết phục rằng điều đó là cần thiết? Câu trả lời là đảm bảo mọi người có thời gian, không gian và nguồn lực để thử nghiệm các hành vi bền vững hơn, đồng thời loại bỏ các yếu tố gây cản trở. Serious game (game nghiêm túc) cũng có thể đóng vai trò xúc tác cho việc thay đổi hành vi. Chúng mang lại cơ hội để thử nghiệm những hành vi mới theo cách vui vẻ, hoặc với các mức độ rủi ro hay động lực đã được điều chỉnh. Sau một buổi chơi, người chơi có thể chiêm nghiệm về mức độ mà các hành vi phát thải thấp có thể được áp dụng vào đời sống hằng ngày của họ, và nếu chưa thể, thì những rào cản nào cần được gỡ bỏ.

Bất kỳ hoặc tất cả các chiến lược này đều có thể được dùng để hỗ trợ cơ chế cốt lõi và thông điệp trong game của bạn, dù đó là thông qua một trò chơi **ĐỊNH HƯỚNG HỆ THỐNG (SYSTEMS DRIVEN)** cho phép người chơi thử nghiệm và đặt câu hỏi, hay một trò chơi **ĐỊNH HƯỚNG CỐT TRUYỆN (STORY DRIVEN)** cho phép người chơi nhập vai thành một người khác. Bằng cách thực hiện những điều chỉnh nhỏ đối với dòng chảy lối chơi hoặc cách truyền tải thông điệp, bạn có thể nâng cao khả năng người chơi rời khỏi buổi chơi với một thái độ đã thay đổi.

### Tình huống ví dụ: Xem xét lại các game ví dụ

Để thấy cách các chiến lược này có thể được áp dụng trong thực tế, hãy cùng lấy lại tất cả các tình huống ví dụ trước đó và xem xét cách chúng có thể đã sử dụng một hoặc nhiều chiến lược này:

- **Khuyến khích tái chế trong lớp học.** Ngay cả khi chưa có một ý tưởng game rõ ràng, giáo viên có thể thiết kế trò chơi kỹ thuật số bao gồm thông tin về các nguồn lực tái chế của nhà trường **ĐAN XEN (INTERMIXED)** với một trò chơi nhỏ về phân loại rác tái chế. Mỗi khi người chơi hoàn thành một lượt chơi, thông điệp cốt lõi có thể được **LẶP LẠI (REPEATED)**.
- **Trình bày cuộc sống của một nhà hoạt động vì biến đổi khí hậu.** Dù là game **ĐỊNH HƯỚNG CỐT TRUYỆN** hay **ĐỊNH HƯỚNG HỆ THỐNG**, cả hai đều tích cực để người chơi **NHẬP VAI (ROLEPLAYING)** thành một nhà hoạt động vì biến đổi khí hậu. Cả hai phong cách game đều khuyến khích người chơi khám phá các khả năng mà không đưa ra câu trả lời dứt khoát về cách tốt nhất để làm một nhà hoạt động, từ đó gợi mở nhiều **CÂU HỎI HƠN LÀ CÂU TRẢ LỜI (QUESTIONS OVER ANSWERS)**.
- **Thử nghiệm tác động của việc gia tăng khí thải lên khí hậu.** Sau khi thực hiện các thay đổi để cải thiện trải nghiệm người chơi, trò chơi có bao gồm một chút yếu tố **NHẬP VAI** khi người chơi đóng vai người được giao nhiệm vụ giám sát hoặc cắt giảm lượng khí thải toàn cầu. Việc chứng kiến tác động của việc tăng và giảm lượng khí thải toàn cầu có thể kéo theo sự nhắc lại mang tính **LẶP LẠI** đối với thông điệp của trò chơi, nhưng điều đó còn tùy thuộc vào mức độ hệ quả mà việc gia tăng khí thải gây ra cho trạng thái trò chơi.

### Nhiệm vụ

Hãy xem lại bốn chiến lược và cân nhắc xem trò chơi của bạn đã có sẵn một hoặc nhiều cách tiếp cận nào trong số đó chưa. Nếu chưa, ý tưởng trò chơi có thể được điều chỉnh như thế nào để lồng ghép chúng vào? Hãy sử dụng các "Câu hỏi cần cân nhắc" dưới đây để hỗ trợ bạn.

### Câu hỏi cần cân nhắc

- Làm thế nào bạn có thể đưa nội dung bám sát thông điệp song hành cùng nội dung ngoài thông điệp?
  - Nội dung ngoài thông điệp có thể trông như thế nào?
- Đâu là một số câu hỏi đáng mong đợi mà bạn muốn người chơi đặt ra?
  - Người chơi có thể tìm cách khám phá những câu hỏi đó trong game như thế nào?
  - Làm thế nào bạn có thể giúp người chơi chấp nhận rằng không phải lúc nào cũng có câu trả lời là điều hoàn toàn bình thường?
- Trò chơi của bạn có hỗ trợ người chơi nhập vai thành một nhân vật không?
  - Góc nhìn của nhân vật có thể khác với góc nhìn của người chơi như thế nào?
- Đâu là một số cách tinh tế và tường minh để lặp lại thông điệp của trò chơi?
  - Làm thế nào bạn có thể lặp lại thông điệp mà không khiến người chơi cảm thấy quá nhàm chán?

### Game ví dụ

**Daybreak** - Matt Leacock và Matteo Menapace. Daybreak là một trò chơi hợp tác về việc ngăn chặn biến đổi khí hậu thông qua quá trình khử carbon trên toàn thế giới. Mỗi người chơi điều khiển một trong bốn cường quốc thế giới, qua đó **NHẬP VAI** thành những người chịu trách nhiệm cắt giảm lượng khí thải carbon toàn cầu. Mọi yếu tố trong trò chơi đều **LẶP LẠI** thông điệp cốt lõi về tác hại của khí thải carbon đối với môi trường, với cường độ thiên tai ngày càng gia tăng khi nhiệt độ tăng lên (Hình 13).

![](img/fig-13.jpg)

*Hình 13. Daybreak. Một trò chơi vật lý của Leacock, M & Menapace, M. Nguồn ảnh: https://www.dicebreaker.com/games/climate-crisis/news/daybreak-name-change.*

**Eco** - Strange Loop Games. Eco là một trò chơi sinh tồn nhiều người chơi trực tuyến, trong đó thế giới mà người chơi sinh sống đang có một thiên thạch lao tới. Lối chơi cốt lõi xoay quanh việc người chơi thu thập tài nguyên (ví dụ: chặt cây hoặc khai thác mỏ) để xây dựng công trình, trong khi hệ sinh thái xung quanh phản ứng lại với hành động của họ. Khi trò chơi tiến triển, người chơi có thể theo dõi tác động mà các hành động gây ra cho thế giới của mình và ban hành luật để ngăn chặn các hoạt động gây hại. Trò chơi đặt ra **CÂU HỎI HƠN LÀ CÂU TRẢ LỜI**, bằng cách đơn giản nêu ra vấn đề và để người chơi tự hỏi làm thế nào để giải quyết, kết hợp với việc theo dõi sát sao sức khỏe hệ sinh thái một cách **LẶP LẠI** và **ĐAN XEN** với vòng lặp lối chơi cốt lõi là thu thập hoặc xây dựng (Hình 14).

![](img/fig-14.jpg)

*Hình 14. Eco. Một trò chơi máy tính của Strange Loop Games. Ảnh chụp màn hình lấy từ: https://store.steampowered.com/app/382310/Eco/.*

## Danh sách kiểm tra cho nhà thiết kế

::: {.tabcap}
*Bảng 16. Danh sách kiểm tra các nhiệm vụ cho nhà thiết kế.*
:::

| Nhiệm vụ | Đã xong |
| --- | --- |
| Cân nhắc từng trục trong bốn Trục Sáng tạo Nội dung Game, phát triển dựa trên loại trò chơi bạn muốn làm, và so sánh xem trò chơi có thể thay đổi như thế nào khi đặt ở hai đầu của mỗi trục. | |
| Thiết kế cơ chế cốt lõi cho trò chơi của bạn, tập trung vào việc người chơi làm gì và hành động đó thể hiện thông điệp bạn muốn truyền tải như thế nào. | |
| Hãy tưởng tượng bạn đang chơi phiên bản hoàn chỉnh của ý tưởng game, cân nhắc xem thiết kế hiện tại tác động thế nào đến cảm giác về quyền chủ động (agency), khả năng đồng cảm, phản hồi được cung cấp hoặc niềm vui tổng thể trong quá trình chơi. | |
| Xem lại bốn Chiến lược Thay đổi Thái độ và cân nhắc xem trò chơi của bạn đã có sẵn một hoặc nhiều cách tiếp cận nào trong số đó chưa. Nếu chưa, ý tưởng trò chơi có thể được điều chỉnh như thế nào để lồng ghép chúng vào? | |

![](img/ill-khi.png){.vix}

## Tài liệu tham khảo
::: {.biblio}
1. Abt, C. C. (1987). Serious games. University press of America.
:::

::: {.biblio}
2. Bogost, I. (2010). Persuasive games: The expressive power of videogames. MIT Press.
:::

::: {.biblio}
3. Bopp, J. A., Mekler, E. D., and Opwis, K. (2016). Negative emotion, positive experience? Emotionally moving moments in digital games. In Proceedings of the 2016 CHI conference on human factors in computing systems (pp. 2996- 3006).
:::

::: {.biblio}
4. Brathwaite, B., and Sharp, J. (2010). The mechanic is the message: A post mortem in progress. In Ethics and Game Design: Teaching Values Through Play (pp. 311-329). IGI Global.
:::

::: {.biblio}
5. Cohen, D. (2018). The development of play. Routledge.
:::

::: {.biblio}
6. Colace, F., De Santo, M., Pietrosanto, A., and Troiano, A. (2006). Work in progress: Bayesian networks for edutainment. In Proceedings. Frontiers in Education. 36th Annual Conference (pp. 13-14). IEEE.
:::

::: {.biblio}
7. Corti, K. (2006). Games-based Learning; a serious business application. Informe de PixelLearning, 34(6), 1-20.
:::

::: {.biblio}
8. De Meyer, K., Coren, E., McCaffrey, M., and Slean, C. (2020). Transforming the Stories We Tell about Climate Change: From “Issue” to “Action”. Environmental Research Letters 16, no. 1: 015002. https://doi.org/10.1088/1748-9326/abcd5a
:::

::: {.biblio}
9. Despain, W., & Ash, L. (2016). Designing for Ludonarrative Harmony. URL: https://www.academia.edu/34283487/Designing\_For\_Ludonarrative\_Harmony
:::

::: {.biblio}
10. Deterding, S., Dixon, D., Khaled, R., and Nacke, L. (2011). From game design elements to gamefulness: defining "gamification". In Proceedings of the 15th international academic MindTrek conference: Envisioning future media environments (pp. 9-15).
:::

::: {.biblio}
11. Devine, Patricia G. (1989). Stereotypes and prejudice: Their automatic and controlled components. Journal of Personality and Social Psychology 56.1: 5.
:::

::: {.biblio}
12. Djaouti, D., Alvarez, J., Jessel, J. P., and Rampnoux, O. (2011). Origins of serious games. In Serious games and edutainment applications (pp. 25-43). Springer, London.
:::

::: {.biblio}
13. Engelstein, G., and Shalev, I. (2022). Building Blocks of Tabletop Game Design: An Encyclopedia of Mechanisms. CRC Press.
:::

::: {.biblio}
14. Farber, M., and Schrier, K. (2017). The limits and strengths of using digital games as empathy machines. Mahatma Gandhi Institute of Education for Peace and Sustainable Development / UNESCO Working Paper 2017 – 05.
:::

::: {.biblio}
15. Flanagan, M. (2007). Locating play and politics: Real world games & activism. Leonardo Electronic Almanac, 16(2-3), 1-13.
:::

::: {.biblio}
16. Flanagan, M. (2009). Critical play: Radical game design. MIT press.
:::

::: {.biblio}
17. House of Lords. (2022). In our hands: behaviour change for climate and environmental goals. House of Lords Environment and Climate Change Committee, HL Paper 64.
:::

::: {.biblio}
18. Iacovides, I., and Cox, A. L. (2015). Moving beyond fun: Evaluating serious experience in digital games. In Proceedings of the 33rd Annual ACM Conference on Human Factors in Computing Systems (pp. 2245-2254).
:::

::: {.biblio}
19. Iten, G. H., Steinemann, S. T., & Opwis, K. (2017). To save or to sacrifice? Understanding meaningful choices in games. In Extended abstracts publication of the annual symposium on computer-human interaction in play (pp. 495-502).
:::

::: {.biblio}
20. Kapp, K. (2014). Game Element: Core Mechanic. Retrieved from: https://karlkapp.com/game-element-core-mechanic/
:::

::: {.biblio}
21. Kaufman, G., & Flanagan, M. (2015). A psychologically “embedded” approach to designing games for prosocial causes. Cyberpsychology: Journal of Psychosocial Research on Cyberspace, 9(3).
:::

::: {.biblio}
22. Khaled, R. (2018). Questions over answers: Reflective game design. In Playful disruption of digital media (pp. 3-27). Springer, Singapore.
:::

::: {.biblio}
23. Knowles, E. S., & Linn, J. A. (2004). Resistance and persuasion. Psychology Press.
:::

::: {.biblio}
24. Kudrowitz, B. M., & Wallace, D. R. (2010). The play pyramid: A play classification and ideation tool for toy design. International Journal of Arts and Technology, 3(1), 36–56.
:::

::: {.biblio}
25. Kumar, J., Herger, M., & Dam, R. (2020). Player-Centred Design: Moving Beyond User-Centred Design for Gamification. Retrieved from: https://www.interaction-design.org/literature/article/player-centred-designmoving-beyond-user-centred-design-for-gamification
:::

::: {.biblio}
26. Laamarti, F., Eid, M., & El Saddik, A. (2014). An overview of serious games. International Journal of Computer Games Technology, 2014.
:::

::: {.biblio}
27. Mochizuki, J., Magnuszewski, P., Pajak, M., Krolikowska, K., Jarzabek, L., & Kulakowska, M. (2021). Simulation games as a catalyst for social learning: The case of the water-food-energy nexus game. Global Environmental Change, 66, 102204.
:::

::: {.biblio}
28. Oliver, M. B., Bowman, N. D., Woolley, J. K., Rogers, R., Sherrick, B. I., and Chung, M. Y. (2016). Video games as meaningful entertainment experiences. Psychology of Popular Media Culture, 5(4), 390.
:::

::: {.biblio}
29. ReportLinker. (2022). Serious Games Global Market Report 2022. Retrieved from: https://www.reportlinker.com/p06325447/Serious-Games-Global-Market- Report.html?utm\_source=GNW
:::

::: {.biblio}
30. Ryan, R. M., Rigby, C. S., & Przybylski, A. (2006). The motivational pull of video games: A self-determination theory approach. Motivation and emotion, 30(4), 344-360.
:::

::: {.biblio}
31. Schell, J. (2008). The Art of Game Design: A book of lenses. CRC press.
:::

::: {.biblio}
32. Squire, K., and Jenkins, H. (2003). Harnessing the power of games in education. Insight, 3(1), 5-33.
:::

::: {.biblio}
33. Summers, N. (2018). 'Beyond Blue' is an educational game about saving the ocean. Retrieved from: https://www.engadget.com/2018-06-14-beyond-blueplanet-ocean-game.html
:::

::: {.biblio}
34. Susi, T., Johannesson, M., and Backlund, P. (2007). Serious games: An overview. Technical Report HS-IKI-TR-07-001. University of Skövde, Sweden.
:::

::: {.biblio}
35. Tekinbas, K. S., and Zimmerman, E. (2003). Rules of play: Game design fundamentals. MIT press.
:::

::: {.biblio}
36. Varma, N. and Liu, W. (2022) Potential of a Serious game in Teaching and Learning of Systems Thinking and System Dynamics in a Multi-disciplinary Classroom. In Emerging Pedagogies for Policy Education Insights from Asia. Edited by Nair S. and Varma N. Palgrave Macmillan.
:::

::: {.biblio}
37. Von Ahn, L. (2006). Games with a purpose. Computer, 39(6), 92-94.
:::

::: {.biblio}
38. Wilkinson, P. (2016). A brief history of serious games. Entertainment computing and serious games, 17-41.
:::
