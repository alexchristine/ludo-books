=== FILE ldb-27 ===
<<<PAGE process/blockout/wayfinding.md>>>
# Định hướng (Wayfinding)

di chuyển của người chơi, cách "dẫn dắt" người chơi đi qua một level (màn chơi)

## Định hướng là gì?

**Định hướng (wayfinding)** là khi người chơi xác định được mình đang ở đâu trong level **(xác định vị trí — orientation)** và/hoặc tìm ra lộ trình đi tới đích **(điều hướng — navigation)**.

Hầu hết các level designer đều hướng tới việc để người chơi tự định hướng trong thế giới game một cách "tự nhiên" trong tâm thế "đắm chìm" với mức độ mất phương hướng hay ức chế tối thiểu, đồng thời trùng khớp với (các) [đường chính (critical path)](L14) mà nhà thiết kế dự định. Phong cách này cân bằng giữa tính tự nhiên, sự hợp lý với nét tinh tế. Nhưng thường gặp hơn cả, mục tiêu lại là màn trình diễn của sự tinh tế giả tạo -- những chi tiết hữu ích có vẻ tinh tế (với ai đó, ở đâu đó?) nhưng thực chất lại quá đỗi lộ liễu với phần lớn người chơi.

(nhúng video?)

## Định hướng so với dẫn dắt

Nhiều thập kỷ giáo điều trong ngành của các level designer vẫn khẳng định rằng mục tiêu của level design là thao túng / đánh lừa người chơi để họ "cảm thấy mình thông minh" trong khi "vô thức" đi theo đường chính... và trước quan điểm đó, chúng tôi nói: *không, dừng lại đi! Chúng ta có thể thôi nghĩ theo kiểu này được không?*

Lừa dối không phải là một cách ứng xử hiệu quả với người chơi, và nó dựng nên một thuyết tâm trí sai lầm về cách người chơi thực sự chơi game:

Người chơi thường cố tình né tránh [đường chính](L14) mà họ nhận ra, để khám phá các khu vực phụ và tiến triển trong game theo nhịp độ của riêng mình. Trong các game thế giới mở và nhiều người chơi (multiplayer), người chơi di chuyển đan xen qua lại cùng một không gian hết lần này đến lần khác một cách phi tuyến tính, không hề có một mục tiêu tĩnh duy nhất bất biến nào để luôn dẫn dắt họ hướng tới. Và rồi đôi khi người chơi chỉ muốn phớt lờ gameplay để thư giãn, tụ tập trong một không gian ảo, dành thời gian với bạn bè, hoặc thậm chí phá game rồi đăng mấy video nghịch ngợm ngớ ngẩn lên mạng.

Tất cả những cách đó đều là cách chơi hợp lệ. Hãy rời xa cái ảo tưởng áp đặt kỳ quặc (và rờn rợn) của nhà thiết kế về việc âm thầm kiểm soát tâm trí người chơi để bắt họ chơi theo ý chúng ta muốn.

(ảnh)

Thay vào đó, hãy nghĩ theo hướng này: **chúng ta đang đồng sáng tạo trải nghiệm game cùng người chơi, và mục tiêu của chúng ta là cung cấp các công cụ cùng thông tin để giúp họ sử dụng level của mình.** 

Đôi khi bám sát đường chính sẽ rất vui, và đôi khi phớt lờ nó lại vui hơn. Đôi khi có nhiều thông tin là tốt, và đôi khi ít thông tin lại hay hơn. Đôi khi một tập hợp giải pháp chật hẹp có thể gây ức chế hoặc giả tạo, và đôi khi việc giới hạn lựa chọn lại mang đến trải nghiệm tốt hơn.

Chúng tôi cho rằng dẫn dắt người chơi là một cách hiểu sai lệch về cách con người sử dụng level và không gian ảo. "Dẫn dắt người chơi" không tính đến cách người chơi tự tổ chức cuộc chơi của chính họ. Trong khi đó, định hướng là thuật ngữ tiêu chuẩn trong kiến trúc và thiết kế khả dụng, đồng thời nhấn mạnh tính chủ động của người chơi (tự TÌM đường — way-FINDING) và vai trò đồng tác giả tích cực của họ trong việc tạo nên [dòng chảy (flow)](L10).

