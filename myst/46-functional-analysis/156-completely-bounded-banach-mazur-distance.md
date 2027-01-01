(sec-completely-bounded-banach-mazur-distance)=
# The completely bounded Banach–Mazur distance

The completely bounded Banach–Mazur distance measures how far two operator spaces of the same finite dimension are from being completely
isometric. It compares the norms of all matrices over the two spaces at once. If the matrices of each size are compared separately, one gets
a weaker topology, for which the set of all operator spaces of a given dimension is compact.

For example, the first column $C_n$ and the first row $R_n$ of the matrix algebra $M_n$ are both isometric to the Hilbert space
$\mathbb{C}^n$. On matrices of size $k$ the best linear bijection between them has distortion $\min\{k,n\}$. So their completely bounded
Banach–Mazur distance is $n$, and it is already seen on matrices of size $n$ ({prf:ref}`ex-column-row-distance`).

This page contains, as its main results, the formula for the distance of two homogeneous Hilbertian operator spaces, which says that every
linear map that takes an orthonormal basis to an orthonormal basis is optimal ({prf:ref}`thm-homogeneous-distance`), the compactness of the
weak topology and the completeness of the strong metric on the sets of the operator spaces, of the operator systems, and of the homogeneous
Hilbertian spaces of dimension $n$ ({prf:ref}`prop-weak-operator-spaces`), the description of weak convergence by bases
({prf:ref}`prop-marked-bases`), and the convergence in the completely bounded norm of the maps that match such bases when the spaces
converge strongly ({prf:ref}`lem-marked-maps`).

It also contains the definitions of the distance and of its levels ({prf:ref}`def-cb-banach-mazur` and {prf:ref}`def-level-distances`) and
their elementary rules ({prf:ref}`prop-level-distances`), Auerbach's lemma and a form of it for operator systems ({prf:ref}`lem-auerbach`
and {prf:ref}`lem-auerbach-operator-system`), homogeneous Hilbertian spaces and their unitary maps ({prf:ref}`def-homogeneous-hilbertian`
and {prf:ref}`lem-homogeneous-unitaries`), the invariance of the distances under duality ({prf:ref}`prop-duality-isometry`), the marked
bases ({prf:ref}`def-marked-bases`) and their limits ({prf:ref}`lem-marked-limits`), sets that are separable in the strong topology
({prf:ref}`prop-strongly-separable-subspaces`), and the dimensions one and two ({prf:ref}`prop-small-operator-spaces`).

**Conventions.** Linear spaces are complex, unless real spaces are mentioned. Operator spaces, their matrix norms, and operator systems are
those of {prf:ref}`def-operator-space` and {prf:ref}`def-operator-system`. For a linear map $u\colon E\to F$ let $u_k\colon M_k(E)\to
M_k(F)$ be the map that applies $u$ to every entry. For $a\in M_k$ and $x\in E$ let $a\otimes x\in M_k(E)$ be the matrix with the entries
$a_{pq}x$. The matrix units of $M_k$ are denoted by $e_{pq}$. If $e_1,\dots,e_n$ is a basis of a linear space, then $e_1^*,\dots,e_n^*$ are
its coordinate functionals, and not adjoints in a C*-algebra. Inner products are linear in the first variable. Every linear map between
operator spaces of finite dimension is completely bounded ({prf:ref}`prop-finite-dimensional-cb`).

(sec-cb-distance-levels)=
## The distance and its levels

:::{prf:definition} Completely bounded Banach–Mazur distance
:label: def-cb-banach-mazur

Let $n\geq1$.

1. Let $OS_n$ be the set of the operator spaces of dimension $n$, where two spaces are identified if there is a completely isometric
   isomorphism between them. An *admissible* bijection between two points $E$ and $F$ of $OS_n$ is a linear bijection $R\colon E\to F$.
1. Let $OSy_n$ be the set of the operator systems of dimension $n$, where two systems $E$ and $F$ are identified if there is a completely
   isometric isomorphism $R\colon E\to F$ with $R(1)=1$. An *admissible* bijection between two points $E$ and $F$ of $OSy_n$ is a linear
   bijection $R\colon E\to F$ with $R(1)=1$.

Let $\mathcal{X}$ be $OS_n$ or $OSy_n$, and let $E,F\in\mathcal{X}$. The *completely bounded Banach–Mazur distance* of $E$ and $F$ is

$$
d_{\mathrm{cb}}(E,F)=\inf\bigl\{\|R\|_{\mathrm{cb}}\|R^{-1}\|_{\mathrm{cb}}:R\colon E\to F\text{ an admissible bijection}\bigr\}.
$$

The *strong topology* of $\mathcal{X}$ is the topology for which a set $U\subseteq\mathcal{X}$ is open if and only if for every $E\in U$
there is $c>1$ such that $U$ contains all $F\in\mathcal{X}$ with $d_{\mathrm{cb}}(E,F)<c$.

We use the same letter for an operator space and for its class. The class of an operator space of dimension $n$ contains the space
$\mathbb{C}^n$ with suitable norms on the spaces $M_k(\mathbb{C}^n)$, $k\geq1$, so $OS_n$ is a set, and in the same way $OSy_n$ is a set.
The distance is finite by {prf:ref}`prop-finite-dimensional-cb`, and it depends only on the classes of $E$ and $F$ by
{prf:ref}`prop-cb-norm-operator-spaces`(3). An operator system is also an operator space, and its distance to another system as a point of
$OSy_n$ is at least the distance of the two as points of $OS_n$. For operator systems $d_{\mathrm{cb}}$ is the distance of $OSy_n$, unless
something else is said.
:::

:::{prf:definition} Level distances and weak topology
:label: def-level-distances

Let $n\geq1$, let $\mathcal{X}$ be $OS_n$ or $OSy_n$, and let $E,F\in\mathcal{X}$. For $k\geq1$ let

$$
d_k(E,F)=\inf\bigl\{\|R_k\|\,\|(R^{-1})_k\|:R\colon E\to F\text{ an admissible bijection}\bigr\},
$$

where $R_k\colon M_k(E)\to M_k(F)$ applies $R$ to every entry, and let

$$
\delta_w(E,F)=\sum_{k=1}^\infty2^{-k}\log d_k(E,F).
$$

For an admissible bijection $R$ the map $(R^{-1})_kR_k$ is the identity of $M_k(E)$, and $\|R_k\|\leq\|R_{k+1}\|\leq\|R\|_{\mathrm{cb}}$
({prf:ref}`prop-cb-norm-operator-spaces`(1)), and the same holds for $R^{-1}$. Hence

$$
1\leq d_1(E,F)\leq d_2(E,F)\leq\dotsb\leq d_{\mathrm{cb}}(E,F),
$$ (eq-levels-increase)

and the series converges. The *weak topology* of $\mathcal{X}$ is the topology for which a set $U\subseteq\mathcal{X}$ is open if and only
if for every $E\in U$ there are $k\geq1$ and $c>1$ such that $U$ contains all $F\in\mathcal{X}$ with $d_k(E,F)<c$. By
{eq}`eq-levels-increase` the intersection of two such sets is again of this kind.
:::

Upper bounds for the distances come from good bases.

:::{prf:lemma} Auerbach's lemma
:label: lem-auerbach

Every finite-dimensional normed space over $\mathbb{R}$ or $\mathbb{C}$ has a basis $e_1,\dots,e_n$ with $\|e_j\|=1$ and $\|e_j^*\|=1$ for
all $j\leq n$, where $e_1^*,\dots,e_n^*$ are the coordinate functionals of the basis.
:::

:::{prf:proof}
Let $E$ be the space, let $n$ be its dimension, let $\mathbb{F}$ be the field of the scalars, and let $B$ be the closed unit ball of $E$.
For $n=0$ there is nothing to prove. Let $n\geq1$. Fix a linear bijection $E\to\mathbb{F}^n$, and for $x_1,\dots,x_n\in E$ let
$D(x_1,\dots,x_n)$ be the determinant of the matrix whose columns are the images of $x_1,\dots,x_n$. The function $D$ is linear in every
variable, it is $0$ if two of the vectors are equal ({prf:ref}`thm-determinant-alternating-form`(1)), and it is different from $0$ if and
only if $x_1,\dots,x_n$ is a basis ({prf:ref}`cor-invertible-matrices`). By {prf:ref}`thm-finite-dimensional-norms` the ball $B$ is compact
and $D$ is continuous. So $|D|$ has a maximum on $B^n$, at a point $(e_1,\dots,e_n)$ say. The maximum is positive, because $E$ has a basis,
and its vectors can be multiplied by positive numbers so that they belong to $B$. So $e_1,\dots,e_n$ is a basis of $E$.

