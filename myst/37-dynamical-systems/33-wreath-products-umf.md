(sec-wreath-umf)=
# Universal minimal flows of wreath products

The universal minimal flow of a wreath product $F^\Omega\rtimes\mathrm{Sym}(\Omega)$
of a Polish group $F$ by the symmetric group of a countable set $\Omega$, and of its
measurable analogues, is computed from that of $F$: the fibres contribute a power
of $M(F)$, and the permutations a space of linear orders
({prf:ref}`thm-lupini-wreath`). The results of this entry are from a preprint of
Lupini posted on Zenodo {cite}`LupiniPointwise2026`, which has not been refereed; it
claims no priority for the method or the formulas, which rest on the
co-precompact-stabiliser method of Ben Yaacov, Melleray and Tsankov
({prf:ref}`thm-bymt`), the decompositions of [](#sec-measurable-umf) and
the Ramsey results cited with each statement.

(sec-pw-wreath)=
## Measurable wreath products

With the notation of [](#sec-measure-aut-umf), let a
nonsingular transformation $T$ act on $L^0(Y,\mu;K)$ by

$$
 (T\mathbin{\cdot}f)(y)=f(T^{-1}y).
$$

For a compact metrizable group $K$, form the measurable wreath products

$$
\begin{aligned}
 W_\mu(K)
  &=L^0(Y,\mu;K)\rtimes\operatorname{Aut}(Y,\mu)_{\mathrm w},\\
 W_\mu^*(K)
  &=L^0(Y,\mu;K)\rtimes\operatorname{Aut}^*(Y,\mu)_{\mathrm w}.
\end{aligned}
$$

:::{prf:theorem} {(Theorem 4.1 of {cite}`LupiniPointwise2026`)}
:label: thm-pw-measurable-wreath-umf

There are natural isomorphisms of flows

$$
\begin{aligned}
M(W_\mu(K))
 &\cong K^{A_\mu}\rtimes
       \prod_{r\in R_\mu}\operatorname{Sym}(A_r),
\end{aligned}
$$ (eq-pw-preserving-wreath-umf)

$$
\begin{aligned}
M(W_\mu^*(K))
 &\cong K^{A_\mu}\times\operatorname{LO}(A_\mu).
\end{aligned}
$$ (eq-pw-nonsingular-wreath-umf)

The first compact group acts on itself by left translation. In the second
formula, the atomic subgroup
$K^{A_\mu}\rtimes\operatorname{Sym}(A_\mu)$ acts by

$$
 (z,\sigma)\mathbin{\cdot}(w,<)
 =\bigl(z(\sigma\mathbin{\cdot}w),\sigma\mathbin{\cdot}<\bigr),
 \qquad
 (\sigma\mathbin{\cdot}w)_a=w_{\sigma^{-1}(a)},
$$

and the nonatomic factor acts trivially. In particular, both measurable wreath
products are extremely amenable when $\mu$ is atomless.
:::

:::{prf:proof}
Restriction to the atomic and nonatomic parts gives

$$
\begin{aligned}
 W_\mu(K)
 &\cong
 \bigl(L^0(Y_{\mathrm c},\mu;K)\rtimes
       \operatorname{Aut}(Y_{\mathrm c},\mu)_{\mathrm w}\bigr)
 \times
 \left(K^{A_\mu}\rtimes
       \prod_{r\in R_\mu}\operatorname{Sym}(A_r)\right),\\
 W_\mu^*(K)
 &\cong
 \bigl(L^0(Y_{\mathrm c},\mu;K)\rtimes
       \operatorname{Aut}^*(Y_{\mathrm c},\mu)_{\mathrm w}\bigr)
 \times
 \bigl(K^{A_\mu}\rtimes\operatorname{Sym}(A_\mu)\bigr).
\end{aligned}
$$

Each first factor is extremely amenable: its $L^0$-kernel is extremely
amenable by Theorem 1.1 of {cite}`PestovSchneider2017`, its quotient is extremely amenable by
Theorem 4.2 and Theorem 6.1 of {cite}`GiordanoPestov2007`, and
{prf:ref}`prop-ea-normal` applies twice.

The second factor in the measure-preserving decomposition is compact, which
gives {eq}`eq-pw-preserving-wreath-umf`. In the nonsingular case,
$K^{A_\mu}$ is compact and normal. The semidirect-product formula
(Proposition 6.1 of {cite}`KechrisSokic2012`), together with
$M(\operatorname{Sym}(A_\mu))=\operatorname{LO}(A_\mu)$ from {cite}`GlasnerWeiss2002`,
gives the phase space and the stated skew action in
{eq}`eq-pw-nonsingular-wreath-umf`. The extension splits, so no cocycle
correction is needed here: the skew action is the one produced by the
splitting, as in the proof of Proposition 6.1 of {cite}`KechrisSokic2012`. The extremely amenable direct factors do
not change either universal minimal flow.
:::

The compact fibre in {prf:ref}`thm-pw-measurable-wreath-umf` can be replaced by a much larger
class without changing the form of the answer.

:::{prf:definition} {(Definition 4.2 of {cite}`LupiniPointwise2026`)}
:label: def-pw-ea-by-compact

A Polish group $F$ is *extremely-amenable-by-compact* if it has a closed
extremely amenable normal subgroup $F_0$ such that

$$
 Q_F=F/F_0
$$

is compact.
:::

:::{prf:theorem} {(Theorem 4.3 of {cite}`LupiniPointwise2026`)}
:label: thm-pw-ea-compact-measurable-wreath

Let $F$ be extremely-amenable-by-compact and give $L^0(Y,\mu;F)$
the topology of convergence in measure. Then

$$
\begin{aligned}
M(L^0(Y,\mu;F))
  &\cong Q_F^{A_\mu},
\end{aligned}
$$ (eq-pw-ea-compact-l0-umf)

$$
\begin{aligned}
M\!\left(L^0(Y,\mu;F)\rtimes\operatorname{Aut}(Y,\mu)_{\mathrm w}\right)
  &\cong Q_F^{A_\mu}\rtimes
        \prod_{r\in R_\mu}\operatorname{Sym}(A_r),
\end{aligned}
$$ (eq-pw-ea-compact-preserving-wreath)

$$
\begin{aligned}
M\!\left(L^0(Y,\mu;F)\rtimes\operatorname{Aut}^*(Y,\mu)_{\mathrm w}\right)
  &\cong Q_F^{A_\mu}\times\operatorname{LO}(A_\mu).
\end{aligned}
$$ (eq-pw-ea-compact-nonsingular-wreath)

The compact group in {eq}`eq-pw-ea-compact-preserving-wreath` acts on itself by
left translation.  In {eq}`eq-pw-ea-compact-nonsingular-wreath` the quotient
$Q_F^{A_\mu}\rtimes\operatorname{Sym}(A_\mu)$ has the standard skew action
described in {prf:ref}`thm-pw-measurable-wreath-umf`, and the remaining
nonatomic factor acts trivially.  In particular, all three groups are
extremely amenable when $\mu$ is atomless.
:::

:::{prf:proof}
The group $F$ is amenable, since both $F_0$ and its compact quotient are
amenable.  On the nonatomic part, Pestov and Schneider's theorem therefore
makes $L^0(Y_{\mathrm c},\mu;F)$ extremely amenable
(Theorem 1.1 of {cite}`PestovSchneider2017`).  On the atoms, the closed normal subgroup
$F_0^{A_\mu}$ is extremely amenable and the quotient is the compact group
$Q_F^{A_\mu}$.  Restriction to the two parts, followed by
{prf:ref}`prop-ea-normal`, proves {eq}`eq-pw-ea-compact-l0-umf`.

After adjoining measure-space transformations, the nonatomic semidirect
factor is still extremely amenable: its kernel is the preceding measurable-map
group and its quotient is extremely amenable by {cite}`GiordanoPestov2007`.  On the atomic
part, divide first by $F_0^{A_\mu}$.  In the measure-preserving case the
remaining group is the compact group displayed in
{eq}`eq-pw-ea-compact-preserving-wreath`.  In the nonsingular case it is

$$
 Q_F^{A_\mu}\rtimes\operatorname{Sym}(A_\mu).
$$

The compact-normal-subgroup formula (Proposition 6.1 of {cite}`KechrisSokic2012`) and the
Glasner–Weiss computation {cite}`GlasnerWeiss2002` give
{eq}`eq-pw-ea-compact-nonsingular-wreath` and its skew action.
:::

The same compact-extension argument gives a general supply of examples over
countable structures.

:::{prf:corollary} {(Corollary 4.4 of {cite}`LupiniPointwise2026`)}
:label: cor-pw-nonarch-wreath-umf

Let $\Omega$ be countable, let
$H\leq\operatorname{Sym}(\Omega)$ be closed in the topology of pointwise
convergence, and let $K$ be compact metrizable. Then

$$
 M(K^\Omega\rtimes H)\cong K^\Omega\times M(H),
$$

with the standard skew action. Consequently,

$$
\begin{aligned}
 M(K^{\mathbb Q}\rtimes\operatorname{Aut}(\mathbb Q,<))
 &\cong K^{\mathbb Q},\\
 M(K^{\mathbb N}\rtimes\operatorname{Aut}(\mathcal R))
 &\cong K^{\mathbb N}\times\operatorname{LO}(\mathbb N),
\end{aligned}
$$

where $\mathcal R$ is the countable random graph.
:::

:::{prf:proof}
The group $K^\Omega$ is compact and normal, so the first formula is
Proposition 6.1 of {cite}`KechrisSokic2012`. The group
$\operatorname{Aut}(\mathbb Q,<)$ is extremely amenable, while the universal
minimal flow of $\operatorname{Aut}(\mathcal R)$ is the space of all linear
orders on its vertex set; both statements follow from the Ramsey-theoretic
computations in {cite}`KPT2005`.
:::

(sec-metrizable-wreath-umf)=
## Wreath products with a metrizable universal minimal flow

The compactness of the fibre in {prf:ref}`cor-pw-nonarch-wreath-umf` is
unnecessary when its universal minimal flow is metrizable.  This gives a
wreath-product construction which is not restricted to compact homogeneous
spaces. Sokić's relational composition theorem (Theorem 6.5(v) of {cite}`Sokic2013`)
identifies the universal flow with admissible convex orders: the fibre class
has strong amalgamation, at least one class has strong joint embedding, and
the reasonable ordered expansions have the Ramsey and ordering properties. With finite
sets as the quotient class, a convex order consists of an order on the
quotient and an admissible order in each fibre; the automorphism group and
flow are respectively $F^{\mathbb N}\rtimes\operatorname{Sym}(\mathbb N)$ and
$M(F)^{\mathbb N}\times\operatorname{LO}(\mathbb N)$. Compositions of more general
expansions are treated in Proposition 2.2 of the 2017 preprint of {cite}`PawliukSokic2020`.
Jahel and Zucker's (Theorem 5.1 of {cite}`JahelZucker2026`) instead establishes metrizability
and unique ergodicity for Polish wreath products. {prf:ref}`thm-lupini-wreath` gives the
explicit flow for arbitrary Polish fibres with metrizable flow, using the
standard co-precompact stabiliser construction; it does not require an ordered
relational presentation of the fibre group.

:::{prf:theorem} Wreath products {(Theorem 4.5 of {cite}`LupiniPointwise2026`)}
:label: thm-lupini-wreath

Let $F$ be a Polish group whose universal minimal flow $X=M(F)$ is
metrizable, and let $\Omega$ be a countable set. Give $F^\Omega$ the product
topology and $\mathrm{Sym}(\Omega)$ the topology of pointwise convergence.
Then

$$
M\bigl(F^\Omega\rtimes\mathrm{Sym}(\Omega)\bigr)\cong X^\Omega\times\mathrm{LO}(\Omega),
$$

with the skew action
$((f_a)_a,\sigma)\cdot((x_a)_a,<)=((f_a x_{\sigma^{-1}(a)})_a,\sigma\cdot{<})$.
:::

:::{prf:proof}
By Theorem 1.1 of {cite}`BYMT2017`, there are a point $x_0\in X$ and a closed
extremely amenable co-precompact subgroup

$$
 F^*=\operatorname{Stab}_F(x_0)
$$

such that the completion of $F/F^*$, for the quotient of the right
uniformity, is $X$.  If $\Omega$ is infinite, choose a linear order
$<_0$ of type $\mathbb Q$ on $\Omega$; if it is finite, choose any
linear order.  The subgroup

$$
 H=(F^*)^\Omega\rtimes\operatorname{Aut}(\Omega,<_0)
 \leq F^\Omega\rtimes\operatorname{Sym}(\Omega)
$$

is extremely amenable. Indeed, $(F^*)^\Omega$ is extremely amenable, and
so is the quotient $\operatorname{Aut}(\Omega,<_0)$, by the Ramsey theorem
in the infinite case and trivially in the finite case. Extreme amenability is
preserved under extensions, so the assertion follows.

Put $G=F^\Omega\rtimes\operatorname{Sym}(\Omega)$ and
$y_0=((x_0)_{a\in\Omega},<_0)$. The stabiliser of $y_0$ is exactly $H$.
The orbit map

$$
 \Theta:G/H\longrightarrow X^\Omega\times\operatorname{LO}(\Omega),
 \qquad \Theta(gH)=g\mathbin{\cdot}y_0,
$$

is one-to-one, and its image is

$$
 (F\mathbin{\cdot}x_0)^\Omega\times
 \bigl(\operatorname{Sym}(\Omega)\mathbin{\cdot}<_0\bigr).
$$

We spell out the uniform-completion point. A basic entourage of the quotient
right uniformity on $G/H$ is obtained by choosing a finite set
$D\subseteq\Omega$, requiring the two induced linear orders to agree on
$D$,
and requiring, for $a\in D$, the corresponding two $F/F^*$-coordinates
to lie in prescribed entourages of the quotient right uniformity. This follows
from the product topology on $F^\Omega$, the pointwise topology on
$\operatorname{Sym}(\Omega)$, and the freedom to multiply on the right by
the independent coordinates of $(F^*)^\Omega$ and by
$\operatorname{Aut}(\Omega,<_0)$. More explicitly, agreement of the two
induced orders on $D$ gives an order-preserving bijection between their
inverse images under the two permutations. Homogeneity of the rational order
extends this finite bijection to an order automorphism. After making this
correction, the independent $F^*$-coordinates realise each of the finitely
many quotient entourages. The converse follows by restricting a small group
displacement to those coordinates. For finite $\Omega$, agreement on all
of $\Omega$ replaces the order-extension step. These are precisely the entourages induced
through $\Theta$ by the product of the quotient right uniformities on finite
coordinate sets.

By the choice of $F^*$, the completion of $F/F^*$ is $X$. The completion
of $\operatorname{Sym}(\Omega)/\operatorname{Aut}(\Omega,<_0)$ is
$\operatorname{LO}(\Omega)$, by the Glasner–Weiss computation (and by
finiteness when $\Omega$ is finite). The finite-coordinate description
therefore shows that $H$ is co-precompact and that $\Theta$ extends to a
$G$-isomorphism

$$
 \widehat{G/H}\cong X^\Omega\times\operatorname{LO}(\Omega).
$$

The displayed skew action is minimal: first use a permutation to meet any
prescribed finite order condition and then use the independent $F$-coordinates
and minimality of $X$ to meet any prescribed finite family of open subsets of
$X$. An extremely amenable co-precompact subgroup makes every minimal
subflow of $\widehat{G/H}$ a copy of $M(G)$, as recalled in the introduction
of {cite}`BYMT2017`; the minimality just proved therefore gives the formula.
:::

:::{prf:remark}
:label: rem-lupini-wreath

The formula follows from the co-precompact-stabiliser method of Ben Yaacov,
Melleray and Tsankov: {prf:ref}`thm-bymt` provides a co-precompact
extremely amenable subgroup $F^*\leq F$, and
$(F^*)^\Omega\rtimes\mathrm{Aut}(\Omega,<_0)$, for an order $<_0$ of type
$\mathbb{Q}$, is a co-precompact extremely amenable subgroup of the wreath
product. The formulation with an arbitrary Polish fibre group is that of
Theorem 4.5 of {cite}`LupiniPointwise2026`, which makes no separate claim of
priority for the method or the formulas.
:::

This produces concrete examples from functional analysis that are not
extremely-amenable-by-compact.  Let $\mathbb G$ and $\mathbb{NG}$ denote
the Gurarij Banach space and the noncommutative Gurarij operator space.  Let
$\mathbb P$ be the Poulsen simplex, and let $\mathbb{NP}_1$ be the compact
space of scalar states of the noncommutative Poulsen simplex.

:::{prf:corollary} {(Corollary 4.6 of {cite}`LupiniPointwise2026`)}
:label: cor-pw-gurarij-poulsen-wreath-umf

For every countable $\Omega$,

$$
\begin{aligned}
 M\!\left(\operatorname{Aut}(\mathbb G)^\Omega
          \rtimes\operatorname{Sym}(\Omega)\right)
 &\cong\operatorname{LO}(\Omega),\\
 M\!\left(\operatorname{Aut}(\mathbb{NG})^\Omega
          \rtimes\operatorname{Sym}(\Omega)\right)
 &\cong\operatorname{LO}(\Omega),\\
 M\!\left(\operatorname{Aut}(\mathbb P)^\Omega
          \rtimes\operatorname{Sym}(\Omega)\right)
 &\cong\mathbb P^\Omega\times\operatorname{LO}(\Omega),\\
 M\!\left(\operatorname{Aut}(\mathbb{NP})^\Omega
          \rtimes\operatorname{Sym}(\Omega)\right)
 &\cong\mathbb{NP}_1^\Omega\times\operatorname{LO}(\Omega).
\end{aligned}
$$

Here automorphisms mean surjective linear isometries for $\mathbb G$,
surjective complete isometries for $\mathbb{NG}$, affine homeomorphisms for
$\mathbb P$, and matrix-affine homeomorphisms for $\mathbb{NP}$.
:::

:::{prf:proof}
The groups $\operatorname{Aut}(\mathbb G)$ and
$\operatorname{Aut}(\mathbb{NG})$ are extremely amenable
{cite}`BartosovaLopezAbadLupiniMbombo2022,BartosovaLopezAbadLupiniMbombo2021`.  The canonical actions on $\mathbb P$ and
$\mathbb{NP}_1$ are the respective universal minimal flows of
$\operatorname{Aut}(\mathbb P)$ and $\operatorname{Aut}(\mathbb{NP})$,
again by {cite}`BartosovaLopezAbadLupiniMbombo2022,BartosovaLopezAbadLupiniMbombo2021`.  Apply
{prf:ref}`thm-lupini-wreath`.
:::

(sec-decorated-full-groups-umf)=
## Decorated full groups

Compact labels along a measured equivalence relation give semidirect products of
the same kind. With the notation of [](#sec-full-groups-umf):

:::{prf:corollary} {(Corollary 4.8 of {cite}`LupiniPointwise2026`)}
:label: cor-pw-decorated-full-group-umf

Let $K$ be compact metrizable and retain the assumption of
{prf:ref}`thm-pw-full-group-atomic-umf`. For the action by precomposition, put

$$
 W_{\mathcal R}(K)=L^0(Y,\mu;K)\rtimes[\mathcal R].
$$

Then

$$
 M(W_{\mathcal R}(K))
 \cong K^{A_\mu}\times
       \prod_{C\in\mathcal C_{\mathcal R}}\operatorname{LO}(C).
$$

The atomic group

$$
 K^{A_\mu}\rtimes
 \prod_{C\in\mathcal C_{\mathcal R}}\operatorname{Sym}(C)
$$

acts by the standard skew action, and the nonatomic factor acts trivially.
:::

:::{prf:proof}
Restriction to $Y_{\mathrm c}$ and $A_\mu$ decomposes
$W_{\mathcal R}(K)$ as the direct product of

$$
 L^0(Y_{\mathrm c},\mu;K)\rtimes[\mathcal R_{\mathrm c}]
$$

and the displayed atomic group. The first factor is extremely amenable: its
measurable-map kernel is extremely amenable by Theorem 1.1 of {cite}`PestovSchneider2017`, its
quotient is extremely amenable by assumption, and fixed points lift through
extensions. On the atomic factor, $K^{A_\mu}$ is compact and normal.
{prf:ref}`thm-pw-full-group-atomic-umf` and the compact semidirect-product
formula (Proposition 6.1 of {cite}`KechrisSokic2012`) give the result.
:::

:::{prf:corollary} {(Corollary 4.9 of {cite}`LupiniPointwise2026`)}
:label: cor-pw-ea-compact-full-group-umf

Let $F$ be extremely-amenable-by-compact and retain the hypothesis on
$\mathcal R$ from {prf:ref}`thm-pw-full-group-atomic-umf`. Then

$$
 M\!\left(L^0(Y,\mu;F)\rtimes[\mathcal R]\right)
 \cong Q_F^{A_\mu}\times
       \prod_{C\in\mathcal C_{\mathcal R}}\operatorname{LO}(C).
$$

The quotient

$$
 Q_F^{A_\mu}\rtimes
 \prod_{C\in\mathcal C_{\mathcal R}}\operatorname{Sym}(C)
$$

acts by the coordinatewise standard skew action, and the extremely amenable
kernel acts trivially.
:::

:::{prf:proof}
The nonatomic semidirect factor is extremely amenable, as in the proof of
{prf:ref}`thm-pw-ea-compact-measurable-wreath`.  On the atomic part, divide by
the extremely amenable normal subgroup $F_0^{A_\mu}$, then apply the compact
semidirect-product formula (Proposition 6.1 of {cite}`KechrisSokic2012`) and
{prf:ref}`thm-pw-full-group-atomic-umf`.
:::
