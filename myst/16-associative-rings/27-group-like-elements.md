(sec-group-like-elements)=
# Group-like elements

A group-like element of a coalgebra has counit one and comultiplication equal to its tensor square.
In a bialgebra the group-like elements form a monoid. In a Hopf algebra they form a group,
since the antipode supplies inverses.

For example, the basis elements $[g]$ of a group algebra $R[G]$ are group-like
({prf:ref}`prop-monoid-algebra-bialgebra`). If $R$ is an integral domain, these are
all the group-like elements, so one can recover $G$ from the bialgebra $R[G]$.
Conversely, when can one recover a Hopf algebra from its group of group-like elements?
Over an integral domain, if the underlying module is torsion-free, it suffices that the
group-like elements span it. Linear independence then follows from the coalgebra axioms.

This page contains the following statements.

* {prf:ref}`def-group-like-element` gives the two equations for a group-like element.
* {prf:ref}`prop-coalgebra-maps-preserve-group-like-elements` shows that coalgebra homomorphisms preserve group-like elements.
* {prf:ref}`prop-group-like-submonoid` and {prf:ref}`prop-group-of-group-like-elements`
describe the monoid and group structures.
* {prf:ref}`thm-group-like-linear-independence` proves linear independence over an integral domain for torsion-free coalgebras.
* {prf:ref}`cor-group-like-monoid-algebra` identifies the group-like elements of a monoid algebra over an integral domain.
* {prf:ref}`prop-group-algebra-bialgebra-maps` recovers group homomorphisms from bialgebra homomorphisms over an integral domain.
* {prf:ref}`prop-group-like-comparison-map` constructs the map from the group algebra of the group-like elements to the original Hopf algebra.
* {prf:ref}`def-diagonalisable-hopf-algebra` and {prf:ref}`thm-group-like-spanning-hopf-algebra`
give a spanning criterion for diagonalisability.

**Conventions.** The base ring $R$ is commutative with identity, possibly the zero ring.
An integral domain is nonzero and has no zero divisors. We take tensor products over $R$ unless
otherwise indicated and write maps on the left. In an $R$-module, the span of a family consists
of its finite linear combinations. Linear independence means that in every finite relation among
distinct indices all coefficients are zero, as for vector spaces ({prf:ref}`def-vector-space-basis`).

:::{prf:definition} Group-like element
:label: def-group-like-element

A *group-like element* of an $R$-coalgebra $C$ is an element $g\in C$ with

$$
\Delta_C(g)=g\otimes g,\qquad \varepsilon_C(g)=1.
$$

Write $G(C)$ for the set of these elements. The counit condition excludes $0$ if $R\ne0$.
Over the zero ring the only element of $C$ is $0$, and it is group-like.
:::

:::{prf:proposition} Coalgebra homomorphisms preserve group-like elements
:label: prop-coalgebra-maps-preserve-group-like-elements

An $R$-coalgebra homomorphism $f\colon C\to D$ sends $G(C)$ into $G(D)$. If $f$ is a coalgebra
isomorphism, it restricts to a bijection $G(C)\to G(D)$.
:::

:::{prf:proof}
For $g\in G(C)$ we have

$$
\Delta_D(f(g))=(f\otimes f)(g\otimes g)=f(g)\otimes f(g),\qquad
\varepsilon_D(f(g))=\varepsilon_C(g)=1.
$$

For an isomorphism the same calculation applies to the inverse, giving the inverse bijection.
:::

:::{prf:proposition} Monoid of group-like elements
:label: prop-group-like-submonoid

For an $R$-bialgebra $A$, the set $G(A)$ is a multiplicative submonoid of $A$.
:::

:::{prf:proof}
The maps $\Delta$ and $\varepsilon$ preserve the unit, so $1\in G(A)$. If $g,h\in G(A)$, then

$$
\Delta(gh)=(g\otimes g)(h\otimes h)=gh\otimes gh,\qquad
\varepsilon(gh)=\varepsilon(g)\varepsilon(h)=1.
$$

