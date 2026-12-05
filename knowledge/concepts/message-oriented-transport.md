# NET-055 消息、字节流与请求完成语义

别名：RPC、HTTP request/response、Homa、跨流 HoL、消息 ID、请求时限。

- **HTTP 版本对照与设计 · UNREVIEWED**：ZH110 引 RFC2068 §1.4 的可靠下层要求，提出每对 Request/Response 以 Message ID 识别，消息再拆包。HTTP/1.1 流水线会因响应顺序出现应用层 HoL，HTTP/2 帧可多流交错但单 TCP 字节流丢失仍挡住多个流，HTTP/3 经 QUIC 将字节顺序约束分在各流。无应用会话状态不消除认证、流控、完成、重试或大消息的部分交付。单个短请求丢失没有足够的后续包帮助快速判定，需要时钟或其他信号。Homa 的接收驱动与论文 §3.7 的双边重试是资料所引线索。REVIEW-087。[ZH110 第 1–5 页](../../extracted/ZH110.md#pdf-第-1-页) · [ZH083 第 6–7 页](../../extracted/ZH083.md#pdf-第-6-页)
- **地址、顺序与并行 · UNREVIEWED**：ZH082、ZH057 对比 socket 隐藏字节序号与远程地址映射的独立块，同一逻辑消息可以有分段长度、独立位置和完成条件。映射、队列、同步和 API 分离有助跨核处理，不同流或包亦可在标准 socket 的实现中并发处理部分阶段。MPTCP subflow 是独立的传输连接，flowlet 是基于发送时序的流内片段。ZH035 以交互密度区分短请求时限和大块吞吐，游戏图假定并行的必须片段最后一份达到才能完成。REVIEW-087。[ZH057 第 1–3 页](../../extracted/ZH057.md#pdf-第-1-页) · [ZH082 第 1–3 页](../../extracted/ZH082.md#pdf-第-1-页) · [ZH035 第 1–3 页](../../extracted/ZH035.md#pdf-第-1-页) · [游戏转发图](../../extracted/assets/ZH035/p001-03.png)
- **同一服务语义下的比较 · UNREVIEWED**：ZH088 的一段未丢报文例中走相同 IP 路径且已建连时，UDP 与 TCP 传播时延相同，处理和交付取决于协议。丢失样本应区分未交付、条件完成时间与超时；原文 $(n-1)RTT+0.5RTT$ 只适合固定等间隔尝试且往返对称的代理，实际有 RTO 回退、ACK 等待和路径异构。实时媒体可用 RTP/RTCP 的时间戳和反馈，传输拥塞、重排、I/P 帧恢复与播放期限按需求取舍；重复 DNS 查询例依操作幂等。ZH085 主张 TCP 加播放缓冲以简化流媒体，低时限或交互性更强时需另看迟到率和缓冲预算。REVIEW-087。[ZH088 第 1–2 页](../../extracted/ZH088.md#pdf-第-1-页) · [ZH085 第 1–4 页](../../extracted/ZH085.md#pdf-第-1-页)

## 前置与关联

[流控和媒体](flow-control-scopes.md)、[连接级重排](multipath-reassembly.md)、[传输复用](transport-layering-demux.md)、MATH-008。
