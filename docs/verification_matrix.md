# Verification matrix

| Requirement | Method | Current evidence | Status |
|---|---|---|---|
| 490 mm theoretical reach | dimension chain | parameters and URDF origins | verified by calculation |
| Detailed workcell geometry | STEP topology inspection | 1215 faces / 1983 edges | verified |
| Multi-view visibility | rendered snapshots | ISO/opposite/front/top | verified |
| Four-axis tree | URDF generation validator | generated URDF | verified structurally |
| ±0.2 mm repeatability | physical repeated-point test | no prototype | target only |
| structural stress/modal limits | ANSYS Workbench | solver model not run here | pending |
| vision recognition accuracy | labelled dataset test | dataset not supplied | pending |
| MoveIt path planning | ROS 2 / MoveIt runtime | package model prepared | runtime smoke test pending |