## Lý thuyết về định hướng

Đã có rất nhiều nghiên cứu xuyên suốt các lĩnh vực kiến trúc, tâm lý học môi trường, địa lý hành vi và thiết kế về cách con người di chuyển trong không gian. Dù rõ ràng con người đi qua không gian ảo khác với không gian thế giới thực, chúng tôi hy vọng / hình dung rằng quá trình tư duy trong tâm trí là tương tự nhau.

### Tâm lý học

Con người hình thành các **bản đồ tư duy (mental maps)** để biểu diễn không gian về mặt khái niệm.

* Đường đi (Paths) - những con đường được dùng để di chuyển qua lại
* Ranh giới (Edges) - những tuyến đường xác định biên giới và điểm ngắt của sự liên tục
* Khu vực (Districts) - những vùng có chung các đặc điểm tương đồng
* Nút giao (Nodes) - những điểm giao cắt nổi bật của các tuyến đường như quảng trường hay ngã ba, ngã tư
* Cột mốc (Landmarks) - những thực thể dễ nhận diện được dùng làm điểm quy chiếu, thường là các vật thể vật lý

trí nhớ ngắn hạn so với trí nhớ dài hạn

**Ước tính vị trí / tích hợp lộ trình (Dead reckoning / path integration)** là một phương pháp đoán và theo dõi vị trí hiện tại của bạn khi không có cột mốc (landmark) nào khả dụng. Bạn có thể ước lượng vị trí hiện tại bằng cách (1) xác định hướng và điểm xuất phát, và (2) ngoại suy theo hướng di chuyển, tốc độ và thời gian đi lại. Thủy thủ và hoa tiêu hàng không từng phụ thuộc nặng nề vào các phép tính dead reckoning trước khi có radio và vệ tinh, và ngay cả điện thoại của bạn cũng thường xuyên dùng cảm biến chuyển động cùng dead reckoning để ước tính vị trí -- nhưng ngay cả khi không có toán học hay công nghệ, con người và động vật vẫn thường xuyên dùng một trực giác ước lượng kiểu dead reckoning một cách đại khái.

Image of the City của Kevin Lynch 

### Các chiến lược

* Đi theo dấu vết (Track following): dựa vào các biển chỉ dẫn hướng trên đường
* Đi theo lộ trình (Route following): tuân theo các quy tắc đã cho, chẳng hạn một lộ trình được vạch sẵn trước khi chuyến đi bắt đầu
* Tìm kiếm có cơ sở (Educated seeking): dùng kinh nghiệm quá khứ để rút ra kết luận logic về hướng cần đi
* Suy luận (Inference): áp dụng các quy chuẩn và kỳ vọng về vị trí của mọi thứ
* Rà soát (Screening): tìm kiếm có hệ thống trong khu vực để phát hiện manh mối hữu ích, dù rất có thể chẳng có manh mối nào cả
* Nhắm hướng (Aiming): tìm một mục tiêu có thể quan sát được và di chuyển thẳng về hướng đó
* Đọc bản đồ (Map reading): dùng bản đồ cầm tay hoặc bản đồ đặt cố định để giúp người dùng tự định vị bản thân
* Dùng la bàn ước lệ (Compassing): tự điều hướng bằng một "la bàn" mang tính hình tượng, chẳng hạn vị trí của mặt trời hay một cột mốc
* Điều hướng xã hội (Social navigation): đi theo đám đông và học theo hành động của những người khác

### Lý thuyết biển báo

nguồn <https://fabrikbrands.com/the-wonders-of-wayfinding-design/>

