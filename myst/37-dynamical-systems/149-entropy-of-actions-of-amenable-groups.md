(sec-entropy-of-actions-of-amenable-groups)=
# Entropy of measure-preserving actions of groups

The entropy of a group action that preserves a probability measure tells how much information the values of an observable at the translates
of a random point contain, for each element of the group that is used.

For example, attach to every point of the lattice $\mathbb{Z}^2$ the result of a toss of a fair coin, all tosses being independent, and let
$\mathbb{Z}^2$ act on the space of all these arrays by translations. If one observes the single coin at the origin along a finite set of $m$
translations, then one sees $m$ independent tosses, with the entropy $m\log2$. The entropy of the action is $\log2$. If the array is
constant in the vertical direction, and if its rows are sequences of independent tosses, then a square with side $n$ shows only $n$
different tosses. Here the entropy is $0$. For an amenable group there are large finite sets that are almost invariant under translations,
and the average entropy along such sets has a limit. For a general countable group one can still ask how small the entropy of a partition
can be whose translates determine the point. This leads to the Rokhlin entropy.

This page contains, as its main results, the theorem that the entropy along finite sets of an amenable group converges to its infimum
({prf:ref}`prop-entropy-rate-is-an-infimum`); the entropy of the Bernoulli actions
({prf:ref}`prop-entropy-of-bernoulli-actions-of-amenable-groups`); the determination of the Pinsker algebra of a product with a Bernoulli
action ({prf:ref}`prop-pinsker-algebra-of-a-bernoulli-product`), which implies that Bernoulli factors can be cancelled from products with
actions of entropy zero ({prf:ref}`cor-cancellation-of-bernoulli-factors`); a criterion by which extensions, and in particular skew
products, inherit Rokhlin entropy zero from the base ({prf:ref}`prop-zero-rokhlin-entropy-of-extensions` and
{prf:ref}`prop-small-generators-for-skew-products`); and the complexity of the sets of the actions with a given entropy
({prf:ref}`prop-borel-entropy-classes`) and of the actions with completely positive entropy
({prf:ref}`prop-borel-criterion-for-completely-positive-entropy`).

It also contains the observations along finite sets ({prf:ref}`def-partition-along-a-finite-set` and
{prf:ref}`lem-partitions-along-finite-sets`); Shearer's inequality ({prf:ref}`lem-shearer-inequality-for-partitions`); the definition of the
entropy of an action of an amenable group ({prf:ref}`def-entropy-of-an-amenable-group-action`) and its rules
({prf:ref}`prop-rules-for-the-entropy-rate-of-a-partition`, {prf:ref}`lem-entropy-rates-along-a-sequence-of-partitions`, and
{prf:ref}`prop-properties-of-the-entropy-of-an-amenable-group-action`); the agreement with the entropy of a map for the group of the
integers ({prf:ref}`prop-entropy-of-actions-of-the-integers`); the entropy of the restriction to a subgroup
({prf:ref}`prop-entropy-and-subgroups`); the definition of the Pinsker algebra ({prf:ref}`def-pinsker-algebra-of-an-action`) and its
properties ({prf:ref}`prop-properties-of-the-pinsker-algebra-of-an-action`); the definition of the Rokhlin entropy
({prf:ref}`def-rokhlin-entropy`), countable joins of small entropy ({prf:ref}`lem-countable-joins-of-partitions`), and properties of the
actions of Rokhlin entropy zero ({prf:ref}`prop-zero-rokhlin-entropy`); two theorems that are given without proof, on the equality of the
two entropies ({prf:ref}`thm-rokhlin-entropy-of-amenable-group-actions`) and on Gaussian actions
({prf:ref}`thm-rokhlin-entropy-of-gaussian-actions`), with a consequence for a mixing Gaussian action
({prf:ref}`cor-mixing-gaussian-action-of-rokhlin-entropy-zero`); and examples ({prf:ref}`ex-entropy-of-actions-of-amenable-groups`).

