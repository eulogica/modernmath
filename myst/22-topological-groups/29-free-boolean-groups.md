(sec-free-boolean-groups)=
# Free Boolean topological groups

A Boolean group is a group in which every element is its own inverse. The free Boolean topological group of a
space consists of the finite subsets of the space, with the symmetric difference as operation and with the finest
group topology for which the points of the space, as one-element sets, depend continuously on their position. For
example, over the interval $[0,1]$ the set $\{x,y\}$ tends to the empty set, which is the identity of the group, when
$x$ and $y$ approach each other.

This page contains the following statements.

- {prf:ref}`def-boolean-group`: Boolean topological groups.
- {prf:ref}`def-free-boolean-group`: the free Boolean topological group $B(X)$ of a Tychonoff space $X$.
- {prf:ref}`thm-free-boolean-universal`: its universal property, the Hausdorff property, and the embedding of
  $X$ as a closed subspace.
- {prf:ref}`prop-free-boolean-even`: the subgroup of the sets with an even number of points, which is the
  identity component if $X$ is connected.
- {prf:ref}`thm-free-boolean-k-omega`: $B(X)$ is a $k_\omega$-group if $X$ is a $k_\omega$-space, and in particular
  if $X$ is compact.
- {prf:ref}`thm-free-boolean-homotopies`: homotopies of maps between spaces extend to the free Boolean groups.
- {prf:ref}`cor-free-boolean-contractible`: if $X$ is contractible, so is the subgroup of the sets with an even
  number of points.
- {prf:ref}`ex-free-boolean-interval`: the group of the finite subsets of $[0,1]$ with an even number of points.

