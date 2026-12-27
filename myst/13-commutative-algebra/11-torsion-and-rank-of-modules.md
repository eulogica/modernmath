(sec-torsion-and-rank-of-modules)=
# Torsion and rank of modules over integral domains

The torsion submodule of a module over an integral domain consists of the elements that some nonzero scalar takes to zero, and the rank of
the module is the largest number of linearly independent elements in it. Both are seen after an extension of the scalars to the field of
fractions, which turns the module into a vector space: the torsion elements are the elements that become zero, and the rank is the
dimension of the vector space. For example, the abelian group $\mathbb{Z}^2\times\mathbb{Z}/6$ becomes the vector space $\mathbb{Q}^2$.
Its torsion submodule is $0\times\mathbb{Z}/6$, and its rank is $2$. In this way the formulas for dimensions give formulas for ranks.

This page contains the torsion submodule ({prf:ref}`def-torsion-submodule`) with its properties
({prf:ref}`prop-properties-of-torsion-submodules`) and examples ({prf:ref}`ex-torsion-submodules`); the description of the rank
by the field of fractions ({prf:ref}`thm-rank-and-localisation`) with its consequences for extensions of scalars and tensor products
({prf:ref}`cor-rank-and-extension-of-scalars`); the additivity of the rank ({prf:ref}`thm-additivity-of-rank`), which fails for
rings with zero divisors ({prf:ref}`ex-failure-of-additivity-of-rank`); the relation between submodules of the same rank and torsion
({prf:ref}`prop-rank-zero-and-torsion`); the embedding of finitely generated torsion-free modules into free modules
({prf:ref}`prop-finitely-generated-torsion-free-modules`); and the tower law for ranks ({prf:ref}`thm-tower-law-for-ranks`) with
examples that show the limits of its hypotheses ({prf:ref}`ex-ranks-in-infinite-extensions`).

**Conventions.** On this page $R$ is an integral domain, that is, a commutative ring with $1\neq0$ and without zero divisors, and
$K$ is its field of fractions. Only in {prf:ref}`ex-failure-of-additivity-of-rank` and in the text around it more general rings occur.
Modules are modules over $R$, linear maps are $R$-linear, and $\otimes$ without an index is the tensor product over $R$. A family
$(x_i)_{i\in I}$ in a module $M$ is *independent* over $R$ if $\sum_{i\in I}a_ix_i=0$, with $a_i\in R$ and $a_i=0$ for all but
finitely many $i$, holds only if $a_i=0$ for all $i$. The members of an independent family are distinct, and the empty family is
independent. The rank of $M$ ({prf:ref}`def-rank-of-a-module`) is written $\operatorname{rank}_RM$. It is the supremum of the
cardinalities $|I|$ of the independent families $(x_i)_{i\in I}$ in $M$. Ranks may be infinite, and sums and products of ranks are those
of cardinals ({prf:ref}`def-cardinal-operations`), with $0\cdot\kappa=0$ for every cardinal $\kappa$. If $S$ is a multiplicative set
in $R$ with $0\notin S$, then $R\subseteq S^{-1}R\subseteq K$, and $K$ is also the field of fractions of $S^{-1}R$. The $S^{-1}R$-module
$S^{-1}R\otimes M$ is the *localisation* of $M$ with respect to $S$.

(sec-torsion-of-modules)=
## Torsion

:::{prf:definition} Torsion submodule
:label: def-torsion-submodule

Let $M$ be a module over the integral domain $R$. An element $x\in M$ is a *torsion element* if $ax=0$ for some nonzero $a\in R$. The
set $T(M)$ of the torsion elements of $M$ is the *torsion submodule* of $M$. The module $M$ is a *torsion module* if $T(M)=M$,
and it is *torsion-free* if $T(M)=0$.
:::

By the following proposition $T(M)$ is a submodule. The zero module is the only torsion module that is torsion-free. Every vector space
over a field is torsion-free. The torsion elements of an abelian group, regarded as a module over $\mathbb{Z}$, are the elements of finite
order. For abelian groups the first statement of item (4) below is {prf:ref}`ex-extension-of-scalars`(3), and the torsion-free groups of
finite rank are also those of {prf:ref}`def-tfa-finite-rank`. {prf:ref}`thm-baer-rank-one` classifies the groups of rank $1$ among
them.

:::{prf:proposition} Properties of torsion submodules
:label: prop-properties-of-torsion-submodules

Let $M$ and $N$ be modules.

1. The set $T(M)$ is a submodule of $M$. It is a torsion module, and $M/T(M)$ is torsion-free.
1. If $f\colon M\to N$ is linear, then $f(T(M))\subseteq T(N)$. If $L$ is a submodule of $M$, then $T(L)=L\cap T(M)$. So for every
   exact sequence $0\to L\to M\to N$ the sequence $0\to T(L)\to T(M)\to T(N)$ is exact.
1. Submodules, products, and direct sums of torsion-free modules are torsion-free, and flat modules, in particular free modules, are
   torsion-free. Submodules, quotients, and direct sums of torsion modules are torsion modules. If $L$ is a submodule of $M$, and if $L$
   and $M/L$ are both torsion-free or both torsion modules, then so is $M$.
1. The kernel of the linear map $M\to K\otimes M$, $x\mapsto1\otimes x$, is $T(M)$. So $M$ is torsion-free if and only if this map is
   injective, and $M$ is a torsion module if and only if $K\otimes M=0$.
:::

:::{prf:proof}
(1) We have $1\cdot0=0$. If $ax=0$ and $by=0$ with $a,b\neq0$, then $ab\neq0$ and $ab(x+cy)=0$ for every $c\in R$. So $T(M)$ is a
submodule, and it is a torsion module by its definition. Let $x\in M$, and let $a\neq0$ be such that $ax\in T(M)$. Then $bax=0$ for some
$b\neq0$, and $ba\neq0$, so $x\in T(M)$. This says that $M/T(M)$ is torsion-free.

