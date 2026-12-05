# NET-017 Power 最优驻留量与排队拓扑

别名：keep the pipe just full、BDP 对照、最优在途/系统人数、ZAP。$\bar N^*$ 表示在系统内的时间平均人数在 Power 最优点的值，包括服务与排队；如区分排队人数 $L_q$，单服务台稳态 $\bar N=L_q+\rho$。[NET-016 Power 定义](power-metric.md)。

## 确定性模型与有限群体

- **开系统 · UNREVIEWED**：D/D/1 零初始积压，到达间隔 $1/\lambda$ 不小于服务时长 $1/\mu$ 时无等待，$T=1/\mu$，折角在 $\rho=1$ 得 $\bar N^*=\mathrm{BDP}=1$。D/D/K 等速时把各到达依次分给空闲服务台，满容量 $K\mu$ 下 $T=1/\mu$、$\bar N^*=K$。异速并联以每台自己的确定性时间表供给流 $\mu_k$，总体速率 $\lambda_{\max}=\sum\mu_k$，均值无负载时延 $\sum(\mu_k/\lambda_{\max})(1/\mu_k)=K/\lambda_{\max}$，故 $\mathrm{BDP}=K$。[PAPER002 第 5–7 页 §3.1–3.2](../../extracted/PAPER002.md#pdf-第-5-页)
- **串联 · UNREVIEWED**：每个任务依次经过 $K$ 个确定性服务台。令 $\mu_s=\min_k\mu_k$，取 $\lambda=\mu_s$ 让瓶颈恰好满；其他节点占用率为 $\mu_s/\mu_k$。$T(0)=\sum1/\mu_k$，故式 (3.1) $\bar N^* = \sum\mu_s/\mu_k=\mathrm{BDP}\le K$；等速才逐台忙且总人数为 $K$。全流通过同一路并在稳态、给定服务顺序下使用此式。[PAPER002 第 7–8 页 §3.3.1–2](../../extracted/PAPER002.md#pdf-第-7-页)
- **有限闭群体 · UNREVIEWED**：$L$ 个用户通过一个服务台循环，请求外的思考时间为 $1/\lambda$（此处 $\lambda$ 为思考率），服务为 $1/\mu$。无冲突周期 $\tau_{\min}=1/\lambda+1/\mu$，正好填充 $L_s=\tau_{\min}/(1/\mu)=1+\mu/\lambda$ 个用户，论文图示整值 6。理想错相且 $L\le L_s$ 时利用率 $\rho=L/L_s$，驻留一个服务时间；越过饱和用户数后 $\rho$ 封顶、额外用户各增加一个服务周期的驻留。通过两条 $L$ 曲线消参数得到 $T(\rho)$ 折角。相同均值改为指数思考/服务后，图用 $\lambda=0.2,\mu=1$，最优 $L\approx4,\rho\approx0.6,\bar N^*\approx1$；作为例子保留。[PAPER002 第 8–10 页 §3.3.3](../../extracted/PAPER002.md#pdf-第-8-页) · [PAPER002 第 20–21 页 §7.1](../../extracted/PAPER002.md#pdf-第-20-页) · [ZH093 第 9 页图像](../../extracted/assets/ZH093/p009-01.png)

## 随机队列

- **M/M/1 · UNREVIEWED**：$\mu T=1/(1-\rho)$，$P=\rho(1-\rho)$，导数 $1-2\rho=0$，得 $\rho^*=1/2,P^*=1/4$，$\bar N^*=\rho^*/(1-\rho^*)=1$，$\mu T(\rho^*)=2$。队列仍有波动，$L_q^*=1/2$。D/D/1 则在 $\rho=1$ 常态一人在服务、队列空。[PAPER002 第 15–16 页 §6.2](../../extracted/PAPER002.md#pdf-第-15-页) · [ZH093 第 7–8 页](../../extracted/ZH093.md#pdf-第-7-页)
- **M/G/1 · UNREVIEWED**：泊松到达，服务时间分布一般、独立同分布且二阶矩有限，均值 $1/\mu$、CV 为 $C_b$。记 $a=(1+C_b^2)/2$，P–K 均值 $B(\rho)=\mu T=1+a\rho/(1-\rho)$。导数 $a/(1-\rho)^2$，与 $B/\rho=1/\rho+a/(1-\rho)$ 相等给 $a(\rho^*)^2/(1-\rho^*)^2=1$。式 (6.6) 为 $\rho^*=1/(1+\sqrt a)$。由 $\bar N^*=\rho^*+a(\rho^*)^2/(1-\rho^*)=\rho^*+1-\rho^*=1$。$C_b=0$ 为 M/D/1，$\rho^*=2-\sqrt2$；$C_b=1$ 时同一均值公式给 $1/2$；$C_b^2\to\infty$ 是有限方差模型的极限。图将 $\bar N^*=1$ 的点压在归一化倒数的对角线，随 $C_b$ 增大向低利用率端移动。[PAPER002 第 16–18 页 §6.3](../../extracted/PAPER002.md#pdf-第-16-页) · [式 (6.6) 原页](../../extracted/assets/PAPER002/p016-01.png) · [ZH093 第 6–7、10–11 页](../../extracted/ZH093.md#pdf-第-6-页)
- **G/M/1 与 M/M/K · UNREVIEWED**：论文援引 Erlang-$k$ 到达间隔族，随着 $k=1$ 到 $k\to\infty$，$\bar N^*$ 从 1 单调趋近 0.796（D/M/1），$k=2$ 例为 0.890；某些超指数到达族的 $C_a^2\to\infty$ 时 $\bar N^*\to0$。这是指定族内的结果，方差单指标不能指定一般 G。M/M/K 下利用率按 $\lambda/(K\mu)$ 定义，随 $K$ 增大，最佳利用率靠近确定性极限、$\bar N^*\lesssim K$。归一化人数仍用 $\bar N=\lambda T=K\rho\mu T$。[PAPER002 第 18–19 页 §6.4–6.6](../../extracted/PAPER002.md#pdf-第-18-页)

## 排队网络

- **M/M/1 串联 · UNREVIEWED**：假设节点可按独立 M/M/1 建模，公共通过率 $\lambda$，$T=\sum(\mu_k-\lambda)^{-1}$。等速下 $\rho^*=1/2$，每台平均一人，$\bar N^*=K=\mathrm{BDP}$。异速下论文给 $\bar N^*=\sum(\bar N_k^*)^2$，并有 $\sum\mu_s/\mu_k\le\bar N^*\le K$。前一关系可从 $T=\lambda T'$ 的切线条件代回：$\lambda T=\lambda^2\sum(\mu_k-\lambda)^{-2}$。网络归一化分母为 $T(0)=\sum1/\mu_k$，可选总吞吐或其常数归一化，峰值位置等价。[PAPER002 第 22 页 §7.2.1–2](../../extracted/PAPER002.md#pdf-第-22-页) · [异速界 (7.2)](../../extracted/assets/PAPER002/p022-02.png)
- **确定服务串联 · UNREVIEWED**：仅首台入口为泊松，每包在每台有常服务时间。等速时上游输出的间隔至少一个服务周期，只有首台排队，$T=K/\mu+\rho/[2\mu(1-\rho)]$，有效使用 $a=1/(2K)$ 的归一化曲线。由相切得 $\rho^*=\sqrt{2K}/(1+\sqrt{2K})$，再得 $\bar N^*=K$。异速时论文援引串联化简，全部等待量合计等同一台瓶颈 M/D/1，$T=\sum1/\mu_k+\rho_s/[2\mu_s(1-\rho_s)]$，其中 $\rho_s=\lambda/\mu_s$。时延归一化出现 $\mathrm{BDP}=\mu_s T(0)$ 与 $a=1/(2\mathrm{BDP})$，故代入同类极值关系得 $\bar N^*=\mathrm{BDP}$。个别节点的等待仍随顺序改变。论文定理 8.1 的适用列表在第 27 页。[PAPER002 第 22–23 页 §7.2.3–4](../../extracted/PAPER002.md#pdf-第-22-页) · [PAPER002 第 27 页](../../extracted/PAPER002.md#pdf-第-27-页)
- **并联与一般拓扑 · UNREVIEWED**：§7 脚注 15 按固定概率将泊松流分给 $K$ 台各自服务的节点，全局缩放时据文献有 $\sum\mu_s/\mu_k\le\bar N^*\le K$；若独立选各节点流量，另一结果为 $\bar N^*=K$；服务分布为一般而各点利用率相同的条件下亦给 $K$。§7.3 讨论修改的 Jackson 网络，若可任意组织流量争取每点 $\bar N_k^*=1$；流量矩阵固定时只准整体放缩，援引 $\bar N^*=\sum(\bar N_k^*)^2\le K$。Pareto Power、非合作 Nash Power 与只最小化总延迟的 Flow Deviation 是文中另列的目标/方法。注意容量异质、概率分配、自由选择与分散可实现的条件。REVIEW-028。[PAPER002 第 20、23–24 页 §7、§7.3](../../extracted/PAPER002.md#pdf-第-20-页) · [NET-018](power-decentralization.md)

## 广义 Power 与 ZAP

- **$r$ 次收益 · UNREVIEWED**：M/M/1 目标 $\rho^r(1-\rho)$ 给 $r-(r+1)\rho=0$，于是 $\rho^*=r/(r+1),\bar N^*=r$。同速 $K$ 个 M/M/1 串联时总 $Kr$，论文援引异速串联和一般网络同一上界。有限缓冲的 $p_B$ 扩展见 NET-016。[PAPER002 第 28–29 页附录 A](../../extracted/PAPER002.md#pdf-第-28-页)
- **ZAP 近似 · UNREVIEWED**：原文 $T(\rho)=A(Z-\rho)/(P-\rho)$，$P$ 此处是极点参数，$A>0,P>0,Z>P$ 或 $Z<0$，$T/T(0)=(P/Z)(Z-\rho)/(P-\rho)$，$0\le\rho<P$。对归一化时延用切点条件得 $\rho^2-2Z\rho+ZP=0$，(B-3) 写 $\rho^*=Z-\sqrt Z\sqrt{Z-P}$，(B-4) 给 $\bar N^*=P$（人数换算采用文中 $\bar N=\rho T/T(0)$）。当 $Z<0$ 时 B-1 在指定 $A$ 下为负，B-3 乘积的实数解释与根选择需核。$C_b^2=1$ 下对应 ZAP 的 $Z=2/(1-C_b^2)$ 需作极限解释。REVIEW-029。[PAPER002 第 30 页附录 B 原图](../../extracted/assets/PAPER002/p030-01.png)

## 前置与关联

[NET-011 M/M/1](queue-utilization-jitter.md)、[NET-016 Power 切点](power-metric.md)、MATH-009、MATH-010、MATH-012。论文引文 Gail、Friedman、Avi-Itzhak、Rubin、Jackson 与 Flow Deviation 线索按作者原表回查。[PAPER002 第 31 页](../../extracted/PAPER002.md#pdf-第-31-页)
