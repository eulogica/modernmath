(sec-measure-preserving-maps)=
# Measure-preserving maps

A measure-preserving map is a measurable map between measure spaces such that the preimage of every measurable set has the same measure as
the set itself. If the two spaces are the same, the measure is said to be invariant under the map. For example, the map that doubles the
angle on a circle preserves length: the preimage of an arc consists of two arcs, each of half its length. So a measure-preserving map need
not be injective, and the definition speaks of preimages, not of images. Ergodic theory studies the maps that preserve a measure and, more
generally, the nonsingular maps, for which the preimages of null sets are null sets.

This page contains, as its main results, the rules for compositions, inverses, and sums of measures
({prf:ref}`prop-rules-for-measure-preserving-maps`); the comparison of a set with its preimage, also for sets that are not measurable
({prf:ref}`prop-measures-of-preimages`); the criterion that it is enough to check the preimages of a generating family of sets
({prf:ref}`prop-measure-preserving-on-generators`); and the theorem that a strictly increasing map of an interval that preserves a locally
finite and strictly positive measure fixes every point between two fixed points ({prf:ref}`thm-monotone-measure-preserving-maps`).

It also contains the definition of measure-preserving maps, invariant measures, and nonsingular maps
({prf:ref}`def-measure-preserving-map`); rotations, translations, and permutations as examples ({prf:ref}`ex-measure-preserving-maps`); the
rules for nonsingular maps ({prf:ref}`prop-nonsingular-maps`); the restriction of measure-preserving maps, and the gluing of two of them
({prf:ref}`prop-restriction-and-gluing-of-measure-preserving-maps`); the images of invariant measures
({prf:ref}`prop-images-of-invariant-measures`); the description of invariant measures by integrals, with the operator $f\mapsto f\circ T$ on
the Lebesgue spaces ({prf:ref}`prop-invariant-measures-and-integrals`); and a bound for the displacement of a set by the iterates of a map
({prf:ref}`prop-displacement-under-iterates`).

