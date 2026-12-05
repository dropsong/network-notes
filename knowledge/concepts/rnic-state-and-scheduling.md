# NET-041 RNIC 连接状态、PCIe 与发送队列调度

别名：SRNIC、QPC、WQE、SQ、EMUX、RC/DC、片上缓存。

- **连接和实测图 · UNREVIEWED**：RC 常在请求者维持指向对端的 QP，图例每节点 $p$ 进程、联系人 $n$ 节点，计 $np$ 个 RC QP 或约 $p$ 个可复用的 DC initiator 作对照。实际可能为并发目标保留多个 DCI。SRNIC 图在 128 至 10K QP 区间约 97 Gb/s，所对照 CX-5/CX-6 在连接数增大后降至约 50–55 Gb/s。图示 64 字节用时约 3.3 µs、CPU 开销约 5%，另在损失率递增及 16–4096 节点比较 goodput、slowdown 和 FCT。实机与规模模拟的输入及比较定义需见原论文。第 9 页关联 QPC cache miss 和额外 PCIe 读取。REVIEW-065。[ZH004 第 6–9 页](../../extracted/ZH004.md#pdf-第-6-页) · [RC/DC](../../extracted/assets/ZH004/p006-03.png) · [QP 规模](../../extracted/assets/ZH004/p008-01.png) · [性能与 CPU](../../extracted/assets/ZH004/p008-02.png) · [网络规模](../../extracted/assets/ZH004/p008-03.png)
- **调度和批量 · UNREVIEWED**：EMUX 从 doorbell、拥塞控制 credit 及 dequeue 更新 QPC。SQ 有 WQE 才 active，有 credit 且 active 才成为 ready；轮询调度后仍 ready 才重新入队。DMA 取至多 $n$ 个 WQE 和 $\min(\mathrm{burst\_size},\mathrm{credit})$ 字节。未用 WQE 下轮可重新拉取，避免为每个 SQ 常驻缓存，仍需流水线内临时 WQE 缓存。例取约 $1\,\mu s$ PCIe 往返、$n=8$，上界尺度 8 Mreq/s，burst 约一 PCIe BDP（原文写 16kb，结合上下文核实是字节还是位）。小 burst 粒度细，有利于降低相邻任务等待，大 burst 更易提高 PCIe 利用率。REVIEW-065。[ZH004 第 9–10 页](../../extracted/ZH004.md#pdf-第-9-页) · [EMUX 框图](../../extracted/assets/ZH004/p010-01.png)
- **状态规模算例 · UNREVIEWED**：100 Gb/s、40 µs 对应 $4\times10^6$ bit 即 $0.5$ MB，若每包约 1000 B 则约 500 个位置。每 QP 五份 500 位位图，10,000 QP 约 3.125 MB；每 QP 约 0.5 MB 重排缓冲，全体约 5 GB；每 QP 500 个 24 B 的未完成记录，全体 120 MB（114.4 MiB）。口径会随 MTU、索引对齐和工作集变化。优化把有序 ePSN/lACK 留片上，少量乱序的位图交给主机，利用目标缓冲原地 DDP，或将 PSN、MSN、偏移等可回显的元数据写在包头以减小索引表。Read Response 首部信息、切回有序路径时的状态同步及读写授权需独立验证。REVIEW-065。[ZH004 第 10–12 页](../../extracted/ZH004.md#pdf-第-10-页)

## 前置与关联

[分块放置](block-multipath-transport.md)、[在途及 BDP](transport-metrics.md)、[RDMA 有损恢复](rdma-loss-recovery.md)、MATH-001。
