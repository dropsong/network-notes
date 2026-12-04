# Internet Congestion Control Using the Power Metric: Keep the Pipe Just Full, But No Fuller

- Source ID: PAPER002
- 原始文件: [PDF](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf)
- 作者署名: Leonard Kleinrock
- PDF 页数: 32

页标题按 PDF 从 1 开始的页序编号。图像和公式标记链接到原页裁图。LaTeX 来自矢量字形匹配或原页转写，均附原式链接。仅有裁图的公式待转写。
裁图索引记录页内坐标，单位为 PDF 点。[裁图索引](assets/PAPER002/index.json)

> 解析备注。正文保留 PDF 的字形文本与栏序。编号公式已逐一核对并转写。部分行内数学和脚注的上下位置仍可能在文字层展平，引用时请对照各页的原页图。


## PDF 第 1 页

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=1)

![原页图 p001-01](assets/PAPER002/p001-01.png)


Internet Congestion Control Using the Power Metric:

Keep the Pipe Just Full, But No Fuller

Leonard Kleinrock
UCLA Computer Science Department, United States

Index terms— TCP Congestion Control; Bandwidth-Delay Product; Internet; Optimal
Power Operating Point; Universal Power Proﬁle; Queueing.

Internet Congestion Control Using the Power Metric:

Keep the Pipe Just Full, But No Fuller

Leonard Kleinrock
UCLA Computer Science Department, United States

Abstract

Recently there has been considerable interest in a key paper \[1\] describing a new approach to
congestion control in Internet traﬃc which has resulted in signiﬁcant network performance
improvement. The approach is based on a 1978 paper \[2\] and a companion 1979 paper \[3\]
which identiﬁed a system operating point that was optimal in that it maximized delivered
throughput while minimizing delay and loss. This operating point is simply characterized
by the insight that one should ”Keep the pipe just full, but no fuller” and we show this is
equivalent to loading the system so that in many cases (including those relevant to TCP
connections) the optimized average number in the pipe is exactly equal to the Bandwidth-
Delay Product. It is important to understand the reasoning and intuition behind this early
insight and why it provides such improved behavior of systems and networks. In this paper,
we ﬁrst develop this insight using purely deterministic reasoning.We then extend this
reasoning by examining far more complex stochastic queueing systems and networks using
a function called Power to mathematically and graphically extract exact and surprising
results that support the insight and allow us to identify the optimum operating point for
a broad class of systems. These observations allow us to study the impact of Power on
networks leading eventually to supporting the statements about steady state congestion and
ﬂow control as presented in \[1\] for today’s Internet. We point out that the discussions about
the latest congestion control algorithms \[1, 4, 5, 6, 7, 8, 9, 10, 11\] address the dynamics of

Preprint submitted to ElsevierJune 29, 2018

## PDF 第 2 页

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=2)

![原页图 p002-01](assets/PAPER002/p002-01.png)


tracking ﬂow, dealing with multiple intersecting ﬂows, fairness, and more, and which focus
on the dynamic behavior of data networks whereas our work here focuses only on the steady
state behavior.

Preprint submitted to ElsevierJune 29, 2018

## PDF 第 3 页

印刷页码: 3

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=3)

![原页图 p003-01](assets/PAPER002/p003-01.png)



#### 1. Introduction

We begin with the use of deterministic
reasoning to develop intuition as regards the
proper level of traﬃc to feed into an Inter-
net connection so as to achieve high per-
formance. This quickly leads us to recom-
mend a level of traﬃc that translates into
the rule of thumb, ”Keep the pipe just full,
1
but no fuller”. We then consider stochas-
tic systems and seek to gain insight into the
same question. To accomplish this, we ﬁnd
we must ﬁrst establish a quantitative metric
that considers the tradeoﬀbetween a con-
nection’s delay and its throughput; and the
metric we choose is Power. Power is ﬁrst in-
troduced as a very general metric and then
specialized for the purposes of an Internet
connection as the ratio of system eﬃciency
to normalized response time.The goal is
2
then to ﬁnd the optimumtraﬃc level that
maximizes Power. We provide the solution
which exposes some great simplicity that
matches the rule of thumb we articulated
above.We deﬁne and present a Univer-
sal Power Proﬁle that works for any sys-
tem of ﬂow and apply it to some impor-
tant stochastic systems. We treat networks
as stochastic systems for which we adjust
the traﬃc level that optimizes Power.In
providing the solution of the Power opti-
mal operating point, we identify the Opti-
mal Power Trajectory. Note, however, that
this is an equilibrium (steady state) view
which does not address the critical dynam-
ics of traﬃc ﬂow in networks. The issue of
network dynamics is then discussed when
we introduce some very recent work on net-

1
Behind this rule of thumb, we often imply the
slightly expanded phrase, ”Keep the pipe’s bottle-
neck just full on average, but no fuller.”

2
From here on, we use superscript \* to denote
the (Power) optimized value of a variable.


work congestion control. That work focuses
on dynamic algorithms that seek to track
the network parameters and ﬂows so as to
match the rule of thumb we describe above
while responding to the network dynamics.

Let us begin with a general model and
apply it ﬁrst to a simple deterministic sys-
tem. Speciﬁcally, consider a ”Good” (inde-
pendent) variable, G in the domain G ≥0
which represents a quantity that we wish
to increase, while at the same time, we con-
sider a general (dependent) ”Bad” function,
B(G), whose value we wish to decrease. A
simple and extreme example of a determin-
istic system of this type is shown in Fig-
ure 1. Speciﬁcally, in Figure 1a we show a
B(G) that remains constant at its minimum
value Bmin as G increases from G = 0 until
the maximum value for G, namely, Gmax, is
reached at which point the system can pro-
vide no further increase in G; if we try to
gain more G we will simply move vertically
up the plot gaining no more G but incur-
3
ring more B(G). Note further, as shown in
Figure 1b, that we cannot provide any less
”Badness” than Bmin and so the horizon-
tal cross-hatched region is inaccessible; sim-
ilarly we cannot provide any more ”Good-
ness” than Gmax and so the vertical cross-
hatched region is also inaccessible. To ﬁnd
the operating point of optimal performance
in the accessible region(clear white region in
Figure 1b), it is clearly at the point β since
that is where we achieve maximum Good-
ness at minimum Badness. No other operat-
ing point is better for any sensible deﬁnition
of optimality.

3
We will interpret this behavior as a determinis-
tic system of ﬂow in Section 3 - and will, in Section
4 and beyond, consider complex stochastic systems
that are more realistic than deterministic ones, and
for which more sophisticated approaches are neces-
sary.


3

## PDF 第 4 页

印刷页码: 4

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=4)

![原页图 p004-01](assets/PAPER002/p004-01.png)



![图像 p004-02](assets/PAPER002/p004-02.png)


(a) A Simple Example of the Function
B(G).

![图像 p004-03](assets/PAPER002/p004-03.png)


(b) Inaccessible regions.

Figure 1: A Simple Deterministic System

Later in the paper, we introduce our
performance metric, Power and use it to
mathematically and graphically identify the
point of optimal performance (i.e., maximal
Power) for this metric in more complex sce-
narios. Power has some remarkable proper-
ties and leads us to the insights about In-
ternet congestion and ﬂow control.

#### 2. Systems of Flow

We consider systems of ﬂow in which a
4
stream of arrivalsenter a system request-

4
The (network) systems we consider refer to ar-
rivals as the arrival of data blocks (e.g., bits, bytes,
packets, messages, etc.).


5
ing servicefrom a network of ﬁnite ca-
6
pacity (service) resources.In such sys-
tems, the inter-arrival times can be deter-
ministic or stochastic as can be the size of
their demands from the resources. The sys-
tem can contain a single resource, or mul-
tiple resources arranged in some conﬁgura-
tion through which the arrivals ﬂow.

We begin by deﬁning notation for sin-
7
gle resourcesystems of ﬂow in which ar-
rivals enter the system requesting service
from a single server and, if that server is
busy, then the arrival joins a queue await-
ing its turn for service. These systems of
ﬂow are the subject of queueing theory \[12\]
for which we deﬁne x as the average time a
customer spends in service and t as the av-
erage time between customer arrivals. Of-
ten we use the following rate notation for
these quantities: x = 1/µ (where µ is the
service rate) and t = 1/λ (where λ is the
arrival rate). Further we combine these two
quantities and deﬁne ρ = x/t = λ/µ as the
system eﬃciency (also referred to as the uti-
lization factor); in general, stable systems
require ρ \< 1.The notation A/B/K is
used for systems in which the interarrival
time probability density function is of type
A, the service time probability density func-
tion is of type B and the system contains
K servers in parallel. In the multiple server
case, ρ = λ/Kµ since the total service rate
available to the arrival stream is Kµ. In all
8
cases, if ρ \> 1, then the system is unstable

5
Typically transmission.
6
Typically network links with a ﬁnite transmis-
sion rate, e.g., bits/sec.

7
We extend this to networks of resources later.
8
In queueing systems, it is generally recognized
that the system is unstable for ρ ≥1, but the
D/D/1 system is considered stable for ρ = 1 if its
initial state has a ﬁnite queue (usually assumed to
be zero).


4

## PDF 第 5 页

印刷页码: 5

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=5)

![原页图 p005-01](assets/PAPER002/p005-01.png)



in that the queues grow without limit (as-
suming the queue has enough storage space,
and if not, then overﬂowing customers are
”lost”, i.e., forced to leave with no service).
To instantiate the A and B types, we use
the letter D to refer to a deterministic den-
sity, the letter M to denote an exponential
density, and the letter G to denote a general
density.

One of the most important and general
results in the theory of such systems of ﬂow
(which applies to stochastic as well as de-
terministic systems) is Little’s Result \[12\]
which states for any such system, that N,
the average of N, the number of customers
in the system, is given by

$\overline N=\rho\mu T(\rho)\qquad\text{(2.1)}$ [原式 p005-02](assets/PAPER002/p005-02.png)


where T(ρ) is the mean system response
9
time (time in queue plus time in service)
and µT(ρ) is referred to as the normal-
ized mean response time.Note that the
minimum mean response time is ordinar-
ily at the ”no-load” point ρ = 0 (when
there is no time spent in queue) and for
single-server systems is simply equal to 1/µ,
that is T(0) = 1/µ; this explains why
µT(ρ) =T(ρ)/T(0) ≥1 is referred to as the
normalized mean response time.

If we consider ﬂow along a connection
for general networks, we identify the fa-
miliar Bandwidth-Delay Product (BDP) as
the product of the BBandwidth (which is
the maximum bandwidth that the pipe can
support for the ﬂow in this connection,
namely, the bandwidth of the slowest link
in this pipe, or, if you will, the Bottleneck
Bandwidth of the link) times the NLDelay
(which is the time to traverse the connection

9
We do not explicitly address latency due to
speed of light, but assume such latency is included
in the service time.


when there is no traﬃc interfering with the
10
ﬂow, i.e., the No-Load Delay). The BDP
plays an important role in our optimizations
below (e.g., see Theorem 8.1).

For the systems of ﬂow considered be-
low, we set G = ρ and we set B(G)=µT(ρ).

#### 3. Deterministic Systems of Flow &
Deterministic Reasoning

Let us now discuss the issue of determin-
istic reasoning for deterministic systems.
Deterministic reasoning is a useful approach
even with stochastic systems since the Law
of Large Numbers \[12\] tells us that in cer-
tain limits, systems with stochastic vari-
ables behave as if those variables are de-
terministic. The deterministic approach al-
lows us to develop insights, intuitions and
rules of thumb regarding optimal perfor-
mance that apply for stochastic systems as
well.

##### 3.1. The D/D/1 System
Letusbeginwithconsideringthe
D/D/1 system (below in Section 6 we con-
sider more interesting systems such as the
classical M/G/1 queueing system). So, the
system D/D/1 is a purely deterministic sys-
tem wherein a steady stream of arrivals en-
ters, one every 1/λ seconds, each of which
spends exactly 1/µ seconds in service. As
long as ρ ≤1, then the previous arrival de-
parts service before (or exactly when) the
next arrival occurs; thus the queue is always
empty and the server contains a customer a
fraction ρ of the time. The response time
for each customer is exactly its service time
and so the system D/D/1 leads to the plot

10
Often NLDelay will be calculated as T(0)
which is the no-load delay for the path under con-
sideration.


5

## PDF 第 6 页

印刷页码: 6

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=6)

![原页图 p006-01](assets/PAPER002/p006-01.png)



of B(G)=µT(ρ) vs G = ρ as shown in Fig-
ure 2.

![图像 p006-02](assets/PAPER002/p006-02.png)


Figure 2: The D/D/1 Deterministic Queueing Sys-
tem

