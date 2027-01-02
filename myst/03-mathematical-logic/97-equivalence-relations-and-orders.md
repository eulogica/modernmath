(sec-equivalence-relations-and-orders)=
# Maps, equivalence relations, and orders

An equivalence relation on a set says which elements are to be treated as equal for some purpose. It divides the set into classes, and
these classes are the elements of a new set, the quotient. For example, call two integers equivalent if their difference is divisible
by $3$. There are three classes,
$$
\{\dots,-3,0,3,6,\dots\},\qquad\{\dots,-2,1,4,7,\dots\},\qquad\{\dots,-1,2,5,8,\dots\},
$$
so the quotient has three elements, although there are infinitely many integers. The sum of an element of the second class and an element
of the third class is always in the first class, as in $1+2=3$, $7+(-1)=6$, and $-2+5=3$. So classes can be added. They cannot be used as
exponents of the number $2$: the exponents $0$ and $3$ are equivalent, but $2^0=1$ and $2^3=8$ are not.

Every map $f$ gives an equivalence relation, in which two elements are equivalent if they have the same image. The map is then composed of
three simpler ones, namely the projection onto a quotient, a bijection, and an inclusion. The homomorphism theorems of algebra are based on
this observation. The page also treats partial orders, for which two elements need not be comparable, and the two tools that come with the
order of the natural numbers: proof by induction and definition by recursion.

This page contains the following statements.

- {prf:ref}`def-injective-surjective-map`: images, preimages, and injective and surjective maps.
- {prf:ref}`prop-images-and-preimages`: images and preimages of unions and intersections.
- {prf:ref}`prop-one-sided-inverses-of-maps`: one-sided inverses and bijections.
- {prf:ref}`def-equivalence-relation`: equivalence relations and quotient sets.
- {prf:ref}`thm-equivalence-relations-partitions`: equivalence relations are the same as partitions.
- {prf:ref}`thm-map-factorisation`: maps on a quotient set, and the factorisation of a map.
- {prf:ref}`prop-operations-on-quotient-set`: operations on a quotient set.
- {prf:ref}`ex-equivalence-relations`: residue classes, fractions, lines, and relations that are not equivalence relations.
- {prf:ref}`def-total-order-supremum`: total orders, greatest elements, and suprema.
- {prf:ref}`prop-greatest-and-maximal-elements`: greatest elements and maximal elements.
- {prf:ref}`thm-finite-partial-orders`: finite partially ordered sets.
- {prf:ref}`ex-divisors-of-twelve`: the divisors of $12$.
- {prf:ref}`thm-induction-principles`: forms of the induction principle.
- {prf:ref}`thm-recursion-natural-numbers`: definition by recursion.
- {prf:ref}`ex-recursion`: factorials, powers of a map, and sequences with two initial values.

The natural numbers are $\mathbb{N}=\{0,1,2,\dots\}$. A map $f\colon X\to Y$ assigns to every element $x$ of the set $X$, its domain, exactly
one element $f(x)$ of the set $Y$, its codomain. The identity map of $X$ is $\operatorname{id}_X$, and $(g\circ f)(x)=g(f(x))$ for maps
$f\colon X\to Y$ and $g\colon Y\to Z$. A relation on $X$ is a subset $R$ of $X\times X$, and $x\mathrel{R}y$ means $(x,y)\in R$.

:::{prf:definition} Image, preimage, injective and surjective maps
:label: def-injective-surjective-map

Let $f\colon X\to Y$ be a map. The *image* of $A\subseteq X$ is $f(A)=\{f(x):x\in A\}$, and the image of $f$ is $f(X)$. The
*preimage* of $B\subseteq Y$ is $f^{-1}(B)=\{x\in X:f(x)\in B\}$. The preimage of $\{y\}$ is the *fibre* of $f$ over $y$.

