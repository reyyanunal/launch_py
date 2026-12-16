import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    param_dosyasi = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'kaplumbaga_param.yaml'
    )

    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='2.0',
        description='kt1 kaplumbagasinin dogrusal hizi'
    )
    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='1.0',
        description='kt2 kaplumbagasinin dogrusal hizi'
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt1',
            name='sim',
        ),
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt2',
            name='sim',
        ),
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt1',
            name='daire_param',
            parameters=[
                param_dosyasi,
                {'linear_x': LaunchConfiguration('hiz1')},
            ],
        ),
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt2',
            name='daire_param',
            parameters=[
                param_dosyasi,
                {'linear_x': LaunchConfiguration('hiz2')},
            ],
        ),
    ])