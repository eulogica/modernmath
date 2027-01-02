(sec-relatively-independent-products)=
# Relatively independent products

The relatively independent product of two probability spaces over a common factor is the distribution of a random pair of points: first a
point of the factor is chosen, and then, independently of each other, one point of the fibre over it in each of the two spaces. For example,
let two dice be thrown in such a way that the results have the same parity and are otherwise independent. Then each of the $18$ pairs of
numbers of the same parity has the probability $\frac1{18}$. If the factor consists of a single point, one obtains the product of the two
measures. The construction needs measures on the fibres, and these exist for finite measures on standard Borel spaces. Let a group act on
two such spaces and preserve the measures, and let the two actions have a common factor. Then the relatively independent product over this
factor is invariant under the action on pairs. So the two actions have a common extension in which the two maps to the factor agree up to
null sets.

This page contains, as its main results, the description of the relatively independent product by its marginals and its fibre measures
({prf:ref}`thm-relatively-independent-product`); the integrals of products of functions
({prf:ref}`thm-integrals-for-the-relatively-independent-product`); the theorem that the relatively independent product of two probability
spaces is the only measure with the given marginals that lives on the fibre product and makes the two coordinates conditionally independent
over the factor ({prf:ref}`thm-relatively-independent-product-and-conditional-independence`); the associative law
({prf:ref}`thm-associativity-of-relatively-independent-products`); and the invariance under the actions of groups
({prf:ref}`thm-invariance-of-the-relatively-independent-product`).

It also contains the definition ({prf:ref}`def-relatively-independent-product`); the computation by any disintegrations of the two measures
({prf:ref}`prop-relatively-independent-product-from-disintegrations`); the relatively independent products over a point, over the whole
space, and of spaces that are products themselves ({prf:ref}`ex-relatively-independent-products`); the integrals of products of square
integrable functions ({prf:ref}`cor-products-of-square-integrable-functions`); the images under maps over the base
({prf:ref}`thm-images-of-relatively-independent-products`); an example of a monoid for which the invariance fails
({prf:ref}`ex-relative-square-over-the-shift`); and the measure of the diagonal in the relatively independent product of a probability space
with itself, which shows whether the factor map is injective up to a null set ({prf:ref}`prop-relative-square-and-diagonal`).

**Conventions.** The image of a measure $\mu$ under a measurable map $\eta$ is $\eta_{*}\mu$, and $\delta_x$ is the point mass at $x$. A
measurable set is conull if its complement is a null set. The marginals of a measure on $X\times Y$ are its images under the projections to
$X$ and to $Y$. For two maps $\pi\colon X\to Z$ and $q\colon Y\to Z$ the set $\{(x,y)\in X\times Y:\pi(x)=q(y)\}$ is called the *fibre
product* of $X$ and $Y$ over $Z$. Fibre measures are as in {prf:ref}`def-fibre-measures`, and factor maps of actions are as in
{prf:ref}`def-factor-map-of-actions`. A measurable space is countably separated if there is a sequence of measurable sets such that any two
different points are separated by one of them ({prf:ref}`def-countably-generated`). Standard Borel spaces have this property
({prf:ref}`prop-countably-generated`).

(sec-rip-definition)=
## Definition and first properties

:::{prf:definition} Relatively independent product
:label: def-relatively-independent-product

Let $X$ and $Y$ be nonempty standard Borel spaces with finite measures $\mu$ and $\nu$. Let $Z$ be a countably separated measurable space,
for example a standard Borel space, and let $\pi\colon X\to Z$ and $q\colon Y\to Z$ be measurable maps with $\pi_{*}\mu=q_{*}\nu$. Let
$\varrho$ be this measure on $Z$, and let $(\mu_z)_{z\in Z}$ and $(\nu_z)_{z\in Z}$ be the fibre measures of $\mu$ over $\pi$ and of $\nu$
over $q$. The *relatively independent product* of $\mu$ and $\nu$ over $\pi$ and $q$ is the measure $\mu\otimes_Z\nu$ on $X\times Y$ with

$$
(\mu\otimes_Z\nu)(D)=\int(\mu_z\otimes\nu_z)(D)\,d\varrho(z)\qquad\text{for every measurable set }D\subseteq X\times Y.
$$

If $X=Y$, $\mu=\nu$, and $\pi=q$, it is also called the *relatively independent square* of $\mu$ over $\pi$.
:::

The map $z\mapsto\mu_z\otimes\nu_z$ is a probability kernel from $Z$ to $X\times Y$ ({prf:ref}`thm-products-of-kernels`(1)). So the integral
exists, and $\mu\otimes_Z\nu$ is a measure with the total mass $\varrho(Z)=\mu(X)=\nu(Y)$. It does not depend on the choice of the fibre
measures, because two choices agree for $\varrho$-almost every $z$. The notation does not mention the maps $\pi$ and $q$, although the
measure depends on them.

:::{prf:proposition} Computation by any disintegrations
:label: prop-relatively-independent-product-from-disintegrations

