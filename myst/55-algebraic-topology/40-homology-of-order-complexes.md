(sec-homology-of-order-complexes)=
# Reduced homology of order complexes


The reduced homology of a partially ordered set is computed from its finite chains, the empty chain included, and it measures the holes of
the simplicial complex whose simplices are the nonempty finite chains. For example, the six proper nonempty subsets of $\{0,1,2\}$, ordered
by inclusion, form a hexagon in which the one-element subsets and the two-element subsets alternate. So their reduced homology is that of a
circle: one copy of the coefficient ring in degree $1$, and zero in all other degrees. The empty chain has degree $-1$. It gives a nonzero
module in this degree to the empty partially ordered set, and to no other one. Thanks to this convention many statements need no exceptions.
For instance, the removal of a minimal element $x$ leads to a long exact sequence, whose third term is the homology of the set of the
elements above $x$ in one degree lower, and this is true also if there are no elements above $x$.

This page contains, as its main results, the theorem that two comparable monotone maps induce the same homomorphisms, with its consequence
for monotone retractions ({prf:ref}`prop-comparable-monotone-maps`); the vanishing of the reduced homology of a partially ordered set with a
least or a greatest element ({prf:ref}`cor-reduced-homology-of-a-cone`); the long exact sequence of the deletion of a minimal or a maximal
element ({prf:ref}`prop-deletion-of-a-minimal-element`), with its consequence for finite lower sets and finite upper sets
({prf:ref}`cor-deletion-of-a-lower-set`); and Quillen's fibre lemma for homology ({prf:ref}`thm-quillen-fibre-lemma-for-homology`).

It also contains the definition of the reduced homology ({prf:ref}`def-reduced-homology-of-a-partially-ordered-set`); the boundary of weakly
increasing sequences ({prf:ref}`lem-weakly-increasing-sequences`); the homomorphisms that monotone maps induce
({prf:ref}`prop-monotone-maps-and-reduced-homology`); the comparison with the homology of the nerve and of the realisation
({prf:ref}`prop-reduced-homology-and-the-nerve`); the opposite order ({prf:ref}`prop-reduced-homology-of-the-opposite-order`); disjoint
unions ({prf:ref}`prop-reduced-homology-of-disjoint-unions`); the degrees $-1$ and $0$, and the degrees above the dimension
({prf:ref}`prop-reduced-homology-in-low-degrees`); the reduced Euler characteristic
({prf:ref}`def-reduced-euler-characteristic-of-a-partially-ordered-set`), its computation by homology, its values for open intervals, which
are the values of the Möbius function, and partially ordered sets without chains of three elements
({prf:ref}`prop-reduced-euler-characteristic`); and examples from sets and from vector spaces
({prf:ref}`ex-reduced-homology-of-partially-ordered-sets`).

**Conventions.** A chain is a totally ordered subset, as in {prf:ref}`def-chain-partial-order`, and the empty set is a chain. Subsets of a
partially ordered set $P$ carry the induced order. For $x\in P$ we write $P_{>x}=\{y\in P:y>x\}$ and $P_{<x}=\{y\in P:y<x\}$. The set $P$
with the opposite order is $P^{\mathrm{op}}$. Partially ordered sets may be infinite unless we say that they are finite.

(sec-augmented-chain-complex-of-an-ordered-set)=
## The augmented chain complex

:::{prf:definition} Reduced homology of a partially ordered set
:label: def-reduced-homology-of-a-partially-ordered-set

Let $k$ be a commutative ring, and let $P$ be a partially ordered set. For $n\geq-1$ let $S_n(P)$ be the set of the chains of $P$ with $n+1$
elements. So $S_{-1}(P)=\{\varnothing\}$. For $n\geq0$ the elements of $S_n(P)$ are the $n$-dimensional simplices of the order complex
$\operatorname{Ch}(P)$, and we write them as $x_0<\dots<x_n$, or $(x_0<\dots<x_n)$. The *augmented chain complex* $\widetilde C(P;k)$
consists of the free $k$-modules $\widetilde C_n(P;k)$ with the bases $S_n(P)$ for $n\geq-1$, of the zero modules for $n<-1$, and of the
differentials with

$$
\partial(x_0<\dots<x_n)=\sum_{i=0}^n(-1)^i(x_0<\dots<\widehat{x_i}<\dots<x_n)\qquad\text{for }n\geq0,
$$

where the hat means that $x_i$ is omitted. So $\partial(x_0)=\varnothing$ for $x_0\in P$. The *reduced homology* of $P$ with coefficients in
$k$ consists of the modules $\widetilde H_n(P;k)=H_n(\widetilde C(P;k))$ for $n\in\mathbb{Z}$.
:::

We have to check that $\partial\circ\partial=0$. Let $c$ be a chain with the elements $x_0<\dots<x_n$, where $n\geq1$, and let $i<j$. The
chain that arises from $c$ by omitting $x_i$ and $x_j$ occurs twice in $\partial\partial c$. If $x_j$ is omitted first, then it has the sign
$(-1)^j(-1)^i$. If $x_i$ is omitted first, then $x_j$ is in the position $j-1$ of the remaining chain, and the sign is $(-1)^i(-1)^{j-1}$.
The two terms cancel. For $n=1$ this is the equation $\partial\partial(x_0<x_1)=\varnothing-\varnothing=0$, and for $n\leq0$ there is
nothing to check, because $\widetilde C_{-2}(P;k)=0$.

For example, $\widetilde C(\varnothing;k)$ is the module $k$ in degree $-1$. So $\widetilde H_{-1}(\varnothing;k)=k$, and $\widetilde
H_n(\varnothing;k)=0$ for $n\neq-1$. If $P$ has exactly one element $x$, then $\partial$ maps the basis element $x$ of $\widetilde C_0(P;k)$
to the basis element $\varnothing$ of $\widetilde C_{-1}(P;k)$, and so $\widetilde H_n(P;k)=0$ for all $n\in\mathbb{Z}$.

:::{prf:lemma} Weakly increasing sequences
:label: lem-weakly-increasing-sequences

Let $k$ be a commutative ring, and let $P$ be a partially ordered set. For $n\geq0$ and elements $y_0\leq\dots\leq y_n$ of $P$ let $\langle
y_0,\dots,y_n\rangle\in\widetilde C_n(P;k)$ be the chain $y_0<\dots<y_n$ if these elements are pairwise different, and zero otherwise. For
the empty sequence let $\langle\,\rangle=\varnothing\in\widetilde C_{-1}(P;k)$. Then for all $n\geq0$ and all elements $y_0\leq\dots\leq
y_n$ of $P$

$$
\partial\langle y_0,\dots,y_n\rangle=\sum_{i=0}^n(-1)^i\langle y_0,\dots,\widehat{y_i},\dots,y_n\rangle.
$$ (eq-boundary-of-a-weakly-increasing-sequence)
:::

:::{prf:proof}
If the elements are pairwise different, then this is the definition of $\partial$. Otherwise the left-hand side is zero, and there is an
index $j<n$ with $y_j=y_{j+1}$, because $y_p=y_q$ with $p<q$ and $y_p\leq y_{p+1}\leq y_q$ imply $y_p=y_{p+1}$. For $i\notin\{j,j+1\}$ the
sequence without $y_i$ still contains $y_j$ and $y_{j+1}$, so its term is zero. The sequence without $y_j$ is equal to the sequence without
$y_{j+1}$, and the two terms have opposite signs. So the right-hand side is zero as well.
:::

