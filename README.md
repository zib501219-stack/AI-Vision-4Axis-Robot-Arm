# 机器视觉四轴分拣机器人

面向螺母、轴套、隔套和小型铝合金支架混合分拣的本科机械设计作品。设计指标为额定负载 2 kg、理论最大水平工作半径 490 mm；重复定位精度 ±0.2 mm 是设计目标，不作为实测结果。

![工作站总体模型](validation/workcell_iso_20260715T160609Z.png)

## 项目内容

- J1-J3 伺服电机与谐波减速器，J4 伺服电机与行星减速器
- 6061-T6 双侧板箱式连杆、30 mm J2轴和轴承/法兰接口
- 60 N 两指电动夹爪及可更换夹指
- 工业相机、远心镜头、面光源和四类分拣料盘
- 四轴 URDF、SRDF、关节范围和离线工作空间验证
- 参数化整机、关键零件、工程图、BOM及设计计算

## 核心结果

| 项目 | 结果 |
|---|---:|
| 理论最大水平工作半径 | 490 mm |
| J2设计扭矩 | 47.7 N·m |
| 工作空间采样 | 3,111个姿态 |
| 上臂简化梁最大应力 | 2.43 MPa |
| 上臂简化梁最大挠度 | 0.018 mm |

![工作空间与姿态验证](native_sources/motion_validation/workspace_map.png)

## 可编辑交付物

- [详细参数化模型](models/detailed_robot_workcell.py)及[整机STEP](models/detailed_robot_workcell.step)
- `native_sources/solidworks/`：4个真实 SolidWorks 2023 `.SLDPRT`
- `native_sources/enhanced_key_parts/`：增强关键件 STEP、截图和参数化源码
- `native_sources/production_parts_v2/`：J2中空轴、输出法兰、轴承座、换枪法兰及第二批工程图
- `native_sources/production_parts_v3/`：电机转接板、小臂横向筋板、J3端盖和线缆盖支架
- `drawings/`：总装图及关键零件 DXF、PDF、PNG
- `native_sources/engineering_package/`：受控零件号、BOM、A3图纸和爆炸参考装配
- `robot_description/`：URDF、SRDF及规划配置
- [工程项目书](AI-Vision-4Axis-Robot-Arm_Engineering_Project_Book.pdf)

![工程图示例](drawings/大臂侧板_Upper_Arm_Side_Plate.png)

## 验证边界

仓库能够证明总体方案、参数化建模、关键零件设计、工程图、运动范围和方案阶段计算。当前系统级 STEP 仍含需要分类处理的实体交叠；结构结果是整体梁有限元初筛，不等同于三维实体 FEA。原生受约束装配、重复定位精度、视觉准确率和实机节拍需在相应软件与样机条件下继续验证。

简历证据入口见 [`resume_evidence/README.md`](resume_evidence/README.md)，原生格式状态见 [`native_sources/native_format_status/`](native_sources/native_format_status/)。

采购询价接口和下单前复核项见 [`docs/procurement_interface_freeze.csv`](docs/procurement_interface_freeze.csv)。
