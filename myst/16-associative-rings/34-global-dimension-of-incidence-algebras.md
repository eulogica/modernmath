(sec-global-dimension-of-incidence-algebras)=
# Global dimension of incidence algebras


The global dimension of the incidence algebra of a finite partially ordered set over a field can be computed from the reduced homology of
the open intervals of the set. It depends only on the set and on the characteristic of the field.

For example, the incidence algebra of a chain with $n\geq2$ elements is isomorphic to the algebra of the upper triangular $n\times n$
matrices, and its global dimension is $1$. The open interval between two neighbours in the chain is empty, and the empty set has reduced
homology in degree $-1$. All other open intervals of the chain have a least element, so that their reduced homology is zero. The incidence
algebra of the set of all subsets of a set with $n\geq1$ elements has the global dimension $n$. In this case the set of the nonempty proper
subsets has the reduced homology of a sphere of dimension $n-2$.

This page contains, as its main results, the computation of the groups $\mathrm{Ext}^n$ and $\mathrm{Tor}_n$ between the simple modules of
an incidence algebra ({prf:ref}`thm-ext-between-simple-modules-of-an-incidence-algebra`); the formula for the global dimension
({prf:ref}`thm-global-dimension-of-an-incidence-algebra`); the theorem that the global dimension of the incidence algebra of the left class
of a transfer system on a finite lattice does not increase if the transfer system is enlarged
({prf:ref}`cor-global-dimension-and-transfer-systems`); and a finite group for which the subgroups and the conjugacy classes of subgroups
give incidence algebras of different global dimensions ({prf:ref}`prop-subgroups-of-an-affine-group`).

It also contains the classification of the simple modules ({prf:ref}`def-simple-modules-of-an-incidence-algebra` and
{prf:ref}`prop-simple-modules-of-an-incidence-algebra`); the Möbius function as an Euler characteristic of Ext groups
({prf:ref}`cor-moebius-function-and-ext`); bounds, and characterisations of the global dimensions $0$ and $1$
({prf:ref}`prop-bounds-for-the-global-dimension-of-an-incidence-algebra`); the case of finite distributive lattices
({prf:ref}`prop-incidence-algebra-of-a-finite-distributive-lattice`), with chains, sets of subsets, and sets of divisors
({prf:ref}`ex-global-dimensions-of-incidence-algebras`); a set whose incidence algebra has a smaller global dimension than that of a subset
({prf:ref}`ex-global-dimension-and-subsets`); incidence algebras whose global dimension depends on the characteristic
({prf:ref}`ex-global-dimension-and-characteristic`); an example with transfer systems ({prf:ref}`ex-global-dimension-and-transfer-systems`);
and the partially ordered set of the conjugacy classes of subgroups of a finite group ({prf:ref}`def-conjugacy-classes-of-subgroups`).

**Conventions.** Let $k$ be a field, and let $P$ be a finite partially ordered set. The incidence algebra $I(P,k)$ is that of
{prf:ref}`def-incidence-algebra`, with the product $(fg)(a,b)=\sum_{a\leq c\leq b}f(a,c)g(c,b)$. For elements $a$ and $b$ of $P$ let

$$
[a,b]=\{c\in P:a\leq c\leq b\}\qquad\text{and}\qquad(a,b)=\{c\in P:a<c<b\}
$$

be the closed and the open interval. We say that $b$ *covers* $a$ if $a<b$ and $(a,b)=\varnothing$. Subsets of $P$ carry the induced order.
The reduced homology $\widetilde H_n(X;k)$ of a partially ordered set $X$ is that of
{prf:ref}`def-reduced-homology-of-a-partially-ordered-set`. It is zero for $n<-1$, and $\widetilde H_{-1}(X;k)$ is $k$ if $X=\varnothing$,
and it is zero otherwise.

The global dimension $\operatorname{gldim}A$ of a ring $A$ is the right global dimension of {prf:ref}`def-global-dimension-of-a-ring`, and
the left global dimension of $A$ is $\operatorname{gldim}A^{\mathrm{op}}$. If $P$ is empty, then $I(P,k)$ is the zero ring, and its global
dimension is $-\infty$.

(sec-simple-modules-of-incidence-algebras)=
## Simple modules and their extensions

:::{prf:definition} The modules $S_a$ and $S_a'$
:label: def-simple-modules-of-an-incidence-algebra

Let $k$ be a field, let $P$ be a finite partially ordered set, and let $a\in P$. The map $I(P,k)\to k$, $f\mapsto f(a,a)$, is a homomorphism
of rings, since $(fg)(a,a)=f(a,a)g(a,a)$. By means of this homomorphism the vector space $k$ becomes a left $I(P,k)$-module $S_a$ and a
right $I(P,k)$-module $S_a'$. So $f\in I(P,k)$ acts on both as the multiplication by $f(a,a)$.
:::

:::{prf:proposition} Simple modules and radical
:label: prop-simple-modules-of-an-incidence-algebra

Let $k$ be a field, let $P$ be a finite partially ordered set, and let $N$ be the set of all $f\in I(P,k)$ with $f(a,a)=0$ for all $a\in P$.

1. The set $N$ is the Jacobson radical of $I(P,k)$. The map $f\mapsto(f(a,a))_{a\in P}$ induces an isomorphism of $I(P,k)/N$ with the ring
   $k^P$ of all functions $P\to k$. If $m\geq1$ is an integer such that every chain of $P$ has at most $m$ elements, then $N^m=0$.
1. The left modules $S_a$ for $a\in P$ are simple, and every simple left $I(P,k)$-module is isomorphic to $S_a$ for exactly one $a\in P$.
   The right modules $S_a'$ for $a\in P$ are simple, and every simple right $I(P,k)$-module is isomorphic to $S_a'$ for exactly one $a\in
   P$.
1. In {prf:ref}`ex-category-algebras`(2) the left $I(P,k)$-modules correspond to the contravariant functors from $P$ to the category of
   vector spaces over $k$, and the right $I(P,k)$-modules to the covariant ones. The functors that belong to $S_a$ and to $S_a'$ have the
   value $k$ at $a$ and the value $0$ at all other elements of $P$.
:::

:::{prf:proof}
For $a\leq b$ let $E_{ab}\in I(P,k)$ be the function with the value $1$ at $(a,b)$ and the value $0$ at all other pairs. We write
$E_a=E_{aa}$. The elements $E_a$ are orthogonal idempotents whose sum is the unit element.

(1) The map $f\mapsto(f(a,a))_a$ is a surjective homomorphism of rings from $I(P,k)$ to $k^P$ with the kernel $N$. So $N$ is an ideal, and
$I(P,k)/N\cong k^P$. Let $f_1,\dots,f_m\in N$. Then $(f_1\cdots f_m)(a,b)$ is the sum of the products $f_1(c_0,c_1)f_2(c_1,c_2)\cdots
f_m(c_{m-1},c_m)$ over all sequences $a=c_0\leq c_1\leq\dots\leq c_m=b$. Such a product is zero unless $c_0<c_1<\dots<c_m$, and then $P$ has
a chain with $m+1$ elements. So $N^m=0$ for the numbers $m$ of the assertion.

By {prf:ref}`ex-category-algebras`(2) there is an isomorphism of $I(P,k)$ with the category algebra $k(P^{\mathrm{op}})$ that carries $N$ to
the span of the morphisms that are not identities. In a partially ordered set these are the noninvertible morphisms, and all automorphism
groups are trivial. By {prf:ref}`ex-ei-categories` and {prf:ref}`prop-radical-of-an-ei-category-algebra`(3) this span is the Jacobson
radical of $k(P^{\mathrm{op}})$.

(2) The modules $S_a$ and $S_a'$ are simple, because they have dimension $1$ over $k$. If $a\neq b$, then $S_a$ and $S_b$ are not
isomorphic, since $E_a$ acts as the identity on $S_a$ and as zero on $S_b$. Let $M$ be a simple left $I(P,k)$-module. The submodule $NM$ is
$0$ or $M$. If it were $M$, then $M=N^mM$ for all $m\geq1$, and $M=0$ by (1). So $NM=0$. For $f\in I(P,k)$ and $a\in P$ the elements
$fE_a-f(a,a)E_a$ and $E_af-f(a,a)E_a$ belong to $N$. So $E_aM$ is a submodule on which $f$ acts as the multiplication by $f(a,a)$, and $M$
is the direct sum of these submodules. Since $M$ is simple, $M=E_aM$ for one $a\in P$. Then every linear subspace of $M$ is a submodule. So
$M$ has dimension $1$, and $M\cong S_a$. The proof for right modules is the same.

