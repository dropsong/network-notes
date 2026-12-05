# NET-023 吞吐时延比触发、在途控制与 PID 变体

别名：ICC、tcp_ccr、inflight 守恒、$E_{\rm best}$、膝点与崖点。作者把同一个“效能”指标用于不同控制器，各自的时序、状态和性状需分开。

- **ICC 事件规则 · UNREVIEWED**：每 RTT 以 ACK 确认的新数据除观测周期得 throughput，再取 $I=\mathrm{throughput}/\mathrm{RTT}$。初始化 $I_{\max}$；下降超过迟滞 5% 时把 cwnd 乘 $0.85$、清空峰值，下轮建立新基准；其余时期每轮加 1 包并更新峰。目标是以时延/吞吐膝点替代缓冲溢出。原文认为各流同刻过膝且减窗导致公平，图展示流加入退出及 Reno 共存；图上共存期有明显周期大积压，Reno 退出后变浅。原文同时说一个 RTT 过量 $N\alpha$ 和峰值不随 $N$ 增长；除非指定缩放及采样群体，不能由前者得到后者。REVIEW-037。[ZH016 第 1–2 页](../../extracted/ZH016.md#pdf-第-1-页) · [共存图](../../extracted/assets/ZH016/p002-03.png)
- **固定对手下的单流极值 · UNREVIEWED**：瓶颈速率 $b$、自己队列份额 $x$、对手队列量 $q>0$。假设按队内占比分配带宽，带宽 $bx/(x+q)$、等待 $(x+q)/b$，原文得 $E=b^2x/(x+q)^2$。一阶导 $b^2(q-x)/(x+q)^3$，故 $x=q$ 为固定对手的峰，峰值 $b^2/(4q)$。原图误写峰值为 $b^2/4$ 且二阶导不符。加入传播时延 $R$ 后 $E=b^2x/[(x+q)(x+q+bR)]$，内点解 $x^2=q(q+bR)$；该局部竞价量不能证明双方动态达到共同均衡。ZH111 的压水井类比使用 $a x/(x+b)^2$，常因子可不改变同一静态目标的极值位置。REVIEW-037、REVIEW-023。[ZH096 第 2–3 页](../../extracted/ZH096.md#pdf-第-2-页) · [原推导图](../../extracted/assets/ZH096/p002-04.png) · [ZH111 第 4–5 页](../../extracted/ZH111.md#pdf-第-4-页)
- **在途控制与观测 · UNREVIEWED**：ZH096 在一个窗口找最大 $\mathrm{bw}/\mathrm{RTT}$ 当时的 $b$，另一个窗口找 $R_{\min}$，设在途目标 $bR_{\min}+\beta R_{\min}/(R^p\mathrm{bw})$，以第二项压制积压；要给 $\beta$ 量纲才能使两项均为数据量，且 $R_{\min}$ 与 $R$ 对控制的微分方向需要闭环关系。ZH111 以 tcptrace 解释把 pacing 设为当前交付率时可能漏掉可用带宽，又提议分摊探测量，以最优带宽乘基准 RTT 和受限余量约束 inflight。第 2 页写持续 4/5 gain，第 3 页写持续大于 1（例 5/4），两处原说法均保留。ZH091 的三相图的余量线为 $x+y=CR+2I$。[ZH096 第 1–3 页](../../extracted/ZH096.md#pdf-第-1-页) · [ZH111 第 1–5 页](../../extracted/ZH111.md#pdf-第-1-页) · [ZH091 第 1 页](../../extracted/ZH091.md#pdf-第-1-页)
- **PID 变体 · UNREVIEWED**：连续式 $C=K_p e+K_i\int e+K_d\dot e$；原离散式为 $C_i=K_p e_i+K_i\sum_{j=0}^i e_j+K_d(e_i-e_{i-1})$，作者把微分采样间隔并入增益，积分项也需交代时标。用相隔约一个最小 RTT 的 $E$ 样本差作 $e_i$，以 $\Delta\mathrm{cwnd}=K_r C_i$ 调窗。可选每若干 SRTT 以 1.25 倍在途 probe，$E$ 涨则继续否则回退，提到 BBR Startup、积分窗口及调 $K_d$。误差是时间差而非与已知目标的偏差，需要控制自身探测方向、噪声和外来竞争。CUBIC、Vegas、BBRv3 共存及 DCN 时标是提案的待测范围，评论列 RoCC、RCC、IDCC。[ZH121 第 1–3 页](../../extracted/ZH121.md#pdf-第-1-页)

## 前置与关联

[NET-012 缓冲效益](buffer-utility-models.md)、[NET-016 Power](power-metric.md)、[NET-024 动态稳定](feedback-stability.md)、MATH-010、MATH-016。
