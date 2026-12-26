(sec-type-cotype-k-convexity)=
# Type, cotype, and $K$-convexity

Random signed sums measure the geometry of a Banach space. A space has type $p$ when the
mean square norm of a sum of vectors with independent random signs is bounded by the $\ell^p$
norm of their norms, and cotype $q$ when it bounds their $\ell^q$ norm
({prf:ref}`def-rademacher-type-cotype`). The Rademacher projection keeps the first-order
Walsh coefficients of a function on a sign cube with values in a Banach space $X$, and $X$ is
$K$-convex when the norms of these projections have a finite supremum $K(X)$
({prf:ref}`def-rademacher-projection`). A Banach space is $K$-convex if
and only if it does not contain the spaces $\ell_1^n$ uniformly, and this holds if and only
if the noise semigroup of the infinite sign cube, tensored with the identity of the space, is a
holomorphic semigroup. These two characterisations are not proved here.

This page gives polynomial bounds for $K(X)$. If the normalised Walsh transform of the
$s$-dimensional cube has norm at most $1/2$ on $L_2(X)$, then $K(X)$ is at most
$9000s\log(6000s^2)$ ({prf:ref}`thm-walsh-k-convexity`). Consequently $K(X)$ is bounded by a
polynomial in the type-$p$ constant of $X$ for each $p>1$ ({prf:ref}`cor-type-k-convexity`),
and, when $X$ has the approximation property, by a polynomial in the product of the cotype
constants of $X$ and of $X^*$ ({prf:ref}`thm-cotype-k-convexity`). The analytic part turns a
uniform bound for the inverses of $I+T_t$, where $(T_t)$ is the noise semigroup, into a bound
for $K(X)$: a sector bound for the semigroup, a coordinatewise convexification, and a
harmonic-measure estimate for the first coefficient of a polynomial. That uniform bound comes
from a calculation with commuting projections ({prf:ref}`lem-pisier-commuting-projections`) or
from an estimate in terms of type ({prf:ref}`prop-maurey-inverse`). The cotype part finds a
Fourier coefficient indexed by a binary matrix of rank at least two, deduces that the Walsh
norms of finite-rank operators decay at a uniform rate, and passes this decay to $X$ through a
compact operator and the approximation property.

On this page Banach spaces are real unless they are called complex, and operators are bounded
linear maps. Logarithms without a base are natural. We write $[N]=\{1,\dots,N\}$, $\mathbb{F}_2$
for the field with two elements, $V_n=\mathbb{F}_2^n$ with the pairing
$u\cdot v=\sum_iu_iv_i\in\mathbb{F}_2$, and $V_0$ for the space with one point. A binary matrix
is a matrix over $\mathbb{F}_2$, and its rank is its rank over $\mathbb{F}_2$.

## Finite $L_2$ spaces and Walsh transforms

:::{prf:definition} Finite $L_p$ spaces
:label: def-finite-lp-spaces

A *finite probability space* is a finite set $\Omega$ with a function
$\mu\colon\Omega\to(0,1]$ such that $\sum_{\omega\in\Omega}\mu(\omega)=1$; for a function $h$
on $\Omega$ with values in a vector space, $\mathbb{E}_\omega h(\omega)=\mathbb{E}h=
\sum_\omega\mu(\omega)h(\omega)$. A finite set carries the uniform probability unless another
one is named. For a normed space $X$, $L_p(\Omega;X)$ is the space of functions
$f\colon\Omega\to X$ with the norm $\|f\|_{L_p}=(\mathbb{E}\|f\|^p)^{1/p}$ for $p\in\{1,2\}$ and
$\|f\|_{L_\infty}=\max_\omega\|f(\omega)\|$, and $\ell_2^m(X)$ is $X^m$ with the norm
$\|(x_i)\|=(\sum_{i=1}^m\|x_i\|^2)^{1/2}$; these are Banach spaces when $X$ is. The
*amplification* of an operator $T\colon G\to F$ to $\Omega$ is the operator
$T_\Omega\colon L_2(\Omega;G)\to L_2(\Omega;F)$, $(T_\Omega f)(\omega)=Tf(\omega)$. The
*sign cube* is $\Omega_m=\{-1,1\}^m$ with the uniform probability; its coordinates
$\varepsilon_1,\dots,\varepsilon_m$ are *independent uniform signs*, and expectations over
several sign vectors are over their product.
:::

:::{prf:lemma} Duality of finite $L_p$ spaces
:label: lem-finite-sum-duality

Let $\Omega$ be a finite probability space and $Y$ a Banach space. For
$\theta\colon\Omega\to Y^*$ let $\Lambda_\theta(f)=\mathbb{E}_\omega\,\theta(\omega)(f(\omega))$.
Then $\theta\mapsto\Lambda_\theta$ is an isometric isomorphism of $L_2(\Omega;Y^*)$ onto
$L_2(\Omega;Y)^*$ and of $L_\infty(\Omega;Y^*)$ onto $L_1(\Omega;Y)^*$, and the norm of
$\Lambda_\theta$ as a functional on $L_\infty(\Omega;Y)$ is $\|\theta\|_{L_1}$. Likewise
$(y_i^*)\mapsto((y_i)\mapsto\sum_iy_i^*(y_i))$ is an isometric isomorphism of $\ell_2^m(Y^*)$
onto $\ell_2^m(Y)^*$.
:::

:::{prf:proof}
A functional $\Lambda$ on $L_p(\Omega;Y)$ equals $\Lambda_\theta$ for
$\theta(\omega)(y)=\mu(\omega)^{-1}\Lambda(y\mathbf{1}_\omega)$, where $y\mathbf{1}_\omega$ is the
function with value $y$ at $\omega$ and $0$ elsewhere, since $f=\sum_\omega
f(\omega)\mathbf{1}_\omega$. For $\eta>0$ choose unit vectors $y_\omega$ with
$\theta(\omega)(y_\omega)$ real and at least $\|\theta(\omega)\|-\eta$. On $L_2$,
$|\Lambda_\theta(f)|\leq\mathbb{E}\|\theta\|\|f\|\leq\|\theta\|_{L_2}\|f\|_{L_2}$ by the
Cauchy–Schwarz inequality, and $f(\omega)=\|\theta(\omega)\|y_\omega$ gives
$\Lambda_\theta(f)\geq\|\theta\|_{L_2}^2-\eta\|\theta\|_{L_1}$ with $\|f\|_{L_2}=\|\theta\|_{L_2}$.
On $L_1$, $|\Lambda_\theta(f)|\leq\max\|\theta\|\,\mathbb{E}\|f\|$, and if $\|\theta(\omega_0)\|$
is the maximum, $f=\mu(\omega_0)^{-1}y_{\omega_0}\mathbf{1}_{\omega_0}$ has $\|f\|_{L_1}=1$ and
$\Lambda_\theta(f)\geq\|\theta(\omega_0)\|-\eta$. On $L_\infty$,
$|\Lambda_\theta(f)|\leq\mathbb{E}\|\theta\|\max\|f\|$, and $f(\omega)=y_\omega$ gives
$\Lambda_\theta(f)\geq\|\theta\|_{L_1}-\eta$. The case of $\ell_2^m$ is the case of $L_2$ with
the counting measure in place of $\mu$, which the same computation covers.
:::

:::{prf:definition} Type and cotype constants
:label: def-rademacher-type-cotype

Let $X$ be a Banach space and $1\leq p\leq2\leq q<\infty$. The *type-$p$ constant* $T_p(X)$
and the *cotype-$q$ constant* $C_q(X)$ are the least constants in $[0,\infty]$ such that

$$
\Bigl(\mathbb{E}\Bigl\|\sum_{i=1}^n\varepsilon_ix_i\Bigr\|^2\Bigr)^{1/2}
\leq T_p(X)\Bigl(\sum_{i=1}^n\|x_i\|^p\Bigr)^{1/p}
$$

and

$$
\Bigl(\sum_{i=1}^n\|x_i\|^q\Bigr)^{1/q}
\leq C_q(X)\Bigl(\mathbb{E}\Bigl\|\sum_{i=1}^n\varepsilon_ix_i\Bigr\|^2\Bigr)^{1/2}
$$

for all $n\geq1$ and $x_1,\dots,x_n\in X$, the expectations being over independent uniform signs;
$X$ has *type $p$* if $T_p(X)<\infty$ and *cotype $q$* if $C_q(X)<\infty$. For an integer $m\geq1$, the *cotype constant of length
$m$*, $c_m(X)$, is the least constant such that

$$
\Bigl(\sum_{i=1}^m\|x_i\|^2\Bigr)^{1/2}\leq
c_m(X)\Bigl(\mathbb{E}\Bigl\|\sum_{i=1}^m\varepsilon_ix_i\Bigr\|^2\Bigr)^{1/2}
$$

for all $x_1,\dots,x_m\in X$.
:::

:::{prf:lemma}
:label: lem-type-cotype-basic

Let $X$ be a nonzero Banach space, $\Omega$ a finite probability space,
$1\leq p\leq2\leq q<\infty$, and $m\geq1$. Then:

1. $T_p(X)\geq1$ and $C_q(X)\geq1$;
2. $c_m(X)\leq C_q(X)m^{1/2-1/q}$;
3. $T_p(L_2(\Omega;X))\leq T_p(X)$, $c_m(L_2(\Omega;X))\leq c_m(X)$, and
   $c_m(L_2(\Omega;X)^*)\leq c_m(X^*)$.

:::

:::{prf:proof}
For one nonzero vector both defining inequalities are equalities with constant one, so
$T_p(X)\geq1$ and $C_q(X)\geq1$. By Hölder's inequality,

$$
\Bigl(\sum_{i=1}^m\|x_i\|^2\Bigr)^{1/2}\leq m^{1/2-1/q}\Bigl(\sum_{i=1}^m\|x_i\|^q\Bigr)^{1/q},
$$

which gives (2). For (3), let
$f_1,\dots,f_n\in L_2(\Omega;X)$. Applying the type inequality at each $\omega$ and then the
triangle inequality in $L_{2/p}(\Omega)$, where $2/p\geq1$,

$$
\begin{aligned}
\mathbb{E}_\varepsilon\Bigl\|\sum_i\varepsilon_if_i\Bigr\|_{L_2}^2
&=\mathbb{E}_\omega\mathbb{E}_\varepsilon\Bigl\|\sum_i\varepsilon_if_i(\omega)\Bigr\|^2
\leq T_p(X)^2\,\mathbb{E}_\omega\Bigl(\sum_i\|f_i(\omega)\|^p\Bigr)^{2/p}\\
&\leq T_p(X)^2\Bigl(\sum_i\bigl(\mathbb{E}\|f_i\|^2\bigr)^{p/2}\Bigr)^{2/p}.
\end{aligned}
$$

Squaring the inequality that defines $c_m(X)$ at each $\omega$ and averaging, we get the
inequality $c_m(L_2(\Omega;X))\leq c_m(X)$. By {prf:ref}`lem-finite-sum-duality`, the dual
$L_2(\Omega;X)^*$ is isometrically isomorphic to $L_2(\Omega;X^*)$, so the last inequality is
the second one for $X^*$.
:::

:::{prf:definition} Rademacher projection and $K$-convexity
:label: def-rademacher-projection

Let $N\geq1$ and $[N]=\{1,\dots,N\}$. For $A\subseteq[N]$ the *Walsh function* $\chi_A$ on $\Omega_N$ is
$\chi_A(\varepsilon)=\prod_{j\in A}\varepsilon_j$, and for a function $f$ on $\Omega_N$ with values
in a vector space, $\widehat f(A)=\mathbb{E}_\varepsilon\chi_A(\varepsilon)f(\varepsilon)$. For a
Banach space $X$, the *Rademacher projection* on $L_2(\Omega_N;X)$ is
$P_1^{(N)}f=\sum_{j=1}^N\widehat f(\{j\})\chi_{\{j\}}$, and
$K(X)=\sup_{N\geq1}\|P_1^{(N)}\|\in[0,\infty]$. The space $X$ is *$K$-convex* if
$K(X)<\infty$.
:::

:::{prf:definition} Walsh norms
:label: def-walsh-norms

Let $\mathbb{F}_2$ be the field with two elements. For $n\geq0$ let $V_n=\mathbb{F}_2^n$, with the
uniform probability and the pairing $u\cdot v=\sum_iu_iv_i\in\mathbb{F}_2$, where $V_0$ has one
point. Let $T\colon G\to F$ be an operator between Banach spaces and $n\geq0$. The *normalised
Walsh transform* of $T$ is the operator $W_n^T\colon L_2(V_n;G)\to L_2(V_n;F)$,

$$
(W_n^Tx)(v)=\mathbb{E}_{u\in V_n}(-1)^{u\cdot v}\,Tx(u),
$$

and $w_n(T)=\|W_n^T\|$. For a Banach space $X$ we write $W_n=W_n^{I_X}$ and $w_n(X)=w_n(I_X)$.
:::

:::{prf:lemma} Properties of the Walsh norms
:label: lem-walsh-norms-basic

Let $T,S\colon G\to F$, $A\colon G_0\to G$, and $C\colon F\to F_0$ be operators between Banach
spaces, $X$ a Banach space, $\Omega$ a finite probability space, and $n,j\geq0$. Then:

1. $2^{-n/2}\|T\|\leq w_n(T)\leq\|T\|$, and $w_0(T)=\|T\|$;
2. $w_{n+j}(T)\leq w_n(T)$ and $w_{n+j}(X)\leq w_n(X)w_j(X)$;
3. $w_n(T_\Omega)=w_n(T)$; in particular $w_n(L_2(\Omega;X))=w_n(X)$;
4. $|w_n(T)-w_n(S)|\leq\|T-S\|$ and $w_n(CTA)\leq\|C\|\,w_n(T)\,\|A\|$;
5. $w_n(T)$ is the supremum of
   $|\mathbb{E}_{u,v\in V_n}(-1)^{u\cdot v}y_v(Tx_u)|$ over $x\in L_2(V_n;G)$ and
   $y\in L_2(V_n;F^*)$ of norm at most one, where $x_u=x(u)$ and $y_v=y(v)$;
