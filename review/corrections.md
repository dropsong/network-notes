# 订正记录

每项订正保留原文定位和错误原因，在给出修订结论时明确成立条件和支撑证据，并关联对应的审核问题。

| 审核问题 | 原命题及位置 | 错误原因 | 修订与成立条件 | 核验依据 |
| --- | --- | --- | --- | --- |
| REVIEW-027 | [PAPER002 第 11 页 §5.1](../extracted/PAPER002.md#pdf-第-11-页)，$P'=(GB'-B)/B^2$ | 商法则顺序颠倒 | $P'=(B-GB')/B^2$，$B>0$ 且可微，驻点等式未变。 | [导数原式](../extracted/assets/PAPER002/p011-04.png) 与紧邻式 (5.1)；取常数 $B=1$ 检验导数为 1。 |
| REVIEW-027 | [ZH093 第 8 页](../extracted/ZH093.md#pdf-第-8-页)，$\rho=1/2$ 时另一半时间都多于一个任务 | 将 $N\ge1$ 的概率被用于 $N\ge2$ | 稳态 M/M/1 依 $\pi_{n+1}=\rho\pi_n$、$\sum\pi_n=1$ 得 $\pi_n=(1-\rho)\rho^n$，此例 $\Pr(N=0)=1/2,\Pr(N=1)=1/4,\Pr(N\ge2)=1/4$。 | [ZH093 第 7–8 页](../extracted/ZH093.md#pdf-第-7-页) 的具体模型和第 7 页 $P$ 式。 |
| REVIEW-030 | [PAPER001 第 3 页，印刷 1303](../extracted/PAPER001.md#pdf-第-3-页)，$(c_1/2,0)$ 时 $\bar D=1/c_1$ | 把单流发送率从服务率相减时丢了因子 | 依网络模型有负载时 $\bar D=(c_1-c_1/2)^{-1}=2/c_1$，故 $P=c_1^2/4$。 | [网络模型 §II](../extracted/PAPER001.md#pdf-第-1-页)、原证明下一项 Power。 |
| REVIEW-030 | [PAPER001 第 5 页，印刷 1305 式 (19)](../extracted/assets/PAPER001/p005-08.png) | 由式 (18) 取大 $n$ 及展开所得多项式不同 | 在内点约去 $y(1-x-y)$ 得 $(1-x)(1-2x-y)-x(1-x-y)=0$，即 $3x^2+2xy-4x+1-y=0$。代 $y=(1-x)/2$ 与式 (21) 一致。讨论最优解极限需另检。 | [式 (18) 原图](../extracted/assets/PAPER001/p005-07.png) 和 [式 (21) 原图](../extracted/assets/PAPER001/p005-10.png)。 |
| REVIEW-032 | [ZH114 第 1 页的积分](../extracted/assets/ZH114/p001-18.png)，$U=\sqrt{a/b}\,d\arctan(dx\sqrt{b/a})$ | 积分变量中含 $d$，外层应除以相同尺度 | 固定 $a,b,d>0$，按文中 $U'=1/(1+d^2 x^2 b/a)$，得 $U=\sqrt{a/b}\,d^{-1}\arctan(dx\sqrt{b/a})+\mathrm{const}$。 | [ZH114 第 1 页](../extracted/ZH114.md#pdf-第-1-页)，直接对 $x$ 微分并对照原文边际效用式。 |
| REVIEW-037 | [ZH096 第 2 页导数截图](../extracted/assets/ZH096/p002-04.png)，最大值写 $b^2/4$ | 在 $x=q$ 代入分母与化简时丢 $q$，二阶式亦不一致 | $b,q>0,x\ge0$ 时 $E'=b^2(q-x)/(x+q)^3$，正后负，峰值 $E(q)=b^2/(4q)$。 | [原目标式](../extracted/ZH096.md#pdf-第-2-页) 与直接代入。 |
| REVIEW-047 | [ZH079 第 4 页原式](../extracted/assets/ZH079/p004-02.png)，$a/(bp)=0.08p$ | $p$ 从分母误移到分子 | 对原文 $a=0.01,b=0.125,p>0$ 有 $a/(bp)=0.08/p$，窗口关系仍是作者模型的近似。 | [ZH079 第 1、4 页](../extracted/ZH079.md#pdf-第-4-页) 的参数与算式。 |
| REVIEW-051 | [ZH039 第 2 页尾式](../extracted/assets/ZH039/p002-04.png)，$P(X>0)\propto x^{-(\alpha-1)}$ | 阈值及指数与原密度不符 | 对同文 Pareto I 参数，在 $x\ge x_m$ 有 $\Pr(X>x)=(x_m/x)^\alpha$。 | 对 [ZH039 第 1 页密度](../extracted/ZH039.md#pdf-第-1-页) 从 $x$ 积至无穷。 |
| REVIEW-052 | [ZH009 第 1 页化简](../extracted/assets/ZH009/p001-14.png)，分母含 $x+a$ 且称 $x<a$ | $1-\rho$ 代入错误，稳态域反向 | 固定 $\lambda=a>0,\mu=x>a$、$b=\mathrm{Var}(S)<\infty$，则 $W_q=a(bx^2+1)/[2x(x-a)]$。 | [ZH009 第 1 页](../extracted/ZH009.md#pdf-第-1-页) 的 P–K 式，代入 $\rho=a/x$。 |
| REVIEW-057 | [ZH120 第 3 页慢启动式](../extracted/assets/ZH120/p003-03.png)，$R_i+R_i+4V_i=3R_i>2R_i>R_{i+1}$ | 左式含两个 $R_i$，末项与翻倍条件冲突 | 按文中条件 $R_{i+1}=2R_i$、$V_i=R_i/2$，字面左式是 $4R_i$。若意为 $R_i+4V_i$，则为 $3R_i>R_{i+1}$。实际平滑估计需另证。 | [ZH120 第 3 页](../extracted/ZH120.md#pdf-第-3-页) 与直接代入。 |
| REVIEW-069 | [ZH109 第 1 页效能等式](../extracted/assets/ZH109/p001-07.png)、[第 2 页效能等式](../extracted/assets/ZH109/p002-05.png)，$M/T=C'^2s/M$ | 左侧为吞吐，右侧为容量除时间 | $C'>0,s>0$ 时给定 $T=M/(C's)$，有 $M/T=C's$、$C'/T=C'^2s/M$。 | [原文两种传输时间式](../extracted/ZH109.md#pdf-第-1-页) 与代入。 |
| REVIEW-070 | [ZH116 第 3 页流间方差原式](../extracted/assets/ZH116/p003-10.png)，$Nq(1-q\mu^2)$ | 后一项将 $\mu^2$ 放入二项补概率 | $\mathrm{Var}(K_j\mu)=Nq(1-q)\mu^2$，$K_j\sim\mathrm{Bin}(N,q)$。 | [同页条件方差展开](../extracted/assets/ZH116/p003-08.png)。 |
| REVIEW-075 | [ZH005 第 3 页](../extracted/ZH005.md#pdf-第-3-页)，净位移非零或仅终点剩余位移为零即无环 | 条件不排除重复访问非目标节点 | 单包路径无环需要所有节点互异。 | 路径 $s\to v\to s\to t$ 在 $v,t$ 都是 $s$ 邻点时可作反例。 |
| REVIEW-079 | [ZH002 第 3 页喷洒比较](../extracted/assets/ZH002/p003-28.png)，不等式右边 $\sigma_\xi$ | 两侧单位不一致 | 按原方差相加假定，比较 $\sigma_q^2(1-1/D_{\rm deg}^2)>\sigma_\xi^2$。 | [同页喷洒后的标准差定义](../extracted/assets/ZH002/p003-26.png)。 |
| REVIEW-080 | [ZH007 第 3 页](../extracted/assets/ZH007/p003-09.png) 由严格单调推 $\mathbb E g(Z)<g(\mathbb E Z)$ | Jensen 方向由曲率决定 | 严格凹且 $Z$ 非退化并可积时才得此型严不等式。选 $g(x)=e^{-x}$ 与 $Z=x\pm a$ 等概率，得到反向严格不等式。 | [ZH007 第 2–4 页](../extracted/ZH007.md#pdf-第-2-页) 与直接求期望。 |
