(sec-morita-equivalence)=
# Morita equivalence and full idempotents


Two rings are Morita equivalent if their categories of modules are equivalent, and rings that are not isomorphic can have this property.
Such equivalences arise from idempotents: an idempotent $e$ of a ring $A$ gives one between $A$ and the ring $eAe$ if the ideal that $e$
generates is the whole ring. Such idempotents are called full.

For example, let $R$ be a ring, and let $A=M_2(R)$ be the ring of $2\times2$ matrices, with the matrix units $E_{ij}$. If $N$ is a left
$R$-module, then the columns of length $2$ with entries in $N$ form a left $A$-module $N^2$. Every left $A$-module $M$ is of this form up to
isomorphism, with $N=E_{11}M$ and with the isomorphism $M\to N^2$ that maps $x$ to the column with the entries $E_{11}x$ and $E_{12}x$. So
the left modules over $M_2(R)$ are essentially the left modules over $R$. Here $e=E_{11}$, the ring $eAe$ is isomorphic to $R$, and the
ideal that $e$ generates contains $1=E_{11}+E_{21}E_{11}E_{12}$.

This page contains, as its main results, the theorem that, for an idempotent $e$ of a ring $A$, the functor $M\mapsto eM$ from left
$A$-modules to left $eAe$-modules is an equivalence if and only if $e$ is full, and that $A$ and $eAe$ are Morita equivalent in this case
({prf:ref}`thm-full-idempotents-and-morita-equivalence`); the description of all equivalences between categories of modules by bimodules
({prf:ref}`thm-equivalences-and-bimodules`); and Morita's theorem, which characterises the rings that are Morita equivalent to a given ring
$R$ as the endomorphism rings of the progenerators over $R$, and as the rings $fM_n(R)f$ for full idempotent matrices $f$
({prf:ref}`thm-morita-theorem`).

It also contains the definition of Morita equivalent rings ({prf:ref}`def-morita-equivalent-rings`) and basic properties of equivalences
between categories of modules ({prf:ref}`lem-equivalences-of-module-categories`); full idempotents and corner rings
({prf:ref}`def-full-idempotent`), the functors that belong to an idempotent ({prf:ref}`prop-functors-of-a-corner-ring`), criteria for
fullness ({prf:ref}`prop-characterisations-of-full-idempotents`), examples ({prf:ref}`ex-full-idempotents`), and the ideals of a corner ring
({prf:ref}`prop-ideals-and-full-idempotents`); two methods to find full idempotents, by an induction along a decomposition of the unit
element ({prf:ref}`lem-triangular-families-of-idempotents` and {prf:ref}`ex-triangular-families-of-idempotents`) and in linear categories
({prf:ref}`prop-full-idempotents-and-linear-categories`); progenerators ({prf:ref}`def-progenerator`,
{prf:ref}`lem-generators-and-trace-ideals`, and {prf:ref}`prop-progenerators-and-idempotent-matrices`); a criterion for the Morita
invariance of a property of rings ({prf:ref}`cor-criterion-for-morita-invariance`); and invariants of Morita equivalence, namely the centre
({prf:ref}`prop-centre-and-morita-equivalence`) and the ideals, chain conditions, and dimensions
({prf:ref}`prop-morita-invariant-properties`), with applications to algebras and to semisimple rings
({prf:ref}`ex-morita-equivalence-over-a-commutative-ring` and {prf:ref}`ex-morita-classes-of-semisimple-rings`).

**Conventions.** Rings are associative with a unit element, which homomorphisms of rings preserve. They need not be commutative, and the
zero ring is allowed. An ideal is two-sided unless it is called a left or a right ideal. Modules are *right* modules, unless they are called
left modules, and $1$ acts on them as the identity. A left module over a ring $R$ is the same as a right module over the opposite ring
$R^{\mathrm{op}}$. Homomorphisms of right and of left modules are written on the left of the argument. The category of all right $R$-modules
is denoted by $\mathrm{Mod}(R)$. For subsets $X$ and $Y$ of a ring, or of a ring and a module over it, for which products $xy$ are defined,
$XY$ is the additive group of the finite sums of products $xy$ with $x\in X$ and $y\in Y$. The matrix units of a matrix ring are denoted by
$E_{ij}$, and $M_0(R)$ is the zero ring.

Let $k$ be a commutative ring. A *$k$-algebra* is a ring $A$ with a homomorphism of rings from $k$ to the centre of $A$. Then the category
$\mathrm{Mod}(A)$ is $k$-linear ({prf:ref}`def-linear-category`), with $(cg)(x)=g(x)c$ for $c\in k$ and for a homomorphism $g$, and so is
the category of left $A$-modules, with $(cg)(x)=cg(x)$. Every ring is a $\mathbb{Z}$-algebra in exactly one way.

(sec-morita-equivalent-rings)=
## Morita equivalent rings

:::{prf:definition} Morita equivalent rings
:label: def-morita-equivalent-rings

1. Two rings $R$ and $S$ are *Morita equivalent* if the category of right $R$-modules and the category of right $S$-modules are equivalent
   ({prf:ref}`def-equivalence-of-categories`).
1. Let $k$ be a commutative ring. Two $k$-algebras $R$ and $S$ are *Morita equivalent over $k$* if there is an equivalence between the
   category of right $R$-modules and the category of right $S$-modules that is a $k$-linear functor ({prf:ref}`def-linear-category`). Here
   an element $c\in k$ acts on the homomorphisms by $(cg)(x)=g(x)c$.
1. A property of rings is *Morita invariant* if, for all Morita equivalent rings $R$ and $S$, the ring $S$ has the property whenever $R$ has
   it.
:::

Morita equivalence is an equivalence relation, since equivalences of categories can be composed and have quasi-inverses. By
{prf:ref}`prop-linear-functors`(2) and (3) this holds for Morita equivalence over $k$ as well. Isomorphic rings are Morita equivalent.
Indeed, if $\varphi\colon R\to S$ is an isomorphism, then every $S$-module becomes an $R$-module with $xr=x\varphi(r)$, and this defines an
isomorphism of categories, which is $k$-linear if $\varphi$ is an isomorphism of $k$-algebras. The definition uses right modules, but left
modules give the same notion by {prf:ref}`thm-morita-theorem`. The next lemma shows in particular that two rings are Morita equivalent if
and only if they are Morita equivalent over $\mathbb{Z}$.

:::{prf:lemma} Equivalences between categories of modules
:label: lem-equivalences-of-module-categories

Let $R$ and $S$ be rings, and let $F\colon\mathrm{Mod}(R)\to\mathrm{Mod}(S)$ be an equivalence of categories.

1. The functor $F$ is additive and exact, and it preserves direct sums of arbitrary families.
1. A homomorphism $f$ of $R$-modules is zero, injective, or surjective if and only if $F(f)$ has the same property. A module $M$ is zero if
   and only if $F(M)$ is zero.
1. An $R$-module $P$ is finitely generated and projective if and only if $F(P)$ is.
:::

:::{prf:proof}
Let $G$ be a quasi-inverse of $F$. By {prf:ref}`prop-adjoint-equivalence` each of the functors $F$ and $G$ is a left and a right adjoint of
the other one. So both are additive and exact by {prf:ref}`cor-adjoints-abelian`, and as left adjoints they preserve direct sums, which are
the coproducts, by {prf:ref}`thm-adjoints-preserve-limits`. Additive and exact functors map zero homomorphisms, injective homomorphisms, and
surjective homomorphisms to homomorphisms of the same kind. If $F(f)$ is of one of these kinds, then so is $G(F(f))$, and so is $f$, because
there are isomorphisms $u$ and $v$ with $G(F(f))\,u=vf$. A module is zero if and only if its identity map is zero. This proves (1) and (2),
and (3) is contained in {prf:ref}`thm-morita-invariance-of-k0`(1).
:::

(sec-full-idempotents)=
## Full idempotents

:::{prf:definition} Corner rings and full idempotents
:label: def-full-idempotent

Let $A$ be a ring, and let $e\in A$ be an idempotent, so that $e^2=e$.

1. The *corner ring* of $A$ at $e$ is the set $eAe=\{eae:a\in A\}=\{b\in A:eb=b=be\}$ with the addition and the multiplication of $A$. It is
   a ring with the unit element $e$. If $A$ is an algebra over a commutative ring $k$, then $eAe$ is a $k$-algebra with the homomorphism
   $c\mapsto ce$ from $k$ to the centre of $eAe$.
1. The idempotent $e$ is *full* if $AeA=A$, where $AeA$ is the ideal of $A$ that $e$ generates. Its elements are the finite sums
   $\sum_ia_ieb_i$ with $a_i,b_i\in A$.
:::

The corner ring is a subring of $A$ only if $e=1$, because its unit element is $e$. An idempotent of $A$ is also an idempotent of
$A^{\mathrm{op}}$, the corner ring of $A^{\mathrm{op}}$ at $e$ is $(eAe)^{\mathrm{op}}$, and $e$ is full in $A$ if and only if it is full in
$A^{\mathrm{op}}$. So every statement about left modules in this section has a version for right modules. The idempotent $1$ is always full,
and $0$ is full only in the zero ring.

For a left $A$-module $M$ the set $eM=\{ex:x\in M\}=\{x\in M:ex=x\}$ is a left $eAe$-module, and for a right $A$-module $M$ the set $Me$ is
a right $eAe$-module. In particular $Ae$ is an $A$-$eAe$-bimodule, and $eA$ is an $eAe$-$A$-bimodule
({prf:ref}`def-tensor-product-over-an-associative-ring`).

:::{prf:proposition} The functors that belong to an idempotent
:label: prop-functors-of-a-corner-ring

