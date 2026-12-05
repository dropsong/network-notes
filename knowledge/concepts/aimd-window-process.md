# NET-021 AIMD 窗口随机过程、平方根律与稳态尾

别名：Reno 平方根律、随机丢包与窗口锯齿、窗口马尔可夫链、流体近似。共同信号下的确定性公平见 [NET-020](aimd-fairness.md)。

## 速率与丢包粒度

- **稳态近似 · UNREVIEWED**：ZH001 引 $\mathbb E W\propto p^{-1/2}$ 与吞吐 $\lambda=\mathbb E W/R$，$R$ 在模型里固定。ZH040 写每 RTT 加 $\alpha$ 包、丢失后扣除比例 $\beta$ 的锯齿下 $W\propto\sqrt{\alpha(2-\beta)/(2\beta p)}$，据此与 Reno 的 $\alpha=1,\beta=1/2$ 比较。此处 $p$ 与每轮的丢失概率不能默认相同。均匀锯齿在一次减窗至下次减窗间的时间和包数分别随峰值窗口的一次和二次量级变化；稳定损失间隔、单一 loss event、不频繁 RTO、固定包长及 RTT 是使用近似的边界。按包与按 RTT 采样近似见 NET-019。REVIEW-035。[ZH001 第 1–2 页](../../extracted/ZH001.md#pdf-第-1-页) · [ZH040 第 3 页](../../extracted/ZH040.md#pdf-第-3-页) · [ZH030 第 3 页](../../extracted/ZH030.md#pdf-第-3-页)
- **连续平衡 · UNREVIEWED**：ZH114、ZH125 使用 $\dot W=(1-p)a/W-pbW$，于是 $W^2=a(1-p)/(bp)$，小 $p$ 时恢复平方根形式。该式的时间尺度与 $a,b$ 单位必须随更新计价解释。若每个时间单位的 ACK/损失事件数随发送速率 $W/R$ 变化，还要说明是否已合并到系数。它给平衡点，不能直接替代随机窗口期望或 Reno 超时恢复。[ZH114 第 1 页](../../extracted/ZH114.md#pdf-第-1-页) · [ZH125 第 1 页](../../extracted/ZH125.md#pdf-第-1-页)

## 马尔可夫链与尾部

- **离散推导与原缺项 · UNREVIEWED**：ZH001 以 $W_{n+1}=W_n+1$（概率 $1-p$）或 $\beta W_n$（概率 $p$）为模型，称稳态大窗口 $x$ 只由 $x-1$ 入流，递推 $P(x)=(1-p)P(x-1)$，推出 $P(x)=P(0)e^{-[-\ln(1-p)]x}$，据此称轻尾与所有矩存在。若 $x/\beta$ 或向下舍入后对应的状态可达，则也有从较大窗的乘减入流；不写该项只能作为近似，需要给出尾界或省略项的证明。有限窗口有界时尾部在上限外是零，平稳和唯一性还要交代状态闭合、边沿及转移规则。若 $p$ 是每包概率，窗口中至少一包损失的概率也随窗长变化。REVIEW-035。[ZH001 第 1–4 页](../../extracted/ZH001.md#pdf-第-1-页)
- **连续尾近似 · UNREVIEWED**：原文令连续加性速度为 $\alpha$，形式上把 $p$ 当单位时间的丢包率，保留穿过 $w$ 的增长和丢失导致流出，写 $\alpha\bar F'(w)=-p\bar F(w)$，得 $\bar F(w)=Ce^{-pw/\alpha}$、$f=-\bar F'$。若状态乘减仍可能留在阈值以上，从 $W>w/\beta$ 跳至 $\beta W>w$ 并未出集合，因此该项需说明。稳态概率分布固定只能说明存在的矩随时间不变，不能由均值固定推出方差存在或尾指数。帕累托输入、损失过程的 LRD、应用数据短缺与 BBR 极值估计是不同随机量。原文的 $T^{2H-1}$、$\mathbb E Q\approx\mathbb EW/2$ 及广泛“免疫”声称均留 REVIEW-035。[ZH001 第 1–4 页](../../extracted/ZH001.md#pdf-第-1-页)

## 一次损失周期的计数与 Scalable TCP

- **Reno 型锯齿 · UNREVIEWED**：ZH071 明列固定 $R$、每 RTT 加 1、每周期单次减半，一轮的平均窗 $3W_{max}/4$，恢复窗需要约 $W_{max}/2$ 轮，故该周期 $N\approx3W_{max}^2/8$、$p\approx1/N$，平均率 $3W_{max}/(4R)$，得 $T\approx \sqrt{3/(2p)}/R$（包每秒）。$N$ 是一周期发出的数据，通常不是 BDP。ZH084 以每轮加 $a$、扣比例 $b$ 推广，采用 $bW/a+1$ 次端点采样，p003-02 原图的三角面积项用 $(1-b)W$ 作高度，紧接的 $P=2a/[b(2-b)W^2+a(2-b)W]$ 则等价于使用正确线性锯齿高度 $bW$。忽略一次项得峰 $\sqrt{2a/[b(2-b)p]}$，平均窗乘 $(2-b)/2$ 对齐得到 $T=R^{-1}\sqrt{a(2-b)/(2bp)}$。REVIEW-047。[ZH071 第 3–5 页](../../extracted/ZH071.md#pdf-第-3-页) · [ZH084 第 2–4 页](../../extracted/ZH084.md#pdf-第-2-页) · [周期面积原式](../../extracted/assets/ZH084/p003-02.png)
- **Scalable TCP · UNREVIEWED**：ZH079 引 `tcp_scalable.c` 用 ACK 步加 $0.01$、每拥塞事件扣 $0.125W$。一轮约 $W$ 个 ACK 时，轮尺度可近似变为 $W\leftarrow(1+a)W$，故从减窗后的 $W_{min}$ 回原值并重损失满足 $W_{min}(1+a)^t(1-b)=W_{min}$，$t=-\ln(1-b)/\ln(1+a)$ 是轮数，墙钟周期约 $tR$。原以 $t(1-b/2)W$ 的梯形近似锯齿包数，反解 $W\approx a/(bp)$，双对数斜率约 $-1$；对于几何增长精确求和需用等比面积，原图最后又错写为 $0.08p$。Reno 每 ACK $1/R$ 的写法也混用时标。比较 10/20/50/100 RTT 情形的仿真记录着较高 BDP 的优势和较小规模时的对照，不能推出 RTT 无关的公平性。REVIEW-047。[ZH079 第 1–5 页](../../extracted/ZH079.md#pdf-第-1-页) · [原化简式](../../extracted/assets/ZH079/p004-02.png)

## 经验幂律与观测边界

- **近似和经验拟合 · UNREVIEWED**：ZH065 用每包计价给增窗约 $1/W$、平均减量约 $\beta Wp$，平衡得 $W\asymp(\beta p)^{-1/2}$。一般式 $T=\gamma p^{-\alpha}/\mathrm{RTprop}$ 把按 RTT 计时与 RTprop 近似放在一起，两者在积压时不同。TUN/TAP 的约 40 MB 环、MSS 粒度丢弃及约 490 Mb/s 观测给实验背景。CUBIC 拟合 $T\approx1.05\,\mathrm{MSS}\,p^{-0.75}/\mathrm{RTT}$ 与 ZH067 的 $T=\alpha p^{-r}$ 不能直接外推。Shannon 形式 $B\log_2(1+1/p)$ 里的 $p$ 是噪信比的类比，在途量除以吞吐给 RTT 也要匹配同一稳态和边界。REVIEW-056。[ZH065 第 1–4 页](../../extracted/ZH065.md#pdf-第-1-页) · [ZH067 第 2 页](../../extracted/ZH067.md#pdf-第-2-页)

## 前置与关联

[NET-010 排队位置](buffering-layers.md)、[NET-020 同步公平](aimd-fairness.md)、MATH-003、MATH-014、MATH-015。原文提及 DCQCN 与 TIMELY，后续按 RDMA 实现核对各自事件和控制变量。[ZH001 第 4 页](../../extracted/ZH001.md#pdf-第-4-页)
