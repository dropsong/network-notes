# NET-040 RDMA 有损恢复、直接放置与操作顺序

别名：Go-Back-N、IRN、veRoCE、PSN、MSN、DDP、Lazy SACK、RxtPSN。

- **恢复机制与历史版本 · UNREVIEWED**：IB 使用逐跳 credit，RoCEv2 以 UDP/IP 承载 IB 传输语义。传统实现的 Go-Back-N 丢后续乱序包，重发累计确认边界后的报文。ZH004 图分为 Local ACK Timeout、PSN Sequence Error、RNR NAK、Implied NAK 四类触发，ACK 延误、接收资源和对象状态均可触发重试。其沿代际区分丢包慢重启、其他 QP 受限启动、限制在途窗、自适应 ACK_TIMEOUT 与选择性重传，ConnectX 代际和模式需独立查证。p006-01 例以小粒度分批发 Read 请求，控制多个响应同时到达的接收端峰值。IRN《Revisiting Network Support for RDMA》是选择性重传与有界在途量的原论文线索。REVIEW-064。[ZH004 第 1–7 页](../../extracted/ZH004.md#pdf-第-1-页) · [四类重试表](../../extracted/assets/ZH004/p001-02.png) · [接收端扇入图](../../extracted/assets/ZH004/p006-01.png)
- **报文格式与放置 · UNREVIEWED**：WX002 转述 veRoCE 的 BTH 新 opcode 与 Retrans 位，MSNETH 给消息序列，POETH 的 PO 给消息内包位置，RQETH 的 RQMSN 指定接收 WQE。Send 和带立即数的 Write 可按接收 WQE 定址；Read Response 用请求 MSN 对应目标缓冲并按 PO 放置。AETH 的确认 aMSN 跟踪连续已完整消息，响应 AETH 则携带原 Read Request MSN。报文级 PSN 与 WQE 级 MSN 分开，请求与 Read Response/AtomicAck 各有独立空间。原文列独立 UDP 目的端口 4794 为预计值，32 位 CRC 计算中将 TTL、校验和、DSCP/ECN 等可变字段替换为全 1。端口、完整校验范围与兼容级别依正式版本。REVIEW-064。[WX002 第 1–8、10–12 页](../../extracted/WX002.md#pdf-第-2-页)
- **确认位图和去重 · UNREVIEWED**：aPSN 确认之前连续到达，SACK 有起点、有效长度和 128 位接收位图，Lazy SACK 可用最高 PSN 减 aPSN 的深度跨过阈值再发。发送方结合 aPSN、位图空洞、去重标记 RxtPSN 选重传，图中先重发 5、6、8（推进到 8），其次重发 10、11（推进到 11），重传定时器重置标记为 cPSN=4 后再尝试 5、6。超时恢复暂抑制 SACK 快速重传，有不同定时器分支。Packet Trimming 保留指定头、去掉载荷，接收端回 Packet Drop NAK 定位丢失，仍需处理标记或反馈丢失与剩余的队列占用。REVIEW-064。[WX002 第 6–10、12–13 页](../../extracted/WX002.md#pdf-第-6-页) · [重复重传时序](../../extracted/assets/WX002/p010-02.png)
- **完成与顺序 · UNREVIEWED**：Read Request 先被响应端确认并可缓冲，再分配独立序号发响应数据；ACK_Rsp 或 SACK_Rsp 提供响应确认。乱序放入主机内存和向应用发完成通知是两项动作。WX002 说两个 Send/Write 默认无相互严格操作顺序，重叠写需依 Fence 等机制，具体保证应用于何类操作需查 Spec。ZH010 用 DDP 说明可靠性与按序交付可分离，并对照 SACK、GBN、iWARP、TTPoE、SUNH。实际价值依丢包、硬件、状态量和端到端反馈时间。REVIEW-064。[WX002 第 10–13 页](../../extracted/WX002.md#pdf-第-10-页) · [ZH010 第 1–5 页](../../extracted/ZH010.md#pdf-第-1-页)

## 前置与关联

[分块与位置](block-multipath-transport.md)、[选择确认和重传](tcp-loss-detection.md)、[RNIC 状态](rnic-state-and-scheduling.md)、MATH-001、MATH-008。
