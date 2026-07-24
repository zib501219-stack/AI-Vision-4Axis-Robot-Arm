# AI Vision 4-Axis Sorting Robot Arm

> 简历项目证据入口：[`resume_evidence/README.md`](resume_evidence/README.md)

面向螺母、轴套、隔套和小型铝合金支架混合分拣的四轴机器人工作站。项目与简历口径一致：额定负载 2 kg、理论最大水平工作半径 490 mm、重复定位精度设计目标 ±0.2 mm。

## Engineering scope

- J1–J3 伺服电机 + 谐波减速器，J4 伺服电机 + 精密行星减速器
- 6061-T6 双侧板箱式连杆、交叉滚子轴承包络、40Cr 输出轴/法兰
- 60 N 两指电动夹爪、可更换夹指、电流与位置双反馈方案
- 顶部固定工业相机、远心镜头、面光源、四类分拣料盒
- ROS 2 / MoveIt 2 用四轴 URDF 与碰撞模型
- 铝型材工作台、电控柜、光栅、围栏、急停与三色灯

## Verified artifacts

- Editable parametric source: `models/detailed_robot_workcell.py`
- STEP assembly: `models/detailed_robot_workcell.step`
- Browser preview: `models/detailed_robot_workcell.glb`
- Four-view visual verification: `validation/`
- Design calculations, parameter ledger, BOM and manufacturing plan: `docs/`
- Robot description generator and generated URDF: `robot_description/`

## Validation boundary

The repository verifies CAD generation, topology, dimensions, URDF structure and project-document consistency. Repeatability, FEA stress, modal frequency and recognition accuracy remain design targets until verified with a physical prototype or the corresponding solver/runtime; no unrun result is presented as measured data.

## Resume evidence

The project demonstrates system layout, joint structure, transmission selection, actuator sizing, parametric assembly, cable management, safety design, visual-coordinate workflow and motion-planning model preparation.

## 二维工程图 / 2D engineering drawings

- `drawings/总装图_Overall_Assembly.*`：A2 总装图，直接由详细 STEP 工作站生成三视图、明细栏与装配技术要求。
- `drawings/大臂侧板_Upper_Arm_Side_Plate.*`：A3 零件图。
- `drawings/底座安装板_Base_Mounting_Plate.*`：A3 零件图。
- `drawings/模块化夹指_Modular_Gripper_Finger.*`：A3 零件图。
- `drawings/二维工程图册_2D_Engineering_Drawings.pdf`：四页合订图册。

标注采用中国大陆简体中文与 GB/T 常用机械制图术语，英文为辅助说明；每张图同时提供 DXF、PDF、PNG 和可重生成 Python 源文件。
