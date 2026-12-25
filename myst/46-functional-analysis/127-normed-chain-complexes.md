(sec-normed-chain-complexes)=
# Normed chain complexes

A normed chain complex is a chain complex of normed spaces with bounded differentials. The norm of the chains gives a seminorm on the homology, which measures how small a cycle in a given homology class can be. The bounded functionals on the chains form a second complex, whose cohomology is called bounded cohomology. For complexes of vector spaces without a norm, the cohomology of the dual complex is the dual of the homology. For normed complexes this fails, because the image of a bounded operator need not be closed. The results of this page say what remains true.

This page contains

- the seminorm on the homology of a normed chain complex, and its behaviour under completion ({prf:ref}`prop-completion-normed-complex`);
- the bounded cohomology of a normed chain complex, and the formula for the seminorm in terms of bounded cohomology ({prf:ref}`thm-duality-homology-seminorm`);
- the uniform boundary condition, which decides when the seminorms are norms and when bounded cohomology is dual to homology ({prf:ref}`thm-uniform-boundary-condition`);
- criteria for the injectivity of the comparison map ({prf:ref}`thm-comparison-map-injective`) and for isomorphisms in homology ({prf:ref}`thm-translation-principle`).

Throughout, all vector spaces are real, and $X^*$ is the space of the bounded linear functionals on a normed space $X$. For a subset $A$ of $X$ and $x\in X$ we write $\operatorname{dist}(x,A)=\inf\{\|x-a\|:a\in A\}$. We use the notions of [](#sec-chain-complexes) with $R=\mathbb{R}$. A cochain complex $C$ becomes a chain complex if $C^n$ is placed in degree $-n$, so all statements on chain complexes also apply to cochain complexes.

## The seminorm on homology

:::{prf:definition} Normed chain complexes
:label: def-normed-chain-complex

A *normed chain complex* is a chain complex $C$ of real vector spaces with a norm on every $C_n$ such that all differentials $d_n\colon C_n\to C_{n-1}$ are bounded. It is a *Banach chain complex* if every $C_n$ is a Banach space. A chain map $f\colon C\to D$ of normed chain complexes is *bounded* if every $f_n\colon C_n\to D_n$ is bounded. Normed cochain complexes, Banach cochain complexes, and their bounded chain maps are defined in the same way.
:::

The constants $\|d_n\|$ and $\|f_n\|$ may depend on $n$. The spaces $Z_n(C)=\ker d_n$ of cycles are closed in $C_n$, but the spaces $B_n(C)=\operatorname{im}d_{n+1}$ of boundaries need not be closed.

:::{prf:definition} Seminorm on homology
:label: def-homology-seminorm

Let $C$ be a normed chain complex and $n$ an integer. For $\alpha\in H_n(C)$ let

$$
\|\alpha\|=\inf\{\|z\|:z\in Z_n(C),\ [z]=\alpha\}.
$$

A linear functional $\lambda$ on $H_n(C)$ is *bounded* if there is a constant $K\ge0$ with $|\lambda(\alpha)|\le K\|\alpha\|$ for all $\alpha\in H_n(C)$. The least such $K$ is written $\|\lambda\|$, and $H_n(C)^*$ is the normed space of the bounded linear functionals on $H_n(C)$. The cohomology of a normed cochain complex has a seminorm that is defined in the same way. A linear map between such spaces is *isometric* if it preserves the seminorms.
:::

:::{prf:proposition} Properties of the seminorm
:label: prop-homology-seminorm

Let $C$ be a normed chain complex and $n$ an integer.

1. The function $\alpha\mapsto\|\alpha\|$ is a seminorm on $H_n(C)$, and for every $z\in Z_n(C)$ we have $\|[z]\|=\operatorname{dist}(z,B_n(C))$. So $\|[z]\|=0$ if and only if $z$ is in the closure of $B_n(C)$.
1. The seminorm on $H_n(C)$ is a norm if and only if $B_n(C)$ is closed in $C_n$. If this is so and $C_n$ is a Banach space, then $H_n(C)$ is a Banach space.
1. Let $f\colon C\to D$ be a bounded chain map of normed chain complexes. Then $\|H_n(f)(\alpha)\|\le\|f_n\|\,\|\alpha\|$ for every $\alpha\in H_n(C)$.
1. Let $\pi\colon Z_n(C)\to H_n(C)$ be the map $z\mapsto[z]$. The map $\lambda\mapsto\lambda\circ\pi$ is an isometric isomorphism from $H_n(C)^*$ onto the space of the bounded functionals on $Z_n(C)$ that vanish on $B_n(C)$.

:::

:::{prf:proof}
The cycles in the class $[z]$ are the elements $z-b$ with $b\in B_n(C)$. This gives $\|[z]\|=\operatorname{dist}(z,B_n(C))$, and the rest of (1) follows.

For (2), the space $Z_n(C)$ is closed in $C_n$. So the closure of $B_n(C)$ is contained in $Z_n(C)$, and by (1) the seminorm is a norm if and only if $B_n(C)$ is equal to its closure. In this case $H_n(C)=Z_n(C)/B_n(C)$ has the quotient norm. If $C_n$ is a Banach space, then so is $Z_n(C)$, and $H_n(C)$ is a Banach space by {prf:ref}`prop-quotient-space`.

If $z$ is a cycle in the class $\alpha$, then $f_n(z)$ is a cycle in the class $H_n(f)(\alpha)$, and $\|f_n(z)\|\le\|f_n\|\,\|z\|$. This proves (3).

For (4), let $\lambda\in H_n(C)^*$. Then $|\lambda([z])|\le\|\lambda\|\,\|[z]\|\le\|\lambda\|\,\|z\|$, so $\|\lambda\circ\pi\|\le\|\lambda\|$. Conversely, let $\mu$ be a bounded functional on $Z_n(C)$ that vanishes on $B_n(C)$. Then $\mu=\lambda\circ\pi$ for exactly one linear functional $\lambda$ on $H_n(C)$. For $z\in Z_n(C)$ and $b\in B_n(C)$ we have $|\lambda([z])|=|\mu(z-b)|\le\|\mu\|\,\|z-b\|$. The infimum over $b$ gives $|\lambda([z])|\le\|\mu\|\,\|[z]\|$, so $\|\lambda\|\le\|\mu\|$.
:::

:::{prf:proposition} Dense subcomplexes and completion
:label: prop-completion-normed-complex

1. Let $D$ be a normed chain complex, and let $C$ be a subcomplex such that $C_n$ is dense in $D_n$ for every $n$. Then the map $H_n(C)\to H_n(D)$ that is induced by the inclusion is isometric for every $n$.
1. Let $C$ be a normed chain complex. For every $n$ let $\widehat{C}_n$ be the completion of $C_n$, that is, the closure of $C_n$ in its bidual. The differentials of $C$ extend uniquely to bounded operators $\widehat{C}_n\to\widehat{C}_{n-1}$, and with them $\widehat{C}$ is a Banach chain complex, the *completion* of $C$. The map $H_n(C)\to H_n(\widehat{C})$ is isometric, and restriction to $C_n$ is an isometric isomorphism from $(\widehat{C}_n)^*$ onto $(C_n)^*$.

:::

:::{prf:proof}
For (1), let $z\in Z_n(C)$, and let $\alpha$ and $\alpha'$ be its classes in $H_n(C)$ and in $H_n(D)$. We have $\|\alpha'\|\le\|\alpha\|$. Let $\varepsilon>0$. By {prf:ref}`prop-homology-seminorm`(1) there is a $w\in D_{n+1}$ with $\|z-d_{n+1}(w)\|\le\|\alpha'\|+\varepsilon$. Since $C_{n+1}$ is dense in $D_{n+1}$, there is a $c\in C_{n+1}$ with $\|d_{n+1}\|\,\|w-c\|\le\varepsilon$. Then

$$
\|\alpha\|\le\|z-d_{n+1}(c)\|\le\|z-d_{n+1}(w)\|+\|d_{n+1}(w-c)\|\le\|\alpha'\|+2\varepsilon.
$$

So $\|\alpha\|\le\|\alpha'\|$.

For (2), let $Y$ be a Banach space. A bounded operator $T\colon C_n\to Y$ maps Cauchy sequences to Cauchy sequences. So it has a unique continuous extension $\widehat{C}_n\to Y$, which is linear and has the same norm. This applies to $d_n\colon C_n\to\widehat{C}_{n-1}$ and to the elements of $(C_n)^*$. The composition of two extended differentials is zero, since it is continuous and vanishes on a dense subspace. The remaining claim is (1) for $D=\widehat{C}$.
:::

## Bounded cohomology and duality

:::{prf:definition} Bounded cohomology of a normed chain complex
:label: def-bounded-cohomology-complex

Let $C$ be a normed chain complex. The *dual complex* $C^*$ is the cochain complex with the spaces $(C^*)^n=(C_n)^*$, with the norms of the dual spaces, and the differentials

$$
\delta^n\colon(C_n)^*\to(C_{n+1})^*,\qquad\delta^n(\varphi)=\varphi\circ d_{n+1}.
$$

It is a Banach cochain complex with $\|\delta^n\|\le\|d_{n+1}\|$. Its cohomology $H_b^n(C)=H^n(C^*)$, with the seminorm of {prf:ref}`def-homology-seminorm`, is the *bounded cohomology* of $C$. For $\beta=[\varphi]\in H_b^n(C)$ and $\alpha=[z]\in H_n(C)$ we write $\langle\beta,\alpha\rangle=\varphi(z)$. The complex $C^*$ is a subcomplex of the complex $\mathrm{Hom}(C,\mathbb{R})$ of all linear functionals. The map

$$
H_b^n(C)\to H^n(\mathrm{Hom}(C,\mathbb{R}))
$$

that is induced by the inclusion is the *comparison map*.
:::

The number $\langle\beta,\alpha\rangle$ does not depend on the choice of $\varphi$ and $z$, because it is the value at $\alpha$ of the image of $\beta$ under the comparison map and the evaluation map $\kappa$ of {prf:ref}`prop-evaluation-pairing`. A bounded chain map $f\colon C\to D$ gives a bounded chain map $D^*\to C^*$, $\psi\mapsto\psi\circ f_n$, and hence linear maps $f^*\colon H_b^n(D)\to H_b^n(C)$ with $\langle f^*\beta,\alpha\rangle=\langle\beta,H_n(f)(\alpha)\rangle$. By {prf:ref}`prop-completion-normed-complex`(2) the complexes $C$ and $\widehat{C}$ have the same bounded cohomology.

:::{prf:theorem} Duality for the seminorm
:label: thm-duality-homology-seminorm

Let $C$ be a normed chain complex and $n$ an integer.

1. We have $|\langle\beta,\alpha\rangle|\le\|\beta\|\,\|\alpha\|$ for all $\beta\in H_b^n(C)$ and $\alpha\in H_n(C)$. So $\beta\mapsto\langle\beta,\cdot\rangle$ is a linear map

   $$
   \kappa_b\colon H_b^n(C)\to H_n(C)^*
   $$

   with $\|\kappa_b(\beta)\|\le\|\beta\|$. The kernel of $\kappa_b$ consists of the classes of the bounded functionals on $C_n$ that vanish on $Z_n(C)$.
1. For every $\lambda\in H_n(C)^*$ there is a $\beta\in H_b^n(C)$ with $\kappa_b(\beta)=\lambda$ and $\|\beta\|=\|\lambda\|$. In particular $\kappa_b$ is surjective.
1. For every $\alpha\in H_n(C)$ we have

   $$
   \|\alpha\|=\max\{\langle\beta,\alpha\rangle:\beta\in H_b^n(C),\ \|\beta\|\le1\}.
   $$

:::

:::{prf:proof}
If $\varphi$ is a cocycle in the class $\beta$ and $z$ is a cycle in the class $\alpha$, then $|\langle\beta,\alpha\rangle|=|\varphi(z)|\le\|\varphi\|\,\|z\|$. The infimum over $\varphi$ and $z$ gives the inequality in (1). We have $\kappa_b([\varphi])=0$ if and only if $\varphi$ vanishes on $Z_n(C)$. Conversely, every bounded functional on $C_n$ that vanishes on $Z_n(C)$ vanishes on $B_n(C)$, so it is a cocycle.

For (2), let $\mu(z)=\lambda([z])$ for $z\in Z_n(C)$. By {prf:ref}`prop-homology-seminorm`(4) this is a bounded functional on $Z_n(C)$ with the norm $\|\lambda\|$ that vanishes on $B_n(C)$. By the Hahn–Banach theorem it has an extension $\varphi\in(C_n)^*$ with $\|\varphi\|=\|\lambda\|$. Since $\varphi$ vanishes on $B_n(C)$, it is a cocycle. Its class $\beta$ satisfies $\kappa_b(\beta)=\lambda$ and $\|\beta\|\le\|\varphi\|=\|\lambda\|$, and $\|\lambda\|\le\|\beta\|$ by (1).

For (3), the numbers $\langle\beta,\alpha\rangle$ with $\|\beta\|\le1$ are at most $\|\alpha\|$ by (1). It remains to find a $\beta$ with $\|\beta\|\le1$ and $\langle\beta,\alpha\rangle=\|\alpha\|$. If $\|\alpha\|=0$, take $\beta=0$. Otherwise let $\alpha=[z]$. Then $z\notin B_n(C)$, and we can define a linear functional on $\mathbb{R}z+B_n(C)$ by $g(tz+b)=t\|\alpha\|$ for $t\in\mathbb{R}$ and $b\in B_n(C)$. We have $|g(tz+b)|=\|t\alpha\|\le\|tz+b\|$, so $\|g\|\le1$. By the Hahn–Banach theorem $g$ has an extension $\varphi\in(C_n)^*$ with $\|\varphi\|\le1$. It vanishes on $B_n(C)$, so it is a cocycle, and its class $\beta$ has the desired properties.
:::

So the seminorm on homology is determined by bounded cohomology. In the other direction, the seminorm on $H_b^n(C)$ is in general not determined by $H_n(C)$, because $\kappa_b$ need not be injective ({prf:ref}`ex-non-closed-boundaries`).

## The uniform boundary condition

:::{prf:definition} Uniform boundary condition
:label: def-uniform-boundary-condition

Let $q$ be an integer. A normed chain complex $C$ satisfies the *uniform boundary condition* in degree $q$ if there is a constant $K\ge0$ such that for every boundary $b\in B_q(C)$ there is a chain $c\in C_{q+1}$ with $d_{q+1}(c)=b$ and $\|c\|\le K\|b\|$.
:::

:::{prf:theorem} Closed boundaries
:label: thm-uniform-boundary-condition

Let $C$ be a Banach chain complex and $q$ an integer. The following conditions are equivalent.

- (a) The complex $C$ satisfies the uniform boundary condition in degree $q$.
- (b) The seminorm on $H_q(C)$ is a norm.
- (c) The seminorm on $H_b^{q+1}(C)$ is a norm.
- (d) The map $\kappa_b\colon H_b^{q+1}(C)\to H_{q+1}(C)^*$ is injective.

If they hold, then $\kappa_b\colon H_b^{q+1}(C)\to H_{q+1}(C)^*$ is an isometric isomorphism.
:::

:::{prf:proof}
Let $T=d_{q+1}\colon C_{q+1}\to C_q$. Its image is $B_q(C)$, its kernel is $Z_{q+1}(C)$, and its adjoint is $T^*=\delta^q$, with the image $B^{q+1}(C^*)$.

By {prf:ref}`prop-homology-seminorm`(2) condition (b) says that $B_q(C)$ is closed. If this is so, then $T$ is a surjection onto the Banach space $B_q(C)$, and it induces an isomorphism $C_{q+1}/Z_{q+1}(C)\cong B_q(C)$ by {prf:ref}`cor-inverse-mapping`(2). The boundedness of its inverse gives (a). Conversely, if (a) holds, then the bijection $C_{q+1}/Z_{q+1}(C)\to B_q(C)$ that is induced by $T$ has a bounded inverse. So $B_q(C)$ is complete, and hence closed.

By the closed range theorem the image of $T$ is closed if and only if the image of $T^*$ is closed, and if and only if the image of $T^*$ is the set $Z_{q+1}(C)^\perp$ of the bounded functionals on $C_{q+1}$ that vanish on $Z_{q+1}(C)$. The second condition is (c), by {prf:ref}`prop-homology-seminorm`(2). By {prf:ref}`thm-duality-homology-seminorm`(1) the kernel of $\kappa_b$ is $Z_{q+1}(C)^\perp/B^{q+1}(C^*)$, so the third condition is (d).

If $\kappa_b$ is injective, it is bijective by {prf:ref}`thm-duality-homology-seminorm`(2). By the same statement every $\lambda$ is the image of a class of the same norm. This class is unique, so $\kappa_b$ is isometric.
:::

:::{prf:corollary} Vanishing of homology and of bounded cohomology
:label: cor-duality-vanishing

Let $C$ be a Banach chain complex and $q$ an integer.

1. If $H_q(C)=0$ and $H_{q+1}(C)=0$, then $H_b^{q+1}(C)=0$.
1. If $H_b^q(C)=0$ and $H_b^{q+1}(C)=0$, then $H_q(C)=0$.
1. We have $H_n(C)=0$ for all $n$ if and only if $H_b^n(C)=0$ for all $n$.

:::

:::{prf:proof}
If $H_q(C)=0$, its seminorm is a norm. By {prf:ref}`thm-uniform-boundary-condition` the space $H_b^{q+1}(C)$ is isomorphic to $H_{q+1}(C)^*$, and (1) follows. For (2), the seminorm on $H_b^{q+1}(C)=0$ is a norm, so the seminorm on $H_q(C)$ is a norm. Since $H_b^q(C)=0$, this norm is zero by {prf:ref}`thm-duality-homology-seminorm`(3), and so $H_q(C)=0$. Part (3) follows from (1) and (2).
:::

For complexes that are not complete, the uniform boundary condition is related to the comparison map.

:::{prf:theorem} Injectivity of the comparison map
:label: thm-comparison-map-injective

Let $C$ be a normed chain complex with the completion $\widehat{C}$, and let $q$ be an integer. The following conditions are equivalent.

- (a) The complex $C$ satisfies the uniform boundary condition in degree $q$.
- (b) The complex $\widehat{C}$ satisfies the uniform boundary condition in degree $q$, and $Z_{q+1}(C)$ is dense in $Z_{q+1}(\widehat{C})$.
- (c) The comparison map $H_b^{q+1}(C)\to H^{q+1}(\mathrm{Hom}(C,\mathbb{R}))$ is injective.

:::

:::{prf:proof}
We write $d$ for $d_{q+1}$ and for its extension to $\widehat{C}_{q+1}$.

Assume (a) with the constant $K$, and let $\varphi$ be a bounded cocycle on $C_{q+1}$ whose class is in the kernel of the comparison map. So $\varphi=\psi\circ d$ for a linear functional $\psi$ on $C_q$. For $b\in B_q(C)$ choose $c\in C_{q+1}$ with $d(c)=b$ and $\|c\|\le K\|b\|$. Then $|\psi(b)|=|\varphi(c)|\le K\|\varphi\|\,\|b\|$. So the restriction of $\psi$ to $B_q(C)$ is bounded. By the Hahn–Banach theorem it has an extension $\psi'\in(C_q)^*$. Then $\varphi=\psi'\circ d$ is the coboundary of a bounded functional. This proves (c).

Assume (c). Let $E=C_{q+1}/Z_{q+1}(C)$ with the quotient norm. The map $d$ induces a bijection $D\colon E\to B_q(C)$. Let $A=\{e\in E:\|D(e)\|\le1\}$. We claim that $\lambda(A)$ is bounded for every $\lambda\in E^*$. Let $\varphi(c)=\lambda(c+Z_{q+1}(C))$ for $c\in C_{q+1}$. This is a bounded functional that vanishes on $Z_{q+1}(C)$, so it is a cocycle. The linear functional $\lambda\circ D^{-1}$ on $B_q(C)$ has a linear extension $\psi$ to $C_q$, and $\varphi=\psi\circ d$. By (c) there is a $\psi'\in(C_q)^*$ with $\varphi=\psi'\circ d$, that is, $\lambda=\psi'\circ D$. So $|\lambda(e)|\le\|\psi'\|$ for $e\in A$, which proves the claim. We regard $A$ as a set of functionals on the Banach space $E^*$. By {prf:ref}`cor-weakly-bounded` there is a constant $K$ with $\|e\|\le K$ for all $e\in A$, and so $\|e\|\le K\|D(e)\|$ for all $e\in E$. This gives (a) with the constant $K+1$.

Assume (a) with the constant $K$. Let $z\in Z_{q+1}(\widehat{C})$, and let $(c_k)$ be a sequence in $C_{q+1}$ that converges to $z$. Then $d(c_k)$ converges to $0$. Choose $c'_k\in C_{q+1}$ with $d(c'_k)=d(c_k)$ and $\|c'_k\|\le K\|d(c_k)\|$. The cycles $c_k-c'_k\in Z_{q+1}(C)$ converge to $z$, so $Z_{q+1}(C)$ is dense in $Z_{q+1}(\widehat{C})$. Now let $w\in\widehat{C}_{q+1}$ with $d(w)\ne0$, and let $(c_k)$ be a sequence in $C_{q+1}$ that converges to $w$. With $c'_k$ as before we have

