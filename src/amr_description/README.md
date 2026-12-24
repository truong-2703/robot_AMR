# amr_description

Mô tả hình dáng robot để RViz, Gazebo và Nav2 cùng dùng một mô hình.

| File | Nội dung |
|---|---|
| `urdf/amr_params.xacro` | Mọi kích thước và khối lượng. Muốn đổi robot thì sửa ở đây. |
| `urdf/amr.urdf.xacro` | Các bộ phận (link) và khớp nối (joint) |
| `launch/description.launch.py` | Đọc URDF và phát khung tọa độ (TF) |
| `rviz/amr.rviz` | Cấu hình RViz khi xem robot |
| `rviz/amr_sim.rviz` | Cấu hình RViz khi chạy mô phỏng, có thêm LiDAR và đường đi |

## Khung tọa độ

Theo chuẩn ROS: X tiến, Y sang trái, Z lên. `base_link` nằm giữa trục hai bánh, `base_footprint` là hình chiếu của nó xuống sàn.

Bản CAD H5 R05 dùng hệ trục khác (X tiến, Y lên, Z sang phải). Cách đổi ghi ở đầu file `amr_params.xacro`.

## Số liệu cần đo lại

Các kích thước chính lấy từ CAD H5 R05: bánh Ø87 × 40 mm, tâm hai lốp cách nhau 284 mm. Những số sau mới là ước lượng:

- Khối lượng và trọng tâm.
- Độ cao mặt phẳng quét và tâm quay của LiDAR, vì CAD đang dùng mẫu X3 thay cho X3 Pro.
- Chiều gắn IMU.
- Bán kính bi tựa phía sau.

Xem robot chỉ cần mô hình này. Trước khi chạy Nav2 trên robot thật thì phải đo lại vị trí LiDAR.

## Tự thử

1. Đổi `wheel_radius` trong `amr_params.xacro`, chạy lại lệnh launch và xem robot thay đổi ra sao. Nếu không build với `--symlink-install` thì phải build lại trước.
2. Khi robot đang mở trong RViz, mở terminal khác và xem vị trí LiDAR so với thân robot:

   ```bash
   ros2 run tf2_ros tf2_echo base_link laser_link
   ```
