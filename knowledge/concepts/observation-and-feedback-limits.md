# NET-050 端到端观测、误差与反馈时标

别名：测量扰动、反馈陈旧、条件估计、Fisher 信息、Jensen、排空时长。

- **观测模型 · UNREVIEWED**：ZH007 记状态 $X(t)>0$（较小为好）、测量 $\hat X$、有符号残差 $\epsilon=\hat X-X$、策略 $U=f(\hat X)$、性能 $Y=g(U)$。原文同时描述时变和局部平稳，将测量误差拆成延迟 $|X(t_3)-X(t_2)|$、探测对未扰动状态的改变估计、随机误差。非零反馈延迟并不保证两个状态值不等，探测增量取决于实际竞争。各绝对误差需要与有符号分解区分；若独立有符号分量方差相加，相关情形有协方差。非退化零均值随机变量不能恒正。Cramér–Rao 下界要先明确似然、被估参数、样本和正则性，不能只从 $X(t)$ 随机推出统一正界。REVIEW-080。[ZH007 第 1–3 页](../../extracted/ZH007.md#pdf-第-1-页)
- **性能推导的反例 · INCORRECT**：原文以 $Y$ 严格递减推出 $\mathbb E[Y(\hat X)]<Y(X)$，并用方差下界推定固定损失 $k\sigma_{\min}^2$。单调性对 Jensen 的方向无决定作用。取 $Y(x)=e^{-x}$、状态 $x>a>0$，误差等概率为 $\pm a$，则 $\mathbb E Y(x+\epsilon)=Y(x)\cosh(a)>Y(x)$。若 $\mathbb E[\epsilon\mid X]=0$ 且 $Y''\le-2k<0$ 在取值区间统一成立，则二阶界才给 $\mathbb E[Y(\hat X)\mid X]\le Y(X)-k\mathbb E[\epsilon^2\mid X]$。若要比较真实状态下的最优控制，应写 $J(X,U)$ 与 $\max_U J(X,U)$，后者的点态比较来自优化定义，严格损失、可观测性和网络物理上界还需另外证据。REVIEW-080。[ZH007 第 2–4 页](../../extracted/ZH007.md#pdf-第-2-页) · [Jensen 原式](../../extracted/assets/ZH007/p003-09.png)
- **统计范围 · UNREVIEWED**：ZH007 转引 Floyd/Paxson《Why We Don't Know How To Simulate The Internet》§7，列昼夜模式、聚合长程依赖、会话级泊松及非泊松的会话内连接。采样需要明示量、时空边界、负载与应用代际；同一时点的异常不能由总体分布完整归因。ZH012 扩展早期电话/分组交换和现代流量变化，称中央极限定理推出泊松、排队论不含重尾。两者均过广，分开稀疏点过程极限、服务模型与实际流的边际/依赖。REVIEW-081。[ZH007 第 4–6 页](../../extracted/ZH007.md#pdf-第-4-页) · [ZH012 第 1–2 页](../../extracted/ZH012.md#pdf-第-1-页)
- **反馈时长 · UNREVIEWED**：ZH130 第 3 页截图把反馈周期远大于 buffer 排空期视为当前拥塞信号陈旧的原因，提到提高带宽时排空更快但 RTT 可不变。若净排空速率 $C-a>0$，以 $B/(C-a)$ 估算当前 $B$ 的寿命，比较反馈时间和负载变化时长。单个已结束的微突发与重复拥塞的统计反馈应分别评估。原文的“增长一个端点增加 $n$ 对端点关系”，累计是二次量级而非指数；每对并行流数与业务流形仍需额外模型。Swift、CUBIC、BBR/B4 的用途是作者对照，接收驱动的 Homa、ExpressPass、pHost 见评论。REVIEW-081。[ZH130 第 1–5 页](../../extracted/ZH130.md#pdf-第-1-页) · [第 3 页原图](../../extracted/assets/ZH130/p003-01.png)

## 前置与关联

[反馈稳定性](feedback-stability.md)、[串联瓶颈观测](parking-lot-observability.md)、[流量聚合](traffic-aggregation-limits.md)、MATH-027。
