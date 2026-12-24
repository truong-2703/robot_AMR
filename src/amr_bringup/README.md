# amr_bringup

Nơi đặt các file launch khởi động nhiều phần cùng lúc.

| Lệnh | Tác dụng |
|---|---|
| `ros2 launch amr_bringup display.launch.py` | Mở robot trong RViz, có thanh trượt quay bánh |
| `ros2 launch amr_bringup display.launch.py gui:=false` | Như trên, không có thanh trượt |
| `ros2 launch amr_bringup simulation.launch.py` | Chạy robot trong phòng ảo Gazebo, kèm RViz. Xem [amr_gazebo](../amr_gazebo) |

## Sẽ thêm

- Launch robot thật: điều khiển động cơ, LiDAR và các cảm biến.
