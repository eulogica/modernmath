(sec-factors-and-isomorphisms-of-measure-preserving-maps)=
# Factors and isomorphisms of measure-preserving maps

A factor map from one measure-preserving map $T$ to another one, $S$, is a measure-preserving map $\varphi$ between their spaces such that
$\varphi(T(x))=S(\varphi(x))$ for almost every point $x$. If null sets can be removed from both spaces so that $\varphi$ becomes a bijection
with a measurable inverse, then $T$ and $S$ are isomorphic modulo null sets. In this case $T$ is ergodic if and only if $S$ is, and the two
maps have the same eigenvalues. For example, let $T$ be the rotation of a circle by an angle that is an irrational multiple of the full
angle. The doubling of the angles is a factor map from $T$ to the rotation by twice the angle, and every point has two preimages under it.
The reflection of the circle in a line through its centre is an isomorphism from $T$ to the rotation by the opposite angle. Apart from $T$
itself, this is the only rotation of the circle that is isomorphic to $T$.

This page contains, as its main results, the theorem that a factor map from a nonsingular map $T$ satisfies its equation at every point of a
conull set that $T$ maps into itself ({prf:ref}`thm-factor-maps-on-invariant-sets`); the description of the isomorphisms by two
measure-preserving maps that are inverse to each other almost everywhere ({prf:ref}`thm-isomorphism-by-almost-inverse-maps`); the theorem
that isomorphic measure-preserving maps have unitarily equivalent Koopman operators and the same eigenvalues
({prf:ref}`thm-koopman-operators-of-isomorphic-maps`); the characterisation of the factor maps between standard Borel spaces that are
isomorphisms ({prf:ref}`thm-factor-maps-that-are-isomorphisms`); the theorem that all atomless probability measures on standard Borel spaces
give isomorphic measure spaces ({prf:ref}`thm-atomless-measures-on-standard-borel-spaces`); and the correspondence between the factors of a
map and its invariant $\sigma$-algebras ({prf:ref}`thm-factors-given-by-sigma-algebras` and {prf:ref}`thm-comparison-of-factors`).