Let $A$ be a ring, let $e\in A$ be an idempotent, and let $B=eAe$.

1. For every left $A$-module $M$ the maps

   $$
     \begin{gathered}
     \mathrm{Hom}_A(Ae,M)\to eM,\quad f\mapsto f(e),\\
     eA\otimes_AM\to eM,\quad a\otimes x\mapsto ax,
     \end{gathered}
   $$

   are isomorphisms of left $B$-modules that are natural in $M$. Here $b\in B$ acts on $\mathrm{Hom}_A(Ae,M)$ by $(bf)(y)=f(yb)$. The
   functor $M\mapsto eM$ from left $A$-modules to left $B$-modules is exact and preserves direct sums.
1. For every left $B$-module $N$ the map $\eta_N\colon N\to e(Ae\otimes_BN)$, $x\mapsto e\otimes x$, is an isomorphism of $B$-modules that
   is natural in $N$.
1. The functor $N\mapsto Ae\otimes_BN$ from left $B$-modules to left $A$-modules is left adjoint to the functor $M\mapsto eM$. The unit of
   the adjunction is $\eta$, and its counit is the homomorphism

   $$
     \mu_M\colon Ae\otimes_BeM\to M,\qquad y\otimes x\mapsto yx .
   $$
1. For $b\in B$ let $\lambda_b\colon eA\to eA$ be the homomorphism $x\mapsto bx$ of right $A$-modules. The map $b\mapsto\lambda_b$ is an
   isomorphism of rings from $B$ to $\mathrm{End}_A(eA)$.
:::

:::{prf:proof}
Note that $y=ye$ for $y\in Ae$, that $x=ex$ for $x\in eA$ and for $x\in eM$, and that $e$ is the unit element of $B$.

(1) If $f\colon Ae\to M$ is a homomorphism, then $f(e)=f(ee)=ef(e)$ lies in $eM$, and $f(y)=f(ye)=yf(e)$ for all $y\in Ae$. So $f$ is
determined by $f(e)$. Conversely, for $x\in eM$ the map $y\mapsto yx$ is a homomorphism $Ae\to M$ that maps $e$ to $ex=x$. For $b\in B$ we
have $yb\in Ae$, the formula for $bf$ defines a module structure since $(b(b'f))(y)=(b'f)(yb)=f(ybb')$, and $(bf)(e)=f(eb)=f(be)=bf(e)$. The
second map is well defined and $B$-linear, and $x\mapsto e\otimes x$ is its inverse, because $e\otimes ax=ea\otimes x=a\otimes x$ for $a\in
eA$ and $x\in M$, and $ex=x$ for $x\in eM$. Both maps are natural in $M$.

Let $M'\xrightarrow{g}M\xrightarrow{h}M''$ be exact, and let $x\in eM$ with $h(x)=0$. There is $x'\in M'$ with $g(x')=x$, and then $ex'\in
eM'$ satisfies $g(ex')=ex=x$. So $eM'\to eM\to eM''$ is exact. We have $e\bigl(\bigoplus_iM_i\bigr)=\bigoplus_ieM_i$, since $e$ acts on each
component.

(2) We have $e\otimes x=e(e\otimes x)\in e(Ae\otimes_BN)$, and $e\otimes bx=eb\otimes x=be\otimes x=b(e\otimes x)$ for $b\in B$. So $\eta_N$
is well defined and $B$-linear. For $y\in Ae$ the element $ey$ lies in $eAe=B$. The map $Ae\times N\to N$, $(y,x)\mapsto(ey)x$, is balanced
over $B$, because $(e(yb))x=(ey)(bx)$. So there is a homomorphism $\varrho\colon Ae\otimes_BN\to N$ of groups with $\varrho(y\otimes
x)=(ey)x$, and $\varrho(\eta_N(x))=x$. For an element $z=\sum_iy_i\otimes x_i$ of $Ae\otimes_BN$ we have

$$
ez=\sum_iey_i\otimes x_i=\sum_ie(ey_i)\otimes x_i=\sum_ie\otimes(ey_i)x_i=\eta_N(\varrho(z)).
$$

If $z\in e(Ae\otimes_BN)$, then $z=ez=\eta_N(\varrho(z))$. So $\eta_N$ is bijective. It is natural in $N$.

(3) The map $(y,x)\mapsto yx$ is balanced over $B$, so $\mu_M$ is well defined. It is $A$-linear and natural in $M$. The triangle identities
({prf:ref}`thm-adjunction-unit-counit`) hold. Indeed, for $x\in eM$ the composite of $\eta_{eM}$ with the restriction of $\mu_M$ to
$e(Ae\otimes_BeM)$ maps $x$ to $ex=x$. For $y\in Ae$ and $x\in N$ the composite of $\mathrm{id}\otimes\eta_N\colon Ae\otimes_BN\to
Ae\otimes_Be(Ae\otimes_BN)$ with $\mu_{Ae\otimes_BN}$ maps $y\otimes x$ to $y(e\otimes x)=ye\otimes x=y\otimes x$.

(4) The map is a homomorphism of rings, since $\lambda_e$ is the identity of $eA$. It is injective, since $\lambda_b(e)=b$. Let $g$ be an
endomorphism of the right $A$-module $eA$, and let $b=g(e)$. Then $b\in eA$ and $b=g(ee)=g(e)e=be$, so $b\in B$. For $x\in eA$ we have
$g(x)=g(ex)=g(e)x=bx$. So $g=\lambda_b$.
:::

So the functor $M\mapsto eM$ always has the properties of an equivalence on one side: its composite with $N\mapsto Ae\otimes_BN$ is
isomorphic to the identity functor of the category of left $B$-modules. What can fail is that $\mu_M$ is an isomorphism. It is not, for
instance, if $eM=0$ and $M\neq0$. The next proposition characterises the idempotents for which there is no such module $M$.

:::{prf:proposition} Characterisations of full idempotents
:label: prop-characterisations-of-full-idempotents

Let $A$ be a ring, and let $e\in A$ be an idempotent. The following are equivalent.

1. The idempotent $e$ is full.
1. There are $n\in\mathbb{N}$ and $a_1,b_1,\dots,a_n,b_n\in A$ with $\sum_{i=1}^na_ieb_i=1$.
1. If $M$ is a left $A$-module with $eM=0$, then $M=0$.
1. There is no simple left $A$-module $M$ with $eM=0$.
1. If $M$ is a right $A$-module with $Me=0$, then $M=0$.
1. There is no simple right $A$-module $M$ with $Me=0$.
:::

:::{prf:proof}
The conditions (1) and (2) are equivalent, because an ideal of $A$ is equal to $A$ if and only if it contains $1$. Let (2) hold and let
$eM=0$. Then $x=\sum_ia_ieb_ix=0$ for every $x\in M$, and so (3) holds. Simple modules are not zero, so (3) implies (4). Assume that $e$ is
not full. Then $AeA$ is a left ideal of $A$ that does not contain $1$. By Zorn's lemma there is a left ideal $L$ that contains $AeA$ and is
maximal among the left ideals without the element $1$. A left ideal that contains $L$ is $L$ or $A$, so the left $A$-module $M=A/L$ is
simple, and $eM=0$ because $eA\subseteq AeA\subseteq L$. So (4) implies (1). The conditions (5) and (6) are the conditions (3) and (4) for
the ring $A^{\mathrm{op}}$, and $e$ is full in $A$ if and only if it is full in $A^{\mathrm{op}}$.
:::

:::{prf:theorem} Full idempotents and Morita equivalence
:label: thm-full-idempotents-and-morita-equivalence

Let $A$ be a ring, let $e\in A$ be an idempotent, and let $B=eAe$ be the corner ring.

1. Suppose that $e$ is full. Then the functor $M\mapsto eM$ from the category of all left $A$-modules to the category of all left
   $B$-modules is an equivalence, and $N\mapsto Ae\otimes_BN$ is a quasi-inverse. The natural isomorphisms are the maps $\eta_N\colon N\to
   e(Ae\otimes_BN)$ and $\mu_M\colon Ae\otimes_BeM\to M$ of {prf:ref}`prop-functors-of-a-corner-ring`.
1. Suppose that $e$ is full. Then the functor $M\mapsto Me$ from the category of all right $A$-modules to the category of all right
   $B$-modules is an equivalence, and $N\mapsto N\otimes_BeA$ is a quasi-inverse. In particular, $A$ and $B$ are Morita equivalent.
1. If $A$ is an algebra over a commutative ring $k$, then the functors in (1) and (2) are $k$-linear. So $A$ and $B$ are Morita equivalent
   over $k$ if $e$ is full.
1. Conversely, if one of the functors $M\mapsto eM$ on left $A$-modules and $M\mapsto Me$ on right $A$-modules is an equivalence, or only
   faithful, then $e$ is full.
:::

:::{prf:proof}
(1) The map $\eta_N$ is an isomorphism for every idempotent $e$ by {prf:ref}`prop-functors-of-a-corner-ring`(2), and $\eta$ and $\mu$ are
natural. It remains to show that $\mu_M$ is bijective for every left $A$-module $M$. By
{prf:ref}`prop-characterisations-of-full-idempotents` there are $a_i,b_i\in A$ with $\sum_ia_ieb_i=1$. Consider the additive map

$$
\nu\colon M\to Ae\otimes_BeM,\qquad\nu(x)=\sum_ia_ie\otimes eb_ix .
$$

We have $\mu_M(\nu(x))=\sum_ia_ieeb_ix=\sum_ia_ieb_ix=x$ for $x\in M$. Now let $y\in Ae$ and $x\in eM$. Then $y=ye$, so $eb_iy=eb_iye$ is an
element of $B$, and it can be moved across the tensor sign:

