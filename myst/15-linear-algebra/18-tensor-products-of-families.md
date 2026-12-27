(sec-tensor-products-of-families)=
# Tensor products of finite families of modules

The tensor product of a finite family of modules turns multilinear maps into linear maps: every multilinear map on the family factors in
exactly one way through it. It can be built from tensor products of two modules, one factor at a time. The direct construction treats all
modules of the family alike. It needs no order and no brackets, and it also makes sense for the empty family. For example, the tensor
product of the modules of polynomials $R[X_1],\dots,R[X_n]$ is isomorphic to the module $R[X_1,\dots,X_n]$, and the tensor
$f_1\otimes\dots\otimes f_n$ corresponds to the product $f_1\cdots f_n$.

This page contains the module of multilinear maps on a family ({prf:ref}`def-multilinear-map-on-a-family`), with the expansion of
the values on sums ({prf:ref}`prop-expansion-of-multilinear-maps`), currying ({prf:ref}`prop-currying-on-a-family`), and the
description of multilinear maps by their values on bases ({prf:ref}`prop-multilinear-maps-on-bases`); the tensor product of a
family ({prf:ref}`def-tensor-product-of-a-family`) with its universal property
({prf:ref}`thm-universal-property-tensor-product-of-a-family`); the tensor product of a family of linear maps
({prf:ref}`prop-tensor-product-of-a-family-of-maps`), the regrouping of factors
({prf:ref}`prop-regrouping-tensor-products-of-families`), and direct sums
({prf:ref}`prop-tensor-product-of-a-family-of-direct-sums`); the basis and the rank of a tensor product of free modules
({prf:ref}`thm-basis-of-a-tensor-product-of-a-family`); the dual module ({prf:ref}`prop-dual-of-a-tensor-product-of-a-family`
and {prf:ref}`ex-dual-of-a-tensor-product-not-an-isomorphism`); and an example that shows what changes for infinite families
({prf:ref}`ex-infinite-tensor-product-of-lines`).

**Conventions.** On this page $R$ is a commutative ring with unit element, which may be the zero ring, and modules are modules over
$R$. The module of the linear maps from $M$ to $N$ is $\operatorname{Hom}(M,N)$, and $M^*=\operatorname{Hom}(M,R)$ is the dual module. A
*basis* of a module is a family of elements such that every element of the module is a linear combination of them in exactly one way.
Its set of indices may be infinite or empty. The letter $I$ stands for a set of indices, which may be infinite or empty unless something
else is said. The elements of $\prod_{i\in I}M_i$ are the families $x=(x_i)_{i\in I}$ with $x_i\in M_i$. If $I$ is empty, this product
has exactly one element, the empty family. An empty sum is $0$, and an empty product of elements of $R$ is $1$. *Almost all* means
all with at most finitely many exceptions.

(sec-multilinear-maps-on-a-family)=
## Multilinear maps on a family of modules

:::{prf:definition} Multilinear maps on a family of modules
:label: def-multilinear-map-on-a-family

Let $(M_i)_{i\in I}$ be a family of modules, and let $N$ be a module. A map $f\colon\prod_{i\in I}M_i\to N$ is *multilinear* if it is
linear in each variable: for every $k\in I$ and every choice of elements $x_i\in M_i$ for the indices $i\neq k$, the map $M_k\to N$ that
takes $x_k$ to $f((x_i)_{i\in I})$ is linear. The multilinear maps form a module

$$
\operatorname{Mult}((M_i)_{i\in I};N)
$$

with the operations $(f+g)(x)=f(x)+g(x)$ and $(af)(x)=af(x)$ for $a\in R$ and $x\in\prod_{i\in I}M_i$.
:::

The map $af$ is multilinear because $R$ is commutative. If $I=\{k\}$, the multilinear maps are the linear maps $M_k\to N$. If $I$ is
empty, every map from the set with one element to $N$ is multilinear, and $\operatorname{Mult}((M_i)_{i\in I};N)$ is isomorphic to $N$ by
the evaluation at the empty family. For $I=\{1,\dots,n\}$ and $n$ equal modules the definition gives the multilinear maps of
{prf:ref}`def-alternating-multilinear-map`. Bounded multilinear maps on normed spaces are the topic of
{prf:ref}`def-bounded-multilinear-map`.

:::{prf:proposition} Values on multiples and on sums
:label: prop-expansion-of-multilinear-maps

Let $I$ be finite, let $(M_i)_{i\in I}$ be a family of modules, and let $f\colon\prod_{i\in I}M_i\to N$ be a multilinear map.

1. For $x\in\prod_{i\in I}M_i$ and $a_i\in R$ we have $f((a_ix_i)_{i\in I})=\bigl(\prod_{i\in I}a_i\bigr)f(x)$. If $x_k=0$ for some
   $k\in I$, then $f(x)=0$.
1. For every $i\in I$ let $J_i$ be a finite set and $(x_{ij})_{j\in J_i}$ a family in $M_i$. Then

   $$
   f\Bigl(\Bigl(\sum_{j\in J_i}x_{ij}\Bigr)_{i\in I}\Bigr)=\sum_{p\in\prod_{i\in I}J_i}f\bigl((x_{i,p(i)})_{i\in I}\bigr).
   $$
1. For $x,y\in\prod_{i\in I}M_i$ and $S\subseteq I$ let $x_Sy$ be the family with the coordinate $x_i$ for $i\in S$ and the coordinate
   $y_i$ for $i\in I\setminus S$. Then

   $$
   f(x+y)=\sum_{S\subseteq I}f(x_Sy).
   $$
:::

:::{prf:proof}
Let $i_1,\dots,i_n$ be the elements of $I$, without repetition.

(1) Multiply the coordinates with the indices $i_1,\dots,i_n$ one after the other by $a_{i_1},\dots,a_{i_n}$. In each step the value of
$f$ is multiplied by the same factor, because $f$ is linear in this variable. The second statement holds because a linear map takes $0$ to
$0$.

(2) For $0\leq m\leq n$ the left-hand side is the sum over all $(j_1,\dots,j_m)\in J_{i_1}\times\dots\times J_{i_m}$ of the value of $f$ at
the family whose coordinate at $i_l$ is $x_{i_l,j_l}$ for $l\leq m$ and $\sum_{j\in J_{i_l}}x_{i_l,j}$ for $l>m$. This is trivial for $m=0$,
and it follows for $m+1$ from the case $m$, because $f$ is linear in the variable with the index $i_{m+1}$. For $m=n$ the tuples
$(j_1,\dots,j_n)$ are the elements $p$ of $\prod_{i\in I}J_i$, with $p(i_l)=j_l$. This is the formula.

(3) Apply (2) with $J_i=\{0,1\}$, $x_{i0}=x_i$, and $x_{i1}=y_i$. The element $p$ of $\prod_{i\in I}\{0,1\}$ belongs to the subset
$S=\{i\in I:p(i)=0\}$.
:::

The second statement in (1) holds for infinite $I$ as well, with the same proof.

:::{prf:proposition} Currying and a change of the indices
:label: prop-currying-on-a-family

Let $(M_i)_{i\in I}$ be a family of modules, and let $N$ be a module.

1. Let $I$ be the union of two disjoint sets $J$ and $K$. For a multilinear map $f\colon\prod_{i\in I}M_i\to N$ and
   $y\in\prod_{j\in J}M_j$ let $\hat f(y)$ be the map $\prod_{k\in K}M_k\to N$ that takes $z$ to $f(x)$, where $x_i=y_i$ for $i\in J$ and
   $x_i=z_i$ for $i\in K$. Then $f\mapsto\hat f$ is an isomorphism of modules

   $$
   \operatorname{Mult}((M_i)_{i\in I};N)\to\operatorname{Mult}\bigl((M_j)_{j\in J};\operatorname{Mult}((M_k)_{k\in K};N)\bigr).
   $$

   In particular $\operatorname{Mult}((M_i)_{i\in I};N)\cong\operatorname{Hom}\bigl(M_l,\operatorname{Mult}((M_i)_{i\neq l};N)\bigr)$ for
   every $l\in I$.
