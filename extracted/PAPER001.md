# Flow Control Power is Nondecentralizable

- Source ID: PAPER001
- 原始文件: [PDF](../sources/papers/Flow_Control_Power_is_Nondecentralizable.pdf)
- 作者署名: Jeffrey M. Jaffe
- PDF 页数: 6

页标题按 PDF 从 1 开始的页序编号。图像和公式标记链接到原页裁图。LaTeX 来自矢量字形匹配或原页转写，均附原式链接。仅有裁图的公式待转写。
裁图索引记录页内坐标，单位为 PDF 点。[裁图索引](assets/PAPER001/index.json)

> 解析备注。正文保留原 PDF 的内嵌 OCR 层并恢复两栏读序。行内符号、下标、希腊字母及相似字符有错识，引用定义和推导时请对照各页的原页图。已逐一核对编号公式并转写。


## PDF 第 1 页

印刷页码: 1301

PDF 页标签: 1302

[查看原页](../sources/papers/Flow_Control_Power_is_Nondecentralizable.pdf#page=1)

> 解析备注。印刷页码按页眉记录。PDF 内置页标签较印刷页码大 1。

![原页图 p001-01](assets/PAPER001/p001-01.png)


IEEE TRANSACTIONS ON COMMUNICATIONS, VOL. COM-29, NO. 9, SEPTEMBER 1981 1301

Flow Control  Power is Nondecentralizable

JEFFREY M. JAFFE, MEMBERI,  EEE


Abstract-Flow control in store-and-forward computer networks is
appropriate for decentralized execution. A formal description of a
clasos  f “decentralized flow control algorithms” is given. The
feasibility of maximizing power with such algorithms is investigated.

On the assumption that communication links behave like M / M / l
servers  it is shown that no “decentralized flow control algorithm” can

maximize network power. Power has been suggested in the Literature
as a network performance objective. It is also shown that no objective
based only on the users’ throughputs and average delay is decen-
tralizable. Finally, a restricted class of algorithms cannot even
approximate power.

#### I. INTRODUCTION

LOW CONTROLi n datac ommunicationn etworksp ro-
F tectst hen etworkf rom excessive user demands, and al-
locates resourcesb etween competing users \[ l \] . Ith as also
been  proposed as a  means for providing “optimal performance”

\[ 2 \] .I n  this paper  a class of flow control algorithms is formally
defined. This class encompasses algorithms that work on the
design principles of dynamic behavior, use of local informa-
tion,  and decentralized execution  \[2\].  Iti s then shown that  no
such “decentralized” algorithm can optimize several measures
of network performance. These measured are variants of net-
work power \[3\].

It is assumed that  data flowing from  one  node to  another is
transmittedo nf ixed, virtualc ircuits. That is, all messages
sent bya s ourcen ode to a destination node, that are from
the same logical “session” follow the same path.S ection I1
describes aq ueueingm odel used to evaluate network per-
formance as  a function of the offered  load. In Sections 111-V,
we develope a formalism needed to define decentralizability.
Varioums  easures are proved to be nondecentralizable in
Sections VI-VIII.

Therea re twoi mportantc ontributionsc ontained int his
work. The first is a technical result which states that certain
desirable functions are not optimizable in a distributed man-
ner. The second,p erhapsm ore important,c ontribution is a
formalism for discussing the question of what can be accom-

plished in  a distributed system. We use flow control as a basis
for thiss tudy-but othern etworkf unctions should also be
subjected to this type of analysis.

The  approach  taken by this paper has  the following general
structure. We first develop an informal description of design
principles to be followed  by  flow control algorithms. We next
abstractf rom thesep rinciples ino rder to obtain a simple

Paper approved by the  Editor  for Computer Communication of the
IEEE Communications Society for publication without oral presenta-
tion. Manuscript received August 19, 1980; revised January 30, 1981.

The author is with the IBM Thomas J. Watson Research Center,
P. 0. Box 218, Yorktown Heights, NY 10598.

0090-6778/81/0900-13


formal description of “decentralized  flow control algorithms.”
Central to this description is thatt wo users witht he same
local network view operate identically.

Them  ethod of proving nondecentralizability of power
then follows fromt he above formalism. Inp  articular,e  x-
ampleas  re given whiche  xplicitly demonstratet h e inade-
quacy of the local view. It is shown that a global view is in-
deed  required to optimize  the global objective of power.

#### 11. NETWORK MODEL

Ap  acket-switched computenr  etwork can be modeled
as a graph (N, L ) with vertex (or node) set N and edge (or
link)  set L . Each link 1 E L has a sewice rate of s(0 bits  per
second.A  path p in (N, L ) is as equence p = (nl, --,n  k )
with ni E N , and  for i = 1, .e., k - 1 li = (ni,  ni+1 ) E L . The
set ( I I ,- , lk- denoted I@), is the link set of p . A path
models a fixed route used by one of the virtual circuits (or
users) of a network.

To model network performance and relate message rate to
delay,  it is assumed that  each link behaves as anM/M/l  queue.
To do this, it is assumed that the average message length is
b bits/message, there is no nodal processing time, and Klein-
rock’s independence assumption \[4\] applies. Int hat case, a
user’s path mayb em odeled as an M/M/l queueings ystem.
Specifically,d efine the capacity of 1, c(Z) as c(Z) = s(Z)/b
(this is the average rate of messages processed by  .)ZLet
y(1) denotet he average rate of messages sent by all users
whose paths includel ink 1. Thent he average delay experi-
encedb y the messages that go through 1 is dl = l/(c(Z) -
y(0) \[ 2 \] .T he average delay Di of packets sent by user i is
the sum of the average delayse xperienced at the individual
links of path i. In  this  model,m essage rate  and  throughputa re
identical \[ 2 \] .

#### 111. PERFORMANCE CRITERIA

Given a network of m users and a message rate yi for user

i, the  rate assignment y = (yl , ‘-, 7,) determines the average

delay Di for user i. For any pair of rate assignments, a per-
formance criterion simply specifies which rate assignment is
better. We assume for simplicity thatt hroughputa nd delay
are the only properties of interest.

Formally, we associate the rate assignment y with a 2m-
tuple (yl , e..,  ,y,D l , \* . e , 0,). Our informal  notion of a  per-
formance criterion translates into a total ordering G on 2m-
tuples. If x, x\* E R Z m (where x = (x1, .-, xZm)a nd x\* =
(x1 \*, . e . , x2, \*)) thenx G x\* means that  the  criterion G speci-

fies that  it is at least as good to have rates of x \] , ..e, x, with
resulting delays x,+ -, X\*, as it is to have rates x1\* , e.,
x,\* withdelays\~,+\~\*;-,x\~,\*.

01\$00.75 0 1981 IEEE


Authorized licensed use limited to: North China Electric Power University. Downloaded on December 03,2026 at 06:31:11 UTC from IEEE Xplore.  Restrictions apply.

## PDF 第 2 页

印刷页码: 1302

PDF 页标签: 1303

[查看原页](../sources/papers/Flow_Control_Power_is_Nondecentralizable.pdf#page=2)

![原页图 p002-01](assets/PAPER001/p002-01.png)


1302 IEEE TRANSACTIONS ON COMMUNICATIONS, VOL. CNOOM.  -29, 9, SEPTEMBER 1981


#### IV. FLOW CONTROL ALGORITHMS

The goal of  flow control algorithms is to adjust  each user’s
message rate in  accordance with  current  conditions  on  its  path
In order to meet this goal the design principles of decentral-
ized execution, use of current local information,  and dynamic
behavior must be adhered to. These principles are needed if
the flow control algorithm is to effectivelyr eact to current
network  conditions.

The meaning of decentralized execution is that each user
calculates its own message rate. Local information consists
ofs ome set of network properties conveniently available to
a user. Only local information is allowed since the algorithm
mustr eact quickly to network changes. Dynamic execution
requires that  each user constantly react to changes in the value
of the local information. Combining  these requirements yields
the following structure  for each user’s flow control algorithm:

1) determine  the  current  conditions  on  thues er’s path;
2) updatet he message rate (as a function oft hese con-
ditions);
3) go to 1.
Thus in step 2, the user applies an update function U, to
the  information  set I obtained in step  1, to obtain a new mes-
sage rate U(Z).

