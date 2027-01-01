(sec-analytic)=
# Analytic and coanalytic sets

A set in a Polish space is analytic if it is the image of a Polish space under a continuous map. The analytic sets include the Borel sets,
but not every analytic set is Borel, and they are the next step of complexity after the Borel sets.

For example, consider the trees of finite sequences of natural numbers. They are the points of a compact metrizable space, whose topology is
given by the questions whether a certain finite sequence belongs to the tree. The set of the trees that have an infinite branch is analytic,
because a tree belongs to it if there is an infinite sequence all of whose initial segments belong to the tree. This set is not Borel: it
cannot be obtained from the sets of the trees that contain a given finite sequence by complements and countable unions, no matter how often
these operations are repeated. Moreover, every analytic set in a standard Borel space is the preimage of this set under a Borel map.

This page contains, as its main results, the theorem that every uncountable Polish space has analytic subsets that are not Borel
({prf:ref}`thm-analytic-not-borel`); the separation of disjoint analytic sets by Borel sets ({prf:ref}`thm-lusin-separation`); Souslin's
theorem that the Borel sets are the analytic sets with analytic complements ({prf:ref}`thm-souslin`), which is the main tool for showing
that a set is Borel; the perfect set theorem ({prf:ref}`thm-perfect-set-analytic`); and the theorem that the set of the trees with an
infinite branch is a complete analytic set ({prf:ref}`thm-trees-with-a-branch-are-complete-analytic`).

It also contains the definition of the analytic and coanalytic sets ({prf:ref}`def-analytic`), their description as projections
({prf:ref}`prop-analytic-projections`) and their closure properties ({prf:ref}`prop-analytic-closure`); the theorem that a map between
standard Borel spaces is Borel if its graph is analytic ({prf:ref}`thm-borel-graph`); the theorem that a Borel map from a standard Borel
space onto a countably separated space determines the measurable sets of that space ({prf:ref}`thm-borel-surjection`); the space of the
trees on a countable set ({prf:ref}`def-space-of-trees` and {prf:ref}`prop-properties-of-the-space-of-trees`); the completeness of the set
of the trees with an infinite branch in the space of the trees of unbounded height ({prf:ref}`cor-trees-of-unbounded-height-with-a-branch`);
and the equivalence of completeness for continuous maps and completeness for Borel maps
({prf:ref}`thm-borel-maps-and-complete-analytic-sets`), with its use to show that a set is complete analytic
({prf:ref}`cor-sets-to-which-ill-founded-trees-reduce`).

(sec-analytic-first-properties)=
## Definition and first properties

An analytic set can be given in several ways: as the image of a Polish space, as a projection of a Borel set, and as a projection of a
closed set. The last description allows arguments with finite sequences.

:::{prf:definition} Analytic and coanalytic sets
:label: def-analytic

Let $X$ be a Polish space. A set $A\subseteq X$ is *analytic* if there are
a Polish space $Y$ and a continuous map $f\colon Y\to X$ with $f(Y)=A$. The class of analytic subsets of $X$ is
denoted by $\boldsymbol{\Sigma}^1_1(X)$. A set is *coanalytic* if its
complement is analytic; these sets form the class
$\boldsymbol{\Pi}^1_1(X)$, and
$\boldsymbol{\Delta}^1_1(X)=\boldsymbol{\Sigma}^1_1(X)\cap\boldsymbol{\Pi}^1_1(X)$.
In a standard Borel space $X$, the analytic sets are the images of standard
Borel spaces under Borel maps into $X$.
:::

:::{prf:proposition}
:label: prop-analytic-projections

Let $X$ be a Polish space and $A\subseteq X$. The following are equivalent.

1. $A$ is analytic.
1. There are a Polish space $Y$ and a Borel set $B\subseteq X\times Y$ with
   $A=\mathrm{proj}_X(B)$.
1. There is a closed set $F\subseteq X\times\mathcal{N}$ with
   $A=\mathrm{proj}_X(F)$.
:::

:::{prf:proposition}
:label: prop-analytic-closure

