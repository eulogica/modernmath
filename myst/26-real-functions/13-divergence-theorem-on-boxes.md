(sec-divergence-theorem-on-boxes)=
# The divergence theorem on boxes

The divergence theorem says that the integral of the divergence of a vector field over a region is the flux of the field through the
boundary of the region. For a box in $\mathbb{R}^n$ it is the version in several variables of the formula $\int_a^bf'(x)\,dx=f(b)-f(a)$.
If the partial derivatives are continuous, then it follows from this formula and from Fubini's theorem. The theorem on this page needs
much less: the field has to be continuous, and differentiable in the interior outside a countable set, and only the divergence has to be
integrable, not the partial derivatives. This is the form that contains Goursat's theorem on holomorphic functions, where no continuity of
the derivative is assumed.

This page contains, as its main results, the divergence theorem on boxes ({prf:ref}`thm-divergence-theorem-on-boxes`), and its cases in
the plane, Green's theorem for rectangles ({prf:ref}`cor-green-theorem-for-rectangles`) and its complex form
({prf:ref}`cor-complex-form-of-green-theorem`).

It also contains the subdivision of a box into small boxes with marked points ({prf:ref}`lem-tagged-subdivisions-of-boxes`); the
definition of the flux of a vector field through the boundary of a box ({prf:ref}`def-flux-through-the-boundary-of-a-box`) and its
rules ({prf:ref}`lem-rules-for-the-flux`); and an example of a field with an integrable divergence and partial derivatives that are not
integrable ({prf:ref}`ex-divergence-without-integrable-partial-derivatives`).

**Conventions.** On this page $n\geq1$, and $E$ is a real Banach space. Integrals of functions with values in $E$ are Bochner
integrals ({prf:ref}`def-bochner-integral`) for the Lebesgue measures $\lambda_k$ on $\mathbb{R}^k$, where $\lambda_0$ is the
measure of mass $1$ on the one point of $\mathbb{R}^0$. A *box* in $\mathbb{R}^n$ is a set $Q=\prod_{i=1}^n[a_i,b_i]$ with real
numbers $a_i<b_i$. Its interior is $\prod_{i=1}^n(a_i,b_i)$, and its diameter $\operatorname{diam}Q$ is taken in the norm
$|x|=\max_i|x_i|$. A box $P$ is *similar* to $Q$ if $P=v+tQ$ for a vector $v$ and a number $t>0$. A *subdivision* of $Q$ is a
finite set of boxes with the union $Q$ whose interiors are pairwise disjoint. For maps between open subsets of normed spaces see
{prf:ref}`def-differentiability-normed-spaces`.

(sec-dtb-subdivisions)=
## Subdivisions and the flux

:::{prf:lemma} Tagged subdivisions of a box
:label: lem-tagged-subdivisions-of-boxes

Let $Q$ be a box in $\mathbb{R}^n$, and let $\delta\colon Q\to(0,\infty)$ be a function.

1. There are a subdivision $\{P_1,\dots,P_m\}$ of $Q$ into boxes that are similar to $Q$, and points $x_j\in P_j$ with
   $\operatorname{diam}P_j<\delta(x_j)$ for all $j$.
1. For every subdivision of $Q$, a point of $\mathbb{R}^n$ belongs to at most $2^n$ of the boxes.
:::

:::{prf:proof}
(1) Suppose that this is not true for $Q_0=Q$. The hyperplanes through the centre of $Q_0$ that are parallel to the faces divide $Q_0$
into $2^n$ boxes whose sides are half as long. If all of them had a subdivision as in (1), then the union of these subdivisions would be
such a subdivision of $Q_0$. So there is one of them, $Q_1$, without such a subdivision. In this way we obtain boxes
$Q_0\supseteq Q_1\supseteq\cdots$ without such subdivisions, where $Q_k$ is similar to $Q$ and
$\operatorname{diam}Q_k=2^{-k}\operatorname{diam}Q$. Since they are compact, there is a point $x$ that belongs to all of them. For large
$k$ we have $\operatorname{diam}Q_k<\delta(x)$. So the set $\{Q_k\}$ with the point $x\in Q_k$ is a subdivision as in (1) of $Q_k$, and
this is a contradiction.

