cmake_minimum_required(VERSION 3.8)
project(amr_control)

find_package(ament_cmake REQUIRED)

# Chép các thư mục này vào install/ để ROS 2 tìm thấy khi chạy.
install(
  DIRECTORY config launch urdf
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
