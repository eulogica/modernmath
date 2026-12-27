(sec-quotient-modules-and-projections)=
# Quotient modules and projections

A submodule $L$ of a module $M$ can be collapsed to a point, which gives the quotient module $M/L$, and it can sometimes be split off from
$M$, so that $M$ is the direct sum of $L$ and another submodule. In a vector space every subspace can be split off. In a module this may
fail: the subgroup $2\mathbb{Z}$ of $\mathbb{Z}$ has no complement, since any two nonzero subgroups of $\mathbb{Z}$ have a nonzero element
in common.

This page contains the quotient module ({prf:ref}`def-quotient-module`) with its linear maps and its submodules
({prf:ref}`prop-maps-out-of-quotient-modules` and {prf:ref}`prop-submodules-of-quotient-modules`); the three isomorphism theorems
({prf:ref}`thm-isomorphism-theorems-for-modules`); the correspondence between decompositions into two summands and idempotent
endomorphisms ({prf:ref}`thm-projections-and-idempotents`), with the uniqueness of complements up to isomorphism
({prf:ref}`prop-complements-and-quotients`) and the submodules that are invariant under an endomorphism
({prf:ref}`prop-idempotents-and-invariant-submodules`); and Goursat's lemma, which describes all submodules of a product of two
modules ({prf:ref}`thm-goursat-lemma-for-modules`).

**Conventions.** On this page $R$ is a ring with unit element, which need not be commutative, and modules are left modules over
$R$. A *linear map* is a homomorphism of modules. Linear maps, also endomorphisms, are written on the left of their arguments, and
$g\circ f$, or $gf$ for endomorphisms, means that $f$ is applied first. The module $M$ is the *direct sum* $L\oplus L'$ of its
submodules $L$ and $L'$ if $L+L'=M$ and $L\cap L'=0$. Then $L'$ is a *complement* of $L$, and every element of $M$ is in exactly one
way a sum $x+x'$ with $x\in L$ and $x'\in L'$.

(sec-quotient-modules)=
## Quotient modules

:::{prf:definition} Quotient module
:label: def-quotient-module

Let $L$ be a submodule of a module $M$. The *quotient module* $M/L$ is the set of the cosets $x+L=\{x+l:l\in L\}$ with $x\in M$, with
the operations

$$
(x+L)+(y+L)=(x+y)+L,\qquad r(x+L)=rx+L\qquad(x,y\in M,\ r\in R).
$$

The map $q\colon M\to M/L$, $q(x)=x+L$, is the *quotient map*. It is linear and surjective, and its kernel is $L$.
:::

The operations are well defined: if $x-x'$ and $y-y'$ are in $L$, then so are $(x+y)-(x'+y')$ and $rx-rx'$.

:::{prf:proposition} Linear maps on a quotient module
:label: prop-maps-out-of-quotient-modules

Let $L$ be a submodule of $M$ with the quotient map $q\colon M\to M/L$, and let $f\colon M\to N$ be a linear map. There is a linear map
$\bar f\colon M/L\to N$ with $f=\bar f\circ q$ if and only if $L\subseteq\ker f$. In this case $\bar f$ is unique, its image is the image
of $f$, and its kernel is $q(\ker f)$. So $\bar f$ is injective if and only if $L=\ker f$.
:::

:::{prf:proof}
If $f=\bar f\circ q$, then $f$ is $0$ on $\ker q=L$, and $\bar f(x+L)=f(x)$, so $\bar f$ is unique. Conversely, let $L\subseteq\ker f$. If
$x+L=y+L$, then $x-y\in L$, so $f(x)=f(y)$. So $\bar f(x+L)=f(x)$ defines a map, which is linear because $f$ and $q$ are linear and $q$ is
surjective. Its image is $f(M)$, and $\bar f(x+L)=0$ if and only if $x\in\ker f$. The kernel $q(\ker f)$ is $0$ if and only if
$\ker f\subseteq L$.
:::

:::{prf:theorem} Isomorphism theorems for modules
:label: thm-isomorphism-theorems-for-modules

