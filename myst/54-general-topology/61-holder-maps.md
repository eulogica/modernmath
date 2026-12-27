(sec-holder-maps)=
# Hölder maps

A map between pseudometric spaces is Hölder with exponent $r$ if the distance of the images of two points is at most a constant multiple of the $r$-th power of their distance ({prf:ref}`def-holder-map`). For $r=1$ these are the Lipschitz maps.
Hölder maps are uniformly continuous, and compositions of Hölder maps are Hölder maps ({prf:ref}`prop-holder-maps`). The least constant is the Hölder seminorm of the map ({prf:ref}`def-holder-seminorm`). If $r\le1$, the $r$-th power of
a metric is a metric with the same topology, and the maps that are Hölder with exponent $r$ are the Lipschitz maps for this metric ({prf:ref}`prop-snowflake`).

:::{prf:definition} Hölder map
:label: def-holder-map

Let $X$ and $Y$ be pseudometric spaces, $f\colon X\to Y$ a map, $r>0$, and $C\ge0$. The map $f$ is *$r$-Hölder with constant $C$* if
$$
d(f(x),f(x'))\le C\,d(x,x')^r\qquad\text{for all }x,x'\in X.
$$
It is *$r$-Hölder* if it is $r$-Hölder with some constant, and $r$ is called its *exponent*. It is $r$-Hölder on a set $A\subseteq X$ if its restriction to $A$ is $r$-Hölder.
:::

:::{prf:proposition} Hölder maps
:label: prop-holder-maps

Let $X$, $Y$, and $Z$ be pseudometric spaces, and let $f\colon X\to Y$ be $r$-Hölder with constant $C$.

1. The map $f$ is uniformly continuous, and so it is continuous.
1. If $A\subseteq X$ is bounded, then $f(A)$ is bounded and $\operatorname{diam}f(A)\le C(\operatorname{diam}A)^r$.
1. If $g\colon Y\to Z$ is $s$-Hölder with constant $D$, then $g\circ f$ is $rs$-Hölder with constant $DC^s$.
1. A map is $1$-Hölder with constant $C$ if and only if it is $C$-Lipschitz.
1. Let $Y$ be a normed space, $g\colon X\to Y$ an $r$-Hölder map with constant $C'$, and $a$ a scalar. Then $f+g$ is $r$-Hölder with constant $C+C'$, and $af$ is $r$-Hölder with constant $|a|C$.

:::

:::{prf:proof}
(1) Let $\varepsilon>0$, and let $\delta=\bigl(\frac{\varepsilon}{C+1}\bigr)^{1/r}$. If $d(x,x')<\delta$, then $d(f(x),f(x'))\le C\delta^r<\varepsilon$.

