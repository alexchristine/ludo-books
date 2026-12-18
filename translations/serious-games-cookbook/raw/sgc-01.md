=== FILE sgc-01 ===

# Giới thiệu

Chúng tôi xin giới thiệu *Serious Games Cookbook*, một tài liệu bao gồm hướng dẫn chi tiết về cách sử dụng serious game (game nghiêm túc), đồng thời nêu bật những khía cạnh quan trọng cần cân nhắc khi bạn tự thiết kế game cho riêng mình. Mọi nội dung trong Sổ tay đều hướng tới hai mục tiêu trọng tâm của tài liệu này:

1. Cung cấp một nguồn tài liệu để các nhà nghiên cứu, nhà phát triển và người thực hành bắt đầu sử dụng hoặc tự thiết kế serious game của riêng mình.
2. Mở rộng cuộc thảo luận về cách thiết kế serious game phục vụ thích ứng với biến đổi khí hậu và xây dựng khả năng chống chịu.

Serious Games Cookbook được xây dựng để đóng vai trò như chất keo kết nối mang tính thiết kế giữa chuyên môn lĩnh vực và hoạt động phát triển (Bảng 1). Bạn có kiến thức chuyên sâu về thích ứng với biến đổi khí hậu hoặc kỹ năng phát triển phần mềm, nhưng lại chưa chắc chắn về cách sử dụng hay thiết kế serious game sao cho hiệu quả? Vậy thì Sổ tay này được tạo ra dành cho bạn. Bảng sau thể hiện rõ nhất các nhóm độc giả mục tiêu của Sổ tay:

*Bảng 1. Các nhóm độc giả mục tiêu của Serious Games Cookbook.*

| Chuyên môn | Sử dụng & Thiết kế | Phát triển |
| --- | --- | --- |
| Những người có kiến thức chuyên ngành, muốn khám phá cách ứng dụng kiến thức đó vào trong game. | Những người muốn bắt đầu sử dụng serious game hoặc có kế hoạch tự thiết kế game cho riêng mình sẽ khai thác được nhiều giá trị nhất từ Serious Games Cookbook. | Những người có kiến thức về phát triển phần mềm/sản phẩm, muốn tạo ra một thứ gì đó cho một mục đích cụ thể. |

Thiết kế serious game là một kỹ năng mà Sổ tay dự định hướng dẫn từng bước, bắt đầu từ việc sử dụng một serious game cho đến khi tự tay tạo ra game của riêng bạn. Nhìn chung, chúng tôi hy vọng sẽ truyền cảm hứng và trao quyền để độc giả của Sổ tay tương tác một cách ý nghĩa với serious game, không chỉ trong lĩnh vực thích ứng với biến đổi khí hậu hay xây dựng khả năng chống chịu, mà còn ở nhiều lĩnh vực rộng lớn hơn.

#### Ghi chú: Serious Game là gì?

Serious game là những trò chơi được thiết kế cho mục đích vượt ra ngoài giải trí đơn thuần (ví dụ: đào tạo, quảng cáo, mô phỏng hoặc giáo dục) (Susi et al., 2007). Chúng tận dụng sức hấp dẫn lôi cuốn của trò chơi để thu hút người chơi phục vụ một mục đích cụ thể (Corti, 2006), chẳng hạn như làm cho việc học trở nên thú vị hơn hoặc giàu tính chiêm nghiệm hơn (Iacovides & Cox, 2015), bồi đắp tư duy hệ thống và kỹ năng giải quyết vấn đề (Varma and Liu, 2022), khuyến khích sự thấu cảm thông qua một góc nhìn mới (Flanagan, 2007), cho phép người chơi khám phá những tình huống bất khả thi về mặt vật lý (Squire & Jenkins, 2003), và giúp họ cùng nhau xây dựng những chiến lược khả thi nhằm đạt được tương lai mong muốn (Mochizuki et al., 2021).

## Cách sử dụng Serious Games Cookbook này

