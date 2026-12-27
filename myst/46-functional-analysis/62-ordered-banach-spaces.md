(sec-ordered-banach-spaces)=
# Ordered Banach spaces

A closed cone in a Banach space orders it, and the order and the norm may agree
to a greater or lesser extent. The cone is normal when a positive element below a
small one is small; Dini's theorem then holds, that is, increasing sequences that
converge weakly converge in norm. This page treats normal cones and their
duality, the ordered spaces in which Dini's theorem holds for sequences, and the spaces
in which every element is the difference of two positive ones that depend on it in a
Lipschitz way.

:::{prf:definition} Ordered Banach space
:label: def-ordered-banach-space

An *ordered Banach space* is a real Banach space $X$ with a closed convex
cone $C\subseteq X$, that is, a closed non-empty set with $C+C\subseteq C$ and
$\lambda C\subseteq C$ for $\lambda\geq0$, which is *pointed*:
$C\cap(-C)=\{0\}$. One writes $x\leq y$ if $y-x\in C$; this is a partial order on
$X$, preserved by translations and by multiplication by positive scalars, and the
elements of $C$ are called *positive*. A sequence $(x_n)$ is
*increasing* if $x_n\leq x_{n+1}$ for all $n$, and *decreasing* if
$x_{n+1}\leq x_n$ for all $n$; similarly a net $(x_i)$ is *increasing* if
$x_i\leq x_j$ for $i\leq j$. The *dual wedge* is

$$
 C^*=\{f\in X^*:f(x)\geq0\text{ for every }x\in C\},
$$

whose elements are the *positive functionals*, and the *bidual wedge* is

$$
 C^{**}=\{\Phi\in X^{**}:\Phi(f)\geq0\text{ for every }f\in C^*\}.
$$

Both are closed under sums and under multiplication by non-negative scalars, but
they need not be pointed.
:::

:::{prf:lemma} The distance to the cone
:label: lem-order-distance-norm

Let $X$ be an ordered Banach space with cone $C$, and let
$H=\{f\in C^*:\|f\|\leq1\}$. For every $x\in X$,

$$
 \operatorname{dist}(x,-C)=\max_{f\in H}f(x);
$$

Hence $x\in C$ if and only if $f(x)\geq0$ for every $f\in C^*$, and

$$
 q_C(x)=\max\{\operatorname{dist}(x,C),\operatorname{dist}(x,-C)\}
 =\max_{f\in H}|f(x)|
$$

defines a norm $q_C$ on $X$ with $q_C(x)\leq\|x\|$. If $0\leq x\leq y$, then
$q_C(x)\leq q_C(y)\leq\|y\|$.
:::

:::{prf:proof}
The set $H$ contains $0$ and is a weak* closed subset of the unit ball of $X^*$, so it
is weak* compact ({prf:ref}`thm-banach-alaoglu`) and the maxima exist. For $f\in H$
and $c\in C$ we have $f(x)\leq f(x+c)\leq\|x+c\|$, so
$f(x)\leq\operatorname{dist}(x,-C)$. Conversely, let $r=\operatorname{dist}(x,-C)$; if
$r=0$, take $f=0$. If $r>0$, the open ball of radius $r$ about $x$ is disjoint from
$-C$, and {prf:ref}`thm-separation` gives $f\in X^*$, $f\neq0$, and
$\alpha\in\mathbb{R}$ with $f\leq\alpha$ on $-C$ and $f\geq\alpha$ on the ball. We may
assume that $\|f\|=1$. Since $f$ is bounded above on the cone $-C$, it is at most $0$
there, so $f\in H$; and $\alpha\geq f(0)=0$. The infimum of $f$ on the ball is
$f(x)-r$, so $f(x)\geq r+\alpha\geq r$. This proves the first formula.

An element $x$ belongs to the closed set $C$ if and only if
$\operatorname{dist}(-x,-C)=0$, that is, $f(-x)\leq0$ for every $f\in H$. Since
$\operatorname{dist}(x,C)=\operatorname{dist}(-x,-C)=\max_{f\in H}(-f(x))$, the second
formula follows from the first. So $q_C$ is a seminorm with $q_C(x)\leq\|x\|$, and
$q_C(x)=0$ implies $x\in C\cap(-C)=\{0\}$. If $0\leq x\leq y$, then
$0\leq f(x)\leq f(y)$ for every $f\in H$, so $q_C(x)\leq q_C(y)$.
:::

The function $x\mapsto\operatorname{dist}(x,-C)=\inf_{c\in C}\|x+c\|$ is the
*canonical half-norm* of the ordered space,
and $q_C$ is its symmetrisation. In general $X$ is not complete for $q_C$.

(sec-normal-cones)=
## Normal cones

:::{prf:definition} Normal cone
:label: def-normal-cone

The cone $C$ of an ordered Banach space is *normal* if there is a constant
$N\geq0$ such that $0\leq x\leq y$ implies $\|x\|\leq N\|y\|$; we then say that $C$ is normal with constant $N$.
:::

For instance, the cone of the non-negative functions in $C(K)$ or in $L^p(\mu)$,
$1\leq p\leq\infty$, is normal with constant $1$.

:::{prf:proposition}
:label: prop-normal-cone-norm

The cone $C$ of an ordered Banach space $X$ is normal if and only if the norm $q_C$ of
{prf:ref}`lem-order-distance-norm` is equivalent to the norm of $X$. More precisely,
if $C$ is normal with constant $N$, then $\|x\|\leq(2N+1)q_C(x)$ for every $x\in X$;
and if $M\geq0$ and $\|x\|\leq Mq_C(x)$ for every $x\in X$, then $C$ is normal with
constant $M$.
:::

:::{prf:proof}
Let $C$ be normal with constant $N$, let $x\in X$ and
$\varepsilon>0$, and choose $a,b\in C$ with $\|a-x\|\leq q_C(x)+\varepsilon$ and
$\|b+x\|\leq q_C(x)+\varepsilon$. Since $0\leq a\leq a+b$ and
$a+b=(a-x)+(b+x)$,

$$
 \|x\|\leq\|x-a\|+\|a\|\leq\|x-a\|+N\|a+b\|\leq(2N+1)(q_C(x)+\varepsilon),
$$