In this ﬁgure, as was the case in Figure
1a, for any reasonable deﬁnition of optimal-
ity, there is little question as to where we
should operate for ”optimality”, and that is
exactly at the obvious “knee” of the curve at
the point β where ρ = 1.0; this achieves the
minimum response time and the maximum
eﬃciency. At this point, it is clear from Eq.
2.1, that the number in system, N, takes
∗
on the optimum value N = 1, that is, for
D/D/1 we note that we have that the ex-
act number in system at optimality is equal
to 1. Our deterministic reasoning is clear,
namely, for optimality, we seek to have the
server busy all the time (maximum through-
put) and to have customers spend zero time
in queue (minimum response time).One
can think of the intuition described here as
controlling the rate of customer arrivals so
as to ”Keep the pipe just full, but no fuller”
where the pipe here has only one space to ﬁll
(i.e., the single server with a single customer
in service and none in queue). Note further
that the BBandwidth of this system is the
maximum rate of the server (pipe), that is µ
customers/sec; moreover, the NLDelay for
an arrival to move through the pipe is 1/µ


sec, and so BDP for this system is exactly
∗
1. We see that BDP = N . These themes
will repeat throughout this paper.

Our main focus in this paper is to iden-
tify the optimum number of customers to
have in the system and, in particular, we
do not focus on the dynamics and time-
dependent behavior of this number. Nev-
ertheless, we point out that the dynamics
of deterministic systems are useful to help
us gain insight.In that spirit, we point
to the material in Section 2.7 of \[13\] in
which we discuss the ﬂuid approximation
for queues and describe how to model time-
dependent behavior. For example, when a
queueing system is temporarily overloaded
(as can occur in Internet connections when a
bottleneck’s bandwidth is temporarily over-
loaded) then the backlog queue will grow
until the load is reduced below the sys-
tem’s capacity at which point the back-
logged queue will begin to ”drain”; the max-
imum backlog occurs just when the overload
subsides. This concept of needing to drain
an overloaded pipe comes up in the algo-
rithms mentioned in Section 7.4.

##### 3.2. The D/D/K System
We now extend the D/D/1 system to
include K servers, i.e., D/D/K. An arriv-
ing customer is assigned to any free server
that is available upon its arrival. First we
consider the case of equal rate determinis-
tic servers, i.e., where a customer spends
exactly 1/µ seconds in service, regardless
which server serves that customer.Once
again, we have a steady stream of arrivals,
one such arrival entering every 1/λ seconds.
Since we have K servers, the total system
service capacity is Kµ customers/sec and
so, in this deterministic system, we can sup-
port a maximum input rate of Kµ arrivals
per second, i.e., λmax = Kµ arrivals per sec-


6

## PDF 第 7 页

印刷页码: 7

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=7)

![原页图 p007-01](assets/PAPER002/p007-01.png)



ond, each of which arrives to ﬁnd a server
just going idle to serve it. The behavior of
this system is the same as that shown in
Figure 2, with β being the optimal operat-
ing point once again. In this case, we see
that each of the K servers is always busy
and no customers are in the queue; that
is we have kept each of the K bottleneck
servers just full, and no fuller (i.e., no over-
ﬂow customers waiting in the queue), re-
∗
sulting in N = K.Note again that the
NLDelay is 1/µ and the BBandwidth is
Kµ, hence BDP=K which once again gives
∗
us BDP = N .

Now consider the D/D/K system with
unequal rates for each server, namely the
kth server has rate µk. The total service ca-
P
K

pacity is now µk customers/sec. In or-
k=1
der to keep (each) bottleneck pipe (i.e., each
server) just full, we feed the system with K
arrival streams, the kth of which consists of
µk customers/sec uniformly distributed in
time and served by the kth server, and then
superimpose these K streams to provide a
P
K
total input of λmax=µk arrivals/sec.

k=1
We then draw the same conclusions as for
the equal rate case above, namely, that each
of the K servers is always busy (i.e., the
number of customers in the system is equal
to the number of resources - servers) and
∗
no customers are in the queue, i.e., N = K
leading to each of them being just full. Let
us calculate BDP for this system.The
BBandwidth is λmax and the no-load de-
lay for traﬃc that ﬂows through the kth
server is 1/µk so the average no-load delay is
the fraction of the traﬃc served by the kth
server, (µk/λmax), times that delay summed
over all k which gives NLDelay=K/λmax;
hence we have BDP = K which once again
∗
shows that BDP = N .


##### 3.3. K D/D/1 Systems in Series
We investigate a chain of K D/D/1 sys-
tems in series as shown in Figure 3.

![图像 p007-02](assets/PAPER002/p007-02.png)


Figure 3: K Resources in Series

##### 3.3.1. K D/D/1 Systems of Equal Capacity
in Series
We ﬁrst consider the case where each of
the servers has equal capacity, i.e., µk = µ
for all k = 1, 2, ..., K. We drive the system
with a deterministic input stream at the
rate λ and so each node in the series network
sees a utilization factor of ρ = λ/µ. Clearly,
the time for a customer to pass through the
entire series network, T(ρ) is K/µ seconds
since there is no queueing in this determin-
istic system (as before) and each customer
spends exactly 1/µ seconds in each of K
nodes. The normalization factor for the re-
sponse time is simply the no-load response
time, namely T(0) = K/µ which, as earlier
is the same as T(ρ) for all ρ ≤1. The proﬁle
for this case is exactly the same as in Fig-
ure 2 except that the vertical axis should
now be labeled T(ρ)/T(0)=(µ/K)T(ρ) in-
stead of µT(ρ), reﬂecting the fact that cus-
tomers must now pass through K nodes.
Unsurprisingly, we identify β as the optimal
operating point again, this being the point
where we obtain maximum throughput (µ
customers/sec) at minimum response time.
We note at β that we have, once again,
kept each of the bottleneck pipes (servers)
just full, and no fuller, and that the num-
ber of customers in the system is equal to
the number of resources, namely, K, that
∗
is, N = K; furthermore, each D/D/1 sys-
tem contains, on average, one customer, i.e.,


7

## PDF 第 8 页

印刷页码: 8

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=8)

![原页图 p008-01](assets/PAPER002/p008-01.png)



∗

N = 1. Calculating BDP we see that the
k
BBandwidth is µ and the NLDelay is K/µ
∗
hence BDP = K and so, again, BDP=N .

##### 3.3.2. K D/D/1 Systems of Dissimilar Ca-
pacity in Series
Nowconsiderthenon-uniformcase
where each server has its own constant ser-
vice rate, namely, the kth server has a rate
µk.This being a series network, all cus-
tomers must visit each of the K servers, so
we must limit the input rate, λ, to assure
that no server has a utilization, ρk that ex-
ceeds unity. Let us identify the service rate
of the slowest server (and there may be more
than one with the same slowest rate) and
label it µs (µs ≤µk for all k); this node is
clearly the bottleneck node of the network.
Since we require that ρk = λ/µk ≤1 for
each node, then λ ≤µs. We seek the opti-
mum operating point, i.e., to maximize the
throughput, λ, and so we set λ = µs. We see
that nodes with service rates greater than
the minimum µs will not be serving at their
full capacity and so will be busy only µs/µk
of the time, thereby reducing the number of
customers in the system to less then K as
opposed to the never-idle case for the opti-
mized uniform case. Importantly, the opti-
mum number of customers in the system has
P
K
now been reduced from K to µs/µk,

k=1
that is,

$\overline{N^*}=\sum_{k=1}^{K}\mu_s/\mu_k\qquad\text{(3.1)}$ [原式 p008-02](assets/PAPER002/p008-02.png)


Once again, the same deterministic intu-
ition applies, namely, that we must ”Keep
the pipe just full, but no fuller” where the
bottleneck is the slowest node(s) in the se-
ries chain; the other nodes are not bot-
tlenecks and therefore are not the criti-
cal pipes about which to be concerned.


(The proﬁle for this case, once again is ex-
actly the same as that shown in Figure 2
except that the vertical axis should now
P
K
be labeled T(ρ)/T(0)=T(ρ)/ 1/µk in-

k=1
stead of µT(ρ) and the maximum achiev-
ablevaluefortheaverageutilization,
ρmax,insteadofreachingρmax=1

P
K

µs/µk
k=1

is ρmax=.)Calculating BDP
K
weseethattheBBandwidthisµs
P
K
andNLDelay=T(0)=1/µk,hence

k=1

P
K

∗
BDP = µs1/µk = N again.
k=1

##### 3.3.3. The Deterministic Single Resource
Finite Population Model
Another manifestation that exposes the
value of deterministic reasoning is evident in
the extension we now consider. The model,
shown in Figure 4a, is that of a ﬁnite popu-
lation of L users accessing a single server re-
source (denoted as R1) in a cyclic fashion, as
in Section 4.11 of \[13\] as well as in \[14\]. We
assume 1/µ seconds is the deterministic ser-
vice time a customer spends being serviced
in the single server and that the determinis-
tic time each user spends in the ”Thinking
Resource” (which we denote by R2) think-
ing up a new request for the single server
(i.e., the classic notion of thinking time), is
1/λ seconds.The system response time,
T(L), is deﬁned as the time spent by a
user in the cloud waiting for and using the
server in this L-user system after that user
has ﬁnished thinking and has just requested
service.Referring to Figure 4b we see in
the top row the behavior for a single user
(L = 1) denoted as ”1” cycling through the
system.We assume the cycle time for a
user is his/her thinking plus service time,
i.e.1/λ + 1/µ which we denote by τmin.
Note that if we begin to increase L, then we
can insert 5 more users (for a total of L = 6
users) without ”bumping into” the ﬁrst user
when he comes back for his next service, as


8

## PDF 第 9 页

印刷页码: 9

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=9)

![原页图 p009-01](assets/PAPER002/p009-01.png)



can be seen in the middle row of Figure 4b.
That is, whenever a user requests service,
the server is always available to him, as if

![图像 p009-02](assets/PAPER002/p009-02.png)


(a) Finite Population System.

![图像 p009-03](assets/PAPER002/p009-03.png)


(b) Cycle time.

Figure 4: The Finite Population With a Single Re-
source Deterministic Model.

that server was his private resource; this
is a perfect ﬁt.If we increase L beyond
6 as in the bottom row of Figure 4b, we
will cause users to wait in the queue un-
til the now extended cycle time τ, ends. In
this case, the critical number of users, which
we denote as the saturation number, Ls is
6. It is easy to see that Ls is simply the
minimum cycle time, τmin divided by the
service time 1/µ, that is Ls = 1 + µ/λ.
In general, we see that this deterministic
system model performs as if the ﬁrst Ls
users appear as if they were collectively just


one user and for each user beyond Ls, the
system response time increases by exactly
one service time (i.e., by 1/µ seconds) and
that user completely interferes with all the
other users. As in our earlier observations,
our ”Keep the pipe just full, but no fuller”
intuition suggests that we drive the sys-
tem with exactly Ls customers (giving an
always busy server and an always empty
queue), thus achieving maximum through-
put and no time wasted queueing (i.e., min-
imum T(L)).

This deterministic performance curve is
shown in Figure 5a.Note, however, that
this is not quite a B(G) vs G curve since
L is not really a G function.Indeed, re-
call that in this Section 2, we have chosen
G = ρ, i.e., system utilization. The mea-
sure, ρ, for this ﬁnite population model, is
simply the fraction of the service capacity
of the service resource, R1 that is utilized
by our population. We have already estab-
lished that Ls is the maximum number of
users that the system can support with no
interference, and so we see that the relative
eﬃciency (ρ) of the server resource R1 is the
fraction of time the resource is being used
in a cycle, which is simply ρ = L/Ls. If we
plot ρ vs L, we obtain the curve in Figure
5b. Note that at the point where L = Ls
we have that there is exactly one user in ser-
vice (i.e., in the ”system” - the cloud) at all
times, and none in queue (all the rest are
thinking) showing again that we are keep-
ing the pipe just full, but no fuller. Clearly,
∗
N = 1. Furthermore, the BBandwidth is
simply µ and the NLDelay in the cloud is
1/µ, hence, BDP = 1. Once again we have
∗
BDP = N = 1.

Looking at Figures 5a and 5b, we can
create a single plot eliminating L and map-
ping µT(ρ) directly vs ρ. This produces Fig-
ure 6 below and we note that this is the


9

## PDF 第 10 页

印刷页码: 10

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=10)

![原页图 p010-01](assets/PAPER002/p010-01.png)



![图像 p010-02](assets/PAPER002/p010-02.png)


(a) The Saturation Number Ls.

![图像 p010-03](assets/PAPER002/p010-03.png)


(b) Eﬃciency ρ.

Figure 5: Performance of the Finite Resource De-
terministic Model.

![图像 p010-04](assets/PAPER002/p010-04.png)


Figure 6:The Finite Resource Deterministic
Queueing System

