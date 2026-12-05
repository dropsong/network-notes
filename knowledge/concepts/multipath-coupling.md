# NET-005 多路径耦合拥塞控制与共享瓶颈公平

别名：coupled congestion control、LIA（RFC 6356 所述联动增加算法）、resource pooling、do no harm。相关：[聚合](multipath-aggregation.md) · [调度](multipath-scheduling.md)。

## 目标与适用范围

- **规范转引 · UNREVIEWED**：资料 ZH076 转述 RFC 6356 的三个目标。多路径流达到所能选最佳单路径的表现；对于由其子路径共享的资源，占用不超过沿其中一条路径的单流可占用的容量；在前述两目标约束下尽量把流量迁出最拥塞的路径。第一项需要定义最佳路径基准，第二项的比较对象是共享资源，第三项是资源池化中的拥塞响应。本批只有网页转引，RFC 正文、算法和保证条件由后续阶段按原节核查。[ZH076 第 5 页](../../extracted/ZH076.md#pdf-第-5-页)
- **作者解读差异 · UNREVIEWED**：ZH059 将目标二解读为禁止完全聚合，其评论给出内核能聚合的反向观察；ZH103 区分资源池化和性能并行，ZH076、ZH103 都将内核锁造成的串行吞吐损失类比为目标二。比较共享资源公平、互斥串行开销及无共享瓶颈时容量能否叠加，需要各自的拓扑、控制律和测量。REVIEW-010。[ZH059 第 3–4 页](../../extracted/ZH059.md#pdf-第-3-页) · [ZH076 第 5 页](../../extracted/ZH076.md#pdf-第-5-页) · [ZH103 第 3–4 页](../../extracted/ZH103.md#pdf-第-3-页)

## 全局速率与路径再分配

- **两层控制提案 · UNREVIEWED**：ZH057 用固定时间 $D$ 的已确认量除以 $D$ 估聚合交付率，另用每径 RTT 相对最小 RTT 的偏差决定负载转移。路径还有余量时先把数据移给偏差较小的路，总余量不足时再下调总在途或总速率。路径 RTT 偏差也可由 ACK、传播和应用节奏变化造成。多个连接采用同一策略时，竞争、共享瓶颈、时延信号粒度和相位会影响公平与收敛。REVIEW-089。[ZH057 第 2–3 页](../../extracted/ZH057.md#pdf-第-2-页)

## 前置与关联

路径容量与共享瓶颈、速率公平、[连接与子流层次](multipath-aggregation.md)。文献线索：RFC 6356、RFC 8684（见 [ZH106 第 5 页](../../extracted/ZH106.md#pdf-第-5-页)）及 ZH076 第 5 页提及的 *Measuring and Extending Multipath TCP*。
