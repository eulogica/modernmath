(sec-mixing-special-flows-over-torus-translations)=
# Mixing special flows over translations of the torus

A special flow over a translation of the two-dimensional torus can be mixing, although the translation itself is an isometry and is never
mixing. The return time then has to depend on the point, and it can be a real-analytic function. For example, let $2=Q_1<Q_2<Q_3<\dots$ be
integers that grow so fast that $Q_{j+1}>\exp(10Q_j^2)$ for all $j$, such that $Q_1,Q_3,Q_5,\dots$ are the denominators greater than $1$ of
the convergents of an irrational number $\alpha_1$, and $Q_2,Q_4,Q_6,\dots$ are those of an irrational number $\alpha_2$. A point starts at
the height $0$ above the class of $(x_1,x_2)$ in the torus and rises with unit speed. When it reaches the height

$$
f(x_1,x_2)=1+e^{-Q_1^2}\cos(2\pi Q_1x_1)+e^{-Q_2^2}\cos(2\pi Q_2x_2)+e^{-Q_3^2}\cos(2\pi Q_3x_1)+\cdots,
$$

it is moved to the height $0$ above the class of $(x_1+\alpha_1,x_2+\alpha_2)$, and it goes on from there. This flow is mixing. It is also
isomorphic to a flow on the three-dimensional torus whose maps are real-analytic diffeomorphisms that preserve the Haar measure.

This page contains, as its main results, the theorem that one roof function $f$ of this kind is good for many flows at the same time: if $R$
is the translation and $S$ is any automorphism of a probability space, then the special flow over $S\times R$ under $f$ is mixing if and
only if $S\times R$ is ergodic ({prf:ref}`thm-common-mixing-roof`); a real-analytic change of coordinates that turns these flows, for a
real-analytic diffeomorphism $S$ of a torus that is the end of a suspension path, into real-analytic flows on a torus that preserve the Haar
measure ({prf:ref}`prop-analytic-coordinates-for-the-mixing-flow` and {prf:ref}`prop-mixing-time-changes-of-suspension-flows`); and a family
of pairs of mixing real-analytic diffeomorphisms of the five-dimensional torus with entropy zero, one pair for every tree on $\mathbb{N}$ of
unbounded height, such that the two diffeomorphisms of a pair are isomorphic, and also Kakutani equivalent, exactly if the tree has an
infinite branch ({prf:ref}`cor-analytic-mixing-diffeomorphisms-of-a-tree`).

It also contains the definition of the pairs $(\alpha_1,\alpha_2)$ and of their roof functions ({prf:ref}`def-interlaced-pair-and-roof`);
their arithmetic ({prf:ref}`lem-interlaced-continued-fractions`); the estimate of the derivatives of the Birkhoff sums of $f$
({prf:ref}`lem-stretching-of-birkhoff-sums`); the small displacements of the points of the torus that change these sums by a prescribed
amount ({prf:ref}`lem-displacements-that-change-birkhoff-sums`); the map that a time map of the flow induces on a strip, whose powers are
all uniquely ergodic, with a generator of eight sets ({prf:ref}`prop-return-map-of-the-mixing-flow`); and mixing real-analytic flows on
every torus of dimension at least $3$ ({prf:ref}`ex-mixing-flows-on-tori`).

