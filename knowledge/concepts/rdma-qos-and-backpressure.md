# NET-042 RDMA 队列调度、PFC 与端到端反馈

别名：rail、PG、headroom、XOFF/XON、CNP、DCQCN、Path-aware Flow Control。

- **队列和分类 · UNREVIEWED**：rail 图连接同编号网卡与同一 leaf，跨 leaf 走 spine，多个入口也可能竞争同一出口。队列一般是共享缓存上的描述符逻辑，独立程度受共享池约束。IP Traffic Class 的高六位是 DSCP，低两位 ECN。资料例 106 即 $(26\ll2)\mathbin{\vert}2$，DSCP 26、ECT(0)，在所述 trust 策略映到优先级 3。每跳重做分类，IB 可用 SL 到 VL 的映射。SP 优先选当下非空的高优先级，DWRR 用赤字计数按权重服务其他活跃队列。CNP 置独立低流量的 SP 类可缩短反馈延时，饥饿界需流量包络。图例 AllReduce 与 MoE 分队列及 NCCL/GIN 的标签配置依设备和版本。REVIEW-066。[ZH003 第 1–6 页](../../extracted/ZH003.md#pdf-第-1-页) · [共享缓冲图](../../extracted/assets/ZH003/p002-02.png)
- **逐跳保护与端到端控制 · UNREVIEWED**：PFC 在下游 ingress PG 到 XOFF 时暂停上游某优先级，到 XON 恢复；headroom 至少考虑 $C\tau+B_{\rm burst}$ 的净残余输入尺度，$\tau$ 含控制送达、在途传播和响应。暂停可保护局部缓存，也可形成受害流、拥塞扩散和循环等待。DCQCN 从交换机 CE 经接收 RNIC 发 CNP，使源降速并恢复，反馈跨剩余正向路径和反向路径，时标一般较逐跳反馈长且未必恰等于一 RTT。ZH001 将 DCQCN 归到 AIMD，并将 TIMELY 放在基于 RTT 的对照；速率更新与版本细节需看各自原文。ZH031 另提固定逻辑和硬件时间戳对稳定处理时长的作用。REVIEW-066。[ZH003 第 4–6 页](../../extracted/ZH003.md#pdf-第-4-页) · [ZH004 第 2–4 页](../../extracted/ZH004.md#pdf-第-2-页) · [ZH001 第 4 页](../../extracted/ZH001.md#pdf-第-4-页) · [ZH031 第 3–4 页](../../extracted/ZH031.md#pdf-第-3-页) · [ZH118 第 2–4 页](../../extracted/ZH118.md#pdf-第-2-页)
- **FCC · UNREVIEWED**：veRoCE 的 FCC 提出带内 BECN 和独立 CNP，后者可保留 ACK 合并。主动探测记 $Tx_1,Rx_1,Tx_2,Rx_2$，用同端差分 $(Rx_2-Tx_1)-(Tx_2-Rx_1)$ 排除响应端处理间隔，需时钟尺度可比。多路径可独立监控每条路径的速率/CC 上下文，也可连接总速率加轮询。若均分到 $M$ 条容量 $C_i$ 的路径，总速率上界为 $M\min_i C_i$，原文“收敛到最慢路径”需区分每径预算与连接总量。慢路径检测以到包 PSN 落后程度为线索，顺序差还与发送批及重传有关。REVIEW-066。[WX002 第 6、13–15 页](../../extracted/WX002.md#pdf-第-6-页) · [ZH010 第 3–4 页](../../extracted/ZH010.md#pdf-第-3-页)
- **背压变体与代价 · UNREVIEWED**：ZH077 提议超时有损回退、限制暂停跳数、预测阈值、绕行或 SSD/NVMe 后备缓存，分别增加丢弃、改路和本地存储的状态/等待。ZH090 以 N1→N4→N11 记录并回传路径，匹配路径区间以减少被连带暂停的流；改路时数据携带旧路径、缓存去向、路径 ID 大小、反压的解锁规则尚需说明。ZH117 第 7 页争论链路 FEC 或 ARQ 能否替 PFC，误码丢失与下游无处存放的拥塞丢失须分开；恢复负载仍需带宽与缓冲。REVIEW-067。[ZH077 第 1–3 页](../../extracted/ZH077.md#pdf-第-1-页) · [ZH090 第 1–3 页](../../extracted/ZH090.md#pdf-第-1-页) · [路径回传图](../../extracted/assets/ZH090/p002-01.png) · [ZH117 第 7 页](../../extracted/ZH117.md#pdf-第-7-页)

## 前置与关联

[流控作用域](flow-control-scopes.md)、[ECN](active-queue-management.md)、[恢复与编码](loss-repair-and-coding.md)、MATH-001、MATH-006、MATH-022。