(3) By {prf:ref}`thm-modules-over-category-algebras`, the functor that belongs to a left $I(P,k)$-module $M$ has the value $E_bM$ at $b\in
P$, because the identity of $b$ corresponds to $E_b$. The element $E_b$ acts on $S_a$ as the multiplication by $E_b(a,a)$, which is $1$ for
$a=b$ and $0$ for $a\neq b$. The same argument applies to right modules.
:::

:::{prf:theorem} Extensions between simple modules
:label: thm-ext-between-simple-modules-of-an-incidence-algebra

Let $k$ be a field, let $P$ be a finite partially ordered set, let $A=I(P,k)$, let $a,b\in P$, let $(a,b)=\{c\in P:a<c<b\}$, and let
$n\geq0$. The field $k$ is contained in the centre of $A$, so the groups $\mathrm{Tor}^A_n$ and $\mathrm{Ext}_A^n$ are vector spaces over
$k$.

1. If $a<b$, then there are isomorphisms of vector spaces

   $$
     \begin{gathered}
     \mathrm{Tor}^A_n(S_a',S_b)\cong\widetilde H_{n-2}((a,b);k),\\
     \mathrm{Ext}_A^n(S_b,S_a)\cong\mathrm{Hom}_k\bigl(\widetilde H_{n-2}((a,b);k),k\bigr).
     \end{gathered}
   $$
1. If $a=b$, then both groups are isomorphic to $k$ for $n=0$, and they are zero for $n\geq1$. If $a\not\leq b$, then both groups are zero
   for all $n\geq0$.
1. The vector space $\mathrm{Ext}_A^1(S_b,S_a)$ has dimension $1$ if $b$ covers $a$, that is, if $a<b$ and $(a,b)=\varnothing$, and it is
   zero otherwise.
:::

:::{prf:proof}
Let $B=kP$ be the category algebra of $P$. By {prf:ref}`ex-category-algebras`(2) its basis consists of the pairs $(a,b)$ with $a\leq b$, its
product is given by $(b,c)(a,b)=(a,c)$, and there is an isomorphism $B\cong A^{\mathrm{op}}$ that maps $(a,b)$ to the function with the
value $1$ at $(a,b)$ and the value $0$ at all other pairs. So a left $A$-module is the same as a right $B$-module, and a right $A$-module is
the same as a left $B$-module. Let $e_a=(a,a)$, let $S$ be the span of the elements $e_a$ with $a\in P$, and let $R$ be the span of the
elements $(a,b)$ with $a<b$. The category $P$ is an EI category with trivial automorphism groups ({prf:ref}`ex-ei-categories`). By
{prf:ref}`prop-radical-of-an-ei-category-algebra` the ring $S$ is a semisimple subring of $B$, $R$ is an ideal, and $B=S\oplus R$. We regard
$S=B/R$ as a right and as a left $B$-module. The right $B$-module $e_aS=ke_a$ is the left $A$-module $S_a$, and the left $B$-module
$Se_a=ke_a$ is the right $A$-module $S_a'$.

*A projective resolution.* Let $K_\bullet$ be the relative bar resolution of the right $B$-module $S$, with $K_n=R^{\otimes n}\otimes_SB$
and $R^{\otimes0}=S$. It consists of projective modules by {prf:ref}`prop-relative-bar-resolution`(3). The multiplication of the first
factor from the left by an element of $S$ is an endomorphism of the right $B$-module $K_n$. It commutes with the differentials
{eq}`eq-relative-bar-differential` and with the augmentation $K_0=B\to S$. The endomorphisms that belong to the elements $e_b$ are
orthogonal idempotents with the sum $1$. So the resolution is the direct sum of the complexes $e_bK_\bullet\to e_bS$, and $e_bK_\bullet$ is
a projective resolution of $e_bS$.

*The groups $\mathrm{Tor}$ over $B$.* By {prf:ref}`prop-relative-bar-resolution`(2) the complex $K_\bullet\otimes_BS$ is isomorphic to the
relative bar complex $C$ with $C_n=R^{\otimes n}$. The isomorphism maps $x_1\otimes\cdots\otimes x_n\otimes x\otimes s$ to
$x_1\otimes\cdots\otimes x_n\varepsilon(x)s$, where $\varepsilon\colon B\to S$ is the projection with the kernel $R$. So it respects the
multiplication by elements of $S$ from the left and from the right. It follows that $e_bK_\bullet\otimes_BSe_a\cong e_bCe_a$ and

$$
\mathrm{Tor}_n^B(e_bS,Se_a)\cong H_n(e_bCe_a).
$$

Let $n\geq1$. By {prf:ref}`prop-strings-and-tensor-powers`(1) the elements

$$
(x_{n-1},x_n)\otimes\cdots\otimes(x_1,x_2)\otimes(x_0,x_1)\qquad\text{with }x_0<x_1<\dots<x_n\text{ in }P
$$

form a basis of $R^{\otimes n}$, because the only isomorphisms of the category $P$ are the identities. The multiplication by $e_b$ from the
left and by $e_a$ from the right fixes such an element if $x_0=a$ and $x_n=b$, and maps it to zero otherwise. So $e_bC_ne_a$ is zero unless
$a<b$. Moreover $e_bC_0e_a=e_bSe_a$ is $k$ if $a=b$, and it is zero otherwise. This shows that $\mathrm{Tor}^B_n(e_bS,Se_a)$ is $k$ for
$a=b$ and $n=0$, and that it is zero if $a=b$ and $n\geq1$, and also if $a\not\leq b$.

Let $a<b$, and let $f\colon a\to b$ be the morphism $(a,b)$ of the category $P$. The string of morphisms that belongs to $x_0<\dots<x_n$ has
the composite $f$ if and only if $x_0=a$ and $x_n=b$. So, by {prf:ref}`thm-homology-of-an-ei-category-algebra`(1), the complex $e_bCe_a$ is
isomorphic to the complex $C(f;k)$ of the strings with the composite $f$. By {prf:ref}`ex-factorisations-in-ei-categories`(1) the partially
ordered set $F(f)$ of the proper factorisations of $f$ is isomorphic to the open interval $(a,b)=\{c\in P:a<c<b\}$. Every morphism of $P$ is
a monomorphism, so {prf:ref}`thm-factorisations-and-reduced-homology`(2) shows that

$$
\mathrm{Tor}_n^B(e_bS,Se_a)\cong H_n(C(f;k))\cong\widetilde H_{n-2}((a,b);k)\qquad\text{for }n\geq1 .
$$

For $n=0$ all three groups are zero.

*The groups over $A$.* Let $Q=e_bK_\bullet$. This is a projective resolution of the left $A$-module $S_b$. By
{prf:ref}`thm-balance-of-tor`(1) and {prf:ref}`prop-tensor-product-over-an-associative-ring`(7),

$$
\mathrm{Tor}_n^A(S_a',S_b)\cong H_n(S_a'\otimes_AQ)\cong H_n(Q\otimes_BSe_a)=\mathrm{Tor}^B_n(e_bS,Se_a).
$$

This proves the assertions on $\mathrm{Tor}$.

The dual space $\mathrm{Hom}_k(Se_a,k)$ is a right $B$-module with $(\varphi x)(y)=\varphi(xy)$ for $x\in B$ and $y\in Se_a$. It has
dimension $1$, the ideal $R$ annihilates it, $e_a$ acts on it as the identity, and $e_c$ acts as zero for $c\neq a$. So it is isomorphic to
$S_a$. For every right $B$-module $M$ there is an isomorphism

$$
\mathrm{Hom}_B(M,\mathrm{Hom}_k(Se_a,k))\to\mathrm{Hom}_k(M\otimes_BSe_a,k),\qquad\varphi\mapsto\bigl(x\otimes y\mapsto\varphi(x)(y)\bigr),
$$

because $k$ is contained in the centre of $B$ and, by {prf:ref}`prop-tensor-product-over-an-associative-ring`(1), both sides correspond to
the maps $\beta\colon M\times Se_a\to k$ that are $k$-linear in each variable and satisfy $\beta(xz,y)=\beta(x,zy)$ for all $z\in B$. It is
natural in $M$. Hence the cochain complex $\mathrm{Hom}_A(Q,S_a)$ is isomorphic to $\mathrm{Hom}_k(Q\otimes_BSe_a,k)$, and by
{prf:ref}`thm-universal-coefficients`(2)

$$
\mathrm{Ext}_A^n(S_b,S_a)\cong\mathrm{Hom}_k\bigl(H_n(Q\otimes_BSe_a),k\bigr)=\mathrm{Hom}_k\bigl(\mathrm{Tor}_n^B(e_bS,Se_a),k\bigr).
$$

This proves (1) and (2).

(3) By (2) the group $\mathrm{Ext}^1_A(S_b,S_a)$ is zero unless $a<b$. For $a<b$ it is the dual space of $\widetilde H_{-1}((a,b);k)$. By
{prf:ref}`prop-reduced-homology-in-low-degrees`(1) this is not zero if and only if $(a,b)=\varnothing$, and it is $k$ in this case.
:::

A left module over $I(P^{\mathrm{op}},k)$ is the same as a right module over $I(P,k)$, and the simple module that belongs to $a\in
P^{\mathrm{op}}$ is $S_a'$. So the theorem also describes the groups $\mathrm{Ext}^n$ of right $I(P,k)$-modules: for $a<b$ the group
$\mathrm{Ext}^n(S_a',S_b')$ is the dual space of $\widetilde H_{n-2}((a,b);k)$, because an open interval and the same set with the opposite
order have isomorphic reduced homology ({prf:ref}`prop-reduced-homology-of-the-opposite-order`).

:::{prf:corollary} The Möbius function as an Euler characteristic
:label: cor-moebius-function-and-ext

Let $k$ be a field, let $P$ be a finite partially ordered set with the Möbius function $\mu$, and let $A=I(P,k)$. For all $a,b\in P$ the
vector spaces $\mathrm{Ext}_A^n(S_b,S_a)$ are finite-dimensional, only finitely many of them are different from zero, and

$$
\sum_{n\geq0}(-1)^n\dim_k\mathrm{Ext}_A^n(S_b,S_a)=\mu(a,b).
$$
:::

:::{prf:proof}
If $a=b$, then both sides are $1$, and if $a\not\leq b$, then both sides are $0$, by
{prf:ref}`thm-ext-between-simple-modules-of-an-incidence-algebra`(2). Let $a<b$. The augmented chain complex of the finite set $(a,b)$
consists of finite-dimensional vector spaces, and only finitely many of them are not zero. By
{prf:ref}`thm-ext-between-simple-modules-of-an-incidence-algebra`(1) the left side of the equation is

$$
\sum_{n\geq1}(-1)^n\dim_k\widetilde H_{n-2}((a,b);k)=\sum_{j\geq-1}(-1)^j\dim_k\widetilde H_j((a,b);k).
$$

This is the reduced Euler characteristic of $(a,b)$ by {prf:ref}`prop-reduced-euler-characteristic`(1), and it is $\mu(a,b)$ by part (2) of
the same proposition.
:::

(sec-formula-for-the-global-dimension-of-an-incidence-algebra)=
## The global dimension

:::{prf:theorem} Global dimension of an incidence algebra
:label: thm-global-dimension-of-an-incidence-algebra

Let $P$ be a nonempty finite partially ordered set, and let $k$ be a field.

1. The right and the left global dimension of $I(P,k)$ are both equal to the largest element of the set

   $$
     \{0\}\cup\{n\geq1:\widetilde H_{n-2}((a,b);k)\neq0\text{ for some }a<b\text{ in }P\},
   $$

   where $(a,b)=\{c\in P:a<c<b\}$.
1. Let $A=I(P,k)$. Then $\operatorname{gldim}A$ is the greatest integer $n\geq0$ such that there are elements $a$ and $b$ of $P$ with
   $\mathrm{Ext}^n_A(S_b,S_a)\neq0$.
1. We have $\operatorname{gldim}I(P^{\mathrm{op}},k)=\operatorname{gldim}I(P,k)$, where $P^{\mathrm{op}}$ is the set $P$ with the opposite
   order. If $k'$ is a field with the same characteristic as $k$, then $\operatorname{gldim}I(P,k')=\operatorname{gldim}I(P,k)$.
