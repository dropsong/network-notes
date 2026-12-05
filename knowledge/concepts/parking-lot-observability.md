# NET-033 Parking-lot 拓扑、串联瓶颈与端到端观测

别名：停车场拓扑、parking-lot、部分重叠路径、上游整形、bottleneck identifiability。

- **拓扑 · UNREVIEWED**：$f_1$ 过 $C_1$，$f_2$ 依次过 $C_1,C_2$，$f_3$ 只过 $C_2$。记 $x_1,x_{21},x_{22},x_3$ 为各节点上的速率变量。$x_{21}$ 与 $x_{22}$ 之间隔着链路和队列，区分中间速率、交付率、短时估计与稳态实际出队。单一源端反馈可能包含多跳塑形。[ZH113 第 1 页](../../extracted/ZH113.md#pdf-第-1-页) · [拓扑原图](../../extracted/assets/ZH113/p001-01.png)
- **简化 BBR 模型 · UNREVIEWED**：第 2 页令反馈时长 $R$ 固定，增益 $g$，写 $\dot x_1=C_1gx_1R/(gx_1R+w_{21})-x_1$，$\dot x_{21}=C_1gx_{22}R/(gx_{22}R+w_1)-x_{21}$，$x_{22}=C_2w_{22}/(w_{22}+w_3)$，$w_{22}=x_{21}(R-\varepsilon)$，$\dot x_3=C_2gx_3R/(gx_3R+w_{22})-x_3$，$\dot w_i=x_iR-w_i$。这是目标份额减当前值的松弛式，带单位的连续时间式需规定松弛时标。例取 $g=1.25$、$C_1=C_2=10$、$R=2$、初值 $(x_1,x_{21},x_3)=(1,6,5)$。第 4 页另写 $R+\varepsilon$，轨迹的增益和估计量需对齐实现。REVIEW-055。[ZH113 第 2、4–5 页](../../extracted/ZH113.md#pdf-第-2-页) · [速率轨迹](../../extracted/assets/ZH113/p005-01.png)
- **AIMD 变体与守恒 · UNREVIEWED**：第 3 页按窗口份额表示每跳服务，依 $w_{22}=x_{21}r_2$ 将第一跳输出接到第二跳，图上 $w_{12}$、$w_2$ 的下标待查。丢包支写 $\dot w=+0.5w$，其字面作用为增长，单次减半对应 $w^+=0.5w^-$。物理解读需要对实际出队验证链路总和不超容量，无积压节点不会长期输出多于提供量。图中同跳约 $5.5$ 的两根估计曲线在 $C=10$ 时不能同时解释为物理出队。REVIEW-055。[ZH113 第 3–5 页](../../extracted/ZH113.md#pdf-第-3-页)
- **观测边界 · UNREVIEWED**：ZH113、ZH067 以这类问题说明单一交付采样难以拆解所有瓶颈。区分仅凭固定观测不可辨识、经主动扰动可估计、经逐跳信息可归因。交付率可以受下游更窄链路约束。Jaffe 的分散不可达结果依赖指定目标、观测和更新条件。ZH113 第 6 页提及《Why We Don't Know How to Simulate the Internet》，保留作复现和模型复杂性的参考线索。[ZH113 第 1、5–6 页](../../extracted/ZH113.md#pdf-第-5-页) · [ZH067 第 2 页](../../extracted/ZH067.md#pdf-第-2-页) · [PAPER001 第 3–5 页](../../extracted/PAPER001.md#pdf-第-3-页)

## 前置与关联

[分散可达性](power-decentralization.md)、[BBR 模型](bbr-model-and-probing.md)、[共存份额](bbr-coexistence.md)、MATH-013、MATH-016。