:::{prf:proposition} Monotone maps
:label: prop-monotone-maps-and-reduced-homology

Let $k$ be a commutative ring, and let $f\colon P\to Q$ be a monotone map of partially ordered sets.

1. There is a chain map $f_*\colon\widetilde C(P;k)\to\widetilde C(Q;k)$ with $f_*(\varnothing)=\varnothing$ and $f_*(x_0<\dots<x_n)=\langle
   f(x_0),\dots,f(x_n)\rangle$ for $n\geq0$. So $f$ induces homomorphisms $f_*\colon\widetilde H_n(P;k)\to\widetilde H_n(Q;k)$ for all
   $n\in\mathbb{Z}$.
1. We have $(\mathrm{id}_P)_*=\mathrm{id}$, and $(g\circ f)_*=g_*\circ f_*$ for every monotone map $g\colon Q\to R$ of partially ordered
   sets.
1. If $P$ is a subset of $Q$ with the induced order and $f$ is the inclusion, then $f_*$ is an isomorphism from $\widetilde C(P;k)$ onto the
   subcomplex of $\widetilde C(Q;k)$ that is spanned by the chains of $Q$ that are contained in $P$.
:::

:::{prf:proof}
(1) Since $f$ is monotone, $f(x_0)\leq\dots\leq f(x_n)$. By {eq}`eq-boundary-of-a-weakly-increasing-sequence`, in
{prf:ref}`lem-weakly-increasing-sequences`, the boundary of $\langle f(x_0),\dots,f(x_n)\rangle$ is $\sum_i(-1)^i\langle
f(x_0),\dots,\widehat{f(x_i)},\dots,f(x_n)\rangle$, and this is the image of $\partial(x_0<\dots<x_n)$ under $f_*$.

(2) The first assertion is clear from the definition. For the second one let $x_0<\dots<x_n$ be a chain of $P$. If the elements $f(x_i)$ are
pairwise different, then both sides map the chain to $\langle g(f(x_0)),\dots,g(f(x_n))\rangle$. If two of them are equal, then so are their
images under $g$, and both sides map the chain to zero. The homomorphisms of the homology modules have the same properties by
{prf:ref}`prop-homology-functor`(1).

(3) The map $f_*$ sends the basis $S_n(P)$ injectively to the set of those chains in $S_n(Q)$ that are contained in $P$.
:::

We identify $\widetilde C(P;k)$ with this subcomplex if $P$ is a subset of $Q$ with the induced order.

:::{prf:proposition} Comparison with the nerve and the realisation
:label: prop-reduced-homology-and-the-nerve

Let $k$ be a commutative ring, let $P$ be a partially ordered set, and let $NP$ be the nerve of $P$.

1. The modules $\widetilde C_n(P;k)$ with $n\geq0$ and the differentials between them form the complex $N(NP;k)$ of
   {prf:ref}`thm-nondegenerate-chains`, if we identify a nondegenerate $n$-simplex $y\colon[n]\to P$ of $NP$ with the chain $y([n])$.
1. There are isomorphisms $\widetilde H_n(P;k)\cong H_n(NP;k)$ for $n\geq1$ and an exact sequence

   $$
     0\to\widetilde H_0(P;k)\to H_0(NP;k)\xrightarrow{\varepsilon}k\to\widetilde H_{-1}(P;k)\to0,
   $$

   in which $\varepsilon$ maps the class of every element of $P$ to $1$. If $P$ is not empty, then $\widetilde H_{-1}(P;k)=0$ and
   $H_0(NP;k)\cong\widetilde H_0(P;k)\oplus k$.
