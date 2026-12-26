(sec-weak-operator-topology)=
# The weak operator topology

The weak operator topology is the topology on a space of continuous linear maps in which a net of
maps converges if it converges at every point, tested against every continuous linear functional
on the target space.

For instance, the powers of the unilateral shift $S$ on $\ell^2$ converge to $0$ in the weak
operator topology, because $\langle S^nx,y\rangle\to0$ for all $x,y\in\ell^2$, although every $S^n$
is an isometry, so that $S^nx$ does not converge to $0$ for any $x\neq0$.

This page contains the following. The weak operator topology is defined on the space $L(E,F)$ of
continuous linear maps between topological vector spaces, beside the strong operator topology, that
of pointwise convergence ({prf:ref}`def-weak-operator-topology`). Convergence, and continuity
of maps into $L(E,F)$, are tested on the functions $A\mapsto y(Ax)$
({prf:ref}`prop-wot-convergence`); the topology is locally convex, defined by the seminorms
$|y(Ax)|$ ({prf:ref}`prop-wot-seminorms`), and coarser than the strong operator topology
({prf:ref}`prop-wot-comparison`). Composition is continuous in each factor
({prf:ref}`prop-wot-composition`) but not jointly ({prf:ref}`ex-wot-shift`). The weak and
the strong operator topology have the same continuous linear functionals
({prf:ref}`thm-operator-topology-functionals`) and the same closed convex sets
({prf:ref}`cor-wot-sot-convex`). For normed spaces, bounded nets can be tested on total sets
({prf:ref}`prop-wot-bounded-nets`), sets that are bounded in the weak operator topology are
bounded in norm ({prf:ref}`prop-wot-bounded-sets`), and the closed unit ball of $B(E,F)$ is
compact exactly when $F$ is reflexive ({prf:ref}`thm-wot-ball-compact`). For Hilbert spaces the
topology is given by the functions $\langle Ax,y\rangle$ and the adjoint is continuous
({prf:ref}`prop-wot-hilbert`), and it agrees with the strong operator topology on isometries
and on projections ({prf:ref}`prop-wot-sot-isometries`).

