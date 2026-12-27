(sec-bilipschitz-derivatives)=
# Derivatives of bi-Lipschitz maps

In finite dimensions, the derivative of a bi-Lipschitz bijection is invertible wherever it
exists. In infinite dimensions it is still injective with closed range, but it need not be onto,
for example in $\ell^2$; and a vector belongs to its range exactly when the inverse map has a
derivative in that direction. This page proves these facts, and it determines how
complicated the set of points at which the range contains a given vector can be. For a
bi-Lipschitz bijection of a Banach space that is Gâteaux differentiable everywhere, the set
is $\boldsymbol{\Pi}^0_3$; and in a separable Hilbert space every
$\boldsymbol{\Pi}^0_3$ set of real numbers is the trace of such a set on a line.

(sec-range-of-derivative)=
## The range of the derivative

:::{prf:definition} Directional and Gâteaux derivatives
:label: def-gateaux-derivative

Let $X$ and $Y$ be real Banach spaces, $W\subseteq X$ an open set, $F\colon W\to Y$ a map,
$x\in W$, and $u\in X$. The *directional derivative* of $F$ at $x$ in the direction $u$,
and the *one-sided directional derivative*, are the limits

$$
 F'(x;u)=\lim_{t\to0}\frac{F(x+tu)-F(x)}t,
 \qquad
 F'_+(x;u)=\lim_{t\downarrow0}\frac{F(x+tu)-F(x)}t
$$

in the norm of $Y$, when they exist. The map $F$ is *Gâteaux differentiable* at $x$ if
there is an operator $DF(x)\in B(X,Y)$, its *Gâteaux derivative*, such that
$F'(x;u)=DF(x)u$ for every $u\in X$. It is of *class $C^1$*
on $W$ if it is Gâteaux differentiable at every point of $W$ and $x\mapsto DF(x)$ is
continuous from $W$ to $B(X,Y)$ with the operator norm. In that case
$F(x+h)=F(x)+DF(x)h+o(\|h\|)$ for $x\in W$, by the mean value inequality, so that
compositions of maps of class $C^1$ are of class $C^1$ and satisfy the chain rule.

We write $\operatorname{Lip}(F)$ for the least Lipschitz constant of a Lipschitz map $F$. A
bijection $g\colon X\to Y$ is *bi-Lipschitz* if it is $L$-bi-Lipschitz for some $L$
({prf:ref}`def-quasi-isometry`), that is, if $g$ and $g^{-1}$ are Lipschitz.
:::

:::{prf:theorem} The range of the derivative
:label: thm-bilipschitz-derivative-range

Let $g\colon X\to Y$ be a bi-Lipschitz bijection between real Banach spaces that is Gâteaux
differentiable at $y\in X$, and let $f=g^{-1}$.

1. $\|v\|\leq\operatorname{Lip}(f)\,\|Dg(y)v\|$ for every $v\in X$; hence $Dg(y)$ is
   injective and its range is closed.
2. If $v\in X$ and $u=Dg(y)v$, then $f'(g(y);u)$ exists and is equal to $v$.

:::

:::{prf:proof}
For $v\in X$ and $t\neq0$ we have
$|t|\,\|v\|\leq\operatorname{Lip}(f)\,\|g(y+tv)-g(y)\|$. Dividing by $|t|$ and letting
$t\to0$ gives the inequality in (1). If $Dg(y)v_n\to u$, then $(v_n)$ is a Cauchy sequence by
this inequality, and its limit $v$ satisfies $Dg(y)v=u$. For (2), we have
$g(y+tv)=g(y)+tu+o(|t|)$, and $f$ is Lipschitz with $f(g(y+tv))=y+tv$, so
$f(g(y)+tu)=y+tv+o(|t|)$.
:::

In particular, if $g$ is a bi-Lipschitz bijection of a finite-dimensional space onto itself,
then $Dg(y)$ is invertible wherever it exists. {prf:ref}`ex-shift-derivative` shows that
this fails for the Hilbert space $\ell^2$.

:::{prf:proposition}
:label: prop-inverse-directional-derivative

Let $g$ be a bi-Lipschitz bijection of a real Banach space $E$ onto itself that is Gâteaux
differentiable at $y\in E$, and let $f=g^{-1}$. For every $u\in E$ the following are
equivalent:

1. $f'_+(g(y);u)$ exists;
2. $f'(g(y);u)$ exists;
3. $u$ belongs to the range of $Dg(y)$.

If they hold, then $f'(g(y);u)$ is the unique $v\in E$ with $Dg(y)v=u$.
:::

:::{prf:proof}
By {prf:ref}`thm-bilipschitz-derivative-range`, (3) implies (2) and the last assertion, and
(2) implies (1). Suppose that $v=f'_+(g(y);u)$ exists. Then $f(g(y)+tu)=y+tv+o(t)$ as
$t\downarrow0$. Applying the Lipschitz map $g$ gives

$$
 g(y)+tu=g(y+tv)+o(t)=g(y)+t\,Dg(y)v+o(t),
$$

so $u=Dg(y)v$.
:::

:::{prf:definition}
:label: def-derivative-range-sets

Let $g$ be a bi-Lipschitz bijection of a real Banach space $E$ onto itself that is Gâteaux
differentiable at every point. Let $C_g$ be the set of the $y\in E$ such that $Dg(y)$ is not
onto, and for $u\in E$ let $R_u(g)$ be the set of the $y\in E$ such that $u$ belongs to the
range of $Dg(y)$.
:::

