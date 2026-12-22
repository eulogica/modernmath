(sec-ideal-schauder-bases)=
# Ideal Schauder bases

Replacing the norm convergence of the partial sums of a basis expansion by convergence along an
ideal on $\mathbb{N}$ gives a more flexible kind of coordinate system. A biorthogonal system
$\widehat{a}=(a_n,a_n^*)$, whose coordinate functionals need not be continuous, is an
$\mathcal{I}$-Schauder basis if every vector $x$ is the $\mathcal{I}$-limit of its partial sums
$S_nx=\sum_{j\leq n}a_j^*(x)a_j$ and these coefficients are unique, and it is an ideal Schauder
basis if this holds for a proper ideal ({prf:ref}`def-ideal-schauder-basis`). The error
sets $\{n:\|x-S_nx\|\geq\varepsilon\}$ generate the critical ideal
$\mathcal{CR}(X,\widehat{a})$, which is the smallest ideal along which an ideal Schauder basis is
a basis ({prf:ref}`lem-continuous-coordinates`). With continuous coordinates the
critical ideal is $\boldsymbol{\Sigma}^0_4$, and the critical ideal of an ideal Schauder basis is
analytic only when the coordinates are continuous (Corollaries {prf:ref}`cor-critical-ideal-sigma-four` and {prf:ref}`cor-analytic-critical-borel`);
in reflexive spaces, in suitable dual spaces and, for the bases assembled from bases of the
summands, in $\ell^p$-sums of finite-dimensional spaces it is $\boldsymbol{\Sigma}^0_2$ ({prf:ref}`thm-reflexive-critical-fsigma` and
{prf:ref}`cor-sum-compact`). Every member of the critical ideal is covered, up to a finite
set, by the error sets of finitely many vectors, and the covering widths, the numbers of vectors
needed, decide the P-property: the critical ideal is a P-ideal exactly when they are bounded
({prf:ref}`thm-global-width-criterion`). For bases assembled from finite-dimensional blocks
the widths are computed by finite-dimensional covering costs
({prf:ref}`prop-block-witness-criterion`). The results headed Lupini are from the preprint {cite}`LupiniCriticalIdeals2026` of Lupini, posted on Zenodo, which has not been refereed.

In this entry $\mathbb{N}=\{1,2,\dots\}$, as in {cite}`LupiniCriticalIdeals2026`. Ideals on
$\mathbb{N}$, P-ideals, tall ideals, the relation $\subseteq^*$ and the topology of
$\mathcal{P}(\mathbb{N})=2^{\mathbb{N}}$ are as in {prf:ref}`def-ideal-countable-set`, which
applies to every countably infinite set, and $\mathrm{Fin}$ is the ideal of finite subsets of
$\mathbb{N}$ ({prf:ref}`def-fin-ideals`). We write $[1,N]=\{1,\dots,N\}$ and
$[N,\infty)=\{n\in\mathbb{N}:n\geq N\}$. Banach spaces are real or complex, with scalar field
$\mathbb{F}$, $X^*$ is the dual of $X$, and operators are bounded linear maps.

This entry contains:

- [](#sec-isb-critical-ideals): ideal convergence, biorthogonal systems, error
  ideals and covering widths, ideal Schauder bases, critical and compatible ideals, and the
  analyticity of critical ideals for continuous coordinates;
- [](#sec-isb-borel-bounds): the $\boldsymbol{\Sigma}^0_4$ bound, automatic
  continuity for analytic ideals, bounded partial sums, and compact witnesses giving the
  $\boldsymbol{\Sigma}^0_2$ bound;
- [](#sec-isb-covering-widths): the global width criterion for the P-property and
  the Baire category of the width levels;
- [](#sec-isb-block-bases): finite-dimensional decompositions, $\ell^p$-sums and
  $c_0$-sums of finite-dimensional spaces, block bases, local covering costs and the calculus of
  covering widths;
- [](#sec-isb-weaker-hypotheses): coordinatewise expansions, Markushevich bases, and
  error ideals of operators that are not partial sums of a basis.

(sec-isb-critical-ideals)=
## Ideal bases and critical ideals

:::{prf:definition} Ideal convergence
:label: def-ideal-convergence

Let $\mathcal{I}$ be an ideal on $\mathbb{N}$. A sequence $(x_n)$ in a metric space $(Z,d)$
*$\mathcal{I}$-converges* to $x\in Z$, and $x$ is an *$\mathcal{I}$-limit* of
$(x_n)$, if $\{n\in\mathbb{N}:d(x_n,x)\geq\varepsilon\}\in\mathcal{I}$ for every
$\varepsilon>0$. For $\mathcal{I}=\mathrm{Fin}$ this is ordinary convergence
(Section 1.3 of {cite}`KwelaSwaczyna2025`; Section 1.1 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:definition} Biorthogonal systems
:label: def-biorthogonal-system

Let $X$ be a Banach space. A *biorthogonal system* in $X$ is a sequence
$\widehat{a}=(a_n,a_n^*)_{n\geq1}$ of vectors $a_n\in X$ and linear functionals
$a_n^*\colon X\to\mathbb{F}$, not necessarily continuous, with $a_n^*(a_m)=\delta_{nm}$. Its
*partial sums* and *remainders* are the linear maps
$S_nx=\sum_{j\leq n}a_j^*(x)a_j$ and $R_n=I-S_n$, and its *error sets* are
$D(x,\varepsilon)=\{n:\|R_nx\|\geq\varepsilon\}$ for $x\in X$ and $\varepsilon>0$. It has
*continuous coordinates* if $a_n^*\in X^*$ for every $n$; then every $S_n$ and every
$R_n$ is bounded (Section 2.1 of {cite}`KwelaSwaczyna2025`;
Section 1.1 and Definition 2.1 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:definition} Error ideals and covering widths
:label: def-error-ideal

Let $X$ and $Y$ be Banach spaces and $R_n\colon X\to Y$ ($n\geq1$) linear maps. The
*error sets* of $(R_n)$ are $D_R(x,\varepsilon)=\{n:\|R_nx\|\geq\varepsilon\}$ for $x\in X$
and $\varepsilon>0$, and the *error ideal* $\mathcal{E}(R)$ is the ideal generated by
$\mathrm{Fin}$ and the error sets: it consists of the sets $A\subseteq\mathbb{N}$ with
$A\subseteq F\cup D_R(x_1,\varepsilon_1)\cup\dots\cup D_R(x_k,\varepsilon_k)$ for a finite set
$F$, some $k\geq0$, vectors $x_i$ and numbers $\varepsilon_i>0$. The sequence $(R_n)$ is
*eventually null on a dense subspace* if there is a dense linear subspace $D\subseteq X$
such that for every $d\in D$ one has $R_nd=0$ for all sufficiently large $n$. Vectors
$x_1,\dots,x_m\in X$ *cover* a set $A\subseteq\mathbb{N}$ if
$A\subseteq^*\{n:\max_{i\leq m}\|R_nx_i\|\geq1\}$. For $m\geq1$ the *global covering width
level* $\mathcal{G}_m(R)$ is the family of sets covered by some $m$ vectors, and the
*minimum covering width* of $(R_n)$ is the least $m$ with $\mathcal{G}_m(R)=\mathcal{E}(R)$,
or $\infty$ if there is none. For a biorthogonal system $\widehat{a}$ these notions refer to its
remainders, and we write $\mathcal{G}_m(\widehat{a})$ for the levels
(Section 1.2, Theorem 2.2, Definition 3.1 and Theorem 3.3 of {cite}`LupiniCriticalIdeals2026`); the
minimum covering width of a block basis is Definition 3.9 of {cite}`LupiniCriticalIdeals2026`.
:::

:::{prf:definition} Ideal Schauder bases, critical and compatible ideals
:label: def-ideal-schauder-basis

Let $\widehat{a}$ be a biorthogonal system in a Banach space $X$ and $\mathcal{I}$ a proper ideal
on $\mathbb{N}$. Then $\widehat{a}$ is an *$\mathcal{I}$-Schauder basis* of $X$ if for
every $x\in X$ the partial sums $S_nx$ $\mathcal{I}$-converge to $x$ and the coefficients are
unique: whenever scalars $\beta_j$ are such that $\sum_{j\leq n}\beta_ja_j$ $\mathcal{I}$-converges to
$x$, one has $\beta_j=a_j^*(x)$ for every $j$. It is an *ideal Schauder basis* if it is an
$\mathcal{I}$-Schauder basis for some proper ideal $\mathcal{I}$, and an ideal $\mathcal{I}$ is
*compatible* with $\widehat{a}$ if $\widehat{a}$ is an $\mathcal{I}$-Schauder basis. The
*critical ideal* $\mathcal{CR}(X,\widehat{a})$ is the error ideal of the remainders of
$\widehat{a}$ if $\widehat{a}$ is an ideal Schauder basis, and $\mathcal{P}(\mathbb{N})$
otherwise (Section 1.1 and Definition 2.1 of {cite}`LupiniCriticalIdeals2026`). In
Section 2.1 of {cite}`KwelaSwaczyna2025` an $\mathcal{I}$-Schauder basis is defined by the
convergence condition alone, and the critical ideal is introduced in
Section 2.2 of {cite}`KwelaSwaczyna2025`; compatible filters are defined in
Definition 1.15 of {cite}`AvilesRosendalTaylorTradacete2026`.
:::

:::{prf:lemma} Ideal limits
:label: lem-ideal-limits

Let $\mathcal{I}$ be a proper ideal on $\mathbb{N}$, and let $(y_n)$ be a sequence in a normed
space $Y$ that $\mathcal{I}$-converges to $y$.

1. If $V\subseteq Y$ is closed and $y_n\in V$ for every $n$, then $y\in V$.
2. If $f\in Y^*$, $c\in\mathbb{F}$ and $f(y_n)=c$ for all sufficiently large $n$, then
   $f(y)=c$.
:::

:::{prf:proof}
A cofinite set does not belong to $\mathcal{I}$, since its union with a finite set is
$\mathbb{N}$. (1) If $y\notin V$, then $\delta=\inf\{\|v-y\|:v\in V\}>0$ and
$\{n:\|y_n-y\|\geq\delta\}=\mathbb{N}$. (2) If $f(y)\neq c$, then $f\neq0$; put
$\delta=|c-f(y)|/\|f\|$. For all large $n$, $\|y_n-y\|\geq|f(y_n)-f(y)|/\|f\|=\delta$, so
$\{n:\|y_n-y\|\geq\delta\}$ is cofinite. Both contradict $\mathcal{I}$-convergence.
:::

:::{prf:lemma}
:label: lem-continuous-coordinates

Let $\widehat{a}$ be a biorthogonal system in a Banach space $X$, and let $\mathcal{E}$ be the
error ideal of its remainders.

1. Every ideal compatible with $\widehat{a}$ contains $\mathcal{E}$. If $\widehat{a}$ is an
   ideal Schauder basis, then $\mathcal{CR}(X,\widehat{a})=\mathcal{E}$ is proper and compatible
   with $\widehat{a}$, so it is the smallest ideal compatible with $\widehat{a}$.
2. If $\widehat{a}$ is an ideal Schauder basis, then the linear span of $\{a_n\}$ is dense
   in $X$, and $X$ is separable.
3. Suppose that $\widehat{a}$ has continuous coordinates. If $\mathcal{I}$ is a proper ideal
   and $\sum_{j\leq n}\beta_ja_j$ $\mathcal{I}$-converges to $x$, then $\beta_j=a_j^*(x)$ for
   every $j$. Consequently the ideals compatible with $\widehat{a}$ are exactly the proper ideals
   containing $\mathcal{E}$, and $\widehat{a}$ is an ideal Schauder basis if and only if
   $\mathcal{E}$ is proper. In this case the remainders are operators eventually null on the dense
   subspace $\operatorname{span}\{a_j\}$.

See Section 2 and proof of Corollary 2.5 of {cite}`LupiniCriticalIdeals2026`. For ideal Schauder
bases with continuous coordinates, the uniqueness in (3) is also
Proposition 2.2 of {cite}`KwelaSwaczyna2025`.
:::

:::{prf:proof}
(1) If $\widehat{a}$ is an $\mathcal{I}$-Schauder basis, every error set $D(x,\varepsilon)$ lies
in $\mathcal{I}$ because $S_nx$ $\mathcal{I}$-converges to $x$, and $\mathrm{Fin}\subseteq\mathcal{I}$;
so $\mathcal{E}\subseteq\mathcal{I}$. If moreover $\mathcal{I}$ is proper, so is $\mathcal{E}$,
and $\mathcal{CR}(X,\widehat{a})=\mathcal{E}$. The partial sums $S_nx$ $\mathcal{E}$-converge to
$x$ by the definition of $\mathcal{E}$, and a sequence that $\mathcal{E}$-converges to $x$ also
$\mathcal{I}$-converges to $x$; so uniqueness of coefficients along $\mathcal{I}$ gives it along
$\mathcal{E}$.

(2) Let $\mathcal{I}$ be a proper compatible ideal and $V$ the closed linear span of the $a_n$.
Every $S_nx$ lies in $V$, so $x\in V$ by {prf:ref}`lem-ideal-limits`(1). The combinations of
the $a_n$ with coefficients in $\mathbb{Q}$ or $\mathbb{Q}+i\mathbb{Q}$ form a countable dense set.

(3) For $n\geq j$, $a_j^*(\sum_{i\leq n}\beta_ia_i)=\beta_j$, so $a_j^*(x)=\beta_j$ by
{prf:ref}`lem-ideal-limits`(2). If $\mathcal{I}$ is a proper ideal containing $\mathcal{E}$,
then $S_nx$ $\mathcal{I}$-converges to $x$, and uniqueness holds by what was just proved; so
$\mathcal{I}$ is compatible. With (1) this describes the compatible ideals, and shows that
$\mathcal{E}$ is compatible, hence $\widehat{a}$ an ideal Schauder basis, when $\mathcal{E}$ is
proper; the converse is (1). The maps $S_n$ are bounded since the coordinates are continuous,
and $R_na_j=a_j-\sum_{i\leq n}a_i^*(a_j)a_i=0$ for $n\geq j$; the span of the $a_j$ is dense
by (2).
:::

:::{prf:lemma}
:label: lem-critical-ideal-isomorphism

Let $\widehat{a}$ be a biorthogonal system in a Banach space $X$ and $T\colon X\to Z$ an
isomorphism onto a Banach space $Z$. Then $T\widehat{a}=(Ta_n,a_n^*\circ T^{-1})$ is a
biorthogonal system in $Z$, it has continuous coordinates if and only if $\widehat{a}$ has, it is
an ideal Schauder basis if and only if $\widehat{a}$ is, and
$\mathcal{CR}(Z,T\widehat{a})=\mathcal{CR}(X,\widehat{a})$. In particular the critical ideal does
not change when the norm of $X$ is replaced by an equivalent norm
(proof of Corollary 2.7 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
Biorthogonality is clear, and $a_n^*\circ T^{-1}$ is bounded exactly when $a_n^*$ is. The
partial sums and remainders of $T\widehat{a}$ are $TS_nT^{-1}$ and $TR_nT^{-1}$. Since
$\|R_nx\|/\|T^{-1}\|\leq\|TR_nx\|\leq\|T\|\|R_nx\|$, the error set of $T\widehat{a}$ for $Tx$ and
$\varepsilon$ lies in $D(x,\varepsilon/\|T\|)$, and $D(x,\varepsilon)$ lies in the error set of
$T\widehat{a}$ for $Tx$ and $\varepsilon/\|T^{-1}\|$; so the two error ideals coincide. In the
same way a sequence $(y_n)$ $\mathcal{I}$-converges to $y$ in $X$ if and only if $(Ty_n)$
$\mathcal{I}$-converges to $Ty$, and $T(\sum_{j\leq n}\beta_ja_j)=\sum_{j\leq n}\beta_jTa_j$; so
$\widehat{a}$ is an $\mathcal{I}$-Schauder basis if and only if $T\widehat{a}$ is. Hence the
critical ideals agree. An equivalent norm makes the identity of $X$ an isomorphism.
:::

:::{prf:lemma}
:label: lem-global-width-levels

Let $X$ and $Y$ be Banach spaces, $R_n\colon X\to Y$ linear maps, $\mathcal{E}=\mathcal{E}(R)$
and $\mathcal{G}_m=\mathcal{G}_m(R)$.

1. $\mathrm{Fin}\subseteq\mathcal{G}_1\subseteq\mathcal{G}_2\subseteq\cdots$, and every
   $\mathcal{G}_m$ is closed under subsets and invariant under finite changes: if
   $A\in\mathcal{G}_m$ and the symmetric difference of $A$ and $B$ is finite, then
   $B\in\mathcal{G}_m$.
2. $\mathcal{G}_{m+l}=\{A\cup B:A\in\mathcal{G}_m,\ B\in\mathcal{G}_l\}$ for $m,l\geq1$.
3. $\mathcal{E}=\bigcup_{m\geq1}\mathcal{G}_m$.
4. If $\mathcal{G}_m=\mathcal{G}_{m+1}$ for some $m$, then $\mathcal{G}_m=\mathcal{E}$.

For ideal Schauder bases with continuous coordinates, (1) and (3) are
Section 1.2 and Definition 3.1 of {cite}`LupiniCriticalIdeals2026`; for block bases, (2) and (4) are
Proposition 3.10 of {cite}`LupiniCriticalIdeals2026`, whose argument is the one given here.
:::

:::{prf:proof}
(1) A finite set is covered by the zero vector; adding zero vectors to a family of witnesses
shows that the levels increase; and if $A\subseteq^*G$, then every subset of $A$, and every set
differing from $A$ by a finite set, is almost contained in $G$.

(2) Joining witnesses $x_1,\dots,x_m$ for $A$ and $x_1',\dots,x_l'$ for $B$ gives witnesses for
$A\cup B$. Conversely, let $x_1,\dots,x_{m+l}$ cover $C$. Put
$A=\{n\in C:\max_{i\leq m}\|R_nx_i\|\geq1\}$ and $B=C\setminus A$. Then $x_1,\dots,x_m$ cover $A$
and $x_{m+1},\dots,x_{m+l}$ cover $B$.

(3) By linearity $\|R_n(x/\varepsilon)\|\geq1$ if and only if $\|R_nx\|\geq\varepsilon$, so
$A\subseteq F\cup\bigcup_{i\leq m}D_R(x_i,\varepsilon_i)$ for a finite set $F$ exactly when the
vectors $x_i/\varepsilon_i$ cover $A$; members of $\mathcal{E}$ described with no error set are
finite.

(4) By (2) and induction on $r$,
$\mathcal{G}_{m+r+1}=\{A\cup B:A\in\mathcal{G}_{m+r},\ B\in\mathcal{G}_1\}
=\{A\cup B:A\in\mathcal{G}_m,\ B\in\mathcal{G}_1\}=\mathcal{G}_{m+1}=\mathcal{G}_m$ for every
$r\geq0$. By (1) and (3), $\mathcal{E}=\mathcal{G}_m$.
:::

:::{prf:lemma}
:label: lem-critical-ideal-analytic

Let $X$ be a separable Banach space, $Y$ a Banach space and $R_n\colon X\to Y$ operators. Then
every level $\mathcal{G}_m(R)$ and the error ideal $\mathcal{E}(R)$ are analytic subsets of
$2^{\mathbb{N}}$. In particular the critical ideal of an ideal Schauder basis with continuous
coordinates is analytic. For filter bases with continuous coordinates the corresponding filter is
shown to be analytic in proof of Theorem B of {cite}`DeRancourtKaniaSwaczyna2023`; for biorthogonal
systems with continuous coordinates the analyticity of the critical ideal is
Section 2 of {cite}`LupiniCriticalIdeals2026`, and that of the levels
(Remark 3.2 of {cite}`LupiniCriticalIdeals2026`); compare
Theorem 1.18 of {cite}`AvilesRosendalTaylorTradacete2026`. The argument applies to operators as
written.
:::

:::{prf:proof}
The space $X^m$ with the norm $\max_i\|x_i\|$ is a separable Banach space
({prf:ref}`prop-direct-sums-banach`), hence Polish ({prf:ref}`rem-separable-polish`),
and $2^{\mathbb{N}}$ is compact metrizable ({prf:ref}`def-ideal-countable-set`), hence Polish.
For a finite set $F\subseteq\mathbb{N}$ the set

$$
\Gamma_{m,F}=\bigcap_{n\notin F}\Bigl(\{(A,x):n\notin A\}\cup
\{(A,x):\max_{i\leq m}\|R_nx_i\|\geq1\}\Bigr)\subseteq2^{\mathbb{N}}\times X^m
$$

is closed, because each $R_n$ is continuous. Its projection to $2^{\mathbb{N}}$ is analytic by
{prf:ref}`prop-analytic-projections`, and $\mathcal{G}_m(R)$ is the union of these
projections over the countably many finite sets $F$, so it is analytic by
{prf:ref}`prop-analytic-closure`. So is $\mathcal{E}(R)=\bigcup_m\mathcal{G}_m(R)$
({prf:ref}`lem-global-width-levels`(3)). For an ideal Schauder basis with continuous coordinates,
$X$ is separable, the remainders are operators and the critical ideal is the error ideal of the
remainders ({prf:ref}`lem-continuous-coordinates`).
:::

(sec-isb-borel-bounds)=
## Borel bounds

:::{prf:lemma}
:label: lem-tail-costs

Let $X$ and $Y$ be Banach spaces and $R_n\colon X\to Y$ operators eventually null on a dense
subspace $D$. For $m\geq1$ and a finite set $E\subseteq\mathbb{N}$ put

$$
c_m(E)=\inf\Bigl\{\max_{i\leq m}\|x_i\|:x_1,\dots,x_m\in X,\ \max_{i\leq m}\|R_nx_i\|\geq1
\text{ for every }n\in E\Bigr\},
$$

with $\inf\varnothing=\infty$, and for $A\subseteq\mathbb{N}$ and $N\in\mathbb{N}$ put
$u_m(A,N)=\sup\{c_m(E):E\subseteq A\cap[N,\infty)\text{ finite}\}$.

1. $u_m(A,N)$ is nonincreasing in $N$, and for fixed $m$, $N$ and $t\geq0$ the family
   $\{A:u_m(A,N)\leq t\}$ is closed in $2^{\mathbb{N}}$.
2. If $A\in\mathcal{G}_m(R)$, then $\lim_Nu_m(A,N)=0$.
3. If $B_1,B_2,\dots\subseteq\mathbb{N}$ satisfy $\lim_Nu_m(B_j,N)=0$ for every $j$, then there
   are $N_1<N_2<\cdots$ in $\mathbb{N}$ such that
   $\bigcup_j(B_j\cap[N_j,N_{j+1}))\in\mathcal{G}_{2m}(R)$.
4. $\mathcal{G}_m(R)\subseteq\{A:\lim_Nu_m(A,N)=0\}\subseteq\mathcal{G}_{2m}(R)$; hence
   $A\in\mathcal{E}(R)$ if and only if $\lim_Nu_m(A,N)=0$ for some $m$.

The argument is that of proofs of Theorems 2.2 and 3.3 of {cite}`LupiniCriticalIdeals2026`.
:::

:::{prf:proof}
(1) The supremum is over fewer sets as $N$ grows. The family $\{A:u_m(A,N)\leq t\}$ is the
intersection of the clopen families $\{A:E\not\subseteq A\}$ over the finite sets
$E\subseteq[N,\infty)$ with $c_m(E)>t$.

(2) Let $x_1,\dots,x_m$ cover $A$, with $\max_i\|R_nx_i\|\geq1$ for $n\in A\setminus F$, $F$
finite. Given $\eta>0$ choose $d_i\in D$ with $\|x_i-d_i\|\leq\eta$, and $N_0$ larger than every
element of $F$ such that $R_nd_i=0$ for $n\geq N_0$ and all $i$. For $N\geq N_0$ and finite
$E\subseteq A\cap[N,\infty)$ the vectors $x_i-d_i$ are feasible for $c_m(E)$, since
$R_n(x_i-d_i)=R_nx_i$ for $n\geq N_0$; so $u_m(A,N)\leq\eta$.

(3) Write $u_j(N)=u_m(B_j,N)$ and $M(N)=\max(\{\|R_n\|:n<N\}\cup\{0\})$. We choose numbers
$N_j$ and $\delta_j>0$ and vectors $z_{i,j}\in D$ ($i\leq m$) in the order
$N_1,N_2,(z_{i,1})_i,N_3,(z_{i,2})_i,N_4,\dots$. Put $\delta_1=1/2$ and choose $N_1$ with
$u_1(N_1)\leq\delta_1/4$. For $j\geq2$ put $\delta_j=2^{-j}/(1+M(N_{j-1}))$, and choose
$N_j>N_{j-1}$ with $u_j(N_j)\leq\delta_j/4$ and with $R_nz_{i,k}=0$ for all $n\geq N_j$, $i\leq m$
and $k\leq j-2$; this is possible because $u_j$ is nonincreasing with limit $0$ and only finitely
many vectors of $D$ are involved. Once $N_{j+1}$ is chosen, the finite set
$E_j=B_j\cap[N_j,N_{j+1})$ has $c_m(E_j)\leq u_j(N_j)\leq\delta_j/4$, so there are $x_{i,j}$ with
$\|x_{i,j}\|<\delta_j/2$ and $\max_i\|R_nx_{i,j}\|\geq1$ for $n\in E_j$. Choose $z_{i,j}\in D$
with $\|z_{i,j}-x_{i,j}\|\leq\min\{\delta_j/2,1/(4+4M(N_{j+1}))\}$. Then $\|z_{i,j}\|\leq\delta_j$
and, since $n<N_{j+1}$ for $n\in E_j$, $\max_i\|R_nz_{i,j}\|\geq3/4$ for $n\in E_j$.

As $\delta_j\leq2^{-j}$, the series $y_i^0=\sum_{j\text{ even}}z_{i,j}$ and
$y_i^1=\sum_{j\text{ odd}}z_{i,j}$ converge. Let $n\in E_j$, let $i$ satisfy
$\|R_nz_{i,j}\|\geq3/4$, and let $\epsilon\in\{0,1\}$ be the parity of $j$. The terms $z_{i,k}$
of $y_i^\epsilon$ with $k\leq j-2$ satisfy $R_nz_{i,k}=0$, because $n\geq N_j$. Those with
$k\geq j+2$ satisfy $\|R_nz_{i,k}\|\leq M(N_{k-1})\delta_k\leq2^{-k}$, because
$n<N_{j+1}\leq N_{k-1}$. Hence
$\|R_ny_i^\epsilon\|\geq3/4-\sum_{k\geq j+2}2^{-k}\geq1/2$, and the $2m$ vectors $2y_i^\epsilon$
cover $\bigcup_jE_j$.

(4) The first inclusion is (2); the second follows from (3) with $B_j=A$ for all $j$, since then
$\bigcup_j(A\cap[N_j,N_{j+1}))=A\cap[N_1,\infty)$ and $\mathcal{G}_{2m}(R)$ is invariant under
finite changes ({prf:ref}`lem-global-width-levels`(1)). The last assertion follows by
{prf:ref}`lem-global-width-levels`(3).
:::

:::{prf:theorem} Lupini
:label: thm-error-ideal-sigma-four

Let $X$ and $Y$ be Banach spaces and $R_n\colon X\to Y$ operators eventually null on a dense
subspace. Then the error ideal $\mathcal{E}(R)$ is $\boldsymbol{\Sigma}^0_4$ in
$2^{\mathbb{N}}$ (Theorem 2.2 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
With the notation of {prf:ref}`lem-tail-costs`, parts (1) and (4) of that lemma give

$$
\mathcal{E}(R)=\bigcup_{m\geq1}\ \bigcap_{q\geq1}\ \bigcup_{N\geq1}\{A:u_m(A,N)\leq2^{-q}\},
$$

a countable union of countable intersections of countable unions of closed sets
({prf:ref}`prop-hierarchy-closure`).
:::

:::{prf:lemma} Lupini
:label: lem-proper-bidual-bounded

Let $X$ and $Y$ be Banach spaces and $R_n\colon X\to Y$ operators eventually null on a dense
subspace, with proper error ideal $\mathcal{E}(R)$. Then for all $w_1,\dots,w_s\in X^{**}$,

$$
\liminf_{n\to\infty}\max_{i\leq s}\|R_n^{**}w_i\|<\infty
$$

Lemma 2.3 of {cite}`LupiniCriticalIdeals2026`.
:::

:::{prf:proof}
Suppose the lower limit is infinite and put $M=\max_i\|w_i\|$, which is positive. Let
$\lambda>0$, and choose $N$ with $\max_i\|R_n^{**}w_i\|\geq\lambda$ for $n\geq N$. Let
$E\subseteq[N,\infty)$ be finite, and for $n\in E$ choose $i(n)$ with
$\|R_n^{**}w_{i(n)}\|\geq\lambda$. For each $i$ the set
$U_i=\{u\in X^{**}:\|R_n^{**}u\|>\lambda/2\text{ for every }n\in E\text{ with }i(n)=i\}$ is weak*
open, because $R_n^{**}$ is weak* continuous ({prf:ref}`prop-weak-continuity-operators`)
and closed balls of $Y^{**}$ are weak* closed ({prf:ref}`thm-mazur`); and $w_i\in U_i$. By
Goldstine's theorem ({prf:ref}`thm-goldstine`) there is $x_i\in X$ with $\|x_i\|\leq M$ and
$x_i\in U_i$, where $X\subseteq X^{**}$ as in {prf:ref}`def-bidual`. Since $R_n^{**}$
restricts to $R_n$ on $X$ ({prf:ref}`prop-adjoint-properties`) and $Y\subseteq Y^{**}$
isometrically, $\|R_nx_{i(n)}\|>\lambda/2$ for $n\in E$. The vectors $2x_i/\lambda$ show that
$c_s(E)\leq2M/\lambda$, in the notation of {prf:ref}`lem-tail-costs`. Hence
$u_s(\mathbb{N},N)\leq2M/\lambda$; as $\lambda$ is arbitrary and $u_s(\mathbb{N},\cdot)$ is
nonincreasing, $\lim_Nu_s(\mathbb{N},N)=0$, and {prf:ref}`lem-tail-costs`(4) gives
$\mathbb{N}\in\mathcal{E}(R)$, a contradiction.
:::

:::{prf:corollary} Lupini
:label: cor-critical-ideal-sigma-four

The critical ideal of an ideal Schauder basis with continuous coordinates of a Banach space is
$\boldsymbol{\Sigma}^0_4$; in particular it is not analytic without being Borel
(Corollary 2.4, first and third sentences of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
By {prf:ref}`lem-continuous-coordinates`(1) and (3) the critical ideal is the error ideal of the
remainders, which are operators eventually null on a dense subspace. Apply
{prf:ref}`thm-error-ideal-sigma-four`.
:::

:::{prf:theorem} de Rancourt–Kania–Swaczyna
:label: thm-analytic-ideal-continuity

Let $\mathcal{I}$ be a proper analytic ideal on $\mathbb{N}$. Then every $\mathcal{I}$-Schauder
basis of a Banach space has continuous coordinates. This is
Theorem A of {cite}`DeRancourtKaniaSwaczyna2023`, stated there for the filter
$\{\mathbb{N}\setminus A:A\in\mathcal{I}\}$, which is analytic as the image of $\mathcal{I}$
under the homeomorphism $A\mapsto\mathbb{N}\setminus A$ ({prf:ref}`prop-analytic-closure`),
and for which convergence along the filter is $\mathcal{I}$-convergence.
:::

:::{prf:corollary} Lupini
:label: cor-analytic-critical-borel

For an ideal Schauder basis of a Banach space the following are equivalent: its critical ideal
is analytic; its critical ideal is Borel; its critical ideal is $\boldsymbol{\Sigma}^0_4$; its
coordinates are continuous. Consequently no critical ideal is analytic without being Borel,
which answers (Question 11.4 of {cite}`KwelaSwaczyna2025`) in the negative
(Corollary 2.5 of {cite}`LupiniCriticalIdeals2026`). For real scalars, compare
Theorem 1.18 and Lemma 3.1 of {cite}`AvilesRosendalTaylorTradacete2026`, where continuity of the
coordinates is shown to be equivalent to analyticity of the smallest compatible filter.
:::

:::{prf:proof}
If the critical ideal is analytic, it is proper and compatible with the basis
({prf:ref}`lem-continuous-coordinates`(1)), so the coordinates are continuous by
{prf:ref}`thm-analytic-ideal-continuity`. Continuity gives $\boldsymbol{\Sigma}^0_4$ by
{prf:ref}`cor-critical-ideal-sigma-four`; $\boldsymbol{\Sigma}^0_4$ sets are Borel
({prf:ref}`prop-hierarchy-inclusions`), and Borel sets are analytic
({prf:ref}`prop-analytic-closure`). A system that is not an ideal Schauder basis has
critical ideal $\mathcal{P}(\mathbb{N})$, which is Borel.
:::

:::{prf:proposition} de Rancourt–Kania–Swaczyna; Lupini
:label: prop-bounded-partial-sums-classical

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space $X$
such that $\sup_n\|S_nx\|<\infty$ for every $x\in X$. Then $S_nx\to x$ for every $x$, the
critical ideal is $\mathrm{Fin}$, and $(a_n)$ is a Schauder basis of $X$ with biorthogonal
functionals $a_n^*$. That a filter basis with uniformly bounded basis projections is a Schauder
basis is observed in Section 4 of {cite}`DeRancourtKaniaSwaczyna2023`; this form is
Proposition 2.8 of {cite}`LupiniCriticalIdeals2026`.
:::

:::{prf:proof}
The $S_n$ are bounded, so $K=\sup_n\|S_n\|<\infty$ by the uniform boundedness principle
({prf:ref}`thm-uniform-boundedness`). Let $x\in X$ and $\varepsilon>0$. By
{prf:ref}`lem-continuous-coordinates`(2) there is $v$ in the span of the $a_j$ with
$\|x-v\|\leq\varepsilon$, and $S_nv=v$ for all large $n$; for those $n$,
$\|x-S_nx\|\leq\|x-v\|+\|S_n(v-x)\|\leq(1+K)\varepsilon$. So $S_nx\to x$, every error set is
finite, and the critical ideal, the error ideal of the remainders
({prf:ref}`lem-continuous-coordinates`(1)), is $\mathrm{Fin}$. The vectors $a_n$ are linearly
independent, so $X$ is infinite-dimensional, and $x=\sum_na_n^*(x)a_n$ with $a_n^*\in X^*$ and
$a_n^*(a_m)=\delta_{nm}$; if $x=\sum_n\beta_na_n$ converges in norm, applying $a_j^*$ gives
$\beta_j=a_j^*(x)$. So $(a_n)$ is a Schauder basis ({prf:ref}`def-schauder-basis`).
:::

:::{prf:lemma}
:label: lem-compact-witnesses

Let $X$ and $Y$ be Banach spaces and $R_n\colon X\to Y$ operators eventually null on a dense
subspace. Suppose that the closed unit ball $B_X$ carries a compact topology $\tau$, and that
there are maps $Q_n$ from $B_X$ to normed spaces $Z_n$, continuous from $\tau$ to the norm
topology, and constants $c,C>0$, such that for all $n$ and $x\in B_X$: if $\|Q_nx\|\geq1$, then
$\|R_nx\|\geq c$; and if $\|R_nx\|\geq C$, then $\|Q_nx\|\geq1$. For $m\geq1$ let
$\mathcal{K}_m$ be the family of sets $A\subseteq\mathbb{N}$ for which there are
$x_1,\dots,x_m\in B_X$ with $\max_i\|Q_nx_i\|\geq1$ for every $n\in A$.

1. Every $\mathcal{K}_m$ is compact, and

   $$
     \mathcal{E}(R)=\bigcup_{m\geq1}\ \bigcup_{F\subseteq\mathbb{N}\text{ finite}}
     \{A:A\setminus F\in\mathcal{K}_m\};
   $$

   in particular $\mathcal{E}(R)$ is $\boldsymbol{\Sigma}^0_2$.
2. Let $\widehat{a}$ be an ideal Schauder basis of $X$ with continuous coordinates, and
   suppose that $B_X$ carries a compact topology for which the restriction of every $a_n^*$ to
   $B_X$ is continuous. Then $\mathcal{CR}(X,\widehat{a})$ is $\boldsymbol{\Sigma}^0_2$.

The argument is that of proofs of Theorem 2.6 and
Proposition 15.5 of {cite}`LupiniCriticalIdeals2026`.
:::

:::{prf:proof}
(1) The set of $(A,x_1,\dots,x_m)\in2^{\mathbb{N}}\times B_X^m$ with $\max_i\|Q_nx_i\|\geq1$ for
every $n\in A$ is the intersection over $n$ of the closed sets
$\{n\notin A\}\cup\bigcup_{i\leq m}\{\|Q_nx_i\|\geq1\}$, hence closed in the product of the compact
space $2^{\mathbb{N}}$ ({prf:ref}`def-ideal-countable-set`) with $m$ copies of
$(B_X,\tau)$, which is compact by Tychonoff's theorem. Its projection $\mathcal{K}_m$ is compact,
hence closed in $2^{\mathbb{N}}$, and so is its preimage $\{A:A\setminus F\in\mathcal{K}_m\}$
under the continuous map $A\mapsto A\setminus F$. If $A\in\mathcal{K}_m$ with witnesses $x_i$,
then $A\subseteq\bigcup_iD_R(x_i,c)$; so the right side lies in $\mathcal{E}(R)$. Conversely
let $A\subseteq F\cup\bigcup_{i\leq m}D_R(x_i,\varepsilon_i)$ with $F$ finite. Choose $d_i$ in
the dense subspace $D$ with $\|Cx_i/\varepsilon_i-d_i\|\leq1$, and $N$ with $R_nd_i=0$ for
$n\geq N$. The vectors $z_i=Cx_i/\varepsilon_i-d_i$ lie in $B_X$, and for
$n\in A\setminus(F\cup[1,N))$ some $i$ has $\|R_nz_i\|=C\|R_nx_i\|/\varepsilon_i\geq C$, hence
$\|Q_nz_i\|\geq1$. So $A\setminus(F\cup[1,N))\in\mathcal{K}_m$. The union is countable, so
$\mathcal{E}(R)$ is $\boldsymbol{\Sigma}^0_2$ ({prf:ref}`prop-hierarchy-closure`).

(2) Let $\tau$ be such a topology. Each $S_n=\sum_{j\leq n}a_j^*(\cdot)a_j$ is continuous from
$(B_X,\tau)$ to $X$ with its norm. The remainders are operators eventually null on a dense
subspace ({prf:ref}`lem-continuous-coordinates`(3)), and (1) applies to them with
$Q_n=S_n/2$, $c=1$ and $C=3$: for $x\in B_X$, $\|S_nx\|\geq2$ gives
$\|R_nx\|\geq\|S_nx\|-\|x\|\geq1$, and $\|R_nx\|\geq3$ gives $\|S_nx\|\geq2$. The critical ideal
is the error ideal of the remainders ({prf:ref}`lem-continuous-coordinates`(1)).
:::

:::{prf:theorem} Lupini
:label: thm-reflexive-critical-fsigma

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space $X$,
and suppose that one of the following holds:

1. $X$ is reflexive;
2. $X=Y^*$ for a Banach space $Y$, and every $a_n^*$ is weak* continuous.

Then $\mathcal{CR}(X,\widehat{a})$ is $\boldsymbol{\Sigma}^0_2$, and hence
$\boldsymbol{\Sigma}^0_2$-complete
(Theorem 2.6 and the discussion after it of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
In case (1) the weak topology on $B_X$ is compact ({prf:ref}`thm-kakutani`) and every
$a_n^*\in X^*$ is weakly continuous ({prf:ref}`def-weak-topology`); in case (2) the weak*
topology on $B_X$ is compact ({prf:ref}`thm-banach-alaoglu`) and every $a_n^*$ is weak*
continuous by hypothesis. So {prf:ref}`lem-compact-witnesses`(2) shows that the critical ideal
is $\boldsymbol{\Sigma}^0_2$. It is proper ({prf:ref}`lem-continuous-coordinates`(1)), so it is
$\boldsymbol{\Sigma}^0_2$-complete by {prf:ref}`prop-proper-ideal-not-gdelta`.
:::

(sec-isb-covering-widths)=
## Covering widths and the P-property

:::{prf:theorem} Lupini
:label: thm-global-width-criterion

Let $X$ and $Y$ be Banach spaces, $R_n\colon X\to Y$ operators eventually null on a dense
subspace, and suppose that $\mathcal{I}=\mathcal{E}(R)$ is proper; write
$\mathcal{G}_m=\mathcal{G}_m(R)$.

1. $\mathcal{I}$ is a P-ideal if and only if $\mathcal{I}=\mathcal{G}_m$ for some $m$, that
   is, if and only if the minimum covering width of $(R_n)$ is finite.
2. More generally, for $H\subseteq\mathbb{N}$ with $H\notin\mathcal{I}$, the ideal
   $\mathcal{I}\upharpoonright H$ on $H$ is a P-ideal if and only if
   $\mathcal{I}\cap\mathcal{P}(H)\subseteq\mathcal{G}_m$ for some $m$.

See Theorem 3.3 of {cite}`LupiniCriticalIdeals2026`.
:::

:::{prf:proof}
Part (1) is part (2) for $H=\mathbb{N}$, by {prf:ref}`lem-global-width-levels`(1) and (3).
For (2), suppose first that $\mathcal{I}\upharpoonright H$ is a P-ideal and that for every $m$
there is $A_m\in\mathcal{I}\cap\mathcal{P}(H)$ outside $\mathcal{G}_m$. Let
$A\in\mathcal{I}\cap\mathcal{P}(H)$ satisfy $A_m\subseteq^*A$ for every $m$. By
{prf:ref}`lem-global-width-levels`(3), $A\in\mathcal{G}_M$ for some $M$, and then by
{prf:ref}`lem-global-width-levels`(1), $A_m\in\mathcal{G}_M\subseteq\mathcal{G}_m$ for $m\geq M$,
a contradiction.

Conversely, suppose $\mathcal{I}\cap\mathcal{P}(H)\subseteq\mathcal{G}_m$, and let $(A_l)$ be a
sequence in $\mathcal{I}\cap\mathcal{P}(H)$. The sets $B_j=A_1\cup\dots\cup A_j$ lie in
$\mathcal{I}\cap\mathcal{P}(H)$, hence in $\mathcal{G}_m$, so $\lim_Nu_m(B_j,N)=0$ for each $j$
({prf:ref}`lem-tail-costs`(2)). {prf:ref}`lem-tail-costs`(3) gives $N_1<N_2<\cdots$ with
$A=\bigcup_j(B_j\cap[N_j,N_{j+1}))\in\mathcal{G}_{2m}\subseteq\mathcal{I}$, and $A\subseteq H$.
For each $l$, every element of $A_l\cap[N_l,\infty)$ lies in some $[N_j,N_{j+1})$ with $j\geq l$,
hence in $B_j\cap[N_j,N_{j+1})\subseteq A$. So $A_l\subseteq^*A$ for every $l$.
:::

:::{prf:corollary} Lupini
:label: cor-critical-p-ideal-width

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space, with
critical ideal $\mathcal{C}$. Then $\mathcal{C}$ is a P-ideal if and only if
$\mathcal{C}=\mathcal{G}_m(\widehat{a})$ for some $m$, that is, if and only if the minimum
covering width of $\widehat{a}$ is finite; for $H\notin\mathcal{C}$, the ideal
$\mathcal{C}\upharpoonright H$ is a P-ideal if and only if
$\mathcal{C}\cap\mathcal{P}(H)\subseteq\mathcal{G}_m(\widehat{a})$ for some $m$
(Theorem C and Theorem 3.3 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
By {prf:ref}`lem-continuous-coordinates`(1) and (3), $\mathcal{C}$ is the proper error ideal of
the remainders, which are operators eventually null on a dense subspace. Apply
{prf:ref}`thm-global-width-criterion`.
:::

:::{prf:proposition} Lupini
:label: prop-width-levels-baire

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space, with
critical ideal $\mathcal{C}$, and write $\mathcal{G}_m=\mathcal{G}_m(\widehat{a})$.

1. Every $\mathcal{G}_m$ is analytic, and has the Baire property, in $2^{\mathbb{N}}$.
2. No $\mathcal{G}_m$ is $\boldsymbol{\Pi}^0_2$ in $2^{\mathbb{N}}$.
3. Let $C\in\mathcal{C}$ be infinite and let $w$ be the least $m$ with $C\in\mathcal{G}_m$.
   Then the least $m$ for which $\mathcal{G}_m\cap\mathcal{P}(C)$ is non-meagre in
   $\mathcal{P}(C)$ satisfies $w/2\leq m\leq w$.

See Remark 3.2 of {cite}`LupiniCriticalIdeals2026`.
:::

:::{prf:proof}
(1) The space $X$ is separable and the remainders are operators
({prf:ref}`lem-continuous-coordinates`(2) and (3)), so this is
{prf:ref}`lem-critical-ideal-analytic` and {prf:ref}`def-baire-property`.

(2) Suppose that $\mathcal{G}_m$ is $\boldsymbol{\Pi}^0_2$, a countable intersection of open
sets. It contains $\mathrm{Fin}$ ({prf:ref}`lem-global-width-levels`(1)), which is dense: each
nonempty basic open set $\{B:B\cap[1,N]=p\}$ contains $p$. So $\mathcal{G}_m$ is comeagre
({prf:ref}`prop-comeagre`), and so is its image under the homeomorphism
$B\mapsto\mathbb{N}\setminus B$ ({prf:ref}`prop-meagre`). The space $2^{\mathbb{N}}$ is
compact metrizable, hence a Baire space ({prf:ref}`thm-baire-category`), so the intersection
of these two comeagre sets is nonempty ({prf:ref}`prop-comeagre`
and {prf:ref}`prop-baire-space-equivalences`). Thus there is $B$ with $B$ and
$\mathbb{N}\setminus B$ in $\mathcal{G}_m$, and $\mathbb{N}\in\mathcal{G}_{2m}\subseteq\mathcal{C}$
by {prf:ref}`lem-global-width-levels`(2) and (3); but $\mathcal{C}$ is proper
({prf:ref}`lem-continuous-coordinates`(1)).

(3) The family $\mathcal{P}(C)$ is closed in $2^{\mathbb{N}}$, hence compact metrizable, so it is
a Polish space and a Baire space ({prf:ref}`thm-baire-category`). Since $C\in\mathcal{G}_w$,
$\mathcal{G}_w\cap\mathcal{P}(C)=\mathcal{P}(C)$, which is non-meagre in itself
({prf:ref}`prop-baire-space-equivalences`); so the least $m$ exists and $m\leq w$. Let
$G=\mathcal{G}_m\cap\mathcal{P}(C)$ be non-meagre in $\mathcal{P}(C)$. It is analytic in
$2^{\mathbb{N}}$ ({prf:ref}`prop-analytic-closure`), hence analytic as a subset of the
Polish space $\mathcal{P}(C)$ ({prf:ref}`def-analytic`), and so has the Baire property
there: there is an open $U\subseteq\mathcal{P}(C)$ whose symmetric difference with $G$ is meagre.
Then $U\neq\varnothing$ ({prf:ref}`prop-meagre`), and $U$ contains a nonempty basic open
set $V=\{p\cup B':B'\subseteq C\setminus[1,N]\}$ with $p\subseteq C\cap[1,N]$. The map
$\sigma(B)=(B\cap[1,N])\cup((C\setminus[1,N])\setminus B)$ is a homeomorphism of $\mathcal{P}(C)$
onto itself with $\sigma=\sigma^{-1}$ and $\sigma(V)=V$. The set $V\setminus G$ is meagre, hence
so is $\sigma(V\setminus G)=V\setminus\sigma(G)$ ({prf:ref}`prop-meagre`). Since $V$ is
non-meagre ({prf:ref}`prop-baire-space-equivalences`), there is $B\in V\cap G\cap\sigma(G)$.
Then $B$ and $\sigma(B)$ lie in $\mathcal{G}_m$ and $C\setminus[1,N]\subseteq B\cup\sigma(B)$, so
$C\in\mathcal{G}_{2m}$ by {prf:ref}`lem-global-width-levels`(1) and (2), and $w\leq2m$.
:::

(sec-isb-block-bases)=
## Finite-dimensional decompositions and block bases

:::{prf:definition} Finite-dimensional decompositions
:label: def-finite-dimensional-decomposition

A *finite-dimensional decomposition* (FDD) of a Banach space $X$ is a sequence $(X_k)_{k\geq1}$
of finite-dimensional subspaces such that every $x\in X$ has a unique representation
$x=\sum_kx_k$, the series converging in norm, with $x_k\in X_k$
(Section 9 of {cite}`KwelaSwaczyna2025`). The maps $P_k\colon x\mapsto x_k$ are linear, by uniqueness.
If every $X_k$ is nonzero, ordered bases $(e_{k,1},\dots,e_{k,d_k})$ of the $X_k$, with dual
functionals $e_{k,r}^*$ on $X_k$, give the *concatenation* $(a_n,a_n^*)$: with $D_0=0$ and
$D_k=d_1+\dots+d_k$, for $n=D_{k-1}+r$ and $1\leq r\leq d_k$ put $a_n=e_{k,r}$ and
$a_n^*=e_{k,r}^*\circ P_k$ (proof of Proposition 9.2 of {cite}`KwelaSwaczyna2025`).
:::

:::{prf:lemma} Bounded projections of an FDD
:label: lem-fdd-projections-bounded

Let $(X_k)$ be an FDD of a Banach space $X$, with maps $P_k$. Then every $P_k$ is bounded. That
these projections are continuous is also observed in Remark 9.3 of {cite}`KwelaSwaczyna2025`, by way
of Theorem A of {cite}`DeRancourtKaniaSwaczyna2023`.
:::

:::{prf:proof}
Put $Q_n=P_1+\dots+P_n$ and $|||x|||=\sup_n\|Q_nx\|$, which is finite since $Q_nx\to x$. This is
a norm with $\|x\|\leq|||x|||$, and $\|P_kx\|=\|Q_kx-Q_{k-1}x\|\leq2|||x|||$. Let $(x^i)$ be
Cauchy for $|||\cdot|||$. For each $k$, $(P_kx^i)_i$ is Cauchy in $X_k$, which is complete
({prf:ref}`thm-finite-dimensional-norms`); let $y_k$ be its limit and
$z_n=\sum_{k\leq n}y_k=\lim_iQ_nx^i$. Given $\varepsilon>0$, choose $i_0$ with
$|||x^i-x^j|||\leq\varepsilon$ for $i,j\geq i_0$; letting $j\to\infty$ gives
$\|Q_nx^i-z_n\|\leq\varepsilon$ for all $n$ and $i\geq i_0$. As $(Q_nx^{i_0})_n$ converges,
$\|z_n-z_l\|\leq3\varepsilon$ for large $n,l$; so $(z_n)$ converges to some $x\in X$, and
$x=\sum_ky_k$. By uniqueness $Q_nx=z_n$, so $|||x^i-x|||\leq\varepsilon$ for $i\geq i_0$. Thus
$|||\cdot|||$ is complete, and by {prf:ref}`cor-inverse-mapping`(3) there is $K$ with
$|||x|||\leq K\|x\|$; hence $\|P_kx\|\leq2K\|x\|$.
:::

:::{prf:proposition} Kwela–Swaczyna
:label: prop-nontall-fdd

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space $X$
whose critical ideal is not tall. Then there are $n_1<n_2<\cdots$ with $S_{n_k}x\to x$ for every
$x\in X$, and with $n_0=0$ the spaces $X_k=\operatorname{span}\{a_n:n_{k-1}<n\leq n_k\}$ form an
FDD of $X$. Conversely, the concatenation of ordered bases of the spaces of an FDD with nonzero
spaces has continuous coordinates and is an ideal Schauder basis, and its critical ideal is
proper and not tall (Propositions 9.2 and 9.4, Remark 9.3 and Theorem 9.5 of {cite}`KwelaSwaczyna2025`;
Proposition 3.4 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
Let $\mathcal{C}$ be the critical ideal, which is proper. As $\mathcal{C}$ is not tall, there is
an infinite set $A=\{n_1<n_2<\cdots\}$ with no infinite subset in $\mathcal{C}$, so $B\cap A$ is
finite for every $B\in\mathcal{C}$. Each error set $D(x,\varepsilon)$ lies in $\mathcal{C}$
({prf:ref}`lem-continuous-coordinates`(1)), so $\|x-S_{n_k}x\|<\varepsilon$ for all large $k$.
Hence $x=\sum_k(S_{n_k}-S_{n_{k-1}})x$ with $(S_{n_k}-S_{n_{k-1}})x\in X_k$ and $S_0=0$. If also
$x=\sum_kx_k$ with $x_k\in X_k$, then for $n_{l-1}<j\leq n_l$ continuity and biorthogonality give
$a_j^*(x)=a_j^*(x_l)$, so $x_l=\sum_{n_{l-1}<j\leq n_l}a_j^*(x)a_j=(S_{n_l}-S_{n_{l-1}})x$.

Conversely, let $(X_k)$ be an FDD with maps $P_k$ and nonzero spaces, and $(a_n,a_n^*)$ the
concatenation. Each $e_{k,r}^*$ is bounded on the finite-dimensional space $X_k$, all norms on it
being equivalent ({prf:ref}`thm-finite-dimensional-norms`), and $P_k$ is bounded
({prf:ref}`lem-fdd-projections-bounded`); so the coordinates are continuous. Since $P_k$ is the
identity on $X_k$ and vanishes on $X_l$ for $l\neq k$, the system is biorthogonal. At the
endpoints, $S_{D_k}x=\sum_{l\leq k}P_lx$, so $\|R_{D_k}x\|\to0$, and every error set meets the
infinite set $\{D_k:k\geq1\}$ in a finite set. Hence so does every member of the error ideal of
the remainders, which is therefore proper and not tall; by
{prf:ref}`lem-continuous-coordinates`(3) the system is an ideal Schauder basis, with this
error ideal as critical ideal.
:::

:::{prf:definition} $\ell^p$-sums and $c_0$-sums of finite-dimensional spaces
:label: def-lp-sums-finite-dimensional

Let $(E_k)_{k\geq1}$ be finite-dimensional normed spaces over $\mathbb{F}$ and $1\leq p<\infty$.
The *$\ell^p$-sum* $(\bigoplus_kE_k)_{\ell^p}$ is the space of sequences $x=(x_k)$ with
$x_k\in E_k$ and $\|x\|=(\sum_k\|x_k\|^p)^{1/p}<\infty$, and the *$c_0$-sum*
$(\bigoplus_kE_k)_{c_0}$ is the space of sequences with $\|x_k\|\to0$ and
$\|x\|=\sup_k\|x_k\|$; these norms are the norms of $\ell^p$ and $c_0$
({prf:ref}`ex-sequence-spaces`) applied to $(\|x_k\|)_k$. Write
$\pi_k(x)=x_k$, and $\iota_k\colon E_k\to(\bigoplus_lE_l)$ for the map placing a vector in the
$k$th coordinate; $x$ is *finitely supported* if $x_k=0$ for all but finitely many $k$. For
$j\geq1$, $\ell_2^j$ is $\mathbb{R}^j$ with the Euclidean norm
(Sections 3 and 15 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:lemma} Duality of sums of finite-dimensional spaces
:label: lem-lp-sums-duality

Let $(E_k)$ and $(F_k)$ be sequences of finite-dimensional normed spaces and $1\leq p<\infty$.

1. $(\bigoplus_kE_k)_{\ell^p}$ and $(\bigoplus_kE_k)_{c_0}$ are Banach spaces in which the
   finitely supported sequences are dense.
2. Let $Y=(\bigoplus_kF_k)_{\ell^q}$ with $1/p+1/q=1$ if $p>1$, and $Y=(\bigoplus_kF_k)_{c_0}$
   if $p=1$. Then $\Psi(\varphi)(y)=\sum_k\varphi_k(y_k)$ defines an isometric isomorphism $\Psi$ of
   $(\bigoplus_kF_k^*)_{\ell^p}$ onto $Y^*$, where $F_k^*$ carries the dual norm.
3. The closed unit ball of $X=(\bigoplus_kE_k)_{\ell^p}$ carries a compact topology for which
   the map $x\mapsto f(x_k)$ is continuous for every $k$ and every $f\in E_k^*$.
:::

:::{prf:proof}
(1) Let $(x^i)$ be Cauchy. For each $k$, $(x^i_k)_i$ is Cauchy in $E_k$, which is complete
({prf:ref}`thm-finite-dimensional-norms`); let $x_k$ be its limit. Given $\varepsilon>0$ choose
$i_0$ with $\|x^i-x^j\|\leq\varepsilon$ for $i,j\geq i_0$. In the $\ell^p$ case,
$(\sum_{k\leq K}\|x^i_k-x^j_k\|^p)^{1/p}\leq\varepsilon$ for every $K$; letting $j\to\infty$ and
then $K\to\infty$ gives $(\sum_k\|x^i_k-x_k\|^p)^{1/p}\leq\varepsilon$, so $x=x^i-(x^i-x)$ lies in
the sum and $\|x^i-x\|\leq\varepsilon$ for $i\geq i_0$. In the $c_0$ case,
$\|x^i_k-x_k\|\leq\varepsilon$ for all $k$ and $i\geq i_0$, so
$\limsup_k\|x_k\|\leq\varepsilon$ for every $\varepsilon$, and $\|x^i-x\|\leq\varepsilon$. The
truncations $(x_1,\dots,x_N,0,\dots)$ converge to $x$, since the tails of $(\|x_k\|)$ tend to
$0$ in $\ell^p$ and in $c_0$.

(2) For $\varphi$ in the $\ell^p$-sum and $y\in Y$,
$|\sum_k\varphi_k(y_k)|\leq\sum_k\|\varphi_k\|\|y_k\|\leq\|\varphi\|\|y\|$ by
{prf:ref}`thm-sequence-space-duals`, applied to $(\|\varphi_k\|)\in\ell^p$ as a functional on
$\ell^q$, or on $c_0$ if $p=1$; so $\Psi(\varphi)\in Y^*$ and $\|\Psi(\varphi)\|\leq\|\varphi\|$.
By the same theorem and the density of finitely supported sequences in $\ell^q$ and $c_0$
({prf:ref}`ex-schauder-bases`), for $0<\varepsilon<1$ there is a finitely supported
$t=(t_k)$ with $t_k\geq0$, $\|t\|\leq1$ and $\sum_k\|\varphi_k\|t_k\geq\|\varphi\|-\varepsilon$.
Choose $u_k\in F_k$ with $\|u_k\|\leq1$ and $\varphi_k(u_k)$ real and at least
$(1-\varepsilon)\|\varphi_k\|$; then $y=(t_ku_k)_k$ has $\|y\|\leq1$ and
$\Psi(\varphi)(y)\geq(1-\varepsilon)(\|\varphi\|-\varepsilon)$. So $\Psi$ is isometric. Given
$g\in Y^*$, put $\varphi_k=g\circ\iota_k\in F_k^*$. For each $N$ the truncation
$\varphi^{(N)}=(\varphi_1,\dots,\varphi_N,0,\dots)$ satisfies
$\|\varphi^{(N)}\|=\|\Psi(\varphi^{(N)})\|=\sup_{\|y\|\leq1}|g(y_1,\dots,y_N,0,\dots)|\leq\|g\|$,
so $\varphi$ lies in the $\ell^p$-sum. The functionals $\Psi(\varphi)$ and $g$ agree on finitely
supported sequences, which are dense by (1); so $\Psi(\varphi)=g$.

(3) Let $Y=(\bigoplus_kE_k^*)_{\ell^q}$, or $(\bigoplus_kE_k^*)_{c_0}$ if $p=1$. The canonical
embeddings $J_k\colon E_k\to E_k^{**}$ are isometric ({prf:ref}`def-bidual`) and onto, as
finite-dimensional spaces are reflexive ({prf:ref}`ex-reflexive-spaces`). With (2) for
$F_k=E_k^*$, the map $\Phi(x)(y)=\sum_ky_k(x_k)$ is an isometric isomorphism of $X$ onto $Y^*$.
It maps the closed unit ball $B_X$ onto that of $Y^*$, which is weak* compact
({prf:ref}`thm-banach-alaoglu`); give $B_X$ the topology carried over by $\Phi$. For
$f\in E_k^*$, $f(x_k)=\Phi(x)(\iota_kf)$ is the evaluation at a point of $Y$, which is weak*
continuous ({prf:ref}`def-weak-star-topology`).
:::

:::{prf:corollary} Lupini
:label: cor-sum-compact

Let $1\leq p<\infty$, let $(E_k)$ be nonzero finite-dimensional normed spaces with ordered bases
$(e_{k,1},\dots,e_{k,d_k})$ and dual functionals $e_{k,r}^*$, let $X=(\bigoplus_kE_k)_{\ell^p}$,
and let $n\mapsto(k_n,r_n)$ be a bijection of $\mathbb{N}$ onto
$\{(k,r):k\geq1,\ 1\leq r\leq d_k\}$. Then $a_n=\iota_{k_n}e_{k_n,r_n}$ and
$a_n^*(x)=e_{k_n,r_n}^*(x_{k_n})$ define a biorthogonal system $\widehat{a}$ with continuous
coordinates. If $\mathcal{CR}(X,\widehat{a})$ is proper, it is $\boldsymbol{\Sigma}^0_2$-complete,
and so is $\mathcal{CR}(Z,T\widehat{a})=\mathcal{CR}(X,\widehat{a})$ for every isomorphism $T$
of $X$ onto a Banach space $Z$, in particular for every equivalent norm on $X$
(Corollary 2.7 and the discussion after Theorem 2.6 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
Biorthogonality is clear, and $|a_n^*(x)|\leq\|e_{k_n,r_n}^*\|\|x\|$, linear functionals on a
finite-dimensional space being bounded ({prf:ref}`thm-finite-dimensional-norms`). If the
critical ideal is proper, $\widehat{a}$ is an ideal Schauder basis ({prf:ref}`def-ideal-schauder-basis`).
{prf:ref}`lem-lp-sums-duality`(3) gives a compact topology on the closed unit ball of $X$ for
which every $a_n^*$ is continuous, so the critical ideal is $\boldsymbol{\Sigma}^0_2$ by
{prf:ref}`lem-compact-witnesses`(2), and $\boldsymbol{\Sigma}^0_2$-complete by
{prf:ref}`prop-proper-ideal-not-gdelta`. The last assertion is
{prf:ref}`lem-critical-ideal-isomorphism`.
:::

:::{prf:definition} Block bases
:label: def-block-basis

Let $(E_k)$ be nonzero finite-dimensional normed spaces over $\mathbb{F}$, each with an ordered basis
$(e_{k,1},\dots,e_{k,d_k})$ and dual functionals $e_{k,r}^*$, and let $X$ be
$(\bigoplus_kE_k)_{\ell^p}$ for some $1\leq p<\infty$ or $(\bigoplus_kE_k)_{c_0}$. With $D_0=0$
and $D_k=d_1+\dots+d_k$, identify $n=D_{k-1}+r$, $1\leq r\leq d_k$, with the pair $(k,r)$, so that
subsets of $\mathbb{N}$ are subsets of $\Lambda=\{(k,r):1\leq r\leq d_k\}$. The *block basis*
is $a_{k,r}=\iota_ke_{k,r}$, $a_{k,r}^*(x)=e_{k,r}^*(x_k)$. In $E_k$ put
$P_{k,r}=\sum_{s\leq r}e_{k,s}^*(\cdot)e_{k,s}$, $R_{k,r}=\mathrm{id}_{E_k}-P_{k,r}$ and
$b_{k,r}=\max\{1,\|R_{k,r}\|\}$. The *section* of $A\subseteq\Lambda$ in the $k$th block is
$A_k=\{r:(k,r)\in A\}$, and the pairs $(k,d_k)$ are the *block endpoints*
(Theorem 3.5 and Proposition 3.6 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:theorem} Lupini
:label: thm-block-critical-ideals

Let $\widehat{a}$ be a block basis of $X$ as in {prf:ref}`def-block-basis`, with critical
ideal $\mathcal{C}$, and put $\tau_k(x)=\|(0,\dots,0,x_{k+1},x_{k+2},\dots)\|$ for $x\in X$.
Then $\|R_{k,r}x_k\|\leq\|R_{(k,r)}x\|\leq\|R_{k,r}x_k\|+\tau_k(x)$, where $R_{(k,r)}$ is the
remainder of $\widehat{a}$ at $(k,r)$, and $\tau_k(x)\to0$. The system $\widehat{a}$ has
continuous coordinates and is an ideal Schauder basis, and $\mathcal{C}$ is proper, not tall, and
generated by $\mathrm{Fin}$ and the local error sets
$A(x,\varepsilon)=\{(k,r):\|R_{k,r}x_k\|\geq\varepsilon\}$. Moreover:

1. if $X=(\bigoplus_kE_k)_{\ell^p}$, then $\mathcal{C}$ is $\boldsymbol{\Sigma}^0_2$;
2. if $X=(\bigoplus_kE_k)_{\ell^p}$ and $d=\sup_kd_k<\infty$, then
   $\mathcal{C}=\{A\subseteq\Lambda:\sum_{(k,r)\in A}b_{k,r}^{-p}<\infty\}$;
3. if $X=(\bigoplus_kE_k)_{c_0}$ and $d=\sup_kd_k<\infty$, then $\mathcal{C}$ consists of the
   sets $A\subseteq\Lambda$ such that for every $M\geq1$ only finitely many $(k,r)\in A$ have
   $b_{k,r}\leq M$;
4. in the cases (2) and (3), $\mathcal{C}=\mathcal{G}_d(\widehat{a})$ and $\mathcal{C}$ is a
   P-ideal, which is $\boldsymbol{\Sigma}^0_2$ in case (2) and $\boldsymbol{\Pi}^0_3$ in
   case (3); in particular it is an analytic P-ideal.

See Theorem 3.5 of {cite}`LupiniCriticalIdeals2026`.
:::

:::{prf:proof}
The remainder of $x$ at $(k,r)$ is $(0,\dots,0,R_{k,r}x_k,x_{k+1},x_{k+2},\dots)$, with
$R_{k,r}x_k$ in the $k$th place, which gives the inequalities; $\tau_k(x)\to0$ because the
tails of $(\|x_k\|)$ tend to $0$ in $\ell^p$ and in $c_0$. Hence
$A(x,\varepsilon)\subseteq D(x,\varepsilon)$, and $D(x,\varepsilon)\setminus A(x,\varepsilon/2)$
lies in the finitely many blocks with $\tau_k(x)\geq\varepsilon/2$. The coordinates are
continuous, since $|a_{k,r}^*(x)|\leq\|e_{k,r}^*\|\|x\|$
({prf:ref}`thm-finite-dimensional-norms`), and the system is biorthogonal. As
$R_{k,d_k}=0$, no local error set contains a block endpoint, so every member of the error ideal
$\mathcal{E}$ of the remainders meets the infinite set of block endpoints in a finite set. Thus
$\mathcal{E}$ is proper and not tall, and by {prf:ref}`lem-continuous-coordinates`(3) the
system is an ideal Schauder basis with $\mathcal{C}=\mathcal{E}$, which is generated by
$\mathrm{Fin}$ and the local error sets.

(1) This is {prf:ref}`cor-sum-compact` for the block order.

For (2) and (3) let $\mathcal{S}$ be the displayed family; it contains the finite sets and is
closed under subsets and finite unions. If $(k,r)\in A(x,\varepsilon)$, then
$\varepsilon\leq\|R_{k,r}x_k\|\leq b_{k,r}\|x_k\|$. In case (2) this gives
$\sum_{(k,r)\in A(x,\varepsilon)}b_{k,r}^{-p}\leq d\varepsilon^{-p}\sum_k\|x_k\|^p<\infty$. In
case (3), for each $M$ only the finitely many blocks with $\|x_k\|\geq\varepsilon/M$ contain
points of $A(x,\varepsilon)$ with $b_{k,r}\leq M$. So $\mathcal{C}\subseteq\mathcal{S}$.
Conversely let $A\in\mathcal{S}$. Block endpoints have $b_{k,d_k}=1$, so $A$ contains only
finitely many of them. For $r<d_k$, $R_{k,r}$ is a nonzero projection, so
$\|R_{k,r}\|\leq\|R_{k,r}\|^2$ and $b_{k,r}=\|R_{k,r}\|$; choose $v_{k,r}\in E_k$ with
$\|v_{k,r}\|\leq1$ and $\|R_{k,r}v_{k,r}\|\geq b_{k,r}/2$. For $1\leq r\leq d$ define $x^r$ by
$x^r_k=2v_{k,r}/b_{k,r}$ if $(k,r)\in A$ and $r<d_k$, and $x^r_k=0$ otherwise. In case (2),
$\sum_k\|x^r_k\|^p\leq2^p\sum_{(k,r)\in A}b_{k,r}^{-p}<\infty$; in case (3),
$\|x^r_k\|\leq2/M$ once the $k$th block contains no point of $A$ with $b\leq M$, so
$\|x^r_k\|\to0$. Thus $x^r\in X$, and $A$ minus finitely many endpoints lies in
$\bigcup_{r\leq d}A(x^r,1)\subseteq\bigcup_{r\leq d}D(x^r,1)$. Hence $A\in\mathcal{G}_d(\widehat{a})$,
and $\mathcal{C}=\mathcal{S}=\mathcal{G}_d(\widehat{a})$ by {prf:ref}`lem-global-width-levels`(3).

(4) Order $\Lambda$ by the identification with $\mathbb{N}$. In case (2), given $A^{(l)}\in\mathcal{C}$
choose $N_l$ with $\sum_{n\in A^{(l)},\,n\geq N_l}b_n^{-p}\leq2^{-l}$; the set
$A=\bigcup_l(A^{(l)}\cap[N_l,\infty))$ has weight at most $\sum_l2^{-l}$ and $A^{(l)}\subseteq^*A$.
In case (3) choose $N_l$ such that no $n\in A^{(l)}$ with $n\geq N_l$ has $b_n\leq l$; for
$A=\bigcup_l(A^{(l)}\cap[N_l,\infty))$ and each $M$, points of $A$ with $b\leq M$ come from the
finitely many $l<M$, so $A\in\mathcal{C}$, and $A^{(l)}\subseteq^*A$. So $\mathcal{C}$ is a
P-ideal. In case (2), $\mathcal{C}$ is the union over $N$ of the closed families
$\{A:\sum_{n\in A}b_n^{-p}\leq N\}$; in case (3),
$\mathcal{C}=\bigcap_M\bigcup_N\bigcap_{n\geq N}\{A:n\notin A\text{ or }b_n>M\}$ is
$\boldsymbol{\Pi}^0_3$ ({prf:ref}`prop-hierarchy-closure`). Borel sets are analytic
({prf:ref}`prop-hierarchy-inclusions` and {prf:ref}`prop-analytic-closure`).
:::

:::{prf:definition} Local covering costs
:label: def-block-covering-costs

For a block basis as in {prf:ref}`def-block-basis`, $m\geq1$ and
$B\subseteq\{1,\dots,d_k\}$, let $c_{m,k}(B)$ be the infimum of $\sum_{i\leq m}\|v_i\|^p$ in the
$\ell^p$ case, and of $\max_{i\leq m}\|v_i\|$ in the $c_0$ case, over $v_1,\dots,v_m\in E_k$ with
$\max_i\|R_{k,r}v_i\|\geq1$ for every $r\in B$, with $\inf\varnothing=\infty$; so
$c_{m,k}(\varnothing)=0$, and $c_{m,k}(B)=\infty$ if $d_k\in B$. Put
$\theta_{m,k}(B)=\min\{1,c_{m,k}(B)\}$ and let $\mathcal{C}_m$ be
$\{A\subseteq\Lambda:\sum_k\theta_{m,k}(A_k)<\infty\}$ in the $\ell^p$ case and
$\{A\subseteq\Lambda:\theta_{m,k}(A_k)\to0\}$ in the $c_0$ case
(Proposition 3.6 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:lemma} Lupini
:label: lem-global-local-covering

For a block basis $\widehat{a}$ of $X$, $m\geq1$ and $A\subseteq\Lambda$, the following are
equivalent:

1. $A\in\mathcal{C}_m$;
2. there are $v_1,\dots,v_m\in X$ and $K$ such that $\max_i\|R_{k,r}(v_i)_k\|\geq1$ for every
   $k\geq K$ and $r\in A_k$;
3. $A\in\mathcal{G}_m(\widehat{a})$.

In particular $\mathcal{C}_m=\mathcal{G}_m(\widehat{a})$, and the critical ideal is
$\bigcup_m\mathcal{C}_m$ (Lemma 3.8 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
(1)$\Rightarrow$(2): Only finitely many $k$ have $\theta_{m,k}(A_k)=1$; choose $K$ beyond them.
For $k\geq K$, $c_{m,k}(A_k)<1$, so there are feasible $v_{1,k},\dots,v_{m,k}\in E_k$ with
$\sum_i\|v_{i,k}\|^p\leq c_{m,k}(A_k)+2^{-k}$, respectively
$\max_i\|v_{i,k}\|\leq c_{m,k}(A_k)+1/k$; put $v_{i,k}=0$ for $k<K$. Then $v_i=(v_{i,k})_k$ lies
in $X$, since $\sum_kc_{m,k}(A_k)<\infty$ in the $\ell^p$ case and $c_{m,k}(A_k)\to0$ in the
$c_0$ case.
(2)$\Rightarrow$(1): For $k\geq K$ the vectors $(v_i)_k$ are feasible, so
$\theta_{m,k}(A_k)\leq\sum_i\|(v_i)_k\|^p$, respectively $\leq\max_i\|(v_i)_k\|$; the first is
summable and the second tends to $0$.
(2)$\Rightarrow$(3): By {prf:ref}`thm-block-critical-ideals`,
$\|R_{(k,r)}v_i\|\geq\|R_{k,r}(v_i)_k\|$, so $v_1,\dots,v_m$ cover $A$, the first $K-1$ blocks
being finite.
(3)$\Rightarrow$(2): If $x_1,\dots,x_m$ cover $A$, then by {prf:ref}`thm-block-critical-ideals`
there is $K$ such that $\tau_k(x_i)<1/2$ and no exceptional point lies in block $k$ for
$k\geq K$; there $\|R_{(k,r)}x_i\|\geq1$ gives $\|R_{k,r}(x_i)_k\|\geq1/2$, and $v_i=2x_i$ works.
The last assertion follows from {prf:ref}`lem-global-width-levels`(3), the critical ideal being
the error ideal of the remainders ({prf:ref}`thm-block-critical-ideals`).
:::

:::{prf:proposition} Lupini
:label: prop-block-witness-criterion

Let $\widehat{a}$ be a block basis with critical ideal $\mathcal{C}$, where the dimensions $d_k$
need not be bounded. Then $\mathcal{C}=\bigcup_m\mathcal{C}_m$, and $\mathcal{C}$ is a P-ideal if
and only if $\mathcal{C}=\mathcal{C}_m$ for some $m$. In the $c_0$ case every $\mathcal{C}_m$ is
$\boldsymbol{\Pi}^0_3$, and $\mathcal{C}$ is $\boldsymbol{\Sigma}^0_4$
(Proposition 3.6 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
The first two assertions follow from {prf:ref}`lem-global-local-covering` and
{prf:ref}`cor-critical-p-ideal-width`, which applies by
{prf:ref}`thm-block-critical-ideals`. Each $A\mapsto\theta_{m,k}(A_k)$ depends only on the
finitely many coordinates of $A$ in the $k$th block, so $\{A:\theta_{m,k}(A_k)\leq1/q\}$ is
clopen, and in the $c_0$ case
$\mathcal{C}_m=\bigcap_q\bigcup_K\bigcap_{k\geq K}\{A:\theta_{m,k}(A_k)\leq1/q\}$, so
$\mathcal{C}=\bigcup_m\mathcal{C}_m$ is $\boldsymbol{\Sigma}^0_4$
({prf:ref}`prop-hierarchy-closure`).
:::

:::{prf:proposition} Lupini
:label: prop-width-stabilization

Let $\widehat{a}$ be a block basis in $(\bigoplus_kE_k)_{\ell^p}$ with critical ideal
$\mathcal{C}$, and let $m\geq1$. Then $\mathcal{C}=\mathcal{C}_m$ if and only if for every $s>m$
there are $\delta_s>0$, $M_s<\infty$ and a summable sequence $(a^s_k)_k$ of nonnegative numbers
with

$$
\theta_{m,k}(B)\leq a^s_k+M_s\theta_{s,k}(B)\qquad\text{whenever }\theta_{s,k}(B)\leq\delta_s,
$$

for all $k$ and all $B\subseteq\{1,\dots,d_k\}$. If $d=\sup_kd_k<\infty$, then
$\mathcal{C}=\mathcal{C}_d$, so the condition holds with $m=d$
(Remark 3.7 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
The levels $\mathcal{C}_s$ increase with union $\mathcal{C}$
({prf:ref}`lem-global-local-covering`), so $\mathcal{C}=\mathcal{C}_m$ means
$\mathcal{C}_s\subseteq\mathcal{C}_m$ for all $s>m$. If the condition holds and $A\in\mathcal{C}_s$,
then $\theta_{s,k}(A_k)\leq\delta_s$ for all large $k$, and
$\theta_{m,k}(A_k)\leq a^s_k+M_s\theta_{s,k}(A_k)$ is summable. Conversely suppose
$\mathcal{C}_s\subseteq\mathcal{C}_m$ and put
$U_k(\tau)=\max\{\theta_{m,k}(B):\theta_{s,k}(B)\leq\tau\}$, a maximum over finitely many sets
$B$, including $B=\varnothing$. If $\tau_k\in[0,1]$ and $\sum_k\tau_k<\infty$, choosing maximisers
$B_k$ gives a set $A$ with sections $B_k$ in $\mathcal{C}_s\subseteq\mathcal{C}_m$, so
$\sum_kU_k(\tau_k)<\infty$. For $i\geq1$ let
$a^{(i)}_k=\max_{\tau\leq2^{-i}}(U_k(\tau)-2^i\tau)^+$, a maximum attained at $\tau=0$ or at a
value $\theta_{s,k}(B)$, since $U_k$ is a nondecreasing step function that takes its new value at
each jump. With $\delta_s=2^{-i}$, $M_s=2^i$ and $a^s_k=a^{(i)}_k$ the displayed inequality holds,
since $\theta_{m,k}(B)\leq U_k(\tau)$ for $\tau=\theta_{s,k}(B)$; it remains to find $i$ for
which $(a^{(i)}_k)_k$ is summable. If $\sum_ka^{(i)}_k=\infty$ for every $i$, choose pairwise
disjoint finite sets $F_i$ of blocks with
$\sum_{k\in F_i}a^{(i)}_k\geq1$ and values $\tau_k\leq2^{-i}$ ($k\in F_i$) with
$U_k(\tau_k)\geq a^{(i)}_k+2^i\tau_k$. If $\sum_{k\in F_i}\tau_k>2^{-i}$, pass to
$F_i'\subseteq F_i$ with $\sum_{k\in F_i'}\tau_k\in[2^{-i},2^{1-i}]$, so that
$\sum_{k\in F_i'}U_k(\tau_k)\geq1$; otherwise keep $F_i'=F_i$. With $\tau_k=0$ off
$\bigcup_iF_i'$, $\sum_k\tau_k\leq\sum_i2^{1-i}<\infty$ while $\sum_kU_k(\tau_k)=\infty$, a
contradiction. If $d<\infty$, {prf:ref}`thm-block-critical-ideals`(4) and
{prf:ref}`lem-global-local-covering` give $\mathcal{C}=\mathcal{G}_d(\widehat{a})=\mathcal{C}_d$.
:::

:::{prf:proposition} Lupini
:label: prop-width-calculus

Let $\widehat{a}$ be a block basis in $X=(\bigoplus_kE_k)_{\ell^p}$ or
$X=(\bigoplus_kE_k)_{c_0}$, with critical ideal $\mathcal{C}$.

1. $\mathcal{C}_{m+l}=\{A\cup B:A\in\mathcal{C}_m,\ B\in\mathcal{C}_l\}$ for $m,l\geq1$, and
   $\mathcal{C}_m=\mathcal{C}_{m+1}$ implies $\mathcal{C}_m=\mathcal{C}$.
2. In the $c_0$ case, $\mathcal{C}$ is not a P-ideal if and only if for every $m\geq1$ there
   are $\eta>0$, $k_1<k_2<\cdots$ and $B_j\subseteq\{1,\dots,d_{k_j}\}$ with
   $\theta_{m+1,k_j}(B_j)\to0$ and $\theta_{m,k_j}(B_j)\geq\eta$ for every $j$.
3. Suppose that the $E_k$ are real, and let $E_k^{\mathbb{C}}$ be the complex vector space
   $E_k\times E_k$, with elements $x+iy$ and scalar multiplication as in
   {prf:ref}`def-complexification`, normed so that

   $$
     \max\{\|x\|,\|y\|\}\leq\|x+iy\|\leq\|x\|+\|y\|\qquad(x,y\in E_k);
   $$ (eq-complex-norm)

   for instance with the norm of {prf:ref}`def-complexification`
   ({prf:ref}`lem-complexification`). The vectors $e_{k,r}=e_{k,r}+i0$ form ordered bases of the
   $E_k^{\mathbb{C}}$; let $\widehat{a}^{\mathbb{C}}$ be the resulting block basis in the sum of the
   $E_k^{\mathbb{C}}$ of the same kind, with levels $\mathcal{C}_m^{\mathbb{C}}$ and critical ideal
   $\mathcal{C}^{\mathbb{C}}$. Then $\mathcal{C}_m^{\mathbb{C}}=\mathcal{C}_{2m}$ for every $m$ and
   $\mathcal{C}^{\mathbb{C}}=\mathcal{C}$. If the minimum covering width of $\widehat{a}$ is
   $r<\infty$, that of $\widehat{a}^{\mathbb{C}}$ is $\lceil r/2\rceil$, and they are infinite
   together. In particular $\mathcal{C}_2\neq\mathcal{C}_3$ if and only if
   $\mathcal{C}_1^{\mathbb{C}}\neq\mathcal{C}_2^{\mathbb{C}}$.

See Proposition 3.10 of {cite}`LupiniCriticalIdeals2026`.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-global-local-covering`, $\mathcal{C}_j=\mathcal{G}_j(\widehat{a})$ for every
$j$ and $\mathcal{C}=\bigcup_j\mathcal{C}_j$; apply {prf:ref}`lem-global-width-levels`(2)
and (4).

(2) If $\mathcal{C}$ is not a P-ideal, then $\mathcal{C}_m\neq\mathcal{C}$ for every $m$
({prf:ref}`prop-block-witness-criterion`), so $\mathcal{C}_m\neq\mathcal{C}_{m+1}$
by (1). For $A\in\mathcal{C}_{m+1}\setminus\mathcal{C}_m$, $\theta_{m+1,k}(A_k)\to0$, while
$\theta_{m,k}(A_k)\geq\eta$ along some $k_1<k_2<\cdots$ for some $\eta>0$; take $B_j=A_{k_j}$.
Conversely, the set with sections $B_j$ in the blocks $k_j$ and empty sections elsewhere lies in
$\mathcal{C}_{m+1}\setminus\mathcal{C}_m$; as this holds for every $m$, no $\mathcal{C}_m$ equals
$\mathcal{C}$, and $\mathcal{C}$ is not a P-ideal by {prf:ref}`prop-block-witness-criterion`.

(3) Write $z=u+iw$ for sequences $z=(z_k)$ with $z_k=u_k+iw_k\in E_k^{\mathbb{C}}$. By
{eq}`eq-complex-norm`, $\|u_k\|,\|w_k\|\leq\|z_k\|\leq\|u_k\|+\|w_k\|$; so $z$ lies in the
complex sum if and only if $u$ and $w$ lie in the real sum, the norm of $\ell^p$ or $c_0$ being
monotone and subadditive ({prf:ref}`ex-sequence-spaces`). The local projections of
$\widehat{a}^{\mathbb{C}}$ are $P_{k,r}u_k+iP_{k,r}w_k$, and its local remainders
$R_{k,r}u_k+iR_{k,r}w_k$. If real vectors $u_1,\dots,u_{2m}$ are as in
{prf:ref}`lem-global-local-covering`(2) for $A$, then the complex vectors $u_i+iu_{m+i}$,
$i\leq m$, are as well, by the first inequality in {eq}`eq-complex-norm`; so
$\mathcal{C}_{2m}\subseteq\mathcal{C}_m^{\mathbb{C}}$. If complex vectors $u_i+iw_i$, $i\leq m$,
are as in {prf:ref}`lem-global-local-covering`(2), then by the second inequality
$\max\{\|R_{k,r}(u_i)_k\|,\|R_{k,r}(w_i)_k\|\}\geq1/2$ whenever
$\|R_{k,r}(u_i+iw_i)_k\|\geq1$, so the $2m$ real vectors $2u_i$, $2w_i$ work; hence
$\mathcal{C}_m^{\mathbb{C}}\subseteq\mathcal{C}_{2m}$. Taking unions,
$\mathcal{C}^{\mathbb{C}}=\mathcal{C}$. If the real width is $r$, then
$\mathcal{C}_m^{\mathbb{C}}=\mathcal{C}_{2m}$ equals $\mathcal{C}$ exactly when $2m\geq r$, the
levels increasing; if it is infinite, no $\mathcal{C}_{2m}$ equals $\mathcal{C}$. Finally
$\mathcal{C}_1^{\mathbb{C}}=\mathcal{C}_2$ and $\mathcal{C}_2^{\mathbb{C}}=\mathcal{C}_4$, and
$\mathcal{C}_2=\mathcal{C}_4$ if and only if $\mathcal{C}_2=\mathcal{C}_3$, by (1) and
monotonicity.
:::

:::{prf:proposition} Lupini
:label: prop-quantitative-width-gap

Let $\widehat{a}$ be a block basis and $1\leq m<l$.

1. In the $c_0$ case, $\mathcal{C}_m=\mathcal{C}_l$ if and only if for every $\varepsilon>0$
   there are $\delta>0$ and $K$ such that $\theta_{l,k}(B)\leq\delta$ implies
   $\theta_{m,k}(B)<\varepsilon$ for all $k\geq K$ and $B\subseteq\{1,\dots,d_k\}$.
2. In the $\ell^p$ case, put
   $e_k(C)=\max_{B\subseteq\{1,\dots,d_k\}}(\theta_{m,k}(B)-C\theta_{l,k}(B))^+$. Then
   $\mathcal{C}_m=\mathcal{C}_l$ if and only if $\sum_ke_k(C)<\infty$ for some integer $C\geq1$.

See Proposition 3.11 of {cite}`LupiniCriticalIdeals2026`.
:::

:::{prf:proof}
Padding $m$ witnesses with $l-m$ zero vectors shows $\theta_{l,k}\leq\theta_{m,k}$, so
$\mathcal{C}_m\subseteq\mathcal{C}_l$ and only the reverse inclusion is at stake.

(1) The condition turns $\theta_{l,k}(A_k)\to0$ into $\theta_{m,k}(A_k)\to0$. If it fails for
some $\varepsilon$, there are $k_1<k_2<\cdots$ and $B_j$ with $\theta_{l,k_j}(B_j)\leq2^{-j}$ and
$\theta_{m,k_j}(B_j)\geq\varepsilon$; the set with sections $B_j$ in the blocks $k_j$ lies in
$\mathcal{C}_l\setminus\mathcal{C}_m$.

(2) If $\sum_ke_k(C)<\infty$, then $\theta_{m,k}(A_k)\leq C\theta_{l,k}(A_k)+e_k(C)$ is summable
for $A\in\mathcal{C}_l$. Suppose $\sum_ke_k(C)=\infty$ for every integer $C$. For $j\geq1$ and each
$k$ with $e_k(2^j)>0$ choose $B$ attaining $e_k(2^j)$; then
$\theta_{m,k}(B)\geq e_k(2^j)$ and $\theta_{m,k}(B)>2^j\theta_{l,k}(B)$. Beyond the blocks used
so far, select finitely many such blocks until the sum of the chosen $\theta_{m,k}(B)$ first
reaches $1$; it is at most $2$, since each term is at most $1$, so the sum of the
$\theta_{l,k}(B)$ is at most $2^{1-j}$. The union over $j$ of the chosen sections has
$\sum_k\theta_{l,k}<\infty$ and $\sum_k\theta_{m,k}=\infty$.
:::

(sec-isb-weaker-hypotheses)=
## Weaker approximation hypotheses

Kwela and Swaczyna ask whether a sequence in $c_0$ or $\ell^p$ along which every vector has a
unique coordinatewise expansion must be an $\mathcal{I}$-Schauder basis for some ideal
(Question 11.1 of {cite}`KwelaSwaczyna2025`). Read with the coefficient $\alpha_n$ inside the sum over
$n$, as in {prf:ref}`def-coordinatewise-expansion`, the question is answered in the negative
by {prf:ref}`prop-coordinatewise-not-ideal-basis` and {prf:ref}`prop-dense-l1-no-ideal-basis`
(Section 15 of {cite}`LupiniCriticalIdeals2026`). The second is an explicit system in $\ell^1$ with
dense span; that such systems exist is implicit in the non-strong Markushevich bases of Plichko and
Razenkov ({prf:ref}`thm-non-strong-m-bases`), whose construction can be carried out with
finitely supported vectors (Section 1.8 and Remark 15.3 of {cite}`LupiniCriticalIdeals2026`).

:::{prf:definition} Coordinatewise expansions
:label: def-coordinatewise-expansion

Let $(a_n)$ be a sequence of scalar sequences $a_n=((a_n)_k)_{k\geq1}$ such that for each $k$ only
finitely many $n$ have $(a_n)_k\neq0$. A *coordinatewise expansion* of a scalar sequence $x$
along $(a_n)$ is a scalar sequence $(\alpha_n)$ with $x_k=\sum_n\alpha_n(a_n)_k$ for every $k$
(Section 15 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proposition} Lupini
:label: prop-coordinatewise-not-ideal-basis

Let $X=c_0$ or $X=\ell^p$ with $1\leq p<\infty$, with unit vectors $e_n$, and let
$a_n=e_n+e_{n+1}$. Every $x\in X$ has exactly one coordinatewise expansion, namely
$\alpha_n=a_n^*(x)=\sum_{j\leq n}(-1)^{n-j}x_j$; the $a_n^*$ are continuous and
$(a_n,a_n^*)$ is biorthogonal. For no proper ideal $\mathcal{I}$ and no scalars $\beta_n$ do the
sums $\sum_{n\leq N}\beta_na_n$ $\mathcal{I}$-converge to $e_1$; so the critical ideal of
$(a_n,a_n^*)$ is $\mathcal{P}(\mathbb{N})$. The span of the $a_n$ is dense in $c_0$ and in
$\ell^p$ for $1<p<\infty$, but not in $\ell^1$ (Proposition 15.1 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
The first coordinate occurs only in $a_1$, and coordinate $k\geq2$ only in $a_{k-1}$ and $a_k$.
So an expansion satisfies $\alpha_1=x_1$ and $\alpha_{k-1}+\alpha_k=x_k$, a recursion whose
unique solution is the displayed one. The $a_n^*$ are finite combinations of coordinate
evaluations, hence continuous, and $a_n^*(e_j)=(-1)^{n-j}$ for $j\leq n$ and $0$ otherwise gives
$a_n^*(a_m)=\delta_{nm}$. If $\sum_{n\leq N}\beta_na_n$ $\mathcal{I}$-converges to $e_1$, its
$k$th coordinate equals $\beta_{k-1}+\beta_k$ (with $\beta_0=0$) for $N\geq k$, and coordinate
evaluations are continuous; by {prf:ref}`lem-ideal-limits`(2), $(\beta_n)$ is a coordinatewise
expansion of $e_1$, so $\beta_n=(-1)^{n-1}$. But then
$e_1-\sum_{n\leq N}\beta_na_n=(-1)^Ne_{N+1}$ has norm $1$ for every $N$, a contradiction. In
particular $(a_n,a_n^*)$ is not an ideal Schauder basis. A functional in $X^*$ vanishing on every
$a_n$ is given by a sequence $z$ in $\ell^1$ or $\ell^q$, $1/p+1/q=1$
({prf:ref}`thm-sequence-space-duals`), with $z_{n+1}=-z_n$, so $z=0$ when $X=c_0$ or $p>1$,
and the span is dense by {prf:ref}`cor-density-criterion`. In $\ell^1$ the nonzero
functional given by $((-1)^n)\in\ell^\infty$ vanishes on every $a_n$.
:::

:::{prf:proposition} Lupini
:label: prop-dense-l1-no-ideal-basis

In $\ell^1$ put $\delta_k=2^{-k}$, $v_1=e_1$, $v_{2k}=\delta_ke_{2k}-e_{2k+1}$ and
$v_{2k+1}=e_{2k+1}$ for $k\geq1$, and $a_n=v_n-v_{n+1}$. Every $x\in\ell^1$ has exactly one
coordinatewise expansion $(a_n^*(x))_n$, given by $a_1^*(x)=x_1$ and, for $k\geq1$,

$$
a_{2k}^*(x)=a_{2k-1}^*(x)+\delta_k^{-1}x_{2k},\qquad
a_{2k+1}^*(x)=2a_{2k}^*(x)-a_{2k-1}^*(x)+x_{2k+1}.
$$

The $a_n$ are finitely supported, their span is dense, the $a_n^*$ are continuous and
$(a_n,a_n^*)$ is biorthogonal; but for no proper ideal $\mathcal{I}$ and no scalars $\beta_n$ do
the sums $\sum_{n\leq N}\beta_na_n$ $\mathcal{I}$-converge to $e_1$, so the critical ideal is
$\mathcal{P}(\mathbb{N})$ (Proposition 15.2 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
Here $a_1=e_1-\delta_1e_2+e_3$, $a_{2k}=\delta_ke_{2k}-2e_{2k+1}$ and
$a_{2k+1}=e_{2k+1}-\delta_{k+1}e_{2k+2}+e_{2k+3}$. Coordinate $1$ occurs only in $a_1$,
coordinate $2k$ only in $a_{2k-1}$ and $a_{2k}$, with coefficients $-\delta_k$ and
$\delta_k$, and coordinate $2k+1$ only in $a_{2k-1}$, $a_{2k}$ and $a_{2k+1}$, with
coefficients $1$, $-2$ and $1$. So the coordinate equations are exactly the displayed recursion,
which has a unique solution. Each $a_n^*$ is a finite combination of coordinate evaluations, hence
continuous, and uniqueness applied to $x=a_m$ gives $a_n^*(a_m)=\delta_{nm}$.

Let $M$ be the closed span of the $a_n$. Telescoping gives $v_n=e_1-\sum_{j<n}a_j$, and
$\sum_{n<2k}a_n+\frac12a_{2k}=e_1-\frac12(v_{2k}+v_{2k+1})=e_1-\frac12\delta_ke_{2k}\to e_1$;
so $e_1\in M$, hence every $v_n\in M$, and $e_{2k+1}=v_{2k+1}$ and
$e_{2k}=\delta_k^{-1}(v_{2k}+v_{2k+1})$ lie in $M$. The unit vectors span a dense subspace
({prf:ref}`ex-schauder-bases`), so $M=\ell^1$. The recursion gives $a_n^*(e_1)=1$ for all $n$,
and $\|e_1-\sum_{n\leq N}a_n\|_1=\|v_{N+1}\|_1\geq1$. If $\sum_{n\leq N}\beta_na_n$
$\mathcal{I}$-converged to $e_1$, each coordinate of these sums would be eventually constant, so
$(\beta_n)$ would be a coordinatewise expansion of $e_1$ by {prf:ref}`lem-ideal-limits`(2);
hence $\beta_n=1$ for all $n$, contradicting the estimate.
:::

:::{prf:definition} Markushevich bases
:label: def-markushevich-basis

A biorthogonal system $(a_n,a_n^*)$ with continuous coordinates in a Banach space $X$ is a
*Markushevich basis* if the span of the $a_n$ is dense and the $a_n^*$ are total, that is,
$x=0$ whenever $a_n^*(x)=0$ for every $n$. It is *strong* if
$x\in\overline{\operatorname{span}}\{a_n:a_n^*(x)\neq0\}$ for every $x\in X$
(p. 228 of {cite}`PlichkoRazenkov1996`; Remark 15.3 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:theorem} Plichko–Razenkov
:label: thm-non-strong-m-bases

Let $H$ be a Banach space whose norm comes from an inner product, and let $X$ be a separable
Banach space that is a dense linear subspace of $H$, different from $H$, with
$\|x\|_H\leq C\|x\|_X$ for all $x\in X$ and some constant $C$. Then $X$ has a Markushevich basis
$(a_n,a_n^*)$ that is not strong and whose vectors $a_n$ are pairwise orthogonal in $H$
(Proposition 1 of {cite}`PlichkoRazenkov1996`).
:::

:::{prf:proposition} Lupini
:label: prop-ideal-basis-strong-m-basis

Every ideal Schauder basis with continuous coordinates is a strong Markushevich basis. The system
of {prf:ref}`prop-dense-l1-no-ideal-basis` is a Markushevich basis of $\ell^1$ that is not
strong (Remark 15.3 of {cite}`LupiniCriticalIdeals2026`); compare {prf:ref}`thm-non-strong-m-bases`,
which applies to $\ell^1\subseteq\ell^2$.
:::

:::{prf:proof}
Let $\mathcal{I}$ be a proper compatible ideal. The span is dense by
{prf:ref}`lem-continuous-coordinates`(2). Every $S_nx$ lies in the closed span $V_x$ of
$\{a_n:a_n^*(x)\neq0\}$, so $x\in V_x$ by {prf:ref}`lem-ideal-limits`(1); if all $a_n^*(x)$
vanish, $V_x=\{0\}$ and $x=0$.

For the system of {prf:ref}`prop-dense-l1-no-ideal-basis`, the span is dense and the
$a_n^*$ are total by uniqueness of coordinatewise expansions. Let
$x=e_1+\sum_{k\geq1}(-1)^k2^{-k}e_{2k}$. The recursion gives, by induction on $k$,
$a_{2k-1}^*(x)=(-1)^{k-1}$ and $a_{2k}^*(x)=0$. Let $f\in\ell^\infty=(\ell^1)^*$
({prf:ref}`thm-sequence-space-duals`) be given by $f(e_{2k+1})=(-1)^k$ for $k\geq0$ and
$f(e_{2k})=0$. Then $f(a_{2k+1})=(-1)^k+(-1)^{k+1}=0$ for $k\geq0$, while $f(x)=1$; so $x$ is not
in the closed span of $\{a_n:a_n^*(x)\neq0\}=\{a_{2k+1}:k\geq0\}$.
:::

:::{prf:proposition} Lupini
:label: prop-non-p-operator-errors

Fix a bijection $s\mapsto(j_s,k_s)$ of $\mathbb{N}$ onto $\mathbb{N}\times\mathbb{N}$, and let $H$
be the real space $(\bigoplus_s\ell_2^{j_s})_{\ell^2}$, writing $x_{j,k}$ for the coordinate $x_s$
with $(j_s,k_s)=(j,k)$; its norm comes from the inner product
$\langle x,y\rangle=\sum_{j,k}\langle x_{j,k},y_{j,k}\rangle$. Put $r_k=2^k$ and choose finite
$r_k^{-2}$-nets $V_{j,k}$ in the unit sphere of $\ell_2^j$. Let $(L_n)$ enumerate the functionals
$L_{j,k,v}(x)=r_k\langle v,x_{j,k}\rangle$, $v\in V_{j,k}$, block by block in the order of $s$.
Then $(L_n)$ is eventually null on a dense subspace, and $\mathcal{E}(L)$ is proper and
$\boldsymbol{\Sigma}^0_2$ but not a P-ideal (Proposition 15.5 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
The nets exist because the unit sphere of $\ell_2^j$ is compact ({prf:ref}`thm-riesz-compact-ball`).
Finitely supported vectors form a dense subspace ({prf:ref}`lem-lp-sums-duality`(1)), and each
is killed by all but finitely many $L_n$. Let $W_j$ be the set of indices $n$ of the functionals
$L_{j,k,v}$ with first index $j$. For $1\leq i\leq j$ let $x^{j,i}$ have coordinates
$x^{j,i}_{j,k}=r_k^{-1}e_i$ for all $k$ and $0$ elsewhere; it lies in $H$ since
$\sum_kr_k^{-2}<\infty$, and $L_{j,k,v}(x^{j,i})=v_i$. A unit vector $v\in\ell_2^j$ has some
$|v_i|\geq j^{-1/2}$, so $W_j\subseteq\bigcup_{i\leq j}D_L(x^{j,i},j^{-1/2})$ and
$W_j\in\mathcal{E}(L)$. Let $B\subseteq F\cup\bigcup_{i\leq m}D_L(x^i,\varepsilon_i)$ with $F$
finite, and let $j>m$. For each $k$ there is a unit vector $w_k\in\ell_2^j$ orthogonal to
$x^1_{j,k},\dots,x^m_{j,k}$, and some $v_k\in V_{j,k}$ with $\|v_k-w_k\|\leq r_k^{-2}$; then
$|L_{j,k,v_k}(x^i)|=r_k|\langle v_k-w_k,x^i_{j,k}\rangle|\leq r_k^{-1}\|x^i\|\to0$ as $k\to\infty$.
So $W_j\setminus B$ is infinite. Hence $\mathcal{E}(L)$ is proper, and no member of it almost
contains every $W_j$, so it is not a P-ideal. Finally, by {prf:ref}`lem-lp-sums-duality`(3) the
closed unit ball of $H$ carries a compact topology for which every $L_n$ is continuous, and
{prf:ref}`lem-compact-witnesses`(1) with $Q_n=L_n$ and $c=C=1$ shows that $\mathcal{E}(L)$ is
$\boldsymbol{\Sigma}^0_2$.
:::

:::{prf:corollary} Lupini
:label: cor-non-p-increasing-projections

There are finite-rank projections $S_n$ on a separable real Banach space whose norm comes from an
inner product, with increasing ranges whose union is dense, such that each vector of a dense subspace is
fixed by all sufficiently late $S_n$, and $S_mS_n=S_n$ for $m\geq n$, but the error ideal of the
operators $I-S_n$ is proper and $\boldsymbol{\Sigma}^0_2$ and not a P-ideal; moreover
$S_mS_n\neq S_nS_m$ for some $m<n$ (Corollary 15.6 of {cite}`LupiniCriticalIdeals2026`).
:::

:::{prf:proof}
Let $H$ and $(L_n)$ be as in {prf:ref}`prop-non-p-operator-errors`, $H'=\mathbb{R}\oplus_2H$
({prf:ref}`prop-direct-sums-banach`), $e_0=(1,0)$, and $L_n(t,x)=L_n(x)$. Let $P_n$ be the
projection of $H'$ keeping $t$ and the coordinates $x_s$ of the blocks $s$ all of whose functionals
precede $L_n$, and setting the others to $0$; put $S_nz=P_nz+L_n(z)e_0$. As $P_ne_0=e_0$,
$L_nP_n=0$ and $L_n(e_0)=0$, we get $S_n^2=S_n$; $S_n$ fixes the finite-dimensional range of $P_n$
and maps into it, so it has that range. These ranges increase, so $S_mS_n=S_n$ for $m\geq n$, and
their union, $\mathbb{R}e_0$ plus the finitely supported vectors, is dense
({prf:ref}`lem-lp-sums-duality`(1)); finitely supported vectors are fixed by all late $S_n$. Now
$z-S_nz=(I-P_n)z-L_n(z)e_0$, where $(I-P_n)z$ has first component $0$, so
$\|z-S_nz\|^2=\|(I-P_n)z\|^2+|L_n(z)|^2$, and $\|(I-P_n)z\|\to0$ because every block is eventually
completed and the tails of $\sum_s\|x_s\|^2$ tend to $0$. Hence
$\{n:|L_n(z)|\geq\varepsilon\}\subseteq\{n:\|z-S_nz\|\geq\varepsilon\}$, and the latter set is
contained in $\{n:|L_n(z)|\geq\varepsilon/2\}$ up to a finite set; so the error ideal of the
$I-S_n$ equals that of the $L_n$ on $H$, and {prf:ref}`prop-non-p-operator-errors` applies.
An $r_k^{-2}$-net of a unit sphere has at least two points, since antipodal points are at distance
$2$. If $m<n$ index two different functionals of the same block, then $P_m=P_n$, so $S_nS_m=S_m$
while $S_mS_n=S_n$; and $S_m\neq S_n$ because $L_m\neq L_n$.
:::
