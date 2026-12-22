=== FILE ldb-25 ===
<<<PAGE process/blockout/metrics/quake.md (tiếp)>>>
## Kích thước chuẩn (metrics) cốt lõi của người chơi

Quake dùng Quake Engine, hiển nhiên rồi. Vì thế mọi khuyến nghị cơ bản về tỷ lệ và kích thước chuẩn từ trang [Kích thước chuẩn](L25) chính về các engine dòng Quake (Source Engine, v.v.) cũng đều áp dụng ở đây.

* 1 Quake unit (u) = 1 inch, nhưng thực ra cũng không hẳn. Không có tỷ lệ nào nhất quán cả.
* Trục Z hướng lên trên
* Quake dùng lưới "lũy thừa của hai". Đa số mapper [blockout (khối thô)](L4) ở cỡ lưới 64 hoặc 32, rồi hạ xuống cỡ lưới 16 hoặc 8 để bắt đầu trau chuốt chi tiết. Chỉ dùng lưới 4, 2 hoặc 1 cho những chi tiết rất nhỏ.
* Không có cúi người, chạy nước rút, hay phím +use / nút tương tác.

<table><thead><tr><th width="340">Thông số người chơi</th><th>Kích thước (D x R x C)</th></tr></thead><tbody><tr><td>Kích thước khối va chạm (collision hull)</td><td>32 x 32 x 56</td></tr><tr><td>Chiều rộng hành lang tối thiểu tuyệt đối</td><td>33</td></tr><tr><td>Chiều cao trần tối thiểu tuyệt đối</td><td>57</td></tr><tr><td>ViewPos / độ cao camera so với mặt sàn</td><td>46 (24u phần dưới mins + 22u độ lệch tầm nhìn)</td></tr><tr><td>Tốc độ chạy tối đa</td><td>320 units / second</td></tr><tr><td>Độ cao gây sát thương rơi*</td><td>256+</td></tr><tr><td>Chiều cao bậc thang tối đa tuyệt đối**</td><td>18</td></tr><tr><td>Độ dốc tối đa có thể leo**</td><td>nghiêng 45 độ?</td></tr><tr><td>Độ sâu ngập nước</td><td>29+ (có thể chết do <a href="#player-weapon-metrics">phóng điện Thunderbolt</a>)</td></tr><tr><td>Khoảng cách nhảy tối đa (có đà chạy)***</td><td>244</td></tr><tr><td>Độ cao nhảy tại chỗ tối đa***</td><td>43</td></tr><tr><td><a href="https://quakewiki.org/wiki/Trick_Jumps">Ramp jump (nhảy dốc)</a>***</td><td>cao 96?</td></tr><tr><td><a href="https://quakewiki.org/wiki/Trick_Jumps">Grenade jump (nhảy lựu đạn)</a>***</td><td>dài ~320 - cao ~128?</td></tr><tr><td><a href="https://quakewiki.org/wiki/Trick_Jumps">Rocket jump (nhảy tên lửa)</a>***</td><td>dài ~320 - cao ~128?</td></tr></tbody></table>

* \*Sát thương rơi là -5 máu nếu người chơi tiếp đất ở bất kỳ tốc độ rơi thẳng đứng nào nhanh hơn 650 units / second. Trên thực tế, điều này có nghĩa là sát thương rơi hiếm khi giết chết người chơi. Để giết người chơi khi rơi từ độ cao lớn, hãy tạo một `trigger_hurt` hoặc `trigger_void` (có sẵn trong một số bản mod).
  * Hãy cân nhắc những cách khác để phạt người chơi khi rơi xuống (quái vật bên dưới, hoặc nước, chất nhầy độc, dung nham), hoặc thậm chí cứ để người chơi rơi xuống, khám phá, rồi tự tìm đường leo trở lại.
