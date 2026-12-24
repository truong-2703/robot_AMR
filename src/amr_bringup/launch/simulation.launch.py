"""Chạy robot trong phòng ảo Gazebo và xem dữ liệu của nó trong RViz."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'rviz', default_value='true',
            description='false: chỉ mở Gazebo, không mở RViz'),

        # Phòng ảo, robot và cầu nối topic.
        # Các tham số như render_engine, headless xem trong gazebo.launch.py.
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                PathJoinSubstitution(
                    [FindPackageShare('amr_gazebo'), 'launch', 'gazebo.launch.py']))),

        Node(
            package='rviz2',
            executable='rviz2',
            condition=IfCondition(LaunchConfiguration('rviz')),
            arguments=['-d', PathJoinSubstitution(
                [FindPackageShare('amr_description'), 'rviz', 'amr_sim.rviz'])],
            parameters=[{'use_sim_time': True}],
        ),
    ])
