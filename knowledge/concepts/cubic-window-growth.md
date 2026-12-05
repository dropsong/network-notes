# NET-022 CUBIC 的窗口曲线、探测与 Reno 友好

别名：三次增窗、$W_{\max}$ 锚点、TCP friendliness、时间驱动增长。

- **曲线与单位 · UNREVIEWED**：ZH040 以拥塞事件后时间 $t$（s）、上次窗峰 $W_{\max}$、扣减比例 $\beta$、三次系数 $C_{\rm cub}$（包每立方秒）给 $W_{\rm cub}(t)=C_{\rm cub}(t-K)^3+W_{\max}$，减窗后 $W(0)=(1-\beta)W_{\max}$，反解 $K=(\beta W_{\max}/C_{\rm cub})^{1/3}$。$W'=3C_{\rm cub}(t-K)^2$ 在锚点两边为正，$W''=6C_{\rm cub}(t-K)$ 在锚点前负后正。原文用“渐缓逼近已知峰、越过后逐步探测容量”描述，并称基于时间的目标增长可缓和 RTT 不公平。原文文字对二阶导的顺序与曲线不合，RTT 公平的强结论留待与协议规范和实验核查。REVIEW-036。[ZH040 第 1–2 页](../../extracted/ZH040.md#pdf-第-1-页) · [曲线原图](../../extracted/assets/ZH040/p002-01.png)
- **Reno 匹配 · UNREVIEWED**：原文用 $W\propto\sqrt{\alpha(2-\beta)/(2\beta p)}$ 与 Reno 的 $\sqrt{3/(2p)}$ 对齐，得 $\alpha=3\beta/(2-\beta)$，再以每 RTT 增 $\alpha$ 形成 $W_{\rm reno}=(1-\beta)W_{\max}+[3\beta/(2-\beta)]t/R$，取两曲线较大的作为友好区的目标。原书写的分段条件用同一 $W$ 做比较，需明确条件里的 $W$ 是三次候选。规范中的 $\beta$ 可能表示保留比而非扣减比例，RFC 版本、ACK 驱动变更、fast convergence 另核。ZH001 将 CUBIC 和线性增窗 Reno 共同纳入反馈鲁棒性论述，模型差异留 REVIEW-035、REVIEW-036。[ZH040 第 3–4 页](../../extracted/ZH040.md#pdf-第-3-页) · [ZH001 第 1 页](../../extracted/ZH001.md#pdf-第-1-页)

## 前置与关联

[NET-021 窗口过程](aimd-window-process.md)、[NET-020 反馈公平](aimd-fairness.md)、MATH-010、MATH-014。