**Conventions.** The conventions on partitions are those of [](#sec-entropy-of-partitions) and [](#sec-kolmogorov-sinai-entropy). In
particular a countable partition of $X$ indexed by $I$ is the same as a measurable map $X\to I$, $\xi\leq\eta$ means that $\eta$ refines
$\xi$, entropies lie in $[0,\infty]$, $0\cdot\infty=0$, $\varphi(t)=-t\log t$ for $t>0$, and $\varphi(0)=0$. For $A\in\mathcal{A}$ the
partition $\{A,X\setminus A\}$ is the map $1_A$. As on [](#sec-pinsker-sigma-algebra-and-k-systems), a $\sigma$-algebra
$\mathcal{G}\subseteq\mathcal{A}$ is *trivial* if all its members have the measure $0$ or $1$; it is contained in
$\mathcal{H}\subseteq\mathcal{A}$ *modulo null sets* if every member of $\mathcal{G}$ is equal almost everywhere to a member of
$\mathcal{H}$, and the two are *equal modulo null sets* if this holds in both directions; and a set $\mathcal{D}\subseteq\mathcal{A}$ is
*dense* if for all $A\in\mathcal{A}$ and $\varepsilon>0$ there is $D\in\mathcal{D}$ with $\mu(A\mathbin{\triangle}D)<\varepsilon$. An
*algebra* of subsets of $X$ contains $X$, the complements of its members, and the unions of two members.

The letter $G$ stands for a countable group with the identity element $e$. A countable set may be finite, and finite groups are allowed
unless they are excluded. All groups are discrete. If $G$ acts on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve
$\mu$ ({prf:ref}`def-ergodic-action`), then every map $x\mapsto gx$ is bijective, and its inverse $x\mapsto g^{-1}x$ is measurable. We write
$g^{-1}(A)=\{x\in X:gx\in A\}$ for $A\subseteq X$, and $g^{-1}\xi$ is the partition $x\mapsto\xi(gx)$. So $h^{-1}(g^{-1}\xi)=(gh)^{-1}\xi$.
A product of two spaces on which $G$ acts carries the action $g(x,y)=(gx,gy)$. For $F,K\subseteq G$ and $g\in G$ let $KF=\{kf:k\in K,\ f\in
F\}$, $gF=\{g\}F$, $Fg=F\{g\}$, and $K^{-1}=\{k^{-1}:k\in K\}$. The number of elements of a finite set $F$ is $|F|$. A *Følner sequence* of
$G$ is a sequence $F_1,F_2,\dots$ of nonempty finite subsets of $G$ with $|gF_n\mathbin{\triangle}F_n|/|F_n|\to0$ for every $g\in G$; this
is {prf:ref}`def-folner-sequence-invariant-measure` for the action of $G$ on itself by multiplication from the left and the counting
measure. The countable group $G$ is amenable if and only if it has a Følner sequence ({prf:ref}`prop-folner-sequences-invariant-means`(3)).
For a finite group one can take $F_n=G$. A standard probability space is a standard Borel space with a probability measure on its Borel
sets.

(sec-eaa-observations)=
## Observations along finite sets

:::{prf:definition} Observation along a finite set, and generating partitions
:label: def-partition-along-a-finite-set

Let a countable group $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$, and let $\xi$ be a
countable partition of $X$, indexed by $I$.

1. For a finite set $F\subseteq G$ let $\xi^F$ be the join of the partitions $g^{-1}\xi$ with $g\in F$, that is, the map

   $$
     X\to I^F,\qquad x\mapsto(\xi(gx))_{g\in F} .
   $$

   In particular $\xi^{\varnothing}$ has the only atom $X$.
1. Let $\mathcal{S}_G(\xi)$ be the $\sigma$-algebra that is generated by the sets $g^{-1}(A)$ with $g\in G$ and $A\in\sigma(\xi)$. The
   partition $\xi$ is *generating* for the action if every set in $\mathcal{A}$ is equal almost everywhere to a set in $\mathcal{S}_G(\xi)$.
:::

For the action of $\mathbb{Z}$ that is given by an automorphism $T$, and for $F=\{0,\dots,n-1\}$, the partition $\xi^F$ is the iterated
partition of {prf:ref}`def-entropy-with-respect-to-a-partition`, and a generating partition is a two-sided generator in the sense of
{prf:ref}`def-generating-partition`.

:::{prf:lemma} Rules for observations along finite sets
:label: lem-partitions-along-finite-sets

Let a countable group $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$. Let $\xi$ and $\eta$ be
countable partitions of $X$, let $F,K\subseteq G$ be finite sets, and let $g\in G$.

1. We have $\sigma(\xi^{F\cup K})=\sigma(\xi^F)\vee\sigma(\xi^K)$ and $\sigma((\xi\vee\eta)^F)=\sigma(\xi^F)\vee\sigma(\eta^F)$. If
   $F\subseteq K$, then $\xi^F\leq\xi^K$, and if $\xi\leq\eta$, then $\xi^F\leq\eta^F$.
1. We have $\sigma((\xi^K)^F)=\sigma(\xi^{KF})$ and $\sigma((g^{-1}\xi)^F)=\sigma(\xi^{gF})$.
1. We have $H_\mu(\xi^{Fg})=H_\mu(\xi^F)$.
1. We have $H_\mu(\xi^F\mid\eta^F)\leq|F|\,H_\mu(\xi\mid\eta)$ and $H_\mu(\xi^F)\leq|F|\,H_\mu(\xi)$.
1. If $F_1\subseteq F_2\subseteq\cdots$ are finite sets with the union $G$, then $\mathcal{S}_G(\xi)$ is generated by the union of the
   increasing sequence of the $\sigma$-algebras $\sigma(\xi^{F_n})$. If $A\in\mathcal{S}_G(\xi)$, then $g^{-1}(A)\in\mathcal{S}_G(\xi)$. If
   a set in $\mathcal{A}$ is equal almost everywhere to a set in $\mathcal{S}_G(\xi)$, then so is its preimage under $g$.
:::

:::{prf:proof}
The $\sigma$-algebra $\sigma(\xi^F)$ is generated by the finitely many maps $x\mapsto\xi(hx)$ with $h\in F$
({prf:ref}`prop-rules-for-partitions`(2)). This gives (1), where $\xi\leq\eta$ implies $h^{-1}\xi\leq h^{-1}\eta$ by
{prf:ref}`prop-rules-for-partitions`(3). The map $(\xi^K)^F$ is $x\mapsto\big((\xi(kfx))_{k\in K}\big)_{f\in F}$, and so $\sigma((\xi^K)^F)$
is generated by the maps $x\mapsto\xi(hx)$ with $h\in KF$. The second equation in (2) is the case $K=\{g\}$, because $\xi^{\{g\}}$ and
$g^{-1}\xi$ differ only in the names of the atoms.

(3) The map $\xi^{Fg}$ is $x\mapsto(\xi(fgx))_{f\in F}=\xi^F(gx)$, up to the names of the atoms. Since $x\mapsto gx$ preserves $\mu$, the
entropies are equal by {prf:ref}`prop-entropy-under-measure-preserving-maps`.

(4) By {prf:ref}`cor-subadditivity-of-entropy`, by {prf:ref}`thm-conditional-entropy-decreases` with
$\sigma(h^{-1}\eta)\subseteq\sigma(\eta^F)$, and by {prf:ref}`prop-entropy-under-measure-preserving-maps`,

$$
H_\mu(\xi^F\mid\eta^F)\leq\sum_{h\in F}H_\mu(h^{-1}\xi\mid\eta^F)\leq\sum_{h\in F}H_\mu(h^{-1}\xi\mid h^{-1}\eta)=|F|\,H_\mu(\xi\mid\eta).
$$

For $\eta$ with the only atom $X$ this is the second inequality.

(5) The first statement is clear, because every $g\in G$ belongs to some $F_n$. The sets $A\subseteq X$ with
$g^{-1}(A)\in\mathcal{S}_G(\xi)$ form a $\sigma$-algebra, which contains the sets $h^{-1}(B)$ with $h\in G$ and $B\in\sigma(\xi)$, because
$g^{-1}(h^{-1}(B))=(hg)^{-1}(B)$. If $A$ and $A'$ are equal almost everywhere, then so are $g^{-1}(A)$ and $g^{-1}(A')$.
:::

By (3) the entropy of $\xi^F$ does not change if $F$ is multiplied from the right. In general it changes if $F$ is multiplied from the left.
The next lemma compares the entropy along $F$ with the entropies along sets that cover $F$ several times.

:::{prf:lemma} Shearer's inequality
:label: lem-shearer-inequality-for-partitions

Let a countable group $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$, and let $\xi$ be a
countable partition of $X$. Let $k\geq1$, and let $F$ and $S_1,\dots,S_r$ be finite subsets of $G$ such that every element of $F$ belongs to
$S_i$ for at least $k$ indices $i$. Then

$$
k\,H_\mu(\xi^F)\leq\sum_{i=1}^rH_\mu(\xi^{S_i}) .
$$
:::

:::{prf:proof}
Let $F=\{f_1,\dots,f_n\}$ with $n=|F|$. For $1\leq j\leq n$ let

$$
c_j=H_\mu\big(f_j^{-1}\xi\bigm|\sigma(\xi^{\{f_1,\dots,f_{j-1}\}})\big) .
$$

Let $S=\{f_{j_1},\dots,f_{j_m}\}$ with $j_1<\dots<j_m$ be a subset of $F$. The chain rule ({prf:ref}`thm-chain-rule-for-entropy`), applied
$m$ times, and {prf:ref}`thm-conditional-entropy-decreases` give

$$
H_\mu(\xi^S)=\sum_{l=1}^mH_\mu\big(f_{j_l}^{-1}\xi\bigm|\sigma(\xi^{\{f_{j_1},\dots,f_{j_{l-1}}\}})\big)\geq\sum_{l=1}^mc_{j_l},
$$

with equality for $S=F$. We apply this to $S_i\cap F$. Since $\xi^{S_i\cap F}\leq\xi^{S_i}$, {prf:ref}`cor-entropy-of-refinements` gives

$$
\sum_{i=1}^rH_\mu(\xi^{S_i})\geq\sum_{i=1}^r\sum_{j:f_j\in S_i}c_j\geq k\sum_{j=1}^nc_j=k\,H_\mu(\xi^F) .
$$

All steps are also valid if some of the entropies are infinite.
:::

(sec-eaa-entropy)=
## The entropy of an action of an amenable group

:::{prf:definition} Entropy of an action of an amenable group
:label: def-entropy-of-an-amenable-group-action

Let $G$ be a countable amenable group that acts on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$.

1. Let $\xi$ be a countable partition of $X$. The *entropy* of the action with respect to $\xi$ is

   $$
     h_\mu(G,\xi)=\inf_F\frac1{|F|}\,H_\mu(\xi^F)\in[0,\infty],
   $$

   where $F$ runs through the nonempty finite subsets of $G$.
1. The *entropy*, or *Kolmogorov–Sinai entropy*, of the action is

   $$
     h_\mu(G)=\sup_\xi h_\mu(G,\xi)\in[0,\infty],
   $$

   where $\xi$ runs through the countable partitions of $X$ with $H_\mu(\xi)<\infty$.
:::

The infimum in (1) makes sense for every countable group. The second item of the following proposition, which relates it to an average over
large sets, needs a Følner sequence.

:::{prf:proposition} The entropy with respect to a partition as an infimum and as a limit
:label: prop-entropy-rate-is-an-infimum

Let $G$ be a countable group that acts on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$, and let $\xi$ be
a countable partition of $X$.

1. For all nonempty finite sets $F,K\subseteq G$ we have

   $$
     |K|\,H_\mu(\xi^F)\leq|K^{-1}F|\,H_\mu(\xi^K) .
   $$
1. Let $G$ be amenable, and let $F_1,F_2,\dots$ be a Følner sequence of $G$. Then

   $$
     h_\mu(G,\xi)=\lim_{n\to\infty}\frac1{|F_n|}\,H_\mu(\xi^{F_n}) .
   $$

   In particular the limit exists and does not depend on the Følner sequence. If $G$ is finite, then $h_\mu(G,\xi)=\frac1{|G|}H_\mu(\xi^G)$.
:::

:::{prf:proof}
(1) We consider the sets $Kf$ with $f\in K^{-1}F$. An element $t\in F$ belongs to $Kf$ if and only if $f\in K^{-1}t$. The set $K^{-1}t$ has
$|K|$ elements, and it is contained in $K^{-1}F$. So every element of $F$ belongs to exactly $|K|$ of these sets.
{prf:ref}`lem-shearer-inequality-for-partitions` and {prf:ref}`lem-partitions-along-finite-sets`(3) give

$$
|K|\,H_\mu(\xi^F)\leq\sum_{f\in K^{-1}F}H_\mu(\xi^{Kf})=|K^{-1}F|\,H_\mu(\xi^K) .
$$

(2) Let $K\subseteq G$ be finite and not empty. We have

$$
|K^{-1}F_n|\leq|F_n|+\sum_{k\in K}|k^{-1}F_n\mathbin{\triangle}F_n|,
$$

and so $\limsup_n|K^{-1}F_n|/|F_n|\leq1$. If $H_\mu(\xi^K)<\infty$, then (1) implies

$$
\limsup_{n\to\infty}\frac1{|F_n|}H_\mu(\xi^{F_n})\leq\frac1{|K|}H_\mu(\xi^K),
$$

and for $H_\mu(\xi^K)=\infty$ this is trivial. We take the infimum over $K$ and obtain

$$
\limsup_{n\to\infty}\frac1{|F_n|}H_\mu(\xi^{F_n})\leq h_\mu(G,\xi)\leq\inf_{n\geq1}\frac1{|F_n|}H_\mu(\xi^{F_n}),
$$

where the second inequality holds by definition. This is the assertion. For a finite group we take $F_n=G$.
:::

:::{prf:proposition} Rules for the entropy with respect to a partition
:label: prop-rules-for-the-entropy-rate-of-a-partition

Let $G$ be a countable amenable group that acts on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$, and let
$\xi$ and $\eta$ be countable partitions of $X$.

1. We have $h_\mu(G,\xi)\leq H_\mu(\xi)$. If $\xi\leq\eta$, then $h_\mu(G,\xi)\leq h_\mu(G,\eta)$.
1. We have $h_\mu(G,\xi)\leq h_\mu(G,\eta)+H_\mu(\xi\mid\eta)$. So $|h_\mu(G,\xi)-h_\mu(G,\eta)|\leq d_\mu(\xi,\eta)$ if $H_\mu(\xi)$ and
   $H_\mu(\eta)$ are finite, and $h_\mu(G,\xi)=h_\mu(G,\eta)$ if $\xi=\eta$ almost everywhere.
1. We have $h_\mu(G,\xi\vee\eta)\leq h_\mu(G,\xi)+h_\mu(G,\eta)$.
1. We have $h_\mu(G,\xi^K)=h_\mu(G,\xi)$ for every nonempty finite set $K\subseteq G$. In particular $h_\mu(G,g^{-1}\xi)=h_\mu(G,\xi)$ for
   every $g\in G$.
1. Let $\pi\colon X\to Y$ be a factor map to an action of $G$ on a probability space $(Y,\mathcal{B},\nu)$ by measurable maps that preserve
   $\nu$, and let $\zeta$ be a countable partition of $Y$. Then $h_\mu(G,\pi^{-1}\zeta)=h_\nu(G,\zeta)$.
:::

:::{prf:proof}
Let $F$ and $K$ denote nonempty finite subsets of $G$. Two partitions with the same $\sigma$-algebra have the same entropy by
{prf:ref}`cor-entropy-of-refinements`.

(1) The first inequality is the case $F=\{e\}$ of the definition. If $\xi\leq\eta$, then $\xi^F\leq\eta^F$, and so $H_\mu(\xi^F)\leq
H_\mu(\eta^F)$ for every $F$.

(2) By the chain rule and {prf:ref}`lem-partitions-along-finite-sets`(4),

$$
H_\mu(\xi^F)\leq H_\mu(\eta^F\vee\xi^F)=H_\mu(\eta^F)+H_\mu(\xi^F\mid\eta^F)\leq H_\mu(\eta^F)+|F|\,H_\mu(\xi\mid\eta) .
$$

We divide by $|F|$ and take the infimum over $F$. The second assertion follows by symmetry, because
$d_\mu(\xi,\eta)=H_\mu(\xi\mid\eta)+H_\mu(\eta\mid\xi)$ ({prf:ref}`def-rokhlin-distance`). If $\xi=\eta$ almost everywhere, then both
conditional entropies are $0$ by {prf:ref}`thm-conditional-entropy-zero`.

Let $F_1,F_2,\dots$ be a Følner sequence of $G$ ({prf:ref}`prop-folner-sequences-invariant-means`(3)).

(3) By {prf:ref}`lem-partitions-along-finite-sets`(1) and {prf:ref}`cor-subadditivity-of-entropy` we have $H_\mu((\xi\vee\eta)^{F_n})\leq
H_\mu(\xi^{F_n})+H_\mu(\eta^{F_n})$. We divide by $|F_n|$ and use {prf:ref}`prop-entropy-rate-is-an-infimum`(2).

(4) If $H_\mu(\xi)=\infty$, then $H_\mu(\xi^F)\geq H_\mu(g^{-1}\xi)=\infty$ for all $F$ and $g\in F$, and also
$H_\mu((\xi^K)^F)=H_\mu(\xi^{KF})=\infty$. So both sides are $\infty$. Let $H_\mu(\xi)<\infty$, and let $k\in K$. The sets $kF_n$ form a
Følner sequence as well, because $|gkF_n\mathbin{\triangle}kF_n|=|k^{-1}gkF_n\mathbin{\triangle}F_n|$ for $g\in G$. Since $kF_n\subseteq
KF_n\subseteq F_n\cup(KF_n\setminus F_n)$,

$$
H_\mu(\xi^{kF_n})\leq H_\mu(\xi^{KF_n})\leq H_\mu(\xi^{F_n})+|KF_n\setminus F_n|\,H_\mu(\xi)
$$

by {prf:ref}`lem-partitions-along-finite-sets`(1) and (4) and {prf:ref}`cor-subadditivity-of-entropy`. Here $|KF_n\setminus
F_n|\leq\sum_{l\in K}|lF_n\mathbin{\triangle}F_n|$. So, after division by $|F_n|$, the left-hand side and the right-hand side both converge
to $h_\mu(G,\xi)$ by {prf:ref}`prop-entropy-rate-is-an-infimum`(2). The number in the middle is $H_\mu((\xi^K)^{F_n})$ by
{prf:ref}`lem-partitions-along-finite-sets`(2), and after division by $|F_n|$ it converges to $h_\mu(G,\xi^K)$. For $K=\{g\}$ the partitions
$\xi^K$ and $g^{-1}\xi$ have the same $\sigma$-algebra.

(5) For almost every $x\in X$ we have $\pi(gx)=g\pi(x)$ for all $g\in F$, and then $(\pi^{-1}\zeta)^F(x)=(\zeta(g\pi(x)))_{g\in
F}=\zeta^F(\pi(x))$. So $H_\mu((\pi^{-1}\zeta)^F)=H_\mu(\pi^{-1}(\zeta^F))=H_\nu(\zeta^F)$ by
{prf:ref}`prop-entropy-under-measure-preserving-maps`.
:::

:::{prf:lemma} Entropy along a sequence of partitions
:label: lem-entropy-rates-along-a-sequence-of-partitions

Let $G$ be a countable amenable group that acts on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$. Let
$\xi_1,\xi_2,\dots$ be countable partitions of $X$, and let $\mathcal{S}$ be the $\sigma$-algebra that is generated by the $\sigma$-algebras
$\mathcal{S}_G(\xi_n)$ with $n\geq1$. Let $\xi$ be a countable partition of $X$ with $H_\mu(\xi)<\infty$ such that every atom of $\xi$ is
equal almost everywhere to a set in $\mathcal{S}$. Then

$$
h_\mu(G,\xi)\leq\sum_{n=1}^\infty h_\mu(G,\xi_n) .
$$
:::

:::{prf:proof}
Let $K_1\subseteq K_2\subseteq\cdots$ be nonempty finite sets with the union $G$, and let $\zeta_m=(\xi_1\vee\dots\vee\xi_m)^{K_m}$. By
{prf:ref}`lem-partitions-along-finite-sets`(1) the $\sigma$-algebra $\sigma(\zeta_m)$ is generated by the sets of
$\sigma(\xi_1^{K_m}),\dots,\sigma(\xi_m^{K_m})$. So these $\sigma$-algebras increase with $m$, and their union generates $\mathcal{S}$ by
{prf:ref}`lem-partitions-along-finite-sets`(5). Since $H_\mu(\xi)<\infty$,
{prf:ref}`thm-conditional-entropy-along-increasing-sigma-algebras` and {prf:ref}`thm-conditional-entropy-zero` give
$H_\mu(\xi\mid\zeta_m)\to H_\mu(\xi\mid\mathcal{S})=0$. By {prf:ref}`prop-rules-for-the-entropy-rate-of-a-partition`(2), (4), and (3),

$$
h_\mu(G,\xi)\leq h_\mu(G,\zeta_m)+H_\mu(\xi\mid\zeta_m)\leq\sum_{n=1}^mh_\mu(G,\xi_n)+H_\mu(\xi\mid\zeta_m) .
$$

We let $m$ tend to infinity.
:::

:::{prf:proposition} Properties of the entropy of an action
:label: prop-properties-of-the-entropy-of-an-amenable-group-action

Let $G$ be a countable amenable group that acts on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$.

1. Let $\mathcal{R}\subseteq\mathcal{A}$ be an algebra of sets such that every set in $\mathcal{A}$ is equal almost everywhere to a set in
   $\sigma(\mathcal{R})$, for example $\mathcal{R}=\mathcal{A}$. Then $h_\mu(G)$ is the supremum of the numbers $h_\mu(G,\xi)$ over the
   finite partitions $\xi$ of $X$ whose atoms belong to $\mathcal{R}$.
1. If $\xi$ is a generating countable partition of $X$, then $h_\mu(G)\leq h_\mu(G,\xi)\leq H_\mu(\xi)$. If in addition $H_\mu(\xi)<\infty$,
   then $h_\mu(G)=h_\mu(G,\xi)$.
1. If an action of $G$ on a probability space $(Y,\mathcal{B},\nu)$ by measurable maps that preserve $\nu$ is a factor of the action on $X$,
   then $h_\nu(G)\leq h_\mu(G)$. Actions that are isomorphic modulo null sets have the same entropy.
1. If $G$ acts on a probability space $(Y,\mathcal{B},\nu)$ by measurable maps that preserve $\nu$, then
   $h_{\mu\otimes\nu}(G)=h_\mu(G)+h_\nu(G)$ for the action $g(x,y)=(gx,gy)$ on $X\times Y$.
:::

:::{prf:proof}
(1) Let $\xi$ be a countable partition with $H_\mu(\xi)<\infty$, and let $\varepsilon>0$. By {prf:ref}`cor-truncated-partitions` there is a
finite partition $\xi'$ with $H_\mu(\xi\mid\xi')<\varepsilon$, and by {prf:ref}`prop-partitions-in-an-algebra` there is a finite partition
$\eta$ with atoms in $\mathcal{R}$ and $H_\mu(\xi'\mid\eta)<\varepsilon$. So $h_\mu(G,\xi)\leq h_\mu(G,\eta)+2\varepsilon$ by
{prf:ref}`prop-rules-for-the-entropy-rate-of-a-partition`(2). A finite partition has finite entropy, and so the supremum of the assertion is
not greater than $h_\mu(G)$.

(2) Let $\zeta$ be a countable partition with $H_\mu(\zeta)<\infty$. We apply {prf:ref}`lem-entropy-rates-along-a-sequence-of-partitions` to
the sequence that consists of $\xi$ and of partitions with the only atom $X$, whose entropy is $0$. It gives $h_\mu(G,\zeta)\leq
h_\mu(G,\xi)$. The rest follows from the definition and from {prf:ref}`prop-rules-for-the-entropy-rate-of-a-partition`(1).

(3) If $\pi$ is a factor map and $\zeta$ is a countable partition of $Y$ with $H_\nu(\zeta)<\infty$, then
$H_\mu(\pi^{-1}\zeta)=H_\nu(\zeta)<\infty$ and $h_\nu(G,\zeta)=h_\mu(G,\pi^{-1}\zeta)\leq h_\mu(G)$ by
{prf:ref}`prop-rules-for-the-entropy-rate-of-a-partition`(5). Of two isomorphic actions each is a factor of the other one.

(4) Let $p$ and $q$ be the projections of $X\times Y$ to $X$ and to $Y$, which are factor maps
({prf:ref}`prop-rules-for-factor-maps-of-actions`(6)). Let $\xi$ and $\eta$ be finite partitions of $X$ and of $Y$, and let
$\zeta=p^{-1}\xi\vee q^{-1}\eta$. For a finite set $F\subseteq G$ the partition $\zeta^F$ has the same $\sigma$-algebra as
$p^{-1}(\xi^F)\vee q^{-1}(\eta^F)$, and the two partitions in this join are independent for $\mu\otimes\nu$. So
$H_{\mu\otimes\nu}(\zeta^F)=H_\mu(\xi^F)+H_\nu(\eta^F)$ by {prf:ref}`cor-entropy-of-independent-partitions`. We take a Følner sequence and
obtain $h_{\mu\otimes\nu}(G,\zeta)=h_\mu(G,\xi)+h_\nu(G,\eta)$ from {prf:ref}`prop-entropy-rate-is-an-infimum`(2).

Let $\mathcal{R}$ be the set of the unions of atoms of partitions of the form $p^{-1}\xi\vee q^{-1}\eta$ with finite partitions $\xi$ and
$\eta$. Finitely many partitions of this form are refined by one of them. So $\mathcal{R}$ is an algebra, and for every finite partition
$\zeta'$ with atoms in $\mathcal{R}$ there are $\xi$ and $\eta$ with $\zeta'\leq p^{-1}\xi\vee q^{-1}\eta$. The algebra $\mathcal{R}$
contains the sets $A\times B$ with $A\in\mathcal{A}$ and $B\in\mathcal{B}$, which generate the product $\sigma$-algebra. By (1), and because
$h_{\mu\otimes\nu}(G,\cdot)$ increases with the partition, $h_{\mu\otimes\nu}(G)$ is the supremum of the numbers
$h_\mu(G,\xi)+h_\nu(G,\eta)$ over the finite partitions $\xi$ of $X$ and $\eta$ of $Y$. By (1) again this is $h_\mu(G)+h_\nu(G)$.
:::

:::{prf:proposition} Actions of the integers
:label: prop-entropy-of-actions-of-the-integers

Let $T$ be a bijective map of a probability space $(X,\mathcal{A},\mu)$ onto itself that is measurable together with its inverse and
preserves $\mu$, and let $\mathbb{Z}$ act on $X$ by $nx=T^n(x)$. Then $h_\mu(\mathbb{Z},\xi)=h_\mu(T,\xi)$ for every countable partition
$\xi$ of $X$, and $h_\mu(\mathbb{Z})=h_\mu(T)$. In particular

$$
h_\mu(T,\xi)\leq\frac1{|F|}\,H_\mu\Big(\bigvee_{n\in F}T^{-n}\xi\Big)
$$

for every nonempty finite set $F\subseteq\mathbb{Z}$.
:::

:::{prf:proof}
Let $F_n=\{0,1,\dots,n-1\}$. For $k\in\mathbb{Z}$ the sets $k+F_n$ and $F_n$ differ in at most $2|k|$ elements, and so these sets form a
Følner sequence of $\mathbb{Z}$. The partition $\xi^{F_n}$ is the iterated partition $\xi^T_n$. So
$h_\mu(\mathbb{Z},\xi)=\lim_n\frac1nH_\mu(\xi^T_n)=h_\mu(T,\xi)$ by {prf:ref}`prop-entropy-rate-is-an-infimum`(2) and
{prf:ref}`thm-entropy-of-a-partition-as-a-limit`. The suprema that define $h_\mu(\mathbb{Z})$ and $h_\mu(T)$ are taken over the same
partitions. The last inequality is the definition of $h_\mu(\mathbb{Z},\xi)$.
:::

:::{prf:proposition} Entropy and subgroups
:label: prop-entropy-and-subgroups

Let $G$ be a countable amenable group that acts on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$. Let $H$
be a subgroup of $G$, which is amenable by {prf:ref}`thm-amenable-permanence`(2), and let it act on $X$ by the restriction of the action.

1. If $H$ has finite index in $G$, then $h_\mu(H)=[G:H]\,h_\mu(G)$.
1. If $H$ has infinite index in $G$ and $h_\mu(H)<\infty$, then $h_\mu(G)=0$.
:::

:::{prf:proof}
Let $S\subseteq G$ be a nonempty finite set whose elements belong to different left cosets of $H$, and let $\xi$ be a countable partition
with $H_\mu(\xi)<\infty$. Then $H_\mu(\xi^S)\leq|S|\,H_\mu(\xi)<\infty$. For a nonempty finite set $K\subseteq H$ the sets $sK$ with $s\in
S$ are disjoint, and so $|SK|=|S|\,|K|$. By {prf:ref}`lem-partitions-along-finite-sets`(2) we have $H_\mu(\xi^{SK})=H_\mu((\xi^S)^K)$. Hence

$$
h_\mu(G,\xi)\leq\frac1{|S|\,|K|}\,H_\mu(\xi^{SK})=\frac1{|S|}\cdot\frac1{|K|}\,H_\mu\big((\xi^S)^K\big) .
$$

The infimum over $K$ gives $h_\mu(G,\xi)\leq\frac1{|S|}h_\mu(H,\xi^S)\leq\frac1{|S|}h_\mu(H)$.

(2) If the index is infinite, then $|S|$ can be arbitrarily large. So $h_\mu(G,\xi)=0$ for every $\xi$ with $H_\mu(\xi)<\infty$.

(1) Let $S$ contain exactly one element of every left coset of $H$, and let $e\in S$. Let $K_1,K_2,\dots$ be a Følner sequence of $H$. We
show that the sets $SK_n$ form a Følner sequence of $G$. Let $g\in G$. For every $s\in S$ there are unique elements $s'\in S$ and $h_s\in H$
with $gs=s'h_s$, and $s\mapsto s'$ is a permutation of $S$, because $G$ permutes the left cosets. So $gSK_n$ is the union of the sets
$s'h_sK_n$, $SK_n$ is the union of the sets $s'K_n$, and

$$
\frac{|gSK_n\mathbin{\triangle}SK_n|}{|SK_n|}\leq\frac1{|S|}\sum_{s\in S}\frac{|h_sK_n\mathbin{\triangle}K_n|}{|K_n|}\to0 .
$$

By {prf:ref}`prop-entropy-rate-is-an-infimum`(2) for $G$ and for $H$ it follows that

$$
h_\mu(G,\xi)=\lim_{n\to\infty}\frac1{|S|\,|K_n|}\,H_\mu\big((\xi^S)^{K_n}\big)=\frac1{|S|}\,h_\mu(H,\xi^S) .
$$

Since $e\in S$, we have $\xi\leq\xi^S$ up to the names of the atoms, and so $h_\mu(H,\xi)\leq h_\mu(H,\xi^S)\leq h_\mu(H)$. The supremum
over all $\xi$ with $H_\mu(\xi)<\infty$ gives $h_\mu(G)=\frac1{|S|}h_\mu(H)$.
:::

(sec-eaa-bernoulli)=
## Bernoulli actions

:::{prf:proposition} Entropy of Bernoulli actions
:label: prop-entropy-of-bernoulli-actions-of-amenable-groups

Let $G$ be a countable amenable group, let $(A,\mathcal{C},\kappa)$ be a probability space, and let $G$ act on $(A^G,\kappa^G)$ by the
Bernoulli action $(gb)_h=b_{g^{-1}h}$.

1. The entropy of the action is

   $$
     h_{\kappa^G}(G)=\sup_\eta H_\kappa(\eta),
   $$

   where $\eta$ runs through the finite partitions of $A$. If $\eta$ is a finite partition of $A$, and if $\eta_e$ is the partition
   $b\mapsto\eta(b_e)$ of $A^G$, then $h_{\kappa^G}(G,\eta_e)=H_\kappa(\eta)$.
1. Let $A$ be a standard Borel space, and let $A_0$ be the countable set of the points $a\in A$ with $\kappa(\{a\})>0$. If $\kappa(A_0)=1$,
   then

   $$
     h_{\kappa^G}(G)=-\sum_{a\in A_0}\kappa(\{a\})\log\kappa(\{a\}),
   $$

   and if $\kappa(A_0)<1$, then $h_{\kappa^G}(G)=\infty$.
1. For every $h\in[0,\infty]$ there is a probability measure $\kappa$ on a standard Borel space $A$ with $h_{\kappa^G}(G)=h$. For $h<\infty$
   the set $A$ can be chosen finite, and for $h=\infty$ one can choose $A=[0,1]$ with Lebesgue measure.
:::

:::{prf:proof}
We write $\beta=\kappa^G$.

(1) Let $\eta$ be a finite partition of $A$. For $g\in G$ the partition $g^{-1}\eta_e$ is the map $b\mapsto\eta((gb)_e)=\eta(b_{g^{-1}})$.
The coordinates are independent for $\beta$ ({prf:ref}`thm-independent-variables-and-products`(2)), each has the distribution $\kappa$, and
so the partitions $g^{-1}\eta_e$ with $g\in G$ are independent and have the entropy $H_\kappa(\eta)$. For a finite set $F$ we get
$H_\beta(\eta_e^F)=|F|\,H_\kappa(\eta)$ by {prf:ref}`cor-entropy-of-independent-partitions` and induction, where at each step the next
partition is independent of the join of the previous ones by {prf:ref}`prop-independent-blocks`. So $h_\beta(G,\eta_e)=H_\kappa(\eta)$.

Let $\mathcal{R}$ be the set of the unions of atoms of partitions $\eta_e^F$, where $\eta$ is a finite partition of $A$ and $F\subseteq G$
is finite and not empty. If $\eta$ and $\eta'$ are finite partitions of $A$, then $\eta_e^F$ and $(\eta'_e)^{F'}$ are refined by
$(\eta\vee\eta')_e^{F\cup F'}$. So $\mathcal{R}$ is an algebra, and every finite partition $\zeta$ with atoms in $\mathcal{R}$ satisfies
$\zeta\leq\eta_e^F$ for some $\eta$ and $F$. Since $\{b:b_h\in C\}$ belongs to $\mathcal{R}$ for $h\in G$ and $C\in\mathcal{C}$, the algebra
generates the product $\sigma$-algebra. By {prf:ref}`prop-rules-for-the-entropy-rate-of-a-partition`(1) and (4), $h_\beta(G,\zeta)\leq
h_\beta(G,\eta_e^F)=h_\beta(G,\eta_e)=H_\kappa(\eta)$. So {prf:ref}`prop-properties-of-the-entropy-of-an-amenable-group-action`(1) gives the
assertion.

(2) By {prf:ref}`thm-entropy-of-bernoulli-shifts-with-arbitrary-base` the supremum in (1) is also the entropy of the two-sided Bernoulli
shift with the base $(A,\kappa)$. By {prf:ref}`cor-entropy-of-bernoulli-shifts-with-a-standard-borel-base` this entropy has the stated
value.

(3) For $h=\infty$ this follows from (2) for Lebesgue measure on $[0,1]$. Let $h<\infty$, let $N\geq2$ be an integer with $\log N\geq h$,
and let $A=\{1,\dots,N\}$. For $t\in[0,1]$ let $\kappa_t$ be the probability measure on $A$ with $\kappa_t(\{1\})=1-t+\frac tN$ and
$\kappa_t(\{a\})=\frac tN$ for $a\neq1$. The number $\sum_{a\in A}\varphi(\kappa_t(\{a\}))$ depends continuously on $t$
({prf:ref}`lem-entropy-function`(1)). It is $0$ for $t=0$ and $\log N$ for $t=1$. By the intermediate value theorem
({prf:ref}`thm-intermediate-value-order`) it is $h$ for some $t$, and then the Bernoulli action with the base $(A,\kappa_t)$ has the entropy
$h$ by (2).
:::

If $G$ is infinite, then the Bernoulli actions are mixing ({prf:ref}`thm-bernoulli-actions-are-mixing`). Together with
{prf:ref}`prop-properties-of-the-entropy-of-an-amenable-group-action`(4), the proposition shows that every action of entropy zero has
extensions of every prescribed entropy, namely its products with Bernoulli actions.

(sec-eaa-pinsker)=
## The Pinsker algebra

:::{prf:definition} Pinsker algebra of an action
:label: def-pinsker-algebra-of-an-action

Let $G$ be a countable amenable group that acts on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$. The
*Pinsker algebra* of the action is

$$
\Pi_\mu(G)=\{A\in\mathcal{A}:h_\mu(G,\{A,X\setminus A\})=0\} .
$$

The action has *completely positive entropy* if $h_\mu(G,\{A,X\setminus A\})>0$ for every $A\in\mathcal{A}$ with $0<\mu(A)<1$.
:::

If $G$ is finite, then $h_\mu(G,\xi)=\frac1{|G|}H_\mu(\xi^G)\geq\frac1{|G|}H_\mu(\xi)$, and so every action has completely positive entropy.
The notion is of interest for infinite groups.

:::{prf:proposition} Properties of the Pinsker algebra
:label: prop-properties-of-the-pinsker-algebra-of-an-action

Let $G$ be a countable amenable group that acts on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$.

1. The set $\Pi_\mu(G)$ is a $\sigma$-algebra. It contains every set in $\mathcal{A}$ whose measure is $0$ or $1$, and with a set $A$ it
   contains every set in $\mathcal{A}$ that is equal to $A$ almost everywhere. If $A\in\Pi_\mu(G)$ and $g\in G$, then
   $g^{-1}(A)\in\Pi_\mu(G)$.
1. Let $\xi$ be a countable partition of $X$ with $H_\mu(\xi)<\infty$. Then $h_\mu(G,\xi)=0$ if and only if
   $\sigma(\xi)\subseteq\Pi_\mu(G)$.
1. We have $h_\mu(G)=0$ if and only if $\Pi_\mu(G)=\mathcal{A}$.
1. Let $\pi$ be a factor map to an action of $G$ on a probability space $(Y,\mathcal{B},\nu)$ by measurable maps that preserve $\nu$. For
   $B\in\mathcal{B}$ we have $\pi^{-1}(B)\in\Pi_\mu(G)$ if and only if $B\in\Pi_\nu(G)$. If the action on $X$ has completely positive
   entropy, then so does the action on $Y$. If $\pi$ is an isomorphism modulo null sets, then every set in $\Pi_\mu(G)$ is equal almost
   everywhere to a set $\pi^{-1}(B)$ with $B\in\Pi_\nu(G)$.
1. Let $G=\mathbb{Z}$, and let $T$ be the map $x\mapsto1x$. Then $\Pi_\mu(\mathbb{Z})$ is the Pinsker $\sigma$-algebra $\Pi_\mu(T)$ of
   {prf:ref}`def-pinsker-sigma-algebra`, and the action has completely positive entropy if and only if $T$ has.
:::

:::{prf:proof}
For $A\in\mathcal{A}$ let $\xi_A=\{A,X\setminus A\}$.

(1) If $\mu(A)\in\{0,1\}$, then $h_\mu(G,\xi_A)\leq H_\mu(\xi_A)=0$. The partitions $\xi_A$ and $\xi_{X\setminus A}$ differ only in the
names of the atoms. If $A=A'$ almost everywhere, then $h_\mu(G,\xi_A)=h_\mu(G,\xi_{A'})$ by
{prf:ref}`prop-rules-for-the-entropy-rate-of-a-partition`(2). Let $A_1,A_2,\dots\in\Pi_\mu(G)$ and $A=\bigcup_nA_n$. The atoms of $\xi_A$
belong to the $\sigma$-algebra generated by the sets $A_n$, and so $h_\mu(G,\xi_A)\leq\sum_nh_\mu(G,\xi_{A_n})=0$ by
{prf:ref}`lem-entropy-rates-along-a-sequence-of-partitions`. The last assertion holds because $h_\mu(G,g^{-1}\xi_A)=h_\mu(G,\xi_A)$
({prf:ref}`prop-rules-for-the-entropy-rate-of-a-partition`(4)).

