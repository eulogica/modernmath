(sec-support-functions)=
# Support functions and width

The support function of a nonempty set in a Euclidean space assigns to every vector $u$ the supremum of the inner products of $u$ with the points of the set. For a unit vector $u$ and a bounded set it tells how far the set reaches in the direction $u$, and it gives the position of the hyperplane that is perpendicular to $u$ and supports the set. A closed convex set is determined by its support function, and sums of sets become sums of functions. The width of a set in the direction $u$ is the distance between its two supporting hyperplanes that are perpendicular to $u$.

For example, the closed ball with centre $0$ and radius $r$ has the support function $u\mapsto r\|u\|$, and its width is $2r$ in every direction. The square $[-1,1]^2$ has the support function $(u_1,u_2)\mapsto|u_1|+|u_2|$. Its width is $2$ in the directions of its sides and $2\sqrt2$ in the directions of its diagonals.

This page contains

* the definition of the support function and of supporting half-spaces ({prf:ref}`def-support-function`), with the basic properties of support functions ({prf:ref}`prop-properties-of-support-functions`);
* the theorem that a closed convex set is the intersection of its supporting half-spaces and is determined by its support function ({prf:ref}`thm-closed-convex-sets-and-support-functions`);
* the support functions of sums, multiples, linear images, and unions ({prf:ref}`prop-operations-and-support-functions`), and examples ({prf:ref}`ex-support-functions`);
* the theorem that the finite sublinear functions are the support functions of the nonempty compact convex sets ({prf:ref}`thm-sublinear-functions-are-support-functions` and {prf:ref}`cor-compact-convex-sets-and-sublinear-functions`);
* the width in a direction ({prf:ref}`def-width-of-a-set` and {prf:ref}`prop-properties-of-the-width`), and the theorem that the greatest width is the diameter ({prf:ref}`thm-greatest-width-is-the-diameter`);
* the mean width ({prf:ref}`def-mean-width`), which is additive and invariant under isometries ({prf:ref}`thm-properties-of-the-mean-width`).

