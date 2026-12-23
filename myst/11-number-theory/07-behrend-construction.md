(sec-behrend-construction)=
# Behrend's construction

Behrend's construction gives large sets of integers without three-term arithmetic progressions. A sphere in a Euclidean space contains no three
points in arithmetic progression, because the midpoint of two different points of the sphere lies inside it. Some sphere contains many points with small integer coordinates. If these coordinates are read as
the digits of a number, the points become integers, and no progression arises. In this way one finds a progression-free subset of
$\{0,1,\dots,n-1\}$ with at least $n\,e^{-4\sqrt{\log n}}$ elements. So the largest size $r_3(n)$ of such a set is not at most $n^{\alpha}$ for all large $n$, for any
$\alpha<1$, although $\frac{r_3(n)}{n}$ converges to $0$ by Roth's theorem.

This page contains the following statements.

* {prf:ref}`lem-sphere-progression-free`: spheres contain no three-term arithmetic progression.
* {prf:ref}`prop-lattice-points-on-spheres`: from points on spheres to integers.
* {prf:ref}`thm-behrend`: Behrend's theorem.
* {prf:ref}`cor-locally-linear-many-edges`: locally linear graphs with many edges.

Progression-free sets are defined in {prf:ref}`def-progression-free`, and the Roth numbers $r_3(n)$ are defined in
{prf:ref}`def-roth-number`. The natural logarithm is denoted by $\log$, and the number of elements of a finite set $A$ is denoted by $|A|$.

:::{prf:lemma} Spheres are progression-free
:label: lem-sphere-progression-free

Let $E$ be a real vector space with an inner product, let $x\in E$, and let $r\geq0$. Then the sphere $\{a\in E:\|a-x\|=r\}$ is progression-free.
:::

:::{prf:proof}
Let $a$, $b$, and $c$ be points of the sphere with $a+c=2b$, and let $u=a-x$ and $v=c-x$. Then $u+v=2(b-x)$. The parallelogram identity
$\|u+v\|^2+\|u-v\|^2=2\|u\|^2+2\|v\|^2$ gives $4r^2+\|u-v\|^2=4r^2$. So $u=v$, $a=c$, and $2b=2a$. Hence $a=b=c$.
:::

:::{prf:proposition} From spheres to integers
:label: prop-lattice-points-on-spheres

Let $m$ and $d$ be positive integers.

1. Let $k$ be a natural number, and let $S$ be the set of the points $x\in\{0,1,\dots,d-1\}^m$ with $x_1^2+\dots+x_m^2=k$. Then
   $|S|\leq r_3((2d-1)^m)$.
