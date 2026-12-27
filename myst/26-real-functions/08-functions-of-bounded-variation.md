(sec-functions-of-bounded-variation)=
# Functions of bounded variation

The variation of a function of a real variable is the total distance that its value covers when the variable runs through an interval. It
is finite for monotone bounded functions and for Lipschitz functions on bounded intervals, and it can be infinite for continuous
functions. A real function of bounded variation is the difference of two nondecreasing functions. For this reason functions of bounded
variation have one-sided limits, and they correspond to signed measures on the line in the same way as nondecreasing functions correspond
to measures.

This page contains, as its main results, the Jordan decomposition into two nondecreasing functions
({prf:ref}`thm-jordan-decomposition-of-functions`), the existence of one-sided limits
({prf:ref}`thm-limits-of-functions-of-bounded-variation`), the vector measure of a function of bounded variation with values in a
Banach space ({prf:ref}`thm-measure-of-a-function-of-bounded-variation` and {prf:ref}`thm-vector-measures-on-the-line`), the theorem that
the absolutely continuous functions are the indefinite integrals ({prf:ref}`thm-absolutely-continuous-functions-and-measures`), and
integration by parts ({prf:ref}`thm-integration-by-parts-bounded-variation`).

It also contains the definition of the variation ({prf:ref}`def-variation-of-a-function`) and its rules
({prf:ref}`prop-rules-for-the-variation-of-functions` and {prf:ref}`prop-products-of-functions-of-bounded-variation`); the definition
of absolutely continuous functions and their rules ({prf:ref}`def-absolutely-continuous-function` and
{prf:ref}`prop-rules-for-absolutely-continuous-functions`); and examples ({prf:ref}`ex-functions-of-bounded-variation`).

