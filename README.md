# robot_amr

Code ROS 2 Humble cho AMR-01, robot hai bánh vi sai.

![AMR-01 trong RViz](docs/images/amr_rviz.png)

## Cấu trúc

| Thư mục | Nhiệm vụ | Trạng thái |
|---|---|---|
| [src/amr_description](src/amr_description) | Mô hình robot (URDF), khung tọa độ, cấu hình RViz | Chạy được |
| [src/amr_bringup](src/amr_bringup) | File launch để khởi động hệ thống bằng một lệnh | Chạy được, có xem robot và mô phỏng |
| [src/amr_gazebo](src/amr_gazebo) | Phòng ảo Gazebo Fortress, LiDAR giả lập | Chạy được |
| [src/amr_control](src/amr_control) | Điều khiển hai bánh bằng ros2_control | Chạy được trong Gazebo |
| [src/amr_navigation](src/amr_navigation) | Vẽ bản đồ (SLAM) và tự đi tới đích (Nav2) | Khung |
| [firmware](firmware) | Code Arduino Uno đọc encoder, chạy động cơ | Khung |

"Khung" nghĩa là package đã build được nhưng chưa có nội dung. README trong từng thư mục ghi sẽ thêm gì.

Dữ liệu đi giữa các phần (theo thiết kế, chưa chạy hết):

```text
amr_navigation  -- /cmd_vel -->  amr_control  -- tốc độ bánh -->  Gazebo hoặc robot thật
amr_navigation  <--- /odom ----  amr_control  <--- encoder -----  Gazebo hoặc robot thật
amr_navigation  <--- /scan ---------------------------------  LiDAR
```

## Cài đặt

Cần Ubuntu 22.04 (máy thật hoặc WSL2 trên Windows) đã cài [ROS 2 Humble bản Desktop](https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debs.html).

```bash
sudo apt update
sudo apt install python3-colcon-common-extensions python3-rosdep
sudo rosdep init    # chỉ chạy một lần trên mỗi máy, báo "already exists" thì bỏ qua
rosdep update

git clone -b develop https://github.com/truong-2703/robot_AMR.git
cd robot_AMR
source /opt/ros/humble/setup.bash
rosdep install --from-paths src --ignore-src -y
```

## Build và mở robot trong RViz

Chạy trong thư mục `robot_AMR`:

```bash
colcon build --symlink-install
source install/setup.bash
ros2 launch amr_bringup display.launch.py
```

Bạn sẽ thấy RViz và một cửa sổ nhỏ có hai thanh trượt. Kéo thanh trượt thì bánh xe quay.

Mỗi terminal mới đều phải `source` lại hai file `setup.bash` ở trên. Quên bước này thì ROS 2 báo `Package 'amr_bringup' not found`.

## Chạy robot trong Gazebo

```bash
ros2 launch amr_bringup simulation.launch.py
```

![AMR-01 trong phòng ảo Gazebo](docs/images/amr_gazebo.png)

Cách lái bằng bàn phím và các tùy chọn: xem [amr_gazebo](src/amr_gazebo).

## Quy ước nhánh

- `main`: nhánh chính, chỉ chứa code đã chạy ổn định.
- `develop`: nhánh phát triển, mọi tính năng mới làm ở đây rồi mới gộp vào `main`.
