(sec-primitive-groups)=
# Primitive permutation groups and the alternating groups

A group that acts transitively on a set $X$ acts primitively if it preserves no partition of $X$ except the two trivial ones, into one-point sets and into
the single set $X$. For example, the symmetric group acts primitively on $\{1,\dots,n\}$. The symmetry group of a square does not act primitively on
the four vertices, because it preserves the partition into the two pairs of opposite vertices.

Primitive actions are a tool for finding the normal subgroups of a group. A normal subgroup of a group that acts primitively acts either trivially or
transitively, and Iwasawa's criterion derives from this that certain groups are simple. The page applies the criterion to the action of the alternating
group $A_n$ on the subsets of $\{1,\dots,n\}$ with $3$ or $4$ elements, and proves that $A_n$ is simple for $n\ge5$. It follows that the symmetric group $S_n$
is solvable only for $n\le4$. This is the group-theoretic reason why the general polynomial equation of degree $5$ is not solvable by radicals.

This page contains the following statements.

* {prf:ref}`def-primitive-action`: blocks, primitive actions, and multiply transitive actions.
* {prf:ref}`prop-blocks-subgroups`: blocks and the subgroups that contain a stabiliser.
* {prf:ref}`thm-primitive-maximal-stabiliser`: primitive actions and maximal subgroups.
* {prf:ref}`prop-normal-subgroups-primitive`: normal subgroups of primitive groups.
* {prf:ref}`thm-iwasawa-criterion`: Iwasawa's criterion.
* {prf:ref}`def-alternating-group`: the sign of a permutation and the alternating groups.
* {prf:ref}`prop-alternating-generators`: generators, transitivity, and commutators of the symmetric and alternating groups.
* {prf:ref}`thm-primitivity-subsets`: the action of the alternating group on the subsets with $k$ elements.
* {prf:ref}`thm-alternating-group-simple`: the simplicity of the alternating groups.
* {prf:ref}`cor-symmetric-group-solvable`: the solvable symmetric groups.
* {prf:ref}`thm-jordan-primitive-cycle`: primitive groups that contain a transposition or a cycle of length $3$.

