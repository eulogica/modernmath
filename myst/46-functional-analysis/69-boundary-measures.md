(sec-boundary-measures)=
# Boundary measures

Let $H$ be a space of continuous scalar functions on a compact space $K$ that separates the
points of $K$. Every bounded linear functional on $H$ is the integral against a measure on $K$
of the same norm, and Choquet theory provides such a measure near the Choquet boundary of $H$.
If $H$ contains the constants, this measure vanishes on every closed $G_\delta$ set that does
not meet the Choquet boundary; see {prf:ref}`thm-choquet-boundary` and
{prf:ref}`thm-boundary-representation`. If it does not, the passage from the dual unit ball of
$H$ to $K$ involves a choice of scalars of modulus one, and a measure that comes from a maximal
measure on the ball can live on a closed $G_\delta$ set disjoint from the Choquet boundary. The
question is then whether there is always a better choice. Under the Continuum Hypothesis there
is a complex counterexample.

The first two subsections treat this question. For real scalars the answer is positive. For
complex scalars it is positive if almost every point of the ball comes from countably many
scalars. The last two subsections show that the general complex case depends on a property of
product measures, that they can be extended to any given sequence of subsets. This property is
refuted by the Continuum Hypothesis and it holds in a model obtained by adding random reals, so
the general complex case is independent of the axioms of set theory. The examples are function
spaces on porcupines over the graph of a function.

(sec-spaces-without-constants)=
## Function spaces without constants

:::{prf:definition} Separating subspaces and their boundary measures
:label: def-separating-subspace

Let $\mathbb{F}$ be $\mathbb{R}$ or $\mathbb{C}$, $S_{\mathbb{F}}=\{\alpha\in\mathbb{F}:|\alpha|=1\}$, and let $K$ be a nonempty compact Hausdorff space. Let
$C(K,\mathbb{F})$ be the space of the continuous functions $K\to\mathbb{F}$, and $M(K,\mathbb{F})=C(K,\mathbb{F})^*$ the space of the regular Borel measures on $K$ with values
in $\mathbb{F}$ ({prf:ref}`thm-riesz-representation`). The image of a measure $\mu$ under a continuous map $f$ is denoted by $f_*\mu$.

A *separating subspace* of $C(K,\mathbb{F})$ is a linear subspace $H$, not necessarily closed, that separates the points of $K$. Let $X$ be the closed unit ball of $H^*$ with the weak* topology. Since $H$ and its
closure have the same dual space, and on $X$ the same weak* topology, $X$ is a compact convex set by {prf:ref}`thm-banach-alaoglu`. For $t\in K$ let $\varphi(t)\in X$ be the evaluation $h\mapsto h(t)$, and let

$$
\theta\colon S_{\mathbb{F}}\times K\to X,\qquad\theta(\alpha,t)=\alpha\varphi(t).
$$

For $\psi\in H^*$ let $M_\psi(H)$ be the set of the $\mu\in M(K,\mathbb{F})$ with $\|\mu\|=\|\psi\|$ and $\mu(h)=\psi(h)$ for all $h\in H$. It is not empty, by the Hahn–Banach theorem.
The *Choquet boundary* of $H$ is the set $\operatorname{Ch}_H(K)=\{t\in K:\varphi(t)\in\operatorname{ext}X\}$, and $\mu\in M(K,\mathbb{F})$ is an *$H$-boundary* measure if
$\varphi_*|\mu|$ is a maximal measure on $X$.
:::

If $\mathbb{F}=\mathbb{R}$ and $H$ contains the constants, then $\operatorname{Ch}_H(K)$ is the Choquet boundary of {prf:ref}`def-function-space`, and for $t\in K$ the set $M_{\varphi(t)}(H)$ consists of the probability measures that
represent the evaluation at $t$. Without constants, $\varphi(t)$ can have norm smaller than one, and $\theta$ need not be injective. For
$H=\{h\in C([0,1],\mathbb{F}):h(1)=-h(0)\}$ we have $\theta(1,1)=\theta(-1,0)$, although all points of $[0,1]$ are in the Choquet boundary.

:::{prf:lemma}
:label: lem-phase-map

Let $H$ be a separating subspace of $C(K,\mathbb{F})$.

1. $\varphi$ is a homeomorphism of $K$ onto a compact subset of $X$, $\theta$ is continuous, and $X$ is the closed convex hull of $\theta(S_{\mathbb{F}}\times K)$.
2. $\operatorname{ext}X=\theta(S_{\mathbb{F}}\times\operatorname{Ch}_H(K))$ and $\theta^{-1}(\operatorname{ext}X)=S_{\mathbb{F}}\times\operatorname{Ch}_H(K)$. In particular $\operatorname{Ch}_H(K)$ is not empty.
3. Let $L\subseteq K$ be a nonempty closed set, and let $\nu\in P(X)$ be carried by $\theta(S_{\mathbb{F}}\times L)$. Then $\nu=\theta_*\lambda$ for some $\lambda\in P(S_{\mathbb{F}}\times K)$ that is carried by
   $S_{\mathbb{F}}\times L$.
:::

:::{prf:proof}
(1) The map $\varphi$ is continuous, and it is injective because $H$ separates the points of $K$. So $\theta$ is continuous. Suppose that $\psi\in X$ is not in the closed convex hull of $\theta(S_{\mathbb{F}}\times K)$. By
{prf:ref}`thm-separation` there are $h\in H$ and $c\in\mathbb{R}$ with $\operatorname{Re}\psi(h)>c\geq\operatorname{Re}\alpha h(t)$ for all $\alpha\in S_{\mathbb{F}}$ and $t\in K$. Then $c\geq\|h\|\geq|\psi(h)|$, a contradiction.

(2) By (1) and {prf:ref}`thm-milman`, $\operatorname{ext}X\subseteq\theta(S_{\mathbb{F}}\times K)$. Multiplication by $\alpha\in S_{\mathbb{F}}$ is an affine homeomorphism of $X$, so $\alpha\varphi(t)$ is an extreme point if and
only if $\varphi(t)$ is one. The last statement follows from {prf:ref}`thm-krein-milman`.

(3) The map $c\mapsto c\circ\theta$ is an isometry of $C(\theta(S_{\mathbb{F}}\times L))$ onto a subspace of $C(S_{\mathbb{F}}\times L)$ that contains the constants. By the Hahn–Banach theorem the functional $c\circ\theta\mapsto\nu(c)$ extends to a functional
$\lambda$ of norm one on $C(S_{\mathbb{F}}\times L)$. Since $\lambda(1)=1$, it is a probability measure.
:::

:::{prf:lemma}
:label: lem-invariant-maximality

Let $E$ be a normed space over $\mathbb{F}$ and $X$ the closed unit ball of $E^*$ with the weak* topology. Call $c\in C(X)$ *invariant* if $c(\alpha y)=c(y)$ for all $\alpha\in S_{\mathbb{F}}$ and $y\in X$. Let $\mu,\nu\in M^+(X)$.

1. If $\mu(c)=\nu(c)$ for every invariant $c\in C(X)$, then $\mu$ is maximal if and only if $\nu$ is maximal.
2. $\mu$ is maximal if and only if $\mu(\hat c)=\mu(c)$ for every invariant continuous convex function $c$ on $X$.

:::

:::{prf:proof}
(1) For $f\in C(X)$ and $\alpha\in S_{\mathbb{F}}$ let $f_\alpha(y)=f(\alpha y)$. Multiplication by $\alpha$ is an affine homeomorphism, so $\widehat{f_\alpha}(y)=\hat f(\alpha y)$. Let
$D_f(\alpha)=\mu(\widehat{f_\alpha}-f_\alpha)\geq0$. The map $\alpha\mapsto f_\alpha$ is continuous for the supremum norm, so $D_f$ is continuous by {prf:ref}`lem-envelopes`(2). Let $\bar\mu\in M^+(X)$ be the measure

$$
\bar\mu(f)=\int_{S_{\mathbb{F}}}\mu(f_\alpha)\,d\alpha=\mu\Bigl(\int_{S_{\mathbb{F}}}f_\alpha\,d\alpha\Bigr)\qquad(f\in C(X)),
$$

where $d\alpha$ is the normalised Haar measure. The first equality extends to bounded Borel functions. So $\bar\mu(\hat f-f)$ is the integral of the continuous function $D_f\geq0$. By {prf:ref}`thm-mokobodzki`, $\bar\mu$
is maximal if and only if $D_f=0$ for all $f\in C(X)$, and this holds if and only if $\mu$ is maximal. The same is true for $\nu$. Since the functions $\int f_\alpha\,d\alpha$ are invariant, $\bar\mu=\bar\nu$.

(2) The condition is necessary by {prf:ref}`thm-mokobodzki`. Suppose that it holds, and let $\nu$ be a maximal measure with $\mu\prec\nu$ ({prf:ref}`thm-maximal-existence`). If $c$ is an invariant continuous convex function, then
$\mu(c)\leq\nu(c)\leq\mu(\hat c)=\mu(c)$ by {prf:ref}`lem-choquet-order`(2). The differences of two such functions form a vector space of invariant functions that contains the constants and the maximum of any two of its elements. The functions
$y\mapsto|y(e)|$, $e\in E$, are in it. If $|y(e)|=|z(e)|$ for all $e\in E$, then $y$ and $z$ have the same kernel, so $z=\alpha y$ with $\alpha\in S_{\mathbb{F}}$. So these differences separate the orbits of $S_{\mathbb{F}}$ in $X$. By the
Stone–Weierstrass theorem on the space of the orbits they are dense in the space of the invariant functions in $C(X)$. So $\mu$ and $\nu$ agree on the invariant functions, and $\mu$ is maximal by (1).
:::

:::{prf:lemma} Phase lifts
:label: lem-phase-lift

Let $H$ be a separating subspace of $C(K,\mathbb{F})$ and $\lambda\in P(S_{\mathbb{F}}\times K)$. Let $\nu=\theta_*\lambda\in P(X)$, let $\psi\in X$ be the barycentre of $\nu$, let $\eta\in P(K)$ be the image of $\lambda$ under the
projection to $K$, and let $\mu\in M(K,\mathbb{F})$ be the measure