On this page a *Euclidean space* is a real inner product space of finite dimension, possibly of dimension $0$, and $E$ is a Euclidean space with the norm $\|x\|=\langle x,x\rangle^{1/2}$. Convex sets are defined on [](#sec-convex-sets). The convex hull of a set $C\subseteq E$ is $\operatorname{conv}_{\mathbb{R}}(C)$ ({prf:ref}`def-convex-hull`), and its closure $\overline{\operatorname{conv}}(C)$ is the *closed convex hull* of $C$. It is convex by {prf:ref}`prop-interior-and-closure-of-convex-sets`, so it is the least closed convex set that contains $C$. In the set $\mathbb{R}\cup\{\infty\}$ we have $a+\infty=\infty$ for all $a$, $r\cdot\infty=\infty$ for $r>0$, and $0\cdot\infty=0$.

(sec-support-functions-definition)=
## Support functions

:::{prf:definition} Support function
:label: def-support-function

Let $C$ be a nonempty subset of a Euclidean space $E$. The *support function* of $C$ is the function
$$
h_C\colon E\to\mathbb{R}\cup\{\infty\},\qquad h_C(u)=\sup\{\langle u,x\rangle:x\in C\}.
$$
If $u\neq0$ and $h_C(u)<\infty$, then $\{x\in E:\langle u,x\rangle\leq h_C(u)\}$ is the *supporting half-space* of $C$ with the outer normal vector $u$, and the hyperplane $H_C(u)=\{x\in E:\langle u,x\rangle=h_C(u)\}$ is the *supporting hyperplane* of $C$ with the outer normal vector $u$.
:::

The supporting half-space is the least half-space of the form $\{x:\langle u,x\rangle\leq c\}$ that contains $C$. The hyperplane $H_C(u)$ meets $C$ if and only if the supremum is attained. This is so for all $u$ if $C$ is compact, but not for every closed convex set. For the set $C=\{(x,y)\in\mathbb{R}^2:x>0,\ xy\geq1\}$ and $u=(-1,0)$ we have $h_C(u)=0$, and the line $H_C(u)$, which is given by $x=0$, does not meet $C$.

:::{prf:proposition} Properties of support functions
:label: prop-properties-of-support-functions

Let $C$ be a nonempty subset of a Euclidean space $E$.

1. We have $h_C(tu)=t\,h_C(u)$ and $h_C(u+v)\leq h_C(u)+h_C(v)$ for all $u,v\in E$ and all real numbers $t\geq0$.
2. The sets $C$, $\operatorname{conv}_{\mathbb{R}}(C)$, $\overline{C}$, and $\overline{\operatorname{conv}}(C)$ have the same support function.
3. The set $C$ is bounded if and only if $h_C(u)<\infty$ for all $u\in E$. In this case $R=\sup\{\|x\|:x\in C\}$ is finite, the function $h_C$ is $R$-Lipschitz, and $R$ is the least Lipschitz constant of $h_C$.
4. If $C$ is compact, then for every $u\in E$ there is $x\in C$ with $\langle u,x\rangle=h_C(u)$.
:::

:::{prf:proof}
(1) For $t>0$ the supremum of the numbers $t\langle u,x\rangle$ is $t\,h_C(u)$. For $t=0$ both sides are $0$, because $C$ is not empty. For $x\in C$ we have $\langle u+v,x\rangle=\langle u,x\rangle+\langle v,x\rangle\leq h_C(u)+h_C(v)$.

(2) Let $u\in E$ and $c\in\mathbb{R}$. The function $x\mapsto\langle u,x\rangle$ is linear, and it is continuous by {prf:ref}`prop-cauchy-schwarz`. So the set $\{x:\langle u,x\rangle\leq c\}$ is closed and convex. If it contains one of the four sets, it contains $C$, and then it contains all four sets. So the four support functions have the same real upper bounds at $u$, and they are equal.

(3) Let $C$ be bounded. Then $R<\infty$ by {prf:ref}`prop-bounded-sets` (2), and by {prf:ref}`prop-cauchy-schwarz` we have $\langle u,x\rangle\leq R\|u\|$ for all $x\in C$, so $h_C$ is finite. For $u,v\in E$ and $x\in C$ we have
$$
\langle u,x\rangle=\langle v,x\rangle+\langle u-v,x\rangle\leq h_C(v)+R\|u-v\|.
$$
Hence $h_C(u)\leq h_C(v)+R\|u-v\|$. By symmetry $h_C$ is $R$-Lipschitz. Let $h_C$ also be $K$-Lipschitz, and let $x\in C$ be different from $0$. For $u=\|x\|^{-1}x$ we have $\|x\|=\langle u,x\rangle\leq h_C(u)-h_C(0)\leq K$, since $h_C(0)=0$. So $R\leq K$.

Conversely let $h_C$ be finite. Let $e_1,\dots,e_n$ be an orthonormal basis of $E$, which exists by {prf:ref}`prop-finite-orthonormal-bases` (1), and let $M\geq0$ be at least as large as the $2n$ numbers $h_C(e_i)$ and $h_C(-e_i)$. For $x\in C$ we have $|\langle e_i,x\rangle|\leq M$ for all $i$, and so $\|x\|^2=\sum_i\langle e_i,x\rangle^2\leq nM^2$.

(4) This is {prf:ref}`thm-extreme-values` for the continuous function $x\mapsto\langle u,x\rangle$ on $C$.
:::

By item (1) the support function is determined by its values at the unit vectors, except in dimension $0$, where it is the zero function.

:::{prf:theorem} Closed convex sets and their support functions
:label: thm-closed-convex-sets-and-support-functions

Let $C$ and $D$ be nonempty subsets of a Euclidean space $E$.

1. We have
   $$
   \overline{\operatorname{conv}}(C)=\{x\in E:\langle u,x\rangle\leq h_C(u)\text{ for all }u\in E\}.
   $$
   So a nonempty closed convex set is the intersection of its supporting half-spaces, where the intersection of the empty family is $E$.
2. We have $\overline{\operatorname{conv}}(C)\subseteq\overline{\operatorname{conv}}(D)$ if and only if $h_C(u)\leq h_D(u)$ for all $u\in E$, and $\overline{\operatorname{conv}}(C)=\overline{\operatorname{conv}}(D)$ if and only if $h_C=h_D$. In particular, if $C$ and $D$ are closed and convex, then $C\subseteq D$ if and only if $h_C\leq h_D$, and $C=D$ if and only if $h_C=h_D$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-properties-of-support-functions` (2) the sets $C$ and $\overline{\operatorname{conv}}(C)$ have the same support function. So we may assume that $C$ is closed and convex. The points of $C$ satisfy the inequalities. Conversely let $x\in E$ satisfy them. The space $E$ is locally convex, because its balls are convex, and it is a Hilbert space by {prf:ref}`prop-finite-orthonormal-bases` (1). By {prf:ref}`thm-locally-convex-separation` (3) the set $C$ is the intersection of the sets $\{y:f(y)\leq c\}$, with a continuous linear functional $f$ and $c\in\mathbb{R}$, that contain $C$. Let such a set be given. By {prf:ref}`thm-riesz-frechet` there is $u\in E$ with $f(y)=\langle u,y\rangle$ for all $y\in E$. Since $f\leq c$ on $C$, we have $h_C(u)\leq c$, and so $f(x)=\langle u,x\rangle\leq h_C(u)\leq c$. Hence $x\in C$.

The inequalities for $u=0$ and for the vectors $u$ with $h_C(u)=\infty$ hold for all $x\in E$. The other ones define the supporting half-spaces.

(2) If $\overline{\operatorname{conv}}(C)\subseteq\overline{\operatorname{conv}}(D)$, then $h_C\leq h_D$ by {prf:ref}`prop-properties-of-support-functions` (2), since the supremum over a larger set is at least as large. The converse follows from (1). The statement on equality is the first one for both inclusions.
:::

(sec-support-functions-operations)=
## Operations and examples

:::{prf:proposition} Operations on sets and support functions
:label: prop-operations-and-support-functions

Let $C$ and $D$ be nonempty subsets of a Euclidean space $E$.

1. We have $h_{C+D}=h_C+h_D$. In particular $h_{C+a}(u)=h_C(u)+\langle u,a\rangle$ for $a,u\in E$.
2. We have $h_{rC}(u)=r\,h_C(u)$ for every real number $r\geq0$, and $h_{-C}(u)=h_C(-u)$, for all $u\in E$.
3. Let $F$ be a Euclidean space, and let $T\colon E\to F$ be a linear map with the adjoint $T^*$. Then $h_{T(C)}(v)=h_C(T^*v)$ for all $v\in F$.
4. Let $(C_i)_{i\in I}$ be a nonempty family of nonempty subsets of $E$, with the union $B$. Then $h_B(u)=\sup_{i\in I}h_{C_i}(u)$ for all $u\in E$, and this is also the value of the support function of $\overline{\operatorname{conv}}(B)$ at $u$.
:::

:::{prf:proof}
(1) The numbers $\langle u,x+y\rangle=\langle u,x\rangle+\langle u,y\rangle$ with $x\in C$ and $y\in D$ are the sums of an element of $\{\langle u,x\rangle:x\in C\}$ and an element of $\{\langle u,y\rangle:y\in D\}$. The supremum of all these sums is the sum of the two suprema. For $D=\{a\}$ we have $h_D(u)=\langle u,a\rangle$.

(2) We have $\langle u,rx\rangle=r\langle u,x\rangle$, and for $r=0$ the set $rC$ is $\{0\}$. The second equation follows from $\langle u,-x\rangle=\langle-u,x\rangle$.

(3) We have $\langle v,Tx\rangle=\langle T^*v,x\rangle$ for $x\in C$.

(4) The supremum over a union is the supremum of the suprema. The last statement is {prf:ref}`prop-properties-of-support-functions` (2).
:::

The sum of two closed convex sets need not be closed. For example, let $C=\{(x,y)\in\mathbb{R}^2:x>0,\ xy\geq1\}$, and let $D$ be the line $y=0$. Then $C+D$ is the open half-plane $y>0$. The function $h_C+h_D$ is the support function of $C+D$, and the closed convex set that belongs to it is the closed half-plane $y\geq0$. If one of two closed sets is compact, then their sum is closed. For, let $C$ be compact and $D$ closed, and let $x_k+y_k$ converge to $z$, with $x_k\in C$ and $y_k\in D$. A subsequence of $(x_k)$ converges to a point $x\in C$, and along it $(y_k)$ converges to $z-x$, which belongs to $D$. So $z\in C+D$.

:::{prf:example} Support functions
:label: ex-support-functions

Let $E$ be a Euclidean space, and let $u\in E$.

1. The support function of a set $\{a\}$ with one point is the linear function $u\mapsto\langle u,a\rangle$. The support function of the segment with the endpoints $a$ and $b$ is $u\mapsto\max(\langle u,a\rangle,\langle u,b\rangle)$, because the function $t\mapsto\langle u,a+t(b-a)\rangle$ is affine on $[0,1]$.
2. The closed ball $B[a,r]$ with centre $a\in E$ and radius $r\geq0$ has the support function $u\mapsto\langle u,a\rangle+r\|u\|$. For, $\langle u,x\rangle\leq r\|u\|$ if $\|x\|\leq r$, by {prf:ref}`prop-cauchy-schwarz`, with equality for $x=r\|u\|^{-1}u$ if $u\neq0$. The general case follows from {prf:ref}`prop-operations-and-support-functions` (1).
3. The cube $[-1,1]^n$ in $\mathbb{R}^n$, with $n\geq1$, has the support function $u\mapsto|u_1|+\dots+|u_n|$. The supremum is attained at a vertex $x$ with $x_iu_i=|u_i|$ for all $i$.
4. Let $a\in E$ with $a\neq0$, let $b\in\mathbb{R}$, and let $C=\{x\in E:\langle a,x\rangle\leq b\}$. Then $h_C(ta)=tb$ for $t\geq0$, and $h_C(u)=\infty$ for all other vectors $u$. For, let $x_0=\|a\|^{-2}ba$, so that $\langle a,x_0\rangle=b$, and let $u=ta+w$ with $t\in\mathbb{R}$ and $w$ orthogonal to $a$. If $w\neq0$, the points $x_0+sw$ with $s\geq0$ belong to $C$, and $\langle u,x_0+sw\rangle=tb+s\|w\|^2$ is not bounded. If $w=0$ and $t<0$, the points $x_0-sa$ with $s\geq0$ belong to $C$, and $\langle u,x_0-sa\rangle=tb-ts\|a\|^2$ is not bounded. If $w=0$ and $t\geq0$, then $\langle u,x\rangle=t\langle a,x\rangle\leq tb$ for $x\in C$, with equality for $x=x_0$.
:::

(sec-support-functions-sublinear)=
## Sublinear functions

A function $p\colon E\to\mathbb{R}$ is sublinear if $p(tu)=t\,p(u)$ and $p(u+v)\leq p(u)+p(v)$ for all $u,v\in E$ and all real numbers $t>0$, as in {prf:ref}`thm-hahn-banach-sublinear`. By {prf:ref}`prop-properties-of-support-functions` the support function of a nonempty bounded set is sublinear. The next theorem says that there are no other sublinear functions on $E$.

:::{prf:theorem} Sublinear functions are support functions
:label: thm-sublinear-functions-are-support-functions

Let $E$ be a Euclidean space, and let $p\colon E\to\mathbb{R}$ be a sublinear function. Then the set
$$
K=\{x\in E:\langle u,x\rangle\leq p(u)\text{ for all }u\in E\}
$$
is nonempty, compact, and convex, and $h_K=p$. It is the only nonempty closed convex subset of $E$ with the support function $p$.
:::

:::{prf:proof}
We have $p(0)=p(2\cdot0)=2p(0)$, so $p(0)=0$. Let $v\in E$. We show that there is $x\in K$ with $\langle v,x\rangle=p(v)$. On the subspace $G=\{tv:t\in\mathbb{R}\}$ let $g(tv)=t\,p(v)$. This is a well-defined linear functional, also for $v=0$, because $p(0)=0$. We have $g\leq p$ on $G$. For $t\geq0$ this holds because $p(tv)=t\,p(v)$. For $t<0$ we have
$$
0=p(0)\leq p(tv)+p(-tv)=p(tv)-t\,p(v),
$$
and so $g(tv)=t\,p(v)\leq p(tv)$. By {prf:ref}`thm-hahn-banach-sublinear` there is a linear functional $f$ on $E$ with $f\leq p$ and $f(v)=p(v)$. It is continuous, because the norm $\|u\|+|f(u)|$ on $E$ is equivalent to $\|u\|$ by {prf:ref}`thm-finite-dimensional-norms`. The space $E$ is a Hilbert space by {prf:ref}`prop-finite-orthonormal-bases` (1), so by {prf:ref}`thm-riesz-frechet` there is $x\in E$ with $f(u)=\langle u,x\rangle$ for all $u\in E$. Then $x\in K$ and $\langle v,x\rangle=p(v)$.

In particular $K$ is not empty. By the definition of $K$ we have $h_K\leq p$, and the points $x$ just found show that $h_K(v)\geq p(v)$ for all $v\in E$. So $h_K=p$. The set $K$ is an intersection of sets $\{x:\langle u,x\rangle\leq p(u)\}$, which are convex, and closed by {prf:ref}`prop-cauchy-schwarz`. It is bounded by {prf:ref}`prop-properties-of-support-functions` (3), since $h_K$ is finite. The space $E$ is isometric to some $\mathbb{R}^n$ by {prf:ref}`prop-cartesian-coordinates`, and so $K$ is compact by {prf:ref}`thm-heine-borel` (3); in dimension $0$ this is clear. The uniqueness is {prf:ref}`thm-closed-convex-sets-and-support-functions` (2).
:::

:::{prf:corollary} Compact convex sets and sublinear functions
:label: cor-compact-convex-sets-and-sublinear-functions

Let $E$ be a Euclidean space. The map $K\mapsto h_K$ is a bijection from the set of the nonempty compact convex subsets of $E$ onto the set of the sublinear functions $E\to\mathbb{R}$. For nonempty compact convex sets $K,L\subseteq E$ and a real number $r\geq0$, the sets $K+L$ and $rK$ are nonempty, compact, and convex, and
$$
K\subseteq L\text{ if and only if }h_K\leq h_L,\qquad h_{K+L}=h_K+h_L,\qquad h_{rK}=r\,h_K.
$$
:::

:::{prf:proof}
Compact subsets of $E$ are closed by {prf:ref}`thm-compact-sets-hausdorff` (2) and bounded by {prf:ref}`prop-bounded-sets` (4). So $h_K$ is finite and sublinear by {prf:ref}`prop-properties-of-support-functions` (1) and (3). The map is injective by {prf:ref}`thm-closed-convex-sets-and-support-functions` (2) and surjective by {prf:ref}`thm-sublinear-functions-are-support-functions`.

The set $K+L$ is convex by {prf:ref}`prop-sum-convex`. It is compact by {prf:ref}`thm-compact-metric-spaces`, because every sequence $(x_k+y_k)$ with $x_k\in K$ and $y_k\in L$ has a subsequence along which $(x_k)$ converges in $K$ and $(y_k)$ converges in $L$. The set $rK$ is convex, because $a(rx)+b(ry)=r(ax+by)$, and it is compact by {prf:ref}`prop-compact-sets` (3), as the image of $K$ under a continuous map. The equivalence is {prf:ref}`thm-closed-convex-sets-and-support-functions` (2), and the two equations are {prf:ref}`prop-operations-and-support-functions` (1) and (2).
:::

For example, the maximum of two finite sublinear functions $h_K$ and $h_L$ is sublinear, and by {prf:ref}`prop-operations-and-support-functions` (4) it belongs to the closed convex hull of $K\cup L$. Every norm on $E$ is sublinear, so it is the support function of a compact convex set.

(sec-support-functions-width)=
## Width

:::{prf:definition} Width in a direction
:label: def-width-of-a-set

Let $C$ be a nonempty bounded subset of a Euclidean space $E$, and let $u\in E$ be a unit vector. The *width* of $C$ in the direction $u$ is the real number
$$
w_C(u)=h_C(u)+h_C(-u).
$$
:::

The support functions of bounded sets are finite by {prf:ref}`prop-properties-of-support-functions` (3), so the width is a real number. A Euclidean space of dimension $0$ has no unit vectors.

:::{prf:proposition} Properties of the width
:label: prop-properties-of-the-width

Let $C$ and $D$ be nonempty bounded subsets of a Euclidean space $E$, and let $u,v\in E$ be unit vectors.

1. We have $w_C(u)=\sup\{\langle u,x-y\rangle:x,y\in C\}\geq0$ and $w_C(-u)=w_C(u)$.
2. The supporting hyperplanes $H_C(u)$ and $H_C(-u)$ are parallel or equal, the set $C$ lies between them, and $w_C(u)$ is the least distance between a point of $H_C(u)$ and a point of $H_C(-u)$.
3. The sets $C$ and $\overline{\operatorname{conv}}(C)$ have the same width in the direction $u$. If $C\subseteq D$, then $w_C(u)\leq w_D(u)$. Moreover $w_{C+D}(u)=w_C(u)+w_D(u)$, and $w_{rC}(u)=|r|\,w_C(u)$ for every real number $r$.
4. Let $F$ be a Euclidean space, and let $f\colon E\to F$ be an isometric map with the linear part $U$, so that $f(x)=f(0)+Ux$ for $x\in E$. Then $w_{f(C)}(Uu)=w_C(u)$.
5. We have $|w_C(u)-w_C(v)|\leq\operatorname{diam}(C)\,\|u-v\|$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-operations-and-support-functions` (1) and (2) the width $w_C(u)$ is the value at $u$ of the support function of the set $C-C=\{x-y:x,y\in C\}$. This set contains $0$. The equation $w_C(-u)=w_C(u)$ is clear from the definition.

(2) Let $a=h_C(u)$ and $b=-h_C(-u)$. Then $H_C(u)=\{x:\langle u,x\rangle=a\}$ and $H_C(-u)=\{y:\langle u,y\rangle=b\}$, and $b\leq\langle u,x\rangle\leq a$ for all $x\in C$. We have $a-b=w_C(u)\geq0$ by (1). For $x\in H_C(u)$ and $y\in H_C(-u)$ {prf:ref}`prop-cauchy-schwarz` gives $\|x-y\|\geq\langle u,x-y\rangle=a-b$. There is equality for $x=au$ and $y=bu$.

(3) The support function of $\overline{\operatorname{conv}}(C)$ is $h_C$ by {prf:ref}`prop-properties-of-support-functions` (2). It is finite, so $\overline{\operatorname{conv}}(C)$ is bounded by {prf:ref}`prop-properties-of-support-functions` (3), and it has the same width as $C$. The second statement follows from (1). The set $C+D$ is bounded, and the equation for it is {prf:ref}`prop-operations-and-support-functions` (1). By {prf:ref}`prop-operations-and-support-functions` (2) we have $w_{rC}(u)=r\,w_C(u)$ for $r\geq0$ and $w_{-C}(u)=w_C(-u)=w_C(u)$.

(4) The map $f$ has this form by {prf:ref}`thm-isometric-maps-affine`, which also gives $\langle Uu,Uz\rangle=\langle u,z\rangle$ for $z\in E$. So $Uu$ is a unit vector, and $\langle Uu,f(x)-f(y)\rangle=\langle u,x-y\rangle$ for $x,y\in C$. The claim follows from (1).

(5) The supremum of the norms of the elements of $C-C$ is $\operatorname{diam}(C)$. So this is {prf:ref}`prop-properties-of-support-functions` (3) for the set $C-C$.
:::

:::{prf:theorem} The greatest width is the diameter
:label: thm-greatest-width-is-the-diameter

Let $E$ be a Euclidean space of dimension at least $1$, and let $C\subseteq E$ be nonempty and bounded. The width of $C$ has a greatest value and a least value on the set of the unit vectors of $E$.

1. The greatest width of $C$ is $\operatorname{diam}(C)$.
2. If $x$ and $y$ are different points of $C$ with $\|x-y\|=\operatorname{diam}(C)$, then the width of $C$ in the direction $u=\|x-y\|^{-1}(x-y)$ is $\operatorname{diam}(C)$, and the hyperplanes through $x$ and through $y$ that are perpendicular to $x-y$ are the supporting hyperplanes $H_C(u)$ and $H_C(-u)$.
3. The least width of $C$ is $0$ if and only if $C$ is contained in a hyperplane of $E$.
:::

:::{prf:proof}
The set $S$ of the unit vectors is not empty, and it is closed and bounded. The space $E$ is isometric to some $\mathbb{R}^n$ by {prf:ref}`prop-cartesian-coordinates`, so $S$ is compact by {prf:ref}`thm-heine-borel` (3). The function $w_C$ is continuous on $S$ by {prf:ref}`prop-properties-of-the-width` (5). So it has a greatest and a least value by {prf:ref}`thm-extreme-values`.

(1) For $u\in S$ and $x,y\in C$ we have $\langle u,x-y\rangle\leq\|x-y\|\leq\operatorname{diam}(C)$ by {prf:ref}`prop-cauchy-schwarz`. So $w_C(u)\leq\operatorname{diam}(C)$ by {prf:ref}`prop-properties-of-the-width` (1). Conversely let $m$ be the greatest width, and let $x,y\in C$ be different points. For $u=\|x-y\|^{-1}(x-y)$ we have $\|x-y\|=\langle u,x-y\rangle\leq w_C(u)\leq m$. Since $m\geq0$, this gives $\operatorname{diam}(C)\leq m$.

(2) We have $\operatorname{diam}(C)=\langle u,x\rangle+\langle-u,y\rangle\leq h_C(u)+h_C(-u)=w_C(u)\leq\operatorname{diam}(C)$ by (1). Since $\langle u,x\rangle\leq h_C(u)$ and $\langle-u,y\rangle\leq h_C(-u)$, there is equality in both cases. So $x\in H_C(u)$ and $y\in H_C(-u)$.

(3) By {prf:ref}`prop-properties-of-the-width` (1) we have $w_C(u)=0$ if and only if $\langle u,x\rangle=\langle u,y\rangle$ for all $x,y\in C$, that is, if and only if $C$ is contained in a hyperplane with the normal vector $u$.
:::

If $C$ is compact, then the function $(x,y)\mapsto\|x-y\|$ attains its supremum on $C\times C$, and so points as in item (2) exist unless $C$ has only one point.

:::{prf:example} Widths
:label: ex-widths

Let $E$ be a Euclidean space of dimension at least $1$, and let $u\in E$ be a unit vector.

1. The closed ball $B[a,r]$ with $a\in E$ and $r\geq0$ has the width $2r$ in every direction, by {prf:ref}`ex-support-functions` (2).
2. The segment with the endpoints $a$ and $b$ has the width $|\langle u,b-a\rangle|$ in the direction $u$, by {prf:ref}`ex-support-functions` (1).
3. Let $n\geq1$. The cube $[0,1]^n$ in $\mathbb{R}^n$ is a translate of $\frac12[-1,1]^n$, so by {prf:ref}`ex-support-functions` (3) and {prf:ref}`prop-properties-of-the-width` (3) its width in the direction $u$ is $|u_1|+\dots+|u_n|$. Since $|u_i|\leq1$, this number is at least $u_1^2+\dots+u_n^2=1$, and it is $1$ for the vectors of the standard basis. By {prf:ref}`prop-cauchy-schwarz` it is at most $\sqrt n$, and it is $\sqrt n$ for the vector whose coordinates are all $1/\sqrt n$. So the least width of the cube is $1$, and the greatest width is $\sqrt n$, the length of a diagonal.
:::

(sec-support-functions-mean-width)=
## Mean width

Let $E$ be a Euclidean space of dimension $n\geq1$, and let $S_E$ be the set of its unit vectors. Let $\lambda_E$ be the Haar measure of {prf:ref}`prop-volume-in-euclidean-vector-spaces` (1), for which the cube spanned by an orthonormal basis has the measure $1$, and let $\sigma_E$ be the surface measure of $S_E$ that belongs to $\lambda_E$ ({prf:ref}`def-surface-measure-of-unit-sphere`).

:::{prf:proposition} Invariant probability measure on the unit sphere
:label: prop-invariant-probability-measure-on-the-sphere

Let $E$ and $F$ be Euclidean spaces of the same dimension $n\geq1$ with the unit spheres $S_E$ and $S_F$, and let $\sigma_E$ and $\sigma_F$ be the surface measures that belong to $\lambda_E$ and $\lambda_F$.

1. The measure $\overline{\sigma}_E=\sigma_E(S_E)^{-1}\sigma_E$ is a probability measure on the Borel sets of $S_E$, and every nonempty relatively open subset of $S_E$ has positive measure.
2. If $U\colon E\to F$ is a linear isometry, then the image of $\overline{\sigma}_E$ under the map $S_E\to S_F$, $x\mapsto Ux$, is $\overline{\sigma}_F$. In particular $\overline{\sigma}_E$ is invariant under all linear isometries $E\to E$, and among them under $x\mapsto-x$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-integration-in-polar-coordinates` (1) the measure $\sigma_E$ is finite and positive on the nonempty relatively open subsets of $S_E$. One of them is $S_E$.

(2) The map $U$ is bijective, and it restricts to a homeomorphism from $S_E$ onto $S_F$. Let $A$ be a Borel subset of $S_E$. Then
$$
\{ry:0<r<1,\ y\in U(A)\}=U(\{rx:0<r<1,\ x\in A\}),
$$
and by {prf:ref}`prop-volume-in-euclidean-vector-spaces` (2) the measure of the right side for $\lambda_F$ is the measure of $\{rx:0<r<1,\ x\in A\}$ for $\lambda_E$. So $\sigma_F(U(A))=\sigma_E(A)$. In particular $\sigma_F(S_F)=\sigma_E(S_E)$, and the claim follows.
:::

:::{prf:definition} Mean width
:label: def-mean-width

Let $E$ be a Euclidean space of dimension $n\geq1$, and let $C\subseteq E$ be nonempty and bounded. The *mean width* of $C$ in $E$ is
$$
b_E(C)=\int_{S_E}w_C(u)\,d\overline{\sigma}_E(u).
$$
:::

The function $w_C$ is continuous and nonnegative on $S_E$, and its values are at most $\operatorname{diam}(C)$. So the integral exists and is finite. The name is also used for the mean value of $h_C$ on the unit sphere, which by the next theorem is one half of the mean width of this page.

:::{prf:theorem} Properties of the mean width
:label: thm-properties-of-the-mean-width

Let $E$ be a Euclidean space of dimension $n\geq1$, and let $C$ and $D$ be nonempty bounded subsets of $E$.

1. We have $b_E(C)=2\int_{S_E}h_C(u)\,d\overline{\sigma}_E(u)$.
2. The sets $C$ and $\overline{\operatorname{conv}}(C)$ have the same mean width. If $C\subseteq D$, then $b_E(C)\leq b_E(D)$.
3. We have $b_E(C+D)=b_E(C)+b_E(D)$, and $b_E(rC)=|r|\,b_E(C)$ for every real number $r$.
4. If $F$ is a Euclidean space of dimension $n$ and $f\colon E\to F$ is an isometric map, then $b_F(f(C))=b_E(C)$. In particular the mean width is invariant under all isometries of $E$.
5. A closed ball of radius $r\geq0$ in $E$ has the mean width $2r$.
6. We have $0\leq b_E(C)\leq\operatorname{diam}(C)$. Moreover $b_E(C)=0$ if and only if $C$ has only one point, and $b_E(C)=\operatorname{diam}(C)$ if and only if $C$ has the same width in all directions.
:::

:::{prf:proof}
All functions below are continuous and bounded on the unit spheres, so they are integrable by {prf:ref}`prop-rules-for-integrable-functions` (4).

(1) By {prf:ref}`prop-invariant-probability-measure-on-the-sphere` (2) for the map $u\mapsto-u$ and {prf:ref}`prop-integrable-for-derived-measures` (1), the functions $h_C(u)$ and $h_C(-u)$ have the same integral. The sum of the two functions is $w_C$.

(2) and (3) follow from {prf:ref}`prop-properties-of-the-width` (3) and {prf:ref}`prop-rules-for-integrable-functions` (1) and (3).

(4) By {prf:ref}`thm-isometric-maps-affine` we have $f(x)=f(0)+Ux$ with a linear map $U\colon E\to F$ that preserves the inner products. It is injective, and so it is bijective, since the dimensions are equal. By {prf:ref}`prop-invariant-probability-measure-on-the-sphere` (2) and {prf:ref}`prop-integrals-for-derived-measures` (1) we have
$$
b_F(f(C))=\int_{S_F}w_{f(C)}(v)\,d\overline{\sigma}_F(v)=\int_{S_E}w_{f(C)}(Uu)\,d\overline{\sigma}_E(u).
$$
The last integral is $b_E(C)$, because $w_{f(C)}(Uu)=w_C(u)$ by {prf:ref}`prop-properties-of-the-width` (4).

(5) The width is $2r$ in every direction by {prf:ref}`ex-widths` (1), and $\overline{\sigma}_E(S_E)=1$.

(6) The inequalities follow from $0\leq w_C\leq\operatorname{diam}(C)$, which holds by {prf:ref}`prop-properties-of-the-width` (1) and {prf:ref}`thm-greatest-width-is-the-diameter` (1). Let $c$ be one of the constants $0$ and $\operatorname{diam}(C)$. If $w_C(u)\neq c$ for some $u\in S_E$, then this holds on a nonempty relatively open subset of $S_E$, which has positive measure by {prf:ref}`prop-invariant-probability-measure-on-the-sphere` (1). By the case of equality in {prf:ref}`prop-rules-for-integrable-functions` (3) we then have $b_E(C)\neq c$. So $b_E(C)=c$ if and only if $w_C$ is the constant function $c$. For $c=0$ this means that $\operatorname{diam}(C)=0$, by {prf:ref}`thm-greatest-width-is-the-diameter` (1). If $w_C$ is any constant function, then its value is $\operatorname{diam}(C)$ by the same theorem.
:::

The mean width depends on the space in which it is formed. A segment of length $\ell>0$ in a space of dimension $1$ has the mean width $\ell$. In a space of dimension at least $2$ its width is $0$ in the directions that are perpendicular to it, so by item (6) its mean width is less than $\ell$.

% history

Flåm and Greco describe the work of Minkowski on convexity in the light of modern convex analysis. According to them it was Minkowski who introduced the support function, under the name *Stützebenenfunktion*, in works that are printed in the second volume of his collected works {cite:p}`Minkowski1911`. At first he required the origin to be an interior point of the set, and later he dropped this condition (Section 7 of {cite}`FlamGreco2009`).

Fenchel treated support functions of arbitrary point sets in $\mathbb{R}^n$ in his lectures at Princeton in 1951. He defined them on the convex cone of the vectors for which the supremum is finite, and he showed that two sets have the same support function if and only if their closed convex hulls are equal (Chapter III, Section 1 of {cite}`Fenchel1953`). The lecture notes of Hug and Weil contain most of the results on support functions of this page (Section 2.3 of {cite}`HugWeil2011`). They characterise the support functions of all nonempty closed convex sets, with values in $(-\infty,\infty]$, and prove this with conjugate functions. The proof of {prf:ref}`thm-sublinear-functions-are-support-functions` in the text treats finite functions and uses the Hahn–Banach theorem instead.

Mushkarov, Nikolov, and Thomas define the width of a compact convex set with nonempty interior by the distance of its supporting hyperplanes, recall that its greatest value is the diameter, and study the Lipschitz constants of the width (Section 1 of {cite}`MushkarovNikolovThomas2026`). The normalisation of the mean width is not uniform in the literature. For example, Artstein-Avidan and Florentin take the mean value of the support function, which is one half of the mean width of this page (Section 1 of {cite}`ArtsteinAvidanFlorentin2025`).

% formalisation-note

The formalisation links on this page point to Tau Ceti, to the files `SupportFunction.lean`, `Width.lean`, and `MeanWidth.lean` of the folder `TauCeti/Analysis/Convex` and the file `TauCeti/Probability/Distributions/Uniform/Sphere/Basic.lean` (all by the Tau Ceti contributors). There the support function of a set is defined for a bilinear pairing of two real vector spaces, with values in the extended real numbers, and a second function with real values has the value $0$ where the supremum is infinite. {prf:ref}`thm-sublinear-functions-are-support-functions`, the rule for images under arbitrary linear maps in {prf:ref}`prop-operations-and-support-functions`, and the statements on the least width were not found in these files.