:::{prf:proposition}
:label: prop-directional-derivative-pi03

Let $F\colon X\to Y$ be a continuous map between real Banach spaces and $u\in X$. The set of
the $x\in X$ at which $F'_+(x;u)$ exists is $\boldsymbol{\Pi}^0_3$ in $X$. Consequently, if
$g$ is a bi-Lipschitz bijection of a real Banach space $E$ onto itself, $u\in E$, and
$\ell\colon\mathbb{R}\to E$ is a continuous map such that $g$ is Gâteaux differentiable at
every point of $\ell(\mathbb{R})$, then

$$
 \{z\in\mathbb{R}:u\text{ belongs to the range of }Dg(\ell(z))\}
$$

is $\boldsymbol{\Pi}^0_3$ in $\mathbb{R}$; and if $g$ is Gâteaux differentiable at every point,
then $R_u(g)$ is $\boldsymbol{\Pi}^0_3$ in $E$.
:::

:::{prf:proof}
For $r>0$ let $Q_r(x)=(F(x+ru)-F(x))/r$. The set in the first assertion is

$$
 \bigcap_{j\geq1}\ \bigcup_{N\geq1}\
 \bigcap_{\substack{r,s\in\mathbb{Q}\\0<r,s<1/N}}
 \{x\in X:\|Q_r(x)-Q_s(x)\|\leq1/j\}.
$$

Indeed, if the limit exists, then $x$ belongs to this set. Conversely, let $x$ belong to it. Since
$r\mapsto Q_r(x)$ is continuous, the inequalities hold for all real $r,s\in(0,1/N)$, so
$Q_r(x)$ converges as $r\downarrow0$ because $Y$ is complete. The sets in braces are closed, so
the displayed set is $\boldsymbol{\Pi}^0_3$. For the other assertions let $f=g^{-1}$ and let
$K$ be the set of the points at which $f'_+(\,\cdot\,;u)$ exists. By
{prf:ref}`prop-inverse-directional-derivative` the two sets are the preimages of $K$
under the continuous maps $g\circ\ell$ and $g$, so they are $\boldsymbol{\Pi}^0_3$ by
{prf:ref}`prop-hierarchy-closure`.
:::

:::{prf:remark} Functions of one real variable
:label: rem-nondifferentiability-sets

For Lipschitz functions $\mathbb{R}\to\mathbb{R}$ the sets of the points of
non-differentiability are the $\boldsymbol{\Sigma}^0_3$ sets of Lebesgue measure zero. That they
are $\boldsymbol{\Sigma}^0_3$ is easy to see, and they are null by Lebesgue's theorem. That every such set occurs is Zahorski's theorem, which is given here without proof. Adding a linear function $x\mapsto cx$, with $c$ large,
makes the function an increasing bi-Lipschitz bijection of $\mathbb{R}$ with the same points of
non-differentiability. At the image of such a
point the inverse map is not differentiable either, by
{prf:ref}`prop-inverse-directional-derivative` applied to the inverse map. Compare
{prf:ref}`thm-pi03-line-traces`, where the map itself is differentiable everywhere, and the set
of the parameters on a line at which its inverse has no derivative in a fixed direction $u$ need not
be null: there $u$ need not be tangent to the line.
:::

(sec-stopped-cycles)=
## Rotations that stop at a given scale

The aim of this section is a family of bi-Lipschitz bijections $q_z$ of $\ell^2$, $z\in\mathbb{R}$,
whose derivative at $0$ is onto when $z$ belongs to a given $\boldsymbol{\Sigma}^0_2$ set and is the
unilateral shift for the other $z$.

:::{prf:definition} The shift and permutations of the coordinates
:label: def-coordinate-permutations

Let $H=\ell^2$ be the real Hilbert space of the square summable sequences $v=(v_j)_{j\geq1}$, with
the standard orthonormal basis $(e_j)_{j\geq1}$. The *unilateral shift* $S\in B(H)$ is the
isometry with $Se_j=e_{j+1}$; its range is $e_1^\perp$. A permutation $p$ of the indices acts on $H$ by
the orthogonal operator $v\mapsto\sum_jv_je_{p(j)}$, which is called the permutation of the coordinates
by $p$.
:::

:::{prf:definition} Radial three-cycles
:label: def-radial-three-cycles

Let $H$ be as in {prf:ref}`def-coordinate-permutations`.
For distinct indices $i,j$ and an angle $\alpha$ let $R_{i,j}(\alpha)\in B(H)$ be the rotation
that maps $(v_i,v_j)$ to
$(v_i\cos\alpha-v_j\sin\alpha,\,v_i\sin\alpha+v_j\cos\alpha)$ and fixes the other coordinates.
Let

$$
 a(t)=\begin{cases}
 \pi/2&\text{if }0\leq t\leq1/2,\\
 (\pi/2)\sin^2(\pi t)&\text{if }1/2\leq t\leq1,\\
 0&\text{if }t\geq1.
 \end{cases}
$$

Let $p=(i,j,k)$ be a triple of distinct indices. It also denotes the cycle
$i\mapsto j\mapsto k\mapsto i$. For $r>0$ let

