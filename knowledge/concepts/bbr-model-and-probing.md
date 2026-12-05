# NET-026 BBR 的模型观测、探测状态与在途约束

别名：BtlBw、RTprop、ProbeBW、ProbeRTT、pacing gain、cwnd gain。最优工作点的解释见 [NET-016](power-metric.md)，共存与缓冲比较见 [NET-027](bbr-coexistence.md)。

- **模型与反馈 · UNREVIEWED**：BBR 用 ACK 导出的交付速率与 RTT 样本维护带宽最大滤波和 RTT 最小滤波；理想单连接的管道量为 $\widehat B\widehat R_{\min}$。速率控制用 $g_p\widehat B$，窗口按增益和最近反馈限制在途。Startup 探测，Drain 回退，ProbeBW 交替测试并释放积压，ProbeRTT 降在途以获取低排队样本。资料引述某早期配置含 ProbeBW 1.25 上探、0.75 回退、8 轮周期、最大滤波约 10 轮、最小滤波约 10 s、cwnd gain 2 以容纳确认延迟和保障平稳发送，需按版本区分。截取 maxBW 和 minRTT 时可能处于不同负载，不能当作同一时刻的已达工作点。[PAPER002 第 24–26 页](../../extracted/PAPER002.md#pdf-第-24-页) · [ZH072 第 1–5 页](../../extracted/ZH072.md#pdf-第-1-页) · [ZH111 第 1–3 页](../../extracted/ZH111.md#pdf-第-1-页)
- **发送与网络排队 · UNREVIEWED**：ZH060 认为 ProbeRTT 暂时降低网络在途时可能积压应用待发数据。ZH070 的评论区讨论包发送到确认的 RTT 与应用已准备到接收的完成时长，两者对发送前等待的统计不同。判断总体时延需同时观察应用供给、发送队列、设备队列、前向瓶颈和逆向 ACK。网络队列变浅不能单独证明端到端期限改善，持续流与交互流也应分开。[ZH060 第 1 页](../../extracted/ZH060.md#pdf-第-1-页) · [ZH070 第 3–4 页](../../extracted/ZH070.md#pdf-第-3-页)
- **v2/v3 资料的版本口径 · UNREVIEWED**：ZH073 转引的草案把 `inflight_hi` 用于探测中观测丢包后的长期在途界，把 `inflight_lo` 用于近期交付过程的短期安全界；“lo” 是较低的安全上限。转述的伪码，在 ProbeUP/Refill 的高丢包事件用 $\max(\text{inflight},\mathrm{BDP}(1-\beta))$，在其外任意丢包用 $\max(\mathrm{inflight}_{latest},\mathrm{inflight}_{lo}(1-\beta))$。同文谈 ProbeUP 的上界增加、Drain/Cruise、约 2 s 或 BDP 轮的探测尺度、2% loss 阈值，以及更新长期界的条件。原文的 v2/v3 合并叙述及 2% 数值都须按提交或 draft 版本复现。将长期与短期上界简单等同 Reno/CUBIC 或把锯齿面积等同公平，缺乏定义和对照。REVIEW-042。[ZH073 第 1–4 页](../../extracted/ZH073.md#pdf-第-1-页)
- **测量观察 · UNREVIEWED**：ZH073 引 *BBR vs. BBRv2: A Performance Evaluation*，图在 RTT 100 ms、500 Mb/s、2 MB buffer、5 min 条件下比较 0% 和 2% 随机丢包，后者多次越 loss 界、长期限制下移。图横轴为 ACK 数，纵轴按图为 packets，不能把轨迹值直接当连续速率。文章用 2000 段缓冲推一次丢失每周期、分档计算 $5500\cdot0.85/\sqrt{40}$ 与图对照，这是估算，队列容量本身不能指定丢包率。文中讨论提高 long-term bound 或阈值会改变吞吐和公平，广泛性保留待审。[ZH073 第 3–4 页](../../extracted/ZH073.md#pdf-第-3-页) · [论文对照原图](../../extracted/assets/ZH073/p003-01.png)
- **部署口径 · UNREVIEWED**：ZH070 与 ZH013 讨论缺省算法应考虑兼容、反馈鲁棒性、异类公平、标准化、站点拓扑；举单跳 netem + iperf 的单流测法与真实边缘网络评估作对照，引用 *Evaluating BBRv2 on the Dropbox Edge Network*。B4 是部署论述线索，版本、系统配置与部署历史需查正式记录。作者对“仅单流适用”、CUBIC 可分线性、BBR 研究状态的评论不据此视为验证结果。REVIEW-042。[ZH070 第 1–4 页](../../extracted/ZH070.md#pdf-第-1-页) · [ZH013 第 3–5 页](../../extracted/ZH013.md#pdf-第-3-页)

## 前置与关联

[NET-009 指标](transport-metrics.md)、[NET-010 缓冲](buffering-layers.md)、[NET-014 pacing](pacing-burst.md)、[NET-016 最优点](power-metric.md)、MATH-011。
