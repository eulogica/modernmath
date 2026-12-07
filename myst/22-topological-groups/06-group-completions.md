(sec-group-completions)=
# Completeness and completions

A topological group is complete in the sense of Raikov when every net that is
Cauchy on both sides converges, and complete in the sense of Weil when every
net that is Cauchy on one side converges. Every Hausdorff group is a dense
subgroup of a Raikov complete group, unique up to isomorphism, its Raikov
completion; a Weil completion exists only under a condition on the inversion,
which fails for the symmetric group of an infinite set. Locally compact groups
are Weil complete. For metrizable groups the Raikov completion is the
completion of {prf:ref}`prop-completion`.

:::{prf:definition} Cauchy nets
:label: def-cauchy-nets

A net $(g_\alpha)_{\alpha\in A}$ in a topological group $G$ is *left
Cauchy* (respectively, *right Cauchy*) if for every
$U\in\mathcal{V}(e_G)$ there is $\alpha_0$ with $g_\alpha^{-1}g_\beta\in U$
(respectively, $g_\beta g_\alpha^{-1}\in U$) for all $\alpha,\beta>\alpha_0$,
and *Cauchy* if it is both
(Definitions 7.1.1 and 7.1.25 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
These are the Cauchy nets for the left, the right and the two-sided
uniformity of {prf:ref}`def-group-uniformities`. If $(g_\alpha)$ is
left Cauchy, then $(g_\alpha^{-1})$ is right Cauchy
(Remark 7.1.28(a) of {cite}`AussenhoferDikranjanGiordanoBruno2022`), and
continuous homomorphisms preserve Cauchy, left Cauchy and right Cauchy nets
(Exercise 7.3.1(b) of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:definition} Raikov and Weil completeness
:label: def-raikov-weil-complete

A topological group $G$ is *complete*, or *Raikov complete*, if every
Cauchy net in $G$ converges, and *Weil complete* if every left Cauchy net,
or equivalently every right Cauchy net, converges
(Definitions 7.1.5 and 7.1.27, Remark 7.1.28(a) of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
Every Weil complete group is Raikov complete, and for abelian groups the two
notions coincide (Section 7.1.3 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
Bourbaki calls a group complete when its left and right uniformities are
complete, that is, when it is Weil complete
(Chapter III, §3, no. 3, Definition 2 of {cite}`Bourbaki1989`).
:::

:::{prf:proposition}
:label: prop-completeness-permanence

Let $G$ be a topological group.

1. $G$ is complete if and only if its Hausdorff reflection is complete
   (Proposition 7.1.7(b) of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
1. If $G$ is complete and Hausdorff, a subgroup of $G$ is complete if and
   only if it is closed (Proposition 7.1.8 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
1. A product of topological groups is complete if and only if each factor
   is (Proposition 7.1.9 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
1. A metrizable group is complete if and only if every Cauchy sequence
   converges (Lemma 7.1.13 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).

The same statements (i)–(iii) hold for Weil completeness
(Exercise 7.3.5 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §3, no. 3 of {cite}`Bourbaki1989`). If $K$ is a closed normal
subgroup of a Hausdorff group $G$ and $K$ and $G/K$ are Weil complete, so is
$G$ (Chapter III, §3, Exercise 9 of {cite}`Bourbaki1989`); but a quotient of a
Weil complete group by a closed normal subgroup need not be Weil complete
(Chapter III, §3, no. 3 of {cite}`Bourbaki1989`).
:::

:::{prf:proposition}
:label: prop-locally-compact-complete

If some neighbourhood of the identity of a topological group $G$ is complete
for the left or for the right uniformity, then $G$ is Weil complete. In
particular every locally compact group is Weil complete, and every locally
compact subgroup of a Hausdorff group is closed
(Chapter III, §3, no. 3, Proposition 4 and Corollaries 1 and 2 of {cite}`Bourbaki1989`; Proposition 8.2.6 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:proof}
Let $U$ be a neighbourhood of $e_G$ that is complete for the left uniformity,
and $(g_\alpha)$ a left Cauchy net. For some $\alpha_0$ one has
$g_\beta\in g_{\alpha_0}U$ for all $\beta\geq\alpha_0$. Left translations are
isomorphisms of the left uniformity
({prf:ref}`prop-uniformities-properties`), so $g_{\alpha_0}U$ is
complete, and the left Cauchy net $(g_\beta)_{\beta\geq\alpha_0}$ converges in
it. If $U$ is complete for the right uniformity, then $U^{-1}$ is complete for
the left one, because the inversion is an isomorphism of the right uniformity
onto the left one ({prf:ref}`prop-uniformities-properties`)
(Chapter III, §3, no. 3, Proposition 4 of {cite}`Bourbaki1989`). If $G$ is
locally compact and $U$ has compact closure, then directly a subnet of
$(g_\beta)_{\beta\geq\alpha_0}$ converges in the compact set
$g_{\alpha_0}\overline{U}$, and a left Cauchy net with a convergent subnet
converges (Proposition 8.2.6 and
Lemma 7.1.26 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). Finally, a locally
compact subgroup of a Hausdorff group is Weil complete, hence complete, and
therefore closed by {prf:ref}`prop-complete-absolutely-closed`.
:::

:::{prf:proposition}
:label: prop-complete-absolutely-closed

A Hausdorff group $G$ is complete if and only if for every topological
embedding $j$ of $G$ into a Hausdorff group $H$ the subgroup $j(G)$ is closed
in $H$ (Proposition 7.1.22 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:definition} Raikov completion
:label: def-raikov-completion

A *completion*, or *Raikov completion*, of a Hausdorff group $G$ is
a complete Hausdorff group $\widetilde G$ together with a topological
embedding $\iota\colon G\to\widetilde G$ whose image is dense
(Section 7.1.2 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:theorem} Existence and uniqueness of the Raikov completion
:label: thm-raikov-completion

Every Hausdorff group $G$ has a completion $(\widetilde G,\iota)$, and every
continuous homomorphism $f$ from $G$ to a complete Hausdorff group $H$ extends
uniquely to a continuous homomorphism $\widetilde f\colon\widetilde G\to H$
with $f=\widetilde f\circ\iota$. Consequently the completion is unique up to
topological isomorphism, continuous homomorphisms of Hausdorff groups extend
to their completions, and the completion of a product is the product of the
completions (Theorems 7.1.10 and 7.1.18, Corollaries 7.1.19
and 7.1.20 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). In Bourbaki's terms,
every Hausdorff group is isomorphic to a dense subgroup of a group complete
for its two-sided uniformity (Chapter III, §3, Exercise 6 of {cite}`Bourbaki1989`). The completion
of a metrizable group is metrizable
(Proposition 7.1.16 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:proof}
Fix a basis $\mathcal{B}$ of $\mathcal{V}(e_G)$. The Cauchy nets indexed by
$\mathcal{B}$ form a group under pointwise operations; the sets of such nets
eventually in $U$, $U\in\mathcal{B}$, are a basis of neighbourhoods of the
identity for a group topology in which the constant nets form a dense copy of
$G$ and every Cauchy net converges. Its Hausdorff reflection, the quotient by
the null nets, is complete and contains $G$ as a dense subgroup. A continuous
homomorphism into a complete Hausdorff group carries a net converging to
$g\in\widetilde G$ to a Cauchy net, whose limit defines $\widetilde f(g)$
(proofs of Theorems 7.1.10 and 7.1.18 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
The completion can also be built from the minimal Cauchy filters on $G$
(Theorem 7.2.10 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::

:::{prf:theorem} Weil completion
:label: thm-weil-completion

A Hausdorff group $G$ is isomorphic to a dense subgroup of a Weil complete
group if and only if the image under $x\mapsto x^{-1}$ of every Cauchy filter
for the right uniformity of $G$ is a Cauchy filter for the right uniformity;
the Weil complete group, the *Weil completion* of $G$, is then unique up
to isomorphism (Chapter III, §3, no. 4, Theorem 1 of {cite}`Bourbaki1989`), and
it is the Raikov completion of $G$, since in $G$ the left and right Cauchy
nets then coincide (Section 7.1.3 and
Exercise 7.3.3 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). The closures of the
neighbourhoods of the identity of $G$ form a basis of neighbourhoods of the
identity of its Weil completion
(Chapter III, §3, no. 4, Proposition 7 of {cite}`Bourbaki1989`). The condition
holds when the left and right uniformities of $G$ coincide, in particular when
$G$ is commutative, and the completion of a commutative group is commutative
(Chapter III, §3, no. 5, Theorem 2 and its proof of {cite}`Bourbaki1989`).
:::

:::{prf:proof}
The multiplication always extends by continuity to the completion of $G$ for
its right uniformity, because the product of two Cauchy filters is a Cauchy
filter base; the condition is exactly what is needed to extend the inversion.
The extended operations make the completion a group by the principle of
extension of identities, and the group is complete; uniqueness follows from
the extension of continuous homomorphisms into complete Hausdorff groups
(Chapter III, §3, no. 4 of {cite}`Bourbaki1989`).
:::

:::{prf:example} Symmetric groups
:label: ex-symmetric-group-completion

Let $X$ be an infinite set and $S(X)$ the group of all permutations of $X$
with the topology of pointwise convergence on the discrete space $X$. Then
$S(X)$ is Raikov complete, but it is not Weil complete and has no Weil
completion: for distinct $x_1,x_2,\dots\in X$, the cycles $f_n$ sending
$x_i$ to $x_{i+1}$ for $i<n$ and $x_n$ to $x_1$ form a left Cauchy sequence
converging pointwise to a map of $X$ onto $X\setminus\{x_1\}$
(Proposition 7.1.29 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). For
$X=\mathbb{N}$ this is the Polish group $S_\infty$, which has no compatible
complete left-invariant metric; see also {prf:ref}`ex-s-infinity`.
:::

:::{prf:proposition} Completions of linear topologies
:label: prop-linear-completion

Let $G$ be a Hausdorff group with a basis $\{N_i:i\in I\}$ of neighbourhoods
of the identity consisting of open normal subgroups. Then the completion of
$G$ is topologically isomorphic to the inverse limit of the discrete groups
$G/N_i$ ({prf:ref}`def-inverse-limit`), and it is compact if and only
if every $N_i$ has finite index
(Proposition 7.2.11 of {cite}`AussenhoferDikranjanGiordanoBruno2022`; Chapter III, §7, no. 3, Corollary 2 to Proposition 2 of {cite}`Bourbaki1989`).
For a prime $p$, the completion of $\mathbb{Z}$ with its $p$-adic topology is
the group $\mathbb{J}_p$ of $p$-adic integers, and the completion of
$\mathbb{Z}$ with the topology of the subgroups $n\mathbb{Z}$, $n\geq1$, is
isomorphic to $\prod_p\mathbb{J}_p$
(Exercise 7.3.10 of {cite}`AussenhoferDikranjanGiordanoBruno2022`).
:::
