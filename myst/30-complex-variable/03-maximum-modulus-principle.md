(sec-maximum-modulus-principle)=
# The maximum modulus principle and the Schwarz lemma

The maximum modulus principle says that the absolute value of a nonconstant holomorphic function on a connected open set has no maximum. On a bounded set the values inside are therefore controlled by the values on the boundary. Behind the principle stands the identity theorem, which says that the zeros of a holomorphic function that is not identically zero have no accumulation point in its domain. An application is the Schwarz lemma: a holomorphic map $f$ of the open unit disc to itself with $f(0)=0$ satisfies $|f(z)|\le|z|$. For instance, for $f(z)=z^2$ this is the inequality $|z|^2\le|z|$.

This page contains:

* the order of a zero ({prf:ref}`def-order-of-zero`), the corresponding factorisation ({prf:ref}`prop-zero-factorisation`), and the order of a product ({prf:ref}`cor-order-of-product`);
* the identity theorem ({prf:ref}`thm-identity-theorem`);
* the maximum modulus principle ({prf:ref}`thm-maximum-modulus`), its form for bounded open sets ({prf:ref}`cor-maximum-modulus-boundary`), and the minimum modulus principle ({prf:ref}`cor-minimum-modulus`);
* the open mapping theorem ({prf:ref}`thm-open-mapping-holomorphic`), with an estimate of the image of a disc ({prf:ref}`lem-image-of-disc`), and functions with constant real part ({prf:ref}`cor-constant-real-part`);
* the Schwarz lemma for discs ({prf:ref}`thm-schwarz-lemma-disc`) and for the unit disc ({prf:ref}`cor-schwarz-lemma`), and the Borel–Carathéodory theorem ({prf:ref}`thm-borel-caratheodory`).

