"""Bật các bộ điều khiển. Cần có controller_manager đang chạy.

Khi mô phỏng, controller_manager nằm trong Gazebo. File này chờ tới khi nó sẵn sàng.
"""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        # spawner nạp và bật từng bộ điều khiển theo thứ tự, xong thì tự thoát
        Node(
            package='controller_manager',
            executable='spawner',
            output='screen',
            arguments=[
                'joint_state_broadcaster',
                'diff_drive_controller',
                '--controller-manager-timeout', '120',
            ],
        ),
    ])