and $\varepsilon$ is arbitrary. Conversely, if $\|x\|\leq Mq_C(x)$ for every $x$ and
$0\leq x\leq y$, then $\|x\|\leq Mq_C(x)\leq M\|y\|$ by
{prf:ref}`lem-order-distance-norm`.
:::

:::{prf:theorem} Grosberg–Krein theorem
:label: thm-grosberg-krein

For the cone $C$ of an ordered Banach space $X$ the following are equivalent.

1. $C$ is normal.
2. $X^*=C^*-C^*$, that is, every bounded functional on $X$ is a difference of two
   positive ones.
3. If $0\leq x_n\leq y_n$ for every $n$ and $\|y_n\|\to0$, then $\|x_n\|\to0$.

:::

:::{prf:proof}
Let $H=\{f\in C^*:\|f\|\leq1\}$, and let $q_C$ be the norm of
{prf:ref}`lem-order-distance-norm`.

(1) implies (2): by {prf:ref}`prop-normal-cone-norm` there is $M>0$ with
$\|x\|\leq Mq_C(x)$ for every $x$. The set $H-H$ is convex, and it is weak* compact as
the image of $H\times H$ under subtraction ({prf:ref}`thm-banach-alaoglu`). Suppose
that some $f\in X^*$ with $\|f\|\leq1$ is not in $M(H-H)$. By
{prf:ref}`thm-separation`, applied to the weak* topology of $X^*$, whose continuous
functionals are the evaluations at points of $X$
({prf:ref}`prop-weak-continuous-functionals`), there is $x\in X$ with
$f(x)>M\sup_{h\in H-H}h(x)$. Since $0\in H$, the set $H-H$ contains $H$ and $-H$, so the
supremum is at least $q_C(x)$, and $f(x)>Mq_C(x)\geq\|x\|\geq f(x)$, a contradiction. So
the unit ball of $X^*$ is contained in $M(H-H)\subseteq C^*-C^*$.

(2) implies (1): if $f=g-h$ with $g,h\in C^*$, then
$|f(x)|\leq(\|g\|+\|h\|)q_C(x)$ by {prf:ref}`lem-order-distance-norm`. So the set
$\{x:q_C(x)\leq1\}$ is weakly bounded, hence bounded
({prf:ref}`cor-weakly-bounded`), and $C$ is normal by
{prf:ref}`prop-normal-cone-norm`.

(1) clearly implies (3). If (1) fails, then for every $n$ there are $0\leq x_n\leq y_n$
with $\|x_n\|>n\|y_n\|$. After division by $\|x_n\|$ we have $\|x_n\|=1$ and
$\|y_n\|<1/n$, so (3) fails.
:::

In finite dimension every closed pointed convex cone is normal, because $q_C$ is then
equivalent to the norm. In every other Banach space there are cones that are not normal.

:::{prf:proposition} Cones that are not normal
:label: prop-nonnormal-cone-exists

Every infinite-dimensional real Banach space contains a closed pointed convex cone
that is not normal.
:::

:::{prf:proof}
Let $(e_i)$ be a basic sequence in the space $X$ ({prf:ref}`thm-basic-sequences-exist`),
normalised so that $\|e_i\|=1$ for every $i$, $E$ its closed linear span, and
$e_i^*\in E^*$ its biorthogonal functionals. Put

$$
 C=\{x\in E:e_{2n}^*(x)\geq0\text{ and }
 e_{2n-1}^*(x)+(n+1)e_{2n}^*(x)\geq0\text{ for every }n\geq1\}.
$$

This is a closed convex cone. If $x$ and $-x$ are in $C$, then $e_{2n}^*(x)=0$ and then
$e_{2n-1}^*(x)=0$ for every $n$, so $x=0$. The vectors $e_{2n-1}$ and
$(n+1)^{-1}e_{2n}-e_{2n-1}$ belong to $C$, so
$0\leq e_{2n-1}\leq(n+1)^{-1}e_{2n}$, and these two elements have norms $1$ and
$(n+1)^{-1}$. So $C$ is not normal.

The cone $C$ is the closed cone generated by these vectors, since for $x\in C$ the sum of the
first $2m$ terms of the expansion of $x$ is

$$
 \sum_{n=1}^m\Bigl(\bigl(e_{2n-1}^*(x)+(n+1)e_{2n}^*(x)\bigr)e_{2n-1}
 +(n+1)e_{2n}^*(x)\bigl((n+1)^{-1}e_{2n}-e_{2n-1}\bigr)\Bigr),
$$

and these sums converge to $x$.
:::

:::{prf:theorem} Dini's theorem for normal cones
:label: thm-dini-normal-cone

Let $X$ be an ordered Banach space with normal cone. Every increasing sequence of $X$
that converges weakly converges in norm. The same holds for increasing nets.
:::

:::{prf:proof}
Let the cone $C$ be normal with
constant $N$, and let $(x_i)$ be an increasing net with weak limit $x$. The cone is
weakly closed ({prf:ref}`thm-mazur`) and contains $x_j-x_i$ for $j\geq i$, so it
contains $y_i=x-x_i$. Let $\varepsilon>0$. The point $0$ is in the weak closure of the
convex hull of the $y_i$, hence in its norm closure ({prf:ref}`thm-mazur`), so there
is a convex combination $v=\sum_{k\leq m}\lambda_ky_{i_k}$ with $\|v\|<\varepsilon$. If
$i\geq i_1,\dots,i_m$, then $y_i\leq y_{i_k}$ for every $k$, so $0\leq y_i\leq v$ and
$\|x-x_i\|\leq N\varepsilon$.
:::

For the cone of the non-negative functions in $C(K)$, where a bounded sequence converges weakly
if and only if it converges pointwise to a continuous function, it is Dini's classical theorem.

(sec-sequential-dini)=
## The sequential Dini property

:::{prf:definition} Sequential Dini property
:label: def-sequential-dini

An ordered Banach space $X$, or its cone $C$, has the *sequential Dini property* if
every increasing sequence of $X$ that converges weakly converges in norm. Equivalently, every decreasing sequence of $C$ that
converges weakly to $0$ converges to $0$ in norm: if $(x_n)$ is increasing and
$x_n\rightharpoonup x$, then $(x-x_n)$ is a decreasing sequence in $C$, since $C$ is
weakly closed ({prf:ref}`thm-mazur`); and if $(y_n)$ is a decreasing sequence in $C$,
then $(-y_n)$ is increasing. This property is also called the *Dini property*.
:::

