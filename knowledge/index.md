# Phase 2 知识索引

概念编号在笔记改名、增补时保持稳定。索引按研究主题查找，直接前置另见 [知识依赖](dependencies.md)。由来源查概念、确认批次和覆盖范围见 [来源覆盖表](source-map.md)。PDF 页序从 1 开始，有印刷页码的资料保留两种定位。

## 主题导航

| 主题 | 概念编号 |
| --- | --- |
| 多路径、路由反馈、分块与副本 | NET-001–008、NET-031、NET-056 |
| 传输度量、排队、流控与流量统计 | NET-009–015、NET-029–030、NET-032、NET-044 |
| 拥塞控制目标、算法、共存与观测 | NET-016–028、NET-033、NET-050、NET-052 |
| TCP 与传输语义、协议演进 | NET-034–039、NET-051、NET-055 |
| RDMA、RNIC 与数据中心业务隔离 | NET-040–043 |
| 拓扑、交换容量与确定性调度 | NET-045–049 |
| 主机数据路径、卸载与 TUN 转发 | NET-053–054 |

编号保持稳定，可从不同主题交叉查找。术语与符号见 [记号表](notation.md)，各编号对应的待补数学和审核问题分别见 [数学缺口](math_backlog.md) 与 [审核问题](../review/issues.md)。

## 概念条目