1. Let $\sigma\colon I'\to I$ be a bijection. For a multilinear map $f\colon\prod_{i\in I}M_i\to N$ and
   $z\in\prod_{i'\in I'}M_{\sigma(i')}$ let $f^\sigma(z)=f(x)$, where $x_{\sigma(i')}=z_{i'}$ for every $i'\in I'$. Then $f\mapsto f^\sigma$
   is an isomorphism from $\operatorname{Mult}((M_i)_{i\in I};N)$ to $\operatorname{Mult}((M_{\sigma(i')})_{i'\in I'};N)$.
:::

:::{prf:proof}
(1) Let $f\colon\prod_{i\in I}M_i\to N$ be any map, and define $\hat f(y)$ by the same formula. The map $f$ is linear in the variables with
indices in $K$ if and only if $\hat f(y)$ is multilinear for every $y$. If this is the case, then $f$ is linear in the variables with
indices in $J$ if and only if $\hat f$ is multilinear, because the operations in $\operatorname{Mult}((M_k)_{k\in K};N)$ are pointwise. So
$f\mapsto\hat f$ is a map between the two modules, and it is linear, again because the operations are pointwise. Its inverse takes a
multilinear map $g$ on $(M_j)_{j\in J}$ to the map $x\mapsto g((x_j)_{j\in J})((x_k)_{k\in K})$. The last statement is the case $J=\{l\}$.

(2) The map $f^\sigma$ is linear in the variable with the index $i'$, because $f$ is linear in the variable with the index $\sigma(i')$.
The assignment is linear, and $\sigma^{-1}$ gives its inverse.
:::

For bounded multilinear maps on normed spaces these isomorphisms preserve the norms ({prf:ref}`thm-multilinear-currying` and
{prf:ref}`prop-multilinear-permutation`).

:::{prf:proposition} Multilinear maps and bases
:label: prop-multilinear-maps-on-bases

Let $I$ be finite, let $(M_i)_{i\in I}$ be a family of modules, and let $N$ be a module.

1. For every $i\in I$ let $(s_{ij})_{j\in J_i}$ be a family that generates $M_i$. If two multilinear maps $f$ and $g$ from
   $\prod_{i\in I}M_i$ to $N$ have the same value at $(s_{i,p(i)})_{i\in I}$ for every $p\in\prod_{i\in I}J_i$, then $f=g$.
1. For every $i\in I$ let $(e_{ij})_{j\in J_i}$ be a basis of $M_i$, and let $e_{ij}^*\in M_i^*$ be the coordinate with respect to
   $e_{ij}$, so that $x=\sum_{j\in J_i}e_{ij}^*(x)e_{ij}$ for $x\in M_i$. Let $P=\prod_{i\in I}J_i$. For every family $(y_p)_{p\in P}$ in
   $N$ there is exactly one multilinear map $f\colon\prod_{i\in I}M_i\to N$ with $f((e_{i,p(i)})_{i\in I})=y_p$ for every $p\in P$. It is
   given by

   $$
   f(x)=\sum_{p\in P}\Bigl(\prod_{i\in I}e_{i,p(i)}^*(x_i)\Bigr)y_p,
   $$

   where only finitely many summands are not $0$. So $f\mapsto\bigl(f((e_{i,p(i)})_{i\in I})\bigr)_{p\in P}$ is an isomorphism from
   $\operatorname{Mult}((M_i)_{i\in I};N)$ to the module $N^P$ of all families in $N$ with the set of indices $P$.
1. In the situation of (2) let all sets $J_i$ be finite, and let $(w_k)_{k\in K}$ be a basis of $N$. For $p\in P$ and $k\in K$ let
   $f_{p,k}(x)=\bigl(\prod_{i\in I}e_{i,p(i)}^*(x_i)\bigr)w_k$. The maps $f_{p,k}$ form a basis of $\operatorname{Mult}((M_i)_{i\in I};N)$.
   So for $R\neq0$ this module is free of the rank $|K|\cdot\prod_{i\in I}|J_i|$.
:::

:::{prf:proof}
(1) Let $x\in\prod_{i\in I}M_i$. For every $i\in I$ there are a finite set $F_i\subseteq J_i$ and elements $a_{ij}\in R$ with
$x_i=\sum_{j\in F_i}a_{ij}s_{ij}$. By {prf:ref}`prop-expansion-of-multilinear-maps`, items (2) and (1), we have

$$
f(x)=\sum_{p\in\prod_{i\in I}F_i}\Bigl(\prod_{i\in I}a_{i,p(i)}\Bigr)f\bigl((s_{i,p(i)})_{i\in I}\bigr),
$$

and $g(x)$ is given by the same formula with $g$ in place of $f$. So $f(x)=g(x)$.

(2) The coordinates $e_{ij}^*$ are linear forms, and for $x_i\in M_i$ the set $F_i$ of the indices $j\in J_i$ with $e_{ij}^*(x_i)\neq0$ is
finite ({prf:ref}`prop-dual-basis`). If the summand for $p$ is not $0$, then $p(i)\in F_i$ for all $i\in I$, so $p$ is in the
finite set $\prod_{i\in I}F_i$. The formula therefore defines a map $f$. Each summand is linear in each variable, and so is $f$. For
$q\in P$ we have $e_{i,p(i)}^*(e_{i,q(i)})=1$ if $p(i)=q(i)$, and otherwise this element is $0$. Hence
$\prod_{i\in I}e_{i,p(i)}^*(e_{i,q(i)})$ is $1$ for $p=q$ and $0$ for $p\neq q$, and $f$ has the value $y_q$ at $(e_{i,q(i)})_{i\in I}$. By
(1) no other multilinear map has these values. The map in the last statement is linear, and it is bijective by what has been shown.

(3) The set $P$ is finite. So the families in $N^P$ that have the value $w_k$ at one $p\in P$ and the value $0$ elsewhere form a basis of
$N^P$. The isomorphism in (2) takes $f_{p,k}$ to the one that belongs to $p$ and $k$, so the maps $f_{p,k}$ form a basis. It has the set
of indices $P\times K$, which has the cardinality $|K|\cdot\prod_{i\in I}|J_i|$. If $R\neq0$, then $R$ satisfies the strong rank condition
({prf:ref}`thm-commutative-rings-orzech-property`(3)), and the rank of a free module is the cardinality of each of its bases
({prf:ref}`prop-rank-of-free-modules`(1)).
:::

Item (3) needs finite sets $J_i$. For one vector space $M$ of infinite dimension the coordinates with respect to a basis do not generate
the dual space of $M$ ({prf:ref}`prop-dual-basis`(4)).

(sec-the-tensor-product-of-a-family)=
## The tensor product of a family

:::{prf:definition} Tensor product of a family of modules
:label: def-tensor-product-of-a-family

Let $(M_i)_{i\in I}$ be a family of modules, with any set of indices $I$. Let $F$ be the free module whose basis consists of one element
$[x]$ for every $x\in\prod_{i\in I}M_i$. Let $D$ be the submodule of $F$ that is generated by the following elements, for all $k\in I$:

* $[x'']-[x]-[x']$, where $x''_k=x_k+x'_k$ and $x''_i=x_i=x'_i$ for all $i\neq k$;
* $[x']-a[x]$, where $a\in R$, $x'_k=ax_k$, and $x'_i=x_i$ for all $i\neq k$.

The *tensor product* of the family is the module $\bigotimes_{i\in I}M_i=F/D$. The class of $[x]$ in it is written
$\bigotimes_{i\in I}x_i$ and called a *pure tensor*. If $I$ is empty, then $D=0$ and $F$ has the single basis element
$[x]$ for the empty family $x$. We identify $F$ with $R$, so that the tensor product of the empty family is $R$, with the
pure tensor $1$.
:::

For two modules this is the construction of {prf:ref}`def-tensor-product-of-modules`.

:::{prf:theorem} Universal property of the tensor product of a family
:label: thm-universal-property-tensor-product-of-a-family

Let $(M_i)_{i\in I}$ be a family of modules, and let $\tau\colon\prod_{i\in I}M_i\to\bigotimes_{i\in I}M_i$ be the map with
$\tau(x)=\bigotimes_{i\in I}x_i$.

1. The map $\tau$ is multilinear, and the pure tensors generate the module $\bigotimes_{i\in I}M_i$. If $I$ is not empty, every element
   of $\bigotimes_{i\in I}M_i$ is a finite sum of pure tensors.
1. For every module $N$ and every multilinear map $f\colon\prod_{i\in I}M_i\to N$ there is exactly one linear map
   $\bar f\colon\bigotimes_{i\in I}M_i\to N$ with $\bar f\bigl(\bigotimes_{i\in I}x_i\bigr)=f(x)$ for all $x\in\prod_{i\in I}M_i$. The
   map $f\mapsto\bar f$ is an isomorphism of modules

   $$
   \operatorname{Mult}((M_i)_{i\in I};N)\to\operatorname{Hom}\Bigl(\bigotimes_{i\in I}M_i,N\Bigr),
   $$

   and its inverse is $h\mapsto h\circ\tau$.
1. Let $T$ be a module and $\tau'\colon\prod_{i\in I}M_i\to T$ a multilinear map such that for every module $N$ and every multilinear
   map $f\colon\prod_{i\in I}M_i\to N$ there is exactly one linear map $f'\colon T\to N$ with $f'\circ\tau'=f$. Then there is exactly one
   linear map $u\colon\bigotimes_{i\in I}M_i\to T$ with $u\circ\tau=\tau'$, and $u$ is an isomorphism.
1. Let $I=\{1,\dots,n\}$ with $n\geq1$, and let $M_1\otimes\dots\otimes M_n$ be the iterated tensor product of
   {prf:ref}`prop-tensor-product-isomorphisms`(2). There is exactly one linear map
   $\bigotimes_{i\in I}M_i\to M_1\otimes\dots\otimes M_n$ that takes $\bigotimes_{i\in I}x_i$ to $x_1\otimes\dots\otimes x_n$ for all $x$,
   and it is an isomorphism.
1. Let $I$ be finite, and for every $i\in I$ let $S_i$ be a subset of $M_i$ that generates $M_i$. Then the pure tensors
   $\bigotimes_{i\in I}s_i$ with $s_i\in S_i$ generate $\bigotimes_{i\in I}M_i$. In particular $\bigotimes_{i\in I}M_i$ is finitely
   generated if all $M_i$ are finitely generated.
:::

:::{prf:proof}
Let $F$ and $D$ be as in {prf:ref}`def-tensor-product-of-a-family`.

(1) The generators of $D$ are $0$ in $F/D$. This means that $\tau$ is additive in each variable and commutes with the multiplication of
one coordinate by an element of $R$. So $\tau$ is multilinear. The elements $[x]$ generate $F$, so the pure tensors generate $F/D$. If
there is an index $k\in I$, then $a\tau(x)$ is the pure tensor of the family that arises from $x$ if $x_k$ is replaced by $ax_k$. So every
linear combination of pure tensors is a sum of pure tensors.

(2) Let $F\to N$ be the linear map with $[x]\mapsto f(x)$. It is $0$ on the generators of $D$, because $f$ is multilinear, so it is $0$ on
$D$ and gives a linear map $\bar f$ on $F/D$ with the required values. It is unique, because the pure tensors generate the module. If $h$
is a linear map on $\bigotimes_{i\in I}M_i$, then $h\circ\tau$ is multilinear by (1), and $\overline{h\circ\tau}=h$ by the uniqueness.
Also $\bar f\circ\tau=f$. So the two maps between the modules are inverse to each other, and $h\mapsto h\circ\tau$ is linear.

(3) By (2) there is exactly one linear map $u$ with $u\circ\tau=\tau'$, and by the assumption on $\tau'$ there is a linear map
$v\colon T\to\bigotimes_{i\in I}M_i$ with $v\circ\tau'=\tau$. Then $v\circ u\circ\tau=\tau$, and the uniqueness in (2), for $f=\tau$, gives
$v\circ u=\mathrm{id}$. In the same way $u\circ v\circ\tau'=\tau'$, and the uniqueness in the assumption, for $f=\tau'$, gives
$u\circ v=\mathrm{id}$.

(4) By {prf:ref}`prop-tensor-product-isomorphisms`(2) the map $x\mapsto x_1\otimes\dots\otimes x_n$ has the property that is
assumed for $\tau'$ in (3).

(5) Let $T_0$ be the submodule that is generated by the tensors $\bigotimes_{i\in I}s_i$ with $s_i\in S_i$, and let $q$ be the quotient map
from $\bigotimes_{i\in I}M_i$ to its quotient module by $T_0$. The multilinear map $q\circ\tau$ is $0$ at all families $(s_i)_{i\in I}$
with $s_i\in S_i$. By {prf:ref}`prop-multilinear-maps-on-bases`(1) it is equal to the multilinear map $0$. So $q$ is $0$ on all pure
tensors, and by (1) it is $0$. Hence $T_0=\bigotimes_{i\in I}M_i$. If the sets $S_i$ are finite, there are finitely many such tensors.
:::

By (4) the notation $M_1\otimes\dots\otimes M_n$ may be used for both modules. If the $n$ modules are equal to one module $M$, then
$\bigotimes_{i\in I}M$ is the tensor power $T^n(M)$ of {prf:ref}`def-tensor-algebra`, also for $n=0$, where both are $R$. Their sum
over all $n$ is the tensor algebra of $M$. For normed spaces the tensor product of a finite family carries the projective norm
({prf:ref}`def-projective-tensor-norm`), which has the corresponding universal property for bounded maps
({prf:ref}`thm-projective-universal-property`).

:::{prf:proposition} Tensor product of a family of linear maps
:label: prop-tensor-product-of-a-family-of-maps

Let $(M_i)_{i\in I}$ and $(M'_i)_{i\in I}$ be families of modules, and let $f_i\colon M_i\to M'_i$ be a linear map for every $i\in I$.

1. There is exactly one linear map $\bigotimes_{i\in I}f_i\colon\bigotimes_{i\in I}M_i\to\bigotimes_{i\in I}M'_i$ that takes
   $\bigotimes_{i\in I}x_i$ to $\bigotimes_{i\in I}f_i(x_i)$ for all $x\in\prod_{i\in I}M_i$. The map
   $(f_i)_{i\in I}\mapsto\bigotimes_{i\in I}f_i$ is multilinear.
1. We have $\bigotimes_{i\in I}\mathrm{id}_{M_i}=\mathrm{id}$, and
   $\bigotimes_{i\in I}(g_i\circ f_i)=\bigl(\bigotimes_{i\in I}g_i\bigr)\circ\bigl(\bigotimes_{i\in I}f_i\bigr)$ for linear maps
   $g_i\colon M'_i\to M''_i$.
1. If all $f_i$ are surjective, then so is $\bigotimes_{i\in I}f_i$. If all $f_i$ have linear left inverses, then so has
   $\bigotimes_{i\in I}f_i$. If all $f_i$ are isomorphisms, then so is $\bigotimes_{i\in I}f_i$.
:::

:::{prf:proof}
(1) The map $x\mapsto\bigotimes_{i\in I}f_i(x_i)$ is multilinear, because the maps $f_i$ are linear and the pure tensor depends
linearly on each coordinate. So {prf:ref}`thm-universal-property-tensor-product-of-a-family`(2) gives the linear map. If one of the maps
$f_k$ is a sum $g+h$ or a multiple $ag$ of linear maps, then the value at every pure tensor is the corresponding sum or multiple. Since the
pure tensors generate the module, the same holds for the linear maps.

(2) Both sides of each equation agree on the pure tensors.

(3) If all $f_i$ are surjective, then every pure tensor of $\bigotimes_{i\in I}M'_i$ is the image of a pure tensor. If $g_i\circ f_i$ is
the identity for every $i$, then so is $\bigl(\bigotimes_{i\in I}g_i\bigr)\circ\bigl(\bigotimes_{i\in I}f_i\bigr)$ by (2). For
isomorphisms this can be applied to both products of $f_i$ and its inverse.
:::

:::{prf:proposition} Regrouping the factors
:label: prop-regrouping-tensor-products-of-families

Let $(M_i)_{i\in I}$ be a family of modules.

1. If $I=\{k\}$ has one element, then there is exactly one linear map $\bigotimes_{i\in I}M_i\to M_k$ that takes $\bigotimes_{i\in I}x_i$
   to $x_k$, and it is an isomorphism.
1. Let $\sigma\colon I'\to I$ be a bijection. There is exactly one linear map
   $\bigotimes_{i\in I}M_i\to\bigotimes_{i'\in I'}M_{\sigma(i')}$ that takes $\bigotimes_{i\in I}x_i$ to
   $\bigotimes_{i'\in I'}x_{\sigma(i')}$ for all $x$, and it is an isomorphism.
1. Let $I$ be the disjoint union of sets $I_a$, where $a$ runs through a finite set $A$. There is exactly one linear map

   $$
   \bigotimes_{a\in A}\Bigl(\bigotimes_{i\in I_a}M_i\Bigr)\to\bigotimes_{i\in I}M_i
   $$

   that takes $\bigotimes_{a\in A}\bigl(\bigotimes_{i\in I_a}x_i\bigr)$ to $\bigotimes_{i\in I}x_i$ for all $x$, and it is an isomorphism.
1. Let $I$ be the union of two disjoint sets $J$ and $K$. There is exactly one linear map

   $$
   \Bigl(\bigotimes_{j\in J}M_j\Bigr)\otimes\Bigl(\bigotimes_{k\in K}M_k\Bigr)\to\bigotimes_{i\in I}M_i
   $$

   that takes $\bigl(\bigotimes_{j\in J}x_j\bigr)\otimes\bigl(\bigotimes_{k\in K}x_k\bigr)$ to $\bigotimes_{i\in I}x_i$ for all $x$, and it
   is an isomorphism.
1. In the situation of (4) let $f\colon\prod_{j\in J}M_j\to N$ and $g\colon\prod_{k\in K}M_k\to P$ be multilinear maps. Then the map
   $h\colon\prod_{i\in I}M_i\to N\otimes P$ with $h(x)=f((x_j)_{j\in J})\otimes g((x_k)_{k\in K})$ is multilinear. The linear map
   $\bar h$ that belongs to $h$ is the composite of the inverse of the isomorphism in (4) with $\bar f\otimes\bar g$, where $\bar f$ and
   $\bar g$ are the linear maps that belong to $f$ and $g$.

The isomorphisms in (1) to (4) are natural: they commute with the tensor products of linear maps $M_i\to M'_i$ in
{prf:ref}`prop-tensor-product-of-a-family-of-maps`.
:::

:::{prf:proof}
(1) The map $x\mapsto x_k$ is multilinear, and it has the property that is assumed in
{prf:ref}`thm-universal-property-tensor-product-of-a-family`(3), since multilinear maps on a family with one member are linear maps. So
the statement follows from this theorem.

(2) The map $x\mapsto\bigotimes_{i'\in I'}x_{\sigma(i')}$ is multilinear, so there is exactly one linear map with the given values. The
bijection $\sigma^{-1}$ gives in the same way a linear map in the other direction. Both composites fix the pure tensors, so they are
identities.

(3) For $a\in A$ let $T_a=\bigotimes_{i\in I_a}M_i$, and let $t_a(x)=\bigotimes_{i\in I_a}x_i\in T_a$ for every family $x$ whose set of
indices contains $I_a$. We first show that for every module $N$ the linear map

$$
\operatorname{Mult}((T_a)_{a\in A};N)\to\operatorname{Mult}((M_i)_{i\in I};N),\qquad g\mapsto\bigl(x\mapsto g((t_a(x))_{a\in A})\bigr),
$$

is an isomorphism. This is proved by induction on the number of elements of $A$. If $A$ is empty, then so is $I$, and both modules are
$N$. Otherwise let $c\in A$, let $B=A\setminus\{c\}$, and let $I_B$ be the union of the sets $I_b$ with $b\in B$. There are isomorphisms

$$
\begin{aligned}
\operatorname{Mult}((T_a)_{a\in A};N)&\cong\operatorname{Hom}\bigl(T_c,\operatorname{Mult}((T_b)_{b\in B};N)\bigr)\\
&\cong\operatorname{Hom}\bigl(T_c,\operatorname{Mult}((M_i)_{i\in I_B};N)\bigr)\\
&\cong\operatorname{Mult}\bigl((M_i)_{i\in I_c};\operatorname{Mult}((M_i)_{i\in I_B};N)\bigr)\\
&\cong\operatorname{Mult}((M_i)_{i\in I};N).
\end{aligned}
$$

The first and the last one are given by {prf:ref}`prop-currying-on-a-family`(1), the second one by the induction hypothesis, and the
third one by {prf:ref}`thm-universal-property-tensor-product-of-a-family`(2) for the module $T_c$. The multilinear map $g$ goes first to
the map $s\mapsto g(s,\cdot)$ with $s\in T_c$, then to $s\mapsto\bigl(x\mapsto g(s,(t_b(x))_{b\in B})\bigr)$, and then $s$ is replaced by
the pure tensor $t_c(x)$. So the composite is the map $g\mapsto\bigl(x\mapsto g((t_a(x))_{a\in A})\bigr)$.

Now let $\tau'(x)=\bigotimes_{a\in A}t_a(x)$. By the first step, applied to the map that takes a family in $\prod_{a\in A}T_a$ to its pure
tensor, $\tau'$ is a multilinear map from $\prod_{i\in I}M_i$ to $\bigotimes_{a\in A}T_a$. The linear
maps $h$ from $\bigotimes_{a\in A}T_a$ to $N$ correspond to the multilinear maps $g$ on the family $(T_a)_{a\in A}$ by
{prf:ref}`thm-universal-property-tensor-product-of-a-family`(2), and these correspond to the multilinear maps on $(M_i)_{i\in I}$ by the
first step. The composite takes $h$ to $h\circ\tau'$. So $\tau'$ has the property that is assumed in
{prf:ref}`thm-universal-property-tensor-product-of-a-family`(3), and there is an isomorphism $u$ from $\bigotimes_{i\in I}M_i$ to
$\bigotimes_{a\in A}T_a$ that takes $\bigotimes_{i\in I}x_i$ to $\tau'(x)$. Its inverse has the values in (3). By the same property it is
the only linear map with these values.

(4) Take $A=\{1,2\}$, $I_1=J$, and $I_2=K$ in (3), and use {prf:ref}`thm-universal-property-tensor-product-of-a-family`(4) to replace
$\bigotimes_{a\in A}T_a$ by $T_1\otimes T_2$. The map is unique, because $T_1\otimes T_2$ is generated by the elements $s\otimes t$ with
pure tensors $s$ and $t$, by {prf:ref}`thm-tensor-product-universal-property`(1) and
{prf:ref}`thm-universal-property-tensor-product-of-a-family`(1).

(5) In a variable with an index in $J$ the map $h$ is linear, because $f$ is linear in it and $y\mapsto y\otimes z$ is a linear map
$N\to N\otimes P$ for every $z\in P$. The same holds for $K$. Both linear maps in the last statement take $\bigotimes_{i\in I}x_i$ to
$h(x)$, so they are equal.

The isomorphisms are natural, because the linear maps that have to be compared agree on the elements for which the isomorphisms are
described, and these elements generate the modules.
:::

For three modules, (3) and (4) contain the associativity of the tensor product, and (2) contains its symmetry
({prf:ref}`prop-tensor-product-isomorphisms`). For equal modules (4) is the multiplication $T^p(M)\otimes T^q(M)\to T^{p+q}(M)$ of
the tensor algebra. The sets $I_a$ in (3) and the sets $J$ and $K$ in (4) may be infinite. The set $A$ in (3) has to be finite. For an
infinite set $A$ a map with the values in (3) need not exist, even for vector spaces of dimension one
({prf:ref}`ex-infinite-tensor-product-of-lines`(4)).

:::{prf:proposition} Direct sums in all factors
:label: prop-tensor-product-of-a-family-of-direct-sums

Let $I$ be finite, and for every $i\in I$ let $M_i=\bigoplus_{j\in J_i}M_{ij}$ be a direct sum of modules, with the inclusions
$\iota_{ij}\colon M_{ij}\to M_i$ and the projections $\pi_{ij}\colon M_i\to M_{ij}$. Let $P=\prod_{i\in I}J_i$, and for $p\in P$ let
$T_p=\bigotimes_{i\in I}M_{i,p(i)}$.

1. There is exactly one linear map

   $$
   \bigotimes_{i\in I}\Bigl(\bigoplus_{j\in J_i}M_{ij}\Bigr)\to\bigoplus_{p\in P}T_p
   $$

   that takes $\bigotimes_{i\in I}x_i$ to $\bigl(\bigotimes_{i\in I}\pi_{i,p(i)}(x_i)\bigr)_{p\in P}$ for all $x\in\prod_{i\in I}M_i$. It is
   an isomorphism, and its inverse is given on the summand $T_p$ by $\bigotimes_{i\in I}\iota_{i,p(i)}$.
1. Let $N$ be a module. For a multilinear map $f\colon\prod_{i\in I}M_i\to N$ and $p\in P$ let $f_p$ be the multilinear map on
   $\prod_{i\in I}M_{i,p(i)}$ with $f_p(y)=f((\iota_{i,p(i)}(y_i))_{i\in I})$. Then $f\mapsto(f_p)_{p\in P}$ is an isomorphism

   $$
   \operatorname{Mult}((M_i)_{i\in I};N)\to\prod_{p\in P}\operatorname{Mult}((M_{i,p(i)})_{i\in I};N).
   $$
:::

:::{prf:proof}
(1) Let $x\in\prod_{i\in I}M_i$, and let $F_i\subseteq J_i$ be the finite set of the indices $j$ with $\pi_{ij}(x_i)\neq0$. If $p$ is not in
the finite set $\prod_{i\in I}F_i$, then a coordinate of $\bigotimes_{i\in I}\pi_{i,p(i)}(x_i)$ is $0$, and this pure tensor is $0$ by
{prf:ref}`prop-expansion-of-multilinear-maps`(1). So the family in the statement is in the direct sum. It depends on $x$ in a
multilinear way, since each of its components does. By {prf:ref}`thm-universal-property-tensor-product-of-a-family`(2) there is exactly
one linear map $h$ with the given values.

Let $k\colon\bigoplus_{p\in P}T_p\to\bigotimes_{i\in I}M_i$ be the linear map that is $\bigotimes_{i\in I}\iota_{i,p(i)}$ on $T_p$. For $x$
as above we have $x_i=\sum_{j\in F_i}\iota_{ij}(\pi_{ij}(x_i))$. So {prf:ref}`prop-expansion-of-multilinear-maps`(2), for the
multilinear map $x\mapsto\bigotimes_{i\in I}x_i$, gives

$$
k\Bigl(h\Bigl(\bigotimes_{i\in I}x_i\Bigr)\Bigr)=\sum_{p\in\prod_{i\in I}F_i}\bigotimes_{i\in I}\iota_{i,p(i)}(\pi_{i,p(i)}(x_i))
=\bigotimes_{i\in I}x_i.
$$

Hence $k\circ h$ is the identity. Conversely let $p\in P$ and $y_i\in M_{i,p(i)}$. The component of
$h\bigl(\bigotimes_{i\in I}\iota_{i,p(i)}(y_i)\bigr)$ for $q\in P$ is $\bigotimes_{i\in I}\pi_{i,q(i)}(\iota_{i,p(i)}(y_i))$. It is
$\bigotimes_{i\in I}y_i$ for $q=p$. For $q\neq p$ one of its coordinates is $0$, so it is $0$. Hence $h\circ k$ is the identity as well.

(2) A linear map on a direct sum is given by its restrictions to the summands, which may be arbitrary linear maps. So by (1) and
{prf:ref}`thm-universal-property-tensor-product-of-a-family`(2) there are isomorphisms

$$
\operatorname{Mult}((M_i)_{i\in I};N)\cong\operatorname{Hom}\Bigl(\bigoplus_{p\in P}T_p,N\Bigr)
\cong\prod_{p\in P}\operatorname{Hom}(T_p,N)\cong\prod_{p\in P}\operatorname{Mult}((M_{i,p(i)})_{i\in I};N).
$$

They take $f$ first to $\bar f\circ k$, where $\bar f$ is the linear map that belongs to $f$, then to the restrictions of this map to the
modules $T_p$, and then to the multilinear maps $y\mapsto\bar f\bigl(\bigotimes_{i\in I}\iota_{i,p(i)}(y_i)\bigr)=f_p(y)$.
:::

For two modules and a direct sum in one factor, (1) is {prf:ref}`prop-tensor-product-direct-sums`.

:::{prf:theorem} Basis and rank of the tensor product of free modules
:label: thm-basis-of-a-tensor-product-of-a-family

Let $I$ be finite, and for every $i\in I$ let $M_i$ be a module with a basis $(e_{ij})_{j\in J_i}$. Let $P=\prod_{i\in I}J_i$.

1. The pure tensors $\bigotimes_{i\in I}e_{i,p(i)}$ with $p\in P$ form a basis of $\bigotimes_{i\in I}M_i$. For
   $x\in\prod_{i\in I}M_i$ the coordinate of $\bigotimes_{i\in I}x_i$ with respect to $\bigotimes_{i\in I}e_{i,p(i)}$ is the product over
   $i\in I$ of the coordinates of $x_i$ with respect to $e_{i,p(i)}$.
1. If $R\neq0$, then $\bigotimes_{i\in I}M_i$ is free of the rank $\prod_{i\in I}\operatorname{rank}M_i$, a product of cardinals. For
   the empty family the rank is $1$.
:::

:::{prf:proof}
(1) Let $e_p=\bigotimes_{i\in I}e_{i,p(i)}$. These tensors generate the module by
{prf:ref}`thm-universal-property-tensor-product-of-a-family`(5). For $q\in P$ let $f_q\colon\prod_{i\in I}M_i\to R$ be the multilinear
map that has the value $1$ at $(e_{i,q(i)})_{i\in I}$ and the value $0$ at $(e_{i,p(i)})_{i\in I}$ for all $p\neq q$. It exists by
{prf:ref}`prop-multilinear-maps-on-bases`(2), and $f_q(x)$ is the product over $i\in I$ of the coordinates of $x_i$ with respect
to $e_{i,q(i)}$. Let $\bar f_q$ be the linear form on $\bigotimes_{i\in I}M_i$ that belongs to $f_q$. Then $\bar f_q(e_q)=1$, and
$\bar f_q(e_p)=0$ for $p\neq q$. So for a linear combination $t=\sum_{p\in P}a_pe_p$ with $a_p=0$ for almost all $p$ we have
$a_q=\bar f_q(t)$ for every $q\in P$. This shows that the coefficients are unique, and that the coordinate of
$\bigotimes_{i\in I}x_i$ with respect to $e_q$ is $f_q(x)$.

(2) A commutative ring $R\neq0$ satisfies the strong rank condition ({prf:ref}`thm-commutative-rings-orzech-property`(3)). So by
{prf:ref}`prop-rank-of-free-modules`(1) the rank of a free module is the cardinality of each of its bases, and the cardinality of
$P$ is the product of the cardinalities of the sets $J_i$.
:::

For two modules this is {prf:ref}`thm-tensor-product-free-modules`(2), and for the tensor powers of one free module it is part of
{prf:ref}`thm-tensor-algebra-of-free-module`(1). The rank of the tensor product of two free modules is in
{prf:ref}`prop-rank-of-free-modules`(5), together with the rank of $\operatorname{Hom}(M,N)$, which is the case of a family with one
member in {prf:ref}`prop-multilinear-maps-on-bases`(3).

(sec-duals-and-infinite-families)=
## Dual modules and infinite families

:::{prf:proposition} Dual of the tensor product of a family
:label: prop-dual-of-a-tensor-product-of-a-family

Let $I$ be finite, and let $(M_i)_{i\in I}$ be a family of modules.

1. For every module $N$ there is exactly one linear map

   $$
   \theta_N\colon\Bigl(\bigotimes_{i\in I}M_i^*\Bigr)\otimes N\to\operatorname{Mult}((M_i)_{i\in I};N)
   $$

   that takes $\bigl(\bigotimes_{i\in I}\varphi_i\bigr)\otimes y$ to the multilinear map
   $x\mapsto\bigl(\prod_{i\in I}\varphi_i(x_i)\bigr)y$, for all $\varphi_i\in M_i^*$ and $y\in N$. There is exactly one linear map

   $$
   \theta\colon\bigotimes_{i\in I}M_i^*\to\Bigl(\bigotimes_{i\in I}M_i\Bigr)^*
   $$

   such that $\theta\bigl(\bigotimes_{i\in I}\varphi_i\bigr)$ has the value $\prod_{i\in I}\varphi_i(x_i)$ at $\bigotimes_{i\in I}x_i$ for
   all $\varphi_i\in M_i^*$ and $x_i\in M_i$.
1. If every $M_i$ is a direct summand of a module with a finite basis, then $\theta$ is an isomorphism, and so is $\theta_N$ for every
   module $N$.
1. If every $M_i$ has a finite basis $(e_{ij})_{j\in J_i}$ with the dual basis $(e_{ij}^*)_{j\in J_i}$, then $\theta$ takes the
   elements $\bigotimes_{i\in I}e_{i,p(i)}^*$ with $p\in\prod_{i\in I}J_i$ to the dual basis of the basis
   $\bigl(\bigotimes_{i\in I}e_{i,p(i)}\bigr)_p$ of $\bigotimes_{i\in I}M_i$.
:::

:::{prf:proof}
(1) For $\varphi_i\in M_i^*$ and $y\in N$ let $m_{\varphi,y}(x)=\bigl(\prod_{i\in I}\varphi_i(x_i)\bigr)y$. This is a multilinear map in
$x$, and it is linear in $y$ and in each $\varphi_i$. For fixed $y$ there is by
{prf:ref}`thm-universal-property-tensor-product-of-a-family`(2) a linear map $\beta_y$ from $\bigotimes_{i\in I}M_i^*$ to
$\operatorname{Mult}((M_i)_{i\in I};N)$ with $\beta_y\bigl(\bigotimes_{i\in I}\varphi_i\bigr)=m_{\varphi,y}$. For a pure tensor $t$ the
element $\beta_y(t)$ is linear in $y$, so this holds for all $t$. Hence $(t,y)\mapsto\beta_y(t)$ is bilinear, and
{prf:ref}`thm-tensor-product-universal-property`(2) gives $\theta_N$. It is unique, because the elements
$\bigl(\bigotimes_{i\in I}\varphi_i\bigr)\otimes y$ generate the module. For $N=R$ let $\theta(t)$ be the linear form on
$\bigotimes_{i\in I}M_i$ that belongs to the multilinear map $\theta_R(t\otimes1)$. This map $\theta$ is linear with the required values,
and it is unique, because the pure tensors generate both tensor products.

(2) The map $t\mapsto t\otimes1$ is an isomorphism from $\bigotimes_{i\in I}M_i^*$ to $\bigl(\bigotimes_{i\in I}M_i^*\bigr)\otimes R$
({prf:ref}`prop-tensor-product-isomorphisms`(1)). So $\theta$ is an isomorphism if and only if $\theta_R$ is one, and it suffices
to treat $\theta_N$.

First let every $M_i$ have a finite basis $(e_{ij})_{j\in J_i}$, and let $P=\prod_{i\in I}J_i$. The linear forms $e_{ij}^*$ with
$j\in J_i$ are a basis of $M_i^*$ ({prf:ref}`prop-dual-basis`(3)). So the tensors $\varepsilon_p=\bigotimes_{i\in I}e_{i,p(i)}^*$
with $p\in P$ are a basis of $\bigotimes_{i\in I}M_i^*$ ({prf:ref}`thm-basis-of-a-tensor-product-of-a-family`(1)). By
{prf:ref}`thm-tensor-product-free-modules`(1) every element of $\bigl(\bigotimes_{i\in I}M_i^*\bigr)\otimes N$ is equal to $\sum_{p\in
P}\varepsilon_p\otimes y_p$ for exactly one family $(y_p)_{p\in P}$ in $N$. Its image under $\theta_N$ is the map

$$
x\mapsto\sum_{p\in P}\Bigl(\prod_{i\in I}e_{i,p(i)}^*(x_i)\Bigr)y_p.
$$

By {prf:ref}`prop-multilinear-maps-on-bases`(2) every multilinear map on $(M_i)_{i\in I}$ with values in $N$ has this form for
exactly one family $(y_p)_{p\in P}$. So $\theta_N$ is bijective.

In the general case there are modules $F_i$ with finite bases and linear maps $s_i\colon M_i\to F_i$ and $r_i\colon F_i\to M_i$ with
$r_i\circ s_i=\mathrm{id}$. For a family $L=(L_i)_{i\in I}$ of modules let $A(L)=\bigl(\bigotimes_{i\in I}L_i^*\bigr)\otimes N$ and
$B(L)=\operatorname{Mult}((L_i)_{i\in I};N)$, and let $\theta^L\colon A(L)\to B(L)$ be the map in (1). A family $g$ of linear maps
$g_i\colon L_i\to L'_i$ gives the linear maps

$$
A(g)=\Bigl(\bigotimes_{i\in I}g_i^*\Bigr)\otimes\mathrm{id}_N\colon A(L')\to A(L),\qquad
B(g)\colon B(L')\to B(L),\quad B(g)(f)(x)=f((g_i(x_i))_{i\in I}),
$$

where $g_i^*(\varphi)=\varphi\circ g_i$ is the transpose. We have $\theta^L\circ A(g)=B(g)\circ\theta^{L'}$, since both sides take
$\bigl(\bigotimes_{i\in I}\varphi_i\bigr)\otimes y$ to the map $x\mapsto\bigl(\prod_{i\in I}\varphi_i(g_i(x_i))\bigr)y$. For the families
$M$ and $F$ with the maps $s$ and $r$ it follows from $r_i\circ s_i=\mathrm{id}$ that $A(s)\circ A(r)=\mathrm{id}$ and
$B(s)\circ B(r)=\mathrm{id}$, by the rules for transposes ({prf:ref}`prop-transpose-of-linear-maps`(2)) and for tensor products of
linear maps ({prf:ref}`prop-tensor-product-of-a-family-of-maps`(2) and {prf:ref}`prop-tensor-product-of-maps`(2)). The map $\theta^F$
is bijective by the first case. Let $\kappa=A(s)\circ(\theta^F)^{-1}\circ B(r)$. Then

$$
\begin{aligned}
\theta^M\circ\kappa&=B(s)\circ\theta^F\circ(\theta^F)^{-1}\circ B(r)=B(s)\circ B(r)=\mathrm{id},\\
\kappa\circ\theta^M&=A(s)\circ(\theta^F)^{-1}\circ\theta^F\circ A(r)=A(s)\circ A(r)=\mathrm{id}.
\end{aligned}
$$

So $\theta^M=\theta_N$ is an isomorphism.

(3) The linear form $\theta\bigl(\bigotimes_{i\in I}e_{i,p(i)}^*\bigr)$ takes $\bigotimes_{i\in I}e_{i,q(i)}$ to
$\prod_{i\in I}e_{i,p(i)}^*(e_{i,q(i)})$. This is $1$ for $q=p$, and otherwise one factor is $0$.
:::

The direct summands of modules with a finite basis are the finitely generated projective modules
({prf:ref}`prop-projective-modules-are-direct-summands`). For two free modules the statements on $\theta$ are
{prf:ref}`prop-dual-of-tensor-product`, and for a family with one member $\theta_N$ is the map of
{prf:ref}`prop-linear-maps-as-tensors`.

:::{prf:example} Failure of the duality for tensor products
:label: ex-dual-of-a-tensor-product-not-an-isomorphism

Let $M$ be a module, and let $\theta\colon M^*\otimes M^*\to(M\otimes M)^*$ be the linear map of
{prf:ref}`prop-dual-of-a-tensor-product-of-a-family` for the family $M_1=M_2=M$, where the tensor products of two modules are
written as in {prf:ref}`thm-universal-property-tensor-product-of-a-family`(4). The map $\theta$ need not be an isomorphism.

1. Let $p$ be a prime number, $R=\mathbb{Z}/p^2\mathbb{Z}$, and $M=R/pR$. Then $M^*\otimes M^*$ and $(M\otimes M)^*$ both have $p$
   elements, but $\theta=0$.
1. Let $R$ be a field, and let $M$ be a vector space with an infinite basis $(e_j)_{j\in J}$. Then $\theta$ is not surjective: the linear
   form $b$ on $M\otimes M$ with $b(e_j\otimes e_j)=1$ and $b(e_j\otimes e_k)=0$ for $j\neq k$ is not in its image.
:::

:::{prf:proof}
(1) Let $e$ be the class of $1$ in $M$. A linear form $\varphi$ on $M$ is determined by $\varphi(e)$, which can be any element $a\in R$ with
$pa=0$, that is, any element of $pR$. So $M^*\cong pR\cong M$. The module $M\otimes M$ is generated by $e\otimes e$, and
$p(e\otimes e)=0$, so it has at most $p$ elements. It is not $0$, because the multiplication of the ring $R/pR$ is a bilinear map
$M\times M\to M$ that is not $0$. Hence $M\otimes M\cong M$. It follows that $M^*\otimes M^*\cong M$ and $(M\otimes M)^*\cong M^*\cong M$
have $p$ elements. For $\varphi,\psi\in M^*$ and $x,y\in M$ the product $\varphi(x)\psi(y)$ is in $pR\cdot pR=0$. So $\theta$ is $0$ on
all pure tensors.

(2) The form $b$ exists by {prf:ref}`thm-tensor-product-free-modules`(2). Every element of $M^*\otimes M^*$ is a sum
$t=\sum_{k=1}^n\varphi_k\otimes\psi_k$. The subspace $W$ of the $x\in M$ with $\varphi_1(x)=\dots=\varphi_n(x)=0$ is the kernel of a linear
map $M\to R^n$, so it is not $0$, because $M$ has infinite dimension. For $x\in W$ and $y\in M$ we have
$\theta(t)(x\otimes y)=\sum_{k=1}^n\varphi_k(x)\psi_k(y)=0$. But for an element $x\neq0$ of $W$ there is an index $j$ such that the
coordinate of $x$ with respect to $e_j$ is not $0$. This coordinate is $b(x\otimes e_j)$. So $b\neq\theta(t)$.
:::

The definition of the tensor product and items (1) to (3) of the universal property do not need a finite set $I$. The same is true of
{prf:ref}`prop-tensor-product-of-a-family-of-maps` and {prf:ref}`prop-regrouping-tensor-products-of-families`, with a finite set $A$ in
item (3) of the second one. The next example shows that other statements can fail for infinite families, even for vector spaces of
dimension one.

:::{prf:example} Infinite tensor products of one-dimensional spaces
:label: ex-infinite-tensor-product-of-lines

Let $K$ be a field, let $I$ be an infinite set, and let $T=\bigotimes_{i\in I}K$ be the tensor product of the family with the member $K$ for
every $i\in I$. Let $G$ be the group of all families $c=(c_i)_{i\in I}$ of nonzero elements of $K$, with the product
$cd=(c_id_i)_{i\in I}$, and let $H$ be the subgroup of the families with $c_i=1$ for almost all $i\in I$.

1. If $c\in G$ and $h\in H$, then $\bigotimes_{i\in I}h_ic_i=a\bigotimes_{i\in I}c_i$, where $a$ is the product of the finitely many
   $h_i$ with $h_i\neq1$.
1. Let $C$ be a subset of $G$ that contains exactly one element of each coset of $H$. Then the tensors $\bigotimes_{i\in I}c_i$ with
   $c\in C$ form a basis of $T$.
1. If $K$ has two elements, then $T$ has dimension $1$. If $K$ has more than two elements, then $T$ has infinite dimension.
1. Let $K$ have more than two elements, and let $I=B\times\{1,2\}$ with an infinite set $B$. For $b\in B$ let $I_b=\{b\}\times\{1,2\}$.
   There is no map

   $$
   \bigotimes_{b\in B}\Bigl(\bigotimes_{i\in I_b}K\Bigr)\to\bigotimes_{i\in I}K
   $$

   that takes $\bigotimes_{b\in B}\bigl(\bigotimes_{i\in I_b}x_i\bigr)$ to $\bigotimes_{i\in I}x_i$ for all families $x=(x_i)_{i\in I}$ in
   $K$.
:::

:::{prf:proof}
(1) Multiply the finitely many coordinates $c_i$ with $h_i\neq1$ by $h_i$, one after the other. Each step multiplies the pure tensor by
$h_i$, because it is linear in each coordinate.

(2) A pure tensor with a coordinate $0$ is $0$. For every other pure tensor $\bigotimes_{i\in I}x_i$ we have $x\in G$, and there are $c\in
C$ and $h\in H$ with $x=hc$. So the pure tensor is a multiple of $\bigotimes_{i\in I}c_i$ by (1). Hence the tensors in the statement
generate $T$.

For $c\in G$ define a map $f_c\colon\prod_{i\in I}K\to K$ as follows. If $x_i=c_i$ for almost all $i\in I$, let $f_c(x)$ be the product of
the finitely many elements $x_ic_i^{-1}$ with $x_i\neq c_i$. Otherwise let $f_c(x)=0$. This map is multilinear. To see this, let $k\in I$,
and fix the coordinates $x_i$ with $i\neq k$. If $x_i\neq c_i$ for infinitely many of them, then $f_c(x)=0$ for all $x_k\in K$. Otherwise
$f_c(x)=ax_kc_k^{-1}$, where $a$ is the product of the finitely many elements $x_ic_i^{-1}$ with $i\neq k$ and $x_i\neq c_i$. In both cases
$f_c(x)$ is linear in $x_k$. Let $\bar f_c$ be the linear form on $T$ that belongs to $f_c$. Then $\bar f_c\bigl(\bigotimes_{i\in
I}c_i\bigr)=1$. If $d\in C$ and $d\neq c$ for an element $c\in C$, then $dc^{-1}$ is not in $H$. So $d_i\neq c_i$ for infinitely many $i$,
and $\bar f_c\bigl(\bigotimes_{i\in I}d_i\bigr)=0$. Therefore the tensors in the statement are linearly independent.

(3) By (2) the dimension of $T$ is the number of cosets of $H$ in $G$. If $K$ has two elements, then $G$ has one element. Otherwise let $a$
be an element of $K$ with $a\neq0$ and $a\neq1$. The infinite set $I$ contains disjoint infinite subsets $I_1,I_2,\dots$. Let $c^{(n)}\in G$
have the coordinate $a$ for $i\in I_n$ and the coordinate $1$ for all other $i$. For $m\neq n$ the families $c^{(m)}$ and $c^{(n)}$ differ
in all coordinates with indices in $I_m\cup I_n$, so they are in different cosets of $H$.

(4) Let $u$ be an element of $K$ with $u\neq0$ and $u\neq1$. Let $x_{(b,1)}=u$ and $x_{(b,2)}=u^{-1}$ for all $b\in B$, and let $y_i=1$ for
all $i\in I$. The pure tensor is linear in each coordinate, so

$$
\bigotimes_{i\in I_b}x_i=uu^{-1}\bigotimes_{i\in I_b}1=\bigotimes_{i\in I_b}y_i
$$

for every $b\in B$. Hence $x$ and $y$ give the same element of $\bigotimes_{b\in B}\bigl(\bigotimes_{i\in I_b}K\bigr)$, and a map as in (4)
would give $\bigotimes_{i\in I}x_i=\bigotimes_{i\in I}y_i$. But $x_i\neq y_i$ for all $i\in I$, so $x$ and $y$ are in different cosets of
$H$. By (2), for a set $C$ that contains $x$ and $y$, the tensors $\bigotimes_{i\in I}x_i$ and $\bigotimes_{i\in I}y_i$ are linearly
independent. So they are different, and there is no such map.
:::

In this example every factor has the basis $(1)$. For $|K|>2$ the tensor $\bigotimes_{i\in I}1$ does not generate $T$, and a form $f_c$
with $c\notin H$ is a multilinear map that is $0$ at the family $(1)_{i\in I}$ but is not $0$. So
{prf:ref}`thm-basis-of-a-tensor-product-of-a-family`, {prf:ref}`prop-multilinear-maps-on-bases`(1), and
{prf:ref}`thm-universal-property-tensor-product-of-a-family`(5) do not hold for infinite families. By (4)
{prf:ref}`prop-regrouping-tensor-products-of-families`(3) does not hold for an infinite set $A$. The infinite tensor products of
factors in {prf:ref}`thm-infinite-tensor-factors` are a different construction, which uses a state on each factor.

% history

The tensor product of more than two modules appears in the literature in two forms. Knapp forms the tensor product of $n$ vector spaces
step by step from the tensor product of two spaces, with the remark that a direct construction is possible but not needed
(Chapter VI, Section 7, p. 280 of {cite}`Knapp2016a`). Gallier and Quaintance construct the tensor product of $n$ vector spaces directly, as a
quotient of the free vector space on the product of the spaces (Theorem 33.6, p. 1182 of {cite}`GallierQuaintance2026`), and they say that the
construction can be used for modules over a commutative ring (Section 35.3, p. 1290 of {cite}`GallierQuaintance2026`). Conrad describes both
constructions for modules (Section 3, p. 11 of {cite}`ConradTensorProducts`). The Stacks Project states the universal property for finitely
many modules and compares the tensor product of three modules with the iterated ones (Tags 00CZ and 00D0 of {cite}`StacksProject`). Multilinear
maps on several spaces are defined in the same books and notes (Chapter VI, Section 6, p. 263 of {cite}`Knapp2016a`) (Definition 7.3, p. 223, and Definition 33.4, p. 1176 of {cite}`GallierQuaintance2026`) (Section 2, p. 4 of {cite}`ConradTensorProducts`). Knapp uses their expansion on
basis vectors in the construction of the determinant (Chapter II, Section 7, p. 67 of {cite}`Knapp2016a`).

Conrad proves the statements on generators, currying, linear maps, permutations of the factors, direct sums, and bases for two factors or
for the powers of one module or vector space (Theorems 3.3, 4.14, 5.4, and 5.7, pp. 10, 18, 26, and 29 of {cite}`ConradTensorProducts`)
(Section 2 up to Theorem 2.18, pp. 1–8, and Corollary 5.18, p. 23 of {cite}`ConradTensorProductsII`). The basis for $n$ vector spaces is in
the manuscript of Gallier and Quaintance (Proposition 33.12, pp. 1188–1189 of {cite}`GallierQuaintance2026`). For finite-dimensional spaces
$M_i$ it also has the isomorphisms between $\bigotimes_iM_i^*$, the dual space of $\bigotimes_iM_i$, and the space of multilinear forms
(Propositions 33.16 and 33.17, pp. 1195–1196 of {cite}`GallierQuaintance2026`), and the description of the multilinear maps with values in any
vector space (Proposition 33.20, p. 1200 of {cite}`GallierQuaintance2026`). A remark there extends the duality to finitely generated projective
modules over a commutative ring and refers to the third chapter of Bourbaki's *Algèbre* (p. 1197 of {cite}`GallierQuaintance2026`). For
one such module and linear maps with values in any module the manuscript has a sketch of a proof (Proposition 35.11, pp. 1290–1291 of {cite}`GallierQuaintance2026`). The first part of {prf:ref}`ex-dual-of-a-tensor-product-not-an-isomorphism` follows two
examples of Conrad, in which other natural maps between isomorphic modules with $p$ elements are $0$ (Remark 5.10 and Example 5.12, pp. 31–32 of {cite}`ConradTensorProducts`).

According to Ng, infinite tensor products are often defined as inductive limits of finite tensor products, and the only other approach
that Ng knew was von Neumann's theory of infinite direct products of Hilbert spaces (p. 1 of {cite}`Ng2013`). The paper of Ng, which appeared
in 2013, studies the infinite tensor products that are defined by multilinear maps on an infinite family, for vector spaces over the
complex numbers, and calls them genuine infinite tensor products. Ng decomposes the tensor product of an infinite family into a direct sum
of inductive limits and describes a basis of it (Theorem 2.5, Proposition 2.6, and Corollary 2.7, pp. 5–6 of {cite}`Ng2013`). For the complex
numbers the basis in {prf:ref}`ex-infinite-tensor-product-of-lines` is a special case, and the multilinear forms $f_c$ generalise a
form of Ng (Example 2.2(a), p. 4 of {cite}`Ng2013`). The notes of Conrad and the manuscript of Gallier and Quaintance have not been refereed.

% formalisation-note

The formalisation links to Mathlib on this page point to the directories `Mathlib/LinearAlgebra/Multilinear` and
`Mathlib/LinearAlgebra/PiTensorProduct`. In the first one, multilinear maps and their expansion are in `Basic` and currying
is in `Curry` (both by Sébastien Gouëzel), bases are in `Basis` (by Joseph Myers, Eric Wieser, and Daniel Morrison), free
modules of finite rank are in `FiniteDimensional` (by Oliver Nash), direct sums are in `DirectSum` (by Sophie Morel) and
`DFinsupp` (by Eric Wieser and Sophie Morel), and the tensor product of two multilinear maps is in `TensorProduct` (by Eric
Wieser). In the second one, the definition, the universal property, the linear maps, and the regrouping of two blocks are in `Basic`
(by Frédéric Dupuis and Eric Wieser), bases are in `Basis` (by Daniel Morrison and Sophie Morel), direct sums are in
`DirectSum` and `DFinsupp` (by Sophie Morel and Eric Wieser), dual modules are in `Dual` (by Daniel Morrison and Sophie
Morel), and generators are in `Generators` and `Finite` (by Joël Riou). Mathlib works over commutative semirings in most of
these files, and with maps that are linear with respect to a homomorphism of the rings. Its tensor product of a family is a quotient of the
free additive monoid on the pairs of a scalar and an element of the product, so that the scalars are part of the construction and the empty
family gives $R$. In Mathlib the set of indices is arbitrary, and it is assumed to be finite only where this is needed. For finitely
generated projective modules the isomorphism $\theta_N$ for one module and the isomorphism $\theta$ for two modules are in
`Mathlib/LinearAlgebra/Contraction.lean` (by Oliver Nash and Antoine Labelle). The following results were not found in Mathlib,
but they are in Tau Ceti (by the Tau Ceti contributors). In the directory `TauCeti/LinearAlgebra/PiTensorProduct`, the step from
$n$ to $n+1$ factors in the comparison with the iterated tensor product, {prf:ref}`thm-universal-property-tensor-product-of-a-family`(4),
is in `Fin`, the regrouping into finitely many blocks, {prf:ref}`prop-regrouping-tensor-products-of-families`(3), is in
`Sigma`, the naturality of the regrouping of two blocks is in `SumSplit`, the tensor product of left inverses is in
`Map`, and the rank of the tensor product of finitely generated free modules is in `Basis/Basic`. For any finite number of
finitely generated projective modules, $\theta$ is an isomorphism by a result in `Hom` on the tensor product of modules of linear
maps. The formula in {prf:ref}`prop-multilinear-maps-on-bases`(2) for finite bases is in
`TauCeti/LinearAlgebra/Multilinear/Basis.lean`. No declarations were found in either library for this formula with infinite bases,
for the rank of the module of multilinear maps, for the uniqueness in {prf:ref}`thm-universal-property-tensor-product-of-a-family`(3),
for the comparison with the iterated tensor product of $n$ modules as one statement, for the rank of the tensor product of modules of
infinite rank, for the two examples, and for $\theta_N$ with more than one module.
