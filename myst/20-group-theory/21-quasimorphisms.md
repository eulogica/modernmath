(sec-quasimorphisms)=
# Quasimorphisms

A quasimorphism is a real function on a group that is a homomorphism up to a bounded error. Homomorphisms and bounded functions are quasimorphisms, and so are their sums. The other quasimorphisms correspond to the classes in the second bounded cohomology of the group that vanish in ordinary cohomology. For this reason quasimorphisms are the main tool for the study of bounded cohomology in degree $2$.

This page contains

- the relation between quasimorphisms and bounded cohomology ({prf:ref}`prop-quasimorphisms-bounded-cohomology`);
- homogeneous quasimorphisms, and their identification with the kernel of the comparison map in degree $2$ ({prf:ref}`thm-homogeneous-quasimorphisms-kernel`);
- examples of quasimorphisms on free groups ({prf:ref}`thm-rolli-quasimorphisms`), which show that the second bounded cohomology of every group with a free quotient of rank $2$ has infinite dimension ({prf:ref}`cor-groups-onto-free-groups`);
- uniformly perfect groups ({prf:ref}`prop-uniformly-perfect-groups`) and the translation number ({prf:ref}`ex-translation-number`).

Throughout, $G$ is a group, and $\mathbb{R}$ is considered as a trivial $G$-module. We use the notions of [](#sec-bounded-cohomology-of-groups) and [](#sec-l1-homology-of-groups). We write $\mathrm{Hom}(G,\mathbb{R})$ for the space of the homomorphisms from $G$ to the additive group of $\mathbb{R}$, and $\ell^\infty(G)$ for the space of the bounded functions $G\to\mathbb{R}$.

## Quasimorphisms and bounded cohomology

:::{prf:definition} Quasimorphisms
:label: def-quasimorphism

A function $f\colon G\to\mathbb{R}$ is a *quasimorphism* if its *defect*

$$
D(f)=\sup_{g,h\in G}|f(g)+f(h)-f(gh)|
$$

is finite. It is *homogeneous* if $f(g^n)=nf(g)$ for all $g\in G$ and $n\in\mathbb{Z}$. We write $Q(G)$ for the vector space of the quasimorphisms on $G$ and $Q^h(G)$ for the subspace of the homogeneous quasimorphisms.
:::

We have $D(f)=0$ if and only if $f$ is a homomorphism, and $D(f+f')\le D(f)+D(f')$ for all quasimorphisms $f$ and $f'$. If $f$ is bounded, then $D(f)\le3\sup|f|$. A homogeneous quasimorphism that is bounded is zero.

:::{prf:proposition} Quasimorphisms and the comparison map
:label: prop-quasimorphisms-bounded-cohomology

For $f\in Q(G)$ the coboundary $\delta f(g,h)=f(h)-f(gh)+f(g)$ is a bounded $2$-cocycle with $\|\delta f\|=D(f)$. The map $f\mapsto[\delta f]$ is a surjective linear map from $Q(G)$ onto the kernel of the comparison map $c^2\colon H_b^2(G;\mathbb{R})\to H^2(G;\mathbb{R})$. Its kernel is $\ell^\infty(G)+\mathrm{Hom}(G,\mathbb{R})$.
:::

:::{prf:proof}
A function $f\colon G\to\mathbb{R}$ has a bounded coboundary if and only if it is a quasimorphism, and $\|\delta f\|=D(f)$ by definition. The kernel of $c^2$ consists of the classes of the bounded cocycles that are coboundaries of arbitrary functions $f$. These functions are the quasimorphisms, so the map is surjective onto the kernel. We have $[\delta f]=0$ if and only if there is a bounded function $b$ with $\delta f=\delta b$, that is, such that $f-b$ is a homomorphism.
:::

:::{prf:proposition} Homogenisation
:label: prop-homogenisation-quasimorphism

Let $f$ be a quasimorphism on $G$. For every $g\in G$ the limit

$$
\bar f(g)=\lim_{n\to\infty}\frac{f(g^n)}n
$$

exists. The function $\bar f$ is a homogeneous quasimorphism with $|f(g)-\bar f(g)|\le D(f)$ for all $g\in G$ and $D(\bar f)\le4D(f)$. It is the only homogeneous quasimorphism such that $f-\bar f$ is bounded. In particular $Q(G)=Q^h(G)\oplus\ell^\infty(G)$.
:::

:::{prf:proof}
Let $D=D(f)$. By induction on $n\ge1$ we have $|f(g^n)-nf(g)|\le(n-1)D$. If we apply this to $g^m$ and divide by $mn$, we obtain

$$
\Bigl|\frac{f(g^{mn})}{mn}-\frac{f(g^m)}m\Bigr|\le\frac Dm\qquad(m,n\ge1).
$$

We compare $f(g^m)/m$ and $f(g^n)/n$ with $f(g^{mn})/mn$ and see that their difference is at most $D/m+D/n$. So the sequence $f(g^n)/n$ is a Cauchy sequence, and the limit exists. The case $m=1$ gives $|\bar f(g)-f(g)|\le D$. Hence $\bar f$ is a quasimorphism with $D(\bar f)\le D(f)+D(\bar f-f)\le4D$.

For $k\ge1$ we have $\bar f(g^k)=\lim_nf(g^{kn})/n=k\bar f(g)$. In particular $\bar f(1)=2\bar f(1)$, so $\bar f(1)=0$. Since $|f(g^n)+f(g^{-n})-f(1)|\le D$ for all $n$, we have $\bar f(g^{-1})=-\bar f(g)$. So $\bar f$ is homogeneous. The difference of two homogeneous quasimorphisms at a bounded distance from $f$ is homogeneous and bounded, so it is zero. This proves the uniqueness and the last claim.
:::

:::{prf:proposition} Properties of homogeneous quasimorphisms
:label: prop-homogeneous-quasimorphisms

Let $f$ be a homogeneous quasimorphism on $G$, and let $g,h\in G$.

1. We have $f(hgh^{-1})=f(g)$.
1. If $gh=hg$, then $f(gh)=f(g)+f(h)$.
1. We have $|f([g,h])|\le D(f)$ for the commutator $[g,h]=ghg^{-1}h^{-1}$.

:::

:::{prf:proof}
For $n\ge1$ we have $f(h)+f(h^{-1})=0$ and hence

$$
n|f(hgh^{-1})-f(g)|=|f(hg^nh^{-1})-f(h)-f(g^n)-f(h^{-1})|\le2D(f).
$$

This proves (1). If $g$ and $h$ commute, then

$$
n|f(gh)-f(g)-f(h)|=|f(g^nh^n)-f(g^n)-f(h^n)|\le D(f)
$$

for all $n\ge1$, which proves (2). By (1) we have $f(ghg^{-1})+f(h^{-1})=f(h)-f(h)=0$, and (3) follows from the definition of the defect.
:::

:::{prf:theorem} Homogeneous quasimorphisms and the comparison map
:label: thm-homogeneous-quasimorphisms-kernel

The map $f\mapsto[\delta f]$ induces an isomorphism of vector spaces

$$
Q^h(G)/\mathrm{Hom}(G,\mathbb{R})\cong\ker\bigl(c^2\colon H_b^2(G;\mathbb{R})\to H^2(G;\mathbb{R})\bigr).
$$

For every homogeneous quasimorphism $f$ on $G$ we have $\|[\delta f]\|\le D(f)\le4\|[\delta f]\|$.
:::

:::{prf:proof}
By {prf:ref}`prop-homogenisation-quasimorphism` every quasimorphism is the sum of a homogeneous quasimorphism and a bounded function. So by {prf:ref}`prop-quasimorphisms-bounded-cohomology` the map $Q^h(G)\to\ker(c^2)$ is surjective, and its kernel is the set of all homogeneous quasimorphisms of the form $b+\varphi$ with a bounded function $b$ and a homomorphism $\varphi$. For such a sum $b$ is homogeneous and bounded, so $b=0$. This proves the first claim.

The seminorm $\|[\delta f]\|$ is the infimum of the numbers $\|\delta f+\delta b\|=D(f+b)$ over all bounded functions $b$. For $b=0$ we obtain $\|[\delta f]\|\le D(f)$. Since $f$ is the homogeneous quasimorphism at a bounded distance from $f+b$, {prf:ref}`prop-homogenisation-quasimorphism` gives $D(f)\le4D(f+b)$ for every $b$.
:::

:::{prf:corollary} Quasimorphisms on amenable groups
:label: cor-quasimorphisms-amenable

Let $G$ be an amenable group. Every homogeneous quasimorphism on $G$ is a homomorphism, and every quasimorphism on $G$ is the sum of a homomorphism and a bounded function.
:::

:::{prf:proof}
We have $H_b^2(G;\mathbb{R})=0$ by {prf:ref}`thm-bounded-cohomology-amenable`. So $Q^h(G)=\mathrm{Hom}(G,\mathbb{R})$ by {prf:ref}`thm-homogeneous-quasimorphisms-kernel`, and the second claim follows from {prf:ref}`prop-homogenisation-quasimorphism`.
:::

:::{prf:example} Rounding on the integers
:label: ex-rounding-quasimorphism

Let $a$ be a real number, and let $f(n)=\lfloor na\rfloor$ for $n\in\mathbb{Z}$. Since $f(n)-na\in(-1,0]$ for all $n$, the number $f(n)+f(m)-f(n+m)$ is an integer in the interval $(-2,1)$, so it is $0$ or $-1$. Hence $f$ is a quasimorphism on $\mathbb{Z}$ with $D(f)\le1$, and its homogenisation is the homomorphism $\bar f(n)=na$. If $a$ is not an integer, then $f$ is not a homomorphism.
:::

## Free groups

Let $F$ be a free group with the basis $\{s,t\}$. Every element $g\ne1$ of $F$ has a unique expression

$$
g=x_1^{n_1}x_2^{n_2}\cdots x_k^{n_k}
$$

with $k\ge1$, $x_i\in\{s,t\}$, $x_i\ne x_{i+1}$, and integers $n_i\ne0$. We call the factors $x_i^{n_i}$ the *syllables* of $g$. The element $1$ has no syllables.

:::{prf:theorem} Quasimorphisms on free groups
:label: thm-rolli-quasimorphisms

Let $F$ be a free group with the basis $\{s,t\}$, and let $\Lambda$ be the vector space of all bounded functions $\lambda\colon\mathbb{Z}\to\mathbb{R}$ with $\lambda(-n)=-\lambda(n)$ for all $n$. For $\lambda\in\Lambda$ let

$$
f_\lambda(x_1^{n_1}\cdots x_k^{n_k})=\lambda(n_1)+\cdots+\lambda(n_k)
$$

for an element with the syllables $x_1^{n_1},\dots,x_k^{n_k}$, and $f_\lambda(1)=0$. Then $f_\lambda$ is a quasimorphism with $D(f_\lambda)\le3\sup|\lambda|$, and the map $\lambda\mapsto[\delta f_\lambda]$ from $\Lambda$ to $H_b^2(F;\mathbb{R})$ is linear and injective. In particular $H_b^2(F;\mathbb{R})$ has infinite dimension.
:::

:::{prf:proof}
Let $g,h\in F$. Let $r\ge0$ be the largest integer such that the product of the last $r$ syllables of $g$ is the inverse of the product of the first $r$ syllables of $h$. We write $g=g'w$ and $h=w^{-1}h'$, where $w$ is the product of the last $r$ syllables of $g$. Since $\lambda$ is odd, $f_\lambda(w^{-1})=-f_\lambda(w)$, and so

$$
f_\lambda(g)+f_\lambda(h)-f_\lambda(gh)=f_\lambda(g')+f_\lambda(h')-f_\lambda(g'h').
$$

If $g'=1$ or $h'=1$, the right-hand side is zero. Otherwise let $x^n$ be the last syllable of $g'$ and $y^m$ the first syllable of $h'$. If $x\ne y$, the syllables of $g'h'$ are those of $g'$ followed by those of $h'$, and the right-hand side is zero again. If $x=y$, then $n+m\ne0$ by the choice of $r$. So in $g'h'$ the syllables $x^n$ and $x^m$ are replaced by $x^{n+m}$, and the right-hand side is $\lambda(n)+\lambda(m)-\lambda(n+m)$. This proves the estimate for the defect.

The map is linear, because $f_\lambda$ depends linearly on $\lambda$. Assume $[\delta f_\lambda]=0$. By {prf:ref}`prop-quasimorphisms-bounded-cohomology` we have $f_\lambda=\varphi+b$ with a homomorphism $\varphi$ and a bounded function $b$. For $k\ge1$ we have $k\varphi(s)=\varphi(s^k)=\lambda(k)-b(s^k)$, which is bounded in $k$, so $\varphi(s)=0$. In the same way $\varphi(t)=0$. Hence $\varphi=0$, and $f_\lambda=b$ is bounded. For $n\ge1$ and $k\ge1$ the element $(s^nt^n)^k$ has $2k$ syllables with the exponent $n$, so $f_\lambda((s^nt^n)^k)=2k\lambda(n)$. This is bounded in $k$ only if $\lambda(n)=0$. So $\lambda=0$. The last claim holds because $\Lambda$ has infinite dimension.
:::

:::{prf:corollary} Groups with free quotients
:label: cor-groups-onto-free-groups

Let $G$ be a group that has a surjective homomorphism onto a free group of rank $2$. Then the vector spaces $H_b^2(G;\mathbb{R})$ and $H_2^{\ell^1}(G;\mathbb{R})$ have infinite dimension. This applies in particular to every free group of rank at least $2$.
:::

:::{prf:proof}
By {prf:ref}`thm-bounded-cohomology-quotient` there is an injective linear map $H_b^2(F;\mathbb{R})\to H_b^2(G;\mathbb{R})$ for a free group $F$ of rank $2$. So $H_b^2(G;\mathbb{R})$ has infinite dimension by {prf:ref}`thm-rolli-quasimorphisms`. By {prf:ref}`thm-l1-homology-degree-one`(3) it is isomorphic to $H_2^{\ell^1}(G;\mathbb{R})^*$. So $H_2^{\ell^1}(G;\mathbb{R})$ has infinite dimension, too. A free group of rank at least $2$ is mapped onto $F$ if two elements of a basis are mapped to $s$ and $t$ and the other ones to $1$.
:::

The ordinary homology and cohomology of a free group vanish in degree $2$ by {prf:ref}`prop-homology-free-groups`. So all classes in the second bounded cohomology of a free group come from quasimorphisms.

## Commutators and translation numbers

:::{prf:definition} Uniformly perfect groups
:label: def-uniformly-perfect-group

A group $G$ is *uniformly perfect* if there is an integer $N\ge1$ such that every element of $G$ is a product of at most $N$ commutators.
:::

:::{prf:proposition} Quasimorphisms on uniformly perfect groups
:label: prop-uniformly-perfect-groups

Let $G$ be a uniformly perfect group. Then every homogeneous quasimorphism on $G$ is zero, and the comparison map $c^2\colon H_b^2(G;\mathbb{R})\to H^2(G;\mathbb{R})$ is injective. The normed chain complex $C(G;\mathbb{R})$ satisfies the uniform boundary condition in degree $1$.
:::

:::{prf:proof}
Let $f$ be a homogeneous quasimorphism on $G$, and let $N$ be as in {prf:ref}`def-uniformly-perfect-group`. If $g$ is a product of $k\le N$ commutators with $k\ge1$, then $|f(g)|\le kD(f)+(k-1)D(f)\le2ND(f)$ by {prf:ref}`prop-homogeneous-quasimorphisms`(3). So $f$ is bounded, and hence it is zero. By {prf:ref}`thm-homogeneous-quasimorphisms-kernel` the map $c^2$ is injective, and the last claim follows from {prf:ref}`thm-image-comparison-map`(3).
:::

:::{prf:example} Translation number
:label: ex-translation-number

Let $\mathcal{H}$ be the group of all increasing homeomorphisms $\varphi\colon\mathbb{R}\to\mathbb{R}$ with $\varphi(x+1)=\varphi(x)+1$ for all $x\in\mathbb{R}$, with the composition as the group operation. Its elements are the lifts of the homeomorphisms of the circle $\mathbb{R}/\mathbb{Z}$ that preserve the orientation.

1. Let $f(\varphi)=\varphi(0)$. For $\varphi,\psi\in\mathcal{H}$ let $n=\lfloor\psi(0)\rfloor$. Then $\varphi(0)+n\le\varphi(\psi(0))<\varphi(0)+n+1$ and $n\le\psi(0)<n+1$. So $|\varphi(0)+\psi(0)-\varphi(\psi(0))|<1$, and $f$ is a quasimorphism with $D(f)\le1$. Its homogenisation

   $$
   \tau(\varphi)=\lim_{n\to\infty}\frac{\varphi^n(0)}n
   $$

   is called the *translation number* of $\varphi$. The translation $x\mapsto x+a$ has the translation number $a$.
1. If $\varphi(x)=x+m$ for a point $x\in\mathbb{R}$ and an integer $m$, then $\tau(\varphi)=m$. Indeed $\varphi^n(x)=x+nm$, and $|\varphi^n(x)-\varphi^n(0)|\le|x|+1$ for all $n\ge1$.
1. The translation number is not a homomorphism. There is a $\varphi\in\mathcal{H}$ with $\varphi(0)=0$ and $\varphi(\frac14)=\frac34$, and there is a $\psi\in\mathcal{H}$ with $\psi(\frac12)=\frac12$ and $\psi(\frac34)=\frac54$. By (2) we have $\tau(\varphi)=\tau(\psi)=0$. But $\psi(\varphi(\frac14))=\frac14+1$, and so $\tau(\psi\varphi)=1$.

So the class of $\delta\tau$ in $H_b^2(\mathcal{H};\mathbb{R})$ is not zero, and it is in the kernel of the comparison map. In particular the group $\mathcal{H}$ is not amenable.
:::

The translation numbers of all monotone maps $F\colon\mathbb{R}\to\mathbb{R}$ with $F(x+1)=F(x)+1$ are the subject of [](#sec-translation-numbers).

% history

Johnson showed in 1972 that the second bounded cohomology of a free group of rank $2$ is not zero, by the construction of an unbounded function on the group with a bounded coboundary (Proposition 2.8 of {cite}`Johnson1972`). Brooks constructed an infinite family of quasimorphisms on free groups, which count the occurrences of a word and of its inverse in the reduced words, and Mitsumatsu proved in 1984 that they give infinitely many linearly independent classes {cite:p}`Mitsumatsu1984`. The simpler quasimorphisms of {prf:ref}`thm-rolli-quasimorphisms` are due to Rolli, who presented them in a preprint of 2009 with this proof {cite:p}`Rolli2009`.

Matsumoto and Morita defined uniformly perfect groups in their paper of 1985 and proved for them that the comparison map in degree $2$ is injective. Their proof gives explicit chains with a given boundary. They applied the result to the group of the homeomorphisms of the circle that preserve the orientation, whose second bounded cohomology is a vector space of dimension one (Example 2.12 of {cite}`MatsumotoMorita1985`). The translation number modulo $\mathbb{Z}$ is the rotation number of a homeomorphism of the circle ({prf:ref}`def-rotation-number`). Mitsumatsu used translation numbers to compute the values of bounded classes on cycles in the $\ell^1$-homology of surface groups (Section 4 of {cite}`Mitsumatsu1984`).

According to Frigerio, the work of Bavard on the stable length of commutators probably renewed the interest in quasimorphisms. Many groups with a weak form of negative curvature, for example all non-elementary hyperbolic groups, have a second bounded cohomology of infinite dimension (Section 2.9 of {cite}`Frigerio2017`). The page follows Chapter 2 of the book of Frigerio.
% formalisation-note

Quasimorphisms are not formalised in Mathlib or in Tau Ceti. The translation number of {prf:ref}`ex-translation-number` is in Mathlib, in the file `Dynamics/Circle/RotationNumber/TranslationNumber.lean` by Yury Kudryashov. There it is defined for all monotone maps $\varphi\colon\mathbb{R}\to\mathbb{R}$ with $\varphi(x+1)=\varphi(x)+1$.
