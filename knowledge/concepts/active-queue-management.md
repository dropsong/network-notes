# NET-028 主动队列管理、ECN 与分流信号

别名：AQM、RED、CoDel、FQ-CoDel、DCTCP 标记比例、出队判定、incast。端到端信号与逐跳暂停的用途见 [NET-015](flow-control-scopes.md)。

- **RED 模型 · UNREVIEWED**：ZH013 设 $q_{avg}\leftarrow(1-\beta)q_{avg}+\beta q_{inst}$，低于 Min 不丢，Min–Max 在 0 到 $P$ 间线性增，超过 Max 原文即 1。若基础概率 $p$ 在包间不变，固定 Bernoulli 的离散丢包间隔为几何分布，稀疏下可近似指数连续间隔。原文以 $p_{actual}=p/(1-\mathrm{count}\,p)$ 用最近丢弃后的计数摊平标记，需带阈值、截断与计数重置使用。队列变长、早发反馈导致慢下来是方向性描述，不能由规则单独保证平均排队退到 Min 下或全网公平。[ZH013 第 2 页](../../extracted/ZH013.md#pdf-第-2-页)
- **CoDel · UNREVIEWED**：原文以驻留时延持续超目标为触发，列 5 ms，并写下一间隔 $I=5\mathrm{ms}/\sqrt{\mathrm{count}}$，从 Reno 的 $W\propto p^{-1/2}$、每时间内增多的丢弃推测线性反馈。目标时延、观测 interval 与相邻丢弃的控制间隔为三项，原式可能误用目标作间隔分子。$p$（每包）不能仅由 count（累积丢量）得出，反馈较慢/较快时 drop count 的含义也变。原文引 *Controlling Queue Delay*，后续按规范和实现核对。REVIEW-045。[ZH013 第 2–3 页](../../extracted/ZH013.md#pdf-第-2-页)
- **流分桶与出队提案 · UNREVIEWED**：ZH112 先以 FQ-CoDel 入队过限对最长桶处理为基线，改为多个超过阈值的桶按长度分担。更进一步用全局 FIFO 与两张五元组哈希表交替换种子，出队时短桶直过（例长度小于 2），过长直接丢（例大于 4），中间按桶占比概率；例中 11 包超额 5 包，实时重算可减少一次删完导致队列排名反转后误丢中流。图把 $\sum_i n_i^2/N$ 与待丢数量关联，分别按桶概率及整批删的口径需核算。正文的自适应因子 $a=(\max-\min)(\mathrm{mid}-\mathrm{avg})\mathrm{avg}$ 用于调概率和 limit，希望辨别同向增长的 incast；若 mid 低于 avg，$a$ 可负，概率/阈值还需定标、定义 mid 和处理哈希冲突。必要丢包时集中某桶避免同步重传是待测提议。REVIEW-045。[ZH112 第 1–3 页](../../extracted/ZH112.md#pdf-第-1-页) · [出队结构](../../extracted/assets/ZH112/p002-01.png) · [批大小反例](../../extracted/assets/ZH112/p003-01.png)
- **DCTCP 的标记信号和仿真 · UNREVIEWED**：ZH092 用 $W\leftarrow W(1-\alpha/2)$ 与固定比例 Reno/CUBIC 对照，$\alpha$ 估标记比例。其简化仿真把外生输入 $y(t)$ 当标记，$y\le0$ 则两模型 $\dot W=1$，$y>0$ 则分别 $\dot W=-0.5yW$、$\dot W=-\beta W$，Euler 取 500 点遍历 0–50，输入为双余弦、稀疏或密集均匀抽取，比较窗损失。这里的 $y$ 允许负值且只在正时响应，它并非真实网络的测得丢包概率；连续减速也与每个响应窗口一次乘减有别。ECN 的标记部署、估计窗口、丢包处理和普通 TCP 共存分条件核对。REVIEW-046。[ZH092 第 1–3 页](../../extracted/ZH092.md#pdf-第-1-页)
- **方向性流体模型 · UNREVIEWED**：ZH013 按每 RTT 加 1，按每秒 $pW/R$ 个事件各减 $W/2$，给 $\dot W=1/R-pW^2/(2R)$。假设 $N$ 条等窗流且 $p\approx k(NW/R-C)$，代入得三次量级的即时反向作用，概率需截到 $[0,1]$。$p$ 与队列的动态、反馈延迟及标记/丢包粒度都未在这个替代式中证明。见 [NET-021](aimd-window-process.md)。[ZH013 第 1–2 页](../../extracted/ZH013.md#pdf-第-1-页)

## 前置与关联

[NET-010 缓冲与反馈](buffering-layers.md)、[NET-024 延迟稳定](feedback-stability.md)、MATH-009、MATH-011、MATH-014。
