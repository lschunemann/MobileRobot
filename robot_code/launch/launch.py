import os
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # 1. Your Motor Driver
        Node(
            package='my_robot_package', # We haven't made a package.xml yet, so we will run this differently later.
            executable='mecanum_driver.py', # Placeholder
            name='motor_driver'
        ),

        # 2. RPLidar Driver
        Node(
            package='sllidar_ros2',
            executable='sllidar_node',
            name='sllidar_node',
            parameters=[{
                'serial_port': '/dev/ttyUSB0',
                'serial_baudrate': 115200,  # A1/A2 use 115200. A3 uses 256000.
                'frame_id': 'laser_frame',
                'inverted': False,
                'angle_compensate': True,
            }],
            output='screen'
        ),

        # 3. Static Transform (TF)
        # This tells ROS where the Lidar is relative to the floor (base_link)
        # Args: x y z yaw pitch roll parent child
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='lidar_tf',
            arguments=['0', '0', '0.1', '0', '0', '0', 'base_link', 'laser_frame']
        )
    ])