(sec-group-completions)=
# Completeness and completions

A topological group is complete in the sense of Raikov when every net that is
Cauchy on both sides converges, and complete in the sense of Weil when every
net that is Cauchy on one side converges. Every Hausdorff group is a dense
subgroup of a Raikov complete group, unique up to isomorphism, its Raikov
completion; a Weil completion exists only under a condition on the inversion,
which fails for the symmetric group of an infinite set. Locally compact groups
are Weil complete. For metrizable groups the Raikov completion is the
completion of {prf:ref}`prop-completion`, and Weil completeness passes
to quotients by closed normal subgroups. Continuous $\mathbb{Z}$-bilinear maps
on products of dense subgroups of abelian groups, with values in a complete
Hausdorff abelian group, extend to the whole groups.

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

:::{prf:proposition} Quotients of metrizable groups
:label: prop-metrizable-quotients-complete

Let $G$ be a metrizable topological group and $H$ a closed normal subgroup of
$G$. Then the quotient group $G/H$ is metrizable, and if $G$ is Weil
complete, then so is $G/H$
(Chapter IX, §3, no. 1, Proposition 4 of {cite}`Bourbaki1989b`). Without
metrizability the second assertion fails: a quotient of a Weil complete group
by a closed normal subgroup need not be Weil complete
({prf:ref}`prop-completeness-permanence`).
:::

:::{prf:proof}
Let $q\colon G\to G/H$ be the projection. By
{prf:ref}`thm-birkhoff-kakutani` and {prf:ref}`thm-identity-neighbourhoods`,
there are symmetric neighbourhoods $V_1\supseteq V_2\supseteq\cdots$ of $e_G$
that form a basis of neighbourhoods of $e_G$ and satisfy
$V_{n+1}V_{n+1}\subseteq V_n$ for every $n$. By
{prf:ref}`prop-quotient-groups`, $G/H$ is a Hausdorff topological
group, and the sets $W_n=q(V_n)$ form a basis of neighbourhoods of its
identity, so $G/H$ is metrizable by {prf:ref}`thm-birkhoff-kakutani`. Since
$q$ is a homomorphism, $W_{n+1}W_{n+1}\subseteq W_n$.

Suppose that $G$ is Weil complete, and let $(\xi_\alpha)_{\alpha\in A}$ be a
left Cauchy net in $G/H$ ({prf:ref}`def-cauchy-nets`). As $A$ is
directed, there are $\alpha_1\leq\alpha_2\leq\cdots$ in $A$ with
$\xi_\alpha^{-1}\xi_\beta\in W_n$ for all $\alpha,\beta\geq\alpha_n$. Put
$\xi_n=\xi_{\alpha_n}$, so that $\xi_n^{-1}\xi_{n+1}\in W_n$. Choose
$x_1\in G$ with $q(x_1)=\xi_1$ and, inductively, $v_n\in V_n$ with
$q(v_n)=\xi_n^{-1}\xi_{n+1}$, and put $x_{n+1}=x_nv_n$; then $q(x_n)=\xi_n$ for
every $n$. For $2\leq n<m$,

$$
x_n^{-1}x_m=v_nv_{n+1}\cdots v_{m-1}\in V_nV_{n+1}\cdots V_{m-1}\subseteq V_{n-1},
$$

because $V_kV_{k+1}\cdots V_{m-1}\subseteq V_kV_k\subseteq V_{k-1}$ by
descending induction on $k$; and $x_m^{-1}x_n\in V_{n-1}^{-1}=V_{n-1}$. So
$(x_n)$ is a left Cauchy sequence in $G$, which converges to some $x\in G$
because $G$ is Weil complete, and $\xi_n=q(x_n)$ converges to $\xi=q(x)$
because $q$ is continuous. Given $k$, choose $n\geq k+1$ with
$\xi^{-1}\xi_n\in W_{k+1}$; for $\alpha\geq\alpha_n$ one has
$\xi_n^{-1}\xi_\alpha\in W_n\subseteq W_{k+1}$, so
$\xi^{-1}\xi_\alpha\in W_{k+1}W_{k+1}\subseteq W_k$. As the neighbourhoods of
$\xi$ are the sets $\xi U$ for neighbourhoods $U$ of the identity
({prf:ref}`thm-identity-neighbourhoods`), the net $(\xi_\alpha)$ converges
to $\xi$, and $G/H$ is Weil complete. This part of the argument uses only
that $e_G$ has a countable basis of neighbourhoods, not that $G$ is Hausdorff
or that $H$ is closed.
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

:::{prf:theorem} Extension of bilinear maps
:label: thm-bilinear-extension

Let $E$, $F$ and $G$ be complete Hausdorff abelian topological groups,
written additively, let $A$ be a dense subgroup of $E$ and $B$ a dense
subgroup of $F$, and let $f\colon A\times B\to G$ be a $\mathbb{Z}$-bilinear
map, that is, $f(x+x',y)=f(x,y)+f(x',y)$ and $f(x,y+y')=f(x,y)+f(x,y')$, which
is continuous for the topology induced by $E\times F$ on $A\times B$. Then $f$
extends to a continuous $\mathbb{Z}$-bilinear map $g\colon E\times F\to G$,
and $g$ is the only continuous map from $E\times F$ to $G$ that extends $f$
(Chapter III, §6, no. 5, Theorem 1 of {cite}`Bourbaki1989`). The proof below does
not use that $E$ and $F$ are complete or Hausdorff.
:::