$$
\nu(\mu_M(y\otimes x))=\sum_ia_ie\otimes(eb_iy)x=\sum_ia_ie(eb_iy)\otimes x=\Bigl(\sum_ia_ieb_i\Bigr)y\otimes x=y\otimes x .
$$

So $\nu$ is the inverse of $\mu_M$.

(2) The idempotent $e$ is full in $A^{\mathrm{op}}$, and the corner ring of $A^{\mathrm{op}}$ at $e$ is $B^{\mathrm{op}}$. Item (1) for
$A^{\mathrm{op}}$ is the assertion, because left modules over $A^{\mathrm{op}}$ and $B^{\mathrm{op}}$ are right modules over $A$ and $B$,
the left ideal of $A^{\mathrm{op}}$ that $e$ generates is $eA$, and $eA\otimes_{B^{\mathrm{op}}}N\cong N\otimes_BeA$ by
{prf:ref}`prop-tensor-product-over-an-associative-ring`(7), which is an isomorphism of right $A$-modules.

(3) Let $c\in k$. The functor $M\mapsto eM$ maps a homomorphism $g$ to its restriction, and so it maps $cg$ to $c$ times the restriction of
$g$. The functor $N\mapsto Ae\otimes_BN$ maps $cg$ to the homomorphism $y\otimes x\mapsto y\otimes cg(x)=y\otimes(ce)g(x)=yc\otimes
g(x)=c(y\otimes g(x))$. So both are $k$-linear, and the same computation with the sides exchanged applies to (2).

(4) An equivalence is faithful ({prf:ref}`thm-equivalence-criterion`). Suppose that $M\mapsto eM$ is faithful, and let $M$ be a left
$A$-module with $eM=0$. The functor maps the identity and the zero endomorphism of $M$ to the same endomorphism of the zero module, so they
are equal and $M=0$. By {prf:ref}`prop-characterisations-of-full-idempotents` the idempotent $e$ is full. For the other functor apply this
to $A^{\mathrm{op}}$.
:::

:::{prf:example} Full idempotents and idempotents that are not full
:label: ex-full-idempotents

1. Let $R$ be a ring, let $n\geq1$, let $A=M_n(R)$, and let $e=E_{11}$. Since $\sum_iE_{i1}eE_{1i}=\sum_iE_{ii}=1$, the idempotent $e$ is
   full. The corner ring is $\{rE_{11}:r\in R\}$, and it is isomorphic to $R$. So $R$ and $M_n(R)$ are Morita equivalent. The equivalence
   $M\mapsto Me$ between the categories of right modules is a quasi-inverse of the functor in {prf:ref}`thm-morita-invariance-of-k0`(2).
   Indeed, this functor maps $M$ to the module $M^{1\times n}$ of rows, and $M^{1\times n}E_{11}$ consists of the rows $(x,0,\dots,0)$ with
   $x\in M$.
1. Let $K$ be a field, let $A$ be the ring of the upper triangular $2\times2$ matrices over $K$, and let $e=E_{11}$. Then
   $AeA=KE_{11}+KE_{12}$, so $e$ is not full. The simple left $A$-module $A/AeA$, which is one-dimensional over $K$, is annihilated by $e$.
1. Let $e$ be an idempotent in the centre of a ring $A$. Then $AeA=eA$, and $1\in eA$ implies $e=1$, since $e$ acts on $eA$ as the identity.
   So $1$ is the only full idempotent in the centre of $A$. In particular, $1$ is the only full idempotent of a commutative ring.
1. The rings $A$ and $eAe$ can be isomorphic although $e$ is not full. Let $R$ be a nonzero ring, let $A=R^{\mathbb{N}}$ be the ring of all
   sequences in $R$ with the operations of the components, and let $e=(0,1,1,\dots)$. The map $(x_0,x_1,\dots)\mapsto(0,x_0,x_1,\dots)$ is
   an isomorphism from $A$ to $eAe$, and $e$ is not full by (3). So {prf:ref}`thm-full-idempotents-and-morita-equivalence`(4) is a statement
   about the two functors, and not about the mere existence of an equivalence.
:::

:::{prf:proposition} Ideals of a corner ring
:label: prop-ideals-and-full-idempotents

Let $A$ be a ring, let $e\in A$ be a full idempotent, and let $B=eAe$.

1. The maps $I\mapsto eIe=I\cap B$ and $J\mapsto AJA$ are bijections, inverse to each other, between the set of the ideals $I$ of $A$ and
   the set of the ideals $J$ of $B$. They preserve inclusions, so that $I\subseteq I'$ if and only if $eIe\subseteq eI'e$.
1. We have $e(II')e=(eIe)(eI'e)$ for all ideals $I$ and $I'$ of $A$.
1. Let $I$ be an ideal of $A$. The class $\bar e=e+I$ is a full idempotent of $A/I$, and its corner ring is isomorphic to $B/eIe$. So the
   rings $A/I$ and $B/eIe$ are Morita equivalent.
1. We have $e(\mathrm{rad}\,A)e=\mathrm{rad}\,B$.
:::

:::{prf:proof}
(1) Let $I$ be an ideal of $A$. The set $eIe$ is contained in $I\cap B$, and an element $x$ of $I\cap B$ satisfies $x=exe\in eIe$. So
$eIe=I\cap B$, and this is an ideal of $B$. Since $AeA=A$,

$$
I=AIA=(AeA)I(AeA)=Ae(AIA)eA=A(eIe)A .
$$

Let $J$ be an ideal of $B$. Then $AJA$ is an ideal of $A$, and as $J=eJe$ we have $e(AJA)e=(eAe)J(eAe)=BJB=J$. So the two maps are inverse
to each other. Both of them preserve inclusions.