* \*\* Chiều cao bậc và độ dốc giả định các bề mặt thẳng góc (90 độ) căn theo trục tọa độ. Hệ thống va chạm của Quake dùng Hộp giới hạn căn trục (AABB — Axis-Aligned Bounding Boxes) không thực sự hỗ trợ xoay góc, nên đi lên dốc theo đường chéo sẽ có cảm giác dốc hơn nhiều.
  * Thực hành tốt nhất là đặt các đoạn dốc và đường nghiêng căn thẳng theo trục.
  * Nhiều map dùng địa hình giật cấp kiểu Doom thay vì địa hình dốc trơn, một phần để tránh các lỗi vật lý. Quái vật có vẻ cũng thích kiểu này hơn.
* \*\*\* Khoảng cách và độ cao nhảy giả định giới hạn tuyệt đối của một người chơi thông thường.
  * Hãy xây dựng với khoảng cách / độ cao nhảy ngắn hơn. Phần lớn người chơi không có phản xạ và căn thời điểm hoàn hảo đâu.
  * Đừng ép người chơi phải ramp jump, grenade jump hay rocket jump trên [đường chính (critical path)](L14); hãy dành những cú nhảy kỹ thuật đặc biệt này cho lối tắt tùy chọn hoặc khu vực bí mật.
  * Người chơi trình độ cao có thể dùng [bunnyhopping](L272) để tích thêm tốc độ và khoảng cách, đổi hướng giữa không trung, v.v. Nhưng đừng lo về chuyện đó. Cứ để họ phá map của bạn đi, không sao cả.

![ảnh chụp màn hình một level (màn chơi) từ "Underdark Overbright" (UDOB) của Matthew 'Lunaran' Breit](IMG234)


<<<PAGE process/blockout/metrics/quake.md (tiếp)>>>
## Kích thước chuẩn (metrics) công trình phổ biến trong Quake

<table><thead><tr><th width="265">Thành phần công trình</th><th>Kích thước khuyến nghị / điển hình</th></tr></thead><tbody><tr><td>Trần, thấp</td><td>cao 64u, mức tối thiểu sát nút; quái vật lớn hơn sẽ không chui lọt</td></tr><tr><td>Trần, tiêu chuẩn</td><td>cao 128u; mức tối thiểu khuyến nghị</td></tr><tr><td>Trần, cao</td><td>cao 256u+</td></tr><tr><td>Lan can / mặt bàn</td><td>cao 32u</td></tr><tr><td>Ống thông gió</td><td>rộng 64u, cao 64u (không có nút cúi người)</td></tr><tr><td>Hành lang, tiêu chuẩn</td><td>rộng 128u+</td></tr><tr><td>Phòng, nhỏ</td><td>rộng 256u</td></tr><tr><td>Phòng, vừa</td><td>rộng 512u</td></tr><tr><td>Phòng, lớn</td><td>rộng 1024u+</td></tr><tr><td>Đường dốc (ramp)</td><td>tỷ lệ dốc 1:2 (nghiêng 26.57°)</td></tr><tr><td>Cầu thang, đơn giản</td><td>cao 16 : sâu 32 (độ dốc 1:2)</td></tr><tr><td>Cầu thang, dày bậc</td><td>cao 8 : sâu 16 (độ dốc 1:2)</td></tr><tr><td>Trọng lực</td><td>800 units / second²</td></tr><tr><td>Trọng lực thấp</td><td>100 units / second² (trong E1M8 "Ziggurat Vertigo")</td></tr></tbody></table>


<<<PAGE process/blockout/metrics/quake.md (tiếp)>>>
## Kích thước chuẩn (metrics) vũ khí của người chơi

Hãy nhớ đây là game hành động có ngắm bắn và né đòn. Sát thương thực tế phụ thuộc rất nhiều vào hành vi kẻ địch, vật che chắn (cover) sẵn có, chênh lệch độ cao, tổ hợp kẻ địch, v.v. "Sát thương mỗi giây" (DPS) chỉ là ước tính sơ bộ thôi.

