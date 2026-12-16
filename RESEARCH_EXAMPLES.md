# 电力系统教学示例

本仓库整理早期教学与研究示例，包含三机九节点PLECS模型和构网型参数代数计算示例。仓库刚开始整理，尚无广泛使用或长期维护记录。

## 三机九节点模型

`plecs/IEEE9_OpenIPSL_EMT.plecs`为基于OpenIPSL IEEE 9-Bus算例的PLECS基波EMT接口近似，基于四阶同步机模型，不是完整EMT故障等价模型，也不含构网型变流器。参数与初值参考[OpenIPSL冻结版本](https://github.com/OpenIPSL/OpenIPSL/tree/f3cfe27788399f92e2c0087e68fc1db14a240993)，相应第三方许可证见`third_party/OpenIPSL-LICENSE`。

历史记录称默认工况曾在PLECS 5.0.3做过短时检查；本次发布未重新打开或仿真。故障、限幅恢复和长期稳定性等超出该检查范围。

## 教学参数计算

`parameters/design_baseline.py`及`parameters/baseline_design.json`是教学用代数计算示例，需要Python和NumPy。方法参考UNIFI Reference Design Tutorial (2025)，§2.2和§3，DOI: 10.2172/2583465。示例尚未建模、仿真或确认实验室参数，简化模型结果不能证明完整系统稳定。本次发布未重新运行计算。

本仓库自身内容尚未指定开源许可证；第三方内容以其相应许可证为准。