1. If $m\geq2$, then $\frac{d^{m-2}}{m}\leq r_3((2d-1)^m)$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-sphere-progression-free` and {prf:ref}`prop-progression-free`(1) the set $S$ is a progression-free subset of $\mathbb{Z}^m$, because it is
contained in a sphere of the Euclidean space $\mathbb{R}^m$. Let $q=2d-1$, and let $\varphi:\mathbb{Z}^m\to\mathbb{Z}$ be the homomorphism with

$$
\varphi(x)=x_1+x_2q+\dots+x_mq^{m-1}.
$$

It is injective on $\{0,1,\dots,q-1\}^m$, because a natural number has only one expansion with the base $q$ (if $d=1$, this set has only one element). If $a$ and $b$
belong to $\{0,1,\dots,d-1\}^m$, then $a+b$ belongs to $\{0,1,\dots,2d-2\}^m=\{0,1,\dots,q-1\}^m$. So for $a,b,a',b'\in S$ the equation
$\varphi(a)+\varphi(b)=\varphi(a')+\varphi(b')$ implies $a+b=a'+b'$. Hence $\varphi$ gives a Freiman isomorphism $S\to\varphi(S)$ of order $2$, and
$\varphi(S)$ is progression-free by {prf:ref}`prop-progression-free-freiman`(2). It is contained in $\{0,1,\dots,q^m-1\}$, and
$|\varphi(S)|=|S|$.

(2) For $x\in\{0,1,\dots,d-1\}^m$ the sum $x_1^2+\dots+x_m^2$ is one of the natural numbers from $0$ to $m(d-1)^2$. Since $d\geq1$ and $m\geq1$, these are
$m(d-1)^2+1\leq md^2$ numbers. By {prf:ref}`thm-pigeonhole` one of the sets $S$ has at least $\frac{d^m}{md^2}$ elements, and the assertion follows from (1).
:::

:::{prf:theorem} Behrend's theorem
:label: thm-behrend

For every positive integer $n$ there is a progression-free subset of $\{0,1,\dots,n-1\}$ with at least $n\,e^{-4\sqrt{\log n}}$ elements. In other words,

$$
r_3(n)\geq n\,e^{-4\sqrt{\log n}}.
$$
:::

:::{prf:proof}
Let $s=\sqrt{\log n}$, so $n=e^{s^2}$. If $s\leq4$, then $n\,e^{-4s}=e^{s(s-4)}\leq1\leq r_3(n)$. So let $s>4$.

Let $m=\lceil s\rceil$ and $t=n^{1/m}=e^{s^2/m}$. Since $s\leq m<s+1$, we have

$$
s\geq\frac{s^2}{m}>\frac{s^2}{s+1}>s-1,\qquad\text{so}\qquad e^{s-1}<t\leq e^s.
$$

Let $d=\bigl\lfloor\frac{t+1}{2}\bigr\rfloor$. Then $2d-1\leq t$, so $(2d-1)^m\leq n$. Moreover,
$d>\frac{t+1}{2}-1=\frac t2\bigl(1-\frac1t\bigr)>0$. By {prf:ref}`prop-roth-number-integers`(1) and {prf:ref}`prop-lattice-points-on-spheres`(2) and by Bernoulli's
inequality we obtain

$$
r_3(n)\geq\frac{d^{m-2}}{m}\geq\frac1m\Bigl(\frac t2\Bigr)^{m-2}\Bigl(1-\frac1t\Bigr)^{m-2}\geq\frac{t^{m-2}}{m\,2^{m-2}}\Bigl(1-\frac{m-2}{t}\Bigr).
$$

Since $m-2<s-1$ and $t>e^{s-1}\geq2(s-1)$, the last factor is greater than $\frac12$. We have $t^m=n$ and $t^2\leq e^{2s}$, and $2^{m-1}<2^s$. So

$$
r_3(n)\geq\frac{n}{t^2\,m\,2^{m-1}}\geq\frac{n}{m\,2^s\,e^{2s}}.
$$

Finally, $m<s+1\leq e^s$ and $2^s\leq e^s$. Hence $r_3(n)\geq n\,e^{-4s}$.
:::

By {prf:ref}`cor-locally-linear-few-edges`, a locally linear graph with $n$ vertices has at most $\varepsilon n^2$ edges if $n$ is large. The next statement shows that
this bound cannot be replaced by $n^\alpha$ with $\alpha<2$.

:::{prf:corollary} Locally linear graphs with many edges
:label: cor-locally-linear-many-edges

For every integer $n\geq3$ there is a locally linear graph with $n$ vertices and at least $n^2e^{-9\sqrt{\log n}}$ edges.
:::

:::{prf:proof}
If $3\leq n\leq8$, we take a graph with one triangle and no other edges. It has $3$ edges, and
$n^2e^{-9\sqrt{\log n}}\leq64\,e^{-9}<3$, because $\log n\geq1$.

Let $n\geq9$, and let $N=\bigl\lfloor\frac{n-3}{6}\bigr\rfloor$. Then $N\geq1$. Let $G=\mathbb{Z}/(2N+1)\mathbb{Z}$. By
{prf:ref}`thm-behrend` and {prf:ref}`prop-roth-number-residue-classes` there is a progression-free subset $A$ of $G$ with
$|A|=r_3(N)\geq N\,e^{-4\sqrt{\log N}}$. Let

$$
T=\{(x,x+a,x+2a):x\in G,\ a\in A\}\subseteq G\times G\times G.
$$

Two of the coordinates of an element of $T$ determine $a$ and $x$, because $2N+1$ is odd. Now let $(x',y,z)$, $(x,y',z)$, and $(x,y,z')$ be elements of $T$. Then there are
$a,b,c\in A$ with $y-x=a$, $z-x=2b$, and $z-y=c$. So $a+c=2b$, and $a=c$. Hence $x'=y-(z-y)=y-c=y-a=x$. So the assumptions of
{prf:ref}`prop-triangle-index-graph` hold. The graph $G(T)$ is locally linear, it has $3(2N+1)\leq n$ vertices, and by
{prf:ref}`prop-locally-linear-graph` it has $3|T|=3(2N+1)|A|$ edges. If we add vertices without edges, we get a locally linear graph with $n$ vertices.

We have $6N\geq n-8\geq\frac n9$, so the number of the edges is at least

$$
6N\cdot N\,e^{-4\sqrt{\log N}}\geq\frac{n^2}{486}\,e^{-4\sqrt{\log n}}.
$$

Since $n\geq9$, we have $\sqrt{\log n}\geq\sqrt{\log 9}>1.4$, so $e^{5\sqrt{\log n}}>e^7>486$. Hence the number of the edges is at least
$n^2e^{-9\sqrt{\log n}}$.
:::

% history

In 1936 Erdős and Turán reported a conjecture of Szekeres on the exact value of $r_3(n)$ for some numbers $n$ {cite:p}`ErdosTuran1936`. In 1942 Salem and Spencer wrote that it had
been widely conjectured that $r_3(n)=O(n^\alpha)$ for some $\alpha<1$. They disproved this, by showing that
$r_3(n)>n^{1-\frac{\log2+\varepsilon}{\log\log n}}$ for every $\varepsilon>0$ and every large $n$. They wrote the numbers in the base $2d-1$, with digits less than $d$, and took the
numbers in which each of the digits $0,1,\dots,d-1$ occurs equally often {cite:p}`SalemSpencer1942`.

Behrend changed this construction in 1946. He took the numbers for which the sum of the squares of the digits has a fixed value. This gives
$r_3(n)>n^{1-\frac{2\sqrt{2\log2}+\varepsilon}{\sqrt{\log n}}}$ for every $\varepsilon>0$ and every large $n$ {cite:p}`Behrend1946`. Zhao writes in his
book of 2023 that the construction has not yet been substantially improved, and that there are improvements of lower order by Elkin and by Green
and Wolf (Section 2.5 of {cite}`Zhao2023`). Behrend's bound can be written as $r_3(n)\geq n\,2^{-(C+o(1))\sqrt{\log_2n}}$ with $C=2\sqrt2$. In 2024
Elsholtz, Hunter, Proske, and Sauermann proved it with the smaller constant $C=2\sqrt{\log_2(24/7)}$, which is about $2.667$
(Theorem 1.1 of {cite}`ElsholtzHunterProskeSauermann2024`). Zhao also gives {prf:ref}`cor-locally-linear-many-edges`, with a constant that is not specified. The choice of the
numbers $m$ and $d$ in the proof of {prf:ref}`thm-behrend` is close to the one in Mathlib, and the constant $4$ is taken from there.

% formalisation-note

Behrend's construction is formalised in Mathlib by Yaël Dillies and Bhavik Mehta, in the file `Mathlib/Combinatorics/Additive/AP/Three/Behrend.lean`. {prf:ref}`lem-sphere-progression-free` is
stated there for strictly convex normed spaces. {prf:ref}`cor-locally-linear-many-edges` is not stated there.
