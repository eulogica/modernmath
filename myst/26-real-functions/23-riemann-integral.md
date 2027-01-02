(sec-riemann-integral)=
# The Riemann integral

The Riemann integral of a bounded function on an interval is the number that lies between all sums of areas of rectangles below its graph and all sums of areas of rectangles above it. A bounded function is Riemann integrable if there is only one such number.

For example, let $f(x)=x^2$ for $0\leq x\leq1$, and divide the interval $[0,1]$ into ten equal parts. On the part from $\frac i{10}$ to $\frac{i+1}{10}$ the smallest value of $f$ is $\frac{i^2}{100}$ and the largest is $\frac{(i+1)^2}{100}$. The rectangles below the graph have the total area
$$
\frac1{10}\cdot\frac{0^2+1^2+\cdots+9^2}{100}=0.285,
$$
and the rectangles above it have the total area $\frac1{10}\cdot\frac{1^2+2^2+\cdots+10^2}{100}=0.385$. With $n$ equal parts the difference of the two sums is $\frac1n$. So only one number lies between them for every $n$, and it is $\frac13$ ({prf:ref}`ex-riemann-integral-examples`).

This page contains

* the definition of the integral by lower and upper sums ({prf:ref}`def-riemann-integral`), criteria of integrability ({prf:ref}`thm-riemann-integrability-criteria`), and examples ({prf:ref}`ex-riemann-integral-examples`);
* the integral as a limit of sums ({prf:ref}`thm-riemann-sums`), the rules ({prf:ref}`prop-rules-for-the-riemann-integral`), and classes of integrable functions ({prf:ref}`thm-classes-of-riemann-integrable-functions`);
* the fundamental theorem of calculus ({prf:ref}`thm-fundamental-theorem-riemann`), integration by parts and substitution ({prf:ref}`cor-parts-and-substitution-riemann`), and integrals and limits of sums computed with them ({prf:ref}`ex-integrals-by-antiderivatives` and {prf:ref}`ex-limits-of-sums-as-integrals`);
* limits under the integral sign ({prf:ref}`thm-uniform-limits-riemann-integral` and {prf:ref}`ex-limits-of-riemann-integrable-functions`);
* Lebesgue's criterion ({prf:ref}`thm-lebesgue-criterion-riemann`), the comparison with the Lebesgue integral ({prf:ref}`thm-riemann-and-lebesgue-integral`), and a bounded derivative that is not Riemann integrable ({prf:ref}`ex-bounded-derivative-not-riemann-integrable`).