Thus $gh\in G(A)$.
:::

:::{prf:proposition} Group of group-like elements
:label: prop-group-of-group-like-elements

Let $H$ be an $R$-Hopf algebra with antipode $S$. The set $G(H)$ is a subgroup of the group of
units of $H$, with inverse $g^{-1}=S(g)$ for $g\in G(H)$.
:::

:::{prf:proof}
For $g\in G(H)$ the antipode identities give $S(g)g=1=gS(g)$. Since $\Delta$ and $\varepsilon$
are unital algebra homomorphisms, they take inverses to inverses. Thus
$\varepsilon(S(g))=1$ and $\Delta(S(g))=(g\otimes g)^{-1}=S(g)\otimes S(g)$.
The submonoid of {prf:ref}`prop-group-like-submonoid` therefore consists of units and is
closed under inversion.
:::

:::{prf:theorem} Linear independence of group-like elements
:label: thm-group-like-linear-independence

Let $R$ be an integral domain and $C$ an $R$-coalgebra that is torsion-free as an $R$-module,
meaning that $rc=0$ with $r\in R\setminus\{0\}$ and $c\in C$ implies $c=0$.
The distinct elements of $G(C)$ are linearly independent over $R$.
:::

:::{prf:proof}
First suppose that $R$ is a field. If a nontrivial relation exists, choose one with the fewest
nonzero terms. There are at least two, since each group-like element has counit one. Solving for
one term gives

$$
g=\sum_{i=1}^n a_i g_i
$$

with all $a_i\ne0$, all $g,g_1,\ldots,g_n$ distinct and group-like, and $g_1,\ldots,g_n$
linearly independent by minimality. Applying $\Delta_C$ and substituting for the second factor
of $g\otimes g$ gives

$$
0=\sum_{i=1}^n a_i(g_i-g)\otimes g_i.
$$

By {prf:ref}`cor-tensor-product-vector-spaces`(2), every $a_i(g_i-g)$ vanishes, a contradiction.

To reduce the general case to the field case we must keep distinct group-like elements
distinct when extending scalars. This is where torsion-freeness enters.

Let $K$ be the field of fractions, the localisation at $R\setminus\{0\}$
({prf:ref}`def-localisation`). Put $V=K\otimes_R C$ and $j(c)=1\otimes c$.
By {prf:ref}`prop-localisation-flat`(1), $j(c)=0$ implies $rc=0$ for some nonzero $r\in R$,
so $j$ is injective. Define $K$-linear maps on $V$ by

$$
\Delta_V(j(c))=\sum j(c_1)\otimes_K j(c_2),\qquad
\varepsilon_V(j(c))=\varepsilon_C(c)\ \text{in }K.
$$

Indeed, $(x,y)\mapsto j(x)\otimes_K j(y)$ is $R$-bilinear, so it induces an $R$-linear map
$C\otimes_R C\to V\otimes_K V$ by {prf:ref}`thm-tensor-product-universal-property`.
Composing with $\Delta_C$ gives the first prescription on $C$. Both prescriptions extend uniquely
by {prf:ref}`thm-extension-of-scalars-universal-property`.

The two coassociativity composites on $j(c)$ give
$\sum j(c_1)\otimes_K j(c_2)\otimes_K j(c_3)$ by coassociativity in $C$.
The two counit composites give $j(\sum\varepsilon_C(c_1)c_2)$ and
$j(\sum c_1\varepsilon_C(c_2))$, both equal to $j(c)$. The elements $j(c)$ span $V$ over $K$
since $s\otimes c=sj(c)$ for $s\in K$. Thus $V$ is a $K$-coalgebra. The formulas show that
$j$ sends distinct group-like elements to distinct group-like elements. Applying $j$ to a finite
relation over $R$ makes all its coefficients zero in $K$ by the field case, hence zero in $R$.
:::

:::{prf:corollary} Group-like elements of a monoid algebra
:label: cor-group-like-monoid-algebra

