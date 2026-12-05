# NET-048 交换容量重配置与跨数据中心互连

别名：电路/分组交换、带宽交换、OCS、scale-up/out/across、共享深缓冲、VOQ。

- **可分配资源 · UNREVIEWED**：电路预留的是连接或时隙，分组交换逐包使用共享容量，ZH058 把可重配光连接/带宽槽看作可分配单位。图中两个端口组预算 $C$，固定互联从两端各占 $\delta$ 时外部能力 $2C-2\delta$；动态重配置仍受端口、光波长和物理割，取决于调度变量 $\mathrm{sched}(x)$ 对总外部容量的扣减。OCS 改变电路邻接，控制生效时长、双向确认、故障切换和容量闲置会影响收益。ZH058 评论的 SD-WAN 双向信令约 $2RTT$ 是经验例，不能直接用作 OCS 时标。REVIEW-076。[ZH058 第 1–3 页](../../extracted/ZH058.md#pdf-第-1-页) · [容量配置图](../../extracted/assets/ZH058/p002-01.png)
- **交换实现与寻址 · UNREVIEWED**：ZH050 假设内存事务型互连可按目标地址解码入 VOQ，通用以太网依首部、表项和 QoS 分类，二者都可采用 VOQ 等办法降低 HoL。地址索引解决定位，接收端可见顺序、同步和阻塞须各有协议。原文每跳 1–5 µs 和尽力而为抖动 5–10 ms 的量级缺同口径实证，直连阵列和查表开销都应与交换吞吐及布线成本一并衡量。REVIEW-076。[ZH050 第 1–3 页](../../extracted/ZH050.md#pdf-第-1-页) · [阵列与分层图](../../extracted/assets/ZH050/p002-01.png)
- **跨站案例 · UNREVIEWED**：WX001 把加速器一体互连、机架间 scale-out、站点间 scale-across 分开，以厂商的 P200/8223 为案例，单机 $64\times800$ Gb/s $=51.2$ Tb/s 的单方向端口速率和。图给传统 DCI 约 2K 端口与约 1 Pbit/s，scale-across 16K 与 13 Pbit/s。正文另写 12.8 PB/s 或 13 Tb/s，按 $16000\times800$ Gb/s 为 $12.8$ Pb/s，须保持 b/B、单/双向、端口和切割口径。若 512 个 leaf 各 32 个对端端口，单向和约 13.1 Pb/s；图的三层标 3355P，单位及拓扑细节以发布口径为准。资料还给 16 GB 共享 HBM3、约 20 Gpps 的产品线索，Jericho4 和 Spectrum-XGS 为对照。REVIEW-077。[WX001 第 1–9 页](../../extracted/WX001.md#pdf-第-1-页) · [扩展层级与带宽图](../../extracted/assets/WX001/p006-01.png) · [芯片原图](../../extracted/assets/WX001/p006-02.png)
- **物理时标和缓冲 · UNREVIEWED**：1000 km 光纤在约 $2\times10^8\,\mathrm m/\mathrm s$ 时单程约 5 ms，800 Gb/s 链路往返 BDP 约 1 GB。N 张卡的同步步骤取最慢依赖完成，深缓冲可吸收短突发和故障绕行，也可能拉高最慢者的 FCT。材料把电力供给、跨站故障、训练通信压缩调度、深浅缓存和模块化成本放在一起，所有规格和单包丢失必须回滚的说法依系统条件。第 9 页所引外文原始链接有裁切，保留 REVIEW-001。[WX001 第 1–5、8–9 页](../../extracted/WX001.md#pdf-第-1-页)

## 前置与关联

[容量、时延与 BDP](transport-metrics.md)、[割容量](network-cuts-and-capacity.md)、[缓冲](buffering-layers.md)、MATH-024。