A normal cone has this property, by {prf:ref}`thm-dini-normal-cone`. The converse fails: in a
space with the Schur property ({prf:ref}`prop-ell1`), such as $\ell^1$, every closed pointed
convex cone has it, whether normal or not. To decide whether a cone has it, it is enough to
consider the decreasing weakly null sequences of $C$ that have a subsequence converging to $0$
in norm. The criteria of {prf:ref}`thm-dini-criteria` concern weakly null sequences that need
not be monotone, and compare the norm with the norm $q_C$. Their proof rests on the following
construction.

:::{prf:lemma}
:label: lem-dini-dominated-sequence

Let $X$ be an ordered Banach space with cone $C$, and let $(x_n)$ be a sequence in $X$
with $x_n\rightharpoonup0$ and $q_C(x_n)\to0$, where $q_C$ is the norm of
{prf:ref}`lem-order-distance-norm`. Then there are $u\in C$, a subsequence
$(x_{n_k})_{k\geq1}$, and a decreasing sequence $(z_k)_{k\geq1}$ in $C$ with
$0\leq z_k\leq2\cdot4^{-k}u$ for every $k$ and $\|z_k-x_{n_k}\|\to0$; in particular
$z_k\rightharpoonup0$.
:::

:::{prf:proof}
Choose $n_1<n_2<\cdots$ with $q_C(x_{n_k})<16^{-k}$. By the definition of $q_C$ there are
$a_k,b_k\in C$ with

$$
 \|a_k-x_{n_k}\|\leq16^{-k},\qquad\|b_k+x_{n_k}\|\leq16^{-k}.
$$

Put $c_k=a_k+b_k\in C$. Then $\|c_k\|\leq2\cdot16^{-k}$, so the series
$u=\sum_{k=1}^\infty4^kc_k$ converges. Since $C$ is closed, the sum of the series without
its $k$-th term is also in $C$, so

$$
 0\leq a_k\leq c_k\leq4^{-k}u.
$$

Let $z_k=a_k+4^{-k}u$. Then $4^{-k}u\leq z_k\leq2\cdot4^{-k}u$, and hence

$$
 z_{k+1}\leq2\cdot4^{-(k+1)}u\leq4^{-k}u\leq z_k.
$$

Finally $\|z_k-x_{n_k}\|\leq16^{-k}+4^{-k}\|u\|\to0$, and $x_{n_k}\rightharpoonup0$, so
$z_k\rightharpoonup0$.
:::

:::{prf:theorem} Criteria for the sequential Dini property
:label: thm-dini-criteria

Let $X$ be an ordered Banach space with cone $C$, and let $q_C$ be the norm of
{prf:ref}`lem-order-distance-norm`. The following are equivalent.

1. $C$ has the sequential Dini property.
2. If $x_n\rightharpoonup0$ in $X$ and $q_C(x_n)\to0$, then $\|x_n\|\to0$.
3. If $x_n\rightharpoonup0$ in $X$ and $\|x_n\|=1$ for every $n$, then
   $\liminf_nq_C(x_n)>0$.
4. If $0\leq x_n\leq y_n$ for every $n$, the set $\{x_n:n\geq1\}$ is relatively weakly
   compact, and $\|y_n\|\to0$, then $\|x_n\|\to0$.
5. On every weakly compact subset of $X$ the norm $q_C$ induces the norm topology.
6. For every non-empty weakly compact set $K\subseteq X$, the supremum $\omega_K(t)$ of
   $\|x-y\|$ over the $x,y\in K$ with $q_C(x-y)\leq t$ tends to $0$ as $t\to0$, $t>0$.
:::

:::{prf:proof}
(1) implies (2): if (2) fails, there are $\delta>0$ and a sequence with
$x_n\rightharpoonup0$, $q_C(x_n)\to0$, and $\|x_n\|\geq\delta$ for every $n$.
{prf:ref}`lem-dini-dominated-sequence` gives a decreasing sequence $(z_k)$ in $C$ with
$z_k\rightharpoonup0$ and $\liminf_k\|z_k\|\geq\delta$, so (1) fails.

(2) and (3) are equivalent: if (3) fails, a sequence of unit vectors with
$x_n\rightharpoonup0$ has a subsequence along which $q_C(x_n)\to0$, so (2) fails. If (2)
fails, there are $\delta>0$ and a sequence with $x_n\rightharpoonup0$, $q_C(x_n)\to0$, and
$\|x_n\|\geq\delta$ for every $n$. The unit vectors $x_n/\|x_n\|$ converge weakly to $0$,
and $q_C(x_n/\|x_n\|)\leq\delta^{-1}q_C(x_n)\to0$, so (3) fails.

(2) implies (4): let $(x_n)$ and $(y_n)$ be as in (4), and suppose that $\|x_n\|$ does not
tend to $0$. Passing to a subsequence, we may assume that $\|x_n\|\geq\delta>0$ for every
$n$ and, by {prf:ref}`thm-eberlein-smulian`, that $x_n\rightharpoonup x$ for some
$x\in X$. The cone is weakly closed ({prf:ref}`thm-mazur`) and contains $x_n$ and
$y_n-x_n$, so it contains $x$ and $-x$, and $x=0$. By {prf:ref}`lem-order-distance-norm`,
$q_C(x_n)\leq\|y_n\|\to0$, and (2) gives $\|x_n\|\to0$, a contradiction.

(4) implies (1): suppose that $(y_n)$ is a decreasing sequence in $C$ with
$y_n\rightharpoonup0$ that does not converge to $0$ in norm. Passing to a subsequence, we
may assume that $\|y_n\|\geq\delta>0$ for every $n$. By {prf:ref}`thm-mazur` there is,
for every $j\geq1$, a convex combination $v_j$ of finitely many of the $y_n$ with
$\|v_j\|\leq1/j$. Choose $m_1<m_2<\cdots$ such that $m_j$ is larger than every index that
occurs in $v_j$. Then $0\leq y_{m_j}\leq v_j$, since $(y_n)$ is decreasing, and the set
$\{0\}\cup\{y_n:n\geq1\}$ is weakly compact. By (4), $\|y_{m_j}\|\to0$, a contradiction.

