(sec-operator-ranges)=
# Fréchet and Banach subspaces

The range of a continuous linear map between separable Fréchet spaces is a
Polish subgroup of the target, and its natural complete topology can differ
substantially from the topology inherited from the target. Classical
operator-range theory exhibits both restrictions on the possible Borel classes
of such ranges and examples of unbounded complexity. Saint Raymond constructed
arbitrarily complex normed subspaces of $c_0(K)$, with $K$ countable, and
developed canonical models for injective maps between separable Fréchet
spaces {cite}`SaintRaymond1976`. Banakh, Dobrowolski and Plichko related the
Borel class of an operator range to the class of its inverse and obtained
further restrictions in the additive and difference classes
(Theorems 1.1–1.3 of {cite}`BDP2000`). This section records these restrictions and
the classification of the ranges in Lupini's paper
{cite}`LupiniPolishSubgroupsArXiv2026`, in the notation of
{prf:ref}`def-cc-fractional-classes`. The description of the definable linear
maps between quotients by Banach subspaces, and of the first half-step of their
Solecki filtration ([](#sec-cc-banach-cover)), is from a preprint of
LogicArtificialis posted on Zenodo {cite}`LupiniFell2026`. Saint Raymond's dual
criterion with its canonical models, the ranges that are closed or have
piecewise-continuous inverses, the phantom lengths of Fréchet subspaces, the
nuclear realisations of the Banach list, the additive classes on a fixed James-space
sum, the failure of norm closedness in the argument of Banakh, Dobrowolski and
Plichko, the images of bounded sets, Malicki's questions, the projections of ranges
in $\ell^2$, the coefficient spaces of Schauder bases with their equivalence
relations ([](#sec-cc-schauder)), and the adjoint ranges with prescribed
derived sets ([](#sec-cc-adjoint-profiles)) are from a preprint of Lupini posted on
Zenodo {cite}`LupiniOperatorImages2026`. The paper, in its second arXiv version, and
the preprints have not been refereed; their results are proved here by their
arguments.

:::{prf:definition} Fréchet and Banach subspaces
:label: def-cc-frechet-banach

Let $V$ be a separable Fréchet space. A linear subspace $Y$ of $V$ is a
*Fréchet subspace*, respectively a *Banach subspace*, of $V$ if it
is the range of a continuous injective linear map from a separable Fréchet
space, respectively from a separable Banach space, into $V$
(Subsection 1.4 of {cite}`LupiniPolishSubgroupsArXiv2026`). Such a subspace is a Polish
subgroup of the additive group of $V$, and the topology transported from the
domain is its Polish group topology; it need not be the topology inherited
from $V$. Banach subspaces are called SB subspaces in {cite}`DingGao2008`, and
Polishable subspaces in {cite}`Malicki2008`.
:::

:::{prf:theorem} Saint Raymond; Banakh–Dobrowolski–Plichko
:label: thm-bdp-restrictions

Let $T\colon X\to Y$ be an injective continuous linear map between separable
infinite-dimensional Fréchet spaces, and let $\alpha<\omega_1$.

1. If $\alpha$ is zero or a limit and
   $T(X)\in\boldsymbol{\Pi}^0_{1+\alpha+1}(Y)$, then
   $T(X)\in\boldsymbol{\Pi}^0_{1+\alpha}(Y)$.
2. If moreover $X$ is a Banach space, $\alpha$ is a positive limit and
   $T(X)\in\boldsymbol{\Pi}^0_{\alpha+1}(Y)$, then
   $T(X)\in\boldsymbol{\Pi}^0_{1+\xi}(Y)$ for some $\xi<\alpha$.
3. If $T(X)\in\boldsymbol{\Pi}^0_{1+\alpha+1}(Y)\cap\boldsymbol{\Sigma}^0_{1+\alpha+1}(Y)$,
   then $T(X)\in D(\boldsymbol{\Pi}^0_{1+\alpha})(Y)$.

These are Theorems 1.2 and 1.3 of {cite}`BDP2000`, in the notation used here;
the first two go back to Saint Raymond (Theorem 38 of {cite}`SaintRaymond1976`).
:::

Following p. 42 of {cite}`BDP2000`, an injective operator $T\colon X\to Y$ between
Fréchet spaces is a *strong $G_\delta$-embedding* if there is a closed
neighbourhood $U$ of $0$ in $X$ such that $T(B)$ is a $G_\delta$ subset of $Y$ for
every closed set $B\subseteq U$ (Section 2.2 of {cite}`LupiniOperatorImages2026`).

:::{prf:corollary} The multiplicative hypothesis of Banakh–Dobrowolski–Plichko, Theorems 1.3 and 1.8 of {cite}`BDP2000`
:label: cor-cc-bdp13

Let $1\leq\xi<\omega_1$ and let $T\colon X\to Y$ be an injective operator between
separable Fréchet spaces with $TX\in\boldsymbol\Pi^0_{1+\xi+1}(Y)$. The following
are equivalent:

- (1) $TX\in\boldsymbol\Sigma^0_{1+\xi+1}(Y)$;
- (2) $TX\in\mathrm D(\boldsymbol\Pi^0_{1+\xi})(Y)$;
- (3) some neighbourhood $B$ of $0$ in $X$ satisfies
  $TF\in\boldsymbol\Pi^0_{1+\xi}(Y)$ for every closed set $F\subseteq B$.

For $\xi=1$ they are also equivalent to $T$ being a strong $G_\delta$-embedding.
:::

:::{prf:proof}
These are Theorems 1.3 and 1.8 of {cite}`BDP2000`, as recorded in
Corollary 3.5 of {cite}`LupiniOperatorImages2026`.
:::

The hypothesis $TX\in\boldsymbol\Pi^0_{1+\xi+1}(Y)$ cannot be dropped: there are
compact operators between separable Banach spaces whose ranges belong to
$\boldsymbol\Sigma^0_{1+\xi+1}\setminus\boldsymbol\Pi^0_{1+\xi+1}$ for every $\xi\geq1$
({prf:ref}`thm-cc-additive-ranges`).

For a subset $F$ of the dual $X^*$ of a separable Fréchet space $X$, put
$F_{(0)}=F$, let $F_{(\alpha+1)}$ be the set of limits of weak-star convergent
sequences in $F_{(\alpha)}$, and let $F_{(\lambda)}=\bigcup_{\alpha<\lambda}F_{(\alpha)}$
for nonzero limit ordinals $\lambda$. If $F$ is a linear subspace, so are all
$F_{(\alpha)}$. For a Banach space $X$ these are the weak-star derived sets of
{prf:ref}`def-wsd-derived-sets`.

:::{prf:theorem} Saint Raymond's dual criterion, Theorem 1.1 of {cite}`BDP2000`
:label: thm-cc-oi-saint-raymond

Let $T\colon X\to Y$ be an injective operator between separable Fréchet spaces
and $\alpha$ a countable ordinal, and let $T^*\colon Y^*\to X^*$ be its adjoint.
The following are equivalent:

- (1) $TX\in\boldsymbol\Pi^0_{1+\alpha+1}(Y)$;
- (2) $T^{-1}\colon TX\to X$ is Borel of class $\alpha$, that is,
  $TF\in\boldsymbol\Pi^0_{1+\alpha}(TX)$ for every closed set $F\subseteq X$;
- (3) $(T^*Y^*)_{(\alpha)}=X^*$.

If $\alpha$ is zero or a limit ordinal, these conditions are also equivalent to
$TX\in\boldsymbol\Pi^0_{1+\alpha}(Y)$. Moreover, for every countable ordinal $\beta$
there are a separable Fréchet space $N_\beta$, an injective operator
$r_\beta\colon X\to N_\beta$ with dense range, and an injective operator
$v_{0,\beta}\colon N_\beta\to Y$ such that

$$
 v_{0,\beta}\circ r_\beta=T,\qquad
 r_\beta^*(N_\beta^*)=(T^*Y^*)_{(\beta)},\qquad
 v_{0,\beta}^{-1}\text{ is Borel of class }\beta;
$$

if $X$ is a Banach space and $\beta$ is a successor ordinal, $N_\beta$ is a Banach
space.
:::

:::{prf:proof}
The equivalence of (1), (2) and (3), and of $TX\in\boldsymbol\Pi^0_{1+\alpha}(Y)$
when $\alpha$ is zero or a limit, is Theorem 1.1 of {cite}`BDP2000`, where it is
derived from Proposition 19, Théorèmes 31, 44, 47 and 54, and
Corollaire 45 of {cite}`SaintRaymond1976`; condition (3) is condition (5) there. The models
are constructed in Théorème 31 of {cite}`SaintRaymond1976`; for $\beta=0$ one may
take $N_0=\overline{TX}$, $r_0=T$ and $v_{0,0}$ the inclusion. There $r_\beta$ is
the canonical injection of $X$ into the model of order $\beta$, and the identity
$r_\beta^*(N_\beta^*)=(T^*Y^*)_{(\beta)}$ is the description of the space of linear
forms of linear class $\beta$: by Théorème 25 and
Corollaire 26 of {cite}`SaintRaymond1976`, these are $T^*Y^*$ for $\beta=0$, the pointwise
limits of sequences of forms of class $\beta$ at $\beta+1$, and the union of the
earlier classes at limits. That $v_{0,\beta}^{-1}$ is Borel of class $\beta$ is
Théorème 36 of {cite}`SaintRaymond1976`, and the assertion on Banach spaces is
Théorème 38 of {cite}`SaintRaymond1976`; the first paragraph of the proof of
Theorem 1.10 of {cite}`BDP2000` refers to Théorème 35 for the class of
$v_{0,\beta}^{-1}$, which is Théorème 36 (Theorem 2.9 of {cite}`LupiniOperatorImages2026`).
:::

:::{prf:corollary} Saint Raymond's models are the Solecki subspaces, Section 2.4 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-oi-solecki-models

In {prf:ref}`thm-cc-oi-saint-raymond`, $v_{0,\beta}(N_\beta)$ is the Solecki
subgroup $s^{TX}_\beta(Y)$ for every countable ordinal $\beta$, and its Polish
topology is the one transported from $N_\beta$ by $v_{0,\beta}$.
:::

:::{prf:proof}
The range $v_{0,\beta}(N_\beta)$ is a Fréchet subspace of $Y$ containing $TX$,
and it belongs to $\boldsymbol\Pi^0_{1+\beta+1}(Y)$ by the equivalence of (1) and
(2) applied to $v_{0,\beta}$. By {prf:ref}`thm-cc-characterize-solecki-frechet`,
$s^{TX}_\beta(Y)$ is the smallest such Fréchet subspace, so
$s^{TX}_\beta(Y)\subseteq v_{0,\beta}(N_\beta)$. Conversely,
$v_{0,\beta}(N_\beta)$ is the smallest Borel linear subspace of $\overline{TX}$ of
relative class $\boldsymbol\Pi^0_{1+\beta+1}$ containing $TX$
(Corollaire 53 of {cite}`SaintRaymond1976`), and
$s^{TX}_\beta(Y)\cap\overline{TX}=s^{TX}_\beta(Y)$ is such a subspace. Hence the two
are equal, and the Polish topology of $s^{TX}_\beta(Y)$, being unique, is the one
transported from $N_\beta$ (Section 2.4 of {cite}`LupiniOperatorImages2026`).
:::

:::{prf:lemma} Closed ranges, Lemma 2.3 of {cite}`LupiniOperatorImages2026`
:label: lem-cc-closed-image

Let $T\colon X\to Y$ be an injective operator between Fréchet spaces. Then $TX$
is closed in $Y$ if and only if $T$ is an isomorphism of $X$ onto $TX$. If $TX$ is
dense in $Y$ and $TX\in\boldsymbol\Pi^0_2(Y)$, then $TX=Y$.
:::

:::{prf:proof}
If $TX$ is closed in $Y$, it is a Fréchet space, and $T\colon X\to TX$ is a
continuous bijective homomorphism of Polish groups, hence an isomorphism
({prf:ref}`cor-open-mapping`). Conversely, the range of an isomorphism onto
its image is complete for the uniformity of $Y$, hence closed. If $TX$ is a dense
$G_\delta$ subset of $Y$ and $y\in Y\setminus TX$, then $y+TX$ is a dense $G_\delta$
subset of $Y$ disjoint from $TX$, contrary to the Baire category theorem
({prf:ref}`thm-baire-category`).
:::

:::{prf:proposition} Piecewise-continuous inverses, Proposition 2.10 of {cite}`LupiniOperatorImages2026`
:label: prop-cc-piecewise-inverse

Let $T\colon X\to Y$ be an injective operator between separable Fréchet spaces,
and give $N=TX$ the topology inherited from $Y$. The following are equivalent:

- (i) $N$ is closed in $Y$;
- (ii) $T^{-1}\colon N\to X$ is continuous;
- (iii) $N$ has a countable cover by relatively closed sets $C_j$ such that
  each restriction $T^{-1}|_{C_j}$ is continuous.
:::

:::{prf:proof}
{prf:ref}`lem-cc-closed-image` gives (i)$\Rightarrow$(ii), and (ii)$\Rightarrow$(iii)
is immediate. Suppose (iii). The closed sets $T^{-1}(C_j)$ cover $X$, so by the
Baire category theorem ({prf:ref}`thm-baire-category`) one of them contains
$x_0+\{x:p(x)<1\}$ for some $x_0\in X$ and some continuous seminorm $p$ on $X$. Let
$Tx_n\to0$ in $Y$, and put $a_n=\max\{1,2p(x_n)\}$ and $u_n=x_n/a_n$. Then
$p(u_n)\leq1/2$ and $Tu_n\to0$. The points $T(x_0+u_n)$ lie in the selected
$C_j$ and converge to $Tx_0\in C_j$, so $u_n\to0$ by the continuity of
$T^{-1}|_{C_j}$. If $a_n>1$ for infinitely many $n$, then $p(u_n)=1/2$ along these
$n$, which is impossible; so $a_n=1$ eventually, and $x_n\to0$. As $T^{-1}$ is linear
and $N$ is metrizable, $T^{-1}$ is continuous, hence uniformly continuous. A Cauchy
sequence in $N$ is mapped to a Cauchy sequence in the complete space $X$, so $N$ is
complete, and closed in $Y$.
:::

Thus a nonclosed range never has a piecewise-continuous inverse in the sense
of (iii), even when its inverse is of Borel class one; the pieces must be
relatively closed for the Baire argument.

:::{prf:theorem} Ding–Gao
:label: thm-ding-gao

Let $Y$ be an infinite-dimensional separable Banach space and let
$\alpha<\omega_1$. Then $Y$ has a Banach subspace that is not
$\boldsymbol{\Pi}^0_\alpha$ in $Y$ (Theorem 1.1 of {cite}`DingGao2008`).
:::

Malicki showed that every infinite-dimensional separable Banach space has
Polishable subspaces of arbitrarily high Borel class
(Corollary 4 of {cite}`Malicki2008`).

:::{prf:definition} Coefficient spaces
:label: def-cc-coefficient-space

Let $X$ be a Banach space with a Schauder basis $(x_n)$. Its *coefficient
space* is

$$
\operatorname{coef}(X,(x_n))=\Bigl\{(a_n)\in\mathbb{R}^{\mathbb{N}}:
\sum_na_nx_n\text{ converges in }X\Bigr\}.
$$

The coefficient map $X\to\mathbb{R}^{\mathbb{N}}$ is a continuous injective
linear map with this range, so the coefficient space is a Banach subspace of
$\mathbb{R}^{\mathbb{N}}$ (Subsection 1.5 of {cite}`LupiniPolishSubgroupsArXiv2026`),
{cite}`Ding2017`.
:::

:::{prf:corollary} Ding's question; Banakh–Dobrowolski–Plichko {cite}`BDP2000`
:label: cor-cc-coefficient-spaces

If the coefficient space of a Schauder basis of a Banach space is
$\boldsymbol{\Delta}^0_3$ in $\mathbb{R}^{\mathbb{N}}$, then it is the
intersection of an $F_\sigma$ set and a $G_\delta$ set, that is, it belongs to
$D(\boldsymbol{\Pi}^0_2)=D(\boldsymbol{\Sigma}^0_2)$.
:::

:::{prf:proof}
The coefficient space is a Banach subspace, and hence a Polish subgroup, of
$\mathbb{R}^{\mathbb{N}}$. If it is $\boldsymbol{\Delta}^0_3$,
{prf:ref}`prop-cc-pi3-local` puts it in
$D(\boldsymbol{\Pi}^0_2)$. The classes $D(\boldsymbol{\Pi}^0_2)$ and
$D(\boldsymbol{\Sigma}^0_2)$ coincide, since both consist of the intersections
of an $F_\sigma$ set and a $G_\delta$ set.
:::

Ding asked in 2015 whether a coefficient space can be
$\boldsymbol{\Delta}^0_3$ without being a difference of two
$\boldsymbol{\Sigma}^0_2$ sets (Question 6.3(I), p. 1479 of {cite}`Ding2017`);
the question already appears in his preprint
(Question 7.3(I) of {cite}`Ding2015`). The corollary answers it in the negative.
For coefficient spaces it already follows from
Theorem 1.3, with $\alpha=1$ of {cite}`BDP2000`; the negative answer is stated in
p. 2198 of {cite}`LupiniJEMS2026` and discussed further in
Theorem A(i), Section 5.4, Proposition 5.6 of {cite}`LupiniOperatorImages2026`.

(sec-cc-frechetable)=
## Fréchet subspaces

In this and the following section, we assume all the vector spaces to be
over the reals. Similar considerations apply to complex vector spaces.
Recall that a *Fréchet space* is a locally convex topological
vector space whose topology is induced by a complete, translation-invariant
metric. Thus, the additive group of a separable Fréchet space is a
Polish group. In analogy with the notion of Polish subgroup of a Polish
group, we consider the notion of Fréchet subspace of a separable Fr
échet space.

:::{prf:definition} Definition 10.1 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: def-cc-frechetable

Suppose that $X$ is a separable Fréchet
space, and $Y$ is a subspace of $X$. Then we call $Y$ a *Fréchet subspace* if there exists a separable Fréchet space topology on $Y$
whose open sets are Borel in $X$.
:::

This notion was considered by Saint Raymond in {cite}`SaintRaymond1976`: a subspace $Y$ of $X$ is a Fréchet subspace if
and only if *it has a separable model* according to Definition 1 of {cite}`SaintRaymond1976`. Notice that a Fréchet subspace of $X$
is, in particular, a Polish subgroup of the additive group of $X$. Thus,
if it exists, the separable Fréchet space topology on $Y$ as in
{prf:ref}`def-cc-frechetable`, is unique; see also Corollary
4.38 and Example 5, p. 117 of {cite}`Osborne2014`. A subspace $Y$ of a separable Fréchet
space $X$ is a Fréchet subspace if and only if there exists a separable Fré
chet space $Z$ and a continuous linear map $\varphi :Z\rightarrow X$ with
image equal to $Y$ (Proposition 4 of {cite}`SaintRaymond1976`). If $Y$
is a Fréchet subspace of $X$, then the separable Fréchet space
topology on $Y$ is the Mackey topology $\tau(Y,Y^\sharp)$,
where $Y^\sharp$ is the space of Borel linear functionals for the
inherited Borel structure. Thus it is the finest locally convex
topology whose continuous dual is exactly $Y^\sharp$
(Théorème 9, p. 215 of {cite}`SaintRaymond1976`). Furthermore, we
have that a subspace $Y$ of $X$ is a Fréchet subspace if and only if it is a
Polish subgroup of the additive group of $X$, and the Polish topology on
$Y$ has a basis of zero neighbourhoods consisting of absolutely convex sets.
Here is the step that gives a topological vector space in the reverse
direction. If $U$ is such a neighbourhood, $L=\operatorname{span}_{\mathbb R}U$
is an open subgroup of $Y$, hence has countable index by separability.
The real vector space $Y/L$ is therefore zero, since any nonzero real
vector space is uncountable. Thus
$Y=L=\bigcup_{n\geq1}nU$, so $U$ is absorbing.
Its Minkowski gauge $p_U$ is consequently a finite seminorm.
Choose an absolutely convex neighbourhood $W$ with $W+W\subseteq U$;
then $W\subseteq\{p_U<1\}\subseteq U$.
The gauge balls are open in the group topology: for each
$\varepsilon>0$ choose an integer $m$ with $1/m<\varepsilon$;
the neighbourhood $m^{-1}U=\{y:my\in U\}$ is contained in
$\{p_U<\varepsilon\}$, and use subadditivity at each point of a ball.
The seminorm topology is thus exactly the given group topology,
so scalar multiplication is jointly continuous and $Y$ is locally
convex. A Polish abelian group is complete in its group uniformity;
Proposition 3.33 and Corollary 3.36 of {cite}`Osborne2014`
then give the Fréchet property.

:::{prf:lemma} Lemma 10.2 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-frechetable-solecki

Suppose that $X$ is a separable Fréchet
space, and $Y$ a Fréchet subspace of $X$. The first Solecki subgroup
$s_{1}^{Y}\left( X\right)$ of $X$ relative to $Y$, where $X$ is regarded as
an additive Polish group and $Y$ as a Polish subgroup of $X$, is a Fréchet subspace of $X$.
:::

:::{prf:proof}
By the first-stage formula, for $x\in X$, $x\in s_1^Y(X)$ if and only if for every
open neighbourhood $V$ of zero in $Y$ there exists $z\in Y$ such that $x+z\in
\overline{V}^{X}$. If $x\in s_1^Y(X)$, $\lambda \in \mathbb{R}$ is nonzero, and $V$
is an open neighbourhood of zero in $Y$, then there exists $z\in Y$ such that
$x+z\in \overline{\lambda ^{-1}V}^{X}$, whence $\lambda x+\lambda z\in
\overline{V}^{X}$. This shows that $\lambda x\in s_{1}^{Y}\left( X\right)$,
whence $s_{1}^{Y}\left( X\right)$ is a subspace of $X$.

We now show that $s_{1}^{Y}\left( X\right)$ is a Fréchet subspace of $X$. Since $Y$
is a separable Fréchet space, by the remarks above it has a basis $\left( V_{n}\right) _{n\in \omega }$ of zero neighbourhoods consisting of
absolutely convex sets. Thus, $(\overline{V}_{n}^{X}\cap s_{1}^{Y}\left(
X\right) )_{n\in \omega }$ is a basis of zero neighbourhoods in $s_{1}^{Y}\left( X\right)$ consisting of absolutely convex sets. Thus, $s_{1}^{Y}\left( X\right)$ is a Fréchet subspace of $X$ by the
remarks above again.
:::

We have the following.

:::{prf:theorem} Theorem 10.3 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-characterize-solecki-frechet

Suppose that $X$ is a separable
Fréchet space, $Y$ is a Fréchet subspace of $X$, and $\alpha
<\omega _{1}$. Then the $\alpha$-th Solecki subgroup $s_{\alpha }^{Y}\left(
X\right)$ of $X$ relative to $Y$, where $X$ and $Y$ are regarded as
additive groups, is the smallest $\boldsymbol{\Pi }_{1+\alpha +1}^{0}$ Fréchet subspace of $X$ containing $Y$.
:::

:::{prf:proof}
The theorem is an immediate consequence of {prf:ref}`lem-cc-frechetable-solecki` and
{prf:ref}`thm-cc-characterize-solecki`, by induction on $\alpha <\omega
_{1}$.
:::

This linear minimality statement is Saint Raymond's
(Corollaire 53 of {cite}`SaintRaymond1976`); the proof here
identifies its stages with the group-theoretic Solecki stages.
Explicitly, if $A:E\to F$ is a continuous linear injection and
$v_{0,\alpha}:N_\alpha\to F$ is his canonical model, then
$v_{0,\alpha}(N_\alpha)=s_\alpha^{A(E)}(F)$: both are the smallest
$\boldsymbol\Pi^0_{1+\alpha+1}$ linear subspace containing $A(E)$,
by his Corollaire 53 and {prf:ref}`thm-cc-characterize-solecki-frechet`.

The group construction of [](#sec-cc-existence), carried
out over the base group $(\mathbb R,+)$, gives Fréchet realisations.

:::{prf:theorem} Theorem 10.4 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-complexity-frechetable

Let $\xi\in\mathcal I_{\mathbb Z}$ and let $X$ be a nontrivial
separable Fréchet space. There exists a proper Fréchet subspace $Y$ of
$X^{\mathbb N}$ with $\ell_{\boldsymbol\Delta}(Y;X^{\mathbb N})=\xi$.
:::

:::{prf:proof}
The closed class $\boldsymbol\Pi^0_1$ is realised by $\{0\}$ in
the nontrivial space $X^{\mathbb N}$. For the other classes,
first take the base group in [](#sec-cc-existence) to be
$(\mathbb R,+)$ with its usual absolute value. The spaces $P_\gamma$
and their projective intersections are separable Fréchet spaces:
their topologies are generated by the coordinate and supremum
seminorms in the construction. At the terminal step the summability
and variation conditions give separable Banach spaces of rows,
so their inverse images $S_\alpha$ and $D_\alpha$, with the graph
topologies, are also Fréchet. The insertion and top-row maps are
linear. {prf:ref}`thm-cc-complexityp` therefore realises every
class in the stated sublist in $\mathbb R^{\mathbb N}$.
For a nontrivial separable Fréchet space $X$, choose $z\ne0$.
The map $(t_n)\mapsto(t_nz)$ is a linear homeomorphism of
$\mathbb R^{\mathbb N}$ onto the closed subspace
$(\mathbb Rz)^{\mathbb N}$ of $X^{\mathbb N}$.
Extension from a closed subspace preserves all required upper
bounds, and restriction preserves the exact lower bounds.
:::

The additional successor additive classes in {prf:ref}`thm-cc-frechet-classification` are supplied by {prf:ref}`thm-cc-additive-ranges`; its Banach spaces are already separable Fréchet spaces.

(sec-cc-banachable)=
## Banach subspaces

This section proves the upper restriction for Banach subspaces in
{prf:ref}`thm-cc-complexity-banachable`: among the indices of
$\omega_1^{\boldsymbol\Delta}$, exactly the positive limit ordinals do
not occur. The restriction is a classical consequence of Saint
Raymond's rank theory {cite}`SaintRaymond1976`, in the form of
Theorem 1.1 of {cite}`BDP2000`, which Banakh, Dobrowolski, and Plichko
attribute to him, and of Theorems 1.2–1.3 of {cite}`BDP2000`; we derive it
here from the subgroup classification. Successor stages of a Banach
subspace are again Banach subspaces
({prf:ref}`prop-cc-banachable-successors`), whereas a limit stage
can be a Banach space only if the rank is smaller
({prf:ref}`prop-cc-banachable-limit`); this excludes the
exact classes $\boldsymbol\Pi^0_\lambda$, $\lambda$ a positive limit
({prf:ref}`cor-cc-banachable-limit-collapse`). The existence
statements are also stated in
Theorems 2.6–2.8 and Proposition 2.10 of {cite}`BDP2000`, except for
$D(\boldsymbol\Pi^0_{1+\lambda+1})$ with $\lambda$ zero or a countable
limit, the case $\lambda=0$ being noted there as known; the closed
case is elementary. [](#sec-cc-additive-ranges)
and [](#sec-cc-banach-realizations) supply the additive and difference
realisations, and [](#sec-cc-tree-spaces) gives explicit
models of the multiplicative classes, with all their Solecki stages
computed.

Let $V$ be a separable Fréchet space. A subspace $X\subseteq V$ is called a
*Banach subspace* if it is the image of a continuous linear map $T:Z\rightarrow V$ for some separable Banach space $Z$. Equivalently, $X$
admits a separable Banach space topology that makes the inclusion map $X\rightarrow V$
continuous. We have that the Solecki subgroups whose index is a successor
ordinal associated with a Banach subspace of a separable Fréchet
space are also Banach subspaces. Recall that a subset $A$ of a topological vector
space $Z$ is bounded if for every zero neighbourhood $U$ in $Z$ there exists $t>0$ such that $A\subseteq tU$. A Fréchet space is a Banach space if and
only if it has a bounded zero neighbourhood.

:::{prf:proposition} Proposition 11.1 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: prop-cc-banachable-successors

Suppose that $V$ is a separable Fréchet space, $X\subseteq V$ is
a Banach subspace. Then $s_{\alpha +1}^{X}\left( V\right) \subseteq V$ is
a Banach subspace for every $\alpha <\omega _{1}$.
:::

:::{prf:proof}
It suffices to consider the case $\alpha =0$. Let $B$ be a bounded zero
neighbourhood in $X$. Define $C:=\overline{B}^{V}\cap s_{1}^{X}\left(
V\right)$. As $B$ is bounded in $X$, $\left( 2^{-n}B\right) _{n\in \omega }$
is a basis of zero neighbourhoods in $X$. Thus, $\left( 2^{-n}C\right) _{n\in
\omega }$ is a basis of zero neighbourhoods in $s_{1}^{X}\left( V\right)$.
Thus, $C$ is a bounded zero neighbourhood in $s_{1}^{X}\left( V\right)$.
Whence, $s_{1}^{X}\left( V\right)$ is a Banach space.
:::

In canonical-model form this is
Théorème 38 of {cite}`SaintRaymond1976`, via the identification
following {prf:ref}`thm-cc-characterize-solecki-frechet`.

We begin with showing that a Banach subspace of a separable Fréchet
space cannot have complexity class $\boldsymbol{\Pi }_{\lambda }^{0}$ for
some countable limit ordinal $\lambda$.

:::{prf:proposition} Proposition 11.3 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: prop-cc-banachable-limit

Suppose that $V$ is a separable Fré
chet space, and $X\subseteq V$ is a Fréchet subspace. Suppose that $s_{\alpha }^{X}\left( V\right)$ is a Banach space for some positive limit ordinal $\alpha$. Then $X$ has Solecki rank *less than* $\alpha$.
:::

:::{prf:proof}
Put $S=s_\alpha^X(V)$ and choose a bounded zero neighbourhood $B$ in
the Banach space $S$. The topology on $S$ is the projective
intersection topology. Hence there are $\beta<\alpha$ and a zero
neighbourhood $C$ in $s_\beta^X(V)$ such that $C\cap S\subseteq B$.
Because $B$ is bounded, its positive scalar dilates form a
neighbourhood basis at zero in $S$. The same is therefore true of
the intersections with $S$ of the corresponding dilates of $C$.
Thus $S$ carries the subspace topology inherited from
$s_\beta^X(V)$. Completeness makes $S$ a closed linear subspace
there. Since $X\subseteq S$ is dense in $s_\beta^X(V)$, we obtain
$S=s_\beta^X(V)$.

The tower is decreasing, so $s_\beta^X(V)=s_{\beta+1}^X(V)$.
Its defining recursion then keeps all subsequent stages equal to
this group. Since the tower eventually reaches $X$, it follows
that $X=s_\beta^X(V)$, and its rank is at most $\beta<\alpha$.
:::

The corresponding canonical-model stabilisation is contained in
Théorème 38 of {cite}`SaintRaymond1976`.

:::{prf:corollary} Corollary 11.4 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: cor-cc-banachable-limit-collapse

Suppose that $V$ is a separable Fréchet space, and $X\subseteq V$ is a
Banach subspace. If $X$ is $\boldsymbol{\Pi }_{\lambda }^{0}$ for some
limit ordinal $\lambda <\omega _{1}$, then $X$ is $\boldsymbol{\Pi }_{\beta
}^{0}$ for some $\beta <\lambda$.
:::

:::{prf:proof}
By {prf:ref}`thm-cc-characterize-solecki` we have that $X=s_{\lambda }^{X}\left(
V\right)$ is a Banach space. Thus, by {prf:ref}`prop-cc-banachable-limit` we have that $X$ has Solecki rank $\beta$
for some $\beta <\lambda$, and hence $X$ is $\boldsymbol{\Pi }_{1+\beta
+1}^{0}$ by {prf:ref}`thm-cc-characterize-solecki` again.
:::

(sec-cc-banach-cover)=
## Spaces with a Banach cover

The quotient of a separable Banach space by a Banach subspace is a group with a
Polish cover whose two groups are Banach spaces. The linear maps between such
quotients that are definable in the sense of the left heart of the category of
Banach spaces {cite}`Lupini2024Heart` are described below by lifts that are linear
up to a bounded defect, and the first half-step of the Solecki filtration by the
closed multiples of the unit ball of the subspace. The results of this subsection
are from a preprint of LogicArtificialis posted on Zenodo {cite}`LupiniFell2026`,
which has not been refereed; they are proved here by its arguments.

:::{prf:definition} Spaces with a Banach cover, Definition 3.1 of {cite}`LupiniFell2026`
:label: def-cc-banach-cover

A *space with a Banach cover* is a formal quotient $X/N$ of a separable
Banach space $X$ by a Banach subspace $N$ of $X$
({prf:ref}`def-cc-frechet-banach`), endowed with a separable Banach norm for
which the inclusion $N\rightarrow X$ is continuous. It is the particular case of
a module with a $\mathcal B$-cover in which $\mathcal B$ is the class of separable
(real or complex) Banach spaces {cite}`Lupini2024Heart`. For a linear map
$T:X/N\rightarrow Y/M$ between spaces with a Banach cover, its *lifted graph*
is

$$
\widehat{\Gamma }(T):=\{(x,y)\in X\oplus _{1}Y:T(x+N)=y+M\},
$$ (eq-cc-lifted-graph)

an algebraic linear subspace of the $\ell _{1}$-sum $X\oplus _{1}Y$ containing
$N\oplus _{1}M$. A function $t:X\rightarrow Y$ is a *lift* of $T$ if
$t(x)+M=T(x+N)$ for every $x\in X$, and it is *homogeneous* if
$t(\lambda x)=\lambda t(x)$ for all scalars $\lambda$.
:::

:::{prf:definition} Banach-definable maps, Definition 3.2 of {cite}`LupiniFell2026`
:label: def-cc-banach-definable

A linear map $T:X/N\rightarrow Y/M$ between spaces
with a Banach cover is:

- *Banach-definable* if $\widehat{\Gamma }(T)$ is a Banach subspace
  of $X\oplus _{1}Y$, i.e., it admits a separable Banach norm that renders the
  inclusion $\widehat{\Gamma }(T)\rightarrow X\oplus _{1}Y$ continuous;
- an *airomorphism* if it has a lift $t:X\rightarrow Y$ that is a
  continuous linear map; an *iso-airomorphism* if it is a bijective
  airomorphism whose inverse is an airomorphism (compare
  {prf:ref}`def-gcl-airomorphism`).
:::

Spaces with a Banach cover and Banach-definable linear maps form a category,
where composition of morphisms is the usual composition of linear maps. As a
particular instance of Theorem 6.14 of {cite}`Lupini2024Heart`, one has
that the left heart of the category of Banach spaces is the category of
spaces with a Banach cover and Banach-definable linear maps. The left heart
of the category of Banach spaces has also been considered in {cite}`CabelloSanchezNavarroGarmendia2023,Waelbroeck1982a,Waelbroeck1982b,Wegner2017`.

The notion of Banach-definable linear map has a useful reformulation in
terms of lifts.

:::{prf:definition} $C$-linear lifts, Definition 3.3 of {cite}`LupiniFell2026`
:label: def-cc-c-linear-lift

Let $C>0$, and let $T:X/N\rightarrow Y/M$ be a linear map between spaces with a
Banach cover. A lift $t:X\rightarrow Y$ of $T$ is *$C$-linear* if

$$
\Vert t(x)\Vert _{Y}\leq C\Vert x\Vert _{X}
$$ (eq-cc-C-linear-bound)

for every $x\in X$ and, for every $n\in\mathbb{N}$ and $x_{1},\ldots
,x_{n}\in X$ such that

$$
x_{1}+\cdots +x_{n}=0
$$

one has

$$
\Vert \sum_{k=1}^{n}t(x_{k})\Vert _{M}\leq C\sum_{k=1}^{n}\Vert x_{k}\Vert
_{X}.
$$ (eq-cc-C-linear-defect)

Here the sum in {eq}`eq-cc-C-linear-defect` belongs to $M$ because $T$ is
linear.
:::

The following is a homogeneous form of the Bartle–Graves theorem {cite}`BartleGraves1952`.

:::{prf:lemma} Homogeneous Bartle–Graves sections, Lemma 3.4 of {cite}`LupiniFell2026`
:label: lem-cc-homogeneous-section

Let $q:E\to F$ be a surjective bounded
linear map between Banach spaces. There exist $C>0$ and a continuous
homogeneous right inverse $s:F\to E$ satisfying

$$
\|s(y)\|_E\le C\|y\|_F.
$$
:::

:::{prf:proof}
The real positively homogeneous version follows from Theorem 1.3 of {cite}`deJeuMesserschmidt2014`. Thus there are a continuous right inverse $s_{0}$ and
a constant $C>0$ such that

$$
q(s_{0}(y))=y,\qquad s_{0}(ty)=ts_{0}(y),\qquad \|s_{0}(y)\|_{E}\leq
C\|y\|_{F}
$$

for $y\in F$ and $t\geq0$.

Suppose first that the scalar field is $\mathbb{R}$. Replace $s_0$ by

$$
s(y)=\frac12\bigl(s_0(y)-s_0(-y)\bigr).
$$

Then $q(s(y))=y$, the map $s$ is odd, and positive homogeneity of $s_{0}$
shows that $s(ty)=ts(y)$ for $t\geq0$. Oddness gives the same identity for
negative $t$, so $s$ is homogeneous over $\mathbb{R}$. Moreover,

$$
\|s(y)\|_{E}\leq \tfrac12\bigl(\|s_{0}(y)\|_{E} +\|s_{0}(-y)\|_{E}\bigr)\leq
C\|y\|_{F}.
$$

Suppose now that the scalar field is $\mathbb{C}$, and apply the real result
to the underlying real Banach spaces. Average the resulting section over the
circle:

$$
s(y)=\int_{\mathbb{T}}\overline\lambda\,s_0(\lambda y)\,d\lambda.
$$

The integral is a Bochner integral, since its integrand is continuous. By
linearity of $q$,

$$
q(s(y))=\int_{\mathbb{T}}\overline\lambda\,q(s_{0}(\lambda y))\,d\lambda
=\int_{\mathbb{T}}y\,d\lambda=y.
$$

If $\mu\in\mathbb{T}$, invariance of Haar measure and the substitution $\nu=\lambda\mu$ give $s(\mu y)=\mu s(y)$. Combining this with positive real
homogeneity gives $s(zy)=zs(y)$ for every $z\in\mathbb{C}$. Finally,

$$
\|s(y)\|_{E}\leq\int_{\mathbb{T}}\|s_{0}(\lambda y)\|_{E}\,d\lambda \leq
C\|y\|_{F}.
$$

For continuity, if $y_n\to y$, the set consisting of $y$ and the $y_n$
is compact. Joint continuity of $(\lambda,z)\mapsto
\overline\lambda s_0(\lambda z)$ on its product with $\mathbb T$
gives uniform convergence of the integrands, and hence $s(y_n)\to s(y)$.
:::

:::{prf:theorem} Lifted graphs, Theorem 3.5 of {cite}`LupiniFell2026`
:label: thm-cc-lifted-graph

Suppose that $X/N$ and $Y/M$ are spaces with a
Banach cover. Let $T:X/N\rightarrow Y/M$ be linear. The following are
equivalent:

1. There exist $C>0$ and a continuous homogeneous $C$-linear lift $t:X\rightarrow Y$ of $T$;
2. There exist $C>0$ and a Borel homogeneous $C$-linear lift of $T$;
3. $T$ is Banach-definable;
4. There is a space with a Banach cover $W=Z/P$, together with
   airomorphisms

   $$
   W\xrightarrow{\sigma}X/N,\qquad W\xrightarrow{f}Y/M,
   $$

   such that $\sigma$ is algebraically bijective and $T=f\circ \sigma ^{-1}$.
:::

:::{prf:proof}
The implication (1)$\Rightarrow$(2) is immediate because every continuous
map between Polish spaces is Borel.

(2)$\Rightarrow$(3). Assume (2), and put $h(x)=(x,t(x))$. For $x_{1},\ldots
,x_{n}\in X$, define

$$
c_{n}(x_{1},\ldots ,x_{n})=h\left( \sum_{k=1}^{n}x_{k}\right)
-\sum_{k=1}^{n}h(x_{k})\in \{0\}\oplus M,
$$

where we identify $\{0\}\oplus M$ with $M$. The difference belongs to $M$
because $T$ is linear. Apply the defect estimate {eq}`eq-cc-C-linear-defect`
to the zero-sum tuple $(x_{0},x_{1},\ldots ,x_{n})$, where

$$
x_{0}=-\sum_{k=1}^{n}x_{k}.
$$

Homogeneity gives

$$
t(x_{0})=-t(\sum_{k=1}^{n}x_{k})\text{,}
$$

and

$$
\Vert x_{0}\Vert _{X}\leq \sum_{k=1}^{n}\Vert x_{k}\Vert _{X}\text{.}
$$

Consequently,

$$
\Vert c_{n}(x_{1},\ldots ,x_{n})\Vert _{M}\leq 2C\sum_{k=1}^{n}\Vert
x_{k}\Vert _{X}.
$$ (eq-cc-cn-bound)

Let $c=c_{2}$, regarded as an $M$-valued map, and endow $E=M\times X$ with

$$
(m,x)+(m^{\prime },x^{\prime })=(m+m^{\prime }-c(x,x^{\prime }),x+x^{\prime
}),\qquad \lambda(m,x)=(\lambda m,\lambda x).
$$

Expanding both sides in terms of $t$ gives the cocycle identity

$$
c(x,x^{\prime })+c(x+x^{\prime },x^{\prime \prime })=c(x^{\prime },x^{\prime
\prime })+c(x,x^{\prime }+x^{\prime \prime }).
$$

The map $c$ is symmetric and satisfies $c(x,0)=0$,
$c(\lambda x,\lambda x')=\lambda c(x,x')$, and
$c(\lambda x,\mu x)=0$; the last identity follows from homogeneity of $t$.
These identities give, respectively, commutativity, the zero element,
compatibility with scalar multiplication, and distributivity in the
scalar variable. Together with the cocycle identity they verify all
vector-space axioms for $E$; the inverse of $(m,x)$ is $(-m,-x)$.

Consider the homogeneous gauge

$$
q(m,x)=\|m\|_{M}+\|x\|_{X}.
$$

If $u_{k}=(m_{k},x_{k})$, expansion of the twisted sum and {eq}`eq-cc-cn-bound` show that

$$
q\left(\sum_{k=1}^{n}u_{k}\right) \leq(2C+1)\sum_{k=1}^{n}q(u_{k}).
$$

Define the norm envelope

$$
\|u\|_E=\inf\left\{\sum_{k=1}^n q(u_k):
 u=\sum_{k=1}^n u_k\right\}.
$$

Homogeneity and concatenation of decompositions show that this is a
seminorm, and the preceding estimate gives

$$
(2C+1)^{-1}q(u)\leq\|u\|_E\leq q(u),
$$

so it is a norm. We verify completeness in the twisted operations.
Let $u_j=(m_j,x_j)$ be Cauchy for this norm. Then $x_j\to x$ in $X$, and

$$
a_{jk}=m_j-m_k+t(x_j)-t(x_k)-t(x_j-x_k)\longrightarrow0
\quad\text{in }M.
$$

The elements

$$
b_j=m_j+t(x_j)-t(x)-t(x_j-x)\in M
$$

are Cauchy: their differences equal $a_{jk}$ plus
$t(x_j-x_k)-t(x_j-x)+t(x_k-x)$, whose $M$-norm is at most

$$
C\bigl(\|x_j-x_k\|+\|x_j-x\|+\|x_k-x\|\bigr)
$$

by the zero-sum defect estimate. If $m=\lim_j b_j$, then

$$
q\bigl(u_j-(m,x)\bigr)=\|b_j-m\|_M+\|x_j-x\|_X\longrightarrow0.
$$

Thus $E$ is Banach. Its closed kernel $M\times\{0\}$ has the given
separable Banach topology of $M$. The projection $E\to X$ is continuous
and open: the lift $(0,x)$ has norm at most $\|x\|_X$. Separability of
the kernel and quotient implies separability of $E$. Explicitly, choose
countably many lifts of a dense subset of $X$ and add a countable dense
subset of the kernel; the resulting set is dense, since a small error in
the quotient has a lift of equally small norm.

The map

$$
\Phi:E\longrightarrow\widehat\Gamma(T),\qquad \Phi(m,x)=(x,m+t(x)),
$$

is linear for the twisted operations: the correction $-c(x,x^{\prime })$
cancels the additivity defect of $t$. It is injective, and it is surjective
because $(x,y)\in\widehat\Gamma(T)$ implies $y-t(x)\in M$. Moreover,

$$
\|x\|_{X}\leq q(m,x),\qquad \|m+t(x)\|_{Y}\leq C^{\prime }q(m,x),
$$

where the second estimate uses continuity of $M\rightarrow Y$ and the norm
bound {eq}`eq-cc-C-linear-bound`. Thus the transported Banach norm makes the
inclusion $\widehat\Gamma(T)\rightarrow X\oplus_{1}Y$ continuous.

The transported norm therefore makes $\widehat\Gamma(T)$ a separable
Banach space continuously included in $X\oplus_1Y$. This proves (3).

(3)$\Rightarrow$(1). Assume (3), and let

$$
p_{0}:\widehat{\Gamma }(T)\rightarrow X,\qquad p_{1}:\widehat{\Gamma }(T)\rightarrow Y
$$

be the coordinate projections. The map $p_{0}$ is a bounded surjection and
its kernel is $\{0\}\oplus M$. We verify the topology on this kernel rather
than tacitly identifying it with the given topology of $M$. Let $\iota :\widehat{\Gamma }(T)\rightarrow X\oplus _{1}Y$ be the continuous injective
inclusion. By the Lusin–Souslin theorem (Theorem 15.1 and Corollary
15.2 of {cite}`Kechris1995`), $\iota \lbrack \widehat{\Gamma }(T)]$ is
Borel and $\iota ^{-1}$ is Borel on this range. Since $N\rightarrow X$ and $M\rightarrow Y$ are continuous, so is $N\oplus _{1}M\rightarrow X\oplus
_{1}Y$. Hence the map

$$
j:N\oplus _{1}M\longrightarrow \widehat{\Gamma }(T),\qquad j(n,m)=\iota
^{-1}(n,m),
$$

is Borel and linear. A Borel linear map between separable Banach spaces is
continuous. In particular, its restriction

$$
j_{M}:M\longrightarrow \ker p_{0},\qquad j_{M}(m)=j(0,m),
$$

is continuous and bijective, so its inverse is bounded by the open mapping
theorem. By {prf:ref}`lem-cc-homogeneous-section`, choose a continuous
homogeneous section $h:X\rightarrow \widehat{\Gamma }(T)$ such that $\Vert
h(x)\Vert \leq K\Vert x\Vert$. Write $h(x)=(x,t(x))$. Then $t=p_{1}h$ is a
continuous homogeneous lift of $T$, and

$$
\Vert t(x)\Vert _{Y}\leq \Vert p_{1}\Vert K\Vert x\Vert _{X}.
$$

If $x_{1}+\cdots +x_{n}=0$, then $\sum_{k}h(x_{k})=(0,\sum_{k}t(x_{k}))$
belongs to $\ker p_{0}$. If $L=\Vert j_{M}^{-1}\Vert$, then

$$
\Vert \sum_{k=1}^{n}t(x_{k})\Vert _{M}\leq L\Vert
\sum_{k=1}^{n}h(x_{k})\Vert _{\widehat{\Gamma }(T)}\leq
LK\sum_{k=1}^{n}\Vert x_{k}\Vert _{X}.
$$

After increasing the constant to cover both estimates, $t$ is $C$-linear.
Thus (1) holds.

(3)$\Rightarrow$(4). Take

$$
Z=\widehat\Gamma(T),\qquad P=N\oplus_1M,\qquad W=Z/P.
$$

The continuity of $j:P\rightarrow Z$, established above, shows that $W$ is
indeed a space with a Banach cover. The coordinate projections lift maps

$$
\sigma:W\rightarrow X/N,\qquad f:W\rightarrow Y/M.
$$

The map $\sigma$ is onto because $p_{0}:Z\rightarrow X$ is onto. If $\sigma((x,y)+P)=0$, then $x\in N$; since $(x,y)$ belongs to the lifted
graph, this forces $y\in M$, and hence $(x,y)\in P$. Thus $\sigma$ is also
injective. The definition of the lifted graph gives $f=T\circ\sigma$, or
equivalently $T=f\circ\sigma^{-1}$.

(4)$\Rightarrow$(3). Let

$$
\widetilde\sigma:Z\rightarrow X,\qquad \widetilde f:Z\rightarrow Y
$$

be bounded linear lifts of $\sigma$ and $f$. The bounded linear map

$$
L:Z\oplus_1N\oplus_1M\longrightarrow X\oplus_1Y,\qquad
L(z,n,m)=(\widetilde\sigma(z)+n,\widetilde f(z)+m),
$$

has range exactly $\widehat\Gamma(T)$. Indeed, the equality $T=f\circ\sigma^{-1}$ gives one inclusion, while algebraic bijectivity of $\sigma$ gives the other after changing the two coordinates by elements of $N$
and $M$. The kernel of $L$ is closed. Therefore the quotient Banach space $(Z\oplus_1N\oplus_1M)/\ker L$ supplies a separable Banach norm on $\widehat\Gamma(T)$ for which its inclusion into $X\oplus_{1}Y$ is
continuous. Hence $T$ is Banach-definable.
:::

Note that a Banach-definable linear map $X/N\rightarrow Y/M$ need not have a
bounded linear lift $X\rightarrow Y$. By condition (4) of
{prf:ref}`thm-cc-lifted-graph`, a bounded linear lift exists after the source
cover is replaced by an isomorphic object of the left heart
$\mathrm{LH}( \mathbf{Ban})$ of the category of Banach spaces, whose objects are
the spaces with a Banach cover and whose morphisms are the Banach-definable maps
(Theorem 6.14 of {cite}`Lupini2024Heart`).

One can explicitly describe kernels and cokernels in $\mathrm{LH}\left(
\mathbf{Ban}\right)$. If $T:X/N\rightarrow Y/M$ is a Banach-definable
linear map, put

$$
\widehat{K}_{T}:=\{x\in X:T(x+N)=0\},
$$

and

$$
\widehat{R}_{T}:=\{y\in Y:y+M\in T(X/N)\}.
$$

Then $\widehat{K}_{T}$ and $\widehat{R}_{T}$ are Banach subspaces of $X$ and
$Y$, respectively. In $\mathrm{LH}\left( \mathbf{Ban}\right)$,

$$
\ker T=\widehat{K}_{T}/N,\qquad \operatorname{coker}T=Y/\widehat{R}_{T}\text{.}
$$

Notice that the underlying vector spaces of the kernel and cokernel in $\mathrm{LH}\left( \mathbf{Ban}\right)$ are precisely the kernel and
cokernel in the category of algebraic vector spaces (without topology).

Let $X/N$ be a space with a Banach cover. By Proposition 10.1 of {cite}`LupiniJEMS2026`,
$s_{\alpha }^{N}( X) /N$ is a phantom Banach space for every countable successor
ordinal $\alpha$, while for a countable limit $\alpha$ the space
$s_{\alpha }^{N}( X)$ is a separable Fréchet space.

:::{prf:definition} The half Solecki subspace, Section 3.3 of {cite}`LupiniFell2026`
:label: def-cc-half-solecki

Let $X/N$ be a space with a Banach cover, and let $\mathrm{Ball}(N)$ be the
closed unit ball of the Banach norm of $N$. Put

$$
s_{1/2}^{N}( X) :=\bigcup_{n\in \mathbb{N}}n\overline{\mathrm{Ball}( N) }^{X},
\qquad \mathrm{Ph}^{1/2}( X/N) =s_{1/2}^{N}( X) /N.
$$
:::

The set $s_{1/2}^{N}(X)$ is $\boldsymbol{\Sigma }_{2}^{0}$ in $X$, and by the
Baire category theorem in $N$, $\ell _{\boldsymbol{\Delta }}( X/N) \leq 1/2$ if
and only if $N$ is $\boldsymbol{\Sigma }_{2}^{0}$ in $X$, if and only if
$\overline{\mathrm{Ball}( N) }^{X}\subseteq N$, if and only if
$N=s_{1/2}^{N}( X)$. The following is the analogous characterisation of Borel
length at most $1/2+\varepsilon$.

:::{prf:lemma} The half Solecki subspace, Lemma 3.6 of {cite}`LupiniFell2026`
:label: lem-cc-half-solecki-subspace

Let $X/N$ be a space with a Banach cover. Then:

1. $x\in s_{1/2}^{N}\left( X\right)$ if and only if there exists $R>0$
   such that

   $$
   \left\vert \phi \left( x\right) \right\vert \leq R\Vert \phi |_{N}\Vert
   $$

   for every $\phi \in X^{\ast }$;
2. $\ell _{\boldsymbol{\Delta }}\left( X/N\right) \leq 1/2+\varepsilon$ if
   and only if $N$ is a $G_{\delta }$ subspace of $s_{1/2}^{N}\left( X\right)$.
:::

:::{prf:proof}
Put

$$
C:=\overline{\mathrm{Ball}(N)}^{X}.
$$

The set $C$ is closed, convex, and balanced. Since
$nC+mC=(n+m)C$ and scalar multiples of $C$ are contained in a sufficiently
large integer multiple of $C$, the set

$$
s_{1/2}^{N}\left( X\right) =\bigcup_{n\geq 1}nC.
$$ (eq-cc-half-stage-union)

is a linear subspace.

(1) The Hahn–Banach separation theorem applied to the closed, convex,
balanced set $C$ gives, for $y\in X$,

$$
\begin{aligned}
y\in C& \iff |\phi (y)|\leq \sup_{x\in \mathrm{Ball}(N)}|\phi (x)|\quad
\text{for every }\phi \in X^{\ast } \\
& \iff |\phi (y)|\leq \Vert \phi |_{N}\Vert \quad \text{for every }\phi \in
X^{\ast }.
\end{aligned}
$$

Applying this equivalence to $y=x/n$ and using {eq}`eq-cc-half-stage-union`,
we obtain

$$
x\in s_{1/2}^{N}\left( X\right) \Leftrightarrow \text{there is }n\geq 1\text{
such that }|\phi (x)|\leq n\Vert \phi |_{N}\Vert \text{ for all }\phi \in
X^{\ast }.
$$

This is precisely the assertion after replacing the integer $n$ by an
arbitrary constant $R>0$.

(2) If $N$ is $G_{\delta }$ in the relative topology of $s_{1/2}^{N}\left(
X\right)$, then there is a $G_{\delta }$ subset $G$ of $X$ such that $N=s_{1/2}^{N}\left( X\right) \cap G$. Since $s_{1/2}^{N}(X)$ is
$\boldsymbol{\Sigma}_2^0$ in $X$, this expresses $N$ as the
intersection of a $\boldsymbol{\Sigma }_{2}^{0}$ set and a $\boldsymbol{\Pi }_{2}^{0}$ set, so $N\in D(\boldsymbol{\Pi }_{2}^{0})$ and $\ell _{\boldsymbol{\Delta }}(X/N)\leq 1/2+\varepsilon$.

Conversely, suppose $N=A\cap G$, where $A$ is $\boldsymbol{\Sigma }_{2}^{0}$
and $G$ is $\boldsymbol{\Pi }_{2}^{0}$ in $X$. Write $A=\bigcup_{n}F_{n}$
with $(F_{n})$ increasing and closed. The Baire category theorem in $N$
gives $n_{0}$, $x_{0}\in N$, and $\delta >0$ such that

$$
x_{0}+\delta \mathrm{Ball}(N)\subseteq F_{n_{0}}.
$$

Taking the closure in $X$ yields

$$
x_{0}+\delta C\subseteq F_{n_{0}}\subseteq A,\qquad G\cap (x_{0}+\delta
C)\subseteq N.
$$ (eq-cc-half-stage-baire-ball)

For $m\geq 1$ define

$$
H_{m}:=(X\setminus mC)\cup \frac{m}{\delta }(G-x_{0}),\qquad
H:=\bigcap_{m\geq 1}H_{m}.
$$

The first set in the union defining $H_{m}$ is open, and the second is $G_{\delta }$; hence every $H_{m}$, and therefore $H$, is $G_{\delta }$.

We claim that $N=s_{1/2}^{N}\left( X\right) \cap H$. If $y\in N$ and $y\in
mC$, then $x_{0}+(\delta /m)y$ belongs to $N\subseteq G$, so $y\in
(m/\delta )(G-x_{0})$. If $y\notin mC$, it belongs to the other part of $H_{m}$. Thus $N\subseteq s_{1/2}^{N}\left( X\right) \cap H$.

For the reverse inclusion, take $y\in s_{1/2}^{N}\left( X\right) \cap H$ and
choose $m$ with $y\in mC$. Membership in $H_{m}$ then forces

$$
x_{0}+\frac{\delta }{m}y\in G.
$$

This point also lies in $x_{0}+\delta C$, and hence belongs to $N$ by {eq}`eq-cc-half-stage-baire-ball`. Since $x_{0}\in N$ and $N$ is a vector
subspace, it follows that $y\in N$. Thus $N$ is $G_{\delta }$ in $s_{1/2}^{N}\left( X\right)$, as required.
:::

:::{prf:example} The half Solecki subspace need not have a separable Banach cover, Section 3.3 of {cite}`LupiniFell2026`
:label: ex-cc-half-solecki-nonseparable

The half-stage construction is an algebraic quotient construction; the
integer-stage Banach-cover assertion does not apply to it. For example,
take $X=\ell^2$ and

$$
N=\{x:(2^nx_n)_n\in c_0\},\qquad
\|x\|_N=\sup_n2^n|x_n|.
$$

Finite truncations show that the closure of $\mathrm{Ball}(N)$ in $X$
is $\{x:2^n|x_n|\leq1\text{ for all }n\}$. Thus

$$
s_{1/2}^N(X)=\{x:\sup_n2^n|x_n|<\infty\}.
$$

Its closed-ball gauge is isometric to the norm of $\ell^\infty$, which
is not separable. In particular, that gauge does not provide a separable
Banach cover for the half-stage.
:::

(sec-cc-tree-spaces)=
## Banach tree spaces

This appendix gives explicit Banach-space models of the
multiplicative classes, with all their Solecki stages computed.
Saint Raymond constructed Banach operator images of these classes
(Théorème 21 and Corollaire 24 of {cite}`SaintRaymond1976`),
and his operators are the ones used in
{prf:ref}`cor-cc-banach-realizations`; the main theorems do not
depend on this subsection. [](#sec-cc-printed-banach-spaces)
defines the spaces, [](#sec-cc-printed-approximation)
constructs norm-controlled finite truncations,
[](#sec-cc-relative-multiplicative) computes the relative
class of each stage, and [](#sec-cc-printed-solecki-repair)
identifies the Solecki stages and the complexity classes.
[](#sec-cc-banach-limit) shows that at a limit stage the
condition on all lower rows cannot be replaced by a condition on the
top row. For $\alpha\geq2$ the inclusion $X_\alpha\to X_0$ is not
compact. Indeed, fix a node of rank $2$ and a vector $z\in Z$ of norm
one, and for each child $t$ of that node let $x_t$ have the leaf value
$z$ at the first child of $t$ and all other leaf values zero. These
elements have norm one in $X_\alpha$ and are at distance one from one
another in $X_0$.

(sec-cc-printed-banach-spaces)=
### The spaces

Fix $0<\alpha<\omega_1$ and a nontrivial separable Banach
space $Z$. For readability, write $T=I^\alpha$ for the rooted tree
of node indices, put $r(v)=\gamma$ for $v\in I_\gamma^\alpha$,
and write $v[k]$ for the child
$(k,\boldsymbol n;\gamma_k,\boldsymbol\beta)$ of
$v=(\boldsymbol n;\boldsymbol\beta)$. Thus the root has rank
$\alpha$, and $r(v[k])=r(v)_k$.
Write $T_{\leq\gamma}$ and $T_{<\gamma}$ for the corresponding
sets of nodes. For every $v$ and every $\gamma<r(v)$, the set

$$
 \{k:r(v[k])<\gamma\}
$$

is finite. Each node has finitely many ancestors. Every
$\gamma\leq\alpha$ occurs as a node rank: from a node of larger
rank, choose a child of rank at least $\gamma$ and continue;
the descent terminates because ordinals admit no infinite
strictly decreasing sequence.

The row at a nonleaf $v$ is
$\boldsymbol{x}(v)=(kx(v[k]))_{k\in\mathbb N}$, and $x(v)$ is its limit
when this exists. At a leaf, the row is constantly $x(v)$.
Set

$$
 C_\gamma=\{(v,k):r(v[k])<\gamma<r(v)\}.
$$

These are the coordinates crossing level $\gamma$. With $X_0=c_0(T_0;Z)$ and
$X_{<\gamma}=\bigcap_{\xi<\gamma}X_\xi$, the recursive definition is

$$
\begin{split}
 X_\gamma=\{x\in X_{<\gamma}:\;&
   (\boldsymbol{x}(v))_{v\in T_{\leq\gamma}}
            \in c_0(T_{\leq\gamma};c(\mathbb N;Z)),\\
 & (kx(v[k]))_{(v,k)\in C_\gamma}\in c_0(C_\gamma;Z)\},
  \qquad 0<\gamma\leq\alpha.
\end{split}
$$ (eq-cc-printed-full-definition)

The first condition requires the rows up to level $\gamma$ to
converge and to be uniformly small off finite sets of nodes; the
second controls the coordinates crossing level $\gamma$, and makes
the norms increase with $\gamma$ ({prf:ref}`lem-cc-printed-banach`).
Both conditions are imposed at every stage, including limit stages.
Denote by
$\|x\|_\gamma$ the maximum of the two displayed $c_0$ norms;
$\|x\|_0$ is the usual norm on $c_0(T_0;Z)$.

:::{prf:lemma} Lemma A.1 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-printed-banach

For every $\gamma\leq\alpha$, $X_\gamma$ is a separable Banach
space. For $\xi<\gamma$ and $x\in X_\gamma$,

$$
 \|x\|_\xi\leq\|x\|_\gamma.
$$

Every node value of rank at most $\gamma$ is continuous on
$X_\gamma$, and $X_{<\gamma}$ has its projective Fréchet topology.
:::

:::{prf:proof}
The row coordinates contributing to $\|x\|_\xi$ also occur at
level $\gamma$. For a crossing coordinate $(v,k)\in C_\xi$,
either $r(v)\leq\gamma$, in which case
$\|kx(v[k])\|\leq\|\boldsymbol{x}(v)\|_\infty$, or
$r(v)>\gamma$, in which case $(v,k)\in C_\gamma$.
This proves the norm inequality, as in Lemma 10.7 of {cite}`LupiniJEMS2026`.
Node evaluation is bounded by the corresponding row norm.

Proceed by induction on $\gamma$. A Cauchy sequence in $X_\gamma$
is Cauchy in every earlier $X_\xi$ by the inequality just proved.
Completeness at earlier stages gives compatible limits, hence a
limit $x\in X_{<\gamma}$. Its two families in
{eq}`eq-cc-printed-full-definition` are the norm limits of the
corresponding families of the Cauchy sequence: each individual
coordinate is continuous on $X_{<\gamma}$, since it is formed
from node values of rank strictly below $\gamma$.
The two $c_0$ spaces are complete, so both limiting families
belong to those spaces and the convergence is in $\|\cdot\|_\gamma$.
Thus $X_\gamma$ is complete. The map to the product of the two
$c_0$ spaces is an isometry. Both factors are separable, so
$X_\gamma$ is separable. Finally, a countable projective
intersection of the earlier Banach spaces is Fréchet.
:::

(sec-cc-printed-approximation)=
### Finite-subtree truncations and norm-controlled approximation

For a finite set $F\subseteq T$, put
$\downarrow F=\{u:u\leq v\text{ for some }v\in F\}$,
where $u\leq v$ means that $u$ is a descendant of $v$ or equals $v$.
Given leaf coordinates $x$, let $P_Fx$ agree with $x$ on the
leaves in $\downarrow F$ and vanish on the other leaves.

:::{prf:lemma} Lemma A.2 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-printed-truncation

Let $0\leq\gamma\leq\alpha$, $x\in X_\gamma$, and
$F\subseteq T_{\leq\gamma}$ be finite. Then $P_Fx\in X_\alpha$.
At every node its value is $x(v)$ if $v\in\downarrow F$, and
zero otherwise. For every $\xi\leq\gamma$,

$$
 \|P_Fx\|_\xi\leq\|x\|_\xi.
$$

If $\gamma>0$ and $F\subseteq T_{<\gamma}$, then also

$$
 \|P_Fx\|_\alpha\leq\|x\|_\gamma.
$$ (eq-cc-printed-truncation-bound)
:::

:::{prf:proof}
Put $D=\downarrow F$ and $y=P_Fx$. Induction on node rank proves
the asserted formula for the values. At a node in $D$, the entire
subtree is retained, so its row agrees with the original row.
At a node outside $D$, its children can have nonzero values only
when they belong to $D$. There are only finitely many such edges:
the child must be a maximal node of $D$, hence a maximal member
of $F$. Thus a row outside $D$ is finitely supported and has
limit zero. Only finitely many of these rows can be nonzero.

We check membership at every stage, without discarding either
$c_0$ condition. If $\xi\leq\gamma$, each row of $y$ at rank
at most $\xi$ is obtained by setting some entries of the
corresponding row of $x$ to zero. It is convergent by the preceding
paragraph, and its norm is no larger. Each crossing coordinate
at level $\xi$ is likewise either unchanged or zero. Both
families therefore satisfy their $c_0$ conditions, and
$\|y\|_\xi\leq\|x\|_\xi$.
If $\xi>\gamma$, the rows inside $D$ form a subfamily of the
$c_0$ family of rows of $x$ at level $\gamma$; the remaining
nonzero rows are the finitely many boundary rows just described.
A nonzero crossing coordinate at level $\xi$ must cross from
outside $D$ to a maximal node of $D$, so there are only finitely
many. This proves $y\in X_\xi$ at all remaining stages.

Suppose now that $F\subseteq T_{<\gamma}$. Rows inside $D$,
and boundary rows whose parent has rank at most $\gamma$, are
bounded by $\|x\|_\gamma$. For a nonzero entry in a boundary
row of rank greater than $\gamma$, the retained child has rank
strictly below $\gamma$. The entry is therefore a crossing
coordinate in $C_\gamma$, and has the same bound. Since
$C_\alpha$ is empty, this proves
{eq}`eq-cc-printed-truncation-bound`.
:::

:::{prf:lemma} Lemma A.3 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-printed-density-balls

The space $X_\alpha$ is dense in $X_\gamma$ for every
$\gamma<\alpha$. For $0<\gamma<\alpha$ and every $r>0$,

$$
 B_\gamma(r)\subseteq
       \overline{B_\alpha(r)}^{\,X_{<\gamma}},
 \qquad B_\xi(r)=\{x\in X_\xi:\|x\|_\xi\leq r\}.
$$ (eq-cc-printed-ball-closure)
:::

:::{prf:proof}
Fix $x\in X_\gamma$ and $\varepsilon>0$. Choose a finite set
$E\subseteq T_{\leq\gamma}$ outside which the row norms of $x$
are at most $\varepsilon$, and a finite set $A\subseteq C_\gamma$
outside which the crossing-coordinate norms are at most
$\varepsilon$. For $\gamma=0$, take $A=\varnothing$ and let $E$ consist of the
finitely many leaf coordinates of norm greater than $\varepsilon$. Put

$$
 F=E\cup\{v[k]:(v,k)\in A\}.
$$

All rows indexed by $E$ are retained in full by $P_F$; all crossing
coordinates indexed by $A$ are also retained. In the other rows
and crossing coordinates, the error consists of entries of $x$
that have been set to zero, and is bounded by $\varepsilon$.
Thus $\|x-P_Fx\|_\gamma\leq\varepsilon$.
{prf:ref}`lem-cc-printed-truncation` gives $P_Fx\in X_\alpha$,
proving density.

For {eq}`eq-cc-printed-ball-closure`, let $x\in B_\gamma(r)$.
A neighbourhood of $x$ in $X_{<\gamma}$ contains a neighbourhood
given by $\|x-y\|_\xi<\varepsilon$ for some $\xi<\gamma$;
this follows from monotonicity of the earlier norms. Carry out
the preceding truncation at level $\xi$, with error less than
$\varepsilon$. The resulting finite set $F$ is contained in
$T_{\leq\xi}\subseteq T_{<\gamma}$. Applying
{eq}`eq-cc-printed-truncation-bound` to $x\in X_\gamma$ gives
$P_Fx\in B_\alpha(r)$, proving the closure assertion.
:::

(sec-cc-relative-multiplicative)=
### Relative multiplicative complexity at every stage

The defining conditions give a relative multiplicative upper bound
at each stage. An insertion map from a weighted sequence space
provides the matching lower bound, through the following fact.

:::{prf:lemma} Lemma A.4 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-c0-cube-trace

The set $c_0\cap[-1,1]^{\mathbb N}$ is not
$\boldsymbol\Sigma^0_3$ in the product cube.
:::

:::{prf:proof}
Indeed, if this trace were $\boldsymbol{\Sigma}^0_3$ in the cube,
it would be $\boldsymbol{\Sigma}^0_3$ in $\mathbb R^{\mathbb N}$, since the cube is closed. Taking its countably many positive
integer dilates would make $c_0$ a $\boldsymbol{\Sigma}^0_3$ subgroup of
$\mathbb R^{\mathbb N}$. Since $c_0$ is $\boldsymbol{\Pi}^0_3$ in $\mathbb R^{\mathbb N}$,
{prf:ref}`prop-cc-pi3-local`, applied to the supremum-norm balls
$V_m=c_0\cap[-1/m,1/m]^{\mathbb N}$, would make some $V_m$ a $G_\delta$
subset of $\mathbb R^{\mathbb N}$. But $V_m$ is dense and meager in the compact
cube $[-1/m,1/m]^{\mathbb N}$: it is contained in the union over $k$ of
the closed nowhere dense sets on which $|x_n|\leq1/(2m)$ for all
$n\geq k$. Thus $V_m$ cannot be $G_\delta$ in that cube, a
contradiction.
:::

:::{prf:lemma} Lemma A.5 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-printed-relative-pi3

For every $0<\gamma\leq\alpha$, the complexity class of
$X_\gamma$ in $X_{<\gamma}$ is $\boldsymbol{\Pi}^0_3$.
:::

:::{prf:proof}
First, $X_\gamma\in\boldsymbol{\Pi}^0_3(X_{<\gamma})$ follows
directly from {eq}`eq-cc-printed-full-definition`.
For a countable set $I$, a family $(z_{i,k})$ belongs to
$c_0(I;c(\mathbb N;Z))$ precisely when each row converges and

$$
 \forall m\in\mathbb N\ \exists F\subseteq I\text{ finite}\quad
 \forall i\notin F\ \forall k\in\mathbb N\quad
 \|z_{i,k}\|\leq2^{-m}.
$$

Row convergence is the Cauchy condition, hence is
$\boldsymbol{\Pi}^0_3$ in the product topology. For fixed $m,F$,
the remaining conditions are closed, so the displayed condition
is also $\boldsymbol{\Pi}^0_3$. Likewise $c_0(C_\gamma;Z)$ is
$\boldsymbol{\Pi}^0_3$ in the coordinatewise topology.
The coordinate maps in {eq}`eq-cc-printed-full-definition` are
continuous on $X_{<\gamma}$ by {prf:ref}`lem-cc-printed-banach`.

For the lower bound we give a full insertion construction.
If $u\leq w$, let $p(w,u)$ be the product of the child indices
along the path from $w$ to $u$, with $p(w,w)=1$.
For every fixed $w$ and $R\geq1$,

$$
 \{u\leq w:p(w,u)\leq R\}\text{ is finite}.
$$ (eq-cc-printed-finite-products)

Indeed, induction on $r(w)$ applies: apart from $w$, the set is
a union over the finitely many children $w[k]$ with $k\leq R$
of the corresponding finite sets with bound $R/k$.

Choose a node $v$ of rank $\gamma$. For $t=(t_k)\in c_0(\mathbb N;Z)$,
define leaf coordinates $\Phi_v(t)$ by

$$
 \Phi_v(t)(u)=
 \begin{cases}
  t_k/p(v[k],u),&u\leq v[k]\text{ for some }k,\\
  0,&u\not\leq v.
 \end{cases}.
$$

The same formula gives the values at all proper descendants of
$v$. At each such node the row is constant with that value;
all node values outside the subtree of $v$ that are defined
below rank $\gamma$ are zero. Formula
{eq}`eq-cc-printed-finite-products` and $t_k\to0$ show that the
family of norms of these constant rows is a $c_0$ family.

Fix $\xi<\gamma$. A crossing coordinate whose parent is a
proper descendant of $v$ equals the value at that parent.
Each parent has only finitely many crossing children, so this
family is again $c_0$. The only other possibly nonzero crossing
coordinates have parent $v$; there are finitely many, namely
those with $r(v[k])<\xi$, and their values are $kt_k$.
Consequently $\Phi_v(t)\in X_\xi$ and

$$
 \|\Phi_v(t)\|_\xi\leq
 \max\bigl\{\|t\|_\infty,
          \max_{r(v[k])<\xi}k\|t_k\|\bigr\},
$$

where a maximum over an empty set is zero. This proves that
$\Phi_v:c_0(\mathbb N;Z)\to X_{<\gamma}$ is continuous and linear.
At level $\gamma$, all defining conditions are already satisfied
except convergence of the row at $v$. That row is $(kt_k)_k$.
Thus

$$
 \Phi_v(t)\in X_\gamma
       \quad\Longleftrightarrow\quad (kt_k)_k\text{ converges in }Z.
$$ (eq-cc-printed-insertion)

Choose $z\in Z$ with $\|z\|=1$. The map
$[-1,1]^\mathbb N\to c_0(\mathbb N;Z)$ defined by

$$
 t_{2j}=\frac{a_jz}{2j},\qquad t_{2j-1}=0
$$

is continuous for the product topology on the cube and the norm
topology on $c_0$. By {eq}`eq-cc-printed-insertion`, the preimage
of $X_\gamma$ under its composition with $\Phi_v$ is
$c_0\cap[-1,1]^\mathbb N$. {prf:ref}`lem-cc-c0-cube-trace` shows that this trace
is not $\boldsymbol{\Sigma}^0_3$. Hence
$X_\gamma\notin\boldsymbol{\Sigma}^0_3(X_{<\gamma})$,
which proves the assertion at every stage.
:::

(sec-cc-printed-solecki-repair)=
### The Solecki stages and the multiplicative realisations

The norm-controlled approximations and relative complexity estimates
now identify each Solecki stage. These identities determine the
ranks of the multiplicative models.

:::{prf:theorem} Theorem A.6 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-printed-solecki-stages

For the spaces defined by {eq}`eq-cc-printed-full-definition`,
and every countable ordinal $\beta$ with $1+\beta\leq\alpha$,

$$
 s_\beta^{X_\alpha}(X_0)
   =s_\beta^{X_{<\alpha}}(X_0)
   =X_{<(1+\beta)}.
$$ (eq-cc-printed-solecki-stages)

These are equalities of Fréchet subspaces with their canonical
topologies. If $\alpha=1+\rho$, then $X_\alpha$ and $X_{<\alpha}$
have Solecki ranks $\rho+1$ and $\rho$, respectively, in $X_0$.
:::

:::{prf:proof}
We first show, for $0<\gamma<\alpha$, that

$$
 s_1^{X_\alpha}(X_{<\gamma})
    =s_1^{X_{<\alpha}}(X_{<\gamma})=X_\gamma.
$$ (eq-cc-printed-one-step)

Apply {prf:ref}`lem-cc-characterize-solecki`. Its hypotheses for $N=X_\alpha$ and
$H=X_\gamma\subseteq X_{<\gamma}$ hold by
{prf:ref}`lem-cc-printed-density-balls` and
{prf:ref}`lem-cc-printed-relative-pi3`: $N$ is dense in $H$, $H$ is
$\boldsymbol{\Pi}^0_3$, and the closure in $X_{<\gamma}$ of
every zero neighbourhood of $N$ contains a zero neighbourhood of
$H$, by {eq}`eq-cc-printed-ball-closure`.
For $N=X_{<\alpha}$, density follows from the density of
$X_\alpha$. A zero neighbourhood of $X_{<\alpha}$ pulls back to
a zero neighbourhood of $X_\alpha$, since the inclusion is
continuous. Its closure therefore has the same required property.
This proves {eq}`eq-cc-printed-one-step` for both subspaces.

Now let $N$ be either $X_\alpha$ or $X_{<\alpha}$ and induct on
$\beta$ in {eq}`eq-cc-printed-solecki-stages`.
For $\beta=0$, density gives $s_0^N(X_0)=X_0=X_{<1}$.
If $\beta=\delta+1$ and $1+\beta\leq\alpha$, then
$0<1+\delta<\alpha$, and

$$
 s_{\delta+1}^N(X_0)
  =s_1^N(X_{<(1+\delta)})
  =X_{1+\delta}=X_{<(1+(\delta+1))}
$$

by {eq}`eq-cc-printed-one-step`. At a nonzero limit $\beta$,

$$
 s_\beta^N(X_0)
   =\bigcap_{\delta<\beta}X_{<(1+\delta)}
   =X_{<\beta}=X_{<(1+\beta)}.
$$

The topologies at limits are the projective topologies; at other
stages they agree by uniqueness of the compatible Polish group
topology on a Polish subgroup. This proves the stage identities,
including the endpoint $\beta=\alpha$ when $\alpha$ is infinite.

Write $\alpha=1+\rho$. {prf:ref}`lem-cc-printed-relative-pi3` gives
$X_\alpha\ne X_{<\alpha}$ and
$X_\alpha\in\boldsymbol{\Pi}^0_3(X_{<\alpha})$.
By {prf:ref}`thm-cc-characterize-solecki`, applied in $X_{<\alpha}$, this implies
$s_1^{X_\alpha}(X_{<\alpha})=X_\alpha$. Thus
{eq}`eq-cc-printed-solecki-stages` gives

$$
 s_\rho^{X_\alpha}(X_0)=X_{<\alpha}\ne X_\alpha,
 \qquad s_{\rho+1}^{X_\alpha}(X_0)=X_\alpha.
$$

Its rank is $\rho+1$. The stage $\rho$ for $X_{<\alpha}$ is
itself. For $\beta<\rho$, the inclusion
$X_{<\alpha}\subseteq X_{1+\beta}$ and properness of
$X_{1+\beta}$ in $X_{<(1+\beta)}$ show that the earlier stage
is strictly larger. Hence its rank is $\rho$.
:::

:::{prf:corollary} Corollary A.7 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: cor-cc-printed-multiplicative

Let $\lambda$ be zero or a countable limit ordinal and let
$n<\omega$. For $\alpha=1+\lambda+n$, the complexity class of
$X_\alpha$ in $X_0$ is
$\boldsymbol{\Pi}^0_{1+\lambda+n+2}$, and its Solecki rank is
$\lambda+n+1$. For a positive countable limit $\lambda$, in the
construction with $\alpha=\lambda$, the complexity class of
$X_{<\lambda}$ in $X_0$ is $\boldsymbol{\Pi}^0_\lambda$, and
its Solecki rank is $\lambda$.
:::

:::{prf:proof}
For the first assertion the preceding Solecki subgroup is
$X_{<\alpha}$, by {prf:ref}`thm-cc-printed-solecki-stages` with
$\rho=\lambda+n$. {prf:ref}`lem-cc-printed-relative-pi3` implies
$X_\alpha\notin D(\boldsymbol{\Pi}^0_2)(X_{<\alpha})$,
since $D(\boldsymbol{\Pi}^0_2)\subseteq\boldsymbol{\Sigma}^0_3$.
{prf:ref}`thm-cc-complexity`(2a) now gives the stated
complexity class. At a positive limit, the rank assertion for
$X_{<\lambda}$ follows from the same theorem, and
{prf:ref}`thm-cc-complexity`(1) gives its complexity class.
:::

(sec-cc-banach-limit)=
### The condition on all lower rows

The weighted top row is

$$
 q_\alpha(x)=\bigl(kx(k;\alpha_k)\bigr)_{k\in\mathbb N},
 \qquad x\in X_{<\alpha}.
$$

At a limit stage, the first condition in
{eq}`eq-cc-printed-full-definition` concerns the rows at all nodes of
rank at most $\alpha$, not only the top row. The following example
shows that convergence of the top row does not imply this condition,
and that neither does a uniform bound on the lower norms.

:::{prf:example} Example A.8 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: ex-cc-banach-limit

Take $Z=\mathbb R$, $\alpha=\omega$, and $\omega_k=k$ in the notation
of the present tree construction. There is a continuous map

$$
 [-1,1]^{\mathbb N}\longrightarrow X_{<\omega},\qquad a\longmapsto x(a),
$$

such that

$$
 \sup_{j<\omega}\|x(a)\|_{X_j}=\sup_k|a_k|,
 \qquad \boldsymbol{x(a)}(\omega)=0,
 \qquad x(a)\in X_\omega\ \Longleftrightarrow\ a\in c_0.
$$

In particular, for $a=(1,1,\ldots)$, the point $x(a)$ of $X_{<\omega}$
has bounded norms and zero weighted top row, but does not belong to
$X_\omega$.
:::

:::{prf:proof}
Put $M_k=2^k$. Define $u^k$ on the leaf coordinates $I_0^\omega$,
supported only on the branch with top child $(k;k)$.
Its nonzero coordinates are

$$
 u^k(j_1,\ldots,j_{k-1},M_k,k;0,1,\ldots,k)
       =\frac{1}{M_kj_1\cdots j_{k-1}}
       \qquad(j_1,\ldots,j_{k-1}\in\mathbb N).
$$

For $k=1$ the product and the list of $j$'s are empty. All other
leaf coordinates are zero. Below the node $(M_k,k;k-1,k)$,
the weighted rows are constant with the prescribed value of their
parent. At the node $(k;k)$, the weighted row has just one nonzero
entry, equal to $1$ at index $M_k$, and has limit zero.
Every top-child value $u^k(\ell;\ell)$ is therefore zero.

For finite $j$, the crossing coordinates are zero: the only possible
crossing coordinates come from the root of degree $\omega$,
and its child values vanish. The norms of the rows of rank at most $j$
give directly

$$
 \|u^k\|_{X_j}=
 \begin{cases}
  2^{-k},&j<k,\\
   1,&j\geq k.
  \end{cases}.
$$

The required $c_0$ conditions hold within each branch: the product
lengths are bounded by its finite depth, so only finitely many row
coordinates can exceed any fixed positive threshold.

For $a\in[-1,1]^{\mathbb N}$, define $x(a)$ by the disjoint branch sum
$\sum_k a_ku^k$. For every finite $j$ this series converges in
$X_j$: after branch $K\geq j$, its tail norm is at most $2^{-(K+1)}$.
More precisely,

$$
 \|x(a)\|_{X_j}
 =\max\left\{\max_{1\leq k\leq j}|a_k|,
             \sup_{k>j}2^{-k}|a_k|\right\},
$$ (eq-cc-limit-spike-norm)

with the first maximum interpreted as zero for $j=0$.
This also proves continuity from the product cube to every $X_j$,
hence to $X_{<\omega}$, and the asserted uniform norm equality.

The weighted top row is zero. At degree $\omega$, however, the
family of all lower-node rows of $x(a)$ contains the degree-$k$ rows at
$(k;k)$, whose norms are $|a_k|$. Thus its $c_0$ condition forces
$a_k\to0$. Conversely, if $a_k\to0$, the branch contributions
converge in the $X_\omega$ norm: each individual branch satisfies
the defining $c_0$ condition, and the tail norm is
$\sup_{k>K}|a_k|\to0$. Hence $x(a)\in X_\omega$.
:::

(sec-cc-additive-ranges)=
## Operator ranges of every successor additive complexity

We construct compact operator ranges in every countable successor
additive class $\boldsymbol{\Sigma}^0_\beta$, $\beta\geq2$, using
domains with separable biduals. The existence assertion was already
stated in Theorem 2.7 of {cite}`BDP2000`. We give a complete proof, based on
quotient norms and saturated fibres; {prf:ref}`rem-cc-additive-bdp`
compares it with the argument in {cite}`BDP2000`. The initial space is
$\ell_2(J)$, where $J$ is James space; higher weak-star derived ranks
provide the transfinite indices. After recalling the classical inputs
([](#sec-cc-classical-inputs)), we identify the successor
canonical models with quotient-norm completions, which gives control
of their biduals ([](#sec-cc-additive-quotient)), compute the
images of closed bounded sets, extend a multiplicative operator range
to an additive one, and construct the initial operators.

(sec-cc-classical-inputs)=
### Notation and classical inputs

We work over $\mathbb R$. The letter $B_E$ denotes the closed unit ball of a
Banach space $E$. For a Fréchet space $F$, its dual $F^*$
and bidual $F^{**}$ carry the strong dual topologies unless a weak-star
topology is specified. Original spaces are identified with their canonical
copies in their biduals. The canonical map of a Fréchet space
into its strong bidual is a topological embedding: the polars of
zero neighbourhoods are strongly bounded in the dual and recover
the original continuous seminorms. See also p. 38 of {cite}`BDP2000`.
For historical comparison with
{cite}`BDP2000,SaintRaymond1976`, the notation for multiplicative and additive classes
translates as

$$
 \mathcal{M}_\xi(Z)=\boldsymbol\Pi^0_{1+\xi}(Z),\qquad
 \mathcal{A}_\xi(Z)=\boldsymbol\Sigma^0_{1+\xi}(Z),\qquad
 \mathcal{M}^2_\xi(Z)=D(\boldsymbol\Pi^0_{1+\xi})(Z)
 \qquad(\xi<\omega_1).
$$

The fractional indices below refer to [the table of fractional indices](#tab-fractional-classes).
The order of ordinal addition matters:
$1+\xi=\xi$ when $\xi$ is an infinite limit ordinal.

For a linear subspace $L\subseteq E^*$, with $E$ separable Banach, write

$$
 L_{(0)}=L,\qquad
 L_{(1)}=\bigcup_{m\geq1}\overline{L\cap mB_{E^*}}^{\,w^*},\qquad
 L_{(\xi)}=\bigcup_{\zeta<\xi}(L_{(\zeta)})_{(1)}
 \quad(\xi>0).
$$

The first derived set is the set of weak-star limits of sequences from
$L$. Norm boundedness of such sequences follows from uniform boundedness;
conversely bounded weak-star closures are sequential because $E$ is
separable. At limit ordinals the displayed definition agrees with
taking the union of the preceding stages.

We use the following classical facts.
For a continuous injective linear map $A:E\to F$ between separable
Fréchet spaces, {prf:ref}`thm-cc-saint-raymond-rank`
and {prf:ref}`thm-cc-characterize-solecki` give

$$
 \begin{split}
 A(E)\in\boldsymbol\Pi^0_{1+\xi+1}(F)
 &\ \Longleftrightarrow\
 A^{-1}:A(E)\to E\text{ is Borel of class at most }\xi.
 \end{split}
$$ (eq-cc-additive-srcriterion)

Borel class at most $\xi$ means that inverse images of closed sets
are in $\boldsymbol\Pi^0_{1+\xi}$, relative to the domain. If $\xi$ is zero or a limit
ordinal, these conditions also imply $A(E)\in\boldsymbol\Pi^0_{1+\xi}(F)$.
When $E$ is Banach, these conditions are also equivalent to

$$
 (A^*F^*)_{(\xi)}=E^*,
$$

with the derived sets defined above.
If $E$ is finite-dimensional, $A(E)$ is closed in $F$ and $A^{-1}$
is continuous. Every $e^*\in E^*$ gives a continuous functional
$e^*\circ A^{-1}$ on $A(E)$, which extends to $F$ by the Hahn–Banach
theorem. Thus $A^*(F^*)=E^*$, and every derived set is $E^*$.
For an infinite-dimensional Banach domain, injectivity forces $F$ to
be infinite-dimensional as well, and the adjoint criterion is Saint
Raymond's theorem, in the form (Theorem 1.1, p. 39 of {cite}`BDP2000`).

For the classical formulations of the range–inverse equivalence, see
Corollaire 45 and Théorème 54, pp. 242, 249 of {cite}`SaintRaymond1976`.
Saint Raymond's degree is the least $\xi$ at which his canonical
model is $E$ (Corollaire 45). Stabilisation and
$v_{0,\xi}(N_\xi)=s_\xi^{A(E)}(F)$ give the required bound.
The multiplicative condition is stated in {cite}`BDP2000` for the absolute
Borel class of $A(E)$; for the classes occurring here this agrees with
membership in $\boldsymbol\Pi^0_{1+\xi+1}(F)$, by Lavrentiev's theorem.
We use the adjoint formulation only for a Banach domain; the
range–inverse equivalence in {eq}`eq-cc-additive-srcriterion` also applies
to Fréchet domains.

If $E$ is Banach and the inverse of $A$ is Borel of class at most $1$,
then

$$
 E+\ker A^{**}\text{ is norm closed in }E^{**}.
$$ (eq-cc-additive-closed-sum)

This is the classical closed-sum characterisation recorded in
Remark 1.6(4), p. 42 of {cite}`BDP2000`, which is stated there for a
separable Banach domain and a Fréchet target.
Here is a proof. Put $M=A^*(F^*)$ and $K=\ker A^{**}=M^\perp$.
The criterion gives $M_{(1)}=E^*$. By Baire category, one of the
absolutely convex weak-star compact sets
$\overline{M\cap mB_{E^*}}^{\,w^*}$ contains a norm neighbourhood
of zero in $E^*$ (take its difference with itself if necessary).
Taking polars, there is $c>0$ such that

$$
 c\|x\|_E\leq\sup_{f\in M\cap B_{E^*}}|f(x)|
 \leq\inf_{k\in K}\|x+k\|_{E^{**}}\qquad(x\in E).
$$

The quotient map $E\to E^{**}/K$ is thus an isomorphic embedding
of a Banach space, with closed image. Its inverse image under
$E^{**}\to E^{**}/K$ is $E+K$, proving
{eq}`eq-cc-additive-closed-sum`.

For a continuous injection $A:E\to F$, with $E$ separable Banach
and $F$ separable Fréchet, put $L=A^*(F^*)$.
Saint Raymond's canonical models give, for every countable $\xi$,
a separable Fréchet space $N_\xi$ and continuous injections

$$
 r_\xi:E\longrightarrow N_\xi,\qquad
 v_\xi:N_\xi\longrightarrow F,\qquad
 A=v_\xi r_\xi,
$$

such that $r_\xi(E)$ is dense in $N_\xi$ and

$$
 r_\xi^*(N_\xi^*)=L_{(\xi)},\qquad
 v_\xi^{-1}\text{ is Borel of class at most }\xi.
$$ (eq-cc-additive-models)

When $E$ is Banach and $\xi$ is a positive successor, $N_\xi$ is
Banach. At $\xi=0$, $N_0$ is the closure of $A(E)$ in $F$.
These statements are Théorèmes 31, 36, and 38 of {cite}`SaintRaymond1976`,
on pp. 233–237.

Finally, Ostrovskii's theorem says that, for a separable
nonquasireflexive Banach space $E$ and any countable $\eta$, there is
a linear subspace $\Gamma\subseteq E^*$ with

$$
 \Gamma_{(\eta)}\ne\Gamma_{(\eta+1)}=E^*;
$$ (eq-cc-additive-ostrov)

see unnumbered theorem, English translation p. 1 of {cite}`Ostrovskii1987`. Such a subspace is necessarily total.

(sec-cc-additive-quotient)=
### Successor canonical models as quotient-norm completions

We compare the canonical successor models with completions for a
norm defined by a total dual subspace. The quotient representation
of this completion gives the separable-bidual control needed for
the extension.

:::{prf:lemma} Lemma 12.3 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-additive-quotient

Let $E$ be separable Banach and let $M\subseteq E^*$ be a total linear
subspace, not necessarily norm closed. Define

$$
 p_M(x)=\sup\{\left\lvert f(x)\right\rvert:f\in M,\ \left\lVert f\right\rVert\leq1\},
 \qquad K=M^\perp\subseteq E^{**}.
$$

Let $E_M$ be the completion of $(E,p_M)$, with canonical dense
injection $j_M:E\to E_M$. If $q:E^{**}\to E^{**}/K$ is the quotient map,
then

$$
 E_M\cong\overline{q(E)}\subseteq E^{**}/K,\qquad
 j_M^*(E_M^*)=M_{(1)}.
$$ (eq-cc-additive-quotient-model)

In particular, $E^{****}$ separable implies $E_M^{**}$ separable.
:::

:::{prf:proof}
Restriction to the norm closure of $M$ is a surjective norm-one
quotient map

$$
 E^{**}\longrightarrow(\overline M^{\,\left\lVert\cdot\right\rVert})^*
$$

by Hahn–Banach. Its kernel is $K$, and its value on $x\in E$ has
norm $p_M(x)$. Consequently,

$$
 p_M(x)=\left\lVert x+K\right\rVert_{E^{**}/K}.
$$

This proves the first assertion of {eq}`eq-cc-additive-quotient-model`.

The bipolar theorem gives the precise unit-ball identity

$$
 j_M^*(B_{E_M^*})=\overline{M\cap B_{E^*}}^{\,w^*}.
$$

Taking positive integer dilates gives the second assertion of
{eq}`eq-cc-additive-quotient-model`.

Put $Q=E^{**}/K$. The second adjoint of the quotient map is a
surjection $E^{****}\to Q^{**}$. The closed-subspace inclusion
$E_M\subseteq Q$ induces an isometric embedding $E_M^{**}\to Q^{**}$.
Thus separability of $E^{****}$ implies separability of $E_M^{**}$.
:::

:::{prf:lemma} Lemma 12.4 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-additive-uniqueness

Suppose that $j_i:E\to F_i$, $i=1,2$, are continuous dense injections
into Banach spaces and

$$
 j_1^*(F_1^*)=j_2^*(F_2^*)\subseteq E^*.
$$

Then $\left\lVert j_1x\right\rVert$ and $\left\lVert j_2x\right\rVert$ are equivalent norms on $E$.
In particular, $F_1$ and $F_2$ are isomorphic through the map
identifying their dense copies of $E$.
:::

:::{prf:proof}
The bijection

$$
 U=(j_2^*)^{-1}j_1^*:F_1^*\longrightarrow F_2^*
$$

has closed graph: norm convergence in the two dual spaces gives norm
convergence of both adjoint images in $E^*$. The closed graph theorem,
also applied to $U^{-1}$, makes $U$ a Banach-space isomorphism.
Taking suprema over the dual unit balls yields

$$
 \left\lVert j_1x\right\rVert\leq\left\lVert U\right\rVert\,\left\lVert j_2x\right\rVert,\qquad
 \left\lVert j_2x\right\rVert\leq\left\lVert U^{-1}\right\rVert\,\left\lVert j_1x\right\rVert.
$$

The equivalent norms have isomorphic completions.
:::

:::{prf:corollary} Corollary 12.5 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: cor-cc-additive-successor-bidual

If $E^{****}$ is separable, every positive successor canonical model
$N_\xi$ of an injective operator with domain $E$ has separable bidual.
:::

:::{prf:proof}
Write $\xi=\zeta+1$, and take $M=L_{(\zeta)}$, where $L=A^*(F^*)$.
The model $N_\xi$ is Banach, and {eq}`eq-cc-additive-models` gives

$$
 r_\xi^*(N_\xi^*)=L_{(\xi)}=M_{(1)}=j_M^*(E_M^*).
$$

The subspace $M$ is total because it contains the total subspace $L$.
{prf:ref}`lem-cc-additive-uniqueness` identifies $N_\xi$ with $E_M$.
Now apply {prf:ref}`lem-cc-additive-quotient`.
:::

{prf:ref}`cor-cc-additive-successor-bidual` supplies the separable
bidual of the canonical successor model $N_\xi$ under the stated
$E^{****}$ hypothesis. The separable bidual of the extended domain is
justified in the proof of {prf:ref}`prop-cc-additive-extension` below.

### Images of closed bounded sets

The extension argument requires $G_\delta$ images of closed bounded
sets. Saturating such a set by the bidual kernel gives the required
image formula.

:::{prf:lemma} Lemma 12.6 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-additive-gdelta

Let $E$ be a Banach space with separable bidual, let $F$ be Fréchet,
and let $R:E\to F$ be a continuous injection. If

$$
 W=E+\ker R^{**}
$$

is norm closed in $E^{**}$, then $R(C)\in\boldsymbol\Pi^0_2(F)$
for every norm-closed bounded subset $C$ of $E$.
:::

:::{prf:proof}
Put $K=\ker R^{**}$. Since $E\cap K=\{0\}$, the decomposition
$W=E\oplus K$ gives a bounded projection $P:W\to E$.
The set

$$
 A=P^{-1}(C)=C+K
$$

is norm closed in $W$ and hence in $E^{**}$. Choose $r>0$ with
$C\subseteq rB_E$ and put $D=rB_{E^{**}}$.

The complement $E^{**}\setminus A$, being norm open in a separable
Banach space, is a countable union of closed norm balls.
Their intersections with $D$ are weak-star compact. The map
$R^{**}$ is weak-star continuous, so $R^{**}(D)$ is weak-star compact,
and $R^{**}(D\setminus A)$ is a countable union of weak-star compact
sets in $F^{**}$.

The set $A=C+K$ is saturated for the fibres of $R^{**}$.
Since $C\subseteq D$, this proves the exact identity

$$
 R(C)=R^{**}(D)\setminus R^{**}(D\setminus A).
$$ (eq-cc-additive-correct-ball)

Indeed, a fibre has a representative in $C$ if and only if all its
representatives belong to $A$; in that case the fibre meets $D$.
Otherwise every representative of that fibre in $D$ lies in
$D\setminus A$.
Weak-star compact sets in $F^{**}$ are closed for its Hausdorff
weak-star topology. Pulling {eq}`eq-cc-additive-correct-ball` back along the
continuous canonical map $F\to(F^{**},w^*)$ writes $R(C)$ as a closed
set minus a $\boldsymbol\Sigma^0_2$ set in $F$. It therefore belongs to $\boldsymbol\Pi^0_2(F)$.
:::

:::{prf:lemma} Lemma 12.7 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-additive-bounded-images

Let $E$ be Banach with separable bidual, let $F$ be separable Fréchet,
and let $S:E\to F$ be a continuous injection. If

$$
 S(E)\in\boldsymbol\Pi^0_{1+\theta+1}(F),\qquad 1\leq\theta<\omega_1,
$$

then $S(C)\in\boldsymbol\Pi^0_{1+\theta}(F)$ for every norm-closed bounded $C\subseteq E$.
:::

:::{prf:proof}
If $\theta$ is a nonzero limit ordinal, {eq}`eq-cc-additive-srcriterion` gives
$S(E)\in\boldsymbol\Pi^0_{1+\theta}(F)$ and $S^{-1}$ of Borel class at most $\theta$.
Thus $S(C)$ is relatively $\boldsymbol\Pi^0_{1+\theta}$ in $S(E)$, and consequently
belongs to $\boldsymbol\Pi^0_{1+\theta}(F)$.

Suppose $\theta=\delta+1$. Factor $S=v_\delta r_\delta$ through its
canonical model. Writing $L=S^*(F^*)$, we have

$$
 (r_\delta^*N_\delta^*)_{(1)}
 =(L_{(\delta)})_{(1)}
 =L_{(\theta)}=E^*.
$$

Therefore $r_\delta^{-1}$ is Borel of class at most $1$, by
{eq}`eq-cc-additive-srcriterion`. Formula {eq}`eq-cc-additive-closed-sum` and
{prf:ref}`lem-cc-additive-gdelta` imply

$$
 r_\delta(C)\in\boldsymbol\Pi^0_2(N_\delta).
$$

The inverse of $v_\delta$ has Borel class at most $\delta$.
Write $r_\delta(C)$ as a countable intersection of open subsets of
$N_\delta$. Their images are relatively $\boldsymbol\Sigma^0_{1+\delta}$ in
$v_\delta(N_\delta)$, so $S(C)$ is relatively
$\boldsymbol\Pi^0_{1+\delta+1}=\boldsymbol\Pi^0_{1+\theta}$ there.
By {eq}`eq-cc-additive-srcriterion`, the range $v_\delta(N_\delta)$ itself belongs
to $\boldsymbol\Pi^0_{1+\delta+1}(F)$. Hence $S(C)\in\boldsymbol\Pi^0_{1+\theta}(F)$.
This includes $\delta=0$, when $v_0$ is the inclusion of the closed
range closure into $F$.
:::

### The additive extension

We now enlarge a multiplicative operator range to obtain the
preceding additive class. The closed-sum criterion and bounded-set
estimates control the enlarged range and its intrinsic Banach topology.

:::{prf:proposition} Proposition 12.8 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: prop-cc-additive-extension

Let $\eta\geq1$ be countable. Suppose that $E$ is Banach with separable
fourth dual, $Y$ is separable Banach, and $T:E\to Y$ is an injective
compact operator with

$$
 T(E)\in\boldsymbol\Pi^0_{1+\eta+2}(Y)\setminus\boldsymbol\Pi^0_{1+\eta+1}(Y).
$$

Then there is a Banach space $\widetilde E$ with separable bidual,
containing a closed isomorphic copy $i(E)$ of $E$, and an injective
compact operator $\widetilde T:\widetilde E\to Y$ such that

$$
 \widetilde T i=T,\qquad
 \widetilde T(\widetilde E)\in
 \boldsymbol\Sigma^0_{1+\eta+1}(Y)\setminus\boldsymbol\Pi^0_{1+\eta+1}(Y).
$$
:::

:::{prf:proof}
Use the factorisation

$$
 T=v_\eta r_\eta,\qquad r=r_\eta:E\to N_\eta.
$$

The criterion {eq}`eq-cc-additive-srcriterion` gives

$$
 (r^*N_\eta^*)_{(1)}
 =(T^*Y^*)_{(\eta+1)}=E^*.
$$

Thus $r^{-1}$ is Borel of class at most $1$, and
$E+K$ is norm closed in $E^{**}$, where $K=\ker r^{**}$.

The canonical image of a complete Fréchet space in its strong
bidual is closed, and carries its original topology. Consequently

$$
 Z=(r^{**})^{-1}(N_\eta)\subseteq E^{**}
$$

is a norm-closed subspace. Define

$$
 \widetilde E=Z/K,\qquad
 \widetilde T(w+K)=T^{**}w\quad(w\in Z).
$$ (eq-cc-additive-extension)

Here $K\subseteq\ker T^{**}$ because $T=v_\eta r$, so the definition
is independent of the representative. Compactness of $T$ implies
that $T^{**}$ takes values in the canonical copy of $Y$ and is
compact as an operator $E^{**}\to Y$. It follows, by lifting elements
of a quotient unit ball to representatives of norm at most $2$,
that $\widetilde T$ is compact.

The map $r^{**}$ induces a continuous injection

$$
 \widetilde r:\widetilde E\to N_\eta,\qquad
 \widetilde r(w+K)=r^{**}w,
$$

and $\widetilde T=v_\eta\widetilde r$.
Thus $\widetilde T$ is injective.
The map $i:E\to\widetilde E$, $i(x)=x+K$, is an isomorphic embedding
with closed range: its range is $(E+K)/K$, which is closed because
$E+K$ is norm closed, and $E\cap K=\{0\}$.
Moreover, $\widetilde T i=T$.
Since $Z$ is a closed subspace of $E^{**}$ and $\widetilde E$ is a
quotient of $Z$, its bidual is a quotient of $Z^{**}$, which embeds
into $E^{****}$. Therefore $\widetilde E^{**}$ is separable.

To prove the additive upper bound, put

$$
 F_m=r^{**}(mB_{E^{**}})\cap N_\eta\qquad(m\geq1).
$$

Each $F_m$ is closed in $N_\eta$: it is the inverse image of a
weak-star compact subset of $N_\eta^{**}$ under the canonical map.
It is also bounded in $N_\eta$. Indeed, the continuous map
$r^{**}:E^{**}\to N_\eta^{**}$ sends $mB_{E^{**}}$ to a bounded set
in the strong bidual, and the canonical copy of $N_\eta$ carries the
induced topology.
We have

$$
 \begin{split}
 \widetilde r(\widetilde E)
 &=r^{**}(E^{**})\cap N_\eta=\bigcup_{m\geq1}F_m,\\
 \widetilde T(\widetilde E)&=\bigcup_{m\geq1}v_\eta(F_m).
 \end{split}
$$ (eq-cc-additive-union)

If $\eta$ is a nonzero limit ordinal, {eq}`eq-cc-additive-srcriterion` gives
$v_\eta(N_\eta)\in\boldsymbol\Pi^0_{1+\eta}(Y)$. Since $v_\eta^{-1}$ has Borel class
at most $\eta$ and $F_m$ is closed, we obtain
$v_\eta(F_m)\in\boldsymbol\Pi^0_{1+\eta}(Y)$.

If $\eta$ is a successor, $N_\eta$ is Banach and its bidual is separable
by {prf:ref}`cor-cc-additive-successor-bidual`. Moreover,
$v_\eta(N_\eta)\in\boldsymbol\Pi^0_{1+\eta+1}(Y)$ by {eq}`eq-cc-additive-srcriterion`.
Apply {prf:ref}`lem-cc-additive-bounded-images` to $v_\eta$ and the closed bounded
set $F_m$ to obtain the same conclusion
$v_\eta(F_m)\in\boldsymbol\Pi^0_{1+\eta}(Y)$.
In both cases, {eq}`eq-cc-additive-union` proves

$$
 \widetilde T(\widetilde E)\in\boldsymbol\Sigma^0_{1+\eta+1}(Y).
$$

Finally, suppose that $\widetilde T(\widetilde E)$ belonged to
$\boldsymbol\Pi^0_{1+\eta+1}(Y)$. Its inverse would be Borel of class at most $\eta$
by {eq}`eq-cc-additive-srcriterion`. Since $i(E)$ is closed in $\widetilde E$,
its image $T(E)=\widetilde T(i(E))$ would then be relatively
$\boldsymbol\Pi^0_{1+\eta}$ in $\widetilde T(\widetilde E)$.
Intersecting a $\boldsymbol\Pi^0_{1+\eta}$ representative in $Y$ with a
$\boldsymbol\Pi^0_{1+\eta+1}$ range gives $T(E)\in\boldsymbol\Pi^0_{1+\eta+1}(Y)$, contradicting
the starting hypothesis. The same extension is
Lemma 6.4 of {cite}`LupiniOperatorImages2026`; as $\widetilde T$ extends $T$, its range
is dense when that of $T$ is.
:::

### Constructing the input operators

To apply the extension, we need compact injective operators of
prescribed multiplicative rank whose domains have separable fourth
dual. We obtain them from weak-star derived subspaces of $\ell_2(J)^*$.

:::{prf:lemma} Lemma 12.9 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-additive-seed

Let $J$ be separable James space, and put

$$
 E=\bigl(\bigoplus_{n\geq1}J\bigr)_{\ell_2}.
$$

For every countable $\eta\geq1$, there is an injective nuclear operator
$T:E\to\ell_2$ with

$$
 T(E)\in\boldsymbol\Pi^0_{1+\eta+2}(\ell_2)\setminus\boldsymbol\Pi^0_{1+\eta+1}(\ell_2).
$$

The space $E^{****}$ is separable.
:::

:::{prf:proof}
James space has separable dual and is quasi-reflexive of order one
(Example, item (iii), p. 523 of {cite}`James1950`). Since its bidual is a finite-dimensional extension
of $J$, repeated dualisation shows that its duals through the fourth are
separable. Hence the fourth dual of $\ell_2(J)$ is separable. The space
$E$ is nonquasireflexive because
$E^{**}/E$ contains the infinitely many independent bidual defects of
its summands.

Choose $\Gamma\subseteq E^*$ satisfying {eq}`eq-cc-additive-ostrov`, and put
$M=\overline\Gamma^{\,\left\lVert\cdot\right\rVert}$.
Since $E^*$ is separable, choose a sequence $(f_k)$ norm dense in
$B_M$. Define

$$
 Tx=(2^{-k}f_k(x))_{k\geq1}\in\ell_2.
$$ (eq-cc-additive-seed)

The subspace $M$ is total, so $T$ is injective.
The formula is a nuclear representation since
$\sum_k2^{-k}\left\lVert f_k\right\rVert<\infty$.
For $L=T^*(\ell_2)$ we have

$$
 L\subseteq M,\qquad \overline L^{\,\left\lVert\cdot\right\rVert}=M,
$$

because $T^*e_k=2^{-k}f_k$.

We record why taking norm closures causes no difficulty.
If $A$ is a linear subspace of $E^*$, then

$$
 A_{(1)}=(\overline A^{\,\left\lVert\cdot\right\rVert})_{(1)}.
$$

For the nontrivial inclusion, approximate the $j$th member of any
weak-star convergent sequence in $\overline A$ by a member of $A$
within norm distance $1/j$. The approximating sequence is bounded
and has the same weak-star limit. Applying this identity to
$L\subseteq M$ and to $\Gamma\subseteq M$ gives

$$
 L_{(1)}=M_{(1)}=\Gamma_{(1)}.
$$

Transfinite induction therefore gives
$L_{(\xi)}=\Gamma_{(\xi)}$ for every $\xi\geq1$.
In particular,

$$
 L_{(\eta)}\ne L_{(\eta+1)}=E^*.
$$

The two applications of {eq}`eq-cc-additive-srcriterion`, at $\eta+1$ and
at $\eta$, give the asserted multiplicative bounds.
:::

This is a variant of the compact-range construction in
Theorem 2.6 of {cite}`BDP2000`; we include the dual estimates needed here.

:::{prf:theorem} Theorem 12.1 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-additive-ranges

Let $\lambda$ be zero or a countable limit ordinal, let $1\leq n<\omega$,
and put

$$
 \alpha=\lambda+n,\qquad \beta=1+\lambda+n=1+\alpha.
$$

There exist a Banach space $X_\beta$ with separable bidual and a compact
injective linear operator

$$
 T_\beta:X_\beta\longrightarrow\ell_2
$$

such that

$$
 T_\beta(X_\beta)\in\boldsymbol\Sigma^0_\beta(\ell_2)\setminus\boldsymbol\Pi^0_\beta(\ell_2).
$$

Equivalently, writing $H=T_\beta(X_\beta)$, its Borel index is

$$
 \ell_{\boldsymbol\Delta}(H;\ell_2)=
 \begin{cases}
  \lambda+\tfrac12,&n=1,\\
  \lambda+n-1+\tfrac12-\varepsilon,&n\geq2.
 \end{cases}
$$

The Solecki rank of $H$ in $\ell_2$ is exactly $\alpha$, and

$$
 H\in\boldsymbol\Sigma^0_2\bigl(s_{\lambda+n-1}^H(\ell_2)\bigr).
$$

Thus, for $n\geq2$, the additive alternative in
{prf:ref}`thm-cc-complexity`(2d) is realised.
:::

:::{prf:proof}
Put $\eta=\lambda+(n-1)$, so $\alpha=\eta+1$ and
$\beta=1+\eta+1$.
First suppose $\beta=2$. The compact diagonal operator

$$
 T_2:\ell_2\to\ell_2,\qquad T_2(x)=(2^{-k}x_k)_k,
$$

has a $\boldsymbol\Sigma^0_2$ range: the image of every closed ball is compact.
Its range is dense and proper, so it is not a $\boldsymbol\Pi^0_2$ subgroup.
Indeed, every $\boldsymbol\Pi^0_2$ subgroup of a Polish group is closed.
Thus the complexity class of $T_2(\ell_2)$ in $\ell_2$ is $\boldsymbol\Sigma^0_2$.

For all other indices in the theorem, $\eta\geq1$. Apply {prf:ref}`lem-cc-additive-seed` and
{prf:ref}`prop-cc-additive-extension`. The resulting operator has range in

$$
 \boldsymbol\Sigma^0_{1+\eta+1}\setminus\boldsymbol\Pi^0_{1+\eta+1}
 =\boldsymbol\Sigma^0_\beta\setminus\boldsymbol\Pi^0_\beta,
$$

as required.

The range $H$ is Polish by transporting the Banach topology of
the domain; the Lusin–Souslin theorem identifies its Borel structure
with the inherited one.
Since $H\in\boldsymbol\Sigma^0_\beta\subseteq\boldsymbol\Pi^0_{\beta+1}$, minimality of
the Solecki subgroups {prf:ref}`thm-cc-characterize-solecki` gives
$s_\alpha^H(\ell_2)=H$.
If its rank were $\rho<\alpha=\eta+1$, then

$$
 H\in\boldsymbol\Pi^0_{1+\rho+1}(\ell_2)
 \subseteq\boldsymbol\Pi^0_{1+\eta+1}(\ell_2)=\boldsymbol\Pi^0_\beta(\ell_2),
$$

a contradiction. Thus its rank is exactly $\alpha$.
Finally, {prf:ref}`cor-cc-relativize`, applied at stage $\eta$ to
the additive upper bound, gives

$$
 H\in\boldsymbol\Sigma^0_2(s_\eta^H(\ell_2)).
$$

For $\eta=0$ this also follows immediately by restricting to the
closed subgroup $\overline H$.
:::

:::{prf:remark}
:label: rem-cc-operator-images-additive

The classification of operator images in the additive Borel classes is
developed systematically in {cite}`LupiniOperatorImages2026`, which takes the construction of
this section as one of its inputs.
:::

:::{prf:theorem} Banakh–Dobrowolski–Plichko {cite}`BDP2000`, Lupini, Theorem 12.1 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-successor-additive

Let $\lambda$ be zero or a countable limit, let $1\leq n<\omega$, and put
$\beta=1+\lambda+n$. There are a Banach space $X$ with separable bidual and a
compact injective linear operator $T\colon X\to\ell_2$ whose range $H$
satisfies
$H\in\boldsymbol{\Sigma}^0_\beta(\ell_2)\setminus\boldsymbol{\Pi}^0_\beta(\ell_2)$.
The Solecki rank of $H$ in $\ell_2$ is $\lambda+n$, and
$H\in\boldsymbol{\Sigma}^0_2\bigl(s^H_{\lambda+n-1}(\ell_2)\bigr)$.
:::

:::{prf:proof}
This is {prf:ref}`thm-cc-additive-ranges`, with $\alpha=\lambda+n$.
:::

The existence assertion is Theorem 2.7 of {cite}`BDP2000`. The paper
{cite}`LupiniPolishSubgroupsArXiv2026` gives a complete proof, using a
quotient-norm construction and a saturated-fibre calculation in place of the
norm-closedness and ball-image steps in Case 2 of the proof of
Theorem 1.10 of {cite}`BDP2000`, which is used for the classes
$\boldsymbol{\Sigma}^0_{1+\lambda+n+1}$ with $n\geq1$. For $n\geq2$ these
ranges realise the additive alternative in
{prf:ref}`thm-cc-solecki-rank-classes`.

:::{prf:corollary} A question of Hjorth, Kechris and Louveau
:label: cor-cc-hkl-question

Let $\lambda$ be zero or a countable limit and let $2\leq n<\omega$. There is a
continuous action of a Polish group on a Polish space whose orbit equivalence
relation is potentially $\boldsymbol{\Sigma}^0_{1+\lambda+n}$ but not
potentially $\boldsymbol{\Pi}^0_{1+\lambda+n}$; in the terminology of
p. 65 of {cite}`HKL1998`, its potential class is
$\boldsymbol{\Sigma}^0_{1+\lambda+n}$. In particular, $\boldsymbol{\Sigma}^0_3$
is the potential class of the orbit equivalence relation of a continuous action
of a Polish group (Subsection 1.5 of {cite}`LupiniPolishSubgroupsArXiv2026`). None of
these classes is the potential class of the orbit equivalence relation of a
Borel action of a closed subgroup of $S_\infty$ (Theorem 1 of {cite}`HKL1998`).
:::

:::{prf:proof}
Put $\beta=1+\lambda+n$, and let $H$ be the range of the operator
$T\colon X\to\ell_2$ of {prf:ref}`thm-cc-successor-additive`, so that
$H\in\boldsymbol{\Sigma}^0_\beta(\ell_2)\setminus\boldsymbol{\Pi}^0_\beta(\ell_2)$.
The Polish group $H$, with the topology transported from $X$, acts continuously
on $\ell_2$ by $h\cdot x=x-h$, since the inclusion of $H$ into $\ell_2$ is
continuous, and the orbit equivalence relation of this action is the coset
relation $E_H^{\ell_2}$. By {prf:ref}`thm-cc-potential-coset`,
$E_H^{\ell_2}$ is potentially $\boldsymbol{\Sigma}^0_\beta$ and not potentially
$\boldsymbol{\Pi}^0_\beta$. The case $\lambda=0$, $n=2$ gives
$\boldsymbol{\Sigma}^0_3$. The classes $\boldsymbol{\Sigma}^0_{1+\lambda+n}$
with $n\geq2$ do not occur in the list of Theorem 1 of {cite}`HKL1998`.
:::

Hjorth, Kechris and Louveau, in their paper received in December 1996,
remarked that very little was known about the potential Wadge classes of the
orbit equivalence relations of actions of general Polish groups, and that it
was unknown, for example, whether $\boldsymbol{\Sigma}^0_3$ can be such a class
(p. 68 of {cite}`HKL1998`). {prf:ref}`cor-cc-hkl-question` answers this. For
Polish subgroups and classes from the third level on, they had already
identified the potential class of the coset relation with the complexity class
of the subgroup (Proposition 5.1, p. 88 of {cite}`HKL1998`), so within this family
the question asks for a Polish subgroup of complexity class
$\boldsymbol{\Sigma}^0_3$. Operator ranges of this class are asserted to exist
in Theorem 2.7 of {cite}`BDP2000`, but in this case the proof there passes through
the step of Theorem 1.10 of {cite}`BDP2000` discussed above
(Subsection 1.5 of {cite}`LupiniPolishSubgroupsArXiv2026`).

:::{prf:corollary} A successor additive example, Corollary 12.10 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: cor-cc-additive-counterexample

There is a Banach subspace $H$ of $\ell_2$ with

$$
 H\in\boldsymbol{\Sigma}^0_3(\ell_2)
       \setminus\boldsymbol{\Pi}^0_3(\ell_2).
$$

It has Solecki rank $2$, belongs to
$\boldsymbol{\Sigma}^0_2(s_1^H(\ell_2))$, and is not an intersection
of a $\boldsymbol{\Sigma}^0_2$ set and a $\boldsymbol{\Pi}^0_2$ set.
:::

:::{prf:proof}
Apply {prf:ref}`thm-cc-additive-ranges` with $\lambda=0$ and $n=2$.
An intersection of a $\boldsymbol{\Sigma}^0_2$ set and a
$\boldsymbol{\Pi}^0_2$ set belongs to $\boldsymbol{\Delta}^0_3$.
:::

Replacing the target by the closed subspace
$\overline{T_\beta(X_\beta)}$ of $\ell_2$ makes the range in
{prf:ref}`thm-cc-additive-ranges` dense without changing its Borel
complexity.

:::{prf:remark} The arguments in {cite}`BDP2000`
:label: rem-cc-additive-bdp

The proof of Theorem 2.7 of {cite}`BDP2000` combines the compact-range
construction of Theorem 2.6 of {cite}`BDP2000` with the extension theorem
(Theorem 1.10 of {cite}`BDP2000`). Three steps of these proofs require a
different argument, which the present proof supplies.

1. Case 2 of the proof of Theorem 1.10, p. 44 of {cite}`BDP2000`, which
   gives the classes $\boldsymbol\Sigma^0_{1+\lambda+n+1}$ with $n\geq1$, asserts
   that the derived set $L_{(\xi)}$ is norm closed. A norm-closed first
   derived set of a total subspace $M\subseteq E^*$ must equal $E^*$.
   To see this, put $D=M_{(1)}$. If $D$ is norm closed, Baire category
   in $D$, applied to
   $D=\bigcup_m\overline{M\cap mB_{E^*}}^{\,w^*}$, shows that $B_D$ is
   contained in a multiple of one of these weak-star compact sets. Its
   weak-star closure therefore lies in $D$, and also in $B_{E^*}$, so
   $B_D$ is weak-star closed. The Krein–Šmulian theorem
   (Corollary 6.8 of {cite}`Osborne2014`) makes $D$ weak-star
   closed, and totality of $M$ forces $D=E^*$. In the setting of
   Case 2, however, $L_{(\xi)}\ne E^*$ by the assumed inverse Borel rank
   and {eq}`eq-cc-additive-srcriterion`. The step serves to show that the
   canonical model $N_\xi$ has separable bidual;
   {prf:ref}`cor-cc-additive-successor-bidual` proves this when $E^{****}$
   is separable. That hypothesis holds in the application to
   Theorem 2.7 of {cite}`BDP2000`, by {prf:ref}`lem-cc-additive-seed`, so
   {prf:ref}`thm-cc-additive-ranges` recovers that existence statement
   in full. The present argument does not prove
   Theorem 1.10(2) of {cite}`BDP2000` at a double successor index when only
   $E^{**}$ is assumed separable.
2. Claim D in the same proof (p. 43 of {cite}`BDP2000`) uses an identity
   for images of balls. With $R$ as in {prf:ref}`lem-cc-additive-gdelta`, $C$
   the unit ball of $E$, $D$ that of $E^{**}$, and $K=\ker R^{**}$, it
   reads

   $$
    R^{**}(D)\setminus R(C)=R^{**}\bigl(D\setminus(E+K)\bigr).
   $$

   The inclusion $\supseteq$ holds, but $\subseteq$ fails whenever some
   $x\in E$ with $\left\lVert x\right\rVert>1$ satisfies $\left\lVert x+k\right\rVert_{E^{**}}\leq1$ for
   some $k\in K$: the point $R(x)$ then lies on the left, while every
   representative of its fibre lies in $E+K$. Equivalently, the
   projection onto $E$ along $K$ need not preserve the norm ball. The
   conclusion of Claim D, that the image of a closed bounded set is a
   $G_\delta$ set, is {prf:ref}`lem-cc-additive-gdelta`, whose formula
   {eq}`eq-cc-additive-correct-ball` saturates the given set to $C+K$.
3. In Claim A of the proof of Theorem 2.6, p. 46 of {cite}`BDP2000`, the
   bipolar of $M\cap B_{E^*}$ is identified with $M_{(1)}\cap B_{E^*}$.
   The bipolar theorem gives the weak-star closure of $M\cap B_{E^*}$,
   which may be smaller. The conclusion used there survives, because it
   only requires the union of the dilates: this is the second identity
   in {eq}`eq-cc-additive-quotient-model`.

The same three corrections are made in Section 6 of {cite}`LupiniOperatorImages2026`.
{prf:ref}`prop-cc-case2-never` below shows that the norm-closedness
assertion of the first item fails in every instance of that case.
:::

(sec-cc-fixed-james)=
### Fixed domains and the norm closedness of derived subspaces

The extension of {prf:ref}`prop-cc-additive-extension` can be carried out on
a single domain, the $\ell^2$-sum of copies of James space, because that space
absorbs the Hilbert space that the extension adds. The derived subspaces met in the
extension are never norm closed.

:::{prf:remark} Real and complex scalars, Remark 2.4 of {cite}`LupiniOperatorImages2026`
:label: rem-cc-complex

A complex Fréchet space is a real Fréchet space, and a complex-linear operator
$T$ is real-linear. The Borel classes of $TX$, its closedness, its Solecki
subgroups and Solecki rank, and the property of being an isomorphism onto the
range do not depend on the field of scalars, so results proved for real spaces, as
in {cite}`SaintRaymond1976` and {cite}`BDP2000`, apply to complex spaces through
their underlying real spaces. In the dual, a real-linear continuous functional $v$
on a complex space is the real part of the unique complex-linear continuous
functional $\tilde v(x)=v(x)-iv(ix)$, and $v\mapsto\tilde v$ is a homeomorphism for
the weak-star topologies, so the weak-star sequential closures of
{prf:ref}`thm-cc-oi-saint-raymond` may be computed in either dual.

Let $J_{\mathbb C}$ be the complexification of James space $J$, and
$E_{\mathrm J,\mathbb C}=(\bigoplus_nJ_{\mathbb C})_{\ell^2}$ that of
$E_{\mathrm J}=(\bigoplus_nJ)_{\ell^2}$. For a total norm-closed subspace
$M\subseteq E_{\mathrm J}^*$, its complexification $M_{\mathbb C}$ is a total
norm-closed subspace of $E_{\mathrm J,\mathbb C}^*\cong(E_{\mathrm J}^*)_{\mathbb C}$, an
identification that is a weak-star homeomorphism for the product weak-star topology
on the right. By transfinite induction,
$(M_{\mathbb C})_{(\eta)}=(M_{(\eta)})_{\mathbb C}$ for every countable $\eta$: at
successors, weak-star convergence is convergence of the two components, and at
limits the derived sets form increasing unions. Hence the proofs of
Proposition 2.1 and Theorem 2.6 of {cite}`BDP2000`, on which
{prf:ref}`lem-cc-additive-seed` rests, work over $\mathbb C$: for every countable $\eta\geq1$ and every
infinite-dimensional separable complex Banach space $Y$ there is a compact
injective complex-linear operator $T\colon E_{\mathrm J,\mathbb C}\to Y$ with dense range
and $TE_{\mathrm J,\mathbb C}\in\boldsymbol\Pi^0_{1+\eta+2}(Y)\setminus\boldsymbol\Pi^0_{1+\eta+1}(Y)$.
The space $E_{\mathrm J,\mathbb C}$, like $E_{\mathrm J}$, has a separable fourth dual.
:::

:::{prf:lemma} Straightening the quotient kernel, Lemma 6.5 of {cite}`LupiniOperatorImages2026`
:label: lem-cc-hilbert-defect-quotient

Let $X$ be a Banach space that is complemented in $X^{**}$, with $X^{**}/X$
isomorphic to a Hilbert space $H$. Let $K$ and $Z$ be norm-closed subspaces of
$X^{**}$ with

$$
 K\cap X=\{0\},\qquad X+K\text{ norm closed},\qquad X+K\subseteq Z.
$$

Then there are a Hilbert space $H'$ isomorphic to a closed subspace of $H$ and an
isomorphism $Z/K\cong X\oplus H'$ that maps $(X+K)/K$ onto $X\oplus\{0\}$, by
$x+K\mapsto(x,0)$.
:::

:::{prf:proof}
Choose a decomposition $X^{**}=X\oplus H$ into closed subspaces, with $H$ carrying a
Hilbert norm equivalent to the norm of $X^{**}$, and let $P_X$ and $P_H$ be the
corresponding bounded projections. Put $L=P_H(K)$. Since $X+K=P_H^{-1}(L)$, the
subspace $L=(X+K)\cap H$ is closed. The restriction $P_H|_K\colon K\to L$ is a
bounded bijection, as $K\cap X=\{0\}$, so its inverse is bounded by the open mapping
theorem ({prf:ref}`thm-open-mapping`), and
$\phi=P_X(P_H|_K)^{-1}\colon L\to X$ is bounded, with $K=\{\phi(h)+h:h\in L\}$. Let
$Q\colon H\to L$ be the orthogonal projection. The automorphism
$x+h\mapsto(x-\phi(Qh))+h$ of $X^{**}$ fixes $X$ and maps $K$ onto $L$, so it
identifies $X^{**}/K$ with $X\oplus L^\perp$, preserving the copy of $X$. The image
$W$ of $Z/K$ is a closed subspace of $X\oplus L^\perp$ containing $X\oplus\{0\}$;
subtracting $(x,0)$ from $(x,h)\in W$ shows that $W=X\oplus H'$, where
$H'=\{h\in L^\perp:(0,h)\in W\}$ is closed.
:::

:::{prf:corollary} Additive classes on a fixed James-space sum, Corollary 6.6 and Corollary 3.4 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-fixed-james-additive

Let $J$ be James space over $\mathbb K=\mathbb R$ or $\mathbb C$, and
$E_{\mathrm J}=(\bigoplus_nJ)_{\ell^2}$, a Banach space with separable fourth dual.
For every countable ordinal $\eta\geq1$, every infinite-dimensional separable
Banach space $F$ over $\mathbb K$ and every sequence of positive numbers
$\varepsilon_n\downarrow0$, there is an injective nuclear operator
$S\colon E_{\mathrm J}\to F$ with dense range such that

$$
 S(E_{\mathrm J})\in\boldsymbol\Sigma^0_{1+\eta+1}(F)\setminus\boldsymbol\Pi^0_{1+\eta+1}(F)
$$

and $a_n(S)\leq\varepsilon_n$ for every $n\geq1$.
:::

:::{prf:proof}
James space is quasireflexive: $J^{**}=J\oplus H_0$ with $H_0$ finite-dimensional
(Example, item (iii), p. 523 of {cite}`James1950`). Taking $\ell^2$-sums with the same
coordinate projections gives $E_{\mathrm J}^{**}\cong E_{\mathrm J}\oplus\ell^2$, so
$E_{\mathrm J}$ is complemented in its bidual with Hilbertian quotient, and its
fourth dual is separable.

By {prf:ref}`lem-cc-additive-seed` over $\mathbb R$, and by
{prf:ref}`rem-cc-complex` over $\mathbb C$, there are a separable Banach space $Y$
and a compact injective operator $T\colon E_{\mathrm J}\to Y$ with
$T(E_{\mathrm J})\in\boldsymbol\Pi^0_{1+\eta+2}(Y)\setminus\boldsymbol\Pi^0_{1+\eta+1}(Y)$.
In the proof of {prf:ref}`prop-cc-additive-extension`, the extension is
$\widetilde E=Z/K$, where $K=\ker r^{**}$ and $Z=(r^{**})^{-1}(N_\eta)$ are
norm-closed subspaces of $E_{\mathrm J}^{**}$ with $K\cap E_{\mathrm J}=\{0\}$,
$E_{\mathrm J}+K$ norm closed and $E_{\mathrm J}+K\subseteq Z$. By
{prf:ref}`lem-cc-hilbert-defect-quotient`, $\widetilde E\cong E_{\mathrm J}\oplus H'$
for a separable Hilbert space $H'$. This Hilbert summand is absorbed: a bounded
projection onto a one-dimensional subspace gives $J\cong\mathbb K\oplus J_0$, whence
$E_{\mathrm J}\cong\ell^2\oplus(\bigoplus_nJ_0)_{\ell^2}$, and
$\ell^2\oplus H'\cong\ell^2$, so $E_{\mathrm J}\oplus H'\cong E_{\mathrm J}$.
Composing the compact injection $\widetilde T\colon\widetilde E\to Y$ of
{prf:ref}`prop-cc-additive-extension` with an isomorphism
$E_{\mathrm J}\to\widetilde E$ gives a compact injection on $E_{\mathrm J}$ with range
$\widetilde T(\widetilde E)\in\boldsymbol\Sigma^0_{1+\eta+1}(Y)\setminus\boldsymbol\Pi^0_{1+\eta+1}(Y)$.
{prf:ref}`lem-toi-nuclear-transfer` gives an injective nuclear operator
$S\colon E_{\mathrm J}\to F$ with dense range, the prescribed approximation numbers
and a homeomorphic range, which lies in the same classes of $F$ by
{prf:ref}`rem-toi-nuclear-complexity`, as $1+\eta+1\geq3$.
:::

For $\eta=0$, the operator $S_0\colon\ell^1\to F$ of
{prf:ref}`thm-toi-all-additive-universal` is nuclear and injective, with dense
range in $\boldsymbol\Sigma^0_2(F)\setminus\boldsymbol\Pi^0_2(F)$; with the domain
$\ell^2$, which has separable bidual, see {prf:ref}`prop-cc-malicki-low`. For
$\eta=1$, {prf:ref}`cor-cc-fixed-james-additive` shows that the class
$\boldsymbol\Sigma^0_3\setminus\boldsymbol\Pi^0_3$, about which Banakh, Dobrowolski and
Plichko asked whether it contains two operator images that are not homeomorphic
(Question 3.8 of {cite}`BDP2000`), contains the range of a nuclear operator from
$E_{\mathrm J}$ in every infinite-dimensional separable Banach space
(Corollary 4.2 of {cite}`LupiniOperatorImages2026`); that question remains open
({prf:ref}`rem-toi-bv-existence-versus-classification`).

:::{prf:lemma} Balls in the extension, Lemma 6.7 of {cite}`LupiniOperatorImages2026`
:label: lem-cc-extension-balls

Let $\widetilde E=Z/K$ and $\widetilde T\colon\widetilde E\to Y$ be the extension
constructed in the proof of {prf:ref}`prop-cc-additive-extension`, with the
quotient norm on $\widetilde E$. Then

$$
 \widetilde T(B_{\widetilde E})=v_\eta\bigl(N_\eta\cap r^{**}(B_{E^{**}})\bigr)
 \in\boldsymbol\Pi^0_{1+\eta}(Y)\setminus\boldsymbol\Sigma^0_{1+\eta}(Y),
$$

and the image of every translate of every positive multiple of $B_{\widetilde E}$
has the same complexity class.
:::

:::{prf:proof}
The subspace $K=\ker r^{**}$ is weak-star closed in $E^{**}$. For
$z+K\in B_{\widetilde E}$, the sets $(z+K)\cap(1+1/n)B_{E^{**}}$, $n\geq1$, are
nonempty, weak-star compact and decreasing, so their intersection is nonempty; its
points lie in $z+K\subseteq Z$ and have norm at most one. So the quotient map
$Z\to Z/K$ maps $Z\cap B_{E^{**}}$ onto $B_{\widetilde E}$, which proves the identity.
The upper bound is the bound on $v_\eta(F_1)$ in the proof of
{prf:ref}`prop-cc-additive-extension`. If the image of the ball were also in
$\boldsymbol\Sigma^0_{1+\eta}(Y)$, then so would be
$\widetilde T(\widetilde E)=\bigcup_mm\widetilde T(B_{\widetilde E})$, hence in
$\boldsymbol\Pi^0_{1+\eta+1}(Y)$, contrary to that proposition. Translations and
dilations of $Y$ preserve the classes.
:::

:::{prf:proposition} Derived subspaces in the successor case are not norm closed, Proposition 6.8 of {cite}`LupiniOperatorImages2026`
:label: prop-cc-case2-never

Let $X$ be a Banach space with separable bidual, $Y$ a separable Fréchet space,
$\gamma$ a countable ordinal, and $T\colon X\to Y$ an injective operator with
$TX\in\boldsymbol\Pi^0_{1+\gamma+3}(Y)\setminus\boldsymbol\Pi^0_{1+\gamma+2}(Y)$. Then the
subspace $(T^*Y^*)_{(\gamma+1)}$ of $X^*$ is not norm closed. Consequently the
norm-closedness assertion in Case 2 of the proof of Theorem 1.10 of {cite}`BDP2000`
fails in every instance of that case.
:::

:::{prf:proof}
Put $\beta=\gamma+1$, and let $r_\beta\colon X\to N_\beta$ and $v_{0,\beta}$ be as in
{prf:ref}`thm-cc-oi-saint-raymond`; as $\beta$ is a successor, $N_\beta$ is a Banach
space, and $r_\beta$ is injective with dense range. If
$r_\beta^*(N_\beta^*)=(T^*Y^*)_{(\beta)}$ were norm closed, the closed range theorem
({prf:ref}`thm-closed-range`) would make $r_\beta(X)$ closed in $N_\beta$, hence
equal to $N_\beta$, and $r_\beta$ would be an isomorphism. Then $T^{-1}$, which is
$r_\beta^{-1}\circ v_{0,\beta}^{-1}$, would be Borel of class at most $\beta$, and
{prf:ref}`thm-cc-oi-saint-raymond` would give
$TX\in\boldsymbol\Pi^0_{1+\beta+1}(Y)$, contrary to the hypothesis. The separability
of $X^{**}$ is not used.
:::

:::{prf:corollary} Derived subspaces that are not norm closed, Corollary 6.9 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-examples-not-closed

Let $J$ be James space, $X=(\bigoplus_nJ)_{\ell^2}$, and $Y$ an infinite-dimensional
separable Banach space. For every countable ordinal $\gamma$ there is an injective
compact operator $T\colon X\to Y$ with dense range such that
$(T^*Y^*)_{(\gamma+1)}$ is not norm closed in $X^*$. In particular, for some
operators from a Banach space with separable bidual, the weak-star sequential
closure $(T^*Y^*)_{(1)}$ of the range of the adjoint is not norm closed.
:::

:::{prf:proof}
The space $X$ is separable, with separable fourth dual, hence separable bidual, by
{prf:ref}`lem-cc-additive-seed`, and it is not quasireflexive, as $X^{**}/X$ is
isomorphic to $\ell^2$ (proof of {prf:ref}`cor-cc-fixed-james-additive`). By Theorem 2.6 of {cite}`BDP2000`, applied
with $\alpha=\gamma+1$, there is an injective compact operator $T\colon X\to Y$
with dense range and
$TX\in\boldsymbol\Pi^0_{1+\gamma+3}(Y)\setminus\boldsymbol\Pi^0_{1+\gamma+2}(Y)$, and
{prf:ref}`prop-cc-case2-never` applies.
:::

:::{prf:remark} A Fréchet example, Remark 6.2 of {cite}`LupiniOperatorImages2026`
:label: rem-cc-example-operator

The subspace $M$ of {prf:ref}`prop-wsd-not-closed` is spanned by countably
many functionals $v_{n,k}\in\ell^\infty=(\ell^1)^*$, $n,k\geq1$, in its proof. Let
$Y=\mathbb K^{\mathbb N\times\mathbb N}$, a separable Fréchet space, and
$T\colon\ell^1\to Y$, $x\mapsto(v_{n,k}(x))_{n,k}$. It is injective because $M$ is
total, and $T^*Y^*=M$: the dual of $Y$ consists of the finitely supported families
$(c_{n,k})$, and $T^*$ maps such a family to $\sum c_{n,k}v_{n,k}$. As
$M_{(1)}\neq\ell^\infty=M_{(2)}$, {prf:ref}`thm-cc-oi-saint-raymond` gives
$T\ell^1\in\boldsymbol\Pi^0_4(Y)\setminus\boldsymbol\Pi^0_3(Y)$. The model $N_1$ of that
theorem is a Banach space whose dual is identified by $r_1^*$ with $M_{(1)}$, which is
not norm closed; so $r_1^*$ is not an isomorphism onto its range. Since $\ell^1$ does
not have a separable bidual, this is not an instance of Theorem 1.10 of {cite}`BDP2000`,
but it shows that the norm closedness of a derived subspace cannot be assumed;
{prf:ref}`prop-cc-case2-never` shows that it fails in the situation of that
theorem.
:::

:::{prf:proposition} Difference classes with separable-dual domains, Proposition 6.10 of {cite}`LupiniOperatorImages2026`
:label: prop-cc-bdp210

For every countable ordinal $\alpha$ and every infinite-dimensional separable
Banach space $Y$ there are a Banach space $X$ with separable dual and an injective
nuclear operator $T\colon X\to Y$ with dense range whose range has complexity class
$\mathrm D(\boldsymbol\Pi^0_{1+\alpha+2})$ in $Y$.
:::

:::{prf:proof}
Put $\theta=1+\alpha+2$. {prf:ref}`cor-cc-fixed-james-additive`, with
$\eta=\alpha+1$, gives a compact injective operator $T_1$ from $E_{\mathrm J}$, which has
separable dual, into a separable Banach space $Y_1$, with range
$A\in\boldsymbol\Sigma^0_\theta(Y_1)\setminus\boldsymbol\Pi^0_\theta(Y_1)$.
By Theorem 2.8 of {cite}`BDP2000` there is a compact injective operator $T_2$ from a
Banach space with separable dual into a separable Banach space $Y_2$, with range
$B\in\boldsymbol\Pi^0_\theta(Y_2)\setminus\boldsymbol\Sigma^0_\theta(Y_2)$. The product
operator $T_1\times T_2$ is compact and injective, its domain has separable dual, and
its range is

$$
 A\times B=(Y_1\times B)\setminus\bigl((Y_1\setminus A)\times Y_2\bigr)
 \in\mathrm D(\boldsymbol\Pi^0_\theta)(Y_1\times Y_2).
$$

If $A\times B$ were in $\boldsymbol\Pi^0_\theta(Y_1\times Y_2)$, its section at a point
of $B$, which is $A$, would be in $\boldsymbol\Pi^0_\theta(Y_1)$, by
{prf:ref}`prop-hierarchy-closure`; similarly, a section at a point of $A$
shows that $A\times B\notin\boldsymbol\Sigma^0_\theta(Y_1\times Y_2)$. By
{prf:ref}`lem-cc-difference`, the complexity class of the Polish subgroup
$A\times B$ is $\mathrm D(\boldsymbol\Pi^0_\theta)$. {prf:ref}`lem-toi-nuclear-transfer`
gives an injective nuclear operator from the same domain into $Y$, with dense range
homeomorphic to $A\times B$, and by {prf:ref}`rem-toi-nuclear-complexity` its
complexity class is the same, as $\theta\geq3$.
:::

(sec-cc-banach-realizations)=
## Limit-successor difference classes and the complete Banach list

This section completes the Banach list of
{prf:ref}`thm-cc-banach-classification`. Its main result,
{prf:ref}`thm-cc-limit-difference`, constructs for every positive
countable limit $\lambda$ a compact injective operator whose range has
complexity class $D(\boldsymbol\Pi^0_{\lambda+1})$; this answers
(Question 2.11 of {cite}`BDP2000`). The idea is to assemble, in an $\ell_1$
sum, operators whose Solecki ranks are cofinal in $\lambda$, and to cut
the resulting range by one hyperplane. The hyperplane does not change
the Solecki stages up to stage $\lambda$ ({prf:ref}`lem-cc-limit-towers`), but
makes the range a relative difference set that is not relatively
$\boldsymbol\Sigma^0_2$ in the $\lambda$-th stage
({prf:ref}`prop-cc-limit-terminal`). [](#sec-cc-limit-gauges)
records the successor gauges and the closed-ball test for relative
$\boldsymbol\Sigma^0_2$ membership; [](#sec-cc-limit-assembly)
to [](#sec-cc-limit-terminal) carry out the construction; and
[](#sec-cc-consequences) combines it with the classical
realisations and transfers all classes of the Banach list into an
arbitrary separable infinite-dimensional Banach target.

We work over $\mathbb R$. From [](#sec-cc-limit-assembly) on, $G$ is
the separable Hilbert space and $A$ the Banach subspace of $G$ defined
in {eq}`eq-cc-limit-assembly`, and $H_\gamma=s_\gamma^A(G)$ denotes the
Solecki subspaces of $A$ with their canonical topologies.

The final implication in {prf:ref}`thm-cc-limit-difference` below is
{prf:ref}`thm-cc-complexity`(2b), with $n=1$
and $1+\lambda=\lambda$. The only realisation input needed is the
existence of compact injective operators between separable Banach
spaces whose Solecki ranks are cofinal below $\lambda$.
{prf:ref}`thm-cc-additive-ranges` supplies these.

The independent basic Solecki properties used below are:
$A$ is dense in each $H_\gamma$; inclusions of later stages
into earlier ones are continuous; limit stages carry the projective
intersection topology; and the construction commutes with finite
products of pairs, including the Polish group topologies on the
corresponding Solecki subgroups
([](#sec-cc-solecki) and {prf:ref}`lem-cc-characterize-solecki-product`).
For linear subspaces the first-stage formula is

$$
 s_1^A(H)=\bigcap_{\varepsilon>0}
            \bigl(A+\overline{\varepsilon B_A}^{\,H}\bigr),
$$ (eq-cc-limit-solecki)

where $B_A$ is the closed unit ball of $A$ for its Banach norm.

(sec-cc-limit-gauges)=
### Successor gauges and the closed-ball test

We prove the successor-gauge calculation and closed-ball criterion
for Banach pairs with the stated hypotheses on the containing
Fréchet space $H$.

:::{prf:lemma} Successor gauges, Lemma 13.2 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-limit-gauge

Let $A$ be a separable Banach space continuously and injectively included
in a separable Fréchet space $H$. Put

$$
 C=\overline{B_A}^{\,H},\qquad
 V=\bigcup_{m\ge1}mC,\qquad
 p(x)=\inf\{r>0:x\in rC\}.
$$

Then $V$ is Banach for $p$, the inclusion $V\to H$ is continuous, and

$$
 s_1^A(H)=\overline{A}^{\,(V,p)}
$$

with the canonical topology. In particular, this stage is a Banach space.
:::

:::{prf:proof}
Every continuous seminorm $q$ on $H$ satisfies
$q(a)\le c_q\left\lVert a\right\rVert_A$ on $A$, so $q(x)\le c_q r$ on $rC$.
These inequalities make $p$ a norm: if $p(x)=0$, every
continuous seminorm of the Hausdorff space $H$ vanishes at $x$, so $x=0$. The set $C$ is closed, balanced,
and convex. Its dilates are precisely the closed balls of $p$:
if $p(x)\le r$, then $x\in(r+\varepsilon)C$ for every $\varepsilon>0$;
scaling and closedness give $x\in rC$.

A $p$-Cauchy sequence is Cauchy in every continuous seminorm on $H$
and has a limit there. Closedness of the dilates of $C$ shows that
this limit lies in $V$ and that convergence holds in $p$.
Thus $V$ is Banach. Formula {eq}`eq-cc-limit-solecki` identifies $s_1^A(H)$
with the $p$-closure of $A$. This closure is separable Banach, its
inclusion into $H$ is continuous, and its topology is the canonical
Polish topology by the neighbourhood description of the first
stage, or by uniqueness of that topology.
:::

:::{prf:lemma} Closed-ball test, Lemma 13.3 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-limit-ball

Let $N$ be a separable Banach space continuously included in a separable
Fréchet space $H$. Then

$$
 N\in\boldsymbol\Sigma^0_2(H)\quad\Longleftrightarrow\quad
 \overline{B_N}^{\,H}\subseteq N.
$$
:::

:::{prf:proof}
If the containment holds, then $N=\bigcup_{m\ge1}m\overline{B_N}^{\,H}$.
Conversely, if $N=\bigcup_j F_j$ with each $F_j$ closed in $H$,
Baire category in $N$ gives $a\in N$
and $r>0$ with $a+rB_N\subseteq F_j$ for some $j$.
Taking closure in $H$, translating, and scaling gives the containment.
:::

(sec-cc-limit-assembly)=
### Small vectors in a cofinal assembly

We assemble operators of cofinal Solecki ranks into one operator
whose range has all its stages below $\lambda$ under control.
Choose a strictly increasing cofinal sequence of successor ordinals

$$
 \gamma_1<\gamma_2<\cdots<\lambda
$$

and successor ordinals $r_n$ with $\gamma_n<r_n<\lambda$.
By the realisation input choose compact injective operators

$$
 R_n:E_n\longrightarrow Y_n,\qquad \left\lVert R_n\right\rVert\le1,
$$

where $E_n$ is separable Banach, $Y_n$ is separable infinite-dimensional
Hilbert, and $R_n(E_n)$ has Solecki rank $r_n$ in $Y_n$.
We may take $R_n(E_n)$ dense by replacing the target by its closed
linear span and identifying that span with a Hilbert space.

Put

$$
 E=\bigl(\bigoplus_{n\ge1}E_n\bigr)_{\ell_1},\qquad
 G=\bigl(\bigoplus_{n\ge1}Y_n\bigr)_{\ell_2},\qquad
 J(x_n)=\bigl(2^{-n}R_nx_n\bigr)_n.
$$ (eq-cc-limit-assembly)

The map $J$ is injective and compact: its finite-coordinate truncations
are compact and converge to $J$ in operator norm.
Its range $A=J(E)$ is dense in $G$, since it contains all finite-coordinate
vectors with coordinates in the dense block ranges.
Identify $A$ with $E$ through $J$, and write $H_\gamma=s_\gamma^A(G)$.

:::{prf:lemma} Small vectors, Lemma 13.4 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-limit-small

There exist vectors $v_n\in A$, supported in coordinate $n$, such that

$$
 \left\lVert v_n\right\rVert_A=1,\qquad v_n\longrightarrow0
 \quad\text{in every }H_\gamma,\ \gamma<\lambda.
$$

The same convergence holds in $H_\lambda$.
:::

:::{prf:proof}
Each $H_{\gamma_j}$ is a Banach space by {prf:ref}`lem-cc-limit-gauge`, since
$\gamma_j$ is a successor. Fix a compatible Banach norm on it.
For each single coordinate $n$, the decomposition

$$
 (G,A)\cong
 (Y_n,2^{-n}R_nE_n)\times(G_{\ne n},A_{\ne n})
$$

is a finite product decomposition of pairs.
Thus, for every $\gamma$, the coordinate maps between $H_\gamma$
and $s_\gamma^{2^{-n}R_nE_n}(Y_n)$ are continuous.

The block subspace $R_nE_n$ is proper and dense in
$s_{\gamma_n}^{R_nE_n}(Y_n)$, since its rank exceeds $\gamma_n$.
The Banach norm on $R_nE_n$ transported from $E_n$ cannot be controlled
by a finite family of continuous seminorms on
$s_{\gamma_n}^{R_nE_n}(Y_n)$. Otherwise its inclusion would
be a topological embedding. Completeness would make the image closed
in the Fréchet stage, contradicting properness and density.

For $z\in R_nE_n$, write
$\widehat z=(0,\ldots,2^{-n}z,\ldots)\in A$ and transport the norm by
$\left\lVert R_nx\right\rVert_{R_nE_n}=\left\lVert x\right\rVert_{E_n}$; then
$\left\lVert\widehat z\right\rVert_A=\left\lVert z\right\rVert_{R_nE_n}$. Pull back the finitely many
norms of the global stages $H_{\gamma_j}$, $j\leq n$, to this block
stage, using the continuous coordinate inclusion and the continuous
inclusions of later stages into earlier ones. If

$$
 \left\lVert z\right\rVert_{R_nE_n}\leq
 2^n\max_{j\leq n}\left\lVert\widehat z\right\rVert_{H_{\gamma_j}}
 \qquad(z\in R_nE_n),
$$

then these finitely many continuous seminorms would control the block
norm, contrary to the preceding observation. Hence, after
normalisation, there is $z_n\in R_nE_n$ such that
$v_n=\widehat z_n$ has $\left\lVert v_n\right\rVert_A=1$ and

$$
 \left\lVert v_n\right\rVert_{H_{\gamma_j}}<2^{-n}\qquad(j\le n).
$$

For fixed $j$ this gives convergence in $H_{\gamma_j}$.
Cofinality and continuity give convergence in every $H_\gamma$ with
$\gamma<\lambda$, including $G=H_0$.
The projective topology at $\lambda$ gives the last assertion.
:::

### A hyperplane preserving the earlier stages

Write $v_n=J(\iota_nu_n)$, where $u_n\in E_n$ has norm one and
$\iota_n$ is the coordinate inclusion. By Hahn–Banach choose
$f_n\in E_n^*$ with $\left\lVert f_n\right\rVert=1$ and $f_n(u_n)=1$.
The series

$$
 f(x)=\sum_{n\ge1}f_n(x_n)\qquad(x\in E)
$$

defines a bounded linear functional of norm one. Set

$$
 X_\lambda=\ker f,\qquad N=J(X_\lambda),\qquad
 T_\lambda=J|_{X_\lambda}.
$$ (eq-cc-limit-kernel)

Then $X_\lambda$ is a closed hyperplane in a separable Banach space,
and $T_\lambda$ is compact and injective.
We also regard $f:A\to\mathbb R$ as a continuous linear functional,
so that $f(v_n)=1$.

:::{prf:lemma} Equality of the towers, Lemma 13.5 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-limit-towers

For every $\gamma\le\lambda$,

$$
 s_\gamma^N(G)=H_\gamma=s_\gamma^A(G)
$$

with their canonical topologies.
:::

:::{prf:proof}
For $a\in A$ put $P_n(a)=a-f(a)v_n$.
Then $P_n(a)\in N$, $\left\lVert P_n(a)\right\rVert_A\le2\left\lVert a\right\rVert_A$, and
$P_n(a)\to a$ in every $H_\gamma$ with $\gamma\le\lambda$.
At stage zero this makes $N$ dense in the dense subspace $A$ of $G$,
so $s_0^N(G)=G=H_0$.

Suppose equality is proved at $\gamma<\lambda$. In the common
space $H_\gamma$ let

$$
 C_A=\overline{B_A}^{\,H_\gamma},\qquad C_N=\overline{B_N}^{\,H_\gamma},
$$

where $N$ has the norm inherited from $A$. The correction maps give

$$
 C_N\subseteq C_A\subseteq2C_N.
$$ (eq-cc-limit-ballcomparison)

Indeed, for $a\in B_A$, the vectors $P_n(a)$ belong to $2B_N$ and
converge to $a$ in $H_\gamma$; now take closure.
Thus the two finite-gauge spaces coincide and their norms satisfy
$p_A\le p_N\le2p_A$.

The $p_A$-closure of $A$ is $H_{\gamma+1}$, by {prf:ref}`lem-cc-limit-gauge`.
Since $\lambda$ is a limit ordinal, $\gamma+1<\lambda$.
Hence $v_n\to0$ also in $H_{\gamma+1}$,
equivalently in its $p_A$ norm. Therefore $P_n(a)\to a$ in that norm
for every $a\in A$.
It follows that $N$ and $A$ have the same closure in the common
finite-gauge space. Equivalent gauges identify their canonical
topologies, proving equality at $\gamma+1$.

At a limit ordinal $\mu\le\lambda$, take projective intersections
of the identical predecessor stages. This completes the induction.
:::

:::{prf:remark}
:label: rem-cc-successor-density

The density argument in the successor gauge is essential.
Comparison {eq}`eq-cc-limit-ballcomparison` alone would not identify the next
stages. Convergence in $H_{\gamma+1}$, in addition to convergence in
$H_\gamma$, supplies the required density. The fact that $\lambda$
is a limit makes this available at every successor step of the induction.
:::

(sec-cc-limit-terminal)=
### The terminal difference class

Identify coordinates of $x\in H_\lambda$ with vectors $x_n\in E_n$,
so its coordinates in $G$ are $2^{-n}R_nx_n\in Y_n$.
This is well defined and each map $x\mapsto x_n$ is continuous:
the single-coordinate product formula shows that projection lands
in the block's $\lambda$-stage, which equals the Polish subgroup
$R_nE_n$ because $r_n<\lambda$. The inverse
$R_n^{-1}:R_nE_n\to E_n$ is continuous.

:::{prf:proposition} Proposition 13.7 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: prop-cc-limit-terminal

In $H_\lambda$,

$$
 N\in D(\boldsymbol\Pi^0_2)(H_\lambda)\setminus\boldsymbol\Sigma^0_2(H_\lambda).
$$
:::

:::{prf:proof}
The coordinate characterisation of the $\ell_1$ sum gives

$$
 A=\left\{x\in H_\lambda:\sum_{n\ge1}\left\lVert x_n\right\rVert_{E_n}<\infty\right\}.
$$

For each $m\ge1$ the set

$$
 F_m=\bigcap_{k\ge1}
 \left\{x\in H_\lambda:\sum_{n\le k}\left\lVert x_n\right\rVert_{E_n}\le m\right\}
$$

is closed, and $A=\bigcup_m F_m$. Thus $A\in\boldsymbol\Sigma^0_2(H_\lambda)$.
The partial sums $q_k(x)=\sum_{n\le k}f_n(x_n)$ are continuous on
$H_\lambda$. Put

$$
 Q=\bigcap_{j,K\ge1}\ \bigcup_{k\ge K}
       \{x\in H_\lambda:|q_k(x)|<1/j\}.
$$

This is a $\boldsymbol\Pi^0_2$ set. On $A$ the series converges absolutely;
for a convergent scalar sequence, arbitrarily late values arbitrarily
close to zero are equivalent to having limit zero. Therefore

$$
 N=A\cap Q\in D(\boldsymbol\Pi^0_2)(H_\lambda).
$$

For every $n\geq2$, however,

$$
 v_1-v_n\in2B_N,\qquad
 v_1-v_n\longrightarrow v_1\text{ in }H_\lambda,\qquad f(v_1)=1.
$$

Thus $\overline{2B_N}^{\,H_\lambda}$ contains the point $v_1\notin N$.
Scalar multiplication by $2$ is a homeomorphism of $H_\lambda$, so
$\overline{2B_N}^{\,H_\lambda}=2\overline{B_N}^{\,H_\lambda}$ and
$v_1/2\in\overline{B_N}^{\,H_\lambda}\setminus N$. {prf:ref}`lem-cc-limit-ball`
gives $N\notin\boldsymbol\Sigma^0_2(H_\lambda)$.
:::

:::{prf:theorem} Theorem 13.1 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-limit-difference

For every nonzero countable limit ordinal $\lambda$ there exist a separable
Banach space $X_\lambda$ and a compact injective linear operator

$$
 T_\lambda:X_\lambda\longrightarrow\ell_2
$$

whose range $N$ has Solecki rank exactly $\lambda+1$ and satisfies

$$
 N\in D(\boldsymbol\Pi^0_2)\bigl(s_\lambda^N(\ell_2)\bigr)
       \setminus\boldsymbol\Sigma^0_2\bigl(s_\lambda^N(\ell_2)\bigr).
$$

Consequently,
$\ell_{\boldsymbol\Delta}(N;\ell_2)=\lambda+1/2+\varepsilon$;
its exact nonselfdual complexity class is $D(\boldsymbol\Pi^0_{\lambda+1})$.
:::

:::{prf:proof}
By {prf:ref}`lem-cc-limit-towers`, $s_\lambda^N(G)=H_\lambda$, and
$H_\lambda\ne N$ by {prf:ref}`prop-cc-limit-terminal`, which also
gives $N\in D(\boldsymbol\Pi^0_2)(H_\lambda)\subseteq\boldsymbol\Pi^0_3(H_\lambda)$.
By {prf:ref}`thm-cc-characterize-solecki` applied inside $H_\lambda$ and the successor recursion,
$s_{\lambda+1}^N(G)=s_1^N(H_\lambda)=N$. No earlier stage can equal $N$, since
then all subsequent stages would equal $N$. Hence the rank is exactly
$\lambda+1$. {prf:ref}`thm-cc-complexity`(2b) shows that the complexity
class of $N$ in $G$ is $D(\boldsymbol\Pi^0_{\lambda+1})$.
Identify the separable infinite-dimensional Hilbert space $G$ with $\ell_2$.
:::

:::{prf:theorem} Lupini, Theorem 13.1 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-bdp-question

For every positive countable limit ordinal $\lambda$ there are a separable
Banach space $X$ and a compact injective linear operator
$T\colon X\to\ell_2$ whose range has complexity class
$D(\boldsymbol{\Pi}^0_{\lambda+1})$: it belongs to
$D(\boldsymbol{\Pi}^0_{\lambda+1})(\ell_2)$ but to neither
$\boldsymbol{\Sigma}^0_{\lambda+1}(\ell_2)$ nor
$\boldsymbol{\Pi}^0_{\lambda+1}(\ell_2)$. Its Solecki rank is $\lambda+1$.
:::

:::{prf:proof}
{prf:ref}`thm-cc-limit-difference` gives a range $N$ of Solecki rank
$\lambda+1$ with $\ell_{\boldsymbol\Delta}(N;\ell_2)=\lambda+1/2+\varepsilon$.
Thus $N$ belongs to
$\Gamma_{\lambda+1/2+\varepsilon}=D(\boldsymbol{\Pi}^0_{\lambda+1})$ and not
to $\Gamma_{\lambda+1/2}=\boldsymbol{\Sigma}^0_{\lambda+1}$. If $N$ were
$\boldsymbol{\Pi}^0_{\lambda+1}$, it would be $\boldsymbol{\Pi}^0_\lambda$ by
{prf:ref}`thm-farah-solecki`, and its Borel class would be at most
$\lambda$.
:::

This answers affirmatively a question of Banakh, Dobrowolski and Plichko
(Question 2.11, p. 47 of {cite}`BDP2000`): in the present indexing, whether at
every positive countable limit $\lambda$ an operator image can belong to
$D(\boldsymbol{\Pi}^0_{\lambda+1})$ without belonging to
$\boldsymbol{\Sigma}^0_{\lambda+1}$ or $\boldsymbol{\Pi}^0_{\lambda+1}$; they
note that the zero case in their indexing was known. Their definition permits
a Fréchet domain, and the group construction, specialised to linear spaces,
already gives an affirmative answer in that generality. The domain of the
Banach construction contains a closed copy of $\ell_1$. The problem is also
discussed in Section 7.5 of {cite}`LupiniCorrigendum2026` and
Theorem B(4), Sections 4.1 and 4.5 of {cite}`LupiniOperatorImages2026`; the
latter gives stronger nuclear realisations using the construction of the
Corrigendum (Subsection 1.5 of {cite}`LupiniPolishSubgroupsArXiv2026`). In a problem list
published in 2007, Banakh, Cauty and Zarichnyi wrote, citing {cite}`BDP2000`,
that each Borel class of their list of classes of operator images between
separable Banach spaces, the difference classes included, contains an operator
image (p. 615 of {cite}`BanakhCautyZarichnyi2007`); for the classes
$D(\boldsymbol{\Pi}^0_{\lambda+1})$ with $\lambda$ a positive limit,
{cite}`BDP2000` gives no construction and asks Question 2.11 instead
(Subsection 1.5 of {cite}`LupiniPolishSubgroupsArXiv2026`).

(sec-cc-consequences)=
### Consequences and scope

We combine these constructions with the classical realisations to
obtain every class in the Banach list. A subsequent transfer argument
places them in any prescribed separable infinite-dimensional Banach target.
The multiplicative classes are realised by Saint Raymond's operators,
whose compactness we verify first.

:::{prf:lemma} Lemma 13.8 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: lem-cc-limit-sr-compact

For every countable ordinal $\alpha$, the injective operator
$u_{\alpha+1}$ of Théorème 21 of {cite}`SaintRaymond1976`
has norm at most one and is compact.
:::

:::{prf:proof}
We recall the recursion of
pp. 222–225 of {cite}`SaintRaymond1976`; all norms are
supremum norms. For $\alpha=0$, $K_1=\mathbb N\cup\{a_1\}$ is the one-point
compactification of $\mathbb N$, and

$$
 u_1(x)(n)=\frac{x(n)}{n},\qquad u_1(x)(a_1)=0.
$$

If $\alpha=\beta+1$, then $K_{\alpha+1}$ is the disjoint sum of
$K_\alpha\times\mathbb N$ and $\mathbb N$, the point $a_{\alpha+1}$ is the point at
infinity of $\mathbb N$, and, for $\theta\in K_\alpha$ and $n\in\mathbb N$,

$$
 u_{\alpha+1}(x)(\theta,n)=\frac{u_\alpha(x(\cdot,n))(\theta)}{n},\qquad
 u_{\alpha+1}(x)(n)=\frac12\Bigl(\frac{x(n)}{n^2}-\frac{x(a_\alpha,n)}{n}\Bigr),
$$

and $u_{\alpha+1}(x)(a_{\alpha+1})=0$. If $\alpha$ is a limit, let
$(\beta_k)_{k\in\mathbb N}$ be the increasing sequence cofinal in $\alpha$ used
there, and put $H_k=K_{\beta_k+1}$, $v_k=u_{\beta_k+1}$ and
$b_k=a_{\beta_k+1}$. Then $K_{\alpha+1}$ is the disjoint sum of the
spaces $H_k$ and $\mathbb N$, $a_{\alpha+1}$ is the point at infinity of $\mathbb N$,
and

$$
 u_{\alpha+1}(x)(\theta)=\frac{v_k(x|_{H_k})(\theta)}{k}\quad(\theta\in H_k),
 \qquad
 u_{\alpha+1}(x)(k)=\frac12\Bigl(\frac{x(k)}{k^2}-\frac{x(b_k)}{k}\Bigr),
$$

with $u_{\alpha+1}(x)(a_{\alpha+1})=0$. These operators have norm at most
one (pp. 222, 223, and 226 of {cite}`SaintRaymond1976`); this also
follows from the formulas by induction.

We prove compactness by induction on $\alpha$. The operator $u_1$ is the
limit in operator norm of its truncations to the coordinates
$n\leq N$, which have finite rank and are at distance at most $1/(N+1)$
from $u_1$. Let $\alpha\geq1$, and suppose that the operators of the
earlier stages are compact. For $N\in\mathbb N$, let $t_N(x)$ agree with
$u_{\alpha+1}(x)$ on the blocks and scalar coordinates of index $n\leq N$
and vanish elsewhere. If $\left\lVert x\right\rVert\leq1$, each omitted block coordinate
has absolute value at most $1/n$, and each omitted scalar coordinate at
most $\frac12(1/n^2+1/n)\leq1/n$, where $n>N$. Hence
$\left\lVert u_{\alpha+1}-t_N\right\rVert\leq1/(N+1)$. Each block of $t_N$ is the
composition of a restriction map of norm one, a compact operator of an
earlier stage, and an isometric inclusion, and the retained scalar
coordinates have finite rank. Thus each $t_N$ is compact, and so is
$u_{\alpha+1}$.
:::

:::{prf:corollary} Corollary 13.9 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: cor-cc-banach-realizations

For every $\xi\in\mathcal I_{\mathrm B}$ there are separable
Banach spaces $X,Y$ and a compact injective operator $T:X\to Y$
with proper range and $\ell_{\boldsymbol\Delta}(T(X);Y)=\xi$. Thus every index
in the Banach classification (compare
{prf:ref}`thm-cc-banach-classification`) has a compact realisation.
:::

:::{prf:proof}
A one-dimensional subspace of $\ell_2$ gives the closed case.
The additive cases are {prf:ref}`thm-cc-additive-ranges`. The
multiplicative cases follow from Saint Raymond's construction
(Théorème 21 and Corollaire 24, pp. 221–227 of {cite}`SaintRaymond1976`),
as formulated in Theorem 2.8 of {cite}`BDP2000`: the exact lower bounds come
from the continuous reductions of
Théorème 23 and Corollaire 24 of {cite}`SaintRaymond1976`,
and the operators are compact by {prf:ref}`lem-cc-limit-sr-compact`. The
multiplicative indices of {cite}`BDP2000` are translated as explained in
[](#sec-cc-classical-inputs).

For $\beta=1+\lambda+n+2$, take compact injective operators
$T_\Sigma:X_\Sigma\to Y_\Sigma$ and $T_\Pi:X_\Pi\to Y_\Pi$ whose
ranges have complexity classes $\boldsymbol\Sigma^0_\beta$ and $\boldsymbol\Pi^0_\beta$,
respectively. The product operator

$$
 T_\Sigma\times T_\Pi:X_\Sigma\times X_\Pi
   \longrightarrow Y_\Sigma\oplus_{\ell_2}Y_\Pi
$$

is compact and injective, the $\ell_2$-sum being identified
with the product Banach space. Its range is the product of the two
ranges. Writing $R_\Sigma=T_\Sigma(X_\Sigma)$ and
$R_\Pi=T_\Pi(X_\Pi)$, one has

$$
 R_\Sigma\times R_\Pi
   =(R_\Sigma\times Y_\Pi)\cap(Y_\Sigma\times R_\Pi),
$$

so the product is the intersection of a $\boldsymbol\Sigma^0_\beta$ set and a
$\boldsymbol\Pi^0_\beta$ set. Equivalently,

$$
 R_\Sigma\times R_\Pi
   =(Y_\Sigma\times R_\Pi)\setminus
    \bigl((Y_\Sigma\setminus R_\Sigma)\times R_\Pi\bigr)
$$

is a difference of two $\boldsymbol\Pi^0_\beta$ sets. If the product
belonged to $\boldsymbol\Pi^0_\beta$, a section over a point of $R_\Pi$
would place $R_\Sigma$ in $\boldsymbol\Pi^0_\beta$. If it belonged to
$\boldsymbol\Sigma^0_\beta$, a section over a point of $R_\Sigma$ would place
$R_\Pi$ in $\boldsymbol\Sigma^0_\beta$. Thus the product lies in neither class.
{prf:ref}`lem-cc-difference` then excludes the dual difference class, so
the complexity class of the product range is $D(\boldsymbol\Pi^0_\beta)$.
This is the product construction of Proposition 2.10 of {cite}`BDP2000`,
with the additive factor supplied by
{prf:ref}`thm-cc-additive-ranges`.

The base class $D(\boldsymbol\Pi^0_2)$ is realised by the bounded-variation
space in {prf:ref}`ex-cc-bv`. For a Banach target, take

$$
 T:\ell_1\to\ell_2,\qquad (Ta)_n=2^{-n}\sum_{k\ge n}a_k,
$$

whose range is the weighted version of $\mathrm{bv}_0$.
Its finite-coordinate truncations converge in operator norm,
since the $\ell_2$ norm of the output tail is bounded by
$(\sum_{n>m}4^{-n})^{1/2}\|a\|_1$; hence $T$ is compact.
For $y\in\ell_2$, put $z_n=2^ny_n$. The conditions

$$
 \sum_n|z_n-z_{n+1}|<\infty,\qquad \liminf_n|z_n|=0
$$

are respectively $\boldsymbol\Sigma^0_2$ and $\boldsymbol\Pi^0_2$ in $\ell_2$ and
together describe the range. Since $Te_k$ converges in $\ell_2$
to $(2^{-n})_n$, which is outside the range, the closed-ball test
excludes $\boldsymbol\Sigma^0_2$. Density and properness exclude $\boldsymbol\Pi^0_2$;
{prf:ref}`lem-cc-difference` then shows that the complexity class of the range
in $\ell_2$ is $D(\boldsymbol\Pi^0_2)$.
The remaining difference cases are {prf:ref}`thm-cc-limit-difference`.
:::

:::{prf:corollary} Every infinite-dimensional Banach target, Corollary 13.10 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: cor-cc-banach-fixed-target

Let $Y$ be a separable infinite-dimensional Banach space.
For every $\xi\in\mathcal I_{\mathrm B}$ there are a separable
Banach space $X$ and a compact injective operator $S:X\to Y$ with
$\ell_{\boldsymbol\Delta}(S(X);Y)=\xi$.
For $\xi>0$ the range can be chosen dense.
In particular, every index in $\mathcal I_{\mathrm B}$ occurs in
$c_0(\mathbb N;Z)$ for every nontrivial separable Banach space $Z$.
:::

:::{prf:proof}
The complexity class of a one-dimensional subspace of $Y$ in $Y$
is $\boldsymbol\Pi^0_1$.
For a nonclosed class, take a compact injective operator $T:X\to Y_0$
from {prf:ref}`cor-cc-banach-realizations`, and replace $Y_0$ by
$\overline{T(X)}$. This does not change the complexity class of $T(X)$.
The space $Y_0$ is separable and infinite-dimensional.
By Proposition 2.1, p. 44 of {cite}`BDP2000`, applied with domain $Y_0$,
target $Y$, and the norming subspace $N=Y_0^*$, there is a compact
injective operator $P:Y_0\to Y$ with dense range. Then $S=P\circ T$ is compact, injective,
and dense, with the same domain $X$.

We prove directly that this composition preserves the complexity class of the range.
Put

$$
 A=T(X),\qquad K_m=\overline{T(mB_X)}^{\,Y_0},
 \qquad U=\bigcup_{m\ge1}K_m.
$$

Each $K_m$ is compact and $A\subseteq U$.
For any $B\subseteq U$ belonging to $\boldsymbol\Sigma^0_\beta(Y_0)$, $\beta\ge2$,
the identity

$$
 P(B)=\bigcup_{m\ge1}P(B\cap K_m)
$$

shows that $P(B)\in\boldsymbol\Sigma^0_\beta(Y)$: the restriction of $P$
to $K_m$ is a homeomorphism onto the compact set $P(K_m)$,
and $\boldsymbol\Sigma^0_\beta$ is closed under countable unions and passage
from the closed subspace $P(K_m)$ to $Y$.

If $B\subseteq U$ belongs to $\boldsymbol\Pi^0_\beta(Y_0)$ with $\beta\ge3$,
then $U\setminus B\in\boldsymbol\Sigma^0_\beta(Y_0)$, so the preceding
paragraph gives $P(U\setminus B)\in\boldsymbol\Sigma^0_\beta(Y)$.
The set $P(U)$ is $\sigma$-compact, hence $\boldsymbol\Sigma^0_2$, and
$Y\setminus P(U)\in\boldsymbol\Pi^0_2\subseteq\boldsymbol\Sigma^0_\beta$.
Injectivity of $P$ yields the complement identity

$$
 Y\setminus P(B)
   =(Y\setminus P(U))\cup P(U\setminus B)\in\boldsymbol\Sigma^0_\beta(Y),
$$

and therefore $P(B)\in\boldsymbol\Pi^0_\beta(Y)$.

For $D(\boldsymbol\Pi^0_\beta)$ with $\beta\ge3$, write
$A=B_1\setminus B_2$ with $B_i\in\boldsymbol\Pi^0_\beta(Y_0)$.
We bound the images of the intersections with $U$ before taking their
difference. Since $A\subseteq U$, injectivity gives

$$
 P(A)=P(U\cap B_1)\setminus P(U\cap B_1\cap B_2).
$$

For $\beta\ge3$ one has $U\in\boldsymbol\Sigma^0_2(Y_0)\subseteq\boldsymbol\Sigma^0_\beta(Y_0)$,
so $U\setminus B_1\in\boldsymbol\Sigma^0_\beta(Y_0)$. The additive transfer
already proved yields $P(U\setminus B_1)\in\boldsymbol\Sigma^0_\beta(Y)$.
The complement identity

$$
 Y\setminus P(U\cap B_1)
   =(Y\setminus P(U))\cup P(U\setminus B_1)
   \in\boldsymbol\Sigma^0_\beta(Y)
$$

therefore gives $P(U\cap B_1)\in\boldsymbol\Pi^0_\beta(Y)$.
The same argument with $B_1\cap B_2$ in place of $B_1$ puts
$P(U\cap B_1\cap B_2)$ in $\boldsymbol\Pi^0_\beta(Y)$. Hence
$P(A)\in D(\boldsymbol\Pi^0_\beta)(Y)$.

For $D(\boldsymbol\Pi^0_2)$, write $A=F\cap Q$ with $F\in\boldsymbol\Sigma^0_2(Y_0)$
and $Q\in\boldsymbol\Pi^0_2(Y_0)$. The sets $F\cap U$ and
$(F\cap U)\setminus A=F\cap U\cap(Y_0\setminus Q)$ are
$\sigma$-compact. Their continuous images are $\sigma$-compact,
and injectivity gives

$$
 P(A)=P(F\cap U)\setminus P\bigl((F\cap U)\setminus A\bigr).
$$

This is the intersection of a $\boldsymbol\Sigma^0_2$ set and a $\boldsymbol\Pi^0_2$ set.
We have therefore transferred every required upper bound.
All exact lower bounds, including exclusion of the dual difference
class, transfer by the continuous-preimage identity
$A=P^{-1}(P(A))$.

Finally, $c_0(\mathbb N;Z)$ is separable and infinite-dimensional for every
nontrivial separable Banach space $Z$. For this target one can also
use the explicit compact injection

$$
 P(y)=\bigl(2^{-n}h_n(y)z_0\bigr)_{n\ge1},
$$

where $\left\lVert z_0\right\rVert=1$ and $(h_n)\subseteq B_{Y_0^*}$ is a countable
norming family. This formula suffices for existence in $c_0(\mathbb N;Z)$;
the preceding general construction additionally gives density.
:::

The domain $X_\lambda$ contains a closed copy of $\ell_1$.
Indeed, the closed linear span of $(\iota_nu_n)$ in $E$ is an isometric copy of
$\ell_1$, and its intersection with $\ker f$ is the zero-sum hyperplane,
again isomorphic to $\ell_1$. Consequently, $X_\lambda^*$ and
$X_\lambda^{**}$ are nonseparable.
{prf:ref}`thm-cc-limit-difference` answers
(Question 2.11, p. 47 of {cite}`BDP2000`) with a Banach domain and a compact
operator: at a positive limit
$\lambda$, its multiplicative index $\lambda+1$ corresponds to
$\boldsymbol\Pi^0_{\lambda+1}$ under the historical convention recorded in
[](#sec-cc-classical-inputs). The question itself permits
a Fréchet domain; {prf:ref}`thm-cc-complexity-frechetable`
already answers it in that generality. The present construction
provides a Banach domain and a compact operator.
The realisations in $c_0(\mathbb N;Z)$, for every nontrivial separable Banach
space $Z$, are obtained from {prf:ref}`cor-cc-banach-fixed-target`.
The remaining questions of {cite}`BDP2000` on the Borel and topological
classification of operator images are treated in {cite}`LupiniOperatorImages2026`.

(sec-cc-classification-subspaces)=
## The classification of Fréchet and Banach subspaces

We combine the upper restrictions with the realisation theorems.

:::{prf:theorem} Lupini, Theorems 1.3 and 10.3 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-frechet-classification

The Borel indices of the ranges of nonsurjective continuous linear maps between
separable Fréchet spaces are exactly the indices in
$\omega_1^{\boldsymbol\Delta}$, with the complexity classes given by the table
of fractional indices. For a Fréchet subspace $Y$ of a separable Fréchet
space $X$ and $\alpha<\omega_1$, the Solecki subgroup $s^Y_\alpha(X)$ is the
smallest $\boldsymbol{\Pi}^0_{1+\alpha+1}$ Fréchet subspace of $X$
containing $Y$.
:::

:::{prf:proof}
The range of a nonsurjective continuous linear map between separable Fréchet
spaces is a proper subspace of the target, and hence a nonopen Polish subgroup.
Thus its Borel index lies in $\omega_1^{\boldsymbol\Delta}$, with the
complexity class given by the table of fractional indices
({prf:ref}`thm-cc-polish-subgroup-classification`).
{prf:ref}`thm-cc-complexity-frechetable` realises every index in
$\mathcal I_{\mathbb Z}$ by linear maps; {prf:ref}`thm-cc-additive-ranges`
realises every other index by maps between separable Banach spaces, hence also
between separable Fréchet spaces. The assertion on the Solecki subgroups is
{prf:ref}`thm-cc-characterize-solecki-frechet`. The classification of the
ranges is also stated for operator images in
Theorem 2.11 of {cite}`LupiniOperatorImages2026`.
:::

:::{prf:theorem} Theorem 11.2 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-complexity-banachable

Let $V$ be a separable Fréchet space and let $H$ be a proper
Banach subspace of $V$. Then
$\ell_{\boldsymbol\Delta}(H;V)\in\mathcal I_{\mathrm B}$.
Conversely, for every $\xi\in\mathcal I_{\mathrm B}$ and every
nontrivial separable Banach space $Z$, there is a proper Banach
subspace $H$ of $c_0(\mathbb N;Z)$ with
$\ell_{\boldsymbol\Delta}(H;c_0(\mathbb N;Z))=\xi$.
It can be chosen as the range of a compact injective linear operator
from a separable Banach space. Here $c_0(\mathbb N;Z)$ is the
supremum-norm space of norm-null sequences in $Z$.
:::

:::{prf:proof}
For a Banach subspace, the general upper list of
{prf:ref}`thm-cc-polish-subgroup-classification` applies, and
{prf:ref}`cor-cc-banachable-limit-collapse` excludes the exact classes
$\boldsymbol\Pi^0_\lambda$ at positive limits $\lambda$. The classes left are
precisely those of the indices in $\mathcal I_{\mathrm B}$.
{prf:ref}`cor-cc-banach-realizations` realises every one by a compact
injective operator between separable Banach spaces.
{prf:ref}`cor-cc-banach-fixed-target` places them in every prescribed
separable infinite-dimensional Banach target, in particular in
$c_0(\mathbb N;Z)$ for any nontrivial separable Banach space $Z$.
:::

:::{prf:theorem} Lupini, Theorem 1.4 and Corollary 13.10 of {cite}`LupiniPolishSubgroupsArXiv2026`
:label: thm-cc-banach-classification

The Borel indices of the ranges of nonsurjective continuous linear maps between
separable Banach spaces are exactly the indices in $\mathcal I_{\mathrm B}$,
that is, all the indices in $\omega_1^{\boldsymbol\Delta}$ except the positive
limit ordinals. Every such index occurs in every separable
infinite-dimensional Banach space $Y$: for every $\xi\in\mathcal I_{\mathrm B}$
there are a separable Banach space $X$ and a compact injective linear operator
$S\colon X\to Y$ with $\ell_{\boldsymbol\Delta}(S(X);Y)=\xi$, and for $\xi>0$
the range can be chosen dense.
:::

:::{prf:proof}
The range of a nonsurjective continuous linear map between separable Banach
spaces is the range of the injective map that it induces on the quotient of its
domain by its kernel, so it is a proper Banach subspace of the target, and its
Borel index lies in $\mathcal I_{\mathrm B}$ by
{prf:ref}`thm-cc-complexity-banachable`.
{prf:ref}`cor-cc-banach-realizations` realises every index in
$\mathcal I_{\mathrm B}$ by a compact injective operator between separable
Banach spaces, and {prf:ref}`cor-cc-banach-fixed-target` gives the
assertions on a fixed target.
:::

:::{prf:corollary} Nuclear realisations of the Banach list, Corollary 3.6 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-banach-list

Let $F$ be an infinite-dimensional separable Banach space, let
$\xi\in\mathcal I_{\mathrm B}$ with $\xi>0$, and let $\varepsilon_n\downarrow0$ be
positive numbers. There are a separable Banach space $X$ and an injective nuclear
operator $S\colon X\to F$ with dense range such that
$\ell_{\boldsymbol\Delta}(S(X);F)=\xi$ and $a_n(S)\leq\varepsilon_n$ for every
$n\geq1$.
:::

:::{prf:proof}
By {prf:ref}`thm-cc-banach-classification` there are a separable Banach space
$X$ and a compact injective operator $T\colon X\to F$ with
$\ell_{\boldsymbol\Delta}(T(X);F)=\xi$. As $\xi>0$, the range is not closed, so $X$
is infinite-dimensional. {prf:ref}`lem-toi-nuclear-transfer` gives an injective
nuclear operator $S\colon X\to F$ with dense range, approximation numbers bounded
by the $\varepsilon_n$, and range homeomorphic to $T(X)$; by
{prf:ref}`rem-toi-nuclear-complexity`, $\ell_{\boldsymbol\Delta}(S(X);F)=\xi$.
:::

:::{prf:corollary} Additive ranges at limit levels, Theorem 3.1(ii) of {cite}`LupiniOperatorImages2026`
:label: cor-cc-additive-limit

Let $T\colon X\to Y$ be an injective operator between separable Fréchet spaces
and let $\lambda$ be a nonzero countable limit ordinal. If
$TX\in\boldsymbol\Sigma^0_{1+\lambda}(Y)$, then $TX\in\boldsymbol\Pi^0_{1+\xi}(Y)$ for
some $\xi<\lambda$.
:::

:::{prf:proof}
Let $\rho$ be the Solecki rank of $N=TX$ in $Y$, so that $N=s^N_\rho(Y)$ belongs to
$\boldsymbol\Pi^0_{1+\rho+1}(Y)$ by {prf:ref}`thm-cc-solecki-minimality`. If
$\rho<\lambda$, take $\xi=\rho+1<\lambda$. Otherwise, as
$N\in\boldsymbol\Sigma^0_{1+\lambda}(Y)\subseteq\boldsymbol\Pi^0_{1+\lambda+1}(Y)$
({prf:ref}`prop-hierarchy-inclusions`), the minimality of
$s^N_\lambda(Y)$ gives $s^N_\lambda(Y)=N$, so $\rho=\lambda$. Then $N$ is not closed,
and by {prf:ref}`thm-cc-solecki-rank-classes` its complexity class is
$\boldsymbol\Pi^0_{1+\lambda}$, so $N\notin\boldsymbol\Sigma^0_{1+\lambda}(Y)$, a
contradiction.
:::

The phantom length of {prf:ref}`def-la-phantom-length` refines the Borel
index of a Fréchet subspace. For a Fréchet subspace $N$ of a separable
Fréchet space $Y$, the least Polish subgroup of $Y$ containing $N$ of Borel class
at most $\alpha$ is the Solecki subgroup $s^N_\alpha(Y)$: by
{prf:ref}`thm-cc-solecki-minimality` it is the least
$\boldsymbol\Pi^0_{1+\alpha+1}$ subgroup containing $N$, and when $\alpha$ is zero or a
limit it belongs to $\boldsymbol\Pi^0_{1+\alpha}(Y)$ by
{prf:ref}`thm-farah-solecki`.

:::{prf:proposition} Phantom length and complexity class, Proposition 2.13 of {cite}`LupiniOperatorImages2026`
:label: prop-cc-phantom-dictionary

Let $N$ be a nonclosed Fréchet subspace of a separable Fréchet space $Y$, with
Solecki rank $\lambda+n$, where $\lambda$ is zero or a countable limit and
$n<\omega$, and put $H=s^N_{\lambda+n-1}(Y)$ when $n\geq1$. Then

$$
 \ell_{\mathrm{Ph}}(Y/N)=
 \begin{cases}
  \lambda,&n=0,\\
  \lambda+n,&n\geq1,\ N\notin\mathrm D(\boldsymbol\Pi^0_2)(H),\\
  (\lambda+n-1)+\tfrac12+\varepsilon,
    &n\geq1,\ N\in\mathrm D(\boldsymbol\Pi^0_2)(H)\setminus\boldsymbol\Sigma^0_2(H),\\
  \lambda+\tfrac12,&n=1,\ N\in\boldsymbol\Sigma^0_2(H),\\
  (\lambda+n-1)+\tfrac12-\varepsilon,
    &n\geq2,\ N\in\boldsymbol\Sigma^0_2(H),\ N\in\boldsymbol\Sigma^0_{1+\lambda+n}(Y),\\
  (\lambda+n-1)+\tfrac12,
    &n\geq2,\ N\in\boldsymbol\Sigma^0_2(H),\ N\notin\boldsymbol\Sigma^0_{1+\lambda+n}(Y),
 \end{cases}
$$

with the relative classes taken for the Polish topology of $H$. Moreover
$N\in\Gamma_{\ell_{\mathrm{Ph}}(Y/N)}(Y)$, and the complexity class of $N$ in $Y$ is
$\Gamma_{\ell_{\mathrm{Ph}}(Y/N)}$, except when $\ell_{\mathrm{Ph}}(Y/N)$ is a lower
fractional index $\sigma+\tfrac12-\varepsilon$, in which case it is
$\boldsymbol\Sigma^0_{1+\sigma+1}$.
:::

:::{prf:proof}
Write $\rho=\lambda+n$. By the paragraph before the proposition, the bounds of
{prf:ref}`def-la-phantom-length` read: $\ell_{\mathrm{Ph}}(Y/N)\leq\alpha$ if
and only if $s^N_\alpha(Y)=N$, that is, $\rho\leq\alpha$;
$\ell_{\mathrm{Ph}}(Y/N)\leq\alpha+\tfrac12$ if and only if
$N\in\boldsymbol\Sigma^0_2(s^N_\alpha(Y))$;
$\ell_{\mathrm{Ph}}(Y/N)\leq\alpha+\tfrac12+\varepsilon$ if and only if
$N\in\mathrm D(\boldsymbol\Pi^0_2)(s^N_\alpha(Y))$; and, for a successor $\sigma$,
$\ell_{\mathrm{Ph}}(Y/N)\leq\sigma+\tfrac12-\varepsilon$ if and only if
$N\in\Gamma_{\sigma+1/2-\varepsilon}(Y)$. In particular
$\ell_{\mathrm{Ph}}(Y/N)\leq\rho$, and $\ell_{\mathrm{Ph}}(Y/N)>\alpha$ for every
ordinal $\alpha<\rho$. If $\sigma<\rho$ is a successor, then
$N\notin\boldsymbol\Pi^0_{1+\sigma+1}(Y)$, by the minimality of $s^N_\sigma(Y)\neq N$, so
the last bound at $\sigma$ holds if and only if
$N\in\boldsymbol\Sigma^0_{1+\sigma+1}(Y)$.

If $n=0$, then $\lambda=\rho$ is a nonzero limit, as $N$ is not closed, and no bound
at an index below $\lambda$ holds. A bound $\alpha+\tfrac12$ or
$\alpha+\tfrac12+\varepsilon$ with $\alpha<\lambda$ would give
$N\in\mathrm D(\boldsymbol\Pi^0_2)(s^N_\alpha(Y))\subseteq\boldsymbol\Pi^0_3(s^N_\alpha(Y))$,
hence $s^N_{\alpha+1}(Y)=s^N_1(s^N_\alpha(Y))=N$ by minimality, and $\rho\leq\alpha+1$;
a bound $\sigma+\tfrac12-\varepsilon$ with $\sigma<\lambda$ would give
$N\in\boldsymbol\Sigma^0_{1+\sigma+1}(Y)\subseteq\boldsymbol\Pi^0_{1+\sigma+2}(Y)$, and
$\rho\leq\sigma+1$. Both contradict $\rho=\lambda$. So
$\ell_{\mathrm{Ph}}(Y/N)=\lambda$.

Let $n\geq1$ and $\alpha=\rho-1=\lambda+n-1$. The indices strictly between $\alpha$
and $\rho$ are $\alpha+\tfrac12$ and $\alpha+\tfrac12+\varepsilon$, preceded by
$\alpha+\tfrac12-\varepsilon$ when $\alpha$ is a successor, that is, when $n\geq2$.
By {prf:ref}`thm-cc-solecki-rank-classes`, if $N\notin\mathrm D(\boldsymbol\Pi^0_2)(H)$
its complexity class is $\boldsymbol\Pi^0_{1+\rho+1}$, so
$N\notin\boldsymbol\Sigma^0_{1+\rho}(Y)$; the bounds at $\alpha+\tfrac12$ and
$\alpha+\tfrac12+\varepsilon$ fail too, as
$\boldsymbol\Sigma^0_2(H)\subseteq\mathrm D(\boldsymbol\Pi^0_2)(H)$, so
$\ell_{\mathrm{Ph}}(Y/N)=\rho$. If
$N\in\mathrm D(\boldsymbol\Pi^0_2)(H)\setminus\boldsymbol\Sigma^0_2(H)$, its complexity
class is $\mathrm D(\boldsymbol\Pi^0_{1+\rho})$, so again
$N\notin\boldsymbol\Sigma^0_{1+\rho}(Y)$; the bound at $\alpha+\tfrac12+\varepsilon$
holds and those below it fail. If $N\in\boldsymbol\Sigma^0_2(H)$, the bound at
$\alpha+\tfrac12$ holds; when $n=1$ there is no lower fractional index, and when
$n\geq2$ the bound at $\alpha+\tfrac12-\varepsilon$ holds if and only if
$N\in\boldsymbol\Sigma^0_{1+\alpha+1}(Y)=\boldsymbol\Sigma^0_{1+\lambda+n}(Y)$. This
proves the formula.

The last assertion follows by comparing the formula with the table of fractional
indices ({prf:ref}`def-cc-fractional-classes`) and with the complexity classes
of {prf:ref}`thm-cc-solecki-rank-classes`: the class is
$\boldsymbol\Pi^0_{1+\lambda}=\Gamma_\lambda$ when $n=0$,
$\boldsymbol\Pi^0_{1+\rho+1}=\Gamma_\rho$ in the second case,
$\mathrm D(\boldsymbol\Pi^0_{1+\rho})=\Gamma_{\alpha+1/2+\varepsilon}$ in the third and
sixth cases, where also
$\Gamma_{\alpha+1/2}=\Gamma_{\alpha+1/2+\varepsilon}$, and
$\boldsymbol\Sigma^0_{1+\lambda+1}=\Gamma_{\lambda+1/2}$ in the fourth case; in the
fifth case it is $\boldsymbol\Sigma^0_{1+\rho}=\boldsymbol\Sigma^0_{1+\alpha+1}$, since $N$
belongs to $\boldsymbol\Sigma^0_{1+\rho}(Y)$ and its class is
$\boldsymbol\Sigma^0_{1+\rho}$ or $\mathrm D(\boldsymbol\Pi^0_{1+\rho})$.
:::

:::{prf:remark} What the phantom length records, Remarks 2.14 and 2.15 of {cite}`LupiniOperatorImages2026`
:label: rem-cc-phantom-not-injective

The assignment $\xi\mapsto\Gamma_\xi$ is not injective: at a successor $\sigma$,
the indices $\sigma+\tfrac12$ and $\sigma+\tfrac12+\varepsilon$ carry the same class
$\mathrm D(\boldsymbol\Pi^0_{1+\sigma+1})$, and by
{prf:ref}`prop-cc-phantom-dictionary` they are told apart by the class of $N$
in $s^N_\sigma(Y)$, not by its class in $Y$. Thus the complexity class of $N$ in $Y$
determines only its Borel index, which is the image of $\ell_{\mathrm{Ph}}(Y/N)$
under the map $\omega_1^{\mathrm{Ph}}\to\omega_1^{\boldsymbol\Delta}$ sending
$\sigma+\tfrac12+\varepsilon$ to $\sigma+\tfrac12$ at every successor $\sigma$ and
fixing the other indices. Realisation theorems that prescribe complexity classes,
such as {prf:ref}`thm-cc-frechet-classification`, do not decide which of the two
indices above a successor is attained. Grouped by unit intervals, the complexity
classes of nonclosed Fréchet subspaces give the trichotomy of Banakh, Dobrowolski
and Plichko: the indices $\xi$ with $\alpha<\xi\leq\alpha+1$ carry exactly the classes
$\boldsymbol\Sigma^0_{1+\alpha+1}$, $\mathrm D(\boldsymbol\Pi^0_{1+\alpha+1})$ and
$\boldsymbol\Pi^0_{1+\alpha+2}$, the lower fractional index
$\alpha+\tfrac12-\varepsilon$, present when $\alpha$ is a successor, carrying the
additive class.
:::

Much of this realisation theory is classical. Banakh, Dobrowolski and Plichko
stated the fixed-target assertions in
Theorems 2.6–2.8 and Proposition 2.10 of {cite}`BDP2000`, apart from the classes
$D(\boldsymbol{\Pi}^0_{1+\lambda+1})$ with $\lambda$ zero or a countable
limit; the closed case is elementary. Ding and Gao, and Malicki, constructed
arbitrarily complex ranges in fixed targets
{cite}`DingGao2008,Malicki2008`. Two constructions complete the realisations:
{prf:ref}`thm-cc-successor-additive` and {prf:ref}`thm-cc-bdp-question`
(Subsection 1.4 of {cite}`LupiniPolishSubgroupsArXiv2026`).

:::{prf:remark} The questions of Malicki
:label: rem-cc-malicki-questions

Malicki ended his paper, received in January 2007, with two questions
(p. 322 of {cite}`Malicki2008`). The first asks whether, for a given Banach space
$Y$, there is a single Banach space whose images in $Y$ under linear embeddings
have unbounded Borel complexity. The fixed-domain construction of Banakh,
Dobrowolski and Plichko, published in 2000, already answers it affirmatively:
for every separable nonquasireflexive Banach space $X$, every separable Banach
space $Y$ and every $\alpha<\omega_1$ there is a compact injective dense
operator $T\colon X\to Y$ with
$T(X)\in\boldsymbol{\Pi}^0_{1+\alpha+2}(Y)\setminus\boldsymbol{\Pi}^0_{1+\alpha+1}(Y)$
(Theorem 2.6 of {cite}`BDP2000`). The second asks whether, for a given
$\alpha<\omega_1$, some Banach space has all its nontrivial Polishable
subspaces of Borel class higher than $\alpha$. With nontrivial understood as
nonclosed, no lower bound beyond the obvious one holds: a nonclosed Polish
subgroup is never $\boldsymbol{\Pi}^0_2$ ({prf:ref}`thm-farah-solecki`),
and every separable infinite-dimensional Banach space $Y$ has a dense Banach
subspace of complexity class $\boldsymbol{\Sigma}^0_2$, the index $\tfrac12$
of {prf:ref}`thm-cc-banach-classification`. This already follows from the
case $\alpha=0$ of Theorem 2.7 of {cite}`BDP2000`
(Subsection 1.4 of {cite}`LupiniPolishSubgroupsArXiv2026`); see also
Section 5.5 of {cite}`LupiniOperatorImages2026`.
:::

:::{prf:proposition} A fixed domain for Malicki's first question, Proposition 5.17 of {cite}`LupiniOperatorImages2026`
:label: prop-cc-malicki-fixed

For every infinite-dimensional separable Banach space $Y$ and every countable ordinal
$\alpha$, there is an injective nuclear operator $T_\alpha\colon\ell^1\to Y$ with dense
range such that

$$
 T_\alpha(\ell^1)\in\boldsymbol\Pi^0_{1+\alpha+2}(Y)\setminus\boldsymbol\Pi^0_{1+\alpha+1}(Y).
$$

Thus the images of the single domain $\ell^1$ in each such $Y$ have unbounded Borel
complexity.
:::

:::{prf:proof}
{prf:ref}`thm-toi-all-additive-universal` gives an injective nuclear operator
$T_\alpha\colon\ell^1\to Y$ with dense range in
$\boldsymbol\Sigma^0_{1+\alpha+1}(Y)\setminus\boldsymbol\Pi^0_{1+\alpha+1}(Y)$, and
$\boldsymbol\Sigma^0_{1+\alpha+1}(Y)\subseteq\boldsymbol\Pi^0_{1+\alpha+2}(Y)$
({prf:ref}`prop-hierarchy-inclusions`).
:::

:::{prf:proposition} Dense $F_\sigma$ Banach subspaces, Proposition 5.18 of {cite}`LupiniOperatorImages2026`
:label: prop-cc-malicki-low

Every infinite-dimensional separable Banach space $Y$ is the target of an injective
nuclear operator $S\colon\ell^2\to Y$ with dense range of complexity class
$\boldsymbol\Sigma^0_2$ in $Y$.
:::

:::{prf:proof}
By the theorem of Ovsepian and Pełczyński {cite}`OvsepianPelczynski1975`, $Y$ has a
bounded biorthogonal system $(y_n,y_n^*)_{n\geq1}$ such that the span of the $y_n$ is
dense; normalise so that $\|y_n\|=1$. Put $S(a)=\sum_{n\geq1}2^{-n}a_ny_n$ for
$a\in\ell^2$. This series of rank-one operators converges absolutely in norm, so $S$
is nuclear. Its range contains every $y_n$, so it is dense, and $S$ is injective, as
$y_n^*(S(a))=2^{-n}a_n$. It is not surjective, since a compact operator onto an
infinite-dimensional Banach space would be open ({prf:ref}`thm-open-mapping`) and
map the unit ball onto a relatively compact neighbourhood of $0$. As $\ell^2$ is
reflexive, its balls are weakly compact, and $S$ maps them to norm compact sets, so
$S(\ell^2)=\bigcup_mS(mB_{\ell^2})$ is $\sigma$-compact and belongs to
$\boldsymbol\Sigma^0_2(Y)$. By {prf:ref}`lem-cc-closed-image`, the dense proper range is
not in $\boldsymbol\Pi^0_2(Y)$.
:::

:::{prf:remark} A question of Banakh, Dobrowolski and Plichko on difference classes, Theorem 4.26 of {cite}`LupiniOperatorImages2026`
:label: rem-cc-q211

Banakh, Dobrowolski and Plichko asked whether, for a limit ordinal $\alpha$, some
operator image has complexity class $\mathrm D(\boldsymbol\Pi^0_{1+\alpha+1})$, the answer
being positive for $\alpha=0$ (Question 2.11 of {cite}`BDP2000`). As
$\alpha+\tfrac12+\varepsilon\in\mathcal I_{\mathrm B}$, {prf:ref}`cor-cc-banach-list`
answers it positively for every countable limit $\alpha$, with the range of an
injective nuclear operator with dense range in every infinite-dimensional separable
Banach space, in particular in $c_0(\mathbb N;Z)$ for every nontrivial separable
Banach space $Z$; and {prf:ref}`thm-cc-complexity-frechetable` gives such ranges in
$W^{\mathbb N}$ for every nontrivial separable Fréchet space $W$.
:::

(sec-cc-bounded-images)=
### Images of bounded sets

Banakh, Dobrowolski and Plichko asked whether an injective operator
$T\colon X\to Y$ between separable Banach spaces such that
$TB\in\boldsymbol\Pi^0_{1+\alpha+1}(Y)$ for every closed bounded set $B\subseteq X$ must
satisfy $TX\in\boldsymbol\Pi^0_{1+\alpha+2}(Y)$ (Question 1.9 of {cite}`BDP2000`). The
results below answer it for $\alpha=0$, give a criterion under a multiplicative
bound, and show that the images of the balls of one norm do not suffice. They also
show that a compact operator that preserves the weak topology of the unit ball has a
$\boldsymbol\Pi^0_3$ range.

:::{prf:proposition} Preserving the weak topology of the unit ball, Proposition 4.3 of {cite}`LupiniOperatorImages2026`
:label: prop-cc-weak-ball-adjoint

Let $T\colon X\to Y$ be a compact injective operator between Banach spaces, and put
$M=\overline{T^*(Y^*)}$, the norm closure. The following are equivalent:

- (i) $T$ restricts to a homeomorphism of the unit ball $B_X$, with the weak
  topology, onto $T(B_X)$, with the norm topology;
- (ii) $M=X^*$;
- (iii) $T^{**}$ is injective.

If $X$ and $Y$ are separable, these conditions imply $TX\in\boldsymbol\Pi^0_3(Y)$, and
$TX\in\boldsymbol\Sigma^0_3(Y)\setminus\boldsymbol\Pi^0_3(Y)$ requires $M$ not to be
norming.
:::

:::{prf:proof}
Since $\ker T^{**}$ is the annihilator of $T^*(Y^*)$, (ii) and (iii) are equivalent.
As $T$ is compact, it is continuous from the weak topology of $B_X$ to the norm
topology: a bounded weakly convergent net has a norm convergent image. Assume (ii),
and let $x_i,x\in B_X$ with $Tx_i\to Tx$ in norm. For $f\in X^*$ and $\varepsilon>0$
choose $g\in Y^*$ with $\|f-T^*g\|<\varepsilon$; then
$|f(x_i-x)|\leq2\varepsilon+|g(Tx_i-Tx)|$, so $x_i\to x$ weakly, which proves (i).
If $M\neq X^*$, the Hahn–Banach theorem gives a nonzero $z\in B_{X^{**}}$ vanishing
on $M$. By Goldstine's theorem choose a net $x_i\in B_X$ converging weak-star to $z$.
As $T$ is compact, $T^{**}$ takes values in $Y$, and $Tx_i\to T^{**}z=0$ in norm: the
net $(Tx_i)$ is relatively norm compact, and every cluster point has the values on
$Y^*$ prescribed by $T^{**}z$. If (i) held, $x_i$ would converge weakly to $0$,
contradicting $f(x_i)\to z(f)\neq0$ for a suitable $f\in X^*$.

Let $X$ and $Y$ be separable and $N=T^*(Y^*)$. Approximating in norm the terms of
a bounded weak-star convergent sequence gives $N_{(1)}=M_{(1)}$. By
{prf:ref}`lem-wsd-norming`(b) and {prf:ref}`thm-cc-oi-saint-raymond`, $M$ is
norming if and only if $N_{(1)}=X^*$, if and only if $TX\in\boldsymbol\Pi^0_3(Y)$. In
particular (ii) gives $TX\in\boldsymbol\Pi^0_3(Y)$.
:::

:::{prf:corollary} The unconditional bounded-set bound, Corollary 4.4 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-q19

Let $T\colon X\to Y$ be an injective operator from a separable Banach space into a
separable Fréchet space, and let $\theta=1+\alpha+1$ with $\alpha<\omega_1$. If
$TB\in\boldsymbol\Pi^0_\theta(Y)$ for some closed bounded neighbourhood $B$ of $0$ in
$X$, then $TX\in\boldsymbol\Sigma^0_{\theta+1}(Y)\subseteq\boldsymbol\Pi^0_{\theta+2}(Y)$.
If the image of every closed bounded subset of $X$ is a $G_\delta$ subset of $Y$, then
$TX\in\mathrm D(\boldsymbol\Pi^0_2)(Y)$; thus Question 1.9 of Banakh, Dobrowolski and
Plichko has a positive answer for $\alpha=0$.
:::

:::{prf:proof}
The first assertion follows from $TX=\bigcup_{m\geq1}mTB$. If the images of all
closed bounded sets are $G_\delta$, then $T$ is a strong $G_\delta$-embedding, taking
for $U$ the closed unit ball, and the range of a strong $G_\delta$-embedding belongs to
$\mathrm D(\boldsymbol\Pi^0_2)(Y)\subseteq\boldsymbol\Pi^0_3(Y)$ (Theorem 1.8 of {cite}`BDP2000`)
(Corollary 4.4 of {cite}`LupiniOperatorImages2026`).
:::

:::{prf:theorem} A conditional bounded-set criterion, Theorem 4.5 of {cite}`LupiniOperatorImages2026`
:label: thm-cc-q19-sharp

Let $T\colon X\to Y$ be an injective operator from a separable Banach space into a
separable Fréchet space, let $B_X$ be the closed unit ball of an equivalent norm on
$X$, let $\theta=1+\alpha+1$ with $\alpha<\omega_1$, and assume
$TX\in\boldsymbol\Pi^0_{\theta+1}(Y)$. The following are equivalent:

- (i) $T(B_X)\in\boldsymbol\Pi^0_\theta(Y)$;
- (ii) $TF\in\boldsymbol\Pi^0_\theta(Y)$ for every closed bounded set $F\subseteq X$;
- (iii) $TX\in\mathrm D(\boldsymbol\Pi^0_\theta)(Y)$;
- (iv) $TX\in\boldsymbol\Sigma^0_{\theta+1}(Y)$.

For every $\alpha$ there is an injective nuclear operator between separable Banach
spaces whose range has complexity class $\mathrm D(\boldsymbol\Pi^0_\theta)$, and for every
such operator the image of the closed unit ball of every equivalent norm belongs to
$\boldsymbol\Pi^0_\theta\setminus\boldsymbol\Sigma^0_\theta$.
:::

:::{prf:proof}
Clearly (ii) implies (i), and (i) implies (iv) by taking the multiples of the ball.
Under the assumed bound, (iv) implies (iii) by {prf:ref}`thm-bdp-restrictions`(3).
{prf:ref}`cor-cc-bdp13`, with $\xi=\alpha+1$, gives (iii)$\Rightarrow$(ii): it
bounds the images of the closed subsets of a neighbourhood of $0$, and every closed
bounded set is mapped into that neighbourhood by a dilation. The realisations are
given by {prf:ref}`cor-cc-banach-list`, with the index
$\alpha+\tfrac12+\varepsilon$ or $(\alpha+1)+\tfrac12$ according as $\alpha$ is zero or
a limit, or a successor. If the image of a ball of such an operator were also in
$\boldsymbol\Sigma^0_\theta$, so would be the union of its multiples, the range, which
has complexity class $\mathrm D(\boldsymbol\Pi^0_\theta)$.
:::

The criterion does not settle Question 1.9 for positive $\alpha$; the next corollary
shows that the balls of a single norm are not enough.

:::{prf:corollary} The balls of one norm do not suffice, Corollary 4.6 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-all-ball-obstruction

For every countable ordinal $\alpha$ and every infinite-dimensional separable Banach
space $Y$ there are an equivalent norm on $X=\ell^1$, with closed unit ball $B_X$, and
an injective nuclear operator $T\colon X\to Y$ with dense range such that

$$
 T(x+rB_X)\in\boldsymbol\Pi^0_{1+\alpha+1}(Y)\setminus\boldsymbol\Sigma^0_{1+\alpha+1}(Y)
 \quad(x\in X,\ r>0),\qquad
 TX\in\boldsymbol\Sigma^0_{1+\alpha+2}(Y)\setminus\boldsymbol\Pi^0_{1+\alpha+2}(Y).
$$
:::

:::{prf:proof}
Apply {prf:ref}`thm-toi-all-additive-universal` with the parameter $\alpha+1$. Its
assertion on balls gives the class of $T(rB_X)$, and
$T(x+rB_X)=Tx+rT(B_X)$, with translations homeomorphisms of $Y$. Its assertion on the
range gives the second formula.
:::

These examples do not answer Question 1.9 itself, since closed bounded sets need not
be balls; for $\alpha=0$, by {prf:ref}`cor-cc-q19`, some closed bounded set has an
image that is not $G_\delta$.

(sec-cc-projections)=
### Projections of ranges

Banakh, Cauty and Zarichnyi asked questions about the decompositions and projections
of proper analytic linear subspaces (Problems 1007 and 1008 of {cite}`BanakhCautyZarichnyi2007`).
For ranges of operators from Banach spaces into $\ell^2$, the required projections
also follow from the theorem of Fonf, Lajara, Troyanski and Zanco on operator ranges
{cite}`FonfLajaraTroyanskiZanco2019`.

:::{prf:proposition} Proper projections of ranges, Proposition 5.5 of {cite}`LupiniOperatorImages2026`
:label: prop-cc-projections

Let $T\colon X\to\ell^2$ be an injective operator from a separable Banach space $X$
with nonclosed range $N$. There are infinite-dimensional closed subspaces $H_1$ and
$H_2$ with $\ell^2=H_1\oplus H_2$ orthogonally such that the orthogonal projections
$P_i$ onto $H_i$ satisfy $P_iN\neq H_i$; if $N$ is dense, each $P_iN$ is dense and
proper. If $T\colon X\to\mathbb R^{\mathbb N}$ is an operator from a Banach space,
splitting the coordinates into two infinite sets gives two proper projected ranges in
the corresponding copies of $\mathbb R^{\mathbb N}$.
:::

:::{prf:proof}
Suppose first that $N$ is dense. Then $T^*\colon\ell^2\to X^*$ is injective, and it is
not bounded below, by the closed range theorem ({prf:ref}`thm-closed-range`). Its
restriction to every finite-codimensional subspace fails to be bounded below as well:
otherwise a sequence of unit vectors $u_n$ with $T^*u_n\to0$, decomposed along a
finite-dimensional complement, would have a subsequence whose finite-dimensional
components converge, and the lower bound on the other components would make it
Cauchy; its limit would be a unit vector in $\ker T^*$. So we can choose recursively an
orthonormal sequence $(e_n)$ with $\|T^*e_n\|<2^{-n}$. Let $H_2$ be the closed span of
the $e_{2n}$ and $H_1=H_2^\perp$; both are infinite-dimensional, as $H_1$ contains the
$e_{2n+1}$. If $P_iT$ were surjective onto $H_i$, its adjoint, the restriction of
$T^*$ to $H_i$, would be bounded below ({prf:ref}`thm-closed-range`), contrary to the
choice of the $e_n$. The projected ranges are dense, as images of a dense set. For a
general nonclosed $N$, apply this argument in the infinite-dimensional space
$\overline N$, and add $\overline N^\perp$ to one of the two summands; both projected
ranges remain proper by the same argument. For $\mathbb R^{\mathbb N}$, a continuous
linear surjection from a Banach space would induce, by the open mapping theorem
({prf:ref}`cor-open-mapping`), an isomorphism of a Banach quotient onto $\mathbb R^{\mathbb N}$, which
is not normable; apply this to the two coordinate projections of $T$.
:::

(sec-cc-schauder)=
## Coefficient spaces of Schauder bases

In this subsection Banach spaces are real. For a sequence $(x_n)$ of nonzero vectors
of a Banach space $X$, put

$$
 A_X=\operatorname{coef}(X,(x_n))=\Bigl\{a\in\mathbb R^{\mathbb N}:
 \sum_na_nx_n\text{ converges in }X\Bigr\},
$$

as in {prf:ref}`def-cc-coefficient-space`. By the Cauchy criterion,

$$
 A_X=\bigcap_{r\geq1}\bigcup_{N\in\mathbb N}\bigcap_{m>n\geq N}
 \Bigl\{a:\Bigl\|\sum_{i=n+1}^ma_ix_i\Bigr\|\leq2^{-r}\Bigr\}
 \in\boldsymbol\Pi^0_3(\mathbb R^{\mathbb N}).
$$ (eq-cc-schauder-cauchy)

Ding asked two questions about these sets (Question 6.3 of {cite}`Ding2017`). The first is
answered by {prf:ref}`cor-cc-coefficient-spaces`, also for coefficient spaces of
arbitrary sequences of nonzero vectors (Proposition 5.6 of {cite}`LupiniOperatorImages2026`).
The second asks whether, for a Schauder basis, $\boldsymbol\Pi^0_3$-completeness of $A_X$
implies that the equivalence relation $E_{c_0}$ of {prf:ref}`def-ellp` is Borel
reducible to the coset relation of $A_X$; {prf:ref}`thm-cc-ding-ii` answers it
negatively.

:::{prf:remark} Coefficient images of filter bases, Remark 5.7 of {cite}`LupiniOperatorImages2026`
:label: rem-cc-filter-coefficient-images

Let $X$ be a separable Banach space, $\mathcal F$ a proper filter on $\mathbb N$
containing the cofinite sets, and $(e_n,e_n^\sharp)$ a filter basis system with
$e_n^\sharp\in X^*$: every $x\in X$ is the limit along $\mathcal F$ of
$\sum_{n\leq m}e_n^\sharp(x)e_n$, and the coefficients are unique. The coefficient map
$x\mapsto(e_n^\sharp(x))_n$ from $X$ to $\mathbb R^{\mathbb N}$ is continuous and
injective, so its range $A$ is a Banach subspace of $\mathbb R^{\mathbb N}$, and the
results of this section apply to it; for instance, if $A$ is $\boldsymbol\Delta^0_3$ in
$\mathbb R^{\mathbb N}$, then $A\in\mathrm D(\boldsymbol\Pi^0_2)(\mathbb R^{\mathbb N})$, by
{prf:ref}`thm-bdp-restrictions`(3). Avilés, Rosendal, Taylor and Tradacete show
that the coordinate functionals of a filter basis system are continuous if and only if
it has a compatible Borel filter (Theorem 1.18 of {cite}`AvilesRosendalTaylorTradacete2026`),
and relate the complexity of the coefficient image to that of a compatible filter
(Remark 3.2 of {cite}`AvilesRosendalTaylorTradacete2026`). The implication above concerns
$A$ as a subset of $\mathbb R^{\mathbb N}$, not the complexity of $\mathcal F$.
:::

:::{prf:definition} Schauder equivalence relations, Section 5.4 of {cite}`LupiniOperatorImages2026`
:label: def-cc-schauder-relations

For a Schauder basis $(x_n)$ of a Banach space $X$, the equivalence relation
$E(X,(x_n))$ on $\mathbb R^{\mathbb N}$ is $a\mathrel{E(X,(x_n))}b$ if and only if
$a-b\in A_X$ {cite}`Ding2017`. For a Schauder decomposition $(X_n)_{n\in\mathbb N}$ of a
separable Banach space $X$, with partial-sum projections $P_m$, the equivalence
relation $E_{(X_n)}$ on the Polish space $\prod_nX_n$ is $a\mathrel{E_{(X_n)}}b$ if and
only if $\sum_n(a_n-b_n)$ converges in $X$ (Definition 2.2 of {cite}`Ding2017`); a
*successive block sequence* of the decomposition consists of nonzero vectors
$w_j\in\sum_{n\in I_j}X_n$ for successive finite intervals $I_j$ of $\mathbb N$. These
are the *Schauder equivalence relations*; two of them are *compatible* if
some Schauder equivalence relation is Borel reducible to both. For a Banach space $X$,
let $c(X)$ be the space of norm convergent sequences in $X^{\mathbb N}$, and let
$E_{\mathrm{conv}}(X)$ be the coset relation of $c(X)$ on $X^{\mathbb N}$
{cite}`DingZheng2025`.
:::

:::{prf:theorem} Coefficient relations above $E_{c_0}$, Theorem 5.8 of {cite}`LupiniOperatorImages2026`
:label: thm-cc-schauder-c0-criterion

Let $(x_n)$ be a Schauder basis of a Banach space $X$. Then
$E_{c_0}\leq_BE(X,(x_n))$ if and only if $X$ contains a subspace isomorphic to $c_0$.
In that case $(x_n)$ has a block basis equivalent to the unit vector basis of $c_0$.
:::

:::{prf:proof}
Let $P_m$ be the basis projections and $B=\sup_m\|P_m\|$, so that every interval
projection has norm at most $2B$. If $(z_k)$ is a sequence of successive finite blocks
of $(x_n)$, then $\sum_kz_k$ converges if and only if the full series of its
coefficients converges: one direction follows by taking partial sums at the ends of
the blocks; for the other, the convergence of $\sum_kz_k$ gives $\|z_k\|\to0$, and every
partial sum within the $k$th block has norm at most $2B\|z_k\|$.

Suppose that $E_{c_0}\leq_BE(X,(x_n))$, and restrict a reduction to the product of the
finite dyadic grids $F_n=\{j2^{-n}:0\leq j\leq2^n\}$. The restricted relation contains
eventual equality, so (Lemma 4.2 of {cite}`Ding2017`) gives an infinite subsequence
$(n_k)$ and an additive reduction on $\prod_kF_{n_k}$; the coordinates fixed off the
subsequence cancel in differences. With the observation above, this gives successive
finite intervals $I_k$ of coordinates and maps
$h_k\colon F_{n_k}\to\operatorname{span}\{x_i:i\in I_k\}$ such that

$$
 |a_k-b_k|\to0
 \quad\Longleftrightarrow\quad
 \sum_k\bigl(h_k(a_k)-h_k(b_k)\bigr)\text{ converges in }X.
$$ (eq-cc-schauder-additive-blocks)

For $s,t\in F_{n_k}$ put $v_k(s,t)=h_k(s)-h_k(t)$. We claim that there are $\delta>0$
and $k_0$ such that

$$
 \Bigl\|\sum_{k\in F}v_k(s_k,t_k)\Bigr\|\leq1
$$ (eq-cc-schauder-small-increments)

for every finite set $F$ of integers $k\geq k_0$ and all $s_k,t_k\in F_{n_k}$ with
$|s_k-t_k|\leq\delta$. Otherwise there are nonempty finite sets $F_j$, $j\geq1$, with
$\max F_j<\min F_{j+1}$, and pairs with $|s_k-t_k|\leq2^{-j}$ for $k\in F_j$ and
$\|\sum_{k\in F_j}v_k(s_k,t_k)\|>1$. Setting both source sequences equal to $0$ off
$\bigcup_jF_j$, their difference tends to $0$, so the series in
{eq}`eq-cc-schauder-additive-blocks` converges; but its sums over the intervals
$[\min F_j,\max F_j]$ have norm greater than one, as the other blocks in these
intervals vanish, contrary to the Cauchy criterion.

Choose a dyadic partition $0=t_0<t_1<\dots<t_M=1$ of mesh at most $\delta$; after
discarding finitely many indices, its points belong to every $F_{n_k}$. For each $j$,
{eq}`eq-cc-schauder-small-increments` bounds the finite signed sums of the vectors
$v_k(t_j,t_{j-1})$, as exchanging the two entries changes the sign, and convexity gives
the same bound for coefficients in $[-1,1]$. Since
$z_k=v_k(1,0)=\sum_{j=1}^Mv_k(t_j,t_{j-1})$,

$$
 \Bigl\|\sum_ka_kz_k\Bigr\|\leq M\sup_k|a_k|
 \qquad(a\text{ finitely supported}),
$$ (eq-cc-schauder-upper-c0)

while $\sum_kz_k$ diverges, by {eq}`eq-cc-schauder-additive-blocks` applied to the
constant sequences $1$ and $0$. So there are $\varepsilon>0$ and successive finite
intervals $J_j$ of indices with $w_j=\sum_{k\in J_j}z_k$ of norm at least
$\varepsilon$. These are nonzero successive blocks of $(x_n)$, and
{eq}`eq-cc-schauder-upper-c0` and the interval projections give

$$
 \frac{\varepsilon}{2B}\sup_j|a_j|
 \leq\Bigl\|\sum_ja_jw_j\Bigr\|
 \leq M\sup_j|a_j|
 \qquad(a\text{ finitely supported}).
$$ (eq-cc-schauder-c0-estimates)

Thus $(w_j)$ is equivalent to the unit vector basis of $c_0$.

Conversely, let $U\colon c_0\to X$ be an isomorphism onto its range. The vectors $Ue_n$
are weakly null. Choose positive numbers $\varepsilon_j$ with
$\sum_j\varepsilon_j<1/(2\|U^{-1}\|)$, the inverse being taken on $U(c_0)$, and
choose successively a subsequence $(Ue_{n_j})$ and finite blocks $w_j$ of $(x_n)$ with
$\|Ue_{n_j}-w_j\|<\varepsilon_j$: each fixed initial projection of $Ue_n$ tends to $0$,
and the tails of the expansion of each selected vector tend to $0$. By the summable
error bound, $(w_j)$ is equivalent to the unit vector basis of $c_0$. Write
$w_j=\sum_{i\in I_j}b_ix_i$, and define the continuous linear map
$\theta\colon\mathbb R^{\mathbb N}\to\mathbb R^{\mathbb N}$ by $\theta(a)_i=a_jb_i$ for
$i\in I_j$ and $\theta(a)_i=0$ off $\bigcup_jI_j$. The equivalence of $(w_j)$ with the
$c_0$ basis and the observation at the start give $a-b\in c_0$ if and only if
$\theta(a)-\theta(b)\in A_X$, so $\theta$ is a reduction. This implication is also a
case of Theorem 1.1 of {cite}`Ma2017`.
:::

:::{prf:corollary} Schauder decompositions, Corollary 5.9 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-decomposition-c0

For a Schauder decomposition $(X_n)$ of a separable Banach space $X$, the following are
equivalent:

- (i) $E_{c_0}\leq_BE_{(X_n)}$;
- (ii) $(X_n)$ has a successive block sequence equivalent to the unit vector basis
  of $c_0$.

If every $X_n$ is finite-dimensional, they are also equivalent to $X$ containing a
subspace isomorphic to $c_0$. A reduction, when it exists, can be chosen continuous and
linear.
:::

:::{prf:proof}
With $B=\sup_m\|P_m\|$, the interval projections have norm at most $2B$, so convergence
at the ends of successive blocks is equivalent to convergence of the series of the
decomposition, as in the proof of {prf:ref}`thm-cc-schauder-c0-criterion`.
Lemma 4.2 of {cite}`Ding2017` applies to Schauder decompositions, so a reduction of
$E_{c_0}$ gives maps $h_k\colon F_{n_k}\to\sum_{i\in I_k}X_i$ with
{eq}`eq-cc-schauder-additive-blocks`. The proofs of
{eq}`eq-cc-schauder-small-increments` and {eq}`eq-cc-schauder-upper-c0` use only
this equivalence and the linearity of $X$, and grouping the divergent increments gives
vectors $w_j$ with the estimates {eq}`eq-cc-schauder-c0-estimates`, the lower one
by the interval projections of the decomposition. Conversely, write a
$c_0$-equivalent successive block sequence as $w_j=\sum_{i\in I_j}w_{j,i}$ with
$w_{j,i}\in X_i$; the continuous linear map
$\theta\colon\mathbb R^{\mathbb N}\to\prod_iX_i$, with $\theta(a)_i=a_jw_{j,i}$ for
$i\in I_j$ and $0$ off $\bigcup_jI_j$, is a reduction, since $\sum_i\theta(a)_i$
converges if and only if $a\in c_0$. If the $X_n$ are finite-dimensional and
$U\colon c_0\to X$ is an isomorphism onto its range, then $\|P_mUe_j\|\to0$ for each
$m$, as $P_m$ has finite rank and $(Ue_j)$ is weakly null; choosing a subsequence and
ends of blocks successively gives blocks $w_j$ with
$\sum_j\|Ue_{n_j}-w_j\|<1/(2\|U^{-1}\|)$, which are equivalent to the $c_0$ basis.
The converse holds since $c_0$ is spanned by such a block sequence.
:::

The hypothesis of finite dimension cannot be dropped. For $X=c_0\oplus\ell^2$, with
$X_0=c_0$ followed by the one-dimensional coordinate spaces of $\ell^2$, the relation
$E_{(X_n)}$ ignores the coordinate in $X_0$ and is bireducible with the coset relation
of $\ell^2$ on $\mathbb R^{\mathbb N}$; all blocks but the first lie in $\ell^2$, so none
is equivalent to the $c_0$ basis, and $E_{c_0}\not\leq_BE_{(X_n)}$, although $X$
contains $c_0$.

:::{prf:corollary} Compatibility with $E_{c_0}$, Corollary 5.10 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-schauder-c0-compatible

Let $(x_n)$ be a Schauder basis of a Banach space $X$. Then $E(X,(x_n))$ is compatible
with $E_{c_0}$ if and only if $X$ contains a subspace isomorphic to $c_0$. In particular,
if $X$ is hereditarily indecomposable, that is, no infinite-dimensional closed subspace
of $X$ is the direct sum of two infinite-dimensional closed subspaces, then
$E(X,(x_n))$ is not compatible with $E_{c_0}$.
:::

:::{prf:proof}
By Theorem 1.3 of {cite}`Ma2017`, $E_{c_0}$ is minimal among the Schauder equivalence
relations: a Schauder relation Borel reducible to $E_{c_0}$ is bireducible with it. So
$E(X,(x_n))$ and $E_{c_0}$ have a common Schauder lower bound exactly when
$E_{c_0}\leq_BE(X,(x_n))$, and {prf:ref}`thm-cc-schauder-c0-criterion` applies. A
hereditarily indecomposable space contains no copy of $c_0$, which is the direct sum
of its subspaces of even and of odd coordinates.
:::

This answers negatively the case of Question 6.5 of {cite}`Ding2017` in which the
unconditional basis is the unit vector basis of $c_0$; it does not decide the
compatibility of an arbitrary unconditional basis with a basis of a hereditarily
indecomposable space.

:::{prf:corollary} Strictly below the convergence relation, Corollary 5.11 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-schauder-convergence-strict

Let $X\neq\{0\}$ be a Banach space with no subspace isomorphic to $c_0$. For every
Schauder basis $(x_n)$ of $X$, $E(X,(x_n))<_BE_{\mathrm{conv}}(X)$, and the same holds for
$E_{(X_n)}$, for every Schauder decomposition $(X_n)$ of $X$.
:::

:::{prf:proof}
The map sending a coefficient sequence to its sequence of partial sums
$(\sum_{n\leq m}a_nx_n)_m$ is a continuous reduction of $E(X,(x_n))$ to
$E_{\mathrm{conv}}(X)$. For $x\neq0$, the continuous map
$(a_n)\mapsto(a_0x,0,a_1x,0,\dots)$ reduces $E_{c_0}$ to $E_{\mathrm{conv}}(X)$: the
difference of two such interleaved sequences converges exactly when its nonzero terms
tend to $0$. A reduction in the other direction would give
$E_{c_0}\leq_BE(X,(x_n))$, contrary to {prf:ref}`thm-cc-schauder-c0-criterion`. For
a decomposition, use its partial sums and {prf:ref}`cor-cc-decomposition-c0`.
:::

:::{prf:proposition} The parameters with block witnesses are analytic, Proposition 5.12 of {cite}`LupiniOperatorImages2026`
:label: prop-cc-analytic-c0-basis-parameters

Consider the normalised basic sequences $(x_n)$ in $C[0,1]$ as a standard Borel subset
of $C[0,1]^{\mathbb N}$. The set of those $(x_n)$ with
$E_{c_0}\leq_BE(\overline{\operatorname{span}}\{x_n\},(x_n))$ is analytic.
:::

:::{prf:proof}
By {prf:ref}`thm-cc-schauder-c0-criterion`, the condition holds if and only if there
are successive blocks of $(x_n)$ equivalent to the unit vector basis of $c_0$; by a
summable perturbation, their coefficients may be taken rational. Such sequences of
blocks form a standard Borel space of codes. For a fixed code, being successive and
satisfying, for some integer $C\geq1$,

$$
 C^{-1}\max_{j\leq m}|a_j|\leq\Bigl\|\sum_{j\leq m}a_jw_j\Bigr\|\leq C\max_{j\leq m}|a_j|
 \qquad(m\in\mathbb N,\ a_0,\dots,a_m\in\mathbb Q)
$$

is a Borel condition on the basic sequence and the code, and by continuity it extends to
real coefficients. Projecting along the codes and $C$ gives an analytic set.
:::

:::{prf:definition} Point of continuity property, Section 5.4 of {cite}`LupiniOperatorImages2026`
:label: def-cc-pcp

A Banach space has the *point of continuity property* if every nonempty bounded
weakly closed subset $C$ has a point at which the identity map of $C$ from the weak
topology to the norm topology is continuous.
:::

:::{prf:lemma} Completeness from the failure of the point of continuity property, Lemma 5.13 of {cite}`LupiniOperatorImages2026`
:label: lem-cc-schauder-pcp

Let $(x_n)$ be a shrinking Schauder basis of a Banach space $X$ that fails the point of
continuity property. Then $\operatorname{coef}(X,(x_n))$ is $\boldsymbol\Pi^0_3$-complete.
:::

:::{prf:proof}
As the basis is shrinking, $X^*$ is the closed span of the coordinate functionals $x_n^*$.
Give $B_{X^{**}}$ the weak-star topology and identify $X$ with its image in $X^{**}$. The
map $\widetilde C\colon B_{X^{**}}\to\mathbb R^{\mathbb N}$,
$\widetilde C(z)=(z(x_n^*))_n$, is continuous, and

$$
 \widetilde C^{-1}\bigl(\operatorname{coef}(X,(x_n))\bigr)=B_X:
$$ (eq-cc-schauder-bidual-test)

if the coefficient sequence of $z$ belongs to the coefficient space, there is $x\in X$
with the same values on all $x_n^*$, whose span is dense in $X^*$, so $z=x$. Let $P$ be
a $\boldsymbol\Pi^0_3$-complete subset of the Cantor space $K$. By
Theorem 1.27(3) of {cite}`Banakh2000WeakBalls`, as $X$ fails the point of continuity
property, there is a continuous embedding $f\colon K\to B_{X^{**}}$ with
$f^{-1}(B_X)=P$, and by {eq}`eq-cc-schauder-bidual-test`, $\widetilde C\circ f$ reduces $P$
to the coefficient space, which is $\boldsymbol\Pi^0_3$ by {eq}`eq-cc-schauder-cauchy`.
:::

:::{prf:definition} The James tree space $JT_\infty$ and its predual, Section 5.4 of {cite}`LupiniOperatorImages2026`
:label: def-cc-jt-infty

Let $T=\mathbb N^{<\mathbb N}$, ordered by extension $\preceq$, with the empty sequence
as root; a *segment* is an interval of a branch of $T$. For finitely supported
$x\colon T\to\mathbb R$ put

$$
 \|x\|_{JT_\infty}=\sup\Bigl\{\Bigl(\sum_{j=1}^m\Bigl|\sum_{t\in S_j}x(t)\Bigr|^2\Bigr)^{1/2}:
 S_1,\dots,S_m\text{ pairwise disjoint finite segments}\Bigr\}.
$$ (eq-cc-jt-infty-norm)

Let $Z=JT_\infty$ be the completion, $(e_t)_{t\in T}$ its unit vectors, and
$B_\infty$ the closed span of the coordinate functionals $e_t^*$ in $Z^*$. This is the
space of {cite}`GhoussoubMaurey1985,GhoussoubMaureySchachermayer1987`; see also
Section 2.II of {cite}`Banakh2000WeakBalls`.
:::

:::{prf:lemma} The predual of the James tree space, Lemma 5.14 of {cite}`LupiniOperatorImages2026`
:label: lem-cc-jt-infty-predual

The coordinate functionals $(e_t^*)$, suitably enumerated, form a normalised shrinking
Schauder basis of $B_\infty$. The dual of $B_\infty$ is $JT_\infty$, and $B_\infty$
contains no subspace isomorphic to $c_0$ and fails the point of continuity property.
:::

:::{prf:proof}
Code $n\in\mathbb N$ by the binary word $1^n0$ and a finite sequence by the concatenation
of the codes of its terms; this preserves and reflects the order of extension. Extend
functions by zero off the coded nodes of the binary tree. The intersection of a binary
segment with the coded nodes is empty or the image of a segment of $T$, and the binary
hulls of disjoint segments of $T$ are disjoint: if two hulls meet, their first nodes are
comparable, and the later one lies in the earlier segment. So the norms
{eq}`eq-cc-jt-infty-norm` give an isometric embedding of $JT_\infty$ into the binary
James tree space $JT$. The unit vector basis of $JT$ is normalised, monotone and
boundedly complete, and $JT$ contains no copy of $\ell^1$
(Section 3.1 and Theorem 3.7 of {cite}`ArgyrosGonzalezMotakis2026`). Enumerating $T$ in the
order induced by the code, the basis $(e_t)$ of $Z$ is a subsequence of that basis, so it
is normalised, monotone and boundedly complete, and $\ell^1$ does not embed into $Z$.

Let $Y=B_\infty$ and let $P_n$ be the basis projections of $Z$. The restrictions of the
$P_n^*$ to $Y$ converge pointwise to the identity, so $(e_t^*)$ is a basis of $Y$. The
subspace $Y$ norms $Z$: a norm-one functional norming $P_nz$, composed with $P_n$, lies
in $B_Y$ and takes the value $\|P_nz\|$ at $z$. So evaluation embeds $Z$ isometrically
into $Y^*$. If $F\in Y^*$ and $a_n=F(e_n^*)$, then
$f(\sum_{i\leq n}a_ie_i)=F(P_n^*f)$ for $f\in B_{Z^*}$, so these partial sums are bounded
by $\|F\|$; by bounded completeness $z=\sum_ia_ie_i\in Z$, and evaluation at $z$ agrees
with $F$ on the dense span of the $e_i^*$. Thus $Y^*=Z$, the coordinate functionals of
$(e_n^*)$ are the $e_n$, and $(e_n^*)$ is shrinking. If $c_0$ embedded into $Y$,
restriction would give a bounded surjection $Q\colon Z\to\ell^1$; by the open mapping
theorem ({prf:ref}`thm-open-mapping`) there is a bounded sequence $(z_n)$ with
$Qz_n=e_n$, and $a\mapsto\sum_na_nz_n$ would embed $\ell^1$ into $Z$.

Finally, for $t\in T$ put $s_t=\sum_{u\preceq t}e_u^*$ and $S=\{s_t:t\in T\}$. These are
norm-one segment functionals, at mutual distance at least one, as one sees on a unit
vector where their chains differ. For the children $t^\frown n$ of a node $t$,
$s_{t^\frown n}=s_t+e_{t^\frown n}^*\to s_t$ weakly, since for $x\in Y^*=Z$ the
coefficients $x(t^\frown n)$ tend to $0$, the norm {eq}`eq-cc-jt-infty-norm` dominating
the norm of $\ell^2(T)$. So $S$ has no weakly isolated points. It is weakly closed: its
closure in the coordinatewise topology consists of the indicators of finite initial
chains and of infinite branches, and an element of $Y$, a norm limit of finitely
supported functionals, has coordinates in $c_0(T)$, so no branch indicator lies in $Y$.
The bounded weakly closed set $S$ is norm discrete without weakly isolated points, so it
has no point of continuity from the weak to the norm topology.
:::

:::{prf:theorem} Ding's second question, Theorem 5.15 of {cite}`LupiniOperatorImages2026`
:label: thm-cc-ding-ii

Let $(y_n)$ be the shrinking basis of $B_\infty$ of {prf:ref}`lem-cc-jt-infty-predual`.
Then $\operatorname{coef}(B_\infty,(y_n))$ is $\boldsymbol\Pi^0_3$-complete, and
$E_{c_0}\not\leq_BE(B_\infty,(y_n))$. Consequently, Ding's Question 6.3(II)
{cite}`Ding2017` has a negative answer.
:::

:::{prf:proof}
{prf:ref}`lem-cc-jt-infty-predual` and {prf:ref}`lem-cc-schauder-pcp` give the
completeness. As $B_\infty$ contains no copy of $c_0$,
{prf:ref}`thm-cc-schauder-c0-criterion` gives the nonreducibility.
:::

Thus the $\boldsymbol\Pi^0_3$-completeness of a coefficient space does not decide whether
$E_{c_0}$ is Borel reducible to its coset relation. The next proposition restricts the
possible examples.

:::{prf:proposition} Separable bounded partial sums, Proposition 5.16 of {cite}`LupiniOperatorImages2026`
:label: prop-cc-schauder-separable-envelope

For a Schauder basis $(x_n)$ of a Banach space $X$, let

$$
 \widehat A_X=\Bigl\{a\in\mathbb R^{\mathbb N}:\|a\|_{\mathrm{ps}}=
 \sup_m\Bigl\|\sum_{n\leq m}a_nx_n\Bigr\|<\infty\Bigr\}.
$$

If $\widehat A_X$ is separable for the norm $\|\cdot\|_{\mathrm{ps}}$, then
$A_X\in\mathrm D(\boldsymbol\Pi^0_2)(\mathbb R^{\mathbb N})$. This holds for every Schauder
basis of a Banach space with separable bidual.
:::

:::{prf:proof}
The space $\widehat A_X$ is a Banach space, and $A_X$ is a closed subspace of it by the
Cauchy criterion. The closed balls of $\widehat A_X$ are closed in
$\mathbb R^{\mathbb N}$, being defined by conditions on finite partial sums, so
$\widehat A_X\in\boldsymbol\Sigma^0_2(\mathbb R^{\mathbb N})$. If $\widehat A_X$ is
separable, the open set $\widehat A_X\setminus A_X$ is a countable union of closed balls
contained in it, hence is in $\boldsymbol\Sigma^0_2(\mathbb R^{\mathbb N})$ too, and
$A_X=\widehat A_X\setminus(\widehat A_X\setminus A_X)$ is in
$\mathrm D(\boldsymbol\Pi^0_2)(\mathbb R^{\mathbb N})$. For the last assertion, let $W$ be the
closed span of the $x_n^*$ in $X^*$. A bounded sequence of partial sums defines a
functional on $W$ by taking limits, which exist by approximation with finite
combinations of the $x_n^*$; conversely, for $F\in W^*$ and $a_n=F(x_n^*)$, the identity
$f(\sum_{i\leq n}a_ix_i)=F(P_n^*f)$ for $f\in X^*$ gives
$\|a\|_{\mathrm{ps}}\leq(\sup_n\|P_n\|)\|F\|$. So $\widehat A_X\cong W^*$. Restriction maps
$X^{**}$ onto $W^*$ by the Hahn–Banach theorem, so if $X^{**}$ is separable, so is
$\widehat A_X$.
:::

In particular, no Schauder basis of James space has a $\boldsymbol\Pi^0_3$-complete
coefficient space, while for the basis of {prf:ref}`thm-cc-ding-ii` the space
$\widehat A_{B_\infty}$ is not separable.

(sec-cc-adjoint-profiles)=
## Adjoint ranges with prescribed derived sets

By {prf:ref}`thm-cc-oi-saint-raymond`, the Borel class of the range of an injective
operator $T\colon E\to F$ is read off the weak-star derived sets of the range
$T^*(F^*)$ of its adjoint ({prf:ref}`def-wsd-derived-sets`). The results below
realise prescribed derived sets by adjoint ranges of nuclear operators on a fixed
domain into a prescribed target. Jiménez-Sevilla and Lajara proved a nuclear
realisation theorem for real separable Banach spaces, with the simultaneous avoidance
of given operator ranges (Theorem 3.1 of {cite}`JimenezSevillaLajara2023`); the elementary
construction below gives its realisation part over $\mathbb R$ and $\mathbb C$. A linear
subspace of $E^*$ is *total* if it separates the points of $E$.

:::{prf:lemma} A separable subspace with the same derived sets, Lemma 7.18 of {cite}`LupiniOperatorImages2026`
:label: lem-cc-separable-dual-model

Let $E$ be a separable Banach space and $Z\subseteq E^*$ a norm-closed total linear
subspace. There is a norm-closed separable total linear subspace $Z_0\subseteq Z$ with
$(Z_0)_{(\gamma)}=Z_{(\gamma)}$ for every ordinal $\gamma\geq1$.
:::

:::{prf:proof}
For $m\geq1$ choose a countable weak-star dense subset $D_m$ of $Z\cap mB_{E^*}$, which
exists as the weak-star topology of $mB_{E^*}$ is compact metrizable, and let $Z_0$ be
the norm closure of the span of $\bigcup_mD_m$. Then $Z_0\subseteq Z$ is norm separable,
and $\overline{Z\cap mB_{E^*}}^{\,w^*}=\overline{D_m}^{\,w^*}\subseteq
\overline{Z_0\cap mB_{E^*}}^{\,w^*}$, so $Z_{(1)}\subseteq(Z_0)_{(1)}$; the reverse
inclusion holds as $Z_0\subseteq Z$. Induction gives equality at later successors, and
at limits the derived sets are unions of the equal earlier ones. As $Z$ is total and
$Z\subseteq(Z_0)_{(1)}\subseteq\overline{Z_0}^{\,w^*}$, so is $Z_0$.
:::

:::{prf:proposition} Nuclear realisation of derived sets, Proposition 7.19 of {cite}`LupiniOperatorImages2026`
:label: prop-cc-profile

Let $E$ and $F$ be infinite-dimensional separable Banach spaces over $\mathbb R$ or
$\mathbb C$, $Z\subseteq E^*$ a norm-closed separable total linear subspace, and
$\varepsilon_n\downarrow0$ positive numbers. There is an injective operator
$T\colon E\to F$ with dense range, $r$-nuclear for every $0<r\leq1$, with
$a_n(T)\leq\varepsilon_n$ for every $n$, such that

$$
 T^*(F^*)\subseteq Z,\qquad\overline{T^*(F^*)}=Z,\qquad
 (T^*(F^*))_{(\gamma)}=Z_{(\gamma)}\quad(0<\gamma<\omega_1).
$$

If $F=E$, one can also require $T^*(Z)\subseteq Z$ and $\overline{T^*(Z)}=Z$.
:::

:::{prf:proof}
Choose a biorthogonal system $(x_n,z_n)_{n\geq1}$ in $E\times Z$ with dense spans in $E$
and in $Z$, by running alternately through dense sequences of $E$ and $Z$: given finitely
many pairs, a vector outside the span of their vectors has a nonzero residual after
subtracting its biorthogonal projection, totality gives a functional of $Z$ that detects
it, and subtracting the projection of that functional onto the existing ones and
normalising adds a pair; dually, a functional outside the span of the existing ones has
a nonzero residual vanishing on their vectors, which is nonzero on the common kernel of
the existing functionals, and a vector of that kernel adds a pair. Choose a biorthogonal
system $(y_n,y_n^*)$ in $F\times F^*$ with dense span of the $y_n$, and positive numbers
$a_n$ with $a_n\|y_n\|\|z_n\|\leq2^{-n}\min\{2^{-n^2},\varepsilon_n\}$, and put
$Tx=\sum_na_nz_n(x)y_n$. The $r$th powers of these bounds are summable for every
$r>0$, and the truncation of the series before its $n$th term has rank less than $n$ and
error at most $\sum_{k\geq n}2^{-k}\varepsilon_k\leq\varepsilon_n$. As $Tx_n=a_ny_n$ and
$T^*y_n^*=a_nz_n$, $T$ has dense range, $M=T^*(F^*)$ is contained in $Z$, since
$T^*f=\sum_na_nf(y_n)z_n$, and is dense in $Z$. If $Tx=0$, every functional of $M$, hence
of $Z$, vanishes at $x$, so $x=0$. For $F=E$ take $y_n=x_n$ and $y_n^*=z_n$; then
$T^*z_n=a_nz_n$. Finally, a bounded weak-star convergent sequence in $Z$ is approximated
termwise in norm by a bounded sequence of $M$ with errors tending to $0$, so
$M_{(1)}=Z_{(1)}$, and induction gives equality at every positive stage.
:::

A linear subspace $M\subseteq E^*$ is *nowhere norming* if there are no
infinite-dimensional subspace $L\subseteq E$ and $c>0$ with
$\sup\{|f(x)|:f\in M,\ \|f\|\leq1\}\geq c\|x\|$ for all $x\in L$
(Section 7.2 of {cite}`LupiniOperatorImages2026`).

:::{prf:corollary} Nuclear realisations with nowhere norming derived sets, Corollary 7.20 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-nowhere-norming-realization

Let $E$ be a separable real Banach space admitting a surjective strictly singular
operator onto a nonquasireflexive Banach space. For every countable ordinal $\alpha$,
every infinite-dimensional separable real Banach space $F$ and every positive
$\varepsilon_n\downarrow0$, there is an injective operator $T\colon E\to F$ with dense
range, $r$-nuclear for every $0<r\leq1$, with $a_n(T)\leq\varepsilon_n$, such that
$(T^*F^*)_{(\alpha+1)}=E^*$ and $(T^*F^*)_{(\beta)}$ is nowhere norming for
$0<\beta<\alpha$.
:::

:::{prf:proof}
By the main theorem of {cite}`Ostrovskii1993`, there is a linear subspace
$M\subseteq E^*$ with $M_{(\alpha+1)}=E^*$ and $M_{(\beta)}$ nowhere norming for
$\beta<\alpha$; it is total, since a vector annihilated by $M$ is annihilated by its
derived sets. Its norm closure $Z$ has the same positive derived sets, by termwise
approximation of bounded weak-star convergent sequences. {prf:ref}`lem-cc-separable-dual-model`
gives a separable norm-closed total $Z_0\subseteq Z$ with the same positive derived
sets, and {prf:ref}`prop-cc-profile` applied to $Z_0$ and $F$ gives $T$.
:::

:::{prf:corollary} Powers and holomorphic functions of a realisation, Corollary 7.21 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-powers-profile

In {prf:ref}`prop-cc-profile` with $F=E$, choose the coefficients $a_n$ strictly
decreasing to $0$. Then each power $T^k$, $k\geq1$, is injective with dense range, and
$\overline{(T^k)^*(E^*)}=Z$ and $((T^k)^*(E^*))_{(\gamma)}=Z_{(\gamma)}$ for
$0<\gamma<\omega_1$; so all these powers have ranges of the same Solecki rank, and
inverses of the same least Borel class. Over $\mathbb C$ the same holds for $f(T)$
whenever $f$ is holomorphic on a neighbourhood of the spectrum of $T$, $f(0)=0$ and
$f(a_n)\neq0$ for every $n$. These operators are $r$-nuclear for every $0<r\leq1$.
:::

:::{prf:proof}
In the proof of {prf:ref}`prop-cc-profile`, $Tx_n=a_nx_n$ and $T^*z_n=a_nz_n$, so
the range of $(T^k)^*$ lies in $Z$ and contains every $z_n$, and $T^k$ is injective with
dense range; density in $Z$ gives the derived sets as in that proposition. Over
$\mathbb C$, the spectrum of $T$ is $\{0\}\cup\{a_n:n\geq1\}$: a nonzero spectral value of
the compact operator $T$ is an eigenvalue, and if $Tx=bx$ with $x\neq0$, totality gives
$z_n(x)\neq0$ for some $n$, whence $b=a_n$; the eigenvectors give the converse, and $0$ is
in the spectrum as $E$ is infinite-dimensional. Writing $f(t)=tg(t)$, the holomorphic
functional calculus gives $f(T)=Tg(T)$, $f(T)x_n=f(a_n)x_n$ and
$f(T)^*z_n=f(a_n)z_n$, and the same argument applies. The equality of the Solecki ranks
and of the inverse classes follows from {prf:ref}`thm-cc-oi-saint-raymond` and
{prf:ref}`cor-cc-oi-solecki-models`; composing an $r$-nuclear operator with a
bounded one preserves $r$-nuclearity.
:::

For real spaces the functional calculus applies to the functions holomorphic on a
conjugation-invariant neighbourhood of the spectrum of the complexification with
$f(\bar z)=\overline{f(z)}$. These corollaries preserve the ranks and the inverse classes;
they do not assert that the ranges have the same complexity class.

:::{prf:corollary} Simultaneous avoidance of the range and of the adjoint range, Corollary 7.22 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-simultaneous-avoidance

Let $E$ be an infinite-dimensional separable real Banach space and $T\colon E\to E$ an
operator with proper dense range. There is a closed infinite-dimensional subspace
$W\subseteq E$ with $W\cap T(E)=\{0\}$, $W^\perp\cap T^*(E^*)=\{0\}$ and
$\overline{T(W)}=E$.
:::

:::{prf:proof}
Corollary 4.11 and its proof of {cite}`JimenezSevillaLajaraRuizRisueno2026b`, applied to
the range $T(E)$, gives a closed subspace $W$ with $W\cap T(E)=\{0\}$ and $T(W)$ dense in
$E$. Then $W$ is infinite-dimensional, and if $T^*f$ vanishes on $W$, then $f$ vanishes on
the dense subspace $T(W)$, so $f=0$.
:::

:::{prf:corollary} Inverse classes on fixed domains, Corollary 7.23 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-nuclear-successor-ranks

Let $E$ and $F$ be infinite-dimensional separable Banach spaces over $\mathbb R$ or
$\mathbb C$. The Solecki ranks of the ranges $T(E)$ in $F$ of the injective nuclear
operators $T\colon E\to F$ with dense range, equivalently the least Borel classes of
the inverses $T^{-1}\colon T(E)\to E$, are exactly $1$ if $E$ is quasireflexive, and
exactly the countable ordinals $\alpha+1$ if $E$ is not. For the rank $\alpha+1$, the range
$N=T(E)$ satisfies
$N\in\boldsymbol\Pi^0_{1+\alpha+2}(F)\setminus\boldsymbol\Pi^0_{1+\alpha+1}(F)$. In
particular, every countable successor rank is realised on the single domain $c_0$, in
every such $F$.
:::

:::{prf:proof}
Let $E$ be nonquasireflexive and $\alpha\geq1$. The theorem on total subspaces
(Theorem 2.3 of {cite}`Ostrovskii2001`), which goes back to {cite}`Ostrovskii1987`, gives a
total linear subspace $A\subseteq E^*$ with $A_{(\alpha)}\neq E^*=A_{(\alpha+1)}$, over
either field (see also Proposition 4.1 of {cite}`GarciaKalendaMaestre2010`). Its norm
closure has the same positive derived sets, by termwise approximation;
{prf:ref}`lem-cc-separable-dual-model` and {prf:ref}`prop-cc-profile` give an
injective nuclear operator $T\colon E\to F$ with dense range and
$(T^*F^*)_{(\alpha)}\neq E^*=(T^*F^*)_{(\alpha+1)}$, and
{prf:ref}`thm-cc-oi-saint-raymond` with {prf:ref}`cor-cc-oi-solecki-models`
give the rank, the inverse class and the classes of the range. For rank $1$, on any
$E$, apply {prf:ref}`lem-cc-separable-dual-model` to $Z=E^*$ and
{prf:ref}`prop-cc-profile` to the resulting $Z_0$, with $(Z_0)_{(1)}=E^*$: the
adjoint range $M$ satisfies $M_{(1)}=E^*$ and $M\neq E^*$, as the compact operator $T^*$
cannot map onto the infinite-dimensional space $E^*$. Conversely, $M=T^*F^*$ is total for
every injective $T$; a total subspace of the dual of a quasireflexive space has first
derived set equal to the dual (Theorem 2.3(2) of {cite}`Ostrovskii2001`), the order of a total
subspace of the dual of a separable Banach space is never a nonzero limit ordinal
(Remark 2.4(b) of {cite}`Ostrovskii2001`), and order $0$ is excluded by the compactness of
$T^*$. With {prf:ref}`thm-cc-oi-saint-raymond`, these facts give the list.
:::

:::{prf:corollary} Proper norm-dense limit stages on fixed domains, Corollary 7.24 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-nuclear-c0-limit

Let $E$ be a separable Banach space containing a closed nonquasireflexive subspace with
separable dual, or a closed subspace isomorphic to $(\bigoplus_n\ell^1)_{\ell^2}$. For
every nonzero countable limit ordinal $\lambda$ and every infinite-dimensional separable
Banach space $F$ there is an injective nuclear operator $T\colon E\to F$ with dense range
such that $M=T^*(F^*)$ satisfies

$$
 M_{(\lambda)}\subsetneq E^*,\qquad\overline{M_{(\lambda)}}=E^*,\qquad M_{(\lambda+1)}=E^*.
$$

Its range $N$ has Solecki rank $\lambda+1$ in $F$, the least Borel class of $T^{-1}$ is
$\lambda+1$, and $N\in\boldsymbol\Pi^0_{\lambda+2}(F)\setminus\boldsymbol\Pi^0_{\lambda+1}(F)$.
One may take $F=E$.
:::

:::{prf:proof}
{prf:ref}`cor-wsd-silber-limit` or {prf:ref}`cor-wsd-silber-hilbert-sum` gives
a norm-closed total subspace of $E^*$ with these derived sets;
{prf:ref}`lem-cc-separable-dual-model` replaces it by a separable one with the same
positive derived sets, and {prf:ref}`prop-cc-profile` realises it. As the
$\lambda$th derived set is proper, the first full one is the $(\lambda+1)$th, and
{prf:ref}`thm-cc-oi-saint-raymond` with {prf:ref}`cor-cc-oi-solecki-models`
gives the assertions on the range and the inverse, with $1+\lambda=\lambda$.
:::

These corollaries determine ranks and multiplicative bounds, not the complexity class
within {prf:ref}`thm-cc-solecki-rank-classes`(2).

The derived sets can also be realised by integral operators with entire kernels on a
fixed function space. Let $I_n=(2^{-n},2^{-n+1}]$ for $n\geq1$, and let $F_0$ be the space
of the functions $\sum_nx_n\mathbf1_{I_n}$ with $(x_n)\in c_0$, with the supremum norm, a
subspace of $L^\infty[0,1]$ isometric to $c_0$. The construction rests on Ostrovskii's
method of polynomial moments and small perturbations (Theorem 1 of {cite}`Ostrovskii1994`),
Proposition 3.6 of {cite}`Ostrovskii2001`.

:::{prf:proposition} Derived sets realised by an entire kernel, Proposition 7.25 of {cite}`LupiniOperatorImages2026`
:label: prop-cc-entire-kernel-profile

For every norm-closed total linear subspace $Z\subseteq F_0^*$ there are an automorphism
$A$ of $F_0$ and an entire function $K\colon\mathbb C^2\to\mathbb C$ such that
$Tf(t)=\int_0^1K(s,t)f(s)\,ds$ defines an injective nuclear operator
$T\colon F_0\to L^2[0,1]$ with dense range, with

$$
 \overline{T^*(L^2[0,1]^*)}=A^*Z,\qquad
 (T^*(L^2[0,1]^*))_{(\gamma)}=A^*(Z_{(\gamma)})\quad(\gamma>0).
$$

Over $\mathbb R$ the kernel can be chosen real on $[0,1]^2$. The operator can be chosen
$r$-nuclear for every $0<r\leq1$, with approximation numbers below any prescribed
positive sequence decreasing to $0$.
:::

:::{prf:proof}
A polynomial moment $u_p(f)=\int_0^1p(s)f(s)\,ds$ corresponds, under $F_0^*=\ell^1$, to
$(\int_{I_n}p)_n$, and these functionals have dense span in $F_0^*$: approximating
$|I_j|^{-1}\mathbf1_{I_j}$ in $L^1[0,1]$ by polynomials and using
$\sum_n|\int_{I_n}(p-h)|\leq\|p-h\|_{L^1}$ approximates the $j$th unit vector of
$\ell^1$. Choose a biorthogonal system $(x_n,z_n)$ in $F_0\times Z$ with dense spans, as
in the proof of {prf:ref}`prop-cc-profile`, and polynomial moments $u_n=u_{p_n}$
with $\sum_n\|x_n\|\|u_n-z_n\|<1$. Then $A=I+\sum_nx_n\otimes(u_n-z_n)$ is invertible,
$A^*z_n=u_n$, $(A^{-1}x_n,u_n)$ is biorthogonal, and the closed span of the $u_n$ is
$A^*Z$. Let $(q_n)$ be an orthonormal sequence of real polynomials with dense span in
$L^2[0,1]$, and choose $a_n>0$ so small that $K(s,t)=\sum_na_np_n(s)q_n(t)$ converges
uniformly on compact subsets of $\mathbb C^2$ and $a_n\|u_n\|\leq2^{-n^2}$, and so that the
tails of $\sum_na_n\|u_n\|$ obey the prescribed bounds. Integrating termwise,
$Tf=\sum_na_nu_n(f)q_n$, which is an $r$-nuclear representation. As
$T(A^{-1}x_n)=a_nq_n$, the range is dense; the coordinate functionals of the $q_n$
recover the $a_nu_n$, so totality gives injectivity and the closure of the adjoint range
is $A^*Z$. Density in $A^*Z$ gives the derived sets as in
{prf:ref}`prop-cc-profile`, and as $A^*$ is a weak-star homeomorphism they are the
$A^*(Z_{(\gamma)})$. Over $\mathbb R$ all choices can be real.
:::

:::{prf:corollary} Entire kernels on one function space, Corollary 7.26 of {cite}`LupiniOperatorImages2026`
:label: cor-cc-entire-kernel-orders

On the space $F_0$, integral operators with entire kernels and dense range in $L^2[0,1]$
realise every countable successor ordinal as the least Borel class of the inverse, and,
at every nonzero countable limit ordinal $\lambda$, a proper norm-dense $\lambda$th
derived set of the adjoint range.
:::

:::{prf:proof}
For successor classes, transport to $F_0\cong c_0$ the total subspaces in the proof of
{prf:ref}`cor-cc-nuclear-successor-ranks`, and apply
{prf:ref}`prop-cc-entire-kernel-profile`; {prf:ref}`thm-cc-oi-saint-raymond`
gives the inverse classes. For limits, use the total subspace of
{prf:ref}`cor-wsd-silber-limit` for $c_0$.
:::

The norm of the function space matters. On
$F_1=\{\sum_nx_n\mathbf1_{I_n}:x\in\ell^1\}$ with the norm of $\ell^1$, the columns
$y_n=T\mathbf1_{I_n}$ of an integral operator with a continuous kernel into $C[0,1]$ or
$L^2[0,1]$ satisfy $\|y_n\|\leq|I_n|\sup|K|\to0$, so $x\mapsto\sum_nx_ny_n$ is norm
continuous on the unit ball of $\ell^1$ with its weak-star topology as the dual of
$c_0$; the images of balls are compact and the range is $\boldsymbol\Sigma^0_2$. Thus
{prf:ref}`thm-toi-all-additive-universal` has no analogue with continuous kernels on
this copy of $\ell^1$.
