# NET-010 缓冲位置、排队信号与端侧小队列

别名：bufferbloat、TSQ（TCP Small Queues）、notsent low water mark、socket send/receive buffer、playout buffer。

## 缓冲和反馈的分工

- **定义与模型 · UNREVIEWED**：缓冲配置容量 $B$、实际占用 $q$、服务速率 $r$ 应分别记录。对稳定、恒速的单队列，排在 $q$ 数据之后的等待可用 $q/r$ 估计。源应用待发、TCP 未发送、qdisc/驱动在途、交换机排队、接收重排与播放缓冲各有服务率和反馈环。ZH118 用 $\mathrm{BDP}=\mathrm{bw}\cdot\mathrm{propRT}+\mathrm{buffer}$ 说明满服务且排队进入 RTT 时总在途量可拆为传播项与队列项，配置上限不能直接代替占用。重传和 Wi-Fi 退避/重试是时间代价，原作者比作“时间 buffer”。[ZH118 第 1–2 页](../../extracted/ZH118.md#pdf-第-1-页) · [ZH022 第 1 页](../../extracted/ZH022.md#pdf-第-1-页)
- **观察 · UNREVIEWED**：ZH022 把 Linux `tcp_rmem`、`tcp_wmem` 的余量与大 BDP 联系，说明丢包重传及确认滞留降低排空速率时，发送队列等待可近似为有效积压量除以有效吞吐，并报告曾出现 5 s 延迟。作为速率估计引 $T=\beta/(\mathrm{RTT}\sqrt p)$。$p$ 为丢包概率，$\beta$ 吸收锯齿常数及包长/单位；仅在对应 AIMD 模型且未被超时、应用或窗口等其他约束支配时使用，$p=0$ 无法代入。原文将丢包率和 BDP 体验阈值相联系，条件和量纲需重新表述。REVIEW-020。[ZH022 第 1 页](../../extracted/ZH022.md#pdf-第-1-页) · [吞吐原式](../../extracted/assets/ZH022/p001-14.png)
- **机制与观点 · UNREVIEWED**：大缓冲吸收更长突发，也可让满队列下的反馈滞后。尾丢、早丢/标记（如 RED、ECN）、时延和 INT 可在不同条件下反馈拥塞。ZH124 认为尾丢只能等超时、FIFO 较其他调度更合理且容量充足可代替算法；中间丢失且后续包到达时，尾丢可同样引发重复 ACK/SACK 或其他恢复信号。评论报告 IX 升级从 10G 捆绑到 100G 后经过该 POP 时延减半；另有评论提出公平、组流与资源约束，均需保留拓扑和业务前提。REVIEW-020。[ZH124 第 2–6 页](../../extracted/ZH124.md#pdf-第-2-页)
- **缓冲尺度 · UNREVIEWED**：ZH064 引单流 $2\mathrm{BDP}$、统计多流 $\mathrm{BDP}/\sqrt n$。前者可能涉及总在途或缓冲口径，后者要求关注多个长期流的同步程度、RTT、包长和满利用率目标；单流减窗和独立多流缓冲的模型条件见 [NET-029](traffic-aggregation-limits.md)。ZH124 的 100 Mb/s 两流各 50 Mb/s 是配置与公平目标示例，和同步模型中的达到条件独立。[ZH064 第 2 页](../../extracted/ZH064.md#pdf-第-2-页) · [ZH124 第 3 页](../../extracted/ZH124.md#pdf-第-3-页)

## 主机发送路径的两道阈值

- **实现描述 · UNREVIEWED**：ZH097 源码示例中 `write_seq - snd_nxt` 估算未发送量，与每 socket 或系统 `tcp_notsent_lowat` 阈值比较，作用在应用写入/可写性一侧。下游 TSQ 估计 socket 尚占用的 packet memory，限额是 $\min(\max(2\,\text{truesize},\text{pacing rate}\gg\text{pacing shift}),\text{output cap})$，再按 factor 左移；若重传队列为空有例外，置 throttle 标志后重查，防止丢失设备完成通知。这里 `truesize` 是内存记账，移位项约为速率乘时间；注释称通常约两个包或约 1 ms，并有重传放宽。Wi-Fi 聚帧示例使用 shift 7，约 7.8 ms。版本、缓冲量与上下游阈值见 REVIEW-015、REVIEW-020。[ZH097 第 1–3 页](../../extracted/ZH097.md#pdf-第-1-页)
- **提案 · UNREVIEWED**：作者据下游 TSQ 量和协议栈处理时间动态调整上游 notsent low-water，或采用高低水位，使两级待发保持供给又避免长排队；计算中的校正系数未定义。关联 [NET-004](multipath-linux-queues.md) 的连接级与子流级队列与实际发包准入。旁路替代排队见 [NET-002](multipath-scheduling.md)，播放/编解码联动见 [NET-015](flow-control-scopes.md)。[ZH097 第 2–4 页](../../extracted/ZH097.md#pdf-第-2-页)

## 前置与关联

[指标及量纲](transport-metrics.md)、[分批发送](pacing-burst.md)、MATH-009。
