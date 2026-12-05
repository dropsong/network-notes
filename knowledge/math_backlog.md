# 待补充的数学

发现实际依赖后，从 `MATH-001` 起分配稳定编号，说明对应概念和用途，并根据阻塞程度排序。

| ID | 数学知识 | 用途 | 概念或章节位置 | 优先级 | 状态 |
| --- | --- | --- | --- | --- | --- |
| MATH-001 | 离散事件时序、服务与交付速率 | 明确发包相位、有限缓冲、串行和并行服务、完成时间与长期速率 | [NET-002](concepts/multipath-scheduling.md)、[NET-003](concepts/multipath-reassembly.md) | 高 | 待补 |
| MATH-002 | 离散随机变量、联合分布与 Shannon 熵 | 识别状态空间、独立性、均匀分布取等和联合熵可加条件 | [NET-003](concepts/multipath-reassembly.md) | 中 | 待补 |
| MATH-003 | 相关性、条件分布与尾部事件 | 从时延差与估计误差推到乱序概率和等待尾部，说明共享瓶颈的依赖 | [NET-003](concepts/multipath-reassembly.md) | 高 | 待补 |
| MATH-004 | 自相关、线性最小均方预测与高斯右尾 | 说明预测提前量如何影响误差，区分单样本回归、时间相关和实际估计器 | [NET-006](concepts/multipath-delay-errors.md) | 高 | 待补 |
| MATH-005 | 排队输入与工作量、极值、尾界和累积量 | 连接时延差与队列单位，检查轻尾近似、重尾尾积分与有效带宽展开 | [NET-006](concepts/multipath-delay-errors.md) | 高 | 待补 |
| MATH-006 | 一阶自治微分方程、平衡点与动态稳定性 | 用于增长—抑制模型的相线和多变量线性化，明确振荡所需结构 | [NET-007](concepts/routing-congestion-feedback.md) | 高 | 待补 |
| MATH-007 | 网络路由均衡与系统最优 | 形式化自私路由的选择、链路代价和新增边的可比较基线 | [NET-007](concepts/routing-congestion-feedback.md) | 中 | 待补 |
| MATH-008 | 算法复杂度、并行加速与数据结构 | 对齐问题规模和单次/全程计费，分析按索引放置、归并及同步 | [NET-008](concepts/block-multipath-transport.md) | 中 | 待补 |
| MATH-009 | 基本排队、泊松计数与指数分布、驻留时间和稳定条件 | 计算和解释 M/M/1 驻留、服务率/带宽换算、到达窗口及有限缓冲 | [NET-009](concepts/transport-metrics.md)、[NET-010](concepts/buffering-layers.md)、[NET-011](concepts/queue-utilization-jitter.md)、[NET-014](concepts/pacing-burst.md)、[NET-015](concepts/flow-control-scopes.md) | 高 | 待补 |
| MATH-010 | 有约束的一维极值、边际量与效用 | 核查端点及零导数，区分最优比率、边际条件和多流公平的全局判据 | [NET-012](concepts/buffer-utility-models.md) | 中 | 待补 |
| MATH-011 | 信号平滑、阈值检测与特征可识别性 | 量化低通相位和检测滞后，理解多信号组合的误报、漏报与共现 | [NET-013](concepts/transport-quality-indices.md) | 中 | 待补 |
| MATH-012 | Little 关系、P–K 均值式、M/G/1 与串联队列 | 选择同一系统边界与负载参数，核查服务二阶矩、输出过程与网络拓扑限制 | [NET-017](concepts/power-queue-models.md) | 高 | 待补 |
| MATH-013 | 对偶价格、优化可分解性和分散系统的信息结构 | 比较可观测输入与全局目标，理解反例中的更新历史、连续性与 NUM 价格 | [NET-018](concepts/power-decentralization.md)、[NET-019](concepts/congestion-utility.md) | 高 | 待补 |
| MATH-014 | 离散反馈、相平面、方差与周期采样 | 检查 AIMD/MIMD 的公平收缩、振荡与反馈粒度 | [NET-020](concepts/aimd-fairness.md)、[NET-021](concepts/aimd-window-process.md)、[NET-022](concepts/cubic-window-growth.md) | 高 | 待补 |
| MATH-015 | 马尔可夫转移、平稳分布和跳变过程尾界 | 区分不变分布、存在的矩与不同损失计费 | [NET-021](concepts/aimd-window-process.md) | 高 | 待补 |
| MATH-016 | 局部线性化、误差特征根、闭环时延与 PID | 区分局部和全局，逐项核对延迟、采样、增益和饱和 | [NET-023](concepts/inflight-efficiency-control.md)、[NET-024](concepts/feedback-stability.md)、[NET-025](concepts/congestion-model-numerics.md) | 高 | 待补 |
| MATH-017 | 显式 Euler、稳定区与误差复现 | 确定同步更新和步长收敛，区分流体模型与代码 | [NET-025](concepts/congestion-model-numerics.md) | 中 | 待补 |
| MATH-018 | 大数定律、中心极限定理、稀疏点过程与队列稳态 | 区分固定总强度和增加负载，检查跨窗口依赖、尾界及稳态存在条件 | [NET-029](concepts/traffic-aggregation-limits.md) | 高 | 待补 |
| MATH-019 | 长程依赖、自相似、Hurst 估计与重尾矩 | 检查块平均、尺度回归、有限矩与尾分布的边界 | [NET-030](concepts/long-range-traffic.md) | 高 | 待补 |
| MATH-020 | 守恒偏微分方程、特征线与跃迁 | 从积分守恒到负波速，区分光滑解和间断边界 | [NET-032](concepts/congestion-waves.md) | 中 | 待补 |
| MATH-021 | 绝对偏差估计、计时离散化与重尾覆盖 | 分开 EWMA、分位数、指数回退、计时器粒度与采样歧义 | [NET-034](concepts/tcp-rtt-timers.md)、[NET-035](concepts/tcp-loss-detection.md) | 高 | 待补 |
| MATH-022 | 擦除码、冗余、交织和修复尾延迟 | 比较块成功率、反馈时延、突发擦除及有损重建 | [NET-039](concepts/loss-repair-and-coding.md) | 高 | 待补 |
| MATH-023 | 条件方差、剩余寿命与参数灵敏度 | 检查随机总流量、固定路径概率、截尾样本及超时代理参数的单调条件 | [NET-031](concepts/traffic-desynchronization.md)、[NET-043](concepts/dcn-traffic-isolation.md)、[NET-044](concepts/weak-network-redundancy.md) | 高 | 待补 |
| MATH-024 | 图上的流、割、路径与多商品流 | 区分端口速率、最大流、均衡切割、同时需求和拓扑成本 | [NET-045](concepts/network-cuts-and-capacity.md)、[NET-048](concepts/reconfigurable-network-capacity.md) | 高 | 待补 |
| MATH-025 | 随机正则图谱、扩张、占位模型与有向依赖 | 补 Friedman 和 Cheeger 条件，核查路径独立与信道循环 | [NET-046](concepts/flat-random-topology.md)、[NET-047](concepts/torus-routing.md) | 高 | 待补 |
| MATH-026 | 周期服务、时钟误差、到达包络与最坏时延 | 比较平均容量和按包确定性保证 | [NET-049](concepts/time-sensitive-scheduling.md) | 中 | 待补 |
| MATH-027 | 条件估计、Cramér–Rao 和 Jensen 曲率条件 | 分离信号延迟、观测噪声、控制目标与可证下界 | [NET-050](concepts/observation-and-feedback-limits.md) | 高 | 待补 |
| MATH-028 | 流水线、并行工作量、关键路径与服务预算 | 从系统调用、缓存、队列和 NIC 量测分清速率和时延 | [NET-053](concepts/host-network-processing.md)、[NET-054](concepts/tun-stream-forwarding.md) | 中 | 待补 |