same Figure 2 that we saw in Sections 3.1
and 3.3 where β is again the optimal op-
erating point (i.e., at the point of minimal


µT(ρ) and maximum ρ or, more generally,
at the point of minimum B(G) and max-
imum G).This process of eliminating an
intermediate variable (in this case, L) will
be used again when we discuss congestion
control in the Internet in Section 7.4 below.

#### 4. Stochastic Systems of Flow

In Section 3, we have been considering
deterministic systems of ﬂow. These con-
siderations have led us to the dominant in-
sight that we should ”Keep the pipe just full,
but no fuller”. This resulted in operating
the systems at their minimum B(G) and si-
multaneously at their maximum (G), which
is the best we could hope for.However,
few systems are truly deterministic and so
we now ask what insights apply to stochas-
tic systems of ﬂow.Indeed, we ﬁnd the
remarkable and satisfying result that the
deterministic insight holds very well (ex-
act in some cases and approximate in oth-
ers). Stochastic behavior leads us to con-
sider queueing systems \[12\] in which the ar-
rival process and/or the service process is
random. The key observation here is that
we cannot drive the system to utilizations
that are as high as for the deterministic sys-
tems. This is because the uncertainties in
the arrival times and the service times (and
even in the path followed through the more
complex networks we consider below) cre-
ate unpredictable bunching of arrivals and
variations in service times; this causes inter-
ference among the objects moving through
the system and increases waiting times even
when the system is not fully loaded.As
a result, we ﬁnd that the loads must be
backed-oﬀfrom the maximum so as to re-
duce the additional waiting times (reducing
B(G)) due to stochastic behavior while at
the same time lowering the eﬃciency (G).


10

## PDF 第 11 页

印刷页码: 11

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=11)

![原页图 p011-01](assets/PAPER002/p011-01.png)



This suggests that we need a more sophis-
ticated balancing of B(G) and G.

Our journey here begins, as in Section 1,
with the consideration of a plot of B(G) vs
G. The key observation is that the typical
performance function for stochastic systems
is not as simple as that shown in Figure 1a
but rather typically looks like that shown in
Figure 7. Here we plot the generic perfor-
mance curve B(G) vs G (instead of µT(ρ)
vs ρ ) in order to prove a theorem (Theorem
5.1) with great applicability.

![图像 p011-02](assets/PAPER002/p011-02.png)


Figure 7: Stochastic Systems.

As earlier, we seek an ”optimum” oper-
ating point for the proﬁle in Figure 7. Look-
ing at this Figure, one wonders if it is bet-
ter to operate at the point α where we get
lots of ”good” G while paying the price of
lots of ”bad” B(G), or conversely, at the
point γ where the reverse is true, i.e., get-
ting little ”good” G and incurring only a
little ”bad” B(G). Somehow, we would like
to identify the intuitive ”knee” of the curve
to help us with this trade-oﬀwhen the knee
is not clearly evident. This tradeoﬀwas not
in question for Figure 1a since the ”knee” of
the curve was readily apparent at the point
β in that ﬁgure. So how can we handle this
tradeoﬀfor more general cases?


#### 5. Power Functions

To resolve this tradeoﬀ, we introduce
a performance metric, called Power, which
we will use to mathematically (and there-
fore precisely) identify the knee of the
curve. Speciﬁcally, we deﬁne Power, P(G),
as the ratio of G divided by the function
B(G), namely, goodness divided by bad-
11
ness. Our objective is to ﬁnd that value
of G which achieves maximum Power, i.e.,
to optimize the tradeoﬀbetween maximiz-
ing G while minimizing the risks that come
12
due to the system behavior B(G).

Our Power deﬁnition below has the at-
tractive property that it leads to intuitive
rules of thumb that are totally consistent
with the deterministic reasoning we ex-
plored in Section 3.Speciﬁcally, Power
leads to the same intuition that the optimal
load on the system is to drive it to ”Keep
the pipe just full, but no fuller” by choosing
it to be the BDP, i.e., such that the av-
erage number in the system should be less
than or equal to the number of resources in
the pipe.

##### 5.1. The Basic Form for Power
We deﬁne Power, P(G), as

$P(G)=\frac{G}{B(G)}\qquad\text{(5.1)}$ [原式 p011-03](assets/PAPER002/p011-03.png)


First, let us assume that B(G) is diﬀer-
entiable and convex with respect to G and
that B(G) \> 0 for G ≥0 . To obtain maxi-
mum Power, we diﬀerentiate to ﬁnd

$\frac{dP(G)}{dG}=\frac{G\frac{dB(G)}{dG}-B(G)}{B^2(G)}$ [原式 p011-04](assets/PAPER002/p011-04.png)


11
We explore a more generalized deﬁnition of
Power in the Appendix.

12
Note that optimizing Power has application
to any ﬁeld of study well beyond those addressed
herein.


11

## PDF 第 12 页

印刷页码: 12

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=12)

![原页图 p012-01](assets/PAPER002/p012-01.png)



Setting this to zero we ﬁnd the condition for
maximum Power to be:

$\frac{dB(G)}{dG}=\frac{B(G)}{G}\qquad\text{(5.2)}$ [原式 p012-02](assets/PAPER002/p012-02.png)


Let us interpret this condition.We ﬁrst
note that a straight line out of the origin of
the \[G, B(G)\] plane that passes through any
point, say \[G1, B(G1)\], has a slope equal to
B(G1)/G1 as shown in Figure 8a. The value
of the slope to any point \[G1, B(G1)\] is thus
seen to be 1/P(G1), and so to ﬁnd the value
of G which maximizes P(G), we need sim-
ply to ﬁnd that point on the function B(G)
for which a line out of the origin to B(G)
has a slope which is minimized. This opti-
∗
mum point occurs at G = Gwhere the line
∗∗
out of the origin to the point \[G, B(G)\]
is tangent to B(G) as shown in Figure 8b.
We also observe that this satisﬁes the op-
timality condition given in Eq.(3), i.e.,
∗
that the slope of B(G) at Gis equal to
the slope of a line out of the origin to the
∗∗
point \[G, B(G)\].

If, however, we drop the requirement
that B(G) be convex, it is possible for this
last condition (i.e., Eq. 5.2 ) to hold at some
point G1 and not maximize Power; an ex-
ample is shown in Figure 9a where there are
∗
two points G1 and Gthat satisfy Eq. 5.2;
∗
in this case the point β at Gwith minimum
slope identiﬁes the optimum.

Let us now drop the requirement that
B(G) be diﬀerentiable and convex. In fact,
B(G) need not have any properties beyond
B(G) \> 0; that is, it need not be diﬀeren-
tiable nor continuous nor convex, etc.In
this case, our key observation above still
holds, namely, that the slope of a line out
of the origin to any point G1 is seen to be
1/P(G1), and so to ﬁnd the value of G which
maximizes P(G), we need simply to ﬁnd
that point on the function B(G) for which


the slope of this line, 1/P(G), is minimized.
An example of such a situation is shown in
∗
Figure 9b, where Gis the optimal power
point.

![图像 p012-03](assets/PAPER002/p012-03.png)


(a) Slope for Straight Line Out of the Origin.

![图像 p012-04](assets/PAPER002/p012-04.png)


(b) The Best Tangent.

Figure 8: Minimum Slope is Maximum Power.

Now let us consider the limiting case of
B(G) as G →∞. If, in this limit, B(G) \<
∗
∞, then the optimum Goccurs for G →∞
since a line out of the origin touching this
ﬁnite limiting value of B(G) will have slope
→0 and the limiting value of P(G) will ap-
proach inﬁnity.

Further, and trivially, we see that the
optimum operating point we found for the
deterministic systems in Section 3 also cor-
responds to optimal power (the slope of a
line out of the origin is minimized at the


12

## PDF 第 13 页

印刷页码: 13

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=13)

> 解析备注。式 (5.2) 的复述含伸缩竖线，已对照原图恢复求值位置。

![原页图 p013-01](assets/PAPER002/p013-01.png)



![图像 p013-02](assets/PAPER002/p013-02.png)


(a) Two Multiple Tangents.

![图像 p013-03](assets/PAPER002/p013-03.png)


(b) Non-diﬀerentiable, Non-convex, Discon-
tinuous B(G).

Figure 9: Finding the Optimum Operating Point
∗
G.

∗
point ρ= 1).

We can now state the following:

Theorem 5.1 (Basic Power Theorem). For
a convex and diﬀerentiable B(G) \> 0 de-
ﬁned for G ≥0, the Power, P(G), is max-
∗
imized at that value of G, namely, G, for
which a straight line out of the origin is tan-
gent to B(G).The analytic condition for
ﬁnding this point is simply Eq. 5.2 above,
namely,

$\left.\frac{dB(G)}{dG}\right|_{G=G^*}=\left.\frac{B(G)}{G}\right|_{G=G^*}$ [原式 p013-06](assets/PAPER002/p013-06.png)


More generally, for any B(G) for which
B(G) \> 0 in the range G ≥0, then P(G) is


∗
maximized at that value of G, namely, G,
for which the slope of a straight line out of
∗
the origin to B(G) is minimized.

Now what does the metric Power have
to say about our intuitive result, ”Keep the
pipe just full, but no fuller”. We address this
by studying some speciﬁc queueing systems
as examples of stochastic systems of ﬂow in
the next sections.

#### 6. Using the Power Metric for Queue-
ing Systems

In this section we determine the opti-
mal operating point for a number of queue-
ing system conﬁgurations.The optimiza-
tion metric we use is Power. We show for
∗
all M/G/1 systems that BDP = N = 1 at
optimization. For some other systems, we
show that the optimized average number in
∗
system, N , is typically less than or equal
to the number of resources in the pipe.

Once again we set G = ρ and B(G) =
µT(ρ).In this case we see that Power is
expressed as the ratio of eﬃciency to nor-
malized response time, i.e.,

$P(\rho)=\rho/\mu T(\rho)\qquad\text{(6.1)}$ [原式 p013-04](assets/PAPER002/p013-04.png)


We will use this deﬁnition throughout the
rest of this paper (and will introduce its gen-
13
eralization in the Appendix).

Since P(ρ) = ρ/µT(ρ) and N = ρµT(ρ),
we see that

$P(\rho)=\rho^2/\overline N\qquad\text{(6.2)}$ [原式 p013-05](assets/PAPER002/p013-05.png)


13
The ratio throughput to response time was ﬁrst
introduced as a measure of power by Giessler, et al
\[15\]; however note our Power deﬁnition in Eq. 5.1 is
far more general and that the more speciﬁc version
of Power we introduced in Eq.6.1 is a ratio of
normalized quantities which provides a metric that
lends itself better to optimization \[16\].


13

## PDF 第 14 页

印刷页码: 14

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=14)

![原页图 p014-01](assets/PAPER002/p014-01.png)



which oﬀers another expression for Power.

Furthermore, since ρ ≤1 and µT(ρ) ≥1
we conclude from Eq. 6.1 that

$P(\rho)\le1\qquad\text{(6.3)}$ [原式 p014-03](assets/PAPER002/p014-03.png)


for all stable queueing systems.

##### 6.1. The Universal Power Proﬁle
As we have said, the plot of µT(ρ) vs ρ
is the common performance plot for queue-
ing systems. Now that we have introduced
P(ρ) as our important optimization metric,
we ﬁnd from Eqs. 6.1 and 2.1 that, indepen-
dent of the queueing system involved, we can
easily plot curves of constant power, P(ρ),
as well as curves of constant average num-
ber in system, N, on the µT(ρ) vs ρ axes
as shown in Figure10a. On this plot we
note that a curve of constant power, say P0,
is simply a (dashed) straight line out of the
origin of slope 1/P0 since from Eq. 6.1 we
have µT(ρ)=ρ/P0; these are shown in Fig-
ure 10a for the sample values P0= 1.0, 0.9,
0.8, ..., 0.1. In addition, since for any par-
ticular average number in system, say N0,
we note from Eq. 2.1 that µT(ρ)=N0/ρ al-
lowing us to plot the family of hyperbola as
(solid) curves in Figure 10a; we show these
for a sample set of values, namely, N0=1/10,
1/4, 1/2, 3/4, 1, 4/3, 2 and 4.
We now introduce the inverse of the nor-
malized response time, namely, the function
T(0)/T(ρ) (which we often write as 1/µT(ρ)
when there is no ambiguity). When plot-
ted against ρ, we conveniently ﬁnd that the
range of this function is fully contained in
the \[1x1\] unit square as shown in Figure 10b
where we have plotted curves of constant
Power and curves of constant N for essen-
tially the same set of values as in Figure 10a.
We refer to this canonical plot of 1/µT(ρ)
versus ρ as The Universal Power Proﬁle. As


![图像 p014-02](assets/PAPER002/p014-02.png)


(a) Power and N for Any Queueing System
.

![图像 p014-04](assets/PAPER002/p014-04.png)


