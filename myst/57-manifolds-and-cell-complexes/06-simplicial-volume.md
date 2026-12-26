(sec-simplicial-volume)=
# Simplicial volume

The simplicial volume of a closed oriented manifold is the infimum of the sums of the absolute values of the coefficients of the real cycles that represent its fundamental class. It measures how many singular simplices are needed to build the manifold, and it depends only on the homotopy type. For example, it is zero for all spheres and tori, and it is $4g-4$ for a surface of genus $g\ge2$.

This page contains

- the definition, the relation with the degrees of maps, and the behaviour under coverings ({prf:ref}`prop-simplicial-volume-degree`);
- the description by bounded cohomology ({prf:ref}`prop-simplicial-volume-duality`), and the theorem that the simplicial volume depends only on the image of the fundamental class in the homology of the fundamental group ({prf:ref}`thm-simplicial-volume-fundamental-group`);
- estimates for products ({prf:ref}`thm-simplicial-volume-product`), and additivity for connected sums in dimension at least $3$ ({prf:ref}`thm-simplicial-volume-connected-sum`);
- the straightening of simplices, and the simplicial volume of hyperbolic manifolds ({prf:ref}`thm-simplicial-volume-hyperbolic`) and of surfaces ({prf:ref}`thm-simplicial-volume-surfaces`).

