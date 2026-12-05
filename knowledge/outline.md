# 教材知识结构

本书供个人研究计算机网络使用。先沿一批数据从发送、排队到应用交付的过程建立度量，再问给定拓扑允许怎样的分配、端点凭哪些信号调节、多个参与者如何保持交付承诺。拥塞控制占连续四章。多路径和数据中心部分各自保留调度、可靠性、资源预算及实现问题。

按协议分章会多次引入同一个排队时延和接收缺口。完全按数学分支分章又会把定理与产生问题的网络分开。因此章按问题排序，严格推导安排在第一次需要其结论的位置。CH 编号为稳定引用键，以下顺序与节名均为暂定。各项主张沿用概念笔记中的逐条状态。

## 暂定目录

**第一篇　从交付现象到路径约束**

- [第 1 章　度量一条传输路径](#ch-01)
- [第 2 章　从单个队列到相关流量](#ch-02)
- [第 3 章　到达、按序交付与消息完成](#ch-03)
- [第 4 章　TCP 如何从确认中判断丢失](#ch-04)
- [第 5 章　给定拓扑能承载哪些流量](#ch-05)

**第二篇　拥塞控制的目标、反馈与观测**

- [第 6 章　怎样定义拥塞控制的工作点](#ch-06)
- [第 7 章　窗口如何演化、共享并恢复](#ch-07)
- [第 8 章　从静态分配到闭环控制](#ch-08)
- [第 9 章　如何探测瓶颈，又能从观测中断定什么](#ch-09)

**第三篇　多路径上的调度与交付**

- [第 10 章　多路径连接怎样使用多条链路](#ch-10)
- [第 11 章　改变调度粒度或加入冗余的代价](#ch-11)

**第四篇　数据中心与主机实现**

- [第 12 章　RDMA 的恢复、片上状态与背压](#ch-12)
- [第 13 章　数据中心的隔离、期限与路由进展](#ch-13)
- [第 14 章　主机数据路径与协议增量部署](#ch-14)

附录拟设 A「排队与流量统计」、B「反馈与优化」、C「图、调度与实现预算」。附录仅承接多处使用的工具，具体用途与正文入口见[数学安排](math_backlog.md#math-plan)。

## 章节设计与结构表

五列沿用原结构表。每行指定一个概念的唯一主位置。来源栏合并每份资料在该概念笔记中的引文页段、页锚点和裁图页，链接定位到所列的第一页。逐条主张的页段、节号、公式号和审核状态见概念笔记。依赖栏列必要的 NET 输入及本节涉及的 MATH 项，推荐阅读和比较另见[关系图](dependencies.md#typed-graph)。末栏给出结构用途及审核入口，编号对应[问题记录](../review/issues.md)。

<a id="ch-01"></a>

### CH-01　度量一条传输路径

同样一批字节，链路空闲、应用等待和接收窗口耗尽会留下什么不同的记录？

1. 交付率、完成时间与 BDP
2. 从套接字到瓶颈的缓冲位置
3. 整形与突发
4. 接收流控、逐跳信用及媒体源。

画一条从应用产生到接收消费的时间线。用包长换算包率，以积压量除以相应服务率估算时间，分别圈出 pacing 与流控的作用点。

从这里取得计数边界和时标，第 2 章才可讨论等待的分布，第 3 章才可指定“交付给谁”。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| 带宽、时延、抖动与应用需求 | [NET-009](concepts/transport-metrics.md) | [ZH002 页 1–4](../extracted/ZH002.md#pdf-第-1-页) · [ZH019 页 1–3](../extracted/ZH019.md#pdf-第-1-页) · [ZH023 页 1–3](../extracted/ZH023.md#pdf-第-1-页) · [ZH036 页 1](../extracted/ZH036.md#pdf-第-1-页) · [ZH118 页 1–4](../extracted/ZH118.md#pdf-第-1-页) · [ZH119 页 1](../extracted/ZH119.md#pdf-第-1-页) · [ZH124 页 3–6](../extracted/ZH124.md#pdf-第-3-页) · [ZH129 页 3–4](../extracted/ZH129.md#pdf-第-3-页) | MATH-001、MATH-003、MATH-009 | CH-01 · 主体<br>REVIEW-020、REVIEW-022、REVIEW-079 |
| 缓冲位置、排队信号与端侧小队列 | [NET-010](concepts/buffering-layers.md) | [ZH022 页 1](../extracted/ZH022.md#pdf-第-1-页) · [ZH064 页 2](../extracted/ZH064.md#pdf-第-2-页) · [ZH097 页 1–4](../extracted/ZH097.md#pdf-第-1-页) · [ZH118 页 1–2](../extracted/ZH118.md#pdf-第-1-页) · [ZH124 页 2–6](../extracted/ZH124.md#pdf-第-2-页) | NET-009<br>MATH-009 | CH-01 · 主体<br>REVIEW-015、REVIEW-020 |
| Pacing、突发与竞争介质 | [NET-014](concepts/pacing-burst.md) | [ZH036 页 1](../extracted/ZH036.md#pdf-第-1-页) · [ZH097 页 2–3](../extracted/ZH097.md#pdf-第-2-页) · [ZH126 页 1–3](../extracted/ZH126.md#pdf-第-1-页) | NET-010<br>MATH-001、MATH-003、MATH-009 | CH-01 · 主体<br>REVIEW-025 |
| 端到端流控、逐跳反压与媒体发送 | [NET-015](concepts/flow-control-scopes.md) | [ZH055 页 1–2](../extracted/ZH055.md#pdf-第-1-页) · [ZH118 页 1–4](../extracted/ZH118.md#pdf-第-1-页) · [ZH119 页 1–3](../extracted/ZH119.md#pdf-第-1-页) · [ZH124 页 3–4](../extracted/ZH124.md#pdf-第-3-页) · [ZH129 页 1–3](../extracted/ZH129.md#pdf-第-1-页) | NET-010<br>MATH-001、MATH-006、MATH-009 | CH-01 · 主体<br>REVIEW-022、REVIEW-026、REVIEW-071 |

<a id="ch-02"></a>

### CH-02　从单个队列到相关流量

平均负载相同的两条路径为何有不同的等待尾部？

1. M/M/1、P–K 均值与 Kingman 近似
2. 固定总强度和固定单源强度的叠加
3. 重尾边际、长程依赖和缓冲尺度。

给定到达与服务假设，列出等待量和驻留量。分别推导稀疏计数极限与独立窗口和的方差，再用块平均方差说明更换时间尺度会改变哪些观测。

第 6 章复用这些模型求工作点，第 13 章回到可辨认的长短流分类。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| M/M/1 时延、利用率与去抖缓冲的边界 | [NET-011](concepts/queue-utilization-jitter.md) | [ZH009 页 1–3](../extracted/ZH009.md#pdf-第-1-页) · [ZH023 页 1–3](../extracted/ZH023.md#pdf-第-1-页) · [ZH031 页 2–4](../extracted/ZH031.md#pdf-第-2-页) · [ZH032 页 1–2](../extracted/ZH032.md#pdf-第-1-页) · [ZH034 页 2](../extracted/ZH034.md#pdf-第-2-页) | NET-009<br>MATH-005、MATH-009、MATH-012 | CH-02 · 主体<br>REVIEW-002、REVIEW-021、REVIEW-049、REVIEW-052 |
| 流量聚合极限与统计复用缓冲 | [NET-029](concepts/traffic-aggregation-limits.md) | [ZH009 页 2–3](../extracted/ZH009.md#pdf-第-2-页) · [ZH034 页 1–4](../extracted/ZH034.md#pdf-第-1-页) · [ZH053 页 1–3](../extracted/ZH053.md#pdf-第-1-页) · [ZH063 页 1](../extracted/ZH063.md#pdf-第-1-页) · [ZH064 页 2](../extracted/ZH064.md#pdf-第-2-页) · [ZH065 页 2](../extracted/ZH065.md#pdf-第-2-页) | NET-010<br>MATH-003、MATH-009、MATH-018 | CH-02 · 主体<br>REVIEW-049、REVIEW-050 |
| 重尾、长程依赖与流量尺度 | [NET-030](concepts/long-range-traffic.md) | [ZH007 页 4](../extracted/ZH007.md#pdf-第-4-页) · [ZH012 页 1–2](../extracted/ZH012.md#pdf-第-1-页) · [ZH015 页 1–2](../extracted/ZH015.md#pdf-第-1-页) · [ZH027 页 1–3](../extracted/ZH027.md#pdf-第-1-页) · [ZH031 页 1](../extracted/ZH031.md#pdf-第-1-页) · [ZH034 页 1、4–5](../extracted/ZH034.md#pdf-第-1-页) · [ZH039 页 1–3](../extracted/ZH039.md#pdf-第-1-页) | MATH-003、MATH-018、MATH-019 | CH-02 · 主体<br>REVIEW-051、REVIEW-081 |

<a id="ch-03"></a>

### CH-03　到达、按序交付与消息完成

后一段数据已经到达时，谁可以使用它？

1. 连接级序号、缺口与释放
2. 封装和复用的状态
3. 字节、消息、请求与期限
4. 擦除、编码及近似重建。

画出两个子流共用连接序号的释放时刻，比较一份副本先到、必要分块全部就绪和应用允许迟到三种完成条件。

第 4 章以空洞为发送端推断的起点。第 10–12 章沿用此处的交付边界。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| 连接级重排、队头阻塞与交付 | [NET-003](concepts/multipath-reassembly.md) | [ZH061 页 3–6](../extracted/ZH061.md#pdf-第-3-页) · [ZH076 页 1](../extracted/ZH076.md#pdf-第-1-页) · [ZH106 页 1–3](../extracted/ZH106.md#pdf-第-1-页) | MATH-001、MATH-002、MATH-003 | CH-03 · 机制与时序。熵及物理能耗作为扩展阅读<br>REVIEW-011、REVIEW-013 |
| 传输语义、首部复用与隧道状态 | [NET-038](concepts/transport-layering-demux.md) | [ZH054 页 1–4](../extracted/ZH054.md#pdf-第-1-页) · [ZH056 页 1–4](../extracted/ZH056.md#pdf-第-1-页) · [ZH081 页 1–4](../extracted/ZH081.md#pdf-第-1-页) · [ZH083 页 1–2、6–8](../extracted/ZH083.md#pdf-第-1-页) · [ZH086 页 1–2](../extracted/ZH086.md#pdf-第-1-页) | MATH-001 | CH-03 · 主体<br>REVIEW-062 |
| 消息、字节流与请求完成语义 | [NET-055](concepts/message-oriented-transport.md) | [ZH035 页 1–3](../extracted/ZH035.md#pdf-第-1-页) · [ZH057 页 1–3](../extracted/ZH057.md#pdf-第-1-页) · [ZH082 页 1–3](../extracted/ZH082.md#pdf-第-1-页) · [ZH083 页 6–7](../extracted/ZH083.md#pdf-第-6-页) · [ZH085 页 1–4](../extracted/ZH085.md#pdf-第-1-页) · [ZH088 页 1–2](../extracted/ZH088.md#pdf-第-1-页) · [ZH110 页 1–5](../extracted/ZH110.md#pdf-第-1-页) | NET-003、NET-038<br>MATH-008 | CH-03 · 主体<br>REVIEW-087 |
| 传输擦除、编码修复与应用容错 | [NET-039](concepts/loss-repair-and-coding.md) | [ZH118 页 1–3](../extracted/ZH118.md#pdf-第-1-页) · [ZH119 页 1–3](../extracted/ZH119.md#pdf-第-1-页) · [ZH123 页 1–4](../extracted/ZH123.md#pdf-第-1-页) | NET-055<br>MATH-003、MATH-022 | CH-03 · 主体<br>REVIEW-063 |

<a id="ch-04"></a>

### CH-04　TCP 如何从确认中判断丢失

未确认的段是在路上、已丢失，还是其 ACK 尚未返回？

1. 可归因 RTT 样本、平滑与回退
2. 累积 ACK、SACK、RACK 与尾丢探测
3. 双向关闭、重试与 TIME-WAIT。

按发送、重传、确认时刻排序，分别标出可采样的 RTT、允许宣告丢失的时刻、最后兜底的超时。用半关闭事件图解释连接标识的复用约束。

第 7 章沿用已判定的恢复入口来计算可发量，第 12 章重新比较 RDMA 的包与操作确认。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| TCP RTT 采样、延迟确认与重传计时 | [NET-034](concepts/tcp-rtt-timers.md) | [ZH029 页 1](../extracted/ZH029.md#pdf-第-1-页) · [ZH048 页 1–3](../extracted/ZH048.md#pdf-第-1-页) · [ZH056 页 1](../extracted/ZH056.md#pdf-第-1-页) · [ZH083 页 3–5、9](../extracted/ZH083.md#pdf-第-3-页) · [ZH089 页 1–3](../extracted/ZH089.md#pdf-第-1-页) · [ZH120 页 1–3](../extracted/ZH120.md#pdf-第-1-页) | NET-009<br>MATH-011、MATH-021 | CH-04 · 主体<br>REVIEW-041、REVIEW-057、REVIEW-058 |
| TCP 丢包判定、探测与恢复触发 | [NET-035](concepts/tcp-loss-detection.md) | [ZH043 页 1–4](../extracted/ZH043.md#pdf-第-1-页) · [ZH048 页 1–3、5](../extracted/ZH048.md#pdf-第-1-页) · [ZH049 页 1–2](../extracted/ZH049.md#pdf-第-1-页) · [ZH083 页 2–6](../extracted/ZH083.md#pdf-第-2-页) · [ZH107 页 1–3](../extracted/ZH107.md#pdf-第-1-页) | NET-003、NET-034<br>MATH-001、MATH-021 | CH-04 · 主体<br>REVIEW-059、REVIEW-060 |
| TCP 连接状态、半关闭与 TIME-WAIT | [NET-037](concepts/tcp-connection-lifecycle.md) | [ZH080 页 1–2](../extracted/ZH080.md#pdf-第-1-页) · [ZH083 页 6–7](../extracted/ZH083.md#pdf-第-6-页) | MATH-001 | CH-04 · 主体<br>REVIEW-061 |

<a id="ch-05"></a>

### CH-05　给定拓扑能承载哪些流量

新增一条边，在什么意义下增加了容量，业务又能用到多少？

1. 守恒、残量图与割
2. 带需求和边代价的路由均衡
3. 随机拓扑的短路、扩张和有限跳转发
4. 交换容量重配及跨站预算。

留出增广路到割上界取等的证明，再以单归属主机、对分割和并发需求作三种读图练习。随机图比较需固定端口预算，跨站速率须先统一单向口径。

为第 6 章固定路径上的目标和第 10 章共享瓶颈设定可行域。第 13 章再引入持有信道造成的约束。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| 网络流、割容量与拓扑收敛比 | [NET-045](concepts/network-cuts-and-capacity.md) | [ZH014 页 2–4](../extracted/ZH014.md#pdf-第-2-页) · [ZH025 页 1–4](../extracted/ZH025.md#pdf-第-1-页) · [ZH127 页 1–3](../extracted/ZH127.md#pdf-第-1-页) | MATH-024 | CH-05 · 主体<br>REVIEW-072 |
| 增设路径、路由均衡与拥塞反馈 | [NET-007](concepts/routing-congestion-feedback.md) | [ZH008 页 1–3](../extracted/ZH008.md#pdf-第-1-页) · [ZH026 页 1–2](../extracted/ZH026.md#pdf-第-1-页) · [ZH128 页 1–3](../extracted/ZH128.md#pdf-第-1-页) | MATH-006、MATH-007 | CH-05 · 均衡问题。振荡模型作比较<br>REVIEW-017、REVIEW-090 |
| 平坦随机拓扑、扩张性与有限跳转发 | [NET-046](concepts/flat-random-topology.md) | [ZH014 页 1–4](../extracted/ZH014.md#pdf-第-1-页) · [ZH024 页 1–5](../extracted/ZH024.md#pdf-第-1-页) · [ZH025 页 3–4](../extracted/ZH025.md#pdf-第-3-页) · [ZH028 页 1–3](../extracted/ZH028.md#pdf-第-1-页) | NET-045<br>MATH-018、MATH-024、MATH-025 | CH-05 · 拓扑比较<br>REVIEW-073、REVIEW-074 |
| 交换容量重配置与跨数据中心互连 | [NET-048](concepts/reconfigurable-network-capacity.md) | [WX001 页 1–9](../extracted/WX001.md#pdf-第-1-页) · [ZH050 页 1–3](../extracted/ZH050.md#pdf-第-1-页) · [ZH058 页 1–3](../extracted/ZH058.md#pdf-第-1-页) | NET-010、NET-045<br>MATH-024 | CH-05 · 容量预算案例<br>REVIEW-001、REVIEW-076、REVIEW-077 |

<a id="ch-06"></a>

### CH-06　怎样定义拥塞控制的工作点

单流找到最佳吞吐时延比后，各流能否靠局部信息达到网络最优？

1. 份额与边际收益
2. Power 的归一化、切点与折角
3. 确定服务、随机服务和串联队列
4. Jaffe 的信息集、量词与反例。

由 P=G/B(G) 在正内点写出切线条件，和端点比较。以 M/G/1 的 P–K 式与 Little 关系推最优驻留量，再在不同拓扑中重查。单设一节重建两个局部视图相同而最优率不同的网络。

第 8 章换成可分效用，第 9 章换成 ACK 观测和主动探测。两处均回指本章的目标、信息和可行域。

论文精读从 Kleinrock 的几何条件、M/G/1 和串联推广分别进入，再读 Jaffe 定理 1 的局部信息集与连续性。PAPER001 的 PDF 第 1–6 页对应印刷 1301–1306。[PAPER002 §5.1，PDF 第 11 页](../extracted/PAPER002.md#pdf-第-11-页) · [§6.3，第 16 页](../extracted/PAPER002.md#pdf-第-16-页) · [§7.2，第 22 页](../extracted/PAPER002.md#pdf-第-22-页) · [PAPER001 §IV–V，印刷 1302](../extracted/PAPER001.md#pdf-第-2-页)

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| 缓冲占用、带宽份额与边际收益模型 | [NET-012](concepts/buffer-utility-models.md) | [ZH098 页 1–3](../extracted/ZH098.md#pdf-第-1-页) · [ZH100 页 1–3](../extracted/ZH100.md#pdf-第-1-页) | NET-010<br>MATH-010 | CH-06 · 主体<br>REVIEW-023 |
| Power 指标、最佳工作点与观测边界 | [NET-016](concepts/power-metric.md) | [PAPER001 页 3](../extracted/PAPER001.md#pdf-第-3-页) · [PAPER002 页 4–5、11–18、24–31](../extracted/PAPER002.md#pdf-第-4-页) · [ZH093 页 1–11](../extracted/ZH093.md#pdf-第-1-页) · [ZH094 页 4–5](../extracted/ZH094.md#pdf-第-4-页) · [ZH101 页 1–4](../extracted/ZH101.md#pdf-第-1-页) | NET-009<br>MATH-009、MATH-010 | CH-06 · 主体<br>REVIEW-027、REVIEW-028、REVIEW-031 |
| Power 最优驻留量与排队拓扑 | [NET-017](concepts/power-queue-models.md) | [PAPER002 页 5–10、15–24、27–31](../extracted/PAPER002.md#pdf-第-5-页) · [ZH093 页 6–11](../extracted/ZH093.md#pdf-第-6-页) | NET-011、NET-016<br>MATH-009、MATH-010、MATH-012 | CH-06 · 推导。ZAP 作扩展阅读<br>REVIEW-028、REVIEW-029 |
| 网络 Power 的分散可达性 | [NET-018](concepts/power-decentralization.md) | [PAPER001 页 1–6](../extracted/PAPER001.md#pdf-第-1-页) · [PAPER002 页 24–28](../extracted/PAPER002.md#pdf-第-24-页) · [ZH074 页 1–4](../extracted/ZH074.md#pdf-第-1-页) · [ZH093 页 2–4](../extracted/ZH093.md#pdf-第-2-页) · [ZH094 页 1–5](../extracted/ZH094.md#pdf-第-1-页) | NET-016<br>MATH-009、MATH-010、MATH-013 | CH-06 · 主体<br>REVIEW-009、REVIEW-028、REVIEW-030、REVIEW-048 |

<a id="ch-07"></a>

### CH-07　窗口如何演化、共享并恢复

共同减窗是否带来公平，恢复时又允许发送多少？

1. 同步 AIMD 与异步或乘性变体
2. 事件采样、平稳窗口与平方根律
3. CUBIC 锚点与 Reno 匹配
4. 恢复态中的 PRR。

在两流相图上追踪共同增量及乘减，分别写按包与按轮的损失机会。对一次恢复，从已交付量和估计在途量逐 ACK 算发送预算。

第 4 章给判定，第 7 章给动作。第 8、9 章借此比较价格反馈和基于模型的探测。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| AIMD、MIMD 与同步反馈公平 | [NET-020](concepts/aimd-fairness.md) | [ZH001 页 2](../extracted/ZH001.md#pdf-第-2-页) · [ZH037 页 2–4](../extracted/ZH037.md#pdf-第-2-页) · [ZH053 页 4](../extracted/ZH053.md#pdf-第-4-页) · [ZH067 页 1–2](../extracted/ZH067.md#pdf-第-1-页) · [ZH091 页 1](../extracted/ZH091.md#pdf-第-1-页) · [ZH095 页 1–2](../extracted/ZH095.md#pdf-第-1-页) | MATH-014 | CH-07 · 主体<br>REVIEW-034、REVIEW-056 |
| AIMD 窗口随机过程、平方根律与稳态尾 | [NET-021](concepts/aimd-window-process.md) | [ZH001 页 1–4](../extracted/ZH001.md#pdf-第-1-页) · [ZH030 页 3](../extracted/ZH030.md#pdf-第-3-页) · [ZH040 页 3](../extracted/ZH040.md#pdf-第-3-页) · [ZH065 页 1–4](../extracted/ZH065.md#pdf-第-1-页) · [ZH067 页 2](../extracted/ZH067.md#pdf-第-2-页) · [ZH071 页 3–5](../extracted/ZH071.md#pdf-第-3-页) · [ZH079 页 1–5](../extracted/ZH079.md#pdf-第-1-页) · [ZH084 页 2–4](../extracted/ZH084.md#pdf-第-2-页) · [ZH114 页 1](../extracted/ZH114.md#pdf-第-1-页) · [ZH125 页 1](../extracted/ZH125.md#pdf-第-1-页) | NET-020<br>MATH-003、MATH-014、MATH-015 | CH-07 · 主体<br>REVIEW-035、REVIEW-047、REVIEW-056 |
| CUBIC 的窗口曲线、探测与 Reno 友好 | [NET-022](concepts/cubic-window-growth.md) | [ZH001 页 1](../extracted/ZH001.md#pdf-第-1-页) · [ZH040 页 1–4](../extracted/ZH040.md#pdf-第-1-页) | NET-021<br>MATH-010、MATH-014 | CH-07 · 主体<br>REVIEW-035、REVIEW-036 |
| PRR 的恢复阶段发送预算 | [NET-036](concepts/proportional-rate-reduction.md) | [ZH078 页 1–3](../extracted/ZH078.md#pdf-第-1-页) | NET-035<br>MATH-001、MATH-014 | CH-07 · 恢复预算例题<br>REVIEW-060 |

<a id="ch-08"></a>

### CH-08　从静态分配到闭环控制

定义公平目标后，需要什么信号和更新时序才能跟踪它？

1. NUM、链路价格与两链路算例
2. 无滞后和滞后一轮的局部根
3. 在途触发与 PID
4. 流体式与 Euler 迭代
5. 队列标记、ECN 与 DCTCP。

由路径约束写拉格朗日函数，再将误差更新写为一阶或二阶差分式，逐一改变步长与时滞。仿真例分别核对方程、初值、离散化及实际标记时刻。

静态分配和动态收敛各有证明位置。第 12 章复用信号作用域讨论 DCQCN，第 14 章复用 ECN 解释暴露与审计。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| 拥塞控制的效用函数与价格解释 | [NET-019](concepts/congestion-utility.md) | [ZH030 页 1–5](../extracted/ZH030.md#pdf-第-1-页) · [ZH037 页 4、7–9](../extracted/ZH037.md#pdf-第-4-页) · [ZH114 页 1–4](../extracted/ZH114.md#pdf-第-1-页) | MATH-010、MATH-013 | CH-08 · 主体<br>REVIEW-032、REVIEW-040 |
| 反馈稳定性、离散步长与延迟 | [NET-024](concepts/feedback-stability.md) | [ZH037 页 1–2、5–9](../extracted/ZH037.md#pdf-第-1-页) · [ZH125 页 1–3](../extracted/ZH125.md#pdf-第-1-页) | NET-019<br>MATH-006、MATH-016 | CH-08 · 主体<br>REVIEW-038 |
| 吞吐时延比触发、在途控制与 PID 变体 | [NET-023](concepts/inflight-efficiency-control.md) | [ZH016 页 1–2](../extracted/ZH016.md#pdf-第-1-页) · [ZH091 页 1](../extracted/ZH091.md#pdf-第-1-页) · [ZH096 页 1–3](../extracted/ZH096.md#pdf-第-1-页) · [ZH111 页 1–5](../extracted/ZH111.md#pdf-第-1-页) · [ZH121 页 1–3](../extracted/ZH121.md#pdf-第-1-页) | NET-012、NET-016<br>MATH-010、MATH-016 | CH-08 · 主体<br>REVIEW-023、REVIEW-037 |
| 拥塞流体模型的状态、仿真与复现 | [NET-025](concepts/congestion-model-numerics.md) | [ZH122 页 1–3](../extracted/ZH122.md#pdf-第-1-页) · [ZH125 页 1–2](../extracted/ZH125.md#pdf-第-1-页) | NET-024<br>MATH-006、MATH-016、MATH-017 | CH-08 · 数值例题<br>REVIEW-039 |
| 主动队列管理、ECN 与分流信号 | [NET-028](concepts/active-queue-management.md) | [ZH013 页 1–3](../extracted/ZH013.md#pdf-第-1-页) · [ZH092 页 1–3](../extracted/ZH092.md#pdf-第-1-页) · [ZH112 页 1–3](../extracted/ZH112.md#pdf-第-1-页) | NET-010、NET-015<br>MATH-009、MATH-011、MATH-014 | CH-08 · 主体<br>REVIEW-045、REVIEW-046 |

<a id="ch-09"></a>

### CH-09　如何探测瓶颈，又能从观测中断定什么

从一串 ACK 的交付率与 RTT 能区分哪些瓶颈？

1. BBR 的双窗估计与版本状态
2. 同类、异 RTT 及跨算法共存
3. 串联瓶颈的出入守恒
4. 多指标诊断
5. 条件估计、探测扰动与排空时标。

给交付率最大值和 RTT 最小值各标采样时间。对 parking-lot 图逐跳标示提供、服务与估计速率，再问是否存在相同观测的不同解释。用反例检查由单调性推平均性能损失的跳步。

引用第 6 章信息集、第 7 章相图和第 8 章反馈时滞。第 10 章把单路径测量移到多条竞争路径。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| BBR 的模型观测、探测状态与在途约束 | [NET-026](concepts/bbr-model-and-probing.md) | [PAPER002 页 24–26](../extracted/PAPER002.md#pdf-第-24-页) · [ZH013 页 3–5](../extracted/ZH013.md#pdf-第-3-页) · [ZH060 页 1](../extracted/ZH060.md#pdf-第-1-页) · [ZH070 页 1–4](../extracted/ZH070.md#pdf-第-1-页) · [ZH072 页 1–5](../extracted/ZH072.md#pdf-第-1-页) · [ZH073 页 1–4](../extracted/ZH073.md#pdf-第-1-页) · [ZH111 页 1–3](../extracted/ZH111.md#pdf-第-1-页) | NET-014<br>MATH-011 | CH-09 · 主体<br>REVIEW-042 |
| BBR 共存、RTT 偏向与缓冲份额模型 | [NET-027](concepts/bbr-coexistence.md) | [PAPER002 页 26](../extracted/PAPER002.md#pdf-第-26-页) · [ZH042 页 1–7](../extracted/ZH042.md#pdf-第-1-页) · [ZH069 页 1–6](../extracted/ZH069.md#pdf-第-1-页) · [ZH071 页 1–8](../extracted/ZH071.md#pdf-第-1-页) · [ZH072 页 2–5](../extracted/ZH072.md#pdf-第-2-页) · [ZH084 页 4–5](../extracted/ZH084.md#pdf-第-4-页) · [ZH091 页 1](../extracted/ZH091.md#pdf-第-1-页) · [ZH095 页 2](../extracted/ZH095.md#pdf-第-2-页) | NET-012、NET-026<br>MATH-014 | CH-09 · 共存比较<br>REVIEW-043、REVIEW-044 |
| Parking-lot 拓扑、串联瓶颈与端到端观测 | [NET-033](concepts/parking-lot-observability.md) | [PAPER001 页 3–5](../extracted/PAPER001.md#pdf-第-3-页) · [ZH067 页 2](../extracted/ZH067.md#pdf-第-2-页) · [ZH113 页 1–6](../extracted/ZH113.md#pdf-第-1-页) | NET-027<br>MATH-013、MATH-016 | CH-09 · 串联案例<br>REVIEW-055 |
| 传输质量多指标诊断 | [NET-013](concepts/transport-quality-indices.md) | [ZH029 页 1–2](../extracted/ZH029.md#pdf-第-1-页) · [ZH102 页 1–6](../extracted/ZH102.md#pdf-第-1-页) · [ZH108 页 1–4](../extracted/ZH108.md#pdf-第-1-页) | NET-009<br>MATH-003、MATH-011 | CH-09 · 诊断案例<br>REVIEW-024、REVIEW-033、REVIEW-041 |
| 端到端观测、误差与反馈时标 | [NET-050](concepts/observation-and-feedback-limits.md) | [ZH007 页 1–6](../extracted/ZH007.md#pdf-第-1-页) · [ZH012 页 1–2](../extracted/ZH012.md#pdf-第-1-页) · [ZH130 页 1–5](../extracted/ZH130.md#pdf-第-1-页) | MATH-027 | CH-09 · 观测边界与反例<br>REVIEW-080、REVIEW-081 |

<a id="ch-10"></a>

### CH-10　多路径连接怎样使用多条链路

相同两条链路，为什么热备、聚合与公平分配需要不同的基线？

1. 排空、传播与到达预测的确定性基准
2. 合计容量与按序 goodput
3. MPTCP 连接和子流两级队列
4. 共享瓶颈上的耦合控制。

用固定包长和发送相位重画轮询例。对分离与共享瓶颈分别标数据序号、子流准入、发送窗口与单流参照，比较有限文件完成时间与长期交付率。

复用第 3 章的重排定义和第 5 章的容量约束，第 11 章再放松固定时延假设。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| 多路径发送调度与突发分担 | [NET-002](concepts/multipath-scheduling.md) | [ZH046 页 1–3](../extracted/ZH046.md#pdf-第-1-页) · [ZH047 页 1](../extracted/ZH047.md#pdf-第-1-页) · [ZH059 页 1–2](../extracted/ZH059.md#pdf-第-1-页) · [ZH060 页 1–2](../extracted/ZH060.md#pdf-第-1-页) · [ZH062 页 1–2](../extracted/ZH062.md#pdf-第-1-页) · [ZH076 页 1、3–5](../extracted/ZH076.md#pdf-第-1-页) · [ZH103 页 3–6](../extracted/ZH103.md#pdf-第-3-页) · [ZH106 页 2–5](../extracted/ZH106.md#pdf-第-2-页) | MATH-001 | CH-10 · 主体<br>REVIEW-010、REVIEW-012、REVIEW-015、REVIEW-016、REVIEW-019 |
| 多路径聚合、热备份与隧道 | [NET-001](concepts/multipath-aggregation.md) | [ZH035 页 1–3](../extracted/ZH035.md#pdf-第-1-页) · [ZH044 页 5](../extracted/ZH044.md#pdf-第-5-页) · [ZH046 页 1–2](../extracted/ZH046.md#pdf-第-1-页) · [ZH047 页 1–2](../extracted/ZH047.md#pdf-第-1-页) · [ZH051 页 1–7](../extracted/ZH051.md#pdf-第-1-页) · [ZH059 页 1–4](../extracted/ZH059.md#pdf-第-1-页) · [ZH061 页 1–3、5–7](../extracted/ZH061.md#pdf-第-1-页) · [ZH062 页 1–2](../extracted/ZH062.md#pdf-第-1-页) · [ZH063 页 1](../extracted/ZH063.md#pdf-第-1-页) · [ZH106 页 1–5](../extracted/ZH106.md#pdf-第-1-页) | NET-003、NET-009<br>MATH-003 | CH-10 · 主体<br>REVIEW-005、REVIEW-010、REVIEW-014、REVIEW-089 |
| MPTCP 的两级发送队列与锁粒度 | [NET-004](concepts/multipath-linux-queues.md) | [ZH045 页 1–2](../extracted/ZH045.md#pdf-第-1-页) · [ZH059 页 3](../extracted/ZH059.md#pdf-第-3-页) · [ZH076 页 1–5](../extracted/ZH076.md#pdf-第-1-页) · [ZH103 页 1–5](../extracted/ZH103.md#pdf-第-1-页) · [ZH106 页 3](../extracted/ZH106.md#pdf-第-3-页) | NET-002、NET-003 | CH-10 · 主体<br>REVIEW-010、REVIEW-015、REVIEW-019 |
| 多路径耦合拥塞控制与共享瓶颈公平 | [NET-005](concepts/multipath-coupling.md) | [ZH057 页 2–3](../extracted/ZH057.md#pdf-第-2-页) · [ZH059 页 3–4](../extracted/ZH059.md#pdf-第-3-页) · [ZH076 页 5](../extracted/ZH076.md#pdf-第-5-页) · [ZH103 页 3–4](../extracted/ZH103.md#pdf-第-3-页) · [ZH106 页 5](../extracted/ZH106.md#pdf-第-5-页) | NET-001 | CH-10 · 主体<br>REVIEW-010、REVIEW-089 |

<a id="ch-11"></a>

### CH-11　改变调度粒度或加入冗余的代价

何时等待慢路，何时换路、直接放置或多发一份？

1. 预测误差与重排尾部
2. flowlet 间隔与解同步
3. 分块、并行放置和发布
4. 副本去重与跳过
5. 弱网误重传。

把固定时延差替换为随机差，指明条件分布。给同一业务分别画首份成功与最后必要块到达。计算副本的联合失效时保留路径相关性，并标记额外提供负载。

第 3 章给完成语义，第 10 章给调度基线。第 12 章沿用可直接定址与完成通知的区别。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| 异构路径的到达预测误差与聚合效率 | [NET-006](concepts/multipath-delay-errors.md) | [ZH020 页 1–5](../extracted/ZH020.md#pdf-第-1-页) | NET-002、NET-003<br>MATH-001、MATH-003、MATH-004、MATH-005 | CH-11 · 主体<br>REVIEW-015、REVIEW-016 |
| 流量解同步、量化与路径调度粒度 | [NET-031](concepts/traffic-desynchronization.md) | [ZH017 页 1–2](../extracted/ZH017.md#pdf-第-1-页) · [ZH026 页 1–2](../extracted/ZH026.md#pdf-第-1-页) · [ZH033 页 1–2](../extracted/ZH033.md#pdf-第-1-页) · [ZH116 页 1–4](../extracted/ZH116.md#pdf-第-1-页) | NET-002、NET-003<br>MATH-005、MATH-011、MATH-023 | CH-11 · 主体<br>REVIEW-053、REVIEW-070 |
| 分块多路径与交付控制 | [NET-008](concepts/block-multipath-transport.md) | [ZH064 页 1–4](../extracted/ZH064.md#pdf-第-1-页) · [ZH068 页 1–6](../extracted/ZH068.md#pdf-第-1-页) | NET-003<br>MATH-008 | CH-11 · 主体<br>REVIEW-018 |
| 多路径副本、去重与有界重排 | [NET-056](concepts/multipath-replication-and-dedup.md) | [ZH021 页 1–5](../extracted/ZH021.md#pdf-第-1-页) · [ZH035 页 1–3](../extracted/ZH035.md#pdf-第-1-页) | NET-003、NET-055<br>MATH-001、MATH-022 | CH-11 · 副本策略案例<br>REVIEW-088 |
| 弱网冗余、乱序抖动与误重传 | [NET-044](concepts/weak-network-redundancy.md) | [ZH109 页 1–6](../extracted/ZH109.md#pdf-第-1-页) | NET-016、NET-034<br>MATH-021、MATH-023 | CH-11 · 比较例题<br>REVIEW-069 |

<a id="ch-12"></a>

### CH-12　RDMA 的恢复、片上状态与背压

包乱序到达时，网卡、交换机和应用分别还要保存什么？

1. 报文、操作及完成次序
2. RNIC 的 QP 状态、PCIe 与发送队列
3. PFC、队列优先级与端到端控制
4. 拥塞波的守恒类比。

用一次选择重传分别追 PSN、消息完整性与可见次序。列每连接状态的字节预算，并画 PFC 暂停和 ECN 回显的往返范围。拓展例从积分守恒写跃迁条件，单独说明把波速用于网络所缺的闭合模型。

承接第 4、8、11 章，第 13 章增加持有资源及业务隔离，第 14 章回到主机的处理预算。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| RDMA 有损恢复、直接放置与操作顺序 | [NET-040](concepts/rdma-loss-recovery.md) | [WX002 页 1–13](../extracted/WX002.md#pdf-第-1-页) · [ZH004 页 1–7](../extracted/ZH004.md#pdf-第-1-页) · [ZH010 页 1–5](../extracted/ZH010.md#pdf-第-1-页) | NET-008<br>MATH-001、MATH-008 | CH-12 · 主体<br>REVIEW-064 |
| RNIC 连接状态、PCIe 与发送队列调度 | [NET-041](concepts/rnic-state-and-scheduling.md) | [ZH004 页 6–12](../extracted/ZH004.md#pdf-第-6-页) | NET-010<br>MATH-001 | CH-12 · 实现案例<br>REVIEW-065 |
| RDMA 队列调度、PFC 与端到端反馈 | [NET-042](concepts/rdma-qos-and-backpressure.md) | [WX002 页 6、13–15](../extracted/WX002.md#pdf-第-6-页) · [ZH001 页 4](../extracted/ZH001.md#pdf-第-4-页) · [ZH003 页 1–6](../extracted/ZH003.md#pdf-第-1-页) · [ZH004 页 2–4](../extracted/ZH004.md#pdf-第-2-页) · [ZH010 页 3–4](../extracted/ZH010.md#pdf-第-3-页) · [ZH031 页 3–4](../extracted/ZH031.md#pdf-第-3-页) · [ZH077 页 1–3](../extracted/ZH077.md#pdf-第-1-页) · [ZH090 页 1–3](../extracted/ZH090.md#pdf-第-1-页) · [ZH117 页 7](../extracted/ZH117.md#pdf-第-7-页) · [ZH118 页 2–4](../extracted/ZH118.md#pdf-第-2-页) | NET-015、NET-028<br>MATH-001、MATH-006、MATH-022 | CH-12 · 主体<br>REVIEW-066、REVIEW-067 |
| 交通守恒与拥塞波 | [NET-032](concepts/congestion-waves.md) | [ZH018 页 1–3](../extracted/ZH018.md#pdf-第-1-页) | MATH-006、MATH-020 | CH-12 · 拓展例题<br>REVIEW-054 |

<a id="ch-13"></a>

### CH-13　数据中心的隔离、期限与路由进展

容量够用时，哪些业务仍会错过期限或等待另一个资源？

1. 长短流分类、通道预留与剩余寿命
2. 周期门控、优先级和时钟误差
3. Torus 坐标路由与跨包信道依赖。

用已持续时间条件化剩余量，再给定时隙、开放时长及到达包络分析服务空档。在 Torus 例中分别画单包势函数与多包等待图，逐项写出保证所需条件。

引用第 2 章的尾分布、第 5 章的拓扑和第 12 章的逐跳流控。三类保证分别审查。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| DCN 长短流隔离、通道预留与分类 | [NET-043](concepts/dcn-traffic-isolation.md) | [ZH010 页 2–4](../extracted/ZH010.md#pdf-第-2-页) · [ZH041 页 4–5](../extracted/ZH041.md#pdf-第-4-页) · [ZH099 页 1–3](../extracted/ZH099.md#pdf-第-1-页) · [ZH104 页 1–4](../extracted/ZH104.md#pdf-第-1-页) · [ZH105 页 1–3](../extracted/ZH105.md#pdf-第-1-页) · [ZH115 页 1–3](../extracted/ZH115.md#pdf-第-1-页) · [ZH116 页 1–4](../extracted/ZH116.md#pdf-第-1-页) · [ZH117 页 1–7](../extracted/ZH117.md#pdf-第-1-页) | NET-030<br>MATH-018、MATH-019、MATH-023 | CH-13 · 主体<br>REVIEW-068、REVIEW-090 |
| 确定性时隙、优先级与调度边界 | [NET-049](concepts/time-sensitive-scheduling.md) | [ZH087 页 1–2](../extracted/ZH087.md#pdf-第-1-页) · [ZH117 页 4–5](../extracted/ZH117.md#pdf-第-4-页) | NET-042<br>MATH-001、MATH-026 | CH-13 · 确定性服务案例<br>REVIEW-078 |
| Torus 坐标路由、进展与信道死锁 | [NET-047](concepts/torus-routing.md) | [ZH005 页 1–6](../extracted/ZH005.md#pdf-第-1-页) · [ZH010 页 3](../extracted/ZH010.md#pdf-第-3-页) | NET-042<br>MATH-024、MATH-025 | CH-13 · 主体<br>REVIEW-075 |

<a id="ch-14"></a>

### CH-14　主机数据路径与协议增量部署

改变端点或线上的一个机制，需要哪些参与者配合，其结果又能由谁观察？

1. 主机轮询、缓存局部性与卸载
2. TUN 数据报、流式分帧和所有权
3. 协商、回退与中间盒
4. ConEx、确认与网络审计。

按包率给接收流水线分配处理预算，用短读写跟踪一个数据报缓冲的所有权。分别画端间 ECN 反馈和面向网络的暴露回路，列出增量部署需保留的字段和状态。

收束到第 1 章的测量边界与第 3 章的服务承诺，用实现和部署条件限定性能结论。

| 暂定主题 | 概念笔记 | 来源及对应页 | 前置概念或数学 | 章节位置 |
| --- | --- | --- | --- | --- |
| 主机网络处理、CPU 局部性与硬件卸载 | [NET-053](concepts/host-network-processing.md) | [ZH032 页 1–2](../extracted/ZH032.md#pdf-第-1-页) · [ZH041 页 1–5](../extracted/ZH041.md#pdf-第-1-页) · [ZH044 页 1–8](../extracted/ZH044.md#pdf-第-1-页) · [ZH057 页 1–3](../extracted/ZH057.md#pdf-第-1-页) · [ZH066 页 1–5](../extracted/ZH066.md#pdf-第-1-页) · [ZH075 页 1–4](../extracted/ZH075.md#pdf-第-1-页) · [ZH082 页 1–3](../extracted/ZH082.md#pdf-第-1-页) | NET-010<br>MATH-001、MATH-028 | CH-14 · 主体<br>REVIEW-084、REVIEW-085 |
| TUN 数据报转发、字节流分帧与缓冲所有权 | [NET-054](concepts/tun-stream-forwarding.md) | [ZH052 页 1–10](../extracted/ZH052.md#pdf-第-1-页) · [ZH066 页 1–3](../extracted/ZH066.md#pdf-第-1-页) | NET-038、NET-053<br>MATH-001、MATH-028 | CH-14 · 主机实现案例<br>REVIEW-086 |
| 协议僵化、可观测性与增量部署 | [NET-051](concepts/protocol-deployment-and-ossification.md) | [ZH006 页 1–6](../extracted/ZH006.md#pdf-第-1-页) · [ZH038 页 1–4](../extracted/ZH038.md#pdf-第-1-页) · [ZH045 页 1–2](../extracted/ZH045.md#pdf-第-1-页) · [ZH082 页 1–3](../extracted/ZH082.md#pdf-第-1-页) · [ZH085 页 3–4](../extracted/ZH085.md#pdf-第-3-页) | NET-038 | CH-14 · 主体<br>REVIEW-082 |
| 拥塞暴露、确认与网络审计 | [NET-052](concepts/congestion-exposure.md) | [ZH011 页 1–4](../extracted/ZH011.md#pdf-第-1-页) | NET-028<br>MATH-013 | CH-14 · 主体<br>REVIEW-083 |

## 跨章取舍与证据缺口

按序释放在 CH-03 讲一次。CH-04 据其识别缺口，CH-10 比较子流与连接的速率，CH-11 比较有期限的跳过与严格交付。CH-04 的丢包判定和 CH-07 的恢复预算用同一段确认序列接续。CH-05 的割可行域与 CH-09 的实际出队通过同一串联路径互引，前者先用流守恒与边容量给出上界，再用残量图判断能否取等。

CH-06 的全局 Power、CH-08 的可分效用、CH-09 的滤波估计各保留独立模型。若 Phase 4 找到明确的等价条件，可在相应两章间增设条件命题。若只有类比，保留共同坐标图并分别列目标函数、信息集和更新规则。

CH-12 在 PFC 旁保留交通守恒作为有闭合假设的例题。CH-13 将容量、单包进展和多包死锁分别建模。源资料的通道依赖、逃逸路径或时钟误差预算不足时，该节只给反例、局部服务界和证明尚缺的条件。

56 个概念均有主位置。具体取舍落在主张层面。重排熵推物理能耗（REVIEW-013）、由电路或循环系统类比推断网络无拥塞（REVIEW-031）留作阅读线索。ZAP 负零点（REVIEW-029）留在模型扩展。异 RTT 测试、跨站产品数字与内核默认值按版本作案例。重绘图表时从[来源覆盖表](source-map.md)和[订正记录](../review/corrections.md)回到原页。

结构受证据限制的项目包括实际拓扑及双向时延未给出的多路径测速、缺少代码版本的协议阈值、只有窗口统计的过程模型，以及只有逐跳参数的端到端保证。相应章节先保留模型输入表、比较或反例的位置。具体审核顺序、受影响的关系及替代安排见[Phase 4 入口](../review/issues.md#phase4-entry)。
