(sec-borel-complexity-critical-ideals)=
# Borel complexity of critical ideals

The critical ideal of an ideal Schauder basis with continuous coordinates is a
$\boldsymbol{\Sigma}^0_4$ ideal on $\mathbb{N}$, and it is either
$\boldsymbol{\Sigma}^0_2$-complete, $\boldsymbol{\Pi}^0_3$-complete, or
$\boldsymbol{\Sigma}^0_4$-complete ({prf:ref}`thm-critical-complexity-trichotomy`). For a
Schauder basis the critical ideal is $\mathrm{Fin}$, which is
$\boldsymbol{\Sigma}^0_2$-complete; some ideal Schauder basis has as its critical ideal a copy
of the density-zero ideal, which is $\boldsymbol{\Pi}^0_3$-complete
({prf:ref}`cor-polishable-critical-spectrum`). The class is decided by the sets whose finite
subsets can be covered by the error set of a single vector of small norm. The critical ideal is
$\boldsymbol{\Sigma}^0_2$ exactly when it contains all such sets for some bound on the norm
({prf:ref}`prop-fsigma-criterion`). Otherwise a choice of signs produces a vector of the bidual
whose error sets lie outside the critical ideal at every threshold
({prf:ref}`lem-singular-vectors`), and windows of this vector carry a copy of
$\mathrm{Fin}^{\omega}$ on finite cells ({prf:ref}`thm-bidual-dichotomy`): the critical ideal is
$\boldsymbol{\Sigma}^0_2$ exactly when it is a P$^+$-ideal, and a $\boldsymbol{\Sigma}^0_3$
critical ideal is $\boldsymbol{\Sigma}^0_2$ ({prf:ref}`thm-general-finite-cell-dichotomy` and
{prf:ref}`thm-sigma-three-collapse`). Covering widths on such sets then separate
$\boldsymbol{\Pi}^0_3$ from $\boldsymbol{\Sigma}^0_4$, through a copy of
$\mathrm{Fin}\otimes\mathrm{Fin}$ on finite cells ({prf:ref}`thm-bidual-width-sigma-four`). The
same methods give compatible $\boldsymbol{\Sigma}^0_2$ ideals for non-tall critical ideals and
reduce the question whether one Borel class contains a compatible ideal for every ideal Schauder
basis to the continuity of the coordinates ({prf:ref}`cor-question-11-5`), and they describe the
restrictions of critical ideals to positive sets ({prf:ref}`prop-hereditary-gap` and
{prf:ref}`cor-local-p-below-sigma-four`), the critical
ideals that are Polish subgroups, and the coefficient subgroups of bases
({prf:ref}`prop-coefficient-spectrum`).

