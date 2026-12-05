# NET-008 分块多路径与交付控制

别名：按窗口喷洒、window-based spray、定址接收、ring buffer 版本位、传输与控制分离。

## 数据组织与控制

- **机制提案 · UNREVIEWED**：将发送窗口或文件映射为互不重叠的 `base + len` 块，每路传一块或一组块，收端按 offset 直放预留槽位，同时保留一项控制任务扫描空洞、确认/否认并触发重传。原图以块地址除块尺寸选 socket，读写用全局版本和槽位版本防越过未准备数据；另一图用四元组哈希分 ring，分别维护版本，收端在 ring 间轮询。ZH064 的变体按 `base` 与包索引在固定窗口直接寻址，示例可同时填充 $a$ 与 $a+\mathrm{win}$。这些方案与 [NET-002](multipath-scheduling.md) 的块内两端调度分别处理放置地址和数据准备顺序。[ZH068 第 1–4 页](../../extracted/ZH068.md#pdf-第-1-页) · [块与版本](../../extracted/assets/ZH068/p003-01.png) · [多个 ring](../../extracted/assets/ZH068/p004-02.png) · [固定窗口索引](../../extracted/assets/ZH064/p003-01.png)
- **交付语义 · UNREVIEWED**：ZH068 区分远程交互式即时数据的严格前缀交付、文件的最终完整拼接、流媒体的准序/限时交付。提案包括按需 ACK/NACK、用 `base + len` 重发缺块、配置等待间隔及以 padding 跳过允许丢失的缺块。示意头区分原块和承担重传的块 ID、偏移与长度，以及应答、请求 NACK 和可忽略块位图。TCP socket 或 UDP socket 上需提供的控制量不同。原文以低时延时的冗余首到、文件上传聚合、视频准序与 FEC 说明可以组合策略。[ZH068 第 1–3 页](../../extracted/ZH068.md#pdf-第-1-页)
- **工程条件 · UNREVIEWED**：固定槽位需要事先组织内存、处理窗口推进与并发发布。原文讨论 RDMA 内存注册、内存碎片、部分写入和消息边界等实施条件。ZH064 提议数据面可改用 UDP/IP 载运、主机多核是另一并行维度，强调 flowlet 与逐包喷洒的粒度差异。评论提出切路后的 ECN 标记如何归因，作者建议以固定观测窗，总量除固定时间得聚合 rate，再减少向拥塞路径调度。不同源对端到端 rate control 与自适应路由兼容性的结论待核。[ZH068 第 2–4 页](../../extracted/ZH068.md#pdf-第-2-页) · [ZH064 第 3–4 页](../../extracted/ZH064.md#pdf-第-3-页)

## 模型及复杂度

- **计算模型 · UNREVIEWED**：ZH068 设 $n$ 个停等包、RTT 为单位，单路用时 $n$，$n$ 路理想并行发时用 1，再把链表顺序插入的最坏 $O(n)$ 每包合为 $O(n^2)$。定址只计一次定位则为 $O(1)$；累计处理、查洞、重复包与核间同步应另计。原文以 $n>20000$ 字节估计拷贝比串行插排便宜，比较对象是约 $n/1500$ 个链表节点和 $n$ 字节拷贝，并给 $[(nW-(n/m)W+\alpha(\mathrm{jitter}))\mathrm{RTT}]$ 为并行节省时长，$W$ 与各量口径待确认。[ZH068 第 1、4 页](../../extracted/ZH068.md#pdf-第-1-页) · [时间原式](../../extracted/assets/ZH068/p004-04.png)
- **窗口喷洒 · UNREVIEWED**：待发队列按四元组散列；每次给某子流放入该路窗口 $\mathrm{Wnd}[j]$ 的包数，轮转其他子流。每个子流队列内整理，跨子流归并后以版本检查交付。原文以 $\mathrm{RTT}_{slowest}W_{slowest}<\mathrm{RTT}_{fastest}\sum_{i=0}^{m}W_i$ 作为表面的聚合条件，再指出供给不足和异构填充是限制。正文把 $O(mn)<O(n^2/m)$ 作比较，图记录往 `queue[i][j]` 投递 $O(1)$，到 `queue[i]` 归并 $O(mn\log m)\approx O(mn)$。需统一 $n$ 是总包数还是每路包数，$m$ 是路数还是队列数，并指定插排和归并结构。$\log m$ 的省略适用于固定路数或另有代价上界。REVIEW-018。[ZH068 第 4–6 页](../../extracted/ZH068.md#pdf-第-4-页) · [窗口队列图](../../extracted/assets/ZH068/p005-01.png)
- **主机并行视角 · UNREVIEWED**：ZH064 用 Amdahl $S(N)=1/[(1-P)+P/N]$ 解释固定工作量中串行部分约束加速；$P$ 为可并行占比，公式假设可并行部分理想分摊且无新增同步开销。将主机与交换能力差、链路并行、缓冲和 pacing 演化联系起来，是作者的技术史解释。第 2 页提出单流 $2\mathrm{BDP}$ 与多流 $\mathrm{BDP}/\sqrt n$ 的缓冲经验，按缓冲批次复核减窗、同步和度量口径。[ZH064 第 1–2 页](../../extracted/ZH064.md#pdf-第-1-页) · [Amdahl 原图](../../extracted/assets/ZH064/p001-01.png)

## 前置与关联

[调度与路径分工](multipath-scheduling.md)、[按序交付](multipath-reassembly.md)、[主机队列](multipath-linux-queues.md)、MATH-008（算法复杂度、并行加速与数据结构）。