$$
 T_{p,r}(v)=R_{k,i}\bigl(a(\|v\|/r)\bigr)\,R_{i,j}\bigl(a(\|v\|/r)\bigr)v
 \qquad(v\in H),
$$

and let $T_{p,0}$ be the identity. Let $p_n=(1,2n,2n+1)$ for
$n\geq1$. For a sequence $\mathbf{r}=(r_n)_{n\geq1}$ in $[0,\infty)$ let

$$
 P^{\mathbf{r}}_N=T_{p_N,r_N}\circ\cdots\circ T_{p_1,r_1}\qquad(N\geq1).
$$
:::

:::{prf:lemma} Properties of radial three-cycles
:label: lem-radial-three-cycles

Let $p=(i,j,k)$ be a triple of distinct indices and $r>0$. The map $T=T_{p,r}$ is a bijection of $H$
such that

1. $\|T(v)\|=\|v\|$ for every $v$;
2. $T(v)=v$ if $\|v\|\geq r$, and also if $v_i=v_j=v_k=0$;
3. $T$ is the permutation of the coordinates by $p$ on the ball $\|v\|\leq r/2$;
4. $T$ and $T^{-1}$ are of class $C^1$, with Lipschitz constants at most $144$.

:::

:::{prf:proof}
Rotations preserve the norm, so the angles for $v$ and for $T(v)$ are the same, and $T$ is
inverted by the rotations with the opposite angles in the reverse order. This gives (1). Since
$a=0$ on $[1,\infty)$ and the rotations fix the vectors with $v_i=v_j=v_k=0$, we have (2). If $\|v\|\leq r/2$, the angle is $\pi/2$. Now
$R_{i,j}(\pi/2)$ maps $e_i$ to $e_j$ and $e_j$ to $-e_i$, and $R_{k,i}(\pi/2)$ maps $e_k$ to $e_i$
and $e_i$ to $-e_k$; so the product maps $e_i$, $e_j$, $e_k$ to $e_j$, $e_k$, $e_i$. This is (3).

The function $a$ is of class $C^1$, with $|a'|\leq\pi^2/2<5$. The map
$V(v)=R_{i,j}(a(\|v\|/r))v$ is linear for $\|v\|\leq r/2$ and the identity for $\|v\|\geq r$. It is
of class $C^1$, and for $0<\|v\|<r$ its derivative is

$$
 DV(v)h=R_{i,j}(\alpha)h
 +a'(\|v\|/r)\,\frac{\langle v,h\rangle}{r\|v\|}\,R_{i,j}'(\alpha)v,
 \qquad\alpha=a(\|v\|/r),
$$

which has norm at most $6\|h\|$. So $V$ has Lipschitz constant at most $6$. The same holds for the
factor with $R_{k,i}$ and for the inverses, so the Lipschitz constants of $T$ and $T^{-1}$ are at
most $36$, and so at most $144$. The value of the constant plays no role.
:::

:::{prf:lemma}
:label: lem-three-cycle-products

Let $\mathbf{r}=(r_n)_{n\geq1}$ be a sequence in $[0,\infty)$ with $r_{n+1}\leq r_n/3$ for every $n$.
Then the maps $P^{\mathbf{r}}_N$ and their inverses have Lipschitz constant at most $144$, for every $N$.
:::

:::{prf:proof}
All the factors preserve the norm, so by the
chain rule the derivative of $P^{\mathbf{r}}_N$ at $v$ is a product of derivatives of the factors
$T_{p_n,r_n}$ at points of norm $\|v\|$. By (2) and (3) of
{prf:ref}`lem-radial-three-cycles` and the continuity of the derivative, the derivative of
$T_{p_n,r_n}$ at a point $w$ is orthogonal unless $r_n/2<\|w\|<r_n$. These intervals are
disjoint, so at most one factor of the product is not orthogonal, and the product has norm at
most $144$. The mean value inequality gives the assertion for $P^{\mathbf{r}}_N$, and the argument
for the inverses is the same.
:::

:::{prf:lemma}
:label: lem-radius-dependence

Let $p$ be a triple of distinct indices, $r,s\geq0$, and $v\in H$. Then
$\|T_{p,r}(v)-T_{p,s}(v)\|\leq10|r-s|$, and the same holds for the inverses. If $\mathbf{r}$ and
$\mathbf{s}$ are sequences in $[0,\infty)$, then

$$
 \|P^{\mathbf{r}}_N(v)-P^{\mathbf{s}}_N(v)\|\leq10\sum_{n=1}^N|r_n-s_n|
 \qquad(N\geq1),
$$

and the same holds for the inverses.
:::

:::{prf:proof}
For $v=0$ the left-hand sides are $0$. Let $t=\|v\|>0$. The function $r\mapsto t\,a(t/r)$, with the value $0$ at $r=0$, is continuous on
$[0,\infty)$, and for $r>0$ its derivative is $-a'(t/r)(t/r)^2$. This vanishes unless
$1/2<t/r<1$, and its absolute value is at most $5$. So the angles that define $T_{p,r}(v)$ and
$T_{p,s}(v)$ differ by at most $5|r-s|/t$, where the angle for the radius $0$ is $0$. The norm of
the difference of two rotations in the same plane is at most the difference of their angles.
Changing the two rotations one after the other changes the image of $v$ by at most
$2t\cdot5|r-s|/t=10|r-s|$. For the inverses the argument is the same.

