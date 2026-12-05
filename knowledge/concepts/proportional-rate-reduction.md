# NET-036 PRR 的恢复阶段发送预算

别名：Proportional Rate Reduction、PRR-CRB、PRR-SSRB、packet conservation。

- **状态和两分支 · UNREVIEWED**：以相同数据量单位记录恢复起始在途 $F=\mathrm{RecoverFS}>0$、目标 $S=\mathrm{ssthresh}$、本次净新交付 $\Delta D=\Delta\mathrm{snd.una}+\Delta\mathrm{SACKd}$、累计交付 $D$、已发 $O$、当前估计在途 $P$。SACKed 转入累计 ACK 时需按净变动计算以免重复。若 $P>S$，可发 $K=\lceil DS/F\rceil-O$，因而 $K+O\approx \beta D$，$\beta=S/F$。按当前允许发送量及非负边界使用，短时受舍入和实际可用报文限制。若 $P\le S$，则 $K=\min(S-P,L)$，CRB 的 $L=D-O$，SSRB 的 $L=\max(D-O,\Delta D)+\mathrm{MSS}$。二者在恢复落后和可追赶时有不同发送限度。图中灰线是累计交付增量，黑线的停顿示预算尚未到达下一次发送阈值。[ZH078 第 1–3 页](../../extracted/ZH078.md#pdf-第-1-页) · [时序图](../../extracted/assets/ZH078/p002-01.png)
- **估计误差和退出 · UNREVIEWED**：Linux 片段用在途估计 $\mathrm{packets\_out}-\mathrm{sacked\_out}-\mathrm{lost\_out}+\mathrm{retrans\_out}$，与等待累计 ACK 的总量有别。标记大量丢失可使 $P$ 快降为目标以下。ZH078 以窗口 5000、按半减 2500、链路容量对应窗降至 5 的例说明退出恢复时回设 ssthresh 可能超过新的交付速度。PRR 控制恢复中的发包预算，“一次性识别新容量”和退出策略还依赖实际估计、版本及具体拥塞控制。引 RFC6937 及 Linux tcp_cwnd_reduction 留后核。REVIEW-060。[ZH078 第 2–3 页](../../extracted/ZH078.md#pdf-第-2-页)

## 前置与关联

[在途量与反馈](transport-metrics.md)、[窗口减小](aimd-window-process.md)、[TCP 丢包证据](tcp-loss-detection.md)、MATH-001、MATH-014。
