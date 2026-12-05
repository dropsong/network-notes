# NET-038 传输语义、首部复用与隧道状态

别名：TCP/IP 分层历史、字节流与消息、端口、NAT64、虚电路、乐观并发。

- **演进图与字段 · UNREVIEWED**：ZH083 引 RFC675 的 TCP internetwork packet，图内一并有 network identifier、packet length、packet begin seq、ack seq 和分片/控制信息，经 gateway 接不同 local network。ZH086 比较 RFC675 §4.2.1 旧端口字段和 RFC793/768 的 TCP/UDP 前四字节，先由 IP 上层协议号（IPv6 需考虑扩展首部）、再按传输端口与地址分流。首部位置便于部分五元组分类，非首分片或封装层需要相应解析。所谓历史上特意引入独立“解复用子层”是原文解释，联系 Cerf/Kahn 与 NCP 的历史主张留待史料核对。REVIEW-062。[ZH083 第 1–2 页](../../extracted/ZH083.md#pdf-第-1-页) · [RFC675 图转引](../../extracted/assets/ZH083/p001-01.png) · [ZH086 第 1–2 页](../../extracted/ZH086.md#pdf-第-1-页) · [层次示意](../../extracted/assets/ZH086/p001-01.png)
- **接口和封包 · UNREVIEWED**：TCP 的应用字节流无应用消息边界，段化、IP 封包和接收重组各有自己的单位。ZH056 用 RFC1149/6214 信鸽载体、捎带回执和竹简定位比喻承载、RTT 和重排，称无 TCP 长度字段意味着未作 packetization；分段存在，需明确原文所指的显式报文身份。ZH083 以两级端口、事务消息 ID 和包 ID 分离论证消息接口的可能性，以 QUIC packet/stream 的区分作对照。无持久连接也可能需要暂态重组、重发和去重状态。REVIEW-062。[ZH056 第 1–4 页](../../extracted/ZH056.md#pdf-第-1-页) · [ZH083 第 6–8 页](../../extracted/ZH083.md#pdf-第-6-页)
- **封装和转换 · UNREVIEWED**：逐包保留内头消耗 MTU。存映射的转换隧道可在受控段用短标识恢复元数据，代价是建立、同步和回收映射，以及端点状态丢失的处理。ZH081 以转换实验区分 TCP 线上外观、内核 socket 路径和端到端服务；单流、无重传的演示只能说明应用可交付部分数据。NAT64 与 MPLS 是原文的跨层对照，具不同语义及存在状态/无状态变体。端口扩展可比较新协议号与经 UDP 承载的额外 demux 级。REVIEW-062。[ZH081 第 1–4 页](../../extracted/ZH081.md#pdf-第-1-页) · [ZH086 第 2 页](../../extracted/ZH086.md#pdf-第-2-页)
- **并发类比 · UNREVIEWED**：ZH054 比较事后检测重试和预先同步，以 CSMA/CD、校验和、顺序锁、路由缓存版本作例。顺序锁写前后递增，写者串行化，读者验证两次序号相同且为偶数，读内容须满足内存顺序。另一示例用低位标记写者，其余位数读者，CAS 失败重试，实际需考虑饥饿、计数回绕与多核开销。TCP 在 $\min(\mathrm{rwnd},\mathrm{cwnd})$ 的发送约束下并发发送带位置的段并重试。ZH056 所称“最小悲观假设”是底层可丢可乱的服务假设，ZH054 的“乐观”是事后恢复策略，分属两个层面。REVIEW-062。[ZH054 第 1–4 页](../../extracted/ZH054.md#pdf-第-1-页) · [ZH056 第 2–3 页](../../extracted/ZH056.md#pdf-第-2-页)

## 前置与关联

[接收重排](multipath-reassembly.md)、[接收流控](flow-control-scopes.md)、[观测范围](parking-lot-observability.md)、MATH-001。
