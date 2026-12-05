# NET-006 异构路径的到达预测误差与聚合效率

别名：完美调度、常时延补偿、保护间隔、有效带宽。来源是 ZH020 的层次模型，工程对照见 [多路径发送调度](multipath-scheduling.md) 与 [连接级重排](multipath-reassembly.md)。

## 常时延基准与随机误差

- **确定性模型 · UNREVIEWED**：路径 $i$ 有恒定已知单程时延 $d_i$、容量 $C_i$。包 $n$ 分给 $i(n)$、目标速率为 $\lambda$，发时刻 $t_n^*=n/\lambda-d_{i(n)}$，到达 $A_n=t_n^*+d_{i(n)}=n/\lambda$。模型中相邻到达间隔恒为 $1/\lambda$，重排缓冲占用为零。令 $\eta=T_{\mathrm{actual}}/\sum_i C_i$，原文称 $\eta=1$，并以 $\lambda\Delta d$ 估计发送窗口额外在途量，$\Delta d=\max d_i-\min d_i$。要得到满速和保序同时成立，调度须满足包已生成、各路径的发送时序可行、容量独立且合计能达 $\lambda$、窗口/缓冲足够。若初始发送时刻为负，可加公共起始偏移。原文也把此基准归于 MPTCPv1 默认实现，待查 REVIEW-015、REVIEW-016。[ZH020 第 1–2 页](../../extracted/ZH020.md#pdf-第-1-页)
- **随机模型 · UNREVIEWED**：实际单程时延 $D_i(t)=\mu_i+X_i(t)$，提前观测 $\hat\mu_i(t-\tau_i)$，定义预测误差 $\epsilon_i(t)=D_i(t)-\hat\mu_i(t-\tau_i)$。用节点 $i(n)$ 发出包 $n$，则 $t_n^*=n/\lambda-\hat\mu_{i(n)}$，$A_n=n/\lambda+\epsilon_{i(n)}$，此处误差按包的发出时刻和对应预测取样。原文把提前量设为 $\tau_i=\hat\mu_i-\min_j\hat\mu_j\in[0,\Delta\mu]$。[ZH020 第 2 页](../../extracted/ZH020.md#pdf-第-2-页)
- **预测主张 · UNREVIEWED**：原文给单点线性预测误差方差 $\sigma_i^2[1-\rho_i^2(\tau_i)]$。可用具有相同方差的平稳过程理解此式：中心化观测 $X(t-\tau)$ 作单一回归量，最优线性系数为协方差除以方差，即 $\rho_i(\tau)$，代入残差方差得该式。这个解释由整理者添加。若相关系数的绝对值随时滞下降，误差方差向 $\sigma_i^2$ 趋近；多样本或非平稳预测另需模型。原文另设经验关系 $\sigma_i=\alpha\mu_i^\beta$、$\beta\in[0.5,1]$，联结路径平均时延、固有抖动与预测提前量，缺现场验证。[ZH020 第 2–3 页](../../extracted/ZH020.md#pdf-第-2-页)

## 乱序概率、缓冲与尾部

- **相邻反序 · UNREVIEWED**：$I_n=A_{n+1}-A_n=1/\lambda+\epsilon_{i(n+1)}-\epsilon_{i(n)}$，$I_n<0$ 意味着这对包反序。独立时 $\operatorname{Var}I_n=\sigma_{\epsilon,i}^2+\sigma_{\epsilon,j}^2$；均衡轮换时原文周期平均为 $2\sum_i\sigma_{\epsilon,i}^2/N$。一般还需要减去两误差协方差。独立、零均值高斯误差下，令 $s^2=\sigma_{\epsilon,i}^2+\sigma_{\epsilon,j}^2$，$\Pr(I_n<0)=Q((1/\lambda)/s)$，其中 $Q$ 是标准正态右尾。原文的 $\sim10^{-13}$ 到 $\sim8\%$ 数例缺目标间隔等口径，两个端点不可直接外推。[ZH020 第 3 页](../../extracted/ZH020.md#pdf-第-3-页)
- **重排队列主张 · UNREVIEWED**：p003-24 写 $Q=\max_{k\ge0}(\epsilon_i(n)-\epsilon_{i-k}(n-k))^+$，p003-25 写 $\mathbb E[Q]=s/\sqrt{2\pi}$。第一式有疑似索引问题，且只保留时延差，没有显式包含发包间隔或包数换算。后一式量纲为时间，可由单次零均值高斯差的正部期望得到，其与历史最大值及实际缓冲占用的关系未建立。区分高斯右尾函数 $Q(\cdot)$ 与作者再次使用的 $Q$ 队列量。REVIEW-016。[ZH020 第 3 页](../../extracted/ZH020.md#pdf-第-3-页) · [队列原式](../../extracted/assets/ZH020/p003-24.png) · [均值原式](../../extracted/assets/ZH020/p003-25.png)
- **极差与高阶矩 · UNREVIEWED**：在路径上取 $K_i=\lambda_i\mu_i$ 个独立样本，文中以 $\mathbb E[R_i]\approx2\sigma_i\sqrt{2\ln(\lambda_i\mu_i)}$ 估计时间偏移的极差，适合与大量近高斯样本的极值近似比较；有限样本、时间相关和重尾时需另核。文中以较慢路径的正误差造成 HoL 为动机，对于独立中心化误差的差，给三阶式 $\gamma_i\sigma_{\epsilon,i}^3-\gamma_j\sigma_{\epsilon,j}^3$ 及四阶式 $3(\sigma_{\epsilon,i}^2+\sigma_{\epsilon,j}^2)^2+(\kappa_i-3)\sigma_{\epsilon,i}^4+(\kappa_j-3)\sigma_{\epsilon,j}^4$，其中 $\gamma,\kappa$ 是标准化偏度和峰度。p004-12 裁图确认左侧与末两项都有四次方，Phase 1 文本缺了上标。三阶中心矩和三阶绝对矩、峰度与尾类、Chernoff 界的矩母函数条件均需分别检查。[ZH020 第 3–4 页](../../extracted/ZH020.md#pdf-第-3-页) · [四阶原式](../../extracted/assets/ZH020/p004-12.png)
- **重尾结论与排队关联 · UNREVIEWED**：原文给 $\Pr(Q>q)\sim q^{-(\alpha-1)}$、当 $\alpha\le3$ 时 $\mathbb E[Q^2]$ 发散，但未推导队列尾指数。其第 1 页以 M/G/1 等待均值和服务变异联系重排，适用时需明确到达、服务、稳定条件，以及哪个随机变量对应 $Q$。参见 MATH-005，REVIEW-016。[ZH020 第 1 页](../../extracted/ZH020.md#pdf-第-1-页) · [ZH020 第 4 页](../../extracted/ZH020.md#pdf-第-4-页)

## 速率与窗口代价

- **保护间隔 · UNREVIEWED**：在上述高斯近似下把 $1/\lambda$ 换成 $1/\lambda+g$，令反序率不高于 $p_0$，得到 $g\ge Q^{-1}(p_0)s-1/\lambda$，实际保护间隔还需取非负；分母变长得 $\lambda_{\mathrm{eff}}=\lambda/(1+\lambda g)$。每条路径发包需提前，原文以 $K_{\rm extra}=\lambda\Delta\mu$ 近似额外在途包数。原文总效率模型是 $\eta=(1+\lambda g^*)^{-1}(1-p_{\rm overflow})(1+K_{\rm extra}/W_{\max})^{-1}$。窗口 $W_{\max}$ 与 $K_{\rm extra}$ 用同一单位。乘积形式需要证明损耗建模与耦合关系。REVIEW-016。[ZH020 第 4–5 页](../../extracted/ZH020.md#pdf-第-4-页) · [效率原式](../../extracted/assets/ZH020/p005-01.png)
- **有效带宽原式 · UNREVIEWED**：ZH020 写 $e_B(\theta)=\bar R+\theta\operatorname{Var}(R)/2+\theta^2\mathbb E[(R-\bar R)^3]/6+\theta^3\mathbb E[(R-\bar R)^4]/24+\cdots$，$R$ 是交付过程的统计量，原文未指定观测窗和矩母函数。若对数矩母函数是所用定义，第四累积量涉及减去 $3\operatorname{Var}(R)^2$，重尾下还须核查该展开存在。原文“各阶中心矩随时延差一起升高”的声称缺条件。REVIEW-016。[ZH020 第 4–5 页](../../extracted/ZH020.md#pdf-第-4-页) · [有效带宽原式](../../extracted/assets/ZH020/p004-18.png)

## 前置与关联

[发送调度](multipath-scheduling.md)、[连接级重排](multipath-reassembly.md)、MATH-001、MATH-003–005。