(b) The Universal Power Proﬁle.

Figure 10:Performance Curves for any Single
Server Queueing System.

above, these curves are independent of the
queueing system involved. In this case we
note the dual situation to that of Figure 10a
in that the curves of constant power are now
hyperbola (since for any P0, 1/µT(ρ)=P0/ρ
shown as dashed lines) and curves of con-
stant N are now straight lines out of the ori-
gin (since for any particular average number
in system, say N0, 1/µT(ρ)=ρ/N0 shown as
solid lines).

For consistency, in both parts of Fig-
ure 10 we have shown the constant Power
curves as dashed lines and the constant N
curves as solid lines. Let us observe in Fig-


14

## PDF 第 15 页

印刷页码: 15

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=15)

![原页图 p015-01](assets/PAPER002/p015-01.png)



ure 10a, that at ρ = 1, the constant Power
curves intersect the vertical axis at 1/P0 and
the constant N curves intersect this verti-
cal axis at N0. This situation is reversed for
the Universal Power Proﬁle in Figure 10b
in that at ρ = 1 the constant Power curves
intersect the vertical axis at P0 and the con-
stant N curves intersect the vertical axis at
1/N0. However, in this normalized inverse
case of the Universal Power Proﬁle, we have
in addition that the constant Power curves
intersect the line 1/µT(ρ) = 1 at ρ = P0
and the constant N curves intersect the line
1/µT(ρ) = 1 at ρ = N0. Another advantage
of the Universal Power Proﬁle is that we can
see the full range of P and N curves in the
compact region of the \[1x1\] plot whereas in
the ordinary plot of µT(ρ) vs ρ, the upper
limit of the vertical axis shown will limit the
visibility of large values of N (note that for
these queueing systems, we need only con-
sider P(ρ) ≤1 as seen in Eq. 6.3).

Given our discussion earlier for deter-
ministic systems, we note that β, the op-
timal deterministic operating point for our
systems, is easily located on both plots of
Figure 10. Speciﬁcally, β is identiﬁed with
∗∗
the point N = 1 and ρ= 1 (where also
P(ρ) = 1 and µT(ρ) = 1) as shown in
both parts of the Figure. In addition, for
all single resource systems, we have that
BDP = 1.

Once we apply both plots in Figure 10
to a given class of queueing systems (as for
example in Section 6.3 for M/G/1), we can
plot the actual 1/µT(ρ) vs ρ curves to in-
vestigate the behavior of that class.

##### 6.2. The M/M/1 Queueing System
We begin by applying the Power metric
to the classic queueing system M/M/1 \[12\].

For M/M/1, we know that µT(ρ) =
2
1/(1 −ρ). Thus, dµT(ρ)/dρ = 1/(1 −ρ).


Applying Eq.5.2, we see that optimal
Power occurs for that ρ which satisﬁes ρ =
1 −ρ, i.e., ρ = 0.5. That is, the maximum
∗∗
Power occurs at the point G, where G=
∗
ρ= 0.5. In addition, at maximum Power,
µT(0.5) = 2 = 2µT(0). Thus, for M/M/1,
the optimum Power point occurs at half the
maximum eﬃciency and twice the minimum
normalized response time.Moreover, the
maximum Power is 1/4. Furthermore, we
know for M/M/1 that N, the average num-
ber in system, is given by N = ρ/(1 −ρ).
∗
Hence, at optimality, we see that N = 1 .
Thus, we have the key result for M/M/1

$\overline{N^*}=1\qquad\text{(6.4)}$ [原式 p015-02](assets/PAPER002/p015-02.png)


∗
andρ=0.5.Furthermore,the
BBandwidth is simply µ and the NLDelay
is the average service time 1/µ;hence,
BDP = 1. Once again we have BDP =
∗
N = 1.This result in Eq.6.4 is espe-
cially pleasing since, as we saw from Sec-
tion 3, our deterministic reasoning of ”Keep
the pipe just full, but no fuller” suggests
that we keep exactly one person in the sys-
tem in order to maximize eﬃciency (the
single server is always busy) while mini-
mizing response time (no one is on queue
wasting time). However, we cannot control
the M/M/1 system deterministically (it is
a stochastic system), and so this optimum
Power result says that for M/M/1, control
the input rate so as to keep one person in
the system on average; occasionally, there
will be more than one in system which adds
additional (wasted) response time and occa-
sionally there will be no one in the system
which reduces eﬃciency, but by setting the
average number in system = 1, we are doing
the best possible. From now on, we will im-
ply, but usually omit, the additional phrase
on average to our intuitive rule ”Keep the


15

## PDF 第 16 页

印刷页码: 16

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=16)

![原页图 p016-01](assets/PAPER002/p016-01.png)



pipe just full on average, and no fuller”.
These results for M/M/1 were ﬁrst shown
by the author \[2\].

Another way to think about these re-
sults is as follows. We recognize that in a
pure deterministic system, we keep exactly
one person in the system in order to max-
imize Power (i.e. ρ = 1 giving 100% uti-
lization of the server and no one ever in the
queue wasting time). However, in a stochas-
tic system, we must account for ﬂuctuations
which cause queues to form, and to ame-
liorate the waste due to these queues, we
allocate some residual system capacity to
absorb the random ﬂuctuations (this is the
”Balance of Power Principle” for Pareto op-
timal power as articulated by Yemini \[17\])
. In the case of M/M/1 we just found it
optimal (with regard to Power) to load the
server at only 50% eﬃciency, leaving the
other 50% to absorb the stochastic ﬂuctua-
tions. We will see this numerous times be-
low where we ﬁnd it optimal to back oﬀfrom
the 100% utilization that optimizes pure de-
terministic systems and accept lower uti-
lization of bottleneck resources to amelio-
rate the eﬀects of stochastic traﬃc, while
at the same time accepting some additional
response time.

##### 6.3. The M/G/1 Queueing System
We now extend our analysis to the more
general M/G/1 queueing system\[12\]. As in
Sections 2 and 6 we set G = ρ and B(G) =
µT(ρ).We will now apply the results of
Section 5.1 to M/G/1. We know from Eq.
2
ρ(1+C)

b

5.71 of \[12\] that µT(ρ) = 1 +where

2(1−ρ)
Cb is the coeﬃcient of variation for the ser-
vice time (i.e., the service time standard
deviation divided by its mean).Prepar-
ing to apply Theorem 5.1, we observe that

2
1+C
b
dµT(ρ)/dρ =and that µT(ρ)/ρ =
2
2(1−ρ)


2
1+C
b
1/ρ +.Equating these last two as
2(1−ρ)
the condition for optimality, we see that
maximum Power occurs at that ρ, namely

∗22
∗ρ(1+C)

b

ρ, which satisﬁes 1 =. Now re-

∗2
2(1−ρ)
∗
call that N = ρµT(ρ) and using ρin this
∗
expression for N produces N = 1 as the
condition for optimal Power for all M/G/1
queueing systems!This interesting result
for M/G/1 was ﬁrst shown by the author in
\[3\]. Once again, we see that our determin-
istic reasoning of ”Keep the pipe just full,
and no fuller”, leads us to obtaining optimal
Power by running the system at a level such
that the optimal average number in system,
∗
N , is exactly equal to 1, i.e.,

$\overline{N^*}=1\qquad\mathit{for}\ M/G/1\qquad\text{(6.5)}$ [原式 p016-02](assets/PAPER002/p016-02.png)


Just as for D/D/1 and M/M/1,the
BBandwidth is clearly µ and the NLDelay
∗
is T(0)=1/mu, hence BDP = 1 = N .

Moreover, as shown in \[3\], the optimal
∗
load, ρ, is

1
∗

ρ=pfor M/G/1 (6.6)

2
1 +(1 + C)/2

b

As noted earlier, with stochastic systems,
at optimality, we must allocate some resid-
∗
ual capacity, 1 −ρ, to absorb the stochas-
tic ﬂuctuations, and for M/G/1 we see that

√

∗
this allocation of 1−ρranges from2−1 =

2
0.414 (when C= 0, i.e., M/D/1) to 0.5
b
2

(when C= 1, i.e., M/M/1), to 1 (when
b
2

C= ∞). This basic results in this para-
b
graph are generalized in Appendix B..

Let us now examine the performance of
the M/G/1 system by ﬁlling in its behav-
ior on the plot we showed in Figure 10a (we
choose not to clutter this ﬁgure with the full
set of curves from Figure 10a - speciﬁcally,
∗
we only need N = 1); this gives us Figure
11a in which we show µT(ρ) vs ρ for a num-
2
ber of M/G/1 cases (i.e., C= 0 which is

b


16

## PDF 第 17 页

印刷页码: 17

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=17)

![原页图 p017-01](assets/PAPER002/p017-01.png)



2

M/D/1, C= 1 which is M/M/1, and oth-
b
2

ers up to C= 32). We show the tangent
b
out of the origin which locates the optimum
14
operating pointfor each of these curves
and the locus of these optimal points is ex-
∗
actly at N = 1 as just proven. Note, as
with M/M/1, that the optimum has moved
from the deterministic optimum at point β
to the set of points {β2} in the interior
C

b
of the diagram at various values of ρ and
µT(ρ), but still maintaining the value of
∗
N = 1. This is interesting and elaborated
upon in the next paragraph.

We now examine the performance of
M/G/1 on the Universal Power Proﬁle of
Figure 10b giving us Figure 11b in which we
show 1/µT(ρ) as curved solid lines and P(ρ)
as thin concave solid curves. Once again,
in order to reduce any possible clutter, we
∗
show only N = 1 and a smaller number
of power curves than we did in Figure 10b.
Note that maximum Power occurs for a set
of points that lie on the line f(ρ) = ρ
shown as a linear heavy solid line at unit
slope. This follows since, as we noted above,
N = ρµT(ρ) and if we set N = 1 in this
last equation, we see that the intersection
of 1/µT(ρ) = ρ occurs at N = 1. That is,
once again we see that the optimum occurs
∗
at N = 1. Observe that β is the optimal
operating point for the deterministic case of
D/D/1, but that for M/G/1 we ﬁnd {β2},
C

b
the set of optimal operating points, moving
2
down the line f(y) = ρ as Cgrows. Note

b
well that all of the optimal operating points
∗
lie on the line N = 1 and so we may refer
∗
to this line, N = 1, as the ”Optimal Power
Trajectory”. As we have remarked, the best
one can hope for is to operate at the deter-
ministic point µT(ρ) = 1 and ρ = 1, but as

14
We denote these optimal operating points as
β2.
C

b


![图像 p017-02](assets/PAPER002/p017-02.png)


∗
(a) Optimality at N= 1

![图像 p017-03](assets/PAPER002/p017-03.png)


(b) The Universal Power Proﬁle for M/G/1.

Figure 11: The Queueing system M/G/1.

the stochastic component increases (in the
2

case of M/G/1 as Cgrows), we must leave
b
more and more capacity (i.e., lower utiliza-
tion ρ while incurring more delay µT(ρ)) to
allow the system to absorb the ﬂuctuations.
The point to be made is that, wherever we
are on the Optimal Power Trajectory, we al-
∗
ways maintain N = 1 (”Keep the pipe just
full, and no fuller”).And, this intuition
comes right out of our deterministic reason-
ing supported by the BDP.

Let’s examine this M/G/1 Universal
Power Proﬁle plot a bit further.We de-
ﬁne y(ρ) = 1/µT(ρ). First we show that


17

## PDF 第 18 页

印刷页码: 18

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=18)

![原页图 p018-01](assets/PAPER002/p018-01.png)



y(ρ) is symmetrical around the line f(ρ)=ρ.
This requires that ρ = y(y(ρ)) and this is
easily established from the expression for
2(1−ρ)
y(ρ)=2. Further, we recall from
2(1−ρ)+ρ(1+C)
b
Section 6.1 that Power on this plot is a
set of hyperbolas (shown as dashed lines),
each for a constant value of Power (i.e.,
1/µT(ρ) = P0/ρ). By deﬁnition, these hy-
perbolas are clearly symmetrical about the
line f(ρ)=ρ.For a given y(ρ), one seeks
that constant Power curve (dashed hyper-
bola) of maximum value with which y(ρ) in-
tersects. Since both functions are symmet-
ric about the line f(ρ)=ρ this will be a point
of tangency (at a slope of −1) and will pro-
vide maximum Power, which, as was stated
above, will lie on the line f(ρ)=ρ which we
∗
have shown is the line N = 1.

##### 6.4. The G/M/1 Queueing System
The queueing system G/M/1 does not
enjoy the canonic properties of the M/G/1
system. That is, we no longer ﬁnd that the
optimal Power point occurs when N = 1 as
we did for all M/G/1 systems. However, we
do ﬁnd intuitive results similar to our earlier
intuition which warns us about pumping too
much traﬃc into the pipe’s bottleneck, i.e.,
we ﬁnd for a large class of G/M/1 systems
∗
that N ≤1.

