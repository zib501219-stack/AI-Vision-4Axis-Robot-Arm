# MoveIt planning ledger

Linked URDF: `ai_vision_4axis.urdf`, validated by the URDF generator. Root is `base_link`; active joints are J1 through J4; fixed joints mount the gripper and TCP.

Main task is plan-to-pose sorting. `manipulator` is the serial chain from `base_link` to `wrist_link`. `gripper` contains only `gripper_link` and frame-only `tool0`, so it does not overlap the parent group. `sorting_gripper` attaches at `wrist_link`; intended TCP is `tool0`.

Named states use radians and lie inside URDF limits. Disabled collision pairs are adjacency-only and derived directly from the URDF tree. No sampled self-collision pairs are claimed. MoveIt Setup Assistant collision sampling and runtime IK/path-planning smoke tests remain pending because a ROS 2 / MoveIt runtime is not installed in this workspace.