教材草稿中的 `\begin{mathgap}{编号}` 与此表对应。

<a id="math-plan"></a>

## Phase 3 正文与附录安排

上表的“待补”记录项目的材料状态，28 项的个人掌握程度均待本人确认。正文保留每项网络推导的位置，首次出现给最小定义和算例。附录 A 汇集排队与流量统计，B 汇集反馈与优化，C 汇集图、调度与实现预算。专用推导留在对应的网络模型旁。正式编写时对照[符号表](notation.md)和 [LaTeX 宏](../book/notation.tex)标明单位、单向或往返时标、服务与等待边界。

“使用章”按概念笔记、索引和原直接前置的并集反查，覆盖直观解释、严格推导和扩展阅读。右栏标出在哪一步才需要更强的数学条件。

| 数学条目 | 计划讲解或补充位置 | 使用章 | 入门要求与推导用途 |
| --- | --- | --- | --- |
| MATH-001 离散事件时序、服务与交付速率 | 正文 CH-01 时间线 | [CH-01](outline.md#ch-01)、[CH-03](outline.md#ch-03)、[CH-04](outline.md#ch-04)、[CH-07](outline.md#ch-07)、[CH-10](outline.md#ch-10)、[CH-11](outline.md#ch-11)、[CH-12](outline.md#ch-12)、[CH-13](outline.md#ch-13)、[CH-14](outline.md#ch-14) | 先标到达、开始服务和释放三个时刻。以同一窗口计数即可比较串行与并行。后章沿用这张图重放确认实例。 |
| MATH-002 离散随机变量、联合分布与 Shannon 熵 | CH-03 扩展阅读，附录 A | [CH-03](outline.md#ch-03) | 解释接收空洞只需顺序。引用熵上界时再指定联合状态、独立性和均匀取等。能耗类比另待证据。 |
| MATH-003 相关性、条件分布与尾部事件 | 附录 A，CH-02 首次集中使用 | [CH-01](outline.md#ch-01)、[CH-02](outline.md#ch-02)、[CH-03](outline.md#ch-03)、[CH-07](outline.md#ch-07)、[CH-09](outline.md#ch-09)、[CH-10](outline.md#ch-10)、[CH-11](outline.md#ch-11) | 入门用两个不同延迟的样本。要从路径抖动推交付尾部，需条件分布、协方差和所求事件。 |
| MATH-004 自相关、线性最小均方预测与高斯右尾 | 正文 CH-11 预测算例 | [CH-11](outline.md#ch-11) | 先比较固定偏移。预测提前量进入随机误差后，再定义自相关、预测器和条件高斯尾。 |
| MATH-005 排队输入与工作量、极值、尾界和累积量 | 附录 A，CH-11 重排 | [CH-02](outline.md#ch-02)、[CH-11](outline.md#ch-11) | 先区别时间差与字节占用。由多轮极值推出尾界或有效带宽时，逐项检查矩及累积量。 |
| MATH-006 一阶自治微分方程、平衡点与动态稳定性 | 附录 B，CH-05 与 CH-08 | [CH-01](outline.md#ch-01)、[CH-05](outline.md#ch-05)、[CH-08](outline.md#ch-08)、[CH-12](outline.md#ch-12) | 根据流入和流出方向读反馈。相线判定振荡、延迟下求根和多状态线性化各列条件。 |
| MATH-007 网络路由均衡与系统最优 | 正文 CH-05 路由例 | [CH-05](outline.md#ch-05) | 看懂新增边只需读路径。比较自私路由的均衡成本需固定需求、逐边代价和选择规则。 |
| MATH-008 算法复杂度、并行加速与数据结构 | 附录 C，CH-11 分块 | [CH-03](outline.md#ch-03)、[CH-11](outline.md#ch-11)、[CH-12](outline.md#ch-12) | 先画直接放置及发布动作。比较复杂度时标明单包、整批、串行工作量与并行关键路径。 |
| MATH-009 基本排队、泊松计数与指数分布、驻留时间和稳定条件 | 正文 CH-02 队列模型，附录 A 复用 | [CH-01](outline.md#ch-01)、[CH-02](outline.md#ch-02)、[CH-06](outline.md#ch-06)、[CH-08](outline.md#ch-08) | 从服务率与平均负载入手。计算等待或阻塞，须再给出到达过程、服务分布、容量和稳态条件。 |
| MATH-010 有约束的一维极值、边际量与效用 | 正文 CH-06 极值，附录 B | [CH-06](outline.md#ch-06)、[CH-07](outline.md#ch-07)、[CH-08](outline.md#ch-08) | 读收益、成本曲线可用割线。判最优时写内点导数、检查定义域端点及多个接点。份额依赖另行求偏导。 |
| MATH-011 信号平滑、阈值检测与特征可识别性 | 正文 CH-04 估计器，附录 A | [CH-04](outline.md#ch-04)、[CH-08](outline.md#ch-08)、[CH-09](outline.md#ch-09)、[CH-11](outline.md#ch-11) | 先区分原始样本与平滑量。讨论多指标阈值时补滤波滞后、可辨识性及误判条件。 |
| MATH-012 Little 关系、P–K 均值式、M/G/1 与串联队列 | 正文 CH-02 引入，CH-06 推导 | [CH-02](outline.md#ch-02)、[CH-06](outline.md#ch-06) | 先选同一系统边界理解平均驻留量，计算 M/G/1 的 Power 峰值时再代入含服务二阶矩的 P–K 式。 |
| MATH-013 对偶价格、优化可分解性和分散系统的信息结构 | 附录 B，正文 CH-06 与 CH-08 | [CH-06](outline.md#ch-06)、[CH-08](outline.md#ch-08)、[CH-09](outline.md#ch-09)、[CH-14](outline.md#ch-14) | 先列各端可见的信息。严格部分分两支，Jaffe 证明跟踪连续更新历史，NUM 在路径约束下分解对偶价格。 |
| MATH-014 离散反馈、相平面、方差与周期采样 | 正文 CH-07 相图，附录 B | [CH-07](outline.md#ch-07)、[CH-08](outline.md#ch-08)、[CH-09](outline.md#ch-09) | 先追一次同步增减，推方差收缩或不同采样下的窗口变化再定义事件、周期与保留比例。 |
| MATH-015 马尔可夫转移、平稳分布和跳变过程尾界 | 正文 CH-07 窗口过程，附录 A | [CH-07](outline.md#ch-07) | 从单条锯齿轨迹读窗口。证明平稳尾时需列完整转移、乘减入流与平稳分布存在条件。 |
| MATH-016 局部线性化、误差特征根、闭环时延与 PID | 正文 CH-08 局部反馈，附录 B | [CH-08](outline.md#ch-08)、[CH-09](outline.md#ch-09) | 先画带时延的闭环。局部误差式需选平衡点和斜率，再按延迟阶数检验离散根。 |
| MATH-017 显式 Euler、稳定区与误差复现 | 正文 CH-08 数值例 | [CH-08](outline.md#ch-08) | 先按给定步长重放一次三流更新，再比较不同步长、同步顺序和初值对轨迹的影响。 |
| MATH-018 大数定律、中心极限定理、稀疏点过程与队列稳态 | 正文 CH-02 两种缩放，附录 A | [CH-02](outline.md#ch-02)、[CH-05](outline.md#ch-05)、[CH-13](outline.md#ch-13) | 先决定总强度还是单源强度固定。严格推导区分窗口计数、过程极限、稳态与跨窗独立。 |
| MATH-019 长程依赖、自相似、Hurst 估计与重尾矩 | 附录 A，CH-02 与 CH-13 | [CH-02](outline.md#ch-02)、[CH-13](outline.md#ch-13) | 先区分对象大小和持续时间。严格比较时要求指定矩、分块尺度、Hurst 估计量与样本范围。 |
| MATH-020 守恒偏微分方程、特征线与跃迁 | CH-12 拓展例题 | [CH-12](outline.md#ch-12) | 先画车辆与积压边界的传播方向。严格例题单设守恒通量、光滑特征速度与间断跃迁条件。 |
| MATH-021 绝对偏差估计、计时离散化与重尾覆盖 | 正文 CH-04 计时器，附录 A | [CH-04](outline.md#ch-04)、[CH-11](outline.md#ch-11) | 先标哪些样本可归因。再分析绝对偏差、计时离散与回退。误超时概率要给条件尾分布。 |
| MATH-022 擦除码、冗余、交织和修复尾延迟 | 正文 CH-03 修复语义，附录 A | [CH-03](outline.md#ch-03)、[CH-11](outline.md#ch-11)、[CH-12](outline.md#ch-12) | 先说明丢失、迟到与允许近似的区别。比较块成功率和修复尾延迟时需擦除的联合模型。 |
| MATH-023 条件方差、剩余寿命与参数灵敏度 | 附录 A，CH-11 与 CH-13 | [CH-11](outline.md#ch-11)、[CH-13](outline.md#ch-13) | 按路径选择或流龄分组后再取方差、剩余量。误报例保留参数域并检查导数符号。 |
| MATH-024 图上的流、割、路径与多商品流 | 正文 CH-05 守恒与割，附录 C | [CH-05](outline.md#ch-05)、[CH-13](outline.md#ch-13) | 先画接入和瓶颈边，再由残量可达集证明上界取等。跨站或多商品比较另给同时需求和端口预算。 |
| MATH-025 随机正则图谱、扩张、占位模型与有向依赖 | 附录 C，CH-05 与 CH-13 | [CH-05](outline.md#ch-05)、[CH-13](outline.md#ch-13) | 随机图一侧检查谱界、占位与边不相交的条件。Torus 一侧按信道依赖检验循环等待。两种图上的结论分别调用。 |
| MATH-026 周期服务、时钟误差、到达包络与最坏时延 | 正文 CH-13 门控算例 | [CH-13](outline.md#ch-13) | 先读周期和开放窗，再加时钟偏差、业务到达包络与逐跳服务，判断可给出的最坏时延界。 |
| MATH-027 条件估计、Cramér–Rao 和 Jensen 曲率条件 | 正文 CH-09 反例，附录 A | [CH-09](outline.md#ch-09) | 先画观测、状态与动作。推估计下界需给似然和参数，取期望比较性能需给条件偏差与目标曲率。 |
| MATH-028 流水线、并行工作量、关键路径与服务预算 | 附录 C，CH-14 主机数据路径 | [CH-14](outline.md#ch-14) | 先逐段列包率、批大小和缓冲。比较卸载、拷贝与并行收益时计关键路径、服务预算与所有权交接。 |