<table><thead><tr><th width="185">Vũ khí</th><th width="123">Đạn tối đa</th><th width="118">Đạn/giây</th><th width="102">Sát thương</th><th width="71">DPS</th><th>Tầm bắn</th><th>Độ tỏa/Bán kính</th></tr></thead><tbody><tr><td><a href="https://quakewiki.org/wiki/Axe">Axe</a></td><td>--</td><td>--</td><td>20</td><td>40</td><td>64u</td><td>--</td></tr><tr><td><a href="https://quakewiki.org/wiki/Shotgun">Shotgun</a>*</td><td>100 Shells</td><td>-2.0</td><td>24 (4x6)</td><td>48</td><td>2048u</td><td>+/-4.4°</td></tr><tr><td><a href="https://quakewiki.org/wiki/Double-Barrelled_Shotgun">Super Shotgun</a>*</td><td>100 Shells</td><td>-2.8</td><td>56 (4x14)</td><td>80</td><td>2048u</td><td>+/-8.0°</td></tr><tr><td><a href="https://quakewiki.org/wiki/Nailgun">Nailgun</a></td><td>200 Nails</td><td>-10.0</td><td>9</td><td>90</td><td>6000u</td><td>--</td></tr><tr><td><a href="https://quakewiki.org/wiki/Super_Nailgun">Super Nailgun</a></td><td>200 Nails</td><td>-10.0</td><td>18</td><td>180</td><td>6000u</td><td>--</td></tr><tr><td><a href="https://quakewiki.org/wiki/Grenade_Launcher">Grenade Launcher</a></td><td>100 Rockets</td><td>-1.66</td><td>40-120</td><td>200</td><td>~900u</td><td>160u</td></tr><tr><td><a href="https://quakewiki.org/wiki/Rocket_Launcher">Rocket Launcher</a></td><td>100 Rockets</td><td>-1.2</td><td>40-120</td><td>150</td><td>5000u</td><td>160u</td></tr><tr><td><a href="https://quakewiki.org/wiki/Thunderbolt">Thunderbolt</a>**</td><td>100 Cells</td><td>-10.0</td><td>30</td><td>300</td><td>600u</td><td>--</td></tr></tbody></table>

* \*Shotgun hơi phức tạp một chút:
  * Sát thương được tính theo chùm tia hitscan tỏa ra; để gây tối đa sát thương, tất cả các tia hitscan đều phải trúng mục tiêu.
  * *Tầm bắn hiệu quả* thấp hơn nhiều so với 2048u.
  * **Người chơi Quake kỳ cựu dùng Shotgun mặc định giống như súng lục hơn** vì độ tỏa hẹp, tốc độ bắn nhanh và tốn ít đạn.
* \*\* Bắn Thunderbolt dưới nước sẽ gây ra một vụ nổ giết chết người chơi. Cú "phóng điện" này đốt sạch toàn bộ Cells và gây `cells x 35` sát thương. Với 100 cells, nó gây tới 3500 sát thương lên *bất kỳ thứ gì nhìn thấy người chơi dưới nước*... bao gồm cả chính người chơi.
  * nhưng nếu người chơi đang có vật phẩm tăng sức mạnh bất tử, họ sẽ sống sót.

{% hint style="warning" %}
Trong Quake bản gốc (vanilla), kiểm soát đám đông ở hành lang hẹp khó hơn tưởng tượng -- vũ khí không xuyên qua quái vật đang trong hoạt ảnh chết và sát thương lan từ vụ nổ thì bị lỗi. Các bản mod gần đây như [Copper](L273) hay [Arcane Dimensions](L274) đã sửa những lỗi này.
{% endhint %}

