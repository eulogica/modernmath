---
description: "A classification of the separable preliminary C*-algebras with a prescribed weighted spectrum, rebuilt layer by layer from matrix bundles and Busby invariants."
---

(sec-recursive-classification)=
# Recursive classification of preliminary algebras

The primitive ideal space of a separable preliminary algebra $A$ comes with a weight, the
dimension $w_A(t)$ of the irreducible representation with kernel $t$, and the
weighted space $(\operatorname{Prim}(A),w_A)$ does not determine $A$: over one weighted
space there may be continuum many algebras, and even when the weight is constant the
algebras form the cohomology set $\check H^1(X,\mathcal{PU}(n))$ of
{prf:ref}`thm-matrix-bundles-cech`. This page classifies the
separable preliminary algebras with a prescribed weighted spectrum exactly, up to
$*$-isomorphisms compatible with the identification of the spectrum. The weighted
spectrum has a countable filtration by homogeneous layers; an algebra is rebuilt
layer by layer from matrix bundles and Busby invariants, subject to a test that
fixes the topology, and local algebras glue to a global one exactly when their Busby
invariants are orthogonal in the corona of each overlap.

:::{prf:definition} Markings and the canonical filtration
:label: def-la-rcl-filtration

Let $(X,w)$ be a preliminary weighted space ({prf:ref}`def-la-spr-weighted-space`),
so that $w$ takes values in $\{1,2,\ldots\}$. A *marking* of a separable preliminary
algebra $A$ over $(X,w)$ is a homeomorphism $\operatorname{Prim}(A)\cong X$ carrying
$w_A$ to $w$; marked algebras are compared by *marked isomorphisms*, the
$*$-isomorphisms that induce the identity of $X$, written $A\cong_XB$. For an open set
$O\subseteq X$, $A(O)$ is the corresponding ideal of $A$
({prf:ref}`thm-prim-ideals-quotients`). The *canonical filtration* of
$(X,w)$ is defined by $U_0=\varnothing$, $Y_\alpha=X\setminus U_\alpha$,

$$
S_\alpha=\bigsqcup_{n\geq1}S_{\alpha,n},\qquad U_{\alpha+1}=U_\alpha\cup S_\alpha,\qquad
U_\lambda=\bigcup_{\alpha<\lambda}U_\alpha\ (\lambda\text{ limit}),
$$

where $S_{\alpha,n}$ is the largest relatively open subset of $Y_\alpha$ on which
$w=n$.
:::

(sec-rcl-preliminaries)=
## Preliminary algebras, weighted spectra, and voltage

(sec-rcl-conventions)=
### Conventions

A C*-algebra is *preliminary* if all its nonzero irreducible
representations are finite-dimensional.
Throughout, the algebras being classified are separable. Multiplier
and corona algebras are taken in the ambient category of all
C*-algebras and need not be separable or preliminary. Put

$$
Q(I)=M(I)/I,\qquad q_I:M(I)\longrightarrow Q(I),
$$

with $M(0)=Q(0)=0$. Homomorphisms are *-homomorphisms; attaching
homomorphisms may be degenerate or zero. The groups $K_0(A)$ and
$K_1(A)$ of a C*-algebra $A$ are those of {prf:ref}`def-k-zero-cstar`
and {prf:ref}`rem-cuntz-k-theory`.

For a preliminary algebra $A$, irreducibles with the same primitive
kernel are equivalent: the corresponding quotient is a full matrix
algebra. Thus its spectrum can be identified with $\operatorname{Prim}(A)$, and
its weight is

$$
w_A(P)=\dim(\pi_P),\qquad A/P\cong M_{w_A(P)}.
$$

A marking over $(X,w)$ is a homeomorphism
$\operatorname{Prim}(A)\cong X$ respecting this weight. Unless otherwise stated,
isomorphisms preserve the marking.

For $O\subset X$ open, $A(O)$ denotes the corresponding closed
ideal. For $C\subset X$ closed, use the distinct notation

$$
A_C=A/A(X\setminus C).
$$

If $Y=O\setminus V$, where $V\subset O$ are open, write
$A(Y)=A(O)/A(V)$. This is the standard ideal/subquotient
formalism for algebras over spaces.

(sec-rcl-preliminary-spaces-and-their-filtration)=
### Preliminary spaces and their filtration

A *Fell space* is a second-countable, locally compact, sober space: each point has a basis of
compact (not necessarily closed) neighbourhoods. We use a single weight. We write
$\mathbb N=\{0,1,2,\ldots\}$; matrix sizes are positive integers. Sobriety is the point-set
hypothesis that will supply the Baire argument below: for a second-countable locally compact
$T_0$-space it is equivalent to every closed subspace being Baire. A sequence in a Fell space is
*Fell-convergent* if it converges to every one of its cluster points. Here a cluster point is a
point whose every neighbourhood contains terms with arbitrarily large indices; the (possibly
empty) set of its limits is its *limit set*. A *weight* is a function
$w:X\to\mathbb N\cup\{\infty\}$ such that, for every Fell-convergent sequence $(x_k)$ with limit
set $L$,

$$
 \sum_{y\in L}w(y)\leq\liminf_k w(x_k).
$$ (eq-rcl-fell-weight)

A *preliminary space* is a Fell space with a weight
satisfying $0<w(x)<\infty$ for every $x$. Finiteness and positivity of $w$
are part of the definition. The pair $(X,w)$ is *realisable* if
there exist a separable preliminary C*-algebra $A$ and a homeomorphism
$\operatorname{Prim}(A)\cong X$ identifying $w_A(P)=\dim(\pi_P)$ with $w$; equivalently,
if the marked classification set over $(X,w)$ is nonempty.
Realisability is not assumed. It is independent of whether a proposed
descent cocycle over $(X,w)$ is effective: {prf:ref}`ex-rcl-descent-failure`
has a realisable base and a nonrealisable cocycle.

We record the elementary consequences needed later.

:::{prf:lemma} Basic facts about weights
:label: lem-rcl-weight-basic

Let $(X,w)$ be a preliminary space.

1. Every sequence in $X$ has a Fell-convergent subsequence.
2. The weight is lower semicontinuous; equivalently,
   $\{x:w(x)\leq n\}$ is closed for every $n$.
3. If $Y\subseteq X$ is a subspace that is itself a Fell space,
   then $w|_Y$ is a weight. This applies in particular to open and
   closed subspaces.
:::

:::{prf:proof}
The Fell hyperspace is compact Hausdorff and second countable. The closure of the singleton closures
is therefore compact metrizable by the Urysohn metrization theorem.
Convergence of singleton
closures in it is the same as Fell convergence, so a convergent subsequence in this
compactification proves (i).

For (ii), suppose that $x$ lies in the closure of $\{w\leq n\}$.
Second countability gives a sequence from that sublevel set converging
to $x$. By (i), it has a Fell-convergent subsequence whose limit set
contains $x$. Equation {eq}`eq-rcl-fell-weight` gives $w(x)\leq n$.

For (iii), let $(y_k)$ be Fell-convergent in $Y$, with limit set
$L$, and first pass to a subsequence along which $w(y_k)$ tends to
its lower limit. A further subsequence is Fell-convergent in $X$,
with a limit set $D$ containing $L$. Hence

$$
 \sum_{y\in L}w(y)\leq \sum_{x\in D}w(x)
 \leq\liminf_k w(y_k).
$$

Open and closed subspaces of a sober space are sober, so they are Fell
spaces with the inherited topology.
:::

Every preliminary space is $T_1$. Indeed, the constant sequence
at $x$ is Fell-convergent with limit set $\overline{\{x\}}$.
The weight inequality and positivity give
$\sum_{y\in\overline{\{x\}}}w(y)\leq w(x)$, so this closure contains
no point other than $x$.

:::{prf:proposition} Spectra are preliminary spaces
:label: prop-rcl-spectrum-preliminary

If $A$ is a separable preliminary C*-algebra, then
$(\operatorname{Prim}(A),w_A)$ is a preliminary space.
:::

:::{prf:proof}
The primitive spectrum of a separable C*-algebra is second countable
and locally compact. It is
sober: closed prime ideals of a separable C*-algebra
are primitive, so irreducible closed subsets have unique generic
points. The preliminary condition makes $w_A$
finite and positive. Here is a direct proof of the required dimension
inequality. If the lower limit of the dimensions along a sequence is
infinite, there is nothing to prove. Otherwise, pass to a subsequence
of constant dimension $d$ equal to that lower limit, and realise its
representations as maps $\rho_j:A\to M_d$. Separability and
finite-dimensional compactness give a further point-norm convergent
subsequence with limit a possibly degenerate homomorphism
$\rho:A\to M_d$. For every limit point $P$ of the original
Fell-convergent sequence, lower semicontinuity of quotient norms gives
$\|a+P\|\leq\liminf_j\|\rho_j(a)\|=\|\rho(a)\|$.
Thus $\ker\rho\subseteq P$. The distinct such $P$'s correspond
to distinct simple summands of the finite-dimensional image of
$\rho$; the sum of their irreducible dimensions is at most $d$.
This proves {eq}`eq-rcl-fell-weight`.
:::

Starting with $U_0=\varnothing$, let $Y_\alpha=X\setminus U_\alpha$.
For each $n\geq1$, let $S_{\alpha,n}$ be the largest relatively
open subset of $Y_\alpha$ on which $w=n$. Set

$$
S_\alpha=\bigsqcup_{n\geq1}S_{\alpha,n},\qquad
U_{\alpha+1}=U_\alpha\cup S_\alpha,\qquad
U_\lambda=\bigcup_{\alpha<\lambda}U_\alpha.
$$ (eq-rcl-canonical-filtration)

:::{prf:proposition} Countable canonical homogeneous filtration
:label: prop-rcl-canonical-filtration

For every preliminary space $(X,w)$, the recursion
{eq}`eq-rcl-canonical-filtration` terminates at a countable ordinal
$\sigma$, with $U_\sigma=X$. Each $S_{\alpha,n}$ is locally
compact Hausdorff and clopen in $S_\alpha$.
:::

:::{prf:proof}
Inductively, $U_\alpha$ is open and $Y_\alpha$ is closed. Hence
$Y_\alpha$ is a Fell space and, by sobriety, is Baire. By
{prf:ref}`lem-rcl-weight-basic`, the sets

$$
 F_n=\{y\in Y_\alpha:w(y)\leq n\}
$$

are closed and cover $Y_\alpha$. If $Y_\alpha\neq\varnothing$,
the Baire theorem makes some $F_n$ have nonempty relative interior.
For the least such $n$, the open set
$\operatorname{int}_{Y_\alpha}(F_n)\setminus F_{n-1}$ is nonempty
and has constant weight $n$. Thus $S_\alpha\neq\varnothing$ at
every stage before termination, and $U_{\alpha+1}$ strictly contains
$U_\alpha$.

A second-countable space has no strictly increasing well-ordered chain
of open sets of length $\omega_1$: at each strict successor choose a
new member of a fixed countable basis. The recursion therefore stops
at some $\sigma<\omega_1$.

Each $S_{\alpha,n}$ is open in the closed Fell subspace
$Y_\alpha$, so it is a Fell space and its restricted weight is a
weight by {prf:ref}`lem-rcl-weight-basic`(iii). A Fell-convergent sequence
there has at most one limit by {eq}`eq-rcl-fell-weight`. If two distinct
points could not be separated, choose a point in the intersection of
the $k$-th members of decreasing countable neighbourhood bases at
the two points. This sequence converges to both. Apply
{prf:ref}`lem-rcl-weight-basic`(i) inside $S_{\alpha,n}$: its
Fell-convergent subsequence still converges to both points, a
contradiction. Hence $S_{\alpha,n}$ is locally compact Hausdorff. The pieces are relatively open and pairwise
disjoint, so each is clopen in their union $S_\alpha$.
:::

:::{prf:proposition}
:label: prop-la-rcl-filtration

1. If $A$ is a separable preliminary algebra, then $(\operatorname{Prim}(A),w_A)$ is a
   preliminary weighted space.
2. For every preliminary weighted space the canonical filtration reaches $X$ at a
   countable ordinal $\sigma$, and every $S_{\alpha,n}$ is locally compact Hausdorff and
   clopen in $S_\alpha$. For a marked
   algebra $A$, the subquotient $A(S_{\alpha,n})$ is $n$-homogeneous, hence the algebra
   of sections of a matrix bundle over $S_{\alpha,n}$.
3. The Pedersen length and rank of $A$ are read off the filtration:

   $$
     \ell_P(A)=\min\{\alpha:Y_\alpha=\varnothing\},\qquad
     \operatorname{rk}_P(A)=\sup\{\omega\alpha+w(x):x\in S_\alpha\},
   $$

   and an $n$-subhomogeneous $A\neq0$ has $\ell_P(A)\leq n$ and
   $\operatorname{rk}_F(A)\leq\operatorname{rk}_P(A)\leq\omega(n-1)+1$.
:::

:::{prf:proof}
Item (1) is {prf:ref}`prop-rcl-spectrum-preliminary`, and the first sentence of
item (2) is {prf:ref}`prop-rcl-canonical-filtration`. The set $S_{\alpha,n}$ is
open in the closed set $Y_\alpha$, hence locally closed, and the subquotient
$A(S_{\alpha,n})$ has primitive ideal space $S_{\alpha,n}$ with all irreducible
representations of dimension $n$; so it is $n$-homogeneous, and
{prf:ref}`thm-fell-homogeneous` applies. Item (3) is
{prf:ref}`prop-rcl-rank-from-filtration`.
:::

*Proof summary.* The lower semicontinuity of $w$ makes each $Y_\alpha$ closed and
each sublevel set closed, so each nonempty $Y_\alpha$ is a Fell space, hence a Baire
space by sobriety; the closed sets $\{w\leq n\}\cap Y_\alpha$ cover it, so one of
them has interior, and $S_\alpha\neq\varnothing$. A strictly increasing chain of open
sets in a second countable space is countable. The weight inequality allows at most
one limit for a Fell-convergent sequence inside a set of constant weight, which makes
$S_{\alpha,n}$ Hausdorff.

:::{prf:example} Unbounded rank remains in scope
:label: ex-rcl-unbounded

Let $B=\bigoplus_{n\geq1}C_0(\mathbb R,M_n)$. Then
$\operatorname{Prim}(B)=\bigsqcup_{n\geq1}\mathbb R$ with weight $n$ on the $n$th copy. This is
a preliminary space of unbounded weight. Each copy is clopen, so the canonical filtration is a
single successor stage whose homogeneous pieces are those lines, and every Busby map is zero.
The algebra lies outside the uniformly bounded class of {prf:ref}`def-rsh-algebra`, but it is a
*shrinking algebra*: for each $b=(b_n)\in B$, $\|b_n\|\to0$, so evaluations with dimensions
tending to infinity vanish in norm on $b$. {prf:ref}`thm-rcl-recursive` applies with no
attaching data.

A second preliminary example of unbounded rank, also covered by
{prf:ref}`thm-rcl-recursive`, is the accumulating space
$X=\{1/n:n\geq1\}\cup\{0\}$ with $w(1/n)=n$ and $w(0)=1$. The
points $1/n$ are isolated of unbounded weight, and $\{0\}$ is the
next stratum. For the unitisation of $I=\bigoplus_n M_n$, the
attaching map is the unital Busby homomorphism $\mathbb C\to Q(I)$ sending $1$ to the class
of the unit sequence in $\prod_n M_n$. Only this second example has
a nontrivial attaching map; both are preliminary of unbounded rank.
:::

For the extensions $0\to c_0(\mathbb N,M_2)\to A\to\mathbb C\to0$, spectral cutting lifts the
corona projection, and coordinate unitaries reduce its entries to their ranks. Up to
permutations of the isolated points, and with varying primitive topologies, there are seven
classes of such extensions. With the points fixed and the projection ranks in $\{1,2\}$, the
same mechanism already gives continuum many marked classes on a fixed convergent weighted
spectrum. The proposition below is a growing-size marked variant, with distinct weights forcing
the marking and with additional ordered $K$-theory and ordinal-rank computations. There is a
further classification by sequences of ranks for extensions of $c_0(\mathbb N,K(H))$ by
$\mathbb C$, with $H$ infinite-dimensional: the positive integer sequences are divided by
eventual equality after permutation. The fibres in that example are outside the preliminary
class.

A related construction with fibres of one size is given by the sequences in $M_2$ converging to
a scalar multiple of $e_{11}$, which show the distinction between multiplier-sheaf stalks and
primitive quotients. Here the matrix sizes grow, and the following proposition computes the
marked extension classes through their projection ranks.

:::{prf:proposition} An explicitly computable unbounded moduli set
:label: prop-rcl-convergent-moduli

Let

$$
 X_\infty=\mathbb N_{\geq1}\cup\{\infty\}
$$

be the one-point compactification of the discrete natural numbers, with
$w(n)=n$ and $w(\infty)=1$. Then

$$
\frac{\{\text{marked preliminary algebras over }(X_\infty,w)\}}
{\text{marked *-isomorphism}}
\ \cong\
\left(\prod_{n\geq1}\{1,\ldots,n\}\right)\big/\!{=^*},
$$ (eq-rcl-convergent-moduli)

where $=^*$ denotes eventual equality. In particular, this one
weighted spectrum supports continuum many marked isomorphism classes.
:::

:::{prf:proof}
The first canonical layer is

$$
 I=\bigoplus_{n\geq1}M_n,
$$

and the remaining layer is $\mathbb C$ at $\infty$. Thus a presentation is
determined by a homomorphism $\tau:\mathbb C\to Q(I)$, or equivalently by the
projection $e=\tau(1)$ in

$$
 Q(I)=\prod_nM_n\big/\bigoplus_nM_n.
$$

Every such projection has a projection lift $p=(p_n)\in\prod_nM_n$.
Indeed, a self-adjoint lift $x=(x_n)$ satisfies
$\|x_n^2-x_n\|\to0$; spectral cutting at $1/2$, after changing
finitely many coordinates, gives projections $p_n$ with
$\|x_n-p_n\|\to0$. Put $r_n=\operatorname{rank}(p_n)$.

Every subset $C\subseteq\mathbb N$ is closed in the open stratum. Its closure
in $X_\infty$ contains $\infty$ exactly when $C$ is infinite. For
finite $C$, the localised corona is zero. For infinite $C$, the
localised map is injective exactly when the compressed sequence
$(p_n)_{n\in C}$ is nonzero modulo its $c_0$-sum. The spectral admissibility
condition for every $C$ is therefore equivalent to $p_n\neq0$ for
all but finitely many $n$. Altering the lift in finitely many
coordinates, we may take $1\leq r_n\leq n$ for every $n$.

A marking-preserving automorphism of $I$ fixes every summand and acts
on it by an inner automorphism. Hence two spectrally admissible projections define
isomorphic presentations exactly when there are unitaries $u_n\in M_n$
such that

$$
 \|u_np_nu_n^*-p_n'\|\longrightarrow0.
$$

Projections of different ranks have distance at least $1$, while
projections of the same rank are unitarily conjugate. The displayed
condition is therefore equivalent to $r_n=r_n'$ eventually. This
proves {eq}`eq-rcl-convergent-moduli`. Binary sequences embedded by
$r_n\in\{1,2\}$ for $n\geq2$ give continuum many eventual-equivalence
classes.
:::

:::{prf:proposition} Structure and ordered $K$-theory of the convergent family
:label: prop-rcl-convergent-structure

Choose projections $p_n\in M_n$ of ranks $1\leq r_n\leq n$, and
put $p=(p_n)$ and $I=\bigoplus_nM_n$. The algebra corresponding to
$(r_n)$ in {prf:ref}`prop-rcl-convergent-moduli` is

$$
 A_r=I+\mathbb C p\ \subseteq\prod_nM_n.
$$

It is AF and is unital exactly when $r_n=n$ eventually. All the
unital members are marked-isomorphic to the unitisation of $I$.
No member is shrinking. With the splitting of $K_0$ given by $[p]$,

$$
 K_0(A_r)=\bigoplus_{n\geq1}\mathbb Z\oplus\mathbb Z,
 \qquad K_1(A_r)=0.
$$

Writing a class as $(z,k)$, with $z$ finitely supported, its
positive cone and scale are respectively

$$
\begin{aligned}
 K_0(A_r)^+&=\{(z,k): k\geq0,\ z_n+kr_n\geq0\text{ for every }n\},\\
 \Sigma(A_r)&=\{(z,k): k\in\{0,1\},\
                 0\leq z_n+kr_n\leq n\text{ for every }n\}.
\end{aligned}
$$

Thus identical abstract $K$-groups do not mean identical ordered,
scaled $K_0$-data.
:::

:::{prf:proof}
The Busby pullback embeds faithfully into $M(I)=\prod_nM_n$, with
the displayed image. Let $p^{>m}$ be $p$ with its first $m$
coordinates zero. The finite-dimensional subalgebras

$$
 A^{(m)}=\bigoplus_{n\leq m}M_n\oplus\mathbb C p^{>m}
$$

increase to a dense union in $A_r$. Their inclusions send the last
scalar $\lambda$ to $\lambda p_{m+1}$ in the new matrix block and
to $\lambda$ in the new tail. This proves the AF assertion and
computes the ordered group by finite-stage ranks: the coordinate at
$n$ of $(z,k)$ is $z_n+kr_n$, and the tail coordinate is $k$.
Positivity and the scale are exactly nonnegative ranks and ranks
bounded by the sizes of the finite-stage blocks. Taking the direct
limit gives the formulas; the finite-stage $K_1$'s vanish.

Since $I$ is essential, a unit of $A_r$ must be the identity of
$M(I)$. Its image in the quotient is $p+I$, so a unit exists
exactly when $1-p\in I$. A sequence of projections is in $I$
exactly when it is eventually zero. This proves the unital criterion.
Finally the irreducible evaluations at $n$ have dimension $n$
and take $p$ to an element of norm one. Hence $A_r$ is not a shrinking
algebra ({prf:ref}`ex-rcl-unbounded`).
:::

:::{prf:remark}
:label: rem-rcl-preliminary-spaces-and-their-filtration

This is a concrete AF calculation, not a counterexample to the $K$-theoretic classification of AF algebras.
{prf:ref}`thm-elliott-af` applies to these algebras.
For this particular weighted space every weight-preserving
homeomorphism is the identity: the nonisolated point is fixed and
each isolated point has its own weight. Hence its marked and unmarked
classification sets coincide.
:::

:::{prf:remark} Automatic hypotheses and comparison with the Moore stratification
:label: rem-rcl-automatic-hypotheses

Let $A$ be a separable preliminary C*-algebra and give
$X=\operatorname{Prim}(A)$ its Pedersen weight $w_A(P)=\dim(\pi_P)$.
{prf:ref}`prop-rcl-spectrum-preliminary` shows that all the standing
topological and weighted hypotheses are automatic: $X$ is second
countable, locally compact, and sober, the weight is finite and positive,
and it satisfies the Fell-limit inequality. {prf:ref}`prop-rcl-canonical-filtration`
then proves countable termination; this is a consequence of those
hypotheses, not an additional assumption on $A$ or on its spectrum.

This is exactly the canonical stratification of the weighted spectrum by the derived sets of
{prf:ref}`def-la-spr-weighted-space`. In the notation used there,

$$
 Y_\alpha=\partial_\alpha X,\qquad S_\alpha=\sigma_\alpha X.
$$

