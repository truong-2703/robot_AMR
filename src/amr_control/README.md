# amr_control

Đổi lệnh vận tốc của robot (`/cmd_vel`) thành tốc độ từng bánh, và tính vị trí robot (`/odom`) từ encoder.

**Trạng thái:** mới có khung, chưa có nội dung.

## Sẽ thêm

- `config/`: cấu hình `diff_drive_controller` của ros2_control. Bán kính bánh và khoảng cách hai bánh phải khớp với `amr_params.xacro` (0,0435 m và 0,284 m).
- `launch/`: khởi động các bộ điều khiển.
- Phần giao tiếp với Arduino khi chuyển sang robot thật.
