import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    pkg_my_bot = get_package_share_directory('my_bot')

    # 1. Start Gazebo, robot_state_publisher, ros_gz_bridge, and RViz2
    sim_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_my_bot, 'launch', 'launch_sim.launch.py')
        )
    )

    # 2. Start slam_toolbox after a 3-second delay so Gazebo /clock and /scan are ready
    slam_launch = TimerAction(
        period=3.0,
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(pkg_my_bot, 'launch', 'slam.launch.py')
                )
            )
        ]
    )

    # 3. Open keyboard teleop in its own dedicated terminal window for driving
    teleop_node = Node(
        package='teleop_twist_keyboard',
        executable='teleop_twist_keyboard',
        name='teleop_twist_keyboard',
        prefix='gnome-terminal --',
        output='screen'
    )

    return LaunchDescription([
        sim_launch,
        slam_launch,
        teleop_node
    ])