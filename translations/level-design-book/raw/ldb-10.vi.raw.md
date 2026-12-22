=== FILE ldb-10 ===
<<<PAGE process/combat/cover.md (tiếp)>>>
## **Vật che chắn (cover) là gì?**

**Vật che chắn (cover)** là bất kỳ vật thể hay cấu trúc nào chắn tầm nhìn (sightline) hoặc bảo vệ ai đó khỏi đòn tấn công.

Nếu một game có đạn bắn và tường, thì nó cũng có vật che chắn. Đây là một tính năng gần như không thể tránh khỏi trong các game [chiến đấu](L29), lâu đời ngang với chính thể loại này.

Tuy nhiên, cách triển khai vật che chắn có thể biến hóa từ cảm giác arcade đơn giản cho đến một hệ thống che chắn (cover system) phức tạp kèm hoạt ảnh và đánh dấu scripting. Giống như bất kỳ cơ chế chiến đấu nào, toàn bộ phần thiết kế game cốt lõi còn lại đều có thể ảnh hưởng đến cách người chơi thực sự sử dụng vật che chắn.

![minh họa hai phong cách gameplay vật che chắn khác nhau; vật che chắn như một động tác cơ động (<em>quanh</em> vật che chắn) so với vật che chắn như một chiến thuật (<em>cùng với</em> vật che chắn)](IMG76)

### Lược sử vật che chắn trong game

*Space Invaders (1978)* có vật che chắn. Nhưng thời gian của bạn nên dành để bắn, ở ngoài vật che chắn. Những game bắn súng góc nhìn thứ nhất đời đầu như *Doom (1993),* *Quake (1996),* và *Unreal (1998)* đều có điểm chung là tập trung kiểu arcade vào lối bắn tốc độ cao, nơi thỉnh thoảng bạn chỉ nấp chốc lát trước khi tiếp tục vừa chạy vừa bắn. Né tránh thường là chiến lược tốt hơn là đứng yên sau vật che chắn. Ở đây, **vật che chắn là một động tác cơ động**.

Những game bắn súng "thực tế" hơn như *Half-Life (1998)* và *Counter-Strike (1999)* có thời gian hạ gục (time-to-kill) nhanh hơn, nên việc ngồi thụp xuống sau vật che chắn là tối quan trọng, và dù sao bạn cũng cần ít thời gian bắn hơn. Ở đây, **vật che chắn là một chiến thuật** làm chậm toàn bộ nhịp chiến đấu. Bạn bắn *từ* vật che chắn, thay vì *quanh* vật che chắn. *Halo (2001)* sau đó đã sử dụng cơ chế giáp tự hồi phục để ổn định hơn nữa nhịp điệu cúi nấp (duck-and-cover) này, thưởng trực tiếp cho người chơi khi tìm chỗ nấp.

![ảnh chụp màn hình của (trái) Space Invaders (1978), (giữa) Half-Life (1998), và (phải) Metal Gear Solid (1998)](IMG77)

Trong các game hành động góc nhìn thứ ba 3D đời đầu như *Metal Gear Solid (1998)*, nhân vật có thể áp sát tường hoặc ngồi nấp sau thùng hàng. Ở đây, việc nấp trở thành một hành động / chế độ riêng biệt mà nhân vật chuyển sang. Điều này đánh dấu sự khởi đầu của một hệ thống che chắn, dù được dùng nhiều hơn cho hành động lén lút thay vì chiến đấu.

Tựa game khá ít người biết đến *Kill Switch (2003)* là tựa **game bắn súng nấp bắn (cover shooter)** đầu tiên được công nhận rộng rãi với **hệ thống che chắn** được quy chuẩn hóa — một cơ chế cho phép nhân vật linh hoạt bám sát vào vật che chắn, điều chỉnh tư thế cơ thể và hitbox khớp với hình khối của vật che chắn. *Gears of War (2006)* sau đó đã phổ biến hóa hệ thống che chắn để định hình thể loại game bắn súng nấp bắn hiện đại như chúng ta biết ngày nay, giờ đã phổ biến trong các series như The Last of Us, The Division, và Uncharted.

