=== FILE ldb-06 ===
<<<PAGE process/preproduction/scope.md>>>
# Phạm vi (Scope)

quy mô và độ phức tạp chung của một dự án; được kiểm chứng thông qua làm bản mẫu (prototyping)

**Phạm vi (scope)** là quy mô và độ phức tạp chung của một dự án.

Trong giai đoạn [tiền sản xuất](L23) (pre-production), bạn xác định phạm vi ban đầu và các kỳ vọng.

Kinh nghiệm phổ biến trong phát triển game là cứ mặc định mọi dự án đều bắt đầu với phạm vi quá khổ một cách trầm trọng. Ngay cả những dự án nhỏ và có vẻ hợp lý cũng ẩn giấu những vấn đề ngầm. Level design cũng không ngoại lệ; ngay cả một level (màn chơi) nhỏ cũng có thể đòi hỏi rất nhiều vòng lặp chỉnh sửa và chơi thử (playtest) để chứng minh được tính hiệu quả, nếu có thể làm được. Khi còn nghi ngờ, hãy thu hẹp phạm vi lại và cắt bỏ những khía cạnh không cần thiết, không thuộc trụ cột thiết kế (pillar) của game.

Với nhiều kinh nghiệm làm việc hơn (hoặc trong một nhóm, là nhiều sự tin tưởng hơn), dần dần bạn sẽ ước lượng phạm vi dự án *khá hơn một chút*. Nếu bạn còn mới trong việc làm game, chúng tôi gợi ý quy tắc 50%: hãy tưởng tượng ra dự án nhỏ nhất có thể... rồi thẳng tay cắt bỏ -50% phạm vi đó, để đổi lấy +50% cơ hội thực sự hoàn thành được nó.

## Tính khả thi

Khi làm việc trên một dự án lớn hoặc mang tính thương mại, tiền sản xuất là một nghiên cứu về **tính khả thi**: liệu dự án này có thể hoàn thành với thời gian và nguồn lực đề xuất hay không? Đây là một ý tưởng hợp lý hay một giấc mơ viển vông? Mức độ khả thi của nó đến đâu?

Việc lựa chọn game engine và công cụ ảnh hưởng rất lớn đến việc cơ chế và hệ thống nào sẽ tỏ ra khả thi. Ví dụ, làm một game lái xe thế giới mở trên Doom 3 engine sẽ cực kỳ khó khăn, vì engine đó không có hỗ trợ sẵn cho cảnh quan rộng lớn lẫn phương tiện giao thông.

### Engine và công cụ

Tính khả thi phức tạp hơn nhiều so với việc chỉ dùng game engine yêu thích của bạn. Mỗi dự án đều có những nhu cầu và mục tiêu khác nhau.

* Quyền sở hữu: có khôn ngoan không khi phụ thuộc vào một công ty khác? Nhiều studio lớn tự duy trì engine riêng thay vì phụ thuộc vào Unity hay Unreal, dù việc tự làm game engine rõ ràng tốn công sức hơn rất nhiều.
* Nhân lực: bạn có thể tuyển dụng và giữ chân nhân sự không? Chẳng hạn, một studio nhỏ có thể tránh dùng Unreal nếu họ không chống nổi cảnh các studio lớn hơn sang "cuỗm" nhân viên của mình bằng mức lương cao hơn nhiều.
* Công nghệ đi trước (Tech-first): bạn có thể thay đổi thiết kế để phù hợp với công nghệ không? Hãy tưởng tượng một công việc bắt buộc phải dùng Doom engine; làm một game bắn súng sẽ khả thi hơn là làm một game đi cảnh nhảy nhót (platformer) (Doom không có nút nhảy).

## Pipeline (Quy trình xử lý)

Trong phát triển game, **pipeline** là một chuỗi các bước để chuyển đổi một tập tin sang định dạng dễ sử dụng hơn. Tiền sản xuất là lúc bạn tìm ra phần lớn các pipeline của mình.

Một *build pipeline* tạo ra tệp thực thi có thể chơi được để phân phối cho người chơi, trong khi một *art pipeline* có thể tập trung vào việc chuyển đổi hình ảnh 2D hoặc mô hình 3D sang định dạng dùng được cho game engine. Về cơ bản, hễ bạn thấy mấy từ này -- convert, import, export, compile, bake -- thì đó đều là một phần của pipeline.

*Pipeline trong level design* có thể khác biệt rất nhiều. Đôi khi bạn cần những [công cụ](L20) hoặc plugin riêng biệt để tạo địa hình cảnh quan hay dựng các tòa nhà. Trước năm 2010, rất phổ biến việc các game engine đòi hỏi một bước tối ưu hóa / kiểm tra lỗi gọi là "map compile" trước khi nạp tập tin level vào trong game.

## Làm bản mẫu (Prototyping)

Có lẽ cách tốt nhất để đánh giá tính khả thi là làm một **bản mẫu (prototype),** một dự án nhỏ gọn, tập trung nhằm trả lời một câu hỏi.

Năm 1997, hai nhà nghiên cứu của Apple là Stephanie Houde và Charles Hill đã công bố một bài báo nổi tiếng mang tên ["What Do Prototypes Prototype?"](L97). Houde và Hill định nghĩa ba nhóm bản mẫu chính:

* **Vai trò (Role):** nó đáp ứng nhu cầu của người dùng như thế nào, nó đóng vai trò gì trong cuộc sống của họ?
* **Triển khai (Implementation):** nó có khả thi về mặt kỹ thuật không, chúng ta sẽ xây dựng nó như thế nào?
* **Hình thức và cảm giác (Look and feel):** trông nó sẽ ra sao, cảm giác khi trải nghiệm thế nào?

Khi làm bản mẫu cho bất kỳ khía cạnh nào trong số này, bạn đang tạo ra thứ gọi là **proof of concept** (bản chứng minh ý tưởng). Nó có thể là một bản mẫu trên giấy, một bản demo kỹ thuật trên engine, hoặc một level thử nghiệm với bộ điều khiển nhân vật.

[Bố cục (layout)](L3) và [blockout (khối thô)](L4) cũng là những bản mẫu nhằm đi tìm câu trả lời cho các câu hỏi thiết kế.

### Vertical slice (Lát cắt dọc)

Khi bạn cố gắng kết hợp nhiều khía cạnh lại với nhau thành một bản mẫu *tích hợp* lớn hơn, bạn đang tạo ra một **vertical slice** (lát cắt dọc) -- một "lát cắt" mẫu của tựa game hoàn chỉnh, bao gồm thiết kế trải nghiệm (vai trò), chút trau chuốt về âm thanh / hình ảnh (hình thức và cảm giác), cùng nền tảng kỹ thuật chạy được (triển khai).

Việc làm vertical slice buộc cả nhóm phải chứng minh các pipeline của mình. Nếu họ có thể tạo ra một lát cắt đẹp mắt bằng công cụ và quy trình làm việc hiện tại, thì có lẽ các công cụ đó là đủ tốt. Hoặc ngược lại, nếu việc làm vertical slice có cảm giác bất khả thi, thì sẽ cần có những thay đổi lớn trong cách cả nhóm làm việc.

Vertical slice cũng giúp chúng ta ước lượng phạm vi dự án. Nếu mất 5 tháng để làm 10% dự án, thì khả năng là sẽ mất 45 tháng để làm 90% còn lại của game. (À thì, hiển nhiên là mọi thứ phức tạp hơn thế nhiều, nhưng bạn hiểu ý rồi đấy.)