1. Let $X=|{\operatorname{Ch}(P)}|$ be the realisation of the order complex. Then $\widetilde H_n(P;k)$ is isomorphic to the singular
   homology $H_n(X;k)$ for $n\geq1$, and $\widetilde H_0(P;k)$ and $\widetilde H_{-1}(P;k)$ are isomorphic to the kernel and to the cokernel
   of the homomorphism from $H_0(X;k)$ to the homology $H_0(\{*\};k)$ of a point that is induced by the map $X\to\{*\}$. In particular, if
   $Q$ is a partially ordered set such that $|{\operatorname{Ch}(P)}|$ and $|{\operatorname{Ch}(Q)}|$ are homotopy equivalent, then
   $\widetilde H_n(P;k)\cong\widetilde H_n(Q;k)$ for all $n\in\mathbb{Z}$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-ordered-simplicial-complex`(1) and (3) the nondegenerate $n$-simplices of $NP$ are the injective monotone maps
$y\colon[n]\to P$, and $y\mapsto y([n])$ is a bijection from their set to $S_n(P)$. The face $d_iy$ omits the element $y(i)$. It is again
injective, hence nondegenerate. So the formula for the differential in {prf:ref}`thm-nondegenerate-chains` contains all indices $i$, and it
is the formula in {prf:ref}`def-reduced-homology-of-a-partially-ordered-set`.

(2) By {prf:ref}`thm-nondegenerate-chains`(1) the modules $H_n(NP;k)$ are the homology modules of the complex $N(NP;k)$, where the class of
a vertex corresponds to the class of the same vertex. For $n\geq1$ the kernel of $\partial$ on $\widetilde C_n(P;k)$ and the image of
$\widetilde C_{n+1}(P;k)$ are the same in both complexes. Moreover $H_0(NP;k)=\widetilde C_0(P;k)/\partial\widetilde C_1(P;k)$. The
differential $\partial\colon\widetilde C_0(P;k)\to\widetilde C_{-1}(P;k)=k$ vanishes on $\partial\widetilde C_1(P;k)$. It induces the
homomorphism $\varepsilon$, whose kernel is $\widetilde H_0(P;k)$ and whose cokernel is $\widetilde H_{-1}(P;k)$. If there is an element
$x\in P$, then $\varepsilon$ is surjective, and the homomorphism $k\to H_0(NP;k)$ that maps $1$ to the class of $x$ splits the exact
sequence.

(3) By {prf:ref}`prop-ordered-simplicial-complex`(3) and {prf:ref}`thm-realisation-simplicial-complex`(2) the space $|NP|$ is homeomorphic
to $X$. So $H_n(NP;k)\cong H_n(X;k)$ for all $n$, by {prf:ref}`thm-homology-of-realisation`, and this gives the assertion for $n\geq1$. Let
$T=\{*\}$ be the partially ordered set with one element. The space $|{\operatorname{Ch}(T)}|$ is a point, and the map $P\to T$ induces a
commutative square of the modules $H_0(NP;k)$, $H_0(NT;k)$, $H_0(|NP|;k)$, and $H_0(|NT|;k)$, in which the vertical maps are the
isomorphisms of {prf:ref}`thm-homology-of-realisation`. We have $\widetilde H_0(T;k)=0=\widetilde H_{-1}(T;k)$, so $\varepsilon\colon
H_0(NT;k)\to k$ is an isomorphism by (2). Its composite with $H_0(NP;k)\to H_0(NT;k)$ is the map $\varepsilon$ of $P$, because it maps the
class of every element of $P$ to $1$. So the kernel and the cokernel of $\varepsilon$ are isomorphic to those of $H_0(X;k)\to H_0(\{*\};k)$.
Finally, let $h\colon|{\operatorname{Ch}(P)}|\to|{\operatorname{Ch}(Q)}|$ be a homotopy equivalence. By
{prf:ref}`thm-homology-homotopy-invariance`(3) it induces isomorphisms of the homology modules, and its composite with the map from
$|{\operatorname{Ch}(Q)}|$ to a point is the map from $|{\operatorname{Ch}(P)}|$ to a point.
:::

So the reduced homology of $P$ depends only on the homotopy type of the realisation of the order complex. It is also called the reduced
homology of the order complex $\operatorname{Ch}(P)$.

(sec-comparable-maps-and-reduced-homology)=
## Comparable maps, opposite orders, and disjoint unions

:::{prf:proposition} Comparable monotone maps
:label: prop-comparable-monotone-maps

Let $k$ be a commutative ring, and let $P$ and $Q$ be partially ordered sets.

1. Let $f,g\colon P\to Q$ be monotone maps with $f(x)\leq g(x)$ for all $x\in P$. Then the chain maps $f_*,g_*\colon\widetilde
   C(P;k)\to\widetilde C(Q;k)$ are chain homotopic. So $f$ and $g$ induce the same homomorphisms $\widetilde H_n(P;k)\to\widetilde H_n(Q;k)$
   for all $n\in\mathbb{Z}$.
1. Suppose that $Q$ is a subset of $P$ with the induced order. Let $r\colon P\to Q$ be a monotone map with $r(x)=x$ for all $x\in Q$ such
   that $r(x)\leq x$ for all $x\in P$, or $r(x)\geq x$ for all $x\in P$. Then the inclusion $Q\to P$ induces isomorphisms $\widetilde
   H_n(Q;k)\to\widetilde H_n(P;k)$ for all $n\in\mathbb{Z}$, and their inverses are induced by $r$.
:::

:::{prf:proof}
(1) Let $x_0<\dots<x_n$ be a chain of $P$ with $n\geq0$, and let $a_i=f(x_i)$ and $b_i=g(x_i)$. For $0\leq i\leq n$ we have
$a_0\leq\dots\leq a_i\leq b_i\leq\dots\leq b_n$. With the notation of {prf:ref}`lem-weakly-increasing-sequences` we define
$s(\varnothing)=0$ and

$$
s(x_0<\dots<x_n)=\sum_{i=0}^n(-1)^i\langle a_0,\dots,a_i,b_i,\dots,b_n\rangle\in\widetilde C_{n+1}(Q;k).
$$

We claim that $\partial\circ s+s\circ\partial=g_*-f_*$. In degree $-1$ both sides are zero, because $s(\varnothing)=0$ and
$f_*(\varnothing)=\varnothing=g_*(\varnothing)$. Let $c=(x_0<\dots<x_n)$ with $n\geq0$. In the sequence $a_0,\dots,a_i,b_i,\dots,b_n$ the
element $a_j$ has the position $j$, and $b_j$ has the position $j+1$. So {eq}`eq-boundary-of-a-weakly-increasing-sequence` gives

$$
\begin{aligned}
\partial(s(c))={}&\sum_{0\leq j\leq i\leq n}(-1)^{i+j}\langle a_0,\dots,\widehat{a_j},\dots,a_i,b_i,\dots,b_n\rangle\\
&-\sum_{0\leq i\leq j\leq n}(-1)^{i+j}\langle a_0,\dots,a_i,b_i,\dots,\widehat{b_j},\dots,b_n\rangle.
\end{aligned}
$$

For $0\leq i\leq n+1$ let $u_i=\langle a_0,\dots,a_{i-1},b_i,\dots,b_n\rangle$. The terms with $j=i$ are $u_i$ in the first sum and
$u_{i+1}$ in the second sum. Together they contribute

$$
\sum_{i=0}^n(u_i-u_{i+1})=u_0-u_{n+1}=\langle b_0,\dots,b_n\rangle-\langle a_0,\dots,a_n\rangle=g_*(c)-f_*(c).
$$

We compare the other terms with $s(\partial(c))$. If $n=0$, then there are no other terms, and $s(\partial(c))=s(\varnothing)=0$. Let
$n\geq1$. In the chain that arises from $c$ by omitting $x_j$, the element $x_i$ has the position $i$ if $i<j$, and the position $i-1$ if
$i>j$. Hence

$$
\begin{aligned}
s(\partial(c))={}&\sum_{0\leq i<j\leq n}(-1)^{i+j}\langle a_0,\dots,a_i,b_i,\dots,\widehat{b_j},\dots,b_n\rangle\\
&-\sum_{0\leq j<i\leq n}(-1)^{i+j}\langle a_0,\dots,\widehat{a_j},\dots,a_i,b_i,\dots,b_n\rangle.
\end{aligned}
$$

This is the negative of the sum of the terms with $j\neq i$ in $\partial(s(c))$, and the claim follows. So $s$ is a chain homotopy from
$g_*$ to $f_*$, and the second assertion follows from {prf:ref}`prop-chain-homotopy`(2).

(2) Let $j\colon Q\to P$ be the inclusion. Then $r\circ j=\mathrm{id}_Q$, and the monotone map $j\circ r\colon P\to P$ is comparable with
$\mathrm{id}_P$ at every element of $P$. By (1) and {prf:ref}`prop-monotone-maps-and-reduced-homology`(2) the homomorphisms $r_*\circ j_*$
and $j_*\circ r_*$ are the identities of $\widetilde H_n(Q;k)$ and of $\widetilde H_n(P;k)$.
:::

For example, let $c$ be a closure operator on $P$ ({prf:ref}`def-closure-operator`). It maps $P$ onto the set $P_c$ of the closed elements,
it is the identity on $P_c$, and $x\leq c(x)$ for all $x\in P$. So the inclusion $P_c\to P$ induces isomorphisms of the reduced homology.

:::{prf:corollary} Least and greatest elements
:label: cor-reduced-homology-of-a-cone

Let $k$ be a commutative ring, and let $P$ be a partially ordered set.

1. If $P$ has a least element or a greatest element, then $\widetilde H_n(P;k)=0$ for all $n\in\mathbb{Z}$.
1. More generally, let $a\in P$, and let $h\colon P\to P$ be a monotone map such that $x\leq h(x)$ and $a\leq h(x)$ for all $x\in P$, or
   such that $h(x)\leq x$ and $h(x)\leq a$ for all $x\in P$. Then $\widetilde H_n(P;k)=0$ for all $n\in\mathbb{Z}$.
:::

:::{prf:proof}
(2) Let $e\colon P\to P$ be the constant map with the value $a$. In the first case $\mathrm{id}_P$ and $e$ are both below $h$, and in the
second case they are both above $h$. So $\mathrm{id}_P$, $h$, and $e$ induce the same endomorphism of $\widetilde H_n(P;k)$ by
{prf:ref}`prop-comparable-monotone-maps`(1), and this is the identity. The map $e$ factors through the subset $\{a\}$. So by
{prf:ref}`prop-monotone-maps-and-reduced-homology`(2) the endomorphism factors through $\widetilde H_n(\{a\};k)$. This module is zero,
because $\partial\colon\widetilde C_0(\{a\};k)\to\widetilde C_{-1}(\{a\};k)$ maps the only basis element $a$ to the only basis element
$\varnothing$, and the other modules of $\widetilde C(\{a\};k)$ are zero. So the identity of $\widetilde H_n(P;k)$ is zero.

(1) If $a$ is the least element of $P$, then $h=\mathrm{id}_P$ satisfies the first condition in (2). If $a$ is the greatest element, then it
satisfies the second one.
:::

Part (2) applies in particular if there is an element $a\in P$ such that for every $x\in P$ the set $\{x,a\}$ has a least upper bound $h(x)$
in $P$. Then $h$ is monotone: for $x\leq y$ the element $h(y)$ is an upper bound of $\{x,a\}$, and so $h(x)\leq h(y)$. In the same way it
applies if the greatest lower bounds of the sets $\{x,a\}$ exist in $P$.

:::{prf:proposition} Opposite order
:label: prop-reduced-homology-of-the-opposite-order

Let $k$ be a commutative ring, let $P$ be a partially ordered set, and let $P^{\mathrm{op}}$ be the same set with the opposite order. The
homomorphisms $\varphi\colon\widetilde C_n(P;k)\to\widetilde C_n(P^{\mathrm{op}};k)$ with $\varphi(\varnothing)=\varnothing$ and

$$
\varphi(x_0<\dots<x_n)=(-1)^{n(n+1)/2}\,(x_n,\dots,x_0)\qquad\text{for }n\geq0,
$$

where $(x_n,\dots,x_0)$ is the chain $\{x_0,\dots,x_n\}$ of $P^{\mathrm{op}}$ in its increasing order, form an isomorphism of complexes. So
$\widetilde H_n(P;k)\cong\widetilde H_n(P^{\mathrm{op}};k)$ for all $n\in\mathbb{Z}$. These isomorphisms commute with the homomorphisms that
are induced by a monotone map $f\colon P\to Q$ of partially ordered sets and by the same map $f\colon P^{\mathrm{op}}\to Q^{\mathrm{op}}$.
:::

:::{prf:proof}
Let $\varepsilon_n=(-1)^{n(n+1)/2}$ for $n\geq-1$. So $\varepsilon_{-1}=1$, and $\varepsilon_n=(-1)^n\varepsilon_{n-1}$ for $n\geq0$. Let
$c=(x_0<\dots<x_n)$ with $n\geq0$, and let $c_i$ be the chain without $x_i$. For a chain $e$ of $P$ let $e^{\mathrm{op}}$ be the same set as
a chain of $P^{\mathrm{op}}$. In $c^{\mathrm{op}}$ the element $x_i$ has the position $n-i$. So

$$
\partial(\varphi(c))=\varepsilon_n\sum_{i=0}^n(-1)^{n-i}c_i^{\mathrm{op}}=\varepsilon_{n-1}\sum_{i=0}^n(-1)^ic_i^{\mathrm{op}}=\varphi(\partial(c)).
$$

Since $\varphi$ maps a basis to a basis up to signs, it is an isomorphism. For a monotone map $f$, both composites map $c$ to
$\varepsilon_nf(c)^{\mathrm{op}}$ if $f$ is injective on $c$, and to zero otherwise.
:::

:::{prf:proposition} Disjoint unions
:label: prop-reduced-homology-of-disjoint-unions

Let $k$ be a commutative ring, let $I$ be a nonempty set, and let the partially ordered set $P$ be the disjoint union of nonempty subsets
$P_i$ with $i\in I$ such that no element of $P_i$ is comparable with an element of $P_j$ if $i\neq j$. Let $K$ be the kernel of the
homomorphism $\bigoplus_{i\in I}k\to k$ that maps $(a_i)_i$ to $\sum_ia_i$. Then the inclusions $P_i\to P$ induce isomorphisms

$$
\bigoplus_{i\in I}\widetilde H_n(P_i;k)\to\widetilde H_n(P;k)\qquad\text{for }n\geq1,
$$

and there is an exact sequence $0\to\bigoplus_{i\in I}\widetilde H_0(P_i;k)\to\widetilde H_0(P;k)\to K\to0$, in which the first map is
induced by the inclusions. It splits, because $K$ is free: for any $i_0\in I$ the elements $e_i-e_{i_0}$ with $i\neq i_0$ form a basis,
where $(e_i)_i$ is the standard basis.
:::

:::{prf:proof}
An element $(a_i)_i$ of $K$ is $\sum_{i\neq i_0}a_i(e_i-e_{i_0})$, because $a_{i_0}=-\sum_{i\neq i_0}a_i$. So these elements generate $K$,
and they are linearly independent.

Every nonempty chain of $P$ is contained in exactly one of the sets $P_i$. So the chain map $\Phi\colon\bigoplus_i\widetilde
C(P_i;k)\to\widetilde C(P;k)$ that is given by the inclusions is an isomorphism in the degrees $n\geq0$. In degree $-1$ it is the
homomorphism $\bigoplus_ik\to k$ of the statement, which is surjective because $I$ is not empty. So there is an exact sequence of complexes

$$
0\to K[-1]\to\bigoplus_{i\in I}\widetilde C(P_i;k)\xrightarrow{\Phi}\widetilde C(P;k)\to0,
$$

where $K[-1]$ is the complex with $K$ in degree $-1$ and zero in all other degrees. By {prf:ref}`prop-homology-functor`(3) the homology of
the complex in the middle is $\bigoplus_i\widetilde H_n(P_i;k)$, and for $n=-1$ it is zero by
{prf:ref}`prop-reduced-homology-and-the-nerve`(2). Now the assertions follow from the long exact sequence of
{prf:ref}`thm-long-exact-homology-sequence`. For $n\geq1$ the modules $H_n(K[-1])$ and $H_{n-1}(K[-1])$ are zero. For $n=0$ the sequence is
$0\to\bigoplus_i\widetilde H_0(P_i;k)\to\widetilde H_0(P;k)\to K\to0$.
:::

(sec-deletion-of-elements-of-an-ordered-set)=
## Deletion of elements

:::{prf:proposition} Deletion of a minimal element
:label: prop-deletion-of-a-minimal-element

Let $k$ be a commutative ring, let $P$ be a partially ordered set, and let $x\in P$.

1. Suppose that $x$ is a minimal element of $P$, and let $P_{>x}=\{y\in P:y>x\}$. Then there is a long exact sequence

   $$
     \begin{aligned}
     \cdots&\to\widetilde H_d(P_{>x};k)\to\widetilde H_d(P\setminus\{x\};k)\to\widetilde H_d(P;k)\\
     &\to\widetilde H_{d-1}(P_{>x};k)\to\widetilde H_{d-1}(P\setminus\{x\};k)\to\cdots
     \end{aligned}
   $$

   for $d\in\mathbb{Z}$, in which the homomorphisms $\widetilde H_d(P_{>x};k)\to\widetilde H_d(P\setminus\{x\};k)$ and $\widetilde
   H_d(P\setminus\{x\};k)\to\widetilde H_d(P;k)$ are induced by the inclusions.
1. Suppose that $x$ is a maximal element of $P$, and let $P_{<x}=\{y\in P:y<x\}$. Then there is a long exact sequence as in (1) with
   $P_{<x}$ in the place of $P_{>x}$, in which the corresponding homomorphisms are induced by the inclusions.
:::

:::{prf:proof}
(1) Let $P'=P\setminus\{x\}$. By {prf:ref}`prop-monotone-maps-and-reduced-homology`(3) the complex $\widetilde C(P';k)$ is the subcomplex of
$\widetilde C(P;k)$ that is spanned by the chains that do not contain $x$. Let $D$ be the quotient complex. The module $D_n$ is free, and
the residue classes of the chains in $S_n(P)$ that contain $x$ form a basis. Let $c$ be a chain that contains $x$. Every other element of
$c$ is comparable with $x$, and it is not smaller than $x$, because $x$ is minimal. So $c$ consists of $x$ and of a chain of $P_{>x}$, which
can be empty. Hence for all $n\in\mathbb{Z}$ there is an isomorphism

$$
\theta\colon\widetilde C_{n-1}(P_{>x};k)\to D_n,\qquad(y_1<\dots<y_n)\mapsto[x<y_1<\dots<y_n],
$$

which maps the empty chain to the class $[x]$ in the case $n=0$. For a chain $e=(y_1<\dots<y_n)$ of $P_{>x}$ let $xe=(x<y_1<\dots<y_n)$, and
extend $e\mapsto xe$ to a homomorphism $\widetilde C_{n-1}(P_{>x};k)\to\widetilde C_n(P;k)$. Then

$$
\partial(xe)=e-x\,\partial(e),
$$ (eq-boundary-of-a-chain-with-a-least-element)

because the omission of $x$ gives $e$, and $y_i$ has the position $i$ in $xe$ and the position $i-1$ in $e$. This is true also for
$e=\varnothing$, where $\partial(x)=\varnothing$. The chain $e$ does not contain $x$. So $\partial\theta(e)=-\theta(\partial(e))$, and
$\theta$ maps the cycles and the boundaries of $\widetilde C(P_{>x};k)$ onto those of $D$. It induces isomorphisms $\widetilde
H_{d-1}(P_{>x};k)\cong H_d(D)$ for all $d\in\mathbb{Z}$.

We apply {prf:ref}`thm-long-exact-homology-sequence` to the exact sequence $0\to\widetilde C(P';k)\to\widetilde C(P;k)\to D\to0$ and replace
$H_d(D)$ by $\widetilde H_{d-1}(P_{>x};k)$. The homomorphism $\widetilde H_d(P';k)\to\widetilde H_d(P;k)$ is induced by the inclusion. It
remains to compute the connecting homomorphism $H_{d+1}(D)\to\widetilde H_d(P';k)$. Let $z\in\widetilde C_d(P_{>x};k)$ be a cycle. The class
$\theta(z)$ is represented by the element $xz$ of $\widetilde C_{d+1}(P;k)$, and $\partial(xz)=z-x\,\partial(z)=z$ by
{eq}`eq-boundary-of-a-chain-with-a-least-element`. So the connecting homomorphism maps the class of $\theta(z)$ to the class of $z$ in
$\widetilde H_d(P';k)$.

(2) The element $x$ is minimal in $P^{\mathrm{op}}$, and $(P^{\mathrm{op}})_{>x}=(P_{<x})^{\mathrm{op}}$. So the assertion follows from (1),
applied to $P^{\mathrm{op}}$, and from the isomorphisms of {prf:ref}`prop-reduced-homology-of-the-opposite-order`, which commute with the
homomorphisms that are induced by the inclusions.
:::

If $P_{>x}$ is empty, then its reduced homology is $k$ in degree $-1$ and zero in all other degrees. In this case (1) says that the
inclusion induces isomorphisms $\widetilde H_d(P\setminus\{x\};k)\to\widetilde H_d(P;k)$ for $d\geq1$, and that there is an exact sequence

$$
0\to\widetilde H_0(P\setminus\{x\};k)\to\widetilde H_0(P;k)\to k\to\widetilde H_{-1}(P\setminus\{x\};k)\to0.
$$

So an element $x$ that is not comparable with any other element contributes a summand $k$ to $\widetilde H_0(P;k)$, except if it is the only
element of $P$.

:::{prf:corollary} Deletion of a finite lower set
:label: cor-deletion-of-a-lower-set

Let $k$ be a commutative ring, let $P$ be a partially ordered set, and let $L$ be a finite subset of $P$ such that $x\in L$ and $y\leq x$
imply $y\in L$ for all $y\in P$. For $x\in P$ let $P_{>x}=\{y\in P:y>x\}$.

1. Let $d$ be an integer such that $\widetilde H_d(P_{>x};k)=0$ for all $x\in L$. Then the homomorphism $\widetilde H_d(P\setminus
   L;k)\to\widetilde H_d(P;k)$ that is induced by the inclusion is injective, and $\widetilde H_{d+1}(P\setminus L;k)\to\widetilde
   H_{d+1}(P;k)$ is surjective.
1. Let $m$ be an integer such that $\widetilde H_i(P_{>x};k)=0$ for all $x\in L$ and all $i\leq m$. Then $\widetilde H_i(P\setminus
   L;k)\to\widetilde H_i(P;k)$ is an isomorphism for $i\leq m$ and surjective for $i=m+1$.
1. Let $d$ be an integer with $\widetilde H_d(P\setminus L;k)\neq0$. Then $\widetilde H_d(P;k)\neq0$, or $\widetilde H_d(P_{>x};k)\neq0$ for
   some $x\in L$.
1. The assertions (1), (2), and (3) hold also for a finite subset $L$ of $P$ such that $x\in L$ and $y\geq x$ imply $y\in L$, if the sets
   $P_{>x}$ are replaced by the sets $P_{<x}=\{y\in P:y<x\}$.
:::

:::{prf:proof}
(1) Let $l$ be the number of the elements of $L$. We choose one after another a minimal element $x_1$ of $L$, a minimal element $x_2$ of
$L\setminus\{x_1\}$, and so on. In this way we obtain an enumeration $x_1,\dots,x_l$ of $L$ in which $x_i<x_j$ implies $i<j$. For $0\leq
j\leq l$ let $P_j=P\setminus\{x_1,\dots,x_j\}$. Let $1\leq j\leq l$. If $y\in P$ and $y<x_j$, then $y\in L$, and so $y=x_i$ with $i<j$ and
$y\notin P_{j-1}$. Hence $x_j$ is a minimal element of $P_{j-1}$. No element $x_i$ with $i<j$ is greater than $x_j$. Hence the set of the
elements $y>x_j$ of $P_{j-1}$ is $P_{>x_j}$. So by {prf:ref}`prop-deletion-of-a-minimal-element`(1) the sequences

$$
\begin{gathered}
\widetilde H_d(P_{>x_j};k)\to\widetilde H_d(P_j;k)\to\widetilde H_d(P_{j-1};k),\\
\widetilde H_{d+1}(P_j;k)\to\widetilde H_{d+1}(P_{j-1};k)\to\widetilde H_d(P_{>x_j};k)
\end{gathered}
$$

are exact. Since $\widetilde H_d(P_{>x_j};k)=0$, the second map in the first sequence is injective, and the first map in the second sequence
is surjective. The assertion follows by composition for $j=l,\dots,1$, because $P_l=P\setminus L$ and $P_0=P$.

(2) By (1) for $d=i$ the homomorphism in degree $i$ is injective for $i\leq m$, and by (1) for $d=i-1$ it is surjective for $i\leq m+1$.

(3) If $\widetilde H_d(P_{>x};k)=0$ for all $x\in L$, then $\widetilde H_d(P\setminus L;k)$ is isomorphic to a submodule of $\widetilde
H_d(P;k)$ by (1).

(4) The set $L$ satisfies the condition of the corollary as a subset of $P^{\mathrm{op}}$. So the assertion follows from
{prf:ref}`prop-reduced-homology-of-the-opposite-order`.
:::

(sec-quillen-fibre-lemma-for-homology)=
## Quillen's fibre lemma for homology

:::{prf:theorem} Quillen's fibre lemma for homology
:label: thm-quillen-fibre-lemma-for-homology

Let $k$ be a commutative ring, let $f\colon P\to Q$ be a monotone map of partially ordered sets, where $Q$ is finite, and let $m$ be an
integer. Suppose that one of the following two conditions holds.

- (a) For all $y\in Q$ and all $i\leq m$ we have $\widetilde H_i(\{x\in P:f(x)\leq y\};k)=0$.
- (b) For all $y\in Q$ and all $i\leq m$ we have $\widetilde H_i(\{x\in P:f(x)\geq y\};k)=0$.

Then the homomorphism $f_*\colon\widetilde H_i(P;k)\to\widetilde H_i(Q;k)$ is an isomorphism for $i\leq m$ and surjective for $i=m+1$.
:::

:::{prf:proof}
By {prf:ref}`prop-reduced-homology-of-the-opposite-order` it is enough to treat condition (a), because (b) is condition (a) for the map
$f\colon P^{\mathrm{op}}\to Q^{\mathrm{op}}$. We may assume that $P$ and $Q$ are disjoint sets. Let $M=P\cup Q$. We extend the orders of $P$
and $Q$ to $M$ as follows: for $x\in P$ and $y\in Q$ let $x\leq y$ if and only if $f(x)\leq y$, and never $y\leq x$. This relation is a
partial order. It is transitive because $x'\leq x$ in $P$ and $f(x)\leq y\leq y'$ in $Q$ imply $f(x')\leq f(x)\leq y\leq y'$.

Let $r\colon M\to Q$ be the map with $r(x)=f(x)$ for $x\in P$ and $r(y)=y$ for $y\in Q$. It is monotone, because $f$ is monotone and $x\leq
y$ means $f(x)\leq y$ for $x\in P$ and $y\in Q$. Moreover $z\leq r(z)$ for all $z\in M$, since $x\leq f(x)$ in $M$ for $x\in P$. By
{prf:ref}`prop-comparable-monotone-maps`(2) it induces isomorphisms $r_*\colon\widetilde H_i(M;k)\to\widetilde H_i(Q;k)$ for all $i$. Let
$j\colon P\to M$ be the inclusion. Then $f=r\circ j$, and so $f_*=r_*\circ j_*$ by {prf:ref}`prop-monotone-maps-and-reduced-homology`(2).
Hence we have to show that $j_*\colon\widetilde H_i(P;k)\to\widetilde H_i(M;k)$ is an isomorphism for $i\leq m$ and surjective for $i=m+1$.

For $y\in Q$ let $M_{<y}=\{z\in M:z<y\}$. We claim that $\widetilde H_i(M_{<y};k)=0$ for all $i\leq m$, and we prove it by induction on the
number of the elements of the finite set $Q_{<y}=\{y'\in Q:y'<y\}$. The set $M_{<y}$ is the union of $F=\{x\in P:f(x)\leq y\}$ and $Q_{<y}$.
If $z\in Q_{<y}$, $w\in M_{<y}$, and $w\geq z$, then $w\in Q_{<y}$, because no element of $P$ is above an element of $Q$. For $z\in Q_{<y}$
the set of the elements $w<z$ of $M_{<y}$ is $M_{<z}$, and $Q_{<z}$ is a proper subset of $Q_{<y}$, since it does not contain $z$. So
$\widetilde H_i(M_{<z};k)=0$ for all $i\leq m$ by the induction hypothesis. By {prf:ref}`cor-deletion-of-a-lower-set`(4), for the subset
$Q_{<y}$ of $M_{<y}$ and assertion (2), the inclusion induces isomorphisms $\widetilde H_i(F;k)\to\widetilde H_i(M_{<y};k)$ for $i\leq m$.
Condition (a) says that $\widetilde H_i(F;k)=0$ for $i\leq m$, and the claim follows.

Every element of $M$ that is above an element of $Q$ belongs to $Q$, and $M\setminus Q=P$. So the assertion on $j_*$ follows from the claim
and from {prf:ref}`cor-deletion-of-a-lower-set`(4), for the subset $Q$ of $M$ and assertion (2).
:::

In particular, if the reduced homology of all the sets $\{x\in P:f(x)\leq y\}$ with $y\in Q$ is zero in all degrees, then $f$ induces
isomorphisms $\widetilde H_i(P;k)\cong\widetilde H_i(Q;k)$ for all $i\in\mathbb{Z}$. For example, by
{prf:ref}`cor-reduced-homology-of-a-cone` this is the case if each of these sets has a greatest element. This holds if $f$ is the lower
adjoint of a Galois connection with the upper adjoint $u$ ({prf:ref}`def-galois-connection`), because then $f(x)\leq y$ is equivalent to
$x\leq u(y)$.

(sec-low-degrees-and-euler-characteristic-of-an-ordered-set)=
## Low degrees and the Euler characteristic

:::{prf:proposition} Low degrees and dimension
:label: prop-reduced-homology-in-low-degrees

Let $k$ be a commutative ring with $1\neq0$, and let $P$ be a partially ordered set. The *components* of $P$ are the equivalence classes of
the equivalence relation on $P$ that is generated by the pairs $(x,y)$ with $x\leq y$.

1. We have $\widetilde H_{-1}(P;k)\neq0$ if and only if $P=\varnothing$.
1. Let $P$ be nonempty, and let $I$ be the set of the components of $P$. Then $\widetilde H_0(P;k)$ is isomorphic to the kernel of the
   homomorphism $\bigoplus_{i\in I}k\to k$ that maps $(a_i)_i$ to $\sum_ia_i$. If $I$ is finite and has $c$ elements, then this is a free
   module of rank $c-1$. In particular $\widetilde H_0(P;k)=0$ if and only if $P$ has exactly one component.
1. Let $m\geq-1$ be an integer such that every finite chain of $P$ has at most $m+1$ elements. Then $\widetilde H_n(P;k)=0$ for all $n>m$.
:::

:::{prf:proof}
(1) If $P$ is empty, then $\widetilde H_{-1}(P;k)=k\neq0$. Otherwise $\widetilde H_{-1}(P;k)=0$ by
{prf:ref}`prop-reduced-homology-and-the-nerve`(2).

(2) The $1$-simplices of $NP$ correspond to the pairs $(x,y)$ with $x\leq y$, and their vertices are $x$ and $y$. So $I$ is the set of the
connected components of $NP$ ({prf:ref}`def-simplicial-connected-components`), and by {prf:ref}`prop-simplicial-set-homology-properties`(1)
the module $H_0(NP;k)$ is isomorphic to $\bigoplus_{i\in I}k$, where the class of $x\in P$ corresponds to the basis element of its
component. The map $\varepsilon$ in {prf:ref}`prop-reduced-homology-and-the-nerve`(2) sends every basis element to $1$, and $\widetilde
H_0(P;k)$ is its kernel. By {prf:ref}`prop-reduced-homology-of-disjoint-unions` the kernel is free, with a basis that is indexed by
$I\setminus\{i_0\}$ for any $i_0\in I$. Since $1\neq0$ in $k$, it is zero if and only if $I=\{i_0\}$.

(3) For $n>m$ there are no chains with $n+1$ elements, so $\widetilde C_n(P;k)=0$.
:::

:::{prf:definition} Reduced Euler characteristic
:label: def-reduced-euler-characteristic-of-a-partially-ordered-set

Let $P$ be a finite partially ordered set, and for $n\geq-1$ let $s_n$ be the number of the chains of $P$ with $n+1$ elements. The *reduced
Euler characteristic* of $P$ is the integer

$$
\widetilde\chi(P)=\sum_{n\geq-1}(-1)^ns_n=-1+s_0-s_1+s_2-\cdots.
$$
:::

The sum is finite, because $s_n=0$ if $n+1$ is greater than the number of the elements of $P$. For example,
$\widetilde\chi(\varnothing)=-1$.

:::{prf:proposition} Reduced Euler characteristic
:label: prop-reduced-euler-characteristic

1. Let $P$ be a finite partially ordered set, and let $k$ be a field. Then

   $$
     \widetilde\chi(P)=\sum_{n\geq-1}(-1)^n\dim_k\widetilde H_n(P;k).
   $$
1. Let $R$ be a locally finite partially ordered set with the Möbius function $\mu$, let $a,b\in R$ with $a<b$, and let $(a,b)=\{c\in
   R:a<c<b\}$. Then $\mu(a,b)=\widetilde\chi((a,b))$.
1. Let $P$ be a finite nonempty partially ordered set in which every chain has at most two elements, and let $k$ be a field. Let $v$ be the
   number of the elements of $P$, let $e$ be the number of the pairs $(x,y)$ of elements with $x<y$, and let $c$ be the number of the
   components of $P$. Then

   $$
     \dim_k\widetilde H_0(P;k)=c-1,\qquad\dim_k\widetilde H_1(P;k)=e-v+c,
   $$

   and $\widetilde H_n(P;k)=0$ for $n\notin\{0,1\}$.
:::

:::{prf:proof}
(1) This is the Euler–Poincaré formula ({prf:ref}`thm-euler-poincare-formula`) in the category of the finite-dimensional vector spaces over
$k$, for the dimension and the cochain complex $X$ with $X^n=\widetilde C_{-n}(P;k)$, because $\dim_k\widetilde C_n(P;k)=s_n$ and
$(-1)^{-n}=(-1)^n$.

(2) By {prf:ref}`thm-hall-moebius-chains` we have $\mu(a,b)=\sum_{j\geq0}(-1)^jn_j$, where $n_j$ is the number of the sequences
$a=c_0<\dots<c_j=b$. Since $a\neq b$, we have $n_0=0$. For $j\geq1$ the elements $c_1<\dots<c_{j-1}$ form a chain of $(a,b)$ with $j-1$
elements, and every such chain arises from exactly one sequence. The set $(a,b)$ is finite, and so $n_j=s_{j-2}$ for the numbers $s_n$ of
$(a,b)$. Hence $\mu(a,b)=\sum_{j\geq1}(-1)^js_{j-2}=\widetilde\chi((a,b))$.

(3) By {prf:ref}`prop-reduced-homology-in-low-degrees` the modules in the degrees $n\notin\{0,1\}$ are zero, and $\dim_k\widetilde
H_0(P;k)=c-1$. By (1)

$$
-1+v-e=\widetilde\chi(P)=(c-1)-\dim_k\widetilde H_1(P;k),
$$

and so $\dim_k\widetilde H_1(P;k)=e-v+c$.
:::

{prf:ref}`thm-euler-characteristic-order-complex` states (2) with the Euler characteristic of the realisation of the order complex of $(a,b)$,
which is equal to $\widetilde\chi((a,b))+1$.

The set in (3) can be regarded as a graph with $v$ vertices, $e$ edges, and $c$ components, in which $x$ and $y$ are joined by an edge if
$x<y$ or $y<x$. Then $e-v+c$ is the number of the edges that remain outside a subgraph that consists of one spanning tree for every
component.

(sec-examples-of-reduced-homology-of-ordered-sets)=
## Examples

:::{prf:example} Antichains, subsets, and subspaces
:label: ex-reduced-homology-of-partially-ordered-sets

1. Let $k$ be a commutative ring, and let $P$ be a set with $m\geq1$ elements in which $x\leq y$ only if $x=y$. Then $\widetilde H_0(P;k)$
   is a free module of rank $m-1$, and $\widetilde H_n(P;k)=0$ for $n\neq0$.
1. Let $k$ be a commutative ring, let $X$ be a set with $n\geq1$ elements, and let $B(X)$ be the set of the nonempty subsets of $X$ that are
   different from $X$, ordered by inclusion. Then $\widetilde H_{n-2}(B(X);k)\cong k$, and $\widetilde H_d(B(X);k)=0$ for $d\neq n-2$.
1. Let $V$ be a vector space of dimension $3$ over a finite field with $q$ elements, let $P$ be the set of the subspaces of $V$ of the
   dimensions $1$ and $2$, ordered by inclusion, and let $k$ be a field. Then $\dim_k\widetilde H_1(P;k)=q^3$, and $\widetilde H_n(P;k)=0$
   for $n\neq1$. For $q=2$ the set $P$ has $14$ elements and $21$ pairs $U\subsetneq W$, and the dimension is $8$.
:::

:::{prf:proof}
(1) The set $P$ is the disjoint union of its $m$ subsets with one element, whose reduced homology is zero by
{prf:ref}`cor-reduced-homology-of-a-cone`(1). So the assertion for $n\geq0$ follows from
{prf:ref}`prop-reduced-homology-of-disjoint-unions`. For $n=-1$ the module is the cokernel of $\widetilde C_0(P;k)\to k$, and this map is
surjective.

(2) We use induction on $n$. For $n=1$ the set $B(X)$ is empty, and $\widetilde C(\varnothing;k)$ is the module $k$ in degree $-1$. Let
$n\geq2$. We choose $x\in X$ and put $Y=X\setminus\{x\}$. The set $Y$ is a maximal element of $B(X)$, and the elements of $B(X)$ below $Y$
form the set $B(Y)$. Let $P'=B(X)\setminus\{Y\}$. For $A\in P'$ the set $h(A)=A\cup\{x\}$ is different from $X$, because $A$ is neither $X$
nor $Y$, and it is different from $Y$, because it contains $x$. So $h\colon P'\to P'$ is a monotone map. Since $n\geq2$, we have $\{x\}\in
P'$, and $A\subseteq h(A)$ and $\{x\}\subseteq h(A)$ for all $A\in P'$. So the reduced homology of $P'$ is zero by
{prf:ref}`cor-reduced-homology-of-a-cone`(2). Now {prf:ref}`prop-deletion-of-a-minimal-element`(2) gives isomorphisms $\widetilde
H_d(B(X);k)\cong\widetilde H_{d-1}(B(Y);k)$ for all $d\in\mathbb{Z}$. By the induction hypothesis the module on the right is isomorphic to
$k$ for $d-1=n-3$, and it is zero for all other $d$.

(3) A vector space of dimension $m$ over this field has $(q^m-1)/(q-1)$ subspaces of dimension $1$. So $V$ has $N=q^2+q+1$ subspaces of
dimension $1$, and every subspace of dimension $2$ contains $q+1$ of them. The number of the subspaces of dimension $2$ is the number of the
pairs of linearly independent vectors of $V$, divided by the same number for a space of dimension $2$,

$$
\frac{(q^3-1)(q^3-q)}{(q^2-1)(q^2-q)}=\frac{q^3-1}{q-1}=N.
$$

So $P$ has $2N$ elements, there are $(q+1)N$ pairs $U\subsetneq W$, and every chain has at most two elements. Two different subspaces $U$
and $U'$ of dimension $1$ are both contained in $U+U'$, and every subspace of dimension $2$ contains a subspace of dimension $1$. So $P$ has
only one component. By {prf:ref}`prop-reduced-euler-characteristic`(3) the dimension of $\widetilde H_1(P;k)$ is

$$
(q+1)N-2N+1=(q-1)(q^2+q+1)+1=q^3,
$$

and the modules in the other degrees are zero.
:::

By (2), for a field $k$, and by {prf:ref}`prop-reduced-euler-characteristic` the Möbius function of the set of all subsets of $X$ has the
value $(-1)^{n-2}=(-1)^n$ at the pair $(\varnothing,X)$, and by (3) the Möbius function of the set of all subspaces of $V$ has the value
$-q^3$ at the pair $(0,V)$.

% history

A homology theory of partially ordered sets was developed by Alexandroff, who calls these sets discrete spaces. For a partially ordered set
in which every element has only finitely many predecessors and successors he uses alternating functions of $r+1$ elements that vanish if the
elements do not belong to one chain, and he defines the boundary, the cycles, and the Betti groups with these functions (pp. 501–502 of
{cite}`Alexandroff1937`). The barycentric subdivision of a partially ordered set, in his sense, consists of its totally ordered subsets, and
he remarks that the Betti groups of the set are those of the subdivision (p. 502 of {cite}`Alexandroff1937`). Björner's survey traces the
definition of the order complex to this paper (p. 1844 of {cite}`Bjorner1995`). The survey also states the convention for the empty complex,
whose reduced homology is $\mathbb{Z}$ in degree $-1$ (Section 9.11, p. 1846 of {cite}`Bjorner1995`), and Wachs describes the homology of
finite partially ordered sets directly in terms of their chains (Section 1.5 of {cite}`Wachs2007`).

The formula for the values of the Möbius function by numbers of chains is due to Hall {cite:p}`HallP1936`, (p. 1847 of {cite}`Bjorner1995`).
According to Björner, the connection of these values with topology, by the reduced Euler characteristics of the order complexes of open
intervals, was first pointed out by Rota and by Folkman {cite:p}`Rota1964,Folkman1966`, (p. 1847 of {cite}`Bjorner1995`). It is also in
Stanley's book (Proposition 3.8.6 of {cite}`Stanley2012`).

Björner's survey credits to Quillen's paper on the partially ordered set of the nontrivial $p$-subgroups of a group {cite:p}`Quillen1978`
the homotopy of comparable maps, the contractibility of partially ordered sets in which the joins with a fixed element exist, and the fibre
lemma, the last one together with a paper of Walker {cite:p}`Walker1981`, (Theorem 10.5, p. 1849, Theorem 10.11, p. 1851, and Corollary
10.13, p. 1852 of {cite}`Bjorner1995`). According to Barmak, the homotopy form of the fibre lemma for finite partially ordered sets is a
consequence of a theorem of McCord on finite topological spaces {cite:p}`McCord1966`, and it is implicit in Quillen's paper on higher
algebraic $K$-theory {cite:p}`Quillen1973`. Barmak gives an elementary proof, which joins the two sets by a mapping cylinder and removes
points from it, and he applies the same method to the integral homology in a range of degrees (Theorems 1.1 and 5.4 of
{cite}`Barmak2011Quillen`). The proof of {prf:ref}`thm-quillen-fibre-lemma-for-homology` has this structure, with the long exact sequence of
a deletion in the place of the Mayer–Vietoris sequence.

In Barmak's book the inclusion of the complement of a point of a finite partially ordered set is shown to induce isomorphisms in homology if
and only if the set of the other elements that are comparable with the point is acyclic (Proposition 6.2.3 of {cite}`Barmak2011`). The
removal of a lower set by the successive deletion of minimal elements, with the conclusion in {prf:ref}`cor-deletion-of-a-lower-set`(3), was
used by Lupini in a preprint on incomplete Mackey functors, which has not been refereed, for sets of subgroups of a finite group and for
field coefficients (Lemma 5.1 of {cite}`LupiniMackeyFunctors2026`). There the Mayer–Vietoris sequence is used, and the case of the empty set
is treated separately. The exact sequence of {prf:ref}`prop-deletion-of-a-minimal-element`, which comes from the quotient of the augmented
complexes, contains this case. The same preprint uses the example with the points and lines of the projective plane over the field with two
elements (Proposition 6.1 of {cite}`LupiniMackeyFunctors2026`).

% formalisation-note

Neither Mathlib nor Tau Ceti defines the reduced homology of a partially ordered set. In Tau Ceti the order complex of a preordered set is
defined in `TauCeti/AlgebraicTopology/SimplicialComplex/OrderComplex.lean`, and the chain complex of an abstract simplicial complex whose
vertices are linearly ordered is defined in `SimplicialComplex/ChainComplex.lean`, in the same directory, together with its augmentation,
which is a chain map to the coefficient ring in degree $0$. So there is no term in degree $-1$. The homotopy of the maps of nerves that
belongs to a natural transformation is in `TauCeti/AlgebraicTopology/SimplicialSet/Nerve/NatTrans.lean`, and the contractibility of the
classifying space of a category with an initial or a terminal object is in
`TauCeti/AlgebraicTopology/ClassifyingSpace/Category/Homotopy.lean` (all by the Tau Ceti contributors). For partially ordered sets, regarded
as categories, these results are the topological forms of {prf:ref}`prop-comparable-monotone-maps`(1) and of
{prf:ref}`cor-reduced-homology-of-a-cone`(1). The homeomorphism between the realisation of the nerve of a partially ordered set and the
realisation of its order complex is in `TauCeti/AlgebraicTopology/SimplicialSet/Realization/OrderComplex.lean`. Mathlib defines the Euler
characteristic of a finite partially ordered set with a least and a greatest element as the value of the Möbius function at these two
elements, in `Mathlib/Combinatorics/Enumerative/IncidenceAlgebra.lean` (by Alex J. Best and Yaël Dillies), but not its computation by chains
or by homology. The deletion of elements and the fibre lemma are not in these libraries.
