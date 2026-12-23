(sec-meagre-orbits)=
# Meagre orbits and universal minimal flows

An orbit in a flow of a topological group is meagre if it is contained in the union of countably many closed sets with empty interior. If all orbits
of one minimal flow of a Polish group are meagre, the universal minimal flow of the group is not metrizable. For a group whose topology is determined by a sequence of compact sets, one meagre orbit in one minimal flow is enough. For example, the group of the integers acts on the circle by powers of an irrational
rotation, every orbit is countable and hence meagre, and the universal minimal flow of the integers is not metrizable.

This page contains the following statements.

- {prf:ref}`lem-factor-maps-meagre`: preimages of meagre sets under factor maps of minimal flows are meagre.
- {prf:ref}`thm-polish-comeagre-orbits`: if the universal minimal flow of a Polish group is metrizable, all its minimal flows have a comeagre orbit.
- {prf:ref}`lem-k-omega-separation`: open sets that are separated by a neighbourhood of the identity of a $k_\omega$-group.
- {prf:ref}`thm-k-omega-meagre-orbit`: a $k_\omega$-group with a minimal flow that has a meagre orbit has a universal minimal flow that contains $\beta\mathbb{N}$.
- {prf:ref}`cor-compact-stabilizer-meagre`: $k_\omega$-groups that are not compact, with a compact stabiliser in a minimal flow or with a locally compact topology.
- {prf:ref}`thm-union-polish-meagre`: increasing unions of Polish groups.
- {prf:ref}`prop-union-compact-meagre`: minimal flows of increasing unions of compact groups.
- {prf:ref}`ex-classical-meagre-orbits`: the infinite classical groups.

As in the whole area, topological groups and compact spaces are Hausdorff. Meagre and comeagre sets are as in {prf:ref}`def-baire-property`, $\beta\mathbb{N}$ is the space of the ultrafilters on $\mathbb{N}$, and $M(G)$ is the universal minimal flow of $G$. A nonempty compact space $X$ is a Baire space, so its nonempty open sets are not
meagre, and no subset of $X$ is both meagre and comeagre.

## Polish groups

:::{prf:lemma} Factor maps and meagre sets
:label: lem-factor-maps-meagre

Let $G$ be a topological group, $X$ and $Y$ minimal $G$-flows, and $\pi\colon X\to Y$ a $G$-map. For every nonempty open set $U\subseteq X$ the set $\pi(U)$ has nonempty interior. If $A\subseteq Y$ is meagre, then $\pi^{-1}(A)$ is meagre.
:::

:::{prf:proof}
The map $\pi$ is surjective, since its image is a subflow of $Y$. Let $U\subseteq X$ be open and not empty, and let $C\subseteq U$ be a compact set with nonempty interior. The sets $g\operatorname{int}(C)$ with $g\in G$ cover $X$, since every orbit is dense. So $X=g_1C\cup\dots\cup g_nC$ with $g_1,\dots,g_n\in G$, and
$Y=g_1\pi(C)\cup\dots\cup g_n\pi(C)$. The sets $g_i\pi(C)$ are compact. So one of them has nonempty interior, and so do $\pi(C)$ and $\pi(U)$.

Let $F\subseteq Y$ be closed with empty interior. Then $\pi^{-1}(F)$ is closed, and it has empty interior, since $\pi$ maps its interior into $F$. A meagre set is contained in the union of countably many such sets $F$.
:::

:::{prf:theorem} Comeagre orbits in minimal flows of Polish groups
:label: thm-polish-comeagre-orbits

Let $G$ be a Polish group whose universal minimal flow is metrizable. Then every minimal $G$-flow has a comeagre orbit. So if some minimal flow of a Polish group $G$ has only meagre orbits, then $M(G)$ is not metrizable.
:::

:::{prf:proof}
By {prf:ref}`thm-bymt` there is $z\in M(G)$ with a comeagre orbit. Let $Y$ be a minimal $G$-flow and $\pi\colon M(G)\to Y$ a $G$-map. The orbit $A=G\pi(z)$ is not meagre, since otherwise $\pi^{-1}(A)$ is meagre by {prf:ref}`lem-factor-maps-meagre`, but it contains the comeagre set $Gz$. The space $Y$ is a continuous image of $M(G)$, so it is
metrizable by {prf:ref}`thm-compact-metrizable`. The set $A$ is a continuous image of the Polish space $G$, so it is analytic and has the Baire property. Since $A$ is not meagre, there is a nonempty open set $U\subseteq Y$ such that $U\setminus A$ is meagre. Since $A$ is $G$-invariant, $gU\setminus A$ is meagre for every
$g\in G$. By minimality there are $g_1,\dots,g_n\in G$ with $Y=g_1U\cup\dots\cup g_nU$. So $Y\setminus A$ is meagre.
:::