The conventions of the area hold ([](#sec-about-functional-analysis)): $\mathbb{F}$ is
$\mathbb{R}$ or $\mathbb{C}$, topological vector spaces need not be Hausdorff, $L(E,F)$ is the vector
space of continuous linear maps between topological vector spaces $E$ and $F$ over $\mathbb{F}$, and
$E^*=L(E,\mathbb{F})$. For normed spaces $L(E,F)=B(E,F)$, with the operator norm. The abbreviations
WOT and SOT stand for the weak and the strong operator topology.

:::{prf:definition} Weak and strong operator topologies on $L(E,F)$
:label: def-weak-operator-topology

Let $E$ and $F$ be topological vector spaces over $\mathbb{F}$. The *weak operator topology*
(WOT) on $L(E,F)$ is the coarsest topology for which the function $L(E,F)\to\mathbb{F}$,
$A\mapsto y(Ax)$, is continuous for every $x\in E$ and every $y\in F^*$. The *strong operator topology* (SOT) on $L(E,F)$ is the topology of pointwise convergence
({prf:ref}`def-s-topology`). The weak operator topology is not the weak topology
of $L(E,F)$ as a topological vector space, for instance of the normed space $B(E,F)$, which is defined
by all continuous linear functionals on that space.
:::

:::{prf:proposition} Convergence and continuity
:label: prop-wot-convergence

Let $E$ and $F$ be topological vector spaces over $\mathbb{F}$, and let $L(E,F)$ carry the weak
operator topology.

1. A net $(A_\lambda)$ in $L(E,F)$ converges to $A\in L(E,F)$ if and only if
   $y(A_\lambda x)\to y(Ax)$ for every $x\in E$ and $y\in F^*$, that is, if and only if
   $A_\lambda x\to Ax$ in the weak topology of $F$ for every $x\in E$.
1. A map $g$ from a topological space $Z$ to $L(E,F)$ is continuous, or continuous at a point
   $z_0\in Z$, if and only if the function $z\mapsto y(g(z)x)$ is so for every $x\in E$ and
   $y\in F^*$.
1. If $F^*$ separates the points of $F$, for instance if $F$ is a Hausdorff locally convex space,
   then $A\in L(E,F)$ is determined by the numbers $y(Ax)$, and
   $A\mapsto(y(Ax))_{(x,y)}$ is a homeomorphism of $L(E,F)$ onto a subspace of the product space
   $\mathbb{F}^{E\times F^*}$. In particular $L(E,F)$ is then a regular Hausdorff space.
:::

:::{prf:proof}
The weak operator topology is the topology induced by the map
$\Phi\colon L(E,F)\to\mathbb{F}^{E\times F^*}$, $\Phi(A)=(y(Ax))_{(x,y)}$: its open sets are the
preimages of the open sets of the product. So a net converges if and only if its image under $\Phi$
does, that is, coordinate by coordinate, and a map $g$ into $L(E,F)$ is continuous (at $z_0$) if and
only if $\Phi\circ g$ is, that is, if and only if its coordinates are
({prf:ref}`prop-initial-topologies`(2) and {prf:ref}`prop-product-continuity`(1)). This proves (2)
and the first form of (1); the second form is the description of convergence in the weak topology of $F$
({prf:ref}`prop-weak-topology`(2)). (3) If $\Phi(A)=\Phi(B)$ and $F^*$ separates the points of
$F$, then $Ax=Bx$ for every $x\in E$, so $\Phi$ is injective, and a homeomorphism onto its image. A
product of copies of $\mathbb{F}$ is regular and Hausdorff, and so are its subspaces
({prf:ref}`prop-regular-permanence` and {prf:ref}`prop-hausdorff-permanence`). If $F$ is a
Hausdorff locally convex space, then $F^*$ separates its points
({prf:ref}`cor-separating-dual`).
:::

:::{prf:proposition} Seminorms
:label: prop-wot-seminorms

Let $E$ and $F$ be topological vector spaces over $\mathbb{F}$. The weak operator topology of
$L(E,F)$ is the topology defined by the seminorms $p_{x,y}(A)=|y(Ax)|$, with $x\in E$ and
$y\in F^*$. So $L(E,F)$ with this topology is a locally convex space, and the sets
$$
\{A\in L(E,F):|y_i(Ax_i-A_0x_i)|<\varepsilon\text{ for }i=1,\dots,n\},
$$
with $n\geq1$, $x_1,\dots,x_n\in E$, $y_1,\dots,y_n\in F^*$, and $\varepsilon>0$, form a base of
neighbourhoods of $A_0\in L(E,F)$. It is Hausdorff if $F^*$ separates the points of $F$.
:::

:::{prf:proof}
The $p_{x,y}$ are seminorms, and the topology that they define is locally convex
({prf:ref}`prop-seminorm-topology`(5)) and has the sets of the statement as a base of
neighbourhoods of $A_0$ ({prf:ref}`prop-seminorm-topology`(1)). A net converges to $A$ in it if
and only if $y(A_\lambda x)-y(Ax)\to0$ for all $x$ and $y$
({prf:ref}`prop-seminorm-topology`(3)), so by {prf:ref}`prop-wot-convergence`(1) it has
the same convergent nets as the weak operator topology, and the two topologies are equal. The last
statement is {prf:ref}`prop-wot-convergence`(3).
:::

:::{prf:proposition} Comparison of topologies
:label: prop-wot-comparison

Let $E$ and $F$ be topological vector spaces over $\mathbb{F}$.

1. The weak operator topology of $L(E,F)$ is coarser than the strong operator topology, which is
   coarser than the topology of bounded convergence. If $E$ and $F$ are normed spaces, the weak
   and the strong operator topology of $B(E,F)$ are coarser than the topology of the operator norm.
1. On $E^*=L(E,\mathbb{F})$ the weak and the strong operator topology are both the weak\* topology.
1. The linear bijection $L(\mathbb{F},F)\to F$, $A\mapsto A1$, takes the weak operator topology to
   the weak topology of $F$ and the strong operator topology to the topology of $F$.
:::

:::{prf:proof}
(1) Finite sets are bounded, so the topology of pointwise convergence is coarser than that of bounded
convergence. If $A_\lambda x\to Ax$ in $F$ for every $x$, then $y(A_\lambda x)\to y(Ax)$ for every $x$
and every $y\in F^*$. For normed spaces, $\|A_\lambda x-Ax\|\leq\|A_\lambda-A\|\,\|x\|$. (2) The dual of
$\mathbb{F}$ consists of the maps $c\mapsto ac$ with $a\in\mathbb{F}$, so in both topologies
$f_\lambda\to f$ means that $f_\lambda(x)\to f(x)$ for every $x\in E$, which is weak\* convergence
({prf:ref}`prop-weak-topology`(2)). (3) A linear map $A$ on $\mathbb{F}$ is $c\mapsto cA1$, and
it is continuous for every value of $A1\in F$. By {prf:ref}`prop-wot-convergence`(1),
$A_\lambda\to A$ in the weak operator topology if and only if $cA_\lambda1\to cA1$ weakly for every
$c\in\mathbb{F}$, that is, $A_\lambda1\to A1$ weakly; and $A_\lambda\to A$ pointwise if and only if
$A_\lambda1\to A1$ in $F$.
:::

:::{prf:proposition} Continuity of composition
:label: prop-wot-composition

Let $E$, $F$, and $G$ be topological vector spaces over $\mathbb{F}$.

1. For $T\in L(E,F)$ and $R\in L(F,G)$ the linear maps $L(F,G)\to L(E,G)$, $B\mapsto BT$, and
   $L(E,F)\to L(E,G)$, $A\mapsto RA$, are continuous for the weak operator topologies. In particular,
   for $T\in L(E,E)$ the maps $A\mapsto AT$ and $A\mapsto TA$ of $L(E,E)$ into itself are continuous
   for the weak operator topology.
1. Let $E$, $F$, and $G$ be normed spaces, $(B_\lambda)$ a net in $B(F,G)$ that is bounded in
   norm and converges to $B\in B(F,G)$ in the weak operator topology, and $(A_\lambda)$ a net in
   $B(E,F)$, indexed by the same set, that converges to $A\in B(E,F)$ in the strong operator
   topology. Then $B_\lambda A_\lambda\to BA$ in the weak operator topology.
:::

:::{prf:proof}
(1) For $x\in E$ and $z\in G^*$ the functions $B\mapsto z(BTx)$ and $A\mapsto z(RAx)=(z\circ R)(Ax)$
are continuous, since $Tx\in F$ and $z\circ R\in F^*$, so
{prf:ref}`prop-wot-convergence`(2) applies. (2) Let $\|B_\lambda\|\leq C$ for all $\lambda$. For
$x\in E$ and $z\in G^*$,
$$
|z(B_\lambda A_\lambda x)-z(BAx)|\leq\|z\|\,C\,\|A_\lambda x-Ax\|+|z(B_\lambda Ax)-z(BAx)|,
$$
and both terms converge to $0$.
:::

:::{prf:theorem} Continuous functionals for the operator topologies
:label: thm-operator-topology-functionals

Let $E$ be a topological vector space and $F$ a locally convex space over $\mathbb{F}$. For a linear
functional $\varphi\colon L(E,F)\to\mathbb{F}$ the following are equivalent:

1. $\varphi$ is continuous for the strong operator topology;
1. $\varphi$ is continuous for the weak operator topology;
1. there are $n\geq1$, $x_1,\dots,x_n\in E$, and $y_1,\dots,y_n\in F^*$ with
   $\varphi(A)=\sum_{i=1}^ny_i(Ax_i)$ for every $A\in L(E,F)$.
:::

:::{prf:proof}
(3) implies (2) by the definition of the weak operator topology, and (2) implies (1) because the weak
operator topology is coarser than the strong one ({prf:ref}`prop-wot-comparison`(1)). Assume
(1). The strong operator topology is defined by the seminorms $A\mapsto\max_{x\in X}q(Ax)$, with
$X\subseteq E$ finite and $q$ a continuous seminorm on $F$
({prf:ref}`prop-s-topology`(1)). Since $|\varphi|$ is a continuous seminorm, it is bounded by a
constant times the maximum of finitely many of these seminorms
({prf:ref}`prop-seminorm-continuity`(3)). Taking the union $\{x_1,\dots,x_n\}$ of the finite
sets, which may be supposed non-empty, and the maximum of the seminorms on $F$, multiplied by the
constant, one gets a continuous seminorm $q$ on $F$ with
$$
|\varphi(A)|\leq\max_{1\leq i\leq n}q(Ax_i)\quad\text{for every }A\in L(E,F).
$$
On the product $F^n$, a topological vector space, $p(z_1,\dots,z_n)=\max_iq(z_i)$ is a continuous
seminorm. Let $M=\{(Ax_1,\dots,Ax_n):A\in L(E,F)\}$, a linear subspace of $F^n$. By the inequality,
$\psi(Ax_1,\dots,Ax_n)=\varphi(A)$ defines a linear functional $\psi$ on $M$ with $|\psi|\leq p$ on
$M$. It extends to a continuous linear functional $\psi$ on $F^n$
({prf:ref}`thm-locally-convex-hahn-banach`(1)). Let $y_i(z)$ be the value of $\psi$ at the element of
$F^n$ with $i$th coordinate $z$ and the other coordinates $0$. Then $y_i\in F^*$ and
$\varphi(A)=\psi(Ax_1,\dots,Ax_n)=\sum_iy_i(Ax_i)$.
:::

:::{prf:corollary} Closed convex sets of operators
:label: cor-wot-sot-convex

Let $E$ be a topological vector space and $F$ a locally convex space over $\mathbb{F}$. A convex
subset of $L(E,F)$ has the same closure in the weak and in the strong operator topology. In
particular a convex set, for instance a linear subspace, is closed in the weak operator topology if
and only if it is closed in the strong operator topology.
:::

:::{prf:proof}
Let $L$ be $L(E,F)$ with the strong operator topology, a locally convex space
({prf:ref}`prop-s-topology`(1)). By {prf:ref}`thm-operator-topology-functionals` the elements
of $L^*$ are the finite sums of functionals $A\mapsto y(Ax)$ with $x\in E$ and $y\in F^*$, so a topology
makes all elements of $L^*$ continuous if and only if it makes these functionals continuous. Hence the
weak topology $\sigma(L,L^*)$ is the weak operator topology, and Mazur's theorem
({prf:ref}`thm-locally-convex-mazur`) says that the closures of a convex set in the two topologies
agree.
:::

:::{prf:proposition} Bounded nets
:label: prop-wot-bounded-nets

Let $E$ and $F$ be normed spaces over $\mathbb{F}$, and let $X\subseteq E$ and $Y\subseteq F^*$ have
dense linear spans, in the norm topologies. Let $(A_\lambda)$ be a net in $B(E,F)$ with
$\sup_\lambda\|A_\lambda\|<\infty$, and let $A\in B(E,F)$.

1. $A_\lambda\to A$ in the weak operator topology if and only if $y(A_\lambda x)\to y(Ax)$ for every
   $x\in X$ and $y\in Y$.
1. $A_\lambda\to A$ in the strong operator topology if and only if $A_\lambda x\to Ax$ for every
   $x\in X$.
1. If $E$ is separable, the closed unit ball of $B(E,F)$ is metrizable in the strong operator
   topology, and if $E$ and $F^*$ are separable, it is metrizable in the weak operator topology.
:::

:::{prf:proof}
Let $C\geq\|A\|$ and $C\geq\|A_\lambda\|$ for all $\lambda$. (1) Let $y(A_\lambda x)\to y(Ax)$ for $x\in X$
and $y\in Y$; by linearity this holds for $x$ and $y$ in the linear spans of $X$ and $Y$. For $x\in E$,
$y\in F^*$, and $x_0$ and $y_0$ in these spans,
$$
|y(A_\lambda x-Ax)|\leq|y_0(A_\lambda x_0-Ax_0)|+2C\|y-y_0\|\,\|x_0\|+2C\|y\|\,\|x-x_0\|.
$$
Choosing first $x_0$ and then $y_0$, one makes the last two terms small, and the first converges to
$0$. (2) is similar, with $\|A_\lambda x-Ax\|\leq\|A_\lambda x_0-Ax_0\|+2C\|x-x_0\|$.

(3) Let $\{x_1,x_2,\dots\}$ be dense in the closed unit ball of $E$. For $A$ and $B$ in the closed unit
ball of $B(E,F)$, $d(A,B)=\sum_n2^{-n}\|Ax_n-Bx_n\|$ is a metric, and $d(A_\lambda,A)\to0$ if and only if
$A_\lambda x_n\to Ax_n$ for every $n$, since $\|A_\lambda x_n-Ax_n\|\leq2$; by (2) this is convergence in
the strong operator topology. If $\{y_1,y_2,\dots\}$ is dense in the closed unit ball of $F^*$,
the metric $\sum_{m,n}2^{-m-n}|y_m(Ax_n-Bx_n)|$ defines in the same way, by (1), the weak operator
topology.
:::

:::{prf:proposition} Bounded sets and limits
:label: prop-wot-bounded-sets

Let $E$ and $F$ be normed spaces over $\mathbb{F}$.

1. If $A_\lambda\to A$ in the weak operator topology of $B(E,F)$, then
   $\|A\|\leq\liminf_\lambda\|A_\lambda\|$. In particular, for every $r\geq0$ the ball
   $\{A\in B(E,F):\|A\|\leq r\}$ is closed in the weak operator topology.
1. Let $E$ be a Banach space and $\mathcal{A}\subseteq B(E,F)$ with
   $\sup_{A\in\mathcal{A}}|y(Ax)|<\infty$ for every $x\in E$ and $y\in F^*$. Then
   $\sup_{A\in\mathcal{A}}\|A\|<\infty$. In particular a sequence in $B(E,F)$ that converges in the weak
   operator topology is bounded in norm.
:::

:::{prf:proof}
(1) For $x\in E$ and $y\in F^*$ of norm at most $1$,
$|y(Ax)|=\lim_\lambda|y(A_\lambda x)|\leq\liminf_\lambda\|A_\lambda\|$, and $\|Ax\|$ is the supremum of
$|y(Ax)|$ over the $y\in F^*$ with $\|y\|\leq1$ ({prf:ref}`cor-norming-functionals`). If
$\|A_\lambda\|\leq r$ for all $\lambda$, then $\|A\|\leq r$. (2) Fix $x\in E$. The functionals
$y\mapsto y(Ax)$ on the Banach space $F^*$, for $A\in\mathcal{A}$, are bounded at every $y$, so their
norms $\|Ax\|$ are bounded ({prf:ref}`thm-uniform-boundedness`). So $\mathcal{A}$ is bounded at every
$x$ of the Banach space $E$, and $\sup_{A\in\mathcal{A}}\|A\|<\infty$ by the same theorem. A
convergent sequence of scalars is bounded, which gives the last statement.
:::

:::{prf:theorem} Compactness of the unit ball
:label: thm-wot-ball-compact

Let $E\neq\{0\}$ be a normed space and $F$ a Banach space over $\mathbb{F}$. The closed unit ball of
$B(E,F)$ is compact in the weak operator topology if and only if $F$ is reflexive. In particular, for
Hilbert spaces $H$ and $K$ the closed unit ball of $B(H,K)$ is compact in the weak operator topology.
:::

:::{prf:proof}
Let $F$ be reflexive. For $x\in E$ let $F_x$ be the closed ball of $F$ with centre $0$ and radius
$\|x\|$, with the weak topology; it is a compact Hausdorff space ({prf:ref}`thm-kakutani`), and so
is the product $P=\prod_{x\in E}F_x$ ({prf:ref}`thm-tychonoff`). The map $A\mapsto(Ax)_{x\in E}$ is a
homeomorphism of the closed unit ball $\mathcal{B}$ of $B(E,F)$, with the weak operator topology, onto a
subspace of $P$ ({prf:ref}`prop-wot-convergence`(1)). The image is the set of the
$f\in P$ with $f(x+cx')=f(x)+cf(x')$ for all $x,x'\in E$ and $c\in\mathbb{F}$, since such an $f$ is a
linear map with $\|f(x)\|\leq\|x\|$. For fixed $x$, $x'$, and $c$ the condition says that
$y(f(x+cx'))=y(f(x))+cy(f(x'))$ for every $y\in F^*$, so it defines a closed subset of $P$. Hence the
image is closed in $P$, and $\mathcal{B}$ is compact.

Conversely, let $\mathcal{B}$ be compact. There are $x_0\in E$ with $\|x_0\|=1$ and $f\in E^*$ with
$\|f\|=1$ and $f(x_0)=1$ ({prf:ref}`cor-norming-functionals`). The map $A\mapsto Ax_0$ from
$\mathcal{B}$ to the closed unit ball of $F$ with the weak topology is continuous
({prf:ref}`prop-wot-convergence`(1)), and it is surjective: for $z\in F$ with $\|z\|\leq1$, the
operator $x\mapsto f(x)z$ lies in $\mathcal{B}$ and maps $x_0$ to $z$. So the closed unit ball of $F$ is
weakly compact, and $F$ is reflexive ({prf:ref}`thm-kakutani`).

Hilbert spaces are reflexive ({prf:ref}`ex-reflexive-spaces`), which gives the last statement; for
$H=\{0\}$ it is trivial.
:::

:::{prf:proposition} The weak operator topology on Hilbert spaces
:label: prop-wot-hilbert

Let $H$ and $K$ be Hilbert spaces over $\mathbb{F}$, and let $B(H,K)$ carry the weak operator
topology.

1. It is the coarsest topology for which $A\mapsto\langle Ax,y\rangle$ is continuous for all
   $x\in H$ and $y\in K$. So $A_\lambda\to A$ if and only if
   $\langle A_\lambda x,y\rangle\to\langle Ax,y\rangle$ for all $x\in H$ and $y\in K$, and a map $g$ of a
   topological space into $B(H,K)$ is continuous if and only if $z\mapsto\langle g(z)x,y\rangle$ is
   continuous for all $x$ and $y$. For $H=K$ the topologies of
   {prf:ref}`def-weak-operator-topology` are those of {prf:ref}`def-operator-topologies`.
1. The map $B(H,K)\to B(K,H)$, $A\mapsto A^*$, is a homeomorphism for the weak operator topologies.
1. If $\mathbb{F}=\mathbb{C}$ and $H=K$, then $A_\lambda\to A$ if and only if
   $\langle A_\lambda x,x\rangle\to\langle Ax,x\rangle$ for every $x\in H$.
:::

:::{prf:proof}
(1) The elements of $K^*$ are the functionals $\langle\cdot,y\rangle$ with $y\in K$
({prf:ref}`thm-riesz-frechet`), so this is the definition of the weak operator topology and
{prf:ref}`prop-wot-convergence`. The strong operator topology is in both definitions the
coarsest topology for which the maps $A\mapsto Ax$ are continuous. (2)
$\langle A^*y,x\rangle=\overline{\langle Ax,y\rangle}$ is a continuous function of $A$ for all $x$ and
$y$, so $A\mapsto A^*$ is continuous by (1), and it is its own inverse, with the spaces exchanged,
since $A^{**}=A$ ({prf:ref}`prop-hilbert-adjoint`(1)). (3) By
{prf:ref}`prop-quadratic-form`(1), $\langle Ax,y\rangle$ is a linear combination, with
coefficients that do not depend on $A$, of the four numbers $\langle A(x+i^ky),x+i^ky\rangle$.
:::

:::{prf:example} Multiplication is not jointly continuous
:label: ex-wot-shift

Let $S\in B(\ell^2)$ be the unilateral shift, $S(x_1,x_2,\dots)=(0,x_1,x_2,\dots)$, whose adjoint is
$S^*(x_1,x_2,\dots)=(x_2,x_3,\dots)$. Then $S^n\to0$ and $(S^*)^n\to0$ in the weak operator topology,
the second also in the strong operator topology, but $(S^*)^nS^n=I$ for every $n$. So the
multiplication $B(\ell^2)\times B(\ell^2)\to B(\ell^2)$ is not continuous for the weak operator topology,
not even on the closed unit ball.
:::

:::{prf:proof}
For $y\in\ell^2$, $\|(S^*)^ny\|^2=\sum_{k>n}|y_k|^2\to0$, so $(S^*)^n\to0$ in the strong and hence in the
weak operator topology ({prf:ref}`prop-wot-comparison`(1)). For $x,y\in\ell^2$,
$|\langle S^nx,y\rangle|=|\langle x,(S^*)^ny\rangle|\leq\|x\|\,\|(S^*)^ny\|\to0$, so $S^n\to0$ in the weak
operator topology ({prf:ref}`prop-wot-hilbert`(1)). As $S^*S=I$, $(S^*)^nS^n=I$ by induction, and
all these operators have norm at most $1$.
:::

:::{prf:proposition} Isometries and projections
:label: prop-wot-sot-isometries

Let $H$ and $K$ be Hilbert spaces over $\mathbb{F}$.

1. Let $V_\lambda,V\in B(H,K)$ be isometries. If $V_\lambda\to V$ in the weak operator topology, then
   $V_\lambda\to V$ in the strong operator topology. So the two topologies agree on the set of
   isometries of $H$ into $K$, in particular on the unitary group of $B(H)$.
1. The weak and the strong operator topology agree on the set of projections of $B(H)$.
:::

:::{prf:proof}
(1) For $x\in H$, by {prf:ref}`prop-polarization`(1),
$$
\|V_\lambda x-Vx\|^2=\|V_\lambda x\|^2-2\operatorname{Re}\langle V_\lambda x,Vx\rangle+\|Vx\|^2
=2\|x\|^2-2\operatorname{Re}\langle V_\lambda x,Vx\rangle\to2\|x\|^2-2\|Vx\|^2=0.
$$
The other direction is {prf:ref}`prop-wot-comparison`(1). (2) Let $P_\lambda\to P$ in the weak
operator topology, where $P_\lambda$ and $P$ are projections. A projection $Q$ is an orthogonal projection
({prf:ref}`prop-projections`(2)), so $\|Qx\|^2=\langle Qx,x\rangle$
({prf:ref}`prop-orthogonal-projection`(4)). Hence for $x\in H$
$$
\|P_\lambda x-Px\|^2=\langle P_\lambda x,x\rangle-2\operatorname{Re}\langle P_\lambda x,Px\rangle
+\langle Px,x\rangle\to2\langle Px,x\rangle-2\|Px\|^2=0.
$$
:::

% history

The weak and the strong operator topology on the bounded operators of a Hilbert space come from the
paper of von Neumann of 1929 on rings of operators {cite:p}`vonNeumann1929Algebra`, as Davidson records
in the notes to the first chapter of his book of 1996
(Chapter I, Notes and Remarks of {cite}`Davidson1996`). In a paper of 1936 von Neumann compared several
topologies on rings of operators {cite:p}`vonNeumann1936Topology`.

The dual of the space $L(E,F)$ of continuous linear maps between locally convex spaces, with the
topology of pointwise convergence, is determined in the book of Köthe
(§39, 7.(2) of {cite}`Koethe1979`), who identifies it with the tensor product $F^*\otimes E$. Two results of
the treatise of Bourbaki are about the topology of pointwise convergence on equicontinuous sets of linear
maps: it is determined by the values on a total set of points
(Chapter III, §3, Proposition 5 of {cite}`Bourbaki1987TVS`), and such a set of maps is relatively compact if
and only if its values at every point form a relatively compact set
(Chapter III, §3, Corollary 1 of Proposition 4 of {cite}`Bourbaki1987TVS`). For the weak topology of the
target space they give {prf:ref}`prop-wot-bounded-nets` and
{prf:ref}`thm-wot-ball-compact`.

For the operators of a Hilbert space, the statements on bounded nets, continuous functionals, closed
convex sets, and the compactness of the unit ball are in the book of Conway
(Propositions IX.1.3, IX.5.1, and IX.5.5 and Corollary IX.5.2 of {cite}`Conway1990`). The proof of
{prf:ref}`thm-operator-topology-functionals` is that of the book, by the extension of a functional from
a subspace of a power of the target space. Blackadar gives an overview of the operator topologies on a
Hilbert space (Sections I.3.1 and I.3.2 of {cite}`Blackadar2006`), and Davidson defines the weak operator
topology for Banach spaces (Examples 3.1.4(3) of {cite}`Davidson2025`).

% formalisation-note

The definition of the weak operator topology and its first properties are formalised in Mathlib, in the
files `Mathlib/Analysis/LocallyConvex/WeakOperatorTopology.lean` and
`Mathlib/Analysis/InnerProductSpace/WeakOperatorTopology.lean` (by Frédéric Dupuis). There the
space $L(E,F)$ with the weak operator topology is a type of its own,
`ContinuousLinearMapWOT`, for topological vector spaces $E$ and $F$ over normed fields, and the
maps may be semilinear. The strong operator topology is Mathlib's type
`PointwiseConvergenceCLM`. The other links point to Tau Ceti, to the files
`TauCeti/Analysis/LocallyConvex/WeakOperatorTopology.lean`,
`TauCeti/Analysis/Normed/Operator/Dense.lean`,
`TauCeti/Analysis/InnerProductSpace/WeakOperatorTopology/Compact.lean`, and
`TauCeti/Analysis/Normed/Lp/Shift.lean`. In these files the operators take values in a
normed space in the statements on continuous functionals and convex sets, and in a Hilbert
space in the one on compactness. The agreement of the strong and the weak operator topology
on the unitary group is linked to the file
`TauCeti/Analysis/InnerProductSpace/StrongUnitary/Basic.lean`.