Throughout, homology and cohomology are taken with real coefficients unless something else is said, and all manifolds have dimension at least $1$. We use the notions of [](#sec-bounded-cohomology-of-spaces) and [](#sec-orientations-and-fundamental-classes). In particular $[M]_{\mathbb{R}}\in H_n(M)$ is the real fundamental class of a closed connected oriented $n$-manifold $M$, and $\|\cdot\|$ is the $\ell^1$-seminorm on homology or the seminorm on bounded cohomology.

## Definition and degrees of maps

:::{prf:definition} Simplicial volume
:label: def-simplicial-volume

Let $M$ be a closed connected oriented $n$-manifold. The *simplicial volume* of $M$ is the $\ell^1$-seminorm of its real fundamental class,

$$
\begin{aligned}
\|M\|&=\|[M]_{\mathbb{R}}\|\\
&=\inf\Bigl\{\sum_j|a_j|:\sum_ja_j\sigma_j\in C_n(M;\mathbb{R})\text{ is a cycle in the class }[M]_{\mathbb{R}}\Bigr\}.
\end{aligned}
$$
:::

The simplicial volume does not depend on the orientation, since $\|{-\alpha}\|=\|\alpha\|$. So it is defined for every closed connected orientable manifold. The infimum is taken over cycles with real coefficients. With integral coefficients one would always obtain a number that is at least $1$.

:::{prf:proposition} Degrees and coverings
:label: prop-simplicial-volume-degree

Let $M$ and $N$ be closed connected oriented $n$-manifolds.

1. If $f\colon M\to N$ is a continuous map, then $|\deg(f)|\cdot\|N\|\le\|M\|$.
1. If $M$ and $N$ are homotopy equivalent, then $\|M\|=\|N\|$.
1. If there is a covering map $M\to N$ with $d$ sheets, then $\|M\|=d\,\|N\|$.
1. If there is a continuous map $f\colon M\to M$ with $|\deg(f)|\ge2$, then $\|M\|=0$.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-bounded-cohomology-spaces-functoriality` we have $|\deg(f)|\cdot\|N\|=\|f_*[M]_{\mathbb{R}}\|\le\|M\|$. Part (2) follows, since the degree of a homotopy equivalence is $1$ or $-1$.

(3) Let $p\colon M\to N$ be a covering map with $d$ sheets. By (1) and {prf:ref}`prop-degree-manifolds`(3) we have $d\,\|N\|\le\|M\|$. We can assume that $M$ has the orientation that comes from $N$. By {prf:ref}`thm-lifting-criterion` every singular simplex $\sigma$ in $N$ has exactly $d$ lifts to $M$, one for every point over $\sigma(e_0)$. Let $t(\sigma)$ be the sum of these lifts. Since the faces of the lifts of $\sigma$ are the lifts of the faces, this defines a chain map $t\colon C(N)\to C(M)$ with $\|t\|\le d$ and $p_*\circ t=d\cdot\mathrm{id}$. We have $t_*[N]_{\mathbb{R}}=a[M]_{\mathbb{R}}$ with $a\in\mathbb{R}$, and $da[N]_{\mathbb{R}}=p_*t_*[N]_{\mathbb{R}}=d[N]_{\mathbb{R}}$. So $a=1$, and $\|M\|\le d\,\|N\|$.

(4) By (1) we have $2\|M\|\le\|M\|$, and $\|M\|$ is finite.
:::

:::{prf:example} Spheres and tori
:label: ex-simplicial-volume-spheres-tori

We have $\|S^n\|=0$ and $\|\mathbb{R}^n/\mathbb{Z}^n\|=0$ for $n\ge1$, because these manifolds have continuous maps to themselves of degree $2$ or $-2$ and of degree $2^n$ ({prf:ref}`ex-degree-spheres-tori`). For the circle this can be seen directly. Let $\sigma_m$ be the singular $1$-simplex that winds $m$ times around the circle. The cycle $\frac1m\sigma_m$ is a real fundamental cycle, and its norm is $\frac1m$.
:::

## Bounded cohomology and the fundamental group

:::{prf:proposition} Simplicial volume and bounded cohomology
:label: prop-simplicial-volume-duality

Let $M$ be a closed connected oriented $n$-manifold. Then

$$
\|M\|=\max\{\langle\beta,[M]_{\mathbb{R}}\rangle:\beta\in H_b^n(M),\ \|\beta\|\le1\}.
$$

We have $\|M\|>0$ if and only if the comparison map $H_b^n(M)\to H^n(M)$ is surjective, and $\|M\|=0$ if and only if it is zero.
:::

:::{prf:proof}
The formula is {prf:ref}`prop-duality-bounded-cohomology-spaces`(3). By {prf:ref}`prop-singular-universal-coefficients` the space $H^n(M)$ is the dual space of $H_n(M)=\mathbb{R}[M]_{\mathbb{R}}$. So $\alpha\mapsto\langle\alpha,[M]_{\mathbb{R}}\rangle$ is an isomorphism from $H^n(M)$ onto $\mathbb{R}$. Hence the comparison map is surjective if there is a $\beta\in H_b^n(M)$ with $\langle\beta,[M]_{\mathbb{R}}\rangle\ne0$, and otherwise it is zero.
:::

:::{prf:theorem} Simplicial volume and the fundamental group
:label: thm-simplicial-volume-fundamental-group

Let $M$ be a closed connected oriented $n$-manifold with the fundamental group $G$.

1. The simplicial volume of $M$ is the $\ell^1$-seminorm of the image of $[M]_{\mathbb{R}}$ under the classifying map $H_n(M)\to H_n(G;\mathbb{R})$. In particular $\|M\|=0$ if this image is zero.
1. If $G$ is amenable, then $\|M\|=0$. This holds in particular if $M$ is simply connected.
1. Let $f\colon M\to N$ be a continuous map to a closed connected oriented $n$-manifold $N$ such that the homomorphism of the fundamental groups induced by $f$ is surjective with an amenable kernel. Then $\|M\|=|\deg(f)|\cdot\|N\|$.

:::

:::{prf:proof}
Part (1) is {prf:ref}`thm-l1-homology-spaces`(1), and (2) is {prf:ref}`cor-amenable-fundamental-group`. For (3), {prf:ref}`thm-l1-homology-spaces`(2) gives $\|M\|=\|f_*[M]_{\mathbb{R}}\|=|\deg(f)|\cdot\|N\|$.
:::

:::{prf:theorem} Simplicial volume of products
:label: thm-simplicial-volume-product

Let $M$ and $N$ be closed connected oriented manifolds of the dimensions $m$ and $n$. Then

$$
\|M\|\cdot\|N\|\le\|M\times N\|\le\binom{m+n}m\|M\|\cdot\|N\|.
$$
:::

:::{prf:proof}
We use the product of chains of {prf:ref}`prop-fundamental-class-product`. If $a$ and $b$ are real fundamental cycles of $M$ and $N$, then $a\times b$ is a real fundamental cycle of $M\times N$ for one of the orientations, and $\|a\times b\|\le\binom{m+n}m\|a\|\,\|b\|$. This gives the second inequality.

For the first one let $\varepsilon>0$. By {prf:ref}`prop-simplicial-volume-duality` there are $\beta\in H_b^m(M)$ and $\gamma\in H_b^n(N)$ of norm at most $1$ with $\langle\beta,[M]_{\mathbb{R}}\rangle=\|M\|$ and $\langle\gamma,[N]_{\mathbb{R}}\rangle=\|N\|$. The manifolds are locally contractible, so they have simply connected covering spaces. By {prf:ref}`thm-gromov-bounded-cohomology` and {prf:ref}`prop-classifying-map-natural` and {prf:ref}`prop-alternating-bounded-cocycles` the class $\beta$ is represented by a cocycle $b=F\circ\rho$, where $F$ is an alternating invariant function on $\pi_1(M)^{m+1}$ with $\|F\|\le1+\varepsilon$ and $\rho$ is the map of {prf:ref}`def-classifying-chain-map`, evaluated on lifts. So $\|b\|\le1+\varepsilon$, and $b(\sigma)=0$ if $\sigma=\sigma'\circ\alpha_*$ for a singular simplex $\sigma'$ and a monotone map $\alpha$ that is not injective, because then two consecutive vertices of the lifts of $\sigma$ are equal. Let $c$ be a cocycle of $N$ in the class $\gamma$ with the same properties.

For $\omega\in S_{m+n}(M\times N)$ let $\omega_1$ be the restriction of the first component of $\omega$ to the face of $\Delta^{m+n}$ with the first $m+1$ vertices, and let $\omega_2$ be the restriction of the second component to the face with the last $n+1$ vertices. Let $e(\omega)=b(\omega_1)c(\omega_2)$. This is the cup product of the cocycles $b$ and $c$, pulled back to $M\times N$. So $e$ is a cocycle, and $\|e\|\le(1+\varepsilon)^2$. Let $\sigma\in S_m(M)$ and $\tau\in S_n(N)$. In the sum that defines $\sigma\times\tau$, only the shuffle with $\alpha(q)=q$ for $q\le m$ and $\beta(q)=0$ for $q\le m$ gives a value of $e$ that can be different from zero. For all other shuffles $\alpha$ is not injective on $\{0,\dots,m\}$. The sign of this shuffle is $1$, so $e(\sigma\times\tau)=b(\sigma)c(\tau)$. For real fundamental cycles $x$ of $M$ and $y$ of $N$ we obtain

$$
\|M\|\cdot\|N\|=b(x)c(y)=e(x\times y)\le(1+\varepsilon)^2\|M\times N\|.
$$

Since $\varepsilon$ was arbitrary, the first inequality follows.
:::

So $\|S^1\times N\|=0$ for every closed connected orientable manifold $N$, and a product of two manifolds with positive simplicial volume has positive simplicial volume.

## Connected sums

The additivity for connected sums rests on the following result on free products. The factors $G_1$ and $G_2$ are regarded as subgroups of the free product $G=G_1*G_2$. Every element of $G$ can be written in exactly one way as a product $s_1\cdots s_l$ with $l\ge0$, where the *syllables* $s_j$ are different from $1$ and belong alternately to $G_1$ and $G_2$.

:::{prf:lemma} Bounded cohomology classes of free products
:label: lem-bounded-cohomology-free-product

Let $G=G_1*G_2$, let $n\ge2$, and let $\beta_i\in H_b^n(G_i;\mathbb{R})$ for $i=1,2$. For every $\varepsilon>0$ there is a class $\beta\in H_b^n(G;\mathbb{R})$ whose restrictions to $G_1$ and $G_2$ are $\beta_1$ and $\beta_2$ and that satisfies

$$
\|\beta\|\le\max\{\|\beta_1\|,\|\beta_2\|\}+\varepsilon.
$$
:::

:::{prf:proof}
For $x\in G$ let $\pi_i(x)$ be the first syllable of $x$ if it belongs to $G_i$, and $\pi_i(x)=1$ otherwise. We have

$$
\pi_i(ax)=a\,\pi_i(x)\qquad(a\in G_i,\ x\in G).
$$

Indeed, if the first syllable $s$ of $x$ belongs to $G_i$, then $ax$ has the first syllable $as$, or, if $as=1$, its first syllable is not in $G_i$. If $x$ has no first syllable in $G_i$, the first syllable of $ax$ is $a$ for $a\ne1$. For a coset $c=gG_i$ and $x\in G$ let $x_c=g\pi_i(g^{-1}x)\in c$. By the formula this does not depend on the choice of $g$ in $c$. We have $(hx)_{hc}=h\,x_c$ for $h\in G$.

*Claim 1. For $x,y\in G$ there are only finitely many cosets $c$ of $G_1$ and of $G_2$ with $x_c\ne y_c$.* We can assume that $y=1$. Let $c=gG_i$, where $g=1$ or the last syllable of $g$ does not belong to $G_i$. Then $1_c=g$. If $x_c\ne g$, the first syllable of $g^{-1}x$ belongs to $G_i$. So all syllables of $g$ are cancelled in $g^{-1}x$, that is, $x$ begins with the syllables of $g$. There are only finitely many such $g$.

*Claim 2. For two different cosets $c$ and $c'$ there are $p\in c$ and $p'\in c'$ such that $x_c=p$ or $x_{c'}=p'$ for every $x\in G$.* We can assume that $c=G_i$ and $c'=hG_j$, where $h=1$ or the last syllable of $h$ does not belong to $G_j$. Let $p=\pi_i(h)$ and $p'=h$. Let $x\in G$ with $x_c=\pi_i(x)\ne p$. We show that the first syllable of $h^{-1}x$ does not belong to $G_j$, so that $x_{c'}=h=p'$. If $h=1$, then $j\ne i$ and $p=1$. So the first syllable of $x$ belongs to $G_i$. Let $h=s_1\cdots s_l$ with $l\ge1$. If the first syllable of $h^{-1}x$ is $s_l^{-1}$, or $s_l^{-1}t$ with an element $t$ of the same factor, the assertion holds, because $s_l$ does not belong to $G_j$. Otherwise $x$ begins with $s_1\cdots s_l$. Then $\pi_i(x)=\pi_i(h)$, a contradiction.

*The cocycle.* Let $\varepsilon>0$. By {prf:ref}`prop-alternating-bounded-cocycles` there are alternating invariant cocycles $F_i\colon G_i^{n+1}\to\mathbb{R}$ in the classes $\beta_i$ with $\|F_i\|\le\|\beta_i\|+\varepsilon$. For a coset $c=gG_i$ and $x_0,\dots,x_n\in G$ let

$$
F_c(x_0,\dots,x_n)=F_i\bigl(g^{-1}(x_0)_c,\dots,g^{-1}(x_n)_c\bigr).
$$

This does not depend on the choice of $g$, since $F_i$ is invariant. If two of the elements $(x_0)_c,\dots,(x_n)_c$ are equal, then $F_c(x_0,\dots,x_n)=0$, because $F_i$ is alternating. By Claim 1 the sum $F=\sum_cF_c$ over all cosets of $G_1$ and all cosets of $G_2$ has only finitely many terms different from zero at every point of $G^{n+1}$. By Claim 2 there is at most one: if the $n+1\ge3$ elements $(x_j)_c$ are different and $c'\ne c$, then $(x_j)_c\ne p$ for at least two indices $j$, and for these $(x_j)_{c'}=p'$. Hence $\|F\|\le\max\{\|F_1\|,\|F_2\|\}$. The function $F$ is invariant, because $F_{hc}(hx_0,\dots,hx_n)=F_c(x_0,\dots,x_n)$. It is a cocycle, because the $F_c$ are cocycles.

Let $\beta$ be the class of $F$. Let $x_0,\dots,x_n\in G_i$. For $c=G_i$ we have $(x_j)_c=x_j$ and $F_c(x_0,\dots,x_n)=F_i(x_0,\dots,x_n)$. For every other coset $c'$ the elements $(x_j)_{c'}$ are all equal: by Claim 2 every $x\in G_i$ with $x\ne p$ satisfies $x_{c'}=p'$. This also holds for $x=p=\pi_i(h)$. If $h=1$, then $p=1$ and $p_{c'}=\pi_j(1)=1=p'$. If $h=s_1\cdots s_l$ with $l\ge1$, then $h^{-1}p$ is $s_l^{-1}\cdots s_1^{-1}$ or $s_l^{-1}\cdots s_2^{-1}$. So its first syllable, if there is one, is $s_l^{-1}$, which does not belong to $G_j$, and $p_{c'}=h=p'$. Hence $F_{c'}(x_0,\dots,x_n)=0$. Therefore the restriction of $F$ to $G_i$ is $F_i$, and the restriction of $\beta$ is $\beta_i$.
:::

:::{prf:theorem} Simplicial volume of connected sums
:label: thm-simplicial-volume-connected-sum

Let $M_1$ and $M_2$ be closed connected oriented manifolds of dimension $n\ge3$. Then

$$
\|M_1\#M_2\|=\|M_1\|+\|M_2\|.
$$
:::

:::{prf:proof}
Let $W=M_1\vee M_2$, and let $p\colon M_1\#M_2\to W$ be the map of {prf:ref}`prop-connected-sum`. It induces an isomorphism of the fundamental groups. By {prf:ref}`thm-l1-homology-spaces`(2) we have $\|M_1\#M_2\|=\|\alpha\|$ for $\alpha=p_*[M_1\#M_2]_{\mathbb{R}}=[M_1]_{\mathbb{R}}+[M_2]_{\mathbb{R}}$ in $H_n(W)$. Since the inclusions $M_i\to W$ do not increase the seminorm, $\|\alpha\|\le\|M_1\|+\|M_2\|$.

Let $\varepsilon>0$. By {prf:ref}`prop-duality-bounded-cohomology-spaces`(3) there are classes $\beta_i\in H_b^n(M_i)$ of norm at most $1$ with $\langle\beta_i,[M_i]_{\mathbb{R}}\rangle=\|M_i\|$. By {prf:ref}`thm-gromov-bounded-cohomology` we can regard them as classes in $H_b^n(\pi_1(M_i);\mathbb{R})$. By {prf:ref}`prop-connected-sum`(3) the inclusions identify $\pi_1(W)$ with the free product of $\pi_1(M_1)$ and $\pi_1(M_2)$. Let $\beta\in H_b^n(\pi_1(W);\mathbb{R})\cong H_b^n(W)$ be a class as in {prf:ref}`lem-bounded-cohomology-free-product`. The spaces $M_i$ and $W$ are locally contractible, so they have simply connected covering spaces. By the naturality of the classifying maps ({prf:ref}`prop-classifying-map-natural`) the restriction of $\beta$ to $M_i$ is $\beta_i$. So

$$
\|M_1\|+\|M_2\|=\langle\beta_1,[M_1]_{\mathbb{R}}\rangle+\langle\beta_2,[M_2]_{\mathbb{R}}\rangle=\langle\beta,\alpha\rangle\le(1+\varepsilon)\|\alpha\|.
$$

Since $\varepsilon$ was arbitrary, $\|M_1\|+\|M_2\|\le\|\alpha\|$.
:::

The theorem does not hold in dimension $2$. A connected sum of two tori is a surface of genus $2$, whose simplicial volume is $4$ by {prf:ref}`thm-simplicial-volume-surfaces`, while the simplicial volume of the torus is zero.

## Straight simplices and hyperbolic manifolds

:::{prf:proposition} Straightening
:label: prop-straightening

Let $E$ be a real topological vector space, let $K\subseteq E$ be a convex set, let $H\subseteq K$, and let $r\colon K\to H$ be a continuous map with $r(x)=x$ for $x\in H$. For $x_0,\dots,x_n\in H$ the *straight simplex* $[x_0,\dots,x_n]$ is the singular simplex

$$
\Delta^n\to H,\qquad t\mapsto r(t_0x_0+\dots+t_nx_n).
$$

For a singular simplex $\sigma\colon\Delta^n\to H$ let $\operatorname{str}(\sigma)=[\sigma(e_0),\dots,\sigma(e_n)]$. Let $\Gamma$ be a group of continuous linear automorphisms of $E$ that map $K$ and $H$ onto themselves and commute with $r$.

1. The map $\operatorname{str}\colon C(H)\to C(H)$ is a chain map that commutes with $\Gamma$, and $\operatorname{str}\circ\operatorname{str}=\operatorname{str}$. There is a chain homotopy $P$ from the identity map to $\operatorname{str}$ that commutes with $\Gamma$ and maps every singular $n$-simplex to a sum of $n+1$ singular simplices with the signs $\pm1$.
1. Let $p\colon H\to X$ be a quotient covering map with the group $\Gamma$. Then $\operatorname{str}$ and $P$ induce a chain map $\operatorname{str}\colon C(X)\to C(X)$ and a chain homotopy from the identity map to it. Every cycle $z$ in $C_n(X)$ is homologous to $\operatorname{str}(z)$, which is a linear combination of simplices $p\circ[x_0,\dots,x_n]$, and $\|\operatorname{str}(z)\|\le\|z\|$.

:::

:::{prf:proof}
(1) The $i$-th face of $[x_0,\dots,x_n]$ is the straight simplex without the vertex $x_i$. So $\operatorname{str}$ is a chain map. It commutes with $\Gamma$, because the elements of $\Gamma$ are linear and commute with $r$, and it fixes the straight simplices. For $\sigma\in S_n(H)$ let

$$
\begin{aligned}
h_\sigma&\colon\Delta^n\times[0,1]\to H,\\
h_\sigma(t,s)&=r\bigl((1-s)\sigma(t)+s(t_0\sigma(e_0)+\dots+t_n\sigma(e_n))\bigr).
\end{aligned}
$$

This is a homotopy from $\sigma$ to $\operatorname{str}(\sigma)$, and $h_\sigma\circ(\delta_i\times\mathrm{id})=h_{\sigma\circ\delta_i}$. With the affine maps $\lambda_i\colon\Delta^{n+1}\to\Delta^n\times[0,1]$ from the proof of {prf:ref}`thm-homology-homotopy-invariance` let $P(\sigma)=\sum_{i=0}^n(-1)^ih_\sigma\circ\lambda_i$. The computation in that proof gives $d\circ P+P\circ d=\operatorname{str}-\mathrm{id}$. We have $h_{g\sigma}=g\circ h_\sigma$ for $g\in\Gamma$, so $P$ commutes with $\Gamma$.

(2) Every singular simplex in $X$ has a lift to $H$, and its lifts form one orbit of $\Gamma$ ({prf:ref}`prop-singular-chains-covering`). So $\operatorname{str}(p\circ\sigma)=p\circ\operatorname{str}(\sigma)$ and $P(p\circ\sigma)=p\circ P(\sigma)$ are well defined.
:::

:::{prf:definition} Hyperbolic space and hyperbolic manifolds
:label: def-closed-hyperbolic-manifold

Let $n\ge2$, and let $q(x)=-x_0^2+x_1^2+\dots+x_n^2$ for $x\in\mathbb{R}^{n+1}$. *Hyperbolic space* of dimension $n$ is

$$
\mathbb{H}^n=\{x\in\mathbb{R}^{n+1}:q(x)=-1,\ x_0>0\}
$$

with the Riemannian metric that is given by $q$ on the tangent spaces. Let $\operatorname{Isom}(\mathbb{H}^n)$ be the group of the linear automorphisms of $\mathbb{R}^{n+1}$ that preserve $q$ and $\mathbb{H}^n$. The set $K=\{x:q(x)<0,\ x_0>0\}$ is convex, and $r(x)=x/\sqrt{-q(x)}$ is a continuous map from $K$ onto $\mathbb{H}^n$ that commutes with $\operatorname{Isom}(\mathbb{H}^n)$ and is the identity on $\mathbb{H}^n$. So {prf:ref}`prop-straightening` defines the straight simplices in $\mathbb{H}^n$. Let $v_n$ be the supremum of the volumes of the straight simplices $[x_0,\dots,x_n]$ with $x_0,\dots,x_n\in\mathbb{H}^n$, that is, of the volumes of their images. A *closed oriented hyperbolic manifold* is a closed connected oriented manifold $M=\Gamma\backslash\mathbb{H}^n$, where $\Gamma$ is a subgroup of $\operatorname{Isom}(\mathbb{H}^n)$ for which $\mathbb{H}^n\to M$ is a quotient covering map. Its volume $\operatorname{vol}(M)$ is taken for the Riemannian metric that comes from $\mathbb{H}^n$.
:::

This is the *hyperboloid model* of hyperbolic space. With the distance that belongs to its Riemannian metric, $\mathbb{H}^n$ is isometric to the ball model $\mathbb{B}^n$ of {prf:ref}`def-poincare-ball`. An isometry is the map

$$
\mathbb{B}^n\to\mathbb{H}^n,\qquad x\mapsto\Bigl(\frac{1+|x|^2}{1-|x|^2},\frac{2x}{1-|x|^2}\Bigr).
$$

So $\mathbb{H}^n$ is also isometric to the upper half-space with the hyperbolic distance ({prf:ref}`def-hyperbolic-space`), by {prf:ref}`thm-poincare-ball`. {prf:ref}`prop-hyperboloid-model` gives an isometry between $\mathbb{H}^n$ and the upper half-space, with a proof.

The number $v_n$ is finite. It is the volume of a regular simplex whose vertices are points at infinity. For $n=2$ the space $\mathbb{H}^2$ is isometric to the upper half-plane of {prf:ref}`def-hyperbolic-plane`, and the area of a triangle is $\pi$ minus the sum of its angles ({prf:ref}`thm-gauss-bonnet-triangles`). The angles can be arbitrarily small, so $v_2=\pi$.

:::{prf:theorem} Simplicial volume of hyperbolic manifolds
:label: thm-simplicial-volume-hyperbolic

Let $M$ be a closed oriented hyperbolic manifold of dimension $n\ge2$. Then

$$
\|M\|=\frac{\operatorname{vol}(M)}{v_n}.
$$

In particular $\|M\|>0$.
:::

The inequality $\|M\|\ge\operatorname{vol}(M)/v_n$ is proved below. The opposite inequality, the isometry above, and the facts on $v_n$ are given here without proof.

:::{prf:proof}
We prove that $\|M\|\ge\operatorname{vol}(M)/v_n$. Let $\omega$ be the volume form of $M$, and let $z$ be a real fundamental cycle of $M$. By {prf:ref}`prop-straightening` the cycle $\operatorname{str}(z)=\sum_ja_j\sigma_j$ is a real fundamental cycle with $\sum_j|a_j|\le\|z\|$, and the simplices $\sigma_j$ are smooth, since they are projections of straight simplices.

We show that the integral of $\omega$ over $\operatorname{str}(z)$ is $\operatorname{vol}(M)$. Let $c$ be the sum of the simplices of a positively oriented smooth triangulation of $M$. It is a fundamental cycle, and the integral of $\omega$ over $c$ is $\operatorname{vol}(M)$. Since the map $r$ of {prf:ref}`def-closed-hyperbolic-manifold` is smooth, the chain homotopy $P$ of {prf:ref}`prop-straightening` maps smooth simplices to sums of smooth simplices. Since $\omega$ is closed, its integrals over $c$ and over $\operatorname{str}(c)=c+d(P(c))$ agree by Stokes' theorem. Let $u$ be a chain with $z-c=d(u)$. Then $\operatorname{str}(z)-\operatorname{str}(c)=d(\operatorname{str}(u))$, and $\operatorname{str}(u)$ consists of smooth simplices. So the integrals of $\omega$ over $\operatorname{str}(z)$ and $\operatorname{str}(c)$ agree, too.

The absolute value of the integral of $\omega$ over the projection of a straight simplex $[x_0,\dots,x_n]$ is at most $v_n$. Indeed, if $x_0,\dots,x_n$ are linearly independent, the straight simplex is a diffeomorphism onto its image. Otherwise its image is contained in a proper linear subspace of $\mathbb{R}^{n+1}$, and the integral is zero. Hence

$$
\operatorname{vol}(M)=\sum_ja_j\int_{\sigma_j}\omega\le v_n\sum_j|a_j|\le v_n\|z\|.
$$

The infimum over all $z$ gives the inequality.
:::

For $g\ge1$ let $\Sigma_g$ be the closed oriented surface of genus $g$. It is the quotient space of a convex polygon with $4g$ vertices $w_0,\dots,w_{4g-1}$ in cyclic order, in which the sides are identified in pairs by affine maps: for $0\le i<g$ the side from $w_{4i}$ to $w_{4i+1}$ with the side from $w_{4i+3}$ to $w_{4i+2}$, and the side from $w_{4i+1}$ to $w_{4i+2}$ with the side from $w_{4i+4}$ to $w_{4i+3}$, in these directions, where $w_{4g}=w_0$.

:::{prf:theorem} Simplicial volume of surfaces
:label: thm-simplicial-volume-surfaces

We have $\|\Sigma_1\|=0$ and

$$
\|\Sigma_g\|=4g-4\qquad(g\ge2).
$$
:::

:::{prf:proof}
The surface $\Sigma_1$ is the torus $\mathbb{R}^2/\mathbb{Z}^2$, so the first assertion is contained in {prf:ref}`ex-simplicial-volume-spheres-tori`. Let $g\ge2$. The Euler characteristic of $\Sigma_g$ is $2-2g$.

*Lower bound.* The surface $\Sigma_g$ is homeomorphic to a closed oriented hyperbolic manifold of dimension $2$. By the Gauss–Bonnet theorem its area is $-2\pi$ times its Euler characteristic, that is, $(4g-4)\pi$. Since $v_2=\pi$, {prf:ref}`thm-simplicial-volume-hyperbolic` gives $\|\Sigma_g\|\ge4g-4$.

*Upper bound.* We divide the polygon into the $4g-2$ triangles with the vertices $w_0$, $w_j$, $w_{j+1}$ for $1\le j\le4g-2$. Let $\sigma_j$ be the affine singular simplex, composed with the projection to $\Sigma_g$, that has the vertices $w_0,w_j,w_{j+1}$ in this order if the side between $w_j$ and $w_{j+1}$ has the direction from $w_j$ to $w_{j+1}$ in the identifications above, and the vertices $w_0,w_{j+1},w_j$ in this order otherwise. Let $a_j=1$ in the first case and $a_j=-1$ in the second one, and let $z=\sum_ja_j\sigma_j$. In $d(z)$ the edges from $w_0$ to $w_j$ with $2\le j\le4g-2$ cancel, and what remains is the sum of the sides of the polygon, each in its direction and with the sign $1$ if this is the cyclic direction and $-1$ otherwise. The sides from $w_0$ to $w_1$ and from $w_0$ to $w_{4g-1}$ have the direction that starts at $w_0$, as required. The two sides of a pair have opposite signs and are equal in $C_1(\Sigma_g)$. So $z$ is a cycle, and by {prf:ref}`prop-recognise-fundamental-cycles` it is a fundamental cycle for one of the orientations. Hence $\|\Sigma_g\|\le4g-2$ for all $g\ge2$.

Let $d\ge1$. The group $\pi_1(\Sigma_g)$ has a surjective homomorphism to the abelian group $\mathbb{Z}^{2g}$, and hence to $\mathbb{Z}/d\mathbb{Z}$. The connected covering space of $\Sigma_g$ that belongs to its kernel has $d$ sheets. It is a closed connected orientable surface with the Euler characteristic $d(2-2g)$. Such a surface is determined up to homeomorphism by its genus ({prf:ref}`ex-surfaces-genus`), so it is homeomorphic to $\Sigma_{g'}$ with $g'=d(g-1)+1$. By {prf:ref}`prop-simplicial-volume-degree`(3) and the first estimate for $g'$ we have

$$
d\,\|\Sigma_g\|=\|\Sigma_{g'}\|\le4g'-2=d(4g-4)+2.
$$

For $d\to\infty$ we obtain $\|\Sigma_g\|\le4g-4$.
:::

:::{prf:example} Degrees of maps between surfaces, products, and connected sums
:label: ex-simplicial-volume

1. Let $g\ge1$ and $h\ge2$. Every continuous map $f\colon\Sigma_g\to\Sigma_h$ satisfies

   $$
   |\deg(f)|\le\frac{g-1}{h-1}
   $$

   by {prf:ref}`prop-simplicial-volume-degree`(1). In particular the degree is zero if $g<h$.
1. For $g,h\ge2$ the product $\Sigma_g\times\Sigma_h$ satisfies $16(g-1)(h-1)\le\|\Sigma_g\times\Sigma_h\|\le96(g-1)(h-1)$ by {prf:ref}`thm-simplicial-volume-product`. So its simplicial volume is positive, and every continuous map from $\Sigma_g\times\Sigma_h$ to itself has the degree $-1$, $0$, or $1$.
1. Let $M$ be a closed oriented hyperbolic manifold of dimension $n\ge3$, and let $N$ be a closed connected oriented $n$-manifold with an amenable fundamental group. Then $\|M\#N\|=\|M\|=\operatorname{vol}(M)/v_n$.

:::

% history

The simplicial volume was introduced by Gromov. Thurston presented it in his lecture notes, with the straightening of simplices, as Gromov's invariant of a hyperbolic manifold. The notes contain a proof that it is proportional to the volume, for a norm that is defined with measures on the space of simplices, and Gromov's proof of Mostow's rigidity theorem in dimension $3$, which uses this fact (Chapter 6 of {cite}`Thurston2002`). The first detailed proof that this norm is equal to the $\ell^1$-seminorm was given by Löh in 2006 (Section 8.9 of {cite}`Frigerio2017`). Gromov published his theory in 1982, with estimates of the volume of a Riemannian manifold from below by the simplicial volume, and with the results on degrees, products, connected sums, and amenable fundamental groups (Sections 0.2, 0.3, 1.1, 2.2, 3.1, and 3.5 of {cite}`Gromov1982`).

Bridson and Haefliger define hyperbolic space by the hyperboloid model, and obtain the ball model and the half-space model from it. They show that the distance is that of the Riemannian metric (Sections I.2.4, I.2.6, I.6.7, I.6.12, and I.6.17 of {cite}`BridsonHaefliger1999`).

Haagerup and Munkholm proved in 1981 that a simplex in hyperbolic space has the maximal volume if and only if it is ideal and regular (Theorem 1 of {cite}`HaagerupMunkholm1981`). This determines the constant $v_n$. The simplicial volume of a product of two surfaces of genus at least $2$ was computed by Bucher in 2008. It is $\frac32$ times the product of the simplicial volumes of the factors {cite:p}`BucherKarlsson2008`, so it lies strictly between the bounds of {prf:ref}`ex-simplicial-volume`.

The additivity for connected sums is a case of a theorem of Gromov on manifolds that are glued along boundary components with amenable fundamental groups. Bucher, Burger, Frigerio, Iozzi, Pagliantini, and Pozzetti gave a detailed proof with bounded cohomology in 2014 {cite:p}`BucherBurgerFrigerioIozziPagliantiniPozzetti2014`. The proof of {prf:ref}`thm-simplicial-volume-connected-sum` follows its idea for the special case of a free product, where the tree of the group is replaced by calculations with words.

The page follows Chapters 7 and 8 of the book of Frigerio {cite:p}`Frigerio2017`, where further results and references can be found. The simplicial volume is defined in the same way in Löh's paper on $\ell^1$-homology (Definition 3.3 of {cite}`Loeh2008`). The facts on coverings, surfaces, cup products, and free products are taken from the book of Hatcher {cite:p}`Hatcher2002`.

% formalisation-note

The simplicial volume of a closed manifold with a homological orientation is defined in Tau Ceti, in the file `AlgebraicTopology/Singular/LocalHomology/SimplicialVolume.lean`, together with its behaviour under maps of non-zero degree and homotopy equivalences. The straightening of singular simplices is formalised there for convex sets with a retraction, in the file `AlgebraicTopology/Singular/Straightening.lean`.