(2) If $ax=0$, then $af(x)=0$. The equation $T(L)=L\cap T(M)$ holds by definition. For an exact sequence $0\to L\to M\to N$ we may regard
$L$ as a submodule of $M$. Then the kernel of $T(M)\to T(N)$ is $L\cap T(M)=T(L)$.

(3) The statement on submodules follows from $T(L)=L\cap T(M)$. If a nonzero scalar $a$ takes an element of a product to $0$, then it
takes all components to $0$, and they are $0$ if the factors are torsion-free. A direct sum is a submodule of the product. If $N$ is flat
and $y\in N$ is nonzero, then $ay\neq0$ for every nonzero $a\in R$ by {prf:ref}`prop-flat-modules`(5), because $R$ has no zero
divisors. Free modules are flat by {prf:ref}`prop-flat-modules`(3).

Quotients of torsion modules are torsion modules by (2). An element of a direct sum of torsion modules has only finitely many nonzero
components, and the product of nonzero scalars that take these to $0$ is nonzero and takes the element to $0$. Now let $L$ be a submodule
of $M$. If $L$ and $M/L$ are torsion-free and $x\in T(M)$, then the coset $x+L$ is $0$ by (2), so $x\in L\cap T(M)=T(L)=0$. If $L$ and
$M/L$ are torsion modules and $x\in M$, then $ax\in L$ for some $a\neq0$, and $bax=0$ for some $b\neq0$.

(4) Let $S=R\setminus\{0\}$, so that $K=S^{-1}R$. By {prf:ref}`prop-localisation-flat`(1) we have $1\otimes x=0$ if and only if
$sx=0$ for some $s\in S$. This is the first statement. By the same proposition every element of $K\otimes M$ has the form
$\frac1s\otimes x=\frac1s(1\otimes x)$. So $K\otimes M=0$ if and only if $1\otimes x=0$ for all $x\in M$, that is, if $T(M)=M$.
:::

By (4) a torsion-free module is isomorphic to a submodule of a vector space over $K$, and conversely every submodule of a vector space
over $K$ is torsion-free, because a nonzero element of $R$ is invertible in $K$.

:::{prf:example} Torsion submodules
:label: ex-torsion-submodules

1. The abelian group $\mathbb{Q}$ is torsion-free, and its quotient $\mathbb{Q}/\mathbb{Z}$ is a torsion module. So a surjective linear
   map $M\to N$ need not give a surjective map $T(M)\to T(N)$.
1. Let $P=\prod_p\mathbb{Z}/p$ be the product over all prime numbers $p$. Then $T(P)=\bigoplus_p\mathbb{Z}/p$, and $T(P)$ is not a
   direct summand of $P$. In particular a product of torsion modules need not be a torsion module.
1. Let $k$ be a field, $R=k[X,Y]$, and let $I$ be the ideal of $R$ generated by $X$ and $Y$. The module $I$ is torsion-free, but
   $X\otimes Y-Y\otimes X$ is a nonzero torsion element of $I\otimes I$. So a tensor product of torsion-free modules need not be
   torsion-free, and a torsion-free module need not be flat.
:::

:::{prf:proof}
(1) If $nx=0$ with $x\in\mathbb{Q}$ and an integer $n\neq0$, then $x=0$. The denominator of a rational number takes its coset in
$\mathbb{Q}/\mathbb{Z}$ to $0$.

(2) Let $x=(x_p)_p\in P$. If $nx=0$ with $n\geq1$, then $x_p=0$ for all $p$ that do not divide $n$, so $x$ has only finitely many nonzero
components. Conversely, if $x_p=0$ for all $p$ outside a finite set, then the product of the primes in this set takes $x$ to $0$. So
$T(P)=\bigoplus_p\mathbb{Z}/p$, and this is not $P$.

The group $P/T(P)$ is divisible: for $x\in P$ and $n\geq1$ let $y_p$ be the element with $ny_p=x_p$ if $p$ does not divide $n$, and let
$y_p=0$ otherwise; then $x-ny\in T(P)$. If $P=T(P)\oplus C$, then $C\cong P/T(P)$ is divisible. So for $x\in C$ and every prime $p$ there
is $z\in C$ with $x=pz$, and $x_p=pz_p=0$. Hence $C=0$ and $P=T(P)$, a contradiction.

(3) The module $I$ is a submodule of the torsion-free module $R$. In $I\otimes I$ we have

$$
X(X\otimes Y)=X\otimes XY=Y(X\otimes X)=XY\otimes X=X(Y\otimes X),
$$

so $X$ takes $t=X\otimes Y-Y\otimes X$ to $0$. For $f\in I$ let $\alpha(f)$ and $\beta(f)$ be the coefficients of $X$ and of $Y$ in $f$.
We regard $k$ as the $R$-module $R/I$, on which $h\in R$ acts as the multiplication by its constant term $h_0$. As $f$ has the constant
term $0$, we have $\alpha(hf)=h_0\alpha(f)$ and $\beta(hf)=h_0\beta(f)$. So $(f,g)\mapsto\alpha(f)\beta(g)$ is a bilinear map
$I\times I\to k$, and it gives a linear map $I\otimes I\to k$ ({prf:ref}`thm-tensor-product-universal-property`). This map takes $t$ to
$1-0=1$, so $t\neq0$. If $I$ were flat, then $I\otimes I$ would be flat by {prf:ref}`prop-flat-modules`(4), and torsion-free by
{prf:ref}`prop-properties-of-torsion-submodules`(3).
:::

(sec-rank-and-field-of-fractions)=
## Rank and the field of fractions

