(sec-kaehler-differentials)=
# Kähler differentials

The module of Kähler differentials of an algebra represents derivations that vanish on the base ring.
For a polynomial ring $P=R[X_1,\dots,X_n]$ over a commutative ring $R$, it is the free $P$-module
with basis $dX_1,\dots,dX_n$, and
$$
df=\sum_{i=1}^n\frac{\partial f}{\partial X_i}\,dX_i.
$$
In particular, constants have zero differential. When $n=0$, the ring is $R$ itself and
the module is zero, with the empty basis.

To see the formula, for $\alpha\in\mathbb{N}^n$ put $X^\alpha=\prod_i X_i^{\alpha_i}$ and let $e_i$ be the
$i$th coordinate vector. By the product rule, each of the $\alpha_i$ factors $X_i$ contributes
$X^{\alpha-e_i}dX_i$ when $\alpha_i>0$. Additivity and vanishing on $R$ give the formula for every
polynomial.

To check independence, define $\partial_i$ on monomials by $\partial_i X^\alpha=\alpha_iX^{\alpha-e_i}$
if $\alpha_i>0$ and by zero otherwise, and extend $R$-linearly. Addition of exponents under
multiplication gives the product rule, so $\partial_i$ is an $R$-derivation
({prf:ref}`def-relative-derivation`). By {prf:ref}`thm-kaehler-differentials-universal-property`
the differentials $df$ generate, and $\partial_i$ gives a $P$-linear map taking $dX_j$ to $\delta_{ij}$.
Thus the $dX_j$ generate and every coefficient of a relation among them vanishes.

This page contains the following statements.

* {prf:ref}`def-relative-derivation` specifies the derivations relative to a base ring.
* {prf:ref}`def-kaehler-differentials` constructs the module of differentials from the kernel of multiplication.
* {prf:ref}`thm-kaehler-differentials-universal-property` identifies derivations with linear maps out of this module.
* {prf:ref}`prop-kaehler-differentials-presentation` gives generators and relations.
* {prf:ref}`prop-kaehler-differentials-surjective-base` treats a quotient of the base ring.
* {prf:ref}`thm-kaehler-differentials-transitivity` relates the differentials of two ring maps to those of their composite.
* {prf:ref}`thm-kaehler-differentials-conormal-sequence` describes the relations imposed by passing to a quotient algebra.
* {prf:ref}`prop-kaehler-differentials-base-change` shows that formation of differentials commutes with base change.

