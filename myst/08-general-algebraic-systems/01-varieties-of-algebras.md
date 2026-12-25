(sec-varieties-of-algebras)=
# Varieties of algebras

An algebra is a set with operations, such as a group with its product, its inverse, and its identity element, or a lattice with its two
operations. Many classes of algebras are defined by identities, that is, by equations between terms that hold for all values of the
variables. The groups, for instance, are defined by the identities $(xy)z=x(yz)$, $x1=x$, $1x=x$, $xx^{-1}=1$, and $x^{-1}x=1$. If identities hold in an algebra,
they hold in its subalgebras and its homomorphic images, and if they hold in the algebras of a family, they hold in the product. A class of
algebras that is closed under these three constructions is called a variety. The main theorem of this page is that the varieties are exactly the classes
defined by identities. So no set of identities defines the class of fields among the commutative rings, since the product of two fields is not a field
({prf:ref}`ex-classes-that-are-not-varieties`).

This page contains algebras and the lattice of their congruences ({prf:ref}`def-algebra` and
{prf:ref}`prop-congruence-lattice`); the homomorphism theorem and the isomorphism theorems
({prf:ref}`thm-homomorphism-theorem` and {prf:ref}`thm-isomorphism-theorems-for-algebras`); products, subdirect products, and subdirectly irreducible
algebras, from which all algebras are built ({prf:ref}`def-product-of-algebras`, {prf:ref}`def-subdirect-product`,
{prf:ref}`thm-subdirectly-irreducible-algebras`, and {prf:ref}`thm-subdirect-representation`); the description of the variety that a class
generates ({prf:ref}`thm-variety-generated-by-a-class`); term algebras and free algebras
({prf:ref}`prop-universal-property-of-the-term-algebra` and {prf:ref}`thm-free-algebras`); identities and the theorem that varieties are the
classes defined by identities ({prf:ref}`def-identity` and {prf:ref}`thm-birkhoff-variety-theorem`); and the completeness theorem for
equational logic, by which the identities that follow from given ones are those that can be derived by five rules
({prf:ref}`thm-completeness-of-equational-logic`).

