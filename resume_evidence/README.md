# 简历项目证据索引

对应简历项目：**四轴零件分拣机械臂结构设计**

## 简历表述与仓库证据

| 简历内容 | 直接证据 |
|---|---|
| 2 kg负载、约500 mm工作半径、四轴结构 | `docs/parameters.csv`、`docs/assumptions.md`、`models/detailed_robot_workcell.step` |
| 电机和减速器初步选择 | `docs/preliminary_calculations.md`、`docs/BOM.csv` |
| 传动轴、轴承、连接法兰和两指电动夹爪检查 | `docs/shaft_bearing_flange_checks.md`、`docs/preliminary_calculations.md`、`drawings/模块化夹指_Modular_Gripper_Finger.pdf` |
| 主要零件建模与整机装配 | `models/detailed_robot_workcell.py`、`models/detailed_robot_workcell.step`、`models/detailed_robot_workcell.glb` |
| 关键工程图与BOM | `drawings/二维工程图册_2D_Engineering_Drawings.pdf`、`docs/BOM.csv` |
| 运动范围及结构复核 | `validation/`、本目录的最新装配体复核视图、`project-validation-summary.md` |

## 本次几何复核

- STEP SHA256：`3132c9715bb9622c9f0c4101ef2f82e868b45fc56bfd145cbc69a62ebdc0137b`
- 类型：装配体
- 装配节点：328
- 叶节点/实体：277
- 面数量：1215
- 包围盒：`1156 × 758 × 1448 mm`
- 复核工具：CAD几何引用检查与ISO快照

## 使用边界

仓库能够证明总体结构、参数化模型、装配层级、工程图、BOM及方案计算。重复定位精度、结构应力、模态频率和实机节拍没有实体样机或对应求解记录时，不作为实测结果。
