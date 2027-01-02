(sec-multidimensional-brownian-motion)=
# Brownian motion in several dimensions

A Brownian motion in $\mathbb{R}^d$ is a process whose $d$ coordinates are independent real Brownian motions. Its increments over
intervals of time of the length $t$ have the normal distribution with the density $(2\pi t)^{-d/2}e^{-|x|^2/2t}$, which is the same in
all directions, and so the process does not prefer any direction. These densities form the heat semigroup, and so Brownian motion is
connected with the heat equation: functions of the time and of the position that solve this equation backwards in time give martingales
along the paths.

This page contains, as its main results, the Markov property with respect to a filtration
({prf:ref}`thm-markov-property-of-brownian-motion-in-several-dimensions`) and the strong Markov property
({prf:ref}`thm-strong-markov-property-of-brownian-motion-in-several-dimensions`); the right continuity of the completed filtration of a
Brownian motion ({prf:ref}`thm-augmented-brownian-filtration`); and the martingales that belong to a function of the time and of the
Brownian motion ({prf:ref}`thm-brownian-motion-and-the-heat-operator`).

It also contains the definition of a Brownian motion with respect to a filtration ({prf:ref}`def-brownian-motion-in-several-dimensions`);
the description by the coordinates and by the covariance ({prf:ref}`prop-coordinates-of-a-brownian-motion`) with a first example
({prf:ref}`ex-distance-from-the-origin`); the invariance under rotations, changes of the scale, and inversion of the time
({prf:ref}`prop-invariance-of-brownian-motion`); Brownian motions with correlated coordinates ({prf:ref}`def-correlated-brownian-motion`
and {prf:ref}`prop-correlated-brownian-motion`); three kinds of martingales and the covariation
({prf:ref}`prop-martingales-of-brownian-motion-in-several-dimensions`); and the time and the place at which a Brownian motion leaves a
ball ({prf:ref}`prop-exit-of-brownian-motion-from-a-ball` and {prf:ref}`ex-second-moment-of-the-exit-time-from-a-ball`).

**Conventions.** The index set of all processes and filtrations is $[0,\infty)$. We fix a probability space $(\Omega,\mathcal{F},P)$ and
a number $d\geq1$. The elements of $\mathbb{R}^d$ are columns, $x\cdot y$ is the standard inner product, $|x|$ is the Euclidean norm, and
$I_d$ is the identity matrix. For a positive semidefinite real matrix $S$ we write $N(m,S)$ for the normal distribution with the mean $m$
and the covariance matrix $S$ ({prf:ref}`thm-multivariate-normal-distributions`). The coordinates of a process $X$ with values in
$\mathbb{R}^d$ are $X^1,\dots,X^d$. For a filtration $(\mathcal{F}_t)$ let $\mathcal{F}_{t+}=\bigcap_{u>t}\mathcal{F}_u$. The natural
filtration of a process is the smallest filtration to which it is adapted.

(sec-mbm-definition)=
## Definition and coordinates

:::{prf:definition} Brownian motion in several dimensions
:label: def-brownian-motion-in-several-dimensions

Let $(\mathcal{F}_t)_{t\geq0}$ be a filtration. A *Brownian motion in $\mathbb{R}^d$ with respect to $(\mathcal{F}_t)$* is a process
$B=(B_t)_{t\geq0}$ with values in $\mathbb{R}^d$ that is adapted to $(\mathcal{F}_t)$ and has the following properties.

1. $B_0=0$ almost surely.
1. For $0\leq s\leq t$ the increment $B_t-B_s$ is independent of $\mathcal{F}_s$ and has the distribution $N(0,(t-s)I_d)$.
1. Almost all paths of $B$ are continuous.

If no filtration is mentioned, then the natural filtration of $B$ is meant. If $\xi$ is a random variable with values in $\mathbb{R}^d$
that is measurable with respect to $\mathcal{F}_0$, then the process $(\xi+B_t)_{t\geq0}$ is called a *Brownian motion with the initial
value* $\xi$; for $\xi=x\in\mathbb{R}^d$ it is a Brownian motion *started at* $x$.
:::

For $d=1$ and the natural filtration this is the Brownian motion of {prf:ref}`def-brownian-motion`, because the increments of a real
process $B$ with $B_0=0$ almost surely are independent if and only if $B_t-B_s$ is independent of all $B_u$ with $u\leq s$, for all
$s\leq t$. A Brownian motion with respect to $(\mathcal{F}_t)$ is also a Brownian motion with respect to every filtration
$(\mathcal{G}_t)$ with $\mathcal{G}_t\subseteq\mathcal{F}_t$ for all $t$ to which it is adapted, for example with respect to its natural
filtration. A larger filtration contains more information, and the definition demands that this information says nothing about the future
increments.

:::{prf:proposition} Coordinates and covariance
:label: prop-coordinates-of-a-brownian-motion

Let $B$ be a process with values in $\mathbb{R}^d$. The following are equivalent.

- (a) $B$ is a Brownian motion in $\mathbb{R}^d$.
- (b) The coordinates $B^1,\dots,B^d$ are independent real Brownian motions.
- (c) Almost all paths of $B$ are continuous, and $(B^i_t)$, with the index set of the pairs $(i,t)$, is a centred Gaussian process with

  $$
  \operatorname{Cov}(B^i_s,B^j_t)=\begin{cases}\min(s,t)&\text{for }i=j,\\0&\text{for }i\neq j.\end{cases}
  $$

In particular there are Brownian motions in $\mathbb{R}^d$, and any two of them have the same law.
:::