The map $f$ is *injective* if $f(x)=f(x')$ implies $x=x'$ for all $x,x'\in X$. It is *surjective* if $f(X)=Y$, and it is
*bijective*, or a *bijection*, if it is injective and surjective. So $f$ is injective, surjective, or bijective if and only if
every fibre has at most one, at least one, or exactly one element.

A map $g\colon Y\to X$ is a *left inverse* of $f$ if $g\circ f=\operatorname{id}_X$, and a *right inverse* of $f$ if
$f\circ g=\operatorname{id}_Y$. It is an *inverse* of $f$ if it is both.
:::

:::{prf:proposition} Images and preimages
:label: prop-images-and-preimages

Let $f\colon X\to Y$ and $g\colon Y\to Z$ be maps, and let $I$ be a nonempty set.

1. For $B\subseteq Y$ and $B_i\subseteq Y$ with $i\in I$ we have $f^{-1}\bigl(\bigcup_iB_i\bigr)=\bigcup_if^{-1}(B_i)$,
   $f^{-1}\bigl(\bigcap_iB_i\bigr)=\bigcap_if^{-1}(B_i)$, and $f^{-1}(Y\setminus B)=X\setminus f^{-1}(B)$.
1. For $A_i\subseteq X$ with $i\in I$ we have $f\bigl(\bigcup_iA_i\bigr)=\bigcup_if(A_i)$ and
   $f\bigl(\bigcap_iA_i\bigr)\subseteq\bigcap_if(A_i)$. If $f$ is injective, then the last inclusion is an equality.
1. For $A\subseteq X$ and $B\subseteq Y$ we have $A\subseteq f^{-1}(f(A))$ and $f(f^{-1}(B))=B\cap f(X)$. If $f$ is injective, then
   $f^{-1}(f(A))=A$.
1. If $f$ and $g$ are injective, then so is $g\circ f$, and the same holds for surjective maps. If $g\circ f$ is injective, then $f$ is
   injective. If $g\circ f$ is surjective, then $g$ is surjective.
:::

:::{prf:proof}
(1) An element $x$ of $X$ lies in $f^{-1}(\bigcup_iB_i)$ if and only if $f(x)\in B_i$ for some $i$, that is, if and only if $x$ lies in
$f^{-1}(B_i)$ for some $i$. The other two claims follow in the same way, with “for all $i$” and with “not”.

(2) An element $y$ lies in $f(\bigcup_iA_i)$ if and only if $y=f(x)$ for some $x$ that lies in some $A_i$, and this means that $y\in f(A_i)$
for some $i$. If $x\in\bigcap_iA_i$, then $f(x)\in f(A_i)$ for every $i$. Now let $f$ be injective and $y\in\bigcap_if(A_i)$. For every $i$
there is $x_i\in A_i$ with $f(x_i)=y$. Since $f$ is injective, all $x_i$ are equal to one element $x$, which lies in $\bigcap_iA_i$, and
$y=f(x)$.

(3) If $x\in A$, then $f(x)\in f(A)$, so $x\in f^{-1}(f(A))$. The elements of $f(f^{-1}(B))$ are the elements $f(x)$ with $f(x)\in B$. If $f$
is injective and $f(x)=f(a)$ with $a\in A$, then $x=a\in A$.

(4) Let $f$ and $g$ be injective. If $g(f(x))=g(f(x'))$, then $f(x)=f(x')$, and so $x=x'$. If $f$ and $g$ are surjective, then
$g(f(X))=g(Y)=Z$. Let $g\circ f$ be injective. If $f(x)=f(x')$, then $g(f(x))=g(f(x'))$, and so $x=x'$. If $g\circ f$ is surjective, then
$Z=g(f(X))\subseteq g(Y)$.
:::

The inclusion in {prf:ref}`prop-images-and-preimages`(2) can be strict. For $f\colon\mathbb{Z}\to\mathbb{Z}$ with $f(x)=x^2$ the sets
$\{1\}$ and $\{-1\}$ are disjoint, but both have the image $\{1\}$.

:::{prf:proposition} One-sided inverses and bijections
:label: prop-one-sided-inverses-of-maps

Let $f\colon X\to Y$ be a map.

1. Let $X\neq\varnothing$. Then $f$ is injective if and only if it has a left inverse.
1. The map $f$ is surjective if and only if it has a right inverse.
1. If $g$ is a left inverse and $h$ is a right inverse of $f$, then $g=h$. The map $f$ is bijective if and only if it has an inverse. The
   inverse is then unique. It is denoted by $f^{-1}$, and it is also bijective. If $f$ and $g\colon Y\to Z$ are bijective, then
   $(g\circ f)^{-1}=f^{-1}\circ g^{-1}$.
1. Let $X$ be finite and $Y=X$. Then $f$ is injective if and only if it is surjective.
:::

:::{prf:proof}
If $g\circ f=\operatorname{id}_X$, then $f$ is injective, and if $f\circ h=\operatorname{id}_Y$, then $f$ is surjective, by
{prf:ref}`prop-images-and-preimages`(4).

(1) Let $f$ be injective, and fix $a\in X$. For $y\in f(X)$ let $g(y)$ be the only element of the fibre over $y$, and for
$y\in Y\setminus f(X)$ let $g(y)=a$. Then $g(f(x))=x$ for all $x\in X$.

(2) Let $f$ be surjective. Then all fibres of $f$ are nonempty. By the axiom of choice we can choose an element $h(y)$ of the fibre over $y$
for every $y\in Y$ at the same time. Then $f(h(y))=y$ for all $y\in Y$.

(3) We have $g=g\circ(f\circ h)=(g\circ f)\circ h=h$. In particular $f$ has at most one inverse. If $f$ is bijective, then every fibre has
exactly one element, and the map that sends $y$ to the element of the fibre over $y$ is an inverse of $f$. Conversely, we have seen that a
map with an inverse is bijective. Since $f$ is an inverse of $f^{-1}$, the map $f^{-1}$ is bijective too. The last formula holds because
$f^{-1}\circ g^{-1}\circ g\circ f=\operatorname{id}_X$ and $g\circ f\circ f^{-1}\circ g^{-1}=\operatorname{id}_Z$.

(4) Write $f^n$ for the $n$-fold composite of $f$ with itself. Let $f$ be injective and $x\in X$. The elements $x,f(x),f^2(x),\dots$ of the
finite set $X$ are not all different, so $f^m(x)=f^{m+k}(x)$ for some $m\ge0$ and $k\geq1$. Since $f^m$ is injective by
{prf:ref}`prop-images-and-preimages`(4), we obtain $x=f^k(x)\in f(X)$. So $f$ is surjective. Conversely, let $f$ be surjective, and let
$h$ be a right inverse of $f$. Then $h$ is injective, because $f$ is a left inverse of $h$. By the first part $h$ is bijective. So
$f=f\circ h\circ h^{-1}=h^{-1}$ is bijective.
:::

If $X$ is empty, then $f$ is injective, and it has a left inverse only if $Y$ is empty, because there is no map from a nonempty set to the
empty set. Item (4) fails for infinite sets: the map $n\mapsto n+1$ from $\mathbb{N}$ to $\mathbb{N}$ is injective, and $0$ is not in its
image.

:::{prf:definition} Equivalence relation and quotient set
:label: def-equivalence-relation

An *equivalence relation* on a set $X$ is a relation $\sim$ on $X$ with the following properties for all $x,y,z\in X$.

1. It is reflexive: $x\sim x$.
1. It is symmetric: if $x\sim y$, then $y\sim x$.
1. It is transitive: if $x\sim y$ and $y\sim z$, then $x\sim z$.

The *equivalence class* of $x\in X$ is the set $[x]=\{y\in X:x\sim y\}$, and every element of $[x]$ is a *representative* of this
class. The *quotient set* $X/{\sim}$ is the set of all equivalence classes, and the *projection* is the surjective map
$\pi\colon X\to X/{\sim}$ with $\pi(x)=[x]$. A *set of representatives* for $\sim$ is a subset of $X$ that contains exactly one element
of every class.
:::

On every set $X$, equality is an equivalence relation with the classes $\{x\}$. If all pairs of elements are related, then the only class is
$X$ itself, provided that $X$ is not empty.

:::{prf:theorem} Equivalence relations and partitions
:label: thm-equivalence-relations-partitions

Let $X$ be a set.

1. Let $\sim$ be an equivalence relation on $X$. For $x,y\in X$ the conditions $x\sim y$, $[x]=[y]$, and $[x]\cap[y]\neq\varnothing$ are
   equivalent. The set $X/{\sim}$ is a partition of $X$.
1. The map that sends $\sim$ to $X/{\sim}$ is a bijection from the set of equivalence relations on $X$ to the set of partitions of $X$. Its
   inverse sends a partition to the relation “$x$ and $y$ lie in the same block”.
:::

:::{prf:proof}
(1) Let $x\sim y$. If $z\in[y]$, then $y\sim z$, and so $x\sim z$, that is, $z\in[x]$. Since also $y\sim x$, we obtain $[x]=[y]$. If
$[x]=[y]$, then $x\in[x]\cap[y]$. If $z\in[x]\cap[y]$, then $x\sim z$ and $z\sim y$, and so $x\sim y$. The classes are nonempty, because
$x\in[x]$, and every $x\in X$ lies in exactly one class: if $x\in[y]$, then $[x]\cap[y]\neq\varnothing$, and so $[y]=[x]$.

(2) Let $\mathcal{P}$ be a partition of $X$. Being in the same block is a reflexive and symmetric relation. If $x$ and $y$ lie in the block
$B$, and $y$ and $z$ lie in the block $C$, then $B=C$, because $y$ lies in only one block. So the relation is transitive, and the class of $x$
is the block that contains $x$. Hence the quotient set of this relation is $\mathcal{P}$. Conversely, let $\sim$ be an equivalence relation.
By (1), $x\sim y$ holds if and only if $x$ and $y$ lie in the same class, so the relation of the partition $X/{\sim}$ is $\sim$. So the two
maps are inverse to each other, and both are bijective by {prf:ref}`prop-one-sided-inverses-of-maps`(3).
:::

:::{prf:theorem} Maps on a quotient set
:label: thm-map-factorisation

Let $f\colon X\to Y$ be a map.

1. The relation $\sim_f$ on $X$ with $x\sim_fx'$ if and only if $f(x)=f(x')$ is an equivalence relation. Its classes are the nonempty
   fibres of $f$.
