(sec-invariant-basis-number)=
# Invariant basis number and rank conditions

A ring has invariant basis number if any two bases of a free module over it have the same number of elements, as is the case for vector
spaces. The stronger rank conditions bound the number of elements of a basis, or of any linearly independent family, by the number of
elements of a spanning family.

Fields, nonzero commutative rings, and nonzero noetherian rings have all these properties. They fail for the ring $E$ of all linear maps
$W\to W$ of a vector space $W$ of infinite dimension: the $E$-modules $E$ and $E^2$ are isomorphic, so the module $E$ has a basis with one
element and a basis with two elements.

This page contains the three conditions ({prf:ref}`def-rank-conditions`) with equivalent forms in terms of matrices and linear equations
({prf:ref}`prop-reformulations-of-the-rank-conditions`) and the implications between them
({prf:ref}`prop-relations-between-the-rank-conditions`); the Orzech property ({prf:ref}`def-orzech-property`), under which surjective
endomorphisms of finitely generated modules are bijective ({prf:ref}`prop-consequences-of-the-orzech-property`); the theorem that left
noetherian rings and commutative rings have this property ({prf:ref}`thm-commutative-rings-orzech-property`); rings that separate the
conditions ({prf:ref}`ex-rings-with-different-rank-conditions`); the cardinality of bases, also of infinite ones
({prf:ref}`thm-cardinality-of-bases`); the rank of a module over any ring ({prf:ref}`def-rank-of-a-module`), with bounds for independent
families ({prf:ref}`prop-independent-and-spanning-families` and {prf:ref}`ex-maximal-independent-families`); the rank of free modules and of
the modules constructed from them ({prf:ref}`prop-rank-of-free-modules`); spanning families with as many elements as the rank
({prf:ref}`prop-spanning-families-of-rank-many-elements`); the ranks of submodules and quotients
({prf:ref}`prop-rank-of-submodules-and-quotients`); and the strong rank condition for group rings. The group ring of an amenable group
inherits this condition from the ring of coefficients ({prf:ref}`prop-group-rings-of-amenable-groups`), and it fails for all other groups
when the coefficients are in a field ({prf:ref}`thm-strong-rank-condition-for-group-rings`). So over a field it characterises the amenable
groups ({prf:ref}`cor-amenability-and-the-strong-rank-condition`). {prf:ref}`thm-strong-rank-condition-for-group-rings` is stated without
proof; for groups with a free subgroup on two generators a short proof is given in {prf:ref}`ex-group-rings-with-free-subgroups`.

