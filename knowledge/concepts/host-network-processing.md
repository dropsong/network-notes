# NET-053 主机网络处理、CPU 局部性与硬件卸载

别名：NAPI、softirq、socket backlog、prequeue、busy polling、RSS、DMA、Device Memory TCP。

- **执行位置 · UNREVIEWED**：ZH044 比较 VJ network channels 让应用核处理数据与专用核处理 TCP 后经 ring 给业务核。其代码片段中，如 socket 未被用户上下文持有可经 softirq 处理，持有时包进 backlog，在 release_sock 合适时机处理；历史 prequeue 会把包给等待 recv 的进程，配 ACK 定时兜底，事件式 epoll 改变收益。busy polling 可从业务上下文调网络收包。RSS、NAPI 和 IRQ 聚合使包数、轮询批数和中断次数需分别计量；紧锁/cacheline 的效果要按实际 CPU 和 NUMA。REVIEW-084。[ZH044 第 1–8 页](../../extracted/ZH044.md#pdf-第-1-页) · [两个 CPU 的时序](../../extracted/assets/ZH044/p004-01.png)
- **处理预算与批量 · UNREVIEWED**：$L$ 字节的报文在 $C$ bit/s 下理想序列化间隔 $8L/C$，1500 B 在 100 Mb/s 约 120 µs，1 Gb/s 约 12 µs，忽略线开销及实际 pacing。两包一 ACK 时分别约 240 和 24 µs，不能把 ACK 率等同中断率。ZH075 用 HZ=1000 的 1 ms 举例，时钟 tick 与任务可被调度的最短时长、实时计时器和网卡服务速率量度各异，单 CPU 协议和业务恰各占半没有普遍依据。ZH044 引 200 Gb/s 网卡上 backlog 累计 ACK 优化约 20%，需固定内核、单流和批量。ZH032 的超低时延预算可作不同阶段的分解。REVIEW-084。[ZH075 第 1–4 页](../../extracted/ZH075.md#pdf-第-1-页) · [ZH044 第 3–8 页](../../extracted/ZH044.md#pdf-第-3-页) · [ZH032 第 1–2 页](../../extracted/ZH032.md#pdf-第-1-页)
- **拷贝边界 · UNREVIEWED**：ZH066 图比较临时拷贝、连续环、离散引用与 splice/tee 风格的 fd 间转交。所谓零拷贝是特定 CPU 拷贝被省下，仍有 DMA、内存生命周期和数据可见性。Device Memory TCP 图示载荷直接置设备内存、首部入主机内存，除去 host bounce buffer；多级流水线的稳态速率由慢级决定，单次等待含全流水线，复制独立通道的收益受共用总线和同步约束。PCIe、NVLink 可在每 lane 串行而多 lane 聚合。REVIEW-085。[ZH066 第 1–5 页](../../extracted/ZH066.md#pdf-第-1-页) · [缓冲图](../../extracted/assets/ZH066/p002-01.png) · [DevMem TCP 图](../../extracted/assets/ZH066/p003-01.png) · [并行与流水](../../extracted/assets/ZH066/p004-01.png)
- **并行映射与调度边界 · UNREVIEWED**：ZH041 用两位加法器画空间展开，图中低位进位仍是关键路径。固定窗重组可用位置索引和 valid 位减少堆/树查找；伪代码同拍接收和滑移写入可能冲突，需定义边界、移位或环索引以及迟到策略。ZH057 把单队列多任务与多核多服务台比较，主张独立块按地址直接分发，并保留 per-core 队列、共享锁和集中状态各自调度成本。work-conserving 仅表示有可服务工作不闲置，单凭该性质不能推“平均等待最小、方差最大”。DPDK、XDP、GRO/GSO、io_uring 等作用点不同。REVIEW-085。[ZH041 第 1–5 页](../../extracted/ZH041.md#pdf-第-1-页) · [加法器图](../../extracted/assets/ZH041/p002-01.png) · [ZH057 第 1–3 页](../../extracted/ZH057.md#pdf-第-1-页) · [ZH082 第 1–3 页](../../extracted/ZH082.md#pdf-第-1-页)

## 前置与关联

[缓冲](buffering-layers.md)、[两级多路径队列](multipath-linux-queues.md)、[RNIC 与 PCIe](rnic-state-and-scheduling.md)、MATH-001、MATH-028。