* Cung cấp thông tin (Informational): Cung cấp thông tin hữu ích về nơi người dùng đang có mặt, chẳng hạn wifi miễn phí, giờ mở cửa, v.v.
* Chỉ hướng (Directional): Đúng như tên gọi, loại này chỉ dẫn người dùng bằng mũi tên cho biết nên đi hướng nào vì mục đích gì. Chúng thường xuất hiện nhất ở các giao lộ nơi người dùng phải đưa ra quyết định về lộ trình.
* Nhận diện (Identification): Để giúp người dùng nhận ra họ hiện đang ở đâu, các biển nhận diện có thể được đặt ở lối vào tòa nhà, công viên, v.v. Chúng biểu thị việc đã đến đích.
* Quy định (Regulatory): Cho mọi người biết họ được phép và không được phép làm gì trong một khu vực nhất định, và thường được diễn đạt theo hướng phủ định nhằm tạo ra môi trường an toàn. Ví dụ như “cấm hút thuốc” hay “khu vực hạn chế”.

Ví dụ, khi người chơi bước ra khỏi nhà ga mở màn trong Half-Life 2, họ chứng kiến một khung cảnh thành phố đầy kịch tính với bố cục sâu làm nổi bật tòa tháp The Citadel ở trung tâm thành phố. Để khiến người chơi chú ý đến cột mốc quan trọng này, các level designer của Valve đã hướng khung cửa mở thẳng ra quảng trường thành phố, đi kèm một đàn chim bất ngờ bay vút lên cao. 

Ví dụ này làm nổi bật ba nguyên tắc cho bố cục khung cảnh:

1. Người chơi không nhìn lên trên trừ khi có thứ gì đó hút mắt họ.
2. Người chơi nhìn theo hướng mà họ đang di chuyển.
3. Người chơi tập trung vào sự tương phản (về màu sắc, hình khối, ánh sáng và chuyển động.)

## Các yếu tố hỗ trợ định hướng

Dưới đây là bảng tổng hợp nhiều phương pháp khác nhau để truyền đạt thông tin điều hướng tới người chơi, bắt đầu từ những phương pháp rất tinh tế ở trên cùng và đi dần xuống các phương pháp dẫn dắt rất lộ liễu ở dưới cùng. Khi có thể, thông lệ tốt là bắt đầu từ trên cùng, rồi dần dần bổ sung thêm các phương pháp kém tinh tế hơn dựa trên phản hồi từ việc [chơi thử (playtest)](L5).

Một **yếu tố hỗ trợ định hướng** là bất cứ thứ gì giúp người chơi xác định nên đi đâu và hiểu được không gian.

* Củng cố tích cực, thu hút người chơi tiến lại gần.
* Củng cố tiêu cực, biết *nơi bạn không thể đi* để hiểu *nơi bạn có thể đi.*

Chúng tôi sắp xếp các yếu tố hỗ trợ định hướng phổ biến dưới đây theo "% độ chắc chắn" -- một ước lượng phi khoa học về tỷ lệ người chơi nhiều khả năng sẽ nhận ra và sử dụng yếu tố hỗ trợ đó.

### Tinh tế (độ chắc chắn 1-20%)

Các yếu tố hỗ trợ định hướng tinh tế phát huy hiệu quả nhất khi được phủ lên như chi tiết bổ sung / hoàn thiện đi kèm với một yếu tố hỗ trợ định hướng đáng tin cậy hơn. Hoặc thay vào đó, chỉ dùng riêng những phương pháp này để khiến một khu vực trở nên độc đáo hoặc đặc biệt hơn với một nhóm nhỏ người chơi (ví dụ: một căn phòng cực kỳ bí mật). Một cú huých mơ hồ.