(2) If $h_\mu(G,\xi)=0$ and $A\in\sigma(\xi)$, then $\xi_A\leq\xi$ and $h_\mu(G,\xi_A)=0$ by
{prf:ref}`prop-rules-for-the-entropy-rate-of-a-partition`(1). Conversely, let $\sigma(\xi)\subseteq\Pi_\mu(G)$, and let $A_1,A_2,\dots$ be
the atoms of $\xi$, filled up with the empty set if there are only finitely many. Then $h_\mu(G,\xi)\leq\sum_nh_\mu(G,\xi_{A_n})=0$ by
{prf:ref}`lem-entropy-rates-along-a-sequence-of-partitions`.

(3) By (2), $\Pi_\mu(G)=\mathcal{A}$ if and only if $h_\mu(G,\xi)=0$ for every countable partition $\xi$ with $H_\mu(\xi)<\infty$.

(4) The first assertion is {prf:ref}`prop-rules-for-the-entropy-rate-of-a-partition`(5) for the partition $\{B,Y\setminus B\}$. The second
one follows, because $\mu(\pi^{-1}(B))=\nu(B)$. Let $\psi\colon Y\to X$ be a factor map with $\psi(\pi(x))=x$ for almost every $x$, and let
$A\in\Pi_\mu(G)$. Then $B=\psi^{-1}(A)$ belongs to $\Pi_\nu(G)$ by the first assertion for $\psi$, and $\pi^{-1}(B)=(\psi\circ\pi)^{-1}(A)$
is equal to $A$ almost everywhere.