## Groups with a topology determined by compact sets

:::{prf:lemma} Separated open sets
:label: lem-k-omega-separation

Let $G$ be a $k_\omega$-group with a $k_\omega$-decomposition $(K_n)$. Let $X$ be a $G$-flow and $x\in X$ a point such that $K_nx$ has empty interior in $X$ for every $n$. Then there are an open neighbourhood $W$ of the identity in $G$ and nonempty open sets $A_1,A_2,\dots$ in $X$ such that the sets $WA_n$ are pairwise disjoint.
:::

:::{prf:proof}
The sets $K_n\cup K_n^{-1}\cup\{e\}$ are compact, so each of them is contained in some $K_m$ ({prf:ref}`prop-k-omega-basic`(iv)), and they also form a $k_\omega$-decomposition of $G$ ({prf:ref}`prop-k-omega-basic`(v)). So we may assume that $K_n=K_n^{-1}$ and $e\in K_n$ for every $n$.

We define open neighbourhoods $V_1,V_2,\dots$ of $x$ and compact sets $Q_1,Q_2,\dots$ with nonempty interior such that

$$
Q_n\subseteq V_n\setminus K_nx,\qquad\overline{V_{n+1}}\subseteq V_n\setminus K_nQ_n .
$$

Let $V_1=X$. Given $V_n$, the set $K_nx$ is compact and has empty interior, so $V_n\setminus K_nx$ is open and not empty. It contains a compact set $Q_n$ with nonempty interior. If $x=kq$ with $k\in K_n$ and $q\in Q_n$, then $q=k^{-1}x\in K_nx$, which is impossible. So $x$ is not in the compact set $K_nQ_n$, and there is a neighbourhood
$V_{n+1}$ of $x$ as required.

Let $T_n$ be the closure of $\bigcup_{j>n}Q_j$. Since $Q_j\subseteq V_{n+1}$ for $j>n$, we have $T_n\subseteq\overline{V_{n+1}}$, and so $K_nQ_n\cap T_n=\emptyset$. Let

$$
E=\bigcup_{n\geq1}\{g\in G:gQ_n\cap T_n\neq\emptyset\}.
$$

Then $e\notin E$. We show that $E$ is closed. If $g\in K_m$ and $n\geq m$, then $gQ_n\subseteq K_nQ_n$, so $gQ_n\cap T_n=\emptyset$. Hence

$$
E\cap K_m=\bigcup_{n<m}\{g\in K_m:gQ_n\cap T_n\neq\emptyset\}.
$$

The set with index $n$ is the image of the closed subset $\{(g,q):gq\in T_n\}$ of the compact space $K_m\times Q_n$ under the projection to $K_m$. So $E\cap K_m$ is closed for every $m$, and $E$ is closed.

There is an open neighbourhood $W$ of $e$ with $W^{-1}W\cap E=\emptyset$. Let $A_n$ be the interior of $Q_n$. Suppose that $n<j$ and $va=wb$ with $v,w\in W$, $a\in A_n$, and $b\in A_j$. Then $w^{-1}va=b\in T_n$, so $w^{-1}v\in E$. This is a contradiction, so $WA_n\cap WA_j=\emptyset$.
:::

:::{prf:theorem} Meagre orbits for $k_\omega$-groups
:label: thm-k-omega-meagre-orbit

Let $G$ be a $k_\omega$-group. If some minimal $G$-flow has a meagre orbit, then $M(G)$ contains a subspace that is homeomorphic to $\beta\mathbb{N}$. In particular $M(G)$ is not metrizable.
:::

:::{prf:proof}
Let $X$ be a minimal $G$-flow and $x\in X$ a point with a meagre orbit, and let $(K_n)$ be a $k_\omega$-decomposition of $G$. The set $K_nx$ is meagre, so it has empty interior, because $X$ is a Baire space. So the hypotheses of {prf:ref}`prop-ind-basso-zucker` hold by {prf:ref}`lem-k-omega-separation`. The space $\beta\mathbb{N}$ is not metrizable, and so no space
that contains it is metrizable.
:::

:::{prf:corollary} Compact stabilisers
:label: cor-compact-stabilizer-meagre

Let $G$ be a $k_\omega$-group that is not compact.

