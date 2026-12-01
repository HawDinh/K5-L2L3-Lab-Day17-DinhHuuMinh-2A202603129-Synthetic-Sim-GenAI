# Ảnh sinh bằng AI

- Công cụ/model: OpenAI `image_gen` tích hợp trong Codex. Công cụ không trả mã phiên bản model; không tự gán tên GPT Image hay Stable Diffusion. Sinh trực tiếp bằng công cụ, không gọi API bằng key cá nhân.
- Ngày thực hiện: 01/12/2026. Có sử dụng Codex hỗ trợ xây prompt, review và gán nhãn bằng quan sát ảnh; nhãn không phải ground truth tự sinh từ simulator.
- Đến bản cập nhật G1 đầu tiên: 37 yêu cầu tạo/chỉnh ảnh, 25 yêu cầu trả ảnh và 12 không trả ảnh. Giữ 20 ảnh trong bộ nộp; 5 kết quả bị thay thế hoặc không được chọn vì bố cục/góc nhìn. Không có ảnh hỏng nặng buộc loại. Các bản nháp không đưa vào thư mục ảnh nộp.
- 20 ảnh độc lập trong bộ nộp, 1536×1024, RGB PNG; riêng `g1_01` là kết quả chỉnh góc camera từ một ảnh AI nháp đã sinh. Không cắt ảnh ghép thành nhiều ảnh, không dùng bản sao hay biến đổi màu để tăng số lượng.
- Tệp nộp: [20 ảnh và boxes.xml](../ai_images/), [prompt nguyên văn từng ảnh](ai_prompts.json), [nguồn tọa độ gán nhãn](ai_annotations.json), [kết quả kiểm tra](validation.json).

## Phân bố và chất lượng

| Nhóm | Số ảnh | person | car | bus |
|---|---:|---:|---:|---:|
| G1 | 4 | 4 | 3 | 4 |
| G2 | 4 | 5 | 4 | 4 |
| G3 | 4 | 10 | 8 | 0 |
| G4 | 4 | 5 | 4 | 4 |
| G5 | 4 | 17 | 20 | 6 |
| Tổng | 20 | 41 | 39 | 18 |

Tổng 98 box. Mỗi nhóm có ít nhất 4 ảnh; không ép mỗi ảnh phải có đủ 3 lớp. `g1_01` đã được người học duyệt: camera ở làn phải, bus ở lề trái chiều đối diện, học sinh từ sau đuôi bước sang phải trên lòng đường. Ảnh này có bus/person, không có ô tô độc lập để gán car; phần nắp xe camera không phải một car riêng. `g1_02`–`g1_04` vẫn là ảnh cũ; `g1_02` và `g1_04` còn trên vỉa hè, đang chờ các ảnh thay thế được duyệt. Không coi prompt là bằng chứng ảnh đã đạt hoàn toàn.

## Quy tắc gán nhãn

- CVAT for images 1.1, task `Day17-ai-images`, [boxes.xml](../ai_images/boxes.xml); đã thử nạp lại bằng công cụ của repo.
- `person`: từng người với box sát phần cơ thể/quần áo nhìn thấy; không bao cả ô, không gán bóng/phản chiếu hay người không phân biệt được sau kính xe. Ba lô/túi sát thân có thể nằm trong đường bao người.
- `car`: sedan, SUV, van; `bus`: xe buýt và minibus chở khách/đưa đón học sinh. Không có lớp xe máy/xe đạp. Phần nắp xe của camera không được gán như xe độc lập.
- Bật `occluded` khi một vật khác che cơ thể/thân xe; dùng `truncated=true` khi vật bị cắt bởi biên. Sương/mưa/tối đơn thuần không được coi là che khuất hình học.
- Bỏ vật dưới khoảng 20×20 px; các box được giữ đều có cả hai chiều ≥20 px trong ảnh gốc. Không suy diễn phần bị che hoàn toàn.
- Tọa độ được quan sát trên ảnh xem 768×512, quy đổi ×2 sang ảnh gốc và kiểm tra overlay; có thể còn sai khác vài pixel ở tóc, gương xe, vùng mưa/sương.

## Lỗi thường gặp và quyết định giữ ảnh