All rings are commutative. We use the conventions on modules, bases, and algebras of
[](#sec-tensor-products-of-modules) and [](#sec-tensor-products-of-algebras).
For exact sequences and extension of scalars, see {prf:ref}`def-exact-sequence` and {prf:ref}`def-extension-of-scalars`.

:::{prf:definition} Relative derivations
:label: def-relative-derivation

Let $\varphi\colon R\to S$ be a homomorphism of commutative rings and let $M$ be an $S$-module.
An *$R$-derivation* from $S$ to $M$ is an additive map $D\colon S\to M$ that vanishes on
$\varphi(R)$ and satisfies the *Leibniz rule*
$$
D(st)=sD(t)+tD(s)\qquad(s,t\in S).
$$
Taking $s=\varphi(r)$ shows that $D$ is $R$-linear for the action $rx=\varphi(r)x$ on $M$.
The derivations form an $S$-module
$\operatorname{Der}_R(S,M)$ under pointwise addition and scalar multiplication.
:::

:::{prf:definition} Module of Kähler differentials
:label: def-kaehler-differentials

For a homomorphism $R\to S$ of commutative rings, let $J$ be the kernel of the multiplication
map $\mu\colon S\otimes_R S\to S$, $a\otimes b\mapsto ab$
({prf:ref}`def-tensor-product-of-algebras`). The *module of Kähler differentials* of $S$
over $R$ and its *universal derivation* are
$$
\Omega_{S/R}=J/J^2,\qquad
d_{S/R}\colon S\to\Omega_{S/R},\qquad
s\longmapsto (1\otimes s-s\otimes 1)+J^2.
$$
The action on $J/J^2$ factors through $(S\otimes_R S)/J\cong S$, since $J$ annihilates the quotient.
Thus multiplication by $s$ can use either tensor factor. Write $ds=d_{S/R}(s)$ and
$\delta(s)=1\otimes s-s\otimes 1$. The map $\delta$ is additive and vanishes on the image of $R$ by
the tensor relations. The identity
$$
\delta(st)=(s\otimes 1)\delta(t)+(t\otimes 1)\delta(s)+\delta(s)\delta(t)
$$
gives the Leibniz rule modulo $J^2$.
:::

:::{prf:theorem} Universal property of Kähler differentials
:label: thm-kaehler-differentials-universal-property

Let $R\to S$ be a homomorphism of commutative rings. The elements $ds$ with $s\in S$ generate
$\Omega_{S/R}$ over $S$. For every $S$-module $M$, composition with $d_{S/R}$ gives an $S$-linear
isomorphism, natural in $M$,
$$
\operatorname{Hom}_S(\Omega_{S/R},M)\longrightarrow\operatorname{Der}_R(S,M),
\qquad u\longmapsto u\circ d_{S/R}.
$$
:::

:::{prf:proof}
An element $z=\sum_i a_i\otimes b_i$ in $J=\ker\mu$ satisfies $\sum_i a_ib_i=0$.
Thus $z=\sum_i(a_i\otimes 1)(1\otimes b_i-b_i\otimes 1)$ and its class is $\sum_i a_i\,db_i$.
This proves generation and hence injectivity.

For $D\in\operatorname{Der}_R(S,M)$, the rule $a\otimes b\mapsto aD(b)$ defines an $R$-linear map
$F\colon S\otimes_R S\to M$ by {prf:ref}`thm-tensor-product-universal-property`, since the rule
on pairs is $R$-bilinear. It is $S$-linear for the action on the first factor. For pure tensors
$z=a\otimes b$ and $w=c\otimes e$ we have
$$
F(zw)=acD(be)=\mu(z)F(w)+\mu(w)F(z).
$$
By additivity this holds for all $z,w$, so $F$ kills $J^2$. Its restriction to $J$ induces an
$S$-linear map on $J/J^2$ taking $ds$ to $D(s)$, since $D(1)=0$. This proves surjectivity.
Composition with $d_{S/R}$ is $S$-linear and commutes with postcomposition by any $S$-linear map out of $M$.
:::

:::{prf:proposition} Generators and relations for Kähler differentials
:label: prop-kaehler-differentials-presentation

For a homomorphism $\varphi\colon R\to S$ of commutative rings, $\Omega_{S/R}$ has generators $ds$
for $s\in S$ over $S$ and defining relations
$$
d(s+t)=ds+dt,\qquad d(st)=s\,dt+t\,ds,\qquad d(\varphi(r))=0
$$
for $s,t\in S$ and $r\in R$.
:::

:::{prf:proof}
Let $P$ be the free $S$-module on symbols $[s]$ modulo the displayed relations with $[s]$ in place of $ds$.
The map $s\mapsto[s]$ is an $R$-derivation, so {prf:ref}`thm-kaehler-differentials-universal-property`
gives an $S$-linear map $\Omega_{S/R}\to P$ taking $ds$ to $[s]$. The reverse assignment respects the
relations and gives its inverse, as the composites fix the generators.
:::

:::{prf:proposition} Differentials of a quotient of the base ring
:label: prop-kaehler-differentials-surjective-base

If $R\to S$ is a surjective homomorphism of commutative rings, then $\Omega_{S/R}=0$.
:::

:::{prf:proof}
Every generator vanishes by the last relation of {prf:ref}`prop-kaehler-differentials-presentation`.
:::

:::{prf:theorem} Transitivity sequence for Kähler differentials
:label: thm-kaehler-differentials-transitivity

For homomorphisms $R\to A\xrightarrow{f}B$ of commutative rings there is a natural exact sequence
of $B$-modules
$$
B\otimes_A\Omega_{A/R}\xrightarrow{u}\Omega_{B/R}
\xrightarrow{v}\Omega_{B/A}\longrightarrow 0.
$$
The maps satisfy $u(1\otimes d_{A/R}a)=d_{B/R}(f(a))$ and $v(d_{B/R}b)=d_{B/A}b$.
:::

:::{prf:proof}
The $R$-derivation $d_{B/R}\circ f$ gives an $A$-linear map $\Omega_{A/R}\to\Omega_{B/R}$
by {prf:ref}`thm-kaehler-differentials-universal-property`, hence $u$ by
{prf:ref}`thm-extension-of-scalars-universal-property`. By
{prf:ref}`prop-kaehler-differentials-presentation`, passing from $\Omega_{B/R}$ to
$\Omega_{B/A}$ imposes precisely the extra relations $d_{B/R}(f(a))=0$ for all $a\in A$.
Thus $v$ is the quotient by the image of $u$. The formulas on generators commute with homomorphisms
of such diagrams, giving naturality.
:::

:::{prf:theorem} Conormal sequence
:label: thm-kaehler-differentials-conormal-sequence

Let $f\colon A\to B$ be a surjective homomorphism of commutative $R$-algebras over a commutative
ring $R$, and let $I=\ker f$. Then there is an exact sequence of $B$-modules
$$
I/I^2\xrightarrow{w}B\otimes_A\Omega_{A/R}\xrightarrow{u}\Omega_{B/R}\longrightarrow 0,
$$
where $w(x+I^2)=1\otimes d_{A/R}x$ for $x\in I$ and $u(1\otimes d_{A/R}a)=d_{B/R}(f(a))$ for $a\in A$.
:::

:::{prf:proof}
Write $da=d_{A/R}a$. The ideal $I$ annihilates $I/I^2$, so this is a module over $A/I\cong B$.
For $a\in A$ and $x\in I$ the product rule gives
$$
1\otimes d(ax)=f(a)\otimes dx+f(x)\otimes da=f(a)\otimes dx.
$$
Thus $x\mapsto 1\otimes dx$ is $A$-linear on $I$ and kills $I^2$, giving the $B$-linear map $w$.
The map $u$ is surjective by {prf:ref}`thm-kaehler-differentials-transitivity` and
{prf:ref}`prop-kaehler-differentials-surjective-base` applied to $A\to B$. Since $uw=0$, it
induces a map from $Q=(B\otimes_A\Omega_{A/R})/\operatorname{im}w$ to $\Omega_{B/R}$.

The rule $f(a)\mapsto [1\otimes da]$ on $B$ is independent of the lift $a$ because two lifts differ
by an element of $I$. It is additive and vanishes on the image of $R$. The product rule for $d$
and the tensor relations give the product rule over $B$, so this is an $R$-derivation into $Q$.
By {prf:ref}`thm-kaehler-differentials-universal-property` it induces a map
$\Omega_{B/R}\to Q$. The two maps are inverse on the generators $d_{B/R}(f(a))$ and $[1\otimes da]$,
proving exactness.
:::

:::{prf:proposition} Base change for Kähler differentials
:label: prop-kaehler-differentials-base-change

Let $R\to A$ and $R\to S$ be homomorphisms of commutative rings and put $B=S\otimes_R A$.
There is a canonical $B$-linear isomorphism
$$
B\otimes_A\Omega_{A/R}\longrightarrow\Omega_{B/S},
\qquad 1\otimes d_{A/R}a\longmapsto d_{B/S}(1\otimes a).
$$
:::

:::{prf:proof}
The map $a\mapsto d_{B/S}(1\otimes a)$ is an $R$-derivation, since the two images of $R$ in $B$
agree. It gives the displayed map by {prf:ref}`thm-kaehler-differentials-universal-property`
and {prf:ref}`thm-extension-of-scalars-universal-property`.

For the inverse, write $da=d_{A/R}a$. The rule
$$
D(s\otimes a)=(s\otimes 1)\otimes da
$$
defines an $R$-linear map $B\to B\otimes_A\Omega_{A/R}$ by
{prf:ref}`thm-tensor-product-universal-property`, since $d_{A/R}$ is $R$-linear. It vanishes on $S$.
For $s,t\in S$ and $a,b\in A$,
$$
D(st\otimes ab)=(st\otimes a)\otimes db+(st\otimes b)\otimes da.
$$
This is the Leibniz rule for $s\otimes a$ and $t\otimes b$, and additivity gives it for all pairs.
Thus $D$ induces a $B$-linear map from $\Omega_{B/S}$ taking $d_{B/S}(1\otimes a)$ to $1\otimes da$.
These families generate their respective modules, since
$d_{B/S}(s\otimes a)=(s\otimes 1)d_{B/S}(1\otimes a)$ and pure tensors generate $B$ over $R$.
The two maps are therefore inverse.
:::

% history

Sankaran traces Grothendieck's treatment of algebraic differential forms to work of
Kähler in the 1950s (p. 2 of {cite}`SankaranMR2229234`). In 1967 Grothendieck described
relative differentials in terms of the diagonal. For affine schemes the diagonal corresponds
to the multiplication map $S\otimes_R S\to S$, and its ideal modulo its square gives the
module of differentials (16.3.6–16.3.7, p. 15 of {cite}`EGAIV4`).

In the same treatment, Grothendieck proved that the degree-one part of the graded algebra
of the diagonal commutes with arbitrary base change (Proposition 16.4.5, p. 19 of {cite}`EGAIV4`).
The transitivity sequence comes from a pair of composable morphisms and the conormal sequence
from an immersion over a base (Corollaries 16.4.19 and 16.4.21, pp. 24–25 of {cite}`EGAIV4`).
He had proved the transitivity sequence for rings in 1964 (Chapter 0, Theorem 20.5.7(i), p. 131 of {cite}`EGAIV1`).
{prf:ref}`thm-kaehler-differentials-conormal-sequence` treats the closed immersion
corresponding to a surjection of rings.

The Stacks Project starts from generators and relations, derives the universal property,
and identifies the resulting module with $J/J^2$
(Tags 00RM, 00RO, and 00RW of {cite}`StacksProject`). Here the diagonal construction comes first.
The Stacks Project also gives the affine sequences, base change, and the calculation for polynomial rings
(Tags 00RS, 00RU, 00RV, and 00RX of {cite}`StacksProject`).

% formalisation-note

In `Mathlib/RingTheory`, Nicolò Cavalleri and Andrew Yang define relative
derivations in `Derivation/Basic.lean`. In `Kaehler/Basic.lean` they construct
the module of differentials from the diagonal ideal and prove the universal
property, the presentation, and exactness of the transitivity and conormal
sequences. For transitivity the page also checks naturality on generators.

In `Kaehler/TensorProduct.lean`, Andrew Yang proves the base change formula
for any pushout of commutative rings. His `Kaehler/Polynomial.lean` gives the
basis in the opening example for an arbitrary set of variables and identifies
the coordinates of $df$ with the formal partial derivatives of $f$.
