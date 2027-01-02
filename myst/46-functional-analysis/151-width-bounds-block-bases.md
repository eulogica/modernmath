(sec-width-bounds-block-bases)=
# Width bounds for block bases and their interleavings

A basis assembled from ordered bases of finite-dimensional blocks has a critical ideal that is a
P-ideal exactly when a fixed number of vectors covers every member of it up to a finite set, and these
covering widths are computed block by block. Conditions on the blocks bound the covering widths, for
bases in $\ell^p$-sums, in $c_0$-sums, and in sums over other sequence lattices, and for enumerations
that interleave the bases of the blocks. The criterion and the computation are
{prf:ref}`thm-global-width-criterion` and {prf:ref}`prop-block-witness-criterion`. The block
calculus extends to $\ell^p$-sums with $0<p<1$ ({prf:ref}`thm-quasi-banach-block-widths`) and to
sums over normalised Banach sequence lattices ({prf:ref}`thm-lattice-block-widths`). Local
compression of witnesses, which replaces any summable family of vectors by a fixed number of
vectors, carries over from the blocks to every order-preserving interleaving of their bases whose
error ideal is proper
({prf:ref}`thm-lattice-compression-transfer`). The width is at most $d$ when the local remainders
are uniformly bounded on subspaces of codimension at most $d$
({prf:ref}`prop-finite-codim-block-p`). A single vector suffices when every block basis falls into
a bounded number of consecutive uniformly basic pieces ({prf:ref}`thm-piecewise-basic-critical-p`),
and for every enumeration of the bases of blocks of bounded dimension
({prf:ref}`thm-interleaved-bounded-components`). It also suffices when the remainders differ from
those of uniformly unconditional bases by operators that use few coefficients, which overlap little
({prf:ref}`thm-sparse-remainders-width-one`); the proof chooses scalar multipliers by the
Lovász local lemma ({prf:ref}`thm-lovasz-local-lemma`). This applies to changes of basis
whose inverse matrices are uniformly banded, in particular to every fixed number of weighted summing
transforms ({prf:ref}`cor-banded-inverse-width-one` and {prf:ref}`cor-iterated-summing-width-one`),
and to banded triangular changes of an unconditional basis of an infinite-dimensional space
({prf:ref}`cor-infinite-banded-critical-p`). Finally, a class of blocks either has a uniform bound
on the widths of all its block sequences or yields a block sequence whose critical ideal is not a
P-ideal ({prf:ref}`prop-block-width-uniformity`).