$$
\mu(f)=\int_{S_{\mathbb{F}}\times K}\alpha f(t)\,d\lambda(\alpha,t)\qquad(f\in C(K,\mathbb{F})).
$$

1. $|\mu|\leq\eta$, and $\mu(h)=\psi(h)$ for all $h\in H$.
2. $\nu$ is maximal if and only if $\varphi_*\eta$ is maximal.
3. If $\|\psi\|=1$, then $|\mu|=\eta$ and $\mu\in M_\psi(H)$. If moreover $\nu$ is maximal, then $\mu$ is an $H$-boundary measure.
4. For every $\mu\in M(K,\mathbb{F})$ with $\|\mu\|=1$ there is exactly one $\lambda\in P(S_{\mathbb{F}}\times K)$ that satisfies the displayed formula. If $a\colon K\to S_{\mathbb{F}}$ is a Borel function with $d\mu=a\,d|\mu|$, then
   $\lambda(u)=\int_Ku(a(t),t)\,d|\mu|(t)$ for $u\in C(S_{\mathbb{F}}\times K)$.
:::

:::{prf:proof}
(1) We have $|\mu(f)|\leq\int|f(t)|\,d\lambda(\alpha,t)=\eta(|f|)$. For $h\in H$ the real and imaginary parts of $y\mapsto y(h)$ are in $A(X)$, so $\psi(h)=\int y(h)\,d\nu(y)=\int\alpha h(t)\,d\lambda(\alpha,t)=\mu(h)$.

(2) If $c\in C(X)$ is invariant, then $c(\alpha\varphi(t))=c(\varphi(t))$ for all $\alpha$ and $t$, so $\nu(c)=\int c(\varphi(t))\,d\eta(t)=(\varphi_*\eta)(c)$. So the assertion follows from {prf:ref}`lem-invariant-maximality`(1).

(3) By (1), $1=\|\psi\|\leq\|\mu\|\leq\eta(K)=1$. So $|\mu|\leq\eta$ is an equality, and $\mu\in M_\psi(H)$. The last statement follows from (2).

(4) The probability measure $\lambda$ with $\lambda(u)=\int u(a(t),t)\,d|\mu|(t)$ satisfies the formula. Conversely let $\lambda$ satisfy it, and let $\eta$ be as above. Then $|\mu|\leq\eta$ and both are
probability measures, so $|\mu|=\eta$. The formula extends to bounded Borel functions $f$, and for $f=\bar a$ it gives $1=\int\alpha\overline{a(t)}\,d\lambda(\alpha,t)$. So $\alpha=a(t)$ for $\lambda$-almost all $(\alpha,t)$, and
$\lambda(u)=\int u(a(t),t)\,d\eta(t)=\int u(a(t),t)\,d|\mu|(t)$.
:::

:::{prf:theorem} Representation by boundary measures
:label: thm-boundary-representation

Let $H$ be a separating subspace of $C(K,\mathbb{F})$. For every $\psi\in H^*$ the set $M_\psi(H)$ contains an $H$-boundary measure. For complex spaces that contain the constants, there is a measure in $M_\psi(H)$ that vanishes on the closed $G_\delta$ sets disjoint from
$\operatorname{Ch}_H(K)$.
:::

:::{prf:proof}
For $\psi=0$ take $\mu=0$. Otherwise we may suppose that $\|\psi\|=1$. By {prf:ref}`thm-maximal-existence` there is a maximal probability measure $\nu$ on $X$ with barycentre $\psi$. By {prf:ref}`thm-choquet-bishop-de-leeuw`(3) and
{prf:ref}`lem-phase-map`(2) it is carried by the compact set $\theta(S_{\mathbb{F}}\times K)$. So $\nu=\theta_*\lambda$ for some $\lambda$ by {prf:ref}`lem-phase-map`(3), and the measure $\mu$ of {prf:ref}`lem-phase-lift`(3) has the required
properties.
:::

:::{prf:lemma}
:label: lem-maximal-norm-one

Let $E\neq0$ be a normed space and $X$ the closed unit ball of $E^*$ with the weak* topology. Every maximal measure on $X$ is carried by the set $\{y\in X:\|y\|=1\}$.
:::

:::{prf:proof}
Let $\mu$ be maximal and $0<r<1$. Choose $z\in E^*$ with $\|z\|=1-r$ and $e\in E$ with $\operatorname{Re}z(e)\neq0$. Let $\sigma$ be the restriction of $\mu$ to the compact set $rX$, and let $\sigma_+$ and $\sigma_-$ be its images under the maps
$y\mapsto y+z$ and $y\mapsto y-z$ from $rX$ to $X$. Put $\nu=\mu-\sigma+\frac12(\sigma_++\sigma_-)$. If $f$ is convex, then $\frac12(f(y+z)+f(y-z))\geq f(y)$. So $\mu\prec\nu$, and $\nu=\mu$. For $f(y)=(\operatorname{Re}y(e))^2$ this gives

$$
0=\nu(f)-\mu(f)=(\operatorname{Re}z(e))^2\mu(rX).
$$

So $\mu(rX)=0$. The set $\{\|y\|<1\}$ is the union of the sets $rX$ for $r=1-1/n$ and $n\geq2$.
:::

(sec-pseudosupport)=
## Measures pseudosupported by the Choquet boundary

:::{prf:definition} Pseudosupport
:label: def-pseudosupport

Let $H$ be a separating subspace of $C(K,\mathbb{F})$. A measure $\mu\in M(K,\mathbb{F})$ is *pseudosupported* by $\operatorname{Ch}_H(K)$ if $|\mu|(F)=0$ for every closed $G_\delta$ set $F\subseteq K$ that is disjoint from
$\operatorname{Ch}_H(K)$.
:::

By {prf:ref}`lem-regular-measures`(2) such a measure also vanishes on the Baire sets disjoint from $\operatorname{Ch}_H(K)$. If $K$ is metrizable, then $\operatorname{Ch}_H(K)$ is a $G_\delta$ set, and both the $H$-boundary measures and the
pseudosupported measures are those that are carried by it. For general $K$ an $H$-boundary measure need not be pseudosupported by $\operatorname{Ch}_H(K)$ ({prf:ref}`ex-boundary-measure-off-boundary`). A single
$G_\delta$ set can always be avoided.

:::{prf:proposition}
:label: prop-single-gdelta

Let $H$ be a separating subspace of $C(K,\mathbb{F})$ and $\psi\in H^*$. For every $G_\delta$ set $G\subseteq K$ disjoint from $\operatorname{Ch}_H(K)$ there is an $H$-boundary measure $\mu\in M_\psi(H)$ with $|\mu|(G)=0$. So if
$M_\psi(H)$ contains only one $H$-boundary measure, this measure is pseudosupported by $\operatorname{Ch}_H(K)$.
:::

:::{prf:proof}
We may suppose that $\|\psi\|=1$. Let $\nu$ be a maximal probability measure on $X$ with barycentre $\psi$. Let $K\setminus G$ be the union of the nonempty compact sets $K_1\subseteq K_2\subseteq\cdots$. The union of the compact sets $X_n=\theta(S_{\mathbb{F}}\times K_n)$ contains
$\operatorname{ext}X$ by {prf:ref}`lem-phase-map`(2), so it carries $\nu$ by {prf:ref}`thm-choquet-bishop-de-leeuw`(1). By {prf:ref}`lem-phase-map`(3) the restriction of $\nu$ to $X_n\setminus X_{n-1}$, where $X_0=\emptyset$, is
$\theta_*\lambda_n$ for some $\lambda_n\in M^+(S_{\mathbb{F}}\times K)$ that is carried by $S_{\mathbb{F}}\times K_n$. The measure $\lambda=\sum_n\lambda_n$ is in $P(S_{\mathbb{F}}\times K)$, and $\theta_*\lambda=\nu$ and $\lambda(S_{\mathbb{F}}\times G)=0$. So the measure $\mu$ of
{prf:ref}`lem-phase-lift`(3) has the required properties.
:::

For the question whether one measure in $M_\psi(H)$ avoids all these sets we need a property of maximal measures. Recall that a topological space is *Lindelöf* if each of its open covers has a countable subcover.

:::{prf:lemma}
:label: lem-lindelof-carrier

1. Every Baire subset of a compact Hausdorff space is Lindelöf.
2. Let $\mu$ be a maximal measure on a compact convex set $X$, and let $Z\subseteq X$ be a Lindelöf set that contains $\operatorname{ext}X$. Then $\mu(C)=0$ for every compact set $C\subseteq X\setminus Z$.
:::

:::{prf:proof}
(1) Let $B$ be a Baire subset of a compact Hausdorff space $K$. It belongs to the $\sigma$-algebra generated by countably many continuous functions $K\to[0,1]$. So there are a continuous map $f\colon K\to[0,1]^{\mathbb{N}}$ and a Borel set
$D\subseteq[0,1]^{\mathbb{N}}$ with $B=f^{-1}(D)$. By {prf:ref}`prop-analytic-closure` and {prf:ref}`prop-analytic-projections` there is a closed set $F\subseteq[0,1]^{\mathbb{N}}\times\mathbb{N}^{\mathbb{N}}$ whose projection is $D$. Then $B$ is the projection to $K$ of the
closed subset $\{(t,y):(f(t),y)\in F\}$ of $K\times\mathbb{N}^{\mathbb{N}}$. The product of a compact space and a Lindelöf space is Lindelöf, and so are closed subsets and continuous images of Lindelöf spaces.

(2) For every $z\in Z$ there is $f\in C(X)$ with $f(z)\neq0$ that vanishes on $C$. Countably many of the open sets $\{f\neq0\}$ cover $Z$. Their union is a Baire set that contains $\operatorname{ext}X$ and is disjoint from $C$, so $\mu(C)=0$ by
{prf:ref}`thm-choquet-bishop-de-leeuw`(2).
:::

