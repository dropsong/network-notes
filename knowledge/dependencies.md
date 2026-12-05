# 知识依赖

首表保留 Phase 2 提取时登记的直接前置候选及其来源。教材排序使用后面的[分型关系表](#typed-graph)。跨主题对照可双向链接，见知识索引的关联概念。数学条目见 [待补充的数学](math_backlog.md)。

| 知识点 | 直接前置 | 依赖用途 | 来源或笔记位置 |
| --- | --- | --- | --- |
| [NET-001 多路径聚合](concepts/multipath-aggregation.md) | NET-003、NET-009、MATH-003 | 由子流交付量、接收重排和路径协方差区分合计容量、相对波动及连接按序交付。 | ZH061 第 1–5 页、ZH063 第 1 页 |
| [NET-002 多路径发送调度](concepts/multipath-scheduling.md) | MATH-001 | 将发出、排空、到达和交付放到共同时间轴，检验调度键。 | ZH060 第 1–2 页、ZH106 第 1–4 页 |
| [NET-003 连接级重排](concepts/multipath-reassembly.md) | MATH-001、MATH-002、MATH-003 | 从到达次序确定最早空洞和释放；量化联合状态、路径依赖与尾部等待。 | ZH106 第 1–2 页、ZH061 第 3–5 页 |
| [NET-004 MPTCP 两级队列](concepts/multipath-linux-queues.md) | NET-002、NET-003 | 理解 skb 选择位置、子流准入和连接级合并为何同时参与数据流。 | ZH076 第 2–5 页、ZH103 第 2–4 页 |
| [NET-005 多路径耦合控制](concepts/multipath-coupling.md) | 路径层与共享瓶颈 | 为单多路径对照选基准，定位何时在同一资源上相互竞争。 | ZH076 第 5 页 |
| [NET-006 预测误差与聚合效率](concepts/multipath-delay-errors.md) | NET-002、NET-003、MATH-003–005 | 由发包计划得乱序事件，再引入随机预测误差、重排与窗口约束。 | ZH020 第 1–5 页 |
| [NET-007 路由均衡与拥塞反馈](concepts/routing-congestion-feedback.md) | MATH-006、MATH-007 | 判断正负反馈、平衡/周期行为，以及新边对分布式路径选择的影响。 | ZH008 第 1–3 页 |
| [NET-008 分块传输](concepts/block-multipath-transport.md) | NET-002、NET-003、MATH-008 | 从定址槽位与应用读取时序区分定位成本、调度和最终交付。 | ZH064 第 1–4 页、ZH068 第 1–5 页 |
| [NET-009 带宽、时延及应用需求](concepts/transport-metrics.md) | MATH-001、MATH-003 | 对齐同一数据量和时标，区分 BDP、完成时间、均值与分位数。 | ZH019 第 1–3 页、ZH002 第 1–4 页 |
| [NET-010 缓冲位置](concepts/buffering-layers.md) | NET-009、MATH-009 | 用一致的字节、包、时间口径比较多级积压与其对应服务率。 | ZH022 第 1 页、ZH097 第 1–3 页 |
| [NET-011 M/M/1 去抖边界](concepts/queue-utilization-jitter.md) | NET-009、MATH-009、MATH-012 | 从到达和服务假设得到净等待和驻留，再分辨去抖或尾时延量度。 | ZH023 第 1–3 页、ZH009 第 1–3 页 |
| [NET-012 边际收益模型](concepts/buffer-utility-models.md) | NET-009、NET-010、MATH-010 | 区分队列份额和速率份额，检查目标量纲与最优点。 | ZH098 第 1–2 页、ZH100 第 1–3 页 |
| [NET-013 多指标诊断](concepts/transport-quality-indices.md) | NET-009、MATH-011 | 对齐测量窗口、解释低通及多个特征组成阈值。 | ZH102 第 1–5 页 |
| [NET-014 Pacing 与突发](concepts/pacing-burst.md) | NET-010、MATH-001、MATH-009 | 把排队时长和竞争事件计数分别放入时间轴。 | ZH126 第 1–2 页 |
| [NET-015 流控](concepts/flow-control-scopes.md) | NET-010、MATH-006 | 用存量和流量表述反馈，辨认 rwnd、credit、PFC 和应用编码的反馈范围。 | ZH119 第 1–3 页、ZH129 第 1–3 页 |
| [NET-016 Power](concepts/power-metric.md) | NET-009、MATH-009、MATH-010 | 先区分归一化、驻留时延和吞吐，再用比值极值与几何表达。 | PAPER002 §2、5–6 |
| [NET-017 Power 排队模型](concepts/power-queue-models.md) | NET-011、NET-016、MATH-012 | 用 $\lambda T$ 把时延曲线映射为驻留量，再比较不同拓扑。 | PAPER002 §3、6、7、附录 B |
| [NET-018 分散可达性](concepts/power-decentralization.md) | NET-016、NET-017、MATH-013 | 用给定目标的最优分配与信息结构构造不可区分反例。 | PAPER001 §II–VIII |
| [NET-019 效用价格](concepts/congestion-utility.md) | MATH-010、MATH-013 | 理清平衡曲线、积分复原与对偶价格解释的额外条件。 | ZH114 第 1–2 页 |
| [NET-020 AIMD 与 MIMD](concepts/aimd-fairness.md) | MATH-014 | 对齐同步采样、累计共同增量及差分方差。 | ZH037 第 2–3 页、ZH095 第 1–2 页 |
| [NET-021 窗口过程](concepts/aimd-window-process.md) | NET-020、MATH-015 | 区分同步确定性、平稳跳转及按包/按轮丢失。 | ZH001 第 1–4 页 |
| [NET-022 CUBIC](concepts/cubic-window-growth.md) | NET-021、MATH-010 | 区分曲线锚点与平方根律匹配，统一减窗系数约定。 | ZH040 第 2–3 页 |
| [NET-023 在途控制](concepts/inflight-efficiency-control.md) | NET-012、NET-016、MATH-016 | 区分局部效益峰、采样、迟滞及 PID 执行。 | ZH016 第 1 页、ZH096 第 2–3 页、ZH121 第 1–2 页 |
| [NET-024 稳定性](concepts/feedback-stability.md) | NET-019、MATH-006、MATH-016 | 把静态作用方向写成局部误差动态，核查步长和延迟。 | ZH037 第 5–9 页 |
| [NET-025 数值模拟](concepts/congestion-model-numerics.md) | NET-024、MATH-017 | 分验数值求解、模型平衡和实现取样时序。 | ZH122 第 1–3 页、ZH125 第 1–2 页 |
| [NET-026 BBR](concepts/bbr-model-and-probing.md) | NET-009、NET-010、NET-014、NET-016 | 分辨 ACK 估计、pacing、发送与网络队列及稳态工作点。 | PAPER002 §7.4、ZH072 第 1–4 页、ZH073 第 1–4 页 |
| [NET-027 BBR 共存](concepts/bbr-coexistence.md) | NET-012、NET-020、NET-026 | 比较份额假设、探测时序、RTT、公平和增益上限。 | ZH042 第 1–7 页、ZH069 第 1–6 页、ZH071 第 1–8 页 |
| [NET-028 AQM 与 ECN](concepts/active-queue-management.md) | NET-010、NET-015、NET-024 | 结合队列出入、标记与反馈时序，区分对端信号和每跳背压。 | ZH013 第 2–3 页、ZH092 第 1–3 页、ZH112 第 1–3 页 |
| [NET-029 聚合极限](concepts/traffic-aggregation-limits.md) | NET-010、NET-011、MATH-018 | 区分总强度假设和独立源，明确边际/过程收敛与窗口分位数假设。 | ZH034 第 1–4 页、ZH053 第 1–3 页 |
| [NET-030 长程依赖](concepts/long-range-traffic.md) | MATH-018、MATH-019 | 从单变量矩存在性转到分块相关性，核查估计量和尺度区间。 | ZH027 第 1–3 页、ZH039 第 1–2 页 |
| [NET-031 解同步与换路](concepts/traffic-desynchronization.md) | NET-002、NET-003、NET-014、MATH-005 | 区分发包时序和路径映射，结合时延差判断换路间隔。 | ZH026 第 1–2 页、ZH033 第 1–2 页 |
| [NET-032 拥塞波](concepts/congestion-waves.md) | NET-015、MATH-020 | 从积分守恒推导光滑特征和跃迁条件，分别解释车辆、波和背压。 | ZH018 第 1–3 页 |
| [NET-033 停车场拓扑](concepts/parking-lot-observability.md) | NET-018、NET-026、NET-027、MATH-013 | 给定路由、观测和出入约束，检查跨链路塑形与不可辨识性。 | ZH113 第 1–6 页 |
| [NET-034 TCP 计时器](concepts/tcp-rtt-timers.md) | NET-009、MATH-011、MATH-021 | 先确认 RTT 样本可归因，再区分平滑量、时钟粒度、下界与回退。 | ZH089 第 1–3 页、ZH120 第 1–3 页 |
| [NET-035 TCP 丢包判定](concepts/tcp-loss-detection.md) | NET-003、NET-034、MATH-021 | 用序列号证据和发送时间线区分缺口、乱序、重传探测及超时。 | ZH048 第 1–3 页、ZH107 第 1–3 页 |
| [NET-036 PRR](concepts/proportional-rate-reduction.md) | NET-021、NET-035、MATH-014 | 判定恢复状态后，以净交付和估计在途约束反馈驱动发送。 | ZH078 第 1–3 页 |
| [NET-037 TCP 连接生命周期](concepts/tcp-connection-lifecycle.md) | NET-034、MATH-001 | 对齐双向序号、FIN、最后 ACK、重试超时及连接标识。 | ZH080 第 1–2 页 |
| [NET-038 接口和复用](concepts/transport-layering-demux.md) | NET-003、NET-015 | 区分协议号、端口、会话、序号和应用消息边界，识别状态放置。 | ZH083 第 1–2、6–8 页、ZH086 第 1–2 页 |
| [NET-039 编码和容错](concepts/loss-repair-and-coding.md) | NET-015、MATH-022 | 分别衡量反馈等待、块内冗余和近似重建的代价。 | ZH123 第 1–4 页、ZH118 第 1–3 页 |
| [NET-040 RDMA 有损恢复、直接放置与操作顺序](concepts/rdma-loss-recovery.md) | NET-008、NET-035、MATH-001 | 区分包级确认、消息完成、位置与可见次序。 | WX002 第 2–13 页、ZH004 第 1–7 页 |
| [NET-041 RNIC 连接状态、PCIe 与发送队列调度](concepts/rnic-state-and-scheduling.md) | NET-008、NET-010、MATH-001 | 由 PCIe 时标、片上缓冲及信用解释连接扩展。 | ZH004 第 6–12 页 |
| [NET-042 RDMA 队列调度、PFC 与端到端反馈](concepts/rdma-qos-and-backpressure.md) | NET-015、NET-028、MATH-006 | 持有队列状态、逐跳反压与端到端拥塞反馈分别建模。 | ZH003 第 1–6 页、WX002 第 13–15 页 |
| [NET-043 DCN 长短流隔离、通道预留与分类](concepts/dcn-traffic-isolation.md) | NET-029、NET-030、MATH-019 | 区分业务声明、经验分类和分配粒度。 | ZH099 第 1–3 页、ZH105 第 1–3 页、ZH117 第 4–7 页 |
| [NET-044 弱网冗余、乱序抖动与误重传](concepts/weak-network-redundancy.md) | NET-016、NET-034、MATH-021 | 分开时间预测、吞吐目标、实际丢失与冗余副作用。 | ZH109 第 1–6 页 |
| [NET-045 网络流、割容量与拓扑收敛比](concepts/network-cuts-and-capacity.md) | NET-007、NET-033、MATH-024 | 由守恒和容量计算可行流与割。 | ZH025 第 1–4 页、ZH127 第 2 页 |
| [NET-046 平坦随机拓扑、扩张性与有限跳转发](concepts/flat-random-topology.md) | NET-031、NET-045、MATH-024 | 由独立抽样和图扩张区分短路与独立通路。 | ZH024 第 1–5 页、ZH014 第 1–4 页 |
| [NET-047 Torus 坐标路由、进展与信道死锁](concepts/torus-routing.md) | NET-007、NET-042、NET-045、MATH-024 | 用势函数和信道依赖区别进展、环路与死锁。 | ZH005 第 1–6 页 |
| [NET-048 交换容量重配置与跨数据中心互连](concepts/reconfigurable-network-capacity.md) | NET-009、NET-010、NET-045、MATH-024 | 用端口、链路与拓扑预算解释容量和重配。 | WX001 第 1–9 页、ZH058 第 1–3 页 |
| [NET-049 确定性时隙、优先级与调度边界](concepts/time-sensitive-scheduling.md) | NET-014、NET-042、NET-043、MATH-001 | 由门控、包络和时钟误差推导服务界。 | ZH087 第 1–2 页 |
| [NET-050 端到端观测、误差与反馈时标](concepts/observation-and-feedback-limits.md) | NET-024、NET-029、NET-033、MATH-027 | 区别物理反馈时标、采样限制和目标函数条件。 | ZH007 第 1–4 页、ZH130 第 1–5 页 |
| [NET-051 协议僵化、可观测性与增量部署](concepts/protocol-deployment-and-ossification.md) | NET-004、NET-038、NET-055 | 核查端点协商、中间路径可通过性、回退和诊断。 | ZH006 第 1–6 页、ZH038 第 1–4 页 |
| [NET-052 拥塞暴露、确认与网络审计](concepts/congestion-exposure.md) | NET-019、NET-028、NET-051、MATH-013 | 区分端间反馈、向网络暴露和审计角色。 | ZH011 第 1–4 页 |
| [NET-053 主机网络处理、CPU 局部性与硬件卸载](concepts/host-network-processing.md) | NET-004、NET-010、NET-041、MATH-028 | 按处理位置、帧率、批次和内存总线理解主机瓶颈。 | ZH044 第 1–8 页、ZH066 第 1–5 页 |
| [NET-054 TUN 数据报转发、字节流分帧与缓冲所有权](concepts/tun-stream-forwarding.md) | NET-038、NET-053、MATH-028 | 分而核对消息边界、短读写、内存可见性和生命周期。 | ZH052 第 1–10 页 |
| [NET-055 消息、字节流与请求完成语义](concepts/message-oriented-transport.md) | NET-003、NET-015、NET-038、MATH-008 | 从应用请求期限和传输边界推导完成与重试。 | ZH110 第 1–5 页、ZH088 第 1–2 页 |
| [NET-056 多路径副本、去重与有界重排](concepts/multipath-replication-and-dedup.md) | NET-003、NET-039、NET-055、MATH-001、MATH-022 | 用联合失效、序号和缓存区分概率与严格交付。 | ZH021 第 1–5 页 |

<a id="typed-graph"></a>

## Phase 3 教学依赖与跨章关系

每行读作「所列概念 → 本行目标」。**必要**指完成结构表中该节的指定解释或推导必须用到的定义或操作。**推荐**指可在阅读时回查的基础。**理论**用于比较目标、信息或观测的联系，**应用**表示在目标节调用前项的方法，**对比**表示并列假设或机制。后三类均不约束章序。空栏表示无单列的 NET 输入。节内定义和数学输入见[结构表](outline.md)。

下图摘出部分必要边。全图的邻接表随后按教材次序列出，节点旁给出其主章。必要边标明推导会调用的输入。理论栏的 UNREVIEWED 表示比较所需的模型对应尚待查证，已核验的局部订正仍按概念笔记逐条读取。

```mermaid
flowchart LR
    n9["009 度量"] --> n11["011 排队"]
    n9 --> n16["016 Power"]
    n11 --> n17["017 驻留量"]
    n16 --> n17
    n16 --> n18["018 分散可达性"]
    n3["003 按序释放"] --> n35["035 丢包判定"]
    n34["034 RTT 与计时"] --> n35 --> n36["036 PRR"]
    n3 --> n8["008 分块放置"] --> n40["040 RDMA 操作"]
    n19["019 价格"] --> n24["024 局部稳定"] --> n25["025 数值轨迹"]
    n14["014 pacing"] --> n26["026 BBR 探测"] --> n27["027 份额模型"] --> n33["033 串联瓶颈"]
    n15["015 流控作用域"] --> n28["028 队列信号"] --> n42["042 背压与端间反馈"] --> n47["047 信道依赖"]
```

| 目标与主章 | 必要输入 | 其他关系（前项 → 本行） | 用途与成立边界 |
| --- | --- | --- | --- |
| NET-009 · [CH-01](outline.md#ch-01) | — | — | 先明确观测对象、数据量、时间边界及包或字节单位。 |
| NET-010 · [CH-01](outline.md#ch-01) | NET-009 | — | 各层积压须用各自的服务率换算时长，并标清 RTT 是否包含该段等待。 |
| NET-014 · [CH-01](outline.md#ch-01) | NET-010 | — | 要解释突发排队发生在哪一级，须把注入节奏和服务边界标在同一队列时间轴上。 |
| NET-015 · [CH-01](outline.md#ch-01) | NET-010 | — | 从被保护的缓冲及其耗尽条件出发，画出谁向谁限流。 |
| NET-011 · [CH-02](outline.md#ch-02) | NET-009 | — | 比较等待与系统驻留时，先定服务单位和时延口径。 |
| NET-029 · [CH-02](outline.md#ch-02) | NET-010 | 推荐 NET-011 | 缓冲尺度必须定义积压。计数的稀疏极限另用独立与负载缩放假设。排队例可帮助检验稳态边界。 |
| NET-030 · [CH-02](outline.md#ch-02) | — | 对比 NET-029 | 分别测量边际尾和分块相关，独立叠加提供基准曲线。 |
| NET-003 · [CH-03](outline.md#ch-03) | — | — | 先给序号和接收释放规则。固定轮询例只需给定到达时刻，熵与能耗解释留作扩展阅读。 |
| NET-038 · [CH-03](outline.md#ch-03) | — | 推荐 NET-003、NET-015 | 端口、会话和封装可就地定义。按序与流控帮助解释中间状态的作用域。 |
| NET-055 · [CH-03](outline.md#ch-03) | NET-003、NET-038 | 推荐 NET-015 | 同一请求的完成要按流内顺序及消息复用边界判定。接收流控用于限时业务案例。 |
| NET-039 · [CH-03](outline.md#ch-03) | NET-055 | 推荐 NET-015 | 要比较擦除修复与允许有损重建，先给消息交付承诺。限速只用于比较额外负载。 |
| NET-034 · [CH-04](outline.md#ch-04) | NET-009 | — | 平滑和回退的输入是能归因到发送实例的 RTT 样本。 |
| NET-035 · [CH-04](outline.md#ch-04) | NET-003、NET-034 | — | 缺口由序列空间描述，判定阈值与尾丢探测还需要发送实例的时间证据。 |
| NET-037 · [CH-04](outline.md#ch-04) | — | 推荐 NET-034 | 半关闭与最后 ACK 用状态时序说明。重试与计时的工程后果回查计时器。 |
| NET-045 · [CH-05](outline.md#ch-05) | — | 理论 NET-007、NET-033（UNREVIEWED） | 由边容量和节点守恒直接构造残量割。路由选择和跨跳观测用于讨论实际流量能否达到该上界。 |
| NET-007 · [CH-05](outline.md#ch-05) | — | 推荐 NET-045 | 割给容量参照，均衡还需在本节定义需求、边代价和用户选择。自治方程是另一个模型。 |
| NET-046 · [CH-05](outline.md#ch-05) | NET-045 | 对比 NET-031 | 先区分割、短路与独立路数，随机转发再与按时序换路比较。 |
| NET-048 · [CH-05](outline.md#ch-05) | NET-010、NET-045 | 推荐 NET-009 | 端口重配改变可用割，跨站突发需核算缓冲与切换时长。沿用带宽单位。 |
| NET-012 · [CH-06](outline.md#ch-06) | NET-010 | 推荐 NET-009 | 目标函数按排队占用或在途分配，先标明积压的位置和含义。单位换算沿用 NET-009。 |
| NET-016 · [CH-06](outline.md#ch-06) | NET-009 | 推荐 NET-011 | 先同口径定义收益和驻留成本才能求比值。队列分布只在特定曲线例子中用到。 |
| NET-017 · [CH-06](outline.md#ch-06) | NET-011、NET-016 | — | 从队列的驻留曲线和 Power 极值条件联立求工作点，换拓扑重查到达和服务假设。 |
| NET-018 · [CH-06](outline.md#ch-06) | NET-016 | 推荐 NET-017 | 不可区分构造必须指定全局目标。模型节的串联结果作背景。单链路的最优率可就地由目标求出。 |
| NET-020 · [CH-07](outline.md#ch-07) | — | — | 先固定共同增量、减窗事件及采样相位，才有两流轨迹。 |
| NET-021 · [CH-07](outline.md#ch-07) | NET-020 | — | 沿用加增乘减的跳转规则，重新定义按包、按轮或按时间采样。 |
| NET-022 · [CH-07](outline.md#ch-07) | NET-021 | — | 比较 Reno 友好条件时需要窗口的损失尺度，再与 CUBIC 时间曲线配单位。 |
| NET-036 · [CH-07](outline.md#ch-07) | NET-035 | 推荐 NET-021 | PRR 入口是已宣告恢复，预算由净交付与在途估计决定。随机窗口解释只作背景。 |
| NET-019 · [CH-08](outline.md#ch-08) | — | 对比 NET-016 | NUM 的路径约束、可分目标和价格在本节定义。对照比值目标时同时更换了优化对象。 |
| NET-024 · [CH-08](outline.md#ch-08) | NET-019 | — | 价格迭代的线性化需要源响应对价格的斜率。一维梯度误差作为节内引入。 |
| NET-023 · [CH-08](outline.md#ch-08) | NET-012、NET-016 | 推荐 NET-024 | 区分局部边际收益与比值峰值以解释两类触发。PID 调参另参局部反馈。 |
| NET-025 · [CH-08](outline.md#ch-08) | NET-024 | — | 辨别模型不稳定与离散步长导致的数值不稳定，需要先写连续和离散的误差更新。 |
| NET-028 · [CH-08](outline.md#ch-08) | NET-010、NET-015 | 应用 NET-024 | 标记位置和回显范围决定闭环，动态稳定性仅在分析反馈模型时调用。 |
| NET-026 · [CH-09](outline.md#ch-09) | NET-014 | 推荐 NET-009、NET-010。理论 NET-016（UNREVIEWED） | pacing 和在途限制是调节动作。工作点几何用于解释理想图。版本化探测机制可独立审阅。 |
| NET-027 · [CH-09](outline.md#ch-09) | NET-012、NET-026 | 对比 NET-020 | 份额模型固定缓存占比并改变探测增益。同步窗口相图提供异类对照，不提供 BBR 的公平证明。 |
| NET-033 · [CH-09](outline.md#ch-09) | NET-027 | 推荐 NET-018、NET-026 | 混合路径份额例以探测与竞争模型为输入。解释相同端到端观测时可对照 Jaffe 的信息集。 |
| NET-013 · [CH-09](outline.md#ch-09) | NET-009 | — | 低通和阈值组合需要定义每个输入指标的时间窗、样本和量纲。 |
| NET-050 · [CH-09](outline.md#ch-09) | — | 推荐 NET-029、NET-033。应用 NET-024 | 延迟如何进入闭环可应用局部模型，采样总体和跨跳不可辨识分别回引。统计下界另需似然和曲率。 |
| NET-002 · [CH-10](outline.md#ch-10) | — | — | 起点是每包发送、排队、传播、到达的时间轴，比较同一有限工作量的调度键。 |
| NET-001 · [CH-10](outline.md#ch-10) | NET-003、NET-009 | — | 合计子流到达量要经过序号释放，才能按统一观测窗算连接交付率。 |
| NET-004 · [CH-10](outline.md#ch-10) | NET-002、NET-003 | — | 发送侧按子流准入选包，接收侧按连接序号合并，两个状态空间须分别画出。 |
| NET-005 · [CH-10](outline.md#ch-10) | NET-001 | 推荐 NET-020 | 先指定单流与多路径的竞争资源和基准，再比较耦合更新的公平目标。相图帮助辨认同步假设。 |
| NET-006 · [CH-11](outline.md#ch-11) | NET-002、NET-003 | — | 将预测误差加到各包的计划到达时刻，才可从越序事件推等待或占用。 |
| NET-031 · [CH-11](outline.md#ch-11) | NET-002、NET-003 | 应用 NET-014 | 换路需在已知调度时刻和接收缺口的条件下定安全间隔。时间解同步例应用发包整形。 |
| NET-008 · [CH-11](outline.md#ch-11) | NET-003 | 推荐 NET-002 | 直接放置之后仍要决定缺块时何时发布。固定调度只提供一种到达序列。 |
| NET-056 · [CH-11](outline.md#ch-11) | NET-003、NET-055 | 对比 NET-039 | 首份接收、按序提交及允许跳过的业务条件各需明确。复制与擦除码是两种消耗冗余的方案。 |
| NET-044 · [CH-11](outline.md#ch-11) | NET-016、NET-034 | 对比 NET-039 | 误重传例依赖计时策略，效率代理采用吞吐时延比。编码补救可用同一成功标准作对照。 |
| NET-040 · [CH-12](outline.md#ch-12) | NET-008 | 推荐 NET-035 | 乱序直接放置要求把定址和发布分开。选择确认可与 TCP 对照，操作完成另由消息状态给出。 |
| NET-041 · [CH-12](outline.md#ch-12) | NET-010 | 推荐 NET-008 | 片上预算需分连接状态和突发积压，分块流水的定址方式作参照。 |
| NET-042 · [CH-12](outline.md#ch-12) | NET-015、NET-028 | — | 对照 PFC 与 DCQCN 必须画出暂停哪个发送者以及 CE 如何回到端点。 |
| NET-032 · [CH-12](outline.md#ch-12) | — | 理论 NET-015（UNREVIEWED） | 波速推导从流量守恒及通量闭合起步。回看逐跳反压仅解释信号传播的类比。 |
| NET-043 · [CH-13](outline.md#ch-13) | NET-030 | 推荐 NET-029 | 按流龄分类的条件剩余寿命取决于尾分布。独立叠加给通道预留一个可比较的负载基准。 |
| NET-049 · [CH-13](outline.md#ch-13) | NET-042 | 推荐 NET-014、NET-043 | 比较优先级队列与周期门控时需知道调度对象。整形和隔离帮助界定到达包络及保留服务。 |
| NET-047 · [CH-13](outline.md#ch-13) | NET-042 | 推荐 NET-007、NET-045 | 坐标进展由路由规则本身判断。多包循环等待需知道逐跳何时持有资源。割界只供容量对照。 |
| NET-053 · [CH-14](outline.md#ch-14) | NET-010 | 推荐 NET-004、NET-041 | 按队列与服务位置列主机预算。子流锁与 RNIC 片上状态分别提供 CPU 和总线实例。 |
| NET-054 · [CH-14](outline.md#ch-14) | NET-038、NET-053 | — | 隧道两端对消息边界的约定决定分帧，主机缓冲所有权决定何时可以复用内存。 |
| NET-051 · [CH-14](outline.md#ch-14) | NET-038 | 推荐 NET-004、NET-055 | 部署须确认哪些首部和会话状态由哪些参与者识别。MPTCP 协商及消息完成提供具体案例。 |
| NET-052 · [CH-14](outline.md#ch-14) | NET-028 | 推荐 NET-051。理论 NET-019（UNREVIEWED） | 区分标记、端间确认、对网络暴露须先定义 ECN 回路。价格作用和增量部署是额外条件。 |

**双向阅读与疑似环**　NET-003 按给定到达时刻定义缺口，NET-004 才引入 Linux 取包和合并，因此实现可回引定义。NET-007 的均衡案例推荐先看 NET-045 的可行域，割证明与路由行为的反向联系归理论。NET-031 与 NET-046 的换路对比允许回读。NET-018 与 NET-026 的交叉引用位于信息集和探测的比较层。以上联系均可保留。

**复核口径**　保留 Phase 2 的全部 NET 候选并逐项归类。只对必要边作环检查，再逐边检查输入在教材表中的行序早于目标。传递关系由路径读取。同一目标直接调用两项不同操作时分别列边，例如 NET-017 同时使用 NET-011 的驻留曲线和 NET-016 的目标函数。
