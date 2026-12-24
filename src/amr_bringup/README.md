# amr_bringup

Nơi đặt các file launch khởi động nhiều phần cùng lúc.

| Lệnh | Tác dụng |
|---|---|
| `ros2 launch amr_bringup display.launch.py` | Mở robot trong RViz, có thanh trượt quay bánh |
| `ros2 launch amr_bringup display.launch.py gui:=false` | Như trên, không có thanh trượt |

## Sẽ thêm

- Launch mô phỏng: Gazebo, điều khiển và RViz.
- Launch robot thật: điều khiển động cơ, LiDAR và các cảm biến.