We begin by looking at a class of G/M/1
2
systems in which Ca, the coeﬃcient of vari-
2
ation of the interarrival time, satisﬁes Ca≤
1. This is the class of systems where the in-
terarrival time distribution is a k-stage Er-
langian distribution \[12\]. In particular, it
is shown in \[16\] for all k-stage Erlangian
∗
distributions, that 0.796 ≤N ≤1.0 with
∗
N = 1 for k = 1 (which is equivalent to
M/M/1) and decreasing monotonically to
∗
N = 0.796 as k →∞(which is equivalent
∗
to D/M/1). Thus we see that N hovers
∗
near N = 1; apparently the Power metric


is more sensitive to the stochastic behavior
of the arrivals than it is to the stochastic
behavior of the service times, but similarly
drops the load (reducing the system eﬃ-
ciency) to avoid potential queue buildups.
By way of illustration, we show an example
of a G/M/1 system that behaves approx-
imately as does M/G/1.Speciﬁcally, our
example is the E2/M/1 system described in
∗
Problem 6.2 of \[12\]. We ﬁnd N = 0.890
as the condition for optimal Power. Of spe-
cial note is how close to our earlier M/G/1
∗
optimal value of N = 1 is this case.In
Figure 12, we show the usual Power Proﬁle
for this E2/M/1 system. Note that the op-
timum, denoted by the label β, is close, but
not (as earlier) at, the intersection of ρ and
1/µT(ρ).

![图像 p018-02](assets/PAPER002/p018-02.png)


Figure 12:Optimality for the Queueing System
E2/M/1

Let us now look at G/M/1 systems in
2
which Ca≥1. Such a class includes the
Hyperexponential interarrival time distri-
bution \[12\]. In \[16\], it is shown for a class
of Hyperexponential distributions, that as
2 ∗
Ca→∞, then N →0. Again we suspect
this is the eﬀect of the Power metric re-
sponding to the potential queue buildups
as Ca grows. It is worthwhile to note that


18

## PDF 第 19 页

印刷页码: 19

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=19)

![原页图 p019-01](assets/PAPER002/p019-01.png)



∗
N ≤1 for these G/M/1 systems which
supports the ”...but no fuller” portion of
our intuitive conclusions.

##### 6.5. The M/M/K Queueing System
As a further extension, let us extend this
concept of ”Keep the pipe just full, and no
fuller” by looking at the multiple server sys-
tem M/M/K \[12\]. As usual, we set G = ρ
and B(G) = µT(ρ).

![图像 p019-02](assets/PAPER002/p019-02.png)


(a) Limiting Behavior →D/D/1.

![图像 p019-04](assets/PAPER002/p019-04.png)


(b) Power.

Figure 13: The Queueing system M/M/K.

The limiting behavior of µT(ρ) vs ρ for
M/M/K as K →∞is the same as the be-
havior of D/D/1 as was shown in \[3\]. This


behavior is shown in Figure 13a. Moreover,
we see from Figure 13b that as K increases,
the optimum Power occurs at an increasing
value of ρ which suggests that the optimum
∗
N is also increasing with K. Speciﬁcally,
we see from \[3\] as shown in Figure 14 below,
that at optimum Power, there are, on aver-
age, approximately K customers in the sys-
∗
tem (one for each server), i.e., N ≈K, but
∗
also N ≤K once again supporting ”Keep
the pipe just full, but no fuller” where the
pipe consists of K servers, each of which
is busy serving approximately one customer
on average (and no ”extra” customers are
wasting their time waiting in the queue).

![图像 p019-03](assets/PAPER002/p019-03.png)


Figure 14: The Optimum Number in System is Ap-
proximately K for M/M/K

##### 6.6. Summary for the Power Metric for
Queueing Systems
The overwhelming intuition we extract
from this Section 6 is that optimizing Power
leads to the same deterministic intuition as
earlier, namely that the optimal load on the
system drives it to ”Keep the pipe just full,
∗
but no fuller” by choosing N to be the
∗
BDP (which results in N typically being
less than or equal to the number of resources
in the pipe). In addition, we introduced the


19

## PDF 第 20 页

印刷页码: 20

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=20)

![原页图 p020-01](assets/PAPER002/p020-01.png)



Universal Power Proﬁle and the Optimal
Power Trajectory as tools of great general-
ity in the study and evaluation of stochastic
systems of ﬂow.

7. ApplicationstoOptimizationof
Networks

Let us now extend our use of Power to
ﬁnd optimum operating points for networks
with stochastic traﬃc.By networks, we
mean networks of queues, i.e., systems of
more than one service station, be it in a par-
15
allel network, a ﬁnite population network,
a series network, or a more general network
of arbitrary topology. The series networks
discussed in Section 7.2 below are of special
interest to our later discussion in Section 7.4
on Internet congestion control since an In-
ternet TCP connection can be modeled as
a path of links in series between the source
and destination nodes of that Internet con-
nection.

As usual in these systems of ﬂow, we set
G = ρ and B(G) = T(ρ)/T(0), the nor-
malized average response time for data to
traverse the network. In these networks, the
normalization constant we use is T(0) which

15
We do not pursue parallel networks in this pa-
per, but point to some of the results in \[18\] and \[19\]
which include the following. Consider a Poisson ar-
rival stream at rate λ which splits into K streams,
where the kth stream has rate λk = pkλ according
to a given set of probabilities, pk. Each stream is
served by its own parallel server with mean service
time xk. If the service time for each is exponentially
distributed and if we scale λ to maximize Power for
P
K

∗

the system, we ﬁnd that µs/µk ≤N ≤K

k=1
where, as usual, µk is the service rate of the kth
server and µs is the slowest of the exponential
servers.If the λk can be selected independently
∗
to maximize Power for the system, then N = K.
On the other hand, if the service time for each is
of its own General type (G), and if ρk=ρ ∀k, then
∗
optimum Power gives N = K.


is the average time to traverse the network
when no other traﬃc is in the network (i.e.,
the ”no-load” response time); for each of
the networks considered below, we will give
explicit expressions for T(0).

In the case of networks below, we ﬁnd
we occasionally need to distinguish between
maximizing global network power and max-
imizing the power of the individual ﬂows. In
addition we will discuss the issue of whether
we can control all the ﬂows in the network
or if the ﬂows act on their own. These issues
add considerable complexity to the discus-
sion.

7.1. TheStochasticFinitePopulation
Model
This discussion of ﬁnite population net-
works is of limited importance for us, but we
include it to expose the way in which these
networks reinforce our continuing theme of
the value of deterministic reasoning and its
aﬃrmation of the rule of thumb ”Keep the
Pipe Just Full, But No Fuller” .

We now return to the single resource
ﬁnite population model of Section 3.3.3
shown earlier in Figure 4a, but this time we
consider a stochastic system in which the
service times are exponentially distributed
with the same mean as earlier, namely 1/µ
seconds, and the thinking time is exponen-
tially distributed with the same mean as
earlier, namely, 1/λ seconds. The mean re-
sponse time, T(L), is deﬁned as the mean
time spent by a user in the cloud wait-
ing for and using the cloud server, R1, in
this L-user system after that user has ﬁn-
ished thinking and has requested service
from the cloud shown.The deterministic
system model of Section 3.3.3 gives us a
lower bound for µT(L) in this stochastic
system, and that is shown in Figure 15a
as the dashed line whereas the true mean


20

## PDF 第 21 页

印刷页码: 21

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=21)

![原页图 p021-01](assets/PAPER002/p021-01.png)



response time for the stochastic system is

![图像 p021-02](assets/PAPER002/p021-02.png)


(a) Mean Response Time.

![图像 p021-04](assets/PAPER002/p021-04.png)


(b) Eﬃciency vs ρ.

Figure 15:Performance of the Finite Resource
Stochastic Model.

shown as the solid line in Figure 15a (this
curve was calculated using Eq. 4.65 from
\[13\] for which the parameters were chosen
as λ = 0.2, µ = 1.0 and thus Ls = 6).
We also plot the eﬃciency, ρ vs L in Figure
15b for these same parameters (where the
dashed line is the deterministic ideal upper
bound case from Section 3.3.3 and the true
eﬃciency is the solid line). Our ”Keep the
pipe just full, but no fuller” intuition sug-
gests that we drive the system with the op-
∗
timum value Lin the range of Ls customers
(giving an almost busy server and an almost
empty queue), but since the system is ac-
tually stochastic we expect to load it below
it’s saturation point (as discussed in Section


∗
4), that is, we expect L\< Ls. As we did
in Section 3.3.3, we can cross-plot the two
graphs of Figure 15 and create a single plot
eliminating L and mapping µT(ρ) directly
vs ρ; this is shown in Figure 16.

![图像 p021-03](assets/PAPER002/p021-03.png)


Figure 16: The Finite Resource Queueing System

Unsurprisingly, it turns out that when
we calculate the Power for this stochastic
system we ﬁnd that the optimum Power
∗
point does actually result in L\< Ls; in-
deed, for the example shown in Figure 15,
∗
we ﬁnd that the optimum L≈4 and this
corresponds to the tangent line out of the
origin of Figure 16 which occurs at ρ ≈
0.6 and identiﬁed by the optimal operat-
ing point β as usual. Most importantly, we
ﬁnd for this example our earlier intuition
∗
that the deterministic optimum N = 1
holds very well in this example for which
∗
we ﬁnd the stochastic optimum N ≈1. As
in the deterministic case in Section 3.3.3,
BDP = 1.

##### 7.2. Series Networks
As we stated above, the series networks
discussed herein are of special interest to
our later discussion in Section 7.4 on Inter-
net congestion control since a single Internet
TCP connection can be modeled as a path
of links in series between the source and
destination nodes of that Internet connec-
tion. This discussion of series networks is of


21

## PDF 第 22 页

印刷页码: 22

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=22)

![原页图 p022-01](assets/PAPER002/p022-01.png)



value in modeling and optimizing the per-
formance of single ﬂows over Internet con-
nections.A summary of our ﬁndings for
series networks, as well as other related re-
sults is given in Theorem 8.1 of Section 8.

##### 7.2.1. The Series Network of K Identical
M/M/1 Queueing Systems
We ﬁrst consider a series network con-
sisting of K identical M/M/1 queueing sys-
tems in tandem, i.e, a stochastic version
of the series network considered in Section
3.3.1.This system was considered in our
previous paper \[2\] in which we assume each
M/M/1 system is independent of the others
(see the Independence Assumption of \[12\]).
ρ is, as usual, the eﬃciency of each queueing
system (and, due to them being identical, is
also the eﬃciency of the entire tandem sys-
tem). The results for this network are that
∗
optimal Power occurs at ρ= 0.5 for each
member of the K-member chain and that
∗
N , the average number of customers in the
full chain, is

$\overline{N^*}=K\qquad\text{(7.1)}$ [原式 p022-03](assets/PAPER002/p022-03.png)


and these Kare uniformly distributed
among the K members such that for each
member, say the kth member of the chain,
∗
the Power optimal average number is N =

k
1 (as in Section 3.3.1). Once again, we see
that each node is an equivalent bottleneck,
and so each node satisﬁes ”Keep the pipe
just full, and no fuller”. The BBandwidth
is obviously µ and the NLDelay to pass
through the chain is K/µ, hence, BDP =
∗
K. Once again we have BDP = N = K.

##### 7.2.2. The Series Network of K Heteroge-
neous M/M/1 Queueing Systems
Next we consider a series network con-
sisting of K heterogeneous M/M/1 queue-
ing systems in tandem, i.e., the kth server
has a mean service time of 1/µk seconds;


this is a stochastic version of the series
network considered in Section 3.3.2.As
shown in \[16\] and \[20\], we ﬁnd that when
∗
Power is optimized, then N ≤K and also
P

K∗2 ∗

∗

N =(N )where N is the Power op-

k=1kk

timized average number in the kth node of
the tandem. Furthermore, in \[16\] it is shown
P
K

∗
that µs/µk ≤N where µs is the rate
k=1
of the slowest server, i.e., µs ≤µk for all k.
∗
Thus, at optimal Power we see that N is
bounded above and below by

$\sum_{k=1}^K\frac{\mu_s}{\mu_k}\le\overline{N^*}\le K\qquad\text{(7.2)}$ [原式 p022-02](assets/PAPER002/p022-02.png)


The BBandwidth is simply µs and the
NLDelay to pass through the chain is
PP
KK

1/µk, hence, BDP=µs/µk. In
k=1 k=1

∗
this case we have BDP ≤N ≤K.