Groups are written multiplicatively with identity $1$, and the trivial subgroup is also denoted by $1$. The notation for actions is that of
[](#sec-group-actions). In particular $G_x$ is the stabiliser of $x$, and $\operatorname{Sym}(X)$ is the group of all permutations of $X$, with
$(\sigma\tau)(x)=\sigma(\tau(x))$. For $B\subseteq X$ and $g\in G$ let $g\cdot B=\{g\cdot b:b\in B\}$. The cycle $(x_1\,x_2\,\dots\,x_k)$ maps $x_i$ to
$x_{i+1}$ for $i<k$ and $x_k$ to $x_1$, and fixes all other points. For a permutation $\sigma$ we have
$\sigma(x_1\,\dots\,x_k)\sigma^{-1}=(\sigma(x_1)\,\dots\,\sigma(x_k))$. A *transposition* is a cycle of length $2$. Commutators are
$[g,h]=ghg^{-1}h^{-1}$, and $G'$ is the commutator subgroup of $G$.

:::{prf:definition} Blocks, primitive actions, and multiply transitive actions
:label: def-primitive-action

Let a group $G$ act transitively on a set $X$. A *block* of the action is a nonempty subset $B$ of $X$ such that for every $g\in G$ either $g\cdot B=B$ or
$g\cdot B\cap B=\varnothing$. The one-point subsets of $X$ and the set $X$ are blocks, and they are called *trivial*. The action is *primitive* if it is
transitive and all its blocks are trivial. A subgroup $G$ of $\operatorname{Sym}(X)$ is called primitive if its action on $X$ is primitive.

Let $k\ge1$. An action of $G$ on $X$ is *$k$-transitive* if $X$ has at least $k$ elements and for any two sequences $(x_1,\dots,x_k)$ and
$(y_1,\dots,y_k)$ of different elements of $X$ there is $g\in G$ with $g\cdot x_i=y_i$ for $1\le i\le k$.
:::

If $B$ is a block, then the sets $g\cdot B$ with $g\in G$ are blocks and form a partition of $X$, and $G$ permutes the parts. Conversely, if $G$ preserves a partition
of $X$, then its parts are blocks. The only transitive action on a one-point set is primitive. If a subgroup of $G$ acts primitively on $X$, then $G$ acts
primitively on $X$, because the blocks of $G$ are blocks of the subgroup.

:::{prf:proposition} Blocks and subgroups
:label: prop-blocks-subgroups

Let a group $G$ act transitively on a set $X$, and let $x\in X$. For a block $B$ let $G_B=\{g\in G:g\cdot B=B\}$.

1. The map $B\mapsto G_B$ is a bijection from the set of the blocks that contain $x$ to the set of the subgroups $H$ of $G$ with $G_x\subseteq H$. The inverse map
   is $H\mapsto H\cdot x$. Both maps preserve inclusions.
1. If $X$ is finite and $B$ is a block, then $|X|=[G:G_B]\cdot|B|$. In particular $|B|$ divides $|X|$.
1. If $X$ is finite and $|X|$ is a prime number, then the action is primitive.

:::

:::{prf:proof}
(1) Let $B$ be a block with $x\in B$. If $g\in G_x$, then $x\in g\cdot B\cap B$, so $g\cdot B=B$. Hence $G_x\subseteq G_B$. Clearly $G_B\cdot x\subseteq B$. If
$y\in B$, then $y=g\cdot x$ for some $g\in G$, so $y\in g\cdot B\cap B$ and $g\in G_B$. Hence $G_B\cdot x=B$.

Let $H$ be a subgroup with $G_x\subseteq H$, and let $B=H\cdot x$. Let $g\in G$ with $g\cdot B\cap B\ne\varnothing$. There are $h,h'\in H$ with $gh\cdot x=h'\cdot x$.
Then $h'^{-1}gh\in G_x\subseteq H$, so $g\in H$ and $g\cdot B=B$. This shows that $B$ is a block and that $G_B\subseteq H$. Clearly $H\subseteq G_B$. So the two maps
are inverse to each other. The map $H\mapsto H\cdot x$ preserves inclusions. If $B\subseteq C$ are blocks that contain $x$ and $g\in G_B$, then $g\cdot x\in B
\subseteq C$, so $g\cdot C\cap C\ne\varnothing$ and $g\in G_C$.

(2) The sets $g\cdot B$ form a partition of $X$, and each of them has $|B|$ elements. Their number is $[G:G_B]$ by {prf:ref}`thm-orbit-stabiliser`(1), applied to the
action of $G$ on the set of these blocks.

(3) By (2) every block has $1$ or $|X|$ elements.
:::

:::{prf:theorem} Primitive actions and maximal subgroups
:label: thm-primitive-maximal-stabiliser

Let a group $G$ act transitively on a set $X$ with at least two elements, and let $x\in X$.

1. The action is primitive if and only if $G_x$ is a maximal subgroup of $G$.
1. If the action is $2$-transitive, then it is primitive.

:::

:::{prf:proof}
(1) By transitivity a block is trivial if and only if one of its translates that contains $x$ is trivial. So the action is primitive if and only if $\{x\}$ and $X$ are the
only blocks that contain $x$. Under the bijection of {prf:ref}`prop-blocks-subgroups`(1) they correspond to $G_x$ and $G$, and these are different
because $X$ has at least two elements.

(2) Let $B$ be a block with two different elements $x$ and $y$, and let $z\in X$ with $z\ne x$. There is $g\in G$ with $g\cdot x=x$ and $g\cdot y=z$. Then
$x\in g\cdot B\cap B$, so $g\cdot B=B$ and $z\in B$. Hence $B=X$.
:::

:::{prf:proposition} Normal subgroups of primitive groups
:label: prop-normal-subgroups-primitive

Let a group $G$ act primitively on a set $X$, and let $N$ be a normal subgroup of $G$. Then $N$ acts transitively on $X$, or every element of $N$ fixes every point
of $X$. In particular, if the action is faithful and $N\ne1$, then $N$ acts transitively on $X$.
:::

:::{prf:proof}
For $x\in X$ and $g\in G$ we have $g\cdot(N\cdot x)=N\cdot(g\cdot x)$, because $gN=Ng$. This is again an orbit of $N$. Since different orbits of $N$ are disjoint, every
orbit of $N$ is a block. So every orbit of $N$ is $X$ or has only one element. If one orbit is $X$, then $N$ acts transitively. Otherwise $N$ fixes every
point.
:::

:::{prf:theorem} Iwasawa's criterion
:label: thm-iwasawa-criterion

Let a group $G$ act primitively on a set $X$. For every $x\in X$ let an abelian subgroup $T(x)$ of $G$ be given, such that $T(g\cdot x)=gT(x)g^{-1}$ for all $g\in G$ and
$x\in X$, and such that the subgroups $T(x)$ together generate $G$.

1. If $N$ is a normal subgroup of $G$ and some element of $N$ does not fix every point of $X$, then $G'\subseteq N$.
1. If $G\ne1$, $G'=G$, and the action is faithful, then $G$ is a simple group.

:::

:::{prf:proof}
(1) By {prf:ref}`prop-normal-subgroups-primitive` the group $N$ acts transitively on $X$. Fix $x\in X$. The set $H=N\,T(x)$ is a subgroup of $G$. Let $y\in X$. There
is $n\in N$ with $y=n\cdot x$, so $T(y)=nT(x)n^{-1}\subseteq H$. Hence $H$ contains all the subgroups $T(y)$, and $H=G$. By
{prf:ref}`thm-isomorphism-theorems`, for groups with the discrete topology, the group $G/N=N\,T(x)/N$ is isomorphic to a quotient of $T(x)$. So it is abelian, and $G'\subseteq N$ by
{prf:ref}`prop-derived-series`(2).

(2) Let $N\ne1$ be a normal subgroup. Since the action is faithful, some element of $N$ does not fix every point of $X$. By (1) we have $G=G'\subseteq N$.
:::

:::{prf:definition} Sign and alternating groups
:label: def-alternating-group

Let $n\ge1$. The *sign* of a permutation $\sigma\in S_n$ is the number
$$
\operatorname{sgn}(\sigma)=\prod_{1\le i<j\le n}\frac{\sigma(j)-\sigma(i)}{j-i}\in\{1,-1\}.
$$
The permutation $\sigma$ is *even* if $\operatorname{sgn}(\sigma)=1$, and *odd* otherwise. The *alternating group* $A_n$ is the set of all even
permutations in $S_n$. If $X$ is a finite set with $n$ elements, then the sign on $\operatorname{Sym}(X)$ and the alternating group $\operatorname{Alt}(X)$ are
defined by means of a bijection from $X$ to $\{1,\dots,n\}$.
:::

The numerators and the denominators of the product agree up to signs and order, so its value is $1$ or $-1$. The sign is a homomorphism. Indeed, the quotient
$(\sigma(b)-\sigma(a))/(b-a)$ depends only on the set $\{a,b\}$, so
$$
\operatorname{sgn}(\sigma\tau)=\prod_{i<j}\frac{\sigma(\tau(j))-\sigma(\tau(i))}{\tau(j)-\tau(i)}\cdot\prod_{i<j}\frac{\tau(j)-\tau(i)}{j-i}
=\operatorname{sgn}(\sigma)\operatorname{sgn}(\tau).
$$
For the transposition $(1\,2)$ the only negative factor is the one with $i=1$ and $j=2$, so its sign is $-1$. All transpositions are conjugate to it, so all
transpositions are odd. Conjugate permutations have the same sign, so the sign on $\operatorname{Sym}(X)$ does not depend on the bijection. The group $A_n$ is the
kernel of the sign. It is a normal subgroup of $S_n$, and for $n\ge2$ its index is $2$. The cycle $(a\,b\,c)=(a\,b)(b\,c)$ is even.

:::{prf:proposition} Symmetric and alternating groups
:label: prop-alternating-generators

Let $n\ge1$.

1. The group $S_n$ is generated by the transpositions, and $A_n$ is generated by the cycles of length $3$.
1. The action of $S_n$ on $\{1,\dots,n\}$ is $n$-transitive. If $n\ge3$, then the action of $A_n$ on $\{1,\dots,n\}$ is $(n-2)$-transitive.
1. We have $(S_n)'=A_n$.
1. If $n\ge5$, then all cycles of length $3$ are conjugate in $A_n$, the group $A_n$ is perfect, and $A_n$ is generated by the products $(a\,b)(c\,d)$ with four
   different elements $a$, $b$, $c$, and $d$.

:::

:::{prf:proof}
(1) Let $\sigma\ne1$ be a permutation, and let $\sigma(x)\ne x$. The permutation $(x\ \sigma(x))\,\sigma$ fixes $x$ and all points that $\sigma$ fixes. By induction on the
number of points that are not fixed, $\sigma$ is a product of transpositions. An element of $A_n$ is a product of an even number of transpositions. So $A_n$ is
generated by the products of two transpositions. For different elements $a$, $b$, $c$, and $d$ we have
$$
(a\,b)(a\,c)=(a\,c\,b),\qquad(a\,b)(c\,d)=(a\,b)(a\,c)\cdot(a\,c)(c\,d)=(a\,c\,b)(a\,c\,d).
$$

(2) Let $(x_1,\dots,x_k)$ and $(y_1,\dots,y_k)$ be sequences of different elements of $\{1,\dots,n\}$. There is $\sigma\in S_n$ with $\sigma(x_i)=y_i$ for all $i$. Let
$k=n-2$, and let $u$ and $v$ be the two elements that are different from all $x_i$. Then $\sigma(u\,v)$ also maps $x_i$ to $y_i$, and one of $\sigma$ and
$\sigma(u\,v)$ is even.

(3) The quotient $S_n/A_n$ is abelian, so $(S_n)'\subseteq A_n$ by {prf:ref}`prop-derived-series`(2). For different elements $a$, $b$, and $c$ we have
$[(a\,b),(a\,c)]=\bigl((a\,b)(a\,c)\bigr)^2=(a\,c\,b)^2=(a\,b\,c)$. So $(S_n)'$ contains all cycles of length $3$, and we apply (1).

(4) By (2) the action of $A_n$ is $3$-transitive. If $g\in A_n$ maps $a$, $b$, $c$ to $a'$, $b'$, $c'$, then $g(a\,b\,c)g^{-1}=(a'\,b'\,c')$. So all cycles of length $3$
are conjugate in $A_n$. Let $z$ be such a cycle. Then $z^{-1}$ is one as well, and there is $g\in A_n$ with $gzg^{-1}=z^{-1}$. Hence $[g,z]=z^{-2}=z$. By (1) it follows
that $(A_n)'=A_n$. For the last claim let $a$, $b$, and $c$ be different, and choose two more elements $d$ and $e$. Then
$$
(a\,c\,b)=(a\,b)(a\,c)=(a\,b)(d\,e)\cdot(d\,e)(a\,c).
$$
So every cycle of length $3$ is a product of two elements of the given form, and we apply (1) again.
:::