Không thấy ảnh ghép sai cảnh hay người/xe biến dạng nghiêm trọng buộc loại. Tuy vậy bàn tay, khuôn mặt xa, gương, biển số và chi tiết đèn chưa bảo đảm đúng vật lý. Công cụ vẫn tạo chữ/logo dù prompt hạn chế chữ, ví dụ chữ trên xe trường học; không dùng chúng làm nhãn OCR. Số người/xe đôi lúc lệch prompt (đặc biệt G5), do đó nhãn dựa trên ảnh, không dựa trên yêu cầu số lượng. Một số cảnh sạch và điện ảnh; prompt loại xe máy giúp dễ gán nhãn nhưng làm giao thông Việt Nam kém đại diện. G1 đã sửa `g1_01` theo bố cục làn phải nhưng ba ảnh còn lại chưa được thay; G2 có một ảnh chập tối. Giữ ảnh như các biến thể có nêu giới hạn, không báo cáo chúng là dữ liệu thực.

## So với CARLA

Ảnh AI bổ sung trẻ nhỏ/che khuất bởi bus, mưa nhìn thấy rõ, ô/áo mưa, ngõ Việt Nam, sương/ngược sáng và nhiều xe chồng lấn. Bề mặt, cây cối, nhà cửa và tiếp xúc bánh xe thường tự nhiên hơn lô CARLA đã review. CARLA có lợi thế về tham số camera/thời tiết, actor ID, mask và khả năng lấy chuỗi thời gian có kiểm soát; ảnh AI không cung cấp ground truth 3D, visibility chính xác, vị trí camera đã hiệu chuẩn hay seed tái lập trong công cụ này. Cả hai đều có domain gap; chưa huấn luyện/đánh giá nên chưa kết luận tăng mAP hay dùng thay dữ liệu thật.

## G1 · Trẻ xuất hiện từ sau bus đỗ

![Ảnh và box G1](previews/ai_boxes_g1.jpg)

### g1_01.png

[Ảnh gốc](../ai_images/g1_01.png)

Camera nằm giữa làn phải rõ hơn, vạch vàng ở bên trái camera; bus vàng đỗ sát lề trái thuộc chiều đối diện và đầu xe hướng về camera. Học sinh ở phía xa sau đuôi bus, sải bước từ trái ảnh sang phải trên lòng đường; phần tay/thân phía sau còn bị bus che nên person có occluded=1. Bus không bị cắt biên. Không có sedan trong ảnh mới; xóa box car của ảnh cũ. Bố cục được người học duyệt trước khi cập nhật repo. Từ một ảnh chỉ xác nhận tư thế bước và quan hệ che khuất quan sát được, không suy ra vận tốc hay chuỗi chuyển động.

Prompt sinh ảnh nền trước khi chỉnh camera:

```text
Create one photorealistic landscape dashcam photograph for a Vietnamese road-safety education dataset.

The scene is a quiet two-way Vietnamese residential street with right-hand traffic. A clearly visible dashed yellow centerline divides the two directions. The camera is inside a stationary car positioned in its OWN RIGHT-HAND LANE, on the RIGHT side of the centerline. The dashcam looks forward along this right-hand lane; the camera car's hood is visible at the bottom.

On the LEFT side of the image, a school bus is parked close to the LEFT curb, entirely within the opposite-direction lane, facing the camera. Its front windshield, headlights and front bumper face us. Its long side recedes away from the camera toward its far rear. The bus's front is closest to the camera; its rear is farther away.

A schoolchild carrying a backpack is at that FAR REAR corner of the bus, farther from the camera than the bus. The child is taking a walking step from LEFT TO RIGHT in the image, emerging from behind the bus into the roadway toward the centerline. Show the child appearing just to the RIGHT of the distant rear corner of the bus, with part of the trailing body still concealed by the bus. The leading foot is visibly on asphalt. Keep the child near the bus's far rear, on the opposite-direction side of the centerline, at this early stage of crossing.

This is a calm staged pedestrian-safety demonstration on a closed street; all vehicles are stationary. Include Vietnamese low-rise houses, sidewalks and clearly delineated curbs. Natural anatomy, realistic depth and proportions, ordinary daylight, bus wheels in contact with the road. The right-hand lane ahead of the camera remains clear.

Single photograph, 1536x1024, without annotations, arrows, bounding boxes or collage.
```

Prompt chỉnh ảnh nguyên văn:

```text
Edit the attached dashcam photograph. Change the camera's lateral position so that it is unmistakably centered WITHIN THE RIGHT-HAND LANE of this two-way road, rather than near the road centerline. Re-render the perspective from this new viewpoint, not merely crop or pan the original image.

The dashcam is centered over the hood of a stationary car in the middle of the RIGHT lane, pointing straight along that lane. At the bottom visible road area just beyond the hood, the dashed yellow ROAD CENTERLINE must be far to the LEFT of the image center, approximately one quarter of the image width. The right curb is to the right. The midpoint of the right lane between that yellow line and the right curb aligns with the center of the image and the center of the car hood. Perspective lines converge naturally in the distance. Show ample right-lane asphalt directly ahead of the camera, clearly separated from the opposite lane by the yellow line.

Preserve the yellow school bus parked close to the LEFT curb in the opposite-direction lane, with its FRONT facing the camera and its long side receding toward the distant rear. Preserve a schoolchild emerging from behind the FAR REAR corner of this bus, farther from the camera than the bus, taking a step LEFT TO RIGHT into the asphalt roadway. The bus still hides part of the child's trailing body. Keep the child near the far rear, in the opposite-direction half of the road at this early crossing stage.

Preserve the Vietnamese residential street, natural daylight, realistic walking anatomy, realistic proportions and physically plausible road geometry. All vehicles stationary. Produce one photorealistic landscape image, 1536x1024, with no arrows, annotations, boxes or collage.
```

### g1_02.png

[Ảnh gốc](../ai_images/g1_02.png)

Trẻ đeo ba lô xanh chỉ lộ một phần thân và chân ở đuôi bus, đầu bị che. Box chỉ bao phần thấy; occluded=1. Mẫu bù trực tiếp cho lô CARLA gần như không che người.

Prompt nguyên văn:

```text
Single realistic landscape dashcam photograph of a Vietnamese school pickup area. A stationary green school bus parked at the left curb of a quiet Vietnamese residential street. On the sidewalk just behind the rear corner of the bus, a schoolchild with a blue backpack is coming into view, partly hidden by the bus body. One white sedan parked at the right curb. A calm everyday school pickup scene in daylight. Camera mounted inside a stationary car at driver eye level, view along street. Realistic anatomy, vehicles and houses. Exactly one child, one bus, one parked car. No labels or bounding boxes, no collage, no watermark. 1536x1024.
```

### g1_03.png

[Ảnh gốc](../ai_images/g1_03.png)

Trẻ bước ra từ đuôi minibus trắng phía phải tại vạch qua đường; tay/chân đã lộ, một phần thân còn bị xe che. Minibus dùng làm xe đưa đón nên gán bus, không dựa riêng màu sơn.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. Single landscape dashcam photograph, road camera height 1.6 meters, Vietnamese low-rise neighborhood houses. A white school minibus parked on the right side of a Vietnamese neighborhood street. A child wearing a red backpack steps from behind its rear corner into view beside a marked pedestrian crossing, legs visible, one shoulder hidden by the bus. A blue sedan parked on the left. Calm bright morning, all cars stationary. Exactly one child, one bus and one car, no additional people or traffic. Realistic anatomy and physically plausible road geometry. No labels, boxes, collage or watermark. 1536x1024.
```

### g1_04.png

[Ảnh gốc](../ai_images/g1_04.png)

Trẻ đeo ba lô vàng đang đi sát đuôi bus xanh trên vỉa hè; một phần bên trái người bị bus che. Mức che nhẹ, chưa phải pha băng ngang làn; bổ sung bố cục xe bên phải.

Prompt nguyên văn:

```text
Single realistic landscape dashcam photograph of a Vietnamese school pickup area. A stationary blue school bus parked at the right curb of a quiet Vietnamese neighborhood street. A schoolchild with a yellow backpack is walking along the sidewalk and coming into view from behind the bus, partly hidden by its rear corner. One silver sedan is parked on the left. Calm everyday school commute in overcast daylight. Camera mounted inside a stationary car at driver eye level, view along street. Realistic anatomy, vehicles and houses. Exactly one child, one bus, one parked car. No labels or bounding boxes, no collage, no watermark. 1536x1024.
```

## G2 · Đêm mưa, người băng qua đường

![Ảnh và box G2](previews/ai_boxes_g2.jpg)

### g2_01.png

[Ảnh gốc](../ai_images/g2_01.png)

Người cầm ô đỏ băng qua đường dưới mưa rõ, bus xanh phía trước và sedan trắng bị cắt ở mép phải. Box person không bao cả tán ô; áo và chân vẫn phân biệt được.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. Single realistic landscape dashcam photograph, driver eye height 1.6 meters. Hanoi old residential street at night in heavy rain. One adult with a red umbrella crossing from left to right, a stationary white sedan on the right and a blue city bus stopped farther ahead. Wet asphalt, streetlights and rain streaks. Realistic Vietnamese architecture, physically plausible vehicles, natural human anatomy. Calm stationary traffic yielding to pedestrians. Keep all specified objects distinct and clearly visible, no additional traffic or people in distant background. No text, labels, boxes, collage or watermark. Landscape 1536x1024.
```

