(sec-flat-modules-over-associative-rings)=
# Flat modules over associative rings

A module over an associative ring is flat if tensoring with it turns every injective homomorphism into an injective one. For example, the
rational numbers are a flat module over the ring $\mathbb Z$ of the integers. The module $\mathbb Z/2$ is not flat, because the
multiplication by $2$ is injective on $\mathbb Z$ and becomes the zero map of $\mathbb Z/2$. Over a noncommutative ring a right module is
tested with the injective homomorphisms of left modules. The column vectors of length $2$ over a field, for instance, form a left module
over the ring of the $2\times2$ matrices, and this module is flat, as are all modules over this ring.

This page contains, as its main results, the equational criterion, by which a module is flat if and only if every linear relation between
its elements comes from relations in the ring ({prf:ref}`thm-equational-criterion-over-associative-rings`); Villamayor's criterion for the
quotients of free modules ({prf:ref}`thm-villamayor-criterion`); and the theorem that a finitely generated flat module over a subring $R$ of
a ring $S$ is projective if and only if its extension of scalars to $S$ is projective
({prf:ref}`thm-finitely-generated-flat-modules-and-extension-of-scalars`).

It also contains the tensor product over an associative ring ({prf:ref}`def-tensor-product-over-an-associative-ring` and
{prf:ref}`prop-tensor-product-over-an-associative-ring`); the definition of flat modules and their description by the groups $\mathrm{Tor}$
({prf:ref}`def-flat-module-over-an-associative-ring` and {prf:ref}`prop-flatness-and-tor`); direct sums, projective modules, and exact
sequences ({prf:ref}`prop-sums-and-summands-of-flat-modules` and {prf:ref}`prop-flat-modules-in-exact-sequences`); directed unions
({prf:ref}`cor-flatness-and-directed-unions`); homomorphisms of rings, and the localisation at central elements
({prf:ref}`prop-flatness-under-change-of-rings` and {prf:ref}`prop-flatness-and-localisation`); finitely presented flat modules, which are
projective ({prf:ref}`cor-finitely-presented-flat-modules`); the flat dimension ({prf:ref}`def-flat-dimension`,
{prf:ref}`prop-flat-dimension-and-tor`, and {prf:ref}`prop-properties-of-flat-dimension`); and rings all of whose finitely generated flat
modules are projective, with examples of finitely generated flat modules that are not
({prf:ref}`cor-subrings-and-finitely-generated-flat-modules` and {prf:ref}`ex-hypotheses-on-finitely-generated-flat-modules`).

**Conventions.** Rings are associative with an identity element $1$ and need not be commutative, homomorphisms of rings preserve $1$,
subrings contain $1$, and the zero ring is allowed. Modules are unital. On this page a *module* is a right module unless it is called a left
module, and all homomorphisms are written on the left of their arguments. Throughout, $R$ is a ring, and $R^{\mathrm{op}}$ is the opposite
ring, whose right modules are the left $R$-modules. An $m\times n$ matrix has $m$ rows and $n$ columns, and matrices without rows or without
columns are allowed. For a right $R$-module $M$ let $M^{1\times n}$ be the group of the rows $x=(x_1,\dots,x_n)$ with entries in $M$. If
$A=(a_{ij})$ is an $n\times m$ matrix over $R$, then $xA\in M^{1\times m}$ is the row with the entries $\sum_ix_ia_{ij}$. Every statement
about right modules on this page gives a statement about left modules, if it is applied to $R^{\mathrm{op}}$.

(sec-tensor-product-over-an-associative-ring)=
## The tensor product over an associative ring

:::{prf:definition} Tensor product over an associative ring
:label: def-tensor-product-over-an-associative-ring

Let $M$ be a right $R$-module, let $N$ be a left $R$-module, and let $A$ be an abelian group.

1. A map $\beta\colon M\times N\to A$ is *balanced* over $R$ if it is additive in each variable and

   $$
     \beta(xa,y)=\beta(x,ay)\qquad\text{for all }x\in M,\ a\in R,\ y\in N.
   $$
1. The *tensor product* $M\otimes_RN$ is the quotient of the free abelian group with the basis $M\times N$ by the subgroup that is generated
   by the elements

   $$
     \begin{gathered}
     (x+x',y)-(x,y)-(x',y),\qquad(x,y+y')-(x,y)-(x,y'),\\
     (xa,y)-(x,ay)
     \end{gathered}
   $$

   with $x,x'\in M$, $y,y'\in N$, and $a\in R$. The class of $(x,y)$ is denoted by $x\otimes y$.
1. Let $S$ be a ring. An *$S$-$R$-bimodule* is an abelian group $P$ that is a left $S$-module and a right $R$-module such that $(sp)a=s(pa)$
   for all $s\in S$, $p\in P$, and $a\in R$.
:::

This is the tensor product that is used for complexes and for the groups $\mathrm{Tor}$ over a general ring
({prf:ref}`def-tensor-product-of-complexes` and {prf:ref}`def-tor-ext`). The next proposition collects its properties. Part (7) says that it
is the usual tensor product if $R$ is commutative.

:::{prf:proposition} Properties of the tensor product
:label: prop-tensor-product-over-an-associative-ring

Let $R$ and $S$ be rings, let $M$ be a right $R$-module, and let $N$ be a left $R$-module.

1. The map $M\times N\to M\otimes_RN$, $(x,y)\mapsto x\otimes y$, is balanced. For every balanced map $\beta\colon M\times N\to A$ there is
   exactly one homomorphism $h\colon M\otimes_RN\to A$ of abelian groups with $h(x\otimes y)=\beta(x,y)$ for all $x$ and $y$. Every element
   of $M\otimes_RN$ is a finite sum $\sum_ix_i\otimes y_i$.
1. For homomorphisms $f\colon M\to M'$ of right $R$-modules and $g\colon N\to N'$ of left $R$-modules there is exactly one homomorphism
   $f\otimes g\colon M\otimes_RN\to M'\otimes_RN'$ of abelian groups with $(f\otimes g)(x\otimes y)=f(x)\otimes g(y)$. This construction is
   compatible with composition and with identity maps, and it is additive in $f$ and in $g$.
1. If $M$ is an $S$-$R$-bimodule, then $M\otimes_RN$ is a left $S$-module with $s(x\otimes y)=sx\otimes y$. If $N$ is an $R$-$S$-bimodule,
   then $M\otimes_RN$ is a right $S$-module with $(x\otimes y)s=x\otimes ys$. In the first case $f\otimes g$ is a homomorphism of
   $S$-modules if $f$ is a homomorphism of bimodules, and in the second case if $g$ is one. The maps

   $$
     M\otimes_RR\to M,\ x\otimes a\mapsto xa,\qquad\text{and}\qquad R\otimes_RN\to N,\ a\otimes y\mapsto ay,
   $$

   are isomorphisms of right and of left $R$-modules. The first one is a homomorphism of left $S$-modules if $M$ is an $S$-$R$-bimodule, and
   the second one is a homomorphism of right $S$-modules if $N$ is an $R$-$S$-bimodule.
1. Let $P$ be an $R$-$S$-bimodule and let $V$ be a left $S$-module. There is exactly one homomorphism

   $$
     (M\otimes_RP)\otimes_SV\to M\otimes_R(P\otimes_SV)\qquad\text{with}\qquad(x\otimes p)\otimes v\mapsto x\otimes(p\otimes v),
   $$

   and it is an isomorphism. It is natural in $M$, $P$, and $V$.
1. The homomorphisms that the inclusions of the summands induce are isomorphisms

   $$
     \begin{gathered}
     \bigoplus_i(M_i\otimes_RN)\cong\Bigl(\bigoplus_iM_i\Bigr)\otimes_RN,\\
     \bigoplus_j(M\otimes_RN_j)\cong M\otimes_R\Bigl(\bigoplus_jN_j\Bigr).
     \end{gathered}
   $$

   If $N$ is free with the basis $(e_j)_{j\in J}$, then every element of $M\otimes_RN$ has the form $\sum_jx_j\otimes e_j$ with exactly one
   family $(x_j)_{j\in J}$ in $M$ that is zero for all but finitely many $j$.