:::

:::{prf:proof}
(1) By {prf:ref}`ex-category-algebras`(2) the algebra $I(P,k)$ is isomorphic to the opposite algebra of $kP$. So its right global dimension
is the left global dimension of $kP$, and its left global dimension is the right global dimension of $kP$. A partially ordered set is an EI
category with trivial automorphism groups ({prf:ref}`ex-ei-categories`), so these numbers are equal by
{prf:ref}`cor-finite-global-dimension-of-ei-category-algebras`(3). The formula is {prf:ref}`ex-factorisations-in-ei-categories`(1).

(2) For $n\geq1$, {prf:ref}`thm-ext-between-simple-modules-of-an-incidence-algebra` shows that $\mathrm{Ext}^n_A(S_b,S_a)\neq0$ if and only
if $a<b$ and $\widetilde H_{n-2}((a,b);k)\neq0$. For $n=0$ the group is not zero if $a=b$. So the assertion follows from (1).

(3) By {prf:ref}`ex-category-algebras`(2), applied to $P^{\mathrm{op}}$, the algebra $I(P^{\mathrm{op}},k)$ is isomorphic to $kP$, and hence
to the opposite algebra of $I(P,k)$. So the first equation follows from (1). The second one is
{prf:ref}`cor-finite-global-dimension-of-ei-category-algebras`(3), since $\operatorname{gldim}I(P,k)=\operatorname{gldim}kP$.
:::

:::{prf:proposition} Bounds and small values
:label: prop-bounds-for-the-global-dimension-of-an-incidence-algebra

Let $P$ be a nonempty finite partially ordered set, let $\ell+1$ be the greatest number of elements of a chain of $P$, and let $k$ be a
field.

1. We have $\operatorname{gldim}I(P,k)\leq\ell$.
1. We have $\operatorname{gldim}I(P,k)=0$ if and only if no two different elements of $P$ are comparable.
1. We have $\operatorname{gldim}I(P,k)\leq1$ if and only if the interval $[a,b]=\{c\in P:a\leq c\leq b\}$ is a chain for all $a<b$ in $P$.
1. Let $Q$ be a nonempty subset of $P$ such that $a,b\in Q$ and $a<c<b$ imply $c\in Q$. Then
   $\operatorname{gldim}I(Q,k)\leq\operatorname{gldim}I(P,k)$. Moreover $\operatorname{gldim}I(P,k)$ is the greatest of the numbers
   $\operatorname{gldim}I([a,b],k)$ with $a\leq b$ in $P$.
1. Suppose that $P$ is the disjoint union of nonempty subsets $P_1,\dots,P_r$ such that no element of $P_i$ is comparable with an element of
   $P_j$ if $i\neq j$. Then $\operatorname{gldim}I(P,k)$ is the greatest of the numbers $\operatorname{gldim}I(P_i,k)$.
:::

:::{prf:proof}
We use the formula of {prf:ref}`thm-global-dimension-of-an-incidence-algebra`(1).

(1) Let $a<b$, and let $n$ be an integer with $\widetilde H_{n-2}((a,b);k)\neq0$. A chain of $(a,b)$ together with $a$ and $b$ is a chain of
$P$. So the chains of $(a,b)$ have at most $\ell-1$ elements, and $n-2\leq\ell-2$ by {prf:ref}`prop-reduced-homology-in-low-degrees`(3).

(2) If no two different elements are comparable, then there are no pairs $a<b$, and the global dimension is $0$. Otherwise there are $a<b$
such that $[a,b]$ has the least possible number of elements. Then $(a,b)=\varnothing$, since for $c\in(a,b)$ the interval $[a,c]$ would have
fewer elements. So $\widetilde H_{-1}((a,b);k)\neq0$, and the global dimension is at least $1$.

(3) Suppose that all intervals $[a,b]$ with $a<b$ are chains. Then every open interval is empty or a nonempty finite chain. A nonempty
finite chain has a least element, and its reduced homology is zero by {prf:ref}`cor-reduced-homology-of-a-cone`(1). So only $n=1$ can occur
in the formula.