:::{prf:theorem} Primitivity on the subsets with $k$ elements
:label: thm-primitivity-subsets

Let $n\ge3$ and $1\le k<n$ with $n\ne2k$. Then $A_n$ and $S_n$ act primitively on the set of all subsets of $\{1,\dots,n\}$ with $k$ elements.
:::

:::{prf:proof}
Let $X=\{1,\dots,n\}$, and let $X_k$ be the set of all subsets of $X$ with $k$ elements. It suffices to consider $A_n$, because a group that contains a group acting
primitively acts primitively.

First let $n\le4$. Since $n\ne2k$, we have $k=1$ or $k=n-1$. The map $s\mapsto X\setminus s$ from $X_{n-1}$ to $X_1$ is a bijection that is compatible with the actions. So we may
assume that $k=1$. For $n=3$ the action is transitive, and it is primitive by {prf:ref}`prop-blocks-subgroups`(3). For $n=4$ it is $2$-transitive by
{prf:ref}`prop-alternating-generators`(2), and it is primitive by {prf:ref}`thm-primitive-maximal-stabiliser`(2).

Now let $n\ge5$. We call $s,t\in X_k$ *adjacent* if $s\cap t$ has $k-1$ elements, that is, if $t$ arises from $s$ by replacing one element by another one. Any two elements
of $X_k$ are connected by a sequence in which consecutive members are adjacent. We show two claims.

