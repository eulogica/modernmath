(sec-operators-sums)=
# Operators on sums of normed spaces

This page treats the bounded linear and bilinear maps on the sums of a family of normed spaces ([](#sec-sums-normed-spaces)) that
are given by maps of the single coordinates. It proves Hölder's inequality for such sums and describes the bounded operators that are
defined on an $\ell^1$-sum or have values in an $\ell^\infty$-sum.

This page contains the following statements.

* {prf:ref}`thm-lp-sum-holder`: Hölder's inequality for bilinear maps.
* {prf:ref}`prop-lp-sum-pairing`: the sum of an absolutely summable family, and pairings.
* {prf:ref}`prop-diagonal-operators-sums`: diagonal operators.
* {prf:ref}`thm-universal-property-sums`: the universal properties of $\ell^1$-sums and $\ell^\infty$-sums.
* {prf:ref}`cor-quotients-ell1-sums`: Banach spaces as quotients of $\ell^1(I)$ and as subspaces of $\ell^\infty(I)$.
* {prf:ref}`prop-lipschitz-into-sums`: Lipschitz maps into an $\ell^\infty$-sum.

Throughout, the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $(E_i)_{i\in I}$ and $(F_i)_{i\in I}$ are families of
normed spaces over $\mathbb{F}$ with the same index set. The sums, the projections $\pi_i$, and the embeddings $\iota_i$ are those of
{prf:ref}`def-lp-sum` and {prf:ref}`prop-lp-sum-norm`. We put $1/\infty=0$.

:::{prf:theorem} Hölder's inequality
:label: thm-lp-sum-holder

Let $0<p,q,r\leq\infty$ with $1/p+1/q=1/r$. Let $(G_i)_{i\in I}$ be a family of normed spaces, let $K\geq0$, and let
$B_i\colon E_i\times F_i\to G_i$ be bilinear maps with $\|B_i(u,v)\|\leq K\|u\|\,\|v\|$ for all $i\in I$, $u\in E_i$, and $v\in F_i$. Let
$x$ be in the $\ell^p$-sum of $(E_i)$ and $y$ in the $\ell^q$-sum of $(F_i)$. Then $z=(B_i(x_i,y_i))_{i\in I}$ belongs to the $\ell^r$-sum
of $(G_i)$, and

$$
\|z\|_r\leq K\|x\|_p\|y\|_q .
$$

If $q=\infty$ and $x$ belongs to the $c_0$-sum of $(E_i)$, then $z$ belongs to the $c_0$-sum of $(G_i)$. The map $(x,y)\mapsto z$ is
bilinear.
:::

:::{prf:proof}
Bilinearity is clear. If $q=\infty$, then $\|z_i\|\leq K\|y\|_\infty\|x_i\|$ for all $i$ and $r=p$, and the claims follow, also for the
$c_0$-sum. The case $p=\infty$ is similar. Let $p$ and $q$ be finite. Then $r$ is finite, and $p/r$ and $q/r$ are conjugate exponents.
Hölder's inequality ({prf:ref}`thm-lp-spaces`) for the counting measure on $I$ and the families $(\|x_i\|^r)$ and $(\|y_i\|^r)$ gives

$$
\sum_{i\in I}\|z_i\|^r\leq K^r\sum_{i\in I}\|x_i\|^r\|y_i\|^r\leq
K^r\Bigl(\sum_{i\in I}\|x_i\|^p\Bigr)^{r/p}\Bigl(\sum_{i\in I}\|y_i\|^q\Bigr)^{r/q}.
$$

This is the $r$-th power of the inequality in the theorem.
:::

:::{prf:proposition} Summation and pairings
:label: prop-lp-sum-pairing

Let $G$ be a Banach space.

1. For $x\in\ell^1(I,G)$ the sum $\sum_{i\in I}x_i$ converges absolutely in $G$, and $x\mapsto\sum_{i\in I}x_i$ is a bounded operator
   from $\ell^1(I,G)$ to $G$ of norm at most $1$.
1. Let $1\leq p,q\leq\infty$ with $1/p+1/q=1$, let $K\geq0$, and let $B_i\colon E_i\times F_i\to G$ be bilinear maps with
   $\|B_i(u,v)\|\leq K\|u\|\,\|v\|$ for all $i\in I$, $u\in E_i$, and $v\in F_i$. For $x$ in the $\ell^p$-sum of $(E_i)$ and $y$ in the
   $\ell^q$-sum of $(F_i)$ the sum $B(x,y)=\sum_{i\in I}B_i(x_i,y_i)$ converges absolutely in $G$. The map $B$ is bilinear, and
   $\|B(x,y)\|\leq K\|x\|_p\|y\|_q$.
:::

:::{prf:proof}
(1) The sum converges by {prf:ref}`lem-unconditional-cauchy`. The triangle inequality for finite partial sums gives
$\|\sum_ix_i\|\leq\sum_i\|x_i\|=\|x\|_1$. (2) By {prf:ref}`thm-lp-sum-holder` with $r=1$ and $G_i=G$, the family $(B_i(x_i,y_i))$
belongs to $\ell^1(I,G)$ and has norm at most $K\|x\|_p\|y\|_q$. We apply (1) to it.
:::

For $E_i=F_i^*$ and $B_i(f,v)=f(v)$ the map $B$ in (2) is the pairing of {prf:ref}`thm-lp-sum-dual`.

:::{prf:proposition} Diagonal operators
:label: prop-diagonal-operators-sums

Let $T_i\colon E_i\to F_i$ be bounded operators, and let $C=\sup_{i\in I}\|T_i\|\in[0,\infty]$. Let $1\leq p\leq\infty$, and let $X$ and
$Y$ be the $\ell^p$-sums of $(E_i)$ and $(F_i)$, or let $X$ and $Y$ be their $c_0$-sums.

1. If $C<\infty$, then $T(x)=(T_i(x_i))_{i\in I}$ defines a bounded operator $T\colon X\to Y$ with $\|T\|=C$, and $\pi_iT=T_i\pi_i$ and
   $T\iota_i=\iota_iT_i$ for all $i\in I$.
1. If $C=\infty$, there is $x$ in the $\ell^1$-sum of $(E_i)$ for which $(T_i(x_i))_{i\in I}$ is not in the $\ell^\infty$-sum of
   $(F_i)$.
1. If every $T_i$ is an isometry, then so is the operator $T$ in (1). If every $T_i$ is an isometric isomorphism of $E_i$ onto $F_i$,
   then $T$ is an isometric isomorphism of $X$ onto $Y$.
:::

:::{prf:proof}
(1) Since $\|T_i(x_i)\|\leq C\|x_i\|$ for all $i$, the family $T(x)$ belongs to $Y$, and $\|T(x)\|\leq C\|x\|$ by
{prf:ref}`prop-lp-sum-rules`. The two formulas are clear. For $v\in E_i$ we get
$\|T_i(v)\|=\|\iota_iT_i(v)\|=\|T\iota_i(v)\|\leq\|T\|\,\|v\|$. So $C\leq\|T\|$.

(2) There are pairwise different indices $i_n$, $n\geq1$, with $\|T_{i_n}\|>4^n$, and vectors $u_n\in E_{i_n}$ with $\|u_n\|\leq1$ and
$\|T_{i_n}(u_n)\|\geq4^n$. Let $x_{i_n}=2^{-n}u_n$ for $n\geq1$, and let $x_i=0$ for all other indices. Then $\|x\|_1\leq1$, but
$\|T_{i_n}(x_{i_n})\|\geq2^n$ for all $n$.

(3) follows from $\|T_i(x_i)\|=\|x_i\|$. If the operators $T_i$ are isometric isomorphisms, the operator that belongs to the family
$(T_i^{-1})$ is the inverse of $T$.
:::

By (2) and {prf:ref}`prop-lp-sum-inclusions` the condition $C<\infty$ is necessary for every exponent $p$ with $1\leq p\leq\infty$
and for the $c_0$-sums.

:::{prf:theorem} Universal properties
:label: thm-universal-property-sums

Let $F$ be a normed space.

1. Let $F$ be a Banach space, and let $X$ be the $\ell^1$-sum of $(E_i)_{i\in I}$. The map $T\mapsto(T\iota_i)_{i\in I}$ is an
   isometric isomorphism of $B(X,F)$ onto the $\ell^\infty$-sum of the spaces $B(E_i,F)$, $i\in I$. So for bounded operators
   $T_i\colon E_i\to F$ with $\sup_i\|T_i\|<\infty$ there is a unique bounded operator $T\colon X\to F$ with $T\iota_i=T_i$ for all
   $i\in I$. It is $T(x)=\sum_{i\in I}T_i(x_i)$, and $\|T\|=\sup_i\|T_i\|$.
1. Let $Y$ be the $\ell^\infty$-sum of $(E_i)_{i\in I}$. The map $S\mapsto(\pi_iS)_{i\in I}$ is an isometric isomorphism of $B(F,Y)$
   onto the $\ell^\infty$-sum of the spaces $B(F,E_i)$, $i\in I$. So for bounded operators $S_i\colon F\to E_i$ with $\sup_i\|S_i\|<\infty$
   there is a unique bounded operator $S\colon F\to Y$ with $\pi_iS=S_i$ for all $i\in I$. It is $S(v)=(S_i(v))_{i\in I}$, and
   $\|S\|=\sup_i\|S_i\|$.
:::

:::{prf:proof}
(1) For $T\in B(X,F)$ we have $\|T\iota_i\|\leq\|T\|$ for all $i$, because $\iota_i$ is an isometry. The operator $T$ is determined by the
operators $T\iota_i$ by {prf:ref}`prop-lp-sum-finite-support`(4). Conversely let $T_i\in B(E_i,F)$ with $C=\sup_i\|T_i\|<\infty$.
By {prf:ref}`prop-diagonal-operators-sums` the map $x\mapsto(T_i(x_i))$ is a bounded operator from $X$ to $\ell^1(I,F)$ of norm
$C$. We compose it with the operator in {prf:ref}`prop-lp-sum-pairing`(1), and get an operator $T$ with $\|T\|\leq C$ and
$T\iota_i=T_i$. So the map in (1) is bijective, and $\|T\|=C$.

(2) For $S\in B(F,Y)$ we have $\|\pi_iS\|\leq\|S\|$ for all $i$, and $S$ is determined by its coordinates $\pi_iS$. Conversely let
$S_i\in B(F,E_i)$ with $C=\sup_i\|S_i\|<\infty$. Then $\|S_i(v)\|\leq C\|v\|$ for all $i\in I$ and $v\in F$. So $S(v)=(S_i(v))$ belongs to
$Y$, and $S$ is a bounded operator with $\|S\|\leq C$.
:::

:::{prf:corollary} Quotients of $\ell^1(I)$ and subspaces of $\ell^\infty(I)$
:label: cor-quotients-ell1-sums

Let $X$ be a normed space.

1. Let $X$ be a Banach space, and let $D$ be a dense subset of the closed unit ball of $X$. Then $Q(a)=\sum_{d\in D}a_dd$ defines a
   bounded operator $Q\colon\ell^1(D)\to X$ that maps the open unit ball of $\ell^1(D)$ onto the open unit ball of $X$. So $X$ is
   isometrically isomorphic to the quotient of $\ell^1(D)$ by the kernel of $Q$.
1. Let $D$ be a set of functionals $f\in X^*$ with $\|x\|=\sup_{f\in D}|f(x)|$ for all $x\in X$, for example the closed unit ball of
   $X^*$. Then $x\mapsto(f(x))_{f\in D}$ is a linear isometry of $X$ into $\ell^\infty(D)$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-universal-property-sums`(1) for the operators $\lambda\mapsto\lambda d$ from $\mathbb{F}$ to $X$, the operator $Q$
is well defined and $\|Q\|\leq1$. So $Q$ maps the open unit ball into the open unit ball.

Let $y\in X$ and $\eta>0$. There is $d\in D$ with $\bigl\|y-\|y\|d\bigr\|\leq\eta$. For $y=0$ this is clear, provided that $D$ is not
empty, and for $y\neq0$ we choose $d$ with $\bigl\|\|y\|^{-1}y-d\bigr\|\leq\eta/\|y\|$. The set $D$ is not empty, because it is dense in
the unit ball.

Now let $x\in X$ with $\|x\|<1$, and choose $\varepsilon>0$ with $\|x\|+\varepsilon<1$. Let $x_0=x$. By the previous step there are
successively $d_n\in D$ for $n\geq0$ such that $x_{n+1}=x_n-\|x_n\|d_n$ satisfies $\|x_{n+1}\|\leq2^{-n-1}\varepsilon$. Let $e_d$ be the
element of $\ell^1(D)$ with coordinate $1$ at $d$ and all other coordinates $0$. The series $a=\sum_n\|x_n\|e_{d_n}$ converges absolutely
in $\ell^1(D)$, and $\|a\|_1\leq\|x\|+\varepsilon<1$. Moreover $Q(a)=\sum_n\|x_n\|d_n=\sum_n(x_n-x_{n+1})=x$, because $x_n\to0$.

For $a\in\ell^1(D)$ the norm of $a+\ker Q$ in the quotient is the infimum of $\|b\|_1$ over all $b$ with $Q(b)=Q(a)$. By what we have
proved this infimum is $\|Q(a)\|$.

(2) If $\|x\|=\sup_{f\in D}|f(x)|$ for all $x$, then $\|f\|\leq1$ for all $f\in D$. So the map is defined and is an isometry. The closed
unit ball of $X^*$ has the property by {prf:ref}`cor-norming-functionals`.
:::

If $X$ is separable, there is a countable set $D$ as in (1), and one gets the quotients of $\ell^1$ in {prf:ref}`thm-quotient-ell1`.

:::{prf:proposition} Lipschitz maps into $\ell^\infty$-sums
:label: prop-lipschitz-into-sums

Let $Y$ be the $\ell^\infty$-sum of $(E_i)_{i\in I}$, let $X$ be a pseudometric space, and let $K\geq0$.

1. Let $f_i\colon X\to E_i$, $i\in I$, be $K$-Lipschitz maps, and let $f(a)=(f_i(a))_{i\in I}$ for $a\in X$. If $f(a_0)\in Y$ for one
   point $a_0\in X$, then $f(a)\in Y$ for all $a\in X$.
1. A map $f\colon X\to Y$ is $K$-Lipschitz if and only if $\pi_if\colon X\to E_i$ is $K$-Lipschitz for every $i\in I$. For
   $A\subseteq X$ the same holds for maps that are $K$-Lipschitz on $A$.
:::

:::{prf:proof}
(1) $\|f_i(a)\|\leq\|f_i(a_0)\|+K\,d(a,a_0)\leq\|f(a_0)\|_\infty+K\,d(a,a_0)$ for all $i\in I$. (2) By definition of the norm,
$\|f(a)-f(b)\|_\infty\leq K\,d(a,b)$ holds if and only if $\|\pi_i(f(a))-\pi_i(f(b))\|\leq K\,d(a,b)$ for all $i\in I$.
:::

In particular, for $E_i=\mathbb{R}$, the extension of Lipschitz maps with values in $\ell^\infty(I)$ reduces to the extension of real
functions ({prf:ref}`thm-lipschitz-extension`).

% history

That every separable Banach space is a quotient of $\ell^1$ is due to Banach and Mazur {cite:p}`BanachMazur1933`; see
[](#sec-separability). Köthe proves this case and remarks that the proof works for every Banach space, with a dense subset of the
unit ball as index set, and that every Banach space can be embedded isometrically in a space $\ell^\infty(I)$ (§22,
no. 4 of {cite}`Koethe1969`).

% formalisation-note

In Mathlib, Hölder's inequality, the pairings, and the diagonal operators for families of bilinear and linear maps are in
`Mathlib/Analysis/Normed/Lp/lpHolder.lean` by Jireh Loreaux. The sum of a family in $\ell^1(I,G)$ and the coordinates of Lipschitz
maps are in `Mathlib/Analysis/Normed/Lp/lpSpace.lean` by Heather Macbeth and Jireh Loreaux.
The norm of a diagonal operator, operators into $\ell^\infty$-sums, and the representation
of a Banach space as a quotient of an $\ell^1$-space are linked to Tau Ceti, to the files
`MapCLM.lean`, `Basic.lean`, `BoundedContinuous.lean`, and `Summation.lean` of the directory
`TauCeti/Analysis/Normed/Lp`.
