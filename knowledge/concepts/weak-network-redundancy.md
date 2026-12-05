# NET-044 弱网冗余、乱序抖动与误重传

别名：剩余丢失率、成功尝试几何分布、预测误差、goodput 与 Power。

- **基准和冗余代理 · UNREVIEWED**：数据量 $M$、带宽 $C$、失败概率 $p<1$。每次尝试耗 $M/C$、独立重复且忽略反馈等待，平均次数 $1/(1-p)$，$T_0=M/[C(1-p)]$。ZH109 的级别 $r$ 令带宽 $C'=C(1-kr)$，残余失败 $p(1-r)$；时变代理另用 $p(1+g(t)r)$。需 $C'>0$，残余失败在 $[0,1)$，并说明同一过程抽取 $g$ 的时点、相关性和尺度。条件期望下，$\mathbb E[1/(1-p(1+gr))]$ 一般不等于先取平均 $g$ 再代入。REVIEW-069。[ZH109 第 1–3 页](../../extracted/ZH109.md#pdf-第-1-页)
- **量纲冲突和灵敏度 · INCORRECT**：原式 p001-07、p002-05 写 $E=M/T=C'^2s/M$，其中 $s$ 是成功率。给定 $T=M/(C's)$，整理得 $M/T=C's$，$C'/T=C'^2s/M$。代码使用与 $M/T$ 同形的归一化式，图则有参数与成功率范围疑点。对第一种失败模型，归一化 goodput $f(r)=(1-kr)(1-p+pr)$，$f'(0)=p-k(1-p)$，有正向边际需 $p>k/(1+k)$。Power 式相应的零点导数为 $p-2k(1-p)$，阈值不同。第二个模型在固定 $g$ 时 $f'(0)=-k(1-p)-pg$，符号由给定参数决定。突发、重传和抢占的闭环结论需反馈模型。REVIEW-069。[ZH109 第 1–5 页](../../extracted/ZH109.md#pdf-第-1-页) · [独立模型冲突原式](../../extracted/assets/ZH109/p001-07.png) · [时变模型冲突原式](../../extracted/assets/ZH109/p002-05.png)
- **误判概率代理 · UNREVIEWED**：设确认时长在可交付条件下 $D\sim N(\mu_D,\sigma_D^2)$，$\sigma_D>0$，超时误报 $q=1-\Phi((RTO-\mu_D)/\sigma_D)$。原文拟合 $\mu_D=\alpha p+\beta,\sigma_D=\gamma p+\delta$。固定 RTO 时 $dq/dp=\phi(z)[\alpha\delta+\gamma(RTO-\beta)]/(\gamma p+\delta)^2$，需对应符号方可单调。若另定义真正丢包概率 $p$、将上式作为条件尾，则总体虚假超时概率还要乘未丢概率。实际 RTO 随样本变化，Wi-Fi 争用、隐藏节点与遮挡可影响时延尾和丢失的依赖。REVIEW-069。[ZH109 第 5–6 页](../../extracted/ZH109.md#pdf-第-5-页)

## 前置与关联

[重传时钟](tcp-rtt-timers.md)、[Power 比值](power-metric.md)、[冗余与编码](loss-repair-and-coding.md)、MATH-021、MATH-023。