**Conventions.** On this page $R$ is a ring with unit element, which need not be commutative and may be the zero ring. A subring
contains the unit element of the ring, and homomorphisms of rings preserve unit elements. Modules are *left* modules over $R$ unless
it is said otherwise. A right $R$-module is the same as a left module over the opposite ring $R^{\mathrm{op}}$, so every definition and
every result has a version for right modules, and the word *right* refers to it. [](#sec-grothendieck-group-of-a-ring) uses
right modules. By {prf:ref}`prop-relations-between-the-rank-conditions`(3) this makes no difference for the invariant basis number
and for the rank condition, but it does for the strong rank condition and for the Orzech property.

The letters $m$ and $n$ stand for integers $\geq0$. The set of matrices with $m$ rows, $n$ columns, and entries in $R$ is $M_{m,n}(R)$, and
$1_n$ is the unit matrix with $n$ rows. The elements of $R^n$ are written as rows. A family $(x_i)_{i\in I}$ in a module $M$ is
*linearly independent* if $\sum_{i\in I}r_ix_i=0$, with $r_i\in R$ and $r_i=0$ for all but finitely many $i$, implies $r_i=0$ for every
$i\in I$. It *spans* $M$ if every element of $M$ is such a sum, and it is a *basis* of $M$ if it is linearly independent and spans
$M$. A subset of $M$ has one of these properties if the family of its elements has it. A module with a basis is *free*, and
$R^{(I)}$ is the free module of the families $(r_i)_{i\in I}$ in $R$ with $r_i=0$ for all but finitely many $i$. If $(b_i)_{i\in I}$ is a
basis of $M$, then for every family $(y_i)_{i\in I}$ in a module $N$ there is exactly one linear map $f\colon M\to N$ with $f(b_i)=y_i$ for
every $i$. It is injective if and only if $(y_i)_{i\in I}$ is linearly independent, and surjective if and only if $(y_i)_{i\in I}$ spans
$N$. In particular $M\cong R^{(I)}$. If $R\neq0$, the members of a linearly independent family are distinct and not $0$. Over the zero ring
every module is $0$, and every family in it is a basis.

(sec-the-three-rank-conditions)=
## The three conditions

:::{prf:definition} Invariant basis number and rank conditions
:label: def-rank-conditions

Let $R$ be a ring.

- $R$ has *invariant basis number* if $R^m\cong R^n$ implies $m=n$ for all $m,n\in\mathbb{N}$.
- $R$ satisfies the *rank condition* if for all $m,n\in\mathbb{N}$ the existence of a surjective linear map $R^n\to R^m$ implies $m\leq n$.
- $R$ satisfies the *left strong rank condition* if for all $m,n\in\mathbb{N}$ the existence of an injective linear map $R^m\to R^n$ implies
  $m\leq n$.

The zero ring has none of these properties, since its modules $R^0$ and $R^1$ are isomorphic.
:::

:::{prf:proposition} Reformulations of the rank conditions
:label: prop-reformulations-of-the-rank-conditions

Let $R$ be a ring.

1. $R$ has invariant basis number if and only if $AB=1_m$ and $BA=1_n$ with $A\in M_{m,n}(R)$ and $B\in M_{n,m}(R)$ imply $m=n$.
1. The following conditions are equivalent: $R$ satisfies the rank condition; $AB=1_m$ with $A\in M_{m,n}(R)$ and $B\in M_{n,m}(R)$
   implies $m\leq n$; there is no $n\in\mathbb{N}$ with a surjective linear map $R^n\to R^{n+1}$; for every $n\in\mathbb{N}$ there is a
   finitely generated $R$-module that is not spanned by $n$ elements.
1. The following conditions are equivalent: $R$ satisfies the left strong rank condition; every system of linear equations

   $$
   x_1a_{1j}+x_2a_{2j}+\dots+x_ma_{mj}=0\qquad(1\leq j\leq n)
   $$

   with coefficients $a_{ij}\in R$ and more unknowns than equations, $m>n$, has a solution $(x_1,\dots,x_m)\neq0$ in $R^m$; there is no
   $n\in\mathbb{N}$ with an injective linear map $R^{n+1}\to R^n$; there is no $n\in\mathbb{N}$ with an injective linear map
   $R^{(\mathbb{N})}\to R^n$.
:::

:::{prf:proof}
The linear maps $R^m\to R^n$ are the maps $x\mapsto xA$ with $A\in M_{m,n}(R)$, where the rows of $A$ are the images of the standard basis
of $R^m$. If $B\in M_{n,p}(R)$, then $x\mapsto xAB$ is the map $x\mapsto xA$ followed by $y\mapsto yB$.

(1) So an isomorphism $R^m\to R^n$ and its inverse are given by matrices $A$ and $B$ with $AB=1_m$ and $BA=1_n$, and conversely.

(2) Let $B\in M_{n,m}(R)$. The map $R^n\to R^m$, $y\mapsto yB$, is surjective if and only if $AB=1_m$ for some $A\in M_{m,n}(R)$: if it is
surjective, choose as the rows of $A$ elements of $R^n$ whose images are the rows of $1_m$; if $AB=1_m$, then $x\in R^m$ is the image of
$xA$. So the first two conditions are equivalent. A surjective linear map $R^n\to R^m$ with $m>n$, followed by the map
$R^m\to R^{n+1}$ that forgets the last $m-n-1$ coordinates, is a surjective linear map $R^n\to R^{n+1}$. So the first and the third
condition are equivalent. Let $f\colon R^n\to R^{n+1}$ be surjective. Then for every $k\in\mathbb{N}$ the map $f\times\mathrm{id}$ from
$R^{n+k}=R^n\times R^k$ to $R^{n+1}\times R^k=R^{n+k+1}$ is surjective, and by composition we obtain surjective linear maps $R^n\to R^p$ for
all $p\geq n$. For $p<n$ there is one as well. So all modules $R^p$, and with them all finitely generated modules, are spanned by $n$
elements. Conversely, if all finitely generated modules are spanned by $n$ elements, then so is $R^{n+1}$, and there is a surjective linear
map $R^n\to R^{n+1}$. So the third and the fourth condition are equivalent.

(3) The solutions of the system form the kernel of the map $R^m\to R^n$, $x\mapsto xA$ with $A=(a_{ij})$. So the first two conditions are
equivalent. An injective linear map $R^m\to R^n$ with $m>n$ can be restricted to the elements of $R^m$ whose last $m-n-1$ coordinates are
$0$, and this gives an injective linear map $R^{n+1}\to R^n$. So the first and the third condition are equivalent. An injective linear map
$R^{(\mathbb{N})}\to R^n$ can be restricted to the submodule spanned by the first $n+1$ elements of the standard basis. Conversely let
$f\colon R^{n+1}\to R^n$ be linear and injective. We write $R^{n+1}=R^n\times R$ and put $g(x)=f(x,0)$ for $x\in R^n$ and $y=f(0,1)$.
Then $g\colon R^n\to R^n$ is linear and injective, and $ry+g(x)=f(x,r)=0$ implies $r=0$ and $x=0$. The family $(g^k(y))_{k\in\mathbb{N}}$ is
linearly independent. For this we show by induction on $l$ that $\sum_{k=0}^lr_kg^k(y)=0$ implies $r_0=\dots=r_l=0$. The sum is
$r_0y+g(x)$ with $x=\sum_{k=1}^lr_kg^{k-1}(y)$, so $r_0=0$ and $x=0$, and $r_1=\dots=r_l=0$ by induction. So the linear map
$R^{(\mathbb{N})}\to R^n$ that maps the standard basis to this family is injective.
:::

:::{prf:proposition} Relations between the rank conditions
:label: prop-relations-between-the-rank-conditions

Let $R$ be a ring.

1. The left strong rank condition implies the rank condition, and the rank condition implies invariant basis number.
1. $R$ is stably finite if and only if for every $n\in\mathbb{N}$ every surjective linear map $R^n\to R^n$ is injective. A nonzero
   stably finite ring satisfies the rank condition.
1. $R$ has invariant basis number if and only if $R^{\mathrm{op}}$ has, and $R$ satisfies the rank condition if and only if
   $R^{\mathrm{op}}$ does.
1. Let $R\to S$ be a homomorphism of rings. If $S$ has invariant basis number, then so has $R$, and if $S$ satisfies the rank condition,
   then so does $R$.
:::

:::{prf:proof}
(1) Let $f\colon R^n\to R^m$ be linear and surjective, and let $g\colon R^m\to R^n$ be the linear map that takes each element of the
standard basis of $R^m$ to one of its inverse images under $f$. Then $f(g(x))=x$ for every $x\in R^m$, so $g$ is injective, and the left
strong rank condition gives $m\leq n$. If $R$ satisfies the rank condition and $R^m\cong R^n$, then $m\leq n$ and $n\leq m$.

(2) Let $A\in M_{n,n}(R)$. As in the proof of {prf:ref}`prop-reformulations-of-the-rank-conditions`(2), the map $x\mapsto xA$ is
surjective if and only if $BA=1_n$ for some $B\in M_{n,n}(R)$. If $R$ is stably finite and $BA=1_n$, then also $AB=1_n$, so $xA=0$ implies
$x=xAB=0$. Conversely let all surjective linear maps $R^n\to R^n$ be injective, and let $BA=1_n$. The map $x\mapsto xA$ is surjective, hence
injective. Since $(AB-1_n)A=A(BA)-A=0$, every row of $AB-1_n$ is in its kernel, and $AB=1_n$.

Let $R$ be stably finite, and let $AB=1_m$ with $A\in M_{m,n}(R)$, $B\in M_{n,m}(R)$, and $m>n$. We add $m-n$ columns with entries $0$ to
$A$ and $m-n$ rows with entries $0$ to $B$. The resulting matrices $A',B'\in M_{m,m}(R)$ satisfy $A'B'=AB=1_m$, hence $B'A'=1_m$. The last
row of $B'A'$ is $0$, so $1=0$ in $R$. So if $R\neq0$, then $R$ satisfies the rank condition by
{prf:ref}`prop-reformulations-of-the-rank-conditions`(2).

(3) The transpose of a product $AB$ of matrices over $R$ is the product of the transpose of $B$ and the transpose of $A$, computed over
$R^{\mathrm{op}}$. So there are $A\in M_{m,n}(R)$ and $B\in M_{n,m}(R)$ with $AB=1_m$ if and only if there are such matrices over
$R^{\mathrm{op}}$, and the same is true with the additional equation $BA=1_n$. The claim follows from
{prf:ref}`prop-reformulations-of-the-rank-conditions`(1) and (2).

(4) The images of $A$ and $B$ under the homomorphism satisfy the same equations as $A$ and $B$. So this follows from
{prf:ref}`prop-reformulations-of-the-rank-conditions`(1) and (2) as well.
:::

For the invariant basis number, item (4) is also contained in {prf:ref}`prop-classes-of-free-modules`(3). It is not true for the
strong rank condition: by {prf:ref}`ex-rings-with-different-rank-conditions`(3) a ring that has a homomorphism to a field need not
satisfy it.

(sec-orzech-property)=
## The Orzech property

:::{prf:definition} Orzech property
:label: def-orzech-property

A ring $R$ has the *left Orzech property* if for every finitely generated $R$-module $M$ and every submodule $N$ of $M$ every
surjective linear map $N\to M$ is injective.
:::

The zero ring has this property. The case $N=M$ says that surjective endomorphisms of finitely generated modules are injective.

:::{prf:proposition} Consequences of the Orzech property
:label: prop-consequences-of-the-orzech-property

Let $R$ be a ring with the left Orzech property, and let $M$ be a finitely generated $R$-module.

1. Let $A$ be an $R$-module with an injective linear map $i\colon A\to M$ and a surjective linear map $f\colon A\to M$. Then $f$ is
   bijective.
1. Every surjective endomorphism of $M$ is bijective. In particular $R$ is stably finite.
1. If $L$ is an $R$-module with an injective linear map $M\oplus L\to M$, then $L=0$.
1. If $R\neq0$, then $R$ satisfies the left strong rank condition, and so it satisfies the rank condition and has invariant basis number.
:::

:::{prf:proof}
(1) The map $i(A)\to M$ with $i(a)\mapsto f(a)$ is linear and surjective, so it is injective by the Orzech property. Hence $f$ is injective.

(2) The first statement is (1) for $A=M$ and $i=\mathrm{id}_M$. The second one follows by
{prf:ref}`prop-relations-between-the-rank-conditions`(2).

(3) The projection $M\oplus L\to M$ is surjective with the kernel $L$. By (1) it is injective, so $L=0$.

(4) If $R$ does not satisfy the left strong rank condition, then for some $n$ there is an injective linear map $R^n\oplus R\to R^n$ by
{prf:ref}`prop-reformulations-of-the-rank-conditions`(3), and $R=0$ by (3). The rest is
{prf:ref}`prop-relations-between-the-rank-conditions`(1).
:::

:::{prf:theorem} Noetherian rings and commutative rings have the Orzech property
:label: thm-commutative-rings-orzech-property

Let $R$ be a ring.

1. Let $M$ be a noetherian $R$-module and $N$ a submodule of $M$. Then every surjective linear map $N\to M$ is injective. In particular
   every left noetherian ring has the left Orzech property.
1. If every finite subset of $R$ is contained in a subring of $R$ with the left Orzech property, then $R$ has the left Orzech property.
1. Every commutative ring has the Orzech property. So every surjective endomorphism of a finitely generated module over a commutative
   ring is bijective, and every nonzero commutative ring satisfies the strong rank condition and the rank condition and has invariant basis
   number.
:::

:::{prf:proof}
(1) Let $f\colon N\to M$ be linear and surjective. We put $K_0=0$ and $K_{k+1}=\{x\in N:f(x)\in K_k\}$ for $k\in\mathbb{N}$. These are
submodules of $M$ with $K_1=\ker f$. We have $K_0\subseteq K_1$, and $K_{k-1}\subseteq K_k$ implies $K_k\subseteq K_{k+1}$. So
$K_0\subseteq K_1\subseteq K_2\subseteq\cdots$, and since $M$ is noetherian, there is a $k$ with $K_{k+1}=K_k$. We choose the least such
$k$. Suppose that $k\geq1$, and let $x\in K_k$. As $f$ is surjective, $x=f(y)$ with $y\in N$. Then $y\in K_{k+1}=K_k$, so
$x=f(y)\in K_{k-1}$. Hence $K_k=K_{k-1}$, which contradicts the choice of $k$. So $k=0$, and $\ker f=K_1=K_0=0$. If $R$ is left noetherian,
then every finitely generated $R$-module is noetherian by {prf:ref}`prop-chain-conditions`(4).

(2) Let $M$ be an $R$-module spanned by $x_1,\dots,x_n$, let $N$ be a submodule of $M$, let $f\colon N\to M$ be linear and surjective, and
let $y_0\in N$ with $f(y_0)=0$. We choose $y_1,\dots,y_n\in N$ with $f(y_k)=x_k$ and elements $a_{kj}\in R$ with

$$
y_k=\sum_{j=1}^na_{kj}x_j\qquad(0\leq k\leq n).
$$

Let $S$ be a subring of $R$ that has the left Orzech property and contains all $a_{kj}$. In $M$, regarded as an $S$-module, let $M_0$ be the
$S$-submodule spanned by $x_1,\dots,x_n$, and let $N_0$ be the $S$-submodule spanned by $y_0,y_1,\dots,y_n$. Then $N_0\subseteq M_0$. Since
$f(y_0)=0$ and $f(y_k)=x_k$ for $k\geq1$, the map $f$ restricts to a surjective $S$-linear map $N_0\to M_0$. It is injective by the Orzech
property of $S$, so $y_0=0$.

(3) A subring of a commutative ring that is generated by a finite set is noetherian by {prf:ref}`cor-noetherian-permanence`(3). So the
first statement follows from (1) and (2), and the others follow from {prf:ref}`prop-consequences-of-the-orzech-property`(2) and (4).
:::

An injective endomorphism of a finitely generated module need not be surjective, as the multiplication by $2$ on $\mathbb{Z}$ shows. The
following examples show that none of the implications in {prf:ref}`prop-relations-between-the-rank-conditions`(1) and (2) can be
reversed, and that the strong rank condition and the Orzech property depend on the side.

:::{prf:example} Rings with different rank conditions
:label: ex-rings-with-different-rank-conditions

Let $K$ be a field, and let $W$ be a vector space of infinite dimension over $K$.

1. The ring $\mathrm{End}(W)$ of the linear maps $W\to W$ is not $0$ and does not have invariant basis number.
1. The ring $K\times\mathrm{End}(W)$ satisfies the rank condition and is not stably finite.
1. The ring $K\langle x,y\rangle$ of the polynomials in two noncommuting variables satisfies the rank condition, but neither the left nor
   the right strong rank condition.
1. Let $\Omega$ be the set of the finite words in two letters $p$ and $q$, with the empty word $e$, and let $V$ be a vector space over
   $\mathbb{Q}$ with the basis $\Omega$. For $u,v\in\Omega$ let $E_{u,v}\colon V\to V$ be the linear map that takes $vw$ to $uw$ for
   every $w\in\Omega$ and every word that does not begin with $v$ to $0$. The linear span $A$ of the maps $E_{u,v}$ is a subring of
   $\mathrm{End}(V)$ that has invariant basis number and does not satisfy the rank condition.
1. Let $F=k(t)$ be the field of rational functions over a field $k$, and let $\sigma\colon F\to F$ be the homomorphism over $k$ with
   $\sigma(t)=t^2$. The ring $F[x;\sigma]$ of the polynomials $\sum_ia_ix^i$ with coefficients $a_i\in F$, multiplied with the rule
   $xa=\sigma(a)x$ for $a\in F$, has the left Orzech property, and so it satisfies the left strong rank condition, but it does not satisfy
   the right strong rank condition.
:::

:::{prf:proof}
(1) For $E=\mathrm{End}(W)$ the right modules $E^m$ and $E^n$ are isomorphic for all $m,n\geq1$ by
{prf:ref}`ex-k0-of-an-endomorphism-ring`, and {prf:ref}`prop-relations-between-the-rank-conditions`(3) gives the statement for
left modules.

(2) The projection to $K$ is a homomorphism of rings, and $K$ satisfies the rank condition by
{prf:ref}`thm-commutative-rings-orzech-property`(3). So $K\times\mathrm{End}(W)$ satisfies it by
{prf:ref}`prop-relations-between-the-rank-conditions`(4). As $W$ has an infinite basis, there is an injective linear map
$b\colon W\to W$ that is not surjective, and it has a linear left inverse $a$. Then $ab=1$ and $ba\neq1$ in $\mathrm{End}(W)$, so
$(1,a)(1,b)=(1,1)$ and $(1,b)(1,a)\neq(1,1)$.

(3) The homomorphism $K\langle x,y\rangle\to K$ that maps $x$ and $y$ to $0$ gives the rank condition as in (2). In $fx+gy$ with
$f,g\in K\langle x,y\rangle$ the words that end in $x$ come from $fx$ and those that end in $y$ from $gy$. So $fx+gy=0$ implies $f=g=0$, and
$(f,g)\mapsto fx+gy$ is an injective linear map of left modules from $K\langle x,y\rangle^2$ to $K\langle x,y\rangle$. In the same way
$(f,g)\mapsto xf+yg$ is an injective linear map of right modules.

(4) Consider $E_{u,v}E_{u',v'}$. If $v=u'z$ with $z\in\Omega$, this product maps $v'zw$ to $uw$ and all words that do not begin with $v'z$
to $0$, so it is $E_{u,v'z}$. If $u'=vz$, it maps $v'w$ to $uzw$ and all words that do not begin with $v'$ to $0$, so it is $E_{uz,v'}$. If
neither of the words $v$ and $u'$ begins with the other one, no word begins with both, and the product is $0$. So $A$ is closed under
multiplication, and it contains the identity $E_{e,e}$.

The maps $E_{u,v}$ are linearly independent. Suppose that $\sum c_{u,v}E_{u,v}=0$ with finitely many coefficients $c_{u,v}\neq0$, at least
one, and let $v$ be a word of least length with $c_{u,v}\neq0$ for some $u$. If $c_{u',v'}\neq0$ and $E_{u',v'}(v)\neq0$, then $v$ begins
with $v'$, and $v'=v$ because $v'$ is not shorter than $v$. So the value of the sum at $v$ is $\sum_uc_{u,v}u$, which is not $0$. This is a
contradiction.

So there is a linear map $\tau\colon A\to\mathbb{Q}$ with $\tau(E_{u,u})=1$ and $\tau(E_{u,v})=0$ for $u\neq v$. By the formulas for the
products, $\tau(E_{u,v}E_{u',v'})$ is $1$ if there is a $z\in\Omega$ with $v=u'z$ and $u=v'z$, or with $u'=vz$ and $v'=uz$, and it is $0$
otherwise. This condition does not change if $(u,v)$ and $(u',v')$ are exchanged. So $\tau(ab)=\tau(ba)$ for all $a,b\in A$. If
$X\in M_{m,n}(A)$ and $Y\in M_{n,m}(A)$ satisfy $XY=1_m$ and $YX=1_n$, then

$$
m=\sum_{i=1}^m\sum_{j=1}^n\tau(X_{ij}Y_{ji})=\sum_{j=1}^n\sum_{i=1}^m\tau(Y_{ji}X_{ij})=n.
$$

So $A$ has invariant basis number by {prf:ref}`prop-reformulations-of-the-rank-conditions`(1). On the other hand

$$
\begin{pmatrix}E_{e,p}\\ E_{e,q}\end{pmatrix}\begin{pmatrix}E_{p,e}&E_{q,e}\end{pmatrix}
=\begin{pmatrix}E_{e,e}&0\\ 0&E_{e,e}\end{pmatrix}=1_2,
$$

and $A$ does not satisfy the rank condition by {prf:ref}`prop-reformulations-of-the-rank-conditions`(2).

(5) Let $L\neq0$ be a left ideal of $R=F[x;\sigma]$, and let $g\in L$ be an element of least degree $m$ among those that are not $0$, with
the leading coefficient $b$. If $f\in L$ has the degree $n\geq m$ and the leading coefficient $a$, then
$f-a\sigma^{n-m}(b)^{-1}x^{n-m}g$ is an element of $L$ which is $0$ or has a degree less than $n$, because
$x^{n-m}bx^m=\sigma^{n-m}(b)x^n$ and $\sigma$ is injective. After finitely many such steps we obtain $h\in R$ such that $f-hg\in L$ is $0$
or has a degree less than $m$. So $f=hg$, and $L=Rg$. By {prf:ref}`prop-chain-conditions`(1) the ring $R$ is left noetherian. So it
has the left Orzech property by {prf:ref}`thm-commutative-rings-orzech-property`(1), and it satisfies the left strong rank condition by
{prf:ref}`prop-consequences-of-the-orzech-property`(4).

The map $R^2\to R$, $(f,g)\mapsto xf+txg$, is linear for right modules. If $f=\sum_if_ix^i$ and $g=\sum_ig_ix^i$ with $xf+txg=0$, then
$\sigma(f_i)+t\sigma(g_i)=0$ for every $i$. If $g_i\neq0$, then $t=-\sigma(f_i/g_i)$ is in $\sigma(F)=k(t^2)$, which is false. So $g_i=0$
and $f_i=0$ for every $i$, the map is injective, and $R$ does not satisfy the right strong rank condition.
:::

A domain $R$ satisfies the right strong rank condition if and only if it is a right Ore domain ({prf:ref}`def-ore-domain`). If it is
not right Ore, then $aR\cap bR=0$ for some $a,b\neq0$, and $(f,g)\mapsto af+bg$ is an injective linear map of right modules from $R^2$ to
$R$. If it is right Ore, it is contained in a division ring of right fractions ({prf:ref}`cor-ore-domain`). Over this division ring,
$n+1$ elements of the right module $R^n$ are linearly dependent, and the coefficients of a dependence relation can be written with a common
denominator on the right, which can be cancelled.

(sec-cardinality-of-bases)=
## Bases and their cardinality

:::{prf:theorem} Cardinality of bases
:label: thm-cardinality-of-bases

Let $R$ be a nonzero ring, let $M$ be an $R$-module with a basis $(b_i)_{i\in I}$, and let $S$ be a subset of $M$ that spans $M$.

1. If $S$ is finite, then $I$ is finite. If $I$ is infinite, then $|I|\leq|S|$.
1. If $M$ has an infinite basis, then all bases of $M$ are infinite and have the same cardinality.
1. If $R$ satisfies the rank condition, then $|I|\leq|S|$ in all cases.
1. If $R$ has invariant basis number, then any two bases of $M$ have the same cardinality.
:::

:::{prf:proof}
(1) For $s\in S$ let $I_s$ be the finite set of the $i\in I$ such that the coefficient of $b_i$ in the expression of $s$ in the basis is not
$0$, and let $I'=\bigcup_{s\in S}I_s$. Every element of $M$ is a linear combination of elements of $S$, and so of the $b_i$ with $i\in I'$.
If there were an $i\in I\setminus I'$, then $b_i$ would be a linear combination of the $b_j$ with $j\in I'$, which contradicts the linear
independence of the basis as $1\neq0$ in $R$. So $I=I'$. If $S$ is finite, then $I$ is a finite union of finite sets. If $I$ is infinite,
then $S$ is infinite, and $|I|\leq|S|$ by {prf:ref}`thm-cardinal-absorption`(3).

(2) Let $(b_i)_{i\in I}$ be an infinite basis and $(c_j)_{j\in J}$ another basis. The elements $c_j$ are distinct, so $S=\{c_j:j\in J\}$ has
the cardinality $|J|$. By (1) the set $J$ is infinite and $|I|\leq|J|$. By symmetry $|J|\leq|I|$, so $|I|=|J|$.

(3) By (1) we may assume that $I$ and $S$ are finite, with $m$ and $n$ elements. The linear map $R^n\to M$ that takes the standard basis to
the elements of $S$ is surjective, and $M\cong R^m$. So $m\leq n$.

(4) By (2) we may assume that both bases are finite, with $m$ and $n$ elements. Then $R^m\cong M\cong R^n$, so $m=n$.
:::

So the invariant basis number concerns only finite bases. If a nonzero ring does not have it, then some free module has two finite bases
with different numbers of elements, but every infinite basis of a module still has as many elements as any other basis.

(sec-rank-of-a-module)=
## The rank of a module

:::{prf:definition} Rank of a module
:label: def-rank-of-a-module

Let $M$ be a module over a ring $R$. The *rank* $\operatorname{rank}M=\operatorname{rank}_RM$ of $M$ is the supremum of the
cardinalities of the linearly independent subsets of $M$.
:::

Let $R\neq0$. The members of a linearly independent family are distinct, so $\operatorname{rank}M$ is also the supremum of the cardinalities
$|I|$ of the index sets of the linearly independent families $(x_i)_{i\in I}$ in $M$. If the rank is finite, it is attained by a finite
linearly independent family. A number $n\in\mathbb{N}$ satisfies $n\leq\operatorname{rank}M$ if and only if $M$ has $n$ linearly independent
elements, that is, if and only if there is an injective linear map $R^n\to M$. In particular $\operatorname{rank}M\geq1$ if and only if
there is an $x\in M$ with $rx\neq0$ for every $r\neq0$ in $R$. The rank of the zero module is $0$.

If $R$ is the zero ring, the only module is $0$. Its linearly independent subsets are $\emptyset$ and $\{0\}$, and its rank is $1$.

The rank of a vector space is its dimension ({prf:ref}`def-dimension`), by {prf:ref}`prop-rank-of-free-modules`(1) below. The
$\mathbb{Z}$-module $\mathbb{Z}/n\mathbb{Z}$ with $n\geq1$ has the rank $0$, since $nx=0$ for all its elements $x$.

:::{prf:proposition} Independent and spanning families
:label: prop-independent-and-spanning-families

Let $R$ be a ring and $M$ an $R$-module.

1. Let $R$ satisfy the left strong rank condition. If $(y_j)_{j\in J}$ is a linearly independent family in $M$ and $S$ is a subset that
   spans $M$, then $|J|\leq|S|$. So $\operatorname{rank}M\leq|S|$, and every finitely generated $R$-module has finite rank.
1. A nonzero ring $R$ satisfies the left strong rank condition if and only if the module $R^n$ has finite rank for every
   $n\in\mathbb{N}$.
1. Let $R\neq0$, let $M$ have an infinite basis $(b_i)_{i\in I}$, and let $(y_j)_{j\in J}$ be a maximal linearly independent family in
   $M$, that is, a linearly independent family such that adding any element of $M$ as a further member gives a family that is not linearly
   independent. Then $|I|\leq|J|$. If $R$ satisfies the left strong rank condition, then $|I|=|J|$.
:::

:::{prf:proof}
(1) Let first $S$ be finite with $n$ elements, and suppose that $J$ has $n+1$ distinct elements $j_0,\dots,j_n$. Let $\pi\colon R^n\to M$ be
the linear map that takes the standard basis to the elements of $S$. It is surjective, so there are $u_k\in R^n$ with $\pi(u_k)=y_{j_k}$. If
$\sum_kr_ku_k=0$, then $\sum_kr_ky_{j_k}=0$ and all $r_k$ are $0$. So $u_0,\dots,u_n$ are linearly independent, and there is an injective
linear map $R^{n+1}\to R^n$, a contradiction. So $|J|\leq n$.

Now let $S$ be infinite. For every $j\in J$ we choose a finite subset $F_j$ of $S$ such that $y_j$ is a linear combination of elements of
$F_j$. For a finite subset $F$ of $S$ let $J_F=\{j\in J:F_j=F\}$. The $y_j$ with $j\in J_F$ are linearly independent elements of the module
spanned by $F$, so $J_F$ has at most $|F|$ elements by the first part. By {prf:ref}`thm-finite-sequences-cardinality`(2) the set $S$ has
$|S|$ finite subsets, and $J$ is the union of the sets $J_F$. So $|J|\leq|S|$ by {prf:ref}`thm-cardinal-absorption`(3). The remaining
statements follow from the definition of the rank.

(2) One direction is (1). If $R$ does not satisfy the left strong rank condition, then
{prf:ref}`prop-reformulations-of-the-rank-conditions`(3) gives an $n$ and an injective linear map $R^{(\mathbb{N})}\to R^n$. So $R^n$
has an infinite linearly independent subset, and its rank is infinite.

(3) For $j\in J$ let $I_j$ be the finite set of the $i\in I$ such that the coefficient of $b_i$ in $y_j$ is not $0$. Suppose that there is
an $i\in I$ which is in none of the sets $I_j$. If $rb_i+\sum_jr_jy_j=0$, then $r$ is the coefficient of $b_i$ on the left side, so $r=0$,
and all $r_j$ are $0$ because the $y_j$ are linearly independent. So $b_i$ can be added to the family, which contradicts its maximality.
Hence $I$ is the union of the sets $I_j$. Since $I$ is infinite, so is $J$, and $|I|\leq|J|$ by {prf:ref}`thm-cardinal-absorption`(3). If
$R$ satisfies the left strong rank condition, then $|J|\leq|I|$ by (1) with $S=\{b_i:i\in I\}$.
:::

If $R\neq0$, then by Zorn's lemma every linearly independent family is contained in a maximal one, since the union of a chain of linearly
independent sets is linearly independent. In a vector space the maximal linearly independent sets are the bases. In general a maximal
linearly independent family need not span the module, as the element $2$ of $\mathbb{Z}$ shows, and in a free module with a finite basis it
can have fewer elements than the basis, even over a commutative ring.

:::{prf:example} A maximal independent family with fewer elements than a basis
:label: ex-maximal-independent-families

Let $K$ be a field, let $P=K[s,t]$, and let $\mathfrak{m}=sP+tP$ be the ideal of the polynomials with the constant term $0$. Let $N$ be the
direct sum of the $P$-modules $P/fP$ over all $f\in\mathfrak{m}$ with $f\neq0$, and let $R=P\times N$ with the componentwise addition and
the multiplication

$$
(a,n)(a',n')=(aa',an'+a'n).
$$

Then $R$ is a commutative ring with the unit element $(1,0)$. In the free $R$-module $R^2$, which has a basis with two elements, the element
$x=(s,t)$ alone is a maximal linearly independent family. Here $a\in P$ is identified with $(a,0)\in R$.
:::

:::{prf:proof}
The rules for a commutative ring are verified directly. First we show that $x$ is linearly independent. Let $r=(a,n)\in R$ with $rs=0$ and
$rt=0$. Then $as=0$, so $a=0$, and $sn=tn=0$. Let $g+fP$ with $g\in P$ be the component of $n$ in $P/fP$. Then $sg=fc$ and $tg=fd$ with
$c,d\in P$, so $tfc=stg=sfd$ and $tc=sd$. If we put $s=0$ in this equation, we see that $c$ becomes $0$, so $c=sc'$ with $c'\in P$. Hence
$sg=sfc'$ and $g=fc'\in fP$. So $n=0$ and $r=0$.

Now let $y=(y_1,y_2)\in R^2$. The element $d=sy_2-ty_1$ of $R$ has the form $(h,n)$ with $h\in\mathfrak{m}$. We put $f=h$ if $h\neq0$ and
$f=s$ if $h=0$. Let $z\in R$ be the element $(0,n')$ such that the component of $n'$ in $P/fP$ is $1+fP$ and the others are $0$. Then
$z\neq0$, because $f$ is not a unit of $P$, and $zd=(0,hn')=0$, because $h\in fP$. We compute

$$
\begin{aligned}
(zs)y-(zy_1)x&=(zsy_1-zy_1s,\ zsy_2-zy_1t)=(0,zd)=0,\\
(zt)y-(zy_2)x&=(zty_1-zy_2s,\ zty_2-zy_2t)=(-zd,0)=0.
\end{aligned}
$$

Since $z\neq0$ and $x$ is linearly independent, $zx=(zs,zt)\neq0$, so one of the coefficients $zs$ and $zt$ of $y$ is not $0$. Hence $x$ and
$y$ are not linearly independent.
:::

:::{prf:proposition} Rank of free modules
:label: prop-rank-of-free-modules

Let $R$ be a ring that satisfies the left strong rank condition, and let $M$ and $M'$ be free $R$-modules.

1. If $(b_i)_{i\in I}$ is a basis of $M$, then $\operatorname{rank}M=|I|$. In particular $\operatorname{rank}R^n=n$.
1. $M\cong M'$ if and only if $\operatorname{rank}M=\operatorname{rank}M'$. There is an injective linear map $M\to M'$ if and only if
   $\operatorname{rank}M\leq\operatorname{rank}M'$, and there is a surjective linear map $M\to M'$ if and only if
   $\operatorname{rank}M'\leq\operatorname{rank}M$.
1. The direct sum of a family $(M_\lambda)_{\lambda\in\Lambda}$ of free $R$-modules is free of the rank
   $\sum_{\lambda\in\Lambda}\operatorname{rank}M_\lambda$. In particular $M\oplus M'$ has the rank
   $\operatorname{rank}M+\operatorname{rank}M'$, and the module $M_{m,n}(R)$ of matrices has the rank $mn$.
1. Let $R\to S$ be a homomorphism of rings such that $S$ is a free $R$-module and satisfies the left strong rank condition. If $L$ is
   a free $S$-module, then it is a free $R$-module, and

   $$
   \operatorname{rank}_RL=\operatorname{rank}_RS\cdot\operatorname{rank}_SL.
   $$
1. Let $R$ be commutative. Then $M\otimes_RM'$ is free of the rank $\operatorname{rank}M\cdot\operatorname{rank}M'$. If
   $\operatorname{rank}M$ is finite, then $\operatorname{Hom}_R(M,M')$ is free of the rank $\operatorname{rank}M\cdot\operatorname{rank}M'$
   as well.
1. Let $R$ be commutative, and let $S$ be a commutative $R$-algebra with $S\neq0$. Then the $S$-module $S\otimes_RM$ is free, and
   $\operatorname{rank}_S(S\otimes_RM)=\operatorname{rank}_RM$.
:::

:::{prf:proof}
A ring with the strong rank condition is not $0$, so the members of a basis are distinct.

(1) The basis is linearly independent, so $|I|\leq\operatorname{rank}M$. It spans $M$, so $\operatorname{rank}M\leq|I|$ by
{prf:ref}`prop-independent-and-spanning-families`(1).

(2) Let $(b_i)_{i\in I}$ and $(b'_i)_{i\in I'}$ be bases of $M$ and $M'$. By (1) the conditions on the ranks are $|I|=|I'|$, $|I|\leq|I'|$,
and $|I'|\leq|I|$. Isomorphic modules have the same rank. An injective linear map $M\to M'$ takes the basis of $M$ to a linearly independent
family in $M'$, so $|I|\leq\operatorname{rank}M'=|I'|$. A surjective linear map $M\to M'$ takes the basis of $M$ to a family that spans
$M'$, so $\operatorname{rank}M'\leq|I|$ by {prf:ref}`prop-independent-and-spanning-families`(1). Conversely, let
$\varphi\colon I\to I'$ be an injective map. The linear map $M\to M'$ with $b_i\mapsto b'_{\varphi(i)}$ is injective, and it is an
isomorphism if $\varphi$ is bijective. The linear map $M'\to M$ with $b'_{\varphi(i)}\mapsto b_i$ for $i\in I$ and $b'_j\mapsto0$ for
$j\in I'\setminus\varphi(I)$ is surjective.

(3) If $B_\lambda$ is a basis of $M_\lambda$, regarded as a subset of the direct sum, then the union of the disjoint sets $B_\lambda$ is a
basis of the direct sum, and its cardinality is $\sum_\lambda|B_\lambda|$ by {prf:ref}`prop-cardinality-set-operations`(4). The
module $M_{m,n}(R)$ is the direct sum of $mn$ modules $R$.

(4) Let $(s_k)_{k\in I}$ be a basis of the $R$-module $S$ and $(c_j)_{j\in J}$ a basis of the $S$-module $L$. Every $z\in L$ is in exactly
one way a sum $\sum_ja_jc_j$ with $a_j\in S$, and every $a_j$ is in exactly one way a sum $\sum_kr_{kj}s_k$ with $r_{kj}\in R$, where almost
all coefficients are $0$. So $z=\sum_{k,j}r_{kj}s_kc_j$ in exactly one way, and $(s_kc_j)_{(k,j)\in I\times J}$ is a basis of the $R$-module
$L$. The claim follows from (1), since $|I\times J|=|I|\cdot|J|$.

(5) Let $(b_i)_{i\in I}$ and $(b'_j)_{j\in J}$ be bases of $M$ and $M'$. By {prf:ref}`thm-tensor-product-free-modules`(2) the elements
$b_i\otimes b'_j$ form a basis of $M\otimes_RM'$ with the index set $I\times J$. If $I=\{1,\dots,m\}$, then $f\mapsto(f(b_1),\dots,f(b_m))$
is an isomorphism from $\operatorname{Hom}_R(M,M')$ to the direct sum of $m$ modules $M'$, which has the rank $m\cdot\operatorname{rank}M'$
by (3).

(6) By {prf:ref}`prop-extension-of-scalars`(1) the elements $1\otimes b_i$ form a basis of the $S$-module $S\otimes_RM$. The ring $S$
satisfies the strong rank condition by {prf:ref}`thm-commutative-rings-orzech-property`(3), so the claim follows from (1).
:::

For fields $R\subseteq S\subseteq L$ item (4) is the tower law ({prf:ref}`thm-tower-law`). Without the strong rank condition the rank of
a free module can be larger than the number of elements of a basis. The ring $R=K\langle x,y\rangle$ of
{prf:ref}`ex-rings-with-different-rank-conditions`(3) has an injective linear map $R^2\to R$ of left modules. By the proof of
{prf:ref}`prop-reformulations-of-the-rank-conditions`(3) there is then one from $R^{(\mathbb{N})}$ to $R$, so the left module $R$ has
infinite rank.

:::{prf:proposition} Spanning families with as many elements as the rank
:label: prop-spanning-families-of-rank-many-elements

Let $R$ be a nonzero ring with the left Orzech property, for example a nonzero commutative ring, and let $x_1,\dots,x_n$ be elements of an
$R$-module $M$.

1. If $x_1,\dots,x_n$ span $M$, then $\operatorname{rank}M\leq n$, and $\operatorname{rank}M=n$ if and only if $x_1,\dots,x_n$ is a basis
   of $M$.
1. The elements $x_1,\dots,x_n$ are linearly independent if and only if the submodule that they span has the rank $n$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-consequences-of-the-orzech-property`(4) the ring satisfies the left strong rank condition. So
$\operatorname{rank}M\leq n$ by {prf:ref}`prop-independent-and-spanning-families`(1), and if $x_1,\dots,x_n$ is a basis, then
$\operatorname{rank}M=n$ by {prf:ref}`prop-rank-of-free-modules`(1). Conversely let $\operatorname{rank}M=n$. Then there are linearly
independent elements $y_1,\dots,y_n$ of $M$. They are a basis of the submodule $N$ that they span, so there is a linear map $f\colon N\to M$
with $f(y_k)=x_k$ for all $k$. It is surjective, hence injective by the Orzech property. So the images $x_1,\dots,x_n$ of the basis of $N$
are linearly independent.

(2) This is (1) for the submodule that $x_1,\dots,x_n$ span, since they are a basis of it if and only if they are linearly independent.
:::

For $M=R^n$ item (1) says that $n$ elements which span $R^n$ form a basis. Over a commutative ring this is also shown with determinants, in
{prf:ref}`prop-bases-of-free-modules`(2).

:::{prf:proposition} Rank of submodules and quotients
:label: prop-rank-of-submodules-and-quotients

Let $R$ be a nonzero ring, and let $M$ and $M'$ be $R$-modules.

1. If there is an injective linear map $M\to M'$, then $\operatorname{rank}M\leq\operatorname{rank}M'$. If there is a surjective linear
   map $M\to M'$, then $\operatorname{rank}M'\leq\operatorname{rank}M$.
1. If $N$ is a submodule of $M$, then $\operatorname{rank}N+\operatorname{rank}(M/N)\leq\operatorname{rank}M$.
1. Let $(N_i)_{i\in I}$ be a family of submodules of $M$ whose sum is direct. Then

   $$
   \sum_{i\in I}\operatorname{rank}N_i\leq\operatorname{rank}M.
   $$

   In particular, if $rx\neq0$ for all $r\in R$ and $x\in M$ with $r\neq0$ and $x\neq0$, then the set of the $i\in I$ with $N_i\neq0$ has at
   most the cardinality $\operatorname{rank}M$.
:::

:::{prf:proof}
(1) The image of a linearly independent family under an injective linear map is linearly independent. If $f\colon M\to M'$ is linear and
surjective and $(y_j)_{j\in J}$ is a linearly independent family in $M'$, choose $x_j\in M$ with $f(x_j)=y_j$. If $\sum_jr_jx_j=0$, then
$\sum_jr_jy_j=0$, so all $r_j$ are $0$, and $(x_j)_{j\in J}$ is linearly independent.

(2) Let $(x_i)_{i\in I}$ be a linearly independent family in $N$, and let $(y_j)_{j\in J}$ be a family in $M$ whose classes in $M/N$ are
linearly independent. If $\sum_ir_ix_i+\sum_js_jy_j=0$, then all $s_j$ are $0$ by the equation in $M/N$, and then all $r_i$ are $0$. So the
two families together are linearly independent, and $|I|+|J|\leq\operatorname{rank}M$. If the ranks of $N$ and $M/N$ are finite, we can
choose $|I|=\operatorname{rank}N$ and $|J|=\operatorname{rank}(M/N)$. Otherwise the sum of the two ranks is the larger one by
{prf:ref}`thm-cardinal-absorption`(1), and it is at most $\operatorname{rank}M$ by (1).

(3) For every $i\in I$ let $B_i$ be a linearly independent subset of $N_i$. Since the sum of the $N_i$ is direct, the sets $B_i$ are
disjoint and their union is linearly independent. So $\sum_i|B_i|\leq\operatorname{rank}M$. If all ranks $\operatorname{rank}N_i$ are
finite, we can choose $|B_i|=\operatorname{rank}N_i$. Otherwise $\mu=\operatorname{rank}M$ is infinite and $\operatorname{rank}N_i\leq\mu$
for every $i$, by (1). Let $I'$ be the set of the $i\in I$ with $\operatorname{rank}N_i\geq1$. With $|B_i|=1$ for $i\in I'$ and
$B_i=\emptyset$ for the other $i$ we obtain $|I'|\leq\mu$. So

$$
\sum_{i\in I}\operatorname{rank}N_i=\sum_{i\in I'}\operatorname{rank}N_i\leq|I'|\cdot\mu\leq\mu
$$

by {prf:ref}`prop-cardinality-set-operations`(4) and {prf:ref}`thm-cardinal-absorption`(2). Under the additional hypothesis every
$N_i\neq0$ has the rank at least $1$, so the number of these $N_i$ is at most $\sum_i\operatorname{rank}N_i$.
:::

The inequality in (2) can be strict. Let $K$ be a field and $R=K\times K$, and let $N=K\times0$. Then $(0,1)x=0$ for every $x\in N$, and
$(1,0)x=0$ for every $x\in R/N$. So $N$ and $R/N$ have the rank $0$, while $R$ has the rank $1$. The additional hypothesis in (3) cannot be
omitted either: the $\mathbb{Z}$-module $\mathbb{Z}/6\mathbb{Z}$ has the rank $0$ and is the direct sum of two nonzero submodules.

(sec-strong-rank-condition-of-group-rings)=
## Group rings

Let $G$ be a group. The elements of the group ring $RG$ ({prf:ref}`def-group-ring`) are the finite sums $\sum_gr_gg$ with $r_g\in R$ and
$g\in G$, and $rg=gr$ in $RG$ for $r\in R$ and $g\in G$. So $RG$ is free with the basis $G$ both as a left and as a right $R$-module.

:::{prf:proposition} Group rings of amenable groups
:label: prop-group-rings-of-amenable-groups

Let $R$ be a ring and let $G$ be a group.

1. The map $a=\sum_gr_gg\mapsto a^*=\sum_gr_gg^{-1}$ is an isomorphism of rings from $(RG)^{\mathrm{op}}$ onto the group ring
   $R^{\mathrm{op}}G$. In particular, if $R$ is commutative, then $(ab)^*=b^*a^*$ for $a,b\in RG$, and $RG$ is isomorphic to
   $(RG)^{\mathrm{op}}$.
1. Let $R$ be commutative. For $A=(a_{ij})\in M_{m,n}(RG)$ let $A^*\in M_{n,m}(RG)$ be the matrix with the entry $a_{ji}^*$ in row $i$ and
   column $j$. Then the linear map $x\mapsto xA$ of left modules, from the rows with $m$ entries in $RG$ to the rows with $n$ entries, is
   injective if and only if the linear map $y\mapsto A^*y$ of right modules, from the columns with $m$ entries to the columns with $n$
   entries, is injective. So for given $m$ and $n$ there is an injective linear map $(RG)^m\to(RG)^n$ of left modules if and only if there
   is one of right modules, and $RG$ satisfies the left strong rank condition if and only if it satisfies the right one.
1. If $G$ is amenable and $R$ satisfies the left strong rank condition, then $RG$ satisfies the left strong rank condition. The same holds
   for the right strong rank conditions.
:::

:::{prf:proof}
(1) The map is additive and bijective. Let $r,s\in R$ and $g,h\in G$. Then $(sh\cdot rg)^*=(sr)\,g^{-1}h^{-1}$. This is the product of
$(rg)^*=r\,g^{-1}$ and $(sh)^*=s\,h^{-1}$ in $R^{\mathrm{op}}G$, because the product of $r$ and $s$ in $R^{\mathrm{op}}$ is $sr$. So the map
is an isomorphism of rings from $(RG)^{\mathrm{op}}$ onto $R^{\mathrm{op}}G$.

(2) Since $R$ is commutative, $R^{\mathrm{op}}=R$, and $(ab)^*=b^*a^*$ and $(a^*)^*=a$ for $a,b\in RG$. For a row $x=(x_1,\dots,x_m)$ let
$x^*$ be the column with the entries $x_1^*,\dots,x_m^*$. The entry $j$ of $A^*x^*$ is $\sum_ia_{ij}^*x_i^*=\bigl(\sum_ix_ia_{ij}\bigr)^*$,
so $A^*x^*=(xA)^*$. Since $x\mapsto x^*$ is an additive bijection of the rows onto the columns, the map $x\mapsto xA$ has the kernel $0$ if
and only if $y\mapsto A^*y$ has. The linear maps of right modules from the columns with $m$ entries to the columns with $n$ entries are the
maps $y\mapsto By$ with $B\in M_{n,m}(RG)$, and $B=A^*$ for $A=B^*$. This gives the other statements.

(3) First let $R$ satisfy the right strong rank condition. Then $R\neq0$, hence $RG\neq0$. Let $m>n$ and $B\in M_{n,m}(RG)$. We show that
the map $y\mapsto By$ on the columns with $m$ entries is not injective. This holds for $n=0$ because $RG\neq0$. Let $n\geq1$, and let
$S\subseteq G$ be a finite non-empty set that contains every $g\in G$ with a nonzero coefficient in one of the entries of $B$. By
{prf:ref}`thm-amenable-folner` there is a finite non-empty set $F\subseteq G$ with $|sF\mathbin{\triangle}F|<|F|/(n|S|)$ for all $s\in S$.
The set $SF=\{sf:s\in S,\,f\in F\}$ is contained in the union of $F$ and the sets $sF\setminus F$ with $s\in S$. Hence

$$
n|SF|\leq n|F|+n\sum_{s\in S}|sF\setminus F|<(n+1)|F|\leq m|F|.
$$

For a finite set $E\subseteq G$ let $P_E$ be the set of the elements $\sum_gr_gg$ of $RG$ with $r_g=0$ for all $g\notin E$. It is a free
right $R$-module with a basis of $|E|$ elements. The map $y\mapsto By$ is $R$-linear, and it maps the columns with $m$ entries in $P_F$ to
columns with $n$ entries in $P_{SF}$. These columns form free right $R$-modules with bases of $m|F|$ and of $n|SF|$ elements. Since
$m|F|>n|SF|$, the map is not injective on the columns with entries in $P_F$.

Now let $R$ satisfy the left strong rank condition. Then $R^{\mathrm{op}}$ satisfies the right one, and so does $R^{\mathrm{op}}G$ by what
we have proved. By (1) the ring $(RG)^{\mathrm{op}}$ is isomorphic to $R^{\mathrm{op}}G$ and satisfies it as well, and this means that $RG$
satisfies the left strong rank condition.
:::

:::{prf:example} Groups with free subgroups
:label: ex-group-rings-with-free-subgroups

Let $K$ be a nonzero commutative ring, and let $G$ be a group with a free subgroup $H$ that has a basis of two elements $a$ and $b$. Then

$$
(KG)^2\to KG,\qquad(x,y)\mapsto x(a-1)+y(b-1),
$$

is an injective linear map of left modules. So $KG$ satisfies neither the left nor the right strong rank condition. But $KG$ satisfies the
rank condition and has invariant basis number, as the group ring over $K$ of every group does.
:::

:::{prf:proof}
Let $T\subseteq G$ be a set with exactly one element in each coset $gH$. Every $x\in KG$ can be written in exactly one way as a finite sum
$x=\sum_{t\in T}tx_t$ with $x_t\in KH$. Let $x(a-1)+y(b-1)=0$, that is, $\sum_{t\in T}t\bigl(x_t(a-1)+y_t(b-1)\bigr)=0$. The factors
$x_t(a-1)+y_t(b-1)$ are in $KH$, so all of them are $0$. By {prf:ref}`prop-homology-free-groups`(1) the family of the two elements $a-1$ and
$b-1$ is linearly independent in the left module $KH$. So $x_t=y_t=0$ for every $t$, and $x=y=0$. The left strong rank condition fails for
$KG$ since $2>1$, and the right one fails by {prf:ref}`prop-group-rings-of-amenable-groups`(2).

For every group $G$ the map $\sum_gr_gg\mapsto\sum_gr_g$ is a homomorphism of rings $KG\to K$, and $K$ satisfies the rank condition by
{prf:ref}`thm-commutative-rings-orzech-property`(3). So $KG$ satisfies it and has invariant basis number by
{prf:ref}`prop-relations-between-the-rank-conditions`(1) and (4).
:::

:::{prf:theorem} Group rings of groups that are not amenable
:label: thm-strong-rank-condition-for-group-rings

Let $G$ be a group that is not amenable. Then there is an integer $n\geq2$ such that for every field $K$ there are an injective linear map
$(KG)^n\to(KG)^{n-1}$ of left $KG$-modules and an injective linear map $(KG)^n\to(KG)^{n-1}$ of right $KG$-modules. In particular $KG$
satisfies neither the left nor the right strong rank condition.
:::

This theorem is stated without proof. It suffices to have the map for the modules on one side, since
{prf:ref}`prop-group-rings-of-amenable-groups`(2) then gives a map with the same $n$ for the other side. If $G$ has a free subgroup with a
basis of two elements, then $n=2$ is possible by {prf:ref}`ex-group-rings-with-free-subgroups`. Not every group that is not amenable has
such a subgroup (see also the History of [](#sec-amenable-groups)).

:::{prf:corollary} Amenability and the strong rank condition
:label: cor-amenability-and-the-strong-rank-condition

For a group $G$ the following conditions are equivalent.

- (a) The group $G$ is amenable.
- (b) For every field $K$ the ring $KG$ satisfies the left and the right strong rank condition.
- (c) For some field $K$ the ring $KG$ satisfies the left or the right strong rank condition.
:::

:::{prf:proof}
A field satisfies the strong rank condition on both sides by {prf:ref}`thm-commutative-rings-orzech-property`(3), so (a) implies (b) by
{prf:ref}`prop-group-rings-of-amenable-groups`(3). Condition (b) implies (c), and (c) implies (a) by
{prf:ref}`thm-strong-rank-condition-for-group-rings`.
:::

% history

Crisp writes that Dieudonné and Everett pointed out in papers of 1942 that the ring of the infinite integral matrices with finitely many
nonzero entries in each row and in each column does not have invariant basis number (Example 1, p. 2 of {cite}`Crisp2022`). For given $k\geq1$,
Leavitt constructed a ring $R$ for which $R^m$ and $R^n$ with different $m,n\geq1$ are isomorphic exactly if $m,n\geq k$ (1957), and a ring
for which this holds exactly if $m\equiv n$ modulo $k$ (1962). Cohn and Corner found shorter proofs of the second result with trace
functions, as Crisp reports (pp. 2–3 of {cite}`Crisp2022`). The proof of {prf:ref}`ex-rings-with-different-rank-conditions`(4) uses such a
trace function. The ring in this example is the Cohn path algebra over $\mathbb{Q}$ of the graph with one vertex and two loops. Abrams, Nam,
and Phuc show that this algebra, over any field, does not satisfy the rank condition, and they take from a paper of Abrams and Kanuni that
it has invariant basis number (Example 3.18, p. 20 of {cite}`AbramsNamPhuc2017`). Their paper also has the behaviour of the rank condition under
homomorphisms of rings (Lemma 2.4, p. 4 of {cite}`AbramsNamPhuc2017`). In Weibel's book the invariant basis number is the invariant basis
property, and it is recalled there that an infinite basis always determines the cardinality of all bases, with a reference to Cohn
(Chapter I, Section 1 of {cite}`Weibel2013`).

In his paper of 1962 Leavitt expresses by matrices, as in {prf:ref}`prop-reformulations-of-the-rank-conditions`(1), that a module has
two finite bases of different lengths (p. 115 of {cite}`Leavitt1962`). He remarks that all bases of a module have the same cardinality if one of
them is infinite (p. 113, footnote 3 of {cite}`Leavitt1962`). Wisbauer derives this (9.10, p. 70 of {cite}`Wisbauer1991`) from the inequality in
{prf:ref}`thm-cardinality-of-bases`(1), which he proves for all direct sums of nonzero modules (8.8, p. 60 of {cite}`Wisbauer1991`), and he
shows that nonzero commutative rings have invariant basis number (12.18, p. 103 of {cite}`Wisbauer1991`).

Lorensen and Öinert write that Cohn introduced the rank condition in 1966, and that the two strong rank conditions were, as they believe,
first formulated by Lam in 1999 (p. 2 of {cite}`LorensenOinert2026`). A ring with the rank condition is also said to have unbounded
generating number, because of the last condition in {prf:ref}`prop-reformulations-of-the-rank-conditions`(2) (p. 2 and Proposition 2.2, p.
12 of {cite}`LorensenOinert2024`). Kropholler and Lorensen, who state the strong rank condition as a property of systems of linear equations
(Proposition 1.3, p. 5 of {cite}`KrophollerLorensen2019`), record that a domain satisfies it if and only if it is an Ore domain on the same
side (Proposition 1.5, p. 5 of {cite}`KrophollerLorensen2019`). They prove that a ring which is strongly graded by a group $G$ and whose
base ring is a domain satisfies the strong rank condition if and only if its base ring does and $G$ is amenable (Theorem A, p. 2 of
{cite}`KrophollerLorensen2019`). For group rings of amenable groups over fields they refer to Ceccherini-Silberstein and Coornaert, and for
the converse to Bartholdi (pp. 1–2 of {cite}`KrophollerLorensen2019`). {prf:ref}`prop-group-rings-of-amenable-groups`(3) is a case of their
result on rings graded by amenable groups (Proposition A, p. 2 of {cite}`KrophollerLorensen2019`).

The relation between amenability and the strong rank condition came to light in the study of linear cellular automata (p. 1 of
{cite}`KrophollerLorensen2019`). Bartholdi showed, in a paper that the journal received in 2016 and printed in 2019, that every group that
is not amenable has a cellular automaton with Gardens of Eden and without mutually erasable patterns, and that this automaton can be linear
over a field (Abstract, p. 3191, and Theorem 1.1, p. 3192 of {cite}`Bartholdi2019`). In a paper of 2017 he stated the result in the form of
{prf:ref}`thm-strong-rank-condition-for-group-rings`, with one $n$ for all fields (Theorem 1.1, p. 1419, and Section 3, p. 1423 of
{cite}`Bartholdi2017`). There the side of the modules is not named, and {prf:ref}`prop-group-rings-of-amenable-groups`(2) shows that it does
not matter. In an appendix to the paper of 2019 Kielak proved that a group ring without zero divisors over a field is an Ore domain if and
only if the group is amenable, and he attributes the implication for amenable groups to Tamari (Theorem A.1, p. 3196 of
{cite}`Bartholdi2019`). The map in {prf:ref}`ex-group-rings-with-free-subgroups` is in the paper of Kropholler and Lorensen, who also recall
the conjecture that for integral group rings $n=2$ suffices for every group that is not amenable (p. 3 of {cite}`KrophollerLorensen2019`).

The name of the property in {prf:ref}`def-orzech-property` is that of the formalisation. Orzech proved the property for commutative rings in
1971, as Djoković and Ribenboim report (p. 515 of {cite}`Djokovic1973`; pp. 19-01 and 19-03 of {cite}`Ribenboim1971`). Ribenboim adds that
Vasconcelos and Strooker had proved special cases before (p. 19-01 of {cite}`Ribenboim1971`). Djoković and Ribenboim studied the rings with
this property, which they call left $\Pi_1$-rings and $(\pi)$-rings. Djoković proved that left noetherian rings have it and that it is
inherited by direct limits, and he derived the commutative case from this; the proof of the theorem on direct limits that he prints is due
to Ribenboim (pp. 513–515 of {cite}`Djokovic1973`). He notes that his Corollary 2, which is contained in
{prf:ref}`prop-spanning-families-of-rank-many-elements`(1), corresponds to a corollary of Orzech (p. 515 of {cite}`Djokovic1973`). The proof
of {prf:ref}`thm-commutative-rings-orzech-property` follows theirs. Ribenboim also shows that a free module over a $(\pi)$-ring with a basis
of $m$ elements has no free submodule with a basis of more than $m$ elements, and that $xy=1$ implies $yx=1$ in every ring that is a
finitely generated module over a $(\pi)$-ring ((f) and (h), p. 19-03 of {cite}`Ribenboim1971`). This gives item (4) of
{prf:ref}`prop-consequences-of-the-orzech-property` and, for the rings of matrices, that $R$ is stably finite. Nahlus calls the rings with
the property for left and for right modules basic rings, and derives consequences such as items (2) and (3) of
{prf:ref}`prop-consequences-of-the-orzech-property` (pp. 8–10 of {cite}`Nahlus2016`). The Stacks Project has direct proofs for commutative
rings that surjective endomorphisms of finitely generated modules are injective and that a linear map from $R^n$ to a module with fewer than
$n$ generators is not injective (Tags 05G8 and 05WI of {cite}`StacksProject`); it derives from the second statement that nonzero commutative
rings have invariant basis number (Tag 0FJ7 of {cite}`StacksProject`).

Lazarus studied in 1973 for which modules over a commutative ring all maximal linearly independent families have the same cardinality. He
proved it for free modules with an infinite basis, with the argument of {prf:ref}`prop-independent-and-spanning-families`(3)
(2.1, p. 4 of {cite}`Lazarus1973`), for all free modules over commutative noetherian rings (3.4, p. 7 of {cite}`Lazarus1973`), and for all modules
over integral domains (2.3, p. 5 of {cite}`Lazarus1973`). He also derived from a ring constructed by Quentel a free module with a finite basis in
which this is false (Remarque 2.4, p. 5 of {cite}`Lazarus1973`); the ring of {prf:ref}`ex-maximal-independent-families` is a different one.

The papers of Crisp and of Nahlus are preprints that have not been refereed.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra`, unless another one is named. The conditions
are in `InvariantBasisNumber.lean` (by Markus Himmel and Kim Morrison), `Matrix/InvariantBasisNumber.lean` (by Kim Morrison), and
`Matrix/ToLin.lean` (by Johannes Hölzl, Patrick Massot, Casper Putz, and Anne Baanen), and the Orzech property is in
`Mathlib/RingTheory/OrzechProperty.lean` (by Jz Pan), `Mathlib/RingTheory/Noetherian/Orzech.lean` (by Mario Carneiro and Kevin Buzzard), and
`Mathlib/RingTheory/FiniteType.lean` (by Johan Commelin). The strong rank condition for commutative rings is in
`FreeModule/StrongRankCondition.lean` (by Riccardo Brasca). Bases are compared in `Basis/Cardinality.lean` (by Johannes Hölzl, Mario
Carneiro, Alexander Bentkamp, and Kim Morrison) and `Dimension/StrongRankCondition.lean` (by Kim Morrison). The rank is in the other files
of `Dimension`: `Basic.lean` and `Finite.lean` (by Mario Carneiro, Johannes Hölzl, Sander Dahmen, and Kim Morrison), `Constructions.lean`
(by the same authors with Chris Hughes and Anne Baanen), `Free.lean` (by Riccardo Brasca), and `OrzechProperty.lean` (by Anne Baanen and
Junyan Xu), with the rank of modules of linear maps in `FreeModule/Finite/Matrix.lean` (by Riccardo Brasca). The basis of a free $S$-module
over $R$ is in `Mathlib/RingTheory/AlgebraTower.lean` (by Kenny Lau). Mathlib uses left modules, as this page does, and states most of these
results for semirings. Its rank is the supremum over linearly independent subsets, as in {prf:ref}`def-rank-of-a-module`, and it is $1$ over
the zero ring. Next to the cardinal `Module.rank` there is the natural number `Module.finrank`, which is $0$ if the rank is infinite. The
implications between the conditions are instances of type classes, some of which have no name. Two links are to Tau Ceti (by the Tau Ceti
contributors): the descent of the rank condition along a homomorphism of rings is in `TauCeti/LinearAlgebra/InvariantBasisNumber.lean`, and
the rank of a direct sum of finitely many free submodules is in `TauCeti/LinearAlgebra/Dimension/DirectSum.lean`. For group rings only the
isomorphism in {prf:ref}`prop-group-rings-of-amenable-groups`(1) was found, in `Mathlib/Algebra/MonoidAlgebra/Opposite.lean` (by Johannes
Hölzl, Yury Kudryashov, and Kim Morrison). The relation between amenability and the strong rank condition was not found in Mathlib or in Tau
Ceti.