It also contains a lemma on statements that hold almost everywhere ({prf:ref}`lem-conull-sets-mapped-into-themselves`); the definitions of
factor maps ({prf:ref}`def-factor-map`) and of isomorphisms modulo null sets ({prf:ref}`def-isomorphism-modulo-null-sets`); the rules for
factor maps ({prf:ref}`prop-rules-for-factor-maps`) and for their changes on null sets
({prf:ref}`prop-factor-maps-defined-almost-everywhere`); the factor maps of products ({prf:ref}`prop-factor-maps-of-products` and
{prf:ref}`prop-factor-maps-of-products-with-kernels`); the Koopman operator of a factor ({prf:ref}`thm-koopman-operators-of-factors`); the
fact that isomorphism is an equivalence relation ({prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`); the restriction
of a map to a conull set ({prf:ref}`prop-restriction-to-a-conull-invariant-set`); the invariance of ergodicity
({prf:ref}`prop-ergodicity-under-isomorphism`); the isomorphisms that are given by Borel isomorphisms of the whole spaces
({prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`); and examples ({prf:ref}`ex-isomorphic-and-nonisomorphic-maps`).

**Conventions.** The conventions are those of [](#sec-measure-preserving-maps). In particular $\mathbb{N}=\{0,1,2,\dots\}$, and $T^{-n}(A)$
is the preimage of $A$ under the $n$th iterate $T^n$ of a map $T\colon X\to X$. Unless something else is said, $(X,\mathcal{A},\mu)$ and
$(Y,\mathcal{B},\nu)$ are measure spaces without any condition of finiteness, and $T\colon X\to X$ and $S\colon Y\to Y$ are measurable maps.
A set $X_0\in\mathcal{A}$ is conull if $\mu(X\setminus X_0)=0$. Such a set carries the $\sigma$-algebra of the measurable subsets of $X$
that are contained in $X_0$, and the subspace measure $\mu_{X_0}$, which is the restriction of the function $\mu$ to this $\sigma$-algebra
({prf:ref}`def-restriction-of-measure` and {prf:ref}`prop-subspace-measure`). Nonsingular maps are as in
{prf:ref}`def-measure-preserving-map`; every map that preserves $\mu$ is nonsingular for $\mu$. The spaces $L^p(\mu)$ consist of functions
with values in $\mathbb{C}$, and $U_T$ is the Koopman operator $f\mapsto f\circ T$ ({prf:ref}`def-koopman-operator`).

(sec-fi-factor-maps)=
## Factor maps

If a statement holds at almost every point, one would like to remove the exceptional points from the space. The following lemma does this in
such a way that a given nonsingular map still acts on the remaining set.

:::{prf:lemma} Conull sets that are mapped into themselves
:label: lem-conull-sets-mapped-into-themselves

Let $T\colon X\to X$ be nonsingular for $\mu$, and let a statement about the points of $X$ hold almost everywhere. Then there is a conull
set $X_0\in\mathcal{A}$ with $T(X_0)\subseteq X_0$ such that the statement holds at every point of $X_0$.
:::

:::{prf:proof}
The points at which the statement fails are contained in a null set $N$. By {prf:ref}`prop-nonsingular-maps`(1) the sets $T^{-n}(N)$ with
$n\in\mathbb{N}$ are null sets, and so $X_0=X\setminus\bigcup_{n\geq0}T^{-n}(N)$ is conull. If $x\in X_0$, then
$T^n(T(x))=T^{n+1}(x)\notin N$ for every $n\in\mathbb{N}$, and hence $T(x)\in X_0$. The statement holds on $X_0$, because
$X_0\cap N=\varnothing$.
:::

If $T$ is bijective, and if $T^{-1}$ is measurable and nonsingular as well, then one can choose $X_0$ with $T(X_0)=X_0$: the sets $T^n(N)$
with $n\in\mathbb{Z}$ are null sets, and one takes the complement of their union. For other maps $T^{-1}(X_0)=X_0$ cannot be achieved in
general. Let $X=\{0,1\}$ with $\mu(\{0\})=0$ and $\mu(\{1\})=1$, and let $T(0)=T(1)=1$. The statement $x=1$ holds almost everywhere, and it
forces $X_0=\{1\}$, but $T^{-1}(X_0)=X$.

:::{prf:definition} Factor maps
:label: def-factor-map

Let $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$ be measure spaces, and let $T\colon X\to X$ and $S\colon Y\to Y$ be measurable maps.

1. A *factor map* from $T$ to $S$ is a measure-preserving map $\varphi\colon X\to Y$ with $\varphi(T(x))=S(\varphi(x))$ for almost every
   $x\in X$. If there is a factor map from $T$ to $S$, then $S$ is a *factor* of $T$, and $T$ is an *extension* of $S$.
1. A *measure-preserving system* is a quadruple $(X,\mathcal{A},\mu,T)$ that consists of a measure space and of a map $T$ which preserves
   $\mu$. The words factor map, factor, and extension are also used for measure-preserving systems.
:::

If $T$ preserves $\mu$, then every factor $S$ of $T$ preserves its measure $\nu$, and if $T$ is nonsingular for $\mu$, then so is $S$ for
$\nu$ ({prf:ref}`prop-images-of-invariant-measures`). If $T$ is ergodic, then so is every factor of $T$
({prf:ref}`prop-factors-of-ergodic-maps`). A factor map need not be surjective, but it is almost surjective in the following sense: if a set
$B\in\mathcal{B}$ contains $\varphi(X)$, then $\nu(Y\setminus B)=\mu(\varphi^{-1}(Y\setminus B))=0$. In topological dynamics the factors are
given by continuous surjective maps, and the equation holds at every point; compare {prf:ref}`def-semiconjugacy-of-flows`. Factor maps
between actions of groups and semigroups are in {prf:ref}`def-factor-map-of-actions`.

:::{prf:proposition} Rules for factor maps
:label: prop-rules-for-factor-maps

Let $\varphi$ be a factor map from $T$, for the measure $\mu$ on $X$, to $S$, for the measure $\nu$ on $Y$.

1. The identity map of $X$ is a factor map from $T$ to $T$. If $\psi$ is a factor map from $S$ to a measurable map $R\colon Z\to Z$ of a
   measure space $(Z,\varrho)$, then $\psi\circ\varphi$ is a factor map from $T$ to $R$.
1. For every $c\in[0,\infty]$ the map $\varphi$ is a factor map from $T$, for the measure $c\mu$, to $S$, for the measure $c\nu$.
1. If $T$ is nonsingular for $\mu$, then $\varphi$ is a factor map from $T^n$ to $S^n$ for every $n\in\mathbb{N}$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-measure-preserving-maps`(1) the maps in question are measure-preserving. Let $N$ be a null set of $\nu$ with
$\psi(S(y))=R(\psi(y))$ for $y\in Y\setminus N$. The set $\varphi^{-1}(N)$ is a null set. For almost every $x\in X$ we therefore have
$\psi(\varphi(T(x)))=\psi(S(\varphi(x)))=R(\psi(\varphi(x)))$.

(2) The map $\varphi$ is measure-preserving for $c\mu$ and $c\nu$ by {prf:ref}`prop-rules-for-measure-preserving-maps`(6), and a null set of
$\mu$ is a null set of $c\mu$.

(3) For $n=0$ the claim is clear. Suppose that $\varphi\circ T^n=S^n\circ\varphi$ almost everywhere. By {prf:ref}`prop-nonsingular-maps`(2)
we have $\varphi\circ T^{n+1}=(\varphi\circ T^n)\circ T=S^n\circ\varphi\circ T$ almost everywhere, and
$S^n\circ\varphi\circ T=S^{n+1}\circ\varphi$ almost everywhere because $\varphi$ is a factor map.
:::

The hypothesis in (3) cannot be omitted. Let all subsets of $X=Y=\{0,1,2\}$ be measurable, let $\mu=\nu=\delta_0$, and let $T(0)=S(0)=1$,
$T(1)=2$, $S(1)=0$, and $T(2)=S(2)=2$. The identity map is a factor map from $T$ to $S$, but it is not one from $T^2$ to $S^2$, since
$T^2(0)=2$ and $S^2(0)=0$.

A map in ergodic theory is often given only almost everywhere, and the following proposition says that this is enough.

:::{prf:proposition} Changes on null sets
:label: prop-factor-maps-defined-almost-everywhere

Let $T\colon X\to X$ and $S\colon Y\to Y$ be measurable maps of the measure spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$.

1. Let $T$ be nonsingular for $\mu$, and let $\varphi$ be a factor map from $T$ to $S$. If $T'\colon X\to X$, $S'\colon Y\to Y$, and
   $\varphi'\colon X\to Y$ are measurable maps that are equal almost everywhere to $T$, $S$, and $\varphi$, then $\varphi'$ is a factor map
   from $T'$ to $S'$.
1. Let $X_0\in\mathcal{A}$ and $Y_0\in\mathcal{B}$ be conull sets with $T(X_0)\subseteq X_0$, and let $\varphi_0\colon X_0\to Y_0$ be a
   measurable map with $\mu(\varphi_0^{-1}(B))=\nu(B)$ for every $B\in\mathcal{B}$ with $B\subseteq Y_0$ and with
   $\varphi_0(T(x))=S(\varphi_0(x))$ for almost every $x\in X_0$. Let $y_0\in Y$, and let $\varphi\colon X\to Y$ be equal to $\varphi_0$ on
   $X_0$ and to $y_0$ on $X\setminus X_0$. Then $\varphi$ is a factor map from $T$ to $S$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-measure-preserving-maps`(2) the map $\varphi'$ is measure-preserving. Almost everywhere we have

$$
\varphi'\circ T'=\varphi'\circ T=\varphi\circ T=S\circ\varphi=S'\circ\varphi=S'\circ\varphi' .
$$

The second equation holds because $T$ is nonsingular, and the fourth one because $\varphi$ is measure-preserving.

(2) The map $\varphi$ is measurable by {prf:ref}`prop-measurable-in-pieces`(1). For $B\in\mathcal{B}$ the sets $\varphi^{-1}(B)$ and
$\varphi_0^{-1}(B\cap Y_0)$ differ only by a subset of the null set $X\setminus X_0$, and so $\mu(\varphi^{-1}(B))=\nu(B\cap Y_0)=\nu(B)$.
For almost every $x\in X_0$ we have $\varphi(T(x))=\varphi_0(T(x))=S(\varphi_0(x))=S(\varphi(x))$, since $T(x)\in X_0$.
:::

So, for a nonsingular map $T$, whether $\varphi$ is a factor map from $T$ to $S$ depends only on the classes of $T$, $S$, and $\varphi$ for
equality almost everywhere. In the same way a map $T$ need be given only on a conull set $X_1\in\mathcal{A}$: if $T\colon X_1\to X$ is
measurable and the preimages of null sets are null sets, then every measurable extension of $T$ to $X$, for example the one with $T(x)=x$
for $x\in X\setminus X_1$, is nonsingular, and any two of them are equal almost everywhere.

:::{prf:theorem} Factor maps on invariant sets
:label: thm-factor-maps-on-invariant-sets

Let $T\colon X\to X$ be nonsingular for $\mu$, let $S\colon Y\to Y$ be measurable, and let $\varphi\colon X\to Y$ be measure-preserving.
Then $\varphi$ is a factor map from $T$ to $S$ if and only if there is a conull set $X_0\in\mathcal{A}$ with $T(X_0)\subseteq X_0$ and
$\varphi(T(x))=S(\varphi(x))$ for every $x\in X_0$.
:::

:::{prf:proof}
If $\varphi$ is a factor map, we apply {prf:ref}`lem-conull-sets-mapped-into-themselves` to the statement $\varphi(T(x))=S(\varphi(x))$. The
converse is clear.
:::

:::{prf:proposition} Factor maps of products
:label: prop-factor-maps-of-products

Let $T\colon X\to X$ and $T'\colon X'\to X'$ be measurable maps of the measure spaces $(X,\mu)$ and $(X',\mu')$, and let $\mu$ and $\mu'$ be
s-finite. Let $T\times T'$ be the map $(x,x')\mapsto(T(x),T'(x'))$ of $X\times X'$, with the measure $\mu\otimes\mu'$.