### g2_02.png

[Ảnh gốc](../ai_images/g2_02.png)

Người mặc áo mưa vàng ở vạch qua đường, bus phải và sedan trái bị cắt biên. Cầu Rồng làm dấu hiệu Đà Nẵng; ánh mưa/phản xạ đẹp nhưng có tính dàn dựng, không dùng ảnh như bằng chứng địa điểm thực.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. Single realistic landscape dashcam photograph, driver eye height 1.6 meters. Da Nang urban road at night in heavy monsoon rain. One adult in a yellow raincoat at a marked pedestrian crossing, a black car stopped on the left and a white bus stopped on the right. Wet road reflections and windshield droplets. Realistic Vietnamese architecture, physically plausible vehicles, natural human anatomy. Calm stationary traffic yielding to pedestrians. Keep all specified objects distinct and clearly visible, no additional traffic or people in distant background. No text, labels, boxes, collage or watermark. Landscape 1536x1024.
```

### g2_03.png

[Ảnh gốc](../ai_images/g2_03.png)

Người cầm ô trong suốt ở giữa, bus trái và xe đỏ phải. Ánh sáng xanh chập tối thay vì đêm sâu; giữ vì mưa/đường ướt rõ, ghi nhận sai lệch thời điểm so với prompt đêm.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. Single realistic landscape dashcam photograph, driver eye height 1.6 meters. Vietnamese suburban avenue at blue hour with heavy rain. An adult with a transparent umbrella crossing ahead, one red compact car stopped on the right and one green public bus stopped on the left. Clearly visible rain and wet asphalt. Realistic Vietnamese architecture, physically plausible vehicles, natural human anatomy. Calm stationary traffic yielding to pedestrians. Keep all specified objects distinct and clearly visible, no additional traffic or people in distant background. No text, labels, boxes, collage or watermark. Landscape 1536x1024.
```

### g2_04.png

[Ảnh gốc](../ai_images/g2_04.png)

Hai người dùng chung ô, thân chồng một phần nên có occluded cho người phía sau. Sedan và bus đều ở mép khung. Mưa dày nhưng các vật thể tiền cảnh vẫn nhận dạng được.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. Single realistic landscape dashcam photograph, driver eye height 1.6 meters. Hue street at night in pouring rain. Two adults crossing together at a zebra crossing, a silver sedan stopped on the left, a cream city bus stopped on the right. Streetlights, puddles, rain streaks, realistic reflections. Realistic Vietnamese architecture, physically plausible vehicles, natural human anatomy. Calm stationary traffic yielding to pedestrians. Keep all specified objects distinct and clearly visible, no additional traffic or people in distant background. No text, labels, boxes, collage or watermark. Landscape 1536x1024.
```

## G3 · Ngõ hẹp ban ngày

![Ảnh và box G3](previews/ai_boxes_g3.jpg)

### g3_01.png

[Ảnh gốc](../ai_images/g3_01.png)

Hai người đi cạnh nhau giữa van trái và xe xanh phải, ngõ hẹp và dây điện. Van gán car theo quy định của lab; không tạo nhãn bus chỉ để đủ ba lớp trong từng ảnh.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. ONE landscape dashcam photograph, eye height 1.6 meters, realistic road camera perspective. Narrow Hanoi residential alley in daylight, a white van parked along the left wall, a blue compact sedan parked along the right wall, two adults walking in the open center. Old plaster buildings, potted plants. Make people and cars distinct, realistic anatomy and vehicle structure. No motorcycles, no extra people or traffic in distance. All vehicles parked. No collage, labels, boxes, watermark or legible signage. 1536x1024.
```

### g3_02.png

[Ảnh gốc](../ai_images/g3_02.png)