(2) Let $x$ be a point of the box $P=\prod_i[c_i,d_i]$. Let $\sigma_i=1$ if $x_i<d_i$, and $\sigma_i=-1$ if $x_i=d_i$. In the second case
we have $c_i<x_i$. So for small $\eta>0$ the interior of $P$ contains all points $y$ with $0<\sigma_i(y_i-x_i)<\eta$ for all $i$. Hence
two boxes that contain $x$ and have the same signs $\sigma_1,\dots,\sigma_n$ have interiors that intersect. There are $2^n$ choices of the
signs.
:::

:::{prf:definition} Flux through the boundary of a box
:label: def-flux-through-the-boundary-of-a-box

Let $Q=\prod_{i=1}^n[a_i,b_i]$ be a box, let $1\leq i\leq n$, and let $Q_i=\prod_{j\neq i}[a_j,b_j]$, which is a subset of
$\mathbb{R}^{n-1}$. For $y\in Q_i$ and $t\in[a_i,b_i]$ let $(y,t)_i$ be the point of $Q$ with the $i$-th coordinate $t$ and the other
coordinates $y$. Let $f=(f_1,\dots,f_n)$ be a continuous map from $Q$ to $E^n$. Its *flux* through the boundary of $Q$ is

$$
\Phi_f(Q)=\sum_{i=1}^n\Big(\int_{Q_i}f_i((y,b_i)_i)\,dy-\int_{Q_i}f_i((y,a_i)_i)\,dy\Big).
$$

If $f$ is differentiable at an interior point $x$ of $Q$, then the *divergence* of $f$ at $x$ is
$\operatorname{div}f(x)=\sum_{i=1}^n\frac{\partial f_i}{\partial x_i}(x)$.
:::

For $E=\mathbb{R}$ the flux is the integral of the inner product of $f$ with the outer unit normal vector over the boundary of $Q$. For
$n=1$ it is $f(b_1)-f(a_1)$.

:::{prf:lemma} Rules for the flux
:label: lem-rules-for-the-flux

Let $Q=\prod_{i=1}^n[a_i,b_i]$ be a box, and let $f\colon Q\to E^n$ be continuous.

1. The flux $\Phi_f(Q)$ is linear in $f$, and $\ell(\Phi_f(Q))=\Phi_{(\ell\circ f_1,\dots,\ell\circ f_n)}(Q)$ for every bounded linear
   functional $\ell$ on $E$.
1. If $\|f_i(x)\|\leq C$ for all $i$ and all $x\in Q$, then $\|\Phi_f(Q)\|\leq2C\sum_{i=1}^n\frac{\lambda_n(Q)}{b_i-a_i}$.
1. If $f(x)=v+Ax$ for a vector $v\in E^n$ and a linear map $A\colon\mathbb{R}^n\to E^n$, then
   $\Phi_f(Q)=\lambda_n(Q)\operatorname{div}f$, where the divergence of $f$ is constant.
1. For every subdivision $\{P_1,\dots,P_m\}$ of $Q$ we have $\Phi_f(Q)=\sum_{j=1}^m\Phi_f(P_j)$.
:::

:::{prf:proof}
(1) follows from the linearity of the integral and from {prf:ref}`prop-bochner-integral-properties`(1), and (2) follows from
$\lambda_{n-1}(Q_i)=\frac{\lambda_n(Q)}{b_i-a_i}$.

(3) The difference $f_i((y,b_i)_i)-f_i((y,a_i)_i)$ is $(b_i-a_i)\frac{\partial f_i}{\partial x_i}$ for every $y\in Q_i$. So the $i$-th
term of the sum is $\lambda_{n-1}(Q_i)(b_i-a_i)\frac{\partial f_i}{\partial x_i}=\lambda_n(Q)\frac{\partial f_i}{\partial x_i}$.

(4) First let $Q$ be divided into two boxes $P$ and $P'$ by the hyperplane $x_k=c$ with $a_k<c<b_k$. For $i\neq k$ the set $Q_i$ is
divided into $P_i$ and $P'_i$, which meet in a null set, and the $i$-th terms of $\Phi_f(P)$ and $\Phi_f(P')$ add up to the $i$-th term of
$\Phi_f(Q)$. For $i=k$ the integrals over the common face $x_k=c$ cancel, and the other two give the $k$-th term of $\Phi_f(Q)$. So the
claim holds for these subdivisions, and by induction for all subdivisions that arise by dividing the intervals $[a_i,b_i]$ into finitely
many intervals and taking all products. Now let $\{P_1,\dots,P_m\}$ be any subdivision. Divide every interval $[a_i,b_i]$ at the end
points of the $i$-th sides of all boxes $P_j$. The boxes $R$ of the resulting subdivision of $Q$ that are contained in $P_j$ form a
subdivision of $P_j$ of the same kind, and every $R$ is contained in exactly one $P_j$. So $\Phi_f(Q)=\sum_R\Phi_f(R)=\sum_j\Phi_f(P_j)$.
:::