![ảnh chụp màn hình gameplay của những game bắn súng nấp bắn đời đầu; (trái) Kill Switch (2003) và (phải) Gears of War (2006)](IMG78)

### Vật che chắn là sự di chuyển

Chức năng của vật che chắn sẽ phụ thuộc vào cách người chơi di chuyển quanh nó / cùng nó / xuyên qua nó.

* **Vật che chắn như một động tác cơ động**, đứng nấp thoáng qua sau một chướng ngại vật khi bạn không đang vừa chạy vừa bắn, trong các game nhịp độ nhanh mang cảm giác arcade. Thỉnh thoảng dùng để xử lý đám đông kẻ địch. *Di chuyển **quanh** vật che chắn.*
* **Vật che chắn như một chiến thuật,** một chiến lược chung mà bạn thường xuyên cúi nấp, trong các game hành động thực tế, đặc biệt là các game bắn súng "gai góc" thập niên 2000. Làm chậm lại thời gian hạ gục vốn quá nhanh. *Di chuyển **cùng với** vật che chắn.*
* **Vật che chắn như một hệ thống**, một cơ chế không thể tách rời nơi trạng thái đang nấp là một trạng thái riêng biệt, trong các game bắn súng nấp bắn góc nhìn thứ ba có cảm nhận hình thể (body awareness). Nấp là chế độ chiến đấu mặc định. *Di chuyển **xuyên qua** các vật che chắn.*


<<<PAGE process/combat/cover.md (tiếp)>>>
## Thiết kế vật che chắn (cover)

Sau khi phần chiến đấu cốt lõi và cách triển khai vật che chắn đã được quyết định, các level designer thường chỉ tập trung vào hai khía cạnh của thiết kế vật che chắn:

* **hình dạng vật che chắn**: hình khối của một vật thể che chắn đơn lẻ, thường là một bức tường hoặc một khối dạng hộp.
* **vị trí đặt vật che chắn**: tổng thể [bố cục (layout)](L3) của các khối vật che chắn trong một đấu trường hoặc một encounter (trận chạm trán).


<<<PAGE process/combat/cover.md (tiếp)>>>
## Các hình dạng vật che chắn (cover)

Vật che chắn có thể mang nhiều hình dạng và chức năng khác nhau. Đôi khi vật che chắn là một vật thể tách biệt, đôi khi nó giống một đặc điểm chung của [cảnh quan](L83) hơn.

* Các khía cạnh chính: **Chiều cao**, **Chiều rộng**, **Độ đặc**, và **Hướng mặt**.
* Các khía cạnh phụ: **Chiều dọc (verticality)**, **Góc cạnh**, **Tính lâu dài**, và **Quyền tạo lập**.

### Chiều cao (Nửa thân / Thấp so với Toàn thân / Cao)

<div align="left" data-full-width="false">![](IMG79)</div>

Bạn có thể bắn qua đầu hoặc nhảy qua những chiếc bàn cao ngang eo, nhưng để nấp thì phải cúi thấp và áp sát.

Vật che chắn cao bảo vệ bạn khỏi kẻ tấn công từ trên cao, nhưng đứng dậy / bước ngang ra ngoài có thể khiến bạn lộ người nhiều hơn.

### **Chiều rộng** (Hẹp so với Rộng)

<div align="left">![](IMG80)</div>

Vật che chắn mỏng và hẹp có thể khiến bạn bị lộ, trong khi vật che chắn dày và rộng mang lại sự bảo vệ đáng tin cậy.

**Độ lộ thiên** rất hữu ích để làm yếu vị trí của NPC, khiến một nơi nào đó trở nên nguy hiểm hơn, hoặc khuyến khích người chơi di chuyển nhiều hơn.

### **Độ đặc** (Mềm so với Cứng)

<div align="left">![](IMG81)</div>

NPC sẽ bỏ qua bạn khi ở trong vật che chắn mềm không đặc như bụi rậm hay cỏ cao, nhưng PvP thì không rộng lượng đến thế.

**Độ mềm rất đa dạng.** Khiên năng lượng / cửa kính chống đạn chặn đạn nhưng không chặn tầm nhìn (sightline); song sắt chặn di chuyển nhưng không chặn đạn; Counter-Strike có cơ chế xuyên đạn ("wall banging").

