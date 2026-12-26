(sec-measurable-groups)=
# Invariant measures on measurable groups

A measurable group is a group with a $\sigma$-algebra for which the multiplication and the inversion are measurable. Examples are the
topological groups with a countable base and their Borel sets. Many theorems on Haar measure do not need a topology. They hold for every
$\sigma$-finite measure on a measurable group that is invariant under left translations, and they follow from {prf:ref}`thm-tonelli`.

This page contains, as its main results, the uniqueness of invariant measures up to a factor
({prf:ref}`thm-uniqueness-on-measurable-groups`) and the modular function, which measures how far a left invariant measure is from
being right invariant ({prf:ref}`thm-modular-function-of-measurable-group`).

It also contains the definition of a measurable group and its first properties ({prf:ref}`def-measurable-group` and
{prf:ref}`prop-rules-for-measurable-groups`); the rules for integrals with respect to invariant measures
({prf:ref}`prop-integrals-for-invariant-measures-on-groups`); the maps that preserve a product of invariant measures
({prf:ref}`prop-shear-maps-on-products-of-groups`); the null sets of invariant measures
({prf:ref}`prop-null-sets-of-invariant-measures`); and an example which shows that the uniqueness fails without an assumption of
finiteness ({prf:ref}`ex-invariant-measures-not-unique`). Haar measures on locally compact groups are treated on
[](#sec-haar-measure).

**Conventions.** On this page $G$ is a group with the neutral element $e$ and with a $\sigma$-algebra $\mathcal{G}$. For
$A\subseteq G$ and $x\in G$ let $xA=\{xa:a\in A\}$, $Ax=\{ax:a\in A\}$, and $A^{-1}=\{a^{-1}:a\in A\}$. The product $G\times G$ carries
the product $\sigma$-algebra $\mathcal{G}\otimes\mathcal{G}$. The letter $E$ denotes a Banach space over $\mathbb{R}$ or $\mathbb{C}$. A
measure is s-finite if it is a sum of countably many finite measures ({prf:ref}`def-s-finite-measure`). In products with the value
$\infty$ we put $0\cdot\infty=0$.

(sec-mg-measurable-groups)=
## Measurable groups

:::{prf:definition} Measurable groups
:label: def-measurable-group

The pair $(G,\mathcal{G})$ is a *measurable group* if the maps $G\times G\to G$, $(x,y)\mapsto xy$, and $G\to G$, $x\mapsto x^{-1}$,
are measurable. A measure $\mu$ on $\mathcal{G}$ is *left invariant* if $\mu(xA)=\mu(A)$ for all $x\in G$ and $A\in\mathcal{G}$, and
*right invariant* if $\mu(Ax)=\mu(A)$ for all $x$ and $A$. The *inverse measure* of $\mu$ is the measure $\check\mu$ with
$\check\mu(A)=\mu(A^{-1})$.
:::

:::{prf:proposition} Rules for measurable groups
:label: prop-rules-for-measurable-groups

Let $(G,\mathcal{G})$ be a measurable group.

1. If $A\in\mathcal{G}$ and $x\in G$, then the sets $xA$, $Ax$, and $A^{-1}$ belong to $\mathcal{G}$. If $f\colon G\to E$ is strongly
   measurable, then so are $y\mapsto f(xy)$, $y\mapsto f(yx)$, and $y\mapsto f(y^{-1})$.
1. A measure $\mu$ on $\mathcal{G}$ is left invariant if and only if $\check\mu$ is right invariant.
1. Let $(H,\mathcal{H})$ be a measurable group, and let $\varphi\colon G\to H$ be a measurable surjective homomorphism. If $\mu$ is a
   left invariant measure on $G$, then the image measure $\varphi_*\mu$ is left invariant.
1. Let $\mu$ be a left invariant measure on $G$, and let $H\in\mathcal{G}$ be a subgroup of finite index. Then $\mu(G)=[G:H]\,\mu(H)$.
1. Every topological group whose topology has a countable base is a measurable group with its Borel $\sigma$-algebra.
:::

:::{prf:proof}
(1) The map $y\mapsto(x,y)$ is measurable for the product $\sigma$-algebra. So $y\mapsto xy$ and $y\mapsto yx$ are measurable. The set
$xA$ is the preimage of $A$ under $y\mapsto x^{-1}y$, and the other two sets are preimages in the same way.

(2) This follows from $(Ax)^{-1}=x^{-1}A^{-1}$.

(3) Let $h=\varphi(x)$ and $B\in\mathcal{H}$. Then $\varphi^{-1}(hB)=x\varphi^{-1}(B)$, and so
$\varphi_*\mu(hB)=\mu(x\varphi^{-1}(B))=\varphi_*\mu(B)$.

(4) The group $G$ is the union of $[G:H]$ disjoint sets $xH$, and all of them have the measure $\mu(H)$.

(5) The operations are continuous, and hence Borel maps. By {prf:ref}`prop-borel-sets-of-products` the Borel $\sigma$-algebra of
$G\times G$ is the product of the Borel $\sigma$-algebras.
:::

:::{prf:proposition} Integrals for invariant measures on groups
:label: prop-integrals-for-invariant-measures-on-groups

Let $(G,\mathcal{G})$ be a measurable group, let $\mu$ be a left invariant measure on $\mathcal{G}$, and let $x\in G$. Let $f$ be a
measurable function $G\to[0,\infty]$ or an integrable function $G\to E$.

1. $\int f(xy)\,d\mu(y)=\int f\,d\mu$, and $\int f(y^{-1})\,d\check\mu(y)=\int f\,d\mu$.
1. If $f\colon G\to E$ satisfies $f(xy)=-f(y)$ for every $y\in G$, then $\int f\,d\mu=0$.
1. If $\check\mu=\mu$, then $\int f(xy^{-1})\,d\mu(y)=\int f\,d\mu$.
:::

:::{prf:proof}
(1) The measure $\mu$ is its own image under $y\mapsto xy$, and $\check\mu$ is its image under $y\mapsto y^{-1}$. So this is the rule for
integrals with respect to image measures. (2) By (1) the integral is equal to its negative. (3) By (1) we have
$\int f(xy^{-1})\,d\check\mu(y)=\int f(xy)\,d\mu(y)=\int f\,d\mu$.
:::

(sec-mg-products)=
## Products and null sets

:::{prf:proposition} Shear maps on products of groups
:label: prop-shear-maps-on-products-of-groups

Let $(G,\mathcal{G})$ be a measurable group, let $\mu$ and $\nu$ be s-finite measures on $\mathcal{G}$, and let $\nu$ be left invariant.

1. The maps $(x,y)\mapsto(x,xy)$ and $(x,y)\mapsto(x,x^{-1}y)$ of $G\times G$ to itself are inverse to each other and measurable, and
   they preserve the measure $\mu\otimes\nu$.
1. If $\mu$ is also left invariant, then the map $(x,y)\mapsto(yx,x^{-1})$ preserves $\mu\otimes\nu$. This means that

   $$
   \int\int f(yx,x^{-1})\,d\nu(y)\,d\mu(x)=\int\int f(x,y)\,d\nu(y)\,d\mu(x)
   $$

   for every measurable function $f\colon G\times G\to[0,\infty]$.
:::

:::{prf:proof}
The maps are measurable, because their coordinates are measurable. A measure is preserved if the integrals of all measurable functions
$f\colon G\times G\to[0,\infty]$ are preserved. For (1) we have $\int f(x,xy)\,d\nu(y)=\int f(x,y)\,d\nu(y)$ for every $x$, and we
integrate over $x$. The second map is the inverse of the first one. For (2) we use Tonelli's theorem three times, and we replace first $x$
by $y^{-1}x$ and then $y$ by $xy$:

$$
\begin{gathered}
\int\int f(yx,x^{-1})\,d\nu(y)\,d\mu(x)=\int\int f(yx,x^{-1})\,d\mu(x)\,d\nu(y)\\
=\int\int f(x,x^{-1}y)\,d\mu(x)\,d\nu(y)\\
=\int\int f(x,x^{-1}y)\,d\nu(y)\,d\mu(x)=\int\int f(x,y)\,d\nu(y)\,d\mu(x) .
\end{gathered}
$$
:::

:::{prf:proposition} Null sets of invariant measures
:label: prop-null-sets-of-invariant-measures

Let $(G,\mathcal{G})$ be a measurable group, let $\mu$ be a left invariant s-finite measure on $\mathcal{G}$, and let $A\in\mathcal{G}$.

1. If one of the numbers $\mu(A)$, $\mu(A^{-1})$, and $\mu(Ax)$ with $x\in G$ is $0$, then all of them are $0$.
1. If $\mu(A)=0$ and $\nu$ is an s-finite measure on $\mathcal{G}$, then $\{(x,y)\in G\times G:xy\in A\}$ is a null set of
   $\nu\otimes\mu$ and of $\mu\otimes\nu$.
:::

:::{prf:proof}
(1) We may assume that $\mu\neq0$. The preimage of $G\times A$ under the map $(x,y)\mapsto(yx,x^{-1})$ is $A^{-1}\times G$. So
$\mu(A^{-1})\mu(G)=\mu(G)\mu(A)$ by {prf:ref}`prop-shear-maps-on-products-of-groups`(2). Hence $\mu(A)=0$ if and only if
$\mu(A^{-1})=0$. Since $(Ax)^{-1}=x^{-1}A^{-1}$, we have $\mu((Ax)^{-1})=\mu(A^{-1})$, and the claim for $Ax$ follows.

(2) For $x\in G$ the set of the elements $y$ with $xy\in A$ is $x^{-1}A$, and the set of the elements $y$ with $yx\in A$ is $Ax^{-1}$.
Both are null sets of $\mu$ by (1), and Tonelli's theorem gives the claim.
:::

(sec-mg-uniqueness)=
## Uniqueness and the modular function

:::{prf:theorem} Uniqueness of invariant measures on measurable groups
:label: thm-uniqueness-on-measurable-groups

Let $(G,\mathcal{G})$ be a measurable group, and let $\lambda\neq0$ be a $\sigma$-finite left invariant measure on $\mathcal{G}$. For
every s-finite left invariant measure $\mu$ on $\mathcal{G}$ there is exactly one number $c\in[0,\infty]$ with $\mu=c\lambda$. If $\mu$ is
$\sigma$-finite, then $c<\infty$.
:::

:::{prf:proof}
Since $\lambda$ is $\sigma$-finite and not zero, there is a measurable function $h\colon G\to(0,\infty)$ with $\int h\,d\lambda=1$. Let

$$
p(x)=\int h(yx)\,d\lambda(y)\in(0,\infty]\qquad(x\in G) .
$$

This function is measurable by Tonelli's theorem. Let $f\colon G\to[0,\infty]$ be measurable. We replace first $x$ by $y^{-1}x$ and then
$y$ by $xy$, and obtain

$$
\begin{gathered}
\int fp\,d\mu=\int\int f(x)h(yx)\,d\mu(x)\,d\lambda(y)=\int\int f(y^{-1}x)h(x)\,d\mu(x)\,d\lambda(y)\\
=\int h(x)\int f(y^{-1}x)\,d\lambda(y)\,d\mu(x)=\int h(x)\int f(y^{-1})\,d\lambda(y)\,d\mu(x)\\
=\int h\,d\mu\int f\,d\check\lambda .
\end{gathered}
$$

For $\mu=\lambda$ this says that $\int f\,d\check\lambda=\int fp\,d\lambda$. We apply this formula to the function $x\mapsto f(x^{-1})$
and then to the function $x\mapsto f(x)p(x^{-1})$:

$$
\begin{gathered}
\int f\,d\lambda=\int f(x^{-1})\,d\check\lambda(x)=\int f(x^{-1})p(x)\,d\lambda(x)\\
=\int f(x)p(x^{-1})\,d\check\lambda(x)=\int f(x)p(x^{-1})p(x)\,d\lambda(x) .
\end{gathered}
$$

Since $\lambda$ is $\sigma$-finite, it follows that $p(x^{-1})p(x)=1$ for $\lambda$-almost every $x$. In particular the set
$N=\{x:p(x)=\infty\}$ is a null set of $\lambda$. Let $c=\int h\,d\mu$. For general $\mu$ we now have

$$
\int fp\,d\mu=c\int fp\,d\lambda .
$$

For $f=1_N$ the right side is $0$, and so $\mu(N)=0$. If we replace $f$ by the function that is $f/p$ outside $N$ and $0$ on $N$, then we
obtain $\int f\,d\mu=c\int f\,d\lambda$. So $\mu=c\lambda$. The number $c$ is unique, because there is a set $A$ with
$0<\lambda(A)<\infty$. If $\mu$ is $\sigma$-finite and not zero, then a set $B$ with $0<\mu(B)<\infty$ shows that $c<\infty$.
:::

:::{prf:theorem} Modular function of a measurable group
:label: thm-modular-function-of-measurable-group

Let $(G,\mathcal{G})$ be a measurable group, and suppose that there is a $\sigma$-finite left invariant measure $\lambda\neq0$ on
$\mathcal{G}$.

1. There is exactly one function $\Delta\colon G\to(0,\infty)$ with $\lambda(Ax)=\Delta(x)\lambda(A)$ for all $x\in G$ and
   $A\in\mathcal{G}$. It does not depend on the choice of $\lambda$, and it is a measurable homomorphism to the multiplicative group
   $(0,\infty)$. It is the *modular function* of $(G,\mathcal{G})$.
1. Let $f\colon G\to[0,\infty]$ be measurable, or let $f\colon G\to E$ be integrable for $\lambda$. Then

   $$
   \begin{gathered}
   \int f(yx)\,d\lambda(y)=\Delta(x)^{-1}\int f\,d\lambda\quad(x\in G),\\
   \int f(x)\,d\check\lambda(x)=\int f(x)\,\Delta(x)^{-1}\,d\lambda(x),
   \end{gathered}
   $$

   where in the second formula $f$ must be measurable with values in $[0,\infty]$ or integrable for $\check\lambda$.
1. The following are equivalent: $\lambda$ is right invariant; $\Delta=1$; $\check\lambda=\lambda$. In this case $(G,\mathcal{G})$ is
   *unimodular*. If $\lambda(G)<\infty$, then $(G,\mathcal{G})$ is unimodular.
:::

:::{prf:proof}
(1) Let $x\in G$. The measure $A\mapsto\lambda(Ax)$ is left invariant, $\sigma$-finite, and not zero. By
{prf:ref}`thm-uniqueness-on-measurable-groups` it is $\Delta(x)\lambda$ for exactly one number $\Delta(x)\in(0,\infty)$. Every other
$\sigma$-finite left invariant measure that is not zero is a multiple of $\lambda$, and so it gives the same number. From
$\lambda(Axy)=\Delta(y)\lambda(Ax)$ we obtain $\Delta(xy)=\Delta(x)\Delta(y)$. Let $A$ be a set with $0<\lambda(A)<\infty$. Then
$\Delta(x)^{-1}\lambda(A)=\lambda(Ax^{-1})=\int1_A(yx)\,d\lambda(y)$ is a measurable function of $x$ by Tonelli's theorem.

(2) The image of $\lambda$ under $y\mapsto yx$ is the measure $A\mapsto\lambda(Ax^{-1})=\Delta(x)^{-1}\lambda(A)$. This gives the first
formula. Let $h$ and $p$ be the functions in the proof of {prf:ref}`thm-uniqueness-on-measurable-groups`. The first formula gives
$p(x)=\Delta(x)^{-1}$, and in that proof we saw that $\int f\,d\check\lambda=\int fp\,d\lambda$ for measurable functions $f$ with values
in $[0,\infty]$. So $\check\lambda$ has the density $\Delta^{-1}$ with respect to $\lambda$, and the formula holds for integrable
functions as well.

(3) The first two conditions are equivalent by (1). If $\Delta=1$, then $\check\lambda=\lambda$ by (2). If $\check\lambda=\lambda$, then
$\lambda$ is right invariant by {prf:ref}`prop-rules-for-measurable-groups`(2). If $\lambda(G)<\infty$, then
$\lambda(G)=\lambda(Gx)=\Delta(x)\lambda(G)$ and so $\Delta=1$.
:::

:::{prf:example} Invariant measures that are not proportional
:label: ex-invariant-measures-not-unique

On the group $\mathbb{R}$ with its Borel sets both Lebesgue measure and the counting measure are invariant under translations, and neither
of them is a multiple of the other. The counting measure is not s-finite, because a finite measure has only countably many points of
positive measure. So {prf:ref}`thm-uniqueness-on-measurable-groups` does not hold for arbitrary left invariant measures.
:::

% history
The existence of an invariant measure on a locally compact group is a theorem of Haar for groups with a countable base {cite:p}`Haar1933`.
The history of its uniqueness is told on [](#sec-locally-compact-groups). Kallenberg proves
{prf:ref}`thm-uniqueness-on-measurable-groups` and {prf:ref}`thm-modular-function-of-measurable-group` for every measurable group that has
a $\sigma$-finite invariant measure, as a special case of a theorem on the invariant measures on a product $G\times S$ (Theorem 3.10,
pp. 66–68 of {cite}`Kallenberg2021`). The historical notes of the book credit Sharpe and Getoor with the discovery that s-finite measures are
useful in this subject (p. 855 of {cite}`Kallenberg2021`).

The text follows Kallenberg in the proof of the uniqueness, and Mathlib in the statements on products and null sets.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/MeasureTheory/Group`: the files
`Arithmetic.lean` (by Yury Kudryashov), `Defs.lean` (by Floris van Doorn and Yury Kudryashov), and
`Measure.lean`, `LIntegral.lean`, `Integral.lean`, and `Prod.lean` (by Floris van Doorn). Mathlib
treats the measurability of the multiplication and the measurability of the inversion as two separate conditions. The modular function is
defined there for locally compact groups only; see [](#sec-modular-function-and-lattices).
