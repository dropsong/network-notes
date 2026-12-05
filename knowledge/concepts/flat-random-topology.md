# NET-046 平坦随机拓扑、扩张性与有限跳转发

别名：AWS RNG、ShuffleBox、随机正则图、Expander、waypoint、spraypoint。

- **逻辑和物理拓扑 · UNREVIEWED**：ZH024 对《RNG: Flat Datacenter Networks at Scale》的转述，用固定光纤映射的 ShuffleBox 形成逻辑随机图与较规整的布线。源可先喷洒给多个邻居，后按目的地的 WP0、WP1、IR、OR 分层向内收敛，限制下一跳数 $h$。逐目的地存表、按层规则和在途重排均有开销，$O(nh)$ 及另一个 $O(hd^h)$ 的计数需找到相同的存储边界。被动设备并不直接执行动态 OCS 换接。REVIEW-073。[ZH024 第 1–5 页](../../extracted/ZH024.md#pdf-第-1-页)
- **抽样代理 · UNREVIEWED**：若 $dh$ 次独立等概率选择目标的 $d$ 个入口，对固定入口未命中概率 $(1-1/d)^{dh}\to e^{-h}$，期望有 $d[1-(1-1/d)^{dh}]$ 个入口被覆盖，约 $d(1-e^{-h})$。$h=2,4$ 给约 86.5%、98.2%。覆盖入口数并不确保同时能找出相同数量的边不相交路径，内部边竞争须另检。设 $n$ 个节点，近似 WP0 $d/n$、WP1 $pd/n$，其余未被 $pd^2$ 次近独立相邻尝试命中约 $(1-1/n)^{pd^2}\simeq e^{-pd^2/n}$，分别对应 2、3、5 跳，其余质量归 4 跳。原图报 6.4%、12.8%、80.8%、0.03%，总和 100.03%，精确比较需还原参数、取样边界与舍入。REVIEW-073。[ZH024 第 3–4 页](../../extracted/ZH024.md#pdf-第-3-页) · [路径长度原式](../../extracted/assets/ZH024/p004-16.png) · [ZH025 第 3–4 页](../../extracted/ZH025.md#pdf-第-3-页)
- **扩张度量 · UNREVIEWED**：$h(G)=\min_{1\le|S|\le |V|/2}|\partial S|/|S|$。ZH014 第 2 页 Friedman 引式写 $\lambda_2\le 2d-1+o(1)$，但下一式代入 $2\sqrt{d-1}+o(1)$。后者是与所用 $h(G)\ge(d-\lambda_2)/2$ 相容的候选原意，固定 $d\ge3$、$n\to\infty$ 下的概率范围需回查定理。扩张给任意小侧的跨边下界，均衡割取 $|S|\asymp n$，单源最小割与节点度比较。BFS 前沿的树式 $1+d\sum_{j=0}^{r-1}(d-1)^j$ 是无重访的理想上界。$d=32,n=10^4$ 时 $\ln n/\ln(d-1)\approx2.68$，来源给约 2.8 跳并比较胖树约 4.6 跳；不同主机/交换机计数和路径定义使横向比较待查。短路径、局部聚类和抗故障各需度量。REVIEW-074。[ZH014 第 1–4 页](../../extracted/ZH014.md#pdf-第-1-页) · [谱上界原式](../../extracted/assets/ZH014/p002-02.png) · [节点数量原式](../../extracted/assets/ZH014/p003-15.png)
- **推论与比喻 · UNREVIEWED**：ZH028 用科斯定理、连通器与势能梯度比喻带宽占用、可换路和调度代价，并认为满足低交易成本时趋近 Pareto 最优。独立喷洒本身没有协商目标、全局容量投影或收敛条件，均匀采样也可反复命中共享瓶颈。应用于训练通信还要固定流量矩阵、overprovision、短路径限长、尾时延、能耗和故障域。保留 ZH014 评论对有规律流量与路由开销的异议。REVIEW-074。[ZH028 第 1–3 页](../../extracted/ZH028.md#pdf-第-1-页) · [ZH014 第 3–4 页](../../extracted/ZH014.md#pdf-第-3-页)

## 前置与关联

[最大流与割](network-cuts-and-capacity.md)、[包与流粒度](traffic-desynchronization.md)、MATH-018、MATH-024、MATH-025。
