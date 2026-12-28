(sec-fractional-dynamical-lengths-af)=
# Fractional dynamical lengths of AF algebras

The derivation length and the automorphism length of a separable unital AF algebra are equal as
soon as the first is positive, and their common value is either a countable successor ordinal or
a fractional value, half a step above a nonzero countable ordinal. The fractional values are
$\alpha+\tfrac12$ and $\alpha+\tfrac12+\varepsilon$, for the nonzero countable ordinals
$\alpha$, on the scale $\omega_1^{\mathrm{Ph}}$ of phantom lengths
({prf:ref}`def-la-phantom-length`). They occur when the inner derivations form, in the Polish
topology of the last canonical stage that properly contains them, an $F_\sigma$ set or, failing
that, the intersection of a $\boldsymbol\Pi^0_2$ set with a $\boldsymbol\Sigma^0_2$ set. For
every such $\alpha$ this page constructs AF algebras with both values, which are
$2$-subhomogeneous Fell algebras ([](#sec-fell-algebras)) and have a standard AF diagonal for
which all five coordinates of the dynamical length agree ({prf:ref}`thm-la-afs-realizations`).
It then shows how the geometry of incidence operators enters the exclusion of the remaining
symbols $\sigma+\tfrac12-\varepsilon$ of the scale, for the countable successor ordinals
$\sigma$ ([](#sec-afs-limits)). [](#sec-dynamical-spectra-af) treats the successor ordinals, and
combines these results in the dynamical spectra of AF algebras and of their Cartan pairs.

The algebras are the diagonal boundary algebras of compact incidence systems
([](#sec-afs-realizations)). Such a system consists of compact metrizable
spaces $K$ and $E$ and continuous maps $s,t\colon E\to K$. Its incidence gradients
$\partial f=f\circ s-f\circ t$, for $f\in C(K,\mathbb R)$, form a separable Banach space $N$
with the quotient norm of $C(K,\mathbb R)/\ker\partial$; its uniform closure is denoted by $P$.
If $s(E)\cup t(E)=K$, the derivation length of the boundary algebra is $1$ plus the phantom
length of $P/N$ ({prf:ref}`prop-afs-boundary-derivations`), and the algebra is AF when $K$ is
zero-dimensional ({prf:ref}`lem-afs-boundaryaf`). Over a successor base, one of two base systems
is suspended along an ordinal interval ([](#sec-afs-successorfrac)). Over a limit base, a
product of ordinal blocks cofinal in the base gives the first value, and the identification of
two of its points gives the second ([](#sec-afs-limitfrac)).

The notation is that of [](#sec-dynamical-spectra-af). The lengths $d(A)$, $q(A)$, and
$\ell(A,D)=(\rho,\tau,d,p,q)$, the order of the scale, and the pointclasses assigned to its
values are recalled in [](#sec-afs-definitions), and the gauges of intrinsic balls and the tests
for a terminal stage in [](#sec-afs-periodic). The tuple $\Delta_k(v)$ has $k$ entries equal to
$v$, and $\mathcal F$ is the set of the fractional values ({prf:ref}`def-la-afs-spectra`). The
canonical stages $s_\alpha^N(P)$ are those of {prf:ref}`def-cc-solecki-subgroups`.

(sec-afs-successorfrac)=
## Successor fractional realisations

We now construct both upper fractional values over each nonzero
countable successor base. The starting point is a compact
zero-dimensional incidence system; we suspend it along
$[0,\omega^\beta]$ and compute the canonical stages of the suspended
cover. An ambient scalar test then singles out the exact value,
excluding the lower alternative allowed by
{prf:ref}`prop-afs-successortest`. Throughout,
$\partial f=f\circ s-f\circ t$ denotes the incidence gradient of
[](#sec-afs-periodic).

The resulting standard diagonal models have separable unital
$2$-subhomogeneous AF ambient algebras.
{prf:ref}`cor-afs-direct-incidence-fell` gives Fell AF
models directly from these compact incidence systems.

(sec-afs-suc-subsec-gaps)=
### Ordinal suspensions and their gap spaces

Fix a separable Banach space $Y$, a closed linear subspace
$X\subseteq Y$ with the inherited norm, and a proper dense Banachable
linear subspace $B\subseteq X$ with its own norm
$\|\cdot\|_B$. No definability hypothesis on $B$ is imposed yet.
Fix a countable ordinal $\beta>0$ and put

$$
 L=[0,\omega^{\beta}],\qquad \Omega=\omega^{\beta},\qquad
 Z=c_0(\Omega,Y),
$$

where $c_0(\Omega,Y)$ is the space of families $d=(d_\xi)_{\xi<\Omega}$
in $Y$ such that $\{\xi:\|d_\xi\|>\epsilon\}$ is finite for every
$\epsilon>0$, with the supremum norm. For $F\in C(L,Y)$ let
$\Delta F=(F(\xi+1)-F(\xi))_{\xi<\Omega}$, and set

$$
 N=N_\beta(B)=\{\Delta F: F\in C(L,Y),\ F(0)=0,\ F(\Omega)\in B\}.
$$ (eq-afs-suc-eq-range)

:::{prf:lemma}
:label: lem-afs-suc-lem-primitive

For $F\in C(L,Y)$ one has $\Delta F\in Z$. A field $d\in Z$ admits at
most one *normalised primitive*, that is, at most one continuous
$F:L\to Y$ with $F(0)=0$ and $\Delta F=d$. With the norm

$$
 \|\Delta F\|_N=\max\bigl(\|F\|_\infty,\|F(\Omega)\|_B\bigr)
$$

the space $N$ is a separable Banach space whose inclusion into $Z$ is
continuous, with $\|n\|_\infty\le2\|n\|_N$.
:::

:::{prf:proof}
If infinitely many increments had norm at least $\epsilon>0$, their
indices would contain a strictly increasing sequence $\xi_i\nearrow
\zeta$; then $\xi_i+1\nearrow\zeta$ as well, and continuity of $F$ at
$\zeta$ would force $\|F(\xi_i+1)-F(\xi_i)\|\to0$. Hence
$\Delta F\in Z$. Uniqueness of the normalised primitive follows by
transfinite induction. The map $F\mapsto(F,F(\Omega))$ identifies
$N$ with the subspace
of pairs $(F,b)\in C(L,Y)\oplus B$ satisfying $F(0)=0$ and
$F(\Omega)=b$. These conditions are closed because the inclusion
$B\to Y$ is continuous. Thus $N$ is Banach for the displayed norm.
It is separable because $L$ is a countable compact metrizable space
and $Y$ and $B$ are separable. Finally,
$\|\Delta F\|_\infty\le2\|F\|_\infty\le2\|\Delta F\|_N$.
:::

We write $\mathsf H_\delta$ for the gap spaces in this section,
reserving $H_\alpha=s_\alpha^N(P)$ for canonically indexed stages
elsewhere. {prf:ref}`prop-afs-suc-prop-stages` identifies their indices.
We now stratify $Z$ by ordinal skeletons. For $0<\delta\le\beta$ put

$$
 D_\delta=\{0\}\cup L^{(\delta)},
$$

where $L^{(\delta)}$ is the $\delta$-th Cantor–Bendixson derivative of
$L$. Since $\xi>0$ lies in $L^{(\delta)}$ exactly when $\omega^\delta$
divides $\xi$, we have
$D_\delta=\{\omega^\delta\cdot\nu:\omega^\delta\cdot\nu\le\Omega\}$,
and $D_\delta\subseteq D_\eta$ whenever $\eta\le\delta$.

:::{prf:definition}
:label: def-afs-suc-def-gap

A *$\delta$-gap* is a closed order interval
$J=[a,b]$ with $a,b\in D_\delta$ consecutive. It has order type
$[0,\omega^{\delta}]$. The increment coordinates *carried* by
$J$ are those $\xi$ with $a\le\xi<b$; thus every $\xi<\Omega$ is
carried by exactly one $\delta$-gap, and two adjacent gaps share only
the value of a potential at their common endpoint. For $\delta=\beta$
there is exactly one $\beta$-gap, namely $L$ itself. For $\delta=0$ we
use the atomic gaps $[\xi,\xi+1]$.
:::

Because ordinal points are isolated on the right, the closure of a
component of the complement of $D_\delta$ omits its left endpoint;
{prf:ref}`def-afs-suc-def-gap` uses the closed order interval between
consecutive skeleton points instead.

Put $\mathsf H_0=Z$ with $\|\cdot\|_0=\|\cdot\|_\infty$. For
$0<\delta<\beta$ let $\mathsf H_\delta$ be the set of $d\in Z$ such that for
every $\delta$-gap $J=[a,b]$ the field carried by $J$ has a normalised
continuous primitive $P^d_J:J\to Y$, with $P^d_J(a)=0$, and such that
$(\|P^d_J\|_\infty)_J$ is a $c_0$ family, that is,
$\{J:\|P^d_J\|_\infty>\epsilon\}$ is finite for every $\epsilon>0$. Set

$$
 \|d\|_\delta=\max\Bigl(\|d\|_\infty,\ \sup_J\|P^d_J\|_\infty\Bigr).
$$

At the top define

$$
 \mathsf H_\beta=\{\Delta F:F\in C(L,Y),\ F(0)=0,\ F(\Omega)\in X\},
 \qquad \|\Delta F\|_\beta=\|F\|_\infty ,
$$

which is the same as the previous prescription for the unique
$\beta$-gap $L$, up to the factor $2$ coming from
$\|\Delta F\|_\infty\le2\|F\|_\infty$, together with the extra
requirement $F(\Omega)\in X$. We write $P^d_L=F$ in this case.

:::{prf:lemma}
:label: lem-afs-suc-lem-tower

Each $\mathsf H_\delta$, $0\le\delta\le\beta$, is a separable Banach space
continuously included in $Z$, and $N\subseteq \mathsf H_\delta$ with
$\|n\|_\delta\le2\|n\|_N$. If $0\le\eta<\delta\le\beta$ then
$\mathsf H_\delta\subseteq \mathsf H_\eta$ and

$$
 \|d\|_\eta\le2\|d\|_\delta\qquad(d\in \mathsf H_\delta).
$$ (eq-afs-suc-eq-nesting)
:::

:::{prf:proof}
For $0<\delta<\beta$ the map $d\mapsto(d,(P^d_J)_J)$ identifies
$\mathsf H_\delta$ isometrically with the subspace of
$Z\oplus c_0\text{-}\bigoplus_JC(J,Y)$, normed by the maximum, cut out
by the closed linear conditions $P_J(a)=0$ and
$P_J(\xi+1)-P_J(\xi)=d_\xi$. That subspace is closed, and the ambient
space is separable Banach because each $J$ is a countable compact
metrizable space and there are countably many gaps. At the top,
$\mathsf H_\beta$ is identified with the closed subspace of $C(L,Y)$
consisting of the $F$ with $F(0)=0$ and $F(\Omega)\in X$, using that
$X$ is closed in $Y$. Continuity of the inclusions into $Z$ is the
inequality $\|d\|_\infty\le\|d\|_\delta$, respectively
$\|\Delta F\|_\infty\le2\|F\|_\infty$.

Let $\eta<\delta$. Since $D_\delta\subseteq D_\eta$, the
$\eta$-gap decomposition refines the $\delta$-gap decomposition:
every $\eta$-gap $J'=[a',b']$ is contained in a unique $\delta$-gap
$J=[a,b]$, and then

$$
 P^d_{J'}(\xi)=P^d_J(\xi)-P^d_J(a')\qquad(\xi\in J'),
$$ (eq-afs-suc-eq-restrict)

by uniqueness of normalised primitives. Hence
$\|P^d_{J'}\|_\infty\le\operatorname{osc}(P^d_J|_{J'})\le2\|P^d_J\|_\infty$, which
gives {eq}`eq-afs-suc-eq-nesting` once the $c_0$ condition is checked.
Fix $\epsilon>0$. Only finitely many $\delta$-gaps $J$ satisfy
$\|P^d_J\|_\infty>\epsilon/2$; inside each remaining one, all $\eta$-gaps
$J'$ satisfy $\|P^d_{J'}\|_\infty\le\epsilon$. Inside one of the finitely
many exceptional gaps $J$, suppose infinitely many $\eta$-gaps $J'_k$
satisfy $\operatorname{osc}(P^d_J|_{J'_k})>\epsilon$. Passing to a subsequence we may
assume that the left endpoints $a'_k$ increase to some
$\zeta\in J$; then the right endpoints also increase to $\zeta$, and
$P^d_J$ takes two values differing by more than $\epsilon$ at points
converging to $\zeta$, contradicting continuity at $\zeta$. The same
argument applies verbatim inside the single gap $L$ at the top.

Finally, if $n=\Delta F\in N$, then $P^n_J(\xi)=F(\xi)-F(a)$ for every
$\delta$-gap $J=[a,b]$, so $\|P^n_J\|_\infty\le2\|F\|_\infty$; the
$c_0$ property follows from continuity of $F$ by the oscillation
argument just given, and $\|n\|_\delta\le2\|n\|_N$.
:::

:::{prf:definition}
:label: def-afs-suc-def-pred

For $0<\delta\le\beta$ put

$$
 E_\delta=\begin{cases}
 \mathsf H_{\delta-1},&\delta\text{ a successor},\\
 \bigcap_{0<\eta<\delta}\mathsf H_\eta,&\delta\text{ a nonzero limit},
 \end{cases}
$$

with the projective Fréchet topology given by the seminorms
$\|\cdot\|_\eta$, $\eta<\delta$, in the second case.
:::

In the limit case $E_\delta$ is the diagonal of a countable product of
separable Banach spaces, hence a separable Fréchet space; in the
successor case it is a separable Banach space. In both cases
$N\subseteq \mathsf H_\delta\subseteq E_\delta$ with continuous inclusions.
The aim of the next three subsections is the identity

$$
 s_1^N(E_\delta)=\mathsf H_\delta\qquad(0<\delta\le\beta).
$$ (eq-afs-suc-eq-stagestep)

(sec-afs-density)=
### Density

:::{prf:lemma}
:label: lem-afs-suc-lem-dense

For every $\delta$ with $0\le\delta\le\beta$ the subspace $N$ is dense
in $\mathsf H_\delta$ for $\|\cdot\|_\delta$.
:::

:::{prf:proof}
First suppose $0\le\delta<\beta$ and let $d\in \mathsf H_\delta$; for $\delta=0$ all
gaps are atomic, $\|P^d_J\|_\infty=\|d_\xi\|$ for $J=[\xi,\xi+1]$, and
the truncation below is a truncation of a $c_0$ family. Given $\epsilon>0$, let $J_1,\dots,J_m$ be the finitely many
$\delta$-gaps with $\|P^d_{J_i}\|_\infty>\epsilon$ and let $d'$ be the
field agreeing with $d$ on the coordinates carried by
$J_1\cup\dots\cup J_m$ and vanishing elsewhere. Then
$\|d-d'\|_\delta\le2\epsilon$. Concatenating the finitely many local
primitives in their ordinal order, and leaving the potential constant
on the coordinates not carried by the $J_i$, produces a continuous
$G:L\to Y$ with $G(0)=0$ and $\Delta G=d'$; put $u=G(\Omega)$.

Because $\delta<\beta$ there are infinitely many $\delta$-gaps, so we
may choose $M$ of them disjoint from $J_1,\dots,J_m$ and put the
increment $-u/M$ on one atomic edge of each. The resulting correction
$c$ satisfies $\|c\|_\delta=\|u\|/M$, and $d'+c$ has a continuous
normalised primitive with endpoint $0\in B$, so $d'+c\in N$. Letting
$\epsilon\to0$ and $M\to\infty$ proves density.

At the top let $d=\Delta F\in \mathsf H_\beta$ with $x=F(\Omega)\in X$, and let
$b\in B$ with $\|b-x\|<\epsilon$. Since $\{0\}$ is clopen in $L$, the
function equal to $0$ at $0$ and to $b-x$ on $(0,\Omega]$ is
continuous; adding it to $F$ gives $F'\in C(L,Y)$ with $F'(0)=0$,
$F'(\Omega)=b\in B$, and $\|F'-F\|_\infty=\|b-x\|<\epsilon$. Hence
$\Delta F'\in N$ and $\|\Delta F'-d\|_\beta<\epsilon$.
:::

(sec-afs-the-two-intrinsic-ball-estimates)=
### The two intrinsic-ball estimates

Write

$$
 C_\delta=\overline{B_N}^{\,E_\delta},\qquad
 V_\delta=\bigcup_{t>0}tC_\delta,\qquad
 p_\delta=\text{the gauge of }C_\delta,
$$

as in {prf:ref}`lem-afs-suc-lem-completion` applied to $E=E_\delta$.
Here the subscript $\delta$ is the gap rank of $E_\delta$; the
canonical stage indices are assigned below by $\operatorname{ind}$.

:::{prf:lemma} Predecessor continuity of partial primitives
:label: lem-afs-suc-lem-partial

Let $0<\delta\le\beta$, let $J=[a,b]$ be a $\delta$-gap, and let
$a\le\xi<b$. Then there are $\eta<\delta$ and $c<\infty$ such that

$$
 \|P^d_J(\xi)\|\le c\,\|d\|_\eta\qquad(d\in \mathsf H_\delta).
$$
:::

:::{prf:proof}
Suppose first that $\delta=\eta+1$. The $\eta$-gaps contained in $J$
are $J_k=[a+\omega^\eta k,a+\omega^\eta(k+1)]$, $k<\omega$; choose $k$
with $\xi\in J_k$. By {eq}`eq-afs-suc-eq-restrict`,

$$
 P^d_J(\xi)=\sum_{j<k}P^d_{J_j}(a+\omega^\eta(j+1))+P^d_{J_k}(\xi),
$$

and each of the $k+1$ summands has norm at most
$\sup_{J'}\|P^d_{J'}\|_\infty\le\|d\|_\eta$. Take $c=k+1$.

If $\delta$ is a limit, write $\xi=a+\zeta$ with $\zeta<\omega^\delta$.
Then $\zeta<\omega^\eta$ for some $\eta<\delta$, so $\xi$ belongs to
the $\eta$-gap $J'=[a,a+\omega^\eta]\subseteq J$, and
$P^d_J(\xi)=P^d_{J'}(\xi)$ by {eq}`eq-afs-suc-eq-restrict`. Hence
$\|P^d_J(\xi)\|\le\|d\|_\eta$ and $c=1$ works. The case $J=L$,
$a=0$, $b=\Omega$ at the top is covered by the same two computations.
:::

:::{prf:proposition} Gauge estimates
:label: prop-afs-suc-prop-gauge

Let $0<\delta\le\beta$. Then $\mathsf H_\delta\subseteq V_\delta$, and

$$
 \tfrac12\|d\|_\delta\le p_\delta(d)\le\|d\|_\delta
 \qquad(d\in \mathsf H_\delta).
$$ (eq-afs-suc-eq-gauge)
:::

:::{prf:proof}
*Upper estimate.* Fix $d\in \mathsf H_\delta$ with $\|d\|_\delta=1$ and a
basic neighbourhood of $0$ in $E_\delta$. If $\delta$ is a successor
this neighbourhood is controlled by $\|\cdot\|_{\delta-1}$; if $\delta$
is a limit, choose $\eta<\delta$ at least as large as the finitely many
ranks occurring in it, which by {eq}`eq-afs-suc-eq-nesting` controls those
ranks up to the factor $2$. So it suffices to produce, for every
$\eta<\delta$ and $\rho>0$, an element $e\in N$ with
$\|e\|_N\le1$ and $\|d-e\|_\eta<\rho$.

If $\delta<\beta$, let $J_1,\dots,J_m$ be the finitely many
$\delta$-gaps with $\|P^d_{J_i}\|_\infty>\rho/4$ and discard the
coordinates carried by the other $\delta$-gaps; by
{eq}`eq-afs-suc-eq-restrict` and {eq}`eq-afs-suc-eq-nesting` the discarded part
has $\|\cdot\|_\eta$-norm at most $\rho/2$. If $\delta=\beta$ there is
only the gap $L$ and nothing is discarded.

Fix a retained gap $J=[a,b]$. Since $P^d_J$ is continuous at $b$ there
is $c_0<b$ with $\operatorname{osc}(P^d_J|_{[c_0,b]})<\rho/4$; since $\eta<\delta$,
the set $D_\eta\cap J$ is cofinal in $b$, so we may choose
$c\in D_\eta\cap(c_0,b)$. Put $u_J=P^d_J(c)$. Keep the increments of
$d$ carried by $[a,c)$, delete those carried by $[c,b)$, and instead
choose $M$ distinct $\eta$-gaps contained in $[c,b)$ — there are
infinitely many, since $D_\eta\cap J$ is cofinal in $b$ — and place
the increment $-u_J/M$ on one atomic edge of each. For $\eta=0$ this
just means choosing $M$ distinct atomic edges.

Call the resulting field $e_J$. Its normalised primitive on $J$ agrees
with $P^d_J$ on $[a,c]$, then decreases through the points
$(1-k/M)u_J$ and equals $0$ from the last correction onwards; it is
continuous, vanishes at $a$ and at $b$, and has supremum norm at most
$\|P^d_J\|_\infty\le1$. The deleted tail contributes at most
$\rho/4$ to $\|\cdot\|_\eta$, because every $\eta$-gap contained in
$[c,b)$ has normalised primitive a difference of two values of $P^d_J$
on $[c,b]$, and the corresponding increments are also bounded by the
same oscillation; the correction contributes at most
$\|u_J\|/M\le1/M$. Choosing $M>4/\rho$ we get
$\|(d-e_J)|_J\|_\eta\le\rho/4+1/M<\rho/2$ for every retained gap.

Let $e$ be the field which equals $e_{J_i}$ on the coordinates carried
by $J_i$, $i\le m$, and vanishes elsewhere. Since every $\eta$-gap is
contained in a single $\delta$-gap, $\|d-e\|_\eta<\rho$. The local
primitives vanish at both endpoints of the retained gaps, and there
are finitely many of them, so setting the potential equal to $0$
outside them yields a continuous $G:L\to Y$ with $G(0)=0$,
$G(\Omega)=0\in B$, and $\Delta G=e$. Hence $e\in N$ and

$$
 \|e\|_N=\max\bigl(\|G\|_\infty,0\bigr)
 \le\sup_i\|P^d_{J_i}\|_\infty\le\|d\|_\delta=1 ,
$$

as required by {eq}`eq-afs-suc-eq-gauge`. Letting $\rho\to0$ shows $d\in C_\delta$, so
$d\in V_\delta$ and $p_\delta(d)\le\|d\|_\delta$. Note that only
finitely many seminorms are controlled at a time, as required by
the projective topology.

*Lower estimate.* Let $d\in \mathsf H_\delta$ and $t>p_\delta(d)$, and
choose $e_i\in tB_N$ with $e_i\to d$ in $E_\delta$. Let $F_i$ be the
normalised primitive of $e_i$, so $\|F_i\|_\infty\le t$. Fix a
$\delta$-gap $J=[a,b]$ and $a\le\xi<b$. By
{prf:ref}`lem-afs-suc-lem-partial`, applied to $d-e_i\in \mathsf H_\delta$, the map
$d'\mapsto P^{d'}_J(\xi)$ is $\|\cdot\|_\eta$-continuous on $\mathsf H_\delta$
for a suitable $\eta<\delta$; since $\|d-e_i\|_\eta\to0$ and
$P^{e_i}_J(\xi)=F_i(\xi)-F_i(a)$, we get

$$
 P^d_J(\xi)=\lim_i\bigl(F_i(\xi)-F_i(a)\bigr),\qquad
 \|P^d_J(\xi)\|\le2t .
$$

Continuity of $P^d_J$ extends the bound to $\xi=b$. Also
$\|d_\xi\|=\lim_i\|(e_i)_\xi\|\le2t$ since convergence in $E_\delta$
implies coordinatewise convergence. Hence $\|d\|_\delta\le2t$. At the
top one may use $F_i(0)=0$ to get the better bound $t$; the bound $2t$
suffices. Taking the infimum over $t$ gives the lower estimate.
:::

:::{prf:proposition} Canonical stages of the suspension
:label: prop-afs-suc-prop-canonical

For every $\delta$ with $0<\delta\le\beta$,

$$
 s_1^N(E_\delta)=\mathsf H_\delta ,
$$

with canonical topology the Banach topology of $\mathsf H_\delta$.
:::

:::{prf:proof}
Apply {prf:ref}`cor-afs-suc-cor-sandwich` with $E=E_\delta$ and
$H=\mathsf H_\delta$. Hypothesis (a) is {prf:ref}`lem-afs-suc-lem-dense`, and
hypothesis (b) is {prf:ref}`prop-afs-suc-prop-gauge`.
:::

(sec-afs-strictness-and-the-transfinite-bookkeeping)=
### Strictness and the transfinite bookkeeping

:::{prf:proposition} Strictness
:label: prop-afs-suc-prop-strict

Assume $Y\ne0$. Then $\mathsf H_\delta\subsetneq E_\delta$ for every
$\delta$ with $0<\delta\le\beta$.
:::

:::{prf:proof}
Fix $v\in Y$, $v\ne0$, and a $\delta$-gap $J=[a,b]$; at the top,
$J=L$.

First suppose $\delta=\eta+1$, and let $J_n$, $n<\omega$, be the
$\eta$-gaps contained in $J$, in their ordinal order. Let $d$ carry
the increment $v/(n+1)$ on the first atomic edge of $J_n$ and $0$
elsewhere. If $\eta'\le\eta$, every $\eta'$-gap carries at most one
nonzero increment of $d$, so its normalised primitive has norm at most
$\|v\|/(n+1)$ for the relevant $n$; these form a $c_0$ family, so
$d\in \mathsf H_{\eta'}$ and in particular $d\in E_\delta=\mathsf H_\eta$. On the
other hand, a normalised primitive of $d$ on $J$ would take the value
$v\sum_{m<n}(m+1)^{-1}$ at the left endpoint of $J_n$, which is
unbounded. So $d\notin \mathsf H_\delta$.

Now suppose $\delta$ is a nonzero limit. Choose a strictly increasing
cofinal sequence $0=\eta_0<\eta_1<\cdots<\delta$. Since
$J=[a,a+\omega^\delta]$, put

$$
 a_0=a,\qquad a_n=a+\omega^{\eta_n}\quad(n\ge1).
$$

Then $a_n\in D_{\eta_n}$ and $a_n\nearrow b$. Moreover
$[a_n,a_{n+1})$ contains infinitely many consecutive
$\eta_n$-gaps, namely those with endpoints
$a_n+\omega^{\eta_n}k$ and $a_n+\omega^{\eta_n}(k+1)$ for $k<\omega$;
they lie below $a_{n+1}$ because
$\eta_n+1\leq\eta_{n+1}$.
Choose an integer $K_n\ge2^n\|v\|$ and select $2K_n$ of those gaps. In
$[a_n,a_{n+1})$ place the increment $v/K_n$ on one atomic edge of each
of the first $K_n$ selected $\eta_n$-gaps, and $-v/K_n$ on one atomic
edge of each of the last $K_n$. Let $d$ be the resulting field, the
$n$-th *pulse* being the part carried by $[a_n,a_{n+1})$.

Fix $\eta<\delta$ and choose $n_0$ with $\eta\le\eta_n$ for
$n\ge n_0$. For $n\ge n_0$ every $\eta$-gap is contained in an
$\eta_n$-gap, and each $\eta_n$-gap used carries a single increment of
norm $\|v\|/K_n\le2^{-n}$; so the $n$-th pulse produces at most $2K_n$
$\eta$-gaps with nonzero primitive, all of norm at most $2^{-n}$. The
finitely many pulses with $n<n_0$ have finite support and hence affect
finitely many $\eta$-gaps, with primitives of norm at most $\|v\|$.
Therefore $(\|P^d_{J'}\|_\infty)_{J'}$ is a bounded $c_0$ family and
$d\in \mathsf H_\eta$. As $\eta<\delta$ was arbitrary, $d\in E_\delta$.

Finally, the partial sums of $d$ define a function on $[a,b)$ which
vanishes at every $a_n$ and attains $v$ at a point of every
$[a_n,a_{n+1})$. Any normalised primitive of $d$ on $J$ restricts to
this function, hence has no limit at $b$ and is not continuous. So
$d\notin \mathsf H_\delta$.
:::

Define

$$
 \operatorname{ind}(\delta)=\begin{cases}\delta,&\delta<\omega,\\
 \delta+1,&\delta\ge\omega,\end{cases}
$$

and for $0\le\gamma\le \operatorname{ind}(\beta)$ put

$$
 Q_\gamma=\bigcap\{\mathsf H_\delta:0<\delta\le\beta,\ \operatorname{ind}(\delta)\le\gamma\},
$$

with the projective topology; the empty intersection is $Z$. Note that
$\operatorname{ind}$ is a bijection from $\{\delta:0<\delta\le\beta\}$ onto an initial
segment of the nonzero countable successor ordinals, and that
$\operatorname{ind}$ never
takes a limit value.

:::{prf:proposition} Transfinite bookkeeping
:label: prop-afs-suc-prop-stages

For every $\gamma\le \operatorname{ind}(\beta)$ one has $s_\gamma^N(Z)=Q_\gamma$, as
canonically topologized spaces. In particular

$$
 s^N_{\operatorname{ind}(\beta)}(Z)=\mathsf H_\beta .
$$ (eq-afs-suc-eq-terminal)
:::

:::{prf:proof}
We argue by transfinite induction on $\gamma$. For $\gamma=0$ we
must show that
$N$ is dense in $Z$, which is {prf:ref}`lem-afs-suc-lem-dense` with
$\delta=0$; thus $s_0^N(Z)=\overline{N}^Z=Z=Q_0$.

Let $\gamma$ be a nonzero limit. No $\delta$ has
$\operatorname{ind}(\delta)=\gamma$, so
$Q_\gamma=\bigcap_{\xi<\gamma}Q_\xi$ with the projective topology,
which is the definition of the limit Solecki stage.

Let $\gamma+1\le \operatorname{ind}(\beta)$. There is exactly one $\delta$ with
$0<\delta\le\beta$ and $\operatorname{ind}(\delta)=\gamma+1$: namely $\delta=\gamma+1$
if $\gamma+1<\omega$, and $\delta=\gamma$ if $\gamma+1\ge\omega$ (then
$\gamma\ge\omega$, and $\gamma\le\beta$ because
$\gamma+1\le \operatorname{ind}(\beta)=\beta+1$). In the first case
$Q_\gamma=\mathsf H_{\delta-1}=E_\delta$ if $\delta>1$ and $Q_0=Z=\mathsf H_0=E_1$ if
$\delta=1$. In the second case, if $\delta$ is a successor then
$Q_\gamma=\mathsf H_{\delta-1}=E_\delta$, since
$\operatorname{ind}(\delta-1)=\gamma$ when
$\delta-1\ge\omega$ and $\operatorname{ind}(\eta)<\omega\le\gamma$ for finite $\eta$;
if $\delta$ is a limit then $\operatorname{ind}(\eta)\le\gamma=\delta$ exactly for
$0<\eta<\delta$, so $Q_\gamma=\bigcap_{0<\eta<\delta}\mathsf H_\eta=E_\delta$.
In all cases, by the inductive hypothesis and
{prf:ref}`prop-afs-suc-prop-canonical`,

$$
 s^N_{\gamma+1}(Z)=s_1^N\bigl(s^N_\gamma(Z)\bigr)
 =s_1^N(E_\delta)=\mathsf H_\delta=Q_\gamma\cap \mathsf H_\delta=Q_{\gamma+1}.
$$

For $\gamma=\operatorname{ind}(\beta)$ all ranks $0<\delta\le\beta$ are activated, and
$\mathsf H_\beta\subseteq \mathsf H_\delta$ for every such $\delta$ by
{prf:ref}`lem-afs-suc-lem-tower`, so $Q_{\operatorname{ind}(\beta)}=\mathsf H_\beta$.
:::

:::{prf:lemma} Endpoint product decomposition
:label: lem-afs-suc-lem-endpoint

The endpoint map $q:\mathsf H_\beta\to X$, $q(\Delta F)=F(\Omega)$, is a
surjective bounded linear map with a bounded linear section, and
$q^{-1}(B)=N$. Consequently

$$
 (\mathsf H_\beta,N)\ \cong\ (\ker q\times X,\ \ker q\times B)
$$

as pairs consisting of a separable Banach space and a Banachable
subspace with its intrinsic topology.
:::

:::{prf:proof}
For $x\in X$ let $F_x$ be $0$ at $0$ and $x$ on $(0,\Omega]$; this is
continuous because $\{0\}$ is clopen in $L$, and
$\|\Delta F_x\|_\beta=\|x\|$. Then $x\mapsto\Delta F_x$ is a bounded
linear section of $q$, and $\mathsf H_\beta=\ker q\oplus\{\Delta F_x:x\in X\}$
topologically. By {eq}`eq-afs-suc-eq-range`, $q^{-1}(B)=N$; the intrinsic
norm on $N$ is equivalent to the product norm under this decomposition.
Indeed, let $C_B$ be the norm of the continuous inclusion $B\to X$,
put $x=F(\Omega)$, and write $F=(F-F_x)+F_x$. Then

$$
 \|F-F_x\|_\infty\leq \|F\|_\infty+C_B\|x\|_B,
 \qquad
 \|F\|_\infty\leq \|F-F_x\|_\infty+C_B\|x\|_B.
$$

Together with the common coordinate $\|x\|_B$, these inequalities show
that $\max(\|F\|_\infty,\|x\|_B)$ and
$\max(\|F-F_x\|_\infty,\|x\|_B)$ define the same Banach topology.
:::

(sec-afs-the-ambient-scalar-test-and-the-exact-value)=
### The ambient scalar test and the exact value

Let $\Delta_\infty(L)\subseteq c_0(\Omega,\mathbb R)$ denote the scalar
continuous-primitive range

$$
 \Delta_\infty(L)=\{\Delta g:g\in C(L,\mathbb R),\ g(0)=0\},
$$

with unrestricted endpoint.

:::{prf:lemma} Scalar section
:label: lem-afs-suc-lem-scalar

Let $u\in B$, $u\ne0$, and let
$J_u:c_0(\Omega,\mathbb R)\to Z$ be the continuous linear map
$(J_ua)_\xi=a_\xi u$. Then

$$
 J_u^{-1}\bigl(N_\beta(B)\bigr)=\Delta_\infty(L).
$$ (eq-afs-suc-eq-scalar)
:::

:::{prf:proof}
If $a=\Delta g$ with $g\in C(L,\mathbb R)$ and $g(0)=0$, then
$F=gu\in C(L,Y)$ satisfies $F(0)=0$, $\Delta F=J_ua$, and
$F(\Omega)=g(\Omega)u\in B$, because $B$ is a linear subspace
containing $u$. Conversely suppose $J_ua=\Delta F$ with
$F\in C(L,Y)$, $F(0)=0$, $F(\Omega)\in B$. Choose a continuous linear
functional $\varphi$ on $Y$ with $\varphi(u)=1$ and put
$g=\varphi\circ F$. Then $g\in C(L,\mathbb R)$, $g(0)=0$, and
$\Delta g=\varphi(J_ua)=a$.
:::

:::{prf:proposition} The exact phantom length
:label: prop-afs-suc-prop-length

Write $\beta=1+\gamma$, so that $\gamma=\beta-1$ for finite $\beta>0$
and $\gamma=\beta$ for infinite $\beta$, and set
$\sigma=\operatorname{ind}(\beta)$, a
countable successor ordinal with $1+\sigma=\beta+1$. Note that
$B\ne0$, since $B$ is dense and proper in $X$.

- (i) If $B$ is $F_\sigma$ in $X$, then
  $\ell_{\mathrm{Ph}}\bigl(Z/N_\beta(B)\bigr)=\sigma+\tfrac12$.
- (ii) If $B$ is $D(\boldsymbol\Pi^0_2)$ but not $F_\sigma$ in $X$, then
  $\ell_{\mathrm{Ph}}\bigl(Z/N_\beta(B)\bigr)=\sigma+\tfrac12+\varepsilon$.
:::

:::{prf:proof}
By {prf:ref}`lem-afs-suc-lem-dense`, $N$ is dense in $Z$, so $Z$ is the
uniform closure $P$ of $N$ and $\mathsf H_0=Z$; all Solecki stages below are
computed in this ambient space. By
{prf:ref}`prop-afs-suc-prop-stages`, $s^N_\sigma(Z)=\mathsf H_\beta$, and by
{prf:ref}`lem-afs-suc-lem-endpoint` the pair $(\mathsf H_\beta,N)$ is a product of
$(X,B)$ with the identical pair $(\ker q,\ker q)$. Hence $N$ has in
$\mathsf H_\beta$ exactly the complexity that $B$ has in $X$, and
$N\ne \mathsf H_\beta$ because $B\ne X$.

(i) Since $B$ is $F_\sigma$ and proper in $X$, the subspace $N$ is
$F_\sigma$ and proper in $\mathsf H_\beta$. By {prf:ref}`lem-afs-fsigmatest`,
$\overline{B_N}^{\mathsf H_\beta}\subseteq N$, so $s^N_{\sigma+1}(Z)=N$ by
{prf:ref}`lem-afs-suc-lem-completion`, while $s^N_\sigma(Z)=\mathsf H_\beta\ne N$. Thus the
cover $Z/N$ has Solecki rank exactly $\sigma+1$, and
{prf:ref}`prop-afs-successortest` applies: the value is
$\sigma+\tfrac12-\varepsilon$ if $N\in\boldsymbol\Sigma^0_{1+\sigma+1}(Z)$ and
$\sigma+\tfrac12$ otherwise.

We exclude the first alternative. Pick $u\in B$, $u\ne0$. By
{prf:ref}`thm-afs-transfinite-summation`(2) the scalar range $\Delta_\infty(L)$ is
$\boldsymbol\Pi^0_{1+\gamma+2}$ and not $\boldsymbol\Sigma^0_{1+\gamma+2}$ in
$c_0(\Omega,\mathbb R)$. This conclusion uses the terminal hardness argument of
{prf:ref}`lem-afs-terminal-complexity`: a continuous convergent-series reduction shows that the
terminal denominator is $\boldsymbol\Pi^0_3$-hard, hence not $D(\boldsymbol\Pi^0_2)$, before
{prf:ref}`thm-cc-complexity`(2a) is applied. Ordinal arithmetic gives

$$
 1+\gamma+2=1+\operatorname{ind}(\beta)+1=1+\sigma+1
$$

both for finite and for infinite $\beta$. If $N$ were
$\boldsymbol\Sigma^0_{1+\sigma+1}$ in $Z$, then by {prf:ref}`lem-afs-suc-lem-scalar` and
continuity of $J_u$ the set $\Delta_\infty(L)=J_u^{-1}(N)$ would be
$\boldsymbol\Sigma^0_{1+\gamma+2}$, a contradiction. Hence
$\ell_{\mathrm{Ph}}(Z/N)=\sigma+\tfrac12$.

(ii) Here $N$ is $D(\boldsymbol\Pi^0_2)$ but not $F_\sigma$ in
$\mathsf H_\beta=s^N_\sigma(Z)$. That complexity makes the next Solecki stage
equal to $N$, as in the proof of {prf:ref}`prop-afs-limittest`,
while $N\ne \mathsf H_\beta$; so again $Z/N$ has Solecki rank exactly
$\sigma+1$. The last assertion of {prf:ref}`prop-afs-successortest`
now gives $\ell_{\mathrm{Ph}}(Z/N)=\sigma+\tfrac12+\varepsilon$.
:::

:::{prf:remark}
:label: rem-afs-suc-rem-lower

The proof of (i) is also an obstruction. For every nonzero $B$ the
suspension $N_\beta(B)$ contains the scalar section
{eq}`eq-afs-suc-eq-scalar`, so it can never realise the lower fractional
value $\sigma+\tfrac12-\varepsilon$ at its terminal stage.
:::

(sec-afs-realization-by-compact-zero-dimensional-incidence-systems)=
### Realization by compact zero-dimensional incidence systems

Let $(K,\mathcal E,s,t)$ be a compact incidence system with $K$ and
$\mathcal E$ compact metrizable and zero-dimensional, and set

$$
 Y=C(\mathcal E,\mathbb R),\qquad B=\partial C(K,\mathbb R),\qquad X=\overline{B}^{\,Y},
$$

where $B$ carries its intrinsic quotient norm
$\|\partial f\|_B=\operatorname{dist}(f,\ker\partial)$. Fix $\beta>0$ countable and define the
compact quotient

$$
 K_\beta=\bigl(K\sqcup(\mathcal E\times L)\bigr)/{\sim},\qquad
 (e,0)\sim s(e),\quad (e,\Omega)\sim t(e),
$$

together with

$$
 S_\beta=\{(\xi,\xi):\xi\le\Omega\}\cup\{(\xi,\xi+1):\xi<\Omega\}
 \subseteq L\times L,\qquad
 \mathcal E_\beta=\mathcal E\times S_\beta ,
$$

and the incidence maps
$s_\beta(e,(\xi,\xi'))=[e,\xi]$, $t_\beta(e,(\xi,\xi'))=[e,\xi']$.
Thus loop edges $(e,(\xi,\xi))$ have both endpoints equal to
$[e,\xi]$, and the edge $(e,(\xi,\xi+1))$ joins $[e,\xi]$ to
$[e,\xi+1]$.

:::{prf:lemma}
:label: lem-afs-suc-lem-zerodim

$K_\beta$ and $\mathcal E_\beta$ are compact metrizable and
zero-dimensional, and $(K_\beta,\mathcal E_\beta,s_\beta,t_\beta)$ is a
compact incidence system.
:::

:::{prf:proof}
The relation $\sim$ is the equivalence relation induced on the compact
metrizable space $M=K\sqcup(\mathcal E\times L)$ by the continuous map
$\phi$ defined on the compact subset
$A=K\sqcup(\mathcal E\times\{0,\Omega\})$ by $\phi=\mathrm{id}$ on $K$,
$\phi(e,0)=s(e)$, and $\phi(e,\Omega)=t(e)$; explicitly it is
$\{(x,x):x\in M\}\cup\{(x,y)\in A\times A:\phi(x)=\phi(y)\}$, a closed
subset
of $M\times M$. Hence $K_\beta$ is compact metrizable.

For zero-dimensionality we exhibit a separating family of clopen sets.
If $0<\xi<\Omega$ and $\zeta<\xi$, the interval $(\zeta,\xi]$ is
clopen in $L$ and disjoint from $\{0\}$ and from $\{\Omega\}$; so for
$U\subseteq\mathcal E$ clopen the set $U\times(\zeta,\xi]$ is a
saturated clopen subset of $M$ and its image in $K_\beta$ is clopen.
These sets separate any two distinct points $[e,\xi]$, $[e',\xi']$
with $0<\xi,\xi'<\Omega$, and separate any such point from any point
of $K$. If $U\subseteq K$ is clopen, then

$$
 U\ \sqcup\ \bigl(s^{-1}(U)\times\{0\}\bigr)
 \ \cup\ \bigl(t^{-1}(U)\times(0,\Omega]\bigr)
$$

is clopen in $M$ ($\{0\}$ is clopen in $L$) and saturated, so its image
is clopen in $K_\beta$; since $K$ is zero-dimensional, these images
separate distinct points of $K$. So $K_\beta$ is zero-dimensional.

$S_\beta$ is closed in $L\times L$: if $(\xi_i,\xi_i+1)\to(a,b)$ with
the $\xi_i$ not eventually equal to $a$, then $\xi_i\nearrow a$, hence
$\xi_i+1\nearrow a$ and $b=a$. Every point $(\xi,\xi+1)$ is isolated in
$S_\beta$, as one sees by intersecting $S_\beta$ with
$(\zeta,\xi]\times(\xi,\xi+1]$ for $\xi>0$ and $\zeta<\xi$;
for $\xi=0$ use $\{0\}\times\{1\}$. Hence $S_\beta$ is
a compact zero-dimensional metrizable space, and so is
$\mathcal E_\beta$. Finally $s_\beta$ and $t_\beta$ are continuous.
:::

:::{prf:lemma} Transport of the pair
:label: lem-afs-suc-lem-range

Write $N_\beta=\partial C(K_\beta,\mathbb R)\subseteq C(\mathcal E_\beta,\mathbb R)$.
Then the restriction map
$g\mapsto\bigl(g(\cdot,(\xi,\xi+1))\bigr)_{\xi<\Omega}$ is an isometric
isomorphism from the space of continuous fields on $\mathcal E_\beta$
vanishing on all loop edges onto $Z=c_0(\Omega,Y)$, and it carries
$N_\beta$ onto $N_\beta(B)$. Moreover it carries the intrinsic norm
$\|\partial F\|_{N_\beta}=\operatorname{dist}(F,\ker\partial)$ to a norm equivalent to
$\|\cdot\|_N$, within the factor $2$ in both directions. In
particular $(C(\mathcal E_\beta,\mathbb R),N_\beta)$ and $(Z,N_\beta(B))$ have
the same canonical stages, intrinsic topologies, and ambient
pointclasses.
:::

:::{prf:proof}
Let $g$ be continuous on $\mathcal E_\beta$ and vanish on the loops.
If infinitely many $\xi$ had $\|g(\cdot,(\xi,\xi+1))\|_\infty>\epsilon$,
compactness would provide a cluster point of the corresponding edges;
by the proof of {prf:ref}`lem-afs-suc-lem-zerodim` any cluster point of
infinitely many distinct successor pairs is diagonal, so $g$ would
have absolute value at least $\epsilon$ at a loop edge. Hence the
restriction map lands in $Z$, and it is isometric and onto because
successor pairs are isolated in $S_\beta$ and a $c_0$ family extends
by $0$ to a continuous field.

Let $F\in C(K_\beta,\mathbb R)$ and $f=F|_K$. Put

$$
 P(e,\xi)=f(s(e))-F([e,\xi])\qquad(e\in\mathcal E,\ \xi\in L).
$$

Then $P$ is continuous on $\mathcal E\times L$, hence defines a
continuous map $L\to Y$; moreover, $P(\cdot,0)=0$ and
$P(\cdot,\Omega)=f\circ s-f\circ t=\partial f\in B$. Since $\partial F$ vanishes
on loops and

$$
 \partial F\bigl(e,(\xi,\xi+1)\bigr)=F([e,\xi])-F([e,\xi+1])
 =P(e,\xi+1)-P(e,\xi),
$$

the field $\partial F$ corresponds to $\Delta P\in N_\beta(B)$. Conversely,
given $P\in C(L,Y)$ with $P(\cdot,0)=0$ and $P(\cdot,\Omega)=\partial f$
for some $f\in C(K,\mathbb R)$, the formula
$F([e,\xi])=f(s(e))-P(e,\xi)$ is compatible with both endpoint
identifications and descends to a continuous $F$ on $K_\beta$ with
$\partial F$ corresponding to $\Delta P$. Hence $N_\beta$ corresponds to
$N_\beta(B)$.

For the norms, note that $\ker\partial$ on $C(K_\beta,\mathbb R)$ consists exactly
of the functions induced by some $i\in\ker\partial\subseteq C(K,\mathbb R)$ and
constant along each ordinal fibre; so $P$ depends only on $\partial F$.
Given $F$ we get
$\|P\|_\infty\le\|f\|_\infty+\|F\|_\infty\le2\|F\|_\infty$ and
$\|P(\cdot,\Omega)\|_B=\operatorname{dist}(f,\ker\partial)\le\|F\|_\infty$, whence
$\|\Delta P\|_N\le2\operatorname{dist}(F,\ker\partial)$ after minimising over
representatives. Conversely, given $\epsilon>0$ choose $f$ representing
its class modulo $\ker\partial$ with
$\|f\|_\infty\le\|P(\cdot,\Omega)\|_B+\epsilon$; the associated $F$
satisfies $\|F\|_\infty\le\|f\|_\infty+\|P\|_\infty$, so
$\operatorname{dist}(F,\ker\partial)\le\|P\|_\infty+\|P(\cdot,\Omega)\|_B+\epsilon
\le2\|\Delta P\|_N+\epsilon$. Thus the identification is an
isomorphism of Banach covers.
:::

We now specify the two base systems. Their only dynamical input
is the bounded-cocycle form of the Gottschalk–Hedlund theorem ({prf:ref}`lem-afs-lim-lem-gh`).

:::{prf:proposition} The two bases
:label: prop-afs-suc-prop-bases

There are compact metrizable zero-dimensional incidence systems
$(K,\mathcal E,s,t)$ with $Y=C(\mathcal E,\mathbb R)$,
$B=\partial C(K,\mathbb R)$, and $X=\overline{B}^{\,Y}$ such that, respectively,

- (i) $B$ is a proper dense $F_\sigma$ subspace of $X$;
- (ii) $B$ is a proper dense subspace of $X$ which is $D(\boldsymbol\Pi^0_2)$ but
  not $F_\sigma$ in $X$.
:::

:::{prf:proof}
For (i), let $K=\mathcal E$ be the $2$-adic integers, set
$s=\mathrm{id}$, and let $t=T$ be translation by a topological
generator.
Fix $x_0\in K$. By the Gottschalk–Hedlund theorem,

$$
 B=\bigcup_{M\in\mathbb N}\bigcap_{n\geq1}
 \left\{g\in Y:\left|\sum_{j=0}^{n-1}g(T^jx_0)\right|\leq M\right\}.
$$

Each set in braces is closed in $Y$, so $B$ is $F_\sigma$. It is not closed: the real parts $f_m$ of the characters of order $2^m$
have $\operatorname{dist}(f_m,\ker\partial)=1$ while $\|\partial f_m\|_\infty\to0$, so the
bounded inverse theorem rules out closedness.

We prove (ii) in detail. First introduce the Banachable test space

$$
 \mathcal H=\left\{x=(x_n)\in c_0:
 y_n:=nx_n\longrightarrow0,\quad
 \sum_{n\geq1}|\delta_n|<\infty\right\},
 \qquad \delta_n=y_n-y_{n-1},\quad y_0=0.
$$ (eq-afs-suc-eq-base-test)

It is a Banach space for the norm

$$
 \|x\|_{\mathcal H}=\|x\|_\infty+\sup_n|y_n|
                         +\sum_n|\delta_n|.
$$

Indeed, a Cauchy sequence converges respectively in $c_0$, $c_0$, and
$\ell^1$ in the three displayed coordinates, and coordinatewise
passage to the limit preserves their defining identities. The
finite-variation condition is $F_\sigma$ in $c_0$, while the condition
that zero is a cluster point of $(y_n)$ is $G_\delta$; on the
finite-variation set the sequence $(y_n)$ converges. Hence
$\mathcal H\in D(\boldsymbol\Pi^0_2)(c_0)$.

The space $\mathcal H$ is not $F_\sigma$ in $c_0$. Otherwise write it
as a union of closed subsets of $c_0$. Baire category in the displayed
Banach norm would give a closed set $F\subseteq c_0$, with
$F\subseteq\mathcal H$, and $h\in\mathcal H$, $r>0$, such that
$h+B_{\mathcal H}(r)\subseteq F$. The truncated sequences

$$
 x_n^{(N)}=\begin{cases}1/n,&n\leq N,\\0,&n>N,
             \end{cases}
$$

have $\|x^{(N)}\|_{\mathcal H}\leq4$ and converge in $c_0$ to
$(1/n)_n\notin\mathcal H$. Thus $(r/8)x^{(N)}\in F-h$ for every $N$,
whereas their $c_0$-limit is outside $\mathcal H$, contradicting the
closedness of $F-h\subseteq\mathcal H$.

Choose distinct odd primes $q_n\geq7$ recursively so that

$$
 \frac{(2n-1)|1-e^{2\pi i/q_n}|}{1+\cos(\pi/q_n)}\leq2^{-n}.
$$ (eq-afs-suc-eq-prime-growth)

This is possible because the left side tends to zero as $q_n\to\infty$.
Put

$$
 \widetilde K=\left(\prod_{n\geq1}\mathbb Z/q_n\mathbb Z\right)\times\mathbb Z/2\mathbb Z,
 \qquad a=((1,1,\ldots),1),\qquad \theta(w)=w+a.
$$

On the quotient formed from the first $N$ prime coordinates and the
last coordinate, $a$ has order $2\prod_{n\leq N}q_n$, the cardinality
of that quotient. Thus every finite-coordinate projection of every
orbit is transitive, and $\theta$ is minimal.

Let

$$
 \xi^+=((0)_n,0),\qquad
 \xi^-=\left(((q_n-1)/2)_n,0\right),
$$

and let $q:\widetilde K\to K$ identify precisely $\xi^+$ and $\xi^-$.
The defining equivalence relation is closed, so $K$ is compact and
metrizable. It is zero-dimensional: a neighbourhood of the identified
class contains the image of a union of clopen neighbourhoods of
$\xi^+$ and $\xi^-$, while away from that class one uses a clopen
neighbourhood disjoint from both points. Put

$$
 \mathcal E=\widetilde K,\qquad s=q,\qquad t=q\circ\theta .
$$

This is a compact zero-dimensional incidence system. Pullback along
$q$ identifies $C(K,\mathbb R)$ with

$$
 X_0=\{F\in C(\widetilde K,\mathbb R):F(\xi^+)=F(\xi^-)\},
$$

and its incidence gradient with

$$
 DF=F-F\circ\theta .
$$

Write $X=\overline{D(X_0)}^{\,\|\cdot\|_\infty}$ inside the ambient space
$Y=C(\mathcal E,\mathbb R)$ of the proposition, and for $g\in X$ put

$$
 Q(g)=\sup_{w\in\widetilde K,\ m\geq1}
       \left|\sum_{j=0}^{m-1}g(\theta^jw)\right|.
$$ (eq-afs-suc-eq-base-birkhoff)

Let $P_N$ be Haar conditional expectation onto the functions depending
only on the first $N$ prime coordinates and the last coordinate. It
commutes with $D$. Translation by $a$ is transitive on this finite
quotient, so $D$ is invertible, modulo the constants, on its mean-zero
functions. Let $L_N$ denote its mean-zero inverse and define the
continuous linear functional

$$
 b_N(g)=(L_NP_Ng)(\xi^+)-(L_NP_Ng)(\xi^-).
$$ (eq-afs-suc-eq-base-descent-functional)

Every member of $X$ has mean zero, so this is well defined.

We claim that

$$
 D(X_0)=\{g\in X:Q(g)<\infty\text{ and }b_N(g)\longrightarrow0\}.
$$ (eq-afs-suc-eq-base-range)

If $g=DF$ with $F\in X_0$, the orbit sums telescope and
$Q(g)<\infty$. Moreover $L_NP_Ng$ differs from $P_NF$ by a constant,
and $P_NF\to F$ uniformly; hence

$$
 b_N(g)=(P_NF)(\xi^+)-(P_NF)(\xi^-)\longrightarrow0.
$$

Conversely, if $Q(g)<\infty$, the Gottschalk–Hedlund theorem supplies
$F\in C(\widetilde K,\mathbb R)$ with $g=DF$. The same calculation gives
$b_N(g)\to F(\xi^+)-F(\xi^-)$; the assumed zero limit therefore puts
$F$ in $X_0$, proving {eq}`eq-afs-suc-eq-base-range`.

For each $m$, the condition $Q(g)\leq m$ is closed in $X$, so
$\{Q<\infty\}$ is $F_\sigma$. On this set the preceding argument shows
that $(b_N(g))$ converges. Consequently its limit is zero exactly when
zero is a cluster point, a $G_\delta$ condition in $X$. Formula
{eq}`eq-afs-suc-eq-base-range` therefore gives

$$
 D(X_0)\in D(\boldsymbol\Pi^0_2)(X).
$$ (eq-afs-suc-eq-base-difference-upper)

It remains to exclude $F_\sigma$. Define

$$
 \varphi_n(z,i)=\cos(2\pi z_n/q_n),\qquad
 \rho_n=\varphi_n(\xi^+)-\varphi_n(\xi^-)
       =1+\cos(\pi/q_n).
$$

For $x\in c_0$, using the notation of {eq}`eq-afs-suc-eq-base-test`, put

$$
 R(x)=\sum_{n\geq1}\frac{\delta_n}{\rho_n}D\varphi_n.
$$ (eq-afs-suc-eq-base-reduction)

Since $\|D\varphi_n\|_\infty\leq|1-e^{2\pi i/q_n}|$ and
$|\delta_n|\leq(2n-1)\|x\|_\infty$, condition
{eq}`eq-afs-suc-eq-prime-growth` makes this series uniformly convergent and
$R:c_0\to X$ continuous. For finitely supported $x$ one has
$\sum_n\delta_n=0$; hence the corresponding finite transfer function
$\sum_n\delta_n\varphi_n/\rho_n$ belongs to $X_0$. Density of the
finitely supported sequences then gives $R(c_0)\subseteq X$.

Conditional expectation annihilates $\varphi_n$ for $n>N$, and thus

$$
 b_N(Rx)=\sum_{n\leq N}\delta_n=Nx_N.
$$ (eq-afs-suc-eq-base-coding)

Furthermore

$$
 Q(Rx)=\sum_{n\geq1}|\delta_n|,
$$ (eq-afs-suc-eq-base-variation)

with both sides allowed to be infinite. If the series on the right is finite, the transfer
function $F_x=\sum_n\delta_n\varphi_n/\rho_n$ converges uniformly. Independence of the product
coordinates and $\operatorname{osc}(\varphi_n)=\rho_n$ give
$\operatorname{osc}(F_x)=\sum_n|\delta_n|$, while minimality gives
$Q(DF_x)=\operatorname{osc}(F_x)$. Conversely, if $Q(Rx)<\infty$, write $Rx=DF$ by the
Gottschalk–Hedlund theorem. The function $P_NF$ differs by a constant from
$\sum_{n\leq N}\delta_n\varphi_n/\rho_n$, and hence

$$
 \sum_{n\leq N}|\delta_n|=\operatorname{osc}(P_NF)\leq\operatorname{osc}(F).
$$

This proves {eq}`eq-afs-suc-eq-base-variation` in the remaining case.

Combining {eq}`eq-afs-suc-eq-base-range`, {eq}`eq-afs-suc-eq-base-coding`, and
{eq}`eq-afs-suc-eq-base-variation` yields the exact continuous reduction

$$
 R^{-1}(D(X_0))=\mathcal H.
$$

Since $\mathcal H$ is not $F_\sigma$ in $c_0$, the range $D(X_0)$ is
not $F_\sigma$ in $X$. Together with
{eq}`eq-afs-suc-eq-base-difference-upper`, this proves (ii). In both cases
the range is Banachable for its intrinsic quotient norm, dense in its
closure by definition, and proper because it is not closed in (i) and
not $F_\sigma$ in (ii).
:::

:::{prf:theorem}
:label: thm-afs-suc-thm-successor-halves

Let $\alpha$ be a nonzero countable successor ordinal. Then there are
compact incidence systems $(K',\mathcal E',s',t')$ with $K'$ and
$\mathcal E'$ compact metrizable and zero-dimensional such that,
writing $N'=\partial C(K',\mathbb R)$ and $P'=\overline{N'}^{\,\|\cdot\|_\infty}$ inside
$C(\mathcal E',\mathbb R)$,

$$
 \ell_{\mathrm{Ph}}(P'/N')=\alpha+\tfrac12,\qquad\text{respectively}\qquad
 \ell_{\mathrm{Ph}}(P'/N')=\alpha+\tfrac12+\varepsilon .
$$
:::

:::{prf:proof}
Let $\beta$ be the unique ordinal with $0<\beta$ and
$\operatorname{ind}(\beta)=\alpha$,
namely $\beta=\alpha$ if $\alpha<\omega$ and $\beta=\alpha-1$ if
$\alpha\ge\omega$. Choose the base system of
{prf:ref}`prop-afs-suc-prop-bases`(i), respectively (ii), and let
$(K',\mathcal E',s',t')=(K_\beta,\mathcal E_\beta,s_\beta,t_\beta)$;
it has the stated properties by {prf:ref}`lem-afs-suc-lem-zerodim`. By
{prf:ref}`lem-afs-suc-lem-range` the pair $(P',N')$ is isomorphic, as a
Banach cover of a separable Banach space, to $(Z,N_\beta(B))$ — here
$P'=Z$ because $N_\beta(B)$ is dense in $Z$ by
{prf:ref}`lem-afs-suc-lem-dense`. Now apply
{prf:ref}`prop-afs-suc-prop-length`, with
$\sigma=\operatorname{ind}(\beta)=\alpha$.
:::

(sec-afs-af-algebras-and-the-constant-quintuple)=
### AF algebras and the constant quintuple

:::{prf:corollary}
:label: cor-afs-suc-cor-af

Let $\mu$ be a nonzero countable successor ordinal. Then there are
separable unital $2$-subhomogeneous AF algebras $A$ with standard AF
diagonals $D\subseteq A$ such that

$$
 \ell(A,D)=\Delta_5\bigl(\mu+\tfrac12\bigr),\qquad\text{respectively}
 \qquad\ell(A,D)=\Delta_5\bigl(\mu+\tfrac12+\varepsilon\bigr).
$$

In particular $d(A)=q(A)=\mu+\tfrac12$, respectively
$\mu+\tfrac12+\varepsilon$.
:::

:::{prf:proof}
Choose a compact metrizable zero-dimensional incidence system
$(K',\mathcal E',s',t')$, with $N'=\partial C(K',\mathbb R)$ and
$P'=\overline{N'}^{\,\|\cdot\|_\infty}$, as follows. If $\mu=1$, take one
of the two base systems of {prf:ref}`prop-afs-suc-prop-bases`. There
$N'$ is a proper dense subspace of $P'$ which is $F_\sigma$,
respectively $D(\boldsymbol\Pi^0_2)$ and not $F_\sigma$; since the
scale carries no lower fractional symbol at the base $0$, the
specification of the phantom length recalled in
[](#sec-afs-definitions) gives
$\ell_{\mathrm{Ph}}(P'/N')=\tfrac12$, respectively $\tfrac12+\varepsilon$. If $\mu\ge2$,
write $\mu=1+\alpha$ with $\alpha$ a nonzero countable successor
ordinal — take $\alpha=\mu-1$ if $\mu<\omega$ and $\alpha=\mu$
otherwise — and take for $(K',\mathcal E',s',t')$ the corresponding
system of {prf:ref}`thm-afs-suc-thm-successor-halves`, so that
$\ell_{\mathrm{Ph}}(P'/N')=\alpha+\tfrac12$, respectively
$\alpha+\tfrac12+\varepsilon$. In both cases write $x$ for this residual
value, so that

$$
 1+x=\mu+\tfrac12,\qquad\text{respectively}\qquad 1+x=\mu+\tfrac12+\varepsilon,
$$

by the left-addition convention $1+(\alpha+i)=(1+\alpha)+i$ of the
scale.

Now let $(e_n)$ be a sequence in
$\mathcal E'$ which is dense in every tail — such a sequence exists
because $\mathcal E'$ is compact metrizable — and let
$A=A_{s',t'}$, $D=D_{s',t'}$ be as in {eq}`eq-afs-boundaryalgebra`.
Then $A$ is separable and unital, and it is $2$-subhomogeneous because
it is a subalgebra of $C(K')\oplus\prod_nM_2$. Since $K'$ is compact
metrizable and zero-dimensional, $A$ is AF by
{prf:ref}`lem-afs-boundaryaf`, and the finite-dimensional subalgebras
constructed there may be taken with the coordinate diagonals, so
$(A,D)$ is a standard AF pair; by {prf:ref}`prop-afs-boundary-cartan-model` it is a Cartan pair with principal
amenable equivalence-relation groupoid $G$, hence a C*-diagonal.
Its first bounded-real residual is canonically isomorphic to $P'/N'$
as a Polish cover by {prf:ref}`lem-afs-boundary-cocycle-sequences`
and {prf:ref}`lem-afs-boundary-cocycle-first-stage`.

In either case $\ell_{\mathrm{Ph}}(P'/N')=x>0$, so
$N'\ne P'$ and hence $Z^1_b(G,\mathbb R)\ne B^1(G,\mathbb R)$; by the
definition of $\rho$ in [](#sec-afs-definitions) and the
identification just recalled,

$$
 \rho(G)=1+\ell_{\mathrm{Ph}}(P'/N')=1+x,
$$

which is $\mu+\tfrac12$, respectively $\mu+\tfrac12+\varepsilon$.

Since $D$ is a C*-diagonal and $A$ is nuclear,
{prf:ref}`prop-afs-inputs`(ii) gives $d=\rho=1+x>1$;
part (iii) gives the displayed constant quintuples.
{prf:ref}`cor-afs-direct-incidence-fell`, applied to the same compact
incidence system, gives Fell AF realisations with the same value.
:::

:::{prf:remark}
:label: rem-afs-suc-rem-scope

For $\mu=1$ the suspension is not needed: the two base systems of
{prf:ref}`prop-afs-suc-prop-bases` themselves have residual lengths
$\tfrac12$ and $\tfrac12+\varepsilon$, giving the values $\tfrac32$ and
$\tfrac32+\varepsilon$. At the base $0$ the scale carries no lower
fractional symbol, so no ambient additive test is required there.
Thus {prf:ref}`cor-afs-suc-cor-af` realises
$\Delta_5(v)$ for $v=\mu+\tfrac12$ and $v=\mu+\tfrac12+\varepsilon$ at every
nonzero countable successor base $\mu$. Nonzero limit bases require
the construction in
[](#sec-afs-limitfrac). The lower fractional values are ruled
out by {prf:ref}`thm-afs-lowerexclusion`;
{prf:ref}`rem-afs-suc-rem-lower` explains the obstruction within this
suspension construction.
{prf:ref}`cor-afs-direct-incidence-fell` supplies Fell AF
realisations directly from these incidence systems.
:::

(sec-afs-limitfrac)=
## Fractional realisations at limit bases

At a limit base the two upper half-step values require a different
construction. For each nonzero countable limit ordinal $\lambda$ we
build a compact zero-dimensional incidence system of phantom length
$\lambda+\tfrac12$. Identifying two points of its vertex space gives a
second system of length $\lambda+\tfrac12+\varepsilon$. The diagonal boundary
algebras of [](#sec-afs-realizations) are separable unital
$2$-subhomogeneous AF algebras, and the comparisons of
{prf:ref}`prop-afs-inputs` make all five Cartan coordinates equal.

We work over the real scalars and use the notation of
[](#sec-afs-periodic). For continuous maps $s,t:E\to K$, with
$K$ compact metrizable, put

$$
 \partial f=f\circ s-f\circ t,\qquad I=\ker\partial,\qquad
 N=\partial C(K,\mathbb R),\qquad \|\partial f\|_N=\operatorname{dist}(f,I).
$$

Let $P$ be the uniform closure of $N$, and write
$H_\alpha=s_\alpha^N(P)$ for its canonically topologized Solecki
stages. We repeatedly use {prf:ref}`lem-afs-suc-lem-completion`: the successor
stage $H_{\alpha+1}$ is the closure of $N$ in the Banach space
$(V_\alpha,p_{\alpha+1})$ obtained from the gauge of the closure of an
intrinsic ball in $H_\alpha$. We also use the Solecki formula
{eq}`eq-afs-solecki` and the ambient classes of [](#sec-afs-definitions).

(sec-afs-lim-sec-gauges)=
### Compact incidence relations and their canonical gauges

Let $K$ be a compact metrizable space and let $F\subseteq K^2$ be a
compact reflexive symmetric relation. We apply the setup of
[](#sec-afs-periodic) with $E=F$ and with $s,t:F\to K$ the two
coordinate projections, so that the boundary operator is

$$
 T_Ff(x,y)=f(x)-f(y).
$$

To keep the dependence on $F$ visible we write

$$
 I_F=\ker T_F,\qquad
 N_F=T_FC(K,\mathbb R),\qquad
 P_F=\overline{N_F}^{\,C(F,\mathbb R)},\qquad
 \|T_Ff\|_{N_F}=\operatorname{dist}(f,I_F),
$$

and $H_\alpha=s_\alpha^{N_F}(P_F)$, with $H_0=P_F$. Thus $N_F$ is a
separable Banachable dense subspace of the separable Banach space $P_F$,
every successor stage carries its canonical Polish vector-space topology,
and every limit stage carries the projective topology.

An arbitrary compact incidence system can be reduced to this notation when
computing a gradient pair. First pass to the compact image of its endpoint
map in $K^2$; gradients and their uniform limits descend through this
compact quotient. Adding the transpose relation and the diagonal changes
neither the intrinsic pair nor its uniform norm.

{prf:ref}`lem-dlc-inc-lem-path-gauge` applies here because $K$ is compact metrizable and $F$ is
compact, reflexive, and symmetric: the gauge $p_1$ of $\overline{B_{N_F}}^{\,P_F}$ is half the
supremum of the path sums of $c\in P_F$ along $F$, both sides possibly infinite.

:::{prf:remark}
:label: rem-afs-lim-rem-discontinuous-potential

The bounded Borel primitive used in the proof of
{prf:ref}`lem-dlc-inc-lem-path-gauge` determines the gauge of the closed intrinsic
ball through uniform approximation. This gauge can differ from the
quotient norm of a continuous primitive.
:::

(sec-afs-lim-sec-relations)=
### The relation iteration at successor and limit stages

Define increasing compact reflexive symmetric relations on $K$ by

$$
 Q_0=\overline{\operatorname{Eq}(F)},\qquad
 Q_{\beta+1}=\overline{\operatorname{Eq}(Q_\beta)},\qquad
 Q_\lambda=\overline{\textstyle\bigcup_{\beta<\lambda}Q_\beta}
 \quad(\lambda\text{ a nonzero limit}).
$$ (eq-afs-lim-eq-relation-recursion)

All closures here are in $K^2$. A continuous function invariant
under $F$ is invariant under every $Q_\beta$, and conversely,
so their kernels $I_F$ agree. We can consequently identify the
abstract intrinsic space $C(K,\mathbb R)/I_F$ in all these pairs.

:::{prf:proposition} The tower represented by compact relations
:label: prop-afs-lim-prop-relation-tower

For every countable $\beta$, the canonical norm on
$H_{\beta+1}$, restricted to $N_F$, is

$$
 p_{\beta+1}(T_Ff)
   =\frac12\sup_{(x,y)\in Q_\beta}|f(x)-f(y)|.
$$ (eq-afs-lim-eq-relation-norm)

The identification on continuous gradients extends to an isomorphism

$$
 H_{\beta+1}\ \cong\
 P_{Q_\beta}
 :=\overline{T_{Q_\beta}C(K,\mathbb R)}^{\,C(Q_\beta,\mathbb R)},
$$ (eq-afs-lim-eq-relation-tower)

where the norm on the right is one half of its uniform norm.
For $\beta<\gamma$, the inclusion of canonical stages corresponds
to restriction from $Q_\gamma$ to $Q_\beta$.
:::

:::{prf:proof}
Apply {prf:ref}`prop-dlc-inc-prop-relation-tower` to the same compact relation $F$.
The recursion {eq}`eq-afs-lim-eq-relation-recursion`, invariant kernel,
and intrinsic quotient norm agree with those in that proposition,
which proves {eq}`eq-afs-lim-eq-relation-norm` and
{eq}`eq-afs-lim-eq-relation-tower`, including the restriction maps.

We record the limit-stage identities from its proof because they are
used in the constructions below. Let $B$ be the intrinsic closed unit
ball of $N_F$ and put $C_\alpha=\overline{B}^{\,H_\alpha}$. For a nonzero
countable limit $\lambda$ and $h\in H_\lambda$,

$$
 h\in C_\lambda
 \ \Longleftrightarrow\
 h\in C_\alpha\ \text{for all }\alpha<\lambda
 \ \Longleftrightarrow\
 \sup_{\alpha<\lambda}p_{\alpha+1}(h)\leq1.
$$ (eq-afs-lim-eq-limit-ball)

Here the first equivalence uses the projective topology and the
second uses the closed unit balls of the successor gauges. Scaling
gives the extended gauge

$$
 p_{\lambda+1}(h)=\sup_{\alpha<\lambda}p_{\alpha+1}(h),
 \qquad h\in H_\lambda,
$$ (eq-afs-lim-eq-limit-gauge)

allowing $+\infty$.
:::

:::{prf:corollary}
:label: cor-afs-lim-cor-compatible

Let $\lambda$ be a nonzero countable limit. Every $h\in H_\lambda$
determines compatible functions $c_\beta\in P_{Q_\beta}$,
$\beta<\lambda$. On the equivalence relation

$$
 Q_{<\lambda}=\bigcup_{\beta<\lambda}Q_\beta
$$

they define a real cocycle $c$, continuous on each $Q_\beta$,
and

$$
 \sup_{\beta<\lambda}p_{\beta+1}(h)
       =\tfrac12\sup_{Q_{<\lambda}}|c|.
$$ (eq-afs-lim-eq-compatible-bound)
:::

:::{prf:proof}
Compatibility follows from the last assertion of
{prf:ref}`prop-afs-lim-prop-relation-tower`. The union is transitive:
two composable pairs belong to some common $Q_\beta$, and their
composite belongs to $Q_{\beta+1}$, still below $\lambda$.
Given a composable triple of pairs in the union, choose one stage
containing all three. The cocycle identity follows there by
uniform approximation by continuous gradients. The displayed
identity is {eq}`eq-afs-lim-eq-relation-norm` and
{eq}`eq-afs-lim-eq-limit-gauge`.
:::

(sec-afs-lim-sec-ordinal)=
### Ordinal blocks as explicit factors

For a nonzero countable ordinal $a$, put $K_a=[0,\omega^a]$
with its order topology. For $0\leq\eta\leq a$, let
$B_\eta^{a}$ be the union of the squares of the closed intervals

$$
 [\omega^\eta\rho,\omega^\eta(\rho+1)]\cap K_a,
 \qquad \omega^\eta\rho\leq\omega^a.
$$ (eq-afs-lim-eq-ordinal-blocks)

We include the final interval when it is a singleton.
In particular $B_0^a$ consists of the diagonal together with
the adjacent ordinal pairs and their reverses.

:::{prf:lemma} Block identities
:label: lem-afs-lim-lem-blocks

Each $B_\eta^a$ is a compact reflexive symmetric relation.
For $\eta<a$,

$$
 \overline{\operatorname{Eq}(B_\eta^a)}
       =B_{\eta+1}^a,
$$ (eq-afs-lim-eq-block-successor)

and for nonzero limit $\eta\leq a$,

$$
 \overline{\textstyle\bigcup_{\xi<\eta}B_\xi^a}=B_\eta^a.
$$ (eq-afs-lim-eq-block-limit)

Moreover $B_a^a=K_a^2$.
Consequently the forced relations for $F=B_0^a$ are

$$
 Q_\beta=B_{\min\{a,\,1+\beta\}}^a.
$$ (eq-afs-lim-eq-block-q)
:::

:::{prf:proof}
All intervals in {eq}`eq-afs-lim-eq-ordinal-blocks` are closed.
To check closedness of their union of squares, consider a convergent
sequence of pairs in these squares and their block indices $\rho_j$.
A subsequence either has constant block index or has strictly
increasing block indices. Such a subsequence exists because the
ordinals admit no infinite strictly decreasing sequence.
The first case has its limit in the same closed square.
In the second case, both endpoints of the indexed blocks converge
to the same ordinal, namely the supremum of their left endpoints.
Both entries of the limit pair are that ordinal, so the pair lies
on the diagonal. Metrizability now gives closedness. Reflexivity
and symmetry are immediate.

To compute the generated equivalence relation, consecutive
$\omega^\eta$-blocks meet at one endpoint. A finite chain of
these blocks moves through only finitely many successive block
indices. The maximal such chains of indices have order type
$\omega$, beginning at indices $\omega\kappa$.
Their corresponding components are

$$
 [\omega^{\eta+1}\kappa,\omega^{\eta+1}(\kappa+1)),
$$

intersected with $K_a$, with a final endpoint treated as a singleton.
More explicitly, every two points strictly below the right endpoint
belong to finitely many consecutive $\omega^\eta$-blocks, and
are therefore equivalent. No finite chain crosses the missing
limit endpoint into the next such half-open interval.
The closure of each component square is its closed
$\omega^{\eta+1}$-block square. The same compactness argument
as above shows that taking their union adds no off-diagonal
pairs beyond $B_{\eta+1}^a$. This proves
{eq}`eq-afs-lim-eq-block-successor`.

For the limit identity, the finer block relations are contained
in $B_\eta^a$. Inside a fixed $\omega^\eta$-block, any two
points strictly below its right endpoint have offsets less than
$\omega^\xi$ for some $\xi<\eta$, since
$\omega^\eta=\sup_{\xi<\eta}\omega^\xi$.
The block's left endpoint is a multiple of $\omega^\xi$, so
the two points belong to a common $\omega^\xi$-block.
The right endpoint is a limit of points below it.
Thus the union of the finer relations is dense in every
closed $\omega^\eta$-block square, proving
{eq}`eq-afs-lim-eq-block-limit`.
Finally $B_a^a$ contains the square of the entire interval.
Induction using {eq}`eq-afs-lim-eq-block-successor` and
{eq}`eq-afs-lim-eq-block-limit` gives {eq}`eq-afs-lim-eq-block-q`;
at a nonzero limit $\beta$, $1+\beta=\beta$.
:::

:::{prf:lemma} Continuous staircase functions
:label: lem-afs-lim-lem-staircase

Let $\gamma$ be a countable ordinal, and put $\eta=1+\gamma$ and
$a=\eta+1$.
For every positive integer $k$, there is a continuous
$f:K_a\to[0,1]$ such that

$$
 f(0)=0,\qquad f(\omega^a)=1,\qquad
 \operatorname{osc}_{B_\eta^a}f\leq k^{-1}.
$$ (eq-afs-lim-eq-staircase)
:::

:::{prf:proof}
Set

$$
 f(x)=\frac1k\sum_{j=0}^{k-1}
              \mathbf 1_{(\omega^\eta j,\,\omega^a]}(x).
$$

Each indicated final segment is clopen: its first possible point
is the successor of $\omega^\eta j$, and its complementary
initial segment is also open in the ordinal topology.
Thus $f$ is continuous and has the asserted endpoint values.
A closed $\omega^\eta$-block contains at most one of the
displayed jumps. The jump at its left endpoint occurs immediately
after that endpoint; the jump associated to its right endpoint
occurs outside the block. Hence its oscillation is at most $1/k$.
:::

(sec-afs-lim-sec-products)=
### Products of compact incidence systems

:::{prf:lemma} Product relations
:label: lem-afs-lim-lem-product-relations

Let $Z_n$ be compact metrizable spaces and $F_n\subseteq Z_n^2$
compact reflexive symmetric relations. Put $K=\prod_{n\geq1}Z_n$.
Let $F\subseteq K^2$ consist of the diagonal and all pairs that
agree outside one coordinate $n$, with that coordinate pair in $F_n$.
Then $F$ is compact. If $Q_\beta$ and $Q_\beta^{(n)}$
are their respective forced iterations, then

$$
 Q_\beta=\prod_{n\geq1}Q_\beta^{(n)}
 \quad\text{for every countable }\beta.
$$ (eq-afs-lim-eq-product-relations)
:::

:::{prf:proof}
Choose bounded compatible metrics on $Z_n$ and the usual product
metric with weights $2^{-n}$. Each single-coordinate relation
is closed. For a sequence of pairs with changing coordinate tending
to infinity, the distance between its entries tends to zero, so
every limit belongs to the diagonal. This proves compactness.

Finite paths in $F$ change finitely many coordinates, in each of
which their endpoints are $F_n$-equivalent. Conversely any such
finite-coordinate collection of paths can be concatenated.
Taking closures in the product topology gives

$$
 \overline{\operatorname{Eq}(F)}
       =\prod_n\overline{\operatorname{Eq}(F_n)}.
$$

For arbitrary compact reflexive symmetric $R_n\subseteq Z_n^2$,
one likewise has

$$
 \overline{\operatorname{Eq}(\textstyle\prod_nR_n)}
       =\prod_n\overline{\operatorname{Eq}(R_n)}.
$$

One inclusion follows by coordinate projection. For the reverse
inclusion, approximate only finitely many coordinates of a desired
pair by endpoints of finite $R_n$-paths, leave all other
coordinates unchanged, and pad the finitely many paths by diagonal
steps to a common length. This gives a path in $\prod_nR_n$.
Finally, for increasing coordinate relations indexed below a limit,
closure of their union commutes with this product: a basic product
neighbourhood imposes only finitely many coordinate requirements,
which can all be met at one sufficiently late stage.
Transfinite induction proves {eq}`eq-afs-lim-eq-product-relations`.
:::

:::{prf:lemma} A bounded cocycle on a minimal action
:label: lem-afs-lim-lem-gh

Let a countable group $\Gamma$ act minimally by homeomorphisms
on a compact metrizable space $X$. Every bounded continuous
real cocycle for this action is a continuous coboundary.
:::

:::{prf:proof}
This is a special case of
{prf:ref}`thm-renault-bounded-cocycles`; the transformation groupoid
has open range and source maps. A scalar proof is short.
For a cocycle $b(g,x)$, form the skew action

$$
 g\cdot(x,u)=(gx,u+b(g,x))
$$

on $X\times\mathbb R$. A bounded orbit has compact closure,
which contains a nonempty minimal compact invariant subset $Z$.
The projection of $Z$ is all of $X$ by minimality of the
base action. If a fibre of $Z$ contains two distinct heights
with difference $e$, then $Z$ intersects its vertical
translate $Z+e$. Both are minimal invariant compact sets,
so they are equal. Repeated translation contradicts compactness
when $e\ne0$. Thus every fibre is a singleton. The compact
projection $Z\to X$ is a homeomorphism; its continuous graph
function $f$ satisfies $b(g,x)=f(gx)-f(x)$.
:::

:::{prf:theorem} The product realisation criterion
:label: thm-afs-lim-thm-product-criterion

Let $\lambda$ be a nonzero countable limit ordinal. Suppose
the $Z_n$ in {prf:ref}`lem-afs-lim-lem-product-relations` are Cantor
spaces and satisfy the following conditions.

- (1) For each $n$, $Q_{\beta_n}^{(n)}=Z_n^2$ at some
  $\beta_n<\lambda$.
- (2) There are ordinals $\gamma_n<\lambda$ increasing cofinally
  to $\lambda$, and continuous functions
  $f_n:Z_n\to[0,1]$ attaining both endpoints, such that
  $\operatorname{osc}_{Q_{\gamma_n}^{(n)}}f_n\leq2^{-n}$.

For the resulting compact product incidence relation $F$,

$$
 \ell_{\mathrm{Ph}}(P_F/N_F)=\lambda+\tfrac12.
$$ (eq-afs-lim-eq-product-half)

More precisely, $N_F\ne H_\lambda$, and its intrinsic closed
unit ball is closed in $H_\lambda$. Its intrinsic norm is
exactly the supremum of the earlier canonical gauges.
:::

:::{prf:proof}
Write $N=N_F$. The first assumption and the product formula
imply $Q_\lambda=K^2$. Consequently $I_F$ consists of the
constants, and

$$
 \|T_Ff\|_N=\tfrac12\operatorname{osc}_K f.
$$ (eq-afs-lim-eq-intrinsic-oscillation)

For $m\geq1$, let $T_m$ be the compact relation consisting
of pairs agreeing after coordinate $m$.
By the first assumption $T_m\subseteq Q_{\kappa_m}$
for some $\kappa_m<\lambda$.

First suppose $h\in H_\lambda$ and its earlier gauges are
uniformly bounded. By {prf:ref}`cor-afs-lim-cor-compatible`, it
determines a bounded cocycle $c$ on $Q_{<\lambda}$.
Choose a minimal odometer homeomorphism of each Cantor space
$Z_n$. Independent powers in finitely many coordinates give
a minimal action of $\Gamma=\bigoplus_{n\geq1}\mathbb Z$ on $K$.
The graph of every group element lies in some $T_m$, so

$$
 b(g,x)=c(gx,x)
$$

is a bounded continuous action cocycle. Continuity is checked
separately for each $g$, using continuity of $c$ on a
single $Q_{\kappa_m}$. {prf:ref}`lem-afs-lim-lem-gh` supplies
a continuous $f$ with $c(gx,x)=f(gx)-f(x)$.

We must verify equality beyond these action arrows.
For each fixed $m$ and $x$, the finite-prefix subgroup orbit
is dense in the fibre $T_mx$. Continuity on
$T_m\subseteq Q_{\kappa_m}$ therefore gives
$c(y,x)=f(y)-f(x)$ for every $(y,x)\in T_m$.
For an arbitrary $(x,y)\in Q_\beta=\prod_nQ_\beta^{(n)}$,
let $y^{(m)}$ agree with $y$ in the first $m$ coordinates
and with $x$ afterwards. Then

$$
 (x,y^{(m)})\in T_m\cap Q_\beta,\qquad
 (x,y^{(m)})\longrightarrow(x,y).
$$

These approximations remain in the *same* compact relation
$Q_\beta$. Continuity there yields
$c(x,y)=f(x)-f(y)$. Therefore $h\in N$.

In particular, if every earlier gauge of $h$ is at most $1$,
then $|c|\leq2$. Since $Q_{<\lambda}$ is dense in
$Q_\lambda=K^2$, the continuous primitive satisfies
$\operatorname{osc} f\leq2$. Thus $h\in B_N$.
Conversely each element of $B_N$ has all earlier gauges at
most $1$. Formula {eq}`eq-afs-lim-eq-limit-ball` proves that
$B_N$ itself is closed in $H_\lambda$. It also proves
the exact supremum formula for its norm.

It remains to produce an element of $H_\lambda\setminus N$.
Let $u_n=T_F(f_n\circ\pi_n)$, where $\pi_n:K\to Z_n$
is the coordinate projection. For every fixed $\beta<\lambda$,
eventually $\beta\leq\gamma_n$, and then the product relation
formula gives

$$
 p_{\beta+1}(u_n)
  =\tfrac12\operatorname{osc}_{Q_\beta^{(n)}}f_n
  \leq2^{-n-1}.
$$

Hence $\sum_nu_n$ converges in every earlier successor stage
and therefore in the complete projective space $H_\lambda$.
Call its sum $h$.
Choose $x_n,y_n\in Z_n$ with $f_n(x_n)=1$ and $f_n(y_n)=0$.
Put $x=(x_n)_n$, and let $y^{(m)}$ have coordinates $y_n$
for $n\leq m$ and $x_n$ afterwards.
Evaluation on the pair $(x,y^{(m)})\in T_m$ is continuous at
one earlier stage. Evaluating the convergent series there gives

$$
 c(x,y^{(m)})=\sum_{n\le m}\bigl(f_n(x_n)-f_n(y_n)\bigr)=m.
$$

Thus its cocycle is unbounded and cannot have a continuous
primitive on compact $K$. In particular $h\notin N$.

We have proved that $\overline{B_N}^{\,H_\lambda}=B_N\subseteq N$ and
that $N\neq H_\lambda$. By {prf:ref}`lem-afs-fsigmatest` the former
says exactly that $N$ is $F_\sigma$, hence
$N\in\boldsymbol\Sigma^0_2(H_\lambda)$; so $N$ is a proper dense $F_\sigma$
subspace of $H_\lambda$. Since $H_\beta\supseteq H_\lambda\neq N$
for every $\beta<\lambda$, no earlier stage terminates. The
phantom-length specification of [](#sec-afs-definitions),
in the form recorded in {prf:ref}`prop-afs-limittest`,
therefore gives {eq}`eq-afs-lim-eq-product-half`.
:::

(sec-afs-lim-sec-all-limits)=
### Every nonzero countable limit admits an incidence half-step

:::{prf:theorem} Half-step values at all countable limits
:label: thm-afs-lim-thm-all-limit-halves

For every nonzero countable limit ordinal $\lambda$, there
exist a Cantor space $K$ and a compact reflexive symmetric
incidence relation $F\subseteq K^2$ such that

$$
 \ell_{\mathrm{Ph}}(P_F/N_F)=\lambda+\tfrac12.
$$

In these examples $I_F=\mathbb R1$, $H_{\lambda+1}=N_F$,
and the intrinsic closed unit ball of $N_F$ is already closed
in $H_\lambda$.
:::

:::{prf:proof}
Choose an increasing cofinal sequence $\gamma_n<\lambda$
and put

$$
 \eta_n=1+\gamma_n,\qquad a_n=\eta_n+1,\qquad
 Z_n=[0,\omega^{a_n}]\times2^{\mathbb N}.
$$ (eq-afs-lim-eq-factors)

Every $a_n<\lambda$, since $\lambda$ is a nonzero limit;
the same is true of $\gamma_n+1$.
Each $Z_n$ is compact metrizable, zero-dimensional, and has
no isolated points, hence is a Cantor space.
Define its compact relation by

$$
 F_n=\{((x,u),(y,v)):(x,y)\in B_0^{a_n}\}.
$$ (eq-afs-lim-eq-factor-relation)

The Cantor coordinates are unrestricted, including when $x=y$.
Taking generated equivalence relations, closures, and increasing
limit unions therefore commutes with this unrestricted factor.
By {prf:ref}`lem-afs-lim-lem-blocks`,

$$
 Q_\beta^{(n)}
   =B_{\min\{a_n,\,1+\beta\}}^{a_n}
       \times(2^{\mathbb N})^2.
$$ (eq-afs-lim-eq-factor-q)

In particular $Q_{\gamma_n+1}^{(n)}=Z_n^2$.
Apply {prf:ref}`lem-afs-lim-lem-staircase` with $k=2^n$, and
pull the resulting function back to $Z_n$. It takes values
in $[0,1]$, attains both endpoints, and its oscillation on
$Q_{\gamma_n}^{(n)}$ is at most $2^{-n}$.
All hypotheses of {prf:ref}`thm-afs-lim-thm-product-criterion`
hold. Its conclusion proves the theorem, including the
assertions about the terminal ball and the next stage.
:::

:::{prf:remark} Product geometry
:label: rem-afs-lim-rem-scope

The product construction couples the coordinates through a minimal
action at the limit. Its terminal directions have $\ell_1$ geometry,
as shown in {prf:ref}`prop-afs-terminal-ellone`; the contrasting
$c_0$-wedge calculation is {prf:ref}`prop-afs-cofinal-c0`.
The boundary construction of [](#sec-afs-realizations)
transports the incidence value to an AF algebra with the initial
shift $1+\lambda=\lambda$. We next refine the terminal class to
realise $\lambda+\tfrac12+\varepsilon$.
:::

(sec-afs-limref-section)=
### A hyperplane refinement at a nonzero limit

The product construction has a useful additional feature: a uniformly
bounded sequence of genuine coboundaries converges to zero in the limit
topology while retaining a fixed difference between the values of its
potentials at two distinguished points. Identifying those two points
converts the
terminal additive class into the proper difference class. The
identification is made in the vertex space, so the resulting range is
again an incidence range.

We first isolate the functional-analytic argument. Throughout this
subsection a Banachable subspace carries its specified separable Banach
topology, rather than the generally weaker topology induced from its
ambient space. All vector spaces and linear maps are real. The letter
$M$ denotes the ambient intrinsic range, which in the application is the
coboundary space $N_F$ of the product system, and $N$ denotes the
hyperplane cut out inside it.

:::{prf:lemma} Refinement by a hyperplane
:label: lem-afs-limref-hyperplane

Let $M$ be a dense Banachable subspace of a separable Banach space $P$,
and write

$$
 H_\beta=s_\beta^M(P).
$$

Let $\lambda$ be a nonzero countable limit ordinal. Assume that

- (1) $M\ne H_\lambda$, and the closed intrinsic unit ball $B_M$
  is closed in $H_\lambda$;
- (2) $L:M\to\mathbb R$ is a continuous linear functional, and there
  are $u_n\in M$ with

  $$
        L(u_n)=1,\qquad
        C:=\sup_n\|u_n\|_M<\infty,\qquad
        u_n\longrightarrow0\quad\text{in }H_\lambda;
  $$
- (3) there are continuous linear maps
  $L_j:H_\lambda\to\mathbb R$ such that
  $L_j(m)\to L(m)$ for every $m\in M$.

Put $N=\ker L$, with the norm inherited from $M$. Then $N$ is
dense in $P$, and, with equality of their canonical Polish topologies,

$$
 s_\beta^N(P)=H_\beta\qquad(0\leq\beta\leq\lambda).
$$ (eq-afs-limref-towers)

In $H_\lambda$, the subspace $N$ belongs to
$D(\boldsymbol\Pi^0_2)$ and does not belong to
$\boldsymbol\Sigma^0_2$. Moreover

$$
 s_{\lambda+1}^N(P)=N,\qquad
 \ell_{\mathrm{Ph}}(P/N)=\lambda+\tfrac12+\varepsilon .
$$ (eq-afs-limref-length)
:::

:::{prf:proof}
The space $N$ is a closed hyperplane in $M$, hence is a separable
Banach space. Set $a=1+\|L\|C$. For $m\in M$, define

$$
 n_{m,k}=m-L(m)u_k\in N.
$$ (eq-afs-limref-correction)

Then

$$
 \|n_{m,k}\|_M\leq a\|m\|_M,\qquad
 n_{m,k}\longrightarrow m\quad\text{in }H_\lambda.
$$ (eq-afs-limref-correction-bounds)

In particular, $N$ is dense in $M$ for the topology induced from
$P$, and therefore dense in $P$.

For the common intrinsic-ball construction of
{prf:ref}`lem-afs-suc-lem-completion`, write

$$
 C_B(V)=\overline{B_B}^{\,V},\qquad
 {\mathcal V}_B(V)=\bigcup_{r>0}rC_B(V).
$$ (eq-afs-limref-finite-hull)

The closure of $B$ in the gauge norm is $s_1^B(V)$ with its
canonical topology.

We prove {eq}`eq-afs-limref-towers` by transfinite induction. The zero
stage was just established. Suppose that $\beta<\lambda$ and that
the two $\beta$-th stages agree as topological vector spaces.
Take their common space to be $H_\beta$, and abbreviate

$$
 C_M=\overline{B_M}^{\,H_\beta},\qquad
 C_N=\overline{B_N}^{\,H_\beta}.
$$

The inclusion $B_N\subseteq B_M$ and
{eq}`eq-afs-limref-correction-bounds` give

$$
 C_N\subseteq C_M\subseteq aC_N.
$$ (eq-afs-limref-ball-comparison)

Indeed, each $m\in B_M$ is an $H_\beta$-limit of elements of
$aB_N$, and we can then take its closure. Consequently the two
finite-gauge spaces in {eq}`eq-afs-limref-finite-hull` coincide, and their
gauges $p_M,p_N$ satisfy

$$
 p_M\leq p_N\leq a p_M.
$$ (eq-afs-limref-gauge-comparison)

It remains to compare the closures of the two intrinsic spaces in
this common finite-gauge space.

Since $\lambda$ is a limit and $\beta<\lambda$, we have
$\beta+1<\lambda$. The convergence $u_k\to0$ in $H_\lambda$
therefore implies convergence to zero in $H_{\beta+1}$.
The latter space is precisely the $p_M$-closure of $M$.
Thus, for every $m\in M$, the corrections
{eq}`eq-afs-limref-correction` converge to $m$ in the $p_M$-norm.
It follows that $N$ is dense in $M$ for this norm. Using
{eq}`eq-afs-limref-gauge-comparison`, the $p_N$-closure of $N$
is the $p_M$-closure of $M$, with equivalent norms. This proves
the successor step, including the canonical topologies.
At a limit stage, the two intersections and their projective
topologies agree. The induction proves {eq}`eq-afs-limref-towers`.

We now work in the common limit space $H_\lambda$.
By the first hypothesis,

$$
 C_M(H_\lambda)=B_M,\qquad
 {\mathcal V}_M(H_\lambda)=M,
$$ (eq-afs-limref-old-terminal-hull)

with its intrinsic norm. The same correction argument still yields

$$
 C_N(H_\lambda)\subseteq B_M\subseteq
 aC_N(H_\lambda).
$$ (eq-afs-limref-terminal-balls)

Hence ${\mathcal V}_N(H_\lambda)=M$, and its canonical norm is
equivalent to $\|\cdot\|_M$. In this norm $N=\ker L$ is closed,
so the successor description gives
$s_{\lambda+1}^N(P)=N$.

The first hypothesis also gives the explicit $F_\sigma$ presentation
$M=\bigcup_{r=1}^{\infty}rB_M$ in $H_\lambda$. Define

$$
 G=\bigcap_{r=1}^{\infty}\ \bigcap_{j=1}^{\infty}\
     \bigcup_{k\geq j}
     \{h\in H_\lambda:|L_k(h)|<1/r\}.
$$ (eq-afs-limref-cluster-test)

This is a $G_\delta$ set. On $M$, the sequence $L_k(m)$
converges to $L(m)$, so it has zero as a cluster value exactly
when $L(m)=0$. Therefore

$$
 N=M\cap G\in D(\boldsymbol\Pi^0_2)(H_\lambda).
$$ (eq-afs-limref-difference-class)

To show that $N$ is not $F_\sigma$, recall the closed-ball test
of {prf:ref}`lem-afs-fsigmatest`: a Banachable subspace $B$
of a Fréchet space $V$ is $F_\sigma$ in $V$ if and only if
$\overline{B_B}^{\,V}\subseteq B$.
Choose $m\in M$ with $L(m)=1$. The sequence $m-u_k$
belongs to $N$, is bounded in its intrinsic norm, and converges
to $m$ in $H_\lambda$. Since $m\notin N$, the closed-ball test
excludes an $F_\sigma$ representation of $N$.
Finally $H_\lambda\ne M$ implies $H_\lambda\ne N$, and by
{eq}`eq-afs-limref-towers` no stage below $\lambda$ terminates either.
Together with {eq}`eq-afs-limref-difference-class`, the phantom-length
specification of [](#sec-afs-definitions), in the form recorded
in {prf:ref}`prop-afs-limittest`, gives
exactly the value in {eq}`eq-afs-limref-length`.
:::

:::{prf:remark}
:label: rem-afs-limref-limit-essential

The proof uses the convergence of the correcting sequence in every
successor stage below $\lambda$. At the terminal successor this
convergence is no longer available: the finite-gauge space is $M$
with its intrinsic norm, on which $L(u_k)=1$ precludes convergence
to zero. This is precisely why the towers agree through the limit
but separate at the following successor.
:::

(sec-afs-limref-product)=
### The two distinguished points in the product construction

We apply {prf:ref}`lem-afs-limref-hyperplane` to the product incidence
construction of {prf:ref}`thm-afs-lim-thm-all-limit-halves`. We record all data
needed for this application. Keep the notation of
{eq}`eq-afs-lim-eq-factors` and {eq}`eq-afs-lim-eq-factor-relation`: a strictly
increasing sequence $(\gamma_n)$ cofinal in the nonzero countable limit
$\lambda$, the ordinals $a_n=(1+\gamma_n)+1<\lambda$, the Cantor factors

$$
 Z_n=[0,\omega^{a_n}]\times2^{\mathbb N},\qquad
 K=\prod_{n\geq1}Z_n,
$$ (eq-afs-limref-product-space)

and the compact reflexive symmetric relation $F\subseteq K^2$
consisting of the single-coordinate moves of
{eq}`eq-afs-lim-eq-factor-relation` together with the diagonal. In
accordance with [](#sec-afs-periodic) we write

$$
 \partial f(x,y)=f(x)-f(y),\quad
 M=\partial C(K,\mathbb R)=N_F,\quad
 P=\overline{M}^{\,C(F,\mathbb R)}=P_F.
$$ (eq-afs-limref-old-pair)

The invariant continuous functions are constant, and by
{eq}`eq-afs-lim-eq-intrinsic-oscillation` the intrinsic
norm of $\partial f$ is

$$
 \|\partial f\|_M
   =\operatorname{dist}(f,\mathbb R1)
   =\tfrac12\operatorname{osc}_K(f).
$$ (eq-afs-limref-oscillation)

The product calculation represents each element of the limit stage
$H_\lambda$ by a compatible family of continuous functions on the
increasing compact relations $Q_\beta$, $\beta<\lambda$;
this is {prf:ref}`cor-afs-lim-cor-compatible`.
The field on each $Q_\beta$ belongs to the uniform closure of the
continuous gradients. These fields satisfy the cocycle identities
wherever these are defined. The topology is exactly projective
uniform convergence on these relations, and by
{eq}`eq-afs-lim-eq-limit-gauge` and {eq}`eq-afs-lim-eq-compatible-bound`
the finite gauge is

$$
 p(h)=\tfrac12\sup_{\beta<\lambda}
                  \|h|_{Q_\beta}\|_\infty .
$$ (eq-afs-limref-limit-gauge)

The bounded-cocycle argument of
{prf:ref}`thm-afs-lim-thm-product-criterion` proves

$$
 \{h\in H_\lambda:p(h)<\infty\}=M,\qquad
 p(\partial f)=\tfrac12\operatorname{osc}(f).
$$ (eq-afs-limref-bounded-equality)

In particular the intrinsic balls of $M$ are closed in
$H_\lambda$, and $H_\lambda\ne M$.

Fix $w_n\in2^{\mathbb N}$, and choose the points

$$
 v_0=((0,w_n))_{n\geq1},\qquad
 v_1=((\omega^{a_n},w_n))_{n\geq1}.
$$ (eq-afs-limref-points)

For $j\geq1$, let $v_1^{(j)}$ agree with $v_1$ in the first
$j$ coordinates and with $v_0$ in all other coordinates.
Then $v_1^{(j)}\to v_1$. Define

$$
 L(\partial f)=f(v_1)-f(v_0)
        =(\partial f)(v_1,v_0).
$$ (eq-afs-limref-endpoint-functional)

This is well defined by {eq}`eq-afs-limref-oscillation`, and
$|L(m)|\leq2\|m\|_M$.
The pair $(v_1^{(j)},v_0)$ belongs to some $Q_{\kappa_j}$ with
$\kappa_j<\lambda$: only finitely many coordinates change, and
the closure tower of each of these factors becomes the full square
before $\lambda$. Consequently

$$
 L_j(h)=h(v_1^{(j)},v_0)\qquad(h\in H_\lambda)
$$ (eq-afs-limref-finite-evaluations)

is a continuous linear functional on $H_\lambda$. For $m=\partial f$,
continuity of $f$ gives
$L_j(m)=f(v_1^{(j)})-f(v_0)\to L(m)$.

We now give the correcting sequence explicitly, using the staircase of
{prf:ref}`lem-afs-lim-lem-staircase` for the parameters $\gamma_n$ and
$k=2^n$, transported to $Z_n$: on the ordinal factor put

$$
 f_n(\xi,w)=\frac1{2^n}\sum_{r=0}^{2^n-1}
      {\mathbf 1}_{[\omega^{1+\gamma_n}r+1,\,
                       \omega^{a_n}]}(\xi).
$$ (eq-afs-limref-steps)

Each interval in {eq}`eq-afs-limref-steps` is clopen in
$[0,\omega^{a_n}]$, since its left endpoint is a successor.
Thus $f_n$ is continuous, takes values in $[0,1]$, and has
values zero and one at the two endpoints. Regard $f_n$ as a
function on $K$ through the $n$-th coordinate, and set

$$
 u_n=\partial f_n.
$$ (eq-afs-limref-small-sequence)

Then

$$
 \|u_n\|_M=\tfrac12,\qquad L(u_n)=f_n(v_1)-f_n(v_0)=1.
$$ (eq-afs-limref-sequence-norm)

At level $\gamma_n$, a factor block has ordinal length
$\omega^{1+\gamma_n}$; the oscillation of $f_n$ on any such
closed block is at most $2^{-n}$. Hence, for each fixed
$\beta<\lambda$, once $\beta\leq\gamma_n$,

$$
 \|u_n|_{Q_\beta}\|_\infty\leq2^{-n}.
$$ (eq-afs-limref-smallness)

This proves $u_n\to0$ in $H_\lambda$. All three hypotheses of
{prf:ref}`lem-afs-limref-hyperplane` have now been verified. Notice that the
functional $L$ is not continuous on $H_\lambda$: the sequence
{eq}`eq-afs-limref-small-sequence` witnesses this directly. Its continuous
finite-prefix approximations {eq}`eq-afs-limref-finite-evaluations` are
essential in the $G_\delta$ test.

(sec-afs-limref-af)=
### Identifying the points and passing to an AF algebra

Let $q:K\to K^\sharp$ be the quotient identifying precisely $v_0$
and $v_1$, and leaving every other point unchanged. The equivalence
relation is closed, so $K^\sharp$ is compact and metrizable. It is
also zero-dimensional. Indeed, a saturated open neighbourhood of
the class $\{v_0,v_1\}$ contains the union of two clopen
neighbourhoods of $v_0,v_1$, chosen inside that open set; the union
is saturated. At any other point one chooses a clopen neighbourhood
disjoint from $\{v_0,v_1\}$. Their quotient images form a clopen
base. Pullback identifies

$$
 C(K^\sharp,\mathbb R)
   \cong\{f\in C(K,\mathbb R):f(v_0)=f(v_1)\}.
$$ (eq-afs-limref-quotient-functions)

Keep the old compact edge space $E=F$, but replace the endpoint
maps by

$$
 s^\sharp(x,y)=q(x),\qquad t^\sharp(x,y)=q(y).
$$ (eq-afs-limref-new-incidence)

Equations {eq}`eq-afs-limref-endpoint-functional` and
{eq}`eq-afs-limref-quotient-functions` give

$$
 \partial_{s^\sharp,t^\sharp}C(K^\sharp,\mathbb R)
       =\ker L=N
       \quad\text{inside }C(F,\mathbb R),
$$ (eq-afs-limref-exact-range)

where $\partial_{s^\sharp,t^\sharp}g(x,y)=g(q(x))-g(q(y))$.
The correction argument shows that its uniform closure is still
$P$. Its intrinsic norm is the inherited oscillation norm:
the quotient incidence has only constant invariant continuous
functions, and pullback preserves suprema and infima.
Thus the identification preserves the Banachable pairs and their
intrinsic topologies.

:::{prf:corollary}
:label: cor-afs-limref-incidence-refined

For every nonzero countable limit ordinal $\lambda$, the compact
zero-dimensional incidence system
$(K^\sharp,F,s^\sharp,t^\sharp)$ above satisfies

$$
 \ell_{\mathrm{Ph}}\left(
 \frac{\overline{\partial_{s^\sharp,t^\sharp}C(K^\sharp,\mathbb R)}}
 {\partial_{s^\sharp,t^\sharp}C(K^\sharp,\mathbb R)}
 \right)=\lambda+\tfrac12+\varepsilon.
$$ (eq-afs-limref-incidence-value)
:::

:::{prf:proof}
Apply {prf:ref}`lem-afs-limref-hyperplane`, using
{eq}`eq-afs-limref-bounded-equality`,
{eq}`eq-afs-limref-finite-evaluations`, and
{eq}`eq-afs-limref-sequence-norm`–{eq}`eq-afs-limref-smallness`, and then
use {eq}`eq-afs-limref-exact-range`.
:::

We now pass to the diagonal boundary algebras of
[](#sec-afs-realizations). Choose a sequence $(e_j)$ in $F$
every tail of which is dense, and let

$$
 A^\sharp=A_{s^\sharp,t^\sharp},\qquad
 D^\sharp=D_{s^\sharp,t^\sharp}
$$

be the algebra {eq}`eq-afs-boundaryalgebra` and its diagonal, formed for
the incidence system $(K^\sharp,F,s^\sharp,t^\sharp)$ and this sequence.
Write $A_\lambda$ and $D_\lambda$ for the corresponding algebra and
diagonal formed from the system $(K,F,s,t)$ of
{prf:ref}`thm-afs-lim-thm-all-limit-halves`, before the two vertices are identified.
Both are separable and unital.

Projection onto the $C(K^\sharp)$ coordinate is onto: for
$f\in C(K^\sharp)$ take the exact diagonal boundary sequence. Its
kernel consists precisely of the matrix sequences converging to zero.
Thus

$$
 0\longrightarrow c_0(\mathbb N,M_2)
 \longrightarrow A^\sharp
 \longrightarrow C(K^\sharp)\longrightarrow0
$$ (eq-afs-limref-boundary-extension)

is exact. To justify the asserted representation list, let $z_n$ be the
central projection supported at the $n$-th matrix coordinate. In an
irreducible representation each $z_n$ acts as $0$ or $1$. If some
$z_n$ acts as $1$, the representation factors through
$z_nA^\sharp\cong M_2$ and is the $n$-th coordinate representation.
If every $z_n$ acts as $0$, the representation annihilates the
finite-support matrices, hence all of $c_0(\mathbb N,M_2)$, and factors through
$C(K^\sharp)$ as a character. Therefore $A^\sharp$ is
$2$-subhomogeneous. The same argument applies to $A_\lambda$.

Since $K^\sharp$ and $K$ are compact metrizable and zero-dimensional,
{prf:ref}`lem-afs-boundaryaf` shows that $A^\sharp$ and $A_\lambda$ are
AF. The finite-dimensional presentations in
{prf:ref}`lem-afs-boundaryaf` also show that $D^\sharp$ and $D_\lambda$
are standard AF diagonals. By {prf:ref}`prop-afs-boundary-cartan-model`, each pair
has principal amenable equivalence-relation groupoid. The Cartan and
standard-diagonal properties can also be checked directly.
Entrywise diagonal expectation is a faithful conditional expectation
onto the diagonal;
coordinate matrix units normalise it and, together with its diagonal
elements, generate the algebra; maximal abelianness follows
coordinatewise; and the finite-dimensional presentation used in
{prf:ref}`lem-afs-boundaryaf` restricts to the standard diagonals at each
stage.

By {prf:ref}`lem-afs-boundary-cocycle-sequences`
and {prf:ref}`lem-afs-boundary-cocycle-first-stage`, the first bounded-real residual of
the Weyl groupoid $G^\sharp$ of $(A^\sharp,D^\sharp)$ is canonically
isomorphic to
$\overline{\partial_{s^\sharp,t^\sharp}C(K^\sharp,\mathbb R)}/
\partial_{s^\sharp,t^\sharp}C(K^\sharp,\mathbb R)=P/N$,
as a Banach cover; this dictionary is used at fractional values in
[](#sec-afs-successorfrac). It is nonzero by
{prf:ref}`cor-afs-limref-incidence-refined`, so
$Z^1_b(G^\sharp,\mathbb R)\neq B^1(G^\sharp,\mathbb R)$ and the definition of $\rho$
in [](#sec-afs-definitions) and {eq}`eq-afs-limref-incidence-value`
give

$$
 \rho(G^\sharp)=1+\ell_{\mathrm{Ph}}(P/N)=\lambda+\tfrac12+\varepsilon,
$$ (eq-afs-limref-rho-value)

because left addition of $1$ fixes a nonzero limit ordinal and its
formal fractional refinements. Since $D^\sharp$ is a C*-diagonal,
nuclearity and {prf:ref}`prop-afs-inputs`(ii) give
$d(A^\sharp)=\rho(G^\sharp)$. The same computation with
{prf:ref}`thm-afs-lim-thm-all-limit-halves` in place of
{prf:ref}`cor-afs-limref-incidence-refined` gives
$d(A_\lambda)=\rho(G_\lambda)=\lambda+\tfrac12$. Thus the refinement
imposes no additional ordinal shift.

Both values exceed $1$, so {prf:ref}`prop-afs-inputs`(iii)
gives the constant quintuples and $q=d$. The unpolarized algebras
$A_\lambda$ and $A_\lambda^\sharp$ are the boundary models just
computed. {prf:ref}`cor-afs-direct-incidence-fell` gives Fell AF
models directly from the same incidence systems, preserving these values.

:::{prf:corollary} Both fractional limit values in the AF class
:label: cor-afs-limref-af-realization

For every nonzero countable limit ordinal $\lambda$, there are
separable unital $2$-subhomogeneous AF algebras $A_\lambda$ and
$A_\lambda^\sharp$, with standard AF diagonals $D_\lambda$ and
$D_\lambda^\sharp$, such that

$$
 \ell(A_\lambda,D_\lambda)=\Delta_5\!\left(\lambda+\tfrac12\right),
 \qquad
 \ell(A_\lambda^\sharp,D_\lambda^\sharp)
     =\Delta_5\!\left(\lambda+\tfrac12+\varepsilon\right).
$$

In particular, $d(A_\lambda)=q(A_\lambda)=\lambda+\tfrac12$ and
$d(A_\lambda^\sharp)=q(A_\lambda^\sharp)=\lambda+\tfrac12+\varepsilon$.
:::

:::{prf:proof}
For the first pair use {prf:ref}`thm-afs-lim-thm-all-limit-halves` and
the boundary construction {eq}`eq-afs-boundaryalgebra` before
identifying the two points; for the second use
{prf:ref}`cor-afs-limref-incidence-refined` and the same construction
after the identification. The AF, unital, and $2$-subhomogeneous
assertions and the standard AF diagonals were proved above, as were
the two absolute values $d(A_\lambda)=\lambda+\tfrac12$ and
$d(A_\lambda^\sharp)=\lambda+\tfrac12+\varepsilon$ and the constancy of the
quintuples. {prf:ref}`thm-la-afs-rigidity` gives $q=d$ in both cases.
:::

:::{prf:theorem}
:label: thm-la-afs-realizations

For every $v\in\mathcal F$ there are a separable unital $2$-subhomogeneous AF Fell
algebra $A$ and a standard AF diagonal $D$ of $A$ with
$\ell(A,D)=\Delta_5(v)$; in particular
$\ell_{\operatorname{aut}}(A)=\ell_{\operatorname{Aut}}(A)=v$.
:::

:::{prf:proof}
Let $v\in\mathcal F$, say $v=\alpha+\tfrac12$ or
$v=\alpha+\tfrac12+\varepsilon$ with $0<\alpha<\omega_1$. If $\alpha$ is a
successor, apply {prf:ref}`cor-afs-suc-cor-af` with $\mu=\alpha$; if
$\alpha$ is a limit, apply {prf:ref}`cor-afs-limref-af-realization` with
$\lambda=\alpha$. In both cases the resulting algebra is separable,
unital, and $2$-subhomogeneous, the diagonal is a standard AF diagonal,
and $\ell(A,D)=\Delta_5(v)$; in particular $d(A)=q(A)=v$. Apply
{prf:ref}`cor-afs-direct-incidence-fell` to the compact incidence
system used in that construction. This directly gives a
$2$-subhomogeneous Fell AF algebra with the same standard-diagonal
quintuple, without a new scalar presentation of the resulting algebra.
:::

*Proof summary.* A compact incidence system consists of compact metrizable
spaces $K$ and $E$ with continuous maps $s,t\colon E\to K$. Its incidence gradients
$\partial f=f\circ s-f\circ t$, for $f\in C(K,\mathbb{R})$, form a separable Banach
space $N$ with the quotient norm of $C(K,\mathbb{R})/\ker\partial$, inside its
uniform closure $P$ in $C(E,\mathbb{R})$. Choosing a sequence $(e_n)$ that is
dense in every tail of $E$, one forms the boundary algebra of the pairs
$(f,(a_n))\in C(K)\oplus\prod_nM_2$ for which $a_n$ is asymptotically the diagonal
matrix with entries $f(s(e_n))$ and $f(t(e_n))$; with its diagonal it is a Cartan
pair whose first derivation residual is $P/N$ ({prf:ref}`prop-afs-boundary-cartan-model`
and {prf:ref}`prop-afs-boundary-derivations`). When $K$ is zero-dimensional the algebra is AF and
$2$-subhomogeneous, and its diagonal is a standard AF diagonal. Over a nonzero
successor base one suspends a zero-dimensional incidence system along an
ordinal interval $[0,\omega^\beta]$ and computes every canonical Solecki stage of
the suspended cover through the gauges of the closures of intrinsic balls; two base
systems, one built from the translation of the $2$-adic integers by a topological
generator, whose coboundaries form an $F_\sigma$ subspace by the Gottschalk–Hedlund
theorem, give the two upper fractional values, and an ambient scalar test rules out
the lower one. Over a nonzero limit base $\lambda$, a product of ordinal blocks
cofinal in $\lambda$ has phantom length $\lambda+\tfrac12$, and identifying two of
its vertices gives $\lambda+\tfrac12+\varepsilon$. Separating the sources from the
targets of the incidence relation yields Fell algebras with the same residual. Since
the values exceed $1$, {prf:ref}`thm-la-afs-rigidity` makes the quintuple
constant.

(sec-afs-limits)=
## Incidence obstructions and the lower fractional values

We now examine how the geometry of incidence operators interacts
with the terminal tests of [](#sec-afs-periodic). Terminally
small sequences provide an obstruction, while abstract operator ranges
show the role of the incidence structure in the lower exclusion.

(sec-afs-terminal-c0)=
### Terminally small sequences and additive exclusion

The following obstruction distinguishes the geometry of
directions that become small in a canonical stage from the Banach
space structure of the whole denominator. Its descriptive-set-theoretic
input is {prf:ref}`lem-dlc-inc-lem-regularization`.

The first assertion of {prf:ref}`thm-afs-terminal-c0` is also
{prf:ref}`thm-dlc-inc-thm-terminal`, which is proved there by a category argument. The Banach-space
proof below explains its relation to the geometry of operator ranges.

:::{prf:definition}
:label: def-afs-terminal-c0

Let $N$ be a separable Banach space continuously and injectively
included in a separable Fréchet space $Y$. A
*terminally small $c_0$-sequence in $Y$* is a sequence
$(u_n)$ in $N$ such that $\|u_n\|_N=1$,

$$
 \sum_n p(u_n)<\infty
 \quad\text{for every continuous seminorm }p\text{ on }Y,
$$

and, for some $C<\infty$ and every finitely supported real sequence $a$,

$$
 \left\|\sum_n a_nu_n\right\|_N\leq C\sup_n|a_n|.
$$ (eq-afs-terminal-c0-upper)

For a dense Banachable pair $(P,N)$ and $H_\alpha=s_\alpha^N(P)$,
“at stage $\alpha$” means that $Y=H_\alpha$ with its canonical
topology.
:::

:::{prf:theorem} The terminal $c_0$-obstruction
:label: thm-afs-terminal-c0

Under the hypotheses of {prf:ref}`def-afs-terminal-c0`, the
existence of a terminally small $c_0$-sequence implies
$N\notin\boldsymbol\Sigma^0_3(Y)$. In particular, $N$ is neither $F_\sigma$
nor $D(\boldsymbol\Pi^0_2)$ in $Y$.
:::

:::{prf:proof}
For $a\in\ell^\infty$, define

$$
 \Phi(a)=\sum_n a_nu_n\quad\text{in }Y.
$$

The seminorm summability and completeness of $Y$ make this a
continuous linear map $\ell^\infty\to Y$. On each cube
$G_r=[-r,r]^{\mathbb N}$ it is continuous for the product topology:
the finite partial sums converge uniformly for every seminorm.
Estimate {eq}`eq-afs-terminal-c0-upper` also shows that
$\Phi(c_0)\subseteq N$ and that $\Phi:c_0\to N$ is bounded.

Suppose $N\in\boldsymbol\Sigma^0_3(Y)$. The additive Vaught-transform
regularization, whose proof uses Baire
category in the intrinsic topology of $N$, gives a
$G_\delta$ set $F\subseteq Y$ and $\rho>0$ such that

$$
 B_N(\rho)\subseteq F\subseteq N.
$$

Put $r=\rho/(2C)$, $G=G_r$, and $D=(\Phi|_G)^{-1}(F)$.
This is a $G_\delta$ subset of $G$ containing every finitely
supported point of $G$. For $b\in G$, the compact box

$$
 G_b=G\cap(b+G)
   =\prod_n[\max(-r,b_n-r),\min(r,b_n+r)]
$$

has nondegenerate factors containing zero. Its finitely supported
points belong to $D$ and are dense, so $D\cap G_b$ is comeager
in $G_b$. The same argument in $G_b-b$ shows that
$(b+D)\cap G_b$ is comeager in $G_b$. Choose a point in their
intersection. Since $\Phi$ is linear and $F\subseteq N$, this
gives $\Phi(b)\in N$. Scaling proves
$\Phi(\ell^\infty)\subseteq N$.

Viewed as a map $\ell^\infty\to N$, $\Phi$ has closed graph:
both a limit in $N$ and the image of a limit in $\ell^\infty$
give the same limit in $Y$. Thus it is bounded. Grothendieck's
theorem makes every bounded operator from $\ell^\infty$ into a
separable Banach space weakly compact.
For completeness, $\ell^\infty$ is a Grothendieck space, so the
adjoint of such an operator takes weak-star convergent sequences
to weakly convergent sequences. The dual unit ball of the
separable target is weak-star compact metrizable; its adjoint
image is therefore relatively weakly sequentially compact.
By the Eberlein–Šmulian theorem and Gantmacher's theorem the operator is
weakly compact. Hence $\Phi|_{c_0}:c_0\to N$ is weakly compact.
The Dunford–Pettis property of $c_0$ then implies
$\|\Phi(e_n)\|_N\to0$, since $(e_n)$ is weakly null. This contradicts $\Phi(e_n)=u_n$ and
$\|u_n\|_N=1$.
:::

:::{prf:corollary} Tests at the terminal and preceding stages
:label: cor-afs-terminal-c0-tests

Let $(P,N)$ be a dense Banachable pair. A terminally small
$c_0$-sequence at stage $\alpha$ excludes the residual values
$\alpha+\tfrac12$ and $\alpha+\tfrac12+\varepsilon$, and also
$\alpha+\tfrac12-\varepsilon$ when this symbol is defined.
More specifically, if $\sigma=\beta+1$ is a countable successor,
then

$$
 \ell_{\mathrm{Ph}}(P/N)=\sigma+\tfrac12-\varepsilon
 \quad\Longrightarrow\quad N\in\boldsymbol\Sigma^0_3(H_\beta).
$$ (eq-afs-lower-predecessor-sigma3)

Thus a terminally small $c_0$-sequence at the preceding stage
$\beta$ already excludes this lower fractional candidate.
:::

:::{prf:proof}
Every listed fractional value requires $N$ to be $F_\sigma$ or
$D(\boldsymbol\Pi^0_2)$ in $H_\alpha$, contrary to
{prf:ref}`thm-afs-terminal-c0`. For
{eq}`eq-afs-lower-predecessor-sigma3`, the exact lower fractional
value gives $N\in\boldsymbol\Sigma^0_{1+\sigma+1}(P)$.
{prf:ref}`cor-cc-relativize`, applied at stage $\beta$, gives
$N\in\boldsymbol\Sigma^0_3(H_\beta)$, since
$1+\sigma+1=1+\beta+2$. Apply {prf:ref}`thm-afs-terminal-c0` once more.
:::

For absolute derivation lengths, apply the defining left shift
{eq}`eq-afs-ddef`. Positive equality gives the corresponding automorphism
exclusion. {prf:ref}`thm-afs-lowerexclusion` obtains the required
terminally small sequences from the geometry of the incidence
completion.

:::{prf:remark} Ambient smallness and weak convergence
:label: rem-afs-terminal-weak

Ambient summability is compatible with intrinsic weak Cauchy
behaviour, as the following example shows. Let $T:c_0\to c_0$ be
given by $T(x)_k=x_k-x_{k+1}$. It is injective with dense range,
and $T^{**}$ annihilates the constant sequence in $\ell^\infty$. Set

$$
 x^{(m)}=\sum_{k=1}^m e_k+
       \sum_{j=1}^{m-1}(1-j/m)e_{m+j}.
$$

Then $\|x^{(m)}\|_\infty=1$ and
$\|Tx^{(m)}\|_\infty=1/m$, while $(x^{(m)})$ is weakly Cauchy
and has weak-star limit the constant sequence $1$ in $c_0^{**}$.
In $N=T(c_0)$ with transported norm, the sequence
$Tx^{(2^n)}$ is normalised and summable in the ambient norm,
but is not intrinsically weakly null. Differences of a weakly
Cauchy sequence are weakly null; the sequence itself need not be.
:::

(sec-afs-cofinal-c0)=
### The cofinal-sum obstruction

The preceding criterion makes precise why a compact wedge of
independent components cannot replace the product constructions.

:::{prf:proposition} Cofinal $c_0$-sums
:label: prop-afs-cofinal-c0

Let $(P_n,N_n)$ be dense Banachable pairs such that

$$
 P=c_0\text{-}\bigoplus_nP_n,\qquad
 N=c_0\text{-}\bigoplus_n(N_n,\|\cdot\|_{N_n})
$$

is a continuously included dense Banachable pair, with the
supremum norms. Let $\lambda$ be a nonzero countable limit.
Suppose there are ordinals $\gamma_n<\lambda$ increasing
cofinally to $\lambda$ such that
$N_n\ne s_{\gamma_n+1}^{N_n}(P_n)$ for every $n$.
Then $N$ has a terminally small $c_0$-sequence at stage
$\lambda$, and in particular neither limit fractional value
$\lambda+\tfrac12$ nor $\lambda+\tfrac12+\varepsilon$ occurs.
If additionally each coordinate tower terminates at some
$\theta_n<\lambda$, then $\ell_{\mathrm{Ph}}(P/N)=\lambda+1$.
:::

:::{prf:proof}
The inclusion of $N_n$ in the Banach space
$s_{\gamma_n+1}^{N_n}(P_n)$ has proper dense range, so it is
not bounded below. Choose $u_n\in N_n$ with
$\|u_n\|_{N_n}=1$ and canonical gauge
$p_{\gamma_n+1}^{(n)}(u_n)\leq2^{-n}$.
Write $\iota_n$ for coordinate inclusion. Splitting off one
coordinate is a finite product of pairs; canonical Solecki
stages commute with this product. The intrinsic unit ball is a
product of the two balls, and the gauge of its closure is
the maximum of the two gauges. Thus

$$
 p_{\eta+1}(\iota_nu_n)=p_{\eta+1}^{(n)}(u_n).
$$

For fixed $\eta<\lambda$ and all sufficiently large $n$,
monotonicity of the gauges gives
$p_{\eta+1}(\iota_nu_n)\leq2^{-n}$.
Every continuous seminorm of the projective space $H_\lambda$
is bounded by a multiple of one earlier successor gauge.
Consequently $(\iota_nu_n)$ is summable for every such seminorm.
Its intrinsic norm is one, and the intrinsic norm of a finite
linear combination is $\sup_n|a_n|$. This proves the first
assertion by {prf:ref}`thm-afs-terminal-c0`.

Under the additional termination hypothesis, every coordinate
of an element of $H_\lambda$ belongs to $N_n$, and its intrinsic
norm is continuous on $H_\lambda$: project to the coordinate
stage $\theta_n$. Membership in $N$ is therefore precisely

$$
 \bigcap_{j\geq1}\bigcup_M\bigcap_{n\geq M}
       \{z\in H_\lambda:\|z_n\|_{N_n}\leq1/j\}.
$$

This is $\boldsymbol\Pi^0_3$, whereas {prf:ref}`thm-afs-terminal-c0`
shows that it is not $\boldsymbol\Sigma^0_3$. In particular $H_\lambda\ne N$,
the next Solecki stage is $N$, and its terminal class is neither
$F_\sigma$ nor $D(\boldsymbol\Pi^0_2)$. Hence the residual length is
$\lambda+1$.
:::

(sec-afs-terminal-ellone)=
### The terminal directions in the product realisations

:::{prf:proposition} Explicit $\ell_1$ directions
:label: prop-afs-terminal-ellone

In {prf:ref}`thm-afs-lim-thm-product-criterion`, let
$u_n=T_F(f_n\circ\pi_n)$ be the coordinate gradients used in
the proof. For every finitely supported real sequence $a$,

$$
 \left\|\sum_n a_nu_n\right\|_{N_F}
       =\frac12\sum_n|a_n|.
$$ (eq-afs-terminal-ellone)

Thus $(2u_n)$ is a normalised $\ell_1$-basis. Its vectors are summable
in every continuous seminorm of $H_\lambda$. In the hyperplane
construction of
[](#sec-afs-limref-af), use the correcting sequence
{eq}`eq-afs-limref-small-sequence` and put $v_j=u_{2j}-u_{2j-1}$.
Then $v_j\in N=\ker L$, and

$$
 \left\|\sum_j a_jv_j\right\|_N=\sum_j|a_j|.
$$

This sequence is likewise summable in every continuous
seminorm of the common stage $H_\lambda$.
:::

:::{prf:proof}
The kernel consists of the constants, so the intrinsic norm
is half the oscillation on $K$. The coordinates are independent,
and each $f_n$ takes values in $[0,1]$ and attains both endpoints.
For a finite sum, choosing the maximising and minimising endpoint
in each coordinate gives oscillation exactly $\sum_n|a_n|$.
This proves {eq}`eq-afs-terminal-ellone`. The estimates in the
product proof are summable at each earlier successor stage,
and hence for every seminorm of $H_\lambda$.
For the correcting sequence the same calculation applies,
and {eq}`eq-afs-limref-smallness` gives the same summability.
Since $L(u_n)=1$, each difference $v_j$ belongs to $\ker L$.
Its norm is inherited from $M=N_F$; applying
{eq}`eq-afs-terminal-ellone` to the disjoint pairs of coefficients
$a_j,-a_j$ gives the asserted norm. The two towers agree through
$\lambda$ by {prf:ref}`lem-afs-limref-hyperplane`.
:::

Thus both limit fractional constructions have explicit terminal
directions of $\ell_1$ type. They satisfy no uniform upper
$c_0$-estimate. This is compatible with the complemented $c_0$
in {prf:ref}`prop-afs-incidencebidual` below: on that common
summand the ambient and intrinsic norms are equivalent, so a
normalised sequence there cannot even converge to zero in $P$,
and consequently cannot be terminally small in a later stage.

(sec-afs-incidence-gradients-and-their-common-complemented-summands)=
### Incidence gradients and their common complemented summands

The constructions above use incidence gradients. We first record a
restriction on their intrinsic Banach spaces and then show why this
restriction does not exclude the remaining additive Borel classes.
Recall that a Banach space has Pełczyński's property (V) if every
operator defined on it which does not fix a copy of $c_0$ is weakly
compact.

:::{prf:proposition} Geometry of incidence ranges
:label: prop-afs-incidencebidual

Let $K$ be compact metrizable, let $s,t:E\to K$ be continuous maps
from a topological space, and put

$$
 T f=f\circ s-f\circ t,\qquad
 N=T(C(K,\mathbb R)),\qquad P=\overline{N}^{\,\|\cdot\|_\infty}.
$$

Give $N$ its intrinsic quotient norm. Then:

- (i) $N$ has property (V), and $N^*$ is weakly sequentially complete.
- (ii) $T:C(K,\mathbb R)\to P$ is weakly compact if and only if $N$ is
  finite-dimensional. In particular, an infinite-dimensional incidence
  range is not reflexive, contains $c_0$, and has nonseparable bidual.
- (iii) If $N$ is infinite-dimensional, there are a closed subspace
  $W\subseteq N$ isomorphic to $c_0$ and a bounded projection
  $R:P\to W$ whose restriction to $N$ is intrinsically bounded. With
  $P_0=\ker R$ and $N_0=N\cap\ker R$, one has

  $$
   (P,N)\cong(W\oplus P_0,W\oplus N_0),
  $$

  where $N_0$ is Banachable and dense in $P_0$. The two norms on $W$
  are equivalent.
:::

:::{prf:proof}
The space $N$ is isometrically $C(K,\mathbb R)/\ker T$. Hence $N^*$ embeds
isometrically as a closed subspace of $M(K,\mathbb R)$. This measure space
is an abstract $L$-space and is weakly sequentially complete; the
property passes to closed subspaces. Property (V) holds for $C(K,\mathbb R)$
by Pełczyński's theorem, used here without proof. For quotient inheritance, let $q:X\to X/Y$ be a
Banach quotient and let $S:X/Y\to Z$ be unconditionally converging.
Then $Sq$ is unconditionally converging, hence weakly compact when
$X$ has property (V). Every element of the unit ball of $X/Y$ has
a lift of norm less than $2$, so $S$ is weakly compact as well.
Thus $X/Y$ has property (V), proving (i).

For each $e\in E$, evaluation at $e$ is a functional of norm at most
one on $P$, and

$$
 T^*\delta_e=\delta_{s(e)}-\delta_{t(e)}.
$$

Suppose that $N$ is infinite-dimensional. There must be infinitely many distinct nonzero
measures of this form: otherwise finitely many coordinate functionals determine $Tf$, forcing
finite rank. Choose distinct such measures $\mu_n$. Their supports lie in a countable subset
$A\subseteq K$, so they belong to the closed isometric subspace $\ell^1(A)$ of $M(K,\mathbb R)$.
Any two distinct measures of this form have variation distance at least two. If a subsequence
converged weakly in $M(K,\mathbb R)$, its limit would lie in the weakly closed subspace
$\ell^1(A)$, and Hahn–Banach would give weak convergence in that subspace. The Schur property
would then force norm convergence, contradicting the separation. By Gantmacher's theorem and the
Eberlein–Šmulian theorem, $T$ cannot be weakly compact. The converse for finite-dimensional $N$
is immediate.

Property (V) now supplies a closed subspace $U\subseteq C(K,\mathbb R)$
isomorphic to $c_0$ and a constant $a>0$ such that

$$
 \|Tu\|_\infty\geq a\|u\|_\infty\qquad(u\in U).
$$

Put $W=T(U)$. This is closed in $P$, and for $w=Tu$ with $u\in U$,

$$
 \tfrac12\|w\|_\infty\leq\|w\|_N
 \leq\|u\|_\infty\leq a^{-1}\|w\|_\infty.
$$

The space $P$ is separable, since it is the closure of the continuous
image of $C(K,\mathbb R)$. Sobczyk's theorem,
in its isomorphic form,
therefore gives a bounded projection $R:P\to W$. For $n\in N$,

$$
 \|Rn\|_N\leq a^{-1}\|R\|\|n\|_\infty
 \leq2a^{-1}\|R\|\|n\|_N.
$$

Thus $N_0$ is intrinsically closed and Banachable. Applying $1-R$ to
approximants from $N$ proves its density in $P_0$, and gives the
asserted decompositions. Since $W$ is also intrinsically closed in
$N$, its bidual embeds in $N^{**}$. Now $W^{**}\cong\ell^\infty$,
proving nonseparability and the remaining assertions of (ii).
:::

In particular, no infinite-rank compact operator is an incidence
gradient, and no infinite-dimensional reflexive Banach space is an
intrinsic incidence range. The complemented $c_0$ in part (iii),
however, occurs in both the numerator and denominator. Projection
onto $P_0$ and its inclusion induce inverse continuous linear lifts
between $P/N$ and $P_0/N_0$. Consequently this common summand supplies
no lower bound for the residual length.

:::{prf:corollary} The restriction for Cartan and Kumjian pairs
:label: cor-afs-cartanbidual

Let $(A,D)$ be a separable unital Cartan pair, with Weyl groupoid $G$,
unit space $X$, boundary space $N=B^1(G,\mathbb R)$, and uniform closure
$P=P_G$. If $N$ is infinite-dimensional, all conclusions of
{prf:ref}`prop-afs-incidencebidual` apply to this pair. In particular
they apply when $s_1^N(P)\ne N$, equivalently when $\rho(G)>2$.
They would therefore apply at every value
$\rho(G)=\sigma+\tfrac12-\varepsilon$ with $\sigma\geq2$; by
{prf:ref}`thm-afs-lowerexclusion`, no such Cartan coordinate occurs.
:::

:::{prf:proof}
The unit space $X$ is compact metrizable. Apply the proposition with
$K=X$, $E=G$, and the range and source maps: its incidence gradient is
exactly the real coboundary map, with the same intrinsic norm. If $N$
were finite-dimensional, it would be closed in $P$, so $P=N$ and
$s_1^N(P)=N$.

If $Z^1_b(G,\mathbb R)=N$, then $P=N$ and $\rho(G)=0$. Otherwise the
definition gives $\rho(G)=1+\ell_{\mathrm{Ph}}(P/N)$, and
$\ell_{\mathrm{Ph}}(P/N)\leq1$ is equivalent to $s_1^N(P)=N$.
This proves the asserted equivalence and the last statement.
:::

:::{prf:remark}
:label: rem-afs-absolutebidual

The original intrinsic restrictions also apply to the absolute length $\ell(A)$ of every
separable unital C*-algebra. Indeed $N_A=\operatorname{inn}(A)$ is isometrically
$A_\mathrm{sa}/Z(A)_\mathrm{sa}$, so $N_A^*$ embeds as a closed subspace of the hermitian part
of $A^*$. The latter is weakly sequentially complete: $A^*$ is the predual of the von Neumann
algebra $A^{**}$ by {prf:ref}`thm-second-dual`, and the preduals of von Neumann algebras are
weakly sequentially complete, a fact used here without proof. Moreover every C*-algebra has
property (V), which is also used without proof.

If $s_1^{N_A}(P_A)\ne N_A$, then $N_A$ is not reflexive. Otherwise
its intrinsic unit ball would have weakly compact, hence closed,
image in $P_A$; {prf:ref}`lem-afs-fsigmatest` would make $N_A$ an
$F_\sigma$ subspace of $P_A$ and force $s_1^{N_A}(P_A)=N_A$.
Thus $A/Z(A)$ is not reflexive, and the quotient map from $A$ is
not weakly compact. Property (V) makes this map fix a copy of $c_0$.
Equivalently, there is a weakly unconditionally Cauchy series in
$A/Z(A)=N_A\oplus iN_A$ which is not unconditionally convergent.
At least one real coordinate has the same property. The
Bessaga–Pełczyński characterization
then gives a copy of $c_0$ in $N_A$, so $N_A^{**}$ is nonseparable.
:::

(sec-afs-additive-ranges-on-a-continuous-function-domain)=
### Additive ranges on a continuous-function domain

The preceding restrictions do not exclude the lower additive Borel classes. To see this, an
operator range is extended to the larger domain $C(2^{\mathbb N},\mathbb R)$. The extended range
is a product of the given one with a Banach space, by an isomorphism of ambient pairs, and so
has the same ambient Borel classes.

:::{prf:proposition} Extension of an operator range
:label: prop-afs-lr-prop-pushout

Let $T:X\to Y$ be an injective bounded operator between separable
real Banach spaces, and suppose that $X$ is a closed linear subspace
of a separable Banach space $C$. There are a separable Banach space
$Z$ and an injective bounded operator $S:C\to Z$ such that

$$
 (Z,S(C))\cong
 \bigl(Y\times(C/X),T(X)\times(C/X)\bigr)
$$

as ambient topological pairs. If $T(X)$ is dense in $Y$, then $S(C)$
is dense in $Z$. For every nonzero countable ordinal $\eta$, the two
ranges have the same membership in $\boldsymbol\Sigma^0_\eta$, $\boldsymbol\Pi^0_\eta$, and
$D(\boldsymbol\Pi^0_\eta)$ in their respective ambient spaces.
:::

:::{prf:proof}
Put

$$
 L=\{(Tx,-x):x\in X\},\qquad Z=(Y\oplus_1 C)/L,
$$

and define $j(y)=[y,0]$ and $S(c)=[0,c]$. The graph $L$ is closed:
convergence of its second coordinates forces convergence in the
closed subspace $X$, and continuity of $T$ determines the first
coordinate. Thus $Z$ is Banach and separable. For every $x\in X$,

$$
 \|y\|\leq\|y-Tx\|+\|T\|\|x\|
 \leq\max(1,\|T\|)(\|y-Tx\|+\|x\|).
$$

Taking the infimum over $x$ proves that $j$ has closed range and a
bounded inverse on that range. If $S(c)=0$, then
$(0,c)=(Tx,-x)$ for some $x$, and injectivity of $T$ gives $c=0$.
Also $j(Tx)=S(x)$.

Write $Q=C/X$, with quotient map $q:C\to Q$. The map

$$
 \pi:Z\to Q,\qquad \pi([y,c])=q(c)
$$

is a bounded surjection with kernel $j(Y)$, since
$[y,c]=[y+Tc,0]$ when $c\in X$. By the Bartle–Graves theorem, choose a continuous right inverse $b:Q\to C$
of $q$, with $b(0)=0$. Define

$$
 F:Y\times Q\to Z,\qquad F(y,u)=j(y)+S(b(u)).
$$

This is a homeomorphism with inverse

$$
 z\longmapsto
 \left(j^{-1}\bigl(z-S(b(\pi z))\bigr),\pi z\right).
$$

The first coordinate is defined because its argument lies in
$\ker\pi=j(Y)$; the displayed inverse is continuous.

If $F(y,u)=S(c)$, applying $\pi$ gives $c-b(u)=x\in X$, and then
$j(y)=S(x)=j(Tx)$. Conversely $F(Tx,u)=S(x+b(u))$. Thus

$$
 F^{-1}(S(C))=T(X)\times Q.
$$

This also proves the density assertion. Each stated Borel class is
preserved by taking the product with $Q$, by inverse image under
projection, and the converse follows by restriction to
$Y\times\{0\}$. Transporting by $F$ proves the last assertion.
:::

:::{prf:corollary} Lower additive classes on the Cantor domain
:label: cor-afs-lr-cor-cantor

For every nonzero countable successor ordinal $\beta$ there are a
separable real Banach space $Z_\beta$ and an injective bounded operator
$S_\beta:C(2^{\mathbb N},\mathbb R)\to Z_\beta$ with dense range $N_\beta$ satisfying

$$
 N_\beta\in\boldsymbol\Sigma^0_{1+\beta+1}(Z_\beta)
             \setminus\boldsymbol\Pi^0_{1+\beta+1}(Z_\beta).
$$

The pair has Solecki rank $\beta+1$,
$N_\beta\in\boldsymbol\Sigma^0_2(s_\beta^{N_\beta}(Z_\beta))$, and

$$
 \ell_{\mathrm{Ph}}(Z_\beta/N_\beta)=\beta+\tfrac12-\varepsilon.
$$
:::

:::{prf:proof}
{prf:ref}`thm-cc-additive-ranges` supplies an injective
Banach operator with exact class
$\boldsymbol\Sigma^0_{1+\beta+1}\setminus\boldsymbol\Pi^0_{1+\beta+1}$. Replace its target
by the closure of its range. This preserves the exact class: passage
to a closed subspace preserves membership, while membership in the
smaller multiplicative class in that closed subspace would imply
the same membership in the original target.

By the Banach–Mazur theorem ({prf:ref}`thm-banach-mazur-universal`), its separable domain embeds as a closed subspace of
$C([0,1],\mathbb R)$. Pullback along a continuous surjection
$2^{\mathbb N}\to[0,1]$ embeds this space isometrically in $C(2^{\mathbb N},\mathbb R)$.
Apply {prf:ref}`prop-afs-lr-prop-pushout`. The resulting range has
the same exact ambient additive class. {prf:ref}`thm-cc-complexity` then determines its Solecki rank as $\beta+1$ and
its terminal class as $\boldsymbol\Sigma^0_2$ in the $\beta$-th stage.
{prf:ref}`prop-afs-successortest` gives the displayed phantom
length. Thus the rank and length are recovered from the exact Borel
class, without assuming that the nonlinear homeomorphism $F$
identifies canonical vector-space stages.
:::

:::{prf:proposition}
:label: prop-la-afs-cantor

For every nonzero countable successor ordinal $\beta$ there are a separable real
Banach space $Z_\beta$ and an injective bounded operator
$S_\beta\colon C(2^{\mathbb{N}},\mathbb{R})\to Z_\beta$ with dense range $N_\beta$
such that $N_\beta\in\boldsymbol\Sigma^0_{1+\beta+1}(Z_\beta)\setminus
\boldsymbol\Pi^0_{1+\beta+1}(Z_\beta)$ and
$\ell_{\mathrm{Ph}}(Z_\beta/N_\beta)=\beta+\tfrac12-\varepsilon$.
:::

:::{prf:proof}
This is {prf:ref}`cor-afs-lr-cor-cantor`.
:::

*Proof summary.* An injective operator between separable Banach spaces whose
range has exactly the additive class $\boldsymbol\Sigma^0_{1+\beta+1}$ is extended to the domain
$C(2^{\mathbb{N}},\mathbb{R})$, as a product with a Banach space, which preserves its
ambient Borel class; {prf:ref}`thm-cc-complexity` then gives the Solecki rank and the
length.

:::{prf:remark}
:label: rem-la-afs-lower-values

The lower fractional values $\sigma+\tfrac12-\varepsilon$ over countable successor
ordinals $\sigma$ are excluded for every separable unital C*-algebra and every
coordinate of every Cartan pair by {prf:ref}`thm-la-dlc-successor-exclusion`.
{prf:ref}`prop-la-afs-cantor` shows that this exclusion cannot follow from
the Banach space geometry of the incidence residuals alone, since operator ranges
on the domain $C(2^{\mathbb{N}},\mathbb{R})$ of incidence gradients take these
values; it rests on the two-point form of the incidence operator and its ambient
norm. At a zero or limit
base there is no lower symbol, and the two upper values are told apart by terminal
$F_\sigma$ and terminal $D(\boldsymbol\Pi^0_2)\setminus\boldsymbol\Sigma^0_2$
membership.
:::

The intrinsic space in {prf:ref}`cor-afs-lr-cor-cantor` has property (V),
weakly sequentially complete dual, a copy of $c_0$, and nonseparable
bidual. Hence the conjunction of these four conditions is compatible
with every lower fractional residual value realised in
{prf:ref}`cor-afs-lr-cor-cantor`. Its Banach isomorphism type also occurs
as an incidence range: on $K=2^{\mathbb N}\sqcup\{p\}$ the star gradient

$$
 f\longmapsto(f(x)-f(p))_{x\in2^{\mathbb N}}
$$

maps onto $C(2^{\mathbb N},\mathbb R)$ and has a bounded right inverse. This
particular incidence range is closed. It is therefore the operator
and its ambient norm, rather than the intrinsic isomorphism type
alone, that distinguish incidence ranges from the abstract models and
permit the exclusion of the lower values.

The available realisation tools have complementary roles. {prf:ref}`thm-cc-additive-ranges`
establishes the exact additive alternative and its terminal $F_\sigma$ condition.
{prf:ref}`thm-toi-all-additive-universal` additionally realises these classes on a fixed
$\ell^1$ domain in every infinite-dimensional separable Banach target, with simultaneous compact
tests of range and ball membership. The operators may be chosen $r$-nuclear for every
$0<r\leq1$, with approximation numbers below any prescribed positive sequence decreasing to
zero. The ball tests use an equivalent norm on $\ell^1$ fixed independently of the target; the
approximation numbers use its usual norm. These flexibility properties do not impose the
two-point incidence form. The nuclear realisations of {prf:ref}`cor-cc-nuclear-successor-ranks`
and {prf:ref}`cor-cc-nuclear-c0-limit`, which use the dual criterion of
{prf:ref}`thm-cc-oi-saint-raymond`, prescribe ranks and multiplicative bounds but do not choose
the terminal additive or difference class. {prf:ref}`prop-afs-lr-prop-pushout` supplies the
independent change of domain to $C(2^{\mathbb N},\mathbb R)$.

(sec-afs-incidence-structure-and-preceding-stage-tests)=
### Incidence structure and preceding-stage tests

For an operator from $C(K)$ into a continuous-function space, its
adjoint coordinate functionals are general measures. An incidence
presentation requires the special identity

$$
 T^*\delta_e=\delta_{s(e)}-\delta_{t(e)}.
$$ (eq-afs-lr-eq-two-dirac)

This identity expresses each coordinate functional as the difference of two point evaluations.
It is the incidence structure used in the exclusion of {prf:ref}`thm-afs-lowerexclusion`.

:::{prf:remark} First-level and preceding-stage obstructions
:label: rem-afs-apelevel

For absolute derivation length, $1+\tfrac12-\varepsilon$ is excluded by the
shifted definition {eq}`eq-afs-ddef`, since there is no lower symbol
at residual base $0$. The absolute automorphism conclusion follows
from positive equality in {prf:ref}`prop-afs-inputs`(i). The
relative derivation dichotomy is {prf:ref}`thm-dlc-main-derivation`;
the cocycle argument is {prf:ref}`prop-dlc-relative-outer-diagonal-ape` and {prf:ref}`cor-dlc-relative-elliott-dichotomy`,
and the initial fractional exclusions are {prf:ref}`thm-dlc-cartan-refined-half-exclusion`.

For a residual pair with a putative lower value
$\sigma+\tfrac12-\varepsilon$, where $\sigma=\beta+1$, the relevant
preceding-stage test is $N\in\boldsymbol\Sigma^0_3(H_\beta)$, by
{eq}`eq-afs-lower-predecessor-sigma3`. A terminally small $c_0$-sequence
at that stage therefore excludes the lower value by
{prf:ref}`thm-afs-terminal-c0`. A witness at an arbitrary earlier
stage has no such consequence without an additional transport
argument.

The forced relations in {prf:ref}`prop-afs-lim-prop-relation-tower`
are compact symmetric relations, and need not themselves be groupoids.
Consequently a bounded field on a forced relation need not have
bounded path sums on its generated equivalence relation. This limits
a direct reuse of a groupoid bounded-primitive argument. The compact
graph separation and tower transport in the proof of {prf:ref}`thm-dlc-absolute-successor-exclusion`
supply the additional incidence argument needed for the exclusion.
:::

:::{prf:remark} Bounded variation is not enough
:label: rem-afs-bvcube

Suppose that $s_1^N(P)\ne N$. By
{prf:ref}`lem-afs-fsigmatest`, choose
$g\in\overline{B_N}^{\,P}\setminus N$ and approximants $f_k\in B_N$
with $f_k\to g$ in $P$. They have no intrinsically Cauchy
subsequence: completeness of $N$ and continuity of its inclusion
would otherwise place $g$ in $N$. Thus $\{f_k:k\geq1\}$ is not
intrinsically totally bounded. It has a uniformly separated
subsequence, from which we can select a further subsequence such that

$$
 \inf_k\|f_{k+1}-f_k\|_N>0,\qquad
 \sum_k\|f_{k+1}-f_k\|_P<\infty.
$$

For the second condition it suffices to arrange
$\|f_k-g\|_P\leq2^{-k}$ along the separated subsequence.

Put $u_k=f_{k+1}-f_k$. The partial sums
$S_m=\sum_{k\leq m}u_k=f_{m+1}-f_1$ satisfy $\|S_m\|_N\leq2$.
For finitely supported scalars $a=(a_k)$, Abel summation gives

$$
 \left\|\sum_k a_ku_k\right\|_N
 \leq2\left(|a_1|+\sum_{k\geq1}|a_{k+1}-a_k|\right)
 =2\|a\|_{\mathrm{bv}},
$$

where $a_k=0$ beyond its support. This is a bounded-variation
estimate, and does not give an estimate in $\|a\|_\infty$.
Bounded-variation constructions also occur in the additive operator
ranges of {prf:ref}`thm-toi-all-additive-universal`.
:::

(sec-afs-transfer-and-exclusion-across-the-classes)=
### Transfer and exclusion across the classes

:::{prf:remark} Transfer of positive values
:label: rem-afs-residual

{prf:ref}`prop-afs-universalaf` and
{prf:ref}`cor-afs-universal-fell-structure` give every realised positive
absolute value $v$ a standard AF realisation with quintuple
$\Delta_5(v)$ and $2$-subhomogeneous Fell ambient algebra. Such a
pair is both a Kumjian pair and a Cartan pair. Conversely, a constant
Cartan quintuple $\Delta_5(v)$ has absolute derivation length $v$
as its third coordinate. Thus the positive constant realisation
problem is the same in all these classes. For a countable successor
$\sigma\geq2$, {prf:ref}`thm-afs-lowerexclusion` excludes
$v=\sigma+\tfrac12-\varepsilon$ from every one of them.
:::

(sec-afs-the-final-excluded-values)=
### The final excluded values

We restate the exclusion of the lower values in terms of the residual pairs
and ambient tests used here.

:::{prf:corollary} Exclusion of the remaining lower values
:label: cor-afs-remaining

Let $\sigma\geq2$ be a countable successor ordinal and let
$v=\sigma+\tfrac12-\varepsilon$. No separable unital AF algebra has $d(A)=v$:
whenever the inner derivation pair of such an algebra has Solecki rank
$\beta+1$, where $\sigma=1+\beta$, with terminal denominator in
$\boldsymbol\Sigma^0_2(H_\beta)$, that denominator fails the ambient additive test,
and $d(A)=\sigma+\tfrac12$. Equivalently, no standard AF pair,
no C*-diagonal in
a separable unital AF algebra, and no Cartan subalgebra of one has
dynamical quintuple $\Delta_5(v)$; and no standard AF groupoid has a
real boundary pair $(P,N)$ of Solecki rank $\beta+1$ with
$N\in\boldsymbol\Sigma^0_2(H_\beta)$ and $N\in\boldsymbol\Sigma^0_{\sigma+1}(P)$.
:::

:::{prf:proof}
{prf:ref}`thm-afs-lowerexclusion` excludes $v$ from $d(A)$ for every
separable unital C*-algebra. The terminal and ambient reformulations
follow from {prf:ref}`prop-afs-successortest`; the consequences
for the diagonal classes also follow from {prf:ref}`rem-afs-residual`.
:::

% history

The canonical stages are the subgroups that Solecki attached to a Polish subgroup in 1999
(Theorem 2.1 and Lemma 2.3 of {cite}`Solecki1999`). Lupini compared the Borel classes of a
subgroup in the group and in a stage (Section 4, Lemmas 4.2 and 4.3, Corollary 5.3, and Theorem
5.4 of {cite}`LupiniJEMS2026`). The classification of the Borel classes is used in the form
given to it by a corrigendum, posted on Zenodo and not refereed (Amended Theorem 6.1 of
{cite}`LupiniCorrigendum2026`), and {prf:ref}`lem-dlc-inc-lem-regularization` is taken from it
(proof of Proposition 12 and Section 2.5 of {cite}`LupiniCorrigendum2026`).

The realisations of the fractional values and the obstructions of [](#sec-afs-limits) are due to
LogicArtificialis. They come from a preprint of 2026, posted on Zenodo, which has not been
refereed (Theorem 1.3 and Sections 8–10 of {cite}`LupiniAFSpectra2026`); the path gauge of
{prf:ref}`lem-dlc-inc-lem-path-gauge` is also proved there (Lemma 9.1 of
{cite}`LupiniAFSpectra2026`). The exclusion of the lower fractions is from another preprint of
the same year and author, which has not been refereed either (Theorems 5.1 and 5.3, Lemma 5.7,
and Proposition 5.8 of {cite}`LupiniCartanLength2026`). The vanishing of the bounded cocycles of
a minimal action ({prf:ref}`lem-afs-lim-lem-gh`) is a form, given by Renault (Theorems 1.1 and
1.2 of {cite}`Renault2012`), of a theorem of Gottschalk and Hedlund
{cite:p}`GottschalkHedlund1955`.

The results of [](#sec-afs-limits) rest on the geometry of Banach spaces. Property (V) goes back to a paper of
Pełczyński of 1962, which proves it for the spaces $C(K)$ {cite:p}`Pelczynski1962PropertyV`, and
Pfitzner proved it in 1994 for all C*-algebras (Section 2.1.3, p. 351, and Corollary 6, p. 369
of {cite}`Pfitzner1994`). Sobczyk showed in 1941 that a separable Banach space that contains
$c_0$ has a bounded projection onto it (p. 946 of {cite}`Sobczyk1941`), Bartle and Graves proved
in 1952 that surjections between Banach spaces have continuous right inverses (Theorem 4, p.
404, and Corollary, p. 407 of {cite}`BartleGraves1952`), and Grothendieck studied in 1953 the
weakly compact operators on spaces of continuous functions (Théorème 9 and Corollaire 1, p. 168
of {cite}`Grothendieck1953`). For the second dual of a C*-algebra and its predual see Sakai's
book (Theorem 1.17.2, p. 43, and concluding remark 1 to Section 1.8, p. 21 of
{cite}`Sakai1971`), and for sequences and series that of Diestel (Chapters III, V, and VII of
{cite}`Diestel1984`). The extension of an operator range in {prf:ref}`prop-afs-lr-prop-pushout`
is a variant of a construction of Banakh, whose ranges are homeomorphic to products
(Propositions 6.1 and 6.5(1) of {cite}`Banakh2000`). The ranges of exact additive class are
those of Lupini (Theorem 21 of {cite}`LupiniCorrigendum2026`), and the nuclear ones come from
another preprint of Lupini, which has not been refereed (Section 7 of
{cite}`LupiniOperatorImages2026`) and which applies a criterion of Saint Raymond (Theorem 2.9 of
{cite}`LupiniOperatorImages2026`).