##### 7.2.3. The Series Network of K Identical
”M/D/1” Queueing Systems
Again we consider K servers in series,
the ﬁrst of which is fed with Poisson traﬃc,
but now where the service time of each user
is constant (and identical) at each server.
The ﬁrst node is an M/D/1 queue, but the
subsequent nodes are more complicated; we
abuse the notation and refer to this as a
series of ”M/D/1” systems. In \[19\] we show
that

$\overline{N^*}=K\qquad\text{(7.3)}$ [原式 p022-04](assets/PAPER002/p022-04.png)


This equation is true even though the
average number in the ﬁrst member of the
chain is considerably larger than the num-
ber in each of the subsequent members of
the chain; speciﬁcally, all queueing occurs
in the ﬁrst node, and no queues form at any
nodes beyond the ﬁrst. We also note that
the (Power) optimal load for this system is

√

∗2K

ρ=√. Here, as in both series systems

1+2K

with identical servers we studied above (i.e.,


22

## PDF 第 23 页

印刷页码: 23

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=23)

![原页图 p023-01](assets/PAPER002/p023-01.png)



the K D/D/1 systems of Section 3.3.1 and
the K M/M/1 systems of Section 7.2.1), we
see the full meaning of ”Keep the pipe just
full, and no fuller” at optimal Power, i.e.,
on average, as many customers are allowed
in the tandem as there are nodes in the tan-
dem (i.e., K). The BBandwidth is µ and
the NLDelay to pass through the chain is
K/µ, hence, BDP = K.Once again we
∗
have BDP = N = K..

##### 7.2.4. The Series Network of K Heteroge-
neous M/D/1 Queueing Systems
Here again we consider K servers in se-
ries, the ﬁrst of which is fed with Pois-
son traﬃc, and where the service time of
each user is constant at each server, but in
this case, they need not be identical; hence
we refer to this as a heterogeneous system.
Again, the ﬁrst node is an M/D/1 queue
and the subsequent nodes are more com-
plicated. As in Section 7.2.2, let us label
the slowest server in the chain as the ”satu-
rated” server and denote it by the subscript
s and whose average service time is 1/µs.
It was shown in \[21\], \[22\] and \[23\] that this
series chain has a mean response time equal
P
K

to the sum of 1/µk for k̸=s plus the
k=1
response time of a single M/D/1 queue with
a service time equal to the maximum of the
service times of the chain (i.e., with a ser-
vice time = 1/µs); thus we see that

$T(\rho)=\frac{\rho_s}{2\mu_s(1-\rho_s)}+\sum_{k=1}^{K}1/\mu_k\qquad\text{(7.4)}$ [原式 p023-03](assets/PAPER002/p023-03.png)


For this system, we show in \[19\] that at
maximum Power, we have

$\overline{N^*}=\sum_{k=1}^{K}\frac{\mu_s}{\mu_k}\le K\qquad\text{(7.5)}$ [原式 p023-04](assets/PAPER002/p023-04.png)



The BBandwidth is the service rate of the
slowest server, µs, and the NLDelay to
P
K
pass through the chain is 1/µk, hence,

k=1
P
K

BDP=µs/µk.In this case we have
k=1
∗
BDP = N ≤K.

Note if we compare Eqs. 7.2 and 7.5, we
see that for the heterogenous cases, we have

$\overline{N^*}_{M/D/1}\le\overline{N^*}_{M/M/1}\qquad\text{(7.6)}$ [原式 p023-02](assets/PAPER002/p023-02.png)


whereas for identical cases (Eqs.7.1 and
∗∗
7.3) we have that N M/D/1 = N M/M/1 =
K, and, of course, for both identical cases
∗
we have BDP = N = K.

It is also interesting to see that whereas
∗
N is independent of the order of the indi-
∗
vidual nodes, the individual values for N

k
do depend on their order (and although it
is tempting from Eq.7.5 to think that
∗

N = µs/µk, it is not true).
k

In this important case, we have the same
guiding intuition, ”Keep the pipe just full,
and no fuller”. Note as well that whereas
queueing systems in general can operate
with N at very large numbers, our result
in Eq. 7.5 shows that the Power optimal
average number in system does not exceed
the number of servers in the system! Fur-
thermore, since the message length does not
change as it travels along an Internet con-
nection, this M/D/1 series network is often
used to model a TCP connection in today’s
Internet which we discuss below in Section
7.4.

##### 7.3. The General Network of K Heteroge-
neous M/M/1 Queueing Systems
A general computer network with K
nodes was modeled and analyzed by the au-
thor in \[24\] and used to evaluate its perfor-
mance. The model used was a modiﬁcation
of Jackson networks \[25\]. The Power met-
ric can be extended to this model as well,


23

## PDF 第 24 页

印刷页码: 24

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=24)

![原页图 p024-01](assets/PAPER002/p024-01.png)



and it can be shown \[26\] that maximizing
Power based on the mean response time of
the network derived in \[24\] leads to the con-
sistent conclusion that, if the traﬃc can be
so arranged, then the traﬃc at each node in
the network should be chosen so that there
should be an average of exactly one cus-
∗
tomer in each node, i.e., N = 1; this also

k
∗
gives us that N = K. Once again we see
the deterministic rule of thumb ”Keep the
pipe just full, but no fuller” where each node
may be a bottleneck. However, it is not gen-
erally true that this traﬃc pattern can be
achieved for an arbitrary network. For the
more realizable model where the traﬃc ma-
trix is given (rather than designed as with
\[26\]), then in \[16\], it is shown that if we
scale all traﬃc levels so as to optimize Power
P
K∗2
∗
for the total network, then N =(N )

k=1k

∗
and in particular, N ≤K, where K is the
number of links in the network, a result we
16
have seen so many times.

Selecting a feasible set of Power opti-
mum ﬂows in a general network is chal-
lenging.One approach to the problem is
that presented in \[17\] in which is consid-
ered Pareto optimum allocations of ﬂow us-
ing the metric of Power which balances the
individual gains of a ﬂow against the inter-
ference that ﬂow may cause other users. We
mentioned this approach earlier in Section
6.2 where we saw the need to leave suﬃ-
cient server capacity to absorb the ﬂuctu-
ations in the traﬃc. Another approach for
general networks as considered in \[27\] uses
Nash Equilibrium as the greedy algorithm
for ﬂow control formulated as a multi-user
noncooperative game and it is shown that

16
The problem of ﬁnding optimal ﬂow to mini-
mize response time alone (this was before the con-
cept of Power was introduced) in these general net-
works was solved much earlier and led to the Flow
Deviation algorithm\[28\].


there exists an equilibrium set of Power op-
timized (Nash) ﬂows.

##### 7.4. Internet Congestion Control
The concept of optimal Power (and thus
optimal traﬃc in the pipe) is a natural met-
ric for computer networks.Recently, the
Google ”make-TCP-fast” team \[1\] used the
principle of optimum Power to control of
the amount of in-ﬂight data as articulated
in \[2\] and \[3\] to dramatically improve con-
17
gestion control in the Internet.This is
a TCP ﬂow control algorithm from Google
that they call BBR (Bottleneck Bandwidth
Round-trip propagation time). They pro-
vide a ﬁne elucidation of the behavior of
a (full-duplex) TCP connection in a net-
work by recognizing that the behavior of
18
that connection is the sameas a single link
with the same round-trip time and the same
bottleneck bandwidth as has the connec-
tion itself. By using a deterministic model,
they identify the bounds on performance in
terms of RTprop, the minimum round-trip
time to cycle the connection with no con-
gestion, and BtlBW, the bottleneck band-
width of the connection.They refer to
the product BtlBW\*RTprop as the ”pipe’s
bandwidth-delay-product”; of course this
is the same as our BDP (except we con-
sider the one-way Bandwidth Delay Prod-

17
The reason that the early work of 40 years ago
took so long to make its current impact is because
in \[31\] it was shown that the mechanism presented
in \[2\] and \[3\] could not be implemented in a decen-
tralized algorithm. This delayed the application of
Power until the recent work by the Google team in
\[1\] demonstrated that the key elements of response
time and bandwidth could indeed be estimated us-
ing a distributed control loop sliding window span-
ning approximately 10 round-trip times.

18
As we commented in Section 7.2.4, this equiv-
alence derives from earlier work by \[21\], \[22\] and
\[23\].


24

## PDF 第 25 页

印刷页码: 25

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=25)

![原页图 p025-01](assets/PAPER002/p025-01.png)



uct, which is easily converted to theirs).
They plot the round-trip time as well as
the delivery rate, each versus the amount
of data in ﬂight (as shown using two cou-
pled graphs in their Figure 1). Their cou-
pled plot is similar to the plot that we pre-
sented as two separate plots in Figures 15a
and 15b. Here we choose to replot the in-
formation in their coupled graph onto a sin-
gle graph of Round-Trip Time vs. Delivery
Rate, (similar to what we did to create the
graph in Figure 16) as shown in Figure 17;
the straight line behavior is a consequence
of their deterministic model, but to show
the qualitative performance of a stochas-
tic connection, we have added the convex
dashed line as the round-trip response time
curve.Note that this is a B(G) vs G
plot where G=Delivery Rate (i.e., through-
put) and B(G) = Round-trip Time (i.e., re-
sponse time). This straight line plot is very
much like the plot of K D/D/1 systems
in series shown above in Figure 2.From
our usual considerations, the optimal Power
point is at the ”knee” of the curve which, for
the deterministic case is located at the inter-

![图像 p025-02](assets/PAPER002/p025-02.png)


Figure 17: Comparing BBR (β), TCP (α)

′
and Power (β)

section of G=BtlBW and B(G)=RTprop,
this point being denoted by β in Figure 17,


as we have used earlier to identify the lo-
cation of the optimal deterministic Power
point.At this maximal Power point, we
get the minimal Round-trip Time with the
maximum Delivery Rate.This point also
satisﬁes ”Keep the pipe just full, and no
fuller” by sending exactly as many message
units (packets in Internet terminology) as
the pipe can hold without causing conges-
tion. In \[1\], it is clearly stated that many
of the current loss-based congestion control
versions (e.g., Reno \[29\] and Cubic \[30\]) of
the Internet’s TCP protocol tend to put ex-
cessive ﬂow into the pipe and cause queues
to form at the bottleneck, thereby driv-
ing the ﬂow away from the point β up to
the point α which is an undesirable situ-
ation since it leads to buﬀer bloat and/or
packet loss. BBR, on the other hand, rec-
ognized the value of the Power optimization
approach taken in \[2\] and \[3\] which leads
the system to operate at the point β. How-
ever, in reality, the ﬂow has certain stochas-
tic properties and so the point β may be
unattainable since the performance proﬁle
may look like the dashed curve in Figure 17
(this is an example of the performance pro-
ﬁles µT(ρ) shown in Figure 11a). To ﬁnd
the optimal operating point in this case, we
can revert back to the discussion in The-
orem 5.1 and seek to ﬁnd the appropriate
tangent to the dashed curve (or the line
of minimum slope) to identify the optimal
point as, for example in Figure 17 at the
′
point βrepresenting a point such as we saw
in the Figure 11a proﬁles (in which exam-
′
ples of βwere shown as the points {β2}).
C

b
This leaves us with the need to develop
an algorithm to ﬁnd this point dynamically
in an operating network, an issue we dis-
cuss further below. The basic ideas of the
BBR algorithm are to: (i) track the win-
dowed maximum bandwidth and the min-


25

## PDF 第 26 页

印刷页码: 26

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=26)

![原页图 p026-01](assets/PAPER002/p026-01.png)



imum round-trip time on each ACK that
gets returned to the source end of the link,
to control the sending rate based on the
model; (ii) to sequentially probe for the
maximum bandwidth and minimum round-
trip times to feed the model samples; (iii)
to seek high throughput with small queues;
(iv) to approach the maximum achievable
throughput for random losses less that 15%;
and (v) to maintain small bounded queues
independent of the depth of the buﬀers.

Following the introduction of the BBR
paper \[1\] in late 2016, there has followed a
continual ﬂurry of discussions, papers and
active work in progress by the community
on the BBR Development site \[4\] which
addresses improvements to \[1\]. The issues
revolve around improving the dynamics of
the ﬂow rate algorithm so as to enhance
fairness among multiple ﬂows, prevent un-
derutilization, reduce high queueing delays
and avoid packet loss. Let us review some
of these contributions/discussions. In May,
2017, Huston \[11\] was early to blog a lu-
cid summary of the history of TCP ﬂow
19
control algorithmsincluding Reno, Cu-
bic, Vegas, and BBR and then pointed
out some issues with the the ﬁrst version
of BBR including unfairness among multi-
ple ﬂows (especially with diﬀerent TCP ver-
sions running). In July, 2017, the Google
team provided a speciﬁcation \[9\] of their
BBR congestion control algorithm v1.0 in-
cluding an overview of the design and de-
tails of the algorithm.Around the same
time, Ma, et al, published some measure-
ments that showed a fairness issue related
to competing ﬂows with diﬀerent round-trip
times \[5\].In October, 2017, Hock, et al,
\[6\], looked deeper into the issue of multi-

