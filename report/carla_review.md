# Report review lô ảnh CARLA

Đối chiếu 30 frame được chỉ định với S-01 trong [SCENARIO.md](../SCENARIO.md). Đã xem RGB, overlay, `labels_carla/objects.json`, kiểm tra box với instance mask và class mask. Không dùng nhãn cũ `v1.json`.

Các nhận xét ánh sáng, mưa và tiếp xúc bánh xe là quan sát từ RGB; không suy ra chính xác thời tiết, khoảng cách, vận tốc hay va chạm từ một ảnh. `visibility` là tỷ lệ nhìn thấy do mô phỏng, không phải confidence của detector.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Xe buýt chắn ngang gần hết đường trước tòa nhà đỏ; người đi bộ ở giữa, nhìn đủ cơ thể. Mặt đường và thân xe khá sáng, không thấy mưa rõ; bánh xe có cảm giác thiếu tiếp xúc mặt đường.
- Nhận xét nhãn: Mask người sát dáng, box bus chứa cả vùng nền ở các góc do hình chữ nhật; không thấy xe con rõ để đòi thêm nhãn. Dữ liệu: bus#1: 579×242 px, visibility=0.986; person#3: 42×128 px, visibility=1.0.
- Cần cải thiện kịch bản: Đặt xe buýt bằng raycast xuống mặt đường, bật vật lý và chờ ổn định; tăng precipitation từ 42 lên 70, kiểm tra ảnh trước khi xuất.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Xe buýt ở sát tường đá bên phải; cây bên trái che một phần đuôi/mái xe. Người đi ở sát đầu xe, nền đường có phản quang nhưng chưa thấy hạt mưa.
- Nhận xét nhãn: Mask bus loại phần cây che; visibility 0,938 phù hợp mức che nhẹ. Box người đủ đầu và bàn chân, nên giữ. Dữ liệu: bus#1: 659×271 px, visibility=0.938; person#3: 48×145 px, visibility=1.0.
- Cần cải thiện kịch bản: Dịch bus khỏi mép vỉa hè 0,5–1 m và lấy thêm frame người vừa ló ra ở góc đầu xe; kiểm tra bóng tiếp xúc bánh xe.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Đường rộng có cột đèn và nhà trắng; người trước thân bus hơi nhòe ở chân. Cảnh giống chập tối, xe và người vẫn sáng, lưu lượng quan sát rất thấp.
- Nhận xét nhãn: Mask/box người bám phần cơ thể nhìn thấy; visibility gần 1 nên đây là người lộ rõ, không phải ca khuất mạnh. Dữ liệu: bus#1: 569×240 px, visibility=0.987; person#3: 40×120 px, visibility=0.999.
- Cần cải thiện kịch bản: Thay đổi vận tốc người 0,8–1,5 m/s, lấy các pha trước/khi/sau bus, thêm xe nền có thể nhìn thấy và tăng biểu hiện mưa.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Cây sát trái che một phần bus; người gần bánh sau, xe đỏ nhìn thấy bên phải. Xe buýt chắn ngang đường khá gượng, ánh sáng đèn làm nền sáng.
- Nhận xét nhãn: Mask bus tránh cây; car#16 có box 129×39 và visibility 1, nên giữ. Người rõ, chưa thấy đối tượng lớn bỏ sót. Dữ liệu: bus#1: 533×230 px, visibility=0.926; person#3: 44×123 px, visibility=1; car#16: 129×39 px, visibility=1.0.
- Cần cải thiện kịch bản: Giảm góc yaw bus thành các mức 30/60/90 độ, tránh thân cây, thêm pha người đi từ phía bị bus che ra.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Bus rất lớn, gần chạm mép trái; người ở giữa và chậu cây trên vỉa hè phải. Bánh xe dường như nhấc khỏi mặt đường, mưa không rõ.
- Nhận xét nhãn: car#4 chỉ còn dải 77×5 px, visibility 0,012; nên lọc khỏi bộ phát hiện thông thường hoặc đánh dấu ignore. Box người và mask bus hữu ích. Dữ liệu: bus#1: 713×316 px, visibility=0.987; person#3: 46×156 px, visibility=0.999; car#4: 77×5 px, visibility=0.012.
- Cần cải thiện kịch bản: Tăng khoảng cách bus đến 12–16 m, ổn định vật lý, chỉ nhận xe nền khi có phần nhìn thấy đủ lớn; tăng mưa và độ ướt.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Bus ngang đoạn đường cong cạnh lan can; người trước nửa phải bus, đủ chân tay. Đường trông khá khô, không thể xác nhận mưa 42 chỉ từ ảnh.
- Nhận xét nhãn: Hai đối tượng bus/person được tô đúng phần thấy; người visibility 1, chưa thể hiện nguy cơ xuất hiện đột ngột từ sau bus. Dữ liệu: bus#1: 628×255 px, visibility=0.985; person#3: 44×138 px, visibility=1.
- Cần cải thiện kịch bản: Đổi thời điểm người xuất hiện để bus che 30–70% cơ thể ở một số frame; tăng wetness lên 80 và thêm vũng nước.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Xe con tối bị cắt ở mép trái, bus nằm trước nhà đỏ, người ở giữa. Có phản quang đỏ dưới gầm nhưng mưa yếu.
- Nhận xét nhãn: car#12 chạm biên trái cần giữ và ghi truncated nếu đưa sang nhãn huấn luyện; car#7 chỉ 82×18 px, visibility 0,183 nên lọc/ignore. Dữ liệu: bus#1: 554×228 px, visibility=0.986; person#3: 38×119 px, visibility=1; car#7: 82×18 px, visibility=0.183; car#12: 207×71 px, visibility=0.935.
- Cần cải thiện kịch bản: Cho xe nền vào trọn khung hơn, tạo các ca che khuất có chủ ý thay vì dải dưới gầm, thêm mưa nhìn thấy được.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Ở hầm/cầu chui, cột lớn trái và đèn trần làm bus sáng mạnh; người trước bánh sau. Mặt đường bóng nhưng cảnh có mái che nên không kiểm chứng được mưa ngoài trời.
- Nhận xét nhãn: car#2 chỉ 38×9 px, visibility 0,031, không đủ hình dạng ô tô. Mask người rõ; bus không tô cột che. Dữ liệu: bus#1: 606×260 px, visibility=0.986; car#2: 38×9 px, visibility=0.031; person#3: 49×138 px, visibility=1.
- Cần cải thiện kịch bản: Giữ ca trong hầm làm biến thể ánh sáng, đồng thời lấy frame ra cửa hầm nơi thấy mưa; lọc nhãn xe con quá mỏng.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Bus trước cụm nhà trắng, người ở phía phải trung tâm. Bánh xe và bóng tiếp xúc không thuyết phục, đường thưa và ít dấu hiệu mưa.
- Nhận xét nhãn: Box bus theo được gương; người 43×133 px rõ và visibility 1. Không kết luận thiếu xe chỉ vì không có box car: xe có thể khuất hoàn toàn. Dữ liệu: bus#1: 614×275 px, visibility=0.988; person#3: 43×133 px, visibility=1.
- Cần cải thiện kịch bản: Sửa cao độ bus bằng mô phỏng vật lý; đặt một xe con lệch làn để nhìn thấy thân, chia mưa 42/70/90.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Bus ngang khúc cua khu nhà thấp và thảm cỏ phải; người đi bên trái tâm ảnh. Đèn sáng dịu, nhiều mảng đường trông khô.
- Nhận xét nhãn: Mask người đầy đủ, bus visibility 0,98; hai nhãn dễ, thiếu ví dụ người bị bus che. Dữ liệu: bus#1: 604×255 px, visibility=0.98; person#3: 45×129 px, visibility=1.0.
- Cần cải thiện kịch bản: Cho bus dừng sát lề và người xuất hiện từ đầu/đuôi xe; lấy nhiều pha visibility thay vì luôn để người ở trước thân bus.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Bus có kích thước nhỏ hơn các ảnh gần, nền cây và tường gạch; người trước nửa phải bus. Có vệt sáng trên đường nhưng chưa đủ bằng chứng mưa.
- Nhận xét nhãn: Người 38×115 px vẫn đủ giữ; mask hai lớp phù hợp, bus gần như lộ toàn bộ (0,989). Dữ liệu: bus#1: 544×239 px, visibility=0.989; person#3: 38×115 px, visibility=1.
- Cần cải thiện kịch bản: Thêm mức khoảng cách 8/12/18 m và thay đổi vóc dáng người; xác minh mưa bằng frame RGB thay vì chỉ tin thông số.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Bus rất gần, nghiêng nhẹ trong phối cảnh, người ở trước bánh sau bên trái; nền nhà cao tầng. Bánh xe có vẻ lơ lửng.
- Nhận xét nhãn: Box người 52×146 px đủ đầu chân; bus visibility 0,978, mask không phải độ tin cậy dự đoán. Không thấy xe con rõ. Dữ liệu: bus#1: 680×302 px, visibility=0.978; person#3: 52×146 px, visibility=1.0.
- Cần cải thiện kịch bản: Đưa bus về mặt đường và tăng thời gian chờ vật lý; cân bằng ảnh gần với ảnh xa, giảm phơi sáng khi muốn mô tả đêm.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Bus xa hơn cạnh tường đá sáng; người ở phía trước và xe con chỉ ló trái/dưới bus. Đèn rọi tường tạo tương phản mạnh.
- Nhận xét nhãn: car#2 80×6 px, visibility 0,028 nên ignore; car#17 23×29 px, visibility 0,265 còn rất nhỏ, giữ như ca khó nếu kiểm tra RGB gốc, không suy diễn phần khuất. Dữ liệu: bus#1: 533×216 px, visibility=0.989; car#2: 80×6 px, visibility=0.028; person#3: 36×113 px, visibility=1; car#17: 23×29 px, visibility=0.265.
- Cần cải thiện kịch bản: Dịch xe nền sang trái để có ít nhất nửa thân nhìn thấy; tạo chuỗi người che 25/50/75%, tăng đa dạng khoảng cách.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Bus ngang đường, người ở trái tâm và xe đỏ tại mép phải sát tường. Ánh đèn rõ, bánh bus chưa tạo cảm giác đặt vững.
- Nhận xét nhãn: car#14 181×59 px chạm biên phải (x+w=960), nên giữ nhưng đánh dấu bị cắt; person rõ, mask bus khá sát. Dữ liệu: bus#1: 615×263 px, visibility=0.987; person#3: 48×140 px, visibility=1.0; car#14: 181×59 px, visibility=0.968.
- Cần cải thiện kịch bản: Cho xe đỏ vào khung thêm 1–2 m, thay đổi đèn và vị trí bus; kiểm tra va chạm với vỉa hè và mặt đường.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Người đi sát góc đầu bus bên phải, nền tường đá và cây; phần đường giữa vẫn trống. Đây là vị trí phù hợp để dựng pha người vừa ló ra, nhưng hiện người gần như thấy hết.
- Nhận xét nhãn: Person visibility 0,999, không nên mô tả là bị che nặng; mask/box bám cơ thể và bus. Dữ liệu: bus#1: 564×230 px, visibility=0.981; person#3: 38×122 px, visibility=0.999.
- Cần cải thiện kịch bản: Lùi thời điểm chụp 0,3–0,6 giây để bus che thân người; bổ sung ảnh ngay sau đó và tăng rain/wetness để đạt đêm mưa.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Có hai người: người chính trước bánh trước bus và một người áo xanh trên vỉa hè phải cạnh ghế/thùng rác. Cảnh sáng, bus và người dễ tách.
- Nhận xét nhãn: Cả person#3 và person#7 có box riêng; người thứ hai 53×187 px nên giữ. Không gộp hai người vào một box. Dữ liệu: bus#1: 629×271 px, visibility=0.978; person#3: 48×145 px, visibility=0.999; person#7: 53×187 px, visibility=1.
- Cần cải thiện kịch bản: Mở rộng biến thể nhiều người với quỹ đạo khác nhau; thêm một người bị bus che thật sự, tránh chỉ thay người nền.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Người trước phần đuôi bus bên trái; tường gạch và cây lặp với vài frame khác. Bus gần, bánh xe trông thiếu trọng lượng.
- Nhận xét nhãn: Người 53×148 px, visibility 1; mask rõ. Chưa có nhãn person khuất để bổ sung ca hiếm. Dữ liệu: bus#1: 656×298 px, visibility=0.984; person#3: 53×148 px, visibility=1.0.
- Cần cải thiện kịch bản: Cho người bắt đầu sau đuôi bus, thay blueprint/quần áo và seed; giữ đủ các giai đoạn bị che, ló ra và lộ rõ.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Bus rất lớn, người ở giữa và mũi tên rẽ phải trên đường; vỉa hè/rào trắng bên phải. Có phản chiếu nhưng mưa khó thấy.
- Nhận xét nhãn: Box bus rộng 726 px, person 52×163 px; cả hai gần như lộ toàn bộ. Nhãn đúng phần thấy, độ đa dạng kích thước còn thấp. Dữ liệu: bus#1: 726×292 px, visibility=0.986; person#3: 52×163 px, visibility=1.0.
- Cần cải thiện kịch bản: Tăng khoảng cách camera–bus, thay vị trí ngang và hướng băng qua; sửa tiếp xúc bánh xe, bật mưa mạnh hơn.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ở giao lộ có đèn đỏ, nhà gạch hai bên; người nhìn gần như nghiêng cạnh nên thân hẹp. Bus vẫn chắn ngang nhiều làn.
- Nhận xét nhãn: Box person chỉ rộng 27 px nhưng cao 126 px, không phải nhãn lỗi vì dáng nghiêng; visibility 1, nên giữ. Dữ liệu: bus#1: 582×237 px, visibility=0.988; person#3: 27×126 px, visibility=1.
- Cần cải thiện kịch bản: Thêm các góc quay người 0/45/90 độ, điều khiển bus dừng phù hợp đèn giao thông và cho xe nền xuất hiện ở làn bên.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới cầu cạn với cột bê tông bên phải; người trước phần đầu bus. Kết cấu phía trên khá sáng, bus có cảm giác lơ lửng.
- Nhận xét nhãn: Mask bus loại nền cầu/cột, người 41×128 px còn rõ. Không thấy mask cho kết cấu là đúng vì bộ này chỉ có ba lớp. Dữ liệu: bus#1: 594×258 px, visibility=0.986; person#3: 41×128 px, visibility=1.0.
- Cần cải thiện kịch bản: Giữ biến thể dưới cầu, bổ sung đầu ra cầu với mưa và chói đèn; raycast mặt đường tại vị trí spawn bus.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Bus trước giao lộ, một ô tô tối ló bên trái cùng đèn pha; người ở trước đuôi bus. Mặt đường có vùng sáng do đèn.
- Nhận xét nhãn: car#4 129×77 px, visibility 0,58 là ca che khuất hữu ích; car#2 chỉ 6×2 px, visibility 0,001 nên ignore. Box người rõ. Dữ liệu: bus#1: 687×271 px, visibility=0.985; car#2: 6×2 px, visibility=0.001; person#3: 54×154 px, visibility=1.0; car#4: 129×77 px, visibility=0.58.
- Cần cải thiện kịch bản: Đặt xe con lệch bus thêm để có nhiều mức che 0,25/0,5/0,75; loại dải vài pixel khỏi đánh giá phát hiện.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Trong hầm, cột trái che đuôi bus; người ở trước đầu xe. Phản xạ đèn trần nổi bật, mưa không thể nhìn trong vùng có mái.
- Nhận xét nhãn: Bus visibility 0,862 đúng với bị cột che; mask không tô cột, người lộ đủ nên giữ cả hai. Dữ liệu: bus#1: 552×249 px, visibility=0.862; person#3: 44×137 px, visibility=1.
- Cần cải thiện kịch bản: Quét vị trí camera ngang ±0,5 m để thay che khuất bus, đồng thời cho người bước ra từ vùng cột/bus che; thêm ảnh ngoài hầm.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Dưới kết cấu cầu, nhà gạch đỏ bên phải; người ở giữa trước thân bus, ánh sáng vàng làm cảnh sáng hơn đêm mưa.
- Nhận xét nhãn: Người 49×153 px đủ lớn; bus visibility 0,984, mask bám thân/gương. Không có che khuất người đáng kể. Dữ liệu: bus#1: 683×282 px, visibility=0.984; person#3: 49×153 px, visibility=1.
- Cần cải thiện kịch bản: Giảm phơi sáng trong dải kiểm soát, thêm vùng trời/mưa ngoài cầu; đa dạng blueprint bus và vị trí người thay vì lặp bố cục.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Cột cầu lớn ở giữa che bus khá mạnh; người đứng trước cột trong vùng rất tối, gần hòa vào nền. Không nên nhầm tương phản thấp với bị che hình học.
- Nhận xét nhãn: Bus visibility 0,66 phù hợp cột che; người visibility 1 dù RGB tối. Mask người cần đối chiếu ảnh sáng hơn để kiểm tra rìa, giữ như ca thiếu sáng. Dữ liệu: bus#1: 628×274 px, visibility=0.66; person#3: 53×150 px, visibility=1.0.
- Cần cải thiện kịch bản: Giữ ca khó này, thêm phơi sáng sáng hơn 1–2 EV làm đối chứng và frame người rời bóng cột; kiểm tra bus không xuyên công trình.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Giao lộ tối có vạch qua đường, người ở bên phải tâm; xe đỏ ló sau đầu bus. Đây là ảnh gần ý đêm hơn nhiều frame sáng.
- Nhận xét nhãn: car#6 57×36 px, visibility 0,457 nên giữ như ca khuất; car#2 3×3 px, visibility 0,002 nên ignore. Person không bị che mạnh. Dữ liệu: bus#1: 547×248 px, visibility=0.987; car#2: 3×3 px, visibility=0.002; person#3: 33×117 px, visibility=1.0; car#6: 57×36 px, visibility=0.457.
- Cần cải thiện kịch bản: Tăng mưa nhìn thấy được và vũng nước, lấy thêm pha xe đỏ ló nhiều hơn; giữ ánh sáng tối nhưng tránh mất toàn bộ chi tiết người.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới cầu cạn kéo dài, bus và người ở giữa khung; xe con ở rất xa trái chỉ là vệt nhỏ. Bánh xe vẫn có dấu hiệu nhấc khỏi đường.
- Nhận xét nhãn: car#4 chỉ 9×4 px dù visibility 1: hoàn toàn lộ nhưng quá nhỏ, nên lọc. Người 48×146 px và bus đủ giữ. Dữ liệu: bus#1: 654×279 px, visibility=0.987; person#3: 48×146 px, visibility=1.0; car#4: 9×4 px, visibility=1.
- Cần cải thiện kịch bản: Áp dụng cả ngưỡng kích thước và visibility, đặt xe nền gần hơn; sửa cao độ bus và thêm đoạn mưa ngoài cầu.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Đường hẹp sát tường/cột lớn trái, bus che ngang và người ở rìa bóng tối bên trái. RGB rất tối, bus bị công trình che.
- Nhận xét nhãn: Bus visibility 0,797; người 29×131 px và visibility 1 nhưng tương phản thấp. Giữ ca tối, không vẽ box nới sang phần không nhìn được. Dữ liệu: bus#1: 492×243 px, visibility=0.797; person#3: 29×131 px, visibility=1.
- Cần cải thiện kịch bản: Tăng ánh đèn xe hoặc phơi sáng có kiểm soát, tạo cặp cùng cảnh sáng/tối; dịch bus tránh sát tường rồi kiểm tra va chạm.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Bus trước tòa nhà cao, người chính sát đầu xe và người thứ hai trên vỉa hè phải; hai người tách biệt rõ, cảnh khá sáng.
- Nhận xét nhãn: Có person#3 và person#29 (40×92 px, visibility 0,999); giữ cả hai. Người xa không phải xe hay bóng, box riêng phù hợp. Dữ liệu: bus#1: 670×274 px, visibility=0.98; person#3: 53×152 px, visibility=1.0; person#29: 40×92 px, visibility=0.999.
- Cần cải thiện kịch bản: Thêm pha người thứ hai xuất hiện sau bus, biến đổi khoảng cách và quần áo; tăng mưa thay vì chỉ tăng phản quang mặt đường.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Bus ngang trước cột đèn trắng và tín hiệu giao thông; người ở trái tâm hơi nhòe chân. Đường trống, mưa không rõ.
- Nhận xét nhãn: Person 40×131 px, visibility 1, box bao đủ dáng; bus mask rõ. Chưa thấy lý do thêm nhãn car khi không có xe rõ trong RGB. Dữ liệu: bus#1: 598×245 px, visibility=0.982; person#3: 40×131 px, visibility=1.0.
- Cần cải thiện kịch bản: Quét motion blur theo vận tốc và thêm xe nền trong trường nhìn; dùng nhiều seed, kiểm soát bus để không lơ lửng.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Bus xa hơn cạnh tường đá phải, người trước đầu xe và dải ô tô nhỏ dưới nửa trái bus. Đèn rọi tường mạnh, cảnh vẫn ít mưa nhìn thấy.
- Nhận xét nhãn: car#2 81×11 px, visibility 0,094 nên ignore/lọc; person 38×117 px đủ giữ, mask bus gần trọn. Dữ liệu: bus#1: 539×226 px, visibility=0.985; car#2: 81×11 px, visibility=0.094; person#3: 38×117 px, visibility=1.
- Cần cải thiện kịch bản: Dịch ô tô ra khỏi gầm bus để nhìn đủ hình dạng; lấy chuỗi người vừa ló ra, tăng precipitation 70–90 và xác nhận bằng RGB.