Theq  uestiono  wf  hait n formations  et is conveniently
available to ‘a user is debatable and probably implementation
dependent. We use one fairly  comprehensive definition of  local
informatioan n d prove nondecentralizability results with
respect to it.  The  information  setc onsists of:

1) the  capacity of each  link  on  theu ser’s path;
2)  the  number  ouf sers  sharing each link on  the  path;
3) the  current message rate  of each interfering user.
We assume onea dditional characteristic of flow control
algorithms. The problem with the above outline is that users
may cleverly encode global topology  into  their message rates,
permitting interfering users to  learn  more  than local informa-
tion. Use of such coding tricks is restricted by requiring that
the updating function U, usedi n the rate update step be a
continuous function of itsi nputs.T hus if twoi nformation
sets differ by small amounts,  the resulting message rates must
be reasonably close. Intuitively, such  a requirement is not  too
restrictive-the  responses to similar network  conditions should
be similar.

#### V. ACHIEVING A PERFORMANCE CRITERION WITH

A FLOW CONTROL ALGORITHM

Int hiss ection, we define thec oncept of achieving per-
formancec riteriaw ithf lowc ontrol algorithmsw hichl eads
tot  hed  efinitiono  f nondecentralizability. We then prove
the main theorem used to demonstrate nondecentralizability
of certain  performance criteria,