On the sphere of the vectors of norm $t$, each factor of $P^{\mathbf{r}}_N$ is an orthogonal
operator that depends only on its radius and on $t$. Replace the radii $r_n$ by $s_n$ one after
the other. At each step the factors applied before the changed one lead to a vector of norm $t$,
and those applied after it preserve distances, so the value changes by at most $10|r_n-s_n|$.
:::

:::{prf:lemma}
:label: lem-c1-zero-set

Let $C\subseteq\mathbb{R}$ be closed. There is a function $\theta\colon\mathbb{R}\to[0,1]$ of class
$C^1$ with $\operatorname{Lip}(\theta)\leq1$ whose set of zeros is $C$. For every $z\in C$ we have
$\theta(z+h)=o(|h|)$ as $h\to0$.
:::

:::{prf:proof}
If $C=\mathbb{R}$, let $\theta=0$. Otherwise let $(I_j)_{j\geq1}$ be a sequence of bounded open
intervals with union $\mathbb{R}\setminus C$. For $I_j=(b,c)$ let $\eta_j(z)=(z-b)^2(c-z)^2$ for
$z\in I_j$ and $\eta_j(z)=0$ for the other $z$; this function is of class $C^1$. Let

$$
 \theta=\sum_{j\geq1}\frac{2^{-j}\eta_j}{1+\|\eta_j\|_\infty+\|\eta_j'\|_\infty}.
$$

The series and the series of the derivatives converge uniformly, so $\theta$ is of class $C^1$,
with values in $[0,1]$ and $|\theta'|\leq1$, and $\theta(z)=0$ exactly when $z\in C$. Since
$\theta\geq0$, its derivative vanishes at its zeros, which is the last assertion.
:::

:::{prf:definition} Cycles stopped at a $\boldsymbol{\Sigma}^0_2$ set
:label: def-stopped-cycles

Let $(C_n)_{n\geq1}$ be an increasing sequence of closed subsets of $\mathbb{R}$, let
$B=\bigcup_nC_n$, a $\boldsymbol{\Sigma}^0_2$ set, and let $\delta>0$. Choose functions $\theta_n$ as in {prf:ref}`lem-c1-zero-set`
with the sets of zeros $C_n$, where $\theta_n=1$ if $C_n=\varnothing$, and for
$z\in\mathbb{R}$ and $v\in H$ let

$$
 r_n(z)=\delta3^{-n}\prod_{k=1}^n\theta_k(z),
 \qquad
 q_z(v)=\lim_{N\to\infty}T_{p_N,r_N(z)}\circ\cdots\circ T_{p_1,r_1(z)}(v).
$$

The limit exists by (1) and (2) of {prf:ref}`lem-radial-three-cycles`: the factors preserve the norm,
and the $n$-th one fixes the vectors of norm at least $\delta3^{-n}$; so for every $v$ the
sequence is eventually constant. We also write $q(v,z)=q_z(v)$. For $j\geq0$ let $U_j\in B(H)$ be
the permutation of the coordinates by the cycle
$p_j\circ\cdots\circ p_1=(1,2,\dots,2j+1)$; so $U_0$ is the identity.
:::

:::{prf:proposition}
:label: prop-stopped-cycles

In the situation of {prf:ref}`def-stopped-cycles`, the following hold.

1. For every $z$ the map $q_z$ is a bijection of $H$ that preserves the norm, and
   $\operatorname{Lip}(q_z)\leq144$ and $\operatorname{Lip}(q_z^{-1})\leq144$.
2. For $z,w\in\mathbb{R}$ and $v\in H$ we have $\|q_z(v)-q_w(v)\|\leq8\delta|z-w|$ and
   $\|q_z^{-1}(v)-q_w^{-1}(v)\|\leq8\delta|z-w|$.
3. The maps $(v,z)\mapsto q_z(v)$ and $(v,z)\mapsto q_z^{-1}(v)$ are of class $C^1$ on
   $(H\setminus\{0\})\times\mathbb{R}$. For $v\neq0$ the operator $Dq_z(v)$ is invertible,
   $\|Dq_z(v)\|\leq144$, $\|Dq_z(v)^{-1}\|\leq144$, and the derivative of $z\mapsto q_z(v)$ has norm at
   most $8\delta$.
4. For every $z$ the map $q$ is Gâteaux differentiable at $(0,z)$ as a map on
   $H\oplus_2\mathbb{R}$, and $Dq(0,z)(v,d)=L_zv$, where $L_z=U_{n-1}$ if $z\in B$ and $n$ is the least
   index with $z\in C_n$, and $L_z=S$ if $z\notin B$. So $L_z$ is an isometry, with range $H$ if
   $z\in B$ and $e_1^\perp$ if $z\notin B$.
:::

:::{prf:proof}
We have $0\leq r_{n+1}\leq r_n/3$. A product of $n$ functions with values in $[0,1]$ and Lipschitz
constants at most $1$ has Lipschitz constant at most $n$, so
$\operatorname{Lip}(r_n)\leq\delta n3^{-n}$ and
$\sum_n\operatorname{Lip}(r_n)\leq\delta\sum_nn3^{-n}=3\delta/4$.

For (1) and (2), fix $z$. If $\|v\|\geq\delta3^{-N}$, then $q_z(v)=P_N(v)$, where $P_N$ is the
product of the first $N$ factors, and $P_N^{-1}(v)$ does not depend on $N$ as long as this
inequality holds. So the limits of $P_N$ and of $P_N^{-1}$ exist and are inverse to each other.
The Lipschitz bounds pass to the limit from {prf:ref}`lem-three-cycle-products`, and
{prf:ref}`lem-radius-dependence` gives (2) with the constant $10\cdot3\delta/4\leq8\delta$.

For (3), let $v_0\neq0$ and $z_0\in\mathbb{R}$, and consider $v$ with $\|v\|>\|v_0\|/2$. The factors with
$\delta3^{-n}\leq\|v_0\|/2$ are the identity at such $v$. Among the finitely many others, a factor
with $r_n(z_0)>0$ is of class $C^1$ in $(v,z)$ near $(v_0,z_0)$ by its formula. If $r_n(z_0)=0$,
then $r_n(z)<\|v_0\|/2$ for $z$ near $z_0$, and the factor is again the identity. So near $(v_0,z_0)$
both maps are finite compositions of maps of class $C^1$. The chain rule for the compositions of
$q_z$ and $q_z^{-1}$ shows that $Dq_z(v)$ is invertible, and the bounds follow from (1) and (2).

For (4), let $(v,d)\in H\oplus_2\mathbb{R}$ and let $t\to0$, $t\neq0$; we may assume that $v\neq0$.
Suppose first that $z\in B$ and that $n$ is the least index with $z\in C_n$. Then $r_j(z)>0$ for
$j<n$. So for small $|t|$ the first $n-1$ factors of $q_{z+td}$ act on vectors of norm
$|t|\,\|v\|$ as the permutations $p_1,\dots,p_{n-1}$. By the last assertion of
{prf:ref}`lem-c1-zero-set`,

$$
 r_n(z+td)\leq\delta3^{-n}\theta_n(z+td)=o(|t|),
$$

and the later radii are not larger. So for small $|t|$ all the factors from the $n$-th on fix the
vectors of norm $|t|\,\|v\|$, and $q_{z+td}(tv)=tU_{n-1}v$.

Suppose now that $z\notin B$, so that $r_n(z)>0$ for every $n$. If $v$ is in the span of
$e_1,\dots,e_{2N}$, then for small $|t|$ the first $N$ factors of $q_{z+td}$ map $tv$ to
$tU_Nv=tSv$. This vector is in the span of $e_2,\dots,e_{2N+1}$, so by (2) of
{prf:ref}`lem-radial-three-cycles` it is fixed by all the later factors, whatever their radii
are; so $q_{z+td}(tv)=tSv$. For a general $v$ and a finitely supported $v'$ we have, by (1),

$$
 \Bigl\|\frac{q_{z+td}(tv)}t-Sv\Bigr\|
 \leq145\,\|v-v'\|+\Bigl\|\frac{q_{z+td}(tv')}t-Sv'\Bigr\|,
