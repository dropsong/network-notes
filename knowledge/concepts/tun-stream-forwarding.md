# NET-054 TUN 数据报转发、字节流分帧与缓冲所有权

别名：TUN/TAP、scatter-gather、sendmsg、环形缓冲、长度前缀、批量转发。

- **分帧和批次 · UNREVIEWED**：TUN 读取 IP 数据报，TAP 的单位是二层帧，TCP socket 按字节读写。ZH052 用 2 字节长度前缀和数据报组成记录。离散 MemoryBlock 经队列转交，用 iovec 和 sendmsg 批量读取各段，不要求连续。接收可在连续缓冲扫描多个记录，尾部半条记录保留到下一次读，用引用交给 TUN 可省重复复制，前提是原存储活到最后消费者释放。图 p006-01 的非阻塞 try again 或 20 个块触发是示意，部分写需推进 iovec 且保留余量，发送前须保留长度字段。REVIEW-086。[ZH052 第 1–6、10 页](../../extracted/ZH052.md#pdf-第-1-页) · [双向批量图](../../extracted/assets/ZH052/p006-01.png)
- **状态及示例缺口 · UNREVIEWED**：双锁队列的空/单元素转换必须保持一致的锁序，原示例入队和出队的嵌套顺序相反。裸模指针的环若用相等表示空，需要空出一个槽或额外状态区分满；按跨边界两段处理，数据写入与游标发布对应 release/acquire 的提供者和获取者。v4 示例在 sendmsg 消费 iovec 前回收到池，存在生命周期冲突，片段还省略错误和非整包处理。资料给的是组织尝试，记录和比较端到端表现时需先有正确的分帧、背压和释放语义。REVIEW-086。[ZH052 第 2、6–10 页](../../extracted/ZH052.md#pdf-第-2-页)
- **工程比较 · UNREVIEWED**：锁等待和内存分配须以包率、批大小、连接数、字节数及临界区时间衡量。连续环的局部性、离散块的所有权交接、splice/tee 的接口适用性、用户态转发的核预算会依场景变化。千兆环境的操作次数还取决于帧长与是否批量，原文十万次每秒不能作上界。REVIEW-086。[ZH052 第 1–2、8–10 页](../../extracted/ZH052.md#pdf-第-1-页) · [ZH066 第 1–3 页](../../extracted/ZH066.md#pdf-第-1-页)

## 前置与关联

[字节流与封包](transport-layering-demux.md)、[主机数据路径](host-network-processing.md)、MATH-001、MATH-028。
