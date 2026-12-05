(sec-proofs-operator-ranges)=
# Proofs: operator ranges of successor additive and limit-successor difference classes

This section continues [](#sec-proofs-polish-subgroups). It
reproduces Sections 12 and 13 of the paper {cite}`LupiniPolishSubgroupsArXiv2026`,
in its second arXiv version, with the conventions described there.
The last subsection derives the statements of
[](#sec-polish-subgroups)–[](#sec-operator-ranges) from those of the paper.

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
(Subsection [](#sec-cc-classical-inputs)), we identify the successor
canonical models with quotient-norm completions, which gives control
of their biduals (Subsection [](#sec-cc-additive-quotient)), compute the
images of closed bounded sets, extend a multiplicative operator range
to an additive one, and construct the initial operators.

:::{prf:theorem}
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

:::{prf:remark}
:label: rem-cc-operator-images-additive

The classification of operator images in the additive Borel classes is
developed systematically in {cite}`LupiniOperatorImages2026`, which takes the construction of
this section as one of its inputs.
:::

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

:::{prf:lemma}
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

:::{prf:lemma}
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

:::{prf:corollary}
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

:::{prf:lemma}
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

:::{prf:lemma}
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

:::{prf:proposition}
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
the starting hypothesis.
:::

### Constructing the input operators

To apply the extension, we need compact injective operators of
prescribed multiplicative rank whose domains have separable fourth
dual. We obtain them from weak-star derived subspaces of $\ell_2(J)^*$.

:::{prf:lemma}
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

This is a variant of the compact-range construction in
Theorem 2.6 of {cite}`BDP2000`; we include the dual estimates needed here.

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

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-additive-ranges`.* Put $\eta=\lambda+(n-1)$, so $\alpha=\eta+1$ and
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

:::{prf:corollary} A successor additive example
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
   (Theorem 1.10(2) of {cite}`BDP2000`) at a double successor index when only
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

:::

(sec-cc-banach-realizations)=
## Limit-successor difference classes and the complete Banach list

This section completes the Banach list of
{prf:ref}`thm-cc-classification-banach`. Its main result,
{prf:ref}`thm-cc-limit-difference`, constructs for every positive
countable limit $\lambda$ a compact injective operator whose range has
complexity class $D(\boldsymbol\Pi^0_{\lambda+1})$; this answers
(Question 2.11 of {cite}`BDP2000`). The idea is to assemble, in an $\ell_1$
sum, operators whose Solecki ranks are cofinal in $\lambda$, and to cut
the resulting range by one hyperplane. The hyperplane does not change
the Solecki stages up to stage $\lambda$ ({prf:ref}`lem-cc-limit-towers`), but
makes the range a relative difference set that is not relatively
$\boldsymbol\Sigma^0_2$ in the $\lambda$-th stage
({prf:ref}`prop-cc-limit-terminal`). Subsection [](#sec-cc-limit-gauges)
records the successor gauges and the closed-ball test for relative
$\boldsymbol\Sigma^0_2$ membership; Subsections [](#sec-cc-limit-assembly)
to [](#sec-cc-limit-terminal) carry out the construction; and
Subsection [](#sec-cc-consequences) combines it with the classical
realisations and transfers all classes of the Banach list into an
arbitrary separable infinite-dimensional Banach target.

We work over $\mathbb R$. From Subsection [](#sec-cc-limit-assembly) on, $G$ is
the separable Hilbert space and $A$ the Banach subspace of $G$ defined
in {eq}`eq-cc-limit-assembly`, and $H_\gamma=s_\gamma^A(G)$ denotes the
Solecki subspaces of $A$ with their canonical topologies.

:::{prf:theorem}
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

The final implication is {prf:ref}`thm-cc-complexity`(2b), with $n=1$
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

:::{prf:lemma} Successor gauges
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

:::{prf:lemma} Closed-ball test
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

:::{prf:lemma} Small vectors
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

:::{prf:lemma} Equality of the towers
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

:::{prf:proposition}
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

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-limit-difference`.* By {prf:ref}`lem-cc-limit-towers`, $s_\lambda^N(G)=H_\lambda$, and
$H_\lambda\ne N$ by {prf:ref}`prop-cc-limit-terminal`, which also
gives $N\in D(\boldsymbol\Pi^0_2)(H_\lambda)\subseteq\boldsymbol\Pi^0_3(H_\lambda)$.
By {prf:ref}`thm-cc-characterize-solecki` applied inside $H_\lambda$ and the successor recursion,
$s_{\lambda+1}^N(G)=s_1^N(H_\lambda)=N$. No earlier stage can equal $N$, since
then all subsequent stages would equal $N$. Hence the rank is exactly
$\lambda+1$. {prf:ref}`thm-cc-complexity`(2b) shows that the complexity
class of $N$ in $G$ is $D(\boldsymbol\Pi^0_{\lambda+1})$.
Identify the separable infinite-dimensional Hilbert space $G$ with $\ell_2$.
:::

(sec-cc-consequences)=
### Consequences and scope

We combine these constructions with the classical realisations to
obtain every class in the Banach list. A subsequent transfer argument
places them in any prescribed separable infinite-dimensional Banach target.
The multiplicative classes are realised by Saint Raymond's operators,
whose compactness we verify first.

:::{prf:lemma}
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

:::{prf:corollary}
:label: cor-cc-banach-realizations

For every $\xi\in\mathcal I_{\mathrm B}$ there are separable
Banach spaces $X,Y$ and a compact injective operator $T:X\to Y$
with proper range and $\ell_{\boldsymbol\Delta}(T(X);Y)=\xi$. Thus every index
in the Banach classification of
{prf:ref}`thm-cc-classification-banach` has a compact realisation.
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
Subsection [](#sec-cc-classical-inputs).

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

:::{prf:corollary} Every infinite-dimensional Banach target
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
Subsection [](#sec-cc-classical-inputs). The question itself permits
a Fréchet domain; {prf:ref}`thm-cc-complexity-frechetable`
already answers it in that generality. The present construction
provides a Banach domain and a compact operator.
The realisations in $c_0(\mathbb N;Z)$, for every nontrivial separable Banach
space $Z$, are obtained from {prf:ref}`cor-cc-banach-fixed-target`.
The remaining questions of {cite}`BDP2000` on the Borel and topological
classification of operator images are treated in {cite}`LupiniOperatorImages2026`.

(sec-cc-final-proofs)=
### Completion of the classification theorems

We finish by combining the upper restrictions with the realisation
theorems to prove the four classifications stated in the Introduction.

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-classification`.* Translate between indices and their exact pointclasses using
[the table of fractional indices](#tab-fractional-classes).
For a nonopen Polish subgroup, {prf:ref}`thm-cc-complexity`,
together with the discussion following it when $\rho-1$ is a
successor, gives Items (1) and (2) of
{prf:ref}`thm-cc-classification`. By these items the complexity
class of a nonopen Polish subgroup determines its Solecki rank, so for
the converse it suffices to realise each class. The abelian
constructions of {prf:ref}`thm-cc-complexityp`, with a countable
discrete abelian base replaced first by its countable power, realise
every index in $\mathcal I_{\mathbb Z}$ in $\mathbb Z^{\mathbb N}$.
Closed nonopen subgroups give the first closed level.
{prf:ref}`thm-cc-additive-ranges` supplies every remaining successor
additive class in a Hilbert target. This proves {prf:ref}`thm-cc-classification`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-classification-nonarchimedean`.* The non-Archimedean conclusion of {prf:ref}`thm-cc-complexity`
excludes the additional additive classes and the first difference
class after each limit. The non-Archimedean construction in
{prf:ref}`thm-cc-complexitynap`, again with base $\mathbb Z$,
realises every remaining class. This proves
{prf:ref}`thm-cc-classification-nonarchimedean`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-classification-frechet`.* A proper range of a linear map between separable Fréchet spaces
is a nonopen Polish subgroup. Thus the general upper list
applies. {prf:ref}`thm-cc-complexity-frechetable` realises
every index in $\mathcal I_{\mathbb Z}$ by linear maps; {prf:ref}`thm-cc-additive-ranges`
realises every additional class by maps between separable Banach
spaces, hence also between separable Fréchet spaces.
This proves {prf:ref}`thm-cc-classification-frechet`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-classification-banach` and {prf:ref}`thm-cc-complexity-banachable`.* For a Banach subspace, the general upper list applies, and
{prf:ref}`cor-cc-banachable-limit-collapse` excludes the exact
classes $\boldsymbol\Pi^0_\lambda$ at positive limits $\lambda$.
The classes left are precisely the Banach list.
{prf:ref}`cor-cc-banach-realizations` realises every one by a
compact injective operator between separable Banach spaces.
{prf:ref}`cor-cc-banach-fixed-target` places them in every
prescribed separable infinite-dimensional Banach target, in
particular in $c_0(\mathbb N;Z)$ for any nontrivial separable
Banach space $Z$. These results prove
{prf:ref}`thm-cc-classification-banach`
and {prf:ref}`thm-cc-complexity-banachable`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-complexity-banachable`.* This is proved together with {prf:ref}`thm-cc-classification-banach`
in the preceding proof.
:::

(sec-cc-encyclopaedia-proofs)=
## Proofs of the statements on Polish subgroups and operator ranges

This subsection derives the statements of
[](#sec-polish-subgroups)–[](#sec-operator-ranges) from those of
the paper.

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-potential-coset`.* The equivalence is {prf:ref}`thm-cc-polishable-complexity`(3), and its case
$\Gamma=\boldsymbol{\Pi}^0_1$ is the assertion on closed subgroups. For
arbitrary Borel subgroups it is {prf:ref}`prop-cc-criterion`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-solecki-minimality`.* This is {prf:ref}`thm-cc-characterize-solecki`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-hkl-nonarchimedean`.* This is {prf:ref}`prop-cc-hkl2`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-polish-subgroup-classification`.* This is the formulation of {prf:ref}`thm-cc-classification` through the
Borel index, stated after it in Subsection [](#sec-cc-main-results). The
indices displayed in {prf:ref}`thm-cc-complexity` lie in
$\omega_1^{\boldsymbol\Delta}$, and the table of fractional indices gives the
complexity class at each of them. The converse assertions are proved together
with {prf:ref}`thm-cc-classification`, from
{prf:ref}`thm-cc-complexityp` and {prf:ref}`thm-cc-additive-ranges`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-solecki-rank-classes`.* Read {prf:ref}`thm-cc-complexity` through the table of fractional indices,
with $\alpha=\rho$ and $\delta=\rho-1$, so that $1+\delta+1=1+\rho$ and, when
$n=1$, $1+\lambda+1=1+\rho$. In case (1) the class is
$\boldsymbol{\Pi}^0_{1+\lambda}=\boldsymbol{\Pi}^0_{1+\rho}$, and in
case (2a) it is $\boldsymbol{\Pi}^0_{1+\rho+1}$. In case (2b) the index is
$\lambda+1/2+\varepsilon$ or $\delta+1/2$, and the class is
$D(\boldsymbol{\Pi}^0_{1+\rho})$. In case (2c), and in the first alternative
of case (2d), the index is $\lambda+1/2$ or $\delta+1/2-\varepsilon$, and the
class is $\boldsymbol{\Sigma}^0_{1+\rho}$; in the second alternative of
case (2d) it is $D(\boldsymbol{\Pi}^0_{1+\rho})$. The last assertion is the
final sentence of {prf:ref}`thm-cc-complexity`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-classifiable-classes`.* This is {prf:ref}`thm-cc-countable-structures`; for non-Archimedean $H$ it
is also {prf:ref}`thm-cc-classification-nonarchimedean`.
:::

:::{prf:proof}

*Proof of {prf:ref}`prop-cc-delta03`.* The first assertion is the last part of {prf:ref}`prop-cc-pi3-local`,
and the example is {prf:ref}`cor-cc-additive-counterexample`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-coset-injections`.* These are {prf:ref}`cor-cc-coset-bijection`
and {prf:ref}`cor-cc-solecki-rank-borel`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-saint-raymond`.* The rank is that of {prf:ref}`def-cc-degree`, and the equality is
{prf:ref}`thm-cc-saint-raymond-rank`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-powers`.* These are {prf:ref}`thm-cc-main` and {prf:ref}`thm-cc-nonarch-cli-realization`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-frechet-classification`.* These are {prf:ref}`thm-cc-classification-frechet`
and {prf:ref}`thm-cc-characterize-solecki-frechet`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-banach-classification`.* These are {prf:ref}`thm-cc-classification-banach` and
{prf:ref}`cor-cc-banach-fixed-target`.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-successor-additive`.* This is {prf:ref}`thm-cc-additive-ranges`, with $\alpha=\lambda+n$.
:::

:::{prf:proof}

*Proof of {prf:ref}`thm-cc-bdp-question`.* {prf:ref}`thm-cc-limit-difference` gives a range $N$ of Solecki rank
$\lambda+1$ with $\ell_{\boldsymbol\Delta}(N;\ell_2)=\lambda+1/2+\varepsilon$.
Thus $N$ belongs to
$\Gamma_{\lambda+1/2+\varepsilon}=D(\boldsymbol{\Pi}^0_{\lambda+1})$ and not
to $\Gamma_{\lambda+1/2}=\boldsymbol{\Sigma}^0_{\lambda+1}$. If $N$ were
$\boldsymbol{\Pi}^0_{\lambda+1}$, it would be $\boldsymbol{\Pi}^0_\lambda$ by
{prf:ref}`thm-farah-solecki`, and its Borel class would be at most
$\lambda$.
:::

:::{prf:proof}

*Proof of {prf:ref}`cor-cc-coefficient-spaces`.* The coefficient space is a Banach subspace, and hence a Polish subgroup, of
$\mathbb{R}^{\mathbb{N}}$. If it is $\boldsymbol{\Delta}^0_3$,
{prf:ref}`prop-cc-pi3-local` puts it in
$D(\boldsymbol{\Pi}^0_2)$. The classes $D(\boldsymbol{\Pi}^0_2)$ and
$D(\boldsymbol{\Sigma}^0_2)$ coincide, since both consist of the intersections
of an $F_\sigma$ set and a $G_\delta$ set.
:::
