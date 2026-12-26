"""Hive in Gazebo with the same controllers as on hardware."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    sim_share = FindPackageShare('hive_simulation')
    description_package = LaunchConfiguration('description_package')
    world = LaunchConfiguration('world')
    gz_launch = PathJoinSubstitution([FindPackageShare('ros_gz_sim'), 'launch', 'gz_sim.launch.py'])
    return LaunchDescription([
        DeclareLaunchArgument('description_package', default_value='hive_description'),
        DeclareLaunchArgument('world', default_value='empty.sdf'),
        DeclareLaunchArgument('gui', default_value='true'),
        IncludeLaunchDescription(gz_launch, condition=IfCondition(LaunchConfiguration('gui')),
                                 launch_arguments={'gz_args': ['-r ', world]}.items()),
        IncludeLaunchDescription(gz_launch, condition=UnlessCondition(LaunchConfiguration('gui')),
                                 launch_arguments={'gz_args': ['-r -s ', world]}.items()),
        IncludeLaunchDescription(
            PathJoinSubstitution([FindPackageShare(description_package), 'launch', 'description.launch.py']),
            launch_arguments={
                'xacro_file': PathJoinSubstitution([sim_share, 'urdf', 'robot_gz.urdf.xacro']),
                'hardware_plugin': 'gz_ros2_control/GazeboSimSystem',
                'use_sim_time': 'true',
            }.items(),
        ),
        Node(package='ros_gz_sim', executable='create',
             arguments=['-topic', 'robot_description', '-name', 'hive', '-z', '0.05']),
        Node(package='ros_gz_bridge', executable='parameter_bridge',
             arguments=['/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock']),
        IncludeLaunchDescription(
            PathJoinSubstitution([FindPackageShare('hive_controllers'), 'launch', 'controllers.launch.py']),
            launch_arguments={
                'description_package': description_package,
                'overrides': PathJoinSubstitution([sim_share, 'config', 'sim_overrides.yaml']),
            }.items(),
        ),
    ])