:::{prf:proposition} One-point fibres over a Lindelöf set
:label: prop-lindelof-pseudosupport

Let $H$ be a separating subspace of $C(K,\mathbb{F})$. Suppose that there is a Lindelöf set $Z$ with $\operatorname{ext}X\subseteq Z\subseteq\theta(S_{\mathbb{F}}\times K)$ such that $\theta^{-1}(z)$ has exactly one element for every $z\in Z$. Then every $H$-boundary measure is
pseudosupported by $\operatorname{Ch}_H(K)$.
:::

:::{prf:proof}
Let $F\subseteq K$ be a closed $G_\delta$ set disjoint from $\operatorname{Ch}_H(K)$, and let $K\setminus F$ be the union of the compact sets $K_n$. Let $C=\theta(S_{\mathbb{F}}\times F)$. Since the fibres of $\theta$ over $Z$ are points, $Z\setminus C$ is the union of
the sets $Z\cap\theta(S_{\mathbb{F}}\times K_n)$, which are closed in $Z$. So $Z\setminus C$ is Lindelöf, and it contains $\operatorname{ext}X$ by {prf:ref}`lem-phase-map`(2). If $\mu$ is an $H$-boundary measure, then $\varphi_*|\mu|$ is maximal and
$|\mu|(F)\leq(\varphi_*|\mu|)(C)=0$ by {prf:ref}`lem-lindelof-carrier`(2).
:::

If $\theta$ is injective, the proposition applies to the compact set
$Z=\theta(S_{\mathbb{F}}\times K)$. In general one has to choose the measure. The following
lemma constructs it from a map that selects a point in almost every fibre of $\theta$.

:::{prf:lemma}
:label: lem-section-lift

Let $H$ be a separating subspace of $C(K,\mathbb{F})$ and $\nu$ a maximal probability measure on $X$ whose barycentre $\psi$ has norm one. Let $(\Omega,\Sigma,p)$ be a probability space, and let $a\colon\Omega\to S_{\mathbb{F}}$ and $\tau\colon\Omega\to K$ be maps such that

1. $a$ is $\Sigma$-measurable, and for every $c\in C(X)$ the function $c(a\,\varphi(\tau))$ on $\Omega$ is $\Sigma$-measurable and its integral is $\nu(c)$;
2. $\{\omega\in\Omega:\tau(\omega)\in F\}$ is contained in a set of measure zero for every closed $G_\delta$ set $F\subseteq K$ disjoint from $\operatorname{Ch}_H(K)$.

Then there is exactly one $\lambda\in P(S_{\mathbb{F}}\times K)$ such that $u(a,\tau)$ is $\Sigma$-measurable and $\lambda(u)=\int u(a,\tau)\,dp$ for every $u\in C(S_{\mathbb{F}}\times K)$. It satisfies $\theta_*\lambda=\nu$, and $\lambda(S_{\mathbb{F}}\times F)=0$ for every
set $F$ as in (2). The measure $\mu(f)=\int\alpha f(t)\,d\lambda(\alpha,t)$ is an $H$-boundary measure in $M_\psi(H)$ that is pseudosupported by $\operatorname{Ch}_H(K)$.
:::

:::{prf:proof}
Let $u\in C(S_{\mathbb{F}}\times K)$. The map $(\alpha,t)\mapsto(\alpha,\alpha\varphi(t))$ is a homeomorphism of $S_{\mathbb{F}}\times K$ onto a closed subset of $S_{\mathbb{F}}\times X$. By Tietze's theorem there is $v\in C(S_{\mathbb{F}}\times X)$ with
$v(\alpha,\alpha\varphi(t))=u(\alpha,t)$ for all $\alpha$ and $t$, and by the Stone–Weierstrass theorem $v$ is a uniform limit of finite sums of functions $b(\alpha)c(y)$ with $b\in C(S_{\mathbb{F}})$ and $c\in C(X)$. So $u(a,\tau)$ is a uniform limit of sums of functions
$b(a)\,c(a\,\varphi(\tau))$, and it is $\Sigma$-measurable by (1). Hence $u\mapsto\int u(a,\tau)\,dp$ is a probability measure $\lambda$ on $S_{\mathbb{F}}\times K$. For $u=c\circ\theta$ we get $\lambda(c\circ\theta)=\nu(c)$, so $\theta_*\lambda=\nu$.

Let $F$ be as in (2). There is $w\in C(K)$ with $0\leq w\leq1$ and $F=\{w=0\}$. The functions $w_n=\max(0,1-nw)$ decrease to the indicator function of $F$, so

$$
\lambda(S_{\mathbb{F}}\times F)=\lim_n\int w_n(t)\,d\lambda(\alpha,t)=\lim_n\int w_n(\tau)\,dp=0
$$

by (2) and the dominated convergence theorem. By {prf:ref}`lem-phase-lift`(3), $\mu$ is an $H$-boundary measure in $M_\psi(H)$, and $|\mu|$ is the image of $\lambda$ under the projection to $K$. So $|\mu|(F)=0$.
:::

By {prf:ref}`cor-boundary-trace` a maximal probability measure $\nu$ on $X$ induces a probability measure $\tilde\nu$ on the traces of the Baire sets on $\operatorname{ext}X$. Every $y\in\operatorname{ext}X$ has the form $a(y)\varphi(\tau(y))$ with
$a(y)\in S_{\mathbb{F}}$ and $\tau(y)\in\operatorname{Ch}_H(K)$. For any such choice of $a$ and $\tau$ the second condition of the lemma holds, and the only obstacle is the measurability of $a$. For real scalars $a$ has only two values.

:::{prf:lemma} Extension of a measure by one set
:label: lem-one-set-extension

Let $(\Omega,\Sigma,p)$ be a probability space and $A\subseteq\Omega$. There is a probability measure on the $\sigma$-algebra generated by $\Sigma$ and $A$ that extends $p$.
:::

