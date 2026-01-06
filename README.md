# Laser Processing ROS2 Package

## Overview

This ROS2 package, `laser_processing`, provides a node designed to process and filter LiDAR data from a robot. It subscribes to raw LaserScan data, applies user-defined spatial and angular filters (cropping), and republishes the refined data to a new topic.

This implementation was developed for the TurtleBot3 platform, which features a 360-degree LiDAR sensor.
![alt text](image.png)

## Features

* **LiDAR Subscribing:** Listens to the `/scan` topic for `sensor_msgs/LaserScan` messages.
* **Dynamic Cropping:** Filters laser data based on:
* **Angle:** Define a specific field of view (e.g., only the front 90 degrees).
* **Distance:** Define minimum and maximum detection ranges.


* **Data Normalization:** Converts standard  to  coordinates to a  to  range for intuitive processing.
* **Republishing:** Outputs the processed data to `/cropped_scan`.

---

## Installation & Setup

### Prerequisites

* ROS2 (Humble recommended)
* [TurtleBot3 Simulation Setup](https://github.com/ub-cse-4568-f25/turtlebot3-simulaition-setup)
* Gazebo Simulator

### Build Instructions

1. Clone this repository into your ROS2 workspace `src` folder:
```bash
cd ~/ros2_ws/src
git clone <your-repo-url>

```


2. Install dependencies and build:
```bash
cd ~/ros2_ws
colcon build --packages-select laser_processing
source install/setup.bash

```



---

## Usage

### Launching the System

The provided launch file initializes the TurtleBot3 world in Gazebo, loads the filtering parameters, starts the processing node, and opens RViz2 with the correct configuration.

```bash
ros2 launch laser_processing laserscan.launch.py

```

### Configuration (Parameters)

You can modify the cropping behavior by editing `config/params.yaml`.

```yaml
crop_angle_min : 0          # Minimum angle (Radians)
crop_angle_max : 6.2831     # Maximum angle (Radians)
crop_distance_min : 0.11999 # Minimum distance (Meters)
crop_distance_max : 3.5     # Maximum distance (Meters)

```
---

## Technical Details

### LiDAR Filtering Logic

The node processes `sensor_msgs/LaserScan` by:

1. Extracting the `ranges` and `intensities` arrays.
2. Iterating through the scan indices and mapping them to their respective angles.
3. Discarding points outside the `crop_angle` bounds.
4. Clamping or filtering points outside the `crop_distance` bounds to ensure the robot only "sees" what is relevant to the current task.

### Resources & Documentation

* [LaserScan Message Definition](https://docs.ros.org/en/ros2_packages/humble/api/sensor_msgs/msg/LaserScan.html)
* [ROS2 Python Parameter Tutorial](https://docs.ros.org/en/humble/Tutorials/Beginner-Client-Libraries/Using-Parameters-In-A-Class-Python.html)
* [RViz2 User Guide](https://docs.ros.org/en/humble/Tutorials/Intermediate/RViz/RViz-User-Guide/RViz-User-Guide.html)