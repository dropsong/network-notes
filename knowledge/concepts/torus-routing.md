# NET-047 Torus 坐标路由、进展与信道死锁

别名：网格邻域、环面距离、dimension-order、VOQ、信道依赖图。

- **距离与转发提案 · UNREVIEWED**：坐标 $x_i\in\mathbb Z_{L_i}$。取 $\Delta_i$ 为 $t_i-s_i$ 模 $L_i$ 的非负代表，最短跳数为 $\sum_i\min(\Delta_i,L_i-\Delta_i)$；若用有符号差，两项要按绝对差统一。选择短位移代表 $\delta_i\in[-\lfloor L_i/2\rfloor,\lfloor L_i/2\rfloor]$，偶周期对径需要定并列策略。以 $m^{(j)}\in\{\pm e_i\}$ 更新 $C^{(j+1)}=C^{(j)}-m^{(j)}$。原文将方向代价写作带 min 和求和的总式，按叙事每方向评分 $J_i=\alpha N_i+\beta C_i+\gamma D_i+\zeta R_i+\eta E$，$N_i$ 是排队、$C_i$ 邻居热度、$D_i$ 剩余距离、$R_i$ 趋近/趋远惩罚、$E$ 绕行计数。混合量度需归一和标定。邻居热度随机扩散及捎带反馈用来引导绕行，收敛性待证。REVIEW-075。[ZH005 第 1–3、5–6 页](../../extracted/ZH005.md#pdf-第-1-页) · [区间原式](../../extracted/assets/ZH005/p003-13.png)
- **环路反例 · INCORRECT**：源与目标坐标不同，只能说明整条路净位移非零。走 $s\to v\to s\to t$ 仍重复访问 $s$ 且可使 $C^{(j)}$ 只在终点归零。单包无环要求任意两个不同路径步的节点不重复。每步严格降低整数势 $\|C^{(j)}\|_1$ 的受限策略可保证进展，允许趋远需额外的上界、逃逸路径或其他证明。REVIEW-075。[ZH005 第 3 页](../../extracted/ZH005.md#pdf-第-3-页) · [计数器判据](../../extracted/assets/ZH005/p003-18.png)
- **跨包资源依赖 · UNREVIEWED**：阻塞时单包路无环并不能排除多个包分别持有并等待形成循环。VOQ 按输出分离可降低输入 FIFO 的 HoL，保证无死锁还需要给出该转发/流控下的信道依赖图、虚通道分配与释放。Dally & Seitz 是原文留出的查证线索。改路或丢弃能改变等待关系，是否能前进取决于资源预算和出口条件。跨集群 gateway 仍能采用 IP，邻域应用的公平粒度及流量矩阵需与分层网络的对照分开。REVIEW-075。[ZH005 第 4–6 页](../../extracted/ZH005.md#pdf-第-4-页) · [循环等待图](../../extracted/assets/ZH005/p005-01.png) · [ZH010 第 3 页](../../extracted/ZH010.md#pdf-第-3-页)

## 前置与关联

[路由反馈](routing-congestion-feedback.md)、[逐跳背压](rdma-qos-and-backpressure.md)、MATH-024、MATH-025。
