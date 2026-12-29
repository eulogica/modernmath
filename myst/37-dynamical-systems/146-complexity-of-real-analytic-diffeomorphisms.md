(sec-complexity-of-real-analytic-diffeomorphisms)=
# Isomorphism and Kakutani equivalence of real-analytic diffeomorphisms

Two diffeomorphisms of a torus that preserve the volume are isomorphic if a measurable change of variables, which also preserves the volume,
takes one to the other up to a set of measure zero. For example, the map $(x_1,x_2)\mapsto(2x_1+x_2,\,x_1+x_2)$ of the two-dimensional torus
is isomorphic to its inverse, and $(x_1,x_2)\mapsto(x_2,-x_1)$ is a change of variables. In some classes of maps a number decides whether
two of them are isomorphic. For the maps of this page no number does this if it is to depend on the map in a Borel way. Consider the
real-analytic diffeomorphisms of the five-dimensional torus that have the Kolmogorov property and the entropy of the first map above, and
that can be deformed into the product of this map with the identity of the three-dimensional torus. The pairs of isomorphic maps of this
kind do not even form a Borel set, that is, one cannot describe them by repeated countable unions, countable intersections, and complements,
starting from open conditions on the two maps. The same holds for Kakutani equivalence, a weaker relation, for which one compares only the
returns of the two maps to sets of positive measure.

This page contains, as its main results, the theorem that isomorphism and Kakutani equivalence are complete analytic relations on two
classes of real-analytic diffeomorphisms of the five-dimensional torus, K-automorphisms of one entropy and mixing maps of entropy zero, each
in one isotopy class ({prf:ref}`thm-complexity-for-analytic-diffeomorphisms-of-the-five-torus`); the same statement for the diffeomorphisms
whose lifts extend to a complex strip of a given width ({prf:ref}`cor-complexity-for-lifts-to-a-strip`); and the theorem that isomorphism,
and isomorphism up to a time change, are complete analytic relations between the flows of ergodic, real-analytic, and divergence-free vector
fields on the three-dimensional torus ({prf:ref}`thm-complexity-for-analytic-flows-on-the-three-torus`).

It also contains the definition of the two classes ({prf:ref}`def-kolmogorov-and-mixing-classes-on-the-five-torus`); the theorem that they
are Borel sets ({prf:ref}`thm-borel-classes-of-analytic-diffeomorphisms`); a general lemma on the pairs of isomorphic and of Kakutani
equivalent elements of a Borel class ({prf:ref}`lem-pairs-in-a-borel-class`); the symmetry of the skew products over the cat map
({prf:ref}`lem-skew-products-over-the-cat-map-and-their-inverses`); the families of diffeomorphisms attached to trees on which all lower
bounds rest ({prf:ref}`prop-families-of-diffeomorphisms-attached-to-trees`); the consequences for larger classes and for complete invariants
({prf:ref}`cor-larger-classes-and-complete-invariants`); the corresponding statement on the two-dimensional torus
({prf:ref}`prop-complexity-for-analytic-diffeomorphisms-of-the-two-torus`); a remark on other classes
({prf:ref}`rem-earlier-anticlassification-results`); the statement that the ergodic fields form a Borel set
({prf:ref}`lem-borel-space-of-ergodic-analytic-fields`); and the statement that the two relations between flows are analytic
({prf:ref}`prop-isomorphism-of-flows-of-fields-is-analytic`).