An independent family $(x_i)_{i\in I}$ in $M$ is *maximal* if there is no independent family $(x_j)_{j\in J}$ in $M$ with
$I\subsetneq J$ and the same members $x_i$ for $i\in I$.

:::{prf:theorem} Rank and localisation
:label: thm-rank-and-localisation

Let $M$ be a module, and let $S$ be a multiplicative set in $R$ with $0\notin S$.

1. A family $(x_i)_{i\in I}$ in $M$ is independent over $R$ if and only if the family $(1\otimes x_i)_{i\in I}$ in $S^{-1}R\otimes M$
   is independent over $S^{-1}R$.
1. Every independent family in $M$ can be extended to a maximal one. An independent family $(x_i)_{i\in I}$ is maximal if and only if
   $(1\otimes x_i)_{i\in I}$ is a basis of the vector space $K\otimes M$ over $K$, and then $|I|=\operatorname{rank}_RM$.
1. We have

   $$
   \operatorname{rank}_RM=\dim_K(K\otimes M)=\operatorname{rank}_{S^{-1}R}(S^{-1}R\otimes M).
   $$

   If $N$ is an $S^{-1}R$-module, then $\operatorname{rank}_RN=\operatorname{rank}_{S^{-1}R}N$. In particular
   $\operatorname{rank}_RV=\dim_KV$ for every vector space $V$ over $K$.
:::

:::{prf:proof}
(1) If $\sum_ia_ix_i=0$ with $a_i\in R$ that are not all $0$, then $\sum_ia_i(1\otimes x_i)=0$, and $R\subseteq S^{-1}R$. Conversely, let
$\sum_iq_i(1\otimes x_i)=0$ with $q_i\in S^{-1}R$, almost all $0$ but not all. The $q_i$ have a common denominator: $q_i=a_i/s$ with
$s\in S$ and $a_i\in R$. Multiplication by $s$ gives $1\otimes\sum_ia_ix_i=0$. By {prf:ref}`prop-localisation-flat`(1) there is
$t\in S$ with $\sum_ita_ix_i=0$, and the $ta_i$ are not all $0$, because $t\neq0$ and $R$ has no zero divisors.

(2) Let $(x_i)_{i\in I}$ be independent. By (1), for the set $R\setminus\{0\}$ in place of $S$, the family $(1\otimes x_i)_{i\in I}$ is
linearly independent over $K$. The set $E=\{1\otimes x:x\in M\}$ spans $K\otimes M$ and contains it. By
{prf:ref}`thm-existence-of-bases` there is a basis $B$ of $K\otimes M$ with $\{1\otimes x_i:i\in I\}\subseteq B\subseteq E$. For every
element of $B$ that is not one of the $1\otimes x_i$ we choose $x\in M$ such that the element is $1\otimes x$. If we add these $x$ to the
family, we get a family $(x_j)_{j\in J}$ with $I\subseteq J$ such that $(1\otimes x_j)_{j\in J}$ is a basis. It is independent by (1).

If $(1\otimes x_i)_{i\in I}$ is a basis, then $(x_i)_{i\in I}$ is maximal, because by (1) a larger independent family would give a
linearly independent family in $K\otimes M$ that contains a basis and has further members. In particular the family $(x_j)_{j\in J}$ of
the first paragraph is maximal. Conversely, if $(x_i)_{i\in I}$ is maximal, then $J=I$ there, so $(1\otimes x_i)_{i\in I}$ is a basis. So
every maximal independent family has $\dim_K(K\otimes M)$ members. As every independent family is contained in a maximal one, this is the
supremum $\operatorname{rank}_RM$.

(3) The first equation has been shown in (2). Let $A=S^{-1}R$. This is an integral domain with the field of fractions $K$, and
$K\otimes_A(A\otimes M)\cong K\otimes M$ as vector spaces over $K$ by {prf:ref}`prop-extension-of-scalars`(2). So the first
equation for $A$ and the $A$-module $A\otimes M$ gives $\operatorname{rank}_A(A\otimes M)=\dim_K(K\otimes M)$.

Let $N$ be an $A$-module. The map $A\times N\to N$, $(q,y)\mapsto qy$, is bilinear over $R$, so it gives a linear map $A\otimes N\to N$
with $q\otimes y\mapsto qy$, which is $A$-linear and surjective. By {prf:ref}`prop-localisation-flat`(1) every element of
$A\otimes N$ has the form $\frac1s\otimes y$, and if $\frac1sy=0$, then $y=0$. So the map is an isomorphism, and
$\operatorname{rank}_AN=\operatorname{rank}_A(A\otimes N)=\operatorname{rank}_RN$. For $S=R\setminus\{0\}$ this is
$\operatorname{rank}_KV=\operatorname{rank}_RV$, and $\operatorname{rank}_KV=\dim_KV$ by the first equation for the integral domain $K$.
:::

By (2) the supremum in the definition of the rank is attained over an integral domain, also if it is infinite, and all maximal independent
families have the same number of members.

:::{prf:corollary} Rank and extension of scalars
:label: cor-rank-and-extension-of-scalars

1. Let $R\to T$ be an injective homomorphism from $R$ to an integral domain $T$. Then
   $\operatorname{rank}_T(T\otimes M)=\operatorname{rank}_RM$ for every module $M$.
1. For all modules $M$ and $N$ we have $\operatorname{rank}_R(M\otimes N)=\operatorname{rank}_RM\cdot\operatorname{rank}_RN$.
1. Let $M$ be an $R$-submodule of a vector space $V$ over $K$, and let $KM$ be the subspace of $V$ spanned by $M$. Then
   $\operatorname{rank}_RM=\dim_K(KM)$.
:::

:::{prf:proof}
(1) Let $L$ be the field of fractions of $T$. The nonzero elements of $R$ become invertible in $L$, so the homomorphism $R\to T$ extends
to a homomorphism $K\to L$ ({prf:ref}`thm-localisation-universal-property`). By {prf:ref}`prop-extension-of-scalars`(2), used
twice,