Ba người ở ba khoảng cách; người gần che một phần xe đỏ, người phải che nhẹ van. Giữ box riêng cho từng người, gồm phần ba lô/túi sát cơ thể khi tạo đường bao.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. ONE landscape dashcam photograph, eye height 1.6 meters, realistic road camera perspective. Narrow Ho Chi Minh City alley at midday, a red compact car parked on the left, a silver van parked on the right, three adults walking separately along the alley. Low-rise Vietnamese homes and balconies. Make people and cars distinct, realistic anatomy and vehicle structure. No motorcycles, no extra people or traffic in distance. All vehicles parked. No collage, labels, boxes, watermark or legible signage. 1536x1024.
```

### g3_03.png

[Ảnh gốc](../ai_images/g3_03.png)

Ba người đi dọc trái, hai xe đỗ phải với xe trắng bị xe đỏ che. Người xa vẫn có kích thước vượt ngưỡng 20 px ở ảnh gốc; box theo phần thấy của xe trắng.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. ONE landscape dashcam photograph, eye height 1.6 meters, realistic road camera perspective. Tight Vietnamese residential lane in morning sunlight, two parked compact cars facing the camera along the right wall, three adults walking at different distances on the left. Concrete houses and overhead wires. Make people and cars distinct, realistic anatomy and vehicle structure. No motorcycles, no extra people or traffic in distance. All vehicles parked. No collage, labels, boxes, watermark or legible signage. 1536x1024.
```

### g3_04.png

[Ảnh gốc](../ai_images/g3_04.png)

Hai người giữa ngõ, sedan xanh trái và van trắng rất gần phải bị cắt biên. Kiến trúc ngõ và tường cũ hữu ích; van lớn làm mất một phần trường nhìn.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. ONE landscape dashcam photograph, eye height 1.6 meters, realistic road camera perspective. Narrow Hue neighborhood alley in overcast daylight, a parked white delivery van on the right and a parked green sedan on the left, two adults walking between the vehicles. Weathered Vietnamese houses, realistic cramped street. Make people and cars distinct, realistic anatomy and vehicle structure. No motorcycles, no extra people or traffic in distance. All vehicles parked. No collage, labels, boxes, watermark or legible signage. 1536x1024.
```

## G4 · Sương mù hoặc ngược sáng

![Ảnh và box G4](previews/ai_boxes_g4.jpg)

### g4_01.png

[Ảnh gốc](../ai_images/g4_01.png)

Sương dày làm nền giảm tương phản; bus, sedan và người bên lề vẫn có biên thấy được. Sương không đồng nghĩa occluded hình học, nên không bật occluded chỉ vì vật mờ.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. One realistic landscape dashcam photograph, driver eye height 1.6 meters, straight road perspective. Vietnamese rural road in dense morning fog, one green city bus ahead on the left, one white sedan ahead on the right, one adult walking along the right roadside. Mist reduces background contrast but foreground outlines are clear. Physically plausible vehicle geometry and human anatomy. All specified objects separate, no other people or vehicles in background. No labels, boxes, collage, watermark or readable signage. 1536x1024.
```

### g4_02.png

[Ảnh gốc](../ai_images/g4_02.png)

Mặt trời thấp phía trước tạo silhouette người băng qua; bus phải, sedan trái. Người có bóng dài đúng hướng tổng thể; ảnh thiên điện ảnh hơn camera giao thông thô.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. One realistic landscape dashcam photograph, driver eye height 1.6 meters, straight road perspective. Vietnamese suburban street in golden sunrise backlight, a blue bus stopped on the right, a black sedan stopped on the left and one adult crossing the road. Bright low sun and realistic glare, readable foreground silhouettes. Physically plausible vehicle geometry and human anatomy. All specified objects separate, no other people or vehicles in background. No labels, boxes, collage, watermark or readable signage. 1536x1024.
```

### g4_03.png

[Ảnh gốc](../ai_images/g4_03.png)

Đường đồi sương, minibus giữa, sedan đỗ bên phải và hai người trái. Người trái có phần chồng nhau; minibus có thân chở khách nhiều hàng cửa sổ nên xếp bus.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. One realistic landscape dashcam photograph, driver eye height 1.6 meters, straight road perspective. Da Lat hillside road in thick morning fog, one cream minibus traveling ahead in the center, one silver car parked on the right, two adults standing on the left roadside. Diffuse cool light and pine trees. Physically plausible vehicle geometry and human anatomy. All specified objects separate, no other people or vehicles in background. No labels, boxes, collage, watermark or readable signage. 1536x1024.
```

### g4_04.png

[Ảnh gốc](../ai_images/g4_04.png)