Conversely, suppose that there are pairs $a<b$ such that $[a,b]$ is not a chain, and choose one for which $[a,b]$ has the least possible
number of elements. Then $(a,b)$ is not empty, and for every $c\in(a,b)$ the intervals $[a,c]$ and $[c,b]$ are chains. Let $m_1,\dots,m_r$
be the minimal elements of $(a,b)$, and let $U_i=\{c\in(a,b):m_i\leq c\}$. Every element of the finite set $(a,b)$ belongs to some $U_i$. If
$c\in U_i\cap U_j$, then $m_i$ and $m_j$ belong to the chain $[a,c]$, so they are comparable, and $i=j$ because both are minimal. If $c\in
U_i$ and $c'\in U_j$ with $c\leq c'$, then $c'\in U_i$, and $i=j$. So $(a,b)$ is the disjoint union of the sets $U_1,\dots,U_r$, and
elements of different sets are not comparable. If $r=1$, then $(a,b)=U_1$ is contained in the chain $[m_1,b]$, and $[a,b]$ is a chain, which
is a contradiction. So $r\geq2$, and $(a,b)$ has at least two components. By {prf:ref}`prop-reduced-homology-in-low-degrees`(2) we have
$\widetilde H_0((a,b);k)\neq0$, and the global dimension is at least $2$.

(4) For $a<b$ in $Q$ the open interval from $a$ to $b$ in $Q$ is the open interval $(a,b)$ of $P$. This proves the first assertion, and it
applies to $Q=[a,b]$ for $a\leq b$. Let $n=\operatorname{gldim}I(P,k)$. If $n=0$, then $\operatorname{gldim}I([a,a],k)=0=n$ for every $a\in
P$. If $n\geq1$, then $\widetilde H_{n-2}((a,b);k)\neq0$ for some $a<b$, and $\operatorname{gldim}I([a,b],k)\geq n$.

(5) The subsets $P_i$ satisfy the condition in (4). So the global dimension for $P_i$ is at most that for $P$. By (4) there are $a\leq b$ in
$P$ with $\operatorname{gldim}I([a,b],k)=\operatorname{gldim}I(P,k)$. The set $[a,b]$ is contained in one of the sets $P_i$, and there it is
the closed interval from $a$ to $b$. So $\operatorname{gldim}I(P_i,k)\geq\operatorname{gldim}I(P,k)$ by (4) for $P_i$.
:::

So part (3) describes the finite partially ordered sets for which the category of $I(P,k)$-modules is hereditary in the sense of
{prf:ref}`def-global-dimension` (compare also {prf:ref}`thm-hereditary-categories`). The condition that a subset contains the elements of
$P$ between its elements cannot be omitted in part (4), as {prf:ref}`ex-global-dimension-and-subsets` shows.

(sec-examples-of-global-dimensions-of-incidence-algebras)=
## Distributive lattices and further examples

:::{prf:proposition} Distributive lattices
:label: prop-incidence-algebra-of-a-finite-distributive-lattice

Let $L$ be a nonempty finite distributive lattice, and let $k$ be a field.

1. Let $a<b$ in $L$, and let $a_1,\dots,a_r$ be the elements of $[a,b]$ that cover $a$, that is, the minimal elements of $\{c\in L:a<c\leq
   b\}$. Let $(a,b)=\{c\in L:a<c<b\}$. If $a_1\vee\dots\vee a_r=b$, then $\widetilde H_n((a,b);k)$ is $k$ for $n=r-2$, and it is zero for
   $n\neq r-2$. If $a_1\vee\dots\vee a_r\neq b$, then $\widetilde H_n((a,b);k)=0$ for all $n$.
1. For $a\in L$ let $s(a)$ be the number of the elements of $L$ that cover $a$, that is, of the minimal elements of $\{c\in L:a<c\}$. Then
   $\operatorname{gldim}I(L,k)$ is the greatest of the numbers $s(a)$. It is also the greatest number of elements of $L$ that are covered by
   one element of $L$. In particular, it does not depend on the field $k$.
:::

:::{prf:proof}
(1) Since $[a,b]$ is finite and $a<b$, for every $c$ with $a<c\leq b$ there is an $i$ with $a_i\leq c$. In particular $r\geq1$. Let
$j=a_1\vee\dots\vee a_r$. Then $a<j\leq b$.

Suppose that $j\neq b$. Then $j\in(a,b)$. For $c\in(a,b)$ there is an $i$ with $a_i\leq c$, and so $a<a_i\leq c\wedge j\leq j<b$. Hence
$h(c)=c\wedge j$ defines a monotone map $h\colon(a,b)\to(a,b)$ with $h(c)\leq c$ and $h(c)\leq j$ for all $c$. By
{prf:ref}`cor-reduced-homology-of-a-cone`(2) the reduced homology of $(a,b)$ is zero in all degrees.