(sec-dtb-theorem)=
## The divergence theorem

:::{prf:theorem} Divergence theorem on boxes
:label: thm-divergence-theorem-on-boxes

Let $Q$ be a box in $\mathbb{R}^n$, and let $f\colon Q\to E^n$ be a continuous map. Suppose that there is a countable set $N$ such that
$f$ is differentiable at every point of the interior of $Q$ outside $N$. If the function $\operatorname{div}f$, which is defined almost
everywhere on $Q$, is integrable, then

$$
\int_Q\operatorname{div}f(x)\,dx=\Phi_f(Q).
$$
:::

:::{prf:proof}
*First step.* Let $E=\mathbb{R}$, and suppose in addition that $f$ is defined and continuous on a box whose interior contains $Q$,
and that it is differentiable at every point of $Q\setminus N$. We show that $\Phi_f(Q)\leq\int_Q\operatorname{div}f(x)\,dx$. This
inequality for $-f$ then gives the equality.

Let $N\cap Q=\{x_1,x_2,\dots\}$ with distinct points $x_k$, let $g(x)=\operatorname{div}f(x)$ for $x\in Q\setminus N$, and let $g(x)=0$
for $x\in N\cap Q$. Let $\varepsilon>0$. The restriction of $\lambda_n$ to $Q$ is weakly regular by
{prf:ref}`thm-regularity-metrizable`. So by {prf:ref}`thm-vitali-caratheodory` there is an integrable lower semicontinuous function
$h\colon Q\to(-\infty,\infty]$ with $h(x)>g(x)$ for all $x\in Q$ and $\int_Qh(x)\,dx\leq\int_Qg(x)\,dx+\varepsilon$. For every $x\in Q$ we
choose a number $\delta(x)>0$.

If $x\in Q\setminus N$, let $r(y)=f(y)-f(x)-Df(x)(y-x)$. We choose $\delta(x)$ such that $h(y)\geq g(x)$ and $|r(y)|\leq\varepsilon|y-x|$
for all $y\in Q$ with $|y-x|<\delta(x)$. Let $P$ be a box that is similar to $Q$ with $x\in P\subseteq Q$ and
$\operatorname{diam}P<\delta(x)$. The quotient of the diameter of $P$ and the length of its $i$-th side is the same as for $Q$. So by
{prf:ref}`lem-rules-for-the-flux`(2) and (3)

$$
\Phi_f(P)=\lambda_n(P)\,g(x)+\Phi_r(P)\leq\int_Ph(y)\,dy+\varepsilon C\lambda_n(P)
\qquad\text{with}\qquad C=2\sum_{i=1}^n\frac{\operatorname{diam}Q}{b_i-a_i} .
$$

If $x=x_k$, we choose $\delta(x)$ such that $\Phi_f(P)\leq\int_Ph(y)\,dy+2^{-n-k}\varepsilon$ for all boxes $P$ that are similar to $Q$
with $x\in P\subseteq Q$ and $\operatorname{diam}P<\delta(x)$. This is possible, because $\int_Ph(y)\,dy\to0$ as $\lambda_n(P)\to0$, and
because $\Phi_f(P)=\Phi_{f-f(x)}(P)$ converges to $0$ as $\operatorname{diam}P\to0$, by the continuity of $f$ and by
{prf:ref}`lem-rules-for-the-flux`(2).

Let $\{P_1,\dots,P_m\}$ be a subdivision for the function $\delta$ as in {prf:ref}`lem-tagged-subdivisions-of-boxes`(1). By
{prf:ref}`lem-tagged-subdivisions-of-boxes`(2) the point $x_k$ is the marked point of at most $2^n$ of the boxes. So
{prf:ref}`lem-rules-for-the-flux`(4) gives