$$

and the last term is $0$ for small $|t|$. Since $\|v-v'\|$ can be made arbitrarily small, the left
side tends to $0$. In both cases $q(0,z)=0$, and the limit $L_zv$ is linear and bounded in $(v,d)$.
:::

:::{prf:example} The shift as a derivative
:label: ex-shift-derivative

Let $C_n=\varnothing$ for every $n$ and $\delta=1$. Then $r_n(z)=3^{-n}$, and $q_z$ does not depend
on $z$. We write $q_*\colon H\to H$ for this map. It is a bi-Lipschitz bijection
that preserves the norm and is of class $C^1$ on $H\setminus\{0\}$, where its derivative is
invertible. At $0$ it is Gâteaux differentiable, and $Dq_*(0)=S$ is not onto. By
{prf:ref}`prop-inverse-directional-derivative`, the inverse map is not Gâteaux
differentiable at $0$: it has a derivative at $0$ in the direction $u$ if and only if $u\perp e_1$.
:::

:::{prf:remark} Cubes
:label: rem-derivative-cube

The set of the points at which the derivative is not onto can also contain a cube. If $(c_j)$ is a
sequence of positive numbers with $c_j\to0$, there is a bi-Lipschitz bijection $g$ of $\ell^2$ whose
restriction to the cube $\{x\in\ell^2:|x_j|\leq c_j\text{ for all }j\}$ is affine, with values in a
hyperplane, and such that at every point of the cube the Gâteaux derivative of $g$ exists and is
not onto.
:::

(sec-line-traces)=
## Traces on lines