(2) implies (5): let $K$ be weakly compact. Since $q_C(x)\leq\|x\|$ for every $x$, it is
enough to show that $x_n,x\in K$ and $q_C(x_n-x)\to0$ imply $\|x_n-x\|\to0$. If not, then
after passing to a subsequence $\|x_n-x\|\geq\delta>0$ for every $n$ and
$x_n\rightharpoonup y$ for some $y\in K$ ({prf:ref}`thm-eberlein-smulian`). For every
$f\in C^*$ with $\|f\|\leq1$,

$$
 |f(y-x)|=\lim_n|f(x_n-x)|\leq\lim_nq_C(x_n-x)=0,
$$

so $q_C(y-x)=0$ and $y=x$. Now $x_n-x\rightharpoonup0$, and (2) gives a contradiction.

(5) implies (6): let $K$ be non-empty and weakly compact. Then $K-K$ is weakly compact, as
the image of $K\times K$ under subtraction, and contains $0$. Let $\varepsilon>0$. By (5)
there is $\delta>0$ such that $z\in K-K$ and $q_C(z)<\delta$ imply $\|z\|<\varepsilon$. So
$\omega_K(t)\leq\varepsilon$ for $0<t<\delta$.

(6) implies (2): let $x_n\rightharpoonup0$ and $q_C(x_n)\to0$. The set
$K=\{0\}\cup\{x_n:n\geq1\}$ is weakly compact. Let $\varepsilon>0$ and choose $t>0$ with
$\omega_K(t)\leq\varepsilon$. If $n$ is large, then $q_C(x_n)\leq t$, so
$\|x_n\|=\|x_n-0\|\leq\omega_K(t)\leq\varepsilon$.
:::

By {prf:ref}`prop-normal-cone-norm`, normality requires a positive lower bound for
$q_C$ on the whole unit sphere. By condition (3), the sequential Dini property only requires
one along every sequence of unit vectors that converges weakly to $0$, and the bound may
depend on the sequence. Similarly, condition (4) is condition (3) of
{prf:ref}`thm-grosberg-krein` restricted to relatively weakly compact sets.

:::{prf:corollary} Test with dominated sequences
:label: cor-dini-principal-ideal

Let $X$ be an ordered Banach space with cone $C$. Then $C$ has the sequential Dini property
if and only if the following holds for every $u\in C$: if $z_n\rightharpoonup0$ and
$0\leq z_n\leq\varepsilon_nu$ for every $n$, where $\varepsilon_n\geq0$ and
$\varepsilon_n\to0$, then $\|z_n\|\to0$. If $C$ has an interior point $u_0$, it is enough
that this holds for $u=u_0$.
:::

:::{prf:proof}
If $C$ has the property and $(z_n)$ is as in the condition, then
$q_C(z_n)\leq\varepsilon_n\|u\|\to0$ by {prf:ref}`lem-order-distance-norm`, so
$\|z_n\|\to0$ by {prf:ref}`thm-dini-criteria`. If $C$ does not have the property, then by
{prf:ref}`thm-dini-criteria` there are $\delta>0$ and a sequence with
$x_n\rightharpoonup0$, $q_C(x_n)\to0$, and $\|x_n\|\geq\delta$ for every $n$. The sequence
$(z_k)$ of {prf:ref}`lem-dini-dominated-sequence` violates the condition, with
$\varepsilon_k=2\cdot4^{-k}$.

Let $u_0$ be an interior point of $C$, and let $r>0$ be such that $C$ contains the closed
ball of radius $r$ about $u_0$. If $u\in C$ and $u\neq0$, then $u_0-r\|u\|^{-1}u\in C$, so
$u\leq r^{-1}\|u\|u_0$. Hence $0\leq z_n\leq\varepsilon_nu$ implies
$0\leq z_n\leq\varepsilon_nr^{-1}\|u\|u_0$, and the condition for $u_0$ implies the
condition for $u$.
:::

:::{prf:corollary} Spaces with pointed bidual wedge
:label: cor-dini-bidual-pointed

Let $X$ be an ordered Banach space whose bidual wedge is pointed; for example, let $X$ be
reflexive. Then $X$ has the sequential Dini property if and only if its cone is normal.
:::

:::{prf:proof}
Let $C$ be the cone. If
$X$ is reflexive and $\Phi$ and $-\Phi$ are in $C^{**}$, then $\Phi$ is the evaluation at
some $x\in X$ with $f(x)=0$ for every $f\in C^*$, so $x\in C\cap(-C)$ by
{prf:ref}`lem-order-distance-norm` and $\Phi=0$. So $C^{**}$ is pointed if $X$ is
reflexive.

A normal cone has the property, by {prf:ref}`thm-dini-normal-cone`. Suppose that $C^{**}$
is pointed and $C$ is not normal. By {prf:ref}`prop-normal-cone-norm` there are unit
vectors $x_n$ with $q_C(x_n)\to0$. Let $\Phi\in X^{**}$ be a weak* cluster point of $(x_n)$.
For $f\in C^*$ we have $|f(x_n)|\leq\|f\|q_C(x_n)\to0$, so $\Phi(f)=0$. Thus $\Phi$ and
$-\Phi$ are in $C^{**}$, and $\Phi=0$. Since the unit ball of $X^{**}$ is weak* compact
({prf:ref}`thm-banach-alaoglu`) and $0$ is the only cluster point, $x_n\to0$ in the weak*
topology of $X^{**}$, that is, $x_n\rightharpoonup0$ in $X$. So condition (3) of
{prf:ref}`thm-dini-criteria` fails.
:::

(sec-dini-ell1)=
## The sequential Dini property and copies of $\ell^1$

:::{prf:theorem}
:label: thm-dini-ell1

Let $X$ be an ordered Banach space with cone $C$, and let $q_C$ be the norm of
{prf:ref}`lem-order-distance-norm`. The following are equivalent.

1. $C$ has the sequential Dini property.
2. No sequence $(x_n)$ of unit vectors of $X$ with $q_C(x_n)\to0$ has a weakly Cauchy
   subsequence, that is, a subsequence along which $f(x_n)$ converges for every $f\in X^*$.
3. Every sequence $(x_n)$ of unit vectors of $X$ with $q_C(x_n)\to0$ has a subsequence
   equivalent to the unit vector basis of $\ell^1$.