1. If there is a point $x$ in a minimal $G$-flow $X$ whose stabiliser $\{g\in G:gx=x\}$ is compact, then the orbit $Gx$ is meagre, and $M(G)$ contains a subspace that is homeomorphic to $\beta\mathbb{N}$.
2. If $G$ is locally compact, then every orbit in $M(G)$ is meagre, and $M(G)$ contains a subspace that is homeomorphic to $\beta\mathbb{N}$.
:::

:::{prf:proof}
(i) Let $(K_n)$ be a $k_\omega$-decomposition of $G$, and let $H$ be the stabiliser of $x$. Suppose that the interior $A$ of the compact set $K_nx$ is not empty for some $n$. By minimality $X=g_1A\cup\dots\cup g_rA$ with $g_1,\dots,g_r\in G$. So $X=Lx$ for the compact set $L=g_1K_n\cup\dots\cup g_rK_n$. For $g\in G$ there is $l\in L$ with $gx=lx$, and then $l^{-1}g\in H$.
Hence $G=LH$ is compact, a contradiction. So the closed sets $K_nx$ are nowhere dense, and $Gx=\bigcup_nK_nx$ is meagre. Apply {prf:ref}`thm-k-omega-meagre-orbit`.

(ii) The group $G$ acts freely on $M(G)$ by {prf:ref}`thm-veech`. So (i) applies to every point of $M(G)$.
:::

The second part holds for all $\sigma$-compact locally compact groups that are not compact, since they are $k_\omega$-groups ({prf:ref}`prop-k-omega-group-permanence`(i)). For the group $\mathbb{Z}$ the orbits are meagre in every infinite minimal flow, because they are countable and an infinite minimal flow of $\mathbb{Z}$ has no isolated points.

## Increasing unions of groups

:::{prf:theorem} Unions of Polish groups
:label: thm-union-polish-meagre

Let $G_1\subseteq G_2\subseteq\cdots$ be Polish groups such that every $G_n$ is a topological subgroup of $G_{n+1}$. Let $G=\bigcup_nG_n$ have the topology in which a set $A$ is open if and only if $A\cap G_n$ is open in $G_n$ for every $n$, and suppose that $G$ is a topological group. If some minimal $G$-flow has only meagre orbits, then
$M(G)$ is not metrizable.
:::

:::{prf:proof}
Every $G_n$ is closed in $G_{n+1}$ by {prf:ref}`prop-closed-subgroups`. So {prf:ref}`thm-union-metrizable-groups` leaves two cases.

Suppose that there is $N$ such that $G_N$ is open in $G_n$ for every $n\geq N$. Then $G_N$ is an open subgroup of $G$, and its topology as a Polish group is the topology induced by $G$. The group $G$ is separable, since it is the union of the images of countably many separable spaces under continuous maps. So the open subgroup $G_N$ has countably many left cosets, and $G$ is the topological sum of
countably many Polish spaces. Hence $G$ is a Polish group, and {prf:ref}`thm-polish-comeagre-orbits` applies.

Suppose that every $G_n$ is locally compact. Since $G_n$ is second countable, it is $\sigma$-compact, and $G$ is a $k_\omega$-group by {prf:ref}`thm-union-locally-compact-groups`. So {prf:ref}`thm-k-omega-meagre-orbit` applies.
:::

:::{prf:proposition} Unions of compact groups
:label: prop-union-compact-meagre

Let $G_1\subseteq G_2\subseteq\cdots$ be compact groups such that every $G_n$ is a topological subgroup of $G_{n+1}$, and let $G=\bigcup_nG_n$ have the topology in which a set $A$ is open if and only if $A\cap G_n$ is open in $G_n$ for every $n$. Suppose that for infinitely many $n$ there is a minimally almost periodic subgroup $T_n$ of $G$ that commutes with $G_n$ and that is
contained in no proper closed normal subgroup of $G$. Let $X$ be a minimal $G$-flow with more than one point. Then $G_nx$ has empty interior in $X$ for every $n\geq1$ and $x\in X$, and every orbit in $X$ is meagre. So $G$ is extremely amenable, or $M(G)$ contains a subspace that is homeomorphic to $\beta\mathbb{N}$.
:::

