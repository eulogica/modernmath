(sec-maximum-modulus-principle)=
# The maximum modulus principle

The maximum modulus principle says that the absolute value of a nonconstant holomorphic function on a connected open set has no maximum. On a bounded set the values inside are therefore controlled by the values on the boundary. For instance, the function $e^z$ on the closed unit disc satisfies $|e^z|=e^{\operatorname{Re}z}\le e$, and it has the absolute value $e$ only at the boundary point $z=1$. The principle rests on the identity theorem: if a holomorphic function on a connected open set is not identically zero, then its zeros have no accumulation point in this set. Consequences of the principle are the open mapping theorem and a bound for a holomorphic function in terms of its real part.

This page contains:

* the order of a zero ({prf:ref}`def-order-of-zero`), the corresponding factorisation ({prf:ref}`prop-zero-factorisation`), and the order of a product ({prf:ref}`cor-order-of-product`);
* the identity theorem ({prf:ref}`thm-identity-theorem`);
* the maximum modulus principle ({prf:ref}`thm-maximum-modulus`), its form for bounded open sets ({prf:ref}`cor-maximum-modulus-boundary`), and the minimum modulus principle ({prf:ref}`cor-minimum-modulus`);
* the open mapping theorem ({prf:ref}`thm-open-mapping-holomorphic`), with an estimate of the image of a disc ({prf:ref}`lem-image-of-disc`), and functions with constant real part ({prf:ref}`cor-constant-real-part`);
* the Borel–Carathéodory theorem ({prf:ref}`thm-borel-caratheodory`).