1. If $M'\to M\to M''\to0$ is an exact sequence of right $R$-modules, then $M'\otimes_RN\to M\otimes_RN\to M''\otimes_RN\to0$ is exact. If
   $N'\to N\to N''\to0$ is an exact sequence of left $R$-modules, then $M\otimes_RN'\to M\otimes_RN\to M\otimes_RN''\to0$ is exact.
1. There is an isomorphism $M\otimes_RN\cong N\otimes_{R^{\mathrm{op}}}M$ with $x\otimes y\mapsto y\otimes x$. If $R$ is commutative and $M$
   is regarded as a left module by $ax=xa$, then $M\otimes_RN$ is an $R$-module by (3), and there is an isomorphism from it to the tensor
   product of $R$-modules of {prf:ref}`def-tensor-product-of-modules` with $x\otimes y\mapsto x\otimes y$.
:::

:::{prf:proof}
(1) The generators of the subgroup in {prf:ref}`def-tensor-product-over-an-associative-ring`(2) express that $(x,y)\mapsto x\otimes y$ is
balanced. A balanced map $\beta$ extends to a homomorphism of the free abelian group with the basis $M\times N$, and this homomorphism
vanishes on the subgroup. So $h$ exists. It is unique, since the elements $x\otimes y$ generate $M\otimes_RN$. Moreover $-(x\otimes
y)=(-x)\otimes y$. So every element is a finite sum of elements $x\otimes y$.

(2) The map $(x,y)\mapsto f(x)\otimes g(y)$ is balanced, because $f(xa)\otimes g(y)=f(x)a\otimes g(y)=f(x)\otimes ag(y)=f(x)\otimes g(ay)$.
So $f\otimes g$ exists and is unique by (1). The other assertions can be checked on the elements $x\otimes y$.

(3) Let $M$ be an $S$-$R$-bimodule. For $s\in S$ the map $\lambda_s\colon M\to M$, $x\mapsto sx$, is a homomorphism of right $R$-modules. By
(2) the map $s\mapsto\lambda_s\otimes\mathrm{id}_N$ is a homomorphism of rings from $S$ to the ring of the endomorphisms of the group
$M\otimes_RN$. This is the asserted structure of a left module. If $f$ is a homomorphism of bimodules, then $f\otimes g$ commutes with these
endomorphisms by (2). The proof for a bimodule $N$ is the same. The map $M\times R\to M$, $(x,a)\mapsto xa$, is balanced and defines a
homomorphism $M\otimes_RR\to M$. Its inverse is $x\mapsto x\otimes1$, because $x\otimes a=xa\otimes1$. It is a homomorphism of right
$R$-modules, since $(x\otimes a)b=x\otimes ab$ is mapped to $xab$, and of left $S$-modules if $M$ is an $S$-$R$-bimodule, since $s(x\otimes
a)=sx\otimes a$ is mapped to $sxa$. The proof for $R\otimes_RN$ is the same.

(4) The uniqueness is clear, because the elements $(x\otimes p)\otimes v$ generate the group on the left. Fix $v\in V$. The map
$(x,p)\mapsto x\otimes(p\otimes v)$ is balanced over $R$, since $xa\otimes(p\otimes v)=x\otimes a(p\otimes v)=x\otimes(ap\otimes v)$. So it
defines a homomorphism $h_v\colon M\otimes_RP\to M\otimes_R(P\otimes_SV)$. The map $(z,v)\mapsto h_v(z)$ is additive in $z$ and in $v$, and
$h_v(zs)=h_{sv}(z)$ holds for $z=x\otimes p$, since $x\otimes(ps\otimes v)=x\otimes(p\otimes sv)$, and so for all $z$. Hence $(z,v)\mapsto
h_v(z)$ is balanced over $S$ and defines the asserted homomorphism. In the same way one obtains a homomorphism in the other direction with
$x\otimes(p\otimes v)\mapsto(x\otimes p)\otimes v$. The two homomorphisms are inverse to each other, and they are natural, since this can be
checked on generators.

(5) Let $M=\bigoplus_iM_i$. The map $((x_i)_i,y)\mapsto(x_i\otimes y)_i$ is balanced and defines a homomorphism
$M\otimes_RN\to\bigoplus_i(M_i\otimes_RN)$. It is inverse to the homomorphism that the inclusions induce, as one checks on the generators.
The proof for the second variable is the same. If $N$ is free with the basis $(e_j)$, then $N=\bigoplus_jRe_j$ with $Re_j\cong R$. By (3)
the map $M\to M\otimes_RRe_j$, $x\mapsto x\otimes e_j$, is an isomorphism. This gives the last assertion.

(6) Let $f\colon M'\to M$ and $g\colon M\to M''$ be the homomorphisms of the first sequence, and let $I$ be the image of
$f\otimes\mathrm{id}_N$. The homomorphism $g\otimes\mathrm{id}_N$ is surjective, since $g$ is surjective, and it vanishes on $I$, since
$gf=0$. Let $\overline g\colon(M\otimes_RN)/I\to M''\otimes_RN$ be the induced homomorphism. For $x''\in M''$ and $y\in N$ choose $x\in M$
with $g(x)=x''$. The class of $x\otimes y$ modulo $I$ does not depend on the choice of $x$, because another choice differs from $x$ by an
element $f(x')$, and $f(x')\otimes y\in I$. The resulting map $M''\times N\to(M\otimes_RN)/I$ is balanced, since sums of preimages are
preimages of sums, and $xa$ is a preimage of $x''a$. So it defines a homomorphism $h$ with $h(\overline g(z))=z$ for all $z$. Hence
$\overline g$ is injective, and the kernel of $g\otimes\mathrm{id}_N$ is $I$. The proof for the second variable is the same.

(7) The left $R$-module $N$ is a right $R^{\mathrm{op}}$-module and $M$ is a left $R^{\mathrm{op}}$-module. The maps $(x,y)\mapsto y\otimes
x$ and $(y,x)\mapsto x\otimes y$ are balanced, over $R$ and over $R^{\mathrm{op}}$ respectively, and define homomorphisms that are inverse
to each other. Now let $R$ be commutative. Then $M$ is an $R$-$R$-bimodule, and $M\otimes_RN$ is an $R$-module by (3) with $a(x\otimes
y)=ax\otimes y=x\otimes ay$. So the map $(x,y)\mapsto x\otimes y$ is bilinear. A bilinear map $\beta\colon M\times N\to P$ to an $R$-module
is balanced, and the homomorphism $h$ of (1) is linear, because $h(a(x\otimes y))=\beta(ax,y)=a\beta(x,y)$. So $M\otimes_RN$ has the
universal property that characterises the tensor product of $R$-modules by {prf:ref}`thm-tensor-product-universal-property`.
:::

(sec-flat-modules-and-tor)=
## Flat modules and the groups Tor

:::{prf:definition} Flat module over an associative ring
:label: def-flat-module-over-an-associative-ring

A right $R$-module $M$ is *flat* if for every injective homomorphism $f\colon N'\to N$ of left $R$-modules the homomorphism
$\mathrm{id}_M\otimes f\colon M\otimes_RN'\to M\otimes_RN$ is injective. A left $R$-module $N$ is *flat* if for every injective homomorphism
$f\colon M'\to M$ of right $R$-modules the homomorphism $f\otimes\mathrm{id}_N\colon M'\otimes_RN\to M\otimes_RN$ is injective.

Let $\varphi\colon R\to S$ be a homomorphism of rings. Every right $S$-module is a right $R$-module by $xa=x\varphi(a)$, and every left
$S$-module is a left $R$-module by $ay=\varphi(a)y$. An $S$-module is *flat over $R$* if it is flat as an $R$-module. In particular, this
defines when $S$ is flat over $R$ as a right module and when it is flat over $R$ as a left module.
:::

