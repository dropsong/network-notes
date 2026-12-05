# NET-025 拥塞流体模型的状态、仿真与复现

别名：显式 Euler、流体近似、在途/速率分摊、外生 RTT 激励。量纲、方程与代码的对应及数值方法误差应逐项确认。

- **三流模型 · UNREVIEWED**：ZH122 设 $x_i$ 为吞吐时延比、$y_i$ 为队列内数据（不含每流余量 $I$）、$w_i$ 为到达瓶颈的速率，$z$ 为排队时延、$R$ 为传播时间、$C$ 为容量。原式为 $\dot x_i=(y_i+I)/[z(z+R)]-x_i$，$\dot w_i=C(y_i+I)/(\sum_jy_j+3I)-w_i$，$\dot y_i=w_i z-y_i$，$\dot z=\beta\sum_jy_j$。前三式写成跟踪误差，时标需补运行单位或给各自时间常数。要求 $z>0,\sum y_j+3I>0$。$I=0$ 时对手份额无对称余量，原文称保持初始不均衡。[ZH122 第 1 页](../../extracted/ZH122.md#pdf-第-1-页)
- **离散化与代码差异 · UNREVIEWED**：显式 Euler 用 $s_{k+1}=s_k+h f(t_k,s_k)$；原代码 $T=50,h=0.1,R=2,C=18,I=1$，$y(0)=(6,2,14)$、$w(0)=(1,1,3)$、$z(0)=0.1$。代码的 $w$ 更新含参数 $a$，$y$ 使用本步 $w,z$ （更新项 $h(w_{n}z_{n}-y_{n-1})$，但 $z_n$ 尚未更新），$z$ 的更新没有正文的 $\beta$，不像所有分量同取旧状态的 Euler。图呈 $z$ 稳在约 22、$y_i$ 近零、$w_i$ 近 6，这不满足原方程中 $\dot y_i=w_iz-y_i=0$。$\dot z\ge0$ 且无独立排空项也阻止有正积压的有限平衡。REVIEW-039 保留原方程与原代码，后续先重建状态再比较求解器。[ZH122 第 1–3 页](../../extracted/ZH122.md#pdf-第-1-页) · [数值原图](../../extracted/assets/ZH122/p003-01.png)
- **外生 RTT 示例 · UNREVIEWED**：ZH125 设 $x$ 是发送率、$y$ 是期待 RTT、$z$ 是采样 RTT、$w$ 是窗口，正文写 $\dot x=k_1(z-y),\dot y=k_2(y-z)$ 并留 $w=xy$ 或 $xz$。代码使用相反符号及 $k_3$，取 $z=1+\sin(2\pi t)$、$w=xz$，描述涨 RTT 时收速、$y$ 向 $z$ 平滑靠近。这个 $z$ 是外部输入，不随 $x$ 返回，不能以该图证实带队列反馈的 Vegas 闭环或部署适用性。REVIEW-039。[ZH125 第 1–2 页](../../extracted/ZH125.md#pdf-第-1-页)

## 前置与关联

[NET-024 动态模型](feedback-stability.md)、[NET-012 带宽份额假设](buffer-utility-models.md)、MATH-006、MATH-016、MATH-017。
