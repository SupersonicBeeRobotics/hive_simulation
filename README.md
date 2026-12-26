# hive_simulation

Hive in Gazebo (Jetty, with ROS 2 Lyrical). Separate repository so the robot computer never
pulls in a simulator. Depends on `hive_description` and `hive_controllers`; nothing depends on it.

- `urdf/robot_gz.urdf.xacro` wraps the selected description and adds the `gz_ros2_control` plugin.
- `config/sim_overrides.yaml` is loaded after the hardware controller settings: `use_sim_time`, slip tuning.

Develop it from the `hive_robot` devcontainer, which imports this repository. By hand:

```bash
ros2 launch hive_simulation sim.launch.py          # gui:=false for headless
ros2 launch hive_controllers teleop_keyboard.launch.py use_sim_time:=true
```