(a) If $(s,t)$ and $(s',t')$ are two pairs of adjacent elements of $X_k$, then there is $g\in A_n$ with $g\cdot s=s'$ and $g\cdot t=t'$. Indeed, the sets $s\cap t$,
$s\setminus t$, $t\setminus s$, and $X\setminus(s\cup t)$ have $k-1$, $1$, $1$, and $n-k-1$ elements, and the same holds for $s'$ and $t'$. So there is $\sigma\in S_n$ with
$\sigma\cdot s=s'$ and $\sigma\cdot t=t'$. The first and the last set together have $n-2\ge3$ elements, so one of them contains two different elements $u$ and
$v$. The permutation $\sigma(u\,v)$ has the same property, and one of $\sigma$ and $\sigma(u\,v)$ is even.

(b) Every block $B$ with at least two elements contains two adjacent elements. Let $s$ and $t$ be different elements of $B$. If $s\cap t\ne\varnothing$, choose $x\in s\cap t$ and
$y\in s\setminus t$. If $s\cap t=\varnothing$, then $2k\le n$ and $2k\ne n$, so we can choose $x\in t$ and $y\in X\setminus(s\cup t)$. In both cases the transposition $(x\,y)$ maps
$s$ to $s$, and it maps $t$ to the adjacent set $t'=(t\setminus\{x\})\cup\{y\}$. Since $n\ge5$, one of the four sets $s\cap t$, $s\setminus t$, $t\setminus s$, and
$X\setminus(s\cup t)$ contains two different elements $u$ and $v$. The transposition $(u\,v)$ maps $s$ to $s$ and $t$ to $t$. So $g=(x\,y)(u\,v)$ is an element of $A_n$ with
$g\cdot s=s$ and $g\cdot t=t'$. Now $s\in g\cdot B\cap B$, so $g\cdot B=B$ and $t'\in B$.