Here $\mathbb{N}=\{1,2,\dots\}$, and the conventions and notation of
[](#sec-ideal-schauder-bases) are used: $[1,N]=\{1,\dots,N\}$; Banach spaces are real or
complex, with scalar field $\mathbb{F}$; operators are bounded linear maps; for a biorthogonal system
$\widehat{a}=(a_n,a_n^*)$ in a Banach space $X$, $S_n$, $R_n$, and $D(x,\varepsilon)$ are its partial
sums, remainders, and error sets ({prf:ref}`def-biorthogonal-system`),
$\mathcal{CR}(X,\widehat{a})$ is its critical ideal ({prf:ref}`def-ideal-schauder-basis`),
and $\mathcal{G}_m(\widehat{a})$ are its global covering width levels
({prf:ref}`def-error-ideal`). Ideals, P-ideals, tall ideals, restrictions
$\mathcal{I}\upharpoonright A$, and the topology of power sets are as in
{prf:ref}`def-ideal-countable-set`, the ideals $\mathrm{Fin}^{\omega}$ and
$\mathrm{Fin}\otimes\mathrm{Fin}$ are taken on $\mathbb{N}\times\mathbb{N}$, with the rows $a_i$ of
$a\subseteq\mathbb{N}\times\mathbb{N}$, as in {prf:ref}`def-fin-ideals`, and complexity
classes and the classes $D(\boldsymbol{\Pi}^0_\xi)$ are as in
{prf:ref}`def-cc-complexity-class`. Several results of
[](#sec-ideals-natural-numbers), such as {prf:ref}`thm-mazur-fsigma`
and {prf:ref}`thm-solecki-analytic-p-ideals`, are stated for ideals on $\{0,1,2,\dots\}$, following the
conventions of the area of mathematical logic. A bijection between countably infinite sets $M$ and $M'$ induces a homeomorphism of
$\mathcal{P}(M)$ onto $\mathcal{P}(M')$ that is an isomorphism of the groups
$(\mathcal{P}(M),\triangle)$ and $(\mathcal{P}(M'),\triangle)$, where $\triangle$ is symmetric
difference, and that preserves inclusion and finiteness; so it carries ideals, proper ideals,
P-ideals, P$^+$-ideals, finite-cell schemes, Polish subgroups, analytic sets, and the Borel classes
of each space to those of the other, and lower semicontinuous submeasures to lower semicontinuous
submeasures. Through the bijection $n\mapsto n-1$, and through bijections onto other countably
infinite sets, those results are applied here without further comment.

This page contains:

- [](#sec-bcc-finite-windows): the finite-window description of the width levels of a
  finite-dimensional decomposition, and the $\boldsymbol{\Sigma}^0_2$ criterion by the compact
  families $\mathcal{K}_\varepsilon$ and the ideals $\mathcal{J}_\varepsilon$;
- [](#sec-bcc-compatible-ideals): compatible $\boldsymbol{\Sigma}^0_2$ ideals, and
  compatible ideals in one Borel class;
- [](#sec-bcc-bidual-dichotomy): bidual error sets of nested finite-rank projections,
  singular vectors, and the finite-cell dichotomy: a critical ideal with continuous coordinates is
  $\boldsymbol{\Sigma}^0_2$ exactly when it is a P$^+$-ideal, and otherwise it carries a copy of
  $\mathrm{Fin}^{\omega}$ on finite cells and is not $\boldsymbol{\Sigma}^0_3$;
- [](#sec-bcc-trichotomy): localised width growth, the trichotomy between
  $\boldsymbol{\Sigma}^0_2$-complete, $\boldsymbol{\Pi}^0_3$-complete, and
  $\boldsymbol{\Sigma}^0_4$-complete critical ideals, the exclusion of the class
  $D(\boldsymbol{\Pi}^0_2)$, and critical ideals contained in no proper $\boldsymbol{\Sigma}^0_2$
  ideal;
- [](#sec-bcc-positive-restrictions): restrictions of critical ideals to positive sets,
  and positive sets on which the restriction of a $\boldsymbol{\Pi}^0_3$ critical ideal is an analytic
  P-ideal;
- [](#sec-bcc-polish-subgroups): critical ideals that are Polish subgroups, and the
  complexity classes of coefficient subgroups.

(sec-bcc-finite-windows)=
## Finite windows and a $\boldsymbol{\Sigma}^0_2$ criterion

For a finite-dimensional decomposition, covering a set by the error sets of finitely many vectors
can be tested on finite windows of blocks, where only finite-dimensional spaces are involved. This
gives an explicit $\boldsymbol{\Sigma}^0_4$ description of the critical ideal.

:::{prf:proposition} Finite windows and width levels
:label: prop-fdd-finite-window

Let $(X_k)$ be an FDD of a Banach space $X$ with nonzero spaces and maps $P_k$, let
$\widehat{a}$ be the concatenation of ordered bases $(e_{k,1},\dots,e_{k,d_k})$ of the spaces $X_k$
as in {prf:ref}`def-finite-dimensional-decomposition`, with critical ideal $\mathcal{C}$, and
identify $n=D_{k-1}+r$, for $1\leq r\leq d_k$, with the pair $(k,r)$. For $1\leq r\leq d_k$ let
$R_{k,r}=\mathrm{id}_{X_k}-\sum_{s\leq r}e_{k,s}^*(\cdot)e_{k,s}$ be the local remainders on
$X_k$. For $A\subseteq\mathbb{N}$, $m\geq1$, and integers $1\leq p\leq q$ put

$$
\begin{aligned}
\gamma_m(A;[p,q])=\inf\Bigl\{&\max_{i\leq m}\|x_i\|:x_1,\dots,x_m\in X_p+\dots+X_q,\\
&\max_{i\leq m}\|R_{k,r}P_kx_i\|\geq1\text{ for }(k,r)\in A\text{ with }p\leq k\leq q\Bigr\},
\end{aligned}
$$

with $\inf\varnothing=\infty$, and let $\mathcal{W}_m$ be the family of sets $A\subseteq\mathbb{N}$
for which there are $x_1,\dots,x_m\in X$ and $K\in\mathbb{N}$ with
$\max_{i\leq m}\|R_{k,r}P_kx_i\|\geq1$ for every $(k,r)\in A$ with $k\geq K$.

1. $A\in\mathcal{W}_m$ if and only if
   $\lim_{N\to\infty}\sup\{\gamma_m(A;[p,q]):N\leq p\leq q\}=0$.
2. $\mathcal{W}_m=\mathcal{G}_m(\widehat{a})$ for every $m$, and
   $\mathcal{C}=\bigcup_{m\geq1}\mathcal{W}_m$.
3. Every $\mathcal{W}_m$ is $\boldsymbol{\Pi}^0_3$, and $\mathcal{C}$ is
   $\boldsymbol{\Sigma}^0_4$.
:::

:::{prf:proof}
Put $Q_N=P_1+\dots+P_N$, with $Q_0=0$, and $\tau_N(x)=\|x-Q_Nx\|$, so that $\tau_N(x)\to0$ for
every $x\in X$. The operators $Q_N$ are bounded ({prf:ref}`lem-fdd-projections-bounded`) and
$\sup_N\|Q_Nx\|<\infty$ for every $x$, so $K_0=\sup_N\|Q_N\|$ is finite by the uniform boundedness
principle ({prf:ref}`thm-uniform-boundedness`). By uniqueness of the expansions, $P_kP_l=P_k$ if
$k=l$ and $P_kP_l=0$ otherwise. Hence for $p\leq q$ the operator $P_{[p,q]}=Q_q-Q_{p-1}$ maps $X$
into $X_p+\dots+X_q$, has norm at most $2K_0$, satisfies $P_kP_{[p,q]}=P_k$ for $p\leq k\leq q$,
and satisfies $P_{[p,q]}Q_{N-1}=0$ for $N\leq p$.

(1) Let $x_1,\dots,x_m$ and $K$ witness $A\in\mathcal{W}_m$. For $K\leq N\leq p\leq q$ the vectors
$P_{[p,q]}x_i$ lie in $X_p+\dots+X_q$ and satisfy the constraints defining $\gamma_m(A;[p,q])$,
since $R_{k,r}P_kP_{[p,q]}x_i=R_{k,r}P_kx_i$ for $p\leq k\leq q$. Their norms are
$\|P_{[p,q]}(x_i-Q_{N-1}x_i)\|\leq2K_0\tau_{N-1}(x_i)$. So the supremum in (1) is at most
$2K_0\max_i\tau_{N-1}(x_i)$, which tends to $0$. Conversely suppose that the supremum $g(N)$, which
is nonincreasing in $N$, tends to $0$, and choose $N_1<N_2<\cdots$ with $g(N_j)<2^{-j}$. Then
$\gamma_m(A;[N_j,N_{j+1}-1])<2^{-j}$, so there are $x_1^j,\dots,x_m^j\in X_{N_j}+\dots+X_{N_{j+1}-1}$
of norm less than $2^{-j}$ with $\max_i\|R_{k,r}P_kx_i^j\|\geq1$ for $(k,r)\in A$ and
$N_j\leq k<N_{j+1}$. The series $x_i=\sum_jx_i^j$ converge. Since $P_k$ is bounded and
$P_kx_i^{j'}=0$ unless $N_{j'}\leq k<N_{j'+1}$, we have $P_kx_i=P_kx_i^j$ for $N_j\leq k<N_{j+1}$.
Hence $\max_i\|R_{k,r}P_kx_i\|\geq1$ for every $(k,r)\in A$ with $k\geq N_1$, and
$A\in\mathcal{W}_m$.

(2) For $n=(k,r)$ we have $S_nx=Q_{k-1}x+P_kx-R_{k,r}P_kx$, so
$R_nx=R_{k,r}P_kx+(x-Q_kx)$ and $\bigl|\|R_nx\|-\|R_{k,r}P_kx\|\bigr|\leq\tau_k(x)$. Let
$x_1,\dots,x_m$ and $K$ witness $A\in\mathcal{W}_m$, and choose $K_1\geq K$ with
$\tau_k(x_i)\leq1/2$ for $k\geq K_1$ and all $i$. Then $\max_i\|R_n(2x_i)\|\geq1$ for every
$n=(k,r)\in A$ with $k\geq K_1$; as the blocks are finite, only finitely many $n$ have $k<K_1$, so
the vectors $2x_i$ cover $A$ and $A\in\mathcal{G}_m(\widehat{a})$. Conversely, if
$x_1,\dots,x_m$ cover $A$, with $\max_i\|R_nx_i\|\geq1$ for $n\in A\setminus F$ and $F$ finite,
choose $K_1$ larger than the blocks meeting $F$ with $\tau_k(x_i)\leq1/2$ for $k\geq K_1$; then
$\max_i\|R_{k,r}P_k(2x_i)\|\geq1$ for $(k,r)\in A$ with $k\geq K_1$, and $A\in\mathcal{W}_m$. By
{prf:ref}`prop-nontall-fdd` the concatenation has continuous coordinates and is an ideal
Schauder basis, so $\mathcal{C}$ is the error ideal of its remainders
({prf:ref}`lem-continuous-coordinates`(1)), and $\mathcal{C}=\bigcup_m\mathcal{G}_m(\widehat{a})$
by {prf:ref}`lem-global-width-levels`(3).

(3) For fixed $m$, $p$, and $q$, $\gamma_m(A;[p,q])$ depends only on the intersection of $A$ with
the finite set of pairs $(k,r)$ with $p\leq k\leq q$, so $\{A:\gamma_m(A;[p,q])\leq t\}$ is clopen.
By (1),

$$
\mathcal{W}_m=\bigcap_{l\geq1}\ \bigcup_{N\geq1}\ \bigcap_{N\leq p\leq q}\{A:\gamma_m(A;[p,q])\leq2^{-l}\},
$$

which is $\boldsymbol{\Pi}^0_3$, and $\mathcal{C}=\bigcup_m\mathcal{W}_m$ is
$\boldsymbol{\Sigma}^0_4$ ({prf:ref}`prop-hierarchy-closure`).
:::

:::{prf:corollary} Critical ideals that are not tall
:label: cor-nontall-sigma-four

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space whose
critical ideal $\mathcal{C}$ is not tall. Then $\widehat{a}$ is the concatenation of ordered bases
of the spaces of an FDD given by {prf:ref}`prop-nontall-fdd`; consequently its global covering
width levels are the families $\mathcal{W}_m$ of {prf:ref}`prop-fdd-finite-window` for this
FDD, and $\mathcal{C}$ is $\boldsymbol{\Sigma}^0_4$.
Compare {prf:ref}`cor-critical-ideal-sigma-four`, which gives the bound
$\boldsymbol{\Sigma}^0_4$ for all ideal Schauder bases with continuous coordinates.
:::

:::{prf:proof}
Let $n_1<n_2<\cdots$ and $X_k=\operatorname{span}\{a_n:n_{k-1}<n\leq n_k\}$, with $n_0=0$, be as in
{prf:ref}`prop-nontall-fdd`. By biorthogonality the vectors $a_n$, $n_{k-1}<n\leq n_k$, form
an ordered basis $(e_{k,1},\dots,e_{k,d_k})$ of the nonzero space $X_k$, with
$e_{k,r}=a_{n_{k-1}+r}$, $d_k=n_k-n_{k-1}$, and dual functionals the restrictions of the
$a_{n_{k-1}+r}^*$ to $X_k$. Since $x=\sum_k(S_{n_k}-S_{n_{k-1}})x$ with
$(S_{n_k}-S_{n_{k-1}})x\in X_k$, uniqueness of the expansions gives $P_k=S_{n_k}-S_{n_{k-1}}$, and
then $e_{k,r}^*(P_kx)=a_{n_{k-1}+r}^*(x)$. So the concatenation of these ordered bases is
$\widehat{a}$, with $D_k=n_k$, and {prf:ref}`prop-fdd-finite-window` applies.
:::

The next criterion characterises the critical ideals that are $\boldsymbol{\Sigma}^0_2$. It holds
for error ideals of operators eventually null on a dense subspace, in the generality of
[](#sec-isb-borel-bounds).

:::{prf:proposition} $\boldsymbol{\Sigma}^0_2$ criterion by compact families
:label: prop-fsigma-criterion

Let $X$ and $Y$ be Banach spaces and $R_n\colon X\to Y$ ($n\geq1$) operators eventually null on a
dense subspace, with error ideal $\mathcal{E}=\mathcal{E}(R)$. For a finite set
$E\subseteq\mathbb{N}$ put
$c_1(E)=\inf\{\|x\|:x\in X,\ \|R_nx\|\geq1\text{ for every }n\in E\}$, with $\inf\varnothing=\infty$,
and for $\varepsilon>0$ put

$$
\mathcal{K}_\varepsilon=\{A\subseteq\mathbb{N}:c_1(E)\leq\varepsilon\text{ for every finite }E\subseteq A\};
$$

let $\mathcal{K}_\varepsilon^{\vee r}$ be the family of unions of $r$ members of
$\mathcal{K}_\varepsilon$, and $\mathcal{J}_\varepsilon$ the ideal generated by
$\mathcal{K}_\varepsilon$ and $\mathrm{Fin}$. Every $\mathcal{K}_\varepsilon$ is closed and closed
under subsets, every $\mathcal{K}_\varepsilon^{\vee r}$ is closed,

$$
\mathcal{J}_\varepsilon=\{A\subseteq\mathbb{N}:A\setminus[1,t]\in\mathcal{K}_\varepsilon^{\vee r}\text{ for some }r\geq1\text{ and }t\geq0\}
$$

is $\boldsymbol{\Sigma}^0_2$, and $\mathcal{E}\subseteq\mathcal{J}_\varepsilon$ for every
$\varepsilon>0$. The following are equivalent:

1. $\mathcal{E}$ is $\boldsymbol{\Sigma}^0_2$;
2. $\mathcal{K}_\varepsilon\subseteq\mathcal{E}$ for some $\varepsilon>0$;
3. $\mathcal{E}=\mathcal{J}_\varepsilon$ for some $\varepsilon>0$.

Every $\boldsymbol{\Sigma}^0_2$ ideal containing $\mathcal{E}$ contains $\mathcal{J}_\varepsilon$ for
some $\varepsilon>0$; thus $\bigcap_{\varepsilon>0}\mathcal{J}_\varepsilon$ is the intersection of
all $\boldsymbol{\Sigma}^0_2$ ideals containing $\mathcal{E}$. The remainders of an ideal Schauder
basis with continuous coordinates are operators eventually null on a dense subspace, whose error
ideal is the critical ideal ({prf:ref}`lem-continuous-coordinates`), so all this applies to
critical ideals.
:::

:::{prf:proof}
If $A\notin\mathcal{K}_\varepsilon$, some finite $E\subseteq A$ has $c_1(E)>\varepsilon$, and the
clopen set $\{B:E\subseteq B\}$ contains $A$ and is disjoint from $\mathcal{K}_\varepsilon$; so
$\mathcal{K}_\varepsilon$ is closed, and it is closed under subsets by definition. The map
$(B_1,\dots,B_r)\mapsto B_1\cup\dots\cup B_r$ is continuous, so $\mathcal{K}_\varepsilon^{\vee r}$,
the image of the compact set $\mathcal{K}_\varepsilon^r$, is compact, hence closed; it is closed
under subsets, as $\mathcal{K}_\varepsilon$ is. Since $c_1(\varnothing)=0$, the empty set belongs
to $\mathcal{K}_\varepsilon$, and the members of $\mathcal{J}_\varepsilon$ are the sets contained in
$F\cup B_1\cup\dots\cup B_r$ for a finite set $F$, some $r\geq1$, and $B_i\in\mathcal{K}_\varepsilon$.
If $F\subseteq[1,t]$, such a set $A$ has $A\setminus[1,t]\in\mathcal{K}_\varepsilon^{\vee r}$;
conversely, a set $A$ with $A\setminus[1,t]\in\mathcal{K}_\varepsilon^{\vee r}$ is contained in
$[1,t]$ and $r$ members of $\mathcal{K}_\varepsilon$. This is the displayed formula, and each
family $\{A:A\setminus[1,t]\in\mathcal{K}_\varepsilon^{\vee r}\}$ is closed, as the preimage of a
closed set under the continuous map $A\mapsto A\setminus[1,t]$; so $\mathcal{J}_\varepsilon$ is
$\boldsymbol{\Sigma}^0_2$ ({prf:ref}`prop-hierarchy-closure`).

For $\mathcal{E}\subseteq\mathcal{J}_\varepsilon$ it suffices to treat the error sets, and since
$D_R(x,\delta)=D_R(x/\delta,1)$, a set $A=D_R(x,1)$. Let $D$ be a dense subspace on which the
$R_n$ are eventually null; choose $d\in D$ with $\|x-d\|\leq\varepsilon$ and $n_0$ with $R_nd=0$
for $n\geq n_0$, and put $z=x-d$. Then $\|z\|\leq\varepsilon$ and $R_nz=R_nx$ for $n\geq n_0$, so
every finite $E\subseteq A\cap[n_0,\infty)$ has $c_1(E)\leq\varepsilon$, that is,
$A\setminus[1,n_0-1]\in\mathcal{K}_\varepsilon$, and $A\in\mathcal{J}_\varepsilon$.

If $\mathcal{K}_\varepsilon\subseteq\mathcal{E}$, then $\mathcal{J}_\varepsilon\subseteq\mathcal{E}$,
as $\mathcal{E}$ is an ideal, so $\mathcal{E}=\mathcal{J}_\varepsilon$; thus (2) implies (3), and
(3) implies (1) because $\mathcal{J}_\varepsilon$ is $\boldsymbol{\Sigma}^0_2$. The implication from
(1) to (2) is the case $\mathcal{J}=\mathcal{E}$ of the next assertion.

Let $\mathcal{J}$ be a $\boldsymbol{\Sigma}^0_2$ ideal with $\mathcal{E}\subseteq\mathcal{J}$.
Mazur's theorem ({prf:ref}`thm-mazur-fsigma`) gives a submeasure $\varphi$ on $\mathbb{N}$ with
$\varphi(B)=\lim_N\varphi(B\cap[1,N])$ for every $B$ and $\mathcal{J}=\{B:\varphi(B)<\infty\}$
({prf:ref}`def-lsc-submeasure`). Suppose that $\sup\{\varphi(A):A\in\mathcal{K}_\varepsilon\}=\infty$
for every $\varepsilon>0$. For $M\in\mathbb{N}$ let

$$
U_M=\{x\in X:\varphi(\{n:\|R_nx\|>1/2\})>M\}.
$$

If $x\in U_M$, lower semicontinuity gives $N$ such that $E=\{n\leq N:\|R_nx\|>1/2\}$ has
$\varphi(E)>M$; the set of $x'$ with $\|R_nx'\|>1/2$ for every $n\in E$ is open, contains $x$, and
lies in $U_M$, by monotonicity. So $U_M$ is open. It is dense: let $y\in X$ and $\delta>0$. Choose
$\varepsilon<\delta$ and $A\in\mathcal{K}_\varepsilon$ with $\varphi(A)>2M$, then, by lower
semicontinuity, a finite $E\subseteq A$ with $\varphi(E)>2M$, and, as $c_1(E)\leq\varepsilon<\delta$,
a vector $x_E$ with $\|x_E\|<\delta$ and $\|R_nx_E\|\geq1$ for $n\in E$. For $n\in E$,
$2\leq2\|R_nx_E\|\leq\|R_n(y+x_E)\|+\|R_n(y-x_E)\|$, so $E$ is contained in the union of
$\{n:\|R_n(y+x_E)\|>1/2\}$ and $\{n:\|R_n(y-x_E)\|>1/2\}$, and by subadditivity one of the vectors
$y\pm x_E$, both at distance less than $\delta$ from $y$, lies in $U_M$. By the Baire category
theorem ({prf:ref}`thm-baire-category`) some $x$ lies in every $U_M$. Then
$\varphi(\{n:\|R_nx\|>1/2\})=\infty$, although this set is contained in
$D_R(x,1/2)\in\mathcal{E}\subseteq\mathcal{J}$, a contradiction. Hence $\varphi$ is bounded on some
$\mathcal{K}_\varepsilon$, so $\mathcal{K}_\varepsilon\subseteq\mathcal{J}$ and
$\mathcal{J}_\varepsilon\subseteq\mathcal{J}$. Every $\mathcal{J}_\varepsilon$ is a
$\boldsymbol{\Sigma}^0_2$ ideal containing $\mathcal{E}$, which gives the last assertion.
:::

The criterion uses only the completeness of $X$, the continuity of the $R_n$, and the dense subspace
on which they eventually vanish. For critical ideals with continuous coordinates,
{prf:ref}`thm-sigma-three-collapse` below shows that already a $\boldsymbol{\Sigma}^0_3$ critical
ideal contains some $\mathcal{K}_\varepsilon$.

(sec-bcc-compatible-ideals)=
## Compatible ideals

:::{prf:proposition} Compatible $\boldsymbol{\Sigma}^0_2$ ideals
:label: prop-compatible-fsigma

Let $\widehat{a}$ be an ideal Schauder basis of a Banach space $X$, with critical ideal
$\mathcal{C}$. Every ideal compatible with $\widehat{a}$ contains $\mathcal{C}$, and if
$\widehat{a}$ has continuous coordinates, every proper ideal containing $\mathcal{C}$ is compatible
with $\widehat{a}$. If $\widehat{a}$ has continuous coordinates and $\mathcal{C}$ is not tall, then
there is $\varepsilon_0>0$ such that for $0<\varepsilon\leq\varepsilon_0$ the ideal
$\mathcal{J}_\varepsilon$ of {prf:ref}`prop-fsigma-criterion`, for the remainders of
$\widehat{a}$, is a proper $\boldsymbol{\Sigma}^0_2$ ideal containing $\mathcal{C}$, and hence is
compatible with $\widehat{a}$.
:::

:::{prf:proof}
The first two assertions are {prf:ref}`lem-continuous-coordinates`(1) and (3). Suppose that the
coordinates are continuous and that $\mathcal{C}$ is not tall. There is an infinite set $B$ with
no infinite subset in $\mathcal{C}$, so $B\cap C$ is finite for every $C\in\mathcal{C}$. Every error
set $D(x,\delta)$ belongs to $\mathcal{C}$, so $\|R_nx\|\to0$ as $n\to\infty$ in $B$, and
$\sup_{n\in B}\|R_nx\|<\infty$ for every $x$. By the uniform boundedness principle
({prf:ref}`thm-uniform-boundedness`) there is $M\geq1$ with $\|R_n\|\leq M$ for $n\in B$. Put
$\varepsilon_0=1/(2M)$ and let $0<\varepsilon\leq\varepsilon_0$. If $n\in B$, then every $x$ with
$\|R_nx\|\geq1$ has $\|x\|\geq1/M>\varepsilon$, so $c_1(\{n\})>\varepsilon$, in the notation of
{prf:ref}`prop-fsigma-criterion`; hence every member of $\mathcal{K}_\varepsilon$ is
disjoint from $B$. By the formula for $\mathcal{J}_\varepsilon$ in
{prf:ref}`prop-fsigma-criterion`, every member of $\mathcal{J}_\varepsilon$ meets $B$ in a
finite set, so $B\notin\mathcal{J}_\varepsilon$ and $\mathcal{J}_\varepsilon$ is proper. It is
$\boldsymbol{\Sigma}^0_2$ and contains $\mathcal{C}$ by {prf:ref}`prop-fsigma-criterion`, and
it is compatible with $\widehat{a}$ by the first part.
:::

For a basis with continuous coordinates, a proper ideal is thus compatible exactly when it
contains the critical ideal. For real scalars, the filter
$\{\mathbb{N}\setminus A:A\in\mathcal{C}\}$ dual to the critical ideal of an ideal Schauder
basis is the smallest compatible filter, which is generated by the complements of the error
sets. Since $A\mapsto\mathbb{N}\setminus A$ is a homeomorphism of $\mathcal{P}(\mathbb{N})$, a
filter and its dual ideal lie in the same Borel classes. {prf:ref}`prop-compatible-fsigma` and
the next corollary therefore bear on two questions: whether there is a Borel class containing,
for every ideal Schauder basis, an ideal compatible with it, and what is the least complexity of
a Borel filter compatible with a filter basis with continuous coordinates.

:::{prf:corollary} Compatible ideals in one Borel class
:label: cor-question-11-5

The following are equivalent:

1. there are $1\leq\xi<\omega_1$ and a class $\Gamma$, equal to $\boldsymbol{\Sigma}^0_\xi$ or
   to $\boldsymbol{\Pi}^0_\xi$, such that every ideal Schauder basis of every Banach space is
   compatible with some ideal in $\Gamma$;
2. every ideal Schauder basis of every Banach space has continuous coordinates;
3. every ideal Schauder basis of every Banach space is compatible with some
   $\boldsymbol{\Sigma}^0_4$ ideal.

Every ideal Schauder basis with continuous coordinates whose critical ideal is not tall is
compatible with some $\boldsymbol{\Sigma}^0_2$ ideal.
:::

:::{prf:proof}
Suppose (1), and let $\widehat{a}$ be an ideal Schauder basis compatible with an ideal
$\mathcal{I}\in\Gamma$. Then $\mathcal{I}$ is proper, by the definition of compatibility, and Borel,
hence analytic ({prf:ref}`prop-analytic-closure`), so the coordinates of $\widehat{a}$ are
continuous by {prf:ref}`thm-analytic-ideal-continuity`. Thus (1) implies (2). If the coordinates
of an ideal Schauder basis are continuous, its critical ideal is $\boldsymbol{\Sigma}^0_4$
({prf:ref}`cor-critical-ideal-sigma-four`) and compatible with it
({prf:ref}`lem-continuous-coordinates`(1)); thus (2) implies (3), and (3) implies (1) with
$\Gamma=\boldsymbol{\Sigma}^0_4$. The last assertion is part of
{prf:ref}`prop-compatible-fsigma`.
:::

Thus one Borel class contains, for every ideal Schauder basis, an ideal compatible with it if
and only if no ideal Schauder basis has a discontinuous coordinate functional; in that case the
class $\boldsymbol{\Sigma}^0_4$ works. Here ideal Schauder bases are understood in the sense of
{prf:ref}`def-ideal-schauder-basis`, with unique coefficients; elsewhere an
$\mathcal{I}$-Schauder basis is also defined by the convergence of the partial sums alone. For
bases with continuous coordinates and non-tall critical ideals the least class is
$\boldsymbol{\Sigma}^0_2$, since compatible ideals are proper and no proper ideal is
$\boldsymbol{\Pi}^0_2$ ({prf:ref}`prop-proper-ideal-not-gdelta`). For bases with continuous
coordinates the filter dual to the critical ideal is $\boldsymbol{\Sigma}^0_4$, by
{prf:ref}`cor-critical-ideal-sigma-four`.

(sec-bcc-bidual-dichotomy)=
## Bidual witnesses and the finite-cell dichotomy

The partial sums of an ideal Schauder basis with continuous coordinates are finite-rank projections
that compose like the partial sums of a series, and so are those of the bases obtained by grouping
consecutive coordinates. The arguments of this section use only these properties.

:::{prf:definition} Nested projections and bidual error sets
:label: def-bidual-error-sets

Let $X$ be a Banach space, regarded as a subspace of its bidual $X^{**}$ as in
{prf:ref}`def-bidual`. A
sequence $(P_n)_{n\geq1}$ of finite-rank operators on $X$ is a *nested sequence of finite-rank
projections* if $P_mP_n=P_{\min(m,n)}$ for all $m,n\geq1$; in particular $P_n^2=P_n$. It is
*eventually the identity on a dense subspace* if there is a dense linear subspace
$D\subseteq X$ such that for every $d\in D$ one has $P_nd=d$ for all sufficiently large $n$. Its
*remainders* are the operators $R_n=I-P_n$, with error sets $D_R(x,\varepsilon)$ and error
ideal $\mathcal{E}(R)$ as in {prf:ref}`def-error-ideal`. With the bidual operators
$P_n^{**}$ and $R_n^{**}=I-P_n^{**}$ on $X^{**}$ ({prf:ref}`def-adjoint`), the *bidual
error sets* are

$$
D^{**}(w,\delta)=\{n\in\mathbb{N}:\|R_n^{**}w\|\geq\delta\}\qquad(w\in X^{**},\ \delta>0).
$$

For a biorthogonal system with continuous coordinates and $P_n=S_n$ we write
$S_n^{**}$, $R_n^{**}$, and $D^{**}(w,\delta)$ accordingly.
:::

:::{prf:lemma}
:label: lem-nested-projections

Let $X$ be a Banach space.

1. Let $P$ be a finite-rank operator on $X$. Then $Px=\sum_{k\leq r}f_k(x)y_k$ for some
   $f_k\in X^*$ and $y_k\in X$, and for every such representation
   $P^{**}w=\sum_{k\leq r}w(f_k)y_k$ for $w\in X^{**}$; so
   $P^{**}$ maps $X^{**}$ into $X$, restricts to $P$ on $X$, and is continuous from the weak*
   topology of $X^{**}$ to the norm topology of $X$.
2. Let $(P_n)$ be a nested sequence of finite-rank projections on $X$ that is eventually the
   identity on a dense subspace $D$. Then $P_m^{**}P_n^{**}=P_{\min(m,n)}^{**}$ and
   $P_mP_n^{**}w=P_{\min(m,n)}^{**}w$ for all $m,n$ and $w\in X^{**}$, the remainders $R_n$ are
   operators eventually null on $D$, and $X$ is separable.
3. Let $\widehat{a}$ be a biorthogonal system with continuous coordinates in $X$. Then $(S_n)$
   is a nested sequence of finite-rank projections, every vector of
   $\operatorname{span}\{a_j\}$ is fixed by all but finitely many $S_n$, and for $w\in X^{**}$ one
   has $S_n^{**}w=\sum_{j\leq n}w(a_j^*)a_j$. If $\widehat{a}$ is an ideal Schauder
   basis, then $(S_n)$ is eventually the identity on the dense subspace
   $\operatorname{span}\{a_j\}$, and the error ideal of its remainders is the critical ideal of
   $\widehat{a}$.
:::

:::{prf:proof}
(1) Let $y_1,\dots,y_r$ be a basis of the range of $P$ and $\phi_1,\dots,\phi_r$ the coordinate
functionals of this basis on the range, which are continuous since all norms on a
finite-dimensional space are equivalent ({prf:ref}`thm-finite-dimensional-norms`); with
$f_k=\phi_k\circ P\in X^*$ we have $Px=\sum_kf_k(x)y_k$. Now fix any such representation. For
$g\in X^*$, $P^*g=g\circ P=\sum_kg(y_k)f_k$ ({prf:ref}`def-adjoint`), so

$$
(P^{**}w)(g)=w(P^*g)=\sum_kg(y_k)w(f_k),
$$

which is the value at $g$ of
$\sum_kw(f_k)y_k\in X\subseteq X^{**}$ ({prf:ref}`def-bidual`). For $w=x\in X$ this vector is
$Px$. Each map $w\mapsto w(f_k)$ is weak* continuous ({prf:ref}`def-weak-star-topology`), so
$w\mapsto P^{**}w$ is continuous from the weak* topology to the norm topology.

(2) By {prf:ref}`prop-adjoint-properties`, $(P_mP_n)^{**}=P_m^{**}P_n^{**}$, which gives the
first identity; as $P_n^{**}w\in X$ and $P_m^{**}$ restricts to $P_m$ on $X$, by (1),
$P_mP_n^{**}w=P_m^{**}P_n^{**}w=P_{\min(m,n)}^{**}w$. For $d\in D$, $R_nd=d-P_nd=0$ for all large
$n$. Every $d\in D$ lies in the range of some $P_n$, as $d=P_nd$ for large $n$; so $D$ lies in a
union of countably many finite-dimensional subspaces, which has a countable dense subset, and $X$,
the closure of $D$, is separable.

(3) The operators $S_n=\sum_{j\leq n}a_j^*(\cdot)a_j$ have finite rank and, by biorthogonality,
$S_mS_nx=\sum_{j\leq m}\sum_{i\leq n}a_i^*(x)a_j^*(a_i)a_j=\sum_{j\leq\min(m,n)}a_j^*(x)a_j$; if $d$
is a combination of $a_1,\dots,a_N$, then $S_nd=d$ for $n\geq N$. The formula for $S_n^{**}$ is (1).
If $\widehat{a}$ is an ideal Schauder basis, $\operatorname{span}\{a_j\}$ is dense and the critical
ideal is the error ideal of the remainders, by {prf:ref}`lem-continuous-coordinates`(2) and (1).
:::

:::{prf:proposition} Bidual witnesses
:label: prop-bidual-witnesses

Let $(P_n)$ be a nested sequence of finite-rank projections on a Banach space $X$ that is
eventually the identity on a dense subspace, with remainders $R_n$ and error ideal $\mathcal{E}$,
and let $\mathcal{K}_\varepsilon$ be as in {prf:ref}`prop-fsigma-criterion` for the operators
$R_n$.

1. If $0<\varepsilon<1/2$ and $A\in\mathcal{K}_\varepsilon$ is infinite, then
   $A\subseteq D^{**}(w,1-2\varepsilon)$ for some $w\in X^{**}$ with $\|w\|\leq\varepsilon$.
2. If $\varepsilon>0$, $w\in X^{**}$, $\|w\|\leq\varepsilon$, and $0<\delta<1$, then
   $D^{**}(w,1)\in\mathcal{K}_{\varepsilon/\delta}$.
3. $\mathcal{E}$ is $\boldsymbol{\Sigma}^0_2$ if and only if there is $\varepsilon_0>0$ such that
   $D^{**}(w,1)\in\mathcal{E}$ for every $w\in X^{**}$ with $\|w\|\leq\varepsilon_0$.

By {prf:ref}`lem-nested-projections` this applies to the partial sums of an ideal Schauder basis
with continuous coordinates, with $\mathcal{E}$ its critical ideal.
:::

:::{prf:proof}
(1) For every finite nonempty $E\subseteq A$, as $c_1(E)\leq\varepsilon$, choose $v_E\in X$ with
$\|v_E\|<\varepsilon+1/|E|$ and $\|R_nv_E\|\geq1$ for $n\in E$. For a finite set $E\subseteq A$ let
$C_E$ be the weak* closure in $X^{**}$ of $\{v_F:E\subseteq F\subseteq A,\ F\text{ finite nonempty}\}$.
These sets are nonempty, since $A$ is infinite, and lie in the closed ball of radius $\varepsilon+1$,
which is weak* compact ({prf:ref}`thm-banach-alaoglu`) and weak* closed
({prf:ref}`thm-mazur`); since $C_{E_1}\cap C_{E_2}\supseteq C_{E_1\cup E_2}$, they have the finite
intersection property, so some $w$ lies in all of them. If $|E|\geq l$, then $C_E$ lies in the weak*
closed ball of radius $\varepsilon+1/l$; hence $\|w\|\leq\varepsilon$. Fix $n\in A$ and $l\geq1$, and
let $E\ni n$ be finite with $|E|\geq l$. For finite $F\supseteq E$,
$\|P_nv_F\|\geq\|R_nv_F\|-\|v_F\|\geq1-\varepsilon-1/l$. The set of $u\in X^{**}$ with
$\|P_n^{**}u\|\geq1-\varepsilon-1/l$ is weak* closed, since $P_n^{**}$ is continuous from the weak*
topology to the norm topology, and it contains every such $v_F$, since $P_n^{**}$ restricts to $P_n$
({prf:ref}`lem-nested-projections`(1)); so it contains $C_E$ and $w$. Hence
$\|P_n^{**}w\|\geq1-\varepsilon$ and $\|R_n^{**}w\|\geq\|P_n^{**}w\|-\|w\|\geq1-2\varepsilon$.

(2) We may assume $w\neq0$. Let $E\subseteq D^{**}(w,1)$ be finite. The set
$U=\{u\in X^{**}:\|R_n^{**}u\|>\delta\text{ for every }n\in E\}$ is weak* open, because $R_n^{**}$ is
the adjoint of $R_n^*$ and so weak* continuous ({prf:ref}`prop-weak-continuity-operators`),
and closed balls of $X^{**}$ are weak* closed ({prf:ref}`thm-mazur`); and $w\in U$. By
Goldstine's theorem ({prf:ref}`thm-goldstine`) there is $x\in X$ with $\|x\|\leq\|w\|$ and
$x\in U$. Since $R_n^{**}$ restricts to $R_n$ on $X$ ({prf:ref}`prop-adjoint-properties`),
$\|R_nx\|>\delta$ for $n\in E$, and $x/\delta$ shows that $c_1(E)\leq\|w\|/\delta\leq\varepsilon/\delta$.

(3) Suppose that $D^{**}(w,1)\in\mathcal{E}$ whenever $\|w\|\leq\varepsilon_0$, and put
$\varepsilon=\varepsilon_0/(1+2\varepsilon_0)$, so that $\varepsilon<1/2$ and
$\varepsilon/(1-2\varepsilon)=\varepsilon_0$. Let $A\in\mathcal{K}_\varepsilon$. If $A$ is finite,
$A\in\mathcal{E}$. Otherwise (1) gives $w$ with $\|w\|\leq\varepsilon$ and
$A\subseteq D^{**}(w,1-2\varepsilon)=D^{**}(w',1)$ for $w'=w/(1-2\varepsilon)$, which has
$\|w'\|\leq\varepsilon_0$; so $A\in\mathcal{E}$. Thus $\mathcal{K}_\varepsilon\subseteq\mathcal{E}$,
and $\mathcal{E}$ is $\boldsymbol{\Sigma}^0_2$ by {prf:ref}`prop-fsigma-criterion`. Conversely,
if $\mathcal{E}$ is $\boldsymbol{\Sigma}^0_2$, then $\mathcal{K}_{\varepsilon_1}\subseteq\mathcal{E}$
for some $\varepsilon_1>0$ by {prf:ref}`prop-fsigma-criterion`, and (2) with $\delta=1/2$
gives $D^{**}(w,1)\in\mathcal{K}_{\varepsilon_1}\subseteq\mathcal{E}$ whenever
$\|w\|\leq\varepsilon_1/2$.
:::

:::{prf:definition} Singular vectors
:label: def-singular-vector

Let $(P_n)$ be a nested sequence of finite-rank projections on a Banach space $X$ that is
eventually the identity on a dense subspace, with error ideal $\mathcal{E}$ and bidual error sets
$D^{**}(w,\delta)$. A vector $w\in X^{**}$ is *$\mathcal{E}$-singular* if
$D^{**}(w,\lambda)\notin\mathcal{E}$ for every $\lambda>0$. For an ideal Schauder basis with
continuous coordinates and critical ideal $\mathcal{C}$, a *$\mathcal{C}$-singular* vector is
one for $P_n=S_n$.
:::

Singular vectors are found by a choice of signs. The next lemma gives such a choice by a Baire
category argument.

:::{prf:lemma} Sign changes
:label: lem-sign-changes

Let $\Omega=\{-1,1\}^{\mathbb{N}}$, with the product of the discrete topologies, and for
$i\in\mathbb{N}$ let $\phi_i\colon\Omega\to\Omega$ change the sign of the $i$th coordinate. Let
$G_i\subseteq\Omega$ ($i\in\mathbb{N}$) be sets with analytic complements such that
$\phi_i(\Omega\setminus G_i)\subseteq G_i$ for every $i$. Then the set of $\sigma\in\Omega$ that
belong to $G_i$ for infinitely many $i$ is comeagre in $\Omega$; in particular it is nonempty.
:::

:::{prf:proof}
The space $\Omega$ is homeomorphic to the Cantor space, so it is compact and Polish
({prf:ref}`ex-polish-spaces`), and each $\phi_i$ is a homeomorphism with $\phi_i\circ\phi_i$ the
identity. For $k\geq1$ the set $V_k=\bigcap_{i\geq k}(\Omega\setminus G_i)$ is analytic
({prf:ref}`prop-analytic-closure`), so it has the Baire property
({prf:ref}`def-baire-property`): there is an open set $U$ such that the symmetric difference of
$V_k$ and $U$ is meagre. Suppose that $V_k$ is not meagre. Then $U$ is nonempty, and it contains a
nonempty set $W$ of the form $\{\sigma:\sigma_j=s_j\text{ for }j\leq l\}$ with $l\geq k$; the set
$W\setminus V_k$ is meagre. Let $i=l+1$, so that $\phi_i(W)=W$. If $\sigma\in V_k$, then
$\sigma\notin G_i$, so $\phi_i(\sigma)\in G_i$ and $\phi_i(\sigma)\notin V_k$; hence
$V_k\cap\phi_i(V_k)=\varnothing$. Therefore $W$ is contained in the union of $W\setminus V_k$ and
$W\setminus\phi_i(V_k)=\phi_i(W\setminus V_k)$, which is meagre ({prf:ref}`prop-meagre`). But
a nonempty open subset of the Polish space $\Omega$ is not meagre
({prf:ref}`thm-baire-category` and {prf:ref}`prop-baire-space-equivalences`), a
contradiction. So every $V_k$ is meagre, and so is $\bigcup_kV_k$ ({prf:ref}`prop-meagre`),
whose complement is the set of $\sigma$ that belong to $G_i$ for infinitely many $i$. This complement
is comeagre, hence nonempty, since $\Omega$ is not meagre.
:::

:::{prf:lemma} Existence of singular vectors
:label: lem-singular-vectors

Let $(P_n)$ be a nested sequence of finite-rank projections on a Banach space $X$ that is
eventually the identity on a dense subspace, with error ideal $\mathcal{E}$. Then
$\mathcal{E}$ is not $\boldsymbol{\Sigma}^0_2$ if and only if some $w\in X^{**}$ is
$\mathcal{E}$-singular.
:::

:::{prf:proof}
Suppose that $\mathcal{E}$ is $\boldsymbol{\Sigma}^0_2$, and let $\varepsilon_0$ be as in
{prf:ref}`prop-bidual-witnesses`(3). For $w\neq0$ and $\lambda=\|w\|/\varepsilon_0$ we have
$D^{**}(w,\lambda)=D^{**}(\varepsilon_0w/\|w\|,1)\in\mathcal{E}$, and $D^{**}(0,\lambda)=\varnothing$;
so no vector is $\mathcal{E}$-singular.

Suppose now that $\mathcal{E}$ is not $\boldsymbol{\Sigma}^0_2$. By
{prf:ref}`prop-fsigma-criterion` there are sets
$A_i\in\mathcal{K}_{4^{-i}}\setminus\mathcal{E}$ ($i\geq1$), which are infinite since $\mathcal{E}$
contains the finite sets, and by {prf:ref}`prop-bidual-witnesses`(1) vectors $u_i\in X^{**}$
with $\|u_i\|\leq4^{-i}$ and $A_i\subseteq D^{**}(u_i,1-2\cdot4^{-i})\subseteq D^{**}(u_i,1/2)$. Put
$w_i=2iu_i$; then $B_i=D^{**}(w_i,i)$ contains $A_i$, so $B_i\notin\mathcal{E}$, and
$\sum_i\|w_i\|<\infty$. Let $\Omega$ and $\phi_i$ be as in {prf:ref}`lem-sign-changes`. For
$\sigma\in\Omega$ put $w_\sigma=\sum_i\sigma_iw_i$; the map $\sigma\mapsto w_\sigma$ is continuous
into the norm topology, because $\|w_\sigma-w_\tau\|\leq2\sum_{i>l}\|w_i\|$ when $\sigma$ and $\tau$
agree on $[1,l]$. Put $T_i(\sigma)=B_i\cap D^{**}(w_\sigma,i)$. For each $n$, the set of $\sigma$
with $n\in T_i(\sigma)$ is empty or the closed set $\{\sigma:\|R_n^{**}w_\sigma\|\geq i\}$, so
$T_i\colon\Omega\to\mathcal{P}(\mathbb{N})$ is Borel: the preimages of the clopen sets
$\{B:n\in B\}$ and $\{B:n\notin B\}$ are Borel, and every open set of $\mathcal{P}(\mathbb{N})$ is a
countable union of finite intersections of these. The space $X$ is separable and the $R_n$ are
operators ({prf:ref}`lem-nested-projections`(2)), so $\mathcal{E}$ is analytic
({prf:ref}`lem-critical-ideal-analytic`), and the set
$\Omega\setminus G_i=\{\sigma:T_i(\sigma)\in\mathcal{E}\}$ is analytic
({prf:ref}`prop-analytic-closure`), where $G_i=\{\sigma:T_i(\sigma)\notin\mathcal{E}\}$.

Let $\sigma\in\Omega$ and $\sigma'=\phi_i(\sigma)$. Then $w_\sigma-w_{\sigma'}=2\sigma_iw_i$, so for
$n\in B_i$,
$2i\leq2\|R_n^{**}w_i\|\leq\|R_n^{**}w_\sigma\|+\|R_n^{**}w_{\sigma'}\|$, and $B_i$ is the union of
$T_i(\sigma)$ and $T_i(\sigma')$. As $B_i\notin\mathcal{E}$, at least one of them is not in
$\mathcal{E}$: if $\sigma\notin G_i$, then $\sigma'\in G_i$. By {prf:ref}`lem-sign-changes` some
$\sigma$ belongs to $G_i$ for infinitely many $i$. For such $i$ the set
$D^{**}(w_\sigma,i)\supseteq T_i(\sigma)$ is not in $\mathcal{E}$, and for $\lambda>0$ and such an
$i\geq\lambda$, $D^{**}(w_\sigma,\lambda)\supseteq D^{**}(w_\sigma,i)$. So $w_\sigma$ is
$\mathcal{E}$-singular.
:::

The next lemma glues the finitely supported windows $(P_q-P_p)^{**}w$ of a bidual vector $w$ into a
vector of $X$; its error sets then contain prescribed finite cells.

:::{prf:lemma} Gluing of windows
:label: lem-window-gluing

Let $(P_n)$ be a nested sequence of finite-rank projections on a Banach space $X$ that is
eventually the identity on a dense subspace, with remainders $R_n$ and error ideal $\mathcal{E}$.
Let $w\in X^{**}$, $M\geq0$, and $Q=\{n:\|R_n^{**}w\|\leq M\}$, and for $i,j\in\mathbb{N}$ let
$F_{i,j}\subseteq\mathbb{N}$ be nonempty finite sets and $p_{i,j},q_{i,j}\in Q$ numbers with
$p_{i,j}<n<q_{i,j}$ for every $n\in F_{i,j}$ and $F_{i,j}\subseteq D^{**}(w,2^i(2M+2))$. If
$a\subseteq\mathbb{N}\times\mathbb{N}$ has finite rows, then there is $y\in X$ with
$\bigcup_{(i,j)\in a}F_{i,j}\subseteq D_R(y,2)$; in particular this union belongs to $\mathcal{E}$.
:::

:::{prf:proof}
Let $I$ be the set of $i$ with $a_i\neq\varnothing$, and for $i\in I$ put
$p_i=\min_{j\in a_i}p_{i,j}$ and $q_i=\max_{j\in a_i}q_{i,j}$, which lie in $Q$ and satisfy
$p_i<q_i$, since the cells are nonempty, and

$$
z_i=P_{q_i}^{**}w-P_{p_i}^{**}w=R_{p_i}^{**}w-R_{q_i}^{**}w.
$$

By {prf:ref}`lem-nested-projections`, $z_i\in X$, $\|z_i\|\leq2M$, and
$P_nz_i=P_{\min(n,q_i)}^{**}w-P_{\min(n,p_i)}^{**}w$. Hence $R_nz_i=z_i$ for $n<p_i$,
$R_nz_i=R_n^{**}w-R_{q_i}^{**}w$ for $p_i\leq n<q_i$, and $R_nz_i=0$ for $n\geq q_i$. The series
$y=\sum_{i\in I}2^{-i}z_i$ converges in $X$, and since $R_n$ is bounded,

$$
\begin{aligned}
R_ny=s_nR_n^{**}w+e_n,\qquad s_n=\sum_{i\in I,\ p_i\leq n<q_i}2^{-i},\\
e_n=\sum_{i\in I,\ n<p_i}2^{-i}z_i-\sum_{i\in I,\ p_i\leq n<q_i}2^{-i}R_{q_i}^{**}w.
\end{aligned}
$$

The two index sets in $e_n$ are disjoint, $\|z_i\|\leq2M$, and $\|R_{q_i}^{**}w\|\leq M$, so
$\|e_n\|\leq2M\sum_i2^{-i}\leq2M$. If $n\in F_{i,j}$ with $j\in a_i$, then
$p_i\leq p_{i,j}<n<q_{i,j}\leq q_i$, so $s_n\geq2^{-i}$, and $\|R_n^{**}w\|\geq2^i(2M+2)$. Therefore
$\|R_ny\|\geq2(M+1)-2M=2$. Error sets belong to $\mathcal{E}$.
:::

:::{prf:theorem} Finite-cell schemes from singular vectors
:label: thm-bidual-dichotomy

Let $(P_n)$ be a nested sequence of finite-rank projections on a Banach space $X$ that is
eventually the identity on a dense subspace, with proper error ideal $\mathcal{E}$, and suppose that
some $w\in X^{**}$ is $\mathcal{E}$-singular. Then $\mathcal{E}$ has a finite-cell
$\mathrm{Fin}^{\omega}$-scheme: there are pairwise disjoint nonempty finite sets
$F_{i,j}\subseteq\mathbb{N}$ ($i,j\in\mathbb{N}$) such that for every
$a\subseteq\mathbb{N}\times\mathbb{N}$ the union $\bigcup_{(i,j)\in a}F_{i,j}$ belongs to
$\mathcal{E}$ if and only if every row of $a$ is finite. In particular $\mathcal{E}$ is
$\boldsymbol{\Pi}^0_3$-hard.
:::

:::{prf:proof}
By part (2) of {prf:ref}`lem-nested-projections`, the remainders are operators eventually null on
a dense subspace, and $X$ is separable. {prf:ref}`lem-proper-bidual-bounded` gives
$\liminf_n\|R_n^{**}w\|<\infty$, so there is $M\geq0$ such that $Q=\{n:\|R_n^{**}w\|\leq M\}$ is
infinite. Put $\lambda_i=2^i(2M+2)$ and $A_i=D^{**}(w,\lambda_i)$, which is not in $\mathcal{E}$, and
so is infinite. The ideal $\mathcal{E}\upharpoonright A_i$ on $A_i$ is proper, and it is analytic in
$\mathcal{P}(A_i)$, as the preimage of the analytic set $\mathcal{E}$
({prf:ref}`lem-critical-ideal-analytic`) under the continuous inclusion of $\mathcal{P}(A_i)$ in
$\mathcal{P}(\mathbb{N})$ ({prf:ref}`prop-analytic-closure`); so it has the Baire property
({prf:ref}`def-baire-property`). A bijection of $\{0,1,2,\dots\}$ onto $A_i$ induces a
homeomorphism of $2^{\{0,1,2,\dots\}}$ onto $\mathcal{P}(A_i)$, which carries a family satisfying the
hypotheses of {prf:ref}`thm-hereditary-nonmeagre`(2) onto $\mathcal{E}\upharpoonright A_i$; that
family has the Baire property, so it is meagre, and so is $\mathcal{E}\upharpoonright A_i$ in
$\mathcal{P}(A_i)$ ({prf:ref}`prop-meagre`). By {prf:ref}`lem-meagre-hereditary-cells` there
is a partition $(H^i_l)_{l\in\mathbb{N}}$ of $A_i$ into nonempty finite sets such that no union of
infinitely many of them belongs to $\mathcal{E}$.

Enumerate $\mathbb{N}\times\mathbb{N}$ and treat the pairs in turn. For the pair $(i,j)$ choose
$p_{i,j}\in Q$ larger than every number chosen so far and than the elements of the cells chosen so
far; then a cell $F_{i,j}=H^i_l$ with $\min F_{i,j}>p_{i,j}$, which exists because only finitely
many cells of the partition of $A_i$ meet $[1,p_{i,j}]$; then $q_{i,j}\in Q$ with
$q_{i,j}>\max F_{i,j}$. The intervals $[p_{i,j},q_{i,j}]$ are pairwise disjoint and
$F_{i,j}\subseteq(p_{i,j},q_{i,j})$, so the sets $F_{i,j}$ are pairwise disjoint nonempty finite
sets, and for fixed $i$ they are distinct cells of the partition of $A_i$.

If some row $a_i$ of $a\subseteq\mathbb{N}\times\mathbb{N}$ is infinite, then
$\bigcup_{(i,j)\in a}F_{i,j}$ contains the union of infinitely many cells $H^i_l$, which is not in
$\mathcal{E}$, so it is not in $\mathcal{E}$. If every row of $a$ is finite, the union belongs to
$\mathcal{E}$ by {prf:ref}`lem-window-gluing`, as $F_{i,j}\subseteq A_i=D^{**}(w,\lambda_i)$. So
$(F_{i,j})$ is a finite-cell $\mathrm{Fin}^{\omega}$-scheme, and the map
$a\mapsto\bigcup_{(i,j)\in a}F_{i,j}$ is a continuous reduction of the
$\boldsymbol{\Pi}^0_3$-complete ideal $\mathrm{Fin}^{\omega}$ ({prf:ref}`def-fin-ideals`) to
$\mathcal{E}$, which is therefore $\boldsymbol{\Pi}^0_3$-hard ({prf:ref}`def-complete-set`).
:::

:::{prf:corollary} Critical ideals contained in a proper $\boldsymbol{\Sigma}^0_2$ ideal
:label: cor-fsigma-extendable-dichotomy

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space, with
critical ideal $\mathcal{C}$.

1. If $\mathcal{C}$ is contained in a proper $\boldsymbol{\Sigma}^0_2$ ideal, then $\mathcal{C}$
   is $\boldsymbol{\Sigma}^0_2$ or has a finite-cell $\mathrm{Fin}^{\omega}$-scheme, and in the
   second case it is $\boldsymbol{\Pi}^0_3$-hard.
2. This holds if $\mathcal{C}$ is not tall, in particular for the concatenation of ordered bases
   of the spaces of an FDD with nonzero spaces; such a critical ideal is $\boldsymbol{\Sigma}^0_2$, or
   $\boldsymbol{\Pi}^0_3$-hard and $\boldsymbol{\Sigma}^0_4$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-nested-projections`(3) the partial sums form a nested sequence of finite-rank
projections that is eventually the identity on a dense subspace, with proper error ideal
$\mathcal{C}$. If $\mathcal{C}$ is not $\boldsymbol{\Sigma}^0_2$, {prf:ref}`lem-singular-vectors`
gives a $\mathcal{C}$-singular vector, and {prf:ref}`thm-bidual-dichotomy` a finite-cell
$\mathrm{Fin}^{\omega}$-scheme. This argument uses only the properness of $\mathcal{C}$; compare
{prf:ref}`thm-general-finite-cell-dichotomy`.
(2) If $\mathcal{C}$ is not tall, it is contained in a proper $\boldsymbol{\Sigma}^0_2$ ideal by
{prf:ref}`prop-compatible-fsigma`, and it is $\boldsymbol{\Sigma}^0_4$ by
{prf:ref}`cor-nontall-sigma-four`. The concatenation of ordered bases of the spaces of an FDD
with nonzero spaces is an ideal Schauder basis with continuous coordinates whose critical ideal is
not tall ({prf:ref}`prop-nontall-fdd`).
:::

:::{prf:theorem} Finite-cell dichotomy
:label: thm-general-finite-cell-dichotomy

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space, with
critical ideal $\mathcal{C}$. The following are equivalent:

1. $\mathcal{C}$ is $\boldsymbol{\Sigma}^0_2$;
2. $\mathcal{C}$ is a P$^+$-ideal;
3. $\mathcal{C}$ has no finite-cell $\mathrm{Fin}^{\omega}$-scheme.
:::

:::{prf:proof}
The critical ideal is proper and analytic ({prf:ref}`lem-critical-ideal-analytic`). Every
$\boldsymbol{\Sigma}^0_2$ ideal is a P$^+$-ideal ({prf:ref}`lem-fsigma-p-plus`), so (1) implies
(2), and (2) and (3) are equivalent by {prf:ref}`lem-finite-cells-p-plus`. If $\mathcal{C}$ is not
$\boldsymbol{\Sigma}^0_2$, then by {prf:ref}`lem-nested-projections`(3) and
{prf:ref}`lem-singular-vectors` there is a $\mathcal{C}$-singular vector, and
{prf:ref}`thm-bidual-dichotomy` gives a finite-cell $\mathrm{Fin}^{\omega}$-scheme; so (3)
implies (1).
:::

In particular the hypothesis of {prf:ref}`cor-fsigma-extendable-dichotomy`(1) is not needed:
every critical ideal with continuous coordinates that is not $\boldsymbol{\Sigma}^0_2$ has a
finite-cell $\mathrm{Fin}^{\omega}$-scheme.

:::{prf:theorem} $\boldsymbol{\Sigma}^0_3$ critical ideals are $\boldsymbol{\Sigma}^0_2$
:label: thm-sigma-three-collapse

Let $X$ be a Banach space, and let $\widehat{a}$ be an ideal Schauder basis of $X$ with continuous
coordinates and critical ideal $\mathcal{C}$. Then $\mathcal{C}$ is $\boldsymbol{\Sigma}^0_3$ if and only if it is
$\boldsymbol{\Sigma}^0_2$; and $\mathcal{C}$ is either $\boldsymbol{\Sigma}^0_2$ or
$\boldsymbol{\Pi}^0_3$-hard.
:::

:::{prf:proof}
A $\boldsymbol{\Sigma}^0_2$ set is $\boldsymbol{\Sigma}^0_3$ ({prf:ref}`prop-hierarchy-inclusions`).
If $\mathcal{C}$ is not $\boldsymbol{\Sigma}^0_2$, {prf:ref}`thm-general-finite-cell-dichotomy`
gives a finite-cell $\mathrm{Fin}^{\omega}$-scheme, whose cell-union map $\Psi$ is a continuous
reduction of $\mathrm{Fin}^{\omega}$ to $\mathcal{C}$ ({prf:ref}`def-finite-cell-scheme`); so
$\mathcal{C}$ is $\boldsymbol{\Pi}^0_3$-hard ({prf:ref}`def-complete-set`). As
$\mathrm{Fin}^{\omega}$ is $\boldsymbol{\Pi}^0_3$-complete ({prf:ref}`def-fin-ideals`), it is
not $\boldsymbol{\Sigma}^0_3$ ({prf:ref}`thm-wadge-complete`); since
$\mathrm{Fin}^{\omega}=\Psi^{-1}(\mathcal{C})$, $\mathcal{C}$ is not $\boldsymbol{\Sigma}^0_3$
({prf:ref}`prop-hierarchy-closure`).
:::

(sec-bcc-trichotomy)=
## Localised width growth and the trichotomy

Width growth located in the bidual error sets of a single vector raises the complexity to
$\boldsymbol{\Sigma}^0_4$.

:::{prf:theorem} Width growth in the error sets of a bidual vector
:label: thm-bidual-width-sigma-four

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space $X$,
with critical ideal $\mathcal{C}$ and global covering width levels
$\mathcal{G}_m=\mathcal{G}_m(\widehat{a})$, and let $D^{**}(w,\delta)$ be the bidual error sets of
its partial sums ({prf:ref}`def-bidual-error-sets` and {prf:ref}`lem-nested-projections`).
Suppose that $w\in X^{**}$ has the property that for every $\lambda>0$ and $m\geq1$ there is
$A\in\mathcal{C}\setminus\mathcal{G}_m$ with $A\subseteq D^{**}(w,\lambda)$. Then $\mathcal{C}$ has a
finite-cell $\mathrm{Fin}\otimes\mathrm{Fin}$-scheme, and $\mathcal{C}$ is
$\boldsymbol{\Sigma}^0_4$-complete.
:::

:::{prf:proof}
By {prf:ref}`lem-nested-projections`(3) the partial sums form a nested sequence of finite-rank
projections that is eventually the identity on a dense subspace, with proper error ideal
$\mathcal{C}$; by {prf:ref}`lem-proper-bidual-bounded` there is $M\geq0$ such that
$Q=\{n:\|R_n^{**}w\|\leq M\}$ is infinite. For $i\geq1$ put $\lambda_i=2^i(2M+2)$ and choose
$A_i\in\mathcal{C}\setminus\mathcal{G}_{2i}$ with $A_i\subseteq D^{**}(w,\lambda_i)$; it is
infinite, since finite sets lie in $\mathcal{G}_1$ ({prf:ref}`lem-global-width-levels`(1)). The
family $\mathcal{G}_i\cap\mathcal{P}(A_i)$ is meagre in $\mathcal{P}(A_i)$: otherwise the least
$m'$ for which $\mathcal{G}_{m'}\cap\mathcal{P}(A_i)$ is non-meagre satisfies $m'\leq i$, and
{prf:ref}`prop-width-levels-baire`(3) shows that the least $m$ with $A_i\in\mathcal{G}_m$ is
at most $2m'\leq2i$, contrary to $A_i\notin\mathcal{G}_{2i}$. The family is closed under subsets
({prf:ref}`lem-global-width-levels`(1)), so {prf:ref}`lem-meagre-hereditary-cells` gives a
partition $(H^i_l)_{l\in\mathbb{N}}$ of $A_i$ into nonempty finite sets such that no union of
infinitely many of them belongs to $\mathcal{G}_i$.

Enumerate $\mathbb{N}\times\mathbb{N}$ and treat the pairs in turn: for the pair $(i,j)$ choose
$p_{i,j}\in Q$ larger than every number chosen so far and than the elements of the cells chosen so
far, then a cell $F_{i,j}=H^i_l$ with $\min F_{i,j}>p_{i,j}$, and then $q_{i,j}\in Q$ with
$q_{i,j}>\max F_{i,j}$; such a cell exists because only finitely many cells of the partition of
$A_i$ meet $[1,p_{i,j}]$. The intervals $[p_{i,j},q_{i,j}]$ are pairwise disjoint and
$F_{i,j}\subseteq(p_{i,j},q_{i,j})$, so the sets $F_{i,j}$ are pairwise disjoint nonempty finite
sets, and for fixed $i$ they are distinct cells of the partition of $A_i$. Let $\Psi(a)=\bigcup_{(i,j)\in a}F_{i,j}$ for $a\subseteq\mathbb{N}\times\mathbb{N}$.

Let $a\in\mathrm{Fin}\otimes\mathrm{Fin}$, let $I_0$ be the finite set of $i$ with $a_i$ infinite,
and let $a'$ be $a$ without the rows $a_i$, $i\in I_0$. Every row of $a'$ is finite, so
$\Psi(a')\in\mathcal{C}$ by {prf:ref}`lem-window-gluing`, since
$F_{i,j}\subseteq D^{**}(w,\lambda_i)$; and $\Psi(a)$ is contained in the union of $\Psi(a')$ and
the sets $A_i$, $i\in I_0$, which belong to $\mathcal{C}$. So $\Psi(a)\in\mathcal{C}$.

Let $a\notin\mathrm{Fin}\otimes\mathrm{Fin}$, and suppose that $\Psi(a)\in\mathcal{C}$. Then
$\Psi(a)\in\mathcal{G}_m$ for some $m$ ({prf:ref}`lem-global-width-levels`(3)). Choose $i\geq m$
with $a_i$ infinite. The set $\bigcup_{j\in a_i}F_{i,j}$ is a union of infinitely many cells of the
partition of $A_i$, so it is not in $\mathcal{G}_i$; but it is a subset of $\Psi(a)$, so it belongs
to $\mathcal{G}_m\subseteq\mathcal{G}_i$ ({prf:ref}`lem-global-width-levels`(1)), a contradiction.
Hence $\Psi(a)\notin\mathcal{C}$.

So $(F_{i,j})$ is a finite-cell $\mathrm{Fin}\otimes\mathrm{Fin}$-scheme, and $\Psi$ is a continuous
reduction of $\mathrm{Fin}\otimes\mathrm{Fin}$, which is $\boldsymbol{\Sigma}^0_4$-complete
({prf:ref}`prop-fin-fin-complete`), to $\mathcal{C}$. Thus $\mathcal{C}$ is
$\boldsymbol{\Sigma}^0_4$-hard ({prf:ref}`def-complete-set`); it is $\boldsymbol{\Sigma}^0_4$
by {prf:ref}`cor-critical-ideal-sigma-four`.
:::

:::{prf:lemma} Bounded widths on compact families
:label: lem-uniform-compact-local-width

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space, with
critical ideal $\mathcal{C}$ and global covering width levels
$\mathcal{G}_m=\mathcal{G}_m(\widehat{a})$, and let $\mathcal{K}_\varepsilon$ and
$\mathcal{K}_\varepsilon^{\vee r}$ be as in {prf:ref}`prop-fsigma-criterion` for the
remainders of $\widehat{a}$. Suppose that $\mathcal{C}\cap\mathcal{K}_\varepsilon\subseteq\mathcal{G}_m$
for some $\varepsilon>0$ and $m\geq1$. Then every $A\in\mathcal{C}$ with
$A\setminus[1,t]\in\mathcal{K}_\varepsilon^{\vee r}$, for some $r\geq1$ and $t\geq0$, belongs to
$\mathcal{G}_{rm}$, and $\mathcal{C}$ is $\boldsymbol{\Pi}^0_3$.
:::

:::{prf:proof}
Let $A\in\mathcal{C}$ with $A\setminus[1,t]=B_1\cup\dots\cup B_r$ and $B_j\in\mathcal{K}_\varepsilon$.
Each $B_j$ is a subset of $A$, so $B_j\in\mathcal{C}\cap\mathcal{K}_\varepsilon\subseteq\mathcal{G}_m$.
By {prf:ref}`lem-global-width-levels`(2) and (1), $B_1\cup\dots\cup B_r\in\mathcal{G}_{rm}$ and
$A\in\mathcal{G}_{rm}$. This is the first assertion.

By {prf:ref}`lem-continuous-coordinates`(3) the remainders are operators eventually null on a
dense subspace. With $u_s(A,N)$ as in {prf:ref}`lem-tail-costs`, put

$$
\mathcal{H}_s=\{A:\lim_Nu_s(A,N)=0\}.
$$

By part (4) of {prf:ref}`lem-tail-costs`,
$\mathcal{G}_s\subseteq\mathcal{H}_s\subseteq\mathcal{G}_{2s}\subseteq\mathcal{C}$, and by part (1)
of that lemma,
$\mathcal{H}_s=\bigcap_{q\geq1}\bigcup_{N\geq1}\{A:u_s(A,N)\leq2^{-q}\}$ is
$\boldsymbol{\Pi}^0_3$. For $r\geq1$ and $t\geq0$ let
$L_{r,t}=\{A:A\setminus[1,t]\in\mathcal{K}_\varepsilon^{\vee r}\}$, which is closed, and
$\mathcal{J}_\varepsilon=\bigcup_{r,t}L_{r,t}$ contains $\mathcal{C}$
({prf:ref}`prop-fsigma-criterion`). By the first assertion,

$$
\mathcal{C}\cap L_{r,t}\subseteq\mathcal{G}_{rm}\cap L_{r,t}\subseteq\mathcal{H}_{rm}\cap L_{r,t},
$$

and $\mathcal{H}_{rm}\cap L_{r,t}\subseteq\mathcal{C}\cap L_{r,t}$ as $\mathcal{H}_{rm}\subseteq\mathcal{C}$;
so $\mathcal{C}\cap L_{r,t}=\mathcal{H}_{rm}\cap L_{r,t}$. Consequently

$$
\mathcal{J}_\varepsilon\setminus\mathcal{C}=\bigcup_{r,t}(L_{r,t}\setminus\mathcal{H}_{rm})
$$

is $\boldsymbol{\Sigma}^0_3$, each $L_{r,t}\setminus\mathcal{H}_{rm}$ being the intersection of a
closed set and a $\boldsymbol{\Sigma}^0_3$ set. As $\mathcal{C}\subseteq\mathcal{J}_\varepsilon$,
$\mathcal{C}$ is the intersection of $\mathcal{J}_\varepsilon$, which is $\boldsymbol{\Sigma}^0_2$ and
so $\boldsymbol{\Pi}^0_3$ ({prf:ref}`prop-hierarchy-inclusions`), with the complement of
$\mathcal{J}_\varepsilon\setminus\mathcal{C}$; so it is $\boldsymbol{\Pi}^0_3$
({prf:ref}`prop-hierarchy-closure`).
:::

:::{prf:lemma} A bidual vector with unbounded widths
:label: lem-random-sign-local-width

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space $X$,
with critical ideal $\mathcal{C}$ and global covering width levels
$\mathcal{G}_m=\mathcal{G}_m(\widehat{a})$, let $\mathcal{K}_\varepsilon$ be as in
{prf:ref}`prop-fsigma-criterion` for its remainders, and let $D^{**}(w,\delta)$ be the bidual
error sets of its partial sums ({prf:ref}`def-bidual-error-sets` and
{prf:ref}`lem-nested-projections`). Suppose that for every $\varepsilon>0$ and $m\geq1$ some
$A\in\mathcal{C}\cap\mathcal{K}_\varepsilon$ is not in $\mathcal{G}_m$. Then there is $w\in X^{**}$
such that for every $\lambda>0$ and $m\geq1$ some $A\in\mathcal{C}\setminus\mathcal{G}_m$ satisfies
$A\subseteq D^{**}(w,\lambda)$.
:::

:::{prf:proof}
Choose $A_i\in(\mathcal{C}\cap\mathcal{K}_{4^{-i}})\setminus\mathcal{G}_{2i}$ for $i\geq1$; these
sets are infinite, since finite sets lie in $\mathcal{G}_1$. By {prf:ref}`lem-nested-projections`(3)
and {prf:ref}`prop-bidual-witnesses`(1) there are $u_i\in X^{**}$ with $\|u_i\|\leq4^{-i}$ and
$A_i\subseteq D^{**}(u_i,1/2)$. Put $v_i=2iu_i$, so that $\sum_i\|v_i\|<\infty$ and
$A_i\subseteq D^{**}(v_i,i)$. With $\Omega$ and $\phi_i$ as in {prf:ref}`lem-sign-changes`, put
$w_\sigma=\sum_i\sigma_iv_i$, which depends continuously on $\sigma\in\Omega$ in norm, since
$\|w_\sigma-w_\tau\|\leq2\sum_{i>l}\|v_i\|$ when $\sigma$ and $\tau$ agree on $[1,l]$, and
$T_i(\sigma)=A_i\cap D^{**}(w_\sigma,i)$. For each $n$ the set of $\sigma$ with $n\in T_i(\sigma)$
is empty or the closed set $\{\sigma:\|R_n^{**}w_\sigma\|\geq i\}$, so
$T_i\colon\Omega\to\mathcal{P}(\mathbb{N})$ is Borel, the open sets of $\mathcal{P}(\mathbb{N})$
being countable unions of finite intersections of the sets $\{B:n\in B\}$ and $\{B:n\notin B\}$. For
every $\sigma$ and $n\in A_i$,
$2i\leq2\|R_n^{**}v_i\|\leq\|R_n^{**}w_\sigma\|+\|R_n^{**}w_{\phi_i(\sigma)}\|$, because
$w_\sigma-w_{\phi_i(\sigma)}=2\sigma_iv_i$; so $A_i=T_i(\sigma)\cup T_i(\phi_i(\sigma))$. Both sets are subsets of
$A_i$, hence in $\mathcal{C}$, and they are not both in $\mathcal{G}_i$, since otherwise
$A_i\in\mathcal{G}_{2i}$ ({prf:ref}`lem-global-width-levels`(2)). The space $X$ is separable
({prf:ref}`lem-continuous-coordinates`(2)), so the level $\mathcal{G}_i$ is analytic
({prf:ref}`lem-critical-ideal-analytic`), and the set
$\{\sigma:T_i(\sigma)\in\mathcal{G}_i\}=\Omega\setminus E_i$ is analytic
({prf:ref}`prop-analytic-closure`), where $E_i=\{\sigma:T_i(\sigma)\notin\mathcal{G}_i\}$, and
$\phi_i(\Omega\setminus E_i)\subseteq E_i$. By {prf:ref}`lem-sign-changes` some $\sigma$ belongs to
$E_i$ for infinitely many $i$; put $w=w_\sigma$. Given $\lambda>0$ and $m\geq1$, choose such an $i$
with $i\geq m$ and $i\geq\lambda$. Then
$T_i(\sigma)\in\mathcal{C}\setminus\mathcal{G}_i\subseteq\mathcal{C}\setminus\mathcal{G}_m$ and
$T_i(\sigma)\subseteq D^{**}(w,i)\subseteq D^{**}(w,\lambda)$.
:::

:::{prf:theorem} Trichotomy for critical ideals
:label: thm-critical-complexity-trichotomy

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space, with
critical ideal $\mathcal{C}$ and global covering width levels
$\mathcal{G}_m=\mathcal{G}_m(\widehat{a})$, and let $\mathcal{K}_\varepsilon$ be as in
{prf:ref}`prop-fsigma-criterion` for its remainders. Exactly one of the following holds:

1. $\mathcal{C}$ is $\boldsymbol{\Sigma}^0_2$-complete;
2. $\mathcal{C}$ is $\boldsymbol{\Pi}^0_3$-complete, and has a finite-cell
   $\mathrm{Fin}^{\omega}$-scheme;
3. $\mathcal{C}$ is $\boldsymbol{\Sigma}^0_4$-complete, and has a finite-cell
   $\mathrm{Fin}\otimes\mathrm{Fin}$-scheme.

Moreover $\mathcal{C}$ is $\boldsymbol{\Pi}^0_3$ if and only if
$\mathcal{C}\cap\mathcal{K}_\varepsilon\subseteq\mathcal{G}_m$ for some $\varepsilon>0$ and $m\geq1$,
and $\mathcal{C}$ does not have complexity class $D(\boldsymbol{\Pi}^0_3)$.
:::

:::{prf:proof}
Suppose first that $\mathcal{C}\cap\mathcal{K}_\varepsilon\subseteq\mathcal{G}_m$ for some
$\varepsilon>0$ and $m\geq1$. Then $\mathcal{C}$ is $\boldsymbol{\Pi}^0_3$
({prf:ref}`lem-uniform-compact-local-width`). If $\mathcal{C}$ is $\boldsymbol{\Sigma}^0_2$, it is
$\boldsymbol{\Sigma}^0_2$-complete, since it is proper
({prf:ref}`prop-proper-ideal-not-gdelta`). Otherwise it has a finite-cell
$\mathrm{Fin}^{\omega}$-scheme ({prf:ref}`thm-general-finite-cell-dichotomy`) and is
$\boldsymbol{\Pi}^0_3$-hard ({prf:ref}`thm-sigma-three-collapse`), hence
$\boldsymbol{\Pi}^0_3$-complete. If there are no such $\varepsilon$ and $m$,
{prf:ref}`lem-random-sign-local-width` gives a vector $w$ to which
{prf:ref}`thm-bidual-width-sigma-four` applies, and $\mathcal{C}$ is
$\boldsymbol{\Sigma}^0_4$-complete, with a finite-cell $\mathrm{Fin}\otimes\mathrm{Fin}$-scheme.

The three cases exclude each other. By {prf:ref}`thm-wadge-complete`, a
$\boldsymbol{\Pi}^0_3$-complete set is not $\boldsymbol{\Sigma}^0_3$, hence not
$\boldsymbol{\Sigma}^0_2$, and a $\boldsymbol{\Sigma}^0_4$-complete set is not $\boldsymbol{\Pi}^0_4$,
hence neither $\boldsymbol{\Pi}^0_3$ nor $\boldsymbol{\Sigma}^0_2$
({prf:ref}`prop-hierarchy-inclusions`). In particular $\mathcal{C}$ is $\boldsymbol{\Pi}^0_3$
exactly in the first two cases, that is, exactly when
$\mathcal{C}\cap\mathcal{K}_\varepsilon\subseteq\mathcal{G}_m$ for some $\varepsilon$ and $m$.
Finally, a set in $D(\boldsymbol{\Pi}^0_3)$ is the intersection of a $\boldsymbol{\Pi}^0_3$ set and a
$\boldsymbol{\Sigma}^0_3$ set, so it is $\boldsymbol{\Pi}^0_4$, and in the third case $\mathcal{C}$,
which is not $\boldsymbol{\Pi}^0_4$, is not in $D(\boldsymbol{\Pi}^0_3)$. In the first two cases the complement of $\mathcal{C}$ is
$\boldsymbol{\Sigma}^0_3$, the intersection of a $\boldsymbol{\Sigma}^0_3$ set with the whole space,
so it is in $D(\boldsymbol{\Pi}^0_3)$ ({prf:ref}`def-cc-complexity-class`). In no case has
$\mathcal{C}$ complexity class $D(\boldsymbol{\Pi}^0_3)$.
:::

The proof uses neither non-tallness nor a proper $\boldsymbol{\Sigma}^0_2$ ideal containing the
critical ideal. Properness, completeness, and the dense subspace on which the remainders eventually
vanish give the infinite set on which the bidual remainders of a vector are bounded
({prf:ref}`lem-proper-bidual-bounded`), and the nesting of the partial sums glues the finite-cell
reductions ({prf:ref}`lem-window-gluing`).

:::{prf:corollary} Exclusion of the class $D(\boldsymbol{\Pi}^0_2)$
:label: cor-critical-not-difference-class

Let $\widehat{a}$ be a biorthogonal system in a Banach space $X$. If the critical ideal
$\mathcal{CR}(X,\widehat{a})$ is the intersection of a $\boldsymbol{\Sigma}^0_2$ set and a
$\boldsymbol{\Pi}^0_2$ set in $\mathcal{P}(\mathbb{N})$, then it is $\boldsymbol{\Sigma}^0_2$; in
particular $\mathcal{CR}(X,\widehat{a})$ does not have complexity class $D(\boldsymbol{\Pi}^0_2)$.
:::

:::{prf:proof}
The critical ideal is $\mathcal{P}(\mathbb{N})$ or an error ideal, so it is a nonempty family closed
under subsets and finite unions, and {prf:ref}`thm-ideal-fsigma-gdelta` applies. If it is
$\boldsymbol{\Sigma}^0_2$, its complement is $\boldsymbol{\Pi}^0_2$, the intersection of a
$\boldsymbol{\Pi}^0_2$ set with the whole space, so it lies in $D(\boldsymbol{\Pi}^0_2)$
({prf:ref}`def-cc-complexity-class`), and the critical ideal does not have complexity class
$D(\boldsymbol{\Pi}^0_2)$.
:::

The restrictions in {prf:ref}`thm-sigma-three-collapse`
and {prf:ref}`thm-critical-complexity-trichotomy` are specific to critical ideals. No critical ideal of an
ideal Schauder basis is $\boldsymbol{\Sigma}^0_3$-complete: with discontinuous coordinates it is not
analytic ({prf:ref}`cor-analytic-critical-borel`), and with continuous coordinates a
$\boldsymbol{\Sigma}^0_3$ critical ideal is $\boldsymbol{\Sigma}^0_2$
({prf:ref}`thm-sigma-three-collapse`), hence $\boldsymbol{\Pi}^0_3$, whereas a
$\boldsymbol{\Sigma}^0_3$-complete set is not $\boldsymbol{\Pi}^0_3$
({prf:ref}`thm-wadge-complete`). The exclusion of the class $D(\boldsymbol{\Pi}^0_2)$, on the other
hand, holds for all ideals ({prf:ref}`thm-ideal-fsigma-gdelta`).

When no proper $\boldsymbol{\Sigma}^0_2$ ideal contains the critical ideal, the families
$\mathcal{K}_\varepsilon$ also decide the P-property.

:::{prf:proposition} Critical ideals contained in no proper $\boldsymbol{\Sigma}^0_2$ ideal
:label: prop-no-extension-compact-width

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space, with
critical ideal $\mathcal{C}$ and global covering width levels
$\mathcal{G}_m=\mathcal{G}_m(\widehat{a})$, let $\mathcal{K}_\varepsilon$ be as in
{prf:ref}`prop-fsigma-criterion` for its remainders, and suppose that no proper
$\boldsymbol{\Sigma}^0_2$ ideal contains $\mathcal{C}$. The following are equivalent:

1. $\mathcal{C}$ is a P-ideal;
2. $\mathcal{C}\cap\mathcal{K}_\varepsilon\subseteq\mathcal{G}_m$ for some $\varepsilon>0$ and
   $m\geq1$;
3. $\mathcal{C}$ is $\boldsymbol{\Pi}^0_3$.

Consequently $\mathcal{C}$ is either a $\boldsymbol{\Pi}^0_3$-complete P-ideal or a
$\boldsymbol{\Sigma}^0_4$-complete ideal that is not a P-ideal.
:::

:::{prf:proof}
If $\mathcal{C}$ is a P-ideal, then $\mathcal{C}=\mathcal{G}_m$ for some $m$
({prf:ref}`cor-critical-p-ideal-width`), and (2) holds for every $\varepsilon>0$. Conversely,
assume (2). The $\boldsymbol{\Sigma}^0_2$ ideal $\mathcal{J}_\varepsilon$ contains $\mathcal{C}$
({prf:ref}`prop-fsigma-criterion`), so by hypothesis it is not proper, and by the formula for
$\mathcal{J}_\varepsilon$ there are $r\geq1$ and $t\geq0$ with
$\mathbb{N}\setminus[1,t]\in\mathcal{K}_\varepsilon^{\vee r}$. As $\mathcal{K}_\varepsilon^{\vee r}$ is
closed under subsets, every $A\in\mathcal{C}$ has $A\setminus[1,t]\in\mathcal{K}_\varepsilon^{\vee r}$,
so $A\in\mathcal{G}_{rm}$ by {prf:ref}`lem-uniform-compact-local-width`. Hence
$\mathcal{C}=\mathcal{G}_{rm}$, and $\mathcal{C}$ is a P-ideal
({prf:ref}`cor-critical-p-ideal-width`). Conditions (2) and (3) are equivalent by
{prf:ref}`thm-critical-complexity-trichotomy`. Finally, $\mathcal{C}$ is not
$\boldsymbol{\Sigma}^0_2$, since it would otherwise be a proper $\boldsymbol{\Sigma}^0_2$ ideal
containing itself; so by {prf:ref}`thm-critical-complexity-trichotomy` it is
$\boldsymbol{\Pi}^0_3$-complete, which by the equivalences happens exactly when it is a P-ideal, or
$\boldsymbol{\Sigma}^0_4$-complete.
:::

(sec-bcc-positive-restrictions)=
## Positive restrictions

The finite-cell dichotomy passes to the restriction of a critical ideal to a positive set, which is
the error ideal of the partial sums taken along that set. For a $\boldsymbol{\Pi}^0_3$ critical
ideal, a restriction that is not $\boldsymbol{\Sigma}^0_2$ has a further restriction to a positive
set that is an analytic P-ideal.

:::{prf:proposition} Restrictions to positive sets
:label: prop-hereditary-gap

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space $X$, with
critical ideal $\mathcal{C}$, and let $H\subseteq\mathbb{N}$ with $H\notin\mathcal{C}$. The ideal
$\mathcal{C}\upharpoonright H$ on $H$ is $\boldsymbol{\Sigma}^0_2$ in $\mathcal{P}(H)$ if and only if
it is a P$^+$-ideal; otherwise it has a finite-cell $\mathrm{Fin}^{\omega}$-scheme, whose cells are
subsets of $H$. In particular $\mathcal{C}\upharpoonright H$ is $\boldsymbol{\Sigma}^0_3$ if and only
if it is $\boldsymbol{\Sigma}^0_2$.
:::

:::{prf:proof}
The set $H$ is infinite, since $H\notin\mathcal{C}$; write $H=\{h_1<h_2<\cdots\}$, let
$\theta(j)=h_j$, and let $\Theta(A)=\theta(A)$ for $A\subseteq\mathbb{N}$, a homeomorphism of
$\mathcal{P}(\mathbb{N})$ onto $\mathcal{P}(H)$. Put $P_j=S_{h_j}$ and $T_j=I-P_j=R_{h_j}$. By
{prf:ref}`lem-nested-projections`(3), $(P_j)$ is a nested sequence of finite-rank projections, and
it is eventually the identity on the dense subspace $\operatorname{span}\{a_n\}$. Its error sets
are $D_T(x,\varepsilon)=\theta^{-1}(D(x,\varepsilon)\cap H)$. A set $B\subseteq H$ belongs to
$\mathcal{C}$ if and only if $B\subseteq F\cup D(x_1,\varepsilon_1)\cup\dots\cup D(x_k,\varepsilon_k)$
for a finite set $F$, vectors $x_i$, and numbers $\varepsilon_i>0$, and then
$B\subseteq(F\cap H)\cup\bigcup_i(D(x_i,\varepsilon_i)\cap H)$; so
$\mathcal{E}(T)=\Theta^{-1}(\mathcal{C}\upharpoonright H)$, which is proper since $H\notin\mathcal{C}$.

Since $\mathcal{C}$ is analytic ({prf:ref}`lem-critical-ideal-analytic`) and
$\mathcal{C}\upharpoonright H$ is its preimage under the inclusion, the ideal
$\mathcal{C}\upharpoonright H$ is analytic in $\mathcal{P}(H)$ by
{prf:ref}`prop-analytic-closure`. By {prf:ref}`lem-fsigma-p-plus`, if it is
$\boldsymbol{\Sigma}^0_2$ then it is a P$^+$-ideal. If it has a finite-cell $\mathrm{Fin}^{\omega}$-scheme, it is not a
P$^+$-ideal ({prf:ref}`lem-finite-cells-p-plus`). If it is not $\boldsymbol{\Sigma}^0_2$, then
neither is $\mathcal{E}(T)$; by {prf:ref}`lem-singular-vectors` there is an $\mathcal{E}(T)$-singular
vector, by {prf:ref}`thm-bidual-dichotomy` the ideal $\mathcal{E}(T)$ has a finite-cell
$\mathrm{Fin}^{\omega}$-scheme $(F_{i,j})$, and $(\theta(F_{i,j}))$ is a finite-cell
$\mathrm{Fin}^{\omega}$-scheme for $\mathcal{C}\upharpoonright H$. So $\boldsymbol{\Sigma}^0_2$ implies
P$^+$, which implies that there is no scheme, which implies $\boldsymbol{\Sigma}^0_2$. Finally, if
$\mathcal{C}\upharpoonright H$ is not $\boldsymbol{\Sigma}^0_2$, the cell-union map of a scheme is a
continuous map $\Psi$ with $\Psi^{-1}(\mathcal{C}\upharpoonright H)=\mathrm{Fin}^{\omega}$; as
$\mathrm{Fin}^{\omega}$ is $\boldsymbol{\Pi}^0_3$-complete ({prf:ref}`def-fin-ideals`) and so not
$\boldsymbol{\Sigma}^0_3$ ({prf:ref}`thm-wadge-complete`), $\mathcal{C}\upharpoonright H$ is not
$\boldsymbol{\Sigma}^0_3$ ({prf:ref}`prop-hierarchy-closure`).
:::

:::{prf:corollary} Restrictions that are analytic P-ideals
:label: cor-local-p-below-sigma-four

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a Banach space $X$, with
critical ideal $\mathcal{C}$, and suppose that $\mathcal{C}$ is not $\boldsymbol{\Sigma}^0_4$-hard;
equivalently, $\mathcal{C}$ is $\boldsymbol{\Pi}^0_3$. If $H\subseteq\mathbb{N}$, $H\notin\mathcal{C}$,
and $\mathcal{C}\upharpoonright H$ is not $\boldsymbol{\Sigma}^0_2$, then there is $K\subseteq H$
with $K\notin\mathcal{C}$ such that $\mathcal{C}\upharpoonright K$ is an analytic P-ideal on $K$; in
particular $\mathcal{C}\upharpoonright K$ is $\boldsymbol{\Pi}^0_3$.
:::

:::{prf:proof}
The ideal $\mathcal{C}$ is Borel, and by {prf:ref}`thm-critical-complexity-trichotomy` it is
$\boldsymbol{\Sigma}^0_2$-complete, $\boldsymbol{\Pi}^0_3$-complete, or
$\boldsymbol{\Sigma}^0_4$-complete. In the last case it is $\boldsymbol{\Sigma}^0_4$-hard and not
$\boldsymbol{\Pi}^0_3$, since a $\boldsymbol{\Sigma}^0_4$-complete set is not
$\boldsymbol{\Pi}^0_4$ ({prf:ref}`thm-wadge-complete`) and
$\boldsymbol{\Pi}^0_3\subseteq\boldsymbol{\Pi}^0_4$ ({prf:ref}`prop-hierarchy-inclusions`). In
the first two cases it is $\boldsymbol{\Pi}^0_3$, hence $\boldsymbol{\Pi}^0_4$, and so not
$\boldsymbol{\Sigma}^0_4$-hard ({prf:ref}`thm-wadge-complete`). This proves the equivalence.

Let $H$ be as in the statement, and let $\theta$, $\Theta$, $P_j=S_{h_j}$, and $T_j=R_{h_j}$ be as in
the proof of {prf:ref}`prop-hereditary-gap`; so $(P_j)$ is a nested sequence of finite-rank
projections that is eventually the identity on a dense subspace
({prf:ref}`lem-nested-projections`(3)), with error ideal
$\mathcal{E}(T)=\Theta^{-1}(\mathcal{C}\upharpoonright H)$. As $\Theta$ is a homeomorphism,
$\mathcal{E}(T)$ is not $\boldsymbol{\Sigma}^0_2$, and {prf:ref}`lem-singular-vectors` gives an
$\mathcal{E}(T)$-singular vector $w\in X^{**}$. The bidual error sets of $(P_j)$ are
$\{j:\|T_j^{**}w\|\geq\lambda\}=\theta^{-1}(D^{**}(w,\lambda)\cap H)$; so
$D^{**}(w,\lambda)\cap H\notin\mathcal{C}$ for every $\lambda>0$.

As $\mathcal{C}$ is not $\boldsymbol{\Sigma}^0_4$-hard, the hypothesis of
{prf:ref}`thm-bidual-width-sigma-four` fails for $w$: there are $\lambda>0$ and $m\geq1$ such that
every $A\in\mathcal{C}$ with $A\subseteq D^{**}(w,\lambda)$ belongs to
$\mathcal{G}_m(\widehat{a})$. Let $K=H\cap D^{**}(w,\lambda)$. Then $K\notin\mathcal{C}$ and
$\mathcal{C}\cap\mathcal{P}(K)\subseteq\mathcal{G}_m(\widehat{a})$, so $\mathcal{C}\upharpoonright K$
is a P-ideal on $K$ ({prf:ref}`cor-critical-p-ideal-width`). As $X$ is separable
({prf:ref}`lem-continuous-coordinates`(2)), $\mathcal{C}$ is analytic
({prf:ref}`lem-critical-ideal-analytic`), and so is its preimage $\mathcal{C}\upharpoonright K$
under the inclusion of $\mathcal{P}(K)$ in $\mathcal{P}(\mathbb{N})$
({prf:ref}`prop-analytic-closure`). It is $\boldsymbol{\Pi}^0_3$ by
{prf:ref}`cor-analytic-p-ideal-complexity`.
:::

(sec-bcc-polish-subgroups)=
## Polish critical ideals and coefficient subgroups

A critical ideal is a subgroup of the compact group $(\mathcal{P}(\mathbb{N}),\triangle)$, and the
coefficient sequences of the vectors of a Banach space with an ideal Schauder basis form a subgroup
of $\mathbb{F}^{\mathbb{N}}$. Both can be Polish subgroups, in the sense of
{prf:ref}`def-cc-polish-subgroup`, and their complexities are taken in the ambient groups.

:::{prf:corollary} Critical ideals that are Polish subgroups
:label: cor-polishable-critical-spectrum

Let $\widehat{a}$ be an ideal Schauder basis of a Banach space whose critical ideal $\mathcal{C}$ is a
Polish subgroup of $(\mathcal{P}(\mathbb{N}),\triangle)$, where $\triangle$ is symmetric difference.
Then $\mathcal{C}$ is an analytic P-ideal, so the coordinates of $\widehat{a}$ are continuous
({prf:ref}`cor-analytic-critical-borel`); it is $\boldsymbol{\Pi}^0_3$, and its complexity class
is $\boldsymbol{\Sigma}^0_2$ or $\boldsymbol{\Pi}^0_3$; in particular it is not
$\boldsymbol{\Sigma}^0_4$-complete. Both classes occur: the critical ideal of the unit vector basis of
$c_0$ is $\mathrm{Fin}$, a Polish subgroup with complexity class $\boldsymbol{\Sigma}^0_2$; and there
is an ideal Schauder basis with continuous coordinates of a real Banach space whose critical ideal is

$$
\mathcal{Z}_1=\{A\subseteq\mathbb{N}:\{n-1:n\in A\}\in\mathcal{Z}\},
$$

where $\mathcal{Z}$ is the density-zero ideal on $\{0,1,2,\dots\}$
({prf:ref}`def-density-zero-ideal`), a Polish subgroup with complexity class
$\boldsymbol{\Pi}^0_3$.
:::

:::{prf:proof}
By Solecki's theorem ({prf:ref}`thm-solecki-analytic-p-ideals`) $\mathcal{C}$ is an analytic
P-ideal, and the coordinates are continuous by {prf:ref}`cor-analytic-critical-borel`. So
$\mathcal{C}$ is $\boldsymbol{\Pi}^0_3$, and either $\boldsymbol{\Sigma}^0_2$ or
$\boldsymbol{\Pi}^0_3$-complete ({prf:ref}`cor-analytic-p-ideal-complexity`). It is proper
({prf:ref}`lem-continuous-coordinates`(1)), so it
is not $\boldsymbol{\Pi}^0_2$ ({prf:ref}`prop-proper-ideal-not-gdelta`); if it is
$\boldsymbol{\Sigma}^0_2$, its complement is not $\boldsymbol{\Sigma}^0_2$ and its complexity class is
$\boldsymbol{\Sigma}^0_2$. If it is $\boldsymbol{\Pi}^0_3$-complete, it is not
$\boldsymbol{\Sigma}^0_3$ ({prf:ref}`thm-wadge-complete`), so its complement is not
$\boldsymbol{\Pi}^0_3$, and its complexity class is $\boldsymbol{\Pi}^0_3$. A
$\boldsymbol{\Sigma}^0_4$-complete set is not $\boldsymbol{\Pi}^0_4$ ({prf:ref}`thm-wadge-complete`),
hence not $\boldsymbol{\Pi}^0_3$ ({prf:ref}`prop-hierarchy-inclusions`).

The unit vectors $e_n$ form a Schauder basis of $c_0$ ({prf:ref}`ex-schauder-bases`), with
biorthogonal functionals $e_n^*(t)=t_n$ in $c_0^*$ ({prf:ref}`def-schauder-basis`); so
$(e_n,e_n^*)$ is a biorthogonal system with continuous coordinates whose partial sums converge,
every error set is finite, and the error ideal of its remainders is $\mathrm{Fin}$. By
{prf:ref}`lem-continuous-coordinates`(3) it is an ideal Schauder basis with critical ideal
$\mathrm{Fin}$. The ideal $\mathrm{Fin}$ is a P-ideal, since every finite set is almost contained in
$\varnothing$, and it is $\boldsymbol{\Sigma}^0_2$ ({prf:ref}`def-fin-ideals`), hence analytic
({prf:ref}`prop-analytic-closure`);
so it is a Polish subgroup by {prf:ref}`thm-solecki-analytic-p-ideals`.

The second example rests on a construction that is not carried out here. It gives a real Banach space $X$, vectors $b_k\in X$, and
continuous linear functionals $b_k^*$ on $X$, for $k\in\{0,1,2,\dots\}$, with $b_k^*(b_l)=\delta_{kl}$,
such that the critical ideal $\mathcal{CR}(X,\widehat{b})$ on $\{0,1,2,\dots\}$ equals
$\mathcal{Z}$. In this construction the unit vectors $e_k$ form a
Schauder basis of $X$, and $b_k^*=e_k^*/p_k-e_{k+1}^*/p_{k+1}$ for nonzero numbers $p_k$; so the
functionals $b_k^*$ are continuous, as the coordinate functionals $e_k^*$ of a Schauder basis are
({prf:ref}`def-schauder-basis`), and they are biorthogonal to the $b_k$ by the same
construction. The ideal $\mathcal{CR}(X,\widehat{b})$ is determined as follows: an ideal on
$\{0,1,2,\dots\}$, which here contains the finite sets and may be the whole power set, contains
$\mathcal{CR}(X,\widehat{b})$ if and only if every set
$\{k:\|x-\sum_{l\leq k}b_l^*(x)b_l\|\geq\varepsilon\}$ belongs to it; applied to
$\mathcal{CR}(X,\widehat{b})$ itself and to the ideal generated by the finite sets and these sets,
this shows that $\mathcal{Z}$ is that ideal. Put $a_n=b_{n-1}$ and $a_n^*=b_{n-1}^*$ for $n\in\mathbb{N}$.
Then $(a_n,a_n^*)$ is a biorthogonal system with continuous coordinates, $S_n=\sum_{l\leq n-1}b_l^*(\cdot)b_l$,
and its error sets are the sets $\{k+1:\|x-\sum_{l\leq k}b_l^*(x)b_l\|\geq\varepsilon\}$; so the error
ideal of its remainders is $\mathcal{Z}_1$, which is proper. By
{prf:ref}`lem-continuous-coordinates`(3) it is an ideal Schauder basis with critical ideal
$\mathcal{Z}_1$. The ideal $\mathcal{Z}$ is a P-ideal that is $\boldsymbol{\Pi}^0_3$-complete
({prf:ref}`prop-density-zero-ideal`), hence analytic, and so is its image $\mathcal{Z}_1$ under
the homeomorphism induced by $n\mapsto n+1$; so $\mathcal{Z}_1$ is a Polish subgroup
({prf:ref}`thm-solecki-analytic-p-ideals`) with complexity class $\boldsymbol{\Pi}^0_3$, by the first
paragraph.
:::

Membership in a coefficient subgroup is convergence of the partial sums of a formal expansion along an
ideal, and a $\boldsymbol{\Sigma}^0_2$ ideal makes such convergence a $\boldsymbol{\Pi}^0_3$ condition.

:::{prf:lemma} Convergence along a $\boldsymbol{\Sigma}^0_2$ ideal
:label: lem-fsigma-convergence-test

Let $\mathcal{J}$ be a proper $\boldsymbol{\Sigma}^0_2$ ideal on $\mathbb{N}$ and $(Y,d)$ a complete
separable metric space. The set of sequences in $Y$ that $\mathcal{J}$-converge to some point of $Y$
is $\boldsymbol{\Pi}^0_3$ in $Y^{\mathbb{N}}$, with the product topology.
:::

:::{prf:proof}
Write $\mathcal{J}=\bigcup_lF_l$ with closed sets $F_l\subseteq\mathcal{P}(\mathbb{N})$, and let $K_l$
be the family of subsets of members of $F_l$; then $K_l\subseteq\mathcal{J}$, $K_l$ is closed under
subsets, and $\mathcal{J}=\bigcup_lK_l$. Each $K_l$ is closed: if $A_k\to A$ with $A_k\subseteq B_k\in F_l$,
by compactness of $\mathcal{P}(\mathbb{N})$ some subsequence of $(B_k)$ converges to some $B\in F_l$,
and every $n\in A$ lies in $A_k$, hence in $B_k$, for all large $k$, so $n\in B$ and $A\subseteq B$.

For $j\in\mathbb{N}$, $\varepsilon>0$, and $l$, the set $V=\{z\in Y^{\mathbb{N}}:\{n:d(z_n,z_j)>\varepsilon\}\in K_l\}$
is closed. Indeed, let $z\notin V$. The set $B=\{n:d(z_n,z_j)>\varepsilon\}$ is the limit of the sets
$B\cap[1,N]$, and the complement of $K_l$ is open, so some finite $E\subseteq B$ is not in $K_l$. The
set of $z'$ with $d(z'_n,z'_j)>\varepsilon$ for every $n\in E$ is open, contains $z$, and is disjoint
from $V$, as $K_l$ is closed under subsets. Hence
$W_{j,\varepsilon}=\{z:\{n:d(z_n,z_j)>\varepsilon\}\in\mathcal{J}\}$, the union over $l$ of these
closed sets, is $\boldsymbol{\Sigma}^0_2$.

We show that $z$ $\mathcal{J}$-converges to some point of $Y$ if and only if for every $k\geq1$ there
is $j$ with $z\in W_{j,2^{-k}}$. If $y$ is a $\mathcal{J}$-limit of $z$, then
$\{n:d(z_n,y)\geq2^{-k-1}\}\in\mathcal{J}$ is not all of $\mathbb{N}$, as $\mathcal{J}$ is proper;
choose $j$ outside it. If $d(z_n,z_j)>2^{-k}$, then $d(z_n,y)>2^{-k-1}$, so $z\in W_{j,2^{-k}}$.
Conversely, choose $j_k$ with $B_k=\{n:d(z_n,z_{j_k})>2^{-k}\}\in\mathcal{J}$. For $k,l$ the set
$B_k\cup B_l$ belongs to $\mathcal{J}$, so some $n$ lies outside it, and
$d(z_{j_k},z_{j_l})\leq2^{-k}+2^{-l}$. So $(z_{j_k})$ is a Cauchy sequence, with a limit $y$, and
$d(z_{j_k},y)\leq2^{-k}$. Given $\varepsilon>0$, choose $k$ with $2^{1-k}<\varepsilon$: if
$d(z_n,y)\geq\varepsilon$, then $d(z_n,z_{j_k})\geq\varepsilon-2^{-k}>2^{-k}$, so
$\{n:d(z_n,y)\geq\varepsilon\}\subseteq B_k\in\mathcal{J}$, and $z$ $\mathcal{J}$-converges to $y$
({prf:ref}`def-ideal-convergence`). Therefore the set of $\mathcal{J}$-convergent sequences is
$\bigcap_k\bigcup_jW_{j,2^{-k}}$, which is $\boldsymbol{\Pi}^0_3$
({prf:ref}`prop-hierarchy-closure` and {prf:ref}`prop-hierarchy-inclusions`).
:::

:::{prf:proposition} Complexity of coefficient subgroups
:label: prop-coefficient-spectrum

Let $\widehat{a}$ be an ideal Schauder basis with continuous coordinates of a real Banach space $X$, with
critical ideal $\mathcal{C}$, and suppose that $\mathcal{C}$ is contained in a proper
$\boldsymbol{\Sigma}^0_2$ ideal; by {prf:ref}`prop-compatible-fsigma` this holds if
$\mathcal{C}$ is not tall. The coefficient subgroup

$$
H=\{(a_n^*(x))_{n\geq1}:x\in X\}
$$

is a Polish subgroup of the additive group $\mathbb{R}^{\mathbb{N}}$, with the product topology, and
its complexity class is one of $\boldsymbol{\Sigma}^0_2$, $D(\boldsymbol{\Pi}^0_2)$, and
$\boldsymbol{\Pi}^0_3$. All three occur for Schauder bases: for the unit vector bases of $\ell^1$, of
the space $bv_0$ of sequences $t\in\mathbb{R}^{\mathbb{N}}$ with $t_n\to0$ and
$\|t\|_{\mathrm{var}}=\sum_n|t_n-t_{n+1}|<\infty$, normed by $\|\cdot\|_{\mathrm{var}}$, and of $c_0$,
the coefficient subgroups are $\ell^1$, $bv_0$, and $c_0$, with complexity classes
$\boldsymbol{\Sigma}^0_2$, $D(\boldsymbol{\Pi}^0_2)$, and $\boldsymbol{\Pi}^0_3$.
:::

:::{prf:proof}
*$H$ is a Polish subgroup.* By part (2) of {prf:ref}`lem-continuous-coordinates`, the space
$X$ is separable, so $(X,+)$ is a Polish group ({prf:ref}`ex-polish-spaces` and {prf:ref}`def-polish-group`),
and so is $\mathbb{R}^{\mathbb{N}}$. The coefficient map $x\mapsto(a_n^*(x))_n$ is a continuous
homomorphism, as the $a_n^*$ are continuous, with range $H$; so $H$ is a Polish subgroup
({prf:ref}`prop-cc-polish-subgroup-ranges`).

*$H$ is $\boldsymbol{\Pi}^0_3$.* Let $\mathcal{J}$ be a proper $\boldsymbol{\Sigma}^0_2$ ideal
containing $\mathcal{C}$, and for $t\in\mathbb{R}^{\mathbb{N}}$ put $z_N(t)=\sum_{n\leq N}t_na_n$. If
$t=(a_n^*(x))_n$, then $z_N(t)=S_Nx$, which $\mathcal{C}$-converges, hence $\mathcal{J}$-converges, to
$x$. If $(z_N(t))_N$ $\mathcal{J}$-converges to some $x\in X$, then $t_j=a_j^*(x)$ for every $j$ by
{prf:ref}`lem-continuous-coordinates`(3), so $t\in H$. Thus $H$ is the preimage of the set of
$\mathcal{J}$-convergent sequences in $X$ under the map $t\mapsto(z_N(t))_N$, which is continuous into
$X^{\mathbb{N}}$ since each $z_N(t)$ depends continuously on $t_1,\dots,t_N$; by
{prf:ref}`lem-fsigma-convergence-test` and {prf:ref}`prop-hierarchy-closure`, $H$ is
$\boldsymbol{\Pi}^0_3$.

*$H$ is not $\boldsymbol{\Pi}^0_2$.* If $t$ has finite support, then $x=\sum_nt_na_n$ has
$a_j^*(x)=t_j$, so $H$ contains the finitely supported sequences and is dense in
$\mathbb{R}^{\mathbb{N}}$. The sequence $t_n=n\|a_n^*\|$ is not in $H$: as $a_n^*(a_n)=1$, $\|a_n^*\|>0$,
and $|a_n^*(x)|\leq\|a_n^*\|\|x\|$ would give $n\leq\|x\|$ for all $n$. So $H$ is not closed, and by
{prf:ref}`thm-farah-solecki` it is not $\boldsymbol{\Pi}^0_2$.

*The complexity class.* If $H$ is $\boldsymbol{\Sigma}^0_2$, its complement is not
$\boldsymbol{\Sigma}^0_2$, and its complexity class is $\boldsymbol{\Sigma}^0_2$. If $H$ is
$\boldsymbol{\Sigma}^0_3$ but not $\boldsymbol{\Sigma}^0_2$, then $H$ is in $D(\boldsymbol{\Pi}^0_2)$ by
{prf:ref}`prop-cc-delta03`, as it is also $\boldsymbol{\Pi}^0_3$. Its complement is not in
$D(\boldsymbol{\Pi}^0_2)$: otherwise $H$ would be the union of a $\boldsymbol{\Sigma}^0_2$ set and a
$\boldsymbol{\Pi}^0_2$ set, and hence $\boldsymbol{\Sigma}^0_2$ or $\boldsymbol{\Pi}^0_2$ by
{prf:ref}`lem-cc-difference`. So its complexity class is $D(\boldsymbol{\Pi}^0_2)$. If $H$ is not
$\boldsymbol{\Sigma}^0_3$, its complement is not $\boldsymbol{\Pi}^0_3$, and its complexity class is
$\boldsymbol{\Pi}^0_3$.

*The examples.* The unit vectors form Schauder bases of $\ell^1$ and $c_0$
({prf:ref}`ex-schauder-bases`), with biorthogonal functionals $e_n^*(t)=t_n$. Their partial sums
converge, so every error set is finite, and by {prf:ref}`lem-continuous-coordinates`(3) they are
ideal Schauder bases with continuous coordinates and critical ideal $\mathrm{Fin}$, which is a proper
$\boldsymbol{\Sigma}^0_2$ ideal ({prf:ref}`def-fin-ideals`); their coefficient subgroups are the
spaces themselves. The set
$\ell^1=\bigcup_k\bigcap_N\{t:\sum_{n\leq N}|t_n|\leq k\}$ is $\boldsymbol{\Sigma}^0_2$, so its
complexity class is $\boldsymbol{\Sigma}^0_2$. For $c_0$, fix a bijection
$(i,j)\mapsto\langle i,j\rangle$ of $\mathbb{N}\times\mathbb{N}$ onto $\mathbb{N}$, and for
$a\subseteq\mathbb{N}\times\mathbb{N}$ let $t(a)_{\langle i,j\rangle}=1/i$ if $(i,j)\in a$ and $0$
otherwise. The map $a\mapsto t(a)$ is continuous, and $t(a)\in c_0$ if and only if for every $k$ only
finitely many $(i,j)\in a$ have $i\leq k$, that is, if and only if $a\in\mathrm{Fin}^{\omega}$. As
$\mathrm{Fin}^{\omega}$ is $\boldsymbol{\Pi}^0_3$-complete ({prf:ref}`def-fin-ideals`), it is not
$\boldsymbol{\Sigma}^0_3$ ({prf:ref}`thm-wadge-complete`), so $c_0$ is not $\boldsymbol{\Sigma}^0_3$
({prf:ref}`prop-hierarchy-closure`), and its complexity class is $\boldsymbol{\Pi}^0_3$.

For $bv_0$, the map sending $s\in\ell^1$ to $t$ with $t_n=\sum_{k\geq n}s_k$ is linear, has
$t_n-t_{n+1}=s_n$, $t_n\to0$, and $\|t\|_{\mathrm{var}}=\|s\|_1$, and is onto $bv_0$, since for
$t\in bv_0$ the sequence $s_n=t_n-t_{n+1}$ is in $\ell^1$ and $t_n=\sum_{k\geq n}s_k$ by telescoping, as
$t_n\to0$. So $bv_0$, with $\|\cdot\|_{\mathrm{var}}$, is a Banach space isometric to $\ell^1$. The
functionals $e_n^*(t)=t_n$ satisfy $|t_n|\leq\sum_{k\geq n}|t_k-t_{k+1}|\leq\|t\|_{\mathrm{var}}$, and
$\|t-\sum_{n\leq N}t_ne_n\|_{\mathrm{var}}=|t_{N+1}|+\sum_{n>N}|t_n-t_{n+1}|\to0$, so the unit vectors
form a Schauder basis of $bv_0$ ({prf:ref}`def-schauder-basis`); as for $\ell^1$ and $c_0$,
it is an ideal Schauder basis with continuous coordinates and critical ideal $\mathrm{Fin}$, and its
coefficient subgroup is $bv_0$. The set of $t$ with $\sum_n|t_n-t_{n+1}|<\infty$ is
$\bigcup_k\bigcap_N\{t:\sum_{n\leq N}|t_n-t_{n+1}|\leq k\}$, which is $\boldsymbol{\Sigma}^0_2$; for
such $t$ the sequence $(t_n)$ is Cauchy, so $t_n\to0$ if and only if $\liminf_n|t_n|=0$, and the set
$\bigcap_k\bigcap_N\bigcup_{n\geq N}\{t:|t_n|<1/k\}$ of $t$ with $\liminf_n|t_n|=0$ is
$\boldsymbol{\Pi}^0_2$. So $bv_0$ is in $D(\boldsymbol{\Pi}^0_2)$, hence $\boldsymbol{\Sigma}^0_3$
({prf:ref}`prop-hierarchy-inclusions`). It is not $\boldsymbol{\Sigma}^0_2$: suppose
$bv_0=\bigcup_jF_j$ with $F_j$ closed in $\mathbb{R}^{\mathbb{N}}$. Each $F_j$ is closed in $bv_0$ for
$\|\cdot\|_{\mathrm{var}}$, since the coordinates are continuous on $bv_0$, so by the Baire category
theorem ({prf:ref}`thm-baire-category`) some $F_j$ contains a ball
$\{t:\|t-t^0\|_{\mathrm{var}}<\rho\}$ of $bv_0$. For $0<c<\rho$ and $N\in\mathbb{N}$ the sequence
$t^0+c\mathbf{1}_{[1,N]}$, where $\mathbf{1}_{[1,N]}$ is the indicator sequence of $[1,N]$, lies in
this ball, since $\|c\mathbf{1}_{[1,N]}\|_{\mathrm{var}}=c$. Its coordinatewise limit $t^0+c\mathbf{1}$,
where $\mathbf{1}$ is the constant sequence $1$, lies in the closed set $F_j\subseteq bv_0$, although it
tends to $c\neq0$. So the complexity class of $bv_0$ is $D(\boldsymbol{\Pi}^0_2)$.
:::

In these three examples the critical ideal is $\mathrm{Fin}$. So a coefficient subgroup can have
complexity class $D(\boldsymbol{\Pi}^0_2)$, which no critical ideal has
({prf:ref}`cor-critical-not-difference-class`).

% history

Bases with respect to a filter grew out of statistical convergence, the convergence along the
sets of density one. In 2000 Connor, Ganichev, and Kadets described a sequence in $\ell^2$ whose
expansions converge statistically although it is not a Schauder basis (Example 1 of
{cite}`ConnorGanichevKadets2000`), and in 2001 Ganichev and Kadets defined bases with respect to
an arbitrary filter {cite:p}`GanichevKadets2001`. Kadets asked whether the coordinate
functionals of such a basis are always continuous. Kania and Swaczyna proved in 2021 that they
are when the filter is projective, assuming that there is a supercompact cardinal
{cite:p}`KaniaSwaczyna2021`. Two years later de Rancourt, Kania, and Swaczyna removed this
assumption for analytic filters (Theorem A of {cite}`DeRancourtKaniaSwaczyna2023`). They also
showed that a basis with continuous coordinates with respect to any filter is a basis with
respect to an analytic one (Theorem B of {cite}`DeRancourtKaniaSwaczyna2023`), and asked whether
that filter can be Borel, and of what least complexity (Question 2 of
{cite}`DeRancourtKaniaSwaczyna2023`). The existence of a filter basis with a discontinuous
coordinate is their Question 1.

Kwela and Swaczyna isolated the critical ideal from the proof of that theorem (Section 2.2 of
{cite}`KwelaSwaczyna2025`). Their paper of 2025 gives many examples in classical spaces, among
them a critical ideal that is not $\boldsymbol{\Sigma}^0_2$ (Proposition 6.1 of
{cite}`KwelaSwaczyna2025`), and realises every non-pathological analytic P-ideal as a critical
ideal (Theorem 7.1 of {cite}`KwelaSwaczyna2025`). The case of the density-zero ideal is
Corollary 7.2 of {cite}`KwelaSwaczyna2025`, which is used in
{prf:ref}`cor-polishable-critical-spectrum`. Avilés, Rosendal, Taylor, and Tradacete treated
filter bases of real spaces: the smallest compatible filter is described in Lemma 3.1 of
{cite}`AvilesRosendalTaylorTradacete2026`.

The results on Borel complexity on this page are due to Lupini and come from a preprint of
2026, posted on Zenodo, which has not been refereed {cite:p}`LupiniCriticalIdeals2026`. The
preprint proves the dichotomies and the trichotomy for critical ideals, with remarks on what the
arguments use Remarks 5.19 and 5.21 of {cite}`LupiniCriticalIdeals2026`; the form for nested
sequences of finite-rank projections is that of the proof of Proposition 5.26 of
{cite}`LupiniCriticalIdeals2026`. It obtains the bidual vectors of
{prf:ref}`lem-singular-vectors` and {prf:ref}`lem-random-sign-local-width` by random signs
(Lemmas 5.7 and 5.17 of {cite}`LupiniCriticalIdeals2026`), where the text uses Baire category
({prf:ref}`lem-sign-changes`). {prf:ref}`cor-question-11-5` concerns a question of Kwela and
Swaczyna, whether one Borel class contains a compatible ideal for every ideal Schauder basis
(Question 11.5 of {cite}`KwelaSwaczyna2025`): the answer is positive if and only if coordinates
are always continuous (Question 11.6 of {cite}`KwelaSwaczyna2025`), that is, if and only if
(Question 1 of {cite}`DeRancourtKaniaSwaczyna2023`) has a negative answer.

Two theorems on ideals are used throughout. Mazur represented the $\boldsymbol{\Sigma}^0_2$
ideals by lower semicontinuous submeasures in 1991 (Lemma 1.2 of {cite}`Mazur1991`), and Solecki
characterised the analytic P-ideals, which are the ideals that are Polish subgroups, in 1996
(Theorem 3.1 of {cite}`Solecki1996`). For {prf:ref}`prop-coefficient-spectrum` compare Lupini's
list of the complexity classes of the nonopen Polish subgroups of Polish groups (Amended Theorem
1.1 of {cite}`LupiniCorrigendum2026`), where $bv_0$ is also an example (Example 3 of
{cite}`LupiniCorrigendum2026`).

The definition of an ideal Schauder basis, with unique coefficients, is that of de Rancourt,
Kania, and Swaczyna, who speak of filters. In the paper of Kwela and Swaczyna the functionals are
part of the data and the basis is defined by the convergence of the partial sums alone; ideals
there live on $\{0,1,2,\dots\}$ and may be the whole power set.