Let $X,Y$ be Polish spaces. Countable unions and countable intersections of
analytic subsets of $X$ are analytic. If $f\colon X\to Y$ is Borel and
$A\subseteq X$, $B\subseteq Y$ are analytic, then $f(A)$ and $f^{-1}(B)$ are
analytic. Every Borel set is analytic.
:::

:::{prf:theorem} Analytic sets that are not Borel
:label: thm-analytic-not-borel

Let $X$ be an uncountable Polish space. Then there is an analytic subset of
$X$ that is not Borel, that is, $\mathbf{B}(X)\subsetneq\boldsymbol{\Sigma}^1_1(X)$.
:::

(sec-analytic-separation)=
## Separation, Borel maps, and perfect subsets

Two disjoint analytic sets can be separated by a Borel set. This has consequences for the Borel sets themselves and for the Borel maps
between standard Borel spaces.

:::{prf:theorem} Lusin separation theorem
:label: thm-lusin-separation

Let $X$ be a standard Borel space and $A,B\subseteq X$ disjoint analytic sets.
Then there is a Borel set $C\subseteq X$ separating $A$ from $B$, that is,
$A\subseteq C$ and $C\cap B=\emptyset$.
:::

:::{prf:theorem} Souslin's theorem
:label: thm-souslin

Let $X$ be a standard Borel space. Then
$\mathbf{B}(X)=\boldsymbol{\Delta}^1_1(X)$: a subset of $X$ is Borel if and
only if it is both analytic and coanalytic.
:::

:::{prf:proof}
Borel sets are analytic by {prf:ref}`prop-analytic-closure`, and so are
their complements. Conversely, if $A$ and $X\setminus A$ are analytic,
{prf:ref}`thm-lusin-separation` gives a Borel set $C$ with
$A\subseteq C$ and $C\cap(X\setminus A)=\emptyset$, so $A=C$.
:::

:::{prf:theorem}
:label: thm-borel-graph

Let $X,Y$ be standard Borel spaces and $f\colon X\to Y$. The following are
equivalent: $f$ is Borel; the graph of $f$ is Borel; the graph of $f$ is
analytic. In particular, every Borel bijection between standard Borel spaces
is a Borel isomorphism.
:::

:::{prf:proof}
It suffices to show that $f$ is Borel when its graph $G$ is analytic, since a
Borel map has a Borel graph. If $A\subseteq Y$ is Borel, then
$f^{-1}(A)=\mathrm{proj}_X(G\cap(X\times A))$ and
$X\setminus f^{-1}(A)=\mathrm{proj}_X(G\cap(X\times(Y\setminus A)))$ are both
analytic, so $f^{-1}(A)$ is Borel by {prf:ref}`thm-souslin`.
:::

:::{prf:theorem} Borel maps onto countably separated spaces
:label: thm-borel-surjection

Let $X$ be a standard Borel space, let $(Z,\mathcal{T})$ be a measurable space, and let
$f\colon X\to Z$ be a measurable map such that $f(X)$, with the $\sigma$-algebra
$\mathcal{T}|f(X)=\{T\cap f(X):T\in\mathcal{T}\}$, is countably separated.

1. For $S\subseteq Z$, the set $f^{-1}(S)$ is Borel if and only if
   $S\cap f(X)\in\mathcal{T}|f(X)$. If $f(X)\in\mathcal{T}$, this holds if and only if
   $S\cap f(X)\in\mathcal{T}$. So if $f$ is surjective, $f^{-1}(S)$ is Borel if and only if
   $S\in\mathcal{T}$.
1. Let $W$ be a measurable space and $g\colon Z\to W$ a map. Then $g\circ f$ is measurable if
   and only if the restriction of $g$ to $f(X)$ is measurable. So if $f$ is surjective,
   $g\circ f$ is measurable if and only if $g$ is measurable.

If $\mathcal{T}|f(X)$ is countably generated, (1) follows from Blackwell's theorem: a Borel set that is a union of atoms of a countably
generated $\sigma$-algebra $\mathcal{A}$ of Borel sets belongs to $\mathcal{A}$.
:::