![ảnh chụp màn hình level (màn chơi) trung tâm từ Arcane Dimensions, của Simon 'sock' O'Callaghan và cộng sự](IMG235)


<<<PAGE process/blockout/metrics/quake.md (tiếp)>>>
## Kích thước chuẩn (metrics) quái vật

<table><thead><tr><th width="187">Quái vật Quake</th><th width="128">Máu</th><th width="174">Sát thương</th><th width="106">Hull (RxC)</th><th>Hitbox (RxC)</th></tr></thead><tbody><tr><td><a href="https://quakewiki.org/wiki/Rotfish">Rotfish</a></td><td>25</td><td>3-6 (Cắn)</td><td>32 x 56</td><td>32 x 48</td></tr><tr><td><a href="https://quakewiki.org/wiki/Rottweiler">Rottweiler</a> (chó)</td><td>25</td><td>1-24 (Cắn), <br>10-20 (Nhảy)</td><td>64 x 88</td><td>64 x 64</td></tr><tr><td><a href="https://quakewiki.org/wiki/Grunt">Grunt</a> (shotgun)</td><td>30</td><td>1-16 (Shotgun hitscan)</td><td>32 x 56</td><td>32 x 64</td></tr><tr><td><a href="https://quakewiki.org/wiki/Zombie">Zombie</a></td><td>60 + hồi sinh cho đến khi bị <a href="#gibbing">nổ tan xác (gib)</a></td><td>10 (Ném thịt)</td><td>32 x 56</td><td>32 x 64</td></tr><tr><td><a href="https://quakewiki.org/wiki/Knight">Knight</a></td><td>75</td><td>12-18 (Kiếm), <br>20-30 (Lao tới)</td><td>32 x 56</td><td>32 x 64</td></tr><tr><td><a href="https://quakewiki.org/wiki/Enforcer">Enforcer</a> (laser)</td><td>80</td><td>15 (Bắn laser)</td><td>32 x 56</td><td>32 x 64</td></tr><tr><td><a href="https://quakewiki.org/wiki/Scrag">Scrag</a> (quái bay)</td><td>80</td><td>9 (Đạn bay)</td><td>32 x 56</td><td>32 x 64</td></tr><tr><td><a href="https://quakewiki.org/wiki/Spawn_(monster)">Spawn</a> (cục nhầy)</td><td>80</td><td>10-20 (Nhảy), <br>120 (Phát nổ)</td><td>32 x 56</td><td>32 x 64</td></tr><tr><td><a href="https://quakewiki.org/wiki/Ogre">Ogre</a> (gã to con)</td><td>200</td><td>4-12 (Cưa máy), <br>40 (Lựu đạn)</td><td>64 x 88</td><td>64 x 88</td></tr><tr><td><a href="https://quakewiki.org/wiki/Death_Knight">Death Knight</a></td><td>250</td><td>20-36 (Kiếm), <br>9 x 6 (Tia đạn)</td><td>32 x 56</td><td>32 x 64</td></tr><tr><td><a href="https://quakewiki.org/wiki/Fiend">Fiend</a> (quái nhảy)</td><td>300</td><td>40-50 (Nhảy), <br>10-15 (Cào)</td><td>64 x 88</td><td>64 x 88</td></tr><tr><td><a href="https://quakewiki.org/wiki/Vore">Vore</a> (chân nhện)</td><td>400</td><td>40 (Đạn đuổi "Voreball")</td><td>64 x 88</td><td>64 x 72</td></tr><tr><td><a href="https://quakewiki.org/wiki/Shambler">Shambler</a> (quái lông lá to xác)</td><td>600 + kháng 50% sát thương nổ</td><td>10-30 (Sét, tầm: 600), <br>80-120 (Cào)</td><td>64 x 88</td><td>64 x 88</td></tr></tbody></table>

### Va chạm của quái vật

Quake có hai hệ thống va chạm. QBSP tính sẵn (bake) các **khối va chạm (collision hull)** để chặn di chuyển cơ bản (va chạm giữa thực thể với thế giới), và ngoài ra còn có **hitbox** cho các vật thể di chuyển (va chạm giữa thực thể với thực thể). Cả hai loại va chạm đều dùng hình dạng AABB (hộp giới hạn căn trục) không thể xoay.

Có ba (3) kích thước khối va chạm với thế giới:

* **hull 0: 1x1x1** (các "điểm" như đạn bay, tên lửa)
  * nhưng *hitbox* của tên lửa lại là 32x32x32 (thông qua kiểu di chuyển `FLYMISSILE` / `BOUNCEMISSILE`)
  * và trong game, tên lửa thậm chí chẳng dùng hull này, mà duyệt trực tiếp qua BSP
* **hull 1: 32x32x56** (người chơi, quái dạng người "nhỏ")
* **hull 2: 64x64x88** (quái vật cỡ lớn)

Trong khi đó, kích thước hitbox hơi khác nhau tùy từng loại quái vật và đã được liệt kê trong bảng trên.

#### LỜI KHUYÊN: CÁCH TRÁNH QUÁI VẬT BỊ KẸT

Hãy chừa thêm không gian dư ra ngoài kích thước của quái vật, nếu không nó sẽ gặp khó khăn khi di chuyển: **ít nhất cách mặt đất 16 units / cách tường 16 units.** Việc đặt quái vật hơi lơ lửng trên không là chuyện rất bình thường.

Nhìn chung, hãy đặt quái vật **trong không gian rộng và cao ít nhất *gấp đôi* kích thước của chúng**.

* Chẳng hạn, một con Ogre (64 x 88) sẽ thoải mái hơn trong căn phòng rộng 128+ và cao 176+. Để dễ xây dựng, người ta thường làm tròn chiều cao phòng lên bội số của 64 (192, 256).
* Fiend và Spawn nhảy rất nhiều nên chắc chắn cần phòng cao 128+, lý tưởng là 256.
* Nhưng đôi khi hạn chế quái vật di chuyển lại hay hơn, tất cả còn tùy vào level (màn chơi).

### Gibbing (nổ tan xác)

**Gibbing** xảy ra khi quái vật nhận một lượng sát thương rất lớn cùng lúc. Nếu máu của chúng tụt xuống dưới một ngưỡng âm nhất định đủ nhanh, chúng sẽ vỡ tan thành các mảnh thịt ("gib") thay vì chạy hoạt ảnh chết thông thường. Chuyện này thường chỉ xảy ra khi người chơi dùng vũ khí nổ (grenade launcher, rocket launcher) hoặc vật phẩm tăng sức mạnh Quad Damage.

Trong Quake bản gốc, cơ chế này chỉ thực sự quan trọng với zombie — bọn này sẽ tự hồi sinh trừ khi mất sạch máu (60) trong vòng một khung hình duy nhất và bị nổ tan xác (gib). Một lần nữa, người chơi thường sẽ cần chất nổ hoặc Quad để diệt zombie vĩnh viễn.

### Infighting (quái đánh lẫn nhau)

**Infighting** xảy ra khi một con quái vật gây sát thương lên một loại quái vật *khác*, khiến con bị trúng đòn quay sang nhắm vào con kia thay vì người chơi.

Ví dụ, khi lựu đạn của Ogre vô tình làm một con Fiend bị thương, con Fiend sẽ quay ngoắt lại tấn công con Ogre. Nhưng nếu tia laser của Enforcer bắn trúng một con Enforcer khác thì sẽ không có infighting xảy ra.

Quái vật chỉ đánh cận chiến sẽ không bao giờ châm ngòi infighting. Chỉ quái đánh tầm xa mới làm được.

| ÍT INFIGHTING HƠN | NHIỀU INFIGHTING HƠN |
| --- | --- |
| Chỉ có loại cận chiến hoặc chỉ có loại tầm xa | Pha trộn loại cận chiến và loại tầm xa |
| Ít quái hơn, ít chủng loại hơn | Nhiều quái hơn, nhiều chủng loại hơn |
| Đặt quái tầm xa ở vị trí cao / giới hạn vùng di chuyển | Để quái tầm xa ở ngang mặt đất |
| Rải quái vật ra xa nhau | Nhồi nhét quái vật sát nhau |
| Không gian rộng mở | Không gian nhỏ hơn có điểm thắt (chokepoint) |

Infighting xảy ra quá thường xuyên có thể khiến các encounter (trận chạm trán) có cảm giác quá dễ và mất cân bằng. Nhưng đôi khi infighting lại làm cho trận chiến thú vị hơn. Tất cả đều tùy tình huống.

Bạn hoàn toàn có thể thiết kế map sao cho *bắt buộc* phải dùng infighting bằng cách đặt nhiều quái / ít đạn. Tuy nhiên, cân bằng những câu đố chiến đấu kiểu này rất phức tạp. Hãy đảm bảo truyền đạt kỳ vọng rõ ràng cho người chơi rằng họ buộc phải tận dụng infighting, nếu không họ sẽ bối rối không hiểu sao lại thiếu đạn. Chúng tôi khuyên chỉ nên thiết kế kiểu tình huống này cho chế độ Hard.

### Cấp độ kỹ năng / độ khó

Quake có 4 độ khó: `skill 0` "Easy", `skill 1` "Normal", `skill 2` "Hard" và `skill 3` "Nightmare".

Nhìn chung, máu và sát thương không tự động tăng giảm theo độ khó; các mức skill 0-2 phụ thuộc vào việc mapper tự điều chỉnh thủ công số lượng quái vật và vật phẩm.

Ngoại lệ là skill 3 Nightmare, mức này áp đặt một vài thay đổi ở tầng code:

* Nightmare bản gốc năm 1996:
  * tốc độ / tần suất tấn công của quái vật nhanh hơn
  * khó làm choáng quái vật hơn (vào hoạt ảnh "pain frame" khi trúng đòn)
  * tia sét của Shambler kéo dài hơn 33%, gây sát thương tối đa lên tới 40
  * đạn Vore ball bay nhanh hơn 40%
* Bản remaster năm 2021 / [Copper Nightmare](L275):
  * hoàn tác toàn bộ các thay đổi riêng của Nightmare 1996; Hard giờ giống hệt Nightmare
  * chỉ khác là máu tối đa của người chơi giờ là 50 thay vì 100


<<<PAGE process/blockout/metrics/quake.md (tiếp)>>>
## Kích thước chuẩn (metrics) vật phẩm

### Đạn dược

Có ba cách để kiếm đạn: nhặt một **vật phẩm** đạn, nhặt một **vũ khí**, hoặc nhặt **đồ rơi** từ quái vật đã chết.

<table><thead><tr><th width="251">Đạn nhặt / rơi</th><th width="135">Nguồn</th><th width="131">Loại<select><option value="QAcBvrlgrpxR" label="Shells" color="blue"></option><option value="Q5E6WB2ichV0" label="Nails" color="blue"></option><option value="j9hBJDPRF5i1" label="Rockets" color="blue"></option><option value="diYA4s5VKaD8" label="Cells" color="blue"></option></select></th><th>Số lượng</th></tr></thead><tbody><tr><td><strong>item_shells</strong></td><td><strong>Vật phẩm</strong></td><td><span data-option="QAcBvrlgrpxR">Shells</span></td><td><strong>+20 (loại lớn: +40)</strong></td></tr><tr><td>weapon_shotgun</td><td>Vũ khí</td><td><span data-option="QAcBvrlgrpxR">Shells</span></td><td>+25</td></tr><tr><td>weapon_supershotgun</td><td>Vũ khí</td><td><span data-option="QAcBvrlgrpxR">Shells</span></td><td>+5</td></tr><tr><td>monster_grunt</td><td>Đồ rơi</td><td><span data-option="QAcBvrlgrpxR">Shells</span></td><td>+5</td></tr><tr><td><strong>item_spikes</strong></td><td><strong>Vật phẩm</strong></td><td><span data-option="Q5E6WB2ichV0">Nails</span></td><td><strong>+25 (loại lớn: +50)</strong></td></tr><tr><td>weapon_nailgun</td><td>Vũ khí</td><td><span data-option="Q5E6WB2ichV0">Nails</span></td><td>+30</td></tr><tr><td>weapon_supernailgun</td><td>Vũ khí</td><td><span data-option="Q5E6WB2ichV0">Nails</span></td><td>+30</td></tr><tr><td><strong>item_rockets</strong></td><td><strong>Vật phẩm</strong></td><td><span data-option="j9hBJDPRF5i1">Rockets</span></td><td><strong>+5 (loại lớn: +10)</strong></td></tr><tr><td>weapon_grenadelauncher</td><td>Vũ khí</td><td><span data-option="j9hBJDPRF5i1">Rockets</span></td><td>+5</td></tr><tr><td>weapon_rocketlauncher</td><td>Vũ khí</td><td><span data-option="j9hBJDPRF5i1">Rockets</span></td><td>+5</td></tr><tr><td>monster_ogre</td><td>Đồ rơi</td><td><span data-option="j9hBJDPRF5i1">Rockets</span></td><td>+2</td></tr><tr><td><strong>item_cells</strong></td><td><strong>Vật phẩm</strong></td><td><span data-option="diYA4s5VKaD8">Cells</span></td><td><strong>+6 (loại lớn: +12)</strong></td></tr><tr><td>weapon_lightning</td><td>Vũ khí</td><td><span data-option="diYA4s5VKaD8">Cells</span></td><td>+15</td></tr><tr><td>monster_enforcer</td><td>Đồ rơi</td><td><span data-option="diYA4s5VKaD8">Cells</span></td><td>+5</td></tr></tbody></table>

* Tất cả vật phẩm đạn nhặt được đều có thể gắn cờ "large" (loại lớn), giúp nhân đôi lượng đạn cung cấp.
* **Quái vật bị** [**gib**](L276) **không rơi đạn.**
* Army grunt chết sau 2 phát shotgun nhưng rơi ra 5 viên shell, tức là "lãi" +3 viên. Nếu bạn dùng nhiều loại quái này trong level (màn chơi), hãy cân bằng lại lượng item\_shell cho hợp lý.
* Ogre chết sau hai quả tên lửa, nhưng cũng rơi ra hai quả tên lửa, nên dùng tên lửa bắn chúng coi như "miễn phí". Hoặc theo cách nhìn khác, bạn có thể xem chúng là cách quy đổi các loại đạn khác lấy tên lửa.
  * Vì lý do này, bản mod tái cân bằng Copper giảm lượng đồ rơi của Ogre xuống chỉ còn 1 quả tên lửa.
  * Nhưng đừng *bắt buộc* người chơi phải áp dụng kiểu "tư duy kinh tế" này. Xem mục [Lời khuyên](#advice).
* Đạn đinh (Nails / spikes) là loại đạn duy nhất không rơi ra từ quái vật.

### Giáp

Giáp của người chơi tuân theo một công thức phức tạp quá mức cần thiết, và thành thật mà nói, chúng tôi khuyên bạn cứ lờ mấy chi tiết này đi. Nó chẳng quan trọng đâu. Nhưng để cho đầy đủ thì:

* Khi người chơi bị thương lúc đang mặc giáp, họ mất điểm giáp (thay vì máu) dựa trên tỷ lệ hấp thụ sát thương của loại giáp đó.
  * *ví dụ: Red Armor sẽ hấp thụ 80% sát thương bạn nhận vào và trừ thẳng vào điểm giáp -- trên thực tế, điều đó nghĩa là Red Armor hiếm khi trụ được lâu, dù trông có vẻ bạn nhận được nhiều điểm giáp hơn.*
* Nếu bạn đang có quá nhiều điểm của một màu giáp xịn hơn, bạn sẽ không thể nhặt loại giáp màu kém hơn.
  * *ví dụ: nếu bạn đang có từ 114 điểm Red Armor trở lên, bạn không thể nhặt Yellow Armor.*

<table><thead><tr><th width="176.19858156028369">Loại giáp</th><th width="155">Lượng giáp</th><th width="139">Hấp thụ</th><th>Ngưỡng đổi giáp</th></tr></thead><tbody><tr><td><a href="https://quakewiki.org/wiki/Green_Armor">Green Armor</a> <em>(item_armor1)</em></td><td>+100</td><td>~33%</td><td>--</td></tr><tr><td><a href="https://quakewiki.org/wiki/Yellow_Armor">Yellow Armor</a> <em>(item_armor2)</em></td><td>+150</td><td>~60%</td><td>50 trở xuống (đổi sang Green)</td></tr><tr><td><a href="https://quakewiki.org/wiki/Red_Armor">Red Armor</a> <em>(item_armorInv)</em></td><td>+200</td><td>~80%</td><td><p>113 trở xuống (đổi sang Yellow)</p><p>38 trở xuống (đổi sang Green)</p></td></tr></tbody></table>

* Giáp Green phổ biến trong các map chơi đơn (singleplayer)
* Giáp Yellow được coi là khá mạnh, hãy dùng cẩn thận và tiết chế
* Theo truyền thống, giáp Red rất hiếm, và thường được dành làm phần thưởng cho khu vực bí mật

### Vật phẩm tăng sức mạnh (Powerup)

<table><thead><tr><th width="198.08236536430832">Loại powerup</th><th width="366">Hiệu ứng</th><th>Thời lượng</th></tr></thead><tbody><tr><td><a href="https://quakewiki.org/wiki/Biosuit">Biosuit</a></td><td>Thở dưới nước, không nhận sát thương từ chất nhầy độc, dung nham gây ít sát thương hơn</td><td>30 giây</td></tr><tr><td><a href="https://quakewiki.org/wiki/Ring_of_Shadows">Ring of Shadows</a></td><td>Tàng hình; nhưng một khi bạn tấn công quái vật, nó sẽ nhìn thấy bạn</td><td>30 giây</td></tr><tr><td><a href="https://quakewiki.org/wiki/Mega-Health">Megahealth</a></td><td>+100 máu, bỏ qua giới hạn máu tối đa; cộng dồn tối đa lên 250</td><td>-1 máu khi > 100<br>mỗi 5 giây.</td></tr><tr><td><a href="https://quakewiki.org/wiki/Pentagram_of_Protection">Pentagram</a></td><td>Bất tử, miễn nhiễm với telefrag và phóng điện Thunderbolt dưới nước</td><td>30 giây</td></tr><tr><td><a href="https://quakewiki.org/wiki/Quad_Damage">Quad Damage</a></td><td>Mọi sát thương nhân 4; dễ làm nổ tan xác (gib) quái vật hơn</td><td>30 giây</td></tr></tbody></table>

* trong Quake bản gốc, Biosuit và Ring bị xem là các powerup mờ nhạt với lợi ích hạn chế, phụ thuộc rất nhiều vào level designer
* Quad có lẽ là powerup thú vị nhất
  * cho phép người chơi làm nổ tan xác (gib) zombie chỉ bằng Axe hoặc Shotgun
  * làm nổ tan xác kẻ địch thường xuyên hơn, đồng nghĩa với việc chúng không rơi đạn
  * nhưng cũng là cơ hội để tiết kiệm đạn, ví dụ dùng 1 quả tên lửa quét sạch cả căn phòng
  * sát thương lan từ lựu đạn / tên lửa rất dễ phản chủ, giết chết người chơi ngay lập tức