:::

:::{prf:proof}
(1) implies (2): suppose that $(y_n)$ is a weakly Cauchy sequence of unit vectors with
$q_C(y_n)\to0$. No subsequence of $(y_n)$ converges in norm, since the limit would be a unit
vector $y$ with $q_C(y)=0$. So $\{y_n:n\geq1\}$ is not relatively compact, hence not totally
bounded, and there are $\eta>0$ and a subsequence with $\|y_{n_i}-y_{n_j}\|\geq\eta$ for
$i\neq j$. Let $d_k=y_{n_{2k}}-y_{n_{2k-1}}$. Then $d_k\rightharpoonup0$, because $(y_n)$ is
weakly Cauchy, and $q_C(d_k)\to0$, whereas $\|d_k\|\geq\eta$. So condition (2) of
{prf:ref}`thm-dini-criteria` fails, and so does (1).

(2) implies (3) by Rosenthal's $\ell^1$ theorem ({prf:ref}`thm-rosenthal-ell1`).

(3) implies (1): if (1) fails, then by condition (3) of {prf:ref}`thm-dini-criteria` there
are unit vectors with $x_n\rightharpoonup0$ and $q_C(x_n)\to0$. No subsequence $(x_{n_k})$ is
equivalent to the basis of $\ell^1$: otherwise there would be a bounded functional on its
closed linear span with value $1$ at every $x_{n_k}$, and its extension to $X$ by the
Hahn–Banach theorem ({prf:ref}`thm-hahn-banach`) would contradict
$x_{n_k}\rightharpoonup0$. So (3) fails.
:::

:::{prf:corollary}
:label: cor-dini-no-ell1

Let $X$ be an ordered Banach space that contains no subspace isomorphic to $\ell^1$. Then $X$
has the sequential Dini property if and only if its cone is normal.
:::

:::{prf:proof}
A normal cone has the property, by {prf:ref}`thm-dini-normal-cone`. If the cone $C$ is not
normal, {prf:ref}`prop-normal-cone-norm` gives unit vectors with $q_C(x_n)\to0$, where $q_C$ is
the norm of {prf:ref}`lem-order-distance-norm`. If $C$
had the property, then a subsequence would be equivalent to the basis of $\ell^1$
({prf:ref}`thm-dini-ell1`), and its closed linear span would be isomorphic to $\ell^1$.
:::

:::{prf:corollary}
:label: cor-dini-schur-subspace

Let $X$ be an ordered Banach space with cone $C$, and let $q_C$ be the norm of
{prf:ref}`lem-order-distance-norm`. Suppose that $S$ is a closed subspace of $X$ with the
Schur property and that there is $M$ with $\operatorname{dist}(x,S)\leq Mq_C(x)$ for every
$x\in X$. Then $C$ has the sequential Dini property.
:::

:::{prf:proof}
Let $x_n\rightharpoonup0$ and $q_C(x_n)\to0$. Choose $s_n\in S$ with
$\|x_n-s_n\|\leq Mq_C(x_n)+1/n$. Then $s_n\rightharpoonup0$ in $X$, hence in $S$, since every
functional in $S^*$ extends to $X$ ({prf:ref}`thm-hahn-banach`). By the Schur property
$\|s_n\|\to0$, so $\|x_n\|\to0$, and $C$ has the property by condition (2) of
{prf:ref}`thm-dini-criteria`.
:::

:::{prf:example}
:label: ex-nonnormal-dini-cone

Let $Y$ be the space of the sequences $((s_j,t_j))_{j\geq1}$ in $\mathbb{R}^2$ with
$\sum_j(|s_j|+|t_j|)<\infty$, with this sum as the norm; it is isometric to $\ell^1$. Let

$$
 K=\{((s_j,t_j))\in Y:s_j\geq0\text{ and }|t_j|\leq js_j\text{ for every }j\}.
$$

This is a closed pointed convex cone. Let $y_j\in Y$ have $j$-th term $(1/j,0)$, let
$x_j\in Y$ have $j$-th term $(1/(2j),1/2)$, and let all their other terms be $0$. Then
$0\leq x_j\leq y_j$, $\|y_j\|=1/j$, and $\|x_j\|\geq1/2$, so $K$ is not normal. But $K$ has the
sequential Dini property, because $\ell^1$ has the Schur property
({prf:ref}`prop-ell1`).

The space need not have the Schur property. Let $X=Y\oplus_1\ell^2$ with the cone
$C=K\times\ell^2_+$, where $\ell^2_+$ is the set of the sequences in $\ell^2$ with
non-negative terms. Then $C$ is not normal, and $X$ contains $\ell^2$, so it fails the Schur
property. An increasing sequence of $X$ that converges weakly has increasing and weakly
convergent components. The component in $Y$ converges in norm by the Schur property, and the
component in $\ell^2$ by {prf:ref}`thm-dini-normal-cone`, since $\ell^2_+$ is normal with
constant $1$. So $C$ has the sequential Dini property.
:::

:::{prf:corollary}
:label: cor-dini-nonnormal-exists

A real Banach space $X$ contains a closed pointed convex cone that has the sequential Dini
property and is not normal if and only if $X$ contains a subspace isomorphic to $\ell^1$.
:::

:::{prf:proof}
If there is such a cone, then $X$ contains a subspace isomorphic to $\ell^1$ by
{prf:ref}`cor-dini-no-ell1`. Conversely, let $S$ be a closed subspace of $X$ isomorphic to
$\ell^1$, and let $K\subseteq S$ correspond to the cone of that name in
{prf:ref}`ex-nonnormal-dini-cone`. Then $K$ is a closed pointed convex cone in $X$, and it is
not normal. If $(x_n)$ is increasing for the order of $K$ and $x_n\rightharpoonup x$, then
$x_n-x_1\in K\subseteq S$ for every $n$, so $x-x_1\in S$, since $S$ is weakly closed
({prf:ref}`thm-mazur`). The sequence $(x_n-x_1)$ converges to $x-x_1$ weakly in $S$, because
functionals on $S$ extend to $X$ ({prf:ref}`thm-hahn-banach`), and hence in norm, by the Schur
property.
:::