A left $R$-module is flat if and only if it is flat as a right $R^{\mathrm{op}}$-module, by
{prf:ref}`prop-tensor-product-over-an-associative-ring`(7). For a commutative ring the definition agrees with {prf:ref}`def-flat-module`.
The following proposition shows that it also agrees with the definition of flat modules by the exactness of the tensor product that is part
of {prf:ref}`def-tensor-product-of-complexes`.

:::{prf:proposition} Flatness and Tor
:label: prop-flatness-and-tor

For a right $R$-module $M$ the following are equivalent.

1. $M$ is flat.
1. For every exact sequence $N'\to N\to N''$ of left $R$-modules the sequence $M\otimes_RN'\to M\otimes_RN\to M\otimes_RN''$ is exact.
1. $\mathrm{Tor}_n^R(M,N)=0$ for all left $R$-modules $N$ and all $n\ge1$.
1. $\mathrm{Tor}_1^R(M,N)=0$ for all left $R$-modules $N$.

Similarly, a left $R$-module $N$ is flat if and only if $\mathrm{Tor}_1^R(M,N)=0$ for all right $R$-modules $M$. In that case $-\otimes_RN$
preserves exact sequences, and $\mathrm{Tor}_n^R(M,N)=0$ for all $M$ and all $n\ge1$.
:::

