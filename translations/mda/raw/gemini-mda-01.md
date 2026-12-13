=== FILE mda-01 ===
# MDA mda-01

Nguồn: [https://users.cs.northwestern.edu/~hunicke/MDA.pdf](https://users.cs.northwestern.edu/~hunicke/MDA.pdf) (Robin Hunicke, Marc LeBlanc, Robert Zubek, 2004; dịch với sự cho phép của tác giả)

[1] # MDA: Một cách tiếp cận hình thức đối với thiết kế game và nghiên cứu game

[2] Robin Hunicke, Marc LeBlanc, Robert Zubek

[3] ## Tóm tắt

[4] Trong bài báo này, chúng tôi trình bày khung lý thuyết MDA — viết tắt từ tiếng Anh của Cơ chế (Mechanics), Động lực (Dynamics) và Thẩm mỹ (Aesthetics) — được phát triển và giảng dạy trong khuôn khổ Hội thảo Thiết kế và Tinh chỉnh Game (Game Design and Tuning Workshop) tại Hội nghị Các nhà phát triển Game (Game Developers Conference), San Jose, giai đoạn 2001–2004.

[5] MDA là một cách tiếp cận hình thức để thấu hiểu game – nhằm thu hẹp khoảng cách giữa thiết kế và phát triển game, phê bình game và nghiên cứu kỹ thuật về game. Chúng tôi tin rằng phương pháp luận này sẽ làm rõ và củng cố quy trình lặp của các nhà phát triển, học giả cũng như nhà nghiên cứu, giúp mọi bên dễ dàng phân rã, nghiên cứu và thiết kế một phạm vi rộng lớn các bản thiết kế game cũng như sản phẩm tạo tác game.

[6] ## Giới thiệu

[7] Mọi sản phẩm tạo tác đều được tạo ra trong một phương pháp luận thiết kế nhất định. Dù là chế tạo một nguyên mẫu vật lý, kiến trúc một giao diện phần mềm, xây dựng một lập luận hay triển khai một chuỗi thí nghiệm có đối chứng – các phương pháp luận thiết kế đều dẫn dắt quá trình tư duy sáng tạo và giúp bảo đảm chất lượng công việc.

[8] Cụ thể, các phân tích lặp, định tính và định lượng hỗ trợ nhà thiết kế theo hai cách quan trọng. Chúng giúp nhà thiết kế phân tích kết quả cuối cùng để hoàn thiện khâu triển khai, đồng thời phân tích khâu triển khai để hoàn thiện kết quả. Bằng cách tiếp cận bài toán từ cả hai góc độ, nhà thiết kế có thể cân nhắc một phạm vi rộng lớn các khả năng và mối liên hệ phụ thuộc lẫn nhau.

[9] Điều này đặc biệt quan trọng khi làm việc với game máy tính và game điện tử, nơi sự tương tác giữa các hệ thống con được lập trình tạo ra những hành vi phức tạp, năng động (và thường khó lường). Các nhà thiết kế và nhà nghiên cứu cần cân nhắc kỹ lưỡng những mối phụ thuộc lẫn nhau này trước khi thực hiện thay đổi, còn giới học giả phải nhận diện được chúng trước khi đưa ra kết luận về bản chất của trải nghiệm được tạo ra.

[10] Trong bài báo này, chúng tôi trình bày khung lý thuyết MDA (viết tắt của Cơ chế, Động lực và Thẩm mỹ), được phát triển và giảng dạy trong khuôn khổ Hội thảo Thiết kế và Tinh chỉnh Game tại Hội nghị Các nhà phát triển Game, San Jose, giai đoạn 2001–2004 [LeBlanc, 2004a]. MDA là một cách tiếp cận hình thức để thấu hiểu game – nhằm thu hẹp khoảng cách giữa thiết kế và phát triển game, phê bình game và nghiên cứu kỹ thuật về game. Chúng tôi tin rằng phương pháp luận này sẽ làm rõ và củng cố quy trình lặp của các nhà phát triển, học giả cũng như nhà nghiên cứu, giúp mọi bên dễ dàng phân rã, nghiên cứu và thiết kế một phạm vi rộng lớn các bản thiết kế game cũng như sản phẩm tạo tác game.

[11] ## Hướng tới một khung lý thuyết toàn diện

[12] Thiết kế và sáng tác game diễn ra ở nhiều cấp độ, và lĩnh vực nghiên cứu, phát triển game quy tụ những con người đến từ các nền tảng sáng tạo và học thuật đa dạng. Dù việc tập trung vào một mảng chuyên môn thường là cần thiết, mọi cá nhân, bất kể thuộc ngành nào, đến một lúc nào đó đều phải cân nhắc các vấn đề nằm ngoài phạm vi chuyên môn của mình: các cơ chế nền tảng của hệ thống game, mục tiêu thiết kế bao trùm, hay kết quả trải nghiệm mong muốn của lối chơi.

[13] Các lập trình viên và nhà nghiên cứu AI cũng không phải ngoại lệ. Những quyết định tưởng chừng nhỏ nhặt về dữ liệu, biểu diễn, thuật toán, công cụ, hệ thuật ngữ và phương pháp luận đều sẽ tác động ngược lên các tầng trên, định hình lối chơi cuối cùng. Tương tự, mọi trải nghiệm người dùng mong muốn rốt cuộc cũng phải bắt nguồn từ đâu đó trong mã nguồn. Khi game ngày càng tạo ra những hành vi tác tử, đối tượng và hệ thống phức tạp hơn, AI và thiết kế game đang hòa quyện làm một.

[14] Tính nhất quán mang tính hệ thống xuất hiện khi các ràng buộc xung đột được dung hòa, và từng bộ phận của game có thể liên kết với nhau thành một chỉnh thể. Việc phân rã, thấu hiểu và kiến tạo tính nhất quán ấy đòi hỏi khả năng di chuyển xuyên suốt mọi cấp độ trừu tượng – chuyển dịch trôi chảy từ hệ thống và mã nguồn, sang nội dung và trải nghiệm chơi, rồi quay ngược trở lại.

[15] Chúng tôi đề xuất khung lý thuyết MDA như một công cụ giúp các nhà thiết kế, nhà nghiên cứu và học giả thực hiện sự chuyển dịch này.

[16] ## MDA

[17] Game được tạo ra bởi các nhà thiết kế/đội ngũ phát triển và được tiêu thụ bởi người chơi. Chúng được mua, sử dụng rồi cuối cùng bị bỏ đi như hầu hết các mặt hàng tiêu dùng khác.

[18] [FIG1] Quá trình sản xuất và tiêu thụ các sản phẩm tạo tác game.

[19] Điểm khác biệt giữa game và các sản phẩm giải trí khác (như sách, âm nhạc, phim ảnh và kịch nói) nằm ở chỗ việc tiêu thụ game tương đối khó lường. Chuỗi sự kiện diễn ra trong quá trình trải nghiệm lối chơi cũng như kết cục của chúng đều chưa thể biết trước tại thời điểm sản phẩm hoàn thiện.

[20] Khung lý thuyết MDA hình thức hóa quá trình tiêu thụ game bằng cách tách chúng thành các thành phần riêng biệt: Luật chơi, Hệ thống, “Vui”. …và thiết lập các thành phần tương ứng về mặt thiết kế: Cơ chế, Động lực, Thẩm mỹ.

[21] [FIG2] Luật chơi, Hệ thống, “Vui” và các thành phần tương ứng về mặt thiết kế: Cơ chế, Động lực, Thẩm mỹ.

[22] **Cơ chế** mô tả các thành phần cụ thể của game, ở cấp độ biểu diễn dữ liệu và thuật toán.

[23] **Động lực** mô tả hành vi thời gian thực của các cơ chế khi tác động lên đầu vào của người chơi và đầu ra của nhau theo thời gian.

[24] **Thẩm mỹ** mô tả những phản ứng cảm xúc mong muốn được gợi lên ở người chơi khi họ tương tác với hệ thống game.

[25] Nền tảng cốt lõi của khung lý thuyết này là quan niệm cho rằng game giống sản phẩm tạo tác hơn là phương tiện truyền thông. Nói cách khác, nội dung của một game chính là hành vi của nó – chứ không phải dòng nội dung đa phương tiện mà nó truyền tải tới người chơi.

[26] Nhìn nhận game như những sản phẩm tạo tác được thiết kế giúp định khung chúng như các hệ thống kiến tạo hành vi thông qua tương tác. Cách nhìn này hỗ trợ các quyết định thiết kế và phân tích rõ ràng hơn ở mọi cấp độ nghiên cứu và phát triển.

[27] ## Phân tích chi tiết MDA

[28] ### MDA như một lăng kính

[29] Mỗi thành phần của khung lý thuyết MDA có thể được xem như một “lăng kính” hay một “góc nhìn” đối với game – tách biệt nhau, nhưng có mối liên hệ nhân quả chặt chẽ [LeBlanc, 2004b].

[30] [FIG3] Nhà thiết kế và người chơi mỗi bên có một góc nhìn khác nhau.

[31] Từ góc nhìn của nhà thiết kế, các cơ chế sinh ra hành vi động của hệ thống, từ đó dẫn tới những trải nghiệm thẩm mỹ cụ thể. Từ góc nhìn của người chơi, thẩm mỹ định hình sắc thái chung, được hiện thực hóa qua các động lực có thể quan sát được và cuối cùng là các cơ chế có thể vận hành.

[32] Khi làm việc với game, việc cân nhắc cả góc nhìn của nhà thiết kế lẫn người chơi là vô cùng hữu ích. Nó giúp chúng ta quan sát xem ngay cả những thay đổi nhỏ ở một tầng cũng có thể tạo hiệu ứng dây chuyền sang các tầng khác như thế nào. Ngoài ra, tư duy đặt người chơi làm trung tâm còn khuyến khích thiết kế hướng trải nghiệm (thay vì hướng tính năng).

[33] Vì lẽ đó, chúng tôi bắt đầu khảo sát của mình bằng phần bàn luận về Thẩm mỹ, tiếp nối với Động lực, và kết thúc ở lớp Cơ chế nền tảng.

[34] ## Thẩm mỹ

[35] Điều gì làm nên một game “vui”? Làm sao chúng ta nhận diện được một kiểu vui cụ thể khi bắt gặp nó? Bàn luận về game và việc chơi vốn khó khăn bởi vốn từ vựng chúng ta sử dụng còn tương đối hạn chế.

[36] Khi mô tả thẩm mỹ của một game, chúng tôi muốn thoát khỏi những từ ngữ chung chung như “vui” và “lối chơi” để hướng tới một hệ thuật ngữ có định hướng rõ ràng hơn. Hệ thuật ngữ này bao gồm, nhưng không giới hạn ở, bảng phân loại dưới đây:

[37] 1. **Cảm giác**: Game như một thú vui giác quan

[38] 2. **Tưởng tượng**: Game như một thế giới giả tưởng

[39] 3. **Tự sự**: Game như một vở kịch

[40] 4. **Thử thách**: Game như một đường vượt chướng ngại vật

[41] 5. **Gắn kết cộng đồng**: Game như một khuôn khổ xã hội

[42] 6. **Khám phá**: Game như một vùng đất chưa được vẽ bản đồ

[43] 7. **Biểu đạt**: Game như một hành trình tự khám phá bản thân

[44] 8. **Đắm chìm theo thói quen**: Game như một thú tiêu khiển

[45] Chẳng hạn, hãy xét các game *Charades*, *Quake*, *The Sims* và *Final Fantasy*. Dù mỗi game đều “vui” theo cách riêng, sẽ giàu thông tin hơn nhiều nếu ta xem xét các thành phần thẩm mỹ tạo nên trải nghiệm người chơi tương ứng của chúng:

[46] - *Charades*: Gắn kết cộng đồng, Biểu đạt, Thử thách.

[47] - *Quake*: Thử thách, Cảm giác, Cạnh tranh, Tưởng tượng.

[48] - *The Sims*: Khám phá, Tưởng tượng, Biểu đạt, Tự sự.

[49] - *Final Fantasy*: Tưởng tượng, Tự sự, Biểu đạt, Khám phá, Thử thách, Đắm chìm theo thói quen.

[50] Ở đây, ta thấy mỗi game đều theo đuổi nhiều mục tiêu thẩm mỹ ở các mức độ khác nhau. *Charades* nhấn mạnh Gắn kết cộng đồng hơn là Thử thách; *Quake* lấy Thử thách làm yếu tố chủ đạo của lối chơi. Và dù không tồn tại một Lý thuyết Thống nhất Lớn về game hay một công thức nào chỉ rõ sự kết hợp và tỷ lệ giữa các yếu tố để tạo ra cảm giác “vui”, bảng phân loại này giúp chúng ta mô tả game, làm sáng tỏ cách thức và lý do vì sao các game khác nhau lại hấp dẫn những người chơi khác nhau, hoặc hấp dẫn cùng một người chơi ở những thời điểm khác nhau.

[51] ### Mô hình Thẩm mỹ

[52] Sử dụng hệ thuật ngữ thẩm mỹ như một chiếc la bàn, chúng ta có thể xây dựng các mô hình cho lối chơi. Những mô hình này giúp ta mô tả các động lực và cơ chế trong lối chơi.

[53] Ví dụ: *Charades* và *Quake* đều mang tính cạnh tranh. Chúng thành công khi các đội hoặc người chơi trong những game này thực sự dồn tâm huyết và cảm xúc vào việc đánh bại đối phương. Điều này đòi hỏi người chơi phải có đối thủ (trong *Charades*, các đội đấu với nhau; trong *Quake*, người chơi đấu với đối thủ do máy điều khiển) và mọi bên đều khao khát chiến thắng.

[54] Dễ thấy rằng việc hỗ trợ lối chơi đối kháng và cung cấp phản hồi rõ ràng về việc ai đang dẫn trước là điều thiết yếu đối với các game mang tính cạnh tranh. Nếu người chơi không thấy điều kiện chiến thắng rõ ràng, hoặc cảm thấy mình không thể nào thắng nổi, game lập tức trở nên kém hấp dẫn đi rất nhiều.

[55] ## Động lực

[56] Động lực vận hành nhằm kiến tạo nên các trải nghiệm thẩm mỹ. Chẳng hạn, thử thách được tạo ra bởi những yếu tố như áp lực thời gian và lối chơi của đối thủ. Gắn kết cộng đồng có thể được khuyến khích bằng cách chia sẻ thông tin giữa một số thành viên nhất định trong một phiên chơi (một đội) hoặc đặt ra những điều kiện chiến thắng khó đạt được nếu hành động đơn lẻ (như chiếm căn cứ địch).

[57] Biểu đạt bắt nguồn từ những động lực khuyến khích từng cá nhân để lại dấu ấn riêng: các hệ thống mua sắm, chế tạo hay tích lũy vật phẩm trong game; thiết kế, xây dựng và chỉnh sửa màn chơi hay thế giới; cũng như tạo ra các nhân vật độc đáo, mang đậm dấu ấn cá nhân. Kịch tính nảy sinh từ những động lực thúc đẩy sự leo thang căng thẳng, khoảnh khắc giải tỏa và đoạn kết lắng đọng.

[58] ### Mô hình Động lực

[59] Tương tự như với thẩm mỹ, chúng tôi muốn phần bàn luận về động lực giữ được tính cụ thể cao nhất có thể. Bằng cách xây dựng các mô hình dự đoán và mô tả động lực của lối chơi, ta có thể tránh được một số cạm bẫy thiết kế phổ biến.

[60] Ví dụ, mô hình 2 viên xúc xắc sáu mặt sẽ giúp ta xác định thời gian trung bình để một người chơi đi hết một vòng bàn cờ trong *Monopoly*, dựa trên xác suất của các lần tung xúc xắc khác nhau.

[61] [FIG4] Phân bố xác suất của biến ngẫu nhiên 2D6.

[62] [FIG5] Một bộ điều nhiệt đóng vai trò như một hệ thống phản hồi.

[63] Tương tự, chúng ta có thể nhận diện các hệ thống phản hồi trong lối chơi để xác định xem những trạng thái hay thay đổi cụ thể ảnh hưởng ra sao đến trạng thái tổng thể của lối chơi. Trong *Monopoly*, khi người dẫn đầu (hoặc những người dẫn đầu) ngày càng giàu có, họ có thể gây thiệt hại cho người chơi khác với hiệu quả ngày một cao. Những người chơi nghèo hơn thì ngày càng nghèo đi.

[64] [FIG6] Hệ thống phản hồi trong Monopoly.

[65] Khi khoảng cách ngày càng nới rộng, chỉ còn lại rất ít (và đôi khi chỉ duy nhất một) người chơi thực sự còn hứng thú nhập cuộc. Kịch tính và quyền tự quyết đều biến mất.

[66] Vận dụng hiểu biết về thẩm mỹ và động lực, ta có thể hình dung ra những cách khắc phục *Monopoly* – hoặc thưởng cho những người chơi tụt lại phía sau để giữ họ ở khoảng cách hợp lý so với nhóm dẫn đầu, hoặc khiến việc tiến xa hơn trở nên khó khăn hơn đối với những người chơi giàu có. Dĩ nhiên – điều này có thể ảnh hưởng đến khả năng tái hiện thực tế của hoạt động độc quyền trong game – nhưng thực tế không phải lúc nào cũng “vui”.

[67] ## Cơ chế

[68] Cơ chế là các hành động, hành vi và phương thức điều khiển khác nhau được trao cho người chơi trong bối cảnh của một game. Cùng với nội dung của game (màn chơi, tài nguyên đồ họa, âm thanh, v.v.), các cơ chế nâng đỡ toàn bộ động lực của lối chơi.

[69] Chẳng hạn, cơ chế của các game bài bao gồm xáo bài, ăn lượt bài và đặt cược – từ đó có thể nảy sinh những động lực như đánh lừa (bluffing). Cơ chế của các game bắn súng bao gồm vũ khí, đạn dược và điểm hồi sinh – đôi khi dẫn tới những hiện tượng như phục kích và bắn tỉa. Cơ chế của môn golf bao gồm bóng, gậy, bẫy cát và hồ nước – đôi khi dẫn tới những cây gậy bị gãy hoặc bị ném xuống nước.

[70] Điều chỉnh cơ chế của một game giúp chúng ta tinh chỉnh động lực tổng thể của nó. Hãy quay lại ví dụ *Monopoly*. Các cơ chế hỗ trợ người chơi tụt hậu có thể bao gồm tiền thưởng hoặc “trợ cấp” cho người chơi nghèo, và hình phạt hoặc “thuế” đối với người chơi giàu – chẳng hạn được tính khi đi qua ô Bắt đầu (Go), khi ra tù, hoặc khi nắm giữ các khối độc quyền vượt quá một ngưỡng giá trị nhất định. Bằng cách áp dụng những thay đổi như vậy vào luật chơi nền tảng, ta có thể giữ cho những người chơi tụt lại vẫn còn khả năng cạnh tranh và duy trì hứng thú lâu hơn.

[71] Một giải pháp khác cho tình trạng thiếu kịch tính ở những ván *Monopoly* kéo dài là bổ sung các cơ chế thúc đẩy áp lực thời gian và đẩy nhanh nhịp độ ván chơi. Chẳng hạn, làm hao hụt tài nguyên theo thời gian bằng một mức thuế cố định (để người chơi phải chi tiêu nhanh), nhân đôi toàn bộ tiền thu từ các khối độc quyền (để nhanh chóng phân hóa thứ hạng người chơi), hoặc phân bổ ngẫu nhiên mọi bất động sản dưới một ngưỡng giá trị nhất định.

[72] ### Tinh chỉnh

[73] Rõ ràng, bước cuối cùng trong phần phân tích *Monopoly* của chúng ta liên quan đến playtest và tinh chỉnh. Bằng cách điều chỉnh lặp đi lặp lại mức phạt, thuế suất hay các ngưỡng thưởng phạt, ta có thể hoàn thiện lối chơi của *Monopoly* cho đến khi đạt được sự cân bằng.

[74] Trong quá trình tinh chỉnh, hệ thuật ngữ và các mô hình thẩm mỹ giúp chúng ta diễn đạt rành mạch mục tiêu thiết kế, thảo luận về khiếm khuyết của game và đo lường tiến độ tinh chỉnh. Nếu các loại thuế trong *Monopoly* đòi hỏi những phép tính phức tạp, ta có thể đang làm tổn hại đến mức độ gắn bó của người chơi khi khiến họ khó theo dõi lượng tiền mặt, và theo đó là tiến trình chung hay vị thế cạnh tranh của mình.

[75] Tương tự, các mô hình động lực giúp chúng ta chỉ ra chính xác vấn đề đang bắt nguồn từ đâu. Sử dụng mô hình D6, ta có thể đánh giá các thay đổi đề xuất đối với kích thước hoặc bố cục bàn cờ, qua đó xác định những điều chỉnh ấy sẽ kéo dài hay rút ngắn thời lượng một ván chơi.

[76] ## Ứng dụng MDA vào thực tiễn

[77] Bây giờ, hãy xem xét việc phát triển hoặc cải thiện thành phần AI của một game. Người ta thường dễ có xu hướng lý tưởng hóa các thành phần AI như những cơ chế hộp đen mà về mặt lý thuyết có thể lắp ghép vào nhiều dự án khác nhau một cách tương đối dễ dàng. Nhưng như khung lý thuyết đã chỉ ra, các thành phần của game không thể được đánh giá *in vacuo*, tách rời khỏi tác động của chúng lên hành vi hệ thống và trải nghiệm người chơi.

[78] ### Vòng thiết kế thứ nhất

[79] Hãy xét ví dụ về một game trông trẻ (Babysitting) [Hunicke, 2004]. Quản lý của bạn quyết định rằng sẽ rất hữu ích nếu làm nguyên mẫu một AI đơn giản dựa trên game cho trò đuổi bắt. Người chơi sẽ vào vai một người trông trẻ, có nhiệm vụ tìm và dỗ một em bé đi ngủ. Bản demo được thiết kế để phô diễn các nhân vật biểu cảm đơn giản (như một em bé), hướng tới các game dành cho trẻ em từ 3–7 tuổi.

[80] Mục tiêu thẩm mỹ của bản thiết kế này là gì? Sự tìm tòi và khám phá có lẽ quan trọng hơn thử thách. Do đó, động lực ở đây không được tối ưu cho “chiến thắng” hay “cạnh tranh”, mà nhằm giúp em bé bộc lộ những cảm xúc như ngạc nhiên, sợ hãi và háo hức.

[81] Các chỗ trốn có thể được gắn nhãn thủ công, đường đi giữa chúng được mã hóa cứng; phần lớn logic game sẽ dành cho việc điều hướng em bé xuất hiện trong tầm mắt và tạo ra những phản ứng giống trẻ nhỏ. Cơ chế lối chơi sẽ bao gồm trò chuyện với em bé (“Thấy rồi nhé!” hoặc “Ú òa!”), đuổi theo em bé (bằng hình đại diện hoặc bằng chuột), rón rén tiếp cận, chạm bắt, v.v.

[82] ### Vòng thiết kế thứ hai

[83] Giờ hãy xét một biến thể của cùng bản thiết kế đó – được xây dựng để gắn với một thương hiệu như “Rugrats” của Nickelodeon và nhắm tới các bé gái từ 7–12 tuổi. Về mặt thẩm mỹ, game cần tạo cảm giác thử thách hơn – có thể có thêm một yếu tố tự sự nào đó (đòi hỏi nhiều “màn chơi”, mỗi màn mở ra một mảnh ghép mới của câu chuyện và các nhiệm vụ đi kèm).

[84] Về mặt động lực, người chơi lúc này có thể theo dõi và tương tác với nhiều nhân vật cùng lúc. Ta có thể bổ sung các cơ chế áp lực thời gian (ví dụ: dỗ tất cả các bé đi ngủ trước 9 giờ tối), thêm vào một “hệ số bừa bộn” hoặc theo dõi cảm xúc nhân vật (tã bẩn khiến bé khóc, bé khóc làm bạn bị trừ điểm), v.v.

[85] Với bản thiết kế này, các đường đi tĩnh sẽ không còn đủ đáp ứng – và có lẽ nên để các em bé tự chọn chỗ trốn cho mình. Liệu mỗi em bé có đặc điểm, khả năng hay thử thách riêng biệt không? Nếu có, chúng sẽ bộc lộ những khác biệt ấy cho người chơi bằng cách nào? Chúng sẽ theo dõi trạng thái nội tại, suy luận về thế giới xung quanh, về các em bé khác và về người chơi ra sao? Người chơi sẽ được yêu cầu thực hiện những loại nhiệm vụ và hành động nào?

[86] ### Vòng thiết kế thứ ba

[87] Cuối cùng, chúng ta có thể hình dung chính trò đuổi bắt đó ở dạng một game mô phỏng quân sự chiến thuật hoàn chỉnh – tương tự như *Splinter Cell* hay *Thief*. Đối tượng mục tiêu lúc này là nam giới từ 14–35 tuổi.

[88] Mục tiêu thẩm mỹ giờ đây mở rộng thêm yếu tố tưởng tượng (nhập vai lực lượng tinh nhuệ quân đội săn lùng gián điệp hoặc một tên đạo chích săn tìm chiến lợi phẩm) và thử thách có thể tiệm cận với đắm chìm theo thói quen. Bên cạnh một cốt truyện dày đặc âm mưu và kịch tính, người chơi sẽ kỳ vọng vào hoạt động phối hợp nhịp nhàng từ phía đối thủ – nhưng có lẽ sẽ ít biểu lộ cảm xúc hơn nhiều. Nếu có, các tác tử nên biểu hiện nỗi sợ hãi và ghê tởm ngay khi vừa cảm nhận được dấu hiệu hiện diện của người chơi.

[89] Động lực có thể bao gồm khả năng tích lũy hoặc mua sắm vũ khí mạnh và trang thiết bị gián điệp, cũng như phát triển chiến thuật và kỹ thuật để di chuyển lén lút, đánh lừa, lẩn tránh và tẩu thoát. Cơ chế bao gồm cây công nghệ và cây kỹ năng đồ sộ, nhiều chủng loại đơn vị địch khác nhau, cùng các màn chơi hay khu vực có phạm vi cơ động, tầm nhìn và trường quan sát biến thiên đa dạng, v.v.

[90] Các tác tử trong không gian này, ngoài việc phối hợp di chuyển và tấn công, còn phải xử lý một phạm vi rộng lớn dữ liệu cảm giác. Khả năng suy luận về vị trí và ý đồ của người chơi cần tạo ra thử thách, nhưng vẫn thúc đẩy thành công chung của họ. Liệu kẻ địch có thể vượt qua chướng ngại vật và di chuyển qua địa hình phức tạp không, hay bạn sẽ để chúng “ăn gian”? Liệu sự lan truyền âm thanh có “chân thực” không, hay chỉ cần các phép đo đơn giản dựa trên khoảng cách là đủ?

[91] ### Tổng kết phần ứng dụng

[92] Ở đây ta thấy rằng chỉ những thay đổi đơn giản trong yêu cầu thẩm mỹ của một game cũng sẽ kéo theo các thay đổi về mặt cơ chế cho AI ở nhiều cấp độ – đôi khi đòi hỏi phát triển những hệ thống hoàn toàn mới cho việc điều hướng, suy luận và giải quyết vấn đề chiến lược.

[93] Ở chiều ngược lại, ta cũng thấy rằng không hề tồn tại những “cơ chế AI” tách biệt – trí thông minh hay tính nhất quán nảy sinh từ sự tương tác giữa logic AI và logic lối chơi. Sử dụng khung lý thuyết MDA, chúng ta có thể lập luận một cách tường minh về các mục tiêu thẩm mỹ, rút ra các động lực hỗ trợ những mục tiêu ấy, rồi từ đó khoanh vùng phạm vi cơ chế cho phù hợp.

[94] ## Kết luận

[95] MDA hỗ trợ một cách tiếp cận hình thức và có tính lặp đối với thiết kế và tinh chỉnh. Nó cho phép chúng ta lập luận tường minh về các mục tiêu thiết kế cụ thể, đồng thời dự báo tác động của những thay đổi lên từng khía cạnh của khung lý thuyết cũng như lên các bản thiết kế và bản triển khai thu được.

[96] Bằng cách di chuyển qua lại giữa ba cấp độ trừu tượng của MDA, chúng ta có thể khái niệm hóa hành vi động của các hệ thống game. Thấu hiểu game như những hệ thống động giúp ta phát triển các kỹ thuật cho quá trình thiết kế và cải tiến lặp – cho phép kiểm soát các kết quả ngoài ý muốn và tinh chỉnh để đạt được hành vi mong muốn.

[97] Ngoài ra, bằng cách hiểu rõ những quyết định hình thức về lối chơi tác động như thế nào đến trải nghiệm người dùng cuối, chúng ta có thể phân rã trải nghiệm ấy tốt hơn, từ đó dùng nó làm chất liệu thúc đẩy các bản thiết kế, nghiên cứu và công trình phê bình mới.
