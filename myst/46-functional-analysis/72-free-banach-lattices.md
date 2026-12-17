(sec-free-banach-lattices)=
# Free Banach lattices

Every contraction of a Banach space $X$ into a Banach lattice extends to a lattice homomorphism
on the free Banach lattice over $X$. De Pagter and Wickstead introduced the free Banach lattice
over a set (Definition 4.1 of {cite}`DePagterWickstead2015`), and Avilés, Rodríguez and Tradacete
the one over a Banach space {cite}`AvilesRodriguezTradacete2018`. One can require the Banach
lattices that receive the contractions to satisfy further inequalities, for example
$p$-convexity with constant $1$, and one can prescribe an order on $X$ and consider only
positive contractions. Both changes can make the norm of the free lattice smaller, and they
never make it larger. Jardón-Sánchez, Laustsen, Taylor, Tradacete and Troitsky studied
inequalities of this kind {cite}`JardonSanchezEtAl2022`. This entry uses the more general setting
of de Jeu and Jiang, in which an inequality may be required only for the tuples that satisfy an
arbitrary set of homogeneous conditions, and $X$ is a pre-ordered Banach space
{cite}`DeJeuJiang2026`.

The free lattice for the $p$-convex Banach lattices is a space of functions on a set of
functionals, with an explicit norm ({prf:ref}`thm-free-p-convex`). For an arbitrary class
defined by such inequalities, the free lattice is obtained from the one without conditions in
countably many steps. Each step replaces the unit ball by a closed solid convex hull, and the
free norm is the infimum of the norms found in this way ({prf:ref}`thm-free-norm`). It is
also the infimum of the free norms for finite-dimensional subspaces of $X$ and finite sets of
conditions ({prf:ref}`thm-local-free-norm`). The construction in countably many steps, the
two formulas for the norm and their consequences are from a preprint of Lupini posted on Zenodo
{cite}`LupiniFreeNorm2026`. Some of its proofs are replaced here by shorter ones, based on
{prf:ref}`prop-implication-transfer`.