19
A detailed survey of the development of TCP
published in 2010 can be found in \[32\].


ple ﬂows competing for a share of the bot-
tleneck link, conﬁrming that BBR works
well with a single ﬂow but that the behavior
of multiple ﬂows at the bottleneck presents
some challenges including unfairness among
competing ﬂows along with increased delays
with large buﬀers as well as packet loss with
small buﬀers; in addition, they summarize a
number of approaches that have been made
over the years to address congestion control.
A subsequent paper \[7\] by the same group
in October, 2017 oﬀered their delay-based
congestion control algorithm, TCP LoLa,
as their approach to limit queueing delay
while maintaining high utililization at the
20
bottleneck linkas does BBR, but with
the ability to provide ﬂow rate fairness in-
dependent of round-trip times of competing
ﬂows using a technique they call ”fair ﬂow
balancing”. The group at Google described
their version v2.0 of BBR in November,
2017 oﬀering their eﬀorts in the new ver-
sion to address reducing loss rate in shallow
buﬀers, reducing queueing delay, improving
fairness, improving throughput on wiﬁ, cel-
lular, cable networks with widespread ACK
aggregation, and reducing queueing and loss
in data center networks with large numbers
of ﬂows; their slides and their presentation
can be found at \[10\] and \[8\]. Active progress
continues to be made as reported in \[4\].

#### 8. Conclusion

In this paper, we studied congestion con-
trol in networks by generalizing our work
in 1978 \[2\] and 1979 \[3\] and identiﬁed the
∗
optimal amount of data (N )to pump into
a network connection. By focusing on the
performance metric Power, we identiﬁed

20
Note how this implies using Power as a useful
metric.


26

## PDF 第 27 页

印刷页码: 27

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=27)

![原页图 p027-01](assets/PAPER002/p027-01.png)



the Power-optimal operating point β (or,
′
more realistically, β).Our approach be-
gan with developing deterministic reasoning
as a rule of thumb which was conﬁrmed in
the stochastic ﬂow case by considerations of
Power both of which are supported by the
Bandwidth-Delay Product BDP.

Theorem 5.1 describes how to ﬁnd the
optimal power point.When applied to
queueing systems (which are models of In-
ternet traﬃc ﬂow), this informs us as to how
much traﬃc to pump into the TCP connec-
tion to achieve optimality and drive us to-
ward the operating point β.The general
rule of thumb that emerges is ”Keep the pipe
just full, and no fuller”.We constructed
a new diagram, the Universal Power Pro-
ﬁle, which allows one to see the performance
of any queueing system and, from that di-
agram, to deﬁne the Optimal Power Tra-
jectory which identiﬁes the location of the
optimal operating point as the input pro-
cess changes in its level of stochastic behav-
ior (and for a large class of queueing sys-
tems, the trajectory travels along the line
∗
N = 1).

In this paper, we showed a number of
cases (e.g., the important case of a series
chain of K links of identical M/D/1 queue-
ing systems - as in Section 7.2.3) in which
∗
N , the optimum number to place in a pipe
of length K (i.e., how much traﬃc to keep in
ﬂight) is equal to the length of the pipe, i.e.,
∗∗
N = K. We also showed that N = BDP
which further conﬁrms our intuitive reason-
ing. In other cases (e.g., the important case
of a series chain of K links of heterogeneous
M/D/1 queueing systems - as in Section
7.2.4), the optimum number to place in a
pipe of length K was given by the result in
P
K
∗
Eq. 7.5, namely, N = µs/µk ≤K.

k=1
∗
Once again, it turns out that N = BDP.
∗
In this case, the reduction from K to N


allows the system to absorb some of the
stochastic ﬂuctuations to which we referred
earlier, and accounts for the convex dashed
line behavior of the response time in Figure
′
17 leading to the optimal operating point β.
∗
In all these cases, we observe that N /K ≤
1 which makes clear that the network con-
nection should hardly ever be driven into
congestion!

∗
The relation between N , BDP and the
pipe length K is remarkably simple and
links together three key variables for our
systems. We summarize this relation in the
following Theorem (proofs are in Sections 3,
6.3 and 7.2):

Theorem 8.1. For all the systems consid-
ered below

$\overline{N^*}=BDP\qquad\text{(8.1)}$ [原式 p027-02](assets/PAPER002/p027-02.png)


• For D/D/1 and for all M/G/1 systems

$\overline{N^*}=1\qquad\text{(8.2)}$ [原式 p027-03](assets/PAPER002/p027-03.png)


• For D/D/K and any series network of K
identical D/D/1 systems or of K identical
M/M/1 systems or of K identical M/D/1

$\overline{N^*}=K\qquad\text{(8.3)}$ [原式 p027-04](assets/PAPER002/p027-04.png)


systems

• For any series network of K heteroge-
neous D/D/1 systems or of K heterogeneous
M/D/1 systems

$\overline{N^*}=\sum_{k=1}^{K}\frac{\mu_s}{\mu_k}\le K\qquad\text{(8.4)}$ [原式 p027-05](assets/PAPER002/p027-05.png)


Note carefully, however, that our work
focuses on the optimal steady state operat-
ing point and does not address the design
of an algorithm that tracks the dynamics
of traﬃc that interferes with our connec-
tion. In this case we must track and adapt
the allocation of bandwidth and adjust the
amount of data inﬂight to achieve optimal


27

## PDF 第 28 页

印刷页码: 28

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=28)

![原页图 p028-01](assets/PAPER002/p028-01.png)



performance.It is this latter, more diﬃ-
cult problem, that \[1, 5, 6, 7, 8, 9, 10, 11\]
and its variations seek to solve. Based on
the results of Theorem 5.1 we here sug-
gest that one could build an algorithm that
continually measures the tangent of B(G)
(i.e, µT(ρ)) at the current operating point
∗
and then adapt the operating point (N ) so
that the tangent intersects the origin of the
\[B(G), G\] axes.

#### 9. Appendix A: Generalizations of the
Power Function

Let us consider the following simple, but
useful, generalization of the deﬁnition of
Power in Eq. 5.1 which we denote by Pr(G):

$P_r(G)=\frac{G^r}{B(G)}\qquad\text{(A-1)}$ [原式 p028-02](assets/PAPER002/p028-02.png)


The reason for introducing this generaliza-
tion of the basic Power function as given
earlier in Eq. 5.1 is to account for the case
where one perhaps values G more than one
deplores B(G) (i.e., r \> 1), or vice-versa
(i.e., r \< 1). Assuming for the moment that
B(G) is diﬀerentiable and convex, and fol-
lowing the same procedure as in Section 5.1
above, we ﬁnd the condition for maximum
Power to be:

$\frac{dB(G)}{dG}=\frac{rB(G)}{G}\qquad\text{(A-2)}$ [原式 p028-03](assets/PAPER002/p028-03.png)


∗
This says that the optimal G, say G, oc-
∗
curs when the slope of B(G) at Gis r times
the slope of a line out of the origin to the
∗∗
point \[G, B(G)\]. In Section 5.1, this was
easy to visualize since all we had to do was
to ﬁnd the tangent with minimum slope;
in this generalization it is not that simple.
However, we do note that if we plot B(G)
r
vs G, then, in these axes, the slope of a line
r
out of the origin to the point \[G, B(G)\] is


r
B(G)/Gand this is exactly 1/Pr(G). As
usual, we wish to maximize Pr(G), and so
∗
we desire to ﬁnd the optimum Gfor which
this slope is a minimum. Thus we see that
r
plotting B(G) vs Gallows us to proceed as
in Section 5.1 to ﬁnd the optimal operating
point via a simple (minimum slope) tangent
to B(G) on these new axes. On the other
hand, since Pr(G) ≥0, then raising Pr(G)
to any power does not change the location
of its maximum. This observation oﬀers an-
∗
other way to ﬁnd the optimum point, G,
1/r
namely, to plot B(G) vs G.On these
axes, the slope of a line out of the origin
1/r1/r
to the point \[G, B(G)\] is B(G)/G and
1/r
this is exactly (1/Pr(G)). In this case, if
∗
we ﬁnd the point Gfor which this slope is
a minimum, then we have found the point
of maximum Pr(G). In some cases, it might
well be more convenient to consider this plot
to ﬁnd the optimum.

We further observe that if we do not
require any condition on B(G) beyond
B(G) \> 0 as earlier in Section 5.1 (e.g., it
need be neither diﬀerentiable nor continu-
ous nor convex), then this construct of lo-
∗
cating the point Gfor which the slope of a
∗
line out of the origin to point Gis a min-
imum, will still identify the point of maxi-
mum Power.

One could suggest that another general-
G
ized Power might be sP(G) =but
s
\[B(G)\]
this will lead to no more generality than
given in Eq. A-1 since we could set s = 1/r,
raise the full expression to the rth power
(and not aﬀect where the maximum Power
is obtained since, as above, sP(G) ≥0) and
obtain the same expression as in Eq.A-
1. Similarly, were one to suggest sPq(G) =
q
G
we ﬁnd by substituting s = q/r and
s
\[B(G)\]
raising the full expression to the (r/q)th
power, that once again we have Eq.A-1


28

## PDF 第 29 页

印刷页码: 29

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=29)

![原页图 p029-01](assets/PAPER002/p029-01.png)



which shows that we have no more general-
ity. Thus, the generalized Power in Eq. A-1
21
is quite general.

Generalized Power Pr(G) given in Eq.
A-1 was ﬁrst introduced years ago in \[3\]
and it was applied to M/M/1 and M/G/1
queueing systems. For M/M/1, the follow-
ing intriguing Theorem was proven:

Theorem 9.1. For the M/M/1 queueing
system, generalized Power (as deﬁned in Eq.
A-1) is maximized when

$\overline{N^*}=r\qquad\text{(A-3)}$ [原式 p029-03](assets/PAPER002/p029-03.png)


$\rho^*=\frac{r}{r+1}\qquad\text{(A-4)}$ [原式 p029-04](assets/PAPER002/p029-04.png)


As compared to the case r = 1, when
∗∗
r \> 1 the increase in N and ρas r in-
creases is consistent with our valuing eﬃ-
ciency more than deploring delay in that
we are now willing to load the system more
heavily (higher eﬃciency) at the expense of
more delay; that is, we are willing to ”Keep
the pipe fuller” as r increases. The converse
statements apply for r \< 1. For M/G/1, we
do not enjoy the same simple results as we
do for M/M/1 in Eqs. A-3 and A-4, but in
∗∗
\[3\] explicit expressions for N and ρwere
given in his Theorems 6.2 and 6.4 respec-
tively.

Generalized Power Pr(G) for a series
chain of K M/M/1 queueing nodes was ex-
amined in \[20\] and again in \[16\].It was
shown that

$\overline{N^*}=Kr\quad\mathit{for\ identical\ nodes}\qquad\text{(A-5)}$ [原式 p029-06](assets/PAPER002/p029-06.png)


21
Certainly one could introduce a yet more gen-
eral Power function such asf(G)Ph(B(G)(G)=
f(G)
to gain more ﬂexibility, but we choose not
h(B(G))
to address that in this paper.


$\overline{N^*}\le Kr\quad\mathit{for\ heterogeneous\ nodes}\qquad\text{(A-6)}$ [原式 p029-02](assets/PAPER002/p029-02.png)


once again showing the ”Keep the pipe
fuller” intuition as r increases.

Just as was found in \[16\] for the general
network of K heterogeneous M/M/1 queue-
ing systems discussed in Section 7.3 for r =
∗
1 that N ≤K, it was also found there
that when using generalized Power (arbi-
∗
trary r \> 0) that the result is N ≤Kr.
Further, for the case of identical network
nodes, each of the K nodes behaves individ-
ually as in Eqs., A-3 and A-4, i.e., we have
∗∗r

N = r and ρ=; in this case, once
k k r+1
∗
again we have N = Kr. \[16\] also considers
a number of other network conﬁgurations
for generalized Power.

One additional generalization of Power
was introduced in \[3\] in which we included
the negative eﬀect of blocking in queueing
and network systems that endure loss of ar-
rivals when there is limited storage space in
the queue. Let us deﬁne pB as the blocking
probability that an arriving message is re-
jected by the system due to buﬀer overﬂow.
In this case we deﬁne Power, P(G), as
\[B\]

$P_{[p_B]}(G)=\frac{G(1-p_B)}{B(G)}\qquad\text{(A-7)}$ [原式 p029-05](assets/PAPER002/p029-05.png)


This metric, P\[p\](G), was applied in \[3\] to
B
a number of combined loss and delay sys-
tems. In addition, in that paper, cases of
pure loss were also considered; for these,
the metric was deﬁned as in Eq. A-7 but
without the denominator B(G). Of course,
one could add the eﬀect of loss to the gen-
eralized power given in Eq. A-1 and deﬁne
a mixed generalized power function, which
we denote as P\[p\],r(G), to be
B

$P_{[p_B],r}(G)=\frac{G^r(1-p_B)}{B(G)}\qquad\text{(A-8)}$ [原式 p029-07](assets/PAPER002/p029-07.png)



29

## PDF 第 30 页

印刷页码: 30

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=30)