Đúng như tên gọi, cách tốt nhất để mô tả Serious Games Cookbook là xem nó như một cuốn "sổ tay công thức", cung cấp thông tin và hướng dẫn để bạn bắt đầu sử dụng hoặc thiết kế serious game. Sổ tay tập trung vào chủ đề biến đổi khí hậu, nhưng các nguyên lý trong đó có thể được áp dụng cho bất kỳ lĩnh vực nào. Các phần được sắp xếp theo trình tự để dẫn dắt bạn từng bước, kế thừa những bài học đã được trình bày ở các phần trước. Sổ tay được chia thành hai vai trò cốt lõi, mỗi vai trò tập trung vào một cách tiếp cận khác nhau đối với serious game.

*Bảng 2. Các vai trò trong Serious Games Cookbook.*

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

*Bảng 3. Nội dung trong chương Sử dụng Serious Game.*

| Danh mục | Mô tả |
| --- | --- |
| *Mục tiêu của cuộc chơi* | Khi quyết định sử dụng một serious game (dù trong bối cảnh giáo dục hay nghiên cứu), những mục tiêu bạn muốn người chơi đạt được trong lúc chơi sẽ quyết định bạn nên dùng game nào và vì sao. |
| *Lựa chọn game* | Làm thế nào để xác định nên sử dụng game nào? Đôi khi kết quả tốt nhất lại đến từ việc lấy những trò chơi sẵn có (dù là serious game hay không) rồi điều chỉnh hoặc định khung lại nội dung cho phù hợp hơn với thông điệp cốt lõi của bạn. Khía cạnh cân nhắc này bắt đầu bắc nhịp cầu nối giữa việc sử dụng serious game và việc thử tạo ra chúng. |
| *Điều phối game* | Sử dụng serious game không chỉ dừng lại ở việc chơi game, và chính cách trò chơi được giới thiệu với người chơi sẽ định hình kỳ vọng cũng như thái độ của họ khi bước vào buổi chơi. Tương tự, những gì diễn ra sau khi chơi đóng vai trò quan trọng trong việc khuyến khích suy ngẫm sau cuộc chơi hoặc đưa ra danh sách các bước tiếp theo khả thi. |

*Bảng 4. Nội dung trong chương Thiết kế Serious Game.*

| Danh mục | Mô tả |
| --- | --- |
| *Nội dung & chủ đề của game* | Một trong những lựa chọn đầu tiên cần đưa ra khi tạo một trò chơi là xác định dạng nội dung (từ hiện thực đến giả tưởng) và cách khai thác chủ đề (từ tường minh đến trừu tượng). |
| *Cơ chế chính là thông điệp* | Người chơi tương tác với trò chơi thông qua các cơ chế của nó, vì vậy các hệ thống của game nên hỗ trợ hoặc thể hiện trực tiếp thông điệp và chủ đề mà bạn muốn truyền tải. |
| *Luôn nghĩ đến người chơi* | Trong suốt quá trình phát triển game, bạn phải liên tục nhắc nhở bản thân về nhóm người chơi mục tiêu và cách mỗi quyết định thiết kế có thể tác động đến trải nghiệm tổng thể của người chơi. |
| *Các chiến lược thay đổi thái độ* | Khi tạo một trò chơi nhằm giúp người chơi hiểu về một chủ đề, có nhiều chiến lược có thể được lồng ghép vào game để khuyến khích sự chiêm nghiệm hoặc sự chuyển dịch về niềm tin và thái độ. |

## Bối cảnh ra đời của serious game

Trước khi đi sâu vào việc sử dụng hay thiết kế serious game, sẽ rất hữu ích nếu bạn hiểu về nhiều năm nghiên cứu đã tạo nền tảng giúp serious game phát triển mạnh mẽ. Nhưng rốt cuộc "serious game" là gì? Nghe có vẻ mâu thuẫn, bởi trò chơi vốn được kỳ vọng là phải vui. Một serious game hay thường *có* vui, nhưng nó không *chỉ* có vui. Cách hiểu được đồng thuận rộng rãi là serious game là những trò chơi được sử dụng cho các mục đích khác ngoài giải trí đơn thuần (Susi et al., 2007). Một vấn đề của định nghĩa này là không phải lúc nào cũng dễ dàng dán nhãn một trò chơi là "nghiêm túc" hay không: để biết một trò chơi có mục đích phi giải trí hay không đòi hỏi phải biết ý đồ của nhà thiết kế game (Laamarti et al., 2014). Tuy nhiên, nếu chính chúng ta là người thiết kế trò chơi — như điều mà Serious Games Cookbook hướng tới giúp bạn thực hiện — thì chúng ta đang chủ đích tạo ra các serious game.

