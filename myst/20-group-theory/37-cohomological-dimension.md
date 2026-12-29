(sec-cohomological-dimension-of-groups)=
# Cohomological dimension of groups

The cohomological dimension of a group over a commutative ring is the projective dimension of the trivial module over the group ring, that
is, the largest degree in which the cohomology of the group can be nonzero.

For example, an infinite cyclic group has cohomological dimension $1$ over every nonzero commutative ring, and $\mathbb{Z}^n$ has
cohomological dimension $n$ ({prf:ref}`ex-cohomological-dimension-of-free-abelian-groups`). The group with two elements has infinite
cohomological dimension over $\mathbb{Z}$, because its cohomology with coefficients in $\mathbb{Z}$ is nonzero in every even degree, but it
has cohomological dimension $0$ over $\mathbb{Q}$ ({prf:ref}`prop-cohomological-dimension-of-finite-groups`).

This page contains, as its main results, the theorem that the groups of cohomological dimension at most one are the groups that act without
inversion on a tree with finite vertex stabilisers of invertible order, and that they have a free subgroup of finite index if they are
finitely generated ({prf:ref}`thm-dunwoody-cohomological-dimension-one`, in which one implication is stated without proof); its consequences
for virtually free groups ({prf:ref}`cor-virtually-free-groups-and-cohomological-dimension`); the Stallings–Swan theorem that a torsion-free
group of cohomological dimension at most one is free ({prf:ref}`cor-stallings-swan-theorem`); and the theorem that a finitely generated
amenable group of cohomological dimension at most one is virtually cyclic ({prf:ref}`cor-amenable-groups-of-cohomological-dimension-one`).

It also contains the definition ({prf:ref}`def-cohomological-dimension`) and its description by the cohomology groups
({prf:ref}`prop-cohomological-dimension-and-cohomology`); the behaviour under passage to subgroups, extensions, and other coefficient rings
({prf:ref}`prop-cohomological-dimension-of-subgroups` and {prf:ref}`prop-cohomological-dimension-and-coefficient-rings`); finite groups and
elements of finite order ({prf:ref}`prop-cohomological-dimension-of-finite-groups`); free abelian groups
({prf:ref}`ex-cohomological-dimension-of-free-abelian-groups`); paths in trees ({prf:ref}`lem-paths-without-backtracking-in-a-tree`) and the
bound for groups that act on trees ({prf:ref}`prop-cohomological-dimension-and-trees`); the augmentation ideal of a finitely generated group
({prf:ref}`lem-augmentation-ideal-of-a-finitely-generated-group`) and its projectivity
({prf:ref}`prop-cohomological-dimension-at-most-one`); free groups ({prf:ref}`prop-cohomological-dimension-of-free-groups`); free subgroups
of groups that act on trees with finite stabilisers ({prf:ref}`prop-trees-with-finite-stabilisers`); the infinite dihedral group and locally
finite groups ({prf:ref}`ex-locally-finite-groups-of-cohomological-dimension-one`); and virtually cyclic groups
({prf:ref}`def-virtually-cyclic-group`, {prf:ref}`prop-virtually-cyclic-groups`, and {prf:ref}`ex-virtually-cyclic-groups`).

