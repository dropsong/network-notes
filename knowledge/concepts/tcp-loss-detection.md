# NET-035 TCP 丢包判定、探测与恢复触发

别名：累计 ACK、SACK scoreboard、RACK、TLP、PTO、NCR、虚假重传。

- **序列空间与时间线 · UNREVIEWED**：累计 ACK 给最早缺口前的连续边界，SACK 报告部分非连续区间。此前提允许选择性恢复并帮助区分乱序，接收端 reneging 的可能性使发送端在累计 ACK 前保留数据。RFC3517/6675 使用序列空间证据，引用 RACK 草案的 1–10 例中 3、5、7 已 SACK，在指定 DupThresh 及时间窗启发式下，传统分支判 1、2 为 lost，RACK 分支还判 4、6。RACK 以最后发送的已确认实例作为时序证据，较早发送的未确认段在重排容忍窗过去后才给丢失推断。FACK 以高序号为线索，两者在有重传时可分离。原文讨论约 $\min RTT/4$ 到 SRTT 的重排窗、DSACK 调节及 Link ARQ、变路与并行处理引起的乱序。REVIEW-059。[ZH107 第 1–3 页](../../extracted/ZH107.md#pdf-第-1-页) · [ZH083 第 2–5 页](../../extracted/ZH083.md#pdf-第-2-页)
- **探测与最末兜底 · UNREVIEWED**：尾丢时缺少后续 ACK 证据，TLP 设探测时钟，用可用的新数据或重发作为探针，引出 ACK/SACK 后再由丢包标记完成恢复；RTO 是独立的最终超时和回退机制。ZH048 以 PTO 约 $2\,\mathrm{SRTT}$ 和单段待确认时的 delayed ACK 容忍为例，提出 thin stream 在途阈值取 $\mathrm{inflight}<\mathrm{reordering}+1$，并激进替换本地定时。原文把多种尾丢图样列为可覆盖，也说明无有效 ACK 回流或 probe 失败时会退到 RTO。文中用 RFC5682 指代传统 RTO，有待核对该编号与 F-RTO 的区别。ZH049 另提无 SACK 时探最早未确认序号而非窗尾，并主张可取消传统 RTO。无 ACK、探针重传丢失、反向拥塞及持续乱序允许否证这种替换的普适性。REVIEW-059。[ZH048 第 1–3、5 页](../../extracted/ZH048.md#pdf-第-1-页) · [ZH049 第 1–2 页](../../extracted/ZH049.md#pdf-第-1-页)
- **历史与实现 · UNREVIEWED**：ZH107 记载某时期 tcp_recovery 位图，0x1 启用 RACK、0x2 固定重排窗、0x4 禁用 DUPACK 相关启发。ZH043 对照 Linux 3.10 的 dupack、FACK、薄流和 Early Retransmit 分支与 2025 年 net-next 的只检查 lost_out 路径，记载 2018 年缺省禁用 RFC6675 与后来的删除。ZH049 则强调无 SACK 分支的 Reno 兼容。历史代码删除、RACK 的 dupthresh 启发式、无 SACK 兼容和 RFC 继续有效分别核对。可移植性和版本边界需查所引提交。REVIEW-059。[ZH043 第 1–4 页](../../extracted/ZH043.md#pdf-第-1-页) · [ZH107 第 1 页](../../extracted/ZH107.md#pdf-第-1-页) · [ZH049 第 1 页](../../extracted/ZH049.md#pdf-第-1-页)
- **NCR 和确认方案 · UNREVIEWED**：让额外到达的 SACK 逐步换成有限的新发送，为乱序留下观察时段。整理设原窗 $W$，每交付一段允许发 $p$ 段，累计 $S$ 后近似在途 $W-S+pS$。原文有效阈值用 $1/(1+p)$，举 $p=1/2$ 和 1 对应 $2/3$ 和 $1/2$；若条件写成累计观察进度 $S+pS\ge W$ 才可直接得到 $S\ge W/(1+p)$，原文 $S\ge\alpha(W+pW)$ 单独不能解 $\alpha$。NCR 的判前宽容与 PRR 的判后调速分别处理。ZH083 以 NAK 重报连续序列中可见缺口，最后一个包和 ACK/NAK 自身丢失仍需完成条件。REVIEW-060。[ZH048 第 3 页](../../extracted/ZH048.md#pdf-第-3-页) · [NCR 原式](../../extracted/assets/ZH048/p003-01.png) · [ZH083 第 5–6 页](../../extracted/ZH083.md#pdf-第-5-页)

## 前置与关联

[接收重排](multipath-reassembly.md)、[RTT 样本和定时](tcp-rtt-timers.md)、[恢复发送预算](proportional-rate-reduction.md)、MATH-001、MATH-021。