.First we define the final message rate of a user executing
af low control algorithm. Fix a networkw ith m paths. A
history h = hohl is an infinite sequence of integers between
1 and m ;e achi ntegera ppearingi nfinitely often. A history
specifies theo rderi n which the users executet heiru pdate
algorithms. Inp articular,s tartingw itha n initial rate assign-
ment, user ho updates its rate based on network conditions.

Then user h , changes its  rate, using its new value of “current


information” (i.e. considering that user ho has changed its
rate). Given an algorithm, ani nitialr ate assignment, and a
history, the sequenceo f rate changes for eachu ser may be

.

determined. If the sequence of rates for user i is yl, y2,
then  the final message  rate for user j is 1imj-,-yi if the  limit
exists, and undefined otherwise.

The main definitions may  now be given.
Definition I : A  flow control algorithm achieves a perform-
ance criterion G if for any network and any sets of paths in
then etworkt here is some history h such thatw hen users
update their message rates  in  the  orders pecified  by h, the  final
rates of all users (paths) yield optimum  performance (accord-
ing to C).

Definition 2: A performance  criterion is nondecentralizable
if  nof low control algorithm achieves it.

Thus a nondecentralizablec  riterionc  annotb  e achieved
even witht otalc ontrol over when eachu  ser performsi ts
updates.T he main technique to prove nondecentralizability
is to show thatf orc ertain users. local information is not
enough. Showing this  facti s facilitated by the following  defini-
tion  and  theorem.

Definition 3: Two users have identicalv iewpoints if the
value of their respective local information  setsa re the same.

The importance of the above definition is that whenever
two users have identical viewpoints, they choose the same
message rate if they use the same flow control algorithm.

Theorem 1: Assume thati nt won etworks (each with a
seto f users) theo ptimumr ate assignmenta ccording to G
causes two distinguished users (one in  each  network)  to have
identical viewpoints. Assume further,t  hata  no  ptimum G
these two users have different rates. Then G is nondecen-
tralizable.

Proof: It will be shown that if any history for a given
algorithmc auses thec orrect final message rates in one net-
work,t  hen no historyf  ort  he same algorithmc  auses the
correct final message rates  in the  other.

