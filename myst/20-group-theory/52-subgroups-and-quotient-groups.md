(sec-subgroups-and-quotient-groups)=
# Subgroups, cosets, and quotient groups

A subgroup of a group divides the group into cosets, which are sets of the same size. If the subgroup is normal, then the cosets can be
multiplied, and they form a new group, the quotient group. The group $S_3$ of all permutations of $\{1,2,3\}$ shows both cases. It has six
elements: the identity, the three transpositions $(1\,2)$, $(1\,3)$, $(2\,3)$, and the two cycles $(1\,2\,3)$ and $(1\,3\,2)$. The subgroup
$N=\{1,(1\,2\,3),(1\,3\,2)\}$ has two cosets, namely $N$ and the set $T$ of the three transpositions. The product of two transpositions is
always in $N$, and the product of an element of $N$ and a transposition is always in $T$. So the cosets multiply like the numbers $1$ and $-1$.

The subgroup $H=\{1,(1\,2)\}$ has the three left cosets
$$
H=\{1,(1\,2)\},\qquad(1\,3)H=\{(1\,3),(1\,2\,3)\},\qquad(2\,3)H=\{(2\,3),(1\,3\,2)\}.
$$
They cannot be multiplied by means of their elements. The elements $(1\,3)$ and $(1\,2\,3)$ lie in the same coset, but their squares
$(1\,3)^2=1$ and $(1\,2\,3)^2=(1\,3\,2)$ lie in different cosets.

Normal subgroups are also the kernels of homomorphisms, and the image of a homomorphism is isomorphic to the quotient of the group by the
kernel. Most of the basic facts about subgroups and quotients follow from this theorem.

This page contains the following statements.

- {prf:ref}`def-subgroup`: groups and subgroups.
- {prf:ref}`prop-subgroup-criterion`: criteria for subgroups, intersections, and unions.
- {prf:ref}`prop-generated-subgroup`: generated subgroups and products of two subgroups.
- {prf:ref}`def-group-homomorphism`: homomorphisms, kernels, and isomorphisms.
- {prf:ref}`prop-homomorphism-properties`: basic properties of homomorphisms.
- {prf:ref}`prop-cosets`: cosets and the index.
- {prf:ref}`def-normal-subgroup`: normal subgroups.
- {prf:ref}`prop-normal-subgroups`: conditions for normality, and subgroups of index $2$.
- {prf:ref}`thm-quotient-group`: quotient groups and their universal property.
- {prf:ref}`thm-homomorphism-theorem-groups`: the homomorphism theorem.
- {prf:ref}`thm-isomorphism-theorems-groups`: the isomorphism theorems, and the number of elements of $HK$.
- {prf:ref}`thm-correspondence-theorem-groups`: the subgroups of a quotient group.
- {prf:ref}`prop-direct-product-of-groups`: direct products.
- {prf:ref}`cor-largest-commutative-quotient`: homomorphisms to commutative groups.
- {prf:ref}`ex-subgroups-of-symmetric-group-three`: the subgroups of $S_3$.
- {prf:ref}`ex-normality-not-transitive`: a normal subgroup of a normal subgroup that is not normal.

The homomorphism theorem and the isomorphism theorems hold for general algebras; see {prf:ref}`thm-homomorphism-theorem` and
{prf:ref}`thm-isomorphism-theorems-for-algebras`. They are proved here directly for groups. For modules see
{prf:ref}`thm-isomorphism-theorems-for-modules`, and for topological groups {prf:ref}`thm-first-isomorphism-theorem` and
{prf:ref}`thm-isomorphism-theorems`. Groups may be infinite, and $|X|$ is the number of elements of a set $X$. Permutations are composed from
right to left. For subsets $A$ and $B$ of a group and an element $g$ we write $AB=\{ab:a\in A,\ b\in B\}$, $A^{-1}=\{a^{-1}:a\in A\}$,
$gA=\{ga:a\in A\}$, and $Ag=\{ag:a\in A\}$. Then $(AB)C=A(BC)$ and $(AB)^{-1}=B^{-1}A^{-1}$.

:::{prf:definition} Group and subgroup
:label: def-subgroup

A *group* is a set $G$ with an operation $(g,h)\mapsto gh$ such that

1. $(gh)k=g(hk)$ for all $g,h,k\in G$;
1. there is an element $1\in G$, the *identity*, with $1g=g=g1$ for all $g\in G$;
1. for every $g\in G$ there is an element $g^{-1}\in G$, the *inverse* of $g$, with $gg^{-1}=1=g^{-1}g$.

The group is *commutative*, or *abelian*, if $gh=hg$ for all $g,h\in G$. Its *order* is $|G|$.