:::{prf:proof}
(1) As
$f^{-1}(S)=f^{-1}(S\cap f(X))$, we may replace $Z$ by $f(X)$ and assume that $f$ is surjective
and $Z$ is countably separated. If $S\in\mathcal{T}$, then $f^{-1}(S)$ is Borel, as $f$ is
measurable. Conversely, let $f^{-1}(S)$ be Borel. By
{prf:ref}`prop-countably-generated` there is a measurable injection
$h\colon Z\to2^{\mathbb{N}}$. The map $h\circ f$ is Borel, so the sets
$h(S)=(h\circ f)(f^{-1}(S))$ and $h(Z\setminus S)=(h\circ f)(X\setminus f^{-1}(S))$ are analytic
({prf:ref}`def-analytic` and {prf:ref}`prop-analytic-closure`). They are disjoint,
as $h$ is injective. {prf:ref}`thm-lusin-separation` gives a Borel set
$C\subseteq2^{\mathbb{N}}$ with $h(S)\subseteq C$ and $C\cap h(Z\setminus S)=\emptyset$. So
$S=h^{-1}(C)\in\mathcal{T}$. If $f(X)\in\mathcal{T}$, then $\mathcal{T}|f(X)$ consists of the sets
in $\mathcal{T}$ that are contained in $f(X)$. (2) Apply (1) to the sets $S=g^{-1}(B)$ for the
measurable sets $B\subseteq W$.
:::

:::{prf:theorem} Perfect set theorem for analytic sets
:label: thm-perfect-set-analytic

Let $X$ be a Polish space and $A\subseteq X$ an analytic set. Either $A$ is
countable or $A$ contains a homeomorphic copy of $2^{\mathbb{N}}$.
:::

(sec-trees-with-a-branch)=
## Trees with an infinite branch

The question whether a tree on a countable set ({prf:ref}`def-tree`) has an infinite branch is the typical example of an analytic question.
The set of all trees is a compact space, and every analytic set of a zero-dimensional Polish space is the preimage of the set of the trees
on $\mathbb{N}$ with an infinite branch under a continuous map. In a sequence $s=(s_0,\dots,s_{n-1})\in A^{<\mathbb{N}}$ the number $n$ is
the length of $s$, and for $x\in A^{\mathbb{N}}$ or for a finite sequence $x$ of length at least $n$ the sequence of the first $n$ terms of
$x$ is $x|n$.

:::{prf:definition} Space of trees
:label: def-space-of-trees

Let $A$ be a countable set. A tree $T$ on $A$ is regarded as a point of the product $2^{A^{<\mathbb{N}}}$ of copies of the discrete space
$\{0,1\}$, by means of its characteristic function on $A^{<\mathbb{N}}$. The *space of trees* on $A$ is the set $\mathrm{Tr}(A)$ of all
trees on $A$ with the topology of a subspace of $2^{A^{<\mathbb{N}}}$. We write $\mathrm{Tr}=\mathrm{Tr}(\mathbb{N})$.

1. A tree is *ill-founded* if it has an infinite branch. Otherwise it is *well-founded*. The set of the ill-founded trees on $\mathbb{N}$ is
   denoted by $\mathrm{IF}\subseteq\mathrm{Tr}$.
1. A tree $T$ on $A$ has *unbounded height* if for every $n\in\mathbb{N}$ it contains a sequence of length $n$. The subspace of
   $\mathrm{Tr}$ that consists of the trees on $\mathbb{N}$ of unbounded height is denoted by $\mathrm{Tr}_\infty$.
:::

So the sets $\{T'\in\mathrm{Tr}(A):T'\cap F=T\cap F\}$, where $F\subseteq A^{<\mathbb{N}}$ is finite, form a base of the neighbourhoods of a
tree $T$ on $A$. The empty set is a tree, and it is the only tree that does not contain the empty sequence.

:::{prf:proposition} Properties of the space of trees
:label: prop-properties-of-the-space-of-trees

Let $A$ be a countable set.

1. The set $\mathrm{Tr}(A)$ is closed in $2^{A^{<\mathbb{N}}}$, and $\mathrm{Tr}(A)$ is a compact, zero-dimensional Polish space.
1. Let $X$ be a set, and let $f\colon X\to\mathrm{Tr}(A)$ be a map. If $X$ is a topological space, then $f$ is continuous if and only if the
   set $\{x\in X:s\in f(x)\}$ is clopen for every $s\in A^{<\mathbb{N}}$. If $X$ is a measurable space, then $f$ is measurable for the Borel
   sets of $\mathrm{Tr}(A)$ if and only if all these sets are measurable. The same is true for maps into a subspace of $\mathrm{Tr}(A)$.
