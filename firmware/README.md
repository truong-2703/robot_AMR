# firmware

Code cho Arduino Uno R3: đọc encoder, chạy hai động cơ, và nhận lệnh từ Raspberry Pi qua USB. Đây không phải package ROS 2 nên `colcon build` bỏ qua thư mục này.

**Trạng thái:** chưa có code. Cần chốt động cơ, encoder và mạch ngắt động lực trước.

## Chân dự kiến

Lấy từ kế hoạch phần cứng R01. Đây là đề xuất, **chưa phải sơ đồ đấu dây**.

| Chân | Dùng cho |
|---|---|
| D0, D1 | Serial với Raspberry Pi |
| D2, D3 | Encoder kênh A, bánh trái và phải |
| D4, D7 | Encoder kênh B |
| D5, D6 và D9, D10 | PWM cho hai cầu H |
| D8, D12 | Bật/tắt từng cầu H |
| A0, A1 | Công tắc cản trước |

## Sẽ thêm

- Đếm xung encoder và điều khiển tốc độ từng bánh (PID).
- Tự dừng động cơ khi mất lệnh từ Raspberry Pi.