The canonical map of $X$ into a free lattice need not be isometric if $X$ is considered with an
order. [](#sec-isometric-canonical-maps) characterises the Banach lattices $X$ for
which the canonical map into the free $p$-convex Banach lattice is isometric. For $1<p<\infty$
this does not imply that $X$ is $p$-convex with constant $1$
({prf:ref}`thm-isometric-not-convex`), which answers a question of de Jeu and Jiang. These
results are from a second preprint of Lupini {cite}`LupiniIsometricMaps2026`. Neither of the two
preprints has been refereed.

All vector spaces are real. A *contraction* is a linear map of norm at most $1$ between
normed spaces, and $B_E$ is the closed unit ball of a normed space $E$. We use the spaces $H_n$
of homogeneous functions and the elements $h(x_1,\dots,x_n)$ of
{prf:ref}`thm-homogeneous-calculus`. If $x=(x_1,\dots,x_n)$ is a tuple of elements of a
vector space and $T$ is a linear map on this space, then $Tx$ is the tuple $(Tx_1,\dots,Tx_n)$.
So {prf:ref}`thm-homogeneous-calculus`(2) says that $T(h(x))=h(Tx)$ if $T$ is a lattice
homomorphism between Banach lattices.

(sec-convexity-types)=
## Classes defined by homogeneous inequalities

:::{prf:definition} Convexity types
:label: def-convexity-type

Let $n\in\mathbb{N}$. A function $d\colon[0,\infty)^n\to\mathbb{R}$ is *increasing* if
$d(r)\leq d(s)$ whenever $r_i\leq s_i$ for all $i$. A *convexity implication* in $n$
variables is a triple $\alpha=(A,c,d)$ that consists of a set $A\subseteq H_n$, which may be
empty or infinite, a function $c\in H_n$ and an increasing function
$d\colon[0,\infty)^n\to\mathbb{R}$ with $d(0)=0$.

Let $E$ be a Banach lattice and $z=(z_1,\dots,z_n)\in E^n$. We write
$\nu(z)=(\|z_1\|,\dots,\|z_n\|)$. The tuple $z$ is *admissible* for $\alpha$ if $a(z)\leq0$
for every $a\in A$, and $E$ *satisfies* $\alpha$ if

$$
 \|c(z)\|\leq d(\nu(z))\qquad\text{for every tuple }z\in E^n\text{ that is admissible for }\alpha .
$$

A *convexity type* is a set $\mathcal{D}$ of convexity implications, in possibly different
numbers of variables, and $E$ is *$\mathcal{D}$-convex* if it satisfies every element of
$\mathcal{D}$. De Jeu and Jiang allow an implication to have several consequences with the same
set $A$ (Section 3.2 of {cite}`DeJeuJiang2026`); it can be replaced by several implications in the
sense of this definition.
:::

Since $d$ is increasing and $d(0)=0$, it has no negative values. It need not be continuous.

:::{prf:example}
:label: ex-convexity-types

Let $1\leq p\leq\infty$ and $M\geq1$. For $n\in\mathbb{N}$ let
$c_n(\xi)=(\sum_i|\xi_i|^p)^{1/p}$ and $d_n(r)=M(\sum_ir_i^p)^{1/p}$, with maxima instead if
$p=\infty$. The Banach lattices that satisfy all implications $(\emptyset,c_n,d_n)$ are the
$p$-convex Banach lattices with constant $M$. We write $\mathcal{D}_p$ for this type if $M=1$.
So the $\mathcal{D}_\infty$-convex Banach lattices are the AM-spaces, and every Banach lattice
is $\mathcal{D}_1$-convex.

A tuple is admissible for $A=\{\sum_{i\neq j}|\xi_i|\wedge|\xi_j|\}$ if and only if its entries
are pairwise disjoint. The implications $(A,c_n,d_n)$ with this set $A$ define the Banach
lattices with an *upper $p$-estimate* with constant $M$. Similarly
$A=\{\sum_i(|\xi_i|-\xi_i)\}$ expresses that the entries are positive.

A nonzero Banach lattice contains a vector sublattice that is isometrically isomorphic to
$\mathbb{R}$, spanned by a positive element. So there is a nonzero $\mathcal{D}$-convex Banach
lattice if and only if $\mathbb{R}$ is $\mathcal{D}$-convex. For
$\mathcal{D}=\{(\emptyset,c,d)\}$ with $c(\xi)=2\xi$ and $d(r)=r$ this is not the case. See
Examples 3.6–3.8 and the remarks after Remark 3.13 of {cite}`DeJeuJiang2026`.
:::

:::{prf:lemma}
:label: lem-scaled-bound

Let $d\colon[0,\infty)^n\to\mathbb{R}$ be increasing with $d(0)=0$, and put

$$
 d^\flat(r)=\inf_{t>0}\frac{d(tr)}{t}\qquad(r\in[0,\infty)^n).
$$

1. $d^\flat$ is increasing, $0\leq d^\flat\leq d$, and $d^\flat(tr)=t\,d^\flat(r)$ for
   $t\geq0$.
2. Let $r\neq0$, let $m$ be the smallest nonzero coordinate of $r$, and let
   $\varepsilon\geq0$. If $s\in[0,\infty)^n$ satisfies $s_i\leq r_i+\varepsilon$ for all $i$, and
   $s_i=0$ whenever $r_i=0$, then $d^\flat(s)\leq(1+\varepsilon/m)\,d^\flat(r)$.
3. Let $\alpha=(A,c,d)$ be a convexity implication, $E$ a Banach lattice, $z\in E^n$ a tuple
   that is admissible for $\alpha$, and $p$ a seminorm on $E$ with $p(c(tz))\leq d(\nu(tz))$ for
   all $t>0$. Then $p(c(z))\leq d^\flat(\nu(z))$.

This is Lemma 2.3 of {cite}`LupiniFreeNorm2026`.
:::

:::{prf:proof}
(1) is clear from the definition. (2) We have $s_i\leq(1+\varepsilon/m)r_i$ for all $i$, and
$d^\flat$ is increasing and homogeneous. (3) We have $t\,p(c(z))=p(c(tz))\leq d(t\,\nu(z))$ for
all $t>0$.
:::

In particular, $E$ satisfies $\alpha$ if and only if $\|c(z)\|\leq d^\flat(\nu(z))$ for every
admissible $z$, because $tz$ is admissible for $t>0$ if $z$ is. The function $d^\flat$ can be
discontinuous at points with a coordinate $0$. For example, the function with $d(r)=r_1$ if
$r_2=0$ and $d(r)=2r_1+r_2$ if $r_2>0$ is increasing and $d^\flat=d$. Because of this, the
following arguments do not change those entries of a tuple that are $0$.

:::{prf:lemma}
:label: lem-admissible-distance

Let $A\subseteq H_n$ and $S\subseteq\{1,\dots,n\}$, let
$Z=\{\xi\in\mathbb{R}^n:a(\xi)\leq0\text{ for all }a\in A\}$, and for $\xi\in\mathbb{R}^n$ let
$b(\xi)$ be the sum of $\min_{\zeta\in Z}\max_i|\xi_i-\zeta_i|$ and $\sum_{i\notin S}|\xi_i|$.
Then $b\in H_n$ and $b\geq0$. For a tuple $z$ of elements of a Banach lattice, $b(z)=0$ if and
only if $a(z)\leq0$ for all $a\in A$ and $z_i=0$ for all $i\notin S$
(Lemma 2.2 of {cite}`LupiniFreeNorm2026`).
:::

:::{prf:proof}
The set $Z$ is closed, contains $0$, and $t\zeta\in Z$ for $\zeta\in Z$ and $t\geq0$. So the
distance from $Z$ is continuous and positively homogeneous. Let $z\in E^n$ and
$u=|z_1|\vee\dots\vee|z_n|$. If $u=0$, there is nothing to prove. Otherwise the ideal $E_u$ with
its norm $\|\cdot\|_u$ can be identified with a space $C(K)$
({prf:ref}`prop-principal-ideals` and {prf:ref}`thm-kakutani-am`). The inclusion of
$E_u$ in $E$ is a lattice homomorphism, so the elements $h(z)$ with $h\in H_n$ can be computed
in $C(K)$, and there they are given by $h(z)(t)=h(z_1(t),\dots,z_n(t))$. Both conditions
therefore mean that $(z_1(t),\dots,z_n(t))$ belongs to $Z$ and $z_i(t)=0$ for $i\notin S$, for
every $t\in K$.
:::

(sec-functional-cutoffs)=
## Admissible tuples and lattice homomorphisms

Let $T\colon E\to F$ be a contractive lattice homomorphism. If $b(Tz)$ is small for a tuple $z$
in $E$, then $z$ need not be close to a tuple $y$ with $b(y)=0$. The next lemma gives a tuple
$y$ with $b(y)=0$ for which at least the value of a given functional at $|c(Ty)|$ is close to
its value at $|c(Tz)|$.

:::{prf:lemma}
:label: lem-functional-cutoff

Let $b,c\in H_n$ with $b\geq0$, and let $B,\varepsilon>0$. There is $\theta>0$, which depends
only on $b$, $c$, $B$ and $\varepsilon$, with the following property. Let $T\colon E\to F$ be a
contractive lattice homomorphism between Banach lattices, let $\varphi\in F^*$ be positive with
$\|\varphi\|\leq1$, and let $z\in E^n$ satisfy $\|\,|z_1|\vee\dots\vee|z_n|\,\|\leq B$ and
$\|b(Tz)\|<\theta$. Then there are finitely many pairwise disjoint positive elements of $E$, and
a tuple $y=(y_1,\dots,y_n)$ of elements of their linear span, with $b(y)=0$,

$$
 \|y_i\|\leq\|z_i\|+\varepsilon\quad(1\leq i\leq n),\qquad
 \bigl|\varphi(|c(Ty)|)-\varphi(|c(Tz)|)\bigr|<\varepsilon .
$$

This is Lemma 3.1 of {cite}`LupiniFreeNorm2026`.
:::

:::{prf:proof}
For $\xi\in\mathbb{R}^n$ let $|\xi|_\infty=\max_i|\xi_i|$ and
$\operatorname{dist}(\xi,Z)=\min_{\zeta\in Z}|\xi-\zeta|_\infty$, where $Z=b^{-1}(0)$, a closed
set with $tZ\subseteq Z$ for $t\geq0$. Let $M$ be the maximum of $|c|$ on $[-2,2]^n$. Choose
$\delta$ with $0<\delta<\frac12$ and $2\delta B<\varepsilon$ such that
$\bigl||c(\xi)|-|c(\eta)|\bigr|\leq \varepsilon/(3B)$ for all $\xi,\eta\in[-2,2]^n$ with
$|\xi-\eta|_\infty<2\delta$. By compactness there is $m>0$ with $b(\xi)\geq m$ for all $\xi$
with $|\xi|_\infty=1$ and $\operatorname{dist}(\xi,Z)\geq\delta$. Let $\theta>0$ with
$2M\theta/m<\varepsilon/3$.

Let $T$, $\varphi$ and $z$ be as in the statement, and let $u=|z_1|\vee\dots\vee|z_n|$. If
$u=0$, take $y=0$. Otherwise identify $E_u$ with a space $C(K)$ such that $u$ corresponds to $1$
({prf:ref}`prop-principal-ideals` and {prf:ref}`thm-kakutani-am`). Then $z$ is a
continuous function from $K$ to $\mathbb{R}^n$ with $|z(t)|_\infty=1$ for all $t\in K$, and for
$h\in H_n$ the element $h(z)$ is the function $t\mapsto h(z(t))$. The restriction of
$\varphi\circ T$ to $E_u$ is a positive linear functional on $C(K)$, so it is the integral for a
regular Borel measure $\mu\geq0$ on $K$ ({prf:ref}`thm-riesz-representation`), and
$\mu(K)=\varphi(Tu)\leq\|u\|\leq B$. Since $T$ is a lattice homomorphism,

$$
 \int_Kb(z(t))\,d\mu(t)=\varphi(b(Tz))<\theta .
$$

So the open set $D=\{t\in K:\operatorname{dist}(z(t),Z)>\delta\}$ satisfies
$\mu(D)\leq\theta/m$.

Each point $z(t)$ with $t\in K\setminus D$ has distance at most $\delta$ from some element of
$Z$. By compactness there are $\zeta^1,\dots,\zeta^N\in Z$ and open sets $O_1,\dots,O_N$ that
cover $K\setminus D$ such that $|z(t)-\zeta^j|_\infty<2\delta$ for $t\in O_j$, and
$|\zeta^j|_\infty\leq1+\delta$. Divide $K\setminus D$ into disjoint Borel sets contained in
$O_1,\dots,O_N$. Since $\mu$ is regular, there are disjoint compact sets $L_j\subseteq O_j$ such
that $2M\,\mu\bigl((K\setminus D)\setminus\bigcup_jL_j\bigr)<\varepsilon/3$. Choose pairwise
disjoint open sets $V_j$ with $L_j\subseteq V_j\subseteq O_j$ and continuous functions
$\psi_j\colon K\to[0,1]$ with $\psi_j=1$ on $L_j$ and $\psi_j=0$ outside $V_j$. These functions
are pairwise disjoint positive elements of $E$. Put $y_i=\sum_j\zeta^j_i\psi_j$.

At each point of $K$ the tuple $y$ is $0$ or a multiple $\psi_j(t)\zeta^j$ of an element of $Z$,
so $b(y)=0$. If $\psi_j(t)\neq0$, then $|y_i(t)|\leq|\zeta^j_i|\leq|z_i(t)|+2\delta$. So
$|y_i|\leq|z_i|+2\delta u$ and $\|y_i\|\leq\|z_i\|+2\delta B\leq\|z_i\|+\varepsilon$. On
$\bigcup_jL_j$ we have $|y-z|_\infty<2\delta$, and everywhere $y$ and $z$ have values in
$[-2,2]^n$. Since $\varphi(|c(Ty)|)=\int_K|c(y(t))|\,d\mu(t)$, and similarly for $z$, the
difference in the statement is at most

$$
 \int_K\bigl||c(y(t))|-|c(z(t))|\bigr|\,d\mu(t)
 \leq\frac{\varepsilon}{3B}\,\mu(K)+2M\,\mu\Bigl(K\setminus\bigcup_jL_j\Bigr)<\varepsilon .
$$
:::

The span of finitely many pairwise disjoint positive elements $v_1,\dots,v_k$ of a vector
lattice is a finite-dimensional vector sublattice, since $|\sum_ja_jv_j|=\sum_j|a_j|v_j$.

:::{prf:proposition}
:label: prop-implication-transfer

Let $\alpha=(A,c,d)$ be a convexity implication in $n$ variables, $F$ a Banach lattice,
$x\in F^n$ a tuple that is admissible for $\alpha$, and $r\in[0,\infty)^n$. Suppose that for
every $\varepsilon>0$ there are a Banach lattice $E$, a contractive lattice homomorphism
$T\colon E\to F$ and a tuple $z\in E^n$ with the following properties.

1. $\|Tz_i-x_i\|<\varepsilon$ and $\|z_i\|\leq r_i+\varepsilon$ for all $i$, and $z_i=0$ if
   $r_i=0$.
2. $\|T(c(y))\|\leq d^\flat(\nu(y))$ for every tuple $y\in E^n$ that is admissible for
   $\alpha$ and whose entries belong to a finite-dimensional vector sublattice of $E$.

Then $\|c(x)\|\leq d^\flat(r)$. This is the common part of the proofs of Corollary 3.2,
Proposition 3.3 and Theorems 4.3 and 5.1 in {cite}`LupiniFreeNorm2026`.
:::

:::{prf:proof}
Let $S=\{i:r_i>0\}$. By (1), $x_i=0$ for $i\notin S$. If $S=\emptyset$, then $x=0$ and $c(x)=0$.
Let $S\neq\emptyset$, let $m$ be the smallest nonzero coordinate of $r$, and let $b\in H_n$ be
the function of {prf:ref}`lem-admissible-distance` for $A$ and $S$. Then $b(x)=0$. By
{prf:ref}`thm-dual-banach-lattice`(4) there is a positive $\varphi\in F^*$ with
$\|\varphi\|\leq1$ and $\varphi(|c(x)|)=\|c(x)\|$. Let $0<\varepsilon<1$, and let $\theta$ be
the number of {prf:ref}`lem-functional-cutoff` for $b$, $c$, $B=\sum_i(r_i+1)$ and
$\varepsilon$.

The calculus is continuous. So there is $\varepsilon'$ with $0<\varepsilon'\leq\varepsilon$ such
that $\|b(w)\|<\theta$ and $\|c(w)-c(x)\|<\varepsilon$ for all $w\in F^n$ with
$\|w_i-x_i\|<\varepsilon'$ for all $i$. Let $E$, $T$ and $z$ be as in the assumption for
$\varepsilon'$. Then $\|b(Tz)\|<\theta$, and the norm of $|z_1|\vee\dots\vee|z_n|$ is at most
$\sum_i\|z_i\|\leq B$. Let $y$ be the tuple given by {prf:ref}`lem-functional-cutoff`. It is
admissible for $\alpha$ and $y_i=0$ for $i\notin S$, because $b(y)=0$. Its entries belong to a
finite-dimensional vector sublattice, and $\|y_i\|\leq r_i+2\varepsilon$. Therefore

$$
\begin{aligned}
 \|c(x)\|-2\varepsilon&<\varphi(|c(Tz)|)-\varepsilon<\varphi(|T(c(y))|)\\
 &\leq\|T(c(y))\|\leq d^\flat(\nu(y))\leq\Bigl(1+\frac{2\varepsilon}{m}\Bigr)d^\flat(r)
\end{aligned}
$$

by (2) and {prf:ref}`lem-scaled-bound`(2). Now let $\varepsilon\to0$.
:::

:::{prf:theorem} Permanence properties
:label: thm-convexity-permanence

Let $\mathcal{D}$ be a convexity type and $E$ a Banach lattice.

1. Suppose that $\|x\|=\sup_{T\in\mathcal{T}}\|Tx\|$ for all $x\in E$, where $\mathcal{T}$ is
   a set of contractive lattice homomorphisms of $E$ into $\mathcal{D}$-convex Banach lattices.
   Then $E$ is $\mathcal{D}$-convex. In particular, closed vector sublattices of
   $\mathcal{D}$-convex Banach lattices are $\mathcal{D}$-convex, and for $\mathcal{D}$-convex
   Banach lattices $E_\gamma$ so is the Banach lattice of all bounded families
   $(x_\gamma)\in\prod_\gamma E_\gamma$ with the norm $\sup_\gamma\|x_\gamma\|$.
2. (Lupini) If every finite-dimensional vector sublattice of $E$ is $\mathcal{D}$-convex,
   then $E$ is $\mathcal{D}$-convex.
3. (Lupini) If $E$ is $\mathcal{D}$-convex and $J$ is a closed ideal of $E$, then $E/J$ is
   $\mathcal{D}$-convex.

For (1) see Lemma 3.11 of {cite}`DeJeuJiang2026`. Statements (2) and (3) are Corollary 3.2
and Proposition 3.3 of {cite}`LupiniFreeNorm2026`. Under additional assumptions, (3) is due to
Jardón-Sánchez, Laustsen, Taylor, Tradacete and Troitsky
(Lemma 4.7 of {cite}`JardonSanchezEtAl2022`) and to de Jeu and Jiang
(Lemma 3.10 of {cite}`DeJeuJiang2026`).
:::

:::{prf:proof}
Let $\alpha=(A,c,d)\in\mathcal{D}$.

(1) Let $z\in E^n$ be admissible for $\alpha$ and $T\in\mathcal{T}$. Then $Tz$ is admissible,
since $a(Tz)=T(a(z))\leq0$ for $a\in A$. As $d$ is increasing,
$\|T(c(z))\|=\|c(Tz)\|\leq d(\nu(Tz))\leq d(\nu(z))$. The supremum over $T$ gives
$\|c(z)\|\leq d(\nu(z))$. For the last statements take the inclusion map and the coordinate
projections. The bounded families form a Banach lattice as in {prf:ref}`ex-banach-lattices`.

(2) Let $x\in E^n$ be admissible. Apply {prf:ref}`prop-implication-transfer` with $F=E$
and $r=\nu(x)$, and for every $\varepsilon$ with the identity map $T$ and $z=x$. Condition (2)
there holds by {prf:ref}`lem-scaled-bound`(3).

(3) Let $Q\colon E\to E/J$ be the quotient map and $x\in(E/J)^n$ an admissible tuple. Apply
{prf:ref}`prop-implication-transfer` with $F=E/J$ and $r=\nu(x)$, and for given
$\varepsilon$ with $T=Q$ and elements $z_i\in E$ with $Qz_i=x_i$ and
$\|z_i\|\leq\|x_i\|+\varepsilon$, where $z_i=0$ if $x_i=0$. Condition (2) holds because
$\|Q(c(y))\|\leq\|c(y)\|\leq d^\flat(\nu(y))$ for admissible $y\in E^n$.
:::

De Pagter and Wickstead proved that finite-dimensional Banach lattices are projective. This
means that for a finite-dimensional Banach lattice $P$, a closed ideal $J$ of a Banach lattice
$E$, a lattice homomorphism $T\colon P\to E/J$ and $\varepsilon>0$ there is a lattice
homomorphism $T'\colon P\to E$ with $QT'=T$ and $\|T'\|\leq(1+\varepsilon)\|T\|$
(Definition 10.1 and Theorem 11.1 of {cite}`DePagterWickstead2015`). Statement (3) of
{prf:ref}`thm-convexity-permanence` also follows from this result and (2). If $T$ is the
inclusion of a finite-dimensional vector sublattice $P$ of $E/J$ and $x\in P^n$ is admissible,
then so is the tuple $z$ of the elements $(1+\varepsilon)^{-1}T'x_i$, and
$\|c(x)\|\leq(1+\varepsilon)\|c(z)\|\leq(1+\varepsilon)\,d(\nu(x))$.

(sec-convexity-successor)=
## The successor of a Banach lattice

:::{prf:lemma}
:label: lem-seminorm-completion

A seminorm $p$ on a vector lattice $V$ is a *lattice seminorm* if $|x|\leq|y|$ implies
$p(x)\leq p(y)$.

1. Let $p$ be a lattice seminorm on $V$. There are a Banach lattice $V_p$ and a lattice
   homomorphism $\eta\colon V\to V_p$ with dense range such that $\|\eta x\|=p(x)$ for all
   $x\in V$. If $T\colon V\to F$ is a lattice homomorphism into a Banach lattice and
   $\|Tx\|\leq p(x)$ for all $x\in V$, there is a unique contractive lattice homomorphism
   $T'\colon V_p\to F$ with $T=T'\eta$.
2. Let $E$ be a Banach lattice and $U\subseteq E$ a closed convex solid set that contains
   $B_E$. Then $p(x)=\inf\{t>0:x\in tU\}$ defines a lattice seminorm on $E$ with $p(x)\leq\|x\|$
   for all $x\in E$, and $U=\{x\in E:p(x)\leq1\}$.

We call $V_p$ the *completion* of $V$ for $p$. For (1) see
Theorem 4.2 of {cite}`AliprantisBurkinshaw2006`, where $p$ is a norm; (2) is contained in
Lemma 4.1 of {cite}`LupiniFreeNorm2026`.
:::

:::{prf:proof}
(1) The set $N=\{x\in V:p(x)=0\}$ is an ideal. Let $Q\colon V\to V/N$ be the quotient map. If
$|Qx|\leq|Qy|$, then $|x|\leq|y|+j$ for some $j\in N$ with $j\geq0$, so $p(x)\leq p(y)$. So
$\|Qx\|=p(x)$ is a lattice norm on the vector lattice $V/N$
({prf:ref}`prop-lattice-quotients`), and $V/N$ has a completion $V_p$ that is a Banach
lattice ({prf:ref}`thm-dual-banach-lattice`(5)). A map $T$ as in the statement vanishes on
$N$ and induces a contraction of $V/N$ into $F$, which is a lattice homomorphism and extends
uniquely to a contraction $T'$ on $V_p$. Since $|T'w|=T'|w|$ for the elements $w$ of a dense
subset and the lattice operations are continuous, $T'$ is a lattice homomorphism.

(2) The set $U$ is convex, $U=-U$ and $B_E\subseteq U$, so $p$ is a seminorm with
$p(x)\leq\|x\|$. It is a lattice seminorm because $U$ is solid. If $p(x)\leq1$, then
$(1+\varepsilon)^{-1}x\in U$ for every $\varepsilon>0$, and so $x\in U$, since $U$ is closed.
:::

:::{prf:definition} Successor
:label: def-convexity-successor

Let $\mathcal{D}$ be a convexity type and $E$ a Banach lattice. Let $G$ be the union of $B_E$
and the set of the elements

$$
 \lambda\,c(z)\qquad\text{with }\lambda\in\mathbb{R}\text{ and }|\lambda|\,d(\nu(z))\leq1,
$$

where $(A,c,d)\in\mathcal{D}$ and $z$ is a tuple in $E$ that is admissible for $(A,c,d)$. Let
$U$ be the closure of the convex hull of $\{v\in E:|v|\leq|g|\text{ for some }g\in G\}$. The
convex hull of a solid set is solid by {prf:ref}`prop-vector-lattice-rules`(6), and so is
its closure ({prf:ref}`prop-lattice-norm`(4)). So {prf:ref}`lem-seminorm-completion`(2)
gives a lattice seminorm with $U$ as its unit ball. We denote it by $p_{\mathcal{D},E}$, the
completion of $E$ for it by $Q_{\mathcal{D}}(E)$, and the canonical map by
$\eta_E\colon E\to Q_{\mathcal{D}}(E)$. The Banach lattice $Q_{\mathcal{D}}(E)$ is the
*successor* of $E$ for $\mathcal{D}$ (Section 4 of {cite}`LupiniFreeNorm2026`).
:::

If $d(\nu(z))=0$, all multiples of $c(z)$ belong to $G$, so $\eta_E(c(z))=0$. The definition
uses only tuples in $E$ and does not refer to any $\mathcal{D}$-convex Banach lattice. Closed
solid convex hulls also describe the unit ball of the free $p$-convex lattice over a Banach
space (Proposition 2.4 of {cite}`Oikhberg2024`).

:::{prf:proposition}
:label: prop-convexity-successor

Let $\mathcal{D}$ be a convexity type and $E$ a Banach lattice.

1. The map $\eta_E$ is a contractive lattice homomorphism with dense range, and
   $\|\eta_E(c(z))\|\leq d^\flat(\nu(z))$ for every $(A,c,d)\in\mathcal{D}$ and every admissible
   tuple $z$ in $E$.
2. Let $T$ be a contractive lattice homomorphism of $E$ into a Banach lattice $F$ such that
   $\|T(c(z))\|\leq d(\nu(z))$ for every $(A,c,d)\in\mathcal{D}$ and every admissible tuple $z$
   whose entries belong to a finite-dimensional vector sublattice of $E$. Then there is a unique
   contractive lattice homomorphism $T'\colon Q_{\mathcal{D}}(E)\to F$ with $T=T'\eta_E$. This
   applies to every contractive lattice homomorphism $T$ into a $\mathcal{D}$-convex Banach
   lattice.
3. The map $\eta_E$ is isometric if and only if $E$ is $\mathcal{D}$-convex, and then it is
   an isometric lattice isomorphism onto $Q_{\mathcal{D}}(E)$.
4. For every contractive lattice homomorphism $R\colon E\to F$ into a Banach lattice there is
   a unique contractive lattice homomorphism $Q_{\mathcal{D}}(R)$ of $Q_{\mathcal{D}}(E)$ into
   $Q_{\mathcal{D}}(F)$ with $Q_{\mathcal{D}}(R)\eta_E=\eta_FR$. So $Q_{\mathcal{D}}$ is a functor,
   and $Q_{\mathcal{D}}(\eta_E)=\eta_{Q_{\mathcal{D}}(E)}$.

See Lemma 4.1, Proposition 4.2 and Theorem 4.3 of {cite}`LupiniFreeNorm2026`.
:::

:::{prf:proof}
(1) Let $p=p_{\mathcal{D},E}$. If $d(\nu(z))>0$, then $d(\nu(z))^{-1}c(z)\in G$, and if
$d(\nu(z))=0$, then $\lambda\,c(z)\in G$ for all $\lambda\in\mathbb{R}$. So
$p(c(z))\leq d(\nu(z))$ in both cases, and the same holds for the tuples $tz$ with $t>0$. Now
use {prf:ref}`lem-scaled-bound`(3).

(2) Let $(A,c,d)\in\mathcal{D}$. If $z$ is admissible with entries in a finite-dimensional
vector sublattice, then so is $tz$ for $t>0$, and {prf:ref}`lem-scaled-bound`(3), applied to
the seminorm $x\mapsto\|Tx\|$, gives $\|T(c(z))\|\leq d^\flat(\nu(z))$. Now let $z\in E^n$ be
any admissible tuple. The tuple $x=Tz$ is admissible.
{prf:ref}`prop-implication-transfer` with $r=\nu(z)$, and with the same $E$, $T$ and $z$
for every $\varepsilon$, gives $\|T(c(z))\|=\|c(x)\|\leq d^\flat(\nu(z))\leq d(\nu(z))$. So the
closed convex solid set $\{v\in E:\|Tv\|\leq1\}$ contains $G$ and hence $U$. It follows that
$\|Tv\|\leq p_{\mathcal{D},E}(v)$ for all $v\in E$, and {prf:ref}`lem-seminorm-completion`(1)
gives $T'$. If $F$ is $\mathcal{D}$-convex and $z$ is admissible, then
$\|T(c(z))\|=\|c(Tz)\|\leq d(\nu(Tz))\leq d(\nu(z))$.

(3) If $E$ is $\mathcal{D}$-convex, then $G=B_E$, so $U=B_E$ and $\eta_E$ is isometric. Its
range is then complete and dense, so $\eta_E$ is onto. If $\eta_E$ is isometric, (1) shows that
$E$ is $\mathcal{D}$-convex.

(4) The map $T=\eta_FR$ satisfies the assumption of (2), since for admissible $z$ the tuple $Rz$
is admissible and $\|\eta_F(c(Rz))\|\leq d(\nu(Rz))\leq d(\nu(z))$ by (1). Because of the
uniqueness, $Q_{\mathcal{D}}$ preserves compositions and identity maps. The last equation holds
because both maps have the same composition with $\eta_E$, and the range of $\eta_E$ is dense.
:::

:::{prf:corollary} Lupini
:label: cor-finite-dimensional-generators

The seminorm $p_{\mathcal{D},E}$ does not change if in the definition of $G$ only those
admissible tuples are used whose entries belong to a finite-dimensional vector sublattice of $E$
(Theorem 4.3 of {cite}`LupiniFreeNorm2026`).
:::

:::{prf:proof}
Let $p'$ be the seminorm obtained from these tuples. Then
$p_{\mathcal{D},E}\leq p'\leq\|\cdot\|$. Let $T\colon E\to F$ be the canonical map into the
completion of $E$ for $p'$. If the entries of an admissible tuple $z$ belong to a
finite-dimensional vector sublattice, then $\|T(c(z))\|=p'(c(z))\leq d(\nu(z))$. So $T=T'\eta_E$
with a contraction $T'$ by {prf:ref}`prop-convexity-successor`(2), and
$p'(v)=\|Tv\|\leq\|\eta_Ev\|=p_{\mathcal{D},E}(v)$ for $v\in E$.
:::

(sec-iterated-successors)=
## Inductive limits and iterated successors

:::{prf:definition} Inductive limits
:label: def-lattice-limit

Let $I$ be a directed set. A *directed system* of Banach lattices over $I$ consists of
Banach lattices $E_i$ for $i\in I$ and contractive lattice homomorphisms
$u_{ji}\colon E_i\to E_j$ for $i\leq j$ such that $u_{ii}$ is the identity and
$u_{kj}u_{ji}=u_{ki}$ for $i\leq j\leq k$. Its *inductive limit* is a Banach lattice $E$
with contractive lattice homomorphisms $u_i\colon E_i\to E$ such that $u_ju_{ji}=u_i$ for
$i\leq j$, and with the following property. If $T_i\colon E_i\to F$ are contractive lattice
homomorphisms into a Banach lattice with $T_ju_{ji}=T_i$ for $i\leq j$, then there is a unique
contractive lattice homomorphism $T\colon E\to F$ with $Tu_i=T_i$ for all $i\in I$. So it is the
colimit of the system, in the sense of {prf:ref}`def-limit`, in the category of Banach
lattices and contractive lattice homomorphisms.

A sequence of contractive lattice homomorphisms $E_0\to E_1\to E_2\to\cdots$ gives a directed
system over $\{0,1,2,\dots\}$ with their compositions as the maps $u_{lk}$.
:::

:::{prf:lemma}
:label: lem-lattice-limit

Every directed system $(E_i,u_{ji})$ of Banach lattices has an inductive limit $(E,u_i)$, which
is unique up to isometric lattice isomorphism. The union of the sets $u_i(E_i)$ is dense in $E$,
and

$$
 \|u_iv\|=\inf_{j\geq i}\|u_{ji}v\|\qquad(i\in I,\ v\in E_i).
$$

See Theorem 4.5 and footnote 4 in Section 4.2 of {cite}`DingDeJeu2023`.
:::

:::{prf:proof}
Let $V$ be the direct limit of the vector spaces $E_i$. Its elements are the classes $[v]$ of
the elements $v$ of the disjoint union of the $E_i$, where $v\in E_i$ and $w\in E_j$ are
equivalent if $u_{ki}v=u_{kj}w$ for some $k\geq i,j$. Since finitely many classes have
representatives in a common $E_k$ and the maps $u_{ji}$ are lattice homomorphisms, $V$ is a
vector lattice with $[v]\vee[w]=[v\vee w]$ for $v,w\in E_k$, and the maps $E_i\to V$ are lattice
homomorphisms. For $v\in E_i$ let $p([v])=\inf_{j\geq i}\|u_{ji}v\|$, the limit of a decreasing
net. This does not depend on the representative, and $p$ is a lattice seminorm on $V$. Let $E$
be the completion of $V$ for $p$ ({prf:ref}`lem-seminorm-completion`(1)) and $u_i$ the
canonical map of $E_i$ into $E$. Then the formula for the norm holds, and the union of the sets
$u_i(E_i)$ is the image of $V$. Maps $T_i$ as in {prf:ref}`def-lattice-limit` define a
lattice homomorphism $T_0\colon V\to F$, and $\|T_0[v]\|=\|T_ju_{ji}v\|\leq\|u_{ji}v\|$ for
$v\in E_i$ and $j\geq i$, so $\|T_0[v]\|\leq p([v])$. {prf:ref}`lem-seminorm-completion`(1)
gives $T$. The inductive limit is unique because two inductive limits have contractive lattice
homomorphisms to each other that are inverse to each other.
:::

:::{prf:proposition}
:label: prop-limits-convexity

Let $(E,u_i)$ be the inductive limit of a directed system of Banach lattices over $I$, let
$J\colon E\to F$ be a contractive lattice homomorphism into a Banach lattice, let
$\alpha=(A,c,d)$ be a convexity implication, and let $i_0\in I$. Suppose that
$\|Ju_i(c(y))\|\leq d^\flat(\nu(y))$ for all $i\geq i_0$ and every tuple $y$ in $E_i$ that is
admissible for $\alpha$. Then $\|J(c(x))\|\leq d^\flat(\nu(x))$ for every tuple $x$ in $E$ that
is admissible for $\alpha$. In particular, the inductive limit of a directed system of
$\mathcal{D}$-convex Banach lattices is $\mathcal{D}$-convex, for every convexity type
$\mathcal{D}$. For sequences see the proof of Theorem 5.1 of {cite}`LupiniFreeNorm2026`.
:::

:::{prf:proof}
Let $x\in E^n$ be admissible, let $r=\nu(x)$ and $\varepsilon>0$. By
{prf:ref}`lem-lattice-limit` there are $i\geq i_0$ and $v\in E_i^n$ with
$\|u_iv_l-x_l\|<\varepsilon/2$ for all $l$, where $v_l=0$ if $x_l=0$. The formula for the norm
gives $j\geq i$ such that $\|u_{ji}v_l\|\leq\|u_iv_l\|+\varepsilon/2\leq r_l+\varepsilon$ for
all $l$. The tuple of the elements $z_l=u_{ji}v_l$ of $E_j$ and the contractive lattice
homomorphism $Ju_j\colon E_j\to F$ satisfy $\|Ju_jz_l-Jx_l\|<\varepsilon$. So
{prf:ref}`prop-implication-transfer` applies to the admissible tuple $Jx$ in $F$, and
$\|J(c(x))\|=\|c(Jx)\|\leq d^\flat(r)$. For the last statement take the identity map for $J$.
:::

:::{prf:theorem} Lupini
:label: thm-countable-reflection

Let $\mathcal{D}$ be a convexity type and $E_0$ a Banach lattice. Let
$E_{k+1}=Q_{\mathcal{D}}(E_k)$ for $k\geq0$, and let $E_\omega$ be the inductive limit of the
sequence $E_0\to E_1\to E_2\to\cdots$ of the canonical maps $\eta_{E_k}$. Let
$q_k\colon E_0\to E_k$ be the composition of the first $k$ of these maps, and
$q_\omega\colon E_0\to E_\omega$ the canonical map.

1. The Banach lattice $E_\omega$ is $\mathcal{D}$-convex, and $q_\omega$ has dense range.
2. For every contractive lattice homomorphism $T$ of $E_0$ into a $\mathcal{D}$-convex Banach
   lattice $F$ there is a unique contractive lattice homomorphism $T'\colon E_\omega\to F$ with
   $T=T'q_\omega$.
3. $\|q_\omega v\|=\inf_{k\geq0}\|q_kv\|$ for every $v\in E_0$.

See Theorem 5.2 of {cite}`LupiniFreeNorm2026`.
:::

:::{prf:proof}
(3) is part of {prf:ref}`lem-lattice-limit`. Let $u_k\colon E_k\to E_\omega$ be the canonical
maps.

(1) Let $(A,c,d)\in\mathcal{D}$ and let $y$ be an admissible tuple in $E_k$. Since
$u_k=u_{k+1}\eta_{E_k}$, {prf:ref}`prop-convexity-successor`(1) gives
$\|u_k(c(y))\|\leq\|\eta_{E_k}(c(y))\|\leq d^\flat(\nu(y))$. By
{prf:ref}`prop-limits-convexity`, with the identity map for $J$, $E_\omega$ is
$\mathcal{D}$-convex. The maps $\eta_{E_k}$ have dense range, hence so do the maps $q_k$. So the
closure of $q_\omega(E_0)=u_k(q_k(E_0))$ contains $u_k(E_k)$ for every $k$, and $q_\omega$ has
dense range.

(2) Let $T_0=T$. By {prf:ref}`prop-convexity-successor`(2) there are contractive lattice
homomorphisms $T_k\colon E_k\to F$ with $T_{k+1}\eta_{E_k}=T_k$ for all $k$. They define $T'$ on
$E_\omega$. It is unique because $q_\omega$ has dense range.
:::

So $E_\omega$ is the completion of $E_0$ for the lattice seminorm $\inf_kp_k$, where
$p_k(v)=\|q_kv\|$. No further steps are needed after the inductive limit of the first sequence.
Kelly proved a general principle of this kind for a functor $S$ of a cocomplete category into
itself with natural maps $\sigma_A\colon A\to SA$ such that $S(\sigma_A)=\sigma_{SA}$. If $S$
preserves the colimits of sequences, then the colimit of the sequence $A\to SA\to S^2A\to\cdots$
has the universal property in {prf:ref}`thm-countable-reflection`(2) with respect to the
objects $B$ for which $\sigma_B$ is an isomorphism (Propositions 5.2 and 5.3,
Remark 6.3 of {cite}`Kelly1980`). Here only colimits of sequences are needed, and they exist for Banach
lattices by {prf:ref}`lem-lattice-limit`. The functor $Q_{\mathcal{D}}$ with the maps $\eta_E$
has the two properties of $S$ by {prf:ref}`prop-convexity-successor`(4) and the next
theorem.

:::{prf:theorem}
:label: thm-successor-limits

Let $\mathcal{D}$ be a convexity type and $(E,u_i)$ the inductive limit of a directed system
$(E_i,u_{ji})$ of Banach lattices. Then $Q_{\mathcal{D}}(E)$ with the maps
$Q_{\mathcal{D}}(u_i)$ is the inductive limit of the directed system
$(Q_{\mathcal{D}}(E_i),Q_{\mathcal{D}}(u_{ji}))$. For sequences this is
Theorem 5.1 of {cite}`LupiniFreeNorm2026`.
:::

:::{prf:proof}
Let $(L,w_i)$ be the inductive limit of the second system. Write $Q$ for $Q_{\mathcal{D}}$ and
$\eta_i$ for $\eta_{E_i}$. For $i\leq j$ we have $w_j\eta_ju_{ji}=w_jQ(u_{ji})\eta_i=w_i\eta_i$.
So there is a contractive lattice homomorphism $J\colon E\to L$ with $Ju_i=w_i\eta_i$ for all
$i$. Let $(A,c,d)\in\mathcal{D}$. If $y$ is an admissible tuple in $E_i$, then
{prf:ref}`prop-convexity-successor`(1) gives

$$
 \|Ju_i(c(y))\|\leq\|\eta_i(c(y))\|\leq d^\flat(\nu(y)).
$$

By {prf:ref}`prop-limits-convexity`, $\|J(c(x))\|\leq d^\flat(\nu(x))\leq d(\nu(x))$ for
every admissible tuple $x$ in $E$. So $J=J'\eta_E$ for a contractive lattice homomorphism
$J'\colon Q(E)\to L$ by {prf:ref}`prop-convexity-successor`(2). Conversely the maps
$Q(u_i)$ define a contractive lattice homomorphism $K\colon L\to Q(E)$ with $Kw_i=Q(u_i)$.

We have $KJ'\eta_Eu_i=KJu_i=Kw_i\eta_i=Q(u_i)\eta_i=\eta_Eu_i$ for all $i$. The union of the
ranges of the maps $u_i$ is dense, and so is the range of $\eta_E$. So $KJ'$ is the identity.
Similarly $J'Kw_i\eta_i=J'Q(u_i)\eta_i=J'\eta_Eu_i=Ju_i=w_i\eta_i$, so $J'K$ is the identity.
Therefore $K$ is an isometric lattice isomorphism with $Kw_i=Q(u_i)$.
:::

(sec-free-lattices)=
## Free lattices and their norms

:::{prf:definition} Free Banach lattices
:label: def-free-banach-lattice

A *pre-ordered Banach space* $(X,C)$ is a real Banach space $X$ with a *wedge* $C$,
that is, a nonempty set $C\subseteq X$ with $C+C\subseteq C$ and $\lambda C\subseteq C$ for
$\lambda\geq0$. The wedge need not be closed, and $C\cap(-C)$ can contain nonzero elements
(compare {prf:ref}`def-ordered-banach-space`). A linear map $T$ of $X$ into a Banach
lattice $F$ is *positive* if $T(C)\subseteq F_+$. Let $P(X,C)$ be the set of the $f\in X^*$
with $\|f\|\leq1$ and $f(x)\geq0$ for all $x\in C$.

Let $\mathcal{D}$ be a convexity type. A *free $\mathcal{D}$-convex Banach lattice* over
$(X,C)$ is a $\mathcal{D}$-convex Banach lattice $\mathrm{FBL}_{\mathcal{D}}(X,C)$ with a
positive contraction $j\colon X\to\mathrm{FBL}_{\mathcal{D}}(X,C)$ such that for every positive
contraction $T$ of $X$ into a $\mathcal{D}$-convex Banach lattice $F$ there is a unique
contractive lattice homomorphism $\widehat{T}\colon\mathrm{FBL}_{\mathcal{D}}(X,C)\to F$ with
$\widehat{T}j=T$ (Definition 5.1 of {cite}`DeJeuJiang2026`). We write $j_{\mathcal{D},X}$ for $j$ if
necessary.

For the types $\mathcal{D}_p$ of {prf:ref}`ex-convexity-types` we write
$\mathrm{FBL}^{(p)}(X,C)$, the *free $p$-convex Banach lattice* with constant $1$. The
*free Banach lattice* $\mathrm{FBL}(X,C)=\mathrm{FBL}^{(1)}(X,C)$ is the one for the class
of all Banach lattices, and $\mathrm{FBL}^{(p)}[X]=\mathrm{FBL}^{(p)}(X,\{0\})$.
:::

Two free $\mathcal{D}$-convex Banach lattices over $(X,C)$ have contractive lattice
homomorphisms to each other that are compatible with the maps of $X$ and therefore inverse to
each other. So the free lattice is unique up to isometric lattice isomorphism. A bounded linear
map is positive for $C$ if and only if it is positive for the closure of $C$. Hence $C$ can be
replaced by its closure (Remark 5.2 of {cite}`DeJeuJiang2026`).

:::{prf:lemma}
:label: lem-norming-lp-homomorphism

Let $1\leq p\leq\infty$, let $F$ be a Banach lattice that is $p$-convex with constant $1$, and
$u\in F$. If $p<\infty$, there are a finite measure $\mu$ and a contractive lattice homomorphism
$R\colon F\to L^p(\mu)$ with $\|Ru\|=\|u\|$. If $p=\infty$, there is a contractive lattice
homomorphism $R\colon F\to\mathbb{R}$ with $|Ru|=\|u\|$. See Propositions 3.1 and 3.3 and
the proof of Theorem 3.2 of {cite}`DeJeuJiang2026`; for $1<p<\infty$ see also the proof of
Theorem 6.1 of {cite}`JardonSanchezEtAl2022`.
:::

:::{prf:proof}
For $1<p<\infty$ the cited proofs use the factorisation theorem of Maurey and Nikishin. The
following argument is direct. If $u=0$, take $R=0$. Let $u\neq0$ and $e=|u|$. Identify $F_e$
with a space $C(K)$ such that $e$ corresponds to $1$ ({prf:ref}`prop-principal-ideals`
and {prf:ref}`thm-kakutani-am`). For $y,y'\in F_+$ and $n\in\mathbb{N}$,
{prf:ref}`prop-vector-lattice-rules`(4) gives

$$
 (y+y')\wedge ne\leq y\wedge ne+y'\wedge ne\leq(y+y')\wedge2ne .
$$

So the function $R_0y=\sup_n(y\wedge ne)\colon K\to[0,\infty]$ satisfies $R_0(y+y')=R_0y+R_0y'$.
Moreover $R_0y\wedge R_0y'=0$ if $y\wedge y'=0$, and $R_0e=1$.

Let $p<\infty$. For $w\in C(K)$ the function $(w^+)^{1/p}$ belongs to $C(K)=F_e$, and we put
$g(w)=\|(w^+)^{1/p}\|^p$, with the norm of $F$. For $w,w'\in C(K)$ let $a=(w^+)^{1/p}$ and
$b=(w'^+)^{1/p}$. Then $(w+w')^+\leq a^p+b^p$, and $p$-convexity gives
$g(w+w')\leq\|(a^p+b^p)^{1/p}\|^p\leq g(w)+g(w')$. So $g$ is sublinear. By
{prf:ref}`thm-hahn-banach-sublinear` there is a linear functional $\mu$ on $C(K)$ with
$\mu\leq g$ and $\mu(1)=g(1)=\|u\|^p$. If $w\leq0$, then $\mu(w)\leq g(w)=0$. So $\mu$ is
positive, and it is given by a regular Borel measure on $K$
({prf:ref}`thm-riesz-representation`). For $y\in F_+$ the monotone convergence theorem gives

$$
 \int_K(R_0y)^p\,d\mu=\lim_n\int_K(y\wedge ne)^p\,d\mu\leq\sup_ng((y\wedge ne)^p)
 =\sup_n\|y\wedge ne\|^p\leq\|y\|^p .
$$

By {prf:ref}`lem-additive-extension`, $R_0$ extends to a positive linear map
$R\colon F\to L^p(\mu)$, which is a lattice homomorphism by
{prf:ref}`prop-lattice-homomorphisms`. Since $\|Ry\|=\|R|y|\,\|\leq\|y\|$, it is
contractive, and $\|Ru\|^p=\|Re\|^p=\mu(K)=\|u\|^p$.

Let $p=\infty$. Then $F$ is an AM-space ({prf:ref}`ex-convexity-types`), and we can suppose
that $\|u\|=1$. We claim that there is $t\in K$ with $y(t)\leq\|y\|$ for all $y\in F_e$ with
$y\geq0$. Otherwise for every $t\in K$ there is $y_t\in F_e$ with $y_t\geq0$, $\|y_t\|<1$ and
$y_t(t)>1$. By compactness $1\leq y_{t_1}\vee\dots\vee y_{t_k}$ for suitable points, and so
$\|u\|\leq\max_i\|y_{t_i}\|<1$, a contradiction. For such a point $t$ and $y\in F_+$ we have
$(R_0y)(t)=\sup_n(y\wedge ne)(t)\leq\|y\|$. As before, $y\mapsto(R_0y)(t)$ extends to a
contractive lattice homomorphism $R\colon F\to\mathbb{R}$, and $|Ru|=Re=1$.
:::

:::{prf:theorem} Avilés–Rodríguez–Tradacete; Jardón-Sánchez et al.; de Jeu–Jiang
:label: thm-free-p-convex

Let $(X,C)$ be a pre-ordered Banach space and $1\leq p\leq\infty$. For a function
$v\colon P(X,C)\to\mathbb{R}$ let

$$
 \|v\|_{(p)}=\sup\Bigl(\sum_{l=1}^N|v(f_l)|^p\Bigr)^{1/p},
$$

where the supremum is over all finite sequences $f_1,\dots,f_N$ in $P(X,C)$ with
$(\sum_l|f_l(x)|^p)^{1/p}\leq\|x\|$ for all $x\in X$. For $p=\infty$ these expressions are
maxima. The functions $v$ with $\|v\|_{(p)}<\infty$ form a Banach lattice $\Lambda$ for the
pointwise order. For $x\in X$ let $\delta_x(f)=f(x)$. The closed vector sublattice of $\Lambda$
generated by the functions $\delta_x$, with the map $j(x)=\delta_x$, is the free $p$-convex
Banach lattice $\mathrm{FBL}^{(p)}(X,C)$. Its elements $h(jx)$, where $m\in\mathbb{N}$,
$h\in H_m$ and $x\in X^m$, form a dense vector sublattice.

See Theorems 6.3 and 6.9 of {cite}`DeJeuJiang2026`. For $C=\{0\}$ the theorem is due to Avilés,
Rodríguez and Tradacete if $p=1$ (Theorem 2.5 of {cite}`AvilesRodriguezTradacete2018`), and to
Jardón-Sánchez, Laustsen, Taylor, Tradacete and Troitsky if $p>1$ (Theorems 5.3
and 6.1 of {cite}`JardonSanchezEtAl2022`).
:::

:::{prf:proof}
Let $P=P(X,C)$ and $\|\cdot\|=\|\cdot\|_{(p)}$. A single $f\in P$ is allowed in the supremum, so
$|v(f)|\leq\|v\|$. A Cauchy sequence for $\|\cdot\|$ therefore converges uniformly on $P$, and
the definition of the norm by finite sums shows that it converges for $\|\cdot\|$. So $\Lambda$
is a Banach lattice. If $v_1,\dots,v_k\in\Lambda$ and $f_1,\dots,f_N$ are as in the supremum,
then for $p<\infty$

$$
 \sum_l\sum_i|v_i(f_l)|^p\leq\sum_i\|v_i\|^p,
$$

so $\Lambda$ is $p$-convex with constant $1$; for $p=\infty$ this is clear. We have
$\|\delta_x\|\leq\|x\|$ for $x\in X$, and $\delta_x\geq0$ for $x\in C$. So $j$ is a positive
contraction of $X$ into the closed vector sublattice $E$ of $\Lambda$ generated by the functions
$\delta_x$, and $E$ is $p$-convex with constant $1$ by
{prf:ref}`thm-convexity-permanence`(1). Let $V$ be the set of the elements $h(jx)$ of $E$,
where $m\in\mathbb{N}$, $h\in H_m$ and $x=(x_1,\dots,x_m)\in X^m$. By
{prf:ref}`thm-homogeneous-calculus`(2), applied to the inclusion of $E$ in $\Lambda$ and to
the evaluations $\Lambda\to\mathbb{R}$, they are the functions $f\mapsto h(f(x_1),\dots,f(x_m))$
on $P$. By {prf:ref}`thm-homogeneous-calculus`(3), $V$ is a vector sublattice. It contains
the functions $\delta_x$, so it is dense in $E$.

Let $T\colon X\to F$ be a positive contraction into a Banach lattice that is $p$-convex with
constant $1$. *We claim that*

$$
 \|h(Tx)\|\leq\|h(jx)\|\qquad(m\in\mathbb{N},\ h\in H_m,\ x\in X^m).
$$

The theorem follows. Let $h\in H_m$, $g\in H_k$, $x\in X^m$ and $y\in X^k$. Applied to the
function $h(\xi)-g(\eta)$ in $H_{m+k}$, the claim shows that $h(jx)=g(jy)$ implies
$h(Tx)=g(Ty)$. So there is a well-defined map $\widehat{T}\colon V\to F$ with
$\widehat{T}(h(jx))=h(Tx)$, and it is a contractive lattice homomorphism by
{prf:ref}`thm-homogeneous-calculus`(3). It extends to $E$, and it is the only contractive
lattice homomorphism with $\widehat{T}\delta_x=Tx$ for all $x$ by
{prf:ref}`thm-homogeneous-calculus`(2).

To prove the claim let $u=h(Tx)$ and let $R$ be as in {prf:ref}`lem-norming-lp-homomorphism`.
If $p=\infty$, then $f=RT$ belongs to $P$, and
$\|u\|=|Ru|=|h(f(x_1),\dots,f(x_m))|\leq\|h(jx)\|$. Let $p<\infty$ and
$S=RT\colon X\to L^p(\mu)$. For a finite set $\mathcal{B}$ of disjoint measurable sets of
positive measure let

$$
 A_{\mathcal{B}}w=\sum_{B\in\mathcal{B}}\Bigl(\frac{1}{\mu(B)}\int_Bw\,d\mu\Bigr)1_B\qquad(w\in L^p(\mu)).
$$

By Hölder's inequality $A_{\mathcal{B}}$ is a positive contraction. The functionals
$f_B(y)=\mu(B)^{1/p-1}\int_BSy\,d\mu$ on $X$ take nonnegative values on $C$, and
$\sum_B|f_B(y)|^p=\|A_{\mathcal{B}}Sy\|^p\leq\|y\|^p$ for $y\in X$. So they belong to $P$, and
they are a sequence as in the definition of the norm. On the set $B$ the function
$A_{\mathcal{B}}Sx_i$ is equal to $\mu(B)^{-1/p}f_B(x_i)$, hence

$$
 \|h(A_{\mathcal{B}}Sx)\|^p=\sum_{B\in\mathcal{B}}|h(f_B(x_1),\dots,f_B(x_m))|^p\leq\|h(jx)\|^p .
$$

The simple functions are dense in $L^p(\mu)$ by the dominated convergence theorem, and
$A_{\mathcal{B}}s=s$ for a linear combination $s$ of the functions $1_B$ with $B\in\mathcal{B}$.
So for a suitable $\mathcal{B}$ the functions $A_{\mathcal{B}}Sx_i$ are as close as we want to
the functions $Sx_i$. Since the calculus is continuous and $h(Sx)=Ru$, the claim follows.
:::

:::{prf:theorem} Lupini
:label: thm-free-norm

Let $(X,C)$ be a pre-ordered Banach space and $\mathcal{D}$ a convexity type. Let
$E_0=\mathrm{FBL}(X,C)$ with the canonical map $j_0\colon X\to E_0$, and let $E_k$, $q_k$,
$E_\omega$ and $q_\omega$ be as in {prf:ref}`thm-countable-reflection`. For $v\in E_0$ let
$p_k(v)=\|q_kv\|$. Then $E_\omega$ with the map $j=q_\omega j_0$ is the free
$\mathcal{D}$-convex Banach lattice $\mathrm{FBL}_{\mathcal{D}}(X,C)$. For $m\in\mathbb{N}$,
$h\in H_m$ and $x\in X^m$,

$$
 \|h(jx)\|=\inf_{k\geq0}p_k(h(j_0x))=\max_T\|h(Tx)\|,
$$

where $T$ runs over the positive contractions of $X$ into $\mathcal{D}$-convex Banach lattices.
The formula with the infimum is Theorem 6.1 of {cite}`LupiniFreeNorm2026`. If $\mathbb{R}$ is
$\mathcal{D}$-convex, the existence of the free lattice and the formula with the maximum are due
to de Jeu and Jiang (Proposition 5.6 and Lemma 5.3 of {cite}`DeJeuJiang2026`).
:::

:::{prf:proof}
By {prf:ref}`thm-countable-reflection`(1), $E_\omega$ is $\mathcal{D}$-convex. A positive
contraction $T$ of $X$ into a $\mathcal{D}$-convex Banach lattice extends uniquely to a
contractive lattice homomorphism on $E_0$, and this one factors uniquely through $q_\omega$ by
{prf:ref}`thm-countable-reflection`(2). This proves the first statement. Lattice
homomorphisms commute with the calculus. So the first formula follows from
{prf:ref}`thm-countable-reflection`(3), and $\|h(Tx)\|=\|\widehat{T}(h(jx))\|\leq\|h(jx)\|$,
with equality for $T=j$.
:::

For $C=\{0\}$ and the inequalities considered there, the existence of the free lattice is
Theorem 3.3 of {cite}`JardonSanchezEtAl2022`. For a class $\mathcal{C}$ of Banach lattices one can
define a free lattice over $X$ by the supremum of the numbers $\|h(Tx)\|$ for the contractions
$T$ of $X$ into elements of $\mathcal{C}$ (Section 2.2 of {cite}`GarciaSanchezEtAl2025`). The formula
with the infimum needs no Banach lattices other than the $E_k$, and the norm of $E_0$ is given
by {prf:ref}`thm-free-p-convex`. By {prf:ref}`cor-finite-dimensional-generators`, each
step uses only tuples in finite-dimensional vector sublattices.

If $\mathbb{R}$ is not $\mathcal{D}$-convex, then $\mathrm{FBL}_{\mathcal{D}}(X,C)=\{0\}$ by
{prf:ref}`ex-convexity-types`. The other case is the subject of the next proposition.

:::{prf:proposition}
:label: prop-free-canonical-map

Let $(X,C)$ be a pre-ordered Banach space, $\mathcal{D}$ a convexity type such that $\mathbb{R}$
is $\mathcal{D}$-convex, and $j\colon X\to\mathrm{FBL}_{\mathcal{D}}(X,C)$ the canonical map.

1. $\|jx\|\geq\sup\{|f(x)|:f\in P(X,C)\}$ for $x\in X$, with equality if $x\in C$.
2. If $C=\{0\}$, then $j$ is isometric.
3. If $X$ is a Banach lattice and $C=X_+$, then $\frac12\|x\|\leq\|jx\|\leq\|x\|$ for
   $x\in X$. If moreover $X$ is $\mathcal{D}$-convex, then $j$ is isometric.

These are Lemma 5.12, Corollary 5.11 and parts of Theorem 5.13 in {cite}`DeJeuJiang2026`.
:::

:::{prf:proof}
(1) An element $f$ of $P(X,C)$ is a positive contraction of $X$ into $\mathbb{R}$, so
$|f(x)|=|\widehat{f}(jx)|\leq\|jx\|$. If $x\in C$, then $jx\geq0$ and there is a positive
functional $\varphi$ with $\|\varphi\|\leq1$ and $\varphi(jx)=\|jx\|$
({prf:ref}`thm-dual-banach-lattice`(4)). Then $\varphi j\in P(X,C)$.

(2) If $C=\{0\}$, then $P(X,C)=B_{X^*}$, and (1) gives $\|jx\|\geq\|x\|$.

(3) Let $f\in X^*$ with $\|f\|\leq1$ and $f(x)=\|x\|$. Then $f^+$ and $f^-$ belong to
$P(X,X_+)$, and one of the numbers $|f^+(x)|$ and $|f^-(x)|$ is at least $\frac12\|x\|$. If $X$
is $\mathcal{D}$-convex, the identity map $T$ of $X$ is a positive contraction into a
$\mathcal{D}$-convex Banach lattice, and $\|x\|=\|\widehat{T}jx\|\leq\|jx\|$.
:::

In general $j$ is not isometric ({prf:ref}`ex-one-dimensional-inputs`). De Jeu and Jiang
remark that it seems to be a nontrivial open question to give a convenient general criterion for
$j$ to be isometric if $C\neq\{0\}$ (remark after Corollary 5.11 of {cite}`DeJeuJiang2026`).
{prf:ref}`thm-free-norm` gives the following criterion in terms of the seminorms $p_k$. It
does not answer the question, because it is not a condition on the norm and the wedge of $X$
alone. For $p$-convexity with constant $1$ and $1<p<\infty$,
{prf:ref}`thm-exact-dual-criterion` gives a condition on the dual space of $X$ and the wedge.

:::{prf:corollary} Lupini
:label: cor-free-isometry

In the situation of {prf:ref}`thm-free-norm` let $X_0$ be a dense subset of $X$. The map $j$
is isometric if and only if $p_k(j_0x)=\|x\|$ for all $k\geq0$ and all $x\in X_0$
(Corollary 6.2 of {cite}`LupiniFreeNorm2026`).
:::

:::{prf:proof}
The numbers $p_k(j_0x)$ are at most $\|x\|$ and have the infimum $\|jx\|$. So the condition
means that $\|jx\|=\|x\|$ for all $x\in X_0$, and then this holds for all $x\in X$ by
continuity.
:::

:::{prf:example} Infinitely many steps
:label: ex-infinitely-many-steps

Let $\mathcal{D}$ consist of the single implication $(\{a\},c,d)$ in two variables with
$a(\xi)=|\xi_1|\wedge|\xi_2|$, $c(\xi)=|\xi_1|+|\xi_2|$ and $d(r)=\max\{r_1,r_2\}$. So $E$ is
$\mathcal{D}$-convex if and only if $\||z_1|+|z_2|\|\leq\max\{\|z_1\|,\|z_2\|\}$ for all
disjoint $z_1,z_2\in E$. Since $|z_1|+|z_2|=|z_1|\vee|z_2|$ for disjoint elements, these are the
AM-spaces by the remark after {prf:ref}`def-am-space`. Let $X=\ell^1$ with the wedge
$C=\ell^1_+$ of the nonnegative sequences, and let $E_0$, $j_0$, $q_k$ and $p_k$ be as in
{prf:ref}`thm-free-norm`.

The identity map of $\ell^1$ extends to a contractive lattice homomorphism
$R\colon E_0\to\ell^1$ with $Rj_0=\mathrm{id}$. Let $F_k$ be $\ell^1$ with the norm
$2^{-k}\|\cdot\|_1$. *There are contractive lattice homomorphisms $\psi_k\colon E_k\to F_k$
with $\psi_kq_k=R$.* Let $\psi_0=R$. If $\psi_k$ is constructed and $z_1,z_2\in E_k$ are
disjoint, then

$$
 \|\psi_k(|z_1|+|z_2|)\|_{F_{k+1}}\leq\tfrac12\bigl(\|\psi_kz_1\|_{F_k}+\|\psi_kz_2\|_{F_k}\bigr)
 \leq\max\{\|z_1\|,\|z_2\|\}.
$$

So {prf:ref}`prop-convexity-successor`(2), applied to $\psi_k$ as a map into $F_{k+1}$,
gives $\psi_{k+1}$. Hence $p_k(v)\geq2^{-k}\|Rv\|_1$ for $v\in E_0$.

For the unit vectors $e_i$ let $v_N=j_0e_1\vee\dots\vee j_0e_N$. Then $Rv_N=e_1+\dots+e_N$ and
$p_k(v_N)\geq2^{-k}N$. But the infimum over $k$ is
$\|je_1\vee\dots\vee je_N\|=\max_i\|je_i\|=1$. Indeed the free lattice is an AM-space, and
$\|je_i\|=1$ by {prf:ref}`prop-free-canonical-map`(1), because the coordinate functionals
belong to $P(X,C)$. So for every $k$ the quotients of $p_k(v)$ and $\inf_lp_l(v)$ are unbounded,
and no finite number of steps gives the norm of the free lattice.

The number of steps depends on the implications and not only on the class that they define. The
AM-spaces are also the $\mathcal{D}_\infty$-convex Banach lattices, and for $\mathcal{D}_\infty$
one step is enough. To see this let $E$ be a Banach lattice, and let $W$ be the set of the
$v\in E$ with $|v|\leq w_1\vee\dots\vee w_n$ for some $n$ and some positive $w_i\in B_E$. This
is the set of the $v$ with $|v|\leq|g|$ for some $g$ in the set $G$ of
{prf:ref}`def-convexity-successor`. It is solid, and $x\vee y\in W$ for positive
$x,y\in W$. It is convex, because for positive $w_i,w'_j\in B_E$ and $0\leq t\leq1$

$$
 t\bigvee_iw_i+(1-t)\bigvee_jw'_j=\bigvee_{i,j}\bigl(tw_i+(1-t)w'_j\bigr).
$$

So $U$ is the closure of $W$, and $x\vee y\in U$ for positive $x,y\in U$, since $x$ and $y$ are
limits of positive elements of the solid set $W$ and the lattice operations are continuous. So
the seminorm $p=p_{\mathcal{D}_\infty,E}$ satisfies $p(x\vee y)\leq\max\{p(x),p(y)\}$ for
positive $x,y\in E$. Hence $Q_{\mathcal{D}_\infty}(E)$ is an AM-space, and the next maps in the
sequence of {prf:ref}`thm-countable-reflection` are isometric isomorphisms by
{prf:ref}`prop-convexity-successor`(3).

The first part is Example 6.3 of {cite}`LupiniFreeNorm2026`, where also $p_1(v_N)=1$ is shown for
$\mathcal{D}_\infty$. The preprint leaves open whether infinitely many steps can be necessary
for the norm of an element $jx$ with $x\in X$.
:::

(sec-local-free-norm)=
## Finite-dimensional subspaces and finitely many implications

:::{prf:definition} Canonical maps between free lattices
:label: def-canonical-free-maps

Let $(X,C)$ be a pre-ordered Banach space and $\mathcal{D}$ a convexity type. Let
$F\subseteq F'$ be closed subspaces of $X$, with the wedges $C\cap F$ and $C\cap F'$, and let
$\Sigma\subseteq\Sigma'\subseteq\mathcal{D}$. The map $x\mapsto j_{\Sigma',F'}x$ of $F$ into
$\mathrm{FBL}_{\Sigma'}(F',C\cap F')$ is a positive contraction into a $\Sigma$-convex Banach
lattice. The contractive lattice homomorphism

$$
 \mathrm{FBL}_\Sigma(F,C\cap F)\to\mathrm{FBL}_{\Sigma'}(F',C\cap F')
$$

that maps $j_{\Sigma,F}x$ to $j_{\Sigma',F'}x$ for $x\in F$ is the *canonical map*. By
uniqueness, compositions of canonical maps are canonical maps. So the lattices
$\mathrm{FBL}_\Sigma(F,C\cap F)$ for the finite-dimensional subspaces $F$ of $X$ and the finite
sets $\Sigma\subseteq\mathcal{D}$ form a directed system over the set of the pairs $(F,\Sigma)$,
ordered by inclusion in both coordinates.
:::

:::{prf:theorem} Lupini
:label: thm-local-free-norm

Let $(X,C)$ be a pre-ordered Banach space and $\mathcal{D}$ a convexity type. Then
$\mathrm{FBL}_{\mathcal{D}}(X,C)$ with the canonical maps is the inductive limit of the directed
system of the lattices $\mathrm{FBL}_\Sigma(F,C\cap F)$ in
{prf:ref}`def-canonical-free-maps`, where $F$ runs over the finite-dimensional subspaces
of $X$ and $\Sigma$ over the finite subsets of $\mathcal{D}$. So for $m\in\mathbb{N}$,
$h\in H_m$ and $x\in X^m$

$$
 \|h(j_{\mathcal{D},X}x)\|
 =\inf_{F,\Sigma}\|h(j_{\Sigma,F}x)\|
 =\inf_{F,\Sigma,k}p_{\Sigma,F,k}(h(j_{0,F}x)),
$$

where only the subspaces $F$ with $x\in F^m$ are used, $k$ runs over the integers $k\geq0$, and
$j_{0,F}$ and $p_{\Sigma,F,k}$ are the map $j_0$ and the seminorm $p_k$ of
{prf:ref}`thm-free-norm` for $(F,C\cap F)$ and $\Sigma$. The first norm is also the infimum
over $F$ of the norms of $h(j_{\mathcal{D},F}x)$ and the infimum over $\Sigma$ of the norms of
$h(j_{\Sigma,X}x)$. See Theorem 7.1 of {cite}`LupiniFreeNorm2026`.
:::

:::{prf:proof}
Let $L$ be the inductive limit and $u_{F,\Sigma}\colon\mathrm{FBL}_\Sigma(F,C\cap F)\to L$ the
maps that belong to it. For $x\in X$ let $jx=u_{F,\Sigma}(j_{\Sigma,F}x)$ for any pair
$(F,\Sigma)$ with $x\in F$. This does not depend on the pair, since the canonical map of
$\mathrm{FBL}_\Sigma(F,C\cap F)$ into $\mathrm{FBL}_{\Sigma'}(F',C\cap F')$ maps $j_{\Sigma,F}x$
to $j_{\Sigma',F'}x$. So $j\colon X\to L$ is a positive contraction.

*$L$ is $\mathcal{D}$-convex.* Let $\alpha=(A,c,d)\in\mathcal{D}$. If $\alpha\in\Sigma$,
then $\mathrm{FBL}_\Sigma(F,C\cap F)$ satisfies $\alpha$, so
$\|u_{F,\Sigma}(c(y))\|\leq\|c(y)\|\leq d^\flat(\nu(y))$ for admissible tuples $y$ in this
lattice. This holds for all pairs $(F,\Sigma)\geq(\{0\},\{\alpha\})$. By
{prf:ref}`prop-limits-convexity`, with the identity map for $J$, $L$ satisfies $\alpha$.

*$L$ has the universal property.* Let $T$ be a positive contraction of $X$ into a
$\mathcal{D}$-convex Banach lattice $Y$. Its restriction to $F$ extends to a contractive lattice
homomorphism $\mathrm{FBL}_\Sigma(F,C\cap F)\to Y$ for all $F$ and $\Sigma$. By uniqueness these
maps are compatible with the maps of the system, so they define a contractive lattice
homomorphism $\widehat{T}\colon L\to Y$ with $\widehat{T}j=T$. Conversely $\widehat{T}j=T$
determines the maps $\widehat{T}u_{F,\Sigma}$ and hence $\widehat{T}$.

So $L=\mathrm{FBL}_{\mathcal{D}}(X,C)$ with $j=j_{\mathcal{D},X}$, the maps $u_{F,\Sigma}$ are
the canonical maps, and the first formula follows from the formula for the norm in
{prf:ref}`lem-lattice-limit`. The second one is {prf:ref}`thm-free-norm` for the pairs
$(F,\Sigma)$. For the last statement note that the norm of $h(j_{\mathcal{D},F}x)$ and that of
$h(j_{\Sigma,X}x)$ are at least the norm of $h(j_{\mathcal{D},X}x)$ and at most the norm of
$h(j_{\Sigma,F}x)$, because of the canonical maps between these lattices.
:::

For the free $p$-convex lattices with $C=\{0\}$, the reduction to finite-dimensional subspaces
follows from the proof of a result of Oikhberg; see the proof of
Proposition 5.1 of {cite}`Oikhberg2024` and Remark 5.4 there. The printed statement is
$\|f\|_{\mathrm{FBL}^{(p)}[E]}\leq(1+\varepsilon)\|f\|_{\mathrm{FBL}^{(p)}[G]}$ for a
finite-dimensional subspace $G$ of $E$, which always holds. The proof gives the inequality with
$E$ and $G$ interchanged. The preprint proves the theorem with products instead of inductive
limits. It uses the Banach lattice of the bounded families of elements of the lattices
$\mathrm{FBL}_\Sigma(F,C\cap F)$, divided by the ideal of the families whose norms tend to $0$,
and maps $x\in X$ to the class of the family of the elements $j_{\Sigma,F}x$, with the entry $0$
for the subspaces $F$ that do not contain $x$. Dacunha-Castelle used the corresponding map of a
Banach space into an ultraproduct of its finite-dimensional subspaces (Exemple 1,
p. 120 of {cite}`DacunhaCastelle1972`). For quotients of this kind see also
Section 2.1 of {cite}`Talponen2015`.

:::{prf:corollary} Lupini
:label: cor-finite-witnesses

Let $(X,C)$ be a pre-ordered Banach space and $\mathcal{D}$ a convexity type. The following are
equivalent.

1. $j_{\mathcal{D},X}$ is isometric.
2. $j_{\mathcal{D},F}$ is isometric for every finite-dimensional subspace $F$ of $X$ with the
   wedge $C\cap F$.
3. $j_{\Sigma,F}$ is isometric for every finite-dimensional subspace $F$ of $X$ and every
   finite set $\Sigma\subseteq\mathcal{D}$.

Moreover, let $h\in H_m$, $x\in X^m$ and $a>0$ with $\|h(j_{\mathcal{D},X}x)\|<a$. Then there
are a finite-dimensional subspace $F$ with $x\in F^m$, a finite set $\Sigma\subseteq\mathcal{D}$
and an integer $k\geq0$ with $p_{\Sigma,F,k}(h(j_{0,F}x))<a$, in the notation of
{prf:ref}`thm-local-free-norm`. See Corollary 7.2 of {cite}`LupiniFreeNorm2026`.
:::

:::{prf:proof}
All canonical maps are contractions. By {prf:ref}`thm-local-free-norm` with $h(\xi)=\xi$ on
$\mathbb{R}$, the number $\|j_{\mathcal{D},X}x\|$ is the infimum of the numbers
$\|j_{\mathcal{D},F}x\|$ and the infimum of the numbers $\|j_{\Sigma,F}x\|$, where $x\in F$.
These numbers are at most $\|x\|$, so the infimum is $\|x\|$ if and only if all of them are
$\|x\|$. The last statement is clear from the formula in the theorem.
:::

:::{prf:corollary} Lupini
:label: cor-countable-convexity-type

Let $(X,C)$ be a pre-ordered Banach space with $X$ separable, and let $\mathcal{D}$ be a
convexity type. There is a countable set $\mathcal{D}_0\subseteq\mathcal{D}$ such that the
canonical map

$$
 \mathrm{FBL}_{\mathcal{D}_0}(X,C)\to\mathrm{FBL}_{\mathcal{D}}(X,C)
$$

is an isometric lattice isomorphism (Corollary 7.3 of {cite}`LupiniFreeNorm2026`).
:::

:::{prf:proof}
Let $E_0=\mathrm{FBL}(X,C)$. The elements $h(j_0x)$ with $x_i$ in a countable dense subset of
$X$ and $h$ in a countable dense subset of $H_m$, for $m\in\mathbb{N}$, form a countable dense
subset $\{v_r:r\in\mathbb{N}\}$ of $E_0$ by {prf:ref}`thm-free-p-convex` for $p=1$ and
{prf:ref}`thm-homogeneous-calculus`(1) and (4). Here we use that $H_m$, which is isometric to
a space of continuous functions on a compact metrizable space, is separable
({prf:ref}`prop-separability-classical`(3)). For $\Gamma\subseteq\mathcal{D}$ let
$T_\Gamma\colon E_0\to\mathrm{FBL}_\Gamma(X,C)$ be the contractive lattice homomorphism with
$T_\Gamma j_0=j_{\Gamma,X}$. By {prf:ref}`thm-local-free-norm`, $\|T_{\mathcal{D}}v\|$ is the
infimum of the numbers $\|T_\Sigma v\|$ for the finite sets $\Sigma\subseteq\mathcal{D}$, for
each $v=v_r$. So there is a countable set $\mathcal{D}_0\subseteq\mathcal{D}$, a union of
countably many finite sets, with $\|T_{\mathcal{D}_0}v_r\|=\|T_{\mathcal{D}}v_r\|$ for all $r$,
since $\|T_\Gamma v\|$ decreases if $\Gamma$ increases. Both sides are continuous in $v$, so
$\|T_{\mathcal{D}_0}v\|=\|T_{\mathcal{D}}v\|$ for all $v\in E_0$. The lattice homomorphism in
the statement maps $T_{\mathcal{D}_0}v$ to $T_{\mathcal{D}}v$. The ranges of $T_{\mathcal{D}_0}$
and $T_{\mathcal{D}}$ are dense by {prf:ref}`thm-countable-reflection`(1), so it is isometric
and onto.
:::

The set $\mathcal{D}_0$ depends on $(X,C)$. The corollary does not say that the class of the
$\mathcal{D}$-convex Banach lattices can be defined by countably many implications. The
implications in $\Sigma$ and $\mathcal{D}_0$ are elements of $\mathcal{D}$, and their sets $A$
can be infinite.

:::{prf:example}
:label: ex-one-dimensional-inputs

Let $X=\mathbb{R}^2$ with the norm $|x_1|+|x_2|$ and the wedge $C$ of the vectors with
nonnegative coordinates. Then $P(X,C)=[0,1]^2$, and for $\mathcal{D}=\mathcal{D}_\infty$
{prf:ref}`thm-free-p-convex` gives

$$
 \|j(1,-1)\|=\max_{f\in[0,1]^2}|f_1-f_2|=1<2=\|(1,-1)\|.
$$

So $j$ is not isometric, and the constant $\frac12$ in
{prf:ref}`prop-free-canonical-map`(3) is optimal (Example 5.14 of {cite}`DeJeuJiang2026`). But
$j_{\mathcal{D},F}$ is isometric for every one-dimensional subspace $F$ of $X$. Indeed $C\cap F$
is $\{0\}$ or a half-line, so there is an $f\in P(F,C\cap F)$ with $\|f\|=1$, and
{prf:ref}`prop-free-canonical-map`(1) applies. Therefore the finite-dimensional subspaces
in {prf:ref}`cor-finite-witnesses` cannot be replaced by one-dimensional ones
(Example 7.4 of {cite}`LupiniFreeNorm2026`).
:::

(sec-isometric-canonical-maps)=
## Isometric canonical maps

Let $X$ be a Banach lattice, considered with the wedge $X_+$. If $X$ is $\mathcal{D}$-convex,
then the canonical map $j$ into $\mathrm{FBL}_{\mathcal{D}}(X,X_+)$ is isometric
({prf:ref}`prop-free-canonical-map`(3)). De Jeu and Jiang asked whether the converse is
true (Remark 5.15 of {cite}`DeJeuJiang2026`). This section contains the negative answer, from
{cite}`LupiniIsometricMaps2026`. The converse fails for simple reasons for $p$-convexity with the
constant $2^{1/q}$, where $1<p\leq\infty$ and $1/p+1/q=1$
({prf:ref}`ex-isometric-with-constant`). It also fails for $p$-convexity with constant $1$ if
$1<p<\infty$, in every finite dimension greater than $2$
({prf:ref}`thm-isometric-not-convex`). The reason is that $j$ is isometric if and only if the
inequality dual to $p$-convexity holds on the vector sublattices of $X^*$ that are spanned by
two disjoint positive elements ({prf:ref}`thm-two-generator-criterion`).

For $n\in\mathbb{N}$ and $1\leq p\leq\infty$ we write $\ell^p_n$ for the Banach lattice
$\mathbb{R}^n$ with the coordinatewise order and the norm $\|\cdot\|_p$ of $\ell^p$.

:::{prf:proposition} Lupini
:label: prop-ell-one-type

Let $\mathcal{D}$ be a convexity type such that $\ell^1_2$ is $\mathcal{D}$-convex, $(X,C)$ a
pre-ordered Banach space and $j$ the canonical map of $X$ into
$\mathrm{FBL}_{\mathcal{D}}(X,C)$. Let $A$ be the set of the $f\in X^*$ with $\|f\|\leq1$ for
which there is a $g\in P(X,C)$ with $|f(x)|\leq g(x)$ for all $x\in C$. Then
$\|jx\|=\max_{f\in A}|f(x)|$ for $x\in X$, and $j$ is isometric if and only if $A=B_{X^*}$. In
particular, $j$ is isometric if $X$ is a Banach lattice and $C=X_+$. See
Proposition 2.1 of {cite}`LupiniIsometricMaps2026`.
:::

:::{prf:proof}
Let $x\in X$. There is a functional $h$ on $\mathrm{FBL}_{\mathcal{D}}(X,C)$ with $\|h\|\leq1$
and $h(jx)=\|jx\|$. Let $f=h\circ j$ and $g=|h|\circ j$. Then $g\in P(X,C)$, since $j$ is a
positive contraction and $\|\,|h|\,\|=\|h\|$. So $f\in A$, and $f(x)=\|jx\|$.

Let $f\in A$ with $g$ as in the definition, and let $a=\frac12(g+f)$ and $b=\frac12(g-f)$. These
functionals have nonnegative values on $C$. So $Ty=(a(y),b(y))$ defines a positive linear map
$T\colon X\to\ell^1_2$. It is a contraction, because

$$
 |a(y)|+|b(y)|=\max\{|a(y)+b(y)|,|a(y)-b(y)|\}=\max\{|g(y)|,|f(y)|\}\leq\|y\| .
$$

Since $\ell^1_2$ is $\mathcal{D}$-convex, $\|jx\|\geq\|Tx\|\geq|a(x)-b(x)|=|f(x)|$. This proves
the formula for the norm.

If $A=B_{X^*}$, then $j$ is isometric by the formula. The set $A$ is convex and $A=-A$. It is
weak* compact, because it is the image of the weak* compact set of the pairs $(f,g)$ in
$B_{X^*}\times P(X,C)$ with $|f|\leq g$ on $C$ under the first projection. Suppose that there is
an $f_0\in B_{X^*}$ that does not belong to $A$. By {prf:ref}`thm-separation`, applied to the
weak* topology, and {prf:ref}`prop-weak-continuous-functionals` there is an $x\in X$ with
$f_0(x)>\max_{f\in A}f(x)=\|jx\|$. So $\|jx\|<\|x\|$, and $j$ is not isometric.

If $X$ is a Banach lattice and $C=X_+$, then every $f\in B_{X^*}$ belongs to $A$ with $g=|f|$.
:::

:::{prf:example}
:label: ex-isometric-with-constant

Let $1<p\leq\infty$, $1/p+1/q=1$ and $M=2^{1/q}$. Let $\mathcal{D}$ be the type of the
$p$-convex Banach lattices with constant $M$. The Banach lattice $\ell^1_2$ is
$\mathcal{D}$-convex. Indeed, for $y_1,\dots,y_n\in\ell^1_2$ with the coordinates $y_i(1)$ and
$y_i(2)$ Hölder's inequality gives

$$
 \sum_{k=1}^2\Bigl(\sum_i|y_i(k)|^p\Bigr)^{1/p}\leq
 2^{1/q}\Bigl(\sum_{k=1}^2\sum_i|y_i(k)|^p\Bigr)^{1/p}\leq2^{1/q}\Bigl(\sum_i\|y_i\|_1^p\Bigr)^{1/p}
$$

for $p<\infty$, and similarly for $p=\infty$. By {prf:ref}`prop-ell-one-type` the
canonical map $j\colon\ell^1_3\to\mathrm{FBL}_{\mathcal{D}}(\ell^1_3,(\ell^1_3)_+)$ is
isometric. But $\ell^1_3$ is not $\mathcal{D}$-convex: for the three unit vectors the left-hand
side of the inequality for $p$-convexity is $3$, and the right-hand side is $2^{1/q}3^{1/p}<3$.
For $p=2$ this is Example 2.2 of {cite}`LupiniIsometricMaps2026`.
:::

:::{prf:theorem} Lupini
:label: thm-exact-dual-criterion

Let $1<p<\infty$ and $1/p+1/q=1$, let $(X,C)$ be a pre-ordered Banach space and $j$ the
canonical map of $X$ into $\mathrm{FBL}^{(p)}(X,C)$. Let $A_p$ be the set of the functionals
$\alpha a-\beta b$, where $\alpha,\beta\geq0$ with $\alpha^q+\beta^q\leq1$, and where
$a,b\in X^*$ have nonnegative values on $C$ and satisfy

$$
 \|sa+tb\|\leq(|s|^q+|t|^q)^{1/q}\qquad(s,t\in\mathbb{R}).
$$

1. For $x\in X$ we have $\|jx\|=\max_{f\in A_p}|f(x)|=\max_T\|Tx\|$, where $T$ runs over the
   positive contractions of $X$ into $\ell^p_2$.
2. The set $A_p$ is convex and weak* compact, and $A_p=-A_p$.
3. The map $j$ is isometric if and only if $A_p=B_{X^*}$.

See Theorem 3.1 of {cite}`LupiniIsometricMaps2026`. The formula with the contractions $T$ is due to
de Jeu and Jiang; it is the case $m=n=1$ of Proposition 6.7 of {cite}`DeJeuJiang2026`.
:::

:::{prf:proof}
By the duality of $\ell^p_2$ and $\ell^q_2$, the pairs $(a,b)$ in the definition of $A_p$ are
exactly the pairs for which $Ty=(a(y),b(y))$ is a positive contraction $T\colon X\to\ell^p_2$.
We call them the allowed pairs.

(1) Let $f=\alpha a-\beta b\in A_p$ and $Ty=(a(y),b(y))$. Then $|f(x)|\leq\|Tx\|\leq\|jx\|$ by
Hölder's inequality and the universal property of $j$, because $\ell^p_2$ is $p$-convex with
constant $1$. Conversely let $f_1,\dots,f_N$ be a sequence in $P(X,C)$ with
$\sum_l|f_l(y)|^p\leq\|y\|^p$ for all $y\in X$. Let $I$ be the set of the $l$ with $f_l(x)\geq0$
and $I'$ the set of the other $l$, and let

$$
 r=\Bigl(\sum_{l\in I}|f_l(x)|^p\Bigr)^{1/p},\qquad r'=\Bigl(\sum_{l\in I'}|f_l(x)|^p\Bigr)^{1/p}.
$$

There are $c_l\geq0$ with $\sum_{l\in I}c_l^q\leq1$, $\sum_{l\in I'}c_l^q\leq1$,
$\sum_{l\in I}c_lf_l(x)=r$ and $\sum_{l\in I'}c_lf_l(x)=-r'$. Let $a=\sum_{l\in I}c_lf_l$ and
$b=\sum_{l\in I'}c_lf_l$. By Hölder's inequality
$|a(y)|^p+|b(y)|^p\leq\sum_l|f_l(y)|^p\leq\|y\|^p$ for $y\in X$, so $(a,b)$ is an allowed pair.
Choose $\alpha,\beta\geq0$ with $\alpha^q+\beta^q=1$ and $\alpha r+\beta r'=(r^p+r'^p)^{1/p}$.
The functional $f=\alpha a-\beta b$ belongs to $A_p$, and $f(x)=(\sum_l|f_l(x)|^p)^{1/p}$. By
{prf:ref}`thm-free-p-convex`, $\|jx\|$ is the supremum of these numbers. So the three
expressions in (1) are equal, with suprema instead of maxima. The first maximum is attained by
(2). If it is attained at $f=\alpha a-\beta b$, the second is attained at $Ty=(a(y),b(y))$.

(2) We have $-(\alpha a-\beta b)=\beta b-\alpha a$, so $A_p=-A_p$. Let
$f_i=\alpha_ia_i-\beta_ib_i$ for $i=1,2$ be elements of $A_p$, and let $\theta_1,\theta_2\geq0$
with $\theta_1+\theta_2=1$. Let

$$
 \alpha=(\theta_1\alpha_1^q+\theta_2\alpha_2^q)^{1/q},\qquad
 \beta=(\theta_1\beta_1^q+\theta_2\beta_2^q)^{1/q}.
$$

Then $\alpha^q+\beta^q\leq1$. Let $a=\alpha^{-1}(\theta_1\alpha_1a_1+\theta_2\alpha_2a_2)$ if
$\alpha>0$ and $a=0$ if $\alpha=0$, and define $b$ in the same way. Since
$\theta_i\alpha_ia_i=(\theta_i^{1/q}\alpha_i)(\theta_i^{1/p}a_i)$, Hölder's inequality gives

$$
 |a(y)|^p+|b(y)|^p\leq\sum_{i=1}^2\theta_i\bigl(|a_i(y)|^p+|b_i(y)|^p\bigr)\leq\|y\|^p\qquad(y\in X).
$$

So $(a,b)$ is an allowed pair, and $\theta_1f_1+\theta_2f_2=\alpha a-\beta b\in A_p$. The set of
the $(a,b,\alpha,\beta)$ with $(a,b)$ an allowed pair, $\alpha,\beta\geq0$ and
$\alpha^q+\beta^q\leq1$ is a closed subset of $B_{X^*}\times B_{X^*}\times[0,1]^2$ for the weak*
topology on $B_{X^*}$. Hence it is compact ({prf:ref}`thm-banach-alaoglu`), and $A_p$ is its
image under the continuous map $(a,b,\alpha,\beta)\mapsto\alpha a-\beta b$.

(3) By (1) we have $|f(x)|\leq\|jx\|\leq\|x\|$ for $f\in A_p$ and $x\in X$, so
$A_p\subseteq B_{X^*}$. If $A_p=B_{X^*}$, then $j$ is isometric by (1). Suppose that there is an
$f_0\in B_{X^*}$ that does not belong to $A_p$. By (2), {prf:ref}`thm-separation` and
{prf:ref}`prop-weak-continuous-functionals` there is an $x\in X$ with
$f_0(x)>\max_{f\in A_p}f(x)=\|jx\|$. So $j$ is not isometric.
:::

:::{prf:theorem} Lupini
:label: thm-two-generator-criterion

Let $1<p<\infty$ and $1/p+1/q=1$, and let $X$ be a Banach lattice. The following are equivalent.

1. The canonical map $j\colon X\to\mathrm{FBL}^{(p)}(X,X_+)$ is isometric.
2. For all $u,v\in X^*_+$ with $u\wedge v=0$ the vector sublattice of $X^*$ spanned by $u$
   and $v$ is $q$-concave with constant $1$.
3. For all $u,v\in X^*_+$ with $u\wedge v=0$ the function

   $$
    H_{u,v}(s,t)=\|s^{1/q}u+t^{1/q}v\|^q\qquad(s,t\geq0)
   $$

   is concave on $[0,\infty)^2$.

See Theorem 3.2 of {cite}`LupiniIsometricMaps2026`.
:::

:::{prf:proof}
We can suppose that $u$ and $v$ are nonzero, since the conditions in (2) and (3) hold if $u=0$
or $v=0$. For disjoint $u,v\in X^*_+$ we have $|su+tv|=|s|u+|t|v$, so the span of $u$ and $v$ is
a vector sublattice, isomorphic to $\mathbb{R}^2$ with the coordinatewise order.

*(2) and (3) are equivalent.* Let $z_i$ be elements of the span with
$|z_i|=s_i^{1/q}u+t_i^{1/q}v$. Then

$$
 \Bigl(\sum_i|z_i|^q\Bigr)^{1/q}=\Bigl(\sum_is_i\Bigr)^{1/q}u+\Bigl(\sum_it_i\Bigr)^{1/q}v .
$$

So (2) says that $\sum_iH_{u,v}(s_i,t_i)\leq H_{u,v}(\sum_is_i,\sum_it_i)$ for all finite
families. Since $H_{u,v}(\lambda s,\lambda t)=\lambda H_{u,v}(s,t)$ for $\lambda\geq0$, this
means that $H_{u,v}$ is concave.

*(3) implies (1).* Let $f\in X^*$ with $\|f\|\leq1$. We show that $f$ belongs to the set
$A_p$ of {prf:ref}`thm-exact-dual-criterion`. Let $u=f^+$ and $v=f^-$. If $v=0$, then
$f=1\cdot f-0\cdot0$, and similarly if $u=0$. Let $u$ and $v$ be nonzero. Since the function
$H=H_{u,v}$ is concave, there are $\rho,\sigma,\tau\in\mathbb{R}$ with
$H(s,t)\leq\rho s+\sigma t+\tau$ for all $s,t\geq0$ and equality at $(1,1)$. At the points
$(\lambda,\lambda)$ this says $\lambda H(1,1)\leq\lambda(\rho+\sigma)+\tau$ for $\lambda\geq0$,
with equality for $\lambda=1$. Hence $\tau=0$ and $\rho+\sigma=H(1,1)=\|\,|f|\,\|^q\leq1$.
Moreover $\rho\geq H(1,0)=\|u\|^q>0$ and $\sigma\geq\|v\|^q>0$. Let $\alpha=\rho^{1/q}$,
$\beta=\sigma^{1/q}$, $a=\alpha^{-1}u$ and $b=\beta^{-1}v$. Then $f=\alpha a-\beta b$, and for
$s,t\in\mathbb{R}$

$$
 \|sa+tb\|^q=\bigl\|\,|s|\alpha^{-1}u+|t|\beta^{-1}v\bigr\|^q=H(|s|^q/\rho,|t|^q/\sigma)\leq|s|^q+|t|^q .
$$

So $f\in A_p$. By {prf:ref}`thm-exact-dual-criterion`(3), $j$ is isometric.

*(1) implies (3).* Let $u,v\in X^*_+$ be nonzero with $u\wedge v=0$, and let
$d=\|u+v\|=\|u-v\|$. By {prf:ref}`thm-exact-dual-criterion`(3),
$d^{-1}(u-v)=\alpha a-\beta b$ with $\alpha,\beta,a,b$ as in the definition of $A_p$. Since
$a,b\geq0$, taking positive and negative parts gives $u\leq d\alpha a$ and $v\leq d\beta b$. For
$s,t\geq0$ we obtain

$$
 H_{u,v}(s,t)\leq d^q\|s^{1/q}\alpha a+t^{1/q}\beta b\|^q\leq d^q(\alpha^qs+\beta^qt).
$$

At $(1,1)$ the left-hand side is $d^q$ and the right-hand side is at most $d^q$. So $H_{u,v}$
has a linear upper bound that is equal to it at $(1,1)$. Let $s_0,t_0>0$. The same statement for
the elements $s_0^{1/q}u$ and $t_0^{1/q}v$ gives a linear upper bound of $H_{u,v}$ that is equal
to it at $(s_0,t_0)$. So $H_{u,v}$ is the infimum of linear functions on $(0,\infty)^2$, and it
is concave there. Since it is continuous, it is concave on $[0,\infty)^2$.
:::

:::{prf:example}
:label: ex-upper-estimate-not-isometric

Let $1<p<\infty$ and $1/p+1/q=1$, and let $X$ be the space $\mathbb{R}^3$ with the
coordinatewise order and the norm for which the dual norm is

$$
 \|b\|=\max\bigl\{\bigl(|b_i|^q+(|b_k|+|b_l|)^q\bigr)^{1/q}:\{i,k,l\}=\{1,2,3\}\bigr\}.
$$

García-Sánchez, Leung, Taylor and Tradacete proved that $X$ has an upper $p$-estimate with
constant $1$, and that there is no isometric lattice homomorphism of $X$ into an
$\ell^\infty$-sum of weak $L^p$-spaces (Example 3.4 of {cite}`GarciaSanchezEtAl2026`); this is stated
without proof in Remark 3.4 of {cite}`GarciaSanchezEtAl2025`. Here the weak $L^p$-space of a
measure $\mu$ consists of the classes of the measurable functions $f$ for which
$\sup_{t>0}t\,\mu(\{|f|>t\})^{1/p}$ is finite, with the norm

$$
 \|f\|=\sup\Bigl\{\mu(A)^{1/p-1}\int_A|f|\,d\mu:0<\mu(A)<\infty\Bigr\}.
$$

An $\ell^\infty$-sum consists of the bounded families $(f_i)$ with $f_i$ in the space with the
index $i$, with the coordinatewise order and the norm $\sup_i\|f_i\|$. The canonical map
$j\colon X\to\mathrm{FBL}^{(p)}(X,X_+)$ is not isometric. For the unit vectors $e_i$ let $u=e_1$
and $v=e_2+e_3$. Then $H_{u,v}=\max\{G_1,G_2\}$ with

$$
 G_1(s,t)=s+2^qt,\qquad G_2(s,t)=t+(s^{1/q}+t^{1/q})^q .
$$

Both functions have the value $1+2^q$ at $(1,1)$. The derivatives of $G_1(1+r,1-r)$ and
$G_2(1+r,1-r)$ at $r=0$ are $1-2^q$ and $-1$, and $1-2^q<-1$. So the maximum of the two
functions is not concave, and {prf:ref}`thm-two-generator-criterion` applies
(Remark 3.3 of {cite}`LupiniIsometricMaps2026`).
:::

Let $1<p<\infty$ and $1/p+1/q=1$, and let $X$ be a Banach lattice on $\mathbb{R}^3$ with the
coordinatewise order. The function $F(t)=\|(t_1^{1/q},t_2^{1/q},t_3^{1/q})\|_{X^*}^q$ on
$[0,\infty)^3$ is homogeneous of degree $1$. By {prf:ref}`thm-convexity-duality`, $X$ is
$p$-convex with constant $1$ if and only if $F(t)+F(t')\leq F(t+t')$ for all $t$ and $t'$, that
is, if and only if $F$ is concave. If $u,v\in X^*_+$ are nonzero and disjoint, then one of them
is a multiple of a unit vector. So by {prf:ref}`thm-two-generator-criterion` and homogeneity
the canonical map of $X$ into $\mathrm{FBL}^{(p)}(X,X_+)$ is isometric if and only if $F$ is
concave in each variable separately. Hence we need a norm for which $F$ is concave in each
variable, but not concave. The next lemma gives a function $F$ with these properties.

:::{prf:lemma}
:label: lem-separately-concave-function

Let $g(0)=0$ and

$$
 g(t)=\frac{13\,t_3(t_1+t_2)}{t_1+t_2+t_3}+\frac{t_3^2(t_1-t_2)^2}{(t_1+t_2+t_3)^3}
 \qquad(t\in[0,\infty)^3,\ t\neq0),
$$

and let $F_\varepsilon(t)=t_1+t_2+t_3+\varepsilon g(t)$ for $\varepsilon>0$. The function
$F_\varepsilon$ is continuous and homogeneous of degree $1$ on $[0,\infty)^3$. It is concave in
each variable if the other two are fixed, but it is not concave. A function with the same
properties is in Lemma 4.1 of {cite}`LupiniIsometricMaps2026`.
:::

:::{prf:proof}
Continuity at $0$ follows from $0\leq g(t)\leq4(t_1+t_2+t_3)$. Let $t\in[0,\infty)^3$ be
nonzero, $s=t_1+t_2+t_3$, $x=(t_1-t_2)/s$ and $y=t_3/s$. Then $|x|\leq1-y\leq1$. A calculation
gives

$$
\begin{aligned}
 s\,\partial_1^2g(t)&=12y^2(x-2)(x+1),\\
 s\,\partial_2^2g(t)&=12y^2(x+2)(x-1),\\
 s\,\partial_3^2g(t)&=-26(1-y)^2+2x^2(1-6y+6y^2).
\end{aligned}
$$

The first two are at most $0$ because $|x|\leq1$, and so is the third because $x^2\leq(1-y)^2$
and $1-6y+6y^2\leq1$. So $F_\varepsilon$ is concave in each variable. On the line through $t$ in
the direction $(1,-1,0)$ the numbers $s$ and $t_3$ are constant, and the second derivative of
$g$ in this direction is $8t_3^2/s^3$. It is positive if $t_1,t_2,t_3>0$. So $F_\varepsilon$ is
not concave.
:::

:::{prf:theorem} Lupini
:label: thm-isometric-not-convex

Let $1<p<\infty$, let $n\geq3$ be an integer and $0<\eta<1$. There is a norm $\|\cdot\|$ on
$\mathbb{R}^n$ with $(1-\eta)\|x\|_p\leq\|x\|\leq\|x\|_p$ for all $x\in\mathbb{R}^n$ such that
the space $X=(\mathbb{R}^n,\|\cdot\|)$ with the coordinatewise order is a Banach lattice, the
canonical map $X\to\mathrm{FBL}^{(p)}(X,X_+)$ is isometric, and $X$ is not $p$-convex with
constant $1$. See Theorem 1.1 and Corollary 4.3 of {cite}`LupiniIsometricMaps2026`.
:::

:::{prf:proof}
Let $1/p+1/q=1$, and let $g$ and $F_\varepsilon$ be as in
{prf:ref}`lem-separately-concave-function`. For $z\in\mathbb{R}^n$ let

$$
 \Phi(z)=F_\varepsilon(|z_1|^q,|z_2|^q,|z_3|^q)+\sum_{i=4}^n|z_i|^q,\qquad N(z)=\Phi(z)^{1/q}.
$$

*For small $\varepsilon$ the function $\Phi$ is convex, and it increases if one of the
numbers $|z_i|$ increases.* It suffices to consider $n=3$. The function $g$ is twice
continuously differentiable on $[0,\infty)^3\setminus\{0\}$ and homogeneous of degree $1$. So
there is a constant $c$ with $|\partial_ig(t)|\leq c$ and
$(t_1+t_2+t_3)\,|\partial_i\partial_kg(t)|\leq c$ for all $t\neq0$ and all $i,k$. Let
$\varepsilon c\leq\frac12$. Then $\partial_iF_\varepsilon\geq\frac12$, which gives the second
assertion. For $z\in(0,\infty)^3$ let $t_i=z_i^q$ and $s=t_1+t_2+t_3$. For $v\in\mathbb{R}^3$
the second derivative of $\Phi$ at $z$ in the direction $v$ is

$$
 q(q-1)\sum_i\partial_iF_\varepsilon(t)z_i^{q-2}v_i^2
 +\varepsilon q^2\sum_{i,k}\partial_i\partial_kg(t)\,z_i^{q-1}v_i\,z_k^{q-1}v_k .
$$

Since $z_i^q\leq s$, the absolute value of the second sum is at most

$$
 \frac cs\Bigl(\sum_iz_i^{q-1}|v_i|\Bigr)^2\leq\frac{3c}s\sum_iz_i^{2q-2}v_i^2
 \leq3c\sum_iz_i^{q-2}v_i^2 .
$$

So the second derivative is nonnegative if also $6\varepsilon qc\leq q-1$. For these
$\varepsilon$, $\Phi$ is convex on $(0,\infty)^3$ and by continuity on $[0,\infty)^3$. Since
$\Phi(z)=\Phi(|z|)$ and $|\lambda z+(1-\lambda)w|\leq\lambda|z|+(1-\lambda)|w|$ for
$0\leq\lambda\leq1$, with the modulus of $\mathbb{R}^3$, the monotonicity shows that $\Phi$ is
convex on $\mathbb{R}^3$.

So the set $\{z:N(z)\leq1\}=\{z:\Phi(z)\leq1\}$ is convex. As $N(\lambda z)=|\lambda|N(z)$ and
$N(z)>0$ for $z\neq0$, $N$ is a norm, and $Z=(\mathbb{R}^n,N)$ is a Banach lattice. From
$0\leq g(t)\leq4(t_1+t_2+t_3)$ we get $\|z\|_q\leq N(z)\leq(1+4\varepsilon)^{1/q}\|z\|_q$. Let
$X$ be the dual of $Z$, as a space of vectors in $\mathbb{R}^n$. Then
$(1+4\varepsilon)^{-1/q}\|x\|_p\leq\|x\|\leq\|x\|_p$ for $x\in\mathbb{R}^n$. We choose
$\varepsilon$ so small that also $(1+4\varepsilon)^{-1/q}\geq1-\eta$.

*The canonical map of $X$ is isometric.* We have $X^*=Z$. Let $u,v\in Z$ be positive with
$u\wedge v=0$, and for $i\leq n$ let $u_i$ and $v_i$ be their coordinates. Then

$$
 H_{u,v}(s,t)=F_\varepsilon(su_1^q+tv_1^q,su_2^q+tv_2^q,su_3^q+tv_3^q)
 +s\sum_{i\geq4}u_i^q+t\sum_{i\geq4}v_i^q .
$$

We show that the first summand $H(s,t)$ is concave. For $i\leq3$ one of the numbers $u_i$ and
$v_i$ is $0$. So by symmetry we can suppose that at most one of the numbers $u_1,u_2,u_3$ is
nonzero. For $t>0$ we have $H(s,t)=tH(s/t,1)$ by homogeneity. The function $s\mapsto H(s,1)$ is
concave, because $F_\varepsilon$ is concave in each variable. It follows that $H$ is concave on
$[0,\infty)\times(0,\infty)$, and by continuity on $[0,\infty)^2$. Now
{prf:ref}`thm-two-generator-criterion` applies.

*$X$ is not $p$-convex with constant $1$.* Otherwise $Z=X^*$ is $q$-concave with constant
$1$ by {prf:ref}`thm-convexity-duality`. For $t,t'\in[0,\infty)^3$ let $z\in\mathbb{R}^n$
have the coordinates $z_i=t_i^{1/q}$ for $i\leq3$ and $z_i=0$ for $i>3$, and define $z'$ by $t'$
in the same way. The inequality

$$
 N(z)^q+N(z')^q\leq N\bigl((|z|^q+|z'|^q)^{1/q}\bigr)^q
$$

says that $F_\varepsilon(t)+F_\varepsilon(t')\leq F_\varepsilon(t+t')$. So the homogeneous
function $F_\varepsilon$ is concave, in contradiction to
{prf:ref}`lem-separately-concave-function`.
:::

The function $F_\varepsilon$ takes the place of the function in
Lemma 4.1 of {cite}`LupiniIsometricMaps2026`. There a small oscillating term is added to the
function $(t_1^a+t_2^a+t_3^a)^{1/a}$, where $a<1$ is close to $1$. This term is homogeneous of
degree $1$, and its restriction to the simplex of the $t\in[0,\infty)^3$ with $t_1+t_2+t_3=1$ is
supported near the centre. For the duality of convexity and concavity, which is used in the last
step, see also Theorem 4.1 of {cite}`GarciaSanchez2026`. The next proposition shows that the
conditions $n\geq3$ and $p<\infty$ are necessary in {prf:ref}`thm-isometric-not-convex`. For
$p=1$ every Banach lattice is $p$-convex with constant $1$.

:::{prf:proposition} Lupini
:label: prop-isometric-small-dimension

Let $X$ be a Banach lattice.

1. Let $1<p<\infty$ and $\dim X\leq2$. If the canonical map of $X$ into
   $\mathrm{FBL}^{(p)}(X,X_+)$ is isometric, then $X$ is $p$-convex with constant $1$.
2. The canonical map of $X$ into $\mathrm{FBL}^{(\infty)}(X,X_+)$ is isometric if and only if
   $X$ is an AM-space.

See Propositions 5.1 and 5.2 of {cite}`LupiniIsometricMaps2026`.
:::

:::{prf:proof}
(1) Let $1/p+1/q=1$. We can suppose that $X^*\neq\{0\}$. If $\dim X^*=1$, then $X^*$ is
isometrically isomorphic to $\mathbb{R}$. If $\dim X^*=2$, then $X^*$ is the ideal generated by
the sum of the moduli of the elements of a basis. So it is isomorphic as a vector lattice to a
space $C(K)$, where $K$ has two points ({prf:ref}`prop-principal-ideals` and
{prf:ref}`thm-kakutani-am`), and it is spanned by two disjoint positive elements. By
{prf:ref}`thm-two-generator-criterion`, $X^*$ is $q$-concave with constant $1$ in both cases,
and {prf:ref}`thm-convexity-duality` gives the assertion.

(2) The $\mathcal{D}_\infty$-convex Banach lattices are the AM-spaces. So $j$ is isometric if
$X$ is an AM-space, by {prf:ref}`prop-free-canonical-map`(3). Let $j$ be isometric, and
let $u,v\in X_+$ with $u\wedge v=0$. Then $ju,jv\geq0$, so $|ju-jv|\leq ju\vee jv$, and

$$
\begin{aligned}
 \|u+v\|&=\|u-v\|=\|ju-jv\|\leq\|ju\vee jv\|\\
 &=\max\{\|ju\|,\|jv\|\}\leq\max\{\|u\|,\|v\|\}.
\end{aligned}
$$

As $u+v=u\vee v$, the norm of $X$ has the property of an AM-space for disjoint elements, and $X$
is an AM-space by the remark after {prf:ref}`def-am-space`.
:::