1. Let $\sim$ be an equivalence relation on $X$ with the projection $\pi\colon X\to X/{\sim}$. There is a map
   $\overline{f}\colon X/{\sim}\to Y$ with $\overline{f}\circ\pi=f$ if and only if $x\sim x'$ implies $f(x)=f(x')$ for all $x,x'\in X$. Then
   $\overline{f}$ is unique, its image is $f(X)$, and it is injective if and only if $\sim$ is the relation $\sim_f$.
1. The map from $X/{\sim_f}$ to $f(X)$ that sends $[x]$ to $f(x)$ is a bijection. So $f$ is the composite of the projection from $X$ to
   $X/{\sim_f}$, this bijection, and the inclusion of $f(X)$ in $Y$.
1. Let $R$ be a relation on $X$ such that $x\mathrel{R}x'$ implies $f(x)=f(x')$, and let $\sim$ be the equivalence closure of $R$. Then
   $x\sim x'$ implies $f(x)=f(x')$.
:::

:::{prf:proof}
(1) The three properties of an equivalence relation hold for $\sim_f$ because they hold for equality in $Y$. The class of $x$ is the fibre
over $f(x)$.

(2) If $\overline{f}$ exists and $x\sim x'$, then $f(x)=\overline{f}([x])=\overline{f}([x'])=f(x')$. Conversely, suppose that $f$ has the same
value at equivalent elements. Then $f$ has only one value on every class, and $\overline{f}(C)$ can be defined as the value of $f$ on the class
$C$. The condition $\overline{f}\circ\pi=f$ says that $\overline{f}([x])=f(x)$ for all $x\in X$. So $\overline{f}$ is unique, and its image is
$f(X)$. The map $\overline{f}$ is injective if and only if $f(x)=f(x')$ implies $[x]=[x']$, that is, $x\sim x'$, by
{prf:ref}`thm-equivalence-relations-partitions`(1). Since $x\sim x'$ implies $f(x)=f(x')$, this means that $\sim$ and $\sim_f$ are equal.