Suppose that $j=b$. For a subset $T$ of $\{1,\dots,r\}$ let $a_T$ be the join of $a$ and the elements $a_i$ with $i\in T$. If $i\neq t$,
then $a_i\wedge a_t=a$: it is an element of $[a,a_i]=\{a,a_i\}$, and it is not $a_i$, because $a<a_i\leq a_t$ would imply that $a_i=a_t$.
Since $L$ is distributive, $a_i\wedge a_T$ is the join of $a$ and the elements $a_i\wedge a_t$ with $t\in T$. So it is $a_i$ if $i\in T$,
and it is $a$ if $i\notin T$. Hence $a_i\leq a_T$ if and only if $i\in T$. This implies that $a_T\leq a_{T'}$ if and only if $T\subseteq
T'$. Moreover, every $c\in[a,b]$ has the form $a_T$. Indeed, $c=c\wedge b$ is the join of $a$ and the elements $c\wedge a_i$ with $1\leq
i\leq r$, and $c\wedge a_i$ is $a$ or $a_i$, because it belongs to $[a,a_i]$. So $T\mapsto a_T$ is an isomorphism from the set of all
subsets of $\{1,\dots,r\}$, ordered by inclusion, to $[a,b]$. It carries the nonempty subsets that are different from $\{1,\dots,r\}$ to
$(a,b)$, and the assertion follows from {prf:ref}`ex-reduced-homology-of-partially-ordered-sets`(2).

(2) By (1) and {prf:ref}`thm-global-dimension-of-an-incidence-algebra`(1) the global dimension is the largest element of the set that
contains $0$ and those numbers $r\geq1$ for which there are $a<b$ such that exactly $r$ elements of $[a,b]$ cover $a$ and $b$ is their join.
Let $s$ be the greatest of the numbers $s(a)$ with $a\in L$. Every number $r$ in the set is at most $s$. If $s\geq1$, let $a$ be an element
with $s(a)=s$, and let $b$ be the join of the elements that cover $a$. Then $[a,b]$ contains all the elements that cover $a$, and $s$
belongs to the set. So the global dimension is $s$.

The lattice $L^{\mathrm{op}}$ is distributive as well ({prf:ref}`def-lattice`), and
$\operatorname{gldim}I(L^{\mathrm{op}},k)=\operatorname{gldim}I(L,k)$ by {prf:ref}`thm-global-dimension-of-an-incidence-algebra`(3). The
elements that cover $a$ in $L^{\mathrm{op}}$ are the elements that are covered by $a$ in $L$. This proves the second description.
:::

:::{prf:example} Chains, subsets, and divisors
:label: ex-global-dimensions-of-incidence-algebras

Let $k$ be a field.

1. If $P$ is a finite chain with at least two elements, then $\operatorname{gldim}I(P,k)=1$.
1. If $P$ is the set of all subsets of a set with $n$ elements, ordered by inclusion, then $\operatorname{gldim}I(P,k)=n$.
1. Let $N$ be a positive integer, and let $P$ be the set of the positive divisors of $N$, ordered by divisibility. Then
   $\operatorname{gldim}I(P,k)$ is the number of the prime numbers that divide $N$. The set of the subgroups of a cyclic group of order $N$,
   ordered by inclusion, is isomorphic to $P$.
:::

:::{prf:proof}
We use {prf:ref}`prop-incidence-algebra-of-a-finite-distributive-lattice`(2).

(1) A chain is a distributive lattice with the minimum as meet and the maximum as join. Every element except the greatest one is covered by
exactly one element.

(2) The subsets form a distributive lattice with the intersection as meet and the union as join. A subset $U$ is covered by the sets
$U\cup\{x\}$ with $x\notin U$. Their number is the number of the elements $x\notin U$. It is at most $n$, and it is $n$ for $U=\varnothing$.

(3) Let $p_1,\dots,p_s$ be the prime numbers that divide $N$. We write a divisor of $N$ as $p_1^{i_1}\cdots p_s^{i_s}$. Divisibility is the
comparison of the exponents, so $P$ is a lattice whose meet and join are given by the minimum and the maximum of each exponent. It is
distributive, because chains are. A divisor $d$ is covered by the numbers $dp$, where $p$ is a prime number that divides $N/d$. There are at
most $s$ such numbers, and there are $s$ of them for $d=1$.

Let $C$ be a cyclic group of order $N$, and let $x$ be a generator. If $d$ divides $N$, then $U_d=\{y\in C:y^d=1\}$ is the subgroup
generated by $x^{N/d}$, and it has $d$ elements. By {prf:ref}`thm-lagrange` the order $d$ of a subgroup $U$ of $C$ divides $N$, and $y^d=1$
for all $y\in U$. So $U\subseteq U_d$, and $U=U_d$, because both have $d$ elements. Moreover $U_d\subseteq U_{d'}$ if and only if $d$
divides $d'$.
:::

:::{prf:example} A subset with a larger global dimension
:label: ex-global-dimension-and-subsets

Let $P$ be the partially ordered set with the seven elements $0,a,b,m,c,d,1$ and the order that is generated by

$$
0<a<m,\qquad0<b<m,\qquad m<c<1,\qquad m<d<1 .
$$

For every field $k$ we have $\operatorname{gldim}I(P,k)=2$ and $\operatorname{gldim}I(P\setminus\{m\},k)=3$.
:::

:::{prf:proof}
Every element of $P$ is comparable with $m$. Let $x<y$ be elements of $P$ with $(x,y)\neq\varnothing$. If $m\in(x,y)$, then $h(z)=m$ for
$z\leq m$ and $h(z)=z$ for $z\geq m$ defines a monotone map $h\colon(x,y)\to(x,y)$ with $z\leq h(z)$ and $m\leq h(z)$ for all $z$. So the
reduced homology of $(x,y)$ is zero by {prf:ref}`cor-reduced-homology-of-a-cone`(2). If $m\notin(x,y)$, then $y\leq m$ or $m\leq x$, and the
only such nonempty intervals are $(0,m)=\{a,b\}$ and $(m,1)=\{c,d\}$. By {prf:ref}`prop-reduced-homology-in-low-degrees` the reduced
homology of a set with two elements that are not comparable is $k$ in degree $0$, and it is zero in all other degrees. So the global
dimension is $2$ by {prf:ref}`thm-global-dimension-of-an-incidence-algebra`(1).

In $P\setminus\{m\}$ the open interval from $0$ to $1$ is the set $\{a,b,c,d\}$ with the four relations $a<c$, $a<d$, $b<c$, and $b<d$. It
has one component. By {prf:ref}`prop-reduced-euler-characteristic`(3) the dimension of its reduced homology in degree $1$ is $4-4+1=1$. So
the global dimension is at least $3$. It is at most $3$ by {prf:ref}`prop-bounds-for-the-global-dimension-of-an-incidence-algebra`(1),
because the chains of $P\setminus\{m\}$ have at most four elements.
:::

:::{prf:example} Dependence on the characteristic
:label: ex-global-dimension-and-characteristic

Let $m\geq1$ be an integer. Let $C$ be the set of the four elements $p_0$, $p_1$, $r_0$, $r_1$ with the order in which $p_i<r_j$ for all
$i,j\in\{0,1\}$ and there are no other relations between different elements. Let $D$ be the set of the $4m$ elements $x_i$ and $y_i$ with
$i\in\mathbb{Z}/2m$, with the order in which the relations between different elements are $x_i<y_i$ and $x_{i+1}<y_i$ for all $i$. For
$i\in\mathbb{Z}/2m$ let $\bar\imath\in\{0,1\}$ be the class of $i$ modulo $2$, and let

$$
f\colon D\to C,\qquad f(x_i)=p_{\bar\imath},\qquad f(y_i)=r_{\bar\imath} .
$$

Let $X_m$ be the disjoint union of $C$, $D$, and a set $\{t\}$ with one element. Its order extends the orders of $C$ and $D$. In addition
$t<d$ for all $d\in D$, and, for $c\in C$ and $d\in D$, $c<d$ if and only if $c\leq f(d)$. There are no other relations. Finally, let $P_m$
be the set $X_m$ with an additional least element $0$ and an additional greatest element $1$. It has $4m+7$ elements. For a field $k$ we
have

$$
\operatorname{gldim}I(P_m,k)=\begin{cases}4&\text{if the characteristic of $k$ divides $m$ and is not $0$},\\3&\text{otherwise}.\end{cases}
$$
:::

:::{prf:proof}
The map $f$ is monotone, because $f(x_{i+1})=p_{\overline{i+1}}<r_{\bar\imath}=f(y_i)$. So the relation on $X_m$ is transitive: for $c'\leq
c$ in $C$ and $d\leq d'$ in $D$ the relation $c\leq f(d)$ implies $c'\leq f(d')$, and $t<d\leq d'$ implies $t<d'$. It is antisymmetric,
since no element of $D$ is less than an element of $C\cup\{t\}$. Hence $X_m$ is a partially ordered set.

*Chains.* We assign the number $0$ to $p_0$, $p_1$, and $t$, the number $1$ to $r_0$, $r_1$, and all $x_i$, and the number $2$ to all $y_i$.
If $c<x_i$ with $c\in C$, then $c=p_{\bar\imath}$. So the number increases strictly along the order of $X_m$. Hence the chains of $X_m$ have
at most three elements, and those of $P_m$ have at most five elements. By
{prf:ref}`prop-bounds-for-the-global-dimension-of-an-incidence-algebra`(1) the global dimension is at most $4$.

*The homology of $C$ and $D$.* The chains with two elements of $D$ are the chains $(x_i<y_i)$ and $(x_{i+1}<y_i)$ for $i\in\mathbb{Z}/2m$.
They are $4m$ different chains, since $x_{i+1}\neq x_i$. There are no chains with three elements, so $\widetilde H_1(D;k)$ is the space of
the cycles of degree $1$. We have $\partial(x<y)=(y)-(x)$. Let $z=\sum_i\bigl(\alpha_i(x_i<y_i)+\beta_i(x_{i+1}<y_i)\bigr)$ with
coefficients in $k$. The coefficient of $(y_i)$ in $\partial z$ is $\alpha_i+\beta_i$, and that of $(x_i)$ is $-\alpha_i-\beta_{i-1}$. So
$z$ is a cycle if and only if $\beta_i=-\alpha_i$ and $\alpha_i=\alpha_{i-1}$ for all $i$. Hence $\widetilde H_1(D;k)=kz_D$ has dimension
$1$, where

$$
z_D=\sum_{i\in\mathbb{Z}/2m}\bigl((x_i<y_i)-(x_{i+1}<y_i)\bigr).
$$

The set $C$ is this set for $m=1$, with $p_i$ and $r_i$ in the place of $x_i$ and $y_i$. So $\widetilde H_1(C;k)=kz_C$ with
$z_C=\sum_{i\in\mathbb{Z}/2}\bigl((p_i<r_i)-(p_{i+1}<r_i)\bigr)$. Every class modulo $2$ contains $m$ elements of $\mathbb{Z}/2m$. So the
homomorphism $f_*\colon\widetilde H_1(D;k)\to\widetilde H_1(C;k)$ of {prf:ref}`prop-monotone-maps-and-reduced-homology` maps $z_D$ to
$mz_C$.

*The homology of $X_m$.* Let $Y=X_m\setminus\{t\}=C\cup D$, and let $\rho\colon Y\to C$ be the map with $\rho(c)=c$ for $c\in C$ and
$\rho(d)=f(d)$ for $d\in D$. It is monotone, and $\rho(y)\leq y$ for all $y\in Y$. By {prf:ref}`prop-comparable-monotone-maps`(2) it induces
isomorphisms $\widetilde H_n(Y;k)\to\widetilde H_n(C;k)$. In particular $\widetilde H_2(Y;k)=0$, by
{prf:ref}`prop-reduced-homology-in-low-degrees`(3). The element $t$ is minimal in $X_m$, and the elements $y$ with $y>t$ form the set $D$.
So {prf:ref}`prop-deletion-of-a-minimal-element`(1) gives an exact sequence

$$
0=\widetilde H_2(Y;k)\to\widetilde H_2(X_m;k)\to\widetilde H_1(D;k)\to\widetilde H_1(Y;k),
$$

whose last homomorphism is induced by the inclusion. Its composite with the isomorphism $\rho_*\colon\widetilde H_1(Y;k)\to\widetilde
H_1(C;k)$ is $f_*$. Hence $\widetilde H_2(X_m;k)$ is isomorphic to the kernel of $f_*$. It is not zero if and only if $m\cdot1=0$ in $k$.

*The global dimension.* The open interval $(t,1)$ of $P_m$ is $D$, and $\widetilde H_1(D;k)\neq0$. By
{prf:ref}`thm-global-dimension-of-an-incidence-algebra`(1) the global dimension is $3$ or $4$, and it is $4$ if and only if $\widetilde
H_2((u,v);k)\neq0$ for some $u<v$ in $P_m$. In this case $(u,v)$ contains a chain with three elements, by
{prf:ref}`prop-reduced-homology-in-low-degrees`(3). If $u\neq0$ or $v\neq1$, then this chain together with $u$ or with $v$ is a chain of
$X_m$ with four elements, which is impossible. So $u=0$, $v=1$, and $(u,v)=X_m$. Therefore the global dimension is $4$ if and only if
$\widetilde H_2(X_m;k)\neq0$, that is, if and only if $m\cdot1=0$ in $k$.
:::

For $m=2$ the set $P_2$ has $15$ elements, and the global dimension of its incidence algebra is $4$ over a field of characteristic $2$ and
$3$ over all other fields.

(sec-transfer-systems-and-global-dimension)=
## Transfer systems

The left class of a transfer system $\mathcal O$ on a finite lattice $P$ is a second partial order $\preceq_{\mathcal O}$ on the set $P$,
and $P_{\ell,\mathcal O}$ denotes the set $P$ with this order ({prf:ref}`prop-left-class-of-a-transfer-system`). If the transfer system
becomes larger, then its left class becomes smaller. The next statement says that then the global dimension of $I(P_{\ell,\mathcal O},k)$
does not increase. This is not true for arbitrary partial orders $\preceq_2$ and $\preceq_1$ on a finite set such that $x\preceq_2y$ implies
$x\preceq_1y$. If all relations between $m$ and the other elements are removed from the order of {prf:ref}`ex-global-dimension-and-subsets`,
then the global dimension increases from $2$ to $3$, by {prf:ref}`prop-bounds-for-the-global-dimension-of-an-incidence-algebra`(5).

:::{prf:corollary} Monotonicity in the transfer system
:label: cor-global-dimension-and-transfer-systems

Let $P$ be a nonempty finite lattice, and let $k$ be a field.

1. If $\mathcal O_1\subseteq\mathcal O_2$ are transfer systems on $P$, then

   $$
     \operatorname{gldim}I(P_{\ell,\mathcal O_2},k)\leq\operatorname{gldim}I(P_{\ell,\mathcal O_1},k).
   $$
1. Let $\mathcal O$ be a transfer system on $P$. Then $\operatorname{gldim}I(P_{\ell,\mathcal O},k)\leq\operatorname{gldim}I(P,k)$. Moreover
   $\operatorname{gldim}I(P_{\ell,\mathcal O},k)=0$ if and only if $\mathcal O$ is the complete transfer system.

In particular this holds for the transfer systems of a finite group $G$, with $P=\operatorname{Sub}(G)$ and $P_{\ell,\mathcal
O}=\operatorname{Sub}_{\ell,\mathcal O}(G)$.
:::

:::{prf:proof}
(1) Let $n=\operatorname{gldim}I(P_{\ell,\mathcal O_2},k)$. If $n=0$, then there is nothing to prove, since $P$ is not empty. Let $n\geq1$.
For a transfer system $\mathcal O$ and elements $x\preceq_{\mathcal O}y$ with $x\neq y$, the set $(x,y)_{\mathcal O}$ of
{prf:ref}`prop-intervals-of-the-left-class` is the open interval from $x$ to $y$ in $P_{\ell,\mathcal O}$. By
{prf:ref}`thm-global-dimension-of-an-incidence-algebra`(1) for $P_{\ell,\mathcal O_2}$ there are $x\neq y$ in $P$ with $x\preceq_{\mathcal
O_2}y$ and $\widetilde H_{n-2}((x,y)_{\mathcal O_2};k)\neq0$. By {prf:ref}`lem-enlarging-a-transfer-system` there is an element $w<y$ of $P$
with $w\preceq_{\mathcal O_1}y$ and $\widetilde H_{n-2}((w,y)_{\mathcal O_1};k)\neq0$. So $\operatorname{gldim}I(P_{\ell,\mathcal
O_1},k)\geq n$ by the same theorem for $P_{\ell,\mathcal O_1}$.

(2) The trivial transfer system is contained in $\mathcal O$, and its left class is the order of $P$, by
{prf:ref}`prop-left-class-of-a-transfer-system`(5). So the first assertion is a case of (1). By
{prf:ref}`prop-bounds-for-the-global-dimension-of-an-incidence-algebra`(2) the global dimension of $I(P_{\ell,\mathcal O},k)$ is $0$ if and
only if $\preceq_{\mathcal O}$ is the equality. This holds if and only if $\mathcal O$ is complete, by
{prf:ref}`prop-left-class-of-a-transfer-system`(5).
:::

:::{prf:example} Transfer systems on four elements
:label: ex-global-dimension-and-transfer-systems

Let $P=\{0,a,b,1\}$ be the lattice in which $0<a<1$, $0<b<1$, and $a$ and $b$ are not comparable, and let $k$ be a field. Let $\mathcal O$
be the relation on $P$ that consists of the equality and of the pairs $0\leq_{\mathcal O}a$ and $b\leq_{\mathcal O}1$. This is a transfer
system, and for the trivial transfer system, for $\mathcal O$, and for the complete transfer system the global dimensions of the incidence
algebras of the left classes are $2$, $1$, and $0$. If $p$ and $q$ are different prime numbers, then the lattice of the subgroups of a
cyclic group of order $pq$ is isomorphic to $P$, and all these transfer systems are transfer systems of this group.
:::

:::{prf:proof}
The relation $\mathcal O$ is a partial order. The second condition of {prf:ref}`def-transfer-system-on-a-lattice` has to be checked for the
two pairs of different elements. For $0\leq_{\mathcal O}a$ and $z\leq a$ we have $0\wedge z=0\leq_{\mathcal O}z$, as $z\in\{0,a\}$. For
$b\leq_{\mathcal O}1$ and $z\in P$ the element $b\wedge z$ is $0$ for $z=0$, it is $0$ for $z=a$, and it is $b$ for $z\in\{b,1\}$, and
$0\leq_{\mathcal O}0$, $0\leq_{\mathcal O}a$, $b\leq_{\mathcal O}b$, and $b\leq_{\mathcal O}1$.

By {prf:ref}`prop-left-class-of-a-transfer-system`(2) we have $x\preceq_{\mathcal O}y$ for $x<y$ if and only if there is no $z$ with $x\leq
z<y$ and $z\leq_{\mathcal O}y$. For $(0,a)$ the element $z=0$ violates this condition, and for $(0,1)$ and $(b,1)$ the element $z=b$ does.
The pairs $(0,b)$ and $(a,1)$ satisfy it. So $P_{\ell,\mathcal O}$ is the disjoint union of the two chains $0\prec b$ and $a\prec1$, and its
intervals are chains. By {prf:ref}`prop-bounds-for-the-global-dimension-of-an-incidence-algebra`(2) and (3) the global dimension of its
incidence algebra is $1$. For the trivial transfer system the left class is the order of $P$. This is the order of the subsets of a set with
two elements, and the global dimension is $2$ by {prf:ref}`ex-global-dimensions-of-incidence-algebras`(2). For the complete transfer system
the global dimension is $0$ by {prf:ref}`cor-global-dimension-and-transfer-systems`(2).

The lattice of the subgroups of a cyclic group of order $pq$ is isomorphic to the set of the divisors $1$, $p$, $q$, and $pq$ by
{prf:ref}`ex-global-dimensions-of-incidence-algebras`(3), and this is $P$. In an abelian group every subgroup is only conjugate to itself,
so every transfer system on the lattice of the subgroups is a transfer system of the group.
:::

The inequality in {prf:ref}`cor-global-dimension-and-transfer-systems`(1) can be an equality for different transfer systems. On a chain with
three elements there are five transfer systems ({prf:ref}`ex-transfer-systems-on-three-elements`). In the left class of each of them all
intervals are chains, so that the global dimension is $1$ for the four transfer systems that are not complete.

(sec-incidence-algebras-of-subgroups)=
## Subgroups and conjugacy classes of subgroups

:::{prf:definition} Conjugacy classes of subgroups
:label: def-conjugacy-classes-of-subgroups

Let $G$ be a finite group, and let $\operatorname{Sub}(G)$ be the set of its subgroups, ordered by inclusion. Let $\operatorname{Sub}(G)/G$
be the set of the conjugacy classes $[H]=\{gHg^{-1}:g\in G\}$ of subgroups $H$ of $G$, with the relation

$$
[J]\leq[H]\qquad\text{if and only if}\qquad gJg^{-1}\subseteq H\text{ for some }g\in G.
$$
:::

The relation does not depend on the choice of $J$ and $H$ in their classes, and it is reflexive. If $gJg^{-1}\subseteq H$ and
$hHh^{-1}\subseteq K$, then $(hg)J(hg)^{-1}\subseteq K$. So it is transitive. If $[J]\leq[H]$ and $[H]\leq[J]$, then $J$ and $H$ have the
same number of elements, and an inclusion $gJg^{-1}\subseteq H$ is an equality. So $\operatorname{Sub}(G)/G$ is a partially ordered set, and
$H\mapsto[H]$ is a monotone map from $\operatorname{Sub}(G)$ onto it.

:::{prf:proposition} Subgroups of an affine group
:label: prop-subgroups-of-an-affine-group

Let $\mathbb{F}_8$ be a field with eight elements, and let $G$ be the group of the maps $\mathbb{F}_8\to\mathbb{F}_8$ of the form $x\mapsto
ax+b$ with $a,b\in\mathbb{F}_8$ and $a\neq0$, with the composition of maps. It has the order $56$. For every field $k$ we have

$$
\operatorname{gldim}I(\operatorname{Sub}(G),k)=3\qquad\text{and}\qquad\operatorname{gldim}I(\operatorname{Sub}(G)/G,k)=2 .
$$
:::

:::{prf:proof}
*The group $G$.* The map $\pi\colon G\to\mathbb{F}_8^\times$ that assigns $a$ to $x\mapsto ax+b$ is a surjective homomorphism. Its kernel
$V$ consists of the translations $\tau_v\colon x\mapsto x+v$, and $v\mapsto\tau_v$ is an isomorphism from the additive group of
$\mathbb{F}_8$ to $V$. We regard the subgroups of $V$ as subgroups of $\mathbb{F}_8$. If $g\in G$ and $\pi(g)=a$, then
$g\tau_vg^{-1}=\tau_{av}$. So the conjugation by $g$ maps a subgroup $W$ of $V$ to $aW$. By {prf:ref}`thm-finite-field-order`(1) the
characteristic of $\mathbb{F}_8$ is $2$, and $\mathbb{F}_8$ is a vector space of dimension $3$ over the field $\mathbb{F}_2$. Its subgroups
are its linear subspaces over $\mathbb{F}_2$. The group $\mathbb{F}_8^\times$ has the order $7$, which is a prime number. So by
{prf:ref}`thm-lagrange` it is generated by each of its elements $a\neq1$.

Let $W$ be a subgroup of $V$ with $aW=W$ for some $a\neq1$ in $\mathbb{F}_8^\times$. Then $cW=W$ for all $c\in\mathbb{F}_8^\times$, because
$a$ generates this group. If $W$ contains an element $w\neq0$, then it contains every element $v\neq0$ of $\mathbb{F}_8$, because
$v=(vw^{-1})w$. So $W=0$ or $W=V$.

*The subgroups that are not contained in $V$.* Let $U$ be such a subgroup. The subgroup $\pi(U)$ of $\mathbb{F}_8^\times$ is not trivial, so
$\pi(U)=\mathbb{F}_8^\times$. Choose $g\in U$ with $a=\pi(g)\neq1$. Since $V$ is a normal subgroup, $g(U\cap V)g^{-1}=U\cap V$, and so
$a(U\cap V)=U\cap V$. Hence $U\cap V$ is $0$ or $V$. The order of $U$ is $7\cdot|U\cap V|$, which is $7$ or $56$. So $U$ has the order $7$,
or $U=G$. Conversely, a subgroup of order $7$ is not contained in $V$, whose order is $8$. If $U$ has the order $7$, then its only proper
subgroup is the trivial group $1$, and the only subgroup that contains $U$ properly is $G$.

Since $56=7\cdot8$, the subgroups of order $7$ are the Sylow $7$-subgroups of $G$, by {prf:ref}`thm-sylow-existence`(4). There are such
subgroups, for example the group of the maps $x\mapsto ax$, and any two of them are conjugate by {prf:ref}`thm-sylow-conjugacy`(1).

*The subgroups of $V$.* The space $V$ has $7$ subspaces of dimension $1$, since every nonzero vector spans one of them and different vectors
span different ones. By {prf:ref}`ex-reduced-homology-of-partially-ordered-sets`(3) the number of the subspaces of the dimensions $1$ and
$2$ is $14$, so there are $7$ subspaces of dimension $2$. The group $\mathbb{F}_8^\times$ acts on each of the two sets by $W\mapsto aW$. We
have shown that $aW\neq W$ if $a\neq1$ and $W$ is one of these subspaces. So every orbit has $7$ elements, and each of the two sets is one
orbit. Hence all subgroups of order $2$ of $G$ are conjugate, and so are all subgroups of order $4$, because the subgroups of these orders
are contained in $V$.

*Conjugacy classes.* Let $L\subset E\subset V$ be subspaces of dimension $1$ and $2$, and let $U$ be a subgroup of order $7$. We have shown
that $\operatorname{Sub}(G)/G$ consists of the classes $[1]$, $[L]$, $[E]$, $[V]$, $[U]$, and $[G]$ of subgroups of the orders $1$, $2$,
$4$, $8$, $7$, and $56$. If $[J]\leq[H]$, then the order of $J$ divides that of $H$. So $[U]$ is not comparable with $[L]$, $[E]$, and
$[V]$, and the relations between different elements are those of the two chains

$$
[1]<[L]<[E]<[V]<[G]\qquad\text{and}\qquad[1]<[U]<[G].
$$

Let $x<y$ in $\operatorname{Sub}(G)/G$. If $x\neq[1]$ or $y\neq[G]$, then the open interval $(x,y)$ is empty or a nonempty finite chain, and
its reduced homology is zero in all degrees except possibly $-1$, by {prf:ref}`cor-reduced-homology-of-a-cone`(1). The open interval from
$[1]$ to $[G]$ is the disjoint union of the chain $\{[L],[E],[V]\}$ and the set $\{[U]\}$, without relations between the two sets. So its
reduced homology in degree $0$ is not zero by {prf:ref}`prop-reduced-homology-in-low-degrees`(2), and it is zero in the degrees $n\geq1$ by
{prf:ref}`prop-reduced-homology-of-disjoint-unions` and {prf:ref}`cor-reduced-homology-of-a-cone`(1). By
{prf:ref}`thm-global-dimension-of-an-incidence-algebra`(1) the global dimension of $I(\operatorname{Sub}(G)/G,k)$ is $2$.

*Subgroups.* The open interval $(1,V)$ of $\operatorname{Sub}(G)$ is the set of the subspaces of $V$ of the dimensions $1$ and $2$. By
{prf:ref}`ex-reduced-homology-of-partially-ordered-sets`(3), with $q=2$, the space $\widetilde H_1((1,V);k)$ has the dimension $8$. So the
global dimension of $I(\operatorname{Sub}(G),k)$ is at least $3$. We show that $\widetilde H_n((J,H);k)=0$ for all $n\geq2$ and all
subgroups $J\subsetneq H$ of $G$. By {prf:ref}`thm-global-dimension-of-an-incidence-algebra`(1) this implies that the global dimension is
$3$.

If $H\subseteq V$, then the elements of $(J,H)$ are subspaces $W$ of $V$ with $\dim J<\dim W<\dim H\leq3$. So its chains have at most two
elements, and the claim follows from {prf:ref}`prop-reduced-homology-in-low-degrees`(3). If $H$ has the order $7$, then $J=1$ and
$(J,H)=\varnothing$, and only the degree $-1$ occurs. Otherwise $H=G$. If $J=V$ or if $J$ has the order $7$, then $(J,G)=\varnothing$. If
$J$ is a subgroup of $V$ with $1\neq J\neq V$, then no subgroup of order $7$ contains $J$, so $(J,G)$ is the set of the subgroups $W$ with
$J\subsetneq W\subseteq V$. It has the greatest element $V$, and its reduced homology is zero by
{prf:ref}`cor-reduced-homology-of-a-cone`(1). Finally let $J=1$. Then $(1,G)$ is the disjoint union of the set of the nontrivial subgroups
of $V$ and of the sets $\{U\}$, where $U$ runs through the subgroups of order $7$, and there are no relations between elements of different
sets. The first set has the greatest element $V$, and the others have one element. So the reduced homology of all these sets is zero, and
$\widetilde H_n((1,G);k)=0$ for $n\geq1$ by {prf:ref}`prop-reduced-homology-of-disjoint-unions`.
:::

The group in the proposition is the affine group of the line over $\mathbb{F}_8$ (compare {prf:ref}`thm-affine-group`). So the global
dimension for the conjugacy classes of subgroups can be smaller than that for the subgroups themselves. If the order of a finite group $G$
is invertible in $k$, then the algebra over $k$ of the category of the transitive actions $G/H$ of $G$ has the same global dimension as
$I(\operatorname{Sub}(G),k)$, by {prf:ref}`ex-factorisations-in-ei-categories`(3) and
{prf:ref}`thm-global-dimension-of-an-incidence-algebra`(1). For the group of order $56$ it is $3$ over all fields whose characteristic is
neither $2$ nor $7$. [](#sec-incomplete-mackey-functors) treats Mackey functors, for which the orders of the left classes of transfer
systems are used.

% history

The incidence algebra of a partially ordered set was defined by Ward in 1939 (Section 5, p. 360 of {cite}`WardM1939`), and Rota made it a
tool of combinatorics (Section 3 of {cite}`Rota1964`). This part of the history is described on [](#sec-incidence-algebras). Mitchell
regards it as the ring of a category (Section 7, Example 1, p. 33 of {cite}`Mitchell1972`).

Igusa and Zacharia determine the groups $\mathrm{Ext}^n$ between the simple modules in a paper of 1990 (Proposition 1.1, p. 874, and Theorem
1.2, p. 875 of {cite}`IgusaZacharia1990`). They call their theorem a variation of a theorem of Gerstenhaber and Schack, which identifies the
Hochschild cohomology of an incidence algebra with the simplicial cohomology of the partially ordered set (p. 873 of
{cite}`IgusaZacharia1990`). They note that the theorem can be used to determine the global dimension (p. 873 of {cite}`IgusaZacharia1990`),
and they deduce that the global dimension depends only on the characteristic of the field (Corollary 2.1, p. 875 of
{cite}`IgusaZacharia1990`). They credit to Mitchell the global dimensions of the sets of {prf:ref}`ex-global-dimension-and-characteristic`
(Proposition 2.3, p. 876 of {cite}`IgusaZacharia1990`). The set of {prf:ref}`ex-global-dimension-and-subsets` occurs in their combinatorial
characterisation of the sets with global dimension at most $2$ (Theorem 3.3, pp. 879–880 of {cite}`IgusaZacharia1990`), from which they
derive a result of Anick and Green, that the global dimension is at most $2$ for planar partially ordered sets (Corollary 3.6, p. 881 of
{cite}`IgusaZacharia1990`).

Iyama and Marczinzik prove that the global dimension of the incidence algebra of a finite distributive lattice with at least two elements is
the order dimension of the lattice, that is, the least number of total orders whose intersection is the order of the lattice. Their proof
determines the projective dimensions of the simple modules by minimal projective resolutions. These are the numbers of elements that cover
an element, and by a theorem of Dilworth the greatest of these numbers is the order dimension (Theorem 3.2, Corollary 3.3, and Theorems 3.8
and 3.9 of {cite}`IyamaMarczinzik2022`). The proof on this page uses the homology of the intervals instead. Kim shows that for every finite
lattice the order dimension is an upper bound of the global dimension (Theorem 1, p. 3 of {cite}`Kim2026`), and more generally for finite
partially ordered sets whose closed intervals are lattices (Corollary 1, p. 4 of {cite}`Kim2026`). The same paper gives partially ordered
sets of order dimension $2$ whose incidence algebras have arbitrarily large global dimension (Remark 1, pp. 4–5 of {cite}`Kim2026`).

Barnes, Bohmann, Hill, and Kędziorek study incidence algebras in connection with rational Mackey functors, in a preprint that has not been
refereed. The statements here refer to its version 1 of 4 May 2026, which was the only version in December 2026
{cite:p}`BarnesBohmannHillKedziorek2026`. They show that the global dimension is at most the height of the partially ordered set, that is,
the greatest $n$ for which there is a chain $x_0<x_1<\dots<x_n$ (Lemma 5.5, p. 13 of {cite}`BarnesBohmannHillKedziorek2026`), and that for
the subgroups of a finite abelian group $G$ it is the number of the cyclic factors of prime power order of $G$ (Theorem 6.6, p. 18 of
{cite}`BarnesBohmannHillKedziorek2026`). For certain transfer systems of finite abelian groups, which they call disk-like, they prove that
the global dimension of the category of rational Mackey functors decreases weakly if the transfer system is enlarged (Theorem 7.1, pp. 21–22
of {cite}`BarnesBohmannHillKedziorek2026`). They conjecture that this holds for all transfer systems of all finite groups, with the value
$0$ only for the complete transfer system (Conjecture 8.1, p. 23 of {cite}`BarnesBohmannHillKedziorek2026`). They expect that the incidence
algebras of $\operatorname{Sub}(G)$ and $\operatorname{Sub}(G)/G$ have different global dimensions in general, without knowing an example,
and they conjecture that there is a finite group $G$ for which the global dimensions of the rational incidence algebra of
$\operatorname{Sub}(G)/G$ and of the category of rational coefficient systems, that is, of rational contravariant functors on the transitive
actions of $G$, are different (p. 23 and Conjecture 8.2, p. 23 of {cite}`BarnesBohmannHillKedziorek2026`).

{prf:ref}`cor-global-dimension-and-transfer-systems` and {prf:ref}`prop-subgroups-of-an-affine-group` are results of Lupini, from a preprint
that has not been refereed (Corollary 5.2 and Proposition 6.1 of {cite}`LupiniMackeyFunctors2026`). The preprint contains proofs of the two
conjectures, over all fields in which the order of the group is invertible (Theorems 1.1 and 1.2 of {cite}`LupiniMackeyFunctors2026`). It
shows that the category of Mackey functors for a transfer system has the same global dimension as the incidence algebra of the left class
(Corollary 4.2 of {cite}`LupiniMackeyFunctors2026`). So the first conjecture corresponds to the corollary, and the group in the proposition
is an example for the second one. The preprint also contains the proof of the formula for the global dimension with the relative bar
resolution, for which this page adds the comparison with the groups $\mathrm{Ext}^n$ of Igusa and Zacharia.

% formalisation-note

Mathlib contains incidence algebras, with the zeta function and the Möbius function, in the file
`Mathlib/Combinatorics/Enumerative/IncidenceAlgebra.lean` (by Alex J. Best and Yaël Dillies). Its product agrees with the one on this page.
The global dimension of a ring is defined in Tau Ceti, in the file `TauCeti/RingTheory/GlobalDimension.lean` (by the Tau Ceti contributors),
for left modules. No declarations were found, in Mathlib, in Tau Ceti, or in the PaperFormalizerToolkit, for the simple modules and the
global dimension of an incidence algebra, for reduced homology in degree $-1$ of partially ordered sets, or for transfer systems on
lattices.