Ngược nắng chiều, người qua vạch trước bus vàng và sedan đỏ. Có flare và phản xạ trên nắp xe camera; không gán phần nắp xe của chính camera thành một car riêng.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. One realistic landscape dashcam photograph, driver eye height 1.6 meters, straight road perspective. Vietnamese urban street with strong sunset backlighting, one yellow public bus stopped on the left, one red sedan stopped on the right, one adult pedestrian at a crossing in front. Warm light, natural lens flare, visible foreground details. Physically plausible vehicle geometry and human anatomy. All specified objects separate, no other people or vehicles in background. No labels, boxes, collage, watermark or readable signage. 1536x1024.
```

## G5 · Tan tầm đông đúc

![Ảnh và box G5](previews/ai_boxes_g5.jpg)

### g5_01.png

[Ảnh gốc](../ai_images/g5_01.png)

Hai bus, bốn car và bốn người ở hai vỉa hè; xe trước che phần dưới bus xa. Người trái bị xe tiền cảnh che chân, cần occluded, không suy rộng box xuống chân không thấy.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. ONE realistic landscape dashcam photograph, fixed driver eye level 1.6 meters and road perspective. Hanoi city street at evening rush hour, two public buses and four cars queued ahead, four adults on the sidewalks. Realistic dense stationary urban traffic, Vietnamese shops, overhead wires, warm dusk light. Realistic vehicle shapes, natural human anatomy, distinct foreground objects. No motorcycles or bicycles, no people inside vehicles recognizable through glass. No labels, boxes, collage, watermark or readable text. 1536x1024.
```

### g5_02.png

[Ảnh gốc](../ai_images/g5_02.png)

Một bus và năm car xếp hàng; ba người tiền cảnh và hai người nhỏ bên vỉa hè trái. Prompt không giữ được số lượng người chính xác; gán theo ảnh thực tế, không theo số đã yêu cầu.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. ONE realistic landscape dashcam photograph, fixed driver eye level 1.6 meters and road perspective. Ho Chi Minh City boulevard at afternoon rush hour, one green city bus on the right and five compact cars in a close queue, three adults waiting at a pedestrian crossing on the left. Dense traffic, tropical trees and Vietnamese shophouses. Realistic vehicle shapes, natural human anatomy, distinct foreground objects. No motorcycles or bicycles, no people inside vehicles recognizable through glass. No labels, boxes, collage, watermark or readable text. 1536x1024.
```

### g5_03.png

[Ảnh gốc](../ai_images/g5_03.png)

Hai bus và nhiều xe chồng lấn; ba người bên phải. Xe rất xa có một phần thấy nhỏ vẫn được giữ nếu đủ 20 px mỗi chiều ở ảnh gốc; vật chỉ vài pixel trong nền được bỏ.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. ONE realistic landscape dashcam photograph, fixed driver eye level 1.6 meters and road perspective. Da Nang avenue during morning rush hour, two city buses among four queued cars, three adults walking along the sidewalk. Cars partially occlude each other naturally, realistic Vietnamese buildings and diffuse morning light. Realistic vehicle shapes, natural human anatomy, distinct foreground objects. No motorcycles or bicycles, no people inside vehicles recognizable through glass. No labels, boxes, collage, watermark or readable text. 1536x1024.
```

### g5_04.png

[Ảnh gốc](../ai_images/g5_04.png)

Bốn người băng qua trước hàng xe dừng đèn đỏ, thêm người nhỏ trên vỉa hè phải. Một số car bị người che; box phần thấy có thể chứa khoảng trống trong hình chữ nhật, không suy diễn toàn thân xe bị khuất.

Prompt nguyên văn:

```text
Use case: photorealistic-natural. ONE realistic landscape dashcam photograph, fixed driver eye level 1.6 meters and road perspective. Vietnamese city intersection during evening rush hour, one blue bus and five cars waiting at a red traffic signal, four adult pedestrians crossing in front at a zebra crossing. Dusk street lighting and urban Vietnamese architecture. Realistic vehicle shapes, natural human anatomy, distinct foreground objects. No motorcycles or bicycles, no people inside vehicles recognizable through glass. No labels, boxes, collage, watermark or readable text. 1536x1024.
```

## Mở lại và kiểm tra

```powershell
.\.venv\Scripts\python.exe scripts\validate_submission.py
.\.venv\Scripts\python.exe scripts\label_ai.py --resume ai_images\boxes.xml
```

Mở `out/label_ai.html`; sau khi chỉnh, tải XML và lưu đè đúng `ai_images/boxes.xml`. Bản XML là nhãn nộp chính thức. `ai_annotations.json` là nguồn tọa độ ban đầu; chỉ chạy lại `export_ai_annotations.py` nếu muốn tái tạo từ nguồn đó, vì sẽ ghi đè các chỉnh sửa XML bằng tay. Muốn khớp preview mới, tạo lại overlay từ nhãn đã cập nhật.
