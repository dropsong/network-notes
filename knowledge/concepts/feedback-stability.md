# NET-024 反馈稳定性、离散步长与延迟

别名：有界性、局部渐近稳定、反馈时延、离散对偶迭代、Jury 判据。速率公平、队列有界、稳态最优、从扰动恢复与真实网络可用性是不同的目标。

- **一维梯度模型 · UNREVIEWED**：ZH037 从可微严格凹目标 $U(x)$ 的内点驻点 $U'(x^*)=0$ 出发。连续式 $\dot x=\gamma U'(x)$ 在线性化中令 $H=-U''(x^*)>0$，误差满足 $\dot e=-\gamma He$，$e(t)=e_0e^{-\gamma Ht}$。离散式 $x_{k+1}=x_k+\gamma U'(x_k)$ 同样线性化得 $e_{k+1}=(1-\gamma H)e_k$，解 $e_k=(1-\gamma H)^ke_0$；$0<\gamma H<1$ 单调，$1<\gamma H<2$ 衰减摆动，$\gamma H>2$ 交替放大，$\gamma H=2$ 在线性模型临界。全局动态及边界行为需另外论证，数值离散和真实事件系统也需要尺度映射。REVIEW-038。[ZH037 第 5–6 页](../../extracted/ZH037.md#pdf-第-5-页)
- **价格模型 · UNREVIEWED**：单瓶颈容量 $C$，源端即时找 $U'(x)=\lambda$，链路 $\dot\lambda=\mu(x(\lambda)-C)$。在正内点 $x=C$，定义斜率 $S=-x'(\lambda^*)>0$。无延迟的离散式 $\lambda_{k+1}=\lambda_k+\mu(x(\lambda_k)-C)$ 对应误差 $(1-\mu S)e_k$，条件 $0<\mu S<2$。滞后一轮以 $x(\lambda_{k-1})$ 替换，得 $e_{k+1}=e_k-\mu S e_{k-1}$、特征式 $r^2-r+\mu S=0$；Jury 三约束在这里合并为 $0<\mu S<1$。对于 $U=-1/x$，$x(\lambda)=\lambda^{-1/2}$、$S=1/(2\lambda^{3/2})=x/(2\lambda)$。取正部的投影、分路径多变量、更多延迟、不同 RTT 和反馈采样未在这组局部条件中建模。原文将其用于理解步长放大、全局同步及浅缓存，不直接证明 Reno 的稳定边界。[ZH037 第 7–9 页](../../extracted/ZH037.md#pdf-第-7-页)
- **设计论述 · UNREVIEWED**：作者以 1986 拥塞崩溃和重传的拥塞正反馈强调稳定性优先，并在分布式场景引用 CAP/FLP 类比可用性与收敛。早期 TCP 重传、现代拥塞避免、公平和分布式一致性各有事件与已知条件。ZH125 另以流入流出后的份额自调节类比局部时延反馈及全局公平。随高反馈时延、步长或观测失真恶化的方向性判断要与线性化结论区分。REVIEW-038。[ZH037 第 1–2、5、9 页](../../extracted/ZH037.md#pdf-第-1-页) · [ZH125 第 1–3 页](../../extracted/ZH125.md#pdf-第-1-页)

## 前置与关联

[NET-019 NUM](congestion-utility.md)、[NET-020 窗口公平](aimd-fairness.md)、MATH-006、MATH-016。