(2) As $I=IA$, $I'=AI'$, and $A=AeA$, we have $II'=IAI'=I(AeA)I'=IeI'$. Hence $e(II')e=eIeI'e=(eIe)(eI'e)$.

(3) The ideal of $A/I$ that $\bar e$ generates is the image of $AeA=A$. The homomorphism $B\to\bar e(A/I)\bar e$ of rings that maps $b$ to
$b+I$ is surjective, and its kernel is $B\cap I=eIe$. Now apply {prf:ref}`thm-full-idempotents-and-morita-equivalence`(2).

(4) For every left $A$-module $M$ and every $b\in B$ we have $beM=bM$. So the annihilator of the $B$-module $eM$ is $B\cap\mathrm{ann}\,M$.
If $M$ is simple, then so is $eM$. Indeed $eM\neq0$ by {prf:ref}`prop-characterisations-of-full-idempotents`, and if $x\in eM$ is not zero,
then $Bx=eAex=eAx=eM$. Conversely, let $N$ be a simple left $B$-module. By {prf:ref}`thm-full-idempotents-and-morita-equivalence`(1) there
is a left $A$-module $M$ with $eM\cong N$, and $M$ is simple. Indeed $M\neq0$. Let $L$ be a submodule of $M$. Then $eL$ is a submodule of
$eM$, so it is $0$ or $eM$. In the first case $L=0$ by {prf:ref}`prop-characterisations-of-full-idempotents`. In the second case $e(M/L)=0$,
and $L=M$ for the same reason.

By {prf:ref}`prop-primitive-ideals` the radical of a ring is the intersection of the annihilators of the simple left modules. So
$\mathrm{rad}\,B$ is the intersection of the ideals $B\cap\mathrm{ann}\,M$ for all simple left $A$-modules $M$, which is
$B\cap\mathrm{rad}\,A=e(\mathrm{rad}\,A)e$.
:::

(sec-full-idempotents-from-decompositions)=
## Full idempotents from decompositions of the unit element

If the unit element of a ring is a sum of orthogonal idempotents, then a full idempotent can often be found by an induction over the
summands.

:::{prf:lemma} Triangular families of idempotents
:label: lem-triangular-families-of-idempotents

Let $A$ be a ring, and let $X$ be a finite partially ordered set. Let $(u_x)_{x\in X}$ be a family of idempotents of $A$ with $\sum_{x\in
X}u_x=1$ and with $u_xu_y=0$ for $x\neq y$. For every $x\in X$ let $e_x\in u_xAu_x$ be an idempotent such that

$$
u_x-e_x\in\sum_{y<x}Au_yA .
$$

Then $e=\sum_{x\in X}e_x$ is a full idempotent of $A$, and $eAe$ is the direct sum of the groups $e_xAe_y$ for $x,y\in X$.
:::

:::{prf:proof}
For $x\neq y$ we have $e_xe_y=e_xu_xu_ye_y=0$. So $e$ is idempotent, and $ee_x=e_x=e_xe$. In particular $e_x=ee_x$ is an element of the
ideal $AeA$. We show that $u_x\in AeA$ for all $x\in X$. If this is false, then, since $X$ is finite, there is a minimal element $x$ among
the elements with $u_x\notin AeA$. So $u_y\in AeA$ for all $y<x$, and $u_x-e_x\in\sum_{y<x}Au_yA\subseteq AeA$. Hence $u_x=e_x+(u_x-e_x)\in
AeA$, which is a contradiction. So $1=\sum_xu_x\in AeA$, and $e$ is full.

For $a\in A$ we have $eae=\sum_{x,y}e_xae_y$, so $eAe$ is the sum of its subgroups $e_xAe_y=e(e_xAe_y)e$. The sum is direct, because
$e_xze_y=z_{xy}$ for $z=\sum_{x',y'}z_{x'y'}$ with $z_{x'y'}\in e_{x'}Ae_{y'}$.
:::

For a minimal element $x$ of $X$ the condition says that $e_x=u_x$. In general the summand $u_x$ of $1$ is replaced by $e_x$, and the
difference $u_x-e_x$ is an element of the ideal that the summands $u_y$ with $y<x$ generate.

:::{prf:example} A linear category with two objects
:label: ex-triangular-families-of-idempotents

Let $k$ be a commutative ring, and let $c\in k$ be an invertible element. Let $\mathcal C$ be the $k$-linear category with two objects $1$
and $2$ and with morphisms $s\colon1\to2$ and $t\colon2\to1$ such that $ts=c1_1$ and such that the $k$-modules $\mathcal C(1,1)$, $\mathcal
C(1,2)$, $\mathcal C(2,1)$, and $\mathcal C(2,2)$ are free with the bases $\{1_1\}$, $\{s\}$, $\{t\}$, and $\{1_2,st\}$. Let $A$ be the
$k$-algebra that corresponds to $\mathcal C$ ({prf:ref}`ex-linear-categories`(3)), so that $1=1_1+1_2$ in $A$. These data determine the
composition, for instance $(st)^2=s(ts)t=cst$. They are consistent, because

$$
1_1\mapsto(E_{11},0),\qquad s\mapsto(E_{21},0),\qquad t\mapsto(cE_{12},0),\qquad1_2\mapsto(E_{22},1)
$$

identifies $A$ with the algebra $M_2(k)\times k$. Put

$$
e_1=1_1,\qquad e_2=1_2-c^{-1}st .
$$

Then $(c^{-1}st)^2=c^{-1}st$, so $e_2$ is idempotent, and $1_2-e_2=c^{-1}s1_1t\in A1_1A$. {prf:ref}`lem-triangular-families-of-idempotents`,
for $X=\{1,2\}$ with $1<2$, $u_1=1_1$, and $u_2=1_2$, shows that $e=e_1+e_2$ is full. We have $e_2s=s-c^{-1}s(ts)=0$ and
$te_2=t-c^{-1}(ts)t=0$. So $e_2Ae_1=0$, $e_1Ae_2=0$, $e_1Ae_1=k1_1$, and $e_2Ae_2=ke_2$, and the corner ring $eAe$ is isomorphic to $k\times
k$. By {prf:ref}`thm-full-idempotents-and-morita-equivalence` the category of left $A$-modules is equivalent to the category of pairs of
$k$-modules, although a left $\mathcal C$-module $M$ consists of two $k$-modules $M(1)$ and $M(2)$ and two homomorphisms $M(s)\colon M(1)\to
M(2)$ and $M(t)\colon M(2)\to M(1)$ such that $M(t)M(s)$ is the multiplication by $c$. The two $k$-modules of the pair are $e_1M=M(1)$ and
$e_2M$, which is the kernel of $M(t)\colon M(2)\to M(1)$. Indeed $te_2=0$, and $e_2x=x$ for all $x\in M(2)$ with $tx=0$.
:::

:::{prf:proposition} Full idempotents and linear categories
:label: prop-full-idempotents-and-linear-categories

Let $k$ be a commutative ring, let $\mathcal C$ be a $k$-linear category with finitely many objects, and let $A_{\mathcal C}$ be the
$k$-algebra $\bigoplus_{X,Y}\mathcal C(X,Y)$ of {prf:ref}`ex-linear-categories`(3). Let $T$ be a set of objects of $\mathcal C$, let
$\mathcal D$ be the full subcategory of $\mathcal C$ with the set $T$ of objects, and let $e=\sum_{X\in T}1_X\in A_{\mathcal C}$.

1. The element $e$ is idempotent, and its corner ring $eA_{\mathcal C}e$ is the $k$-algebra $A_{\mathcal D}$.
1. The idempotent $e$ is full if and only if for every object $X$ of $\mathcal C$ there are $n\in\mathbb{N}$, objects $T_1,\dots,T_n\in T$,
   and morphisms $f_i\colon X\to T_i$ and $g_i\colon T_i\to X$ with $\sum_{i=1}^ng_if_i=1_X$. This is the case if every object of $\mathcal
   C$ is isomorphic to an object in $T$.
1. If the condition in (2) holds, then the restriction of functors from $\mathcal C$ to $\mathcal D$ is an equivalence from the category of
   left $\mathcal C$-modules to the category of left $\mathcal D$-modules, and also from the category of right $\mathcal C$-modules to the
   category of right $\mathcal D$-modules. The $k$-algebras $A_{\mathcal C}$ and $A_{\mathcal D}$ are Morita equivalent over $k$.
:::

:::{prf:proof}
Put $A=A_{\mathcal C}$. The elements $1_X$ are orthogonal idempotents of $A$, and $1_YA1_X=\mathcal C(X,Y)$.

(1) So $e$ is idempotent, and $eAe=\bigoplus_{X,Y\in T}\mathcal C(X,Y)$.

(2) By the definition of the product, $AeA$ consists of the finite sums of composites $gf$ of morphisms $f\colon X\to Z$ and $g\colon Z\to
Y$ with $Z\in T$. If $e$ is full, then $1_X$ is such a sum $\sum_ig_if_i$. After multiplication by $1_X$ on both sides, only the terms
remain in which $f_i$ has the source $X$ and $g_i$ has the target $X$. This is the condition. Conversely, the condition says that $1_X\in
AeA$ for every object $X$, and then $1=\sum_X1_X\in AeA$. If $h\colon X\to Z$ is an isomorphism with $Z\in T$, then $1_X=h^{-1}h$.

(3) By {prf:ref}`ex-linear-categories`(3) the functor $M\mapsto\bigoplus_XM(X)$ is an equivalence from the category of left $\mathcal
C$-modules to the category of left $A$-modules, and there is such an equivalence for $\mathcal D$. We have
$e\bigl(\bigoplus_XM(X)\bigr)=\bigoplus_{X\in T}M(X)$, and this is the $A_{\mathcal D}$-module that belongs to the restriction of $M$ to
$\mathcal D$. So the composite of the restriction functor with the equivalence for $\mathcal D$ is equal to the composite of the equivalence
for $\mathcal C$ with the functor $N\mapsto eN$, which is an equivalence by {prf:ref}`thm-full-idempotents-and-morita-equivalence`(1).
Therefore the restriction functor is an equivalence. Right $\mathcal C$-modules are left $\mathcal C^{\mathrm{op}}$-modules, and the
condition in (2) for $\mathcal C$ and $T$ is the same as the condition for $\mathcal C^{\mathrm{op}}$ and $T$, with the roles of $f_i$ and
$g_i$ exchanged. So the assertion on right modules follows. The last assertion is {prf:ref}`thm-full-idempotents-and-morita-equivalence`(3).
:::

(sec-progenerators-and-moritas-theorem)=
## Progenerators and Morita's theorem

:::{prf:definition} Generators and progenerators
:label: def-progenerator

Let $R$ be a ring, and let $P$ be a right $R$-module.

1. The *trace ideal* $\mathrm{tr}(P)$ of $P$ is the set of the finite sums $\sum_ig_i(x_i)$ with $g_i\in\mathrm{Hom}_R(P,R)$ and $x_i\in P$.
1. The module $P$ is a *generator* if $\mathrm{tr}(P)=R$.
1. The module $P$ is a *progenerator* if it is a finitely generated projective module ({prf:ref}`def-projective-module`) and a generator.

For left $R$-modules the same definitions are made, with $\mathrm{Hom}_R(P,R)$ the group of the homomorphisms of left modules.
:::

The set $\mathrm{tr}(P)$ is an ideal of $R$. Indeed, for $g\in\mathrm{Hom}_R(P,R)$, $x\in P$, and $r\in R$ we have $g(x)r=g(xr)$, and the
map $y\mapsto rg(y)$ is an element of $\mathrm{Hom}_R(P,R)$ as well. For $n\geq1$ the module $R^n$ is a progenerator.

:::{prf:lemma} Characterisations of generators
:label: lem-generators-and-trace-ideals

Let $R$ be a ring, and let $P$ be a right $R$-module.

1. The following are equivalent.

   1. The module $P$ is a generator.
   1. There are $n\in\mathbb{N}$ and a surjective homomorphism $P^n\to R$.
   1. There is $n\in\mathbb{N}$ such that $R$ is isomorphic to a direct summand of $P^n$.
   1. For every right $R$-module $M$, every element of $M$ is a finite sum $\sum_ig_i(x_i)$ with $g_i\in\mathrm{Hom}_R(P,M)$ and $x_i\in P$.
   1. For every homomorphism $h\colon M\to M'$ of right $R$-modules with $h\neq0$ there is a homomorphism $g\colon P\to M$ with $hg\neq0$.
1. Let $S$ be a ring, and let $F\colon\mathrm{Mod}(R)\to\mathrm{Mod}(S)$ be an equivalence. Then $P$ is a generator if and only if $F(P)$
   is, and $P$ is a progenerator if and only if $F(P)$ is.
:::

:::{prf:proof}
(1) (a) implies (b): Let $\sum_{i=1}^ng_i(x_i)=1$. The image of the homomorphism $P^n\to R$, $(y_1,\dots,y_n)\mapsto\sum_ig_i(y_i)$, is a
right ideal that contains $1$. (b) implies (c): The module $R$ is free, so the surjective homomorphism has a right inverse by
{prf:ref}`prop-projective-modules-are-direct-summands`(2), and $R$ is isomorphic to a direct summand of $P^n$. (c) implies (d): There is a
surjective homomorphism $h\colon P^n\to R$. Choose $y=(y_1,\dots,y_n)\in P^n$ with $h(y)=1$. For $x\in M$ let $g_i\colon P\to M$ map $z$ to
$x\,h(0,\dots,z,\dots,0)$, with $z$ in the place $i$. Then $\sum_ig_i(y_i)=x\,h(y)=x$. (d) implies (e): Choose $x\in M$ with $h(x)\neq0$,
and write $x=\sum_ig_i(x_i)$ as in (d). Then $hg_i\neq0$ for some $i$. (e) implies (a): If $\mathrm{tr}(P)\neq R$, then the projection
$h\colon R\to R/\mathrm{tr}(P)$ is not zero, but $hg=0$ for every $g\in\mathrm{Hom}_R(P,R)$.

(2) Let $G$ be a quasi-inverse of $F$, and let $\varepsilon\colon FG\to\mathrm{id}$ be a natural isomorphism. Let $P$ be a generator, and
let $h\colon N\to N'$ be a nonzero homomorphism of right $S$-modules. By {prf:ref}`lem-equivalences-of-module-categories`(2) we have
$G(h)\neq0$, so there is $g\colon P\to G(N)$ with $G(h)g\neq0$. Then

$$
h\,\varepsilon_N\,F(g)=\varepsilon_{N'}\,F(G(h))\,F(g)=\varepsilon_{N'}\,F(G(h)g)\neq0 .
$$

So $F(P)$ satisfies (e), and it is a generator. Conversely, if $F(P)$ is a generator, then so is $G(F(P))$, by the same argument for $G$,
and it is isomorphic to $P$. By {prf:ref}`lem-equivalences-of-module-categories`(3), $P$ is finitely generated and projective if and only if
$F(P)$ is.
:::

Condition (d) says that the submodule of $M$ generated by the images of all homomorphisms $P\to M$ is $M$. So the generators are the
generators of the category $\mathrm{Mod}(R)$ in the sense of {prf:ref}`def-grothendieck-axioms`. Condition (e) says that the functor
$\mathrm{Hom}_R(P,-)$ is faithful.

:::{prf:proposition} Progenerators and idempotent matrices
:label: prop-progenerators-and-idempotent-matrices

Let $R$ be a ring, let $n\geq1$, let $f=(f_{ij})\in M_n(R)$ be an idempotent, and let $P=fR^n$, where $R^n$ is the right $R$-module of
columns.

1. The map that sends $a\in fM_n(R)f$ to the endomorphism $x\mapsto ax$ of $P$ is an isomorphism of rings from $fM_n(R)f$ to
   $\mathrm{End}_R(P)$.
1. The trace ideal $\mathrm{tr}(P)$ is the ideal of $R$ that the entries $f_{ij}$ generate, and $M_n(R)fM_n(R)=M_n(\mathrm{tr}(P))$.
1. The module $P$ is a progenerator if and only if $f$ is a full idempotent of $M_n(R)$.
1. Every progenerator over $R$ is isomorphic to $f'R^m$ for some $m\geq1$ and some full idempotent $f'$ of $M_m(R)$.
:::

:::{prf:proof}
We have $fx=x$ for $x\in P$.

(1) For $a\in fM_n(R)f$ and $x\in P$ we have $ax=fax\in P$, and the map is a homomorphism of rings that maps the unit element $f$ to the
identity. If $ax=0$ for all $x\in P$, then $ay=(af)y=a(fy)=0$ for all $y\in R^n$, so $a=0$. Let $h$ be an endomorphism of $P$. The
homomorphism $R^n\to R^n$, $y\mapsto h(fy)$, is the multiplication by a matrix $a$. Since $h(fy)\in P$, we have $fay=ay$ for all $y$, and so
$fa=a$. Since $h(f(fy))=h(fy)$, we have $af=a$. So $a\in fM_n(R)f$, and $h(x)=h(fx)=ax$ for $x\in P$.

(2) Let $T$ be the ideal that the entries $f_{ij}$ generate. If $g\colon P\to R$ is a homomorphism, then $y\mapsto g(fy)$ is a homomorphism
$R^n\to R$, so there are $c_1,\dots,c_n\in R$ with $g(fy)=\sum_ic_iy_i$ for all $y\in R^n$. For $x\in P$ and $y\in R^n$ with $x=fy=f(fy)$
this gives

$$
g(x)=\sum_ic_i(fy)_i=\sum_{i,j}c_if_{ij}y_j\in T .
$$

Conversely, let $c,d\in R$. The element $cf_{ij}d$ is the value of the homomorphism $P\to R$, $x\mapsto cx_i$, at the column
$f(\epsilon_jd)$, where $\epsilon_j$ is the $j$-th column of the unit matrix. So $\mathrm{tr}(P)=T$. By {prf:ref}`lem-matrix-ideals` the
ideal $M_n(R)fM_n(R)$ is $M_n(\mathfrak A)$ for an ideal $\mathfrak A$ of $R$. It contains $f$, so $T\subseteq\mathfrak A$. On the other
hand $f\in M_n(T)$, so $M_n(\mathfrak A)\subseteq M_n(T)$ and $\mathfrak A\subseteq T$.

(3) The module $P$ is finitely generated and projective by {prf:ref}`prop-projective-modules-and-idempotent-matrices`(1). By (2) the
idempotent $f$ is full if and only if $M_n(\mathrm{tr}(P))=M_n(R)$, and this means that $\mathrm{tr}(P)=R$, since $n\geq1$.

(4) By {prf:ref}`prop-projective-modules-and-idempotent-matrices`(1) every finitely generated projective module is isomorphic to $f'R^m$ for
some $m\in\mathbb{N}$ and some idempotent $f'\in M_m(R)$. If $m=0$, then we replace $f'$ by the zero matrix in $M_1(R)$. Now apply (3).
:::

For $n=1$ the proposition says that, for an idempotent $e$ of a ring $A$, the trace ideal of the right $A$-module $eA$ is $AeA$, and that
$eA$ is a progenerator if and only if $e$ is full. A generator $P$ is a *faithful* module, which means that no nonzero element $r$ of $R$
satisfies $Pr=0$. Indeed, if $Pr=0$, then $g(x)r=g(xr)=0$ for all $g\in\mathrm{Hom}_R(P,R)$ and $x\in P$, so $Rr=\mathrm{tr}(P)r=0$. The
converse is false for finitely generated projective modules. Let $A$ be the ring of upper triangular matrices and $e=E_{11}$ as in
{prf:ref}`ex-full-idempotents`(2). The right module $eA=KE_{11}+KE_{12}$ is not a generator, but it is faithful, since $E_{11}a=\alpha
E_{11}+\beta E_{12}$ and $E_{12}a=\gamma E_{12}$ for $a=\alpha E_{11}+\beta E_{12}+\gamma E_{22}$.

:::{prf:theorem} Equivalences and bimodules
:label: thm-equivalences-and-bimodules

Let $R$ and $S$ be rings.

1. Let $P$ be an $S$-$R$-bimodule, and let $Q$ be an $R$-$S$-bimodule, such that there are isomorphisms of bimodules $P\otimes_RQ\cong S$
   and $Q\otimes_SP\cong R$. Then

   $$
     -\otimes_RQ\colon\mathrm{Mod}(R)\to\mathrm{Mod}(S)\qquad\text{and}\qquad-\otimes_SP\colon\mathrm{Mod}(S)\to\mathrm{Mod}(R)
   $$

   are equivalences that are quasi-inverse to each other. In the same way, $P\otimes_R-$ and $Q\otimes_S-$ are quasi-inverse equivalences
   between the categories of left $R$-modules and of left $S$-modules.
1. In the situation of (1) the right $R$-module $P$ is a progenerator, and the map that sends $s\in S$ to the endomorphism $x\mapsto sx$ of
   $P$ is an isomorphism of rings from $S$ to $\mathrm{End}_R(P)$. Likewise $Q$ is a progenerator as a right $S$-module, and
   $R\cong\mathrm{End}_S(Q)$ by the multiplication from the left.
1. Every equivalence is of this form. Let $F\colon\mathrm{Mod}(R)\to\mathrm{Mod}(S)$ be an equivalence with the quasi-inverse $G$. For a
   module $M$ and $x\in M$ let $\lambda_x$ be the homomorphism $r\mapsto xr$ from $R$ or $S$ to $M$. Let $Q=F(R)$ and $P=G(S)$. Then $Q$ is
   an $R$-$S$-bimodule with $rq=F(\lambda_r)(q)$ for $r\in R$ and $q\in Q$, and $P$ is an $S$-$R$-bimodule with $sp=G(\lambda_s)(p)$ for
   $s\in S$ and $p\in P$. There are isomorphisms

   $$
     \begin{gathered}
     \tau_M\colon M\otimes_RQ\to F(M),\quad x\otimes q\mapsto F(\lambda_x)(q),\\
     N\otimes_SP\to G(N),\quad y\otimes p\mapsto G(\lambda_y)(p),
     \end{gathered}
   $$

   that are natural in the right $R$-module $M$ and in the right $S$-module $N$, and there are isomorphisms of bimodules $P\otimes_RQ\cong
   S$ and $Q\otimes_SP\cong R$.
1. Let $R$ and $S$ be algebras over a commutative ring $k$. If $cp=pc$ and $cq=qc$ for all $c\in k$, $p\in P$, and $q\in Q$ in (1), then the
   equivalences in (1) are $k$-linear, and the isomorphisms of rings in (2) are isomorphisms of $k$-algebras. If the functor $F$ in (3) is
   $k$-linear, then the bimodules $P$ and $Q$ in (3) have this property.
:::

:::{prf:proof}
(1) Let $M$ be a right $S$-module. By {prf:ref}`prop-tensor-product-over-an-associative-ring`(3) and (4) there are isomorphisms

$$
(M\otimes_SP)\otimes_RQ\cong M\otimes_S(P\otimes_RQ)\cong M\otimes_SS\cong M .
$$

They are natural in $M$, and they are isomorphisms of right $S$-modules. For the first one this follows from its naturality in $Q$, since
the multiplication by an element of $S$ from the right is an endomorphism of the left $R$-module $Q$. So the composite of the functors
$-\otimes_SP$ and $-\otimes_RQ$ is isomorphic to the identity functor of $\mathrm{Mod}(S)$. The composite in the other order, and the
functors on left modules, are treated in the same way.

(2) The functor $-\otimes_SP$ is an equivalence, and it maps the right $S$-module $S$, which is a progenerator, to $S\otimes_SP\cong P$. So
$P$ is a progenerator by {prf:ref}`lem-generators-and-trace-ideals`(2). For $s\in S$ let $\lambda_s$ be the endomorphism $x\mapsto sx$ of
the right $S$-module $S$. The map $s\mapsto\lambda_s$ is an isomorphism of rings from $S$ to $\mathrm{End}_S(S)$, because every endomorphism
$g$ of this module satisfies $g(x)=g(1)x$. An equivalence is fully faithful ({prf:ref}`thm-equivalence-criterion`) and additive, so
$s\mapsto\lambda_s\otimes\mathrm{id}_P$ is an isomorphism of rings from $S$ to $\mathrm{End}_R(S\otimes_SP)$. The isomorphism
$S\otimes_SP\to P$, $s'\otimes p\mapsto s'p$, carries $\lambda_s\otimes\mathrm{id}_P$ to the multiplication by $s$. The assertion on $Q$
follows by exchanging the roles of $R$ and $S$.

(3) The functor $F$ is additive by {prf:ref}`lem-equivalences-of-module-categories`(1), and $\lambda_{r+r'}=\lambda_r+\lambda_{r'}$ and
$\lambda_{rr'}=\lambda_r\lambda_{r'}$ in $\mathrm{End}_R(R)$. So $rq=F(\lambda_r)(q)$ defines a structure of a left $R$-module on $Q$, and
it commutes with the action of $S$, because $F(\lambda_r)$ is a homomorphism of $S$-modules. Let $M$ be a right $R$-module. The map $M\times
Q\to F(M)$, $(x,q)\mapsto F(\lambda_x)(q)$, is additive in $x$ and in $q$, and it is balanced, because $\lambda_{xr}=\lambda_x\lambda_r$ and
so

$$
F(\lambda_{xr})(q)=F(\lambda_x)(F(\lambda_r)(q))=F(\lambda_x)(rq) .
$$

So $\tau_M$ is well defined, and it is a homomorphism of $S$-modules. It is natural, because $h\lambda_x=\lambda_{h(x)}$ for a homomorphism
$h\colon M\to M'$.

We show that $\tau_M$ is an isomorphism. For $M=R$ it is the isomorphism $R\otimes_RQ\to Q$, $r\otimes q\mapsto rq$. Both $-\otimes_RQ$ and
$F$ preserve direct sums ({prf:ref}`prop-tensor-product-over-an-associative-ring`(5) and
{prf:ref}`lem-equivalences-of-module-categories`(1)). By the naturality of $\tau$ for the inclusions of the summands, $\tau_M$ is an
isomorphism for every free module $M$. An arbitrary module $M$ has a presentation, which is an exact sequence $L_1\to L_0\to M\to0$ with
free modules $L_0$ and $L_1$ ({prf:ref}`prop-free-resolutions`). The rows of the commutative diagram

$$
\begin{array}{ccccccc}
L_1\otimes_RQ&\to&L_0\otimes_RQ&\to&M\otimes_RQ&\to&0\\
\downarrow&&\downarrow&&\downarrow&&\\
F(L_1)&\to&F(L_0)&\to&F(M)&\to&0
\end{array}
$$

are exact, because the tensor product is right exact and $F$ is exact, and the vertical maps are $\tau_{L_1}$, $\tau_{L_0}$, and $\tau_M$.
The first two are isomorphisms, so $\tau_M$ is one, as the induced homomorphism between the cokernels. The same argument applies to $G$ and
$P$.

Finally, let $\varepsilon\colon FG\to\mathrm{id}$ be a natural isomorphism. The composite

$$
P\otimes_RQ\xrightarrow{\tau_P}F(P)=F(G(S))\xrightarrow{\varepsilon_S}S
$$

is an isomorphism of right $S$-modules. It is also a homomorphism of left $S$-modules. Indeed, $s\in S$ acts on $P$ by the homomorphism
$G(\lambda_s)$ of right $R$-modules, and so on $P\otimes_RQ$ by $G(\lambda_s)\otimes\mathrm{id}_Q$. The naturality of $\tau$ and of
$\varepsilon$ gives
$\varepsilon_S\,\tau_P\,(G(\lambda_s)\otimes\mathrm{id}_Q)=\varepsilon_S\,F(G(\lambda_s))\,\tau_P=\lambda_s\,\varepsilon_S\,\tau_P$. The
isomorphism $Q\otimes_SP\cong R$ is obtained in the same way from the isomorphism for $G$ and a natural isomorphism $GF\to\mathrm{id}$.

(4) Let $c\in k$. Suppose first that $cp=pc$ and $cq=qc$ for all $p\in P$ and $q\in Q$ in (1). For a homomorphism $g\colon M\to M'$ of right
$R$-modules we have

$$
((cg)\otimes\mathrm{id})(x\otimes q)=g(x)c\otimes q=g(x)\otimes cq=g(x)\otimes qc=(g(x)\otimes q)c ,
$$

so $-\otimes_RQ$ is $k$-linear. The other functors in (1) are treated in the same way. The isomorphism $S\to\mathrm{End}_R(P)$ maps $c$ to
$x\mapsto cx=xc$, which is $c$ times the identity. The same holds for $R\to\mathrm{End}_S(Q)$. Now let $F$ in (3) be $k$-linear. The
endomorphism $\lambda_c$ of $R$ is $c$ times the identity, since $c$ acts on $R$ by a central element, and so $cq=F(\lambda_c)(q)=qc$. The
quasi-inverse $G$ is $k$-linear by {prf:ref}`prop-linear-functors`(3), and so $cp=pc$ for $p\in P$.
:::

If $e$ is a full idempotent of a ring $A$ and $B=eAe$, then the equivalences of {prf:ref}`thm-full-idempotents-and-morita-equivalence` are,
up to isomorphism, those of {prf:ref}`thm-equivalences-and-bimodules`(1) for $R=A$, $S=B$, $P=eA$, and $Q=Ae$. The isomorphisms of bimodules
are the multiplication maps $eA\otimes_AAe\to B$ and $Ae\otimes_BeA\to A$. They are the second map in
{prf:ref}`prop-functors-of-a-corner-ring`(1) for $M=Ae$ and the map $\mu_A$.

:::{prf:theorem} Morita's theorem
:label: thm-morita-theorem

For two rings $R$ and $S$ the following are equivalent.

1. The rings $R$ and $S$ are Morita equivalent. In other words, the categories of right $R$-modules and of right $S$-modules are equivalent.
1. The categories of left $R$-modules and of left $S$-modules are equivalent.
1. There is a progenerator $P$ in the category of right $R$-modules such that $S$ is isomorphic to the ring $\mathrm{End}_R(P)$.
1. There are $n\geq1$ and a full idempotent $f$ of $M_n(R)$ such that $S$ is isomorphic to the ring $fM_n(R)f$.
1. There are an $S$-$R$-bimodule $P$ and an $R$-$S$-bimodule $Q$ with isomorphisms of bimodules $P\otimes_RQ\cong S$ and $Q\otimes_SP\cong
   R$.

If $R$ and $S$ are algebras over a commutative ring $k$, then the statements remain equivalent if the equivalences in (1) and (2) are
required to be $k$-linear, the isomorphisms in (3) and (4) are required to be isomorphisms of $k$-algebras, and in (5) it is required that
$cp=pc$ and $cq=qc$ for all $c\in k$, $p\in P$, and $q\in Q$.
:::

:::{prf:proof}
By {prf:ref}`thm-equivalences-and-bimodules`(3) and (1), the statements (1) and (5) are equivalent. By (3) and (2) of the same theorem, (1)
implies (3). By {prf:ref}`prop-progenerators-and-idempotent-matrices`(4) and (1), (3) implies (4). If (4) holds, then $R$ is Morita
equivalent to $M_n(R)$ by {prf:ref}`ex-full-idempotents`(1), $M_n(R)$ is Morita equivalent to $fM_n(R)f$ by
{prf:ref}`thm-full-idempotents-and-morita-equivalence`(2), and $fM_n(R)f$ is isomorphic to $S$. So (1) holds.

Statement (2) is statement (1) for the rings $R^{\mathrm{op}}$ and $S^{\mathrm{op}}$, so it is equivalent to (5) for these rings. An
$S^{\mathrm{op}}$-$R^{\mathrm{op}}$-bimodule is the same as an $R$-$S$-bimodule, and $P\otimes_{R^{\mathrm{op}}}Q\cong Q\otimes_RP$ by
{prf:ref}`prop-tensor-product-over-an-associative-ring`(7), which is an isomorphism of bimodules. So (5) for $R^{\mathrm{op}}$ and
$S^{\mathrm{op}}$ is (5) for $R$ and $S$ with the roles of the two bimodules exchanged. Hence (2) and (5) are equivalent.

If $R$ and $S$ are $k$-algebras, then the same proof applies. In the steps between (1), (3), and (5) the additional conditions are provided
by {prf:ref}`thm-equivalences-and-bimodules`(4). The isomorphism of {prf:ref}`prop-progenerators-and-idempotent-matrices`(1) maps $cf$ to
$c$ times the identity for $c\in k$, so it is one of $k$-algebras. The equivalences in the step from (4) to (1) are $k$-linear by
{prf:ref}`thm-full-idempotents-and-morita-equivalence`(3), and so is their composite by {prf:ref}`prop-linear-functors`(2).
:::

:::{prf:corollary} A criterion for Morita invariance
:label: cor-criterion-for-morita-invariance

Let $\mathcal P$ be a property of rings such that a ring isomorphic to a ring with the property $\mathcal P$ has the property $\mathcal P$.
Then $\mathcal P$ is Morita invariant if and only if, for every ring $R$ with the property $\mathcal P$, the ring $M_n(R)$ has the property
$\mathcal P$ for all $n\geq1$, and the ring $eRe$ has the property $\mathcal P$ for all full idempotents $e$ of $R$.
:::

:::{prf:proof}
The rings $M_n(R)$ and $eRe$ are Morita equivalent to $R$ by {prf:ref}`ex-full-idempotents`(1) and
{prf:ref}`thm-full-idempotents-and-morita-equivalence`(2). Conversely, a ring that is Morita equivalent to $R$ is isomorphic to $fM_n(R)f$
for some $n\geq1$ and some full idempotent $f$ of $M_n(R)$ by {prf:ref}`thm-morita-theorem`.
:::

(sec-morita-invariants)=
## Morita invariants

:::{prf:proposition} The centre
:label: prop-centre-and-morita-equivalence

Let $R$ and $S$ be rings. For an element $r$ of the centre $Z(R)$ and a right $R$-module $M$ let $r_M\colon M\to M$ be the homomorphism
$x\mapsto xr$.

1. The map $r\mapsto(r_M)_M$ is an isomorphism of rings from $Z(R)$ to the centre of the category $\mathrm{Mod}(R)$, which is the ring of
   the natural transformations from the identity functor to itself ({prf:ref}`prop-linear-structures-and-the-centre`).
1. Let $F\colon\mathrm{Mod}(R)\to\mathrm{Mod}(S)$ be an equivalence. There is exactly one map $\zeta\colon Z(R)\to Z(S)$ with
   $F(r_M)=\zeta(r)_{F(M)}$ for all $r\in Z(R)$ and all right $R$-modules $M$, and $\zeta$ is an isomorphism of rings. If $R$ and $S$ are
   algebras over a commutative ring $k$, then $F$ is $k$-linear if and only if $\zeta$ is a homomorphism of $k$-algebras.
1. Two commutative rings are Morita equivalent if and only if they are isomorphic. Two commutative algebras over a commutative ring $k$ are
   Morita equivalent over $k$ if and only if they are isomorphic as $k$-algebras.
:::

:::{prf:proof}
(1) If $r$ is central, then $r_M$ is a homomorphism of modules, and $gr_M=r_{M'}g$ for every homomorphism $g\colon M\to M'$. Sums and
products are respected, since $r_M(r'_M(x))=xr'r=xrr'$. The map is injective because $r_R(1)=r$. Let $z=(z_M)$ be a natural transformation
from the identity functor to itself, and let $r=z_R(1)$. For $s\in R$ and the endomorphism $\lambda_s\colon y\mapsto sy$ of the right
$R$-module $R$ we have $rs=z_R(1)s=z_R(s)=z_R(\lambda_s(1))=\lambda_s(z_R(1))=sr$, so $r$ is central. For $x\in M$ and the homomorphism
$\lambda_x\colon R\to M$, $y\mapsto xy$, we have $z_M(x)=z_M(\lambda_x(1))=\lambda_x(z_R(1))=xr$. So $z_M=r_M$.

(2) Let $r\in Z(R)$. For a right $S$-module $N$ choose a right $R$-module $M$ and an isomorphism $h\colon F(M)\to N$, and put
$w_N=hF(r_M)h^{-1}$. Let $g\colon N\to N'$ be a homomorphism, and let $h'\colon F(M')\to N'$ be the isomorphism that was chosen for $N'$.
The functor $F$ is full, so there is $f\colon M\to M'$ with $F(f)=h'^{-1}gh$, and

$$
\begin{aligned}
gw_N&=h'F(f)F(r_M)h^{-1}=h'F(fr_M)h^{-1}\\
&=h'F(r_{M'}f)h^{-1}=h'F(r_{M'})F(f)h^{-1}=w_{N'}g .
\end{aligned}
$$

This computation does not use that $h$ and $h'$ are the chosen isomorphisms. For $g=\mathrm{id}_N$ it shows that $w_N$ does not depend on
the choice of $M$ and $h$. In particular $w_{F(M)}=F(r_M)$ for every $M$, and $w=(w_N)$ is a natural transformation from the identity
functor of $\mathrm{Mod}(S)$ to itself. By (1) there is exactly one $\zeta(r)\in Z(S)$ with $w_N=\zeta(r)_N$ for all $N$. This proves the
existence of $\zeta$. It is unique, because $F$ is essentially surjective: if $s\in Z(S)$ satisfies $F(r_M)=s_{F(M)}$ for all $M$, then
$s_N=hF(r_M)h^{-1}=w_N$ for all $N$ by the naturality of multiplication by $s$. Since $F$ is an additive functor
({prf:ref}`lem-equivalences-of-module-categories`(1)), $\zeta$ is a homomorphism of rings. If $\zeta(r)=0$, then $F(r_R)=0$, so $r_R=0$ and
$r=0$. Let $s\in Z(S)$. As $F$ is fully faithful, for every $M$ there is exactly one endomorphism $z_M$ of $M$ with $F(z_M)=s_{F(M)}$. For
$f\colon M\to M'$ we have $F(fz_M)=F(f)s_{F(M)}=s_{F(M')}F(f)=F(z_{M'}f)$, so $fz_M=z_{M'}f$. By (1) there is $r\in Z(R)$ with $z_M=r_M$ for
all $M$, and then $\zeta(r)=s$.

Let $R$ and $S$ be $k$-algebras. For $c\in k$ let $c1_R$ and $c1_S$ be the images of $c$ in $Z(R)$ and in $Z(S)$. The endomorphism $c$ times
the identity of $M$ is $(c1_R)_M$. By {prf:ref}`prop-linear-functors`(1) the functor $F$ is $k$-linear if and only if
$F((c1_R)_M)=(c1_S)_{F(M)}$ for all $c$ and $M$, and by the uniqueness in (2) and in (1) this means that $\zeta(c1_R)=c1_S$ for all $c$.

(3) The centre of a commutative ring is the ring itself. So if commutative rings or $k$-algebras are Morita equivalent, or Morita equivalent
over $k$, they are isomorphic by (2). The converse holds for all rings and all $k$-algebras by the text after
{prf:ref}`def-morita-equivalent-rings`.
:::

:::{prf:example} Morita equivalence over a commutative ring
:label: ex-morita-equivalence-over-a-commutative-ring

Morita equivalence over $k$ depends on the structures of $k$-algebras, and not only on the rings. Let $K$ be a field, and let $k=K[t]$. The
$k$-algebras $R=k/(t)$ and $S=k/(t-1)$ are isomorphic to $K$ as rings, so $R$ and $S$ are Morita equivalent. They are commutative, and they
are not isomorphic as $k$-algebras, because $t$ is mapped to $0$ in $R$ and to $1\neq0$ in $S$. So they are not Morita equivalent over $k$
by {prf:ref}`prop-centre-and-morita-equivalence`(3).
:::

:::{prf:proposition} Morita invariant properties
:label: prop-morita-invariant-properties

Let $R$ and $S$ be Morita equivalent rings.

1. There is a bijection $I\mapsto I'$ from the set of the ideals of $R$ to the set of the ideals of $S$ with the following properties for
   all ideals $I$ and $J$ of $R$: $I\subseteq J$ if and only if $I'\subseteq J'$; $(IJ)'=I'J'$; the rings $R/I$ and $S/I'$ are Morita
   equivalent; and $(\mathrm{rad}\,R)'=\mathrm{rad}\,S$.
1. The ring $R$ has one of the following properties if and only if $S$ has the same property: to be the zero ring; to be a simple ring,
   which means that there are exactly two ideals; to be prime; to be semiprime; to have the Jacobson radical $0$; to be semisimple; to be
   right noetherian; to be left noetherian; to be right artinian; to be left artinian.
1. There is an isomorphism $K_0(R)\cong K_0(S)$, and $R$ and $S$ have the same right global dimension and the same left global dimension.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-morita-theorem` there are $n\geq1$ and a full idempotent $f$ of $M_n(R)$ with $S\cong fM_n(R)f$. If the assertion holds
for two rings $R$ and $S$ and for $S$ and $S'$, then it holds for $R$ and $S'$, and for $S$ and $R$. So it is sufficient to prove it for
isomorphic rings, where it is evident, and for a ring $A$ and a corner ring $eAe$ with a full idempotent $e$, because $R$ is isomorphic to
such a corner ring of $M_n(R)$ by {prf:ref}`ex-full-idempotents`(1). For $A$ and $eAe$ it is {prf:ref}`prop-ideals-and-full-idempotents`.

(2) The bijection in (1) preserves inclusions in both directions, so it maps the ideals $0$ and $R$ to the ideals $0$ and $S$. A ring is
zero if and only if it has only one ideal. The properties to be simple, prime, and semiprime are formulated with inclusions and products of
ideals, and the property that the radical is $0$ is also invariant by (1).

A ring $R$ is semisimple if and only if it is zero or has the global dimension $0$ ({prf:ref}`prop-global-dimension-zero`). This is
invariant by {prf:ref}`prop-global-dimension-and-equivalences`.

For the property to be right noetherian or right artinian we use {prf:ref}`cor-criterion-for-morita-invariance`. Let $A$ be a ring, let $e$
be an idempotent of $A$, and let $B=eAe$. For a right ideal $J$ of $B$ the set $JA$ is a right ideal of $A$, and $(JA)e=JeAe=JB=J$, as
$J=Je$. So $J\mapsto JA$ maps strictly ascending or descending chains of right ideals of $B$ to such chains of $A$, and if $A$ is right
noetherian or right artinian, then so is $B$. Let $R$ be right noetherian or right artinian. The ring $M_n(R)$ is a finitely generated right
$R$-module, and its right ideals are submodules. By {prf:ref}`prop-chain-conditions`(4) for the ring $R^{\mathrm{op}}$ this module is
noetherian or artinian, so the ring $M_n(R)$ is right noetherian or right artinian. The properties on the left are those on the right for
the opposite rings, and $R^{\mathrm{op}}$ and $S^{\mathrm{op}}$ are Morita equivalent by {prf:ref}`thm-morita-theorem`.

(3) This is {prf:ref}`thm-morita-invariance-of-k0`(1) and {prf:ref}`prop-global-dimension-and-equivalences`. The left global dimensions of
$R$ and $S$ are the right global dimensions of the Morita equivalent rings $R^{\mathrm{op}}$ and $S^{\mathrm{op}}$.
:::

Some well-known properties are not Morita invariant. Let $K$ be a field. The ring $M_2(K)$ is Morita equivalent to $K$, but it is not
commutative, it is not a division ring, and it has zero divisors, since $E_{12}^2=0$. The ring of upper triangular $2\times2$ matrices over
$K$ has the ideal $KE_{12}$, so it is not a simple ring. By {prf:ref}`prop-morita-invariant-properties`(2) it is not Morita equivalent to
its corner ring at $E_{11}$, which is isomorphic to $K$ and simple.

:::{prf:example} Morita classes of semisimple rings
:label: ex-morita-classes-of-semisimple-rings

1. Every semisimple ring is Morita equivalent to a finite product of division rings. Indeed, by the Wedderburn–Artin theorem
   ({prf:ref}`thm-wedderburn-artin`) it is isomorphic to a product $A=M_{n_1}(D_1)\times\dots\times M_{n_r}(D_r)$ with division rings $D_i$
   and $n_i\geq1$. The idempotent $e$ with the component $E_{11}$ in every factor is full, because this is true in every factor, and
   $eAe\cong D_1\times\dots\times D_r$. So {prf:ref}`thm-full-idempotents-and-morita-equivalence`(2) applies.
1. Let $D=D_1\times\dots\times D_r$ and $D'=D'_1\times\dots\times D'_s$ be products of division rings. If they are Morita equivalent, then
   $r=s$ and $D_i\cong D'_{\pi(i)}$ for a permutation $\pi$ and all $i$. In particular, two division rings are Morita equivalent if and only
   if they are isomorphic. To see this, let $P$ be a progenerator over $D$ with $D'\cong\mathrm{End}_D(P)$ ({prf:ref}`thm-morita-theorem`).
   Let $u_i\in D$ be the unit element of the factor $D_i$. Then $P=\bigoplus_iPu_i$, and $Pu_i$ is a right vector space over $D_i$ of a
   finite dimension $m_i$. An endomorphism of $P$ maps every $Pu_i$ to itself, so $\mathrm{End}_D(P)\cong\prod_iM_{m_i}(D_i)$. If $Pu_i=0$,
   then $g(x)u_i=g(xu_i)=0$ for all $g\in\mathrm{Hom}_D(P,D)$ and $x\in P$, so $u_i\in\mathrm{tr}(P)u_i=0$, which is false. So $m_i\geq1$.
   The ring $D'$ has no nonzero element with the square $0$, and $M_m(D_i)$ contains the element $E_{12}$ if $m\geq2$. So $m_i=1$ for all
   $i$, and $D'\cong D$. Now the uniqueness in {prf:ref}`thm-wedderburn-artin` gives the assertion.

By (1) and (2) the semisimple rings are classified up to Morita equivalence by the division rings $D_1,\dots,D_r$ in the Wedderburn–Artin
theorem, up to isomorphism and order. The sizes $n_1,\dots,n_r$ of the matrices play no role.
:::

% history

Lam describes the structure theorem for semisimple rings, which Artin proved in 1927, as the precursor of the theory. In the language of
Morita equivalence it says that a semisimple ring is Morita equivalent to a finite product of division rings, which is unique up to
isomorphism and the order of the factors (Chapter 7, p. 460, and Section 18E, p. 493 of {cite}`Lam1999`). For central simple algebras there
was the classical notion of similarity, and Osima introduced a notion of similarity for finite-dimensional algebras (Introduction, p. 86 of
{cite}`Morita1958`).

Morita's paper of 1958 is mainly a theory of dualities between categories of modules {cite:p}`Morita1958`. Its third section treats
equivalences of categories, which are called isomorphisms there. It shows that every equivalence between the categories of left modules over
two rings $A$ and $B$ is isomorphic to a functor $\mathrm{Hom}_A(V,-)$ with an $A$-$B$-bimodule $V$ (Theorem 3.1 of {cite}`Morita1958`),
that $V$ is finitely generated and projective on both sides, and that $A$ and $B$ are the endomorphism rings of $V$ (Theorem 3.2 of
{cite}`Morita1958`). Conversely, every bimodule with these properties gives an equivalence, with the tensor product with $V$ as a
quasi-inverse (Theorem 3.4 of {cite}`Morita1958`). The proof of a lemma in this section uses the rings $\beta M_n(B)\beta$ for idempotent
matrices $\beta$ and the condition that finitely many homomorphisms $V\to A$ have values with the sum $1$ (Lemma 3.3 of {cite}`Morita1958`).
The paper also calls two finite-dimensional algebras over a field similar if their categories of finitely generated modules are equivalent,
by functors that satisfy a condition on the ground field. It shows that this is the case if and only if their basic algebras are isomorphic,
and that this notion agrees with that of Osima (Introduction, p. 86 of {cite}`Morita1958`).

Lam's account of the theory largely follows the lecture notes of Bass of 1962, which he calls influential, and he attributes the term Morita
context to Bass (Chapter 7, p. 460 of {cite}`Lam1999`). In his book the main theorems are called Morita I, II, and III. The first one says
that a progenerator $P$ over $R$ with the endomorphism ring $S$ gives equivalences between the categories of modules, the second one that
all equivalences arise in this way, and the third one that the isomorphism classes of equivalences correspond to the isomorphism classes of
such bimodules (Theorems 18.24, 18.26, and 18.28, pp. 488–490 of {cite}`Lam1999`). In the older literature generators are also called
completely faithful modules (Section 18B, p. 483 of {cite}`Lam1999`). Weibel's book deduces the Morita invariance of $K_0$ from this theory
(Chapter II, Corollary 2.7.1 of {cite}`Weibel2013`). The notion of Morita equivalence for $C^*$-algebras,
which goes back to Rieffel, is on [](#sec-homogeneous-algebras).

The correspondence between the ideals of a ring and of a corner ring, and the formula for the radical of a corner ring, are in Lam's first
book, which also defines the full idempotents (Theorems 21.10 and 21.11, pp. 311–312 of {cite}`Lam2001`). His second book describes the
equivalence that belongs to a full idempotent as perhaps the most explicit illustration of Morita I (Example 18.30, pp. 490–491 of
{cite}`Lam1999`). The statements on this page follow these two books. The proof of the main theorem on full idempotents given here is direct
and does not use progenerators.

{prf:ref}`lem-triangular-families-of-idempotents` is the general form of an argument in a preprint of Lupini, which has not been refereed.
It is used there for the algebra $A$ over a field whose left modules are the incomplete Mackey functors of a finite group: the unit element
of $A$ is the sum of idempotents that belong to the subgroups, each of them is replaced by a smaller idempotent, and an induction over the
order of the subgroup shows that the sum of the smaller idempotents is full (Theorem 3.1 of {cite}`LupiniMackeyFunctors2026`). The corner
ring is the algebra of a finite category.

% formalisation-note

Mathlib contains the definition of Morita equivalent algebras over a commutative ring, for left modules, in
`Mathlib/RingTheory/Morita/Basic.lean`, and the Morita equivalence of a ring and its matrix rings in
`Mathlib/RingTheory/Morita/Matrix.lean`. The other links lead to Tau Ceti, to files in the directory `TauCeti`. The theorem on full
idempotents is in `RingTheory/Morita/Corner/Basic.lean`, for left modules and with the quasi-inverse $N\mapsto\mathrm{Hom}_{eAe}(eA,N)$
instead of the tensor product. The description of the rings that are Morita equivalent to a given ring by progenerators is in
`RingTheory/Morita/Progenerator.lean`, and generators and trace ideals are in `Algebra/Module/Generator.lean`. Corner rings, their
quotients, and their radicals are in `RingTheory/Idempotents`. The equivalences that belong to bimodules are in
`CategoryTheory/Preadditive/ModCat/Morita.lean`, for preadditive categories instead of rings. The invariance of the global dimension is in
`RingTheory/Morita/GlobalDimension.lean`, that of $K_0$ in `Algebra/Category/ModuleCat/CartanMap/Morita.lean`, and the full idempotents of
semisimple rings are in `RingTheory/Semisimple/FullIdempotent.lean`. No declarations were found for the converse in
{prf:ref}`thm-full-idempotents-and-morita-equivalence`(4), for the triangular families of idempotents, for the bijection between the ideals
of Morita equivalent rings, and for the invariance of the centre.