1. For every linear map $f\colon M\to N$ the map $x+\ker f\mapsto f(x)$ is an isomorphism from $M/\ker f$ to $f(M)$.
1. If $L$ and $P$ are submodules of $M$, then $x+(L\cap P)\mapsto x+P$ is an isomorphism from $L/(L\cap P)$ to $(L+P)/P$.
1. If $L\subseteq P$ are submodules of $M$, then $P/L$ is a submodule of $M/L$, and $(x+L)+P/L\mapsto x+P$ is an isomorphism from
   $(M/L)/(P/L)$ to $M/P$.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-maps-out-of-quotient-modules` for $L=\ker f$.

(2) The map $L\to(L+P)/P$, $x\mapsto x+P$, is linear with the kernel $L\cap P$. It is surjective, because $(x+y)+P=x+P$ for $x\in L$ and
$y\in P$. So (1) gives the isomorphism.

(3) By {prf:ref}`prop-maps-out-of-quotient-modules` there is a linear map $M/L\to M/P$ with $x+L\mapsto x+P$. It is surjective, and
its kernel is the set of the cosets $x+L$ with $x\in P$, which is $P/L$. So (1) gives the isomorphism.
:::

These are cases of the isomorphism theorems of universal algebra ({prf:ref}`thm-isomorphism-theorems-for-algebras`).

:::{prf:proposition} Submodules of a quotient module
:label: prop-submodules-of-quotient-modules

Let $L$ be a submodule of $M$ with the quotient map $q\colon M\to M/L$.

1. The maps $P\mapsto P/L=q(P)$ and $Q\mapsto q^{-1}(Q)$ are mutually inverse bijections, which preserve inclusions, between the
   submodules $P$ of $M$ with $L\subseteq P$ and the submodules $Q$ of $M/L$.
1. If $L\subseteq P$ are submodules of $M$ and $M/L$ is finite, then $|M/L|=|P/L|\cdot|M/P|$. In particular $|M|=|L|\cdot|M/L|$ if $M$
   is finite.
:::

:::{prf:proof}
(1) Images and inverse images of submodules under a linear map are submodules, and both maps preserve inclusions. We have $q(q^{-1}(Q))=Q$
because $q$ is surjective. If $L\subseteq P$ and $q(x)=q(y)$ with $y\in P$, then $x-y\in L\subseteq P$, so $x\in P$; hence
$q^{-1}(q(P))=P$.

(2) If $M$ is finite, it is the disjoint union of the $|M/L|$ cosets of $L$, and each of them has $|L|$ elements. This is the second
statement. The first one is the second one for the submodule $P/L$ of $M/L$, whose quotient has $|M/P|$ elements by
{prf:ref}`thm-isomorphism-theorems-for-modules`(3).
:::

(sec-projections-and-complements)=
## Projections and complements

An endomorphism $e$ of a module is *idempotent* if $e^2=e$. If $M=L\oplus L'$, then the map

$$
p\colon M\to M,\qquad p(x+x')=x\qquad(x\in L,\ x'\in L')
$$

is called the *projection* onto $L$ along $L'$.

:::{prf:theorem} Projections and idempotents
:label: thm-projections-and-idempotents

Let $M$ be a module.

1. If $M=L\oplus L'$, then the projection $p$ onto $L$ along $L'$ is an idempotent endomorphism of $M$ with the image $L$ and the
   kernel $L'$. We have $p(x)=x$ if and only if $x\in L$, and $\mathrm{id}_M-p$ is the projection onto $L'$ along $L$.
1. If $e$ is an idempotent endomorphism of $M$, then $M=e(M)\oplus\ker e$, and $e$ is the projection onto $e(M)$ along $\ker e$. So
   $(L,L')\mapsto p$ is a bijection from the set of the pairs of submodules with $M=L\oplus L'$ to the set of the idempotent endomorphisms
   of $M$.
1. Let $L$ be a submodule of $M$. Then $f\mapsto\ker f$ is a bijection from the set of the linear maps $f\colon M\to L$ with $f(x)=x$
   for every $x\in L$ to the set of the complements of $L$.
:::

:::{prf:proof}
(1) The map $p$ is linear, because the components of a sum and of a multiple are the sums and the multiples of the components. It takes
$x\in L$ to $x$ and $x'\in L'$ to $0$. So $p^2=p$, and the image is $L$. If $p(x+x')=0$, then $x=0$, so the kernel is $L'$. The element
$y=x+x'$ satisfies $p(y)=y$ if and only if $x'=0$. Finally $y-p(y)=x'$.

(2) Every $y\in M$ is the sum of $e(y)$ and $y-e(y)$, and $e(y-e(y))=e(y)-e^2(y)=0$. If $e(y)\in\ker e$, then $e(y)=e^2(y)=0$. So
$M=e(M)\oplus\ker e$, and the component of $y$ in $e(M)$ is $e(y)$. The map $(L,L')\mapsto p$ is injective, since $L$ and $L'$ are the
image and the kernel of $p$, and we have just seen that it is surjective.

(3) If $f$ is such a map, let $e$ be the endomorphism $x\mapsto f(x)$ of $M$. It is idempotent with the image $L$ and the kernel $\ker f$,
so $\ker f$ is a complement of $L$ by (2). By (1) and (2) every complement $L'$ of $L$ comes in this way from exactly one $f$, given by
the projection onto $L$ along $L'$.
:::

:::{prf:proposition} Complements and quotients
:label: prop-complements-and-quotients

Let $M=L\oplus L'$, and let $q\colon M\to M/L$ be the quotient map.

1. The restriction of $q$ to $L'$ is an isomorphism from $L'$ to $M/L$. Its inverse takes $x+L$ to the image of $x$ under the
   projection onto $L'$ along $L$. So any two complements of $L$ are isomorphic.
1. For linear maps $f\colon L\to N$ and $g\colon L'\to N$ there is exactly one linear map $h\colon M\to N$ whose restrictions to $L$
   and $L'$ are $f$ and $g$. Its image is $f(L)+g(L')$.
:::

:::{prf:proof}
(1) Let $p'\colon M\to L'$ be the map given by the projection onto $L'$ along $L$. It is surjective with the kernel $L$ by
{prf:ref}`thm-projections-and-idempotents`(1). So by {prf:ref}`prop-maps-out-of-quotient-modules` it gives an isomorphism
$M/L\to L'$, $x+L\mapsto p'(x)$. As $p'(x)=x$ for $x\in L'$, the inverse is the restriction of $q$.

(2) The map must be $h(x+x')=f(x)+g(x')$ for $x\in L$ and $x'\in L'$, and this formula defines a linear map. Its image is the set of the
sums $f(x)+g(x')$.
:::

:::{prf:proposition} Idempotents and invariant submodules
:label: prop-idempotents-and-invariant-submodules

Let $e$ be an idempotent endomorphism of $M$, and let $t$ be an endomorphism of $M$.

1. We have $t(e(M))\subseteq e(M)$ if and only if $ete=te$.
1. We have $t(\ker e)\subseteq\ker e$ if and only if $ete=et$.
1. The endomorphisms $e$ and $t$ commute if and only if $t$ maps each of the two submodules $e(M)$ and $\ker e$ into itself.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-projections-and-idempotents` an element $y$ of $M$ is in $e(M)$ if and only if $e(y)=y$. So
$t(e(M))\subseteq e(M)$ says that $e(t(e(x)))=t(e(x))$ for every $x\in M$.