**Conventions.** Here $\mathbb{N}=\{0,1,2,\dots\}$, $\pi$ is the projection $\mathbb{R}^d\to\mathbb{T}^d$, and $\lambda$ is the Haar
probability measure on each of the tori $\mathbb{T}^d$. The group $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$ of the smooth
diffeomorphisms that preserve $\lambda$ carries the $C^\infty$ topology, for which it is a Polish group
({prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(1)), and $\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$ is the
subgroup of the real-analytic ones. The space $\mathcal{A}_\rho(\mathbb{T}^d)$ of the elements of
$\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$ whose lifts, and those of their inverses, extend to the closed strip of width $\rho$ is
that of {prf:ref}`def-diffeomorphisms-with-lifts-to-a-strip`. Isomorphic, for maps and for flows, means isomorphic modulo null sets.
Ergodic, mixing, and similar words refer to $\lambda$, and so does the entropy $h_\lambda$. Two elements of $\operatorname{Aut}(X,\mu)$ are
isomorphic, or Kakutani equivalent, if maps that represent them are, as on [](#sec-borel-and-analytic-classes-of-automorphisms). The spaces
$\mathrm{Tr}$ of all trees on $\mathbb{N}$ and $\mathrm{Tr}_\infty$ of the trees of unbounded height are those of
{prf:ref}`def-space-of-trees`. A set of the class $\boldsymbol{\Sigma}^1_1$ is an analytic set, and a $\boldsymbol{\Sigma}^1_1$-complete set
is also called a complete analytic set. The classes $G_\delta$, $F_\sigma$, and $F_{\sigma\delta}$ consist of the countable intersections of
open sets, the countable unions of closed sets, and the countable intersections of $F_\sigma$ sets.

(sec-cra-borel-classes)=
## Borel classes of diffeomorphisms

:::{prf:definition} Two classes of diffeomorphisms of the five-dimensional torus
:label: def-kolmogorov-and-mixing-classes-on-the-five-torus

Let $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$, and let $h=\log\frac{3+\sqrt5}2$.

1. The class $\mathcal{K}$ consists of the $f\in\operatorname{Diff}^\omega(\mathbb{T}^5,\lambda)$ that are K-automorphisms for $\lambda$
   with $h_\lambda(f)=h$ and are isotopic in $\operatorname{Diff}^\omega(\mathbb{T}^5,\lambda)$ to the map
   $T_A\times\mathrm{id}\colon\mathbb{T}^2\times\mathbb{T}^3\to\mathbb{T}^2\times\mathbb{T}^3$.
1. The class $\mathcal{M}$ consists of the $f\in\operatorname{Diff}^\omega(\mathbb{T}^5,\lambda)$ that are mixing for $\lambda$ with
   $h_\lambda(f)=0$ and are isotopic in $\operatorname{Diff}^\omega(\mathbb{T}^5,\lambda)$ to the identity.
:::

By {prf:ref}`thm-isotopy-classes-of-real-analytic-diffeomorphisms`(4) it makes no difference here whether the isotopies consist of
real-analytic diffeomorphisms that preserve $\lambda$ or of arbitrary smooth diffeomorphisms of $\mathbb{T}^5$. The number $h$ is the
entropy of the cat map $T_A$ ({prf:ref}`thm-haar-entropy-of-toral-endomorphisms`), and so it is also that of $T_A\times\mathrm{id}$, which
is not ergodic. All elements of $\mathcal{K}$ and of $\mathcal{M}$ are ergodic ({prf:ref}`thm-kolmogorov-automorphisms-are-mixing` and
{prf:ref}`thm-mixing-implies-ergodicity`).

:::{prf:theorem} Borel classes of diffeomorphisms
:label: thm-borel-classes-of-analytic-diffeomorphisms

Let $d\geq1$, and let $\mathcal{D}$ be one of the following sets: the group $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$, the group
$\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$, or an isotopy class in $\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$.

1. Let $\mathcal{E}$ be a Borel subset of $\operatorname{Aut}(\mathbb{T}^d,\lambda)$. The set of the $f\in\mathcal{D}$ whose class modulo
   null sets belongs to $\mathcal{E}$ is a Borel subset of $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$.
1. The $f\in\mathcal{D}$ that are ergodic, weakly mixing, mixing, or K-automorphisms, respectively, form $F_{\sigma\delta}$ subsets of
   $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$. For every $a\in[0,\infty]$ the same holds for the $f\in\mathcal{D}$ with
   $h_\lambda(f)=a$.
1. The classes $\mathcal{K}$ and $\mathcal{M}$ are $F_{\sigma\delta}$ subsets of $\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$. In
   particular they are Borel sets.
:::

:::{prf:proof}
Let $j\colon\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)\to\operatorname{Aut}(\mathbb{T}^d,\lambda)$ be the map that takes a
diffeomorphism to its class. It is continuous ({prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(2)). The group
$\operatorname{Diff}^\omega(\mathbb{T}^d,\lambda)$ and every isotopy class in it are $\sigma$-compact subsets of
$\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$ ({prf:ref}`prop-real-analytic-diffeomorphisms-form-a-borel-set`(3) and
{prf:ref}`thm-isotopy-classes-of-real-analytic-diffeomorphisms`(5)). So $\mathcal{D}$ is an $F_\sigma$ set in each of the three cases.

(1) The set in question is $\mathcal{D}\cap j^{-1}(\mathcal{E})$.

(2) In a metrizable space every closed set is a $G_\delta$ set, so every open set is an $F_\sigma$ set, and every $G_\delta$ set is an
$F_{\sigma\delta}$ set. The $F_\sigma$ sets are $F_{\sigma\delta}$ sets as well, and the intersection of two $F_{\sigma\delta}$ sets is one.
The preimage of an $F_{\sigma\delta}$ set under a continuous map is an $F_{\sigma\delta}$ set. So it is enough that the corresponding
subsets of $\operatorname{Aut}(\mathbb{T}^d,\lambda)$ are $F_{\sigma\delta}$ sets. This is
{prf:ref}`prop-ergodic-automorphisms-form-a-gdelta-set`(2) for the ergodic automorphisms,
{prf:ref}`prop-mixing-automorphisms-form-a-borel-set`(1) and (2) for the weakly mixing and the mixing ones,
{prf:ref}`thm-kolmogorov-automorphisms-form-a-borel-set`(2) for the K-automorphisms, and {prf:ref}`prop-entropy-is-a-borel-function`(3) for
the automorphisms of entropy $a$.

(3) The class $\mathcal{K}$ is the intersection of two of the sets in (2) for $d=5$, the K-automorphisms and the maps of entropy $h$, where
$\mathcal{D}$ is the isotopy class of $T_A\times\mathrm{id}$. The class $\mathcal{M}$ is the intersection of the mixing maps and of the maps
of entropy $0$, where $\mathcal{D}$ is the isotopy class of the identity.
:::

(sec-cra-pairs)=
## Pairs in a Borel class

The proofs of all theorems of this page have the same form. The upper bound, that the set of pairs is analytic, holds in every Borel class
of ergodic maps. The lower bound comes from a pair of maps that are defined on the space of trees and have values in the class. The
following lemma separates these two parts from the construction of the maps.

:::{prf:lemma} Pairs in a Borel class
:label: lem-pairs-in-a-borel-class

Let $(X,\mu)$ be a standard probability space, let $G$ be a Polish space, and let $j\colon G\to\operatorname{Aut}(X,\mu)$ be a Borel map.
Let $\mathcal{C}\subseteq G$ be a Borel set such that $j(f)$ is ergodic for every $f\in\mathcal{C}$. Let $\mathcal{I}$ and $\mathcal{Q}$ be
the sets of the pairs $(f,g)\in\mathcal{C}\times\mathcal{C}$ for which $j(f)$ and $j(g)$ are isomorphic and Kakutani equivalent,
respectively. Let $\mathcal{I}^*$ and $\mathcal{Q}^*$ be the sets of the $f\in\mathcal{C}$ for which $j(f)$ and $j(f)^{-1}$ are isomorphic
and Kakutani equivalent, respectively.

1. We have $\mathcal{I}\subseteq\mathcal{Q}$ and $\mathcal{I}^*\subseteq\mathcal{Q}^*$. The sets $\mathcal{I}$ and $\mathcal{Q}$ are
   analytic subsets of $G\times G$, and $\mathcal{I}^*$ and $\mathcal{Q}^*$ are analytic subsets of $G$.
1. Let $S$ be one of the spaces $\mathrm{Tr}$ and $\mathrm{Tr}_\infty$, and let $P^+,P^-\colon S\to G$ be Borel maps with values in
   $\mathcal{C}$ such that the following holds for every $\mathcal{T}\in S$: if $\mathcal{T}$ has an infinite branch, then
   $(P^+(\mathcal{T}),P^-(\mathcal{T}))\in\mathcal{I}$, and if $(P^+(\mathcal{T}),P^-(\mathcal{T}))\in\mathcal{Q}$, then $\mathcal{T}$ has
   an infinite branch. Then every set $\mathcal{R}$ with $\mathcal{I}\subseteq\mathcal{R}\subseteq\mathcal{Q}$ is
   $\boldsymbol{\Sigma}^1_1$-hard, and it is not a Borel subset of $G\times G$. In particular $\mathcal{I}$ and $\mathcal{Q}$ are
   $\boldsymbol{\Sigma}^1_1$-complete.
1. Let $S$ be as in (2), and let $P\colon S\to G$ be a Borel map with values in $\mathcal{C}$ such that the following holds for every
   $\mathcal{T}\in S$: if $\mathcal{T}$ has an infinite branch, then $P(\mathcal{T})\in\mathcal{I}^*$, and if
   $P(\mathcal{T})\in\mathcal{Q}^*$, then $\mathcal{T}$ has an infinite branch. Then $\mathcal{I}^*$ and $\mathcal{Q}^*$ are
   $\boldsymbol{\Sigma}^1_1$-complete, and they are not Borel subsets of $G$.
:::

:::{prf:proof}
(1) The elements of $\operatorname{Aut}(X,\mu)$ are represented by bijective maps $X\to X$ that are measurable together with their inverses
({prf:ref}`prop-automorphisms-are-given-by-borel-isomorphisms`), and isomorphic ergodic maps of this kind are Kakutani equivalent
({prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(3)). The inverse of an ergodic map of this kind is ergodic, since it has the same
almost invariant sets. So $\mathcal{I}\subseteq\mathcal{Q}$ and $\mathcal{I}^*\subseteq\mathcal{Q}^*$. Let $\mathcal{I}_0$ and
$\mathcal{Q}_0$ be the sets of the pairs of isomorphic elements of $\operatorname{Aut}(X,\mu)$ and of the pairs of Kakutani equivalent
ergodic elements of $\operatorname{Aut}(X,\mu)$. They are analytic subsets of $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)$
({prf:ref}`prop-isomorphism-of-automorphisms-is-analytic`(1) and {prf:ref}`thm-kakutani-equivalence-is-analytic`(1)). The maps
$(f,g)\mapsto(j(f),j(g))$ and $f\mapsto(j(f),j(f)^{-1})$ from $G\times G$ and from $G$ to
$\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)$ are Borel, because the inversion is continuous
({prf:ref}`thm-automorphism-group-is-polish`(2)). The set $\mathcal{I}$ is the intersection of $\mathcal{C}\times\mathcal{C}$ with the
preimage of $\mathcal{I}_0$ under the first map, and $\mathcal{I}^*$ is the intersection of $\mathcal{C}$ with the preimage of
$\mathcal{I}_0$ under the second one. The sets $\mathcal{Q}$ and $\mathcal{Q}^*$ are obtained from $\mathcal{Q}_0$ in the same way. So these
sets are analytic by {prf:ref}`prop-analytic-closure`.

(2) The map $f\colon S\to G\times G$, $f(\mathcal{T})=(P^+(\mathcal{T}),P^-(\mathcal{T}))$, is Borel. If $\mathcal{T}$ has an infinite
branch, then $f(\mathcal{T})\in\mathcal{I}\subseteq\mathcal{R}$. If $f(\mathcal{T})\in\mathcal{R}$, then $f(\mathcal{T})\in\mathcal{Q}$, and
$\mathcal{T}$ has an infinite branch. So {prf:ref}`cor-sets-to-which-ill-founded-trees-reduce` shows that $\mathcal{R}$ is
$\boldsymbol{\Sigma}^1_1$-hard and not Borel. By (1) we may take $\mathcal{R}=\mathcal{I}$ and $\mathcal{R}=\mathcal{Q}$, and these sets are
analytic.

(3) Since $\mathcal{I}^*\subseteq\mathcal{Q}^*$, a tree $\mathcal{T}\in S$ has an infinite branch if and only if
$P(\mathcal{T})\in\mathcal{I}^*$, and also if and only if $P(\mathcal{T})\in\mathcal{Q}^*$. The two sets are analytic by (1). So the claim
follows from {prf:ref}`cor-sets-to-which-ill-founded-trees-reduce`.
:::

(sec-cra-families)=
## Families of diffeomorphisms attached to trees

The K-automorphisms below are skew products over the cat map. The cat map is isomorphic to its inverse by a rotation of the plane by a right
angle, and this symmetry extends to the skew products if the function is invariant under the rotation.

:::{prf:lemma} Skew products over the cat map and their inverses
:label: lem-skew-products-over-the-cat-map-and-their-inverses

Let $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$, and let $\varphi\colon\mathbb{T}^2\to\mathbb{R}$ be a smooth function with
$\varphi(x_2,-x_1)=\varphi(x_1,x_2)$ for all $(x_1,x_2)\in\mathbb{T}^2$. Let $m\geq1$, let $I$ be a suspension path of
$T\in\operatorname{Diff}^\infty(\mathbb{T}^m)$, let $L^+$ be the suspension flow of $T$ along $I$, and let $L^-$ be the suspension flow of
$T^{-1}$ along the path $r\mapsto I(-r)$. Let

$$
P^\pm(x,w)=\bigl(T_A(x),L^\pm_{\varphi(x)}(w)\bigr)\qquad(x\in\mathbb{T}^2,\ w\in\mathbb{T}^{m+1}).
$$

Let $\varrho(u,s)=(u,-s)$ for $u\in\mathbb{T}^m$ and $s\in\mathbb{T}$, and let

$$
\Theta(x_1,x_2,w)=\bigl(x_2,\,-x_1,\,\varrho(L^-_{\varphi(x_1,x_2)}(w))\bigr)\qquad((x_1,x_2)\in\mathbb{T}^2,\ w\in\mathbb{T}^{m+1}).
$$

Then $\Theta\in\operatorname{Diff}^\infty(\mathbb{T}^{m+3})$ and $P^-=\Theta^{-1}\circ(P^+)^{-1}\circ\Theta$. If $I$ preserves $\lambda$,
then so does $\Theta$, and $P^-$ and $(P^+)^{-1}$ are isomorphic. If $\varphi$ and $I$ are real-analytic, then
$\Theta\in\operatorname{Diff}^\omega(\mathbb{T}^{m+3})$.
:::

:::{prf:proof}
Let $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, so that $T_J(x_1,x_2)=(x_2,-x_1)$ and $\varphi\circ T_J=\varphi$. Since
$A^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$, we have

$$
A^{-1}J=\begin{pmatrix}1&1\\-2&-1\end{pmatrix}=JA .
$$

By {prf:ref}`prop-reversal-of-a-suspension-path`(2) $L^-_t=\varrho\circ L^+_{-t}\circ\varrho$ for all $t\in\mathbb{R}$. Since
$\varrho\circ\varrho=\mathrm{id}$, this means that $\varrho\circ L^-_t=L^+_{-t}\circ\varrho$. So

$$
\Theta(x,w)=\bigl(T_J(x),\varrho(L^-_{\varphi(x)}(w))\bigr)=\bigl(T_J(x),L^+_{-\varphi(x)}(\varrho(w))\bigr)
$$

for $x\in\mathbb{T}^2$ and $w\in\mathbb{T}^{m+1}$. The map $\Theta$ is the composition of the map $(x,w)\mapsto(x,L^-_{\varphi(x)}(w))$ and
the toral automorphism $T_J\times\varrho$. The path $r\mapsto I(-r)$ is a suspension path of $T^{-1}$, and it preserves $\lambda$ or is
real-analytic if $I$ has this property ({prf:ref}`prop-reversal-of-a-suspension-path`(1)). So by
{prf:ref}`prop-real-analytic-skew-products-over-toral-automorphisms`(1) and (2), for the identity matrix, the first map belongs to
$\operatorname{Diff}^\infty(\mathbb{T}^{m+3})$, it preserves $\lambda$ if $I$ does, and it is a real-analytic diffeomorphism if $\varphi$
and $I$ are real-analytic. The toral automorphism $T_J\times\varrho$ is a real-analytic diffeomorphism that preserves $\lambda$
({prf:ref}`prop-toral-automorphisms` and {prf:ref}`thm-toral-endomorphisms-and-haar-measure`). The real-analytic diffeomorphisms form a
group ({prf:ref}`prop-real-analytic-diffeomorphisms-form-a-borel-set`(1)). So $\Theta$ has the stated properties.

By {prf:ref}`prop-real-analytic-skew-products-over-toral-automorphisms`(1)
$(P^+)^{-1}(y,w)=\bigl(T_A^{-1}(y),L^+_{-\varphi(T_A^{-1}(y))}(w)\bigr)$. We have $T_A^{-1}\circ T_J=T_J\circ T_A$ and $\varphi\circ
T_J\circ T_A=\varphi\circ T_A$. Therefore

$$
\begin{aligned}
(P^+)^{-1}(\Theta(x,w))
&=\bigl(T_A^{-1}(T_J(x)),\,L^+_{-\varphi(T_A^{-1}(T_J(x)))}(L^+_{-\varphi(x)}(\varrho(w)))\bigr)\\
&=\bigl(T_J(T_A(x)),\,L^+_{-\varphi(T_A(x))-\varphi(x)}(\varrho(w))\bigr),\\
\Theta(P^-(x,w))
&=\bigl(T_J(T_A(x)),\,L^+_{-\varphi(T_A(x))}(\varrho(L^-_{\varphi(x)}(w)))\bigr)\\
&=\bigl(T_J(T_A(x)),\,L^+_{-\varphi(T_A(x))-\varphi(x)}(\varrho(w))\bigr).
\end{aligned}
$$

So $(P^+)^{-1}\circ\Theta=\Theta\circ P^-$. If $\Theta$ preserves $\lambda$, it is an isomorphism from $P^-$ to $(P^+)^{-1}$.
:::

The following proposition collects the constructions of [](#sec-real-analytic-circular-systems),
[](#sec-kolmogorov-skew-products-over-toral-automorphisms), and [](#sec-mixing-special-flows-over-torus-translations). All three families
come from the same diffeomorphisms of the two-dimensional torus.

:::{prf:proposition} Families of diffeomorphisms attached to trees
:label: prop-families-of-diffeomorphisms-attached-to-trees

There are a number $\rho_0>0$, a map $\mathcal{T}\mapsto T_{\mathcal{T}}$ from $\mathrm{Tr}$ to
$\operatorname{Diff}^\omega(\mathbb{T}^2,\lambda)$, and maps $\mathcal{T}\mapsto P^+_{\mathcal{T}}$, $\mathcal{T}\mapsto P^-_{\mathcal{T}}$,
$\mathcal{T}\mapsto Q^+_{\mathcal{T}}$, and $\mathcal{T}\mapsto Q^-_{\mathcal{T}}$ from $\mathrm{Tr}$ to
$\operatorname{Diff}^\omega(\mathbb{T}^5,\lambda)$ with the following properties.

1. For every $\mathcal{T}\in\mathrm{Tr}$ the diffeomorphism $T_{\mathcal{T}}$ is isotopic to the identity in
   $\operatorname{Diff}^\omega(\mathbb{T}^2,\lambda)$, it is ergodic, and $h_\lambda(T_{\mathcal{T}})=0$. Moreover
   $P^+_{\mathcal{T}},P^-_{\mathcal{T}}\in\mathcal{K}$ and $Q^+_{\mathcal{T}},Q^-_{\mathcal{T}}\in\mathcal{M}$.
1. For every $\rho>0$ the map $\mathcal{T}\mapsto T_{\mathcal{T}}$ is a continuous map from $\mathrm{Tr}$ to
   $\mathcal{A}_\rho(\mathbb{T}^2)$, and $\mathcal{T}\mapsto P^+_{\mathcal{T}}$ and $\mathcal{T}\mapsto P^-_{\mathcal{T}}$ are continuous
   maps from $\mathrm{Tr}$ to $\mathcal{A}_\rho(\mathbb{T}^5)$. For $0<\rho\leq\rho_0$ the maps $\mathcal{T}\mapsto Q^+_{\mathcal{T}}$ and
   $\mathcal{T}\mapsto Q^-_{\mathcal{T}}$ are continuous maps from $\mathrm{Tr}$ to $\mathcal{A}_\rho(\mathbb{T}^5)$. In particular the five
   maps are continuous for the $C^\infty$ topology.
1. Let $\mathcal{T}\in\mathrm{Tr}$, and let $(f,g)$ be one of the pairs

   $$
     (T_{\mathcal{T}},T_{\mathcal{T}}^{-1}),\quad(P^+_{\mathcal{T}},P^-_{\mathcal{T}}),\quad(P^+_{\mathcal{T}},(P^+_{\mathcal{T}})^{-1}),\quad
     (Q^+_{\mathcal{T}},Q^-_{\mathcal{T}}),\quad(Q^+_{\mathcal{T}},(Q^+_{\mathcal{T}})^{-1}).
   $$

   The following are equivalent: (a) the tree $\mathcal{T}$ has an infinite branch; (b) $f$ and $g$ are isomorphic; (c) $f$ and $g$ are
   Kakutani equivalent.
:::

:::{prf:proof}
It is enough to find such maps on $\mathrm{Tr}_\infty$. For by {prf:ref}`cor-trees-of-unbounded-height-with-a-branch` there is a continuous
map $\Phi\colon\mathrm{Tr}\to\mathrm{Tr}_\infty$ such that $\mathcal{T}$ has an infinite branch if and only if $\Phi(\mathcal{T})$ has one,
and the compositions with $\Phi$ of maps on $\mathrm{Tr}_\infty$ with the three properties have them on $\mathrm{Tr}$.

*The data.* Choose parameters $(p_n)$, $(b_n)$, $(R_n)$, and $(e_n)$ of word systems. The conditions {eq}`eq-parameters-of-word-systems`
define $b_n$ by the numbers before it and are lower bounds for $p_n$, $R_n$, and $e_n$ by numbers that are determined before them. So such
parameters exist. Assign word systems to the trees in $\mathrm{Tr}_\infty$ by {prf:ref}`thm-word-systems-of-trees-exist`, fix two spacers,
and let $M_n=0$ for all $n$. By {prf:ref}`lem-interlaced-continued-fractions`(1) there is a pair $\alpha$ that is interlaced along a sparse
sequence. Let $\tau=\frac14$. We take two decorations: the two-sided Bernoulli shift on $\{0,1\}^{\mathbb{Z}}$ whose base gives the measure
$\frac12$ to both points, with $\beta(z)=z_0$, and the decoration of {prf:ref}`prop-return-map-of-the-mixing-flow` for $\alpha$ and $\tau$.
Both are admissible ({prf:ref}`prop-examples-of-admissible-decorations`(2) and {prf:ref}`prop-return-map-of-the-mixing-flow`(3)), and so all
powers $V^q$ with $q\geq1$ of their maps $V$ are ergodic. For these data {prf:ref}`thm-analytic-interpolation-of-circular-systems` assigns
to every $\mathcal{T}\in\mathrm{Tr}_\infty$ an entire family of lifts $(\Phi^{\mathcal{T}},\Psi^{\mathcal{T}})$ with the diffeomorphisms
$f^{\mathcal{T}}_r$ and $T_{\mathcal{T}}=f^{\mathcal{T}}_1$. For these families let $P^\pm_{\mathcal{T}}$ be the diffeomorphisms of
{prf:ref}`cor-analytic-kolmogorov-diffeomorphisms-of-a-tree` with $\varepsilon=\frac14$, and let $Q^\pm_{\mathcal{T}}$ be the
diffeomorphisms $P^{\mathcal{T},\pm}_\tau$ of {prf:ref}`cor-analytic-mixing-diffeomorphisms-of-a-tree`. Let $\rho_0$ be the number in item
(4) of the latter.

(1) The diffeomorphisms $f^{\mathcal{T}}_r$ with $r\in\mathbb{R}$ belong to $\operatorname{Diff}^\omega(\mathbb{T}^2,\lambda)$, and
$r\mapsto f^{\mathcal{T}}_r$ is a smooth map in the sense of a suspension path with $f^{\mathcal{T}}_0=\mathrm{id}$
({prf:ref}`thm-analytic-interpolation-of-circular-systems`(2)). So its restriction to $[0,1]$ is an isotopy in
$\operatorname{Diff}^\omega(\mathbb{T}^2,\lambda)$ from the identity to $T_{\mathcal{T}}$
({prf:ref}`prop-isotopies-and-isotopy-classes`(1)). The other claims on $T_{\mathcal{T}}$ are
{prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`(1). The claims on $P^\pm_{\mathcal{T}}$ and $Q^\pm_{\mathcal{T}}$ are
{prf:ref}`cor-analytic-kolmogorov-diffeomorphisms-of-a-tree`(1) and (2) and {prf:ref}`cor-analytic-mixing-diffeomorphisms-of-a-tree`(1).

(2) For $Q^\pm_{\mathcal{T}}$ this is {prf:ref}`cor-analytic-mixing-diffeomorphisms-of-a-tree`(4). For the other maps let $d=2$ and $B=1$,
or $d=5$ and $B=A\oplus1_3$. In the first case let $F_{\mathcal{T}}=\Phi^{\mathcal{T}}(1,\cdot)$ and
$G_{\mathcal{T}}=\Psi^{\mathcal{T}}(1,\cdot)$, and in the second case let $(F_{\mathcal{T}},G_{\mathcal{T}})$ be one of the pairs
$(F^\pm_{\mathcal{T}},G^\pm_{\mathcal{T}})$ of {prf:ref}`cor-analytic-kolmogorov-diffeomorphisms-of-a-tree`(4). These are entire families of
lifts without parameters and with the matrix $B$. So $F_{\mathcal{T}}$ and $G_{\mathcal{T}}$ extend lifts of $f_{\mathcal{T}}$ and of
$f_{\mathcal{T}}^{-1}$ to entire functions, where $f_{\mathcal{T}}$ is $T_{\mathcal{T}}$, $P^+_{\mathcal{T}}$, or $P^-_{\mathcal{T}}$. The
functions $u_{\mathcal{T}}(z)=F_{\mathcal{T}}(z)-Bz$ and $v_{\mathcal{T}}(z)=G_{\mathcal{T}}(z)-B^{-1}z$ are entire and
$\mathbb{Z}^d$-periodic, and they have values in $\mathbb{R}^d$ on $\mathbb{R}^d$. So $f_{\mathcal{T}}\in\mathcal{A}_\rho(\mathbb{T}^d)$ for
every $\rho>0$. Let $\mathcal{T}_k\to\mathcal{T}$ in $\mathrm{Tr}_\infty$. By {prf:ref}`thm-analytic-interpolation-of-circular-systems`(5)
and {prf:ref}`cor-analytic-kolmogorov-diffeomorphisms-of-a-tree`(4) $F_{\mathcal{T}_k}\to F_{\mathcal{T}}$ and $G_{\mathcal{T}_k}\to
G_{\mathcal{T}}$ uniformly on $\{z\in\mathbb{C}^d:|\operatorname{Im}z_i|\leq\rho\text{ for all }i\}$. All the maps $f_{\mathcal{T}_k}$ and
$f_{\mathcal{T}}$ have the matrix $B$, and so

$$
d_\rho(f_{\mathcal{T}_k},f_{\mathcal{T}})\leq\sup_{|\operatorname{Im}z_i|\leq\rho}|u_{\mathcal{T}_k}(z)-u_{\mathcal{T}}(z)|
+\sup_{|\operatorname{Im}z_i|\leq\rho}|v_{\mathcal{T}_k}(z)-v_{\mathcal{T}}(z)|\to0 .
$$

Since $\mathrm{Tr}_\infty$ is metrizable ({prf:ref}`prop-properties-of-the-space-of-trees`(3)), the maps are continuous. The last claim in
(2) holds because the inclusion of $\mathcal{A}_\rho(\mathbb{T}^d)$ in $\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$ is continuous
({prf:ref}`prop-diffeomorphisms-with-lifts-to-a-strip`(2)).

(3) For the first, the second, and the fourth pair this is {prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`(2),
{prf:ref}`cor-analytic-kolmogorov-diffeomorphisms-of-a-tree`(3), and {prf:ref}`cor-analytic-mixing-diffeomorphisms-of-a-tree`(3), which also
contains the assertion on the fifth pair. For the third pair let $\varphi(x)=\frac h{\log2}+\frac14(\cos2\pi x_1+\cos2\pi x_2)$. This
function satisfies $\varphi(x_2,-x_1)=\varphi(x_1,x_2)$. So by {prf:ref}`lem-skew-products-over-the-cat-map-and-their-inverses`, with $m=2$
and with the path $r\mapsto f^{\mathcal{T}}_r$ of $T_{\mathcal{T}}$, the maps $P^-_{\mathcal{T}}$ and $(P^+_{\mathcal{T}})^{-1}$ are
isomorphic. They are ergodic ({prf:ref}`thm-kolmogorov-automorphisms-are-mixing` and {prf:ref}`thm-mixing-implies-ergodicity`), and so they
are also Kakutani equivalent ({prf:ref}`lem-inverses-and-products-of-isomorphic-maps`(3)). Isomorphism is an equivalence relation on
$\operatorname{Aut}(\mathbb{T}^5,\lambda)$, because it is conjugacy in this group ({prf:ref}`prop-conjugation-of-automorphisms`(2)), and
Kakutani equivalence is an equivalence relation between ergodic maps ({prf:ref}`prop-kakutani-equivalence-is-an-equivalence-relation`). So
$P^+_{\mathcal{T}}$ is isomorphic, or Kakutani equivalent, to $(P^+_{\mathcal{T}})^{-1}$ if and only if it is so to $P^-_{\mathcal{T}}$, and
the assertion follows from that on the second pair.
:::

(sec-cra-five-torus)=
## The five-dimensional torus

:::{prf:theorem} Complexity for real-analytic diffeomorphisms of the five-dimensional
torus
:label: thm-complexity-for-analytic-diffeomorphisms-of-the-five-torus

Let $\mathcal{C}$ be one of the classes $\mathcal{K}$ and $\mathcal{M}$ of {prf:ref}`def-kolmogorov-and-mixing-classes-on-the-five-torus`.

1. There are continuous maps $\mathcal{T}\mapsto P^+_{\mathcal{T}}$ and $\mathcal{T}\mapsto P^-_{\mathcal{T}}$ from $\mathrm{Tr}$ to
   $\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$ with values in $\mathcal{C}$ such that the following are equivalent for every
   $\mathcal{T}\in\mathrm{Tr}$:

   - (a) the tree $\mathcal{T}$ has an infinite branch;
   - (b) $P^+_{\mathcal{T}}$ and $P^-_{\mathcal{T}}$ are isomorphic modulo null sets;
   - (c) $P^+_{\mathcal{T}}$ and $P^-_{\mathcal{T}}$ are Kakutani equivalent.
1. The set of the pairs $(f,g)\in\mathcal{C}\times\mathcal{C}$ for which $f$ and $g$ are isomorphic modulo null sets and the set of the
   pairs $(f,g)\in\mathcal{C}\times\mathcal{C}$ for which $f$ and $g$ are Kakutani equivalent are $\boldsymbol{\Sigma}^1_1$-complete subsets
   of the Polish space $\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)\times\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$. Every set
   that contains the first one and is contained in the second one is $\boldsymbol{\Sigma}^1_1$-hard, and it is not a Borel set.
1. The set of the $f\in\mathcal{C}$ that are isomorphic to $f^{-1}$ modulo null sets and the set of the $f\in\mathcal{C}$ that are Kakutani
   equivalent to $f^{-1}$ are $\boldsymbol{\Sigma}^1_1$-complete subsets of $\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$, and they are
   not Borel sets.
:::

:::{prf:proof}
(1) If $\mathcal{C}=\mathcal{K}$, take the maps $\mathcal{T}\mapsto P^\pm_{\mathcal{T}}$ of
{prf:ref}`prop-families-of-diffeomorphisms-attached-to-trees`. If $\mathcal{C}=\mathcal{M}$, take the maps $\mathcal{T}\mapsto
Q^\pm_{\mathcal{T}}$ there.

(2) and (3) We apply {prf:ref}`lem-pairs-in-a-borel-class` to the Polish space $G=\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$, to the
continuous map $j\colon G\to\operatorname{Aut}(\mathbb{T}^5,\lambda)$ that takes a diffeomorphism to its class
({prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(2)), and to the class $\mathcal{C}$. This class is a Borel subset
of $G$ ({prf:ref}`thm-borel-classes-of-analytic-diffeomorphisms`(3)), and its elements are ergodic
({prf:ref}`thm-kolmogorov-automorphisms-are-mixing` and {prf:ref}`thm-mixing-implies-ergodicity`). The conditions in items (2) and (3) of
the lemma hold for $S=\mathrm{Tr}$, for the maps of (1), and for the map $P=P^+$, by
{prf:ref}`prop-families-of-diffeomorphisms-attached-to-trees`(3). The two sets of pairs contain each other in the stated order by item (1)
of the lemma.
:::

The theorem speaks of sets of pairs, and not of the position of the two relations among all analytic equivalence relations with respect to
Borel reductions ({prf:ref}`def-borel-reduction`). It has the following consequence for such reductions.

:::{prf:corollary} Larger classes and complete invariants
:label: cor-larger-classes-and-complete-invariants

Let $\mathcal{C}'$ be a Borel subset of $\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$ that contains one of the classes $\mathcal{K}$
and $\mathcal{M}$, and all of whose elements are ergodic for $\lambda$.

1. Items (2) and (3) of {prf:ref}`thm-complexity-for-analytic-diffeomorphisms-of-the-five-torus` hold for $\mathcal{C}'$ in the place of
   $\mathcal{C}$. In particular they hold for the set of all ergodic elements of $\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$, for the
   sets of the weakly mixing ones, of the mixing ones, of the K-automorphisms, and of the mixing ones with entropy $0$, and for the
   intersections of these five sets with $\operatorname{Diff}^\omega(\mathbb{T}^5,\lambda)$.
1. Let $E$ be an equivalence relation on $\mathcal{C}'$ such that isomorphic elements of $\mathcal{C}'$ are equivalent for $E$, and elements
   that are equivalent for $E$ are Kakutani equivalent. If $F$ is an equivalence relation on a standard Borel space $Y$ that is a Borel
   subset of $Y\times Y$, then there is no Borel reduction of $E$ to $F$. In particular $E$ is not smooth, that is, there is no Borel map
   $\Psi\colon\mathcal{C}'\to2^{\mathbb{N}}$ such that $\Psi(f)=\Psi(g)$ if and only if $f$ and $g$ are equivalent for $E$.
:::

:::{prf:proof}
(1) The maps of {prf:ref}`prop-families-of-diffeomorphisms-attached-to-trees` with values in $\mathcal{K}$ or in $\mathcal{M}$ have values
in $\mathcal{C}'$. So {prf:ref}`lem-pairs-in-a-borel-class` applies to $\mathcal{C}'$ as it does to $\mathcal{K}$ and $\mathcal{M}$. The
five sets and their intersections with $\operatorname{Diff}^\omega(\mathbb{T}^5,\lambda)$ are Borel sets by
{prf:ref}`thm-borel-classes-of-analytic-diffeomorphisms`(2). A K-automorphism is mixing
({prf:ref}`thm-kolmogorov-automorphisms-are-mixing`), a mixing map is weakly mixing ({prf:ref}`thm-characterisations-of-weak-mixing`), and a
weakly mixing map is ergodic ({prf:ref}`thm-weak-mixing-implies-ergodicity`). So all these sets consist of ergodic maps, and each of them
contains $\mathcal{K}$ or $\mathcal{M}$.

(2) Suppose that $\Psi\colon\mathcal{C}'\to Y$ is a Borel map such that $f$ and $g$ are equivalent for $E$ if and only if
$(\Psi(f),\Psi(g))\in F$. Then $E$ is the preimage of $F$ under the Borel map $(f,g)\mapsto(\Psi(f),\Psi(g))$ on
$\mathcal{C}'\times\mathcal{C}'$. So it is a Borel subset of $\mathcal{C}'\times\mathcal{C}'$ and also of
$\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)\times\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$. The set $E$ contains the pairs of
isomorphic elements of $\mathcal{C}'$ and is contained in the set of the pairs of Kakutani equivalent ones, so this contradicts (1). The
equality on $2^{\mathbb{N}}$ is a closed subset of $2^{\mathbb{N}}\times2^{\mathbb{N}}$, which gives the last assertion.
:::

For example, let $Y$ be the space of the sequences of complex numbers, and let two sequences be equivalent for $F$ if they have the same set
of terms. This is a Borel relation. So no Borel map assigns to the elements of $\mathcal{K}$, or to those of $\mathcal{M}$, sequences of
numbers whose sets of terms decide whether two of them are isomorphic, in the way in which the set of the eigenvalues decides this for
ergodic maps with discrete spectrum ({prf:ref}`rem-halmos-von-neumann`).

:::{prf:corollary} Diffeomorphisms with lifts to a strip
:label: cor-complexity-for-lifts-to-a-strip

Let $\rho_0$ be the number of {prf:ref}`prop-families-of-diffeomorphisms-attached-to-trees`. Let $\mathcal{C}=\mathcal{K}$ and $\rho>0$, or
let $\mathcal{C}=\mathcal{M}$ and $0<\rho\leq\rho_0$. Then $\mathcal{C}\cap\mathcal{A}_\rho(\mathbb{T}^5)$ is a Borel subset of the Polish
space $\mathcal{A}_\rho(\mathbb{T}^5)$, and items (1), (2), and (3) of
{prf:ref}`thm-complexity-for-analytic-diffeomorphisms-of-the-five-torus` hold with $\mathcal{C}\cap\mathcal{A}_\rho(\mathbb{T}^5)$ in the
place of $\mathcal{C}$ and with $\mathcal{A}_\rho(\mathbb{T}^5)$ in the place of $\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$.
:::

:::{prf:proof}
The space $\mathcal{A}_\rho(\mathbb{T}^5)$ is Polish, and its inclusion in $\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$ is continuous
({prf:ref}`prop-diffeomorphisms-with-lifts-to-a-strip`(1) and (2)). So $\mathcal{C}\cap\mathcal{A}_\rho(\mathbb{T}^5)$, the preimage of
$\mathcal{C}$ under the inclusion, is a Borel subset of $\mathcal{A}_\rho(\mathbb{T}^5)$
({prf:ref}`thm-borel-classes-of-analytic-diffeomorphisms`(3)), and the map
$j\colon\mathcal{A}_\rho(\mathbb{T}^5)\to\operatorname{Aut}(\mathbb{T}^5,\lambda)$ that takes a diffeomorphism to its class is continuous
({prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(2)). The maps $\mathcal{T}\mapsto P^\pm_{\mathcal{T}}$ for
$\mathcal{C}=\mathcal{K}$ and $\mathcal{T}\mapsto Q^\pm_{\mathcal{T}}$ for $\mathcal{C}=\mathcal{M}$ are continuous maps from $\mathrm{Tr}$
to $\mathcal{A}_\rho(\mathbb{T}^5)$ with values in $\mathcal{C}\cap\mathcal{A}_\rho(\mathbb{T}^5)$, and they have the property (1) of the
theorem ({prf:ref}`prop-families-of-diffeomorphisms-attached-to-trees`). The elements of $\mathcal{C}$ are ergodic
({prf:ref}`thm-kolmogorov-automorphisms-are-mixing` and {prf:ref}`thm-mixing-implies-ergodicity`). Now {prf:ref}`lem-pairs-in-a-borel-class`
with $G=\mathcal{A}_\rho(\mathbb{T}^5)$ gives (2) and (3).
:::

The lifts of the K-automorphisms $P^\pm_{\mathcal{T}}$ are entire functions, so there is no bound for the width in the first case. In the
lifts of the mixing diffeomorphisms there are, besides entire functions, real-analytic functions on $\mathbb{T}^3$ that do not depend on the
tree. The construction uses holomorphic extensions of these functions to one strip, and the number $\rho_0$ depends on it.

(sec-cra-other-classes)=
## The two-dimensional torus and other classes

The diffeomorphisms $T_{\mathcal{T}}$ of {prf:ref}`prop-families-of-diffeomorphisms-attached-to-trees` give the corresponding statement in
dimension two. Here the maps are ergodic, and nothing is said about mixing properties.

:::{prf:proposition} Diffeomorphisms of the two-dimensional torus
:label: prop-complexity-for-analytic-diffeomorphisms-of-the-two-torus

Let $G=\operatorname{Diff}^\infty(\mathbb{T}^2,\lambda)$, or let $G=\mathcal{A}_\rho(\mathbb{T}^2)$ with $\rho>0$. Let $\mathcal{C}$ be a
Borel subset of $G$ all of whose elements are ergodic for $\lambda$, and suppose that $\mathcal{C}$ contains every real-analytic $f\in G$
that is ergodic, has the entropy $h_\lambda(f)=0$, and is isotopic to the identity. The set of the pairs
$(f,g)\in\mathcal{C}\times\mathcal{C}$ for which $f$ and $g$ are isomorphic modulo null sets, and the set of those for which $f$ and $g$ are
Kakutani equivalent, are $\boldsymbol{\Sigma}^1_1$-complete subsets of $G\times G$. The sets of the $f\in\mathcal{C}$ that are isomorphic
modulo null sets, or Kakutani equivalent, to $f^{-1}$ are $\boldsymbol{\Sigma}^1_1$-complete subsets of $G$. None of these sets is a Borel
set. In particular this holds if $\mathcal{C}$ is the set of all ergodic elements of $G$.
:::

:::{prf:proof}
The map $j\colon G\to\operatorname{Aut}(\mathbb{T}^2,\lambda)$ that takes a diffeomorphism to its class is continuous
({prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(2) and {prf:ref}`prop-diffeomorphisms-with-lifts-to-a-strip`(2)).
By {prf:ref}`prop-families-of-diffeomorphisms-attached-to-trees` the map $\mathcal{T}\mapsto T_{\mathcal{T}}$ is a continuous map from
$\mathrm{Tr}$ to $G$ with values in $\mathcal{C}$, and a tree $\mathcal{T}$ has an infinite branch if and only if $T_{\mathcal{T}}$ and
$T_{\mathcal{T}}^{-1}$ are isomorphic, and also if and only if they are Kakutani equivalent. The inversion $f\mapsto f^{-1}$ is a continuous
map of $G$ into itself, since $\operatorname{Diff}^\infty(\mathbb{T}^2,\lambda)$ is a topological group and since the inversion of
$\mathcal{A}_\rho(\mathbb{T}^2)$ is an isometry ({prf:ref}`prop-diffeomorphisms-with-lifts-to-a-strip`(2)). So $\mathcal{T}\mapsto
T_{\mathcal{T}}^{-1}$ is a continuous map from $\mathrm{Tr}$ to $G$. The diffeomorphisms $T_{\mathcal{T}}^{-1}$ are real-analytic
({prf:ref}`prop-real-analytic-diffeomorphisms-form-a-borel-set`(1)), ergodic, because $T_{\mathcal{T}}^{-1}$ and $T_{\mathcal{T}}$ have the
same almost invariant sets, of entropy $0$ ({prf:ref}`thm-measure-entropy-of-the-inverse`), and isotopic to the identity
({prf:ref}`prop-isotopies-and-isotopy-classes`(2)), and so they belong to $\mathcal{C}$. Now {prf:ref}`lem-pairs-in-a-borel-class`(2), for
$P^+(\mathcal{T})=T_{\mathcal{T}}$ and $P^-(\mathcal{T})=T_{\mathcal{T}}^{-1}$, and {prf:ref}`lem-pairs-in-a-borel-class`(3), for
$P(\mathcal{T})=T_{\mathcal{T}}$, give the claims on $\mathcal{C}$.

The ergodic elements of $\operatorname{Diff}^\infty(\mathbb{T}^2,\lambda)$ form a Borel set
({prf:ref}`thm-borel-classes-of-analytic-diffeomorphisms`(2)), and those of $\mathcal{A}_\rho(\mathbb{T}^2)$ form its preimage under a
continuous map. This proves the last assertion.
:::

:::{prf:remark} Other classes of automorphisms
:label: rem-earlier-anticlassification-results

For a class $\mathcal{C}$ of ergodic automorphisms let $\mathcal{I}(\mathcal{C})$ and $\mathcal{Q}(\mathcal{C})$ be the sets of the pairs of
isomorphic and of Kakutani equivalent elements of $\mathcal{C}$. The following facts are stated without proof, except where a proof is
indicated.

1. Let $(X,\mu)$ be a standard probability space with an atomless measure. The sets $\mathcal{I}(\mathcal{C})$ and
   $\mathcal{Q}(\mathcal{C})$ are complete analytic subsets of $\operatorname{Aut}(X,\mu)\times\operatorname{Aut}(X,\mu)$ if $\mathcal{C}$
   is the set of all ergodic elements of $\operatorname{Aut}(X,\mu)$ ({prf:ref}`rem-complete-analytic-sets-of-pairs`), the set of the weakly
   mixing ones, that of the K-automorphisms, or that of the mixing ones with entropy $0$. The relation of isomorphism between
   measure-preserving flows on $(X,\mu)$ is complete analytic as well, for the natural topology on the space of these flows.
1. Let $M$ be the disc, the annulus, or the torus $\mathbb{T}^2$, with normalised Lebesgue measure $\lambda$. The sets
   $\mathcal{I}(\mathcal{C})$ and $\mathcal{Q}(\mathcal{C})$ are complete analytic subsets of
   $\operatorname{Diff}^\infty(M,\lambda)\times\operatorname{Diff}^\infty(M,\lambda)$ if $\mathcal{C}$ is the set of the ergodic or of the
   weakly mixing elements of $\operatorname{Diff}^\infty(M,\lambda)$. Analogous statements hold for the ergodic and for the weakly mixing
   real-analytic diffeomorphisms of $\mathbb{T}^2$ that preserve $\lambda$, are homotopic to the identity, and have lifts that extend,
   together with the lifts of the inverses, to a complex strip of a given width. For the ergodic diffeomorphisms of $\mathbb{T}^2$ see
   {prf:ref}`prop-complexity-for-analytic-diffeomorphisms-of-the-two-torus`.
1. The sets $\mathcal{I}(\mathcal{C})$ and $\mathcal{Q}(\mathcal{C})$ are complete analytic subsets of
   $\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)\times\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$ if $\mathcal{C}$ is the set of
   the K-automorphisms or the set of the mixing maps of entropy $0$ in $\operatorname{Diff}^\infty(\mathbb{T}^5,\lambda)$. This is contained
   in {prf:ref}`cor-larger-classes-and-complete-invariants`(1).

Such a statement passes from a Borel class to every larger Borel class of ergodic maps in the same space, but in general not to a smaller
one. So the statements in (3) do not contain {prf:ref}`thm-complexity-for-analytic-diffeomorphisms-of-the-five-torus`, whose classes consist
of real-analytic maps with a given entropy in one isotopy class. The dimension matters, too. A K-automorphism in
$\operatorname{Diff}^\infty(\mathbb{T}^2,\lambda)$ is isomorphic to a Bernoulli shift, and so two such maps are isomorphic if and only if
they have the same entropy ({prf:ref}`thm-ornstein`). These maps form a Borel set
({prf:ref}`thm-borel-classes-of-analytic-diffeomorphisms`(2)), and the entropy is a Borel function
({prf:ref}`prop-entropy-is-a-borel-function`(3)). So the isomorphic pairs of K-automorphisms in
$\operatorname{Diff}^\infty(\mathbb{T}^2,\lambda)$ form a Borel set.
:::

(sec-cra-flows)=
## Flows on the three-dimensional torus

We now pass from maps to flows of vector fields. By {prf:ref}`prop-divergence-free-fields-on-a-torus`(2) the space
$\mathcal{V}(\mathbb{T}^d)$ of the smooth divergence-free fields on $\mathbb{T}^d$ is a Polish space for the $C^\infty$ topology. The flow
$t\mapsto e^{tV}$ of $V\in\mathcal{V}(\mathbb{T}^d)$ consists of smooth diffeomorphisms that preserve $\lambda$
({prf:ref}`prop-flows-of-divergence-free-fields`(3)), and it is a measurable flow ({prf:ref}`prop-continuous-flows-are-measurable`). The
flow of $-V$ is $t\mapsto e^{-tV}$. It is called the reversed flow of that of $V$.

:::{prf:lemma} The ergodic fields form a Borel set
:label: lem-borel-space-of-ergodic-analytic-fields

Let $d\geq1$, and let $\mathcal{P}$ be a countable set of continuous functions $\mathbb{T}^d\to\mathbb{C}$ that is dense in $L^2(\lambda)$.
Such a set exists. For $V\in\mathcal{V}(\mathbb{T}^d)$, a continuous function $g\colon\mathbb{T}^d\to\mathbb{C}$, and an integer $N\geq1$
let

$$
a_N(V,g)=\Big\|\frac1N\int_0^Ng\circ e^{tV}\,dt-\int g\,d\lambda\Big\|_{L^2(\lambda)} .
$$

Let $\mathcal{V}_{\mathrm{erg}}(\mathbb{T}^d)$ be the set of the $V\in\mathcal{V}(\mathbb{T}^d)$ whose flow is ergodic for $\lambda$, and
let $\mathcal{V}^\omega_{\mathrm{erg}}(\mathbb{T}^d)=\mathcal{V}_{\mathrm{erg}}(\mathbb{T}^d)\cap\mathcal{V}^\omega(\mathbb{T}^d)$ be the
set of the real-analytic ones among them.

1. For every $N\geq1$ and every continuous $g$ the function $V\mapsto a_N(V,g)$ is continuous on $\mathcal{V}(\mathbb{T}^d)$.
1. The flow of $V\in\mathcal{V}(\mathbb{T}^d)$ is ergodic if and only if $\inf_{N\geq1}a_N(V,g)=0$ for every $g\in\mathcal{P}$.
1. The set $\mathcal{V}_{\mathrm{erg}}(\mathbb{T}^d)$ is a $G_\delta$ subset of $\mathcal{V}(\mathbb{T}^d)$, and so it is a Polish space.
   The set $\mathcal{V}^\omega_{\mathrm{erg}}(\mathbb{T}^d)$ is a Borel subset of $\mathcal{V}(\mathbb{T}^d)$.
:::

:::{prf:proof}
The finite linear combinations of the characters $e_n$ with coefficients in $\mathbb{Q}+i\mathbb{Q}$ form a countable set of continuous
functions that is dense in $L^2(\lambda)$ ({prf:ref}`thm-fourier-series-on-the-torus`). The function $(t,u)\mapsto g(e^{tV}(u))$ is
continuous for continuous $g$, so the integrals exist at every point $u$, and they are continuous functions of $u$ by dominated convergence
({prf:ref}`thm-dominated-convergence`). For a bounded Borel function $g\colon\mathbb{T}^d\to\mathbb{C}$ let $B_Ng=\frac1N\int_0^Ng\circ
e^{tV}\,dt$. By the Cauchy–Schwarz inequality $|B_Ng|^2\leq\frac1N\int_0^N|g\circ e^{tV}|^2\,dt$. We integrate over $\mathbb{T}^d$, exchange
the integrals ({prf:ref}`thm-tonelli`), and use that $e^{tV}$ preserves $\lambda$. This gives

$$
\|B_Ng\|_2\leq\|g\|_2 .
$$ (eq-averages-along-a-flow-are-contractions)

(1) Let $V_k\to V$ in the metrizable space $\mathcal{V}(\mathbb{T}^d)$. For every $t$ we have $e^{tV_k}\to e^{tV}$ in
$\operatorname{Diff}^\infty(\mathbb{T}^d,\lambda)$ ({prf:ref}`prop-flows-of-divergence-free-fields`(3)), and so uniformly
({prf:ref}`prop-smooth-topology-on-maps-of-tori`(2)). Hence $g(e^{tV_k}(u))\to g(e^{tV}(u))$ for all $t$ and $u$, and these numbers are
bounded by $\max|g|$. By dominated convergence, first on $[0,N]$ and then on $\mathbb{T}^d$, $a_N(V_k,g)\to a_N(V,g)$.

(2) Suppose that the infimum is $0$ for every $g\in\mathcal{P}$, and let $E$ be an almost invariant set for the flow. We may change $E$ on a
null set and assume that it is a Borel set. For every $t$ we have $1_E\circ e^{tV}=1_E$ almost everywhere. So the Borel set of the
$(t,u)\in[0,N]\times\mathbb{T}^d$ with $1_E(e^{tV}(u))\neq1_E(u)$ is a null set, and by Tonelli's theorem $B_N1_E=1_E$ almost everywhere.
Let $g\in\mathcal{P}$. By {eq}`eq-averages-along-a-flow-are-contractions`

$$
\begin{aligned}
\|1_E-\lambda(E)\|_2&\leq\|B_N(1_E-g)\|_2+a_N(V,g)+\Big|\int g\,d\lambda-\lambda(E)\Big|\\
&\leq2\,\|1_E-g\|_2+a_N(V,g)
\end{aligned}
$$

for every $N\geq1$. The infimum over $N$ gives $\|1_E-\lambda(E)\|_2\leq2\|1_E-g\|_2$, and since $\mathcal{P}$ is dense, $1_E=\lambda(E)$
almost everywhere. So $\lambda(E)$ is $0$ or $1$, and the flow is ergodic.

Conversely, suppose that the flow is ergodic, let $g\in\mathcal{P}$, and let $T=e^V$ and $g_1=B_1g$. Then
$B_Ng=\frac1N\sum_{k=0}^{N-1}g_1\circ T^k$. By the mean ergodic theorem ({prf:ref}`thm-mean-ergodic-theorem-for-maps`) the functions $B_Ng$
converge in $L^2(\lambda)$ to a function $f$. For $s\in\mathbb{R}$ and $N\geq1$

$$
B_Ng\circ e^{sV}-B_Ng=\frac1N\Big(\int_N^{N+s}g\circ e^{tV}\,dt-\int_0^sg\circ e^{tV}\,dt\Big),
$$

and the absolute value of this function is at most $\frac{2|s|}N\max|g|$. The map $f'\mapsto f'\circ e^{sV}$ is an isometry of
$L^2(\lambda)$. So $f\circ e^{sV}=f$ almost everywhere, for every $s\in\mathbb{R}$. For every $q\in\mathbb{Q}$ the sets
$\{\operatorname{Re}f>q\}$ and $\{\operatorname{Im}f>q\}$ are therefore almost invariant, and they have the measure $0$ or $1$. So $f$ is
equal to a constant almost everywhere, and this constant is $\int f\,d\lambda=\lim_N\int B_Ng\,d\lambda=\int g\,d\lambda$. Hence
$a_N(V,g)\to0$.

(3) By (2)

$$
\mathcal{V}_{\mathrm{erg}}(\mathbb{T}^d)=\bigcap_{g\in\mathcal{P}}\ \bigcap_{l\geq1}\ \bigcup_{N\geq1}
\Big\{V\in\mathcal{V}(\mathbb{T}^d):a_N(V,g)<\frac1l\Big\},
$$

and by (1) the sets on the right are open. So $\mathcal{V}_{\mathrm{erg}}(\mathbb{T}^d)$ is a $G_\delta$ subset of the Polish space
$\mathcal{V}(\mathbb{T}^d)$, and it is a Polish space ({prf:ref}`thm-gdelta-polish`). The set $\mathcal{V}^\omega(\mathbb{T}^d)$ is a Borel
subset of $\mathcal{V}(\mathbb{T}^d)$ ({prf:ref}`prop-divergence-free-fields-on-a-torus`(3)), and this gives the last claim.
:::

:::{prf:proposition} The two relations between flows are analytic
:label: prop-isomorphism-of-flows-of-fields-is-analytic

Let $d\geq1$.

1. The set of the pairs $(V,W)$ in $\mathcal{V}(\mathbb{T}^d)\times\mathcal{V}(\mathbb{T}^d)$ whose flows are isomorphic modulo null sets,
   for the measure $\lambda$, is analytic.
1. The set of the pairs $(V,W)$ in $\mathcal{V}_{\mathrm{erg}}(\mathbb{T}^d)\times\mathcal{V}_{\mathrm{erg}}(\mathbb{T}^d)$ whose flows are
   isomorphic up to a time change is an analytic subset of $\mathcal{V}(\mathbb{T}^d)\times\mathcal{V}(\mathbb{T}^d)$.
:::

:::{prf:proof}
Write $X=\mathbb{T}^d$ and $\mathcal{V}=\mathcal{V}(\mathbb{T}^d)$, and for $V\in\mathcal{V}$ and $t\in\mathbb{R}$ let $e^{tV}$ also denote
the class of this diffeomorphism in $\operatorname{Aut}(X,\lambda)$. The map $\mathcal{V}\times\mathbb{R}\to\operatorname{Aut}(X,\lambda)$,
$(V,t)\mapsto e^{tV}$, is continuous ({prf:ref}`prop-flows-of-divergence-free-fields`(3)). The map $(V,t,x)\mapsto e^{tV}(x)$ from
$\mathcal{V}\times\mathbb{R}\times X$ to $X$ is continuous too, because convergence in the $C^\infty$ topology implies uniform convergence
({prf:ref}`prop-smooth-topology-on-maps-of-tori`(2)).

(1) An isomorphism modulo null sets between the flows of $V$ and $W$ is a pair of measure-preserving maps $X\to X$ that are inverse to each
other almost everywhere and of which the first one, $\varphi$, satisfies $\varphi(e^{tV}(x))=e^{tW}(\varphi(x))$ for almost every $x$, for
every $t\in\mathbb{R}$; the corresponding equation for the second map follows. So the flows are isomorphic if and only if there is
$\theta\in\operatorname{Aut}(X,\lambda)$ with $\theta e^{tV}=e^{tW}\theta$ in $\operatorname{Aut}(X,\lambda)$ for all $t\in\mathbb{R}$. By
continuity it is enough that this equation holds for all $t\in\mathbb{Q}$. The set of the triples
$(V,W,\theta)\in\mathcal{V}\times\mathcal{V}\times\operatorname{Aut}(X,\lambda)$ with $\theta e^{qV}=e^{qW}\theta$ for all $q\in\mathbb{Q}$
is closed, because $\operatorname{Aut}(X,\lambda)$ is a topological group whose topology is Hausdorff. The set of the pairs in question is
its projection along the Polish space $\operatorname{Aut}(X,\lambda)$ ({prf:ref}`thm-automorphism-group-is-polish`), and it is analytic by
{prf:ref}`prop-analytic-projections`.

(2) Let $\operatorname{Aut}^{*}=\operatorname{Aut}^{*}(X,\lambda)$ be the group of the nonsingular automorphisms. It is a Polish group
({prf:ref}`thm-nonsingular-automorphism-group-is-polish`(1)). Let $e\colon\operatorname{Aut}^{*}\times X\to X$ be a Borel map such that
$x\mapsto e(\theta,x)$ represents $\theta$ for every $\theta$ ({prf:ref}`lem-evaluation-has-a-borel-version`(1)). Let $\nu$ be the
probability measure $e^{-t}\,dt$ on $(0,\infty)$, which has the same null sets as Lebesgue measure. For $V,W\in\mathcal{V}$ and
$\theta\in\operatorname{Aut}^{*}$ consider the conditions

$$
\begin{aligned}
e(\theta,e^{tV}(x))&\in\{e^{sW}(e(\theta,x)):s>0\},\\
e(\theta^{-1},e^{tW}(x))&\in\{e^{sV}(e(\theta^{-1},x)):s>0\},
\end{aligned}
$$ (eq-orbits-of-fields-in-the-order-of-time)

each for almost every $(x,t)\in X\times(0,\infty)$ with respect to $\lambda\otimes\nu$.

*Claim.* The flows of $V,W\in\mathcal{V}_{\mathrm{erg}}(\mathbb{T}^d)$ are isomorphic up to a time change if and only if some
$\theta\in\operatorname{Aut}^{*}$ satisfies {eq}`eq-orbits-of-fields-in-the-order-of-time`.

If the flows are isomorphic up to a time change, let $\theta_1\colon X_1\to X_1'$ be a bijection as in condition (b) of
{prf:ref}`thm-criterion-for-isomorphism-up-to-a-time-change`, for $\varphi_t=e^{tV}$ and $\varphi'_t=e^{tW}$. Extend $\theta_1$ and
$\theta_1^{-1}$ by constants to measurable maps $X\to X$. Since $\theta_1$ and $\theta_1^{-1}$ take null sets to null sets, the extension of
$\theta_1$ represents an element $\theta$ of $\operatorname{Aut}^{*}$, and that of $\theta_1^{-1}$ represents $\theta^{-1}$. So
$\theta_1=e(\theta,\cdot)$ and $\theta_1^{-1}=e(\theta^{-1},\cdot)$ almost everywhere. If $N$ is a Borel null set in $X$, then the set of
the $(x,t)$ with $e^{tV}(x)\in N$ is a null set for $\lambda\otimes\nu$, because $e^{tV}$ preserves $\lambda$ for every $t$, and the same
holds for $W$. Hence $\theta_1(e^{tV}(x))=e(\theta,e^{tV}(x))$ and $\theta_1(x)=e(\theta,x)$ for almost every $(x,t)$, and similarly for
$\theta_1^{-1}$. So {eq}`eq-orbits-of-fields-in-the-order-of-time` follows from the condition (b).

Conversely, let $\theta\in\operatorname{Aut}^{*}$ satisfy {eq}`eq-orbits-of-fields-in-the-order-of-time`. By
{prf:ref}`prop-automorphisms-are-given-by-borel-isomorphisms` $\theta$ is represented by a bijective map $\theta_1\colon X\to X$ that is
measurable together with its inverse. Then $\theta_1=e(\theta,\cdot)$ and $\theta_1^{-1}=e(\theta^{-1},\cdot)$ almost everywhere, and a
Borel set $B$ is a null set if and only if $\theta_1(B)$ is one. By the same argument as before $\theta_1$ satisfies the condition (b) with
$X_1=X_1'=X$. So the flows are isomorphic up to a time change, and the claim is proved.

For $n\geq1$ let

$$
O_n=\{(W,y,y')\in\mathcal{V}\times X\times X:y'=e^{sW}(y)\text{ for some }s\in[\tfrac1n,n]\} .
$$

This set is closed. For let $(W_k,y_k,y_k')\to(W,y,y')$ with $y_k'=e^{s_kW_k}(y_k)$ and $s_k\in[\frac1n,n]$. A subsequence of $(s_k)$
converges to some $s\in[\frac1n,n]$, and by continuity $y'=e^{sW}(y)$. So the set $O=\bigcup_{n\geq1}O_n$ of the $(W,y,y')$ with
$y'\in\{e^{sW}(y):s>0\}$ is a Borel set. The sets

$$
\begin{aligned}
D&=\{(V,W,\theta,x,t):(W,\,e(\theta,x),\,e(\theta,e^{tV}(x)))\in O\},\\
D'&=\{(V,W,\theta,x,t):(V,\,e(\theta^{-1},x),\,e(\theta^{-1},e^{tW}(x)))\in O\}
\end{aligned}
$$

are Borel subsets of $\mathcal{V}\times\mathcal{V}\times\operatorname{Aut}^{*}\times X\times(0,\infty)$, since $e$, the map $(V,t,x)\mapsto
e^{tV}(x)$, and the inversion of the topological group $\operatorname{Aut}^{*}$ are Borel maps. By {prf:ref}`lem-measures-of-sections` the
measures $(\lambda\otimes\nu)(D_{(V,W,\theta)})$ and $(\lambda\otimes\nu)(D'_{(V,W,\theta)})$ of the sections are Borel functions of
$(V,W,\theta)$. So the set of the triples $(V,W,\theta)$ with $V,W\in\mathcal{V}_{\mathrm{erg}}(\mathbb{T}^d)$ for which both measures are
$1$ is a Borel set ({prf:ref}`lem-borel-space-of-ergodic-analytic-fields`(3)). By the claim its projection to $\mathcal{V}\times\mathcal{V}$
is the set in (2), which is therefore analytic ({prf:ref}`prop-analytic-projections`).
:::

:::{prf:theorem} Complexity for real-analytic flows on the three-dimensional torus
:label: thm-complexity-for-analytic-flows-on-the-three-torus

The following statements hold for the flows of fields on $\mathbb{T}^3$ and the measure $\lambda$.

1. There is a continuous map $\mathcal{T}\mapsto V_{\mathcal{T}}$ from $\mathrm{Tr}$ to $\mathcal{V}(\mathbb{T}^3)$ with values in
   $\mathcal{V}^\omega_{\mathrm{erg}}(\mathbb{T}^3)$ such that the following are equivalent for every $\mathcal{T}\in\mathrm{Tr}$:

   - (a) the tree $\mathcal{T}$ has an infinite branch;
   - (b) the flows of $V_{\mathcal{T}}$ and of $-V_{\mathcal{T}}$ are isomorphic modulo null sets;
   - (c) the flows of $V_{\mathcal{T}}$ and of $-V_{\mathcal{T}}$ are isomorphic up to a time change.

   Moreover the third component of every field $V_{\mathcal{T}}$ is the constant $1$.
1. Consider the pairs $(V,W)$ of elements of $\mathcal{V}^\omega_{\mathrm{erg}}(\mathbb{T}^3)$. The set of the pairs whose flows are
   isomorphic modulo null sets, and the set of the pairs whose flows are isomorphic up to a time change, are
   $\boldsymbol{\Sigma}^1_1$-complete subsets of the Polish space $\mathcal{V}(\mathbb{T}^3)\times\mathcal{V}(\mathbb{T}^3)$. In particular
   they are not Borel sets.
1. The set of the $V\in\mathcal{V}^\omega_{\mathrm{erg}}(\mathbb{T}^3)$ whose flow is isomorphic modulo null sets to its reversed flow, and
   the set of those whose flow is isomorphic to its reversed flow up to a time change, are $\boldsymbol{\Sigma}^1_1$-complete subsets of
   $\mathcal{V}(\mathbb{T}^3)$, and they are not Borel sets.
:::

:::{prf:proof}
(1) As in the proof of {prf:ref}`prop-families-of-diffeomorphisms-attached-to-trees` it is enough, by
{prf:ref}`cor-trees-of-unbounded-height-with-a-branch`, to find such a map on $\mathrm{Tr}_\infty$. Fix parameters of word systems, the word
systems of {prf:ref}`thm-word-systems-of-trees-exist`, and two spacers, let $M_n=0$ for all $n$, and take no decorations. For
$\mathcal{T}\in\mathrm{Tr}_\infty$ let $T=T_{\mathcal{T}}$ be the diffeomorphism and $I(r)=f^{\mathcal{T}}_r$ the path of
{prf:ref}`thm-analytic-interpolation-of-circular-systems`. The path $I$ is a real-analytic suspension path of $T$ that preserves $\lambda$.
Let $v_{\mathcal{T}}\in C^\infty(\mathbb{T}^3;\mathbb{R}^2)$ be its field, and let $V_{\mathcal{T}}=(v_{\mathcal{T}},1)$. The field
$v_{\mathcal{T}}$ is real-analytic and spatially divergence-free ({prf:ref}`prop-periodic-field-of-a-path-of-diffeomorphisms`(3) and (4)).
So $V_{\mathcal{T}}$ is real-analytic, and it is divergence-free, because its third component is constant. The map $\mathcal{T}\mapsto
V_{\mathcal{T}}$ from $\mathrm{Tr}_\infty$ to $\mathcal{V}(\mathbb{T}^3)$ is continuous
({prf:ref}`thm-analytic-interpolation-of-circular-systems`(5)).

The flow $L_t=e^{tV_{\mathcal{T}}}$ is the suspension flow of $T$ along $I$ ({prf:ref}`prop-suspension-by-a-path-of-diffeomorphisms`(1)).
Since $T$ is ergodic ({prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`(1)), $L$ is ergodic, and $T$ is a cross-section of $L$
({prf:ref}`prop-suspension-on-a-torus-as-a-special-flow`(2)). So $V_{\mathcal{T}}\in\mathcal{V}^\omega_{\mathrm{erg}}(\mathbb{T}^3)$. By
{prf:ref}`cor-reversed-flows-and-cross-sections`(1) the condition (c), that $L$ and its reversed flow are isomorphic up to a time change,
holds if and only if $T$ and $T^{-1}$ are Kakutani equivalent, and by {prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`(2) this
holds if and only if $\mathcal{T}$ has an infinite branch. So (a) and (c) are equivalent.

Suppose (a). Then $T$ and $T^{-1}$ are isomorphic ({prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`(2)). Let $\sigma$ be the
special flow over $T$ under the constant function $1$. The bijection $\kappa$ of {prf:ref}`prop-suspension-on-a-torus-as-a-special-flow` is
a strict isomorphism from $\sigma$ to $L$, and it is defined at every point. So $\sigma$ is ergodic
({prf:ref}`prop-strict-isomorphisms-of-flows`(1)), and $T$ is a cross-section of $\sigma$
({prf:ref}`def-cross-section-of-a-measurable-flow`). By {prf:ref}`cor-reversed-flows-and-cross-sections`(2) there is a strict isomorphism
$\theta\colon X_0\to X_0'$ from $\sigma$ to its reversed flow. The bijection $\kappa\circ\theta\circ\kappa^{-1}$ from $\kappa(X_0)$ to
$\kappa(X_0')$ satisfies

$$
\kappa\theta\kappa^{-1}L_t=\kappa\theta\sigma_t\kappa^{-1}=\kappa\sigma_{-t}\theta\kappa^{-1}=L_{-t}\kappa\theta\kappa^{-1}\qquad(t\in\mathbb{R}),
$$

and so it is a strict isomorphism from $L$ to the reversed flow of $L$. This gives (b) ({prf:ref}`prop-strict-isomorphisms-of-flows`(1)).

Suppose (b). Then the two flows are strictly isomorphic ({prf:ref}`prop-strict-isomorphisms-of-flows`(2)). A flow is a time change of
itself, and so they are isomorphic up to a time change, which is (c).

(2) The set $\mathcal{V}^\omega_{\mathrm{erg}}(\mathbb{T}^3)$ is a Borel subset of $\mathcal{V}(\mathbb{T}^3)$
({prf:ref}`lem-borel-space-of-ergodic-analytic-fields`(3)). So both sets are analytic by
{prf:ref}`prop-isomorphism-of-flows-of-fields-is-analytic` and {prf:ref}`prop-analytic-closure`. If the flow of $V$ is ergodic, then so is
that of $-V$, which has the same almost invariant sets. So $\mathcal{T}\mapsto(V_{\mathcal{T}},-V_{\mathcal{T}})$ is a continuous map from
$\mathrm{Tr}$ to $\mathcal{V}(\mathbb{T}^3)\times\mathcal{V}(\mathbb{T}^3)$ with values in
$\mathcal{V}^\omega_{\mathrm{erg}}(\mathbb{T}^3)\times\mathcal{V}^\omega_{\mathrm{erg}}(\mathbb{T}^3)$, and by (1) the ill-founded trees are
the preimage of each of the two sets. By {prf:ref}`cor-sets-to-which-ill-founded-trees-reduce` these are $\boldsymbol{\Sigma}^1_1$-complete
and not Borel.

(3) These sets are the intersections of $\mathcal{V}^\omega_{\mathrm{erg}}(\mathbb{T}^3)$ with the preimages of the sets of
{prf:ref}`prop-isomorphism-of-flows-of-fields-is-analytic` under the continuous map $V\mapsto(V,-V)$. So they are analytic, and by (1) the
ill-founded trees are their preimage under $\mathcal{T}\mapsto V_{\mathcal{T}}$. Now {prf:ref}`cor-sets-to-which-ill-founded-trees-reduce`
applies again.
:::

For comparison, the flow of a constant field on $\mathbb{T}^3$ is always isomorphic to its reversed flow, by the map $u\mapsto-u$. So the
fields $V_{\mathcal{T}}$ of the theorem are not constant if $\mathcal{T}$ has no infinite branch.

% history

The question of a classification of measure-preserving maps and flows up to isomorphism goes back to von Neumann's article of 1932 (pp.
589–590 of {cite}`vonNeumann1932Operatorenmethode`); see the account of Gerber and Kunde (p. 57 of {cite}`GerberKunde2026`). Hjorth showed
in 2001 that isomorphism is not a Borel relation on the group of all measure-preserving automorphisms (Theorem 1.1, p. 53 of
{cite}`Hjorth2001`). His proof depends on automorphisms that are not ergodic (p. 528 of {cite}`GerberKunde2025`). Foreman, Rudolph, and
Weiss proved in 2011 that the pairs of isomorphic ergodic automorphisms form a complete analytic set (Corollary 8, p. 1539 of
{cite}`ForemanRudolphWeiss2011`). They assigned to trees automorphisms that are isomorphic to their inverses exactly if the tree has an
infinite branch, and by a suspension they obtained the corresponding statement for measure-preserving flows (Section 9.3, pp. 1582–1583 of
{cite}`ForemanRudolphWeiss2011`).

Foreman and Weiss brought this result to smooth maps in a paper that appeared in 2022. Isomorphism between smooth area-preserving
diffeomorphisms of the torus, the disc, and the annulus is not Borel, and on the torus the pairs of isomorphic ergodic diffeomorphisms, and
the ergodic diffeomorphisms that are isomorphic to their inverses, form complete analytic sets (Theorem 1, p. 2607, and Corollaries 3 and 4,
p. 2608 of {cite}`ForemanWeiss2022`). In the same year a paper of Banerjee and Kunde appeared with the real-analytic version on the
two-dimensional torus, in the spaces of diffeomorphisms whose lifts extend to a strip (Theorem A of {cite}`BanerjeeKunde2022`).

Gerber and Kunde treated Kakutani equivalence in a preprint of 2021 {cite:p}`GerberKunde2021`, which was published in 2025. They proved that
the pairs of Kakutani equivalent ergodic automorphisms form a complete analytic set (Theorem 22, p. 546 of {cite}`GerberKunde2025`), that
the same holds for smooth diffeomorphisms of the disc, the annulus, and the torus and for real-analytic ones of the torus (Theorems 26 and
27, p. 547 of {cite}`GerberKunde2025`), and that ergodic flows cannot be classified up to a time change in this sense (p. 529 of
{cite}`GerberKunde2025`). In their construction a tree with an infinite branch gives an automorphism that is isomorphic to its inverse, and
any other tree gives one that is not even Kakutani equivalent to its inverse (Proposition 25, p. 546 of {cite}`GerberKunde2025`). So every
equivalence relation between the two is covered as well (p. 530 of {cite}`GerberKunde2025`).

The next question was that of classes with stronger mixing properties. Kunde proved the corresponding theorems for weakly mixing
automorphisms, for weakly mixing smooth diffeomorphisms of the disc, the annulus, and the torus, and for weakly mixing real-analytic
diffeomorphisms of the torus (Theorem A, p. 5609, Theorem B, pp. 5609–5610, and Theorem C, p. 5611 of {cite}`Kunde2024`). Gerber and Kunde
proved them for K-automorphisms and for smooth K-automorphisms of the five-dimensional torus (Corollary A, p. 6, and Corollary C, p. 7 of
the arXiv version of {cite}`GerberKunde2023`), and for mixing maps of entropy zero, again with smooth diffeomorphisms of the
five-dimensional torus (Theorems 1 and 2, p. 5 of the arXiv version of {cite}`GerberKunde2025Mixing`). These two works are preprints and
have not been refereed. In the first one the real-analytic case is called an open problem (p. 4 of the arXiv version of
{cite}`GerberKunde2023`), as it is by Kunde (p. 5611 of {cite}`Kunde2024`) and in the survey of 2026 (Section 5.1, p. 71 of
{cite}`GerberKunde2026`). The first one also mentions, in a footnote, smooth ergodic flows on the three-dimensional torus, for both
relations (p. 32, footnote 6 of the arXiv version of {cite}`GerberKunde2023`).

The theorems of this page on the five-dimensional torus and on flows are from a preprint of Lupini of 2026, which has not been refereed
(Theorem 1.1, p. 2, and Corollary 1.2, p. 3 of {cite}`LupiniFiveTorus2026`). It answers the question on real-analytic K-automorphisms, for a
fixed entropy and isotopy class, and it treats mixing maps of entropy zero in the same way. The proofs that the classes are Borel and that
the relations are analytic, and the version for lifts to a strip, are in its last section (Section 8, pp. 30–33 of
{cite}`LupiniFiveTorus2026`). According to the preprint, one can also obtain Borel maps on the space of trees with the properties of the
theorems from the constructions of the works named above, together with a Borel choice of real-analytic suspensions (pp. 3–4 of
{cite}`LupiniFiveTorus2026`). The assertions of this page that the diffeomorphisms and the flows that are equivalent to their own inverses
form complete analytic sets, and those on larger classes and on Borel invariants, are not stated in the preprint. They follow from its
results, among them the comparison of the two directions of time for the mixing flows (Section 7.2, p. 29 of {cite}`LupiniFiveTorus2026`),
and, for the K-automorphisms, from the symmetry in {prf:ref}`lem-skew-products-over-the-cat-map-and-their-inverses`.