Consider the sequence of information sets seen by one of
the  two distinghished  users; I , ,I ,, ... in  a history h. If the  rate
update function is U :I  + R , then the resulting sequence of
message ratesf ort he user is U(Il), U(Z2), -.. Now if the
algorithmw ithh istory h obtainst hec orrect final message
rates for all users, then the sequence I t , I,, ... converges to
I\* = limj+Jj since it is ani nfinite subsequenceo fa  con-
vergent sequence \[SI. (The convergents equence is the total
set of information sets, whether or not seenb y the users.)
Since U is continuous, lim,+=U(Zj) = U(I\*) \[SI , i.e., U(I\*)
is the final rate  for  theu ser of  interest.

Assume that a history h‘ causes the correct final message
rates in the second network of interest. Due to the identical
viewpoint hypothesis, the limit of the information sets seen
by  the second distinguished user is I\*. Thus  the final message
rate of the user is U(I\*) which is the’incorrect final message
rate for this user. Thus no history for the algorithm achieves
the  correct final message rates in the second network.

#### VI. NETWORK POWER

In \[3\],“ power” is suggested as a performancec riterion.
Power is defined ast her atio of throughputt o delay-one
rate assignment is better than another if it results in greater


Authorized licensed use limited to: North China Electric Power University. Downloaded on December 03,2026 at 06:31:11 UTC from IEEE Xplore.  Restrictions apply.

## PDF 第 3 页

印刷页码: 1303

PDF 页标签: 1304

[查看原页](../sources/papers/Flow_Control_Power_is_Nondecentralizable.pdf#page=3)

![原页图 p003-01](assets/PAPER001/p003-01.png)


JAFPFOEW: EFRL OW  CONTROL IS NONDECENTRALIZABLE 1303


power. In the remainder of the  paper we show that a number
of variants on  the  powerc riterion  are  nondecentraljzable.

To formally define power fix a networkw ith m users,
rates y l,  .-, y m and resulting delays Dl, - e , Dm.T he total
throughput i s T = Zi= yi, the average delay is D = (I/

T)Zi= y P i ,a nd the power is P = T/B.

CoroZlaty I: Power is nondecentralizable.

Proofi Two users with identicavl  iewpoints -and dif-
ferent desired rates will be constructed. Thus by Theorem 1,
power is nondecentralizable. The first network is particularly
simple-a network of a single link 1 and a single user on the
link. The  optimum  rate is c(l)/2 \[6\].

Considera  networkw itht wo users each using one link
(11 and I , , respectively), and each sharing its own link with
no one. Theyb oth trivially share the viewpoints of users
in one user, one link networks with link capacities c(ll)a nd
c(Z2), respectively. To prove nondecentralizability, it suffices
to show that when thet w o users arie n  onen  etwork,

rates of c(11)/2 and c(12)/2 will noti n general maximize
power. In particular, the throughput is T = +(c(ll) + c(12)),
average delay is

$\begin{aligned}\bar D&=\frac{1}{(\frac12)(c(l_1)+c(l_2))}\sum\left(\frac{c(l_i)}{2}\cdot\frac{1}{c(l_i)-(c(l_i)/2)}\right)\\&=\frac{4}{(c(l_1)+c(l_2))}\end{aligned}\qquad\text{(1)}$ [原式 p003-06](assets/PAPER001/p003-06.png)


and power is P = T/E = (c(ll) + \~ ( l \~ ) ) I\~f  \~/  (8 1  ., ) 9  c(12),
thent het hroughput assignment (c(Z1)/2, 0) provides T =
c(11)/2,B=  l/c(ll), and P = \~ ( / , ) \~ /\> 4 (  \~ ( 1 , )+  c(12))’/8.

The  fact  that power “encourages” a user to change through-

put based on noninterfering traffic points  out  the inadequacy
in the basic definition.V ariants of power will soon be dis-
cussed, but first a stronger result about criteria that depend
only on T and is proved.
A perfomance criterion G depends on& on T and 5, if

- \_

whenever T, 2 T, and 3, \< Byt hen x G y(T,, T,, DX,D,
are the throughputs and average delays of vectors x and y )
and if x G y ,t hen y f\$ x, unless T, = Ty and E,= By.

CoroZkv 2: No performance criterion based on T and 5 is

decentralizable.

Proof: As in thep roofo f Corollary 1, consider two
users having one link each with capacities c1 and c2. Assume
that in a single user network, when a user is confronted  with

a single link path of capacity C1 (c2) and no interfering traffic,
it chooses message rate xb). Then when two noninterfering
users in one network have capacities c1 and c2, the sum of

throughputs is T = x + y ,a nd

$\bar D=\frac{1}{c_1-x}\frac{x}{x+y}+\frac{1}{c_2-y}\frac{y}{x+y}$ [原式 p003-10](assets/PAPER001/p003-10.png)


Ouro bject is to show that there must bes  ome values for c1
and c2, for which the assignment x, y is nonoptimal.
Consider the assignment that user 1 (withl inkc apacity
cl) chooses rate x - E , and user 2 chooses rate y + E . By
abuse of notation, let TEa nd 5, be the resulting throughputs f


and delays. In  that case TE=  x + y ,a nd

$\bar D_\epsilon=\frac{1}{c_1-(x-\epsilon)}\frac{x-\epsilon}{x+y}+\frac{1}{c_2-(y+\epsilon)}\frac{y+\epsilon}{x+y}\qquad\text{(2)}$ [原式 p003-02](assets/PAPER001/p003-02.png)


Since T = Te, to get the desired contradiction it suffices to
show that 0,\<  0.T hat would prove that the throughputs
x and y are  chosen inappropriately  for  the  two user network.

Let

$f(z)=\frac{z}{c_1-z}\qquad\text{(3)}$ [原式 p003-03](assets/PAPER001/p003-03.png)


and

$g(w)=\frac{w}{c_2-w}.\qquad\text{(4)}$ [原式 p003-04](assets/PAPER001/p003-04.png)


Note  thatB E\<  5 iff

$\begin{aligned}&\left(\frac{1}{c_1-(x-\epsilon)}\frac{x-\epsilon}{x+y}+\frac{1}{c_2-(y+\epsilon)}\frac{y+\epsilon}{x+y}\right)\\&<\left(\frac{1}{c_1-x}\frac{x}{x+y}+\frac{1}{c_2-y}\frac{y}{x+y}\right)\end{aligned}\qquad\text{(5)}$ [原式 p003-05](assets/PAPER001/p003-05.png)


iff

$\frac{y+\epsilon}{c_2-(y+\epsilon)}-\frac{y}{c_2-y}<\frac{x}{c_1-x}-\frac{x-\epsilon}{c_1-(x-\epsilon)}\qquad\text{(6)}$ [原式 p003-07](assets/PAPER001/p003-07.png)


iff

$g(y+\epsilon)-g(y)<f(x)-f(x-\epsilon).\qquad\text{(7)}$ [原式 p003-08](assets/PAPER001/p003-08.png)


As E --f 0, (7) holds iff f’(z)I z=, \> g‘(w)IW= ,. Thus we

have the desired contradiction if u‘(z)I,= ,) \> @’(w)I  w = y ) .