By (a) the group $A_n$ acts transitively on $X_k$, because every element of $X_k$ has an adjacent element. Let $B$ be a block with at least two elements. By (b) there are adjacent
elements $s$ and $t$ of $B$. Let $r\in B$, and let $r'\in X_k$ be adjacent to $r$. By (a) there is $g\in A_n$ with $g\cdot s=r$ and $g\cdot t=r'$. Then $r\in g\cdot B\cap B$, so
$g\cdot B=B$ and $r'\in B$. So $B$ contains with every element all adjacent elements, and hence $B=X_k$.
:::

The condition $n\ne2k$ cannot be omitted if $k\ge2$. If $n=2k$, then every pair that consists of a subset $s$ with $k$ elements and of its complement is a block.

:::{prf:theorem} Simplicity of the alternating groups
:label: thm-alternating-group-simple

Let $n\ge5$.

1. The group $A_n$ is simple.
1. The only normal subgroups of $S_n$ are $1$, $A_n$, and $S_n$.

:::

:::{prf:proof}
Let $X=\{1,\dots,n\}$. If $1\le k<n$, then the action of $S_n$ on the set of all subsets of $X$ with $k$ elements is faithful. Indeed, let $g(a)=b\ne a$. There is a subset $s$ with
$k$ elements, $a\in s$, and $b\notin s$. Then $b\in g\cdot s$, so $g\cdot s\ne s$.

