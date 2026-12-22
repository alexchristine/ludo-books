=== FILE ldb-15 ===
<<<PAGE process/layout/flow/circulation.md>>>
# Lưu thông (Circulation)

cách các khu vực liên kết với nhau, "tính kết nối" của một map

Trong kiến trúc, **lưu thông (circulation)** thường chỉ các khu vực "trung gian" kết nối những khu vực khác lại với nhau, chẳng hạn như hành lang, lối đi và cầu thang. 

Một số level designer gọi đây là *tính kết nối (connectivity)*. Nhưng trong cuốn sách này, chúng tôi cho rằng *lưu thông* là một từ ngữ và khái niệm tốt hơn mà nhiều level designer nên áp dụng.

## Các loại lưu thông

Các kiến trúc sư ngoài đời thực phân biệt giữa nhiều loại lưu thông khác nhau:

* Lưu thông **chính (primary)** so với **phụ (secondary)** *(lối đi ra thang máy chính so với lối đi vào kho chứa đồ)*
* Lưu thông **công cộng (public)** so với **riêng tư (private)** *(sảnh tầng trệt so với hành lang phòng ngủ)*
* Lưu thông **ngang (horizontal)** so với **dọc (vertical)** *(hành lang so với cầu thang)*

Nhiều mối bận tâm trong số này thường không áp dụng trực tiếp vào level design. Không giống như mấy ông kiến trúc sư đời thực khổ sở và đáng thương, chúng ta có thể thiết kế các tòa nhà ảo mà chẳng cần bận tâm đến quy chuẩn xây dựng, sắc lệnh địa phương hay nhiệt động lực học. Tuy vậy, những từ ngữ và khái niệm này vẫn rất hữu ích.

![Sơ đồ lưu thông cho trường trung học cơ sở Achievement Preparatory Academy do Studio Twenty Seven Architecture thiết kế](IMG133)

Trong level design, còn có ít nhất hai loại lưu thông khác nữa:

* **Lưu thông nội truyện (Diegetic circulation):** diện mạo và cảm giác của hệ thống lưu thông, phần hư cấu trong thế giới game của không gian đó.
  * giao thoa với [mỹ thuật môi trường (environment art)](L8) và [kể chuyện](L32)
  * cực kỳ quan trọng đối với các level (màn chơi) chơi đơn (singleplayer), đặc biệt là theo phong cách tả thực
* **Lưu thông hình thức (Formal circulation):** chức năng hệ thống của việc lưu thông, bất chấp mọi yếu tố hư cấu trong game.
  * thiên về [thiết kế chiến đấu](L29), các mô hình [vật che chắn (cover)](L104) và [cân bằng map](L6)
  * quan trọng đối với các map nhiều người chơi (multiplayer), đặc biệt là chiến đấu đối kháng

## Lưu thông nội truyện

**Lưu thông nội truyện** đề cập đến cách các nhân vật hư cấu trong game sẽ sử dụng không gian đó. 

Trong điện ảnh học, *diegesis* là thế giới hư cấu tưởng tượng được khắc họa trên màn ảnh. Hãy tự hỏi bản thân: *người chơi sẽ nhập vai vào cách di chuyển của họ qua level như thế nào? Chủ đề của không gian này là gì? Câu chuyện đằng sau mô hình lưu thông này là gì?*

Đối với các level chơi đơn, việc truyền tải lưu thông đóng vai trò tối quan trọng cho [cốt truyện](L32). Nếu bạn muốn level của mình mang lại cảm giác như một không gian đời thực đáng tin cậy, thì bạn cũng phải tư duy như một kiến trúc sư đời thực đáng tin cậy với hệ thống lưu thông hợp lý như ngoài đời thực.

Khi thiết kế tựa game khám phá Gone Home (2013), The Fullbright Company đã chọn chủ đề một dinh thự cổ bởi vì nhà ngoại ô hiện đại thường xoay quanh một căn phòng trung tâm với tính kết nối phẳng và dày đặc, trong khi các dinh thự lại phân nhánh sâu thành những chái nhà riêng biệt. Mô-típ dinh thự này hỗ trợ cho [kiểu bố cục (typology)](L153) trục-và-nhánh (hub-and-spoke) mà họ mong muốn, từ đó giúp họ kể được câu chuyện mà họ muốn kể.