![原页图 p030-01](assets/PAPER002/p030-01.png)



Appendix B: The ZAP Approxima-
tion - Beyond M/G/1

In \[33\], the ZAP approximation was in-
troduced as a family of response time func-
tions to represent the performance of var-
ious systems of ﬂow. Here we follow that
approach and consider the following three-
parameter expression for T(ρ),

$T(\rho)=A\frac{Z-\rho}{P-\rho}\qquad\text{(B-1)}$ [原式 p030-03](assets/PAPER002/p030-03.png)


where Z, A, and P are constants to be se-
lected with the following constraints: A \>
0, P \> 0 and Z \> P or Z \< 0. Z repre-
sents a ”zero” of T(ρ) whereas P represents
a ”pole”. Since we have been considering
normalized response time functions, we note
that T(0) = AZ/P and then form the fol-

$\frac{T(\rho)}{T(0)}=\frac{P}{Z}\frac{Z-\rho}{P-\rho}\qquad\text{(B-2)}$ [原式 p030-04](assets/PAPER002/p030-04.png)


lowin

Note that A has dropped out of this expres-
sion.If we interpret T(ρ)/T(0) as a nor-
malized response time, then the range of
interest is for ρ is 0 ≤ρ \< P. Looking at
the M/G/1 expression for µT(ρ) at the be-
ginning of Section 6.3, we see that M/G/1
is a special case of ZAP with P = 1 and
2
Z = 2/(1 −C).

b
Let us optimize Power for the ZAP ex-
pression given in Equation B-2 in the range
of interest. This is easily done by showing
that its second derivative with respect to ρ
in this range is non-negative and is there-
fore convex. Then we apply the result of
Theorem 5.1 to ﬁnd the optimal value of
∗∗
Gwhich in our case is ρand is given by

$\rho^*=Z-\sqrt{Z}\sqrt{Z-P}\qquad\text{(B-3)}$ [原式 p030-05](assets/PAPER002/p030-05.png)


∗
It is easy to prove that 0 ≤ρ\< P.

To ﬁnd the Power-optimized number in
∗
system, N , as earlier we use Little’s Result


(Equation 2.1), namely N = ρT(ρ)/T(0),
∗
and plug in ρfrom Equation B-3 to obtain
the interesting result that

$\overline{N^*}=P\qquad\text{(B-4)}$ [原式 p030-02](assets/PAPER002/p030-02.png)


Of course, for P = 1 we have our earlier
∗
result showing N = 1 but for more general
normalized response times.

References

\[1\] N.Cardwell,Y.Cheng,C.S.Gunn,
S.H.Yeganeh,andV.Jacobson,”BBR:
Congestion-BasedCongestionControl”in
ACM Queue, Vol. 14, pp 20-53, Sept-Oct
2016, and in Communications of the ACM, 60
(2), pp 58-66 (Feb 2017).
\[2\] L. Kleinrock, ”On Flow Control in Com-

puter Networks,” in Conference Record, In-
ternational Conference on Communications,
Toronto, Ontario, June 1978, p. 27.2.1-27.2.5.
\[3\] L. Kleinrock, ”Power and Deterministic Rules

of Thumb for Probabilistic Problems in Com-
puter Communications,” International Con-
ference on Communications, Boston, Mas-
sachusetts, June 1979, p. 43.1.1-43.1.10
\[4\] https://groups.google.com/forum/#!

forum/bbr-dev
\[5\] S. Ma, J. Jiang, W. Wang and B. Li, ”Fairness

of Congestion-Based Congestion Control: Ex-
perimental Evaluation and Analysis” in CoRR
abs/1706.09115 (2017)
\[6\] M. Hock, R. Bless, and M. Zitterbart, ”Exper-

imental Evaluation of BBR Congestion Con-
trol”, in IEEE ICNP 2017, (October 2017)
\[7\] M. Hock, F. Neumeister, M. Zitterbart, and

R. Bless, ”TCP LoLa:Congestion Control
for Low Latencies and High Throughput”, in
Local Computer Networks (LCN) IEEE 42nd
Conference on Local Computer Networks, (Oc-
tober 2017)
\[8\] https://www.youtube.com/watch?v=

IGw5NVGBsDU&t=43m58sIETF100ICCRG
(November 2017)
\[9\] N. Cardwell, Y. Cheng, S.H. Yeganeh, and V.

Jacobson, ”BBR Congestion Control” Internet
Congestion Control Research Group, Internet
Draftathttps://tools.ietf.org/html/draft-
cardwell-iccrg-bbr-congestion-control-00,
(July 2017)


30

## PDF 第 31 页

印刷页码: 31

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=31)

![原页图 p031-01](assets/PAPER002/p031-01.png)



\[10\] N. Cardwell, Y. Cheng, C.S. Gunn, S.H.

Yeganeh, I. Swett, J. Iyengar, V. Vasilev,
and V. Jacobson, ”BBR Congestion Control:
IETF 100 Update: BBR in Shallow Buﬀers”
in IETF 100 ICCRG (November 2017)
\[11\] G. Huston, ”BBR, the new kid on the TCP

block”, https://blog.apnic.net/2017/05/
09/bbr-new-kid-tcp-block/, (May 2017)
\[12\] L. Kleinrock, Queueing Systems, Wiley Inter-

science, 1975., vol. I: Theory
\[13\] L. Kleinrock, Queueing Systems, Wiley Inter-

science, 1976., vol. II: Computer Applications
\[14\] L. Kleinrock, ”Certain Analytic Results for

Time-Shared Processors”, IFIP Congress In-
formation Processing 68, pp. 838-845 (August
1968)
\[15\] A. Giessler, J. Hanle, A. Konig, and E. Pade,

“Free Buﬀer Allocation - An Investigation by
Simulation”, Computer Networks, 1 (3), pp
191-204 (July 1978).
\[16\] H.RichardGail,”OntheOptimization
of Computer Network Power”, UCLA-CSD-
830922, September 1983 (PhD Dissertation)
\[17\] Y. Yemini, ”A Balance of Power Principle for

Decentralized Resource Sharing”, Computer
Networks Journal, Vol 66, pp. 46-51 (June
2014)
\[18\] L. Kleinrock and R. Gail, ”An Analysis of

Power for Simple Computer Network Con-
ﬁgurations”, Computer Science Department,
University of California, Los Angeles, (March
1981)
\[19\] R. Gail and L. Kleinrock, ”An Invariant Prop-

erty of Computer Network Power”, Interna-
tional Conference on Communications”, pp.
63.1.1-63.1.5 (June 1981)
\[20\] K.Bharath-Kumar,”OptimumEnd-to-End
Control in Computer Networks”, International
Conference on Communications, pp. 23.3.1-
23.3.6 (June 1980)
\[21\] H.D. Friedman, ”Reduction Methods for Tan-

dem Queueing Systems” Operations Research,
Vol 13, pp. 121-131 (Jan-Feb 6 1965)
\[22\] B. Avi-Itzhak, ”A Sequence of Service Sta-

tions with Arbitrary Input and Regular Ser-
vice Times”, Management Science, Vol 11, pp.
565-571 (March 1965)
\[23\] I. Rubin, ”Communication Networks: Message

Path Delays”, IEEE Transactions on Informa-
tion Theory IT-20(6), pp. 738-745 (November
1974)


\[24\] L. Kleinrock, Communication Nets; Stochastic

Message Flow and Delay, New York: McGraw-
Hill Book Company, 1964. (Out of Print.)
Reprinted by Dover Publications, 1972 and in
2007.
\[25\] J.R. Jackson, ”Networks of Waiting Lines”,

Operations Research, Vol 5, pp. 518-521 (Au-
gust 1957)
\[26\] G. Rubino, ”On Kleinrock’s Power Metric for

Queueing Systems”, Proc. of the 5th Inter-
national Workshop for Performance Modeling
and Evaluation of Computer and Telecommu-
nication Networks, pp. (August 2011).
\[27\] P. Chung and R. Van Slyke, ”Equilibrium

Analysis for Power Based Flow Control Algo-
rithm” in Applied Mathematical Sciences, Vol.
6, pp 443-454 (2012)
\[28\] L. Fratta, M. Gerla, and L. Kleinrock, ”The

Flow Deviation Method:An Approach to
Store-and-Forward Communication Network
Design,” Networks, vol. 3, no. 2, pp. 97-133,
(1973) and updated in ”Flow Deviation: 40
years of incremental ﬂows for packets, waves,
cars and tunnels,” Computer Networks, vol.
66, pp. 18-31, (June 2014).
\[29\] V.Jacobson,andM.Karels”Congestion
Avoidance and Control” in SIGCOMM 1988,
Computer Communication Review, vol. 18,
no. 4, pp. 314-329 (August 1988)
\[30\] S. Ha, I. Rhee, and L. Xu, ”CUBIC: A

New TCP-Friendly High-Speed TCP Variant”,
ACM SIGOPS Operating System Review, vol.
5, no. 5, pp, 64-74, (July 2008)
\[31\] J. Jaﬀe, ”Flow Control Power is Nondecentral-

izable”, in IEEE Transactions on Communica-
tions, vol. 29, no. 9, pp. 1301-1306, (September
1981 ).
\[32\] A. Afanasyev, N. Tilley, P. Reiher, and L.

Kleinrock, ”Host-to-host congestion control
for TCP,” in IEEE Communication Surveys
and Tutorials, vol. 12, no. 3, pp. 304-342,
(2010)
\[33\] L. Kleinrock, ”Performance of Distributed

Multi-AccessComputer-Communication
Systems,”inInformationProcessing77,
Proceedings of IFIP Congress 77, Toronto,
Canada, August 1977, pp. 547-552.


31

## PDF 第 32 页

印刷页码: 32

[查看原页](../sources/papers/Internet%20Congestion%20Control%20Using%20the%20Power%20Metric-Keep%20the%20Pipe%20Just%20Full%2C%20But%20No%20Fuller%20July%202018.pdf#page=32)

![原页图 p032-01](assets/PAPER002/p032-01.png)



![图像 p032-02](assets/PAPER002/p032-02.png)


Leonard
Kleinrockis
Distinguished Pro-
fessor of Computer
Science at UCLA.
Heisconsidered
afatherofthe
Internet,having
developedthe
mathematical theory of packet networks,
the technology underpinning the Internet
as an MIT graduate student in 1962. His
UCLA Host computer became the ﬁrst
node of the Internet in September 1969
from which he directed the transmission
of the ﬁrst Internet message.Kleinrock
received the 2007 National Medal of Sci-
ence, the highest honor for achievement in
science bestowed by the President of the
United States. Leonard Kleinrock received
his Ph.D. from MIT in 1963.He has
served as Professor of Computer Science at
UCLA since then, serving as department
Chairman from 1991-1995.He received
a BEE degree from CCNY in 1957 and
an MS degree from MIT in 1959. He has
published over 250 papers and authored six
books in areas including packet switching
networks, packet radio networks, local area
networks, broadband networks, nomadic
computing, performance evaluation, intel-
ligent agents, peer-to-peer networks and
advanced network design.He has super-
vised the research for 48 Ph.D. students.
Dr. Kleinrock is a member of the National
Academy of Engineering,the American
Academy of Arts and Sciences, is an IEEE
fellow,an ACM fellow,an INFORMS
fellow, an IEC fellow, an inaugural member
of the Internet Hall of Fame, a Guggenheim
fellow,and a founding member of the
Computer Science and Telecommunications
Board of the National Research Council.


Among his many honors, he is the recipient
of the National Medal of Science,the
Ericsson Prize, the NAE Draper Prize,
the Marconi Prize, the Dan David Prize,
the Okawa Prize, the BBVA Foundation
Frontiers of Knowledge Award, the IEEE
Internet Millennium Award,the ORSA
Lanchester Prize, the ACM SIGCOMM
Award, the NEC Computer and Commu-
nications Award, the Sigma Xi Monie A.
Ferst Award, the CCNY Townsend Harris
Medal, the CCNY Electrical Engineering
Award, the UCLA Outstanding Faculty
Member Award, the UCLA Distinguished
Teaching Award,the INFORMS Presi-
dent’s Award, the ICC Prize Paper Award,
the IEEE Leonard G. Abraham Prize Paper
Award, the IEEE Alexander Graham Bell
Medal, the SIGMOBILE 2014 Outstanding
Contributions Award, and the IEEE Harry
M. Goode Award.


32
