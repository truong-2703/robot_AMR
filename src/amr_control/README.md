# amr_control

Đổi lệnh vận tốc của robot (`/cmd_vel`) thành tốc độ từng bánh, và tính vị trí robot (`/odom`) từ góc quay của bánh.

**Trạng thái:** chạy được trong Gazebo. Phần giao tiếp với động cơ thật chưa có.

| File | Nội dung |
|---|---|
| `config/controllers.yaml` | Giới hạn tốc độ, gia tốc và các cấu hình khác. Muốn chỉnh robot chạy nhanh chậm thì sửa ở đây. |
| `urdf/amr_ros2_control.xacro` | Khai báo hai bánh với ros2_control |
| `launch/controllers.launch.py` | Bật các bộ điều khiển. `amr_gazebo` tự gọi file này. |

## Các phần của ros2_control

```text
/cmd_vel --> diff_drive_controller -- tốc độ bánh --> phần cứng (Gazebo hoặc động cơ thật)
/odom    <-- diff_drive_controller <-- góc quay ----- phần cứng
/joint_states <-- joint_state_broadcaster <---------- phần cứng
```

- **controller_manager**: chương trình chính, mỗi giây chạy 50 vòng "đọc bánh, tính toán, ra lệnh". Khi mô phỏng, nó nằm bên trong Gazebo.
- **diff_drive_controller**: bộ điều khiển robot hai bánh vi sai.
- **joint_state_broadcaster**: chỉ đọc góc quay của bánh rồi phát ra, để bánh trong RViz quay theo.

Lên robot thật thì chỉ thay phần cứng, hai bộ điều khiển giữ nguyên.

## Xem bộ điều khiển đang chạy

Chạy mô phỏng (xem [amr_gazebo](../amr_gazebo)), rồi mở terminal khác:

```bash
ros2 control list_controllers
ros2 control list_hardware_interfaces
```

Lệnh đầu phải hiện cả hai bộ điều khiển ở trạng thái `active`. Lệnh sau hiện các đường lệnh và đường báo về của từng bánh.

## Tự thử

1. Đổi `linear.x.max_velocity` trong `controllers.yaml` thành `0.1`, chạy lại launch rồi bấm `i`. Xem tốc độ robot tính được:

   ```bash
   ros2 topic echo /odom --field twist.twist.linear.x
   ```
2. Đổi `linear.x.max_acceleration` thành `0.2`. Robot tăng tốc khác trước thế nào?
3. Đổi `wheel_radius` trong `controllers.yaml` thành `0.05`. Launch báo lỗi gì, và vì sao cần báo?

## Sẽ thêm

- Phần giao tiếp với Arduino khi chuyển sang robot thật.