(2) The kernel of $e$ is the image of $\mathrm{id}_M-e$. So the inclusion says that $et(\mathrm{id}_M-e)=0$, that is, $et=ete$.

(3) If $et=te$, then $ete=te^2=te$ and $ete=e^2t=et$, so both submodules are mapped into themselves by (1) and (2). Conversely, in this
case $te=ete=et$.
:::

(sec-submodules-of-a-product)=
## Submodules of a product

A submodule of $M\times N$ need not be a product of a submodule of $M$ and a submodule of $N$. For example, the graph of a linear map
$M\to N$ is a submodule of $M\times N$. Goursat's lemma says that every submodule is made from products and from the graph of an
isomorphism.

:::{prf:theorem} Goursat's lemma
:label: thm-goursat-lemma-for-modules

Let $M$ and $N$ be modules.

1. Let $D$ be a submodule of $M\times N$. Let $M_1$ and $N_1$ be the images of $D$ under the projections of $M\times N$ to $M$ and to
   $N$, and let

   $$
   M_2=\{x\in M:(x,0)\in D\},\qquad N_2=\{y\in N:(0,y)\in D\}.
   $$

   Then $M_2\subseteq M_1$ and $N_2\subseteq N_1$ are submodules, and there is exactly one isomorphism $\theta\colon M_1/M_2\to N_1/N_2$ with
   $\theta(x+M_2)=y+N_2$ for every $(x,y)\in D$. Moreover

   $$
   D=\{(x,y)\in M_1\times N_1:\theta(x+M_2)=y+N_2\}.
   $$

1. Conversely, let $M_2\subseteq M_1$ be submodules of $M$, let $N_2\subseteq N_1$ be submodules of $N$, and let
   $\theta\colon M_1/M_2\to N_1/N_2$ be an isomorphism. Then the last formula in (1) defines a submodule $D$ of $M\times N$, and the
   construction in (1) gives back $M_1$, $M_2$, $N_1$, $N_2$, and $\theta$.
:::