:::{prf:proof}
(a)$\Rightarrow$(c): Let $0=t_0<t_1<\dots<t_n$. For every $k$ the increment $B_{t_k}-B_{t_{k-1}}$ is independent of
$\mathcal{F}_{t_{k-1}}$, to which the earlier increments belong. So the increments are independent, and each has the distribution
$N(0,(t_k-t_{k-1})I_d)$. Hence all their coordinates are independent variables with centred normal distributions, and every linear
combination of them has a centred normal distribution ({prf:ref}`prop-rules-for-normal-distributions`). Since $B_0=0$ almost surely, the
variables $B^i_{t_k}$ are almost surely such linear combinations, and $(B^i_t)$ is a centred Gaussian process. For $s\leq t$ the variable
$B^j_t-B^j_s$ is independent of $B^i_s$, and so $\operatorname{Cov}(B^i_s,B^j_t)=\operatorname{Cov}(B^i_s,B^j_s)$. This is $s$ for $i=j$
and $0$ for $i\neq j$.

(c)$\Rightarrow$(b): By {prf:ref}`thm-independence-in-gaussian-processes` the coordinates are independent. By
{prf:ref}`prop-brownian-motion-as-gaussian-process` each of them is a real Brownian motion.

(b)$\Rightarrow$(c): A linear combination of finitely many variables $B^i_t$ is a sum of $d$ independent variables, one for each
coordinate, with centred normal distributions. So it has a centred normal distribution. The covariances are those in (c) by
{prf:ref}`prop-brownian-motion-as-gaussian-process` and by the independence.

(c)$\Rightarrow$(a): The variance of $B^i_0$ is $0$, and so $B_0=0$ almost surely. Let $s\leq t$. For all $r\leq s$ and all $i,j$ we have
$\operatorname{Cov}(B^i_t-B^i_s,B^j_r)=0$. The variables $B^i_t-B^i_s$ and $B^j_r$ together form a Gaussian process
({prf:ref}`prop-rules-for-gaussian-processes`(3)). So $B_t-B_s$ is independent of the $\sigma$-algebra that is generated by all $B_r$
with $r\leq s$ ({prf:ref}`thm-independence-in-gaussian-processes`). It is a centred Gaussian vector, and the covariance of its
coordinates $i$ and $j$ is $t-2s+s=t-s$ for $i=j$ and $0$ for $i\neq j$.

There are $d$ independent real Brownian motions, on a product of $d$ probability spaces ({prf:ref}`thm-existence-of-brownian-motion`). By
(c) and {prf:ref}`prop-rules-for-gaussian-processes`(1) the law is determined.
:::

:::{prf:example} Distance from the origin
:label: ex-distance-from-the-origin

Let $B$ be a Brownian motion in $\mathbb{R}^d$, and let $t>0$. Then $\mathbb{E}(|B_t|^2)=\sum_i\mathbb{E}((B^i_t)^2)=dt$. In the plane
the distribution of the distance can be computed. For $d=2$ and $r\geq0$ integration in polar coordinates gives

$$
P(|B_t|\leq r)=\frac1{2\pi t}\int_{\{|x|\leq r\}}e^{-|x|^2/2t}\,dx=\frac1t\int_0^r\varrho\,e^{-\varrho^2/2t}\,d\varrho=1-e^{-r^2/2t}.
$$

For example, a Brownian particle in the plane is at the time $t$ with the probability $\frac12$ in the disc with the radius
$\sqrt{2t\log2}$.
:::

:::{prf:proposition} Invariance
:label: prop-invariance-of-brownian-motion

Let $B$ be a Brownian motion in $\mathbb{R}^d$ with respect to a filtration $(\mathcal{F}_t)$.

1. Let $U$ be a real $k\times d$-matrix with $UU^{\mathsf T}=I_k$. Then $UB$ is a Brownian motion in $\mathbb{R}^k$ with respect to
   $(\mathcal{F}_t)$. This holds in particular for orthogonal $d\times d$-matrices. For $u\in\mathbb{R}^d$ with $|u|=1$ the process
   $u\cdot B$ is a real Brownian motion with respect to $(\mathcal{F}_t)$.
1. For $c>0$ the process $(c^{-1/2}B_{ct})_{t\geq0}$ is a Brownian motion in $\mathbb{R}^d$ with respect to
   $(\mathcal{F}_{ct})_{t\geq0}$.
1. The process $Y$ with $Y_0=0$ and $Y_t=tB_{1/t}$ for $t>0$ is a Brownian motion in $\mathbb{R}^d$.
:::

:::{prf:proof}
(1) The increment $UB_t-UB_s=U(B_t-B_s)$ is independent of $\mathcal{F}_s$, and it has the distribution $N(0,(t-s)UU^{\mathsf T})$
({prf:ref}`thm-multivariate-normal-distributions`(2)). (2) The increment $c^{-1/2}(B_{ct}-B_{cs})$ is independent of $\mathcal{F}_{cs}$,
and it has the distribution $N(0,c^{-1}(ct-cs)I_d)$. (3) By {prf:ref}`prop-coordinates-of-a-brownian-motion` the coordinates of $B$ are
independent real Brownian motions. By {prf:ref}`prop-symmetries-of-brownian-motion`(4) the coordinates of $Y$ are real Brownian motions,
and they are independent. So $Y$ is a Brownian motion in $\mathbb{R}^d$.
:::

(sec-mbm-correlated)=
## Correlated Brownian motions

:::{prf:definition} Brownian motion with a covariance matrix
:label: def-correlated-brownian-motion