The maps of [](#sec-stopped-cycles) for countably many $\boldsymbol{\Sigma}^0_2$ sets are
now put together in one Hilbert space.

:::{prf:definition}
:label: def-line-trace-map

Let $A\subseteq\mathbb{R}$ be a $\boldsymbol{\Pi}^0_3$ set, and write

$$
 A=\bigcap_{m\geq1}B_m,\qquad B_m=\bigcup_{n\geq1}C_{m,n},
$$

where the sets $C_{m,n}$ are closed and increase with $n$. Let $\delta_m=2^{-m}$, and let $q_{m,z}$
be the maps $q_z$ of {prf:ref}`def-stopped-cycles` for the sequence $(C_{m,n})_{n\geq1}$ and
$\delta=\delta_m$. With $H$ and $e_1$ as in {prf:ref}`def-coordinate-permutations`, let $E$ be
the Hilbert space of the families

$$
 y=(x_0,(x_m)_{m\geq1},\rho,\sigma,z),
 \qquad x_m\in H,\quad\rho,\sigma,z\in\mathbb{R},
$$

with $\|y\|^2=\sum_{m\geq0}\|x_m\|^2+\rho^2+\sigma^2+z^2<\infty$. Let
$h(t)=\sqrt{1+t^2}-1$ for $t\in\mathbb{R}$, so that $h(0)=0$, $\operatorname{Lip}(h)\leq1$, and
$h'(t)=t/\sqrt{1+t^2}$ is a bijection of $\mathbb{R}$ onto $(-1,1)$. With the map $q_*$ of
{prf:ref}`ex-shift-derivative`, let

$$
 g(y)=\bigl(q_*(x_0)+h(\rho)e_1,\
 (q_{m,z}(x_m)+\delta_mh(\sigma)e_1)_{m\geq1},\ \rho,\sigma,z\bigr)
 \qquad(y\in E).
$$

The space $E$ does not depend on $A$.
:::

:::{prf:proposition}
:label: prop-line-trace-map

The map $g$ of {prf:ref}`def-line-trace-map` is a bi-Lipschitz bijection of $E$ onto itself
and is Gâteaux differentiable at every point. At $y=(x_0,(x_m)_{m\geq1},\rho,\sigma,z)$ its
derivative maps $(v_0,(v_m)_{m\geq1},\alpha,\beta,\gamma)$ to

$$
 \bigl(L_0v_0+h'(\rho)\alpha e_1,\
 (L_mv_m+\gamma k_m+\delta_mh'(\sigma)\beta e_1)_{m\geq1},\ \alpha,\beta,\gamma\bigr),
$$

where $L_0=Dq_*(x_0)$ and, for $m\geq1$, $L_m$ is the derivative of $q_{m,z}$ at $x_m$ and $k_m$ is
the derivative of $w\mapsto q_{m,w}(x_m)$ at $w=z$; these exist by
{prf:ref}`prop-stopped-cycles`. Moreover

$$
 C_g=\{y\in E:x_0=0\}\cup\bigcup_{m\geq1}\{y\in E:x_m=0,\ z\notin B_m\}.
$$
:::

:::{prf:proof}
Let $g_0$ be the map defined by the same formula without the terms that contain $h$. It maps $E$ into
$E$, because $q_*$ and the maps $q_{m,z}$ preserve the norm. By (1) and (2) of
{prf:ref}`prop-stopped-cycles`,

