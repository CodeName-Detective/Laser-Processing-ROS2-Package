from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node
import os


def generate_launch_description():
    tb3_gazebo_dir = get_package_share_directory('turtlebot3_gazebo')

    gazebo_launch = os.path.join(tb3_gazebo_dir, 'launch', 'turtlebot3_world.launch.py')

    set_env_variable = SetEnvironmentVariable(
                            name='TURTLEBOT3_MODEL',
                            value='burger'
                        )

    include_turtlebot3_launch = IncludeLaunchDescription(
                                    PythonLaunchDescriptionSource(gazebo_launch),
                                )
    
    rviz_config_file_path = os.path.join(get_package_share_directory('laser_processing'),'config','laserscan.rviz')
    parameter_file_path = os.path.join(get_package_share_directory('laser_processing'),'config','params.yaml')
    nodes = [
        # Add your code below this line
        Node(
            package='laser_processing',
            executable='crop_lidar_repub',
            name='Crop_Lidar',
            parameters=[parameter_file_path],
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            arguments=['-d',rviz_config_file_path],
        )
    ]
    

    return LaunchDescription([
        set_env_variable,
        include_turtlebot3_launch,
        *nodes,
    ])