Let $x\in B$ and $j\leq n$. We replace $e_j$ by $x=\sum_le_l^*(x)e_l$ in $D(e_1,\dots,e_n)$. The value of $D$ becomes
$e_j^*(x)D(e_1,\dots,e_n)$, and its modulus is at most $|D(e_1,\dots,e_n)|$. So $|e_j^*(x)|\leq1$. Hence $\|e_j^*\|\leq1$, and
$1=e_j^*(e_j)\leq\|e_j^*\|\,\|e_j\|\leq1$ gives $\|e_j^*\|=\|e_j\|=1$.
:::

:::{prf:lemma} Bases of operator systems
:label: lem-auerbach-operator-system

Let $E$ be an operator system of finite dimension $n$. Then $E$ has a basis $e_1,\dots,e_n$ of self-adjoint elements with $e_1=1$ such that
$\|e_j\|=1$ for all $j\leq n$, and its coordinate functionals $e_1^*,\dots,e_n^*$ satisfy $\|e_1^*\|\leq n$ and $\|e_j^*\|\leq1$ for $2\leq
j\leq n$.
:::

:::{prf:proof}
Let $V$ be the real linear space of the self-adjoint elements of $E$. Every $x\in E$ is $\frac12(x+x^*)+i\,\frac1{2i}(x-x^*)$, and $V\cap
iV=\{0\}$. So the real dimension of $V$ is $n$, and every real basis of $V$ is a complex basis of $E$. Let $W=V/\mathbb{R}1$ with the
quotient norm, a real normed space of dimension $n-1$, and let $w_2,\dots,w_n$ be a basis of $W$ as in {prf:ref}`lem-auerbach`. For $y\in V$
the function $t\mapsto\|y+t1\|$ on $\mathbb{R}$ is continuous and tends to $\infty$ for $|t|\to\infty$, so it has a minimum. Hence for
$2\leq j\leq n$ there is $e_j\in V$ whose class is $w_j$ with $\|e_j\|=\|w_j\|=1$. Let $e_1=1$. Then $\|e_1\|=1$, because $1\neq0$, and
$e_1,\dots,e_n$ is a basis of $V$.

Let $x\in V$. For $j\geq2$ the number $e_j^*(x)$ is the coordinate of the class of $x$ at $w_j$, so it is real and $|e_j^*(x)|\leq\|x\|$.
From $e_1^*(x)1=x-\sum_{j\geq2}e_j^*(x)e_j$ it follows that $e_1^*(x)$ is real and $|e_1^*(x)|\leq\|x\|+(n-1)\|x\|=n\|x\|$.

Now let $x\in E$ and $j\leq n$. Choose $\lambda\in\mathbb{C}$ with $|\lambda|=1$ and $\lambda e_j^*(x)=|e_j^*(x)|$. Write $\lambda x=y+iz$
with $y,z\in V$. Since $e_j^*(y)$ and $e_j^*(z)$ are real and $e_j^*(y)+ie_j^*(z)=|e_j^*(x)|$, we have $|e_j^*(x)|=e_j^*(y)$. Moreover
$y=\frac12(\lambda x+(\lambda x)^*)$, so $\|y\|\leq\|x\|$. The bounds for $y\in V$ give $|e_1^*(x)|\leq n\|x\|$ and $|e_j^*(x)|\leq\|x\|$
for $j\geq2$.
:::

:::{prf:proposition} Rules for the distances
:label: prop-level-distances

Let $n\geq1$, let $\mathcal{X}$ be $OS_n$ or $OSy_n$, and let $E,F,G\in\mathcal{X}$. Let $d$ be $d_{\mathrm{cb}}$ or one of the functions
$d_k$, $k\geq1$.

1. $d(E,F)=d(F,E)\geq1$ and $d(E,G)\leq d(E,F)\,d(F,G)$.
1. The infimum in the definition of $d(E,F)$ is attained by an admissible bijection.
1. $d_{\mathrm{cb}}(E,F)=\sup_{k\geq1}d_k(E,F)$.
1. $d_{\mathrm{cb}}(E,F)\leq n^2$ if $\mathcal{X}=OS_n$, and $d_{\mathrm{cb}}(E,F)\leq(2n-1)^2$ if $\mathcal{X}=OSy_n$.
1. The functions $\log d_{\mathrm{cb}}$ and $\delta_w$ are metrics on $\mathcal{X}$, and $\delta_w\leq\log d_{\mathrm{cb}}$. The topology of
   $\log d_{\mathrm{cb}}$ is the strong topology, and the topology of $\delta_w$ is the weak topology. In particular the weak topology is
   coarser than the strong topology. A sequence $(E_r)_{r\geq1}$ in $\mathcal{X}$ converges to $E$ in the weak topology if and only if
   $d_k(E_r,E)\to1$ for every $k\geq1$.
:::

:::{prf:proof}
For linear maps $u$ between finite-dimensional operator spaces let $N(u)=\|u\|_{\mathrm{cb}}$ if $d=d_{\mathrm{cb}}$, and $N(u)=\|u_k\|$ if
$d=d_k$. Then $\|u\|\leq N(u)$ and $N(vu)\leq N(v)N(u)$, and $N$ is a norm on the space $L(E,F)$ of the linear maps $E\to F$. This space has
finite dimension, so $N$ is continuous on it ({prf:ref}`thm-finite-dimensional-norms`).

(1) The inverse of an admissible bijection and the composition of two admissible bijections are admissible. This gives the symmetry and the
inequality for $d(E,G)$. The bound $d\geq1$ is in {eq}`eq-levels-increase`.

(4) Let $E,F\in OS_n$, let $e_1,\dots,e_n$ and $f_1,\dots,f_n$ be bases of $E$ and $F$ as in {prf:ref}`lem-auerbach`, and let $R\colon E\to
F$ be the linear map with $R(e_j)=f_j$. By {prf:ref}`prop-finite-dimensional-cb`, $\|R\|_{\mathrm{cb}}\leq\sum_j\|e_j^*\|\,\|f_j\|=n$, and
in the same way $\|R^{-1}\|_{\mathrm{cb}}\leq n$. If $E,F\in OSy_n$, we use bases as in {prf:ref}`lem-auerbach-operator-system`. Then
$R(1)=1$, and both norms are at most $n+(n-1)$.

For (2) and (3) we use two remarks. (a) Let $R_r\colon E\to F$, $r\geq1$, be admissible bijections with $\sup_r\|R_r\|<\infty$ and
$\sup_r\|R_r^{-1}\|<\infty$. Then there is an admissible bijection $R$ such that $R_r\to R$ in $L(E,F)$ and $R_r^{-1}\to R^{-1}$ in $L(F,E)$
along a subsequence. In fact bounded sequences in these spaces have convergent subsequences. If $R_r\to R$ and $R_r^{-1}\to Q$ along a
subsequence, then $QR$ and $RQ$ are the identity maps, so $Q=R^{-1}$. If $R_r(1)=1$ for all $r$, then $R(1)=1$. (b) For every admissible
bijection $R\colon E\to F$ there is an admissible bijection $R'$, a positive multiple of $R$, with

$$
\max\{N(R'),N(R'^{-1})\}\leq N(R')N(R'^{-1})=N(R)N(R^{-1}).
$$