Conversely, byc hoosing throughputs x + E and y - E , we
obtaint he desired contradiction as long as cf‘(z) IzZx) \<
(g’(w)I w=,). Thus given anyf low control policy based on
and D , and any algorithm that purports to implement the

policy, we have shown that  the algorithm  does not implement
the policy, unless the throughput as a function of capacity
is chosen, so that  for every c and resulting x

$\left.\frac{d\left(\frac{z}{c-z}\right)}{dz}\right|_{z=x}\qquad\text{(8)}$ [原式 p003-09](assets/PAPER001/p003-09.png)


is some constant (i.e.,

$\left.\frac{d\left(\frac{z}{c_1-z}\right)}{dz}\right|_{z=x}=\left.\frac{d\left(\frac{w}{c_2-w}\right)}{dw}\right|_{w=y}\qquad\text{(9)}$ [原式 p003-11](assets/PAPER001/p003-11.png)


or every cl, c2).


Authorized licensed use limited to: North China Electric Power University. Downloaded on December 03,2026 at 06:31:11 UTC from IEEE Xplore.  Restrictions apply.

## PDF 第 4 页

印刷页码: 1304

PDF 页标签: 1305

[查看原页](../sources/papers/Flow_Control_Power_is_Nondecentralizable.pdf#page=4)

> 解析备注。式 (12) 的左侧分母按原图保留为 (1/1/c(l))。

![原页图 p004-01](assets/PAPER001/p004-01.png)


I
1304 IEEE TRANSACTIONS ON CO"UNICATIONS, VOL. CNOOM.  -29, 9, SEPTEMBER 1981


The proof is completed by showing that d(z/(c-  z))/dz
cannot be a constant. Note that

$\left.d\left(\frac{\frac{z}{c-z}}{dz}\right)\right|_{z=x}=\frac{c}{(c-x)^2}.\qquad\text{(10)}$ [原式 p004-04](assets/PAPER001/p004-04.png)


As

$c\to0,\ \frac{c}{(c-x)^2}\to\infty\qquad\text{(11)}$ [原式 p004-05](assets/PAPER001/p004-05.png)


irrespective of the choice of x(0 \< x \< c). Thus any finite
value for d(z/(c - z))/dz) cannot be achieved by sufficiently
small values of c.

Threea  lternative definitions ofm  ultiple-userp  ower are
now explored. A nondecentralizability proof is presented for
only  one  oft hese as we proceed to explain.

Considera  seto fp aths,a ndf or a path p , let cmin =
minlEl(p)c(l).L  et dl(y) bet  he delay on I att  hroughputs
7, and Di(7) bet het otal average delay sufferedb y thei th
user at y. Then we have the following.

The link normalized delay of p is

$\sum_{l\in l(p)}\frac{d_l(\gamma)}{(1/1/c(l))}=\sum_{l\in l(p)}c(l)d_l(\gamma).\qquad\text{(12)}$ [原式 p004-06](assets/PAPER001/p004-06.png)


The delay ofa l ink is normalized byi ts minimal delay
(transmission delay). Then  extt w o measures weigh each
of p's link's delay by the same amount, by the transmission
delayo f the smallest capacity link, and by the transmission
delay of the  entire  path.  Thusw e have the following.

The link-route normalized delay of user i is

$\frac{1}{(1/c_{\min})}D_i(\gamma)=c_{\min}D_i(\gamma)\qquad\text{(13)}$ [原式 p004-07](assets/PAPER001/p004-07.png)


The route normalized delay of user i is

$\frac{1}{\displaystyle\sum_{l\in l(p)}\frac1{c(l)}}D_i(\gamma).\qquad\text{(14)}$ [原式 p004-08](assets/PAPER001/p004-08.png)


Using these threed ifferentd efinitionso fd elay,o neh as
three different definitions of power (T/D). These interpreta-
tions of  power are meant  to  bet ypical but  not exhaustive.

These threed efinitions are introduced to account for an
anomalousp roperty of the original definition. In ordert o
maximize the original notion of power, a' usero fa  single
link had.t o choose differento ptimalr ates, based on non-
interfering  traffic. While the new definitions solve this  problem
somewhat,t hey have anomalies of theiro wn. For example,
consider the simple network of Fig. 1 .

The labels of thel inks specify theirc apacity.L et p l =
(A, B, C) and p 2 = (B, C). In this simple example, both of
the first two' newm easureso fp ower have at erribly unfair
optimum. User 1 must have zerot  hroughputa  to  ptimum


