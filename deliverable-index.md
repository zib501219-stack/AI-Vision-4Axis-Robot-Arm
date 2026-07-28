# 交付物索引

- `README.md`：GitHub项目首页、核心结果和验证边界
- `models/detailed_robot_workcell.py|step|glb`：参数化整机源码、STEP与浏览模型
- `native_sources/solidworks/`：4个基础 SolidWorks 2023 原生零件
- `native_sources/enhanced_key_parts/`：第一批4个增强关键件
- `native_sources/production_parts_v2/`：第二批 J2中空轴、输出法兰、轴承座和换枪法兰，含STEP、DXF、A3 PDF、截图、BOM与生成源码
- `native_sources/production_parts_v3/`：第三批电机转接、筋板、端盖和线缆支架
- `native_sources/engineering_package/`：受控零件号、工程图和爆炸参考装配
- `native_sources/engineering_analysis/`：扭矩、轴、轴承反力、螺栓和夹紧力初步校核
- `native_sources/motion_validation/`：3,111个姿态及工作空间验证
- `native_sources/collision_validation/`：实体交叠、优先级分类和整改工作表
- `native_sources/structural_analysis/`：上臂简化梁有限元
- `robot_description/`：URDF、SRDF和规划配置
- `drawings/`：整机总装图及第一批关键零件图
- `docs/`：参数、假设、BOM、制造和验证资料
- `docs/procurement_interface_freeze.*`：采购询价接口、性能要求和下单前复核项
- `resume_evidence/README.md`及`装配体复核视图_*.png`：简历证据入口
- `AI-Vision-4Axis-Robot-Arm_Engineering_Project_Book.pdf`：工程项目书

## Digital acceptance closure

- `validation/digital_acceptance/README.md`: final digital acceptance summary
- `validation/digital_acceptance/acceptance_matrix.csv`: itemized completion status
- `validation/digital_acceptance/controlled_part_drawing_register.csv`: 12-part STEP/DXF/PDF register
- `validation/digital_acceptance/p1_digital_closure.csv`: named P1 disposition closure
- `validation/digital_acceptance/procurement_technical_release.csv`: technical procurement release
- `validation/digital_acceptance/controller_and_motion_test.json`: repeatable control/motion checks
- `validation/digital_acceptance/physical_validation_plan.md`: only intentionally pending stage