Let $C$ be a positive semidefinite real $d\times d$-matrix. A *Brownian motion with the covariance matrix* $C$ with respect to a
filtration $(\mathcal{F}_t)$ is a process $W$ with values in $\mathbb{R}^d$ that is adapted to $(\mathcal{F}_t)$, such that $W_0=0$
almost surely, the increment $W_t-W_s$ is independent of $\mathcal{F}_s$ and has the distribution $N(0,(t-s)C)$ for $0\leq s\leq t$, and
almost all paths are continuous.
:::

For $C=I_d$ these are the Brownian motions in $\mathbb{R}^d$. If all diagonal entries of $C$ are $1$, then the coordinates of $W$ are
real Brownian motions, and $C_{ij}$ is the correlation of $W^i_t$ and $W^j_t$ for every $t>0$.

:::{prf:proposition} Representation of correlated Brownian motions
:label: prop-correlated-brownian-motion

Let $C$ be a positive semidefinite real $d\times d$-matrix, and let $A$ be a real $d\times k$-matrix with $AA^{\mathsf T}=C$, for example
$A=\sqrt C$.

1. If $B$ is a Brownian motion in $\mathbb{R}^k$ with respect to $(\mathcal{F}_t)$, then $AB$ is a Brownian motion with the covariance
   matrix $C$ with respect to $(\mathcal{F}_t)$.
1. Let $W$ be a Brownian motion with the covariance matrix $C$ with respect to $(\mathcal{F}_t)$. If $k=d$ and $C$ is invertible, then
   $A^{-1}W$ is a Brownian motion in $\mathbb{R}^d$ with respect to $(\mathcal{F}_t)$.