1. The set $\mathrm{Tr}_\infty$ is a $G_\delta$ subset of $\mathrm{Tr}$, and it is a zero-dimensional Polish space. Moreover
   $\mathrm{IF}\subseteq\mathrm{Tr}_\infty$, and $\mathrm{IF}$ is dense in the set of all nonempty trees on $\mathbb{N}$. The empty tree is
   an isolated point of $\mathrm{Tr}$.
1. If $A$ is finite, then a tree on $A$ is ill-founded if and only if it has unbounded height, and the ill-founded trees form a closed
   subset of $\mathrm{Tr}(A)$.
:::

:::{prf:proof}
For $s\in A^{<\mathbb{N}}$ let $V_s=\{T\in\mathrm{Tr}(A):s\in T\}$. This is a clopen subset of $\mathrm{Tr}(A)$, because it is given by one
coordinate.

(1) A set $T\subseteq A^{<\mathbb{N}}$ is a tree if and only if for all $s\in A^{<\mathbb{N}}$ and $a\in A$ with $s^\frown a\in T$ we have
$s\in T$ ({prf:ref}`def-tree`). For given $s$ and $a$ this condition concerns two coordinates, and so it defines a clopen subset of the
product. The set $\mathrm{Tr}(A)$ is the intersection of these sets, and hence it is closed. The product $2^{A^{<\mathbb{N}}}$ is compact
({prf:ref}`thm-tychonoff`) and zero-dimensional ({prf:ref}`prop-zero-dimensional-spaces`). It is Polish, because the set $A^{<\mathbb{N}}$
is countable ({prf:ref}`prop-polish-operations`(3) and {prf:ref}`ex-polish-spaces`(1); for $A=\emptyset$ the product is a finite discrete
space). The closed subspace $\mathrm{Tr}(A)$ is compact ({prf:ref}`prop-compact-sets`), zero-dimensional
({prf:ref}`prop-zero-dimensional-spaces`(3)), and Polish ({prf:ref}`prop-polish-operations`(2)).

(2) The given sets are the preimages $f^{-1}(V_s)$, which are clopen if $f$ is continuous, and measurable if $f$ is measurable. By
{prf:ref}`prop-product-topology`(2) every open subset of $\mathrm{Tr}(A)$ is a union of finite intersections of sets $V_s$ and
$\mathrm{Tr}(A)\setminus V_s$. If all the sets $f^{-1}(V_s)$ are clopen, the preimages of these finite intersections are open, and $f$ is
continuous. There are only countably many finite intersections of this kind. So if all the sets $f^{-1}(V_s)$ are measurable, then the
preimage of every open set is measurable, and so $f$ is measurable for the Borel sets. For a subspace $Y$ of $\mathrm{Tr}(A)$ use the sets
$V_s\cap Y$.

(3) A tree $T$ on $\mathbb{N}$ belongs to $\mathrm{Tr}_\infty$ if and only if for every $n\in\mathbb{N}$ it belongs to the open set
$\bigcup_{s\in\mathbb{N}^n}V_s$. So $\mathrm{Tr}_\infty$ is a $G_\delta$ set, and it is Polish by {prf:ref}`thm-gdelta-polish` and
zero-dimensional as a subspace of $\mathrm{Tr}$. If $x$ is an infinite branch of $T$, then $x|n\in T$ for every $n$, and so
$\mathrm{IF}\subseteq\mathrm{Tr}_\infty$.

Let $T$ be a nonempty tree on $\mathbb{N}$, and let $F\subseteq\mathbb{N}^{<\mathbb{N}}$ be finite. Choose $m\in\mathbb{N}$ that is not a
term of any sequence in $F$, and let $x=(m,m,m,\dots)$. The union $T'$ of $T$ and $\{x|n:n\in\mathbb{N}\}$ is a tree with the infinite
branch $x$. The only element of $F$ that can have the form $x|n$ is the empty sequence, and this belongs to $T$. So $T'\cap F=T\cap F$.
Hence every neighbourhood of $T$ contains an ill-founded tree. If $s$ is the empty sequence, then $\mathrm{Tr}\setminus V_s$ is open, and
the empty tree is its only element.