$$
L\otimes_T(T\otimes M)\cong L\otimes M\cong L\otimes_K(K\otimes M)
$$

as vector spaces over $L$. The dimension of the first one is $\operatorname{rank}_T(T\otimes M)$ by
{prf:ref}`thm-rank-and-localisation`(3) for $T$. The dimension of the last one over $L$ is $\dim_K(K\otimes M)=\operatorname{rank}_RM$
by {prf:ref}`prop-extension-of-scalars`(1).

(2) By {prf:ref}`prop-extension-of-scalars`(3) we have $K\otimes(M\otimes N)\cong(K\otimes M)\otimes_K(K\otimes N)$, and the
dimension of a tensor product of vector spaces is the product of the dimensions by {prf:ref}`cor-tensor-product-vector-spaces`(1).

(3) The map $K\times M\to V$, $(q,x)\mapsto qx$, is bilinear over $R$, so it gives a $K$-linear map $K\otimes M\to V$ with the image $KM$.
By {prf:ref}`prop-localisation-flat`(1) every element of $K\otimes M$ has the form $\frac1s\otimes x$, and if $\frac1sx=0$ in $V$,
then $x=0$. So the map is injective, and $\operatorname{rank}_RM=\dim_K(K\otimes M)=\dim_K(KM)$.
:::

In (1) the homomorphism has to be injective: for $R=\mathbb{Z}$ and $M=T=\mathbb{Z}/p$ with a prime number $p$ we have
$\operatorname{rank}_{\mathbb{Z}}M=0$, but $T\otimes M\cong\mathbb{Z}/p$ has the rank $1$ over $T$.

(sec-additivity-of-the-rank)=
## Additivity of the rank

:::{prf:theorem} Additivity of the rank
:label: thm-additivity-of-rank

The following equations between cardinals hold for modules over the integral domain $R$.

1. If $0\to L\to M\to N\to0$ is an exact sequence of modules, then
   $\operatorname{rank}_RM=\operatorname{rank}_RL+\operatorname{rank}_RN$. So
   $\operatorname{rank}_RM=\operatorname{rank}_RL+\operatorname{rank}_R(M/L)$ for every submodule $L$ of a module $M$. In particular the
   ranks of submodules and quotients of $M$ are at most $\operatorname{rank}_RM$.
1. If $f\colon M\to N$ is a linear map, then $\operatorname{rank}_RM=\operatorname{rank}_R(\ker f)+\operatorname{rank}_Rf(M)$.
1. If $L$ and $P$ are submodules of a module, then

   $$
   \operatorname{rank}_R(L+P)+\operatorname{rank}_R(L\cap P)=\operatorname{rank}_RL+\operatorname{rank}_RP.
   $$
1. If $(M_i)_{i\in I}$ is a family of modules, then
   $\operatorname{rank}_R\bigl(\bigoplus_{i\in I}M_i\bigr)=\sum_{i\in I}\operatorname{rank}_RM_i$.
:::

:::{prf:proof}
(1) The module $K$ is flat by {prf:ref}`prop-localisation-flat`(2). So by {prf:ref}`prop-flat-modules`(1) the sequence
$0\to K\otimes L\to K\otimes M\to K\otimes N\to0$ of vector spaces over $K$ is exact. By the rank–nullity theorem
({prf:ref}`thm-rank-nullity`) $\dim_K(K\otimes M)=\dim_K(K\otimes L)+\dim_K(K\otimes N)$, and these dimensions are the ranks by
{prf:ref}`thm-rank-and-localisation`(3). The second statement is the case $N=M/L$.

(2) This is (1) for the exact sequence $0\to\ker f\to M\to f(M)\to0$.

(3) Let $d$ be the rank of $(L+P)/P$. This module is isomorphic to $L/(L\cap P)$ by {prf:ref}`thm-isomorphism-theorems-for-modules`(2).
So (1) gives $\operatorname{rank}_R(L+P)=\operatorname{rank}_RP+d$ and $\operatorname{rank}_RL=\operatorname{rank}_R(L\cap P)+d$, and both
sides of the equation in (3) are $\operatorname{rank}_RP+d+\operatorname{rank}_R(L\cap P)$.

(4) By {prf:ref}`prop-tensor-product-direct-sums` there is an isomorphism from $K\otimes\bigoplus_iM_i$ to
$\bigoplus_i(K\otimes M_i)$ that takes $q\otimes(x_i)_i$ to $(q\otimes x_i)_i$. So it is $K$-linear. If $B_i$ is a basis of
$K\otimes M_i$, then the disjoint union of the $B_i$ is a basis of this direct sum, and it has $\sum_i|B_i|$ elements.
:::

Products have no such formula. In {prf:ref}`ex-torsion-submodules`(2) every factor $\mathbb{Z}/p$ of $P$ has the rank $0$, but the
element of $P$ all of whose components are $1$ is not a torsion element, so that $\operatorname{rank}_{\mathbb{Z}}P\geq1$.

:::{prf:example} Failure of additivity over rings with zero divisors
:label: ex-failure-of-additivity-of-rank

The following rings $R$ are not integral domains.

1. Let $R=\mathbb{Z}/4$ and $L=2R$. Then $\operatorname{rank}_RR=1$, but $\operatorname{rank}_RL=\operatorname{rank}_R(R/L)=0$.
1. Let $R=\mathbb{Z}\times\mathbb{Z}$ and $L=\mathbb{Z}\times0$. Then $\operatorname{rank}_RR=1$, but
   $\operatorname{rank}_RL=\operatorname{rank}_R(R/L)=0$.
:::

