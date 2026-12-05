# NET-004 MPTCP 的两级发送队列与锁粒度

别名：meta socket、subflow socket、连接级队列、子流级队列、small queue、未发送低水位。

## 队列与准入

- **版本相关实现 · UNREVIEWED**：应用写数据到连接级 `meta_sk` 写队列。作者展示基于 MPTCP v0.96 的改动，`next_segment` 选 skb 和 subflow，`mptcp_skb_entail` 接入子流写队列，再迭代子流并 `__tcp_push_pending_frames`。把子流的实际 cwnd 检查放在真正发送处，同时保留连接级接收窗口约束，是作者提出的分工。示例的 `break_call` 回收本轮调度状态，阻挡事件包括队列准入失败与 entail 失败。[ZH076 第 1–3 页](../../extracted/ZH076.md#pdf-第-1-页) · [两层队列图](../../extracted/assets/ZH076/p004-01.png)
- **设计张力 · UNREVIEWED**：精确预配额 `snd_cwnd - inflight - unsent_inQ` 若与子流选择错拍，腾出窗口的子流可能未拿到 skb，原文以 ACK 聚合的 Wi-Fi 为例类比 SWS。队列完全开放时，CPU 选包快于网络发送，待发数据可能都进入子流，导致连接级队列无足够候选以实施偏移或倒序选包。ZH076 提议子流受专门的 small queue 准入、只在 meta 保留 `tcp_notsent_lowat`；ZH059 则反对对 subflow 使用 small queue 约束。需要辨认 Linux TCP Small Queues、子流写队列准入和 notsent 低水位的生效位置，以及不同调度方案所需的数据储备。REVIEW-015。[ZH059 第 3 页](../../extracted/ZH059.md#pdf-第-3-页) · [ZH076 第 2–4 页](../../extracted/ZH076.md#pdf-第-2-页)
- **版本相关实现 · UNREVIEWED**：ZH103 将 `mptcp_subflow_get_send` 简化为按子流本地队列量除以 pacing rate 选最短排空时间，再转入约 64 kB；所引 BLEST 风格注释还涉及预计快流排空期和窗口余量。该简化、批大小及 ZH106 归于 Linux 的固定 DSN 偏移需要对各自版本与调度器核对。区分 pacing rate、观察到的 delivery rate 与配置带宽。REVIEW-015。[ZH103 第 4–5 页](../../extracted/ZH103.md#pdf-第-4-页) · [ZH106 第 3 页](../../extracted/ZH106.md#pdf-第-3-页)
- **队列与序号 · UNREVIEWED**：ZH076 用 skb 的序号元数据支持偏移选包与逆序取块，由链表写队列移到树形重传队列；提及 `mptcp_save_dss_data_seq`、`tcp_event_new_data_sent`。实施可行性依赖连接级映射、子流 ACK/重传和队列不变量，文字中的「什么都不需要改」需按改动的具体版本理解。[ZH076 第 3–4 页](../../extracted/ZH076.md#pdf-第-3-页)

## 锁与数据分工

- **版本对照 · UNREVIEWED**：ZH103 用示意和代码把早期实现描述为发送和收包共享 meta 锁，接收在 `tcp_v4_rcv` 查到子流后锁 meta 并按用户持锁状态处理 backlog；再描述拆分到 subflow 锁，连接级取数或 `mptcp_data_ready` 合并时仍需同步。单连接锁热点、网卡/CPU 并行与共享瓶颈上的网络公平性属于不同层面。原文从锁串行推到吞吐不能完全叠加及自动满足 RFC 目标二的说法待检验。REVIEW-010、REVIEW-015。[ZH103 第 1–4 页](../../extracted/ZH103.md#pdf-第-1-页) · [锁粒度图](../../extracted/assets/ZH103/p001-01.png) · [ZH076 第 4–5 页](../../extracted/ZH076.md#pdf-第-4-页)

## DSS 校验与分段卸载

- **协议转引 · UNREVIEWED**：ZH045 引 RFC 8684，MP_CAPABLE 协商启用后，DSS 映射含所覆盖数据的校验，用于探测不识别 MPTCP 的中间设备改写。失败路径包括子流失效或回退到普通 TCP，取决于具体阶段与规则。原文又转引规范对未知路径中间设备时使用校验的建议。区分连接级映射的 DSS 校验、每个 TCP 报文校验和网卡的 TCP 分段卸载。[ZH045 第 1 页](../../extracted/ZH045.md#pdf-第-1-页)
- **观察与机制解释 · UNREVIEWED**：千兆环境 iperf3，关闭 MPTCP 约 950 Mb/s、开启约 500 Mb/s；文章看到的包长 64 K 和 1448 字节，猜测 DSS 校验协商使该栈无法批量分段。TSO 是硬件分段，GSO 是主机侧通用分段框架；大 skb、捕获视点和线上 MSS 报文需区分。关闭 DSS 校验的行为和优化可用性需按内核版本、网卡/虚拟设备、DSS 是否启用、抓包点及 CPU 利用率核对。第 2 页以 NAT、防火墙、TFO 和 QUIC 说明中间盒约束协议演化，留待协议批次续接。REVIEW-019。[ZH045 第 1–2 页](../../extracted/ZH045.md#pdf-第-1-页)

## 前置与关联

[多路径调度](multipath-scheduling.md)、[连接级重排](multipath-reassembly.md)、发送窗口与在途量、skb 与 socket 锁。