**Conventions.** The conventions of [](#sec-holomorphic-functions) are in force: $U$ is an open subset of $\mathbb{C}$, $E$ is a complex Banach space, of which $E=\mathbb{C}$ is the main case, and $B(c,R)$ and $\overline B(c,R)$ are the open and the closed disc. The space $E$ is *strictly convex* if $\|x+y\|<2\|x\|$ for all $x\ne y$ in $E$ with $\|x\|=\|y\|$. The space $\mathbb{C}$ is strictly convex, because $|x+y|^2+|x-y|^2=2|x|^2+2|y|^2$, and the same is true for every Hilbert space. A holomorphic function has derivatives of all orders ({prf:ref}`thm-holomorphic-analytic`), and we use this without further mention.

## Zeros and the identity theorem

:::{prf:definition} Order of a zero
:label: def-order-of-zero

Let $f\colon U\to E$ be holomorphic and $c\in U$. The *order* $\operatorname{ord}_c(f)$ of $f$ at $c$ is the smallest $m\ge0$ with $f^{(m)}(c)\ne0$. If $f^{(m)}(c)=0$ for all $m\ge0$, then $\operatorname{ord}_c(f)=\infty$.
:::

So $\operatorname{ord}_c(f)\ge1$ if and only if $f(c)=0$.

:::{prf:proposition} Factorisation at a zero
:label: prop-zero-factorisation

Let $f\colon U\to E$ be holomorphic, let $c\in U$, and let $m=\operatorname{ord}_c(f)$.

1. If $m=\infty$, then $f=0$ on every disc with centre $c$ that is contained in $U$.
1. If $m<\infty$, then there is exactly one holomorphic function $g\colon U\to E$ with $f(z)=(z-c)^mg(z)$ for all $z\in U$. It satisfies $g(c)=\frac1{m!}f^{(m)}(c)\ne0$. So there is $r>0$ such that $f(z)\ne0$ for $0<|z-c|<r$.
1. Conversely, if $f(z)=(z-c)^kg(z)$ near $c$ with $k\ge0$ and a holomorphic function $g$ with $g(c)\ne0$, then $k=\operatorname{ord}_c(f)$.

:::

:::{prf:proof}
Let $B(c,R)\subseteq U$. By {prf:ref}`thm-holomorphic-analytic`(2) $f(z)=\sum_{n\ge0}(z-c)^na_n$ on $B(c,R)$, with $a_n=\frac1{n!}f^{(n)}(c)$. This gives (1).

(2) The power series $\sum_{n\ge m}(z-c)^{n-m}a_n$ converges on $B(c,R)$, and its sum is a holomorphic function there with value $a_m\ne0$ at $c$. On $B(c,R)\setminus\{c\}$ it agrees with $(z-c)^{-m}f(z)$, which is holomorphic on $U\setminus\{c\}$. Together they define $g$. By continuity $g$ is determined by its values on $U\setminus\{c\}$, and it has no zero near $c$.

(3) Let $g(z)=\sum_{n\ge0}(z-c)^nb_n$ near $c$ with $b_0=g(c)\ne0$. Then $f(z)=\sum_{n\ge0}(z-c)^{n+k}b_n$ near $c$. By {prf:ref}`thm-power-series-derivative`(2) we have $f^{(j)}(c)=0$ for $j<k$ and $f^{(k)}(c)=k!\,b_0\ne0$.
:::

:::{prf:theorem} Identity theorem
:label: thm-identity-theorem

Let $U$ be connected and not empty, and let $f\colon U\to E$ be holomorphic. The following are equivalent:

- (a) $f(z)=0$ for all $z\in U$;
- (b) the set of the zeros of $f$ has an accumulation point in $U$;
- (c) $\operatorname{ord}_c(f)=\infty$ for some $c\in U$.

So two holomorphic functions $U\to E$ that agree on a set with an accumulation point in $U$ are equal.
:::

:::{prf:proof}
Clearly (a) implies (b). Let $c\in U$ be an accumulation point of the set of the zeros of $f$. Then there is no $r>0$ such that $f(z)\ne0$ for $0<|z-c|<r$. So $\operatorname{ord}_c(f)=\infty$ by {prf:ref}`prop-zero-factorisation`(2), and (b) implies (c).

Assume (c). The set $A=\{c\in U:\operatorname{ord}_c(f)=\infty\}$ is the intersection of the sets $\{c\in U:f^{(m)}(c)=0\}$, which are closed in $U$ because the derivatives of $f$ are continuous. By {prf:ref}`prop-zero-factorisation`(1) the set $A$ is also open. Since $U$ is connected and $A$ is not empty, $A=U$, and hence $f=0$. The last claim is the implication from (b) to (a) for the difference of the two functions.
:::

The accumulation point has to belong to $U$: the function $\sin\frac1z$ is holomorphic on $\mathbb{C}\setminus\{0\}$, and its zeros $\frac1{\pi k}$ accumulate at $0$.

:::{prf:corollary} Order of a product
:label: cor-order-of-product

Let $\varphi\colon U\to\mathbb{C}$ and $f\colon U\to E$ be holomorphic.

1. We have $\operatorname{ord}_c(\varphi f)=\operatorname{ord}_c(\varphi)+\operatorname{ord}_c(f)$ for all $c\in U$.
1. If $U$ is connected and $\varphi f=0$, then $\varphi=0$ or $f=0$. In particular the ring of holomorphic functions $U\to\mathbb{C}$ on a nonempty connected set $U$ has no zero divisors.

:::

:::{prf:proof}
(1) If one of the orders is $\infty$, then $\varphi f=0$ near $c$ by {prf:ref}`prop-zero-factorisation`(1), and both sides are $\infty$. Otherwise $\varphi(z)=(z-c)^m\psi(z)$ and $f(z)=(z-c)^kg(z)$ with $\psi(c)\ne0$ and $g(c)\ne0$. Then $\varphi f=(z-c)^{m+k}\psi g$ with $\psi(c)g(c)\ne0$, and the claim follows from {prf:ref}`prop-zero-factorisation`(3).

(2) We can assume that there is a point $c\in U$. The order of $\varphi f$ at $c$ is $\infty$. By (1) the order of $\varphi$ or of $f$ at $c$ is $\infty$, and this function is $0$ by {prf:ref}`thm-identity-theorem`.
:::

## The maximum modulus principle

:::{prf:theorem} Maximum modulus principle
:label: thm-maximum-modulus

Let $f\colon U\to E$ be holomorphic and $c\in U$.

1. If $\|f(z)\|\le\|f(c)\|$ for all $z$ in a neighbourhood of $c$, then $\|f(z)\|=\|f(c)\|$ for all $z$ in a neighbourhood of $c$.
1. If $U$ is connected and $\|f(z)\|\le\|f(c)\|$ for all $z\in U$, then $\|f(z)\|=\|f(c)\|$ for all $z\in U$.
1. If $E=\mathbb{C}$, or more generally if $E$ is strictly convex, then $f$ is constant near $c$ in (1), and $f$ is constant on $U$ in (2).

:::

:::{prf:proof}
Let $\rho>0$ with $B(c,\rho)\subseteq U$ and $\|f(z)\|\le\|f(c)\|$ for all $z\in B(c,\rho)$. By {prf:ref}`cor-norming-functionals` there is $T\in E^*$ with $\|T\|\le1$ and $T(f(c))=\|f(c)\|$. The function $h=T\circ f$ is holomorphic by {prf:ref}`prop-holomorphic-rules`(4), and for $z\in B(c,\rho)$ we have $|h(z)|\le\|f(z)\|\le\|f(c)\|=h(c)$. For $0<r<\rho$ the real part of the equation of {prf:ref}`cor-holomorphic-mean-value` gives
$$
\int_0^{2\pi}\bigl(h(c)-\operatorname{Re}h(c+re^{it})\bigr)\,dt=0.
$$
The integrand is continuous and nowhere negative, so it is $0$. Hence $\operatorname{Re}h(z)=h(c)\ge|h(z)|$ and therefore $h(z)=h(c)$ for all $z\in B(c,\rho)$.

(1) For $z\in B(c,\rho)$ we get $\|f(c)\|=h(c)=h(z)\le\|f(z)\|\le\|f(c)\|$.

(2) The set $\{z\in U:\|f(z)\|=\|f(c)\|\}$ is closed in $U$ and contains $c$. At each of its points $\|f\|$ has a maximum over $U$, so it is open by (1). Since $U$ is connected, it is equal to $U$.

(3) Let $E$ be strictly convex and $z\in B(c,\rho)$. Then $\|f(z)\|=\|f(c)\|$, and
$$
2\|f(c)\|=h(z)+h(c)=T(f(z)+f(c))\le\|f(z)+f(c)\|\le2\|f(c)\|.
$$
So $f(z)=f(c)$. If $U$ is connected, then $f-f(c)$ is $0$ on $U$ by {prf:ref}`thm-identity-theorem`.
:::

Without strict convexity $f$ need not be constant. For $\mathbb{C}^2$ with the norm $\max(|x|,|y|)$ the function $f(z)=(1,z)$ on the open unit disc is holomorphic with $\|f(z)\|=1$ for all $z$.

:::{prf:corollary} Maximum modulus principle for bounded sets
:label: cor-maximum-modulus-boundary

Let $U$ be bounded and not empty, with closure $\overline U$ and boundary $\partial U$, and let $f\colon\overline U\to E$ be a continuous function that is holomorphic on $U$.

1. There is $z_0\in\partial U$ with $\|f(z)\|\le\|f(z_0)\|$ for all $z\in\overline U$.
1. If $g\colon\overline U\to E$ is another continuous function that is holomorphic on $U$, and $f=g$ on $\partial U$, then $f=g$ on $\overline U$.

:::

:::{prf:proof}
(1) The set $\overline U$ is compact, so $\|f\|$ has a maximum $M$ on $\overline U$, and the set $A=\{z\in\overline U:\|f(z)\|=M\}$ is compact and not empty. Let $z_0$ be a point of $A$ with the largest real part. If $z_0\in U$, then $\|f\|=M$ on a disc with centre $z_0$ by {prf:ref}`thm-maximum-modulus`(1). This disc contains points with a larger real part, a contradiction. So $z_0\in\partial U$.

(2) By (1) the maximum of $\|f-g\|$ is $0$.
:::

For unbounded sets this is false: the function $e^z$ on the half-plane $\{z:\operatorname{Re}z>0\}$ has absolute value $1$ on the boundary, and it is unbounded. The theorems of [](#sec-phragmen-lindelof-principle) replace the corollary in this case.

:::{prf:corollary} Minimum modulus principle
:label: cor-minimum-modulus

Let $f\colon U\to\mathbb{C}$ be holomorphic and $c\in U$, and let $|f(z)|\ge|f(c)|$ for all $z$ in a neighbourhood of $c$. Then $f(c)=0$, or $f$ is constant near $c$.
:::

:::{prf:proof}
If $f(c)\ne0$, then $1/f$ is holomorphic near $c$, and {prf:ref}`thm-maximum-modulus` applies to $1/f$.
:::

## The open mapping theorem

:::{prf:lemma} Image of a disc
:label: lem-image-of-disc

Let $f\colon\overline B(c,r)\to\mathbb{C}$ be a continuous function that is holomorphic on $B(c,r)$, and let $\varepsilon>0$ with $|f(z)-f(c)|\ge\varepsilon$ for $|z-c|=r$. Then $f$ takes every value $w$ with $|w-f(c)|<\frac\varepsilon2$ on $B(c,r)$.
:::

:::{prf:proof}
Let $|w-f(c)|<\frac\varepsilon2$. For $|z-c|=r$ we have $|f(z)-w|\ge|f(z)-f(c)|-|w-f(c)|>\frac\varepsilon2$. Assume that $f(z)\ne w$ for all $z\in B(c,r)$. Then the function $h=\frac1{f-w}$ is continuous on $\overline B(c,r)$ and holomorphic on $B(c,r)$, with $|h|<\frac2\varepsilon$ on the circle $|z-c|=r$ and $|h(c)|>\frac2\varepsilon$. This contradicts {prf:ref}`cor-maximum-modulus-boundary`(1).
:::

:::{prf:theorem} Open mapping theorem for holomorphic functions
:label: thm-open-mapping-holomorphic

Let $U$ be connected, and let $f\colon U\to\mathbb{C}$ be a holomorphic function that is not constant. Then $f(V)$ is open in $\mathbb{C}$ for every open subset $V$ of $U$.
:::

:::{prf:proof}
Let $c\in V$. The function $f-f(c)$ is not identically $0$, so its order at $c$ is finite by {prf:ref}`thm-identity-theorem`. By {prf:ref}`prop-zero-factorisation`(2) there is $r>0$ such that $\overline B(c,r)\subseteq V$ and $f(z)\ne f(c)$ for $0<|z-c|\le r$. The continuous function $|f-f(c)|$ has a minimum $\varepsilon>0$ on the circle $|z-c|=r$. By {prf:ref}`lem-image-of-disc` the set $f(V)$ contains the disc $B(f(c),\frac\varepsilon2)$.
:::

The theorem has no analogue for differentiable functions of a real variable: the function $x\mapsto x^2$ maps $(-1,1)$ to $[0,1)$. It should not be confused with the open mapping theorem for linear maps between Banach spaces ({prf:ref}`thm-open-mapping`).

:::{prf:corollary} Functions with constant real part
:label: cor-constant-real-part

Let $U$ be connected, and let $f\colon U\to\mathbb{C}$ be holomorphic. If one of the functions $\operatorname{Re}f$, $\operatorname{Im}f$, and $|f|$ is constant, then $f$ is constant.
:::

:::{prf:proof}
We can assume that $U$ is not empty. The set $f(U)$ is contained in a line or in a circle or in $\{0\}$, so it is not open. The claim follows from {prf:ref}`thm-open-mapping-holomorphic`.
:::

## The Schwarz lemma

:::{prf:theorem} Schwarz lemma for discs
:label: thm-schwarz-lemma-disc

Let $f\colon B(c,R)\to E$ be holomorphic, and let $M\ge0$ with $\|f(z)-f(c)\|\le M$ for all $z\in B(c,R)$.

1. We have $\|f(z)-f(c)\|\le\frac MR\,|z-c|$ for all $z\in B(c,R)$, and $\|f'(c)\|\le\frac MR$.
1. If the order of $f-f(c)$ at $c$ is at least $m\ge1$, then $\|f(z)-f(c)\|\le M\bigl(\frac{|z-c|}R\bigr)^m$ for all $z\in B(c,R)$.
1. Let $E=\mathbb{C}$, or more generally let $E$ be strictly convex. If $\|f'(c)\|=\frac MR$, or $\|f(z_0)-f(c)\|=\frac MR\,|z_0-c|$ for a point $z_0\ne c$ of the disc, then there is $a\in E$ with $\|a\|=\frac MR$ and $f(z)=f(c)+(z-c)a$ for all $z\in B(c,R)$.

:::

:::{prf:proof}
Let the order of $f-f(c)$ at $c$ be at least $m\ge1$. There is a holomorphic function $g\colon B(c,R)\to E$ with $f(z)-f(c)=(z-c)^mg(z)$: if the order is $\infty$, then $f-f(c)=0$ and we take $g=0$, and if the order is $k$ with $m\le k<\infty$, then $f(z)-f(c)=(z-c)^kg_1(z)$ by {prf:ref}`prop-zero-factorisation`(2), and we take $g(z)=(z-c)^{k-m}g_1(z)$. Let $|z-c|<r<R$. On the circle with centre $c$ and radius $r$ we have $\|g\|\le Mr^{-m}$. By {prf:ref}`cor-maximum-modulus-boundary`(1) this holds on the whole disc $\overline B(c,r)$, so $\|g(z)\|\le Mr^{-m}$. For $r\to R$ we get $\|g(z)\|\le MR^{-m}$ for all $z\in B(c,R)$, and this is (2).

The order of $f-f(c)$ at $c$ is at least $1$. For $m=1$ we have $g(c)=f'(c)$, and (1) follows.

(3) Let $m=1$. The assumption says that $\|g(c)\|=\frac MR$ or $\|g(z_0)\|=\frac MR$. So $\|g\|$ has a maximum over the disc, and by {prf:ref}`thm-maximum-modulus`(3) the function $g$ is a constant $a$.
:::

Strict convexity is needed in (3): for $\mathbb{C}^2$ with the norm $\max(|x|,|y|)$ the function $f(z)=(z,z^2)$ on the open unit disc satisfies the assumptions with $c=0$, $R=M=1$, and $\|f'(0)\|=1$.

:::{prf:corollary} Schwarz lemma
:label: cor-schwarz-lemma

Let $\mathbb{D}$ be the open unit disc, and let $f\colon\mathbb{D}\to\mathbb{D}$ be a holomorphic function with $f(0)=0$. Then $|f(z)|\le|z|$ for all $z\in\mathbb{D}$, and $|f'(0)|\le1$. If $|f'(0)|=1$, or $|f(z_0)|=|z_0|$ for some $z_0\ne0$ in $\mathbb{D}$, then there is $a\in\mathbb{C}$ with $|a|=1$ and $f(z)=az$ for all $z\in\mathbb{D}$.
:::

:::{prf:proof}
This is {prf:ref}`thm-schwarz-lemma-disc` for $E=\mathbb{C}$, $c=0$, and $R=M=1$.
:::

The next theorem is an application. It bounds a holomorphic function by an upper bound of its real part.

:::{prf:theorem} Borel–Carathéodory theorem
:label: thm-borel-caratheodory

Let $M>0$, and let $f\colon B(0,R)\to\mathbb{C}$ be a holomorphic function with $\operatorname{Re}f(z)\le M$ for all $z\in B(0,R)$.

1. If $f(0)=0$, then $|f(z)|\le\dfrac{2M|z|}{R-|z|}$ for all $z\in B(0,R)$.
1. In general $|f(z)|\le\dfrac{2M|z|}{R-|z|}+\dfrac{R+|z|}{R-|z|}\,|f(0)|$ for all $z\in B(0,R)$.

:::

:::{prf:proof}
(1) Let $w=f(z)$. Since $\operatorname{Re}w\le M$, we have $|2M-w|^2-|w|^2=4M^2-4M\operatorname{Re}w\ge0$ and $2M-w\ne0$. So $h=\frac f{2M-f}$ is a holomorphic function on $B(0,R)$ with $|h|\le1$ and $h(0)=0$. By {prf:ref}`thm-schwarz-lemma-disc`(1) $|h(z)|\le\frac{|z|}R<1$. From $f=\frac{2Mh}{1+h}$ we get
$$
|f(z)|\le\frac{2M|h(z)|}{1-|h(z)|}\le\frac{2M|z|}{R-|z|}.
$$

(2) The function $f-f(0)$ has real part at most $M+|f(0)|$. By (1)
$$
|f(z)|\le|f(0)|+\frac{2(M+|f(0)|)|z|}{R-|z|}=\frac{2M|z|}{R-|z|}+\frac{R+|z|}{R-|z|}\,|f(0)|.
$$
:::

% history

The proofs of the identity theorem and of the maximum modulus principle follow the textbook of
Lebl {cite:p}`Lebl2026`, who treats complex-valued functions. He proves the open mapping theorem
by counting zeros with an integral. Here it follows from the maximum modulus principle, as in
Mathlib.

Boas tells the history of the Schwarz lemma (Section 2 of {cite}`Boas2010`). Schwarz handled a
special case in his lectures of 1869–70, and the notes appeared in print in his collected works in
1890. Poincaré proved a special case in 1884, in a paper on Fuchsian groups. Carathéodory
rediscovered the lemma in 1905, and he gave it its name in a paper of 1912. The proof by the
maximum principle for the function $f(z)/z$, which is used here, Carathéodory learned from Erhard
Schmidt.

The form of the Schwarz lemma for functions with values in a Banach space, with a zero of higher
order and with the case of equality for strictly convex spaces, is the one of Mathlib. The proof
of the Borel–Carathéodory theorem is also the one of Mathlib.

% formalisation-note

These results are formalised in Mathlib. The maximum modulus principle and the Schwarz lemma are in the files `Mathlib/Analysis/Complex/AbsMax.lean` and `Mathlib/Analysis/Complex/Schwarz.lean` by Yury Kudryashov, the open mapping theorem is in `Mathlib/Analysis/Complex/OpenMapping.lean` by Vincent Beffara, and the Borel–Carathéodory theorem is in `Mathlib/Analysis/Complex/BorelCaratheodory.lean` by Maksym Radziwill. The isolated zeros of analytic functions and the identity theorem are in the folder `Mathlib/Analysis/Analytic`, by Vincent Beffara, Stefan Kebekus, and Sébastien Gouëzel. The maximum modulus principle is proved there for functions on an arbitrary complex normed space, and a condition on a neighbourhood of a point is expressed by a filter.
