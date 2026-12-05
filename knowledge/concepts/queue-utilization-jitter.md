# NET-011 M/M/1 时延、利用率与去抖缓冲的边界

别名：带宽-时延-抖动不可能三角、排队驻留时间、播放时标缓冲。

## 排队模型

- **假设与结论 · UNREVIEWED**：ZH023 使用泊松到达率 $\lambda$、指数服务率 $\mu$（事件每秒）、单服务台与 $0\le\rho=\lambda/\mu<1$。在稳态 FCFS 的无限缓冲 M/M/1，令系统驻留时间为 $T$，含等待和服务，文中写 $T\sim\mathrm{Exp}(\mu(1-\rho))$，因此 $m=\mathbb E[T]=\sigma_T=1/[\mu(1-\rho)]$。应用时将统计分布与期望分开，$\rho\to1$ 的发散以固定 $\mu$ 为前提。[ZH023 第 1 页](../../extracted/ZH023.md#pdf-第-1-页)
- **额外假设 · UNREVIEWED**：原文人为定义输出抖动 $J=(\sigma_T-B)^+$，$B\ge0$ 是去抖缓冲的时间预算，加在 $D=m+B$。据 $J$ 的上限，最小 $B=(m-J)^+$，得 $D_{\min}=m+(m-J)^+$。这是模型假设，抖动标准差、迟到包概率、播放策略和字节容量之间仍需明确映射。固定去抖时延无法从统计上消除具有无界支撑的尾部。p002-01、p002-07 的逗号和分号按函数分隔符理解。[ZH023 第 1–2 页](../../extracted/ZH023.md#pdf-第-1-页) · [分段原式](../../extracted/assets/ZH023/p002-07.png)
- **矛盾与可行域 · UNREVIEWED**：原页 p002-10 写 $D=2/[\mu(1-\rho)-J]$，把速率与时间相减，后续 p002-18、p002-26、p002-35 则用 $2/[\mu(1-\rho)]-J$，与前述正部函数在 $m>J$ 的分支一致。固定 $D_{\max},J_{\max}$ 时需同时满足 $m\le D_{\max}$ 和 $2m\le D_{\max}+J_{\max}$，右侧不足时即使 $\rho=0$ 也不可行。原文末页给 $\rho\le1-2/[\mu(D_{\max}+J_{\max})]$，是其中一个约束；正文在 $\rho\to1$ 固定低 $D$ 推 $J\to\infty$ 跳过了 $B\ge0$ 的可行边界。模型外的典型区分是高比特容量与高利用率。REVIEW-002、REVIEW-021。[ZH023 第 2–3 页](../../extracted/ZH023.md#pdf-第-2-页) · [排版有误的原式](../../extracted/assets/ZH023/p002-10.png) · [利用率原式](../../extracted/assets/ZH023/p003-02.png)

## 一般服务、非泊松到达和时延矩

- **M/G/1 模型 · UNREVIEWED**：取 $\lambda=a$、$\mathbb E S=1/x$、$b=\mathrm{Var}(S)$、$\rho=a/x$。FCFS 稳态平均等待原式 $W_q=\lambda\mathbb E[S^2]/[2(1-\rho)]$，代入 $\mathbb E[S^2]=b+x^{-2}$ 化为 $a(bx^2+1)/[2x(x-a)]$，要求 $x>a$ 与二阶矩有限。原页 p001-14 写 $x+a$ 及 $x<a$，均与原式冲突。固定 $a,x$ 得 $\partial_b W_q=ax/[2(x-a)]$，其随 $x$ 的导数为 $-a^2/[2(x-a)^2]$。对 $b$ 的弹性是 $bx^2/(bx^2+1)$，可与绝对变化率区分。$\lambda=\mu$ 的例子没有有限稳态均值，$\lambda=1,\mu=10,b=2$ 时 $W_q=201/180$ 秒。REVIEW-052。[ZH009 第 1 页](../../extracted/ZH009.md#pdf-第-1-页) · [冲突原式](../../extracted/assets/ZH009/p001-14.png)
- **GI/G/1 近似 · UNREVIEWED**：到达间隔和服务时长的变异系数为 $C_a,C_s$。Kingman 形式为 $W_q\approx \rho\,\mathbb E[S](C_a^2+C_s^2)/[2(1-\rho)]$。在泊松 M/G/1 时，$C_a=1$，$\mathbb E S^2=(1+C_s^2)(\mathbb E S)^2$，可与 P–K 式对齐。ZH034 第 2 页的简式去掉服务变异，需补充确定服务等条件。叠加降低 $C_a$ 的论点需要固定总负载、比较相同服务且验证到达尺度。REVIEW-049、REVIEW-052。[ZH009 第 2–3 页](../../extracted/ZH009.md#pdf-第-2-页) · [ZH034 第 2 页](../../extracted/ZH034.md#pdf-第-2-页)
- **时延矩与测量 · UNREVIEWED**：$\mu_k=\mathbb E[(D-\mathbb E D)^k]$，若 $\sigma_D>0$ 则标准化为 $\mu_k/\sigma_D^k$。$\mu_1=0$，标准化二阶矩为 1，高奇数阶保留偏离方向，高偶数阶放大大的无量纲偏离，矩存在性需单独检查。P99 是分位数。端到端时延分段后，均值可相加，标准差与分位数通常不具可加性。各段共享负载还会引入协方差。使用 EWMA、最小时延估计及头尾对照时固定观察区间。ZH032 以 $100\,\mu\mathrm s$ 的预算比较 OS 调度、拷贝、内存和中断，旁路的必要性与 TCP 最优属作者观点。REVIEW-052。[ZH031 第 2–4 页](../../extracted/ZH031.md#pdf-第-2-页) · [ZH032 第 1–2 页](../../extracted/ZH032.md#pdf-第-1-页)

## 前置与关联

[时延度量](transport-metrics.md)、[缓冲位置](buffering-layers.md)、[随机预测下的重排缓冲](multipath-delay-errors.md)、MATH-005、MATH-009。