(1) By {prf:ref}`prop-alternating-generators`(4) the group $A_n$ is perfect, and it is not trivial.

First let $n\ne6$. By {prf:ref}`thm-primitivity-subsets` the group $A_n$ acts primitively on the set of all subsets of $X$ with three elements. For $s=\{a,b,c\}$ let $T(s)$ be
the group of order $3$ that $(a\,b\,c)$ generates. It is abelian, it depends only on $s$, and $T(g\cdot s)=gT(s)g^{-1}$ for all $g\in A_n$. By
{prf:ref}`prop-alternating-generators`(1) these groups generate $A_n$. So $A_n$ is simple by {prf:ref}`thm-iwasawa-criterion`(2).

Now let $n=6$. By {prf:ref}`thm-primitivity-subsets` the group $A_6$ acts primitively on the set of all subsets of $X$ with four elements. For $s=\{a,b,c,d\}$ let
$$
T(s)=\{1,\ (a\,b)(c\,d),\ (a\,c)(b\,d),\ (a\,d)(b\,c)\}.
$$
This is an abelian group of order $4$, it depends only on $s$, and $T(g\cdot s)=gT(s)g^{-1}$ for all $g\in A_6$. By
{prf:ref}`prop-alternating-generators`(4) these groups generate $A_6$. So $A_6$ is simple by {prf:ref}`thm-iwasawa-criterion`(2).

(2) By {prf:ref}`thm-primitivity-subsets` the group $S_n$ acts primitively on the set of all subsets of $X$ with two elements. For $s=\{a,b\}$ let $T(s)=\{1,(a\,b)\}$. These
groups are abelian, $T(g\cdot s)=gT(s)g^{-1}$ for all $g\in S_n$, and they generate $S_n$. Let $N\ne1$ be a normal subgroup of $S_n$. By
{prf:ref}`thm-iwasawa-criterion`(1) and {prf:ref}`prop-alternating-generators`(3) we have $A_n=(S_n)'\subseteq N$. Since $A_n$ has index $2$, {prf:ref}`thm-lagrange`(2)
shows that $N=A_n$ or $N=S_n$.
:::

For smaller $n$ the groups $A_1$ and $A_2$ are trivial, and $A_3$ has order $3$, so it is simple. The group $A_4$ is not simple. By
{prf:ref}`ex-alternating-group-four` its normal subgroups are $1$, a group of order $4$, and $A_4$.

:::{prf:corollary} Solvable symmetric groups
:label: cor-symmetric-group-solvable

For a set $X$ the group $\operatorname{Sym}(X)$ is solvable if and only if $X$ has at most four elements. For $n\ge1$ the group $A_n$ is solvable if and only if $n\le4$.
:::

:::{prf:proof}
By {prf:ref}`ex-solvable-groups` the group $S_4$ is solvable. If $X$ has at most four elements, then $\operatorname{Sym}(X)$ is isomorphic to a subgroup of $S_4$. If $X$ has at
least five elements, then $\operatorname{Sym}(X)$ has a subgroup that is isomorphic to $A_5$, and for $n\ge5$ so has $A_n$. By {prf:ref}`prop-alternating-generators`(4)
the group $A_5$ is perfect, and it is not trivial. So it is not solvable by {prf:ref}`prop-derived-series`(3). Now apply
{prf:ref}`thm-solvable-extensions`(1).
:::

:::{prf:theorem} Jordan's theorem on primitive groups
:label: thm-jordan-primitive-cycle

Let $X$ be a finite set, and let $G$ be a primitive subgroup of $\operatorname{Sym}(X)$.

