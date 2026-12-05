# NET-037 TCP 连接状态、半关闭与 TIME-WAIT

别名：四元组、三次握手、LAST-ACK、FIN-WAIT、2MSL、RST。

- **连接与释放 · UNREVIEWED**：握手用合并的 SYN/ACK 交换双向的起始序号和能力，FIN 表示一个方向字节流的结束。主动关闭侧在 FIN 已被确认而尚未收到对侧 FIN 时处于 FIN-WAIT-2，在收到有效 FIN 并确认后进入 TIME-WAIT；被动关闭侧发自己的 FIN 后可能在 LAST-ACK 等最后 ACK。典型时序中，最后 ACK 丢失后重传的 FIN 由 TIME-WAIT 一侧再次确认并延续等待。相同四元组新旧报文区分及完成最后应答是两项不同的目的，状态图也应考虑同时关闭和有限重试。REVIEW-061。[ZH080 第 1–2 页](../../extracted/ZH080.md#pdf-第-1-页) · [FIN 和 ACK 时序图](../../extracted/assets/ZH080/p001-01.png) · [ZH083 第 6–7 页](../../extracted/ZH083.md#pdf-第-6-页)
- **计时与工程取舍 · UNREVIEWED**：MSL 表示对单段生存时间的界，不能直接界定每次重发之间的间隔。原图假定 FIN 重传超时不超过 2MSL，评论指出重传间隔可以超过这一窗口，并引 Linux 关于预计 RTO 与优雅关闭的注释。RST 是中止语义，应用是否保有尾部数据、是否已持久化和资源回收成本需分开比较。将 MSL 置零或普遍用 RST 是原作者建议，需链路、实现及应用语义支持。连接数量问题还和本地端口分配及中间设备状态相关。REVIEW-061。[ZH080 第 1–2 页](../../extracted/ZH080.md#pdf-第-1-页)

## 前置与关联

[RTT 与超时](tcp-rtt-timers.md)、[协议复用与五元组](transport-layering-demux.md)、MATH-001。