So every infinite-dimensional real Banach space contains closed pointed convex cones that are not
normal ({prf:ref}`prop-nonnormal-cone-exists`), but only those that contain $\ell^1$ contain
one with the sequential Dini property.

(sec-dini-function-spaces)=
## Function spaces with the pointwise order

:::{prf:example} Differentiable functions
:label: ex-ck-pointwise-cone

Let $k\geq1$, and let $C^k[-1,1]$ be the Banach space of the $k$ times continuously differentiable
real functions on $[-1,1]$ with the norm $\max_{0\leq j\leq k}\|f^{(j)}\|_\infty$ and the cone of
the non-negative functions. This cone does not have the sequential Dini property. To see this, let $\varphi$ be a smooth function on
$\mathbb{R}$, not identically $0$, with $0\leq\varphi\leq1$ and compact support contained in
$(-1,1)$. Then $\varphi^{(k)}$ is not identically $0$. Let $\delta_n=2^{-(n+2)}$ and

$$
 z_n(t)=\delta_n^k\varphi\bigl((t-2^{-n})/\delta_n\bigr),\qquad n\geq1.
$$

Then $0\leq z_n\leq\delta_n^k$, and
$\|z_n\|\geq\|z_n^{(k)}\|_\infty=\|\varphi^{(k)}\|_\infty>0$, since the support of $z_n$ is
contained in the interval $(3\delta_n,5\delta_n)\subseteq(0,1)$. The functions $z_n^{(k)}$ are
uniformly bounded, and they converge to $0$ at every point, because every point is in only
finitely many of the intervals $(3\delta_n,5\delta_n)$. By dominated convergence
$\int z_n^{(k)}\,d\mu\to0$ for every finite signed Borel measure $\mu$ on $[-1,1]$, that is,
$z_n^{(k)}\rightharpoonup0$ in $C[-1,1]$ ({prf:ref}`thm-riesz-representation`). The operator
$T\colon C[-1,1]\to C^k[-1,1]$,

$$
 (Tg)(t)=\int_{-1}^t\frac{(t-s)^{k-1}}{(k-1)!}\,g(s)\,ds,
$$

is bounded, and $z_n=T(z_n^{(k)})$ since $z_n$ vanishes near $-1$. So $z_n\rightharpoonup0$ in
$C^k[-1,1]$ ({prf:ref}`prop-weak-continuity-operators`), and the condition of
{prf:ref}`cor-dini-principal-ideal` fails when $u$ is the constant function $1$.
:::

:::{prf:example} Sobolev functions
:label: ex-sobolev-pointwise-cone

Let $W^{1,1}(-1,1)$ be the Banach space of the real functions $f\in L^1(-1,1)$ with weak derivative
$f'\in L^1(-1,1)$, with the norm $\|f\|_1+\|f'\|_1$ and the cone of the functions that are
non-negative almost everywhere. This cone does not have the sequential Dini property. To see this, let

$$
 z_n(t)=\frac{1+\sin(nt)}{2n},\qquad n\geq1.
$$