![Bố cục (layout) của Gone Home (2013) với lớp phủ đường chính (critical path) màu xanh lá; từ bài nói chuyện "The Level Design of Gone Home" của Steve Gaynor và Kate Craig, GDC 2015](IMG134)

Nửa đầu đường chính của Gone Home bắt đầu từ "Hiên trước" ("Front Porch", chính giữa phía dưới) và kết thúc ở Tầng hầm (Basement, phía trên bên trái) trong khi liên tục quay ngược lại lối cũ, tạo ra cảm giác khám phá tự do, hỗ trợ cho mục tiêu trải nghiệm của Gone Home là điều tra một dinh thự trống vắng. 

Sẽ chẳng còn cảm giác của một cuộc điều tra (hay của một dinh thự) nếu mọi manh mối đều dẫn thẳng tới một khu vực mới. Thay vào đó, chúng ta học cách nán lại trong không gian này và dần trở nên quen thuộc với nó. Theo cách này, nghiên cứu kiến trúc là cực kỳ quan trọng cho các level tập trung vào câu chuyện, nếu không thì lưu thông nội truyện có thể sẽ không hỗ trợ được cho đường chính mong muốn.

### Lưu thông nội truyện như một công cụ định hướng (wayfinding)

Người chơi đi theo hệ thống lưu thông dựa trên mục tiêu hiện tại của họ. Nếu phải tìm lối thoát, người chơi sẽ đi theo lưu thông chính. Nếu cần lên mái nhà, họ sẽ tìm lưu thông dọc. Nếu cần lén lút di chuyển hoặc lục soát tìm tài nguyên, họ sẽ dùng lưu thông phụ.

Thông thường, các lối đi rộng và lớn hơn sẽ *cho cảm giác* là lưu thông công cộng chính, trong khi những khu vực hẹp hơn sẽ cho cảm giác là lưu thông phụ. Nhưng hãy tưởng tượng bạn đang đi trong một level và thấy một cánh cửa to rộng cùng một cánh cửa nhỏ hẹp hơn. Cánh cửa nào dẫn ra lối thoát? Cánh cửa to có thể dẫn tới lưu thông chính và lối thoát. Nhưng nếu cánh cửa to hơn trông giống cửa ga-ra cho xe cộ, thì có lẽ nó đã bị khóa và ta nên đi cánh cửa nhỏ hơn... thế là lúc này cánh cửa nhỏ hơn lại có khả năng cho cảm giác là lưu thông chính hơn...

     *Để biết thêm về việc điều hướng người chơi, xem* [*Định hướng (Wayfinding)*](L11)*.*

## Lưu thông hình thức

**Lưu thông hình thức** tập trung vào chức năng vật lý của bố cục (phần "hình thức" — *form*) và khả năng gợi mở di chuyển (affordance) của nó.  

Ở đây chúng tôi bỏ qua chủ đề, bối cảnh và văn hóa. Hãy nghĩ về level dưới dạng các khối hình học trừu tượng. Hãy tự hỏi bản thân: *một tuyển thủ chuyên nghiệp hay một speedrunner sẽ hiểu map này như thế nào?*

### Các làn đường (Lanes)

**Làn đường (Lanes)** là lưu thông chính mang tính hình thức trong một map nhiều người chơi. 

Các làn đường giúp người chơi dự đoán và phối hợp di chuyển. Một map rộng lớn với quá nhiều làn hoặc không có sự phân cấp làn rõ ràng sẽ vận hành như một mê cung; người chơi sẽ không biết nên tập trung nỗ lực vào đâu, bị lạc đường và bỏ lỡ nhau. 

Vì lý do này, hầu hết các map chỉ sử dụng từ 1–3 làn.

### Một làn

