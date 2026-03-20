import os

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import AnyLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    mavros_share = get_package_share_directory("mavros")
    mavros_launch = os.path.join(mavros_share, "launch", "px4.launch")

    mavros = IncludeLaunchDescription(
        AnyLaunchDescriptionSource(mavros_launch),
        launch_arguments={
            "fcu_url": "udp://:14540@127.0.0.1:14580",
        }.items(),
    )

    mppi_node = Node(
        package="mppi",
        executable="mppi_node",
        name="mppi",
        output="screen",
        parameters=[{
            "takeoff_z": 3.0,

            "goal_x": 24.0,
            "goal_y": 0.0,
            "goal_z": 3.0,
            "goal_yaw": 0.0,

            "obs_x": [
                4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0, 20.0,
                4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0, 20.0,
                6.0, 9.0, 12.0, 15.0, 18.0,
            ],
            "obs_y": [
                5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0,
                -5.0, -5.0, -5.0, -5.0, -5.0, -5.0, -5.0, -5.0, -5.0,
                2.2, -2.2, 2.2, -2.2, 2.2,
            ],
            "obs_r": [
                1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0,
                1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0,
                1.5, 1.5, 1.5, 1.5, 1.5,
            ],

            "startup_wait_sec": 3.0,
        }],
    )

    delayed_mppi = TimerAction(
        period=3.0,
        actions=[mppi_node]
    )

    return LaunchDescription([
        mavros,
        delayed_mppi,
    ])