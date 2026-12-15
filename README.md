# ROS 2 Autonomous Mobile Robot (AMR) Simulation (`my_bot`)

Autonomous navigation and SLAM simulation for a custom differential-drive mobile robot built with **ROS 2 Jazzy**, **Gazebo Harmonic**, and **Nav2**.

## Features
- **Single-Command Launch:** Starts Gazebo Harmonic, ROS-Gazebo topic bridges, `robot_state_publisher`, Nav2 stack, and pre-configured RViz2 from a single launch file.
- **Autonomous Navigation (Nav2):** Pre-mapped indoor warehouse/office environment (`ionic_map`) supporting single-goal navigation (`Nav2 Goal`), multi-stop patrols (`Waypoint Following`), and continuous path traversal (`Nav Through Poses`).
- **2D LiDAR SLAM:** Includes launch configurations for mapping new environments using `slam_toolbox`.

## Workspace Structure
```text
src/my_bot/
├── config/          # Nav2 parameters, ROS-Gazebo bridge, and SLAM configs
├── description/     # Robot URDF/Xacro models (chassis, differential drive, LiDAR)
├── launch/          # Simulation, SLAM, and integrated Nav2 launch files
├── maps/            # Saved occupancy grid maps (.yaml & .pgm)
└── worlds/          # Gazebo Harmonic SDF environments (ionic_interior, obstacles)
```

## Prerequisites
- **OS:** Ubuntu 24.04 (Native or WSL2)
- **ROS Distribution:** ROS 2 Jazzy
- **Simulator:** Gazebo Harmonic (`ros_gz_sim`, `ros_gz_bridge`)
- **Navigation & SLAM:** `navigation2`, `nav2_bringup`, `slam_toolbox`, `xacro`

## Installation & Build
1. Clone this repository into a ROS 2 workspace:
   ```bash
   mkdir -p ~/amr_ws && cd ~/amr_ws
   git clone [https://github.com/SuntonUthayasri/ros2-amr-nav2.git](https://github.com/SuntonUthayasri/ros2-amr-nav2.git) .
   ```
2. Build the `my_bot` package:
   ```bash
   colcon build --symlink-install --packages-select my_bot
   source install/setup.bash
   ```

## Usage

### 1. Launch Autonomous Navigation
Start Gazebo, Nav2, and RViz2 together:
```bash
ros2 launch my_bot launch_nav_sim.launch.py
```

**In RViz2:**
1. Click **`2D Pose Estimate`** on the top toolbar, then click and drag on the map to match `my_bot`'s starting position and orientation.
2. Click **`Startup`** in the bottom-left **Navigation 2** panel (if `Navigation` is not already `active`).
3. Click **`Nav2 Goal`** and drag on any clear floor area to send the robot autonomously—or switch to **`Waypoint / Nav Through Poses Mode`** to queue multi-stop routes.

### 2. Launch SLAM Mapping
To map an environment from scratch:
```bash
ros2 launch my_bot launch_slam_sim.launch.py
```