**Conventions.** The conventions of [](#sec-holomorphic-functions) are in force: $U$ is an open subset of $\mathbb{C}$, $E$ is a complex Banach space, of which $E=\mathbb{C}$ is the main case, and $B(c,R)$ and $\overline B(c,R)$ are the open and the closed disc. A holomorphic function has derivatives of all orders ({prf:ref}`thm-holomorphic-analytic`), and we use this without further mention.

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
1. Let $E=\mathbb{C}$, or more generally let $E$ be *strictly convex*, that is, let $\|x+y\|<2\|x\|$ for all $x\ne y$ in $E$ with $\|x\|=\|y\|$. Then $f$ is constant near $c$ in (1), and $f$ is constant on $U$ in (2).

:::

:::{prf:proof}
Let $\rho>0$ with $B(c,\rho)\subseteq U$ and $\|f(z)\|\le\|f(c)\|$ for all $z\in B(c,\rho)$. By {prf:ref}`cor-norming-functionals` there is $T\in E^*$ with $\|T\|\le1$ and $T(f(c))=\|f(c)\|$. The function $h=T\circ f$ is holomorphic by {prf:ref}`prop-holomorphic-rules`(4), and for $z\in B(c,\rho)$ we have $|h(z)|\le\|f(z)\|\le\|f(c)\|=h(c)$. For $0<r<\rho$ the real part of the equation of {prf:ref}`cor-holomorphic-mean-value` gives
$$
\int_0^{2\pi}\bigl(h(c)-\operatorname{Re}h(c+re^{it})\bigr)\,dt=0.
$$
The integrand is continuous and nowhere negative, so it is $0$. Hence $\operatorname{Re}h(z)=h(c)\ge|h(z)|$ and therefore $h(z)=h(c)$ for all $z\in B(c,\rho)$.

(1) For $z\in B(c,\rho)$ we get $\|f(c)\|=h(c)=h(z)\le\|f(z)\|\le\|f(c)\|$.

(2) The set $\{z\in U:\|f(z)\|=\|f(c)\|\}$ is closed in $U$ and contains $c$. At each of its points $\|f\|$ has a maximum over $U$, so it is open by (1). Since $U$ is connected, it is equal to $U$.

(3) The space $\mathbb{C}$ is strictly convex, because $|x+y|^2+|x-y|^2=2|x|^2+2|y|^2$. Let $E$ be strictly convex and $z\in B(c,\rho)$. Then $\|f(z)\|=\|f(c)\|$, and
$$
2\|f(c)\|=h(z)+h(c)=T(f(z)+f(c))\le\|f(z)+f(c)\|\le2\|f(c)\|.
$$
So $f(z)=f(c)$. If $U$ is connected, then $f-f(c)$ is $0$ on $U$ by {prf:ref}`thm-identity-theorem`.
:::

Every Hilbert space is strictly convex, by the parallelogram law ({prf:ref}`prop-parallelogram-law`). Without strict convexity $f$ need not be constant: for $E=\mathbb{C}^2$ with the norm $\max(|x|,|y|)$ the function $f(z)=(1,z)$ on the open unit disc is holomorphic with $\|f(z)\|=1$ for all $z$.

:::{prf:corollary} Maximum modulus principle for bounded sets
:label: cor-maximum-modulus-boundary

Let $U$ be bounded and not empty, with closure $\overline U$ and boundary $\partial U$, and let $f\colon\overline U\to E$ be a continuous function that is holomorphic on $U$.

1. There is $z_0\in\partial U$ with $\|f(z)\|\le\|f(z_0)\|$ for all $z\in\overline U$.
1. If $g\colon\overline U\to E$ is another continuous function that is holomorphic on $U$, and $f=g$ on $\partial U$, then $f=g$ on $\overline U$.

:::

:::{prf:proof}
(1) The set $\overline U$ is compact ({prf:ref}`thm-heine-borel`(3)), so $\|f\|$ has a maximum $M$ on $\overline U$ ({prf:ref}`thm-extreme-values`), and the set $A=\{z\in\overline U:\|f(z)\|=M\}$ is compact and not empty. Let $z_0$ be a point of $A$ with the largest real part. If $z_0\in U$, then $\|f\|=M$ on a disc with centre $z_0$ by {prf:ref}`thm-maximum-modulus`(1). This disc contains points with a larger real part, a contradiction. So $z_0\in\partial U$.

(2) By (1) the maximum of $\|f-g\|$ is $0$.
:::

For unbounded sets the corollary is false: the function $e^z$ on the half-plane $\{z:\operatorname{Re}z>0\}$ has absolute value $1$ on the boundary, and it is unbounded. The theorems of [](#sec-phragmen-lindelof-principle) replace the corollary in this case.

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

The number $\frac\varepsilon2$ is not the best possible: counting zeros shows that $f$ takes every value $w$ with $|w-f(c)|<\varepsilon$ on $B(c,r)$. The lemma is enough for the next theorem.

:::{prf:theorem} Open mapping theorem for holomorphic functions
:label: thm-open-mapping-holomorphic

Let $U$ be connected, and let $f\colon U\to\mathbb{C}$ be a holomorphic function that is not constant. Then $f(V)$ is open in $\mathbb{C}$ for every open subset $V$ of $U$.
:::

:::{prf:proof}
Let $c\in V$. The function $f-f(c)$ is not identically $0$, so its order at $c$ is finite by {prf:ref}`thm-identity-theorem`. By {prf:ref}`prop-zero-factorisation`(2) there is $r>0$ such that $\overline B(c,r)\subseteq V$ and $f(z)\ne f(c)$ for $0<|z-c|\le r$. The continuous function $|f-f(c)|$ has a minimum $\varepsilon>0$ on the circle $|z-c|=r$ ({prf:ref}`thm-heine-borel`(3) and {prf:ref}`thm-extreme-values`). By {prf:ref}`lem-image-of-disc` the set $f(V)$ contains the disc $B(f(c),\frac\varepsilon2)$.
:::

The theorem has no analogue for differentiable functions of a real variable: the function $x\mapsto x^2$ maps $(-1,1)$ to $[0,1)$. It should not be confused with the open mapping theorem for linear maps between Banach spaces ({prf:ref}`thm-open-mapping`).

:::{prf:corollary} Functions with constant real part
:label: cor-constant-real-part

Let $U$ be connected, and let $f\colon U\to\mathbb{C}$ be holomorphic. If one of the functions $\operatorname{Re}f$, $\operatorname{Im}f$, and $|f|$ is constant, then $f$ is constant.
:::

:::{prf:proof}
We can assume that $U$ is not empty. The set $f(U)$ is contained in a line or in a circle or in $\{0\}$, so it is not open. The claim follows from {prf:ref}`thm-open-mapping-holomorphic`.
:::

## The Borel–Carathéodory theorem

The next theorem bounds a holomorphic function in terms of an upper bound for its real part. The proof uses the Schwarz lemma for discs, which is another consequence of the maximum modulus principle.

:::{prf:theorem} Borel–Carathéodory theorem
:label: thm-borel-caratheodory

Let $f\colon B(0,R)\to\mathbb{C}$ be holomorphic, and let $M>0$ with $\operatorname{Re}f(z)\le M$ for all $z\in B(0,R)$.

1. If $f(0)=0$, then $|f(z)|\le\dfrac{2M|z|}{R-|z|}$ for all $z\in B(0,R)$.
1. In general $|f(z)|\le\dfrac{2M|z|}{R-|z|}+\dfrac{R+|z|}{R-|z|}\,|f(0)|$ for all $z\in B(0,R)$.

:::

:::{prf:proof}
(1) Let $w=f(z)$. Since $\operatorname{Re}w\le M$, we have $|2M-w|^2-|w|^2=4M^2-4M\operatorname{Re}w\ge0$ and $2M-w\ne0$. So $h=\frac f{2M-f}$ is a holomorphic function on $B(0,R)$ with $|h|\le1$ and $h(0)=0$. By {prf:ref}`cor-schwarz-lemma-discs`, applied to $h$ on $B(0,R)$ with $R_1=R$ and $R_2=1$, we have $|h(z)|\le\frac{|z|}R<1$. From $f=\frac{2Mh}{1+h}$ we get
$$
|f(z)|\le\frac{2M|h(z)|}{1-|h(z)|}\le\frac{2M|z|}{R-|z|}.
$$

(2) The function $f-f(0)$ has real part at most $M+|f(0)|$. By (1)
$$
|f(z)|\le|f(0)|+\frac{2(M+|f(0)|)|z|}{R-|z|}=\frac{2M|z|}{R-|z|}+\frac{R+|z|}{R-|z|}\,|f(0)|.
$$
:::

% history

Riemann's dissertation of 1851 contains early forms of the theorems of this page. He proves that a
function of a complex variable that is constant along a line is constant everywhere, and he
describes the values of a nonconstant function as a surface that is spread over the plane without
folds (Article 15 of {cite}`Riemann1851`). For the real part $u$ of such a function, which
satisfies the equation $\partial_x^2u+\partial_y^2u=0$, he shows that $u$ has neither a maximum
nor a minimum at an interior point if it is not constant (Article 11 of {cite}`Riemann1851`). In
1908 Phragmén and Lindelöf recall the maximum modulus principle for a connected region as a
principle whose role in analysis is known (p. 381 of {cite}`PhragmenLindelof1908`).

In a paper of 1897 on the zeros of entire functions, Borel bounds the coefficients of an entire
function by the largest value of its real part on a circle, and he deduces a bound for the
negative of the real part on smaller circles (pp. 365–366 of {cite}`Borel1897`). In his handbook
of 1909 Landau proves an inequality almost like the one of {prf:ref}`thm-borel-caratheodory` (§73,
pp. 299–301 of {cite}`Landau1909`). He attributes it to Carathéodory, who had communicated it to
him in a letter, and he says that Hadamard had worked with a less sharp estimate (p. 894 of
{cite}`Landau1909`). In his book of 1916 he gives a weaker form, also as a lemma of Carathéodory,
and refers to a letter of 1905 (p. 89 of {cite}`Landau1916`). If $f(0)=0$, his proof of 1909 uses
the function $h=\frac f{f-2M}$ with $|h|\le1$, and the bound $\frac1R$ for $\frac{|h(z)|}{|z|}$
passes from the circle $|z|=R$ to the smaller circles (pp. 300–301 of {cite}`Landau1909`). The
proof given here uses the function $-h$ and the Schwarz lemma, as in Mathlib.

The proofs of the identity theorem and of the maximum modulus principle follow the textbook of
Lebl {cite:p}`Lebl2026`, who treats complex-valued functions. He proves the open mapping theorem
by Rouché's theorem (Theorems 5.4.2 and 5.5.1 of {cite}`Lebl2026`). Here it follows from the
maximum modulus principle, as in Mathlib.

% formalisation-note

These results are formalised in Mathlib. The maximum modulus principle is in the file `Mathlib/Analysis/Complex/AbsMax.lean` by Yury Kudryashov, the open mapping theorem is in `Mathlib/Analysis/Complex/OpenMapping.lean` by Vincent Beffara, and the Borel–Carathéodory theorem is in `Mathlib/Analysis/Complex/BorelCaratheodory.lean` by Maksym Radziwill. The isolated zeros of analytic functions and the identity theorem are in the folder `Mathlib/Analysis/Analytic`, by Vincent Beffara, Stefan Kebekus, and Sébastien Gouëzel. Mathlib proves the maximum modulus principle for functions on an arbitrary complex normed space, and it expresses conditions on a neighbourhood of a point by filters. The factorisation of {prf:ref}`prop-zero-factorisation` is in Mathlib near the zero; with a factor that is holomorphic on the whole open set, it is in Tau Ceti, in the file `TauCeti/Analysis/Analytic/ExtractZeros.lean` by the Tau Ceti contributors.
