# NET-016 Power 指标、最佳工作点与观测边界

别名：Kleinrock operating point、Universal Power Profile、Optimal Power Trajectory、吞吐/时延比。单链路与网络的最优驻留量见 [NET-017](power-queue-models.md)，分散可达性见 [NET-018](power-decentralization.md)。

## 定义、最优条件与坐标

- **目标与量纲 · UNREVIEWED**：Kleinrock 将收益 $G\ge0$ 和正成本 $B(G)>0$ 写为 $P(G)=G/B(G)$。排队中取 $G=\rho$，$B=T(\rho)/T(0)$；单服务台 $T(0)=1/\mu$，驻留时间 $T$ 包括服务和排队。Little 关系 $\bar N=\lambda T=\rho\mu T$ 于是给 $P=\rho/(\mu T)=\rho^2/\bar N$（$\rho>0$），该归一化下通常 $0\le P\le1$。Jaffe 的网络形式为网络吞吐除以按率加权的平均时延，未作同样归一化。[PAPER002 第 4–5、11、13–14 页 §2、§5–6](../../extracted/PAPER002.md#pdf-第-4-页) · [PAPER001 第 3 页，印刷 1303 §VI](../../extracted/PAPER001.md#pdf-第-3-页)
- **极值与几何 · UNREVIEWED**：使 $P$ 最大等价于选最小的原点割线斜率 $B(G)/G$，只需 $G>0,B(G)>0$ 且极值可达。可微内点候选满足 $B'(G)=B(G)/G$。凸函数的切线为支撑线，因而若在某个 $G^*$ 切线过原点，则 $B(G)\ge B'(G^*)G$，所求割线斜率最小；非凸曲线可有多个切点，须比较各段及边界。确定性性能曲线在容量处可有折角，PAPER002 真正非凸/不连续例也比较割线，条件与 ZH093 所说“任意系统的驻点为最大值”有别。REVIEW-027。[PAPER002 第 11–13 页 §5.1](../../extracted/PAPER002.md#pdf-第-11-页) · [多切点原图](../../extracted/assets/PAPER002/p013-02.png) · [ZH093 第 5–7 页](../../extracted/ZH093.md#pdf-第-5-页)
- **局部书写错误 · INCORRECT**：PAPER002 §5.1 未编号原式写 $P'=(GB'-B)/B^2$。依据紧邻定义 (5.1)，商法则的分子为 $B-GB'$，符号倒置不改变质零条件 (5.2)。ZH093 第 6 页正文也把分子收益和分母成本的偏好方向写反，所写 $P$ 式和后续求最大仍是收益在分子。见 REVIEW-027 与订正记录。[PAPER002 导数原式](../../extracted/assets/PAPER002/p011-04.png) · [ZH093 第 6 页](../../extracted/ZH093.md#pdf-第-6-页)
- **两组坐标 · UNREVIEWED**：以 $(\rho,\mu T)$ 作图，等 Power 是斜率 $1/P$ 的过原点射线，等系统平均人数是 $\mu T=\bar N/\rho$ 的双曲线。将纵坐标换成 $y=1/(\mu T)$ 后均落在单位方形，等 Power 变为 $y=P/\rho$，等 $\bar N$ 为 $y=\rho/\bar N$。对 M/G/1，最佳点落在 $y=\rho$；几何曲线关于对角线的自反性见第 18 页。一般 G/M/1 的图有离开对角线的最优点，不能把同一坐标变换当作任意系统的最优条件。ZH093 第 8 页将 $P=\rho(1-\rho)$ 解释为 M/M/1 平稳概率 $\Pr(N=1)$，在此模型二者数值相同；$\rho=1/2$ 时 $\Pr(N=0)=1/2$、$\Pr(N\ge2)=1/4$，原文“另一半都排队”与此不符。其钟形图为直觉例，不能代替稳态队长分布。REVIEW-027。[PAPER002 第 14–18 页 §6.1–6.4](../../extracted/PAPER002.md#pdf-第-14-页) · [等值曲线](../../extracted/assets/PAPER002/p014-04.png) · [ZH093 第 7–11 页](../../extracted/ZH093.md#pdf-第-7-页)

## 扩展与反馈

- **一般化 · UNREVIEWED**：附录 A 取 $r>0$，$P_r=G^r/B$，内点需 $B'=rB/G$；可改坐标为 $(G^r,B)$ 或 $(G,B^{1/r})$ 比最小斜率。“任意幂不改变最大位置”需限制为正幂。缓冲阻塞概率 $p_B$ 的模型将分子乘 $1-p_B$，如 $P_{[p_B],r}=G^r(1-p_B)/B(G)$，需注明 $p_B$ 随负载变化的关系及 $G$ 是提供量还是已交付量。该目标和 NUM 的效用总和不同。[PAPER002 第 28–29 页附录 A](../../extracted/PAPER002.md#pdf-第-28-页) · [NET-019](congestion-utility.md)
- **历史映射与实现 · UNREVIEWED**：Kleinrock 在 §7.4 将 BBR 图重画为 $G$ 为交付速率、$B(G)$ 为 RTT。确定性折角 $\beta$ 位于 BtlBw、RTprop，充满缓冲处 $\alpha$ 较高时延；虚线随机曲线的切点为 $\beta'$。纸面单向链路 BDP 与 BBR 的 RTprop 往返乘积需要路径和单向/往返边界。双观测窗跟踪窗口最大交付率、最小 RTT，靠探测取得样本；这是动态估计，与特定随机队列的稳态最优、全网络公平及收敛要分别审查。ZH093 把 BBR 的理想折角讲成 D/D/1 或有限群体模型，保留为类比。PAPER002 第 26 页概括截至 2017 年的 BBR RTT 公平、深/浅缓存、随机丢包目标（举小于 15%）、ACK 聚合及 TCP LoLa 的历史测量或设计目标。REVIEW-028。[PAPER002 第 24–28 页 §7.4、§8](../../extracted/PAPER002.md#pdf-第-24-页) · [比较图](../../extracted/assets/PAPER002/p025-02.png) · [ZH093 第 1–5、8–10 页](../../extracted/ZH093.md#pdf-第-1-页) · [ZH094 第 4–5 页](../../extracted/ZH094.md#pdf-第-4-页)
- **物理类比 · UNREVIEWED**：ZH101 用 10 Ω/100 Ω 负载及并联电容的充放电比喻瓶颈积压，建议使发送 cwnd/pacing 匹配服务能力，或由交换机 ECN、WRED/缓存管理暴露排队并介入，避免原数据和重传放大彼此影响。电路反射、PFC 暂停反馈和字节重传是不同机制；作者也称网络的匹配仅有统计意义。其对人体循环收敛比和无拥塞、AIMD 不是拥塞控制的推断留 REVIEW-031。[ZH101 第 1–4 页](../../extracted/ZH101.md#pdf-第-1-页) · [负载变化示意](../../extracted/assets/ZH101/p002-02.png)

## 前置与参考线索

[NET-009 指标](transport-metrics.md)、[NET-011 排队](queue-utilization-jitter.md)、MATH-009、MATH-010。PAPER002 §8 提议实时测切线作为后续控制设计；其参考 [1]–[3]、[5]–[10]、[17]、[31] 可以分别查原 BBR、早期 Power、BBR 性能研究、Yemini 平衡原则及 Jaffe 反例。[PAPER002 第 30–31 页](../../extracted/PAPER002.md#pdf-第-30-页)。