(5) This follows from {prf:ref}`prop-entropy-of-actions-of-the-integers`.
:::

For a product of an action with a Bernoulli action one can determine the Pinsker algebra by counting independent coordinates. A set of the
product that does not only depend on the first coordinate depends, up to a small error, on finitely many coordinates of the Bernoulli
action. Among the translates along a finite set $F$ there is a fixed proportion for which these coordinates are different, and they
contribute independent information.

:::{prf:proposition} Pinsker algebra of a product with a Bernoulli action
:label: prop-pinsker-algebra-of-a-bernoulli-product

Let $G$ be a countable amenable group that acts on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$, let
$(A,\mathcal{C},\kappa)$ be a probability space, and let $(B,\mathcal{B},\beta)=(A^G,\mathcal{C}^{\otimes G},\kappa^G)$ carry the Bernoulli
action of $G$. Let $\lambda=\mu\otimes\beta$, let $G$ act on $X\times B$ by $g(x,b)=(gx,gb)$, and let $\mathcal{X}=\{C\times
B:C\in\mathcal{A}\}$.

1. If $\xi$ is a countable partition of $X\times B$ with $H_\lambda(\xi\mid\mathcal{X})>0$, then $h_\lambda(G,\xi)>0$.
1. The Pinsker algebra $\Pi_\lambda(G)$ consists of the sets in $\mathcal{A}\otimes\mathcal{B}$ that are equal almost everywhere to a set
   $C\times B$ with $C\in\Pi_\mu(G)$.
1. The Bernoulli action of $G$ on $(B,\beta)$ has completely positive entropy.
1. If $h_\mu(G)=0$, then $\Pi_\lambda(G)$ and $\mathcal{X}$ are equal modulo null sets.
:::

:::{prf:proof}
For $D\subseteq G$ let $\mathcal{B}_D$ be the $\sigma$-algebra on $B$ that is generated by the coordinates $b\mapsto b_h$ with $h\in D$, and
let $\mathcal{A}\otimes\mathcal{B}_D$ be the $\sigma$-algebra on $X\times B$ that is generated by the sets $C\times M$ with
$C\in\mathcal{A}$ and $M\in\mathcal{B}_D$. In particular $\mathcal{A}\otimes\mathcal{B}_{\varnothing}=\mathcal{X}$. Since
$(gb)_h=b_{g^{-1}h}$, the preimages of the sets in $\mathcal{A}\otimes\mathcal{B}_D$ under $g\in G$ are the sets in
$\mathcal{A}\otimes\mathcal{B}_{g^{-1}D}$. For $D=\varnothing$ this says that $g^{-1}(\mathcal{X})=\mathcal{X}$.

*Conditional entropies.* Let $D,E\subseteq G$ be disjoint, and let $\rho$ be a finite partition of $X\times B$ whose atoms belong to
$\mathcal{A}\otimes\mathcal{B}_D$. We claim that

$$
H_\lambda(\rho\mid\mathcal{A}\otimes\mathcal{B}_E)=H_\lambda(\rho\mid\mathcal{X}) .
$$ (eq-unused-bernoulli-coordinates)

Let $R$ be an atom of $\rho$, and for $x\in X$ let $R_x=\{b\in B:(x,b)\in R\}$. This set belongs to $\mathcal{B}_D$, and the function
$x\mapsto\beta(R_x)$ is measurable. The $\sigma$-algebras $\mathcal{B}_D$ and $\mathcal{B}_E$ are independent for $\beta$, because the
coordinates are independent ({prf:ref}`thm-independent-variables-and-products`(2) and {prf:ref}`prop-independent-blocks`; if $D$ or $E$ is
empty this is trivial). For $C\in\mathcal{A}$ and $M\in\mathcal{B}_E$ we therefore get from Tonelli's theorem ({prf:ref}`thm-tonelli`)

$$
\begin{aligned}
\lambda(R\cap(C\times M))&=\int_C\beta(R_x\cap M)\,d\mu(x)=\int_C\beta(R_x)\beta(M)\,d\mu(x)\\
&=\int_{C\times M}\beta(R_x)\,d\lambda(x,b) .
\end{aligned}
$$

The sets $C\times M$ are closed under intersections and generate $\mathcal{A}\otimes\mathcal{B}_E$. So, by
{prf:ref}`thm-uniqueness-of-measures`, the outer terms are equal for every set of $\mathcal{A}\otimes\mathcal{B}_E$ in the place of $C\times
M$. Hence the function $(x,b)\mapsto\beta(R_x)$, which is $\mathcal{X}$-measurable, is the conditional probability of $R$ given
$\mathcal{A}\otimes\mathcal{B}_E$, and also the one given $\mathcal{X}$. This proves {eq}`eq-unused-bernoulli-coordinates`.

(1) Since $H_\lambda(\xi\mid\mathcal{X})>0$, there is an atom $Q$ of $\xi$ that is not equal almost everywhere to a set in $\mathcal{X}$
({prf:ref}`thm-conditional-entropy-zero`). By {prf:ref}`prop-rules-for-the-entropy-rate-of-a-partition`(1) we may replace $\xi$ by the
partition $\{Q,(X\times B)\setminus Q\}$, for which $H_\lambda(\,\cdot\mid\mathcal{X})>0$ by the same theorem. So let $\xi$ be finite, and
let $d=H_\lambda(\xi\mid\mathcal{X})>0$. The union of the $\sigma$-algebras $\mathcal{A}\otimes\mathcal{B}_D$ over the nonempty finite sets
$D\subseteq G$ is an algebra that generates $\mathcal{A}\otimes\mathcal{B}$. By {prf:ref}`prop-partitions-in-an-algebra` there are a
nonempty finite set $D\subseteq G$ and a finite partition $\rho$ with atoms in $\mathcal{A}\otimes\mathcal{B}_D$ such that

$$
H_\lambda(\xi\mid\rho)<\tfrac d4\qquad\text{and}\qquad H_\lambda(\rho\mid\xi)<\tfrac d4 .
$$

The chain rule and {prf:ref}`thm-conditional-entropy-decreases` give $d\leq H_\lambda(\rho\vee\xi\mid\mathcal{X})\leq
H_\lambda(\rho\mid\mathcal{X})+H_\lambda(\xi\mid\rho)$, and so $H_\lambda(\rho\mid\mathcal{X})>\frac34d$.

Let $J=\{g_1,\dots,g_m\}$ be a set of $m$ elements of $G$ such that the sets $g_1^{-1}D,\dots,g_m^{-1}D$ are disjoint. The atoms of
$g_j^{-1}\rho$ belong to $\mathcal{A}\otimes\mathcal{B}_{g_j^{-1}D}$. Let $E_j=g_1^{-1}D\cup\dots\cup g_{j-1}^{-1}D$. By the chain rule,
{prf:ref}`thm-conditional-entropy-decreases`, and {eq}`eq-unused-bernoulli-coordinates`,

$$
H_\lambda(\rho^J\mid\mathcal{X})\geq\sum_{j=1}^mH_\lambda\big(g_j^{-1}\rho\bigm|\mathcal{A}\otimes\mathcal{B}_{E_j}\big)
=\sum_{j=1}^mH_\lambda(g_j^{-1}\rho\mid\mathcal{X})=m\,H_\lambda(\rho\mid\mathcal{X}) .
$$

The last equation holds by {prf:ref}`lem-sigma-algebras-modulo-null-sets`(3), because $g_j^{-1}(\mathcal{X})=\mathcal{X}$. On the other hand
$H_\lambda(\rho^J\mid\mathcal{X})\leq H_\lambda(\xi^J\mid\mathcal{X})+H_\lambda(\rho^J\mid\xi^J)$ by the chain rule and
{prf:ref}`thm-conditional-entropy-decreases`, and $H_\lambda(\rho^J\mid\xi^J)\leq m\,H_\lambda(\rho\mid\xi)$ by
{prf:ref}`lem-partitions-along-finite-sets`(4). Hence

$$
H_\lambda(\xi^J)\geq H_\lambda(\xi^J\mid\mathcal{X})\geq m\big(H_\lambda(\rho\mid\mathcal{X})-H_\lambda(\rho\mid\xi)\big)\geq\tfrac12\,m\,d .
$$

Now let $F\subseteq G$ be finite and not empty, and let $J$ be a maximal subset of $F$ for which the sets $g^{-1}D$ with $g\in J$ are
disjoint. For every $f\in F$ there is $g\in J$ with $f^{-1}D\cap g^{-1}D\neq\varnothing$. So $f^{-1}c=g^{-1}c'$ with $c,c'\in D$, and
$f=c\,c'^{-1}g\in DD^{-1}J$. Hence $|F|\leq|DD^{-1}|\,|J|$, and

$$
\frac1{|F|}\,H_\lambda(\xi^F)\geq\frac1{|F|}\,H_\lambda(\xi^J)\geq\frac{|J|\,d}{2|F|}\geq\frac d{2|DD^{-1}|} .
$$

The right-hand side does not depend on $F$. So $h_\lambda(G,\xi)\geq d/(2|DD^{-1}|)>0$.

(2) The projection $p\colon X\times B\to X$ is a factor map ({prf:ref}`prop-rules-for-factor-maps-of-actions`(6)), and $p^{-1}(C)=C\times
B$. If $C\in\Pi_\mu(G)$, then $C\times B$ and all sets that are equal to it almost everywhere belong to $\Pi_\lambda(G)$ by
{prf:ref}`prop-properties-of-the-pinsker-algebra-of-an-action`(4) and (1). Conversely, let $Q\in\Pi_\lambda(G)$, and let $\xi$ be the
partition into $Q$ and its complement. By (1) we have $H_\lambda(\xi\mid\mathcal{X})=0$. So $Q$ is equal almost everywhere to a set $C\times
B$ with $C\in\mathcal{A}$ ({prf:ref}`thm-conditional-entropy-zero`). This set belongs to $\Pi_\lambda(G)$, and hence $C\in\Pi_\mu(G)$.

(3) We apply (2) to the action of $G$ on a space $X$ with a single point. If $M\in\Pi_\beta(G)$, then $X\times M\in\Pi_\lambda(G)$ by
{prf:ref}`prop-properties-of-the-pinsker-algebra-of-an-action`(4) for the projection to $B$. So $X\times M$ is equal almost everywhere to
$\varnothing$ or to $X\times B$, and $\beta(M)\in\{0,1\}$.

(4) By {prf:ref}`prop-properties-of-the-pinsker-algebra-of-an-action`(3) we have $\Pi_\mu(G)=\mathcal{A}$. So this is a case of (2).
:::

For the group of the integers the Pinsker $\sigma$-algebra of the product of two arbitrary actions on separable probability spaces is known;
see also {prf:ref}`thm-pinsker-sigma-algebra-of-a-product`.