1. Let $\varphi$ be a factor map from $T$ to $S$, and let $\varphi'$ be a factor map from $T'$ to a measurable map $S'\colon Y'\to Y'$ of a
   measure space $(Y',\nu')$. As the images of $\mu$ and $\mu'$ the measures $\nu$ and $\nu'$ are s-finite. The map
   $(x,x')\mapsto(\varphi(x),\varphi'(x'))$ is a factor map from $T\times T'$ to $S\times S'$, for the measure $\nu\otimes\nu'$ on
   $Y\times Y'$.
1. If $\mu'(X')=1$, then the projection $(x,x')\mapsto x$ is a factor map from $T\times T'$ to $T$. If $\mu(X)=1$, then the projection
   $(x,x')\mapsto x'$ is a factor map from $T\times T'$ to $T'$.
1. If $\mu(X)=1$, then the constant map of $X$ to a space $\{y\}$ with one point and with the measure $\delta_y$ is a factor map from $T$ to
   the identity map of $\{y\}$.
:::

:::{prf:proof}
The maps of the products are measurable by {prf:ref}`prop-maps-into-products`.

(1) The measures $\nu$ and $\nu'$ are the images of $\mu$ and $\mu'$ under $\varphi$ and $\varphi'$, and so they are s-finite
({prf:ref}`prop-rules-for-measure-preserving-maps`(5)). By {prf:ref}`prop-rules-for-product-measures`(2) the map is measure-preserving. If
$\varphi(T(x))=S(\varphi(x))$ for $x$ outside a null set $N$, and $\varphi'(T'(x'))=S'(\varphi'(x'))$ for $x'$ outside a null set $N'$, then
the equation for the products holds outside $(N\times X')\cup(X\times N')$, which is a null set of $\mu\otimes\mu'$.

(2) The projections take $\mu\otimes\mu'$ to $\mu'(X')\mu$ and to $\mu(X)\mu'$ by the definition of the product measure, and they satisfy
the equation of a factor map at every point. (3) The image of $\mu$ under the constant map is $\mu(X)\delta_y$
({prf:ref}`prop-image-measures`(2)).
:::

In particular $T$ and $T'$ are factors of $T\times T'$ if both measures are probability measures. In the next proposition the measure on the
second factor depends on the point of the first one.

:::{prf:proposition} Factor maps of products with kernels
:label: prop-factor-maps-of-products-with-kernels

Let $\varrho$ be an s-finite measure on a measurable space $P$, let $\kappa$ be an s-finite kernel from $P$ to a measurable space $X$, and
let $T\colon X\to X$ be measurable. Let $\mathrm{id}\times T$ be the map $(p,x)\mapsto(p,T(x))$ of $P\times X$, with the measure
$\varrho\otimes\kappa$.

1. The projection $(p,x)\mapsto x$ is a factor map from $\mathrm{id}\times T$ to $T$, for the measure $\kappa\bullet\varrho$ on $X$. If
   $\kappa$ is a probability kernel, then the projection $(p,x)\mapsto p$ is a factor map from $\mathrm{id}\times T$ to the identity map of
   $P$, for the measure $\varrho$.
1. If $T$ preserves the measure $\kappa(p)$ for almost every $p\in P$, then $\mathrm{id}\times T$ preserves $\varrho\otimes\kappa$, and $T$
   preserves $\kappa\bullet\varrho$.
:::

:::{prf:proof}
(1) The images of $\varrho\otimes\kappa$ under the two projections are $\kappa\bullet\varrho$ and, if $\kappa$ is a probability kernel,
$\varrho$. This is {prf:ref}`thm-products-of-kernels`(5), applied to the kernel from a space with one point that is given by $\varrho$. Both
projections satisfy the equation of a factor map at every point, and $\mathrm{id}\times T$ is measurable by
{prf:ref}`prop-maps-into-products`.

(2) Let $D\subseteq P\times X$ be measurable, and let $D_p=\{x\in X:(p,x)\in D\}$. The section of $(\mathrm{id}\times T)^{-1}(D)$ at $p$ is
$T^{-1}(D_p)$. For almost every $p$ its measure for $\kappa(p)$ is $\kappa(p)(D_p)$. So

$$
\begin{aligned}
(\varrho\otimes\kappa)\big((\mathrm{id}\times T)^{-1}(D)\big)&=\int\kappa(p)(T^{-1}(D_p))\,d\varrho(p)\\
&=\int\kappa(p)(D_p)\,d\varrho(p)=(\varrho\otimes\kappa)(D).
\end{aligned}
$$

The second claim follows from (1) and {prf:ref}`prop-images-of-invariant-measures`.
:::

By the ergodic decomposition every measurable map $T$ of a standard Borel space that preserves a probability measure $\mu$ is such a factor,
with ergodic measures $\kappa(p)$: compare {prf:ref}`thm-ergodic-decomposition`, where $P=X$, $\varrho=\mu$, and $\kappa(p)=\mu_p$.

:::{prf:theorem} The Koopman operator of a factor
:label: thm-koopman-operators-of-factors

Let $T$ preserve $\mu$, let $\varphi$ be a factor map from $T$ to $S$, and let $1\leq p\leq\infty$.

1. The map $J\colon L^p(\nu)\to L^p(\mu)$, $Jg=g\circ\varphi$, is a linear isometry with $U_TJ=JU_S$. Its range consists of the functions in
   $L^p(\mu)$ that are equal almost everywhere to a function which is measurable for the $\sigma$-algebra
   $\varphi^{-1}(\mathcal{B})=\{\varphi^{-1}(B):B\in\mathcal{B}\}$.
1. If $g\in L^p(\nu)$ is an eigenfunction of $S$ for $c\in\mathbb{C}$, then $g\circ\varphi$ is an eigenfunction of $T$ for $c$. In
   particular every eigenvalue of $S$ on $L^p(\nu)$ is an eigenvalue of $T$ on $L^p(\mu)$.
:::

:::{prf:proof}
The map $S$ preserves $\nu$ by {prf:ref}`prop-images-of-invariant-measures`.

(1) Since $\varphi_{*}\mu=\nu$, the map $J$ is a linear isometry by {prf:ref}`prop-lebesgue-spaces-and-maps`(1). For $g\in L^p(\nu)$ we have
$U_TJg=g\circ\varphi\circ T$ and $JU_Sg=g\circ S\circ\varphi$, and these functions are equal almost everywhere. A function $Jg$ is
measurable for $\varphi^{-1}(\mathcal{B})$ if $g$ is a measurable function on $Y$. Conversely let $f\in L^p(\mu)$ be measurable for this
$\sigma$-algebra. By the Doob–Dynkin lemma ({prf:ref}`thm-doob-dynkin-lemma`(2)) there is a measurable function $h\colon Y\to\mathbb{C}$
with $f=h\circ\varphi$. We have $\|h\|_p=\|f\|_p<\infty$, again by {prf:ref}`prop-lebesgue-spaces-and-maps`(1), and so $f=Jh$.

(2) We have $Jg\neq0$ and $U_TJg=JU_Sg=c\,Jg$.
:::

(sec-fi-isomorphisms)=
## Isomorphisms modulo null sets

:::{prf:definition} Isomorphism modulo null sets
:label: def-isomorphism-modulo-null-sets

Let $T\colon X\to X$ and $S\colon Y\to Y$ be measurable maps of the measure spaces $(X,\mathcal{A},\mu)$ and $(Y,\mathcal{B},\nu)$. An
*isomorphism modulo null sets* from $T$ to $S$ is a bijection $\varphi\colon X_0\to Y_0$ between conull sets $X_0\in\mathcal{A}$ and
$Y_0\in\mathcal{B}$ with $T(X_0)\subseteq X_0$ and $S(Y_0)\subseteq Y_0$ such that the following hold:

1. the maps $\varphi$ and $\varphi^{-1}$ are measurable;
1. $\mu(\varphi^{-1}(B))=\nu(B)$ for every $B\in\mathcal{B}$ with $B\subseteq Y_0$;
1. $\varphi(T(x))=S(\varphi(x))$ for every $x\in X_0$.

If there is one, then $T$ and $S$ are *isomorphic modulo null sets*. Two measure spaces are *isomorphic modulo null sets* if their identity
maps are.
:::

For example, a measure-preserving bijection $\varphi\colon X\to Y$ with a measurable inverse and with $\varphi\circ T=S\circ\varphi$ is an
isomorphism modulo null sets, with $X_0=X$ and $Y_0=Y$. The definition does not ask for a map between the whole spaces, because there may be
none: if $X$ is not empty, $\mu=0$, and $Y=\varnothing$, then $X_0=Y_0=\varnothing$ gives an isomorphism modulo null sets, although there is
no map from $X$ to $Y$.

:::{prf:proposition} Isomorphism is an equivalence relation
:label: prop-isomorphism-modulo-null-sets-is-an-equivalence-relation

Isomorphism modulo null sets is a reflexive, symmetric, and transitive relation between the measurable maps of measure spaces into
themselves.
:::

:::{prf:proof}
The identity map of $X$ is an isomorphism from $T$ to $T$. Let $\varphi\colon X_0\to Y_0$ be an isomorphism from $T$ to $S$. For $x\in X_0$
and $y=\varphi(x)$ we have $\varphi^{-1}(S(y))=\varphi^{-1}(\varphi(T(x)))=T(\varphi^{-1}(y))$, and for a measurable set $A\subseteq X_0$
the set $B=\varphi(A)$ is measurable and $\nu(B)=\mu(\varphi^{-1}(B))=\mu(A)$. So $\varphi^{-1}$ is an isomorphism from $S$ to $T$.

Let $\psi\colon Y_1\to Z_1$ be an isomorphism from $S$ to a map $R$ of a measure space $(Z,\varrho)$, and let $Y'=Y_0\cap Y_1$,
$X'=\varphi^{-1}(Y')$, and $Z'=\psi(Y')$. The set $Y'$ is conull with $S(Y')\subseteq Y'$. The set $X_0\setminus X'$ has the measure
$\nu(Y_0\setminus Y')=0$, and so $X'$ is conull. If $x\in X'$, then $T(x)\in X_0$ and $\varphi(T(x))=S(\varphi(x))\in Y'$, that is,
$T(x)\in X'$. For $\psi^{-1}$ in the place of $\varphi$ the same argument shows that $Z'$ is conull with $R(Z')\subseteq Z'$. The map
$\psi\circ\varphi\colon X'\to Z'$ is a bijection and measurable in both directions. It satisfies the conditions (2) and (3), because
$\varphi$ and $\psi$ do.
:::

:::{prf:proposition} Restriction to a conull set
:label: prop-restriction-to-a-conull-invariant-set

Let $X_0\in\mathcal{A}$ be a conull set with $T(X_0)\subseteq X_0$, and let $T_0\colon X_0\to X_0$ be the restriction of $T$. Then $T$, for
the measure $\mu$, and $T_0$, for the subspace measure $\mu_{X_0}$, are isomorphic modulo null sets. If $T$ preserves $\mu$, then $T_0$
preserves $\mu_{X_0}$.
:::

:::{prf:proof}
The map $T_0$ is measurable, since $T_0^{-1}(A)=X_0\cap T^{-1}(A)$ for $A\in\mathcal{A}$ with $A\subseteq X_0$, and the identity map of
$X_0$ is an isomorphism modulo null sets. If $T$ preserves $\mu$, then $\mu(X_0\cap T^{-1}(A))=\mu(T^{-1}(A))=\mu(A)$.
:::

:::{prf:theorem} Isomorphism by almost inverse maps
:label: thm-isomorphism-by-almost-inverse-maps

Let $X$ and $Y$ be nonempty, let $T\colon X\to X$ be nonsingular for $\mu$, and let $S\colon Y\to Y$ be measurable. The following are
equivalent:

- (a) $T$ and $S$ are isomorphic modulo null sets;
- (b) there are measure-preserving maps $\varphi\colon X\to Y$ and $\psi\colon Y\to X$ such that $\psi(\varphi(x))=x$ and
  $\varphi(T(x))=S(\varphi(x))$ for almost every $x\in X$, and $\varphi(\psi(y))=y$ for almost every $y\in Y$.

More precisely, if $\varphi$ and $\psi$ are as in (b), then there are conull sets $X_0\in\mathcal{A}$ and $Y_0\in\mathcal{B}$ such that
$\varphi$ restricts to an isomorphism modulo null sets from $T$ to $S$ that maps $X_0$ onto $Y_0$ and whose inverse is the restriction of
$\psi$.
:::

:::{prf:proof}
Let $\varphi_0\colon X_0\to Y_0$ be an isomorphism modulo null sets. We extend $\varphi_0$ and $\varphi_0^{-1}$ by constants to maps
$\varphi\colon X\to Y$ and $\psi\colon Y\to X$. By {prf:ref}`prop-factor-maps-defined-almost-everywhere`(2), applied to $\varphi_0$ and to
the isomorphism $\varphi_0^{-1}$, these are factor maps, and they are inverse to each other on $X_0$ and $Y_0$. So (b) holds.

Conversely let $\varphi$ and $\psi$ be as in (b). The map $S$ is nonsingular for $\nu$ by {prf:ref}`prop-images-of-invariant-measures`. By
{prf:ref}`lem-conull-sets-mapped-into-themselves` there is a conull set $X_1\in\mathcal{A}$ with $T(X_1)\subseteq X_1$ such that
$\psi(\varphi(x))=x$ and $\varphi(T(x))=S(\varphi(x))$ for every $x\in X_1$. Since $\psi$ is measure-preserving, we have $\psi(y)\in X_1$
for almost every $y\in Y$. So the lemma gives a conull set $Y_0\in\mathcal{B}$ with $S(Y_0)\subseteq Y_0$ such that $\varphi(\psi(y))=y$ and
$\psi(y)\in X_1$ for every $y\in Y_0$. Let $X_0=X_1\cap\varphi^{-1}(Y_0)$. This set is conull. If $x\in X_0$, then $T(x)\in X_1$ and
$\varphi(T(x))=S(\varphi(x))\in Y_0$, and so $T(x)\in X_0$. We have $\varphi(X_0)\subseteq Y_0$ by definition. If $y\in Y_0$, then
$\psi(y)\in X_1$ and $\varphi(\psi(y))=y\in Y_0$, and so $\psi(y)\in X_0$. Hence $\varphi$ and $\psi$ restrict to mutually inverse
bijections between $X_0$ and $Y_0$. These are measurable, and $\mu(X_0\cap\varphi^{-1}(B))=\mu(\varphi^{-1}(B))=\nu(B)$ for every measurable
set $B\subseteq Y_0$.
:::

So a factor map $\varphi$ gives an isomorphism if and only if it has an inverse up to null sets. In (b) the map $\psi$ is then a factor map
from $S$ to $T$, by {prf:ref}`prop-factor-maps-defined-almost-everywhere`(2) for $\varphi_0^{-1}$ and since $\psi$ is equal almost
everywhere to the extension of $\varphi_0^{-1}$.

The hypothesis that $T$ is nonsingular cannot be omitted in the theorem. Let $X=Y=\{0,1\}$ with $\mu=\nu=\delta_0$, let $T(0)=T(1)=1$,
$S(0)=1$, and $S(1)=0$, and let $\varphi$ and $\psi$ be the identity map. Then (b) holds. But a conull set that $T$ or $S$ maps into itself
contains both points, and no bijection of $\{0,1\}$ takes $T$, which is constant, to $S$.

If two nonsingular maps $T$ and $T'$ of $X$ are equal almost everywhere, then (b) holds for the identity map of $X$, and so $T$ and $T'$ are
isomorphic modulo null sets.

:::{prf:proposition} Ergodicity under isomorphism
:label: prop-ergodicity-under-isomorphism

Let $T\colon X\to X$ and $S\colon Y\to Y$ be isomorphic modulo null sets. Then $T$ is ergodic for $\mu$ if and only if $S$ is ergodic for
$\nu$.
:::

:::{prf:proof}
Let $\varphi_0\colon X_0\to Y_0$ be an isomorphism. We have $\mu(X)=\mu(X_0)=\nu(Y_0)=\nu(Y)$. If $X$ or $Y$ is empty, then both measures
are zero, and every measurable map is ergodic for the zero measure. Otherwise, since $\varphi_0^{-1}$ is an isomorphism as well
({prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`), the extensions of $\varphi_0$ and $\varphi_0^{-1}$ by constants
are factor maps from $T$ to $S$ and from $S$ to $T$ ({prf:ref}`prop-factor-maps-defined-almost-everywhere`(2)), and the claim follows from
{prf:ref}`prop-factors-of-ergodic-maps`(1).
:::

The same proof shows that $T$ is quasi-ergodic for $\mu$ if and only if $S$ is quasi-ergodic for $\nu$. In the same way it follows from
{prf:ref}`prop-images-of-invariant-measures` that $T$ preserves $\mu$ if and only if $S$ preserves $\nu$, and that $T$ is nonsingular for
$\mu$ if and only if $S$ is for $\nu$. If $T$ is conservative for $\mu$, then $S$ is conservative for $\nu$: if $B\in\mathcal{B}$ and
$\nu(B)>0$, then $\varphi_0^{-1}(B\cap Y_0)$ has positive measure, it contains a point $x$ that returns to it, and $\varphi_0(x)$ is a point
of $B$ that returns to $B$.

:::{prf:theorem} The Koopman operators of isomorphic maps
:label: thm-koopman-operators-of-isomorphic-maps

Let $T$ preserve $\mu$, let $S$ preserve $\nu$, let $\varphi_0\colon X_0\to Y_0$ be an isomorphism modulo null sets from $T$ to $S$, and let
$1\leq p\leq\infty$. For $g\in L^p(\nu)$ let $Vg$ be the function on $X$ that is equal to $g\circ\varphi_0$ on $X_0$ and to $0$ on
$X\setminus X_0$. Then $V$ is a linear isometry of $L^p(\nu)$ onto $L^p(\mu)$ with $U_TV=VU_S$. In particular

1. the maps $T$ and $S$ have the same eigenvalues on $L^p(\mu)$ and $L^p(\nu)$, and the eigenspaces of an eigenvalue have the same
   dimension;
1. for $p=2$ the operator $V$ is unitary, and so the Koopman operators $U_T=VU_SV^{-1}$ and $U_S$ are unitarily equivalent.
:::

:::{prf:proof}
If $X$ or $Y$ is empty, then both measures are zero, because $\mu(X)=\mu(X_0)=\nu(Y_0)=\nu(Y)$, and both Lebesgue spaces are zero. Otherwise
let $\varphi$ and $\psi$ be extensions of $\varphi_0$ and $\varphi_0^{-1}$ by constants, which are factor maps
({prf:ref}`prop-factor-maps-defined-almost-everywhere`(2)). We have $Vg=g\circ\varphi$ almost everywhere, and so $V$ is a linear isometry
with $U_TV=VU_S$ by {prf:ref}`thm-koopman-operators-of-factors`(1). For $f\in L^p(\mu)$ the function $f\circ\psi$ is in $L^p(\nu)$ by the
same theorem for $\psi$, and $V(f\circ\psi)=f\circ\psi\circ\varphi=f$ almost everywhere. So $V$ is surjective. Since $U_T=VU_SV^{-1}$, the
map $V$ takes the solutions $g$ of $U_Sg=cg$ to the solutions $f$ of $U_Tf=cf$, for every $c\in\mathbb{C}$. A linear isometry of a Hilbert
space onto another one is a unitary operator by definition.
:::

The operator $V$ is also multiplicative: if $g$, $h$, and $gh$ are in $L^p(\nu)$, then $V(gh)=(Vg)(Vh)$. Unitary equivalence alone does not
imply that two maps are isomorphic ({prf:ref}`ex-isomorphic-and-nonisomorphic-maps`(2)), not even for ergodic maps: the entropy is an
invariant that is not determined by the operator ({prf:ref}`cor-nonisomorphic-bernoulli-shifts`). It does for ergodic maps of standard Borel
spaces with probability measures if the eigenfunctions span a dense subspace of $L^2$; compare {prf:ref}`rem-halmos-von-neumann`.

(sec-fi-standard-borel-spaces)=
## Standard Borel spaces

The points of a standard Borel space are separated by a sequence of measurable sets. For this reason a factor map between nonsingular maps
of such spaces is an isomorphism as soon as every measurable set comes from the factor, up to a null set.

:::{prf:theorem} Factor maps that are isomorphisms
:label: thm-factor-maps-that-are-isomorphisms

Let $X$ and $Y$ be standard Borel spaces, let $T\colon X\to X$ be nonsingular for the measure $\mu$ on $X$, and let $\varphi\colon X\to Y$
be a factor map from $T$ to $S$. The following are equivalent:

- (a) there are conull sets $X_0\in\mathcal{A}$ and $Y_0\in\mathcal{B}$ such that $\varphi$ restricts to an isomorphism modulo null sets
  $X_0\to Y_0$ from $T$ to $S$;
- (b) there is a conull set $X_1\in\mathcal{A}$ on which $\varphi$ is injective;
- (c) for every $A\in\mathcal{A}$ there is $B\in\mathcal{B}$ with $\varphi^{-1}(B)=A$ almost everywhere.
:::

:::{prf:proof}
Let (a) hold, and let $A\in\mathcal{A}$. The set $B=\varphi(A\cap X_0)$ is measurable, because the inverse of the bijection $X_0\to Y_0$ is
measurable. We have $X_0\cap\varphi^{-1}(B)=A\cap X_0$, and so $\varphi^{-1}(B)=A$ almost everywhere.

Let (c) hold. By {prf:ref}`prop-countably-generated`(3) and (1) there is a sequence $A_1,A_2,\dots$ in $\mathcal{A}$ that separates the
points of $X$. For every $n$ let $B_n\in\mathcal{B}$ with $\varphi^{-1}(B_n)=A_n$ almost everywhere. There is a null set $N$ that contains
all the sets $\varphi^{-1}(B_n)\mathbin{\triangle}A_n$. If $x$ and $x'$ are points of $X_1=X\setminus N$ with $\varphi(x)=\varphi(x')$, then
for every $n$ we have $x\in A_n$ if and only if $\varphi(x)\in B_n$, and the same for $x'$. So $x$ and $x'$ lie in the same sets $A_n$, and
$x=x'$.

Let (b) hold. By {prf:ref}`lem-conull-sets-mapped-into-themselves` there is a conull set $X_0\subseteq X_1$ in $\mathcal{A}$ with
$T(X_0)\subseteq X_0$ and $\varphi(T(x))=S(\varphi(x))$ for every $x\in X_0$. By the Lusin–Souslin theorem ({prf:ref}`thm-lusin-souslin`)
the set $Y_0=\varphi(X_0)$ is in $\mathcal{B}$, and $\varphi$ restricts to a Borel isomorphism from $X_0$ to $Y_0$. The preimage of
$Y\setminus Y_0$ is contained in $X\setminus X_0$, and so $\nu(Y\setminus Y_0)=0$. For $x\in X_0$ we have
$S(\varphi(x))=\varphi(T(x))\in Y_0$, that is, $S(Y_0)\subseteq Y_0$. For $B\in\mathcal{B}$ with $B\subseteq Y_0$ we have
$\mu(X_0\cap\varphi^{-1}(B))=\mu(\varphi^{-1}(B))=\nu(B)$. So (a) holds.
:::

A map $T$ of a standard Borel space that preserves $\mu$ is a factor map from $T$ to itself. For $\varphi=T$ the theorem says that $T$
restricts to a bijection with a measurable inverse between two conull sets if and only if every set in $\mathcal{A}$ is equal almost
everywhere to a set $T^{-1}(B)$ with $B\in\mathcal{A}$. For spaces that are not standard (c) does not imply (a); see
{prf:ref}`ex-isomorphic-and-nonisomorphic-maps`(3).

:::{prf:proposition} Isomorphisms given by Borel isomorphisms
:label: prop-isomorphisms-given-by-borel-isomorphisms

Let $X$ and $Y$ be standard Borel spaces, let $\mu$ be an s-finite and atomless measure on $X$ with $\mu(X)>0$, and let $T$ be nonsingular
for $\mu$. Then $T$ and $S$ are isomorphic modulo null sets if and only if there is a Borel isomorphism $\theta\colon X\to Y$ with
$\theta_{*}\mu=\nu$ and $\theta(T(x))=S(\theta(x))$ for almost every $x\in X$. More precisely, every isomorphism modulo null sets
$\varphi\colon X_0\to Y_0$ from $T$ to $S$ is equal almost everywhere to such a map $\theta$.
:::

:::{prf:proof}
A map $\theta$ as in the statement is an injective factor map, and {prf:ref}`thm-factor-maps-that-are-isomorphisms` shows that $T$ and $S$
are isomorphic modulo null sets.

Conversely let $\varphi\colon X_0\to Y_0$ be an isomorphism modulo null sets. The points of $X$ are null sets by
{prf:ref}`prop-atoms-of-measures`(3), and $\mu(X_0)=\mu(X)>0$. So $X_0$ is uncountable. As a measurable subset of $X$ it is a standard Borel
space ({prf:ref}`cor-borel-subspace-standard`), and by {prf:ref}`thm-isomorphism-theorem` it is Borel isomorphic to
$2^{\mathbb{N}}\times2^{\mathbb{N}}$. The images in $X_0$ of the sets $\{z\}\times2^{\mathbb{N}}$ with $z\in2^{\mathbb{N}}$ are uncountably
many disjoint measurable sets, and only countably many of them have positive measure ({prf:ref}`lem-disjoint-positive-sets`(2)). So there is
an uncountable measurable set $C\subseteq X_0$ with $\mu(C)=0$. The null sets $C'=(X\setminus X_0)\cup C$ and
$D'=(Y\setminus Y_0)\cup\varphi(C)$ are uncountable measurable subsets of $X$ and $Y$, and so there is a Borel isomorphism
$\chi\colon C'\to D'$. Let $\theta$ be equal to $\varphi$ on $X_0\setminus C$ and to $\chi$ on $C'$. This is a Borel isomorphism from $X$ to
$Y$ ({prf:ref}`prop-measurable-in-pieces`(1)). For $B\in\mathcal{B}$ we have

$$
\mu(\theta^{-1}(B))=\mu\big(\varphi^{-1}(B\cap(Y_0\setminus\varphi(C)))\big)=\nu(B\setminus D')=\nu(B).
$$

If neither $x$ nor $T(x)$ is in $C'$, then $\theta(T(x))=\varphi(T(x))=S(\varphi(x))=S(\theta(x))$. This holds for almost every $x$, since
$T$ is nonsingular. Outside the null set $C'$ the map $\theta$ is equal to $\varphi$.
:::

The proposition fails for measures with atoms: let $X=\{0,1\}$ with $\mu(\{0\})=1$ and $\mu(\{1\})=0$, and let $Y=\{0\}$ with $\nu(Y)=1$.
The two identity maps are isomorphic modulo null sets, but there is no bijection from $X$ to $Y$. It also fails for atomless measures that
are not s-finite: let $\mu(A)$ be $0$ or $\infty$ for a Borel set $A$ of real numbers as $A\cap[0,1]$ is countable or not. The identity maps
of $[0,1]\cup[2,3]$ and of $[0,1]$ with this measure are isomorphic modulo null sets. But the first space has uncountable null sets and the
second one has none.

For atomless probability measures, isomorphism modulo null sets is the conjugacy of actions in {prf:ref}`def-pmp-actions`. Let $\mu$ be an
atomless probability measure on a standard Borel space $X$. The group $\mathrm{Aut}(X,\mu)$ consists of the Borel isomorphisms of $X$ onto
itself that preserve $\mu$, where maps that are equal almost everywhere are identified. Each of them gives an action of the group
$\mathbb{Z}$, and the actions of two elements $T$ and $S$ are conjugate if $S=\theta T\theta^{-1}$ in this group, that is, almost
everywhere, for some $\theta\in\mathrm{Aut}(X,\mu)$. By the proposition this holds if and only if $T$ and $S$ are isomorphic modulo null
sets.

:::{prf:theorem} Atomless probability measures on standard Borel spaces
:label: thm-atomless-measures-on-standard-borel-spaces

Let $X$ be a standard Borel space, and let $\mu$ be an atomless measure on $X$ with $\mu(X)=1$. Then $(X,\mu)$ is isomorphic modulo null
sets to the interval $[0,1]$ with Lebesgue measure. In particular any two atomless probability measures on standard Borel spaces give
isomorphic measure spaces.
:::

:::{prf:proof}
By {prf:ref}`cor-standard-borel-real` there is an injective Borel map $\iota\colon X\to\mathbb{R}$. Let $\mu'=\iota_{*}\mu$. The points of
$\mathbb{R}$ are null sets of $\mu'$, because the points of $X$ are null sets of $\mu$ ({prf:ref}`prop-atoms-of-measures`(3)). So the
function $F(t)=\mu'((-\infty,t])$ is nondecreasing and continuous, with the limits $0$ and $1$ at $-\infty$ and $\infty$. For $0<s<1$ the
set $\{F\leq s\}$ is a closed half-line $(-\infty,t]$ with $F(t)=s$, and so $\mu'(\{F\leq s\})=s$. Hence the image of $\mu'$ under
$F\colon\mathbb{R}\to[0,1]$ is Lebesgue measure $\lambda$, by {prf:ref}`thm-uniqueness-of-measures`.

The function $F$ takes the same value at two different points only on an interval $F^{-1}(\{s\})$ with more than one point. Such an interval
is a null set of $\mu'$, because it is mapped into the null set $\{s\}$ of $\lambda$, and there are only countably many of them, because
they are disjoint and each of them contains a rational number. Let $N$ be their union. The map $\varphi=F\circ\iota$ from $X$ to $[0,1]$ is
measure-preserving, and it is injective on the conull set $X\setminus\iota^{-1}(N)$. It is a factor map between the identity maps of $X$ and
$[0,1]$. So {prf:ref}`thm-factor-maps-that-are-isomorphisms` gives an isomorphism modulo null sets. The last claim follows from
{prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`.
:::

By {prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`, applied to the identity maps, there is even a Borel isomorphism of $X$ onto
$[0,1]$ that takes $\mu$ to Lebesgue measure. This is the sense in which one speaks of *the* standard atomless probability space.

(sec-fi-sigma-algebras)=
## Factors and sigma-algebras

Let $\varphi$ be a factor map from $T$ to $S$. The $\sigma$-algebra $\mathcal{C}=\varphi^{-1}(\mathcal{B})$ consists of the sets that can be
described in terms of the factor. For $B\in\mathcal{B}$ we have $T^{-1}(\varphi^{-1}(B))=\varphi^{-1}(S^{-1}(B))$ almost everywhere, and so
$\mathcal{C}$ is invariant: the preimage under $T$ of a set in $\mathcal{C}$ is equal almost everywhere to a set in $\mathcal{C}$. The
following theorem is a converse.

:::{prf:theorem} Factors given by sigma-algebras
:label: thm-factors-given-by-sigma-algebras

Let $(X,\mathcal{A})$ be a countably generated measurable space, for example a standard Borel space, let $\mu$ be a $\sigma$-finite measure
on $X$, and let $T\colon X\to X$ be nonsingular for $\mu$. Let $\mathcal{C}\subseteq\mathcal{A}$ be a $\sigma$-algebra on $X$ such that for
every $C\in\mathcal{C}$ the set $T^{-1}(C)$ is equal almost everywhere to a set in $\mathcal{C}$. Then there are a standard Borel space $Y$,
a measurable map $S\colon Y\to Y$, and a measurable map $\varphi\colon X\to Y$ with the following properties:

1. $\varphi(T(x))=S(\varphi(x))$ for every $x\in X$; in particular $\varphi$ is a factor map from $T$, for the measure $\mu$, to $S$, for
   the measure $\varphi_{*}\mu$;
1. for every measurable set $B\subseteq Y$ the set $\varphi^{-1}(B)$ is equal almost everywhere to a set in $\mathcal{C}$, and every set in
   $\mathcal{C}$ is equal almost everywhere to a set $\varphi^{-1}(B)$ with a measurable set $B\subseteq Y$.
:::

:::{prf:proof}
The statement involves $\mu$ only through its null sets. By {prf:ref}`prop-strictly-positive-integrable-function` there is a finite measure
with the same null sets, and $T$ is nonsingular for it ({prf:ref}`prop-nonsingular-maps`(4)). So we may assume that $\mu$ is finite. By
{prf:ref}`prop-separable-measure-criterion`(1) the space $\mathcal{A}$ with the pseudometric $d_\mu(A,B)=\mu(A\mathbin{\triangle}B)$ is
separable. Hence so is its subset $\mathcal{C}$, and there is a sequence $C_1,C_2,\dots$ that is dense in $\mathcal{C}$.

Let $I=\{1,2,\dots\}\times\mathbb{N}$, let $Y=\{0,1\}^I$ with the product $\sigma$-algebra, and let $S\colon Y\to Y$ be the map with
$S(y)(n,k)=y(n,k+1)$. The space $Y$ is a standard Borel space, as a countable product of finite discrete spaces, and $S$ is measurable. We
define $\varphi\colon X\to Y$ by $\varphi(x)(n,k)=1$ if $T^k(x)\in C_n$, and $\varphi(x)(n,k)=0$ otherwise. This map is measurable, and
$\varphi(T(x))(n,k)=\varphi(x)(n,k+1)=S(\varphi(x))(n,k)$. So (1) holds.

The $\sigma$-algebra of $Y$ is generated by the sets $\{y:y(n,k)=1\}$, and so the $\sigma$-algebra of the sets $\varphi^{-1}(B)$ is
generated by the sets $T^{-k}(C_n)$. By {prf:ref}`prop-nonsingular-maps`(2) and induction on $k$ the set $T^{-k}(C)$ is equal almost
everywhere to a set in $\mathcal{C}$ for every $C\in\mathcal{C}$. The sets in $\mathcal{A}$ that are equal almost everywhere to a set in
$\mathcal{C}$ form a $\sigma$-algebra ({prf:ref}`prop-negligible-sets`(4)). It contains the sets $T^{-k}(C_n)$, and therefore all sets
$\varphi^{-1}(B)$.

Conversely let $C\in\mathcal{C}$. For every $j\geq1$ there is an index $n_j$ with $\mu(C\mathbin{\triangle}C_{n_j})<2^{-j}$. By the
Borel–Cantelli lemma ({prf:ref}`lem-finite-membership`) almost every $x\in X$ lies in only finitely many of the sets
$C\mathbin{\triangle}C_{n_j}$. So $C$ is equal almost everywhere to the set of the points that lie in infinitely many of the sets $C_{n_j}$.
This set is $\varphi^{-1}(B)$, where $B$ is the set of the points $y\in Y$ with $y(n_j,0)=1$ for infinitely many $j$.
:::

:::{prf:theorem} Comparison of factors
:label: thm-comparison-of-factors

Let $T\colon X\to X$ be nonsingular for $\mu$, and for $i=1,2$ let $\varphi_i\colon X\to Y_i$ be a factor map from $T$ to a measurable map
$S_i\colon Y_i\to Y_i$ of a measure space $(Y_i,\mathcal{B}_i,\nu_i)$. Let $Y_2$ be a nonempty standard Borel space.

1. There is a measurable map $\theta\colon Y_1\to Y_2$ with $\theta\circ\varphi_1=\varphi_2$ almost everywhere if and only if for every
   $B\in\mathcal{B}_2$ there is $B'\in\mathcal{B}_1$ with $\varphi_1^{-1}(B')=\varphi_2^{-1}(B)$ almost everywhere.
1. A map $\theta$ as in (1) is a factor map from $S_1$ to $S_2$, and any two such maps are equal almost everywhere for $\nu_1$.
1. Let $Y_1$ be a standard Borel space as well, and suppose that every set $\varphi_1^{-1}(B')$ with $B'\in\mathcal{B}_1$ is equal almost
   everywhere to a set $\varphi_2^{-1}(B)$ with $B\in\mathcal{B}_2$, and conversely. Then $S_1$ and $S_2$ are isomorphic modulo null sets.
:::

:::{prf:proof}
(1) If $\theta$ exists, let $B'=\theta^{-1}(B)$. Then $\varphi_1^{-1}(B')=(\theta\circ\varphi_1)^{-1}(B)=\varphi_2^{-1}(B)$ almost
everywhere.

Conversely suppose that there is such a set $B'$ for every $B$. By {prf:ref}`cor-standard-borel-real` there is a Borel isomorphism $\iota$
of $Y_2$ onto a Borel subset $E$ of $\mathbb{R}$. Let $g=\iota\circ\varphi_2$. For every rational number $r$ there is a set
$D_r\in\mathcal{B}_1$ with $\varphi_1^{-1}(D_r)=\{g<r\}$ almost everywhere. Let $h\colon Y_1\to[-\infty,\infty]$ be the function
$h(y)=\inf\{r\in\mathbb{Q}:y\in D_r\}$, with $\inf\varnothing=\infty$. It is measurable, since $\{h<c\}=\bigcup_{r<c}D_r$. For almost every
$x\in X$ we have $\varphi_1(x)\in D_r$ if and only if $g(x)<r$, for all rational numbers $r$ at once, and so $h(\varphi_1(x))=g(x)$. We fix
a point $y_0\in Y_2$ and let $\theta(y)=\iota^{-1}(h(y))$ if $h(y)\in E$, and $\theta(y)=y_0$ otherwise. This is a measurable map, and
$\theta(\varphi_1(x))=\iota^{-1}(g(x))=\varphi_2(x)$ for almost every $x$.

(2) For $B\in\mathcal{B}_2$ we have $\nu_1(\theta^{-1}(B))=\mu(\varphi_1^{-1}(\theta^{-1}(B)))=\mu(\varphi_2^{-1}(B))=\nu_2(B)$. Almost
everywhere on $X$ we have

$$
\theta\circ S_1\circ\varphi_1=\theta\circ\varphi_1\circ T=\varphi_2\circ T=S_2\circ\varphi_2=S_2\circ\theta\circ\varphi_1 ,
$$

where the second equation uses that $T$ is nonsingular. Let $B_1,B_2,\dots$ be a sequence in $\mathcal{B}_2$ that separates the points of
$Y_2$. If $u$ and $v$ are measurable maps from $Y_1$ to $Y_2$, then the set of the points $y$ with $u(y)\neq v(y)$ is the union of the sets
$u^{-1}(B_n)\mathbin{\triangle}v^{-1}(B_n)$, and so it is measurable. If $u\circ\varphi_1=v\circ\varphi_1$ almost everywhere, then the
preimage of this set under $\varphi_1$ is a null set, and hence $u=v$ almost everywhere for $\nu_1$. For $u=\theta\circ S_1$ and
$v=S_2\circ\theta$ this says that $\theta$ is a factor map, and for two maps as in (1) it is the uniqueness.

(3) If $Y_1$ is empty, then so is $X$, both measures are zero, and the empty map is an isomorphism modulo null sets. Otherwise (1) gives
measurable maps $\theta\colon Y_1\to Y_2$ and $\theta'\colon Y_2\to Y_1$ with $\theta\circ\varphi_1=\varphi_2$ and
$\theta'\circ\varphi_2=\varphi_1$ almost everywhere. They are factor maps by (2). We have
$\theta'\circ\theta\circ\varphi_1=\theta'\circ\varphi_2=\varphi_1$ almost everywhere, and by the uniqueness in (2), for the pair
$\varphi_1,\varphi_1$, we have $\theta'(\theta(y))=y$ for almost every $y\in Y_1$. In the same way $\theta(\theta'(y))=y$ for almost every
$y\in Y_2$. The map $S_1$ is nonsingular by {prf:ref}`prop-images-of-invariant-measures`. So the claim follows from
{prf:ref}`thm-isomorphism-by-almost-inverse-maps`.
:::

Let $T$ preserve a probability measure on a standard Borel space. By the two theorems the factors of $T$ on standard Borel spaces correspond
to the invariant $\sigma$-algebras $\mathcal{C}\subseteq\mathcal{A}$: every $\mathcal{C}$ comes from a factor, two factors with the same
$\sigma$-algebra up to null sets are isomorphic modulo null sets, and if $\mathcal{C}_1\subseteq\mathcal{C}_2$, then a factor that belongs
to $\mathcal{C}_1$ is a factor of every one that belongs to $\mathcal{C}_2$.

(sec-fi-examples)=
## Examples

:::{prf:example} Isomorphic and nonisomorphic maps
:label: ex-isomorphic-and-nonisomorphic-maps

1. On a set with two points and the uniform measure the identity map and the exchange of the two points both preserve the measure, but they
   are not isomorphic modulo null sets.
1. Let $X$ be a set with two points of the measure $\frac12$, and let $Y$ be a set with two points of the measures $\frac13$ and $\frac23$.
   The Koopman operators of the identity maps of $X$ and $Y$ on $L^2$ are unitarily equivalent, but the identity maps are not isomorphic
   modulo null sets.
1. Let $X=\{0,1\}$ with the $\sigma$-algebra $\{\varnothing,X\}$ and $\mu(X)=1$, and let $Y=\{0\}$ with $\nu(Y)=1$. The constant map
   $\varphi\colon X\to Y$ is a factor map between the identity maps, and every measurable subset of $X$ is the preimage of a measurable
   subset of $Y$. But the identity maps are not isomorphic modulo null sets.
1. Let $\lambda$ be the Haar measure on $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with $\lambda(\mathbb{T})=1$, and for $\alpha\in\mathbb{T}$ let
   $R_\alpha(u)=u+\alpha$. For every integer $n\neq0$ the map $E_n(u)=nu$ is a factor map from $R_\alpha$ to $R_{n\alpha}$, and it is a
   factor map from $E_m$ to $E_m$ for every integer $m\neq0$.
1. Let $\alpha$ be the class of an irrational number, and let $\beta\in\mathbb{T}$. Then $R_\alpha$ and $R_\beta$ are isomorphic modulo null
   sets if and only if $\beta=\alpha$ or $\beta=-\alpha$.
:::

:::{prf:proof}
(1) The exchange is ergodic, and the identity is not ({prf:ref}`ex-ergodic-maps`(2)). So the claim follows from
{prf:ref}`prop-ergodicity-under-isomorphism`.

(2) The two spaces $L^2(\mu)$ and $L^2(\nu)$ are Hilbert spaces of dimension $2$, and both Koopman operators are the identity. An
isomorphism would be a bijection $\varphi\colon X\to Y$, since only the empty set is a null set, and it would take a point of measure
$\frac12$ to a point of measure $\frac12$.

(3) The only conull subset of $X$ is $X$, and there is no bijection from $X$ to $Y$.

(4) The map $E_n$ preserves $\lambda$ by {prf:ref}`ex-measure-preserving-maps`(2), and we have $n(u+\alpha)=nu+n\alpha$ and $n(mu)=m(nu)$.

(5) The map $E_{-1}(u)=-u$ is bijective and equal to its inverse, and by (4) it is an isomorphism from $R_\alpha$ to $R_{-\alpha}$.
Conversely let $R_\alpha$ and $R_\beta$ be isomorphic modulo null sets. By {prf:ref}`ex-eigenvalues-on-the-circle`(1) the map $R_\alpha$ is
ergodic, and so is $R_\beta$. So $\beta$ has infinite order by {prf:ref}`ex-ergodic-maps`(4), that is, it is the class of an irrational
number ({prf:ref}`prop-circle-torsion`(1)). For $\gamma\in\mathbb{T}$ let $e(\gamma)=e^{2\pi ic}$, where $c$ is a representative of
$\gamma$. By {prf:ref}`ex-eigenvalues-on-the-circle`(1) the eigenvalues of $R_\alpha$ on $L^2(\lambda)$ are the powers $e(\alpha)^n$ with
$n\in\mathbb{Z}$, which are pairwise different, and those of $R_\beta$ are the powers of $e(\beta)$. By
{prf:ref}`thm-koopman-operators-of-isomorphic-maps`(1) the two sets are equal. So there are integers $m$ and $n$ with $e(\beta)=e(\alpha)^m$
and $e(\alpha)=e(\beta)^n=e(\alpha)^{mn}$. Hence $mn=1$, so that $m=\pm1$ and $\beta=\pm\alpha$.
:::

% history

Von Neumann's paper of 1932 on the operator method in classical mechanics considers flows on complete and separable metric spaces with a
measure, and admits exceptional null sets: the map for the time $t$ is a measure-preserving bijection between two conull sets, and the group
law holds up to a null set that depends on the times (pp. 588–589 of {cite}`vonNeumann1932Operatorenmethode`). Two flows are called
isomorphic there if a measure-preserving bijection between conull sets carries one to the other up to null sets, and the properties that
isomorphic flows share are called invariant under isomorphism (pp. 589–590 of {cite}`vonNeumann1932Operatorenmethode`). Isomorphic flows
have unitarily equivalent groups of operators, and the paper formulates the converse as a conjecture (pp. 593–594 of
{cite}`vonNeumann1932Operatorenmethode`). It proves that for ergodic flows on a space of measure one whose operators have a pure point
spectrum the eigenvalues determine the flow up to isomorphism (Satz 5, p. 629 of {cite}`vonNeumann1932Operatorenmethode`).

In 1942 Halmos and von Neumann separated the isomorphisms of measure spaces that are given by maps of points from those that are given by
maps of measurable sets, and characterised the spaces of measure one that are isomorphic to the unit interval in each of the two senses
(Theorem 1, p. 335, and Theorem 2, p. 339 of {cite}`HalmosVonNeumann1942`). The second theorem applies to complete and separable metric
spaces with an atomless measure that is positive on the nonempty open sets (pp. 338–339 of {cite}`HalmosVonNeumann1942`). The paper also
states the theorem on the point spectrum for single ergodic transformations (p. 346 of {cite}`HalmosVonNeumann1942`). Kakutani's paper of
1943 on induced transformations defines isomorphism for invertible measure-preserving transformations of $\sigma$-finite measure spaces,
which need be defined only almost everywhere (pp. 635–636 of {cite}`Kakutani1943`). Halmos's lectures of 1956 distinguish three relations
between two invertible measure-preserving transformations: they can be similar by a map of points, conjugate by an automorphism of the
measure algebra, or equivalent by a unitary operator. Each relation implies the next, and neither of the two converses holds in general (p.
44 of {cite}`Halmos1956`).

A paper of Rokhlin of 1961 defines endomorphisms of a measure space, their isomorphism modulo null sets (p. 500 of {cite}`Rokhlin1961`), and
the factor endomorphism that belongs to an invariant measurable partition of a Lebesgue space (p. 518 of {cite}`Rokhlin1961`). In such a
space the measurable partitions correspond to the $\sigma$-algebras of measurable sets up to null sets (p. 502 of {cite}`Rokhlin1961`). In
this form the correspondence of {prf:ref}`thm-factors-given-by-sigma-algebras` and {prf:ref}`thm-comparison-of-factors` is explained in the
book of Walters, for maps of Lebesgue spaces that preserve the measure (pp. 61–62 of {cite}`Walters1982`). The proofs given here use
sequences of zeros and ones in the place of partitions.

{prf:ref}`def-isomorphism-modulo-null-sets` is the one of Walters (Definition 2.4, p. 58 of {cite}`Walters1982`), who states it for
probability spaces. The same book deduces from a theorem on measure algebras that two measure-preserving maps of standard Borel spaces with
probability measures are isomorphic modulo null sets if they induce isomorphic maps of the measure algebras (Theorem 2.6, p. 60 of
{cite}`Walters1982`). {prf:ref}`thm-atomless-measures-on-standard-borel-spaces` is stated there with a reference for the proof (Theorem 2.1,
pp. 53–54 of {cite}`Walters1982`). Eisner, Farkas, Haase, and Nagel define isomorphisms as factor maps with an essential inverse (Definition
12.1, p. 226 of {cite}`EisnerFarkasHaaseNagel2015`); the equivalence with the first definition, which is
{prf:ref}`thm-isomorphism-by-almost-inverse-maps` for maps that preserve probability measures, is an exercise there (Exercise 2 of Chapter
12, p. 245 of {cite}`EisnerFarkasHaaseNagel2015`). They use the word factor for maps between the $L^1$-spaces, which need not come from a
map of points (p. 233 of {cite}`EisnerFarkasHaaseNagel2015`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. Factor maps are in `TauCeti/Dynamics/Ergodic/Factor.lean`, and those
of products with kernels in `Factor/KernelProduct.lean`, in the same directory. Isomorphisms modulo null sets are in
`IsomorphicModNull.lean`. There an isomorphism consists of two measure-preserving maps between the whole spaces and of two conull sets
between which they are mutually inverse bijections. For nonempty spaces this is {prf:ref}`def-isomorphism-modulo-null-sets`. In the
directory `TauCeti/MeasureTheory`, the file `Measure/QuasiMeasurePreserving.lean` has {prf:ref}`lem-conull-sets-mapped-into-themselves`, and
`Measure/Subtype.lean` has the extension of a measure-preserving map from a conull set to the whole space. The isomorphisms of measure
spaces, without a map $T$, are in the files `Mod0MeasureIso.lean` and `AtomlessStandardBorel.lean` beside them, which are adapted from an
implementation by Cameron Freer. All these files are by the Tau Ceti contributors; `Factor.lean` and `IsomorphicModNull.lean` name Claude as
their author. The composition with a measure-preserving map as a linear isometry between spaces $L^p$ is in
`Mathlib/MeasureTheory/Function/LpSpace/Basic.lean` (by Rémy Degenne and Sébastien Gouëzel). That this isometry is bijective if the map has
an inverse up to null sets is in `Function/Lp/CompMeasurePreserving/Equiv.lean`, again in the directory `TauCeti/MeasureTheory` (by the Tau
Ceti contributors). The equations between the Koopman operators in {prf:ref}`thm-koopman-operators-of-factors` and
{prf:ref}`thm-koopman-operators-of-isomorphic-maps` are not among the linked results. {prf:ref}`thm-factor-maps-that-are-isomorphisms`,
{prf:ref}`prop-isomorphisms-given-by-borel-isomorphisms`, and the theorems on $\sigma$-algebras have no links here.