Let $\mu$, $\nu$, $\pi\colon X\to Z$, $q\colon Y\to Z$, and $\varrho$ be as in {prf:ref}`def-relatively-independent-product`. Let $\kappa$
be a finite kernel from $Z$ to $X$ and $\kappa'$ a finite kernel from $Z$ to $Y$ with $\mu=\int\kappa(z)\,d\varrho(z)$ and
$\nu=\int\kappa'(z)\,d\varrho(z)$ such that, for $\varrho$-almost every $z\in Z$, $\pi(x)=z$ for $\kappa(z)$-almost every $x\in X$ and
$q(y)=z$ for $\kappa'(z)$-almost every $y\in Y$. Then, for every measurable set $D\subseteq X\times Y$,

$$
(\mu\otimes_Z\nu)(D)=\int\big(\kappa(z)\otimes\kappa'(z)\big)(D)\,d\varrho(z) .
$$
:::

:::{prf:proof}
Let $C\subseteq Z$ be measurable. We have $\kappa(z)(\pi^{-1}(C))=1_C(z)\,\kappa(z)(X)$ for almost every $z\in Z$, and the integrals over
$Z$ are

$$
\int_C\kappa(z)(X)\,d\varrho(z)=\mu\big(\pi^{-1}(C)\big)=\varrho(C) .
$$

So $\kappa(z)(X)=1$ for almost every $z$ ({prf:ref}`prop-rules-for-integrable-functions`(5)). We change $\kappa$ on a null set and assume
that it is a probability kernel. By {prf:ref}`thm-disintegration-along-a-map`(2) the measures $\kappa(z)$ satisfy the condition in
{prf:ref}`def-fibre-measures`, and hence $\kappa(z)=\mu_z$ for almost every $z$. In the same way $\kappa'(z)=\nu_z$ for almost every $z$.
:::

:::{prf:example} Relatively independent products
:label: ex-relatively-independent-products

In (1) and (2) let $\mu$, $\nu$, $\pi\colon X\to Z$, $q\colon Y\to Z$, and $\varrho$ be as in {prf:ref}`def-relatively-independent-product`.

1. If $Z$ has only one point and $\mu(X)=\nu(Y)=1$, then $\mu\otimes_Z\nu=\mu\otimes\nu$.
1. If $X=Y=Z$, $\mu=\nu$, and $\pi$ and $q$ are the identity map, then $\mu\otimes_Z\mu$ is the image of $\mu$ under the map
   $x\mapsto(x,x)$. More generally, if $Y=Z$ and $q$ is the identity map, then $\mu\otimes_Z\varrho$ is the image of $\mu$ under the map
   $x\mapsto(x,\pi(x))$.
1. Let $Z$, $V$, and $W$ be nonempty standard Borel spaces, let $\varrho$ be a finite measure on $Z$, and let $\vartheta$ and $\vartheta'$
   be probability measures on $V$ and $W$. The relatively independent product of $\varrho\otimes\vartheta$ and $\varrho\otimes\vartheta'$
   over the projections of $Z\times V$ and $Z\times W$ to $Z$ is the image of $\varrho\otimes(\vartheta\otimes\vartheta')$ under the map
   $(z,(v,w))\mapsto((z,v),(z,w))$.
1. Let $X=Y=\{1,\dots,6\}$ with the uniform measure, and let $\pi=q$ be the map to $Z=\{0,1\}$ that takes a number to its remainder modulo
   $2$. Then $\mu\otimes_Z\mu$ has the value $\frac1{18}$ at every pair of numbers of the same parity and the value $0$ at the other pairs.
:::

:::{prf:proof}
(1) If $Z=\{c\}$, then $\varrho=\delta_c$, $\mu_c=\mu$, and $\nu_c=\nu$ ({prf:ref}`ex-fibre-measures`(1)).

(2) Let $Y=Z$, and let $q$ be the identity map. Then $\nu=\varrho$, and $\nu_z=\delta_z$ for almost every $z$
({prf:ref}`ex-fibre-measures`(2)). For measurable $A\subseteq X$ and $B\subseteq Z$ we obtain
$(\mu\otimes_Z\varrho)(A\times B)=\int_B\mu_z(A)\,d\varrho(z)=\mu(A\cap\pi^{-1}(B))$. This is the measure of $A\times B$ for the image of
$\mu$ under $x\mapsto(x,\pi(x))$. So the two finite measures are equal ({prf:ref}`thm-uniqueness-of-measures`). The first claim is the case
in which $\pi$ is the identity map as well.

(3) The fibre measures are $\delta_z\otimes\vartheta$ and $\delta_z\otimes\vartheta'$ ({prf:ref}`ex-fibre-measures`(3)). By
{prf:ref}`prop-rules-for-product-measures`(2) the product of these two measures is the image of $\vartheta\otimes\vartheta'$ under
$(v,w)\mapsto((z,v),(z,w))$, and the integral over $z$ is the image of $\varrho\otimes(\vartheta\otimes\vartheta')$ by the definition of the
product measure.

(4) We have $\varrho(\{0\})=\varrho(\{1\})=\frac12$, and $\mu_z$ is the uniform measure on the three numbers with the remainder $z$. So the
value at a pair of numbers with the remainder $z$ is $\frac12\cdot\frac13\cdot\frac13=\frac1{18}$.
:::

The next theorem says how the relatively independent product lies over the two spaces and over the factor.

:::{prf:theorem} Marginals and fibre measures
:label: thm-relatively-independent-product

Let $\mu$, $\nu$, $\pi\colon X\to Z$, $q\colon Y\to Z$, and $\varrho$ be as in {prf:ref}`def-relatively-independent-product`, and let
$\mu_z$ and $\nu_z$ be the fibre measures.

1. The marginals of $\mu\otimes_Z\nu$ are $\mu$ and $\nu$.
1. We have $\pi(x)=q(y)$ for $(\mu\otimes_Z\nu)$-almost every $(x,y)\in X\times Y$.
1. The image of $\mu\otimes_Z\nu$ under the map $(x,y)\mapsto(\pi(x),q(y))$ from $X\times Y$ to $Z\times Z$ is the image of $\varrho$ under
   the map $z\mapsto(z,z)$.
1. The image of $\mu\otimes_Z\nu$ under the map $(x,y)\mapsto\pi(x)$ from $X\times Y$ to $Z$ is $\varrho$, and the fibre measure of
   $\mu\otimes_Z\nu$ over this map at $z$ is $\mu_z\otimes\nu_z$ for $\varrho$-almost every $z\in Z$.
:::

:::{prf:proof}
Let $\omega=\mu\otimes_Z\nu$. For $\varrho$-almost every $z$ we have $\mu_z(\pi^{-1}(z))=1$ and $\nu_z(q^{-1}(z))=1$
({prf:ref}`thm-disintegration-along-a-map`(2)), and hence $\pi(x)=z=q(y)$ for $(\mu_z\otimes\nu_z)$-almost every $(x,y)$.

(1) For a measurable set $A\subseteq X$ we have $\omega(A\times Y)=\int\mu_z(A)\,\nu_z(Y)\,d\varrho(z)=\int\mu_z(A)\,d\varrho(z)=\mu(A)$.
The other marginal is computed in the same way.

(2) The set $D=\{(x,y):\pi(x)\neq q(y)\}$ is measurable by {prf:ref}`thm-measurable-diagonal`, since $Z$ is countably separated. We have
$(\mu_z\otimes\nu_z)(D)=0$ for almost every $z$, and so $\omega(D)=0$.

(4) The space $X\times Y$ is a nonempty standard Borel space. By (1) the image of $\omega$ under $(x,y)\mapsto\pi(x)$ is
$\pi_{*}\mu=\varrho$. Let $D\subseteq X\times Y$ and $C\subseteq Z$ be measurable, and let $D'=\{(x,y)\in D:\pi(x)\in C\}$. For almost every
$z$ we have $\pi(x)=z$ for $(\mu_z\otimes\nu_z)$-almost every $(x,y)$, and so $(\mu_z\otimes\nu_z)(D')=1_C(z)\,(\mu_z\otimes\nu_z)(D)$.
Therefore

$$
\omega(D')=\int_C(\mu_z\otimes\nu_z)(D)\,d\varrho(z) .
$$

This is the condition in {prf:ref}`def-fibre-measures`.

(3) By (2) the map $(x,y)\mapsto(\pi(x),q(y))$ is equal almost everywhere to $(x,y)\mapsto(\pi(x),\pi(x))$. This is the composite of
$(x,y)\mapsto\pi(x)$, which takes $\omega$ to $\varrho$ by (4), and of $z\mapsto(z,z)$.
:::

By (2) the fibre product is a measurable set with a null set as its complement, and so $\mu\otimes_Z\nu$ can also be regarded as a measure
on the fibre product. By (1), (2), and (4) the coordinate projections of $X\times Y$ and the map $(x,y)\mapsto\pi(x)$ are measure-preserving
maps to $X$, $Y$, and $Z$, and the two composites $X\times Y\to X\to Z$ and $X\times Y\to Y\to Z$ are equal almost everywhere.

Integrals for $\mu\otimes_Z\nu$ can be computed on the factor.

:::{prf:theorem} Integrals of products of functions
:label: thm-integrals-for-the-relatively-independent-product

Let $\mu$, $\nu$, $\pi\colon X\to Z$, $q\colon Y\to Z$, and $\varrho$ be as in {prf:ref}`def-relatively-independent-product`, and let
$\mu_z$ and $\nu_z$ be the fibre measures. Let $f\colon X\to\mathbb{K}$ and $g\colon Y\to\mathbb{K}$ be bounded measurable functions, where
$\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$, and let $f_\pi(z)=\int f\,d\mu_z$ and $g_q(z)=\int g\,d\nu_z$ for $z\in Z$. Then

$$
\int f(x)\,g(y)\,d(\mu\otimes_Z\nu)(x,y)=\int f_\pi(z)\,g_q(z)\,d\varrho(z)=\int f(x)\,g_q(\pi(x))\,d\mu(x) .
$$
:::

:::{prf:proof}
Let $\kappa$ be a probability kernel from $Z$ to a measurable space $W$. For every bounded measurable function $F\colon W\to\mathbb{K}$ the
integral of $F$ with respect to $\int\kappa(z)\,d\varrho(z)$ is $\int\big(\int F\,d\kappa(z)\big)\,d\varrho(z)$. For $F\geq0$ this is
{prf:ref}`prop-composition-of-kernels`(4), and in general $F$ is a linear combination of bounded nonnegative functions. For $W=X\times Y$,
$\kappa(z)=\mu_z\otimes\nu_z$, and $F(x,y)=f(x)g(y)$ the inner integral is $f_\pi(z)g_q(z)$ by
{prf:ref}`prop-rules-for-product-measures`(6). This is the first equation.

For the second equation let $W=X$, $\kappa(z)=\mu_z$, and $F(x)=f(x)g_q(\pi(x))$. This function is measurable
({prf:ref}`lem-integrals-against-a-kernel`) and bounded. For almost every $z$ we have $\pi(x)=z$ for $\mu_z$-almost every $x$, and so
$\int F\,d\mu_z=g_q(z)f_\pi(z)$. Since $\mu=\int\mu_z\,d\varrho(z)$, the equation follows.
:::

The functions need not be bounded.

:::{prf:corollary} Products of square integrable functions
:label: cor-products-of-square-integrable-functions

Let $\mu$, $\nu$, $\pi\colon X\to Z$, $q\colon Y\to Z$, and $\varrho$ be as in {prf:ref}`def-relatively-independent-product`, and let
$f\colon X\to\mathbb{K}$ and $g\colon Y\to\mathbb{K}$ be measurable functions with $\int|f|^2\,d\mu<\infty$ and $\int|g|^2\,d\nu<\infty$,
where $\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$. The function $(x,y)\mapsto f(x)g(y)$ is integrable for $\mu\otimes_Z\nu$, and for
$\varrho$-almost every $z\in Z$ the functions $f$ and $g$ are integrable for $\mu_z$ and $\nu_z$. With $f_\pi(z)=\int f\,d\mu_z$ and
$g_q(z)=\int g\,d\nu_z$ for these $z$, the equations of {prf:ref}`thm-integrals-for-the-relatively-independent-product` hold.
:::

:::{prf:proof}
Let first $f$ and $g$ have values in $[0,\infty)$. For $n\in\mathbb{N}$ the theorem holds for the bounded functions $\min(f,n)$ and
$\min(g,n)$. By monotone convergence ({prf:ref}`thm-integral-monotone-convergence`) the equations hold for $f$ and $g$, as equations between
elements of $[0,\infty]$. Since $2f(x)g(y)\leq f(x)^2+g(y)^2$, and since the marginals of $\mu\otimes_Z\nu$ are $\mu$ and $\nu$
({prf:ref}`thm-relatively-independent-product`(1)), the three integrals, which are equal, are at most
$\frac12\big(\int f^2\,d\mu+\int g^2\,d\nu\big)$, and so they are finite.

In the general case the first part, for $|f|$ and $|g|$, shows that $(x,y)\mapsto f(x)g(y)$ is integrable for $\mu\otimes_Z\nu$, and that
the integrands of the two other integrals are integrable once they are defined almost everywhere. Since $\mu$ is finite and
$|f|\leq1+|f|^2$, we have $\int\int|f|\,d\mu_z\,d\varrho(z)=\int|f|\,d\mu<\infty$, and so $f$ is integrable for $\mu_z$ for almost every
$z$. The same holds for $g$. The functions $f$ and $g$ are linear combinations of functions with values in $[0,\infty)$ that are at most
$|f|$ and $|g|$. So the equations follow from the first part and the linearity of the integrals.
:::

By symmetry the integral is also equal to $\int f_\pi(q(y))\,g(y)\,d\nu(y)$. For a probability measure $\mu$ the function $f_\pi\circ\pi$ is
the conditional expectation of $f$ given $\pi$, and in the same way for $g$. So
{prf:ref}`thm-integrals-for-the-relatively-independent-product` says that the integral of $f(x)g(y)$ is the integral of the product of the
two conditional expectations, regarded as functions on the factor. For the indicator functions of measurable sets $A\subseteq X$ and
$B\subseteq Y$ it says that

$$
(\mu\otimes_Z\nu)(A\times B)=\int\mu_z(A)\,\nu_z(B)\,d\varrho(z) ,
$$

and these numbers determine the finite measure $\mu\otimes_Z\nu$ ({prf:ref}`thm-uniqueness-of-measures`). The name of the measure is
explained by the following theorem.

:::{prf:theorem} Conditional independence over the factor
:label: thm-relatively-independent-product-and-conditional-independence

Let $\mu$, $\nu$, $\pi\colon X\to Z$, and $q\colon Y\to Z$ be as in {prf:ref}`def-relatively-independent-product`, and let $\mu(X)=1$. Let
$\omega$ be a probability measure on $X\times Y$ with the marginals $\mu$ and $\nu$ such that $\pi(x)=q(y)$ for $\omega$-almost every
$(x,y)$. On the probability space $(X\times Y,\omega)$ the coordinate maps $(x,y)\mapsto x$ and $(x,y)\mapsto y$ are conditionally
independent given the map $(x,y)\mapsto\pi(x)$ if and only if $\omega=\mu\otimes_Z\nu$.
:::

:::{prf:proof}
Let $\zeta(x,y)=\pi(x)$. This map takes $\omega$ to $\varrho$. For measurable sets $A\subseteq X$ and $C\subseteq Z$ we have
$\omega(\{x\in A,\,\zeta\in C\})=\mu(A\cap\pi^{-1}(C))=\int_C\mu_z(A)\,d\varrho(z)$. So the kernel $z\mapsto\mu_z$ is a regular conditional
distribution of the first coordinate given $\zeta$ ({prf:ref}`thm-existence-of-conditional-distributions`(1)). Since $\zeta=q(y)$ almost
everywhere, $z\mapsto\nu_z$ is one of the second coordinate given $\zeta$. By {prf:ref}`thm-conditional-independence-and-distributions` the
coordinates are conditionally independent given $\zeta$ if and only if $z\mapsto\mu_z\otimes\nu_z$ is a regular conditional distribution of
the pair $(x,y)$ given $\zeta$, that is, if and only if

$$
\omega\big(\{(x,y)\in D:\pi(x)\in C\}\big)=\int_C(\mu_z\otimes\nu_z)(D)\,d\varrho(z)
$$

for all measurable sets $D\subseteq X\times Y$ and $C\subseteq Z$. If this holds, then the case $C=Z$ says that $\omega=\mu\otimes_Z\nu$.
Conversely the equation holds for $\omega=\mu\otimes_Z\nu$ by {prf:ref}`thm-relatively-independent-product`(4).
:::

(sec-rip-functoriality)=
## Maps over the base and associativity

The construction is compatible with maps between the extensions of $Z$, and it can be iterated.

:::{prf:theorem} Images under maps over the base
:label: thm-images-of-relatively-independent-products

Let $\mu$, $\nu$, $\pi\colon X\to Z$, and $q\colon Y\to Z$ be as in {prf:ref}`def-relatively-independent-product`. Let $X'$ and $Y'$ be
nonempty standard Borel spaces, and let $\pi'\colon X'\to Z$, $q'\colon Y'\to Z$, $\eta\colon X\to X'$, and $\theta\colon Y\to Y'$ be
measurable maps with $\pi'\circ\eta=\pi$ and $q'\circ\theta=q$. Then the relatively independent product
$(\eta_{*}\mu)\otimes_Z(\theta_{*}\nu)$ over $\pi'$ and $q'$ is the image of $\mu\otimes_Z\nu$ under the map
$(x,y)\mapsto(\eta(x),\theta(y))$.
:::

:::{prf:proof}
Both $\eta_{*}\mu$ and $\theta_{*}\nu$ have the image $\varrho$ on $Z$. By {prf:ref}`prop-images-of-fibre-measures` their fibre measures are
$\eta_{*}\mu_z$ and $\theta_{*}\nu_z$ for almost every $z$. By {prf:ref}`prop-rules-for-product-measures`(2) the measure
$\eta_{*}\mu_z\otimes\theta_{*}\nu_z$ is the image of $\mu_z\otimes\nu_z$ under $(x,y)\mapsto(\eta(x),\theta(y))$. The integral over $z$
gives the claim.
:::

In particular, if $\eta$ and $\theta$ are Borel isomorphisms that take $\mu$ to $\mu'$ and $\nu$ to $\nu'$, then $\mu\otimes_Z\nu$ and
$\mu'\otimes_Z\nu'$ are the same measure up to a Borel isomorphism of $X\times Y$ with $X'\times Y'$. In the next theorem the products of
two spaces are regarded as extensions of $Z$ by means of their first coordinates. By {prf:ref}`thm-relatively-independent-product`(2) the
second coordinates give the same maps to $Z$ up to null sets.

:::{prf:theorem} Associativity
:label: thm-associativity-of-relatively-independent-products

Let $\mu$, $\nu$, $\pi\colon X\to Z$, $q\colon Y\to Z$, and $\varrho$ be as in {prf:ref}`def-relatively-independent-product`. Let $W$ be a
nonempty standard Borel space with a finite measure $\xi$, and let $r\colon W\to Z$ be a measurable map with $r_{*}\xi=\varrho$. The map
$((x,y),w)\mapsto(x,(y,w))$ takes the relatively independent product $(\mu\otimes_Z\nu)\otimes_Z\xi$ over the maps $(x,y)\mapsto\pi(x)$ and
$r$ to the relatively independent product $\mu\otimes_Z(\nu\otimes_Z\xi)$ over the maps $\pi$ and $(y,w)\mapsto q(y)$.
:::

:::{prf:proof}
By {prf:ref}`thm-relatively-independent-product`(4) the fibre measures of $\mu\otimes_Z\nu$ are $\mu_z\otimes\nu_z$, and those of
$\nu\otimes_Z\xi$ are $\nu_z\otimes\xi_z$, for almost every $z$, where $\xi_z$ are the fibre measures of $\xi$ over $r$. So the two measures
are the integrals of $(\mu_z\otimes\nu_z)\otimes\xi_z$ and of $\mu_z\otimes(\nu_z\otimes\xi_z)$ for $\varrho$. The map takes the first of
these products to the second one by {prf:ref}`prop-rules-for-product-measures`(1).
:::

(sec-rip-actions)=
## Actions of groups

Let a group act on $X$, $Y$, and $Z$ such that $\pi$ and $q$ are factor maps. If the actions on $X$ and $Y$ preserve the measures, then an
element $g$ of the group takes $\mu_z$ and $\nu_z$ to $\mu_{gz}$ and $\nu_{gz}$. So, up to null sets, it only permutes the products
$\mu_z\otimes\nu_z$ of which $\mu\otimes_Z\nu$ is composed.

:::{prf:theorem} Invariance under the action of a group
:label: thm-invariance-of-the-relatively-independent-product

Let $\mu$, $\nu$, $\pi\colon X\to Z$, $q\colon Y\to Z$, and $\varrho$ be as in {prf:ref}`def-relatively-independent-product`. Let a group
$G$ act by measurable maps on $X$, $Y$, and $Z$ such that the actions on $X$ and $Y$ preserve $\mu$ and $\nu$, and let $\pi$ and $q$ be
factor maps from these actions to the action on $Z$, for the measure $\varrho$. Then the action $g(x,y)=(gx,gy)$ of $G$ on $X\times Y$
preserves $\mu\otimes_Z\nu$.
:::

:::{prf:proof}
Let $g\in G$, and let $g_{*}$ denote the images of measures under the action of $g$ on $X$, on $Y$, and on $X\times Y$. By
{prf:ref}`thm-equivariance-of-fibre-measures` we have $g_{*}\mu_z=\mu_{gz}$ and $g_{*}\nu_z=\nu_{gz}$ for almost every $z$. So
$g_{*}(\mu_z\otimes\nu_z)=g_{*}\mu_z\otimes g_{*}\nu_z=\mu_{gz}\otimes\nu_{gz}$ by {prf:ref}`prop-rules-for-product-measures`(2). The map
$z\mapsto gz$ preserves $\varrho$ ({prf:ref}`prop-factors-of-ergodic-actions`(1)). For every measurable set $D\subseteq X\times Y$ we obtain

$$
g_{*}(\mu\otimes_Z\nu)(D)=\int(\mu_{gz}\otimes\nu_{gz})(D)\,d\varrho(z)=\int(\mu_z\otimes\nu_z)(D)\,d\varrho(z)=(\mu\otimes_Z\nu)(D) .
$$
:::

So the action of $G$ on $X\times Y$ with the measure $\mu\otimes_Z\nu$ is an extension of the actions on $X$ and on $Y$, and the two factor
maps to the action on $Z$ that it has through $X$ and through $Y$ are equal almost everywhere. If $\mu$ and $\nu$ are ergodic for $G$, then
$\mu\otimes_Z\nu$ need not be ergodic, even if $Z$ has only one point. For example, let the group with two elements exchange the two points
of $X=Y=\{0,1\}$ with the uniform measure. This action is ergodic, but the set $\{(0,0),(1,1)\}$ is invariant and has the measure $\frac12$
for the product measure.

The theorem fails for monoids, even for the iterates of a map that preserves a probability measure.

:::{prf:example} The relatively independent square over the shift
:label: ex-relative-square-over-the-shift

Let $T$ be the one-sided Bernoulli shift whose base is the set $\{0,1\}$ with the uniform measure ({prf:ref}`def-bernoulli-shift`). So $T$
is the map of $X=\{0,1\}^{\mathbb{N}}$ with $(Tx)_n=x_{n+1}$, and $\mu$ is the product of the uniform measures. The map $T$ preserves $\mu$,
and it is a factor map from $T$ to $T$. The relatively independent square $\omega=\mu\otimes_X\mu$ over the map $T$ is not invariant under
the map $(x,y)\mapsto(T(x),T(y))$ of $X\times X$. The set of the pairs $(x,y)$ with $x_0\neq y_0$ has the measure $\frac12$ for $\omega$.
:::

:::{prf:proof}
For $a\in\{0,1\}$ and $z\in X$ let $az=(a,z_0,z_1,\dots)$. We have $T(az)=z$. By {prf:ref}`prop-rules-for-infinite-products`(4) the map
$(a,z)\mapsto az$ takes the product of the uniform measure on $\{0,1\}$ and $\mu$ to $\mu$. So $T$ preserves $\mu$, and for all measurable
sets $A,C\subseteq X$

$$
\mu\big(A\cap T^{-1}(C)\big)=\int_C\tfrac12\big(1_A(0z)+1_A(1z)\big)\,d\mu(z) .
$$

Hence the fibre measures of $\mu$ over $T$ are $\mu_z=\frac12(\delta_{0z}+\delta_{1z})$ for almost every $z$. The set of the pairs $(x,y)$
with $x_0\neq y_0$ has the measure $\frac12$ for every product $\mu_z\otimes\mu_z$, and so also for $\omega$. By
{prf:ref}`thm-relatively-independent-product`(3) the image of $\omega$ under $(x,y)\mapsto(T(x),T(y))$ is the image of $\mu$ under
$z\mapsto(z,z)$. For this measure almost every pair $(x,y)$ satisfies $x=y$, and so the set of the pairs with $x_0\neq y_0$ is a null set.
Hence the image is not equal to $\omega$.
:::

The relatively independent square consists of pairs of points with the same image in the factor. The measure of the pairs of equal points
shows how far the factor map is from being injective.

:::{prf:proposition} The relatively independent square and the diagonal
:label: prop-relative-square-and-diagonal

Let $\mu$, $\pi\colon X\to Z$, and $\varrho$ be as in {prf:ref}`def-fibre-measures`, and let $\mu(X)=1$. Let $\omega=\mu\otimes_Z\mu$ be the
relatively independent square of $\mu$ over $\pi$, and let $\Delta=\{(x,x):x\in X\}$.

1. $\displaystyle\omega(\Delta)=\int\mu_{\pi(x)}(\{x\})\,d\mu(x)$.
1. We have $\omega(\Delta)=1$ if and only if $\pi$ is injective on a conull set.
1. Let a group $G$ act by measurable maps on $X$ and on $Z$, let the action on $X$ be ergodic for $\mu$, and let $\pi$ be a factor map to
   the action on $Z$, for the measure $\varrho$. Then $\omega(\Delta)=0$, or $\omega(\Delta)=\frac1n$ for an integer $n\geq1$. In the first
   case almost no fibre measure $\mu_z$ has an atom, and in the second case almost every fibre measure is the uniform distribution on a set
   with $n$ elements.
:::

:::{prf:proof}
(1) The set $\Delta$ is measurable ({prf:ref}`thm-measurable-diagonal`), since $X$ is countably separated
({prf:ref}`prop-countably-generated`). By the definition of $\omega$ and of the product measure
$\omega(\Delta)=\int\int\mu_z(\{x\})\,d\mu_z(x)\,d\varrho(z)$. For almost every $z$ we have $\pi(x)=z$ for $\mu_z$-almost every $x$, and so
the inner integral is $\int\mu_{\pi(x)}(\{x\})\,d\mu_z(x)$. The function $x\mapsto\mu_{\pi(x)}(\{x\})$ is measurable by
{prf:ref}`lem-integrals-against-a-kernel`(1), applied to the kernel $x\mapsto\mu_{\pi(x)}$ from $X$ to $X$ and to $\Delta$. Since
$\mu=\int\mu_z\,d\varrho(z)$, the claim follows from {prf:ref}`prop-composition-of-kernels`(4).

(2) The integrand in (1) is at most $1$. So $\omega(\Delta)=1$ if and only if the set $X_1=\{x\in X:\mu_{\pi(x)}(\{x\})=1\}$ is conull. The
map $\pi$ is injective on $X_1$: if $x,x'\in X_1$ and $\pi(x)=\pi(x')=z$, then $\mu_z(\{x\})=\mu_z(\{x'\})=1$, and hence $x=x'$. Conversely
let $\pi$ be injective on a conull measurable set $X_2$. For almost every $z$ we have $\mu_z(X_2\cap\pi^{-1}(z))=1$. This set has at most
one point, and so $\mu_z$ is a point mass. Therefore the inner integral in the formula for $\omega(\Delta)$ is $1$ for almost every $z$, and
$\omega(\Delta)=1$.

(3) By {prf:ref}`thm-fibres-of-ergodic-extensions` either almost no measure $\mu_z$ has an atom, or almost every measure $\mu_z$ is the
uniform distribution on a set with $n$ elements. A measure on $X$ without atoms gives every point the measure $0$
({prf:ref}`prop-atoms-of-measures`(3)). So the inner integral in the formula for $\omega(\Delta)$ is $0$ in the first case, and it is
$\frac1n$ in the second one.
:::

For monoids (3) fails. For the one-sided Bernoulli shift $T$ with the weights $\frac13$ and $\frac23$, considered as a factor map from $T$
to $T$, the fibre measures are $\frac13\delta_{0z}+\frac23\delta_{1z}$, as is shown after {prf:ref}`thm-fibres-of-ergodic-extensions`. The
inner integral is $\frac19+\frac49$ for almost every $z$, and so the diagonal has the measure $\frac59$.

Let $Z$ be a standard Borel space, and let a semigroup act by measurable maps on $X$ and $Z$ such that the action on $X$ is nonsingular and
$\pi$ is a factor map. Then the condition in (2) says that $\pi$ is an isomorphism modulo null sets
({prf:ref}`thm-factor-maps-of-actions-that-are-isomorphisms`).

% history

A common extension of two extensions of the same factor appears in Furstenberg's paper of 1967 on disjointness, for single maps that
preserve a probability measure and need not be invertible. The paper represents the maps by continuous maps of compact metric spaces and the
factor maps by continuous surjections, and it finds an invariant measure with the right marginals on the fibre product by the theorem of
Hahn and Banach (Lemma I.2, pp. 5–6 of {cite}`Furstenberg1967`). So a common extension exists also where, as in
{prf:ref}`ex-relative-square-over-the-shift`, the relatively independent product is not invariant.

Furstenberg and Katznelson used the relatively independent product in 1978 in their proof of the multiple recurrence theorem for commuting
maps. They call it the fibre product, and with its help they define relatively weakly mixing extensions, for the actions of a countable
commutative group (pp. 276–277 of {cite}`FurstenbergKatznelson1978`). For conditional product measures, in which a measure on a product of
copies of the factor takes the place of the measure on the factor, they refer to Furstenberg's paper of 1977 on the ergodic behaviour of
diagonal measures {cite:p}`Furstenberg1977`, which we have not seen (p. 279 of {cite}`FurstenbergKatznelson1978`). The article of
Furstenberg, Katznelson, and Ornstein on the theorem of Szemerédi has the relatively independent square of an invertible map that preserves
a probability measure (p. 542 of {cite}`FurstenbergKatznelsonOrnstein1982`).

Furstenberg's book of 1981 has a section on relative products, for probability measures on compact metric spaces (Chapter 5, Section 5, pp.
110–115 of {cite}`Furstenberg1981`). It contains the formula for the integral of a product of two square integrable functions, which
characterises the measure (Proposition 5.10), the agreement of the two maps to the factor (Proposition 5.11), the fibre measures
(Proposition 5.12), the associative law, the independence of the choice of isomorphic spaces (Proposition 5.13), and the invariance under a
commutative group (Proposition 5.14). It also explains that the events of the two spaces become independent conditioned upon the factor. In
the theory of joinings the measure is called the relatively independent joining over the common factor (Section 3.1 of
{cite}`delaRue2006Introduction`) (pp. 41–42 of {cite}`HostKra2018`). The examples over a point and over the whole space are in these two
works (Section 3.2 of {cite}`delaRue2006Introduction`) (p. 42 of {cite}`HostKra2018`). Glasner's book of 2003 defines the relatively
independent joining for the ergodic actions of countable groups, and calls it easy to check that it is a joining, that is, that it has the
right marginals and is invariant (Examples 6.3, pp. 126–127 of {cite}`Glasner2003`). Glasner, Host, and Rudolph consider two ergodic
joinings of invertible ergodic maps of $X$ and $Y$, form their relatively independent product over $Y$, and take its image in $X\times X$.
They prove that the diagonal has positive measure for this image if and only if the two joinings are equal and their fibre measures over $Y$
are uniform distributions on $r$ points, and that this measure is then $\frac1r$ (Lemma 1, p. 134 of {cite}`GlasnerHostRudolph1992`).
Glasner's book proves the same for the ergodic joinings of ergodic actions of countable groups (Lemma 6.20, pp. 139–140 of
{cite}`Glasner2003`). {prf:ref}`prop-relative-square-and-diagonal`(3) is the corresponding statement for extensions.

% formalisation-note

The formalisation links on this page point to Tau Ceti, to the directory `TauCeti/Dynamics/Ergodic/Action/Factor`, with one exception. The
definition, the marginals, the fibre measures, and the invariance are in `RelativeProduct.lean`. The integrals and the independence of the
choice of the measures on the fibres are in `RelativeProduct/Integral.lean`, the maps over the base are in
`RelativeProduct/Functoriality.lean`, and the associative law is in `RelativeProduct/Assoc.lean`. The example of the shift is in
`TauCeti/Examples/Dynamics/Ergodic/RelativeProductShift.lean`, and that the shift preserves the measure is in
`TauCeti/Examples/Dynamics/Ergodic/MeasureEntropy/Bernoulli.lean`. All these files are by the Tau Ceti contributors. In the names of the
declarations the relatively independent product is called the relatively independent joining, also for finite measures and without an
action. The file `RelativeProduct.lean` also has the measure on the fibre product as a space of its own. The link of the theorem on
conditional independence points to a general criterion of Mathlib, in `Mathlib/Probability/Independence/Conditional.lean` (by Rémy Degenne),
and the theorem itself is not formalised there. The corollary on square integrable functions and the proposition on the diagonal have no
links here.
