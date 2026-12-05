# NET-032 交通守恒与拥塞波

别名：运动波、Greenshields 基本图、Rankine–Hugoniot 跃迁条件。

- **守恒 · UNREVIEWED**：路段坐标 $x$、时间 $t$、线密度 $\rho(x,t)$（车每千米）、车辆速度 $v$（千米每小时）、流率 $q=\rho v$（车每小时）。区间内无源汇时 $\int_a^b[\rho(x,t_2)-\rho(x,t_1)]dx=\int_{t_1}^{t_2}[q(a,t)-q(b,t)]dt$。光滑时得 $\partial_t\rho+\partial_x q=0$。网络类比需指明存量的坐标、服务、分流与丢弃边界。[ZH018 第 1–2 页](../../extracted/ZH018.md#pdf-第-1-页)
- **闭合与波速 · UNREVIEWED**：Greenshields 取 $v=v_f(1-\rho/\rho_j)$，得 $q=v_f\rho(1-\rho/\rho_j)$，光滑特征的波速 $c=q'(\rho)=v_f(1-2\rho/\rho_j)$。$\rho>\rho_j/2$ 时 $c<0$ 且车辆在 $\rho<\rho_j$ 仍前进。跨两个常值态的界面速度 $w=(q_2-q_1)/(\rho_2-\rho_1)$ 来自界面两侧的相对流量相等。若下游密度更高、通量更低，得负波速，完全堵塞时取 $q_2=0$。固定两态时界面位移为 $wt$，指数扩张需要附加动态。REVIEW-054。[ZH018 第 2–3 页](../../extracted/ZH018.md#pdf-第-2-页)
- **工程类比 · UNREVIEWED**：道路拥塞波、链路队列与逐跳背压都有净流量的积累。链路队列是特定缓存的数据量，$\rho$ 在此是空间密度，PFC 的停止信号具有离散水印和传播时间。Little 关系用同一边界的长期率和驻留时间，不能代换为空间通量的斜率。[ZH018 第 3 页](../../extracted/ZH018.md#pdf-第-3-页)

## 前置与关联

[存量与流控](flow-control-scopes.md)、[路由反馈](routing-congestion-feedback.md)、MATH-006、MATH-020。
