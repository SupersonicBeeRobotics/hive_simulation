# Hive Simulation

> **Not ready.** Hive is a placeholder for a future robot. There is no physical Hive yet, the model is a simple box, and the robot launch runs on mock hardware only. Nothing here is tested on real hardware or ready to use. It exists to keep the repository structure in place.

Gazebo simulation of the Hive robot. Not needed on the robot computer.

## Usage

```bash
ros2 launch hive_simulation sim.launch.py             # gui:=false for headless
ros2 launch hive_controllers teleop_keyboard.launch.py use_sim_time:=true
```

The `hive_robot` dev container clones and builds this repository.

## Files

- **urdf/robot_gz.urdf.xacro**: Adds the Gazebo control plugin to the robot description
- **config/sim_overrides.yaml**: Simulation settings on top of the robot controller configuration
- **launch/sim.launch.py**: Starts Gazebo, spawns the robot and the controllers