Các map đẩy xe (payload) trong những game nhiều người chơi theo đội như Team Fortress 2 và Overwatch tập trung gameplay và giao tranh dọc theo một làn duy nhất uốn lượn khắp toàn bộ map. Đội tấn công phải "đẩy" chiếc xe payload tiến lên bằng cách đứng gần nó, trong khi đội phòng thủ phải ngăn không cho chiếc xe tới được cuối làn. Tuyến đường của payload được đánh dấu nổi bật để người chơi dễ dàng phối hợp tác chiến (hoặc bày binh phục kích). Đôi khi, sẽ có thêm các nửa làn phụ và ngõ sau để giúp phe tấn công chọc thủng hàng phòng ngự.

![kiểu bố cục một làn trong map payload "Badwater Basin" của Team Fortress 2](IMG135)

### Ba làn

Làn đường cũng rất phổ biến trong các game nhiều người chơi đối kháng về kiểm soát lãnh thổ, chẳng hạn như các game MOBA như League of Legends hay các game bắn súng quân sự như Call of Duty và Counter-Strike. Map của những game này thường sử dụng cấu trúc **ba làn**, gồm ba đường chính hai chiều thỉnh thoảng phân nhánh và giao cắt với nhau qua các làn nhỏ hơn. (Trong game MOBA, mạng lưới chằng chịt các làn xen kẽ nhỏ hơn / lưu thông phụ này được gọi chung là *khu rừng — the jungle.)*

