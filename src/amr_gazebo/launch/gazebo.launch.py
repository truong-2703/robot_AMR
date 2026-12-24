"""Mở phòng ảo trong Gazebo Fortress và thả robot vào đó."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution, PythonExpression
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    gazebo_share = FindPackageShare('amr_gazebo')
    headless = LaunchConfiguration('headless')

    # -s: chỉ chạy phần tính toán, không mở cửa sổ
    headless_flag = PythonExpression(["'-s ' if '", headless, "' == 'true' else ''"])

    return LaunchDescription([
        DeclareLaunchArgument(
            'world', default_value='room.sdf',
            description='Tên file phòng ảo trong thư mục worlds'),
        DeclareLaunchArgument(
            'headless', default_value='false',
            description='true: chạy mô phỏng mà không mở cửa sổ Gazebo'),
        DeclareLaunchArgument(
            'render_engine', default_value='ogre',
            description='ogre: chạy được trên WSL2. ogre2: đẹp hơn nhưng bị văng trên WSL2'),
        DeclareLaunchArgument('x', default_value='0.0', description='Vị trí thả robot (m)'),
        DeclareLaunchArgument('y', default_value='0.0', description='Vị trí thả robot (m)'),
        DeclareLaunchArgument('yaw', default_value='0.0', description='Hướng ban đầu (rad)'),

        # Gazebo. -r: chạy ngay, không chờ bấm nút Play
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                PathJoinSubstitution(
                    [FindPackageShare('ros_gz_sim'), 'launch', 'gz_sim.launch.py'])),
            launch_arguments={
                'gz_args': [
                    '-r ', headless_flag,
                    '--render-engine ', LaunchConfiguration('render_engine'), ' ',
                    PathJoinSubstitution(
                        [gazebo_share, 'worlds', LaunchConfiguration('world')]),
                ],
                # Đóng cửa sổ Gazebo thì tắt luôn các node còn lại
                'on_exit_shutdown': 'true',
            }.items()),

        # Mô hình robot và TF, bản có thêm cảm biến và bộ lái cho Gazebo
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                PathJoinSubstitution(
                    [FindPackageShare('amr_description'), 'launch', 'description.launch.py'])),
            launch_arguments={
                'model': PathJoinSubstitution([gazebo_share, 'urdf', 'amr_gazebo.urdf.xacro']),
                'use_sim_time': 'true',
            }.items()),

        # Thả robot vào phòng
        Node(
            package='ros_gz_sim',
            executable='create',
            output='screen',
            arguments=[
                '-name', 'amr_01',
                '-topic', 'robot_description',
                '-x', LaunchConfiguration('x'),
                '-y', LaunchConfiguration('y'),
                '-z', '0.01',
                '-Y', LaunchConfiguration('yaw'),
            ],
        ),

        # Cầu nối topic giữa Gazebo và ROS 2
        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            output='screen',
            parameters=[{
                'config_file': PathJoinSubstitution([gazebo_share, 'config', 'bridge.yaml']),
                'use_sim_time': True,
            }],
        ),
    ])
