# NET-019 拥塞控制的效用函数与价格解释

别名：网络效用最大化（NUM）、边际效用、源速率与链路价格、逆向推导效用。

## 静态问题与单流反推

- **目标 · UNREVIEWED**：对单瓶颈，选 $x_i\ge0$ 最大化 $\sum_i U_i(x_i)$，约束 $\sum_i x_i\le C$。单调凹效用的常用例有 $\ln x$、$\arctan x$、$1-e^{-x}$、$\sqrt x$，它们的定义域和单位归一化不同。由某稳态控制律得到信号和速率的对应后，若该信号能作为约束的对偶价格，再假设 $U_i'(x_i)$ 等于价格，可以积分复原一族效用。反馈方程、可分离价格、静态最优和动态收敛均有各自条件。[ZH114 第 1–2、4 页](../../extracted/ZH114.md#pdf-第-1-页)
- **Loss-based AIMD 反推 · UNREVIEWED**：原文 $\dot w=(1-p)(a/w)-pbw$ 视作平衡模型，$p$ 是丢包率，$w$ 是窗口，$d$ 是 RTT，$x=w/d$。在 $0=(1-p)a/w-pbw$ 下得 $p=a/(a+bw^2)=a/(a+bx^2d^2)$。若令 $U'(x)=p$ 且固定 $d$，由 $z=dx\sqrt{b/a}$ 作代换，积分得 $U(x)=\sqrt{a/b}\,d^{-1}\arctan(dx\sqrt{b/a})+\text{const}$；原 PDF 的前因子乘 $d$，微分会多 $d^2$。此局部公式错误和以丢包率作为影子价格的模型条件分别记录。REVIEW-032。[ZH114 第 1 页](../../extracted/ZH114.md#pdf-第-1-页) · [积分原式](../../extracted/assets/ZH114/p001-18.png)
- **Vegas 反推 · UNREVIEWED**：$D$ 为实际 RTT、$d$ 为基准 RTT，$\mathrm{Diff}=w/d-w/D=\alpha$，$x=w/D$，转换为 $D-d=\alpha d/x$，即按估计速率乘排队时长获得排队数据量 $\alpha d$。原文以排队时延作边际价，积分出 $U=\alpha d\ln x$；在把 $\alpha$ 直接定义为目标排队包数的其他模型里，系数应按量纲重新定义。原文文字“d-D”与紧随公式相反，等式应以非负队列时延为口径，参见原文文献 *Understanding TCP Vegas: A Duality Model*。[ZH114 第 2 页](../../extracted/ZH114.md#pdf-第-2-页)
- **BBR 类比 · UNREVIEWED**：作者令最小 RTT $d=B/x$，$B$ 为有效 BDP，在 $B$ 固定并以 $d$ 当作价格时设 $U'(x)=B/x$ 得 $U=B\ln x$。若 $B$ 来自独立维护的最大带宽与最小 RTT 估计，$x$ 变化时 $B,d$ 未必服从这一固定约束，且协议状态机和 ProbeRTT 不是梯度条件本身。原文评论讨论 PCC Vivace 同时使用 loss 和 RTT、弱网层间协同，作为设计线索保留。REVIEW-032。[ZH114 第 2–4 页](../../extracted/ZH114.md#pdf-第-2-页)

## 概念联系

ZH100 的 $E_1$ 和 $E_2$ 直接对积压和速率的关系作单流指标，[NET-012](buffer-utility-models.md)。PAPER002 的 $P=G/B(G)$ 是稳态收益/成本比，[NET-016](power-metric.md)。NUM 的各流效用和及共同链路约束，进一步结构见 05 批数学资料。MATH-010、MATH-013。

## 影子价格、α 公平与多链路例

- **对偶构造 · UNREVIEWED**：ZH030 最大化可分凹效用 $f(x)=\sum_i U_i(x_i)$ 且 $g(x)\le c$。$L=f+p^\top(c-g(x))$，$D(p)=\sup_{x\ge0}L$，任一非负 $p$ 给原目标上界，求 $\min_{p\ge0}D$。足够的约束规范如相对内点可行条件支持强对偶。对路径-链路关联矩阵 $A$，$L=p^\top c+\sum_i[U_i(x_i)-x_i\sum_l A_{li}p_l]$。正内点有 $U_i'(x_i)=\sum_l A_{li}p_l$，配合互补松弛和可行性。两相同流、容量 100 Mb/s 时 $x_i=1/p$，$D=-2\ln p+100p-2$，$D'=100-2/p$，$p^*=0.02$（每 Mb/s），各 50 Mb/s。端-链路的动态实现需价格信号、步长与时序，[NET-024](feedback-stability.md)。[ZH030 第 1–3 页](../../extracted/ZH030.md#pdf-第-1-页) · [ZH037 第 4、7–9 页](../../extracted/ZH037.md#pdf-第-4-页)
- **目标与分歧点 · UNREVIEWED**：合作议价正剩余 $x_i-d_i>0$ 下最大化 $\prod_i(x_i-d_i)^{\alpha_i}$ 等价于最大化 $\sum_i\alpha_i\ln(x_i-d_i)$；线性速率效用、零分歧点给加权比例公平。$U_\alpha(x)=x^{1-\alpha}/(1-\alpha)$（$\alpha\ne1$）或 $\ln x$（$\alpha=1$），$U_\alpha'=x^{-\alpha}$。$\alpha=2$ 对应 $-1/x$，$\alpha\to0$ 偏总速率，$\alpha\to\infty$ 向 max–min 目标转移，在一般拓扑中并非所有流等速。议价权 $\alpha_i$、参数 $\alpha$ 与 AIMD 加窗量同形异义。参考 Kelly、Vegas Duality。[ZH030 第 1、3–5 页](../../extracted/ZH030.md#pdf-第-3-页)
- **两链路算例 · UNREVIEWED**：容量均为 1，流 2 经过两链路，其余各经一条，约束 $x_1+x_2\le1,x_2+x_3\le1$。正单调效用及对称给 $x_1=x_3=1-x_2$。对 $x_2$ 求导得 $x_2^{-\alpha}=2(1-x_2)^{-\alpha}$，代得比例公平 $(2/3,1/3,2/3)$、二次边际价 $(2-\sqrt2,\sqrt2-1,2-\sqrt2)$。对称价格与 RTT 是本例条件，跳数一般不能直接换算为速率比例。[ZH030 第 5 页](../../extracted/ZH030.md#pdf-第-5-页)
- **稳态与反馈假设 · UNREVIEWED**：ZH030 前段称 Reno 逼近比例公平，后以固定 RTT 的平方根率假设推出 $p\propto x^{-2}$ 与 $\alpha=2$，又说按 RTT 的损失事件有机会推出比例公平。若各包独立丢失，$p_{\rm round}=1-(1-p)^w\approx wp$ 的稀疏极限解释两个价格粒度可能不同，但还需核对每 RTT 一次反馈及窗口分布。多跳端到端丢失概率在独立小概率近似下是 $1-\prod_l(1-p_l)\approx\sum_l p_l$，独立性本身只支持乘积形式。ZH114 有 $p=a/(a+bx^2d^2)$，大窗口近似才退到 $x^{-2}$。与 Jaffe 的不可能结果比较时，目标不同，信息及可分解条件也不同。REVIEW-040。[ZH030 第 1、3–5 页](../../extracted/ZH030.md#pdf-第-3-页) · [ZH114 第 1 页](../../extracted/ZH114.md#pdf-第-1-页)