Let $M$ be a monoid and $R$ an integral domain. For the bialgebra $R[M]$ of
{prf:ref}`prop-monoid-algebra-bialgebra`, the group-like elements are precisely
the basis elements $[m]$ with $m\in M$.
:::

:::{prf:proof}
Every $[m]$ is group-like by the formulas for $\Delta$ and $\varepsilon$. The free module
$R[M]$ is torsion-free because multiplication by a nonzero scalar is injective on each coefficient.
An additional group-like element would be a finite linear combination of the $[m]$, contrary to
{prf:ref}`thm-group-like-linear-independence`.
:::

The conclusion can fail over a ring with zero divisors. Take $R=k\times k$ for a field $k$, let $e=(1,0)$,
and choose a monoid $M$ with distinct elements $m,n$. Then $x=e[m]+(1-e)[n]$ is not a basis element, but
$\varepsilon(x)=1$ and

$$
x\otimes x=e([m]\otimes[m])+(1-e)([n]\otimes[n])=\Delta(x),
$$

since $e^2=e$, $(1-e)^2=1-e$, and $e(1-e)=0$.

:::{prf:proposition} Bialgebra homomorphisms between group algebras
:label: prop-group-algebra-bialgebra-maps

Let $R$ be an integral domain and $G$ and $K$ groups. Sending a group homomorphism
$\varphi\colon G\to K$ to the linear extension of $[g]\mapsto[\varphi(g)]$ gives a bijection
from the group homomorphisms $G\to K$ to the $R$-bialgebra homomorphisms $R[G]\to R[K]$
for the structures of {prf:ref}`prop-monoid-algebra-bialgebra`.
:::

:::{prf:proof}
The extension preserves products of basis elements and the identity, since $\varphi$ does.
Both coalgebra identities hold on $[g]$ since $[\varphi(g)]$ is group-like.
Bilinearity of multiplication and linearity of the structure maps give the assertions everywhere.

Conversely, a bialgebra homomorphism $f$ sends each $[g]$ to a group-like element by
{prf:ref}`prop-coalgebra-maps-preserve-group-like-elements`. By
{prf:ref}`cor-group-like-monoid-algebra` it has the form $[\varphi(g)]$ for a unique
$\varphi(g)\in K$, since the basis elements are distinct over a nonzero ring.
The identities $f([gh])=f([g])f([h])$ and $f([1_G])=[1_K]$ force
$\varphi(gh)=\varphi(g)\varphi(h)$ and $\varphi(1_G)=1_K$. This recovers a group homomorphism
whose extension is $f$, and the construction recovers $\varphi$ from its extension.
:::

:::{prf:proposition} The comparison map from the group algebra
:label: prop-group-like-comparison-map

For an $R$-Hopf algebra $H$, the linear map

$$
\theta_H\colon R[G(H)]\to H,\qquad [g]\mapsto g
$$

from the group algebra of its group-like elements is a bialgebra homomorphism.
:::

:::{prf:proof}
The map preserves the unit and products of basis elements because the group law of $G(H)$
is multiplication in $H$ ({prf:ref}`prop-group-of-group-like-elements`).
On $[g]$ we have

$$
\Delta_H(g)=g\otimes g=(\theta_H\otimes\theta_H)([g]\otimes[g]),\qquad
\varepsilon_H(g)=1.
$$

These are the coalgebra identities on the basis. They extend by linearity, and the product identity
extends by bilinearity.
:::

:::{prf:definition} Diagonalisable Hopf algebra
:label: def-diagonalisable-hopf-algebra

An $R$-Hopf algebra $H$ is *diagonalisable* if it is isomorphic as an $R$-bialgebra to
$R[G]$ for some group $G$, with the structure of {prf:ref}`prop-group-algebra-hopf-algebra`.
:::

:::{prf:theorem} Hopf algebras spanned by group-like elements
:label: thm-group-like-spanning-hopf-algebra