1. If $G$ contains a transposition, then $G=\operatorname{Sym}(X)$.
1. If $G$ contains a cycle of length $3$, then $G=\operatorname{Alt}(X)$ or $G=\operatorname{Sym}(X)$.

:::

:::{prf:proof}
(1) For $a,b\in X$ let $a\sim b$ if $a=b$ or $(a\,b)\in G$. This is an equivalence relation, because $(a\,c)=(b\,c)(a\,b)(b\,c)$ for different $a$, $b$, and $c$. If $a\sim b$ and
$g\in G$, then $g(a)\sim g(b)$, because $(g(a)\ g(b))=g(a\,b)g^{-1}$. So $G$ permutes the equivalence classes, and they are blocks. One of them has at least two elements, so it is
$X$. Hence $G$ contains all transpositions, and we apply {prf:ref}`prop-alternating-generators`(1).

(2) For $\Delta\subseteq X$ we regard $\operatorname{Alt}(\Delta)$ as the group of all even permutations of $X$ that fix all points of $X\setminus\Delta$. Let $\mathcal D$ be the set of
all $\Delta\subseteq X$ with at least three elements and $\operatorname{Alt}(\Delta)\subseteq G$. If $(a\,b\,c)\in G$, then $\{a,b,c\}\in\mathcal D$. So $\mathcal D$ is not
empty. We show the following claim: if $\Delta,\Gamma\in\mathcal D$ and $\Delta\cap\Gamma\ne\varnothing$, then $\Delta\cup\Gamma\in\mathcal D$. It suffices to show that
$\Delta\cup\{b\}\in\mathcal D$ for every $b\in\Gamma\setminus\Delta$. We can then add the elements of $\Gamma\setminus\Delta$ one after the other. Choose $z\in\Delta\cap\Gamma$ and
$y\in\Gamma\setminus\{z,b\}$, and let $c=(z\,b\,y)\in\operatorname{Alt}(\Gamma)\subseteq G$.

First let $y\in\Delta$. Let $K$ be the group that $\operatorname{Alt}(\Delta)$ and $c$ generate. It is contained in $\operatorname{Alt}(\Delta\cup\{b\})$. Since $\Delta$ has at least
three elements, $\operatorname{Alt}(\Delta)$ acts transitively on $\Delta$. Also $c(z)=b$, so $K$ acts transitively on $\Delta\cup\{b\}$. The stabiliser of $b$ in $K$ contains
$\operatorname{Alt}(\Delta)$, which is the stabiliser of $b$ in $\operatorname{Alt}(\Delta\cup\{b\})$. By {prf:ref}`thm-orbit-stabiliser`(1) we get
$$
|K|\ge(|\Delta|+1)\cdot|\operatorname{Alt}(\Delta)|=|\operatorname{Alt}(\Delta\cup\{b\})|.
$$
So $K=\operatorname{Alt}(\Delta\cup\{b\})$, and this group is contained in $G$.

Now let $y\notin\Delta$. Choose two different elements $w$ and $x$ of $\Delta\setminus\{z\}$. The permutation $c$ fixes $w$ and $x$. So $G$ contains
$c(x\,w\,z)c^{-1}=(x\,w\,b)$, and $\{x,w,b\}\in\mathcal D$. We replace $\Gamma$ by $\{x,w,b\}$, $z$ by $x$, and $y$ by $w$. Since $w\in\Delta$, the first case applies. This proves the
claim.

Let $\Delta$ be an element of $\mathcal D$ with the largest possible number of elements, and let $g\in G$. Then $\operatorname{Alt}(g\cdot\Delta)=g\operatorname{Alt}(\Delta)g^{-1}
\subseteq G$, so $g\cdot\Delta\in\mathcal D$. If $g\cdot\Delta\cap\Delta\ne\varnothing$, then $g\cdot\Delta\cup\Delta\in\mathcal D$ by the claim, and hence $g\cdot\Delta=\Delta$. So
$\Delta$ is a block with at least three elements, and $\Delta=X$. Therefore $\operatorname{Alt}(X)\subseteq G$. Since $\operatorname{Alt}(X)$ has index $2$ in
$\operatorname{Sym}(X)$, {prf:ref}`thm-lagrange`(2) gives the result.
:::