**Conventions.** Throughout, $G$ is a group and $k$ is a nonzero commutative ring with an identity element. As on
[](#sec-homology-of-groups), $kG$ is the group ring, a $kG$-module is a left module, $k$ is also the trivial $kG$-module, $\varepsilon\colon
kG\to k$ is the augmentation, and $I_G=\ker\varepsilon$ is the augmentation ideal, which has the $k$-basis of the elements $g-1$ with $g\in
G$ and $g\neq1$ ({prf:ref}`lem-augmentation-ideal`). An integer $m$ is *invertible in $k$* if the element $m\cdot1$ of $k$ is a unit. For a
$G$-set $S$ let $k[S]$ be the free $k$-module with the basis $S$, with the action of $G$ that permutes the basis. If $R$ is a set of
representatives of the orbits of $G$ in $S$, and $G_s$ is the stabiliser of $s\in S$, then $S$ is isomorphic to the disjoint union of the
$G$-sets $G/G_s$ with $s\in R$, and $k[S]\cong\bigoplus_{s\in R}k[G/G_s]$.

The projective dimension $\operatorname{pd}_B(M)$ of a module $M$ over a ring $B$ is the one of {prf:ref}`def-global-dimension-of-a-ring`.
Results on projective modules and on projective dimensions that are stated for right modules are used here for left modules as well. There are enough projective modules ({prf:ref}`prop-free-resolutions`). So, for $n\in\mathbb{N}$, $\operatorname{pd}_B(M)\leq n$ if and only if $M$ has a projective resolution $P$ with $P_i=0$ for all $i>n$ ({prf:ref}`thm-projective-dimension-and-resolutions`(2)), which is used below without further mention.
Dimensions are elements of the ordered set $\{-\infty\}\cup\mathbb{N}\cup\{\infty\}$, where $\mathbb{N}$ contains $0$, the supremum of the
empty set is $-\infty$, and $\pm\infty+1=\pm\infty$.

**Left and right modules.** Since $k$ is commutative, the $k$-linear map $\iota\colon kG\to kG$ with $\iota(g)=g^{-1}$ for $g\in G$
satisfies $\iota(ab)=\iota(b)\iota(a)$, and $\iota\circ\iota$ is the identity. So every left $kG$-module is a right $kG$-module with the
action $xa=\iota(a)x$, and conversely. This is an isomorphism between the category of left and the category of right $kG$-modules which does
not change the underlying $k$-modules and maps. It preserves exact sequences and projective modules, and the trivial left module $k$
corresponds to the trivial right module $k$. As $\varepsilon\circ\iota=\varepsilon$, we have $\iota(I_G)=I_G$. Therefore $\iota$ is an
isomorphism from the left ideal $I_G$, regarded as a right module, onto the right ideal $I_G$, and a set $E$ generates the left ideal $I_G$
if and only if $\iota(E)$ generates the right ideal $I_G$.

(sec-first-properties-of-cohomological-dimension)=
## Definition and first properties

:::{prf:definition} Cohomological dimension of a group
:label: def-cohomological-dimension

Let $G$ be a group and $k$ a nonzero commutative ring. The *cohomological dimension* of $G$ over $k$ is the projective dimension of the
trivial $kG$-module $k$,

$$
\operatorname{cd}_k(G)=\operatorname{pd}_{kG}(k)\in\mathbb{N}\cup\{\infty\}.
$$
:::

The cohomological dimension of $G$ without mention of a ring usually means $\operatorname{cd}_{\mathbb{Z}}(G)$.

:::{prf:proposition} Cohomological dimension and cohomology groups
:label: prop-cohomological-dimension-and-cohomology

Let $G$ be a group, $k$ a nonzero commutative ring, and $n\in\mathbb{N}$. The following conditions are equivalent.

1. $\operatorname{cd}_k(G)\leq n$.
1. $H^i(G;M)=0$ for all $i>n$ and all $kG$-modules $M$.
1. $H^{n+1}(G;M)=0$ for all $kG$-modules $M$.
1. The projective dimension of the trivial right $kG$-module $k$ is at most $n$.

If they hold, then $H_i(G;M)=0$ for all $i>n$ and all $kG$-modules $M$. So $\operatorname{cd}_k(G)$ is the supremum of the numbers
$i\in\mathbb{N}$ for which there is a $kG$-module $M$ with $H^i(G;M)\neq0$, and it does not change if right modules are used instead of left
modules.
:::

:::{prf:proof}
By {prf:ref}`thm-group-homology-resolutions`(3) we have $H^i(G;M)\cong\mathrm{Ext}^i_{kG}(k,M)$ for all $i$ and $M$. So the equivalence of
(1) and (2) is {prf:ref}`def-projective-dimension`, and the equivalence of (1) and (3) is
{prf:ref}`thm-characterisations-of-projective-dimension`, for the module $k$ over $kG$. The isomorphism between the category of left and the
category of right modules in the Conventions maps projective resolutions of the left module $k$ to projective resolutions of the right
module $k$, and conversely. So these modules have the same projective dimension, and (1) is equivalent to (4).

Suppose that (1) holds, and let $P$ be a projective resolution of the $kG$-module $k$ with $P_i=0$ for all $i>n$. By
{prf:ref}`thm-group-homology-resolutions`(2) the group $H_i(G;M)$ is isomorphic to $H_i(P\otimes_GM)$, which is zero for $i>n$. The
assertion on the supremum follows from the equivalence of (1) and (2), because $H^0(G;k)=k\neq0$.
:::

:::{prf:proposition} Subgroups and extensions
:label: prop-cohomological-dimension-of-subgroups

Let $H$ be a subgroup of a group $G$, and let $k$ be a nonzero commutative ring.

1. $\operatorname{pd}_{kG}(k[G/H])=\operatorname{cd}_k(H)$.
1. $\operatorname{cd}_k(H)\leq\operatorname{cd}_k(G)$.
1. If the index $[G:H]$ is finite and invertible in $k$, then $\operatorname{cd}_k(H)=\operatorname{cd}_k(G)$.
1. If the index $[G:H]$ is finite and $\operatorname{cd}_k(G)<\infty$, then $\operatorname{cd}_k(H)=\operatorname{cd}_k(G)$.
1. If $H$ is a normal subgroup, then $\operatorname{cd}_k(G)\leq\operatorname{cd}_k(H)+\operatorname{cd}_k(G/H)$.
:::

:::{prf:proof}
As a left $kH$-module, $kG$ is free, and any set of representatives of the right cosets $Hg$ is a basis. As a right $kH$-module it is free
with any set of representatives of the left cosets $gH$ as a basis. By {prf:ref}`prop-projective-modules-are-direct-summands`(2) a
projective module is a direct summand of a free module. So every projective $kG$-module is projective as a $kH$-module. Conversely, the
functor $kG\otimes_{kH}-$ maps projective $kH$-modules to projective $kG$-modules, and it is exact.

(2) A projective resolution of $k$ over $kG$ is also a projective resolution of $k$ over $kH$.

(1) The map $kG\otimes_{kH}k\to k[G/H]$, $g\otimes1\mapsto gH$, is an isomorphism of $kG$-modules. If $P$ is a projective resolution of $k$
over $kH$ with $P_i=0$ for $i>n$, then $kG\otimes_{kH}P$ is a projective resolution of $k[G/H]$ over $kG$ with the same property. So
$\operatorname{pd}_{kG}(k[G/H])\leq\operatorname{cd}_k(H)$. Conversely, a projective resolution of $k[G/H]$ over $kG$ is a projective
resolution over $kH$, and so $\operatorname{pd}_{kH}(k[G/H])\leq\operatorname{pd}_{kG}(k[G/H])$. The subgroup $H$ fixes the element $H$ of
$G/H$ and permutes the other cosets. So the $kH$-module $k$ is a direct summand of $k[G/H]$, and
$\operatorname{cd}_k(H)\leq\operatorname{pd}_{kH}(k[G/H])$ by {prf:ref}`prop-projective-dimension-of-direct-sums`(1).

(3) Let $m=[G:H]$. The $k$-linear map $k[G/H]\to k$ that maps every coset to $1$ and the $k$-linear map $k\to k[G/H]$ that maps $1$ to
$m^{-1}\sum_{x\in G/H}x$ are homomorphisms of $kG$-modules, and $k\to k[G/H]\to k$ is the identity. So $k$ is a direct summand of $k[G/H]$.
By (1) and {prf:ref}`prop-projective-dimension-of-direct-sums`(1) we have $\operatorname{cd}_k(G)\leq\operatorname{cd}_k(H)$. The other
inequality is (2).

(4) Let $n=\operatorname{cd}_k(G)$. By {prf:ref}`prop-cohomological-dimension-and-cohomology` there is a $kG$-module $M$ with
$H^n(G;M)\neq0$, and $H^{n+1}(G;K)=0$ for every $kG$-module $K$. Let $F\to M$ be a surjective homomorphism from a free $kG$-module, with the
kernel $K$. By {prf:ref}`thm-group-homology-resolutions`(3) the long exact sequence of {prf:ref}`prop-tor-ext`(3) for the functors
$\mathrm{Ext}^i_{kG}(k,-)$ contains the exact sequence

$$
H^n(G;F)\to H^n(G;M)\to H^{n+1}(G;K)=0.
$$

So $H^n(G;F)\neq0$. Let $F'$ be the free $kH$-module with the same basis as $F$. Then $F\cong\mathrm{Ind}_H^GF'$
({prf:ref}`def-induced-module`), $\mathrm{Ind}_H^GF'\cong\mathrm{Coind}_H^GF'$ by {prf:ref}`thm-shapiro-lemma`(3), since $H$ has finite
index, and $H^n(H;F')\cong H^n(G;F)\neq0$ by {prf:ref}`thm-shapiro-lemma`(1). So $\operatorname{cd}_k(H)\geq n$, and equality holds by (2).

(5) Let $Q=G/H$. We may assume that $r=\operatorname{cd}_k(H)$ and $n=\operatorname{cd}_k(Q)$ are finite. Let $P$ be a projective resolution
of $k$ over $kQ$ with $P_i=0$ for $i>n$, and regard all $kQ$-modules as $kG$-modules through the homomorphism $G\to Q$. Then $kQ$ is the
$kG$-module $k[G/H]$, whose projective dimension is $r$ by (1). As $P_i$ is a direct summand of a direct sum of copies of $kQ$, we have
$\operatorname{pd}_{kG}(P_i)\leq r$ by {prf:ref}`prop-projective-dimension-of-direct-sums`. Let $K_0=k$, and for $1\leq i\leq n$ let $K_i$
be the image of the map $P_i\to P_{i-1}$. There are exact sequences

$$
0\to K_{i+1}\to P_i\to K_i\to0\qquad(0\leq i<n),
$$

and $K_n\cong P_n$. By {prf:ref}`thm-projective-dimension-and-exact-sequences`(1) we have

$$
\operatorname{pd}_{kG}(K_i)\leq\max\{\operatorname{pd}_{kG}(P_i),\ \operatorname{pd}_{kG}(K_{i+1})+1\}\qquad(0\leq i<n).
$$

By descending induction on $i$ it follows that $\operatorname{pd}_{kG}(K_i)\leq r+n-i$ for $0\leq i\leq n$. For $i=0$ this is the assertion.
:::

:::{prf:proposition} Change of the coefficient ring
:label: prop-cohomological-dimension-and-coefficient-rings

Let $G$ be a group, and let $k\to k'$ be a homomorphism of nonzero commutative rings. Then
$\operatorname{cd}_{k'}(G)\leq\operatorname{cd}_k(G)$. In particular $\operatorname{cd}_k(G)\leq\operatorname{cd}_{\mathbb{Z}}(G)$ for every
nonzero commutative ring $k$.
:::

:::{prf:proof}
Suppose that $\operatorname{cd}_k(G)\leq n$ with $n\in\mathbb{N}$. Then there is an exact sequence

$$
0\to P_n\to\cdots\to P_0\to k\to0
$$

of $kG$-modules in which $P_0,\dots,P_n$ are projective. The $k$-module $kG$ is free, so all modules in this sequence are projective
$k$-modules. Hence the surjective map $P_0\to k$ splits over $k$, its kernel is a direct summand of $P_0$ and therefore a projective
$k$-module, the map from $P_1$ onto this kernel splits over $k$, and so on. So the sequence is, as a sequence of $k$-modules, put together
from split short exact sequences, and it stays exact under the functor $k'\otimes_k-$. Now $k'\otimes_kk\cong k'$ is the trivial
$k'G$-module, and $k'\otimes_kP_i$ is a projective $k'G$-module, because $P_i$ is a direct summand of a free $kG$-module and
$k'\otimes_kkG\cong k'G$. So $\operatorname{cd}_{k'}(G)\leq n$. The last assertion is the case of the homomorphism $\mathbb{Z}\to k$.
:::

:::{prf:proposition} Finite groups and elements of finite order
:label: prop-cohomological-dimension-of-finite-groups

Let $G$ be a group and $k$ a nonzero commutative ring.

1. $\operatorname{cd}_k(G)=0$ if and only if $G$ is finite and its order is invertible in $k$.
1. If $\operatorname{cd}_k(G)<\infty$, then the order of every finite subgroup of $G$ is invertible in $k$. In particular, a group $G$ with
   $\operatorname{cd}_{\mathbb{Z}}(G)<\infty$ is torsion-free.
1. If $G$ is finite, then $\operatorname{cd}_k(G)$ is $0$ or $\infty$. If $G$ is finite and nontrivial, then
   $\operatorname{cd}_{\mathbb{Z}}(G)=\infty$.
:::

:::{prf:proof}
(1) We have $\operatorname{cd}_k(G)=0$ if and only if the $kG$-module $k$ is projective. If $k$ is projective, then the surjective
homomorphism $\varepsilon\colon kG\to k$ has a right inverse $s$ by {prf:ref}`prop-projective-modules-are-direct-summands`(2), and
$e=s(1)=\sum_ga_gg$ is an element of $kG$ with $\varepsilon(e)=1$ and $ge=e$ for all $g\in G$. So all coefficients of $e$ are equal to one
element $a$ of $k$. As $e\neq0$, and as only finitely many coefficients of $e$ are nonzero, $G$ is finite, and $1=\varepsilon(e)=a|G|$.
Conversely, let $G$ be finite and $|G|$ invertible in $k$. Then the $k$-linear map $k\to kG$ with $1\mapsto|G|^{-1}\sum_{g\in G}g$ is a
homomorphism of $kG$-modules and a right inverse of $\varepsilon$. So $k$ is a direct summand of $kG$, and it is projective.

(2) Let $H$ be a finite subgroup of $G$ whose order is not invertible in $k$. Then $|H|$ has a prime divisor $p$ that is not invertible in
$k$, because a product of invertible elements is invertible. By {prf:ref}`thm-cauchy-prime-order` there is a subgroup $C$ of $H$ of the
order $p$. By {prf:ref}`ex-homology-cyclic-groups`(2) we have $H^i(C;k)\cong k/pk\neq0$ for all even $i\geq2$. So
$\operatorname{cd}_k(C)=\infty$ by {prf:ref}`prop-cohomological-dimension-and-cohomology`, and $\operatorname{cd}_k(G)=\infty$ by
{prf:ref}`prop-cohomological-dimension-of-subgroups`(2). If $k=\mathbb{Z}$, the only invertible positive integer is $1$, so a group of
finite cohomological dimension over $\mathbb{Z}$ has no nontrivial finite subgroup.

(3) This follows from (1) and (2), applied to the subgroup $G$ of $G$.
:::

:::{prf:example} Free abelian groups
:label: ex-cohomological-dimension-of-free-abelian-groups

We have $\operatorname{cd}_k(\mathbb{Z}^n)=n$ for every $n\in\mathbb{N}$ and every nonzero commutative ring $k$. More precisely, let
$G=\mathbb{Z}^n$, written multiplicatively. We show by induction on $n$ that the trivial $kG$-module $k$ has a resolution $P$ by free
modules $P_i$ of the rank $\binom ni$ with $d(P_i)\subseteq I_GP_{i-1}$ for all $i\geq1$. Then $P_i=0$ for $i>n$, so
$\operatorname{cd}_k(G)\leq n$. Moreover, a homomorphism of $kG$-modules from $P_{i-1}$ to the trivial module $k$ vanishes on $I_GP_{i-1}$,
so all differentials of $\mathrm{Hom}_G(P,k)$ are zero, and {prf:ref}`thm-group-homology-resolutions`(2) gives

$$
H^i(\mathbb{Z}^n;k)\cong k^{\binom ni}\qquad(i\geq0).
$$

In particular $H^n(\mathbb{Z}^n;k)\cong k\neq0$, and $\operatorname{cd}_k(G)\geq n$ by
{prf:ref}`prop-cohomological-dimension-and-cohomology`.

For $n=0$ let $P_0=k$ and $P_i=0$ for $i\neq0$. Let $n\geq1$, and let $G=N\times T$ with $N\cong\mathbb{Z}^{n-1}$ and an infinite cyclic
group $T$ with the generator $t$. Let $P'$ be a resolution for $N$ as described, and let $Q=kG\otimes_{kN}P'$. As $kG$ is a free right
$kN$-module, $Q$ is a free resolution of $kG\otimes_{kN}k\cong k[G/N]$. Since $G$ is abelian, multiplication by $t-1$ is a chain map
$f\colon Q\to Q$ of complexes of $kG$-modules. Let $P$ be its mapping cone ({prf:ref}`def-mapping-cone`). So $P_i=Q_{i-1}\oplus Q_i$ is free
of the rank $\binom{n-1}{i-1}+\binom{n-1}i=\binom ni$, and $d(c,y)=(-d(c),(t-1)c+d(y))$ is an element of $I_GP_{i-1}$, because
$d(Q_i)\subseteq kG\otimes_{kN}I_NP'_{i-1}\subseteq I_GQ_{i-1}$. Let $C$ be the complex with $C_i=Q_{i-1}$ and the differential $-d$. We
have $H_i(C)=H_{i-1}(Q)$. By {prf:ref}`thm-long-exact-homology-sequence` the exact sequence $0\to Q\to P\to C\to0$ of complexes, whose
connecting homomorphisms are induced by $f$ (compare the proof of {prf:ref}`prop-mapping-cone`), gives the exact sequences

$$
H_i(Q)\xrightarrow{t-1}H_i(Q)\to H_i(P)\to H_{i-1}(Q)\xrightarrow{t-1}H_{i-1}(Q).
$$

Here $H_i(Q)=0$ for $i\neq0$, and $H_0(Q)=k[G/N]$ is isomorphic to the ring $k[t,t^{-1}]$ of Laurent polynomials, on which $t-1$ is
injective with a cokernel isomorphic to the trivial module $k$. So $H_i(P)=0$ for $i\geq1$ and $H_0(P)\cong k$.

If $G$ is a free abelian group of infinite rank, then $\operatorname{cd}_k(G)=\infty$ by
{prf:ref}`prop-cohomological-dimension-of-subgroups`(2), since $G$ contains subgroups isomorphic to $\mathbb{Z}^n$ for all $n$.
:::

(sec-cohomological-dimension-and-trees)=
## Groups acting on trees

Graphs, trees, and actions without inversion are those of {prf:ref}`def-serre-graph`. A path of length $n\geq0$ from a vertex $u$ to a
vertex $v$ is a sequence $(y_1,\dots,y_n)$ of edges with $o(y_1)=u$, $t(y_i)=o(y_{i+1})$ for $1\leq i<n$, and $t(y_n)=v$; for $n=0$ this
means that $u=v$. Its vertices are $u,t(y_1),\dots,t(y_n)$. The path is *without backtracking* if $y_{i+1}\neq\bar y_i$ for $1\leq i<n$.

:::{prf:lemma} Paths without backtracking in a tree
:label: lem-paths-without-backtracking-in-a-tree

Let $u$ and $v$ be vertices of a tree $X$. There is exactly one path without backtracking from $u$ to $v$, and its vertices are distinct.
Every path from $u$ to $v$ becomes this path if pairs of consecutive edges of the form $y,\bar y$ are removed as long as there are any.
:::

:::{prf:proof}
Let $(y_1,\dots,y_n)$ be a path without backtracking with the vertices $v_0,\dots,v_n$. Suppose that $v_i=v_j$ for some $i<j$, and choose
$i$ and $j$ such that $m=j-i$ is minimal. Then the vertices $v_i,\dots,v_{j-1}$ are distinct. The edges $y_{i+1},\dots,y_j$ and their
inverses are $2m$ distinct edges. For $m\geq3$ this holds because the pairs of the origin and the terminus are distinct, for $m=2$ because
$y_{i+1}$ and $y_{i+2}$ have different origins and $y_{i+2}\neq\bar y_{i+1}$, and for $m=1$ because $\bar y_j\neq y_j$. So these edges and
their vertices form a circuit of $m$ vertices, which does not exist in a tree. Hence the vertices of a path without backtracking are
distinct.

A removal of two consecutive edges $y,\bar y$ from a path gives a shorter path with the same extremities. So every path from $u$ to $v$
becomes a path without backtracking after finitely many removals, and there is such a path, because $X$ is connected. Let
$c=(y_1,\dots,y_m)$ and $c'=(y'_1,\dots,y'_n)$ be paths without backtracking from $u$ to $v$. We show by induction on $m+n$ that $c=c'$. If
one of them has the length $0$, then $u=v$, and the other one has the length $0$ as well, because its vertices are distinct. Suppose that
$m,n\geq1$. If $y_m\neq y'_n$, then $(y_1,\dots,y_m,\bar y'_n,\dots,\bar y'_1)$ is a path without backtracking of positive length from $u$
to $u$, which is impossible. So $y_m=y'_n$, and the induction hypothesis applies to the two paths without their last edges.
:::

:::{prf:proposition} Cohomological dimension and actions on trees
:label: prop-cohomological-dimension-and-trees

Let $k$ be a nonzero commutative ring, and let $G$ be a group that acts without inversion on a tree $X$. For a vertex $x$ and an edge $y$
let $G_x$ and $G_y$ be the stabilisers.

1. We have

   $$
     \operatorname{cd}_k(G)\leq\max\Bigl\{\sup_{x\in\operatorname{vert}X}\operatorname{cd}_k(G_x),\ \sup_{y\in\operatorname{edge}X}\operatorname{cd}_k(G_y)+1\Bigr\}.
   $$
1. If the stabiliser of every vertex of $X$ is a finite group whose order is invertible in $k$, then $\operatorname{cd}_k(G)\leq1$.
1. If $G=A*_CB$ is an amalgamated free product of two groups $A$ and $B$, then

   $$
     \operatorname{cd}_k(G)\leq\max\{\operatorname{cd}_k(A),\operatorname{cd}_k(B),\operatorname{cd}_k(C)+1\}.
   $$
:::

:::{prf:proof}
(1) Let $V=\operatorname{vert}X$. As $G$ acts without inversion, the orbits of $y$ and of $\bar y$ are different for every edge $y$. If we
choose one of the two orbits of $y$ and of $\bar y$ for every edge $y$, the union $Y$ of the chosen orbits is a $G$-invariant set that
contains exactly one of the edges $y$ and $\bar y$ for every edge $y$. Consider the homomorphisms of $kG$-modules

$$
0\to k[Y]\xrightarrow{\ \partial\ }k[V]\xrightarrow{\ \varepsilon\ }k\to0
$$ (eq-augmented-chain-complex-of-a-tree)

with $\partial(y)=t(y)-o(y)$ for $y\in Y$ and $\varepsilon(x)=1$ for $x\in V$. We show that this sequence is exact.

The map $\varepsilon$ is surjective, as $V\neq\varnothing$, and $\varepsilon\circ\partial=0$. The kernel of $\varepsilon$ is generated by
the differences $v-u$ with $u,v\in V$. If $(y_1,\dots,y_n)$ is a path from $u$ to $v$, then $v-u=\sum_i(t(y_i)-o(y_i))$, and every summand
is $\partial(y_i)$ or $-\partial(\bar y_i)$. So the kernel of $\varepsilon$ is the image of $\partial$. Let $c=\sum_{y\in Y}c_yy$ be a
nonzero element of $k[Y]$, and let $Z$ be the finite graph that consists of the edges $y\in Y$ with $c_y\neq0$, their inverses, and their
extremities. By {prf:ref}`lem-paths-without-backtracking-in-a-tree` the vertices of a path without backtracking in $Z$ are distinct, so
there is a longest such path $(y_1,\dots,y_n)$ in $Z$, and $n\geq1$. Let $v=t(y_n)$. The edge $y_n$ is the only edge of $Z$ with the
terminus $v$: if $y'\neq y_n$ were another one, then $(y_1,\dots,y_n,\bar y')$ would be a longer path without backtracking in $Z$. Moreover
$o(y_n)\neq v$. So exactly one element $y$ of $Y$ with $c_y\neq0$ has $v$ as an extremity, namely $y_n$ or $\bar y_n$, and the coefficient
of $\partial(c)$ at $v$ is $c_y$ or $-c_y$. Hence $\partial(c)\neq0$, and $\partial$ is injective.

By the Conventions $k[V]$ is isomorphic to a direct sum of modules $k[G/G_x]$ with $x\in V$, and $k[Y]$ to a direct sum of modules
$k[G/G_y]$ with $y\in Y$. By {prf:ref}`prop-cohomological-dimension-of-subgroups`(1) and
{prf:ref}`prop-projective-dimension-of-direct-sums`(2) their projective dimensions are at most the supremum of the numbers
$\operatorname{cd}_k(G_x)$ and the supremum of the numbers $\operatorname{cd}_k(G_y)$. The second inequality of
{prf:ref}`thm-projective-dimension-and-exact-sequences`(1) for the sequence {eq}`eq-augmented-chain-complex-of-a-tree` gives the assertion.

(2) The stabiliser of an edge $y$ is a subgroup of the stabiliser of $o(y)$. By Lagrange's theorem ({prf:ref}`thm-lagrange`) it is a finite
group whose order divides that of $G_{o(y)}$, and so its order is invertible in $k$. By
{prf:ref}`prop-cohomological-dimension-of-finite-groups`(1) all stabilisers of vertices and edges have cohomological dimension $0$ over $k$,
and (1) gives $\operatorname{cd}_k(G)\leq1$.

(3) By {prf:ref}`thm-amalgam-tree` the group $G$ acts on a tree in which the vertices are the cosets of $A$ and of $B$, and the edges are
the cosets of $C$, which lead from a coset of $A$ to a coset of $B$, and their inverses. So $G$ acts without inversion, every stabiliser of
a vertex is conjugate to $A$ or to $B$, and every stabiliser of an edge is conjugate to $C$. Conjugate subgroups are isomorphic and have the
same cohomological dimension. So (3) follows from (1).
:::

:::{prf:proposition} Actions on trees with finite stabilisers
:label: prop-trees-with-finite-stabilisers

Let $G$ be a group that acts without inversion on a tree $X$ such that the stabiliser of every vertex is finite.

1. Every torsion-free subgroup of $G$ is free.
1. If the orders of the stabilisers of the vertices are bounded, then $G$ has a normal subgroup of finite index that is free.
1. If $G$ is finitely generated, then $G$ has a normal subgroup of finite index that is free.
:::

:::{prf:proof}
(1) Let $H$ be a torsion-free subgroup of $G$. For every vertex $x$ the group $H\cap G_x$ is finite and torsion-free, so it is trivial.
Hence $H$ acts freely on $X$, and it is free by {prf:ref}`thm-free-action-tree`.

(2) *A set over the vertices.* Let $V=\operatorname{vert}X$, and let $N\geq1$ be a common multiple of the orders of the groups $G_x$ with
$x\in V$. We construct a $G$-set $B$ and a $G$-equivariant map $p\colon B\to V$ such that, for every $v\in V$, the fibre $B_v=p^{-1}(v)$ has
$N$ elements and $G_v$ acts freely on it, that is, no element $h\neq1$ of $G_v$ fixes an element of $B_v$. For every $x$ in a set $R$ of
representatives of the orbits of $G$ in $V$ let $F_x$ be the disjoint union of $N/|G_x|$ copies of the $G_x$-set $G_x$ with the
multiplication from the left. Let $B$ be the disjoint union over $x\in R$ of the sets $G\times_{G_x}F_x$ of the classes $[g,b]$ of pairs
$(g,b)\in G\times F_x$ modulo the relations $(gh,b)\sim(g,hb)$ with $h\in G_x$, with the action $g'[g,b]=[g'g,b]$ and the map $p([g,b])=gx$.
The fibre over $v=gx$ consists of the $N$ distinct elements $[g,b]$ with $b\in F_x$. An element of $G_v$ is of the form $ghg^{-1}$ with
$h\in G_x$, and $ghg^{-1}[g,b]=[g,hb]$. So it fixes an element of $B_v$ only if $h=1$.

*Transport along edges.* We choose for every edge $y$ of $X$ a bijection $\theta_y\colon B_{o(y)}\to B_{t(y)}$ such that

$$
\theta_{gy}(gb)=g\,\theta_y(b)\quad\text{and}\quad\theta_{\bar y}=\theta_y^{-1}
$$ (eq-equivariant-transport)

for all $g\in G$ and $b\in B_{o(y)}$. Let $Y$ be a $G$-invariant set of edges that contains exactly one of $y$ and $\bar y$ for every edge
$y$; it exists because $G$ acts without inversion. Let $y$ be an element of a set of representatives of the orbits of $G$ in $Y$. The group
$G_y$ is a subgroup of $G_{o(y)}$ and of $G_{t(y)}$, so it acts freely on the sets $B_{o(y)}$ and $B_{t(y)}$. Both sets have $N$ elements,
so they are disjoint unions of $N/|G_y|$ orbits, each of which is isomorphic to the $G_y$-set $G_y$. Hence there is a $G_y$-equivariant
bijection $\theta_y\colon B_{o(y)}\to B_{t(y)}$. For $g\in G$ let $\theta_{gy}(b)=g\,\theta_y(g^{-1}b)$ for $b\in B_{o(gy)}$. This does not
depend on the choice of $g$, because $\theta_y$ is $G_y$-equivariant. Finally let $\theta_{\bar y}=\theta_y^{-1}$ for all $y\in Y$. Then
{eq}`eq-equivariant-transport` holds.

*Transport along paths.* For a path $(y_1,\dots,y_n)$ from $u$ to $v$ consider the bijection $\theta_{y_n}\circ\dots\circ\theta_{y_1}\colon
B_u\to B_v$. It does not change if two consecutive edges $y,\bar y$ are removed. So by {prf:ref}`lem-paths-without-backtracking-in-a-tree`
it depends only on $u$ and $v$, and we denote it by $\theta_{v,u}$. We have

$$
\theta_{w,v}\circ\theta_{v,u}=\theta_{w,u}\quad\text{and}\quad\theta_{gv,gu}(gb)=g\,\theta_{v,u}(b)
$$

for all $u,v,w\in V$, $g\in G$, and $b\in B_u$.

*A homomorphism into a finite group.* Let $x_0\in V$, and let $\rho(g)$, for $g\in G$, be the permutation $b\mapsto\theta_{x_0,gx_0}(gb)$ of
the finite set $B_{x_0}$. For $g,h\in G$ and $b\in B_{x_0}$ we have

$$
\begin{aligned}
\rho(g)(\rho(h)(b))&=\theta_{x_0,gx_0}\bigl(g\,\theta_{x_0,hx_0}(hb)\bigr)=\theta_{x_0,gx_0}\bigl(\theta_{gx_0,ghx_0}(ghb)\bigr)\\
&=\theta_{x_0,ghx_0}(ghb)=\rho(gh)(b).
\end{aligned}
$$

So $\rho$ is a homomorphism from $G$ into a finite group, and its kernel $K$ is a normal subgroup of finite index. Let $v\in V$ and $h\in
K\cap G_v$. Choose $b\in B_v$. As $hv=v$, we have

$$
\begin{aligned}
\theta_{x_0,v}(b)&=\rho(h)\bigl(\theta_{x_0,v}(b)\bigr)=\theta_{x_0,hx_0}\bigl(h\,\theta_{x_0,v}(b)\bigr)\\
&=\theta_{x_0,hx_0}\bigl(\theta_{hx_0,v}(hb)\bigr)=\theta_{x_0,v}(hb).
\end{aligned}
$$

So $hb=b$, and $h=1$, because $G_v$ acts freely on $B_v$. Hence $K$ acts freely on $X$, and it is free by {prf:ref}`thm-free-action-tree`.

(3) Let $E$ be a finite generating set of $G$, and let $x_0$ be a vertex of $X$. For $s\in E$ let $c_s$ be the path without backtracking
from $x_0$ to $sx_0$. Let $X'$ be the subgraph of $X$ that consists of the vertices $gx_0$ and of the edges, the inverses of the edges, and
the vertices of the paths $gc_s$ with $g\in G$ and $s\in E$. It is invariant under $G$. It is connected: if $g=s_1^{e_1}\cdots s_n^{e_n}$
with $s_i\in E$ and $e_i\in\{1,-1\}$, and $g_i=s_1^{e_1}\cdots s_i^{e_i}$, then the vertices $g_{i-1}x_0$ and $g_ix_0$ are the extremities
of a translate of $c_{s_i}$ or of its inverse path, namely of $g_{i-1}c_{s_i}$ if $e_i=1$, and of $g_ic_{s_i}$ if $e_i=-1$. So $X'$ is a
tree, on which $G$ acts without inversion with finite stabilisers. Every vertex of $X'$ is in the orbit of $x_0$ or of one of the finitely
many vertices of the paths $c_s$ with $s\in E$. Vertices of the same orbit have conjugate stabilisers. So the orders of the stabilisers of
the vertices of $X'$ are bounded, and (2) applies.
:::

(sec-groups-of-cohomological-dimension-at-most-one)=
## Groups of cohomological dimension at most one

:::{prf:lemma} The augmentation ideal and generators of the group
:label: lem-augmentation-ideal-of-a-finitely-generated-group

Let $G$ be a group and $k$ a nonzero commutative ring.

1. If $X$ is a generating set of $G$, then the elements $x-1$ with $x\in X$ generate $I_G$ as a left ideal and as a right ideal of $kG$.
1. The following conditions are equivalent: $G$ is finitely generated; $I_G$ is finitely generated as a left ideal; $I_G$ is finitely
   generated as a right ideal.
:::

:::{prf:proof}
(1) Let $J$ be the left ideal generated by the elements $x-1$ with $x\in X$. It is contained in $I_G$. Let $H$ be the set of all $g\in G$
with $g-1\in J$. It contains $X$ and $1$, and the equations

$$
gh-1=g(h-1)+(g-1)\quad\text{and}\quad g^{-1}-1=-g^{-1}(g-1)
$$

show that it is a subgroup of $G$. So $H=G$, and $J$ contains all elements $g-1$ with $g\in G$, which generate the $k$-module $I_G$ by
{prf:ref}`lem-augmentation-ideal`. Hence $J=I_G$. For the right ideal generated by these elements the same argument works with the equations
$gh-1=(g-1)h+(h-1)$ and $g^{-1}-1=-(g-1)g^{-1}$.

(2) If $G$ is finitely generated, then $I_G$ is finitely generated as a left ideal and as a right ideal by (1). By the Conventions $I_G$ is
finitely generated as a right ideal if and only if it is finitely generated as a left ideal. Suppose that $I_G$ is generated by finitely
many elements as a left ideal. By {prf:ref}`lem-augmentation-ideal` each of them is a linear combination of finitely many elements $g-1$, so
there is a finite subset $X$ of $G$ such that the elements $x-1$ with $x\in X$ generate the left ideal $I_G$. Let $H$ be the subgroup of $G$
generated by $X$, and let $\pi\colon kG\to k[G/H]$ be the homomorphism of $kG$-modules with $\pi(g)=gH$. Then $\pi(x-1)=xH-H=0$ for all
$x\in X$, so $\pi(I_G)=0$. For $g\in G$ this means that $gH-H=0$ in $k[G/H]$. Since $k\neq0$, the elements of $G/H$ are linearly
independent, so $gH=H$. Hence $G=H$ is finitely generated.
:::

:::{prf:proposition} Dimension at most one and the augmentation ideal
:label: prop-cohomological-dimension-at-most-one

Let $G$ be a group and $k$ a nonzero commutative ring. The following conditions are equivalent.

1. $\operatorname{cd}_k(G)\leq1$.
1. The left ideal $I_G$ is a projective left $kG$-module.
1. The right ideal $I_G$ is a projective right $kG$-module.

If they hold and $G$ is finitely generated, then $I_G$ is a finitely generated projective left module and a finitely generated projective
right module.
:::

:::{prf:proof}
The sequence $0\to I_G\to kG\to k\to0$ is exact, and $kG$ is projective. So {prf:ref}`thm-projective-dimension-and-resolutions`(1) for $n=1$
shows that $\operatorname{pd}_{kG}(k)\leq1$ if and only if $I_G$ is projective. Conditions (2) and (3) are equivalent by the Conventions,
because the right module that corresponds to the left ideal $I_G$ is isomorphic to the right ideal $I_G$. The last assertion follows from
{prf:ref}`lem-augmentation-ideal-of-a-finitely-generated-group`(2).
:::

:::{prf:proposition} Free groups
:label: prop-cohomological-dimension-of-free-groups

Let $F$ be a free group and $k$ a nonzero commutative ring. Then $\operatorname{cd}_k(F)\leq1$, and $\operatorname{cd}_k(F)=1$ if $F$ is
nontrivial.
:::

:::{prf:proof}
By {prf:ref}`prop-homology-free-groups`(1) the $kF$-module $I_F$ is free. So $\operatorname{cd}_k(F)\leq1$ by
{prf:ref}`prop-cohomological-dimension-at-most-one`. A nontrivial free group is infinite, so its cohomological dimension is not $0$ by
{prf:ref}`prop-cohomological-dimension-of-finite-groups`(1).
:::

In the following theorem, the implication in (1) from the bound for the cohomological dimension to the action on a tree is a deep result,
which is stated here without proof. The rest is proved below.

:::{prf:theorem} Groups of cohomological dimension at most one
:label: thm-dunwoody-cohomological-dimension-one

Let $G$ be a group and $k$ a nonzero commutative ring.

1. $\operatorname{cd}_k(G)\leq1$ if and only if $G$ acts without inversion on a tree such that the stabiliser of every vertex is a finite
   group whose order is invertible in $k$.
1. If $G$ is finitely generated and $\operatorname{cd}_k(G)\leq1$, then $G$ has a free subgroup of finite index.
:::

:::{prf:proof}
If $G$ acts on a tree as in (1), then $\operatorname{cd}_k(G)\leq1$ by {prf:ref}`prop-cohomological-dimension-and-trees`(2). The converse
implication in (1) is the one that is not proved here. Let $G$ be finitely generated with $\operatorname{cd}_k(G)\leq1$. By (1) it acts
without inversion on a tree with finite stabilisers of the vertices, and it has a free subgroup of finite index by
{prf:ref}`prop-trees-with-finite-stabilisers`(3).
:::

By Bass–Serre theory the condition on the action in (1) means that $G$ is isomorphic to the fundamental group of a graph of groups in which
all vertex groups are finite with orders that are invertible in $k$ ({prf:ref}`thm-bass-serre-tree` and
{prf:ref}`thm-structure-group-acting-tree`). The coefficient ring enters only through the question which orders of finite groups are
invertible in it. In (2) it cannot be omitted that $G$ is finitely generated
({prf:ref}`ex-locally-finite-groups-of-cohomological-dimension-one`).

:::{prf:corollary} Virtually free groups
:label: cor-virtually-free-groups-and-cohomological-dimension

Let $G$ be a finitely generated group, and let $k$ be a nonzero commutative ring in which every positive integer is invertible, for example
a field of characteristic $0$. The following conditions are equivalent.

1. $G$ has a free subgroup of finite index.
1. $G$ acts without inversion on a tree such that the stabiliser of every vertex is finite.
1. $\operatorname{cd}_k(G)\leq1$.
:::

:::{prf:proof}
Let $F$ be a free subgroup of finite index in $G$. The index is invertible in $k$, so $\operatorname{cd}_k(G)=\operatorname{cd}_k(F)\leq1$
by {prf:ref}`prop-cohomological-dimension-of-subgroups`(3) and {prf:ref}`prop-cohomological-dimension-of-free-groups`. So (1) implies (3).
Condition (3) implies (2) by {prf:ref}`thm-dunwoody-cohomological-dimension-one`(1), and (2) implies (1) by
{prf:ref}`prop-trees-with-finite-stabilisers`(3).
:::

The proof that (1) implies (3) does not use that $G$ is finitely generated.

:::{prf:corollary} Stallings–Swan theorem
:label: cor-stallings-swan-theorem

Let $G$ be a group.

1. If $G$ is torsion-free and $\operatorname{cd}_k(G)\leq1$ for some nonzero commutative ring $k$, then $G$ is free.
1. $\operatorname{cd}_{\mathbb{Z}}(G)\leq1$ if and only if $G$ is free.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-dunwoody-cohomological-dimension-one`(1) the group $G$ acts without inversion on a tree with finite stabilisers of the
vertices. So $G$ is free by {prf:ref}`prop-trees-with-finite-stabilisers`(1).

(2) If $\operatorname{cd}_{\mathbb{Z}}(G)\leq1$, then $G$ is torsion-free by {prf:ref}`prop-cohomological-dimension-of-finite-groups`(2),
and it is free by (1). The converse is {prf:ref}`prop-cohomological-dimension-of-free-groups`.
:::

:::{prf:example} The infinite dihedral group and locally finite groups
:label: ex-locally-finite-groups-of-cohomological-dimension-one

Let $k$ be a nonzero commutative ring.

1. The infinite dihedral group $D$ is the free product of two groups of order $2$. It is infinite and has subgroups of order $2$. If $2$ is
   invertible in $k$, then $\operatorname{cd}_k(D)=1$ by {prf:ref}`prop-cohomological-dimension-and-trees`(3) and
   {prf:ref}`prop-cohomological-dimension-of-finite-groups`(1). If $2$ is not invertible in $k$, then $\operatorname{cd}_k(D)=\infty$ by
   {prf:ref}`prop-cohomological-dimension-of-finite-groups`(2). So $\operatorname{cd}_{\mathbb{Q}}(D)=1$ and
   $\operatorname{cd}_{\mathbb{Z}}(D)=\infty$.
1. Let $G$ be an infinite group that is the union of finite subgroups $G_0\subseteq G_1\subseteq G_2\subseteq\cdots$, and suppose that the
   orders of these subgroups are invertible in $k$. For example, let $G$ be the direct sum of infinitely many copies of $\mathbb{Z}/2$,
   indexed by $\mathbb{N}$, and $k=\mathbb{Q}$. Then $\operatorname{cd}_k(G)=1$, but $G$ has no free subgroup of finite index.

   To prove this, let $X$ be the graph whose set of vertices is the disjoint union of the sets $G/G_i$ with $i\in\mathbb{N}$, with one edge
   from $gG_i$ to $gG_{i+1}$ for every $i\in\mathbb{N}$ and every coset $gG_i$, and with the inverses of these edges. The group $G$ acts on
   $X$ by multiplication from the left. We say that the elements of $G/G_i$ have the level $i$. The action preserves levels, so it is
   without inversion. The graph $X$ is connected: for $g\in G$ there is $j$ with $g\in G_j$, and if $j\geq i$, there are paths from $gG_i$
   to $gG_j=G_j$ and from $G_0$ to $G_j$. It has no circuits: a vertex of minimal level in a circuit would be the origin of two different
   edges of the circuit that lead to a higher level, but there is only one edge from $gG_i$ to a vertex of the level $i+1$, and no edge
   joins vertices of the same level. So $X$ is a tree. The stabiliser of $gG_i$ is the group $gG_ig^{-1}$, whose order is invertible in $k$.
   Hence $\operatorname{cd}_k(G)\leq1$ by {prf:ref}`prop-cohomological-dimension-and-trees`(2), and $\operatorname{cd}_k(G)\neq0$ by
   {prf:ref}`prop-cohomological-dimension-of-finite-groups`(1), because $G$ is infinite. Every element of $G$ has finite order, so the only
   free subgroup of $G$ is the trivial one, and its index is infinite.
:::

(sec-virtually-cyclic-groups)=
## Virtually cyclic groups

:::{prf:definition} Virtually cyclic groups
:label: def-virtually-cyclic-group

A group is *virtually cyclic* if it has a cyclic subgroup of finite index. A group is *locally virtually cyclic* if each of its finitely
generated subgroups is virtually cyclic.
:::

In particular, every finite group is virtually cyclic, because its trivial subgroup is cyclic. In the same way a group is called *virtually
free* if it has a free subgroup of finite index.

:::{prf:proposition} Properties of virtually cyclic groups
:label: prop-virtually-cyclic-groups

1. Subgroups and quotient groups of virtually cyclic groups are virtually cyclic, and subgroups and quotient groups of locally virtually
   cyclic groups are locally virtually cyclic.
1. Every virtually cyclic group is finitely generated. A finitely generated group is locally virtually cyclic if and only if it is virtually
   cyclic.
1. Locally virtually cyclic groups are amenable. In particular, virtually cyclic groups are amenable.
1. An infinite virtually cyclic group has a normal infinite cyclic subgroup of finite index.
:::

:::{prf:proof}
(1) Let $C$ be a cyclic subgroup of finite index in $G$. If $H$ is a subgroup of $G$, then $H\cap C$ is cyclic, and the map $H/(H\cap C)\to
G/C$, $h(H\cap C)\mapsto hC$, is injective. So $H\cap C$ has finite index in $H$. If $q\colon G\to Q$ is a surjective homomorphism, then
$q(C)$ is cyclic, and the map $G/C\to Q/q(C)$ induced by $q$ is surjective, so $q(C)$ has finite index in $Q$. Now let $G$ be locally
virtually cyclic. A finitely generated subgroup of a subgroup of $G$ is a finitely generated subgroup of $G$. A finitely generated subgroup
of a quotient $G/N$ is the image of a finitely generated subgroup of $G$, which is generated by preimages of finitely many generators, and
so it is virtually cyclic by the first part.

(2) A cyclic group is finitely generated, and so is every group with a cyclic subgroup of finite index by
{prf:ref}`cor-finite-index-generators`. A finitely generated locally virtually cyclic group is virtually cyclic, because it is a subgroup of
itself. A virtually cyclic group is locally virtually cyclic by (1).

(3) A virtually cyclic group has an abelian subgroup of finite index, so it is amenable by {prf:ref}`cor-amenable-solvable-free`(1). A group
whose finitely generated subgroups are amenable is amenable by {prf:ref}`thm-amenable-permanence`(4). By (1) every virtually cyclic group is
locally virtually cyclic.

(4) Let $G$ be infinite, and let $C$ be a cyclic subgroup of finite index. The kernel $N$ of the action of $G$ on the finite set $G/C$ is a
normal subgroup of finite index in $G$, and it is contained in $C$. As $G$ is infinite, $N$ is infinite, and it is cyclic, as a subgroup of
$C$.
:::

:::{prf:example} Groups that are and that are not virtually cyclic
:label: ex-virtually-cyclic-groups

1. The infinite dihedral group is virtually cyclic: the product of its two generators of order $2$ generates an infinite cyclic subgroup of
   index $2$.
1. Every finitely generated subgroup of the additive group $\mathbb{Q}$ is cyclic, because it is contained in $\frac1m\mathbb{Z}$ for a
   common denominator $m$ of its generators. So $\mathbb{Q}$ is locally virtually cyclic. It is not virtually cyclic by
   {prf:ref}`prop-virtually-cyclic-groups`(2), because it is not finitely generated. It is also not free, because an abelian group that is
   free is cyclic. Since $\mathbb{Q}$ is torsion-free, we have $\operatorname{cd}_k(\mathbb{Q})\geq2$ for every nonzero commutative ring $k$
   by {prf:ref}`cor-stallings-swan-theorem`(1).
1. A group in which every finitely generated subgroup is finite is locally virtually cyclic. If it is infinite, it is not finitely
   generated, and so it is not virtually cyclic.
1. The group $\mathbb{Z}^2$ is not virtually cyclic, because every cyclic subgroup $\mathbb{Z}a$ of it has infinite index: if $a\neq0$ and
   $b$ is an element of $\mathbb{Z}^2$ that is linearly independent of $a$, then the multiples of $b$ are in different cosets.
:::

:::{prf:corollary} Amenable groups of cohomological dimension at most one
:label: cor-amenable-groups-of-cohomological-dimension-one

Let $G$ be a group and $k$ a nonzero commutative ring.

1. If $G$ is finitely generated and amenable and $\operatorname{cd}_k(G)\leq1$, then $G$ is virtually cyclic.
1. If $G$ is virtually cyclic, and every positive integer is invertible in $k$, then $\operatorname{cd}_k(G)\leq1$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-dunwoody-cohomological-dimension-one`(2) the group $G$ has a free subgroup $F$ of finite index. As a subgroup of an
amenable group, $F$ is amenable ({prf:ref}`thm-amenable-permanence`(2)). If a basis of $F$ had two different elements, they would generate a
free subgroup of rank $2$ of $F$, and $F$ would not be amenable by {prf:ref}`cor-amenable-solvable-free`(2). So $F$ is trivial or infinite
cyclic, and $G$ is virtually cyclic.

(2) Let $C$ be a cyclic subgroup of finite index in $G$. If $C$ is finite, we replace it by the trivial subgroup, which then has finite
index as well. So we may assume that $C$ is free. As $[G:C]$ is invertible in $k$, we have
$\operatorname{cd}_k(G)=\operatorname{cd}_k(C)\leq1$ by {prf:ref}`prop-cohomological-dimension-of-subgroups`(3) and
{prf:ref}`prop-cohomological-dimension-of-free-groups`.
:::

None of the hypotheses in (1) can be omitted. The group $\mathbb{Z}^2$ is finitely generated and amenable, but
$\operatorname{cd}_k(\mathbb{Z}^2)=2$ ({prf:ref}`ex-cohomological-dimension-of-free-abelian-groups`). A free group of rank $2$ is finitely
generated and has cohomological dimension $1$, but it is not amenable. The direct sum of infinitely many copies of $\mathbb{Z}/2$, indexed
by $\mathbb{N}$, is amenable and has cohomological dimension $1$ over $\mathbb{Q}$
({prf:ref}`ex-locally-finite-groups-of-cohomological-dimension-one`(2)), but it is not finitely generated.

% history

The first computations concern free groups. The book of Cartan and Eilenberg of 1956 {cite:p}`CartanEilenberg1956` contains the statement
that the trivial module of a nontrivial free group has the projective dimension $1$ over the integral group ring. Eilenberg and Ganea
defined the dimension of a group in 1957 as the projective dimension of its trivial module over the integral group ring
{cite:p}`EilenbergGanea1957`, and remarked that they did not know whether every group of dimension one is free. Both works are quoted here
from the account of Dicks (Section 2, p. 3 of the version on arXiv of {cite}`Dicks2018`). The first properties of the cohomological
dimension on this page are those in the book of Brown, which takes the coefficient ring $\mathbb{Z}$ (Section VIII.2, pp. 184–189 of
{cite}`Brown1982`).

Stallings proved in 1968 that a finitely generated group of cohomological dimension one over $\mathbb{Z}$ is free {cite:p}`Stallings1968`,
and Swan removed the hypothesis of finite generation in 1969 {cite:p}`Swan1969`, (Section VIII.2, p. 185 of {cite}`Brown1982`), (p. 5 of
{cite}`Emmanouil2017`). According to Dunwoody, Swan proved more generally that a torsion-free group of cohomological dimension at most one
over a nonzero commutative ring is free (p. 193 of {cite}`Dunwoody1979`). That a group is finitely generated if and only if its augmentation
ideal is a finitely generated left ideal of the integral group ring is an exercise in the book of Brown (Section I.2, Exercise 1, pp. 12–13
of {cite}`Brown1982`), and Emmanouil recalls it (p. 5 of {cite}`Emmanouil2017`).

Karrass, Pietrowski, and Solitar proved in 1973 that a finitely generated group has a free subgroup of finite index if and only if it is
obtained by finitely many HNN extensions, whose associated subgroups are contained in the vertex groups, from an iterated amalgamated free
product, along a finite tree, of finite groups (Theorem 1, p. 459 of {cite}`KarrassPietrowskiSolitar1973`). They remarked that such a group
still has a free subgroup of finite index if there are infinitely many finite groups of bounded orders (p. 461 of
{cite}`KarrassPietrowskiSolitar1973`). Serre's book on trees treats the implication from the action on a tree to the free subgroup in the
language of graphs of groups, constructs the free subgroup as the kernel of a homomorphism into a finite group of permutations, and quotes
the converse from their paper (Chapter II, §2.6, pp. 120–123 of {cite}`Serre2003`). The proof of
{prf:ref}`prop-trees-with-finite-stabilisers` works directly with the tree and a family of free actions of the stabilisers.

Dunwoody proved {prf:ref}`thm-dunwoody-cohomological-dimension-one`(1) in 1979, for all groups and all nonzero commutative coefficient
rings, and deduced from it and from the theorem of Karrass, Pietrowski, and Solitar the statement on free subgroups of finite index,
together with its converse over fields of characteristic zero (Theorem 1.1 and Corollary 1.2, pp. 193–194 of {cite}`Dunwoody1979`). A note
added in proof credits Dicks with the remark that the coefficient ring need not be commutative (p. 215 of {cite}`Dunwoody1979`). Dicks and
Dunwoody proved in their book of 1989 the almost stability theorem {cite:p}`DicksDunwoody1989`, from which both the Stallings–Swan theorem
and {prf:ref}`thm-dunwoody-cohomological-dimension-one`(1) can be derived (Section 2, pp. 3–4 of the version on arXiv of {cite}`Dicks2018`).

{prf:ref}`cor-amenable-groups-of-cohomological-dimension-one`(1) is a step in the proof of a theorem of Lupini on the flatness of group von
Neumann algebras over group rings ([](#sec-flatness-of-group-von-neumann-algebras)), and
{prf:ref}`lem-augmentation-ideal-of-a-finitely-generated-group`(1) is a step in the proof there, for right ideals, finite generating sets,
and subfields of $\mathbb{C}$ as coefficient rings (Lemma 3.4 and Section 4 of {cite}`LupiniFlatness2026`). The preprint, which has not been
refereed, deduces the corollary from the theorem of Dunwoody, as is done here.

% formalisation-note

Mathlib defines virtually cyclic groups, as the class `Group.IsVirtuallyCyclic`, in
`Mathlib/GroupTheory/SpecificGroups/VirtuallyCyclic.lean`, and proves there that subgroups and quotients of virtually cyclic groups are
virtually cyclic. Tau Ceti describes the generators of the augmentation ideal, as a left ideal, in
`TauCeti/Algebra/MonoidAlgebra/Exactness.lean`, proves in `TauCeti/Combinatorics/Graph/Serre/Tree.lean` that two vertices of a tree are
joined by exactly one path without backtracking, and proves in `TauCeti/GroupTheory/GTree/QuotientGraphOfGroups.lean` that a group that acts
freely on a tree is free. The file `TauCeti/RepresentationTheory/Homological/FinitenessConditions/Basic.lean` contains the groups for which
the trivial module has a finite resolution by finitely generated projective modules, with infinite cyclic groups and finite groups of
invertible order as examples. No declarations were found for the cohomological dimension of an abstract group, for virtually free groups,
and for the theorems of this page on dimension at most one.