:::{prf:proof}
For abelian groups the left, right and two-sided Cauchy nets coincide, and
$G$ is complete, so every Cauchy net in $G$ converges
({prf:ref}`def-cauchy-nets` and {prf:ref}`def-raikov-weil-complete`). We
use {prf:ref}`thm-identity-neighbourhoods` to choose neighbourhoods of $0$.

We first show: *for every neighbourhood $W$ of $0$ in $G$ and every
$(x_0,y_0)\in E\times F$ there are neighbourhoods $U$ of $x_0$ and $V$ of
$y_0$ with $f(x',y')-f(x,y)\in W$ for all $x,x'\in U\cap A$ and
$y,y'\in V\cap B$.* Choose a neighbourhood $W_0$ of $0$ with
$W_0+W_0+W_0+W_0\subseteq W$. As $f$ is continuous at $(0,0)$ and
$f(0,0)=0$, there are neighbourhoods $U_0$ of $0$ in $E$ and $V_0$ of $0$ in
$F$ with $f(a,b)\in W_0$ for $a\in U_0\cap A$ and $b\in V_0\cap B$. Choose
neighbourhoods $U_3$ and $V_3$ of $0$ with $U_3-U_3\subseteq U_0$ and
$V_3-V_3\subseteq V_0$, put $U_1=x_0+U_3$ and $V_1=y_0+V_3$, and pick
$x_1\in U_1\cap A$ and $y_1\in V_1\cap B$, which exist because $A$ and $B$
are dense. The map $a\mapsto f(a,y_1)$ from $A$ to $G$ is continuous and maps
$0$ to $0$, so there is a neighbourhood $U'$ of $0$ in $E$ with
$f(a,y_1)\in W_0$ for $a\in U'\cap A$. Choose a neighbourhood $U''$ of $0$
with $U''-U''\subseteq U'$ and put $U_2=x_0+U''$: for $x,x'\in U_2\cap A$,
the difference $x'-x$ lies in $(U''-U'')\cap A\subseteq U'\cap A$, so
$f(x'-x,y_1)\in W_0$. In the same way, from the continuity of
$b\mapsto f(x_1,b)$ at $0$, there are a neighbourhood $V'$ of $0$ in $F$ with
$f(x_1,b)\in W_0$ for $b\in V'\cap B$, a neighbourhood $V''$ of $0$ with
$V''-V''\subseteq V'$, and $V_2=y_0+V''$, so that $f(x_1,y'-y)\in W_0$ for
$y,y'\in V_2\cap B$. Let $U=U_1\cap U_2$ and
$V=V_1\cap V_2$. For $x,x'\in U\cap A$ and $y,y'\in V\cap B$, bilinearity
gives

$$
f(x',y')-f(x,y)=f(x'-x,y_1)+f(x'-x,y'-y_1)+f(x_1,y'-y)+f(x-x_1,y'-y).
$$

The first and third terms lie in $W_0$ by the choice of $U_2$ and $V_2$. The
differences $x'-x$ and $x-x_1$ lie in $(U_3-U_3)\cap A\subseteq U_0\cap A$, and
$y'-y_1$ and $y'-y$ lie in $(V_3-V_3)\cap B\subseteq V_0\cap B$, because $A$
and $B$ are subgroups; so the second and fourth terms lie in $W_0$ too, and
the sum lies in $W$.

Now let $(x,y)\in E\times F$. Since $A\times B$ is dense in $E\times F$,
there is a net $(a_i,b_i)$ in $A\times B$ converging to $(x,y)$. By what we
have shown, $(f(a_i,b_i))$ is a Cauchy net, so it converges. If
$(a'_j,b'_j)$ is another such net, then for every closed neighbourhood $W$ of
$0$ the differences $f(a'_j,b'_j)-f(a_i,b_i)$ lie in $W$ for all large $i$ and
$j$, so the difference of the two limits lies in $W$. The closed
neighbourhoods of $0$ form a basis of neighbourhoods of $0$, because $G$ is
regular, and their intersection is $\{0\}$, because $G$ is Hausdorff
({prf:ref}`prop-separation-axioms`); so the two limits are equal. Let
$g(x,y)$ be this common limit; taking constant nets shows that $g$ extends
$f$. To see that $g$ is continuous at $(x_0,y_0)$, let $W$ be a closed
neighbourhood of $0$ and $U$, $V$ as above, which we may take open. For
$(x,y)\in U\times V$, nets in $(U\cap A)\times(V\cap B)$ converging to $(x,y)$
and to $(x_0,y_0)$ show that $g(x,y)-g(x_0,y_0)\in W$.

Two continuous maps into the Hausdorff space $G$ that agree on a dense set
are equal, since the set where they agree is closed. This gives the
uniqueness of $g$. It also gives the bilinearity: the continuous maps
$(x,x',y)\mapsto g(x+x',y)$ and $(x,x',y)\mapsto g(x,y)+g(x',y)$ agree on the
dense subset $A\times A\times B$ of $E\times E\times F$, and similarly in the
second variable.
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

% formalisation-note

The completion of a
group whose left and right uniformities coincide, the extension of
homomorphisms to it, the extension of bilinear maps and the completeness of
quotients are formalised in Mathlib, in the files
`Mathlib/Topology/Algebra/GroupCompletion.lean` and
`Mathlib/Topology/Algebra/IsUniformGroup/Basic.lean` (Patrick Massot
and Johannes Hölzl) and `Mathlib/Topology/Algebra/Group/Quotient.lean`
(Johannes Hölzl, Mario Carneiro, Patrick Massot and Yury Kudryashov).
