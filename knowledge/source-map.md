# Phase 2 来源覆盖表

[资料索引](../sources/catalog.yml) 保留元数据和解析状态。此表记录经深入提取的来源、主要页和已归并概念。概念内的主张链接可直达原页或裁图。从来源查教材位置，可按本表的 NET 编号进入[概念索引的主章栏](index.md)，各主章的[结构表](outline.md)列出该概念引用的页段。处理顺序和跨批回填见 [批次队列](phase2-batches.md)，全局概念入口见 [知识索引](index.md)。

| Source ID | 归并概念 | 覆盖检查与限制 |
| --- | --- | --- |
| [ZH059](../extracted/ZH059.md) | NET-001、NET-002、NET-004、NET-005 | 第 1–2 页道路模型、BDP 图、评分及双路径算例；第 3–4 页小流/大流、热备、聚合主张、队列取舍及评论异议。 |
| [ZH060](../extracted/ZH060.md) | NET-002、NET-026 | 第 1–2 页主备到达时间、估计缺项、启动与退回单路逻辑；第 1 页关于 BBR ProbeRTT 的旁注在 NET-026 对照发送缓冲。 |
| [ZH061](../extracted/ZH061.md) | NET-001、NET-003 | 第 1–3 页隧道对照与配置图；第 3–6 页熵及能耗链条、并行转发观察、备份算例；第 6–7 页评论记录异构无线、双发和业务分工。 |
| [ZH076](../extracted/ZH076.md) | NET-002、NET-003、NET-004、NET-005 | 第 1 页到达时延模型；第 1–4 页队列层次、准入、ACK 聚合、skb 位置及图；第 5 页块分工、RFC 三目标及文献线索。 |
| [ZH103](../extracted/ZH103.md) | NET-002、NET-004、NET-005 | 第 1–3 页版本图、接收锁与块内收发；第 3–5 页两类资源目标、调度和速率估计；第 6 页评论提出重传优先走低延迟路径。 |
| [ZH106](../extracted/ZH106.md) | NET-001、NET-002、NET-003、NET-004、NET-005 | 第 1–2 页 RR 推导与量纲、相位疑点；第 2–4 页倒序、偏移、时间戳；第 4–5 页讨论准备数据、重复发送及兼容性。 |
| [ZH008](../extracted/ZH008.md) | NET-007 | 第 1–3 页新增路径的叙述、饱和函数、一维与三变量方程、控制项和目标。保留自持振荡主张及缺失条件。 |
| [ZH020](../extracted/ZH020.md) | NET-006 | 第 1–5 页常时延基准、预测误差、乱序及高阶矩、窗口和效率。已核对多处原式，p004-12 的四次方按图恢复。 |
| [ZH045](../extracted/ZH045.md) | NET-004、NET-051 | 第 1 页 DSS 校验、分段卸载与对照；第 2 页中间盒和协议僵化已在 NET-051 回填。 |
| [ZH046](../extracted/ZH046.md) | NET-001、NET-002 | 第 1–3 页定向增加时延的观察、EDT 与窗口喷洒、时间换缓冲的适用范围。 |
| [ZH047](../extracted/ZH047.md) | NET-001、NET-002 | 第 1–2 页窗口级路径交接、损失补偿与等待比较、应用数据不足、成本观点。 |
| [ZH062](../extracted/ZH062.md) | NET-001、NET-002 | 第 1–2 页 min SRTT 与分块取舍、平滑指标和 QoE、运营商覆盖互补。 |
| [ZH063](../extracted/ZH063.md) | NET-001、NET-029 | 第 1 页路径容量统计、CV 消长的条件、聚合与备份。保留原式歧义。 |
| [ZH064](../extracted/ZH064.md) | NET-008、NET-010、NET-029 | 第 1–4 页 Amdahl、并行结构、定址、ECN 的路径归因；关于缓冲规则在 03/07 交叉回填。 |
| [ZH068](../extracted/ZH068.md) | NET-008 | 第 1–6 页交付语义、内存块和窗口流程、控制位、VOQ、算法开销和适用负载。 |
| [ZH019](../extracted/ZH019.md) | NET-009 | 第 1–3 页应用限速、尾部指标、复用干扰与术语讨论；多流重尾结论留 07 复核。 |
| [ZH022](../extracted/ZH022.md) | NET-010 | 第 1 页 BDP 与 socket 缓冲、丢包排空近似、AIMD 速率式及 5 s 观察。 |
| [ZH023](../extracted/ZH023.md) | NET-009、NET-011 | 第 1–3 页 M/M/1、去抖缓冲正部模型、不等式与原式排版冲突。 |
| [ZH036](../extracted/ZH036.md) | NET-009、NET-014 | 第 1 页预约不确定性例子、PON/共享以太网、抖动来源。 |
| [ZH097](../extracted/ZH097.md) | NET-010、NET-014 | 第 1–4 页 notsent 与 TSQ 的限额、重传、异步重查、Wi-Fi 聚包以及两级调节提议。 |
| [ZH098](../extracted/ZH098.md) | NET-012 | 第 1–3 页两个指标、已有积压和传播时延的图示、配置观点。 |
| [ZH100](../extracted/ZH100.md) | NET-012 | 第 1–3 页队列份额、边际导数、两个目标、最优点对照及公平猜想。 |
| [ZH102](../extracted/ZH102.md) | NET-013 | 第 1–6 页指标映射原图、合成函数、分类假设、仿真控制、诊断图和用途。 |
| [ZH118](../extracted/ZH118.md) | NET-009、NET-010、NET-015、NET-039、NET-042 | 第 1–4 页时延与信道、空间/时间缓冲、反压、编码和交付语义。编码细节随 ZH123 复看。 |
| [ZH119](../extracted/ZH119.md) | NET-009、NET-015、NET-039 | 第 1–3 页发送缓冲水位与码率、逐跳对照和存量图。 |
| [ZH124](../extracted/ZH124.md) | NET-009、NET-010、NET-015 | 第 1–6 页交换缓冲、早期信号、负载、PFC/重传与设备升级或业务调度的两类观点。 |
| [ZH126](../extracted/ZH126.md) | NET-014 | 第 1–3 页两种随机窗口模型、冲突次数、聚帧及 pacing 建议，保留原式并登记疑点。 |
| [ZH129](../extracted/ZH129.md) | NET-009、NET-015 | 第 1–4 页逐跳信用与暂停、rwnd、RFC 675 转述、接收窗口提案和术语类比。 |
| [PAPER001](../extracted/PAPER001.md) | NET-016、NET-018、NET-033 | PDF 第 1–6 页，印刷 1301–1306。定路径模型、分散可达性定理、4 个推论、受限近似结果、数值反例与参考。原页确认式 (12)、(19) 疑点和推论 1 的时延错写。 |
| [PAPER002](../extracted/PAPER002.md) | NET-016、NET-017、NET-018、NET-026、NET-027 | PDF 第 3–30 页，印刷同页。确定/随机服务、Power 最优几何、串并联及一般网络、BBR 桥接和两附录。第 1–2 页摘要及索引词，第 30–31 页参考线索，第 32 页作者介绍。 |
| [ZH093](../extracted/ZH093.md) | NET-016、NET-017、NET-018 | 第 1–5 页历史与 BBR 滑窗，第 6–11 页推导和坐标，第 9 页原图复核有限资源饱和例；第 12–14 页历史出处、模型与确定性保障评论。 |
| [ZH094](../extracted/ZH094.md) | NET-016、NET-018 | 第 1–5 页 Jaffe 解读、AIMD/Vegas/BBR 历史主张、分布式估计和安全控制引文线索。 |
| [ZH101](../extracted/ZH101.md) | NET-016 | 第 1–4 页负载变更示意、电路与缓冲重传类比、ECN/反压/反馈以及循环系统比喻。 |
| [ZH108](../extracted/ZH108.md) | NET-013 | 第 1–4 页丢包间隔、历史 cwnd 比、双重 Sigmoid、窗口乘减代码及两张仿真图。 |
| [ZH114](../extracted/ZH114.md) | NET-019、NET-021 | 第 1–4 页 NUM 与 AIMD/Vegas/BBR 的平衡关系、反推效用、积分原式与价格假设疑点。 |
| [ZH001](../extracted/ZH001.md) | NET-020、NET-021、NET-022、NET-042 | 第 1–4 页稳态窗、离散与连续尾部推导、共享反馈与外推风险；第 4 页 DCQCN/TIMELY 关联续接 09。 |
| [ZH016](../extracted/ZH016.md) | NET-023 | 第 1–2 页 ICC 规则、膝点、单类及混合仿真图、积压和共存边界。 |
| [ZH029](../extracted/ZH029.md) | NET-013、NET-034 | 第 1–2 页初发至 ACK 完成间隔作为信号及评论对 netem/真实 RTT 的区别。 |
| [ZH030](../extracted/ZH030.md) | NET-019、NET-021 | 第 1–5 页分歧点、对偶及 100 Mb/s 算例、Reno 目标解释、α 公平与两链路算例。 |
| [ZH037](../extracted/ZH037.md) | NET-019、NET-020、NET-024 | 第 1–4 页拥塞背景、双流与多流收缩及 NUM 解释；第 5–9 页连续、离散和迟一轮反馈稳定性；第 10 页结语。 |
| [ZH040](../extracted/ZH040.md) | NET-021、NET-022 | 第 1–4 页三次锚点及曲线、Reno 友好、RTT 和评论中的同步问题。 |
| [ZH091](../extracted/ZH091.md) | NET-020、NET-023、NET-027 | 第 1 页三并列相图、容量线与积压阈值；主机资源升级与远端瓶颈例。 |
| [ZH095](../extracted/ZH095.md) | NET-020、NET-027 | 第 1–2 页异步先后及等/不等增益图、归一化更新、相位公式疑点。 |
| [ZH096](../extracted/ZH096.md) | NET-023 | 第 1–3 页固定对手的噪声队列模型、固定样本峰与动态余量，核对原推导截图。 |
| [ZH111](../extracted/ZH111.md) | NET-023、NET-026 | 第 1–5 页 ACK/pacing 观测、固定探测余量与效能比、相图和压水井类比。 |
| [ZH121](../extracted/ZH121.md) | NET-023 | 第 1–3 页连续和离散 PID、$E$ 差测量、可选 probe、跨协议共存与时标。 |
| [ZH122](../extracted/ZH122.md) | NET-025 | 第 1–3 页三流方程、Euler 更新、初值及代码/图不一致。 |
| [ZH125](../extracted/ZH125.md) | NET-021、NET-024、NET-025 | 第 1–3 页 AIMD 平衡、Vegas 类模型正文/代码符号、外生 RTT 与自组织观点。 |
| [ZH013](../extracted/ZH013.md) | NET-026、NET-028 | 第 1–3 页 Reno 流体式、RED 平滑与概率、CoDel 计数与时标；第 3–5 页 BBR 部署及公平意见。 |
| [ZH042](../extracted/ZH042.md) | NET-027 | 第 1–2 页两份额增量与加权关系；第 2–7 页依次探测、队列释放、带宽突变与仿真输出。 |
| [ZH069](../extracted/ZH069.md) | NET-027 | 第 1–6 页三/四流模型、两个采样窗、混合 RTT 估计及浅深缓冲的异类共存证据边界。 |
| [ZH070](../extracted/ZH070.md) | NET-026 | 第 1–4 页缺省决策、实验口径、B4假设、单端包时延与应用等待的区别。 |
| [ZH071](../extracted/ZH071.md) | NET-021、NET-027 | 第 1–3 页延迟和丢包实验；第 3–5 页锯齿平方根率；第 5–8 页探测、丢包阈值和增益方向。 |
| [ZH072](../extracted/ZH072.md) | NET-026、NET-027 | 第 1–5 页 BBR ProbeUP/Drain、BDP 与缓存份额、窗口额外约束、估计滞后和版本线索。 |
| [ZH073](../extracted/ZH073.md) | NET-026 | 第 1–4 页 BBRv2/v3 转述、长期和短期界、丢失配置与原论文图、版本化解释。 |
| [ZH074](../extracted/ZH074.md) | NET-018 | 第 1–4 页 Jain 的单公共路径负载图、社会与个体效用推导截图、可观测/协调局限。 |
| [ZH079](../extracted/ZH079.md) | NET-021 | 第 1–5 页 Reno/Scalable 步长、周期轮数、响应曲线、图中误植及实验比较。 |
| [ZH084](../extracted/ZH084.md) | NET-021、NET-027 | 第 1–5 页丢包周期包数和吞吐导出、量纲/面积差异、BBR 比较图和增益解读。 |
| [ZH092](../extracted/ZH092.md) | NET-028 | 第 1–3 页标记反馈乘减、外生信号三类仿真和作用域。 |
| [ZH112](../extracted/ZH112.md) | NET-028 | 第 1–3 页 FQ-CoDel 修改原图、哈希桶和超额出队、incast 与动态阈值。 |
| [ZH009](../extracted/ZH009.md) | NET-011、NET-029 | 第 1 页 M/G/1 化简冲突和变量敏感性；第 2–3 页到达稀疏叠加、Kingman 与固定负载。 |
| [ZH015](../extracted/ZH015.md) | NET-030 | 第 1–2 页互联网工作负载演化、流大小长尾、内容热度与未来流量假设。 |
| [ZH017](../extracted/ZH017.md) | NET-031 | 第 1–2 页对数档位、RSSI、链路权重调整和连接保持的代价。 |
| [ZH018](../extracted/ZH018.md) | NET-032 | 第 1–3 页守恒、速度—密度闭合、拥塞波与逆向跃迁。 |
| [ZH026](../extracted/ZH026.md) | NET-007、NET-031 | 第 1–2 页小随机延时、流段与长短流的不同调节。 |
| [ZH027](../extracted/ZH027.md) | NET-030 | 第 1–3 页方差—时间及 R/S 原式、DCN 与 WAN 量级。 |
| [ZH031](../extracted/ZH031.md) | NET-011、NET-030、NET-042 | 第 1 页长程相关区间；第 2–4 页中心矩和时延优化口径。 |
| [ZH032](../extracted/ZH032.md) | NET-011、NET-053 | 第 1–2 页应用延迟预算、主机处理和协议取舍。 |
| [ZH033](../extracted/ZH033.md) | NET-031 | 第 1–2 页应用受限、flowlet 和包粒度路径分配与接收。 |
| [ZH034](../extracted/ZH034.md) | NET-011、NET-029、NET-030 | 第 1–5 页计数极限、两种和的方差、排队漂移、自相似估计。 |
| [ZH039](../extracted/ZH039.md) | NET-030 | 第 1–3 页指数/Pareto 对照、尾式矛盾、峰值规划实例。 |
| [ZH053](../extracted/ZH053.md) | NET-020、NET-029 | 第 1–3 页按窗叠加及缓冲尾界；第 4 页自治控制和效率观点。 |
| [ZH065](../extracted/ZH065.md) | NET-021、NET-029 | 第 1–4 页吞吐与丢失幂律、涨缩叠加、虚拟网卡实验及香农类比。 |
| [ZH067](../extracted/ZH067.md) | NET-020、NET-021、NET-033 | 第 1–2 页 AIMD 外推、扇入例、丢包幂律及交付估计。 |
| [ZH113](../extracted/ZH113.md) | NET-033 | 第 1–6 页停车场拓扑、两类份额动态、轨迹与观测局限。 |
| [ZH043](../extracted/ZH043.md) | NET-035 | 第 1–4 页 RFC6675 实现移除时序、版本与历史恢复函数、兼容评论。 |
| [ZH048](../extracted/ZH048.md) | NET-034、NET-035 | 第 1–3 页 RTO 下界、薄流 PTO、NCR 兑换；第 4–5 页内核与探测、重排补充。 |
| [ZH049](../extracted/ZH049.md) | NET-035 | 第 1–2 页 RACK/TLP、无 SACK 的 UNA 探测提案和 RTO 替代的限制。 |
| [ZH054](../extracted/ZH054.md) | NET-038 | 第 1–4 页 OCC、竞争和退避、顺序锁与 CAS 示例、TCP 发送窗与批次。 |
| [ZH056](../extracted/ZH056.md) | NET-034、NET-038 | 第 1–4 页介质无关、信鸽和 ACK 对照、段化和字节流、最小假设与重排争议。 |
| [ZH078](../extracted/ZH078.md) | NET-036 | 第 1–3 页 PRR 的两分支、序号图、在途估计及恢复退出算例。 |
| [ZH080](../extracted/ZH080.md) | NET-037 | 第 1–2 页 FIN、最后 ACK、2MSL 时序与重试上界、资源取舍。 |
| [ZH081](../extracted/ZH081.md) | NET-038 | 第 1 页转换实验和隧道元数据；第 2–4 页代码的服务语义与单流限制。 |
| [ZH083](../extracted/ZH083.md) | NET-034、NET-035、NET-037、NET-038、NET-055 | 第 1–2 页 TCP/IP 演进与遗留；第 3–5 页 RTT、确认与恢复；第 6–9 页 NAK、QUIC、句柄及消息接口构想。 |
| [ZH086](../extracted/ZH086.md) | NET-038 | 第 1–2 页端口位置、复用层的历史解释、五元组分类与端口扩展。 |
| [ZH089](../extracted/ZH089.md) | NET-034 | 第 1–3 页 EWMA、两类偏差、几倍裕量、定点系数和历史 Linux 片段。 |
| [ZH107](../extracted/ZH107.md) | NET-035 | 第 1–3 页 RACK 位图与历史前提、SACK 例、重排来源和误判。 |
| [ZH120](../extracted/ZH120.md) | NET-034 | 第 1–3 页 VJ 定点推导、超时估计和慢启动错式、计数增窗。 |
| [ZH123](../extracted/ZH123.md) | NET-039 | 第 1–4 页编码与容错、交织、QoE 调节提案、压缩和依赖。 |
| [WX002](../extracted/WX002.md) | NET-040、NET-042 | 第 1–8 页协议格式、序列和确认；第 9–13 页重传、完成、Fence 与 trimming；第 14–15 页路径级/连接级控制。 |
| [ZH003](../extracted/ZH003.md) | NET-042 | 第 1–6 页 rail、共享缓存、分类、SP/DWRR、headroom、DCQCN 与流量规划。 |
| [ZH004](../extracted/ZH004.md) | NET-040、NET-041、NET-042 | 第 1–7 页重试、硬件代际、扇入、RC/DC；第 8–12 页 SRNIC 评测、调度及三个状态规模算例。 |
| [ZH010](../extracted/ZH010.md) | NET-040、NET-042、NET-043、NET-047 | 第 1–5 页 GBN/PFC/SACK 取舍、DDP、计算放置与 ACK 速率反馈观点。 |
| [ZH055](../extracted/ZH055.md) | NET-015 | 第 1–2 页源控与传输分工、码率式、ProbeRTT 反馈和环形队列评论。 |
| [ZH077](../extracted/ZH077.md) | NET-042 | 第 1–3 页暂停限制、预测、绕行、后备缓存及能耗/时延边界。 |
| [ZH090](../extracted/ZH090.md) | NET-042 | 第 1–3 页路径标记、回送、暂停匹配和待定义的缓存行为。 |
| [ZH099](../extracted/ZH099.md) | NET-043 | 第 1–3 页 DCN 设计轴、分流与收敛比，应用声明和静态隔离。 |
| [ZH104](../extracted/ZH104.md) | NET-043 | 第 1–4 页多链路容量、长短流分配、专用链路、规模资源观点。 |
| [ZH105](../extracted/ZH105.md) | NET-043 | 第 1–3 页流龄分类、Pareto 条件尾、启发式与误判。 |
| [ZH109](../extracted/ZH109.md) | NET-044 | 第 1–4 页两类冗余代理、代码和效能量纲；第 5–6 页超时误报和弱网成因。 |
| [ZH116](../extracted/ZH116.md) | NET-031、NET-043 | 第 1–4 页无流喷洒、近似队长、条件方差、重排边界与图中误植。 |
| [ZH117](../extracted/ZH117.md) | NET-042、NET-043、NET-049 | 第 1–3 页端网分工与排队尺度；第 4–5 页原页截图的通道预留；第 6–7 页混部与 FEC/PFC 争论。 |
| [WX001](../extracted/WX001.md) | NET-048 | 第 1–5 页互连分层、物理时标、电力和训练；第 6–9 页容量口径、ASIC、深缓冲与引用裁切。 |
| [ZH002](../extracted/ZH002.md) | NET-009 | 第 1–2 页时延组成和同步扇入方差；第 3–4 页 P99 算例和喷洒条件，已核关键原式。 |
| [ZH005](../extracted/ZH005.md) | NET-047 | 第 1–3 页环面距离、热度路由和计数；第 4–6 页资源循环等待、绕行和 gateway。 |
| [ZH014](../extracted/ZH014.md) | NET-045、NET-046 | 第 1–4 页扩张、谱界、割口径、典型路径及评论异议。 |
| [ZH024](../extracted/ZH024.md) | NET-046 | 第 1–2 页逻辑随机与布线；第 3–5 页入口覆盖、四层路线、路径长度和表规模。 |
| [ZH025](../extracted/ZH025.md) | NET-045、NET-046 | 第 1–3 页残量、最大流最小割和数值对照；第 4 页扩张与布线推论。 |
| [ZH028](../extracted/ZH028.md) | NET-046 | 第 1–3 页科斯范式、连通器类比、传播/排队与负载均衡关系。 |
| [ZH050](../extracted/ZH050.md) | NET-048 | 第 1–3 页直连阵列、地址索引、VOQ、接口语义及性能观点。 |
| [ZH058](../extracted/ZH058.md) | NET-048 | 第 1–3 页电路/分组/重配带宽、扩容图、OCS 和双向信令观点。 |
| [ZH087](../extracted/ZH087.md) | NET-049 | 第 1–2 页周期门控、时钟、WAN 可部署与流量要求。 |
| [ZH127](../extracted/ZH127.md) | NET-045 | 第 1–3 页服务器多归属、扇入切割和消息分片/汇合。 |
| [ZH006](../extracted/ZH006.md) | NET-051 | 第 1–3 页 TFO、SCTP 和 UDP 承载；第 3–6 页加密、可观测性及路径意见。 |
| [ZH007](../extracted/ZH007.md) | NET-030、NET-050 | 第 1–4 页观测/控制模型、三种误差、方差与 Jensen；第 4–6 页统计规律及实务意见。 |
| [ZH011](../extracted/ZH011.md) | NET-052 | 第 1–4 页 ConEx 回路、ECN nonce、Accurate ECN、隧道审计和激励争议。 |
| [ZH012](../extracted/ZH012.md) | NET-030、NET-050 | 第 1–2 页电话/早期包模型、长尾与后续流量历史观点。 |
| [ZH021](../extracted/ZH021.md) | NET-056 | 第 1 页概率服务；第 2–5 页收发伪码、序号阈值、业务缓冲和冗余。 |
| [ZH035](../extracted/ZH035.md) | NET-001、NET-055、NET-056 | 第 1–3 页游戏两张图、业务交互密度、主备/并行、PPS。 |
| [ZH038](../extracted/ZH038.md) | NET-051 | 第 1–4 页双栈、控制叠层、QUIC、内部部署的边际收益和异议。 |
| [ZH041](../extracted/ZH041.md) | NET-043、NET-053 | 第 1–2 页两位加法器和硬化；第 3–5 页定位重组伪码、work-conserving 与流隔离。 |
| [ZH044](../extracted/ZH044.md) | NET-001、NET-053 | 第 1–4 页 VJ、backlog、prequeue、busy poll 及双核图；第 5–8 页 MPTCP、卸载、监测与并行。 |
| [ZH051](../extracted/ZH051.md) | NET-001 | 第 1–4 页聚合开销、发送/交付、复杂度及多窗；第 4–7 页测试路径、路由与取舍。 |
| [ZH052](../extracted/ZH052.md) | NET-054 | 第 1–6 页锁、缓冲池、向量发送和双向框图；第 6–10 页环绕、批次生命周期和真实字段。 |
| [ZH057](../extracted/ZH057.md) | NET-005、NET-053、NET-055 | 第 1–3 页独立任务、远程地址并行、两层多路径调度条件和 SACK 的讨论。 |
| [ZH066](../extracted/ZH066.md) | NET-053、NET-054 | 第 1–5 页原地和引用搬运、设备内存 TCP、串并行及流水线图。 |
| [ZH075](../extracted/ZH075.md) | NET-053 | 第 1–2 页线速与调度估计；第 3–4 页轮询、RSS、卸载及异议。 |
| [ZH082](../extracted/ZH082.md) | NET-051、NET-053、NET-055 | 第 1–3 页 socket 序号和块地址、软硬协同演进、逐包调度。 |
| [ZH085](../extracted/ZH085.md) | NET-051、NET-055 | 第 1–4 页 TCP 加播放缓冲、编码层取舍和 HTTP/3 部署意见。 |
| [ZH088](../extracted/ZH088.md) | NET-055 | 第 1–2 页 RTP/RTCP、TCP/UDP 的期限与条件交付、重传和幂等。 |
| [ZH110](../extracted/ZH110.md) | NET-055 | 第 1–5 页请求消息、HTTP HoL 历史、Homa 与大消息/身份异议。 |
| [ZH115](../extracted/ZH115.md) | NET-043 | 第 1–3 页误码和溢出、不常见路径成本、准入与 pacing。 |
| [ZH128](../extracted/ZH128.md) | NET-007 | 第 1–3 页共同信息、枢纽、选路和同步扇入类比。 |
| [ZH130](../extracted/ZH130.md) | NET-050 | 第 1–2 页反馈到来与排空、增长和时标；第 3 页截图已核；第 4–5 页可观测及接收驱动讨论。 |