![图像 p004-02](assets/PAPER001/p004-02.png)


@

I 3 1

Fig. 1.

![图像 p004-03](assets/PAPER001/p004-03.png)


PD

Fig. 2.

power.  The third new measure  of power seems to handle such
situationss  omewhamt  oree  quitablyT.  hus we restrict at-
tention  to  the  thirdn ew measure.

In order to find two users with identicalv iewpoints, the
optimumr a tefs o cr  ertainn  etworkms  usbt  ec  omputed.
This was done byc alculation as analyticd eterminationo f
optimum power based on route normalizedd  elay is quite
difficult.

Corollaly 3: Power, when defined on the basis of route
normalized  delay is not decentralizable.

Proof: (Sketch.) Consider again the example of Fig. 1,
with p 1 = (A, B, C) and p 2 = (B, C). The  optimum  rates  for
the  two users  are (x, y ) where x \* 0.32 and y FZ 0.22. Using
Theorem 1 we have that if in a different network a user had
an identical viewpoint to user 1 , but at optimum power had
throughput different from x , then "route-normalized power"
is not decentralizable.

Consider Fig. 2 with p 1 = (A, B, C) and p2 = (D,B , C).
Assume thatf or some value of L optimalt hroughputf or
user 2 is equal to y . Then user 1 in Fig. 2 would have an
identical viewpoint to  that of user 1 in Fig. 1 and  would have
to choose  throughput x . For  some value of L = 0.62,  the  opti-
mumf or user 2 is y , but the optimum for user1  is about
0.36 it x .
VII. PRODUCT OF POWERS

Ad eficiencyi n many of the perforvance measures con-
sidered is that to optimize am easure itm ayb e necessary
for someu ser to have zerot hroughput. Am easure is now
discussed \[2\]  that avoids  this difficulty.

Let Pi(y) = yi/Di(y) be the individual power of user i,
where yi is thet hroughputo f user i (recall throughput =
message rate),a nd Di(y) the delayo f user i att hroughput
assignment 7. The product of powers at y is n,,,,,,,Pi(y).
Thep erformancec riterion based on product of powers is
that y is bettert han y\* if itp roduces a larger product of
powers. User i cannot have zerot  hroughputa  to  ptimum
product of power, since then Pi and thus nipi would be zero. .
Product ofp  owersh,  owever, does have the followingd  e-
ficiency.

Corollary 4: Product of  powers is not decentralizable.

Proof: Consider the single Link networko  f Fig. 3 ,

with P 1 = P 2 = (A, R). Pl(Y) = 710 - 71 - 721, P2(y) =