Sự quan tâm dành cho serious game bắt nguồn từ khả năng tác động tích cực đến quá trình phát triển nhiều kỹ năng khác nhau ở người chơi, đồng thời cho phép người học trải nghiệm những tình huống bất khả thi trong đời thực vì lý do an toàn, chi phí, thời gian, v.v. (Corti, 2006; Squire & Jenkins, 2003; Susi et al., 2007), với tiềm năng giúp con người nhận thức rõ hơn về hoàn cảnh và thách thức thực tế của mình, hình dung những cách thức đạt được tương lai mong muốn và lập kế hoạch cho các bước đi nhằm chạm tới tương lai đó. Sự kết hợp các lợi thế này đã dẫn đến việc ứng dụng serious game trong giáo dục, đào tạo, quảng cáo, giao tiếp liên cá nhân và phát triển bền vững, mới chỉ kể sơ qua một vài lĩnh vực.

Lịch sử của serious game gắn liền một cách mật thiết với ngành nghiên cứu về sự chơi, có thể truy ngược về thời Plato (và thậm chí xa hơn nữa), người từng đề xuất rằng việc củng cố các hành vi trong trò chơi của trẻ em sẽ củng cố những hành vi tương tự khi trưởng thành (Wilkinson, 2016). Ủng hộ mối liên hệ giữa chơi và học, Jean Piaget nhận định rằng "chơi là công việc của tuổi thơ". Các nhà kinh tế học và khoa học chính trị bắt đầu quan tâm đến trò chơi như những mô hình mô phỏng hành vi con người vào khoảng giữa thế kỷ 20, dẫn đến sự ra đời của lý thuyết trò chơi. Mildred Parten, Johan Huizinga và Roger Caillois cũng nằm trong số những học giả nghiên cứu sự chơi từ góc độ xã hội học, lịch sử và văn hóa (Kudrowitz & Wallace, 2010), trước khi ngành nghiên cứu trò chơi (game studies hay "ludology") nổi lên vào thập niên 1980 khi máy tính và trò chơi kỹ thuật số ngày càng phổ biến. Dù rất khó xác định chính xác đâu là "serious game" đầu tiên, chúng ta có thể thấy serious game bắt nguồn từ một lịch sử lâu dài của việc lý thuyết hóa mối quan hệ giữa chơi và học. Bản thân thuật ngữ "serious games" được ghi nhận là do Clark Abt đặt ra khi ông làm việc tại một phòng thí nghiệm nghiên cứu của Hoa Kỳ trong thời kỳ Chiến tranh Lạnh (Abt, 1987). Công trình của Abt nhằm sử dụng trò chơi cho cả đào tạo lẫn giáo dục (Djaouti, 2011), mở đường cho sự phát triển của lĩnh vực serious game như chúng ta biết ngày nay.