:::{prf:proof}
In both cases $R$ is a nonzero commutative ring, and it is a free module with a basis of one element, so $\operatorname{rank}_RR=1$ by
{prf:ref}`prop-rank-of-free-modules`. If a nonzero scalar takes every element of a module to $0$, then every nonempty family in the
module is dependent, and the rank is $0$. In (1) the scalar $2$ does this for $L$ and for $R/L$. In (2) the scalar $(0,1)$ does it for
$L$, and the scalar $(1,0)$ does it for $R/L$.
:::

Over every nonzero ring one has $\operatorname{rank}_RL+\operatorname{rank}_R(M/L)\leq\operatorname{rank}_RM$ by
{prf:ref}`prop-rank-of-submodules-and-quotients`. Noncommutative rings without zero divisors can differ from integral domains
in another way. If such a ring $R$ is not a right Ore domain ({prf:ref}`def-ore-domain`), then it contains a free right ideal of
infinite rank by {prf:ref}`prop-non-ore`. So the right module $R$ has an infinite rank, although it has a basis with one element.

(sec-rank-and-torsion)=
## Rank and torsion

:::{prf:proposition} Rank zero and torsion
:label: prop-rank-zero-and-torsion

Let $M$ and $N$ be modules, and let $L$ be a submodule of $M$.

1. We have $\operatorname{rank}_RM=0$ if and only if $M$ is a torsion module.
1. If $f\colon M\to N$ is a linear map such that $\ker f$ and $N/f(M)$ are torsion modules, then
   $\operatorname{rank}_RM=\operatorname{rank}_RN$. In particular $\operatorname{rank}_RL=\operatorname{rank}_RM$ if $M/L$ is a torsion
   module, and $\operatorname{rank}_R(M/L)=\operatorname{rank}_RM$ if $L\subseteq T(M)$. So
   $\operatorname{rank}_R(M/T(M))=\operatorname{rank}_RM$.
1. Let $\operatorname{rank}_RM$ be finite. Then $\operatorname{rank}_RL=\operatorname{rank}_RM$ if and only if $M/L$ is a torsion
   module, and $\operatorname{rank}_R(M/L)=\operatorname{rank}_RM$ if and only if $L\subseteq T(M)$.
1. Let $M$ be torsion-free of finite rank. A linear map $f\colon M\to N$ is injective if and only if
   $\operatorname{rank}_Rf(M)=\operatorname{rank}_RM$.
:::

:::{prf:proof}
(1) The rank is $0$ if and only if no family with one member is independent, that is, if for every $x\in M$ there is a nonzero $a\in R$
with $ax=0$.

(2) By (1) and {prf:ref}`thm-additivity-of-rank` we have
$\operatorname{rank}_RM=\operatorname{rank}_R(\ker f)+\operatorname{rank}_Rf(M)=\operatorname{rank}_Rf(M)$ and
$\operatorname{rank}_RN=\operatorname{rank}_Rf(M)+\operatorname{rank}_R(N/f(M))=\operatorname{rank}_Rf(M)$. The next two statements are
the cases of the inclusion $L\to M$ and of the quotient map $M\to M/L$, whose kernel $L$ is a torsion module if $L\subseteq T(M)$. The
last one is the case $L=T(M)$.

(3) In $\operatorname{rank}_RM=\operatorname{rank}_RL+\operatorname{rank}_R(M/L)$ all three ranks are finite. So
$\operatorname{rank}_RL=\operatorname{rank}_RM$ if and only if $\operatorname{rank}_R(M/L)=0$, and
$\operatorname{rank}_R(M/L)=\operatorname{rank}_RM$ if and only if $\operatorname{rank}_RL=0$. By (1) these say that $M/L$ and $L$ are
torsion modules, and $L$ is a torsion module if and only if $L\subseteq T(M)$ by
{prf:ref}`prop-properties-of-torsion-submodules`(2).

(4) An injective map gives an isomorphism from $M$ to $f(M)$. Conversely, let $\operatorname{rank}_Rf(M)=\operatorname{rank}_RM$. As
$f(M)\cong M/\ker f$, we have $\ker f\subseteq T(M)=0$ by (3).
:::

In (3) and (4) the rank has to be finite. Let $M$ be a free module with the basis $e_0,e_1,e_2,\dots$ and $L$ the submodule generated by
$e_1,e_2,\dots$. Then $L$ and $M$ have the rank $\aleph_0$, but $M/L\cong R$ is not a torsion module. The quotient of $M$ by the submodule
generated by $e_0$ has the rank $\aleph_0$ too, and the quotient map is not injective.

:::{prf:proposition} Finitely generated torsion-free modules
:label: prop-finitely-generated-torsion-free-modules

Let $M$ be a module that is generated by $n$ elements, with $n\geq0$ finite. Then $r=\operatorname{rank}_RM$ is finite, and $r\leq n$.

1. There are a submodule $F$ of $M$ that is free with a basis of $r$ elements and a nonzero $a\in R$ such that $aM\subseteq F$.
1. The module $M$ is torsion-free if and only if it is isomorphic to a submodule of $R^m$ for some $m\geq0$. In this case $M$ is
   isomorphic to a submodule of $R^r$ that contains $aR^r$ for some nonzero $a\in R$.
:::

:::{prf:proof}
Let $y_1,\dots,y_n$ generate $M$. Then the elements $1\otimes y_1,\dots,1\otimes y_n$ span the vector space $K\otimes M$ by
{prf:ref}`prop-extension-of-scalars`(1). So $r=\dim_K(K\otimes M)\leq n$ by {prf:ref}`thm-rank-and-localisation`(3) and
{prf:ref}`prop-dimension-of-subspaces`(1).