:::{prf:proof}
The group $G$ is a Hausdorff topological group and a $k_\omega$-group by {prf:ref}`thm-union-locally-compact-groups`. Suppose that the interior $A$ of $G_nx$ is not empty for some $n$ and $x$. By minimality there are $g_1,\dots,g_r\in G$ with $X=g_1A\cup\dots\cup g_rA$. There is $N\geq n$ such that $g_1,\dots,g_r\in G_N$ and such that a group $T_N$ as in the
hypothesis exists. Then $X=G_Nx$, so the compact group $G_N$ acts transitively on $X$. By {prf:ref}`lem-ind-compact-centralizer` the homeomorphisms of $X$ that commute with the action of $G_N$ form a compact group $C$ for the compact-open topology. The elements of $T_N$ act on $X$ by elements of $C$, and the homomorphism $T_N\to C$ is continuous by
{prf:ref}`thm-compact-open-curry`(i). So it is trivial, by {prf:ref}`prop-minimally-almost-periodic-criteria`(ii). The kernel of the action of $G$ on $X$ is a closed normal subgroup of $G$ that contains $T_N$, so it is $G$. Since $X$ is minimal, it has only one point, which is a contradiction.

So the closed sets $G_nx$ are nowhere dense, and $Gx=\bigcup_nG_nx$ is meagre. If $G$ is not extremely amenable, then $M(G)$ has more than one point ({prf:ref}`prop-ea-trivial-umf`), and {prf:ref}`thm-k-omega-meagre-orbit` applies to the flow $M(G)$.
:::

:::{prf:example} Classical groups
:label: ex-classical-meagre-orbits

Let $G$ be $SU(\infty)$, $SO(\infty)$, or $Sp(\infty)$ with the final topology, and let $G_n$ be the group $SU(n)$, $SO(n)$, or $Sp(n)$. Let $T_n$ be the group of the matrices $\operatorname{diag}(1_n,A)$ with $A\in G$. It commutes with $G_n$. It is minimally almost periodic, since $A\mapsto\operatorname{diag}(1_n,A)$ is a continuous homomorphism from $G$ onto $T_n$ and $G$ is minimally almost
periodic by {prf:ref}`prop-ind-bohr-classical`. An element of $G$ has the form $\operatorname{diag}(A,1,1,\dots)$ with $A\in G_m$ for some $m\geq n$. Conjugation by the matrix

$$
\begin{pmatrix}0&-1_m\\1_m&0\end{pmatrix}\in G_{2m}
$$

maps it to $\operatorname{diag}(1_m,A,1,1,\dots)\in T_n$. So $G$ is the smallest normal subgroup that contains $T_n$. By {prf:ref}`cor-lupini-inductive` the group $G$ is not extremely amenable. So all orbits in the minimal flows of $G$ with more than one point are meagre, and $M(G)$ contains a copy of $\beta\mathbb{N}$.

The groups $U(\infty)$ and $O(\infty)$ act on the circle and on $\{1,-1\}$ through the determinant, and these minimal flows consist of one orbit. These groups also have minimal flows with meagre orbits. By {prf:ref}`lem-ind-semisimple-witness` there is a minimal flow $Y$ of $U(\infty)$, respectively of $O(\infty)$, in which no point is fixed by $SU(2)$, respectively by $SO(3)$. So $SU(\infty)$, respectively $SO(\infty)$, acts nontrivially on $Y$. By {prf:ref}`lem-ind-stage-orbits-nowhere-dense` the closed sets $U(n)y$, respectively $O(n)y$, are nowhere dense for $y\in Y$, so every orbit in $Y$ is meagre. By {prf:ref}`thm-k-omega-meagre-orbit` the universal minimal flows of $U(\infty)$ and $O(\infty)$ contain copies of $\beta\mathbb{N}$.
:::

% history

Angel, Kechris, and Lyons asked whether the universal minimal flow of a Polish group has a comeagre orbit if it is metrizable, and proved that comeagre orbits are preserved by factor maps of minimal flows (Proposition 14.1 of {cite}`AngelKechrisLyons2014`). Zucker gave a positive answer for the automorphism groups of countable structures {cite:p}`Zucker2016`, and Ben Yaacov, Melleray,
and Tsankov for all Polish groups {cite:p}`BYMT2017`. Zucker gave a direct proof, which constructs a nonmetrizable minimal flow from a metrizable one whose orbits are meagre {cite:p}`Zucker2018`. It contains a criterion with open sets that are separated by a neighbourhood of the identity (Propositions 2.7 and 2.8 of {cite}`Zucker2018`). This criterion is valid for all topological groups. Basso and Zucker extended this theory
to groups that are not Polish {cite:p}`BassoZucker2021`.

The results for $k_\omega$-groups and for increasing unions are from a manuscript of Codenotti, Geiß, and Lupini of December 2026 {cite:p}`CodenottiGeissLupini2026`. A special case of {prf:ref}`lem-k-omega-separation`, for metrizable flows of increasing unions of compact groups, is contained in a preprint of Codenotti and Lupini of September 2026, on joint work with Geiß
{cite:p}`LupiniInductive2026`. The preprint and the manuscript have not been refereed.
