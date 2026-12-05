# NET-030 重尾、长程依赖与流量尺度

别名：Pareto 尾、Hurst 指数、自相似、方差—时间图、R/S。

- **分布与推导 · UNREVIEWED**：Pareto I 参数 $x_m>0,\alpha>0$，在 $x\ge x_m$ 的密度为 $\alpha x_m^\alpha x^{-(\alpha+1)}$。从 $x$ 积至无穷得到 $\Pr(X>x)=(x_m/x)^\alpha$。再乘 $x^k$ 积得 $\mathbb E X^k=\alpha x_m^k/(\alpha-k)$，要求 $k<\alpha$。有限均值需 $\alpha>1$，有限方差需 $\alpha>2$，方差为 $\alpha x_m^2/[(\alpha-1)^2(\alpha-2)]$。当 $1<\alpha\le2$ 且独立同分布，通常的有限方差 CLT 无法调用，大数定律仍可使用有限均值条件。ZH039 写 $P(X>0)\propto x^{-(\alpha-1)}$，与同文密度和前页尾式冲突。REVIEW-051。[ZH039 第 1–2 页](../../extracted/ZH039.md#pdf-第-1-页) · [争议尾式](../../extracted/assets/ZH039/p002-04.png) · [ZH034 第 4 页](../../extracted/ZH034.md#pdf-第-4-页)
- **基准 · UNREVIEWED**：指数分布 $\lambda e^{-\lambda x}$ 在 $x\ge0$ 的尾为 $e^{-\lambda x}$，尾比 $\Pr(X>t+s)/\Pr(X>t)=e^{-\lambda s}$ 表示无记忆性，均值和标准差为 $1/\lambda$。同样的单个间隔分布可有不同的序列依赖。内容大小、流持续时间、内容流行度、包间隔、排队时延及长度偏置的剩余量是不同的随机变量。[ZH039 第 1–2 页](../../extracted/ZH039.md#pdf-第-1-页) · [ZH034 第 1 页](../../extracted/ZH034.md#pdf-第-1-页)
- **尺度关系 · UNREVIEWED**：令 $X^{(m)}_j=m^{-1}\sum_{i=(j-1)m+1}^{jm}X_i$。在文中二阶自相似类，方差随 $m$ 约按 $m^{2H-2}$，标准差约按 $m^{H-1}$。对双对数方差斜率 $b$ 得 $H=1+b/2$。求和代替平均会使方差多 $m^2$。$H=1/2$ 是该统计量的基准标度，单凭它不能识别独立增量。反持久性与均匀边际也是不同属性。[ZH027 第 1–2 页](../../extracted/ZH027.md#pdf-第-1-页) · [ZH034 第 4–5 页](../../extracted/ZH034.md#pdf-第-4-页)
- **R/S 与资料冲突 · UNREVIEWED**：在每段长度 $m$ 的序列，中心化累加轨迹的极差为 $R(m)$，原序列的样本标准差为 $S(m)$。ZH034 使用 $\mathbb E[R(m)/S(m)]\propto m^H$，ZH027 同样解释极差除标准差但图中写 $\mathbb E[S/R]\propto m^H$。趋势、采样与尺度区间都影响估计，不能仅由重尾边际或单个 $H$ 推得时延或缓冲分位数。REVIEW-051。[ZH034 第 5 页](../../extracted/ZH034.md#pdf-第-5-页) · [ZH027 第 1 页](../../extracted/ZH027.md#pdf-第-1-页) · [R/S 原式](../../extracted/assets/ZH027/p001-13.png)
- **材料对照 · UNREVIEWED**：ZH031 给 DCN $H=0.8$–$0.95$、WAN $0.55$–$0.85$，ZH034 举 $0.7$–$0.9$，ZH027 将 DCN 的约 $50$–$500\,\mu\mathrm{s}$ 和 WAN 的约 $1$–$50\,\mathrm{ms}$ 与缓冲时间量级放在一起。来源缺重建区间的样本和拟合窗口。短程 incast 与长期关联均可能造成聚合波动，需要分开测量。[ZH031 第 1 页](../../extracted/ZH031.md#pdf-第-1-页) · [ZH027 第 1–3 页](../../extracted/ZH027.md#pdf-第-1-页) · [ZH034 第 5 页](../../extracted/ZH034.md#pdf-第-5-页)
- **流量演进与工程观点 · UNREVIEWED**：原文把早期短事务、长下载、移动图像、短视频和 CDN 用于解释测量对象的变迁。有限对象可试用截断尾，内容热度、热点事件和跨用户同步仍可能产生突发。ZH039 以大型活动前扩容和按对象尺度识别象流为例，均依赖可观测的负载。ZH015 对 AI/VR 的流量形态属预测。REVIEW-051。[ZH015 第 1–2 页](../../extracted/ZH015.md#pdf-第-1-页) · [ZH039 第 3 页](../../extracted/ZH039.md#pdf-第-3-页)

## 早期排队建模与检测对象

- **历史和条件 · UNREVIEWED**：ZH012 将电话到达与通话时长模型、Kleinrock 的分组交换研究、端到端应用从终端到 Web 的变化串在一起。原文同时提“固定长度”“均匀”和“指数”服务，应用到 M/D/1、M/G/1、M/M/1 各不同。泊松会话数与文件大小重尾可同时成立，自相似和相关性也不强制边际呈幂律。第 2 页书页图描述收入/生活标准的类比，用作模型迁移观点，网络证据仍应从协议或流量样本取得。REVIEW-081。[ZH012 第 1–2 页](../../extracted/ZH012.md#pdf-第-1-页) · [类比图](../../extracted/assets/ZH012/p002-01.png) · [ZH007 第 4 页](../../extracted/ZH007.md#pdf-第-4-页)

## 前置与关联

[统计复用](traffic-aggregation-limits.md)、[拥塞与突发诊断](transport-quality-indices.md)、MATH-003、MATH-018、MATH-019。
