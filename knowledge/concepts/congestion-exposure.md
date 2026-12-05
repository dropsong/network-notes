# NET-052 拥塞暴露、确认与网络审计

别名：ConEx、RFC7713、Accurate ECN、ECN nonce、拥塞成本。

- **信号回路 · UNREVIEWED**：交换节点标记数据，receiver 向 sender 回显拥塞信息，sender 在后续数据中对网络暴露相应拥塞量，运营域对上下游信号作时间尺度一致的审计并决定策略。普通 ECN 使发送端知道路径上的拥塞事件，ConEx 增加面向网络的暴露，Accurate ECN 能提升端间计数可见性，三者可以互补。ECN nonce 的审计参与者、局部部署和计数语义与 ConEx 不同。RFC3540/7713 与《Congestion Control Principles》《Safe Congestion Control》由资料引作核查入口。REVIEW-083。[ZH011 第 1–3 页](../../extracted/ZH011.md#pdf-第-1-页)
- **可审计性 · UNREVIEWED**：文中 IP 隧道示例将内层 Not-ECT 流在受控段外层置 ECT，再在出口将有 CE 且内层 Not-ECT 的数据按策略处置并计数。区分标记代理、真实已丢包和接入策略，是否适用依隧道 ECN 规则。计数要处理聚合、采样时间、路径不对称与上报延迟。评论指出诚实汇报、运营差别待遇与信任边界问题，可用于分别讨论激励、治理和可观测性。版本及部署史依引用材料的时点。REVIEW-083。[ZH011 第 2–4 页](../../extracted/ZH011.md#pdf-第-2-页)

## 前置与关联

[ECN 与队列](active-queue-management.md)、[效用与价格](congestion-utility.md)、[增量部署](protocol-deployment-and-ossification.md)、MATH-013。