(3) This is (2) for the relation $\sim_f$.

(4) By (1), $\sim_f$ is an equivalence relation, and it contains $R$. The equivalence closure of $R$ is the least equivalence relation that
contains $R$, by {prf:ref}`prop-relation-closures`(1). So it is contained in $\sim_f$.
:::

When a map on a quotient set is defined by a formula for representatives, one has to check the condition in
{prf:ref}`thm-map-factorisation`(2), that is, that the value does not depend on the choice of the representative. The map is then called
well defined. The same question arises for operations.

:::{prf:proposition} Operations on a quotient set
:label: prop-operations-on-quotient-set

Let $\sim$ be an equivalence relation on a set $X$, and let $(x,y)\mapsto x*y$ be a map from $X\times X$ to $X$.

1. There is an operation on $X/{\sim}$ with $[x]*[y]=[x*y]$ for all $x,y\in X$ if and only if $x\sim x'$ and $y\sim y'$ imply
   $x*y\sim x'*y'$. Then the operation is unique. This condition holds if and only if $x\sim x'$ implies $x*y\sim x'*y$ and
   $y*x\sim y*x'$ for all $y\in X$.
1. Let the condition in (1) hold. If the operation on $X$ is associative or commutative, then so is the operation on $X/{\sim}$. If $e$ is
   an identity element of $X$, then $[e]$ is an identity element of $X/{\sim}$. If also $y$ is an inverse of $x$, then $[y]$ is an inverse of
   $[x]$. In particular, if $X$ is a group, then $X/{\sim}$ is a group.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-equivalence-relations-partitions`(1) the formula $[x]*[y]=[x*y]$ defines an operation if and only if $[x]=[x']$ and
$[y]=[y']$ imply $[x*y]=[x'*y']$, which is the stated condition. The formula determines the operation, because every class has the form $[x]$.
The condition with one variable is the case in which one of the two elements does not change, as $y\sim y$. Conversely, if it holds and
$x\sim x'$ and $y\sim y'$, then $x*y\sim x'*y\sim x'*y'$.

(2) If the operation on $X$ is associative, then $([x]*[y])*[z]=[(x*y)*z]=[x*(y*z)]=[x]*([y]*[z])$. In the same way, the equations $x*y=y*x$,
$e*x=x=x*e$, and $x*y=e=y*x$ between elements of $X$ give the same equations between their classes.
:::

The relations in {prf:ref}`prop-operations-on-quotient-set` are the congruences of universal algebra; for several operations and
relations at the same time see {prf:ref}`def-structure-congruence` and {prf:ref}`prop-quotient-structure`.

:::{prf:example} Relations that are or are not equivalence relations
:label: ex-equivalence-relations

1. Let $n\geq1$. For integers $x$ and $y$ let $x\equiv y$ if $n$ divides $x-y$. This is an equivalence relation. Every class contains
   exactly one of the numbers $0,1,\dots,n-1$, namely the remainder of its elements on division by $n$. So the quotient set
   $\mathbb{Z}/n\mathbb{Z}$ has $n$ elements. If $x\equiv x'$, then $n$ divides $(x+y)-(x'+y)=x-x'$ and $xy-x'y=(x-x')y$. So the addition and
   the multiplication of integers give operations on $\mathbb{Z}/n\mathbb{Z}$. For $n=3$ the map $m\mapsto[2^m]$ from $\mathbb{N}$ to
   $\mathbb{Z}/3\mathbb{Z}$ does not give a map on the classes of the exponents, because $0\equiv3$, but $[2^0]=[1]$ and $[2^3]=[2]$.
1. Let $X$ be the set of pairs $(a,b)$ of integers with $b\neq0$, and let $(a,b)\sim(c,d)$ if $ad=bc$. The map $(a,b)\mapsto a/b$ from $X$
   to $\mathbb{Q}$ is surjective, and $a/b=c/d$ if and only if $ad=bc$. So $\sim$ is an equivalence relation, and $X/{\sim}$ is in bijection
   with $\mathbb{Q}$. The rational numbers can be constructed from the integers in this way. Then one has to prove without fractions that
   $\sim$ is transitive: if $ad=bc$ and $cf=de$, then $adf=bcf=bde$, and so $af=be$ because $d\neq0$.
1. On $\mathbb{R}^2\setminus\{0\}$ let $v\sim w$ if $w=\lambda v$ for a real number $\lambda\neq0$. The class of $v$ is the line through $0$
   and $v$ without the point $0$. The elements $(1,t)$ with $t\in\mathbb{R}$, together with $(0,1)$, form a set of representatives. The
   quotient set is the real projective line.
1. The empty relation on a nonempty set is symmetric and transitive, but it is not reflexive. From $x\sim y$ one obtains $y\sim x$ and so
   $x\sim x$, but this needs an element $y$ with $x\sim y$. A symmetric and transitive relation on $X$ is an equivalence relation on the
   set of those $x\in X$ that are related to at least one element.
1. On $\mathbb{Z}$ let $x\mathrel{R}y$ if $|x-y|\leq1$. This relation is reflexive and symmetric. It is not transitive, because
   $0\mathrel{R}1$ and $1\mathrel{R}2$, but $0$ and $2$ are not related.
:::

Partial orders, chains, upper bounds, and maximal and minimal elements are those of {prf:ref}`def-chain-partial-order`. In a partially
ordered set one has to distinguish the elements that have nothing above them from the elements that are above all others.

:::{prf:definition} Total order, greatest element, supremum
:label: def-total-order-supremum

Let $P$ be a partially ordered set. Two elements $x,y\in P$ are *comparable* if $x\leq y$ or $y\leq x$. The order is *total*, and $P$
is *totally ordered*, if any two elements are comparable. A *linear extension* of the order $\leq$ is a total order $\preceq$ on the
set $P$ such that $x\leq y$ implies $x\preceq y$.

Let $A\subseteq P$. A *greatest element* of $A$ is an element $a\in A$ with $x\leq a$ for all $x\in A$, and a *least element* of $A$
is an element $a\in A$ with $a\leq x$ for all $x\in A$. A *lower bound* of $A$ is an element $u\in P$ with $u\leq x$ for all $x\in A$. A
*supremum* of $A$ in $P$ is a least element of the set of upper bounds of $A$, and an *infimum* of $A$ in $P$ is a greatest element
of the set of lower bounds of $A$.
:::

If the order is total, then the relation $<$ is a linear order in the sense of {prf:ref}`def-well-order`, and every linear order arises
in this way. The order with $x\leq'y$ if and only if $y\leq x$ is again a partial order, and it exchanges greatest with least elements, maximal
with minimal elements, and suprema with infima. So it is enough to prove one half of the following statements.

:::{prf:proposition} Greatest elements and maximal elements
:label: prop-greatest-and-maximal-elements

Let $P$ be a partially ordered set, and let $A\subseteq P$.

1. The set $A$ has at most one greatest element. If $a$ is the greatest element of $A$, then $a$ is the only maximal element of $A$, and
   $a$ is the supremum of $A$.
1. If $P$ is totally ordered, then every maximal element of $A$ is the greatest element of $A$.
1. The set $A$ has at most one supremum. An element $s\in P$ is the supremum of $A$ if and only if, for every $u\in P$, the element $u$ is an
   upper bound of $A$ if and only if $s\leq u$.
:::

:::{prf:proof}
(1) If $a$ and $b$ are greatest elements of $A$, then $a\leq b$ and $b\leq a$, and so $a=b$. Let $a$ be the greatest element of $A$. If
$a\leq x$ for some $x\in A$, then $x\leq a$, and so $x=a$. Hence $a$ is maximal in $A$. If $m$ is maximal in $A$, then $m\leq a$ implies
$m=a$. The element $a$ is an upper bound of $A$, and $a\leq u$ for every upper bound $u$ of $A$, because $a\in A$.

(2) Let $m$ be maximal in $A$, and let $x\in A$. If $m\leq x$, then $x=m$. Otherwise $x\leq m$.

(3) A supremum is the least element of a set, so it is unique by (1). Let $s$ be the supremum of $A$. If $s\leq u$, then $x\leq s\leq u$ for
all $x\in A$, so $u$ is an upper bound. If $u$ is an upper bound, then $s\leq u$. Conversely, let $s$ have the stated property. From $s\leq s$
it follows that $s$ is an upper bound of $A$, and it is the least one.
:::

A set with only one maximal element need not have a greatest element. For example, take the integers with their usual order and one more
element that is comparable only with itself. This element is the only maximal element. For finite sets this cannot happen.

:::{prf:theorem} Finite partially ordered sets
:label: thm-finite-partial-orders

Let $P$ be a finite partially ordered set.

1. For every $x\in P$ there are a maximal element $m$ and a minimal element $m'$ of $P$ with $m'\leq x\leq m$. In particular, if $P$ is not
   empty, then it has a maximal and a minimal element.
1. If $P$ has exactly one maximal element, then this is the greatest element of $P$.
1. Let $P$ have $n$ elements. They can be listed as $x_1,\dots,x_n$ in such a way that $x_i\leq x_j$ implies $i\leq j$. In particular, the
   order of $P$ has a linear extension.
:::

:::{prf:proof}
(1) For $y\in P$ let $c(y)$ be the number of elements $z$ with $y\leq z$. Among the finitely many elements $y$ with $x\leq y$ let $m$ be one
for which $c(m)$ is as small as possible. Suppose that $m\leq z$ and $z\neq m$. Then $x\leq z$. Every element above $z$ is above $m$, and $m$
itself is above $m$ but not above $z$. So $c(z)<c(m)$, a contradiction. Hence $m$ is maximal. The claim for $m'$ is the same claim for the
reversed order.

(2) Let $m$ be the only maximal element. By (1), every $x\in P$ lies below a maximal element, and so $x\leq m$.

(3) We use induction on $n$. For $n=0$ there is nothing to do. Let $n\geq1$. By (1) there is a maximal element $x_n$ of $P$. By induction the
elements of $P\setminus\{x_n\}$ can be listed as $x_1,\dots,x_{n-1}$ in the required way. If $x_n\leq x_j$, then $x_j=x_n$, and so $j=n$. So
the list $x_1,\dots,x_n$ has the required property. The relation with $x_i\preceq x_j$ if and only if $i\leq j$ is a linear extension.
:::

:::{prf:example} The divisors of $12$
:label: ex-divisors-of-twelve

Divisibility is a partial order on the set $D=\{1,2,3,4,6,12\}$. It is not total, because neither of $2$ and $3$ divides the other. The least
element is $1$, and the greatest element is $12$. The upper bounds of $\{2,3\}$ in $D$ are $6$ and $12$, so its supremum is $6$, the least
common multiple. The infimum of $\{4,6\}$ is $2$, the greatest common divisor.

The subset $\{2,3,4,6\}$ has the maximal elements $4$ and $6$ and the minimal elements $2$ and $3$. It has no greatest and no least
element. The set $\{2,3\}$ has no supremum in the partially ordered set $\{1,2,3\}$.

A linear extension of $D$ begins with $1$ and ends with $12$. Between them $2$ must come before $4$ and $6$, and $3$ must come before $6$. If
$2$ comes first, then the other three can follow as $3,4,6$, as $3,6,4$, or as $4,3,6$. If $3$ comes first, then $2$ comes next, followed by
$4,6$ or by $6,4$. So $D$ has five linear extensions. One of them is the usual order of the integers.
:::

The set $\mathbb{N}$ is totally ordered with the least element $0$. Every $n\in\mathbb{N}$ has a successor $n+1$, and every natural number
other than $0$ is a successor. The principle of induction is the condition (a) in the next theorem. It is part of the description of the
natural numbers, and it can be used in several forms.

:::{prf:theorem} Forms of the induction principle
:label: thm-induction-principles

Let $N$ be a totally ordered set with a least element $0$. Suppose that every $n\in N$ has a successor $n+1$, which means that $n<n+1$ and
that there is no $k\in N$ with $n<k<n+1$, and that every element of $N$ other than $0$ is a successor. Then the following conditions are
equivalent.

- (a) If $A\subseteq N$ contains $0$, and if $n\in A$ implies $n+1\in A$ for all $n\in N$, then $A=N$.
- (b) Let $A\subseteq N$ be such that, for every $n\in N$, if all $k<n$ belong to $A$, then $n\in A$. Then $A=N$.
- (c) Every nonempty subset of $N$ has a least element.

The set $\mathbb{N}$ has these properties. Moreover, every nonempty subset of $\mathbb{N}$ that has an upper bound has a greatest element.
:::

:::{prf:proof}
Let (a) hold, and let $A$ be as in (b). Let $B$ be the set of all $n\in N$ such that every $k\leq n$ belongs to $A$. There is no $k<0$, so
$0\in A$ by the assumption on $A$, and hence $0\in B$. Let $n\in B$. If $k<n+1$, then $n<k$ is impossible, and so $k\leq n$ and $k\in A$. By the
assumption on $A$ we obtain $n+1\in A$, and so $n+1\in B$. By (a), $B=N$, and so $A=N$.

Let (b) hold, and let $C\subseteq N$ be a subset without a least element. Let $A=N\setminus C$. If all $k<n$ belong to $A$, then $n\in A$,
because otherwise $n$ would be the least element of $C$. By (b), $A=N$, and so $C$ is empty.

Let (c) hold, and let $A$ be as in (a). Suppose that $A\neq N$. Then $N\setminus A$ has a least element $c$. Since $0\in A$, we have
$c\neq0$, and so $c=n+1$ for some $n\in N$. From $n<c$ it follows that $n\in A$, and then $c=n+1\in A$, a contradiction.

For $N=\mathbb{N}$ condition (a) is the principle of induction. Let $A$ be a nonempty subset of $\mathbb{N}$ with an upper bound. By (c) the
set of upper bounds of $A$ has a least element $u$. Suppose that $u\notin A$. Then $a<u$ for all $a\in A$. Since $A$ is not empty, $u\neq0$,
and so $u=n+1$ for some $n\in\mathbb{N}$. Hence $a\leq n$ for all $a\in A$, and $n$ is an upper bound of $A$ with $n<u$, a contradiction. So
$u\in A$, and $u$ is the greatest element of $A$.
:::

A property that holds for a number $n_0$, and that passes from $n$ to $n+1$ for every $n\geq n_0$, holds for all $n\geq n_0$: apply (a) to the
set of all $m\in\mathbb{N}$ such that $n_0+m$ has the property. A proof by condition (b), as in {prf:ref}`thm-well-founded-induction`, works
for every relation in which each nonempty set has a minimal element.

:::{prf:theorem} Definition by recursion
:label: thm-recursion-natural-numbers

Let $X$ be a set, let $a\in X$, and let $g\colon\mathbb{N}\times X\to X$ be a map. There is exactly one map $f\colon\mathbb{N}\to X$ with
$$
f(0)=a\qquad\text{and}\qquad f(n+1)=g(n,f(n))\quad\text{for all }n\in\mathbb{N}.
$$
:::

:::{prf:proof}
We first prove by induction on $n$ that there is exactly one map $f_n\colon\{0,\dots,n\}\to X$ with $f_n(0)=a$ and $f_n(k+1)=g(k,f_n(k))$ for all
$k<n$. For $n=0$ the only such map sends $0$ to $a$. Suppose that the claim holds for $n$. The restriction of a map $f_{n+1}$ of the required
kind to $\{0,\dots,n\}$ must be $f_n$, and its value at $n+1$ must be $g(n,f_n(n))$. So there is at most one such map, and these two conditions
define one.

We have also seen that $f_{n+1}$ extends $f_n$. Let $f(n)=f_n(n)$. Then $f(0)=a$, and
$f(n+1)=f_{n+1}(n+1)=g(n,f_{n+1}(n))=g(n,f_n(n))=g(n,f(n))$. If $f'$ is another map with the required properties, then its restriction to
$\{0,\dots,n\}$ is $f_n$ for every $n$, and so $f'(n)=f_n(n)=f(n)$.
:::

The value $f(n+1)$ may also depend on all earlier values $f(0),\dots,f(n)$. This is the case of the order of $\mathbb{N}$ in
{prf:ref}`thm-well-founded-induction`(2).

:::{prf:example} Definitions by recursion
:label: ex-recursion

1. For $X=\mathbb{N}$, $a=1$, and $g(n,x)=(n+1)x$ the theorem gives the factorials: $f(0)=1$ and $f(n+1)=(n+1)f(n)$, so $f(n)=n!$. The first
   values are $1,1,2,6,24$.
1. Let $h\colon Y\to Y$ be a map. The maps $h^n$ with $h^0=\operatorname{id}_Y$ and $h^{n+1}=h\circ h^n$ are defined by recursion in the set
   of all maps from $Y$ to $Y$. We have $h^{m+n}=h^m\circ h^n$ for all $m,n\in\mathbb{N}$, by induction on $m$: this is clear for $m=0$, and
   $h^{(m+1)+n}=h\circ h^{m+n}=h\circ h^m\circ h^n=h^{m+1}\circ h^n$.
1. The conditions $u_0=0$, $u_1=1$, and $u_{n+2}=u_{n+1}+u_n$ use two earlier values. Let $X=\mathbb{N}\times\mathbb{N}$, $a=(0,1)$, and
   $g(n,(x,y))=(y,x+y)$. Then $f(n)=(u_n,u_{n+1})$, and the sequence begins with $0,1,1,2,3,5,8$. Here the form (b) of induction is useful. For
   example, $u_n<2^n$ holds for $n=0$ and for $n=1$, and if it holds for $n$ and $n+1$, then $u_{n+2}<2^{n+1}+2^n<2^{n+2}$.
:::

% history

Dedekind's essay of 1888 treats maps between arbitrary sets. It proves the rules for the images of
unions and intersections, and it distinguishes the maps that send different elements to different
images (nos. 21–31 of {cite}`Dedekind1888`). It also divides the sets into classes, where two sets
are in the same class if there is a bijection between them (no. 34 of {cite}`Dedekind1888`). In
the same essay Dedekind proves the principle of induction, the existence of a least number in
every set of natural numbers, and the theorem on the definition of a map by induction, from a
description of the natural numbers by a map of a set to itself (nos. 59, 80, 96, and 126 of
{cite}`Dedekind1888`).

Partially ordered sets are defined in Hausdorff's book of 1914, where the ordered sets are the
special case without incomparable elements (Chapter VI, §1, pp. 139–140 of {cite}`Hausdorff1914`).
Birkhoff proved in his book on lattices that every finite set of elements of a partially ordered
set has minimal and maximal members (Chapter I, Theorem 4, p. 8 of {cite}`Birkhoff1948`). That
every partial order can be extended to a total order, also on an infinite set, is a theorem of
Szpilrajn of 1930 ({cite}`Szpilrajn1930`; p. 44 of {cite}`Birkhoff1948`).

Maps, equivalence relations, orders, and definitions by recursion are treated in the textbooks of
set theory of Enderton (Chapters 3 and 4 of {cite}`Enderton1977`) and of Hrbacek and Jech
(Chapters 2 and 3 of {cite}`HrbacekJech1999`), and in the algebra books of Artin (Section 2.7 of
{cite}`Artin2011`) and Knapp (Appendix of {cite}`Knapp2016a`). Operations on quotient sets are in
Bourbaki's *Algèbre* (Chapter I, §1, no. 6 of {cite}`Bourbaki1970Algebre`), and the linear
extensions of a finite partially ordered set are studied in Stanley's book (Section 3.5 of
{cite}`Stanley2012`).

% formalisation-note

Most statements of this page are in Mathlib. The files on maps are by Jeremy Avigad, Leonardo de Moura, Johannes Hölzl, and Mario
Carneiro. Equivalence relations and their quotient sets were formalised by Amelia Livingston and Bryan Gin-ge Chen, partitions by the same
authors with Patrick Massot, Wen Yang, and Johan Commelin, and quotients of sets with an operation by Amelia Livingston. The file
`Mathlib/Order/Extension/Linear.lean` by Bhavik Mehta contains the theorem that every partial order has a linear extension, without
the hypothesis that the set is finite. {prf:ref}`thm-finite-partial-orders`(2), on a finite partially ordered set with exactly one maximal
element, was not found in Mathlib or in Tau Ceti.

Induction and recursion on the natural numbers are part of the language Lean itself: the type of the natural numbers is defined by $0$ and the
successor, and the principle of recursion comes with this definition.
