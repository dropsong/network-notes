# NET-051 协议僵化、可观测性与增量部署

别名：Middlebox Ossification、TFO、SCTP、QUIC、DSS、双栈、部署均衡。

- **端点与路径兼容 · UNREVIEWED**：TFO 试图在 SYN 带早期数据，支持端检查机制，部署还要考虑中间设备如何处理未知选项或带数据 SYN，并准备常规握手回退。SCTP 的消息、多流、多宿主有不同服务语义，原文以独立 IP 协议号 132 说明防火墙、NAT 与转发路径可能依赖 TCP/UDP 可见格式。原文年代和覆盖率有待用标准和实测重新对齐。REVIEW-082。[ZH006 第 1–3、5–6 页](../../extracted/ZH006.md#pdf-第-1-页)
- **可见面与权衡 · UNREVIEWED**：QUIC 经 UDP 组织可靠性、流控、拥塞控制、多流和 TLS，传输头的部分内容受保护，仍有公共可见字段。减少中间盒对内部状态的依赖，同时改变中途诊断的信息面，端侧日志、系统开销与 UDP 路径健康都影响部署。ZH045 第 2 页以可改载荷/段界的中间设备和 DSS 校验反映上下层耦合，校验与 GSO/TSO 组合的具体表现分版本记录。Vint Cerf 对网络保持最小内容依赖的访谈是所引历史线索。REVIEW-082。[ZH006 第 2–6 页](../../extracted/ZH006.md#pdf-第-2-页) · [ZH045 第 1–2 页](../../extracted/ZH045.md#pdf-第-1-页) · [ZH085 第 3–4 页](../../extracted/ZH085.md#pdf-第-3-页)
- **增量演进 · UNREVIEWED**：ZH038 以 IPv4/IPv6 双栈、隧道和翻译、SDN/NFV 控制叠层以及局部 veRoCE 说明单组织的部署边界。部署边际收益随可互操作节点数、成本和回退选项变化，趋于停滞是工程观点，不能用来判定普遍演进不可能。ZH082 比较开源试验、标准化与硬件化的双向作用，ZH085 的评论把已用 HTTP/3 的站点作为反例线索。REVIEW-082。[ZH038 第 1–4 页](../../extracted/ZH038.md#pdf-第-1-页) · [ZH082 第 1–3 页](../../extracted/ZH082.md#pdf-第-1-页) · [ZH085 第 3–4 页](../../extracted/ZH085.md#pdf-第-3-页)

## 前置与关联

[协议复用和语义](transport-layering-demux.md)、[MPTCP 版本与卸载](multipath-linux-queues.md)、[消息和请求](message-oriented-transport.md)。