y2(1 - y1 - y2), and IlP = y1y2(1 - y1 - y2)2. To maxi-
mize IlP, compute a(IlP)/ay, = 0 and get y1 = (1 - y2)/3
and a(IlP)/ay2 = 0 or y2 = (1 - y1)/3. Solving thet wo
equations yields y = (1/4, '1/ 4), and W(y) = 1/64.

Consider the scheme of networks of'Fig. 4, parameterized
by  the variable n. Let p = (B, C) and p 2 = (A 1, A , , A 3 , -.,

A",'B,C ).


Authorized licensed use limited to: North China Electric Power University. Downloaded on December 03,2026 at 06:31:11 UTC from IEEE Xplore.  Restrictions apply.

## PDF 第 5 页

印刷页码: 1305

PDF 页标签: 1306

[查看原页](../sources/papers/Flow_Control_Power_is_Nondecentralizable.pdf#page=5)

![原页图 p005-01](assets/PAPER001/p005-01.png)


JAFFE: FLOW 1305
CONTROL POWER IS NONDECENTRALIZABLE


![图像 p005-02](assets/PAPER001/p005-02.png)


&-@

Fig. 3.

![图像 p005-03](assets/PAPER001/p005-03.png)


.. .

Fig. 4.

First we determine  the  optimaly  as n -+ 00. Note  that

$\begin{aligned}P_1(\gamma)&=\gamma_1(1-\gamma_1-\gamma_2)\\P_2(\gamma)&=\frac{\gamma_2}{1/(1-\gamma_1-\gamma_2)+n/(1-\gamma_2)}\\\Pi P&=\frac{\gamma_1\gamma_2(1-\gamma_1-\gamma_2)}{1/(1-\gamma_1-\gamma_2)+n/(1-\gamma_2)}.\end{aligned}\qquad\text{(15)}$ [原式 p005-04](assets/PAPER001/p005-04.png)


Denote W by P, y1 by y , and y 2 by x. To maximize

$P=\frac{xy(1-x-y)}{1/(1-x-y)+n/(1-x)}\qquad\text{(16)}$ [原式 p005-05](assets/PAPER001/p005-05.png)


first compute

$\frac{\partial P}{\partial x}=\frac{\left(\frac{1}{1-x-y}+\frac{n}{1-x}\right)(-xy+(1-x-y)(y))-(xy)(1-x-y)\left(\frac{1}{(1-x-y)^2}+\frac{n}{(1-x)^2}\right)}{\left(\frac{1}{1-x-y}+\frac{n}{1-x}\right)^2}.\qquad\text{(17)}$ [原式 p005-06](assets/PAPER001/p005-06.png)


Setting aP/ax = 0 and simplifying yields

$\begin{aligned}&\left(\frac{(1-x)^2}{n}+(1-x)(1-x-y)\right)(y-2xy-y^2)\\&\qquad-xy\left(\frac{(1-x)^2}{n}+(1-x-y)^2\right)\\&=0.\end{aligned}\qquad\text{(18)}$ [原式 p005-07](assets/PAPER001/p005-07.png)


Since 0 \< x, y \< 1 for every n, the (1 - x)’/n canb e
ignored for large n. Dividing through by y yields

$3x^2+x(2y-x)+(1-y)=0\qquad\text{(19)}$ [原式 p005-08](assets/PAPER001/p005-08.png)


Similarly,  by solving aP/ay = 0, one  obtains

$(1-x-y)(1-x-2y)=0.\qquad\text{(20)}$ [原式 p005-09](assets/PAPER001/p005-09.png)


At y = 1 - x, the solution- is not feasible (infinite delay),
and  at y = ( 1 - x)/2, solving into (19) yields

$2x^2-\frac52x+\frac12=0\qquad\text{(21)}$ [原式 p005-10](assets/PAPER001/p005-10.png)


Thusx = 1/4 andy = 318.
If a  decentralized  algorithm implements  product  ofp owers,
the scheme of Fig. 4 tells us that if a user shares one unit


capacity link with one other user, then as the second user’s
rate approaches 1/4, the first user’s rate must approach 3/8.
This contradicts  the  fact  thati n the  network  ofF ig. 3, the user
had  to, choose 1/4  with  an identical  viewpoint (using continu-
ity)!

J;
VIII. APPROXIMATING POWER

The nondecentralizability of variants of power prompts
the question of whether one could approximate power with
decentralized algorithms. We show that no algorithm can ap-
proximate power if it uses a very restrictive information set.
The available information is: the user can determineh  ow
much delay will result from a given choice fort hroughput.
That is, the user is “given a function D” and  may use that  for
any  choice of throughput y, to calculate the delay D(y).

An additional assumption is also needed. Assume that the
two users have similar one-link paths, p1 and p 2 , except
thatt he capacity of 1 , (thel ink of pl) is some number c
times that of lz. For example, assume 4 1 , ) = 1 and \~ ( 1 , =)
c. Then by using different sets of units to measure capacity
(e.g., message/min, messages/h, etc.), one may arrive at capac-
ities \~ ( 1 , )=  l/c, c(Z,) = 1. It is desired that the throughput
chosen with capacity 1 shouldb e fixed, irrespective of the

units used. But this may only be accomplished if a user with
capacity c chooses throughput c times that of a unit capacity
user.

To incorporate  the above notion of ignoring units  into  the
flow control algorithms, the following. formald efinition is
introduced. An algorithm that uses only  a  “delay function D”

as input to its update function is unitless if whenever it is
given two delay functions, D and D\*, such that D(x) = (I/
c)D\*(x/c), for every x then  the  throughput chosen  with D is c
times that chosen with D\*. Informally, D(x) = (l/c)D\*(x/c)
in terms of a single link means that the link represented by
D has capacity c times larger than  that  ofD \*.

When considerinsg u ch severely restrictive algorithms,
none of the versions of power considered in Section VI can
be approximated.

Theorem 2: Any unitlessf low controlt hat uses onlya
“delay function” as input  to  its  update mechanism has worst
case power( for all versions of power) at least O(n) times
worse than  optimal with n users.

Proof: Consider a user whose path has no interference
and consists of a single unit capacityl  inkL.  et x be the
throughput assigned by the algorithm.D  ue to the unitless
property, if a user executes  the  algorithm,  and  hasd elay func-
tion  l/(c - y), it  must choose 7 = xc.

Let us assume that m users have identical paths consisting
of the same unit capacityl  ink.L  et yi be thet hroughput
that user i converges to in a given history. For every i, yi =


Authorized licensed use limited to: North China Electric Power University. Downloaded on December 03,2026 at 06:31:11 UTC from IEEE Xplore.  Restrictions apply.

## PDF 第 6 页

印刷页码: 1306

PDF 页标签: 1307

[查看原页](../sources/papers/Flow_Control_Power_is_Nondecentralizable.pdf#page=6)

![原页图 p006-01](assets/PAPER001/p006-01.png)


1306 TRAIE NESEA CTIONS ON COMMUNICATIONS. VOL. COM-29S,E NPOT .1E 99M8, 1B  ER


X ( 1 - . since Z i z I \~ iis  the“  effectivec  apacity” as seen
by user i. Let T = Xi= 1 ‘“Yi

$\begin{aligned}T&=\sum_{i=1}^m\left(x-x\sum_{j\ne i}\gamma_j\right)\\&=mx-x\sum_{i=1}^m\sum_{j\ne i}\gamma_j\\&=mx-x(m-1)T.\end{aligned}\qquad\text{(22)}$ [原式 p006-02](assets/PAPER001/p006-02.png)


Thef irste qualityf ollowsf rom yi = x - xZjjtiyj, the
second is just  a rewrite  of the  first,  and  the  third uses the  fact
that in the  double  summation,  eachy i appears m - 1 times.

From (22),i t follows that

$T=\frac{mx}{1+x(m-1)}.\qquad\text{(23)}$ [原式 p006-03](assets/PAPER001/p006-03.png)


Using M/M/1 modelst he delay (per user) is 1 / ( 1 - T),
and \*e power  (defined  byT /B)i s

$\frac{(mx)(1-x)}{(1+(m-1)x)^2}\qquad\text{(24)}$ [原式 p006-04](assets/PAPER001/p006-04.png)


For any x (0 \< x \< l ) , as m -+ 00, P shrinks  on  the order
of llm.

On theo therh and,t het hroughputa ssignment yi = I /
2m for i = 1, .-, m yields T = 112 and Td = 2. The resulting
power is O(m) better  than  the  unitless  algorithm.

1X. CONCLUSIONS

There are three possible approaches to takew hent rying
too ptimizep ower. If optimizingt hec riterion is truly im-
portant,t henp erhapss omec entralizations houldb ei ntro-
duced. ’ We believe that  such an approach is inappropriate  for
real  systems.


One might try to investigatep racticala lgorithms and de-
terminew hicha re better vis-a-vis power. This approach is
taken in \[ 2 \] .F inally one might reevaluate the determination
thatp  ower is them ost desirablec  riterion.D  ecentralizable
policies  are  discussed in \[7\]. In  any  case, it is  hoped  that  the
techniques presented herein should encourage researchers to
investigate the  potential  nondecentralizability  of  their  favorite
objectives beforee xpendingm uche ffort searching ford e-
centralized algorithms.

REFERENCES

\[ I \] M.G  erlaa  nd L. Kleinrock,“  Flowc  ontrola  lgorithms:A  c  om-
paratives  urvey,” IEEE Trans. Commun., volC.  OM-28A,  pr.
1980.
\[2\]K  B.  harath-Kumara  nd J . MJ.  affe“,  A new approacht o p  er-
formanceo  rientedf  lowc  ontrol,” IEEE Trans.C  ommun.. vol.
COM-29S , peciaIl s suoe Cn   ongestioCn  ontrol in Computer
Networks,A pr.1 981.
\[3\] A. Giessler, J . HanleA,  K.  oniga,  ndF P .  ade“,  Freeb  uffer

allocation-An investigation by simulation,” Computer Nerworks,
vol. 2, 1978.
\[4\] L. Kleinrock, Queueing Systems, Vol. 2. New YorkW : iley,

1976.
\[5\] WR . udin, Principles of Murhemarical Analysis. New York:
McGraw-Hill,1 953.
\[6\] L. Kleinrock, “On flow control in computer networks,” presented

at Int. Conf. Communications, June 1978.
\[71 J . M.J affe,“ Bottleneckf lowc ontrol,” IEEE Trans.C ommun.,
Vol. COM-29. July 1981.
\*

![图像 p006-05](assets/PAPER001/p006-05.png)


Jeffrey M. Jaffe (”80) received the B.S.  degree
in mathematics  and  the  M.S.  and  Ph.D.  degrees in
computer science from the Massachusetts Insti-
tute of Technology, Cambridge, in 1976, 1977,
an1d 9 79r e, spectively. He wNaa s  a tional
SciencFe  oundationF  elloww  hilgae    raduate
student.

He is curretitly employed by IBM Thomas J.
WatsonR  esearchC  enterY,  orktownH  eights,
NY,w here he is engaqed in research  on  network
algorithms  and  combinatorial  optimization.
Dr. Jaffe  is  a memk :I of  ACM  and  Phi  Beta  Kappa.


Authorized licensed use limited to: North China Electric Power University. Downloaded on December 03,2026 at 06:31:11 UTC from IEEE Xplore.  Restrictions apply.
