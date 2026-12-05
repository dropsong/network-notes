# NET-002 多路径发送调度与突发分担

别名：subflow scheduler、到达时间预测、分块与倒序调度。路径管理决定哪些子流可用，调度决定何时将哪些数据交付哪个子流。拥塞窗口与接收窗口的准入及实际发送见 [NET-004](multipath-linux-queues.md)。

## 到达时间、评分与假设

- **启发式 · UNREVIEWED**：对路径 $i$，估计 $\widehat T_i = Q_i/\widehat r_i+\widehat\mathrm{RTT}_i/2$，$Q_i$ 为所调数据之前的本地待发量（字节），$\widehat r_i$ 为估计交付速率（字节每秒）。第一项估计发送队列排空，第二项以半个 RTT 估计单向时间。用作比较键时依赖队列服务近似、同一测量时刻与方向约定。按 $Q_i/\text{pacing rate}_i$ 排序是文中归于某 Linux 实现的另一评分，分母和是否包含半 RTT 均有差异。动态 RTT、ACK 压缩和滞后估计可使预计到达顺序翻转。[ZH060 第 1 页](../../extracted/ZH060.md#pdf-第-1-页) · [ZH076 第 1 页](../../extracted/ZH076.md#pdf-第-1-页) · [ZH103 第 4–5 页](../../extracted/ZH103.md#pdf-第-4-页)
- **评分候选 · UNREVIEWED**：ZH059 以 $P=B/D$ 衡量路径，令 $D=\mathrm{Inflt}/B$ 得 $P=B^2/\mathrm{Inflt}$，用测得的 $B$ 与已知的在途量排序。若 $B$ 为字节每秒，$P$ 为字节每平方秒。$\mathrm{Inflt}/B$ 是排空时标或在特定稳态关联下的时延估计。ZH103 另提出放大接收缓冲配合最大化 $\mathrm{BW}/\mathrm{RTT}$。原文主张的最优性及不同测量口径的可替代性待核。REVIEW-010、REVIEW-012。[ZH059 第 1–2 页](../../extracted/ZH059.md#pdf-第-1-页) · [ZH103 第 4–5 页](../../extracted/ZH103.md#pdf-第-4-页)
- **工程提案 · UNREVIEWED**：ZH060 平时走主路，主路待发量越过阈值时比较主路的 $Q_m/r_m+\mathrm{RTT}_m/2$ 与旁路 $Q_s/r_s+\mathrm{RTT}_s/2$，找近似匹配的旁路分担溢出。旁路为空且速率未知时，以 $\alpha+\mathrm{RTT}_s/2$ 估计，举 DCN 取 $5\,\mu\mathrm{s}$、WAN 取 $5\,\mathrm{ms}$，突发结束后停用旁路。接收端需为重排预留空间。原文未给启停和匹配误差的界，保证时延下降的主张待核。REVIEW-012。[ZH060 第 1–2 页](../../extracted/ZH060.md#pdf-第-1-页)

## 序号空间与并行分工

- **双路径有限数据 · UNREVIEWED**：快路从队首低数据序号向上取，慢路从队尾高数据序号向下取。各路负责自身丢包重传，间距小于阈值 $K=f(\mathrm{RTT})$ 或经验常量时慢路停止，快路补齐空洞。取块的顺序指连接级数据序号，各子流自己的 TCP 序号空间另有规则。对于一个已备好的 $S=4$ GB 文件，在 $X$ 字节处会合，原文以快路的平均速率 $B$ 对比 $S/B$ 与 $X/B$，近似忽略慢路到达尾部的额外耗时；慢路完成时间、数据提前就绪和持续交付的边界需验证。[ZH106 第 2–5 页](../../extracted/ZH106.md#pdf-第-2-页) · [Gap 示意](../../extracted/assets/ZH106/p003-01.png)
- **多路与实现变体 · UNREVIEWED**：ZH103 原图以两个子流一组，从同一块两端发送，示例块长 $2\max\mathrm{RTT}\min\mathrm{BW}$，图中 RTT 和带宽极值每 10 s 更新，组完成后转到尚无组服务的下一块。ZH076 另有固定偏移取数（例如从队首偏移 $30\mathrm{MSS}$ 后连取 $K$ 个、或取一个 BDP）、队尾取数，以及按块编号模 $N$ 静态划分的提议。后者改变共享状态争用方式，吞吐扩展性取决于负载均衡、共享锁和数据就绪。[ZH103 第 3–4 页](../../extracted/ZH103.md#pdf-第-3-页) · [分组示意](../../extracted/assets/ZH103/p003-01.png) · [ZH076 第 3–5 页](../../extracted/ZH076.md#pdf-第-3-页)
- **偏移与测量 · UNREVIEWED**：ZH106 对另一发送方案给出 $\mathrm{seq}=\mathrm{SEQ}_{\mathrm{curr}}+\alpha\mathrm{BDP}_f$、$\alpha=\mathrm{RTT}_s/\mathrm{RTT}_f$，并归于 Linux MPTCP。重发 ACK 到不同路径可比较返回方向的相对时延，发送方向的信息需要收端时间戳等证据。ZH106 从 Swift 借鉴时间戳；评论提到小包双发。不同机制对时钟及逆向路径假设见 REVIEW-012、REVIEW-015。[ZH106 第 3–5 页](../../extracted/ZH106.md#pdf-第-3-页)

## 窗口喷洒、最小 RTT 与主动对齐

- **策略提案 · UNREVIEWED**：ZH047 每次尽量填一个子流窗口，再让其他路径接力；需判断第一条何时不可再发、其他路径的交付时长是否小于在原路继续等待。慢路径丢包重传和应用数据不足会限制收益。ZH062 主张最小平滑 RTT 优先，一条路径排队到失去最小时延优势时轮换，并自述分块适合数据充分的场合。两篇对默认算法与最优性的声称需和 Linux 版本、DL 负载等对照，ZH020 的常时延反向排程是不同的理想模型。REVIEW-015、REVIEW-016。[ZH047 第 1 页](../../extracted/ZH047.md#pdf-第-1-页) · [ZH062 第 1–2 页](../../extracted/ZH062.md#pdf-第-1-页) · [NET-006](multipath-delay-errors.md)
- **主动加入时间偏移 · UNREVIEWED**：ZH046 报告两条 4G RTT 140、110 ms 与一条 5G RTT 30 ms，称在 5G 路引入 80 ms 配置后吞吐可叠加。原文命令写 `qdisc del`，示例代码求最大值处缺赋值；记录其意图即先取各路最大 SRTT，再设定差值 `max_srtt_us - srtt_us`（加未定义随机扰动），用 EDT 即最早发包时刻推迟快路，随后轮询 burst 一个窗口。注意 RTT 差、方向和 EDT 发送延时的时标；软件表示亦可能含缩放。Nagle/RFC 896 是作者借鉴的时间换批量例子。实验口径、常时延与变化量的区分、系统支持见 REVIEW-019。[ZH046 第 1–3 页](../../extracted/ZH046.md#pdf-第-1-页) · [ZH062 第 2 页](../../extracted/ZH062.md#pdf-第-2-页)
- **评论中的重传提议 · UNREVIEWED**：ZH103 第 6 页评论提出把重传优先放到低延迟路径，平时尽量避免不必要的分流。是否影响前缀释放和重传竞争需按工作负载比较。[ZH103 第 6 页](../../extracted/ZH103.md#pdf-第-6-页)

## 前置与关联

[聚合目标](multipath-aggregation.md)、[重排与 HoL](multipath-reassembly.md)、[主机两级队列](multipath-linux-queues.md)、MATH-001。到达排序、数据序号分区及耦合窗口分别描述调度时序、数据分工和共享瓶颈策略。
