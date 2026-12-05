# NET-034 TCP RTT 采样、延迟确认与重传计时

别名：Jacobson/Karels、VJ-Style、Karn、SRTT、RTTVAR、RTO、Delayed ACK。

- **估计状态与顺序 · UNREVIEWED**：令 $a$ 为 SRTT、$m$ 为有效 RTT 样本、$e=m-a$。把 $(1-g_1)a+g_1m$ 写成 $a+g_1e$，以更新前的 $a$ 得绝对残差，$v^+=v+g_2(|e|-v)$，$a^+=a+g_1e$，典型 $g_1=1/8,g_2=1/4$。以 $A=8a,V=4v$ 保存定点状态，$A^+=A+e$、$V^+=V+(|e|-V/4)$，再由 $A^+/8+V^+$ 算原始超时估计。ZH120 第 2 页先给以 8 缩放的偏差片段，后给以 4 缩放的片段，必须按同一组缩放解释。规范型写法还区分计时器粒度 $G$、$\max(G,4v)$、下界和超时回退。VJ 原始论文与 Zhang86 是资料所引的复核线索。REVIEW-057。[ZH089 第 1–3 页](../../extracted/ZH089.md#pdf-第-1-页) · [ZH120 第 1–2 页](../../extracted/ZH120.md#pdf-第-1-页)
- **偏差解释的矛盾 · UNREVIEWED**：样本向量满足 $\|e\|_1\ge\|e\|_2$。其归一化的平均绝对偏差 $\|e\|_1/n$ 却不大于 RMS $\|e\|_2/\sqrt n$。零均值正态满足 $\mathbb E|e|=\sigma\sqrt{2/\pi}$，$\sigma=\sqrt{\pi/2}\,\mathbb E|e|$。故四倍 EWMA 绝对残差不等同四倍标准差，99.993666% 是正态双侧四标准差覆盖率，不能由未归一化范数推成超时覆盖率。ZH089 的公式还把有符号 $e$ 与绝对偏差并写作 mdev，需要分开。REVIEW-057。[ZH089 第 1–2 页](../../extracted/ZH089.md#pdf-第-1-页) · [RTO 原式](../../extracted/assets/ZH089/p002-02.png) · [ZH120 第 1 页](../../extracted/ZH120.md#pdf-第-1-页)
- **慢启动例子的局部订正 · INCORRECT**：ZH120 设 $R_{i+1}=2R_i$、$V_i=R_i-R_{i-1}=R_i/2$，原页写 $R_i+R_i+4V_i=3R_i>2R_i>R_{i+1}$。照字面相加为 $4R_i$，且末项是等号。若第一处 $R_i$ 为重复项且使用 $R_i+4V_i$，则该代理式为 $3R_i>R_{i+1}$，实际 SRTT 与平滑偏差仍需要按递推计算。第 3 页另给每 ACK 计数积到窗口规模换一次加窗的定点技巧，需对齐 ACK 字节或包的计数。REVIEW-057。[ZH120 第 3 页](../../extracted/ZH120.md#pdf-第-3-页) · [慢启动原式](../../extracted/assets/ZH120/p003-03.png)
- **样本判定 · UNREVIEWED**：同一序号重传后，累计 ACK 未必说明原发或重发哪次到达。Karn 的保守采样跳过有歧义的重传，时间戳可在条件允许时辅助取样与 Eifel 检查。延迟 ACK 和捎带 ACK 减少反向报文，但延迟、反向排队与正向排队共同进入往返采样。首/末被确认包、短段与接收端快速应答是启发式，Nagle 与 delayed ACK 的交互依应用写入和实现。时戳回绕和 PAWS 用途、历史 Echo/Echo Reply option 及选项空间保留。ZH029 的恢复完成时长可作为另一个控制信号，代入协议 SRTT 需处理可辨识性。REVIEW-041、REVIEW-058。[ZH083 第 3–5、9 页](../../extracted/ZH083.md#pdf-第-3-页) · [ZH089 第 2–3 页](../../extracted/ZH089.md#pdf-第-2-页) · [ZH056 第 1 页](../../extracted/ZH056.md#pdf-第-1-页) · [ZH029 第 1 页](../../extracted/ZH029.md#pdf-第-1-页)
- **定时粒度与实现 · UNREVIEWED**：原文讨论 Linux 常见约 200 ms 的 min RTO、40 ms 和 200 ms 的 delayed ACK 实现例，及其同 RFC1122 上界的区别。全局、按路由、套接字和单时刻的配置作用域不同。ZH083 用微秒级 incast 和毫秒级重传唤醒对齐说明重复同步风险，并提议加入随机抖动。毫秒与微秒相差 $10^3$，不是 1000 个数量级。本地发送端计时器内部精度与报文时戳协商分开。REVIEW-058。[ZH048 第 1–3 页](../../extracted/ZH048.md#pdf-第-1-页) · [ZH083 第 3–5 页](../../extracted/ZH083.md#pdf-第-3-页)

## 前置与关联

[往返时延](transport-metrics.md)、[平滑与检测](transport-quality-indices.md)、[丢包判定](tcp-loss-detection.md)、MATH-011、MATH-021。