1. Let $W$ be as in (2), for an arbitrary $C$. Let $B'$ be a Brownian motion in $\mathbb{R}^k$ with respect to a filtration
   $(\mathcal{F}'_t)$ on another probability space $(\Omega',\mathcal{F}',P')$. We regard $W$ and $B'$ as processes on
   $\Omega\times\Omega'$ with the product measure. There is a Brownian motion $B$ in $\mathbb{R}^k$ with respect to the filtration
   $(\mathcal{F}_t\otimes\mathcal{F}'_t)$ such that almost surely $W_t=AB_t$ for all $t\geq0$.
:::

:::{prf:proof}
The matrix $\sqrt C$ is symmetric with the square $C$ ({prf:ref}`thm-square-root-of-a-positive-semidefinite-matrix`). For (1) and (2) we
use {prf:ref}`thm-multivariate-normal-distributions`(2): the increments of $AB$ have the distributions $N(0,(t-s)AA^{\mathsf T})$. In (2)
the matrix $A$ is invertible, since $\det(A)^2=\det C\neq0$, and $A^{-1}C(A^{-1})^{\mathsf T}=I_d$.

(3) Let $K=\{x\in\mathbb{R}^k:Ax=0\}$, let $K^\perp$ be its orthogonal complement, and let $R=A\mathbb{R}^k$. The map $A$ is a bijection
of $K^\perp$ onto $R$. Let $A^+$ be the $k\times d$-matrix of the linear map that is the inverse of this bijection on $R$ and $0$ on
$R^\perp$. Then $\Pi=A^+A$ is the orthogonal projection of $\mathbb{R}^k$ onto $K^\perp$, and $AA^+y=y$ for $y\in R$. Let

$$
B=A^+W+(I_k-\Pi)B'.
$$

Let $s\leq t$. The pair $(W_t-W_s,B'_t-B'_s)$ is independent of $\mathcal{F}_s\otimes\mathcal{F}'_s$, and its components are independent.
So $B_t-B_s$ is independent of $\mathcal{F}_s\otimes\mathcal{F}'_s$, and it is the sum of two independent variables with centred normal
distributions. Since $A^+C(A^+)^{\mathsf T}=\Pi\Pi^{\mathsf T}=\Pi$, the covariance matrices of these variables are $(t-s)\Pi$ and
$(t-s)(I_k-\Pi)$, and their sum is $(t-s)I_k$. So $B$ is a Brownian motion in $\mathbb{R}^k$. Since $A(I_k-\Pi)=0$, we have $AB=AA^+W$.
The distribution $N(0,tC)$ of $W_t$ is concentrated on $C\mathbb{R}^d\subseteq R$ ({prf:ref}`thm-multivariate-normal-distributions`(3);
for invertible $C$ we have $R=\mathbb{R}^d$). So $AB_t=W_t$ almost surely, for every $t$. Almost all paths are continuous, and hence
almost surely this holds for all $t$ ({prf:ref}`prop-comparison-of-processes`).
:::

The larger probability space in (3) is needed: for $C=0$ the process $W=0$ can be given on a space with a single point, on which there is
no Brownian motion.

:::{prf:proposition} Martingales and covariation
:label: prop-martingales-of-brownian-motion-in-several-dimensions

Let $W$ be a Brownian motion with the covariance matrix $C$ with respect to a filtration $(\mathcal{F}_t)$, for example a Brownian motion
in $\mathbb{R}^d$ with $C=I_d$.

1. For $1\leq i,j\leq d$ and $u\in\mathbb{R}^d$ the processes

   $$
   W^i_t,\qquad W^i_tW^j_t-C_{ij}t,\qquad\exp\bigl(u\cdot W_t-\tfrac t2\,u\cdot Cu\bigr)
   $$

   are martingales with respect to $(\mathcal{F}_t)$.
1. Let $(\mathcal{F}_t)$ be complete, and let all paths of $W$ be continuous. Then the covariation matrix of $W$ is $[W]_t=tC$. For a
   Brownian motion in $\mathbb{R}^d$ this means that $[B^i]_t=t$ and that $[B^i,B^j]=0$ for $i\neq j$.
:::

:::{prf:proof}
(1) Let $s\leq t$ and $D=W_t-W_s$. All moments and all exponential moments of $D$ are finite. Since $D$ is independent of
$\mathcal{F}_s$, {prf:ref}`prop-conditional-expectation-independence` gives $\mathbb{E}(D^i\mid\mathcal{F}_s)=0$ and
$\mathbb{E}(D^iD^j\mid\mathcal{F}_s)=(t-s)C_{ij}$. The variable $u\cdot D$ has the distribution $N(0,(t-s)\,u\cdot Cu)$, and so
$\mathbb{E}(e^{u\cdot D}\mid\mathcal{F}_s)=e^{(t-s)u\cdot Cu/2}$ ({prf:ref}`prop-rules-for-normal-distributions`(1)). The claims follow
from $W_t=W_s+D$, from

$$
W^i_tW^j_t=W^i_sW^j_s+W^i_sD^j+W^j_sD^i+D^iD^j,
$$

and from $e^{u\cdot W_t}=e^{u\cdot W_s}e^{u\cdot D}$ by {prf:ref}`thm-pull-out-property`. (2) The process $C_{ij}t$ is continuous,
adapted, and of finite variation. So $[W^i,W^j]_t=C_{ij}t$ by (1) and {prf:ref}`prop-rules-for-the-covariation`(1).
:::

(sec-mbm-markov)=
## Markov properties

:::{prf:theorem} Markov property
:label: thm-markov-property-of-brownian-motion-in-several-dimensions

Let $B$ be a Brownian motion in $\mathbb{R}^d$ with respect to a filtration $(\mathcal{F}_t)$.

1. For every $a\geq0$ the process $(B_{a+t}-B_a)_{t\geq0}$ is a Brownian motion in $\mathbb{R}^d$ with respect to
   $(\mathcal{F}_{a+t})_{t\geq0}$, and it is independent of $\mathcal{F}_{a+}$.
1. $B$ is a Brownian motion also with respect to the filtration $(\mathcal{F}_{t+})$ and with respect to the usual augmentation of
   $(\mathcal{F}_t)$.
1. Let $\xi$ be a random variable with values in $\mathbb{R}^d$ that is measurable with respect to $\mathcal{F}_0$. The process $\xi+B$
   is a Feller process with respect to $(\mathcal{F}_t)$ with the transition function $p_t(x)=N(x,tI_d)$. For $t>0$ and bounded
   measurable $f\colon\mathbb{R}^d\to\mathbb{R}$

   $$
   p_tf(x)=\mathbb{E}(f(x+B_t))=\frac1{(2\pi t)^{d/2}}\int_{\mathbb{R}^d}e^{-|x-y|^2/2t}f(y)\,dy .
   $$

   So $p_tf=h_{t/2}*f$ with the functions $h_t$ of the heat semigroup ({prf:ref}`prop-heat-semigroup`).
1. Let $X$ be a process with values in $\mathbb{R}^d$ almost all of whose paths are continuous. If $X$ is a Markov process with respect
   to $(\mathcal{F}_t)$ with the transition function $p_t(x)=N(x,tI_d)$, then $(X_t-X_0)_{t\geq0}$ is a Brownian motion in $\mathbb{R}^d$
   with respect to $(\mathcal{F}_t)$.
:::

:::{prf:proof}
(1) The first claim is clear from the definition. Let $0=t_0<t_1<\dots<t_n$, and for $u\geq0$ let $\Delta^u_k=B_{u+t_k}-B_{u+t_{k-1}}$.
Each $\Delta^u_k$ is independent of $\mathcal{F}_{u+t_{k-1}}$. By induction over $n$ it follows that
$\mathcal{F}_u,\Delta^u_1,\dots,\Delta^u_n$ are independent. Let $A\in\mathcal{F}_{a+}$, and let $f\colon(\mathbb{R}^d)^n\to\mathbb{R}$
be bounded and continuous. For $u>a$ we have $A\in\mathcal{F}_u$, and the distribution of $\Delta^u_k$ does not depend on $u$. So

$$
\mathbb{E}\bigl(1_Af(\Delta^u_1,\dots,\Delta^u_n)\bigr)=P(A)\,\mathbb{E}\bigl(f(\Delta^a_1,\dots,\Delta^a_n)\bigr).
$$

For $u\to a$ the left side converges to $\mathbb{E}(1_Af(\Delta^a_1,\dots,\Delta^a_n))$, because almost all paths are continuous. If
$P(A)>0$, then by {prf:ref}`thm-measures-determined-by-continuous-functions` the vector $(\Delta^a_1,\dots,\Delta^a_n)$ has the same
distribution for $P$ and for $P(\,\cdot\mid A)$. So $A$ is independent of all events that are defined by finitely many of the variables
$B_{a+t}-B_a$. These events form a $\pi$-system, and {prf:ref}`thm-independent-pi-systems` gives the claim.

(2) By (1) the increment $B_t-B_s$ is independent of $\mathcal{F}_{s+}$. Every set in the usual augmentation at the time $s$ differs from
a set in $\mathcal{F}_{s+}$ only by a null set ({prf:ref}`prop-usual-augmentation`(1)), and so $B_t-B_s$ is independent also of this
$\sigma$-algebra.

(3) The increments of $X=\xi+B$ are those of $B$. By {prf:ref}`thm-independent-increments-and-markov-processes`(1) $X$ is a homogeneous
Markov process with the transition function $p_t(x)=N(x,tI_d)$, which is a Feller transition function
({prf:ref}`ex-generators-of-feller-processes`(3)). The density of $N(x,tI_d)$ is given by
{prf:ref}`thm-multivariate-normal-distributions`(3), and it is $y\mapsto h_{t/2}(x-y)$.

(4) Since $p_t(x)(D)=p_t(0)(D-x)$ for all Borel sets $D$, the increment $X_t-X_s$ is independent of $\mathcal{F}_s$ and has the
distribution $N(0,(t-s)I_d)$ ({prf:ref}`thm-independent-increments-and-markov-processes`(2)).
:::

:::{prf:theorem} Filtration of a Brownian motion
:label: thm-augmented-brownian-filtration

Let $B$ be a Brownian motion in $\mathbb{R}^d$ with the natural filtration $(\mathcal{F}_t)$, let $\mathcal{N}$ be the set of all null
sets, that is, of all subsets of events of the probability $0$, and let $\mathcal{F}^B_t=\sigma(\mathcal{F}_t\cup\mathcal{N})$.

1. The filtration $(\mathcal{F}^B_t)_{t\geq0}$ is right continuous. So it satisfies the usual hypotheses, and it is the usual
   augmentation of $(\mathcal{F}_t)$.
1. For $t>0$ the $\sigma$-algebra $\mathcal{F}^B_t$ is generated by the union of the $\mathcal{F}^B_s$ with $s<t$.
1. (Zero-one law) $P(A)\in\{0,1\}$ for every $A\in\mathcal{F}^B_0$.
:::

:::{prf:proof}
(1) Let $a\geq0$ and $A\in\mathcal{F}_{a+}$. We show that there is an $A'\in\mathcal{F}_a$ that differs from $A$ only by a null set. Let
$g=\mathbb{E}(1_A\mid\mathcal{F}_a)$, and let $\mathcal{G}$ be the $\sigma$-algebra that is generated by all $B_{a+t}-B_a$ with $t\geq0$.
By {prf:ref}`thm-markov-property-of-brownian-motion-in-several-dimensions`(1) it is independent of $\mathcal{F}_{a+}$. For
$G\in\mathcal{F}_a$ and $D\in\mathcal{G}$ therefore

$$
\mathbb{E}(1_A1_{G\cap D})=P(A\cap G)\,P(D)=\mathbb{E}(g1_G)\,P(D)=\mathbb{E}(g1_{G\cap D}).
$$

The sets $G\cap D$ form a $\pi$-system that contains $\Omega$ and generates the $\sigma$-algebra $\mathcal{F}_\infty$ of all variables
$B_t$. By {prf:ref}`thm-uniqueness-of-measures` the equation $\mathbb{E}(1_A1_H)=\mathbb{E}(g1_H)$ holds for all
$H\in\mathcal{F}_\infty$. Both $1_A$ and $g$ are measurable with respect to $\mathcal{F}_\infty$, and so they are equal almost surely. We
can take $A'=\{g=1\}$.

By {prf:ref}`prop-usual-augmentation`(1) every set in the usual augmentation at the time $a$ differs from a set $A\in\mathcal{F}_{a+}$ by
a null set, and hence from a set $A'\in\mathcal{F}_a$. So it belongs to $\mathcal{F}^B_a$. The other inclusion is clear. The usual
augmentation is right continuous by {prf:ref}`prop-usual-augmentation`(2).

(2) Almost surely $B_t$ is the limit of $B_{t-1/n}$ for $n\to\infty$. So $B_t$ is measurable with respect to the $\sigma$-algebra that is
generated by the union, which contains $\mathcal{N}$.

(3) The $\sigma$-algebra $\mathcal{F}_0$ is generated by $B_0$, which is almost surely $0$. So its sets have the probability $0$ or $1$,
and the sets in $\mathcal{F}^B_0$ differ from them by null sets.
:::

The natural filtration itself is not right continuous if all paths of $B$ are continuous and every continuous path that begins at $0$
occurs: the event that there is an $\varepsilon>0$ with $B=0$ on $[0,\varepsilon]$ belongs to $\mathcal{F}_{0+}$ but not to
$\mathcal{F}_0$.

:::{prf:theorem} Strong Markov property
:label: thm-strong-markov-property-of-brownian-motion-in-several-dimensions

Let $B$ be a Brownian motion in $\mathbb{R}^d$ with respect to a filtration $(\mathcal{F}_t)$, and let all its paths be continuous. Let
$\tau$ be a stopping time of the filtration $(\mathcal{F}_{t+})$ with $P(\tau<\infty)=1$, and let $\mathcal{F}_{\tau+}$ be the
$\sigma$-algebra of its past, with respect to the same filtration. Let

$$
B'_t=B_{\tau+t}-B_\tau\quad\text{on }\{\tau<\infty\},\qquad B'_t=0\quad\text{on }\{\tau=\infty\}.
$$

Then $B'$ is a Brownian motion in $\mathbb{R}^d$ with respect to the filtration $(\mathcal{F}_{(\tau+t)+})_{t\geq0}$. It is independent
of $\mathcal{F}_{\tau+}$.
:::

:::{prf:proof}
We show first that $B'$ is independent of $\mathcal{F}_{\tau+}$ and has the same law as $B$. Let $E$ be the set of all maps
$w\colon[0,\infty)\to\mathbb{R}^d$, with the product $\sigma$-algebra, let $G\colon E\to\mathbb{R}$ be bounded and measurable, and let
$F(w)=G(w-w(0))$. By {prf:ref}`thm-markov-property-of-brownian-motion-in-several-dimensions`(3) the process $B$ is a Feller process, and
$x+B$ is a Feller process with the same transition function that starts at $x$. So
$\mathbb{E}_x(F)=\mathbb{E}(F(x+B))=\mathbb{E}(G(B-B_0))=\mathbb{E}(G(B))$ for every $x$. By
{prf:ref}`thm-strong-markov-property-of-feller-processes`

$$
\mathbb{E}(G(B')\mid\mathcal{F}_{\tau+})=\mathbb{E}(G(B))\qquad\text{almost surely.}
$$

This is the claim.

Now let $0\leq s\leq t$. The time $\tau+s$ is a stopping time of $(\mathcal{F}_{t+})$ with $P(\tau+s<\infty)=1$. On $\{\tau<\infty\}$ we
have $B'_t-B'_s=B_{(\tau+s)+(t-s)}-B_{\tau+s}$. By the first part, applied to $\tau+s$, this increment is independent of
$\mathcal{F}_{(\tau+s)+}$ and has the distribution $N(0,(t-s)I_d)$. The variable $B'_s$ is measurable with respect to
$\mathcal{F}_{(\tau+s)+}$ by {prf:ref}`prop-adapted-progressive-predictable` and {prf:ref}`prop-measurability-of-stopped-processes`. The
paths of $B'$ are continuous, and $B'_0=0$.
:::

(sec-mbm-heat)=
## The heat operator

For a function $f$ of $(t,x)\in(0,\infty)\times\mathbb{R}^d$ let $\partial_tf$ and $\partial_if$ be the partial derivatives with respect
to $t$ and to the coordinate $x_i$, and let $\Delta f=\sum_i\partial_i\partial_if$.

:::{prf:theorem} Brownian motion and the heat operator
:label: thm-brownian-motion-and-the-heat-operator

Let $B$ be a Brownian motion in $\mathbb{R}^d$ with respect to a filtration $(\mathcal{F}_t)$, let all its paths be continuous, let
$x\in\mathbb{R}^d$, and let $X_t=x+B_t$. Let $f\colon[0,\infty)\times\mathbb{R}^d\to\mathbb{R}$ be a continuous function whose partial
derivatives $\partial_tf$, $\partial_if$, and $\partial_i\partial_jf$ exist and are continuous on $(0,\infty)\times\mathbb{R}^d$. For
every $T>0$ let there be a number $c$ such that

$$
|f(t,y)|+|\partial_tf(t,y)|+\sum_i|\partial_if(t,y)|+\sum_{i,j}|\partial_i\partial_jf(t,y)|\leq c\,e^{c|y|}
$$

for $0<t\leq T$ and $y\in\mathbb{R}^d$. Then the process

$$
M_t=f(t,X_t)-\int_0^t\bigl(\partial_tf+\tfrac12\Delta f\bigr)(s,X_s)\,ds
$$

is a martingale with respect to $(\mathcal{F}_t)$. In particular $(f(t,X_t))_{t\geq0}$ is a martingale if
$\partial_tf+\frac12\Delta f=0$.
:::

:::{prf:proof}
Let $Lf=\partial_tf+\frac12\Delta f$. Let $Z$ have the distribution $N(0,I_d)$; then $B_u$ has the same distribution as $\sqrt u\,Z$, and
$\mathbb{E}(e^{c|Z|})<\infty$ for every $c$.

*Step 1.* Let $s\geq0$ and $y\in\mathbb{R}^d$. We show that for $t\geq s$

$$
\mathbb{E}\bigl(f(t,y+B_{t-s})\bigr)-f(s,y)=\int_s^t\mathbb{E}\bigl(Lf(r,y+B_{r-s})\bigr)\,dr.
$$

Let $g(u,z)=f(s+u,y+z)$ and $\varphi(u)=\mathbb{E}(g(u,B_u))=\mathbb{E}(g(u,\sqrt u\,Z))$. By dominated convergence $\varphi$ is
continuous on $[0,\infty)$. For $u>0$ differentiation under the integral sign gives

$$
\varphi'(u)=\mathbb{E}\bigl(\partial_ug(u,\sqrt u\,Z)\bigr)+\frac1{2\sqrt u}\sum_{i=1}^d\mathbb{E}\bigl(Z_i\,\partial_ig(u,\sqrt u\,Z)\bigr);
$$

for $u$ in a compact subset of $(0,\infty)$ the derivatives of the integrand are bounded by $c'(1+|Z|)e^{c'|Z|}$ for a number $c'$. If
$h\colon\mathbb{R}^d\to\mathbb{R}$ is continuously differentiable and $|h(z)|+|\partial_ih(z)|\leq c''e^{c''|z|}$, then
$\mathbb{E}(Z_ih(Z))=\mathbb{E}(\partial_ih(Z))$. This follows by integration by parts in the variable $z_i$, because
$z_ie^{-|z|^2/2}=-\partial_i(e^{-|z|^2/2})$. With $h(z)=\partial_ig(u,\sqrt u\,z)$ we get

$$
\varphi'(u)=\mathbb{E}\bigl(\partial_ug(u,\sqrt u\,Z)\bigr)+\tfrac12\,\mathbb{E}\bigl(\Delta g(u,\sqrt u\,Z)\bigr)=\mathbb{E}\bigl(Lf(s+u,y+B_u)\bigr).
$$

This is a continuous and bounded function of $u$ on $(0,t-s]$. So $\varphi(t-s)-\varphi(0)$ is its integral, and this is the claim.

*Step 2.* For every $T$ we have $\sup_{t\leq T}\mathbb{E}(e^{c|X_t|})\leq e^{c|x|}\,\mathbb{E}(e^{c\sqrt T|Z|})<\infty$. So $f(t,X_t)$
and the integral in $M_t$ are integrable, and $M$ is adapted. Let $r\geq s\geq0$. By
{prf:ref}`thm-markov-property-of-brownian-motion-in-several-dimensions`(3)

$$
\mathbb{E}(h(X_r)\mid\mathcal{F}_s)=H(X_s)\quad\text{almost surely, with }H(y)=\mathbb{E}(h(y+B_{r-s})),
$$

for every bounded measurable function $h$. By dominated convergence this extends to all measurable functions $h$ with
$|h(z)|\leq c\,e^{c|z|}$, which are limits of the bounded functions $\max(-n,\min(h,n))$. Let $s\leq t$ and $A\in\mathcal{F}_s$. With
Fubini's theorem we get

$$
\begin{aligned}
\mathbb{E}\bigl(1_A(f(t,X_t)-f(s,X_s))\bigr)&=\mathbb{E}\bigl(1_A(\Phi(X_s)-f(s,X_s))\bigr),\\
\mathbb{E}\Bigl(1_A\int_s^tLf(r,X_r)\,dr\Bigr)&=\mathbb{E}\Bigl(1_A\int_s^t\Psi_r(X_s)\,dr\Bigr)
\end{aligned}
$$

with $\Phi(y)=\mathbb{E}(f(t,y+B_{t-s}))$ and $\Psi_r(y)=\mathbb{E}(Lf(r,y+B_{r-s}))$, which is continuous in $(r,y)$ for $r>s$. By Step
1 the right sides are equal. Hence $\mathbb{E}(1_A(M_t-M_s))=0$.
:::

:::{prf:proposition} Exit from a ball
:label: prop-exit-of-brownian-motion-from-a-ball

Let $B$ be a Brownian motion in $\mathbb{R}^d$ with continuous paths, let $r>0$, let $x\in\mathbb{R}^d$ with $|x|<r$, and let

$$
\tau=\inf\{t\geq0:|x+B_t|\geq r\}.
$$

1. $\tau$ is a stopping time of the natural filtration of $B$ with $P(\tau<\infty)=1$ and

   $$
   \mathbb{E}(\tau)=\frac{r^2-|x|^2}d .
   $$
1. Let $x=0$. Then $r^{-1}B_\tau$ has the uniform distribution on the unit sphere, that is, the normalised surface measure, and $B_\tau$
   and $\tau$ are independent.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-hitting-times`(2) $\tau$ is a stopping time, since the set $\{y:|x+y|\geq r\}$ is closed. Let $X_t=x+B_t$. Then
$|X_t|^2=|x|^2+2x\cdot B_t+|B_t|^2$, and so $|X_t|^2-dt$ is a martingale by
{prf:ref}`prop-martingales-of-brownian-motion-in-several-dimensions`(1). Optional sampling
({prf:ref}`thm-optional-sampling-continuous-time`) gives

$$
d\,\mathbb{E}(\min(\tau,n))=\mathbb{E}\bigl(|X_{\min(\tau,n)}|^2\bigr)-|x|^2\qquad(n\in\mathbb{N}).
$$

The right side is at most $r^2$. So $\mathbb{E}(\tau)<\infty$ by monotone convergence, and $\tau<\infty$ almost surely. Then
$|X_\tau|=r$, and $|X_{\min(\tau,n)}|\leq r$ for all $n$. So by dominated convergence the right side tends to $r^2-|x|^2$.

(2) Let $U$ be an orthogonal $d\times d$-matrix. Then $UB$ is a Brownian motion, with the same law as $B$
({prf:ref}`prop-invariance-of-brownian-motion` and {prf:ref}`prop-coordinates-of-a-brownian-motion`). Since $|UB_t|=|B_t|$, the time
$\tau$ is the same for $UB$ and $B$. All paths are continuous, and so $(\tau,B_\tau)$ is the same measurable function of both processes.
Hence $(\tau,UB_\tau)$ and $(\tau,B_\tau)$ have the same distribution. Let $D\subseteq[0,\infty)$ be a Borel set with $P(\tau\in D)>0$,
and let $\mu$ be the distribution of $V=r^{-1}B_\tau$ with respect to $P(\,\cdot\mid\tau\in D)$. Then $\mu$ is a probability measure on
the unit sphere $S$ that is invariant under all orthogonal matrices.

The normalised surface measure $\sigma$ of $S$ is also invariant, because the Lebesgue measure is. We show that $\mu=\sigma$. Let
$\lambda\geq0$. The function

$$
S\to\mathbb{C},\qquad u\mapsto\int_Se^{i\lambda u\cdot v}\,d\mu(v)
$$

is constant, because $\mu$ is invariant, and any two points of $S$ are exchanged by an orthogonal matrix. The same holds for $\sigma$. So
for all $u_0,v_0\in S$ by Fubini's theorem

$$
\begin{aligned}
\int_Se^{i\lambda u_0\cdot v}\,d\mu(v)&=\int_S\int_Se^{i\lambda u\cdot v}\,d\mu(v)\,d\sigma(u)\\
&=\int_S\int_Se^{i\lambda u\cdot v}\,d\sigma(u)\,d\mu(v)=\int_Se^{i\lambda u\cdot v_0}\,d\sigma(u).
\end{aligned}
$$

For $v_0=u_0$ this says that $\mu$ and $\sigma$ have the same characteristic function, and so $\mu=\sigma$ by
{prf:ref}`thm-uniqueness-characteristic-functions`. Therefore $P(V\in E,\tau\in D)=\sigma(E)P(\tau\in D)$ for all Borel sets
$E\subseteq S$ and $D\subseteq[0,\infty)$, and this is (2).
:::

:::{prf:example} Second moment of the exit time
:label: ex-second-moment-of-the-exit-time-from-a-ball

For the function

$$
f(t,y)=|y|^4-2(d+2)\,t\,|y|^2+d(d+2)\,t^2
$$

we have $\Delta|y|^2=2d$ and $\Delta|y|^4=4(d+2)|y|^2$, and so $\partial_tf+\frac12\Delta f=0$. By
{prf:ref}`thm-brownian-motion-and-the-heat-operator` the process $f(t,B_t)$ is a martingale. Let $\tau$ be the first time with $|B_t|=r$,
as in {prf:ref}`prop-exit-of-brownian-motion-from-a-ball` with $x=0$, and let $\tau_n=\min(\tau,n)$. Optional sampling gives

$$
\mathbb{E}\bigl(|B_{\tau_n}|^4\bigr)-2(d+2)\,\mathbb{E}\bigl(\tau_n|B_{\tau_n}|^2\bigr)+d(d+2)\,\mathbb{E}(\tau_n^2)=0 .
$$

So $d(d+2)\mathbb{E}(\tau_n^2)\leq2(d+2)r^2\mathbb{E}(\tau)$, and $\mathbb{E}(\tau^2)<\infty$. For $n\to\infty$ we get
$r^4-2(d+2)r^2\,\mathbb{E}(\tau)+d(d+2)\,\mathbb{E}(\tau^2)=0$. With $\mathbb{E}(\tau)=r^2/d$ this gives

$$
\mathbb{E}(\tau^2)=\frac{(d+4)\,r^4}{d^2(d+2)},\qquad\operatorname{Var}(\tau)=\frac{2\,r^4}{d^2(d+2)} .
$$

In high dimensions the exit time is close to its mean: the standard deviation, divided by the mean, is $\sqrt{2/(d+2)}$.
:::

% history

The definition with a filtration, in place of independent increments alone, is that of the books on stochastic calculus (Definition
2.5.1, p. 72 of {cite}`KaratzasShreve1991`; Definition 12.1.1, p. 227 of {cite}`Pascucci2024`). Kallenberg defines the Brownian motion in
$\mathbb{R}^d$ by independent coordinates, derives the invariance under orthogonal maps from the properties of normal distributions, and
calls a process with increments that are independent of the past of a filtration $\mathcal{F}$ an $\mathcal{F}$-Brownian motion (pp. 301
and 305 of {cite}`Kallenberg2021`). Representations of correlated Brownian motions by independent ones are treated by Pascucci
(Proposition 12.1.2 and Example 12.1.3, pp. 228–229 of {cite}`Pascucci2024`). Kallenberg reports that Bachelier already noted the
connection with the heat equation in 1900 (p. 865 of {cite}`Kallenberg2021`).

Hunt proved the strong Markov property in 1956 for the Brownian motion in $\mathbb{R}^n$, and wrote that he had nowhere found it
discussed with rigour (p. 294 and Theorem 2.5, p. 297 of {cite}`Hunt1956`). Kallenberg proves it for general stopping times by
approximation of the stopping time from above (Theorem 14.11, p. 305 of {cite}`Kallenberg2021`), and Karatzas and Shreve prove it by
optional sampling for the martingales $\exp(iu\cdot B_t+|u|^2t/2)$ (Theorem 2.6.16, pp. 86–87 of {cite}`KaratzasShreve1991`). They also
prove that the completed filtration of every strong Markov process is right continuous, and that a Brownian motion is a Brownian motion
with respect to its completed filtration (Proposition 2.7.7 and Theorem 2.7.9, pp. 90–91 of {cite}`KaratzasShreve1991`). The zero-one law
is a case of Blumenthal's law for Feller processes (Corollary 17.18, p. 381 of {cite}`Kallenberg2021`).

{prf:ref}`thm-brownian-motion-and-the-heat-operator` is a theorem of Pascucci's book for $d=1$, where it is proved by differentiation of
the density (Theorem 4.4.3, p. 79 of {cite}`Pascucci2024`). Karatzas and Shreve ask for the martingales in
{prf:ref}`prop-martingales-of-brownian-motion-in-several-dimensions` in an exercise (Problem 2.5.5, p. 73 of {cite}`KaratzasShreve1991`).
They use that the place where a Brownian motion leaves a ball around its starting point is uniformly distributed for a proof of the mean
value property of harmonic functions (pp. 240–241 of {cite}`KaratzasShreve1991`), and they give the mean of the exit time in an exercise
(Problem 4.2.25, p. 253 of {cite}`KaratzasShreve1991`).

% formalisation-note

The formalisation links on this page point to Tau Ceti. There Brownian motions in several dimensions are defined in two ways, by independent
coordinates in the file `TauCeti/Probability/BrownianMotion/Vector/Basic.lean` and by the covariance, without coordinates, in
`TauCeti/Probability/BrownianMotion/Vector/InnerProduct.lean`, both by the Tau Ceti contributors. Brownian motions with respect to a
filtration, the right continuity of the completed filtration, and the strong Markov property are formalised for the real Brownian motion. In
several dimensions the independence of the past is formalised for the natural filtration, and the exit from a ball is formalised for the
real Brownian motion, where the ball is an interval. The other results for several dimensions, the theorem on the heat operator, and the
independence of the time and the place of the exit were not found in Mathlib or in Tau Ceti at these commits.