## Tổng kết cả lô

### Bằng chứng định lượng

- 30/30 ảnh có bus; tổng đối tượng có phần nhìn thấy: {'bus': 30, 'person': 32, 'car': 14}. Có 8 box car có ít nhất một chiều dưới 20 px. Ngưỡng này là quy tắc QC đề xuất, không sửa nhãn gốc.

- Có 32 nhãn person nhìn thấy; visibility nhỏ nhất = 0.999. Vì vậy lô review thiếu người bị bus che đáng kể, dù có bus bị cây/cột che.

- Kiểm tra tự động 30 cặp instance/class mask: số pixel nhìn thấy và hộp bao tính từ instance mask khớp `objects.json`; pixel từng instance có class đúng. Điều này xác nhận tính nhất quán nội bộ, không chứng minh tuyệt đối nhãn đúng ngữ nghĩa với RGB.

### Ba vấn đề lặp lại

1. Thời tiết/ánh sáng: nhiều ảnh trông sáng như chập tối có đèn mạnh; vệt mưa không rõ, mặt đường ướt không đồng đều. Ảnh trong hầm có thể bóng do đèn, không chứng minh có mưa. Không thể xác nhận −8°, mưa 42, mây 66, sương 12 chỉ từ RGB.

2. Bố trí bus và người: bus thường nằm gần ngang toàn bộ đường, nhiều frame có dấu hiệu thiếu bóng/tiếp xúc bánh xe. Người chính gần như luôn ở phía camera nhìn thấy trước bus; thiếu pha khuất→ló ra. Cần kiểm tra vật lý và va chạm bằng simulator trước khi quy kết lỗi.

