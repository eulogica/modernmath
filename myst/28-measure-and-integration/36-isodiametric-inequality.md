(sec-isodiametric-inequality)=
# The isodiametric inequality

The isodiametric inequality says that among the subsets of $\mathbb{R}^n$ with a given diameter the balls have the largest volume. It is
proved by a construction that makes a set more symmetric in one direction, does not change its volume, and does not enlarge its diameter.
A consequence is that the $n$-dimensional Hausdorff measure of $\mathbb{R}^n$, multiplied by a suitable constant, is Lebesgue measure.

This page contains, as its main results, the isodiametric inequality ({prf:ref}`thm-isodiametric-inequality`), the proof that equality
holds only for balls ({prf:ref}`prop-equality-in-the-isodiametric-inequality`), and the equality of the normalised Hausdorff measure
and Lebesgue measure ({prf:ref}`thm-normalised-hausdorff-measure-and-lebesgue-measure`).

It also contains Steiner symmetrisation ({prf:ref}`def-steiner-symmetrisation`) and its properties
({prf:ref}`prop-properties-of-steiner-symmetrisation`); sets that do not lie in a ball of the same diameter
({prf:ref}`ex-sets-and-balls-of-the-same-diameter`); the normalised Hausdorff measures
({prf:ref}`def-normalised-hausdorff-measure`); and a formula for the Hausdorff measure of linear images
({prf:ref}`cor-hausdorff-measure-of-linear-images`).

**Conventions.** On this page $E$ is a real inner product space of finite dimension $n\geq1$ with the norm $|x|$, and $\lambda_E$ is
the measure of {prf:ref}`prop-volume-in-euclidean-vector-spaces` on its Borel sets, which gives the measure $1$ to a cube that is
spanned by an orthonormal basis. For $E=\mathbb{R}^n$ this is Lebesgue measure $\lambda_n$. For a space $\{0\}$ of dimension $0$ let
$\lambda_{\{0\}}(\{0\})=1$. The outer measure of an arbitrary set $A\subseteq E$ is
$\lambda_E^*(A)=\inf\{\lambda_E(B):B\supseteq A\text{ a Borel set}\}$, and a set is *measurable* if it is measurable for the completion
of $\lambda_E$. In this case we write $\lambda_E(A)$ for $\lambda_E^*(A)$. The closed ball with centre $x$ and radius $r$ is
$\overline{B}(x,r)$, and $\omega_n$ is the measure of a ball of radius $1$, which is computed in {prf:ref}`cor-volumes-of-balls`. We put
$0^0=1$, and the diameter of the empty set is $0$.

(sec-iso-steiner-symmetrisation)=
## Steiner symmetrisation

:::{prf:definition} Steiner symmetrisation
:label: def-steiner-symmetrisation

Let $e\in E$ be a unit vector, and let $e^\perp$ be the hyperplane of the vectors that are orthogonal to $e$. For a Borel set $A\subseteq E$
and $b\in e^\perp$ let

$$
A_b=\{t\in\mathbb{R}:b+te\in A\}\qquad\text{and}\qquad\ell_A(b)=\lambda_1(A_b)\in[0,\infty].
$$

The *Steiner symmetral* of $A$ in the direction $e$ is the set

$$
S_e(A)=\{b+te:b\in e^\perp,\ A_b\neq\emptyset,\ t\in\mathbb{R},\ 2|t|\leq\ell_A(b)\}.
$$

The map $A\mapsto S_e(A)$ is called *Steiner symmetrisation* in the direction $e$.
:::

So a line orthogonal to $e^\perp$ that meets $A$ in a set of finite length meets $S_e(A)$ in the closed segment of the same length whose
midpoint lies on $e^\perp$. A line that does not meet $A$ does not meet $S_e(A)$.

:::{prf:proposition} Properties of Steiner symmetrisation
:label: prop-properties-of-steiner-symmetrisation

Let $e\in E$ be a unit vector, and let $A$ and $B$ be Borel subsets of $E$.