6. if $T$ has finite rank, there is $D_T<\infty$ such that $w_n(T)\leq D_T2^{-n/2}$ for all
   $n\geq0$.
:::

:::{prf:proof}
(1) By the triangle and Cauchy–Schwarz inequalities,
$\|(W_n^Tx)(v)\|\leq\|T\|\,\mathbb{E}_u\|x(u)\|\leq\|T\|\,\|x\|_{L_2}$ for every $v$. For $g\in G$,
the function $x$ equal to $2^{n/2}g$ at $0$ and to $0$ elsewhere has $\|x\|_{L_2}=\|g\|$ and
$W_n^Tx$ is constant with value $2^{-n/2}Tg$. For $n=0$, $W_0^T=T$.

(3) Identify $L_2(V_n;L_2(\Omega;G))$ with $L_2(V_n\times\Omega;G)$. Then $W_n^{T_\Omega}$
applies $W_n^T$ to $x(\cdot,\omega)$ for each $\omega$, so
$\|W_n^{T_\Omega}x\|^2=\mathbb{E}_\omega\|W_n^Tx(\cdot,\omega)\|^2\leq w_n(T)^2\|x\|^2$; functions
constant in $\omega$ give the reverse inequality. The second assertion is the case
$T=I_X$, since $(I_X)_\Omega$ is the identity of $L_2(\Omega;X)$.

(2) Write $V_{n+j}=V_n\times V_j$ and, for $x\in L_2(V_{n+j};G)$, let
$y(v,u')=(W_n^Tx(\cdot,u'))(v)$. As in (3), $\|y\|_{L_2}\leq w_n(T)\|x\|_{L_2}$, and
$(W_{n+j}^Tx)(v,\cdot)=W_j^{I_F}(y(v,\cdot))$. Since $w_j(F)\leq1$ by (1), squaring and
averaging over $v$ gives $\|W_{n+j}^Tx\|\leq\|y\|\leq w_n(T)\|x\|$. For $T=I_X$ the factor
$w_j(F)$ is $w_j(X)$, which gives the second inequality.

(4) $W_n^T-W_n^S=W_n^{T-S}$ has norm at most $\|T-S\|$ by (1). The transform of $CTA$ is
$W_n^{CTA}=C_{V_n}W_n^TA_{V_n}$, with $C_{V_n}$ and $A_{V_n}$ acting pointwise and of norms at
most $\|C\|$ and $\|A\|$.

(5) By {prf:ref}`lem-finite-sum-duality` and {prf:ref}`cor-norming-functionals`, the norm
of $z\in L_2(V_n;F)$ is the supremum of $|\mathbb{E}_vy_v(z(v))|$ over $y$ in the unit ball of
$L_2(V_n;F^*)$. For $z=W_n^Tx$ this expression is
$\mathbb{E}_{u,v}(-1)^{u\cdot v}y_v(Tx_u)$.

(6) First let $H$ be $\mathbb{R}^k$ with the Euclidean norm. Since
$\mathbb{E}_v(-1)^{w\cdot v}$ is $1$ for $w=0$ and $0$ otherwise,