:::{prf:corollary} Cancellation of Bernoulli factors
:label: cor-cancellation-of-bernoulli-factors

Let $G$ be a countable amenable group that acts on two standard probability spaces $(X,\mu)$ and $(X',\mu')$ by Borel maps that preserve the
measures, and let both actions have the entropy $0$. Let $(B,\beta)$ and $(B',\beta')$ be spaces with Bernoulli actions of $G$, whose bases
may be different. If the actions of $G$ on $X\times B$ and on $X'\times B'$ are isomorphic modulo null sets, then the actions on $X$ and on
$X'$ are isomorphic modulo null sets.
:::

:::{prf:proof}
Let $Z=X\times B$ and $Z'=X'\times B'$, with the Pinsker algebras $\Pi$ and $\Pi'$, let $\theta\colon Z\to Z'$ be an isomorphism modulo null
sets, and let $p\colon Z\to X$ and $p'\colon Z'\to X'$ be the projections. By {prf:ref}`prop-pinsker-algebra-of-a-bernoulli-product`(4) the
$\sigma$-algebra of the preimages of the Borel sets of $X$ under $p$ is equal to $\Pi$ modulo null sets, and the corresponding statement
holds for $p'$ and $\Pi'$. By {prf:ref}`prop-properties-of-the-pinsker-algebra-of-an-action`(4) the $\sigma$-algebras $\theta^{-1}(\Pi')$
and $\Pi$ are equal modulo null sets. So the preimages of the Borel sets of $X$ under $p$ and those of the Borel sets of $X'$ under
$p'\circ\theta$ form $\sigma$-algebras that are equal modulo null sets. The maps $p$ and $p'\circ\theta$ are factor maps, and $X$ and $X'$
are standard Borel spaces. So {prf:ref}`cor-comparison-of-factors-of-actions`(2) gives an isomorphism modulo null sets.
:::

(sec-eaa-rokhlin)=
## Rokhlin entropy

For the following notion the group need not be amenable.

:::{prf:definition} Rokhlin entropy
:label: def-rokhlin-entropy

Let a countable group $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$. The *Rokhlin entropy* of
the action is

$$
h^{\mathrm{Rok}}_\mu(G)=\inf\{H_\mu(\xi):\xi\text{ is a generating countable partition of }X\}\in[0,\infty],
$$

with the value $\infty$ if there is no generating countable partition.
:::

For actions that are not ergodic there is another definition in use, in which $H_\mu(\xi)$ is replaced by the conditional entropy of $\xi$
given the $\sigma$-algebra $\mathcal{I}$ of the invariant sets, and in which $\mathcal{S}_G(\xi)$ and $\mathcal{I}$ together have to
generate $\mathcal{A}$ modulo null sets. For ergodic actions $\mathcal{I}$ is trivial, and the two definitions agree. For the trivial action
on the unit interval they do not ({prf:ref}`ex-entropy-of-actions-of-amenable-groups`(4)).

:::{prf:lemma} Countable joins of small entropy
:label: lem-countable-joins-of-partitions

Let $\xi_1,\xi_2,\dots$ be countable partitions of a probability space $(X,\mathcal{A},\mu)$ with $\sum_{n=1}^\infty H_\mu(\xi_n)<\infty$.
Then there is a countable partition $\xi$ of $X$ with

$$
H_\mu(\xi)\leq\sum_{n=1}^\infty H_\mu(\xi_n)
$$

such that $\sigma(\xi)$ is contained in the $\sigma$-algebra generated by the $\sigma$-algebras $\sigma(\xi_n)$ with $n\geq1$, and such that
the two are equal modulo null sets.
:::

:::{prf:proof}
Let $s=\sum_nH_\mu(\xi_n)$, let $\zeta_n=\xi_1\vee\dots\vee\xi_n$, and let $\mathcal{T}$ be the $\sigma$-algebra generated by the
$\sigma$-algebras $\sigma(\xi_n)$. For $x\in X$ let $C_n(x)$ be the atom of $\zeta_n$ that contains $x$. These sets decrease with $n$. Let
$C(x)=\bigcap_nC_n(x)$, that is, the set of the points $y$ with $\xi_n(y)=\xi_n(x)$ for all $n$. It belongs to $\mathcal{T}$. The functions
$I_n(x)=-\log\mu(C_n(x))\in[0,\infty]$ increase with $n$, and

$$
\int I_n\,d\mu=H_\mu(\zeta_n)\leq\sum_{k=1}^nH_\mu(\xi_k)\leq s
$$

by {prf:ref}`cor-subadditivity-of-entropy`. By the monotone convergence theorem ({prf:ref}`thm-integral-monotone-convergence`) the function
$I=\sup_nI_n$ satisfies $\int I\,d\mu\leq s<\infty$. So $I(x)<\infty$ for almost every $x$. Since $\mu(C(x))=\lim_n\mu(C_n(x))$, we have
$I(x)=-\log\mu(C(x))$, and so $\mu(C(x))>0$ for almost every $x$.

Any two of the sets $C(x)$ are equal or disjoint. So there are only countably many different ones among them that have positive measure. Let
$C^1,C^2,\dots$ be these sets. The set $N=X\setminus\bigcup_jC^j$ is a null set in $\mathcal{T}$. Let $\xi$ be the partition with the atoms
$N$ and $C^1,C^2,\dots$. Then $\sigma(\xi)\subseteq\mathcal{T}$ and $H_\mu(\xi)=\int I\,d\mu\leq s$. For every $n$ the partition $\xi_n$ is
constant on each $C^j$. So every set $A\in\sigma(\xi_n)$ is, up to a subset of $N$, a union of sets $C^j$, and it is equal almost everywhere
to a set in $\sigma(\xi)$. By {prf:ref}`lem-sigma-algebras-modulo-null-sets`(1) the same holds for every set in $\mathcal{T}$.
:::

:::{prf:proposition} Actions of Rokhlin entropy zero
:label: prop-zero-rokhlin-entropy

Let a countable group $G$ act on a probability space $(X,\mathcal{A},\mu)$ by measurable maps that preserve $\mu$.

1. Actions of $G$ that are isomorphic modulo null sets have the same Rokhlin entropy.
1. If $G$ is amenable, then $h_\mu(G)\leq h^{\mathrm{Rok}}_\mu(G)$. In particular $h_\mu(G)=0$ if $h^{\mathrm{Rok}}_\mu(G)=0$.
1. Let $\mathcal{D}\subseteq\mathcal{A}$ be a countable algebra of sets that is dense. Then $h^{\mathrm{Rok}}_\mu(G)=0$ if and only if for
   every finite set $\mathcal{E}\subseteq\mathcal{D}$ and every $\varepsilon>0$ there are a finite partition $\rho$ of $X$ with atoms in
   $\mathcal{D}$ and with $H_\mu(\rho)<\varepsilon$, and a finite set $F\subseteq G$, such that for every $E\in\mathcal{E}$ there is
   $E'\in\sigma(\rho^F)$ with $\mu(E\mathbin{\triangle}E')<\varepsilon$.
1. For every $n$ in a countable set $N$ let $\pi_n$ be a factor map from the action on $X$ to an action of $G$ on a probability space
   $(X_n,\mathcal{A}_n,\mu_n)$, by measurable maps that preserve $\mu_n$, with the Rokhlin entropy $0$. Suppose that every set in
   $\mathcal{A}$ is equal almost everywhere to a set in the $\sigma$-algebra generated by the sets $\pi_n^{-1}(C)$ with $n\in N$ and
   $C\in\mathcal{A}_n$. Then $h^{\mathrm{Rok}}_\mu(G)=0$. In particular the product of two actions of Rokhlin entropy $0$ has the Rokhlin
   entropy $0$.
:::

:::{prf:proof}
For a countable partition $\xi$ of $X$ let $\mathcal{T}(\xi)$ be the set of the sets in $\mathcal{A}$ that are equal almost everywhere to a
set in $\mathcal{S}_G(\xi)$. By {prf:ref}`lem-sigma-algebras-modulo-null-sets`(1) and {prf:ref}`lem-partitions-along-finite-sets`(5) this is
a $\sigma$-algebra, and $g^{-1}(A)\in\mathcal{T}(\xi)$ for $A\in\mathcal{T}(\xi)$ and $g\in G$. The partition $\xi$ is generating if and
only if $\mathcal{T}(\xi)=\mathcal{A}$.

Let $\pi$ be a factor map from the action on $X$ to an action on $(Y,\mathcal{B},\nu)$, and let $\zeta$ be a generating countable partition
of $Y$. If $\mathcal{T}(\xi)$ contains $\pi^{-1}(C)$ for every $C\in\sigma(\zeta)$, then it contains $\pi^{-1}(C)$ for every
$C\in\mathcal{B}$. In fact, the sets $C\in\mathcal{B}$ with $\pi^{-1}(C)\in\mathcal{T}(\xi)$ form a $\sigma$-algebra that contains the null
sets of $\nu$. It contains $g^{-1}(C)$ for $C\in\sigma(\zeta)$, because $\pi^{-1}(g^{-1}(C))$ is equal to $g^{-1}(\pi^{-1}(C))$ almost
everywhere. So it contains $\mathcal{S}_G(\zeta)$ and all sets in $\mathcal{B}$ that are equal to a set in $\mathcal{S}_G(\zeta)$ almost
everywhere. We denote this observation by $(*)$.

(1) Let $(\pi,\psi)$ be an isomorphism modulo null sets between the action on $X$ and an action on $Y$, and let $\zeta$ be a generating
countable partition of $Y$. By $(*)$ for $\xi=\pi^{-1}\zeta$ the $\sigma$-algebra $\mathcal{T}(\pi^{-1}\zeta)$ contains $\pi^{-1}(C)$ for
every measurable $C\subseteq Y$. For $A\in\mathcal{A}$ the set $\pi^{-1}(\psi^{-1}(A))$ is equal to $A$ almost everywhere. So
$\pi^{-1}\zeta$ is generating, and it has the same entropy as $\zeta$. The other inequality follows by symmetry.

(2) By {prf:ref}`prop-properties-of-the-entropy-of-an-amenable-group-action`(2) we have $h_\mu(G)\leq H_\mu(\xi)$ for every generating
countable partition $\xi$.

(3) Suppose that $h^{\mathrm{Rok}}_\mu(G)=0$, and let $\mathcal{E}$ and $\varepsilon$ be given. Let $\xi=(A_i)_{i\in\mathbb{N}}$ be a
generating countable partition with $H_\mu(\xi)<\varepsilon$, where some atoms may be empty. For $m\in\mathbb{N}$ let $\xi^{(m)}$ be the
finite partition with the atoms $A_0,\dots,A_{m-1}$ and $\bigcup_{i\geq m}A_i$. The $\sigma$-algebras $\sigma((\xi^{(m)})^F)$ with
$m\in\mathbb{N}$ and with finite sets $F\subseteq G$ are directed by inclusion. So their union is an algebra, and it generates
$\mathcal{S}_G(\xi)$. By {prf:ref}`lem-sigma-algebras-modulo-null-sets`(2) it is dense. Hence there are $m$ and a nonempty finite set $F$
such that every $E\in\mathcal{E}$ satisfies $\mu(E\mathbin{\triangle}E'')<\frac\varepsilon2$ for some $E''\in\sigma((\xi^{(m)})^F)$. We have
$H_\mu(\xi^{(m)})\leq H_\mu(\xi)<\varepsilon$. By {prf:ref}`lem-sigma-algebras-modulo-null-sets`(2) again every set in $\mathcal{A}$ is
equal almost everywhere to a set in $\sigma(\mathcal{D})$. So {prf:ref}`prop-partitions-in-an-algebra` gives, for every $\delta>0$, a finite
partition $\rho$ with atoms in $\mathcal{D}$ and with the same index set $I$ as $\xi^{(m)}$ such that $\mu(\{\rho\neq\xi^{(m)}\})<\delta$
and $H_\mu(\rho\mid\xi^{(m)})<\delta$. If $\delta$ is small, then

$$
H_\mu(\rho)\leq H_\mu(\xi^{(m)})+H_\mu(\rho\mid\xi^{(m)})<\varepsilon\qquad\text{and}\qquad|F|\,\delta<\tfrac\varepsilon2 .
$$

For $E\in\mathcal{E}$ let $M\subseteq I^F$ be a set with $E''=\{x:(\xi^{(m)})^F(x)\in M\}$, and let $E'=\{x:\rho^F(x)\in M\}$. A point of
$E'\mathbin{\triangle}E''$ belongs to $g^{-1}(\{\rho\neq\xi^{(m)}\})$ for some $g\in F$. So
$\mu(E'\mathbin{\triangle}E'')\leq|F|\,\delta<\frac\varepsilon2$ and $\mu(E\mathbin{\triangle}E')<\varepsilon$.

Conversely, suppose that the condition holds, and let $\mathcal{D}=\{D_1,D_2,\dots\}$, where repetitions are allowed. For every $m\geq1$
there are a finite partition $\rho_m$ with $H_\mu(\rho_m)<2^{-m}$, a finite set $F_m\subseteq G$, and sets $D_{1,m},\dots,D_{m,m}$ in
$\sigma(\rho_m^{F_m})$ with $\mu(D_j\mathbin{\triangle}D_{j,m})<2^{-m}$ for $1\leq j\leq m$. Let $m_0\geq1$. By
{prf:ref}`lem-countable-joins-of-partitions` there is a countable partition $\xi$ with $H_\mu(\xi)\leq\sum_{m\geq m_0}2^{-m}=2^{1-m_0}$ such
that every set in $\sigma(\rho_m)$ with $m\geq m_0$ is equal almost everywhere to a set in $\sigma(\xi)$. So $\mathcal{T}(\xi)$ contains
$\sigma(\rho_m^{F_m})$ for every $m\geq m_0$, and in particular $D_{j,m}$ for $m\geq\max(j,m_0)$. For $m\to\infty$ the functions
$1_{D_{j,m}}$ converge to $1_{D_j}$ in $L^1$. By {prf:ref}`lem-sigma-algebras-modulo-null-sets`(1), applied to
$\mathcal{G}=\mathcal{T}(\xi)$, the set $D_j$ belongs to $\mathcal{T}(\xi)$. So $\mathcal{T}(\xi)\supseteq\sigma(\mathcal{D})$, and
$\mathcal{T}(\xi)=\mathcal{A}$ by {prf:ref}`lem-sigma-algebras-modulo-null-sets`(2). Hence $h^{\mathrm{Rok}}_\mu(G)\leq2^{1-m_0}$ for every
$m_0$.