(1) By {prf:ref}`thm-rank-and-localisation`(2) there is an independent family $x_1,\dots,x_r$ in $M$. It is a basis of the submodule
$F$ that it generates, so $\operatorname{rank}_RF\geq r$, and $\operatorname{rank}_RF\leq r$ by {prf:ref}`thm-additivity-of-rank`(1).
By {prf:ref}`prop-rank-zero-and-torsion`(3) the module $M/F$ is a torsion module. So for every $j$ there is a nonzero $b_j\in R$
with $b_jy_j\in F$. For the product $a=b_1\cdots b_n$, which is $1$ if $n=0$, we have $a\neq0$ and $aM\subseteq F$.

(2) Free modules and their submodules are torsion-free by {prf:ref}`prop-properties-of-torsion-submodules`(3). Conversely, let $M$
be torsion-free, and let $F$ and $a$ be as in (1). The linear map $M\to F$, $x\mapsto ax$, is injective, and its image $aM$ contains $aF$.
An isomorphism $F\cong R^r$ takes $aM$ to a submodule of $R^r$ that contains $aR^r$.
:::

In (2) it is not enough that the rank is finite. The abelian group $\mathbb{Q}$ is torsion-free of rank $1$. It is not isomorphic to a
subgroup of $\mathbb{Z}^m$, because every element of $\mathbb{Q}$ is divisible by all powers of $2$, and in $\mathbb{Z}^m$ only $0$ has
this property.

(sec-tower-law-for-ranks)=
## The tower law

Let $R$ be a subring of an integral domain $T$. Every $T$-module $M$ is also an $R$-module. For fields $R\subseteq T$ the dimensions
satisfy $\dim_RM=\dim_RT\cdot\dim_TM$, and {prf:ref}`prop-rank-of-free-modules` has the same formula for ranks if $T$ is a free
$R$-module and $M$ is a free $T$-module. For other modules over integral domains it needs a hypothesis. The ring $T$ is *algebraic*
over $R$ if every element of $T$ is a zero of a nonzero polynomial with coefficients in $R$.

:::{prf:theorem} Tower law for ranks
:label: thm-tower-law-for-ranks

Let $R$ be a subring of an integral domain $T$, let $K\subseteq L$ be the fields of fractions of $R$ and $T$, and let $M$ be a $T$-module.

1. Suppose that every nonzero element of $T$ divides in $T$ a nonzero element of $R$. Then

   $$
   \operatorname{rank}_RT=[L:K]\qquad\text{and}\qquad\operatorname{rank}_RM=\operatorname{rank}_RT\cdot\operatorname{rank}_TM,
   $$

   with a product of cardinals.
1. The hypothesis of (1) is satisfied if $T$ is algebraic over $R$, and also if $\operatorname{rank}_RT$ is finite.
1. If $M$ is torsion-free as a $T$-module, then $\operatorname{rank}_RM$ and $\operatorname{rank}_RT\cdot\operatorname{rank}_TM$ are
   either both infinite or the same finite number.
:::

:::{prf:proof}
Let $S=R\setminus\{0\}$, and let $E\subseteq L$ be the set of the fractions $t/s$ with $t\in T$ and $s\in S$. This is a subring of $L$
that contains $T$ and $K$, and it is the subspace $KT$ of the vector space $L$ over $K$. So

$$
\operatorname{rank}_RT=\dim_KE
$$

by {prf:ref}`cor-rank-and-extension-of-scalars`(3). The hypothesis of (1) says that $E=L$: a nonzero $t\in T$ has an inverse in $E$
if and only if $tt'=s$ for some $t'\in T$ and $s\in S$, and $E=L$ if and only if all these inverses are in $E$.

(1) Let $E=L$. Then $\operatorname{rank}_RT=\dim_KL=[L:K]$. The map $K\times M\to L\otimes_TM$, $(q,x)\mapsto q\otimes x$, is bilinear
over $R$, so it gives a linear map $g\colon K\otimes_RM\to L\otimes_TM$ with $g(q\otimes x)=q\otimes x$, which is $K$-linear. As $L=E$ is
the ring of fractions of $T$ with respect to its multiplicative set $S$, {prf:ref}`prop-localisation-flat`(1) can be applied to
both sides. By the proposition for $T$ every element of $L\otimes_TM$ has the form $\frac1s\otimes x$ with $s\in S$ and $x\in M$, so $g$
is surjective. An element of the kernel of $g$ has the form $\frac1s\otimes x$ by the proposition for $R$, and $ux=0$ for some $u\in S$ by
the proposition for $T$. So $\frac1s\otimes x=0$ in $K\otimes_RM$. Hence $g$ is an isomorphism, and

$$
\operatorname{rank}_RM=\dim_K(K\otimes_RM)=\dim_K(L\otimes_TM),\qquad\operatorname{rank}_TM=\dim_L(L\otimes_TM)
$$

by {prf:ref}`thm-rank-and-localisation`(3). Let $(e_i)_{i\in I}$ be a basis of $L$ over $K$ and $(v_j)_{j\in J}$ a basis of
$L\otimes_TM$ over $L$. Every element of $L\otimes_TM$ is in exactly one way a sum $\sum_jl_jv_j$ with $l_j\in L$, and every $l_j$ is in
exactly one way a sum $\sum_ic_{ij}e_i$ with $c_{ij}\in K$, where almost all coefficients are $0$. So $(e_iv_j)_{(i,j)\in I\times J}$ is a
basis of $L\otimes_TM$ over $K$, and its cardinality is $|I|\cdot|J|=[L:K]\cdot\operatorname{rank}_TM$.

(2) Let $t\in T$ be nonzero. If $T$ is algebraic over $R$, then $\sum_{k=0}^nc_kt^k=0$ with $c_k\in R$ that are not all $0$. Since $t$ is
not a zero divisor, we may divide by a power of $t$ and assume that $c_0\neq0$. Then $t$ divides $c_0=-t\sum_{k=1}^nc_kt^{k-1}$. If
$\operatorname{rank}_RT$ is finite, then $E$ is a vector space of finite dimension over $K$. The multiplication by $t$ is an injective
$K$-linear map $E\to E$, so it is surjective by {prf:ref}`cor-injective-surjective`, and $t$ has an inverse in $E$.