The last group is abelian and contractible, it is determined by a sequence of compact sets, and it is far from
being locally compact. It serves in [](#sec-torsion-fixed-points) as an example of an abelian group that has a fixed point in
every action on a compact space. The operation of a Boolean group is written as addition here. Topological groups are not assumed to be Hausdorff unless this is
stated. A Tychonoff space is a completely regular Hausdorff space, and $A\mathbin{\triangle}B$ is the symmetric difference
of $A$ and $B$.

## Definition and universal property

:::{prf:definition} Boolean topological group
:label: def-boolean-group

A group $G$ is *Boolean* if $g^2$ is the identity for every $g\in G$. A Boolean group is abelian, since
$gh=(gh)^{-1}=h^{-1}g^{-1}=hg$ for all $g,h\in G$. It is a vector space over the field $\mathbb{Z}/2$ with two elements.
A *Boolean topological group* is a topological group that is Boolean.
:::

:::{prf:definition} Free Boolean topological group
:label: def-free-boolean-group

Let $X$ be a Tychonoff space. The *free Boolean topological group* $B(X)$ of $X$ is the set of the finite subsets of $X$, with
the operation $(A,B)\mapsto A\mathbin{\triangle}B$ and with the final group topology of the map
$\iota\colon X\to B(X)$, $\iota(x)=\{x\}$, that is, the finest group topology for which $\iota$ is continuous
({prf:ref}`prop-final-group-topology`). Its identity is the empty set. Let $B_{\mathrm{even}}(X)$ be the subgroup of
the finite subsets of $X$ with an even number of elements.
:::

:::{prf:theorem} Universal property
:label: thm-free-boolean-universal

Let $X$ be a Tychonoff space, and let $\iota\colon X\to B(X)$, $\iota(x)=\{x\}$.

1. For every continuous map $f\colon X\to H$ to a Boolean topological group $H$ there is exactly one continuous
   homomorphism $\hat f\colon B(X)\to H$ with $\hat f\circ\iota=f$.
2. The topological group $B(X)$ is Hausdorff.
3. The map $\iota$ is an embedding, and its image is closed in $B(X)$.
:::

:::{prf:proof}
(i) The sets $\{x\}$ with $x\in X$ form a basis of the vector space $B(X)$ over $\mathbb{Z}/2$. So there is exactly one
homomorphism $\hat f$ with $\hat f(\{x\})=f(x)$ for every $x\in X$, namely $\hat f(F)=\sum_{x\in F}f(x)$. The sets
$\hat f^{-1}(U)$ with $U\subseteq H$ open form a group topology on $B(X)$, because $\hat f$ is a homomorphism. For this
topology $\iota$ is continuous, since $\iota^{-1}(\hat f^{-1}(U))=f^{-1}(U)$. So it is coarser than the topology of $B(X)$
({prf:ref}`prop-final-group-topology`), and $\hat f$ is continuous.

For (ii) and (iii) we use the following Boolean topological group $L$. Its elements are the Lebesgue measurable subsets of
$[0,1]$, where two sets are identified if their symmetric difference has measure $0$. The operation is the symmetric
difference, and the topology is given by the metric $d(A,B)=\lambda(A\mathbin{\triangle}B)$, where $\lambda$ is the Lebesgue
measure. Since $(A\mathbin{\triangle}C)\mathbin{\triangle}(B\mathbin{\triangle}C)=A\mathbin{\triangle}B$, the metric is
invariant, so $L$ is a topological group. If $f\colon X\to[0,1]$ is continuous, the map $x\mapsto[0,f(x)]$ from $X$ to $L$ is
continuous, because $d([0,s],[0,t])=|s-t|$. Let $\hat f\colon B(X)\to L$ be the continuous homomorphism that extends it
by (i).

(ii) Let $F=\{x_1,\dots,x_k\}$ be a nonempty finite subset of $X$ with $k$ elements. Since $X$ is a Tychonoff space, there
is a continuous function $f\colon X\to[0,1]$ with $f(x_1)=1$ and $f(x_i)=0$ for $i>1$. Then $\hat f(F)=[0,1]$ in $L$. So
$\{E\in B(X):d(\hat f(E),\emptyset)<1\}$ is a neighbourhood of the identity that does not contain $F$. The intersection of
the neighbourhoods of the identity is therefore trivial, and $B(X)$ is Hausdorff
({prf:ref}`prop-separation-axioms`).

(iii) The map $\iota$ is continuous and injective. Let $x\in U$, where $U$ is open in $X$, and let $f\colon X\to[0,1]$ be a
continuous function with $f(x)=1$ and $f=0$ on $X\setminus U$. The set $W=\{E\in B(X):d(\hat f(E),[0,1])<1\}$ is open. We
have $\{y\}\in W$ if and only if $1-f(y)<1$, that is, if and only if $f(y)>0$. So $\{x\}\in W$, and $\iota^{-1}(W)\subseteq U$.
Hence $\iota$ is an embedding.

Let $F\in B(X)$ be a set that does not have exactly one element. We find a neighbourhood of $F$ that is disjoint from
$\iota(X)$. The constant map $X\to\mathbb{Z}/2$ with value $1$ extends to a continuous homomorphism to the discrete group
$\mathbb{Z}/2$, which maps every $E\in B(X)$ to the class of its number of elements. So the sets with an even number of
elements form an open subset of $B(X)$, which is disjoint from $\iota(X)$. It is a neighbourhood of $F$ if $F$ has an even number
of elements. Now let $F=\{x_1,\dots,x_k\}$ have an odd number $k\geq3$ of elements. Since $X$ is a Tychonoff space, there
are continuous functions $g,h\colon X\to[0,1]$ such that $g(x_1)=1$ and $g(x_i)=0$ for $i\neq1$, and such that $h(x_2)=1/2$,
$h(x_i)=0$ for $i\neq2$, and $h\leq1/2$. Let $f=\max(g,h)$. Then $f(x_1)=1$, $f(x_2)=1/2$, and $f(x_i)=0$ for $i\geq3$, so
$\hat f(F)=[0,1]\mathbin{\triangle}[0,1/2]=(1/2,1]$ in $L$. For $s\in[0,1]$ we have

$$
\lambda\bigl((1/2,1]\mathbin{\triangle}[0,s]\bigr)=\tfrac12+\min(s,1-s)\geq\tfrac12 .
$$

So $\{E\in B(X):d(\hat f(E),(1/2,1])<1/2\}$ is a neighbourhood of $F$ that is disjoint from $\iota(X)$.
:::

:::{prf:proposition} Sets with an even number of points
:label: prop-free-boolean-even

Let $X$ be a nonempty Tychonoff space. Then $B_{\mathrm{even}}(X)$ is an open and closed subgroup of index $2$ in $B(X)$. If
$X$ is connected, then $B_{\mathrm{even}}(X)$ is connected, and it is the connected component of the identity in $B(X)$.
:::

:::{prf:proof}
By {prf:ref}`thm-free-boolean-universal`(i) the constant map $X\to\mathbb{Z}/2$ with value $1$ extends to a continuous
homomorphism from $B(X)$ to the discrete group $\mathbb{Z}/2$. It maps every one-element set to $1$, so it is surjective,
and its kernel is $B_{\mathrm{even}}(X)$. This proves the first statement.

Let $X$ be connected. The map $X\times X\to B_{\mathrm{even}}(X)$, $(x,y)\mapsto\{x\}\mathbin{\triangle}\{y\}$, is continuous,
and $X\times X$ is connected ({prf:ref}`thm-products-connected-spaces`), so its image $C$ is connected
({prf:ref}`thm-connected-image`), and it contains the identity $\emptyset=\{x\}\mathbin{\triangle}\{x\}$. A set with
$2k$ elements is the sum of $k$ elements of $C$. So $C$ generates $B_{\mathrm{even}}(X)$, which is therefore connected
({prf:ref}`prop-connected-products`). A connected subset of $B(X)$ that contains the identity lies in the open and
closed set $B_{\mathrm{even}}(X)$, so this group is the component of the identity.
:::

## Free Boolean groups of compact and $k_\omega$-spaces

:::{prf:theorem} Free Boolean groups of $k_\omega$-spaces
:label: thm-free-boolean-k-omega

Let $X$ be a space with a $k_\omega$-decomposition $(K_n)$, and let $B_n$ be the set of the subsets of $K_n$ with at most
$n$ elements. Then $B(X)$ is a $k_\omega$-group with the $k_\omega$-decomposition $(B_n)$, and $B_{\mathrm{even}}(X)$ is a
$k_\omega$-group with the $k_\omega$-decomposition $(B_n\cap B_{\mathrm{even}}(X))$. In particular, if $X$ is a compact Hausdorff
space, a set of finite subsets of $X$ is closed in $B(X)$ if and only if its intersection with the compact space of the
subsets with at most $n$ elements is closed in it, for every $n$.
:::

:::{prf:proof}
The space $X$ is normal and Hausdorff by {prf:ref}`prop-k-omega-basic`(iii), so it is a Tychonoff space, and $B(X)$ is
defined. Let $K_n^+$ be the compact space obtained from $K_n$ by adding an isolated point $*$, and let
$\iota_+\colon K_n^+\to B(X)$ map $x\in K_n$ to $\{x\}$ and $*$ to $\emptyset$. The map

$$
(K_n^+)^n\to B(X),\qquad (x_1,\dots,x_n)\mapsto\iota_+(x_1)\mathbin{\triangle}\cdots\mathbin{\triangle}\iota_+(x_n),
$$

is continuous ({prf:ref}`prop-sum-topology`), and its image is $B_n$. So $B_n$, with the topology induced by the Hausdorff group $B(X)$, is a compact
Hausdorff space. The sets $B_n$ increase, and their union is $B(X)$, since every finite subset of $X$ is contained in some
$K_n$. The symmetric difference of two elements of $B_n$ is in $B_{2n}$, and the map $B_n\times B_n\to B_{2n}$,
$(A,B)\mapsto A\mathbin{\triangle}B$, is continuous. So {prf:ref}`lem-k-omega-group-criterion` applies. Let $\sigma$ be the
topology on $B(X)$ in which a set $A$ is closed if and only if $A\cap B_n$ is closed in $B_n$ for every $n$. Then $\sigma$
is a group topology, and it induces on every $B_n$ the same topology as $B(X)$.

Let $\tau$ be the topology of $B(X)$. It is coarser than $\sigma$, because every $\tau$-closed set has a closed
intersection with every $B_n$. The map $\iota$ is continuous for $\sigma$. Indeed, for $n\geq1$ its restriction to $K_n$ is a
continuous map to the space $B_n$, on which $\sigma$ and $\tau$ agree, and $(K_n)$ is a $k_\omega$-decomposition of $X$
({prf:ref}`prop-k-omega-basic`(ii)). Since $\tau$ is the finest group topology for which $\iota$ is continuous
({prf:ref}`prop-final-group-topology`), $\sigma$ is coarser than $\tau$. So $\sigma=\tau$, and $(B_n)$ is a
$k_\omega$-decomposition of $B(X)$.

The statement on $B_{\mathrm{even}}(X)$ follows, since it is a closed subgroup
({prf:ref}`prop-free-boolean-even` and {prf:ref}`prop-k-omega-permanence`(i)); if $X$ is empty, both groups are trivial. If $X$ is a compact Hausdorff space, take
$K_n=X$ for every $n$.
:::

## Homotopies

:::{prf:theorem} Extension of homotopies
:label: thm-free-boolean-homotopies

Let $X$ and $Y$ be Tychonoff spaces and $h\colon X\times[0,1]\to Y$ a continuous map. Then the map

$$
B(X)\times[0,1]\to B(Y),\qquad (F,t)\mapsto\sum_{x\in F}\{h(x,t)\},
$$

where the sum is taken in $B(Y)$, is continuous, and for every $t$ it is a homomorphism on $B(X)$.
:::

:::{prf:proof}
Let $C$ be the set of the continuous maps $[0,1]\to B(Y)$ with the compact-open topology and the pointwise operations. It
is a topological group ({prf:ref}`prop-compact-open-algebra`(i)), and it is Boolean. The map
$X\times[0,1]\to B(Y)$, $(x,t)\mapsto\{h(x,t)\}$, is continuous. So the map $X\to C$ that sends $x$ to the function
$t\mapsto\{h(x,t)\}$ is continuous ({prf:ref}`thm-compact-open-curry`(i)). By {prf:ref}`thm-free-boolean-universal`(i)
it extends to a continuous homomorphism $\Phi\colon B(X)\to C$, and

$$
\Phi(F)(t)=\sum_{x\in F}\{h(x,t)\}
$$

for $F\in B(X)$ and $t\in[0,1]$. Since $[0,1]$ is locally compact, the map $B(X)\times[0,1]\to B(Y)$,
$(F,t)\mapsto\Phi(F)(t)$, is continuous ({prf:ref}`thm-compact-open-curry`(ii)).
:::

:::{prf:corollary} Free Boolean groups of contractible spaces
:label: cor-free-boolean-contractible

If $X$ is a contractible Tychonoff space, then $B_{\mathrm{even}}(X)$ is contractible.
:::

:::{prf:proof}
Let $h\colon X\times[0,1]\to X$ be a continuous map such that $h(x,0)=x$ for every $x\in X$ and such that $h(x,1)=x_0$ does
not depend on $x$. Let $H\colon B(X)\times[0,1]\to B(X)$ be the continuous map of
{prf:ref}`thm-free-boolean-homotopies`. If $F$ has $k$ elements, $H(F,t)$ is the sum of $k$ one-element sets, so its number
of elements has the parity of $k$. Hence $H$ maps $B_{\mathrm{even}}(X)\times[0,1]$ to $B_{\mathrm{even}}(X)$. For
$F\in B_{\mathrm{even}}(X)$ we have $H(F,0)=F$, and $H(F,1)$ is the sum of an even number of copies of $\{x_0\}$, which is
$\emptyset$.
:::

:::{prf:example} Finite subsets of the interval
:label: ex-free-boolean-interval

Let $G=B_{\mathrm{even}}([0,1])$. It is a contractible Boolean $k_\omega$-group, by
{prf:ref}`thm-free-boolean-k-omega` and {prf:ref}`cor-free-boolean-contractible`. The contraction of the interval to $0$
gives the homotopy $(F,t)\mapsto\sum_{x\in F}\{(1-t)x\}$, along which the points of $F$ move towards $0$, where all of them
meet at the time $1$ and cancel in pairs. The sets of the finite subsets of $[0,1]$ with an even number of elements, at most $2n$, form a
$k_\omega$-decomposition of $G$.

The group $G$ is not locally compact, and so it is not metrizable. If it were locally compact, the continuous homomorphisms
from $G$ to the circle would separate its points ({prf:ref}`thm-characters-separate-points`). But such a homomorphism
$\chi$ satisfies $\chi(g)^2=\chi(g^2)=1$ for every $g\in G$, and $G$ is connected
({prf:ref}`prop-free-boolean-even`). So $\chi(G)$ is a connected subset of $\{1,-1\}$, and $\chi$ is trivial. So $G$ would be trivial, which it is not. The second assertion follows from {prf:ref}`prop-k-omega-group-permanence`(iv).
:::

% history

Markov introduced the free topological group and the free abelian topological group of a completely regular space in 1941,
and published the proofs in 1945 {cite:p}`Markoff1941,Markoff1945`. Graev simplified the theory in 1948, and proved that the
topology of the free topological group of a compact space is determined by the sets of words of bounded length
{cite:p}`Graev1948`. Mack, Morris, and Ordman extended this to $k_\omega$-spaces in 1973 (Theorem 1 and Corollary 1 of
{cite}`MackMorrisOrdman1973`). The free Boolean topological group is one of the free objects of varieties of topological groups. A survey of
Sipacheva of 2015 compares it with the free topological group and the free abelian topological group and gives the history of the subject
{cite:p}`Sipacheva2015`.

The definition and the results before {prf:ref}`thm-free-boolean-homotopies` are in the survey of Sipacheva,
{prf:ref}`thm-free-boolean-k-omega` in a slightly different form. There the free Boolean group of a connected space is shown to
have two components (Proposition 9 of {cite}`Sipacheva2015`). The proof of
{prf:ref}`thm-free-boolean-universal` given here uses the group of measurable subsets of the interval, and the proof of
{prf:ref}`thm-free-boolean-k-omega` compares two group topologies. The homotopy of
{prf:ref}`ex-free-boolean-interval` and the proof that it is continuous are due to Codenotti, Geiß, and Lupini, in a
manuscript of December 2026 that has not been refereed (Example 3.8 of {cite}`CodenottiGeissLupini2026`).
{prf:ref}`thm-free-boolean-homotopies` and {prf:ref}`cor-free-boolean-contractible` state for other spaces what their
argument gives.