Then $0\leq z_n\leq1/n$ and $\|z_n\|_1\to0$, while $z_n'(t)=\tfrac12\cos(nt)$ and
$\|z_n'\|_1\to2/\pi$. By the Riemann–Lebesgue lemma
$\int_{-1}^1g(t)\cos(nt)\,dt\to0$ for every $g\in L^\infty(-1,1)$, so $z_n'\rightharpoonup0$ in $L^1(-1,1)$
({prf:ref}`thm-lp-duals`). The map $f\mapsto(f,f')$ is an isometry of $W^{1,1}(-1,1)$ onto a
subspace of $L^1(-1,1)\oplus_1L^1(-1,1)$, and bounded functionals on this subspace extend to the
whole space ({prf:ref}`thm-hahn-banach`); so $z_n\rightharpoonup0$ in $W^{1,1}(-1,1)$, and the
condition of {prf:ref}`cor-dini-principal-ideal` fails when $u$ is the constant function $1$.
:::

For the corresponding spaces on the intervals $[0,1]$ and $(0,1)$ the bidual wedge is not
pointed, so that {prf:ref}`cor-dini-bidual-pointed` does not apply to them. In the next example
the bidual wedge is not pointed either, but {prf:ref}`cor-dini-no-ell1` applies.

:::{prf:example}
:label: ex-ramp-cone

Let $X=c_0\oplus_\infty\mathbb{R}$, over the real numbers, with

$$
 C=\{(y,t)\in X:t\geq|y_n-y_{n+1}|\text{ for every }n\geq1\}.
$$

This is a closed convex cone. If $(y,t)$ and $-(y,t)$ are in $C$, then $t=0$ and $y$ is constant,
hence $0$; so $C$ is pointed. The point $(0,1)$ is in its interior. For $N\geq1$ let
$y^{(N)}=(1,1-\tfrac1N,\dots,\tfrac1N,0,0,\dots)$. Then

$$
 0\leq(y^{(N)},\tfrac1N)\leq(0,\tfrac2N),
$$

and the norms of these two elements are $1$ and $2/N$, so $C$ is not normal. The dual of $X$ is
isomorphic to $\ell^1\oplus\mathbb{R}$ ({prf:ref}`thm-sequence-space-duals`), which is separable
({prf:ref}`prop-separability-classical`). The dual of a closed subspace of $X$ is a quotient
of $X^*$ ({prf:ref}`prop-subspace-quotient-duals`), hence separable, whereas the dual
$\ell^\infty$ of $\ell^1$ is not. So $X$ contains no subspace isomorphic to $\ell^1$, and by
{prf:ref}`cor-dini-no-ell1` the cone $C$ does not have the sequential Dini property.

The bidual wedge is not pointed. Let $(h,s)\in C^*$, where $h\in\ell^1$ and $s\in\mathbb{R}$. Since
$(y^{(N)},\tfrac1N)$ and $(-y^{(N)},\tfrac1N)$ are in $C$,

$$
 \Bigl|\sum_nh_ny^{(N)}_n\Bigr|\leq\frac sN,
$$

and letting $N\to\infty$ we get $\sum_nh_n=0$. So the element $((1,1,\dots),0)$ of
$X^{**}=\ell^\infty\oplus_\infty\mathbb{R}$ and its negative are both in $C^{**}$.
:::

(sec-lipschitz-decompositions)=
## Lipschitz decompositions

If every element of an ordered Banach space is a difference of two positive ones, one can ask how
regularly the two depend on the element. They can be chosen continuously, by
{prf:ref}`thm-klee-ando`, but in general not as Lipschitz functions: a
counterexample, the space of the self-adjoint trace-class operators, is in
[](#sec-positive-decompositions-preduals).

:::{prf:definition} Decompositions and majorants
:label: def-lipschitz-decomposition

Let $X$ be an ordered Banach space with cone $C$. The cone is *generating* if $X=C-C$. The space
$X$ has the *Lipschitz decomposition property* if there are Lipschitz maps $p,n\colon X\to C$ with
$x=p(x)-n(x)$ for every $x\in X$. A *majorant* on $X$ is a
map $q\colon X\to X$ with $q(x)\geq x$ and $q(x)\geq-x$ for every $x\in X$. The *majorant
constant* $\lambda(X)$ is the infimum of the Lipschitz constants of the Lipschitz majorants on $X$, and
$\lambda(X)=\infty$ if there are none.

Majorants and decompositions correspond to each other: if $p,n\colon X\to C$ are maps with
$x=p(x)-n(x)$ for every $x\in X$, then $q=p+n$ is a majorant, since $q(x)-x=2n(x)$ and $q(x)+x=2p(x)$; and if $q$ is a majorant, then
$p(x)=\tfrac12(q(x)+x)$ and $n(x)=\tfrac12(q(x)-x)$ are in $C$, and $x=p(x)-n(x)$. So $X$ has the
Lipschitz decomposition property if and only if $\lambda(X)<\infty$. The values of a majorant are
positive, because $2q(x)=(q(x)-x)+(q(x)+x)$.
:::

:::{prf:theorem} Klee–Andô theorem, continuous form
:label: thm-klee-ando

Let $X$ be an ordered Banach space with a generating cone $C$. There are a constant $K>0$ and
continuous maps $p,n\colon X\to C$ such that, for every $x\in X$ and $t\geq0$,

$$
 x=p(x)-n(x),\qquad\|p(x)\|+\|n(x)\|\leq K\|x\|,
$$

and $p(tx)=tp(x)$ and $n(tx)=tn(x)$. Without the continuity and
the homogeneity of $p$ and $n$ this is the
Klee–Andô theorem. The theorem is given here without
proof.
:::

:::{prf:proposition}
:label: prop-interior-point-majorant

Let $X$ be an ordered Banach space whose cone contains the closed ball of centre $u$ and radius $r>0$.
Then $x\mapsto r^{-1}\|x\|u$ is a majorant on $X$ with Lipschitz constant $r^{-1}\|u\|$, so $X$ has the
Lipschitz decomposition property. In particular, every finite-dimensional ordered Banach space with a
generating cone has it.
:::

:::{prf:proof}
If $x\neq0$, then $u\pm r\|x\|^{-1}x$ is in the cone, so $\pm x\leq r^{-1}\|x\|u$. A generating cone in a
finite-dimensional space contains a basis of the space, hence a ball around the sum of the basis.
:::

A Banach lattice also has the Lipschitz decomposition property, with the positive and negative parts of
its elements.

:::{prf:proposition}
:label: prop-decomposition-retract

Let $X$ and $Y$ be ordered Banach spaces, and let $\iota\colon Y\to X$ and $P\colon X\to Y$ be bounded
linear maps that map positive elements to positive elements, with $P\iota(y)=y$ for every $y\in Y$. If
$q$ is a majorant on $X$, then $y\mapsto Pq(\iota(y))$ is a majorant on $Y$, and
$\lambda(Y)\leq\|P\|\,\|\iota\|\,\lambda(X)$ if $Y\neq0$. In particular, $Y$ has the Lipschitz decomposition
property if $X$ has it.
:::

:::{prf:proof}
Since $q(\iota(y))\mp\iota(y)$ is positive, so is $Pq(\iota(y))\mp y$. If $q$ has Lipschitz constant $L$,
then $y\mapsto Pq(\iota(y))$ has Lipschitz constant at most $\|P\|\,L\,\|\iota\|$.
:::

:::{prf:lemma} Normalisation
:label: lem-majorant-normalisation

Let $E$ be a finite-dimensional ordered Banach space, and let $q$ be a majorant on $E$ for which there are
constants $a,b\geq0$ with

$$
 \|q(x)-q(y)\|\leq a\|x-y\|+b\qquad\text{for all }x,y\in E.
$$

Then there is a majorant $\tilde q$ on $E$ with $\tilde q(0)=0$ and Lipschitz constant at most $a$.
:::

:::{prf:proof}
For $t\geq1$ an integer, let $q_t(x)=t^{-1}q(tx)$. This is a majorant, with

$$
 \|q_t(x)-q_t(y)\|\leq a\|x-y\|+\frac bt,\qquad
 \|q_t(x)\|\leq a\|x\|+\frac{b+\|q(0)\|}t.
$$

So for every $x$ the sequence $(q_t(x))_t$ is bounded. Let $\tilde q(x)$ be its limit along a free
ultrafilter on the positive integers, the same for all $x$. Since the cone is closed, $\tilde q$ is a
majorant, and in the limit the two estimates become $\|\tilde q(x)-\tilde q(y)\|\leq a\|x-y\|$ and
$\|\tilde q(x)\|\leq a\|x\|$.
:::

:::{prf:proposition} Local decompositions
:label: prop-decomposition-local

Let $X$ be an ordered Banach space with cone $C$. If there are a non-empty open set $U\subseteq X$ and
Lipschitz maps $p,n\colon U\to C$ with $x=p(x)-n(x)$ for every $x\in U$, then $X$ has the Lipschitz
decomposition property.
:::

:::{prf:proof}
Let $x_0\in U$ and $r>0$ be such that $U$ contains the closed ball of radius $r$ about $x_0$. For
$\|h\|\leq r$ let

$$
 q(h)=\bigl(p(x_0+h)+n(x_0)\bigr)+\bigl(n(x_0+h)+p(x_0)\bigr).
$$

The two terms are positive and their difference is $h$, so $q(h)\geq h$ and $q(h)\geq-h$. Moreover $q$
is Lipschitz; let $L$ be its Lipschitz constant, and let $B$ be the supremum of $\|q(h)\|$ over
$\|h\|\leq r$. For $x\in X$ let

$$
 \alpha(x)=\max\{1,r^{-1}\|x\|\},\qquad\hat q(x)=\alpha(x)\,q\bigl(\alpha(x)^{-1}x\bigr).
$$

Then $\hat q$ is a majorant on $X$. Let $x,y\in X$ with $\alpha=\alpha(x)\geq\beta=\alpha(y)$. Then
$\alpha-\beta\leq r^{-1}\|x-y\|$ and $\|y\|\leq r\beta$, so

$$
 \alpha\|\alpha^{-1}x-\beta^{-1}y\|\leq\|x-y\|+\frac{\alpha-\beta}\beta\|y\|\leq2\|x-y\|
$$

and

$$
 \|\hat q(x)-\hat q(y)\|\leq\alpha\|q(\alpha^{-1}x)-q(\beta^{-1}y)\|+(\alpha-\beta)\|q(\beta^{-1}y)\|.
$$

The right side is at most $(2L+r^{-1}B)\|x-y\|$. So $\lambda(X)<\infty$.
:::

% history

Dini's theorem is in Dini's book of 1878: if the terms of a series are positive continuous
functions on an interval and the sum is continuous, the series converges uniformly
{cite:p}`Dini1878`. Its extension to ordered Banach spaces needed the notion of a normal cone,
which comes from duality. In 1939 Grosberg and Krein considered the cones for which
$y\leq x\leq z$ and $\|y\|,\|z\|\leq1$ imply $\|x\|\leq K$, with a constant $K$, and showed that
this holds if and only if every bounded functional $f$ is a difference of positive functionals
$g$ and $h$ with $\|g\|+\|h\|\leq K\|f\|$ {cite:p}`GrosbergKrein1939`. In 1940 Krein called a
cone normal when the norms of the sums of two unit vectors of the cone are bounded away from
$0$, and proved that the normal cones are those for which every functional is a difference of
positive ones {cite:p}`Krein1940`. The form with constants is also given by Robinson and
Yamamuro (Section 1 of {cite}`RobinsonYamamuro1983`), whose canonical half-norm is the distance
to $-C$ (introduction of {cite}`RobinsonYamamuro1983`); {prf:ref}`lem-order-distance-norm` is
theirs, and they have the inequality of {prf:ref}`prop-normal-cone-norm` for $N=1$ (Theorems 2.1
and 3.8, Lemma 2.2 of {cite}`RobinsonYamamuro1983`). Németh showed in 1988 that every
infinite-dimensional space has a cone that is not normal (Lemma 1 of {cite}`Nemeth1988`); there
the cone is defined as the closed cone generated by the vectors of the proof of
{prf:ref}`prop-nonnormal-cone-exists`.

Wong and Ng attribute Dini's theorem for normal cones to Krein and Bonsall (discussion before
Theorem 1 of {cite}`WongNg1975`). The proof given here is that of Weston, of 1957 (p. 477 of
{cite}`Weston1957`); for nets see Glück (Corollary 4.2 of {cite}`Gluck2025`). In 1975 Wong and
Ng considered the converse. They observed that in $\ell^1$ every closed cone has the property
(the discussion after Theorem 1 of {cite}`WongNg1975`), a remark that Glück takes up (Section 6
of {cite}`Gluck2025`), and showed that it is enough to test decreasing weakly null sequences
with a subsequence that converges in norm (Theorem 2 of {cite}`WongNg1975`). Németh extended the
remark on $\ell^1$ to all spaces with the Schur property (Section 3 of {cite}`Nemeth1988`).
Glück proved that in a reflexive space, and more generally when the bidual wedge is pointed,
Dini's theorem holds only for normal cones (Corollary 4.2, Example 5.3(a), and Theorem 6.3 of
{cite}`Gluck2025`), and asked for a characterisation of the ordered Banach spaces in which it
holds (Open problem 6.5 of {cite}`Gluck2025`). The remark that the bidual wedges of the spaces
of differentiable functions and of Sobolev functions are not pointed is also Glück's (Examples
5.3(c) and 5.3(d) of {cite}`Gluck2025`).

