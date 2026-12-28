(sec-unique-ergodicity)=
# Unique ergodicity

A measurable map of a space into itself is uniquely ergodic if it has exactly one invariant probability measure. If moreover the space is
compact and metrizable and the map is continuous, then the averages of every continuous function along the orbits converge uniformly to the
integral of the function for this measure. For example, let $\alpha$ be an irrational number. The rotation of the circle by $\alpha$ full
turns is uniquely ergodic, and its invariant measure is the normalised arc length. It follows that the fractional parts of the numbers
$0,\alpha,2\alpha,3\alpha,\dots$ are uniformly distributed: the share of the first $n$ of them that lie in a given interval of $[0,1)$
converges to the length of the interval as $n\to\infty$.

This page contains, as its main results, the theorem that the averages of a continuous function along the orbits of a continuous map of a
compact Hausdorff space converge uniformly to a constant if and only if all invariant regular probability measures give the function the
same integral ({prf:ref}`thm-averages-with-a-constant-limit`); the characterisation of the uniquely ergodic continuous maps of compact
metrizable spaces by uniform convergence ({prf:ref}`thm-unique-ergodicity-and-uniform-convergence`); the theorem that such a map is minimal
on the support of its measure ({prf:ref}`thm-minimality-of-uniquely-ergodic-maps`); the unique ergodicity of the rotation of a compact
metrizable group by an element with dense powers ({prf:ref}`thm-rotations-with-dense-powers`), and in particular of the irrational rotations
of the circle ({prf:ref}`cor-irrational-rotations-are-uniquely-ergodic`), with the equidistribution theorem
({prf:ref}`thm-equidistribution-of-multiples` and {prf:ref}`cor-equidistribution-in-arcs`); and Furstenberg's theorem that a group extension
of a uniquely ergodic map is uniquely ergodic if the product of the invariant measure and the Haar measure is ergodic for it
({prf:ref}`thm-furstenberg-group-extensions`), with the unique ergodicity of the maps $(u,v)\mapsto(u+a,v+bu+s)$ of the torus for an element
$a$ of infinite order, an integer $b\neq0$, and every $s\in\mathbb{T}$ ({prf:ref}`thm-uniquely-ergodic-maps-of-the-torus`) and the
equidistribution of the numbers $k^2\alpha+k\beta+\gamma$ for irrational $\alpha$ ({prf:ref}`thm-equidistribution-of-squares`).

It also contains the definition of uniquely ergodic, minimal, and strictly ergodic maps ({prf:ref}`def-uniquely-ergodic-map`); the
ergodicity of the unique invariant measure ({prf:ref}`prop-unique-invariant-measure-is-ergodic`); and, for continuous maps of compact
metrizable spaces, a characterisation of unique ergodicity by generic points ({prf:ref}`cor-unique-ergodicity-and-generic-points`), the
frequencies of the visits of the orbits to open sets, closed sets, and sets with a null frontier
({prf:ref}`prop-visits-of-uniquely-ergodic-maps`), and examples of maps that are uniquely ergodic and not minimal, or not uniquely ergodic
({prf:ref}`ex-uniquely-ergodic-maps`).