A *subgroup* of $G$ is a subset $H$ of $G$ that contains $1$ and that contains $gh$ and $g^{-1}$ for all $g,h\in H$. Then $H$ is a group
with the same operation. We write $H\leq G$. A subgroup $H$ with $H\neq G$ is called *proper*, and the subgroup $\{1\}$ is called
*trivial*.
:::

The identity is unique, since $e=ee'=e'$ for two identities $e$ and $e'$. The inverse of $g$ is unique, since $h=h(gk)=(hg)k=k$ for two
inverses $h$ and $k$ of $g$. In particular $(gh)^{-1}=h^{-1}g^{-1}$ and $(g^{-1})^{-1}=g$.

:::{prf:proposition} Criteria for subgroups
:label: prop-subgroup-criterion

Let $G$ be a group.

1. A subset $H$ of $G$ is a subgroup if and only if it is not empty and $gh^{-1}\in H$ for all $g,h\in H$.
1. A finite nonempty subset $H$ of $G$ is a subgroup if $gh\in H$ for all $g,h\in H$.
1. The intersection of a nonempty family of subgroups of $G$ is a subgroup of $G$.
1. The union of two subgroups $H$ and $K$ of $G$ is a subgroup if and only if $H\subseteq K$ or $K\subseteq H$.
:::

:::{prf:proof}
(1) A subgroup has these properties. Conversely, let $H$ have them. Choose $h\in H$. Then $1=hh^{-1}\in H$. Hence $g^{-1}=1g^{-1}\in H$ for
all $g\in H$, and $gh=g(h^{-1})^{-1}\in H$ for all $g,h\in H$.

(2) Let $h\in H$. The map $x\mapsto hx$ from $H$ to $H$ is injective, because $hx=hy$ implies $x=h^{-1}hx=h^{-1}hy=y$. Since $H$ is finite, the
map is surjective by {prf:ref}`prop-one-sided-inverses-of-maps`(4). So there is $x\in H$ with $hx=h$, and this means that $x=1$. So
$1\in H$, and there is $y\in H$ with $hy=1$, that is, $h^{-1}=y\in H$.

(3) The identity lies in all subgroups of the family. If $g$ and $h$ lie in all of them, then so does $gh^{-1}$. Now use (1).

(4) If one of the two subgroups contains the other, then the union is the larger one. Otherwise there are $h\in H\setminus K$ and
$k\in K\setminus H$. If $hk\in H$, then $k=h^{-1}(hk)\in H$, and if $hk\in K$, then $h=(hk)k^{-1}\in K$. Both are false, so $hk\notin H\cup K$,
and $H\cup K$ is not a subgroup.
:::

Item (2) fails for infinite subsets: the set $\mathbb{N}$ is closed under addition, but it is not a subgroup of the additive group
$\mathbb{Z}$.

:::{prf:proposition} Generated subgroups and products of subgroups
:label: prop-generated-subgroup

Let $G$ be a group.

1. Let $S\subseteq G$. The intersection $\langle S\rangle$ of all subgroups of $G$ that contain $S$ is the least subgroup of $G$ that
   contains $S$. Its elements are $1$ and the products $s_1s_2\cdots s_n$ with $n\geq1$ and $s_i\in S\cup S^{-1}$ for all $i$.
1. Let $H$ and $K$ be subgroups of $G$. The set $HK$ is a subgroup if and only if $HK=KH$. Then $HK=\langle H\cup K\rangle$.
:::

:::{prf:proof}
(1) The family of subgroups that contain $S$ is not empty, because it contains $G$. So $\langle S\rangle$ is a subgroup by
{prf:ref}`prop-subgroup-criterion`(3), and it is contained in every subgroup that contains $S$. Let $W$ be the set of $1$ and all products
$s_1\cdots s_n$ as in the statement. It contains $1$ and $S$, the product of two elements of $W$ is in $W$, and
$(s_1\cdots s_n)^{-1}=s_n^{-1}\cdots s_1^{-1}\in W$. So $W$ is a subgroup that contains $S$, and $\langle S\rangle\subseteq W$. Every subgroup that
contains $S$ contains the inverses of the elements of $S$ and all products of these elements. So $W\subseteq\langle S\rangle$.

(2) If $HK$ is a subgroup, then $HK=(HK)^{-1}=K^{-1}H^{-1}=KH$. Conversely, let $HK=KH$. Then $1\in HK$, $(HK)(HK)=H(KH)K=H(HK)K=HK$, and
$(HK)^{-1}=K^{-1}H^{-1}=KH=HK$. So $HK$ is a subgroup. It contains $H$ and $K$, and every subgroup that contains $H$ and $K$ contains $HK$.
:::

If $\langle S\rangle=G$, then $S$ is a generating set of $G$ in the sense of {prf:ref}`def-generating-set`. The empty set generates
the trivial subgroup.

:::{prf:definition} Homomorphism, kernel, isomorphism
:label: def-group-homomorphism