**Conventions.** $T$ is a linearly ordered set, and $E$ is a metric space with the metric $d$. In most applications $T$ is an
interval of $\mathbb{R}$ and $E$ is $\mathbb{R}$, $\mathbb{C}$, or a Banach space. For $a\leq b$ in $T$ let
$[a,b]=\{t\in T:a\leq t\leq b\}$. A function $f\colon T\to\mathbb{R}$ is *nondecreasing on* a set $S\subseteq T$ if $f(s)\leq f(t)$
for all $s\leq t$ in $S$. In $[0,\infty]$ we let $0\cdot\infty=0$. Banach spaces are real or complex, $\lambda$ is Lebesgue measure on the
Borel sets of $\mathbb{R}$, and for a function $f$ on an interval the one-sided limits $f(t-)$ and $f(t+)$ are those of
{prf:ref}`def-one-sided-limits`; in particular $f(t-)=f(t)$ if $t$ is the left endpoint of the interval, and $f(t+)=f(t)$ if $t$ is
the right endpoint. Vector measures, their variation $|m|$, and integrals with respect to them are those of
[](#sec-vector-measures) and [](#sec-integrals-for-vector-measures).

(sec-fbv-variation)=
## Variation

:::{prf:definition} Variation of a function
:label: def-variation-of-a-function

Let $f\colon T\to E$ be a function on a linearly ordered set $T$ with values in a metric space $(E,d)$, and let $S\subseteq T$.

1. The *variation* of $f$ on $S$ is

   $$
   V(f;S)=\sup\Bigl\{\sum_{i=1}^nd(f(t_{i-1}),f(t_i)):n\geq0,\ t_0,\dots,t_n\in S,\ t_0\leq t_1\leq\dots\leq t_n\Bigr\}\in[0,\infty],
   $$

   with $V(f;\emptyset)=0$.
1. The function $f$ is *of bounded variation on* $S$ if $V(f;S)<\infty$, and *locally of bounded variation on* $S$ if
   $V(f;S\cap[a,b])<\infty$ for all $a\leq b$ in $S$. For $S=T$ the set $S$ is not mentioned.
1. Let $f$ be locally of bounded variation on $S$, and let $a\in S$. The *variation function* of $f$ on $S$ with base point $a$ is
   the function $v\colon S\to\mathbb{R}$ with $v(t)=V(f;S\cap[a,t])$ for $t\geq a$ and $v(t)=-V(f;S\cap[t,a])$ for $t\leq a$.
:::

If a point is inserted into the sequence $t_0\leq\dots\leq t_n$, then the sum does not decrease, by the triangle inequality. Therefore it
is enough to consider sequences that contain a given finite subset of $S$.

:::{prf:proposition} Rules for the variation of functions
:label: prop-rules-for-the-variation-of-functions

Let $f\colon T\to E$ be a function on a linearly ordered set $T$ with values in a metric space $(E,d)$, and let $S\subseteq T$.

1. $V(f;S')\leq V(f;S)$ for $S'\subseteq S$, and $V(f;S)$ is the supremum of the numbers $V(f;S\cap[a,b])$ for $a\leq b$ in $S$ if $S$
   is not empty. For $s,t\in S$ we have $d(f(s),f(t))\leq V(f;S)$, and $V(f;S)=0$ if and only if $f$ is constant on $S$.
1. If $c\in S$, then $V(f;S)=V(f;\{t\in S:t\leq c\})+V(f;\{t\in S:t\geq c\})$. If $v$ is a variation function of $f$ on $S$, then
   $v(t)-v(s)=V(f;S\cap[s,t])$ for $s\leq t$ in $S$, and so $v$ is nondecreasing.
1. Let $T'$ be a linearly ordered set, let $S'\subseteq T'$, and let $\varphi\colon T'\to T$ be a map that preserves the order $\leq$
   on $S'$ or reverses it on $S'$. Then $V(f\circ\varphi;S')=V(f;\varphi(S'))$.
1. Let $g\colon E\to E'$ be a map to a metric space $(E',d')$, and let $C\geq0$ be a number with $d'(g(x),g(y))\leq C\,d(x,y)$ for all
   $x,y\in f(S)$. Then $V(g\circ f;S)\leq C\,V(f;S)$.
1. If $(f_k)$ is a sequence of functions $T\to E$ with $f_k(t)\to f(t)$ for every $t\in S$, then $V(f;S)\leq\liminf_kV(f_k;S)$.
1. Let $E=\mathbb{R}$, and let $f$ be nondecreasing on $S$. Then $V(f;S\cap[a,b])=f(b)-f(a)$ for $a\leq b$ in $S$. So $f$ is locally of
   bounded variation on $S$, and it is of bounded variation on $S$ if it is also bounded on $S$.
:::

:::{prf:proof}
(1) The first claim is clear. A sum with $t_0\leq\dots\leq t_n$ in $S$ is at most $V(f;S\cap[t_0,t_n])$, and this gives the second claim.
The sequence $s,t$ or $t,s$ gives $d(f(s),f(t))\leq V(f;S)$, and the last claim follows.

(2) If $t_0\leq\dots\leq t_n$ are points of $S$ with $t_n\leq c$, and $s_0\leq\dots\leq s_m$ are points of $S$ with $s_0\geq c$, then the
two sequences together are a sequence in $S$. This proves $\geq$. For the other inequality let $t_0\leq\dots\leq t_n$ be in $S$. We may
assume that $c$ is one of these points, and then the sum is the sum of a part with points $\leq c$ and of a part with points $\geq c$. The
formula for $v$ follows if we apply this to the sets $S\cap[a,t]$, $S\cap[s,t]$, and $S\cap[s,a]$, according to the position of the base
point $a$.

(3) If we reverse the order of $T'$, then the sums, and so the variation, do not change. So let $\varphi$ preserve the order on $S'$. A
sequence $t_0\leq\dots\leq t_n$ in $S'$ has the image $\varphi(t_0)\leq\dots\leq\varphi(t_n)$ in $\varphi(S')$, and this proves $\leq$.
Let $u_0\leq\dots\leq u_n$ be in $\varphi(S')$. We choose $t_i\in S'$ with $\varphi(t_i)=u_i$, with the same choice for equal points. If
$u_{i-1}<u_i$, then $t_{i-1}<t_i$, since $t_i\leq t_{i-1}$ would give $u_i\leq u_{i-1}$. So $t_0\leq\dots\leq t_n$, and this proves
$\geq$.

(4) This holds for each sum.

(5) For $t_0\leq\dots\leq t_n$ in $S$ we have

$$
\sum_{i=1}^nd(f(t_{i-1}),f(t_i))=\lim_k\sum_{i=1}^nd(f_k(t_{i-1}),f_k(t_i))\leq\liminf_kV(f_k;S).
$$

(6) The sum for $t_0\leq\dots\leq t_n$ in $S\cap[a,b]$ is $f(t_n)-f(t_0)\leq f(b)-f(a)$, and there is equality for the sequence $a,b$. If
$|f|\leq C$ on $S$, then $V(f;S)\leq2C$ by (1).
:::

:::{prf:proposition} Sums and products of functions of bounded variation
:label: prop-products-of-functions-of-bounded-variation

Let $T$ be a linearly ordered set, let $S\subseteq T$, and let $E_1$, $E_2$, and $F$ be normed spaces.

1. If $f,h\colon T\to E_1$ are functions and $c$ is a scalar, then $V(f+h;S)\leq V(f;S)+V(h;S)$ and $V(cf;S)=|c|\,V(f;S)$.
1. Let $B\colon E_1\times E_2\to F$ be a bilinear map with $\|B(x,y)\|\leq\|B\|\|x\|\|y\|$ for all $x$ and $y$, where $\|B\|$ is a real
   number. Let $f\colon T\to E_1$ and $g\colon T\to E_2$ be functions with $\|f(t)\|\leq C$ and $\|g(t)\|\leq D$ for every $t\in S$. Then
   the function $B(f,g)\colon t\mapsto B(f(t),g(t))$ satisfies

   $$
   V(B(f,g);S)\leq\|B\|\,\bigl(C\,V(g;S)+D\,V(f;S)\bigr).
   $$

1. If $f$ and $g$ are of bounded variation on $S$, then so is $B(f,g)$. If they are locally of bounded variation on $S$, then so is
   $B(f,g)$.
:::

:::{prf:proof}
(1) follows from the triangle inequality for each sum. (2) For $s,t\in S$ we have

$$
B(f(t),g(t))-B(f(s),g(s))=B(f(t),g(t)-g(s))+B(f(t)-f(s),g(s)),
$$

and so $\|B(f(t),g(t))-B(f(s),g(s))\|\leq\|B\|(C\|g(t)-g(s)\|+D\|f(t)-f(s)\|)$. The claim follows by summation. (3) By
{prf:ref}`prop-rules-for-the-variation-of-functions`(1) a function of bounded variation on $S$ with values in a normed space is
bounded on $S$. So the first claim follows from (2), and the second one follows if we apply it to the sets $S\cap[a,b]$.
:::

:::{prf:theorem} Jordan decomposition of functions
:label: thm-jordan-decomposition-of-functions

Let $f\colon T\to\mathbb{R}$ be a function on a linearly ordered set $T$, and let $S\subseteq T$.

1. The function $f$ is locally of bounded variation on $S$ if and only if there are functions $p,q\colon T\to\mathbb{R}$ that are
   nondecreasing on $S$ and satisfy $f=p-q$.
1. In this case $p$ and $q$ can be chosen such that also

   $$
   (p(t)-p(s))+(q(t)-q(s))=V(f;S\cap[s,t])\qquad\text{for all }s\leq t\text{ in }S.
   $$

   If $f$ is of bounded variation on $S$, then functions $p$ and $q$ with this property are bounded on $S$.
:::

:::{prf:proof}
If $f=p-q$ with functions that are nondecreasing on $S$, then
$V(f;S\cap[a,b])\leq V(p;S\cap[a,b])+V(q;S\cap[a,b])=p(b)-p(a)+q(b)-q(a)<\infty$ for $a\leq b$ in $S$, by
{prf:ref}`prop-products-of-functions-of-bounded-variation`(1) and {prf:ref}`prop-rules-for-the-variation-of-functions`(6).

Conversely let $f$ be locally of bounded variation on $S$. We may assume that $S$ is not empty. Let $v$ be a variation function of $f$ on
$S$. By {prf:ref}`prop-rules-for-the-variation-of-functions`(1) and (2)

$$
|f(t)-f(s)|\leq V(f;S\cap[s,t])=v(t)-v(s)\qquad(s\leq t\text{ in }S).
$$

Therefore the functions $p=(v+f)/2$ and $q=(v-f)/2$ on $S$ are nondecreasing. They satisfy $p-q=f$ and $p+q=v$, and this gives the formula
in (2). Outside $S$ let $p=f$ and $q=0$. If $f$ is of bounded variation on $S$ and $p$, $q$ satisfy the formula in (2), then
$|p(t)-p(s)|\leq V(f;S)$ and $|q(t)-q(s)|\leq V(f;S)$ for all $s,t\in S$, since the two summands are not negative.
:::

(sec-fbv-limits)=
## One-sided limits

:::{prf:theorem} Limits of functions of bounded variation
:label: thm-limits-of-functions-of-bounded-variation

Let $I\subseteq\mathbb{R}$ be an interval, let $E$ be a complete metric space with the metric $d$, and let $f\colon I\to E$ be locally of
bounded variation.

1. The one-sided limits $f(t-)$ and $f(t+)$ exist for every $t\in I$. If $f$ is of bounded variation, then $f(t)$ also converges in $E$
   if $t\in I$ tends to an endpoint of $I$ in $[-\infty,\infty]$.
1. Let $v$ be a variation function of $f$. Then

   $$
   v(t)-v(t-)=d(f(t-),f(t))\quad\text{and}\quad v(t+)-v(t)=d(f(t),f(t+))\qquad(t\in I).
   $$

   So $f$ is left-continuous at $t$, or right-continuous at $t$, if and only if $v$ is.
1. The set of the points of $I$ at which $f$ is not continuous is countable, and $f$ is strongly measurable for the Borel sets of $I$.
   If $E$ is a Banach space and $f$ is of bounded variation, then $f$ is bounded, and it is Bochner integrable with respect to every finite
   Borel measure on $I$.
1. Let $f^+(t)=f(t+)$ and $f^-(t)=f(t-)$ for $t\in I$. The function $f^+$ is right-continuous at every point of $I$ that is not the
   right endpoint, and $f^-$ is left-continuous at every point that is not the left endpoint. If $t$ is not an endpoint of $I$, then
   $f^+(t-)=f(t-)$ and $f^-(t+)=f(t+)$. If $J\subseteq I$ is an interval that is open in $I$, then $V(f^+;J)\leq V(f;J)$ and
   $V(f^-;J)\leq V(f;J)$.
:::

:::{prf:proof}
(1) Let $t\in I$ be a point that is not the left endpoint. The function $v$ is nondecreasing, and so the limit $v(t-)$ exists in
$\mathbb{R}$, by {prf:ref}`thm-monotone-one-sided-limits`. For $s<s'<t$ in $I$ we have $d(f(s),f(s'))\leq v(s')-v(s)$. So $f$ satisfies
Cauchy's criterion for $s\to t$, $s<t$, and the limit exists because $E$ is complete. The argument for $t+$ is the same. If $f$ is of
bounded variation, then $v$ is bounded and has finite limits at the endpoints of $I$, and the argument applies there too.

(2) We prove the first formula for a point $t$ that is not the left endpoint; the second one follows if we apply the first one to
$s\mapsto f(-s)$. For $s<t$ we have $v(t)-v(s)\geq d(f(s),f(t))$, and the limit for $s\to t$ gives $\geq$. Let $\varepsilon>0$, and let
$s_0<t$ be a point of $I$. There are points $s_0=t_0<t_1<\dots<t_n=t$ with $\sum_{i=1}^nd(f(t_{i-1}),f(t_i))>V(f;[s_0,t])-\varepsilon$.
Let $t_{n-1}<s<t$. If we insert the point $s$, then we obtain

$$
V(f;[s_0,t])-\varepsilon<V(f;[s_0,s])+d(f(s),f(t)),
$$

that is, $v(t)-v(s)<d(f(s),f(t))+\varepsilon$. For $s\to t$ this gives $v(t)-v(t-)\leq d(f(t-),f(t))+\varepsilon$ for every
$\varepsilon>0$.

(3) By (2) the functions $f$ and $v$ are continuous at the same points. The set $D$ of the points at which the monotone function $v$ is
not continuous is countable by {prf:ref}`thm-monotone-discontinuities`. The restriction of $f$ to $I\setminus D$ is continuous, and so
$f$ is strongly measurable by {prf:ref}`prop-measurability-of-almost-continuous-functions`(1). If $f$ is of bounded variation, then
it is bounded by {prf:ref}`prop-rules-for-the-variation-of-functions`(1). A bounded strongly measurable function with values in a
Banach space is Bochner integrable with respect to every finite measure, by {prf:ref}`thm-bochner-integrability`.

(4) Let $t$ not be the right endpoint, and let $\varepsilon>0$. There is $\delta>0$ with $d(f(s),f(t+))\leq\varepsilon$ for every $s\in I$
with $t<s<t+\delta$. For these $s$ the point $f(s+)$ is $f(s)$ or a limit of points $f(s')$ with $s<s'<t+\delta$, and so
$d(f^+(s),f^+(t))\leq\varepsilon$. So $f^+$ is right-continuous at $t$. In the same way $d(f(s),f(t-))\leq\varepsilon$ for $t-\delta<s<t$
implies $d(f^+(s),f(t-))\leq\varepsilon$ for these $s$, and so $f^+(t-)=f(t-)$. Let $t_0<\dots<t_n$ be points of $J$, and let
$\varepsilon>0$. Since $J$ is open in $I$, there are points $s_i\in J$ with $t_i\leq s_i$, with $s_i<t_{i+1}$ for $i<n$, and with
$d(f(s_i),f^+(t_i))\leq\varepsilon$. Hence

$$
\sum_{i=1}^nd(f^+(t_{i-1}),f^+(t_i))\leq\sum_{i=1}^nd(f(s_{i-1}),f(s_i))+2n\varepsilon\leq V(f;J)+2n\varepsilon.
$$

This holds for every $\varepsilon>0$. The claims for $f^-$ follow if we apply those for $f^+$ to $s\mapsto f(-s)$.
:::

(sec-fbv-measures)=
## Vector measures on the line

:::{prf:theorem} Vector measure of a function of bounded variation
:label: thm-measure-of-a-function-of-bounded-variation

Let $E$ be a Banach space, and let $f\colon\mathbb{R}\to E$ be of bounded variation. Let $f(-\infty)$ and $f(\infty)$ be its limits at
$-\infty$ and at $\infty$. There is exactly one vector measure $\mu_f$ on the Borel sets of $\mathbb{R}$ with values in $E$ such that

$$
\mu_f((a,b])=f(b+)-f(a+)\qquad\text{for all }a\leq b\text{ in }\mathbb{R}.
$$

1. We have $\mu_f(\{a\})=f(a+)-f(a-)$ for $a\in\mathbb{R}$, and

   $$
   \mu_f([a,b])=f(b+)-f(a-)\quad\text{and}\quad\mu_f([a,b))=f(b-)-f(a-)\qquad\text{for }a\leq b.
   $$

   Moreover $\mu_f((a,b))=f(b-)-f(a+)$ for $a<b$, $\mu_f((-\infty,b])=f(b+)-f(-\infty)$, and $\mu_f(\mathbb{R})=f(\infty)-f(-\infty)$.
1. The variation $|\mu_f|$ is a finite measure. If $f^+$ denotes the function $t\mapsto f(t+)$, then $|\mu_f|((a,b])=V(f^+;[a,b])$ for
   $a\leq b$. If $f$ is right-continuous, then $|\mu_f|((a,b])=V(f;[a,b])$.
1. $|\mu_f|(J)\leq V(f;J)$ for every open interval $J\subseteq\mathbb{R}$.
:::

:::{prf:proof}
By {prf:ref}`thm-limits-of-functions-of-bounded-variation` the function $f^+$ is right-continuous and of bounded variation. Let $v$ be
a variation function of $f^+$. It is nondecreasing, bounded, and right-continuous. By {prf:ref}`thm-lebesgue-stieltjes` there is a
Borel measure $\nu$ on $\mathbb{R}$ with

$$
\nu((a,b])=v(b)-v(a)=V(f^+;[a,b])\qquad(a\leq b),
$$

and $\nu$ is finite because $v$ is bounded. The intervals $(a,b]$ with $a\leq b$ form a semiring that generates the Borel sets, and
$\mathbb{R}$ is the union of the intervals $(-n,n]$. Let $m_0((a,b])=f^+(b)-f^+(a)$, and $m_0(\emptyset)=0$. If $(a,b]$ is the disjoint
union of finitely many nonempty intervals of this kind, then these are $(t_{i-1},t_i]$ for a sequence $a=t_0<t_1<\dots<t_n=b$, and so
$m_0$ is finitely additive. Moreover $\|m_0((a,b])\|\leq\nu((a,b])$. By {prf:ref}`thm-extension-of-dominated-set-functions`(2) there is
a vector measure $\mu_f$ that extends $m_0$ and satisfies $\|\mu_f(A)\|\leq\nu(A)$ for every Borel set $A$. If two vector measures agree
at the intervals $(a,b]$, then they agree at $\mathbb{R}$, the union of the intervals $(-n,n]$, and they are equal by
{prf:ref}`prop-rules-for-vector-measures`(1) and (4).

(1) By {prf:ref}`prop-rules-for-vector-measures`(1) we have $\mu_f([a,b])=\lim_n\mu_f((a-1/n,b])=f(b+)-\lim_nf^+(a-1/n)$, and the
last limit is $f(a-)$ by {prf:ref}`thm-limits-of-functions-of-bounded-variation`(4). For $a=b$ this is the formula for $\{a\}$. The
formulas for $[a,b)$ and $(a,b)$ follow by subtraction of $\mu_f(\{b\})$. Since $f^+$ has the same limits as $f$ at $-\infty$ and at
$\infty$, the last two formulas follow from $(-\infty,b]=\bigcup_n(-n,b]$ and $\mathbb{R}=\bigcup_n(-n,n]$.

(2) By {prf:ref}`thm-variation-of-vector-measures`(1) we have $|\mu_f|\leq\nu$, and so $|\mu_f|$ is finite. For
$a=t_0\leq t_1\leq\dots\leq t_n=b$

$$
\sum_{i=1}^n\|f^+(t_i)-f^+(t_{i-1})\|=\sum_{i=1}^n\|\mu_f((t_{i-1},t_i])\|\leq|\mu_f|((a,b]).
$$

Therefore $V(f^+;[a,b])\leq|\mu_f|((a,b])\leq\nu((a,b])=V(f^+;[a,b])$.

(3) The interval $J$ is the union of an increasing sequence of intervals $(a_n,b_n]$ with $[a_n,b_n]\subseteq J$. By (2) and
{prf:ref}`thm-limits-of-functions-of-bounded-variation`(4) we have $|\mu_f|((a_n,b_n])\leq V(f^+;J)\leq V(f;J)$ for every $n$, and $n$
can tend to $\infty$.
:::

If $f$ is nondecreasing, bounded, and right-continuous, then $\mu_f$ is the measure of {prf:ref}`thm-lebesgue-stieltjes`. The next
theorem extends the correspondence between such functions and finite measures.

:::{prf:theorem} Vector measures on the line and functions of bounded variation
:label: thm-vector-measures-on-the-line

Let $E$ be a Banach space. For a vector measure $\mu$ on the Borel sets of $\mathbb{R}$ with values in $E$ and with finite variation let
$F_\mu(x)=\mu((-\infty,x])$ for $x\in\mathbb{R}$. The map $\mu\mapsto F_\mu$ is a linear bijection from the space of these vector measures
onto the space of the right-continuous functions $F\colon\mathbb{R}\to E$ of bounded variation with $\lim_{x\to-\infty}F(x)=0$. Its
inverse is $F\mapsto\mu_F$, and

$$
|\mu|((-\infty,x])=V(F_\mu;(-\infty,x])\quad(x\in\mathbb{R}),\qquad|\mu|(\mathbb{R})=V(F_\mu;\mathbb{R}).
$$

In particular the finite signed measures and the complex measures on the Borel sets of $\mathbb{R}$ correspond to the real and to the
complex functions $F$ with these properties.
:::

:::{prf:proof}
Let $\mu$ be a vector measure of finite variation. For $t_0\leq\dots\leq t_n$ we have

$$
\sum_{i=1}^n\|F_\mu(t_i)-F_\mu(t_{i-1})\|=\sum_{i=1}^n\|\mu((t_{i-1},t_i])\|\leq|\mu|(\mathbb{R}),
$$

and so $F_\mu$ is of bounded variation. By {prf:ref}`prop-rules-for-vector-measures`(1) it is right-continuous and tends to $0$ at
$-\infty$. Since $\mu((a,b])=F_\mu(b)-F_\mu(a)$, the uniqueness in {prf:ref}`thm-measure-of-a-function-of-bounded-variation` gives
$\mu=\mu_{F_\mu}$. Conversely let $F$ be a function with the stated properties. By
{prf:ref}`thm-measure-of-a-function-of-bounded-variation` the vector measure $\mu_F$ has finite variation, and
$\mu_F((-\infty,x])=F(x+)-F(-\infty)=F(x)$. So the two maps are inverse to each other, and linearity is clear. By
{prf:ref}`thm-measure-of-a-function-of-bounded-variation`(2) we have $|\mu|((-n,x])=V(F_\mu;[-n,x])$. For $n\to\infty$ this gives the
first formula, by {prf:ref}`prop-rules-for-the-variation-of-functions`(1), and then $x\to\infty$ gives the second one. A signed
measure with finite values and a complex measure have finite variation by {prf:ref}`prop-variation-of-complex-measures`, and this
proves the last claim.
:::

(sec-fbv-absolute-continuity)=
## Absolutely continuous functions

:::{prf:definition} Absolutely continuous functions
:label: def-absolutely-continuous-function

Let $I\subseteq\mathbb{R}$ be an interval, and let $E$ be a metric space with the metric $d$. A function $f\colon I\to E$ is
*absolutely continuous* if for every $\varepsilon>0$ there is $\delta>0$ such that

$$
\sum_{i=1}^nd(f(s_i),f(t_i))<\varepsilon
$$

for all finite families of points $s_i<t_i$ of $I$, $i=1,\dots,n$, such that the open intervals $(s_i,t_i)$ are pairwise disjoint and
$\sum_{i=1}^n(t_i-s_i)<\delta$.
:::

:::{prf:proposition} Rules for absolutely continuous functions
:label: prop-rules-for-absolutely-continuous-functions

Let $I\subseteq\mathbb{R}$ be an interval, let $E$ be a metric space with the metric $d$, and let $f\colon I\to E$ be a function.

1. If $f$ satisfies a Lipschitz condition, that is, if there is a number $C$ with $d(f(s),f(t))\leq C|s-t|$ for all $s,t\in I$, then
   $f$ is absolutely continuous.
1. If $f$ is absolutely continuous, then $f$ is uniformly continuous and locally of bounded variation, and every variation function of
   $f$ is absolutely continuous.
1. Every absolutely continuous function $f\colon I\to\mathbb{R}$ is the difference of two nondecreasing absolutely continuous
   functions.
1. Let $E_1$, $E_2$, and $F$ be normed spaces. Linear combinations of absolutely continuous functions $I\to E_1$ are absolutely
   continuous. If $I$ is compact, $f\colon I\to E_1$ and $g\colon I\to E_2$ are absolutely continuous, and $B\colon E_1\times E_2\to F$ is
   a bilinear map with $\|B(x,y)\|\leq C\|x\|\|y\|$ for a number $C$, then $t\mapsto B(f(t),g(t))$ is absolutely continuous.
:::

:::{prf:proof}
(1) We may assume that $C>0$, and then $\delta=\varepsilon/C$ is suitable.

(2) The case $n=1$ of the definition is uniform continuity. Let $a<b$ in $I$, and let $\delta$ belong to $\varepsilon=1$. We divide
$[a,b]$ into $N$ intervals of length less than $\delta$. On each of them the variation of $f$ is at most $1$, because the open intervals
between consecutive points of a sequence are disjoint. By {prf:ref}`prop-rules-for-the-variation-of-functions`(2) we have
$V(f;[a,b])\leq N$. Let $v$ be a variation function of $f$, let $\varepsilon>0$, and let $\delta$ belong to $\varepsilon/2$ and $f$. Let
$(s_i,t_i)$ be disjoint intervals as in the definition with total length less than $\delta$. For any choice of points
$s_i=t_{i,0}<t_{i,1}<\dots<t_{i,k_i}=t_i$ the intervals $(t_{i,j-1},t_{i,j})$ are disjoint and have the same total length, and so
$\sum_i\sum_jd(f(t_{i,j-1}),f(t_{i,j}))<\varepsilon/2$. The supremum over all choices is
$\sum_iV(f;[s_i,t_i])=\sum_i(v(t_i)-v(s_i))\leq\varepsilon/2<\varepsilon$.

(3) As in the proof of {prf:ref}`thm-jordan-decomposition-of-functions`, the functions $(v+f)/2$ and $(v-f)/2$ are nondecreasing, and
they are absolutely continuous by (2) and the first claim of (4).

(4) The first claim follows from the triangle inequality. The functions $f$ and $g$ are continuous, and so they are bounded on the compact
interval $I$, say by $K$. Then $\|B(f(t),g(t))-B(f(s),g(s))\|\leq CK(\|g(t)-g(s)\|+\|f(t)-f(s)\|)$, and the claim follows.
:::

:::{prf:theorem} Absolutely continuous functions and indefinite integrals
:label: thm-absolutely-continuous-functions-and-measures

Let $\lambda$ be Lebesgue measure on $\mathbb{R}$, and let $\mathbb{K}$ be $\mathbb{R}$ or $\mathbb{C}$.

1. Let $\mu$ be a vector measure on the Borel sets of $\mathbb{R}$ with values in a Banach space and with finite variation, and let
   $F_\mu(x)=\mu((-\infty,x])$. Then $F_\mu$ is absolutely continuous if and only if $\mu\ll\lambda$.
1. The functions $F\colon\mathbb{R}\to\mathbb{K}$ of the form $F(x)=\int_{(-\infty,x]}h\,d\lambda$ with an integrable function
   $h\colon\mathbb{R}\to\mathbb{K}$ are exactly the absolutely continuous functions of bounded variation with $\lim_{x\to-\infty}F(x)=0$.
   The function $h$ is unique up to equality almost everywhere, and $V(F;\mathbb{R})=\int|h|\,d\lambda$.
1. Let $a<b$. A function $F\colon[a,b]\to\mathbb{K}$ is absolutely continuous if and only if there is a function
   $h\colon[a,b]\to\mathbb{K}$ that is integrable for $\lambda$ and satisfies

   $$
   F(x)=F(a)+\int_{[a,x]}h\,d\lambda\qquad\text{for all }x\in[a,b].
   $$

   The function $h$ is unique up to equality almost everywhere, and $V(F;[a,b])=\int_{[a,b]}|h|\,d\lambda$.
:::

:::{prf:proof}
(1) Let $\mu\ll\lambda$. By {prf:ref}`thm-variation-of-vector-measures`(2) the finite measure $|\mu|$ is absolutely continuous with
respect to $\lambda$. So for $\varepsilon>0$ there is $\delta>0$ such that $|\mu|(A)<\varepsilon$ for every Borel set $A$ with
$\lambda(A)<\delta$, by {prf:ref}`prop-absolute-continuity`(4). If the intervals $(s_i,t_i)$ are disjoint and have total length
less than $\delta$, then

$$
\sum_i\|F_\mu(t_i)-F_\mu(s_i)\|=\sum_i\|\mu((s_i,t_i])\|\leq|\mu|\Bigl(\bigcup_i(s_i,t_i]\Bigr)<\varepsilon.
$$

Conversely let $F_\mu$ be absolutely continuous, and let $v$ be a variation function of $F_\mu$. It is absolutely continuous by
{prf:ref}`prop-rules-for-absolutely-continuous-functions`(2), and $|\mu|((s,t])=v(t)-v(s)$ for $s\leq t$ by
{prf:ref}`thm-vector-measures-on-the-line`. Let $A$ be a Borel set with $\lambda(A)=0$, let $\varepsilon>0$, and let $\delta$ belong to
$\varepsilon$ and $v$. Since $\lambda$ is obtained from the lengths of the intervals $(s,t]$ by means of the outer measure of
{prf:ref}`thm-measure-extension`, there are intervals $(s_i,t_i]$, $i=1,2,\dots$, that cover $A$ and satisfy $\sum_i(t_i-s_i)<\delta$.
For every $n$ the union $U_n=\bigcup_{i\leq n}(s_i,t_i]$ is a finite disjoint union of intervals of the same kind with total length less
than $\delta$, and so $|\mu|(U_n)<\varepsilon$. Hence $|\mu|(A)\leq\lim_n|\mu|(U_n)\leq\varepsilon$. This holds for every $\varepsilon>0$,
and so $\mu(A)=0$.

(2) Let $h$ be integrable. Then $h\lambda$ is a signed or complex measure, it is absolutely continuous with respect to $\lambda$, and
$|h\lambda|(\mathbb{R})=\int|h|\,d\lambda$ by {prf:ref}`prop-complex-densities`. Its function is $F$, and so $F$ has the stated
properties by (1) and {prf:ref}`thm-vector-measures-on-the-line`, and $V(F;\mathbb{R})=\int|h|\,d\lambda$. Conversely let $F$ be an
absolutely continuous function of bounded variation with limit $0$ at $-\infty$. By {prf:ref}`thm-vector-measures-on-the-line` and (1)
there is a signed or complex measure $\mu\ll\lambda$ with $F=F_\mu$. By {prf:ref}`thm-decomposition-of-complex-measures`(2) it has the
form $h\lambda$ with an integrable function $h$, and $h$ is unique up to equality almost everywhere.

(3) Let $F$ be absolutely continuous, and let $G(x)=F(x)-F(a)$ for $x\in[a,b]$, $G(x)=0$ for $x<a$, and $G(x)=F(b)-F(a)$ for $x>b$. The
function $G$ is absolutely continuous: if an interval $(s_i,t_i)$ is not contained in one of the three intervals with the endpoints $a$
and $b$, then we divide it at $a$ and at $b$. By {prf:ref}`prop-rules-for-the-variation-of-functions`(1) and (2) we have
$V(G;\mathbb{R})=V(F;[a,b])$, and this is finite by {prf:ref}`prop-rules-for-absolutely-continuous-functions`(2). So (2) gives an
integrable function $h$ on $\mathbb{R}$ with $G(x)=\int_{(-\infty,x]}h\,d\lambda$ and $\int|h|\,d\lambda=V(F;[a,b])$. The variation of $G$
is $0$ on $(-\infty,a]$ and on $[b,\infty)$, and so $\int_{\mathbb{R}\setminus[a,b]}|h|\,d\lambda=0$ by
{prf:ref}`thm-vector-measures-on-the-line`. Conversely let $F$ have the stated form. We extend $h$ by $0$ to $\mathbb{R}$. By (2) the
function $x\mapsto\int_{(-\infty,x]}h\,d\lambda$ is absolutely continuous, and on $[a,b]$ it is $F-F(a)$. Its variation is
$\int|h|\,d\lambda$, and it is constant on $(-\infty,a]$ and on $[b,\infty)$. If $h'$ is another function of this kind, then (2) shows
that the extensions of $h$ and $h'$ are equal almost everywhere.
:::

For functions with values in a Banach space, parts (2) and (3) fail in general, as {prf:ref}`ex-functions-of-bounded-variation`(3)
shows. They hold if the space has the Radon–Nikodým property of {prf:ref}`def-rnp`: this property gives a density of $\mu_F$ with
respect to a finite measure that has the same null sets as $\lambda$.

(sec-fbv-integration-by-parts)=
## Integration by parts

:::{prf:theorem} Integration by parts for functions of bounded variation
:label: thm-integration-by-parts-bounded-variation

Let $E_1$, $E_2$, and $F$ be Banach spaces over the same field, and let $B\colon E_1\times E_2\to F$ be a bounded bilinear map. Let
$f\colon\mathbb{R}\to E_1$ and $g\colon\mathbb{R}\to E_2$ be functions of bounded variation, and let $h(t)=B(f(t),g(t))$.

1. For every Borel set $A\subseteq\mathbb{R}$

   $$
   \mu_h(A)=\int_AB\bigl(f(t-),d\mu_g(t)\bigr)+\int_AB\bigl(d\mu_f(t),g(t+)\bigr).
   $$

   In particular, for $a\leq b$,

   $$
   \int_{(a,b]}B\bigl(f(t-),d\mu_g(t)\bigr)=B(f(b+),g(b+))-B(f(a+),g(a+))-\int_{(a,b]}B\bigl(d\mu_f(t),g(t+)\bigr).
   $$

1. The formulas in (1) are also valid with $f(t+)$ in place of $f(t-)$ and $g(t-)$ in place of $g(t+)$.
1. If there is no point at which both $f$ and $g$ are discontinuous, then the formulas in (1) are also valid with $f(t)$ in place of
   $f(t-)$ and $g(t)$ in place of $g(t+)$.
:::

:::{prf:proof}
Let $f^-(t)=f(t-)$, $f^+(t)=f(t+)$, and $g^+(t)=g(t+)$. These functions are bounded and strongly measurable, and $|\mu_f|$ and $|\mu_g|$
are finite, by {prf:ref}`thm-limits-of-functions-of-bounded-variation` and {prf:ref}`thm-measure-of-a-function-of-bounded-variation`. So
the integrals exist. The function $h$ is of bounded variation by {prf:ref}`prop-products-of-functions-of-bounded-variation`, and
$h(t+)=B(f(t+),g(t+))$ because $B$ is continuous.

(1) Both sides of the first formula are vector measures as functions of $A$, by
{prf:ref}`prop-rules-for-integrals-for-vector-measures`. By the uniqueness in
{prf:ref}`thm-measure-of-a-function-of-bounded-variation` it is enough to prove the formula for $A=(a,b]$. Let $m=\mu_f\otimes_B\mu_g$
be the product of {prf:ref}`thm-product-of-vector-measures`. The square $(a,b]\times(a,b]$ is the disjoint union of the sets
$D=\{(s,t):a<t\leq s\leq b\}$ and $D'=\{(s,t):a<s<t\leq b\}$. For $s\in(a,b]$ we have
$\mu_g(\{t:(s,t)\in D\})=\mu_g((a,s])=g^+(s)-g^+(a)$. For $t\in(a,b]$ we have $\mu_f(\{s:(s,t)\in D'\})=\mu_f((a,t))=f^-(t)-f^+(a)$.
{prf:ref}`thm-product-of-vector-measures`(2), applied to $B$ and with the two factors exchanged, gives

$$
m(D)=\int_{(a,b]}B\bigl(d\mu_f(s),g^+(s)-g^+(a)\bigr),\qquad m(D')=\int_{(a,b]}B\bigl(f^-(t)-f^+(a),d\mu_g(t)\bigr).
$$

The sum of these two elements is $m((a,b]\times(a,b])=B(f^+(b)-f^+(a),g^+(b)-g^+(a))$. Since the integrals of the constant functions are
$B(f^+(b)-f^+(a),g^+(a))$ and $B(f^+(a),g^+(b)-g^+(a))$, the sum of the two integrals

$$
\int_{(a,b]}B\bigl(d\mu_f(s),g^+(s)\bigr)\qquad\text{and}\qquad\int_{(a,b]}B\bigl(f^-(t),d\mu_g(t)\bigr)
$$

is equal to

$$
B(f^+(b)-f^+(a),g^+(b)-g^+(a))+B(f^+(b)-f^+(a),g^+(a))+B(f^+(a),g^+(b)-g^+(a)).
$$

Since $B$ is bilinear, this is $B(f^+(b),g^+(b))-B(f^+(a),g^+(a))=\mu_h((a,b])$.

(2) This is (1) for the functions $g$ and $f$ in the exchanged order and the bilinear map $(y,x)\mapsto B(x,y)$.

(3) The functions $f$ and $f^-$ differ at most at the points where $f$ is not continuous. There are countably many such points, and at
each of them $g$ is continuous, so that $|\mu_g|(\{t\})=\|\mu_g(\{t\})\|=0$. So $f=f^-$ almost everywhere for $|\mu_g|$. In the same way
$g=g^+$ almost everywhere for $|\mu_f|$.
:::

(sec-fbv-examples)=
## Examples and history

:::{prf:example} Functions of bounded and of unbounded variation
:label: ex-functions-of-bounded-variation

1. Let $f\colon[0,1]\to\mathbb{R}$ be the function with $f(0)=0$ and $f(t)=t\sin(1/t)$ for $t>0$. It is continuous, and it is not of
   bounded variation. For $t_k=2/((2k+1)\pi)$ we have $f(t_k)=(-1)^kt_k$, so that $|f(t_k)-f(t_{k+1})|=t_k+t_{k+1}$, and the series
   $\sum_kt_k$ diverges.
1. Let $c_0(x)=x$ for $x\in[0,1]$, and let

   $$
   c_{n+1}(x)=\begin{cases}
   \tfrac12c_n(3x)&\text{if }0\leq x\leq\tfrac13,\\
   \tfrac12&\text{if }\tfrac13\leq x\leq\tfrac23,\\
   \tfrac12+\tfrac12c_n(3x-2)&\text{if }\tfrac23\leq x\leq1.
   \end{cases}
   $$

   These functions are continuous and nondecreasing, with $c_n(0)=0$ and $c_n(1)=1$, and $\sup|c_{n+1}-c_n|\leq2^{-n}$. So they converge
   uniformly to a continuous nondecreasing function $c$, the *Cantor function*, which is of bounded variation. It is not absolutely
   continuous. For every $n$ the function $c$ increases by $2^{-n}$ on each of the $2^n$ intervals of length $3^{-n}$ that remain if we
   remove the open middle thirds $n$ times. The total length $(2/3)^n$ of these intervals tends to $0$, and the sum of the increments is
   $1$.
1. Let $\lambda$ be Lebesgue measure on $[0,1]$, let $1\leq p<\infty$, and let $f\colon[0,1]\to L^p(\lambda)$ be the function
   $f(t)=1_{[0,t]}$. Then $\|f(t)-f(s)\|=|t-s|^{1/p}$. For $p=1$ the function satisfies a Lipschitz condition, and so it is absolutely
   continuous. There is no Bochner integrable function $h\colon[0,1]\to L^1(\lambda)$ with $f(t)=\int_{[0,t]}h\,d\lambda$ for every $t$.
   For $p>1$ the function $f$ is continuous, and it is not of bounded variation, because the points $i/n$ give the sum $n\cdot n^{-1/p}$.
:::

:::{prf:proof}
Only the claim about $h$ in (3) needs a proof. Suppose that $h$ is such a function. If $A$ and $C$ are intervals in $[0,1]$, then the
integral over $C$, a bounded functional on $L^1(\lambda)$, gives

$$
\int_A\Bigl(\int_Ch(t)\,d\lambda\Bigr)d\lambda(t)=\lambda(A\cap C),
$$

since this holds for $A=[0,t]$. For $n\geq1$ let $C_1,\dots,C_n$ be the intervals $[(i-1)/n,i/n)$. For fixed $i$ the function
$t\mapsto\int_{C_i}h(t)\,d\lambda$ has the integral $\lambda(A\cap C_i)$ over every interval $A$, and so it is $1_{C_i}(t)$ for almost
every $t$, by {prf:ref}`thm-pi-lambda`. Hence for almost every $t\in[0,1)$ we have $\int_{C_i}h(t)\,d\lambda=1$ for every $n$ and for
the index $i$ with $t\in C_i$. So for every $n$ the function $h(t)\in L^1(\lambda)$ has the integral $1$ over an interval of length $1/n$.
This is impossible, because the integrals of an integrable function over sets whose measures tend to $0$ tend to $0$.
:::

% history

Jordan introduced the functions of bounded variation in 1881, in a note on Fourier series {cite:p}`Jordan1881`. He calls them functions
*à oscillation limitée*, and he shows that they are the differences of two bounded nondecreasing functions, so that Dirichlet's proof
of the convergence of the Fourier series applies to all of them (pp. 228–229 of {cite}`Jordan1881`). He also remarks that polynomials in
functions of bounded variation are of bounded variation, and that so are quotients on every interval on which the denominator does not
vanish (p. 229 of {cite}`Jordan1881`); for quotients the absolute value of the denominator must be bounded below by a positive number.

The name of the absolutely continuous functions is in a note of Vitali of 1905 {cite:p}`Vitali1905a`. Vitali proves there that a function on
a compact interval is an indefinite integral in the sense of Lebesgue if and only if it is absolutely continuous
(p. 1021 of {cite}`Vitali1905a`). He shows that such functions are of bounded variation and that their variations are absolutely continuous,
and he gives a continuous nondecreasing function that is constant on the intervals complementary to a perfect null set, and so is not
absolutely continuous (pp. 1022–1024 of {cite}`Vitali1905a`).

The text follows Cohn (Section 4.4 of {cite}`Cohn2013`) and Kallenberg (pp. 47–50 of {cite}`Kallenberg2021`) for the relation between functions and
measures. The statements for functions on linearly ordered sets, for functions with values in metric spaces and in Banach spaces, and for
integration by parts with one-sided limits follow the formalisation in Mathlib; for monotone functions without common points of
discontinuity the last formula is in Billingsley (Theorem 18.4 of {cite}`Billingsley1995`).

% formalisation-note

The formalisation links on this page point to Mathlib. The variation is in `Mathlib/Topology/EMetricSpace/BoundedVariation.lean`
and `Mathlib/Topology/EMetricSpace/VariationOnFromTo.lean`, products and measurability are in
`Mathlib/Analysis/BoundedVariation.lean`, and the vector measure and integration by parts are in
`Mathlib/MeasureTheory/VectorMeasure/BoundedVariation.lean` and
`Mathlib/MeasureTheory/VectorMeasure/IntegrationByParts.lean` (all by Sébastien Gouëzel). Absolutely continuous functions are in
`Mathlib/MeasureTheory/Function/AbsolutelyContinuous.lean`, and their relation to integrals is in
`Mathlib/MeasureTheory/Integral/IntervalIntegral/AbsolutelyContinuousFun.lean` (both by Yizheng Zhu).