The rank conventions are stated precisely in [](#sec-rcl-rank-definitions); they agree with
those of [](#sec-ranks-moore-groups). In particular, the point order is the unique $\alpha$ with
$x\in S_\alpha$, and the Pedersen length is the termination ordinal. Fell rank additionally uses
positive local sections and is not determined by the dimension weight alone. In particular,
every $S_{\alpha,n}$ is locally compact Polish and the corresponding subquotient of $A$ is
$n$-homogeneous. If $I_\alpha=A(U_\alpha)$, then at a limit ordinal $\lambda$,

$$
 I_\lambda
 =A\!\left(\bigcup_{\alpha<\lambda}U_\alpha\right)
 =\overline{\bigcup_{\alpha<\lambda}I_\alpha}^{\,\|\cdot\|}.
$$

The Busby map of each actual successor extension automatically satisfies
the localised-kernel condition by {prf:ref}`lem-rcl-closure`. Consequently,
the recursive and cohomological classification theorems impose no extra
stratification or spectral admissibility hypothesis on an algebra already known
to be separable and preliminary; those conditions constrain only abstract
preliminary spaces and proposed presentation data.
:::

Fell's theorem gives, on each such piece,

$$
B_{\alpha,n}=\Gamma_0(S_{\alpha,n},\mathcal E_{\alpha,n}),
$$

where $\mathcal E_{\alpha,n}$ is a locally trivial $M_n$-bundle.
On a fixed Hausdorff base, these bundles are classified by the
nonabelian Čech cohomology set
$\check H^1(S_{\alpha,n},\mathcal{PU}(n))$, where
$\mathcal{PU}(n)$ is the sheaf of continuous $\operatorname{PU}(n)$-valued maps.
This is an isomorphism classification of matrix bundles, not merely
a Morita-equivalence invariant.

(sec-rcl-rank-definitions)=
### Pedersen length, Pedersen rank, and Fell rank

We fix the rank conventions explicitly below. The Pedersen rank is the rank of the *dimension
weight*, not the supremum of the ranks of all element weights. Fell rank uses the minimum over
positive local sections.

The definitions and all rank arguments used here are given in this
subsection.

For any finite positive weight $v$ on a Fell space $Z$ such that
$(Z,v)$ is a preliminary space, let
$\partial_0(Z,v)=Z$, and recursively remove the relatively open
locus where $v$ is locally constant:

$$
\begin{aligned}
 \partial_{\alpha+1}(Z,v)
 &=\partial_\alpha(Z,v)\setminus
       \{\text{points where }v|_{\partial_\alpha(Z,v)}
                           \text{ is locally constant}\},\\
 \partial_\lambda(Z,v)&=\bigcap_{\alpha<\lambda}\partial_\alpha(Z,v).
\end{aligned}
$$

The point order $o_v(z)$ is the unique $\alpha$ for which
$z\in\partial_\alpha(Z,v)\setminus\partial_{\alpha+1}(Z,v)$. Put

$$
 o(Z,v)=\min\{\alpha:\partial_\alpha(Z,v)=\varnothing\},\qquad
 \operatorname{rk}(Z,v)=\sup_{z\in Z}\bigl(\omega o_v(z)+v(z)\bigr).
$$

Here $\omega o_v(z)$ denotes ordinal multiplication with $\omega$
on the left. Both quantities are zero for the empty space.

For $a\in A_+$, put $w_a(x)=\operatorname{rank}\pi_x(a)$ and
$X_a=\{x:\pi_x(a)\ne0\}$. These rank functions are weights on
their positive supports. To see this, for an open
$V\subseteq X_a$ on which the ranks are finite, set

$$
 B_{V,a}=\overline{aA(V)a}=
 \overline{aAa}\cap A(V).
$$

The equality follows by applying an approximate identity of
$\overline{aAa}$, formed from continuous functions of $a$,
to the intersection. This is a separable hereditary subalgebra.
The hereditary-subalgebra correspondence identifies its spectrum
with $V$; at $x\in V$ its irreducible image is the full matrix
algebra on $\overline{\pi_x(a)H_x}$, of dimension $w_a(x)$.
For a type-I algebra the same conclusion follows because
$\pi_x(A(V))$ contains the compact operators and $\pi_x(a)$
has finite rank. Thus $B_{V,a}$ is preliminary and
{prf:ref}`prop-rcl-spectrum-preliminary` makes $(V,w_a|_V)$
a preliminary space. In particular its derivative terminates by
{prf:ref}`prop-rcl-canonical-filtration`. This verifies the
hypothesis required in the rank definition below.

:::{prf:definition} Rank conventions
:label: def-rcl-imported-ranks

Let $A$ be separable and preliminary, with $X=\operatorname{Prim}(A)$ and
$w_A(x)=\dim\pi_x$. Its *Pedersen length* and
*Pedersen rank* are

$$
 \ell_P(A)=o(X,w_A),\qquad
 \mathrm{rk}_{P}(A)=\operatorname{rk}(X,w_A).
$$

For $a\in A_+$, write $w_a(x)=\operatorname{rank}\pi_x(a)$ and
$X_a=\{x:w_a(x)>0\}$. A *positive local section* at $x$
is a pair $(V,a)$, with $a\in A_+$ and
$x\in V\subseteq X_a$ open, on which $w_a$ is finite. Define

$$
 \mathrm{rk}_{F}(x)=\min_{(V,a)}\operatorname{rk}(V,w_a|_V),\qquad
 \mathrm{rk}_{F}(A)=\sup_{x\in X}\mathrm{rk}_{F}(x),\qquad
 \operatorname{frank}(A)=(\mathrm{rk}_{F}(A),\mathrm{rk}_{P}(A)).
$$

The same Fell-rank definition applies to separable type-I algebras,
with value $\infty$ at a point admitting no positive local section.
For the zero algebra all three invariants above are zero.
:::

The minimum at each point is essential: Fell rank is not the supremum over all positive local
sections. For points admitting a positive local section, the facts used below have the following
direct proofs.

Restriction to an open set commutes with every weighted derivative:
$\partial_\alpha(V,v|_V)=V\cap\partial_\alpha(Z,v)$. This follows
by transfinite induction, since local constancy is an open-local
property and intersections commute at limits. Thus restriction
preserves point orders. If $x$ has order $\alpha$ and weight
$k$, choose an open neighbourhood whose intersection with
$\partial_\alpha(Z,v)$ lies in the constant-weight $k$ stratum
containing $x$. All its other points have smaller order and hence
rank at most $\omega\alpha$, so its whole rank is
$\omega\alpha+k$. Comparing point and whole-space ranks gives

$$
 \mathrm{rk}_{F}(x)=\min_{(V,a)}
       \bigl(\omega o_{w_a|_V}(x)+w_a(x)\bigr).
$$

Let $\alpha_x$ be the least order attained by such a local section,
and choose $(V,a)$ attaining it. Replace this section by the
hereditary preliminary algebra $B=B_{V,a}$ just described.
Put $D=V\setminus\partial_{\alpha_x}(V,w_a|_V)$ and $J=B(D)$.
Near $x$, the quotient $B/J$ is homogeneous. Choose a
trivialising neighbourhood in its spectrum and a positive
compactly supported scalar function, nonzero at $x$, times a
fixed rank-one projection. Lift this positive quotient element
to $c\in B_+$. If $j\in J_+$ is strictly positive, taking
$j=0$ when $J=0$, then $b=c+j$ has full rank on $D$
and rank one near $x$ in the quotient. Regard $b$ as a positive
element of $A$. Its support is contained in $V$, and its rank
on $D$ equals the original dimension weight of $B$. Hence
$\partial_{\alpha_x}(X_b,w_b)$ misses $D$, by open localisation.
Near $x$ this residual has constant weight one, so $x$ has
order at most $\alpha_x$ and weight one in this new section.
Minimality of $\alpha_x$, together with the displayed point-rank
formula, proves

$$
 \mathrm{rk}_{F}(x)=\omega\alpha_x+1.
$$

In particular, Fell rank one is equivalent to the local rank-one
condition. To pass to the rank-one-projection formulation, put
$c=\|\pi_x(b)\|>0$ and $f(t)=\min\{1,2t/c\}$.
Lower semicontinuity makes $\|\pi_y(b)\|>c/2$ near $x$;
there $\pi_y(f(b))$ is a rank-one projection. Conversely such a
section has whole weighted rank one. Finally, a strictly positive
$h\in A_+$ of a preliminary algebra has invertible images in
every matrix quotient, so
$w_h=w_A$. This global section proves
$\mathrm{rk}_{F}(A)\leq\mathrm{rk}_{P}(A)$ directly from the definition.

:::{prf:remark} The normalisation is substantive
:label: rem-rcl-the-normalization-is-substantive

For $A=C(\omega+1,M_2)$, the dimension weight is constantly two:
$\ell_P(A)=1$, $\mathrm{rk}_{P}(A)=2$, and $\mathrm{rk}_{F}(A)=1$. However,

$$
 a(n)=\operatorname{diag}(1,1/(n+1)),\qquad a(\infty)=\operatorname{diag}(1,0)
$$

defines a positive element whose rank weight has rank $\omega+1$.
Consequently none of the formulas here should be
read using a supremum over element weights.
:::

The Pedersen invariants factor through $(X,w_A)$. Fell rank also
uses which local rank weights are realised by positive elements;
those depend on the attaching data. {prf:ref}`prop-rcl-ranks-convergent`
below proves that Fell rank can vary even with $(X,w_A)$ fixed.

(sec-rcl-the-multiplier-voltage)=
### The multiplier voltage

A *voltage* records the two variances of the multiplier assignment $M(\cdot)$: contravariant on
essential-ideal embeddings and covariant on nondegenerate homomorphisms. The axioms below
package the two functorialities used throughout the localisation and descent constructions. A
*refinement* of a category is a wide subcategory containing every isomorphism. A *polarity* is a
category $\mathcal C$ with two refinements $\mathcal C_+$ and $\mathcal C_-$, whose arrows are
called positive and negative. Write $\underline{\mathcal C}$ for the underlying category.

:::{prf:definition} Voltage
:label: def-rcl-voltage

A voltage on a polarity $\mathcal C$ consists of an object
assignment $x\mapsto Ex$, functors

$$
E_+:\mathcal C_+^{\mathrm{op}}\longrightarrow\underline{\mathcal C},
\qquad E_-:\mathcal C_-\longrightarrow\mathcal C_-
$$

with that object assignment, and arrows $\eta_x:x\to Ex$, such that

1. $E_+(f)\eta_yf=\eta_x$ for every positive
   $f:x\to y$;
2. $E_-(g)\eta_x=\eta_yg$ for every negative
   $g:x\to y$;
3. $\eta_{Ex}:Ex\to EEx$ is invertible; and
4. $E_-(\eta_x)=\eta_{Ex}$ whenever $\eta_x$ is negative.
:::

The first two identities encode two extension operations of opposite
variance. The last two make the common object assignment idempotent
and well pointed. The maps $\eta_x$ are not required to be negative.

:::{prf:proposition} The multiplier voltage
:label: prop-rcl-multiplier-voltage

Let $\mathcal C$ be the category whose objects are C*-algebras and whose arrows are
*-homomorphisms. Declare essential-ideal embeddings positive and nondegenerate homomorphisms
negative. These two refinements define a polarity. The assignments

$$
 E(A)=M(A),\qquad \eta_A:A\longrightarrow M(A),
$$

together with restriction of multipliers on positive arrows and the
canonical multiplier extension on negative arrows, form a voltage.
:::

:::{prf:proof}
Both classes contain the isomorphisms and are closed under composition.
For the positive class, if $I\triangleleft J\triangleleft A$ and both
inclusions are essential, an approximate identity for $J$ shows that
$I\triangleleft A$; every nonzero ideal of $A$ meets $J$, and
the resulting nonzero ideal of $J$ meets $I$, proving transitivity
of essentiality. Closure of nondegenerate homomorphisms under
composition is standard.

If $i:I\to A$ identifies $I$ with an essential ideal, every
multiplier of $A$ restricts to a multiplier of $I$. The universal
property of $M(I)$ makes this the unique homomorphism

$$
 M_+(i):M(A)\longrightarrow M(I)
 \quad\text{with}\quad M_+(i)\eta_Ai=\eta_I.
$$

Uniqueness proves contravariant functoriality. If
$g:A\to B$ is nondegenerate, it has a unique unital extension

$$
 M_-(g):M(A)\longrightarrow M(B),
 \qquad M_-(g)\eta_A=\eta_Bg,
$$

and uniqueness again proves covariant functoriality, applied to the Hilbert module
$B_B$ and $A\triangleleft M(A)$. Nondegeneracy is characterised
by a unital multiplier extension strictly continuous on the unit ball.
Finally, $M(A)$ is unital, so $\eta_{M(A)}$ is an isomorphism.
If $\eta_A:A\to M(A)$ is nondegenerate, then $A$ is unital and
$\eta_A$ is already an isomorphism; its multiplier extension is
$\eta_{M(A)}$. These are precisely the four voltage identities.
:::

For nonunital $A$, the canonical map $\eta_A$ is therefore a
positive arrow but not a negative one. The distinction is essential:
the extension of a nondegenerate homomorphism is covariant, whereas
restriction along an essential ideal is contravariant.

In supported localisation, the ideal $J$ need not be essential
in $I$. Instead, $J\hookrightarrow R_I(J)$ is essential:
{prf:ref}`lem-rcl-supported` proves that the multiplier action
$R_I(J)\to M(J)$ is faithful. This is the positive arrow through
which supported multiplier restriction factors. Quotient maps
$I\to I/J$ are nondegenerate and use the negative extension
functor. Restrictions of presentations in [](#sec-rcl-cohomology)
are defined by transport through reconstruction and extraction.
The voltage packages these multiplier functorialities; its remaining
axioms are not additional inputs to the gluing proofs, and it does
not supply attaching maps or their compatibility. Those data are the subject of the following
sections.

(sec-rcl-extensions)=
## Extensions and an exact topology criterion

Let $I,B$ be C*-algebras and $\tau:B\to Q(I)$ a homomorphism.
Its Busby pullback is

$$
A_\tau=\{(a,b)\in M(I)\oplus B:q_I(a)=\tau(b)\}.
$$ (eq-rcl-pullback)

It fits into $0\to I\to A_\tau\to B\to0$. Extensions are identified with these pullbacks
({prf:ref}`thm-busby`); the relation in {eq}`eq-rcl-extension-equivalence` also allows
automorphisms of the ideal and of the quotient. Essentiality of $I$ in the extension is
equivalent to injectivity of $\tau$.

Suppose $\operatorname{Prim}(I)=U$ and $\operatorname{Prim}(B)=F$. As a set,
$\operatorname{Prim}(A_\tau)=U\sqcup F$, with $U$ open and $F$ closed.
For $C$ closed in $U$, define

$$
I_C=I/I(U\setminus C),\qquad
\tau_C=Q(r_C)\tau,\qquad r_C:I\longrightarrow I_C.
$$

The quotient is nondegenerate, so it extends to $M(r_C)$
and induces $Q(r_C)$.

The following identity is the localised form of {prf:ref}`thm-busby-closure`. Indeed, apply that
theorem to the quotient extension by $I(U\setminus C)$, whose ideal is $I_C$ and whose Busby map
is $\tau_C$. We include a direct proof to make the localised-kernel calculation explicit.

:::{prf:lemma} Localised closure
:label: lem-rcl-closure

Under this set identification,

$$
\overline{C}^{\,\operatorname{Prim}(A_\tau)}
=C\cup\operatorname{hull}_B(\ker\tau_C).
$$ (eq-rcl-closure)
:::

:::{prf:proof}
Let $p:A_\tau\to B$ be the quotient and let $L_C$ be the
intersection of the primitive kernels over $C$. The irreducible
representations of $I_C$ jointly detect its multipliers: if a
multiplier acts as zero in every irreducible representation, then it
annihilates $I_C$, and the essentiality of $I_C$ in $M(I_C)$
forces it to be zero. The representation of $A_\tau$ attached to a
point of $C$ is the canonical multiplier extension of the
corresponding representation of $I_C$. Hence

$$
L_C=\{(a,b)\in A_\tau:M(r_C)(a)=0\}.
$$

We claim $p(L_C)=\ker\tau_C$. If $(a,b)\in L_C$, then
$M(r_C)(a)=0$, so applying the quotient map to $Q(I_C)$ gives
$\tau_C(b)=0$. This proves one inclusion.
For the other, if $\tau_C(b)=0$, choose any lift $(a,b)\in A_\tau$.
Then $M(r_C)(a)\in I_C$. Choose $i\in I$ mapping to this element;
the pair $(a-i,b)$ belongs to $L_C$. A point $P\in\operatorname{Prim}(B)$
lies in $\operatorname{hull}_{A_\tau}(L_C)$ exactly when
$p(L_C)\subset P$. On the open part $U$, the hull of $L_C$
is exactly $C$, by the definition of $L_C$ and the
ideal–closed-set correspondence for $I$. This proves the formula.
:::

Fix a topology on $X=U\sqcup F$ inducing these stratum topologies,
with $U$ open and $F$ closed. Call $\tau$
*spectrally admissible over $X$*, or *$X$-admissible*, if

$$
\ker\tau_C
=B\bigl(F\setminus(\overline{C}^{\,X}\cap F)\bigr)
\qquad(C\text{ closed in }U).
$$ (eq-rcl-admissibility)

:::{prf:theorem} Topology and two-stratum classification
:label: thm-rcl-topology

The set marking $\operatorname{Prim}(A_\tau)\cong U\sqcup F$ realises $X$
exactly when $\tau$ is $X$-admissible.
If $I=\Gamma_0(U,\mathcal E)$ and $B=\Gamma_0(F,\mathcal H)$ are homogeneous
of degrees $n,m$, respectively, with second countable locally
compact Hausdorff bases, then $A_\tau$ is separable and preliminary
with weights $n,m$. Every marked algebra with these two
homogeneous strata arises from its associated matrix bundles and an
admissible Busby map. For fixed layer algebras,

$$
A_\tau\cong_X A_{\tau'}
\quad\Longleftrightarrow\quad
Q(\alpha)\tau=\tau'\beta
$$ (eq-rcl-extension-equivalence)

for some spectrum-preserving automorphisms $\alpha$ of $I$ and
$\beta$ of $B$. When the bundles vary, use bundle isomorphisms
and their induced section maps.
:::

:::{prf:proof}
{prf:ref}`lem-rcl-closure` and the ideal–open-set correspondence make
{eq}`eq-rcl-admissibility` equivalent to agreement of closures of all
relatively closed subsets of $U$. This determines every closure:
for $T\subset X$, putting $C=\overline{T\cap U}^{\,U}$ gives

$$
\overline{T}^{\,X}=\overline{C}^{\,X}\cup\overline{T\cap F}^{\,F}.
$$

Indeed, closure commutes with finite unions,
$\overline{T\cap U}^{\,X}=\overline{C}^{\,X}$, and $F$ is closed, so
$\overline{T\cap F}^{\,X}=\overline{T\cap F}^{\,F}$. The two topologies
already agree on $F$ and $U$, and therefore agree on every
closure.

Every irreducible of the extension either annihilates $I$ and
comes from $B$, or restricts nontrivially and irreducibly to $I$
on the same Hilbert space; conversely, each irreducible representation
of $I$ has a unique extension to $A_\tau$ through the multiplier
action. This gives both the point set and the dimensions. Separability
passes from an ideal and quotient to an extension: lift a countable
dense subset of $B$ and adjoin a countable dense subset of $I$.
Extracting the ideal on $U$, the quotient on $F$, their associated
matrix bundles, and the Busby map proves the range assertion.

A marked isomorphism preserves the ideal and induces the two
automorphisms in {eq}`eq-rcl-extension-equivalence`. Conversely that
identity makes
$(a,b)\mapsto(M(\alpha)(a),\beta(b))$
an isomorphism of the pullbacks. Its ideal and quotient maps
determine it: multiplication on $I$ determines the multiplier
coordinate, and the quotient determines the other coordinate.
:::

:::{prf:theorem}
:label: thm-la-rcl-topology

Let $X=U\sqcup F$ with $U$ open and $F$ closed, let $I$ and $B$ be separable preliminary
algebras marked over $U$ and $F$, and let $\tau\colon B\to Q(I)=M(I)/I$ be a
homomorphism, with extension algebra $A_\tau$ ({prf:ref}`thm-busby`). For $C$ closed
in $U$ let $r_C\colon I\to I_C$ be the quotient by $I(U\setminus C)$ and
$\tau_C=Q(r_C)\tau$. The identification $\operatorname{Prim}(A_\tau)=U\sqcup F$ is a
homeomorphism onto $X$ if and only if

$$
\ker\tau_C=B\bigl(F\setminus(\overline C\cap F)\bigr)\qquad\text{for every closed }C\subseteq U,
$$

where $\overline C$ is the closure in $X$; $\tau$ is then called
*$X$-admissible*. Two admissible maps $\tau,\tau'$ give marked-isomorphic
algebras if and only if $Q(\alpha)\tau=\tau'\beta$ for automorphisms $\alpha$ of $I$
and $\beta$ of $B$ that induce the identity on $U$ and $F$. If $I$ and $B$ are
homogeneous, every marked algebra with these two strata arises in this way.
:::

:::{prf:proof}
This is {prf:ref}`thm-rcl-topology`, with the localised kernels of
{prf:ref}`lem-rcl-closure`.
:::

*Proof summary.* Localising {prf:ref}`thm-busby-closure` at the quotient $I_C$
shows that the closure of $C$ in $\operatorname{Prim}(A_\tau)$ meets $F$ in the hull of
$\ker\tau_C$. A topology on $U\sqcup F$ that restricts to the given ones on the open
set $U$ and the closed set $F$ is determined by the closures of the closed subsets of
$U$, so the displayed condition is equivalent to the identification being a
homeomorphism. Every irreducible representation of $A_\tau$ either factors through
$B$ or restricts to an irreducible representation of $I$ on the same space, so the
weights are those of $I$ and $B$. The isomorphism criterion is the equivalence
of extensions with the automorphisms of the two ends allowed.

:::{prf:corollary} Automorphisms as a stabiliser
:label: cor-rcl-automorphism-stabilizer

For fixed layer algebras $I,B$ and an admissible Busby map
$\tau:B\to Q(I)$,

$$
\operatorname{Aut}_X(A_\tau)\cong
\left\{(\alpha,\beta)\in\operatorname{Aut}_U(I)\times\operatorname{Aut}_F(B):
Q(\alpha)\tau=\tau\beta\right\}.
$$

Thus the same data that classify the extension also compute its marked
automorphism group.
:::

:::{prf:proof}
Apply {eq}`eq-rcl-extension-equivalence` with $\tau'=\tau$. The proof of
{prf:ref}`thm-rcl-topology` shows that every stabilising pair has a unique
lift to the pullback and that every marked automorphism arises this way.
:::

If $U$ is dense in $X$, spectral admissibility for $C=U$ requires
$\tau$ to be injective. If instead $U$ is closed, spectral admissibility requires
$\tau=0$, giving $I\oplus B$. In the homogeneous case, a compact
subset $C\subset U$ has unital $I_C$, hence $Q(I_C)=0$;
spectral admissibility therefore prevents it from acquiring boundary points.

:::{prf:example} The doubled-endpoint family and multiplicity
:label: ex-rcl-multiplicity

For positive $p,q$ and $N=p+q$, let

$$
P_{p,q}=\operatorname{diag}(1_p,0_q),\qquad
Q_{p,q}=\operatorname{diag}(0_p,1_q),
$$

and

$$
A_{p,q}=\{f\in C([0,1],M_N):
 f(0)=\operatorname{diag}(\lambda1_p,\mu1_q)\text{ for some }\lambda,\mu\in\mathbb C\}.
$$

Write $X_N=(0,1]\sqcup\{0_+,0_-\}$ for its weighted spectrum, with doubled endpoint topology,
interior weight $N$, and endpoint weights $1$. The layer bundles are trivial. We will reuse the
canonical cover and chart ideals

$$
\begin{aligned}
U_+&=X_N\setminus\{0_-\},&
D^+_{p,q}=A_{p,q}(U_+)
 &=\{f\in C([0,1],M_N):f(0)\in\mathbb C P_{p,q}\},\\
U_-&=X_N\setminus\{0_+\},&
D^-_{p,q}=A_{p,q}(U_-)
 &=\{f\in C([0,1],M_N):f(0)\in\mathbb C Q_{p,q}\},
\end{aligned}
$$

Their common ideal is

$$
J_N=C_0((0,1],M_N).
$$

The global Busby map is

$$
(\lambda,\mu)\longmapsto
 [t\mapsto\operatorname{diag}(\lambda1_p,\mu1_q)]
 \quad\text{in }Q(J_N).
$$

For $C$ closed in $(0,1]$, this localised map is zero when
$C$ is bounded away from zero and injective when $C$ accumulates
at zero. Thus all positive $p,q$ with fixed sum give the same
topology. But the normalised interior traces converge to

$$
\frac pN\chi_++\frac qN\chi_-.
$$

Explicitly, if $\operatorname{tr}_N$ is the normalised matrix trace,
then for $f(0)=\operatorname{diag}(\lambda1_p,\mu1_q)$,

$$
 \lim_{t\downarrow0}\operatorname{tr}_N(f(t))
 =\frac pN\lambda+\frac qN\mu.
$$

The ideal $J_N=C_0((0,1],M_N)$ is $K$-contractible. The six-term
exact sequence therefore gives

$$
 K_0(A_{p,q})\cong\mathbb Z^2,\qquad K_1(A_{p,q})=0,
$$

with the class of the unit mapping to $(1,1)$, independently of
$(p,q)$. Thus the $K$-groups with distinguished unit do not see the
multiplicity displayed by the limiting trace.
An isomorphism preserves normalised traces of the simple matrix
quotients; an unmarked isomorphism can at most permute the two endpoint
characters. Consequently
$A_{1,3}\not\cong A_{2,2}$. In particular they are not isomorphic
over the same marked space $X_4$: the Busby image of $A_{1,3}$ is
generated by the complementary rank-one and rank-three corners
$P_{1,3}$ and $Q_{1,3}$, whereas that of $A_{2,2}$ is generated
by the two rank-two corners $P_{2,2}$ and $Q_{2,2}$. The weighted
spectrum, layer bundles, and $K$-groups with distinguished unit do
not classify the algebra. More precisely, for fixed $N$ the marked
members of this family are classified by the ordered pair $(p,q)$,
and the unmarked members by the unordered pair $\{p,q\}$. Necessity
follows from the limiting trace; sufficiency follows from constant
unitary conjugation, including a block permutation when the endpoints
are exchanged. There are therefore $N-1$ marked classes and
$\lfloor N/2\rfloor$ unmarked classes in this unital family.
Allowing an additional zero corner yields all marked algebras over
$X_N$; compare {prf:ref}`cor-rcl-doubled-complete`, which proves the
exhaustive classification and its larger class count.
:::

(sec-rcl-localization)=
## Supported localisation

(sec-rcl-why-open-corona-restriction-needs-a-domain)=
### Why open corona restriction needs a domain

Take $I=C_0(\mathbb R)$, $J=C_0((0,1))$, and $f\in C_c(\mathbb R)$
equal to $1$ on $[0,1]$. The class of $f$ in $Q(I)$ is zero,
but the class of $f|_{(0,1)}$ in $Q(J)$ is the unit.
Consequently multiplier restriction does not descend to a map on
the entire corona for an arbitrary open ideal.

:::{prf:lemma} Supported corona restriction
:label: lem-rcl-supported

For a closed ideal $J\triangleleft I$, let $p:I\to I/J$ and set

$$
\begin{split}
R_I(J)&=\ker M(p)=\{a\in M(I):aI+Ia\subset J\},\\
K_I(J)&=\ker Q(p)\subset Q(I).
\end{split}
$$

There is a canonical identification $R_I(J)/J\cong K_I(J)$ and
an injective homomorphism

$$
\ell_J^I:K_I(J)\longrightarrow Q(J),
$$ (eq-rcl-supported-map)

obtained by restricting a supported multiplier lift to $J$.
:::

:::{prf:proof}
Clearly $R_I(J)\cap I=J$. Moreover
$q_I(R_I(J))=\ker Q(p)$: if $M(p)(a)\in I/J$, lift it to
$i\in I$, so that $a-i\in R_I(J)$.
Restriction $R_I(J)\to M(J)$ is injective. If $a$ restricts to
zero, then $ai\in J$ and
$(ai)j=a(ij)=0$ for $i\in I,j\in J$. An approximate identity of
$J$ gives $ai=0$ for every $i$, hence $a=0$.
If the restriction of $a$ lies in $J$, subtract that element;
the same argument shows $a\in J$. This proves injectivity after
passing to the quotient.
:::

:::{prf:lemma} Nested restriction
:label: lem-rcl-nested

For ideals $J_1\subset J_2\subset I$,

$$
K_I(J_1)\subset K_I(J_2),\qquad
\ell_{J_2}^I(K_I(J_1))\subset K_{J_2}(J_1),
$$

and

$$
\ell_{J_1}^I=\ell_{J_1}^{J_2}\ell_{J_2}^I
\quad\text{on }K_I(J_1).
$$ (eq-rcl-nested)
:::

:::{prf:proof}
A multiplier supported on $J_1$ is supported on $J_2$, and its
restriction to $J_2$ multiplies $J_2$ into $J_1$.
Both sides of {eq}`eq-rcl-nested` restrict the same supported lift
and then pass to its class modulo $J_1$.
:::

(sec-rcl-open-closed-and-locally-closed-subspaces)=
### Open, closed, and locally closed subspaces

Let $A=A_\tau$ be marked over $X=U\sqcup F$, where $I=A(U)$
and $B=A/I$. The following results do not require homogeneous
strata.

:::{prf:theorem} Open localisation
:label: thm-rcl-open-localization

For $O\subset X$ open, put $V=O\cap U$, $W=O\cap F$,
and $J=I(V)$. Then

$$
\tau(B(W))\subset K_I(J),
$$

and the Busby map of $0\to J\to A(O)\to B(W)\to0$ is

$$
\tau_O=\ell_J^I\tau|_{B(W)}.
$$ (eq-rcl-open-busby)

In the original pullback,

$$
A(O)=\{(a,b)\in A_\tau:a\in R_I(J),\ b\in B(W)\}.
$$ (eq-rcl-open-pullback)
:::

:::{prf:proof}
The set $D=U\setminus V$ is relatively closed and contained in
the closed set $X\setminus O$. Its closure misses $W$.
The spectral admissibility identity {eq}`eq-rcl-admissibility` gives
$\tau_D(B(W))=0$, proving the domain assertion.
The elements in {eq}`eq-rcl-open-pullback` are exactly those
vanishing at every primitive point outside $O$.

Restriction of the first coordinate maps this ideal injectively
into the pullback of {eq}`eq-rcl-open-busby`, by
{prf:ref}`lem-rcl-supported`. Given a pair $(h,b)$ in that pullback,
choose $a_0\in R_I(J)$ lifting $\tau(b)$. Then
$h-a_0|_J\in J$. Adding this element to $a_0$ produces a
preimage, proving surjectivity and the asserted extension.
:::

:::{prf:theorem} Closed localisation
:label: thm-rcl-closed-localization

For $Z\subset X$ closed, put

$$
I_Z=I/I(U\setminus Z),\qquad B_Z=B/B(F\setminus Z).
$$

If $r:I\to I_Z$ and $s:B\to B_Z$ are the quotient maps, there is
a unique homomorphism $\tau_Z:B_Z\to Q(I_Z)$ satisfying

$$
\tau_Zs=Q(r)\tau.
$$ (eq-rcl-closed-busby)

It is the Busby map of $A_Z$.
:::

:::{prf:proof}
Apply {eq}`eq-rcl-admissibility` to $C=U\cap Z$.
Its closure is contained in $Z$, so $Q(r)\tau$ annihilates
$B(F\setminus Z)=\ker s$. This gives the factorisation.
The quotient of the original extension by $A(X\setminus Z)$
has precisely these ideal, quotient, and multiplier actions.
Thus its Busby map is {eq}`eq-rcl-closed-busby`.
:::

For a locally closed set $Y$, first localise to an open set in
which $Y$ is closed and then take the closed quotient. The result
is canonically $A(Y)$, independently of presentation.
Indeed, if $Y=O\setminus V=O'\setminus V'$, then

$$
A(O)=A(O\cap O')+A(V),
$$

and the third isomorphism theorem identifies

$$
A(O)/A(V)\cong
A(O\cap O')/A((O\cap O')\setminus Y)
\cong A(O')/A(V').
$$

These identifications commute with further restriction.
{prf:ref}`lem-rcl-nested` checks nested open formulas;
functoriality of quotient multiplier maps checks nested closed
formulas. The extension determines its Busby map, giving mixed
compatibility as well.

This coherence concerns local algebras, not fixed indices of the
canonical homogeneous filtration. A closed restriction can change
the indices: a homogeneous boundary becomes the first stratum
of the restricted algebra.

(sec-rcl-gluing)=
## Admissible gluing and the failure of ordinary descent

For ideals $I,J$ in an existing C*-algebra there is an isomorphism

$$
 M(I+J)\cong M(I)\mathbin{\times}_{M(I\cap J)}M(J)
$$

with a bounded-family analogue for arbitrary covers.
There the ambient ideal multiplication gives the mixed-action identity for compatible
multipliers. The statements
below address the preceding existence problem: abstract chart
algebras with identified overlap ideals must admit that ambient
multiplication.
There is also an abstract construction that pastes bundles
by directed embedding cocycles on arbitrary
open covers and completed point fibres. The local images in that construction need
not be ideals or full restrictions to primitive-spectrum charts.
The additional requirement here is precisely that the specified local
algebras become those chart ideals; corona orthogonality tests their
mixed multiplication.

The theorem on ideal pushouts has a different hypothesis: one of the attaching maps must be
nondegenerate. An inclusion of a proper ideal $J\hookrightarrow A_i$ has
$\overline{JA_i}=J\ne A_i$, so that theorem does not apply directly to the chart inclusions
considered here. Essentiality of the ideal does not remove this distinction. Arbitrary
homomorphisms into a fixed target can be described through the idealizer of the image. The
realisation sought here requires both given algebras to be ideals with their specified
intersection. Its uniqueness among such realisations is not the universal property of a
categorical pushout. The binary criterion remains a direct consequence of the correspondence in
{prf:ref}`thm-busby`.

(sec-rcl-binary-gluing-along-an-ideal)=
### Binary gluing along an ideal

Suppose $A_1,A_2$ contain specified copies of $J$ as closed
ideals. Write $B_i=A_i/J$ and let
$\lambda_i:B_i\to Q(J)$ be the two Busby maps, using the
specified identification of $J$.

:::{prf:theorem} Binary gluing
:label: thm-rcl-binary-gluing

There is a C*-algebra $A$ containing $A_1,A_2$ as ideals,
compatibly with $J$, such that

$$
A=A_1+A_2,\qquad A_1\cap A_2=J,
$$

if and only if

$$
\lambda_1(B_1)\lambda_2(B_2)=0.
$$ (eq-rcl-orthogonality)

It is unique up to the unique isomorphism respecting both embeddings.
:::

:::{prf:proof}
In a realisation, $A/J\cong B_1\oplus B_2$.
Its Busby map restricts to the two given maps, whose ranges must
therefore multiply to zero.

Conversely, {eq}`eq-rcl-orthogonality` makes
$\lambda(b_1,b_2)=\lambda_1(b_1)+\lambda_2(b_2)$
a homomorphism. Indeed, the displayed condition and its adjoint imply
that both mixed products vanish, so multiplication is coordinatewise.
Its pullback is

$$
\{(h,b_1,b_2):q_J(h)=\lambda_1(b_1)+\lambda_2(b_2)\}
\subset M(J)\oplus B_1\oplus B_2.
$$

The subalgebras with $b_2=0$ and $b_1=0$ are the prescribed
extension algebras, are ideals, and intersect in $J$.
Every element is a sum of two such elements, by choosing a
multiplier lift of $\lambda_1(b_1)$.
More explicitly, if $(h,b_1,b_2)$ is in the pullback and
$h_1\in M(J)$ lifts $\lambda_1(b_1)$, then

$$
 (h,b_1,b_2)=(h_1,b_1,0)+(h-h_1,0,b_2).
$$

The extension correspondence proves uniqueness; the two generating
ideals make the compatible isomorphism unique.
:::

The theorem holds for arbitrary C*-algebras. If the two algebras
are separable and preliminary, the realisation has those properties:
every nonzero irreducible is nonzero on at least one generating
ideal and restricts there irreducibly on the same Hilbert space.

:::{prf:lemma} Irreducible representations and ideals
:label: lem-rcl-ideal-irrep

Let $I\triangleleft A$ and let $\pi:A\to B(H)$ be irreducible. If
$\pi(I)\neq0$, then $\pi|_I$ is nondegenerate and irreducible, and it
determines $\pi$ up to unitary equivalence. More precisely, a
nondegenerate representation $\sigma$ of $I$ has at most one extension
to $A$.
:::

:::{prf:proof}
The closed subspace $\overline{\pi(I)H}$ is nonzero and invariant under
$\pi(A)$, so it is all of $H$. If $T$ commutes with $\pi(I)$, then
for $a\in A$ and $c\in I$,

$$
 T\pi(a)\pi(c)=T\pi(ac)=\pi(ac)T=\pi(a)\pi(c)T.
$$

Since $\pi(I)H$ is dense, $T$ commutes with $\pi(A)$ and hence is
scalar. Thus $\pi|_I$ is irreducible. Finally, if $(e_\lambda)$ is an
approximate identity for $I$ and $\rho$ extends a nondegenerate
representation $\sigma$ of $I$, then

$$
 \rho(a)\xi=\lim_\lambda \sigma(ae_\lambda)\xi
 \qquad(a\in A,\ \xi\in H).
$$

Consequently the extension, if it exists, is unique.
:::

(sec-rcl-gluing-over-an-open-cover)=
### Gluing over an open cover

Let $(X,w)$ be second countable and let $(O_i)_{i\in L}$ be an
open cover. Suppose each $A_i$ is a separable preliminary algebra
marked over $(O_i,w|_{O_i})$. Specify spectrum-preserving
isomorphisms

$$
\phi_{ij}:A_j(O_i\cap O_j)\longrightarrow A_i(O_i\cap O_j),
$$

with identity, inverse, and triple-overlap cocycle conditions.
Use these to identify the overlap ideal $J_{ij}$. Let

$$
\lambda_i^{ij}:A_i/J_{ij}\longrightarrow Q(J_{ij}),\qquad
\lambda_j^{ij}:A_j/J_{ij}\longrightarrow Q(J_{ij})
$$

be the transported Busby maps.

:::{prf:definition}
:label: def-rcl-gluing-over-an-open-cover

The gluing datum is *descent-admissible*, or simply
*admissible* in this gluing problem, if, for every pair,

$$
\lambda_i^{ij}(A_i/J_{ij})\lambda_j^{ij}(A_j/J_{ij})=0.
$$ (eq-rcl-cover-orthogonality)
:::

:::{prf:theorem} Effective gluing
:label: thm-rcl-cover-gluing

The datum is realised by a separable preliminary algebra $A$
over $(X,w)$, with the specified identifications $A(O_i)\cong A_i$,
if and only if it is admissible. Realisation is unique up to a unique
isomorphism respecting the charts. Compatible local isomorphisms
between admissible data glue uniquely.
:::

:::{prf:proof}
Necessity follows from {prf:ref}`thm-rcl-binary-gluing` inside
$A(O_i\cup O_j)$.

For sufficiency, first glue the point fibres. If
$x\in O_i\cap O_j$, the image of $J_{ij}$ in the simple quotient
$A_i/P_{i,x}\cong M_{w(x)}$ is nonzero, because the open set attached
to $J_{ij}$ contains $x$. It is therefore the entire matrix
algebra. The overlap isomorphism consequently induces an isomorphism
between the $x$-fibres of $A_i$ and $A_j$. The cocycle equation
makes these identifications independent of a chain of charts. Denote
the resulting abstract fibre by $E_x\cong M_{w(x)}$.

For each $i$, define an isometric homomorphism
$\iota_i:A_i\to\mathcal P$, where

$$
\mathcal P=\prod_{x\in X}^{\ell^\infty}E_x
$$

by quotient evaluation on $O_i$ and by zero elsewhere. It is
isometric because the irreducible quotient representations separate
the points of a C*-algebra. The maps $\iota_i$ and $\iota_j$ agree
on the identified overlap ideal.

We verify the only nonformal point, closure under mixed products. Let
$\rho_i^{ij}:A_i\to M(J_{ij})$ be the multiplier action, and transport
the corresponding action of $A_j$ to the same multiplier algebra
using $\phi_{ij}$. If $q_i:A_i\to A_i/J_{ij}$ is the quotient map,
then

$$
 q_{J_{ij}}(\rho_i^{ij}(a))=\lambda_i^{ij}(q_i(a)),
$$

and similarly for $j$. Condition
{eq}`eq-rcl-cover-orthogonality` therefore gives

$$
 \rho_i^{ij}(a)\rho_j^{ij}(b)\in J_{ij}
 \qquad(a\in A_i,\ b\in A_j).
$$

The image of this element in each fibre over $O_i\cap O_j$ is the
pointwise product of the images of $a$ and $b$, and its extension
by zero is exactly $\iota_i(a)\iota_j(b)$ in $\mathcal P$. The
adjoint condition gives the reverse mixed product. Therefore

$$
A=\overline{\sum_i \iota_i(A_i)}^{\,\|\cdot\|_{\mathcal P}}
$$ (eq-rcl-glued-algebra)

is a C*-algebra and each $\iota_i(A_i)$ is a closed ideal. Indeed,
its product with any chart lies in the same chart, and an isometric
copy of a C*-algebra is closed. An element common to the $i$- and
$j$-charts vanishes at every primitive point outside
$O_i\cap O_j$. The ideal–open-set correspondence inside $A_i$
then places it in $A_i(O_i\cap O_j)=J_{ij}$, proving that the
intersection is exactly the identified overlap ideal.

We first produce a set-theoretic bijection $X\to\operatorname{Prim}(A)$, then
check it is a homeomorphism by comparing the standard open sets
$\{P:A_i\not\subseteq P\}$ with the chart opens $O_i$.

For $x\in X$, choose $i$ with $x\in O_i$. Evaluation in the
$x$-coordinate defines a surjective irreducible representation

$$
 \epsilon_x:A\longrightarrow E_x\cong M_{w(x)},
$$

because its restriction to $A_i$ is the quotient map at $x$.

Conversely, let $\pi$ be an irreducible representation of $A$. Since
the closed linear span of the ideals $A_i$ is $A$, some $\pi(A_i)$
is nonzero. By {prf:ref}`lem-rcl-ideal-irrep`, $\pi|_{A_i}$ is a
nondegenerate irreducible representation of $A_i$, hence corresponds
under the marking of $A_i$ to a unique point $x\in O_i$. After a
unitary identification, both $\pi$ and $\epsilon_x$ extend this same
representation of $A_i$, so the uniqueness assertion in
{prf:ref}`lem-rcl-ideal-irrep` gives $\pi\simeq\epsilon_x$.
On an overlap the specified chart isomorphism identifies the two quotient
maps, so $x$ does not depend on the chosen chart. We have therefore
obtained a bijection

$$
 X\longrightarrow\operatorname{Prim}(A),\qquad x\longmapsto\ker\epsilon_x.
$$

For each $i$, the standard ideal–spectrum correspondence identifies

$$
 \{P\in\operatorname{Prim}(A):A_i\not\subseteq P\}\longrightarrow\operatorname{Prim}(A_i)
$$

homeomorphically by restriction. Under the displayed bijection this open
set is precisely $O_i$, with its prescribed marking. Since the $O_i$
cover $X$, the bijection is a homeomorphism. Its irreducible quotient at
$x$ is $E_x\cong M_{w(x)}$, so it also preserves the weight.
The same description shows that the ideal of $A$ corresponding to
$O_i$ is exactly $\iota_i(A_i)$, not merely an abstractly
isomorphic copy of the chart.

To prove separability, choose a countable subcover $(O_{i_n})_{n\geq1}$.
For every $i$,

$$
 O_i=\bigcup_n(O_i\cap O_{i_n})
 \quad\Longrightarrow\quad
 A_i=\overline{\sum_n A_i(O_i\cap O_{i_n})}.
$$

After the overlap identifications, each summand on the right is contained
in $A_{i_n}$. Hence $A=\overline{\sum_n A_{i_n}}$, which is separable
as a countable closed sum of separable algebras.

For uniqueness, let $A'$ be another marked realisation of the same
descent datum. The product of all irreducible quotient maps is faithful,
so both $A$ and $A'$ embed in $\prod_{x\in X}E_x$. Under the given
chart identifications their chart ideals have the same images, and each
algebra is the closed span of those images. Thus the two embedded algebras
agree. The same argument, applied to compatible local isomorphisms, gives
a unique global isomorphism and proves functoriality.
:::

:::{prf:theorem}
:label: thm-la-rcl-gluing

1. Let $A_1,A_2$ be C*-algebras containing a common closed ideal $J$, with
   quotients $B_i=A_i/J$ and Busby invariants $\lambda_i\colon B_i\to Q(J)$. There is a
   C*-algebra $A$ containing $A_1$ and $A_2$ as ideals, compatibly with $J$, with
   $A=A_1+A_2$ and $A_1\cap A_2=J$, if and only if
   $\lambda_1(B_1)\lambda_2(B_2)=0$; it is unique up to the unique isomorphism
   respecting both embeddings.
2.  Let $(O_i)$ be an open cover of a preliminary weighted space
   $(X,w)$, let $A_i$ be separable preliminary algebras marked over $(O_i,w|_{O_i})$, and let
   $\phi_{ij}\colon A_j(O_i\cap O_j)\to A_i(O_i\cap O_j)$ be marked isomorphisms with
   $\phi_{ii}=1$ and $\phi_{ij}\phi_{jk}=\phi_{ik}$ on triple overlaps. Identify the
   overlap ideals to $J_{ij}$, with Busby invariants
   $\lambda^{ij}_i\colon A_i/J_{ij}\to Q(J_{ij})$ and
   $\lambda^{ij}_j\colon A_j/J_{ij}\to Q(J_{ij})$. There is a separable preliminary algebra $A$
   marked over $(X,w)$ with $A(O_i)\cong A_i$ compatibly with the $\phi_{ij}$ if and only
   if the datum is *descent-admissible*:

   $$
     \lambda^{ij}_i(A_i/J_{ij})\,\lambda^{ij}_j(A_j/J_{ij})=0\qquad\text{in }Q(J_{ij})
     \text{ for all }i,j.
   $$

   The realisation is unique up to a unique isomorphism respecting the charts, and
   compatible local isomorphisms between admissible data glue uniquely.
:::

:::{prf:proof}
Item (1) is {prf:ref}`thm-rcl-binary-gluing`, and item (2) is
{prf:ref}`def-rcl-gluing-over-an-open-cover` and
{prf:ref}`thm-rcl-cover-gluing`.
:::

*Proof summary.* In a realisation of (1), $A/J\cong B_1\oplus B_2$ and its Busby
invariant restricts to $\lambda_1$ and $\lambda_2$, so their ranges multiply to zero.
Conversely, orthogonality makes $(b_1,b_2)\mapsto\lambda_1(b_1)+\lambda_2(b_2)$ a
homomorphism, and its pullback contains the two given extensions as ideals with sum
the whole algebra. For (2), necessity is (1) inside $A(O_i\cup O_j)$. For sufficiency
the overlap isomorphisms identify the point fibres $M_{w(x)}$, the charts embed
isometrically into the product of the fibres, and orthogonality makes the closed sum of
the images an algebra in which each image is an ideal. Thus the separable preliminary algebras
form a prestack over $X$ whose descent data are effective exactly when they are
admissible.

Thus restriction to a fixed cover identifies the groupoid of
marked preliminary algebras with the groupoid of *descent-admissible*
gluing data. Refinement of a realised cover preserves the
realisation. This does not say that every ordinary descent datum
is effective.

(sec-rcl-a-counterexample-over-an-already-realisable-base)=
### A counterexample over an already realisable base

:::{prf:example}
:label: ex-rcl-descent-failure

Return to $X_4$ and its canonical cover $U_\pm$ from
{prf:ref}`ex-rcl-multiplicity`; the base is realised by $A_{2,2}$.
For a rank-three projection $R\in M_4$, replace both canonical chart
ideals by

$$
D_R=\{f\in C([0,1],M_4):f(0)=\lambda R
\text{ for some }\lambda\in\mathbb C\}.
$$

These have the required local weighted spectra. Identify their
common ideal $J_4$ by the identity.
Both quotient maps have Busby invariant $z\mapsto z[R]$.
Since $[R]\ne0$, their ranges do not multiply to zero.
{prf:ref}`thm-rcl-binary-gluing` excludes realisation.

Changing the spectrum-preserving overlap gauge cannot repair the
failure. Such a gauge sends $R$ to a continuous rank-three
projection field $R'(t)$. Any two three-dimensional subspaces
of $\mathbb C^4$ intersect, so $\|RR'(t)\|=1$ for every $t>0$.
This product does not vanish at zero and has nonzero corona class.

The base and both local objects are realisable, and their overlap
ideals are isomorphic, yet the objects cannot glue. The multiplicity
demand $3+3>4$ is invisible in the weights $1+1\leq4$.
The same base with complementary projections $P_{2,2}$ and
$Q_{2,2}$ is realised by $A_{2,2}$, so the obstruction is the
cocycle, not unrealizability of $(X,w)$.
:::

(sec-rcl-transfinite)=
## Reconstruction along the homogeneous filtration

The reconstruction proceeds by successive extensions.
It uses the canonical weighted primitive-space filtration,
actual Busby maps, and the localised form of {prf:ref}`thm-busby-closure`.
The argument at a countable limit depends on distinguished ideal
embeddings, not on geometric collar neighbourhoods of the strata.

Let $(X,w)$ have the countable canonical filtration described in
[](#sec-rcl-preliminaries), with $U_\sigma=X$.
For each $S_{\alpha,n}$, choose a locally trivial $M_n$-bundle
$\mathcal E_{\alpha,n}$, and put

$$
B_\alpha=\bigoplus_{n\geq1}^{c_0}
\Gamma_0(S_{\alpha,n},\mathcal E_{\alpha,n}).
$$

The sum is over the clopen homogeneous pieces of $S_\alpha$.
Starting with $I_0=0$, choose recursively
$\tau_\alpha:B_\alpha\to Q(I_\alpha)$, and form

$$
\begin{split}
I_{\alpha+1}
&=M(I_\alpha)\oplus_{Q(I_\alpha)}B_\alpha,\\
I_\lambda&=\overline{\bigcup_{\alpha<\lambda}I_\alpha}^{\,\|\cdot\|}
\qquad(\lambda\text{ a limit ordinal}).
\end{split}
$$ (eq-rcl-recursion)

The embeddings in the union are the distinguished ideal embeddings.
In particular, the construction does not use arbitrary inductive
limits of preliminary algebras.

Inductively mark $I_\alpha$ over $U_\alpha$. For $C$ closed
in $U_\alpha$, set

$$
(\tau_\alpha)_C
=Q\bigl(I_\alpha\to I_\alpha/I_\alpha(U_\alpha\setminus C)\bigr)
\tau_\alpha.
$$

:::{prf:definition} Polarised Fell presentation
:label: def-rcl-presentation

A recursive presentation over $(X,w)$ is *spectrally admissible*,
or simply *admissible* for presentations, if

$$
\ker(\tau_\alpha)_C
=B_\alpha\bigl(S_\alpha\setminus
(\overline{C}^{\,U_{\alpha+1}}\cap S_\alpha)\bigr)
$$ (eq-rcl-recursive-admissibility)

for every $\alpha<\sigma$ and every such $C$.
A morphism of presentations is a coherent family of
spectrum-preserving layer isomorphisms
$\psi_\alpha:B_\alpha\to B'_\alpha$ and the recursively induced
isomorphisms $\theta_\alpha:I_\alpha\to I'_\alpha$, satisfying

$$
Q(\theta_\alpha)\tau_\alpha=\tau'_\alpha\psi_\alpha.
$$ (eq-rcl-recursive-isomorphism)

At limits, coherence means extension of the same map on the
increasing ideal union.
:::

:::{prf:theorem} Recursive classification
:label: thm-rcl-recursive

Admissible polarised Fell presentations over $(X,w)$ classify
separable preliminary algebras marked over $(X,w)$. More precisely,
extraction of the canonical ideals and reconstruction
{eq}`eq-rcl-recursion` give an equivalence of groupoids

$$
\mathsf{PF}(X,w)\simeq\mathsf{Prelim}(X,w)^{\cong}.
$$
:::

:::{prf:proof}
At a successor, {prf:ref}`lem-rcl-closure` applies without a
homogeneity assumption on $I_\alpha$. Condition
{eq}`eq-rcl-recursive-admissibility` is exactly the topology criterion
identifying the new spectrum with $U_{\alpha+1}$.
Every irreducible either comes from $B_\alpha$ or restricts
nontrivially to $I_\alpha$, on the same Hilbert space. Conversely,
an irreducible representation of $I_\alpha$ extends uniquely to the
pullback through the canonical action on $M(I_\alpha)$. Thus no new
primitive points occur beyond $U_\alpha\sqcup S_\alpha$, and the
matrix size at every old point is unchanged. On a new point of
$S_{\alpha,n}$, the quotient representation has dimension $n$.
The new algebra is therefore preliminary and has the prescribed
weight.

At a limit, every earlier algebra remains an ideal. A nonzero
irreducible of the norm-closed union is nonzero on an earlier
ideal, since those ideals generate the algebra. Its restriction
is irreducible by {prf:ref}`lem-rcl-ideal-irrep`, so its dimension is
finite; the same lemma shows that it is the unique extension of that
earlier representation. Hence the primitive open subsets
$\operatorname{Prim}(I_\alpha)$ cover $\operatorname{Prim}(I_\lambda)$, and on each one the
identification with $U_\alpha$ is already a homeomorphism. Since
topology is local on an open cover, these identifications glue to a
homeomorphism

$$
 \operatorname{Prim}(I_\lambda)\cong\bigcup_{\alpha<\lambda}U_\alpha=U_\lambda,
$$

and the weights agree there. Each $B_\alpha$ is separable: its
summands are section algebras over second-countable bases and the
sum over $n$ is countable. Successor extensions of separable
algebras are separable, and at a countable limit the union has a
countable dense subset. Thus the whole construction is separable.

Conversely, write $\widehat I_\alpha=A(U_\alpha)$ for the
actual canonical ideals. Fix the associated matrix bundles and marked
layer isomorphisms
$\psi_\alpha:B_\alpha\to\widehat I_{\alpha+1}/\widehat I_\alpha$.
We construct the presentation and compatible marked isomorphisms
$\theta_\alpha:I_\alpha\to\widehat I_\alpha$ simultaneously.
At zero these are the unique maps between zero algebras. Suppose
$\theta_\alpha$ has been constructed and let
$\tau_\alpha^A:\widehat I_{\alpha+1}/\widehat I_\alpha
\to Q(\widehat I_\alpha)$ be the actual extension's Busby map.
Define

$$
 \tau_\alpha=Q(\theta_\alpha)^{-1}\tau_\alpha^A\psi_\alpha.
$$

Its target is the corona of the *reconstructed* ideal
$I_\alpha$, as required in {prf:ref}`def-rcl-presentation`.
{prf:ref}`lem-rcl-closure` transports the localised-kernel condition
through $\theta_\alpha$ and $\psi_\alpha$. The pullback
correspondence gives $\theta_{\alpha+1}$, with multiplier map
$M(\theta_\alpha)$ and quotient map $\psi_\alpha$; it extends
$\theta_\alpha$. At a limit, the coherent isometry on the ideal
union extends to its norm closure. Its range is
$\widehat I_\lambda$, since the ideal associated with a union
of open sets is the closed sum of their ideals. This constructs a
spectrally admissible presentation with $\theta_\sigma:I_\sigma\cong_X A$,
and establishes essential surjectivity. These compatible maps are
also the reconstruction–extraction comparison isomorphisms used
in [](#sec-rcl-cohomology).

Equation {eq}`eq-rcl-recursive-isomorphism` gives the successor
isomorphism by the explicit pullback formula. At limits, the
coherent isometry on the ideal union has a unique extension to
the completion. Conversely, a marked isomorphism preserves every
canonical ideal and gives these layer and extension maps.
The constructions are inverse up to the canonical compatible
isomorphisms, proving the groupoid equivalence.
:::

:::{prf:theorem}
:label: thm-la-rcl-recursive

Let $(X,w)$ be a preliminary weighted space with canonical filtration of
length $\sigma$. A *recursive presentation* over $(X,w)$ consists of locally
trivial $M_n$-bundles $\mathcal E_{\alpha,n}$ over the layers $S_{\alpha,n}$, with

$$
B_\alpha=\textstyle\bigoplus^{c_0}_{n\geq1}\Gamma_0(S_{\alpha,n},\mathcal E_{\alpha,n}),
$$

and homomorphisms $\tau_\alpha\colon B_\alpha\to Q(I_\alpha)$ chosen recursively, where
$I_0=0$, $I_{\alpha+1}$ is the extension of $B_\alpha$ by $I_\alpha$ with Busby invariant
$\tau_\alpha$, and $I_\lambda$ is the closure of $\bigcup_{\alpha<\lambda}I_\alpha$ at
limits. It is *spectrally admissible* if each $\tau_\alpha$ is
$U_{\alpha+1}$-admissible in the sense of {prf:ref}`thm-la-rcl-topology`, for the
decomposition $U_{\alpha+1}=U_\alpha\sqcup S_\alpha$. Morphisms of presentations are
families of marked isomorphisms $\psi_\alpha\colon B_\alpha\to B'_\alpha$ with
$Q(\theta_\alpha)\tau_\alpha=\tau'_\alpha\psi_\alpha$, where $\theta_\alpha\colon I_\alpha\to
I'_\alpha$ is the isomorphism induced recursively. Then reconstruction $P\mapsto
I_\sigma$ and extraction of the canonical ideals $A(U_\alpha)$ give an equivalence
between the groupoid $\mathsf{PF}(X,w)$ of spectrally admissible presentations and the
groupoid $\mathsf{Prelim}(X,w)^{\cong}$ of separable preliminary algebras marked over $(X,w)$
with marked isomorphisms.
:::

:::{prf:proof}
This is {prf:ref}`def-rcl-presentation` and {prf:ref}`thm-rcl-recursive`.
:::

*Proof summary.* At a successor stage {prf:ref}`thm-la-rcl-topology`, which
needs no homogeneity of the ideal for this direction, identifies the spectrum of the
new extension with $U_{\alpha+1}$ and shows that no point changes its weight. At a
limit stage every earlier algebra stays an ideal of the closed union, and a nonzero
irreducible representation of the union is nonzero on an earlier stage, so the
spectrum is $U_\lambda$. Conversely the canonical ideals $A(U_\alpha)$ of a marked algebra
form such a tower, the layers $A(S_{\alpha,n})$ are homogeneous with Fell's bundles,
and the Busby invariants of the successive extensions form a presentation;
uniqueness of extensions of isomorphisms through multipliers gives full faithfulness.

For unmarked isomorphism, additionally allow weight-preserving
homeomorphisms of the bases and transport all data along them.
They preserve the canonical filtration. If $w\equiv n$, the
filtration has one layer, no nontrivial attaching map remains,
and the theorem is exactly Fell's matrix bundle classification.

:::{prf:remark} The geometric boundary model is an additional specialisation
:label: rem-rcl-boundary-specialization

Although {prf:ref}`rem-rcl-automatic-hypotheses` makes the recursive Busby
classification available at every stage of the canonical stratification,
the boundary-configuration models of [](#sec-rcl-flat) and
[](#sec-rcl-bundles) assume that the entire open ideal is a homogeneous
matrix bundle section algebra over a Hausdorff base. An accumulated
$I_\alpha$
may instead be nonhomogeneous, have non-Hausdorff primitive spectrum, and
have unbounded irreducible dimensions. {prf:ref}`thm-rcl-recursive` still
uses its actual corona $Q(I_\alpha)$, but no uniform finite-dimensional
model of that corona is asserted.
:::

(sec-rcl-cohomology)=
## The admissible nonabelian Čech invariant

We now fix a preliminary space $(X,w)$. By
{prf:ref}`prop-rcl-canonical-filtration`, its canonical homogeneous
filtration is countable. The set of algebras marked over $(X,w)$ is
allowed to be empty.

(sec-rcl-the-algebra-prestack-and-its-presentation-model)=
### The algebra prestack and its presentation model

For an open subset $V\subseteq X$, let $\mathfrak A_w(V)$ be the
groupoid of separable preliminary C*-algebras marked over
$(V,w|_V)$, with marked *-isomorphisms as arrows. If $W\subseteq V$,
put

$$
 A|_W=A(W).
$$

Marked isomorphisms preserve the ideal–open-set correspondence and
therefore restrict to these ideals. For $Z\subseteq W\subseteq V$,
the ideal identities give

$$
 (A|_W)|_Z=A|_Z,
$$

and the same equality holds on arrows. Thus $V\mapsto\mathfrak A_w(V)$ is a contravariant
pseudofunctor (indeed, after the displayed identifications it is strict), or equivalently a
category fibred in groupoids over the open-set site. We use a universe, or a fixed small
collection of representatives, to suppress size issues.

For $A,B\in\mathfrak A_w(V)$, write
$\underline{\operatorname{Isom}}_V(A,B)$ for the presheaf whose value at
$W\subseteq V$ is the set of marked isomorphisms
$A(W)\to B(W)$.

:::{prf:lemma} Isomorphisms form sheaves
:label: lem-rcl-isom-sheaf

For every $A,B\in\mathfrak A_w(V)$, the presheaf
$\underline{\operatorname{Isom}}_V(A,B)$ is a sheaf. Consequently
$\mathfrak A_w$ is a prestack in groupoids.
:::

:::{prf:proof}
Suppose $\{V_i\}$ covers $V$ and

$$
f_i:A(V_i)\longrightarrow B(V_i)
$$

are marked isomorphisms agreeing after restriction to every
intersection. At a point $x\in V_i\cap V_j$, the image of the overlap
ideal in the simple quotient $A/P_x\cong M_{w(x)}$ is nonzero and
hence is the whole quotient. The maps $f_i$ therefore determine a
well-defined fibre isomorphism $f_x$ at every $x\in V$.

The chart ideals generate $A$. On their algebraic sum put

$$
f\left(\sum_{k=1}^r a_k\right)=\sum_{k=1}^r f_{i_k}(a_k),
\qquad a_k\in A(V_{i_k}).
$$ (eq-rcl-glue-isomorphism)

If $\sum_k a_k=0$, its image under every irreducible point quotient
is zero after applying $f_x$. Hence the right-hand side of
{eq}`eq-rcl-glue-isomorphism` is zero. The same fibre calculation proves
multiplicativity: if $a\in A(V_i)$ and $b\in A(V_j)$, then
$ab\in A(V_i\cap V_j)$, where the two local maps agree. It also
proves preservation of involution and isometry, using

$$
 \|a\|=\sup_{x\in V}\|a+P_x\|,
$$

because primitive quotient representations form a faithful family.
The map therefore extends to an isometric homomorphism $A\to B$.
Applying the construction to the local inverses proves surjectivity.
Uniqueness follows because the chart ideals generate $A$. The
argument applies over every open subset, which is precisely the sheaf
condition.
:::

We next give recursive presentations the restriction structure induced
by their concrete reconstruction. Put

$$
 \mathfrak P_w(V)=\mathsf{PF}(V,w|_V),
$$ (eq-rcl-prestack-definition)

the groupoid of spectrally admissible recursive polarised Fell presentations on
$V$. Its objects consist of the layer bundles, successor-stage Busby
maps, localised-kernel conditions, and limit completions in
{prf:ref}`def-rcl-presentation`; its arrows are the coherent bundle and
extension isomorphisms defined there. Reconstruction gives an equivalence
of groupoids

$$
 R_V:\mathfrak P_w(V)\overset{\simeq}{\longrightarrow}\mathfrak A_w(V)
$$ (eq-rcl-local-equivalence)

by {prf:ref}`thm-rcl-recursive`.

The proof of {prf:ref}`thm-rcl-recursive` constructs an extraction
quasi-inverse $E_V$: from a marked algebra it takes the canonical
homogeneous ideals, their associated matrix bundles, and their Busby maps.
Fix an adjoint equivalence $R_V\dashv E_V$, with unit and counit

$$
 \eta_V:1_{\mathfrak P_w(V)}\longrightarrow E_VR_V,
 \qquad
 \varepsilon_V:R_VE_V\longrightarrow1_{\mathfrak A_w(V)}.
$$

For an inclusion
$j:W\hookrightarrow V$, define

$$
 j^*P:=E_W\bigl((R_VP)|_W\bigr),
 \qquad
 j^*u:=E_W\bigl((R_Vu)|_W\bigr).
$$ (eq-rcl-transported-restriction)

If $k:Z\hookrightarrow W$, the restriction of the counit supplies the
comparison isomorphism

$$
\begin{aligned}
 k^*j^*P
 &=E_Z\bigl((R_WE_W((R_VP)|_W))|_Z\bigr)\\
 &\xrightarrow{\ E_Z((\varepsilon_W)|_Z)\ }
 E_Z((R_VP)|_Z)=(j\circ k)^*P.
\end{aligned}
$$

Operationally, this first reconstructs the algebra, applies the open
localisation of {prf:ref}`thm-rcl-open-localization` at every successor
stage, and extracts the resulting canonical presentation. The nested
restriction formula of {prf:ref}`lem-rcl-nested` is reflected in the
comparison above. For the identity inclusion,
$\eta_V:P\to E_VR_VP$ is the unit
comparison. Naturality of $\varepsilon$ and the triangle identities
give the associativity and unit coherence of these comparison isomorphisms. Hence $\mathfrak P_w$ is a well-defined
pseudofunctor, and the counits make $R=(R_V)_V$ a pseudonatural
equivalence $\mathfrak P_w\simeq\mathfrak A_w$. Replacing the chosen
adjoint quasi-inverses produces a pseudonaturally equivalent prestack, so
none of the descent sets below depends on the choice of adjoint-equivalence
data. Since prestackness
is invariant under equivalence, {prf:ref}`lem-rcl-isom-sheaf` also says that
isomorphisms between objects of $\mathfrak P_w$ form sheaves.

The lemma gives descent for arrows. Descent for objects is more
restrictive: {prf:ref}`thm-rcl-cover-gluing` and
{prf:ref}`ex-rcl-descent-failure` show that ordinary object descent is
not effective unless one imposes corona orthogonality. This is the
distinction between the sheaf condition for arrows and effectiveness
of object descent, the two conditions in {prf:ref}`def-stack`.

(sec-rcl-cocycles-and-descent-admissibility)=
### Cocycles and descent admissibility

Let $\mathcal U=\{U_i\}_{i\in L}$ be an open cover of $X$, and put
$U_{ij}=U_i\cap U_j$. A $\mathfrak P_w$-valued Čech cocycle on
$\mathcal U$ is a family

$$
P_i\in\mathfrak P_w(U_i),\qquad
g_{ij}:P_j|_{U_{ij}}\overset{\cong}{\longrightarrow}P_i|_{U_{ij}},
$$ (eq-rcl-presentation-cocycle)

such that

$$
g_{ii}=1,\qquad g_{ij}g_{jk}=g_{ik}
\quad\text{on }U_i\cap U_j\cap U_k.
$$ (eq-rcl-cech-equations)

The canonical comparison isomorphisms for restriction are understood.

Reconstruct $A_i$ from $P_i$. For a pair $i,j$, set

$$
J_i=A_i(U_{ij}),\qquad J_j=A_j(U_{ij}),
\qquad B_i^{ij}=A_i/J_i,\qquad B_j^{ij}=A_j/J_j.
$$

The isomorphism $g_{ij}$ identifies $J_j$ with $J_i$. Let

$$
\lambda_i^{ij}:B_i^{ij}\longrightarrow Q(J_i),\qquad
\lambda_j^{ij}:B_j^{ij}\longrightarrow Q(J_j)
$$

be the Busby maps of the two chart extensions.

:::{prf:definition} Descent-admissible cocycle
:label: def-rcl-admissible-cocycle

The cocycle $(P_i,g_{ij})$ is *descent-admissible*, or simply
*admissible* for cocycles, if, for every pair
$i,j$,

$$
\lambda_i^{ij}(B_i^{ij})\,
Q(g_{ij})\bigl(\lambda_j^{ij}(B_j^{ij})\bigr)=0
\qquad\text{in }Q(J_i).
$$ (eq-rcl-cohomological-orthogonality)
:::

This is a condition on the displayed local objects and transition
maps; it does not define descent admissibility by first assuming that a global
algebra exists. By {prf:ref}`thm-rcl-cover-gluing`, it is equivalent to
effective realisation by an algebra in which the $A_i$ are the
ideals corresponding to the sets $U_i$.

A gauge change consists of isomorphisms $h_i:P_i\to P_i'$ and the
transition maps

$$
g_{ij}'=h_i g_{ij}h_j^{-1}.
$$ (eq-rcl-gauge-change)

We also allow passage to refinements of the cover. Two cocycles are
*equivalent* when they become gauge equivalent on a common
refinement.

:::{prf:lemma} Invariance under gauge and refinement
:label: lem-rcl-admissibility-invariant

Admissibility is invariant under gauge change. It is preserved and
reflected by refinement. Hence it is a property of an equivalence
class of presentation-valued Čech cocycles.
:::

:::{prf:proof}
If a cocycle is descent-admissible, {prf:ref}`thm-rcl-cover-gluing` realises it
by a global algebra. A gauge change only replaces the chosen
identifications of its chart ideals, so the changed datum is realised
and therefore satisfies {eq}`eq-rcl-cohomological-orthogonality`. Apply
the inverse gauge for the converse.

Restricting a realisation to a refinement proves preservation. For
reflection, suppose that a refinement is realised by an algebra $B$.
Write $V_a$ for the refined open sets and choose an original chart
$U_{r(a)}$ containing each $V_a$. For a fixed original chart $U_i$,
the sets $U_i\cap V_a$ cover $U_i$. On each such set, compose the
refined chart identification for $B$ with the original transition
isomorphism from $A_{r(a)}$ to $A_i$. The cocycle equation makes
these maps agree on intersections, so {prf:ref}`lem-rcl-isom-sheaf`
glues them to an isomorphism $B(U_i)\cong A_i$. These isomorphisms induce the original transition maps on
overlaps, again by uniqueness. Thus $B$ realises the original datum,
which must be descent-admissible.
:::

In particular, neither finer covers nor different trivialisations can
repair a cocycle that fails descent admissibility.

(sec-rcl-definition-and-completeness-of-the-invariant)=
### Definition and completeness of the invariant

Define

$$
\mathcal H_{\mathrm{PF}}(X,w)=
\frac{\{\text{descent-admissible }\mathfrak P_w\text{-valued cocycles on open covers of }X\}}
{\text{gauge equivalence and common refinement}}.
$$ (eq-rcl-hpf-definition)

It is a set, possibly empty. There is no preferred basepoint until a
reference algebra is chosen.

Given a marked preliminary algebra $A$, choose an open cover, extract
presentations of the ideals $A(U_i)$, and use the canonical
identifications of the overlap ideals. Put

$$
c_{\mathrm{PF}}(A)=[(P_i(A),g_{ij}(A))]
\in\mathcal H_{\mathrm{PF}}(X,w).
$$ (eq-rcl-class-map)

:::{prf:theorem} Classification by admissible descent
:label: thm-rcl-complete-cech

The class {eq}`eq-rcl-class-map` is independent of all choices, and the
assignment $A\mapsto c_{\mathrm{PF}}(A)$ induces a bijection

$$
\frac{\{\text{separable preliminary C*-algebras marked over }(X,w)\}}
{\text{marked *-isomorphism}}
\ \overset{\sim}{\longrightarrow}\
\mathcal H_{\mathrm{PF}}(X,w).
$$ (eq-rcl-complete-classification)

In particular,

$$
A\cong_X B\quad\Longleftrightarrow\quad
c_{\mathrm{PF}}(A)=c_{\mathrm{PF}}(B).
$$
:::

:::{prf:proof}
The cocycle extracted from a global algebra is descent-admissible: inside the
ideal $A(U_i\cup U_j)$, the product of the two chart ideals lies in
their intersection, so {prf:ref}`thm-rcl-binary-gluing` gives
{eq}`eq-rcl-cohomological-orthogonality`. Different presentations of the
same chart are related by a gauge change, and two covers have a common
refinement. {prf:ref}`lem-rcl-admissibility-invariant` therefore proves
that {eq}`eq-rcl-class-map` is well-defined.

For surjectivity, take a descent-admissible cocycle, reconstruct every chart
algebra $A_i$, and apply {prf:ref}`thm-rcl-cover-gluing`. The resulting
separable preliminary algebra has the prescribed marked weighted
spectrum and induces the given cocycle.

For injectivity, equality of two classes supplies, after common
refinement, compatible isomorphisms between the corresponding chart
ideals. {prf:ref}`lem-rcl-isom-sheaf` glues them to a marked isomorphism of
the global algebras. Conversely, a marked global isomorphism restricts
to a gauge equivalence between the extracted cocycles.
:::

:::{prf:remark} Where the content lies
:label: rem-rcl-content

{prf:ref}`thm-la-rcl-recursive` supplies the recursive coefficient objects and
{prf:ref}`thm-la-rcl-gluing`(2)
identifies the effective local cocycles; {prf:ref}`thm-la-rcl-cech` packages those two
results by gauge and refinement. Since the one-set cover $\{X\}$ is
allowed, every descent-admissible class has a global-presentation
representative, so no further quotient beyond isomorphism is hidden.
The data remain explicit—the layer bundles and Busby maps of
{prf:ref}`def-rcl-presentation`, the topology test
{eq}`eq-rcl-recursive-admissibility`, and the descent test
{eq}`eq-rcl-cohomological-orthogonality`—although the corona
homomorphisms need not be easy to enumerate.
:::

:::{prf:example} A worked descent-admissible cocycle
:label: ex-rcl-worked-cocycle

Fix positive integers $p,q$, put $N=p+q$, and abbreviate
$P=P_{p,q}$, $Q=Q_{p,q}$. On $X_N$, use the canonical cover,
chart algebras $D^+_{p,q},D^-_{p,q}$, and common ideal $J_N$ from
{prf:ref}`ex-rcl-multiplicity`. The identity is the transition
isomorphism on $U_+\cap U_-=(0,1]$, and the quotient Busby maps are

$$
 \lambda_+(z)=z[P],\qquad \lambda_-(z)=z[Q]
 \quad\text{in }Q(J_N).
$$

Since $PQ=0$, the corona-orthogonality condition holds. Then {prf:ref}`thm-la-rcl-gluing`(2)
glues the cocycle to the pullback with Busby map

$$
\mathbb C\oplus\mathbb C\longrightarrow Q(J_N),\qquad
 (\lambda,\mu)\longmapsto[\lambda P+\mu Q].
$$

The pullback condition is exactly the defining boundary condition for
$A_{p,q}$, so the cocycle represents
$c_{\mathrm{PF}}(A_{p,q})$. This gives a
nonconstant-weight class for which descent admissibility, gluing, and
reconstruction can all be read directly from the two complementary
corona projections.
:::

For unmarked isomorphism, let $\operatorname{Homeo}(X,w)$ act by
transport of presentations. The unmarked classification is the orbit
set

$$
\mathcal H_{\mathrm{PF}}(X,w)/\operatorname{Homeo}(X,w).
$$ (eq-rcl-unmarked-orbits)

(sec-rcl-stackification-and-the-degree-convention)=
### Stackification and the degree convention

For a cover $\mathcal U=\{U_i\}$, let $\mathrm{DD}(\mathcal U,\mathfrak P_w)$ be the groupoid of
pairs $(P_i,g_{ij})$ satisfying {eq}`eq-rcl-presentation-cocycle`–{eq}`eq-rcl-cech-equations`;
its arrows are the gauge changes {eq}`eq-rcl-gauge-change`. Let $\mathfrak D(X,\mathfrak P_w)$
be the cover groupoid whose objects are pairs $(\mathcal U,\xi)$, with
$\xi\in\mathrm{DD}(\mathcal U,\mathfrak P_w)$. An arrow is a compatible family of local
isomorphisms between the restrictions of two such data on a common refinement, with refinement
maps to both covers. Two representatives give the same arrow if they agree on a further common
refinement, using the transition and restriction comparison maps. Composition is local
composition after passage to a common refinement; identities and inverses are defined in the
same way. The sheaf property for isomorphisms ensures independence of these choices. This is the
construction of the stackification by covers, rather than an identification of the object and
arrow sets themselves. Thus $\pi_0\mathfrak D(X,\mathfrak P_w)$ is the unrestricted cover-level
quotient. The set in {eq}`eq-rcl-hpf-definition` is its descent-admissible subset, obtained by
imposing corona orthogonality.

:::{prf:proposition} Cover model for stackification
:label: prop-rcl-cover-stackification

For any stackification $a\mathfrak P_w$, there is an equivalence,
canonical up to natural isomorphism,

$$
 \mathfrak D(X,\mathfrak P_w)\simeq(a\mathfrak P_w)(X).
$$
:::

:::{prf:proof}
{prf:ref}`lem-rcl-isom-sheaf` and the equivalence
{eq}`eq-rcl-local-equivalence` show that the isomorphism presheaves of
$\mathfrak P_w$ are sheaves. This is precisely the prestack
condition of {prf:ref}`def-stack`. The canonical functor
$j:\mathfrak P_w\to a\mathfrak P_w$ is therefore fully faithful on
each open set and locally essentially surjective.

Given $z\in(a\mathfrak P_w)(X)$, choose a cover and isomorphisms
$j(P_i)\cong z|_{U_i}$. Full faithfulness uniquely lifts their
transition isomorphisms to arrows $g_{ij}$ in $\mathfrak P_w$,
and faithfulness gives the cocycle equation. Conversely, any such
cocycle glues in the stack $a\mathfrak P_w$. Full faithfulness
identifies arrows between the glued objects with compatible local
arrows; different choices agree after common refinement. These are
exactly the objects and arrows of $\mathfrak D(X,\mathfrak P_w)$.
:::

Accordingly, put

$$
 \check{\mathbb H}^{0}(X,\mathfrak P_w)
 :=\pi_0\mathfrak D(X,\mathfrak P_w)
 \cong\pi_0\bigl((a\mathfrak P_w)(X)\bigr).
$$ (eq-rcl-hypercohomology)

This full set imposes no corona orthogonality. Let
$\check{\mathbb H}^{0}_{\mathrm{ad}}(X,\mathfrak P_w)$ denote the
well-defined subset represented by descent-admissible data. {prf:ref}`lem-rcl-admissibility-invariant` and
{prf:ref}`thm-rcl-complete-cech` give

$$
\mathcal H_{\mathrm{PF}}(X,w)
 \cong
\check{\mathbb H}^{0}_{\mathrm{ad}}(X,\mathfrak P_w)
 \subseteq
\check{\mathbb H}^{0}(X,\mathfrak P_w).
$$ (eq-rcl-admissible-hypercohomology)

The degree-zero notation in {eq}`eq-rcl-hypercohomology` is our convention for groupoid-valued
coefficients. For a sheaf of groups $\mathcal G$, let $B\mathcal G$ denote the one-object
prestack with automorphism sheaf $\mathcal G$. Its stackification is the stack of
$\mathcal G$-torsors: the trivial torsors give a fully faithful local presentation and every
torsor is locally trivial ({prf:ref}`ex-torsors-forms`). Thus the classical cocycle–torsor
correspondence gives

$$
 \check{\mathbb H}^{0}(X,B\mathcal G)
 \cong\check H^1(X,\mathcal G)
 \cong H^1(X,\mathcal G).
$$

Here $H^1$ denotes torsor classes, which are compared with cocycles and their refinements in
{prf:ref}`def-nonabelian-cech`. We therefore call the left side of
{eq}`eq-rcl-admissible-hypercohomology` the *admissible Čech descent invariant*. It need not be
the object set of a substack with unrestricted descent, as {prf:ref}`ex-rcl-descent-failure`
shows.

(sec-rcl-a-fixed-local-model-and-ordinary-first-cohomology)=
### A fixed local model and ordinary first cohomology

Assume that $A_0$ is one marked realisation over $(X,w)$. Define
the sheaf of groups

$$
\mathcal G_{A_0}(V)=\operatorname{Aut}_V(A_0(V)),
$$ (eq-rcl-automorphism-sheaf)

where the automorphisms preserve the marking over $V$.
{prf:ref}`lem-rcl-isom-sheaf` shows that this is a sheaf.

A marked algebra $A$ is an $X$-*local form* of $A_0$ if
every point has an open neighbourhood $V$ on which
$A(V)\cong_V A_0(V)$. Choosing local identifications gives a cocycle

$$
g_{ij}\in\mathcal G_{A_0}(U_{ij}),\qquad
g_{ij}g_{jk}=g_{ik}.
$$

Apply {prf:ref}`def-rcl-admissible-cocycle` to the chart algebras
$A_0(U_i)$ with these transitions. Let

$$
\check H^1_{\mathrm{ad}}(X,\mathcal G_{A_0})
\subseteq\check H^1(X,\mathcal G_{A_0})
$$ (eq-rcl-admissible-h1)

be the subset of classes that satisfy corona orthogonality. The trivial
class is descent-admissible because it is realised by $A_0$.

:::{prf:corollary} Cohomology of local forms
:label: cor-rcl-local-forms

There is a natural bijection

$$
\frac{\{A:A\text{ is a marked }X\text{-local form of }A_0\}}
{\text{marked *-isomorphism}}
\ \cong\
\check H^1_{\mathrm{ad}}(X,\mathcal G_{A_0}).
$$ (eq-rcl-local-forms)
:::

:::{prf:proof}
Local identifications give the cocycle, and changing the
identifications gives the usual nonabelian coboundary. A class is
realised precisely when {eq}`eq-rcl-cohomological-orthogonality` holds.
{prf:ref}`thm-rcl-complete-cech` gives injectivity and surjectivity onto
the descent-admissible subset.
:::

The relation to the classification of forms in {prf:ref}`ex-torsors-forms` is exact. That
classification identifies the objects locally isomorphic to an object $x$ in a *stack* with
torsors under its automorphism sheaf, by $y\mapsto\underline{\operatorname{Isom}}(x,y)$. Choose
a presentation $P_0$ of $A_0$ and apply this theorem to $j(P_0)$ in $a\mathfrak P_w$. Full
faithfulness of $j$ and {eq}`eq-rcl-local-equivalence` identify its automorphism sheaf with
$\mathcal G_{A_0}$. Thus every class in $H^1(X,\mathcal G_{A_0})$ gives a local form in the
stackification. The forms in the essential image of actual marked algebras are characterised by
{prf:ref}`thm-la-rcl-gluing`(2): these are precisely the descent-admissible classes. For a
realised form the corresponding torsor is its local-isomorphism sheaf. Applying the
classification of forms directly to the original prestack would omit its stack hypothesis and
hence the requirement that the chart algebras occur as ideals with the prescribed products.

The choice of category and gauges is essential in other cohomological bundle classifications as
well. The classification of projective limits of Banach vector bundles over a Banach manifold
uses the group of compatible invertible operators and isomorphisms that are themselves
compatible projective limits. That is a genuine nonabelian $H^1$ classification, but its
compatible charts give locally trivial bundles. The additional issue here is effectiveness as
algebra *ideals*, which can fail even for an ordinary automorphism-sheaf cocycle. Neither an
inverse-limit construction nor its cohomological quotient replaces the increasing-ideal
completion or corona-orthogonality test used here.

If one chooses a representative $A_\ell$ of each realised local
isomorphism type, where two realisations have the same type when they
are locally marked-isomorphic at every point, then the full
classification decomposes as

$$
\frac{\{\text{marked preliminary algebras over }(X,w)\}}{\cong_X}
\ \cong\
\bigsqcup_\ell
\check H^1_{\mathrm{ad}}(X,\mathcal G_{A_\ell}).
$$ (eq-rcl-component-decomposition)

This description is noncanonical and presupposes knowledge of the
local types. The global presentation prestack $\mathfrak P_w$
retains those types as its object data and avoids making such a choice.

(sec-rcl-unrestricted-can-overcount)=
### Unrestricted $H^1$ can overcount

Ordinary first cohomology classifies all forms in the stackification.
The following example shows that some of those forms have no algebraic
realisation, even for one fixed local model.

:::{prf:example} A nonrealisable automorphism cocycle
:label: ex-rcl-h1-overcount

Specialise the doubled-endpoint family of
{prf:ref}`ex-rcl-multiplicity` to $p=q=2$, and put

$$
A_0=A_{2,2},\qquad P=P_{2,2},\qquad Q=Q_{2,2}.
$$

Thus the marked base is $X_4$, the canonical charts are
$D^+_{2,2}$ and $D^-_{2,2}$, their common ideal is $J_4$, and
their quotient Busby maps are $z\mapsto z[P]$ and $z\mapsto z[Q]$.
The identity transition is descent-admissible because $PQ=0$.

Choose a unitary $W\in M_4$ such that $WQW^*=P$, and on the
overlap use the spectrum-preserving automorphism

$$
g_{+-}=\operatorname{Ad} W\in\mathcal G_{A_0}((0,1]).
$$

Together with its inverse, this is an ordinary two-chart Čech
cocycle. Its descent-admissibility product, however, is

$$
[P]\,Q(g_{+-})([Q])=[P]^2=[P]\ne0.
$$ (eq-rcl-h1-nonorthogonal)

It therefore has no global algebraic realisation. By {prf:ref}`lem-rcl-admissibility-invariant`, neither gauge change nor refinement
can repair the class. In particular, the class is nontrivial in
ordinary $\check H^1$, because the trivial class is descent-admissible.
Thus

$$
\check H^1_{\mathrm{ad}}(X,\mathcal G_{A_0})
\ne\check H^1(X,\mathcal G_{A_0}).
$$ (eq-rcl-h1-proper-subset)
:::

The example rules out the assertion that unrestricted
$\check H^1(X,\mathcal G_{A_0})$ classifies the algebraic local forms
of $A_0$. Its class, although not descent-admissible, still defines a torsor and a form
in the stackification, in agreement with {prf:ref}`ex-torsors-forms`. The
presentation prestack retains the full local algebra data, but one must
likewise restrict its unrestricted descent set to descent-admissible
classes. A geometric replacement for these coefficients must
retain this distinction; see [](#sec-rcl-conclusion).

(sec-rcl-the-homogeneous-case-and-information-retained)=
### The homogeneous case and information retained

:::{prf:proposition} Homogeneous specialisation
:label: prop-rcl-homogeneous

If $w\equiv n$, then $X$ is locally compact Hausdorff,
descent admissibility is automatic, and

$$
\boxed{\quad
\mathcal H_{\mathrm{PF}}(X,n)
\cong\check H^1(X,\mathcal{PU}(n)).
\quad}
$$ (eq-rcl-recover-fell)

Here $\mathcal{PU}(n)$ is the sheaf of continuous
$\operatorname{PU}(n)$-valued maps and the right side is the usual nonabelian
pointed set.
:::

:::{prf:proof}
The weight inequality permits at most one limit for a Fell-convergent
sequence in $X$; the proof of
{prf:ref}`prop-rcl-canonical-filtration` therefore shows that $X$
is Hausdorff. Its canonical filtration has one homogeneous layer and
no attaching maps. By Fell's theorem, every local presentation is a
locally trivial $M_n$-bundle. After passage to bundle-trivialising
covers, a presentation cocycle is exactly a family

$$
g_{ij}:U_i\cap U_j\longrightarrow\operatorname{PU}(n),\qquad
g_{ij}g_{jk}=g_{ik}.
$$

Such a cocycle glues to a locally trivial $M_n$-bundle, whose section
algebra realises the chart ideals. The necessity direction of
{prf:ref}`thm-rcl-cover-gluing` therefore makes corona orthogonality
automatic. Complementary quotient pieces need not be zero, even in
the homogeneous case.
Gauge and refinement are precisely the usual equivalence relation for
nonabelian Čech $H^1$, proving the formula.
:::

:::{prf:corollary} Low-dimensional homogeneous computations
:label: cor-rcl-homogeneous-computations

Let $n\geq2$. If $X$ is a finite CW complex of dimension at most
three, then there is a natural identification of pointed sets

$$
 \mathcal H_{\mathrm{PF}}(X,n)\longleftrightarrow H^2(X,\mathbb Z/n).
$$

For spheres one obtains

$$
\begin{array}{c|cccc}
X&S^1&S^2&S^3&S^4\\ \hline
\mathcal H_{\mathrm{PF}}(X,n)
&\{*\}&\mathbb Z/n&\{*\}&\mathbb Z .
\end{array}
$$
:::

:::{prf:proof}
On a paracompact base, $\check H^1(X,\mathcal{PU}(n))$ classifies
principal $\operatorname{PU}(n)$-bundles and hence agrees with
$[X,B\operatorname{PU}(n)]$.
The classifying space is simply connected and has
$\pi_2(B\operatorname{PU}(n))=\pi_1(\operatorname{PU}(n))\cong\mathbb Z/n$ and
$\pi_3(B\operatorname{PU}(n))=\pi_2(\operatorname{PU}(n))=0$. Its third Postnikov section
is therefore $K(\mathbb Z/n,2)$, so cellular obstruction theory
gives the assertion in dimension at most three.
For $S^d$,
clutching identifies the set with $\pi_{d-1}(\operatorname{PU}(n))$ for $d\geq2$.
Now use

$$
 \pi_1(\operatorname{PU}(n))\cong\mathbb Z/n,\qquad
 \pi_2(\operatorname{PU}(n))=0,\qquad
 \pi_3(\operatorname{PU}(n))\cong\mathbb Z.
$$

Bundles over $S^1$ are trivial because $\operatorname{PU}(n)$ is connected.
:::

:::{prf:theorem}
:label: thm-la-rcl-cech

For an open set $V\subseteq X$ let $\mathfrak P_w(V)$ be the groupoid of
spectrally admissible presentations over $(V,w|_V)$, restricted to smaller open sets by
localising the Busby invariants. A $\mathfrak P_w$-valued cocycle on an open cover
$(U_i)$ consists of $P_i\in\mathfrak P_w(U_i)$ and isomorphisms $g_{ij}$ between their
restrictions to $U_i\cap U_j$ satisfying the cocycle equations; it is
*descent-admissible* if the algebras reconstructed from the $P_i$ and glued along
the $g_{ij}$ satisfy the orthogonality of {prf:ref}`thm-la-rcl-gluing`(2). Let
$\mathcal H_{\mathrm{PF}}(X,w)$ be the set of descent-admissible cocycles modulo gauge
equivalence and common refinement. Then descent admissibility is invariant under gauge
changes and refinement, and $A\mapsto c_{\mathrm{PF}}(A)$, the class of the
presentations of the chart ideals $A(U_i)$, is a bijection

$$
\{\text{separable preliminary algebras marked over }(X,w)\}/{\cong_X}\ \longrightarrow\
\mathcal H_{\mathrm{PF}}(X,w)
$$

If $w\equiv n$, then $X$ is locally compact Hausdorff, descent admissibility is automatic, and
$\mathcal H_{\mathrm{PF}}(X,n)\cong\check H^1(X,\mathcal{PU}(n))$; for a finite CW complex $X$
of dimension at most three and $n\geq2$ this is $H^2(X,\mathbb Z/n)$, and for the spheres
$S^1,S^2,S^3,S^4$ it is $\{*\}$, $\mathbb Z/n$, $\{*\}$, and $\mathbb Z$.
:::

:::{prf:proof}
The bijection is {prf:ref}`def-rcl-admissible-cocycle`,
{prf:ref}`lem-rcl-admissibility-invariant`, and {prf:ref}`thm-rcl-complete-cech`;
the homogeneous case is {prf:ref}`prop-rcl-homogeneous` and
{prf:ref}`cor-rcl-homogeneous-computations`.
:::

*Proof summary.* The cocycle of a global algebra is admissible by
{prf:ref}`thm-la-rcl-gluing`(1) inside $A(U_i\cup U_j)$; a realisation of a gauge
change or of a refinement of a datum is a realisation of the datum itself, so
admissibility is invariant and $c_{\mathrm{PF}}$ is well defined. Surjectivity
reconstructs the charts by {prf:ref}`thm-la-rcl-recursive` and glues them by
{prf:ref}`thm-la-rcl-gluing`(2); injectivity glues compatible chart isomorphisms. In
the homogeneous case a presentation is a matrix bundle and a cocycle is a family of
transition functions with values in $\operatorname{PU}(n)$. The computations use the
isomorphisms $\pi_1(\operatorname{PU}(n))\cong\mathbb Z/n$,
$\pi_2(\operatorname{PU}(n))=0$, and $\pi_3(\operatorname{PU}(n))\cong\mathbb Z$.

:::{prf:example} Explicit sphere bundles and forgetting the marking
:label: ex-rcl-sphere-explicit

The $S^2$ calculation can be made explicit. Choose a line bundle $L_k\to S^2$ of first Chern
number $k$, and set

$$
 E_k=L_k\oplus\mathbf1^{n-1},\qquad
 A_k=\Gamma(S^2,\operatorname{End}(E_k)).
$$

The clutching loop of $E_k$ is
$z\mapsto\operatorname{diag}(z^k,1,\ldots,1)$. Its image in $\operatorname{PU}(n)$
represents $k\bmod n$, since the central inclusion
$U(1)\to U(n)$ multiplies the fundamental group by $n$.
Consequently these are all $n$ marked classes, with
$A_k\cong_{S^2}A_l$ exactly when $k\equiv l\pmod n$.
They are all Morita equivalent to $C(S^2)$, via the section modules
of $E_k$, and all have zero Dixmier–Douady class.

A homeomorphism of $S^2$ has degree $1$ or $-1$, both of which
occur. Forgetting the marking therefore identifies $k$ with $-k$,
and gives exactly $\lfloor n/2\rfloor+1$ algebra isomorphism classes.
Likewise the marked integer classes over $S^4$ in
{prf:ref}`cor-rcl-homogeneous-computations` become
$\mathbb Z/\{k\sim-k\}\cong\mathbb Z_{\geq0}$ when unmarked.
Every matrix bundle over a finite graph is trivial, since its second
cohomology vanishes. These are applications of classical bundle
classification, with the equivalence relation made explicit.
:::

:::{prf:remark} Polish covers
:label: rem-rcl-polish-covers

The classification set $\mathcal H_{\mathrm{PF}}(X,w)$ is not itself
a group. Some abelian comparison targets do, however, carry
Polish covers ({prf:ref}`def-abelian-group-polish-cover`). Each homogeneous layer $S_{\alpha,n}$ is second
countable, locally compact, and Hausdorff, hence Polish. For a
countable abelian coefficient group $G$, the Čech groups
$\check H^k(S_{\alpha,n},G)$ therefore arise as quotients
$Z^k/B^k$ of a Polish cochain complex associated with a covering
system. This assertion concerns abelian Čech groups with
countable coefficients. It does not apply directly to the nonabelian
set $\check H^1(X,\mathcal{PU}(n))$, nor does abelianness alone give
an arbitrary automorphism sheaf a Polish presentation. On a fixed
countable cover, the $\mathcal{PU}(n)$-valued cocycle and gauge spaces
carry natural Polish topologies, but their orbit set is a pointed set,
not a group with a Polish cover. No Polish-cover structure or phantom
length is asserted here for the nonabelian classification sets.
:::

For nonconstant weights, passing only to the cohomology classes of the
homogeneous matrix bundles forgets the attaching maps. The algebras
$A_{1,3}$ and $A_{2,2}$ of {prf:ref}`ex-rcl-multiplicity` have the
same weighted spectrum and trivial bundles on all layers but distinct
endpoint multiplicities. They are not even locally isomorphic near
the doubled endpoint and consequently lie in different components of
{eq}`eq-rcl-component-decomposition`.

In the two-stratum geometric model of [](#sec-rcl-flat) and
[](#sec-rcl-bundles), the coefficient retains the actual homomorphisms
$r_\omega:B\to D_\omega$. The descent-admissibility
(corona-orthogonality) equation becomes pointwise orthogonality of
active subspaces on a common homogeneous overlap, while spectral
admissibility becomes the support equation
{eq}`eq-rcl-boundary-support` or {eq}`eq-rcl-general-support`. Supports recover incidence, traces recover multiplicity, and
the full maps recover matrix placement and multiplication. None of
these three levels can in general be discarded. Likewise, a
Dixmier–Douady class alone cannot solve the exact isomorphism problem:
{prf:ref}`ex-rcl-sphere` distinguishes two $M_2$-bundles over $S^4$,
where $H^3(S^4,\mathbb Z)=0$. No general impossibility theorem for
all abelian invariants is asserted.

(sec-rcl-flat)=
## Boundary configurations for flat layer bundles

Let $U,F$ be second countable locally compact Hausdorff spaces,
and put

$$
I=C_0(U,M_n),\qquad B=C_0(F,M_m),\qquad U^*=\beta U\setminus U.
$$

Let $\mathcal R_{n,m}(F)=\operatorname{Hom}_*(B,M_n)$ carry the point-norm topology,
including all degenerate homomorphisms and zero.
Write $n=qm+d$, where $q=\lfloor n/m\rfloor$ and $0\leq d<m$.
Let $F^\dagger=F\cup\{\infty\}$ be the one-point compactification,
with an isolated added point if $F$ is compact, and put
$b(\infty)=0$.

:::{prf:proposition} Configuration topology
:label: prop-rcl-configurations

The map

$$
\begin{split}
\Phi:U(n)\times(F^\dagger)^q&\longrightarrow\mathcal R_{n,m}(F),\\
(v;y_1,\ldots,y_q)&\longmapsto
\bigl[b\mapsto v\operatorname{diag}(b(y_1),\ldots,b(y_q),0_d)v^*\bigr]
\end{split}
$$

is a continuous quotient surjection. The target is compact
Hausdorff and metrizable.
:::

:::{prf:proof}
The homomorphism space is closed in

$$
\prod_{b\in B}\{T\in M_n:\|T\|\leq\|b\|\},
$$

since linearity, multiplication, and involution are closed
pointwise conditions. The factors are compact because $M_n$
is finite-dimensional. Contractivity and separability of $B$
make a countable dense set $(b_j)$ of evaluations determine the
topology: convergence on the $b_j$'s implies convergence on every
$b\in B$ by the uniform contractive estimate. Thus the target is a
closed subspace of a countable product of compact metrizable balls,
which proves compactness and metrizability.

A finite-dimensional representation of $B$ decomposes into
irreducible evaluations of dimension $m$, with multiplicities,
and a zero representation. Its nonzero dimension is $km$
for $k\leq q$. Add $q-k$ labels equal to $\infty$ and choose
an orthonormal block decomposition. This proves surjectivity.
Continuity follows by evaluating at each $b$, whose extension
by zero to $F^\dagger$ is continuous. Compactness of the domain
and the Hausdorff property of the target make the surjection a
quotient map.
:::

An intrinsic description of a point is a finite set $S\subset F$,
positive multiplicities $k_y$ with $m\sum_yk_y\leq n$, an
actual orthogonal realisation of the representations
$b(y)\otimes1_{k_y}$ in $\mathbb C^n$, and the complementary zero
subspace. The quotient identifies parameters defining the
*same* homomorphism. It does not quotient out all unitary
conjugacies and therefore retains matrix placement.

The next lemma is an interval-end consequence of general results on the extension and uniqueness
of gauges. Their hypotheses require triviality of constant-rank projection fields after
shrinking, a paracompact boundary neighbourhood, and extension of projective-unitary gauges
after shrinking. Closed interval collars are contractible retracts, and their Stone–Čech
closures are compact, so these hypotheses hold. For a finite direct sum of matrix algebras, one
can first straighten the central support projections and then treat each nonzero corner.
Projective gauges lift to unitary gauges on the contractible collars; for two ends the lifts can
be joined through the middle by a path in $U(n)$. We give a self-contained proof using the
representation orbits.

:::{prf:lemma} Straightening finite-dimensional boundary fields
:label: lem-rcl-interval-straightening

Let $B$ be finite-dimensional and let $U=(0,1]$ or $U=(0,1)$.
Every homomorphism

$$
 \tau:B\longrightarrow Q(C_0(U,M_n))
       =C(U^*,M_n)
$$

is, up to a marking-preserving multiplier gauge on $U$, constant
on the remainder associated with each endpoint. Its exact gauge
class is determined by the multiplicity vector at each endpoint,
including the dimension of the zero summand.
:::

:::{prf:proof}
The remainder of $(0,1]$ at zero is connected. Otherwise a nontrivial
clopen partition would give a continuous $f:\beta U\to[0,1]$
whose restriction to $U^*$ takes both values zero and one and no
other values. Then $f(1-f)|_U\in C_0(U)$, so near zero the
values of $f$ lie in two disjoint small neighbourhoods of zero and
one. Continuity on the connected collar $(0,\varepsilon]$ forces
only one of those alternatives, contradicting the two boundary values.
For $(0,1)$, its remainder splits into two clopen connected pieces,
one for each endpoint: closed collars are $C^*$-embedded by the Tietze extension theorem,
and the complement of their union is relatively compact.

The boundary field of $\tau$ takes values in $\operatorname{Hom}_*(B,M_n)$. By
finite-dimensional representation theory this space is the disjoint union of finitely many
compact unitary orbits, labelled by multiplicities. On a connected end remainder its image lies
in one orbit $\mathcal O$. Each orbit is a compact smooth submanifold of the finite-dimensional
space of linear maps $B\to M_n$, and hence is a neighbourhood retract, by a tubular
neighbourhood. Extend the finitely many matrix-coordinate functions from the closed remainder to
$\beta U$ by the same theorem. Composing with the retraction on a neighbourhood of that
remainder gives an $\mathcal O$-valued extension on a collar. Within the Stone–Čech
compactification of the corresponding closed collar, the complement of that neighbourhood is a
compact subset of the collar, bounded away from its endpoint.

The orbit map $U(n)\to\mathcal O$, with stabiliser the commutant
unitary group, is a locally trivial principal bundle. Its pullback
to the contractible collar is trivial, so the extended field has a
continuous unitary lift.
Conjugation by the
lift's adjoint makes the boundary representation constant. Extend the lift
over the rest of $U$, joining the two collar lifts by a path when
there are two endpoints; $U(n)$ is path-connected. Its adjoint
action is a marking-preserving gauge of $C_0(U,M_n)$. Conversely
such gauges preserve the boundary multiplicities. Representatives
of the same multiplicity type are unitarily conjugate, proving
both completeness and uniqueness of the stated invariant.
:::

For the doubled endpoint, the quotient is $\mathbb C^2=C(\{0_+,0_-\})$ and the boundary trace
measure is $p\delta_{0_+}+q\delta_{0_-}$. A marked isomorphism that fixes the quotient acts on
the ideal by a pointwise projective-unitary gauge. The following corollary records the resulting
marked and unmarked counts explicitly.

:::{prf:corollary} All marked algebras over the doubled endpoint
:label: cor-rcl-doubled-complete

Fix $N\geq2$. Every separable preliminary algebra marked over
$X_N$ of {prf:ref}`ex-rcl-multiplicity` is marked-isomorphic to
exactly one algebra

$$
 A^{(N)}_{p,q}=\{f\in C([0,1],M_N):
 f(0)=\operatorname{diag}(\lambda1_p,\mu1_q,0_{N-p-q})
 \text{ for some }\lambda,\mu\in\mathbb C\},
$$

where $p,q\geq1$ and $p+q\leq N$. There are
$N(N-1)/2$ marked classes and $\lfloor N^2/4\rfloor$
unmarked classes. The unital members are precisely the original
family $p+q=N$.
:::

:::{prf:proof}
The open ideal is $C_0((0,1],M_N)$, since its matrix bundle is
trivial on the contractible interval; the quotient is $\mathbb C^2$.
{prf:ref}`lem-rcl-interval-straightening` makes its Busby map constant
on the remainder. The two scalar summands act on orthogonal
subspaces of dimensions $p,q$, with a complementary zero
subspace. The localised-kernel criterion forces $p,q>0$, and
these positive multiplicities give exactly the doubled-endpoint
topology for every closed set accumulating at zero. The pullback
is the displayed algebra. Gauge equivalence preserves $(p,q)$,
so the representatives are unique. Their ordered-pair count is
$\sum_{p=1}^{N-1}(N-p)=N(N-1)/2$. Forgetting the marking permits
only the exchange of the two endpoints, so Burnside's count is
$(N(N-1)/2+\lfloor N/2\rfloor)/2=\lfloor N^2/4\rfloor$.
The multiplier identity belongs to the pullback exactly when the
zero summand has dimension zero, proving the unital assertion.
:::

:::{prf:example}
:label: ex-la-rcl-doubled

For $N\geq2$ let $X_N=(0,1]\sqcup\{0_+,0_-\}$, where both endpoints are limits of
$t\to0$, with weight $N$ on $(0,1]$ and $1$ at $0_\pm$. For $p,q\geq1$ with $p+q\leq N$ put

$$
A^{(N)}_{p,q}=\{f\in C([0,1],M_N):f(0)=\operatorname{diag}(\lambda1_p,\mu1_q,0_{N-p-q})
\text{ for some }\lambda,\mu\in\mathbb C\}.
$$

1. Every separable preliminary algebra marked over $X_N$ is marked-isomorphic to exactly one
   $A^{(N)}_{p,q}$, so there are $N(N-1)/2$ marked classes and $\lfloor N^2/4\rfloor$
   unmarked ones; the unital ones are those with $p+q=N$.
2. On the cover $U_\pm=X_4\setminus\{0_\mp\}$, the chart algebras
   $\{f\in C([0,1],M_4):f(0)\in\mathbb CR\}$, for one projection $R$ of rank three,
   have the right local weighted spectra and the same overlap ideal $C_0((0,1],M_4)$,
   but no gauge on the overlap makes them glue: two three-dimensional subspaces of
   $\mathbb C^4$ always meet, so the corona classes are never orthogonal.
3. For $A_0=A^{(4)}_{2,2}$, with diagonal projections $P=\operatorname{diag}(1,1,0,0)$
   and $Q=\operatorname{diag}(0,0,1,1)$, and a unitary $W\in M_4$ with $WQW^*=P$, $\operatorname{Ad}W$ on the overlap is a cocycle with values in the
   sheaf $\mathcal G_{A_0}$ of marked automorphisms of $A_0$ that is not
   descent-admissible. Hence the forms of $A_0$ are classified by a proper subset of
   $\check H^1(X_4,\mathcal G_{A_0})$, in contrast with the classification of forms by torsors (compare
   {prf:ref}`ex-torsors-forms`).
:::

:::{prf:proof}
Item (1) is {prf:ref}`ex-rcl-multiplicity` and
{prf:ref}`cor-rcl-doubled-complete`, item (2) is
{prf:ref}`ex-rcl-descent-failure`, and item (3) is
{prf:ref}`ex-rcl-h1-overcount`.
:::

*Proof summary.* The localised Busby invariant at a closed set $C\subseteq(0,1]$ is
zero if $C$ stays away from $0$ and injective if it accumulates at $0$, so every
admissible map sends the two endpoint characters to orthogonal nonzero projections
$P,Q$ of $M_N$; marked isomorphisms of the trivial bundles conjugate them by unitary
paths, so only the ranks $p,q$ survive. In (3) the product of the two Busby ranges is the class of
$P\cdot WQW^*=P\neq0$.

:::{prf:remark} Finite boundary and one-dimensional NCCW data
:label: rem-rcl-finite-boundary

If $F=\{y_1,\ldots,y_s\}$, unitary conjugacy forgets the placement
but retains exactly the multiplicities:

$$
 \mathcal R_{n,m}(F)/\operatorname{PU}(n)
 \cong
 \left\{(k_1,\ldots,k_s)\in\mathbb Z_{\geq0}^s:
 m\sum_{j=1}^s k_j\leq n\right\}.
$$

For a general finite-dimensional algebra
$B=\bigoplus_{j=1}^sM_{m_j}$, the corresponding set is

$$
 \left\{(k_1,\ldots,k_s)\in\mathbb Z_{\geq0}^s:
 \sum_{j=1}^s m_jk_j\leq n\right\}.
$$

Before taking the quotient, write $d=\sum_jm_jk_j$. The component
of this multiplicity type is exactly

$$
 \frac{U(n)}{U(n-d)\times
    \prod_{j:k_j>0}(1_{m_j}\otimes U(k_j))},
 \qquad
 \dim_{\mathbb R}=n^2-(n-d)^2-\sum_jk_j^2.
$$

Indeed, every representation is unitarily conjugate to the direct sum
of $k_j$ copies of the defining representation of $M_{m_j}$, with
a zero summand of dimension $n-d$. Its stabiliser is precisely the
displayed commutant unitary group. The ranks of the images of the
central unit projections are locally constant, so these finitely many
compact orbits are clopen components of $\operatorname{Hom}_*(B,M_n)$.
This is classical finite-dimensional representation theory: the spaces of
homomorphisms are finite unions of compact homogeneous spaces. In the general
calculation with multiplicity matrices and defects, deleting zero source
columns reduces a noninjective homomorphism to the injective case.
Thus the configuration model is
entirely finite-dimensional in this case. In particular, the endpoint
maps of dimension-drop intervals and one-dimensional NCCW building
blocks are recorded by the same multiplicity vectors, or
by multiplicity matrices when several target blocks occur. For the
usual unital endpoint maps, the displayed inequality is an equality in
each target block, as for the dimension drop intervals of
{prf:ref}`ex-dimension-drop-intervals`. The present
invariant classifies the resulting marked building blocks themselves.
In fact {prf:ref}`lem-rcl-interval-straightening`, applied separately
to each open interval, shows that every extension with these open
matrix fibres and finite-dimensional quotient can be put in constant
endpoint form. Nonunital endpoint maps are allowed: their weighted
row sums can be smaller than the target sizes. For a prescribed
marked endpoint-incidence relation, positivity of an entry, rather
than equality of the row sum, determines incidence. This statement
concerns the building blocks, not connecting maps or inductive limits.

In a broader geometry of orbits, for Banach algebras, there is a locally trivial
analytic principal bundle over the appropriate
Grassmannian.
It does not turn the full labelled configuration space into a single
smooth orbit or supply a global lift on an arbitrary remainder;
a lift can be smoothed there only when a continuous lift already
exists.
The support projection alone is insufficient here: the representations
$(\lambda,\mu)\mapsto\lambda1_2$ and
$(\lambda,\mu)\mapsto\operatorname{diag}(\lambda,\mu)$ have the same active
projection but different multiplicities.
:::

:::{prf:example} Endpoint matrices and dimension-drop $K$-theory
:label: ex-rcl-nccw-computation

Let $B=\bigoplus_{j=1}^sM_{m_j}$, $D=\bigoplus_{i=1}^tM_{n_i}$,
and let $\phi_0,\phi_1:B\to D$ be homomorphisms, possibly
nonunital. The
one-dimensional NCCW algebra is

$$
 A(\phi_0,\phi_1)=\{(f,b)\in C([0,1],D)\oplus B:
                    f(e)=\phi_e(b),\ e=0,1\}.
$$

Write $M_e=(k^{(e)}_{ij})$ for the endpoint multiplicity matrices. They have nonnegative integer
entries with $\sum_jk^{(e)}_{ij}m_j\leq n_i$. For fixed parametrisations and labels of the open
intervals and quotient points, and a prescribed endpoint-incidence pattern, all marked algebras
with this spectrum are classified by the pairs $(M_0,M_1)$ having that positivity pattern and
satisfying these row bounds. Exhaustiveness follows from
{prf:ref}`lem-rcl-interval-straightening`; the zero corner is included in its orbit invariant.
In particular the pair determines the marked algebra. To see sufficiency, conjugate the endpoint
representations blockwise and join the two conjugating unitaries by a path in $U(D)$; pointwise
conjugation gives the required isomorphism. Conversely, the limiting normalised trace along
interval $i$, on the identity of block $j$ of $B$, is $m_jk^{(e)}_{ij}/n_i$, so the marked
algebra recovers every entry. The endpoint incidence relation remembers only whether an entry is
positive. This is an explicit specialisation of the construction of noncommutative CW complexes.

Using rank-one projections as the $K_0$-bases of the finite matrix
blocks, the six-term sequence of
$0\to C_0((0,1),D)\to A\to B\to0$ gives

$$
 K_0(A)=\ker(M_0-M_1:\mathbb Z^s\to\mathbb Z^t),\qquad
 K_1(A)=\operatorname{coker}(M_0-M_1).
$$

The sign of the boundary map depends on the orientation of the
interval and has no effect on these identifications. The positive
cone is the kernel intersected with $\mathbb Z_{\geq0}^s$.
The algebra is unital exactly when both endpoint maps are unital;
in that case its unit class is $(m_j)_j$. For the cone assertion, endpoint projections of
equal rank in each target block are joined by a continuous path of
projections; matrix amplification accommodates arbitrary nonnegative
source ranks.

For the usual dimension-drop interval

$$
 I_{p,q}=\{f\in C([0,1],M_{pq}):
 f(0)\in M_p\otimes1_q,\ f(1)\in1_p\otimes M_q\},
$$

the matrix is $(q,-p)$. If $g=\gcd(p,q)$, then

$$
 K_0(I_{p,q})\cong\mathbb Z,\quad K_0(I_{p,q})^+=\mathbb Z_{\geq0},
 \quad[1]=g,\qquad K_1(I_{p,q})\cong\mathbb Z/g.
$$

The positive generator of the kernel is $(p/g,q/g)$.
Thus $I_{2,3}$ has $(K_0,[1],K_1)=(\mathbb Z,1,0)$, whereas
$I_{2,2}$ has $(\mathbb Z,2,\mathbb Z/2)$.
These computations illustrate what the endpoint data retain.
:::

Permutations, changes of bases in multiplicity spaces, and
changes of bases in the zero subspace produce the required
identifications. Collisions enlarge the commutant; escape of a
label to infinity turns its summand into zero. Continuous
choices of labels or unitaries need not exist. The quotient
topology records these phenomena without such choices.
Representation spaces with direct sums and unitary actions
also lead to a reconstruction of subhomogeneous algebras from $m$-towers.

(sec-rcl-boundary-fields-and-support)=
### Boundary fields and support

Entrywise Stone–Čech extension and Tietze restriction give

$$
M(I)=C(\beta U,M_n),\qquad Q(I)=C(U^*,M_n).
$$ (eq-rcl-flat-corona)

Consequently

$$
\operatorname{Hom}_*(B,Q(I))\cong C(U^*,\mathcal R_{n,m}(F)),
\qquad r_\omega(b)=\tau(b)(\omega).
$$ (eq-rcl-flat-correspondence)

Indeed, continuity into the point-norm topology is exactly
continuity of $\omega\mapsto r_\omega(b)$ for every $b$;
the homomorphism laws hold pointwise and contractivity gives
boundedness. The reconstructed algebra is

$$
A_r=\{(a,b)\in C(\beta U,M_n)\oplus B:
a(\omega)=r_\omega(b)\text{ for all }\omega\in U^*\}.
$$ (eq-rcl-flat-pullback)

No homomorphic lift of the Busby map is assumed.

For a configuration let $\operatorname{supp}(r_\omega)$ be its finite
evaluation support. Then

$$
\ker r_\omega
=\{b\in B:b(y)=0\text{ for all }y\in\operatorname{supp}(r_\omega)\}.
$$

For $C$ closed in $U$, set

$$
C^*=\overline{C}^{\,\beta U}\setminus C.
$$

Normality of $U$ implies that $C$ is $C^*$-embedded:
every bounded continuous scalar function on $C$ extends to $U$.
Thus $\beta C=\overline{C}^{\,\beta U}$ and $C^*\subset U^*$.
Here $C^*$-embedded is the standard topological term about
bounded scalar functions; it is unrelated to the C*-algebra
notation.

:::{prf:theorem} Boundary support criterion
:label: thm-rcl-flat-support

For a prescribed $X=U\sqcup F$ with $U$ open and $F$ closed,
the pullback {eq}`eq-rcl-flat-pullback` realises its topology exactly
when

$$
\overline{C}^{\,X}\cap F
=\overline{\bigcup_{\omega\in C^*}\operatorname{supp}(r_\omega)}^{\,F}
\qquad(C\text{ closed in }U).
$$ (eq-rcl-boundary-support)
:::

:::{prf:proof}
The localised corona map is restriction to $C^*$, whence

$$
\ker\tau_C=\bigcap_{\omega\in C^*}\ker r_\omega
=B\left(F\setminus
\overline{\bigcup_{\omega\in C^*}\operatorname{supp}(r_\omega)}^{\,F}\right).
$$

Apply {prf:ref}`thm-rcl-topology`.
:::

If $U$ is compact, its remainder is empty, so the extension
is $I\oplus B$. If $m>n$, every configuration is zero, with
the same conclusion. Consequently the prescribed topology can then
be realised only if $U$ is also closed, equivalently if
$X=U\amalg F$ is a topological disjoint union. This is the simplest
rank-budget obstruction supplied by the configuration model.
Essentiality of $I$ is equivalent to
density in $F$ of the union of all boundary supports.
The support condition recovers topology while retaining no
multiplicity or placement information.

(sec-rcl-gauges)=
### Gauges induced from the strata

Spectrum-preserving automorphisms of the flat layer algebras are

$$
\alpha_g(a)(u)=g(u)(a(u)),\quad g\in C(U,\operatorname{PU}(n)),
\qquad
\beta_h(b)(y)=h(y)(b(y)),\quad h\in C(F,\operatorname{PU}(m)).
$$

We identify $\operatorname{PU}(k)$ with $\operatorname{Aut}(M_k)$; no continuous lift to
$U(k)$ is required. Compactness gives a unique extension
$\bar g:\beta U\to\operatorname{PU}(n)$. Equation
{eq}`eq-rcl-extension-equivalence` becomes

$$
A_r\cong_X A_{r'}
\quad\Longleftrightarrow\quad
\bar g(\omega)\circ r_\omega=r'_\omega\circ\beta_h
\quad(\omega\in U^*)
$$ (eq-rcl-flat-gauges)

for some such $g,h$. The acting boundary gauges are therefore

$$
\operatorname{res}_{U^*}C(\beta U,\operatorname{PU}(n))
\subseteq C(U^*,\operatorname{PU}(n)).
$$

Thus only the gauges that extend over the adjoining strata are allowed.
Equation {eq}`eq-rcl-flat-gauges` is the exact
formulation of this restriction in
corona coordinates, without geometric hypotheses on the base.
The following example proves that enlarging this group can
destroy the classification.

:::{prf:example} Boundary gauge versus Fell twisting
:label: ex-rcl-sphere

Take $U=\mathbb R^4$, $F=\{p\}$, and $n=m=2$.
Identify $S^3$ with $\operatorname{SU}(2)$, and let
$f:S^3\to\operatorname{PU}(2)$ be the quotient by $\{\pm1\}$.
This map is not null-homotopic: the quotient
$f\colon S^3\to\operatorname{PU}(2)\cong\mathbb{RP}^3$ represents a
generator of $\pi_3(\operatorname{PU}(2))\cong\mathbb{Z}$, so the second
algebra is the nontrivial $M_2$-bundle over $S^4$.

On $E=\{x:\|x\|\geq1\}$, put $g_0(x)=f(x/\|x\|)$.
The map extends to $\beta E$. The remainder of $E$ identifies
with $U^*$, since $E$ is closed and its omitted part is
relatively compact. Denote the resulting boundary map by
$k:U^*\to\operatorname{PU}(2)$.

There is no $g:\mathbb R^4\to\operatorname{PU}(2)$ whose extension restricts to $k$.
Otherwise, in a compatible metric on this compact Lie group,
$d(g(x),g_0(x))$ on $E$ extends by zero to its remainder and
thus belongs to $C_0(E)$. Consequently, on every sufficiently large
sphere the two maps are uniformly closer than the injectivity radius
of $\operatorname{PU}(2)$, and the pointwise shortest geodesics give a homotopy
between their restrictions. But $g$ extends over the enclosed ball,
so its restriction is null-homotopic, whereas the restriction of
$g_0$ represents $f$, a contradiction.

Now put $r_\omega=\operatorname{id}_{M_2}$ and $r'_\omega=k(\omega)$.
Both support conditions give the one-point compactification
$X=\mathbb R^4\cup\{p\}\cong S^4$, of constant weight $2$.
They are conjugate by the boundary gauge $k$, but
{eq}`eq-rcl-flat-gauges` cannot hold. A quotient gauge at the
single point $p$ is constant, and that equation would make
$k$ the boundary restriction of a gauge on $U$.

The first algebra is $C(S^4,M_2)$. The second is the section algebra
of a nontrivial $M_2$-bundle over the same marked sphere.
Arbitrary boundary gauge equivalence would identify these two
different homogeneous bundle classes.
:::

(sec-rcl-bundles)=
## Boundary configurations for arbitrary matrix bundles

(sec-rcl-a-nontrivial-closed-stratum-bundle)=
### A nontrivial closed-stratum bundle

Let $B=\Gamma_0(F,\mathcal H)$, where $\mathcal H$ is a locally trivial
$M_m$-bundle, and set $\mathcal R_n(\mathcal H)=\operatorname{Hom}_*(B,M_n)$ with the
point-norm topology. This is again compact Hausdorff and metrizable.
There is an explicit configuration parametrisation.

Let $P_{\mathcal H}\to F$ be the frame bundle, whose points are
$(y,\phi)$, with $\phi:\mathcal H_y\to M_m$ a *-isomorphism.
It is a locally compact principal $\operatorname{PU}(m)$-bundle, and its
projection is proper because the fibre is compact.
On the forced one-point compactification $P_{\mathcal H}^\dagger$ put

$$
e_{(y,\phi)}(b)=\phi(b(y)),\qquad e_\infty(b)=0.
$$

For each $b$, this is continuous, including at infinity:
properness and $\|b(y)\|\to0$ give the latter assertion.
Writing $n=qm+d$ as before, the map

$$
\begin{split}
U(n)\times(P_{\mathcal H}^\dagger)^q&\longrightarrow\mathcal R_n(\mathcal H),\\
(v;p_1,\ldots,p_q)&\longmapsto
\bigl[b\mapsto v\operatorname{diag}(e_{p_1}(b),\ldots,e_{p_q}(b),0_d)v^*\bigr]
\end{split}
$$

is a continuous quotient surjection. The proof is the same
finite-dimensional decomposition and compactness argument as
{prf:ref}`prop-rcl-configurations`. It incorporates twisting
of $\mathcal H$, collisions, escape, and zero summands.

In the equal-rank case $n=m$, there is at most one nonzero
irreducible summand. Hence

$$
 P_{\mathcal H}^{\dagger}\xrightarrow{\ \cong\ }\mathcal R_n(\mathcal H),
 \qquad p\longmapsto e_p,
$$ (eq-rcl-equal-rank-frame)

is a homeomorphism: it is a continuous bijection from a compact space
to the Hausdorff representation space. For the flat bundle this reads

$$
 \mathcal R_{n,n}(F)\cong(F\times\operatorname{PU}(n))^{\dagger}.
$$

Thus equal-rank boundary fields can be computed directly as maps into
the one-point compactification of the frame bundle.

Closed-stratum gauges are bundle automorphisms of $\mathcal H$ over
$F$, acting on representations by precomposition. They need
not be globally expressible as maps $F\to\operatorname{PU}(m)$.

(sec-rcl-the-canonical-multiplier-boundary-field)=
### The canonical multiplier boundary field

Let now $I=\Gamma_0(U,\mathcal E)$, where $\mathcal E$ is any locally
trivial $M_n$-bundle. Then

$$
M=M(I)=\Gamma_b(U,\mathcal E),\qquad Z(M)=C_b(U)1=C(\beta U)1.
$$

For the multiplier description, local matrix units show that a
multiplier acts by a matrix-valued section with continuous
entries. Bounded continuous sections conversely act as
multipliers. Fibrewise scalarity identifies the centre.

For $\omega\in\beta U$, define

$$
J_\omega=\overline{\operatorname{span}\{fa:
f\in C(\beta U),\ f(\omega)=0,\ a\in M\}},\qquad
D_\omega=M/J_\omega.
$$ (eq-rcl-central-fibres)

Let $\mathcal D$ be the canonical C*-field with these fibres and the
section topology generated by
$a\mapsto(\omega\mapsto a_\omega)$, for $a\in M$.
It extends $\mathcal E$ over $U$.

The algebra $M(I)$ is identified with the algebra of bounded sections, and it gives
a continuous field over $\beta U$. The locally trivial case is the following:
$M(I)$ is $n$-homogeneous exactly when $\mathcal E$ has a finite
open trivialising cover. Thus local triviality
over $U$ alone does not justify a locally trivial $M_n$-bundle
over $\beta U$.

For locally trivial subhomogeneous bundles over normal bases, finite type is characterised by
finite-type embeddings and by extension across a compactification; there is a corresponding
statement for principal bundles with compact Lie structure groups, and both have equivariant
forms. We do not assume that $\mathcal E$ has finite type; instead the canonical field
$\mathcal D$ retains its possibly singular fibres over the remainder. The following compactness
argument records a finite-dimensional model of each such fibre, refining the continuous-field
description above.

:::{prf:proposition} Finite-dimensional boundary fibres
:label: prop-rcl-central-fibres

For $a\in M$, let $\nu_a\in C(\beta U)$ extend
$u\mapsto\|a(u)\|$. Then

$$
\|a_\omega\|=\nu_a(\omega).
$$ (eq-rcl-fibre-norm)

In particular $\mathcal D$ is continuous. Each $D_\omega$ has a
unital faithful representation into $M_n$, and a canonical
faithful tracial state $t_\omega$ obtained by extending the
normalised fibre traces from $U$. A representation obtained
as a limit of fibre frames preserves this trace.
:::

:::{prf:proof}
For $c\in J_\omega$, $\nu_c(\omega)=0$, first for finite sums
of central products in {eq}`eq-rcl-central-fibres` and then by
uniform approximation. The pointwise inequality
$\nu_a\leq\nu_{a+c}+\nu_c$, extended from the dense subset $U$,
then gives $\|a+c\|\geq\nu_a(\omega)$. Taking the infimum over
$c\in J_\omega$ proves one inequality in
{eq}`eq-rcl-fibre-norm`. Conversely, choose a neighbourhood $V$ of
$\omega$ on which
$\nu_a<\nu_a(\omega)+\varepsilon$, and a continuous
$0\leq\chi\leq1$ supported in $V$, with $\chi(\omega)=1$;
such a function exists because $\beta U$ is compact Hausdorff.
Since $a-\chi a\in J_\omega$,

$$
\|a_\omega\|\leq\|\chi a\|\leq\nu_a(\omega)+\varepsilon.
$$

Let $\varepsilon$ tend to zero.

Choose a net $u_\lambda\in U$ tending to $\omega$, and arbitrary
frames $\phi_\lambda:\mathcal E_{u_\lambda}\to M_n$. The unital
representations

$$
\rho_\lambda(a)=\phi_\lambda(a(u_\lambda))
$$

have a point-norm convergent subnet: writing $\operatorname{Hom}_1$ for unital
homomorphisms, $\operatorname{Hom}_1(M,M_n)$ is a closed
subset of the compact product
$\prod_{a\in M}\{T\in M_n:\|T\|\leq\|a\|\}$. Separability
of $M$ is unnecessary, and the subnet still converges to $\omega$
in the base. For the limit $\rho$,

$$
\|\rho(a)\|=\lim_\lambda\|a(u_\lambda)\|
=\nu_a(\omega)=\|a_\omega\|.
$$

Thus $\ker\rho=J_\omega$ and $\rho$ induces a unital faithful
representation of $D_\omega$ into $M_n$.

For $a\in M$, the scalar function
$u\mapsto\operatorname{tr}_n(a(u))$, using normalised trace, is continuous
and independent of frame. Its extension at $\omega$ annihilates
$J_\omega$ by the trace norm bound and
{eq}`eq-rcl-fibre-norm`. It defines $t_\omega$, and

$$
t_\omega(a_\omega)=\operatorname{tr}_n(\rho(a)).
$$

This proves faithfulness and the claimed trace compatibility.
:::

Consequently

$$
D_\omega\cong\bigoplus_{j=1}^{s(\omega)}M_{d_{\omega,j}},
\qquad \sum_j\ell_{\omega,j}d_{\omega,j}=n
$$ (eq-rcl-fibre-decomposition)

for positive integer multiplicities $\ell_{\omega,j}$, with

$$
t_\omega((z_j)_j)
=\frac1n\sum_j\ell_{\omega,j}\operatorname{Tr}_{d_{\omega,j}}(z_j).
$$ (eq-rcl-fibre-trace)

The trace fixes the multiplicities of a trace-preserving
embedding into $M_n$, up to permutation of indistinguishable
summands. The abstract fibre alone need not fix them.
The auxiliary matrix embeddings are not claimed to admit a
continuous global choice.

:::{prf:lemma} Extension from a closed subset
:label: lem-rcl-section-extension

Let $K$ be compact Hausdorff, let $\mathcal F\to K$ be a continuous Banach
bundle with enough global continuous sections (every fibre element is
the value of such a section), and let $L\subseteq K$ be closed. Then restriction is
surjective:

$$
 \Gamma(K,\mathcal F)\longrightarrow\Gamma(L,\mathcal F|_L).
$$
:::

:::{prf:proof}
This is the compact-base case of the Tietze extension theorem for Banach bundles. Compactness makes
every continuous section on $L$ compactly supported. We include
the argument under the stated hypotheses.
Given a section $f$ on $L$ and
$\varepsilon>0$, choose a global section through $f(x)$ for
each $x\in L$. On a sufficiently small neighbourhood of $x$,
its norm is at most $\|f\|+\varepsilon$, and on that neighbourhood
intersected with $L$ its distance from $f$ is below
$\varepsilon$. Compactness gives finitely many such neighbourhoods.
A partition of unity subordinate to these and $K\setminus L$,
using the zero section on the latter set, gives $s\in\Gamma(K,\mathcal F)$
with $\|s\|\leq\|f\|+\varepsilon$ and
$\|s|_L-f\|<\varepsilon$. Apply this construction to successive
remainders with error at most half their norms. The resulting sections
form a uniformly convergent series whose restriction is $f$.
For the canonical bundle used below, enough global sections are
provided by $M\to D_\omega=M/J_\omega$, which is surjective.
:::

For clarity, the section realisation has a direct verification.
The map $M\to\Gamma(\beta U,\mathcal D)$ is isometric by
{eq}`eq-rcl-fibre-norm`. Given a continuous section $s$ and
$\varepsilon>0$, lift $s(\omega)\in D_\omega$ to an element
of $M$ at each $\omega$. Continuity makes that element's section
$\varepsilon$-close to $s$ on a neighbourhood of $\omega$.
A finite subcover and a central partition of unity give an element of
$M$ uniformly $\varepsilon$-close to $s$. The image is closed
because $M$ is complete, so it is all of $\Gamma(\beta U,\mathcal D)$.
This argument uses the canonical continuous field and its central
action, not a product model for arbitrary multiplier algebras. Hence

$$
M=\Gamma(\beta U,\mathcal D),\qquad
I=C_0(U)M,\qquad
Q(I)=\Gamma(U^*,\mathcal D|_{U^*}).
$$ (eq-rcl-bundle-corona)

For the last equality, the kernel of restriction consists of
sections whose norm vanishes on the remainder, exactly
$\Gamma_0(U,\mathcal E)$. Restriction is onto by
{prf:ref}`lem-rcl-section-extension`, applied to the closed subset
$U^*=\beta U\setminus U$. The first isomorphism theorem therefore
gives the asserted corona identification.

There is a broader framework of Stone-Čech compactifications for bounded sections of
$C_0(X)$-algebras. Equation {eq}`eq-rcl-bundle-corona` uses the homogeneous hypothesis
established above; it is not an identification asserted for arbitrary $C_0(X)$-algebras.

(sec-rcl-the-geometric-classification-theorem)=
### The geometric classification theorem

Continue with $B=\Gamma_0(F,\mathcal H)$ of degree $m$. Define

$$
\operatorname{Conf}_B(\mathcal D|_{U^*})
=\bigsqcup_{\omega\in U^*}\operatorname{Hom}_*(B,D_\omega).
$$ (eq-rcl-configuration-field)

Its topology is induced by the evaluation embedding into the
product, over the common base $U^*$, of one copy of
$\mathcal D|_{U^*}$ for each $b\in B$. Thus a section $r$ is
continuous exactly when $\omega\mapsto r_\omega(b)$ is a
continuous field section for every $b$. Each fibre is compact
and, after a decomposition {eq}`eq-rcl-fibre-decomposition`, equals

$$
\operatorname{Hom}_*(B,D_\omega)\cong
\prod_j\mathcal R_{d_{\omega,j}}(\mathcal H).
$$

No local triviality or compactness of the total configuration
space is required.

:::{prf:theorem} Geometric two-stratum classification
:label: thm-rcl-geometric

Fix $X=U\sqcup F$, with $U$ open, $F$ closed, and both
second countable locally compact Hausdorff. Fix a locally trivial $M_n$-bundle
$\mathcal E$ on $U$ and a locally trivial $M_m$-bundle
$\mathcal H$ on $F$.
Marked extensions with these layer bundles are classified by
continuous sections $r$ of {eq}`eq-rcl-configuration-field`
satisfying

$$
\overline{C}^{\,X}\cap F
=\overline{\bigcup_{\omega\in C^*}\operatorname{supp}(r_\omega)}^{\,F}
\qquad(C\text{ closed in }U),
$$ (eq-rcl-general-support)

modulo bundle automorphisms $\alpha$ of $\mathcal E$ over $U$
and $\gamma$ of $\mathcal H$ over $F$ satisfying

$$
\widehat\alpha_\omega\circ r_\omega
=r'_\omega\circ\gamma\qquad(\omega\in U^*).
$$ (eq-rcl-general-gauge)

Here $\gamma$ also denotes its section-algebra automorphism,
and $\widehat\alpha_\omega$ is induced by $M(\alpha)$.
Reconstruction is

$$
A_r=\{(a,b)\in\Gamma(\beta U,\mathcal D)\oplus B:
a|_{U^*}=r(b)\}.
$$ (eq-rcl-geometric-pullback)

The result is separable and preliminary with the stated weights.
:::

:::{prf:proof}
By {eq}`eq-rcl-bundle-corona`, a continuous configuration section
is exactly a Busby map $B\to Q(I)$: the homomorphism laws are
pointwise and contractivity supplies the uniform estimate
$\sup_\omega\|r_\omega(b)\|\leq\|b\|$. Conversely, a homomorphism
to the section algebra evaluates to such a continuous field. This proves
the pullback correspondence.

For $C$ closed in $U$, choose, for a given $b\in B$, a
multiplier lift $a$ of $\tau(b)$. The localised Busby map
then satisfies

$$
\begin{aligned}
\tau_C(b)=0
&\iff a|_C\in\Gamma_0(C,\mathcal E|_C)\\
&\iff \nu_a(\omega)=0\quad\text{for all }\omega\in C^*\\
&\iff r_\omega(b)=0\quad\text{for all }\omega\in C^*.
\end{aligned}
$$

The middle equivalence uses the scalar norm function and
$\beta C=\overline{C}^{\,\beta U}$, without a global frame.
Since $D_\omega$ is finite-dimensional, $\ker r_\omega$
is the ideal vanishing on a finite set of evaluation supports: each
irreducible summand of $r_\omega$ is an evaluation representation
of the homogeneous algebra $B$, and only finitely many summands fit
inside the finite-dimensional algebra $D_\omega$.
{prf:ref}`thm-rcl-topology` gives {eq}`eq-rcl-general-support`.

A bundle automorphism $\alpha$ over $U$ fixes the centre
pointwise. Its multiplier extension fixes $C(\beta U)$,
preserves all $J_\omega$, and induces the field maps in
{eq}`eq-rcl-general-gauge`. They preserve $t_\omega$, since
normalised traces are preserved on $U$.
The extension equivalence {eq}`eq-rcl-extension-equivalence`
now gives exactly {eq}`eq-rcl-general-gauge`, in both directions.
It also identifies all the morphisms.
Separability and irreducible dimensions follow from the ideal
and quotient as in {prf:ref}`thm-rcl-topology`.
:::

This is an exact version of two-layer reconstruction in terms of Busby maps, with gauges induced
from the strata. The support equation tests the prescribed primitive topology on all closed
subsets of $U$; the canonical multiplier field also handles homogeneous open bundles that are
not of finite type.

If $\mathcal E$ has finite type, $\mathcal D$ is a locally trivial $M_n$-bundle
over $\beta U$. Then {eq}`eq-rcl-configuration-field` is the
ordinary associated configuration bundle with fibre
$\mathcal R_n(\mathcal H)$ and structure group $\operatorname{PU}(n)$ acting by
postcomposition. Otherwise the continuous field in
{eq}`eq-rcl-configuration-field` is the necessary replacement.
Its field structure and trace are constructed from $\mathcal E$;
they are not extra freely chosen invariants.

(sec-rcl-trace-weights-and-geometric-orthogonality)=
### Trace weights and geometric orthogonality

In the $j$-th component of $D_\omega$, let
$k_{\omega,j,y}$ be the evaluation multiplicity of $y\in F$
in $r_\omega$. Set

$$
K_{\omega,y}=\sum_j\ell_{\omega,j}k_{\omega,j,y}.
$$

Equations {eq}`eq-rcl-fibre-decomposition`–{eq}`eq-rcl-fibre-trace` give

$$
m\sum_yK_{\omega,y}\leq n,\qquad
t_\omega(r_\omega(b))
=\frac mn\sum_yK_{\omega,y}\operatorname{tr}_m(b(y)).
$$ (eq-rcl-trace-multiplicity)

Thus the configurations determine finite subprobability measures

$$
\mu_\omega=\frac mn\sum_yK_{\omega,y}\delta_y.
$$

Missing mass represents the zero part. These measures retain
multiplicity information, but forget placement and multiplication.

For gluing along a homogeneous common ideal
$J=\Gamma_0(V,\mathcal E)$, express two Busby maps
$\lambda_i:B_i\to Q(J)$ as boundary fields $r_{i,\omega}$.
The exact gluing condition is

$$
r_{1,\omega}(B_1)r_{2,\omega}(B_2)=0
\quad\text{in }D_\omega,\qquad \omega\in V^*.
$$

After any faithful embedding $D_\omega\hookrightarrow M_n$,
let $p_{i,\omega}$ project onto the active subspace of
$r_{i,\omega}$. Its finite-dimensional image has this projection
as its unit. Hence the condition is precisely

$$
p_{1,\omega}p_{2,\omega}=0.
$$

The active projections need not form a continuous field, since
summands can escape to infinity. This is a pointwise assertion.
It implies a rank budget
$\operatorname{rank} p_{1,\omega}+\operatorname{rank} p_{2,\omega}\leq n$, but that inequality
alone does not imply orthogonality. {prf:ref}`ex-rcl-descent-failure`
violates even the rank budget. In general one must retain the
actual relative positions of the representation subspaces.

(sec-rcl-computed-invariants)=
## Bounded presentations, rank computations, and Moore groups

(sec-rcl-finite-presentations-in-bounded-degree)=
### Finite presentations in bounded degree

Let $A$ be $n$-subhomogeneous, meaning that every irreducible
representation has dimension at most $n$. Set

$$
 X_k=\{x:w_A(x)=k\},\quad V_k=\{x:w_A(x)\geq k\},\quad
 J_k=A(V_k),\qquad J_{n+1}=0.
$$

The sets $V_k$ are open by lower semicontinuity, and each $X_k$
is locally compact Hausdorff. Thus there are matrix bundles
$\mathcal E_k\to X_k$ and exact sequences

$$
 0\longrightarrow J_{k+1}\longrightarrow J_k
 \longrightarrow B_k:=\Gamma_0(X_k,\mathcal E_k)\longrightarrow0,
 \qquad k=n,n-1,\ldots,1.
$$ (eq-rcl-bounded-chain)

Starting with $J_{n+1}=0$, the full invariant can therefore be
specified by at most $n$ matrix bundles and the Busby maps
$\tau_k:B_k\to Q(J_{k+1})$, with the localised-kernel condition
for the prescribed topology on $V_k$. Empty layers are omitted.
Equivalence is the recursive bundle-and-extension gauge equivalence
of {prf:ref}`thm-rcl-recursive`; the choices are not an independent
product of bundle cohomology sets and extension sets, since the
corona at step $k$ depends on the preceding reconstruction.

This dimension filtration can replace the locally homogeneous filtration in the reconstruction
proof: the proof uses only the successive homogeneous quotients and the specified topology. It
gives a finite description of the invariant, but the spaces of Busby homomorphisms need not have
a finite numerical classification. For homogeneous algebras it is the classification of
{prf:ref}`thm-matrix-bundles-cech`; for the finite endpoint models above it reduces to
multiplicity matrices. The invariant organises marked isomorphisms and exact extension
coordinates; it does not treat other morphisms.

:::{prf:proposition} Computing the Pedersen invariants
:label: prop-rcl-rank-from-filtration

For the canonical filtration $(Y_\alpha,S_\alpha)$ of a marked
algebra over $(X,w)$,

$$
 \ell_P(A)=\min\{\alpha:Y_\alpha=\varnothing\}
          =\sup_{x\in X}(o_w(x)+1),\qquad
 \mathrm{rk}_{P}(A)=\sup_{\alpha,\ x\in S_\alpha}(\omega\alpha+w(x)).
$$

If $A\ne0$ is $n$-subhomogeneous, then

$$
 \ell_P(A)\leq n,\qquad
 \mathrm{rk}_{F}(A)\leq\mathrm{rk}_{P}(A)\leq\omega(n-1)+1.
$$

For any nonzero preliminary $A$ with $\ell_P(A)=m+1<\omega$,
$\mathrm{rk}_{P}(A)=\omega m+k$ when the weights on the final stratum have
finite maximum $k$, and $\mathrm{rk}_{P}(A)=\omega(m+1)$ when they are
unbounded there.
:::

:::{prf:proof}
The first formulas are the definitions. On a residual
where the weight is at most $q$, its $q$-locus is open and has
constant weight, so it disappears at the next derivative. Induction
gives $w\leq n-j$ on $Y_j$. This proves termination by stage
$n$ and the stated rank bound, including $n=1$. When the last
nonempty stratum has order $m$, all earlier point ranks are at
most $\omega m$, whereas its ranks are $\omega m+w(x)$.
Taking the supremum proves the last assertion. The Fell bound was
proved in [](#sec-rcl-rank-definitions).
:::

(sec-rcl-how-the-attaching-data-enter-fell-rank)=
### How the attaching data enter Fell rank

The full presentation determines the rank weights needed for Fell
rank. At a successor pullback

$$
 E_\tau=\{(m,b)\in M(I)\oplus B:q_I(m)=\tau(b)\},
$$

its positive elements are exactly the pairs with $m\geq0$ and
$b\geq0$ satisfying that equation. On the open stratum the
weight is $\operatorname{rank}\widetilde\pi_x(m)$; on the closed stratum it is
$\operatorname{rank}\pi_y(b)$. Restrict to any open subset where it is positive,
take its weighted derivative, and minimise the point rank as in
{prf:ref}`def-rcl-imported-ranks`. This is an exact procedure from
the presentation. In unrestricted coronas the minimisation remains
a genuine problem about positive elements; the classification
does not turn it into a numerical algorithm. At limit stages one
must use positive elements of the norm completion, rather than
assume an ordinal rank is preserved by norm approximation.

:::{prf:proposition} Fell rank is not a weighted-spectrum invariant
:label: prop-rcl-ranks-convergent

For the family $A_r$ of {prf:ref}`prop-rcl-convergent-structure`,

$$
 \ell_P(A_r)=2,\qquad \mathrm{rk}_{P}(A_r)=\omega+1,
$$

whereas

$$
 \mathrm{rk}_{F}(A_r)=
 \begin{cases}
 1,&r_n=1\text{ eventually},\\
 \omega+1,&r_n>1\text{ for infinitely many }n.
 \end{cases}
$$

Thus even Hausdorff weighted spectrum does not determine Fell rank.
:::

:::{prf:proof}
All finite points are isolated, and their weights $n$ are
unbounded in every neighbourhood of $\infty$, whose weight is
one. The dimension derivative leaves $\{\infty\}$ after one
step and is empty after two. Its point ranks are $n$ and
$\omega+1$, respectively.

The isolated points are Fell points. If $r_n=1$ eventually,
the projection $p=(p_n)$ is a rank-one local section near
$\infty$, so the whole algebra is Fell. Otherwise, let
$a=i+\lambda p\in(A_r)_+$ be nonzero at $\infty$. Then
$\lambda>0$, $\|i_n\|\to0$, and for all large $n$ the
restriction of the quadratic form of $a_n$ to $p_n\mathbb C^n$ is
bounded below by $\lambda/2$. Hence $\operatorname{rank} a_n\geq r_n$.
For every positive local section $(V,a)$ at $\infty$, its
weight is one at $\infty$ and at least two at infinitely many
points of $V$. Thus the weight is not locally constant at
$\infty$, and $\infty\in\partial_1(V,w_a|_V)$. Its point
rank, and hence the whole rank of this section, is at least
$\omega+1$. Taking the minimum proves the lower bound.
The section $p$ has weight $r_n$ at $n$ and one at
$\infty$; its point order at $\infty$ is one and its
whole weighted rank is $\omega+1$. This gives the matching
upper bound.
:::

:::{prf:proposition}
:label: prop-la-rcl-convergent

Let $X_\infty=\{1,2,\ldots\}\cup\{\infty\}$ be the one-point compactification of the
positive integers, with $w(n)=n$ and $w(\infty)=1$, and for projections $p_n\in M_n$ of
ranks $1\leq r_n\leq n$ let $A_r=\bigoplus_nM_n+\mathbb C(p_n)_n\subseteq\prod_nM_n$.

1. Every separable preliminary algebra marked over $X_\infty$ is marked-isomorphic to some
   $A_r$, and $A_r\cong_XA_{r'}$ if and only if $r_n=r'_n$ for all but finitely many $n$;
   so there are continuum many marked classes.
2. Each $A_r$ is AF, with $K_0(A_r)=\bigoplus_n\mathbb Z\oplus\mathbb Z$ and
   $K_1(A_r)=0$; it is unital exactly when $r_n=n$ eventually, and no $A_r$ is a
   shrinking algebra ({prf:ref}`ex-rcl-unbounded`). The positive
   cone and the scale of $K_0$ depend on $r$.
3. $\ell_P(A_r)=2$ and $\operatorname{rk}_P(A_r)=\omega+1$, while
   $\operatorname{rk}_F(A_r)=1$ if $r_n=1$ eventually and $\operatorname{rk}_F(A_r)=\omega+1$
   otherwise. So the weighted spectrum, even when Hausdorff, does not determine the
   Fell rank.
:::

:::{prf:proof}
Items (1)–(3) are {prf:ref}`prop-rcl-convergent-moduli`,
{prf:ref}`prop-rcl-convergent-structure`, and {prf:ref}`prop-rcl-ranks-convergent`.
:::

*Proof summary.* The first layer is $I=\bigoplus_nM_n$ and the second is $\mathbb C$,
so a presentation is a projection in $Q(I)=\prod_nM_n/\bigoplus_nM_n$, which lifts to a
sequence of projections $(p_n)$. Every infinite set $C$ of integers accumulates at
$\infty$, and the localised map is injective because each compression $p_n$ with
$n\in C$ is nonzero, so every presentation is admissible. Marked automorphisms of $I$
act by unitaries in each $M_n$, which preserve the ranks, and equality in the corona
ignores finitely many $n$. A positive local section at $\infty$ of weight one exists
exactly when $r_n=1$ eventually.

:::{prf:remark} Two strata and an open problem
:label: rem-la-rcl-comparisons

When both strata are homogeneous, the Busby invariant of
{prf:ref}`thm-la-rcl-topology` is a continuous field of boundary configurations
over the Stone–Čech remainder of the open stratum, and the topology test becomes a
support condition on this field; the extensions with prescribed layer bundles are
classified by such fields modulo bundle automorphisms. Over $S^4$ with weight $2$, the
algebras $C(S^4,M_2)$ and the sections of the bundle clutched by a generator of
$\pi_3(\operatorname{PU}(2))$ are not marked-isomorphic,
although $H^3(S^4,\mathbb Z)=0$, so that the Dixmier–Douady class of
{prf:ref}`rem-dixmier-douady` cannot tell them apart. Other classifications cover parts of this
problem: unital algebras with a bound on the dimensions, the recursive subhomogeneous algebras of
{prf:ref}`def-rsh-algebra`, the subhomogeneous algebras through proper pointed
$m$-towers, Hausdorff spectra with unbounded
dimension, and bundles whose fibres vary.
It is an open problem to find a coefficient defined directly from $(X,w)$, with a geometric
compatibility condition, whose global objects form a groupoid equivalent to
$\mathsf{PF}(X,w)$.
:::

The two choices $r_n=1$ and $r_n=n$ already prove the
nondependence assertion. More strongly, among the continuum many
classes over this fixed weighted spectrum, exactly one marked
class is Fell; all other classes have frank
$(\omega+1,\omega+1)$. Thus the frank also fails dramatically
to recover the full invariant.

The failure of weighted-spectrum determination already follows from
two bounded examples $B_2,B_3$. With $I_2=c_0(\mathbb N,M_2)$ and
$e=e_{11}$, these are

$$
 B_2=I_2+\mathbb C(e,e,\ldots),\qquad
 B_3=I_2+\mathbb C(1_2,1_2,\ldots).
$$

Both have primitive space $\mathbb N\cup\{\infty\}$, with weight two
at each isolated point and one at $\infty$. The constant section
$e$ makes $B_2$ Fell. In $B_3$, every positive element nonzero
at $\infty$ converges to $\lambda1_2$, for $\lambda>0$,
and therefore has rank two on a tail. Thus $\infty$ is not a Fell
point. The same derivative calculation as above gives
$\mathrm{rk}_{F}(B_2)=1$ and $\mathrm{rk}_{F}(B_3)=\omega+1$ under
{prf:ref}`def-rcl-imported-ranks`.

More generally, that rank-one obstruction is one of multiplicity. Upper multiplicity one is
equivalent to Fell's condition ({prf:ref}`thm-upper-multiplicity`). In the coordinates of scaled
bundles, upper and lower multiplicities along a convergent net are the limsup and liminf of the
local embedding ranks. For the sequence of isolated points in this example those ranks are
$r_n$. The eventual-rank-one criterion therefore agrees with the one by upper multiplicity; the
values $1$ and $\omega+1$ above compute the different ordinal Fell-rank invariant under the
stated normalisation.

For the doubled-endpoint algebra $A_{p,q}$, the same elementary
argument gives point Fell rank one at the first endpoint exactly
when $p=1$, and at the second exactly when $q=1$. Indeed, a
positive section nonzero at the first endpoint has interior rank
at least $p$ near it, by its norm limit on the $p$-corner;
the cutoff corner projection has rank $p$ on the interior and
one at that endpoint. If $p>1$, the derivative retains the
endpoint once and its rank is $\omega+1$; if $p=1$, the
section has constant rank one. The $q$-corner gives the same
proof at the other endpoint. Its Pedersen
length is two and rank $\omega+1$. This identifies precisely
which endpoint multiplicities obstruct Fell's condition.

(sec-rcl-explicit-moore-group-presentations)=
### Explicit Moore-group presentations

For a second countable locally compact Moore group $G$, use its
*full* group algebra. Its weighted spectrum is

$$
 (X,w)=(\widehat G,[\pi]\mapsto\dim\pi).
$$

Fourier transformation sends $f\in L^1(G)$ to the matrix field $\pi\mapsto\pi(f)$. These fields
are dense in $C^*(G)$. On each homogeneous stratum they determine the matrix bundle; at each
successor extension, a lift of a quotient element acts on the preceding ideal by multiplication,
and its multiplier class is the Busby invariant. The localised-kernel topology condition holds
because this is the actual algebra. This describes how to extract the invariant from a concrete
representation model; it does not assert that the weighted dual alone determines it. The ranks
of these algebras are treated in [](#sec-ranks-moore-groups); the calculations below for a
general compact factor recover and extend its examples with the infinite dihedral group,
$SU(2)$, and compact factors.

For an abelian locally compact second countable group $H$ and
a compact metrizable group $K$, Pontryagin duality and
Peter–Weyl theory give the complete presentation

$$
 C^*(H\times K)\cong
 \bigoplus_{\pi\in\widehat K}^{c_0}
       C_0(\widehat H,M_{d_\pi}),\qquad d_\pi=\dim\pi.
$$ (eq-rcl-abelian-compact-presentation)

Its bundles are trivial, its components are clopen, and there are
no nonzero attaching maps. Consequently

$$
 \ell_P=1,\qquad \mathrm{rk}_{F}=1,\qquad
 \mathrm{rk}_{P}=\sup_{\pi\in\widehat K}d_\pi.
$$

The last supremum is the largest degree if bounded, and $\omega$
otherwise. This includes finite groups, compact groups, and abelian
groups. For instance $C^*(S_3)=\mathbb C\oplus\mathbb C\oplus M_2$ has
$(\ell_P,\mathrm{rk}_{P},\mathrm{rk}_{F})=(1,2,1)$, whereas $SU(2)$, whose
irreducible degrees are $1,2,3,\ldots$, gives $(1,\omega,1)$.

:::{prf:example} The infinite dihedral group
:label: ex-rcl-dihedral-invariant

Let $D_\infty=\mathbb Z\rtimes C_2$, with inversion action. Its interval model is classical: the
universal unital C*- algebra generated by two projections, $C^*(C_2*C_2)$, is identified with
this algebra, up to the reparametrisation $x=\cos^2(t/2)$ (compare
{prf:ref}`ex-two-projections`).

We record its coordinates to extract the present invariant.
The two-dimensional representations are

$$
 r\longmapsto\operatorname{diag}(e^{it},e^{-it}),\qquad
 s\longmapsto\begin{pmatrix}0&1\\1&0\end{pmatrix},
 \qquad 0<t<\pi.
$$

At each endpoint they split into two characters. After a fixed
unitary change of basis diagonalising the matrix for $s$,

$$
 C^*(D_\infty)\cong
 \{f\in C([0,\pi],M_2): f(0),f(\pi)\text{ are diagonal}\}.
$$ (eq-rcl-dihedral-model)

Indeed Fourier transformation identifies the group algebra with
$C(\mathbb T)\rtimes C_2$. Choosing the closed upper semicircle
as fundamental domain identifies its fields with the displayed
algebra; the fixed-point commutation condition at $1,-1$ becomes
diagonality in this basis. On the free orbits the fibre is all
of $M_2$, giving the stated continuous-field model.

The invariant consists of the trivial bundle over $(0,\pi)$,
four scalar endpoint fibres, and the endpoint embedding matrices
(with $M_1$ referring to $t=\pi$)

$$
 M_0=(1,1,0,0),\qquad M_1=(0,0,1,1).
$$

The Busby map takes a tuple $(a,b,c,d)$ to the corona class
of any bounded continuous matrix field having limits
$\operatorname{diag}(a,b)$ and $\operatorname{diag}(c,d)$ at the two endpoints.
Different interpolations differ by the ideal
$C_0((0,\pi),M_2)$.
The spectrum has two points over each endpoint, with every
neighbourhood of either containing a sufficiently short adjacent
open interval. Thus

$$
 \ell_P=2,\qquad \mathrm{rk}_{P}=\omega+1,\qquad \mathrm{rk}_{F}=1.
$$

The Fell assertion follows by a rank-one diagonal projection
multiplied by a scalar cutoff near a chosen endpoint; its support
contains that character and excludes the other endpoint character.
Interior points have the usual local rank-one sections. Finally,

$$
 K_0\cong\ker(1,1,-1,-1)\cong\mathbb Z^3,
 \qquad [1]=(1,1,1,1),\qquad K_1=0,
$$

with positive cone the intersection with $\mathbb Z_{\geq0}^4$.
This is the computation of {prf:ref}`ex-rcl-nccw-computation` specialised to
the
group algebra.
:::

For $G=D_\infty^m\times K$, tensoring these concrete fields and then applying the Peter–Weyl
theorem gives the whole invariant: trivial matrix bundles on the product strata, diagonal face
embeddings obtained by tensoring the endpoint maps, and the resulting compatible maps at their
intersections. In the component labelled by $\pi\in\widehat K$, a point with exactly $j$
endpoint coordinates has weight $2^{m-j}d_\pi$ and order $j$. To see the latter, inductively the
$j$th residual consists of points with at least $j$ endpoint coordinates. Its exactly-$j$ locus
is locally constant, while every neighbourhood of a point with more endpoints meets smaller
endpoint counts and hence different weights. Local rank-one sections tensor to local rank-one
sections. Therefore, for $m\geq0$,

$$
 \ell_P(G)=m+1,\qquad \mathrm{rk}_{F}(G)=1,\qquad
 \mathrm{rk}_{P}(G)=
 \begin{cases}
 \omega m+d,&d=\max_{\pi\in\widehat K}d_\pi<\infty,\\
 \omega(m+1),&\{d_\pi\}\text{ unbounded}.
 \end{cases}
$$ (eq-rcl-dihedral-product-ranks)

These recover and extend the rank computations of [](#sec-ranks-moore-groups) for
products with the infinite dihedral group and with $SU(2)$, with the attaching maps made
explicit in the present coordinates.

(sec-rcl-finite-actions-and-branching-multiplicities)=
### Finite actions and branching multiplicities

A further computable family is $G=H\rtimes F$, where $H$
is abelian and $F$ finite. Put $T=\widehat H$. The
irreducible labels for $C_0(T)\rtimes F$ are

$$
 (x,\sigma),\quad \sigma\in\operatorname{Irr}(F_x),
 \qquad\text{modulo conjugation by }F,
 \qquad w(x,\sigma)=[F:F_x]\dim\sigma.
$$

This follows directly on an orbit from
$C(Fx)\rtimes F\cong
M_{[F:F_x]}(C^*(F_x))$. Near a point with stabiliser $K$,
choose a slice and a sequence of points with common stabiliser
$L\leq K$. The limiting representation of a label
$\sigma\in\operatorname{Irr}(L)$ decomposes with multiplicities

$$
 m_\rho=[\operatorname{Ind}_L^K\sigma:\rho]
        =[\rho|_L:\sigma],\qquad \rho\in\operatorname{Irr}(K).
$$ (eq-rcl-branching-boundary)

Here $[V:\rho]$ is the multiplicity of the irreducible $\rho$ in $V$. Fixed coset bases give the
actual embeddings $b\mapsto\bigoplus_\rho(b_\rho\otimes1_{m_\rho})$, up to unitary conjugacy,
and hence the local boundary configurations. Indeed the induced matrices depend continuously on
the base point in such a slice, and induction in stages gives
$\operatorname{Ind}_L^F\sigma
=\operatorname{Ind}_K^F\operatorname{Ind}_L^K\sigma$. For groups
with an open normal abelian subgroup of finite index, the criterion for convergence in the dual
describes precisely this mechanism of converging characters, stabilisers, and induced
representations, including projective little-group data. Such group C*-algebras can give a
nontrivial $M_2$-bundle on the torus, or fields of matrices over a triangle in which the
dimension of the fibre changes.

Thus finite-group character tables compute the local multiplicity
part of the invariant. Global stabiliser-stratum topology and
the transition maps between coset bases must also be retained;
the bundles can carry monodromy. The displayed integers alone
are not asserted to classify every such crossed product. For a
non-split group extension, projective little-group representations
and their multiplier cocycles must also be included.

For example, in the permutation action of $S_3$ on its
two-dimensional real reflection representation, generic stabiliser
is trivial, wall stabiliser is $C_2$, and the origin stabiliser
is $S_3$. The generic-to-origin branching is
$\operatorname{Ind}_{1}^{S_3}1=1\oplus\mathrm{sgn}
\oplus2\,\mathrm{std}$; the two wall labels branch as
$\operatorname{Ind}_{C_2}^{S_3}1=1\oplus\mathrm{std}$ and
$\operatorname{Ind}_{C_2}^{S_3}\mathrm{sgn}
=\mathrm{sgn}\oplus\mathrm{std}$.
This illustrates both the extra multiplicity information invisible
to incidence alone and the calculations needed beyond the weights.

(sec-rcl-conclusion)=
## Polarised interpretation and remaining problems

(sec-rcl-what-the-classification-establishes)=
### What the classification establishes

The three main results have distinct roles. {prf:ref}`thm-la-rcl-gluing`(2) characterises
effective descent of open chart ideals by corona orthogonality, starting from the binary
criterion in part (1). {prf:ref}`thm-la-rcl-recursive` assembles classical homogeneous and
extension correspondences into recursive coefficient objects with a prescribed-topology test and
limit completion. {prf:ref}`thm-la-rcl-cech` is their formal descent consequence, recording the
resulting exact isomorphism classes as $\check{\mathbb H}^0_{\mathrm{ad}}(X,\mathfrak P_w)$.
Thus *cohomological* refers to a cover-and-descent organisation of the Busby data, not to their
replacement by characteristic classes. The multiplier voltage supplies the two localisation
directions, whereas corona orthogonality separately records multiplication between chart ideals.

On a fixed local-isomorphism component the invariant is
$\check H^1_{\mathrm{ad}}(X,\mathcal G_{A_0})$. For constant weight,
descent admissibility is automatic; choosing the trivial matrix bundle
as reference model recovers the classical nonabelian first cohomology
of $\mathcal{PU}(n)$. The abelian Čech
comparison groups discussed in {prf:ref}`rem-rcl-polish-covers` admit
Polish covers under the hypotheses stated there.

(sec-rcl-computable-regimes-and-applications)=
### Computable regimes and applications

The abstract invariant has several concrete uses. First, the
localised-kernel equation and corona orthogonality are necessary and
sufficient compatibility conditions in the respective reconstruction
and gluing problems. They can rule out a proposed attachment before
one constructs the full algebra, although checking arbitrary corona
homomorphisms need not reduce to a finite numerical procedure.
The case $m>n$ above is
the most elementary example, while the general rank budget and support
equation give finer incidence obstructions.

Second, substantial parts of the invariant are explicitly computable.
For constant rank, {prf:ref}`cor-rcl-homogeneous-computations` reduces
low-dimensional examples to ordinary cohomology and gives the sphere
table. For finite boundary algebras,
{prf:ref}`rem-rcl-finite-boundary` reduces unitary-conjugacy classes to
integer multiplicity vectors or matrices; before quotienting, the
remaining placement spaces are compact homogeneous manifolds. In the
equal-rank bundle case, {eq}`eq-rcl-equal-rank-frame` identifies the
whole representation space with a one-point compactified frame
bundle. At the opposite extreme,
{prf:ref}`prop-rcl-convergent-moduli` computes an unbounded-rank
moduli set as eventual-equality classes of integer sequences, showing
that an explicit answer may already have cardinality continuum.

Third, the same data answer structural questions beyond enumeration.
{prf:ref}`cor-rcl-automorphism-stabilizer` computes the marked
automorphism group as the stabiliser of the Busby coefficient, and its
recursive use gives the corresponding stabiliser description through
all strata. Exact boundary multiplicities also distinguish examples
having the same weighted spectrum, homogeneous matrix bundles, and
even the same $K$-groups with distinguished unit, as in
{prf:ref}`ex-rcl-multiplicity`. These features make the machinery useful
for constructing and separating recursive subhomogeneous and
one-dimensional NCCW building blocks, and for detecting when coarser
invariants have forgotten the attaching data.

(sec-rcl-the-intrinsic-coefficient-problem)=
### The intrinsic coefficient problem

Completeness leaves an intrinsic-geometric question: the coefficient
prestack still contains the recursive extension problem, rather than
being determined by the numerical values of $w$.

An intrinsic polarised coefficient object should encode:

1. homogeneous matrix bundles on the canonical locally closed
   pieces;
2. multiplier hulls and section ideals, with coherent signed
   localisation;
3. attaching homomorphisms and the exact gauges induced from the
   strata;
4. spectral admissibility by localised kernels, or boundary support
   when the configuration model applies;
5. corona orthogonality as part of effective descent; and
6. norm completion at countable limit stages.

Thus local objects must retain the spectral admissibility test,
and their cocycles must retain the descent admissibility test.

:::{prf:remark} Problem: Intrinsic polarised coefficient
:label: rem-rcl-intrinsic-polarized-coefficient

Define, directly from $(X,w)$, its locally closed homogeneous pieces,
and the multiplier voltage, a geometric groupoid-valued coefficient
with a geometric compatibility condition describing exactly the admissible
classes of $\mathfrak P_w$. Prove that its global objects form a groupoid
equivalent to $\mathsf{PF}(X,w)$, and hence to the groupoid of marked
separable preliminary C*-algebras.
:::

{prf:ref}`ex-rcl-descent-failure` shows that the present prestack cannot
be turned into that object merely by ignoring descent admissibility.
{prf:ref}`ex-rcl-h1-overcount` strengthens the obstruction:
even cocycles in the automorphism sheaf of one fixed realisation need
not be effective.

There is a categorical restriction on possible answers. An equivalence
on every open set, coherent with restriction, preserves the property
that all descent data are effective: it transports both cocycles and
their global realisations. Hence, whenever $\mathfrak P_w$ admits
a non-effective descent datum, as over $X_4$ in
{prf:ref}`ex-rcl-descent-failure` and {prf:ref}`ex-rcl-h1-overcount`, no
prestack equivalent to $\mathfrak P_w$ on this same open-cover site
can be a stack. For such $(X,w)$, any proposal removing the separate
descent-admissibility test must modify the local data, the allowed
covers, or the notion of descent. Ordinary stackification then adds
the nonrealisable objects of {prf:ref}`ex-rcl-h1-overcount`.
For constant weight $n$, the proof of {prf:ref}`prop-rcl-homogeneous`
identifies $\mathfrak P_w$ with the stack of locally trivial
$M_n$-bundles; all descent data are effective in that case.

(sec-rcl-the-remaining-geometric-step)=
### The remaining geometric step

{prf:ref}`rem-rcl-boundary-specialization` isolates the remaining gap:
{prf:ref}`thm-rcl-geometric` geometrises the Busby invariant for a
homogeneous open ideal, but accumulated nonhomogeneous ideals need not
have uniformly finite-dimensional corona fibres. The recursive
classification remains valid without a uniform configuration model.

A natural next problem is to describe boundary representation data for
these accumulated ideals and compare the resulting signed localisation
with the approaches by spaces of representations. Any such
description must preserve exact isomorphism and the supported
restriction domains. Stabilisation and arbitrary boundary conjugacy
cannot be substituted: {prf:ref}`ex-rcl-sphere` shows that doing so
erases classical Fell twisting.

This problem should be distinguished from that of extending the duality with semigroups of
representations from bounded to unbounded finite dimensions, where the difficulty is to select
the correct compatible section algebra. The exact ideal recursion neither constructs such an
unbounded duality with bundles of semigroups nor settles the classification of its structure
maps; it retains the actual accumulated coronas.

On suitable smooth fixed-type loci, Stiefel connections and their curvature provide possible
differential coordinates. No smooth structure on the whole remainder or configuration field
follows. Real Chern–Weil classes alone already miss the $\mathbb Z/n$ twisting over $S^2$: for
$\operatorname{PU}(n)$ there is no degree-one invariant polynomial on $\mathfrak{su}(n)$, while
higher classes have degree at least four. This says nothing against the full bundle with
connection. A tensor-categorical approach would require additional structure, such as conjugates
and tensor products; no such enhancement of $\mathfrak P_w$ is asserted here. Models by tensor
categories give examples of the additional structure: the lifting of cocycles in a normaliser
governs embeddings into vector bundles, while the duality for presheaves assumes simple units
and an embedding into a Hilbert presheaf, with an obstruction to liftability that can be
expressed by gerbes. These are realisation problems with their own hypotheses, rather than
consequences of the isomorphism groupoid constructed here.

Finally, the present results concern a groupoid of objects and
isomorphisms. General *-homomorphisms need not induce maps of primitive
spectra, so the classification does not automatically extend to a
contravariant equivalence on all morphisms. Developing that functorial
theory remains a separate task.

% history

The C*-algebras whose irreducible representations all have the same finite dimension were
described by matrix bundles in 1961, by Fell {cite:p}`Fell1961` and by Tomiyama and Takesaki
{cite:p}`TomiyamaTakesaki1961`. Vasil'ev took up in 1966 the algebras whose irreducible
representations have different finite dimensions. The article describes the representations of a
finite-dimensional algebra by their multiplicities (Property C\*5 and Propositions 1–2, pp.
138–139 of {cite}`Vasilev1966`), finds $n$ classes of bundles over $S^2$, up to an equivalence
that may also move the base (Section 5, p. 147 of {cite}`Vasilev1966`), has the case $N=2$ of
{prf:ref}`ex-la-rcl-doubled` as an example (Section 6, p. 147 of {cite}`Vasilev1966`), and
treats the algebras with unit and bounded dimensions (Theorem 4, pp. 153–155 of
{cite}`Vasilev1966`).

The passage from the strata to the whole algebra is a problem of extensions. Busby classified
the extensions of C*-algebras in 1968 by homomorphisms into the corona (Proposition 4.2 and
Theorem 4.3 of {cite}`Busby1968`), studied when two extensions are equivalent (Proposition 5.1
of {cite}`Busby1968`), and determined the topology of the primitive ideal space (Theorem 6.3, p.
94 of {cite}`Busby1968`), of which {prf:ref}`lem-rcl-closure` is a localised form. The same
article has two examples close to {prf:ref}`prop-la-rcl-convergent`. The extensions of
$\mathbb C$ by $c_0(\mathbb N,M_2)$ fall into seven classes of weak equivalence (Section 7,
especially Lemmas 7.1 and 7.3, pp. 95–98 of {cite}`Busby1968`), and two algebras $B_2$ and $B_3$
show that the primitive ideal space with the dimensions does not determine the algebra (Section
7, p. 98 of {cite}`Busby1968`). Delaroche studied extensions in a memoir of 1972. The extensions
of $\mathbb C$ by $c_0(\mathbb N,K(H))$, for $H$ infinite-dimensional, are classified there by
sequences of ranks (VIII.7, pp. 135–136 of {cite}`Delaroche1972`), the equivalence used in
{prf:ref}`cor-rcl-doubled-complete` is the semi-equivalence of IV.3.4–IV.3.5, pp. 69–70 of
{cite}`Delaroche1972`, and {prf:ref}`lem-rcl-interval-straightening` can be derived from the
results on the extension and uniqueness of gauges (V.2.1, V.2.3(ii), V.2.9, and VI.3.3, pp.
75–77, 81–82, 95–96 of {cite}`Delaroche1972`). The text proves it directly.

Dupré developed a classification of bundles of finite-dimensional algebras whose fibre may vary,
by successive extensions over the strata (Main Theorem and Corollary, p. 6 of
{cite}`Dupre1979`). The memoir of 1979 describes the spaces of homomorphisms between the fibres
(Lemma 3.10, p. 20, and pp. 59–62 of {cite}`Dupre1979`), pastes bundles along directed cocycles
of embeddings (pp. 33–37 of {cite}`Dupre1979`), and classifies extensions over a collar by the
gauges that extend over the adjoining strata (Corollary 9.2, pp. 55–56 of {cite}`Dupre1979`);
for two strata see Main Theorem and Corollary; Corollaries 9.2–9.3 of {cite}`Dupre1979`. Evans
gave in 1982 an exact classification of stratified bundles, in connection with compact
transformation groups (Section 11, especially Theorem 11.4 of {cite}`Evans1982`; Theorem 11.4
and the discussion on p. 61 of {cite}`Evans1982`). Müller established in 1990 a duality between
the algebras with bounded dimensions and certain bundles over semigroups of representations,
described the embeddings of finite-dimensional algebras by multiplicity matrices and defects
(II.2.1–II.2.3, pp. 44–47 of {cite}`Muller1990`), classified bundles with varying
finite-dimensional fibres (II.2 of {cite}`Muller1990`), and asked for an extension of the
duality to unbounded finite dimensions (III.3, pp. 81–82 of {cite}`Muller1990`).

Phillips introduced the recursive subhomogeneous algebras in an article of 2007 (Definition 1.1
of {cite}`Phillips2007`). In a longer arXiv version of 2013 of a later article, Niemiec defined
the shrinking algebras (Definition 6.1 of {cite}`Niemiec2013`) and described them by towers of
representation spaces; the theorem covers the algebra of {prf:ref}`ex-rcl-unbounded` (Theorem
6.5 of {cite}`Niemiec2013`). The article, published in 2021, describes the algebras with bounded
dimensions, with or without unit, and their homomorphisms, by proper pointed towers (Theorems
1.1 and 1.2 of {cite}`Niemiec2021`). Lazar described in 2008 the algebras with Hausdorff
spectrum and finite-dimensional irreducible representations of unbounded dimension by sections
of Banach bundles (Theorem 3.1 and Proposition 3.4 of {cite}`Lazar2008`), and computed
multiplicities along nets (Theorem 4.3 and Corollary 4.4, pp. 428–429 of {cite}`Lazar2008`).
That upper multiplicity one is equivalent to Fell's condition was proved by Archbold (Theorem
4.6, p. 134 of {cite}`Archbold1994`). The classification of AF algebras to which
{prf:ref}`rem-rcl-preliminary-spaces-and-their-filtration` refers is due to Elliott (Sections
2–3 and Theorems 4.3, 5.1, and 5.5 of {cite}`Elliott1976`).

The results of this page are due to LogicArtificialis, in a preprint posted on Zenodo in
October 2026 {cite:p}`LupiniRecursive2026`, which the text follows. It has not been refereed.
{prf:ref}`thm-rcl-cover-gluing`, {prf:ref}`thm-rcl-recursive`, and
{prf:ref}`thm-rcl-complete-cech` are its three main theorems, there called Theorems A, B, and C,
and the question in {prf:ref}`rem-la-rcl-comparisons` is Problem 11.1 of
{cite}`LupiniRecursive2026`. The weighted spaces, their stratification, and the ranks come from
another preprint of LogicArtificialis (Definition 2.1 of {cite}`LupiniPreliminary2026`;
Definition 4.1 of {cite}`LupiniPreliminary2026`), and from a third with Codenotti and Milizia,
where a single weight is used (Definition 3.4 of {cite}`CodenottiLupiniMilizia2026`). The
conventions on the ranks are those of Sections 3.1–3.3 of {cite}`CodenottiLupiniMilizia2026`.
For the stratification see Section 3.1 of {cite}`CodenottiLupiniMilizia2026`, for the Pedersen
rank (Sections 3.1 and 3.2 of {cite}`CodenottiLupiniMilizia2026`), for the bounds of
{prf:ref}`prop-rcl-rank-from-filtration` (Section 3.1 and Lemma 3.6 of
{cite}`CodenottiLupiniMilizia2026`), and for the Fell rank (Section 3.3 of
{cite}`CodenottiLupiniMilizia2026`; Lemmas 3.7, 3.9, 3.17, and 3.18, Corollary 3.21, and
Proposition 5.1 of {cite}`CodenottiLupiniMilizia2026`). These preprints have not been refereed
either. The hyperspace in the proof of {prf:ref}`lem-rcl-weight-basic` is that of Fell (Theorem
1, p. 473 of {cite}`Fell1962`; Remark (III), p. 474, and Lemma 2, pp. 474–475 of
{cite}`Fell1962`). That sober spaces are the spaces whose closed subspaces are Baire is from a
note of Hofmann (Proposition 1.8 and Corollary 1.9 of {cite}`Hofmann1980`), as is the statement
on prime ideals (Corollary 1.10 of {cite}`Hofmann1980`); the theorem behind
{prf:ref}`prop-rcl-canonical-filtration` is attributed there to Isbell (Theorem F (Isbell), p.
267 of {cite}`Hofmann1980`). For the other facts on spectra, multipliers, and hereditary
subalgebras see Proposition II.6.5.6 and Corollary II.6.5.7 of {cite}`Blackadar2006`, Theorem
II.7.3.9 of {cite}`Blackadar2006`, and Section II.7.6, especially II.7.6.13 of
{cite}`Blackadar2006`. The formalism of ideals and subquotients is that of Meyer and Nest for
algebras over a topological space (Lemma 2.15 of {cite}`MeyerNest2009`).

The voltages of {prf:ref}`def-rcl-voltage` are due to Di Liberti and Lupini, in a preprint that
has not been refereed (Definitions 2.1 and 2.3 of {cite}`DiLibertiLupini2026`), where
multipliers are among the examples (Section 7.2, Proposition 7.1, and Theorem 3.14(1) of
{cite}`DiLibertiLupini2026`). The extension of nondegenerate homomorphisms to the multipliers is
a case of a statement on Hilbert modules (Proposition 2.1, pp. 15–16 of {cite}`Lance1995`;
Proposition 2.5, pp. 18–19 of {cite}`Lance1995`). For ideals of a given algebra, Ara and Mathieu
proved in 2010 that the multipliers of a sum are the pullback of the multipliers, also for
bounded families, with the mixed identity in Lemma 3.3 (Proposition 3.4 and Remark 3.5 of
{cite}`AraMathieu2010`). They attribute to Somerset the example with sequences in $M_2$ (Remark
6.8, p. 33 of {cite}`AraMathieu2010`). Pushouts along an ideal were studied in 1999, by Pedersen
(Theorem 5.3 and Example 5.4, pp. 278–280 of {cite}`Pedersen1999`) and by Eilers, Loring, and
Pedersen (Section 2.1, Proposition 4.2, and Corollary 4.3, pp. 79–80, 88–90 of
{cite}`EilersLoringPedersen1999`), for a nondegenerate map; the second article also describes
arbitrary homomorphisms into a fixed algebra by the idealizer of the image, in Theorem 2.4.

The terms of descent are those of Giraud's book. Isomorphisms form sheaves in a prestack
(II.1.2.3(i), p. 68 of {cite}`Giraud1971`), the associated stack is constructed in II.1.4.1(ii),
II.1.4.5, and II.2.1.3–II.2.1.3.2, pp. 72–77 of {cite}`Giraud1971` and II.2.2.3–II.2.2.5, pp.
79–81 of {cite}`Giraud1971`, and the objects locally isomorphic to a given one are classified by
torsors (III.2.5.1–III.2.5.2, pp. 151–152 of {cite}`Giraud1971`); for torsors and cocycles see
III.2.3.1.1, pp. 140–141 of {cite}`Giraud1971`, III.2.4.2, p. 148 of {cite}`Giraud1971`, and
III.3.6.3–III.3.6.5, pp. 172–174 of {cite}`Giraud1971`. The Stacks Project has the same notions
(Tags 003S and 0049 of {cite}`StacksProject`; Tag 02ZI of {cite}`StacksProject`), with the
construction by covers (Tag 02ZN, in Section 02ZM of {cite}`StacksProject`; Tags 02ZC, 02ZM, and
02ZO of {cite}`StacksProject`). The homogeneous case and the triviality of bundles over collars
follow Husemoller (Chapter 5, Definition 2.6 and Theorems 2.7 and 3.2; Chapter 4, Definition
10.5 and Theorems 12.2 and 12.4 of {cite}`Husemoller1994`; Chapter 4, p. 50 and Corollary 10.3,
p. 53 of {cite}`Husemoller1994`). The comparison with limits of Banach bundles is with theorems
of Galanis and Vassiliou of 2004 (pp. 24–29 of {cite}`GalanisVassiliou2004`). Polish covers are
taken from two articles of Bergfalk, Lupini, and Panagiotopoulos (Section 1.1 of
{cite}`BergfalkLupiniPanagiotopoulos2024a`; Definition 2.11 of
{cite}`BergfalkLupiniPanagiotopoulos2024b`), the second of which treats Čech cohomology
(Proposition 2.7, Definition 2.11, Theorem 2.12, and Corollary 5.8 of
{cite}`BergfalkLupiniPanagiotopoulos2024b`).

For the multipliers of a homogeneous algebra as bounded sections the text uses results of
Magajna of 2009 (Lemma 3.2, Remark 3.3, and Lemma 3.4 of {cite}`Magajna2009`). Two arXiv
preprints of Chirvasitu of 2026, which have not been refereed, characterise bundles of finite
type by embeddings and by extension to compactifications (Theorems 2.4–2.5 of
{cite}`ChirvasituObstructed2026`; Theorem 0.1 of {cite}`ChirvasituCompactifications2026`), and
McConnell gave a Stone–Čech theorem for algebras over a space (Introduction of
{cite}`McConnell2018`). The extension of sections from a closed set is a case of a theorem in
the book of Fell and Doran, for bundles as defined in Vol. I, p. 136 of {cite}`FellDoran1988`
(Vol. I, Theorem II.14.8, pp. 140–141 of {cite}`FellDoran1988`). The algebras in
{prf:ref}`ex-rcl-nccw-computation` are cases of the noncommutative CW complexes (Section 11.2 of
{cite}`Pedersen1999`) and of the recursive algebras of Phillips (Example 1.5 of
{cite}`Phillips2007`). Dupré and Glazebrook studied orbits of this kind in Banach algebras
(Theorem 6.1 of {cite}`DupreGlazebrook2001`), with a statement on smooth lifts (Corollary 8.1 of
{cite}`DupreGlazebrook2001`), and with Previato the connections and their curvature (Sections
4–8 of {cite}`DupreGlazebrookPreviato2010`). The categorical models mentioned at the end are
those of Zito (Section 2, especially Proposition 2.32 of {cite}`Zito2007`) and Vasselli
(Theorems 7.2 and 7.6 of {cite}`Vasselli2009`; Theorems 5.6–5.7 and Section 6 of
{cite}`Vasselli2015`).

The algebra generated by two projections was treated by Pedersen in the 1960s, as an example
(Example after Theorem 1.4, pp. 134–135 of {cite}`Pedersen1966`) and with a description by
functions into matrices (Section 3, pp. 71–73 of {cite}`Pedersen1968`). Raeburn and Sinclair,
who credit the description to Pedersen, identified it with the C*-algebra of the infinite
dihedral group (Proposition 1.1, Theorem 1.3, and its proof, pp. 279–280 of
{cite}`RaeburnSinclair1989`). For groups with an open normal abelian subgroup of finite index,
Raeburn described in 1982 the convergence in the dual (Proposition 1, pp. 631–633 of
{cite}`Raeburn1982`), and gave the examples of the bundle on the torus (Proposition 7 and the
following Remark, pp. 635–637 of {cite}`Raeburn1982`) and of the triangle (Proposition 8, pp.
637–643 of {cite}`Raeburn1982`). The ranks of the infinite dihedral group, of $SU(2)$, and of
their products with compact groups were computed in the preprint with Codenotti and Milizia
(Sections 3 and 6.2 of {cite}`CodenottiLupiniMilizia2026`; Section 6.2 of
{cite}`CodenottiLupiniMilizia2026`), which also has the calculation for finite actions (Lemmas
6.5 and 6.7 of {cite}`CodenottiLupiniMilizia2026`).