By {prf:ref}`prop-blocks-subgroups`(3) a transitive group of permutations of a set with a prime number of elements is primitive. So, if $p$ is a prime
number, then a transitive subgroup of $S_p$ that contains a transposition is equal to $S_p$ by {prf:ref}`thm-jordan-primitive-cycle`(1). This is used
to construct polynomials whose Galois group is a symmetric group.

% history

According to Chambert-Loir, who refers to the work of P. M. Neumann, the word *primitive* comes
from Galois, who used it for equations (Section 3 of {cite}`ChambertLoir2023`). In the article of
Chambert-Loir an action is primitive if it preserves exactly two partitions, so the set has at
least two elements (Definition 3.2 of {cite}`ChambertLoir2023`). On this page the action on a
one-point set is primitive as well. According to the same article,
{prf:ref}`thm-jordan-primitive-cycle` follows from a theorem in Jordan's treatise of 1870 on
primitive groups that contain a cycle of prime length (Section 5.2 of {cite}`ChambertLoir2023`).

Burnside's book of 1897 contains a criterion for a set to be a block, the theorem that normal
subgroups of primitive groups are transitive, and the simplicity of the alternating groups of
degree different from $4$ (§§111, 128, and 130 of {cite}`Burnside1897`). Robinson attributes the
simplicity of the alternating groups to Jordan, and says that the simplicity of $A_5$ was known to
Galois (Section 3.2 of {cite}`Robinson1996`). Chambert-Loir points out that Galois only stated
that the smallest order of a simple group that is not of prime order is $5\cdot4\cdot3$, and did
not say that this group is the alternating group $A_5$ (Section 2 of {cite}`ChambertLoir2023`).

In 1941 Iwasawa gave a short proof that the projective special linear groups over a field are simple, except for
two small cases. It uses the action on the points of the projective space, which is $2$-transitive, and an
abelian normal subgroup of the stabiliser of a point (pp. 58–59 of {cite}`Iwasawa1941`). The general criterion in
{prf:ref}`thm-iwasawa-criterion` is extracted from this proof; the paper itself does not state it (Sections 3 and
7.1 of {cite}`ChambertLoir2023`). Chambert-Loir applied it to the symmetric and alternating groups in the
formalisation of the simplicity of the alternating groups in the proof assistant Lean, and described this work in
an article of 2023 {cite:p}`ChambertLoir2023`. There the primitivity of the action on the subsets with $k$
elements is derived from Jordan's theorem. For $k=2$ the article also has a direct proof, which it credits to
Chenevier, and it mentions a direct proof of Rouquier for $k=3$ and $n\ge7$ (Sections 4.2, 5.1, and 5.2 of
{cite}`ChambertLoir2023`). The proof on this page extends the idea of the proof for $k=2$ to all $k$, with
adjacent subsets in place of pairs that have a common element. The other results on permutation groups follow the
book of Robinson (Sections 3.2, 7.1, and 7.2 of {cite}`Robinson1996`).

% formalisation-note

Blocks, primitive actions, multiple transitivity, Iwasawa's criterion, and Jordan's theorems were formalised in Mathlib by Antoine Chambert-Loir, who also proved there that the alternating
groups are simple, by Iwasawa's criterion as on this page. The file on the alternating groups is by Aaron Anderson and Antoine Chambert-Loir, and the file on the
sign of a permutation is by Chris Hughes. The equation $(S_3)'=A_3$ was not found in Mathlib, but it is in Tau Ceti, in the file
`FinThree/Basic.lean` of the folder `TauCeti/GroupTheory/Perm`, by the Tau Ceti contributors.