:::{prf:proof}
(1) The sets $M_1$, $N_1$, $M_2$, and $N_2$ are images and inverse images of submodules under linear maps, so they are submodules. Let
$\pi\colon D\to M_1$, $\pi(x,y)=x$, and $\rho\colon D\to N_1/N_2$, $\rho(x,y)=y+N_2$. Both maps are linear and surjective. If
$\pi(x,y)\in M_2$, then $(x,0)\in D$, so $(0,y)=(x,y)-(x,0)\in D$ and $y\in N_2$. If $y\in N_2$, then $(x,0)=(x,y)-(0,y)\in D$, so
$x\in M_2$. So the surjective linear map $D\to M_1/M_2$, $(x,y)\mapsto x+M_2$, has the same kernel as $\rho$. By
{prf:ref}`prop-maps-out-of-quotient-modules` both modules $M_1/M_2$ and $N_1/N_2$ are isomorphic to the quotient of $D$ by this
kernel, with the isomorphisms given by the two maps. The composition of the inverse of the first isomorphism with the second one is an
isomorphism $\theta$ with $\theta(x+M_2)=y+N_2$ for $(x,y)\in D$. It is unique, because every element of $M_1$ is the first component of
an element of $D$.

If $(x,y)\in M_1\times N_1$ and $\theta(x+M_2)=y+N_2$, choose $y'$ with $(x,y')\in D$. Then $y+N_2=y'+N_2$, so $(0,y-y')\in D$, and
$(x,y)=(x,y')+(0,y-y')\in D$.

(2) The set $D$ is the inverse image of the graph of $\theta$ under the linear map $M_1\times N_1\to M_1/M_2\times N_1/N_2$, so it is a
submodule. As $\theta$ is defined on all of $M_1/M_2$ and is surjective, the projections of $D$ are $M_1$ and $N_1$. We have $(x,0)\in D$
if and only if $\theta(x+M_2)=0$, that is, $x\in M_2$, because $\theta$ is injective; and $(0,y)\in D$ if and only if $y\in N_2$. The
isomorphism of (1) for $D$ is $\theta$ by its uniqueness.
:::

For example, let $M$ and $N$ be simple modules ({prf:ref}`def-semisimple-module`) that are not isomorphic. Then the isomorphism
$\theta$ can only be the map between two zero modules, so $D=M_1\times N_1$, and the only submodules of $M\times N$ are $0$, $M\times0$,
$0\times N$, and $M\times N$. If $M$ and $N$ are simple and isomorphic, there are in addition the graphs of the isomorphisms $M\to N$.

% history

Goursat's paper of 1889 determines the finite groups of orthogonal substitutions in four variables. They are obtained from pairs of finite
groups of linear substitutions in one variable, and Goursat asks in how many ways the elements of two such groups can be associated so
that the pairs form a group. The answer is that both groups have normal subgroups of the same index with isomorphic quotients, and that
the elements which correspond to the same element of the quotient are combined (Sections 11 and 12, pp. 42–48 of {cite}`Goursat1889`).
According to Bauer, Sen, and Zvengrowski, Lambek was the first to attribute the lemma to Goursat, and Lambek had learned of the paper from
Coxeter (Introduction of {cite}`BauerSenZvengrowski2015`). Caprace and de la Harpe refer to a book of Lambek for the statement on modules
(Section 3 of {cite}`CapraceDeLaHarpe2020`).

The sections on quotients and on projections follow Knapp's book. For modules over any ring it has the first isomorphism of
{prf:ref}`thm-isomorphism-theorems-for-modules` as a corollary of the factorisation of linear maps, the second one under the name
second isomorphism theorem, and the third one together with the correspondence between submodules under the name first isomorphism theorem
(Chapter VIII, Section 1, pp. 378–379 of {cite}`Knapp2016a`). Projections and the subspaces that are invariant under a linear map are treated
for vector spaces (Chapter V, Section 4, pp. 226–228 of {cite}`Knapp2016a`), and the proofs need no change for modules.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra`. Quotient modules are in the
files of `Quotient`, and the isomorphism theorems are in `Isomorphisms.lean` (all by Johannes Hölzl, Mario Carneiro,
Kevin Buzzard, and Yury Kudryashov), projections and complements in `Projection.lean` (by Yury Kudryashov), and Goursat's lemma
in `Goursat.lean` (by David Loeffler). In Mathlib a submodule that is contained in another one is not regarded as a submodule of
it without a change of its type, so the quotients $P/L$, $L/(L\cap P)$, and $(L+P)/P$ are written with inverse images and images of
submodules.