3. Đa dạng và nhãn: lặp bus trắng/xanh và nhân vật chính; cảnh quan có thay đổi (nhà, giao lộ, hầm, cầu) nhưng bố cục bus/người tương tự. Nhiều car chỉ còn vài pixel hoặc một dải dưới gầm. Mật độ thấy trong ảnh thấp; giới hạn tối đa 40 xe/20 người là của toàn bản đồ, không phải số vật thể bắt buộc trong camera.

### Tình huống còn thiếu

Trẻ em/người vóc nhỏ xuất hiện sau đầu hoặc đuôi bus; người che 25–75%; nhiều người giao cắt; đêm mưa có giọt kính/chói đèn; ngõ Việt Nam có xe đỗ; sương dày/ngược sáng; tan tầm nhiều xe trong trường nhìn. Nhóm G1–G5 của bộ AI bổ sung các hướng này.

### Đề xuất lần chạy sau

| Thành phần | Thử nghiệm đề xuất | Tiêu chí QC |
|---|---|---|

| Bus | Raycast xuống đường, bật vật lý, chờ 2–3 s; khoảng cách 8/12/18 m, yaw 30/60/90° | Không lơ lửng/xuyên nền; giữ riêng ca chắn ngang có chủ đích |

| Người | Lấy chuỗi trước/khi/sau ló ra ở đầu và đuôi bus; vận tốc 0,8/1,2/1,5 m/s | Mỗi mức visibility 0,25/0,5/0,75/1 có mẫu; nhiều blueprint, trang phục |

| Thời tiết | So sánh mưa 42/70/90, wetness 50/80/100, sương 12/35/60, sun −8/−15° | Kiểm tra RGB thấy mưa/sương; còn chi tiết người, tránh cháy đèn |

| Giao thông | Giữ giới hạn toàn map, điều phối 3–8 xe và 2–6 người vào trường nhìn | Có xe con đủ lớn, nhiều mức che; không chỉ tăng số actor toàn map |

| Camera/nhãn | Giữ baseline 960×540/FOV 90°, thay offset nhỏ và exposure; box phần thấy | Bỏ/ignore vật <20 px một chiều hoặc visibility cực thấp; giữ ca khuất lớn đủ nhận dạng |

| Đánh giá | Nhiều seed/địa điểm; chia train/val/test theo lần chạy | Tránh các frame gần nhau lọt sang nhiều split; đo kết quả riêng trên dữ liệu thật |


Các giá trị thay đổi là đề xuất, chưa chạy lại CARLA. Không tuyên bố đã cải thiện độ chính xác mô hình vì lab này chưa huấn luyện/đánh giá detector.