**Conventions.** The conventions are those of [](#sec-invariant-measures-of-continuous-maps) and
[](#sec-ergodic-measures-ergodic-decomposition). In particular $\mathbb{N}=\{0,1,2,\dots\}$, $\mathcal{P}(X)$ is the set of the probability
measures on $X$, $\mathcal{P}_T(X)$ is the set of the invariant ones for a measurable map $T$, and $\mathcal{P}^{\mathrm{r}}_T(X)$ is the
set of the regular invariant ones for a continuous map $T$ of a compact Hausdorff space. The Birkhoff averages of a function $f$ are written
$A_nf$, and $A_n1_A(x)=\frac1n\big|\{k\in\mathbb{N}:k<n,\ T^k(x)\in A\}\big|$ is the share of the first $n$ points of the orbit of $x$ that
lie in $A$. The frontier of a set $A$ is $\partial A$. If $X$ and $Y$ are compact metrizable spaces, then the Borel sets of $X\times Y$ are
the members of the product of the two $\sigma$-algebras of Borel sets ({prf:ref}`prop-borel-sets-of-products`(2)). The notation for the
circle is that of [](#sec-circle-group): $\pi_p\colon\mathbb{R}\to\mathbb{T}_p$ is the projection onto
$\mathbb{T}_p=\mathbb{R}/p\mathbb{Z}$, and $\pi\colon\mathbb{R}\to\mathbb{T}$ is the one for $p=1$. The rotation $v\mapsto v+u$ of
$\mathbb{T}_p$ is $R_u$; it is irrational if $u$ has infinite order, and rational otherwise ({prf:ref}`def-circle-rotation`).

(sec-ue-uniform-convergence)=
## Uniform convergence of averages

For an invariant probability measure the averages of an integrable function along the orbits converge at almost every point. If a continuous
map of a compact metrizable space has only one such measure, then the averages of every continuous function converge at every point.

:::{prf:definition} Uniquely ergodic, minimal, and strictly ergodic maps
:label: def-uniquely-ergodic-map

1. A measurable map $T\colon X\to X$ of a measurable space $X$ is *uniquely ergodic* if it has exactly one invariant probability measure,
   that is, if the set $\mathcal{P}_T(X)$ has exactly one element.
1. A continuous map $T\colon X\to X$ of a topological space is *minimal* if the action of the additive monoid $\mathbb{N}$ on $X$ by the
   maps $T^n$ is minimal ({prf:ref}`def-minimal-action`), that is, if for every point $x\in X$ the forward orbit $\{T^n(x):n\in\mathbb{N}\}$
   is dense in $X$.
1. A continuous map of a nonempty compact metrizable space into itself is *strictly ergodic* if it is uniquely ergodic and minimal.
:::

If $X$ is a compact Hausdorff space that is not metrizable, a continuous map $T$ is often called uniquely ergodic if it has exactly one
regular invariant probability measure. The strictly ergodic maps are also described as the uniquely ergodic ones whose invariant measure is
strictly positive; by {prf:ref}`thm-minimality-of-uniquely-ergodic-maps`(2) this is the same.

:::{prf:proposition} The unique invariant measure is ergodic
:label: prop-unique-invariant-measure-is-ergodic

Let $T\colon X\to X$ be a uniquely ergodic map of a measurable space, and let $\mu$ be its invariant probability measure. Then $\mu$ is
ergodic for $T$.
:::

:::{prf:proof}
The measure $\mu$ is the only element of the convex set $\mathcal{P}_T(X)$, and so it is an extreme point of this set. The claim follows
from {prf:ref}`thm-ergodic-measures-are-extreme-points`.
:::

If $X$ is a standard Borel space, then conversely a measurable map with exactly one ergodic probability measure is uniquely ergodic, because
every invariant probability measure is a mixture of ergodic ones ({prf:ref}`thm-mixtures-of-ergodic-measures`).

For a single continuous function the uniform convergence of the averages can be read off the invariant measures.

:::{prf:theorem} Averages with a constant limit
:label: thm-averages-with-a-constant-limit

Let $X$ be a nonempty compact Hausdorff space, let $T\colon X\to X$ be continuous, let $f\colon X\to\mathbb{R}$ be a continuous function,
and let $c\in\mathbb{R}$. The following are equivalent:

- (a) $A_nf\to c$ uniformly on $X$ as $n\to\infty$;
- (b) $\int f\,d\mu=c$ for every $\mu\in\mathcal{P}^{\mathrm{r}}_T(X)$;
- (c) $\int f\,d\mu=c$ for every $\mu\in\mathcal{P}^{\mathrm{r}}_T(X)$ that is ergodic for $T$.
:::

:::{prf:proof}
By {prf:ref}`thm-maximal-orbit-averages` for the functions $f$ and $-f$ the numbers $\max_xA_nf(x)$ converge to the maximum $M$ of
$\int f\,d\mu$ for $\mu\in\mathcal{P}^{\mathrm{r}}_T(X)$, and the numbers $\min_xA_nf(x)$ converge to the minimum $m$ of these integrals.
The condition (a) says that both sequences converge to $c$, that is, $M=m=c$, and this is (b). By {prf:ref}`cor-maximising-ergodic-measures`
for $f$ and $-f$ there are ergodic measures in $\mathcal{P}^{\mathrm{r}}_T(X)$ for which the integral of $f$ is $M$ and $m$. So (c) implies
$M=m=c$ as well. The condition (c) is a part of (b).
:::

:::{prf:theorem} Unique ergodicity and uniform convergence
:label: thm-unique-ergodicity-and-uniform-convergence

Let $X$ be a nonempty compact metrizable space, and let $T\colon X\to X$ be continuous. Then $T$ is uniquely ergodic if and only if for
every continuous function $f\colon X\to\mathbb{R}$ the averages $A_nf$ converge uniformly on $X$ to a constant as $n\to\infty$. If $T$ is
uniquely ergodic and $\mu$ is its invariant probability measure, then this constant is $\int f\,d\mu$.
:::

:::{prf:proof}
We have $\mathcal{P}^{\mathrm{r}}_T(X)=\mathcal{P}_T(X)$ by {prf:ref}`thm-set-of-regular-invariant-measures`, and this set is not empty by
{prf:ref}`thm-krylov-bogolyubov`. If $T$ is uniquely ergodic, then the condition (b) of {prf:ref}`thm-averages-with-a-constant-limit` holds
for every $f$ with $c=\int f\,d\mu$. Conversely let the averages of every continuous function converge uniformly to a constant, and let
$\mu,\nu\in\mathcal{P}_T(X)$. By {prf:ref}`thm-averages-with-a-constant-limit` we have $\int f\,d\mu=\int f\,d\nu$ for every continuous $f$,
and so $\mu=\nu$ ({prf:ref}`thm-measures-determined-by-continuous-functions`(1)).
:::

With the Riesz–Markov–Kakutani theorem ({prf:ref}`thm-riesz-markov-kakutani`) in the place of
{prf:ref}`thm-measures-determined-by-continuous-functions` the same argument shows that a continuous map of a nonempty compact Hausdorff
space has exactly one regular invariant probability measure if and only if the averages of every continuous function converge uniformly to a
constant. It is enough to have the uniform convergence to constants for the functions in a set whose linear span is dense in
$C(X,\mathbb{R})$, since $|A_nf-A_ng|\leq\sup|f-g|$ for all $f$ and $g$. The corresponding theorem for flows is
{prf:ref}`thm-unique-ergodicity-of-flows`.

Convergence at every point to a constant is also enough, if it holds for every continuous function.

:::{prf:corollary} Unique ergodicity and generic points
:label: cor-unique-ergodicity-and-generic-points

Let $X$ be a nonempty compact metrizable space, and let $T\colon X\to X$ be continuous. The following are equivalent:

- (a) $T$ is uniquely ergodic;
- (b) there is a measure $\mu\in\mathcal{P}(X)$ such that every point of $X$ is generic for $\mu$;
- (c) for every continuous function $f\colon X\to\mathbb{R}$ the averages $A_nf(x)$ converge at every point $x\in X$, and the limit does not
  depend on $x$.
:::

:::{prf:proof}
By {prf:ref}`thm-unique-ergodicity-and-uniform-convergence` (a) implies (c). Let (c) hold, and let $I(f)$ be the limit for $f$. Then $I$ is
a positive linear functional on $C(X,\mathbb{R})$ with $I(1)=1$, and so there is a measure $\mu\in\mathcal{P}(X)$ with $I(f)=\int f\,d\mu$
for every $f$ ({prf:ref}`thm-riesz-markov-kakutani`). This is (b). Let (b) hold, and let $\nu\in\mathcal{P}_T(X)$. For a continuous function
$f$ we have $A_nf\to\int f\,d\mu$ at every point, and $|A_nf|\leq\sup|f|$. So

$$
\int f\,d\nu=\int A_nf\,d\nu\to\int\Big(\int f\,d\mu\Big)d\nu=\int f\,d\mu
$$

by {prf:ref}`prop-integrals-of-birkhoff-averages`(1) and dominated convergence. Hence $\nu=\mu$
({prf:ref}`thm-measures-determined-by-continuous-functions`(1)). There is an invariant probability measure by
{prf:ref}`thm-krylov-bogolyubov`, and so $T$ is uniquely ergodic.
:::

The convergence extends to indicator functions, as far as they can be approximated by continuous functions.

:::{prf:proposition} Visits to a set
:label: prop-visits-of-uniquely-ergodic-maps

Let $T\colon X\to X$ be a continuous and uniquely ergodic map of a compact metrizable space, and let $\mu$ be its invariant probability
measure.

1. If $U\subseteq X$ is open, then $\liminf_{n\to\infty}\,\inf_{x\in X}A_n1_U(x)\geq\mu(U)$. If $F\subseteq X$ is closed, then
   $\limsup_{n\to\infty}\,\sup_{x\in X}A_n1_F(x)\leq\mu(F)$.
1. If $A\subseteq X$ is a Borel set with $\mu(\partial A)=0$, then

   $$
   \frac1n\big|\{k\in\mathbb{N}:k<n,\ T^k(x)\in A\}\big|\to\mu(A)\qquad\text{as }n\to\infty,
   $$

   uniformly for $x\in X$.
:::

:::{prf:proof}
(1) Let $d$ be a metric that defines the topology of $X$. If $U\neq X$, let $g_m(x)=\min(1,m\,d(x,X\setminus U))$ for $m\geq1$, and let
$g_m=1$ if $U=X$. These functions are continuous, and they increase to $1_U$. For every $m$ we have $A_n1_U\geq A_ng_m$, and the right side
converges uniformly to $\int g_m\,d\mu$ by {prf:ref}`thm-unique-ergodicity-and-uniform-convergence`. So the lower limit is at least
$\int g_m\,d\mu$, and these numbers converge to $\mu(U)$ as $m\to\infty$ ({prf:ref}`thm-integral-monotone-convergence`). The statement for a
closed set $F$ follows from the one for $X\setminus F$, since $A_n1_F=1-A_n1_{X\setminus F}$.

(2) Let $U$ be the interior and $F$ the closure of $A$. Then $\mu(U)=\mu(A)=\mu(F)$ and $A_n1_U\leq A_n1_A\leq A_n1_F$, and the claim
follows from (1).
:::

The condition on the frontier cannot be omitted. The forward orbit of a point under an irrational rotation is a countable set and hence a
null set, but the point stays in it all the time ({prf:ref}`ex-pointwise-ergodic-theorem`(3)).

(sec-ue-minimality)=
## Unique ergodicity and minimality

A uniquely ergodic continuous map need not be minimal, but every orbit comes arbitrarily close to every point of the support of the
invariant measure.

:::{prf:theorem} Minimality of uniquely ergodic maps
:label: thm-minimality-of-uniquely-ergodic-maps

Let $T\colon X\to X$ be a continuous and uniquely ergodic map of a compact metrizable space, let $\mu$ be its invariant probability measure,
and let $S$ be the support of $\mu$.

1. Every nonempty closed set $F\subseteq X$ with $T(F)\subseteq F$ contains $S$. We have $T(S)=S$, and the restriction of $T$ to $S$ is
   strictly ergodic.
1. The map $T$ is minimal, and hence strictly ergodic, if and only if $S=X$, that is, if and only if $\mu$ is strictly positive.
:::

:::{prf:proof}
(1) The set $F$ is compact. By {prf:ref}`cor-invariant-measures-on-compact-invariant-sets` there is a measure in $\mathcal{P}_T(X)$ for
which $F$ has measure one, and this measure is $\mu$. So $S\subseteq F$ by {prf:ref}`prop-support-of-invariant-measures`(1); the measure
$\mu$ is regular, because $X$ is a compact metrizable space ({prf:ref}`thm-regularity-metrizable`(2)). By part (2) of the same proposition
$T(S)=S$, and $S$ is a nonempty compact set. The restriction $T_S$ of $T$ to $S$ has an invariant probability measure
({prf:ref}`thm-krylov-bogolyubov`). If $\nu$ is one, then its image under the inclusion $S\to X$ is in $\mathcal{P}_T(X)$
({prf:ref}`prop-images-of-invariant-measures`), and so it is $\mu$. Hence $\nu(B)=\mu(B)$ for every Borel set $B\subseteq S$, and $T_S$ is
uniquely ergodic. A nonempty closed subset of $S$ that $T$ maps into itself is equal to $S$ by the first claim. So $T_S$ is minimal by
{prf:ref}`prop-minimal-action`(3).

(2) If $S=X$, then $T$ is minimal by (1). If $T$ is minimal, then the nonempty closed set $S$, which $T$ maps into itself, is equal to $X$
({prf:ref}`prop-minimal-action`(2)). A measure is strictly positive if and only if its support is the whole space
({prf:ref}`prop-strictly-positive-measures`).
:::

So a uniquely ergodic continuous map of a compact metrizable space has exactly one minimal closed set, the support of its measure. If the
map is strictly ergodic, then every orbit visits every nonempty open set $U$ with a positive frequency, by
{prf:ref}`prop-visits-of-uniquely-ergodic-maps`(1), and the lower bound $\mu(U)$ for the lower limit of the frequencies is the same for all
orbits.

A minimal homeomorphism of a compact metrizable space need not be uniquely ergodic. There are such maps of $\mathbb{T}\times\mathbb{T}$ that
have the form $(u,v)\mapsto(u+a,v+g(u))$ with a continuous map $g\colon\mathbb{T}\to\mathbb{T}$ and preserve the Haar measure; this is
stated here without proof.

(sec-ue-rotations)=
## Rotations of compact groups

An element of a topological group whose powers are dense in the group is called a topological generator of the group, and a group with such
an element is monothetic (see [](#sec-bohr-recurrence)). The rotation of a compact metrizable group by a topological generator has only one
invariant probability measure.

:::{prf:theorem} Rotations with dense powers
:label: thm-rotations-with-dense-powers

Let $G$ be a compact metrizable topological group, and let $a\in G$ be an element for which the set $\{a^m:m\in\mathbb{Z}\}$ is dense in
$G$. The map $x\mapsto ax$ of $G$ is uniquely ergodic, and its invariant probability measure is the Haar measure $\lambda_G$ with
$\lambda_G(G)=1$.
:::

:::{prf:proof}
The measure $\lambda_G$ is invariant under all left translations. Let $\mu$ be a probability measure on $G$ that is invariant under the map
$L(x)=ax$, and let $f\colon G\to\mathbb{R}$ be continuous. The function $F(g)=\int f(gx)\,d\mu(x)$ on $G$ is continuous: if $g_j\to g$, then
$f(g_jx)\to f(gx)$ for every $x$, and $F(g_j)\to F(g)$ by dominated convergence. The maps $L^m(x)=a^mx$ with $m\in\mathbb{Z}$ preserve $\mu$
({prf:ref}`prop-rules-for-measure-preserving-maps`(1) and (4)), and so $F(a^m)=\int f\,d\mu=F(e)$. So $F$ is constant on a dense set, and
hence it is constant ({prf:ref}`prop-coincidence-set`(2)). This means that $\int f(gx)\,d\mu(x)=\int f\,d\mu$ for every $g\in G$ and every
continuous function $f$. By {prf:ref}`thm-measures-determined-by-continuous-functions`(1) the measure $\mu$ is invariant under every left
translation. It is regular ({prf:ref}`thm-regularity-metrizable`(2)) and $\mu(G)=1$, and so it is a left Haar measure and equal to
$\lambda_G$ by {prf:ref}`prop-haar-measure-compact-abelian`(2).
:::

The map is even strictly ergodic, since $\lambda_G$ is strictly positive ({prf:ref}`prop-haar-measure-properties`(1) and
{prf:ref}`thm-minimality-of-uniquely-ergodic-maps`(2)). Conversely, let the map $x\mapsto ax$ of a compact metrizable group $G$ be uniquely
ergodic. Its invariant measure is $\lambda_G$, and so the map is minimal for the same reason. In particular $\{a^n:n\in\mathbb{N}\}$, the
orbit of the neutral element, is dense in $G$. So $a$ is a topological generator of $G$, and $G$ is abelian.

The topological generators of the circle are its elements of infinite order. The forward orbits of an irrational rotation are dense
({prf:ref}`thm-dense-or-finite-orbits`), and no closed set other than the empty set and the whole circle is mapped into itself
({prf:ref}`thm-closed-invariant-sets-of-irrational-rotations`). Unique ergodicity says more: it gives the frequencies with which the orbits
visit the arcs.

:::{prf:corollary} Irrational rotations are uniquely ergodic
:label: cor-irrational-rotations-are-uniquely-ergodic

Let $p>0$, let $u\in\mathbb{T}_p$ be an element of infinite order, and let $\lambda_p$ be the Haar measure on $\mathbb{T}_p$ with
$\lambda_p(\mathbb{T}_p)=1$. The irrational rotation $R_u$ of $\mathbb{T}_p$ is uniquely ergodic, and its invariant probability measure is
$\lambda_p$.
:::

:::{prf:proof}
The group $\mathbb{T}_p$ is compact and metrizable ({prf:ref}`thm-circle-topology`(2) and {prf:ref}`prop-circle-metric`(1)), and the
multiples of $u$ are dense in it ({prf:ref}`thm-dense-or-finite-orbits`). So the claim is {prf:ref}`thm-rotations-with-dense-powers`.
:::

Since an irrational rotation is also minimal, it is strictly ergodic. For the orbit of $0$ this gives the following theorem.

:::{prf:theorem} Equidistribution of multiples
:label: thm-equidistribution-of-multiples

Let $p>0$, let $u\in\mathbb{T}_p$ be an element of infinite order, and let $\lambda_p$ be the Haar measure on $\mathbb{T}_p$ with
$\lambda_p(\mathbb{T}_p)=1$. Then

$$
\frac1n\sum_{k=0}^{n-1}\delta_{ku}\to\lambda_p\qquad\text{weakly as }n\to\infty .
$$
:::

:::{prf:proof}
The space $\mathbb{T}_p$ is compact and metrizable ({prf:ref}`thm-circle-topology`(2) and {prf:ref}`prop-circle-metric`(1)), and the
rotation $R_u$ is uniquely ergodic with the invariant measure $\lambda_p$ ({prf:ref}`cor-irrational-rotations-are-uniquely-ergodic`). By
{prf:ref}`thm-unique-ergodicity-and-uniform-convergence` the averages of every continuous function converge to its integral for $\lambda_p$
at every point, that is, every point is generic for $\lambda_p$ and $R_u$. Since $R_u^k(0)=ku$
({prf:ref}`prop-rules-for-circle-rotations`(1)), the measures on the left side are the empirical measures of the orbit of $0$.
:::

For the circle $\mathbb{T}$ and an arbitrary starting point compare {prf:ref}`ex-pointwise-ergodic-theorem`(2). In terms of real numbers and
intervals the theorem has the following form. The convergence is uniform with respect to the point at which the sequence begins.

:::{prf:corollary} Equidistribution theorem
:label: cor-equidistribution-in-arcs

Let $\alpha$ be an irrational number, and let $J\subseteq[0,1)$ be an interval of length $\ell$. For $x\in\mathbb{R}$ and $k\in\mathbb{N}$
let $x_k=x+k\alpha$. Then

$$
\frac1n\big|\{k\in\mathbb{N}:k<n,\ x_k-\lfloor x_k\rfloor\in J\}\big|\to\ell\qquad\text{as }n\to\infty,
$$

uniformly for $x\in\mathbb{R}$.
:::

:::{prf:proof}
Let $\lambda$ be the Haar measure on $\mathbb{T}$ with $\lambda(\mathbb{T})=1$. The element $\pi(\alpha)$ has infinite order
({prf:ref}`prop-circle-torsion`(1)), and so the rotation $R=R_{\pi(\alpha)}$ is uniquely ergodic with the invariant measure $\lambda$
({prf:ref}`cor-irrational-rotations-are-uniquely-ergodic`). The set $A=\pi(J)$ has the measure $\ell$
({prf:ref}`prop-integrals-of-periodic-functions`(3)), and its frontier consists of at most two points ({prf:ref}`thm-circle-topology`(1) and
(3)). A point is a null set of $\lambda$, because all points have the same measure and $\mathbb{T}$ is infinite. We have
$R^k(\pi(x))=\pi(x_k)$ ({prf:ref}`prop-rules-for-circle-rotations`(1)), and by {prf:ref}`thm-circle-topology`(3) this point lies in $A$ if
and only if $x_k-\lfloor x_k\rfloor$ lies in $J$. The space $\mathbb{T}$ is compact and metrizable ({prf:ref}`thm-circle-topology`(2) and
{prf:ref}`prop-circle-metric`(1)). So the claim is {prf:ref}`prop-visits-of-uniquely-ergodic-maps`(2).
:::

(sec-ue-group-extensions)=
## Group extensions

Let $\varphi\colon Y\to G$ be a continuous map from a compact space to a compact group. If $S$ is a continuous map of $Y$ into itself, then
$T(y,g)=(S(y),\varphi(y)g)$ defines a continuous map of $Y\times G$ into itself, which is called a *group extension* of $S$. Unique
ergodicity passes from $S$ to $T$ if the natural invariant measure is ergodic.

:::{prf:theorem} Furstenberg's theorem on group extensions
:label: thm-furstenberg-group-extensions

Let $S\colon Y\to Y$ be a continuous and uniquely ergodic map of a compact metrizable space, and let $\nu$ be its invariant probability
measure. Let $G$ be a compact metrizable group with the Haar measure $\lambda_G$, $\lambda_G(G)=1$, let $\varphi\colon Y\to G$ be
continuous, and let $T\colon Y\times G\to Y\times G$ be the map $T(y,g)=(S(y),\varphi(y)g)$.

1. The measure $\nu\otimes\lambda_G$ is invariant under $T$.
1. If $\nu\otimes\lambda_G$ is ergodic for $T$, then $T$ is uniquely ergodic.
:::

:::{prf:proof}
Let $\kappa=\nu\otimes\lambda_G$. (1) For every $y$ the map $g\mapsto\varphi(y)g$ preserves $\lambda_G$, and $S$ preserves $\nu$. So $T$
preserves $\kappa$ by {prf:ref}`prop-skew-products`.

(2) Let $E$ be the set of the points of $Y\times G$ that are generic for $\kappa$ and $T$. It is a Borel set, because it consists of the
points $z$ with $A_nf(z)\to\int f\,d\kappa$ for every $f$ in a countable dense subset of $C(Y\times G,\mathbb{R})$
({prf:ref}`prop-separability-classical`(3)). By {prf:ref}`thm-generic-points-of-ergodic-measures` we have $\kappa(E)=1$.

For $h\in G$ let $R_h(y,g)=(y,gh)$. This homeomorphism commutes with $T$, and it preserves $\kappa$, because $\lambda_G$ is also invariant
under right translations ({prf:ref}`prop-haar-measure-compact-abelian`(1) and {prf:ref}`prop-rules-for-product-measures`(2)). If $z\in E$,
then $A_n^{*}\delta_{R_h(z)}=(R_h)_{*}(A_n^{*}\delta_z)\to(R_h)_{*}\kappa=\kappa$ ({prf:ref}`prop-images-weak-topology`(1)), and so
$R_h(z)\in E$. Hence $E=E_0\times G$ for a set $E_0\subseteq Y$. It is a Borel set, because it consists of the points $y$ with $(y,e)\in E$
for the neutral element $e$, and $\nu(E_0)=\kappa(E)=1$.

Let $\mu\in\mathcal{P}_T(Y\times G)$. The image of $\mu$ under the projection to $Y$ is invariant under $S$
({prf:ref}`prop-images-of-invariant-measures`), and so it is $\nu$. Hence $\mu(E)=\nu(E_0)=1$. For a continuous function $f$ on $Y\times G$
the averages $A_nf$ converge to $\int f\,d\kappa$ at every point of $E$, and so

$$
\int f\,d\mu=\int A_nf\,d\mu\to\int f\,d\kappa
$$

by dominated convergence. So $\mu=\kappa$ ({prf:ref}`thm-measures-determined-by-continuous-functions`(1)).
:::

Without the hypothesis of ergodicity the theorem fails ({prf:ref}`ex-uniquely-ergodic-maps`(4)). For the following group extensions of an
irrational rotation the ergodicity can be proved with Fourier coefficients.

:::{prf:theorem} Uniquely ergodic maps of the torus
:label: thm-uniquely-ergodic-maps-of-the-torus

Let $a\in\mathbb{T}$ be an element of infinite order, let $b\neq0$ be an integer, let $s\in\mathbb{T}$, and let $\lambda$ be the Haar
measure on $\mathbb{T}$ with $\lambda(\mathbb{T})=1$. The map $T(u,v)=(u+a,v+bu+s)$ of $\mathbb{T}\times\mathbb{T}$ into itself is uniquely
ergodic, and its invariant probability measure is $\lambda\otimes\lambda$.
:::

:::{prf:proof}
The rotation $R_a$ is uniquely ergodic with the invariant measure $\lambda$ ({prf:ref}`cor-irrational-rotations-are-uniquely-ergodic`), and
$T$ is its group extension by the map $\varphi(u)=bu+s$. By {prf:ref}`thm-furstenberg-group-extensions` the measure $\lambda\otimes\lambda$
is invariant, and it is enough to show that it is ergodic. So let $F$ be a bounded measurable real function on $\mathbb{T}\times\mathbb{T}$
with $F\circ T=F$; we show that it is constant almost everywhere ({prf:ref}`thm-ergodicity-and-invariant-functions`(3)).

For $n\in\mathbb{Z}$ let $e_n(\pi(x))=e^{2\pi inx}$. The functions $e_n$ form an orthonormal basis of $L^2(\lambda)$
({prf:ref}`ex-eigenvalues-on-the-circle`). The function $F_n(u)=\int F(u,v)\overline{e_n(v)}\,d\lambda(v)$ is bounded and measurable. Since
$\lambda$ is invariant under translations, the substitution $w=v+bu+s$ gives

$$
\begin{aligned}
F_n(u)&=\int F(u+a,v+bu+s)\,\overline{e_n(v)}\,d\lambda(v)\\
&=e_n(bu+s)\int F(u+a,w)\,\overline{e_n(w)}\,d\lambda(w)=e_n(bu+s)F_n(u+a)
\end{aligned}
$$

for every $u\in\mathbb{T}$. So $F_n(u+a)=\overline{e_n(s)}\,\overline{e_{bn}(u)}\,F_n(u)$. Let $c_k=\int F_n\overline{e_k}\,d\lambda$ for
$k\in\mathbb{Z}$. We multiply this equation by $\overline{e_k(u)}$ and integrate, and obtain $e_k(a)c_k=\overline{e_n(s)}\,c_{k+bn}$ for
every $k$.

Let $n\neq0$. Then $bn\neq0$, and $|c_k|=|c_{k+bn}|$ for every $k$. Since $\sum_k|c_k|^2<\infty$, all the numbers $c_k$ are $0$, and $F_n=0$
almost everywhere. Let $n=0$. Then $e_k(a)c_k=c_k$, and $e_k(a)\neq1$ for $k\neq0$ because $a$ has infinite order. So $c_k=0$ for $k\neq0$,
and $F_0$ is equal to $c_0$ almost everywhere. Hence for almost every $u$ the bounded function $v\mapsto F(u,v)-c_0$ is orthogonal to all
the functions $e_n$, and so it vanishes for almost every $v$. By Tonelli's theorem ({prf:ref}`thm-tonelli`) $F=c_0$ almost everywhere for
$\lambda\otimes\lambda$.
:::

For $b=0$ and $s=a$ the map is not uniquely ergodic ({prf:ref}`ex-uniquely-ergodic-maps`(4)). If $a=\pi(\alpha)$ for a real number $\alpha$,
then the second coordinates of the orbits of the map with $b=2$ and $s=a$ are the classes modulo one of the values of the quadratic
polynomials with the leading coefficient $\alpha$ at the natural numbers.

:::{prf:theorem} Equidistribution of quadratic polynomials
:label: thm-equidistribution-of-squares

Let $\alpha$ be an irrational number, and let $J\subseteq[0,1)$ be an interval of length $\ell$. For $\beta,\gamma\in\mathbb{R}$ and
$k\in\mathbb{N}$ let $y_k=k^2\alpha+k\beta+\gamma$. Then

$$
\frac1n\big|\{k\in\mathbb{N}:k<n,\ y_k-\lfloor y_k\rfloor\in J\}\big|\to\ell\qquad\text{as }n\to\infty,
$$

uniformly for $\beta,\gamma\in\mathbb{R}$.
:::

:::{prf:proof}
Let $\lambda$ be the Haar measure on $\mathbb{T}$ with $\lambda(\mathbb{T})=1$. The element $a=\pi(\alpha)$ has infinite order
({prf:ref}`prop-circle-torsion`(1)), and so the map $T(u,v)=(u+a,v+2u+a)$ of $\mathbb{T}\times\mathbb{T}$ into itself is uniquely ergodic
with the invariant measure $\lambda\otimes\lambda$ ({prf:ref}`thm-uniquely-ergodic-maps-of-the-torus`). By induction on $k$ we have
$T^k(u,v)=(u+ka,v+2ku+k^2a)$ for every $k\in\mathbb{N}$, since

$$
v+2ku+k^2a+2(u+ka)+a=v+2(k+1)u+(k+1)^2a .
$$

For $u=\pi(\frac\beta2)$ and $v=\pi(\gamma)$ the second coordinate of $T^k(u,v)$ is $\pi(y_k)$. So $y_k-\lfloor y_k\rfloor$ lies in $J$ if
and only if $T^k(u,v)$ lies in the set $A=\mathbb{T}\times\pi(J)$ ({prf:ref}`thm-circle-topology`(3)). The set $\pi(J)$ has the measure
$\ell$ ({prf:ref}`prop-integrals-of-periodic-functions`(3)). Its frontier has at most two points ({prf:ref}`thm-circle-topology`(1) and
(3)), and so it is a null set, because all points of $\mathbb{T}$ have the same measure. So $(\lambda\otimes\lambda)(A)=\ell$, and the
frontier of $A$, which is $\mathbb{T}\times\partial(\pi(J))$, is a null set. The claim is
{prf:ref}`prop-visits-of-uniquely-ergodic-maps`(2).
:::

In particular the fractional parts of the numbers $k^2\alpha$ are uniformly distributed in $[0,1)$.

(sec-ue-examples)=
## Examples

:::{prf:example} Maps that are or are not uniquely ergodic
:label: ex-uniquely-ergodic-maps

1. Let $X=\mathbb{Z}\cup\{\infty\}$ be the one-point compactification of the discrete space $\mathbb{Z}$, and let $T(k)=k+1$ for
   $k\in\mathbb{Z}$ and $T(\infty)=\infty$. This homeomorphism is uniquely ergodic with the invariant measure $\delta_\infty$, and it is not
   minimal.
1. Let $u\in\mathbb{T}$ be an element of finite order. The rational rotation $R_u$ is not uniquely ergodic.
1. Let $b\neq0$ be an integer. The map $v\mapsto bv$ of $\mathbb{T}$ is not uniquely ergodic.
1. Let $a\in\mathbb{T}$ be an element of infinite order. The irrational rotation $R=R_a$ is uniquely ergodic, but the map $R\times R$,
   $(u,v)\mapsto(R(u),R(v))$, of $\mathbb{T}\times\mathbb{T}$ is not.
:::

:::{prf:proof}
Let $\lambda$ be the Haar measure on $\mathbb{T}$ with $\lambda(\mathbb{T})=1$. All points of $\mathbb{T}$ are null sets for it.

(1) Let $\mu$ be an invariant probability measure. The set $\{k\}$ is the preimage of $\{k+1\}$ for every $k\in\mathbb{Z}$. So all these
sets have the same measure, which is $0$ because $\mu$ is finite, and $\mu(\{\infty\})=1$. The point $\infty$ is fixed, and so
$\delta_\infty$ is invariant, and the orbit of $\infty$ is not dense.

(2) The measure $\lambda$ is invariant. The point $0$ is periodic ({prf:ref}`thm-orbits-of-rational-rotations`(1)), and so the uniform
measure on its finite orbit is invariant as well ({prf:ref}`prop-ergodic-measures-with-atoms`(1)). It is different from $\lambda$.

(3) The measure $\lambda$ is invariant ({prf:ref}`ex-measure-preserving-maps`(2)), and so is $\delta_0$, because $0$ is a fixed point.

(4) The rotation $R$ is uniquely ergodic by {prf:ref}`cor-irrational-rotations-are-uniquely-ergodic`. The map $R\times R$ preserves
$\lambda\otimes\lambda$. It also preserves the image $\varrho$ of $\lambda$ under the map $v\mapsto(v,v)$, which takes $R$ to $R\times R$
({prf:ref}`prop-images-of-invariant-measures`). The diagonal $\{(v,v):v\in\mathbb{T}\}$ has the measure $1$ for $\varrho$ and the measure
$\int\lambda(\{u\})\,d\lambda(u)=0$ for $\lambda\otimes\lambda$. So the two measures are different.
:::

In (4) the map is the group extension of $R$ by the constant map with the value $a$. So by {prf:ref}`thm-furstenberg-group-extensions` the
measure $\lambda\otimes\lambda$ is not ergodic for it.

% history

The theorem on the uniform distribution of the multiples of an irrational number is older than the notion of an invariant measure of a map.
Weyl reports that it was proved in 1909 and 1910 by Bohl, by Sierpiński, and in a paper of Weyl's own, and that these proofs approximate the
irrational number by fractions (p. 316 of {cite}`Weyl1916`). We have not seen Sierpiński's paper. Bohl came to the theorem from the theory
of secular perturbations in astronomy. In Bohl's paper a thread with equidistant knots is wound around a circle of circumference one, and it
is shown that the share of the first $n$ knots that fall on a given arc converges to the length of the arc if the distance of the knots is
irrational, uniformly for all positions of the arc and of the thread (§ 8, p. 222 of {cite}`Bohl1909`). This is
{prf:ref}`cor-equidistribution-in-arcs`. Weyl's paper of 1910 uses the approximation by fractions to pass from rational to irrational
numbers in a limit formula for a series (pp. 406–407 of {cite}`Weyl1910`).

A note of Weyl of 1914 gave the proof with trigonometric sums: a sequence $\alpha_1,\alpha_2,\dots$ of real numbers is uniformly distributed
modulo one if the sums $\sum_{h=1}^ne^{2\pi im\alpha_h}$ are $o(n)$ for every integer $m\neq0$ (pp. 235–236 of {cite}`Weyl1914`). The note
also estimates the sums for a real polynomial with an irrational leading coefficient, uniformly in the other coefficients (Satz 1 with its
supplement, p. 237 of {cite}`Weyl1914`); for quadratic polynomials this gives the uniformity in {prf:ref}`thm-equidistribution-of-squares`.
It remarks that the estimate stays valid if the leading coefficient is rational and another one, different from the constant term, is
irrational (p. 237, note 3 of {cite}`Weyl1914`). It also says that Hardy and Littlewood had announced the uniform distribution of the
numbers $k^q\alpha$ in 1912, and in an addition that they had proved the estimate completely (pp. 237 and 244 of {cite}`Weyl1914`). The
paper of 1916 is the full account: the condition on the sums is also necessary (p. 315 of {cite}`Weyl1916`), and the estimate is stated for
all these polynomials, uniformly in the coefficients of lower degree than the highest irrational one (Satz 9 with its supplement, p. 326 of
{cite}`Weyl1916`). A proof for polynomials of degree two is, according to this paper, in an article of Hardy and Littlewood of 1914
{cite:p}`HardyLittlewood1914`, which we have not seen (p. 326 of {cite}`Weyl1916`).

The case of a single invariant measure was isolated by Kryloff and Bogoliouboff in their memoir of 1937. They speak of the strictly ergodic
case if a flow on a compact metric space has only one normalised invariant measure. They prove that the time averages of every continuous
function then converge at every point to its integral, and that the support of the measure is a minimal set (§ 2, Theorems XV and XVI, pp.
107–108 of {cite}`KryloffBogoliouboff1937`). As an example they give flows on the two-dimensional torus with an irrational rotation number
(p. 109 of {cite}`KryloffBogoliouboff1937`). Oxtoby's survey of 1952 calls a homeomorphism of a compact metric space uniquely ergodic if
there is only one normalised invariant measure. It proves that the averages of the continuous functions then converge uniformly, that this
property characterises these systems, and that there is only one minimal set ((5.1) to (5.3), pp. 123–124 of {cite}`Oxtoby1952`). A system
is called strictly ergodic there if the whole space is a single ergodic set (p. 123 of {cite}`Oxtoby1952`), that is, if it is uniquely
ergodic and minimal.

Furstenberg's paper of 1961 on the transformations of the torus calls strictly ergodic what is called uniquely ergodic here (pp. 574–575 of
{cite}`Furstenberg1961`). For a homeomorphism of a compact metric space it proves that the uniqueness of the invariant measure, the uniform
convergence of the averages of the continuous functions, and the genericity of every point are equivalent (Theorem 1.1, pp. 575–576 of
{cite}`Furstenberg1961`). The proof of its Lemma 2.1 contains {prf:ref}`thm-furstenberg-group-extensions` for extensions by the circle
group, with the argument by generic points that is given here; the lemma itself characterises unique ergodicity by a functional equation
(Lemma 2.1, pp. 578–579 of {cite}`Furstenberg1961`). The paper obtains from it uniquely ergodic maps of tori, among them those of
{prf:ref}`thm-uniquely-ergodic-maps-of-the-torus`, and a proof of Weyl's theorem on polynomials (Theorem 2.1, p. 581, and § 2.4, p. 583 of
{cite}`Furstenberg1961`). Furstenberg's book of 1981 has the theorem for all compact metrizable groups (Proposition 3.10, pp. 66–67 of
{cite}`Furstenberg1981`), and it deduces Weyl's theorem by induction on the dimension of a torus (Theorems 3.12 and 3.13, pp. 68–69 of
{cite}`Furstenberg1981`). The proofs of {prf:ref}`thm-uniquely-ergodic-maps-of-the-torus` and {prf:ref}`thm-equidistribution-of-squares`
follow this method in dimension two. The book of Eisner, Farkas, Haase, and Nagel has the theorem on group extensions for compact Hausdorff
spaces and all compact groups, with a proof that does not use generic points (Theorem 10.15 and Corollary 10.16, pp. 199–201 of
{cite}`EisnerFarkasHaaseNagel2015`), and Weyl's theorem on polynomials (Theorem 10.23, pp. 205–206 of {cite}`EisnerFarkasHaaseNagel2015`).
Walters names the paper of 1961 for a minimal homeomorphism of the torus that is not uniquely ergodic (p. 160 of {cite}`Walters1982`).

For continuous maps of compact metrizable spaces, which need not be invertible, the book of Walters has
{prf:ref}`thm-unique-ergodicity-and-uniform-convergence` and {prf:ref}`cor-unique-ergodicity-and-generic-points` (Theorem 6.19, pp. 160–161
of {cite}`Walters1982`). It has {prf:ref}`thm-minimality-of-uniquely-ergodic-maps`(2) for homeomorphisms (Theorem 6.17, p. 159 of
{cite}`Walters1982`). That the support of the measure of a uniquely ergodic map is a minimal set is also in the book of Furstenberg
(Proposition 3.6, pp. 63–64 of {cite}`Furstenberg1981`). The book of Eisner, Farkas, Haase, and Nagel treats continuous maps of compact
Hausdorff spaces by means of operators, and proves that for a rotation of a compact group the density of the powers, minimality, unique
ergodicity, and the ergodicity of the Haar measure are equivalent (Theorem 10.6, p. 195, and Theorem 10.13, pp. 198–199 of
{cite}`EisnerFarkasHaaseNagel2015`). In 1972 Krieger proved that every ergodic invertible map that preserves the measure of a Lebesgue space
is isomorphic to a uniquely ergodic homeomorphism of the Cantor set. The paper reports that Jewett had shown this for weakly mixing maps (p.
327 of {cite}`Krieger1972Unique`). We have not seen Jewett's paper.

% formalisation-note

The formalisation links on this page point to Tau Ceti. In the directory `TauCeti/Dynamics/Ergodic`, unique ergodicity is defined in
`InvariantProbabilities.lean`, where the author named is Claude, the ergodicity of the unique invariant measure is in
`InvariantProbabilities/Extreme.lean`, and the equivalence with uniform convergence is in `UniquelyErgodic.lean`, with a proof by cluster
points of empirical measures. The unique ergodicity of the rotations of compact metrizable groups is in `RotationUniquelyErgodic.lean` of
the same directory, and the invariance of the measure under all translations is in `TauCeti/MeasureTheory/Group/TranslationStabilizer.lean`.
The equidistribution of the multiples of an element of infinite order of the circle is in `TauCeti/Dynamics/Rotation/Equidistribution.lean`,
and two of the examples are in `TauCeti/Examples/Dynamics/Ergodic` (all by the Tau Ceti contributors). For the averages of a single function
with a constant limit only the implication from (a) to (b) of {prf:ref}`thm-averages-with-a-constant-limit` is in these files. Minimality,
visits to sets, and group extensions are not in them.