Let $R$ be an integral domain and $H$ an $R$-Hopf algebra that is torsion-free as an $R$-module.
Then $H$ is diagonalisable if and only if $G(H)$ spans $H$ as an $R$-module.
In this case the map $\theta_H\colon R[G(H)]\to H$ of {prf:ref}`prop-group-like-comparison-map`
is a bialgebra isomorphism.
:::

:::{prf:proof}
If $H$ is diagonalisable, choose a bialgebra isomorphism $R[G]\to H$. Each $[g]$ is group-like
by {prf:ref}`prop-monoid-algebra-bialgebra`. The images of these elements span $H$ and
are group-like by {prf:ref}`prop-coalgebra-maps-preserve-group-like-elements`.

Conversely, the image of $\theta_H$ is precisely the span of $G(H)$, so the spanning condition
makes it surjective. If $\sum_g a_g[g]$ belongs to its kernel, then $\sum_g a_g g=0$ in $H$,
a finite relation among distinct group-like elements. By {prf:ref}`thm-group-like-linear-independence`,
every coefficient vanishes. Thus $\theta_H$ is a bijective bialgebra homomorphism and hence an
isomorphism by {prf:ref}`def-bialgebra-isomorphism`. This proves both claims.
:::

The Hopf hypothesis is essential to the construction. In the bialgebra of the additive monoid
$\mathbb N=\{0,1,\ldots\}$ over a field, every basis element is group-like. The element $[1]$ has no inverse, since
$[1][n]=[n+1]$ and no product of $[1]$ with a linear combination of basis elements has a nonzero
coefficient at $[0]$, the unit. {prf:ref}`prop-group-of-group-like-elements` rules out an antipode.

% history

In his 2006 preprint Cartier considers the group of group-like elements alongside the
Lie algebra of primitive elements in a cocommutative Hopf algebra over an algebraically
closed field of characteristic zero. He identifies the antipode on the group-like elements
with inversion (Section 3.8(B), p. 44, formulas (99)–(100) and the following paragraph of {cite}`Cartier2006Primer`).
The proof of {prf:ref}`prop-group-of-group-like-elements` uses only the bialgebra and
antipode identities, so it works over any commutative ring.

For coalgebras over a commutative ring, this page uses the definition of Grinberg and Reiner
(Definition 1.3.10, p. 12 of {cite}`GrinbergReiner2020`). In a monoid algebra, Duchamp, Grinberg,
and Hoang Ngoc Minh characterise the group-like elements by their coefficients. These must
be pairwise orthogonal idempotents with sum one (Example 2.6, p. 7 of {cite}`DuchampGrinbergMinh2026`).
Over a domain exactly one coefficient is therefore nonzero.

Duchamp, Grinberg, and Hoang Ngoc Minh deduce the linear independence of distinct group-like
elements over a field by working in the symmetric algebra of the coalgebra
(Corollary 3.4 and its proof, p. 10 of {cite}`DuchampGrinbergMinh2026`).
{prf:ref}`thm-group-like-linear-independence` instead uses a minimal relation over a field
and passes from a domain to its field of fractions. The two arXiv texts cited here are
unrefereed preprints.

% formalisation-note

In `Mathlib/RingTheory`, Yaël Dillies and Michał Mrugała treat group-like elements
in the three files `Coalgebra/GroupLike.lean`, `Bialgebra/GroupLike.lean`, and
`HopfAlgebra/GroupLike.lean`. Their proof of linear independence compares
coefficients in a tensor product over the domain itself. The proof on this
page passes to the field of fractions.

Amelia Livingston, Yaël Dillies, and Michał Mrugała treat the group-like elements
of monoid algebras, the correspondence between homomorphisms, and the comparison
map in `Bialgebra/MonoidAlgebra.lean`. In `HopfAlgebra/Diagonalizable.lean`,
Sophie Morel and Yaël Dillies prove the spanning criterion and the bijectivity
of the comparison map for torsion-free Hopf algebras over integral domains.
