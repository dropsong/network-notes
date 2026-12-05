# NET-029 流量聚合极限与统计复用缓冲

别名：稀疏叠加、泊松极限、均方集中、平方根缓冲。

## 固定总强度与固定单源强度

- **模型与推导 · UNREVIEWED**：对长为 $\Delta t$ 的窗口，设 $n$ 个独立源各至多贡献一个事件，概率为 $p_n=\lambda\Delta t/n$，$\lambda$ 是固定总强度。令 $m=\lambda\Delta t$，计数为 $\mathrm{Binomial}(n,m/n)$。给定 $k$，组合项乘 $(m/n)^k$ 化为 $(m^k/k!)\prod_{j=0}^{k-1}(1-j/n)$，未发生项 $(1-m/n)^{n-k}\to e^{-m}$，得到泊松边际。若每源可贡献多个包，需要累计多包概率可忽略，且无支配分量。过程层面的独立增量和指数间隔还需要处理跨窗口依赖。间隔样本的变异系数接近 1 只能作为诊断。REVIEW-049。[ZH034 第 1–2 页](../../extracted/ZH034.md#pdf-第-1-页) · [ZH009 第 2–3 页](../../extracted/ZH009.md#pdf-第-2-页)
- **推导 · UNREVIEWED**：固定总强度的另一例是独立 $X_i$ 等概率取 $1/n,2/n$。$\mathbb E X_i=3/(2n)$，$\mathrm{Var}(X_i)=(1+4)/(2n^2)-9/(4n^2)=1/(4n^2)$，故 $\mathbb E S_n=3/2$，$\mathrm{Var}(S_n)=1/(4n)$，标准差 $1/(2\sqrt n)$。p003-01 页图有系数 4，文字提取漏出该系数。这里叠加缩放后的变量，计数泊松极限可有非零极限方差。[ZH034 第 3 页](../../extracted/ZH034.md#pdf-第-3-页) · [单源方差原式](../../extracted/assets/ZH034/p003-01.png)
- **模型差异 · UNREVIEWED**：若每源的均值 $\mu_X$ 和方差 $\sigma_X^2$ 固定，独立同分布且方差有限时 $\mathbb E S_n=n\mu_X$、$\mathrm{Var}(S_n)=n\sigma_X^2$。和的标准差增为 $\sqrt n\,\sigma_X$，平均的标准差缩为 $\sigma_X/\sqrt n$。中心极限定理用 $(S_n-n\mu_X)/(\sigma_X\sqrt n)$。相关情形加 $2\sum_{i<j}\mathrm{Cov}(X_i,X_j)$。共享瓶颈、同步降窗与同步负载改变该项。[ZH034 第 3–4 页](../../extracted/ZH034.md#pdf-第-3-页) · [ZH063 第 1 页](../../extracted/ZH063.md#pdf-第-1-页)
- **排队边界 · UNREVIEWED**：离散队列 $Q_{k+1}=(Q_k+A_k-S_k)^+$ 表达时段净输入，$A_k,S_k$ 用相同的包数或字节数单位。ZH034 将 $\delta=\mathbb E A-\mathbb E S<0$ 联系到 $\rho<1$。平稳反射模型还需相应的输入条件，存在稳态与稳态均值有限是两个问题。第 2 页的时延近似落掉服务变异项，见 NET-011。REVIEW-049。[ZH034 第 2、4 页](../../extracted/ZH034.md#pdf-第-2-页)

## 独立窗口模型与缓冲尺度

- **简化模型 · UNREVIEWED**：设 $n$ 条近似独立的窗口均匀落于 $[B/n,2B/n]$，$B$ 为 BDP。单窗均值 $3B/(2n)$、方差 $B^2/(12n^2)$，合计均值 $3B/2$、方差 $B^2/(12n)$、标准差 $B/\sqrt{12n}$。用正态近似选上下各 $3\sigma$ 的分位点，使低侧在 $B$ 处，高侧位于 $B+\text{buffer}$，得 $\text{buffer}\approx6\sigma$。这是对图中平移均值和阈值的整理，依赖独立性、尺度和尾概率目标。跨时刻溢出需另建模。REVIEW-050。[ZH053 第 1–3 页](../../extracted/ZH053.md#pdf-第-1-页) · [容量选取图](../../extracted/assets/ZH053/p003-01.png)
- **模型对照 · UNREVIEWED**：单 Reno 锯齿在峰值 $B+\text{buffer}$ 时减半，半窗不低于 $B$ 的条件给出 $\text{buffer}\ge B$。ZH064 另列 $2\,\mathrm{BDP}$ 和 $\mathrm{BDP}/\sqrt n$，应用需识别单流、同步流、错峰窗口、满载及排队目标。ZH065 以多个异步涨缩的气球解释聚合更稳，相关性仍决定降幅。[ZH053 第 1–2 页](../../extracted/ZH053.md#pdf-第-1-页) · [ZH064 第 2 页](../../extracted/ZH064.md#pdf-第-2-页) · [ZH065 第 2 页](../../extracted/ZH065.md#pdf-第-2-页)

## 前置与关联

[缓冲位置](buffering-layers.md)、[排队与抖动](queue-utilization-jitter.md)、[流量长程依赖](long-range-traffic.md)、MATH-003、MATH-009、MATH-018。