In $OS_n$ let $R'=N(R)^{-1}R$. Then $N(R')=1$, which is at most $N(R)N(R^{-1})$, and $N(R'^{-1})=N(R)N(R^{-1})$. In $OSy_n$ let $R'=R$. Then
$N(R)\geq\|R(1)\|=1$ and $N(R^{-1})\geq1$, and the inequalities follow.

(2) Let $R_r$ be admissible bijections with $N(R_r)N(R_r^{-1})\to d(E,F)$. By (b) we can choose them such that the numbers $N(R_r)$ and
$N(R_r^{-1})$ are bounded, and then so are $\|R_r\|$ and $\|R_r^{-1}\|$. If $R$ is as in (a), then $N(R)N(R^{-1})=d(E,F)$, because $N$ is
continuous.

(3) Let $c=\sup_kd_k(E,F)$. By {eq}`eq-levels-increase`, $c\leq d_{\mathrm{cb}}(E,F)<\infty$. For $r\geq1$ let $R_r$ be an admissible
bijection with $\|(R_r)_r\|\,\|(R_r^{-1})_r\|=d_r(E,F)$, and by (b) such that both factors are at most $d_r(E,F)\leq c$. Let $R$ be as in
(a). Let $k\geq1$. For $r\geq k$ we have

$$
\|(R_r)_k\|\,\|(R_r^{-1})_k\|\leq\|(R_r)_r\|\,\|(R_r^{-1})_r\|\leq c.
$$

In the limit along the subsequence $\|R_k\|\,\|(R^{-1})_k\|\leq c$. Both factors increase with $k$ to $\|R\|_{\mathrm{cb}}$ and
$\|R^{-1}\|_{\mathrm{cb}}$. So $d_{\mathrm{cb}}(E,F)\leq\|R\|_{\mathrm{cb}}\|R^{-1}\|_{\mathrm{cb}}\leq c$.

(5) By (1) the functions $\log d_{\mathrm{cb}}$ and $\log d_k$ are non-negative and symmetric, and they satisfy the triangle inequality. So
does $\delta_w$. Since $\sum_k2^{-k}=1$, {eq}`eq-levels-increase` gives $\delta_w\leq\log d_{\mathrm{cb}}$. The distances of $E$ to itself
are $1$, by the identity map. Let $\delta_w(E,F)=0$ or $\log d_{\mathrm{cb}}(E,F)=0$. Then $d_k(E,F)=1$ for all $k$, and
$d_{\mathrm{cb}}(E,F)=1$ by (3). By (2) and (b) there is an admissible bijection $R\colon E\to F$ with $\|R\|_{\mathrm{cb}}\leq1$ and
$\|R^{-1}\|_{\mathrm{cb}}\leq1$. For $x\in M_k(E)$ we get $\|x\|\leq\|R_k(x)\|\leq\|x\|$. So $R$ is a completely isometric isomorphism, and
$E$ and $F$ are the same point of $\mathcal{X}$. Hence $\log d_{\mathrm{cb}}$ and $\delta_w$ are metrics.

The topology of $\log d_{\mathrm{cb}}$ is the strong topology by definition. Let $k\geq1$ and $c>1$. If $\delta_w(E,F)<2^{-k}\log c$, then
$d_k(E,F)<c$. Conversely let $\varepsilon>0$. By (4) all distances in $\mathcal{X}$ are at most $4n^2$. Choose $k$ with
$2^{-k}\log(4n^2)<\varepsilon/2$. If $d_k(E,F)<e^{\varepsilon/2}$, then

$$
\delta_w(E,F)\leq\sum_{m\leq k}2^{-m}\log d_k(E,F)+\sum_{m>k}2^{-m}\log(4n^2)<\frac\varepsilon2+\frac\varepsilon2=\varepsilon.
$$

So the topology of $\delta_w$ is the weak topology, and $\delta_w(E_r,E)\to0$ if and only if $d_k(E_r,E)\to1$ for every $k$. Since
$\delta_w\leq\log d_{\mathrm{cb}}$, the weak topology is coarser than the strong one.
:::

The bounds in {prf:ref}`prop-level-distances`(4) are not the best possible. They are used here only to know that the distances are bounded.

(sec-homogeneous-hilbertian-spaces)=
## Homogeneous Hilbertian spaces

:::{prf:definition} Homogeneous Hilbertian operator spaces
:label: def-homogeneous-hilbertian

An operator space $E$ is *Hilbertian* if its norm is the norm of an inner product for which $E$ is a Hilbert space. The inner product is
determined by the norm. The space $E$ is *homogeneous* if every bounded linear map $u\colon E\to E$ is completely bounded with
$\|u\|_{\mathrm{cb}}=\|u\|$. Both properties depend only on the class of $E$ under completely isometric isomorphism.

For $n\geq1$ let $HH_n\subseteq OS_n$ be the set of the homogeneous Hilbertian operator spaces of dimension $n$. The admissible bijections
between two points of $HH_n$ are all linear bijections. The distances $d_{\mathrm{cb}}$, $d_k$, and $\delta_w$ on $HH_n$ are those of
$OS_n$, and the strong and the weak topology of $HH_n$ are the topologies of the metrics $\log d_{\mathrm{cb}}$ and $\delta_w$
({prf:ref}`prop-level-distances`(5)), which are the subspace topologies.

A *unitary map* between two Hilbertian operator spaces is a linear isometry of one onto the other.
:::

The column $C_n$ and the row $R_n$ are homogeneous and Hilbertian by {prf:ref}`ex-row-column`(1) and (2).

:::{prf:lemma} Unitary maps
:label: lem-homogeneous-unitaries

Let $E$ and $F$ be Hilbertian operator spaces of the same finite dimension $n\geq1$.

1. Let $u\colon E\to F$ be a linear map. There are orthonormal bases $a_1,\dots,a_n$ of $E$ and $b_1,\dots,b_n$ of $F$ and numbers
   $s_1,\dots,s_n\in[0,\|u\|]$ with $u(a_j)=s_jb_j$ for all $j\leq n$. If $u$ is bijective, then all $s_j$ are positive.
1. The space $E$ is homogeneous if and only if $\|w\|_{\mathrm{cb}}\leq1$ for every unitary map $w\colon E\to E$. Then every unitary map
   $w\colon E\to E$ is a completely isometric isomorphism.
:::

:::{prf:proof}
(1) The map $u^*u$ is symmetric, and $\langle u^*u(x),x\rangle=\|u(x)\|^2\geq0$. By {prf:ref}`thm-finite-dimensional-spectral-theorem` there
are an orthonormal basis $a_1,\dots,a_n$ of $E$ and numbers $s_j\geq0$ with $u^*u(a_j)=s_j^2a_j$. Then $\langle u(a_j),u(a_l)\rangle=\langle
u^*u(a_j),a_l\rangle$ is $s_j^2$ for $j=l$ and $0$ for $j\neq l$. So $s_j=\|u(a_j)\|\leq\|u\|$, and the vectors $b_j=s_j^{-1}u(a_j)$ with
$s_j>0$ are orthonormal. We complete them to an orthonormal basis of $F$ with vectors $b_j$ for the indices with $s_j=0$. If $u$ is
injective, then $s_j=\|u(a_j)\|>0$ for all $j$.

(2) If $E$ is homogeneous and $w$ is unitary, then $\|w\|_{\mathrm{cb}}=\|w\|=1$. Conversely let the condition hold, and let $u\colon E\to
E$ be linear. We have to show that $\|u\|_{\mathrm{cb}}\leq\|u\|$, and we may assume that $\|u\|=1$. Let $a_j$, $b_j$, and $s_j\in[0,1]$ be
as in (1) with $F=E$. The numbers $z_j=s_j+i\sqrt{1-s_j^2}$ have modulus $1$. So the linear maps $w$ and $w'$ with $w(a_j)=z_jb_j$ and
$w'(a_j)=\overline{z_j}\,b_j$ take an orthonormal basis to an orthonormal basis, and they are unitary
({prf:ref}`prop-matrices-of-isometries`). Since $u=\frac12(w+w')$, we get $\|u\|_{\mathrm{cb}}\leq1$.

The inverse of a unitary map is unitary. So if the condition holds, then $\|w\|_{\mathrm{cb}}\leq1$ and $\|w^{-1}\|_{\mathrm{cb}}\leq1$ for
every unitary map $w\colon E\to E$, and $w$ is a complete isometry.
:::

:::{prf:theorem} Distance of homogeneous Hilbertian spaces
:label: thm-homogeneous-distance

Let $n\geq1$, and let $E$ and $F$ be homogeneous Hilbertian operator spaces of dimension $n$. Let $e_1,\dots,e_n$ and $f_1,\dots,f_n$ be
orthonormal bases of $E$ and $F$, and let $J\colon E\to F$ be the linear map with $J(e_j)=f_j$ for all $j\leq n$. Then

$$
d_{\mathrm{cb}}(E,F)=\|J\|_{\mathrm{cb}}\|J^{-1}\|_{\mathrm{cb}},
$$

and $d_k(E,F)=\|J_k\|\,\|(J^{-1})_k\|$ for all $k\geq1$.
:::

:::{prf:proof}
Let $R\colon E\to F$ be a linear bijection, and let $k\geq1$. We show that

$$
\|J_k\|\,\|(J^{-1})_k\|\leq\|R_k\|\,\|(R^{-1})_k\|.
$$ (eq-marked-map-optimal)

By {prf:ref}`lem-homogeneous-unitaries`(1) there are orthonormal bases $a_1,\dots,a_n$ of $E$ and $b_1,\dots,b_n$ of $F$ and numbers $s_j>0$
with $R(a_j)=s_jb_j$. Let $J'\colon E\to F$ be the linear map with $J'(a_j)=b_j$. Let $P\colon E\to E$ and $Q\colon F\to F$ be the linear
maps with $P(a_j)=a_{j+1}$ and $Q(b_j)=b_{j+1}$, where the indices are taken modulo $n$. They are unitary, so all powers $P^m$ and $Q^m$
with $m\in\mathbb{Z}$ are complete isometries by {prf:ref}`lem-homogeneous-unitaries`(2). For $j\leq n$,

$$
\frac1n\sum_{m=0}^{n-1}Q^{-m}RP^m(a_j)=\frac1n\sum_{m=0}^{n-1}s_{j+m}b_j=\bar s\,b_j,\qquad\text{where}\quad\bar s=\frac1n\sum_{l=1}^ns_l.
$$

So $\bar s\,J'$ is the average of the maps $Q^{-m}RP^m$, and hence $\bar s\,\|J'_k\|\leq\|R_k\|$. In the same way $\bar t\,J'^{-1}$ with
$\bar t=\frac1n\sum_ls_l^{-1}$ is the average of the maps $P^{-m}R^{-1}Q^m$, and $\bar t\,\|(J'^{-1})_k\|\leq\|(R^{-1})_k\|$. By the
Cauchy–Schwarz inequality

$$
1=\Bigl(\frac1n\sum_{l=1}^ns_l^{1/2}s_l^{-1/2}\Bigr)^2\leq\bar s\,\bar t.
$$

So {eq}`eq-marked-map-optimal` holds with $J'$ in place of $J$. Let $v\colon E\to E$ and $w\colon F\to F$ be the linear maps with
$v(e_j)=a_j$ and $w(b_j)=f_j$. They are unitary, hence complete isometries, and $J=wJ'v$. Therefore $\|J_k\|=\|J'_k\|$ and
$\|(J^{-1})_k\|=\|(J'^{-1})_k\|$, and {eq}`eq-marked-map-optimal` is proved.

Since $J$ is itself a linear bijection, {eq}`eq-marked-map-optimal` gives $d_k(E,F)=\|J_k\|\,\|(J^{-1})_k\|$. For $k\to\infty$ the two
factors on either side of {eq}`eq-marked-map-optimal` increase to the completely bounded norms. So
$\|J\|_{\mathrm{cb}}\|J^{-1}\|_{\mathrm{cb}}\leq\|R\|_{\mathrm{cb}}\|R^{-1}\|_{\mathrm{cb}}$ for every $R$, and this is the formula for
$d_{\mathrm{cb}}(E,F)$.
:::

:::{prf:example} The distance of the column and the row
:label: ex-column-row-distance

Let $n\geq1$, and let $C_n$ and $R_n$ be the first column and the first row of $M_n$ ({prf:ref}`ex-row-column`). Then

$$
d_k(C_n,R_n)=\min\{k,n\}\quad\text{for all }k\geq1\qquad\text{and}\qquad d_{\mathrm{cb}}(C_n,R_n)=n.
$$

Let $\tau\colon C_n\to R_n$ be the linear map with $\tau(e_{j1})=e_{1j}$, let $k\geq1$, and let $m=\min\{k,n\}$. For $a_1,\dots,a_n\in M_k$
let $x=\sum_ja_j\otimes e_{j1}$. By {prf:ref}`ex-row-column`(1), $\|x\|^2=\|\sum_ja_j^*a_j\|$ and $\|\tau_k(x)\|^2=\|\sum_ja_ja_j^*\|$. We
have

$$
\Bigl\|\sum_ja_ja_j^*\Bigr\|\leq\operatorname{Tr}\sum_ja_ja_j^*=\operatorname{Tr}\sum_ja_j^*a_j\leq k\,\Bigl\|\sum_ja_j^*a_j\Bigr\|,
$$

and $\|\sum_ja_ja_j^*\|\leq\sum_j\|a_j^*a_j\|\leq n\,\|\sum_ja_j^*a_j\|$. So $\|\tau_k\|^2\leq m$. For $a_j=e_{1j}$ with $j\leq m$ and
$a_j=0$ with $j>m$ the first sum is $\sum_{j\leq m}e_{11}=me_{11}$ with the norm $m$, and $\sum_ja_j^*a_j=\sum_{j\leq m}e_{jj}$ has norm
$1$. So $\|\tau_k\|^2=m$. If we replace every $a_j$ by $a_j^*$, the same estimates give $\|(\tau^{-1})_k\|^2=m$. The map $\tau$ takes an
orthonormal basis to an orthonormal basis, and $C_n$ and $R_n$ are homogeneous and Hilbertian. So {prf:ref}`thm-homogeneous-distance` gives
$d_k(C_n,R_n)=m$, and $d_{\mathrm{cb}}(C_n,R_n)=n$ is the supremum over $k$ ({prf:ref}`prop-level-distances`(3)).
:::

(sec-cb-distance-duality)=
## Duality

:::{prf:proposition} The distances and the dual spaces
:label: prop-duality-isometry

Let $E$ and $F$ be operator spaces of finite dimension, and let $E^*$ and $F^*$ be their dual operator spaces.

1. Let $u\colon E\to F$ be a linear map with the adjoint $u^*\colon F^*\to E^*$. Then $\|(u^*)_k\|=\|u_k\|$ for all $k\geq1$.
1. Let $E,F\in OS_n$ with $n\geq1$. Then $d_{\mathrm{cb}}(E^*,F^*)=d_{\mathrm{cb}}(E,F)$ and $d_k(E^*,F^*)=d_k(E,F)$ for all $k\geq1$. So
   $E\mapsto E^*$ is a bijection of $OS_n$ onto itself that preserves the metrics $\log d_{\mathrm{cb}}$ and $\delta_w$, and it is its own
   inverse.
1. If $E\in HH_n$ with $n\geq1$, then $E^*\in HH_n$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-operator-space-dual`(1) an element $g=[g_{pq}]$ of $M_k(F^*)$ has the norm $\|u_g\|_{\mathrm{cb}}$, where $u_g\colon
F\to M_k$ is the map $y\mapsto[g_{pq}(y)]$. The map $E\to M_k$ that belongs to $(u^*)_k(g)=[g_{pq}u]$ is $u_gu$. Hence, by Smith's lemma
({prf:ref}`thm-smith-operator-spaces`),

$$
\|(u^*)_k(g)\|=\|u_gu\|_{\mathrm{cb}}=\|(u_gu)_k\|\leq\|(u_g)_k\|\,\|u_k\|\leq\|g\|\,\|u_k\|.
$$

So $\|(u^*)_k\|\leq\|u_k\|$. The same inequality for $u^*$ is $\|(u^{**})_k\|\leq\|(u^*)_k\|$. By {prf:ref}`prop-operator-space-dual`(3) the
canonical embeddings $J_E\colon E\to E^{**}$ and $J_F\colon F\to F^{**}$ are completely isometric isomorphisms, and $u^{**}J_E=J_Fu$. So
$\|(u^{**})_k\|=\|u_k\|$.

(2) If $R\colon E\to F$ is a completely isometric isomorphism, then so is $R^*$ by (1). So the class of $E^*$ depends only on the class of
$E$. Since the dimensions are finite, $R\mapsto R^*$ is a bijection of the set of the linear bijections $E\to F$ onto the set of the linear
bijections $F^*\to E^*$, and $(R^*)^{-1}=(R^{-1})^*$. By (1) this gives $d_k(F^*,E^*)=d_k(E,F)$ for all $k$, and, with the suprema over $k$
of the norms, $d_{\mathrm{cb}}(F^*,E^*)=d_{\mathrm{cb}}(E,F)$. The distances are symmetric. By {prf:ref}`prop-operator-space-dual`(3) the
space $E^{**}$ is the same point of $OS_n$ as $E$, so the map $E\mapsto E^*$ is its own inverse.

(3) Let $e_1,\dots,e_n$ be an orthonormal basis of $E$. By the Cauchy–Schwarz inequality and its case of equality the norm of the functional
$\sum_jc_je_j^*$ is $(\sum_j|c_j|^2)^{1/2}$ for $c_1,\dots,c_n\in\mathbb{C}$. So $E^*$ is Hilbertian. Let $w\colon E^*\to E^*$ be a unitary
map. Then $w=v^*$ for a linear bijection $v\colon E\to E$, and by (1) for $k=1$ we have $\|v\|=\|w\|=1$ and $\|v^{-1}\|=\|w^{-1}\|=1$. So
$v$ is unitary, and $\|w\|_{\mathrm{cb}}=\|v\|_{\mathrm{cb}}=1$ by (1), because $E$ is homogeneous. By
{prf:ref}`lem-homogeneous-unitaries`(2) the space $E^*$ is homogeneous.
:::

(sec-marked-bases)=
## Marked bases and weak convergence

A space of dimension $n$ together with a basis is given by norms on the spaces $(M_k)^n$. In this form the points of $OS_n$, $OSy_n$, and
$HH_n$ can be compared directly.

:::{prf:definition} Marked bases
:label: def-marked-bases

Let $n\geq1$, let $\mathcal{X}$ be one of the sets $OS_n$, $OSy_n$, and $HH_n$, and let $E\in\mathcal{X}$. A basis $e=(e_1,\dots,e_n)$ of
$E$ is *admissible* in $\mathcal{X}$ if one of the following holds:

1. $\mathcal{X}=OS_n$, and $e$ is an arbitrary basis;
1. $\mathcal{X}=OSy_n$, all $e_j$ are self-adjoint, and $e_1=1$;
1. $\mathcal{X}=HH_n$, and $e$ is an orthonormal basis.

The *level norms* of $e$ are the norms

$$
\|a\|_e=\Bigl\|\sum_{j=1}^na_j\otimes e_j\Bigr\|_{M_k(E)}\qquad\text{for }k\geq1\text{ and }a=(a_1,\dots,a_n)\in(M_k)^n.
$$

The *coefficient sphere* of $(M_k)^n$ is the set of the $a\in(M_k)^n$ with $\max_j\|a_j\|=1$. Let $F\in\mathcal{X}$ be a second point with
an admissible basis $f=(f_1,\dots,f_n)$. The *marked map* of $e$ and $f$ is the linear map $T\colon E\to F$ with $T(e_j)=f_j$ for all $j\leq
n$. It is an admissible bijection.

For $r\geq1$ let $E_r\in\mathcal{X}$ be a point with an admissible basis $e^r=(e^r_1,\dots,e^r_n)$. The bases $e^r$ *converge to $e$ at
every level* if $\|a\|_{e^r}\to\|a\|_e$ for all $k\geq1$ and all $a\in(M_k)^n$.
:::

If $T$ is the marked map of $e$ and $f$, then $\|a\|_f$ is the norm of $T_k(\sum_ja_j\otimes e_j)$. Every point of $\mathcal{X}$ has an
admissible basis, for operator systems by {prf:ref}`lem-auerbach-operator-system`.

:::{prf:proposition} Weak convergence and bases
:label: prop-marked-bases

Let $n\geq1$, let $\mathcal{X}$ be one of the sets $OS_n$, $OSy_n$, and $HH_n$, let $E$ and $E_r$, $r\geq1$, be points of $\mathcal{X}$, and
let $e$ be an admissible basis of $E$.

1. Let $e^r$ be admissible bases of the spaces $E_r$ that converge to $e$ at every level, and let $T_r\colon E\to E_r$ be the marked maps.
   Then for every $k\geq1$ the convergence $\|a\|_{e^r}\to\|a\|_e$ is uniform on the coefficient sphere of $(M_k)^n$, and

   $$
     \|(T_r)_k\|\to1\qquad\text{and}\qquad\|(T_r^{-1})_k\|\to1.
   $$

   Hence $E_r\to E$ in the weak topology.
1. If $E_r\to E$ in the weak topology, then there are admissible bases $e^r$ of the spaces $E_r$ that converge to $e$ at every level. If
   $\mathcal{X}=HH_n$, then all orthonormal bases $e^r$ of the spaces $E_r$ have this property.
:::

:::{prf:proof}
Let $x$ belong to an operator space and let $a\in M_k$. With the unit $1_k$ of $M_k$ we have $a\otimes x=a(1_k\otimes x)$, so $\|a\otimes
x\|\leq\|a\|\,\|x\|$ by {prf:ref}`prop-operator-space-matrix-norms`(2) and (3).

(1) The numbers $\|e^r_j\|$ converge to $\|e_j\|$, by the convergence at the level $1$. So there is $L\geq1$ with $\|e_j\|\leq L$ and
$\|e^r_j\|\leq L$ for all $j$ and $r$. For $a,b\in(M_k)^n$ the first remark gives

$$
\bigl|\|a\|_{e^r}-\|b\|_{e^r}\bigr|\leq\|a-b\|_{e^r}\leq L\sum_{j=1}^n\|a_j-b_j\|,
$$ (eq-level-norms-lipschitz)

and the same holds for $e$. Let $\Sigma$ be the coefficient sphere of $(M_k)^n$, a compact set, and let $\varepsilon>0$. There is a finite
set $Z\subseteq\Sigma$ such that for every $a\in\Sigma$ there is $b\in Z$ with $L\sum_j\|a_j-b_j\|\leq\varepsilon$. For all large $r$ we
have $|\|b\|_{e^r}-\|b\|_e|\leq\varepsilon$ for all $b\in Z$, and then $|\|a\|_{e^r}-\|a\|_e|\leq3\varepsilon$ for all $a\in\Sigma$. This is
the uniform convergence.

The function $a\mapsto\|a\|_e$ is continuous and positive on $\Sigma$, because $e_1,\dots,e_n$ are linearly independent. So it has a
positive minimum, and the quotients $\|a\|_{e^r}/\|a\|_e$ converge to $1$ uniformly on $\Sigma$. Every element of $M_k(E)$ different from
$0$ is a positive multiple of $\sum_ja_j\otimes e_j$ for some $a\in\Sigma$. So $\|(T_r)_k\|$ is the supremum of these quotients over
$\Sigma$, and $\|(T_r^{-1})_k\|$ is the supremum of their inverses. Both converge to $1$. Since $1\leq
d_k(E_r,E)\leq\|(T_r)_k\|\,\|(T_r^{-1})_k\|$, we get $d_k(E_r,E)\to1$ for every $k$, and $E_r\to E$ weakly by
{prf:ref}`prop-level-distances`(5).

(2) By {prf:ref}`prop-level-distances`(5), $d_k(E_r,E)\to1$ for every $k$.

*Homogeneous Hilbertian spaces.* Let $\mathcal{X}=HH_n$, let $e^r$ be orthonormal bases of the spaces $E_r$, and let $T_r\colon E\to E_r$ be
the marked maps. By {prf:ref}`thm-homogeneous-distance`, $\|(T_r)_k\|\,\|(T_r^{-1})_k\|=d_k(E,E_r)\to1$. Both factors are at least $1$,
because $T_r$ is isometric. So both converge to $1$, and

$$
\|(T_r^{-1})_k\|^{-1}\|a\|_e\leq\|a\|_{e^r}\leq\|(T_r)_k\|\,\|a\|_e\qquad\text{for all }a\in(M_k)^n.
$$

Hence $\|a\|_{e^r}\to\|a\|_e$.

*Maps that are good on increasing levels.* Now let $\mathcal{X}$ be $OS_n$ or $OSy_n$. There are integers $k_r\geq1$ with $k_r\to\infty$ and
$d_{k_r}(E,E_r)\to1$. In fact there are $r_1<r_2<\dotsb$ with $d_m(E,E_r)\leq1+\frac1m$ for all $r\geq r_m$, and we let $k_r=m$ for $r_m\leq
r<r_{m+1}$ and $k_r=1$ for $r<r_1$. By {prf:ref}`prop-level-distances`(2) there are admissible bijections $S_r\colon E\to E_r$ with
$\|(S_r)_{k_r}\|\,\|(S_r^{-1})_{k_r}\|=d_{k_r}(E,E_r)$. We can choose them such that

$$
\max\bigl\{\|(S_r)_{k_r}\|,\|(S_r^{-1})_{k_r}\|\bigr\}\leq1+\varepsilon_r,\qquad\text{where }\varepsilon_r=d_{k_r}(E,E_r)-1\to0.
$$ (eq-good-on-levels)

In $OS_n$ we multiply $S_r$ by a positive number, so that $\|(S_r)_{k_r}\|=1$. In $OSy_n$ both norms are at least $1$, because $S_r(1)=1$,
so both are at most their product. Let $a\in(M_k)^n$. For all $r$ with $k_r\geq k$ the norms of $(S_r)_k$ and $(S_r^{-1})_k$ are at most
$1+\varepsilon_r$. Hence

$$
\Bigl\|\sum_{j=1}^na_j\otimes S_r(e_j)\Bigr\|=\Bigl\|(S_r)_k\Bigl(\sum_{j=1}^na_j\otimes e_j\Bigr)\Bigr\|\to\|a\|_e.
$$ (eq-images-converge)

*Operator spaces.* If $\mathcal{X}=OS_n$, then the bases $e^r=(S_r(e_1),\dots,S_r(e_n))$ converge to $e$ at every level by
{eq}`eq-images-converge`.

*Operator systems.* Let $\mathcal{X}=OSy_n$. For an element $y$ of a C*-algebra let $\operatorname{Re}y=\frac12(y+y^*)$ and
$\operatorname{Im}y=\frac1{2i}(y-y^*)$. We claim that

$$
\|\operatorname{Im}S_r(h)\|\leq2\sqrt{\varepsilon_r}\qquad\text{if }h\in E,\ h=h^*,\ \|h\|\leq1,\ \text{and }\varepsilon_r\leq1.
$$ (eq-almost-self-adjoint)

Let $E_r$ be a subsystem of the C*-algebra $A_r$ with unit, and let $f$ be a state of $A_r$. Then $f(1)=1$
({prf:ref}`cor-positive-functional-norm`), and $f$ is real on self-adjoint elements, since these are differences of positive elements. Let
$\alpha=f(\operatorname{Re}S_r(h))$ and $\beta=f(\operatorname{Im}S_r(h))$, so that $f(S_r(h))=\alpha+i\beta$. For $t\in\mathbb{R}$ we have
$\|1+ith\|^2=\|1+t^2h^2\|\leq1+t^2$. So

$$
1-t\beta\leq|1+it(\alpha+i\beta)|=|f(S_r(1+ith))|\leq(1+\varepsilon_r)\sqrt{1+t^2}\leq(1+\varepsilon_r)\Bigl(1+\frac{t^2}2\Bigr).
$$

For $s>0$ we take $t=s$ if $\beta\leq0$ and $t=-s$ if $\beta>0$, and we get $s|\beta|\leq\varepsilon_r+(1+\varepsilon_r)s^2/2$. If
$\varepsilon_r=0$, then $|\beta|\leq s/2$ for every $s>0$, so $\beta=0$. If $0<\varepsilon_r\leq1$, then $s=\sqrt{\varepsilon_r}$ gives
$|\beta|\leq\sqrt{\varepsilon_r}+\sqrt{\varepsilon_r}$. By {prf:ref}`lem-norming-pure-state` there is a state $f$ with
$|f(\operatorname{Im}S_r(h))|=\|\operatorname{Im}S_r(h)\|$. This proves {eq}`eq-almost-self-adjoint`.

Let $e^r_j=\operatorname{Re}S_r(e_j)\in E_r$. These elements are self-adjoint, and $e^r_1=1$. By {eq}`eq-almost-self-adjoint`, for all $r$
with $\varepsilon_r\leq1$ and all $a\in(M_k)^n$,

$$
\Bigl\|\sum_{j=1}^na_j\otimes S_r(e_j)-\sum_{j=1}^na_j\otimes e^r_j\Bigr\|\leq2\sqrt{\varepsilon_r}\sum_{j=1}^n\|a_j\|\,\|e_j\|.
$$ (eq-symmetrised-basis)

With {eq}`eq-images-converge` this gives $\|\sum_ja_j\otimes e^r_j\|\to\|a\|_e$. It remains to show that $e^r_1,\dots,e^r_n$ is a basis of
$E_r$ for all large $r$. Then we replace the finitely many other families $e^r$ by arbitrary admissible bases
({prf:ref}`lem-auerbach-operator-system`), and the proof is complete. Let $\mu>0$ be the minimum of $\|\sum_jc_je_j\|$ over the
$c\in\mathbb{C}^n$ with $\max_j|c_j|=1$. For these $c$ the bound for $S_r^{-1}$ in {eq}`eq-good-on-levels` and {eq}`eq-symmetrised-basis`
for $k=1$ give

$$
\Bigl\|\sum_{j=1}^nc_je^r_j\Bigr\|\geq\frac{\mu}{1+\varepsilon_r}-2\sqrt{\varepsilon_r}\sum_{j=1}^n\|e_j\|,
$$

and the right-hand side is positive for all large $r$. So $e^r_1,\dots,e^r_n$ are linearly independent for these $r$.
:::

(sec-weak-compactness)=
## Compactness and completeness

:::{prf:lemma} Limits of marked bases
:label: lem-marked-limits

Let $n\geq1$, and let $\mathcal{X}$ be one of the sets $OS_n$, $OSy_n$, and $HH_n$. Let $C\geq1$, and for $r\geq1$ let $E_r\in\mathcal{X}$
be a point with an admissible basis $e^r$ such that $\|e^r_j\|\leq1$ and $\|(e^r_j)^*\|\leq C$ for all $j\leq n$, where
$(e^r_1)^*,\dots,(e^r_n)^*$ are the coordinate functionals of $e^r$. Then there are a point $E\in\mathcal{X}$ with an admissible basis $e$
and a strictly increasing sequence $(r_m)_{m\geq1}$ such that the bases $e^{r_m}$ converge to $e$ at every level for $m\to\infty$.
:::

:::{prf:proof}
Let $k\geq1$ and $a,b\in(M_k)^n$. For $c\in M_k$ and $x\in E_r$ we have $c\otimes x=c(1_k\otimes x)$ with the unit $1_k$ of $M_k$, so
$\|c\otimes x\|\leq\|c\|\,\|x\|$ by {prf:ref}`prop-operator-space-matrix-norms`(2) and (3). Since $\|e^r_j\|\leq1$, this gives

$$
\bigl|\|a\|_{e^r}-\|b\|_{e^r}\bigr|\leq\|a-b\|_{e^r}\leq\sum_{j=1}^n\|a_j-b_j\|.
$$

The functional $(e^r_j)^*$ has the completely bounded norm $\|(e^r_j)^*\|\leq C$ ({prf:ref}`prop-cb-functional`(1)), and it maps
$\sum_la_l\otimes e^r_l$ to the matrix $a_j$. Hence

$$
\frac1C\max_{j\leq n}\|a_j\|\leq\|a\|_{e^r}\leq\sum_{j=1}^n\|a_j\|.
$$ (eq-level-norm-bounds)

For every $k$ choose a countable dense subset $D_k$ of $(M_k)^n$. By {eq}`eq-level-norm-bounds` and a diagonal argument there is a strictly
increasing sequence $(r_m)$ such that the numbers $\|a\|_{e^{r_m}}$ converge for $m\to\infty$ for all $k$ and all $a\in D_k$. By the first
estimate they then converge for all $a\in(M_k)^n$. Let $N_k(a)$ be the limit. To simplify the notation we assume that $r_m=m$ for all $m$.

Let $E_r\subseteq A_r$ with a C*-algebra $A_r$. In the case of $OSy_n$ let $A_r$ have a unit, which is the unit of $E_r$. Let $q$ be the
quotient map of $\prod_rA_r$ onto the C*-algebra $B=\prod_rA_r/\bigoplus_rA_r$ ({prf:ref}`thm-product-modulo-sum`). The sequences
$(e^r_j)_r$ are bounded. Let $e_j=q((e^r_j)_r)$, and let $E$ be the linear span of $e_1,\dots,e_n$ in $B$. For $a\in(M_k)^n$
{prf:ref}`prop-operator-space-sums`(3) gives

$$
\Bigl\|\sum_{j=1}^na_j\otimes e_j\Bigr\|=\limsup_{r\to\infty}\|a\|_{e^r}=N_k(a).
$$

By {eq}`eq-level-norm-bounds` for $k=1$ the elements $e_1,\dots,e_n$ are linearly independent. So $E$ is an operator space of dimension $n$
with the basis $e=(e_1,\dots,e_n)$, and $\|a\|_{e^r}\to\|a\|_e$ for all $k$ and all $a\in(M_k)^n$. This is the claim if $\mathcal{X}=OS_n$.

Let $\mathcal{X}=OSy_n$. Then $e_1$ is the unit of $B$, and $\|e_1\|=\lim_r\|e^r_1\|=1$, so it is not $0$. The elements $e_j$ are
self-adjoint, because $q$ is a $*$-homomorphism. So $E$ is an operator system in $B$, and $e$ is an admissible basis.

Let $\mathcal{X}=HH_n$. For $c\in\mathbb{C}^n$ we have $\|\sum_jc_je_j\|=\lim_r\|\sum_jc_je^r_j\|=(\sum_j|c_j|^2)^{1/2}$. So $E$ is
Hilbertian, and $e$ is an orthonormal basis. Let $w\colon E\to E$ be a unitary map, and let $w(e_j)=\sum_lw_{lj}e_l$. The linear map
$w^r\colon E_r\to E_r$ with $w^r(e^r_j)=\sum_lw_{lj}e^r_l$ has the same matrix in an orthonormal basis, so it is unitary
({prf:ref}`prop-matrices-of-isometries`(2)). For $a\in(M_k)^n$ let $b\in(M_k)^n$ be given by $b_l=\sum_jw_{lj}a_j$. Then $w^r_k$ maps
$\sum_ja_j\otimes e^r_j$ to $\sum_lb_l\otimes e^r_l$, and $w_k$ maps $\sum_ja_j\otimes e_j$ to $\sum_lb_l\otimes e_l$. Since $E_r$ is
homogeneous, $\|b\|_{e^r}\leq\|a\|_{e^r}$. In the limit $\|b\|_e\leq\|a\|_e$. So $\|w\|_{\mathrm{cb}}\leq1$, and $E$ is homogeneous by
{prf:ref}`lem-homogeneous-unitaries`(2).
:::

:::{prf:proposition} Weak compactness and strong completeness
:label: prop-weak-operator-spaces

Let $n\geq1$, and let $\mathcal{X}$ be one of the sets $OS_n$, $OSy_n$, and $HH_n$.

1. With the weak topology $\mathcal{X}$ is a compact metrizable space. The set $HH_n$ is closed in $OS_n$ for the weak topology, and hence
   also for the strong topology.
1. Let $F\in\mathcal{X}$. For every $k\geq1$ the function $E\mapsto d_k(E,F)$ is continuous on $\mathcal{X}$ for the weak topology. For
   every $c\geq1$ the sets $\{E\in\mathcal{X}:d_k(E,F)\leq c\}$ and $\{E\in\mathcal{X}:d_{\mathrm{cb}}(E,F)\leq c\}$ are closed for the weak
   topology.
1. The set $\mathcal{X}$ is complete for the metric $\log d_{\mathrm{cb}}$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-level-distances`(5) and {prf:ref}`def-homogeneous-hilbertian` the weak topology is the topology of the metric
$\delta_w$. So it suffices to show that every sequence $(E_r)$ in $\mathcal{X}$ has a subsequence that converges weakly to a point of
$\mathcal{X}$ ({prf:ref}`thm-compact-metric-spaces`). The spaces $E_r$ have admissible bases $e^r$ with $\|e^r_j\|=1$ and $\|(e^r_j)^*\|\leq
n$ for all $j$: in $OS_n$ by {prf:ref}`lem-auerbach`, in $OSy_n$ by {prf:ref}`lem-auerbach-operator-system`, and in $HH_n$ we take
orthonormal bases, whose coordinate functionals have norm $1$. By {prf:ref}`lem-marked-limits` a subsequence of these bases converges at
every level to an admissible basis of a point $E\in\mathcal{X}$, and by {prf:ref}`prop-marked-bases`(1) this subsequence of $(E_r)$
converges weakly to $E$.

Let $E_r\in HH_n$ converge weakly to $F\in OS_n$. A subsequence converges weakly to a point of $HH_n$. Limits are unique in a metric space,
so $F\in HH_n$. Hence $HH_n$ is weakly closed ({prf:ref}`prop-metric-convergence`). The strong topology is finer than the weak one, so
$HH_n$ is also strongly closed.

(2) For $E,E'\in\mathcal{X}$ {prf:ref}`prop-level-distances`(1) and the definition of $\delta_w$ give

$$
|\log d_k(E,F)-\log d_k(E',F)|\leq\log d_k(E,E')\leq2^k\delta_w(E,E').
$$

So $d_k(\cdot,F)$ is weakly continuous, and the first set is weakly closed. By {prf:ref}`prop-level-distances`(3) the second set is the
intersection of the sets $\{E:d_k(E,F)\leq c\}$, $k\geq1$.

(3) Let $(E_r)$ be a Cauchy sequence for $\log d_{\mathrm{cb}}$. By (1) it has a subsequence that converges weakly to a point
$E\in\mathcal{X}$. Let $\varepsilon>0$, and let $r_0$ be such that $\log d_{\mathrm{cb}}(E_r,E_l)\leq\varepsilon$ for all $r,l\geq r_0$. Let
$l\geq r_0$. The set $\{G\in\mathcal{X}:d_{\mathrm{cb}}(G,E_l)\leq e^\varepsilon\}$ is weakly closed by (2), and it contains $E_r$ for all
$r\geq r_0$. So it contains $E$. Hence $\log d_{\mathrm{cb}}(E,E_l)\leq\varepsilon$ for all $l\geq r_0$.
:::

In a compact metrizable space there is a countable dense subset. So $OS_n$, $OSy_n$, and $HH_n$ are separable in the weak topology. In the
strong topology $OS_2$ and $HH_2$ are not separable; compare {prf:ref}`thm-operator-planes-nonseparable`. In particular the weak and the
strong topology of these two sets are different, and the two sets are not compact in the strong topology. At the points where the identity
map from the weak to the strong topology is continuous, weak convergence has a stronger consequence for the marked maps.

:::{prf:lemma} Marked maps under strong convergence
:label: lem-marked-maps

Let $n\geq1$, let $\mathcal{X}$ be one of the sets $OS_n$, $OSy_n$, and $HH_n$, and let $E$ and $E_r$, $r\geq1$, be points of $\mathcal{X}$.
Let $e$ and $e^r$ be admissible bases of $E$ and $E_r$ such that the bases $e^r$ converge to $e$ at every level, and let $T_r\colon E\to
E_r$ be the marked maps. If $E_r\to E$ in the strong topology, then

$$
\|T_r\|_{\mathrm{cb}}\to1\qquad\text{and}\qquad\|T_r^{-1}\|_{\mathrm{cb}}\to1.
$$

In particular this holds for all such bases $e^r$ if $E$ is a point at which the identity map of $\mathcal{X}$ is continuous from the weak
topology to the strong topology.
:::

:::{prf:proof}
Let $E_r\to E$ strongly. By {prf:ref}`prop-level-distances`(2) there are admissible bijections $R_r\colon E\to E_r$ with
$\|R_r\|_{\mathrm{cb}}\|R_r^{-1}\|_{\mathrm{cb}}=d_{\mathrm{cb}}(E,E_r)\to1$. We can choose them such that $\|R_r\|_{\mathrm{cb}}\to1$ and
$\|R_r^{-1}\|_{\mathrm{cb}}\to1$. In $OS_n$ and $HH_n$ we multiply $R_r$ by a positive number, so that $\|R_r\|_{\mathrm{cb}}=1$. In $OSy_n$
both norms are at least $1$, because $R_r(1)=1$.

Let $V_r=R_r^{-1}T_r\colon E\to E$. We show that every subsequence of $(V_r)$ has a further subsequence along which
$\|V_r\|_{\mathrm{cb}}\to1$ and $\|V_r^{-1}\|_{\mathrm{cb}}\to1$. Then this holds for the whole sequence. By
{prf:ref}`prop-marked-bases`(1), for every $k\geq1$,

$$
\begin{aligned}
\limsup_{r\to\infty}\|(V_r)_k\|&\leq\limsup_{r\to\infty}\|R_r^{-1}\|_{\mathrm{cb}}\|(T_r)_k\|\leq1,\\
\limsup_{r\to\infty}\|(V_r^{-1})_k\|&\leq\limsup_{r\to\infty}\|(T_r^{-1})_k\|\,\|R_r\|_{\mathrm{cb}}\leq1.
\end{aligned}
$$ (eq-comparison-levels)

For $k=1$ this shows that $(V_r)$ and $(V_r^{-1})$ are bounded in the finite-dimensional space of the linear maps $E\to E$. So a given
subsequence has a further subsequence along which $V_r\to V$ and $V_r^{-1}\to V'$. Then $V'=V^{-1}$. By {eq}`eq-comparison-levels`,
$\|V_k\|\leq1$ and $\|(V^{-1})_k\|\leq1$ for every $k$, so $\|V\|_{\mathrm{cb}}\leq1$ and $\|V^{-1}\|_{\mathrm{cb}}\leq1$. Since
$1\leq\|V\|_{\mathrm{cb}}\|V^{-1}\|_{\mathrm{cb}}$, both norms are $1$. The completely bounded norm is a norm on the space of the linear
maps $E\to E$, so it is continuous there ({prf:ref}`thm-finite-dimensional-norms`). Hence $\|V_r\|_{\mathrm{cb}}\to1$ and
$\|V_r^{-1}\|_{\mathrm{cb}}\to1$ along this subsequence.

Now $T_r=R_rV_r$ and $T_r^{-1}=V_r^{-1}R_r^{-1}$, so the upper limits of $\|T_r\|_{\mathrm{cb}}$ and $\|T_r^{-1}\|_{\mathrm{cb}}$ are at
most $1$. The product of the two norms is at least $1$. So both converge to $1$.

For the last claim let $E$ be a point of continuity. The bases $e^r$ converge to $e$ at every level, so $E_r\to E$ weakly by
{prf:ref}`prop-marked-bases`(1), and then $E_r\to E$ strongly.
:::

(sec-strongly-separable-sets)=
## Strongly separable sets and small dimensions

:::{prf:proposition} Strongly separable sets
:label: prop-strongly-separable-subspaces

Let $n\geq1$.

1. Let $X$ be an operator space that is separable as a normed space. The set of the points of $OS_n$ that contain a linear subspace of $X$
   of dimension $n$ is separable for the strong topology.
1. Let $A$ be a separable C*-algebra with unit $1\neq0$. The set of the points of $OSy_n$ that contain an operator system $E\subseteq A$ of
   dimension $n$ with $1\in E$ is separable for the strong topology.
1. The set of the points of $OS_n$ that contain a linear subspace of $M_m$ for some $m\geq1$, and the set of the points of $OSy_n$ that
   contain an operator system in $M_m$ for some $m\geq1$, are separable for the strong topology.
1. If a set $\mathcal{S}\subseteq OS_n$ is separable for the strong topology, then so is the set of the points $E^*$ with $E\in\mathcal{S}$.
:::

:::{prf:proof}
(1) Let $X\subseteq A$ for a C*-algebra $A$. The set $W$ of the linearly independent families in $X^n$ is a subset of a separable metric
space, so it has a countable dense subset $W_0$ ({prf:ref}`thm-separable-metric-spaces`). The linear spans of the families in $W_0$ give
countably many points of the set in question. Let $E\subseteq X$ be a linear subspace with a basis $e_1,\dots,e_n$, and let
$0<\varepsilon<1$. There is $(f_1,\dots,f_n)\in W_0$ with $\sum_j\|e_j^*\|\,\|e_j-f_j\|<\varepsilon$. Let $F$ be the linear span of
$f_1,\dots,f_n$. By {prf:ref}`lem-basis-perturbation` the linear map $T\colon E\to F$ with $T(e_j)=f_j$ satisfies
$\|T\|_{\mathrm{cb}}\leq1+\varepsilon$ and $\|T^{-1}\|_{\mathrm{cb}}\leq(1-\varepsilon)^{-1}$. So
$d_{\mathrm{cb}}(E,F)\leq(1+\varepsilon)/(1-\varepsilon)$, and the countably many points are dense.

(2) We repeat the argument with the set $W$ of the linearly independent families $(f_1,\dots,f_n)$ of self-adjoint elements of $A$ with
$f_1=1$. The linear span of such a family is an operator system. Every operator system $E\subseteq A$ of dimension $n$ with $1\in E$ has a
basis in $W$, by {prf:ref}`lem-auerbach-operator-system`, and the map $T$ satisfies $T(1)=1$, so it is admissible in $OSy_n$.

(3) For every $m$ the C*-algebra $M_m$ is separable, so (1) and (2) apply to it. For an operator system $E\subseteq M_m$ the unit of $E$ is
the unit of $M_m$ ({prf:ref}`def-operator-system`). A countable union of separable sets is separable.

(4) By {prf:ref}`prop-duality-isometry`(2) the map $E\mapsto E^*$ preserves the metric $\log d_{\mathrm{cb}}$. So the images of the points
of a countable set whose closure contains $\mathcal{S}$ form a countable set whose closure contains the set of the points $E^*$ with
$E\in\mathcal{S}$.
:::

:::{prf:proposition} Dimensions one and two
:label: prop-small-operator-spaces

Each of the sets $OS_1$, $HH_1$, $OSy_1$, and $OSy_2$ has exactly one point. The point of $OSy_2$ is the C*-algebra $\mathbb{C}^2$ with the
unit $(1,1)$.
:::

:::{prf:proof}
Let $E$ be an operator space of dimension $1$, and let $x\in E$ with $\|x\|=1$. By {prf:ref}`prop-cb-functional`(3) the map $c\mapsto cx$ of
$\mathbb{C}$ onto $E$ has the completely bounded norm $1$. Its inverse is a functional of norm $1$ on $E$, and its completely bounded norm
is $1$ as well ({prf:ref}`prop-cb-functional`(1)). So $E$ is completely isometric to $\mathbb{C}$. Hence $OS_1$ has one point. It is
homogeneous and Hilbertian, because every linear map $\mathbb{C}\to\mathbb{C}$ is a functional. If $E$ is an operator system, we take $x=1$,
and the isomorphism preserves the unit. So $OSy_1$ has one point.

Let $E$ be an operator system of dimension $2$ in a C*-algebra $A$ with unit. The self-adjoint elements of $E$ span $E$, so there is a
self-adjoint $h\in E$ that is not a multiple of $1$. Its spectrum has more than one point ({prf:ref}`cor-functional-calculus`). We replace
$h$ by $\alpha h+\beta1$ with suitable real numbers $\alpha>0$ and $\beta$, such that the minimum of $\sigma(h)$ is $0$ and its maximum is
$1$. By {prf:ref}`cor-functional-calculus` there is an isometric $*$-isomorphism of the C*-algebra generated by $1$ and $h$ onto
$C(\sigma(h))$ that maps $1$ to the constant function $1$ and $h$ to the function $t\mapsto t$. It is a complete isometry
({prf:ref}`prop-cb-norm-operator-spaces`(4)). With {prf:ref}`ex-matrix-norms`(3) we get, for $a,b\in M_k$,

$$
\|a\otimes1+b\otimes h\|=\max_{t\in\sigma(h)}\|a+tb\|=\max\{\|a\|,\|a+b\|\},
$$

because the function $t\mapsto\|a+tb\|$ is convex on $[0,1]$, and $0,1\in\sigma(h)\subseteq[0,1]$. The linear map $R\colon E\to\mathbb{C}^2$
with $R(1)=(1,1)$ and $R(h)=(0,1)$ is bijective. The matrix $a\otimes1+b\otimes h$ has the image $a\otimes(1,1)+b\otimes(0,1)$, whose norm
in $M_k(\mathbb{C}^2)$ is $\max\{\|a\|,\|a+b\|\}$ as well. So $R$ is a completely isometric isomorphism with $R(1)=1$.
:::

An operator space of dimension two need not be Hilbertian, as $\mathbb{C}^2$ with the maximum norm shows, and $C_2$ and $R_2$ are two
different points of $HH_2$ by {prf:ref}`ex-column-row-distance`.

% history

The distance is the analogue for operator spaces of the classical Banach–Mazur distance of normed spaces, with the completely bounded norm
in place of the norm (pp. 334–335 of {cite}`Pisier2003`). For the bases of {prf:ref}`lem-auerbach` Ostrovskii reports that Banach's book of
1932 {cite:p}`Banach1932` credits their existence to Auerbach without giving a proof, that Auerbach's own proof seems to be lost, and that
the usual proof with a maximal volume goes back at least to a paper of Taylor of 1947 {cite:p}`Taylor1947` (Section 2 of
{cite}`Ostrovskii2011Auerbach`).

Pisier studied the distance $d_{\mathrm{cb}}$ and the set $OS_n$ in a paper on exact operator spaces, which appeared in 1995 in the
proceedings of a conference held in 1992. He proved that $OS_n$ is complete for the metric $\log d_{\mathrm{cb}}$, and not compact for
$n\geq3$ (Proposition 12, p. 177 of {cite}`Pisier1995Exact`). He reports that Kirchberg knew that it is not compact, and that Kirchberg
asked whether it is separable (pp. 161 and 178 of {cite}`Pisier1995Exact`). In the same paper he introduced the distances $d_k$ and the weak
topology with the metric $\delta_w$ (pp. 180–181 of {cite}`Pisier1995Exact`). The largest value of $d_{\mathrm{cb}}$ on $OS_n$ is $n$ (p.
161 of {cite}`Pisier1995Exact`) (Theorem 21.3, p. 336 of {cite}`Pisier2003`), which is smaller than the bound of
{prf:ref}`prop-level-distances`(4) if $n\geq2$, and it is attained by the column and the row.

Junge and Pisier answered the question of Kirchberg in 1995: for $n\geq3$ the set $OS_n$ is not separable for the strong topology (Theorem
2.3, p. 345 of {cite}`JungePisier1995`). Their proof uses that $OS_n$ is compact for the weak topology. The equation
$d_{\mathrm{cb}}=\sup_kd_k$, the invariance of the distances under duality, and the separability of the set of the $n$-dimensional subspaces
of a separable operator space are in this paper ((2.1), Proposition 2.1, and Proposition 2.6, pp. 343–347 of {cite}`JungePisier1995`). It
also introduces the set $HH_n$ and remarks that it is not separable for $n\geq3$ (Remark 2.5, pp. 346–347 of {cite}`JungePisier1995`). The
compactness and the duality are stated again in the book of Pisier (Lemmas 21.7 and 21.8, p. 338 of {cite}`Pisier2003`), where the
perturbation argument is in Corollary 2.13.3 (p. 69 of {cite}`Pisier2003`). There the compactness comes from a passage to the limit in the
norms of the matrices over suitable bases (Remark 21.2, p. 335 of {cite}`Pisier2003`).

Homogeneous operator spaces were introduced by Pisier, as Zhang says, and Zhang found the formula for $d_{\mathrm{cb}}$ in
{prf:ref}`thm-homogeneous-distance` in 1997 (Definition 1.3, p. 248, and Theorem 3.1, pp. 250–251 of {cite}`Zhang1997`). The paper deduces
from it that the distance of $R_n$ and $C_n$ is $n$, and it reports that this was also shown independently by Mathes (Corollary 3.2, pp.
251–252 of {cite}`Zhang1997`). The proof on this page averages over the powers of a cyclic permutation of a basis, as Zhang does. The proof
in the book of Pisier averages over the group of all permutations (Proposition 10.1, pp. 217–218 of {cite}`Pisier2003`). The argument works
for the norms on matrices of each size separately, and this gives the formula for $d_k$. The criterion with unitary maps is in the same book
(Proposition 9.2.1, p. 172 of {cite}`Pisier2003`).

Goldbring and Sinclair used the same two topologies for operator systems, with linear bijections that preserve the unit, in a paper of 2017
on the model theory of operator systems (Section 2 of {cite}`GoldbringSinclair2017`).

The description of weak convergence by admissible bases, the convergence of the marked maps, the basis of an operator system in
{prf:ref}`lem-auerbach-operator-system`, and the joint treatment of $OS_n$, $OSy_n$, and $HH_n$, in particular the proof that $HH_n$ is
weakly closed, are taken from a preprint of Lupini of 2026 (Section 5.1 and Lemmas 6.3 and 6.4 of {cite}`LupiniOperatorPlanes2026`), which
has not been refereed. The proofs are given here in full. There {prf:ref}`lem-marked-maps` is stated for points of continuity. Strong
convergence of the given sequence is all that the proof uses.

% formalisation-note

Mathlib has no declarations for the notions of this page. The library Tau Ceti proves Auerbach's lemma for real and complex normed spaces in
the file `TauCeti/Analysis/Normed/Module/Bases/Auerbach.lean`, and it defines the Banach–Mazur distance of normed spaces in
`TauCeti/Analysis/Normed/Module/BanachMazur.lean`, with the proof that the infimum is attained in finite dimension. The code does not cover
the completely bounded distance, the level distances, the sets $OS_n$, $OSy_n$, and $HH_n$ with their two topologies, homogeneous operator
spaces, and marked bases.