Cũng đáng lưu ý một số thuật ngữ khác có phần giao thoa với "serious game". Chẳng hạn, "edutainment" (giáo dục kết hợp giải trí) là bất kỳ phương tiện truyền thông nào vừa mang tính giáo dục vừa tạo hứng thú (Colace et al., 2006); ngược lại, "serious game" chỉ đề cập đến trò chơi và bao gồm cả những mục đích khác ngoài giáo dục. Ngoài ra còn có "gamification" (game hóa), thường mang nghĩa sử dụng các yếu tố thiết kế game trong các bối cảnh phi game (Deterding et al., 2011), trái ngược với serious game vốn tập trung rõ ràng vào bối cảnh trò chơi. Sự khác biệt giữa gamification và serious game còn nằm ở cách thức đạt được "một mục tiêu". Gamification hàm ý sự cạnh tranh gắn với các mục tiêu cá nhân, trong khi việc chơi serious game thiên về sự hợp tác và giao tiếp để đạt được một mục tiêu chung. Cuối cùng là các trò chơi có mục đích — games with a purpose (GWaP) — nhằm giải quyết các bài toán mở quy mô lớn bằng cách huy động trí tuệ tập thể của con người (thông qua trò chơi). Tuy nhiên, chúng tôi cho rằng serious game khác với GWaP ở đối tượng cuối cùng hưởng lợi từ việc chơi. Serious game hướng đến việc người chơi rời khỏi trải nghiệm với một giá trị thu nhận được cho bản thân, trong khi với GWaP, chính các nhà phát triển hoặc các bên liên quan mới là người hưởng lợi từ việc trò chơi được chơi. Một số ví dụ về GWaP bao gồm Foldit (https://fold.it/) và Quick, Draw! (https://quickdraw.withgoogle.com/).

Vậy là bạn đã có một bức tranh khái lược về bối cảnh của serious game, từ nền tảng triết học cho đến lịch sử hình thành. Chúng tôi khuyến khích bạn tìm đọc bất kỳ tài liệu tham khảo nào được dẫn để hiểu sâu hơn về lĩnh vực này, tuy nhiên với mục đích của Serious Games Cookbook thì chừng đó đã đủ để bạn nắm bắt mạch nội dung. Đây là một thời điểm vô cùng hào hứng để tham gia vào lĩnh vực serious game, không chỉ vì tất cả những lợi ích mà chúng mang lại mà còn bởi tốc độ mở rộng nhanh chóng của ngành. Ví dụ, thị trường serious game được ước tính sẽ đạt 17,39 tỷ USD vào năm 2026 (ReportLinker, 2022). Thêm vào đó, trên phương diện nghiên cứu, số lượng công trình công bố đã tăng theo cấp số nhân kể từ thập niên 2010 (Laamarti et al., 2014). Lĩnh vực serious game vẫn đang tiếp tục phát triển, và với cuốn Sổ tay này, chúng tôi hy vọng có thể khích lệ bạn chung tay đóng góp bằng cách sử dụng và tự thiết kế trò chơi của riêng mình.

# Sử dụng Serious Game

Khi chúng tôi nhắc đến người sử dụng serious game, chúng tôi không nói đến người chơi mà là các nhà nghiên cứu, người thực hành và người điều phối — những người đưa trò chơi vào để tổ chức chơi. Serious Games Cookbook phác thảo một số cách tiếp cận để bắt đầu sử dụng serious game, từ việc thấu hiểu các mục tiêu của cuộc chơi khác nhau, những yếu tố cần cân nhắc khi lựa chọn game, cho đến cách lồng ghép trò chơi vào những hoạt động rộng hơn.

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

*Bảng 5. Các lĩnh vực sử dụng serious game.*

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

*Hình 1. Climania. Một trò chơi vật lý của Shtebunaev và Carter. Ảnh lấy từ: https://carboncopy.eco/initiatives/climania-the-climate-action-board-game.*

***Alba: A Wildlife Adventure - UsTwo games.*** Alba là một trò chơi phiêu lưu thế giới mở, trong đó người chơi khám phá thế giới để giải cứu động vật hoang dã, dọn dẹp rác thải và lập danh mục các loài động vật. Vì mang lại một trải nghiệm giàu tính vui chơi hơn, Alba phù hợp hơn với mục tiêu **NÂNG CAO NHẬN THỨC** về tác động của việc xả rác hoặc **GIÁO DỤC** về các loài động vật khác nhau, hơn là bất kỳ mục tiêu của cuộc chơi nào khác (Hình 2).

*Hình 2. Alba: A Wildlife Adventure. Một trò chơi máy tính của Ustwo Games. Ảnh chụp màn hình lấy từ: https://www.albawildlife.com/.*