$$
\operatorname{dist}(c_k,Z_{q+1}(\widehat{C}))\le\|c'_k\|\le K\|d(c_k)\|.
$$

In the limit $\operatorname{dist}(w,Z_{q+1}(\widehat{C}))\le K\|d(w)\|$. So there is a $w'\in\widehat{C}_{q+1}$ with $d(w')=d(w)$ and $\|w'\|\le(K+1)\|d(w)\|$. This proves (b).

Assume (b), and let $K$ be the constant for $\widehat{C}$. Let $b\in B_q(C)$ with $b\ne0$, and let $c\in C_{q+1}$ with $d(c)=b$. There is a $w\in\widehat{C}_{q+1}$ with $d(w)=b$ and $\|w\|\le K\|b\|$. Then $c-w\in Z_{q+1}(\widehat{C})$, and there is a $z\in Z_{q+1}(C)$ with $\|c-w-z\|\le\|b\|$. We have $d(c-z)=b$ and $\|c-z\|\le(K+1)\|b\|$. This proves (a).
:::

## Isomorphisms

:::{prf:theorem} Isomorphisms in homology and in bounded cohomology
:label: thm-translation-principle

Let $f\colon C\to D$ be a bounded chain map of normed chain complexes.

1. If $C$ and $D$ are Banach chain complexes, then $H_n(f)\colon H_n(C)\to H_n(D)$ is an isomorphism for every $n$ if and only if $f^*\colon H_b^n(D)\to H_b^n(C)$ is an isomorphism for every $n$.
1. Let $n$ be an integer such that $f^*\colon H_b^n(D)\to H_b^n(C)$ is an isometric isomorphism. Then $H_n(f)\colon H_n(C)\to H_n(D)$ is isometric.

