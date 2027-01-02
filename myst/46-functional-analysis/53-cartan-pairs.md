(sec-cartan-pairs)=
# Cartan pairs

A Cartan subalgebra of a C*-algebra is a maximal abelian subalgebra whose normalisers generate
the algebra and onto which there is a faithful conditional expectation. The definition is
modelled on Cartan subalgebras of von Neumann algebras, which correspond to twisted measured
equivalence relations. Every Cartan subalgebra of a separable C*-algebra arises from a twist
over a topologically principal étale groupoid, the Weyl groupoid, which it determines up to
isomorphism ({prf:ref}`thm-renault-cartan`). Cartan pairs thus let one read dynamical invariants
of a groupoid, such as its cohomology ([](#sec-topological-groupoids)), off a C*-algebra and its
diagonal. [](#sec-dynamical-length-cartan-pairs) compares, in this way, the cohomological
lengths of the Weyl groupoid ([](#sec-cohomological-length-groupoids)) with the derivation and
automorphism lengths of the algebra ([](#sec-derivation-automorphism-length)). The unitary
normalisers of a maximal abelian subalgebra, metric normality, local closure, and normaliser
correction are the subject of [](#sec-normaliser-correction-cartan-pairs).

Groupoids, their unit space $G^{(0)}$, range and source maps $r$ and $s$, and the
notions of étale, effective, and topologically principal groupoids are as in
[](#sec-topological-groupoids). A *bisection* of an étale groupoid
is an open set on which $r$ and $s$ are injective. A groupoid is
*principal* if every isotropy group is trivial.

(sec-weyl-groupoid)=
## Cartan subalgebras and the Weyl groupoid

:::{prf:definition} Conditional expectation
:label: def-conditional-expectation

A *conditional expectation* of a C*-algebra $A$ onto a C*-subalgebra $B$ is
a projection of norm one of $A$ onto $B$. It is
*faithful* if $E(a^*a)=0$ implies $a=0$.
:::

Let $B\neq0$, and let $E\colon A\to B$ be a linear map with $E(b)=b$ for all $b\in B$. If $E$ is
positive and $E(ab)=E(a)b$ for all $a\in A$ and $b\in B$, then $E$ is a conditional expectation. These
two conditions hold if and only if $E$ is completely positive and $\|E\|\leq1$
({prf:ref}`thm-conditional-expectation-positive`).

:::{prf:definition} Twist
:label: def-twist

Let $G$ be a locally compact Hausdorff étale groupoid. A *twist* over $G$ is
a central groupoid extension

$$
\mathbb{T}\times G^{(0)}\longrightarrow\Sigma\longrightarrow G
$$

of topological groupoids, where $\mathbb{T}$ is the circle group; thus $\Sigma$ is
a principal $\mathbb{T}$-space with $\Sigma/\mathbb{T}=G$. The associated line
bundle $L=(\mathbb{C}\times\Sigma)/\mathbb{T}$ is a Fell bundle over $G$, and its
sections are the functions $f\colon\Sigma\to\mathbb{C}$ with
$f(z\sigma)=f(\sigma)z$ for $z\in\mathbb{T}$; twists over $G$ correspond to Fell
line bundles over $G$. The compactly supported continuous sections form a
$*$-algebra under convolution, whose completion for the reduced norm is the
*reduced C*-algebra* $C^*_{\mathrm{r}}(G;\Sigma)$ of the twist. For the trivial twist $\Sigma=\mathbb{T}\times G$
it is the reduced groupoid C*-algebra $C^*_{\mathrm{r}}(G)$. If $G$ is second
countable, restriction of sections to the unit space extends to a faithful
conditional expectation of $C^*_{\mathrm{r}}(G;\Sigma)$ onto $C_0(G^{(0)})$, which
is the only one if $G$ is topologically principal.
:::

:::{prf:definition} Normaliser
:label: def-normaliser

Let $B$ be a C*-subalgebra of a C*-algebra $A$. Its *normaliser* is

$$
N(B)=\{n\in A:nBn^*\subseteq B\ \text{and}\ n^*Bn\subseteq B\},
$$

and $B$ is *regular* if $N(B)$ generates $A$ as a C*-algebra.
:::

:::{prf:definition} Cartan subalgebra
:label: def-cartan-subalgebra

An abelian C*-subalgebra $B$ of a C*-algebra $A$ is a *Cartan subalgebra* if

1. $B$ contains an approximate unit of $A$;
2. $B$ is maximal abelian;
3. $B$ is regular;
4. there is a faithful conditional expectation of $A$ onto $B$.

The pair $(A,B)$ is then a *Cartan pair*.
When $A$ is unital, condition (1) says that $B$ contains the unit of $A$.
:::

:::{prf:definition} Weyl groupoid and Weyl twist
:label: def-weyl-groupoid

Let $B$ be an abelian C*-subalgebra of a C*-algebra $A$ that contains an
approximate unit of $A$, and write $B=C_0(X)$. For $n\in N(B)$ the open sets
$\operatorname{dom}(n)=\{x\in X:n^*n(x)>0\}$ and
$\operatorname{ran}(n)=\{x\in X:nn^*(x)>0\}$ carry a unique homeomorphism
$\alpha_n\colon\operatorname{dom}(n)\to\operatorname{ran}(n)$ with
$n^*bn(x)=b(\alpha_n(x))\,n^*n(x)$ for all $b\in B$ and $x\in\operatorname{dom}(n)$. These homeomorphisms form a pseudogroup on
$X$, the *Weyl pseudogroup*, and the *Weyl groupoid* $G(B)$ is its
groupoid of germs. The *Weyl twist*
$\Sigma(B)$ is the groupoid of classes $[x,n,y]$ of triples with $n\in N(B)$,
$n^*n(y)>0$, and $x=\alpha_n(y)$, where $(x,n,y)\sim(x',n',y')$ if $y=y'$ and
$nb=n'b'$ for some $b,b'\in B$ with $b(y),b'(y)>0$; if $B$ is maximal abelian,
$\mathbb{T}\times X\to\Sigma(B)\to G(B)$ is an extension.
:::

:::{prf:theorem} Cartan subalgebras and twisted groupoids
:label: thm-renault-cartan

Let $\Sigma$ be a twist over a second countable, locally compact Hausdorff,
topologically principal étale groupoid $G$. Then $C_0(G^{(0)})$ is a Cartan
subalgebra of $C^*_{\mathrm{r}}(G;\Sigma)$.
Conversely, let $B$ be a Cartan subalgebra of a separable C*-algebra $A$. Then
there are a twist $\Sigma$ over a second countable, locally compact Hausdorff,
topologically principal étale groupoid $G$ and an isomorphism of
$C^*_{\mathrm{r}}(G;\Sigma)$ onto $A$ carrying $C_0(G^{(0)})$ onto $B$; the twist
is unique up to isomorphism, and it is isomorphic to the Weyl twist
$\Sigma(B)\to G(B)$. In particular the Weyl
groupoid of a Cartan pair is effective
({prf:ref}`prop-effective-topologically-principal`).
:::

:::{prf:proposition} Unique extension property and principal groupoids
:label: prop-cstar-diagonal

A Cartan subalgebra $B$ of $A$ has the *unique extension property* if every
pure state of $B$ extends uniquely to a state of $A$; a Cartan subalgebra with
this property is a *C*-diagonal*. A Cartan
subalgebra has the unique extension property if and only if its Weyl groupoid
is principal.
:::

(sec-cartan-examples)=
## Examples

:::{prf:example} Matrices
:label: ex-cartan-matrices

The subalgebra $D_n$ of diagonal matrices in $M_n$ is the basic example of a
maximal abelian subalgebra, and every maximal abelian subalgebra of $M_n$ is
conjugate to it by a unitary. It is a Cartan
subalgebra: it contains the unit, the matrix units $e_{ij}$ normalise it and
span $M_n$, and the map that replaces the off-diagonal entries of a matrix by
zero is a faithful conditional expectation onto $D_n$.
:::

:::{prf:example} Crossed products
:label: ex-cartan-crossed-products

Let a discrete group $\Gamma$ act on a commutative C*-algebra $B=C_0(X)$. Then $B$ is maximal abelian in the reduced crossed product
exactly when the action is *topologically free*, that is, when for every
$s\neq e$ the set of points of $X$ fixed by $s$ has empty interior; this amounts
to the transformation groupoid $\Gamma\times X$ being topologically principal,
and the groupoid is principal exactly when the action is free. Two-sided
Bernoulli shifts are topologically free actions that are not free, and give
Cartan subalgebras without the unique extension property; and the C*-algebra of
a minimal homeomorphism of the Cantor set may contain uncountably many Cartan
subalgebras, all C*-diagonals, no two of them conjugate.
:::

:::{prf:example} AF algebras
:label: ex-cartan-af

An AF algebra has privileged Cartan subalgebras, obtained by diagonalising one after the other the terms
of an increasing sequence of finite-dimensional subalgebras with dense union; their twist is trivial and their Weyl
groupoids are the AF equivalence relations. They are conjugate under an
automorphism of the ambient algebra, but an AF algebra may contain other Cartan
subalgebras, some without the unique extension property.
:::

% history

Conditional expectations of operator algebras were studied
by Umegaki in 1954 {cite:p}`Umegaki1954`, and projections of norm one by Tomiyama in 1957
{cite:p}`Tomiyama1957`; the definition given here is that of Frank and Kirchberg (p. 87 of
{cite}`FrankKirchberg1998`).

Vershik introduced Cartan subalgebras of von Neumann algebras in 1971 {cite:p}`Vershik1971`, and
Feldman and Moore showed in 1977 that they correspond to twisted measured equivalence relations
{cite:p}`FeldmanMoore1977II`; see p. 29 and Definition 2.1 of {cite}`Renault2008`. For
C*-algebras, Zeller-Meier had found in 1968 when a commutative algebra is maximal abelian in its
reduced crossed product by a discrete group (Proposition 4.14 of {cite}`ZellerMeier1968`;
p. 56 of {cite}`Renault2008`), and the diagonalisation of AF algebras is a method of Strătilă and Voiculescu
{cite:p}`StratilaVoiculescu1975`. Kumjian introduced the normaliser, regular subalgebras, and
C*-diagonals in 1986 and showed that the diagonals of separable C*-algebras correspond to the
twists over principal groupoids {cite:p}`Kumjian1986`. The original definition (Definition
3$^{\circ}$ of {cite}`Kumjian1986`) uses free normalisers, as {prf:ref}`def-cp-kumjian-diagonal`
does, and is equivalent to the later ones (p. 359 of {cite}`Pitts2017`). Renault extended the
theory in 2008 to topologically principal groupoids, with the definition of Cartan subalgebra
that is used here, and proved {prf:ref}`thm-renault-cartan` (Theorems 5.2 and 5.9 of
{cite}`Renault2008`). Principal groupoids are defined there in Definition 3.5 of
{cite}`Renault2008`, regular subalgebras in Definition 4.5(ii) of {cite}`Renault2008`, and the
expectation onto a Cartan subalgebra is identified by means of Proposition 4.7, Corollary
5.6(ii), and Theorem 5.9 of {cite}`Renault2008`. The remark that the algebra of a minimal
homeomorphism of the Cantor set may have uncountably many Cartan subalgebras, no two of them
conjugate, is credited to Putnam in Section 6.1 of {cite}`Renault2008`.

The unique extension of pure states was introduced as a property of subalgebras by Anderson in
1979 {cite:p}`Anderson1979`.

% formalisation-note

Conditional expectations onto a subalgebra with the same unit are formalised in Tau Ceti by the Tau
Ceti contributors, in `TauCeti/Analysis/CStarAlgebra/ConditionalExpectation/Basic.lean`. The other
notions and results on this page were not found in Mathlib or in Tau Ceti.