(3) If $\operatorname{rank}_RT$ is finite, then the two cardinals are equal by (1) and (2). Let $\operatorname{rank}_RT$ be infinite. If
$M=0$, then both cardinals are $0$. Otherwise let $x\in M$ be nonzero. As $M$ is torsion-free over $T$, the map $T\to M$, $t\mapsto tx$,
is injective, and it is $R$-linear. So $\operatorname{rank}_RM\geq\operatorname{rank}_RT$ by {prf:ref}`thm-additivity-of-rank`(1), and
$\operatorname{rank}_RM$ is infinite. Moreover $\operatorname{rank}_TM\geq1$, so that $\operatorname{rank}_RT\cdot\operatorname{rank}_TM$
is infinite too.
:::

The hypothesis of (1) is weaker than the two conditions of (2): if $R=k$ is a field and $T=k(X)$ is the field of rational functions, then
every nonzero element of $T$ divides $1$, but $T$ is not algebraic over $R$, and its rank is infinite.

:::{prf:example} Ranks in infinite extensions
:label: ex-ranks-in-infinite-extensions

Let $k$ be a field, $R=k$, and $T=k[X]$. Then $\operatorname{rank}_RT=\aleph_0$.

1. The field $M=k(X)$ is a torsion-free $T$-module with $\operatorname{rank}_TM=1$. If $k$ is uncountable, then
   $\operatorname{rank}_RM>\aleph_0=\operatorname{rank}_RT\cdot\operatorname{rank}_TM$. So in {prf:ref}`thm-tower-law-for-ranks`(3) the
   two infinite cardinals need not be equal.
1. The $T$-module $M=k[X]/(X)$ is a torsion module with $\operatorname{rank}_RM=1$ and
   $\operatorname{rank}_RT\cdot\operatorname{rank}_TM=\aleph_0\cdot0=0$. So {prf:ref}`thm-tower-law-for-ranks`(3) needs the hypothesis
   that $M$ is torsion-free over $T$.
:::

:::{prf:proof}
The ranks over the field $k$ are the dimensions by {prf:ref}`thm-rank-and-localisation`(3), and the powers of $X$ form a basis of $T$
over $k$.

(1) The field of fractions of $T$ is $M$, so $M$ is torsion-free, and $\operatorname{rank}_TM=\dim_{k(X)}k(X)=1$ by
{prf:ref}`thm-rank-and-localisation`(3). The family of the elements $1/(X-a)$ with $a\in k$ is linearly independent over $k$. For let
$F$ be a finite subset of $k$, and let $\sum_{a\in F}c_a/(X-a)=0$ with $c_a\in k$. Multiplication by $\prod_{b\in F}(X-b)$ gives
$\sum_{a\in F}c_a\prod_{b\in F\setminus\{a\}}(X-b)=0$. If we substitute $a\in F$ for $X$, all other summands vanish, and
$c_a\prod_{b\in F\setminus\{a\}}(a-b)=0$, so $c_a=0$. Hence $\operatorname{rank}_RM\geq|k|>\aleph_0$ if $k$ is uncountable.

(2) The scalar $X$ takes every element of $M$ to $0$, so $\operatorname{rank}_TM=0$ by {prf:ref}`prop-rank-zero-and-torsion`(1). As
a vector space over $k$ the module $M$ has the basis consisting of the coset of $1$.
:::

% history

Steinitz studied matrices whose entries are integers of a number field. In a paper of 1911 a module of degree $n$ is a set of rows of $n$
integers of the field that is closed under sums and under multiplication by integers of the field, and its rank is the greatest rank of a
matrix that is formed from its rows (No. 23 and 24, pp. 342–343 of {cite}`Steinitz1911`). In the second part, of 1912, he assigns to every
module the largest module of the same rank that contains it, and he shows that it consists of the zero row and the rows that are
proportional to a row of the given module (No. 36, pp. 298–299 of {cite}`Steinitz1912`). This contains the first equivalence of
{prf:ref}`prop-rank-zero-and-torsion`(3) for submodules of a free module of finite rank over the ring of integers.

Prüfer's paper of 1924 treats abelian groups of any cardinality. In a proof it uses the subgroup of the elements of finite order
(Section 13, p. 185 of {cite}`Pruefer1924`). A group with more than one element is said to have the rank $1$ if any two of its elements are in
a cyclic subgroup (Section 13, p. 184 of {cite}`Pruefer1924`). This is not the rank of the present page, since the finite cyclic groups with
more than one element have the rank $1$ in that sense and the rank $0$ here. Prüfer remarks that his arguments and results can be extended
to certain other rings of exponents in place of the integers, because the facts of number theory that he uses follow from two properties:
every ideal of the integers is generated by one number, and a product of two integers is zero only if one of them is zero (Section 1, pp. 166–167 of {cite}`Pruefer1924`).

