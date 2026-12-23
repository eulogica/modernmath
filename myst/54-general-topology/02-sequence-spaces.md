---
description: "Sequence spaces in topology: the Cantor and Baire spaces, cylinders, the metric of first differences, and the trees of finite sequences that give closed sets."
---

(sec-sequence-spaces)=
# Sequence spaces and trees

The *sequence spaces* of this entry are the products $X=\prod_nE_n$ of a sequence of
discrete sets: a point of $X$ is a sequence $x=(x(0),x(1),\dots)$ with $x(n)\in E_n$, and
two points are close when they agree on a long initial segment. The main examples are
the *Cantor space* $2^{\mathbb{N}}$, of the sequences of zeros and ones, and the
*Baire space* $\mathbb{N}^{\mathbb{N}}$, of the sequences of natural numbers. In
functional analysis a sequence space is a vector space of sequences, such as $c_0$ or
$\ell^p$; for these see [](#sec-sequence-spaces-structure).

For example, in the Cantor space the sequences $(0,0,0,0,\dots)$ and $(0,0,1,0,\dots)$,
with all later terms zero, first differ at the index $2$, so their distance is
$2^{-2}=1/4$ ({prf:ref}`def-first-difference-metric`). The sequences without two consecutive
ones form a closed set: a sequence outside it has two consecutive ones among its first
$n$ terms, for some $n$, and so has every sequence with the same first $n$ terms. The
tree of this closed set consists of the finite sequences of zeros and ones without two
consecutive ones ({prf:ref}`prop-tree-closed-sets`).

This entry contains:

- {prf:ref}`def-cylinder` and {prf:ref}`prop-cylinders`: the cylinders, a basis of the
  topology;
- {prf:ref}`def-first-difference-metric` and {prf:ref}`prop-first-difference-metric`: the
  metric of first differences, a complete ultrametric;
- {prf:ref}`prop-lipschitz-cylinders`: the maps that do not increase distances;
- {prf:ref}`thm-retraction`: retractions onto closed sets;
- {prf:ref}`def-countable-product-metric` and {prf:ref}`prop-countable-product-metric`: a
  metric on a countable product of metric spaces;
- {prf:ref}`prop-separating-embedding`: metrizability of a compact space separated by
  countably many continuous maps into metric spaces;
- {prf:ref}`def-tree` and {prf:ref}`prop-tree-closed-sets`: trees, and the
  correspondence between pruned trees and closed sets;
- {prf:ref}`def-tree-operations` and {prf:ref}`prop-tree-operations`: subtrees and
  grafting, which move a tree below and above a node.

The spaces of descriptive set theory are built from the Baire space and the Cantor
space, and from the trees of finite sequences that describe their closed sets. The
retractions of {prf:ref}`thm-retraction` give the continuous surjections of the
Baire space onto the nonempty Polish spaces ({prf:ref}`thm-baire-space-surjection`).

In this entry $(E_n)_{n\in\mathbb{N}}$ is a sequence of sets and
$X=\prod_nE_n$ is the set of sequences $x=(x(0),x(1),\dots)$ with $x(n)\in E_n$ for
every $n$; for $n\in\mathbb{N}$, $x|n=(x(0),\dots,x(n-1))$. When each $E_n$ carries
the discrete topology, $X$ carries the product topology. For a set $A$,
$A^{<\mathbb{N}}$ is the set of finite sequences $s=(s(0),\dots,s(k-1))$ of
elements of $A$, of length $k\geq0$, and $s^\frown t$ is the concatenation of $s$
and $t$; $s$ is an *initial segment* of $t$ if $s=t|k$ for some $k$, that is,
if $t=s^\frown u$ for some $u$. The empty sequence is written $\emptyset$. A
countable set is finite or countably infinite.

:::{prf:definition} First difference, cylinder
:label: def-cylinder

For distinct $x,y\in X$, the *first difference* $\Delta(x,y)$ of $x$ and $y$ is
the least $n$ with $x(n)\neq y(n)$; by convention $\Delta(x,x)=0$. For $x\in X$ and
$n\in\mathbb{N}$, the *cylinder* of length $n$ around $x$ is

$$
N_n(x)=\{y\in X:y(i)=x(i)\text{ for all }i<n\}=\{y\in X:y|n=x|n\},
$$
:::

:::{prf:proposition}
:label: prop-cylinders

Let $x,y,z\in X$ and $m,n\in\mathbb{N}$.

1. $N_0(x)=X$, and $N_n(x)\subseteq N_m(x)$ if $m\leq n$.
1. $y\in N_n(x)$ if and only if $x\in N_n(y)$, if and only if $N_n(y)=N_n(x)$.
1. $\Delta(x,y)=\Delta(y,x)$. If $x\neq y$, then $y\in N_n(x)$ if and only if
   $n\leq\Delta(x,y)$. If $x\neq z$, then $\min(\Delta(x,y),\Delta(y,z))\leq
   \Delta(x,z)$.
1. If each $E_n$ is discrete, every cylinder is open, and the cylinders form a
   basis of the topology of $X$.
:::

:::{prf:proof}
(1) and (2) are immediate from the definition, since both conditions in (2) say
that $x|n=y|n$. (3) The first claim is clear. If $x\neq y$, then $x(i)=y(i)$ for
$i<\Delta(x,y)$ and $x(\Delta(x,y))\neq y(\Delta(x,y))$, so $x|n=y|n$ exactly when
$n\leq\Delta(x,y)$. If $x\neq z$ and $k=\min(\Delta(x,y),\Delta(y,z))$, then $x$ and
$y$ agree below $\Delta(x,y)$ if $x\neq y$, and everywhere if $x=y$, and likewise
for $y$ and $z$, so $x$ and $z$ agree below $k$ and $\Delta(x,z)\geq k$. (4) The
cylinder $N_n(x)$ is the product of the open sets $\{x(i)\}$ for $i<n$ and $E_i$ for
$i\geq n$, so it is open. The product topology has as basis the sets
$\prod_iU_i$ with $U_i=E_i$ for all but finitely many $i$; such a set containing
$x$ contains $N_n(x)$ as soon as $U_i=E_i$ for all $i\geq n$, since each $\{x(i)\}$
is contained in $U_i$.
:::

:::{prf:definition} Metric of first differences
:label: def-first-difference-metric

The *metric of first differences* on $X$ is

$$
d(x,y)=2^{-\Delta(x,y)}\quad(x\neq y),\qquad d(x,x)=0.
$$

The metric with $2^{-\Delta(x,y)-1}$ in place of $2^{-\Delta(x,y)}$ is also in use;
it differs from $d$ by a factor $1/2$.
:::

:::{prf:proposition}
:label: prop-first-difference-metric

1. The function $d$ is a metric on $X$ with values in $[0,1]$, and it is an
   ultrametric: $d(x,z)\leq\max(d(x,y),d(y,z))$ for all $x,y,z\in X$.
1. For $x,y\in X$ and $n\in\mathbb{N}$, $y\in N_n(x)$ if and only if
   $d(x,y)\leq2^{-n}$.
1. If each $E_n$ is discrete, $d$ is compatible with the topology of $X$, and
   $(X,d)$ is complete.

:::

:::{prf:proof}
(1) The function $d$ is symmetric by {prf:ref}`prop-cylinders`(3), takes
values in $\{0\}\cup\{2^{-n}:n\in\mathbb{N}\}\subseteq[0,1]$, and vanishes only on
the diagonal. If $x=z$, or $x=y$, or $y=z$, the ultrametric inequality is clear.
Otherwise $\Delta(x,z)\geq\min(\Delta(x,y),\Delta(y,z))$ by
{prf:ref}`prop-cylinders`(3), so $d(x,z)\leq\max(d(x,y),d(y,z))$; and the
ultrametric inequality implies the triangle inequality.
(2) For $y=x$ both sides hold. For $y\neq x$, $y\in N_n(x)$ if and only if
$n\leq\Delta(x,y)$, that is, $2^{-\Delta(x,y)}\leq2^{-n}$.
(3) As $d$ takes no values between $2^{-n}$ and $2^{-n+1}$, (2) shows that the open
ball of radius $2^{-n+1}$ about $x$ is $N_n(x)$. So every cylinder is an open ball,
and every open ball about $x$ contains a cylinder $N_n(x)$; by
{prf:ref}`prop-cylinders`(4), the metric topology is the product topology.
Let $(x_k)$ be a Cauchy sequence. For each $n$ there is $K_n$ with
$d(x_k,x_l)\leq2^{-n}$, that is, $x_k|n=x_l|n$, for $k,l\geq K_n$; we may take
$K_n$ increasing. Let $x(n)=x_{K_{n+1}}(n)$. Then $x_k|n=x|n$ for $k\geq K_n$, so
$d(x_k,x)\leq2^{-n}$ for $k\geq K_n$, and $x_k\to x$.
:::

:::{prf:proposition}
:label: prop-lipschitz-cylinders

Let $(Y,\rho)$ be a metric space and $f\colon X\to Y$. Then
$\rho(f(x),f(y))\leq d(x,y)$ for all $x,y\in X$ if and only if
$\rho(f(x),f(y))\leq2^{-n}$ whenever $y\in N_n(x)$.
:::

:::{prf:proof}
If $f$ does not increase distances and $y\in N_n(x)$, then
$\rho(f(x),f(y))\leq d(x,y)\leq2^{-n}$ by
{prf:ref}`prop-first-difference-metric`(2). Conversely, for $x\neq y$ put
$n=\Delta(x,y)$: then $y\in N_n(x)$, so $\rho(f(x),f(y))\leq2^{-n}=d(x,y)$.
:::

:::{prf:theorem}
:label: thm-retraction

Suppose that each $E_n$ is discrete, and let $F\subseteq X$ be a nonempty closed
set. There is a map $r\colon X\to F$ with $r(x)=x$ for every $x\in F$ and
$d(r(x),r(y))\leq d(x,y)$ for all $x,y\in X$; in particular $r$ is continuous, and
$F$ is a retract of $X$.
:::

:::{prf:proof}
Let $S$ be the set of
finite sequences $x|n$ with $x\in F$ and $n\in\mathbb{N}$. Every element of $S$ is a
proper initial segment of another element of $S$, and every initial segment of an
element of $S$ is in $S$. For every finite sequence $s$ with $s(i)\in E_i$ for all
$i$ less than its length, define $\varphi(s)\in S$, of the same length as $s$, by
induction on the length: $\varphi$ of the empty sequence is the empty sequence,
which is in $S$ as $F\neq\emptyset$; and for $s$ of length $n$ and $a\in E_n$,
$$
\varphi(s^\frown a)=\begin{cases}s^\frown a&\text{if }s^\frown a\in S,\\
\varphi(s)^\frown b&\text{otherwise,}\end{cases}
$$
where $b\in E_n$ is chosen with $\varphi(s)^\frown b\in S$, which exists since
$\varphi(s)\in S$. In the first case $s\in S$, and by induction $\varphi(s)=s$ for
every $s\in S$; so in both cases $\varphi(s)$ is an initial segment of
$\varphi(s^\frown a)$. Hence for $x\in X$ the sequences $\varphi(x|n)$ are the
initial segments of a single sequence $r(x)\in X$, with $r(x)|n=\varphi(x|n)$ for
every $n$.

Each $r(x)|n$ is in $S$, so there is $y_n\in F$ with $y_n\in N_n(r(x))$; by
{prf:ref}`prop-first-difference-metric`(2) $y_n\to r(x)$, and $r(x)\in F$
as $F$ is closed. If $x\in F$, then $x|n\in S$ and $r(x)|n=x|n$ for every $n$, so
$r(x)=x$. If $y\in N_n(x)$, then $r(y)|n=\varphi(y|n)=\varphi(x|n)=r(x)|n$, so
$d(r(x),r(y))\leq2^{-n}$; by {prf:ref}`prop-lipschitz-cylinders` (applied
to $r$ as a map into $X$), $d(r(x),r(y))\leq d(x,y)$.
:::

:::{prf:definition} Metric on a countable product
:label: def-countable-product-metric

Let $I$ be a countable set with an injection $e\colon I\to\mathbb{N}$, and let
$(Y_i,d_i)_{i\in I}$ be metric spaces. The *product metric* on $\prod_{i\in
I}Y_i$, for $e$, is
$$
d(x,y)=\sum_{i\in I}\min\bigl(2^{-e(i)},d_i(x(i),y(i))\bigr).
$$
The series converges, as $\sum_{i\in I}2^{-e(i)}\leq\sum_n2^{-n}=2$.
:::

:::{prf:proposition}
:label: prop-countable-product-metric

With the notation of {prf:ref}`def-countable-product-metric`:

1. $d$ is a metric on $\prod_iY_i$, and
   $\min(2^{-e(i)},d_i(x(i),y(i)))\leq d(x,y)$ for every $i$; so
   $d_i(x(i),y(i))\leq d(x,y)$ whenever $d(x,y)<2^{-e(i)}$.
1. $d$ is compatible with the product topology. In particular a countable
   product of metrizable spaces is metrizable.

On a product of a sequence of
metric spaces $(Y_n,d_n)$ the metric
$\sum_n2^{-n-1}d_n(x(n),y(n))/(1+d_n(x(n),y(n)))$ is also in use.
:::

:::{prf:proof}
(1) Each term is nonnegative and at most $d(x,y)$. The function $d$ is symmetric,
and it vanishes only when $d_i(x(i),y(i))=0$ for every $i$, that is, when $x=y$.
For $c>0$ and $a,b\geq0$, $\min(c,a+b)\leq\min(c,a)+\min(c,b)$; applied to each
term with the triangle inequality of $d_i$, this gives the triangle inequality of
$d$. If $d(x,y)<2^{-e(i)}$, then the term of $i$, which is at most $d(x,y)$, is not
$2^{-e(i)}$, so it is $d_i(x(i),y(i))$.
(2) By (1), each coordinate map is continuous for $d$ (it does not increase
distances below $2^{-e(i)}$), so every set open in the product topology is open for
$d$. Conversely, let $x\in\prod_iY_i$ and $\varepsilon>0$. Choose a finite set
$J\subseteq I$ with $\sum_{i\notin J}2^{-e(i)}<\varepsilon/2$, and let $U$ be the set
of $y$ with $d_i(x(i),y(i))<\varepsilon/(2|J|+2)$ for $i\in J$, which is open in the
product topology. For $y\in U$, $d(x,y)<\varepsilon/2+\varepsilon/2$, so $U$ lies in
the ball of radius $\varepsilon$ about $x$.
:::

:::{prf:proposition}
:label: prop-separating-embedding

Let $I$ be a countable set with an injection $e\colon I\to\mathbb{N}$, let
$(Y_i,d_i)_{i\in I}$ be metric spaces, and let $Z$ be a set with maps
$f_i\colon Z\to Y_i$ that separate points: for distinct $z,w\in Z$ there is $i$ with
$f_i(z)\neq f_i(w)$. Let $F\colon Z\to\prod_iY_i$, $F(z)=(f_i(z))_{i\in I}$.

1. $F$ is injective, and $d_Z(z,w)=d(F(z),F(w))$, with $d$ the product metric,
   is a metric on $Z$ for which $F$ is an isometric embedding.
1. If $Z$ is a topological space and every $f_i$ is continuous, then $F$ is
   continuous. If moreover $Z$ is compact, then $F$ is a homeomorphism of $Z$ onto
   $F(Z)$, the metric $d_Z$ is compatible with the topology of $Z$, and $Z$ is
   metrizable.
:::

:::{prf:proof}
(1) $F$ is injective because the $f_i$ separate points, so $d_Z$ is the metric $d$
carried over to $Z$ by $F$. (2) The coordinates of $F$ are the continuous maps
$f_i$, so $F$ is continuous for the product topology, which is the topology of $d$
({prf:ref}`prop-countable-product-metric`(2)). If $Z$ is compact, a
continuous injection of $Z$ into the metrizable, hence Hausdorff, space
$\prod_iY_i$ is a homeomorphism onto its image, and $d_Z$ corresponds to the metric of the
image.
:::

:::{prf:definition} Tree
:label: def-tree

Let $A$ be a set. A *tree* on $A$ is a set $T\subseteq A^{<\mathbb{N}}$ closed
under initial segments: if $t\in T$ and $s$ is an initial segment of $t$, then
$s\in T$; equivalently, $s\in T$ whenever $s^\frown a\in T$ for some $a\in A$. The
elements of $T$ are its *nodes*. An *infinite branch* of $T$ is an
$x\in A^{\mathbb{N}}$ with $x|n\in T$ for every $n$, and the *body* of $T$ is
the set $[T]$ of its infinite branches. The tree $T$ is *pruned* if every
$s\in T$ is a proper initial segment of some $t\in T$.
:::

:::{prf:proposition}
:label: prop-tree-closed-sets

Let $A$ be a set with the discrete topology.

1. For every tree $T$ on $A$, the body $[T]$ is closed in $A^{\mathbb{N}}$.
1. The map $T\mapsto[T]$ is a bijection from the pruned trees on $A$ onto the
   closed subsets of $A^{\mathbb{N}}$, whose inverse sends $F$ to its tree
   $T_F=\{x|n:x\in F,\ n\in\mathbb{N}\}$.
:::

:::{prf:proof}
(1) If $x\notin[T]$, some $x|n$ is not in $T$, and then no $y\in N_n(x)$ is in
$[T]$, as $y|n=x|n$. So the complement of $[T]$ is open
({prf:ref}`prop-cylinders`(4)).
(2) For a closed set $F$, $T_F$ is a tree, since an initial segment of $x|n$ is some
$x|m$, and it is pruned, since $x|n$ is a proper initial segment of $x|n+1$.
Clearly $F\subseteq[T_F]$. If $x\in[T_F]$, then for each $n$ there is $y_n\in F$
with $y_n|n=x|n$, that is $y_n\in N_n(x)$; as the cylinders $N_n(x)$ form a basis
of neighbourhoods of $x$ ({prf:ref}`prop-cylinders`(4)), $y_n\to x$, and
$x\in F$ as $F$ is closed. So $[T_F]=F$. For a pruned tree $T$, clearly
$T_{[T]}\subseteq T$. Conversely, if $s\in T$, then, as $T$ is pruned, we can
choose proper extensions $s=s_0,s_1,s_2,\dots$ in $T$, each an initial segment of
the next; they are initial segments of a single $x\in A^{\mathbb{N}}$, every $x|n$
is an initial segment of some $s_k$ and so lies in $T$, and $s$ is an initial
segment of $x$. So $x\in[T]$ and $s\in T_{[T]}$. Hence $T_{[T]}=T$, and the two
maps are inverse to each other.
:::

:::{prf:definition} Subtree at a node, grafting
:label: def-tree-operations

Let $T$ be a tree on a set $A$ and $s\in A^{<\mathbb{N}}$. The
*subtree of $T$ at $s$* is $T_s=\{t\in A^{<\mathbb{N}}:s^\frown t\in T\}$. The tree $T$ *grafted at $s$*, written
$s^\frown T$, is the set of $u\in A^{<\mathbb{N}}$ such that the initial segment of
$u$ of length $\min(\operatorname{length}(u),\operatorname{length}(s))$ is an initial
segment of $s$ and the rest of $u$, after its first $\operatorname{length}(s)$
terms, lies in $T$. So $s^\frown T$ is empty if $T$ is empty, and otherwise it is
the set of initial segments of $s$ together with the sequences $s^\frown t$ with
$t\in T$.
:::

:::{prf:proposition}
:label: prop-tree-operations

Let $A$ be a set, $S$ and $T$ trees on $A$, and $s,t\in A^{<\mathbb{N}}$.

1. The intersection and the union of any family of trees on $A$ are trees, and
   $T$ is empty if and only if the empty sequence is not in $T$.
1. $T_s$ and $s^\frown T$ are trees. $T_\emptyset=T$, $(T_s)_t=T_{s^\frown t}$,
   $\emptyset^\frown T=T$, and $s^\frown(t^\frown T)=(s^\frown t)^\frown T$; and if $S\subseteq T$, then $S_s\subseteq T_s$ and
   $s^\frown S\subseteq s^\frown T$.
1. $(s^\frown T)_s=T$ and $s^\frown(T_s)\subseteq T$. Hence
   $s^\frown S\subseteq T$ if and only if $S\subseteq T_s$.
:::

:::{prf:proof}
(1) Closure under initial segments passes to intersections and unions. A nonempty
tree contains the empty sequence, an initial segment of each of its nodes.
(2) If $u^\frown a\in T_s$, then $(s^\frown u)^\frown a\in T$, so
$s^\frown u\in T$ and $u\in T_s$. The set $s^\frown T$ is empty or, by its
description in {prf:ref}`def-tree-operations`, closed under initial
segments, since an initial segment of $s^\frown t$ is an initial segment of $s$ or
$s^\frown t'$ with $t'$ an initial segment of $t$. The identities follow from the
associativity of concatenation: $u\in(T_s)_t$ if and only if
$s^\frown(t^\frown u)\in T$; and $s^\frown(t^\frown T)$ and
$(s^\frown t)^\frown T$ both consist, for $T$ nonempty, of the initial segments of
$s^\frown t$ and the sequences $s^\frown t^\frown u$ with $u\in T$. Monotonicity is
clear.
(3) $u\in(s^\frown T)_s$ if and only if $s^\frown u\in s^\frown T$, that is $u\in T$.
If $T_s$ is empty, so is $s^\frown(T_s)$. Otherwise $s\in T$, so the initial
segments of $s$ are in $T$, and $s^\frown u\in T$ for $u\in T_s$; so
$s^\frown(T_s)\subseteq T$. Finally, if $s^\frown S\subseteq T$, then
$S=(s^\frown S)_s\subseteq T_s$ by (2); and if $S\subseteq T_s$, then
$s^\frown S\subseteq s^\frown(T_s)\subseteq T$.
:::

% history

Cantor gave the set of the numbers in the unit interval whose ternary expansion needs only the
digits $0$ and $2$ as an example of a perfect set that is dense in no interval, in the fifth
part of the study of linear sets of points {cite:p}`Cantor1883`; the history of this set and of
its characterisation is in [](#sec-perfect-sets). The space of the sequences of natural numbers
was introduced by Baire in the second part of a paper on the representation of discontinuous
functions, published in 1909 {cite:p}`Baire1909`. Baire observed that sets of points are often
described most simply by sequences of whole numbers, as with decimal expansions and continued
fractions, and developed a theory of such sequences for its own sake. A sequence of them
converges when, for every $n$, its members agree with the limit in the first $n$ terms from some
index on, and with this notion the theorems on closed and perfect sets and on the classes of
functions carry over from the line. Baire also showed that the space is homeomorphic to the
space of irrational numbers (Exercise 4.3.G of {cite}`Engelking1989`). In 1910 Fréchet called
the result Baire's space of dimension zero, and compared its dimension with those of other sets
{cite:p}`Frechet1910`.

Products of two abstract spaces were first considered by Fréchet, in the same paper of 1910;
those of a sequence of metric spaces were in common use in the nineteen twenties (notes to
Section 2.3 of {cite}`Engelking1989`).

That a closed subset of a sequence space is a retract ({prf:ref}`thm-retraction`) is attributed
by Engelking to Sierpiński, for zero-dimensional separable metric spaces, as contained
implicitly in a paper of 1928 on the projections of sets ({cite}`Sierpinski1928`; Problem 1.3.C
of {cite}`Engelking1978`). The proof given here, by means of the tree of the closed set, is that
of Kechris's book, which the text follows also for the metrics and the trees (Sections 1.B, 2,
and 4 of {cite}`Kechris1995`).

% formalisation-note

The statements of this entry are formalised in Mathlib, in the files
`Mathlib/Topology/MetricSpace/PiNat.lean` (by Sébastien Gouëzel) and
`Mathlib/SetTheory/Descriptive/Tree.lean` (by Sven Manthe), except that
Mathlib defines neither the body of a tree nor pruned trees, and does not state
{prf:ref}`prop-tree-closed-sets`.