$$
\begin{gathered}
\Phi_f(Q)=\sum_{j=1}^m\Phi_f(P_j)\leq\int_Qh(y)\,dy+\varepsilon C\lambda_n(Q)+\sum_{k\geq1}2^{-k}\varepsilon\\
{}\leq\int_Q\operatorname{div}f(y)\,dy+\varepsilon\,(2+C\lambda_n(Q)) .
\end{gathered}
$$

This holds for every $\varepsilon>0$.

*Second step.* Let $E=\mathbb{R}$, and let $f$ be as in the theorem. Let $Q^{(k)}$ be boxes in the interior of $Q$ whose end points
converge to those of $Q$. The first step gives $\int_{Q^{(k)}}\operatorname{div}f(x)\,dx=\Phi_f(Q^{(k)})$. The left side converges to
$\int_Q\operatorname{div}f(x)\,dx$ by dominated convergence, and the right side converges to $\Phi_f(Q)$, because $f$ is uniformly
continuous.

*Third step.* Let $E$ be a Banach space, and let $\ell$ be a bounded linear functional on $E$. The map
$(\ell\circ f_1,\dots,\ell\circ f_n)$ is continuous on $Q$, it is differentiable at the interior points of $Q$ outside $N$, and its
divergence is $\ell\circ\operatorname{div}f$. By the second step, by {prf:ref}`prop-bochner-integral-properties`(1), and by
{prf:ref}`lem-rules-for-the-flux`(1) the functional $\ell$ has the same value at the two sides of the equation. By
{prf:ref}`cor-norming-functionals` the bounded functionals separate the points of $E$.
:::

For $n=1$ the theorem is {prf:ref}`thm-second-fundamental-theorem-of-calculus`(1) for functions with a two-sided derivative.

:::{prf:example} Partial derivatives that are not integrable
:label: ex-divergence-without-integrable-partial-derivatives

Let $w(0)=0$ and $w(t)=t^2\sin\frac1{t^2}$ for real numbers $t\neq0$. The map $f(x,y)=(w(x+y),-w(x+y))$ from $\mathbb{R}^2$ to
$\mathbb{R}^2$ is differentiable at every point, with $\operatorname{div}f=0$. So its flux through the boundary of every box is $0$. But
the partial derivative $\frac{\partial f_1}{\partial x}$ is not integrable on $[-1,1]^2$.
:::

:::{prf:proof}
By {prf:ref}`ex-derivative-that-is-not-integrable` the function $w$ is differentiable, and $w'$ is not integrable on $[0,1]$. The two
partial derivatives in the divergence are $w'(x+y)$ and $-w'(x+y)$. For $y\in[-1,0]$ the integral of $|w'(x+y)|$ over $x\in[-1,1]$ is the
integral of $|w'|$ over $[y-1,y+1]$, and this interval contains $[-1,0]$. The function $|w'|$ is even, and so all these integrals are
infinite. By Tonelli's theorem ({prf:ref}`thm-tonelli`) the integral of $|w'(x+y)|$ over $[-1,1]^2$ is infinite.
:::

(sec-dtb-green)=
## Rectangles in the plane

:::{prf:corollary} Green's theorem for rectangles
:label: cor-green-theorem-for-rectangles

Let $Q=[a,b]\times[c,d]$ be a rectangle in $\mathbb{R}^2$, and let $p,q\colon Q\to E$ be continuous functions that are differentiable at
every interior point of $Q$ outside a countable set. If the function $\frac{\partial q}{\partial x}-\frac{\partial p}{\partial y}$ is
integrable on $Q$, then

$$
\int_Q\Big(\frac{\partial q}{\partial x}-\frac{\partial p}{\partial y}\Big)\,d\lambda_2
=\int_a^bp(x,c)\,dx+\int_c^dq(b,y)\,dy-\int_a^bp(x,d)\,dx-\int_c^dq(a,y)\,dy .
$$
:::

:::{prf:proof}
This is {prf:ref}`thm-divergence-theorem-on-boxes` for the map $(q,-p)$.
:::

The right side is the integral of $p\,dx+q\,dy$ along the boundary of $Q$, passed through counterclockwise. In the notation of path
integrals the corollary has the following form.

:::{prf:corollary} Complex form of Green's theorem
:label: cor-complex-form-of-green-theorem