1. $S_e(A)$ is measurable, and $\lambda_E(S_e(A))=\lambda_E(A)$.
1. If $A\subseteq B$, then $S_e(A)\subseteq S_e(B)$. If $c\in e^\perp$, then $S_e(A+c)=S_e(A)+c$.
1. For a unit vector $f$ let $R_f(x)=x-2\langle x,f\rangle f$ be the reflection in $f^\perp$. Then $R_e(S_e(A))=S_e(A)$. If $f$ is
   orthogonal to $e$ and $R_f(A)=A$, then $R_f(S_e(A))=S_e(A)$.
1. $\operatorname{diam}S_e(A)\leq\operatorname{diam}A$.
1. If $A$ is convex, then $S_e(A)$ is convex.
1. If $A$ is compact, then $S_e(A)$ is compact.
:::

:::{prf:proof}
(1) The map $\Phi(b,t)=b+te$ from $e^\perp\times\mathbb{R}$ to $E$ is a homeomorphism. An orthonormal basis of $e^\perp$ together with $e$
is an orthonormal basis of $E$. So $\Phi$ carries the measure $\lambda_{e^\perp}\otimes\lambda_1$ to $\lambda_E$. By
{prf:ref}`lem-measures-of-sections` the function $\ell_A$ is a Borel function on $e^\perp$. Hence the set
$G=\{b+te:2|t|\leq\ell_A(b)\}$ is a Borel set, and

$$
\lambda_E(G)=\int_{e^\perp}\ell_A(b)\,d\lambda_{e^\perp}(b)=\lambda_E(A).
$$

If $b+te\in G$ is not in $S_e(A)$, then $A_b=\emptyset$, and so $\ell_A(b)=0$ and $t=0$. So $G\setminus S_e(A)$ is contained in the
hyperplane $e^\perp$, which is a null set by {prf:ref}`prop-haar-measures-on-vector-spaces`(4). This proves (1).

(2) If $A\subseteq B$, then $A_b\subseteq B_b$ and $\ell_A(b)\leq\ell_B(b)$ for all $b$. The second claim holds because
$(A+c)_{b+c}=A_b$.

(3) The first claim is clear, because $R_e(b+te)=b-te$. If $f$ is orthogonal to $e$, then $R_f(b+te)=R_f(b)+te$ with $R_f(b)\in e^\perp$. So
$R_f(A)=A$ gives $A_{R_f(b)}=A_b$ for all $b$, and the second claim follows.

(4) Let $\operatorname{diam}A<\infty$, and let $x=b+te$ and $y=c+ue$ be points of $S_e(A)$. The sets $A_b$ and $A_c$ are not empty and are
bounded. Let $\alpha$ and $\beta$ be the infimum and the supremum of $A_b$, and let $\gamma$ and $\delta$ be those of $A_c$. Then

$$
\begin{aligned}
|t-u|\leq\tfrac12\ell_A(b)+\tfrac12\ell_A(c)&\leq\tfrac12(\beta-\alpha)+\tfrac12(\delta-\gamma)\\
&=\tfrac12(\beta-\gamma)+\tfrac12(\delta-\alpha)\leq\max(\beta-\gamma,\delta-\alpha).
\end{aligned}
$$

By symmetry we may assume that the maximum is $\beta-\gamma$. There are sequences $s_j\to\beta$ in $A_b$ and $s_j'\to\gamma$ in $A_c$. Hence