(4) Let $A$ be finite, and let $T$ be a tree on $A$. For every $n$ there are only finitely many sequences of length at most $n$. So if $T$
is infinite, it contains sequences of arbitrary length, and with them their initial segments. Hence $T$ is infinite if and only if it has
unbounded height, and by {prf:ref}`prop-koenig-trees` this is the case if and only if $T$ is ill-founded. For every $n$ the set
$\bigcup_{s\in A^n}V_s$ is a finite union of clopen sets, and so it is clopen. The intersection of these sets is closed.
:::

For the infinite set $\mathbb{N}$ the situation is different from (4). A tree on $\mathbb{N}$ of unbounded height can be well-founded, for
example the tree of all sequences $(n,0,\dots,0)$ of length at most $n+1$, together with the empty sequence. The next theorem says that the
set of the ill-founded trees on $\mathbb{N}$ is as complicated as an analytic set can be. A subset of a Polish space is
$\boldsymbol{\Sigma}^1_1$-complete, or *complete analytic*, if it is analytic and every analytic subset of every zero-dimensional Polish
space is its preimage under a continuous map ({prf:ref}`def-complete-set`).

:::{prf:theorem} Completeness of the set of ill-founded trees
:label: thm-trees-with-a-branch-are-complete-analytic

1. The set $\mathrm{IF}$ of the ill-founded trees on $\mathbb{N}$ is a $\boldsymbol{\Sigma}^1_1$-complete subset of the Polish space
   $\mathrm{Tr}$.
1. Let $X$ be a standard Borel space, and let $B\subseteq X$ be analytic. Then there is a Borel map $f\colon X\to\mathrm{Tr}$ with
   $f^{-1}(\mathrm{IF})=B$.
1. The set $\mathrm{IF}$ is not Borel.
:::

:::{prf:proof}
(1) Let $P$ be the set of the pairs $(T,y)\in\mathrm{Tr}\times\mathcal{N}$ with $y|n\in T$ for every $n\in\mathbb{N}$. For every $n$ the set
of the pairs $(T,y)$ with $y|n\notin T$ is the union of the open sets $\{T:s\notin T\}\times\{y:y|n=s\}$ with $s\in\mathbb{N}^n$. So $P$ is
closed. Its projection to $\mathrm{Tr}$ is $\mathrm{IF}$, and $\mathrm{IF}$ is analytic by {prf:ref}`prop-analytic-projections`.