![kiểu bố cục ba làn trong Summoner's Rift (League of Legends) và de\_dust2 (Counter-Strike: Global Offensive)](IMG136)

Nếu đối thủ chặn đường tiến công trên một làn, những người chơi khác có thể tìm cách đánh bọc sườn (flank) bằng cách tiến lên ở một làn khác. Ngược lại, nếu một người chơi muốn né tránh giao tranh hoàn toàn, họ có thể tránh các làn chính và đi farm rừng.

Tính bất đối xứng giữa các làn rất quan trọng, mỗi làn nên mang lại một cảm giác khác biệt. Trong Summoner's Rift (League of Legends), làn trên (top) và làn dưới (bottom) dài hơn làn giữa (mid), đồng thời làn trên có một con boss cực mạnh trong khi làn dưới có một con boss tầm trung yếu hơn. Trong de\_dust2 (CS:GO), các đội phải quyết định nên tập trung vào site A hay B và tiếp cận hay đánh bọc sườn ra sao; hoặc nếu chọn sai chiến thuật, họ có thể sẽ phải di chuyển qua làn giữa để sang phía bên kia của map.

### Chuyển làn (Rotating)

**Chuyển làn (Rotating)** (chủ yếu trong Counter-Strike) là khi người chơi phải di chuyển từ làn này sang làn khác. Việc này thường đòi hỏi tinh thần đồng đội và sự phối hợp, và sự giằng co giữa việc chuyển làn hay không chuyển làn là một yếu tố cốt lõi của các game nhiều người chơi đối kháng theo đội.

<<<PAGE process/layout/flow/verticality.md>>>
# Chiều dọc (Verticality)

dòng chảy (flow) theo phương thẳng đứng, cảm giác khi di chuyển lên trên và xuống dưới trong một level (màn chơi)

**Chiều dọc (Verticality)** là dòng chảy theo phương thẳng đứng, tức cảm giác khi di chuyển lên trên và xuống dưới. 

Hãy tưởng tượng cảnh leo đều đặn lên một vách đá hay đi sâu xuống một hầm ngục tối tăm. Những thay đổi về độ cao này thể hiện rõ bước tiến của người chơi và giúp định hướng họ tới mục tiêu. Một nhiệm vụ có thể bảo người chơi đi về hướng bắc, nhưng mục tiêu đó sẽ bất khả thi nếu họ không phân biệt được hướng bắc ở đâu. Thay vào đó, nếu nhiệm vụ giao cho người chơi leo lên đỉnh núi, hoặc đi xuống đáy thung lũng — thì lên và xuống rõ ràng hơn nhiều và không thể nhầm lẫn được.

## Cơ chế chiều dọc

Khi bàn về chiều dọc, chúng tôi giả định rằng mình đang thiết kế cho một game hành động 3D điển hình với hai ràng buộc vật lý phổ biến:

1. trọng lực kéo người chơi xuống dưới
2. camera của người chơi hiếm khi "lộn nghiêng" (roll), bầu trời và đường chân trời luôn thẳng đứng

Nếu bạn thay đổi bất kỳ giả định nào trong số này, thì "trên" sẽ không còn là hướng lên trên nữa, và do đó cảm nhận về chiều dọc của người chơi sẽ khác đi. Ví dụ, chiều dọc trong Super Mario Galaxy rất khác với chiều dọc trong Dark Souls.

(TODO: hình so sánh chiều dọc trong Super Mario Galaxy với game khác)

### Quá nhiều chiều dọc?

Nhiều game bắn súng nhiều người chơi (multiplayer) đối kháng và game đấu trường đòi hỏi việc sử dụng chiều dọc một cách cẩn trọng và có giới hạn.

(TODO: tweet về rollerdrome)

Ví dụ, trong Counter-Strike, các tuyển thủ thi đấu thường chỉnh độ nhạy chuột rất thấp vì độ chính xác quan trọng hơn phản xạ. Hệ quả là việc độ cao thay đổi liên tục sẽ gây ức chế cho việc ngắm bắn của họ, nên hầu hết các level trong CS đều tương đối bằng phẳng. 

Nói vậy nhưng CS vẫn có cơ chế chồng người / kê người (stacking / boosting), nơi đồng đội có thể nhảy lên đầu nhau để nhìn vượt qua chướng ngại vật hoặc tiếp cận những vị trí vốn không thể tới được, qua đó thưởng cho việc lập kế hoạch và phối hợp đồng đội. Dòng chảy theo chiều dọc có thể mang tính tình huống và chiến thuật.

![một ví dụ lố bịch về việc người chơi chồng và kê nhau trong Counter-Strike 1.5, từ GDC 2015: Community Level Design for Competitive CS:GO](IMG137)

## Các mặt phẳng tầng (Floor planes)

Khi lên kế hoạch cho chiều dọc trong một level, hãy cố gắng gộp nó thành các **mặt phẳng tầng (floor planes)** và hợp nhất những thay đổi độ cao nhỏ thành một tầng duy nhất. Đừng cố nhồi nhét 10 lớp mặt bằng chồng chéo riêng biệt khác nhau trong đầu, bởi vì người chơi chắc chắn cũng sẽ không thể xử lý nổi mức độ phức tạp đó đâu. 

Hầu hết các map thường dừng ở tối đa ba mặt phẳng tầng khác nhau cho bất kỳ khu vực nào. Tại sao lại là ba? Cũng giống như kiểu bố cục (typology) ba làn, cấu trúc ba tầng gồm một lớp dưới, một lớp giữa và một lớp trên. So sánh mà nói, một tầng (hay làn) thứ tư không mang lại động lực mới mẻ nào, vì nó đơn giản chỉ là thêm một lớp giữa hay một lối đi ở giữa nữa mà thôi.

{% hint style="info" %}
*Một số level designer lão làng từng gọi những thứ này là "tầng Z" ("Z-levels") bởi vì trong 3DS Max, Doom, Quake và Unreal, trục Z hướng lên trên. Nhưng ngày nay, nhiều engine và công cụ lại dùng trục Y hướng lên, chưa kể các lập trình viên đồ họa dùng trục Z cho độ sâu camera, nên là... thôi bỏ đi nhé.*
{% endhint %}

(hình minh họa các mặt phẳng tầng)

## Dòng chảy đi xuống

Với trọng lực, thả mình rơi xuống bao giờ cũng dễ hơn leo lên. Dòng chảy đi xuống nặng hơn dòng chảy đi lên.

Cách sử dụng phổ biến nhất của dòng chảy đi xuống trong level design là cú nhảy một chiều (one-way drop). Khi người chơi nhảy từ trên gờ xuống, họ không thể quay lại được nữa và không còn lựa chọn nào khác ngoài việc tiến về phía trước. 

Các game giải đố khám phá dùng kỹ thuật này để giới hạn lượng không gian mà người chơi phải cân nhắc tại một thời điểm — đó là một cách ngầm bảo rằng "mọi thứ trước cú nhảy này đều không liên quan đến thử thách tiếp theo." Các game bắn súng dựa rất nhiều vào mô-típ này để buộc người chơi bước vào một [encounter (trận chạm trán)](L7) chiến đấu, nếu không người chơi chỉ việc lùi lại để dụ kẻ địch đi ngược qua một điểm thắt (chokepoint).

(hình minh họa cú nhảy một chiều)

## Dòng chảy đi lên

Để chống lại trọng lực và tạo ra nhiều dòng chảy đi lên hơn, bạn sẽ phải bỏ công sức tạo ra nhiều cơ hội để đi lên hơn. Cầu thang bộ, dốc nghiêng (ramp) và thang leo là những công cụ phổ biến để hỗ trợ chiều dọc, nhưng đòi hỏi bạn phải chừa đủ không gian để bố trí chúng. (Thang máy ít phổ biến hơn do độ phức tạp về [scripting](L30), đặc biệt là đối với thang máy nhiều tầng.)

Map nhiều người chơi lơ lửng ngoài không gian Q3DM17 "The Longest Yard" của Quake 3 Arena (1999) nổi tiếng với việc sử dụng cả tá bệ nhảy (jump pad) và cổng dịch chuyển (teleporter) để tạo ra dòng chảy đi lên mạnh mẽ. Bởi vì có rất ít vật che chắn (cover) và diện tích sàn hạn chế, người chơi phải né đạn bằng cách bay lượn trên không trung, đồng thời cẩn thận kẻo rơi xuống vực chết. Nhà thiết kế Brandon James đã [cân bằng](L6) yếu tố chiều dọc bằng bệ đứng ở xa trong góc dưới bên phải bức hình; tại đây, các tay bắn tỉa có thể dễ dàng né tên lửa bay tới trong khi tỉa toàn bộ những người chơi đang bay theo các quỹ đạo dễ đoán.

![sơ đồ quỹ đạo của bệ nhảy và cổng dịch chuyển trong Q3DM17 "The Longest Yard" của Brandon James cho Quake 3 Arena (1999)](IMG138)

## Chiều dọc cho game bắn súng trên console

Các game bắn súng trên console đối mặt với những thách thức level design rất riêng liên quan đến thiết bị điều khiển. Bởi vì game thủ console dùng tay cầm với cần analog, tốc độ xoay cố định của cần analog khiến việc quay người nhanh và bám mục tiêu trở nên khó khăn hơn nhiều. Ngược lại, chuột mang lại gia tốc và độ chính xác cao hơn hẳn. Nhưng chúng tôi không ở đây để phân xử mấy cuộc cãi vã của game thủ xem thiết bị điều khiển nào xịn hơn — chúng tôi chỉ muốn nói rằng, nếu bạn dự đoán level của mình sẽ có tệp người chơi dùng tay cầm, thì bạn phải thiết kế sao cho phù hợp.

Đối với các level chơi đơn (singleplayer), điều đó có nghĩa là việc spawn kẻ địch sau lưng người chơi ("backspawning") sẽ cho cảm giác bất công gấp bội vì người chơi không thể xoay 180 độ thật nhanh được, đồng thời AI kẻ địch biết bay phải giữ khoảng cách vừa phải và duy trì độ cao ổn định.

Đối với các game bắn súng nhiều người chơi trên console như Halo hay Call of Duty, người chơi thường đặt cố định góc xoay dọc của camera nhắm ở khoảng tầm đầu / ngực, và giới hạn thao tác ngắm bắn chủ yếu theo trục ngang. Các level cho những game này rất hiếm khi — thậm chí hầu như không bao giờ — đưa vào những thay đổi độ cao quá lớn, bởi việc ép người chơi phải ngước nhìn quá cao hoặc cúi nhìn quá thấp vừa mệt mỏi vừa bất lợi.

Kiểu điều khiển bằng tay cầm của game bắn súng này chỉ mang lại cảm giác đã tay nếu level design hỗ trợ cho nó: nhiều địa hình rộng mở với độ dốc thoai thoải, cùng các mặt phẳng tầng tách bạch và tương đối phẳng. Ví dụ bên trái dưới đây có tần suất biến thiên độ cao dày đặc, thứ sẽ khiến người dùng tay cầm phát bực, trong khi ví dụ bên phải sử dụng những con dốc mượt mà hơn và các mặt phẳng tầng bằng phẳng hơn.

(TODO: hình ảnh)