:::{prf:proof}
(1)$\Rightarrow$(2) Let $f\colon N'\to N$ and $g\colon N\to N''$ be the homomorphisms of the sequence. The sequence $N'\to N\to N/f(N')\to0$
is exact. By {prf:ref}`prop-tensor-product-over-an-associative-ring`(6) the image of $\mathrm{id}_M\otimes f$ is the kernel of
$M\otimes_RN\to M\otimes_R(N/f(N'))$. Since $f(N')$ is the kernel of $g$, the homomorphism $g$ induces an injective homomorphism $\overline
g\colon N/f(N')\to N''$, and $\mathrm{id}_M\otimes\overline g$ is injective by (1). So the kernel of $\mathrm{id}_M\otimes g$ is also the
kernel of $M\otimes_RN\to M\otimes_R(N/f(N'))$.

(2)$\Rightarrow$(3) Condition (2) says that the functor $M\otimes_R-$ is exact, that is, that $M$ is flat in the sense of
{prf:ref}`def-tensor-product-of-complexes`. So (3) is {prf:ref}`thm-balance-of-tor`(2).

(3)$\Rightarrow$(4) is clear.

(4)$\Rightarrow$(1) Let $f\colon N'\to N$ be injective with the cokernel $N''$. By {prf:ref}`prop-tor-ext`(1) and (3) there is an exact
sequence $\mathrm{Tor}_1^R(M,N'')\to M\otimes_RN'\to M\otimes_RN$ in which the second homomorphism is $\mathrm{id}_M\otimes f$. Since the
first group is zero, this homomorphism is injective.

For left modules the proof is the same. The long exact sequence in the first variable is {prf:ref}`thm-balance-of-tor`(4).
:::

:::{prf:proposition} Direct sums, projective modules, and semisimple rings
:label: prop-sums-and-summands-of-flat-modules

1. Let $(M_i)_{i\in I}$ be a family of right $R$-modules. The module $\bigoplus_{i\in I}M_i$ is flat if and only if $M_i$ is flat for every
   $i\in I$. In particular, direct summands of flat modules are flat.
1. Projective modules are flat.
1. If $R$ is semisimple, then all right $R$-modules and all left $R$-modules are flat.
:::

:::{prf:proof}
(1) Let $M=\bigoplus_iM_i$, and let $f\colon N'\to N$ be a homomorphism of left $R$-modules. The isomorphisms of
{prf:ref}`prop-tensor-product-over-an-associative-ring`(5) identify $\mathrm{id}_M\otimes f$ with the direct sum of the homomorphisms
$\mathrm{id}_{M_i}\otimes f$. So $\mathrm{id}_M\otimes f$ is injective if and only if all $\mathrm{id}_{M_i}\otimes f$ are injective.

(2) By {prf:ref}`prop-tensor-product-over-an-associative-ring`(3) the homomorphism $\mathrm{id}_R\otimes f$ is identified with $f$. So the
right $R$-module $R$ is flat, and by (1) free modules and their direct summands are flat. These summands are all the projective modules by
{prf:ref}`prop-projective-modules-are-direct-summands`(2).

(3) By {prf:ref}`thm-semisimple-ring` every left module over a semisimple ring is projective. If $R$ is semisimple, then $R^{\mathrm{op}}$
is semisimple by {prf:ref}`cor-left-right-semisimple`, so every right $R$-module is projective as well. Hence the assertion follows from
(2).
:::

The rings over which all modules are flat are the von Neumann regular rings (compare {prf:ref}`thm-regular-characterisations`).

:::{prf:proposition} Flat modules in exact sequences
:label: prop-flat-modules-in-exact-sequences

Let $0\to L\to F\to M\to0$ be an exact sequence of right $R$-modules, and let $M$ be flat.

1. For every left $R$-module $N$ the sequence $0\to L\otimes_RN\to F\otimes_RN\to M\otimes_RN\to0$ is exact.
1. The module $F$ is flat if and only if $L$ is flat.
:::

:::{prf:proof}
Let $N$ be a left $R$-module. By {prf:ref}`thm-balance-of-tor`(4) and {prf:ref}`prop-tor-ext`(1) there is a long exact sequence

$$
\begin{aligned}
\mathrm{Tor}_2^R(M,N)&\to\mathrm{Tor}_1^R(L,N)\to\mathrm{Tor}_1^R(F,N)\to\mathrm{Tor}_1^R(M,N)\\
&\to L\otimes_RN\to F\otimes_RN\to M\otimes_RN\to0.
\end{aligned}
$$

By {prf:ref}`prop-flatness-and-tor` the groups $\mathrm{Tor}_1^R(M,N)$ and $\mathrm{Tor}_2^R(M,N)$ are zero. This gives (1) and an
isomorphism $\mathrm{Tor}_1^R(L,N)\cong\mathrm{Tor}_1^R(F,N)$. So (2) follows from {prf:ref}`prop-flatness-and-tor`.
:::

If $F$ and $L$ are flat, then $M$ need not be flat. The sequence $0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb Z/2\to0$ is an example.

(sec-equational-criterion-over-associative-rings)=
## The equational criterion

:::{prf:theorem} Equational criterion for flatness
:label: thm-equational-criterion-over-associative-rings

For a right $R$-module $M$ the following are equivalent.

1. $M$ is flat.
1. For every finitely generated left ideal $J$ of $R$ the homomorphism $M\otimes_RJ\to M$, $x\otimes a\mapsto xa$, is injective.
1. $\mathrm{Tor}_1^R(M,R/J)=0$ for every finitely generated left ideal $J$ of $R$.
1. If $x_1,\dots,x_n\in M$ and $a_1,\dots,a_n\in R$ satisfy $\sum_ix_ia_i=0$, then there are an integer $k\ge0$ and elements
   $y_1,\dots,y_k\in M$ and $b_{ji}\in R$ with

   $$
     x_i=\sum_{j=1}^ky_jb_{ji}\ \text{ for all }i\qquad\text{and}\qquad\sum_{i=1}^nb_{ji}a_i=0\ \text{ for all }j.
   $$
1. If a row $x\in M^{1\times n}$ and an $n\times m$ matrix $A$ over $R$ satisfy $xA=0$, then there are an integer $k\ge0$, a row $y\in
   M^{1\times k}$, and a $k\times n$ matrix $B$ over $R$ with $x=yB$ and $BA=0$.

The left modules are described by the same conditions with the sides exchanged. So a left $R$-module $N$ is flat if and only if, whenever
$\sum_ia_iy_i=0$ with $a_i\in R$ and $y_i\in N$, there are finitely many elements $z_j\in N$ and $b_{ij}\in R$ with $y_i=\sum_jb_{ij}z_j$
for all $i$ and $\sum_ia_ib_{ij}=0$ for all $j$.
:::

:::{prf:proof}
(1)$\Rightarrow$(2) The homomorphism in (2) is the composite of the homomorphism $M\otimes_RJ\to M\otimes_RR$, which is injective by (1),
and the isomorphism $M\otimes_RR\cong M$ of {prf:ref}`prop-tensor-product-over-an-associative-ring`(3).

(2)$\Leftrightarrow$(3) The left module $R$ is projective, so it is flat, and $\mathrm{Tor}_1^R(M,R)=0$ by {prf:ref}`prop-flatness-and-tor`.
The long exact sequence of {prf:ref}`prop-tor-ext`(3) for $0\to J\to R\to R/J\to0$ gives an exact sequence $0\to\mathrm{Tor}_1^R(M,R/J)\to
M\otimes_RJ\to M\otimes_RR$. So $\mathrm{Tor}_1^R(M,R/J)$ is isomorphic to the kernel of the homomorphism in (2).

(2)$\Rightarrow$(4) Let $J=\sum_iRa_i$, let $F$ be the free left $R$-module with the basis $e_1,\dots,e_n$, let $\pi\colon F\to J$ be the
homomorphism with $\pi(e_i)=a_i$, and let $K$ be its kernel. The element $\sum_ix_i\otimes a_i$ of $M\otimes_RJ$ is mapped to
$\sum_ix_ia_i=0$, so it is zero by (2). It is the image of the element $\sum_ix_i\otimes e_i$ of $M\otimes_RF$. By
{prf:ref}`prop-tensor-product-over-an-associative-ring`(6), applied to $K\to F\to J\to0$, the element $\sum_ix_i\otimes e_i$ is the image of
an element $\sum_{j=1}^ky_j\otimes c_j$ of $M\otimes_RK$. Let $c_j=\sum_ib_{ji}e_i$. Then $\sum_ib_{ji}a_i=\pi(c_j)=0$, and in $M\otimes_RF$

$$
\sum_ix_i\otimes e_i=\sum_jy_j\otimes\sum_ib_{ji}e_i=\sum_i\Bigl(\sum_jy_jb_{ji}\Bigr)\otimes e_i.
$$

The coefficients of the $e_i$ are unique by {prf:ref}`prop-tensor-product-over-an-associative-ring`(5). So $x_i=\sum_jy_jb_{ji}$ for all
$i$.

(4)$\Rightarrow$(5) We use induction on the number $m$ of columns of $A$. For $m=0$ let $k=n$, let $y=x$, and let $B$ be the identity
matrix. For $m\ge1$ let $A'$ consist of the first $m-1$ columns of $A$, and let $c$ be the last column. Since $xA'=0$, there are by
induction a row $y'$ of length $k'$ and a $k'\times n$ matrix $B'$ with $x=y'B'$ and $B'A'=0$. The column $B'c$ has $k'$ entries, and
$y'(B'c)=xc=0$. By (4) there are a row $y$ and a matrix $B''$ with $y'=yB''$ and $B''(B'c)=0$. Let $B=B''B'$. Then $yB=y'B'=x$,
$BA'=B''(B'A')=0$, and $Bc=0$. So $BA=0$.

(5)$\Rightarrow$(1) It suffices to show that $M\otimes_RN'\to M\otimes_RN$ is injective for every left $R$-module $N$ and every submodule
$N'$ of $N$.

First let $N=F$ be free with the basis $(e_\lambda)_{\lambda\in\Lambda}$, and let $L\subseteq F$ be a submodule. Let
$z=\sum_{i=1}^nx_i\otimes v_i$ be an element of $M\otimes_RL$ whose image in $M\otimes_RF$ is zero. There are finitely many distinct indices
$\lambda_1,\dots,\lambda_m$ and elements $a_{ij}\in R$ with $v_i=\sum_ja_{ij}e_{\lambda_j}$ for all $i$. In $M\otimes_RF$ we have

$$
0=\sum_ix_i\otimes v_i=\sum_j\Bigl(\sum_ix_ia_{ij}\Bigr)\otimes e_{\lambda_j}.
$$

By {prf:ref}`prop-tensor-product-over-an-associative-ring`(5) the row $x=(x_1,\dots,x_n)$ and the matrix $A=(a_{ij})$ satisfy $xA=0$. Choose
$y$ and $B=(b_{li})$ as in (5). Then in $M\otimes_RL$

$$
z=\sum_i\Bigl(\sum_ly_lb_{li}\Bigr)\otimes v_i=\sum_ly_l\otimes\Bigl(\sum_ib_{li}v_i\Bigr),
$$

and $\sum_ib_{li}v_i=\sum_j(BA)_{lj}e_{\lambda_j}=0$ for every $l$. So $z=0$.

In the general case choose a free left $R$-module $F$ and a surjective homomorphism $\pi\colon F\to N$. Let $K$ be the kernel of $\pi$ and
let $L=\pi^{-1}(N')$. By {prf:ref}`prop-tensor-product-over-an-associative-ring`(6) the rows of the commutative diagram

$$
\begin{array}{ccccccc}
M\otimes_RK&\to&M\otimes_RL&\to&M\otimes_RN'&\to&0\\
\|&&\downarrow&&\downarrow&&\\
M\otimes_RK&\to&M\otimes_RF&\to&M\otimes_RN&\to&0
\end{array}
$$

are exact. Let $z\in M\otimes_RN'$ have the image zero in $M\otimes_RN$, and let $w\in M\otimes_RL$ be a preimage of $z$. The image of $w$
in $M\otimes_RF$ is mapped to zero in $M\otimes_RN$, so it is the image of an element $u\in M\otimes_RK$. The image of $u$ in $M\otimes_RL$
and the element $w$ have the same image in $M\otimes_RF$. They are equal, because $M\otimes_RL\to M\otimes_RF$ is injective by the first
case. So $z$ is the image of $u$ in $M\otimes_RN'$, and this image is zero.

The assertion about left modules is the equivalence of (1) and (4) for the ring $R^{\mathrm{op}}$.
:::

For commutative rings the criterion is {prf:ref}`thm-equational-criterion-for-flatness`. Condition (4) contains only finitely many elements
of $M$ and of $R$, and this has the following consequence.

:::{prf:corollary} Flatness and directed unions
:label: cor-flatness-and-directed-unions

Let $M$ be a right $R$-module.

1. If every finite subset of $M$ is contained in a flat submodule of $M$, then $M$ is flat.
1. Let $R$ be the union of a nonempty family $(R_i)_{i\in I}$ of subrings such that any two of them are contained in a third one. If $M$ is
   flat over $R_i$ for every $i\in I$, then $M$ is flat over $R$.
:::

:::{prf:proof}
We verify condition (4) of {prf:ref}`thm-equational-criterion-over-associative-rings`. Let $\sum_ix_ia_i=0$ with $x_1,\dots,x_n\in M$ and
$a_1,\dots,a_n\in R$.

(1) A flat submodule that contains $x_1,\dots,x_n$ also contains suitable elements $y_j$.

(2) There is an $i_0\in I$ such that $R_{i_0}$ contains $a_1,\dots,a_n$. Since $M$ is flat over $R_{i_0}$, there are suitable elements
$y_j\in M$ and $b_{ji}\in R_{i_0}\subseteq R$.
:::

For example, the group ring of a group is the union of the group rings of the finitely generated subgroups. So a module over a group ring is
flat if it is flat over the group rings of all finitely generated subgroups.

(sec-flatness-and-change-of-rings)=
## Homomorphisms of rings and localisation

:::{prf:proposition} Change of rings
:label: prop-flatness-under-change-of-rings

Let $\varphi\colon R\to S$ be a homomorphism of rings.

1. If $S$ is flat over $R$ as a right module and $M$ is a flat right $S$-module, then $M$ is flat over $R$.
1. If $M$ is a flat right $R$-module, then $M\otimes_RS$ is a flat right $S$-module.

Similarly, if $S$ is flat over $R$ as a left module, then flat left $S$-modules are flat over $R$, and if $N$ is a flat left $R$-module,
then $S\otimes_RN$ is a flat left $S$-module.
:::

:::{prf:proof}
(1) Let $N$ be a left $R$-module. By {prf:ref}`prop-tensor-product-over-an-associative-ring`(3) and (4) there are natural isomorphisms

$$
M\otimes_RN\cong(M\otimes_SS)\otimes_RN\cong M\otimes_S(S\otimes_RN).
$$

Let $f\colon N'\to N$ be an injective homomorphism of left $R$-modules. Then $\mathrm{id}_S\otimes f$ is an injective homomorphism of left
$S$-modules, since $S$ is flat as a right $R$-module. Since $M$ is flat over $S$, the homomorphism
$\mathrm{id}_M\otimes(\mathrm{id}_S\otimes f)$ is injective, and it is identified with $\mathrm{id}_M\otimes f$.

(2) Let $V$ be a left $S$-module. By the same proposition there are natural isomorphisms

$$
(M\otimes_RS)\otimes_SV\cong M\otimes_R(S\otimes_SV)\cong M\otimes_RV.
$$

An injective homomorphism $f\colon V'\to V$ of left $S$-modules is also an injective homomorphism of left $R$-modules. So
$\mathrm{id}_M\otimes f$ is injective, and hence $\mathrm{id}_{M\otimes_RS}\otimes f$ is injective.

The assertions about left modules are (1) and (2) for the opposite rings.
:::

:::{prf:proposition} Localisation at central elements
:label: prop-flatness-and-localisation

Let $D$ be a set of central elements of $R$ that contains $1$, does not contain $0$, and is closed under products. Then $D$ is a right Ore
set. Let $R_D=R[D^{-1}]$ be the right ring of fractions.

1. The ring $R_D$ is flat over $R$ as a right module and as a left module.
1. For every right $R_D$-module $M$ and every left $R_D$-module $N$ the homomorphism

   $$
     M\otimes_RN\to M\otimes_{R_D}N,\qquad x\otimes y\mapsto x\otimes y,
   $$

   is an isomorphism.
1. Let $M$ be a right $R$-module such that the map $M\to M$, $x\mapsto xd$, is bijective for every $d\in D$. Then $M$ has exactly one
   structure of a right $R_D$-module that extends its structure of an $R$-module, and $M$ is flat over $R$ if and only if it is flat over
   $R_D$.
:::

:::{prf:proof}
Let $a\in R$ and $d\in D$. Then $ad=da$, and $da=0$ implies $ad=0$. So $D$ is right permutable and right reversible, and $R_D$ exists by
{prf:ref}`thm-ore`. Let $\varphi\colon R\to R_D$ be the canonical homomorphism. Every element of $R_D$ has the form
$\varphi(a)\varphi(d)^{-1}$, and $\varphi(d)$ and $\varphi(d)^{-1}$ commute with $\varphi(R)$. So $\varphi(d)$ is central in $R_D$. Finitely
many elements of $R_D$ have a common denominator, since $\varphi(a)\varphi(d)^{-1}=\varphi(ad')\varphi(dd')^{-1}$ for $d'\in D$. Moreover
$\varphi(a)=0$ if and only if $ae=0$ for some $e\in D$.

(1) We verify condition (4) of {prf:ref}`thm-equational-criterion-over-associative-rings` for the right $R$-module $R_D$. Let
$q_1,\dots,q_n\in R_D$ and $a_1,\dots,a_n\in R$ with $\sum_iq_i\varphi(a_i)=0$. Write $q_i=\varphi(c_i)\varphi(d)^{-1}$ with $c_i\in R$ and
$d\in D$. Then $\varphi(\sum_ic_ia_i)=0$. So there is an $e\in D$ with $e\sum_ic_ia_i=0$. Let $y=\varphi(ed)^{-1}$ and $b_i=ec_i$. Then

$$
y\varphi(b_i)=\varphi(d)^{-1}\varphi(e)^{-1}\varphi(e)\varphi(c_i)=q_i\qquad\text{and}\qquad\sum_ib_ia_i=e\sum_ic_ia_i=0.
$$

This is (4) with $k=1$. For the left module $R_D$ the same argument applies with the sides exchanged.

(2) The map $M\times N\to M\otimes_{R_D}N$, $(x,y)\mapsto x\otimes y$, is balanced over $R$, so the homomorphism exists. We show that the
map $M\times N\to M\otimes_RN$, $(x,y)\mapsto x\otimes y$, is balanced over $R_D$. Let $x\in M$, $y\in N$, and
$q=\varphi(d)^{-1}\varphi(a)\in R_D$, and let $x'=x\varphi(d)^{-1}$. Then in $M\otimes_RN$

$$
xq\otimes y=x'a\otimes y=x'\otimes ay=x'\otimes d(qy)=x'd\otimes qy=x\otimes qy,
$$

because $ay=\varphi(d)qy$. So there is a homomorphism $M\otimes_{R_D}N\to M\otimes_RN$ with $x\otimes y\mapsto x\otimes y$, and it is the
inverse.

(3) Let $E$ be the ring of the endomorphisms of the abelian group $M$. A structure of a right $R$-module on $M$ is a homomorphism of rings
$\rho\colon R\to E^{\mathrm{op}}$, namely $\rho(a)(x)=xa$. By assumption $\rho(d)$ is invertible for all $d\in D$. So $\rho$ is the
composite of $\varphi$ and exactly one homomorphism of rings $R_D\to E^{\mathrm{op}}$, by the universal property of $R_D$ in
{prf:ref}`def-ring-of-fractions`. This is the first assertion.

If $M$ is flat over $R_D$, then it is flat over $R$ by (1) and {prf:ref}`prop-flatness-under-change-of-rings`(1). Conversely, let $M$ be
flat over $R$, and let $f\colon N'\to N$ be an injective homomorphism of left $R_D$-modules. Then $M\otimes_RN'\to M\otimes_RN$ is
injective. By (2) this homomorphism is identified with $M\otimes_{R_D}N'\to M\otimes_{R_D}N$. So $M$ is flat over $R_D$.
:::

For example, let $k$ be an integral domain with the field of fractions $K$, and let $G$ be a group. The set $D$ of the nonzero elements of
$k$ is central in the group ring $k[G]$, and its elements are not zero divisors. An element of $K[G]$ has only finitely many coefficients,
and these have a common denominator. So $K[G]$ is the ring of fractions of $k[G]$ with respect to $D$, and a $K[G]$-module is flat over
$K[G]$ if and only if it is flat over $k[G]$. For commutative rings the flatness of the localisation is also part of
{prf:ref}`prop-localisation-flat`.

(sec-villamayor-criterion)=
## Villamayor's criterion

The next criterion describes when the quotient of a free module by a submodule is flat. It uses only homomorphisms, and no tensor products.

:::{prf:theorem} Villamayor's criterion
:label: thm-villamayor-criterion

Let $F$ be a projective right $R$-module, for example a free one, let $K$ be a submodule of $F$, and let $M=F/K$. The following are
equivalent.

1. $M$ is flat.
1. For every $x\in K$ there is a homomorphism $\theta\colon F\to K$ of $R$-modules with $\theta(x)=x$.
1. For all $n\ge0$ and $x_1,\dots,x_n\in K$ there is a homomorphism $\theta\colon F\to K$ of $R$-modules with $\theta(x_i)=x_i$ for all $i$.
:::

:::{prf:proof}
(1)$\Rightarrow$(3) By {prf:ref}`prop-projective-modules-are-direct-summands`(2) there is a module $Q$ such that $F\oplus Q$ is free. The
modules $Q$ and $(F\oplus Q)/K\cong M\oplus Q$ are flat by {prf:ref}`prop-sums-and-summands-of-flat-modules`, and the restriction to $F$ of
a homomorphism $F\oplus Q\to K$ that fixes the elements $x_i$ has the desired property. So we may assume that $F$ is free with the basis
$(e_\lambda)_{\lambda\in\Lambda}$.

There are finitely many distinct basis elements $e_{\lambda_1},\dots,e_{\lambda_m}$ and elements $a_{ji}\in R$ with
$x_i=\sum_{j=1}^me_{\lambda_j}a_{ji}$ for all $i$. Let $A=(a_{ji})$, and let $\overline e\in M^{1\times m}$ be the row of the classes of
$e_{\lambda_1},\dots,e_{\lambda_m}$. Since $x_i\in K$, we have $\overline eA=0$. By
{prf:ref}`thm-equational-criterion-over-associative-rings`(5) there are a row $y\in M^{1\times k}$ and a $k\times m$ matrix $B=(b_{lj})$
with $\overline e=yB$ and $BA=0$. Choose elements $f_1,\dots,f_k\in F$ with the classes $y_1,\dots,y_k$. Let $\theta\colon F\to F$ be the
homomorphism with

$$
\theta(e_{\lambda_j})=e_{\lambda_j}-\sum_{l=1}^kf_lb_{lj}\quad(1\le j\le m)\qquad\text{and}\qquad\theta(e_\lambda)=0\quad\text{for the other }\lambda.
$$

The class of $\theta(e_{\lambda_j})$ in $M$ is $\overline e_j-\sum_ly_lb_{lj}=0$. So $\theta$ has values in $K$. Moreover

$$
\theta(x_i)=\sum_j\theta(e_{\lambda_j})a_{ji}=x_i-\sum_lf_l(BA)_{li}=x_i.
$$

(3)$\Rightarrow$(2) is clear.

(2)$\Rightarrow$(3) We use induction on $n$. For $n=0$ let $\theta=0$. Let $n\ge1$, and let $\theta\colon F\to K$ be a homomorphism that
fixes $x_1,\dots,x_{n-1}$. The element $x_n-\theta(x_n)$ belongs to $K$. By (2) there is a homomorphism $\theta'\colon F\to K$ that fixes
it. We regard $\theta$ and $\theta'$ as endomorphisms of $F$ and let $\theta''=\theta+\theta'-\theta'\theta$. The image of $\theta''$ is
contained in $K$, and

$$
\mathrm{id}-\theta''=(\mathrm{id}-\theta')(\mathrm{id}-\theta).
$$

This endomorphism maps $x_1,\dots,x_{n-1}$ to zero, and it maps $x_n$ to $(\mathrm{id}-\theta')(x_n-\theta(x_n))=0$. So $\theta''$ fixes
$x_1,\dots,x_n$.

(3)$\Rightarrow$(1) Let $N$ be a left $R$-module. We show that $K\otimes_RN\to F\otimes_RN$ is injective. Let $z=\sum_ix_i\otimes y_i$ be an
element of the kernel, with $x_i\in K$ and $y_i\in N$. Choose $\theta$ for $x_1,\dots,x_n$ as in (3). The homomorphism
$\theta\otimes\mathrm{id}_N\colon F\otimes_RN\to K\otimes_RN$ maps the image of $z$ to $\sum_i\theta(x_i)\otimes y_i=z$. So $z=0$. The
module $F$ is flat by {prf:ref}`prop-sums-and-summands-of-flat-modules`(2). So {prf:ref}`thm-balance-of-tor`(4) and
{prf:ref}`prop-tor-ext`(1) give an exact sequence

$$
0=\mathrm{Tor}_1^R(F,N)\to\mathrm{Tor}_1^R(M,N)\to K\otimes_RN\to F\otimes_RN.
$$

Hence $\mathrm{Tor}_1^R(M,N)=0$ for all $N$, and $M$ is flat by {prf:ref}`prop-flatness-and-tor`.
:::

If $K$ is a direct summand of $F$, then a projection of $F$ onto $K$ fixes all elements of $K$ at the same time. In the criterion the
homomorphism $\theta$ may depend on the given finitely many elements. If $K$ is finitely generated, there is no difference.

:::{prf:corollary} Finitely presented flat modules
:label: cor-finitely-presented-flat-modules

Let $0\to K\to F\to M\to0$ be an exact sequence of right $R$-modules such that $F$ is projective and $K$ is finitely generated. If $M$ is
flat, then $M$ is projective, and the sequence splits.
:::

:::{prf:proof}
We regard $K$ as a submodule of $F$. By {prf:ref}`thm-villamayor-criterion` there is a homomorphism $\theta\colon F\to K$ that fixes the
elements of a finite generating set of $K$. So $\theta$ is the identity on $K$, and $F$ is the direct sum of $K$ and the kernel of $\theta$.
This kernel is isomorphic to $M$, and it is projective by {prf:ref}`prop-projective-modules-are-direct-summands`(1).
:::

In particular, a flat module is projective if it is finitely presented, that is, if there is such a sequence in which $F$ is free of finite
rank.

(sec-flat-dimension)=
## The flat dimension

:::{prf:definition} Flat dimension
:label: def-flat-dimension

Let $M\ne0$ be a right $R$-module. The *flat dimension* $\operatorname{fd}_R(M)$ of $M$ is the smallest integer $n\ge0$ for which there is
an exact sequence

$$
0\to F_n\to F_{n-1}\to\cdots\to F_1\to F_0\to M\to0
$$

with flat right $R$-modules $F_0,\dots,F_n$. If there is no such integer, then $\operatorname{fd}_R(M)=\infty$. The flat dimension of the
zero module is $-\infty$. The flat dimension of a left $R$-module is defined in the same way with flat left modules.
:::

The flat dimension is also called the *weak dimension*. A module $M$ is flat if and only if $\operatorname{fd}_R(M)\le0$. A different
convention gives the zero module the flat dimension $0$. Since projective modules are flat, the flat dimension of a module is at most its
projective dimension (compare {prf:ref}`def-projective-dimension`).

:::{prf:proposition} Flat dimension and Tor
:label: prop-flat-dimension-and-tor

Let $M$ be a right $R$-module.

1. If $0\to L\to F\to M\to0$ is an exact sequence of right $R$-modules and $F$ is flat, then
   $\mathrm{Tor}_{m+1}^R(M,N)\cong\mathrm{Tor}_m^R(L,N)$ for all $m\ge1$ and all left $R$-modules $N$.
1. For an integer $n\ge0$ the following are equivalent.

   1. $\operatorname{fd}_R(M)\le n$.
   1. $\mathrm{Tor}_m^R(M,N)=0$ for all left $R$-modules $N$ and all $m>n$.
   1. $\mathrm{Tor}_{n+1}^R(M,N)=0$ for all left $R$-modules $N$.
   1. If $0\to K\to F_{n-1}\to\cdots\to F_0\to M\to0$ is an exact sequence of right $R$-modules and $F_0,\dots,F_{n-1}$ are flat, then $K$
      is flat. For $n=0$ this means that $M$ is flat.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-balance-of-tor`(4) the sequence

$$
\mathrm{Tor}_{m+1}^R(F,N)\to\mathrm{Tor}_{m+1}^R(M,N)\to\mathrm{Tor}_m^R(L,N)\to\mathrm{Tor}_m^R(F,N)
$$

is exact, and its first and its last group are zero by {prf:ref}`prop-flatness-and-tor`.

(2) Let $0\to K\to F_{r-1}\to\cdots\to F_0\to M\to0$ be an exact sequence with $r\ge0$ and flat modules $F_i$, where $K=M$ for $r=0$. By
induction on $r$, (1) gives

$$
\mathrm{Tor}_{m+r}^R(M,N)\cong\mathrm{Tor}_m^R(K,N)\qquad\text{for all }m\ge1\text{ and all }N.
$$ (eq-dimension-shifting-for-flat-modules)

Indeed, if $r\ge1$ and $L$ is the kernel of $F_0\to M$, then $\mathrm{Tor}_{m+r}^R(M,N)\cong\mathrm{Tor}_{m+r-1}^R(L,N)$, and the induction
hypothesis applies to $L$ and the sequence $0\to K\to F_{r-1}\to\cdots\to F_1\to L\to0$.

(a)$\Rightarrow$(b) For $M=0$ there is nothing to prove. Let $M\ne0$, let $r=\operatorname{fd}_R(M)$, and choose a sequence as in
{prf:ref}`def-flat-dimension` with $n=r$. With $K=F_r$ the formula {eq}`eq-dimension-shifting-for-flat-modules` and
{prf:ref}`prop-flatness-and-tor` show that $\mathrm{Tor}_{m+r}^R(M,N)=0$ for all $m\ge1$. This is (b), because $r\le n$.

(b)$\Rightarrow$(c) is clear.

(c)$\Rightarrow$(d) By {eq}`eq-dimension-shifting-for-flat-modules` with $r=n$ and $m=1$ we have
$\mathrm{Tor}_1^R(K,N)\cong\mathrm{Tor}_{n+1}^R(M,N)=0$ for all $N$. So $K$ is flat by {prf:ref}`prop-flatness-and-tor`.

(d)$\Rightarrow$(a) By {prf:ref}`prop-free-resolutions` there is an exact sequence as in (d) with free modules $F_0,\dots,F_{n-1}$. These
are flat by {prf:ref}`prop-sums-and-summands-of-flat-modules`(2), and $K$ is flat by (d). So $\operatorname{fd}_R(M)\le n$.
:::

:::{prf:proposition} Properties of the flat dimension
:label: prop-properties-of-flat-dimension

1. For a nonempty family $(M_i)_{i\in I}$ of right $R$-modules

   $$
     \operatorname{fd}_R\Bigl(\bigoplus_{i\in I}M_i\Bigr)=\sup_{i\in I}\operatorname{fd}_R(M_i).
   $$

   In particular, the flat dimension of a direct summand of $M$ is at most $\operatorname{fd}_R(M)$.
1. Let $\varphi\colon R\to S$ be a homomorphism of rings. If $S$ is flat over $R$ as a right module, then
   $\operatorname{fd}_R(M)\le\operatorname{fd}_S(M)$ for every right $S$-module $M$. If $S$ is flat over $R$ as a left module, then
   $\operatorname{fd}_S(M\otimes_RS)\le\operatorname{fd}_R(M)$ for every right $R$-module $M$.
:::

:::{prf:proof}
(1) Let $P_i$ be a projective resolution of $M_i$, which exists by {prf:ref}`prop-free-resolutions`. The direct sum of the $P_i$ is a
resolution of $\bigoplus_iM_i$, since direct sums of exact sequences are exact, and it is projective by
{prf:ref}`prop-projective-modules-are-direct-summands`(1). The tensor product with $N$ and the homology of complexes commute with direct
sums, the former by {prf:ref}`prop-tensor-product-over-an-associative-ring`(5). So

$$
\mathrm{Tor}_m^R\Bigl(\bigoplus_iM_i,N\Bigr)\cong\bigoplus_i\mathrm{Tor}_m^R(M_i,N)
$$

for all $m$ and $N$. By {prf:ref}`prop-flat-dimension-and-tor`(2) the flat dimension of $\bigoplus_iM_i$ is at most $n$ if and only if
$\operatorname{fd}_R(M_i)\le n$ for all $i$, for every integer $n\ge0$. Moreover $\bigoplus_iM_i=0$ if and only if $M_i=0$ for all $i$. This
proves the formula.

(2) For $M=0$ there is nothing to prove. Let $M\ne0$, and let $0\to F_n\to\cdots\to F_0\to M\to0$ be an exact sequence of right $S$-modules
in which all $F_i$ are flat over $S$. If $S$ is flat over $R$ as a right module, then the $F_i$ are flat over $R$ by
{prf:ref}`prop-flatness-under-change-of-rings`(1). This proves the first inequality.

Now let the sequence be a sequence of right $R$-modules in which all $F_i$ are flat over $R$, and let $S$ be flat over $R$ as a left module.
By {prf:ref}`prop-flatness-and-tor`, applied to the flat left module $S$, the sequence $0\to F_n\otimes_RS\to\cdots\to F_0\otimes_RS\to
M\otimes_RS\to0$ is exact. The modules $F_i\otimes_RS$ are flat over $S$ by {prf:ref}`prop-flatness-under-change-of-rings`(2). This proves
the second inequality.
:::

(sec-finitely-generated-flat-modules)=
## Finitely generated flat modules

By {prf:ref}`cor-finitely-presented-flat-modules` a finitely presented flat module is projective. This fails for finitely generated modules,
as {prf:ref}`ex-hypotheses-on-finitely-generated-flat-modules` shows. The next theorem says that a finitely generated flat module is
projective as soon as it becomes projective over a larger ring. It is not assumed that the larger ring is flat over the smaller one.

:::{prf:theorem} Finitely generated flat modules and extension of scalars
:label: thm-finitely-generated-flat-modules-and-extension-of-scalars

Let $R$ be a subring of a ring $S$, and let $M$ be a finitely generated flat right $R$-module. The $R$-module $M$ is projective if and only
if the right $S$-module $M\otimes_RS$ is projective.
:::

:::{prf:proof}
Let $M$ be projective. By {prf:ref}`prop-projective-modules-are-direct-summands`(2) there is a module $Q$ such that $M\oplus Q$ is free. By
{prf:ref}`prop-tensor-product-over-an-associative-ring`(3) and (5) the $S$-module $(M\otimes_RS)\oplus(Q\otimes_RS)$ is free. So
$M\otimes_RS$ is projective.

Conversely, let $M\otimes_RS$ be projective. Choose a free right $R$-module $F$ of finite rank and a surjective homomorphism $F\to M$, and
let $L\subseteq F$ be its kernel. Since $M$ is flat, the sequence

$$
0\to L\otimes_RS\to F\otimes_RS\to M\otimes_RS\to0
$$

of right $S$-modules is exact by {prf:ref}`prop-flat-modules-in-exact-sequences`(1). It splits, because $M\otimes_RS$ is projective. So
$L\otimes_RS$ is isomorphic to a quotient of the finitely generated module $F\otimes_RS$, and it is finitely generated. Every element of
$L\otimes_RS$ is a finite sum $\sum_ix_i\otimes s_i=\sum_i(x_i\otimes1)s_i$ with $x_i\in L$. So there are $x_1,\dots,x_n\in L$ such that
$x_1\otimes1,\dots,x_n\otimes1$ generate the $S$-module $L\otimes_RS$. By {prf:ref}`thm-villamayor-criterion` there is a homomorphism
$\theta\colon F\to L$ of $R$-modules with $\theta(x_i)=x_i$ for $i=1,\dots,n$.

We claim that $\theta(x)=x$ for all $x\in L$. Let $\theta|_L\colon L\to L$ be the restriction. The endomorphism
$\theta|_L\otimes\mathrm{id}_S$ of the $S$-module $L\otimes_RS$ fixes the generators $x_i\otimes1$, so it is the identity. Let $x\in L$.
Then $(\theta(x)-x)\otimes1=0$ in $L\otimes_RS$, and hence also in $F\otimes_RS$. The map $F\to F\otimes_RS$, $v\mapsto v\otimes1$, is
injective, since for $F=R^r$ it is identified with the inclusion of $R^r$ in $S^r$. So $\theta(x)=x$.

Hence $F$ is the direct sum of $L$ and the kernel of $\theta$. This kernel is isomorphic to $M$, and it is projective by
{prf:ref}`prop-projective-modules-are-direct-summands`(1).
:::

:::{prf:corollary} Subrings
:label: cor-subrings-and-finitely-generated-flat-modules

Let $R$ be a subring of a ring $S$. If every finitely generated flat right $S$-module is projective, then every finitely generated flat
right $R$-module is projective. In particular, this holds for every subring $R$ of a semisimple ring, and so for every subring of a division
ring.
:::

:::{prf:proof}
Let $M$ be a finitely generated flat right $R$-module. If $x_1,\dots,x_n$ generate $M$, then $x_1\otimes1,\dots,x_n\otimes1$ generate the
$S$-module $M\otimes_RS$, since $x_ia\otimes s=(x_i\otimes1)as$. This module is flat by {prf:ref}`prop-flatness-under-change-of-rings`(2).
So it is projective by assumption, and $M$ is projective by {prf:ref}`thm-finitely-generated-flat-modules-and-extension-of-scalars`. If $S$
is semisimple, then $S^{\mathrm{op}}$ is semisimple by {prf:ref}`cor-left-right-semisimple`, and all right $S$-modules are projective by
{prf:ref}`thm-semisimple-ring`. Division rings are semisimple.
:::

:::{prf:example} The hypotheses
:label: ex-hypotheses-on-finitely-generated-flat-modules

1. {prf:ref}`thm-finitely-generated-flat-modules-and-extension-of-scalars` fails for modules that are not finitely generated. Let $R=\mathbb
   Z$ and $S=M=\mathbb Q$. The module $\mathbb Q$ is flat over $\mathbb Z$, and $\mathbb Q\otimes_{\mathbb Z}\mathbb Q\cong\mathbb
   Q\otimes_{\mathbb Q}\mathbb Q\cong\mathbb Q$ is projective over $\mathbb Q$, by {prf:ref}`prop-flatness-and-localisation`(1) and (2). The
   $\mathbb Z$-module $\mathbb Q$ is not projective. Otherwise it would be isomorphic to a subgroup of a free abelian group by
   {prf:ref}`prop-projective-modules-are-direct-summands`(2). But a nonzero element of a free abelian group has a nonzero coordinate $c$
   with respect to a basis, and it is not divisible by the integer $|c|+1$, whereas every element of $\mathbb Q$ is divisible by every
   positive integer.
1. It also fails for finitely generated modules that are not flat. The $\mathbb Z$-module $\mathbb Z/2$ is not projective, because the
   nonzero elements of a free abelian group have infinite order. But $\mathbb Z/2\otimes_{\mathbb Z}\mathbb Q=0$, because $x\otimes
   q=2x\otimes(q/2)=0$, and the zero module is projective.
1. Finitely generated flat modules need not be projective. Let $R$ be the ring of all sequences in the field $\mathbb F_2$ with two
   elements, let $I$ be the ideal of the sequences with only finitely many nonzero entries, and let $M=R/I$. This module is generated by one
   element. For $x\in I$ the multiplication by $x$ is a homomorphism $\theta\colon R\to I$ with $\theta(x)=x^2=x$, because $R$ is
   commutative and its entries are $0$ and $1$. So $M$ is flat by {prf:ref}`thm-villamayor-criterion`. If $M$ were projective, then the
   sequence $0\to I\to R\to M\to0$ would split, and $I$ would be a quotient of $R$. So $I$ would be generated by one element $x$. This is
   impossible. The sequence $x$ vanishes at some place, and so do all elements of $xR$, but $I$ contains a sequence that does not vanish
   there. By {prf:ref}`thm-finitely-generated-flat-modules-and-extension-of-scalars` the $S$-module $M\otimes_RS$ is not projective for any
   ring $S$ that contains $R$, and by {prf:ref}`cor-subrings-and-finitely-generated-flat-modules` the ring $R$ is not a subring of a
   semisimple ring.
:::

% history

The tensor product of abelian groups and of modules was introduced by Whitney in 1938. The definition with a right module and a left module
is in Bourbaki's treatise of 1942 and in the book of Artin, Nesbitt, and Thrall of 1944 (Section 1.4, p. 803 of {cite}`Weibel1999`). Cartan
and Eilenberg define the tensor product over an arbitrary ring in this way (Chapter II, Section 2, p. 21 of {cite}`CartanEilenberg1956`),
and prove that it is right exact (Chapter II, Proposition 4.5, p. 26 of {cite}`CartanEilenberg1956`) and associative (Chapter II,
Proposition 5.1, p. 27 of {cite}`CartanEilenberg1956`).

Flat modules appear in the same book, in the exercises on the groups $\mathrm{Tor}$. There a module is called flat if its higher groups
$\mathrm{Tor}$ vanish, and this is the case of dimension zero of the weak dimension, which is now also called the flat dimension (Chapter
VI, Exercise 3, p. 122 of {cite}`CartanEilenberg1956`). The exercises that follow contain a first form of the equational criterion, with one
relation, the weak dimension of a direct sum, and the behaviour of the weak dimension under homomorphisms of rings (Chapter VI, Exercises 5,
6, 7, and 10, pp. 122–123 of {cite}`CartanEilenberg1956`). In the same year Serre defined flat modules over commutative rings by exact
sequences, noted the equivalence with the vanishing of $\mathrm{Tor}_1$ and the flatness of the rings of fractions, and applied them to the
comparison of algebraic and analytic geometry (Annexe, no. 21, Definition 3, pp. 34–35 of {cite}`Serre1956`). Lam attributes the term to
Serre (p. 122 of {cite}`Lam1999`). The rings over which all modules are flat, that is, the rings of weak global dimension zero, were
identified with the von Neumann regular rings by Harada, also in 1956 (Section 4.2, p. 817 of {cite}`Weibel1999`).

Chase published in 1960 the criterion of {prf:ref}`thm-villamayor-criterion`, which he attributes to Villamayor, together with
{prf:ref}`cor-finitely-presented-flat-modules` and with the equational criterion for one and for several relations (Propositions 2.2 and 2.3
and the Corollary between them, pp. 458–459 of {cite}`Chase1960`). Lam's book contains Villamayor's criterion and derives the equational
criteria from it, following Chase ((4.23) and (4.24), pp. 129–131 of {cite}`Lam1999`). It also treats direct sums, extension of scalars,
exact sequences, and the flat dimension (Sections 4 and 5 of {cite}`Lam1999`), and contains the flat modules of
{prf:ref}`ex-hypotheses-on-finitely-generated-flat-modules`(3) in a more general form ((4.37), p. 135 of {cite}`Lam1999`).

Jøndrup proved in 1970, for left modules, that the projectivity over the larger ring implies the projectivity over the smaller one, as in
{prf:ref}`thm-finitely-generated-flat-modules-and-extension-of-scalars`, and deduced
{prf:ref}`cor-subrings-and-finitely-generated-flat-modules`, for modules with a given number of generators (Theorem 3.1 and Corollary 3.2,
pp. 107–108 of {cite}`Jondrup1970`). The homomorphism that Villamayor's criterion gives is taken there from an exercise of Bourbaki. A note
added in proof says that the corollary was also proved by Sahaev in 1969 (p. 112 of {cite}`Jondrup1970`).

Lupini gives a version of Jøndrup's proof for right modules in a preprint of 2026 on group von Neumann algebras (Lemma 3.1 of
{cite}`LupiniFlatness2026`), and the proof on this page follows it. The same preprint proves part (3) of
{prf:ref}`prop-flatness-and-localisation` and part (2) of {prf:ref}`cor-flatness-and-directed-unions` for group rings and the modules that
it considers (Lemma 2.1 and the proof of Lemma 2.3 of {cite}`LupiniFlatness2026`). Its arguments carry over to the generality of this page.
The flatness of the ring of fractions, which it derives for group rings from the coefficient rings, is proved here with the equational
criterion. The preprint has not been refereed.

% formalisation-note

Mathlib defines flat modules for commutative rings only. The library Tau Ceti treats left modules over an arbitrary ring. The file
`TauCeti/LinearAlgebra/TensorProduct/Balanced/Basic.lean` and the files next to it contain the tensor product of
{prf:ref}`def-tensor-product-over-an-associative-ring` with its universal property and its associativity. The files `Basic.lean`,
`Closure.lean`, and `Tor.lean` in the folder `TauCeti/RingTheory/Flat/Balanced` contain the definition of flat modules by finitely generated
ideals, the equational criterion with one relation, direct sums and exact sequences, and the comparison with the groups $\mathrm{Tor}$. The
file `Lazard.lean` in the same folder contains Lazard's description of flat modules, from which it follows that finitely presented flat
modules are projective. The flat dimension is developed in `TauCeti/CategoryTheory/Preadditive/ModCat/Flat/Dimension.lean` for modules over
an essentially small preadditive category, which include the modules over a ring. The files that are named here do not contain the results
of this page on homomorphisms of rings and on localisation, Villamayor's criterion, or the theorem on finitely generated flat modules and
extension of scalars.