$$
\begin{aligned}
|x-y|^2=|b-c|^2+|t-u|^2&\leq|b-c|^2+(\beta-\gamma)^2\\
&=\lim_{j\to\infty}|(b+s_je)-(c+s_j'e)|^2\leq(\operatorname{diam}A)^2.
\end{aligned}
$$

(5) Let $x=b+te$ and $y=c+ue$ be points of $S_e(A)$, let $0\leq\theta\leq1$, and let $a=(1-\theta)b+\theta c$. Since $A$ is convex, $A_b$ and
$A_c$ are nonempty intervals, and $(1-\theta)A_b+\theta A_c\subseteq A_a$. The set on the left is an interval of length
$(1-\theta)\ell_A(b)+\theta\ell_A(c)$, with $0\cdot\infty=0$. So $A_a\neq\emptyset$, and

$$
2|(1-\theta)t+\theta u|\leq(1-\theta)\ell_A(b)+\theta\ell_A(c)\leq\ell_A(a).
$$

This means that $(1-\theta)x+\theta y\in S_e(A)$.

(6) Let $A$ be contained in $\overline{B}(0,r)$. If $b+te\in S_e(A)$, then $|b|\leq r$ and $|t|\leq r$, because $A_b$ is a nonempty subset of
$[-r,r]$. So $S_e(A)$ is bounded. Let the points $b_j+t_je\in S_e(A)$ converge to $b+te$, with $b_j,b\in e^\perp$. We choose
$s_j\in A_{b_j}$. The numbers $s_j$ are bounded, and we may assume that they converge to a number $s$. Since $A$ is closed, $b+se\in A$, and
so $A_b\neq\emptyset$. For every $v\in\mathbb{R}$ we have $\limsup_j1_A(b_j+ve)\leq1_A(b+ve)$, because $A$ is closed. All these functions of
$v$ vanish outside of $[-r,r]$. So Fatou's lemma, in the form of {prf:ref}`thm-fatou`(2), gives

$$
2|t|=\lim_{j\to\infty}2|t_j|\leq\limsup_{j\to\infty}\ell_A(b_j)\leq\ell_A(b).
$$

Hence $b+te\in S_e(A)$, and $S_e(A)$ is closed.
:::

(sec-iso-inequality)=
## The inequality

:::{prf:theorem} Isodiametric inequality
:label: thm-isodiametric-inequality

For every set $A\subseteq E$ we have

$$
\lambda_E^*(A)\leq\omega_n\Big(\frac{\operatorname{diam}A}2\Big)^n .
$$
:::

:::{prf:proof}
Let $d=\operatorname{diam}A$. We may assume that $A$ is not empty and that $d<\infty$. The closure $K$ of $A$ is compact and has the same
diameter $d$. Let $e_1,\dots,e_n$ be an orthonormal basis of $E$. We put $K_0=K$ and $K_j=S_{e_j}(K_{j-1})$ for $1\leq j\leq n$. By
{prf:ref}`prop-properties-of-steiner-symmetrisation` all these sets are compact, $\lambda_E(K_n)=\lambda_E(K)$,
$\operatorname{diam}K_n\leq d$, and $R_{e_i}(K_j)=K_j$ for $i\leq j$. So $K_n$ is invariant under $R_{e_1}\circ\dots\circ R_{e_n}$, which is
the map $x\mapsto-x$. For $x\in K_n$ we get $2|x|=|x-(-x)|\leq d$. Hence $K_n\subseteq\overline{B}(0,d/2)$, and

$$
\lambda_E^*(A)\leq\lambda_E(K)=\lambda_E(K_n)\leq\omega_n\Big(\frac d2\Big)^n
$$

by {prf:ref}`prop-haar-measures-on-vector-spaces`(5).
:::

:::{prf:proposition} Equality in the isodiametric inequality
:label: prop-equality-in-the-isodiametric-inequality

Let $A\subseteq E$ be a nonempty bounded measurable set of diameter $2r$ with $\lambda_E(A)=\omega_nr^n$. Then there is a point $p\in E$ with
$A\subseteq\overline{B}(p,r)$ and $\lambda_E(\overline{B}(p,r)\setminus A)=0$. If $A$ is closed, then $A=\overline{B}(p,r)$.
:::

:::{prf:proof}
If $r=0$, then $A$ is a point, and the claim is clear. Let $r>0$, and let $K$ be the closure of the convex hull of $A$.

*Step 1: $\operatorname{diam}K=2r$ and $\lambda_E(K)=\omega_nr^n$.* For $x\in A$ the convex set $\overline{B}(x,2r)$ contains $A$, and so
it contains $K$. Hence for every $y\in K$ we have $A\subseteq\overline{B}(y,2r)$, and so $K\subseteq\overline{B}(y,2r)$. This shows
$\operatorname{diam}K\leq2r$. By {prf:ref}`thm-isodiametric-inequality`

$$
\omega_nr^n=\lambda_E(A)\leq\lambda_E(K)\leq\omega_nr^n .
$$

In particular $\lambda_E(K\setminus A)=0$.

*Step 2: a compact convex set $L$ with $\operatorname{diam}L\leq2r$ whose symmetral $S_e(L)$ is a closed ball of radius $r$ is itself a
closed ball of radius $r$.* By {prf:ref}`prop-properties-of-steiner-symmetrisation`(3) the centre of $S_e(L)$ lies in $e^\perp$, and by
item (2) we may assume that it is $0$. Then the set $L_b$ is empty for $b\in e^\perp$ with $|b|>r$. For $|b|\leq r$ it is a compact interval
$[m(b)-\ell(b),m(b)+\ell(b)]$ with

$$
\ell(b)=\sqrt{r^2-|b|^2}.
$$

Let $b,c\in e^\perp$ with $|b|\leq r$ and $|c|\leq r$. If $m(b)\geq m(c)$, the points $b+(m(b)+\ell(b))e$ and $c+(m(c)-\ell(c))e$ of $L$ have a
distance of at most $2r$; if $m(b)<m(c)$, we exchange $b$ and $c$. So in both cases

$$
|b-c|^2+\big(|m(b)-m(c)|+\ell(b)+\ell(c)\big)^2\leq4r^2 .
$$

For $c=-b$ we have $\ell(c)=\ell(b)$ and $4r^2-|b-c|^2=4\ell(b)^2$, and it follows that $m(-b)=m(b)$. Now we take the inequality for $b$ and $-c$
in place of $b$ and $c$, and we put $s=\ell(b)+\ell(c)$. Since $m(-c)=m(c)$ and $\ell(-c)=\ell(c)$, we get

$$
\begin{aligned}
\big(|m(b)-m(c)|+s\big)^2&\leq4r^2-|b+c|^2\\
&=2\ell(b)^2+2\ell(c)^2+2|b|^2+2|c|^2-|b+c|^2\\
&=s^2+(\ell(b)-\ell(c))^2+|b-c|^2 .
\end{aligned}
$$

Hence $2s\,|m(b)-m(c)|\leq(\ell(b)-\ell(c))^2+|b-c|^2$. Let $0<\varrho<r$. On the ball $\{b\in e^\perp:|b|\leq\varrho\}$ the function $\ell$ is
Lipschitz, and $s\geq2\sqrt{r^2-\varrho^2}$. So there is a number $C$ with

$$
|m(b)-m(c)|\leq C|b-c|^2\qquad\text{for }|b|\leq\varrho\text{ and }|c|\leq\varrho .
$$

Therefore the derivative of $m$ is $0$ at every point of the ball $\{b\in e^\perp:|b|<r\}$, and $m$ has a constant value $q$ on this ball by
{prf:ref}`cor-zero-derivative`. So $L$ contains all points $b+te$ with $b\in e^\perp$, $|b|<r$, and $|t-q|\leq\ell(b)$. Since $L$ is closed, it
contains the ball $\overline{B}(qe,r)$. If $L$ had a point $x$ with $|x-qe|>r$, then the distance of $x$ and the point $qe-r(x-qe)/|x-qe|$ of $L$
would be greater than $2r$. Hence $L=\overline{B}(qe,r)$.

*Step 3: conclusion.* Let $K_0=K,K_1,\dots,K_n$ be the sets of the proof of {prf:ref}`thm-isodiametric-inequality`. They are compact and
convex, they have the measure $\omega_nr^n$, their diameters are at most $2r$, and $K_n\subseteq\overline{B}(0,r)$. The difference of the open ball
of radius $r$ about $0$ and $K_n$ is an open null set, and so it is empty by {prf:ref}`prop-strictly-positive-measures`(1). Hence
$K_n=\overline{B}(0,r)$. By Step 2 the sets $K_{n-1},\dots,K_1,K_0$ are closed balls of radius $r$. So $K=\overline{B}(p,r)$ for a point $p$, and
$\lambda_E(K\setminus A)=0$ by Step 1. If $A$ is closed, the difference of the open ball with centre $p$ and radius $r$ and $A$ is an open null set,
and as before we get $A=K$.
:::

A set of diameter $d$ need not lie in a ball of radius $d/2$, and this is why the inequality is not evident.

:::{prf:example} Sets that do not lie in a ball of the same diameter
:label: ex-sets-and-balls-of-the-same-diameter

1. Let $n\geq2$. There are points $v_0,\dots,v_n\in\mathbb{R}^n$ with $|v_i-v_j|=1$ for all $i\neq j$. The convex hull $K$ of these points,
   a regular simplex, has the diameter $1$, but a ball that contains it has at least the radius $\sqrt{n/(2n+2)}>\frac12$. For $n=2$ this is the
   equilateral triangle with sides of length $1$, whose area $\frac{\sqrt3}4$ is less than the area $\frac\pi4$ of a disc of diameter $1$.
1. For the norm $\|x\|_\infty=\max_i|x_i|$ every bounded set lies in a ball of the same diameter. A nonempty set of diameter $d$ for this norm
   lies in the cube $\prod_i[a_i,a_i+d]$, where $a_i$ is the infimum of the coordinate $x_i$ on the set.
:::

:::{prf:proof}
(1) Let $\varepsilon_0,\dots,\varepsilon_n$ be the standard basis of $\mathbb{R}^{n+1}$. The points $v_i=\varepsilon_i/\sqrt2$ have mutual distances
$1$, and they lie in the hyperplane $\{x:\sum_ix_i=1/\sqrt2\}$, which is isometric to $\mathbb{R}^n$. Let $K$ be the convex hull. The closed ball
of radius $1$ about a vertex is convex and contains all the vertices, so it contains $K$. Hence for every point of $K$ the closed ball of radius $1$
about this point contains all the vertices, and so it contains $K$. This shows that $K$ has the diameter $1$. Let $g=\frac1{n+1}\sum_iv_i$. Then $|v_i-g|^2=|v_i|^2-|g|^2=\frac12-\frac1{2(n+1)}=\frac n{2(n+1)}$. For every point $p$ of the hyperplane

$$
\sum_{i=0}^n|v_i-p|^2=\sum_{i=0}^n|v_i-g|^2+(n+1)|g-p|^2\geq\frac n2 ,
$$

because $\sum_i(v_i-g)=0$. So $|v_i-p|^2\geq\frac n{2(n+1)}$ for some $i$, and this is at least $\frac13$ for $n\geq2$. The height of the
triangle is $\frac{\sqrt3}2$.

(2) The coordinate $x_i$ varies on the set by at most $d$. The cube $\prod_i[a_i,a_i+d]$ is a closed ball of radius $d/2$ for this norm.
:::

(sec-iso-normalised-hausdorff-measure)=
## Normalised Hausdorff measure

On [](#sec-hausdorff-measures) the Hausdorff measure $\mathcal{H}^s$ is defined without a constant factor. In questions on lengths, areas, and
volumes the following factor is convenient.

:::{prf:definition} Normalised Hausdorff measure
:label: def-normalised-hausdorff-measure

For a real number $s\geq0$ let

$$
\omega_s=\frac{\pi^{s/2}}{\Gamma(\frac s2+1)} .
$$

If $s\geq1$ is an integer, this is the volume of the unit ball of $\mathbb{R}^s$. The *normalised $s$-dimensional Hausdorff measure* on a
metric space $X$ is the outer measure

$$
\sigma_s(A)=2^{-s}\,\omega_s\,\mathcal{H}^s(A)\qquad(A\subseteq X),
$$

and also its restriction to the Borel sets of $X$, which is a measure.
:::

A set of diameter $d$ counts for $\sigma_s$ as $\omega_s(d/2)^s$, which for an integer $s$ is the volume of an $s$-dimensional ball of diameter $d$.
Since $\omega_0=1$ and $\omega_1=2$, the measure $\sigma_0=\mathcal{H}^0$ is counting measure, and $\sigma_1=\mathcal{H}^1$. The properties of
$\mathcal{H}^s$ on [](#sec-hausdorff-measures) hold also for $\sigma_s$; for instance $\sigma_s(f(A))\leq K^s\sigma_s(A)$ if $f$ is
$K$-Lipschitz with $K>0$. If $X$ is a subset of a larger metric space, then $\sigma_s(A)$ is the same number in both spaces for $A\subseteq X$.

:::{prf:theorem} Normalised Hausdorff measure and Lebesgue measure
:label: thm-normalised-hausdorff-measure-and-lebesgue-measure

Let the space $E$ of dimension $n$ have the metric of its norm. For every $A\subseteq E$ and every $\delta>0$ we have

$$
\sigma_n(A)=2^{-n}\,\omega_n\,\mathcal{H}^n_\delta(A)=\lambda_E^*(A).
$$

In particular $\sigma_n(A)=\lambda_E(A)$ for every Borel set $A\subseteq E$.
:::

:::{prf:proof}
The space $E$ is isometric to $\mathbb{R}^n$ by a linear map that carries $\lambda_n$ to $\lambda_E$. So let $E=\mathbb{R}^n$. Let the set $A$ be
covered by a sequence of nonempty sets $A_j$. By the isodiametric inequality

$$
\lambda_n^*(A)\leq\sum_j\lambda_n^*(A_j)\leq2^{-n}\omega_n\sum_j(\operatorname{diam}A_j)^n .
$$

Hence

$$
\lambda_n^*(A)\leq2^{-n}\omega_n\mathcal{H}^n_\delta(A)\leq\sigma_n(A)
$$

for every $\delta>0$. It remains to show that $\sigma_n(A)\leq\lambda_n^*(A)$. By {prf:ref}`thm-hausdorff-lebesgue-measure`(2) there is a real
number $c>0$ with $\sigma_n(B)=c\lambda_n(B)$ for all Borel sets $B$. Let $U$ be the open unit ball, and let $\delta>0$. By
{prf:ref}`cor-vitali-covering-for-doubling-measures` there are countably many disjoint closed balls $B_1,B_2,\dots$ of diameters at most
$\delta$ that are contained in $U$ and cover almost every point of $U$. The set $N=U\setminus\bigcup_jB_j$ is a null set of $\lambda_n$, and so
$\mathcal{H}^n(N)=0$. It follows that

$$
2^{-n}\omega_n\mathcal{H}^n_\delta(U)\leq2^{-n}\omega_n\Big(\sum_j(\operatorname{diam}B_j)^n+\mathcal{H}^n_\delta(N)\Big)=\sum_j\lambda_n(B_j)
\leq\lambda_n(U).
$$

For $\delta\to0$ we get $c\,\lambda_n(U)=\sigma_n(U)\leq\lambda_n(U)$, and so $c\leq1$. Let $B\supseteq A$ be a Borel set. Then
$\sigma_n(A)\leq\sigma_n(B)\leq\lambda_n(B)$, and the infimum over $B$ gives $\sigma_n(A)\leq\lambda_n^*(A)$.
:::

:::{prf:corollary} Hausdorff measure of linear images
:label: cor-hausdorff-measure-of-linear-images

Let $F$ be a real inner product space of finite dimension, and let $L\colon E\to F$ be a linear map with the adjoint $L^*\colon F\to E$. Then
$\det(L^*L)\geq0$, and with $0\cdot\infty=0$ we have

$$
\sigma_n(L(A))=\sqrt{\det(L^*L)}\;\lambda_E^*(A)\qquad\text{for every }A\subseteq E .
$$

Here $\det(L^*L)$ is the determinant of the matrix with the entries $\langle L(e_i),L(e_j)\rangle$ for an orthonormal basis $e_1,\dots,e_n$ of
$E$, and it is $0$ if and only if $L$ is not injective.
:::

:::{prf:proof}
In the basis $e_1,\dots,e_n$ the matrix of $L^*L$ has the entries $\langle e_i,L^*L(e_j)\rangle=\langle L(e_i),L(e_j)\rangle$. If $L$ is not
injective, then $L^*L$ is not injective, and $\det(L^*L)=0$. In this case the dimension of $L(E)$ is less than $n$, and there is a linear isometry
$U$ of $L(E)$ onto a proper subspace of $E$. This subspace is a null set of $\lambda_E$ by
{prf:ref}`prop-haar-measures-on-vector-spaces`(4). Hence $\sigma_n(L(E))=\sigma_n(U(L(E)))=0$ by
{prf:ref}`thm-normalised-hausdorff-measure-and-lebesgue-measure`, and both sides of the formula are $0$.

Let $L$ be injective. Then there is a linear isometry $U$ of $L(E)$ onto $E$. The map $T=U\circ L\colon E\to E$ is bijective, and
$\langle T(x),T(y)\rangle=\langle L(x),L(y)\rangle$ for all $x,y\in E$. So $L^*L=T^*T$. In an orthonormal basis of $E$ the matrix of $T^*$ is the transpose of
the matrix of $T$, and so $\det(L^*L)=\det(T)^2>0$ by {prf:ref}`prop-determinant-transpose`. By
{prf:ref}`prop-haar-measures-on-vector-spaces`(2) we have $\lambda_E(T(B))=|\det T|\,\lambda_E(B)$ for every Borel set $B$, and since $T$ and
$T^{-1}$ map Borel sets to Borel sets, $\lambda_E^*(T(A))=|\det T|\,\lambda_E^*(A)$ for every set $A$. The map $U$ keeps distances. So

$$
\sigma_n(L(A))=\sigma_n(T(A))=\lambda_E^*(T(A))=|\det T|\,\lambda_E^*(A)=\sqrt{\det(L^*L)}\;\lambda_E^*(A) .
$$
:::

For the parallelepiped $P(v_1,\dots,v_n)$ that is spanned by vectors $v_1,\dots,v_n\in F$ the corollary gives
$\sigma_n(P(v_1,\dots,v_n))=\sqrt{\det(\langle v_i,v_j\rangle)_{i,j}}$. The case of maps that are not linear is the area formula.

% history

In 1838 Steiner published proofs of isoperimetric theorems, from a lecture that he had given at
the Berlin Academy in 1836. He changes a convex polygon into a polygon of the same area that is
symmetric about a given line and has a smaller perimeter (§3 of {cite}`Steiner1838`), and he does
the same for convex solids and a plane in place of the line (§11 of {cite}`Steiner1838`). Steiner
symmetrisation has its name from this work.

Böröczky and Sagmeister ascribe the isodiametric inequality to a paper of Bieberbach of 1915 for
the plane, and to a paper of Urysohn of 1924 for $\mathbb{R}^n$ (p. 1 of
{cite}`BoroczkySagmeister2020`). The proof with one symmetrisation for each coordinate is in the
books of Fremlin (264H of {cite}`Fremlin2003`), Evans and Gariepy (Theorem 2.4 of
{cite}`EvansGariepy2015`), and Maggi (Theorem 3.11 of {cite}`Maggi2012`). Evans and Gariepy follow
Hardt, and credit to Tam the remark that the coordinate directions suffice (p. 100 of
{cite}`EvansGariepy2015`). Federer proves that a class of compact sets that is closed for the
Hausdorff distance and invariant under all Steiner symmetrisations contains $\{0\}$ or a ball with
centre $0$, and he obtains a stronger inequality for the determinants of the differences of points
of a set (2.10.31–2.10.33 of {cite}`Federer1969`).

The books of Federer, of Evans and Gariepy, and of Maggi include the constant $2^{-s}\omega_s$ in
the definition of the Hausdorff measure. Fremlin defines the measure without a constant, and calls
the multiple of {prf:ref}`def-normalised-hausdorff-measure` normalised Hausdorff measure (265A of
{cite}`Fremlin2003`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the files are `Mathlib/Geometry/Euclidean/Volume/Measure.lean`
and `Mathlib/Analysis/InnerProductSpace/NormDet.lean` (by Weiyi Wang). The second one contains the measure of linear images. In Tau Ceti (by the Tau Ceti contributors) the Steiner symmetrisation and the isodiametric
inequality are in the files `Steiner/Basic.lean` and `Isodiametric.lean` of the directory `TauCeti/MeasureTheory/Measure/Lebesgue`, and the value
of the factor in the normalised Hausdorff measure is in `TauCeti/Geometry/Euclidean/Volume/Measure.lean`. Tau Ceti derives the isodiametric inequality and its case of equality from the Brunn–Minkowski inequality.
