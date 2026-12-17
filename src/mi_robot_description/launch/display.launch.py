import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    # 1. Ruta al URDF dentro de install/ (por eso pusimos la línea install en CMakeLists)
    pkg = get_package_share_directory('mi_robot_description')
    xacro_file = os.path.join(pkg, 'urdf', 'mi_robot.urdf.xacro')

    # 2. Ejecuta xacro y entrega el resultado como TEXTO (str), sin pasar por YAML
    robot_description = ParameterValue(Command(['xacro ', xacro_file]), value_type=str)

    # 3. Los tres nodos que antes abrías en 3 terminales
    return LaunchDescription([
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': robot_description}]),
        Node(package='joint_state_publisher_gui', executable='joint_state_publisher_gui'),
        Node(package='rviz2', executable='rviz2',
             arguments=['-d', os.path.join(pkg, 'rviz', 'display.rviz')]),
    ])
