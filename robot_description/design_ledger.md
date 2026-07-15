# URDF design ledger

## Metadata

Robot: `ai_vision_4axis_sorting_robot`. Consumers: RViz, robot_state_publisher and MoveIt 2. Units: metres, kilograms, seconds and radians. Frames are right handed. Dimensions come from the resume CAD baseline; inertias are engineering estimates.

## Links

| Link | Frame | Geometry | Inertial source |
|---|---|---|---|
| base_link | J1 axis at mounting plane | 180 mm diameter base | estimate |
| rotary_column | J1 child frame | 110×120×180 mm | estimate |
| upper_arm_link | J2 axis | 230 mm box approximation | estimate |
| forearm_link | J3 axis | 190 mm box approximation | estimate |
| wrist_link | J4 axis | 30 mm box approximation | estimate |
| gripper_link | J4/gripper mounting face | 70 mm tool-offset approximation | estimate |
| tool0 | fingertip centre | frame only | omitted intentionally |

## Joints and positive motion

J1 uses +Z; positive rotation is counter-clockwise viewed from above. J2 and J3 use +Y; positive motion raises the downstream link under the documented frame convention. J4 uses +X; positive motion rolls the gripper about its approach axis. Joint origins are 0.18 m base-to-shoulder, 0.23 m upper arm and 0.19 m forearm; `tool0` is 0.07 m from J4, so the reach chain is 0.23 + 0.19 + 0.07 = 0.49 m.

## Assumptions

Collision geometry is deliberately simplified. Mass, COM and inertia are provisional. This structurally valid URDF is for planning model preparation; it is not a dynamics-identification result.