:::

:::{prf:proof}
For (1), let $E=\operatorname{cone}(f)$ be the mapping cone, with the norm $\|(c,y)\|=\|c\|+\|y\|$ on $E_n=C_{n-1}\oplus D_n$. It is a Banach chain complex. By {prf:ref}`prop-mapping-cone`(1) and {prf:ref}`cor-duality-vanishing`(3) all maps $H_n(f)$ are isomorphisms if and only if $H_b^n(E)=0$ for all $n$.

We compute the complex $E^*$. A bounded functional on $E_n$ is a pair $(\varphi,\psi)$ with $\varphi\in(C_{n-1})^*$ and $\psi\in(D_n)^*$, and the formula for the differential of the mapping cone gives

$$
\delta(\varphi,\psi)=(\psi\circ f_n-\varphi\circ d_n,\ \psi\circ d_{n+1}).
$$

Let $C'$ be the cochain complex with the spaces $(C')^n=(C_{n-1})^*$ and the differentials $\varphi\mapsto-\varphi\circ d_n$. Then $H^n(C')=H_b^{n-1}(C)$. The maps $\varphi\mapsto(\varphi,0)$ and $(\varphi,\psi)\mapsto\psi$ form an exact sequence $0\to C'\to E^*\to D^*\to0$ of cochain complexes. We determine the connecting homomorphism $H_b^n(D)\to H^{n+1}(C')=H_b^n(C)$ of its long exact sequence. Let $\psi\in(D_n)^*$ be a cocycle. It is the image of $(0,\psi)$, and $\delta(0,\psi)=(\psi\circ f_n,0)$. So the connecting homomorphism is $f^*$. By {prf:ref}`thm-long-exact-homology-sequence`(2) we have $H_b^n(E)=0$ for all $n$ if and only if $f^*\colon H_b^n(D)\to H_b^n(C)$ is an isomorphism for every $n$.

For (2), let $\alpha\in H_n(C)$. By {prf:ref}`thm-duality-homology-seminorm`(3)

$$
\|H_n(f)(\alpha)\|=\max\{\langle f^*\beta,\alpha\rangle:\beta\in H_b^n(D),\ \|\beta\|\le1\}.
$$

Since $f^*$ is an isometric bijection, the classes $f^*\beta$ with $\|\beta\|\le1$ are all classes in $H_b^n(C)$ of seminorm at most $1$. So the right-hand side is $\|\alpha\|$.
:::

:::{prf:example} Boundaries that are not closed
:label: ex-non-closed-boundaries

Let $C$ be the Banach chain complex with $C_1=C_0=\ell^1$, with all other spaces zero, and with $d_1(x)=(x_k/k)_{k\ge1}$.

1. The map $d_1$ is injective, so $H_1(C)=0$. Its image contains all sequences with finite support, so it is dense in $\ell^1$. It does not contain the sequence $(1/k^2)_k$, because $(1/k)_k$ is not in $\ell^1$. So $H_0(C)\ne0$, and its seminorm is zero.
1. We have $(\ell^1)^*=\ell^\infty$ by {prf:ref}`thm-sequence-space-duals`, and $\delta^0(y)=(y_k/k)_k$ for $y\in\ell^\infty$. The closure of the image of $\delta^0$ in $\ell^\infty$ is $c_0$. So the seminorm of the class of $y$ in $H_b^1(C)$ is $\operatorname{dist}(y,c_0)=\limsup_k|y_k|$. In particular $H_b^1(C)\ne0$, although $H_1(C)=0$, and the map $\kappa_b\colon H_b^1(C)\to H_1(C)^*$ is not injective.
1. Let $f\colon C\to C$ be multiplication by $2$. Then $H_n(f)$ is an isometric isomorphism for every $n$, because the only homology group that is not zero has the seminorm zero. The map $f^*$ on $H_b^1(C)$ is multiplication by $2$, which is an isomorphism but is not isometric. So the converse of {prf:ref}`thm-translation-principle`(2) does not hold.

:::

% history

Johnson proved in a memoir of 1972 that a sequence of two bounded operators between Banach spaces is exact with a closed second image if and only if the adjoint sequence has the same property. The memoir uses this to compare the homology and the cohomology of Banach algebras (Proposition 1.2 and Corollary 1.3 of {cite}`Johnson1972`). Gromov used the seminorm on the singular homology of a space in 1982 and observed that it is dual to the supremum norm on cohomology by the Hahn–Banach theorem (pp. 16–17 of {cite}`Gromov1982`). Mitsumatsu studied chain complexes of Banach spaces and their pairing with the dual complex in 1984 (Section 1 of {cite}`Mitsumatsu1984`).

The uniform boundary condition is from the paper of Matsumoto and Morita of 1985. It contains {prf:ref}`thm-uniform-boundary-condition` and {prf:ref}`thm-comparison-map-injective` and {prf:ref}`cor-duality-vanishing`, stated for the complexes of spaces and of groups (Section 2 of {cite}`MatsumotoMorita1985`). L\"oh applied these results to mapping cones in 2008 and obtained {prf:ref}`thm-translation-principle`, which is called the translation principle there, and {prf:ref}`ex-non-closed-boundaries`(3) {cite:p}`Loeh2008`. The page follows this paper and Chapter 6 of the book of Frigerio {cite:p}`Frigerio2017`. The proof given here that the injectivity of the comparison map implies the uniform boundary condition uses the uniform boundedness principle.
% formalisation-note

Normed chain complexes and their bounded cohomology are not formalised in Mathlib or in Tau Ceti. Tau Ceti defines the $\ell^1$-seminorm on the homology of a simplicial set, in the file `AlgebraicTopology/SimplicialSet/Homology/L1Norm.lean`, and proves its behaviour under chain maps. This is the seminorm of {prf:ref}`def-homology-seminorm` for the complex of simplicial chains with the $\ell^1$-norm.