Let $X$ be a zero-dimensional Polish space, and let $B\subseteq X$ be analytic. By {prf:ref}`thm-zero-dimensional` we may assume that $X$ is
a closed subspace of $\mathcal{N}$. By {prf:ref}`prop-analytic-projections` there is a closed set $F\subseteq X\times\mathcal{N}$ whose
projection to $X$ is $B$. This set is also closed in $\mathcal{N}\times\mathcal{N}$. For $x\in X$ let $f(x)$ be the set of the sequences
$s\in\mathbb{N}^{<\mathbb{N}}$ with the following property: if $n$ is the length of $s$, there is $(x',y)\in F$ with $x'|n=x|n$ and $y|n=s$.
If $s\in f(x)$ and $m\leq n$, then the same pair $(x',y)$ shows that $s|m\in f(x)$. So $f(x)$ is a tree on $\mathbb{N}$. Whether a sequence
$s$ of length $n$ belongs to $f(x)$ depends only on $x|n$. So $\{x\in X:s\in f(x)\}$ is a union of sets of the form $\{x\in X:x|n=t\}$ with
$t\in\mathbb{N}^n$, and so is its complement. Both are open, and $f$ is continuous by {prf:ref}`prop-properties-of-the-space-of-trees`(2).

A sequence $y\in\mathcal{N}$ is an infinite branch of $f(x)$ if and only if for every $n$ there is $(x',y')\in F$ with $x'|n=x|n$ and
$y'|n=y|n$, that is, if and only if $(x,y)$ is in the closure of $F$ in $\mathcal{N}\times\mathcal{N}$ ({prf:ref}`prop-cylinders`(4)). Since
$F$ is closed, this means that $(x,y)\in F$. So $f(x)$ is ill-founded if and only if there is $y$ with $(x,y)\in F$, that is, if and only if
$x\in B$.

(2) By {prf:ref}`thm-isomorphism-theorem` there is a Borel isomorphism $\varphi$ of $X$ onto a space $Z$ that is countable and discrete or
equal to $2^{\mathbb{N}}$. In both cases $Z$ is a zero-dimensional Polish space ({prf:ref}`ex-polish-spaces` and
{prf:ref}`prop-zero-dimensional-spaces`). The set $B$ is the image of a standard Borel space under a Borel map, and hence so is
$\varphi(B)$. So $\varphi(B)$ is analytic ({prf:ref}`def-analytic`). By (1) there is a continuous map $g\colon Z\to\mathrm{Tr}$ with
$g^{-1}(\mathrm{IF})=\varphi(B)$. The map $f=g\circ\varphi$ is Borel, and $f^{-1}(\mathrm{IF})=\varphi^{-1}(\varphi(B))=B$.

(3) By {prf:ref}`thm-analytic-not-borel` the Baire space $\mathcal{N}$ has an analytic subset $B$ that is not Borel. By (2) it is a preimage
of $\mathrm{IF}$ under a Borel map. So $\mathrm{IF}$ is not Borel.
:::

So the set of the well-founded trees on $\mathbb{N}$ is coanalytic and not Borel (for the last claim compare
{prf:ref}`lem-wang-ill-founded`). Some constructions take the sequences of length $1$, $2$, and so on of a tree one after the other, and
need at least one sequence of every length. For them the space $\mathrm{Tr}_\infty$ of the trees of unbounded height takes the place of
$\mathrm{Tr}$.

:::{prf:corollary} Trees of unbounded height
:label: cor-trees-of-unbounded-height-with-a-branch

There is a continuous map $\Phi\colon\mathrm{Tr}\to\mathrm{Tr}_\infty$ such that a tree $T$ on $\mathbb{N}$ is ill-founded if and only if
$\Phi(T)$ is ill-founded. The set $\mathrm{IF}$ is a $\boldsymbol{\Sigma}^1_1$-complete subset of the Polish space $\mathrm{Tr}_\infty$, and
it is not a Borel subset of $\mathrm{Tr}_\infty$.
:::

:::{prf:proof}
For $k\in\mathbb{N}$ let $0^k$ be the sequence of length $k$ whose terms are all $0$. For a tree $T$ on $\mathbb{N}$ let $\Phi(T)$ be the
set that consists of the empty sequence, of the sequences $(0)^\frown t$ with $t\in T$, and of the sequences $(n)^\frown0^k$ with $n\geq1$
and $0\leq k\leq n$. This is a tree. For every $n\geq1$ it contains the sequence $(n)^\frown0^{n-1}$, which has length $n$, and so it has
unbounded height. For a given sequence $s$ the condition $s\in\Phi(T)$ holds for all $T$, or for no $T$, or it is equivalent to $t\in T$ for
a sequence $t$ with $s=(0)^\frown t$. So $\Phi$ is continuous by {prf:ref}`prop-properties-of-the-space-of-trees`(2).

A sequence in $\Phi(T)$ with the first term $n\geq1$ has at most the length $n+1$. So the first term of an infinite branch of $\Phi(T)$ is
$0$, and the infinite branches of $\Phi(T)$ are the sequences $(0)^\frown x$ for the infinite branches $x$ of $T$. Hence $T$ is ill-founded
if and only if $\Phi(T)$ is.

The set $\mathrm{IF}$ is analytic in $\mathrm{Tr}_\infty$, because it is the preimage of an analytic set under the inclusion
$\mathrm{Tr}_\infty\to\mathrm{Tr}$ ({prf:ref}`prop-analytic-closure`). We have shown that the $\boldsymbol{\Sigma}^1_1$-hard set
$\mathrm{IF}\subseteq\mathrm{Tr}$ is the preimage of $\mathrm{IF}\subseteq\mathrm{Tr}_\infty$ under the continuous map $\Phi$. So the latter
is $\boldsymbol{\Sigma}^1_1$-hard ({prf:ref}`def-complete-set`). If it were Borel, its preimage under $\Phi$ would be Borel, against
{prf:ref}`thm-trees-with-a-branch-are-complete-analytic`(3).
:::

In the definition of a complete set the maps are continuous. For the analytic sets one can take Borel maps instead, and one obtains the same
complete sets. The theorem that says so is stated here without proof. Its proof uses methods of effective descriptive set theory.

:::{prf:theorem} Borel maps and complete analytic sets
:label: thm-borel-maps-and-complete-analytic-sets

Let $Y$ be a Polish space, and let $C\subseteq Y$. Suppose that for every zero-dimensional Polish space $X$ and every analytic set
$B\subseteq X$ there is a Borel map $f\colon X\to Y$ with $f^{-1}(C)=B$. Then $C$ is $\boldsymbol{\Sigma}^1_1$-hard. If $C$ is also
analytic, then it is $\boldsymbol{\Sigma}^1_1$-complete.
:::

:::{prf:corollary} Sets to which the ill-founded trees are reduced
:label: cor-sets-to-which-ill-founded-trees-reduce

Let $Y$ be a Polish space, let $C\subseteq Y$, let $S$ be one of the spaces $\mathrm{Tr}$ and $\mathrm{Tr}_\infty$, and let $f\colon S\to Y$
be a Borel map such that a tree $T\in S$ is ill-founded if and only if $f(T)\in C$. Then $C$ is $\boldsymbol{\Sigma}^1_1$-hard and not
Borel. If $C$ is analytic, then it is $\boldsymbol{\Sigma}^1_1$-complete.
:::

:::{prf:proof}
We have $f^{-1}(C)=\mathrm{IF}$. This set is not Borel in $S$, and so $C$ is not Borel. Let $B$ be an analytic subset of a zero-dimensional
Polish space $X$. By {prf:ref}`thm-trees-with-a-branch-are-complete-analytic` or by {prf:ref}`cor-trees-of-unbounded-height-with-a-branch`
there is a continuous map $g\colon X\to S$ with $g^{-1}(\mathrm{IF})=B$. The map $f\circ g$ is Borel, and $(f\circ g)^{-1}(C)=B$. So $C$ is
$\boldsymbol{\Sigma}^1_1$-hard by {prf:ref}`thm-borel-maps-and-complete-analytic-sets`. The last claim is the definition of a complete set.
:::

If $f$ is continuous, the map $f\circ g$ in the proof is continuous too, and {prf:ref}`thm-borel-maps-and-complete-analytic-sets` is not
needed. The part of the corollary that says that $C$ is not Borel does not need it in any case, and it is also true for a standard Borel
space $Y$.

% history

Analytic sets were found through a mistake. In the memoir of 1905 on the functions that can be
represented analytically, Lebesgue asserted that the projection of a Borel set of the plane is a
Borel set of the line {cite:p}`Lebesgue1905`. Souslin, then a student of Lusin in Moscow, saw
that the proof was wrong. Souslin's note of 1917 introduces the sets obtained from closed
intervals by the operation now called the Souslin operation, shows that they include the
projections of the Borel sets, and announces that some of them are not Borel
({prf:ref}`thm-analytic-not-borel`) and that a set is Borel exactly when it and its complement
are both of this kind ({prf:ref}`thm-souslin`) {cite:p}`Souslin1917`. It was the only
publication of Souslin, who died of typhus in 1919, at the age of 25 (Section 2.5 of
{cite}`Kanamori2012Cantor`).

Lusin added in a companion note that these sets are Lebesgue measurable, and credited to Souslin the
theorem that an uncountable one contains a perfect set ({prf:ref}`thm-perfect-set-analytic`)
{cite:p}`Lusin1917`. According to Moschovakis, the first published proof of {prf:ref}`thm-souslin`
is in a joint paper of Lusin and Sierpiński of 1918 {cite:p}`LusinSierpinski1918`; see p. 114 of
{cite}`Moschovakis1980`. Another followed in 1923, in a paper that describes an analytic set of
numbers and proves that it is not Borel (pp. 58–68 of {cite}`LusinSierpinski1923`); the proof
already separates two disjoint analytic sets (pp. 58–60 of {cite}`LusinSierpinski1923`). Lusin's memoir
of 1927 states this as a theorem, in the general form of {prf:ref}`thm-lusin-separation`, and
shows that Lebesgue's assertions on implicitly defined functions were true although their proof was
not {cite:p}`Lusin1927`. These works treat sets of points of Euclidean spaces; Kuratowski's
textbook of 1933
has the theorems for all complete separable metric spaces (§§34 and 35, pp. 234–254 of
{cite}`Kuratowski1933`). The use of separation to prove that a function with a Borel graph is Borel,
as in {prf:ref}`thm-borel-graph`, belongs to the same circle of ideas; see the historical remarks of
Moschovakis (Section 2I of {cite}`Moschovakis1980`). Blackwell studied countably generated
$\sigma$-algebras of Borel sets in 1956 {cite:p}`Blackwell1956`. The theorem on unions of atoms
mentioned in {prf:ref}`thm-borel-surjection` is called Blackwell's theorem by Cohn, whose proof the
text adapts (Theorem 8.6.7 of {cite}`Cohn2013`), and the Blackwell–Mackey theorem by Srivastava
(Theorem 4.5.7 of {cite}`Srivastava1998`).

The sets were first called sets (A) or Souslin sets. The name analytic set was traced by Lusin
to Lebesgue's memoir, where an example of a non-Borel set turned out to be analytic (Section 2.5
of {cite}`Kanamori2012Cantor`). Continuous images and closed projections as definitions, as in
{prf:ref}`def-analytic` and {prf:ref}`prop-analytic-projections`, are equivalent to the
operation of Souslin. The text follows Section 14 of the book of Kechris {cite:p}`Kechris1995`;
in the notation of logic used there, the analytic sets are the class $\boldsymbol{\Sigma}^1_1$.


That book calls the set of the ill-founded trees perhaps the archetypical complete analytic set, and it credits to Lusin another example,
the set of the sequences of positive integers that have a subsequence in which every member divides the next one (Theorem 27.1 and Exercise
27.2, p. 209 of {cite}`Kechris1995`). For complete analytic sets the literature uses both continuous and Borel maps. Kechris proved in 1997
that a coanalytic set that is complete for Borel maps is complete for continuous maps, after Dougherty had drawn attention to this question,
and the case of the analytic sets follows by complements (pp. 1811 and 1813 of {cite}`Kechris1997`). The space of the trees of unbounded
height is used by Foreman, Rudolph, and Weiss. They call the completeness of the set of the ill-founded trees in this space a classical
result, and derive from it that the set of the pairs of conjugate ergodic transformations is a complete analytic set (Theorem 4, p. 1538,
and Corollary 8, p. 1539 of {cite}`ForemanRudolphWeiss2011`). The proof of {prf:ref}`thm-trees-with-a-branch-are-complete-analytic` follows
Kechris. The map in the proof of {prf:ref}`cor-trees-of-unbounded-height-with-a-branch`, which attaches finite chains of all lengths to a
tree, is also used in a preprint of Lupini, which has not been refereed (Section 2 of {cite}`LupiniFiveTorus2026`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the file
`Mathlib/MeasureTheory/Constructions/Polish/Basic.lean` (by Sébastien Gouëzel and Felix Weilacher) has the analytic sets, the separation
theorem, and Souslin's theorem. In Tau Ceti (by the Tau Ceti contributors) the files `TauCeti/MeasureTheory/Constructions/Polish/Graph.lean`
and `TauCeti/SetTheory/Descriptive/PerfectSet.lean` treat the maps with a Borel or an analytic graph and the perfect subsets of analytic
sets. The files `Tree.lean` and `WellFoundedTree.lean` in the directory `TauCeti/SetTheory/Descriptive` have the well-founded trees, the
infinite branches of a tree, a bound for the ranks of the well-founded trees of a family that is indexed by an analytic set, and the
representation of an analytic subset of the Cantor space by a tree. These files contain neither the topology of the space of trees nor the
notion of a complete analytic set. So the results of [](#sec-trees-with-a-branch) on the space of trees and on completeness have no
formalisation there.