**Conventions.** On this page $L$ is an algebraic language, that is, a first-order language without relation symbols
({prf:ref}`def-first-order-language`). Algebras can be empty, which happens only if $L$ has no constants. An algebra with exactly one element is
called *trivial*, and any two trivial algebras are isomorphic. It is common to require algebras to be nonempty and to exclude products of empty families. The definitions and theorems below change only for the empty algebra and for
these products, which are both allowed here. Classes of algebras are classes in the sense of set theory
([](#sec-zfc-sets)). A homomorphic image of an algebra $A$ is an algebra $B$ for which there is a surjective homomorphism $A\to B$. Any set that
contains no symbol of $L$ can be used as a set of variables, so there are sets of variables of every cardinality ({prf:ref}`def-first-order-term`).

(sec-algebras-and-congruences)=
## Algebras and congruences

:::{prf:definition} Algebra
:label: def-algebra

An *algebra* of type $L$ is an $L$-structure $A$, that is, a set $A$ with an operation $f^A\colon A^n\to A$ for every $n\in\mathbb{N}$ and every $n$-ary function
symbol $f$ of $L$. Its substructures are called *subalgebras*. A congruence $\theta$ of $A$ is regarded as a subset of
$A\times A$: it is an equivalence relation such that $(a_1,b_1),\dots,(a_n,b_n)\in\theta$ implies
$(f^A(a_1,\dots,a_n),f^A(b_1,\dots,b_n))\in\theta$ for every $n\in\mathbb{N}$ and every $n$-ary symbol $f$ of $L$. The class of $a$ is denoted by $a/\theta$ and the quotient algebra by $A/\theta$. The set
$\mathrm{Con}(A)$ of the congruences of $A$ is ordered by inclusion. Its least element is the equality
$\Delta_A=\{(a,a):a\in A\}$, and its greatest element is $\nabla_A=A\times A$.
:::

:::{prf:example} Groups, rings, and modules
:label: ex-groups-and-rings-as-algebras

A group is an algebra of the type with a binary symbol for the product, a unary symbol for the inverse, and a constant for the identity element. Its subalgebras are its
subgroups. For a congruence $\theta$ of a group $G$ the class $N=1/\theta$ is a normal subgroup, and $(a,b)\in\theta$ if and only if
$ab^{-1}\in N$. In this way the congruences of $G$ correspond to the normal subgroups, and the correspondence preserves inclusions in both
directions. In the same way the congruences of a ring correspond to its ideals. The modules over a fixed ring $R$ are algebras of a type with a
unary symbol for the multiplication by each element of $R$, and their congruences correspond to the submodules.
:::

:::{prf:proposition} The lattice of congruences
:label: prop-congruence-lattice

Let $A$ be an algebra.

1. The intersection of a nonempty family of congruences of $A$ is a congruence. So for every $E\subseteq A\times A$ there is a least congruence
   $\Theta(E)$ that contains $E$, and $\mathrm{Con}(A)$ is a complete lattice. The supremum of a family $(\theta_i)_{i\in I}$ is
   $\Theta\bigl(\bigcup_{i\in I}\theta_i\bigr)$.
1. The union of a nonempty family of congruences that is directed by inclusion is a congruence.
1. The supremum of a nonempty family $(\theta_i)_{i\in I}$ of congruences is the set of the pairs $(a,b)$ for which there are $k\in\mathbb{N}$ and elements
   $a=c_0,c_1,\dots,c_k=b$ of $A$ with $(c_{j-1},c_j)\in\bigcup_{i\in I}\theta_i$ for $1\leq j\leq k$.
1. An element $c$ of a complete lattice is *compact* if every set $S$ with $c\leq\sup S$ has a finite subset $S_0$ with
   $c\leq\sup S_0$, and the lattice is *algebraic* if every element is a supremum of compact elements. The lattice $\mathrm{Con}(A)$ is algebraic,
   and its compact elements are the congruences $\Theta(E)$ with $E$ finite.
:::

:::{prf:proof}
(1) The intersection is a congruence by the definition. The set of the congruences that contain $E$ is not empty, since $\nabla_A$ is one of them, and
$\Theta(E)$ is their intersection. The other statements follow.

(2) Finitely many pairs in the union are in one member of the family, and the conditions in the definition of a congruence involve finitely many pairs at a
time.

(3) Let $\varphi$ be the set of the pairs described. It is contained in every congruence that contains all $\theta_i$, it contains all
$\theta_i$, and it is an equivalence relation. Let $f$ be an $n$-ary symbol and $(a_l,b_l)\in\varphi$ for $1\leq l\leq n$. If
$(c,d)\in\theta_i$, then $f^A(b_1,\dots,b_{l-1},c,a_{l+1},\dots,a_n)$ and $f^A(b_1,\dots,b_{l-1},d,a_{l+1},\dots,a_n)$ are related by $\theta_i$,
because $\theta_i$ is reflexive. So if one argument $a_l$ is replaced by $b_l$ along a chain of elements as in the statement, the values of $f^A$ form such a
chain, and by replacing the arguments one after the other it follows that $(f^A(a_1,\dots,a_n),f^A(b_1,\dots,b_n))\in\varphi$.

(4) Let $E$ be finite and $\Theta(E)\leq\sup S$ for a set $S$ of congruences. The suprema of the finite subsets of $S$ form a directed family, and by (2) its
union is a congruence, which is $\sup S$. The finite set $E$ is contained in a member of the family, so $\Theta(E)\leq\sup S_0$ for a finite set
$S_0\subseteq S$. So $\Theta(E)$ is compact. Every congruence $\theta$ is the supremum of the congruences $\Theta(\{(a,b)\})$ with $(a,b)\in\theta$, so the lattice is algebraic. If $\theta$ is compact, it is the
supremum of finitely many of them, and so it is $\Theta(E)$ for a finite set $E$.
:::

:::{prf:theorem} Homomorphism theorem
:label: thm-homomorphism-theorem

Let $h\colon A\to B$ be a homomorphism of algebras. The *kernel* of $h$ is $\ker h=\{(a,a')\in A\times A:h(a)=h(a')\}$.

1. $\ker h$ is a congruence of $A$, and $h(A)$ is a subalgebra of $B$. For $\theta\in\mathrm{Con}(A)$ the kernel of the quotient map $A\to A/\theta$ is $\theta$.
1. If $\theta\in\mathrm{Con}(A)$ and $\theta\subseteq\ker h$, there is exactly one homomorphism $\overline{h}\colon A/\theta\to B$ with
   $\overline{h}(a/\theta)=h(a)$ for all $a\in A$. It is injective if and only if $\theta=\ker h$, and surjective if and only if $h$ is.
1. $A/\ker h$ is isomorphic to $h(A)$. In particular the homomorphic images of $A$ are, up to isomorphism, the quotients of $A$.
:::

:::{prf:proof}
(1) The kernel is an equivalence relation, and it is compatible with the operations because $h$ is a homomorphism. The image is a subalgebra by
{prf:ref}`prop-substructure-lattice`(6). The last statement is clear.

(2) The condition determines $\overline{h}$, and $\overline{h}$ is well defined since $\theta\subseteq\ker h$. It is a homomorphism, because the
quotient map is a surjective homomorphism ({prf:ref}`prop-quotient-structure`) and $h$ is a homomorphism. The equality
$\overline{h}(a/\theta)=\overline{h}(a'/\theta)$ means $(a,a')\in\ker h$, and this gives the statement on injectivity. The images of $h$ and $\overline{h}$ are equal.

(3) By (2) the homomorphism $A/\ker h\to h(A)$ that $h$ induces is bijective, and so it is an isomorphism
({prf:ref}`prop-structure-homomorphisms-basic`(3)).
:::

:::{prf:theorem} Isomorphism theorems
:label: thm-isomorphism-theorems-for-algebras

Let $\theta$ be a congruence of an algebra $A$.

1. For a congruence $\varphi$ of $A$ with $\theta\subseteq\varphi$ the set $\varphi/\theta=\{(a/\theta,b/\theta):(a,b)\in\varphi\}$ is a congruence of $A/\theta$, and
   $(a/\theta)/(\varphi/\theta)\mapsto a/\varphi$ is an isomorphism from $(A/\theta)/(\varphi/\theta)$ to $A/\varphi$.
1. The map $\varphi\mapsto\varphi/\theta$ is an isomorphism of lattices from $\{\varphi\in\mathrm{Con}(A):\theta\subseteq\varphi\}$ to $\mathrm{Con}(A/\theta)$.
1. Let $B$ be a subalgebra of $A$. The set $B^\theta$ of the elements $a\in A$ with $(a,b)\in\theta$ for some $b\in B$ is a subalgebra of $A$ that contains $B$. For a subalgebra $C$ of $A$ let
   $\theta_C=\theta\cap(C\times C)$. This is a congruence of $C$, and $b/\theta_B\mapsto b/\theta_{B^\theta}$ is an isomorphism from $B/\theta_B$ to
   $B^\theta/\theta_{B^\theta}$.
:::

:::{prf:proof}
(1) As $\theta\subseteq\varphi$, the quotient map $A\to A/\varphi$ induces a surjective homomorphism $A/\theta\to A/\varphi$ by {prf:ref}`thm-homomorphism-theorem`(2). Its
kernel is $\varphi/\theta$. Now apply {prf:ref}`thm-homomorphism-theorem`(3).

(2) Let $\varphi$ be a congruence with $\theta\subseteq\varphi$. If $(a/\theta,b/\theta)\in\varphi/\theta$, there is $(a',b')\in\varphi$ with
$(a,a'),(b,b')\in\theta$, and so $(a,b)\in\varphi$. So $(a,b)\in\varphi$ if and only if $(a/\theta,b/\theta)\in\varphi/\theta$. It follows that
the map is injective and that it preserves and reflects inclusions. Let $\psi$ be a congruence of $A/\theta$. The kernel $\varphi$ of
the composite of the quotient maps $A\to A/\theta\to(A/\theta)/\psi$ contains $\theta$, and $\varphi/\theta=\psi$. So the map is a bijection. An isomorphism
of ordered sets preserves suprema and infima.

(3) Let $q\colon A\to A/\theta$ be the quotient map. Then $B^\theta=q^{-1}(q(B))$, and this is a subalgebra by {prf:ref}`prop-substructure-lattice`(6). The
restrictions of $q$ to $B$ and to $B^\theta$ have the kernels $\theta_B$ and $\theta_{B^\theta}$ and the same image $q(B)$. By
{prf:ref}`thm-homomorphism-theorem` both $B/\theta_B$ and $B^\theta/\theta_{B^\theta}$ are isomorphic to $q(B)$, by isomorphisms that map the class of $b\in B$ to $q(b)$.
:::

(sec-subdirect-products)=
## Products and subdirect products

:::{prf:definition} Product of algebras
:label: def-product-of-algebras

Let $(A_i)_{i\in I}$ be a family of algebras of type $L$. The *product* $\prod_{i\in I}A_i$ is the set of the families $a=(a_i)_{i\in I}$ with $a_i\in A_i$ for all $i\in I$, with
the operations
$$
f^{\prod_{i\in I}A_i}(a^1,\dots,a^n)=\bigl(f^{A_i}(a^1_i,\dots,a^n_i)\bigr)_{i\in I}
$$
for $n$-ary symbols $f$ of $L$. The *projections* $\pi_j\colon\prod_{i\in I}A_i\to A_j$, $\pi_j(a)=a_j$, are homomorphisms. The product of the empty family is a
trivial algebra. If $A_i=A$ for all $i\in I$, the product is the *power* $A^I$.
:::

:::{prf:proposition} Homomorphisms into a product
:label: prop-homomorphisms-into-a-product

Let $(A_i)_{i\in I}$ be a family of algebras, let $A$ be an algebra, and let $h_i\colon A\to A_i$ be a homomorphism for every $i\in I$. There is exactly one homomorphism $h\colon A\to\prod_{i\in I}A_i$ with
$\pi_ih=h_i$ for all $i\in I$. Its kernel is $\bigcap_{i\in I}\ker h_i$, which for $I=\emptyset$ is $\nabla_A$. So $h$ is injective if and only if
$\bigcap_{i\in I}\ker h_i=\Delta_A$.
:::

:::{prf:proof}
The only possibility is $h(a)=(h_i(a))_{i\in I}$, and this is a homomorphism because the operations of the product are defined in each component. The equality $h(a)=h(a')$ means that
$h_i(a)=h_i(a')$ for all $i\in I$.
:::

:::{prf:definition} Subdirect product, subdirectly irreducible algebra
:label: def-subdirect-product

A *subdirect product* of a family $(A_i)_{i\in I}$ of algebras is a subalgebra $A$ of $\prod_{i\in I}A_i$ with $\pi_i(A)=A_i$ for all $i\in I$. A
*subdirect embedding* of an algebra $A$ is an injective homomorphism $\alpha\colon A\to\prod_{i\in I}A_i$ such that $\pi_i\alpha$ is surjective for all $i\in I$. An algebra
$A$ is *subdirectly irreducible* if for every subdirect embedding $\alpha\colon A\to\prod_{i\in I}A_i$ there is $i\in I$ such that $\pi_i\alpha$ is an
isomorphism.
:::

By {prf:ref}`prop-homomorphisms-into-a-product` the subdirect embeddings of $A$ are given by the families of congruences of $A$ whose intersection is the equality. An algebra with at most one
element is not subdirectly irreducible, since it has a subdirect embedding into the product of the empty family. The trivial algebras are sometimes counted as subdirectly irreducible.

:::{prf:theorem} Congruences of subdirectly irreducible algebras
:label: thm-subdirectly-irreducible-algebras

An algebra $A$ is subdirectly irreducible if and only if there is a least element in the set of the congruences of $A$ that are different from $\Delta_A$. For a congruence
$\theta$ of $A$ the quotient $A/\theta$ is subdirectly irreducible if and only if there is a least element in the set of the congruences $\varphi$ of $A$ with $\theta\subsetneq\varphi$.
:::

:::{prf:proof}
Let $\mu$ be the least congruence different from $\Delta_A$, and let $\alpha\colon A\to\prod_{i\in I}A_i$ be a subdirect embedding. By
{prf:ref}`prop-homomorphisms-into-a-product` the intersection of the congruences $\ker(\pi_i\alpha)$ is $\Delta_A$. So $\mu\not\subseteq\ker(\pi_i\alpha)$ for some $i\in I$, and
$\ker(\pi_i\alpha)=\Delta_A$ by the choice of $\mu$. The homomorphism $\pi_i\alpha$ is bijective and so an isomorphism. Conversely, suppose that there is no least element. Let $(\theta_i)_{i\in I}$ be the family of all
congruences different from $\Delta_A$, and let $\mu$ be its intersection, with $\mu=\nabla_A$ if the family is empty. Then $\mu=\Delta_A$: otherwise $\mu$ would be the least congruence different from
$\Delta_A$. So the quotient maps give a subdirect embedding $A\to\prod_{i\in I}A/\theta_i$, and none of its components is injective. The second statement follows from the first and
{prf:ref}`thm-isomorphism-theorems-for-algebras`(2).
:::

:::{prf:example} Subdirect products of groups
:label: ex-subdirect-products-of-groups

For a prime number $p$ and $k\geq1$ the group $\mathbb{Z}/p^k$ is subdirectly irreducible, since every nonzero subgroup contains the subgroup with $p$ elements. The group
$\mathbb{Z}$ is not subdirectly irreducible. The intersection of its subgroups $p\mathbb{Z}$, where $p$ runs over the prime numbers, is zero, so $n\mapsto(n+p\mathbb{Z})_p$ is a subdirect embedding of $\mathbb{Z}$ into $\prod_p\mathbb{Z}/p$.
A vector space, as a module over its field, is subdirectly irreducible if and only if its dimension is $1$. A simple group with more than one element is subdirectly irreducible.
:::

:::{prf:theorem} Subdirect representation theorem
:label: thm-subdirect-representation

Every algebra $A$ is isomorphic to a subdirect product of subdirectly irreducible algebras that are quotients of $A$.
:::

:::{prf:proof}
Let $a,b\in A$ be different elements. The set of the congruences that do not contain $(a,b)$ is not empty, as $\Delta_A$ is one of them, and it contains the union of every nonempty chain of its
elements by {prf:ref}`prop-congruence-lattice`(2). By Zorn's lemma ({prf:ref}`thm-zorn-lemma`) it has a maximal element $\theta_{a,b}$. Every congruence that properly contains $\theta_{a,b}$ contains
$(a,b)$, and so it contains $\Theta(\theta_{a,b}\cup\{(a,b)\})$, which properly contains $\theta_{a,b}$. By {prf:ref}`thm-subdirectly-irreducible-algebras` the algebra $A/\theta_{a,b}$ is
subdirectly irreducible. The intersection of the congruences $\theta_{a,b}$ over all pairs of different elements is $\Delta_A$. By
{prf:ref}`prop-homomorphisms-into-a-product` the quotient maps give a subdirect embedding of $A$ into $\prod A/\theta_{a,b}$. If $A$ has at most one element, the family is empty.
:::

(sec-varieties-and-class-operators)=
## Varieties

:::{prf:definition} Variety
:label: def-variety

Let $\mathcal{K}$ be a class of algebras of type $L$. The following are classes of algebras of type $L$:

- $\mathrm{H}(\mathcal{K})$ consists of the homomorphic images of the algebras in $\mathcal{K}$;
- $\mathrm{S}(\mathcal{K})$ consists of the algebras that are isomorphic to a subalgebra of an algebra in $\mathcal{K}$;
- $\mathrm{P}(\mathcal{K})$ consists of the algebras that are isomorphic to the product of a family $(A_i)_{i\in I}$ of algebras in $\mathcal{K}$, where $I$ is a set, which may be empty.

The class $\mathcal{K}$ is a *variety* if $\mathrm{H}(\mathcal{K})\subseteq\mathcal{K}$, $\mathrm{S}(\mathcal{K})\subseteq\mathcal{K}$, and
$\mathrm{P}(\mathcal{K})\subseteq\mathcal{K}$. One writes $\mathrm{HS}(\mathcal{K})$ for $\mathrm{H}(\mathrm{S}(\mathcal{K}))$, and so on.
:::

Every variety contains the trivial algebras, which are products of the empty family, and the empty algebra if $L$ has no constants.

:::{prf:lemma} Order of the constructions
:label: lem-class-operators

For every class $\mathcal{K}$ of algebras of type $L$,
$$
\mathrm{SH}(\mathcal{K})\subseteq\mathrm{HS}(\mathcal{K}),\qquad\mathrm{PS}(\mathcal{K})\subseteq\mathrm{SP}(\mathcal{K}),\qquad\mathrm{PH}(\mathcal{K})\subseteq\mathrm{HP}(\mathcal{K}),
$$
and $\mathrm{HH}(\mathcal{K})=\mathrm{H}(\mathcal{K})$, $\mathrm{SS}(\mathcal{K})=\mathrm{S}(\mathcal{K})$, and $\mathrm{PP}(\mathcal{K})=\mathrm{P}(\mathcal{K})$.
:::

:::{prf:proof}
Let $h\colon A\to B$ be a surjective homomorphism with $A\in\mathcal{K}$, and let $C$ be a subalgebra of $B$. Then $h^{-1}(C)$ is a subalgebra of $A$ ({prf:ref}`prop-substructure-lattice`(6)), and $h$ maps it onto $C$. This
gives the first inclusion. If $B_i$ is a subalgebra of $A_i\in\mathcal{K}$ for $i\in I$, then $\prod_{i\in I}B_i$ is a subalgebra of $\prod_{i\in I}A_i$. If $h_i\colon A_i\to B_i$ is a surjective homomorphism for
$i\in I$, then $(a_i)_{i\in I}\mapsto(h_i(a_i))_{i\in I}$ is a surjective homomorphism $\prod_{i\in I}A_i\to\prod_{i\in I}B_i$. This gives the other two inclusions. The composite of two surjective homomorphisms is surjective, a subalgebra of a subalgebra is a
subalgebra, and a product of products is isomorphic to the product over the disjoint union of the index sets. Every algebra is isomorphic to a homomorphic image, a subalgebra, and a product of itself.
:::

:::{prf:theorem} Variety generated by a class
:label: thm-variety-generated-by-a-class

Let $\mathcal{K}$ be a class of algebras of type $L$. Then $\mathrm{HSP}(\mathcal{K})$ is a variety that contains $\mathcal{K}$, and it is contained in every variety that contains $\mathcal{K}$.
:::

:::{prf:proof}
By {prf:ref}`lem-class-operators`, and because the three operators preserve inclusions,
$$
\mathrm{H}(\mathrm{HSP}(\mathcal{K}))=\mathrm{HSP}(\mathcal{K}),\qquad
\mathrm{S}(\mathrm{HSP}(\mathcal{K}))\subseteq\mathrm{HSSP}(\mathcal{K})=\mathrm{HSP}(\mathcal{K}),
$$
$$
\mathrm{P}(\mathrm{HSP}(\mathcal{K}))\subseteq\mathrm{HPSP}(\mathcal{K})\subseteq\mathrm{HSPP}(\mathcal{K})=\mathrm{HSP}(\mathcal{K}).
$$
So $\mathrm{HSP}(\mathcal{K})$ is a variety, and it contains $\mathcal{K}$. If $\mathcal{L}$ is a variety with $\mathcal{K}\subseteq\mathcal{L}$, then $\mathrm{HSP}(\mathcal{K})\subseteq\mathrm{HSP}(\mathcal{L})\subseteq\mathcal{L}$.
:::

:::{prf:corollary} Subdirectly irreducible members of a variety
:label: cor-subdirectly-irreducible-members

Every algebra in a variety $\mathcal{K}$ is isomorphic to a subdirect product of subdirectly irreducible algebras in $\mathcal{K}$. So two varieties with the same subdirectly irreducible members are equal.
:::

:::{prf:proof}
The quotients of an algebra in $\mathcal{K}$ are in $\mathcal{K}$, so {prf:ref}`thm-subdirect-representation` gives the first statement. By the first statement a variety $\mathcal{K}$ is the class
$\mathrm{SP}(\mathcal{K}_0)$, where $\mathcal{K}_0$ is the class of its subdirectly irreducible members.
:::

(sec-terms-and-free-algebras)=
## Terms and free algebras

:::{prf:definition} Term algebra
:label: def-term-algebra

Let $X$ be a set of variables. The *term algebra* $T(X)$ is the set of the $L$-terms with variables in $X$, with the operations
$f^{T(X)}(t_1,\dots,t_n)=f(t_1,\dots,t_n)$.
:::

The term algebra is empty if and only if $X$ is empty and $L$ has no constants. For an algebra $A$, a map $a\colon X\to A$, and a term $t\in T(X)$ let $t^A[a]\in A$ be the value of $t$ under the assignment $a$
({prf:ref}`def-satisfaction`).

:::{prf:proposition} Universal property of the term algebra
:label: prop-universal-property-of-the-term-algebra

Let $X$ be a set of variables, $A$ an algebra, and $a\colon X\to A$ a map. Then $t\mapsto t^A[a]$ is a homomorphism $T(X)\to A$, and it is the only homomorphism $T(X)\to A$ that maps $x$ to $a(x)$ for every $x\in X$.
:::

:::{prf:proof}
By the unique readability of terms ({prf:ref}`lem-unique-readability`) the values are well defined by the recursion $x^A[a]=a(x)$ and
$f(t_1,\dots,t_n)^A[a]=f^A(t_1^A[a],\dots,t_n^A[a])$. The second equation says that the map is a homomorphism. A subalgebra of $T(X)$ that contains $X$ contains all terms, by induction on the length of a term. So two
homomorphisms that agree on $X$ are equal by {prf:ref}`prop-substructures-and-homomorphisms`(1).
:::

:::{prf:definition} Free algebra of a class
:label: def-free-algebra

Let $\mathcal{K}$ be a class of algebras of type $L$ and $X$ a set of variables. Let $\theta_{\mathcal{K}}(X)$ be the set of the pairs $(s,t)\in T(X)\times T(X)$ with $s^A[a]=t^A[a]$ for all $A\in\mathcal{K}$ and all maps $a\colon X\to A$. This is the
intersection of the kernels of the homomorphisms $t\mapsto t^A[a]$ and so a congruence of $T(X)$. If there are no such maps, it is $\nabla_{T(X)}$. The quotient $F_{\mathcal{K}}(X)=T(X)/\theta_{\mathcal{K}}(X)$ is the *free algebra* of $\mathcal{K}$ on $X$. The class of a term $t$ is denoted by $\overline{t}$.
:::

:::{prf:theorem} Free algebras
:label: thm-free-algebras

Let $\mathcal{K}$ be a class of algebras of type $L$ and $X$ a set of variables.

1. For every algebra $A\in\mathcal{K}$ and every map $a\colon X\to A$ there is exactly one homomorphism $F_{\mathcal{K}}(X)\to A$ that maps $\overline{x}$ to $a(x)$ for all $x\in X$.
1. $F_{\mathcal{K}}(X)\in\mathrm{SP}(\mathcal{K})$. So $F_{\mathcal{K}}(X)\in\mathcal{K}$ if $\mathcal{K}$ is a variety.
1. If an algebra in $\mathcal{K}$ has at least two elements, the map $x\mapsto\overline{x}$ from $X$ to $F_{\mathcal{K}}(X)$ is injective.
:::

:::{prf:proof}
(1) The kernel of the homomorphism $T(X)\to A$, $t\mapsto t^A[a]$, contains $\theta_{\mathcal{K}}(X)$, so {prf:ref}`thm-homomorphism-theorem`(2) gives the homomorphism. It is unique, as the elements $\overline{x}$ generate
$F_{\mathcal{K}}(X)$ ({prf:ref}`prop-substructures-and-homomorphisms`(1)).

(2) The kernels of the homomorphisms $T(X)\to A$ with $A\in\mathcal{K}$ form a subset of $\mathrm{Con}(T(X))$. Choose a family of homomorphisms $h_i\colon T(X)\to A_i$, for $i$ in a set $I$, with $A_i\in\mathcal{K}$, that has the same set of
kernels. By {prf:ref}`prop-homomorphisms-into-a-product` the kernel of the homomorphism $T(X)\to\prod_{i\in I}A_i$ given by the $h_i$ is $\theta_{\mathcal{K}}(X)$. So $F_{\mathcal{K}}(X)$ is isomorphic to a subalgebra of the product.

(3) Let $x\neq y$ be in $X$, and let $b\neq c$ be elements of $A\in\mathcal{K}$. For a map $a\colon X\to A$ with $a(x)=b$ and $a(y)=c$ the homomorphism in (1) maps $\overline{x}$ and $\overline{y}$ to different elements.
:::

:::{prf:example} Free groups, monoids, and vector spaces
:label: ex-free-algebras

For the class of all algebras of type $L$ the free algebra on $X$ is $T(X)$. In the class of monoids the free algebra on $X$ is the monoid of the finite sequences of elements of $X$, with the concatenation as product and the empty sequence as identity element. In the
class of vector spaces over a field $K$ it is a vector space with the basis $X$. In the class of groups it is the free group on $X$.
:::

:::{prf:corollary} Algebras are quotients of free algebras
:label: cor-quotients-of-free-algebras

Let $\mathcal{K}$ be a class of algebras, $A\in\mathcal{K}$, and $X$ a set of variables with a surjective map $X\to A$. Then $A$ is a homomorphic image of $F_{\mathcal{K}}(X)$.
:::

:::{prf:proof}
The homomorphism in {prf:ref}`thm-free-algebras`(1) that is given by the surjective map $X\to A$ is surjective.
:::

(sec-identities)=
## Identities

:::{prf:definition} Identity
:label: def-identity

An *identity* is a pair of terms, written $s\approx t$. Let $X$ be a set of variables that contains the variables of $s$ and $t$. An algebra $A$ *satisfies* $s\approx t$ if $s^A[a]=t^A[a]$ for every map $a\colon X\to A$. A class of algebras satisfies
an identity if all its members do. For a set $\Sigma$ of identities let $\mathrm{Mod}(\Sigma)$ be the class of the algebras of type $L$ that satisfy all identities in $\Sigma$. A class of algebras is *equational*, or *defined by identities*, if it is
$\mathrm{Mod}(\Sigma)$ for a set $\Sigma$ of identities.
:::

The definition does not depend on the choice of $X$. If $A$ is not empty, every map from the set of the variables that occur in $s$ or $t$ to $A$ can be extended to $X$, and the values of $s$ and $t$ depend only on these variables. If $A$ is empty, then $L$ has no constants, every
term contains a variable, and there is no map from a nonempty set to $A$; so the empty algebra satisfies all identities. In the language of first-order logic, $A$ satisfies $s\approx t$ if and only if the sentence $\forall x_1\cdots\forall x_n\,s=t$ holds in $A$,
where $x_1,\dots,x_n$ are the variables that occur in $s$ or $t$.

:::{prf:proposition} Identities are preserved
:label: prop-identities-are-preserved

If a class $\mathcal{K}$ of algebras satisfies the identity $s\approx t$, then so does the class $\mathrm{HSP}(\mathcal{K})$. For every set $\Sigma$ of identities the class $\mathrm{Mod}(\Sigma)$ is a variety.
:::

:::{prf:proof}
Let $X$ be the finite set of the variables that occur in $s$ or $t$. If $h\colon A\to B$ is a homomorphism and $a\colon X\to A$ is a map, then $h(s^A[a])=s^B[h\circ a]$, and the same holds for $t$ ({prf:ref}`prop-term-values`(3)). Assume that $A$ satisfies
$s\approx t$. If $h$ is surjective, every map $X\to B$ is of the form $h\circ a$, so $B$ satisfies $s\approx t$. If $B$ is a subalgebra of $A$, the values of a term under a map $X\to B$ in $B$ and in $A$ are equal, so $B$ satisfies $s\approx t$. If $A_i$ satisfies
$s\approx t$ for all $i\in I$ and $a$ is a map from $X$ to $\prod_{i\in I}A_i$, then the components of the values of $s$ and $t$ under $a$ are the values under the maps $\pi_i\circ a$, and so they are equal. The second statement follows with $\mathcal{K}=\mathrm{Mod}(\Sigma)$.
:::

:::{prf:theorem} Identities and free algebras
:label: thm-identities-in-free-algebras

Let $\mathcal{K}$ be a class of algebras of type $L$, $X$ a set of variables, and $s,t\in T(X)$. The following are equivalent:

1. $\mathcal{K}$ satisfies $s\approx t$;
1. $F_{\mathcal{K}}(X)$ satisfies $s\approx t$;
1. $\overline{s}=\overline{t}$ in $F_{\mathcal{K}}(X)$.

If $\mathcal{L}$ is a class of algebras with $\mathcal{K}\subseteq\mathcal{L}\subseteq\mathrm{HSP}(\mathcal{K})$, then $F_{\mathcal{L}}(X)=F_{\mathcal{K}}(X)$.
:::

:::{prf:proof}
By {prf:ref}`thm-free-algebras`(2) and {prf:ref}`prop-identities-are-preserved`, (1) implies (2). The value of $s$ in $F_{\mathcal{K}}(X)$ under the map $x\mapsto\overline{x}$ is $\overline{s}$, because the quotient map is a homomorphism
({prf:ref}`prop-term-values`(3)). So (2) implies (3). By the definition of $\theta_{\mathcal{K}}(X)$, (3) implies (1). By {prf:ref}`prop-identities-are-preserved` the classes $\mathcal{K}$ and $\mathcal{L}$ satisfy the same identities, so
$\theta_{\mathcal{K}}(X)=\theta_{\mathcal{L}}(X)$.
:::

:::{prf:theorem} Varieties are the classes defined by identities
:label: thm-birkhoff-variety-theorem

A class $\mathcal{K}$ of algebras of type $L$ is a variety if and only if there is a set $\Sigma$ of identities with $\mathcal{K}=\mathrm{Mod}(\Sigma)$. In that case one can take for $\Sigma$ the set of the identities with variables in a fixed countably infinite set that $\mathcal{K}$
satisfies.
:::

:::{prf:proof}
By {prf:ref}`prop-identities-are-preserved` the class $\mathrm{Mod}(\Sigma)$ is a variety. Conversely let $\mathcal{K}$ be a variety, let $Y$ be a countably infinite set of variables, and let $\Sigma$ be the set of the identities with variables in
$Y$ that $\mathcal{K}$ satisfies. Then $\mathcal{K}\subseteq\mathrm{Mod}(\Sigma)$. Let $A\in\mathrm{Mod}(\Sigma)$. Choose a set $X$ of variables and a surjective map $a\colon X\to A$, and let $h\colon T(X)\to A$ be the homomorphism $t\mapsto t^A[a]$, which is surjective.

We claim that $\theta_{\mathcal{K}}(X)\subseteq\ker h$. Let $(s,t)\in\theta_{\mathcal{K}}(X)$. Then $\mathcal{K}$ satisfies $s\approx t$. Only finitely many variables occur in $s$ and $t$. If they are replaced by different variables in $Y$, one obtains an identity
$s'\approx t'$ that is satisfied by the same algebras as $s\approx t$, because the values of $s'$ under the assignments of its variables are the values of $s$ under the corresponding assignments, and in the same way for $t'$ and $t$
({prf:ref}`prop-term-values`(2)). So $s'\approx t'$ is in $\Sigma$, and $A$ satisfies $s'\approx t'$ and $s\approx t$. In particular $h(s)=s^A[a]=t^A[a]=h(t)$.

By {prf:ref}`thm-homomorphism-theorem`(2) the homomorphism $h$ induces a surjective homomorphism $F_{\mathcal{K}}(X)\to A$. As $F_{\mathcal{K}}(X)\in\mathcal{K}$ by {prf:ref}`thm-free-algebras`(2) and $\mathcal{K}$ is a variety, $A\in\mathcal{K}$.
:::

:::{prf:corollary} Algebras that satisfy the identities of a class
:label: cor-identities-of-a-class

For every class $\mathcal{K}$ of algebras of type $L$, $\mathrm{HSP}(\mathcal{K})$ is the class of the algebras that satisfy every identity that $\mathcal{K}$ satisfies.
:::

:::{prf:proof}
By {prf:ref}`thm-variety-generated-by-a-class` and {prf:ref}`thm-birkhoff-variety-theorem` the class $\mathrm{HSP}(\mathcal{K})$ is defined by the identities that it satisfies. By {prf:ref}`prop-identities-are-preserved` these are the identities
that $\mathcal{K}$ satisfies.
:::

:::{prf:example} Classes that are not defined by identities
:label: ex-classes-that-are-not-varieties

Each of the following classes is not a variety and so is not defined by identities.

1. The class of fields, as rings. The product of two fields has the zero divisors $(1,0)$ and $(0,1)$ and is not a field.
1. The class of torsion groups. It is closed under subgroups, homomorphic images, and products of finite families, but the product of the groups $\mathbb{Z}/n$ with $n\geq1$ contains the element $(1+n\mathbb{Z})_n$, which has infinite order.
1. The class of cancellative commutative monoids ({prf:ref}`cor-embedding-of-a-cancellative-monoid`). It is closed under submonoids and products. Every commutative monoid is a homomorphic image of a free commutative monoid, that is, of a direct sum of copies of $\mathbb{N}$, and these are
   cancellative. The set $\{0,1\}$ with the multiplication is a commutative monoid that is not cancellative, since $0\cdot0=1\cdot0$. So the class is not closed under homomorphic images, and the variety that it generates is the class of all commutative monoids.
:::

(sec-equational-logic)=
## Equational logic

A *substitution* on a set $X$ of variables is a map $\sigma\colon X\to T(X)$. For $t\in T(X)$ let $t^\sigma\in T(X)$ be the value of $t$ in the algebra $T(X)$ under $\sigma$. It is obtained from $t$ by replacing every variable $x$ by the term
$\sigma(x)$.

:::{prf:definition} Derivation of identities
:label: def-equational-derivation

Let $X$ be a set of variables and $\Sigma$ a set of identities with variables in $X$. A *derivation* from $\Sigma$ is a finite sequence of identities between terms in $T(X)$ such that every identity of the sequence is in $\Sigma$ or is obtained by one of the following rules:

1. $t\approx t$ for a term $t\in T(X)$;
1. $t\approx s$, if $s\approx t$ occurs earlier in the sequence;
1. $s\approx u$, if $s\approx t$ and $t\approx u$ occur earlier;
1. $f(s_1,\dots,s_n)\approx f(t_1,\dots,t_n)$ for an $n$-ary symbol $f$ of $L$, if $s_1\approx t_1,\dots,s_n\approx t_n$ occur earlier;
1. $s^\sigma\approx t^\sigma$ for a substitution $\sigma$ on $X$, if $s\approx t$ occurs earlier.

One writes $\Sigma\vdash s\approx t$ if there is a derivation from $\Sigma$ that contains $s\approx t$.
:::

:::{prf:theorem} Completeness of equational logic
:label: thm-completeness-of-equational-logic

Let $X$ be a set of variables, $\Sigma$ a set of identities with variables in $X$, and $s,t\in T(X)$. Then $\Sigma\vdash s\approx t$ if and only if every algebra that satisfies all identities in $\Sigma$ satisfies $s\approx t$.
:::

:::{prf:proof}
Let $A$ be an algebra that satisfies all identities in $\Sigma$. The set of the identities between terms in $T(X)$ that $A$ satisfies is closed under the first four rules, since for every $a\colon X\to A$ the map $t\mapsto t^A[a]$ is a homomorphism. For the fifth rule let $A$ satisfy $s\approx t$, let
$\sigma$ be a substitution, let $a\colon X\to A$ be a map, and let $h\colon T(X)\to A$ be the homomorphism $u\mapsto u^A[a]$. By {prf:ref}`prop-term-values`(3), $h(s^\sigma)=s^A[h\circ\sigma]=t^A[h\circ\sigma]=h(t^\sigma)$. So $A$ satisfies $s^\sigma\approx t^\sigma$. It follows
by induction on the length of a derivation that $A$ satisfies all identities that can be derived from $\Sigma$.

Conversely let $\theta$ be the set of the pairs $(s,t)\in T(X)\times T(X)$ with $\Sigma\vdash s\approx t$. As derivations can be put one after the other, $\theta$ is an equivalence relation by the first three rules and a congruence by the fourth. Let $B=T(X)/\theta$, with the quotient map
$q\colon T(X)\to B$. We show that $B$ satisfies every identity $s\approx t$ in $\Sigma$. Let $b\colon X\to B$ be a map, and choose a term $\sigma(x)$ with $q(\sigma(x))=b(x)$ for every $x\in X$. By {prf:ref}`prop-term-values`(3), $s^B[b]=q(s^\sigma)$ and $t^B[b]=q(t^\sigma)$. By
the fifth rule $(s^\sigma,t^\sigma)\in\theta$, so $s^B[b]=t^B[b]$.

Now let $s\approx t$ be satisfied by every algebra that satisfies all identities in $\Sigma$. Then $B$ satisfies $s\approx t$. For the map $x\mapsto q(x)$ from $X$ to $B$ the values of $s$ and $t$ are $q(s)$ and $q(t)$. So $q(s)=q(t)$, that is, $\Sigma\vdash s\approx t$.
:::

The proof shows that $T(X)/\theta$ is the free algebra on $X$ of the class $\mathrm{Mod}(\Sigma)$. For example, an associative operation with a left identity element $1$ and with left inverses, $x^{-1}x=1$, is the product of a group. So the identities $x1\approx x$ and
$xx^{-1}\approx1$ hold in all algebras that satisfy $(xy)z\approx x(yz)$, $1x\approx x$, and $x^{-1}x\approx1$, and by the theorem there are derivations of these identities from the three given ones that use only the five rules.

% history

Whitehead published the first volume of *A treatise on universal algebra* in 1898. Its preface announces a comparative study of systems of symbolic reasoning, such as Hamilton's quaternions, Grassmann's calculus of extension, and Boole's symbolic logic, and
says that Sylvester had used the name in 1884 (Preface of {cite}`Whitehead1898`). According to Burris and Sankappanavar the need for a general definition of an algebra
was noted by several mathematicians, among them Whitehead and later Noether, and the credit for the definition goes to Birkhoff in 1933 {cite:p}`Birkhoff1933`, (Chapter II, Section 1 of {cite}`BurrisSankappanavar1981`).

The theorems on identities are from a paper of Birkhoff of 1935 {cite:p}`Birkhoff1935`. An identity that holds in an algebra is called a law of the algebra there. The paper shows that laws pass to subalgebras, homomorphic images, and direct products (Theorem 6 of {cite}`Birkhoff1935`). For every set of identities it constructs, by means of free algebras, a class of algebras whose laws are exactly the identities that can be inferred from the given ones by the
two rules of applying an operation and of substitution (Theorem 9 of {cite}`Birkhoff1935`). A third theorem states that the classes closed under the three constructions, which Birkhoff called families of algebras, correspond to the sets of identities closed under the two rules (Theorem 10 of {cite}`Birkhoff1935`). In its proof the algebras that generate a
family are written as a finite list $A_1,\dots,A_s$. Birkhoff remarked that by this theorem the laws of formal inference and of algebraic synthesis are both logically complete.

The subdirect representation theorem is credited to Birkhoff, with a reference to a paper of 1944 {cite:p}`Birkhoff1944`, (Chapter II, Theorem 8.6 and the references of Section 8 of {cite}`BurrisSankappanavar1981`). The description of the variety generated by a class as $\mathrm{HSP}(\mathcal{K})$ is credited to Tarski, with a reference to a paper of 1946
{cite:p}`Tarski1946`, (Chapter II, Theorem 9.5 and the references of Section 9 of {cite}`BurrisSankappanavar1981`).

The text follows Chapter II of the book of Burris and Sankappanavar {cite:p}`BurrisSankappanavar1981`. The definition of subdirectly irreducible algebras, which excludes the trivial algebras, is that of McKenzie, McNulty, and Taylor (Definition 4.39 of {cite}`McKenzieMcNultyTaylor1987`). The subdirect representation theorem and the theorem on varieties are also in Jacobson's book (Theorems 2.6 and 2.15 of {cite}`Jacobson1989`).

% formalisation-note

The formalisation links on this page point to Mathlib, which treats algebras as structures of first-order languages in the directory `Mathlib/ModelTheory` (the files used here are by Aaron Anderson, Jesse Michael Han, Gabin Kolly, and Floris van Doorn). It has homomorphisms, substructures, quotients, and terms with their values, but no products of structures other than ultraproducts, no varieties, and no theorem on
classes defined by identities.
