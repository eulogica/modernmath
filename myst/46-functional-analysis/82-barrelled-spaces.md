(sec-barrelled-spaces)=
# Barrelled spaces and spaces of operators

Barrelled spaces are the locally convex spaces in which the uniform boundedness principle
holds: every pointwise bounded family of continuous linear maps on them is equicontinuous. Baire
spaces, and so Banach and Fréchet spaces, are barrelled. Spaces of continuous linear maps
carry the topologies of uniform convergence on families of bounded sets, among them the
topologies of pointwise, compact and bounded convergence; on spaces with the Heine–Borel
property the last two agree. For Banach spaces the Banach–Steinhaus theorem below is
{prf:ref}`thm-uniform-boundedness`.

The conventions are those of [](#sec-locally-convex-spaces): topological vector spaces
need not be Hausdorff, and the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$. We
write $L(E,G)$ for the space of continuous linear maps between topological vector spaces $E$
and $G$ over $\mathbb{F}$.

This entry contains barrels and barrelled spaces ({prf:ref}`def-barrelled-space` and
{prf:ref}`prop-barrels`); the theorem that Baire spaces are barrelled
({prf:ref}`thm-baire-barrelled`); the Banach–Steinhaus theorem for barrelled spaces
({prf:ref}`thm-barrelled-banach-steinhaus`) and the continuity of pointwise limits
({prf:ref}`cor-barrelled-pointwise-limit`); the topologies of uniform convergence on spaces
of operators ({prf:ref}`def-s-topology` and {prf:ref}`prop-s-topology`); and the
Heine–Borel property and Montel spaces ({prf:ref}`def-montel-space` and
{prf:ref}`prop-heine-borel-normed`, {prf:ref}`prop-heine-borel-permanence`
and {prf:ref}`prop-montel-compact-convergence`). Its statements are formalised in Mathlib and in Tau
Ceti, in the files named in the formalisation note at the end of the entry.

:::{prf:definition} Barrels and barrelled spaces
:label: def-barrelled-space

Let $E$ be a topological vector space over $\mathbb{F}$. A *barrel* in $E$ is a closed,
absolutely convex, absorbent subset of $E$ (Definition 4.1(i) of {cite}`Osborne2014`). A seminorm $p$
on $E$ is *lower semicontinuous* if $\{x\in E:p(x)\leq t\}$ is closed for every
$t\in\mathbb{R}$. The space $E$ is *barrelled* if every lower semicontinuous seminorm on
$E$ is continuous. Osborne calls a Hausdorff locally convex space barrelled when every barrel is
a neighbourhood of $0$ (Definition 4.1(ii) of {cite}`Osborne2014`); the two definitions agree
(compare {prf:ref}`prop-barrels`(3)). Bourbaki defines barrels in this way, and calls a
locally convex space barrelled when every barrel is a neighbourhood of $0$, or equivalently
every lower semicontinuous seminorm is continuous
(Chapter III, §4, no. 1, Definitions 1 and 2 of {cite}`Bourbaki1987TVS`).
:::

:::{prf:proposition} Barrels and lower semicontinuous seminorms
:label: prop-barrels

Let $E$ be a topological vector space over $\mathbb{F}$.

1. If $p$ is a lower semicontinuous seminorm on $E$, then $\{x:p(x)\leq1\}$ is a barrel.
1. If $B$ is a barrel, its Minkowski functional $g_B$ is a lower semicontinuous seminorm and
   $B=\{x:g_B(x)\leq1\}$.
1. $E$ is barrelled if and only if every barrel in $E$ is a neighbourhood of $0$.

For locally convex spaces, Köthe proves (1) and (2) (§21, no. 2, proof of (3) of {cite}`Koethe1969`),
and (3) follows from §21, no. 2, (2) and (3) of {cite}`Koethe1969`, where barrelled spaces are
defined by barrels. For locally convex spaces, Bourbaki proves (1), (3), and that every barrel is
$\{x:p(x)\leq1\}$ for some lower semicontinuous seminorm $p$
(Chapter III, §4, no. 1, Proposition 1 and its corollary of {cite}`Bourbaki1987TVS`). For every topological vector space, Trèves proves that $g_B$ is the unique
seminorm whose closed unit ball is $B$, and that it is continuous if and only if $B$ is a
neighbourhood of $0$ (Proposition 7.5 of {cite}`Treves1967`).
:::

:::{prf:proof}
(1) The set is closed by lower semicontinuity. It is absolutely convex by the argument for
balls in {prf:ref}`prop-seminorm-properties`(2), and absorbent because it contains the
absorbent set $B_p(0,1)$. (2) By {prf:ref}`prop-minkowski-functionals`(2) and (3)
(Theorem 1.35(c) and (d) of {cite}`Rudin1991`), $g_B$ is a seminorm and $B\subseteq\{g_B\leq1\}$. If $g_B(x)\leq1$ and $t>1$, then $x\in tB$, so $t^{-1}x\in
B$; letting $t\to1$ and using that $B$ is closed gives $x\in B$. Hence $\{g_B\leq t\}=tB$ is
closed for $t>0$, so is $\{g_B\leq0\}=\bigcap_{t>0}tB$, and $\{g_B\leq t\}=\emptyset$ for $t<0$.
(3) If $E$ is barrelled and $B$ is a barrel, then $g_B$ is continuous, so $B$ contains the open
neighbourhood $\{g_B<1\}$ of $0$. Conversely, if every barrel is a neighbourhood of $0$ and $p$ is
a lower semicontinuous seminorm, then the barrel $\{p\leq1\}$, which lies in $B_p(0,2)$, is a
neighbourhood of $0$, and $p$ is continuous by {prf:ref}`prop-seminorm-continuity`(1).
:::

:::{prf:theorem} Baire spaces are barrelled
:label: thm-baire-barrelled

A topological vector space over $\mathbb{F}$ that is a Baire space is barrelled. In particular,
Fréchet spaces, and so Banach spaces, are barrelled. Osborne proves that a Hausdorff locally
convex space of the second category is barrelled, and that Fréchet spaces are barrelled
(Theorem 4.5 of {cite}`Osborne2014`). Bourbaki proves both statements for locally convex spaces
(Chapter III, §4, no. 1, Proposition 2 and its corollary of {cite}`Bourbaki1987TVS`). Meise and Vogt prove that Fréchet spaces are
barrelled (Proposition 23.23 of {cite}`MeiseVogt1997`).
:::

:::{prf:proof}
Let $p$ be a lower semicontinuous seminorm on $E$. The sets $\{p\leq n\}$, $n\geq1$, are closed
and cover $E$, so, as $E$ is a Baire space, one of them has an interior point $x_0$: there is a neighbourhood $V$ of $0$
with $x_0+V\subseteq\{p\leq n\}$. For $v\in V$, $p(v)\leq p(x_0+v)+p(x_0)\leq2n$, so $V\subseteq
B_p(0,2n+1)$, and $p$ is continuous by {prf:ref}`prop-seminorm-continuity`(1). A Fréchet
space is completely metrizable, hence a Baire space by {prf:ref}`thm-baire-category`.
:::

:::{prf:theorem} Banach–Steinhaus theorem
:label: thm-barrelled-banach-steinhaus

Let $E$ be a barrelled space and $G$ a locally convex space over $\mathbb{F}$, and let
$\mathcal{T}\subseteq L(E,G)$ be *pointwise bounded*, that is, $\{T(x):T\in\mathcal{T}\}$
is bounded for every $x\in E$. Then $\mathcal{T}$ is *equicontinuous*: for every
neighbourhood $V$ of $0$ in $G$ there is a neighbourhood $U$ of $0$ in $E$ with $T(U)\subseteq V$
for every $T\in\mathcal{T}$. Osborne proves this for Hausdorff spaces
(Proposition 4.14(a) and Theorem 4.16(d) of {cite}`Osborne2014`). Bourbaki proves it for locally convex $E$
(Chapter III, §4, no. 2, Theorem 1 of {cite}`Bourbaki1987TVS`). Meise and Vogt prove it for Hausdorff
locally convex $E$ and $G$ (Proposition 23.27 of {cite}`MeiseVogt1997`).
:::

:::{prf:proof}
If $\mathcal{T}$ is empty there is nothing to prove. Otherwise, by
{prf:ref}`thm-locally-convex-seminorms` and {prf:ref}`prop-seminorm-topology`(1),
$V$ contains $B_q(0,r)$ for a continuous seminorm $q$ on $G$ and some $r>0$. By
{prf:ref}`prop-bounded-seminorms`, $p(x)=\sup_{T\in\mathcal{T}}q(T(x))$ is finite for
every $x$; it is a seminorm, and it is lower semicontinuous, as
$\{p\leq t\}=\bigcap_T\{x:q(T(x))\leq t\}$ is an intersection of closed sets. Since $E$ is
barrelled, $p$ is continuous, so $U=B_p(0,r)$ is a neighbourhood of $0$, and $q(T(x))<r$ for
$x\in U$ and $T\in\mathcal{T}$.
:::

:::{prf:corollary} Pointwise limits of continuous linear maps
:label: cor-barrelled-pointwise-limit

Let $E$ be a barrelled space and $G$ a Hausdorff locally convex space over $\mathbb{F}$, and let
$(T_n)$ be a sequence in $L(E,G)$ such that $T(x)=\lim_nT_n(x)$ exists for every $x\in E$. Then
$T$ is linear and continuous. Osborne proves the linearity (Proposition 4.19 of {cite}`Osborne2014`),
and Rudin proves the continuity when the topology of $E$ is defined by a complete
translation-invariant metric (Theorem 2.8 of {cite}`Rudin1991`). Bourbaki proves it for locally convex $E$,
together with the uniform convergence of $(T_n)$ to $T$ on totally bounded subsets of $E$
(Chapter III, §4, no. 2, Corollary 2 to Theorem 1 of {cite}`Bourbaki1987TVS`).
:::

:::{prf:proof}
Limits in $G$ are unique, and addition and scalar multiplication are continuous, so
$T(ax+by)=\lim_n(aT_n(x)+bT_n(y))=aT(x)+bT(y)$ (proof of Proposition 4.19 of {cite}`Osborne2014`).
For each $x$, the set $\{T(x)\}\cup\{T_n(x):n\geq1\}$ is compact, hence bounded
({prf:ref}`prop-tvs-bounded-sets`(3)), so $\{T_n\}$ is pointwise bounded and, by
{prf:ref}`thm-barrelled-banach-steinhaus`, equicontinuous. Let $V$ be a closed neighbourhood
of $0$ in $G$ ({prf:ref}`prop-balanced-neighbourhoods`) and $U$ a neighbourhood of $0$ in
$E$ with $T_n(U)\subseteq V$ for all $n$. Then $T(U)\subseteq V$, as $V$ is closed, so $T$ is
continuous at $0$, hence continuous.
:::

:::{prf:definition} Topologies of uniform convergence
:label: def-s-topology

Let $E$ and $G$ be topological vector spaces over $\mathbb{F}$, and let $\mathfrak{S}$ be a
non-empty family of bounded subsets of $E$ that is directed, that is, any two members of
$\mathfrak{S}$ are contained in a third. For $A\in\mathfrak{S}$ and a neighbourhood $V$ of $0$ in
$G$, let $N(A,V)=\{T\in L(E,G):T(A)\subseteq V\}$. The *topology of uniform convergence* on $\mathfrak{S}$ is the topology on $L(E,G)$ in which a set $\mathcal{O}$ is open if and only if
for every $T_0\in\mathcal{O}$ there are $A\in\mathfrak{S}$ and $V$ with
$T_0+N(A,V)\subseteq\mathcal{O}$. For the families of finite subsets, of compact subsets and of
bounded subsets of $E$ it is the topology of *pointwise*, of *compact* and of
*bounded convergence*; the space $E^*$ with the topology of bounded convergence is the
*strong dual* of $E$. Osborne defines the topologies of bounded and of pointwise
convergence in this way for locally convex spaces $E$ and $G$, and notes that on $E^*$ the
topology of bounded convergence is the strong topology (Section 3.6 of {cite}`Osborne2014`). Bourbaki defines this topology, the
$\mathfrak{S}$-topology, for every family $\mathfrak{S}$ of subsets of a set and every topological
vector space $G$, through the uniform structure of $\mathfrak{S}$-convergence, and notes that when
$\mathfrak{S}$ is closed under finite unions the sets $N(A,V)$ form a base of neighbourhoods of $0$
(Chapter III, §3, no. 1, Remark 2 of {cite}`Bourbaki1987TVS`); for locally convex $E$ and $G$ he names the topologies
of pointwise (simple), compact and bounded convergence and the strong dual
(Chapter III, §3, no. 1, Examples 1 to 4 of {cite}`Bourbaki1987TVS`).
:::

:::{prf:proposition} Topologies of uniform convergence
:label: prop-s-topology

Let $E$ be a topological vector space and $G$ a locally convex space over $\mathbb{F}$, and let
$\mathfrak{S}$ be as in {prf:ref}`def-s-topology`.

1. The topology of uniform convergence on $\mathfrak{S}$ is defined by the seminorms
   $p_{A,q}(T)=\sup_{x\in A}q(T(x))$, with $A\in\mathfrak{S}$ and $q$ a continuous seminorm on
   $G$. In particular $L(E,G)$ with this topology is a locally convex space.
1. A net $(T_\lambda)$ converges to $T$ in this topology if and only if it converges to $T$
   uniformly on each $A\in\mathfrak{S}$: for every $A\in\mathfrak{S}$ and every neighbourhood $V$
   of $0$ in $G$ there is $\lambda_0$ with $T_\lambda(x)-T(x)\in V$ for all $x\in A$ and
   $\lambda\geq\lambda_0$.
1. If $G$ is Hausdorff and the members of $\mathfrak{S}$ cover $E$, the topology is
   Hausdorff.
1. If $\mathfrak{S}\subseteq\mathfrak{S}'$, the topology of uniform convergence on
   $\mathfrak{S}$ is coarser than that on $\mathfrak{S}'$.
1. On $E^*=L(E,\mathbb{F})$ the topology of pointwise convergence is the weak\* topology.

Osborne shows, for locally convex $E$ and $G$, that the topologies of bounded and of pointwise
convergence are locally convex (Section 3.6 of {cite}`Osborne2014`). For locally convex $E$ and $G$,
Bourbaki proves (1) (Chapter III, §3, no. 1, corollary to Proposition 1, and formula (1) of {cite}`Bourbaki1987TVS`),
and (3) under the weaker hypothesis that the union of the members of $\mathfrak{S}$ spans a dense
subspace of $E$ (Chapter III, §3, no. 2, Proposition 3 of {cite}`Bourbaki1987TVS`), and notes (5)
(Chapter III, §3, no. 1, Example 4 of {cite}`Bourbaki1987TVS`).
:::

:::{prf:proof}
(1) If $T\in L(E,G)$ and $A\in\mathfrak{S}$, then $T(A)$ is bounded
({prf:ref}`prop-tvs-bounded-sets`(4)), so $p_{A,q}(T)<\infty$ by
{prf:ref}`prop-bounded-seminorms` and {prf:ref}`thm-locally-convex-seminorms`; and
$p_{A,q}$ is a seminorm. By {prf:ref}`thm-locally-convex-seminorms` and
{prf:ref}`prop-seminorm-topology`(1), every neighbourhood $V$ of $0$ in $G$ contains some
$B_q(0,r)$ with $q$ a continuous seminorm, and then $\{p_{A,q}<r\}\subseteq N(A,V)$; conversely
$N(A,B_q(0,r))\subseteq\{p_{A,q}\leq r\}$. A finite set of seminorms $p_{A_i,q_i}$ is dominated
by $p_{A,q}$ with $A\in\mathfrak{S}$ containing every $A_i$ and $q=\max_iq_i$. So the sets
$T_0+N(A,V)$ and the balls of the seminorms $p_{A,q}$ define the same topology, and
{prf:ref}`prop-seminorm-topology` applies. (2) By (1), the sets $T+N(A,V)$ form a base
of neighbourhoods of $T$, and $T_\lambda\in T+N(A,V)$ means that $T_\lambda(x)-T(x)\in V$ for
all $x\in A$. (3) If $T\neq0$, then $T(x)\neq0$ for some $x$ in
some $A\in\mathfrak{S}$, and $q(T(x))>0$ for a continuous seminorm $q$
({prf:ref}`prop-seminorm-hausdorff`); so $p_{A,q}(T)>0$, and
{prf:ref}`prop-seminorm-hausdorff` applies. (4) Every set $N(A,V)$ with $A\in\mathfrak{S}$
is a basic neighbourhood for $\mathfrak{S}'$. (5) For finite $A$ and $q=c|\cdot|$, the seminorms
$p_{A,q}$ are $c\max_{x\in A}|f(x)|$, which define the weak\* topology by
{prf:ref}`prop-weak-topology`(1).
:::

:::{prf:definition} Heine–Borel property and Montel spaces
:label: def-montel-space

A topological vector space over $\mathbb{F}$ has the *Heine–Borel property* if every
closed bounded subset of it is compact (Section 1.8(i) of {cite}`Rudin1991`). A *Montel space*
is a Hausdorff barrelled locally convex space with the Heine–Borel property
(Definition 5.19 of {cite}`Osborne2014`).
:::

:::{prf:proposition} Normed spaces with the Heine–Borel property
:label: prop-heine-borel-normed

A normed space over $\mathbb{F}$ has the Heine–Borel property if and only if it is
finite-dimensional. Rudin proves that a locally bounded space with the Heine–Borel property,
for instance a normed one, is finite-dimensional (Theorem 1.23 of {cite}`Rudin1991`).
:::

:::{prf:proof}
By {prf:ref}`prop-bounded-seminorms`, the bounded subsets of a normed space are those
contained in a closed ball. If the space has the Heine–Borel property, its closed unit ball is
compact, and it is finite-dimensional by {prf:ref}`thm-riesz-compact-ball`. If it is
finite-dimensional, every closed ball $\bar B(0,r)=r\bar B(0,1)$ is compact by the same theorem,
and a closed bounded set is a closed subset of such a ball.
:::

:::{prf:proposition} Subspaces and products
:label: prop-heine-borel-permanence

Let $E$ be a topological vector space over $\mathbb{F}$.

1. If $E$ has the Heine–Borel property, so does every closed linear subspace of $E$ with the
   subspace topology.
1. A product of Hausdorff topological vector spaces with the Heine–Borel property, with the
   product topology, has the Heine–Borel property.

Köthe proves that products of Montel spaces are Montel spaces
(§27, no. 2, (4) of {cite}`Koethe1969`); the part of his proof that concerns bounded sets is the
proof of (2).
:::

:::{prf:proof}
(1) If $M$ is a closed subspace and $B\subseteq M$ is closed and bounded in $M$, it is closed in
$E$, and bounded in $E$ by {prf:ref}`prop-tvs-bounded-sets`(4) applied to the inclusion; so it
is compact. (2) Let $B$ be a closed bounded subset of $\prod_iE_i$. Each projection $\pi_i(B)$ is
bounded ({prf:ref}`prop-tvs-bounded-sets`(4)), so its closure $K_i$ is closed and bounded
({prf:ref}`prop-bounded-closure`), hence compact. Then $B$ is a closed subset of
$\prod_iK_i$, which is compact by Tychonoff's theorem, so $B$ is compact.
:::

:::{prf:proposition} Compact and bounded convergence
:label: prop-montel-compact-convergence

Let $E$ be a Hausdorff topological vector space over $\mathbb{F}$ with the Heine–Borel
property and $G$ a locally convex space over $\mathbb{F}$. On $L(E,G)$ the topologies of compact
convergence and of bounded convergence coincide. Trèves proves this for Montel spaces $E$,
which he takes to be Hausdorff, locally convex and barrelled
(Definition 34.2 of {cite}`Treves1967`), and every topological vector space $G$
(Proposition 34.5 of {cite}`Treves1967`); his proof uses only that the closure of a bounded subset of
$E$ is compact.
:::

:::{prf:proof}
Compact sets are bounded ({prf:ref}`prop-tvs-bounded-sets`(3)), so the topology of compact
convergence is coarser, by {prf:ref}`prop-s-topology`(4). Conversely, a bounded set $A$
lies in its closure $\bar A$, which is closed and bounded ({prf:ref}`prop-bounded-closure`)
and so compact; and $N(\bar A,V)\subseteq N(A,V)$. So every basic neighbourhood of $0$ for bounded
convergence contains one for compact convergence.
:::

% formalisation-note

The formalisation links in this entry point to Mathlib, including the files
`Barrelled.lean` and `StrongTopology.lean` (by Anatole Dedecker) and
`Montel.lean` (by Moritz Doll) of the directory `Mathlib/Analysis/LocallyConvex`,
and `UniformConvergenceCLM.lean` and `ContinuousLinearMap.lean` (by Anatole
Dedecker and Yury Kudryashov), `PointwiseConvergenceCLM.lean` (by Moritz Doll) and
`CompactConvergenceCLM.lean` (by Anatole Dedecker, Yury Kudryashov and Moritz Doll) of the
directory `Mathlib/Topology/Algebra/Module/Spaces`; and to the file `Montel.lean`
of the directory `TauCeti/Analysis/LocallyConvex` of Tau Ceti. Mathlib defines barrelled
spaces by lower semicontinuous seminorms, over any non-trivially normed field, and does not
define barrels. Its class `MontelSpace` is the Heine–Borel property alone, without the
barrelled and Hausdorff conditions of {prf:ref}`def-montel-space`. Its spaces of operators
are type synonyms of the space of continuous linear maps, one for each family $\mathfrak{S}$, and
its Banach–Steinhaus theorem concludes uniform equicontinuity, which for linear maps is
equicontinuity in the sense of {prf:ref}`thm-barrelled-banach-steinhaus`.