(2) For $x,x'\in A$ we have $d(f(x),f(x'))\le C\,d(x,x')^r\le C(\operatorname{diam}A)^r$.

(3) We have $d(g(f(x)),g(f(x')))\le D\,d(f(x),f(x'))^s\le D(C\,d(x,x')^r)^s=DC^s\,d(x,x')^{rs}$.

(4) This is the definition. (5) We have $\|(f+g)(x)-(f+g)(x')\|\le\|f(x)-f(x')\|+\|g(x)-g(x')\|$ and $\|af(x)-af(x')\|=|a|\,\|f(x)-f(x')\|$.
:::

:::{prf:proposition} Exponents of Hölder maps
:label: prop-holder-exponents

Let $X$ and $Y$ be pseudometric spaces, $f\colon X\to Y$ a map, and $r,s>0$.

1. If $f$ is $r$-Hölder with constant $C$ and $s$-Hölder with constant $D$, and $t=\lambda r+(1-\lambda)s$ with $0\le\lambda\le1$, then $f$ is $t$-Hölder with constant $C^\lambda D^{1-\lambda}$. In particular, for every $C$, the set of the exponents
   $r$ such that $f$ is $r$-Hölder with constant $C$ is an interval, and so is the set of the exponents $r$ such that $f$ is $r$-Hölder.
1. If $f$ is $r$-Hölder with constant $C$, $s\le r$, and $d(x,x')\le D$ for all $x,x'\in X$, then $f$ is $s$-Hölder with constant $CD^{r-s}$. So, on a bounded space, an $r$-Hölder map is $s$-Hölder for every $s\in(0,r]$.

:::

:::{prf:proof}
(1) The number $d(f(x),f(x'))$ is at most $C\,d(x,x')^r$ and at most $D\,d(x,x')^s$, so it is at most $(C\,d(x,x')^r)^\lambda(D\,d(x,x')^s)^{1-\lambda}=C^\lambda D^{1-\lambda}d(x,x')^t$. For $C=D$ the constant is $C$.

(2) If $d(x,x')=0$, then $d(f(x),f(x'))=0$. Otherwise $d(x,x')^r=d(x,x')^{r-s}d(x,x')^s\le D^{r-s}d(x,x')^s$.
:::

:::{prf:definition} Hölder seminorm
:label: def-holder-seminorm

Let $X$ and $Y$ be metric spaces, $r>0$, and $f\colon X\to Y$ an $r$-Hölder map. The *Hölder seminorm* $[f]_r$ of $f$ is the infimum of the numbers $C\ge0$ such that $f$ is $r$-Hölder with constant $C$.
:::

:::{prf:proposition} Properties of the Hölder seminorm
:label: prop-holder-seminorm

Let $X$ and $Y$ be metric spaces, $r>0$, and $f\colon X\to Y$ an $r$-Hölder map.

1. The map $f$ is $r$-Hölder with constant $[f]_r$. So $[f]_r$ is the least constant with which $f$ is $r$-Hölder.
1. We have $[f]_r=0$ if and only if $f$ is constant.
1. If $Y$ is a normed space, the $r$-Hölder maps $X\to Y$ form a vector space, and $f\mapsto[f]_r$ is a seminorm on it: $[f+g]_r\le[f]_r+[g]_r$ and $[af]_r=|a|\,[f]_r$ for all $r$-Hölder maps $f,g\colon X\to Y$ and all scalars $a$.

:::

:::{prf:proof}
(1) For $x,x'\in X$ we have $d(f(x),f(x'))\le C\,d(x,x')^r$ for all $C>[f]_r$, and so also for $C=[f]_r$.

(2) By (1), if $[f]_r=0$, then $d(f(x),f(x'))=0$ for all $x,x'\in X$, and $f$ is constant, because $Y$ is a metric space. A constant map is $r$-Hölder with constant $0$.

(3) By (1) and {prf:ref}`prop-holder-maps`(5) the map $f+g$ is $r$-Hölder with constant $[f]_r+[g]_r$, and $af$ is $r$-Hölder with constant $|a|\,[f]_r$. This proves the first claim, the first inequality, and $[af]_r\le|a|\,[f]_r$. If $a\ne0$, then also
$[f]_r=[a^{-1}(af)]_r\le|a|^{-1}[af]_r$. If $a=0$, both sides of the last equality are $0$.
:::

If $X$ has at least two points, $[f]_r$ is the supremum of the quotients $d(f(x),f(x'))/d(x,x')^r$ over all $x,x'\in X$ with $x\ne x'$. For $r=1$ it is the least Lipschitz constant of $f$.

:::{prf:definition} Snowflake metric
:label: def-snowflake

Let $X$ be a pseudometric space with the pseudometric $d$, and let $0<r\le1$. The *snowflake* of $X$ with exponent $r$ is the set $X$ with the pseudometric $d^r$, where $d^r(x,y)=d(x,y)^r$.
:::

:::{prf:proposition} Snowflakes
:label: prop-snowflake

Let $X$ be a pseudometric space with the pseudometric $d$, let $0<r\le1$, and let $X_r$ be the snowflake of $X$ with exponent $r$.

1. The map $d^r$ is a pseudometric, and it is a metric if $d$ is a metric.
1. The identity map $X\to X_r$ is $r$-Hölder with constant $1$, and the identity map $X_r\to X$ is $\frac1r$-Hölder with constant $1$. So both are uniformly continuous, and $d$ and $d^r$ define the same topology.
1. For $x\in X$ and $\rho\ge0$ the open and the closed ball of $X$ with centre $x$ and radius $\rho$ are the open and the closed ball of $X_r$ with centre $x$ and radius $\rho^r$. The spaces $X$ and $X_r$ have the same bounded sets, and the diameter of a
   bounded set $A$ in $X_r$ is $(\operatorname{diam}A)^r$.

:::

:::{prf:proof}
(1) Let $a,b\ge0$ be real numbers with $a+b>0$. As $0<r\le1$, we have $\frac{a}{a+b}\le\bigl(\frac{a}{a+b}\bigr)^r$ and $\frac{b}{a+b}\le\bigl(\frac{b}{a+b}\bigr)^r$, and the sum of these inequalities is $(a+b)^r\le a^r+b^r$. So
$d(x,z)^r\le(d(x,y)+d(y,z))^r\le d(x,y)^r+d(y,z)^r$. The other properties are clear, and $d(x,y)^r=0$ if and only if $d(x,y)=0$.

(2) We have $d^r(x,y)=d(x,y)^r$ and $d(x,y)=d^r(x,y)^{1/r}$. By {prf:ref}`prop-holder-maps` the two maps are uniformly continuous, so the identity is a homeomorphism.

(3) The map $t\mapsto t^r$ is a strictly increasing bijection of $[0,\infty)$. So $d(x,y)<\rho$ if and only if $d(x,y)^r<\rho^r$, and in the same way for $\le$, and the supremum of the numbers $d(x,y)^r$ with $x,y\in A$ is the $r$-th power of the supremum of the
numbers $d(x,y)$.
:::

A map $f$ from $X$ to a pseudometric space is $r$-Hölder with constant $C$ if and only if it is
a $C$-Lipschitz map on $X_r$, because both conditions say that $d(f(x),f(y))\le C\,d(x,y)^r$ for
all $x,y\in X$. So results on Lipschitz maps can be applied to Hölder maps with an exponent
$r\le1$. For example, by {prf:ref}`thm-lipschitz-extension`, a real-valued function that is
$r$-Hölder with constant $C$ on a nonempty subset of $X$ extends to a function on $X$ that is
$r$-Hölder with constant $C$.

:::{prf:example}
:label: ex-holder-maps

1. For $0<r\le1$ the function $x\mapsto x^r$ on $[0,\infty)$ is $r$-Hölder with constant $1$. It is not $s$-Hölder for any $s\ne r$. On $[0,1]$ it is $s$-Hölder if and only if $s\le r$. In particular $x\mapsto\sqrt x$ is $\frac12$-Hölder on $[0,1]$, but it is not
   Lipschitz.
1. Let $J\subseteq\mathbb{R}$ be an interval and $r>1$. Every $r$-Hölder map $f$ from $J$ to a metric space $Y$ is constant. On the set $\mathbb{Z}$ every
   Lipschitz map is $r$-Hölder for every $r\ge1$.
1. On $\mathbb{R}$ with the metric $|x-y|^r$, where $0<r<1$, every Lipschitz map from an interval of the usual metric space $\mathbb{R}$ is constant.

:::

:::{prf:proof}
(1) By the inequality $(a+b)^r\le a^r+b^r$ in the proof of {prf:ref}`prop-snowflake` we have $y^r-x^r\le(y-x)^r$ for $0\le x\le y$. If the function is $s$-Hölder with constant $C$, then $x^r\le Cx^s$ for all $x>0$ in the interval. For $x\to0$ this gives
$s\le r$, and on $[0,\infty)$ we get $s\ge r$ for $x\to\infty$. On $[0,1]$ it is $s$-Hölder for all $s\in(0,r]$ by {prf:ref}`prop-holder-exponents`.

(2) Let $f$ be $r$-Hölder with constant $C$, let $a,b\in J$ with $a<b$, and let $n\ge1$. The points $x_i=a+\frac in(b-a)$ with $0\le i\le n$ satisfy $d(f(a),f(b))\le\sum_{i=1}^nd(f(x_{i-1}),f(x_i))\le nC\bigl(\frac{b-a}n\bigr)^r=C(b-a)^rn^{1-r}$, and this converges to $0$ for
$n\to\infty$. For integers $x\ne y$ we have $|x-y|\ge1$, so $K|x-y|\le K|x-y|^r$.

(3) A $K$-Lipschitz map $f$ from an interval to $\mathbb{R}$ with the metric $|x-y|^r$ satisfies $|f(x)-f(y)|\le K^{1/r}|x-y|^{1/r}$, so it is $\frac1r$-Hölder for the usual metric, and it is constant by (2).
:::

% history

Hölder maps are named after a condition in Hölder's dissertation of 1882 on potential theory
{cite:p}`Hoelder1882`. There it is a condition on the density of a volume, which ensures that
the potential of the volume has second derivatives. For the exponent $1$ it is the condition
that Lipschitz had used in 1868 for differential equations ([](#sec-lipschitz-maps)).

That an $r$-Hölder map with $r\le1$ is a Lipschitz map for the $r$-th power of the metric
({prf:ref}`prop-snowflake`) makes the theory of Lipschitz maps available for Hölder maps. Kalton
studied the spaces of Lipschitz and of Hölder functions in this way in 2004, and mentions the
name snowflaking for the change of the metric (pp. 172 and 180 of {cite}`Kalton2004`). The
extension of real Hölder functions from a subset of a metric space is due to McShane, in 1934
(Corollary 1 to Theorem 2 of {cite}`McShane1934`). It is contained in a lemma in the book of
Benyamini and Lindenstrauss (Lemma 1.1(ii) of {cite}`BenyaminiLindenstrauss2000`), from which
the definition is also taken (Chapter 1, Section 1, p. 11 of
{cite}`BenyaminiLindenstrauss2000`). The statements on exponents and on the Hölder seminorm are
arranged as in Mathlib.

% formalisation-note

The statements are formalised in Mathlib, in files of the folder `Topology/MetricSpace`. Hölder maps are treated in `Holder.lean`, by Yury Kudryashov, the Hölder seminorm in `HolderNorm.lean`, by Kexing Ying, and snowflakes in
`Snowflaking.lean`, by Yury Kudryashov.
