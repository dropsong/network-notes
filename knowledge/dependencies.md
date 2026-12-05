# 知识依赖

本表列出理解各概念所需的直接前置。跨主题对照可双向链接，见知识索引的关联概念。数学条目见 [待补充的数学](math_backlog.md)。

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
