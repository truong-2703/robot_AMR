# amr_gazebo

Mô phỏng robot trong phòng ảo để thử điều khiển và điều hướng khi chưa có robot thật.

Dùng **Gazebo Fortress**, bản Gazebo [chính thức đi kèm ROS 2 Humble](https://gazebosim.org/docs/all/ros_installation).

| File | Nội dung |
|---|---|
| `worlds/room.sdf` | Phòng 6 × 5 m, có một vách ngăn và bốn vật cản |
| `urdf/amr_gazebo.urdf.xacro` | Robot từ `amr_description`, thêm LiDAR giả lập, độ bám và phần nối ros2_control với Gazebo |
| `config/bridge.yaml` | Các topic đi qua lại giữa Gazebo và ROS 2 |
| `config/controllers_sim.yaml` | Các giá trị của bộ điều khiển chỉ dùng khi mô phỏng |
| `launch/gazebo.launch.py` | Mở phòng, thả robot, bật bộ điều khiển và cầu nối |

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
| `render_engine` | tự chọn | `ogre` trên WSL2 vì `ogre2` làm Gazebo văng ([lỗi đã biết](https://github.com/gazebosim/gz-rendering/issues/662)), `ogre2` trên máy cài Ubuntu trực tiếp vì `ogre` có thể làm LiDAR đo sai |
| `headless` | `false` | `true`: không mở cửa sổ Gazebo, máy nhẹ hơn |
| `rviz` | `true` | `false`: không mở RViz |
| `x`, `y`, `yaw` | `0` | Vị trí và hướng thả robot |

## Dữ liệu đi như thế nào

```text
bàn phím -- /cmd_vel --> amr_control --> hai bánh trong Gazebo
RViz    <-- /odom, /tf, /joint_states -- amr_control <-- hai bánh trong Gazebo
RViz    <-- /scan -- cầu nối <-- LiDAR trong Gazebo
```

`/odom` được tính từ góc quay của bánh, giống như robot thật tính từ encoder. Vì vậy khi robot húc vào tường và bánh trượt, `/odom` vẫn tăng dù robot đứng yên.

## Kiểm tra LiDAR

Trong RViz, các chấm LiDAR phải nằm trên tường và vật cản. Nếu chúng dồn thành một vòng nhỏ quanh robot (mọi tia đều báo khoảng 0,12 m) thì thử bộ vẽ còn lại, ví dụ thêm `render_engine:=ogre2`.

## Tự thử

1. Xem LiDAR gửi bao nhiêu lần mỗi giây (khoảng 8 nếu máy chạy kịp thời gian thật):

   ```bash
   ros2 topic hz /scan
   ```
2. Cho robot húc vào thùng màu cam rồi giữ phím `i`. So robot trong Gazebo với robot trong RViz: vì sao chúng lệch nhau?
3. Thêm một vật cản: chép một khối `<model>` trong `room.sdf`, đổi `name` và `<pose>`, rồi chạy lại.

## Số liệu ước lượng

Tốc độ và gia tốc tối đa (nằm trong `amr_control/config/controllers.yaml`), độ bám, độ nhiễu LiDAR và khối lượng robot chưa đo trên robot thật. Mô phỏng này đủ để học và thử thuật toán, chưa đủ để kết luận về động cơ.

## Sẽ thêm

- Camera và IMU giả lập.