As usual, $a<b$ are real numbers, and the functions have real values. On this page $\int_a^bf(x)\,dx$ denotes the Riemann integral. By {prf:ref}`thm-riemann-and-lebesgue-integral` it is equal to the Lebesgue integral of [](#sec-integrals-over-intervals) whenever it exists, so the two uses of the symbol agree. Integrals of unbounded functions and over unbounded intervals are limits of integrals over smaller intervals, and they are on [](#sec-improper-integrals).

:::{prf:definition} Riemann integral
:label: def-riemann-integral

Let $f\colon[a,b]\to\mathbb{R}$ be a bounded function. A *partition* $P$ of $[a,b]$ is a finite sequence $a=x_0<x_1<\cdots<x_n=b$ with $n\geq1$, and its *mesh* is the largest of the lengths $x_{i+1}-x_i$. Let $m_i$ be the greatest lower bound and $M_i$ the least upper bound of $f$ on $[x_i,x_{i+1}]$. The numbers
$$
L(f,P)=\sum_{i=0}^{n-1}m_i(x_{i+1}-x_i)\qquad\text{and}\qquad U(f,P)=\sum_{i=0}^{n-1}M_i(x_{i+1}-x_i)
$$
are the *lower sum* and the *upper sum* of $f$ for $P$. The *lower integral* of $f$ is the least upper bound of all lower sums, and the *upper integral* of $f$ is the greatest lower bound of all upper sums. The function $f$ is *Riemann integrable* if the two are equal. Their common value is then the *Riemann integral* $\int_a^bf(x)\,dx$.

We also put $\int_a^af(x)\,dx=0$ and $\int_b^af(x)\,dx=-\int_a^bf(x)\,dx$.
:::

If $|f|\leq K$, then all lower and upper sums lie between $-K(b-a)$ and $K(b-a)$, so the two bounds exist. A partition is determined by the set of its points. A partition $Q$ is a *refinement* of $P$ if every point of $P$ is a point of $Q$. Two partitions always have a common refinement, for example the partition with the points of both.

:::{prf:theorem} Criteria of integrability
:label: thm-riemann-integrability-criteria

Let $f\colon[a,b]\to\mathbb{R}$ be bounded.

1. If $Q$ is a refinement of $P$, then $L(f,P)\leq L(f,Q)\leq U(f,Q)\leq U(f,P)$. We have $L(f,P)\leq U(f,Q)$ for all partitions $P$ and $Q$, and the lower integral is at most the upper integral.
1. The function $f$ is Riemann integrable if and only if for every $\varepsilon>0$ there is a partition $P$ with $U(f,P)-L(f,P)<\varepsilon$.
1. The function $f$ is Riemann integrable if and only if for all $\sigma>0$ and $\varepsilon>0$ there is a partition for which the intervals $[x_i,x_{i+1}]$ with $M_i-m_i>\sigma$ have a total length less than $\varepsilon$.

:::

:::{prf:proof}
(1) Suppose first that $Q$ has one point $y$ more than $P$, with $x_i<y<x_{i+1}$. The greatest lower bounds of $f$ on $[x_i,y]$ and on $[y,x_{i+1}]$ are at least $m_i$. So the term $m_i(x_{i+1}-x_i)=m_i(y-x_i)+m_i(x_{i+1}-y)$ of the lower sum is replaced by a number that is not smaller. Hence $L(f,P)\leq L(f,Q)$, and $U(f,Q)\leq U(f,P)$ in the same way. The general case follows by adding one point after the other. For arbitrary $P$ and $Q$ let $R$ be a common refinement. Then $L(f,P)\leq L(f,R)\leq U(f,R)\leq U(f,Q)$. So every upper sum is an upper bound of the set of all lower sums, and the lower integral is at most every upper sum. This proves the last claim.

(2) Let $J$ be the lower and $J'$ the upper integral, so that $L(f,P)\leq J\leq J'\leq U(f,P)$ for every $P$. If $U(f,P)-L(f,P)<\varepsilon$, then $0\leq J'-J<\varepsilon$. If there is such a $P$ for every $\varepsilon>0$, then $J=J'$. Conversely, let $J=J'$ and $\varepsilon>0$. There are partitions $P$ and $Q$ with $L(f,P)>J-\frac\varepsilon2$ and $U(f,Q)<J+\frac\varepsilon2$. By (1) a common refinement $R$ satisfies $U(f,R)-L(f,R)<\varepsilon$.

(3) Let $f$ be Riemann integrable. By (2) there is a partition $P$ with $U(f,P)-L(f,P)<\sigma\varepsilon$. This difference is the sum of the terms $(M_i-m_i)(x_{i+1}-x_i)$, none of which is negative. Let $s$ be the total length of the intervals with $M_i-m_i>\sigma$. Then $\sigma s\leq U(f,P)-L(f,P)<\sigma\varepsilon$, and so $s<\varepsilon$.

Conversely, let $|f|\leq K$, and let $P$ be a partition as in (3) for $\sigma$ and $\varepsilon$. We have $M_i-m_i\leq2K$ for all $i$. So
$$
U(f,P)-L(f,P)\leq2K\varepsilon+\sigma(b-a).
$$
The right-hand side is as small as we like for suitable $\sigma$ and $\varepsilon$. So $f$ is Riemann integrable by (2).
:::

If $(P_n)$ is a sequence of partitions with $U(f,P_n)-L(f,P_n)\to0$, then $f$ is Riemann integrable by (2), and the lower sums and the upper sums for the $P_n$ tend to the integral, because the integral lies between them.

:::{prf:example} Integrals computed from the definition
:label: ex-riemann-integral-examples

1. For a constant function $f=c$ all lower and upper sums are equal to $c(b-a)$. So $\int_a^bc\,dx=c(b-a)$.
1. Let $f(x)=x^2$ on $[0,b]$, and let $P_n$ be the partition into $n$ equal parts, with the points $x_i=\frac{ib}n$. Since $f$ is increasing, $m_i=x_i^2$ and $M_i=x_{i+1}^2$. With $\sum_{i=0}^{n-1}i^2=\frac{(n-1)n(2n-1)}6$ we obtain
$$
L(f,P_n)=\frac{b^3}6\Bigl(1-\frac1n\Bigr)\Bigl(2-\frac1n\Bigr),\qquad U(f,P_n)=\frac{b^3}6\Bigl(1+\frac1n\Bigr)\Bigl(2+\frac1n\Bigr).
$$
   Both sequences tend to $\frac{b^3}3$. So $\int_0^bx^2\,dx=\frac{b^3}3$.
1. Let $b>1$ and $f(x)=\frac1x$ on $[1,b]$. We choose points whose quotients are equal, $x_i=b^{i/n}$. Since $f$ is decreasing, the sums are
$$
\begin{aligned}
U(f,P_n)&=\sum_{i=0}^{n-1}\frac{x_{i+1}-x_i}{x_i}=n\bigl(b^{1/n}-1\bigr),\\
L(f,P_n)&=\sum_{i=0}^{n-1}\frac{x_{i+1}-x_i}{x_{i+1}}=n\bigl(1-b^{-1/n}\bigr).
\end{aligned}
$$
   With $h=\frac{\log b}n$ we have $U(f,P_n)=\log b\cdot\frac{e^h-1}h$ and $L(f,P_n)=\log b\cdot\frac{e^{-h}-1}{-h}$. By {prf:ref}`prop-elementary-limits-at-zero` both tend to $\log b$. So $\int_1^b\frac{dx}x=\log b$.
1. Let $f$ be the function of {prf:ref}`ex-dirichlet-function`, with the value $1$ at the rational and $0$ at the irrational numbers. Every interval with more than one point contains numbers of both kinds. So $L(f,P)=0$ and $U(f,P)=b-a$ for every partition $P$ of $[a,b]$, and $f$ is not Riemann integrable.

:::

Let $P$ be a partition with the points $x_0,\ldots,x_n$, and let $t=(t_0,\ldots,t_{n-1})$ be numbers with $t_i\in[x_i,x_{i+1}]$. The number
$$
S(f,P,t)=\sum_{i=0}^{n-1}f(t_i)(x_{i+1}-x_i)
$$
is a *Riemann sum* of $f$ for $P$. If $f$ is bounded, it lies between $L(f,P)$ and $U(f,P)$.

:::{prf:theorem} The integral as a limit of sums
:label: thm-riemann-sums

1. Let $f\colon[a,b]\to\mathbb{R}$ be bounded, with lower integral $J$ and upper integral $J'$. For every $\varepsilon>0$ there is $\delta>0$ such that $L(f,P)>J-\varepsilon$ and $U(f,P)<J'+\varepsilon$ for every partition $P$ of mesh less than $\delta$.
1. Let $f\colon[a,b]\to\mathbb{R}$ be any function, and let $I\in\mathbb{R}$. The following are equivalent.
   1. The function $f$ is bounded and Riemann integrable, and $\int_a^bf(x)\,dx=I$.
   1. For every $\varepsilon>0$ there is $\delta>0$ such that $|S(f,P,t)-I|<\varepsilon$ for every partition $P$ of mesh less than $\delta$ and every choice of the points $t_i$.

:::

:::{prf:proof}
(1) Let $K>0$ with $|f|\leq K$. Let $P_0$ be a partition with $U(f,P_0)<J'+\frac\varepsilon2$, and let $k\geq1$ be larger than the number of its points. Let $\delta=\frac\varepsilon{4Kk}$, let $P$ be a partition of mesh less than $\delta$, and let $Q$ be the partition with the points of $P$ and of $P_0$. We obtain $Q$ from $P$ by adding at most $k$ points, one after the other. All intervals that occur have a length less than $\delta$. When an interval of length $\ell$ is divided into two intervals, the term $M\ell$ of the upper sum is replaced by $M'\ell'+M''\ell''$ with $\ell'+\ell''=\ell$. So the sum becomes smaller by $(M-M')\ell'+(M-M'')\ell''\leq2K\ell<2K\delta$. Hence
$$
U(f,P)\leq U(f,Q)+2Kk\delta\leq U(f,P_0)+\frac\varepsilon2<J'+\varepsilon .
$$
Since $L(f,P)=-U(-f,P)$, and since $-J$ is the upper integral of $-f$, the claim on the lower sums follows when we apply this to $-f$ and take the smaller of the two numbers $\delta$.

(2) Suppose that (a) holds. By (1) there is $\delta>0$ with $I-\varepsilon<L(f,P)\leq S(f,P,t)\leq U(f,P)<I+\varepsilon$ for all $P$ of mesh less than $\delta$. So (b) holds. Suppose that (b) holds. Let $P$ be a partition of mesh less than the $\delta$ that belongs to $\varepsilon=1$. If $f$ is not bounded, then it is not bounded on one of the intervals $[x_i,x_{i+1}]$. We keep the other points $t_j$ fixed and let $t_i$ vary. Then $|S(f,P,t)|$ takes arbitrarily large values, in contradiction to $|S(f,P,t)|<|I|+1$. So $f$ is bounded. Now let $\varepsilon>0$ be arbitrary, and let $P$ be a partition of mesh less than the corresponding $\delta$. The least upper bound of the numbers $S(f,P,t)$ for all choices of $t$ is $U(f,P)$, and their greatest lower bound is $L(f,P)$. So $I-\varepsilon\leq L(f,P)\leq U(f,P)\leq I+\varepsilon$. Hence the lower and the upper integral of $f$ lie between $I-\varepsilon$ and $I+\varepsilon$ for every $\varepsilon>0$. So both are equal to $I$.
:::

:::{prf:proposition} Rules for the Riemann integral
:label: prop-rules-for-the-riemann-integral

Let $f$ and $g$ be Riemann integrable functions on $[a,b]$.

1. For $s,t\in\mathbb{R}$ the function $sf+tg$ is Riemann integrable, and
$$
\int_a^b\bigl(sf(x)+tg(x)\bigr)\,dx=s\int_a^bf(x)\,dx+t\int_a^bg(x)\,dx .
$$
1. If $f\leq g$, then $\int_a^bf(x)\,dx\leq\int_a^bg(x)\,dx$. If $|f|\leq K$, then $\bigl|\int_a^bf(x)\,dx\bigr|\leq K(b-a)$.
1. Let $a<c<b$. A bounded function $h$ on $[a,b]$ is Riemann integrable if and only if its restrictions to $[a,c]$ and to $[c,b]$ are. In this case $\int_a^bh(x)\,dx=\int_a^ch(x)\,dx+\int_c^bh(x)\,dx$.
1. Let $m\leq f\leq M$, and let $\varphi\colon[m,M]\to\mathbb{R}$ be continuous. Then $\varphi\circ f$ is Riemann integrable. In particular $|f|$, $f^2$, and $fg$ are Riemann integrable, and $\bigl|\int_a^bf(x)\,dx\bigr|\leq\int_a^b|f(x)|\,dx$.
1. Let $f$ be continuous. Then there is $c\in[a,b]$ with $\int_a^bf(x)\,dx=f(c)(b-a)$. If $f\geq0$ and $f(x)>0$ for some $x$, then $\int_a^bf(x)\,dx>0$.

:::

:::{prf:proof}
(1) We have $S(sf+tg,P,t')=s\,S(f,P,t')+t\,S(g,P,t')$ for every partition $P$ and every choice $t'$ of points. By {prf:ref}`thm-riemann-sums` the sums on the right-hand side are close to the integrals of $f$ and $g$ if the mesh is small. So the sums on the left-hand side are close to $s\int_a^bf(x)\,dx+t\int_a^bg(x)\,dx$, and the claim follows from the same theorem.

(2) If $f\leq g$, then $L(f,P)\leq L(g,P)$ for every $P$. The second claim follows with the constant functions $K$ and $-K$.

(3) Let $P$ be a partition of $[a,b]$ that contains the point $c$. Its points in $[a,c]$ and in $[c,b]$ form partitions $P'$ and $P''$ of these intervals, and
$$
L(h,P)=L(h,P')+L(h,P''),\qquad U(h,P)=U(h,P')+U(h,P'').
$$
If $h$ is Riemann integrable on $[a,b]$ and $\varepsilon>0$, then there is a partition $P$ with $U(h,P)-L(h,P)<\varepsilon$, and by {prf:ref}`thm-riemann-integrability-criteria`(1) we can add the point $c$ to it. Since $U(h,P')-L(h,P')$ and $U(h,P'')-L(h,P'')$ are not negative, both are less than $\varepsilon$. Conversely, if $h$ is Riemann integrable on the two parts, then there are $P'$ and $P''$ for which these differences are less than $\frac\varepsilon2$, and together they form a partition $P$ with $U(h,P)-L(h,P)<\varepsilon$. In both cases $\int_a^bh(x)\,dx$ and $\int_a^ch(x)\,dx+\int_c^bh(x)\,dx$ lie between $L(h,P)$ and $U(h,P)$. So their difference is less than $\varepsilon$, for every $\varepsilon>0$.

(4) The function $\varphi$ is bounded and uniformly continuous. Let $\sigma>0$ and $\varepsilon>0$. There is $\eta>0$ with $|\varphi(y)-\varphi(z)|\leq\sigma$ for all $y,z\in[m,M]$ with $|y-z|\leq\eta$. By {prf:ref}`thm-riemann-integrability-criteria`(3) there is a partition for which the intervals with $M_i-m_i>\eta$ have a total length less than $\varepsilon$. On each of the other intervals any two values of $f$ differ by at most $\eta$. So any two values of $\varphi\circ f$ differ by at most $\sigma$ there, and the difference of their bounds is at most $\sigma$. By the same criterion $\varphi\circ f$ is Riemann integrable. This contains the cases $|f|$ and $f^2$. The function $fg=\frac14\bigl((f+g)^2-(f-g)^2\bigr)$ is Riemann integrable by (1). The inequality follows from $-|f|\leq f\leq|f|$ by (1) and (2).

(5) Let $m$ be the smallest and $M$ the largest value of $f$ on $[a,b]$. By (2) the number $\frac1{b-a}\int_a^bf(x)\,dx$ lies between $m$ and $M$. By the intermediate value theorem it is a value of $f$. Let $f\geq0$ and $f(x)>0$. By continuity there is an interval $[c,d]\subseteq[a,b]$ with $c<d$ on which $f\geq\frac12f(x)$. By (2) and (3) we have $\int_a^bf(y)\,dy\geq\int_c^df(y)\,dy\geq\frac12f(x)(d-c)>0$.
:::

With the conventions of {prf:ref}`def-riemann-integral` the formula in (3) holds for any three points $a$, $b$, and $c$ of an interval on which $h$ is Riemann integrable. A composition of two Riemann integrable functions is not always Riemann integrable ({prf:ref}`ex-limits-of-riemann-integrable-functions`). The mean value theorem in (5) has a version with a weight, {prf:ref}`thm-first-mean-value-theorem-for-integrals`.

:::{prf:theorem} Classes of Riemann integrable functions
:label: thm-classes-of-riemann-integrable-functions

Let $f\colon[a,b]\to\mathbb{R}$ be a bounded function.

1. If $f$ is increasing or decreasing, then $f$ is Riemann integrable. For the partition $P$ into $n$ equal parts $U(f,P)-L(f,P)=\frac{b-a}n|f(b)-f(a)|$.
1. If $f$ is continuous, then $f$ is Riemann integrable.
1. If $f$ is Riemann integrable on $[c,d]$ for all $c$ and $d$ with $a<c<d<b$, then $f$ is Riemann integrable on $[a,b]$.
1. If $f$ is continuous at all but finitely many points, then $f$ is Riemann integrable.
1. If $f$ is Riemann integrable and $g\colon[a,b]\to\mathbb{R}$ is equal to $f$ at all but finitely many points, then $g$ is Riemann integrable, and $\int_a^bg(x)\,dx=\int_a^bf(x)\,dx$.

:::

:::{prf:proof}
(1) If $f$ is increasing, then $m_i=f(x_i)$ and $M_i=f(x_{i+1})$. So $U(f,P)-L(f,P)=\frac{b-a}n\sum_{i=0}^{n-1}\bigl(f(x_{i+1})-f(x_i)\bigr)=\frac{b-a}n\bigl(f(b)-f(a)\bigr)$. This tends to $0$ as $n\to\infty$. If $f$ is decreasing, we apply this to $-f$.

(2) The function $f$ is uniformly continuous. For $\sigma>0$ there is $\delta>0$ with $|f(x)-f(y)|\leq\sigma$ for all $x,y\in[a,b]$ with $|x-y|\leq\delta$. For a partition of mesh at most $\delta$ we have $M_i-m_i\leq\sigma$ for all $i$. So the criterion of {prf:ref}`thm-riemann-integrability-criteria`(3) is satisfied.

(3) Let $K>0$ with $|f|\leq K$, and let $\varepsilon>0$. Let $0<\eta<\frac{b-a}2$ with $8K\eta<\varepsilon$, and let $c=a+\eta$ and $d=b-\eta$. There is a partition $P'$ of $[c,d]$ with $U(f,P')-L(f,P')<\frac\varepsilon2$. With the points $a$ and $b$ it becomes a partition $P$ of $[a,b]$. The two new intervals contribute at most $2K\eta$ each to $U(f,P)-L(f,P)$. So this difference is less than $4K\eta+\frac\varepsilon2<\varepsilon$.

(4) The exceptional points divide $[a,b]$ into finitely many intervals $[c,d]$, and $f$ is continuous at every point of $(c,d)$. By (2) and (3) it is Riemann integrable on $[c,d]$, and the claim follows from {prf:ref}`prop-rules-for-the-riemann-integral`(3).

(5) The function $h=g-f$ is $0$ at all but finitely many points. So it is bounded, and it is continuous at all but finitely many points. By (4) it is Riemann integrable. Every interval of a partition contains points at which $h$ is $0$. So for every partition there is a Riemann sum of $h$ with the value $0$, and $\int_a^bh(x)\,dx=0$ by {prf:ref}`thm-riemann-sums`. The claim follows from {prf:ref}`prop-rules-for-the-riemann-integral`(1).
:::

By (1) and the rules, every difference of two increasing functions is Riemann integrable. These are the functions of bounded variation of [](#sec-functions-of-bounded-variation).

:::{prf:theorem} Fundamental theorem of calculus
:label: thm-fundamental-theorem-riemann

Let $f\colon[a,b]\to\mathbb{R}$ be Riemann integrable.

1. Let $F(x)=\int_a^xf(t)\,dt$ for $x\in[a,b]$. If $|f|\leq K$, then $|F(x)-F(y)|\leq K|x-y|$ for all $x,y\in[a,b]$. If $f$ is continuous at the point $x$, then $F$ is differentiable at $x$, and $F'(x)=f(x)$. In particular every continuous function on $[a,b]$ is the derivative of a function.
1. Let $G\colon[a,b]\to\mathbb{R}$ be a continuous function such that $G'(x)=f(x)$ for all but finitely many $x\in[a,b]$. Then
$$
\int_a^bf(x)\,dx=G(b)-G(a).
$$

:::

:::{prf:proof}
(1) For $x<y$ we have $F(y)-F(x)=\int_x^yf(t)\,dt$ by {prf:ref}`prop-rules-for-the-riemann-integral`(3), and the first claim follows from (2) there. Let $f$ be continuous at $x$, and let $\varepsilon>0$. There is $\delta>0$ with $|f(t)-f(x)|\leq\varepsilon$ for all $t\in[a,b]$ with $|t-x|<\delta$. Let $y\in[a,b]$ with $0<|y-x|<\delta$. Since $\int_x^yf(x)\,dt=(y-x)f(x)$, we have
$$
\Bigl|\frac{F(y)-F(x)}{y-x}-f(x)\Bigr|=\frac1{|y-x|}\Bigl|\int_x^y\bigl(f(t)-f(x)\bigr)\,dt\Bigr|\leq\varepsilon .
$$
So $F'(x)=f(x)$. A continuous function is Riemann integrable by {prf:ref}`thm-classes-of-riemann-integrable-functions`(2).

(2) Let $\varepsilon>0$. There is a partition $P$ with $U(f,P)-L(f,P)<\varepsilon$, and by {prf:ref}`thm-riemann-integrability-criteria`(1) we can add the finitely many exceptional points to it. By the mean value theorem ({prf:ref}`thm-mean-value`) there is $t_i\in(x_i,x_{i+1})$ with $G(x_{i+1})-G(x_i)=f(t_i)(x_{i+1}-x_i)$. The sum of these equations is $G(b)-G(a)=S(f,P,t)$. So $G(b)-G(a)$ and $\int_a^bf(x)\,dx$ lie between $L(f,P)$ and $U(f,P)$, and they differ by less than $\varepsilon$.
:::

A function $G$ with $G'=f$ is an *antiderivative* of $f$. In (2) it is part of the assumption that $f$ is Riemann integrable. {prf:ref}`ex-bounded-derivative-not-riemann-integrable` is a bounded derivative without this property. For the Lebesgue integral the corresponding results are {prf:ref}`thm-first-fundamental-theorem-of-calculus` and {prf:ref}`thm-second-fundamental-theorem-of-calculus`.

:::{prf:corollary} Integration by parts and substitution
:label: cor-parts-and-substitution-riemann

1. Let $u$ and $v$ be continuously differentiable functions on $[a,b]$. Then
$$
\int_a^bu(x)v'(x)\,dx=u(b)v(b)-u(a)v(a)-\int_a^bu'(x)v(x)\,dx .
$$
1. Let $\varphi\colon[a,b]\to\mathbb{R}$ be continuously differentiable, and let $g$ be a continuous function on the interval $\varphi([a,b])$. Then
$$
\int_a^bg(\varphi(x))\varphi'(x)\,dx=\int_{\varphi(a)}^{\varphi(b)}g(y)\,dy .
$$

:::

:::{prf:proof}
(1) The function $uv$ has the continuous derivative $u'v+uv'$. By {prf:ref}`thm-fundamental-theorem-riemann`(2) the integral of this derivative is $u(b)v(b)-u(a)v(a)$, and the claim follows from the linearity of the integral.

(2) By {prf:ref}`cor-images-of-intervals` the set $\varphi([a,b])$ is a closed bounded interval $[c,d]$. If $c=d$, then $\varphi$ is constant, and both sides are $0$. Let $c<d$ and $G(y)=\int_c^yg(s)\,ds$ for $y\in[c,d]$. By {prf:ref}`thm-fundamental-theorem-riemann`(1) we have $G'=g$. So $G\circ\varphi$ has the continuous derivative $(g\circ\varphi)\varphi'$. By {prf:ref}`thm-fundamental-theorem-riemann`(2) the left-hand side is $G(\varphi(b))-G(\varphi(a))$, and by the additivity of the integral so is the right-hand side.
:::

In (2) the function $\varphi$ need not be injective. {prf:ref}`thm-integration-by-parts-on-an-interval` and {prf:ref}`thm-substitution-rule-for-integrals` are versions of both rules for the Lebesgue integral with weaker assumptions.

:::{prf:example} Integrals computed by antiderivatives
:label: ex-integrals-by-antiderivatives

1. Let $0<a<b$ and $p\neq-1$. The function $\frac{x^{p+1}}{p+1}$ has the derivative $x^p$. So $\int_a^bx^p\,dx=\frac{b^{p+1}-a^{p+1}}{p+1}$. In the same way $\int_0^\pi\sin x\,dx=-\cos\pi+\cos0=2$ and $\int_0^1\frac{dx}{1+x^2}=\arctan1=\frac\pi4$.
1. Let $b>0$. Integration by parts with $u(x)=\log x$ and $v(x)=x$ gives
$$
\int_1^b\log x\,dx=b\log b-\int_1^b\frac1x\cdot x\,dx=b\log b-b+1 .
$$
1. The graph of $\sqrt{1-x^2}$ on $[-1,1]$ is the upper half of the circle of radius $1$. We put $g(y)=\sqrt{1-y^2}$ and $\varphi(t)=\sin t$ on $\bigl[-\frac\pi2,\frac\pi2\bigr]$. There $\cos t\geq0$, so $g(\sin t)=\cos t$. By the substitution rule and the formula $\cos^2t=\frac{1+\cos2t}2$ of {prf:ref}`prop-trigonometric-formulas`,
$$
\begin{aligned}
\int_{-1}^1\sqrt{1-y^2}\,dy&=\int_{-\pi/2}^{\pi/2}\cos^2t\,dt=\int_{-\pi/2}^{\pi/2}\frac{1+\cos2t}2\,dt\\
&=\frac\pi2+\frac{\sin\pi-\sin(-\pi)}4=\frac\pi2 .
\end{aligned}
$$
   So the area of the half disc is $\frac\pi2$.

:::

:::{prf:example} Limits of sums
:label: ex-limits-of-sums-as-integrals

Let $f$ be Riemann integrable on $[0,1]$. The sums $\frac1n\sum_{i=0}^{n-1}f\bigl(\frac in\bigr)$ and $\frac1n\sum_{i=1}^nf\bigl(\frac in\bigr)$ are Riemann sums for the partition into $n$ equal parts. By {prf:ref}`thm-riemann-sums` they tend to $\int_0^1f(x)\,dx$.

1. For $f(x)=\frac1{1+x}$ we obtain
$$
\frac1n+\frac1{n+1}+\cdots+\frac1{2n-1}\to\int_0^1\frac{dx}{1+x}=\log2 .
$$
   Since $f$ is decreasing, this sum is an upper sum, and by {prf:ref}`thm-classes-of-riemann-integrable-functions`(1) the difference between it and $\log2$ is at most $\frac1{2n}$. For $n=10$ the sum is $0.7187\ldots$, and $\log2=0.6931\ldots$.
1. For $p\geq0$ we have $\frac{1^p+2^p+\cdots+n^p}{n^{p+1}}\to\frac1{p+1}$. Here $f(x)=x^p$ for $x>0$, and $f(0)=0$. The integral is the value $\frac1{p+1}$ of $\frac{x^{p+1}}{p+1}$ at $1$ minus its value $0$ at $0$, by {prf:ref}`thm-fundamental-theorem-riemann`(2) with the exceptional point $0$.
1. We have $\sum_{i=1}^n\frac n{n^2+i^2}=\frac1n\sum_{i=1}^n\frac1{1+(i/n)^2}\to\frac\pi4$.

:::

:::{prf:theorem} Uniform limits
:label: thm-uniform-limits-riemann-integral

Let $f_0,f_1,\ldots$ be Riemann integrable functions on $[a,b]$ that converge uniformly to a function $f$. Then $f$ is Riemann integrable, and
$$
\int_a^bf_n(x)\,dx\to\int_a^bf(x)\,dx\qquad\text{as }n\to\infty .
$$
:::

:::{prf:proof}
Let $\varepsilon>0$. By assumption there is $N$ with $|f_n(x)-f(x)|\leq\varepsilon$ for all $n\geq N$ and $x\in[a,b]$. So $f$ is bounded. Let $P$ be a partition with $U(f_N,P)-L(f_N,P)<\varepsilon$. Since $f_N-\varepsilon\leq f\leq f_N+\varepsilon$, we have
$$
L(f_N,P)-\varepsilon(b-a)\leq L(f,P)\leq U(f,P)\leq U(f_N,P)+\varepsilon(b-a),
$$
and so $U(f,P)-L(f,P)<\varepsilon+2\varepsilon(b-a)$. By {prf:ref}`thm-riemann-integrability-criteria`(2) the function $f$ is Riemann integrable. For $n\geq N$ we have $\bigl|\int_a^bf_n(x)\,dx-\int_a^bf(x)\,dx\bigr|\leq\varepsilon(b-a)$ by {prf:ref}`prop-rules-for-the-riemann-integral`.
:::

In particular, a series of Riemann integrable functions that converges uniformly on $[a,b]$ can be integrated term by term.

:::{prf:example} Limits and compositions of integrable functions
:label: ex-limits-of-riemann-integrable-functions

1. Let $T$ be the function of {prf:ref}`ex-thomae-function` on $[0,1]$, with $T(x)=0$ for irrational $x$ and $T\bigl(\frac pq\bigr)=\frac1q$ for coprime integers $p$ and $q\geq1$. Let $T_n(x)=T(x)$ if $T(x)\geq\frac1n$, and $T_n(x)=0$ otherwise. Only finitely many fractions in $[0,1]$ have a denominator of at most $n$. So $T_n$ is $0$ at all but finitely many points, and its integral is $0$. Since $|T_n-T|\leq\frac1n$, the functions $T_n$ converge uniformly to $T$. So $T$ is Riemann integrable with $\int_0^1T(x)\,dx=0$, although it is not continuous at any rational number.
1. For $x\in\mathbb{R}$ let $(x)$ be the difference between $x$ and the nearest integer, and let $(x)=0$ if $x$ lies in the middle between two integers. The function
$$
R(x)=\sum_{n=1}^\infty\frac{(nx)}{n^2}
$$
   is Riemann integrable on $[0,1]$. Indeed, $|(nx)|\leq\frac12$, and $\sum_{n=1}^\infty\frac1{n^2}$ converges. So the series converges uniformly, and every term has only finitely many discontinuities in $[0,1]$. Let $x_0=\frac p{2m}$ with $m\geq1$ and an odd integer $p$ that is coprime to $m$. The function $(x)$ has one-sided limits at all points. Its right limit is smaller than its left limit by $1$ at the points in the middle between two integers, and the two limits are equal at the other points. By uniform convergence we can take the one-sided limits term by term ({prf:ref}`thm-uniform-limits`(3)). The term for $n=m$ contributes $-\frac1{m^2}$ to $R(x_0+)-R(x_0-)$, and no term has a positive contribution. So $R$ is not continuous at $x_0$. Every interval with more than one point contains points of this form.
1. Let $g(0)=0$ and $g(y)=1$ for $0<y\leq1$. Then $T$ and $g$ are Riemann integrable, but $g\circ T$ has the value $1$ at the rational and $0$ at the irrational numbers. It is not Riemann integrable.
1. Let $r_0,r_1,\ldots$ be all the rational numbers in $[0,1]$, each of them once. Let $D_n(x)=1$ for $x\in\{r_0,\ldots,r_{n-1}\}$, and $D_n(x)=0$ otherwise. Then $\int_0^1D_n(x)\,dx=0$, and $D_0\leq D_1\leq\cdots$. The limit of this sequence at every point is a function that is not Riemann integrable.
1. For $n\geq1$ let $f_n(x)=n$ for $0<x<\frac1n$, and $f_n(x)=0$ otherwise. Then $f_n(x)\to0$ for every $x\in[0,1]$, but $\int_0^1f_n(x)\,dx=1$ for every $n$.

:::

Items (4) and (5) show that convergence at every point is not enough in {prf:ref}`thm-uniform-limits-riemann-integral`. For the Lebesgue integral the situation in (4) is no problem, by {prf:ref}`thm-integral-monotone-convergence`. The situation in (5) is excluded by the assumption of {prf:ref}`thm-dominated-convergence`.

A set $N\subseteq\mathbb{R}$ is *negligible* if for every $\varepsilon>0$ there is a sequence of open intervals that cover $N$ and whose lengths have a sum less than $\varepsilon$. These are the sets that are negligible for Lebesgue measure $\lambda$ in the sense of {prf:ref}`def-almost-everywhere`. Indeed, if $N$ has this property, then for every $k\geq1$ it is contained in an open set $U_k$ with $\lambda(U_k)<\frac1k$, and $\bigcap_kU_k$ is a null set. Conversely, a null set is contained in open sets of arbitrarily small measure ({prf:ref}`thm-regularity-metrizable`), and every open subset of $\mathbb{R}$ is the union of a sequence of disjoint open intervals.

:::{prf:theorem} Lebesgue's criterion
:label: thm-lebesgue-criterion-riemann

A bounded function $f\colon[a,b]\to\mathbb{R}$ is Riemann integrable if and only if the set of the points of $[a,b]$ at which $f$ is not continuous is negligible.
:::

:::{prf:proof}
For $\sigma>0$ let $D_\sigma$ be the set of all $x\in[a,b]$ with the following property: for every $\delta>0$ there are $y,z\in[a,b]$ with $|y-x|<\delta$, $|z-x|<\delta$, and $|f(y)-f(z)|>\sigma$. If $f$ is continuous at $x$, then $x$ belongs to no set $D_\sigma$. If $f$ is not continuous at $x$, then there is $\sigma>0$ such that for every $\delta>0$ there is $y$ with $|y-x|<\delta$ and $|f(y)-f(x)|>\sigma$, and $x\in D_\sigma$. So the set $D$ of the discontinuities of $f$ is the union of the sets $D_{1/k}$ with $k\geq1$.

Let $f$ be Riemann integrable, and let $\sigma>0$ and $\varepsilon>0$. By {prf:ref}`thm-riemann-integrability-criteria`(3) there is a partition for which the intervals $[x_i,x_{i+1}]$ with $M_i-m_i>\sigma$ have a total length less than $\varepsilon$. A point of $D_\sigma$ that lies in an open interval $(x_i,x_{i+1})$ forces $M_i-m_i>\sigma$. So $D_\sigma$ is covered by finitely many open intervals of total length less than $\varepsilon$ and by the finitely many points $x_i$. These points can be covered by further open intervals of arbitrarily small total length. Hence $D_\sigma$ is negligible. To cover $D$ we cover $D_{1/k}$ by intervals with a total length less than $2^{-k}\varepsilon$, for every $k\geq1$. So $D$ is negligible.

Conversely, let $D$ be negligible, and let $\sigma>0$ and $\varepsilon>0$. Let $I_1,I_2,\ldots$ be open intervals that cover $D$ and have a total length less than $\varepsilon$. For every $x\in[a,b]\setminus D$ there is a bounded open interval $J_x$ with $x\in J_x$ such that $|f(y)-f(z)|\leq\sigma$ for all $y$ and $z$ in $[a,b]$ that belong to the closure of $J_x$. By {prf:ref}`thm-heine-borel` the interval $[a,b]$ is compact. So it is covered by finitely many of the intervals $I_k$ and $J_x$. Let $P$ be the partition that consists of $a$, $b$, and all end points of these finitely many intervals that lie in $(a,b)$. An interval $(x_i,x_{i+1})$ of $P$ contains none of these end points, and its midpoint lies in one of the covering intervals. So $(x_i,x_{i+1})$ is contained in this covering interval. If it is contained in some $J_x$, then $[x_i,x_{i+1}]$ is contained in the closure of $J_x$, and $M_i-m_i\leq\sigma$. The other intervals $(x_i,x_{i+1})$ are contained in intervals $I_k$. They are disjoint, so those in the same $I_k$ have a total length of at most the length of $I_k$, and all of them together have a total length less than $\varepsilon$. By {prf:ref}`thm-riemann-integrability-criteria`(3) the function $f$ is Riemann integrable.
:::

:::{prf:theorem} Comparison with the Lebesgue integral
:label: thm-riemann-and-lebesgue-integral

Let $f\colon[a,b]\to\mathbb{R}$ be Riemann integrable. Then $f$ is equal almost everywhere to a bounded Borel measurable function. So $f$ is integrable with respect to Lebesgue measure $\lambda$, and
$$
\int_{[a,b]}f\,d\lambda=\int_a^bf(x)\,dx .
$$
:::

:::{prf:proof}
Let $|f|\leq K$, and for $n\geq1$ let $P_n$ be a partition with $U(f,P_n)-L(f,P_n)<\frac1n$. We define $l_n(x)=m_i$ and $u_n(x)=M_i$ for $x\in(x_i,x_{i+1})$, and $l_n(x)=-K$ and $u_n(x)=K$ at the points $x$ of $P_n$. These functions have finitely many values, each on a finite union of intervals. So they are Borel measurable, $l_n\leq f\leq u_n$, and $\int_{[a,b]}l_n\,d\lambda=L(f,P_n)$ and $\int_{[a,b]}u_n\,d\lambda=U(f,P_n)$. Let $l=\sup_nl_n$ and $u=\inf_nu_n$. These are Borel measurable functions with $l_n\leq l\leq f\leq u\leq u_n$ for every $n$. Hence
$$
0\leq\int_{[a,b]}(u-l)\,d\lambda\leq U(f,P_n)-L(f,P_n)<\frac1n\qquad\text{for every }n\geq1 .
$$
So $\int_{[a,b]}(u-l)\,d\lambda=0$, and $u=l$ almost everywhere by {prf:ref}`prop-markov-inequality`(2). Since $l\leq f\leq u$, we have $f=l$ almost everywhere. So $f$ is integrable, and its integral is $\int_{[a,b]}l\,d\lambda$. This number and $\int_a^bf(x)\,dx$ lie between $L(f,P_n)$ and $U(f,P_n)$ for every $n$. So they are equal.
:::

The converse does not hold. The function in {prf:ref}`ex-riemann-integral-examples`(4) is not Riemann integrable. It is $0$ outside a countable set, so it is integrable with respect to Lebesgue measure, and its integral is $0$. The improper integrals of [](#sec-improper-integrals) are not always Lebesgue integrals. By {prf:ref}`prop-absolutely-convergent-improper-integrals` they are Lebesgue integrals exactly when they converge absolutely.

:::{prf:example} A bounded derivative that is not Riemann integrable
:label: ex-bounded-derivative-not-riemann-integrable

We construct a function $F$ on $[0,1]$ that is differentiable at every point and has a bounded derivative $F'$, such that $F'$ is not Riemann integrable.

Let $r_0,r_1,\ldots$ be all the rational numbers in $(0,1)$, each of them once. Let $V$ be the set of all $x\in(0,1)$ with $|x-r_k|<2^{-k-3}$ for some $k$. This is an open set, and $\lambda(V)\leq\sum_{k=0}^\infty2^{-k-2}=\frac12$. Let $C=[0,1]\setminus V$, so that $\lambda(C)\geq\frac12$. The open set $V$ is the union of disjoint open intervals $(p,q)$ whose end points belong to $C$. We put $F(x)=0$ for $x\in C$, and
$$
F(x)=s^2\sin\frac1s\qquad\text{with}\qquad s=\frac{(x-p)(q-x)}{q-p}
$$
if $x$ lies in the interval $(p,q)$ of $V$. Here $0<s\leq x-p$ and $0<s\leq q-x$.

Let $c\in C$. If $x$ lies in the interval $(p,q)$ of $V$, then $c$ does not, and so $|x-c|\geq\min\{x-p,q-x\}\geq s$. Hence $|F(x)-F(c)|\leq|x-c|^2$ for all $x\in[0,1]$, and $F'(c)=0$. For $x\in(p,q)$ we have $\frac{ds}{dx}=\frac{p+q-2x}{q-p}$ and
$$
F'(x)=\frac{p+q-2x}{q-p}\Bigl(2s\sin\frac1s-\cos\frac1s\Bigr).
$$
The first factor lies between $-1$ and $1$, and $s\leq\frac{q-p}4\leq\frac14$. So $|F'|\leq\frac32$ on $[0,1]$.

If $x$ tends to $p$ or to $q$ in $(p,q)$, then $s$ tends to $0$ and takes all small positive values, $2s\sin\frac1s$ tends to $0$, and the absolute value of the first factor tends to $1$. So near $p$ and near $q$ there are points of $(p,q)$ with $F'(x)>\frac12$ and points with $F'(x)<-\frac12$. Now let $J\subseteq[0,1]$ be an interval that is open in $[0,1]$ and contains a point $c$ of $C$. It contains a rational number in $(0,1)$, and this number lies in one of the intervals $(p,q)$. Since $c$ does not lie in $(p,q)$, one of the points $p$ and $q$ belongs to $J$. So $F'$ has values larger than $\frac12$ and values smaller than $-\frac12$ in $J$.

Let $P$ be a partition of $[0,1]$. For the intervals $(x_i,x_{i+1})$ that contain a point of $C$ we have $M_i-m_i\geq1$. These intervals and the finitely many points of $P$ cover $C$. So their total length is at least $\lambda(C)\geq\frac12$, and $U(F',P)-L(F',P)\geq\frac12$. So $F'$ is not Riemann integrable.

The function $F'$ is bounded, and it is Borel measurable, because it is a limit of difference quotients of a continuous function. So it is integrable with respect to Lebesgue measure. By {prf:ref}`thm-second-fundamental-theorem-of-calculus` its Lebesgue integral from $0$ to $x$ is $F(x)$ for every $x\in[0,1]$.
:::

An unbounded derivative does not always have a Lebesgue integral ({prf:ref}`ex-derivative-that-is-not-integrable`).

% history

Riemann's paper on trigonometric series, which was written in 1854 and printed in 1868, defines
the integral of a function as the limit of the sums $S(f,P,t)$, if this limit exists, and extends
the definition by a limit to functions that are unbounded near a single point (§4 of
{cite}`Riemann1868Trigonometric`). It then asks for which functions the limit exists. The answer
is the condition of {prf:ref}`thm-riemann-integrability-criteria`(3), for all partitions of small
mesh (§5 of {cite}`Riemann1868Trigonometric`). The series $R$ of
{prf:ref}`ex-limits-of-riemann-integrable-functions` is the example there of an integrable
function with discontinuities in every interval (§6 of {cite}`Riemann1868Trigonometric`).

Two publications of 1875 present the theory with upper and lower sums. Thomae shows that these
sums have limits that do not depend on the partitions, and he treats continuous functions,
functions with isolated discontinuities, and Riemann's condition (§§17–19, pp. 11–14 of
{cite}`Thomae1875`). His examples include the function $T$ and Riemann's series (§20, pp. 14–15 of
{cite}`Thomae1875`). Darboux proves that the sums have limits for every bounded function as the
lengths of the intervals tend to zero (Part II, pp. 65–70 of {cite}`Darboux1875`). The continuity
of the integral as a function of its upper limit and its derivative at the points of continuity are
on the pages that follow (Part IV, pp. 75–76 of {cite}`Darboux1875`). Later parts of the memoir
contain the theorem on uniformly convergent series (Theorem V, pp. 82–83 of {cite}`Darboux1875`)
and the integral of an integrable derivative (Part IX, pp. 111–112 of {cite}`Darboux1875`).

Most textbooks follow the presentation with upper and lower bounds, as Hardy does for continuous
functions (§156 of {cite}`Hardy1921`), and as Abbott (§7.2 of {cite}`Abbott2015`), Beals
(Proposition 8.16 of {cite}`Beals2004`), and Knapp (Lemma 1.25 of {cite}`Knapp2016c`) do for
bounded functions. Rudin's chapter on the integral treats at the same time the integral with
respect to an increasing function (Definition 6.2 of {cite}`Rudin1976`). In the memoir of 1910
Lebesgue notes that the functions that are integrable in the sense of Riemann are also integrable
in his sense, and that the two definitions never disagree (no. 15, p. 377 of
{cite}`Lebesgue1910`). Apostol's book gives a proof of Lebesgue's criterion without measure
theory, by the oscillation of the function at a point (Theorem 7.48 of {cite}`Apostol1974`). The
construction of a bounded derivative that is not Riemann integrable is described by Abbott for a
Cantor set of positive measure (§7.6 of {cite}`Abbott2015`). The example of this page uses the
complement of small intervals around the rational numbers.

% formalisation-note

Most links to Mathlib point to the files `Basic.lean` and `Integrability.lean` of the folder `Analysis/BoxIntegral`, by Yury Kudryashov. These files treat integrals over boxes in $\mathbb{R}^n$ as limits of sums over tagged partitions. The Riemann integral is one case of this definition, and the value `Riemann` of a parameter selects it. The integral of a function on an interval of the line is derived from it in the file `RiemannStieltjes.lean` of the folder `Archive` in the repository of Mathlib, by Steven Creech, Jaume de Dios, Bogdan Georgiev, Harald Helfgott, Ayush Khaitan, and Terence Tao. Other links point to theorems on the Lebesgue integral over intervals, with which the Riemann integral agrees by {prf:ref}`thm-riemann-and-lebesgue-integral`. The folder `Analysis/BoxIntegral` of Tau Ceti treats the Henstock–Kurzweil integral, which is another case of the same definition and extends the Riemann integral. Upper and lower sums and the necessity of Lebesgue's condition were not found in Mathlib or in Tau Ceti.