**Conventions.** Measures and measurable maps are as on [](#sec-measures-and-extension); image measures $\varphi_{*}\mu$, restrictions
$\mu|_A$, and absolute continuity are as on [](#sec-operations-on-measures). The words almost everywhere are used as in
{prf:ref}`def-almost-everywhere`, for sets and for maps. The domain of the completion of a measure $\mu$ on $\mathcal{A}$ is the
$\sigma$-algebra $\mathcal{A}_\mu$ ({prf:ref}`def-complete-measure`); it consists of the sets that are equal almost everywhere to a set in
$\mathcal{A}$, and we write $\mu(A)$ also for the value of the completion at $A\in\mathcal{A}_\mu$. The outer measure of an arbitrary set is
written $\mu^*$. We have $\mathbb{N}=\{0,1,2,\dots\}$. For a map $T\colon X\to X$ and $n\in\mathbb{N}$ the $n$th iterate is $T^n$, with
$T^0$ the identity, and $T^{-n}(A)$ is the preimage of $A\subseteq X$ under $T^n$, whether $T$ is bijective or not. The symmetric difference
of two sets is $A\mathbin{\triangle}B=(A\setminus B)\cup(B\setminus A)$, and $0\cdot\infty=0$.

(sec-mpm-definition)=
## Definition and examples

:::{prf:definition} Measure-preserving maps, invariant measures, and nonsingular maps
:label: def-measure-preserving-map

Let $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$ be measure spaces.

1. A map $\varphi\colon X\to Y$ is *measure-preserving* if it is measurable and $\varphi_{*}\mu=\nu$, that is, if
   $\mu(\varphi^{-1}(B))=\nu(B)$ for every $B\in\mathcal{B}$.
1. A measurable map $T\colon X\to X$ *preserves* $\mu$, and $\mu$ is *invariant* under $T$, if $T$ is measure-preserving as a map from
   $(X,\mathcal{A},\mu)$ to itself.
1. A measurable map $T\colon X\to X$ is *nonsingular* for $\mu$ if it is quasi-measure-preserving as a map from $(X,\mathcal{A},\mu)$ to
   itself ({prf:ref}`def-quasi-measure-preserving`), that is, if $\mu(T^{-1}(N))=0$ for every null set $N$ of $\mu$.
:::

A map that preserves $\mu$ is nonsingular for $\mu$. The word nonsingular is also used in a narrower sense, in which $\mu(T^{-1}(N))=0$
holds for a measurable set $N$ if and only if $\mu(N)=0$; here only one of the two implications is required. For conservative maps the two
senses agree; compare {prf:ref}`prop-operations-on-conservative-maps`(4). If $T$ is bijective and $T^{-1}$ is measurable, then $\mu$ is
invariant under $T$ if and only if it is invariant under the action of the group $\mathbb{Z}$ by the powers of $T$; compare
{prf:ref}`prop-rules-for-measures-invariant-under-actions`(5). The measure $\mu$ is invariant under $T$ if and only if it is invariant for
the kernel $x\mapsto\delta_{T(x)}$; compare {prf:ref}`prop-invariant-measures-of-kernels`(4).

:::{prf:example} Rotations, translations, and permutations
:label: ex-measure-preserving-maps

Let $\lambda$ be the Haar measure on the group $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with $\lambda(\mathbb{T})=1$. It is the image of Lebesgue
measure on $[0,1)$ under the projection $\mathbb{R}\to\mathbb{T}$.

1. For every $\alpha\in\mathbb{T}$ the rotation $u\mapsto u+\alpha$ of $\mathbb{T}$ preserves $\lambda$.
1. For every integer $n\neq0$ the map $E_n\colon\mathbb{T}\to\mathbb{T}$, $E_n(u)=nu$, preserves $\lambda$, although every point of
   $\mathbb{T}$ has $|n|$ preimages under $E_n$.
1. For every $t\in\mathbb{R}$ the translation $x\mapsto x+t$ of $\mathbb{R}$ preserves Lebesgue measure. The map $x\mapsto2x$ of
   $\mathbb{R}$ does not preserve Lebesgue measure, but it is nonsingular. No constant map $\mathbb{R}\to\mathbb{R}$ is nonsingular for
   Lebesgue measure.
1. Let $X$ be a finite nonempty set, all of whose subsets are measurable, and let $\mu(A)=|A|/|X|$ be the uniform measure. A map
   $T\colon X\to X$ preserves $\mu$ if and only if it is a permutation of $X$.
:::

:::{prf:proof}
The description of $\lambda$ is {prf:ref}`prop-integrals-of-periodic-functions`(3).

(1) The Haar measure is invariant under translations.

(2) The group $\mathbb{T}$ is compact by {prf:ref}`thm-circle-topology`(2). The map $E_n$ is a continuous homomorphism of $\mathbb{T}$ to
itself, and it is surjective, since it maps the class of $\frac xn$ to the class of $x$. By {prf:ref}`prop-haar-measure-compact-abelian`(3)
the image of $\lambda$ under $E_n$ is $\lambda$. If $nv=u$, then the preimages of $u$ are the points $v+w$ with $nw=0$. We have $nw=0$ if
and only if $|n|w=0$, and so there are $|n|$ such points $w$ by {prf:ref}`prop-circle-torsion`(2).

(3) The first statement is {prf:ref}`thm-lebesgue-measure`(2). The preimage of a Borel set $A$ under $x\mapsto2x$ is $\frac12A$, and its
Lebesgue measure is half the measure of $A$ by {prf:ref}`thm-linear-images-of-lebesgue-measure`(1). The preimage of the null set $\{x_0\}$
under the constant map with the value $x_0$ is $\mathbb{R}$.

(4) If $T$ preserves $\mu$, then $\mu(T^{-1}(\{x\}))=\frac1{|X|}$ for every $x\in X$, and so every point has exactly one preimage. If $T$ is
a permutation, then $|T^{-1}(A)|=|A|$ for every $A\subseteq X$.
:::

The flow of a continuously differentiable Lipschitz vector field on a finite-dimensional space preserves the volume if and only if the
divergence of the field is zero ({prf:ref}`thm-volume-under-evolution-maps`).

:::{prf:proposition} Rules for nonsingular maps
:label: prop-nonsingular-maps

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $T\colon X\to X$ be nonsingular for $\mu$.

1. The iterate $T^n$ is nonsingular for every $n\in\mathbb{N}$. If $S\colon X\to X$ is nonsingular for $\mu$, then so is $S\circ T$.
1. Let $n\in\mathbb{N}$, and let $A$ and $B$ be subsets of $X$. If $A\subseteq B$ almost everywhere, then $T^{-n}(A)\subseteq T^{-n}(B)$
   almost everywhere, and the same holds for equality almost everywhere. If $A\in\mathcal{A}_\mu$, then $T^{-n}(A)\in\mathcal{A}_\mu$. If
   two maps $f$ and $g$ on $X$ are equal almost everywhere, then so are $f\circ T^n$ and $g\circ T^n$.
1. If $A\subseteq X$ and $T^{-1}(A)=A$ almost everywhere, then $T^{-n}(A)=A$ almost everywhere for every $n\in\mathbb{N}$.
1. If $\nu$ is a measure on $\mathcal{A}$ that is equivalent to $\mu$, then $T$ is nonsingular for $\nu$.
1. If $A\in\mathcal{A}$ and $T(A)\subseteq A$, then $T$ is nonsingular for $\mu|_A$.
:::

:::{prf:proof}
(1) If $N$ is a null set, then $S^{-1}(N)$ is a null set, and so is $(S\circ T)^{-1}(N)=T^{-1}(S^{-1}(N))$. The first statement follows by
induction on $n$.

(2) By (1) we may assume that $n=1$. If $A\setminus B$ is contained in the null set $N$, then
$T^{-1}(A)\setminus T^{-1}(B)=T^{-1}(A\setminus B)$ is contained in the null set $T^{-1}(N)$. This proves the first statement, and the one
on equality follows. A set $A\in\mathcal{A}_\mu$ is equal almost everywhere to a set $A'\in\mathcal{A}$, by
{prf:ref}`prop-negligible-sets`(5). So $T^{-1}(A)$ is equal almost everywhere to $T^{-1}(A')\in\mathcal{A}$, and
$T^{-1}(A)\in\mathcal{A}_\mu$ by the same proposition. The points at which $f\circ T$ and $g\circ T$ differ form the preimage of the set of
the points at which $f$ and $g$ differ.

(3) If $T^{-n}(A)=A$ almost everywhere, then $T^{-(n+1)}(A)=T^{-n}(T^{-1}(A))=T^{-n}(A)=A$ almost everywhere, by (2).

(4) The measures $\mu$ and $\nu$ have the same null sets.

(5) Let $N\in\mathcal{A}$ with $\mu(A\cap N)=0$. Since $T(A)\subseteq A$, the set $A\cap T^{-1}(N)$ is contained in $T^{-1}(A\cap N)$, which
is a null set of $\mu$. So $\mu|_A(T^{-1}(N))=0$.
:::

(sec-mpm-rules)=
## Rules for measure-preserving maps

:::{prf:proposition} Compositions, inverses, and sums of measures
:label: prop-rules-for-measure-preserving-maps

Let $(X,\mu)$, $(Y,\nu)$, and $(Z,\varrho)$ be measure spaces, and let $\varphi\colon X\to Y$ and $\psi\colon Y\to Z$ be measurable maps.

1. The identity map of $X$ preserves $\mu$. If $\varphi$ and $\psi$ are measure-preserving, then so is $\psi\circ\varphi$. If
   $T\colon X\to X$ preserves $\mu$, then so does $T^n$ for every $n\in\mathbb{N}$.
1. If $\varphi$ is measure-preserving and $\varphi'\colon X\to Y$ is a measurable map that is equal to $\varphi$ almost everywhere, then
   $\varphi'$ is measure-preserving.
1. If $\varphi$ and $\psi\circ\varphi$ are measure-preserving, then so is $\psi$.
1. Let $\varphi$ be measure-preserving and bijective, and let $\varphi^{-1}$ be measurable. Then $\varphi^{-1}$ is measure-preserving. The
   map $\psi$ is measure-preserving if and only if $\psi\circ\varphi$ is. A measurable map $\chi$ from a measure space to $X$ is
   measure-preserving if and only if $\varphi\circ\chi$ is.
1. Let $\varphi$ be measure-preserving. Then $\mu(X)=\nu(Y)$. If $\nu$ is $\sigma$-finite, then so is $\mu$. If $\mu$ is s-finite, then so
   is $\nu$.
1. Let $\varphi$ be measure-preserving for $\mu$ and $\nu$, and also for the measures $\mu'$ on $X$ and $\nu'$ on $Y$. Then it is
   measure-preserving for $\mu+\mu'$ and $\nu+\nu'$, and for $c\mu$ and $c\nu$ with $c\in[0,\infty]$.
:::

:::{prf:proof}
(1) and (2) follow from the rules $(\psi\circ\varphi)_{*}\mu=\psi_{*}(\varphi_{*}\mu)$ and $\varphi'_{*}\mu=\varphi_{*}\mu$ of
{prf:ref}`prop-image-measures`(1).

(3) We have $\psi_{*}\nu=\psi_{*}(\varphi_{*}\mu)=(\psi\circ\varphi)_{*}\mu=\varrho$.

(4) We have $(\varphi^{-1})_{*}\nu=(\varphi^{-1}\circ\varphi)_{*}\mu=\mu$. The other two statements follow from (1), since
$\psi=(\psi\circ\varphi)\circ\varphi^{-1}$ and $\chi=\varphi^{-1}\circ(\varphi\circ\chi)$.

(5) The first statement is the definition with $B=Y$. The second is {prf:ref}`prop-image-measures`(4), and the third is
{prf:ref}`prop-s-finite-measures`(2).

(6) For measurable $B\subseteq Y$ we have $(\mu+\mu')(\varphi^{-1}(B))=\nu(B)+\nu'(B)$ and $c\mu(\varphi^{-1}(B))=c\nu(B)$.
:::

If $T\colon X\to X$ and $S\colon Y\to Y$ preserve the s-finite measures $\mu$ and $\nu$, then the map $(x,y)\mapsto(T(x),S(y))$ preserves
the product measure $\mu\otimes\nu$; this is a case of {prf:ref}`prop-rules-for-product-measures`(2). For maps $(x,y)\mapsto(T(x),S_x(y))$,
in which the second map depends on $x$, see {prf:ref}`prop-skew-products`.

:::{prf:proposition} Measures of preimages
:label: prop-measures-of-preimages

Let $\varphi\colon X\to Y$ be a measure-preserving map between the measure spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$.

1. If $B\in\mathcal{B}_\nu$, then $\varphi^{-1}(B)\in\mathcal{A}_\mu$ and $\mu(\varphi^{-1}(B))=\nu(B)$.
1. We have $\mu^*(\varphi^{-1}(B))\leq\nu^*(B)$ for every subset $B$ of $Y$. If $\varphi$ is injective and $\varphi(A)\in\mathcal{B}$ for
   every $A\in\mathcal{A}$, then $\mu^*(\varphi^{-1}(B))=\nu^*(B)$ for every subset $B$ of $Y$.
1. Let $B,C\in\mathcal{B}_\nu$. Then $\varphi^{-1}(B)=\varphi^{-1}(C)$ almost everywhere if and only if $B=C$ almost everywhere.
1. Let $Z$ be a measurable space in which every set with one element is measurable, and let $g\colon Y\to Z$ be measurable for
   $\mathcal{B}_\nu$. Then $g\circ\varphi$ is equal almost everywhere to a constant map if and only if $g$ is.
:::

:::{prf:proof}
(1) There are $C,D\in\mathcal{B}$ with $C\subseteq B\subseteq D$ and $\nu(D\setminus C)=0$. Then
$\varphi^{-1}(C)\subseteq\varphi^{-1}(B)\subseteq\varphi^{-1}(D)$, and $\mu(\varphi^{-1}(D)\setminus\varphi^{-1}(C))=\nu(D\setminus C)=0$.
So $\varphi^{-1}(B)\in\mathcal{A}_\mu$, and its measure is $\mu(\varphi^{-1}(C))=\nu(C)=\nu(B)$.

(2) If $D\in\mathcal{B}$ contains $B$, then $\varphi^{-1}(D)$ contains $\varphi^{-1}(B)$, and so $\mu^*(\varphi^{-1}(B))\leq\nu(D)$. This
proves the inequality. Now let $\varphi$ have the additional properties, and let $A\in\mathcal{A}$ contain $\varphi^{-1}(B)$. The set
$D=\varphi(A)\cup(Y\setminus\varphi(X))$ is in $\mathcal{B}$. It contains $B$, because a point of $B$ that lies in $\varphi(X)$ is the image
of a point of $\varphi^{-1}(B)\subseteq A$. Since $\varphi$ is injective, $\varphi^{-1}(D)=A$. So $\nu^*(B)\leq\nu(D)=\mu(A)$, and therefore
$\nu^*(B)\leq\mu^*(\varphi^{-1}(B))$.

(3) By (1) the sets $B\setminus C$ and $\varphi^{-1}(B)\setminus\varphi^{-1}(C)$ have the same measure, and so have $C\setminus B$ and
$\varphi^{-1}(C)\setminus\varphi^{-1}(B)$. A set in $\mathcal{A}_\mu$ or in $\mathcal{B}_\nu$ is negligible if and only if its measure is
zero, by {prf:ref}`prop-negligible-sets`(2) and (5).

(4) For $c\in Z$ the set of the points $y$ with $g(y)\neq c$ is in $\mathcal{B}_\nu$, and its preimage is the set of the points $x$ with
$g(\varphi(x))\neq c$. By (1) the two sets have the same measure. So one of them is negligible if and only if the other is, by
{prf:ref}`prop-negligible-sets`(2) and (5).
:::

The inequality in (2) can be strict. Let $X=\{1\}$ with $\mu(X)=1$, let $Y=\{1,2\}$ with the $\sigma$-algebra $\{\varnothing,Y\}$ and
$\nu(Y)=1$, and let $\varphi$ be the inclusion. For $B=\{2\}$ the preimage is empty, but $\nu^*(B)=1$.

:::{prf:proposition} Restriction and gluing
:label: prop-restriction-and-gluing-of-measure-preserving-maps

Let $\varphi$ and $\psi$ be measure-preserving maps from $(X,\mathcal{A},\mu)$ to $(Y,\mathcal{B},\nu)$.

1. If $B\in\mathcal{B}$, then $\varphi$ is measure-preserving for the measures $\mu|_{\varphi^{-1}(B)}$ and $\nu|_B$. In particular, if
   $T\colon X\to X$ preserves $\mu$ and $A\in\mathcal{A}$ satisfies $T^{-1}(A)=A$, then $T$ preserves $\mu|_A$.
1. Let $\varphi$ be injective, and let $\varphi(A)\in\mathcal{B}$ for every $A\in\mathcal{A}$. Then $\varphi$ is measure-preserving for the
   measures $\mu|_A$ and $\nu|_{\varphi(A)}$ for every $A\in\mathcal{A}$.
1. Let $B\in\mathcal{B}$ with $\varphi^{-1}(B)=\psi^{-1}(B)$, and let $A$ be this set. The map $\chi\colon X\to Y$ that is equal to
   $\varphi$ on $A$ and to $\psi$ on $X\setminus A$ is measure-preserving.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-restrictions-of-measures`(2) the image of $\mu|_{\varphi^{-1}(B)}$ under $\varphi$ is $(\varphi_{*}\mu)|_B=\nu|_B$.

(2) This is (1) for $B=\varphi(A)$, since $\varphi^{-1}(\varphi(A))=A$.

(3) The map $\chi$ is measurable by {prf:ref}`prop-measurable-in-pieces`(1). Let $D\in\mathcal{B}$. Then

$$
\chi^{-1}(D)\cap A=\varphi^{-1}(D\cap B)\qquad\text{and}\qquad\chi^{-1}(D)\setminus A=\psi^{-1}(D\setminus B),
$$

and therefore $\mu(\chi^{-1}(D))=\nu(D\cap B)+\nu(D\setminus B)=\nu(D)$ by {prf:ref}`prop-measure-properties`(1).
:::

:::{prf:proposition} Images of invariant measures
:label: prop-images-of-invariant-measures

Let $(X,\mathcal{A},\mu)$ be a measure space and $Y$ a measurable space, let $T\colon X\to X$, $S\colon Y\to Y$, and $\varphi\colon X\to Y$
be measurable maps, and suppose that $\varphi(T(x))=S(\varphi(x))$ for almost every $x\in X$. If $T$ preserves $\mu$, then $S$ preserves
$\varphi_{*}\mu$. If $T$ is nonsingular for $\mu$, then $S$ is nonsingular for $\varphi_{*}\mu$.
:::

:::{prf:proof}
Let $T$ preserve $\mu$. By {prf:ref}`prop-image-measures`(1),

$$
S_{*}(\varphi_{*}\mu)=(S\circ\varphi)_{*}\mu=(\varphi\circ T)_{*}\mu=\varphi_{*}(T_{*}\mu)=\varphi_{*}\mu .
$$

Let $T$ be nonsingular for $\mu$, and let $N\subseteq Y$ be a null set of $\varphi_{*}\mu$. The set $\varphi^{-1}(S^{-1}(N))$ is equal
almost everywhere to $T^{-1}(\varphi^{-1}(N))$, which is a null set. So $(\varphi_{*}\mu)(S^{-1}(N))=0$.
:::

(sec-mpm-criteria)=
## Criteria

:::{prf:proposition} Measure-preserving maps on a generating set
:label: prop-measure-preserving-on-generators

Let $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$ be measure spaces, let $\mathcal{C}$ be a $\pi$-system with
$\sigma(\mathcal{C})=\mathcal{B}$, and let $\varphi\colon X\to Y$ be a map such that $\varphi^{-1}(C)\in\mathcal{A}$ and
$\mu(\varphi^{-1}(C))=\nu(C)$ for every $C\in\mathcal{C}$. Suppose that $\mu(X)=\nu(Y)<\infty$, or that $Y$ is the union of a sequence of
members of $\mathcal{C}$ of finite measure. Then $\varphi$ is measure-preserving.
:::

:::{prf:proof}
The map $\varphi$ is measurable by {prf:ref}`prop-measurable-maps`(2). The measures $\varphi_{*}\mu$ and $\nu$ agree on $\mathcal{C}$, and
$\varphi_{*}\mu(Y)=\mu(X)$. So they are equal by {prf:ref}`thm-uniqueness-of-measures`.
:::

For instance, a map of $[0,1)$ into itself preserves Lebesgue measure if the preimage of every interval $[a,b)\subseteq[0,1)$ is a finite
union of disjoint intervals whose lengths have the sum $b-a$.

:::{prf:proposition} Invariant measures and integrals
:label: prop-invariant-measures-and-integrals

Let $(X,\mathcal{A},\mu)$ be a measure space, and let $T\colon X\to X$ be measurable.

1. The measure $\mu$ is invariant under $T$ if and only if $\int f\circ T\,d\mu=\int f\,d\mu$ for every measurable function
   $f\colon X\to[0,\infty]$. If $X$ is a perfectly normal space, for example a metrizable space, $\mathcal{A}$ is its Borel
   $\sigma$-algebra, and $\mu$ is finite, then it is enough that the equation holds for every bounded continuous function
   $f\colon X\to[0,\infty)$.
1. Let $\mu$ be invariant under $T$, and let $0<p\leq\infty$. Then $U_Tf=f\circ T$ defines a linear map $U_T\colon L^p(\mu)\to L^p(\mu)$
   with $\|U_Tf\|_p=\|f\|_p$ for every $f\in L^p(\mu)$. We have $U_T^nf=f\circ T^n$ for every $n\in\mathbb{N}$, and
   $\int U_Tf\,d\mu=\int f\,d\mu$ if $p=1$.
1. If moreover $T$ is bijective and $T^{-1}$ is measurable, then $U_T$ is bijective, and its inverse is $U_{T^{-1}}$. In particular $U_T$ is
   then a unitary operator on the Hilbert space $L^2(\mu)$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-integrals-for-derived-measures`(1) we have $\int f\circ T\,d\mu=\int f\,d(T_{*}\mu)$. If $T_{*}\mu=\mu$, this is
$\int f\,d\mu$. Conversely the equation for the functions $1_A$ with $A\in\mathcal{A}$ says that $T_{*}\mu=\mu$. In the second case it is
enough to know the equation for bounded continuous functions, by {prf:ref}`thm-measures-determined-by-continuous-functions`(1).

(2) {prf:ref}`prop-lebesgue-spaces-and-maps`(1) for $\varphi=T$ and $\nu=T_{*}\mu=\mu$ says that $U_T$ is well defined and linear and
preserves $\|\cdot\|_p$. The formula for $U_T^n$ follows by induction, and the one for the integrals is
{prf:ref}`prop-integrable-for-derived-measures`(1).

(3) By {prf:ref}`prop-rules-for-measure-preserving-maps`(4) the map $T^{-1}$ preserves $\mu$, and
$f\circ T\circ T^{-1}=f\circ T^{-1}\circ T=f$. So $U_T$ is bijective, and its inverse is $U_{T^{-1}}$. The space $L^2(\mu)$ is a Hilbert
space by {prf:ref}`ex-hilbert-spaces`(2), and by (2) the map $U_T$ is a linear isometry of it onto itself, that is, a unitary operator
({prf:ref}`def-self-adjoint-operator`(3)).
:::

The operator $U_T$ is called the *Koopman operator* of $T$. The means $\frac1N\sum_{n<N}U_T^nf$ converge in $L^2(\mu)$, by the mean ergodic
theorem ({prf:ref}`thm-mean-ergodic-hilbert`).

(sec-mpm-iterates)=
## Iterates and monotone maps

:::{prf:proposition} Displacement of a set under iterates
:label: prop-displacement-under-iterates

Let $T\colon X\to X$ preserve the measure $\mu$ of the measure space $(X,\mathcal{A},\mu)$, and let $A\in\mathcal{A}_\mu$. Then

$$
\mu\big(A\mathbin{\triangle}T^{-n}(A)\big)\leq n\,\mu\big(A\mathbin{\triangle}T^{-1}(A)\big)\qquad\text{for every }n\in\mathbb{N}.
$$
:::

:::{prf:proof}
For $n=0$ both sides are $0$. Let the inequality hold for $n$. We have

$$
A\mathbin{\triangle}T^{-(n+1)}(A)\subseteq\big(A\mathbin{\triangle}T^{-n}(A)\big)\cup\big(T^{-n}(A)\mathbin{\triangle}T^{-(n+1)}(A)\big),
$$

and the last set is $T^{-n}(A\mathbin{\triangle}T^{-1}(A))$. Since $T^n$ preserves $\mu$, its measure is
$\mu(A\mathbin{\triangle}T^{-1}(A))$ by {prf:ref}`prop-measures-of-preimages`(1). The inequality for $n+1$ follows.
:::

:::{prf:theorem} Strictly increasing maps that preserve a measure
:label: thm-monotone-measure-preserving-maps

Let $X$ be a linearly ordered space that is densely ordered and Dedekind complete, for example an interval of the real line. Let $\mu$ be a
measure on a $\sigma$-algebra that contains the open subsets of $X$, and suppose that $\mu$ is locally finite and strictly positive. Let
$h\colon X\to X$ be a strictly increasing map that preserves $\mu$, and let $y$ be a fixed point of $h$.

1. If $x\leq y$, then $h(x)\leq x$. If $x\geq y$, then $h(x)\geq x$.
1. Every point of $X$ that lies between two fixed points of $h$ is a fixed point of $h$.
:::

:::{prf:proof}
(1) Let $x<y$, and suppose that $x<h(x)$. We have $h(x)<h(y)=y$. Since $h$ is strictly increasing and the order is linear, a point $z\in X$
satisfies $h(x)<h(z)\leq h(y)$ if and only if $x<z\leq y$. So the preimage of the interval $(h(x),y]$ under $h$ is $(x,y]$, and

$$
\mu((x,y])=\mu((h(x),y]) .
$$

The interval $[x,y]$ is compact by {prf:ref}`thm-compact-linear-order`(2), and so its measure is finite by
{prf:ref}`prop-locally-finite-measures`(1). It follows that $\mu((x,h(x)])=\mu((x,y])-\mu((h(x),y])=0$. But the open interval $(x,h(x))$ is
not empty, because $X$ is densely ordered, and so it has positive measure. This is a contradiction. The second statement is the first one
for the opposite order, which has the same topology and the same closed intervals, and so is Dedekind complete by
{prf:ref}`thm-compact-linear-order`(2).

(2) Let $y_1\leq x\leq y_2$ with fixed points $y_1$ and $y_2$. By (1) we have $h(x)\leq x$ and $h(x)\geq x$.
:::

In item (1) the point $y$ must be a fixed point: the translation $x\mapsto x+1$ of the real line is strictly increasing and preserves
Lebesgue measure, but it moves every point to the right.

% history

Measures that are preserved by a motion come from mechanics. Poincaré's memoir of 1890 on the three-body problem uses integral invariants,
such as the volume of a region that is carried along by the solutions of the differential equations, to show that the solutions that do not
return near their initial position are exceptional (§ 8, pp. 67–73 of {cite}`Poincare1890TroisCorps`). In 1928 Birkhoff and Smith studied
the integrals $\int F\,d\sigma$ that are invariant under a transformation of a surface (pp. 365–368 of {cite}`BirkhoffSmith1928`). Koopman
observed in 1931 that a flow with a positive integral invariant acts by unitary operators $\varphi\mapsto\varphi\circ S_t$ on a Hilbert
space of functions (p. 316 of {cite}`Koopman1931`), which is {prf:ref}`prop-invariant-measures-and-integrals`(3). These operators are the
starting point of von Neumann's ergodic theorem (p. 70 of {cite}`vonNeumann1932Ergodic`). The paper of 1932 also goes beyond mechanics: it
remarks that the spectral representation of these operators remains valid for every one-parameter group of bijections that depends
measurably on the time and carries measurable sets to measurable sets of the same measure (p. 79 of {cite}`vonNeumann1932Ergodic`).

In these works the maps are bijective. Halmos's survey of 1949 begins with bijective maps for which the image and the preimage of a
measurable set have the same measure as the set (p. 1015 of {cite}`Halmos1949`). It then turns to maps that need not be injective, for which
the preimage of every measurable set is measurable and has the same measure as the set; the example is $x\mapsto2x$ modulo $1$ on the unit
interval (p. 1017 of {cite}`Halmos1949`). This is the present definition. The lecture notes of Hochman give the rotations and the map
$x\mapsto2x$ as first examples (Examples 2.1.4 and 2.1.5 of {cite}`Hochman2013`).

In the literature on maps that do not preserve a measure, the word nonsingular often means that a set and its preimage are null sets at the
same time (Glossary of {cite}`DanilenkoSilva2022`). Kotus and Urbański also use it in this sense (Definition 2.1.11 of
{cite}`KotusUrbanski2020`), and they express the condition of {prf:ref}`def-measure-preserving-map`(3) by calling the measure
quasi-invariant (Definition 2.1.1 of {cite}`KotusUrbanski2020`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Measure-preserving maps are in
`Mathlib/Dynamics/Ergodic/MeasurePreserving.lean` (by Yury Kudryashov), and nonsingular maps are the quasi-measure-preserving maps of
`Mathlib/MeasureTheory/Measure/QuasiMeasurePreserving.lean` (by Johannes Hölzl and Mario Carneiro), which in Mathlib need only be measurable
up to a null set. The gluing of two maps, the comparison of sets with their preimages, and the theorem on strictly increasing maps are in
`TauCeti/Dynamics/Ergodic/MeasurePreserving.lean` (by the Tau Ceti contributors).