| ID 与笔记 | 别名与用途 | 来源 | 关联概念 | 数学缺口及问题 |
| --- | --- | --- | --- | --- |
| [NET-001 多路径聚合、热备份与隧道](concepts/multipath-aggregation.md) | MPTCP、资源池化、active-active / active-standby、单流与多流吞吐 | ZH035、ZH044、ZH046、ZH047、ZH051、ZH059、ZH061、ZH062、ZH063、ZH106 | NET-002、NET-003、NET-005 | MATH-003、REVIEW-005、REVIEW-010、REVIEW-014、REVIEW-089 |
| [NET-002 多路径发送调度与突发分担](concepts/multipath-scheduling.md) | 预计到达时间、固定偏移、块内倒序、溢出分流 | ZH046、ZH047、ZH059、ZH060、ZH062、ZH076、ZH103、ZH106 | NET-001、NET-003、NET-004 | MATH-001、REVIEW-010、REVIEW-012、REVIEW-015、REVIEW-016、REVIEW-019 |
| [NET-003 连接级重排、队头阻塞与交付](concepts/multipath-reassembly.md) | HoL、DSN、固定轮询到达、乱序熵类比 | ZH061、ZH076、ZH106 | NET-001、NET-002、NET-004 | MATH-001、MATH-002、MATH-003、REVIEW-011、REVIEW-013 |
| [NET-004 MPTCP 的两级发送队列与锁粒度](concepts/multipath-linux-queues.md) | meta socket、subflow socket、small queue、未发送低水位、实现串行开销 | ZH045、ZH059、ZH076、ZH103、ZH106 | NET-002、NET-003、NET-005 | REVIEW-010、REVIEW-015、REVIEW-019 |
| [NET-005 多路径耦合拥塞控制与共享瓶颈公平](concepts/multipath-coupling.md) | coupled CC、资源池化、RFC 6356 三目标 | ZH057、ZH059、ZH076、ZH103、ZH106 | NET-001、NET-004 | REVIEW-010、REVIEW-089 |
| [NET-006 异构路径的到达预测误差与聚合效率](concepts/multipath-delay-errors.md) | 完美调度、时延差、重排概率、保护间隔、有效带宽 | ZH020 | NET-002、NET-003 | MATH-001、MATH-003、MATH-004、MATH-005、REVIEW-015、REVIEW-016 |
| [NET-007 增设路径、路由均衡与拥塞反馈](concepts/routing-congestion-feedback.md) | Braess 悖论、自私路由、饱和负反馈 | ZH008、ZH026、ZH128 | NET-002、NET-005 | MATH-006、MATH-007、REVIEW-017、REVIEW-090 |
| [NET-008 分块多路径与交付控制](concepts/block-multipath-transport.md) | 分块定址、window spray、队列版本、并行加速 | ZH064、ZH068 | NET-002、NET-003、NET-004 | MATH-008、REVIEW-018 |
| [NET-009 带宽、时延、抖动与应用需求](concepts/transport-metrics.md) | BDP、goodput、app-limited、capacity-seeking、QoE | ZH002、ZH019、ZH023、ZH036、ZH118、ZH119、ZH124、ZH129 | NET-010、NET-011、NET-013 | MATH-003、MATH-009、REVIEW-020、REVIEW-022、REVIEW-079 |
| [NET-010 缓冲位置、排队信号与端侧小队列](concepts/buffering-layers.md) | bufferbloat、TSQ、notsent、播放缓存 | ZH022、ZH064、ZH097、ZH118、ZH124 | NET-004、NET-009、NET-014、NET-015 | MATH-009、REVIEW-015、REVIEW-020 |
| [NET-011 M/M/1 时延、利用率与去抖缓冲的边界](concepts/queue-utilization-jitter.md) | 利用率、P–K、Kingman、时延矩、去抖时间预算 | ZH009、ZH023、ZH031、ZH032、ZH034 | NET-006、NET-009、NET-010 | MATH-005、MATH-009、MATH-012、REVIEW-002、REVIEW-021、REVIEW-049、REVIEW-052 |
| [NET-012 缓冲占用、带宽份额与边际收益模型](concepts/buffer-utility-models.md) | 传播在途减积压、带宽除时延 | ZH098、ZH100 | NET-001、NET-009、NET-010 | MATH-010、REVIEW-023 |
| [NET-013 传输质量多指标诊断](concepts/transport-quality-indices.md) | Sigmoid 特征、拥塞与突发指示、低通 | ZH029、ZH102、ZH108 | NET-009、NET-010 | MATH-003、MATH-011、REVIEW-024、REVIEW-033、REVIEW-041 |
| [NET-014 Pacing、突发与竞争介质](concepts/pacing-burst.md) | 间隔、EDT、CSMA、Wi-Fi 聚帧 | ZH036、ZH097、ZH126 | NET-002、NET-010 | MATH-001、MATH-003、MATH-009、REVIEW-025 |
| [NET-015 端到端流控、逐跳反压与媒体发送](concepts/flow-control-scopes.md) | rwnd、credit、PFC、VL、应用码率调节 | ZH055、ZH118、ZH119、ZH124、ZH129 | NET-009、NET-010、NET-014 | MATH-001、MATH-006、MATH-009、REVIEW-022、REVIEW-026、REVIEW-071 |
| [NET-016 Power 指标、最佳工作点与观测边界](concepts/power-metric.md) | 切点、Universal Power Profile、BBR 理想折角 | PAPER001、PAPER002、ZH093、ZH094、ZH101 | NET-009、NET-011、NET-017、NET-018、NET-019 | MATH-009、MATH-010、REVIEW-027、REVIEW-028、REVIEW-031 |
| [NET-017 Power 最优驻留量与排队拓扑](concepts/power-queue-models.md) | 保持管道恰好充满、BDP、串/并联、ZAP | PAPER002、ZH093 | NET-011、NET-016、NET-018 | MATH-009、MATH-010、MATH-012、REVIEW-028、REVIEW-029 |
| [NET-018 网络 Power 的分散可达性](concepts/power-decentralization.md) | 局部视角同一性、归一化延迟、乘积目标、受限近似 | PAPER001、PAPER002、ZH074、ZH093、ZH094 | NET-016、NET-017、NET-019 | MATH-009、MATH-010、MATH-013、REVIEW-009、REVIEW-028、REVIEW-030、REVIEW-048 |
| [NET-019 拥塞控制的效用函数与价格解释](concepts/congestion-utility.md) | NUM、arctan/log 效用、价格假设 | ZH030、ZH037、ZH114 | NET-012、NET-016、NET-018 | MATH-010、MATH-013、REVIEW-032、REVIEW-040 |
| [NET-020 AIMD、MIMD 与同步反馈公平](concepts/aimd-fairness.md) | 二值同步、双流相图、方差收缩、异相乘增 | ZH001、ZH037、ZH053、ZH067、ZH091、ZH095 | NET-019、NET-021、NET-022、NET-024 | MATH-014、REVIEW-034、REVIEW-056 |
| [NET-021 AIMD 窗口随机过程、平方根律与稳态尾](concepts/aimd-window-process.md) | 丢包粒度、锯齿、马尔可夫跳变、流体平衡 | ZH001、ZH030、ZH040、ZH065、ZH067、ZH071、ZH079、ZH084、ZH114、ZH125 | NET-019、NET-020、NET-022 | MATH-003、MATH-014、MATH-015、REVIEW-035、REVIEW-047、REVIEW-056 |
| [NET-022 CUBIC 的窗口曲线、探测与 Reno 友好](concepts/cubic-window-growth.md) | 三次函数、锚点、TCP friendliness | ZH001、ZH040 | NET-020、NET-021 | MATH-010、MATH-014、REVIEW-035、REVIEW-036 |
| [NET-023 吞吐时延比触发、在途控制与 PID 变体](concepts/inflight-efficiency-control.md) | ICC、tcp_ccr、膝点、余量、探测 | ZH016、ZH091、ZH096、ZH111、ZH121 | NET-012、NET-016、NET-020、NET-024 | MATH-010、MATH-016、REVIEW-023、REVIEW-037 |
| [NET-024 反馈稳定性、离散步长与延迟](concepts/feedback-stability.md) | 梯度、局部线性化、延迟、Jury | ZH037、ZH125 | NET-019、NET-020、NET-025 | MATH-006、MATH-016、REVIEW-038 |
| [NET-025 拥塞流体模型的状态、仿真与复现](concepts/congestion-model-numerics.md) | Euler、状态更新、按占用分摊、外生 RTT | ZH122、ZH125 | NET-012、NET-024 | MATH-006、MATH-016、MATH-017、REVIEW-039 |
| [NET-026 BBR 的模型观测、探测状态与在途约束](concepts/bbr-model-and-probing.md) | BtlBw、RTprop、ProbeBW、ProbeRTT、v2/v3 在途界 | PAPER002、ZH013、ZH060、ZH070、ZH072、ZH073、ZH111 | NET-009、NET-010、NET-014、NET-016、NET-027 | MATH-011、REVIEW-042 |
| [NET-027 BBR 共存、RTT 偏向与缓冲份额模型](concepts/bbr-coexistence.md) | shallow/deep buffer、ProbeUP、Reno/CUBIC、RTT 公平 | PAPER002、ZH042、ZH069、ZH071、ZH072、ZH084、ZH091、ZH095 | NET-012、NET-020、NET-021、NET-026 | MATH-014、REVIEW-043、REVIEW-044 |
| [NET-028 主动队列管理、ECN 与分流信号](concepts/active-queue-management.md) | RED、CoDel、FQ-CoDel、DCTCP、incast | ZH013、ZH092、ZH112 | NET-010、NET-015、NET-021、NET-024 | MATH-009、MATH-011、MATH-014、REVIEW-045、REVIEW-046 |
| [NET-029 流量聚合极限与统计复用缓冲](concepts/traffic-aggregation-limits.md) | 泊松极限、LLN、CLT、平方根缓冲 | ZH009、ZH034、ZH053、ZH063、ZH064、ZH065 | NET-001、NET-010、NET-011、NET-021、NET-030 | MATH-003、MATH-009、MATH-018、REVIEW-049、REVIEW-050 |
| [NET-030 重尾、长程依赖与流量尺度](concepts/long-range-traffic.md) | Pareto、Hurst、R/S、负载演进 | ZH007、ZH012、ZH015、ZH027、ZH031、ZH034、ZH039 | NET-011、NET-013、NET-029 | MATH-003、MATH-018、MATH-019、REVIEW-051、REVIEW-081 |
| [NET-031 流量解同步、量化与路径调度粒度](concepts/traffic-desynchronization.md) | 起始延时、ECMP、flowlet、喷洒、对数分桶 | ZH017、ZH026、ZH033、ZH116 | NET-002、NET-003、NET-014、NET-029 | MATH-005、MATH-011、REVIEW-053、REVIEW-070 |
| [NET-032 交通守恒与拥塞波](concepts/congestion-waves.md) | 通量、特征波速、跃迁、背压类比 | ZH018 | NET-007、NET-015、NET-017 | MATH-006、MATH-020、REVIEW-054 |
| [NET-033 Parking-lot 拓扑、串联瓶颈与端到端观测](concepts/parking-lot-observability.md) | 部分重叠路径、串联份额、观测可辨识性 | PAPER001、ZH067、ZH113 | NET-018、NET-025、NET-026、NET-027 | MATH-013、MATH-016、REVIEW-055 |
| [NET-034 TCP RTT 采样、延迟确认与重传计时](concepts/tcp-rtt-timers.md) | SRTT、RTTVAR、Karn、PAWS、RTO | ZH029、ZH048、ZH056、ZH083、ZH089、ZH120 | NET-009、NET-013、NET-035、NET-037 | MATH-011、MATH-021、REVIEW-041、REVIEW-057、REVIEW-058 |
| [NET-035 TCP 丢包判定、探测与恢复触发](concepts/tcp-loss-detection.md) | SACK、RACK、TLP、PTO、NCR、重排窗 | ZH043、ZH048、ZH049、ZH083、ZH107 | NET-003、NET-034、NET-036 | MATH-001、MATH-021、REVIEW-059、REVIEW-060 |
| [NET-036 PRR 的恢复阶段发送预算](concepts/proportional-rate-reduction.md) | PRR、恢复在途、CRB、SSRB、交付换发送 | ZH078 | NET-020、NET-021、NET-035 | MATH-001、MATH-014、REVIEW-060 |
| [NET-037 TCP 连接状态、半关闭与 TIME-WAIT](concepts/tcp-connection-lifecycle.md) | FIN、RST、LAST-ACK、2MSL、四元组 | ZH080、ZH083 | NET-034、NET-038 | MATH-001、REVIEW-061 |
| [NET-038 传输语义、首部复用与隧道状态](concepts/transport-layering-demux.md) | 端口、消息、TCP/IP 历史、转换隧道、多路复用 | ZH054、ZH056、ZH081、ZH083、ZH086 | NET-001、NET-003、NET-015、NET-037 | MATH-001、REVIEW-062 |
| [NET-039 传输擦除、编码修复与应用容错](concepts/loss-repair-and-coding.md) | ARQ、FEC、交织、QoE | ZH118、ZH119、ZH123 | NET-009、NET-011、NET-015 | MATH-003、MATH-022、REVIEW-063 |
| [NET-040 RDMA 有损恢复、直接放置与操作顺序](concepts/rdma-loss-recovery.md) | GBN、IRN、veRoCE、PSN/MSN、DDP | WX002、ZH004、ZH010 | NET-008、NET-035、NET-041、NET-042 | MATH-001、MATH-008、REVIEW-064 |
| [NET-041 RNIC 连接状态、PCIe 与发送队列调度](concepts/rnic-state-and-scheduling.md) | SRNIC、QPC、WQE、RC/DC、EMUX | ZH004 | NET-008、NET-010、NET-040 | MATH-001、REVIEW-065 |
| [NET-042 RDMA 队列调度、PFC 与端到端反馈](concepts/rdma-qos-and-backpressure.md) | DSCP、SP/DWRR、headroom、DCQCN、FCC | WX002、ZH001、ZH003、ZH004、ZH010、ZH031、ZH077、ZH090、ZH117、ZH118 | NET-015、NET-028、NET-039、NET-040 | MATH-001、MATH-006、MATH-022、REVIEW-066、REVIEW-067 |
| [NET-043 DCN 长短流隔离、通道预留与分类](concepts/dcn-traffic-isolation.md) | incast、收敛比、VL、flow age | ZH010、ZH041、ZH099、ZH104、ZH105、ZH115、ZH116、ZH117 | NET-029、NET-030、NET-031、NET-042 | MATH-018、MATH-019、MATH-023、REVIEW-068、REVIEW-090 |
| [NET-044 弱网冗余、乱序抖动与误重传](concepts/weak-network-redundancy.md) | 成功几何分布、goodput 与 Power、RTO 误报 | ZH109 | NET-016、NET-034、NET-039 | MATH-021、MATH-023、REVIEW-069 |
| [NET-045 网络流、割容量与拓扑收敛比](concepts/network-cuts-and-capacity.md) | 最大流、残量图、对分割、胖树 | ZH014、ZH025、ZH127 | NET-007、NET-033 | MATH-024、REVIEW-072 |
| [NET-046 平坦随机拓扑、扩张性与有限跳转发](concepts/flat-random-topology.md) | AWS RNG、ShuffleBox、waypoint | ZH014、ZH024、ZH025、ZH028 | NET-031、NET-045 | MATH-018、MATH-024、MATH-025、REVIEW-073、REVIEW-074 |
| [NET-047 Torus 坐标路由、进展与信道死锁](concepts/torus-routing.md) | 环面距离、邻域、热度、VOQ | ZH005、ZH010 | NET-007、NET-042、NET-045 | MATH-024、MATH-025、REVIEW-075 |
| [NET-048 交换容量重配置与跨数据中心互连](concepts/reconfigurable-network-capacity.md) | OCS、scale-across、深缓冲、VOQ | WX001、ZH050、ZH058 | NET-009、NET-010、NET-045 | MATH-024、REVIEW-001、REVIEW-076、REVIEW-077 |
| [NET-049 确定性时隙、优先级与调度边界](concepts/time-sensitive-scheduling.md) | TSN、Qbv、PTP、TDM | ZH087、ZH117 | NET-014、NET-042、NET-043 | MATH-001、MATH-026、REVIEW-078 |
| [NET-050 端到端观测、误差与反馈时标](concepts/observation-and-feedback-limits.md) | Jensen、Fisher 信息、反馈陈旧 | ZH007、ZH012、ZH130 | NET-024、NET-029、NET-033 | MATH-027、REVIEW-080、REVIEW-081 |
| [NET-051 协议僵化、可观测性与增量部署](concepts/protocol-deployment-and-ossification.md) | TFO、SCTP、QUIC、中间盒、协议回退 | ZH006、ZH038、ZH045、ZH082、ZH085 | NET-004、NET-038、NET-055 | REVIEW-082 |
| [NET-052 拥塞暴露、确认与网络审计](concepts/congestion-exposure.md) | ConEx、ECN nonce、Accurate ECN | ZH011 | NET-019、NET-028、NET-051 | MATH-013、REVIEW-083 |
| [NET-053 主机网络处理、CPU 局部性与硬件卸载](concepts/host-network-processing.md) | NAPI、softirq、backlog、轮询、DevMem TCP | ZH032、ZH041、ZH044、ZH057、ZH066、ZH075、ZH082 | NET-004、NET-010、NET-041 | MATH-001、MATH-028、REVIEW-084、REVIEW-085 |
| [NET-054 TUN 数据报转发、字节流分帧与缓冲所有权](concepts/tun-stream-forwarding.md) | TUN/TAP、scatter-gather、长度前缀、可回收缓冲 | ZH052、ZH066 | NET-038、NET-053 | MATH-001、MATH-028、REVIEW-086 |
| [NET-055 消息、字节流与请求完成语义](concepts/message-oriented-transport.md) | HTTP、RPC、Homa、跨流 HoL | ZH035、ZH057、ZH082、ZH083、ZH085、ZH088、ZH110 | NET-003、NET-015、NET-038 | MATH-008、REVIEW-087 |
| [NET-056 多路径副本、去重与有界重排](concepts/multipath-replication-and-dedup.md) | 多发选收、AllMin、冗余去重 | ZH021、ZH035 | NET-003、NET-039、NET-055 | MATH-001、MATH-022、REVIEW-088 |