Let $G$ and $H$ be groups. A *homomorphism* from $G$ to $H$ is a map $\varphi\colon G\to H$ with
$\varphi(gg')=\varphi(g)\varphi(g')$ for all $g,g'\in G$. Its *kernel* is $\ker\varphi=\{g\in G:\varphi(g)=1\}$, and its image is
$\varphi(G)$. An *isomorphism* is a bijective homomorphism. The groups $G$ and $H$ are *isomorphic*, written $G\cong H$, if there is
an isomorphism from $G$ to $H$. An *automorphism* of $G$ is an isomorphism from $G$ to $G$.
:::

For example, the determinant is a homomorphism from the group of invertible real $n\times n$ matrices to the multiplicative group of nonzero
real numbers, and its kernel is the group of matrices with determinant $1$. The map $x\mapsto e^x$ is an isomorphism from the additive group of
real numbers to the multiplicative group of positive real numbers.

:::{prf:proposition} Basic properties of homomorphisms
:label: prop-homomorphism-properties

Let $\varphi\colon G\to H$ be a homomorphism of groups.

1. We have $\varphi(1)=1$ and $\varphi(g^{-1})=\varphi(g)^{-1}$ for all $g\in G$.
1. If $\psi\colon H\to K$ is a homomorphism, then so is $\psi\circ\varphi$. If $\varphi$ is an isomorphism, then so is $\varphi^{-1}$.
1. The image of a subgroup of $G$ is a subgroup of $H$. The preimage of a subgroup of $H$ is a subgroup of $G$ that contains $\ker\varphi$. In
   particular $\varphi(G)$ and $\ker\varphi$ are subgroups.
1. For $g,g'\in G$ we have $\varphi(g)=\varphi(g')$ if and only if $g^{-1}g'\in\ker\varphi$. So $\varphi$ is injective if and only if
   $\ker\varphi=\{1\}$.
:::

:::{prf:proof}
(1) From $\varphi(1)=\varphi(1\cdot1)=\varphi(1)\varphi(1)$ we obtain $1=\varphi(1)$ after multiplication by $\varphi(1)^{-1}$. Then
$\varphi(g)\varphi(g^{-1})=\varphi(1)=1$, and so $\varphi(g^{-1})=\varphi(g)^{-1}$.

