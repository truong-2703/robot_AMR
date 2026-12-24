# amr_gazebo

Mô phỏng robot trong phòng ảo để thử điều khiển và điều hướng khi chưa có robot thật.

Dùng **Gazebo Fortress**, bản Gazebo [chính thức đi kèm ROS 2 Humble](https://gazebosim.org/docs/all/ros_installation).

| File | Nội dung |
|---|---|
| `worlds/room.sdf` | Phòng 6 × 5 m, có một vách ngăn và bốn vật cản |
| `urdf/amr_gazebo.urdf.xacro` | Robot từ `amr_description`, thêm LiDAR giả lập, bộ lái hai bánh và độ bám |
| `config/bridge.yaml` | Các topic đi qua lại giữa Gazebo và ROS 2 |
| `launch/gazebo.launch.py` | Mở phòng, thả robot, bật cầu nối |

## Chạy

Mở cả Gazebo và RViz (terminal 1):

```bash
ros2 launch amr_bringup simulation.launch.py
```

Lái robot bằng bàn phím (terminal 2, nhớ `source install/setup.bash` trước):

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -p speed:=0.2 -p turn:=0.8
```

Bấm vào terminal 2 rồi dùng phím: `i` tiến, `,` lùi, `j` quay trái, `l` quay phải, `k` dừng. Robot giữ lệnh cuối cùng, nên nó chạy tiếp cho tới khi bạn bấm `k`.

Tham số thêm sau lệnh launch:

| Tham số | Mặc định | Tác dụng |
|---|---|---|
| `render_engine` | `ogre` | Giữ `ogre` trên WSL2. `ogre2` đẹp hơn nhưng làm Gazebo văng trên WSL2 ([lỗi đã biết](https://github.com/gazebosim/gz-rendering/issues/662)) |
| `headless` | `false` | `true`: không mở cửa sổ Gazebo, máy nhẹ hơn |
| `rviz` | `true` | `false`: không mở RViz |
| `x`, `y`, `yaw` | `0` | Vị trí và hướng thả robot |

## Dữ liệu đi như thế nào

```text
bàn phím -- /cmd_vel --> cầu nối --> Gazebo quay hai bánh
RViz    <-- /scan, /odom, /tf, /joint_states -- cầu nối <-- Gazebo
```

`/odom` được tính từ góc quay của bánh, giống như robot thật tính từ encoder. Vì vậy khi robot húc vào tường và bánh trượt, `/odom` vẫn tăng dù robot đứng yên.

## Tự thử

1. Xem LiDAR gửi bao nhiêu lần mỗi giây (khoảng 8 nếu máy chạy kịp thời gian thật):

   ```bash
   ros2 topic hz /scan
   ```
2. Cho robot húc vào thùng màu cam rồi giữ phím `i`. So robot trong Gazebo với robot trong RViz: vì sao chúng lệch nhau?
3. Thêm một vật cản: chép một khối `<model>` trong `room.sdf`, đổi `name` và `<pose>`, rồi chạy lại.

## Số liệu ước lượng

Tốc độ và gia tốc tối đa, độ bám, độ nhiễu LiDAR và khối lượng robot chưa đo trên robot thật. Mô phỏng này đủ để học và thử thuật toán, chưa đủ để kết luận về động cơ.

## Sẽ thêm

- Camera và IMU giả lập.
- Thay bộ lái có sẵn của Gazebo bằng `amr_control` (ros2_control).