**Conventions.** Here $\mathbb{N}=\{0,1,2,\dots\}$, $\pi$ denotes the projection $\mathbb{R}^k\to\mathbb{T}^k$ for every $k$, and
$\lambda_k$ is the Haar measure of $\mathbb{T}^k$ with total mass $1$. For $k=0$ the space $\mathbb{T}^0$ is a point. Functions on
$\mathbb{T}^k$ are also regarded as $\mathbb{Z}^k$-periodic functions on $\mathbb{R}^k$, and $\partial_i$ is the partial derivative in the
$i$th coordinate. For $y\in\mathbb{R}$ let $\|y\|$ be the distance from $y$ to the nearest integer. It depends only on $\pi(y)$, and for
$x,x'\in\mathbb{T}^k$ let $\operatorname{dist}(x,x')=\max_i\|x_i-x'_i\|$. The standard basis of $\mathbb{R}^2$ is $e_1,e_2$. Measurable
automorphisms, special flows, and their measures are those of [](#sec-special-flows-and-time-changes). If $S$ is a measurable automorphism
of $Y$, $R$ a translation of $\mathbb{T}^2$, and $f\colon\mathbb{T}^2\to(0,\infty)$ a Borel function, then *the special flow over $S\times
R$ under $f$* is the special flow over the automorphism $(y,x)\mapsto(S(y),R(x))$ of $Y\times\mathbb{T}^2$ under the function $(y,x)\mapsto
f(x)$. Its points are the triples $(y,x,s)$ with $0\leq s<f(x)$. The Birkhoff sums of $f$ under $R$ are written
$f_m(x)=\sum_{k=0}^{m-1}f(R^k(x))$ for $m\geq0$. If $S$ preserves the probability measure $\nu$ and $\int f\,d\lambda_2=1$, then the measure
$(\nu\otimes\lambda_2)^f$ of the special flow is a probability measure, and it is the measure for which the flow is considered. The space
$Y$ can be a point, and then $Y$ and $S$ are left out.

(sec-interlaced-denominators)=
## Interlaced denominators and the roof function

:::{prf:definition} Interlaced pairs and their roof functions
:label: def-interlaced-pair-and-roof

A *sparse sequence* is a sequence $(Q_j)_{j\geq1}$ of integers with

$$
Q_1\geq2\qquad\text{and}\qquad Q_{j+1}>\exp(10Q_j^2)\quad\text{for all }j\geq1 .
$$

For such a sequence and for $j\geq1$ let $i(j)=1$ if $j$ is odd, $i(j)=2$ if $j$ is even, and $a_j=\exp(-Q_j^2)$. A pair
$\alpha=(\alpha_1,\alpha_2)$ of irrational numbers in $(0,1)$ is *interlaced* along $(Q_j)$ if the denominators $q_1,q_2,q_3,\dots$ of the
convergents of $\alpha_1$ are $Q_1,Q_3,Q_5,\dots$, and those of $\alpha_2$ are $Q_2,Q_4,Q_6,\dots$. The *translation* of the pair is the map
$R(x)=x+\pi(\alpha)$ of $\mathbb{T}^2$, and its *roof function* is

$$
f(x)=1+\sum_{j\geq1}a_j\cos\bigl(2\pi Q_jx_{i(j)}\bigr)\qquad(x\in\mathbb{T}^2).
$$ (eq-roof-function-of-an-interlaced-pair)
:::

The pair determines the sequence $(Q_j)$, and so it determines $R$ and $f$. The denominator $q_0=1$, which belongs to every number, is left
out.

:::{prf:lemma} Interlaced continued fractions
:label: lem-interlaced-continued-fractions

In (2), (3), and (4) let $\alpha$ be interlaced along the sparse sequence $(Q_j)$, with the translation $R$ and the roof function $f$.

1. For every integer $N\geq2$ there are a sparse sequence $(Q_j)$ with $Q_1=N$ and a pair that is interlaced along it.
1. For $j\geq1$

   $$
     \frac1{Q_j+Q_{j+2}}<\|Q_j\alpha_{i(j)}\|<\frac1{Q_{j+2}},
   $$

   and $\|n\alpha_{i(j)}\|\geq\|Q_j\alpha_{i(j)}\|$ for every integer $n$ with $1\leq n<Q_{j+2}$.
1. The numbers $1,\alpha_1,\alpha_2$ are linearly independent over $\mathbb{Q}$. For every integer $k\neq0$ the map $R^k$ is uniquely
   ergodic, with the invariant probability measure $\lambda_2$, and it is ergodic for $\lambda_2$.
1. We have $\sum_ja_j<\frac1{50}$. The series {eq}`eq-roof-function-of-an-interlaced-pair` converges uniformly on the set of the
   $z\in\mathbb{C}^2$ with $|\operatorname{Im}z_1|,|\operatorname{Im}z_2|\leq\rho$, for every $\rho>0$. So $f$ is the restriction of an
   entire function on $\mathbb{C}^2$. Moreover $f(-x)=f(x)$, $\frac{49}{50}<f(x)<\frac{51}{50}$, and
   $|f(x)-f(x')|\leq2\operatorname{dist}(x,x')$ for all $x,x'\in\mathbb{T}^2$, and $\int f\,d\lambda_2=1$.
:::

:::{prf:proof}
(1) We first show that for every sequence $(b_k)_{k\geq1}$ of integers $b_k\geq1$ there is an irrational number $\beta\in(0,1)$ with the
continued fraction expansion $0,b_1,b_2,\dots$. For an integer $b\geq1$ the map $g_b(t)=1/(b+t)$ is continuous and injective, and it takes
$[0,1]$ into $[0,1]$. The sets $g_{b_1}\circ\dots\circ g_{b_n}([0,1])$ with $n\geq1$ are compact and nonempty, and they decrease. Let
$\beta$ be a common point of them. For every $n\geq0$ there is $t_n\in[0,1]$ with $\beta=g_{b_1}\circ\dots\circ g_{b_n}(t_n)$, where
$t_0=\beta$. Since the maps are injective, $t_n=g_{b_{n+1}}(t_{n+1})=1/(b_{n+1}+t_{n+1})$ for all $n\geq0$. So all $t_n$ are positive, and
then all $t_n$ are smaller than $1$. From $1/t_n=b_{n+1}+t_{n+1}$ and $0<t_{n+1}<1$ we see that the numbers of
{prf:ref}`def-continued-fraction-expansion` for $\beta$ are $\alpha_0=t_0$, $a_0=0$, $\alpha_n=1/t_{n-1}$, and $a_n=b_n$ for $n\geq1$. The
expansion does not end, and so $\beta$ is irrational ({prf:ref}`prop-finite-continued-fractions`).

Let $Q_{-1}=Q_0=1$ and $Q_1=N$, and let $Q_2$ be an integer with $Q_2>\exp(10N^2)$. If $Q_1,\dots,Q_j$ are chosen, where $j\geq2$, let
$c_{j+1}\geq1$ be an integer for which the number $Q_{j+1}=c_{j+1}Q_{j-1}+Q_{j-3}$ is larger than $\exp(10Q_j^2)$. This gives a sparse
sequence. Let $\alpha_1$ be the irrational number in $(0,1)$ with the partial quotients $0,Q_1,c_3,c_5,\dots$, and let $\alpha_2$ be the one
with the partial quotients $0,Q_2,c_4,c_6,\dots$. The denominators of $\alpha_1$ satisfy $q_0=1=Q_{-1}$ and $q_1=Q_1$, and by the recursion
$q_k=a_kq_{k-1}+q_{k-2}$ they are $Q_1,Q_3,Q_5,\dots$. In the same way those of $\alpha_2$ are $Q_2,Q_4,\dots$, because $q_0=1=Q_0$.

(2) Let $i=i(j)$. There is $k\geq1$ such that $Q_j=q_k$ and $Q_{j+2}=q_{k+1}$ are denominators of $\alpha_i$. Let $p_k$ and $p_{k+1}$ be the
corresponding numerators, and let $\delta_k=|q_k\alpha_i-p_k|$. By {prf:ref}`prop-convergents-of-continued-fractions`(2) and (3) and because
$\alpha_i$ is irrational, $0<\delta_{k+1}<\delta_k$ and $q_{k+1}\delta_k+q_k\delta_{k+1}=1$. Hence
$q_{k+1}\delta_k<1<(q_k+q_{k+1})\delta_k$. In particular $\delta_k<\frac12$, so that $\delta_k=\|Q_j\alpha_i\|$, and the first claim
follows. For the second one let $1\leq n<q_{k+1}$, and let $m$ be an integer. By part (1) of the same proposition there are integers $a$ and
$b$ with $n=aq_k+bq_{k+1}$ and $m=ap_k+bp_{k+1}$. By part (2)

$$
|n\alpha_i-m|=|a(-1)^k\delta_k+b(-1)^{k+1}\delta_{k+1}|=|a\delta_k-b\delta_{k+1}| .
$$

We have $a\neq0$, because $bq_{k+1}$ does not lie between $1$ and $q_{k+1}-1$. If $b=0$, then the right-hand side is
$|a|\delta_k\geq\delta_k$. If $b\geq1$, then $aq_k=n-bq_{k+1}<0$, and if $b\leq-1$, then $aq_k>0$. So for $b\neq0$ the numbers $a$ and $b$
have different signs, and the right-hand side is $|a|\delta_k+|b|\delta_{k+1}\geq\delta_k$.

(3) Let $c_0+c_1\alpha_1+c_2\alpha_2=0$ with integers $c_0,c_1,c_2$. If $c_1=0$ or $c_2=0$, then all three numbers are $0$, because
$\alpha_1$ and $\alpha_2$ are irrational. Suppose that $c_1\neq0$ and $c_2\neq0$. Let $j\geq3$ be odd with $Q_j>|c_2|$. By (2)

$$
\|c_2Q_j\alpha_2\|=\|c_1Q_j\alpha_1\|\leq|c_1|\,\|Q_j\alpha_1\|<\frac{|c_1|}{Q_{j+2}} .
$$

On the other hand $1\leq|c_2|Q_j<Q_j^2<Q_{j+1}$. So by (2) for the even index $j-1$

$$
\|c_2Q_j\alpha_2\|\geq\|Q_{j-1}\alpha_2\|>\frac1{Q_{j-1}+Q_{j+1}}>\frac1{2Q_{j+1}} .
$$

Hence $Q_{j+2}<2|c_1|Q_{j+1}$. Since $Q_{j+2}>10Q_{j+1}^2$, this gives $5Q_{j+1}<|c_1|$ for all odd $j\geq3$ with $Q_j>|c_2|$, which is
false for large $j$.

Let $k\neq0$. For $n\in\mathbb{Z}^2$ with $n\neq0$ the number $k(n_1\alpha_1+n_2\alpha_2)$ is not an integer. So the character $e_n$ of
{prf:ref}`def-characters-of-the-torus` takes a value different from $1$ at $k\pi(\alpha)$, and the translation $R^k$ is ergodic for
$\lambda_2$ by {prf:ref}`thm-ergodic-affine-maps-of-tori`, applied to the identity matrix. By
{prf:ref}`thm-ergodic-translations-of-compact-groups` the multiples of $k\pi(\alpha)$ are dense in $\mathbb{T}^2$, and by
{prf:ref}`thm-rotations-with-dense-powers` the map $R^k$ is uniquely ergodic.

(4) The numbers $Q_j$ are different integers, and they are at least $2$. So

$$
\sum_{j\geq1}a_j\leq\sum_{q\geq2}e^{-q^2}\leq e^{-4}+\sum_{q\geq3}e^{-3q}=e^{-4}+\frac{e^{-9}}{1-e^{-3}}<\frac1{50} .
$$

For $|\operatorname{Im}z_i|\leq\rho$ we have $|a_j\cos(2\pi Q_jz_i)|\leq e^{-Q_j^2+2\pi\rho Q_j}$, and $\sum_{q\geq2}e^{-q^2+2\pi\rho
q}<\infty$. So the series converges uniformly on the given sets, and its sum is an entire function
({prf:ref}`thm-limits-holomorphic-several-variables`). The function $f$ is even, because the cosine is even, and
$|f-1|\leq\sum_ja_j<\frac1{50}$. All terms of the series have the integral $0$ over $\mathbb{T}^2$, so that $\int f\,d\lambda_2=1$. The
derivative of $s\mapsto a_j\cos(2\pi Q_js)$ is bounded by $2\pi Q_ja_j$. We have

$$
\sum_{j\geq1}Q_ja_j\leq\sum_{q\geq2}q\,e^{-q^2}\leq\sum_{q\geq2}e^{q-q^2}\leq\sum_{q\geq2}e^{-q}=\frac{e^{-2}}{1-e^{-1}}<\frac14,
$$ (eq-sum-of-the-derivatives-of-the-roof)

since $q\leq e^q$ and $q^2-q\geq q$ for $q\geq2$. So $|f(x)-f(x')|\leq\frac{2\pi}4\operatorname{dist}(x,x')\leq2\operatorname{dist}(x,x')$.
:::

(sec-stretching-of-birkhoff-sums)=
## Stretching of the Birkhoff sums

The Birkhoff sums of the $j$th term of the roof function stay in phase as long as the number of the summands is small compared with
$Q_{j+2}$, and then their derivative grows linearly. Since the denominators of the two numbers alternate, for every large time $t$ there is
a term, in one of the two coordinates, that is in this state and that gives the main contribution to the derivative in this coordinate. The
lemma makes this precise.

:::{prf:lemma} Derivatives of the Birkhoff sums
:label: lem-stretching-of-birkhoff-sums

Let $\alpha$ be interlaced along the sparse sequence $(Q_j)$, with the numbers $i(j)$ and $a_j$, the translation $R$, and the roof function
$f$. For $t\geq e^{2Q_1^2}$ let $j(t)$ be the index $j$ with

$$
e^{2Q_j^2}\leq t<e^{2Q_{j+1}^2} .
$$

Let $j=j(t)$, $i=i(j)$, and $L_t=2\pi tQ_ja_j$.

1. We have $ta_j\geq\sqrt t$. As $t\to\infty$, $j(t)\to\infty$, and hence $a_{j(t)}\to0$.
1. Let $0\leq\omega\leq1$, and let $m$ be an integer with $|m-t|\leq\omega t$. Then for all $x\in\mathbb{R}^2$

   $$
     \bigl|\partial_if_m(x)+L_t\sin(2\pi Q_jx_i)\bigr|\leq(\omega+2a_j)\,L_t .
   $$
:::

:::{prf:proof}
(1) Since $t\geq e^{2Q_j^2}$, we have $a_j=e^{-Q_j^2}\geq t^{-1/2}$. The numbers $e^{2Q_j^2}$ increase to $\infty$, and so $j(t)\to\infty$.

(2) We have $0\leq m\leq2t$. The series {eq}`eq-roof-function-of-an-interlaced-pair` converges uniformly on every closed strip
({prf:ref}`lem-interlaced-continued-fractions`(4)), and so it can be differentiated term by term
({prf:ref}`thm-limits-holomorphic-several-variables`). Hence

$$
\partial_if_m(x)=-2\pi\sum_{l\geq1,\ i(l)=i}Q_la_l\,s_l,\qquad s_l=\sum_{k=0}^{m-1}\sin\bigl(2\pi Q_l(x_i+k\alpha_i)\bigr) .
$$

We compare the terms with $L_t$. The indices $l$ with $i(l)=i$ are those of the parity of $j$.

*The term with $l=j$.* The number $k\,Q_j\alpha_i$ has at most the distance $k\|Q_j\alpha_i\|<k/Q_{j+2}$ from the nearest integer
({prf:ref}`lem-interlaced-continued-fractions`(2)). So each summand of $s_j$ differs from $\sin(2\pi Q_jx_i)$ by at most $2\pi k/Q_{j+2}$,
and

$$
|s_j-t\sin(2\pi Q_jx_i)|\leq|m-t|+\frac{\pi m^2}{Q_{j+2}}\leq\omega t+\frac{4\pi t^2}{Q_{j+2}} .
$$

Here

$$
\frac t{Q_{j+2}}\leq\exp(2Q_{j+1}^2-10Q_{j+1}^2)\leq e^{-8Q_j^2} .
$$

Hence $|2\pi Q_ja_js_j-L_t\sin(2\pi Q_jx_i)|\leq(\omega+4\pi e^{-8Q_j^2})L_t$.

*The terms with $l\leq j-2$.* For $\beta\in\mathbb{R}\setminus\mathbb{Z}$ and $\theta\in\mathbb{R}$

$$
\Bigl|\sum_{k=0}^{m-1}\sin(\theta+2\pi k\beta)\Bigr|\leq\Bigl|\sum_{k=0}^{m-1}e^{2\pi ik\beta}\Bigr|=\frac{|\sin\pi m\beta|}{|\sin\pi\beta|}
\leq\frac1{2\|\beta\|} .
$$

With $\beta=Q_l\alpha_i$ {prf:ref}`lem-interlaced-continued-fractions`(2) gives $|s_l|\leq\frac12(Q_l+Q_{l+2})\leq Q_{l+2}\leq Q_j$. By
{eq}`eq-sum-of-the-derivatives-of-the-roof` these terms together contribute at most $2\pi Q_j\sum_lQ_la_l\leq2\pi Q_j=L_t/(ta_j)$. By (1)
this is at most $t^{-1/2}L_t\leq a_jL_t$.

*The terms with $l\geq j+2$.* We have $|s_l|\leq m\leq2t$, and $q\,e^{-q^2}\leq e^{q-q^2}\leq e^{-q}$ for $q\geq2$. So these terms
contribute at most

$$
4\pi t\sum_{l\geq j+2}Q_la_l\leq4\pi t\sum_{q\geq Q_{j+2}}e^{-q}\leq8\pi t\,e^{-Q_{j+2}}=\frac{4e^{-Q_{j+2}}}{Q_ja_j}\,L_t\leq2e^{Q_j^2-Q_{j+2}}L_t .
$$

Since $Q_{j+2}>\exp(10Q_j^2)>10Q_j^2$, this is at most $2e^{-9Q_j^2}L_t$.

Altogether the left-hand side in (2) is at most $(\omega+4\pi e^{-8Q_j^2}+a_j+2e^{-9Q_j^2})L_t$. Now $4\pi+2<16$, and
$16e^{-8Q_j^2}\leq16e^{-28}e^{-Q_j^2}\leq a_j$, because $Q_j\geq2$. This gives the claim.
:::

Where $\sin(2\pi Q_jx_i)$ is not small, a displacement of $x$ in the direction $e_i$ by about $-w/(L_t\sin(2\pi Q_jx_i))$ changes the
Birkhoff sum by about $w$. The displacement can be chosen as a diffeomorphism that nearly preserves the measure.

:::{prf:lemma} Displacements that change the Birkhoff sums by a given amount
:label: lem-displacements-that-change-birkhoff-sums

Let $\alpha$ be interlaced along the sparse sequence $(Q_j)$, with the roof function $f$ and its Birkhoff sums $f_m$ under the translation
of the pair. Let $w\in\mathbb{R}$, and let $\omega\colon[1,\infty)\to[0,1]$ be a function with $\omega(t)\to0$ as $t\to\infty$. There are a
number $t_0\geq1$, a function $\kappa\colon[t_0,\infty)\to(0,\infty)$ with $\kappa(t)\to0$ as $t\to\infty$, and for every $t\geq t_0$ a
homeomorphism $B_t$ of $\mathbb{T}^2$ and a Borel set $G_t\subseteq\mathbb{T}^2$ with the following properties.

- (a) $\operatorname{dist}(B_t(x),x)\leq\kappa(t)$ for all $x\in\mathbb{T}^2$.
- (b) $\bigl|\int\varphi\circ B_t\,d\lambda_2-\int\varphi\,d\lambda_2\bigr|\leq\kappa(t)\sup|\varphi|$ for every bounded Borel function
  $\varphi\colon\mathbb{T}^2\to\mathbb{R}$.
- (c) $\lambda_2(\mathbb{T}^2\setminus G_t)\leq\kappa(t)$, and

  $$
    \bigl|f_m(B_t(x))-f_m(x)-w\bigr|\leq\kappa(t)
  $$

  for all $x\in G_t$ and all integers $m$ with $|m-t|\leq\omega(t)\,t$.
:::

:::{prf:proof}
For $t\geq e^{2Q_1^2}$ let $j$, $i$, and $L=L_t$ be as in {prf:ref}`lem-stretching-of-birkhoff-sums`. We write $Q=Q_j$, $a=a_j$, and
$\sigma(u)=\sin(2\pi Qu)$ for $u\in\mathbb{R}$. Let $\varepsilon=\omega(t)+2a$ and $\eta=\max\{\varepsilon^{1/2},t^{-1/8}\}$. These numbers
depend on $t$, and as $t\to\infty$ we have $\varepsilon\to0$ and $\eta\to0$. Since $ta\geq t^{1/2}$ and $\eta\geq t^{-1/8}$,

$$
\frac\varepsilon\eta\leq\varepsilon^{1/2},\qquad\frac1{ta\eta^2}\leq t^{-1/4} .
$$ (eq-cutoff-parameters)

Fix a smooth function $\chi\colon\mathbb{R}\to[0,1]$ that is $0$ on $[-1,1]$ and $1$ outside $(-2,2)$, and let $c=\sup|\chi'|$. For
$u\in\mathbb{R}$ let

$$
h(u)=-\frac wL\cdot\frac{\chi(\sigma(u)/\eta)}{\sigma(u)}\quad\text{if }\sigma(u)\neq0,\qquad h(u)=0\quad\text{if }\sigma(u)=0 .
$$

The function $h$ is $0$ where $|\sigma|\leq\eta$. So it is smooth, and it has the period $1$, because $Q$ is an integer. It satisfies
$|h|\leq|w|/(L\eta)$. Where $|\sigma|\geq\eta$ we have

$$
\begin{aligned}
|h'(u)|&=\frac{|w|}L\cdot2\pi Q\,|\cos(2\pi Qu)|\,\Bigl|\frac{\chi'(\sigma(u)/\eta)}{\eta\,\sigma(u)}-\frac{\chi(\sigma(u)/\eta)}{\sigma(u)^2}\Bigr|\\
&\leq\frac{2\pi Q|w|(c+1)}{L\eta^2}=\frac{|w|(c+1)}{ta\eta^2} .
\end{aligned}
$$

By {eq}`eq-cutoff-parameters` $|h'|\leq|w|(c+1)t^{-1/4}$ everywhere. Let $t$ be so large that this bound is at most $\frac12$. Then
$u\mapsto u+h(u)$ is an increasing bijection of $\mathbb{R}$ with a positive derivative. So $x\mapsto x+h(x_i)e_i$ is the lift of a
homeomorphism $B_t$ of $\mathbb{T}^2$ ({prf:ref}`prop-lifts-of-maps-of-tori`), and the determinant of its derivative at $x$ is
$1+h'(x_i)\in[\frac12,\frac32]$.

(a) The distance from $B_t(x)$ to $x$ is at most $|w|/(L\eta)\leq|w|/(ta\eta^2)\leq|w|t^{-1/4}$, because $L\geq ta$ and, for large $t$,
$\eta\leq1$.

(b) By {prf:ref}`lem-densities-under-diffeomorphisms-of-tori`(1) the image of $\lambda_2$ under $B_t$ is $p'\lambda_2$ with
$p'(B_t(x))=(1+h'(x_i))^{-1}$. So $|p'-1|\leq2\sup|h'|$, and the difference in (b) is
$\bigl|\int\varphi\,(p'-1)\,d\lambda_2\bigr|\leq2|w|(c+1)t^{-1/4}\sup|\varphi|$.

(c) Let $G_t$ be the set of the $x\in\mathbb{T}^2$ with $|\sigma(x_i)|\geq2\eta$. The maps $u\mapsto Qu$ and $u\mapsto2u$ of $\mathbb{T}$
preserve the Haar measure ({prf:ref}`thm-toral-endomorphisms-and-haar-measure`), and $|\sin2\pi u|\geq2\|2u\|$ for all $u$. So the measure
of the complement of $G_t$ is at most that of the set of the $u\in\mathbb{T}$ with $\|2u\|<\eta$, which is at most $2\eta$. Let $x\in G_t$,
and let $m$ be an integer with $|m-t|\leq\omega(t)t$. We choose a point of $\mathbb{R}^2$ over $x$ and denote it by the same letter. Then
$h(x_i)=-w/(L\sigma(x_i))$, because $\chi=1$ outside $(-2,2)$. For $v$ between $0$ and $h(x_i)$ we have

$$
|\sigma(x_i+v)-\sigma(x_i)|\leq2\pi Q\,|v|\leq\frac{2\pi Q|w|}{L\eta}=\frac{|w|}{ta\eta} .
$$

So by {prf:ref}`lem-stretching-of-birkhoff-sums`(2) the number $\partial_if_m(x+ve_i)$ differs from $-L\sigma(x_i)$ by at most
$L(\varepsilon+|w|/(ta\eta))$. We integrate over $v$ from $0$ to $h(x_i)$. Since $-L\sigma(x_i)h(x_i)=w$,

$$
\begin{aligned}
\bigl|f_m(x+h(x_i)e_i)-f_m(x)-w\bigr|&\leq|h(x_i)|\,L\Bigl(\varepsilon+\frac{|w|}{ta\eta}\Bigr)\\
&\leq|w|\Bigl(\frac\varepsilon\eta+\frac{|w|}{ta\eta^2}\Bigr)\leq|w|\bigl(\varepsilon^{1/2}+|w|t^{-1/4}\bigr) .
\end{aligned}
$$

All the bounds in (a), (b), and (c) tend to $0$ as $t\to\infty$. Let $\kappa(t)$ be the sum of these bounds and of $1/t$.
:::

(sec-common-mixing-roof)=
## A common mixing roof

The roof function in the next theorem depends neither on the map $S$ nor on the space $Y$, and no topology on $Y$ is assumed. The idea of
the proof is that the displacements of {prf:ref}`lem-displacements-that-change-birkhoff-sums` move a typical point by very little, but at
the time $t$ the displaced point is close to the place where the original point is at the time $t-w$. So the flow has nearly the same
correlations at the times $t$ and $t-w$, for every $w$. If the flow is ergodic, then this leaves only one possible limit.

:::{prf:theorem} A common mixing roof
:label: thm-common-mixing-roof

Let $\alpha$ be interlaced along a sparse sequence, with the translation $R$ of $\mathbb{T}^2$ and the roof function $f$. Let $S$ be a
measurable automorphism of a probability space $(Y,\nu)$ that preserves $\nu$, and let $F$ be the special flow over $S\times R$ under the
function $(y,x)\mapsto f(x)$, for the probability measure $(\nu\otimes\lambda_2)^f$. Then $F$ is mixing if and only if $S\times R$ is
ergodic for $\nu\otimes\lambda_2$. In particular the special flow over $R$ under $f$ is mixing.
:::

:::{prf:proof}
Let $M=\{(y,x,s):y\in Y,\ x\in\mathbb{T}^2,\ 0\leq s<f(x)\}$ be the space of $F$, and let $\mu=(\nu\otimes\lambda_2)^f$. If $F$ is mixing,
then it is ergodic ({prf:ref}`thm-mixing-implies-ergodicity`), and then $S\times R$ is ergodic
({prf:ref}`thm-ergodicity-of-special-flows`(2)). For $Y$ a point the map $R$ is ergodic ({prf:ref}`lem-interlaced-continued-fractions`(3)).
So it remains to show that $F$ is mixing if $S\times R$ is ergodic. Suppose that this holds. Then $F$ is ergodic by
{prf:ref}`thm-ergodicity-of-special-flows`(2). Fix $w\in\mathbb{R}$.

*The number of the returns.* For $x\in\mathbb{T}^2$, $0\leq s<f(x)$, and $t\geq w$ let $m(x,s,t-w)\geq0$ be the integer $m$ with $f_m(x)\leq
s+t-w<f_{m+1}(x)$. It exists, because $f\geq\frac{49}{50}$. For $p=(y,x,s)\in M$ and $m=m(x,s,t-w)$ we have

$$
F_{t-w}(p)=\bigl(S^m(y),R^m(x),u\bigr),\qquad u=s+t-w-f_m(x) .
$$ (eq-point-after-the-time-t-w)

Let $\omega(t)=\min\{1,\sup_{x,s}|m(x,s,t-w)-t|/t\}$ for $t\geq\max\{1,w\}$, and $\omega(t)=1$ for the other $t\geq1$. We claim that
$\omega(t)\to0$ as $t\to\infty$. Since $f\leq\frac{51}{50}$, the numbers $m(x,s,t-w)$ tend to $\infty$ as $t\to\infty$, uniformly in $x$ and
$s$, and since $f\geq\frac{49}{50}$ they are at most $\frac{50}{49}(t-w+2)$. By {prf:ref}`lem-interlaced-continued-fractions`(3) and
{prf:ref}`thm-unique-ergodicity-and-uniform-convergence` we have $f_n/n\to1$ uniformly on $\mathbb{T}^2$ as $n\to\infty$. So
$|f_m(x)-m|/t\to0$ uniformly for $m=m(x,s,t-w)$. The number $u$ of {eq}`eq-point-after-the-time-t-w` lies in $[0,2)$, and so does $s$. Hence
$|f_m(x)-t|\leq2+|w|$, and the claim follows.

Let $t_0$, $\kappa$, $B_t$, and $G_t$ be as in {prf:ref}`lem-displacements-that-change-birkhoff-sums` for $w$ and this function $\omega$. In
the following $t$ is so large that $t\geq\max\{t_0,w\}$ and $\omega(t)<1$, and we write $\kappa$ for $\kappa(t)$. Then
$|m(x,s,t-w)-t|\leq\omega(t)t$ for all $x$ and $s$.

*Displacement of the points of $M$.* Let $A_t$ be the set of the $(y,x,s)\in M$ with $s<f(B_t(x))$, and let $E_t(y,x,s)=(y,B_t(x),s)$ for
$(y,x,s)\in A_t$. This is a measurable map $A_t\to M$. By {prf:ref}`lem-interlaced-continued-fractions`(4) and (a) we have
$|f(B_t(x))-f(x)|\leq2\kappa$ for all $x$. So $\mu(M\setminus A_t)\leq2\kappa$. Let $g\colon M\to\mathbb{R}$ be a bounded measurable
function, and let $g=0$ on $(Y\times\mathbb{T}^2\times[0,2))\setminus M$. The integral of $g(y,B_t(x),s)$ over
$Y\times\mathbb{T}^2\times[0,2)$ differs from $\int_Mg\,d\mu$ by at most $2\kappa\sup|g|$: apply (b) for every fixed $y$ and $s$, and
integrate over $y$ and $s$ ({prf:ref}`thm-fubini`). It differs from $\int_{A_t}g\circ E_t\,d\mu$ by the integral over the points with
$f(x)\leq s<f(B_t(x))$, whose absolute value is at most $2\kappa\sup|g|$. Hence

$$
\Bigl|\int_Mg\,d\mu-\int_{A_t}g\circ E_t\,d\mu\Bigr|\leq4\kappa\sup|g| .
$$ (eq-displacement-and-integrals)

*Comparison of the two times.* Let $N_t$ be the set of the $p=(y,x,s)\in M$ such that $p\notin A_t$, or $x\notin G_t$, or the height $u$ of
the point $F_{t-w}(p)=(S^m(y),R^m(x),u)$ does not satisfy $3\kappa\leq u<f(R^m(x))-3\kappa$. The first two conditions define sets of measure
at most $2\kappa$ each, because $f<2$. Since $F_{t-w}$ preserves $\mu$, the third one defines a set of measure at most $6\kappa$. So
$\mu(N_t)\leq10\kappa$. Let $p\in M\setminus N_t$, let $m$ and $u$ be as in {eq}`eq-point-after-the-time-t-w`, and let

$$
u'=s+t-f_m(B_t(x))=u-\bigl(f_m(B_t(x))-f_m(x)-w\bigr) .
$$

By (c) $|u'-u|\leq\kappa$, and so $u'\geq0$. The points $R^m(B_t(x))$ and $R^m(x)$ have the same distance as $B_t(x)$ and $x$. So
$f(R^m(B_t(x)))\geq f(R^m(x))-2\kappa>u+\kappa\geq u'$. This means that $f_m(B_t(x))\leq s+t<f_{m+1}(B_t(x))$. Hence

$$
F_t(E_t(p))=\bigl(S^m(y),R^m(B_t(x)),u'\bigr).
$$ (eq-comparison-of-the-two-times)

So $F_t(E_t(p))$ and $F_{t-w}(p)$ have the same first coordinate, and their second and third coordinates have at most the distance $\kappa$.

*The correlations.* We claim that for all real functions $g,h\in L^2(\mu)$

$$
\int g\,(h\circ F_t)\,d\mu-\int g\,(h\circ F_{t-w})\,d\mu\to0\qquad(t\to\infty).
$$ (eq-correlations-at-two-times)

First let $g(y,x,s)=b(y)c(x,s)$ and $h(y,x,s)=b'(y)c'(x,s)$ with bounded measurable functions $b,b'\colon Y\to\mathbb{R}$ and continuous
functions $c,c'\colon\mathbb{T}^2\times[0,2]\to\mathbb{R}$. The functions $c$ and $c'$ are uniformly continuous
({prf:ref}`thm-heine-cantor`). So $\sup_{A_t}|g\circ E_t-g|\to0$ by (a), and $\sup_{M\setminus N_t}|h\circ F_t\circ E_t-h\circ F_{t-w}|\to0$
by the comparison. We apply {eq}`eq-displacement-and-integrals` to the function $g\,(h\circ F_t)$, which is bounded by $\sup|g|\sup|h|$. Its
integral over $M$ differs from

$$
\int_{A_t}(g\circ E_t)\,(h\circ F_t\circ E_t)\,d\mu
$$

by a term that tends to $0$. Since $\mu(N_t)\to0$ and $M\setminus N_t\subseteq A_t$, the last integral differs from $\int_Mg\,(h\circ
F_{t-w})\,d\mu$ by a term that tends to $0$. This proves {eq}`eq-correlations-at-two-times` for these $g$ and $h$, and hence for finite sums
of such functions. These sums are dense in $L^2(\mu)$. To see this, note that a function in $L^2(\mu)$, extended by $0$, belongs to
$L^2(\nu\otimes\lambda_2\otimes\lambda)$ on $Y\times\mathbb{T}^2\times[0,2]$, where $\lambda$ is Lebesgue measure. There the linear
combinations of the functions $1_{D\times E}$ with measurable sets $D\subseteq Y$ and $E\subseteq\mathbb{T}^2\times[0,2]$ are dense
({prf:ref}`thm-approximation-by-generators` and {prf:ref}`thm-density-simple-functions`), and $1_E$ is a limit in $L^2$ of continuous
functions ({prf:ref}`thm-density-continuous-functions`). Restriction to $M$ does not increase the norm. Since $\bigl|\int g\,(h\circ
F_t)\,d\mu\bigr|\leq\|g\|_2\|h\|_2$ for all $t$, {eq}`eq-correlations-at-two-times` holds for all $g,h\in L^2(\mu)$.

*Conclusion.* The flow preserves $\mu$, and so $\int g\,(h\circ F_{t-w})\,d\mu=\int(g\circ F_w)\,(h\circ F_t)\,d\mu$. Therefore
{eq}`eq-correlations-at-two-times`, which holds for every $w\in\mathbb{R}$, says that

$$
\int(g-g\circ F_w)\,(h\circ F_t)\,d\mu\to0\qquad(t\to\infty)
$$

for all $g,h\in L^2(\mu)$ and $w\in\mathbb{R}$. Let $H$ be the closed linear span of the functions $g-g\circ F_w$ in the real Hilbert space
$L^2(\mu)$. If $k\in L^2(\mu)$ is orthogonal to $H$, then $\int g\,k\,d\mu=\int(g\circ F_w)\,k\,d\mu=\int g\,(k\circ F_{-w})\,d\mu$ for all
$g$ and $w$, so that $k\circ F_{-w}=k$ for all $w$. Since $F$ is ergodic, $k$ is constant ({prf:ref}`thm-ergodicity-and-fixed-vectors`). So
$H=H^{\perp\perp}$ contains every function $g$ with $\int g\,d\mu=0$ ({prf:ref}`prop-orthogonal-complement`(2)). The set of the $g\in
L^2(\mu)$ with $\int g\,(h\circ F_t)\,d\mu\to0$ for all $h\in L^2(\mu)$ is a closed linear subspace. It contains the functions $g-g\circ
F_w$, and hence it contains $H$. For measurable sets $A,B\subseteq M$ we take $g=1_A-\mu(A)$ and $h=1_B$ and obtain $\mu(A\cap
F_t^{-1}(B))\to\mu(A)\mu(B)$ as $t\to\infty$. By {prf:ref}`prop-mixing-in-both-directions`(3) the flow $F$ is mixing.
:::

(sec-return-map-of-the-mixing-flow)=
## The return map of a time map

For $\tau>0$ let $\lambda_\tau$ be the Haar measure of $\mathbb{R}/\tau\mathbb{Z}$ with total mass $1$.

:::{prf:proposition} The return map of the mixing flow
:label: prop-return-map-of-the-mixing-flow

Let $\alpha$ be interlaced along a sparse sequence, with the translation $R$ and the roof function $f$. Let $0<\tau\leq\frac{49}{50}$, so
that $f>\tau$. Let $Z=\mathbb{T}^2\times(\mathbb{R}/\tau\mathbb{Z})$ with the probability measure $\zeta=\lambda_2\otimes\lambda_\tau$, and
let

$$
U\colon Z\to Z,\qquad U(x,s)=\bigl(R(x),\,s-f(x)\bmod\tau\bigr).
$$

1. Let $S$ be a measurable automorphism of a probability space $(Y,\nu)$ that preserves $\nu$, and let $F$ be the special flow over $S\times
   R$ under the function $(y,x)\mapsto f(x)$. If $[0,\tau)$ is identified with $\mathbb{R}/\tau\mathbb{Z}$, then the map that $F_\tau$
   induces on the strip $Y\times\mathbb{T}^2\times[0,\tau)$ is $S\times U$. If $S\times R$ is ergodic for $\nu\otimes\lambda_2$, then
   $F_\tau$ is mixing, $S\times U$ is ergodic for $\nu\otimes\zeta$, and $F_\tau$ and $S\times U$ are Kakutani equivalent.
1. The map $U$ is a homeomorphism that preserves $\zeta$. For every integer $k\neq0$ the map $U^k$ is minimal and uniquely ergodic, and
   $\zeta$ is its only invariant probability measure. In particular $U^k$ is ergodic for $\zeta$.
1. Let $\beta\colon Z\to\{0,1\}^3$ be the map for which the first and the second coordinate of $\beta(x,s)$ are $0$ if and only if $x_1$ and
   $x_2$, respectively, belong to $\pi([0,\frac12))$, and the third one is $0$ if and only if $s$ belongs to the image of $[0,\frac\tau2)$.
   The boundaries of the eight sets $\beta^{-1}(\xi)$ are null sets for $\zeta$. The map $z\mapsto(\beta(U^k(z)))_{k\in\mathbb{N}}$ is
   injective on $Z$. The partition of $Z$ into the sets $\beta^{-1}(\xi)$ is a one-sided and a two-sided generator of $U$. So $(Z,\zeta)$,
   $U$, and $\beta$ form an admissible decoration.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-return-of-a-time-map-to-a-strip` for the base $S\times R$. Part (3) there gives the form of the induced map. If
$S\times R$ is ergodic, then $F$ is mixing by {prf:ref}`thm-common-mixing-roof`. So the action of the closed subgroup $\tau\mathbb{Z}$ is
mixing ({prf:ref}`thm-mixing-and-closed-subgroups`(1)), and hence the map $F_\tau$ is mixing ({prf:ref}`prop-mixing-in-both-directions`(3)).
In particular $F_\tau$ is ergodic ({prf:ref}`thm-mixing-implies-ergodicity`), and {prf:ref}`prop-return-of-a-time-map-to-a-strip`(2) gives
the last two claims.

(2) The map $U$ is continuous, and so is its inverse $(x,s)\mapsto(R^{-1}(x),s+f(R^{-1}(x))\bmod\tau)$. By (1), with $Y$ a point, $U$ is
ergodic for $\zeta$, because $R$ is ergodic for $\lambda_2$.

*Every power $U^k$ with $k\geq1$ is ergodic.* Let $g\colon Z\to\mathbb{C}$ be a bounded Borel function with $g\circ U^k=g$ almost
everywhere. For a complex number $z$ with $z^k=1$ let $g_z=\frac1k\sum_{j=0}^{k-1}z^{-j}\,g\circ U^j$. Then $g_z\circ U=z\,g_z$ almost
everywhere, and the sum of the functions $g_z$ over the $k$ numbers $z$ is $g$. So it suffices to show that $G=g_z$ is constant almost
everywhere. For $n\in\mathbb{Z}$ and $x\in\mathbb{T}^2$ let

$$
b_n(x)=\int G(x,s)\,e^{-2\pi ins/\tau}\,d\lambda_\tau(s).
$$

Since $G(R(x),s-f(x))=z\,G(x,s)$ for almost every $(x,s)$, the substitution $s\mapsto s+f(x)$ shows that

$$
e^{-2\pi inf(x)/\tau}\,b_n(R(x))=z\,b_n(x)\qquad\text{for almost every }x .
$$ (eq-fourier-coefficients-of-an-eigenfunction)

Let $n\neq0$, and let $G_n(x,s)=b_n(x)e^{2\pi ins/\tau}$. By {eq}`eq-fourier-coefficients-of-an-eigenfunction`

$$
G_n(U(x,s))=b_n(R(x))\,e^{2\pi in(s-f(x))/\tau}=z\,G_n(x,s)
$$

almost everywhere. So the bounded function $G_n^k$ is invariant under $U$ almost everywhere, and it is constant almost everywhere, because
$U$ is ergodic ({prf:ref}`thm-invariant-functions-of-ergodic-actions`). Its integral over $s$ is $b_n(x)^k\int e^{2\pi
ikns/\tau}\,d\lambda_\tau(s)=0$. So the constant is $0$, and $b_n=0$ almost everywhere. For $n=0$ equation
{eq}`eq-fourier-coefficients-of-an-eigenfunction` gives $b_0\circ R^k=z^kb_0=b_0$ almost everywhere, and $b_0$ is constant almost
everywhere, because $R^k$ is ergodic ({prf:ref}`lem-interlaced-continued-fractions`(3)). So for almost every $x$ the function $s\mapsto
G(x,s)$ has the Fourier coefficients of the constant $b_0$, and $G=b_0$ almost everywhere ({prf:ref}`thm-fourier-series-on-the-torus`).

*Unique ergodicity and minimality.* For $k\geq1$ we have $U^k(x,s)=(R^k(x),s-f_k(x)\bmod\tau)$. The map $R^k$ is uniquely ergodic, and
$\zeta=\lambda_2\otimes\lambda_\tau$ is ergodic for $U^k$. So $U^k$ is uniquely ergodic by {prf:ref}`thm-furstenberg-group-extensions`. The
same probability measures are invariant under $U^k$ and $U^{-k}$. So $U^{-k}$ is uniquely ergodic, too, and $\zeta$ is ergodic for it
({prf:ref}`prop-unique-invariant-measure-is-ergodic`). The Haar measure $\zeta$ is strictly positive
({prf:ref}`prop-haar-measure-properties`(1)). So $U^k$ is minimal for all $k\neq0$ by {prf:ref}`thm-minimality-of-uniquely-ergodic-maps`(2).

(3) The boundary of $\beta^{-1}(\xi)$ is contained in the set of the $(x,s)$ for which $x_1$ or $x_2$ is $\pi(0)$ or $\pi(\frac12)$, or $s$
is the class of $0$ or $\frac\tau2$. This is a null set.

*The names are different.* Let $d\in\mathbb{T}$ with $d\neq0$. We claim that there is a nonempty open set $O\subseteq\mathbb{T}$ such that
$u\in\pi([0,\frac12))$ and $u+d\notin\pi([0,\frac12))$ for all $u\in O$. Let $d=\pi(e)$ with $0<e<1$. If $e\leq\frac12$, the classes of the
numbers in $(\frac12-e,\frac12)$ have this property, because $\frac12<v+e<1$ for such a number $v$. If $e>\frac12$, then those of the
numbers $v$ in $(0,1-e)$ have it, because then $v<\frac12<v+e<1$. The same is true for $\mathbb{R}/\tau\mathbb{Z}$ and the image of
$[0,\frac\tau2)$. Now let $(x,s)$ and $(x',s')$ be different points of $Z$. If $x_i\neq x'_i$ for an $i\in\{1,2\}$, let $d=x'_i-x_i$. The
$i$th coordinates of $U^k(x,s)$ and $U^k(x',s')$ are $x_i+\pi(k\alpha_i)$ and $x_i+\pi(k\alpha_i)+d$. Since $U$ is minimal, there is
$k\in\mathbb{N}$ such that the first of them belongs to $O$, and then $\beta(U^k(x,s))\neq\beta(U^k(x',s'))$. If $x=x'$, let $d=s'-s$. The
last coordinates of $U^k(x,s)$ and $U^k(x',s')$ are $s-f_k(x)$ and $s-f_k(x)+d$ modulo $\tau$. Again there is $k\in\mathbb{N}$ such that the
first of them belongs to the set $O$ for $d$, and the values of $\beta$ are different.

*The generator.* So the Borel map $\Theta(z)=(\beta(U^k(z)))_{k\in\mathbb{N}}$ from $Z$ to the compact metrizable space
$(\{0,1\}^3)^{\mathbb{N}}$ is injective. By {prf:ref}`thm-lusin-souslin` the image $\Theta(B)$ of a Borel set $B\subseteq Z$ is a Borel set,
and $B=\Theta^{-1}(\Theta(B))$. Hence $B$ belongs to the $\sigma$-algebra that is generated by the maps $\beta\circ U^k$ with
$k\in\mathbb{N}$. So the partition is a one-sided and a two-sided generator of $U$. By (2) and
{prf:ref}`prop-examples-of-admissible-decorations`(3) the decoration is admissible.
:::

In the coordinate $r=s/\tau$ the map $U$ is the real-analytic diffeomorphism $(x,r)\mapsto(R(x),r-\frac1\tau f(x))$ of $\mathbb{T}^3$, which
preserves $\lambda_3$.

(sec-coordinates-for-the-mixing-flow)=
## Real-analytic coordinates

The special flow over $R$ under $f$ is a time change of the linear flow on $\mathbb{T}^3$ with the velocity $(\alpha,1)$. The time change is
given by a density $p$ whose integral over the times from $0$ to $1$ along the orbit of the point $(x,0)$ is $f(x)$. Such a density is found
term by term: the $j$th term of $f$ is divided by the mean value of an exponential function along an orbit, and this mean value is not small
if the vertical frequency is chosen well. For the density that is obtained in this way, the triangular map that takes $p\lambda_3$ to
$\lambda_3$ is given by a formula. The points of $\mathbb{T}^3$ are written $\xi=(x_1,x_2,r)$.

:::{prf:proposition} Density and coordinates on the three-dimensional torus
:label: prop-analytic-coordinates-for-the-mixing-flow

Let $\alpha$ be interlaced along the sparse sequence $(Q_j)$, with the numbers $i(j)$ and $a_j$ and the roof function $f$. For $j\geq1$ let
$m_j$ be the integer with $|Q_j\alpha_{i(j)}+m_j|=\|Q_j\alpha_{i(j)}\|$, which is unique because $\alpha_{i(j)}$ is irrational, and let

$$
\theta_j=Q_j\alpha_{i(j)}+m_j,\qquad c_j=\int_0^1e^{2\pi i\theta_js}\,ds .
$$

Let

$$
p(x_1,x_2,r)=1+\sum_{j\geq1}a_j\operatorname{Re}\Bigl(\frac1{c_j}\,e^{2\pi i(Q_jx_{i(j)}+m_jr)}\Bigr).
$$

1. We have $|c_j|\geq\frac2\pi$ and $|m_j|\leq Q_j$ for all $j$. The function $p\colon\mathbb{T}^3\to\mathbb{R}$ is the restriction of an
   entire function on $\mathbb{C}^3$, $|p-1|<\frac1{30}$, and $\int p\,d\lambda_3=1$. Moreover

   $$
     \int_0^1p\bigl(x+\pi(s\alpha),\pi(s)\bigr)\,ds=f(x)\qquad(x\in\mathbb{T}^2).
   $$
1. For $t\in\mathbb{R}$ and $\xi\in\mathbb{T}^3$ there is exactly one number $d_t(\xi)\in\mathbb{R}$ with

   $$
     \int_0^{d_t(\xi)}p\bigl(\xi+\pi(s\alpha,s)\bigr)\,ds=t .
   $$

   The function $(t,\xi)\mapsto d_t(\xi)$ is real-analytic on $\mathbb{R}\times\mathbb{T}^3$, and
   $\frac{30}{31}|t|\leq|d_t(\xi)|\leq\frac{30}{29}|t|$. The maps $\psi_t(\xi)=\xi+\pi(d_t(\xi)\alpha,d_t(\xi))$ form a flow, which
   preserves $p\lambda_3$. It is the time change by the density $p$ of the linear flow with the velocity $(\alpha,1)$.
1. Let $u(x_1,r)$ and $v(x_2,r)$ be the sums of the terms with odd and with even $j$ in the series for $p$, so that $p=1+u+v$. Let $\widehat
   u$ and $\widehat v$ be their primitives in the first variable whose integrals over $[0,1]$ in this variable are $0$. Then $1+v>0$, and

   $$
     \widetilde C(x_1,x_2,r)=\Bigl(x_1+\frac{\widehat u(x_1,r)}{1+v(x_2,r)},\ x_2+\widehat v(x_2,r),\ r\Bigr)
   $$

   is the lift of a real-analytic diffeomorphism $C$ of $\mathbb{T}^3$ that takes $p\lambda_3$ to $\lambda_3$. We have $\det D\widetilde
   C=p$ and $\widetilde C(\xi+n)=\widetilde C(\xi)+n$ for $\xi\in\mathbb{R}^3$ and $n\in\mathbb{Z}^3$. The last coordinate of a point is not
   changed by $C$.
:::

:::{prf:proof}
(1) Since $0<\alpha_{i(j)}<1$ and $|\theta_j|\leq\frac12$, we have $|m_j|<Q_j+\frac12$, and hence $|m_j|\leq Q_j$. The number $\theta_j$ is
not $0$, because $\alpha_{i(j)}$ is irrational. So

$$
|c_j|=\Bigl|\frac{e^{2\pi i\theta_j}-1}{2\pi i\theta_j}\Bigr|=\frac{|\sin\pi\theta_j|}{\pi|\theta_j|}\geq\frac{2|\theta_j|}{\pi|\theta_j|}=\frac2\pi .
$$

The $j$th term of the series is $\frac{a_j}2$ times the sum of $c_j^{-1}e^{2\pi i(Q_jx_{i(j)}+m_jr)}$ and of the conjugate number. For
complex arguments with imaginary parts of absolute value at most $\rho$ we replace the conjugate number by $\overline{c_j}^{-1}e^{-2\pi
i(Q_jx_{i(j)}+m_jr)}$, and we see that the term is at most $\frac\pi2e^{-Q_j^2+4\pi\rho Q_j}$. The sum of these numbers over $j$ is finite.
So the series converges uniformly on every closed strip, and its sum is an entire function
({prf:ref}`thm-limits-holomorphic-several-variables`). On $\mathbb{R}^3$ we have $|p-1|\leq\frac\pi2\sum_ja_j<\frac\pi{100}<\frac1{30}$ by
{prf:ref}`lem-interlaced-continued-fractions`(4). Since $Q_j\neq0$, the integral of the $j$th term over $x_{i(j)}$ is $0$. So $\int
p\,d\lambda_3=1$. At the point $(x+s\alpha,s)$ the exponent in the $j$th term is $2\pi i(Q_jx_{i(j)}+\theta_js)$. So

$$
\int_0^1\operatorname{Re}\Bigl(\frac1{c_j}\,e^{2\pi i(Q_jx_{i(j)}+\theta_js)}\Bigr)\,ds=\operatorname{Re}\bigl(e^{2\pi iQ_jx_{i(j)}}\bigr)
=\cos(2\pi Q_jx_{i(j)}),
$$

and the last equation of (1) follows.

(2) For $\xi\in\mathbb{R}^3$ and $d\in\mathbb{R}$ let $A(d,\xi)=\int_0^dp(\xi+s(\alpha,1))\,ds$. This is a real-analytic function on
$\mathbb{R}\times\mathbb{R}^3$ by {prf:ref}`prop-rules-for-real-analytic-functions`(2) and (4), and $\frac{\partial}{\partial
d}A(d,\xi)=p(\xi+d(\alpha,1))\in[\frac{29}{30},\frac{31}{30}]$. So $A(\cdot,\xi)$ is an increasing bijection of $\mathbb{R}$ with
$A(0,\xi)=0$, there is exactly one $d_t(\xi)$ with $A(d_t(\xi),\xi)=t$, and it satisfies the given inequalities. By uniqueness it has the
periods $\mathbb{Z}^3$ in $\xi$. It is continuous in $(t,\xi)$, because

$$
\tfrac{29}{30}\,|d_t(\xi)-d_{t'}(\xi')|\leq|A(d_t(\xi),\xi)-A(d_{t'}(\xi'),\xi)|=|t-A(d_{t'}(\xi'),\xi)|,
$$

and the right-hand side tends to $|t'-A(d_{t'}(\xi'),\xi')|=0$ as $(t,\xi)\to(t',\xi')$. By
{prf:ref}`thm-real-analytic-inverse-function`(2), applied to the function $(t,\xi,d)\mapsto A(d,\xi)-t$, it is real-analytic. Since

$$
A(d+d',\xi)=A(d,\xi)+A\bigl(d',\xi+d(\alpha,1)\bigr)\qquad(d,d'\in\mathbb{R}),
$$

we have $d_{t+t'}(\xi)=d_t(\xi)+d_{t'}(\psi_t(\xi))$, and hence $\psi_{t+t'}(\xi)=\psi_{t'}(\psi_t(\xi))$ for all $t,t'\in\mathbb{R}$ and
$\xi\in\mathbb{T}^3$. So the maps $\psi_t$ form a flow. The functions $A(\cdot,\xi)$ are increasing bijections of $\mathbb{R}$ for all
$\xi$, so that no point has to be excluded in {prf:ref}`prop-time-change-by-a-density`(1), and $\psi$ is the time change by the density $p$.
It preserves $p\lambda_3$ by that proposition, since $\int p\,d\lambda_3=1$.

(3) By (1) the functions $u$ and $v$ are real-analytic, their integrals over the first variable are $0$, and $1+u+v=p>0$. So this is
{prf:ref}`cor-density-that-is-a-sum` with $l=1$. The equation for $\widetilde C(\xi+n)$ holds, because $\widehat u$, $\widehat v$, and $v$
are periodic.
:::

In the following proposition a diffeomorphism $T$ of $\mathbb{T}^l$ is added as a factor of the base. The special flow over $T\times R$
under $f$ is again a time change of the suspension of $T\times R$, by a density that does not depend on $T$.

:::{prf:proposition} Mixing time changes of suspension flows on tori
:label: prop-mixing-time-changes-of-suspension-flows

Let $\alpha$ be interlaced along a sparse sequence, with the translation $R$ and the roof function $f$, and let $d_t$, $C$, and $\widetilde
C$ be as in {prf:ref}`prop-analytic-coordinates-for-the-mixing-flow`. Let $l\geq0$, let $T$ be a real-analytic diffeomorphism of
$\mathbb{T}^l$ that preserves $\lambda_l$, and let $I$ be a real-analytic suspension path of $T$ that preserves $\lambda_l$, with the lift
$\Phi$ and the inverse lift $\Psi$. For $l=0$ the maps $T$ and $I(r)$ are the identity of a point, and the first component of all formulas
is left out.

1. There are maps $P_t\colon\mathbb{T}^{l+3}\to\mathbb{T}^{l+3}$ with

   $$
     P_t\bigl(z,C(x,\pi(r))\bigr)=\Bigl(I(r+d)\bigl(I(r)^{-1}(z)\bigr),\ C\bigl(x+\pi(d\alpha),\,\pi(r+d)\bigr)\Bigr)
   $$ (eq-mixing-flow-on-a-torus)

   for $t,r\in\mathbb{R}$, $z\in\mathbb{T}^l$, $x\in\mathbb{T}^2$, and $d=d_t(x,\pi(r))$. They form a flow $P$ on $\mathbb{T}^{l+3}$, and
   every $P_t$ is a real-analytic diffeomorphism that preserves $\lambda_{l+3}$. With $D_t(\xi)=d_t(\pi(\widetilde C^{-1}(\xi)))$ the map

   $$
     \widetilde P_t(y,\xi)=\Bigl(\Phi\bigl(\xi_3+D_t(\xi),\Psi(\xi_3,y)\bigr),\
     \widetilde C\bigl(\widetilde C^{-1}(\xi)+D_t(\xi)\,(\alpha,1)\bigr)\Bigr)
   $$ (eq-lift-of-the-mixing-flow-on-a-torus)

   of the points $y\in\mathbb{R}^l$ and $\xi\in\mathbb{R}^3$ is a lift of $P_t$. It is real-analytic in $(t,y,\xi)$, and $\widetilde
   P_t(\zeta+n)=\widetilde P_t(\zeta)+n$ for $n\in\mathbb{Z}^{l+3}$. So $P_t$ is isotopic to the identity in
   $\operatorname{Diff}^\omega(\mathbb{T}^{l+3},\lambda_{l+3})$.
1. The flow $P$ on $(\mathbb{T}^{l+3},\lambda_{l+3})$ is strictly isomorphic to the special flow over $T\times R$ under the function
   $(z,x)\mapsto f(x)$, for its measure $(\lambda_l\otimes\lambda_2)^f$.
1. The flow $P$ is mixing if and only if $T\times R$ is ergodic for $\lambda_l\otimes\lambda_2$. In this case every $P_t$ with $t\neq0$ is
   mixing, and for $0<\tau\leq\frac{49}{50}$ the map $P_\tau$ is Kakutani equivalent to $T\times U$, where $U$ is the map of
   {prf:ref}`prop-return-map-of-the-mixing-flow` for $\tau$. In any case $h_{\lambda_{l+3}}(P_t)=|t|\,h_{\lambda_l}(T)$ for
   $t\in\mathbb{R}$.
1. For every $t\in\mathbb{R}$ there is a number $\rho_0>0$, which depends only on $\alpha$ and $t$, with the following property. Suppose
   that $\Phi$ and $\Psi$ are the restrictions of the two maps of an entire family of lifts with one parameter. Then the right-hand sides of
   {eq}`eq-lift-of-the-mixing-flow-on-a-torus` for $t$ and for $-t$ extend to maps that are continuous on the set of the
   $(y,\xi)\in\mathbb{C}^l\times\mathbb{C}^3$ with $|\operatorname{Im}\xi_j|\leq\rho_0$ for $j=1,2,3$ and holomorphic in its interior. So
   $P_t$ belongs to $\mathcal{A}_\rho(\mathbb{T}^{l+3})$ for $0<\rho\leq\rho_0$.
:::

:::{prf:proof}
*The suspension flow.* For $r\in\mathbb{R}$ let $J(r)(z,x)=(I(r)(z),x+\pi(r\alpha))$ for $(z,x)\in\mathbb{T}^l\times\mathbb{T}^2$. This is a
real-analytic suspension path of $T\times R$ that preserves $\lambda_{l+2}$, because $(r,y,x)\mapsto(\Phi(r,y),x+r\alpha)$ is real-analytic,
$J(0)=\mathrm{id}$, and

$$
J(r+1)(z,x)=\bigl(I(r)(T(z)),\,x+\pi(\alpha)+\pi(r\alpha)\bigr)=J(r)\bigl(T(z),R(x)\bigr).
$$

Let $L$ be the suspension flow of $T\times R$ along $J$ on $\mathbb{T}^{l+3}$. By {prf:ref}`prop-suspension-by-a-path-of-diffeomorphisms`(1)
and (3) it preserves $\lambda_{l+3}$, and

$$
L_s(z,x,\pi(r))=\bigl(I(r+s)(I(r)^{-1}(z)),\ x+\pi(s\alpha),\ \pi(r+s)\bigr)\qquad(s,r\in\mathbb{R}).
$$ (eq-suspension-flow-before-the-time-change)

Let $\widehat p(z,\xi)=p(\xi)$ for $z\in\mathbb{T}^l$ and $\xi\in\mathbb{T}^3$. By {eq}`eq-suspension-flow-before-the-time-change` we have
$\widehat p(L_s(z,\xi))=p(\xi+\pi(s\alpha,s))$. So $\int_0^{d_t(\xi)}\widehat p(L_s(z,\xi))\,ds=t$, and by
{prf:ref}`prop-time-change-by-a-density`(1) the maps $\widehat\psi_t(z,\xi)=L_{d_t(\xi)}(z,\xi)$ form the time change of $L$ by the density
$\widehat p$. As in the proof of {prf:ref}`prop-analytic-coordinates-for-the-mixing-flow`(2) no point has to be excluded. This flow
preserves the probability measure $\widehat p\lambda_{l+3}=\lambda_l\otimes p\lambda_3$.

(1) Let $\widehat C(z,\xi)=(z,C(\xi))$. It takes $\lambda_l\otimes p\lambda_3$ to $\lambda_{l+3}$
({prf:ref}`prop-analytic-coordinates-for-the-mixing-flow`(3)). So the maps $P_t=\widehat C\circ\widehat\psi_t\circ\widehat C^{-1}$ form a
flow that preserves $\lambda_{l+3}$, and {eq}`eq-suspension-flow-before-the-time-change` gives {eq}`eq-mixing-flow-on-a-torus`. Let
$y\in\mathbb{R}^l$ and $\xi\in\mathbb{R}^3$, and let $\widetilde C^{-1}(\xi)=(x_1,x_2,r)$. Then $r=\xi_3$, because $\widetilde C$ does not
change the last coordinate. Since $\pi\circ\Phi(r,\cdot)=I(r)\circ\pi$ and $\pi\circ\Psi(r,\cdot)=I(r)^{-1}\circ\pi$, equation
{eq}`eq-mixing-flow-on-a-torus` for the point $(\pi(y),\pi(\xi))$ shows that $\pi(\widetilde P_t(y,\xi))=P_t(\pi(y),\pi(\xi))$. The maps
$\Phi$, $\Psi$, $\widetilde C$, $\widetilde C^{-1}$, and $(t,\xi)\mapsto D_t(\xi)$ are real-analytic, and so $\widetilde P_t(y,\xi)$ is
real-analytic in all variables ({prf:ref}`prop-rules-for-real-analytic-functions`(2)). By {eq}`eq-rules-for-the-lift-of-a-suspension-path`
and {eq}`eq-rules-for-the-inverse-lift-of-a-suspension-path`

$$
\Phi\bigl(r+1+d,\Psi(r+1,y)\bigr)=\Phi\bigl(r+d,\Phi(1,\Psi(1,\Psi(r,y)))\bigr)=\Phi\bigl(r+d,\Psi(r,y)\bigr)
$$

for $r,d\in\mathbb{R}$. The function $D_t$ is $\mathbb{Z}^3$-periodic, $\Phi(r,\cdot)$ and $\Psi(r,\cdot)$ commute with the translations by
the elements of $\mathbb{Z}^l$, and $\widetilde C$ commutes with those by the elements of $\mathbb{Z}^3$. So $\widetilde
P_t(\zeta+n)=\widetilde P_t(\zeta)+n$ for $n\in\mathbb{Z}^{l+3}$. In particular $P_t$ is a real-analytic map with the real-analytic inverse
$P_{-t}$, that is, an element of $\operatorname{Diff}^\omega(\mathbb{T}^{l+3},\lambda_{l+3})$. The map $(s,\zeta)\mapsto P_{st}(\zeta)$ is
smooth on $\mathbb{R}\times\mathbb{T}^{l+3}$. So $s\mapsto P_{st}$ is an isotopy in this group from the identity to $P_t$
({prf:ref}`prop-isotopies-and-isotopy-classes`(1)).

(2) Let $\sigma$ be the special flow over $T\times R$ under the constant function $1$. By
{prf:ref}`prop-suspension-on-a-torus-as-a-special-flow` the map $\kappa(z,x,s)=(J(s)(z,x),\pi(s))$, which is defined on
$\mathbb{T}^{l+2}\times[0,1)$, is a strict isomorphism from $\sigma$ to $L$. It takes the time change of $\sigma$ by the density $\widehat
p\circ\kappa$ to the time change $\widehat\psi$ of $L$ by the density $\widehat p$, because $\int_0^t\widehat
p(\kappa(\sigma_s(q)))\,ds=\int_0^t\widehat p(L_s(\kappa(q)))\,ds$ for all points $q$ and all $t$, and it takes the measure with the density
$\widehat p\circ\kappa$ to the measure with the density $\widehat p$. By {prf:ref}`prop-time-change-by-a-density`(2) the time change of
$\sigma$ is strictly isomorphic to the special flow over $T\times R$ under the function

$$
(z,x)\mapsto\int_0^1\widehat p(\kappa(z,x,s))\,ds=\int_0^1p\bigl(x+\pi(s\alpha),\pi(s)\bigr)\,ds=f(x).
$$

The map $\widehat C$ is an isomorphism from $\widehat\psi$ to $P$. This proves (2).

(3) Let $F$ be the special flow over $T\times R$ under $f$. A strict isomorphism between $P$ and $F$ becomes a factor map in the sense of
{prf:ref}`thm-factors-of-mixing-actions` if it is extended by a constant map to the complement of its domain. The same is true for its
inverse. So $P$ is mixing if and only if $F$ is, and by {prf:ref}`thm-common-mixing-roof` this holds if and only if $T\times R$ is ergodic.
In this case the action of the closed subgroup $t\mathbb{Z}$ is mixing for $t\neq0$ ({prf:ref}`thm-mixing-and-closed-subgroups`(1)), and so
is the map $P_t$ ({prf:ref}`prop-mixing-in-both-directions`(3)). The ergodic maps $P_\tau$ and $F_\tau$ are isomorphic modulo null sets. So
they are Kakutani equivalent ({prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(3)), and $F_\tau$ is Kakutani equivalent to $T\times
U$ by {prf:ref}`prop-return-map-of-the-mixing-flow`(1). Kakutani equivalence is transitive
({prf:ref}`prop-kakutani-equivalence-is-an-equivalence-relation`).

By (2), {prf:ref}`thm-entropy-of-time-maps-of-measurable-flows`, and {prf:ref}`thm-entropy-of-special-flows`, and since $\int
f\,d\lambda_2=1$, the entropy of $P_t$ is $|t|$ times the entropy of $T\times R$, which is $h_{\lambda_l}(T)+h_{\lambda_2}(R)$ by
{prf:ref}`thm-measure-entropy-of-products`. Here $h_{\lambda_2}(R)=0$, because $h_{\lambda_2}(R)$ is the entropy of the special flow over
$R$ under the constant function $1$ ({prf:ref}`thm-entropy-of-special-flows`), which is $0$ by {prf:ref}`ex-entropy-of-special-flows`(1).

(4) The maps $\widetilde C-\mathrm{id}$, $\widetilde C^{-1}-\mathrm{id}$, $D_t$, and $D_{-t}$ are real-analytic and $\mathbb{Z}^3$-periodic.
By {prf:ref}`thm-fourier-coefficients-of-real-analytic-functions`(3) there is $\rho_1>0$ such that all of them have holomorphic extensions
to the strip $S_{\rho_1}\subseteq\mathbb{C}^3$, which are $\mathbb{Z}^3$-periodic. We denote the extensions by the same letters. Let
$A_\pm(\xi)=\widetilde C^{-1}(\xi)+D_{\pm t}(\xi)(\alpha,1)$ for $\xi\in S_{\rho_1}$. The function $\operatorname{Im}A_\pm$ is continuous
and $\mathbb{Z}^3$-periodic, and it is $0$ at the points of $\mathbb{R}^3$. So there is $\rho_0\in(0,\rho_1)$ such that $A_+$ and $A_-$ take
the closed strip $\overline S_{\rho_0}$ into $S_{\rho_1}$. The number $\rho_0$ depends only on $\alpha$ and $t$, because $C$ and $d_{\pm t}$
do. Now let $\Phi$ and $\Psi$ be entire. Then the right-hand side of {eq}`eq-lift-of-the-mixing-flow-on-a-torus`, for $t$ and for $-t$, is
defined and holomorphic on a neighbourhood of the set of the $(y,\xi)\in\mathbb{C}^l\times\mathbb{C}^3$ with $\xi\in\overline S_{\rho_0}$,
and it extends the lifts of $P_t$ and of $P_{-t}=P_t^{-1}$. The difference of these extensions and of the identity map is
$\mathbb{Z}^{l+3}$-periodic on this set, because it is so on $\mathbb{R}^{l+3}$
({prf:ref}`lem-holomorphic-functions-vanishing-at-real-points`). So the periodic parts of the lifts satisfy the condition in
{prf:ref}`def-diffeomorphisms-with-lifts-to-a-strip` for every $\rho\in(0,\rho_0]$.
:::

For $l=0$ the flow $P$ consists of the maps $C\circ\psi_t\circ C^{-1}$ of $\mathbb{T}^3$. It is mixing, because $R$ is ergodic.

:::{prf:example} Mixing real-analytic flows on tori
:label: ex-mixing-flows-on-tori

For every $n\geq3$ there is a flow on $\mathbb{T}^n$ that is mixing for the Haar measure, whose time maps are real-analytic diffeomorphisms
that preserve the Haar measure and have the entropy $0$. Let $\alpha$ be interlaced along a sparse sequence. Let $l=n-3$, and choose
$\gamma\in\mathbb{R}^l$ such that the numbers $1,\alpha_1,\alpha_2,\gamma_1,\dots,\gamma_l$ are linearly independent over $\mathbb{Q}$. This
is possible: since $1,\alpha_1,\alpha_2$ are linearly independent ({prf:ref}`lem-interlaced-continued-fractions`(3)), every relation that
has to be avoided contains one of the numbers $\gamma_1,\dots,\gamma_l$, and so it holds only on a hyperplane of $\mathbb{R}^l$. There are
only countably many relations, and countably many hyperplanes do not cover $\mathbb{R}^l$, since they are null sets. The translation
$T(z)=z+\pi(\gamma)$ of $\mathbb{T}^l$ has the real-analytic suspension path $I(r)(z)=z+\pi(r\gamma)$
({prf:ref}`ex-suspension-paths-of-time-maps`(2)), which preserves $\lambda_l$. The map $T\times R$ is the translation of $\mathbb{T}^{l+2}$
by $\pi(\gamma,\alpha)$. It is ergodic by {prf:ref}`thm-ergodic-affine-maps-of-tori`, applied to the identity matrix. The entropy of $T$ is
$0$. This is clear for $l=0$. For $l\geq1$ it is the entropy of the special flow over $T$ under the constant function $1$
({prf:ref}`thm-entropy-of-special-flows`), which is $0$ by {prf:ref}`ex-entropy-of-special-flows`(1). So the flow $P$ of
{prf:ref}`prop-mixing-time-changes-of-suspension-flows` has the claimed properties.
:::

(sec-mixing-diffeomorphisms-of-trees)=
## Mixing diffeomorphisms that are given by trees

By {prf:ref}`thm-analytic-interpolation-of-circular-systems` and {prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches` one can
assign to every tree $\mathcal{T}$ on $\mathbb{N}$ of unbounded height a real-analytic diffeomorphism $T_{\mathcal{T}}$ of $\mathbb{T}^2$
and a suspension path of it, such that $T_{\mathcal{T}}$ is isomorphic to its inverse if and only if the tree has an infinite branch. The
next corollary passes from them to mixing diffeomorphisms of $\mathbb{T}^5$ with the same property. The interlaced pair and the map $U$ are
fixed before the construction of the $T_{\mathcal{T}}$, and they are the same for all trees.

:::{prf:corollary} Mixing real-analytic diffeomorphisms of the five-dimensional torus
:label: cor-analytic-mixing-diffeomorphisms-of-a-tree

Let $\alpha$ be interlaced along a sparse sequence, with the translation $R$ and the roof function $f$, let $0<\tau\leq\frac{49}{50}$, and
let $(Z,\zeta)$, $U$, and $\beta$ be the decoration of {prf:ref}`prop-return-map-of-the-mixing-flow` for $\alpha$ and $\tau$. In
{prf:ref}`thm-analytic-interpolation-of-circular-systems` let this decoration be one of the given decorations, and fix the other data and an
assignment as in that theorem. For $\mathcal{T}\in\mathrm{Tr}_\infty$ let $T_{\mathcal{T}}$ and $f^{\mathcal{T}}_r$ be the diffeomorphisms
of $\mathbb{T}^2$ in that theorem. Let $P^{\mathcal{T},+}$ be the flow $P$ on $\mathbb{T}^5$ of
{prf:ref}`prop-mixing-time-changes-of-suspension-flows` for $l=2$, the diffeomorphism $T_{\mathcal{T}}$, and the path $r\mapsto
f^{\mathcal{T}}_r$, and let $P^{\mathcal{T},-}$ be the one for $T_{\mathcal{T}}^{-1}$ and the path $r\mapsto f^{\mathcal{T}}_{-r}$. Then the
following holds.

1. The diffeomorphisms $P^{\mathcal{T},+}_\tau$ and $P^{\mathcal{T},-}_\tau$ belong to $\operatorname{Diff}^\omega(\mathbb{T}^5,\lambda_5)$.
   They are isotopic to the identity in this group, they are mixing for $\lambda_5$, and their entropy is $0$.
1. The map $P^{\mathcal{T},+}_\tau$ is Kakutani equivalent to $T_{\mathcal{T}}\times U$, and $P^{\mathcal{T},-}_\tau$ is Kakutani equivalent
   to $T_{\mathcal{T}}^{-1}\times U$. The map $P^{\mathcal{T},-}_\tau$ is isomorphic modulo null sets to the inverse of
   $P^{\mathcal{T},+}_\tau$.
1. The following are equivalent: (a) the tree $\mathcal{T}$ has an infinite branch; (b) $P^{\mathcal{T},+}_\tau$ and
   $P^{\mathcal{T},-}_\tau$ are isomorphic modulo null sets; (c) $P^{\mathcal{T},+}_\tau$ and $P^{\mathcal{T},-}_\tau$ are Kakutani
   equivalent; (d) $P^{\mathcal{T},+}_\tau$ is isomorphic modulo null sets to its inverse; (e) $P^{\mathcal{T},+}_\tau$ is Kakutani
   equivalent to its inverse.
1. There is a number $\rho_0>0$, which depends only on $\alpha$ and $\tau$, such that for $0<\rho\leq\rho_0$ all the diffeomorphisms
   $P^{\mathcal{T},\pm}_\tau$ belong to $\mathcal{A}_\rho(\mathbb{T}^5)$, and the maps $\mathcal{T}\mapsto P^{\mathcal{T},+}_\tau$ and
   $\mathcal{T}\mapsto P^{\mathcal{T},-}_\tau$ from $\mathrm{Tr}_\infty$ to $\mathcal{A}_\rho(\mathbb{T}^5)$ are continuous. So these maps
   are also continuous as maps into $\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda_5)$.
:::

:::{prf:proof}
The decoration of $U$ can be used in the theorem, because all powers of $U$ are ergodic, and it is admissible
({prf:ref}`prop-return-map-of-the-mixing-flow`(2) and (3)). Let $T=T_{\mathcal{T}}$. By
{prf:ref}`thm-analytic-interpolation-of-circular-systems`(2) and {prf:ref}`prop-reversal-of-a-suspension-path`(1) the two paths are
real-analytic suspension paths of $T$ and of $T^{-1}$ that preserve $\lambda_2$. So the flows $P^{\mathcal{T},\pm}$ are defined. Let $F^+$
and $F^-$ be the special flows over $T\times R$ and over $T^{-1}\times R$ under $f$. They are strictly isomorphic to $P^{\mathcal{T},+}$ and
$P^{\mathcal{T},-}$ ({prf:ref}`prop-mixing-time-changes-of-suspension-flows`(2)).

(1) By {prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`(3) the maps $T\times U$ and $T^{-1}\times U$ are ergodic. The
projection $(z,(x,s))\mapsto(z,x)$ takes them to $T\times R$ and $T^{-1}\times R$, and it takes $\lambda_2\otimes\zeta$ to
$\lambda_2\otimes\lambda_2$. So $T\times R$ and $T^{-1}\times R$ are ergodic ({prf:ref}`prop-factors-of-ergodic-actions`(1)). Hence the
flows $P^{\mathcal{T},\pm}$ and their time maps for the time $\tau$ are mixing ({prf:ref}`prop-mixing-time-changes-of-suspension-flows`(3)).
We have $h(T)=0$ ({prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`(1)), hence $h(T^{-1})=0$
({prf:ref}`thm-measure-entropy-of-the-inverse`), and so the time maps have the entropy $0$. The other claims are in
{prf:ref}`prop-mixing-time-changes-of-suspension-flows`(1).

(2) The first two claims are in {prf:ref}`prop-mixing-time-changes-of-suspension-flows`(3). The map $\iota(x)=-x$ of $\mathbb{T}^2$
preserves $\lambda_2$, and $\iota\circ R=R^{-1}\circ\iota$ and $f\circ\iota=f$ ({prf:ref}`lem-interlaced-continued-fractions`(4)). So by
{prf:ref}`prop-reversal-of-special-flows-with-an-even-roof` the flow $F^-$ is strictly isomorphic to the reversed flow of $F^+$. For the
time $\tau$ this says that $F^-_\tau$ is isomorphic to $F^+_{-\tau}=(F^+_\tau)^{-1}$. By the strict isomorphisms above and
{prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(1) the last claim follows.

(3) Suppose that $\mathcal{T}$ has an infinite branch. By {prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`(2) there is an
isomorphism modulo null sets from $T$ to $T^{-1}$. Its product with the identity map of $\mathbb{T}^2$ is one from $T\times R$ to
$T^{-1}\times R$, and the function $(z,x)\mapsto f(x)$ is not changed by it. So $F^+$ and $F^-$ are strictly isomorphic
({prf:ref}`prop-suspensions-of-isomorphic-automorphisms`), and (b) follows. If (b) holds, then (c) holds, because the two maps are ergodic
({prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(3)). If (c) holds, then $T\times U$ and $T^{-1}\times U$ are Kakutani equivalent by
(2) and {prf:ref}`prop-kakutani-equivalence-is-an-equivalence-relation`, and so $\mathcal{T}$ has an infinite branch by
{prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`(3). By (2) the conditions (d) and (e) are equivalent to (b) and (c), because
isomorphic ergodic maps are Kakutani equivalent, and both relations are symmetric and transitive
({prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation` and
{prf:ref}`prop-kakutani-equivalence-is-an-equivalence-relation`).

(4) Let $(\Phi^{\mathcal{T}},\Psi^{\mathcal{T}})$ be the entire families of lifts of
{prf:ref}`thm-analytic-interpolation-of-circular-systems`. By {prf:ref}`prop-entire-suspension-paths`(1) their restrictions are the lifts
and the inverse lifts of the paths $r\mapsto f^{\mathcal{T}}_r$. For the paths $r\mapsto f^{\mathcal{T}}_{-r}$ the lifts are the
restrictions of $(t,z)\mapsto\Phi^{\mathcal{T}}(-t,z)$ and $(t,z)\mapsto\Psi^{\mathcal{T}}(-t,z)$, which are entire families of lifts, too.
Let $\rho_0$ be the number of {prf:ref}`prop-mixing-time-changes-of-suspension-flows`(4) for $\alpha$ and $t=\tau$, let $0<\rho\leq\rho_0$,
and let $K$ be the set of the $(y,\xi)\in\mathbb{C}^2\times\mathbb{C}^3$ whose coordinates have real parts in $[0,1]$ and imaginary parts of
absolute value at most $\rho$. The first claim of (4) holds by that proposition. By {eq}`eq-lift-of-the-mixing-flow-on-a-torus` the first
component of the extended lift of $P^{\mathcal{T},+}_{\pm\tau}$ is

$$
\Phi^{\mathcal{T}}\bigl(\xi_3+D_{\pm\tau}(\xi),\Psi^{\mathcal{T}}(\xi_3,y)\bigr),
$$

and the second one does not depend on $\mathcal{T}$. Let $\mathcal{T}_n\to\mathcal{T}$ in $\mathrm{Tr}_\infty$. On $K$ the numbers $\xi_3$
and $\xi_3+D_{\pm\tau}(\xi)$ and the points $y$ and $\Psi^{\mathcal{T}}(\xi_3,y)$ are bounded. By
{prf:ref}`thm-analytic-interpolation-of-circular-systems`(5) the maps $\Phi^{\mathcal{T}_n}$ and $\Psi^{\mathcal{T}_n}$ converge to
$\Phi^{\mathcal{T}}$ and $\Psi^{\mathcal{T}}$ uniformly on bounded sets, and $\Phi^{\mathcal{T}}$ is uniformly continuous on bounded sets.
So the extended lifts of $P^{\mathcal{T}_n,+}_{\pm\tau}$ converge to those of $P^{\mathcal{T},+}_{\pm\tau}$ uniformly on $K$. The
differences of these extended lifts are $\mathbb{Z}^5$-periodic. So they converge to $0$ uniformly on the closed strip of the width $\rho$,
and $P^{\mathcal{T}_n,+}_\tau\to P^{\mathcal{T},+}_\tau$ in the metric of $\mathcal{A}_\rho(\mathbb{T}^5)$ in
{prf:ref}`def-diffeomorphisms-with-lifts-to-a-strip`. The argument for $P^{\mathcal{T},-}_\tau$ is the same. The space $\mathrm{Tr}_\infty$
is metrizable, and so the two maps are continuous. The inclusion of $\mathcal{A}_\rho(\mathbb{T}^5)$ in
$\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda_5)$ is continuous ({prf:ref}`prop-diffeomorphisms-with-lifts-to-a-strip`(2)).
:::

So there are mixing real-analytic diffeomorphisms of the five-dimensional torus with entropy zero that are isomorphic to their inverses, and
there are others that are not even Kakutani equivalent to their inverses. For the first ones take the tree of all finite sequences of
natural numbers, and for the second ones the tree of all strictly decreasing finite sequences, which has unbounded height and no infinite
branch.

% history

Fayad's article begins with the question of mixing for flows on the two-dimensional torus. According to its introduction (pp. 439–440 of
{cite}`Fayad2002`), Kolmogorov showed that a special flow over a rotation of the circle, under a real-analytic function, can be transformed
into a linear flow for almost all rotation numbers, Shklover gave examples in 1967 that have a continuous spectrum but are not mixing, and
Kochergin proved in 1972 that a flow of class $C^1$ on the two-dimensional torus that preserves a measure and has no periodic orbits is
never mixing. In 1975 Kochergin gave smooth mixing flows with fixed points on this torus. According to the same introduction, the stretching
of the Birkhoff sums of the roof function, which causes the mixing, occurs in the article of Shklover and in that of Kochergin of 1975.

Fayad proved in 2002 that the situation is different in dimension three {cite:p}`Fayad2002`. He took pairs of numbers whose denominators
alternate and grow exponentially, which Yoccoz had used for a real-analytic function whose Birkhoff sums tend to infinity in modulus almost
everywhere, and the function $1+\operatorname{Re}\sum_{k\geq2}e^{-k}(e^{2\pi ikx}+e^{2\pi iky})$ as the roof, and showed that the special
flow is mixing (Theorem 1, p. 441 of {cite}`Fayad2002`). As a consequence there are mixing time changes of linear flows on the
three-dimensional torus with a real-analytic density (Corollary 1, p. 441, and Proposition 6, p. 458 of {cite}`Fayad2002`). For the
translation in the base combined with another map he proved mixing if the product is uniquely ergodic, which gives mixing flows on tori of
higher dimension (Theorem 3 and Corollary 3, p. 462 of {cite}`Fayad2002`). His proof follows small intervals of the base, whose images under
the flow are stretched in the direction of the flow.

Gerber and Kunde used these flows in 2025, in a preprint that has not been refereed {cite:p}`GerberKunde2025Mixing`, to show that the
relation of isomorphism between mixing diffeomorphisms of the five-dimensional torus with entropy zero is not Borel, and neither is that of
Kakutani equivalence. They showed that in the theorem on products ergodicity can take the place of unique ergodicity, and they credit this
observation to Kanigowski (Proposition 12 of {cite}`GerberKunde2025Mixing`). They identified the map that a time map induces on a strip as
the product of the first factor with a skew product over the translation whose powers are all uniquely ergodic (proof of Theorem 20 of
{cite}`GerberKunde2025Mixing`). Their diffeomorphisms are smooth. The invariant measure is transformed to the Haar measure by a theorem of
Moser (Proposition 19 of {cite}`GerberKunde2025Mixing`).

Lupini (Section 7 of {cite}`LupiniFiveTorus2026`) introduced the sparse roof function of this page, for denominators that grow faster, and
the proof of mixing by displacements of the base points, which compares the flow at two times and uses only the ergodicity of the base. He
also gave the generator of eight sets for the return map and the triangular real-analytic coordinates, so that the diffeomorphisms of the
five-dimensional torus become real-analytic, and the remark that the flow for the inverse of the first factor is isomorphic to the reversed
flow. That work is a preprint and has not been refereed. There the time is $\tau=\frac14$ and the first factor is a diffeomorphism of the
two-dimensional torus. The statements of this page for other times and for a first factor on a torus of any dimension follow by the same
arguments.