(2) We have $\psi(\varphi(gg'))=\psi(\varphi(g)\varphi(g'))=\psi(\varphi(g))\psi(\varphi(g'))$. Let $\varphi$ be bijective, and let
$h=\varphi(g)$ and $h'=\varphi(g')$. Then $hh'=\varphi(gg')$, and so $\varphi^{-1}(hh')=gg'=\varphi^{-1}(h)\varphi^{-1}(h')$.

(3) Let $U\leq G$. Then $1=\varphi(1)\in\varphi(U)$, and for $u,u'\in U$ we have $\varphi(u)\varphi(u')=\varphi(uu')\in\varphi(U)$ and
$\varphi(u)^{-1}=\varphi(u^{-1})\in\varphi(U)$. Let $V\leq H$. If $\varphi(g)=1$, then $\varphi(g)\in V$. If $\varphi(g)$ and $\varphi(g')$ lie in
$V$, then so do $\varphi(gg')=\varphi(g)\varphi(g')$ and $\varphi(g^{-1})=\varphi(g)^{-1}$. The last claim is the case $U=G$ and the case
$V=\{1\}$.

(4) By (1), $\varphi(g^{-1}g')=\varphi(g)^{-1}\varphi(g')$, and this is $1$ if and only if $\varphi(g)=\varphi(g')$. If
$\ker\varphi=\{1\}$, then $\varphi(g)=\varphi(g')$ implies $g^{-1}g'=1$, that is, $g=g'$. If $\varphi$ is injective, then $1$ is the only element
with the image $1$.
:::

:::{prf:proposition} Cosets and index
:label: prop-cosets

Let $H$ be a subgroup of a group $G$. A *left coset* of $H$ is a set $gH$ with $g\in G$, and a *right coset* of $H$ is a set $Hg$. The
set of left cosets is denoted by $G/H$, and the *index* of $H$ in $G$ is $[G:H]=|G/H|$.

1. The relation on $G$ with $g\sim g'$ if and only if $g^{-1}g'\in H$ is an equivalence relation, and its classes are the left cosets of $H$.
   So $G/H$ is a partition of $G$, and $gH=g'H$ if and only if $g^{-1}g'\in H$, if and only if $g'\in gH$.
1. For every $g\in G$ the map $h\mapsto gh$ is a bijection from $H$ to $gH$. So all left cosets have $|H|$ elements.
1. The map $gH\mapsto Hg^{-1}$ is a bijection from the set of left cosets to the set of right cosets. So there are $[G:H]$ right cosets.
:::

:::{prf:proof}
(1) We have $g^{-1}g=1\in H$. If $g^{-1}g'\in H$, then $g'^{-1}g=(g^{-1}g')^{-1}\in H$. If also $g'^{-1}g''\in H$, then
$g^{-1}g''=(g^{-1}g')(g'^{-1}g'')\in H$. So $\sim$ is an equivalence relation. The class of $g$ consists of the elements $g'$ for which
$h=g^{-1}g'$ is in $H$, that is, of the elements $g'=gh$ with $h\in H$. So it is $gH$. The other claims are
{prf:ref}`thm-equivalence-relations-partitions`(1).

(2) This map is surjective by the definition of $gH$, and its inverse is $x\mapsto g^{-1}x$.

(3) We have $(gH)^{-1}=H^{-1}g^{-1}=Hg^{-1}$. So the map $A\mapsto A^{-1}$ on the subsets of $G$, which is its own inverse, sends left cosets to
right cosets and right cosets to left cosets.
:::

By (1) and (2), $|G|=[G:H]\,|H|$ for a finite group $G$. This is Lagrange's theorem. {prf:ref}`thm-lagrange` also contains its
form for infinite groups and the formula $[G:K]=[G:H][H:K]$ for subgroups $K\leq H\leq G$.

:::{prf:definition} Normal subgroup
:label: def-normal-subgroup

A subgroup $N$ of a group $G$ is *normal* if $gng^{-1}\in N$ for all $g\in G$ and $n\in N$. We write $N\trianglelefteq G$.
:::

The subgroups $\{1\}$ and $G$ of $G$ are normal. In a commutative group all subgroups are normal. The centre of a group and all its subgroups are
normal, because $gzg^{-1}=z$ for an element $z$ that commutes with every element.

:::{prf:proposition} Conditions for normality
:label: prop-normal-subgroups

Let $G$ be a group.

1. For a subgroup $N$ of $G$ the following conditions are equivalent: $N$ is normal; $gNg^{-1}=N$ for all $g\in G$; $gN=Ng$ for all
   $g\in G$; every left coset of $N$ is also a right coset of $N$.
1. Every subgroup $N$ of $G$ with $[G:N]=2$ is normal, and $g^2\in N$ for all $g\in G$.
1. Let $N$ be a normal subgroup and $H$ a subgroup of $G$. Then $HN=NH$, and this is a subgroup. If $H$ is also normal, then $HN$ and $H\cap N$ are
   normal.
1. Let $\varphi\colon G\to G'$ be a homomorphism of groups. The preimage of a normal subgroup of $G'$ is a normal subgroup of $G$. In
   particular $\ker\varphi$ is normal. If $\varphi$ is surjective, then the image of a normal subgroup of $G$ is normal in $G'$.
:::

:::{prf:proof}
(1) Let $N$ be normal. Then $gNg^{-1}\subseteq N$ for all $g\in G$. With $g^{-1}$ in place of $g$ this says $g^{-1}Ng\subseteq N$, and so
$N=g(g^{-1}Ng)g^{-1}\subseteq gNg^{-1}$. Hence $gNg^{-1}=N$, and multiplication by $g$ on the right gives $gN=Ng$. Then every left coset is a right
coset. Finally, suppose that this is the case, and let $g\in G$. The left coset $gN$ is a right coset that contains $g$, so it is $Ng$, because
the right cosets form a partition of $G$. So $gng^{-1}\in Ngg^{-1}=N$ for all $n\in N$.

(2) By {prf:ref}`prop-cosets` there are two left cosets and two right cosets, and both sets of cosets are partitions of $G$. One of the
cosets is $N$, and so the other one is $G\setminus N$ on both sides. So $N$ is normal by (1). If $g\notin N$ and $g^2\notin N$, then $g$ and
$g^2$ lie in the same left coset $G\setminus N$, and so $g=g^{-1}g^2\in N$, a contradiction. If $g\in N$, then $g^2\in N$.

(3) By (1), $hN=Nh$ for all $h\in H$, and so $HN=NH$. This is a subgroup by {prf:ref}`prop-generated-subgroup`(2). If $H$ is normal, then
$ghng^{-1}=(ghg^{-1})(gng^{-1})\in HN$ for all $g\in G$, $h\in H$, and $n\in N$, and $gxg^{-1}\in H\cap N$ for all $x\in H\cap N$.

(4) Preimages and images of subgroups are subgroups by {prf:ref}`prop-homomorphism-properties`(3). Let $M$ be normal in $G'$. If
$\varphi(x)\in M$, then $\varphi(gxg^{-1})=\varphi(g)\varphi(x)\varphi(g)^{-1}\in M$ for all $g\in G$. For $M=\{1\}$ we obtain the kernel. Let
$\varphi$ be surjective, and let $N$ be normal in $G$. Every element of $G'$ has the form $\varphi(g)$, and
$\varphi(g)\varphi(n)\varphi(g)^{-1}=\varphi(gng^{-1})\in\varphi(N)$ for all $n\in N$.
:::

A subgroup whose index is the least prime divisor of the order of a finite group is also normal; see {prf:ref}`cor-smallest-prime-index`.
If $N$ is normal, then by (1) there is no difference between left and right cosets, and we speak of the cosets of $N$.

:::{prf:theorem} Quotient group
:label: thm-quotient-group

Let $N$ be a subgroup of a group $G$, and let $\pi\colon G\to G/N$ be the map with $\pi(g)=gN$.

1. There is an operation on $G/N$ with $(gN)(hN)=ghN$ for all $g,h\in G$ if and only if $N$ is normal. Then $G/N$ is a group with the
   identity $N$, and $\pi$ is a surjective homomorphism with the kernel $N$. This group is the *quotient group* of $G$ by $N$. In
   particular a subgroup of $G$ is normal if and only if it is the kernel of a homomorphism from $G$ to some group.
1. Let $N$ be normal, and let $\varphi\colon G\to H$ be a homomorphism with $N\subseteq\ker\varphi$. There is exactly one homomorphism
   $\overline{\varphi}\colon G/N\to H$ with $\overline{\varphi}\circ\pi=\varphi$. Its image is $\varphi(G)$, and its kernel is
   $\{gN:g\in\ker\varphi\}$. It is injective if and only if $N=\ker\varphi$.
:::

:::{prf:proof}
By {prf:ref}`prop-cosets`(1), $G/N$ is the quotient set of $G$ by the equivalence relation with $g\sim g'$ if and only if
$g^{-1}g'\in N$.

(1) Suppose that such an operation exists. Let $g\in G$ and $n\in N$. Since $nN=N=1N$, we have $ngN=(nN)(gN)=(1N)(gN)=gN$, and so
$g^{-1}ng\in N$. This holds for all $g\in G$, so $N$ is normal. Conversely, let $N$ be normal. Let $g\sim g'$ and $h\sim h'$, that is, $g'=gn$ and
$h'=hm$ with $n,m\in N$. Then $g'h'=gnhm=gh(h^{-1}nh)m$, and so $gh\sim g'h'$. By {prf:ref}`prop-operations-on-quotient-set` the operation
exists, and $G/N$ is a group with the identity $1N=N$. The equation $(gN)(hN)=ghN$ says that $\pi$ is a homomorphism. It is surjective, and
$\pi(g)=N$ if and only if $g\in N$. So a normal subgroup is a kernel, and kernels are normal by {prf:ref}`prop-normal-subgroups`(4).

(2) If $g\sim g'$, then $g^{-1}g'\in N\subseteq\ker\varphi$, and so $\varphi(g)=\varphi(g')$ by {prf:ref}`prop-homomorphism-properties`(4).
By {prf:ref}`thm-map-factorisation`(2) there is exactly one map $\overline{\varphi}$ with $\overline{\varphi}\circ\pi=\varphi$, and its image
is $\varphi(G)$. It is a homomorphism, because $\overline{\varphi}(gN\,hN)=\varphi(gh)=\varphi(g)\varphi(h)=\overline{\varphi}(gN)\overline{\varphi}(hN)$.
We have $\overline{\varphi}(gN)=1$ if and only if $g\in\ker\varphi$. The set of these cosets contains only $N$ if and only if
$\ker\varphi\subseteq N$. So the last claim follows from {prf:ref}`prop-homomorphism-properties`(4).
:::

:::{prf:theorem} Homomorphism theorem for groups
:label: thm-homomorphism-theorem-groups

Let $\varphi\colon G\to H$ be a homomorphism of groups. Then the map $g\ker\varphi\mapsto\varphi(g)$ is an isomorphism from $G/\ker\varphi$ to
$\varphi(G)$. In particular $[G:\ker\varphi]=|\varphi(G)|$, and if $G$ is finite, then $|G|=|\ker\varphi|\,|\varphi(G)|$.
:::

:::{prf:proof}
The kernel is normal by {prf:ref}`prop-normal-subgroups`(4). By {prf:ref}`thm-quotient-group`(2) with $N=\ker\varphi$ the map is an
injective homomorphism with the image $\varphi(G)$. The last formula holds because $G$ is the disjoint union of $[G:\ker\varphi]$ cosets with
$|\ker\varphi|$ elements, by {prf:ref}`prop-cosets`.
:::

For example, the map $t\mapsto e^{2\pi it}$ is a homomorphism from the additive group $\mathbb{R}$ onto the multiplicative group of complex
numbers of absolute value $1$, and its kernel is $\mathbb{Z}$. So $\mathbb{R}/\mathbb{Z}$ is isomorphic to this group.

:::{prf:theorem} Isomorphism theorems for groups
:label: thm-isomorphism-theorems-groups

Let $G$ be a group.

1. Let $H$ be a subgroup and $N$ a normal subgroup of $G$. Then $N$ is a normal subgroup of $HN$, $H\cap N$ is a normal subgroup of $H$, and
   the map $h(H\cap N)\mapsto hN$ is an isomorphism from $H/(H\cap N)$ to $HN/N$.
1. Let $N$ and $K$ be normal subgroups of $G$ with $N\subseteq K$. Then $K/N$ is a normal subgroup of $G/N$, and the map
   $(gN)(K/N)\mapsto gK$ is an isomorphism from $(G/N)/(K/N)$ to $G/K$.
1. If $H$ and $K$ are finite subgroups of $G$, then $|HK|\,|H\cap K|=|H|\,|K|$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-normal-subgroups`(3), $HN$ is a subgroup. It contains $N$, and $N$ is normal in it because it is normal in $G$. The
map $\varphi\colon H\to HN/N$ with $\varphi(h)=hN$ is a homomorphism. It is surjective, because $hnN=hN$ for $n\in N$. Its kernel is $H\cap N$.
Now use {prf:ref}`thm-homomorphism-theorem-groups`.

(2) By {prf:ref}`thm-quotient-group`(2), applied to the projection $\varphi\colon G\to G/K$, the map $gN\mapsto gK$ from $G/N$ to $G/K$ is a
surjective homomorphism with the kernel $K/N=\{gN:g\in K\}$, which is therefore normal. Now use {prf:ref}`thm-homomorphism-theorem-groups`.

(3) Consider the map $\mu\colon H\times K\to HK$ with $\mu(h,k)=hk$. Fix $h\in H$ and $k\in K$. If $d\in H\cap K$, then
$\mu(hd,d^{-1}k)=hk$. Conversely, let $\mu(h',k')=hk$. Then $d=h^{-1}h'=kk'^{-1}$ lies in $H\cap K$, and $(h',k')=(hd,d^{-1}k)$. Different
elements $d$ give different pairs. So every fibre of $\mu$ has $|H\cap K|$ elements, and $|H|\,|K|=|HK|\,|H\cap K|$.
:::

:::{prf:theorem} Subgroups of a quotient group
:label: thm-correspondence-theorem-groups

Let $N$ be a normal subgroup of a group $G$, and let $\pi\colon G\to G/N$ be the projection. The map $H\mapsto\pi(H)=H/N$ is a bijection from
the set of subgroups of $G$ that contain $N$ to the set of subgroups of $G/N$. Its inverse is $U\mapsto\pi^{-1}(U)$. For subgroups $H$ and $K$ of
$G$ that contain $N$ we have:

1. $H\subseteq K$ if and only if $H/N\subseteq K/N$, and then $[K:H]=[K/N:H/N]$;
1. $H$ is normal in $G$ if and only if $H/N$ is normal in $G/N$.
:::

:::{prf:proof}
Images and preimages of subgroups are subgroups, and $\pi^{-1}(U)$ contains the kernel $N$ of $\pi$, by
{prf:ref}`prop-homomorphism-properties`(3). By {prf:ref}`prop-images-and-preimages`(3),
$\pi(\pi^{-1}(U))=U$, because $\pi$ is surjective. Let $N\leq H\leq G$. Clearly $H\subseteq\pi^{-1}(\pi(H))$. If $\pi(g)=\pi(h)$ with $h\in H$, then
$h^{-1}g\in N\subseteq H$, and so $g\in H$. Hence $\pi^{-1}(\pi(H))=H$, and the two maps are inverse to each other.

(1) Images and preimages preserve inclusions. Let $H\subseteq K$. For $k,k'\in K$ we have $k^{-1}k'\in H$ if and only if
$\pi(k)^{-1}\pi(k')\in\pi(H)$, because $H=\pi^{-1}(\pi(H))$. So $kH\mapsto\pi(k)\pi(H)$ is a well-defined injective map from $K/H$ to
$\pi(K)/\pi(H)$, by {prf:ref}`prop-cosets`(1). It is surjective.

(2) This follows from {prf:ref}`prop-normal-subgroups`(4), applied to $\pi$.
:::

For example, the subgroups of $\mathbb{Z}$ that contain $6\mathbb{Z}$ are $\mathbb{Z}$, $2\mathbb{Z}$, $3\mathbb{Z}$, and $6\mathbb{Z}$, by
{prf:ref}`thm-subgroups-of-cyclic-groups`. So the group $\mathbb{Z}/6\mathbb{Z}$ has exactly four subgroups, of the orders $6$, $3$, $2$, and $1$.

:::{prf:proposition} Direct products
:label: prop-direct-product-of-groups

1. Let $G$ and $H$ be groups. The set $G\times H$ with $(g,h)(g',h')=(gg',hh')$ is a group, the *direct product* of $G$ and $H$. The
   subsets $G\times\{1\}$ and $\{1\}\times H$ are normal subgroups, and $(G\times H)/(G\times\{1\})\cong H$.
1. Let $M$ and $N$ be normal subgroups of a group $G$ with $M\cap N=\{1\}$. Then $mn=nm$ for all $m\in M$ and $n\in N$, and the map
   $(m,n)\mapsto mn$ is an isomorphism from $M\times N$ to the subgroup $MN$ of $G$. In particular $G\cong M\times N$ if also $MN=G$.
:::

:::{prf:proof}
(1) The conditions for a group hold in each coordinate, with the identity $(1,1)$ and the inverse $(g^{-1},h^{-1})$ of $(g,h)$. The maps
$(g,h)\mapsto h$ and $(g,h)\mapsto g$ are surjective homomorphisms with the kernels $G\times\{1\}$ and $\{1\}\times H$. So the claims follow from
{prf:ref}`prop-normal-subgroups`(4) and {prf:ref}`thm-homomorphism-theorem-groups`.

(2) The element $mnm^{-1}n^{-1}$ lies in $N$, because it is the product of $mnm^{-1}$ and $n^{-1}$. It also lies in $M$, because it is
the product of $m$ and $nm^{-1}n^{-1}$. So it is $1$, that is, $mn=nm$. Hence
$(mn)(m'n')=(mm')(nn')$ for $m,m'\in M$ and $n,n'\in N$, and the map is a homomorphism. Its image is $MN$, which is a subgroup by
{prf:ref}`prop-normal-subgroups`(3). If $mn=1$, then $m=n^{-1}\in M\cap N$, and so $m=n=1$. So the map is injective by
{prf:ref}`prop-homomorphism-properties`(4).
:::

If only one of the two subgroups is normal, then one obtains a semidirect product; see {prf:ref}`def-semidirect-product`.

:::{prf:corollary} Largest commutative quotient
:label: cor-largest-commutative-quotient

Let $G'$ be the commutator subgroup of a group $G$, which is generated by the elements $ghg^{-1}h^{-1}$ with $g,h\in G$. Then $G/G'$ is
commutative. For every homomorphism $\varphi$ from $G$ to a commutative group $A$ there is exactly one homomorphism
$\overline{\varphi}\colon G/G'\to A$ with $\varphi(g)=\overline{\varphi}(gG')$ for all $g\in G$.
:::

:::{prf:proof}
By {prf:ref}`prop-derived-series`(2), a quotient $G/N$ is commutative if and only if $G'\subseteq N$. So $G/G'$ is commutative. The group
$G/\ker\varphi$ is isomorphic to the subgroup $\varphi(G)$ of $A$ by {prf:ref}`thm-homomorphism-theorem-groups`, so it is commutative. Hence
$G'\subseteq\ker\varphi$, and the claim follows from {prf:ref}`thm-quotient-group`(2).
:::

For example, the commutator subgroup of $S_n$ is the alternating group $A_n$, by {prf:ref}`prop-alternating-generators`(3), and for
$n\geq2$ it has index $2$. So for $n\geq2$ a homomorphism from $S_n$ to a commutative group $A$ has the form
$\sigma\mapsto a^{(1-\operatorname{sgn}\sigma)/2}$ with an element $a\in A$ such that $a^2=1$.

:::{prf:example} The subgroups of $S_3$
:label: ex-subgroups-of-symmetric-group-three

1. The order of a subgroup of $S_3$ divides $6$ by {prf:ref}`thm-lagrange`(1). A subgroup of order $2$ consists of $1$ and an element
   $g\neq1$ with $g^2=1$. So there are three of them, $\{1,(1\,2)\}$, $\{1,(1\,3)\}$, and $\{1,(2\,3)\}$. In a subgroup of order $3$ the order of
   every element divides $3$ by {prf:ref}`thm-lagrange`(3), so there is no transposition in it. Hence $A_3=\{1,(1\,2\,3),(1\,3\,2)\}$ is the
   only one. Together with $\{1\}$ and $S_3$ there are six subgroups.
1. The subgroup $A_3$ has index $2$, so it is normal. It is the kernel of the sign, and so $S_3/A_3\cong\{1,-1\}$. The subgroup
   $\{1,(1\,2)\}$ is not normal, because $(1\,3)(1\,2)(1\,3)^{-1}=(2\,3)$. In the same way the other two subgroups of order $2$ are not normal.
1. Let $H=\{1,(1\,2)\}$ and $K=\{1,(1\,3)\}$. The elements of $HK$ are $1$, $(1\,2)$, $(1\,3)$, and $(1\,3\,2)$. Their number is $4=2\cdot2$, in agreement with
   {prf:ref}`thm-isomorphism-theorems-groups`(3). The set $HK$ is not a subgroup, because $4$ does not divide $6$. And $KH$ is different from $HK$,
   since it contains $(1\,3)(1\,2)=(1\,2\,3)$.
:::

:::{prf:example} Normality is not transitive
:label: ex-normality-not-transitive

In the group $S_4$ of all permutations of $\{1,2,3,4\}$ let
$$
V=\{1,(1\,2)(3\,4),(1\,3)(2\,4),(1\,4)(2\,3)\}\qquad\text{and}\qquad W=\{1,(1\,2)(3\,4)\}.
$$
Each of the three elements $x\neq1$ of $V$ satisfies $x^2=1$, and the product of two different ones is the third. For example,
$(1\,2)(3\,4)$ followed by $(1\,3)(2\,4)$ sends $1$ to $4$, $2$ to $3$, $3$ to $2$, and $4$ to $1$. So $V$ is a commutative subgroup, and $W$ is a
normal subgroup of $V$.

The three elements $x\neq1$ of $V$ are the permutations with $x^2=1$ that move all four numbers. For $\sigma\in S_4$ the permutation
$\sigma x\sigma^{-1}$ has the same two properties. So $V$ is normal in $S_4$. But $W$ is not normal in $S_4$, because for $\sigma=(1\,3)$ the
permutation $\sigma(1\,2)(3\,4)\sigma^{-1}$ sends $3$ to $2$ and is equal to $(1\,4)(2\,3)$. So $W$ is normal in $V$, and $V$ is normal in
$S_4$, but $W$ is not normal in $S_4$.

The inclusion of $W$ in $S_4$ also shows that the image of a normal subgroup under a homomorphism that is not surjective need not be normal:
$W$ is normal in $W$.
:::

% history

In 1845 Cauchy studied the group that is generated by given permutations of a finite set (p. 290
of {cite}`Cauchy1845`). He arranged all permutations of the set in a table whose rows are the
cosets of such a group, and concluded that its order divides the number of all permutations (§IV,
pp. 352–354 of {cite}`Cauchy1845Proprietes`). Jordan's treatise of 1870 has the same table for a
subgroup of any finite permutation group (no. 39 of {cite}`Jordan1870`). It also contains the
normal subgroups, without a name of their own (nos. 35 and 54 of {cite}`Jordan1870`). And it
already distinguishes the homomorphisms of permutation groups that are injective from those that
are not, under the names *isomorphisme holoédrique* and *isomorphisme mériédrique* (no. 67 of
{cite}`Jordan1870`).

Burnside's book of 1897, which treats finite groups, contains the partition of a group into
cosets, the normal subgroups under the name of self-conjugate sub-groups, and the theorem that the
elements with the same image under a homomorphism form the cosets of a normal subgroup (§§22–28 of
{cite}`Burnside1897`). For the quotient group and its notation Burnside refers to Hölder's paper
of 1889 on the reduction of algebraic equations to chains of equations (§29 of
{cite}`Burnside1897`; {cite}`Hoelder1889`).

Noether emphasised the importance of the theorem that a homomorphic image is a quotient, and the
theorem is often named after her (p. 163 of {cite}`Rotman2015`). The numbering of the isomorphism
theorems is not the same in all books. The results of this page are in the textbooks of Artin
(Chapter 2 of {cite}`Artin2011`), Bourbaki (Chapter I, §4 of {cite}`Bourbaki1970Algebre`),
Hungerford (Chapter I of {cite}`Hungerford1980`), Lang (Chapter I of {cite}`Lang2002`), Robinson
(Chapter 1 of {cite}`Robinson1996`), and Rotman (Chapter A-4 of {cite}`Rotman2015`).

% formalisation-note

Most results of this page are in Mathlib, in some cases in a more general form. The files on quotient groups and the isomorphism theorems are by
Kevin Buzzard and Patrick Massot, the file on cosets is by Mitchell Rowett and Kim Morrison, and the file on the index of a subgroup is by Thomas
Browning. In Mathlib the order of a group and the index of a subgroup are natural numbers, which are $0$ in the infinite case.

The formula for the number of elements of $HK$ in {prf:ref}`thm-isomorphism-theorems-groups`(3), the list of the subgroups of $S_3$ in
{prf:ref}`ex-subgroups-of-symmetric-group-three`, the normality of $V$ in {prf:ref}`ex-normality-not-transitive`, and the last sentence of
{prf:ref}`prop-direct-product-of-groups`(2) are in Tau Ceti, by the Tau Ceti contributors. The criterion $HK=KH$ of
{prf:ref}`prop-generated-subgroup`(2) was not found in Mathlib or in Tau Ceti.