The criteria of {prf:ref}`thm-dini-criteria`, their consequences, the relation with copies of
$\ell^1$, and the examples of [](#sec-dini-ell1) and [](#sec-dini-function-spaces) are from a
preprint of Lupini of 2026, posted on Zenodo, which has not been refereed
{cite:p}`LupiniDini2026`. So is the proof given for {prf:ref}`cor-dini-bidual-pointed`. The step
from (4) to (1) in {prf:ref}`thm-dini-criteria` adapts the arguments of Weston and of Wong and
Ng. The name “sequential Dini property” is that of the preprint; Wong and Ng say “Dini
property”.

That a generating cone gives decompositions $x=p-n$ with $\|p\|+\|n\|\leq K\|x\|$ was proved by
Andô in 1962 (Lemma 1 of {cite}`Ando1962`), with an open mapping theorem that Klee had published
in 1955 {cite:p}`Klee1955`. De Jeu and Messerschmidt showed in 2014 that $p$ and $n$ can be
chosen continuous and positively homogeneous (Corollary 4.2 of {cite}`deJeuMesserschmidt2014`);
the name of the theorem is used by Messerschmidt (Theorem 1.3 of {cite}`Messerschmidt2018`), who
conjectured that a Lipschitz choice is not always possible (Conjecture 1.6 of
{cite}`Messerschmidt2018`) and studied the Lipschitz decomposition property in 2019 (Definition
1.2, Propositions 3.1 and 3.2 of {cite}`Messerschmidt2019`). The results on majorants, retracts,
normalisation, and open sets, and the counterexample of
[](#sec-positive-decompositions-preduals), are from a second preprint of Lupini of 2026, also
not refereed {cite:p}`LupiniPreduals2026`.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files `Basic.lean` (by Apurva
Nakade and Yaël Dillies) and `Dual.lean` (by Yaël Dillies and Andrew Yang) of the directory
`Mathlib/Analysis/Convex/Cone`, and `Basic.lean` (by Yury Kudryashov and Frédéric Dupuis)
and `Dual.lean` (by Yaël Dillies) of the directory `Mathlib/Geometry/Convex/Cone`. Normal
cones and decompositions into positive elements were not found in either library.