### **Hướng mặt** (Có hướng so với Đứng độc lập)

<div align="left">![](IMG82)</div>

Vật che chắn có hướng để lộ điểm mù cho kẻ tấn công **đánh tạt sườn (flank)** hoặc đồng đội phòng thủ bọc lót cho bạn, rất phù hợp cho tiền tuyến.

Vật che chắn đứng độc lập thường dẫn đến mấy màn nhảy múa kiểu "ring around the rosie", vờn nhau theo vòng tròn trong các pha đấu tay đôi, phù hợp hơn cho màn tử thủ cao trào. Xem [Di chuyển theo góc](#angled-movement).

### **Chiều dọc** (Chiến hào so với Độ cao)

<div align="left">![](IMG83)</div>

Dọn sạch một chiến hào đầy NPC mang lại cảm giác rất sướng, nhưng bản thân bạn mà bị lính bắn tỉa hay ụ súng máy ghìm đầu xuống thì thường rất ức chế.

Độ cao mang lại lợi thế chiều cao mạnh mẽ hơn tùy thuộc vào **góc tấn công.** Xem thêm [Dòng chảy: Chiều dọc](L127).

### **Góc cạnh** (Sắc so với Tròn)

<div align="left">![](IMG84)</div>

Những "góc mù" sắc nhọn (90 độ trở lên) bảo vệ bạn ngay cả khi áp sát.

Các góc bo tròn khiến bạn lộ người nhiều hơn tùy vào **độ cong**. Những đường cong dài thì khó nấp sau hơn. Xem thêm [Di chuyển theo góc](#angled-movement).

### **Tính lâu dài** (Động so với Tĩnh)

<div align="left">![](IMG85)</div>

Phần lớn vật che chắn đều cố định và đứng yên, nhưng **vật thể phá hủy được** mang lại lớp che chắn bán cứng tạm thời như trong F.E.A.R hay Dark Souls.

**Vật che chắn di động** (đặc biệt là vật che chắn nửa thân) nên di chuyển chậm (như một chiếc xe đẩy payload) hoặc phải khổng lồ (như một đoàn tàu dài), nếu không sẽ rất khó sử dụng.

### **Quyền tạo lập** (Nhà thiết kế so với Người chơi)

<div align="left">![](IMG86)</div>

Fortnite cho phép bạn **xây** vật che chắn cứng; Counter-Strike có **đồ hỗ trợ (utility)** (lựu đạn khói) để tạo vật che chắn mềm. Map của những game này có ít vật che chắn do nhà phát triển dựng sẵn hơn vì người chơi sẽ tự lấp đầy không gian trống bằng vật che chắn của riêng họ.


<<<PAGE process/combat/cover.md (tiếp)>>>
## Dựng vật che chắn (cover)

### Kích thước chuẩn (metrics) cho vật che chắn

     *Để biết thêm về các thông số đo đạc level design nói chung, xem* [*Kích thước chuẩn (Metrics)*](L25)*.*

**Kích thước chuẩn cho vật che chắn** là những kích cỡ và số đo cụ thể nhằm tiêu chuẩn hóa các vật thể che chắn.

Vật che chắn nhất quán rất hữu ích cho các game chiến đấu muốn tránh sự mơ hồ, hoặc bất kỳ game hành động nào có hệ thống che chắn / hoạt ảnh cảm nhận hình thể cần dựa trên những giả định nhất định về hình dạng vật che chắn.

Với Uncharted 4, các nhà thiết kế của Naughty Dog đảm bảo mọi vật thể che chắn và chiều cao tường đều tuân theo ba ngưỡng chiều cao:

* *Vật che chắn cao.* Vật thể cao ngang đầu khi đứng, từ 1.75 mét trở lên.
* *Vật che chắn thấp.* Vật thể cao ngang eo khi đứng, từ 1.0-1.25 mét.
* *Không phải vật che chắn.* Vật thể cao ngang đầu gối từ 0.5 mét trở xuống

![sơ đồ ảnh chụp màn hình có chú thích các ngưỡng chiều cao vật che chắn khác nhau trong Uncharted 4, từ ["Defining Environment Language for Video Games" của Emilia Schatz (qua 80.lv)](L119)](IMG87)

Ngược lại, **vật che chắn mơ hồ (fuzzy cover)** là loại vật thể che chắn tạo cảm giác nhập nhằng hoặc thiếu nhất quán.

Trong tựa game hành động nhập vai tàn bạo và bất công Dark Souls, đôi khi bạn cứ tưởng mình đã nấp an toàn sau vật che chắn rồi nhưng bỗng dưng vẫn bị đánh một phát chết tươi. Hoặc hãy xem một game bắn súng mô phỏng quân sự như ARMA, nơi bạn có thể chủ động kiểm soát tư thế một cách chi tiết, linh hoạt chỉnh dáng người và nghiêng mình để khớp với vật che chắn, đòi hỏi sự thuần thục theo kiểu mil-sim nghiêm túc.

Vậy nên mọi thứ đều phụ thuộc vào mục tiêu thiết kế trải nghiệm của bạn. Bạn muốn vật che chắn của mình làm được gì? Cơ chế game của bạn là gì? Bạn đang làm một Uncharted, một Dark Souls, một ARMA, hay một thứ hoàn toàn khác?

(TODO: các ví dụ về vật che chắn mơ hồ)

### Scripting cho vật che chắn

Cách triển khai vật che chắn đơn giản nhất không cần scripting đặc biệt gì cả. Bạn dựng một bức tường hoặc đặt một chiếc thùng là vật che chắn đã sẵn sàng để dùng.

Những cách triển khai phức tạp hơn cần một số đánh dấu scripting để giúp AI của NPC biết dùng vật che chắn. Half-Life dùng các **nút (node)**, là những vị trí giao tranh khả dĩ do level designer đặt bằng tay. Half-Life 2 và Gears of War 1 triển khai nhiều loại **nút che chắn (cover node)** chuyên biệt, nhằm báo hiệu đúng hoạt ảnh nhân vật cần dùng cho hệ thống che chắn.

Hầu hết game ngày nay sẽ tự động hóa một phần hoặc toàn bộ quy trình đánh dấu vật che chắn này:

* Quy trình [module hóa (Modular)](L128): tái sử dụng các đánh dấu vật che chắn được tạo thủ công bằng cách dùng lại các mảnh ghép hoặc prefab.
* Quy trình baking: tự động phát hiện và nướng dữ liệu (bake) đánh dấu vật che chắn, gắn liền với bước bake lưới điều hướng (navigation mesh / "navmesh"). Cho phép ghi đè thủ công cho các trường hợp ngoại lệ.

     *Để biết thêm về AI của NPC và các nút, xem* [*Scripting: Điều hướng (Navigation)*](L129)*.*

![(trái) hình ảnh gỡ lỗi trong game hiển thị mạng lưới nút che chắn đặt thủ công trong map d3_c17_07 của Half-Life 2, [ảnh chụp màn hình của Tom Edwards qua Valve Developer Wiki](L120); (phải) ảnh chụp màn hình trình biên tập hiển thị các nút che chắn đặt thủ công trong một bản mod Gears of War, [ảnh chụp màn hình của Nick Urko qua nickurko.com](L121)](IMG88)


<<<PAGE process/combat/cover.md (tiếp)>>>
## Vị trí đặt vật che chắn (cover)

Các game khác nhau cần những [bố cục (layout)](L3) vật che chắn khác nhau.

* **Thể loại** như hành động lén lút góc nhìn thứ ba có nhu cầu về vật che chắn khác với game bắn súng góc nhìn thứ nhất.
  * Trong game lén lút: vật che chắn là công cụ để người chơi kiểm soát kẻ địch, thông tin và khả năng bị phát hiện.
  * Trong game chiến đấu: tất cả những điều trên, và hơn thế nữa, vật che chắn là lớp bảo vệ cứng khỏi hỏa lực địch.
* **Cơ chế** ảnh hưởng mạnh mẽ đến bố cục vật che chắn.
  * Tùy vào hệ thống sát thương / bắn nhầm đồng đội, những kẻ địch to lớn hơn có thể đóng vai trò như vật che chắn di động.
* Các map **nhiều người chơi** dùng vật che chắn như một phần của [cân bằng map](L6), nhưng các level chơi đơn có thể có những vật che chắn "không công bằng" được đo ni đóng giày cho từng [encounter (trận chạm trán)](L7) và lộ trình người chơi cụ thể.

<div data-full-width="false">![(trái) bố cục điển hình cho một game lén lút so với (phải) bố cục điển hình cho một game bắn súng nấp bắn; phỏng theo sơ đồ [của Iuliu-Cosmin Oniscu qua bài blog "How to handle cover placement"](L122)](IMG89)</div>

Hãy xem xét hai bố cục vật che chắn này cho một game lén lút (ảnh trên bên trái) và cho một game bắn súng (ảnh trên bên phải):

| Bố cục vật che chắn game lén lút                   | Bố cục game bắn súng nấp bắn                          |
| -------------------------------------------------- | ----------------------------------------------------- |
| Kẻ địch bắt đầu ở vị trí lộ thiên và mất cảnh giác | Kẻ địch bắt đầu kín đáo, sau vật che chắn             |
| Kẻ địch kiểm soát khu vực giữa                     | Khu vực giữa là "vùng đất không thuộc về ai"          |
| Lao thẳng qua = không có vật che chắn              | Lao thẳng qua = có một số vật che chắn, khả thi       |
| Lối đi bên hông là đường chính (critical path)     | Lối đi bên hông tùy chọn cho người chơi tinh ý        |
| Lối đi bên hông có các khoảng hở dễ bị lộ          | Lối đi bên hông hoàn toàn an toàn như một phần thưởng |

Hãy thử tưởng tượng việc hoán đổi hai bố cục này. Chúng vẫn có thể chạy tạm ổn, nhưng người chơi sẽ hành xử khác hẳn.

Nếu chúng ta chơi bố cục game lén lút trong một game bắn súng, người chơi có thể bắn vào đầu đám kẻ địch không phòng bị ngay khi vừa thấy và phớt lờ hoàn toàn vật che chắn. Nếu chúng ta chơi bố cục game bắn súng trong một game lén lút, người chơi mới có thể không để ý thấy lính gác đang nấp sau vật che chắn -- hoặc nếu lính gác dễ thấy thì những lối đi bên hông được che chắn kỹ lưỡng sẽ tạo cảm giác quá hiển nhiên và dễ dàng, như thể dành cho màn hướng dẫn hay mở đầu nhiệm vụ vậy.

Điều này cho thấy sự khó khăn của level design cho các game pha trộn chiến đấu – lén lút. Lý tưởng nhất là mọi vị trí đặt vật che chắn đều phải hỗ trợ hai phong cách chơi / trạng thái game rất khác nhau.

![ảnh chụp màn hình gameplay chiến đấu dùng hệ thống che chắn từ tựa game hành động-lén lút Deus Ex: Human Revolution (2011)](IMG90)

### **Ít vật che chắn hơn lại tốt hơn**

Thường thì **ít vật che chắn hơn lại tốt hơn**. Vật che chắn chặn tầm nhìn (sightline), khiến người chơi không nhận ra chuyện gì đang xảy ra. Phòng thủ trở nên vô nghĩa nếu bạn chẳng biết mình đang phòng thủ trước cái gì.

* Trong một encounter chơi đơn, vật che chắn của kẻ địch thường nên để NPC lộ ra phần nào đó, nếu không người chơi sẽ chẳng nhìn thấy chúng.
* Quá nhiều vật che chắn cao và rộng có thể tạo ra [dòng chảy (flow)](L10) và khả năng [định hướng (wayfinding)](L11) rối rắm như mê cung, điều thường rất tệ đối với hầu hết game hành động.

Đối với Gears of War, các nhà thiết kế của Epic Games lập luận rằng **"nhìn chung, vật che chắn thấp tốt hơn vật che chắn cao"** trong bối cảnh game bắn súng nấp bắn nhiều người chơi:

> *"Nhìn chung, vật che chắn thấp tốt hơn vật che chắn cao. \[Với một bức tường cao] thường thì tương tác của bạn bị giới hạn ở hai đầu tường \[và] bạn cũng hạn chế đáng kể tầm quan sát của người chơi, tách rời họ khỏi mọi diễn biến đang xảy ra phía bên kia bức tường.*
>
> *Nếu bạn hạ thấp bức tường xuống, bạn đã tăng vọt số lựa chọn cho người chơi. Giờ họ nhận thức được mọi thứ đang diễn ra bên kia tường và có thể đề phòng các pha đánh tạt sườn cũng như bước di chuyển của địch. Họ có thể nhô lên và bắn từ bất kỳ đâu dọc theo bức tường, mang lại nhiều lựa chọn vị trí khai hỏa hơn hẳn. Họ có thể giữ tư thế cúi thấp và cảm thấy lén lút khi cơ động tìm góc bắn đẹp hơn. Và tất nhiên họ có thể trèo qua tường. Ngay khi họ bắt đầu di chuyển dọc theo một bức tường cao, họ bị tách khỏi cuộc chơi và đơn thuần chỉ đang đi qua map, nhưng với một bức tường thấp thì họ vẫn hoàn toàn hòa mình vào trận đấu."*
>
> \-- Epic Games, ["Multiplayer Map Theory (Gears of War)"](L130)

![sơ đồ bố cục chính thức của map nhiều người chơi theo đội "Gridlock" trong Gears of War 1, do Epic Games thực hiện](IMG91)

Gridlock là một map nhiều người chơi theo đội cho tựa game bắn súng nấp bắn Gears of War. Đây là map có tầm ảnh hưởng nhất trong cả series, và là map duy nhất góp mặt trong hầu hết mọi phần hậu bản.

Epic Games lý giải thành công của nó nhờ những khoảng không gian mở và cách sử dụng vật che chắn thấp:

> > *"Gridlock là ví dụ rõ ràng nhất về \[đánh tạt sườn có thể quan sát được]. Với sự phong phú của vật che chắn thấp, các đường tầm nhìn trải khắp cả map, cho phép một người chơi giỏi liên tục nắm bắt được vị trí kẻ địch và các hướng đánh tạt sườn tiềm năng.*
> >
> > *\[... Bạn sẽ] thường xuyên thấy một cuộc đấu súng xoay chuyển hướng giao tranh, vẫn chiếm cùng một không gian đó, nhưng hành động lại diễn ra trên một trục khác.*
> >
> > *\[... Những map như thế này] có tầm quan sát xa đến mức chúng thưởng xứng đáng cho những người chơi tinh ý, những người có thể nhìn thấy kẻ địch tản ra hướng nào ngay khi chúng rời khỏi khu vực spawn."*
> >
> > \-- Epic Games, ["Multiplayer Map Theory (Gears of War)"](L130)

### Di chuyển theo góc

Vật che chắn phụ thuộc vào **các góc độ** -- tức các đường tầm nhìn của người giao tranh khi họ xoay quanh các góc tường.

Để hình dung các góc độ này, hãy tưởng tượng mép của góc tường là **trục** / **điểm xoay** trung tâm. Khi bạn xoay quanh góc tường, góc nhìn của bạn dần mở rộng ra -- nhưng mức độ lộ người tiềm tàng của bạn cũng tăng theo.

Quân đội và cảnh sát ngoài đời gọi kỹ thuật này là **"cắt bánh" ("slicing the pie")**: bước ngang quanh một góc tường, tích lũy dần từng "lát" tầm nhìn vào trong căn phòng cho đến khi bạn đã kiểm soát hết mọi góc.

<div data-full-width="false">![ảnh GIF động minh họa kỹ thuật "cắt bánh" ("slicing the pie") để dọn phòng; cảnh quay từ Door Kickers, [qua "The Kickers Tactical Guide" của TrialBySnu](L123)](IMG92)</div>

**Vật che chắn có hướng** giới hạn các góc khả dĩ (lượng "bánh" bạn có thể cắt) trong khi **vật che chắn đứng độc lập** hỗ trợ nhiều góc (cả 360 độ bánh luôn!), nhưng điều đó cũng có nghĩa là bạn phải chọn xem cần phòng thủ hướng nào.

Ví dụ, trong Counter-Strike tại khu B của map Dust2, cả vật che chắn có hướng lẫn vật che chắn đứng độc lập đều có những điểm yếu khác nhau:

> *"... có một **hốc tường (cubby)** nơi cánh cổng gỗ lớn đang đóng kín. Hốc lõm này đủ sâu để người chơi nấp sau trụ cổng và dùng nó làm vật che chắn chống lại đợt tấn công từ đường hầm trên (upper tunnels) \[được tô màu xanh dương].*
>
> *... một khi phe tấn công đã dọn sạch hốc tường này, họ không thể dùng chính vật che chắn đó để chống lại phe phòng thủ. Sự che chắn mà hốc tường này mang lại chỉ có ích trước đường hầm trên \[màu xanh dương]. Tệ hơn nữa, hốc tường bị lộ hoàn toàn trước cổng vòm phe phòng thủ \[màu tím, và cửa sổ màu đỏ], nghĩa là phe tấn công không thể dùng vật che chắn này khi đang giữ khu B trước pha tái chiếm của phe phòng thủ..."*

![(trái) góc nhìn từ <strong>hốc tường (cubby)</strong> hướng về đường hầm trên (Upper Tunnels), (phải) ảnh chụp toàn cảnh thể hiện các góc khác nhau, với Cửa sổ màu đỏ và Cổng vòm phe phòng thủ màu tím; ảnh chụp màn hình [của Andrew Yoder (qua bài blog "Judge A Map By Its Cover")](L124)](IMG93)

![(trái) góc nhìn từ <strong>thùng cao (tall box)</strong> hướng về đường hầm trên (Upper Tunnels), (phải) ảnh chụp toàn cảnh thể hiện các góc khác nhau, với Cửa sổ màu đỏ và Cổng vòm phe phòng thủ màu tím; ảnh chụp màn hình [của Andrew Yoder (qua bài blog "Judge A Map By Its Cover")](L124)](IMG94)

> *"... một người chơi có thể dùng **thùng cao (tall box)** để nấp khỏi đường hầm trên \[màu xanh dương], hoặc để nấp khỏi cửa sổ \[màu đỏ] và cổng vòm phe phòng thủ \[màu tím].*
>
> *Vật che chắn đứng độc lập để mở nhiều lựa chọn. Người chơi có thể chọn ló ra ngắm (peek) từ cả hai bên, chạy vòng quanh nó, hoặc rút lui khỏi giao tranh. Họ có thể chọn đứng áp sát vật che chắn rồi thử ló rộng và nhanh để làm lệch đường ngắm của đối thủ, hoặc có thể lùi ra xa để đấu tầm xa. Miễn là đang ở trong một pha đấu ngang cơ, họ có nhiều cách để tận dụng vật che chắn đó tạo lợi thế cho mình. Ngay cả trong tình huống 1v2, vật che chắn đứng độc lập cũng có thể giúp người chơi bị áp đảo về quân số lắt léo né đạn và sống sót, câu kéo thêm những giây quý giá trên đồng hồ.*
>
> *Nhờ tính đa dụng này, vật che chắn đứng độc lập thường phát huy hiệu quả nhất tại các khu vực mục tiêu, nơi người chơi có thể đấu tay đôi hoặc cố gắng câu giờ."*
>
> \-- Andrew Yoder, ["Judge A Map By Its Cover"](L124)

Ngay cả khi bạn không chơi một game bắn súng quân sự, nhiều khả năng bạn vẫn đang di chuyển ngang (strafing) quanh các góc tường theo cách tương tự, hạn chế việc bị lộ người trong lúc kiểm tra góc.

Hãy để ý rằng các góc bo tròn hay hành lang uốn cong sẽ để lại ít góc để ẩn nấp hơn.

![sơ đồ dọn phòng A-38 và A-47 từ [Ấn phẩm Tác chiến của Thủy quân lục chiến Hoa Kỳ (MCWP) 3-35.3, Military Operations on Urbanized Terrain (MOUT)](L125)](IMG95)