$$
\|W_nx\|_{L_2}^2=\mathbb{E}_v\mathbb{E}_{u,u'}(-1)^{(u+u')\cdot v}\langle x(u),x(u')\rangle
=2^{-n}\mathbb{E}_u\|x(u)\|^2,
$$

so $w_n(H)=2^{-n/2}$. If $T\neq0$ has finite rank, its range $R$ has a linear bijection
$\Phi\colon R\to H$ for some $k$, bounded with bounded inverse by
{prf:ref}`thm-finite-dimensional-norms`. Then $T=(\iota\Phi^{-1})I_H(\Phi T)$, where
$\iota$ is the inclusion of $R$ into $F$, and (4) gives (6) with
$D_T=\|\Phi^{-1}\|\,\|\Phi T\|$; for $T=0$ take $D_T=0$.
:::

## The noise semigroup and $K$-convexity

:::{prf:definition} Complexification
:label: def-complexification

The *complexification* of a real Banach space $X$ is $X_{\mathbb{C}}=X\times X$, whose
elements are written $x+iy$, with $(a+ib)(x+iy)=(ax-by)+i(bx+ay)$ and the norm

$$
\|x+iy\|=\Bigl(2\int_0^{2\pi}\|x\cos\vartheta-y\sin\vartheta\|^2\,\frac{d\vartheta}{2\pi}\Bigr)^{1/2}.
$$

The complexification of an operator $S$ between real Banach spaces is
$S_{\mathbb{C}}(x+iy)=Sx+iSy$.
:::

:::{prf:lemma}
:label: lem-complexification

Let $X$ and $Y$ be real Banach spaces. Then $X_{\mathbb{C}}$ is a complex Banach space,
$\|x+i0\|=\|x\|$, and $\max\{\|x\|,\|y\|\}\leq\|x+iy\|\leq\|x\|+\|y\|$. For an operator
$S\colon X\to Y$, $\|S_{\mathbb{C}}\|=\|S\|$. For a finite probability space $\Omega$, the map
$f+ig\mapsto(\omega\mapsto f(\omega)+ig(\omega))$ is an isometric isomorphism of
$L_2(\Omega;X)_{\mathbb{C}}$ onto $L_2(\Omega;X_{\mathbb{C}})$, under which
$(S_\Omega)_{\mathbb{C}}$ becomes $(S_{\mathbb{C}})_\Omega$.
:::

:::{prf:proof}
The norm is the norm in $L_2(d\vartheta/\pi)$ of $\vartheta\mapsto\|x\cos\vartheta-y\sin\vartheta\|$,
so it satisfies the triangle inequality and is homogeneous for real scalars. Since
$e^{i\varphi}(x+iy)=x'+iy'$ with $x'\cos\vartheta-y'\sin\vartheta=x\cos(\vartheta+\varphi)-
y\sin(\vartheta+\varphi)$, periodicity gives $\|e^{i\varphi}z\|=\|z\|$, hence homogeneity for
complex scalars. Also $\|x+i0\|^2=2\|x\|^2\int\cos^2\vartheta\,d\vartheta/2\pi=\|x\|^2$, and the
substitution $\vartheta\mapsto-\vartheta$ gives $\|x-iy\|=\|x+iy\|$. Hence
$\|x\|=\|\tfrac12((x+iy)+(x-iy))\|\leq\|x+iy\|$, and applying this to $-i(x+iy)=y-ix$ gives
$\|y\|\leq\|x+iy\|$; the triangle inequality gives $\|x+iy\|\leq\|x\|+\|y\|$. So the norm is
definite and complete. Integrating $\|S(x\cos\vartheta-y\sin\vartheta)\|^2\leq
\|S\|^2\|x\cos\vartheta-y\sin\vartheta\|^2$ gives $\|S_{\mathbb{C}}\|\leq\|S\|$, and restriction
to $X$ gives the reverse inequality. Finally, exchanging the integral with the finite
expectation, $\|f+ig\|^2=\mathbb{E}_\omega\|f(\omega)+ig(\omega)\|^2$, and both
$(S_\Omega)_{\mathbb{C}}$ and $(S_{\mathbb{C}})_\Omega$ send $f+ig$ to $Sf+iSg$ pointwise.
:::

We use the same symbol for an operator on $L_2(\Omega_N;X)$ defined by a formula and for its
complexification, which by {prf:ref}`lem-complexification` is the operator on
$L_2(\Omega_N;X_{\mathbb{C}})$ given by the same formula and has the same norm.

:::{prf:definition} Noise operators
:label: def-noise-operators

Let $Z$ be a real or complex Banach space and $N\geq1$. On $L_2(\Omega_N;Z)$ let $E_j$ average
in the $j$-th coordinate, $(E_jf)(\varepsilon)=\frac12(f(\varepsilon)+f(\varepsilon^{(j)}))$ where
$\varepsilon^{(j)}$ is $\varepsilon$ with its $j$-th coordinate negated, and let
$\Pi_kf=\sum_{|A|=k}\widehat f(A)\chi_A$ for $0\leq k\leq N$. For scalars $\rho$ and
$\rho_1,\dots,\rho_N$ set

$$
P_{N,\rho}f=\sum_{A\subseteq[N]}\rho^{|A|}\widehat f(A)\chi_A,\qquad
\mathcal{P}_N(\rho_1,\dots,\rho_N)=\prod_{j=1}^N\bigl(E_j+\rho_j(I-E_j)\bigr),
$$

and $T_z^{(N)}=P_{N,e^{-z}}$ for $z\in\mathbb{C}$ (for real $z$ if $Z$ is real); $(T_t^{(N)})_{t\geq0}$
is the *noise semigroup*. For a real Banach space $X$, let

$$
\kappa(X)=\sup_{N\geq1,\,t\geq0}\Bigl\|\sum_{k=0}^N\frac1{1+e^{-tk}}\,\Pi_k\Bigr\|,
$$

the norms being taken on $L_2(\Omega_N;X)$.
:::

:::{prf:lemma}
:label: lem-noise-basic

Let $Z$ be a real or complex Banach space and $N\geq1$, and consider operators on
$L_2(\Omega_N;Z)$.

1. Every $f$ equals $\sum_A\widehat f(A)\chi_A$. The $\Pi_k$ are projections with
   $\sum_k\Pi_k=I$ and $\Pi_k\Pi_l=0$ for $k\neq l$. The $E_j$ are commuting contractive
   projections, $E_j(\chi_Az)=\chi_Az$ if $j\notin A$ and $E_j(\chi_Az)=0$ if $j\in A$.
2. $\mathcal{P}_N(\rho_1,\dots,\rho_N)(\chi_Az)=(\prod_{j\in A}\rho_j)\chi_Az$; so
   $\mathcal{P}_N(\rho,\dots,\rho)=P_{N,\rho}$ and
   $T_t^{(N)}=\prod_j(e^{-t}I+(1-e^{-t})E_j)=\sum_ke^{-tk}\Pi_k$.
3. Let $(R_jf)(\varepsilon)=f(\varepsilon^{(j)})$. Then $R_j$ is an isometry commuting with every
   $E_k$, and replacing $\rho_j$ by $-\rho_j$ in $\mathcal{P}_N$ composes it with $R_j$.
4. $\|P_{N,\rho}\|\leq1$ for real $\rho\in[-1,1]$, and for $t\geq0$, $T_t^{(N)}$ is a convex
   combination of the commuting contractive projections $E_A=\prod_{j\in A}E_j$, $A\subseteq[N]$.
5. For $t\geq0$, $I+T_t^{(N)}$ is invertible with inverse $\sum_k(1+e^{-tk})^{-1}\Pi_k$, and
   $\sup_{t\geq0}\|(I+T_t^{(N)})^{-1}\|\geq1$ if $Z\neq0$. In particular, for a real Banach space $X$,
   $\kappa(X)=\sup_{N\geq1,\,t\geq0}\|(I+T_t^{(N)})^{-1}\|$, and $\kappa(X)\geq1$ if $X\neq0$.
:::

:::{prf:proof}
(1) $\mathbb{E}\chi_A\chi_B=\mathbb{E}\chi_{A\triangle B}$ is $1$ if $A=B$ and $0$ otherwise, so
the $2^N$ functions $\chi_A$ are a basis of the scalar functions on $\Omega_N$, and the
indicator function of a point $\varepsilon_0$ is
$\mathbf{1}_{\varepsilon_0}=\sum_A2^{-N}\chi_A(\varepsilon_0)\chi_A$. Hence

$$
f=\sum_{\varepsilon_0}f(\varepsilon_0)\mathbf{1}_{\varepsilon_0}=\sum_A\widehat f(A)\chi_A,
$$

and
$\widehat{\chi_Bz}(A)$ is $z$ for $A=B$ and $0$ otherwise, which gives the properties of the
$\Pi_k$. The formula for $E_j(\chi_Az)$ follows from $\chi_A(\varepsilon^{(j)})=\pm\chi_A(\varepsilon)$
with the sign $-$ exactly when $j\in A$; the $E_j$ are therefore commuting projections, and
they are contractive since $f\mapsto f(\varepsilon^{(j)})$ is an isometry.
(2) Each factor multiplies $\chi_Az$ by $\rho_j$ if $j\in A$ and by $1$ otherwise.
(3) $R_j(\chi_Az)=-\chi_Az$ if $j\in A$ and $\chi_Az$ otherwise, so $E_j-\rho_j(I-E_j)=
(E_j+\rho_j(I-E_j))R_j$, and all these operators are diagonal in the expansion of (1).
(4) For $\rho\in[0,1]$, $P_{N,\rho}=\prod_j(\rho I+(1-\rho)E_j)$ is a product of convex
combinations of contractions; for $\rho<0$, $P_{N,\rho}=P_{N,|\rho|}R_1\cdots R_N$ by (3).
Expanding the product in (2) gives $T_t^{(N)}=\sum_Ae^{-t(N-|A|)}(1-e^{-t})^{|A|}E_A$, with
nonnegative weights of sum one.
(5) The inverse follows from (1) and (2). If $Z\neq0$ and $z\neq0$, the function
$\chi_{\{1\}}z$ is sent to $(1+e^{-t})^{-1}\chi_{\{1\}}z$, whose norm tends to $\|\chi_{\{1\}}z\|$
as $t\to\infty$.
:::

:::{prf:lemma} Powers of $I-T_t$
:label: lem-pisier-commuting-projections

Let $X$ be a real Banach space, $B\geq1$, and $\alpha<1$. Suppose that for all $N,n\geq1$ and all
families $(y_u)_{u\in V_n}$ in $Y_N=L_2(\Omega_N;X)$,

$$
\Bigl\|v\mapsto\sum_{u\in V_n}(-1)^{u\cdot v}y_u\Bigr\|_{L_2(V_n;Y_N)}\leq B\,2^{\alpha n}\max_u\|y_u\|.
$$

Then $\|(I-T_t^{(N)})^n\|\leq Bb^n$ on $Y_N$ for all $N\geq1$, $t\geq0$, and $n\geq0$, where
$b=(2+2^{\alpha+1})/3$.
:::

:::{prf:proof}
The case $n=0$ holds since $B\geq1$, and for $t=0$ the operator $I-T_0^{(N)}$ is zero; let
$n\geq1$ and $t>0$. Let $\Gamma=\{0,1\}^N$ with the product probability in which each coordinate
is $1$ with probability $1-e^{-t}$, and let $\pi(\omega)=\prod_{j:\omega_j=1}E_j$. By
{prf:ref}`lem-noise-basic`, $\mathbb{E}_\omega\pi(\omega)=\prod_j(e^{-t}I+(1-e^{-t})E_j)=
T_t^{(N)}$, which we write $T$. Take independent $\omega^1,\dots,\omega^n\in\Gamma$ and put
$\pi_i=\pi(\omega^i)$; these are commuting contractive projections. For a sign vector
$\varepsilon\in\Omega_n$ let $A^\pm=\{i:\varepsilon_i=\pm1\}$, and fix $y\in Y_N$. Expanding,
$\prod_i(I+\varepsilon_i\pi_i)y=\sum_{A\subseteq[n]}\chi_A(\varepsilon)\pi_Ay$ with
$\pi_A=\prod_{i\in A}\pi_i$; identifying $\varepsilon$ with $v\in V_n$ by
$\varepsilon_i=(-1)^{v_i}$, the hypothesis gives

$$
\mathbb{E}_\varepsilon\Bigl\|\prod_i(I+\varepsilon_i\pi_i)y\Bigr\|
\leq B2^{\alpha n}\max_A\|\pi_Ay\|\leq B2^{\alpha n}\|y\|.
$$

Since $\pi_i(I+\pi_i)=2\pi_i$ and $\|\prod_{i\in A^+}(-\pi_i)\|\leq1$,

$$
\Bigl\|\prod_i(I+\varepsilon_i\pi_i)y\Bigr\|\geq
\Bigl\|\prod_{i\in A^+}(-2\pi_i)\prod_{i\in A^-}(I-\pi_i)y\Bigr\|.
$$

Average over the $\omega^i$ and then over $\varepsilon$, moving the expectations inside the norm by
the triangle inequality. By independence the inner average is
$(-2T)^{|A^+|}(I-T)^{|A^-|}y$, and the average of this over $\varepsilon$ is
$((-2T+I-T)/2)^ny=2^{-n}(I-3T)^ny$. Hence $\|(I-3T)^n\|\leq B2^{(\alpha+1)n}$ for every $n\geq0$.
Since $3^n(I-T)^n=(2I+(I-3T))^n=\sum_k\binom nk2^{n-k}(I-3T)^k$,

$$
\|(I-T)^n\|\leq3^{-n}\sum_{k=0}^n\binom nk2^{n-k}B2^{(\alpha+1)k}=B\Bigl(\frac{2+2^{\alpha+1}}3\Bigr)^n,
$$

which is the claim.
:::

:::{prf:lemma} A sector bound for the noise semigroup
:label: lem-noise-sector

Let $X$ be a nonzero real Banach space with $\kappa=\kappa(X)<\infty$, and put $C=\pi\kappa$ and
$\phi=\frac12\arctan(1/(2C))$. Then $\phi\geq1/(8C)$, and $\|T_z^{(N)}\|\leq30C^2$ on
$L_2(\Omega_N;X_{\mathbb{C}})$ for every $N\geq1$ and every complex $z\neq0$ with
$|\arg z|\leq\phi$.
:::

:::{prf:proof}
Fix $N$ and work on $L_2(\Omega_N;X_{\mathbb{C}})$, where $\|(I+T_t)^{-1}\|\leq\kappa$ for
$t\geq0$ by {prf:ref}`lem-complexification`; here $T_z=T_z^{(N)}$. By
{prf:ref}`lem-noise-basic`, $T_z=\sum_ke^{-zk}\Pi_k$, and for complex $\lambda$ outside
$\{0,-1,\dots,-N\}$ we put $R(\lambda)=\sum_k(\lambda+k)^{-1}\Pi_k$, the inverse of
$\lambda I-A$ for $A=-\sum_kk\Pi_k$. Also $\kappa\geq1$ by {prf:ref}`lem-noise-basic`, so
$C\geq\pi$.

Let $\eta\neq0$ real and $t=\pi/|\eta|$, so that $e^{-i\eta t}=-1$. Let $J=\sum_kc_k\Pi_k$ with
$c_k=\int_0^te^{-i\eta u}e^{-ku}\,du$. For $x$ and a functional $\psi$ of norm at most one,
$\psi(Jx)=\int_0^te^{-i\eta u}\psi(T_ux)\,du$, so $\|J\|\leq t$. Since
$c_k=(1+e^{-kt})/(i\eta+k)$, we have $R(i\eta)=(I+T_t)^{-1}J$ and
$\|R(i\eta)\|\leq\kappa t=C/|\eta|$. For real $r$ with $|r|\leq|\eta|/(2C)$,
$R(r+i\eta)=R(i\eta)(I+rR(i\eta))^{-1}$, as both sides are diagonal with the same entries, and
the Neumann series gives $\|R(r+i\eta)\|\leq2C/|\eta|$. For $\lambda=r+i\eta$ with $r>0$,
$R(\lambda)=\int_0^\infty e^{-\lambda u}T_u\,du$ in the same weak sense, so
$\|R(\lambda)\|\leq1/r$. Put $\theta=\arctan(1/(2C))$ and let $\lambda=r+i\eta\neq0$ with
$|\arg\lambda|\leq\pi/2+\theta$. If $r\geq|\eta|/(2C)$, then $r>0$ and
$|\lambda|\leq(1+2C)r\leq4Cr$; if $|r|\leq|\eta|/(2C)$, then $|\lambda|\leq2|\eta|$; and
$r<-|\eta|/(2C)$ would give $|\arg\lambda|>\pi/2+\theta$. In all cases

$$
\|R(\lambda)\|\leq\frac{4C}{|\lambda|}\qquad(\lambda\neq0,\ |\arg\lambda|\leq\pi/2+\theta).
$$

Let $z\neq0$ with $|\arg z|\leq\theta/2=\phi$. Let $\Gamma$ be the path that comes from infinity
along the ray of argument $-(\pi/2+\theta)$ to the circle of radius $1/|z|$, follows this circle
counterclockwise through the positive real axis to the argument $\pi/2+\theta$, and leaves to
infinity along the ray of that argument. For $\lambda$ on the rays, or on the arcs of radius
$\rho$ that join them on the left, $\arg(z\lambda)$ lies in
$[\pi/2+\theta/2,3\pi/2-\theta/2]$ up to sign, so $|e^{z\lambda}|\leq e^{-|z||\lambda|\sin(\theta/2)}$.
For $k\geq0$, Cauchy's integral formula on the region bounded by $\Gamma$ cut at radius $\rho$
and the left arc of radius $\rho$, whose contribution tends to $0$ as $\rho\to\infty$, gives
$\frac1{2\pi i}\int_\Gamma e^{z\lambda}(\lambda+k)^{-1}\,d\lambda=e^{-zk}$, since $-k$ lies
inside. Hence $\psi(T_zx)=\frac1{2\pi i}\int_\Gamma e^{z\lambda}\psi(R(\lambda)x)\,d\lambda$. On
the rays, with $\lambda=v e^{\pm i(\pi/2+\theta)}$,

$$
\frac1{2\pi}\cdot2\int_{1/|z|}^\infty e^{-v|z|\sin(\theta/2)}\frac{4C}v\,dv
\leq\frac{4C}\pi\int_1^\infty e^{-w\sin(\theta/2)}\,dw\leq\frac{4C}{\pi\sin(\theta/2)},
$$

which is at most $16C^2$ because $\sin(\theta/2)\geq\theta/\pi$ and $\theta\geq1/(4C)$, as
$\arctan s\geq s/2$ for $0\leq s\leq1$. On the arc $|e^{z\lambda}|\leq e$, $\|R(\lambda)\|\leq4C|z|$ and the length is at
most $2\pi/|z|$, which contributes at most $4eC$. So $\|T_z\|\leq16C^2+4eC\leq30C^2$, as
$C\geq\pi$. Finally $\phi=\theta/2\geq1/(8C)$.
:::

:::{prf:lemma} Noise operators with several complex parameters
:label: lem-noise-rectangle

Let $Z$ be a complex Banach space, $M\geq1$, and $0<\phi<\pi/2$, and suppose that
$\|T_z^{(N)}\|\leq M$ on $L_2(\Omega_N;Z)$ for every $N\geq1$ and every $z\neq0$ with
$|\arg z|\leq\phi$. Let $0<a\leq\min\{\phi,\pi/4\}$ and $\delta=e^{-1}\sin a$. Then
$\|\mathcal{P}_N(\rho_1,\dots,\rho_N)\|\leq M^2$ for every $N\geq1$ and all complex
$\rho_1,\dots,\rho_N$ with $|\rho_j|\leq\delta$.
:::

:::{prf:proof}
Put $w=e^{-1+ia}=e^{-(1-ia)}$. The arguments of $1\mp ia$ have modulus $\arctan a<a\leq\phi$.
Suppose first that each $\rho_j$ is one of $w,\overline w,-w,-\overline w$. By
{prf:ref}`lem-noise-basic`(3) we may remove the signs, which changes the operator by an
isometry. Let $\mathcal{I}$ and $\mathcal{J}$ be the sets of coordinates with $\rho_j=w$ and
$\rho_j=\overline w$. The operator is then the product of $\prod_{j\in\mathcal{I}}(E_j+w(I-E_j))$
and $\prod_{j\in\mathcal{J}}(E_j+\overline w(I-E_j))$. Identifying $L_2(\Omega_N;Z)$ with
$L_2(\Omega_{[N]\setminus\mathcal{I}};L_2(\Omega_{\mathcal{I}};Z))$, the first factor is the
amplification of $T_{1-ia}^{(|\mathcal{I}|)}$, of norm at most $M$, or the identity if
$\mathcal{I}$ is empty; the same holds for the
second with $1+ia$. So these vertex operators have norm at most $M^2$.

The four numbers $\pm w,\pm\overline w$ are the vertices of the rectangle

$$
[-e^{-1}\cos a,e^{-1}\cos a]+i[-e^{-1}\sin a,e^{-1}\sin a],
$$

which contains the disc of radius $\delta$ because $\sin a\leq\cos a$. Write each $\rho_j$ as a
convex combination $\sum_\nu p_{j,\nu}\nu$ of the vertices. Since $\mathcal{P}_N$ is affine in
each variable,

$$
\mathcal{P}_N(\rho_1,\dots,\rho_N)=\sum_{\nu_1,\dots,\nu_N}p_{1,\nu_1}\cdots
p_{N,\nu_N}\mathcal{P}_N(\nu_1,\dots,\nu_N),
$$

a convex combination of vertex operators.
:::

:::{prf:lemma} The first coefficient of a polynomial
:label: lem-derivative-logarithm

Let $Z$ be a complex Banach space, let $B\geq1$, and let $F$ be a polynomial with coefficients
$c_0,\dots,c_d$ in $Z$, that is, $F(z)=\sum_{k=0}^dc_kz^k$. Suppose that $\|F(z)\|\leq B$ for $|z|\leq1$ and that $\|F(x)\|\leq1$ for
$-1\leq x\leq1$. Then $\|c_1\|\leq2e\max\{1,\log B\}$.
:::

:::{prf:proof}
The proof bounds $\log|F|$ by a multiple of a harmonic function on a half disc.
Let $\psi\in Z^*$ have norm at most one and $f=\psi\circ F$, a scalar polynomial with the same
two bounds. Let $D^+=\{z:|z|<1,\ \operatorname{Im}z>0\}$. For $z$ in the closure of $D^+$
other than $\pm1$, $\zeta=(1+z)/(1-z)$ has nonnegative real and imaginary parts, so
$h(z)=\frac2\pi\operatorname{Arg}\zeta\in[0,1]$ is the real part of the function
$H(z)=-\frac{2i}\pi\operatorname{Log}\zeta$, holomorphic on $D^+$ and continuous on its closure
without $\pm1$. On $(-1,1)$, $\zeta>0$ and $h=0$; on the upper half of the unit circle, $\zeta$ is
imaginary with positive imaginary part and $h=1$. Let $G=f\,e^{-(\log B)H}$, so $|G|=|f|B^{-h}$ is
at most $B$ everywhere and at most $1$ on the boundary of $D^+$ without $\pm1$. For $\epsilon>0$
let $q_\epsilon(z)=\exp(\epsilon\operatorname{Log}((1-z^2)/2))$; this is defined because $1-z^2$
is not a nonpositive real number for $z$ in the closure of $D^+$ other than $\pm1$, and
$|q_\epsilon|\leq1$ there since $|1-z^2|\leq2$. Then $Gq_\epsilon$ extends continuously by $0$ at
$\pm1$, and the maximum modulus principle gives $|Gq_\epsilon|\leq1$ on $D^+$; letting
$\epsilon\to0$ gives $|f(z)|\leq B^{h(z)}$ on $D^+$. For $z=x+iy\in D^+$ with $|z|\leq1/2$,
$\zeta=(1-|z|^2+2iy)/|1-z|^2$, so $h(z)=\frac2\pi\arctan\frac{2y}{1-|z|^2}\leq
\frac{16}{3\pi}y\leq2y$. Applying this to the polynomial $\overline{f(\overline z)}$ gives
$|f(z)|\leq B^{2|\operatorname{Im}z|}$ for $|z|\leq1/2$, also on the real axis. Let
$L=\max\{1,\log B\}$ and $r=1/(2L)$. On the circle of radius $r$, $|f|\leq e^{2r\log B}\leq e$,
and $\psi(c_1)=\frac1{2\pi r}\int_0^{2\pi}f(re^{i\vartheta})e^{-i\vartheta}\,d\vartheta$, so
$|\psi(c_1)|\leq e/r=2eL$. {prf:ref}`cor-norming-functionals` gives the bound for
$\|c_1\|$.
:::

:::{prf:proposition} $K$-convexity from the inverses of $I+T_t$
:label: prop-k-convexity-from-resolvents

Let $X$ be a nonzero real Banach space with $\kappa=\kappa(X)<\infty$. Then
$K(X)\leq64e^2\pi\kappa\log(30\pi^2\kappa^2)$.
:::

:::{prf:proof}
Let $C=\pi\kappa$ and $M=30C^2$. By {prf:ref}`lem-noise-sector` the hypothesis of
{prf:ref}`lem-noise-rectangle` holds on $Z=X_{\mathbb{C}}$ with this $M$ and
$\phi=\frac12\arctan(1/(2C))\geq1/(8C)$. Take $a=1/(8C)\leq\pi/4$; then
$\delta=e^{-1}\sin a\geq1/(16eC)$, since $\sin a\geq2a/\pi$. Fix $N$ and let $F(z)=P_{N,\delta z}$,
a polynomial in $z$ with coefficients in the complex Banach space of operators on
$L_2(\Omega_N;X_{\mathbb{C}})$, whose coefficient of $z$ is $\delta P_1^{(N)}$. For $|z|\leq1$,
{prf:ref}`lem-noise-basic` and {prf:ref}`lem-noise-rectangle` give $\|F(z)\|\leq M^2$; for real
$x\in[-1,1]$, $\|F(x)\|\leq1$ by {prf:ref}`lem-noise-basic`(4). Since $\log(M^2)\geq1$,
{prf:ref}`lem-derivative-logarithm` gives $\delta\|P_1^{(N)}\|\leq2e\log(M^2)=4e\log(30C^2)$, so
$\|P_1^{(N)}\|\leq64e^2C\log(30C^2)$. The norm on $L_2(\Omega_N;X)$ is the same by
{prf:ref}`lem-complexification`; take the supremum over $N$.
:::

:::{prf:theorem} $K$-convexity from one Walsh norm
:label: thm-walsh-k-convexity

Let $X$ be a real Banach space and $s\geq2$ an integer with $w_s(X)\leq1/2$. Then
$K(X)\leq9000s\log(6000s^2)$.
:::

:::{prf:proof}
If $X=0$ then $K(X)=0$; let $X\neq0$. Write $n=\ell s+r$ with $0\leq r<s$. By
{prf:ref}`lem-walsh-norms-basic`(1)–(3), $w_n(L_2(\Omega_N;X))=w_n(X)\leq w_s(X)^\ell\leq
2^{-\ell}\leq2\cdot2^{-n/s}$. For a family $(y_u)_{u\in V_n}$ in $Y_N=L_2(\Omega_N;X)$, the function
$v\mapsto\sum_u(-1)^{u\cdot v}y_u$ is $2^nW_ny$, so its norm is at most
$2^nw_n(Y_N)\|y\|_{L_2}\leq2\cdot2^{(1-1/s)n}\max_u\|y_u\|$. {prf:ref}`lem-pisier-commuting-projections`
with $B=2$ and $\alpha=1-1/s$ gives $\|(I-T_t^{(N)})^n\|\leq2b^n$ with $b=(2+4\cdot2^{-1/s})/3$.
Since $1-e^{-x}\geq x/2$ for $0\leq x\leq1$, $2-b=\frac43(1-2^{-1/s})\geq\frac{2\log2}{3s}$. Hence
$(I+T_t)^{-1}=\frac12\sum_{n\geq0}((I-T_t)/2)^n$ converges in norm, and
$\|(I+T_t)^{-1}\|\leq\frac12\sum_n2(b/2)^n=2/(2-b)\leq3s/\log2$. So $\kappa(X)\leq3s/\log2$ and
$C=\pi\kappa(X)<14s$. {prf:ref}`prop-k-convexity-from-resolvents`, written as
$K(X)\leq64e^2C\log(30C^2)$, gives $K(X)\leq896e^2s\log(5880s^2)\leq9000s\log(6000s^2)$.
:::

:::{prf:remark} Failure for operators
:label: rem-walsh-operators

{prf:ref}`thm-walsh-k-convexity` has no analogue for operators. Let $\ell_\infty^m$ be
$\mathbb{R}^m$ with the maximum norm, and let $Z$ be the space of sequences $(x_k)_{k\geq1}$ with
$x_k\in\ell_\infty^{2^k}$ and $\|(x_k)\|=(\sum_k\|x_k\|^2)^{1/2}<\infty$. For $0<\alpha<1/2$ let
$D_\alpha$ be the diagonal operator $(x_k)\mapsto(k^{-\alpha}x_k)$ on $Z$. Then
$w_n(D_\alpha)=n^{-\alpha}$ for $n\geq1$, which tends to $0$, while
the norm of $(D_\alpha)_{\Omega_n}P_1^{(n)}$ on $L_2(\Omega_n;Z)$ is bounded above and below by
constant multiples of $n^{1/2-\alpha}$.
The proof of {prf:ref}`lem-noise-rectangle` composes two partial noise operators on the same
space, which has no counterpart for an operator between two spaces.
:::

:::{prf:proposition} Convex combinations of commuting projections
:label: prop-maurey-inverse

Let $Y$ be a nonzero Banach space with $T_p(Y)<\infty$ for some $1<p\leq2$, let $q=p/(p-1)$, and
let $M=\sum_\alpha c_\alpha P_\alpha$ be a finite convex combination of commuting contractive
projections $P_\alpha$ on $Y$. Then $\|y+My\|\geq(4T_p(Y))^{-q}\|y\|$ for every $y\in Y$.
:::

:::{prf:proof}
Let $T=T_p(Y)$, $\|y\|=1$, and $\eta=\|y+My\|$; we may assume $c_\alpha>0$ for all $\alpha$.
Since $\|M\|\leq1$, $\|M^ky+M^{k+1}y\|\leq\eta$ and, writing $M^ky$ as $(-1)^ky$ plus $k$ such
terms with signs, $\|M^ky\|\geq1-k\eta$. Let $\xi_1,\dots,\xi_n$ be independent random
operators, each equal to $P_\alpha$ with probability $c_\alpha$, on a finite probability space;
they commute, are contractive projections, and $\mathbb{E}\prod_{i\in D}\xi_i=M^{|D|}$. Fix signs
$\varepsilon\in\Omega_n$, let $D=\{i:\varepsilon_i=1\}$, $D'=\{i:\varepsilon_i=-1\}$, $k=|D|$, and
$l=|D'|$. Since $\xi^D=\prod_{i\in D}\xi_i$ is contractive and
$\xi^D\xi_i=\xi^D$ for $i\in D$,

$$
\begin{aligned}
\mathbb{E}\Bigl\|\sum_i\varepsilon_i\xi_iy\Bigr\|
&\geq\Bigl\|\mathbb{E}\Bigl(k\xi^Dy-\sum_{i\in D'}\xi^D\xi_iy\Bigr)\Bigr\|
=\|kM^ky-lM^{k+1}y\|\\
&=\|nM^ky-lM^k(y+My)\|\geq n(1-k\eta)-l\eta,
\end{aligned}
$$

which is at least $n-n^2\eta$ because $nk+l\leq nk+nl=n^2$. On the other hand, for each value
of the $\xi_i$ the type inequality gives $\mathbb{E}_\varepsilon\|\sum_i\varepsilon_i\xi_iy\|\leq
Tn^{1/p}$. Hence $n-n^2\eta\leq Tn^{1/p}$ for every $n\geq1$. This rules out $\eta=0$, since
$p>1$. By {prf:ref}`lem-type-cotype-basic`, $T\geq1$, so if
$\eta>1/2$ the claim holds since $(4T)^{-q}\leq1/16$. Otherwise choose $n\geq1$ with $1/4<n\eta\leq1/2$ (take $n=1$ if
$\eta>1/4$ and $n=\lfloor1/(2\eta)\rfloor$ otherwise). Then $n/2\leq Tn^{1/p}$, so $n\leq(2T)^q$
and $\eta>1/(4n)\geq1/(4(2T)^q)\geq(4T)^{-q}$, as $q\geq2$.
:::

:::{prf:corollary} $K$-convexity from type
:label: cor-type-k-convexity

Let $X$ be a nonzero real Banach space, $1<p\leq2$, $p'=p/(p-1)$, and suppose $T=T_p(X)<\infty$.
Let $Q=(4T)^{p'}$ and $C_p=64e^2\pi4^{p'}[\log(30\pi^24^{2p'})+2p']$. Then

$$
K(X)\leq64e^2\pi Q\log(30\pi^2Q^2)\leq C_pT^{p'}(1+\log T).
$$
:::

:::{prf:proof}
By {prf:ref}`lem-type-cotype-basic`, $T_p(L_2(\Omega_N;X))\leq T$. By
{prf:ref}`lem-noise-basic`, $T_t^{(N)}$ is a convex combination of commuting contractive
projections and $I+T_t^{(N)}$ is invertible, so {prf:ref}`prop-maurey-inverse` gives
$\|(I+T_t^{(N)})^{-1}\|\leq Q$, and $\kappa(X)\leq Q$.
{prf:ref}`prop-k-convexity-from-resolvents` gives the first inequality, as its bound
increases with $\kappa$. Since $T\geq1$ by {prf:ref}`lem-type-cotype-basic`,
$\log(30\pi^2Q^2)=\log(30\pi^24^{2p'})+2p'\log T\leq[\log(30\pi^24^{2p'})+2p'](1+\log T)$.
:::

:::{prf:theorem} Walsh norms and type
:label: thm-hinrichs-walsh-type

Let $T\colon X\to Y$ be an operator between Banach spaces and $n\geq1$, and let $t_n(T)$ be the
least constant such that

$$
\Bigl(\mathbb{E}\Bigl\|\sum_{i=1}^n\varepsilon_iTx_i\Bigr\|^2\Bigr)^{1/2}\leq
t_n(T)\Bigl(\sum_{i=1}^n\|x_i\|^2\Bigr)^{1/2}
$$

for all $x_1,\dots,x_n\in X$. Then
$w_n(T)\leq n^{-1/2}t_n(T)$.
:::

:::{prf:corollary} One Walsh norm under type
:label: cor-type-walsh-scale

Let $X$ be a nonzero real Banach space, $1<p\leq2$, $p'=p/(p-1)$, $T_p(X)<\infty$, and
$s=\lceil(2T_p(X))^{p'}\rceil$. Then $w_s(X)\leq1/2$ and $K(X)\leq9000s\log(6000s^2)$.
:::

:::{prf:proof}
By Hölder's inequality,

$$
\Bigl(\sum_{i=1}^n\|x_i\|^p\Bigr)^{1/p}\leq n^{1/p-1/2}\Bigl(\sum_{i=1}^n\|x_i\|^2\Bigr)^{1/2},
$$

so that $t_n(I_X)$ is at most $T_p(X)n^{1/p-1/2}$, and
{prf:ref}`thm-hinrichs-walsh-type` gives $w_n(X)\leq T_p(X)n^{-1/p'}$. For $n=s$ this is at
most $T_p(X)(2T_p(X))^{-1}=1/2$. Since $T_p(X)\geq1$, $s\geq2^{p'}\geq4$, and
{prf:ref}`thm-walsh-k-convexity` applies.
:::

:::{prf:definition} Gaussian type constants
:label: def-gaussian-type

For $n\geq1$, let $\gamma_n$ be the standard Gaussian probability measure on $\mathbb{R}^n$,
that is,

$$
d\gamma_n(t)=(2\pi)^{-n/2}\exp(-|t|^2/2)\,dt,\qquad|t|^2=t_1^2+\dots+t_n^2.
$$

For a Banach space $X$ and
$1<p\leq2$, the *Gaussian type-$p$ constant* $T_p^G(X)$ is the least constant in
$[0,\infty]$ such that

$$
\Bigl(\int_{\mathbb{R}^n}\Bigl\|\sum_{i=1}^nt_ix_i\Bigr\|^2\,d\gamma_n(t)\Bigr)^{1/2}
\leq T_p^G(X)\Bigl(\sum_{i=1}^n\|x_i\|^p\Bigr)^{1/p}
$$

for all $n\geq1$ and $x_1,\dots,x_n\in X$.
:::

:::{prf:proposition} Gaussian and Rademacher type constants
:label: prop-gaussian-type

For every Banach space $X$ and $1<p\leq2$,

$$
T_p^G(X)\leq T_p(X)\leq\sqrt{\pi/2}\,T_p^G(X).
$$
:::

:::{prf:proof}
Fix $x_1,\dots,x_n\in X$, let $\mu$ be the probability measure $2^n\gamma_n$ restricted to
$[0,\infty)^n$, and write $\varepsilon s=(\varepsilon_1s_1,\dots,\varepsilon_ns_n)$. Since the
density of $\gamma_n$ is invariant under sign changes of the coordinates and the coordinate
hyperplanes are null sets, $\int_{\mathbb{R}^n}F\,d\gamma_n=\mathbb{E}_\varepsilon
\int F(\varepsilon s)\,d\mu(s)$ for every continuous function $F\geq0$ on $\mathbb{R}^n$, the
expectation being over $\varepsilon\in\Omega_n$. In particular $\int s_i^2\,d\mu(s)=1$ and
$\int s_i\,d\mu(s)=\sqrt{2/\pi}$.

By the type inequality for the vectors $s_ix_i$ and then Minkowski's inequality in
$L_{2/p}(\mu)$, where $2/p\geq1$,

$$
\begin{aligned}
\int_{\mathbb{R}^n}\Bigl\|\sum_it_ix_i\Bigr\|^2\,d\gamma_n(t)
&=\int\mathbb{E}_\varepsilon\Bigl\|\sum_i\varepsilon_is_ix_i\Bigr\|^2\,d\mu(s)\\
&\leq T_p(X)^2\int\Bigl(\sum_is_i^p\|x_i\|^p\Bigr)^{2/p}d\mu(s)\\
&\leq T_p(X)^2\Bigl(\sum_i\Bigl(\int s_i^2\,d\mu(s)\Bigr)^{p/2}\|x_i\|^p\Bigr)^{2/p}\\
&=T_p(X)^2\Bigl(\sum_i\|x_i\|^p\Bigr)^{2/p}.
\end{aligned}
$$

This gives $T_p^G(X)\leq T_p(X)$. For the other inequality, fix $\varepsilon\in\Omega_n$ and a
functional $f$ on $X$ of norm at most one. Since $\int s_i\,d\mu(s)=\sqrt{2/\pi}$, the
Cauchy–Schwarz inequality gives

$$
f\Bigl(\sum_i\varepsilon_ix_i\Bigr)=\sqrt{\frac\pi2}\int f\Bigl(\sum_i\varepsilon_is_ix_i\Bigr)d\mu(s)
\leq\sqrt{\frac\pi2}\Bigl(\int\Bigl\|\sum_i\varepsilon_is_ix_i\Bigr\|^2d\mu(s)\Bigr)^{1/2}.
$$

By {prf:ref}`cor-norming-functionals`, $\|\sum_i\varepsilon_ix_i\|^2$ is at most $\pi/2$
times the last integral. Averaging over $\varepsilon$,

$$
\mathbb{E}_\varepsilon\Bigl\|\sum_i\varepsilon_ix_i\Bigr\|^2
\leq\frac\pi2\int_{\mathbb{R}^n}\Bigl\|\sum_it_ix_i\Bigr\|^2\,d\gamma_n(t)
\leq\frac\pi2\,T_p^G(X)^2\Bigl(\sum_i\|x_i\|^p\Bigr)^{2/p},
$$

so $T_p(X)\leq\sqrt{\pi/2}\,T_p^G(X)$.
:::

## An effective Fourier coefficient estimate

:::{prf:definition} Fourier coefficients on sign matrices
:label: def-sign-matrix-fourier

Let $m\geq1$. A *binary matrix* is a matrix over $\mathbb{F}_2$, and its rank is its rank
over $\mathbb{F}_2$. For a sign matrix $S\in\{-1,1\}^{m\times m}$ and a binary matrix
$P\in\mathbb{F}_2^{m\times m}$ let $S^P=\prod_{i,j}S_{ij}^{P_{ij}}$, and for a real function $h$
on $\{-1,1\}^{m\times m}$ let $\widehat h(P)=\mathbb{E}_Sh(S)S^P$. For sign vectors
$\sigma,\tau\in\{-1,1\}^m$, $\sigma S$ multiplies the $i$-th row of $S$ by $\sigma_i$ and $S\tau$ the
$j$-th column by $\tau_j$; $S_{i,:}$ and $S_{:,j}$ are the $i$-th row and the $j$-th column. For
$p\in\mathbb{F}_2^m$, $|p|$ is its number of nonzero coordinates and $e_i$ is the $i$-th unit
vector, and for a real function $f$ on $\{-1,1\}^m$, $\widehat f(p)=\mathbb{E}_\sigma f(\sigma)
\prod_i\sigma_i^{p_i}$. A function $h$ on $\{-1,1\}^k$ or $\{-1,1\}^{m\times m}$ is
*globally odd* if $h(-x)=-h(x)$ for all $x$, and its *odd part* is
$\operatorname{Odd}h(x)=\frac12(h(x)-h(-x))$.
:::

:::{prf:lemma} A Fourier coefficient of rank at least two
:label: lem-rank-two-coefficient

Let $m$ be an integer such that $d=\lceil2\log_2m\rceil$ satisfies $4\leq d<m$, let $a,b>0$,
$A=ma$, and $B=mb$, and suppose $\min\{A,B\}\geq80d(d+1)^2$. Let
$\Psi\colon\{-1,1\}^{m\times m}\to\mathbb{R}$ and $f,g\colon\{-1,1\}^m\to\mathbb{R}$ be globally
odd functions with supremum norms at most $4$, such that $\widehat f(e_i)=a$ and
$\widehat g(e_j)=b$ for all $i,j$, and

$$
\mathbb{E}_\sigma\sigma_i\Psi(\sigma S)=a\,g(S_{i,:}),\qquad
\mathbb{E}_\tau\tau_j\Psi(S\tau)=b\,f(S_{:,j})
$$

for all sign matrices $S$ and all $i,j$. Then $|\widehat\Psi(P)|>4\cdot2^{-m^2}$ for some binary
matrix $P$ of rank at least two.
:::

:::{prf:proof}
For a binary matrix $P$ let $\varrho(P)\in\mathbb{F}_2^m$ be its vector of row parities. Since
$(\sigma S)^P=\prod_k\sigma_k^{\varrho(P)_k}S^P$, the Walsh expansion of
{prf:ref}`lem-noise-basic`(1), on the cube of sign matrices, gives
$\mathbb{E}_\sigma\sigma_ih(\sigma S)=\sum_{\varrho(P)=e_i}\widehat h(P)S^P$. The right side of the
row identity has its Fourier coefficients on matrices supported in row $i$, of rank at most one;
so $\widehat\Psi(P)=0$ if $\operatorname{rank}P\geq2$ and $\varrho(P)=e_i$, and likewise for
columns.

Suppose that $|\widehat\Psi(P)|\leq4\cdot2^{-m^2}$ whenever $\operatorname{rank}P\geq2$, and let

$$
R(S)=\sum_{\operatorname{rank}P\geq2}\widehat\Psi(P)S^P,\qquad\Psi_0=\Psi-R.
$$

There are fewer than
$2^{m^2}$ such $P$, so $\|R\|_\infty<4$ and $\|\Psi_0\|_\infty<8$. By the previous paragraph $R$
has zero row and column averages of the above form, so $\Psi_0$ satisfies the two identities.
Since $\Psi$ is globally odd, $\widehat\Psi(P)=0$ when $|P|=\sum_{ij}P_{ij}$ is even, so $R$ and
$\Psi_0$ are globally odd and $\Psi_0$ has its coefficients on matrices of rank one with $|P|$
odd. Such a matrix is $ph^{t}$ for unique nonzero $p,h\in\mathbb{F}_2^m$, and $|P|=|p||h|$, so
$|p|$ and $|h|$ are odd. For odd $k,l$ put

$$
C_{kl}=\sum_{|p|=k,\,|h|=l}\widehat{\Psi_0}(ph^t),\qquad
\mathcal{Q}(s,u)=\sum_{k,l\text{ odd}}C_{kl}s^ku^l2^{-kl}.
$$

By Parseval's identity and the Cauchy–Schwarz inequality,

$$
|C_{kl}|\leq8\sqrt{\binom mk\binom ml}\leq8m^{(k+l)/2}.
$$

For $s,u\in(-1,1)$ let $D_i,E_j,R_{ij}$ be independent random signs with means $s$, $u$, and
$1/2$, on a finite probability space, and $S_{ij}=D_iE_jR_{ij}$. For odd $|p|,|h|$,
$\mathbb{E}S^{ph^t}=s^{|p|}u^{|h|}2^{-|p||h|}$, so $\mathcal{Q}(s,u)=\mathbb{E}\Psi_0(S)$ and
$|\mathcal{Q}|<8$ on $(-1,1)^2$; by continuity $|\mathcal{Q}|\leq8$ on $[-1,1]^2$. Let
$\mathcal{Q}_0$ be $\mathcal{Q}$ without the terms with $k>d$ and $l>d$. For such $k,l$, $(k+l)\log_2m\leq(k+l)d/2\leq kl$ and $k+l\leq kl/2$, so
$m^{(k+l)/2}2^{-kl}\leq2^{-kl/2}\leq2^{-k-l}$ and $|\mathcal{Q}-\mathcal{Q}_0|\leq
8\sum_{k,l\geq1}2^{-k-l}=8$; thus $|\mathcal{Q}_0|\leq16$ on $[-1,1]^2$.

The row parities of $ph^t$ are $p$, so the row identity for $\Psi_0$ gives
$\widehat{\Psi_0}(e_ih^t)=a\widehat g(h)$, and $C_{1l}=A\sum_{|h|=l}\widehat g(h)$; likewise
$C_{k1}=B\sum_{|p|=k}\widehat f(p)$. These coefficients are kept in $\mathcal{Q}_0$. Hence

$$
\partial_s\mathcal{Q}_0(0,u)=A\sum_h\widehat g(h)\Bigl(\frac u2\Bigr)^{|h|},\qquad
\partial_u\mathcal{Q}_0(s,0)=B\sum_p\widehat f(p)\Bigl(\frac s2\Bigr)^{|p|},
$$

and $\partial_s\partial_u\mathcal{Q}_0(0,0)=C_{11}/2=AB/2$. The first is $A$ times the expectation of
$g$ at independent signs with mean $u/2$, so its absolute value is at most $4A$ on $[-1,1]$; the
second is at most $4B$.

Expand $\mathcal{Q}_0$ in the Chebyshev polynomials $T_j$ of $s$, with coefficients polynomials
in $u$. For a polynomial $q=\sum_jc_jT_j$ on $[-1,1]$, $c_0$ is the average of
$q(\cos\vartheta)$ over $[0,\pi]$ and $c_j$ is twice the average of $q(\cos\vartheta)\cos(j\vartheta)$
for $j\geq1$, so $|c_j|\leq2\|q\|_\infty$. Let $\mathcal{Q}_1$ consist of the terms of Chebyshev degree at most
$d$ and $\mathcal{Q}_2=\mathcal{Q}_0-\mathcal{Q}_1$. Then $\mathcal{Q}_1$ has degree at most $d$
in $s$, and $\mathcal{Q}_2$ has degree at most $d$ in $u$: the monomials of $\mathcal{Q}_0$ with
$l>d$ have $k\leq d$, and the high Chebyshev part in $s$ of $s^k$ with $k\leq d$ is zero. Also
$|\mathcal{Q}_1|\leq32(d+1)$ and $|\mathcal{Q}_2|\leq48(d+1)$ on $[-1,1]^2$. For a polynomial
$q$ of degree at most $d$, $|T_j'(0)|\leq j$ gives $|q'(0)|\leq d(d+1)\|q\|_\infty$. Put
$E=d(d+1)$ and $D=d(d+1)^2$. Then

$$
|\partial_s\mathcal{Q}_2(0,u)|\leq|\partial_s\mathcal{Q}_0(0,u)|+|\partial_s\mathcal{Q}_1(0,u)|
\leq4A+32D,
$$

and similarly $|\partial_u\mathcal{Q}_1(s,0)|\leq4B+48D$. Since $\partial_s\mathcal{Q}_2(0,u)$ has degree at most $d$ in $u$ and
$\partial_u\mathcal{Q}_1(s,0)$ has degree at most $d$ in $s$,

$$
\frac{AB}2=|\partial_s\partial_u\mathcal{Q}_0(0,0)|\leq E(4A+32D)+E(4B+48D)=E(4(A+B)+80D).
$$

As $\min\{A,B\}\geq80D$, $AB/(A+B)\geq40D$ and $80D\leq(A+B)/2$, so
$20D(A+B)\leq\frac92E(A+B)$, which contradicts $D=(d+1)E\geq5E$.
:::

## Moment lifts and the growth of Walsh norms

:::{prf:lemma} Kahane's inequality for two moments
:label: lem-moment-comparison

Let $z_1,\dots,z_m$ be vectors of a Banach space and $S=\sum_{i=1}^m\varepsilon_iz_i$ on
$\Omega_m$. Then $\|S\|_{L_2}\leq24\|S\|_{L_1}$. This is the case of the first two moments of Kahane's
inequality, with an explicit constant.
:::

:::{prf:proof}
Let $M=\mathbb{E}\|S\|$, which we may assume positive, and $b=\max_i\|z_i\|$; since
$z_i=\mathbb{E}\varepsilon_iS$, $b\leq M$. Let $S_k=\sum_{i\leq k}\varepsilon_iz_i$ and
$R_k=S-S_k$. If $\|R_k\|>v$, one of $\|R_k\pm S_k\|$ exceeds $v$, and $R_k-S_k$ has the
distribution of $S$, so $\mathbb{P}(\|R_k\|>v)\leq2\mathbb{P}(\|S\|>v)$. For $u\geq0$ let $\tau$ be
the first $k$ with $\|S_k\|>u$. On $\{\tau=k\}$, which depends on
$\varepsilon_1,\dots,\varepsilon_k$ only, one of $\|S_k\pm R_k\|$ exceeds $u$, and $R_k$ is
symmetric and independent of these signs; so $\mathbb{P}(\|S\|>u)\geq\frac12\mathbb{P}(\tau\leq m)$.
If $\|S\|>u+b+v$, then $\tau\leq m$, $\|S_\tau\|\leq u+b$, and $\|R_\tau\|>v$; by independence,

$$
\mathbb{P}(\|S\|>u+b+v)\leq\sum_k\mathbb{P}(\tau=k)\mathbb{P}(\|R_k\|>v)\leq
4\mathbb{P}(\|S\|>u)\mathbb{P}(\|S\|>v).
$$

For $u=8M$, Markov's inequality gives $\mathbb{P}(\|S\|>u)\leq1/8$, so
$\mathbb{P}(\|S\|>9M+v)\leq\frac12\mathbb{P}(\|S\|>v)$ and $\mathbb{P}(\|S\|>9Mj)\leq2^{-j}$.
Therefore

$$
\begin{aligned}
\mathbb{E}\|S\|^2&=\int_0^\infty2r\,\mathbb{P}(\|S\|>r)\,dr
\leq\sum_{j\geq0}81M^2((j+1)^2-j^2)2^{-j}\\
&=486M^2<24^2M^2,
\end{aligned}
$$

so $\|S\|_{L_2}<24M$.
:::

:::{prf:lemma} Quotient duality
:label: lem-lift-duality

Let $U\colon\mathcal{A}\to\mathcal{B}$ be an operator between real Banach spaces with a bounded
linear right inverse, and let $D>0$ satisfy $\|U^*b^*\|\geq D^{-1}\|b^*\|$ for every
$b^*\in\mathcal{B}^*$. Then $\inf\{\|a\|:Ua=b\}\leq D\|b\|$ for every $b\in\mathcal{B}$.
:::

:::{prf:proof}
Let $V$ be the right inverse and $\mathfrak{p}(b)=\inf\{\|a\|:Ua=b\}$, a seminorm with
$\mathfrak{p}(b)\leq\|V\|\|b\|$. Fix $b_0$. By {prf:ref}`thm-hahn-banach-sublinear` there is a
linear functional $\psi$ with $\psi(b_0)=\mathfrak{p}(b_0)$ and $\psi\leq\mathfrak{p}$; then
$|\psi|\leq\mathfrak{p}$, so $\psi\in\mathcal{B}^*$, and
$|(U^*\psi)(a)|=|\psi(Ua)|\leq\mathfrak{p}(Ua)\leq\|a\|$. Hence $\|\psi\|\leq D$ and
$\mathfrak{p}(b_0)=\psi(b_0)\leq D\|b_0\|$.
:::

:::{prf:lemma} Moment lifts
:label: lem-moment-lifts

Let $m\geq1$, $D_g,D_f\geq1$, and let $G$ and $F$ be real Banach spaces with $c_m(G^*)\leq D_g$
and $c_m(F)\leq D_f$. Put $a=(48D_g\sqrt m)^{-1}$ and $b=(48D_f\sqrt m)^{-1}$.

1. For $x_1,\dots,x_m\in B_G$ there are $P_\varepsilon\in B_G$, $\varepsilon\in\Omega_m$, with
   $\mathbb{E}_\varepsilon\varepsilon_iP_\varepsilon=ax_i$ for every $i$.
2. For $y_1,\dots,y_m\in B_{F^*}$ there are $Z_\delta\in B_{F^*}$, $\delta\in\Omega_m$, with
   $\mathbb{E}_\delta\delta_jZ_\delta=by_j$ for every $j$.
:::

:::{prf:proof}
(1) Let $U\colon L_\infty(\Omega_m;G)\to\ell_2^m(G)$, $UP=(\mathbb{E}\varepsilon_iP_\varepsilon)_i$,
with right inverse $(z_i)\mapsto(\varepsilon\mapsto\sum_i\varepsilon_iz_i)$. By
{prf:ref}`lem-finite-sum-duality`, a functional on $\ell_2^m(G)$ is given by some
$(z_i^*)\in\ell_2^m(G^*)$ of the same norm, and $U^*(z_i^*)$ is the functional
$P\mapsto\mathbb{E}_\varepsilon(\sum_i\varepsilon_iz_i^*)(P_\varepsilon)$, of norm
$\|\sum_i\varepsilon_iz_i^*\|_{L_1}\geq24^{-1}\|\sum_i\varepsilon_iz_i^*\|_{L_2}\geq
(24D_g)^{-1}\|(z_i^*)\|$ by {prf:ref}`lem-moment-comparison`. By
{prf:ref}`lem-lift-duality` the vector $(ax_i)$, of norm at most $a\sqrt m$, has a preimage of
norm at most $24D_ga\sqrt m=1/2$ plus any positive number, hence one in the unit ball of
$L_\infty(\Omega_m;G)$.
(2) The map $V\colon\ell_2^m(F)\to L_1(\Omega_m;F)$, $Vw=\sum_j\delta_jw_j$, satisfies
$\|Vw\|_{L_1}\geq24^{-1}\|Vw\|_{L_2}\geq(24D_f)^{-1}\|w\|$. So $Vw\mapsto b\sum_jy_j(w_j)$ is a
well-defined functional on the range of $V$ of norm at most $24D_fb\sqrt m=1/2$. Extend it by
{prf:ref}`thm-hahn-banach` to $L_1(\Omega_m;F)$ and write the extension as $\Lambda_Z$ with
$\|Z\|_{L_\infty}\leq1/2$ by {prf:ref}`lem-finite-sum-duality`. For $w\in F$,
$\mathbb{E}_\delta\delta_jZ_\delta(w)=\Lambda_Z(\delta_jw)=by_j(w)$.
:::

:::{prf:definition} Frames
:label: def-binary-frames

Let $n\geq1$. A *frame* of length $r$ in $V_n$ is a linearly independent tuple
$U=(u_1,\dots,u_r)$ in $V_n$. For $H\in\mathrm{GL}(n,\mathbb{F}_2)$ let $H^{-t}$ be the inverse
of its transpose, $HU=(Hu_1,\dots,Hu_r)$, and $H^{-t}U=(H^{-t}u_1,\dots,H^{-t}u_r)$; then
$Hu\cdot H^{-t}v=u\cdot v$ for $u,v\in V_n$.
:::

:::{prf:lemma} Pairs of frames
:label: lem-binary-frames

Let $r,s\geq0$ and $n\geq1$. If $(U,V)$ and $(U',V')$ are pairs of frames in $V_n$ of lengths
$r$ and $s$ with $u_i\cdot v_j=u_i'\cdot v_j'$ for all $i,j$, there is
$H\in\mathrm{GL}(n,\mathbb{F}_2)$ with $Hu_i=u_i'$ and $H^{-t}v_j=v_j'$ for all $i,j$. If
$n\geq r+s$, every $r\times s$ matrix over $\mathbb{F}_2$ is the matrix $(u_i\cdot v_j)$ of some such pair.
:::

:::{prf:proof}
Let $\pi(x)=(v_j\cdot x)_j$ and $\pi'(x)=(v'_j\cdot x)_j$, surjections of $V_n$ onto
$\mathbb{F}_2^s$ with kernels $K$ and $K'$ of dimension $n-s$; the condition $H^{-t}v_j=v_j'$
means $\pi'H=\pi$. Let $W$ and $W'$ be the spans of $U$ and $U'$, and $\varphi\colon W\to W'$ the
isomorphism with $\varphi(u_i)=u_i'$; then $\pi'\varphi=\pi$ on $W$, so $\varphi$ maps $W\cap K$
onto $W'\cap K'$. Extend $\varphi|_{W\cap K}$ to an isomorphism $\psi\colon K\to K'$ and define
$H_0(w+k)=\varphi(w)+\psi(k)$ on $W+K$; this is well defined because $\varphi$ and $\psi$ agree
on $W\cap K$, and injective, because $\varphi(w)+\psi(k)=0$ implies $\pi(w)=0$, so $w\in K$ and
$\psi(w+k)=0$. Also $\pi'H_0=\pi$, and $W+K=\pi^{-1}(\pi(W))$, $W'+K'=\pi'^{-1}(\pi(W))$. Choose
$c_1,\dots,c_e$ with $\pi(c_l)$ a basis of a complement of $\pi(W)$ in $\mathbb{F}_2^s$, and
$c_l'$ with $\pi'(c_l')=\pi(c_l)$; setting $Hc_l=c_l'$ extends $H_0$ to an invertible $H$ with
$\pi'H=\pi$. For existence, given an $r\times s$ matrix $D$ over $\mathbb{F}_2$, take $u_i=(e_i,0)$ and
$v_j=(D_{:,j},e_j)$ in $\mathbb{F}_2^r\times\mathbb{F}_2^s$, extended by zeros to $V_n$.
:::

:::{prf:lemma} Growth of the Walsh norms
:label: lem-walsh-growth

Let $m\geq1$ and $D_g,D_f\geq1$, put $a=(48D_g\sqrt m)^{-1}$ and $b=(48D_f\sqrt m)^{-1}$, and
suppose that $d=\lceil2\log_2m\rceil$ satisfies $4\leq d<m$ and $\min\{ma,mb\}\geq80d(d+1)^2$.
Let $G$ and $F$ be real Banach spaces with $c_m(G^*)\leq D_g$ and $c_m(F)\leq D_f$, let
$T\colon G\to F$ be a nonzero operator, and let $n>4m$ be an integer with
$w_{n-2m}(T)\leq2w_n(T)$. Then $w_{2(n-2m)}(T)\geq2^{-m^2-1}w_n(T)$.
:::

:::{prf:proof}
Put $n'=n-2m$ and write $\chi(u,v)=(-1)^{u\cdot v}$.

*Exact Walsh signs.* By {prf:ref}`lem-walsh-norms-basic`(1) and (5), $w_n(T)>0$ and there
are $p\in L_2(V_n;G)$ and $q\in L_2(V_n;F^*)$ of norm at most one with
$\gamma=\mathbb{E}_{u,v}\chi(u,v)q_v(Tp_u)\geq w_n(T)/2$. Let
$\Omega=\mathrm{GL}(n,\mathbb{F}_2)\times V_n\times V_n$, $\widetilde G=L_2(\Omega;G)$,
$\widetilde F=L_2(\Omega;F)$, and $\widetilde T=T_\Omega$; by {prf:ref}`lem-finite-sum-duality`
we regard $\widetilde F^*$ as $L_2(\Omega;F^*)$, and we write
$\mathcal{B}(x,y)=\mathbb{E}_\omega y(\omega)(Tx(\omega))$. For $u,v\in V_n$ let

$$
x_u(R,\alpha,\beta)=\chi(Ru,\beta)\chi(\alpha,\beta)p_{Ru+\alpha},\qquad
y_v(R,\alpha,\beta)=\chi(\alpha,R^{-t}v)q_{R^{-t}v+\beta}.
$$

By translation invariance these lie in the unit balls. Since

$$
Ru\cdot\beta+\alpha\cdot\beta+\alpha\cdot R^{-t}v=(Ru+\alpha)\cdot(R^{-t}v+\beta)+u\cdot v,
$$

we get $\mathcal{B}(x_u,y_v)=\gamma\chi(u,v)$. For $H\in\mathrm{GL}(n,\mathbb{F}_2)$, the right
translation $\Lambda(H)$, given by $(\Lambda(H)z)(R,\alpha,\beta)=z(RH,\alpha,\beta)$, is an
isometry of $\widetilde G$ and of $\widetilde F^*$ that preserves $\mathcal{B}$. It satisfies
$\Lambda(H)x_u=x_{Hu}$ and $\Lambda(H)y_v=y_{H^{-t}v}$, and $\Lambda$ is multiplicative:
$\Lambda(H_1)\Lambda(H_2)=\Lambda(H_1H_2)$. By {prf:ref}`lem-walsh-norms-basic`(3)
and {prf:ref}`lem-type-cotype-basic`, $w_j(\widetilde T)=w_j(T)$ for all $j$,
$c_m(\widetilde G^*)\leq D_g$, and $c_m(\widetilde F)\leq D_f$.

*Equivariant lifts.* Fix a frame $U^0$ of length $m$, take lifts $P^0_\varepsilon$ of
$(x_{u^0_i})_i$ by {prf:ref}`lem-moment-lifts`(1) in $\widetilde G$, and replace them by their
averages over the stabiliser of $U^0$ under $\Lambda$; the moments $ax_{u^0_i}$ are fixed by the
stabiliser, and the averaged lifts are invariant under it. For a frame $U=HU^0$ put
$P_{U,\varepsilon}=\Lambda(H)P^0_\varepsilon$, which does not depend on the choice of $H$; then
$P_{HU,\varepsilon}=\Lambda(H)P_{U,\varepsilon}$, $\|P_{U,\varepsilon}\|\leq1$, and
$\mathbb{E}_\varepsilon\varepsilon_iP_{U,\varepsilon}=ax_{u_i}$. In the same way
{prf:ref}`lem-moment-lifts`(2) gives $Z_{V,\delta}$ in the unit ball of $\widetilde F^*$ for
frames $V$ of length $m$, with $Z_{H^{-t}V,\delta}=\Lambda(H)Z_{V,\delta}$ and
$\mathbb{E}_\delta\delta_jZ_{V,\delta}=by_{v_j}$; the group acts transitively on frames of a given
length by {prf:ref}`lem-binary-frames`. By invariance of $\mathcal{B}$ and
{prf:ref}`lem-binary-frames`, there are functions $\Phi(S,\varepsilon,\delta)$,
$\phi(s,\varepsilon)$, and $\psi(t,\delta)$ of sign matrices $S$ and sign vectors $s,t$ such that
$\mathcal{B}(P_{U,\varepsilon},Z_{V,\delta})=\Phi(S,\varepsilon,\delta)$ for frames with
$S_{ij}=\chi(u_i,v_j)$, $\mathcal{B}(P_{U,\varepsilon},y_v)=\phi(s,\varepsilon)$ for $v\neq0$ and
$s_i=\chi(u_i,v)$, and $\mathcal{B}(x_u,Z_{V,\delta})=\psi(t,\delta)$ for $u\neq0$ and
$t_j=\chi(u,v_j)$; all sign patterns occur since $n>4m$. The moment identities give

$$
\begin{aligned}
\mathbb{E}_\varepsilon\varepsilon_i\Phi(S,\varepsilon,\delta)&=a\psi(S_{i,:},\delta),&
\mathbb{E}_\delta\delta_j\Phi(S,\varepsilon,\delta)&=b\phi(S_{:,j},\varepsilon),\\
\mathbb{E}_\varepsilon\varepsilon_i\phi(s,\varepsilon)&=a\gamma s_i,&
\mathbb{E}_\delta\delta_j\psi(t,\delta)&=b\gamma t_j.
\end{aligned}
$$

*Odd parts.* We show that the odd parts of $\Phi(\cdot,\varepsilon,\delta)$,
$\phi(\cdot,\varepsilon)$, and $\psi(\cdot,\delta)$ are bounded by $w_{n'}(T)$. Write
$V_n=V_{n'}\times\mathbb{F}_2^m\times\mathbb{F}_2^m$, fix $S_0=((-1)^{D_{ij}})$, and let
$\mathbf{1}$ be the vector of ones. For $u,v\in V_{n'}$ the tuples $U(u)_i=(u,e_i,0)$,
$V^+(v)_j=(v,D_{:,j},e_j)$, and $V^-(v)_j=(v,D_{:,j}+\mathbf{1},e_j)$ are frames with sign
matrices $\chi(u,v)S_0$ and $-\chi(u,v)S_0$. Hence the families $P_{U(u),\varepsilon}$ and
$\frac12(Z_{V^+(v),\delta}-Z_{V^-(v),\delta})$, in the unit balls, have pairing

$$
\chi(u,v)\operatorname{Odd}\Phi(\cdot,\varepsilon,\delta)(S_0),
$$

and {prf:ref}`lem-walsh-norms-basic`(5) at $n'$ gives
$|\operatorname{Odd}\Phi(\cdot,\varepsilon,\delta)(S_0)|\leq w_{n'}(\widetilde T)=w_{n'}(T)$. For
$\phi$ use $U(u)$ and half the difference of $y_{(v,h,e_1)}$ and $y_{(v,h+\mathbf{1},e_1)}$,
where $s_i=(-1)^{h_i}$; for $\psi$ use the frames $(v,0,e_j)$ and half the difference of
$x_{(u,e_1,h)}$ and $x_{(u,e_1,h+\mathbf{1})}$.

*A coefficient of rank at least two.* Let

$$
\begin{aligned}
f(s)&=\gamma^{-1}\operatorname{Odd}\bigl(\mathbb{E}_\varepsilon\phi(\varepsilon s,\varepsilon)\bigr),\qquad
g(t)=\gamma^{-1}\operatorname{Odd}\bigl(\mathbb{E}_\delta\psi(\delta t,\delta)\bigr),\\
\Psi(S)&=\gamma^{-1}\operatorname{Odd}\bigl(\mathbb{E}_{\varepsilon,\delta}
\Phi(\varepsilon S\delta,\varepsilon,\delta)\bigr),
\end{aligned}
$$

where $\varepsilon s$ is the coordinatewise product and $\varepsilon S\delta$ is the matrix
$(\varepsilon_iS_{ij}\delta_j)$. They are globally odd. Since the odd part of
$\mathbb{E}_\varepsilon\phi(\varepsilon s,\varepsilon)$ is
$\mathbb{E}_\varepsilon(\operatorname{Odd}\phi(\cdot,\varepsilon))(\varepsilon s)$, and likewise
for $g$ and $\Psi$, they are bounded by $w_{n'}(T)/\gamma\leq2w_n(T)/\gamma\leq4$. Odd parts do not change Fourier coefficients of odd
degree, so the substitution $s'=\varepsilon s$ gives

$$
\widehat f(e_i)=\gamma^{-1}\mathbb{E}_{s',\varepsilon}s_i'\varepsilon_i\phi(s',\varepsilon)=a,
$$

and likewise $\widehat g(e_j)=b$. Also $\mathbb{E}_\sigma\sigma_i\operatorname{Odd}h(\sigma S)$ equals
$\mathbb{E}_\sigma\sigma_ih(\sigma S)$ for every function $h$; with $\xi=\varepsilon\sigma$,

$$
\begin{aligned}
\gamma\mathbb{E}_\sigma\sigma_i\Psi(\sigma S)&=\mathbb{E}_{\xi,\varepsilon,\delta}\xi_i\varepsilon_i
\Phi(\xi S\delta,\varepsilon,\delta)\\
&=a\,\mathbb{E}_{\xi,\delta}\xi_i\psi(\xi_i\delta S_{i,:},\delta)=a\gamma g(S_{i,:}),
\end{aligned}
$$

where $\delta S_{i,:}$ denotes $(\delta_jS_{ij})_j$. Symmetrically,
$\mathbb{E}_\tau\tau_j\Psi(S\tau)=bf(S_{:,j})$. By {prf:ref}`lem-rank-two-coefficient` there is
$P$ of rank $k\geq2$ with $|\widehat\Psi(P)|\geq2^{-m^2}$. As $\Psi$ is globally odd, $|P|$ is
odd, so the odd part may be dropped from this coefficient, and the substitution
$S'=\varepsilon S\delta$ gives

$$
\gamma\widehat\Psi(P)=\mathbb{E}_{\varepsilon,\delta}
\prod_{i,j}(\varepsilon_i\delta_j)^{P_{ij}}\,\widehat{\Phi(\cdot,\varepsilon,\delta)}(P).
$$

So for
some $\varepsilon,\delta$ the function $h=\Phi(\cdot,\varepsilon,\delta)$ has
$|\widehat h(P)|\geq2^{-m^2}\gamma$.

*Walsh factors.* Choose binary $m\times k$ matrices $I'$ and $J'$ with $I'^tPJ'$ the
identity, for instance from an invertible $k\times k$ submatrix of $P$. For
$\zeta=(\zeta_1,\dots,\zeta_k)$ and $\eta=(\eta_1,\dots,\eta_k)$ in $V_{n'}^k=V_{kn'}$ let
$u_i'=\sum_lI'_{il}\zeta_l$, $v_j'=\sum_lJ'_{jl}\eta_l$, $U_i=(u'_i,e_i,0)$, and, for binary
$m\times m$ matrices $D$, $V(D)_j=(v_j',D_{:,j},e_j)$; these are frames with sign matrix
$((-1)^{u_i'\cdot v_j'+D_{ij}})$. Translating the uniform variable $D$ by $(u_i'\cdot v_j')$,

$$
\mathcal{B}\Bigl(P_{U,\varepsilon},\mathbb{E}_D(-1)^{\sum_{ij}P_{ij}D_{ij}}Z_{V(D),\delta}\Bigr)
=\widehat h(P)(-1)^{\sum_{ij}P_{ij}u_i'\cdot v_j'}=\widehat h(P)(-1)^{\zeta\cdot\eta}.
$$

The two vectors lie in the unit balls and depend on $\zeta$ and on $\eta$ only. By
{prf:ref}`lem-walsh-norms-basic`(2), (3), and (5),
$w_{2n'}(T)\geq w_{kn'}(T)=w_{kn'}(\widetilde T)\geq|\widehat h(P)|\geq2^{-m^2}\gamma\geq
2^{-m^2-1}w_n(T)$.
:::

:::{prf:lemma} Halving of the Walsh norms
:label: lem-finite-rank-half-drop

Let $m$, $D_g$, $D_f$, $a$, and $b$ satisfy the hypotheses of {prf:ref}`lem-walsh-growth`, let
$K_0>m^2+1$ be an integer and $n_0=4m(K_0+2)+2$. Let $G$ and $F$ be real Banach spaces with
$c_m(G^*)\leq D_g$ and $c_m(F)\leq D_f$, and $T\colon G\to F$ an operator of finite rank. Then
$w_n(T)\leq\frac12w_{n-2m}(T)$ for every $n\geq n_0$.
:::

:::{prf:proof}
We may assume $T\neq0$; then $w_j(T)>0$ for all $j$, and $w_j(T)\leq D_T2^{-j/2}$ by
{prf:ref}`lem-walsh-norms-basic`. Let $c_1=2^{-m^2-1}$, so $c_1^{-1}<2^{K_0}$. Suppose that $w_{n-2m}(T)\leq2w_n(T)$ for some
$n\geq n_0$; we derive a contradiction. By {prf:ref}`lem-walsh-growth` and
monotonicity, $w_j(T)\geq c_1w_n(T)$ for $n\leq j\leq2n-4m$. Let $a_n=\lceil3n/2\rceil$; since
$\lfloor n/2\rfloor\geq2mK_0+4m+1$, the indices $a_n+2ml$, $0\leq l\leq K_0$, lie in
$[n,2n-4m]$. The product of the $K_0$ ratios $w_{a_n+2ml}(T)/w_{a_n+2m(l+1)}(T)$ is
$w_{a_n}(T)/w_{a_n+2mK_0}(T)\leq c_1^{-1}<2^{K_0}$, so one ratio is less than $2$: at
$n_1=a_n+2m(l+1)\geq3n/2$ we again have $w_{n_1-2m}(T)\leq2w_{n_1}(T)$, and
$w_{n_1}(T)\geq c_1w_n(T)$. Repeating gives indices $n_i\geq(3/2)^in$ with
$w_{n_i}(T)\geq c_1^iw_n(T)$, hence $0<w_n(T)\leq c_1^{-i}D_T2^{-(3/2)^in/2}$, which tends to $0$
as $i\to\infty$.
:::

:::{prf:proposition} Uniform decay of the Walsh norms
:label: prop-finite-rank-walsh-decay

Let $m$, $D_g$, $D_f$, $a$, and $b$ satisfy the hypotheses of {prf:ref}`lem-walsh-growth`, let
$n_0=4m(m^2+4)+2$, and let $\rho_N=1$ for $N<n_0$ and
$\rho_N=2^{-\lfloor(N-n_0)/(2m)\rfloor}$ for $N\geq n_0$. Let $G$ and $F$ be real Banach spaces with
$c_m(G^*)\leq D_g$ and $c_m(F)\leq D_f$, and let $T\colon G\to F$ be an operator-norm limit of
operators of finite rank. Then $w_N(T)\leq\rho_N\|T\|$ for every $N\geq0$.
:::

:::{prf:proof}
For $T$ of finite rank and $N\geq n_0$, write $N=n_0+2mk+r$ with $0\leq r<2m$.
{prf:ref}`lem-finite-rank-half-drop` with $K_0=m^2+2$ applies at $N,N-2m,\dots,N-2m(k-1)$, all at
least $n_0$, and gives $w_N(T)\leq2^{-k}w_{N-2mk}(T)\leq2^{-k}\|T\|$ by
{prf:ref}`lem-walsh-norms-basic`(1), which also covers $N<n_0$. If $T_l\to T$ in norm with $T_l$
of finite rank, {prf:ref}`lem-walsh-norms-basic`(4) gives $w_N(T)=\lim_lw_N(T_l)\leq
\lim_l\rho_N\|T_l\|=\rho_N\|T\|$.
:::

## Compact operators and the approximation property

:::{prf:lemma} Factorisation through a compact operator
:label: lem-compact-domain

Let $m\geq1$, $\Delta\geq1$, and let $X$ be a real Banach space with $c_m(X^*)\leq\Delta$. For every
nonzero finite-dimensional subspace $E$ of $X$ there are a Banach space $G$, an injective
compact operator $J\colon G\to X$, and an operator $\iota\colon E\to G$ with $\|\iota\|\leq1$,
$J\iota x=x$ for $x\in E$, $\|J\|\leq2$, and $c_m(G^*)\leq12\Delta$.
:::

:::{prf:proof}
*Nested lifts.* Let $\mathcal{M}\colon L_2(\Omega_m;X)\to\ell_2^m(X)$,
$\mathcal{M}H=(\mathbb{E}\varepsilon_iH)_i$, with right inverse
$(z_i)\mapsto\sum_i\varepsilon_iz_i$. By {prf:ref}`lem-finite-sum-duality`, $\mathcal{M}^*$ sends
$(\theta_i)\in\ell_2^m(X^*)$ to the functional given by $\sum_i\varepsilon_i\theta_i\in
L_2(\Omega_m;X^*)$, whose norm is at least $\Delta^{-1}\|(\theta_i)\|$. By
{prf:ref}`lem-lift-duality`, every unit vector of $\ell_2^m(X)$ has a preimage of norm less than
$2\Delta$. We choose finite-dimensional subspaces $E=E_0\subseteq E_1\subseteq\cdots$ of $X$ such
that each $z\in\ell_2^m(E_l)$ has a preimage $H$ with values in $E_{l+1}$ and
$\|H\|_{L_2}\leq3\Delta\|z\|$. Given $E_l$, the unit sphere of $\ell_2^m(E_l)$ is compact by
{prf:ref}`thm-finite-dimensional-norms` and {prf:ref}`thm-riesz-compact-ball`; take a finite
$\eta$-net in it with $\eta=\min\{1/2,\Delta/\sqrt m\}$, preimages $H_v$ of norm less than
$2\Delta$ of its points $v$, and let $E_{l+1}$ be spanned by $E_l$ and the values of the $H_v$.
For a unit vector $z$ and a net point $v$ with $\|z-v\|\leq\eta$,
$H=H_v+\sum_i\varepsilon_i(z_i-v_i)$ is a preimage of $z$ with values in $E_{l+1}$ and
$\|H\|\leq2\Delta+\sqrt m\|z-v\|\leq3\Delta$; scaling gives the general case.

*The compact operator.* Let $\mathcal{H}$ be the space of sequences $z=(z_l)_{l\geq0}$ with
$z_l\in E_l$ and $\|z\|=(\sum_l\|z_l\|^2)^{1/2}<\infty$. It is a Banach space: a Cauchy sequence
converges coordinatewise in the complete spaces $E_l$, and the limit is a limit in norm since
the tails of its terms are uniformly small. Let $j(z)=\sum_l2^{-l}z_l$; by the Cauchy–Schwarz
inequality $\|j\|\leq(\sum_l4^{-l})^{1/2}<2$, and the truncations $\sum_{l\leq L}2^{-l}z_l$ have
finite rank and converge to $j$ in norm, so $j$ is compact by
{prf:ref}`prop-compact-operators`. Let $G=\mathcal{H}/\ker j$, a Banach space by
{prf:ref}`prop-quotient-space`, with quotient map $Q$, and let $J$ be defined by $JQ=j$.
Then $J$ is injective, $\|J\|\leq\|j\|<2$, and $J(B_G)\subseteq j(2B_{\mathcal{H}})$, so $J$ is
compact. The operator $\iota x=Q(x,0,0,\dots)$ satisfies $\|\iota\|\leq1$ and $J\iota x=x$.

*Dual cotype.* The operator $R(z_0,z_1,\dots)=(0,2z_0,2z_1,\dots)$ maps $\mathcal{H}$ to
itself since the $E_l$ are nested, and $jR=j$, so $QR=Q$. Let $g_1,\dots,g_m\in G$ and choose
$z^i\in\mathcal{H}$ with $Qz^i=g_i$ and $\|z^i\|\leq2\|g_i\|$. For each $l$ take a preimage
$H_l$ of $(z^i_l)_i$ with values in $E_{l+1}$ and $\|H_l\|_{L_2}\leq3\Delta(\sum_i\|z^i_l\|^2)^{1/2}$,
and let $\widetilde H(\varepsilon)=(0,2H_0(\varepsilon),2H_1(\varepsilon),\dots)$, which lies in
$\mathcal{H}$ for each $\varepsilon$ because $\Omega_m$ is finite. Then
$\|\widetilde H\|_{L_2(\Omega_m;\mathcal{H})}\leq6\Delta(\sum_i\|z^i\|^2)^{1/2}\leq
12\Delta(\sum_i\|g_i\|^2)^{1/2}$ and $\mathbb{E}\varepsilon_i\widetilde H=Rz^i$, so
$\mathbb{E}\varepsilon_iQ\widetilde H=g_i$. For $\theta_1,\dots,\theta_m\in G^*$, the
Cauchy–Schwarz inequality gives

$$
\Bigl|\sum_i\theta_i(g_i)\Bigr|=\Bigl|\mathbb{E}\Bigl(\sum_i\varepsilon_i\theta_i\Bigr)(Q\widetilde H)\Bigr|
\leq12\Delta\Bigl(\sum_i\|g_i\|^2\Bigr)^{1/2}\Bigl(\mathbb{E}\Bigl\|\sum_i\varepsilon_i\theta_i\Bigr\|^2\Bigr)^{1/2},
$$

and the supremum over $\sum_i\|g_i\|^2\leq1$ is $(\sum_i\|\theta_i\|^2)^{1/2}$ by
{prf:ref}`lem-finite-sum-duality`. Hence $c_m(G^*)\leq12\Delta$.
:::

:::{prf:lemma} One Walsh norm under cotype
:label: lem-cotype-walsh-scale

Let $2\leq q,r<\infty$ and $t=\max\{q,r\}$. Let $X$ be a nonzero real Banach space with the
approximation property such that $H=C_q(X)C_r(X^*)<\infty$, and let $m\geq16$ be an integer with
$m^{1/t}\geq2211840H(\log_2m)^3$. Then $w_s(X)\leq1/2$ for $s=4m^3+20m+2$.
:::

:::{prf:proof}
Put $C_F=C_q(X)$ and $C_Y=C_r(X^*)$. Since $X^*\neq0$ by
{prf:ref}`cor-norming-functionals`, both constants are at least $1$ by
{prf:ref}`lem-type-cotype-basic`. Let $D_f=C_Fm^{1/2-1/q}$,
$\Delta=C_Ym^{1/2-1/r}$, and $D_g=12\Delta$; by {prf:ref}`lem-type-cotype-basic`,
$c_m(X)\leq D_f$ and $c_m(X^*)\leq\Delta$. Define $a$ and $b$ as in
{prf:ref}`lem-walsh-growth`. Then $ma=m^{1/r}/(576C_Y)$ and $mb=m^{1/q}/(48C_F)$, so

$$
\min\{ma,mb\}\geq\frac{m^{1/t}}{576H}\geq3840(\log_2m)^3.
$$

For $m\geq16$, $d=\lceil2\log_2m\rceil$ satisfies $4\leq d<m$, $d\leq\frac94\log_2m$, and
$d+1\leq\frac52\log_2m$, so $80d(d+1)^2\leq3840(\log_2m)^3$. Thus the hypotheses of
{prf:ref}`lem-walsh-growth` hold.

Let $N\geq0$ and $x\in L_2(V_N;X)$ nonzero, and let $E$ be the span of its values. Let $G$, $J$,
and $\iota$ be given by {prf:ref}`lem-compact-domain`, so that $c_m(G^*)\leq D_g$. By the
approximation property $J$ is an operator-norm limit of operators of finite rank, and
{prf:ref}`prop-finite-rank-walsh-decay` gives $w_N(J)\leq2\rho_N$. With $z(u)=\iota x(u)$,
$\|z\|_{L_2}\leq\|x\|_{L_2}$ and $W_Nx=W_N^Jz$, so $\|W_Nx\|\leq2\rho_N\|x\|$. Hence
$w_N(X)\leq2\rho_N$. For $N=s=n_0+4m$, where $n_0=4m(m^2+4)+2$, $\rho_s=1/4$.
:::

:::{prf:proposition} A polynomial scale under cotype
:label: prop-cotype-walsh-scale

Let $2\leq q,r<\infty$, $t=\max\{q,r\}$, $B_t=2211840(6t/(e\log2))^3$, and $D_t=48B_t^{6t}$. Let
$X$ be a nonzero real Banach space with the approximation property such that
$H=C_q(X)C_r(X^*)<\infty$, and let $m=\lceil(\max\{16,B_tH\})^{2t}\rceil$ and $s=4m^3+20m+2$.
Then $w_s(X)\leq1/2$ and $s\leq D_tH^{6t}$.
:::

:::{prf:proof}
Since $X^*\neq0$ by {prf:ref}`cor-norming-functionals`, $C_q(X),C_r(X^*)\geq1$ by
{prf:ref}`lem-type-cotype-basic`, so $H\geq1$ and $B_tH>16$, so
$m^{1/(2t)}\geq B_tH$ and $m\geq16$. The maximum of $u^{-1/(6t)}\log u$ over $u>1$ is $6t/e$, so
$(\log_2m)^3\leq(6t/(e\log2))^3m^{1/(2t)}$ and
$2211840H(\log_2m)^3\leq B_tHm^{1/(2t)}\leq m^{1/t}$. {prf:ref}`lem-cotype-walsh-scale` gives
$w_s(X)\leq1/2$. Finally $s\leq6m^3$ as $m\geq4$, and $m\leq(B_tH)^{2t}+1\leq2(B_tH)^{2t}$, so
$s\leq48B_t^{6t}H^{6t}$.
:::

:::{prf:theorem} Cotype of $X$ and $X^*$ with restricted exponents
:label: thm-pisier-cotype

Let $2\leq q,r<\infty$ with $1/q+1/r>1/2$, and let $X$ be a real Banach space with a Schauder
basis or, more generally, with a family $(E_i)_{i\in I}$ of finite-dimensional subspaces, directed
by inclusion, whose union is dense, and bounded linear projections $P_i$ of $X$ onto $E_i$ with
$\sup_i\|P_i\|<\infty$. If $C_q(X)<\infty$ and $C_r(X^*)<\infty$, then $X$
is $K$-convex.
:::

{prf:ref}`thm-pisier-cotype` is given here without proof. The restriction $1/q+1/r>1/2$ can be
removed: {prf:ref}`thm-cotype-k-convexity` does this for every space with the approximation
property; these include the spaces with a Schauder basis ([](#sec-schauder-bases)).

:::{prf:theorem} $K$-convexity from cotype of $X$ and $X^*$
:label: thm-cotype-k-convexity

Let $2\leq q,r<\infty$, $t=\max\{q,r\}$, $B_t=2211840(6t/(e\log2))^3$, $D_t=48B_t^{6t}$, and
$A_t=9000D_t(\log(6000D_t^2)+12t)$. Let $X$ be a nonzero real Banach space with the
approximation property such that $H=C_q(X)C_r(X^*)<\infty$. Then

$$
K(X)\leq A_tH^{6t}(1+\log H)\leq A_tH^{6t+1};
$$

in particular $X$ is $K$-convex, with $K(X)$ bounded by a constant
depending only on $q$, $r$, $C_q(X)$, and $C_r(X^*)$.
:::

:::{prf:proof}
By {prf:ref}`prop-cotype-walsh-scale` and {prf:ref}`thm-walsh-k-convexity`, whose bound
increases with $s$,

$$
K(X)\leq9000D_tH^{6t}\bigl(\log(6000D_t^2)+12t\log H\bigr)\leq A_tH^{6t}(1+\log H),
$$

and $1+\log H\leq H$ since $H\geq1$.
:::

:::{prf:corollary} A smaller exponent
:label: cor-cotype-k-convexity-improved

Let $2\leq q,r<\infty$ and $t=\max\{q,r\}$. There is a constant $A_t'$ depending only on $t$ such
that every nonzero real Banach space $X$ with the approximation property and
$H=C_q(X)C_r(X^*)<\infty$ satisfies $K(X)\leq A_t'H^{3t}(\log(2H))^{9t+1}$.
:::

:::{prf:proof}
Let $L_H=\log(2H)\geq\log2$, $C_t=(100t)^6$, and $m=\lceil(C_tHL_H^3)^t\rceil$; then $H\geq1$,
$C_tHL_H^3>16$, and $m\leq2(C_tHL_H^3)^t$. Since $\log C_t\leq20t$ for $t\geq2$, $\log H\leq L_H$,
$\log L_H\leq L_H$, and $\log2\leq L_H$,

$$
\log_2m\leq\frac{\log2+t(20t+4L_H)}{\log2}\leq\frac{1+20t^2/\log2+4t}{\log2}L_H\leq50t^2L_H,
$$

using $\log2\geq2/3$ and $t\geq2$. As $C_t=10^{12}t^6\geq2211840(50t^2)^3$,
$m^{1/t}\geq C_tHL_H^3\geq2211840H(\log_2m)^3$. {prf:ref}`lem-cotype-walsh-scale` gives
$w_s(X)\leq1/2$ for $s=4m^3+20m+2\leq6m^3\leq48C_t^{3t}H^{3t}L_H^{9t}$. Then
$\log(6000s^2)\leq c_t+6t\log H+18t\log L_H\leq(c_t/\log2+24t)L_H$ with
$c_t=\log(6000\cdot48^2C_t^{6t})$, and {prf:ref}`thm-walsh-k-convexity` gives the claim with
$A_t'=9000\cdot48C_t^{3t}(c_t/\log2+24t)$.
:::

% history

Orlicz showed in 1933 that the terms of an unconditionally convergent series in $L^p$ have norms
that are summable to the power $\max\{p,2\}$ {cite:p}`Orlicz1933`, which is a statement on
cotype. The general notions arose in the early 1970s, in work of Rosenthal and Maurey on the
factorisation of operators through $L^p$ and of Hoffmann-Jørgensen on sums of independent random
vectors {cite:p}`HoffmannJorgensen1974`; the story is told in Section 1 of {cite}`Maurey2003`.
Beck, Giesy, and James had studied before that the spaces that do not contain $\ell_1^n$
uniformly. Pisier proved in 1973 that they are the spaces of type $p$ for some $p>1$
{cite:p}`Pisier1973`.

Maurey and Pisier introduced $K$-convexity in 1976, because type $p$ of a $K$-convex space
amounts to cotype $p/(p-1)$ of its dual, and conjectured that every space of type $p>1$ is
$K$-convex {cite:p}`MaureyPisier1976`. Pisier proved the conjecture in a paper of 1982, with the
characterisation by a holomorphic semigroup that is quoted at the beginning (Theorem 2.1 and
Remark 2.3 of {cite}`Pisier1982`). {prf:ref}`lem-pisier-commuting-projections` and
{prf:ref}`thm-pisier-cotype` come from a seminar lecture of Pisier of 1981 {cite:p}`Pisier1981`.
For $q=r=2$ Pisier had shown before that a space with the approximation property is even
isomorphic to a Hilbert space {cite:p}`Pisier1980Factorisation`. The lecture conjectures that
the restriction $1/q+1/r>1/2$ can be removed (Remark 2(iii), p. VII.1 of {cite}`Pisier1981`) and
indicates that its method gives the theorem for spaces with the bounded approximation property
(p. VII.9 of {cite}`Pisier1981`). Hinrichs compared type and $K$-convexity of operators with
Walsh norms in 1996 and 1999. {prf:ref}`thm-hinrichs-walsh-type` is in the first paper, where
$w_n(T)$ is written $\omega_{2^n}(T)$ and $n^{-1/2}t_n(T)$ is written $\lambda_n(T)$
{cite:p}`Hinrichs1996`. In the second one $w_n(T)$ is $2^{-n/2}w_{2^n}(T)$, and $K(X)$ is
bounded, under the hypothesis of {prf:ref}`thm-walsh-k-convexity`, by a constant that depends
only on $s$ (Theorem 3.10, p. 136 of {cite}`Hinrichs1999`).

The restriction in the theorem of Pisier was removed, for spaces with the approximation
property, in a preprint of OpenAI of 2026, with a bound for $K(X)$ that depends only on the
exponents and the cotype constants (Theorem 1.1 and Corollary 1.2 of {cite}`OpenAI2026`). The
moment lifts, the growth of Walsh norms, and the factorisation through a compact operator are
from this preprint. Its version of {prf:ref}`lem-rank-two-coefficient` has an unspecified
positive lower bound depending only on $m$, $a$, and $b$, and the proof given here adapts its
argument (Lemma 3.1 of {cite}`OpenAI2026`). A preprint of Lupini of the same year makes this
coefficient estimate effective (Lemma 3.1 of {cite}`LupiniKConvexity2026`) and proves the
polynomial bounds for $K(X)$ in {prf:ref}`thm-walsh-k-convexity` and
{prf:ref}`thm-cotype-k-convexity` and in {prf:ref}`cor-type-k-convexity` (Theorems 1.1 and 1.3
and Corollary 1.2 of {cite}`LupiniKConvexity2026`). Neither preprint has been refereed.

The text follows these two preprints. {prf:ref}`prop-maurey-inverse` is due to Maurey (Remark 10
of {cite}`Maurey2003`), as is {prf:ref}`lem-derivative-logarithm`, which Maurey proves by the
three lines theorem (Lemma 14 and proof of Theorem 13 of {cite}`Maurey2003`); the proof by
harmonic measure is Lemma 2.3 of {cite}`LupiniKConvexity2026`.

% formalisation-note

The formalisation links on this page point to Tau Ceti, to the files `Atom.lean` and
`BochnerDual.lean` of the directory `TauCeti/MeasureTheory/Function/Lp`; `TypeCotype.lean`,
`Basic.lean`, and `Kahane.lean` of the directory
`TauCeti/Analysis/Normed/Module/RademacherSum`;
`TauCeti/Analysis/Fourier/BooleanCube/Walsh.lean`; and
`TauCeti/Analysis/Fourier/BooleanCube/Noise/Basic.lean`. In Tau Ceti the sign cube is the
set of the functions with values in the group of the units of $\mathbb{Z}$, for type and
cotype, or in $\mathbb{Z}/2$, for the Walsh functions. K-convexity and the Walsh norms were
not found in either library.