Let $E$ be a complex Banach space, let $Q$ be a closed rectangle in $\mathbb{C}$ with sides parallel to the axes, and let $f\colon Q\to E$
be a continuous function that is differentiable, as a function of the real variables $x$ and $y$, at every interior point of $Q$ outside a
countable set. If the function

$$
\frac{\partial f}{\partial\overline z}=\frac12\Big(\frac{\partial f}{\partial x}+i\,\frac{\partial f}{\partial y}\Big)
$$

is integrable on $Q$, then

$$
\int_{\partial Q}f(z)\,dz=2i\int_Q\frac{\partial f}{\partial\overline z}\,d\lambda_2 .
$$

In particular the integral of $f$ along the boundary of $Q$ is $0$ if $f$ is continuous on $Q$ and complex differentiable at every
interior point of $Q$ outside a countable set.
:::

:::{prf:proof}
The integral of $f$ along the boundary of $Q$ is the right side of the formula in {prf:ref}`cor-green-theorem-for-rectangles` for
$p=f$ and $q=if$. For these functions we have
$\frac{\partial q}{\partial x}-\frac{\partial p}{\partial y}=i\big(\frac{\partial f}{\partial x}+i\frac{\partial f}{\partial y}\big)$. If
$f$ is complex differentiable at a point, then $\frac{\partial f}{\partial y}=i\frac{\partial f}{\partial x}$ there, and so
$\frac{\partial f}{\partial\overline z}=0$.
:::

The last claim is the Cauchy–Goursat theorem ({prf:ref}`thm-cauchy-goursat-rectangle`), here with countably many exceptional
points.

% history
Green's essay of 1828 contains a formula for two functions in a solid body and on its surface, with a proof by integration by parts in
each variable (Article 3, pp. 23–25 of {cite}`Green1828`). In 1900 Goursat removed from Cauchy's integral theorem the assumption that the
derivative is continuous (pp. 14–16 of {cite}`Goursat1900`). Bochner extended Goursat's proof to pairs of real functions of two real
variables. The paper of 1955 contains Green's theorem for functions that are only differentiable at each point, under two conditions on
the function $\theta=\frac{\partial q}{\partial x}-\frac{\partial p}{\partial y}$: it is integrable, and for every point $z$ the mean of
$|\theta-\theta(z)|$ over a small disc around $z$ converges to $0$ with the radius. Bochner stressed that nothing is assumed about the
partial derivatives separately (pp. 230–231 of {cite}`Bochner1955`). The same paper treats simplices in spaces of higher dimension
(Theorem 2, p. 235 of {cite}`Bochner1955`). According to Mawhin, Shapiro showed that the second condition is superfluous, by an argument with
multiple trigonometric series (p. 614 of {cite}`Mawhin1981`). This refers to the paper *On Green's theorem* of 1957, which we have not
read for this page. In 1981 Mawhin proved the divergence theorem on boxes for maps that are differentiable at every point, without any
assumption on the integral of the divergence (Theorem 1, p. 625 of {cite}`Mawhin1981`). There the integral is not the one of Lebesgue. It is a
limit of sums over tagged subdivisions, as in the definition of Kurzweil and Henstock, and the convergence need not be uniform with
respect to the elongation of the boxes. Lorent gives a short account of such theorems and of their use in proofs of Goursat's theorem
(pp. 1–2 of {cite}`Lorent2012`). A theorem of this kind for sets with
locally finite perimeter is in Fremlin's treatise (484N of {cite}`Fremlin2003Vol4`). There the divergence need not be integrable in the sense
of Lebesgue, and its integral is replaced by the integral of Pfeffer.

The text follows Mathlib in the choice of the assumptions. The proof in Mathlib uses an integral that is defined by tagged subdivisions,
and it shows that this integral agrees with the Bochner integral for integrable functions. The proof on this page replaces this theory by
a lower semicontinuous majorant of the divergence, as in the proof of {prf:ref}`lem-increments-bounded-by-integrals`.

% formalisation-note

The formalisation links on this page point to Mathlib: to `MeasureTheory.Integral.DivergenceTheorem`,
`Analysis.BoxIntegral.Partition.Basic`, `Analysis.BoxIntegral.Partition.SubboxInduction`, and
`Analysis.Complex.CauchyIntegral` (by Yury Kudryashov).