$$
 \|q_{m,z}(x_m)-q_{m,w}(x_m')\|\leq144\,\|x_m-x_m'\|+8\delta_m|z-w|
 \qquad(m\geq1),
$$

and $\operatorname{Lip}(q_*)\leq144$. Since $\sum_m\delta_m^2<\infty$, the map $g_0$ is Lipschitz. The
same estimate holds for the inverse maps, so $g_0$ is bijective with a Lipschitz inverse, which is given by the maps $q_*^{-1}$ and $q_{m,z}^{-1}$.
The map $g$ is the composition of $g_0$ with the map that adds $h(\rho)e_1$ to $x_0$ and
$\delta_mh(\sigma)e_1$ to $x_m$. This one is Lipschitz, because $\operatorname{Lip}(h)\leq1$ and
$\sum_m\delta_m^2<\infty$, and so is its inverse, which subtracts the same terms. So $g$ is a
bi-Lipschitz bijection.

Fix $y$ and the direction $(v_0,(v_m)_{m\geq1},\alpha,\beta,\gamma)$. The component with the
index $0$ of the difference quotient of $g_0$ converges to $L_0v_0$ by
{prf:ref}`ex-shift-derivative`. By (3) and (4) of {prf:ref}`prop-stopped-cycles`, for $m\geq1$
the $m$-th component converges to $L_mv_m+\gamma k_m$ as $t\to0$, where $k_m=0$ if $x_m=0$; and
its norm is at most $144\,\|v_m\|+8\delta_m|\gamma|$ for every $t\neq0$. These bounds are square
summable in $m$ and do not depend on $t$, so the difference quotients converge in the norm of
$E$. Adding the derivatives of the terms with $h$ gives the formula. Since $\|L_m\|\leq144$ and
$\|k_m\|\leq8\delta_m$, it defines a bounded operator. So $g$ is Gâteaux differentiable at $y$,
with this derivative.

If $L_m$ is not onto for some $m\geq0$, take $w\in H$ outside the range of $L_m$. The vector of $E$ whose
$m$-th component is $w$ and whose other components are $0$ is not in the range of $Dg(y)$, because
$\alpha=\beta=\gamma=0$ for a preimage, and then $L_mv_m=w$. If every $L_m$ is onto, then
$\|L_m^{-1}\|\leq144$ for every $m$ by {prf:ref}`prop-stopped-cycles`, so every vector of $E$ has a
preimage in $E$. So $Dg(y)$ is onto if and only if every $L_m$ is onto. The operator $L_0$ is onto if and
only if $x_0\neq0$ ({prf:ref}`ex-shift-derivative`), and for $m\geq1$ the operator $L_m$ is onto unless
$x_m=0$ and $z\notin B_m$. This gives the formula for $C_g$.
:::

:::{prf:theorem} Traces on lines
:label: thm-pi03-line-traces

There are a real Hilbert space $E$, separable and infinite-dimensional, and a nonempty open set
$\Omega\subseteq E$, invariant under multiplication by positive numbers, for which the following
holds. Let $A\subseteq\mathbb{R}$ be a $\boldsymbol{\Pi}^0_3$ set. There are a bi-Lipschitz bijection
$g$ of $E$ onto itself, Gâteaux differentiable at every point, and injective affine maps
$\ell_u\colon\mathbb{R}\to E$ for $u\in\Omega$, such that for every $u\in\Omega$

1. $\ell_u(\mathbb{R})\subseteq C_g$;
2. $g\circ\ell_u$ is affine;
3. for $z\in\mathbb{R}$, the vector $u$ belongs to the range of $Dg(\ell_u(z))$ if and only if $z\in A$.

Consequently, the inverse $f=g^{-1}$ has a derivative at $g(\ell_u(z))$ in the direction $u$ if and only
if $z\in A$.
:::

:::{prf:proof}
Let $E$ and $g$ be as in {prf:ref}`def-line-trace-map`, and let $\Omega$ be the set of the vectors
$u=(u_0,(u_m)_{m\geq1},\alpha,\beta,\gamma)$ of $E$ with $|\langle u_0,e_1\rangle|<|\alpha|$ and $\beta\neq0$.
It is open, nonempty, and invariant under multiplication by positive numbers, and it does not depend on $A$.

Consider a point $y=(x_0,(x_m)_{m\geq1},\rho,\sigma,z)$ with $x_m=0$ for every $m\geq0$. There $k_m=0$, the
operator $L_0$ is $S$, and for $m\geq1$ the operator $L_m$ is a permutation of the coordinates if
$z\in B_m$ and is $S$ if $z\notin B_m$. Since the range of $S$ is $e_1^\perp$,
{prf:ref}`prop-line-trace-map` shows that a vector $u\in E$ belongs to the range of $Dg(y)$ if and
only if

$$
 \langle u_0,e_1\rangle=h'(\rho)\alpha
 \quad\text{and}\quad
 \langle u_m,e_1\rangle=\delta_mh'(\sigma)\beta\ \text{ for every }m\geq1\text{ with }z\notin B_m;
$$

these conditions are sufficient because all the $L_m$ are isometries, so that the preimages of the vectors
$u_m-\delta_mh'(\sigma)\beta e_1$ are again square summable.

Let $u\in\Omega$. Since $h'$ is a bijection of $\mathbb{R}$ onto $(-1,1)$, there is $\rho_u$ with
$h'(\rho_u)=\langle u_0,e_1\rangle/\alpha$, and there is $\sigma_u$ such that $h'(\sigma_u)$ is different
from all the numbers $\langle u_m,e_1\rangle/(\delta_m\beta)$, $m\geq1$, since these are countably many. Let

$$
 \ell_u(z)=(0,(0)_{m\geq1},\rho_u,\sigma_u,z)\qquad(z\in\mathbb{R}).
$$

Then $\ell_u(z)\in C_g$ by {prf:ref}`prop-line-trace-map`, because its component $x_0$ is $0$, and

$$
 g(\ell_u(z))=\bigl(h(\rho_u)e_1,(\delta_mh(\sigma_u)e_1)_{m\geq1},\rho_u,\sigma_u,z\bigr)
$$

is affine in $z$. The first of the conditions above holds at $\ell_u(z)$, and for every $m$ with
$z\notin B_m$ the condition with the index $m$ fails. So $u$ belongs to the range of $Dg(\ell_u(z))$ if and
only if $z\in B_m$ for every $m$, that is, $z\in A$. The last assertion follows from
{prf:ref}`prop-inverse-directional-derivative`.
:::

By {prf:ref}`prop-directional-derivative-pi03`, the $\boldsymbol{\Pi}^0_3$ sets are the only ones that
can occur in this theorem.

:::{prf:corollary} Completeness for $\boldsymbol{\Pi}^0_3$
:label: cor-derivative-range-complete

Let $E$ and $\Omega$ be as in {prf:ref}`thm-pi03-line-traces`. There is a bi-Lipschitz bijection $g$ of $E$
onto itself, Gâteaux differentiable at every point, such that $R_u(g)$ is
$\boldsymbol{\Pi}^0_3$-complete for every $u\in\Omega$. Moreover, for every $u\in\Omega$ there is an injective
affine map $\ell_u\colon\mathbb{R}\to E$ with values in $C_g$ such that $\ell_u^{-1}(R_u(g))$ is
$\boldsymbol{\Pi}^0_3$-complete.
:::

:::{prf:proof}
Let $P\subseteq2^{\mathbb{N}\times\mathbb{N}}$ be the $\boldsymbol{\Pi}^0_3$-complete set of the matrices every row
of which is eventually $0$ ({prf:ref}`ex-complete-sets`). Enumerate $\mathbb{N}\times\mathbb{N}$ as
$(c_j)_{j\geq1}$ and let $J(x)=\sum_{j\geq1}2x(c_j)3^{-j}$. This is a homeomorphism of
$2^{\mathbb{N}\times\mathbb{N}}$ onto the Cantor set in $\mathbb{R}$. The set $P$ is a countable intersection of
countable unions of compact sets, and $J$ is injective, so $J(P)$ is $\boldsymbol{\Pi}^0_3$ in $\mathbb{R}$. If
$K$ is a $\boldsymbol{\Pi}^0_3$ subset of a zero-dimensional Polish space and $F$ is a continuous reduction
of $K$ to $P$, then $J\circ F$ is a continuous reduction of $K$ to $J(P)$. So $J(P)$ is
$\boldsymbol{\Pi}^0_3$-complete.

Apply {prf:ref}`thm-pi03-line-traces` to $A=J(P)$. For $u\in\Omega$ we have
$\ell_u^{-1}(R_u(g))=J(P)$. Since $\ell_u$ is continuous, it reduces $J(P)$ to $R_u(g)$, which is
therefore $\boldsymbol{\Pi}^0_3$-hard. It is $\boldsymbol{\Pi}^0_3$ by
{prf:ref}`prop-directional-derivative-pi03`.
:::

:::{prf:remark}
:label: rem-derivative-range-carrier

Let $g$, $\Omega$, and $\ell_u$ be as in {prf:ref}`thm-pi03-line-traces`, for $A=\mathbb{Q}$. Then the set
$R_u(g)\cap C_g$ is not $\boldsymbol{\Pi}^0_2$, for every $u\in\Omega$, because its
preimage under $\ell_u$ is $\mathbb{Q}$, which is not a $G_\delta$ set in $\mathbb{R}$ by the Baire
category theorem ({prf:ref}`thm-baire-category`). On the other hand, for
every $A$ the set $C_g$ of the map of {prf:ref}`def-line-trace-map` is contained in
$\bigcup_{m\geq0}\{y\in E:x_m=0\}$, a countable union of closed linear subspaces of infinite codimension,
and so in a $\boldsymbol{\Sigma}^0_2$ set that does not depend on $A$.
:::

% history

The derivatives in the directions of a space of infinitely many variables are named after
Gateaux, whose manuscripts on functionals were published by Lévy after Gateaux's death, the last
of them in 1922 {cite:p}`Gateaux1922`. The definition used here is the one in the paper of Ives
and Preiss (p. 344 of {cite}`IvesPreiss2000`).

For functions of one real variable the points of non-differentiability were described by
Zahorski in 1946 (Theorem 3 of {cite}`Zahorski1946`): every $\boldsymbol{\Sigma}^0_3$ set of
measure zero is the set of the points at which some Lipschitz function is not differentiable.
The remark after that theorem passes to increasing functions by adding a linear one, as in
{prf:ref}`rem-nondifferentiability-sets`. Fowler and Preiss gave a simpler proof in 2009, by a
topological argument in place of a geometric construction {cite:p}`FowlerPreiss2009`. The
argument for the difference quotients in the proof of {prf:ref}`prop-line-trace-map` is similar
to theirs for sums of functions of a real variable (Proposition 9 of {cite}`FowlerPreiss2009`).

Bi-Lipschitz bijections between Banach spaces of infinite dimension were studied by Ives in a
thesis of 1998 {cite:p}`Ives1998`. It contains {prf:ref}`thm-bilipschitz-derivative-range`
(Theorem 3.2.1 of {cite}`Ives1998`), the radial three-cycles with the constant $144$ (Lemma
3.3.4 of {cite}`Ives1998`), where they are shown to be Fréchet differentiable away from the
origin, and the map $q_*$ of {prf:ref}`ex-shift-derivative`, a bijection of $\ell^2$ whose
derivative at one point is the unilateral shift (Example 1, pp. 74–76 of {cite}`Ives1998`). In
2000 Ives and Preiss took this example as their starting point {cite:p}`IvesPreiss2000`. They
describe a similar map (Example 1, pp. 350–351 of {cite}`IvesPreiss2000`), isolate what makes
such infinite compositions bi-Lipschitz, namely that each factor distorts distances on a part of
the space of its own (Lemmas 3 and 4 of {cite}`IvesPreiss2000`), and construct a bijection that
maps a cube of $\ell^2$ affinely into a hyperplane ({prf:ref}`rem-derivative-cube`).

The other results are due to Lupini and come from a preprint of 2026, posted on Zenodo, which
has not been refereed {cite:p}`LupiniLineTraces2026`. They are the equivalence of
{prf:ref}`prop-inverse-directional-derivative`, the bound $\boldsymbol{\Pi}^0_3$ of
{prf:ref}`prop-directional-derivative-pi03`, the maps that depend on a real parameter (Sections
3.1 and 3.2 of {cite}`LupiniLineTraces2026`), {prf:ref}`thm-pi03-line-traces` (Theorem 1.1 of
{cite}`LupiniLineTraces2026`), and its corollary (Corollary 5.2 of {cite}`LupiniLineTraces2026`).
The preprint also notes that the three-cycles are of class $C^1$. The proofs given here are
those of the preprint.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files
`Mathlib/Analysis/Calculus/LineDeriv/Basic.lean` (by Sébastien Gouëzel) and
`Mathlib/Analysis/Calculus/ContDiff/Defs.lean` (by Sébastien Gouëzel). The links concern
only the directional derivative and the maps of class $C^1$ in
{prf:ref}`def-gateaux-derivative`. The results of this page were not found in either
library.