<table data-header-hidden><thead><tr><th align="right">Phương pháp </th><th width="336.94656488549623">Ví dụ</th><th>%</th></tr></thead><tbody><tr><td align="right">Phương pháp </td><td>Ví dụ</td><td>%</td></tr><tr><td align="right"><strong>ẩn dụ / liên tưởng</strong></td><td>tái hiện hoặc tri ân một địa điểm, tựa game hay level có sẵn <em>(ví dụ: phần mở đầu của The Beginner's Guide là lời tri ân tới de_dust)</em></td><td>1%</td></tr><tr><td align="right"><a href="https://book.leveldesignbook.com/process/env-art/storytelling.md"><strong>xây dựng thế giới (worldbuilding)</strong></a><strong>, các khuôn mẫu kiến trúc</strong></td><td>ví dụ: lâu đài có ngục tối ở tầng đáy, còn giới giàu có quyền lực sống sâu ở chính giữa / về phía sau / trên tầng cao nhất... nhà hiện đại thường có phòng ngủ kèm phòng tắm riêng ngay cạnh</td><td>4%</td></tr><tr><td align="right"><strong>đi theo NPC</strong></td><td>đích đến được ngụ ý thông qua việc đi theo các NPC dạng người hoặc động vật hoang dã trong môi trường (ví dụ: đàn chim trong Half-Life 2, các hạt sáng trong Proteus, loài cáo trong Skyrim)</td><td>7%</td></tr><tr><td align="right"><strong>chi tiết bất thường</strong></td><td>vết nứt tinh tế trên mặt đất hoặc tường (Zelda), việc đặt lộ liễu các yếu tố game nhưng chưa rõ mục đích (ví dụ: thùng thuốc nổ chẳng có gì xung quanh để tác động)</td><td>10%</td></tr><tr><td align="right"><strong>thiết kế âm thanh</strong></td><td>âm thanh môi trường (ví dụ: nghe thấy tiếng nước chảy từ xa), sử dụng âm nhạc động (ví dụ: nghe thấy nhạc căng thẳng khi bước vào khu vực nguy hiểm)</td><td>15%</td></tr><tr><td align="right"> <a href="https://book.leveldesignbook.com/process/layout/typology.md"><strong>kiểu bố cục (typology)</strong></a></td><td>ví dụ: các level bắn súng có những căn phòng lớn đầy vật che chắn (cover) nhưng chưa thấy kẻ địch đâu, hoặc khi một căn phòng có cảm giác được cấu trúc như đấu trường đánh trùm</td><td>20%</td></tr></tbody></table>

### Rõ nét (độ chắc chắn 35-60%)

Các phương pháp định hướng rõ nét dựa vào kiến thức có sẵn của người chơi hoặc sự quen thuộc với các khuôn mẫu level design phổ biến. Thường gặp trong các game "điện ảnh" hoặc "nhập vai đắm chìm" mang mộng tưởng khám phá. Hãy dùng những phương pháp này để bổ trợ cho đường chính, hoặc để đánh dấu các tài nguyên tùy chọn hay lộ trình phụ. Một lời gợi ý.

<table data-header-hidden><thead><tr><th align="right">Phương pháp </th><th width="338.5688729874776">Ví dụ</th><th>%</th></tr></thead><tbody><tr><td align="right">Phương pháp </td><td>Ví dụ</td><td>%</td></tr><tr><td align="right"><a href="https://book.leveldesignbook.com/process/blockout/massing/composition.md"><strong>bố cục khung cảnh</strong></a><strong>, tầm nhìn (sightline)</strong></td><td>các cụm chi tiết dày đặc mời gọi quan sát gần, hình khối skybox thưa thớt để né tránh, cột mốc cao ở đằng xa với tầm nhìn rộng, cửa sổ đóng khung một góc nhìn cụ thể</td><td>35%</td></tr><tr><td align="right"><a href="https://book.leveldesignbook.com/process/lighting.md"><strong>ánh sáng</strong></a><strong>, màu sắc</strong></td><td>lối đi được ngụ ý bằng cách bố trí đèn (Left 4 Dead), lối vào và lối ra được chiếu sáng rõ ràng, tương phản màu sắc (ví dụ: cánh cửa xanh dương tươi giữa khung cảnh cam tối)</td><td>40%</td></tr><tr><td align="right"><strong>biển báo trong thế giới game</strong></td><td>biển hiệu và bảng chỉ dẫn trong thế giới game; <em>rất dễ bị nhầm là đạo cụ trang trí không liên quan</em></td><td>40%</td></tr><tr><td align="right"><strong>mô-típ quen thuộc của game thủ</strong></td><td>ví dụ: đằng sau thác nước giấu kho báu, hoặc trèo lên tháp để nhận phần thưởng</td><td>45%</td></tr><tr><td align="right"><a href="https://book.leveldesignbook.com/process/env-art/storytelling.md"><strong>kể chuyện bằng môi trường (environmental storytelling)</strong></a></td><td>vệt máu trên sàn (Doom), dấu vết tàn phá (BioShock)... một lối đi có chủ đích rõ ràng do một nhân vật hoặc sự kiện tạo nên</td><td>50%</td></tr><tr><td align="right"><strong>bố cục mặt đất</strong></td><td>những tấm ván nhô ra khỏi mép vực (Uncharted), đường ray tàu hỏa (Team Fortress 2), vết trầy xước đánh dấu gờ bám (Tomb Raider)... mang công năng gameplay rõ ràng</td><td>55%</td></tr><tr><td align="right"><strong>sự lặp lại</strong></td><td>sử dụng lặp đi lặp lại các yếu tố đã xuất hiện trước đó trong tình huống tương tự, trực tiếp đánh thức trí nhớ và khả năng nhận diện khuôn mẫu của người chơi</td><td>60%</td></tr></tbody></table>

### Theo tình huống (độ chắc chắn 70-93%)

Các phương pháp định hướng theo tình huống sẽ tạo cảm giác như level designer đang thúc giục mạnh mẽ người chơi đi theo một con đường hay hướng nhất định, nhưng không ép buộc họ phải làm vậy. Những phương pháp này bao gồm kiểm soát camera tạm thời, cửa sổ UI bật lên theo tình huống, mối đe dọa trực tiếp và lợi ích trực tiếp cho tiến trình của người chơi. Một cú đẩy mạnh.

<table data-header-hidden><thead><tr><th align="right">Phương pháp </th><th width="347.3333333333333">Ví dụ</th><th>%</th></tr></thead><tbody><tr><td align="right">Phương pháp </td><td>Ví dụ</td><td>%</td></tr><tr><td align="right"><a href="https://book.leveldesignbook.com/process/scripting.md"><strong>phân đoạn dàn dựng (scripted sequence)</strong></a></td><td>NPC thân thiện trực tiếp dẫn đường cho người chơi (Half-Life 2), lời thoại lồng tiếng chỉ hướng, vụ nổ bất ngờ, v.v.</td><td>70%</td></tr><tr><td align="right"><strong>tài nguyên, vật phẩm, chuỗi dẫn đường (breadcrumb trails)</strong></td><td>hàng dài vật phẩm sưu tầm hoặc vật phẩm tăng sức mạnh (Donkey Kong Country), vật phẩm sưu tầm hoặc tăng sức mạnh nhìn thấy từ xa ("weenies"), một rương kho báu, v.v.</td><td>80%</td></tr><tr><td align="right"><strong>phim cắt cảnh (cutscene)</strong></td><td>góc quay chuyển cảnh được dàn dựng cho thấy một cánh cửa vừa mới mở khóa (Zelda)... với giả định người chơi thực sự đang xem, chứ không phải đang bấm điện thoại hoặc bấm bỏ qua cutscene</td><td>90%</td></tr><tr><td align="right"><strong>UI / HUD động trong thế giới game</strong></td><td>lộ trình GPS phát sáng (Grand Theft Auto 5), biển chỉ đường động (Mafia 3), dấu ping (Apex Legends), chế độ tầm nhìn thay thế ("detective mode" trong dòng game Batman Arkham)</td><td>92%</td></tr><tr><td align="right"><strong>mối đe dọa chủ động</strong></td><td>NPC kẻ địch chủ động tấn công người chơi, các NPC đã phát hiện mục tiêu phát ra tiếng hô hét gây chú ý đầy nguy hiểm về phía mình</td><td>93%</td></tr></tbody></table>

Một lần nữa, những phương pháp này không thể đảm bảo một hành vi cụ thể từ người chơi.

Ví dụ, hãy tưởng tượng một căn phòng có hai lối ra, Lối ra số 1 và Lối ra số 2. Có rất nhiều NPC kẻ địch đứng trước Lối ra số 2. Liệu người chơi sẽ lao về phía đám kẻ địch này để giao chiến, và từ đó hướng về Lối ra số 2 trước? Hay sự nguy hiểm và đe dọa từ đám kẻ địch này sẽ đẩy người chơi lùi ra xa, hướng về phía Lối ra số 1? Còn nếu Lối ra số 1 trông giống một cánh cửa bị khóa, và người chơi chẳng có chiếc chìa khóa nào thì sao?

"Thông điệp" dự định và hành vi kết quả sẽ phụ thuộc rất nhiều vào lượng máu và tài nguyên hiện tại của người chơi, các encounter (trận chạm trán) và khuôn mẫu trước đó, nhịp độ (pacing) tổng thể của level, v.v. 

Nhưng đây là điều mà 93% người chơi nhiều khả năng sẽ hiểu: đám NPC kẻ địch kia đang canh gác Lối ra số 2, Lối ra số 2 có thể là một phần của đường chính, và đến một lúc nào đó người chơi có thể sẽ muốn kiểm tra Lối ra số 2 kỹ hơn.

### Trực tiếp (độ chắc chắn 95-98%)

Gần nhất với việc nói thẳng với người chơi rằng "bạn không thể đi lối này đâu." Những yếu tố game tĩnh, luôn hiện hữu và vĩnh viễn mà người chơi có thể tin tưởng tuyệt đối không chút mơ hồ như tiếng nói của nhà thiết kế game. Một bức tường dày đặc, kín mít, không thể phá vỡ là một cách tuyệt vời để nhắn nhủ người chơi "đừng đi xuyên qua bức tường này", vì theo đúng nghĩa đen họ không thể làm vậy... trừ phi người chơi là speedrunner, hoặc họ đang đi men tường để thử tìm bí mật, v.v.

<table data-header-hidden><thead><tr><th align="right">Phương pháp </th><th width="338.3333333333333">Ví dụ</th><th>%</th></tr></thead><tbody><tr><td align="right">Phương pháp </td><td>Ví dụ</td><td>%</td></tr><tr><td align="right"><strong>chướng ngại tĩnh sâu và rộng</strong></td><td>hố sâu, hẻm núi, dung nham, sông ngòi, v.v. chặn di chuyển về mặt vật lý nhưng không chặn tầm nhìn, không thể phá hủy hay bắc cầu qua</td><td>95%</td></tr><tr><td align="right"><strong>UI / HUD toàn cục luôn hiển thị</strong></td><td>điểm đánh dấu mục tiêu (Call of Duty), mũi tên chỉ mục tiêu (BioShock), dòng chữ mục tiêu trên màn hình, bản đồ nhỏ kèm biểu tượng... <em>đôi khi cứ "bỏ cuộc" cũng không sao đâu</em></td><td>97%</td></tr><tr><td align="right"><strong>chướng ngại cứng tĩnh</strong></td><td>tường, hàng rào, công sự chặn cả di chuyển về mặt vật lý lẫn tầm nhìn, không thể phá hủy</td><td>98%</td></tr></tbody></table>

## Lời khuyên cho việc định hướng

Lưu ý rằng một số yếu tố hỗ trợ điều hướng này là không thể tránh khỏi, và một số thậm chí còn hơi vượt ngoài tầm kiểm soát của bạn. Đó là bởi vì **mọi thứ trong game đều là yếu tố hỗ trợ định hướng**, và mọi thứ đều đóng một vai trò trong việc dẫn dắt người chơi quanh không gian. Một bức tường khiến người chơi phải đi vòng qua nó; một cầu thang hứa hẹn một không gian khác ở phía trên hoặc phía dưới. Mọi thứ đều là thông tin mà người chơi tiếp nhận, ở những mức độ khác nhau tùy tâm trạng của họ, và chẳng có thứ nào là hoàn hảo không sai sót. Cũng giống như bất kỳ mẩu thông tin nào khác, tất cả các yếu tố hỗ trợ điều hướng này đều có thể bị hiểu nhầm, bị phớt lờ hoặc bị bỏ sót.

Chúng tôi thảo luận chi tiết hơn về một số yếu tố hỗ trợ định hướng này bên dưới:

### Bố cục mặt đất

TODO: lấy một slide từ bài nói chuyện của David Shaver

### Biển báo

các biển báo bomb site mang tính mỉa mai trong CS:GO... một số hình vẽ graffiti quá tinh tế và có lẽ không hiệu quả lắm

### **Dẫn đường bằng mồi nhử (Breadcrumbing)**

phụ thuộc nhiều vào dòng chảy?... theo ý tôi thì có lẽ nên đưa phần này vào mục dòng chảy hoặc encounter

## Tóm tắt lại

**Định hướng** là hoạt động cung cấp các yếu tố hỗ trợ điều hướng để giúp hiểu [bố cục (layout)](L3) của level. Chúng tôi kêu gọi các level designer từ bỏ quan niệm "dẫn dắt người chơi" -- thay vào đó, chúng tôi cho rằng người chơi chơi game theo rất nhiều cách khác nhau, và vì thế họ tự dẫn dắt chính mình. Thiết kế định hướng tốt sẽ giúp người chơi xây dựng bản đồ tư duy để di chuyển và sử dụng level hiệu quả hơn.

Định hướng gửi đi rất nhiều tín hiệu tới người chơi:

* Cho người chơi thấy "họ được kỳ vọng phải làm gì", giúp họ đi theo một [đường chính](L14) có chủ đích từ tác giả để tiến triển
* Xây dựng lòng tin với người chơi, cam kết rằng thế giới game đã được thiết kế bài bản và luôn dễ đọc với các khuôn mẫu điều hướng nhất quán
* Thể hiện tay nghề chuẩn mực và giá trị sản xuất cao

## Chống lại định hướng

Nhưng nếu người chơi không muốn làm theo "điều họ được kỳ vọng phải làm" thì sao? Hoặc nếu bạn không muốn xây dựng lòng tin với người chơi, hay bạn chẳng bận tâm đến tay nghề chuẩn mực và các thông lệ tốt nhất thì sao?

Việc lạm dụng cột mốc, biển báo và dẫn đường bằng mồi nhử sẽ khiến một level mang cảm giác như [Disneyland](L285). Trong nhiều trường hợp, cảm giác mộng tưởng được kiểm soát / "kiến trúc của sự trấn an" này có thể là điều đáng mong muốn. Khu rừng giả và vùng hoang dã giả của một công viên giải trí là điều phổ biến và phù hợp với một tựa game hành động-phiêu lưu thương mại điển hình.

Tuy nhiên, nếu bạn mong muốn một cảm giác hoang dã thực thụ, thì thiết kế có thể sẽ đòi hỏi một dạng phản-định hướng (anti-wayfinding). Lý tưởng nhất là một không gian tự nhiên và hoang sơ hoàn toàn không nên mang cảm giác đã qua thiết kế. Nếu ý tưởng về một nơi hoàn toàn nguyên sơ là yếu tố sống còn của dự án, thì biển báo và dẫn đường bằng mồi nhử sẽ tạo cảm giác giả tạo và làm hỏng cảm giác nơi chốn cũng như tính chân thực. 

Nhà riêng hay chốn đi về của bạn có cột mốc và biển chỉ dẫn không? Dĩ nhiên là không -- và chính sự riêng tư của việc tự điều hướng và ký ức cá nhân mới làm cho ngôi nhà đó thuộc về bạn. Ngược lại, [Disneyland](L285) là nơi không thể sống nổi.

![chẳng ai sống ở Disneyland cả, mà nếu có thì họ cũng sẽ ghét cay ghét đắng nó thôi; bản đồ cổ của Disneyland năm 1963 từ tạp chí National Geographic](IMG236)

### Tự dò đường như một cơ chế

["\[fr0g\] clan official server 24/7 zk map (for stranger)"](https://www.glorioustrainwrecks.com/node/11388) của Marek Kapolk là một game góc nhìn thứ nhất mang tính phản-leo trèo xoay quanh việc cẩn thận trèo xuống dưới. Level design của nó thường tạo cảm giác bừa bãi và khó đọc, với hệ thống [lưu thông (circulation)](L202) bị phân mảnh nặng nề và hầu như chẳng có [dòng chảy](L10) rõ ràng nào ở bất cứ đâu. Kết quả là người chơi cảm thấy mình đang chủ động tự tạo ra lộ trình và lối đi riêng, chứ ít giống việc đi theo một đường chính do tác giả dựng sẵn. [Bennett Foddy viết](L286) về trọng tâm tự dò đường và kiểu level design phản-định hướng độc đáo của nó:

> Bạn phải leo xuống rất nhiều trong *zk map,* nhưng hoạt động cốt lõi lại là tự dò đường. Bạn nhìn qua một đống hình khối lộn xộn ngẫu nhiên, và mắt bạn dò tìm những lối đi khả dĩ xuống dưới, hình dung các đường tầm nhìn và chướng ngại vật dọc theo từng con đường ngoằn ngoèo. Tự dò đường gồm một phần tính toán trước và hai phần 'ước tính mò mẫm' (dead reckoning): đưa ra một lựa chọn rồi tìm cách tự gỡ mình ra từng bước khỏi mớ hỗn độn bạn vừa tự chuốc lấy. Có một điều gì đó thật kỳ diệu ở việc tự dò đường trong trò chơi điện tử, bởi thế giới game là những không gian nguyên vẹn, chưa từng có dấu chân người. Mỗi ngã rẽ không có người dẫn lối mà bạn chọn đều là của bạn và chỉ của riêng bạn mà thôi.

!["zk map" của Marek Kapolk, ảnh chụp màn hình bởi Bennett Foddy (từ https://thatsnot.fun/zk-map-for-stranger/)](IMG237)

> Điều đáng nói khi làm một tựa game có yếu tố tự dò đường là bạn thực sự không thể đạt tới điều đó bằng cách thiết kế ra những lộ trình tuyệt vời. Dù kỹ năng level design của bạn có giỏi đến đâu đi nữa, nếu người chơi đang đi theo một con đường bạn đã vạch sẵn cho họ, thì họ chẳng thực sự tự dò đường chút nào cả. Người chơi trở nên quá nhận thức được ý đồ của bạn, và quyền tự chủ của chính họ bị nuốt chửng bởi ý đồ đó. Như mkapolk giải thích:
>
> > *Quy trình làm các level của tôi là rải hình khối một cách ít nhiều ngẫu nhiên rồi thử tự đi qua nó. Đôi khi lúc đang đi xuống một map, nếu thấy một khu vực nào đó không nên là ngõ cụt thì tôi thêm vài thứ nữa vào đó, nhưng cũng chỉ đến thế thôi.* 
>
> Bạn có thể dựng nên một level để người chơi tự dò đường đi qua, nhưng bạn không thể thiết kế nó... hay nói chính xác hơn, bạn không thể lôi chiêu Thiết Kế Game Chuẩn Mực (Good Game Design) ra dùng nếu muốn người chơi trải nghiệm cảm giác tự dò đường. Đi qua một level được thiết kế chỉn chu chỉ là một chuyến dạo bộ đường mòn, chứ không phải một cuộc thám hiểm.
>
> \-- Bennett Foddy, ["that's not fun: zk map for stranger"](L286)

!["zk map" của Marek Kapolk, ảnh chụp màn hình bởi Bennett Foddy (từ https://thatsnot.fun/zk-map-for-stranger/)](IMG238)

## Giờ thì sao?

* [**Chơi thử**](L5) là tối quan trọng. Giống như rất nhiều lý thuyết tâm lý học và thiết kế khác, phần lớn mấy thứ này chỉ là mớ nhảm nhí suông cho đến khi bạn kiểm chứng và xác thực thiết kế trong một buổi chơi thử.

### Đọc thêm

* [**Mapstalgia**](L287) là một bộ sưu tập các map và level từ trò chơi điện tử, được người chơi vẽ lại từ trí nhớ. Những bức vẽ kết quả thường rất đẹp và sai lệch một cách hoang dã. Đó là thứ gần gũi nhất chúng ta có với bản đồ tư duy của người chơi, và cực kỳ thú vị để hình dung cách người chơi giải mã level design.