:::{prf:proof}
The elements of this $\sigma$-algebra are the sets $(B\cap A)\cup(B'\setminus A)$ with $B,B'\in\Sigma$. Let $A^*\in\Sigma$ be a set with $A\subseteq A^*$ whose measure is as small as possible. Then $p(D)=0$ for every $D\in\Sigma$ with $D\subseteq A^*\setminus A$. Put

$$
\bar p\bigl((B\cap A)\cup(B'\setminus A)\bigr)=p(B\cap A^*)+p(B'\setminus A^*).
$$

If $B_1\cap A=B_2\cap A$, then the symmetric difference of $B_1\cap A^*$ and $B_2\cap A^*$ is contained in $A^*\setminus A$. If $B_1'\setminus A=B_2'\setminus A$, then $B_1'\setminus A^*=B_2'\setminus A^*$. So $\bar p$ is well defined. If $B_n\cap A$, $n\in\mathbb{N}$, are
disjoint, then the sets $B_n\cap A^*$ are disjoint up to sets of measure zero; if the sets $B_n'\setminus A$ are disjoint, so are the sets $B_n'\setminus A^*$. So $\bar p$ is countably additive, and it extends $p$.
:::

:::{prf:theorem} Pseudosupported measures for real scalars
:label: thm-real-pseudosupport

Let $H$ be a separating subspace of $C(K,\mathbb{R})$. For every $\psi\in H^*$ the set $M_\psi(H)$ contains an $H$-boundary measure that is pseudosupported by $\operatorname{Ch}_H(K)$.
:::

:::{prf:proof}
We may suppose that $\|\psi\|=1$. Let $\nu$ be a maximal probability measure on $X$ with barycentre $\psi$, and let $\mathcal{B}$ and $\tilde\nu$ be the $\sigma$-algebra on $\operatorname{ext}X$ and the probability measure of {prf:ref}`cor-boundary-trace`. By
{prf:ref}`lem-phase-map`(2) there are maps $a\colon\operatorname{ext}X\to\{1,-1\}$ and $\tau\colon\operatorname{ext}X\to\operatorname{Ch}_H(K)$ with $a(y)\varphi(\tau(y))=y$ for all $y$. By {prf:ref}`lem-one-set-extension` there is an
extension $p$ of $\tilde\nu$ to the $\sigma$-algebra generated by $\mathcal{B}$ and the set $\{a=1\}$. The conditions of {prf:ref}`lem-section-lift` hold for $(\operatorname{ext}X,p)$, $a$, and $\tau$, since $\int c\,dp=\int c\,d\tilde\nu=\nu(c)$ for $c\in C(X)$ and
$\tau$ has its values in $\operatorname{Ch}_H(K)$.
:::

There is another proof, which does not use the induced measure on $\operatorname{ext}X$ but the
weak* compactness of the set of the densities in $L^\infty(\nu)$ that divide $\nu$ between
$\varphi(K)$ and $-\varphi(K)$. For complex scalars the following theorem has a condition on the
fibres of $\theta$, which is void for real scalars.

:::{prf:theorem} Pseudosupported measures for countable fibres
:label: thm-countable-phase-fibres

Let $H$ be a separating subspace of $C(K,\mathbb{F})$, $\psi\in H^*$ with $\|\psi\|=1$, and $\nu$ a maximal probability measure on $X$ with barycentre $\psi$. Suppose that $\theta^{-1}(y)$ is countable for $\nu$-almost every $y\in X$. Then there is
$\lambda\in P(S_{\mathbb{F}}\times K)$ with $\theta_*\lambda=\nu$ such that $\lambda(S_{\mathbb{F}}\times F)=0$ for every closed $G_\delta$ set $F\subseteq K$ disjoint from $\operatorname{Ch}_H(K)$. The measure $\mu(f)=\int\alpha f(t)\,d\lambda(\alpha,t)$ is an $H$-boundary measure in
$M_\psi(H)$ that is pseudosupported by $\operatorname{Ch}_H(K)$.
:::

:::{prf:proof}
*Enumeration of the fibres.* The compact set $Y=\theta(S_{\mathbb{F}}\times K)$ carries $\nu$ by {prf:ref}`thm-choquet-bishop-de-leeuw`(3) and {prf:ref}`lem-phase-map`(2). Let $\mathrm{Exp}(S_{\mathbb{F}})$ be the compact metrizable space of the nonempty closed
subsets of $S_{\mathbb{F}}$ ({prf:ref}`def-hyperspace`), and for $y\in Y$ let

$$
q(y)=\{\alpha\in S_{\mathbb{F}}:\bar\alpha y\in\varphi(K)\}.
$$

Since $\varphi$ is injective, $(\alpha,t)\mapsto\alpha$ is a bijection of $\theta^{-1}(y)$ onto $q(y)$. For a closed set $D\subseteq S_{\mathbb{F}}$ the set $\{y\in Y:q(y)\cap D\neq\emptyset\}=\theta(D\times K)$ is compact. The sets $\{L:L\cap D\neq\emptyset\}$, $D$ closed, generate
the Borel sets of $\mathrm{Exp}(S_{\mathbb{F}})$. So $q\colon Y\to\mathrm{Exp}(S_{\mathbb{F}})$ is a Borel map.

A closed subset of $S_{\mathbb{F}}$ is uncountable if and only if it contains a nonempty closed set without isolated points ({prf:ref}`thm-perfect-cantor` and {prf:ref}`cor-perfect-subset-closed`). The nonempty closed sets without isolated points form a Borel subset of $\mathrm{Exp}(S_{\mathbb{F}})$, and
$\{(L,P):P\subseteq L\}$ is closed. So the uncountable elements of $\mathrm{Exp}(S_{\mathbb{F}})$ form an analytic set by {prf:ref}`prop-analytic-projections`. Analytic sets are universally measurable
({prf:ref}`def-universally-measurable`), so by hypothesis there is a Borel set $\mathcal{C}$ of countable elements of $\mathrm{Exp}(S_{\mathbb{F}})$ such that $Y_*=q^{-1}(\mathcal{C})$ has measure $\nu(Y_*)=1$. By {prf:ref}`thm-lusin-novikov`, applied to the Borel set
$\{(L,\alpha)\in\mathcal{C}\times S_{\mathbb{F}}:\alpha\in L\}$, there are Borel functions $b_n\colon\mathcal{C}\to S_{\mathbb{F}}$ with $L=\{b_n(L):n\in\mathbb{N}\}$ for all $L\in\mathcal{C}$. Put $a_n(y)=b_n(q(y))$ and $\tau_n(y)=\varphi^{-1}(\overline{a_n(y)}y)$ for $y\in Y_*$. Then
$\theta^{-1}(y)=\{(a_n(y),\tau_n(y)):n\in\mathbb{N}\}$. For a closed set $F\subseteq K$ the set

$$
E_n(F)=\{y\in Y_*:\tau_n(y)\in F\}=\{y\in Y_*:\overline{a_n(y)}y\in\varphi(F)\}
$$

is a Borel set, because $\{(\alpha,y):\bar\alpha y\in\varphi(F)\}$ is closed, $a_n$ is Borel, and $S_{\mathbb{F}}$ has a countable base.

*Choice of a point in the fibre.* Let $\mathcal{F}$ be the set of the closed $G_\delta$ sets $F\subseteq K$ that are disjoint from $\operatorname{Ch}_H(K)$. It contains the unions of finitely many of its elements. So for every $n$ there are
$F_{n,1}\subseteq F_{n,2}\subseteq\cdots$ in $\mathcal{F}$ such that $\nu(E_n(F_{n,j}))$ converges for $j\to\infty$ to the supremum of the numbers $\nu(E_n(F))$, $F\in\mathcal{F}$. Then $E_n(F)\setminus\bigcup_jE_n(F_{n,j})$ has measure zero for every $F\in\mathcal{F}$. Let
$B=\bigcup_{n,j}F_{n,j}$, a Baire set disjoint from $\operatorname{Ch}_H(K)$, and

$$
Y'=\{y\in Y_*:\tau_n(y)\notin B\text{ for some }n\},
$$

a Borel set. If $y\in Y_*\setminus Y'$, then $\theta^{-1}(y)\subseteq S_{\mathbb{F}}\times B$, that is, $y$ is not in $Z=\theta(S_{\mathbb{F}}\times(K\setminus B))$. The set $S_{\mathbb{F}}\times(K\setminus B)$ is a Baire subset of $S_{\mathbb{F}}\times K$. So $Z$ is Lindelöf by
{prf:ref}`lem-lindelof-carrier`(1), and it contains $\operatorname{ext}X$ by {prf:ref}`lem-phase-map`(2). By {prf:ref}`lem-lindelof-carrier`(2) every compact subset of $Y_*\setminus Y'$ has measure zero, so $\nu(Y')=1$.

For $y\in Y'$ let $n$ be the least number with $\tau_n(y)\notin B$, and let $a(y)=a_n(y)$ and $\tau(y)=\tau_n(y)$. Then $a$ is a Borel function on $Y'$ and $a(y)\varphi(\tau(y))=y$. For $F\in\mathcal{F}$ the set $\{y\in Y':\tau(y)\in F\}$ is contained in the union of
the sets $E_n(F)\setminus\bigcup_jE_n(F_{n,j})$, so it has measure zero. Hence {prf:ref}`lem-section-lift` applies to $Y'$ with the restriction of $\nu$ and to $a$ and $\tau$.
:::

:::{prf:corollary}
:label: cor-countable-phase-fibres

Let $H$ be a separating subspace of $C(K,\mathbb{C})$ such that $\theta^{-1}(y)$ is countable for every $y\neq0$. Then for every $\psi\in H^*$ the set $M_\psi(H)$ contains an $H$-boundary measure that is pseudosupported by $\operatorname{Ch}_H(K)$.
:::

:::{prf:proof}
We may suppose that $\|\psi\|=1$. A maximal probability measure $\nu$ on $X$ with barycentre $\psi$ satisfies $\nu(\{0\})=0$ by {prf:ref}`lem-maximal-norm-one`. So {prf:ref}`thm-countable-phase-fibres` applies.
:::

(sec-graph-porcupines)=
## Porcupines over graphs

:::{prf:definition} Porcupine over a graph
:label: def-graph-porcupine

Let $L$ be a nonempty compact Hausdorff space, $\Gamma$ a closed subgroup of $S_{\mathbb{F}}$, and $g\colon L\to\Gamma$ any function. Let

$$
K_g=\{(t,s,0):t\in L,\ s\in\Gamma\}\cup\{(t,g(t),j):t\in L,\ j\in\{1,-1\}\}.
$$

The *spikes* are the points $(t,g(t),1)$ and $(t,g(t),-1)$, and the *base* is the set of the points $(t,s,0)$. In the *porcupine topology* on $K_g$ the spikes are isolated points, and the sets

$$
\{(t',s',j)\in K_g:(t',s')\in U\}\setminus\{(t,g(t),1),(t,g(t),-1)\}
$$

form a base of neighbourhoods of $(t,s,0)$, where $U$ runs through the open neighbourhoods of $(t,s)$ in $L\times\Gamma$. Let $H_g$ be the space of the functions $h\in C(K_g,\mathbb{F})$ with

$$
h(t,s,0)=s\,h(t,1,0),\qquad h(t,g(t),0)=\tfrac12\bigl(h(t,g(t),1)+h(t,g(t),-1)\bigr)
$$

for all $t\in L$ and $s\in\Gamma$.
:::

If $\Gamma=\{1\}$, the spaces $H_g$ contain the constants. An important case is
$L=\Gamma=S_{\mathbb{C}}$, where the Continuum Hypothesis provides a function $g$ and a
functional on $H_g$ that has no representing measure as in {prf:ref}`thm-real-pseudosupport`.

:::{prf:proposition}
:label: prop-graph-porcupine

Let $L$, $\Gamma$, and $g$ be as in {prf:ref}`def-graph-porcupine`.

1. $K_g$ is a compact Hausdorff space, the map $(t,s,j)\mapsto(t,s)$ from $K_g$ to $L\times\Gamma$ is continuous, and it maps the base, which is closed, homeomorphically onto $L\times\Gamma$. If $f\in C(K_g,\mathbb{F})$ vanishes on the base, then $\{x\in K_g:|f(x)|\geq\varepsilon\}$ is finite
   for every $\varepsilon>0$.
2. $H_g$ is a closed separating subspace of $C(K_g,\mathbb{F})$, and $\|\varphi(x)\|=1$ for all $x\in K_g$. It contains the constants if $\Gamma=\{1\}$, and no constant except $0$ if $\Gamma\neq\{1\}$.
3. $\operatorname{Ch}_{H_g}(K_g)$ is the set of the spikes.
4. A measure $\mu\in M(K_g,\mathbb{F})$ is an $H_g$-boundary measure if and only if $|\mu|(\{t\}\times\Gamma\times\{0\})=0$ for every $t\in L$.
:::

:::{prf:proof}
(1) The compactness of $K_g$ is the only part of the first sentence that needs a proof. Let an open cover of $K_g$ be given. For every point of the base choose one of the basic neighbourhoods in a member of the cover. Finitely many of the corresponding sets $U$ cover $L\times\Gamma$, and the neighbourhoods cover
$K_g$ with the exception of finitely many spikes. So $K_g$ is compact. If $f$ vanishes on the base, then $\{|f|\geq\varepsilon\}$ is compact and consists of isolated points.

(2) For $u\in C(L,\mathbb{F})$ the function $h_u(t,s,j)=s\,u(t)$ is in $H_g$. For $t\in L$ let $v_t$ be the function that is $1$ at $(t,g(t),1)$, $-1$ at $(t,g(t),-1)$, and $0$ elsewhere. It is in $H_g$. The functions $h_u$ separate points that are different in $L\times\Gamma$, and $v_t$
separates the three points over $(t,g(t))$. As $|h_1|=1$, every evaluation has norm one. If $H_g$ contains the constant $1$, then $s=1$ for all $s\in\Gamma$.

(3) For $t\in L$ and $s\in\Gamma$ we have

$$
\varphi(t,s,0)=s\,\overline{g(t)}\,\varphi(t,g(t),0)=\tfrac12\bigl(s\,\overline{g(t)}\,\varphi(t,g(t),1)+s\,\overline{g(t)}\,\varphi(t,g(t),-1)\bigr).
$$

The two points on the right are different, since $v_t$ has the values $s\,\overline{g(t)}$ and $-s\,\overline{g(t)}$ there. So the points of the base are not in the Choquet boundary. Let $x=(t,g(t),j)$ be a spike and $h=\frac12(\overline{g(t)}\,h_1+j\,v_t)\in H_g$. Then $h(x)=1$, $h$ vanishes at the
other spike over $(t,g(t))$, and $|h|=\frac12$ at all other points. If $\varphi(x)=\frac12(\psi_1+\psi_2)$ with $\psi_1,\psi_2\in X$, then $\psi_i(h)=1$, as $\|h\|=1$. Let $\mu_i\in M_{\psi_i}(H_g)$. Then $\|\mu_i\|\leq1=\mu_i(h)$, so $|\mu_i|$ is carried by the set $\{|h|=1\}=\{x\}$, and $\mu_i$ is the
point mass at $x$. So $\psi_1=\psi_2=\varphi(x)$.

(4) Let $t\in L$ and $c(y)=|y(v_t)|^2$, a continuous convex function on $X$. It is $0$ at the points $\varphi(t,s,0)$ and $1$ at the two points in the formula above. Since $\hat c$ is concave and $\hat c\geq c$, $\hat c\geq1$ at the points $\varphi(t,s,0)$. If $\mu$ is an $H_g$-boundary measure, then
$|\mu|((\hat c-c)\circ\varphi)=0$ by {prf:ref}`thm-mokobodzki`, so $|\mu|(\{t\}\times\Gamma\times\{0\})=0$.

Conversely let $\mu$ satisfy the condition, and let $c$ be an invariant continuous convex function on $X$. By {prf:ref}`lem-invariant-maximality`(2) it is enough that $\hat c\circ\varphi=c\circ\varphi$ almost everywhere for $|\mu|$. By (3) and {prf:ref}`lem-envelopes`(4) this equality holds at
the spikes. So it is enough that there is a countable set $D\subseteq L$ such that it holds at $(t,s,0)$ for all $t\in L\setminus D$ and $s\in\Gamma$. Let $f=c\circ\varphi$. Since $c$ is invariant, $f(t,s,0)=f(t,1,0)$, and we write $f_0(t)$ for this number. By (1) the set

$$
D_\varepsilon=\{t\in L:|f(t,g(t),j)-f_0(t)|>\varepsilon\text{ for some }j\in\{1,-1\}\}
$$

is finite for every $\varepsilon>0$. Let $D=\bigcup_nD_{1/n}$. Fix $\varepsilon>0$, $t_0\in L\setminus D$, and $s_0\in\Gamma$. Choose $u\in C(L)$ with $0\leq u\leq1$, $u(t_0)=0$, and $u=1$ on $D_\varepsilon$, put $M=2\sup|f|$, and choose $R$ so large that

$$
v(t)=R-f_0(t)-\varepsilon-Mu(t)
$$

is nonnegative on $L$. Then $h(t,s,j)=-\overline{s_0}\,s\,v(t)$ is in $H_g$, and $b(y)=R+\operatorname{Re}y(h)$ is in $A(X)$. For $\alpha\in S_{\mathbb{F}}$ and $x=(t,s,j)\in K_g$,

$$
b(\alpha\varphi(x))\geq R-|h(x)|=R-v(t)=f_0(t)+\varepsilon+Mu(t)\geq f(x)=c(\alpha\varphi(x)).
$$

The set $\{y\in X:c(y)\leq b(y)\}$ is closed and convex, so $c\leq b$ on $X$ by {prf:ref}`lem-phase-map`(1). Hence $\hat c(\varphi(t_0,s_0,0))\leq b(\varphi(t_0,s_0,0))=R-v(t_0)=f_0(t_0)+\varepsilon$. As $\varepsilon$ is arbitrary, $\hat c=c$ at $\varphi(t_0,s_0,0)$.
:::

:::{prf:example}
:label: ex-boundary-measure-off-boundary

Let $L=[0,1]$, $\Gamma=\{1,-1\}$, and $g=1$. The set $F=\{(t,-1,0):t\in[0,1]\}$ is open and closed in $K_g$, and it does not meet the Choquet boundary of $H_g$. By {prf:ref}`prop-graph-porcupine`(4), Lebesgue measure on $F$ is an $H_g$-boundary measure. So it is not
pseudosupported by $\operatorname{Ch}_{H_g}(K_g)$.
:::

The pseudosupported measures on $K_g$ are related to extensions of measures, by the relation
between the measures on a product for which a graph has outer measure one and the extensions of
a measure on the first factor.

:::{prf:lemma}
:label: lem-graph-extension

Let $L$ be a compact Hausdorff space, $\beta\in P(L)$, $Z$ a compact metrizable space, and $g\colon L\to Z$ a map with graph $G=\{(t,g(t)):t\in L\}$. The following are equivalent:

1. there is a probability measure on the $\sigma$-algebra generated by the Baire sets of $L$ and the sets $g^{-1}(B)$, $B\subseteq Z$ Borel, that agrees with $\beta$ on the Baire sets;
2. there is $\lambda\in P(L\times Z)$ whose image under the projection to $L$ is $\beta$ such that $\lambda(B)=0$ for every Baire set $B\subseteq L\times Z$ disjoint from $G$.
:::

:::{prf:proof}
By the Stone–Weierstrass theorem the functions in $C(L\times Z)$ are uniform limits of finite sums of products $b(t)c(z)$. So the Baire sets of $L\times Z$ form the $\sigma$-algebra generated by the products of Baire sets of $L$ and Borel sets of $Z$. Hence the $\sigma$-algebra in (1) consists of the sets
$i^{-1}(B)$, where $i(t)=(t,g(t))$ and $B$ is a Baire subset of $L\times Z$.

Suppose (2). If $i^{-1}(B)=i^{-1}(B')$, then the symmetric difference of $B$ and $B'$ is disjoint from $G$, so $\lambda(B)=\lambda(B')$. So $p(i^{-1}(B))=\lambda(B)$ is well defined. If the sets $i^{-1}(B_n)$ are disjoint, we may replace $B_n$ by $B_n\setminus\bigcup_{m<n}B_m$. So $p$ is countably additive, and it agrees
with $\beta$ on the Baire sets of $L$.

Suppose (1), and let $p$ be such a measure. For $u\in C(L\times Z)$ the function $u\circ i$ is measurable for $p$. Let $\lambda\in P(L\times Z)$ be the measure with $\lambda(u)=\int u\circ i\,dp$ for all $u$. The measures $B\mapsto\lambda(B)$ and $B\mapsto p(i^{-1}(B))$ on the Baire sets agree, since they give the same integral to
every continuous function. So $\lambda(B)=0$ if $B$ is disjoint from $G$. The image of $\lambda$ in $L$ is $\beta$, since $\lambda(b)=\int b\,dp=\beta(b)$ for $b\in C(L)$.
:::

:::{prf:theorem} Representing measures on porcupines
:label: thm-graph-measures

Let $L$, $\Gamma$, and $g$ be as in {prf:ref}`def-graph-porcupine`, let $\beta\in P(L)$ with $\beta(\{t\})=0$ for all $t\in L$, and let $\psi_\beta\in H_g^*$ be the functional $\psi_\beta(h)=\int_Lh(t,1,0)\,d\beta(t)$.
For $\lambda\in P(L\times\Gamma)$ let $\mu_\lambda\in M(K_g,\mathbb{F})$ be the measure

$$
\mu_\lambda(f)=\int_{L\times\Gamma}\bar s\,f(t,s,0)\,d\lambda(t,s)\qquad(f\in C(K_g,\mathbb{F})).
$$

1. $\|\psi_\beta\|=1$, and $M_{\psi_\beta}(H_g)$ consists of the measures $\mu_\lambda$ for the $\lambda\in P(L\times\Gamma)$ whose image under the projection to $L$ is $\beta$. All of them are $H_g$-boundary measures.
2. If the image of $\lambda$ in $L$ is $\beta$, then $\mu_\lambda$ is pseudosupported by $\operatorname{Ch}_{H_g}(K_g)$ if and only if $\lambda(B)=0$ for every Baire set $B\subseteq L\times\Gamma$ that is disjoint from the graph of $g$.
3. $M_{\psi_\beta}(H_g)$ contains a measure that is pseudosupported by $\operatorname{Ch}_{H_g}(K_g)$ if and only if there is a probability measure on the $\sigma$-algebra generated by the Baire sets of $L$ and the sets $g^{-1}(B)$, $B\subseteq\Gamma$ Borel, that agrees
   with $\beta$ on the Baire sets.

:::

:::{prf:proof}
Let $h_u(t,s,j)=s\,u(t)$ for $u\in C(L,\mathbb{F})$, a function in $H_g$.

(1) As $\psi_\beta(h_1)=1$, the norm is one. Let $\mu\in M_{\psi_\beta}(H_g)$ and $d\mu=w\,d|\mu|$ with $|w|=1$. Then $1=\mu(h_1)=\int s\,w\,d|\mu|$ and $|\mu|$ is a probability measure, so $w(t,s,j)=\bar s$ almost everywhere. So $\int u(t)\,d|\mu|=\mu(h_u)=\int u\,d\beta$ for all $u$, that is, the image of $|\mu|$ in $L$ is $\beta$. In
particular every spike has measure zero for $|\mu|$. The set of the spikes is open and its compact subsets are finite, so it has measure zero, since $|\mu|$ is regular. Hence $|\mu|$ is carried by the base, and $\mu=\mu_\lambda$, where $\lambda$ is the image of $|\mu|$ in $L\times\Gamma$. Conversely every $\mu_\lambda$
satisfies $\|\mu_\lambda\|\leq1$ and $\mu_\lambda(h)=\int\bar s\,s\,h(t,1,0)\,d\lambda=\psi_\beta(h)$. It is an $H_g$-boundary measure by {prf:ref}`prop-graph-porcupine`(4).

(2) Let $G$ be the graph of $g$. Suppose that $\mu_\lambda$ is pseudosupported by the Choquet boundary, and let $C\subseteq L\times\Gamma$ be a closed $G_\delta$ set disjoint from $G$. Its preimage in $K_g$ is a closed $G_\delta$ set without spikes, so $\lambda(C)=|\mu_\lambda|(C\times\{0\})=0$. By {prf:ref}`lem-regular-measures`(2) this
gives $\lambda(B)=0$ for every Baire set $B$ disjoint from $G$.

Conversely suppose the condition on $\lambda$, and let $F\subseteq K_g$ be a closed $G_\delta$ set without spikes. Then $F=C\times\{0\}$ with a closed $G_\delta$ set $C\subseteq L\times\Gamma$. Let $w\in C(K_g)$ with $w\geq0$ and $F=\{w=0\}$. If $(t,g(t))\in C$, then $w(t,g(t),0)=0$ and $w(t,g(t),1)>0$. The
function $w(t,s,j)-w(t,s,0)$ is continuous and vanishes on the base, so by {prf:ref}`prop-graph-porcupine`(1) there are only countably many such $t$, say $t_1,t_2,\dots$. Let $\varepsilon>0$. As $\beta(\{t_i\})=0$, there is $b_i\in C(L)$ with $b_i(t_i)\neq0$ such that the open Baire set
$W_i=\{b_i\neq0\}$ has measure $\beta(W_i)<2^{-i}\varepsilon$. The Baire set $C\setminus\bigcup_i(W_i\times\Gamma)$ is disjoint from $G$, so it has measure zero for $\lambda$, and $\lambda(C)\leq\sum_i\beta(W_i)\leq\varepsilon$. Hence $|\mu_\lambda|(F)=\lambda(C)=0$.

(3) follows from (1), (2), and {prf:ref}`lem-graph-extension`.
:::

(sec-countable-extensions)=
## Extensions of product measures

:::{prf:definition} Countable extension property
:label: def-countable-extension

A probability space $(\Omega,\Sigma,p)$ has the *countable extension property* if for every sequence $(A_n)$ of subsets of $\Omega$ there is a probability measure on the $\sigma$-algebra generated by $\Sigma$ and the sets $A_n$ that extends $p$. If $L$ is a compact Hausdorff space and
$\beta\in P(L)$, this property of $\beta$ refers to the $\sigma$-algebra of the Baire sets of $L$. For a set $I$ let $m_I\in P(\{0,1\}^I)$ be the product of the measures on $\{0,1\}$ that give both points measure $\frac12$.
:::

By {prf:ref}`lem-one-set-extension` a probability measure can be extended to finitely many additional sets. The Baire sets of $\{0,1\}^I$ form the product $\sigma$-algebra, and each of them depends on countably many coordinates only.

:::{prf:lemma}
:label: lem-countable-extension

Let $(\Omega,\Sigma,p)$ be a probability space.

1. $(\Omega,\Sigma,p)$ has the countable extension property if and only if for every map $a\colon\Omega\to S_{\mathbb{C}}$ there is a probability measure on the $\sigma$-algebra generated by $\Sigma$ and the sets $a^{-1}(B)$, $B\subseteq S_{\mathbb{C}}$ Borel, that
   extends $p$. In this case such an extension exists for every map from $\Omega$ to a compact metrizable space.
2. Let $(\Omega',\Sigma',p')$ be a probability space and $q\colon\Omega\to\Omega'$ a map such that for every $B\in\Sigma'$ the set $q^{-1}(B)$ is measurable for the completion of $p$ and has measure $p'(B)$. If $(\Omega,\Sigma,p)$ has the countable extension property, so has $(\Omega',\Sigma',p')$.
3. If Lebesgue measure on $[0,1]$ has the countable extension property, so has every Borel probability measure on a compact metrizable space.
:::

:::{prf:proof}
(1) If $Z$ is a compact metrizable space, $a\colon\Omega\to Z$ a map, and $(U_n)$ a base of the topology of $Z$, the $\sigma$-algebra generated by $\Sigma$ and the sets $a^{-1}(B)$, $B\subseteq Z$ Borel, is generated by $\Sigma$ and the sets $a^{-1}(U_n)$. So the countable extension property
gives an extension of $p$ to it. Conversely suppose that the condition on the maps to $S_{\mathbb{C}}$ holds. Let $A_n\subseteq\Omega$ and let $e\colon\{0,1\}^{\mathbb{N}}\to S_{\mathbb{C}}$ be a
homeomorphism onto its image. Put $a(\omega)=e((z_n)_n)$, where $z_n=1$ if $\omega\in A_n$ and $z_n=0$ otherwise. Then $A_n$ is the preimage under $a$ of the compact set $e(\{z:z_n=1\})$.

(2) Let $A_n\subseteq\Omega'$, and let $\bar p$ be an extension of $p$ to the $\sigma$-algebra generated by $\Sigma$ and the sets $q^{-1}(A_n)$. The completion of $\bar p$ extends the completion of $p$. The sets $D\subseteq\Omega'$ such that $q^{-1}(D)$ is measurable for the completion of $\bar p$ form a $\sigma$-algebra that contains
$\Sigma'$ and the sets $A_n$, and $D\mapsto\bar p(q^{-1}(D))$ is an extension of $p'$ to it.

(3) A compact metrizable space is Borel isomorphic to a Borel subset of $[0,1]$ ({prf:ref}`cor-standard-borel-real`), and every Borel probability measure on $[0,1]$ is the image of Lebesgue measure under its quantile function. So the assertion follows from (2).
:::

The map $(z_n)\mapsto\sum_{n\geq1}z_n2^{-n}$ maps $m_{\mathbb{N}}$ to Lebesgue measure. So $m_{\mathbb{N}}$ has the countable extension property if and only if Lebesgue measure on $[0,1]$ has it.

:::{prf:proposition} Banach–Kuratowski theorem
:label: prop-banach-kuratowski

Assume the Continuum Hypothesis. Then Lebesgue measure on $[0,1]$ does not have the countable extension property.
:::

:::{prf:proof}
Let $(x_\alpha)_{\alpha<\omega_1}$ be an enumeration of $[0,1]$ without repetitions, and $(f_\alpha)_{\alpha<\omega_1}$ an enumeration of the set of the functions $\mathbb{N}\to\mathbb{N}$. For every $\alpha$ the set $\{f_\beta:\beta\leq\alpha\}$ is countable, so there is $g_\alpha\colon\mathbb{N}\to\mathbb{N}$ such that for
every $\beta\leq\alpha$ there is $n$ with $g_\alpha(n)>f_\beta(n)$. Let $A_{n,k}=\{x_\alpha:g_\alpha(n)\leq k\}$. Suppose that $p$ is an extension of Lebesgue measure for which all these sets are measurable. For fixed $n$ they increase with $k$ and have the union $[0,1]$. So there is $f\colon\mathbb{N}\to\mathbb{N}$ such that
the set $A=\bigcap_nA_{n,f(n)}$ has positive measure. Let $f=f_\beta$. If $x_\alpha\in A$, then $g_\alpha(n)\leq f_\beta(n)$ for all $n$, so $\alpha<\beta$. Hence $A$ is countable and $p(A)=0$, a contradiction.
:::

:::{prf:theorem} Porcupines over metrizable spaces
:label: thm-metrizable-graphs

Let $\mathbb{F}=\mathbb{C}$ and $\Gamma=S_{\mathbb{C}}$. The following are equivalent:

1. Lebesgue measure on $[0,1]$ has the countable extension property;
2. for every compact metrizable space $L$, every function $g\colon L\to S_{\mathbb{C}}$, and every $\psi\in H_g^*$, the set $M_\psi(H_g)$ contains an $H_g$-boundary measure that is pseudosupported by $\operatorname{Ch}_{H_g}(K_g)$;
3. for every function $g\colon S_{\mathbb{C}}\to S_{\mathbb{C}}$ the set $M_\psi(H_g)$ contains a measure that is pseudosupported by $\operatorname{Ch}_{H_g}(K_g)$, where $\psi(h)=\int_{S_{\mathbb{C}}}h(t,1,0)\,dt$ for the normalised Haar measure $dt$.

:::

:::{prf:proof}
Clearly (2) implies (3). If (3) holds, then by {prf:ref}`thm-graph-measures`(3) and {prf:ref}`lem-countable-extension`(1) the Haar measure of $S_{\mathbb{C}}$ has the countable extension property, and so has its image under the map $e^{2\pi ix}\mapsto x$, $0\leq x<1$, which is
Lebesgue measure.

Suppose (1), and let $L$, $g$, and $\psi$ be as in (2). By {prf:ref}`thm-boundary-representation` there is an $H_g$-boundary measure $\mu_0\in M_\psi(H_g)$. Let $\mu_1$ and $\mu_2$ be the restrictions of $\mu_0$ to the base and to the set of the spikes. Let $\gamma\in M(L,\mathbb{C})$ be the measure
$\gamma(u)=\int s\,u(t)\,d\mu_1(t,s,0)$. Then $\|\gamma\|\leq\|\mu_1\|$, and $\mu_1(h)=\int h(t,1,0)\,d\gamma(t)$ for $h\in H_g$. If $\gamma=0$, then $\|\mu_2\|\leq\|\psi\|$ and $\mu_2(h)=\psi(h)$ for $h\in H_g$, so $\mu_2\in M_\psi(H_g)$, and $\mu_2$ has the required properties. Let $\gamma\neq0$ and $d\gamma=a\,d|\gamma|$ with a
Borel function $a\colon L\to S_{\mathbb{C}}$. By {prf:ref}`prop-graph-porcupine`(4), $|\gamma|(\{t\})\leq|\mu_1|(\{t\}\times S_{\mathbb{C}}\times\{0\})=0$ for all $t\in L$. By (1) and {prf:ref}`lem-countable-extension`(3) the measure $|\gamma|/\|\gamma\|$ has the countable extension property. So by
{prf:ref}`lem-countable-extension`(1) and {prf:ref}`lem-graph-extension` there is $\lambda\in M^+(L\times S_{\mathbb{C}})$ with the image $|\gamma|$ in $L$ such that $\lambda(B)=0$ for every Borel set $B$ disjoint from the graph of $g$. Define

$$
\mu(f)=\int_{L\times S_{\mathbb{C}}}a(t)\,\bar s\,f(t,s,0)\,d\lambda(t,s)+\mu_2(f)\qquad(f\in C(K_g,\mathbb{C})).
$$

Then $\mu(h)=\int h(t,1,0)\,d\gamma(t)+\mu_2(h)=\mu_0(h)=\psi(h)$ for $h\in H_g$ and $\|\mu\|\leq\|\gamma\|+\|\mu_2\|\leq\|\mu_0\|=\|\psi\|$. So $\mu\in M_\psi(H_g)$. As $|\mu|(\{t\}\times S_{\mathbb{C}}\times\{0\})=|\gamma|(\{t\})=0$ for all $t$, it is an $H_g$-boundary measure by {prf:ref}`prop-graph-porcupine`(4). Let $F$ be a closed
$G_\delta$ set without spikes. As in the proof of {prf:ref}`thm-graph-measures`(2), $F=C\times\{0\}$ where $C$ is closed and $(t,g(t))\in C$ for countably many $t$ only. So $|\mu|(F)=\lambda(C)=0$.
:::

Under the Continuum Hypothesis the properties in the theorem fail by
{prf:ref}`prop-banach-kuratowski`. This can also be proved directly, with a bijection $g$ whose
graph has a countable intersection with every Cantor set in
$S_{\mathbb{C}}\times S_{\mathbb{C}}$.

(sec-complex-pseudosupport)=
## The complex case and the axioms of set theory

:::{prf:lemma}
:label: lem-boundary-trace-extension

Let $\nu$ be a maximal probability measure on a compact convex set $X$, and let $\tilde\nu$ be the measure that it induces on the $\sigma$-algebra $\mathcal{B}$ of the traces of the Baire sets on $\operatorname{ext}X$ ({prf:ref}`cor-boundary-trace`).

1. There are a set $I$ and a map $q\colon\{0,1\}^I\to\operatorname{ext}X$ such that for every $D\in\mathcal{B}$ the set $q^{-1}(D)$ is measurable for the completion of $m_I$ and has measure $\tilde\nu(D)$.
2. If $m_I$ has the countable extension property for every set $I$, so has $(\operatorname{ext}X,\mathcal{B},\tilde\nu)$.
:::

:::{prf:proof}
(1) Call a closed set $C\subseteq X$ *extremal* if every $\mu\in P(X)$ whose barycentre is in $C$ is carried by $C$. Let $\mathcal{C}$ be the set of the sets $C\cap\operatorname{ext}X$, where $C$ is a closed extremal $G_\delta$ set. Every closed extremal set $C\neq\emptyset$ contains an extreme point of
$X$, and $\nu(B)$ is for every Baire set $B\subseteq X$ the supremum of the numbers $\nu(C)$, where $C\subseteq B$ is a closed extremal $G_\delta$ set. So $\tilde\nu(D)$ is the supremum of the numbers $\tilde\nu(C')$,
$C'\in\mathcal{C}$, $C'\subseteq D$, for every $D\in\mathcal{B}$.

Let $\mathcal{C}'\subseteq\mathcal{C}$ be a family such that the intersection of finitely many of its elements is never empty, and let $C$ be the intersection of the corresponding closed extremal sets $C_i$. It is not empty, as $X$ is compact. If the barycentre of $\mu\in P(X)$ is in $C$, then $\mu(X\setminus C_i)=0$ for all $i$. A compact subset of
$X\setminus C$ is covered by finitely many of the sets $X\setminus C_i$, so $\mu(X\setminus C)=0$. Hence $C$ is extremal. So it contains an extreme point, and the intersection of $\mathcal{C}'$ is not empty.

This means that $\tilde\nu$ is a compact measure, that is, a measure with such approximations by
a family of sets with this intersection property. The measure algebra of every probability space
has a measure preserving embedding into that of $m_I$ for some set $I$, and if the measure is
compact, every such embedding is given by a map $q$ as in (1).

(2) follows from (1) and {prf:ref}`lem-countable-extension`(2).
:::

:::{prf:theorem} Pseudosupported measures for complex scalars
:label: thm-complex-pseudosupport

Assume that $m_I$ has the countable extension property for every set $I$. Let $H$ be a separating subspace of $C(K,\mathbb{C})$, $\psi\in H^*$ with $\|\psi\|=1$, and $\nu$ a maximal probability measure on $X$ with barycentre $\psi$. Then there is $\lambda\in P(S_{\mathbb{C}}\times K)$ with
$\theta_*\lambda=\nu$ such that $\lambda(S_{\mathbb{C}}\times F)=0$ for every closed $G_\delta$ set $F\subseteq K$ disjoint from $\operatorname{Ch}_H(K)$. The measure $\mu(f)=\int\alpha f(t)\,d\lambda(\alpha,t)$ is an $H$-boundary measure in $M_\psi(H)$ that is pseudosupported by
$\operatorname{Ch}_H(K)$.
:::

:::{prf:proof}
Let $\mathcal{B}$ and $\tilde\nu$ be as in {prf:ref}`cor-boundary-trace`. By {prf:ref}`lem-phase-map`(2) there are maps $a\colon\operatorname{ext}X\to S_{\mathbb{C}}$ and $\tau\colon\operatorname{ext}X\to\operatorname{Ch}_H(K)$ with $a(y)\varphi(\tau(y))=y$ for all $y$. By
{prf:ref}`lem-boundary-trace-extension`(2) and {prf:ref}`lem-countable-extension`(1) there is an extension $p$ of $\tilde\nu$ for which $a$ is measurable. The conditions of {prf:ref}`lem-section-lift` hold for $(\operatorname{ext}X,p)$, $a$, and $\tau$, since $\int c\,dp=\nu(c)$ for $c\in C(X)$ and $\tau$ has its values in
$\operatorname{Ch}_H(K)$.
:::

:::{prf:proposition} Reduction to the cardinality of the continuum
:label: prop-cube-reflection

If $m_I$ has the countable extension property for one set $I$ of cardinality $2^{\aleph_0}$, then it has this property for every set $I$.
:::

:::{prf:proof}
If $J\subseteq I$, then $m_J$ is the image of $m_I$ under the projection $\{0,1\}^I\to\{0,1\}^J$. So by {prf:ref}`lem-countable-extension`(2) it is enough to show the following: if $I$ has more than $2^{\aleph_0}$ elements and $m_I$ does not have the countable extension property, then $m_{I_*}$ does not have it
for some $I_*\subseteq I$ of cardinality $2^{\aleph_0}$. Let $Z=\{0,1\}^{\mathbb{N}}$, and let $(A_n)$ be a sequence of subsets of $\{0,1\}^I$ such that $m_I$ has no extension to the $\sigma$-algebra generated by the Baire sets and the sets $A_n$. Let $a\colon\{0,1\}^I\to Z$ be the map whose $n$th
coordinate is the indicator function of $A_n$. By {prf:ref}`lem-graph-extension`, for every $\eta\in P(\{0,1\}^I\times Z)$ with the image $m_I$ in $\{0,1\}^I$ there is a Baire set of positive measure for $\eta$ that is disjoint from the graph of $a$.

*Every $\eta\in P(\{0,1\}^I\times Z)$ with the image $m_I$ in $\{0,1\}^I$ is of the form $\zeta\otimes m_{I\setminus J}$, where $J\subseteq I$ is countable and $\zeta$ is the image of $\eta$ in $\{0,1\}^J\times Z$.* For every open and closed set $W\subseteq Z$ let $d_W$ be the density with respect to $m_I$ of the measure
$B\mapsto\eta(B\times W)$, a Baire function on $\{0,1\}^I$. It depends on countably many coordinates only, and $Z$ has countably many open and closed subsets. So there is a countable set $J\subseteq I$ such that all functions $d_W$ depend on the coordinates in $J$ only. If $B_1$ and $B_2$ are Baire sets in $\{0,1\}^J$ and
$\{0,1\}^{I\setminus J}$, then $\eta(B_1\times B_2\times W)=\int_{B_1\times B_2}d_W\,dm_I=\zeta(B_1\times W)\,m_{I\setminus J}(B_2)$.

Now let $J\subseteq I$ be countable and let $\zeta$ be a Borel probability measure on $\{0,1\}^J\times Z$ with the image $m_J$ in $\{0,1\}^J$. The measure $\zeta\otimes m_{I\setminus J}$ has the image $m_I$. Choose a Baire set $B(J,\zeta)\subseteq\{0,1\}^I\times Z$ of positive measure for $\zeta\otimes m_{I\setminus J}$ that is
disjoint from the graph of $a$, and a countable set $S(J,\zeta)\subseteq I$ such that $B(J,\zeta)$ depends only on the coordinates in $S(J,\zeta)$ and on the point of $Z$. A compact metrizable space has at most $2^{\aleph_0}$ Borel probability measures, and a set of cardinality $2^{\aleph_0}$ has $2^{\aleph_0}$ countable subsets. So
there is an increasing family $(I_\xi)_{\xi<\omega_1}$ of subsets of $I$ of cardinality $2^{\aleph_0}$ such that $S(J,\zeta)\subseteq I_{\xi+1}$ for all countable $J\subseteq I_\xi$ and all $\zeta$. Let $I_*$ be its union. Every countable subset of $I_*$ is contained in some $I_\xi$, so $S(J,\zeta)\subseteq I_*$ for all countable $J\subseteq I_*$.

For $x\in\{0,1\}^{I_*}$ let $x'\in\{0,1\}^I$ be the extension of $x$ by zeros, and let $a_*(x)=a(x')$. Suppose that $m_{I_*}$ has the countable extension property. By {prf:ref}`lem-countable-extension`(1) and {prf:ref}`lem-graph-extension` there is $\eta_*\in P(\{0,1\}^{I_*}\times Z)$ with the image $m_{I_*}$ that vanishes on the
Baire sets disjoint from the graph of $a_*$. Then $\eta_*=\zeta\otimes m_{I_*\setminus J}$ for some countable $J\subseteq I_*$ and some $\zeta$. The set $B(J,\zeta)$ is the preimage of a Baire set $B\subseteq\{0,1\}^{I_*}\times Z$, and $\eta_*(B)=(\zeta\otimes m_{I\setminus J})(B(J,\zeta))>0$. If $(x,z)\in B$, then
$(x',z)\in B(J,\zeta)$, so $z\neq a(x')=a_*(x)$. So $B$ is disjoint from the graph of $a_*$, a contradiction.
:::

:::{prf:theorem} Pseudosupported measures and measure extensions
:label: thm-pseudosupport-equivalence

The following are equivalent:

1. $m_I$ has the countable extension property for every set $I$;
2. $m_I$ has the countable extension property for a set $I$ of cardinality $2^{\aleph_0}$;
3. for every compact Hausdorff space $K$, every separating subspace $H$ of $C(K,\mathbb{C})$, and every $\psi\in H^*$ the set $M_\psi(H)$ contains an $H$-boundary measure that is pseudosupported by $\operatorname{Ch}_H(K)$;
4. for every compact Hausdorff space $K$, every separating subspace $H$ of $C(K,\mathbb{C})$, and every $\psi\in H^*$ the set $M_\psi(H)$ contains a measure that is pseudosupported by $\operatorname{Ch}_H(K)$.
:::

:::{prf:proof}
(1) and (2) are equivalent by {prf:ref}`prop-cube-reflection`. (1) implies (3) by {prf:ref}`thm-complex-pseudosupport`, since every $\psi\in H^*$ of norm one is the barycentre of a maximal probability measure by {prf:ref}`thm-maximal-existence`. Clearly (3) implies (4). Suppose (4). If $I$ is finite, all subsets of
$\{0,1\}^I$ are Baire sets. If $I$ is infinite, all points of $L=\{0,1\}^I$ have measure zero for $m_I$. By (4), applied to the spaces $H_g$ for $\Gamma=S_{\mathbb{C}}$ and all functions $g\colon L\to S_{\mathbb{C}}$, and {prf:ref}`thm-graph-measures`(3), $m_I$ can be extended to a measure for which $g$ is measurable. So (1) follows
from {prf:ref}`lem-countable-extension`(1).
:::

:::{prf:corollary} Independence from the axioms of set theory
:label: cor-pseudosupport-independence

If ZFC is consistent, then so are the theories that one obtains from ZFC by adding

1. the properties in {prf:ref}`thm-pseudosupport-equivalence` and those in {prf:ref}`thm-metrizable-graphs`;
2. the negations of these properties.

So over ZFC it is undecidable whether $M_\psi(H)$ contains a measure pseudosupported by $\operatorname{Ch}_H(K)$ for all separating subspaces $H$ of the spaces $C(K,\mathbb{C})$ and all $\psi\in H^*$.
:::

:::{prf:proof}
If $m_{\mathbb{N}}$ has the countable extension property, then so has Lebesgue measure, its image under the map $(z_n)\mapsto\sum_nz_n2^{-n}$. So the properties in {prf:ref}`thm-pseudosupport-equivalence` imply those in {prf:ref}`thm-metrizable-graphs`. If ZFC is consistent, so is ZFC with the Generalised Continuum Hypothesis. In a
model of this theory all the properties fail by {prf:ref}`prop-banach-kuratowski`. If one adds $\aleph_2$ random reals to such a model, then in the extension $m_I$ has the countable extension property for a set $I$ of cardinality $\aleph_2$. In the extension
$2^{\aleph_0}=\aleph_2$. So {prf:ref}`thm-pseudosupport-equivalence`(2) holds there.
:::

That Lebesgue measure has an extension to all subsets of $\mathbb{R}$ is a stronger assumption
than the countable extension property of Lebesgue measure: it is equiconsistent with the
existence of a measurable cardinal. The product measure extension axiom says that for every $I$
the measure $m_I$ can be extended to all subsets of $\{0,1\}^I$ so that the extension is
additive for families of fewer than $2^{\aleph_0}$ disjoint sets. It implies the property in
{prf:ref}`thm-pseudosupport-equivalence`(1), and so does its version for countably additive
extensions. The second version holds after the addition of $\kappa$ random reals, if $\kappa$ is
an $\omega_1$-strongly compact cardinal.

% history

For complex function spaces that contain the constants, Hustad proved in 1971 that every
functional is represented by a measure of the same norm that vanishes on the closed $G_\delta$
sets disjoint from the Choquet boundary {cite:p}`Hustad1971`. Hirsberg observed in 1972 that the
method gives a boundary measure ({cite}`Hirsberg1972`; Section 8 of {cite}`KalendaSpurny2025`).
Fuhr and Phelps treated spaces without constants in 1973; they defined boundary measures by
means of the evaluation map, as in {prf:ref}`def-separating-subspace`, and proved the first
statement of {prf:ref}`thm-boundary-representation` {cite:p}`FuhrPhelps1973`.

Whether such a measure can be chosen to be pseudosupported by the Choquet boundary was asked by
Kalenda and Spurný, in a paper published in 2025 (Question 3.13 of {cite}`KalendaSpurny2025`).
The first two subsections follow this paper in many points: the comparison with spaces that
contain the constants (Remark 3.2 of {cite}`KalendaSpurny2025`), the example of a map $\theta$
that is not injective (Example 3.4(2) of {cite}`KalendaSpurny2025`), the metrizable case
(Observation 3.9 of {cite}`KalendaSpurny2025`), and {prf:ref}`prop-lindelof-pseudosupport` for
an injective $\theta$ (Proposition 3.14 of {cite}`KalendaSpurny2025`). Kalenda and Spurný also
gave a complex counterexample under the Continuum Hypothesis (Question 3.13 and Example 6.17 of
{cite}`KalendaSpurny2025`), with an idea of Marciszewski and Plebanek (Section 6.3 of
{cite}`KalendaSpurny2025`). It is the space of {prf:ref}`def-graph-porcupine` for
$L=\Gamma=S_{\mathbb{C}}$ and a bijection whose graph has a countable intersection with every
Cantor set (Example 6.17 and Lemma 6.18 of {cite}`KalendaSpurny2025`). The porcupine topology
comes from the paper of Bishop and de Leeuw of 1959 (Section VII of {cite}`BishopDeLeeuw1959`).
The spaces for $\Gamma=\{1\}$ belong to a family studied by Kalenda and Spurný (Section 6.2 of
{cite}`KalendaSpurny2025`) after a construction of Stacey (Theorem 3 of {cite}`Stacey1979`).

The results for real scalars, for countable fibres, and for complex scalars, the reduction to
measure extensions, and the independence from the axioms of set theory
({prf:ref}`thm-real-pseudosupport`, {prf:ref}`thm-countable-phase-fibres`,
{prf:ref}`thm-graph-measures`, {prf:ref}`thm-metrizable-graphs`,
{prf:ref}`thm-complex-pseudosupport`, and {prf:ref}`thm-pseudosupport-equivalence`,
{prf:ref}`prop-lindelof-pseudosupport` and {prf:ref}`prop-cube-reflection`, and
{prf:ref}`cor-countable-phase-fibres` and {prf:ref}`cor-pseudosupport-independence`) are due to
Lupini, in a preprint of 2026 that has not been refereed {cite:p}`LupiniBoundaryMeasures2026`.
They answer the question of Kalenda and Spurný. Some of them are more general here: the preprint
states {prf:ref}`thm-graph-measures` for the Haar measure of $S_{\mathbb{C}}$ and uses it for
products of two-point spaces, and it states {prf:ref}`thm-metrizable-graphs` with
$L=S_{\mathbb{C}}$ in part (2). It also contains the other proof of
{prf:ref}`thm-real-pseudosupport` that is mentioned after the theorem.

The extension of measures by additional sets has a longer history. Banach and Kuratowski proved
in 1929, under the Continuum Hypothesis, that a countably additive measure on all subsets of an
interval that vanishes at the points is zero. The proof uses only countably many sets, which
gives {prf:ref}`prop-banach-kuratowski` ({cite}`BanachKuratowski1929`; {cite}`Carlson1984`).
That a measure can always be extended to one more set is contained in the paper of Łoś and
Marczewski of 1949 on extensions of measures {cite:p}`LosMarczewski1949`. Kodaira and Kakutani
used graphs of outer measure one in 1950 to extend Lebesgue measure (Sections 4, 6, and 8 of
{cite}`KodairaKakutani1950`); see also Lemma 3 of {cite}`Kharazishvili2006`. The countable
extension property is consistent with ZFC by a theorem of Carlson of 1984 {cite:p}`Carlson1984`,
and the Generalised Continuum Hypothesis by a theorem announced by Gödel in 1938
{cite:p}`Godel1938`. Solovay proved that an extension of Lebesgue measure to all sets of real
numbers is equiconsistent with a measurable cardinal (Theorem 2 of {cite}`Solovay1971`). For the
product measure extension axiom see the treatise of Fremlin (545A and 545B of
{cite}`Fremlin2015`), which with its third volume {cite:p}`Fremlin2002` is also the source for
compact measures and for measure algebras; its consistency was derived by Kunen from a strongly
compact cardinal, and the version for countably additive extensions was studied by Bagaria and
da Silva (Definition 2.6 and Theorem 2.10 of {cite}`BagariaDaSilva2023`). The facts on maximal
measures are taken from the book of Lukeš, Malý, Netuka, and Spurný
{cite:p}`LukesMalyNetukaSpurny2010`.