(4) Let $\varepsilon>0$, and let $(\varepsilon_n)_{n\in N}$ be positive numbers with $\sum_n\varepsilon_n\leq\varepsilon$. For every $n\in
N$ let $\zeta_n$ be a generating countable partition of $X_n$ with $H_{\mu_n}(\zeta_n)<\varepsilon_n$. By
{prf:ref}`lem-countable-joins-of-partitions`, where missing partitions are replaced by partitions with one atom, there is a countable
partition $\xi$ of $X$ with $H_\mu(\xi)\leq\varepsilon$ such that every set in $\sigma(\pi_n^{-1}\zeta_n)$ with $n\in N$ is equal almost
everywhere to a set in $\sigma(\xi)$. By $(*)$ the $\sigma$-algebra $\mathcal{T}(\xi)$ contains $\pi_n^{-1}(C)$ for all $n\in N$ and
$C\in\mathcal{A}_n$. So $\mathcal{T}(\xi)=\mathcal{A}$, and $h^{\mathrm{Rok}}_\mu(G)\leq\varepsilon$. For the product of two actions we take
the two projections, which are factor maps ({prf:ref}`prop-rules-for-factor-maps-of-actions`(6)).
:::

For free actions of an infinite amenable group the two entropies agree. We state this theorem without proof; it is not used on this page.

:::{prf:theorem} Rokhlin entropy of free actions of amenable groups
:label: thm-rokhlin-entropy-of-amenable-group-actions

Let $G$ be a countably infinite amenable group that acts on a standard probability space $(X,\mu)$ by Borel maps that preserve $\mu$.
Suppose that, for every $g\in G$ with $g\neq e$, $gx\neq x$ for almost every $x\in X$. Then $h^{\mathrm{Rok}}_\mu(G)=h_\mu(G)$.
:::

(sec-eaa-extensions)=
## Extensions of Rokhlin entropy zero

An extension $Z$ of an action on $X$ adds an observable $f$ to the points of $X$. Suppose that $f$ does not change if one moves along
certain elements of $G$ that depend only on the point of $X$, and that every orbit offers infinitely many such moves. Then it is enough to
record $f$ on a small part of $X$ that can be reached from everywhere by these moves. In this way the extension needs only partitions of
arbitrarily small entropy.

:::{prf:proposition} Extensions of Rokhlin entropy zero
:label: prop-zero-rokhlin-entropy-of-extensions

Let a countable group $G$ act on standard probability spaces $(X,\mu)$ and $(Z,\lambda)$ by Borel maps that preserve the measures, let
$\pi\colon Z\to X$ be a factor map, and let the action on $X$ have the Rokhlin entropy $0$. For every $g\in G$ let $D_g\subseteq X$ be a
Borel set such that

$$
\mathcal{K}=\{(gx,x):g\in G,\ x\in D_g\}
$$

is an equivalence relation on $X$, and let the class of almost every $x\in X$ be infinite. Let $Y$ be a standard Borel space, and let
$f\colon Z\to Y$ be a Borel map with the following properties:

- (a) for every $g\in G$ we have $f(gz)=f(z)$ for almost every $z\in Z$ with $\pi(z)\in D_g$;
- (b) every Borel set of $Z$ is equal almost everywhere to a set in the $\sigma$-algebra that is generated by the sets $\pi^{-1}(C)$ with a
  Borel set $C\subseteq X$ and the sets $\{z\in Z:f(gz)\in M\}$ with $g\in G$ and a Borel set $M\subseteq Y$.

Then the action on $Z$ has the Rokhlin entropy $0$, that is, it has generating countable partitions of arbitrarily small entropy.
:::

:::{prf:proof}
The relation $\mathcal{K}$ is the union of the countably many Borel sets $\{(y,x)\in X\times X:x\in D_g,\ y=gx\}$. So it is a Borel set, and
$\mathcal{K}$ is a countable Borel equivalence relation. It is contained in the orbit equivalence relation of $G$ on $X$, which preserves
$\mu$ by {prf:ref}`prop-criteria-for-pmp-equivalence-relations`(1). By part (2) of the same proposition $\mathcal{K}$ preserves $\mu$. So
{prf:ref}`prop-small-complete-sections`(2) gives, for every $\delta>0$, a Borel set $S\subseteq X$ with $\mu(S)<\delta$ that meets every
class of $\mathcal{K}$.

Let $\varepsilon>0$. Let $\zeta$ be a generating countable partition of $X$ with $H_\mu(\zeta)<\frac\varepsilon2$, and let $M_1,M_2,\dots$
be Borel sets that generate the Borel sets of $Y$ ({prf:ref}`prop-countably-generated`(3)). For every $m\geq1$ let $\delta_m>0$ be such that
$\varphi(t)+\varphi(1-t)<\varepsilon2^{-m-1}$ for $0\leq t<\delta_m$; this is possible because $\varphi$ is continuous with
$\varphi(0)=\varphi(1)=0$ ({prf:ref}`lem-entropy-function`(1)). Let $S_m\subseteq X$ be a Borel set with $\mu(S_m)<\delta_m$ that meets
every class of $\mathcal{K}$, and let

$$
Q_m=\{z\in Z:\pi(z)\in S_m,\ f(z)\in M_m\} .
$$

Since $\lambda(Q_m)\leq\mu(S_m)<\delta_m$, the partition $\{Q_m,Z\setminus Q_m\}$ has an entropy less than $\varepsilon2^{-m-1}$. By
{prf:ref}`lem-countable-joins-of-partitions` there is a countable partition $\xi$ of $Z$ with
$H_\lambda(\xi)\leq\frac\varepsilon2+\sum_{m\geq1}\varepsilon2^{-m-1}=\varepsilon$ such that the sets of $\sigma(\pi^{-1}\zeta)$ and the
sets $Q_m$ are equal almost everywhere to sets in $\sigma(\xi)$. We show that $\xi$ is generating.

Let $\mathcal{T}$ be the set of the Borel sets of $Z$ that are equal almost everywhere to a set in $\mathcal{S}_G(\xi)$. This is a
$\sigma$-algebra ({prf:ref}`lem-sigma-algebras-modulo-null-sets`(1)), and it contains the preimages under the elements of $G$ of its members
({prf:ref}`lem-partitions-along-finite-sets`(5)). It contains $\pi^{-1}(C)$ for $C\in\sigma(\zeta)$ and hence for
$C\in\mathcal{S}_G(\zeta)$, because $\pi^{-1}(g^{-1}(C))=g^{-1}(\pi^{-1}(C))$ almost everywhere for $g\in G$. Since $\zeta$ is generating,
and since $\pi^{-1}$ of a null set is a null set, $\mathcal{T}$ contains $\pi^{-1}(C)$ for every Borel set $C\subseteq X$.

Let $m\geq1$, and let $g_1,g_2,\dots$ be an enumeration of $G$, with repetitions if $G$ is finite. For $j\geq1$ let $U_j=\{x\in
D_{g_j}:g_jx\in S_m\}$. For every $x\in X$ the class of $x$ contains a point $y\in S_m$. Since $(y,x)\in\mathcal{K}$, there is $g\in G$ with
$x\in D_g$ and $y=gx$. So the sets $U_j$ cover $X$. Let $V_j=U_j\setminus(U_1\cup\dots\cup U_{j-1})$, which gives a partition of $X$ into
Borel sets. For almost every $z\in\pi^{-1}(V_j)$ we have $\pi(g_jz)=g_j\pi(z)\in S_m$ and, by (a), $f(g_jz)=f(z)$. For these $z$ the
conditions $f(z)\in M_m$ and $g_jz\in Q_m$ are equivalent. Therefore

$$
f^{-1}(M_m)=\bigcup_{j\geq1}\big(\pi^{-1}(V_j)\cap g_j^{-1}(Q_m)\big)
$$

almost everywhere, and $f^{-1}(M_m)\in\mathcal{T}$. The sets $M\subseteq Y$ with $f^{-1}(M)\in\mathcal{T}$ form a $\sigma$-algebra. So
$f^{-1}(M)\in\mathcal{T}$ for every Borel set $M\subseteq Y$, and then $\mathcal{T}$ contains also the sets $\{z:f(gz)\in
M\}=g^{-1}(f^{-1}(M))$ with $g\in G$. By (b) every Borel set of $Z$ belongs to $\mathcal{T}$. So $\xi$ is generating, and the Rokhlin
entropy is at most $\varepsilon$.
:::

:::{prf:proposition} Small generating partitions for skew products
:label: prop-small-generators-for-skew-products

Let $G$ and $\Gamma$ be countable groups, and let $G$ act on a standard probability space $(X,\mu)$ by Borel maps that preserve $\mu$, with
the Rokhlin entropy $0$. Let $c\colon G\times X\to\Gamma$ be a strict cocycle of this action, and suppose that for almost every $x\in X$ the
set

$$
\{gx:g\in G,\ c(g,x)=e\}
$$

is infinite. Let $\Gamma$ act on a standard probability space $(Y,\nu)$ by Borel maps that preserve $\nu$. Then the skew product
$g(x,y)=(gx,c(g,x)y)$ on $(X\times Y,\mu\otimes\nu)$ has the Rokhlin entropy $0$, that is, it has generating countable partitions of
arbitrarily small entropy. If $G$ is amenable, then its entropy $h_{\mu\otimes\nu}(G)$ is $0$.
:::

:::{prf:proof}
We apply {prf:ref}`prop-zero-rokhlin-entropy-of-extensions` to $Z=X\times Y$, to the projection $\pi\colon Z\to X$, which is a factor map by
{prf:ref}`prop-skew-product-preserves-the-measure`(1), to the sets $D_g=\{x\in X:c(g,x)=e\}$, and to the map $f(x,y)=y$. The set
$\mathcal{K}$ consists of the pairs $(gx,x)$ with $c(g,x)=e$. It is an equivalence relation: we have $c(e,x)=e$; if $c(g,x)=e$, then
$c(g^{-1},gx)=c(g,x)^{-1}=e$ by {prf:ref}`prop-strict-cocycles`(1); and if $c(g,x)=e$ and $c(h,gx)=e$, then $c(hg,x)=c(h,gx)c(g,x)=e$. By
hypothesis the class of almost every point is infinite. If $x\in D_g$, then $f(g(x,y))=c(g,x)y=y=f(x,y)$, which is (a). The sets $C\times Y$
and $X\times M$ generate the Borel sets of $X\times Y$, which is (b). The last assertion is {prf:ref}`prop-zero-rokhlin-entropy`(2).
:::

Every cocycle is equal to a strict one up to null sets ({prf:ref}`prop-strict-cocycles`(2)). If $gx\neq x$ for all $x\in X$ and all $g\neq
e$, then $c$ belongs to a cocycle $\widetilde{c}$ of the orbit equivalence relation (compare
{prf:ref}`prop-relation-cocycle-of-a-free-action`), and the set in the hypothesis is the class of $x$ for the relation
$\widetilde{c}(y,x)=e$, the kernel of $\widetilde{c}$. No hypothesis is made on the action of $\Gamma$. For example, $\Gamma$ may act
trivially on $[0,1]$ ({prf:ref}`ex-entropy-of-actions-of-amenable-groups`(4)).

(sec-eaa-gaussian)=
## Gaussian actions

The next theorem is given here without proof. The arguments of its source rest on the theorem that free actions of positive Rokhlin entropy
have Bernoulli actions among their factors, and on parts of the proof of that theorem.

:::{prf:theorem} Rokhlin entropy of Gaussian actions
:label: thm-rokhlin-entropy-of-gaussian-actions

Let $G$ be a countably infinite group, and let $o$ be an orthogonal representation of $G$ on a separable real Hilbert space whose
complexification $o_{\mathbb{C}}$ is disjoint from the regular representation of $G$. Let $G$ act on a standard probability space $(X,\mu)$
by Borel maps that preserve $\mu$ such that the action, with a suitable Gaussian family, is a Gaussian action of $o$. If the orbit
$\{gx:g\in G\}$ of almost every $x\in X$ is infinite, then the action has the Rokhlin entropy $0$.
:::

It is enough to suppose that no nonzero subrepresentation of $o$ is equivalent to a subrepresentation of the regular representation on the
real Hilbert space $\ell^2(G,\mathbb{R})$. This follows from the hypothesis of the theorem, because an equivalence of orthogonal
subrepresentations extends to an equivalence of their complexifications. The condition on the orbits is needed for the Rokhlin entropy as it
is defined here: the trivial representation on $\mathbb{R}$ has a complexification that is disjoint from the regular representation, since
$G$ is infinite, and the trivial action on $\mathbb{R}$ with a Gaussian measure is a Gaussian action of it. This action has no generating
countable partition.

:::{prf:corollary} A mixing Gaussian action of Rokhlin entropy zero
:label: cor-mixing-gaussian-action-of-rokhlin-entropy-zero

Let $G$ be a countably infinite group. An action of $G$ with the properties (1)–(4) of
{prf:ref}`cor-mixing-gaussian-action-disjoint-from-the-regular-representation` that is a Gaussian action as described at the end of this
corollary has the Rokhlin entropy $0$. If $G$ is amenable, then its entropy is $0$. In particular $G$ has an action on an atomless standard
probability space that is mixing of order $k$ for every $k\in\mathbb{N}$, has the Rokhlin entropy $0$, and satisfies, for every $g\in G$
with $g\neq e$, $gx\neq x$ for almost every $x$.
:::

:::{prf:proof}
Let $o$ be the orthogonal representation whose complexification is equivalent to the representation $\sigma$ of that corollary. The
representation $\sigma$ is disjoint from the regular representation. For almost every $x$ we have $gx\neq x$ for all $g\neq e$, because $G$
is countable. For such $x$ the points $gx$ with $g\in G$ are different, and the orbit of $x$ is infinite. So
{prf:ref}`thm-rokhlin-entropy-of-gaussian-actions` applies. The second assertion is {prf:ref}`prop-zero-rokhlin-entropy`(2).
:::

