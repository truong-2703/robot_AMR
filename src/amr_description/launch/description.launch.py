"""Đọc mô hình robot và phát các khung tọa độ (TF) của nó."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    default_model = PathJoinSubstitution(
        [FindPackageShare('amr_description'), 'urdf', 'amr.urdf.xacro'])

    # xacro là URDF có biến và macro. Lệnh này đổi nó thành URDF thường.
    robot_description = ParameterValue(
        Command(['xacro ', LaunchConfiguration('model')]), value_type=str)

    return LaunchDescription([
        DeclareLaunchArgument(
            'model', default_value=default_model,
            description='File xacro của robot. Gazebo dùng bản có thêm cảm biến giả lập'),
        DeclareLaunchArgument(
            'use_sim_time', default_value='false',
            description='Đặt true khi chạy với Gazebo'),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[{
                'robot_description': robot_description,
                'use_sim_time': ParameterValue(
                    LaunchConfiguration('use_sim_time'), value_type=bool),
            }],
        ),
    ])