In a paper of 1952 on modules over Dedekind rings Kaplansky uses the torsion submodule of a module over any integral domain and the fact that
the quotient by it is torsion-free. For a torsion-free module he defines the rank as the greatest number of linearly independent elements,
and he says that it is the dimension of the vector space which the module gives over the field of fractions
(p. 327 of {cite}`Kaplansky1952Modules`). Altman and Kleiman define the torsion submodule for any multiplicative set and derive its properties: it
is the kernel of the map to the localisation, and it takes an exact sequence $0\to L\to M\to N$ to an exact sequence
((12.19), pp. 75 and 200, and (13.36), p. 81 of {cite}`AltmanKleiman2013`). That flat modules are torsion-free follows from a property of flat
modules over any ring ((9.28)(1), p. 59 of {cite}`AltmanKleiman2013`) (36.7(1), p. 310 of {cite}`Wisbauer1991`). The submodule $F$ of
{prf:ref}`prop-finitely-generated-torsion-free-modules`(1) is constructed in a proof on the lengths of modules
(proof of (26.16), p. 160 of {cite}`AltmanKleiman2013`). In a paper of 1962 Endo embeds a finitely generated torsion-free module over a commutative
ring into a finitely generated free module, under the hypothesis that it becomes projective over the total ring of fractions
(Lemma 1, pp. 284–285 of {cite}`Endo1962`). Over an integral domain this always holds.

For modules over any integral domain this page follows the Stacks Project, Conrad, and Clark. The Stacks Project has the definitions and
first properties of torsion (Tags 0536, 0537, 0AUS, 0538, and 0AUU of {cite}`StacksProject`). It defines the rank as the dimension over the
field of fractions and treats exact sequences, maps with torsion kernel and cokernel, tensor products, extensions of domains, and finitely
generated modules (Tags 0H9U, 0H9V, 0H9W, 0H9X, 0H9Y, and 0H9Z of {cite}`StacksProject`). Here the rank is defined by independent families, and
{prf:ref}`thm-rank-and-localisation` shows that the two definitions agree. For finitely generated modules this is in Conrad's notes on
tensor products, which also describe the torsion submodule as a kernel and characterise the modules of rank $0$ (Corollary 4.28, p. 23, Theorem 6.13, p. 40, and Example 6.15, p. 41 of {cite}`ConradTensorProducts`).

The torsion element in a tensor square is from the second part of these notes (Example 2.16 and Remark 2.17, p. 7 of {cite}`ConradTensorProductsII`). The embedding of finitely generated torsion-free modules is proved as in Conrad's notes on principal ideal
domains (Lemma 1.2, pp. 1–2 of {cite}`ConradModulesPID`), which also compare the ranks of a free module and a submodule (Corollary 2.16, p. 9 of {cite}`ConradModulesPID`). It is also in Clark's book, together with the basic properties of torsion (Chapter 3, Section 3, pp. 44–45, and Proposition 3.38, p. 63 of {cite}`Clark2025Commutative`) and, as an exercise, the torsion subgroup that is not a direct summand
(Exercise 20.7, p. 408 of {cite}`Clark2025Commutative`). The proof of the tower law reduces it to the products of the elements of two bases,
which prove the tower law for fields (Tag 09G9 of {cite}`StacksProject`). The notes of Clark and Conrad have not been refereed.

% formalisation-note

The formalisation links to Mathlib on this page point to files on torsion, `Mathlib/Algebra/Module/Torsion/Basic.lean` (by
Pierre-Alexandre Bazin), `Free.lean` and `Pi.lean` in the same directory (by Yaël Dillies), and
`Mathlib/RingTheory/Flat/TorsionFree.lean` (by Matthew Jasper and Kevin Buzzard); on localisation,
`Mathlib/Algebra/Module/LocalizedModule/Basic.lean` and `Mathlib/RingTheory/Localization/BaseChange.lean` (both by
Andrew Yang and Jujian Zhang) and `Mathlib/RingTheory/Localization/Module.lean` (by Junyan Xu and Anne Baanen); on algebraic
extensions and transcendental elements, `Mathlib/RingTheory/Algebraic/Integral.lean` and `LinearIndependent.lean` in the
same directory (both by Johan Commelin), and, for the rank of a field of rational functions,
`Mathlib/FieldTheory/MvRatFunc/Rank.lean` (by Jz Pan); and on ranks, in the directory `Mathlib/LinearAlgebra/Dimension`,
`Localization.lean`, `RankNullity.lean`, and `Torsion/Basic.lean` (by Andrew Yang), `Domain.lean`
(by Albert Smith), `Torsion/Finite.lean` (by Mario Carneiro, Johannes Hölzl, Sander Dahmen, and Kim Morrison),
`Constructions.lean` (by these four with Chris Hughes and Anne Baanen), and `DivisionRing.lean` (by these six with
Junyan Xu). Maximal independent subfamilies of a finite family are in `Mathlib/LinearAlgebra/LinearIndependent/Lemmas.lean` (by
Johannes Hölzl, Mario Carneiro, Alexander Bentkamp, and Anne Baanen). Mathlib defines torsion over every commutative semiring, with the
elements that are not zero divisors as the scalars, and over an integral domain these are the nonzero elements. A module is called
torsion-free there if these scalars act injectively. The function `Module.rank` is a cardinal, as on this page. The function
`Module.finrank` is the natural number that agrees with it if the rank is finite, and it is $0$ if the rank is infinite; so the
additivity of `Module.finrank` is stated for finitely generated modules. The additivity of the rank is expressed by a class of rings,
`HasRankNullity`, and every integral domain belongs to it. The tower law of {prf:ref}`thm-tower-law-for-ranks` is in the file
`Domain.lean` for a homomorphism $R\to T$ that need not be injective; if it is not injective, all ranks over $R$ are $0$. The
links to Tau Ceti (by the Tau Ceti contributors) point to files in the directory `TauCeti`: on torsion,
`Algebra/Module/Torsion/Basic.lean`, `Localization.lean` and `Int.lean` in the same directory, and, for
$\mathbb{Q}/\mathbb{Z}$, `Algebra/AddCircle.lean`; on independent families and localisation,
`LinearAlgebra/LinearIndependent/BaseChange.lean`; and on ranks, `LinearAlgebra/Dimension/LinearMap.lean` and
`LinearAlgebra/Dimension/Localization.lean`, the second of which contains the embedding of a finitely generated torsion-free
module into a free module.
