# NET-031 流量解同步、量化与路径调度粒度

别名：随机起始延时、flowlet、packet spraying、对数分桶。

- **时间调节 · UNREVIEWED**：独立添加 $U_i\sim\mathcal U(0,\delta)$ 起始延时，分散原先同时启动的流。原文以平均多约 $5\,\mu\mathrm s$ 换 P99 约减 $30\,\mu\mathrm s$ 讨论取舍，$\delta=10\,\mu\mathrm s$ 时前者为 $\delta/2$，后者依赖排队和测量。pacing 或 sender 标记可制造长流的间隔，flowlet 换路前须比较新旧路径时延差与重排等待。小延时散布不能推出泊松到达或消除长程依赖。Homa 和随机光纤长度是原文的调度与固定偏移对照。[ZH026 第 1–2 页](../../extracted/ZH026.md#pdf-第-1-页)
- **实现与假设 · UNREVIEWED**：原文从按流 ECMP 递进到 flowlet，再到按包喷洒与接收端并行交付的 DDP 示意。乱序代价依赖 RTT 差异、剩余路径容量、重排和严格顺序要求。文中把单路径干扰估成一包及让所有流遵守同一规则以达统计公平，需要细化负载假设。Linux 的 tcp_is_cwnd_limited 按窗口受限条件约束增长，应用供给不足与网络瓶颈份额分开看。REVIEW-053。[ZH033 第 1–2 页](../../extracted/ZH033.md#pdf-第-1-页)
- **档位和触发 · UNREVIEWED**：用正参考值 $x_0$ 将指标归一化为 $z=x/x_0>0$。档位 $\lfloor\log_\alpha z\rfloor$（$\alpha>1$）等价于 $\lfloor\ln z/k\rfloor$（$k=\ln\alpha>0$），阈值按倍数增长。平滑 $\beta\arctan(\ln z)$ 需要额外量化规则。原文用信号强弱、链路质量档位和动态加权 ECMP 说明触发，RSSI 的 dBm 与 AT+CSQ 的编码有各自换算。瞬时跨档和持续变化可通过滞回区分。文中借 conntrack 重置迫使重选，已建立的 NAT 和转发关联会受影响。REVIEW-053。[ZH017 第 1–2 页](../../extracted/ZH017.md#pdf-第-1-页)

## 按流和按包的 ECMP 负载方差

- **模型与推导 · UNREVIEWED**：ZH116 设 $N$ 个独立流长度 $X_i$（整数包数）均值 $\mu$、方差 $\sigma^2$，$M$ 等价路径，单径分配概率 $q=1/M$，分配独立于长度。按流哈希时 $K_j\sim\mathrm{Bin}(N,q)$，$\mathbb E[S_j|K_j]=K_j\mu$、$\mathrm{Var}(S_j|K_j)=K_j\sigma^2$，故 $\mathbb E S_j=Nq\mu$、$\mathrm{Var} S_j^{\rm flow}=Nq\sigma^2+Nq(1-q)\mu^2$。第 3 页同一个第二项另写了括号误置的 $Nq(1-q\mu^2)$。按包若总包数 $T$ 固定，$S_j^{\rm pkt}|T\sim\mathrm{Bin}(T,q)$。若 $T=\sum X_i$ 仍随机，补上 $Nq^2\sigma^2$，得 $\mathrm{Var} S_j^{\rm pkt}=Nq(1-q)\mu+Nq^2\sigma^2$。两方差差为 $Nq(1-q)\mathbb E[X(X-1)]$。单包流例可取等；具有明显长流时差异可大。该比较的窗口、独立分配和统计对象均需固定。REVIEW-070。[ZH116 第 2–4 页](../../extracted/ZH116.md#pdf-第-2-页) · [括号误植](../../extracted/assets/ZH116/p003-10.png)
- **排队边界 · UNREVIEWED**：原文由 Kingman 平均等待乘 $\lambda$ 近似平均队长，并另给 $\rho^2(C_a^2+C_s^2)/[2(1-\rho)^2]+\rho$ 为 G/G/1 队长方差。后式缺导出条件，严格周期、确定服务且服务期短于到达间隔时等待队列恒为零，式子却给 $\rho>0$。包长的变异系数与某端口的到达间隔变异是不同量，随机分向不能排除共同出口 incast，流量统计熵也无法代替尾时延和重组指标。REVIEW-070。[ZH116 第 1–4 页](../../extracted/ZH116.md#pdf-第-1-页)

## 前置与关联

[路径调度](multipath-scheduling.md)、[重排](multipath-reassembly.md)、[pacing](pacing-burst.md)、[聚合极限](traffic-aggregation-limits.md)、MATH-005、MATH-011。