(sec-eaa-space)=
## The space of actions

Let $(X,\mu)$ be a standard probability space. We use the notation of [](#sec-automorphism-group-of-a-probability-space). In particular
$\mathrm{MALG}_\mu$ is the metric space of the classes of the Borel sets of $X$, $\operatorname{Aut}(X,\mu)$ carries the weak topology, and
$\operatorname{Act}_G(X,\mu)$ is the Polish space of the homomorphisms $\alpha\colon G\to\operatorname{Aut}(X,\mu)$
({prf:ref}`prop-space-of-actions-of-a-countable-group`). Every $\alpha$ is given by an action of $G$ on $X$ by Borel maps, and two actions
that give the same $\alpha$ are isomorphic modulo null sets. For $g\in G$ and a Borel set $A$ the class of $g^{-1}(A)$ is
$\alpha(g^{-1})(A)$. We write $h_\mu(\alpha,\xi)$, $h_\mu(\alpha)$, and $h^{\mathrm{Rok}}_\mu(\alpha)$ for the entropies of such an action,
where the group is assumed to be amenable for the first two. They do not depend on the choice of the action by
{prf:ref}`prop-properties-of-the-entropy-of-an-amenable-group-action`(3) and {prf:ref}`prop-zero-rokhlin-entropy`(1); for
$h_\mu(\alpha,\xi)$ this holds because $H_\mu(\xi^F)$ depends only on the classes of the sets $g^{-1}(A)$. A subset of
$\operatorname{Act}_G(X,\mu)$ is *invariant under conjugation* if it contains with $\alpha$ all homomorphisms $g\mapsto S\alpha(g)S^{-1}$
with $S\in\operatorname{Aut}(X,\mu)$. An $F_\sigma$ set is a countable union of closed sets, and an $F_{\sigma\delta}$ set is a countable
intersection of $F_\sigma$ sets.

:::{prf:proposition} Actions of a given entropy
:label: prop-borel-entropy-classes

Let $(X,\mu)$ be a standard probability space, and let $G$ be a countable group.

1. The set of the $\alpha\in\operatorname{Act}_G(X,\mu)$ with $h^{\mathrm{Rok}}_\mu(\alpha)=0$ is a $G_\delta$ set. So is the set of the
   free ergodic actions with this property.
1. Let $G$ be amenable. For $k\geq1$ let $\mathcal{P}_k(X,\mu)\subseteq\mathrm{MALG}_\mu^k$ be the space of the classes of the partitions of
   $X$ with $k$ atoms, some of which may be null sets. On $\operatorname{Act}_G(X,\mu)\times\mathcal{P}_k(X,\mu)$ the function
   $(\alpha,\xi)\mapsto H_\mu(\xi^F)$ is continuous for every finite set $F\subseteq G$, and $(\alpha,\xi)\mapsto h_\mu(\alpha,\xi)$ is
   upper semicontinuous.
1. Let $G$ be amenable. The function $h_\mu\colon\operatorname{Act}_G(X,\mu)\to[0,\infty]$ is a Borel function. For every $c\in[0,\infty)$
   the set $\{\alpha:h_\mu(\alpha)\leq c\}$ is a $G_\delta$ set. For every $a\in[0,\infty]$ the set $\{\alpha:h_\mu(\alpha)=a\}$ is an
   $F_{\sigma\delta}$ set, and for $a=0$ it is a $G_\delta$ set.

All these sets of actions are invariant under conjugation.
:::

:::{prf:proof}
Let $\mathcal{D}$ be the algebra that is generated by a countable family of Borel sets that generates the Borel sets of $X$
({prf:ref}`prop-countably-generated`(3)). It is countable, and it is dense by {prf:ref}`lem-sigma-algebras-modulo-null-sets`(2). For $g\in
G$ the map $\alpha\mapsto\alpha(g^{-1})$ from $\operatorname{Act}_G(X,\mu)$ to $\operatorname{Aut}(X,\mu)$ is continuous, and the map
$(\theta,A)\mapsto\theta(A)$ from $\operatorname{Aut}(X,\mu)\times\mathrm{MALG}_\mu$ to $\mathrm{MALG}_\mu$ is continuous by
{prf:ref}`lem-iterates-of-automorphisms-and-sets`(1). So $(\alpha,A)\mapsto\alpha(g^{-1})(A)$ is continuous. Unions and intersections of two
sets, complements, and the measure are continuous on $\mathrm{MALG}_\mu$ ({prf:ref}`prop-properties-of-the-measure-algebra`(1)).

(1) Let $\mathcal{D}=\{D_1,D_2,\dots\}$, where repetitions are allowed. For $m\geq1$ let $W_m$ be the set of the
$\alpha\in\operatorname{Act}_G(X,\mu)$ for which there are a finite partition $\rho$ of $X$ with atoms in $\mathcal{D}$ and with
$H_\mu(\rho)<2^{-m}$, a finite set $F\subseteq G$, and sets $D'_1,\dots,D'_m\in\sigma(\rho^F)$ with $\mu(D_j\mathbin{\triangle}D'_j)<2^{-m}$
for $1\leq j\leq m$, where $\rho^F$ is formed with an action that belongs to $\alpha$. If a finite set $\mathcal{E}\subseteq\mathcal{D}$ and
$\varepsilon>0$ are given, then the condition of {prf:ref}`prop-zero-rokhlin-entropy`(3) for them holds for all $\alpha\in W_m$ if $m$ is
large. So this proposition shows that $h^{\mathrm{Rok}}_\mu(\alpha)=0$ if and only if $\alpha\in\bigcap_{m\geq1}W_m$. The set $W_m$ is open.
In fact, let $\rho=(R_i)_{i\in I}$ and $F$ be fixed. For subsets $M_1,\dots,M_m$ of $I^F$ the classes of the sets

$$
\{x:\rho^F(x)\in M_j\}=\bigcup_{(i_g)\in M_j}\ \bigcap_{g\in F}g^{-1}(R_{i_g}),\qquad1\leq j\leq m,
$$

depend continuously on $\alpha$. So the set of the $\alpha$ for which their distances from $D_1,\dots,D_m$ are less than $2^{-m}$ is open,
and $W_m$ is a union of such sets. The free ergodic actions form a $G_\delta$ set by {prf:ref}`prop-free-and-ergodic-actions-g-delta`.

(2) For $\xi=(A_1,\dots,A_k)$ we have

$$
H_\mu(\xi^F)=\sum\varphi\Big(\mu\Big(\bigcap_{g\in F}\alpha(g^{-1})(A_{i_g})\Big)\Big),
$$

where the sum runs over the finitely many families $(i_g)_{g\in F}$ in $\{1,\dots,k\}$. This is a continuous function of $(\alpha,\xi)$,
because $\varphi$ is continuous ({prf:ref}`lem-entropy-function`(1)). For $b\in\mathbb{R}$ the set of the pairs with $h_\mu(\alpha,\xi)<b$
is the union over the nonempty finite sets $F\subseteq G$ of the open sets given by $\frac1{|F|}H_\mu(\xi^F)<b$. So $h_\mu(\alpha,\xi)$ is
upper semicontinuous.

(3) Let $\xi_1,\xi_2,\dots$ be an enumeration of the partitions of $X$ with atoms in $\mathcal{D}$ that are indexed by a set $\{1,\dots,k\}$
with $k\geq1$. By {prf:ref}`prop-properties-of-the-entropy-of-an-amenable-group-action`(1) we have $h_\mu(\alpha)=\sup_jh_\mu(\alpha,\xi_j)$
for every $\alpha$. So $h_\mu(\alpha)\leq c$ if and only if $h_\mu(\alpha,\xi_j)<c+\frac1l$ for all $j,l\geq1$. By (2) each of these
conditions defines an open set. Hence the sets $\{h_\mu\leq c\}$ are $G_\delta$ sets, and the sets $\{h_\mu>c\}$ are $F_\sigma$ sets. Since
the intervals $(c,\infty]$ generate the Borel sets of $[0,\infty]$, the function $h_\mu$ is a Borel function. For $0<a\leq\infty$ the set
$\{h_\mu\geq a\}$ is the intersection of the sets $\{h_\mu>c\}$ with rational $c\in[0,a)$, and so it is an $F_{\sigma\delta}$ set. A
$G_\delta$ set of a metrizable space is an $F_{\sigma\delta}$ set, because open sets are $F_\sigma$ sets. So $\{h_\mu=a\}=\{h_\mu\geq
a\}\cap\{h_\mu\leq a\}$ is an $F_{\sigma\delta}$ set for $0<a<\infty$, and also for $a=\infty$. For $a=0$ it is the $G_\delta$ set
$\{h_\mu\leq0\}$.

If $\alpha$ and $\alpha'$ are conjugate, then their actions are isomorphic modulo null sets
({prf:ref}`prop-space-of-actions-of-a-countable-group`(3)), and so they have the same entropy, the same Rokhlin entropy, and are both free
and ergodic if one of them is.
:::

:::{prf:proposition} A test for completely positive entropy
:label: prop-borel-criterion-for-completely-positive-entropy

Let $G$ be a countable amenable group, let $(X,\mu)$ be a standard probability space, let $\mathcal{D}$ be a countable algebra of Borel sets
of $X$ that is dense, and let $\mathcal{Q}$ be the countable set of the partitions of $X$ with atoms in $\mathcal{D}$ that are indexed by a
set $\{1,\dots,k\}$ with $k\geq1$. For $\alpha\in\operatorname{Act}_G(X,\mu)$, $\rho\in\mathcal{Q}$, and $n\geq1$ let

$$
c_n(\alpha,\rho)=\inf\{H_\mu(\rho\mid\tau):\tau\in\mathcal{Q},\ h_\mu(\alpha,\tau)<2^{-n}\} .
$$

1. The numbers $c_n(\alpha,\rho)$ do not decrease with $n$, and $c_n(\alpha,\rho)\leq H_\mu(\rho)$. The action has completely positive
   entropy if and only if $\lim_{n\to\infty}c_n(\alpha,\rho)=H_\mu(\rho)$ for every $\rho\in\mathcal{Q}$.
1. The set of the $\alpha\in\operatorname{Act}_G(X,\mu)$ with completely positive entropy is an $F_{\sigma\delta}$ set. It is invariant
   under conjugation.
:::

:::{prf:proof}
We fix an action that belongs to $\alpha$.

(1) The set of the partitions $\tau$ in the definition becomes smaller if $n$ increases. It contains the partition with the only atom $X$,
and so $c_n(\alpha,\rho)\leq H_\mu(\rho)$.

Suppose that the action does not have completely positive entropy. Then there is a Borel set $A$ with $0<\mu(A)<1$ such that the partition
$\xi=\{A,X\setminus A\}$ satisfies $h_\mu(\alpha,\xi)=0$. Let $s=H_\mu(\xi)$, which is positive
({prf:ref}`prop-partitions-of-entropy-zero`). By {prf:ref}`lem-sigma-algebras-modulo-null-sets`(2) and
{prf:ref}`prop-partitions-in-an-algebra` there is $\rho\in\mathcal{Q}$ with $H_\mu(\rho\mid\xi)<\frac s3$ and $H_\mu(\xi\mid\rho)<\frac s3$,
and for every $n\geq1$ there is $\tau_n\in\mathcal{Q}$ with $H_\mu(\tau_n\mid\xi)<2^{-n}$ and $H_\mu(\xi\mid\tau_n)<2^{-n}$. By
{prf:ref}`prop-rules-for-the-entropy-rate-of-a-partition`(2) we have $h_\mu(\alpha,\tau_n)\leq
h_\mu(\alpha,\xi)+H_\mu(\tau_n\mid\xi)<2^{-n}$. So

$$
c_n(\alpha,\rho)\leq H_\mu(\rho\mid\tau_n)\leq H_\mu(\xi\vee\rho\mid\tau_n)\leq H_\mu(\xi\mid\tau_n)+H_\mu(\rho\mid\xi)<2^{-n}+\tfrac s3 .
$$

On the other hand $s\leq H_\mu(\rho)+H_\mu(\xi\mid\rho)$, and so $H_\mu(\rho)>\frac23s$. Hence $\lim_nc_n(\alpha,\rho)<H_\mu(\rho)$.

Conversely, suppose that $\lim_nc_n(\alpha,\rho)<H_\mu(\rho)$ for some $\rho\in\mathcal{Q}$. Then there are $\delta>0$ and, for every
$n\geq1$, a partition $\tau_n\in\mathcal{Q}$ with $h_\mu(\alpha,\tau_n)<2^{-n}$ and $H_\mu(\rho\mid\tau_n)\leq H_\mu(\rho)-\delta$. For
$m\geq1$ let $\mathcal{G}_m$ be the $\sigma$-algebra that is generated by the $\sigma$-algebras $\mathcal{S}_G(\tau_n)$ with $n\geq m$. Then
$\mathcal{G}_1\supseteq\mathcal{G}_2\supseteq\cdots$, and $H_\mu(\rho\mid\mathcal{G}_m)\leq H_\mu(\rho\mid\tau_m)\leq H_\mu(\rho)-\delta$.
Let $\mathcal{G}_\infty=\bigcap_m\mathcal{G}_m$. By {prf:ref}`thm-conditional-entropy-along-decreasing-sigma-algebras` we have
$H_\mu(\rho\mid\mathcal{G}_\infty)=\lim_mH_\mu(\rho\mid\mathcal{G}_m)\leq H_\mu(\rho)-\delta$. So $\rho$ is not independent of
$\mathcal{G}_\infty$ ({prf:ref}`thm-entropy-and-independence`). Since a $\sigma$-algebra whose members all have the measure $0$ or $1$ is
independent of every partition, there is $A\in\mathcal{G}_\infty$ with $0<\mu(A)<1$. For every $m\geq1$ the partition $\{A,X\setminus A\}$
has its atoms in $\mathcal{G}_m$, and {prf:ref}`lem-entropy-rates-along-a-sequence-of-partitions` gives

$$
h_\mu(\alpha,\{A,X\setminus A\})\leq\sum_{n=m}^\infty h_\mu(\alpha,\tau_n)\leq2^{1-m} .
$$

So this entropy is $0$, and the action does not have completely positive entropy.

(2) By (1) the action has completely positive entropy if and only if for all $\rho\in\mathcal{Q}$ and $l\geq1$ there is $n\geq1$ with
$c_n(\alpha,\rho)\geq H_\mu(\rho)-\frac1l$. The last condition says that $h_\mu(\alpha,\tau)\geq2^{-n}$ for every $\tau\in\mathcal{Q}$ with
$H_\mu(\rho\mid\tau)<H_\mu(\rho)-\frac1l$. For given $\tau$ and $n$ the set $\{\alpha:h_\mu(\alpha,\tau)\geq2^{-n}\}$ is closed, because
$\alpha\mapsto h_\mu(\alpha,\tau)$ is upper semicontinuous ({prf:ref}`prop-borel-entropy-classes`(2)). So for given $\rho$, $l$, and $n$ the
condition defines a closed set. The union over $n$ is an $F_\sigma$ set, and the intersection over the countably many pairs $(\rho,l)$ is an
$F_{\sigma\delta}$ set. Conjugate elements of $\operatorname{Act}_G(X,\mu)$ belong to isomorphic actions, and completely positive entropy is
invariant under isomorphisms by {prf:ref}`prop-properties-of-the-pinsker-algebra-of-an-action`(4).
:::

(sec-eaa-examples)=
## Examples

:::{prf:example} Entropies of some actions
:label: ex-entropy-of-actions-of-amenable-groups

1. Let $G$ be finite. By {prf:ref}`prop-entropy-and-subgroups`(1) for the subgroup $\{e\}$, every action of $G$ on a probability space
   $(X,\mu)$ by measurable maps that preserve $\mu$ has the entropy $h_\mu(G)=\frac1{|G|}\sup_\xi H_\mu(\xi)$, where $\xi$ runs through the
   countable partitions of finite entropy. So it is $\frac12\log2$ if a group with two elements exchanges two points of measure $\frac12$,
   and it is $\infty$ if $X=[0,1]$ and $\mu$ is Lebesgue measure.
1. Let $T$ be an automorphism of a probability space $(X,\mu)$, and let $\mathbb{Z}^2$ act by $(m,n)x=T^m(x)$. The subgroup
   $\{0\}\times\mathbb{Z}$ acts trivially. It acts with the entropy $0$, because for a nonempty finite subset $F$ of it the partitions
   $\xi^F$ and $\xi$ differ only in the names of the atoms, and $\frac1{|F|}H_\mu(\xi)$ is arbitrarily small if $H_\mu(\xi)<\infty$. This
   subgroup has infinite index. So the action of $\mathbb{Z}^2$ has the entropy $0$ by {prf:ref}`prop-entropy-and-subgroups`(2), whatever
   the entropy of $T$ is.
1. Let $\kappa$ be the probability measure on $\{0,1\}$ with $\kappa(\{0\})=\kappa(\{1\})=\frac12$. The Bernoulli action of $\mathbb{Z}^2$
   with this base has the entropy $\log2$ by {prf:ref}`prop-entropy-of-bernoulli-actions-of-amenable-groups`, and it has completely positive
   entropy by {prf:ref}`prop-pinsker-algebra-of-a-bernoulli-product`(3). The partition $b\mapsto b_{(0,0)}$ is generating and has the
   entropy $\log2$. So the Rokhlin entropy is $\log2$ as well by {prf:ref}`prop-zero-rokhlin-entropy`(2). For $v\in\mathbb{Z}^2$ with
   $v\neq0$ the subgroup $\mathbb{Z}v$ is infinite cyclic and has infinite index. So the automorphism $b\mapsto vb$ has the entropy
   $\infty$, since otherwise the entropy of the action of $\mathbb{Z}^2$ would be $0$ by {prf:ref}`prop-entropy-of-actions-of-the-integers`
   and {prf:ref}`prop-entropy-and-subgroups`(2).
1. Let $R$ be the rotation $x\mapsto x+\alpha$ of $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ by an irrational number $\alpha$. We show that it has
   the Rokhlin entropy $0$ for Lebesgue measure. Let $0<t<\frac12$, let $J$ be the image of $[0,t)$ in $\mathbb{T}$, and let
   $\xi=\{J,\mathbb{T}\setminus J\}$. For arbitrarily small $\delta\in(0,t)$ there is $k\in\mathbb{Z}$ such that $R^{-k}(J)$ is the
   translate $J+\delta$. Then $J\setminus(J+\delta)$ is the image of $[0,\delta)$, and so $\mathcal{S}_{\mathbb{Z}}(\xi)$ contains all
   translates of this arc by multiples of $\alpha$. These multiples are dense in $\mathbb{T}$. Hence every open arc is a union of countably
   many sets of $\mathcal{S}_{\mathbb{Z}}(\xi)$, and $\xi$ is generating. Its entropy $\varphi(t)+\varphi(1-t)$ tends to $0$ for $t\to0$.

   Now let $\mathbb{Z}$ act on $\mathbb{T}\times[0,1]$, with the product of the Lebesgue measures, by $n(x,y)=(R^n(x),y)$. This is the skew
   product by the constant cocycle with the value $e$, and its Rokhlin entropy is $0$ by {prf:ref}`prop-small-generators-for-skew-products`.
   The trivial action on $[0,1]$ is a factor of it. If $\xi$ is a countable partition of $[0,1]$, then
   $\mathcal{S}_{\mathbb{Z}}(\xi)=\sigma(\xi)$ for the trivial action. An atom of positive measure contains a Borel set of half its measure,
   which is not equal almost everywhere to a set in $\sigma(\xi)$. So the trivial action has no generating countable partition, and its
   Rokhlin entropy is $\infty$. In particular the Rokhlin entropy of a factor can be larger than that of the action. For the definition with
   invariant sets that is described after {prf:ref}`def-rokhlin-entropy` the value of the trivial action is $0$.
:::

% history

The entropy of a single map goes back to Kolmogorov and Sinai {cite:p}`Kolmogorov1958`, {cite:p}`Sinai1959`; its history is given on
[](#sec-kolmogorov-sinai-entropy). For actions of groups the theorem of Shannon and McMillan describes the size of a typical atom of the
partitions $\xi^{F_n}$ along a Følner sequence. Ornstein and Weiss report that several authors proved versions of it for the groups
$\mathbb{Z}^d$, and that Kieffer then gave a proof for countable amenable groups (p. 13 of {cite}`OrnsteinWeiss1987`). Kieffer's paper
appeared in 1975 {cite:p}`Kieffer1975`; we have not seen its text. In 1987 Ornstein and Weiss developed the entropy theory of amenable
groups, continuous ones included, together with the isomorphism theory of Bernoulli actions, by means of quasi-tilings of the group by
almost invariant sets {cite:p}`OrnsteinWeiss1987`. A monograph of Kerr and Li of 2016 treats the entropy of actions of amenable groups in
its Chapter 9, and that of actions of sofic groups in its Chapter 10 (pp. 193–267 of {cite}`KerrLi2016`).

That the entropy with respect to a partition is an infimum over all finite sets, and not only a limit along Følner sequences, follows from
Shearer's inequality. Downarowicz, Frej, and Romagnoli compare the inequality with other forms of subadditivity, and they derive the infimum
rule from it (Theorem 4.2, p. 5 of {cite}`DownarowiczFrejRomagnoli2016`). They note that the results on the entropy of measures are well
known (p. 2 of {cite}`DownarowiczFrejRomagnoli2016`). Bowen studied the same infimum for all countable groups, under the name of naive
entropy, and showed that its supremum over the partitions of finite entropy is $0$ or $\infty$ if the group is not amenable (Definition 2
and Theorem 7.1, p. 22 of {cite}`Bowen2016`).

The Pinsker algebra of a single map is due to Pinsker, to whom the survey of Cornfeld and Sinai credits its definition (p. 42 of
{cite}`CornfeldSinai1989Entropy`). His note on the subject is of 1960 {cite:p}`Pinsker1960`; we have not seen its text. For amenable groups
completely positive entropy was studied by Rudolph and Weiss, who proved in 2000 that such actions of infinite groups are mixing of all
orders (p. 1121 and Theorem 2.3, p. 1122 of {cite}`RudolphWeiss2000`). Their method carries statements from actions of $\mathbb{Z}$ over to
other groups by means of orbit equivalence. They also give an easy proof of a statement on products, which they describe as a known general
fact (p. 1123 of {cite}`RudolphWeiss2000`). If two actions are ergodic, and if the measure-preserving bijections that commute with the first
action act ergodically, as they do for a Bernoulli action, then the Pinsker algebra of the product relative to the first factor is generated
by the first factor and by the Pinsker algebra of the second action (Theorem 4.10 and Corollary 4.11, pp. 1147–1148 of
{cite}`RudolphWeiss2000`). The formula for the Pinsker algebra of a product of two actions of an amenable group is due to Glasner,
Thouvenot, and Weiss for free actions {cite:p}`GlasnerThouvenotWeiss2000`, and to Danilenko in general {cite:p}`Danilenko2001`, as Hayes
reports (p. 414 of {cite}`Hayes2021`). We have not seen the text of these two papers.

Rokhlin proved for the free actions of $\mathbb{Z}$ that the entropy is the infimum of the entropies of the generating countable partitions;
this theorem is part of his lectures of 1967 (Section 10.8, p. 33 of {cite}`Rokhlin1967`). By the account of Seward, Conze extended it in
1972 to abelian groups, and Seward and Tucker-Drob to free ergodic actions of amenable groups (p. 2 of {cite}`Seward2019`), (Corollary 2.7,
p. 6 of {cite}`SewardTuckerDrob2016`). Bowen defined an entropy for actions of the sofic groups, a class that contains the amenable groups
and the free groups, in an article of 2010 {cite:p}`Bowen2010`. Seward then took the infimum in Rokhlin's theorem as a definition for all
countable groups (p. 3 of {cite}`Seward2019`). For actions that are not ergodic he conditions on the invariant sets, as is described after
{prf:ref}`def-rokhlin-entropy`. Alpeev and Seward showed that this is not necessary if almost every orbit is infinite, and that the Rokhlin
entropy of every free action of a countably infinite amenable group is its Kolmogorov–Sinai entropy (Corollaries 1.4 and 1.9, pp. 3–4 of
{cite}`AlpeevSeward2021`). In an article of 2023 Seward studied the Koopman representation of a free action, by means of his theorem on the
existence of Bernoulli factors and of parts of its proof (p. 351 of {cite}`Seward2023`). He proved that an invariant subspace on which this
representation is disjoint from the regular representation generates a $\sigma$-algebra whose Rokhlin entropy within the action is $0$
(Theorem 1.2, p. 352 of {cite}`Seward2023`). Following an argument that Hayes had used for the entropy of actions of sofic groups, he
deduced that the Gaussian actions of {prf:ref}`thm-rokhlin-entropy-of-gaussian-actions` have the Rokhlin entropy $0$ (Corollary 4.7, pp.
366–367 of {cite}`Seward2023`).

That the automorphisms of entropy $0$ contain a dense $G_\delta$ set was proved by Rokhlin in 1959 {cite:p}`Rokhlin1959`, as Bowen recalls
(p. 2 of {cite}`Bowen2016`). Bowen showed that for every countably infinite group the actions of Rokhlin entropy $0$ on a standard
probability space without atoms contain a dense $G_\delta$ set (Theorem 1.1, p. 3 of {cite}`Bowen2016`). For amenable groups he attributes
this theorem to Rudolph (pp. 1 and 4 of {cite}`Bowen2016`). He also proved that for a group that is not amenable every free ergodic action
is a factor of an action of Rokhlin entropy $0$ (Theorem 1.2, p. 4 of {cite}`Bowen2016`). For an amenable group this fails for every action
of positive entropy, by {prf:ref}`prop-zero-rokhlin-entropy`(2) and
{prf:ref}`prop-properties-of-the-entropy-of-an-amenable-group-action`(3). A description of the set by small finite partitions that
approximate the members of a countable algebra, similar to that in the proof of {prf:ref}`prop-borel-entropy-classes`(1), is in this paper
for the ergodic invariant measures on the Cantor set (Lemma 3.5, p. 10 of {cite}`Bowen2016`). Alpeev and Seward proved that the Rokhlin
entropy, defined relative to the invariant sets, is a Borel function on the space of actions on a standard probability space without atoms
(Corollary 6.6, p. 27 of {cite}`AlpeevSeward2021`). The page numbers for the papers of Bowen and of Alpeev and Seward, and for the paper of
Seward of 2019, are those of the versions on the arXiv.

The propositions on extensions, on the cancellation of Bernoulli factors, and on completely positive entropy are taken from a preprint of
Lupini on the conjugacy of mixing actions, which has not been refereed (Section 8, pp. 19–21 of {cite}`LupiniMixingActions2026`). There a
small part of a hyperfinite relation, the kernel of a cocycle, carries the second coordinate of a skew product, and the base is free,
ergodic, and hyperfinite. Here the existence of small complete sections replaces these hypotheses. In the preprint the Pinsker algebra of a
product with a Bernoulli action serves to recover an action of entropy $0$ from its product, and the proof of
{prf:ref}`prop-pinsker-algebra-of-a-bernoulli-product` uses the same count of independent coordinates. The class of the actions with
completely positive entropy is shown there to be a Borel set.

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). The file `TauCeti/Dynamics/OrbitWindow.lean` contains
the observation along a finite set, for the action of a monoid, and `TauCeti/Dynamics/Ergodic/MeasureEntropy/OrbitLabel.lean` contains the
invariance of its entropy under multiplication of the set from the right. Shearer's inequality for a finite family of labels with values in
finite sets is in `TauCeti/InformationTheory/LabelEntropy/Shearer.lean`. For a single map, other files in
`TauCeti/Dynamics/Ergodic/MeasureEntropy` treat the entropy as an infimum over the intervals $\{0,\dots,n\}$, the entropy of products and of
Bernoulli shifts, and the Pinsker $\sigma$-algebra. The entropy of an action of a group, the limit along Følner sequences, the Rokhlin
entropy, and the statements on spaces of actions are not in the libraries that we have searched.