On this page $\mathbb{N}=\{1,2,\dots\}$, $|B|$ is the number of elements of a finite set $B$, and
the conventions and notation of [](#sec-ideal-schauder-bases) are used: $[1,N]=\{1,\dots,N\}$;
Banach spaces are real or complex, with scalar field $\mathbb{F}$; operators are bounded linear maps;
for a biorthogonal system $\widehat{a}=(a_n,a_n^*)$, $S_n$, $R_n$, and $D(x,\varepsilon)$ are its
partial sums, remainders, and error sets ({prf:ref}`def-biorthogonal-system`); error ideals,
covering, and the global covering width levels $\mathcal{G}_m$ are as in
{prf:ref}`def-error-ideal`, and critical ideals as in {prf:ref}`def-ideal-schauder-basis`;
$\ell^p$-sums and $c_0$-sums of finite-dimensional spaces, with the maps $\pi_k$ and $\iota_k$, are as
in {prf:ref}`def-lp-sums-finite-dimensional`; block bases, the index set $\Lambda$ of pairs
$(k,r)$ identified with $\mathbb{N}$, the sections $A_k$, the local remainders $R_{k,r}$, the numbers
$b_{k,r}=\max\{1,\|R_{k,r}\|\}$, and the block endpoints are as in {prf:ref}`def-block-basis`,
with $P_{k,0}=0$ and $R_{k,0}=\mathrm{id}_{E_k}$; the local covering costs $c_{m,k}$ and
$\theta_{m,k}$ and the levels $\mathcal{C}_m$ are as in {prf:ref}`def-block-covering-costs`;
and finite-dimensional decompositions (FDDs), with their maps $P_k$ and the concatenation of ordered
bases of their spaces, are as in {prf:ref}`def-finite-dimensional-decomposition`. For an FDD
$(X_k)$ with ordered bases $(e_{k,1},\dots,e_{k,d_k})$ of its spaces, the local remainders are the
maps $R_{k,r}=\mathrm{id}_{X_k}-\sum_{s\leq r}e_{k,s}^*(\cdot)e_{k,s}$ on $X_k$, as in
{prf:ref}`prop-fdd-finite-window`. Ideals, P-ideals, tall ideals, and the topology of
power sets are as in {prf:ref}`def-ideal-countable-set`, and $\mathrm{Fin}$ as in
{prf:ref}`def-fin-ideals`; lower semicontinuous submeasures and the ideals
$\mathrm{Exh}(\varphi)$ are as in {prf:ref}`def-lsc-submeasure`; Banach sequence lattices are
as in {prf:ref}`def-banach-sequence-lattice`; and unconditional bases and their constants are
as in {prf:ref}`def-unconditional-basis`. The definitions and results of
[](#sec-ideals-natural-numbers) are stated for ideals on $\{0,1,2,\dots\}$; through the
bijection $n\mapsto n-1$, and through bijections onto the index sets used here, they are applied
without further comment, as on [](#sec-obstructions-critical-ideals). Power sets of countable
sets are identified with $2^{\mathbb{N}}$ through such bijections, and their Borel classes are those of
$2^{\mathbb{N}}$.

This page contains:

- [](#sec-wbb-small-exponents): one vector for finitely many linear maps, block bases in
  $\ell^p$-sums with $0<p<1$, and compact witnesses without local convexity;
- [](#sec-wbb-lattice-sums): sums over normalised Banach sequence lattices, their block
  calculus, enumerations and interleavings of block bases, and the transfer of local compression;
- [](#sec-wbb-geometric): finite sets of cuts, finite-codimensional control, consecutive
  basic pieces, and interleavings of blocks of bounded dimension;
- [](#sec-wbb-sparse): the local lemma, sparse domination of witnesses, remainders with
  sparse interactions, banded changes of basis, and weighted summing transforms;
- [](#sec-wbb-uniformity): a uniformity alternative for classes of blocks.

(sec-wbb-small-exponents)=
## Block bases in $\ell^p$-sums with $0<p<1$

:::{prf:definition} $\ell^p$-sums with $0<p<1$
:label: def-small-exponent-sums

Let $0<p<1$, and let $(E_k)_{k\geq1}$ be finite-dimensional normed spaces over $\mathbb{F}$. The
*$\ell^p$-sum* $X=(\bigoplus_kE_k)_{\ell^p}$ is the set of sequences $x=(x_k)$ with $x_k\in E_k$
and $\|x\|=(\sum_k\|x_k\|^p)^{1/p}<\infty$, with the metric $d(x,y)=\|x-y\|^p$; the maps $\pi_k$ and
$\iota_k$ and the finitely supported vectors are as in
{prf:ref}`def-lp-sums-finite-dimensional`. Suppose that the $E_k$ are nonzero, with ordered
bases $(e_{k,1},\dots,e_{k,d_k})$. The *block basis* of $X$ consists of the vectors
$a_{k,r}=\iota_ke_{k,r}$ and the linear functionals $a_{k,r}^*(x)=e_{k,r}^*(x_k)$, indexed by
$\Lambda$ and ordered as in {prf:ref}`def-block-basis`, whose notation is used. Its partial sums
$S_n$ and remainders $R_n=I-S_n$ are defined as in {prf:ref}`def-biorthogonal-system`, its
*error sets* are $D(x,\varepsilon)=\{n:\|R_nx\|\geq\varepsilon\}$, and its *critical
ideal* $\mathcal{C}$ is the ideal generated by $\mathrm{Fin}$ and the error sets. Vectors
$x_1,\dots,x_m\in X$ *cover* $A\subseteq\Lambda$ if
$A\subseteq^*\{n:\max_{i\leq m}\|R_nx_i\|\geq1\}$, and $\mathcal{G}_m$ is the family of sets
covered by $m$ vectors. The local covering costs $c_{m,k}(B)$, the numbers $\theta_{m,k}(B)$, and the
levels $\mathcal{C}_m$ are defined as in {prf:ref}`def-block-covering-costs` for the
$\ell^p$ case, with this $p$: $c_{m,k}(B)$ is the infimum of $\sum_{i\leq m}\|v_i\|^p$ over
$v_1,\dots,v_m\in E_k$ with $\max_i\|R_{k,r}v_i\|\geq1$ for every $r\in B$, and
$\mathcal{C}_m=\{A\subseteq\Lambda:\sum_k\theta_{m,k}(A_k)<\infty\}$. Ideal convergence in $X$ refers
to the metric $d$ ({prf:ref}`def-ideal-convergence`).
:::

:::{prf:lemma}
:label: lem-small-exponent-sums

Let $0<p<1$ and $X=(\bigoplus_kE_k)_{\ell^p}$.

1. For $x,y\in X$ and $t\in\mathbb{F}$, the sequences $x+y$ and $tx$ lie in $X$,
   $\|tx\|=|t|\|x\|$, $\|x+y\|^p\leq\|x\|^p+\|y\|^p$, and $\|x_k\|\leq\|x\|$ for every $k$. The map
   $d$ is a metric for which $X$ is complete, and the finitely supported vectors are dense in $X$.
2. Suppose that the $E_k$ are nonzero, with ordered bases, and let $\widehat{a}$ be the block basis.
   For $(k,r)\in\Lambda$ the remainder of $\widehat{a}$ at $(k,r)$ is
   $R_{(k,r)}x=(0,\dots,0,R_{k,r}x_k,x_{k+1},x_{k+2},\dots)$, with $R_{k,r}x_k$ in the $k$th place, so
   that

   $$
     \|R_{(k,r)}x\|^p=\|R_{k,r}x_k\|^p+\tau_k(x)^p,\qquad\tau_k(x)^p=\sum_{j>k}\|x_j\|^p,
   $$

   and $\tau_k(x)\to0$. Moreover $|a_{k,r}^*(x)|\leq\|e_{k,r}^*\|\|x\|$, where $\|e_{k,r}^*\|$ is the
   norm of $e_{k,r}^*$ as a functional on $E_k$.
:::

:::{prf:proof}
(1) For $a,b\geq0$, $(a+b)^p\leq a^p+b^p$: this is clear if $a+b=0$, and otherwise, with
$s=a/(a+b)$, it is $s^p+(1-s)^p\geq s+(1-s)=1$, since $t^p\geq t$ for $t\in[0,1]$. Hence
$\|x_k+y_k\|^p\leq(\|x_k\|+\|y_k\|)^p\leq\|x_k\|^p+\|y_k\|^p$, and summing over $k$ gives $x+y\in X$
and the inequality. Homogeneity and $\|x_k\|\leq\|x\|$ are clear. The map $d$ is symmetric, vanishes
only on the diagonal, and satisfies
$d(x,z)=\|(x-y)+(y-z)\|^p\leq d(x,y)+d(y,z)$. Let $(x^i)$ be Cauchy for $d$. For each $k$,
$\|x^i_k-x^j_k\|\leq d(x^i,x^j)^{1/p}$, so $(x^i_k)_i$ is Cauchy in $E_k$, which is complete
({prf:ref}`thm-finite-dimensional-norms`); let $x_k$ be its limit. Given $\varepsilon>0$, choose
$i_0$ with $d(x^i,x^j)\leq\varepsilon$ for $i,j\geq i_0$. Then
$\sum_{k\leq K}\|x^i_k-x^j_k\|^p\leq\varepsilon$ for every $K$; letting $j\to\infty$ and then
$K\to\infty$ gives $\sum_k\|x^i_k-x_k\|^p\leq\varepsilon$. So $x=x^i-(x^i-x)$ lies in $X$, and
$d(x^i,x)\leq\varepsilon$ for $i\geq i_0$. Finally, the distance from $x$ to its truncation
$(x_1,\dots,x_N,0,\dots)$ is $\sum_{k>N}\|x_k\|^p$, which tends to $0$.

(2) The partial sum at $(k,r)$ is $(x_1,\dots,x_{k-1},P_{k,r}x_k,0,\dots)$, which gives the formula,
and $\tau_k(x)^p$ is the tail of a convergent series. Linear functionals on $E_k$ are bounded
({prf:ref}`thm-finite-dimensional-norms`), and
$|a_{k,r}^*(x)|=|e_{k,r}^*(x_k)|\leq\|e_{k,r}^*\|\|x_k\|\leq\|e_{k,r}^*\|\|x\|$.
:::

:::{prf:lemma} One vector for finitely many linear maps
:label: lem-one-vector-finitely-many-maps

Let $B$ be a nonempty finite set, let $E$ and $E_r$ ($r\in B$) be normed spaces over $\mathbb{F}$, let
$T_r\colon E\to E_r$ be linear maps, and let $v_r\in E$ for $r\in B$. Then there are numbers
$\xi_r\in[-1,1]$, for $r\in B$, such that the vector $w=\sum_{r\in B}\xi_rv_r$ satisfies

$$
\|T_rw\|\geq\frac{\|T_rv_r\|}{|B|}\qquad(r\in B);
$$

and $\|w\|\leq\sum_{r\in B}\|v_r\|$.
:::

:::{prf:proof}
Let $n=|B|$, let $G$ be the set of the $n+1$ numbers $-1+2i/n$ with $0\leq i\leq n$, and for
$\xi\in G^B$ put $w(\xi)=\sum_{r\in B}\xi_rv_r$. Call $\xi$ *bad* for $r\in B$ if
$\|T_rw(\xi)\|<\|T_rv_r\|/n$. If $\xi,\xi'\in G^B$ differ exactly in the coordinate $r$, then
$\|T_rw(\xi)-T_rw(\xi')\|=|\xi_r-\xi'_r|\,\|T_rv_r\|\geq2\|T_rv_r\|/n$, so $\xi$ and $\xi'$ are not both
bad for $r$. So for given values of the other coordinates at most one value of $\xi_r$ makes $\xi$ bad
for $r$, and at most $(n+1)^{n-1}$ elements of $G^B$ are bad for $r$. As
$n(n+1)^{n-1}<(n+1)^n=|G^B|$, some $\xi\in G^B$ is bad for no $r\in B$, and $w=w(\xi)$ is as required. The
bound on $\|w\|$ is the triangle inequality.
:::

:::{prf:theorem} Block bases in $\ell^p$-sums with $0<p<1$
:label: thm-quasi-banach-block-widths

Let $0<p<1$, let $(E_k)$ be nonzero finite-dimensional normed spaces over $\mathbb{F}$ with ordered
bases, let $\widehat{a}$ be the block basis of $X=(\bigoplus_kE_k)_{\ell^p}$, and let $\mathcal{C}$
be its critical ideal.

1. $\mathcal{C}$ is proper and not tall. If $\mathcal{I}$ is a proper ideal and scalars
   $\beta_j$ are such that $\sum_{j\leq n}\beta_ja_j$ $\mathcal{I}$-converges to some $x\in X$, then
   $\beta_j=a_j^*(x)$ for every $j$. For a proper ideal $\mathcal{I}$, the partial sums $S_nx$
   $\mathcal{I}$-converge to $x$ for every $x\in X$ if and only if
   $\mathcal{C}\subseteq\mathcal{I}$; in particular they $\mathcal{C}$-converge to $x$.
2. For $m\geq1$ and $A\subseteq\Lambda$ the following are equivalent: $A\in\mathcal{C}_m$; there
   are $v_1,\dots,v_m\in X$ and $K$ such that $\max_i\|R_{k,r}(v_i)_k\|\geq1$ for every $k\geq K$ and
   $r\in A_k$; and $A\in\mathcal{G}_m$. Moreover $\mathcal{C}=\bigcup_m\mathcal{C}_m$, and
   $\mathcal{C}$ is a P-ideal if and only if $\mathcal{C}=\mathcal{C}_m$ for some $m$.
3. $\mathcal{C}_{m+l}=\{A\cup B:A\in\mathcal{C}_m,\ B\in\mathcal{C}_l\}$ for $m,l\geq1$, and
   $\mathcal{C}_m=\mathcal{C}_{m+1}$ implies $\mathcal{C}_m=\mathcal{C}$.
4. $\mathcal{C}$ is $\boldsymbol{\Sigma}^0_2$.
5. If $d=\sup_kd_k<\infty$, then
   $\mathcal{C}=\mathcal{C}_1=\{A\subseteq\Lambda:\sum_{(k,r)\in A}b_{k,r}^{-p}<\infty\}$.
6. Suppose that the $E_k$ are real, and let $E_k^{\mathbb{C}}$ be the complex vector spaces
   $E_k\times E_k$, with elements $u+iw$ and scalar multiplication as in
   {prf:ref}`def-complexification`, normed so that
   $\max\{\|u\|,\|w\|\}\leq\|u+iw\|\leq\|u\|+\|w\|$. With the ordered bases $(e_{k,r}+i0)_r$, let
   $\mathcal{C}^{\mathbb{C}}_m$ and $\mathcal{C}^{\mathbb{C}}$ be the levels and the critical ideal of
   the block basis of $(\bigoplus_kE_k^{\mathbb{C}})_{\ell^p}$. Then
   $\mathcal{C}^{\mathbb{C}}_m=\mathcal{C}_{2m}$ for every $m$, and $\mathcal{C}^{\mathbb{C}}=\mathcal{C}$.
:::

:::{prf:proof}
For $x\in X$ and $\varepsilon>0$ let $A(x,\varepsilon)=\{(k,r):\|R_{k,r}x_k\|\geq\varepsilon\}$ be
the local error sets. By {prf:ref}`lem-small-exponent-sums`(2),
$A(x,\varepsilon)\subseteq D(x,\varepsilon)$, and $D(x,\varepsilon)\setminus A(x,2^{-1/p}\varepsilon)$
lies in the finitely many blocks with $\tau_k(x)^p\geq\varepsilon^p/2$. So $\mathcal{C}$ is generated
by $\mathrm{Fin}$ and the local error sets. As $R_{k,d_k}=0$, no local error set contains a block
endpoint; so every member of $\mathcal{C}$ meets the infinite set of block endpoints in a finite set,
and $\mathcal{C}$ is proper and not tall.

(1) Let $\mathcal{I}$ be proper and suppose that
$y_n=\sum_{j\leq n}\beta_ja_j$ $\mathcal{I}$-converges to $x$. For $n\geq j$,
$a_j^*(y_n)=\beta_j$, and $|a_j^*(y_n)-a_j^*(x)|\leq\|e_j^*\|d(y_n,x)^{1/p}$ by
{prf:ref}`lem-small-exponent-sums`(2), where $e_j^*$ is the functional on the block of $j$ that
defines $a_j^*$. If $\beta_j\neq a_j^*(x)$, then $e_j^*\neq0$ and
$d(y_n,x)\geq(|\beta_j-a_j^*(x)|/\|e_j^*\|)^p>0$ for all $n\geq j$, so a cofinite set belongs to
$\mathcal{I}$, which is impossible for a proper ideal. Since $d(S_nx,x)=\|R_nx\|^p$, the set of
$n$ with $d(S_nx,x)\geq\varepsilon$ is the error set $D(x,\varepsilon^{1/p})$. So the partial sums
of every $x$ $\mathcal{I}$-converge to $x$ if and only if every error set lies in $\mathcal{I}$, that
is, as $\mathcal{I}$ contains the finite sets, if and only if $\mathcal{C}\subseteq\mathcal{I}$.

(2) Write $\mathcal{W}_m$ for the family of the sets $A$ described by the middle condition. Let
$A\in\mathcal{C}_m$. Only finitely many $k$ have $\theta_{m,k}(A_k)=1$; choose $K$ beyond them. For
$k\geq K$, $c_{m,k}(A_k)<1$, so there are $v_{1,k},\dots,v_{m,k}\in E_k$ with
$\max_i\|R_{k,r}v_{i,k}\|\geq1$ for $r\in A_k$ and $\sum_i\|v_{i,k}\|^p\leq c_{m,k}(A_k)+2^{-k}$; put
$v_{i,k}=0$ for $k<K$. Then $\sum_k\|v_{i,k}\|^p<\infty$, so $v_i=(v_{i,k})_k\in X$, and $A\in\mathcal{W}_m$.
If $A\in\mathcal{W}_m$, with $v_i$ and $K$, the vectors $(v_i)_k$ are admissible for $A_k$ when
$k\geq K$, so $\theta_{m,k}(A_k)\leq\sum_i\|(v_i)_k\|^p$, which is summable; so $A\in\mathcal{C}_m$.
If $A\in\mathcal{W}_m$, then $\|R_{(k,r)}v_i\|\geq\|R_{k,r}(v_i)_k\|$ shows that $v_1,\dots,v_m$
cover $A$, the blocks before $K$ being finite; so $A\in\mathcal{G}_m$. Conversely let
$x_1,\dots,x_m$ cover $A$. There is $K$ such that the exceptional finite set lies in the blocks before
$K$ and $\tau_k(x_i)^p<1/2$ for $k\geq K$ and every $i$. For $k\geq K$ and $r\in A_k$ some $i$ has
$\|R_{(k,r)}x_i\|^p\geq1$, hence $\|R_{k,r}(x_i)_k\|^p\geq1/2$; so the vectors $2^{1/p}x_i$ show that
$A\in\mathcal{W}_m$.

The family $\mathcal{C}$ is the union of the $\mathcal{G}_m$: by homogeneity,
$\|R_n(x/\varepsilon)\|\geq1$ if and only if $\|R_nx\|\geq\varepsilon$, so
$A\subseteq F\cup\bigcup_{i\leq m}D(x_i,\varepsilon_i)$ with $F$ finite exactly when the vectors
$x_i/\varepsilon_i$ cover $A$, and members described with no error set are finite. Every
$\mathcal{C}_m$ is closed under subsets and finite changes, and the levels increase with $m$, since
adding zero vectors does not change a cover. If no $\mathcal{C}_m$ equals $\mathcal{C}$, choose
$A_m\in\mathcal{C}\setminus\mathcal{C}_m$. A set $A\in\mathcal{C}$ with $A_m\subseteq^*A$ for every
$m$ lies in some $\mathcal{C}_M$, and then $A_m\in\mathcal{C}_M\subseteq\mathcal{C}_m$ for $m\geq M$, a
contradiction; so if $\mathcal{C}$ is a P-ideal, it equals some $\mathcal{C}_m$. Conversely suppose
$\mathcal{C}=\mathcal{C}_m$, and let $A_1,A_2,\dots\in\mathcal{C}$. The sets
$B_j=A_1\cup\dots\cup A_j$ lie in $\mathcal{C}_m$; choose $K_1<K_2<\cdots$ with
$\sum_{k\geq K_j}\theta_{m,k}((B_j)_k)<2^{-j}$, and let $A$ be the set whose section in the block $k$
is $(B_j)_k$ for $K_j\leq k<K_{j+1}$, and empty for $k<K_1$. Then
$\sum_k\theta_{m,k}(A_k)\leq\sum_j2^{-j}$, so $A\in\mathcal{C}$, and $A_i\subseteq^*A$ for every $i$,
since every point of $A_i$ in a block $k\geq K_i$ lies in $B_j$ for the $j\geq i$ with
$K_j\leq k<K_{j+1}$. So $\mathcal{C}$ is a P-ideal.

(3) By (2), $\mathcal{C}_j=\mathcal{G}_j$ for every $j$. Joining witnesses $x_1,\dots,x_m$ for $A$
and $x_1',\dots,x_l'$ for $B$ gives witnesses for $A\cup B$. Conversely, if $x_1,\dots,x_{m+l}$
cover $C$, let $A=\{n\in C:\max_{i\leq m}\|R_nx_i\|\geq1\}$ and $B=C\setminus A$; then
$x_1,\dots,x_m$ cover $A$ and $x_{m+1},\dots,x_{m+l}$ cover $B$. If $\mathcal{C}_m=\mathcal{C}_{m+1}$,
then by this and induction on $r$,
$\mathcal{C}_{m+r+1}=\{A\cup B:A\in\mathcal{C}_{m+r},\ B\in\mathcal{C}_1\}=\mathcal{C}_{m+1}=\mathcal{C}_m$
for every $r\geq0$, and $\mathcal{C}_m=\mathcal{C}$ by (2).

(4) The number $\theta_{m,k}(A_k)$ depends only on the finitely many coordinates of $A$ in the block
$k$, so for each $N$ the family $\{A:\sum_{k\leq K}\theta_{m,k}(A_k)\leq N\}$ is clopen, and
$\{A:\sum_k\theta_{m,k}(A_k)\leq N\}$, its intersection over $K$, is closed. Hence $\mathcal{C}_m$,
the union over $N$, and $\mathcal{C}$, the union over $m$, are $\boldsymbol{\Sigma}^0_2$
({prf:ref}`prop-hierarchy-closure`).

(5) Let $\mathcal{S}$ be the displayed family of weighted sets. If $(k,r)\in A(x,\varepsilon)$, then
$\varepsilon\leq\|R_{k,r}x_k\|\leq b_{k,r}\|x_k\|$, so

$$
\sum_{(k,r)\in A(x,\varepsilon)}b_{k,r}^{-p}\leq d\varepsilon^{-p}\sum_k\|x_k\|^p<\infty.
$$

As
$\mathcal{S}$ contains the finite sets and is closed under subsets and finite unions, and
$\mathcal{C}$ is generated by $\mathrm{Fin}$ and the local error sets, $\mathcal{C}\subseteq\mathcal{S}$.
Conversely let $A\in\mathcal{S}$. Block endpoints have $b_{k,d_k}=1$, so $A$ contains only finitely
many of them. For $r<d_k$, $R_{k,r}$ is a nonzero projection, so $\|R_{k,r}\|\geq1$ and
$b_{k,r}=\|R_{k,r}\|$; choose $v_{k,r}\in E_k$ with $\|v_{k,r}\|\leq1$ and
$\|R_{k,r}v_{k,r}\|\geq b_{k,r}/2$. For every $k$ let $B_k=A_k\setminus\{d_k\}$, which has at most $d$
elements. If $B_k\neq\varnothing$, {prf:ref}`lem-one-vector-finitely-many-maps`, applied to the maps
$R_{k,r}$ and the vectors $v_{k,r}$ for $r\in B_k$, gives $w_k\in E_k$ with $\|w_k\|\leq d$ and
$\|R_{k,r}w_k\|\geq b_{k,r}/(2d)$ for $r\in B_k$; put $\beta_k=\max_{r\in B_k}b_{k,r}^{-1}$ and
$x_k=2d\beta_kw_k$. If $B_k=\varnothing$, put $x_k=0$. Then
$\sum_k\|x_k\|^p\leq(2d^2)^p\sum_{(k,r)\in A}b_{k,r}^{-p}<\infty$, so $x=(x_k)_k\in X$, and
$\|R_{k,r}x_k\|\geq\beta_kb_{k,r}\geq1$ for $r\in B_k$. So the single vector $x$ satisfies the middle
condition of (2) for $A$ minus its finitely many endpoints, with $K=1$. Hence $A\in\mathcal{C}_1$, and
$\mathcal{S}\subseteq\mathcal{C}_1\subseteq\mathcal{C}$.

(6) For a sequence $z=(z_k)$ with $z_k=u_k+iw_k\in E_k^{\mathbb{C}}$,
$\|u_k\|,\|w_k\|\leq\|z_k\|$ and $\|z_k\|^p\leq(\|u_k\|+\|w_k\|)^p\leq\|u_k\|^p+\|w_k\|^p$, so $z$
lies in the complex sum if and only if $u=(u_k)$ and $w=(w_k)$ lie in the real one. The local
remainders of the complex block basis are $R_{k,r}u_k+iR_{k,r}w_k$. If real vectors
$u_1,\dots,u_{2m}$ satisfy the middle condition of (2) for $A$, so do the complex vectors
$u_i+iu_{m+i}$, $i\leq m$, since $\|R_{k,r}u+iR_{k,r}w\|\geq\max\{\|R_{k,r}u\|,\|R_{k,r}w\|\}$; so
$\mathcal{C}_{2m}\subseteq\mathcal{C}^{\mathbb{C}}_m$. If complex vectors $u_i+iw_i$, $i\leq m$,
satisfy it, then $\|R_{k,r}u+iR_{k,r}w\|\geq1$ implies
$\max\{\|R_{k,r}u\|,\|R_{k,r}w\|\}\geq1/2$, so the $2m$ real vectors $2u_i$ and $2w_i$ satisfy it;
so $\mathcal{C}^{\mathbb{C}}_m\subseteq\mathcal{C}_{2m}$. Taking unions,
$\mathcal{C}^{\mathbb{C}}=\mathcal{C}$ by (2).
:::

:::{prf:proposition} Compact witnesses without local convexity
:label: prop-quasi-banach-compact-witnesses

Let $0<p<1$, let $X=(\bigoplus_kE_k)_{\ell^p}$, and let $\widehat{a}=(a_n,a_n^*)$ be a biorthogonal
system in $X$, that is, vectors $a_n\in X$ and linear functionals $a_n^*$ on $X$ with
$a_n^*(a_m)=\delta_{nm}$, with partial sums $S_n$, remainders $R_n=I-S_n$, and error sets
$D(x,\varepsilon)=\{n:\|R_nx\|\geq\varepsilon\}$. Let $K=\{x\in X:\|x\|^p\leq1/2\}$, with the topology
of coordinatewise convergence, that is, the topology induced by the product of the norm topologies of
the $E_k$.

1. $K$ is compact.
2. Suppose that the linear span of the $a_n$ is dense in $X$ and that every $S_n$ is continuous
   from $K$ to $X$ with the metric $d$. Then the ideal generated by $\mathrm{Fin}$ and the error sets
   is $\boldsymbol{\Sigma}^0_2$.
3. The linear span of the $a_n$ is dense in $X$ if for some proper ideal $\mathcal{I}$ the partial
   sums $S_nx$ $\mathcal{I}$-converge to $x$ for every $x\in X$.

In particular, the critical ideal of the block basis is $\boldsymbol{\Sigma}^0_2$.
:::

:::{prf:proof}
(1) Every $x\in K$ has $\|x_k\|\leq2^{-1/p}$, so $K$ lies in the product of the closed balls of
radius $2^{-1/p}$ of the $E_k$, which is compact by {prf:ref}`thm-riesz-compact-ball` and
{prf:ref}`thm-tychonoff`. The set $K$ is closed in this product: if $x\notin K$, then
$\sum_{k\leq N}\|x_k\|^p>1/2$ for some $N$, and this inequality holds on a neighbourhood of $x$. A
closed subset of a compact space is compact.

(2) For $m\geq1$ let $\mathcal{K}_m$ be the family of sets $A$ for which there are
$z_1,\dots,z_m\in K$ with $\max_i\|S_nz_i\|^p\geq1$ for every $n\in A$. The set of
$(A,z_1,\dots,z_m)\in2^{\mathbb{N}}\times K^m$ with this property is the intersection over $n$ of the
closed sets $\{n\notin A\}\cup\bigcup_{i\leq m}\{\|S_nz_i\|^p\geq1\}$, hence compact; its projection
$\mathcal{K}_m$ is compact, hence closed in $2^{\mathbb{N}}$ ({prf:ref}`thm-compact-sets-hausdorff`(2)).
By {prf:ref}`lem-small-exponent-sums`(1), $\|S_nz\|^p\leq\|R_nz\|^p+\|z\|^p$. So if
$A\in\mathcal{K}_m$, every $n\in A$ has $\|R_nz_i\|^p\geq1-1/2$ for some $i$, and
$A\subseteq\bigcup_iD(z_i,2^{-1/p})$. Conversely let $A\subseteq F\cup\bigcup_{i\leq m}D(x_i,\varepsilon_i)$
with $F$ finite. The vectors $y_i=2^{1/p}x_i/\varepsilon_i$ satisfy $\|R_ny_i\|^p\geq2$ for
$n\in D(x_i,\varepsilon_i)$. By density choose $d_i$ in the span of the $a_n$ with
$\|y_i-d_i\|^p\leq1/2$, and $N$ with $R_nd_i=0$ for $n\geq N$, which is possible since
$R_na_j=a_j-\sum_{l\leq n}a_l^*(a_j)a_l=0$ for $n\geq j$. The vectors $z_i=y_i-d_i$ lie in $K$, and
for $n\in D(x_i,\varepsilon_i)$ with $n\geq N$,
$\|S_nz_i\|^p\geq\|R_nz_i\|^p-\|z_i\|^p\geq2-1/2\geq1$. So $A\setminus(F\cup[1,N))\in\mathcal{K}_m$,
and the ideal is the countable union of the closed families $\{A:A\setminus F\in\mathcal{K}_m\}$, over
$m\geq1$ and finite sets $F$; it is $\boldsymbol{\Sigma}^0_2$ by
{prf:ref}`prop-hierarchy-closure`.

(3) Let $V$ be the closure of the span. Every $S_nx$ lies in $V$. If $x\notin V$, there is
$\delta>0$ with $d(v,x)\geq\delta$ for every $v\in V$, so every $n$ has $d(S_nx,x)\geq\delta$; then
$\mathbb{N}\in\mathcal{I}$, which is impossible.

For the block basis, each partial sum of $x$ is a continuous function of finitely many coordinates
of $x$, so it is continuous on $K$. The span of the vectors $a_n$ is the set of finitely supported
vectors, which is dense by {prf:ref}`lem-small-exponent-sums`(1). The critical ideal of the block
basis is the ideal generated by $\mathrm{Fin}$ and the error sets, by
{prf:ref}`def-small-exponent-sums`.
:::

(sec-wbb-lattice-sums)=
## Sums over normalised Banach sequence lattices

:::{prf:definition} Unconditional finite-dimensional decompositions
:label: def-unconditional-fdd

An FDD $(X_k)$ of a Banach space $X$, with maps $P_k$, is *unconditional* if for every $x\in X$
the series $\sum_kP_kx$ converges unconditionally, in the sense of
{prf:ref}`def-unconditional-convergence`.
:::

:::{prf:definition} Sums over normalised Banach sequence lattices
:label: def-outer-lattice-sum

A Banach sequence lattice $E$ is *normalised* if $\|e_n\|_E=1$ for every $n$. For such $E$ and
finite-dimensional normed spaces $(E_k)_{k\geq1}$ over $\mathbb{F}$, the *$E$-sum*
$X=(\bigoplus_kE_k)_E$ is the space of sequences $x=(x_k)$ with $x_k\in E_k$ and
$(\|x_k\|)_k\in E$, with the norm $\|x\|=\|(\|x_k\|)_k\|_E$; the maps $\pi_k$ and $\iota_k$ and the
finitely supported vectors are as in {prf:ref}`def-lp-sums-finite-dimensional`. If the $E_k$
are nonzero, with ordered bases $(e_{k,1},\dots,e_{k,d_k})$, the *block basis* of $X$ is
$a_{k,r}=\iota_ke_{k,r}$, $a_{k,r}^*(x)=e_{k,r}^*(x_k)$, indexed by $\Lambda$ and ordered as in
{prf:ref}`def-block-basis`, whose notation $P_{k,r}$, $R_{k,r}$, $b_{k,r}$, $A_k$, and block
endpoints is used. For $m\geq1$, $k\geq1$, and $B\subseteq\{1,\dots,d_k\}$, the *lattice
covering cost* $c^E_{m,k}(B)$ is the infimum of $\max_{i\leq m}\|v_i\|$ over
$v_1,\dots,v_m\in E_k$ with $\max_i\|R_{k,r}v_i\|\geq1$ for every $r\in B$, with
$\inf\varnothing=\infty$; put $\theta^E_{m,k}(B)=\min\{1,c^E_{m,k}(B)\}$ and

$$
\mathcal{C}^E_m=\bigl\{A\subseteq\Lambda:(\theta^E_{m,k}(A_k))_k\in E\bigr\}.
$$

For $B\subseteq\{1,\dots,d_k\}$ put $\omega_k(B)=\max_{r\in B}b_{k,r}^{-1}$, with
$\max\varnothing=0$.
:::

:::{prf:lemma}
:label: lem-outer-lattice-sum

Let $E$ be a normalised Banach sequence lattice, let $(E_k)$ be finite-dimensional normed spaces,
and let $X=(\bigoplus_kE_k)_E$.

1. $E\subseteq c_0$, and $|u_n|\leq\|u\|_E$ for $u\in E$. If $x\in X$ and $y=(y_k)$, with
   $y_k\in E_k$, satisfies $\|y_k\|\leq|u_k|$ for every $k$ and some $u\in E$, then $y\in X$ and
   $\|y\|\leq\|u\|_E$. In particular $\|x_k\|\leq\|x\|$ for every $k$.
2. $X$ is a Banach space, the spaces $\iota_k(E_k)$ form an unconditional FDD of $X$ with maps
   $\iota_k\pi_k$, and $\tau_k(x)=\|(0,\dots,0,x_{k+1},x_{k+2},\dots)\|$ tends to $0$ for every
   $x\in X$.
3. Suppose that the $E_k$ are nonzero, with ordered bases. The remainder of the block basis at
   $(k,r)$ is $R_{(k,r)}x=(0,\dots,0,R_{k,r}x_k,x_{k+1},x_{k+2},\dots)$, with $R_{k,r}x_k$ in the $k$th
   place, and $\|R_{k,r}x_k\|\leq\|R_{(k,r)}x\|\leq\|R_{k,r}x_k\|+\tau_k(x)$. The block basis is the
   concatenation of the given ordered bases of the FDD $(\iota_k(E_k))$.
4. For $1\leq p<\infty$ the space $\ell^p$, and also $c_0$, are normalised Banach sequence
   lattices, and for them $X$ is the $\ell^p$-sum, respectively the $c_0$-sum, of
   {prf:ref}`def-lp-sums-finite-dimensional`, with the same norm.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-banach-sequence-lattice-basics`(1), $|u_n|=|u_n|\|e_n\|_E\leq\|u\|_E$. For
$u\in E$, $u-\sum_{n<k}u_ne_n$ tends to $0$ in $E$ by {prf:ref}`def-banach-sequence-lattice`,
so $|u_k|\leq\|u-\sum_{n<k}u_ne_n\|_E\to0$. If $\|y_k\|\leq|u_k|$, then $(\|y_k\|)_k\in E$ with
norm at most $\|u\|_E$ by solidity. Applied to $u=\|x_k\|e_k$ and $|u|\leq(\|x_j\|)_j$, solidity gives
$\|x_k\|\leq\|x\|$.

(2) Since $\|x_k+y_k\|\leq\|x_k\|+\|y_k\|$ and $E$ is a solid linear space, $X$ is a linear space and
$\|x+y\|\leq\|(\|x_k\|+\|y_k\|)_k\|_E\leq\|x\|+\|y\|$; the other norm axioms follow from those of $E$
and of the $E_k$. Let $(x^i)$ be a Cauchy sequence in $X$. By (1), every $(x^i_k)_i$ is Cauchy in
$E_k$, which is complete ({prf:ref}`thm-finite-dimensional-norms`); let $x_k$ be its limit.
Choose $i_1<i_2<\cdots$ with $\|x^{i_{l+1}}-x^{i_l}\|<2^{-l}$, and let
$u^l=(\|x^{i_{l+1}}_k-x^{i_l}_k\|)_k\in E$. As $E$ is complete and $\sum_l\|u^l\|_E<\infty$, the series
$w^L=\sum_{l\geq L}u^l$ converge in $E$, with $\|w^L\|_E\leq2^{1-L}$, and their coordinates are
$\sum_{l\geq L}u^l_k$, the coordinates being continuous by (1). Then
$\|x_k-x^{i_L}_k\|\leq\sum_{l\geq L}u^l_k=w^L_k$, so by (1) $x-x^{i_L}\in X$ and
$\|x-x^{i_L}\|\leq2^{1-L}$. Hence $x\in X$, the subsequence converges to $x$, and so does the Cauchy
sequence $(x^i)$.

For $x\in X$ let $u=(\|x_k\|)_k$. By (1), $\tau_N(x)=\|u-\sum_{k\leq N}u_ke_k\|_E$, which tends to
$0$ by {prf:ref}`def-banach-sequence-lattice`; that is, $\sum_k\iota_kx_k$ converges to $x$. If
$\sum_k\iota_ky_k$ converges to $x$ with $y_k\in E_k$, applying the map $\pi_j$, which is linear and
bounded by (1), gives $y_j=x_j$. So the spaces $\iota_k(E_k)$ form an FDD with maps $\iota_k\pi_k$.
For $J\subseteq\mathbb{N}$, the sequence equal to $x_k$ for $k\in J$ and to $0$ otherwise lies in $X$
by (1), and its expansion is the subseries $\sum_{k\in J}\iota_kx_k$; so every subseries converges,
and the FDD is unconditional ({prf:ref}`def-unconditional-convergence`).

(3) The partial sum at $(k,r)$ is $(x_1,\dots,x_{k-1},P_{k,r}x_k,0,\dots)$, which gives the formula.
The norm sequence of $R_{(k,r)}x$ dominates $\|R_{k,r}x_k\|e_k$, so (1) gives the first inequality,
and the second is the triangle inequality, as $\|\iota_kv\|=\|v\|$ for $v\in E_k$. The last
statement is {prf:ref}`def-finite-dimensional-decomposition`.

(4) These are Banach spaces ({prf:ref}`ex-sequence-spaces`), solid, with
$\|e_n\|=1$. The norm of $x-\sum_{n\leq N}x_ne_n$ is $(\sum_{n>N}|x_n|^p)^{1/p}$, respectively
$\sup_{n>N}|x_n|$, and tends to $0$. The two sum norms are those of $\ell^p$ and
$c_0$ applied to $(\|x_k\|)_k$ ({prf:ref}`def-lp-sums-finite-dimensional`).
:::

:::{prf:theorem} Block bases over normalised sequence lattices
:label: thm-lattice-block-widths

Let $E$ be a normalised Banach sequence lattice, and let $(E_k)$ be a sequence of nonzero
finite-dimensional normed spaces with ordered bases. Let $\widehat{a}$ be the block basis of
$X=(\bigoplus_kE_k)_E$, and let $\mathcal{C}$ be its critical ideal.

1. $\widehat{a}$ is an ideal Schauder basis with continuous coordinates, and $\mathcal{C}$ is
   proper and not tall.
2. For $m\geq1$ and $A\subseteq\Lambda$ the following are equivalent: $A\in\mathcal{C}^E_m$;
   there are $v_1,\dots,v_m\in X$ and $K$ such that $\max_i\|R_{k,r}(v_i)_k\|\geq1$ for every
   $k\geq K$ and $r\in A_k$; and $A\in\mathcal{G}_m(\widehat{a})$. Moreover
   $\mathcal{C}=\bigcup_m\mathcal{C}^E_m$, and $\mathcal{C}$ is a P-ideal if and only if
   $\mathcal{C}=\mathcal{C}^E_m$ for some $m$.
3. $\mathcal{C}^E_{m+l}=\{A\cup B:A\in\mathcal{C}^E_m,\ B\in\mathcal{C}^E_l\}$ for $m,l\geq1$, and
   $\mathcal{C}^E_m=\mathcal{C}^E_{m+1}$ implies $\mathcal{C}^E_m=\mathcal{C}$.
4. Every $\mathcal{C}^E_m$ is $\boldsymbol{\Pi}^0_3$, and $\mathcal{C}$ is
   $\boldsymbol{\Sigma}^0_4$. If the closed unit ball of $E$ is closed in $\mathbb{F}^{\mathbb{N}}$
   with the product topology, then every $\mathcal{C}^E_m$ and $\mathcal{C}$ are
   $\boldsymbol{\Sigma}^0_2$.
5. If $d=\sup_kd_k<\infty$, then
   $\mathcal{C}=\mathcal{C}^E_1=\{A\subseteq\Lambda:(\omega_k(A_k))_k\in E\}$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-outer-lattice-sum`(2) and (3), $\widehat{a}$ is the concatenation of ordered
bases of the spaces of an FDD with nonzero spaces; {prf:ref}`prop-nontall-fdd` applies.

(2) Identify $\iota_k(E_k)$ with $E_k$, which is isometric by {prf:ref}`lem-outer-lattice-sum`(3);
the local remainders of {prf:ref}`prop-fdd-finite-window` become the maps $R_{k,r}$, and
its family $\mathcal{W}_m$ is the family of the sets described by the middle condition. By that
proposition, $\mathcal{W}_m=\mathcal{G}_m(\widehat{a})$ and $\mathcal{C}=\bigcup_m\mathcal{W}_m$. We
show that $\mathcal{C}^E_m=\mathcal{W}_m$. If $B\neq\varnothing$, every admissible family for
$c^E_{m,k}(B)$ has a vector $v_i$ with $1\leq\|R_{k,r}v_i\|\leq\|R_{k,r}\|\|v_i\|$, so
$c^E_{m,k}(B)>0$; and $c^E_{m,k}(\varnothing)=0$.

Let $A\in\mathcal{C}^E_m$, and put $\theta_k=\theta^E_{m,k}(A_k)$. Since $(\theta_k)$ lies in $E$,
which is contained in $c_0$ by {prf:ref}`lem-outer-lattice-sum`(1), there is $K$ with $\theta_k<1$
for $k\geq K$. For such $k$
with $A_k\neq\varnothing$, $0<c^E_{m,k}(A_k)<2\theta_k$, so there are $v_{1,k},\dots,v_{m,k}$ with
$\max_i\|R_{k,r}v_{i,k}\|\geq1$ for $r\in A_k$ and $\|v_{i,k}\|\leq2\theta_k$; put $v_{i,k}=0$
otherwise. By {prf:ref}`lem-outer-lattice-sum`(1) the sequences $v_i=(v_{i,k})_k$ lie in $X$, and
they show that $A\in\mathcal{W}_m$. Conversely let $v_1,\dots,v_m$ and $K$ witness
$A\in\mathcal{W}_m$. For $k\geq K$, the vectors $(v_i)_k$ are admissible for $A_k$, so
$\theta^E_{m,k}(A_k)\leq\sum_i\|(v_i)_k\|$; for $k<K$, $\theta^E_{m,k}(A_k)\leq1$. So
$(\theta^E_{m,k}(A_k))_k$ is dominated by $\sum_i(\|(v_i)_k\|)_k+\sum_{k<K}e_k\in E$, and lies in $E$ by
solidity.

By (1) and {prf:ref}`lem-continuous-coordinates`(1), $\mathcal{C}$ is the error ideal of the
remainders, and {prf:ref}`cor-critical-p-ideal-width` gives the last assertion.

(3) This is {prf:ref}`lem-global-width-levels`(2) and (4), by (2).

(4) The first assertion is {prf:ref}`prop-fdd-finite-window`(3), by (2). Suppose that the
closed unit ball $B_E$ is closed in $\mathbb{F}^{\mathbb{N}}$. By
{prf:ref}`lem-outer-lattice-sum`(1), $B_E$ lies in the product of closed unit discs of
$\mathbb{F}$, which is compact ({prf:ref}`thm-heine-borel` and {prf:ref}`thm-tychonoff`); so every
$nB_E$ is compact, hence closed ({prf:ref}`thm-compact-sets-hausdorff`(2)), and $E=\bigcup_nnB_E$
is $\boldsymbol{\Sigma}^0_2$ in $\mathbb{F}^{\mathbb{N}}$. The map
$A\mapsto(\theta^E_{m,k}(A_k))_k$ from $2^\Lambda$ to $\mathbb{F}^{\mathbb{N}}$ is continuous, since
its $k$th coordinate depends only on the finitely many coordinates of $A$ in the block $k$. So
$\mathcal{C}^E_m$, the preimage of $E$, is $\boldsymbol{\Sigma}^0_2$, and so is the countable union
$\mathcal{C}$ ({prf:ref}`prop-hierarchy-closure`).

(5) Write $\mathcal{S}$ for the last family. Let $A\in\mathcal{C}$. By (2) there are
$v_1,\dots,v_m$ and $K$ with $\max_i\|R_{k,r}(v_i)_k\|\geq1$ for $k\geq K$ and $r\in A_k$. Then
$1\leq b_{k,r}\max_i\|(v_i)_k\|$, so $\omega_k(A_k)\leq\sum_i\|(v_i)_k\|$ for $k\geq K$, and
$\omega_k\leq1$ always, since $b_{k,r}\geq1$. As in (2), solidity gives $A\in\mathcal{S}$.

Let $A\in\mathcal{S}$. Since $(\omega_k(A_k))_k\in E\subseteq c_0$, there is $K$ with
$\omega_k(A_k)<1$ for $k\geq K$; as $b_{k,d_k}=1$, no section $A_k$ with $k\geq K$ contains $d_k$.
For $r<d_k$, $R_{k,r}$ is a projection with $R_{k,r}e_{k,d_k}=e_{k,d_k}\neq0$, so
$\|R_{k,r}\|\geq1$ and $b_{k,r}=\|R_{k,r}\|$; choose $w_{k,r}\in E_k$ with $\|w_{k,r}\|\leq1$ and
$\|R_{k,r}w_{k,r}\|\geq b_{k,r}/2$. For $k\geq K$ with $A_k\neq\varnothing$,
{prf:ref}`lem-one-vector-finitely-many-maps`, applied to the maps $R_{k,r}$ and the vectors $w_{k,r}$ for
$r\in A_k$, gives $w_k\in E_k$ with $\|w_k\|\leq d$ and $\|R_{k,r}w_k\|\geq b_{k,r}/(2d)$ for $r\in A_k$;
put $x_k=2d\,\omega_k(A_k)w_k$, and put $x_k=0$ for the other $k$. Then $\|x_k\|\leq2d^2\omega_k(A_k)$, so
$x=(x_k)_k\in X$ by {prf:ref}`lem-outer-lattice-sum`(1), and
$\|R_{k,r}x_k\|\geq\omega_k(A_k)b_{k,r}\geq1$ for $k\geq K$ and $r\in A_k$. By (2),
$A\in\mathcal{C}^E_1$. Hence
$\mathcal{C}\subseteq\mathcal{S}\subseteq\mathcal{C}^E_1\subseteq\mathcal{C}$.
:::

:::{prf:example} The closed-ball hypothesis
:label: ex-lattice-closed-ball

For $1\leq p<\infty$ the closed unit ball of $\ell^p$ is closed in $\mathbb{F}^{\mathbb{N}}$ with the
product topology, so {prf:ref}`thm-lattice-block-widths`(4) gives $\boldsymbol{\Sigma}^0_2$
critical ideals for block bases of $\ell^p$-sums. The closed unit ball of $c_0$ is not closed in
$\mathbb{F}^{\mathbb{N}}$.
:::

:::{prf:proof}
If $\|u^i\|_p\leq1$ and $u^i\to u$ coordinatewise, then for every $N$

$$
\sum_{n\leq N}|u_n|^p=\lim_i\sum_{n\leq N}|u^i_n|^p\leq1,
$$

so $\|u\|_p\leq1$; since
$\mathbb{F}^{\mathbb{N}}$ is metrizable, this shows that the ball is closed. The vectors
$\sum_{n\leq N}e_n$ lie in the closed unit ball of $c_0$ and converge coordinatewise to the constant
sequence $1$, which is not in $c_0$.
:::

:::{prf:definition} Enumerations and order-preserving interleavings
:label: def-order-preserving-interleaving

Let $E$ be a normalised Banach sequence lattice, let $(E_k)$ be nonzero finite-dimensional normed
spaces with ordered bases $(e_{k,1},\dots,e_{k,d_k})$, and let $X=(\bigoplus_kE_k)_E$. An
*enumeration* of the block bases is a bijection $\sigma\colon\mathbb{N}\to\Lambda$, and the
biorthogonal system it defines is $a_n=\iota_ke_{k,r}$, $a_n^*(x)=e_{k,r}^*(x_k)$ for
$\sigma(n)=(k,r)$; the error sets, error ideal, and levels $\mathcal{G}_m$ of its remainders
({prf:ref}`def-error-ideal`) refer to subsets of $\mathbb{N}$. The enumeration is an
*order-preserving interleaving* if $\sigma^{-1}(k,r)<\sigma^{-1}(k,s)$ whenever $r<s$. For
$n\geq0$ and $k\geq1$ let $r(n,k)$ be the number of $j\leq n$ with $\sigma(j)\in\{k\}\times[1,d_k]$.
The concatenation is the order-preserving interleaving that lists $\Lambda$ in the order of
{prf:ref}`def-block-basis`.
:::

:::{prf:proposition} Compact balls and interleavings
:label: prop-lattice-interleaving-fsigma

Let $E$ be a normalised Banach sequence lattice, let $(E_k)$ be nonzero finite-dimensional normed
spaces with ordered bases, and let $\widehat{a}$ be the biorthogonal system defined by an
enumeration of the block bases in $X=(\bigoplus_kE_k)_E$. Then $\widehat{a}$ has continuous
coordinates, and it is an ideal Schauder basis if and only if the error ideal $\mathcal{E}$ of its
remainders is proper. If, moreover, $\mathcal{E}$ is proper and the closed unit ball of $E$ is
closed in $\mathbb{F}^{\mathbb{N}}$ with the product topology, then the critical ideal
$\mathcal{E}$ is $\boldsymbol{\Sigma}^0_2$.
:::

:::{prf:proof}
By {prf:ref}`lem-outer-lattice-sum`(1), $|a_n^*(x)|\leq\|e_{k,r}^*\|\|x\|$ for $\sigma(n)=(k,r)$, where
$e_{k,r}^*$ is bounded on $E_k$ ({prf:ref}`thm-finite-dimensional-norms`); so the coordinates are
continuous, and {prf:ref}`lem-continuous-coordinates`(1) and (3) give the second assertion and
identify the critical ideal with $\mathcal{E}$. Suppose now that the closed unit ball of $E$ is
closed in $\mathbb{F}^{\mathbb{N}}$, and give the closed unit ball $B_X$ the topology induced by the
product of the norm topologies of the $E_k$. By {prf:ref}`lem-outer-lattice-sum`(1), $B_X$
lies in the product of the closed unit balls of the $E_k$, which is compact by
{prf:ref}`thm-riesz-compact-ball` and {prf:ref}`thm-tychonoff`. It is closed there: this product is
metrizable, and if $x^i\in B_X$ converge coordinatewise to $x$, then $(\|x^i_k\|)_k$ converges
coordinatewise to $(\|x_k\|)_k$, which therefore lies in the closed unit ball of $E$. So $B_X$ is
compact, every $a_n^*$ is continuous on it, and {prf:ref}`lem-compact-witnesses`(2) applies.
:::

:::{prf:theorem} Transfer of local compression to interleavings
:label: thm-lattice-compression-transfer

Let $E$ be a normalised Banach sequence lattice, let $(E_k)$ be nonzero finite-dimensional normed
spaces with ordered bases $(e_{k,1},\dots,e_{k,d_k})$, local remainders $R_{k,r}$ for
$0\leq r\leq d_k$, and $X=(\bigoplus_kE_k)_E$. Suppose that $R_{k,r}=B_{k,r}+T_{k,r}$ with
operators on $E_k$ such that $\sup_{k,r}\|B_{k,r}\|\leq L<\infty$ and $T_{k,0}=T_{k,d_k}=0$, and
that there are $m\geq1$, $C>0$, and $H\geq1$ with the following property: for every $k$, every
finite or infinite sequence $(f^\alpha)$ in $E_k$ with $\sum_\alpha\|f^\alpha\|<\infty$ admits
$g^1,\dots,g^m\in E_k$ with

$$
\|g^l\|\leq C\sum_\alpha\|f^\alpha\|\qquad(l\leq m)
$$

and

$$
\|T_{k,r}f^\alpha\|\leq H\sum_{l\leq m}\|T_{k,r}g^l\|\qquad(0\leq r\leq d_k,\ \text{all }\alpha).
$$

Let $\widehat{a}$ be the biorthogonal system defined by an order-preserving interleaving of the block
bases, and suppose that the error ideal $\mathcal{E}$ of its remainders is proper. Then $\widehat{a}$
is an ideal Schauder basis with continuous coordinates, and its critical ideal $\mathcal{C}=\mathcal{E}$
is an analytic P-ideal with $\mathcal{C}=\mathcal{G}_m(\widehat{a})$; it is $\boldsymbol{\Pi}^0_3$,
and $\boldsymbol{\Sigma}^0_2$ if the closed unit ball of $E$ is closed in $\mathbb{F}^{\mathbb{N}}$.
For the concatenation, $\mathcal{E}$ is proper and $\mathcal{C}=\mathcal{C}^E_m$.
:::

:::{prf:proof}
Since the interleaving preserves order, the vectors of the block $k$ among $a_1,\dots,a_n$ are
$\iota_ke_{k,1},\dots,\iota_ke_{k,r(n,k)}$; so $(R_nx)_k=R_{k,r(n,k)}x_k$, with $R_{k,0}$ the
identity. Put $(B_nx)_k=B_{k,r(n,k)}x_k$. By {prf:ref}`lem-outer-lattice-sum`(1), $B_n$ is an
operator on $X$ with $\|B_n\|\leq L$, so $T_n=R_n-B_n$ is an operator, with
$(T_nx)_k=T_{k,r(n,k)}x_k$. If $x$ is finitely supported, say $x_k=0$ for $k>K$, then for $n$ so
large that the blocks $1,\dots,K$ are exhausted, $r(n,k)=d_k$ and $B_{k,d_k}=R_{k,d_k}-T_{k,d_k}=0$
for $k\leq K$, so $B_nx=0$. As the finitely supported vectors are dense
({prf:ref}`lem-outer-lattice-sum`(2)) and $\|B_n\|\leq L$, $B_nx\to0$ for every $x\in X$.

Let $(f^\alpha)$ be a sequence in $X$ with $\sum_\alpha\|f^\alpha\|<\infty$. The series
$u=\sum_\alpha(\|f^\alpha_k\|)_k$ converges in $E$, with $\|u\|_E\leq\sum_\alpha\|f^\alpha\|$, and
since the coordinates of $E$ are continuous ({prf:ref}`lem-banach-sequence-lattice-basics`(1)),
$u_k=\sum_\alpha\|f^\alpha_k\|$. Apply the hypothesis in every $E_k$ to $(f^\alpha_k)_\alpha$,
obtaining $g^1_k,\dots,g^m_k$ with $\|g^l_k\|\leq Cu_k$. By {prf:ref}`lem-outer-lattice-sum`(1),
$g^l=(g^l_k)_k$ lies in $X$ with $\|g^l\|\leq C\|u\|_E\leq C\sum_\alpha\|f^\alpha\|$, and for every
$n$ and $\alpha$ the norm sequence of $T_nf^\alpha$ is dominated by
$H\sum_l(\|T_{k,r(n,k)}g^l_k\|)_k$, so that $\|T_nf^\alpha\|\leq H\sum_l\|T_ng^l\|$ by solidity and
the triangle inequality.

By {prf:ref}`prop-lattice-interleaving-fsigma`, $\widehat{a}$ is an ideal Schauder basis
with continuous coordinates and critical ideal $\mathcal{E}$, and that ideal is
$\boldsymbol{\Sigma}^0_2$ when the ball of $E$ is closed. {prf:ref}`lem-abstract-compression`
gives $\mathcal{C}=\mathcal{G}_m(\widehat{a})$ and the P-property. The space $X$ is separable
({prf:ref}`lem-continuous-coordinates`(2)), so $\mathcal{C}$ is analytic by
{prf:ref}`lem-critical-ideal-analytic`, and hence $\boldsymbol{\Pi}^0_3$ by
{prf:ref}`cor-analytic-p-ideal-complexity`. For the concatenation, properness and the equality
$\mathcal{G}_m(\widehat{a})=\mathcal{C}^E_m$ are parts (1) and (2) of
{prf:ref}`thm-lattice-block-widths`.
:::

(sec-wbb-geometric)=
## Cuts, codimension, basic pieces, and bounded dimension

:::{prf:lemma} A finite-cut bound
:label: lem-finite-cut-signs

Let $B$ be a nonempty finite set, let $E$ and $E_r$ ($r\in B$) be normed spaces over $\mathbb{F}$,
and let $T_r\colon E\to E_r$ be linear maps. If $v_1,\dots,v_s\in E$ satisfy
$\max_i\|T_rv_i\|\geq1$ for every $r\in B$, then there are $L\leq1+\lfloor\log_2|B|\rfloor$ vectors
$w_l=\sum_{i\leq s}\varepsilon^l_iv_i$, with $\varepsilon^l_i\in\{-1,1\}$, such that
$\max_{l\leq L}\|T_rw_l\|\geq1$ for every $r\in B$; and $\|w_l\|\leq\sum_i\|v_i\|$ for every $l$.
:::

:::{prf:proof}
For $r\in B$ choose $i(r)$ with $\|T_rv_{i(r)}\|\geq1$. For $\varepsilon\in\{-1,1\}^s$ write
$w(\varepsilon)=\sum_i\varepsilon_iv_i$. Pair each $\varepsilon$ with the sign vector that differs
from it exactly at $i(r)$; the two values of $T_rw$ on a pair are $u+T_rv_{i(r)}$ and
$u-T_rv_{i(r)}$ for some $u$, and their difference has norm at least $2$, so one of them has norm at
least $1$. Hence for each $r$ at least $2^{s-1}$ sign vectors have $\|T_rw(\varepsilon)\|\geq1$.
Given a nonempty set $B'\subseteq B$, counting the pairs $(\varepsilon,r)$ with $r\in B'$ and
$\|T_rw(\varepsilon)\|\geq1$ in two ways gives a sign vector $\varepsilon$ with
$\|T_rw(\varepsilon)\|\geq1$ for at least half of the elements $r$ of $B'$. Starting from $B'=B$ and
removing at each step the elements so covered, after $L=1+\lfloor\log_2|B|\rfloor$ steps at most
$|B|/2^L<1$ elements remain, and the chosen sign vectors give the vectors $w_l$; if $B'$ becomes empty
earlier, fewer vectors suffice. The bound $\|w_l\|\leq\sum_i\|v_i\|$ is the triangle inequality.
:::

For a block of a $c_0$-sum and a nonempty set $B\subseteq\{1,\dots,d_k\}$, this lemma and
{prf:ref}`lem-one-vector-finitely-many-maps` compare the local covering costs of
{prf:ref}`def-block-covering-costs`: with $L=1+\lfloor\log_2|B|\rfloor$,

$$
c_{L,k}(B)\leq s\,c_{s,k}(B)\qquad\text{and}\qquad c_{1,k}(B)\leq|B|^2c_{s,k}(B)\qquad(s\geq1).
$$

The first inequality has a factor that does not depend on $B$, for a number of vectors that grows with the
logarithm of $|B|$; the second is for one vector, and its factor is bounded when the number of positions
in $B$ is.

:::{prf:proposition} Uniform finite-codimensional control
:label: prop-finite-codim-block-p

Let $(X_k)$ be an unconditional FDD of a Banach space $X$ with nonzero spaces and maps $P_k$, let
$\widehat{a}$ be the concatenation of ordered bases of the spaces $X_k$, with critical ideal
$\mathcal{C}$, and let $R_{k,r}$ be the local remainders on $X_k$, as in
{prf:ref}`prop-fdd-finite-window`. Suppose that there are an integer $d\geq1$, a constant
$C\geq0$, and subspaces $M_k\subseteq X_k$ of codimension at most $d$ with

$$
\|R_{k,r}u\|\leq C\|u\|\qquad(u\in M_k,\ 1\leq r\leq\dim X_k,\ k\geq1).\tag{FC}
$$

1. $\mathcal{C}$ is proper, $\mathcal{C}=\mathcal{G}_d(\widehat{a})$, and $\mathcal{C}$ is an
   analytic P-ideal, which is $\boldsymbol{\Pi}^0_3$, and $\boldsymbol{\Sigma}^0_2$ if $X$ is
   reflexive.
2. If $X=(\bigoplus_kE_k)_{\ell^p}$ for some $1\leq p<\infty$ or $X=(\bigoplus_kE_k)_{c_0}$,
   $X_k=\iota_k(E_k)$, and $\widehat{a}$ is the block basis, then $\mathcal{C}=\mathcal{C}_d$; in the
   $\ell^p$ case $\mathcal{C}$ is $\boldsymbol{\Sigma}^0_2$.
3. If (FC) holds with $M_k=X_k$ for every $k$, then $\mathcal{C}=\mathrm{Fin}$.
:::

:::{prf:proof}
By {prf:ref}`prop-nontall-fdd`, $\widehat{a}$ is an ideal Schauder basis with continuous
coordinates and $\mathcal{C}$ is proper, and by {prf:ref}`prop-fdd-finite-window`(2)
$\mathcal{C}=\bigcup_m\mathcal{W}_m$ and $\mathcal{W}_d=\mathcal{G}_d(\widehat{a})$, with the families
$\mathcal{W}_m$ of that proposition.

Let $A\in\mathcal{C}$, and fix $K$ and $x^1,\dots,x^m\in X$ with $\max_i\|R_{k,r}P_kx^i\|\geq1$ for
$(k,r)\in A$ with $k\geq K$. Put $\varepsilon_k=\max_i\|P_kx^i\|$;
since $\sum_kP_kx^i$ converges, $\varepsilon_k\to0$. Let $q_k\colon X_k\to X_k/M_k$ be the
quotient map, and let $V_k$ be the span of the vectors $q_k(P_kx^i)$, $i\leq m$, of dimension
$s_k\leq d$. Suppose $s_k>0$, fix a basis of $V_k$, and let $D(w_1,\dots,w_{s_k})$ be the determinant
of the coordinate matrix of $w_1,\dots,w_{s_k}\in V_k$ in it. Choose indices $i_{k,1},\dots,i_{k,s_k}$
maximising $|D(q_k(P_kx^{i_{k,1}}),\dots,q_k(P_kx^{i_{k,s_k}}))|$. Some $s_k$ of the spanning vectors
$q_k(P_kx^i)$ form a basis of $V_k$, so this maximum is not $0$, and the chosen vectors form a basis
({prf:ref}`prop-bases-of-free-modules`(2)). By Cramer's rule
({prf:ref}`thm-cramers-rule`(3)), every $q_k(P_kx^i)$ equals
$\sum_{l\leq s_k}c_{i,l,k}q_k(P_kx^{i_{k,l}})$, where $c_{i,l,k}$ is obtained by replacing
the $l$th column of the chosen matrix by the coordinates of $q_k(P_kx^i)$ and dividing
the resulting determinant by the original nonzero determinant. Maximality gives $|c_{i,l,k}|\leq1$. Put
$y^l_k=P_kx^{i_{k,l}}$ for $l\leq s_k$, and $y^l_k=0$ for $s_k<l\leq d$, and for all $l$ if $s_k=0$
(put $c_{i,l,k}=0$ whenever $s_k<l\leq d$). The vector
$u_{i,k}=P_kx^i-\sum_{l\leq d}c_{i,l,k}y^l_k$ lies in $M_k$, the kernel of
$q_k$, and $\|u_{i,k}\|\leq(d+1)\varepsilon_k$. By (FC), for every $r$,

$$
\|R_{k,r}P_kx^i\|\leq\sum_{l\leq d}\|R_{k,r}y^l_k\|+C(d+1)\varepsilon_k.
$$

Choose $K'\geq K$ with $C(d+1)\varepsilon_k\leq1/2$ for $k\geq K'$. For $(k,r)\in A$ with $k\geq K'$
some $i$ has $\|R_{k,r}P_kx^i\|\geq1$, hence $\max_{l\leq d}\|R_{k,r}y^l_k\|\geq1/(2d)$.

For fixed $l$ and $i$, let $J_{l,i}$ be the set of $k$ with $l\leq s_k$ and $i_{k,l}=i$. The
subseries $\sum_{k\in J_{l,i}}P_kx^i$ converges, since the FDD is unconditional
({prf:ref}`def-unconditional-convergence`); so
$y^l=\sum_{i\leq m}\sum_{k\in J_{l,i}}P_kx^i$ is a vector of $X$, and $P_ky^l=y^l_k$, as $P_k$ is
bounded ({prf:ref}`lem-fdd-projections-bounded`) and vanishes on $X_j$ for $j\neq k$. The vectors
$2dy^1,\dots,2dy^d$ and $K'$ show that $A\in\mathcal{W}_d$. Hence
$\mathcal{C}=\mathcal{W}_d=\mathcal{G}_d(\widehat{a})$.

(1) By {prf:ref}`cor-critical-p-ideal-width`, $\mathcal{C}$ is a P-ideal. The space $X$ is
separable ({prf:ref}`lem-continuous-coordinates`(2)), so $\mathcal{C}$ is analytic
({prf:ref}`lem-critical-ideal-analytic`); it is $\boldsymbol{\Pi}^0_3$ because
$\mathcal{W}_d$ is ({prf:ref}`prop-fdd-finite-window`(3)), and $\boldsymbol{\Sigma}^0_2$ for
reflexive $X$ by {prf:ref}`thm-reflexive-critical-fsigma`.

(2) By {prf:ref}`lem-outer-lattice-sum`(2)–(4), the spaces $\iota_k(E_k)$ form an unconditional FDD
of which the block basis is the concatenation, and (1) gives
$\mathcal{C}=\mathcal{G}_d(\widehat{a})=\mathcal{C}_d$ ({prf:ref}`lem-global-local-covering`). In
the $\ell^p$ case {prf:ref}`thm-block-critical-ideals`(1) applies.

(3) If $M_k=X_k$, then $\|R_{k,r}P_kx\|\leq C\|P_kx\|\to0$ for every $x$, so for every
$A\in\mathcal{W}_m$, with witnesses $x^i$ and $K$, only the finitely many positions in the blocks
before some $K''$ can lie in $A$. So $\mathcal{C}=\mathrm{Fin}$.
:::

:::{prf:example} Finite-codimensional control
:label: ex-finite-codim-control

In the setting of {prf:ref}`prop-finite-codim-block-p`:

1. Condition (FC) holds if $R_{k,r}=B_{k,r}+A_{k,r}q_k$ for $1\leq r\leq\dim X_k$, where
   $\sup_{k,r}\|B_{k,r}\|\leq C$ and $q_k\colon X_k\to Z_k$ and $A_{k,r}\colon Z_k\to X_k$ are linear
   maps into vector spaces $Z_k$ with $\dim q_k(X_k)\leq d$; no bound on the $q_k$ or the $A_{k,r}$ is
   needed.
2. For the block basis of {prf:ref}`thm-hilbert-non-p-critical`, condition (FC) fails for
   every $d$ and $C$.
:::

:::{prf:proof}
(1) Take $M_k=\ker q_k$, which has codimension $\dim q_k(X_k)\leq d$; on it
$R_{k,r}=B_{k,r}$. (2) That critical ideal is not a P-ideal, while (FC) would make it one, by
{prf:ref}`prop-finite-codim-block-p`(1) and {prf:ref}`lem-outer-lattice-sum`.
:::

:::{prf:definition} Basic pieces
:label: def-basic-piece

Let $V$ be a normed space of finite dimension with an ordered basis $(e_1,\dots,e_D)$, dual
functionals $e_s^*$, and remainders $R_r=I-\sum_{s\leq r}e_s^*(\cdot)e_s$ for $0\leq r\leq D$, and
let $K\geq1$. For integers $0\leq a<b\leq D$, the *consecutive piece* $(e_{a+1},\dots,e_b)$ is
*$K$-basic* if

$$
\Bigl\|\sum_{a<s\leq t}\beta_se_s\Bigr\|\leq K\Bigl\|\sum_{a<s\leq b}\beta_se_s\Bigr\|
\qquad(a<t\leq b,\ \beta_s\in\mathbb{F}),
$$

and its *positions* are the integers $r$ with $a<r\leq b$. The basis is *divided into at
most $q$ consecutive $K$-basic pieces* if there are $0=t_0<t_1<\dots<t_s=D$ with $s\leq q$ such that
every piece $(e_{t_{j-1}+1},\dots,e_{t_j})$ is $K$-basic.
:::

:::{prf:lemma} Two witnesses on a basic piece
:label: lem-interval-witness-compression

Let $V$ be a finite-dimensional normed space with an ordered basis, with remainders $R_r$, and let
$J$ be the set of positions of a consecutive $K$-basic piece. If $x^1,\dots,x^m\in V$ and
$B\subseteq J$ satisfy $\max_{i\leq m}\|R_rx^i\|\geq1$ for every $r\in B$, then there are
$i_1,i_2\leq m$ with

$$
\max_{i\in\{i_1,i_2\}}\|R_rx^i\|\geq\frac1{2(1+2K)}\qquad(r\in B).
$$
:::

:::{prf:proof}
Let the piece be $(e_{a_0+1},\dots,e_{b_0})$, and let $a\leq r\leq b$ lie in $J$. For $x\in V$, the
definition with $\beta_s=e_s^*(x)$ for $a<s\leq b$ and $\beta_s=0$ otherwise gives
$\|R_ax-R_rx\|\leq K\|R_ax-R_bx\|$, since $R_ax-R_tx=\sum_{a<s\leq t}e_s^*(x)e_s$. Hence

$$
\|R_rx\|\leq(1+K)\|R_ax\|+K\|R_bx\|\leq(1+2K)\max\{\|R_ax\|,\|R_bx\|\}.\tag{IC}
$$

Put $\delta=1/(2(1+2K))$ and $G_i=\{r\in J:\|R_rx^i\|<\delta\}$. If some $G_i$ is empty, take
$i_1=i_2=i$. Otherwise let $H_i$ be the set of $r\in J$ with $\min G_i\leq r\leq\max G_i$. By (IC),
$\|R_rx^i\|<(1+2K)\delta=1/2$ for $r\in H_i$; so no $r\in B$ lies in every $H_i$. Let $i_1$ be an
index for which $\min G_i$ is largest and $i_2$ one for which $\max G_i$ is smallest. Then
$H_{i_1}\cap H_{i_2}=\bigcap_iH_i$, so every $r\in B$ lies outside $H_{i_1}$ or outside $H_{i_2}$,
hence outside $G_{i_1}$ or outside $G_{i_2}$, as required.
:::

:::{prf:lemma} Combining two witnesses on basic pieces
:label: lem-combining-two-witnesses

Let $V$ be a finite-dimensional normed space with an ordered basis, with remainders $R_r$, let $K\geq1$
and $q\geq1$, let $J_1,\dots,J_q$ be the sets of positions of consecutive $K$-basic pieces, and let
$B\subseteq J_1\cup\dots\cup J_q$. If $x,y\in V$ satisfy $\max\{\|R_rx\|,\|R_ry\|\}\geq1$ for every
$r\in B$, then there is $\xi\in\{-1+i/q:0\leq i\leq2q\}$ with

$$
\|R_r(x+\xi y)\|\geq\frac1{43q^3K}\qquad(r\in B).
$$
:::

:::{prf:proof}
Let $e_s$ be the vectors of the basis and $e_s^*$ the dual functionals, let $\delta=1/(43q^3K)$, and let
$\Xi$ be the set of the $2q+1$ numbers $-1+i/q$. Call $\xi\in\Xi$ *bad* for $J_j$ if
$\|R_r(x+\xi y)\|<\delta$ for some $r\in B\cap J_j$. We show that at most two elements of $\Xi$ are bad for
each $J_j$; then at most $2q$ elements of $\Xi$ are bad for some $J_j$, and the lemma holds for every other
$\xi\in\Xi$.

Suppose that three elements of $\Xi$ are bad for $J_j$. Name them $\xi_1,\xi_2,\xi_3$ so that, with
$x_i=x+\xi_iy$, there are $r_1\leq r_2\leq r_3$ in $B\cap J_j$ with $\|R_{r_i}x_i\|<\delta$ for
$i=1,2,3$. Let $\lambda=(\xi_2-\xi_3)/(\xi_1-\xi_3)$, so that $1-\lambda=(\xi_1-\xi_2)/(\xi_1-\xi_3)$ and
$x_2=\lambda x_1+(1-\lambda)x_3$. Distinct elements of $\Xi$ have distance at least $1/q$ and at most $2$,
so $|\lambda|$ and $|1-\lambda|$ lie in $[1/(2q),2q]$. Put

$$
\begin{aligned}
p&=R_{r_1}x_1-R_{r_2}x_1=\sum_{r_1<s\leq r_2}e_s^*(x_1)e_s,\\
p'&=R_{r_2}x_3-R_{r_3}x_3=\sum_{r_2<s\leq r_3}e_s^*(x_3)e_s.
\end{aligned}
$$

Then $R_{r_2}x_2=\lambda(R_{r_1}x_1-p)+(1-\lambda)(R_{r_3}x_3+p')$, so $z=-\lambda p+(1-\lambda)p'$
satisfies $\|z\|<(1+|\lambda|+|1-\lambda|)\delta\leq5q\delta$. The vector $z$ is a combination of the
vectors $e_s$ with $r_1<s\leq r_3$, which belong to the piece with positions $J_j$, and $-\lambda p$ is its
partial sum up to $r_2$. As the piece is $K$-basic, $\|\lambda p\|\leq K\|z\|$ and
$\|(1-\lambda)p'\|\leq(1+K)\|z\|\leq2K\|z\|$. Hence $\|p\|\leq10q^2K\delta$ and $\|p'\|\leq20q^2K\delta$, and

$$
\begin{aligned}
\|R_{r_2}x_1\|&\leq\|R_{r_1}x_1\|+\|p\|<11q^2K\delta,\\
\|R_{r_2}x_3\|&\leq\|R_{r_3}x_3\|+\|p'\|<21q^2K\delta.
\end{aligned}
$$

As $y=(x_1-x_3)/(\xi_1-\xi_3)$ and $x=x_1-\xi_1y$, this gives $\|R_{r_2}y\|<32q^3K\delta<1$ and
$\|R_{r_2}x\|<11q^2K\delta+32q^3K\delta\leq43q^3K\delta=1$, contrary to $r_2\in B$.
:::

:::{prf:lemma} One witness on basic pieces
:label: lem-one-witness-basic-pieces

Let $V$ be a finite-dimensional normed space with an ordered basis, with remainders $R_r$, let $K\geq1$
and $q\geq1$, let $J_1,\dots,J_q$ be the sets of positions of consecutive $K$-basic pieces, and let
$B\subseteq J_1\cup\dots\cup J_q$. If $x^1,\dots,x^m\in V$ satisfy $\max_{i\leq m}\|R_rx^i\|\geq1$ for
every $r\in B$, then there are indices $i_1,\dots,i_{2q}\leq m$ and numbers
$\xi_2,\dots,\xi_{2q}\in\{-1+i/q:0\leq i\leq2q\}$ such that $w=x^{i_1}+\sum_{l=2}^{2q}\xi_lx^{i_l}$
satisfies

$$
\|R_rw\|\geq c(K,q)=\frac1{2(1+2K)(43q^3K)^{2q-1}}\qquad(r\in B).
$$
:::

:::{prf:proof}
Let $\delta=1/(2(1+2K))$ and $c=1/(43q^3K)$. {prf:ref}`lem-interval-witness-compression`, applied to each
of the sets $B\cap J_j$, gives two indices for every $j$; list them as $i_1,\dots,i_{2q}$. Then
$\max_{l\leq2q}\|R_rx^{i_l}\|\geq\delta$ for every $r\in B$. For $1\leq l\leq2q$ let $B_l$ be the set of
$r\in B$ with $\max_{h\leq l}\|R_rx^{i_h}\|\geq\delta$, so that $B_{2q}=B$. Put $w_1=x^{i_1}$. We choose
$\xi_2,\dots,\xi_{2q}$ one after the other so that the vectors $w_l=w_{l-1}+\xi_lx^{i_l}$ satisfy
$\|R_rw_l\|\geq c^{l-1}\delta$ for $r\in B_l$, which holds for $l=1$. Let $l\geq2$, and suppose that it holds
for $w_{l-1}$. Every $r\in B_l$ has $\|R_rw_{l-1}\|\geq c^{l-2}\delta$ or
$\|R_rx^{i_l}\|\geq\delta\geq c^{l-2}\delta$. So {prf:ref}`lem-combining-two-witnesses`, applied to the
set $B_l$ and to the vectors $w_{l-1}$ and $x^{i_l}$ divided by $c^{l-2}\delta$, gives $\xi_l$. The vector
$w=w_{2q}$ is as required.
:::

:::{prf:theorem} Uniformly basic consecutive pieces
:label: thm-piecewise-basic-critical-p

Let $(X_k)$ be an unconditional FDD of a Banach space $X$ with nonzero spaces, let $\widehat{a}$ be
the concatenation of ordered bases of the $X_k$, with critical ideal $\mathcal{C}$, and suppose that
there are $q\geq1$ and $K\geq1$ such that every one of these ordered bases is divided into at most $q$
consecutive $K$-basic pieces. Then $\mathcal{C}$ is proper, $\mathcal{C}=\mathcal{G}_1(\widehat{a})$,
and $\mathcal{C}$ is an analytic P-ideal, which is $\boldsymbol{\Pi}^0_3$, and
$\boldsymbol{\Sigma}^0_2$ if $X$ is reflexive. No bound on the dimensions of the $X_k$ or of the
pieces, or on the norms of the projections between pieces, is assumed. If
$X=(\bigoplus_kE_k)_{\ell^p}$ for some $1\leq p<\infty$ or $X=(\bigoplus_kE_k)_{c_0}$,
$X_k=\iota_k(E_k)$, and $\widehat{a}$ is the block basis, then $\mathcal{C}=\mathcal{C}_1$, and in
the $\ell^p$ case $\mathcal{C}$ is $\boldsymbol{\Sigma}^0_2$.
:::

:::{prf:proof}
As in the proof of {prf:ref}`prop-finite-codim-block-p`, $\widehat{a}$ is an ideal Schauder
basis with continuous coordinates, $\mathcal{C}$ is proper, and
$\mathcal{C}=\bigcup_m\mathcal{W}_m$ with $\mathcal{W}_1=\mathcal{G}_1(\widehat{a})$. Let
$A\in\mathcal{C}$, with $x^1,\dots,x^m\in X$ and $K_0$ such that $\max_i\|R_{k,r}P_kx^i\|\geq1$ for
$(k,r)\in A$ with $k\geq K_0$. In each block $k\geq K_0$, apply
{prf:ref}`lem-one-witness-basic-pieces` to the vectors $P_kx^i$, to the section $A_k$, and to the pieces
of the basis of $X_k$, one of them repeated if they are fewer than $q$. With $\xi_{k,1}=1$, it gives
indices $i_{k,l}\leq m$ and numbers $\xi_{k,l}$ in a finite set that depends only on $q$, for $l\leq2q$,
such that the vector $y_k=\sum_{l\leq2q}\xi_{k,l}P_kx^{i_{k,l}}$ satisfies $\|R_{k,r}y_k\|\geq c(K,q)$ for
$r\in A_k$. For blocks $k<K_0$ put $y_k=0$. The families $(i_{k,l},\xi_{k,l})_{l\leq2q}$, for
$k\geq K_0$, take finitely many values. As in the proof of
{prf:ref}`prop-finite-codim-block-p`, splitting the blocks according to these values and using
unconditionality, $y=\sum_ky_k$ converges in $X$ and $P_ky=y_k$. The vector $c(K,q)^{-1}y$ shows that
$A\in\mathcal{W}_1$. So $\mathcal{C}=\mathcal{G}_1(\widehat{a})$, and the remaining assertions follow as in
parts (1) and (2) of the proof of {prf:ref}`prop-finite-codim-block-p`.
:::

:::{prf:example} Basic pieces without finite-codimensional control
:label: ex-two-orthogonal-pieces

Let $m_k\to\infty$ be positive integers and $\varepsilon_k>0$ with $\varepsilon_k\downarrow0$, let $E_k$ be
$\mathbb{F}^{m_k}\times\mathbb{F}^{m_k}$ with the Euclidean norm
$\|(u,v)\|=(\|u\|^2+\|v\|^2)^{1/2}$, with the ordered basis

$$
(e_1,0),\dots,(e_{m_k},0),\ (e_1,\varepsilon_ke_1),\dots,(e_{m_k},\varepsilon_ke_{m_k}),
$$

and let $\widehat{a}$ be the block basis of $(\bigoplus_kE_k)_{\ell^2}$. Each basis is divided into
two consecutive $1$-basic pieces, so its critical ideal $\mathcal{C}$ is an analytic P-ideal with
$\mathcal{C}=\mathcal{C}_1$, by {prf:ref}`thm-piecewise-basic-critical-p`. But (FC) fails for
every $d$ and $C$: for every $k$ with $m_k>d$ and every subspace $M_k$ of codimension at most $d$,
$\sup\{\|R_{k,m_k}u\|:u\in M_k,\ \|u\|=1\}\geq(1+\varepsilon_k^{-2})^{1/2}$.
:::

:::{prf:proof}
In each piece the basis vectors are mutually orthogonal, so

$$
\Bigl\|\sum_{s\leq t}\beta_se_s\Bigr\|^2=\sum_{s\leq t}|\beta_s|^2\|e_s\|^2,
$$

which is at most the same sum over the whole piece: both pieces are $1$-basic. Writing
$(u,v)=\sum_i\alpha_i(e_i,0)+\sum_i\beta_i(e_i,\varepsilon_ke_i)$ gives $\beta=v/\varepsilon_k$ and
$\alpha=u-v/\varepsilon_k$, so $R_{k,m_k}(u,v)=(u,v)-(u-v/\varepsilon_k,0)=(v/\varepsilon_k,v)$. If
$M_k$ has codimension at most $d<m_k$, then $M_k\cap(\{0\}\times\mathbb{F}^{m_k})$ has dimension at
least $m_k-d>0$; for a unit vector $(0,v)$ in it,
$\|R_{k,m_k}(0,v)\|=(1+\varepsilon_k^{-2})^{1/2}$.
:::

:::{prf:theorem} Enumerations of blocks of bounded dimension
:label: thm-interleaved-bounded-components

Let $X$ be $(\bigoplus_kE_k)_{\ell^p}$ for some $1\leq p<\infty$ or $(\bigoplus_kE_k)_{c_0}$, where
$1\leq\dim E_k\leq d$, choose ordered bases of the $E_k$, let $n\mapsto(k_n,r_n)$ be any bijection of
$\mathbb{N}$ onto $\Lambda$, and let $\widehat{a}$ be the biorthogonal system
$a_n=\iota_{k_n}e_{k_n,r_n}$, $a_n^*(x)=e_{k_n,r_n}^*(x_{k_n})$, with remainders $R_n$ and error
ideal $\mathcal{E}$.

1. $\mathcal{E}=\mathcal{G}_1(\widehat{a})$.
2. If $\mathcal{E}$ is proper, then $\widehat{a}$ is an ideal Schauder basis with continuous
   coordinates, and its critical ideal $\mathcal{E}$ is an analytic P-ideal, which is
   $\boldsymbol{\Sigma}^0_2$ in the $\ell^p$ case and $\boldsymbol{\Pi}^0_3$ in the $c_0$ case.
3. In the $c_0$ case, $b_n=\|R_n\|\geq1$ for every $n$, and $\mathcal{E}$ is the set of those
   $A\subseteq\mathbb{N}$ such that $\{n\in A:b_n\leq M\}$ is finite for every $M\geq1$. It is
   $\mathrm{Exh}(\varphi)$ for the lower semicontinuous submeasure
   $\varphi(A)=\sup_{n\in A}b_n^{-1}$, with $\sup\varnothing=0$. So $\mathcal{E}$ is proper if and
   only if $b_n$ does not tend to $\infty$.

No bound on the basis constants of the ordered bases, or on the order of the enumeration, is
assumed.
:::

:::{prf:proof}
For $n\geq0$ and $k\geq1$ let $R_{n,k}$ be the identity of $E_k$ minus
$\sum e_{k,r}^*(\cdot)e_{k,r}$ over the $r$ with $(k,r)=(k_j,r_j)$ for some $j\leq n$, and
$b_{n,k}=\|R_{n,k}\|$. Then $(R_nx)_k=R_{n,k}x_k$. For fixed $n$ only finitely many blocks have been
touched, and the others have $b_{n,k}=1$; so $\sup_kb_{n,k}<\infty$. For fixed $k$, $b_{n,k}=0$ once
the block $k$ is exhausted. For a nonnegative sequence $u$ in $\ell^p$, respectively $c_0$, put
$F_n(u)=(\sum_kb_{n,k}^pu_k^p)^{1/p}$, respectively $F_n(u)=\sup_kb_{n,k}u_k$. We show

$$
\mathcal{E}=\bigl\{A:A\subseteq^*\{n:F_n(u)\geq1\}\text{ for some }u\bigr\}\subseteq\mathcal{G}_1(\widehat{a}).\tag{IP}
$$

Let $A\in\mathcal{E}$. By {prf:ref}`lem-global-width-levels`(3), some $x^1,\dots,x^m$ cover $A$.
Put $u_k=(\sum_i\|x^i_k\|^p)^{1/p}$, respectively $u_k=\max_i\|x^i_k\|$. If
$\|R_nx^i\|\geq1$, then
$1\leq\|R_nx^i\|^p=\sum_k\|R_{n,k}x^i_k\|^p\leq F_n(u)^p$, respectively
$1\leq\sup_k\|R_{n,k}x^i_k\|\leq F_n(u)$. So $A\subseteq^*\{n:F_n(u)\geq1\}$.

Conversely, fix $k$. The operators $R_{n,k}$, for $n\geq0$, change only when a vector of the block $k$ is
listed, and vanish once the block is exhausted; so the set $\mathcal{R}_k$ of their nonzero values has at
most $d_k$ elements, and it contains $R_{0,k}=\mathrm{id}_{E_k}$. For $R\in\mathcal{R}_k$ choose
$v_R\in E_k$ with $\|v_R\|\leq1$ and $\|Rv_R\|\geq\|R\|/2$.
{prf:ref}`lem-one-vector-finitely-many-maps`, applied to the maps in $\mathcal{R}_k$ and to these vectors,
gives $w_k\in E_k$ with $\|w_k\|\leq d$ and $\|Rw_k\|\geq\|R\|/(2d)$ for every $R\in\mathcal{R}_k$; so
$\|R_{n,k}w_k\|\geq b_{n,k}/(2d)$ for every $n\geq0$.

Let $u$ be as in (IP) and put $y_k=2d\,u_kw_k$. As $\|y_k\|\leq2d^2u_k$, the sequence $y=(y_k)_k$ lies in
$X$, and $\|R_{n,k}y_k\|\geq b_{n,k}u_k$ for all $n$ and $k$; so $\|R_ny\|\geq F_n(u)$ for every $n$. Hence
the vector $y$ covers $\{n:F_n(u)\geq1\}$, and every set in the middle of (IP) lies in
$\mathcal{G}_1(\widehat{a})$. As $\mathcal{G}_1(\widehat{a})\subseteq\mathcal{E}$, this proves (IP) and (1).

(2) The coordinates are continuous, since

$$
|a_n^*(x)|\leq\|e_{k_n,r_n}^*\|\|x_{k_n}\|\leq\|e_{k_n,r_n}^*\|\|x\|,
$$

where $e_{k_n,r_n}^*$ is bounded by {prf:ref}`thm-finite-dimensional-norms` and
$\|x_k\|\leq\|x\|$ by the definition of the norm of $X$
({prf:ref}`def-lp-sums-finite-dimensional`). If $\mathcal{E}$ is proper, it is
$\boldsymbol{\Sigma}^0_2$ in the $\ell^p$ case by {prf:ref}`cor-sum-compact`. By
{prf:ref}`lem-continuous-coordinates`(1) and (3), $\widehat{a}$ is then an ideal Schauder basis
with critical ideal $\mathcal{E}$, which is a P-ideal by (1) and
{prf:ref}`cor-critical-p-ideal-width`. It is analytic ({prf:ref}`lem-critical-ideal-analytic`),
hence $\boldsymbol{\Pi}^0_3$ ({prf:ref}`cor-analytic-p-ideal-complexity`).

(3) In the $c_0$ case $\|R_nx\|=\sup_k\|R_{n,k}x_k\|$, so $b_n=\max_kb_{n,k}\geq1$, the maximum
being attained since untouched blocks give $1$. Let $A\in\mathcal{E}$, with $u\in c_0$ as in (IP),
and let $M\geq1$. Choose $K$ with $u_k\leq1/(2M)$ for $k>K$, and $N$ such that the blocks $1,\dots,K$ are
exhausted after $N$ steps. For $n\geq N$ in $A$ outside the finite exceptional set,
$1\leq F_n(u)=\sup_{k>K}b_{n,k}u_k\leq b_n/(2M)<b_n/M$; so only finitely many $n\in A$ have $b_n\leq M$.
Conversely suppose that $\{n\in A:b_n\leq M\}$ is finite for every $M$, and let $A'$ be the set of
$n\in A$ with $b_n>1$, which is cofinite in $A$. For $n\in A'$ choose $k(n)$ with $b_{n,k(n)}=b_n$;
this block has been touched and not exhausted after $n$ steps, which happens, for each fixed block, for
only finitely many $n$. So $u_k=\max\{b_n^{-1}:n\in A',\ k(n)=k\}$, with $\max\varnothing=0$, is well defined, and
$u\in c_0$, since for $\varepsilon>0$ only finitely many $n\in A$ have $b_n^{-1}\geq\varepsilon$.
Then $F_n(u)\geq b_{n,k(n)}u_{k(n)}\geq1$ for $n\in A'$, so $A\in\mathcal{E}$ by (IP). The map
$\varphi$ vanishes on $\varnothing$, is monotone, satisfies
$\varphi(A\cup B)=\max\{\varphi(A),\varphi(B)\}$, is at most $1$, and
$\varphi(A)=\lim_N\varphi(A\cap[1,N])$; so it is a lower semicontinuous submeasure
({prf:ref}`def-lsc-submeasure`). Moreover $\varphi(A\setminus[1,N])\to0$ if and only if for
every $M$ only finitely many $n\in A$ have $b_n\leq M$; so the displayed family is
$\mathrm{Exh}(\varphi)$. Finally $\mathcal{E}$ is proper if and only if $\mathbb{N}\notin\mathcal{E}$,
that is, if and only if $b_n$ does not tend to $\infty$.
:::

:::{prf:example} An interleaving with an improper error ideal
:label: ex-interleaving-improper

Let $\varepsilon_k>0$ with $\sum_k\varepsilon_k^2<\infty$, let every $E_k$ be $\mathbb{F}^2$ with the
Euclidean norm and the ordered basis $h_k=(1,0)$, $g_k=(1,\varepsilon_k)$, and let $\widehat{a}$ be
the order-preserving interleaving of these bases in $(\bigoplus_kE_k)_{\ell^2}$ in the order
$h_1,h_2,g_1,h_3,g_2,h_4,g_3,\dots$. Then the error ideal of $\widehat{a}$ is
$\mathcal{P}(\mathbb{N})$, although the block basis of the same bases has a proper critical ideal.
So the hypothesis that the error ideal be proper cannot be omitted in
{prf:ref}`thm-lattice-compression-transfer` and {prf:ref}`thm-interleaved-bounded-components`.
:::

:::{prf:proof}
After any number $n\geq1$ of steps there is $k$ such that $h_k$ has been listed and $g_k$ has not:
$k=1$ after one or two steps, and $k=j+1$ after $2j+1$ or $2j+2$ steps. Let $x_k=(0,\varepsilon_k)$, so
$x\in X$ and $x_k=g_k-h_k$. For such $n$ and $k$ the partial sum on the block $k$ is $-h_k$, so
$(R_nx)_k=g_k$ and $\|R_nx\|\geq\|g_k\|\geq1$. Hence $\mathbb{N}=D(x,1)$ lies in the error ideal. The
block basis has a proper critical ideal by {prf:ref}`thm-block-critical-ideals`.

The other hypotheses of {prf:ref}`thm-lattice-compression-transfer` hold, with $\ell^2$ as a
normalised Banach sequence lattice ({prf:ref}`lem-outer-lattice-sum`(4)). Since every $f\in E_k$ is
$h_k^*(f)h_k+g_k^*(f)g_k$, the local remainder $R_{k,1}$ is $f\mapsto g_k^*(f)g_k$. Put
$B_{k,0}=\mathrm{id}_{E_k}$, $B_{k,1}=B_{k,2}=0$, $T_{k,0}=T_{k,2}=0$, and $T_{k,1}=R_{k,1}$, so that
$\|B_{k,r}\|\leq1$. For the empty family take $g=0$. Given a nonempty family $(f^\alpha)$ in $E_k$
with $\sum_\alpha\|f^\alpha\|<\infty$, the numbers
$|g_k^*(f^\alpha)|\leq\|g_k^*\|\|f^\alpha\|$ tend to $0$ if the sequence is infinite, so one of them,
say for $\alpha=\alpha_0$, is the largest; then $g=f^{\alpha_0}$ satisfies $\|g\|\leq\sum_\alpha\|f^\alpha\|$
and $\|T_{k,1}f^\alpha\|=|g_k^*(f^\alpha)|\|g_k\|\leq\|T_{k,1}g\|$ for every $\alpha$. So the hypotheses hold
with $L=1$, $m=1$, $C=1$, and $H=1$.
:::

(sec-wbb-sparse)=
## Sparse interactions and width one

:::{prf:theorem} Lovász local lemma
:label: thm-lovasz-local-lemma

Let $(\Omega,\mathcal{F},\mathbb{P})$ be a probability space and let $\mathcal{A}$ be a finite set of
events. For each $A\in\mathcal{A}$ let $\Gamma(A)\subseteq\mathcal{A}\setminus\{A\}$ be such that the
classes $\{A\}$ and $\sigma(\mathcal{A}\setminus(\{A\}\cup\Gamma(A)))$ are independent. If there are
real numbers $x_A\in(0,1)$, for $A\in\mathcal{A}$, with

$$
\mathbb{P}(A)\leq x_A\prod_{B\in\Gamma(A)}(1-x_B)\qquad(A\in\mathcal{A}),
$$

then

$$
\mathbb{P}\Big(\Omega\setminus\bigcup_{A\in\mathcal{A}}A\Big)\geq\prod_{A\in\mathcal{A}}(1-x_A)>0.
$$

This theorem is given here without proof.
:::

:::{prf:corollary} The local lemma on finite products
:label: cor-local-lemma-finite-products

Let $I$ and $R$ be finite sets, let $\Omega_j$ ($j\in I$) be finite nonempty sets, let
$\Omega=\prod_{j\in I}\Omega_j$, and let $\mathbb{P}(A)=|A|/|\Omega|$ for $A\subseteq\Omega$. For
$r\in R$ let $A_r\subseteq\Omega$, and let $S_r\subseteq I$ be such that whether $\omega\in A_r$
depends only on $(\omega_j)_{j\in S_r}$. Put
$\Gamma(r)=\{r'\in R:r'\neq r,\ S_r\cap S_{r'}\neq\varnothing\}$. If there are $x_r\in(0,1)$, for
$r\in R$, with

$$
\mathbb{P}(A_r)\leq x_r\prod_{r'\in\Gamma(r)}(1-x_{r'})\qquad(r\in R),
$$

then some $\omega\in\Omega$ lies in none of the sets $A_r$.
:::

:::{prf:proof}
By {prf:ref}`ex-finite-probability-spaces`, $\mathbb{P}$ is a probability measure on the
$\sigma$-algebra of all subsets of $\Omega$, so that the coordinates $X_j(\omega)=\omega_j$, for
$j\in I$, are random variables, and $\sigma(X_j)$ consists of the sets $\{X_j\in B\}$ with
$B\subseteq\Omega_j$. They are independent: for a nonempty $J\subseteq I$ and sets
$B_j\subseteq\Omega_j$ ($j\in J$), the set $\bigcap_{j\in J}\{X_j\in B_j\}$ has
$\prod_{j\in J}|B_j|\prod_{j\in I\setminus J}|\Omega_j|$ elements, so that its probability is
$\prod_{j\in J}|B_j|/|\Omega_j|=\prod_{j\in J}\mathbb{P}(X_j\in B_j)$. For $T\subseteq I$ let
$\mathcal{G}_T=\sigma(\bigcup_{j\in T}\sigma(X_j))$. If whether $\omega\in A$ depends only on
$(\omega_j)_{j\in T}$, then $A\in\mathcal{G}_T$: for nonempty $T$, the set $A$ is the finite union,
over $\omega\in A$, of the sets $\bigcap_{j\in T}\{X_j=\omega_j\}$, and for $T=\varnothing$ it is
$\varnothing$ or $\Omega$, which lie in $\mathcal{G}_\varnothing=\{\varnothing,\Omega\}$.

Fix $r\in R$, let $R_r=R\setminus(\Gamma(r)\cup\{r\})$, and let $T_r=\bigcup_{r'\in R_r}S_{r'}$,
which is disjoint from $S_r$ by the definition of $\Gamma(r)$. Then $A_r\in\mathcal{G}_{S_r}$ and
$A_{r'}\in\mathcal{G}_{T_r}$ for $r'\in R_r$, so that
$\sigma(\{A_{r'}:r'\in R_r\})\subseteq\mathcal{G}_{T_r}$. If $S_r$ and $T_r$ are nonempty,
$\mathcal{G}_{S_r}$ and $\mathcal{G}_{T_r}$ are independent by
{prf:ref}`prop-independent-blocks`(1); if one of $S_r$ and $T_r$ is empty, its
$\sigma$-algebra is $\{\varnothing,\Omega\}$, and $\mathbb{P}(C\cap D)=\mathbb{P}(C)\mathbb{P}(D)$
for $C\in\{\varnothing,\Omega\}$ and every $D\subseteq\Omega$. Hence the classes $\{A_r\}$ and
$\sigma(\{A_{r'}:r'\in R_r\})$ are independent.

Let $R_0\subseteq R$ contain exactly one index $r$ for each set of the form $A_r$, so that
$r\mapsto A_r$ is injective on $R_0$ and $\bigcup_{r\in R_0}A_r=\bigcup_{r\in R}A_r$. Apply
{prf:ref}`thm-lovasz-local-lemma` to $\mathcal{A}=\{A_r:r\in R_0\}$, with
$\Gamma(A_r)=\{A_{r'}:r'\in\Gamma(r)\cap R_0\}$ and $x_{A_r}=x_r$ for $r\in R_0$. Since
$r\notin\Gamma(r)$ and $r\mapsto A_r$ is injective on $R_0$, the set $\Gamma(A_r)$ does not contain
$A_r$, and $\mathcal{A}\setminus(\{A_r\}\cup\Gamma(A_r))=\{A_{r'}:r'\in R_0\cap R_r\}$, whose
generated $\sigma$-algebra lies in $\sigma(\{A_{r'}:r'\in R_r\})$; so the classes $\{A_r\}$ and
$\sigma(\mathcal{A}\setminus(\{A_r\}\cup\Gamma(A_r)))$ are independent. As the factors $1-x_{r'}$
lie in $(0,1)$,

$$
\mathbb{P}(A_r)\leq x_r\prod_{r'\in\Gamma(r)}(1-x_{r'})\leq x_r\prod_{r'\in\Gamma(r)\cap R_0}(1-x_{r'})
=x_{A_r}\prod_{B\in\Gamma(A_r)}(1-x_B).
$$

Hence $\mathbb{P}(\Omega\setminus\bigcup_{r\in R}A_r)>0$, and some $\omega\in\Omega$ lies in no
$A_r$.
:::

:::{prf:lemma} Sparse choice of multipliers
:label: lem-sparse-multipliers

Let $Q$ be a finite set, let $Y_r$ ($r\in Q$) be normed spaces over $\mathbb{F}$, let $J_r$
($r\in Q$) be finite subsets of a set $I$, and let $\Delta\geq0$ be an integer such that for every
$r\in Q$ at most $\Delta$ indices $r'\in Q\setminus\{r\}$ have $J_r\cap J_{r'}\neq\varnothing$. Let
$w_{r,j}\in Y_r$ for $r\in Q$ and $j\in J_r$. Then there are real numbers $\xi_j\in[-1,1]$, for
$j\in\bigcup_rJ_r$, with

$$
\Bigl\|\sum_{j\in J_r}\xi_jw_{r,j}\Bigr\|\geq\frac1{4(\Delta+1)}\max_{j\in J_r}\|w_{r,j}\|\qquad(r\in Q),
$$

where $\max\varnothing=0$.
:::

:::{prf:proof}
Let $I_0=\bigcup_rJ_r$, which is finite, $\delta=1/(4(\Delta+1))$, $N=12(\Delta+1)$, let every
$\Omega_j$, $j\in I_0$, be the set of the $N+1$ numbers $-1+2i/N$ with $0\leq i\leq N$, and give
$\Omega=\prod_{j\in I_0}\Omega_j$ the measure $\mathbb{P}$ of
{prf:ref}`cor-local-lemma-finite-products`. Let $M_r=\max_{j\in J_r}\|w_{r,j}\|$, and let
$Q'$ be the set of $r$ with $M_r>0$; for $r\notin Q'$ there is nothing to prove.
If $Q'$ is empty take every $\xi_j=0$. For $r\in Q'$ choose $j_r\in J_r$ with
$\|w_{r,j_r}\|=M_r$ and, by {prf:ref}`cor-norming-functionals`, $\psi_r\in Y_r^*$ with
$\|\psi_r\|\leq1$ and $\psi_r(w_{r,j_r})=M_r$; the real part $\phi_r$ of $\psi_r$ is real-linear and
$|\phi_r(y)|\leq\|y\|$. Let $A_r$ be the set of $\xi\in\Omega$ with
$|\sum_{j\in J_r}\xi_j\phi_r(w_{r,j})|<\delta M_r$; it is determined by the coordinates in
$S_r=J_r$. For fixed values of the coordinates other than $\xi_{j_r}$, the condition says that
$\xi_{j_r}M_r$ lies in an open interval of length $2\delta M_r$, so that $\xi_{j_r}$ lies in an open
interval of length $2\delta=3(2/N)$. It contains at most three grid points since the endpoints
are excluded and the spacing is $2/N$. Hence

$$
\mathbb{P}(A_r)\leq\frac3{N+1}<\frac3N=\frac1{4(\Delta+1)}<\frac1{3(\Delta+1)}.
$$

The indices $r'\in Q'\setminus\{r\}$ with $J_r\cap J_{r'}\neq\varnothing$ are at most $\Delta$. If
$\Delta\geq1$, put $x_r=1/(\Delta+1)$ for every $r$; then
$x_r\prod_{r'\in\Gamma(r)}(1-x_{r'})\geq(\Delta+1)^{-1}(1+1/\Delta)^{-\Delta}\geq1/(3(\Delta+1))$, since
$(1+1/\Delta)^\Delta=\sum_{i\leq\Delta}\binom{\Delta}{i}\Delta^{-i}\leq\sum_{i\geq0}1/i!\leq1+\sum_{i\geq1}2^{1-i}=3$.
If $\Delta=0$, every $\Gamma(r)$ is empty and we put $x_r=1/2$. By
{prf:ref}`cor-local-lemma-finite-products`, applied with $I=I_0$, $R=Q'$, and the events $A_r$,
some $\xi\in\Omega$
lies in no $A_r$, and then
$\|\sum_{j\in J_r}\xi_jw_{r,j}\|\geq|\phi_r(\sum_{j\in J_r}\xi_jw_{r,j})|\geq\delta M_r$ for
$r\in Q'$, by real-linearity of $\phi_r$.
:::

:::{prf:definition} Scalar contraction constants
:label: def-scalar-contraction-constant

Let $(u_1,\dots,u_D)$ be a basis of a finite-dimensional normed space $E$ over $\mathbb{F}$, with dual
functionals $u_j^*$. A number $K\geq1$ is a *scalar contraction constant* of the basis if

$$
\Bigl\|\sum_{j\leq D}\lambda_jc_ju_j\Bigr\|\leq K\Bigl\|\sum_{j\leq D}c_ju_j\Bigr\|
\qquad(c_j,\lambda_j\in\mathbb{F},\ |\lambda_j|\leq1).\tag{UC}
$$
:::

:::{prf:lemma} Sparse simultaneous domination
:label: lem-sparse-witness-domination

Let $(u_1,\dots,u_D)$ be a basis of a finite-dimensional normed space $E$ with scalar contraction
constant $K$. Let $Q$ be a finite set and, for $r\in Q$, let $T_r\colon E\to E$ be the operators
$T_rx=\sum_{j\in J_r}u_j^*(x)v_{r,j}$, where $J_r\subseteq\{1,\dots,D\}$, $v_{r,j}\in E$, and, for
integers $b\geq1$ and $\Delta\geq0$, $|J_r|\leq b$ and at most $\Delta$ indices
$r'\in Q\setminus\{r\}$ have $J_r\cap J_{r'}\neq\varnothing$. Put $H=4b(\Delta+1)$. For every finite
or infinite sequence $(f^\alpha)$ in $E$ with $\sum_\alpha\|f^\alpha\|<\infty$ there is $g\in E$ with

$$
\|g\|\leq K\sum_\alpha\|f^\alpha\|,\qquad\|T_rf^\alpha\|\leq H\|T_rg\|\quad(r\in Q,\ \text{all }\alpha).
$$
:::

:::{prf:proof}
By {prf:ref}`thm-finite-dimensional-norms` the functionals $u_j^*$ are bounded, so the numbers
$m_j=\sum_\alpha|u_j^*(f^\alpha)|$ are finite. For $\xi\in[-1,1]^D$ put
$g_\xi=\sum_j\xi_jm_ju_j$. For each $\alpha$, the vector
$h^\alpha=\sum_j\xi_j|u_j^*(f^\alpha)|u_j$ is $\sum_j\lambda^\alpha_ju_j^*(f^\alpha)u_j$ with
$\lambda^\alpha_j=\xi_j|u_j^*(f^\alpha)|/u_j^*(f^\alpha)$, or $\lambda^\alpha_j=0$ if
$u_j^*(f^\alpha)=0$; so $\|h^\alpha\|\leq K\|f^\alpha\|$ by (UC). The series $\sum_\alpha h^\alpha$
converges absolutely, and as the $u_j^*$ are continuous its sum has coordinates $\xi_jm_j$; so it is
$g_\xi$, and $\|g_\xi\|\leq K\sum_\alpha\|f^\alpha\|$ for every $\xi$.

Now $T_rg_\xi=\sum_{j\in J_r}\xi_jw_{r,j}$ with $w_{r,j}=m_jv_{r,j}$. {prf:ref}`lem-sparse-multipliers`
gives numbers $\xi_j\in[-1,1]$ for $j\in\bigcup_rJ_r$, which we extend by $\xi_j=0$ to all
$j\leq D$, with $\|T_rg_\xi\|\geq M_r/(4(\Delta+1))$ for every $r$, where
$M_r=\max_{j\in J_r}m_j\|v_{r,j}\|$, with $\max\varnothing=0$. Put $g=g_\xi$. Then

$$
\|T_rf^\alpha\|\leq\sum_{j\in J_r}|u_j^*(f^\alpha)|\|v_{r,j}\|\leq\sum_{j\in J_r}m_j\|v_{r,j}\|\leq bM_r
\leq H\|T_rg\|.
$$
:::

:::{prf:definition} Sparse remainders
:label: def-sparse-remainders

Let $(E_k)$ be a sequence of nonzero finite-dimensional normed spaces over $\mathbb{F}$. Suppose
that each $E_k$ has an ordered basis $(e_{k,1},\dots,e_{k,d_k})$, with dual functionals
$e_{k,r}^*$, partial sums $P_{k,r}=\sum_{s\leq r}e_{k,s}^*(\cdot)e_{k,s}$, and local remainders
$R_{k,r}=\mathrm{id}_{E_k}-P_{k,r}$ for $0\leq r\leq d_k$, and a *reference basis*
$(u_{k,1},\dots,u_{k,d_k})$, with dual functionals $u_{k,j}^*$ and partial sums
$Q_{k,r}=\sum_{j\leq r}u_{k,j}^*(\cdot)u_{k,j}$, and that $K\geq1$ is a scalar contraction constant
of every reference basis. The bases $(e_{k,r})$ have
*sparse remainders* with integer parameters $b\geq1$ and $\Delta\geq0$ if for every $k$ and
$1\leq r<d_k$ there are $J_{k,r}\subseteq\{1,\dots,d_k\}$ with $|J_{k,r}|\leq b$ and vectors
$v_{k,r,j}\in E_k$ ($j\in J_{k,r}$) such that

$$
R_{k,r}x=x-Q_{k,r}x+\sum_{j\in J_{k,r}}u_{k,j}^*(x)v_{k,r,j}\qquad(x\in E_k),\tag{SR}
$$

and for every $r$ at most $\Delta$ indices $r'\neq r$ with $1\leq r'<d_k$ have
$J_{k,r}\cap J_{k,r'}\neq\varnothing$.
:::

:::{prf:lemma} Local compression for sparse remainders
:label: lem-sparse-local-compression

Suppose that the bases $(e_{k,r})$ have sparse remainders with parameters $b$ and $\Delta$ over
reference bases with scalar contraction constant $K$, and put $B_{k,r}=\mathrm{id}_{E_k}-Q_{k,r}$ and
$T_{k,r}=R_{k,r}-B_{k,r}$ for $0\leq r\leq d_k$. Then $\|B_{k,r}\|\leq K$, $T_{k,0}=T_{k,d_k}=0$, and
the hypotheses of {prf:ref}`thm-lattice-compression-transfer` on the decompositions
$R_{k,r}=B_{k,r}+T_{k,r}$ hold with $L=K$, $m=1$, $C=K$, and $H=4b(\Delta+1)$.
:::

:::{prf:proof}
Applying (UC) with $\lambda_j=0$ for $j\leq r$ and $\lambda_j=1$ for $j>r$ gives
$\|B_{k,r}\|\leq K$. As $R_{k,0}=\mathrm{id}=B_{k,0}$ and $R_{k,d_k}=0=B_{k,d_k}$, the maps $T_{k,0}$ and
$T_{k,d_k}$ vanish, and for $1\leq r<d_k$ the map $T_{k,r}$ is
$x\mapsto\sum_{j\in J_{k,r}}u_{k,j}^*(x)v_{k,r,j}$ by (SR). Given $(f^\alpha)$ in $E_k$ with
$\sum_\alpha\|f^\alpha\|<\infty$, {prf:ref}`lem-sparse-witness-domination`, applied to the
operators $T_{k,r}$ with $1\leq r<d_k$, gives $g$ with $\|g\|\leq K\sum_\alpha\|f^\alpha\|$ and
$\|T_{k,r}f^\alpha\|\leq H\|T_{k,r}g\|$ for these $r$, and trivially for $r=0$ and $r=d_k$.
:::

:::{prf:theorem} Sparse remainders have width one
:label: thm-sparse-remainders-width-one

Suppose that the bases $(e_{k,r})$ of the spaces $E_k$ have sparse remainders, and let $X$ be
$(\bigoplus_kE_k)_{\ell^p}$ for some $1\leq p<\infty$ or $(\bigoplus_kE_k)_{c_0}$.

1. The block basis of the bases $(e_{k,r})$ has a proper critical ideal $\mathcal{C}$, which is an
   analytic P-ideal with $\mathcal{C}=\mathcal{C}_1$; it is $\boldsymbol{\Sigma}^0_2$ in the $\ell^p$
   case and $\boldsymbol{\Pi}^0_3$ in the $c_0$ case.
2. Let $\widehat{a}$ be the biorthogonal system defined by an order-preserving interleaving of the
   bases $(e_{k,r})$, and suppose that the error ideal $\mathcal{E}$ of its remainders is proper.
   Then $\widehat{a}$ is an ideal Schauder basis with continuous coordinates, and its critical ideal
   $\mathcal{E}$ is an analytic P-ideal with $\mathcal{E}=\mathcal{G}_1(\widehat{a})$, which is
   $\boldsymbol{\Sigma}^0_2$ in the $\ell^p$ case and $\boldsymbol{\Pi}^0_3$ in the $c_0$ case.
:::

:::{prf:proof}
By {prf:ref}`lem-outer-lattice-sum`(4), $X$ is the sum over the normalised Banach sequence
lattice $\ell^p$, respectively $c_0$, and its block basis is the concatenation of the bases. By
{prf:ref}`lem-sparse-local-compression`, {prf:ref}`thm-lattice-compression-transfer` applies
with $m=1$. It gives (2) apart from the $\boldsymbol{\Sigma}^0_2$ bound, and, for the concatenation,
that the critical ideal is proper and an analytic P-ideal equal to
$\mathcal{G}_1(\widehat{a})$, which is $\mathcal{C}_1$ by {prf:ref}`lem-global-local-covering`,
and that it is $\boldsymbol{\Pi}^0_3$. In the $\ell^p$ case, {prf:ref}`cor-sum-compact` gives
the $\boldsymbol{\Sigma}^0_2$ bound for every enumeration with a proper critical ideal.
:::

:::{prf:corollary} Sparse remainders over sequence lattices
:label: cor-lattice-sparse-width-one

Suppose that the bases $(e_{k,r})$ of the spaces $E_k$ have sparse remainders, and let $E$ be a
normalised Banach sequence lattice. In $X=(\bigoplus_kE_k)_E$, the block basis of the bases
$(e_{k,r})$ has a proper critical ideal $\mathcal{C}=\mathcal{C}^E_1$; and for every order-preserving
interleaving of these bases whose error ideal $\mathcal{E}$ is proper, the system is an ideal
Schauder basis and $\mathcal{E}=\mathcal{G}_1$. All these ideals are analytic P-ideals, hence
$\boldsymbol{\Pi}^0_3$, and they are $\boldsymbol{\Sigma}^0_2$ if the closed unit ball of $E$ is closed
in $\mathbb{F}^{\mathbb{N}}$ with the product topology.
:::

:::{prf:proof}
Apply {prf:ref}`thm-lattice-compression-transfer` with $m=1$, whose hypotheses hold by
{prf:ref}`lem-sparse-local-compression`.
:::

:::{prf:corollary} Uniformly banded inverse changes of basis
:label: cor-banded-inverse-width-one

Let $(E_k)$ be a sequence of nonzero finite-dimensional normed spaces with reference bases
$(u_{k,1},\dots,u_{k,d_k})$ that have a common scalar contraction constant $K$. Let $M_k$ be
invertible upper triangular $d_k\times d_k$ matrices, and put $e_{k,r}=\sum_i(M_k)_{ir}u_{k,i}$. Suppose that
for some integer $q\geq1$

$$
(M_k^{-1})_{ij}=0\qquad\text{whenever }j-i>q\tag{BI}
$$

for every $k$. Then the bases $(e_{k,r})$ have sparse remainders with parameters $q$ and $2q-2$, and
the conclusions of {prf:ref}`thm-sparse-remainders-width-one` and
{prf:ref}`cor-lattice-sparse-width-one` hold for them. No bound on the entries or the condition
numbers of the $M_k$, or on the dimensions $d_k$, is assumed.
:::

:::{prf:proof}
Fix $k$ and omit it from the notation; let $N=M^{-1}$ and $D=d_k$. Since $M$ is upper triangular and
invertible, $\operatorname{span}\{e_1,\dots,e_r\}=\operatorname{span}\{u_1,\dots,u_r\}$ for every $r$,
so $N$ is upper triangular too. The functionals $\sum_jN_{sj}u_j^*$ take the value
$\sum_jN_{sj}M_{jt}=\delta_{st}$ at $e_t$, so they are the dual functionals $e_s^*$. If $j\leq r$,
then $N_{sj}=0$ for $s>r$, so $P_ru_j=\sum_{s\leq r}N_{sj}e_s=\sum_sN_{sj}e_s=\sum_i(MN)_{ij}u_i=u_j=Q_ru_j$.
If $j>r+q$, then $N_{sj}=0$ for $s\leq r$ by (BI), so $P_ru_j=0=Q_ru_j$. In both cases the map
$T_r=R_r-(\mathrm{id}-Q_r)=Q_r-P_r$ vanishes at $u_j$; hence $T_rx=\sum_{j\in J_r}u_j^*(x)T_ru_j$ with
$J_r=\{j:r<j\leq\min\{r+q,D\}\}$, which has at most $q$ elements, and $J_r\cap J_{r'}\neq\varnothing$
only if $|r-r'|<q$, which leaves at most $2q-2$ indices $r'\neq r$. This is (SR) with $b=q$ and
$\Delta=2q-2$, and {prf:ref}`thm-sparse-remainders-width-one` and
{prf:ref}`cor-lattice-sparse-width-one` apply.
:::

:::{prf:definition} Weighted summing transforms
:label: def-weighted-summing-transform

Let $(u_j)_{j\in I}$ be a finite or infinite sequence of vectors, indexed by $I=\{1,\dots,D\}$ or by
$I=\mathbb{N}$, and let $(t_j)_{j\in I}$ be nonzero scalars. The *weighted summing transform* of
$(u_j)$ with weights $(t_j)$ is the sequence $(a_r)_{r\in I}$ with $a_r=\sum_{j\leq r}t_ju_j$.
:::

:::{prf:lemma} Remainders of a weighted summing transform
:label: lem-finite-summing-transform

Let $(u_1,\dots,u_D)$ be a basis of a finite-dimensional normed space $V$, with dual functionals
$u_j^*$ and partial sums $Q_r=\sum_{j\leq r}u_j^*(\cdot)u_j$, and let $(a_r)$ be its weighted summing
transform with weights $(t_j)$. Then $(a_r)$ is a basis of $V$ with
$\operatorname{span}\{a_1,\dots,a_r\}=\operatorname{span}\{u_1,\dots,u_r\}$, its dual functionals are
$a_r^*=u_r^*/t_r-u_{r+1}^*/t_{r+1}$ for $r<D$ and $a_D^*=u_D^*/t_D$, and its remainders
$R_r=I-\sum_{s\leq r}a_s^*(\cdot)a_s$ satisfy

$$
R_rf=f-Q_rf+\frac{u_{r+1}^*(f)}{t_{r+1}}\,a_r\qquad(f\in V,\ 1\leq r<D).\tag{HW}
$$
:::

:::{prf:proof}
For this computation put $u_{D+1}^*=0$ and $t_{D+1}=1$. For $s\leq D$ and $r\leq D$,
$a_s^*(a_r)=\sum_{j\leq r}t_j(u_s^*(u_j)/t_s-u_{s+1}^*(u_j)/t_{s+1})$, which is $1$ if $s\leq r$
minus $1$ if $s+1\leq r$, that is, $\delta_{sr}$. So the $a_r$ are linearly independent, hence a basis
with the stated dual functionals, and the spans agree since $a_r\in\operatorname{span}\{u_1,\dots,u_r\}$
for every $r$. For $r<D$, with $c_s=u_s^*(f)/t_s$ and $a_0=0$,

$$
\sum_{s\leq r}a_s^*(f)a_s=\sum_{s\leq r}(c_s-c_{s+1})a_s=\sum_{s\leq r}c_s(a_s-a_{s-1})-c_{r+1}a_r,
$$

which is $Q_rf-u_{r+1}^*(f)a_r/t_{r+1}$, since $a_s-a_{s-1}=t_su_s$. This gives (HW).
:::

:::{prf:corollary} Every fixed number of summing transforms
:label: cor-iterated-summing-width-one

Let $(E_k)$ be a sequence of nonzero finite-dimensional normed spaces with reference bases
$(u_{k,1},\dots,u_{k,d_k})$ that have a common scalar contraction constant $K$, and fix an integer $q\geq1$. For
every $k$ let $(e_{k,r})_r$ arise from $(u_{k,j})_j$ by $q$ successive weighted summing transforms,
with arbitrary nonzero weights at every stage. Then the conclusions of
{prf:ref}`thm-sparse-remainders-width-one` and {prf:ref}`cor-lattice-sparse-width-one` hold
for the bases $(e_{k,r})$; in particular the critical ideal $\mathcal{C}$ of their block basis
satisfies $\mathcal{C}=\mathcal{C}_1$ and is an analytic P-ideal.
:::

:::{prf:proof}
Fix $k$ and omit it, and let $D=d_k$. Let $a^{(0)}=u$ and let $a^{(i)}$ be the transform of $a^{(i-1)}$ at stage $i$,
with dual functionals $a^{(i)*}_r$, and put $a^{(i)*}_{D+1}=0$ for $0\leq i\leq q$. By
{prf:ref}`lem-finite-summing-transform`,
$\operatorname{span}\{a^{(i)}_1,\dots,a^{(i)}_r\}=\operatorname{span}\{u_1,\dots,u_r\}$, and
$a^{(i)*}_r$ is a combination of $a^{(i-1)*}_r$ and $a^{(i-1)*}_{r+1}$; by induction on $i$, every
$a^{(i)*}_r$ is a combination of $u_r^*,\dots,u_{r+i}^*$ (those with index at most $D$). Write
$e_s=a^{(q)}_s=\sum_iM_{is}u_i$. Then $M$ is invertible and upper triangular, and since
$a^{(q)*}_r=\sum_j(M^{-1})_{rj}u_j^*$, as in the proof of {prf:ref}`cor-banded-inverse-width-one`,
we get $(M^{-1})_{rj}=0$ for $j-r>q$. {prf:ref}`cor-banded-inverse-width-one` applies.
:::

:::{prf:corollary} Banded triangular systems over an unconditional basis
:label: cor-infinite-banded-critical-p

Let $(u_j)_{j\geq1}$ be an unconditional basis of a Banach space $X$ over $\mathbb{F}$, with
unconditional basis constant $K$ and biorthogonal functionals $u_j^*$. Let $M=(M_{ij})$ and
$N=(N_{ij})$ be upper triangular matrices indexed by $\mathbb{N}$ with
$\sum_lN_{il}M_{lj}=\sum_lM_{il}N_{lj}=\delta_{ij}$ (finite sums), and suppose that $N_{ij}=0$ whenever
$j-i>q$, for some integer $q\geq1$. Put

$$
a_j=\sum_{i\leq j}M_{ij}u_i,\qquad a_i^*=\sum_{j=i}^{i+q}N_{ij}u_j^*.
$$

Then $\widehat{a}=(a_j,a_j^*)$ is a biorthogonal system with continuous coordinates. If the error
ideal $\mathcal{E}$ of its remainders is proper, then $\widehat{a}$ is an ideal Schauder basis, and
its critical ideal $\mathcal{E}$ is an analytic P-ideal with $\mathcal{E}=\mathcal{G}_1(\widehat{a})$,
which is $\boldsymbol{\Pi}^0_3$, and $\boldsymbol{\Sigma}^0_2$ if $X$ is reflexive. This applies to the
sequence obtained from $(u_j)$ by any fixed number $q$ of successive weighted summing transforms.
:::

:::{prf:proof}
Since $N_{il}=0$ for $l>i+q$, $a_i^*(a_j)=\sum_lN_{il}M_{lj}=\delta_{ij}$, and the $a_i^*$ are
continuous, as the $u_j^*$ are ({prf:ref}`def-schauder-basis`). Let
$Q_n=\sum_{j\leq n}u_j^*(\cdot)u_j$, so that $Q_nx\to x$ for every $x$, and let $S_n$ and $R_n$ be the
partial sums and remainders of $\widehat{a}$. If $j\leq n$, then $N_{ij}=0$ for $i>j$, so
$S_nu_j=\sum_iN_{ij}a_i=\sum_l(MN)_{lj}u_l=u_j$; if $j>n+q$, then $N_{ij}=0$ for $i\leq n$ and
$S_nu_j=0$. So the operator $T_n=R_n-(I-Q_n)$ vanishes at $u_j$ for $j\notin J_n=\{n+1,\dots,n+q\}$, and
by continuity $T_nx=\sum_{j\in J_n}u_j^*(x)T_nu_j$. Moreover $B_n=I-Q_n$ satisfies $B_nx\to0$, and
$J_n\cap J_{n'}\neq\varnothing$ only if $|n-n'|<q$.

Let $(f^\alpha)$ be a sequence in $X$ with $\sum_\alpha\|f^\alpha\|<\infty$, and put
$m_j=\sum_\alpha|u_j^*(f^\alpha)|$, which is finite. For $\xi\in[-1,1]^{\mathbb{N}}$ and every $\alpha$, the
series $h^\alpha_\xi=\sum_j\xi_j|u_j^*(f^\alpha)|u_j$ converges with $\|h^\alpha_\xi\|\leq K\|f^\alpha\|$:
it is $\sum_j\lambda_ju_j^*(f^\alpha)u_j$ with $|\lambda_j|\leq1$, and the inequality of
{prf:ref}`def-unconditional-basis`, applied to the blocks $(N',N'']$ and to $[1,N'']$, shows that
its partial sums are Cauchy and bounded by $K$ times those of $f^\alpha$. So
$g_\xi=\sum_\alpha h^\alpha_\xi$ converges, $\|g_\xi\|\leq K\sum_\alpha\|f^\alpha\|$, and
$u_j^*(g_\xi)=\xi_jm_j$; hence $T_ng_\xi=\sum_{j\in J_n}\xi_jw_{n,j}$ with $w_{n,j}=m_jT_nu_j$. Put
$M_n=\max_{j\in J_n}\|w_{n,j}\|$ and $\delta=1/(4(2q-1))$. The sets
$G_n=\{\xi\in[-1,1]^{\mathbb{N}}:\|\sum_{j\in J_n}\xi_jw_{n,j}\|\geq\delta M_n\}$ are closed in
$[-1,1]^{\mathbb{N}}$, which is compact ({prf:ref}`thm-heine-borel` and {prf:ref}`thm-tychonoff`), and
every finite intersection of them is nonempty by {prf:ref}`lem-sparse-multipliers`, with
$\Delta=2q-2$ (extend the numbers it gives by $0$). So some $\xi$ lies in every $G_n$
({prf:ref}`thm-compact-criteria`). With $g=g_\xi$ and $H=4q(2q-1)$,

$$
\|T_nf^\alpha\|\leq\sum_{j\in J_n}m_j\|T_nu_j\|\leq qM_n\leq H\|T_ng\|\qquad(n\geq1,\ \text{all }\alpha).
$$

Now suppose that $\mathcal{E}$ is proper. By {prf:ref}`lem-continuous-coordinates`(3),
$\widehat{a}$ is an ideal Schauder basis with critical ideal $\mathcal{E}$, and
{prf:ref}`lem-abstract-compression`, with $m=1$, $C=K$, and the decomposition $R_n=B_n+T_n$, gives
the P-property and $\mathcal{E}=\mathcal{G}_1(\widehat{a})$. As $X$ is separable,
$\mathcal{E}$ is analytic ({prf:ref}`lem-critical-ideal-analytic`), hence $\boldsymbol{\Pi}^0_3$
({prf:ref}`cor-analytic-p-ideal-complexity`); for reflexive $X$ it is $\boldsymbol{\Sigma}^0_2$
by {prf:ref}`thm-reflexive-critical-fsigma`.

For the last assertion, let $J$ be the upper triangular matrix with $J_{ij}=1$ for $i\leq j$, let
$J'$ have $J'_{ii}=1$, $J'_{i,i+1}=-1$, and all other entries $0$, so that $JJ'=J'J=I$, and let $W_i$
be the invertible diagonal matrices of the weights of the stages. The sequence obtained after $q$
stages is $a_j=\sum_iM_{ij}u_i$ with $M=W_1JW_2J\cdots W_qJ$, and
$N=J'W_q^{-1}J'W_{q-1}^{-1}\cdots J'W_1^{-1}$ satisfies $NM=MN=I$; all these products of upper
triangular matrices involve finite sums only, so they are associative. A product of upper triangular
matrices with $A_{il}=0$ for $l-i>\beta$ and $B_{lj}=0$ for $j-l>\gamma$ vanishes at $(i,j)$ when
$j-i>\beta+\gamma$; as $J'$ has this property with $\beta=1$ and diagonal matrices with $\beta=0$,
$N_{ij}=0$ for $j-i>q$.
:::

(sec-wbb-uniformity)=
## A uniformity alternative

:::{prf:proposition} Uniform widths for classes of blocks
:label: prop-block-width-uniformity

Let $\mathfrak{F}$ be a class of nonzero finite-dimensional normed spaces over $\mathbb{F}$, each with
an ordered basis, and fix either the $c_0$-sum or the $\ell^p$-sum for one $1\leq p<\infty$. For a
sequence $(E_k)_{k\geq1}$ of members of $\mathfrak{F}$ let $\mathcal{C}$ and $\mathcal{C}_m$ be the
critical ideal and the levels of the block basis of the sum of the $E_k$. The following are
equivalent:

1. for every sequence of members of $\mathfrak{F}$, $\mathcal{C}$ is a P-ideal;
2. there is $M\geq1$ such that $\mathcal{C}=\mathcal{C}_M$ for every sequence of members of
   $\mathfrak{F}$.
:::

:::{prf:proof}
By {prf:ref}`prop-block-witness-criterion`, (2) implies (1). Suppose (1), and suppose that (2)
fails. For every $m$ choose a sequence $(E^{(m)}_l)_{l\geq1}$ of members of $\mathfrak{F}$ whose
block basis has $\mathcal{C}^{(m)}\neq\mathcal{C}^{(m)}_m$. As
$\mathcal{C}^{(m)}_m=\mathcal{G}_m\subseteq\mathcal{C}^{(m)}$ ({prf:ref}`lem-global-local-covering`
and {prf:ref}`lem-global-width-levels`(3)), there is $A_m\in\mathcal{C}^{(m)}\setminus\mathcal{C}^{(m)}_m$,
and, as $\mathcal{C}^{(m)}=\bigcup_s\mathcal{C}^{(m)}_s$ ({prf:ref}`prop-block-witness-criterion`),
some $s_m$ with $A_m\in\mathcal{C}^{(m)}_{s_m}$. List the pairs $(m,l)\in\mathbb{N}\times\mathbb{N}$
in order of increasing $m+l$, and for equal sums in order of increasing $m$, as
$(m(k),l(k))_{k\geq1}$; for fixed $m$ the indices $l$ then appear in increasing order, at positions
$k^m_1<k^m_2<\cdots$. Let $E_k=E^{(m(k))}_{l(k)}$, with its ordered basis. For each $m$ let
$\widehat{A}_m$ be the set whose section in the block $k^m_l$ is the section of $A_m$ in the block
$l$, for every $l$, and whose other sections are empty. The local covering costs of a section depend
only on the block, its ordered basis, and the kind of sum, and $\theta_{s,k}(\varnothing)=0$; so for
every $s$ the sequence $(\theta_{s,k}((\widehat{A}_m)_k))_k$ is the sequence
$(\theta_{s,l}((A_m)_l))_l$ of the block sequence $(E^{(m)}_l)$, placed at the positions $k^m_l$, with
zeros elsewhere. Hence $\widehat{A}_m\in\mathcal{C}_{s_m}\setminus\mathcal{C}_m$, and
$\widehat{A}_m\in\mathcal{C}$. So no level $\mathcal{C}_m$ of the sequence $(E_k)$ equals its
critical ideal, which therefore is not a P-ideal ({prf:ref}`prop-block-witness-criterion`),
contrary to (1).
:::

% history

Moser and Tardos state the Lovász local lemma in the general form of
{prf:ref}`thm-lovasz-local-lemma`, which they credit to Erdős and Lovász
(Theorem 1.1 of {cite}`MoserTardos2010`); where they ask that each event be independent from the collection
of the events outside $\{A\}\cup\Gamma(A)$, {prf:ref}`thm-lovasz-local-lemma` asks that it be
independent of the $\sigma$-algebra that these events generate. In their paper of 2010, Moser and
Tardos gave a constructive proof of the version for events determined by finitely many mutually
independent random variables (Theorem 1.2 of {cite}`MoserTardos2010`).
{prf:ref}`cor-local-lemma-finite-products` follows from {prf:ref}`thm-lovasz-local-lemma` for
coordinates uniformly distributed on a product of finite sets, and also from that version.

Kwela and Swaczyna described the critical ideal of a basis that is simple over an unconditional basis,
so that its remainders differ from those of the unconditional basis by maps of rank at most one of a
special form, and proved that it is then a P-ideal
(Definition 2.5, Lemma 3.3, and Proposition 3.5 of {cite}`KwelaSwaczyna2025`). They also observed that for
bases of $\ell^p$, $1\leq p<\infty$, that are simple over the unit vector basis the critical ideal is
$\boldsymbol{\Sigma}^0_2$, while in $c_0$ it need not be (Remark 6.6 of {cite}`KwelaSwaczyna2025`).

The other results of this page, apart from the improvements named below, are due to Lupini and come from
a preprint of 2026, posted on Zenodo, which has not been refereed {cite:p}`LupiniCriticalIdeals2026`. The preprint obtains
{prf:ref}`prop-quasi-banach-compact-witnesses` from its compactness argument for
$\boldsymbol{\Sigma}^0_2$ critical ideals, as the adaptation of that argument to outer $\ell^p$-sums
with $0<p<1$, and recalls that specific simple examples in $\ell^p$ were known from Kwela and Swaczyna
(Remark 9.4 of {cite}`LupiniCriticalIdeals2026`). It describes the results of
[](#sec-wbb-sparse) as an extension of the mechanism of their Lemma 3.3 and Proposition 3.5
to inverse matrices of bounded bandwidth and to blocks (Section 12 of {cite}`LupiniCriticalIdeals2026`);
it uses the formulation of the local lemma in Theorem 1.1 of Moser and Tardos
(Section 12 of {cite}`LupiniCriticalIdeals2026`), and applies it in its proof of
{prf:ref}`lem-sparse-witness-domination` to multipliers uniformly distributed on $[-1,1]$
(proof of Lemma 12.1 of {cite}`LupiniCriticalIdeals2026`), which the proof of
{prf:ref}`lem-sparse-multipliers` takes on a finite grid.

In this History the numbers of results are those of the second version of the preprint, of 5 November
2026, except where the fourth version is named.
For blocks of dimension at most $d$ that version covers every set of the critical ideal by $d$ vectors, where
{prf:ref}`thm-lattice-block-widths`(5) and {prf:ref}`thm-interleaved-bounded-components` give one vector
(Theorems 9.5 and 10.7 of {cite}`LupiniCriticalIdeals2026`); for $0<p<1$ it states the formula of
{prf:ref}`thm-quasi-banach-block-widths`(5) without a number of vectors
(Theorem 9.3 of {cite}`LupiniCriticalIdeals2026`). For bases divided into at most $q$ consecutive basic pieces
it uses $2q$ vectors, where {prf:ref}`thm-piecewise-basic-critical-p` gives one
(Theorem 10.5 of {cite}`LupiniCriticalIdeals2026`). The fourth version, of 29 December 2026, gives one
vector in all these cases {cite:p}`LupiniCriticalIdeals2026v4`. It contains {prf:ref}`lem-one-vector-finitely-many-maps` with
the same constant (Lemma 3.5, p. 19 of {cite}`LupiniCriticalIdeals2026v4`), and
{prf:ref}`lem-combining-two-witnesses` and {prf:ref}`lem-one-witness-basic-pieces` with
larger constants (Lemmas 10.5 and 10.6, p. 84 of {cite}`LupiniCriticalIdeals2026v4`), and says that the
argument on a finite grid and the method of combining two witnesses also occur in the draft of this page
(Section 10, p. 81 of {cite}`LupiniCriticalIdeals2026v4`). Under finite-codimensional control, where
{prf:ref}`prop-finite-codim-block-p` uses $d$ vectors, it gives one
(Proposition 10.3, p. 82 of {cite}`LupiniCriticalIdeals2026v4`). This version has not been refereed either.

The preprint states {prf:ref}`prop-finite-codim-block-p` for $\ell^p$-sums and $c_0$-sums, and
indicates its extension to unconditional finite-dimensional decompositions
(Proposition 10.3 and the paragraph after Theorem 10.5 of {cite}`LupiniCriticalIdeals2026`). It states the
$\boldsymbol{\Sigma}^0_2$ bound of {prf:ref}`prop-lattice-interleaving-fsigma` for proper
order-preserving interleavings (the paragraph after Theorem 9.7 of {cite}`LupiniCriticalIdeals2026`); the
proof given here does not use the order. It takes the outer sequence lattices of
[](#sec-wbb-lattice-sums) with an order-continuous norm
(Section 9.3 of {cite}`LupiniCriticalIdeals2026`); here they are Banach sequence lattices in the sense of
[](#sec-realisation-critical-ideals), in which every vector is by definition the sum of its
coordinate series, with unit vectors of norm one.
