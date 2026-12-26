(sec-triangulated-categories)=
# Triangulated categories

In a triangulated category every morphism extends to a distinguished triangle, and applying a representable functor to its shifts gives a long exact sequence.
For example, the identity of an object $X$ extends to the triangle

$$
 X\xrightarrow{1_X}X\longrightarrow 0\longrightarrow X[1],
$$

where $X[1]$ is the shift of $X$. Comparing this triangle with one that starts
with $f\colon X\to Y$ shows that the arrow after $f$ kills $f$.

The axioms for a pretriangulated category already give the long exact sequences
and determine the third object of a distinguished triangle up to isomorphism
once the first arrow is fixed. The octahedron axiom relates the third objects
for two composable arrows and their composite.

This page contains the following statements.

* {prf:ref}`def-integer-shift-of-category` describes integer shifts.
* {prf:ref}`def-triangles-in-a-shifted-category` gives triangles and their morphisms.
* {prf:ref}`prop-rotation-of-triangles` proves that signed rotation is an equivalence.
* {prf:ref}`def-pretriangulated-category` gives the first axioms for distinguished triangles.
* {prf:ref}`lem-successive-arrows-in-distinguished-triangles` gives the vanishing composites.
* {prf:ref}`thm-representable-exactness-for-triangles` gives the two long exact sequences.
* {prf:ref}`thm-isomorphisms-of-distinguished-triangles` detects isomorphisms on two components.
* {prf:ref}`prop-comparison-of-distinguished-completions` compares completions of isomorphic arrows.
* {prf:ref}`prop-split-distinguished-triangles` characterises triangles with zero connecting map among distinguished triangles.
* {prf:ref}`def-triangulated-category` adds the octahedron axiom.
* {prf:ref}`ex-zero-triangulated-category` verifies the axioms for the zero category.

We use the conventions on preadditive and additive categories of
{prf:ref}`def-additive-category`. We write $gf$ for $g\circ f$ and $1_X$ for the identity of $X$.

:::{prf:definition} Integer shift
:label: def-integer-shift-of-category

An *integer shift* on a category $\mathcal C$ consists of endofunctors
$S_n$ for $n\in\mathbb Z$, written $S_n X=X[n]$, and natural isomorphisms
({prf:ref}`def-natural-transformation`)

$$
e\colon S_0\to\mathrm{Id},\qquad d_{m,n}\colon S_{m+n}\to S_n S_m.
$$

For all integers $m$, $n$, and $k$ we require

$$
\begin{aligned}
(S_k d_{m,n})d_{m+n,k}&=(d_{n,k} S_m)d_{m,n+k},\\
(S_n e)d_{0,n}&=1_{S_n}=(e S_n)d_{n,0}.
\end{aligned}
$$

Here $S_k d$ applies $S_k$ to the components of $d$, and $d S_m$ evaluates
$d$ on the objects $S_m X$. Regard the integers as a monoidal
category ({prf:ref}`def-monoidal-category`) with only identity arrows
and with addition as tensor.
The axioms say that $n\mapsto S_n$ is a strong monoidal functor
({prf:ref}`def-strong-monoidal-functor`) to the endofunctors of
{prf:ref}`prop-endofunctor-monoidal-category`, with comparisons
$e^{-1}$ and $d_{m,n}^{-1}$.

Each $S_n$ is an equivalence ({prf:ref}`def-equivalence-of-categories`)
with quasi-inverse $S_{-n}$ by $d_{n,-n}$,
$d_{-n,n}$, and $e$. Write $S=S_1$ and $R=S_{-1}$. The isomorphisms

$$
\eta=d_{1,-1}e^{-1}\colon\mathrm{Id}\to RS,\qquad
\varepsilon=e\,d_{-1,1}^{-1}\colon SR\to\mathrm{Id}
$$

satisfy $(\varepsilon S)(S\eta)=1_S$ and $(R\varepsilon)(\eta R)=1_R$.
Indeed, the first axiom at $(1,-1,1)$ gives
$(S d_{1,-1})d_{0,1}=(d_{-1,1}S)d_{1,0}$.
The unit equations turn this into $S\eta=(\varepsilon S)^{-1}$,
and $(-1,1,-1)$ gives $\eta R=(R\varepsilon)^{-1}$ in the same way.
:::

:::{prf:definition} Triangles and morphisms of triangles
:label: def-triangles-in-a-shifted-category

In a category with an integer shift, a *triangle* is a diagram

$$
T=\bigl(X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}SX\bigr).
$$

A *morphism of triangles* from $T$ to a triangle $T'$ with primed
notation is a triple of arrows $a\colon X\to X'$, $b\colon Y\to Y'$, and
$c\colon Z\to Z'$ satisfying

$$
bf=f'a,\qquad cg=g'b,\qquad (Sa)h=h'c.
$$

The category of triangles has componentwise identities and composition.
:::

:::{prf:proposition} Rotation of triangles
:label: prop-rotation-of-triangles

Let $\mathcal C$ be preadditive with additive integer shifts.
The *rotation* of a triangle $T$ as in {prf:ref}`def-triangles-in-a-shifted-category` is

$$
\tau T=\bigl(Y\xrightarrow{g}Z\xrightarrow{h}SX\xrightarrow{-Sf}SY\bigr).
$$

With $(a,b,c)\mapsto(b,c,Sa)$, rotation is an autoequivalence of the category
of triangles.
:::

:::{prf:proof}
The first two squares for the rotated triple are the last two original ones.
The third follows by applying $S$ to $bf=f'a$ and negating. Define

$$
\sigma T=\bigl(RZ\xrightarrow{-\eta_X^{-1}R h}X
   \xrightarrow{f}Y\xrightarrow{\varepsilon_Z^{-1}g}SRZ\bigr),
\quad
\sigma(a,b,c)=(Rc,a,b).
$$

Naturality of $\eta$ and the original third square give
$a\eta_X^{-1}Rh=\eta_{X'}^{-1}Rh'\,Rc$.
The middle square is $bf=f'a$, and the last follows from
$(SRc)\varepsilon_Z^{-1}g=\varepsilon_{Z'}^{-1}cg=\varepsilon_{Z'}^{-1}g'b$.
Both assignments preserve identities and compositions by functoriality.

In $\sigma\tau T$ the first map is $\eta_Y^{-1}RSf=f\eta_X^{-1}$,
the second is $g$, and the last is $\varepsilon_{SX}^{-1}h=(S\eta_X)h$.
Thus $(\eta_X,1_Y,1_Z)$ is an isomorphism $T\to\sigma\tau T$.
In $\tau\sigma T$ the maps are $f$, $\varepsilon_Z^{-1}g$, and
$S(\eta_X^{-1})SRh=\varepsilon_{SX}SRh=h\varepsilon_Z$.
Here additivity cancels the two signs in each composite rotation.
Hence $(1_X,1_Y,\varepsilon_Z)$ is an isomorphism $\tau\sigma T\to T$.
The componentwise inverses satisfy the reversed squares, and both triples
are natural by naturality of $\eta$ and $\varepsilon$.
:::

:::{prf:definition} Pretriangulated category
:label: def-pretriangulated-category

A *pretriangulated category* is a preadditive category with a zero object,
additive integer shifts, and a class of *distinguished triangles*
satisfying the following axioms.

* The class is closed under isomorphisms, contains
$X\xrightarrow{1_X}X\to0\to SX$ for each $X$, and contains a triangle
beginning with each arrow.
* A triangle is distinguished if and only if its rotation is distinguished.
* For two distinguished triangles $T$ and $T'$ in the notation of
{prf:ref}`def-triangles-in-a-shifted-category`, every commuting first
square $bf=f'a$ extends to a morphism $(a,b,c)$ of triangles.

The third arrow of a distinguished triangle is its *connecting map*.
:::

:::{prf:lemma} Successive arrows in distinguished triangles
:label: lem-successive-arrows-in-distinguished-triangles

In a distinguished triangle $X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}SX$
in a pretriangulated category,

$$
gf=0,\qquad hg=0,\qquad (Sf)h=0.
$$

:::

:::{prf:proof}
Extend the first square $(1_X,f)$ from the identity triangle of $X$ to
the given triangle. The third component is the zero map $0\to Z$, so the
second square gives $gf=0$. Applied to the first and second rotations, this
gives $hg=0$ and $(-Sf)h=0$.
:::

:::{prf:theorem} Representable exactness for triangles
:label: thm-representable-exactness-for-triangles

Let $X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}SX$ be distinguished
in a pretriangulated category $\mathcal C$. Form the sequence with successive blocks

$$
X[n]\xrightarrow{S_n f}Y[n]\xrightarrow{S_n g}Z[n]
  \xrightarrow{d_{1,n,X}^{-1}S_n h}X[n+1],\qquad n\in\mathbb Z,
$$

where $d_{1,n,X}$ is the component at $X$ of $d_{1,n}$.
For every object $W$, the representable functors $\mathcal C(W,-)$ and
$\mathcal C(-,W)$ ({prf:ref}`def-hom-functors`) each give a long exact
sequence of abelian groups ({prf:ref}`def-exact-sequence`).
The second functor reverses the arrows.
:::

:::{prf:proof}
We first prove exactness at the middle object $Y$ for both representable functors.
Rotation will then give exactness at the other objects, and shifts will give all degrees.
Bilinearity gives group homomorphisms, and
{prf:ref}`lem-successive-arrows-in-distinguished-triangles` gives the
inclusion of images in kernels for $X\to Y\to Z$ in both variances.

For $u\colon W\to Y$ with $gu=0$, extend the first square $(u,0)$ from
the rotated identity triangle

$$
W\to0\to SW\xrightarrow{-1_{SW}}SW
$$

to $Y\xrightarrow{g}Z\xrightarrow{h}SX\xrightarrow{-Sf}SY$.
The resulting $v\colon SW\to SX$ satisfies $(-Sf)v=-Su$.
Since $S$ is fully faithful by {prf:ref}`thm-equivalence-criterion`,
$v=Sw$ for some $w\colon W\to X$ and $fw=u$.

For $u\colon Y\to W$ with $uf=0$, use the triangle
$0\to W\xrightarrow{1_W}W\to S0$.
Its rotation is isomorphic to the identity triangle of $W$, since $S0$
is a zero object (its identity is $S(1_0)=S(0)=0$).
Thus the triangle is distinguished. Extend $(0,u)$ from the given
triangle to this one. The second square gives $v\colon Z\to W$ with $vg=u$.

Applying these two arguments to the first and second rotations gives
exactness also at $Z$ and $SX$ in

$$
X\to Y\to Z\to SX\xrightarrow{Sf}SY.
$$

We have dropped the minus sign from $-Sf$, which does not change any
kernel or image. Applying $S_n$ to these five objects and arrows
preserves the two exactness assertions for every $W$. Indeed,
$\mathcal C(W,S_n A)$ and $\mathcal C(S_n A,W)$ identify naturally with
$\mathcal C(S_{-n}W,A)$ and $\mathcal C(A,S_{-n}W)$, respectively, by applying
the fully faithful additive functor $S_{-n}$ and using $S_{-n}S_n\cong\mathrm{Id}$.
Naturality of $d_{1,n}$ identifies the last arrow with $S_{n+1}f$.
Varying $n$ covers every position.
:::

:::{prf:theorem} Isomorphisms of distinguished triangles
:label: thm-isomorphisms-of-distinguished-triangles

If two components of a morphism of distinguished triangles in a
pretriangulated category are isomorphisms, so is the third.
:::

:::{prf:proof}
Suppose first that $a$ and $b$ are isomorphisms in a morphism $(a,b,c)$.
For every $W$, apply $\mathcal C(W,-)$ to the map from
$X\to Y\to Z\to SX\to SY$ to its primed counterpart. The three
triangle squares and the shifted first square give a commutative diagram
with exact rows by {prf:ref}`thm-representable-exactness-for-triangles`.
The outer four vertical arrows are induced by $a$, $b$, $Sa$, and $Sb$,
so they are isomorphisms by {prf:ref}`prop-functors-preserve-isomorphisms`.
Since the category of abelian groups is abelian ({prf:ref}`ex-abelian-categories`,
item 1), the five lemma ({prf:ref}`thm-diagram-lemmas`) makes
$\mathcal C(W,c)$ bijective. Taking $W=Z'$ gives $r\colon Z'\to Z$ with
$cr=1_{Z'}$, and injectivity at $W=Z$ gives $rc=1_Z$.
Rotating once or twice puts any remaining component in the third position,
possibly shifted. If $Su$ is invertible, so is $u$ since $RSu$ is invertible
and $RS$ is naturally isomorphic to the identity.
:::

:::{prf:proposition} Comparison of distinguished completions
:label: prop-comparison-of-distinguished-completions

Let $T$ and $T'$ be distinguished triangles in a pretriangulated category,
with first arrows $f\colon X\to Y$ and $f'\colon X'\to Y'$. Any isomorphisms
$a\colon X\to X'$ and $b\colon Y\to Y'$ with $bf=f'a$ extend to an
isomorphism of the triangles.
:::

:::{prf:proof}
Extend the commuting square to $(a,b,c)$ by the last axiom of
{prf:ref}`def-pretriangulated-category`. By
{prf:ref}`thm-isomorphisms-of-distinguished-triangles`, $c$ is invertible.
Solving each square for the inverse vertical arrows shows that
$(a^{-1},b^{-1},c^{-1})$ is the inverse morphism.
:::

:::{prf:proposition} Split distinguished triangles
:label: prop-split-distinguished-triangles

In an additive pretriangulated category every distinguished triangle
$X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{0}SX$ is isomorphic,
by an isomorphism fixed on $X$ and $Z$, to

$$
X\xrightarrow{i_X}X\oplus Z\xrightarrow{p_Z}Z\xrightarrow{0}SX,
$$

where $i_X$ is the inclusion and $p_Z$ the projection.
Conversely, this biproduct triangle is distinguished for every $X,Z$.
:::

:::{prf:proof}
Identify $A[0]$ with $A$ via $e_A$. By
{prf:ref}`thm-representable-exactness-for-triangles`, applying
$\mathcal C(Z,-)$ gives a lift $s\colon Z\to Y$ of $1_Z$ through $g$,
since the connecting map is zero. Applying $\mathcal C(-,X)$ gives
$r\colon Y\to X$ with $rf=1_X$, since the arrow preceding $f$ is
also zero. Replace $r$ by $r-rsg$. Then $rf=1_X$ still holds by
{prf:ref}`lem-successive-arrows-in-distinguished-triangles`, and $rs=0$.
For $q=1_Y-fr-sg$ we have $gq=0$, so $q=ft$ by exactness for
$\mathcal C(Y,-)$. Thus $t=rq=0$. Hence $(f,s)\colon X\oplus Z\to Y$
and the map with components $r$ and $g$ are inverse to each other and identify the triangles.

Conversely, complete the zero map $Z\to SX$ to a distinguished triangle.
Apply twice the inverse rotation $\sigma$ of
{prf:ref}`prop-rotation-of-triangles`. Each inverse rotation preserves
distinguished triangles because its rotation recovers the original triangle
up to isomorphism. The result begins at $RSX$, has third object $Z$, and has
zero connecting map, since the original zero first arrow became the second
and then the third arrow up to isomorphism. Transport the first object to $X$
along $\eta_X^{-1}$. The first part identifies this distinguished triangle
with the desired biproduct triangle.
:::

:::{prf:definition} Triangulated category
:label: def-triangulated-category

A *triangulated category* is a pretriangulated category satisfying
the following *octahedron axiom*. For any $X\xrightarrow{f}Y\xrightarrow{g}Z$
and any three distinguished triangles

$$
\begin{aligned}
T_f&=\bigl(X\xrightarrow{f}Y\xrightarrow{p_f}C_f\xrightarrow{d_f}SX\bigr),\\
T_{gf}&=\bigl(X\xrightarrow{gf}Z\xrightarrow{p_{gf}}C_{gf}\xrightarrow{d_{gf}}SX\bigr),\\
T_g&=\bigl(Y\xrightarrow{g}Z\xrightarrow{p_g}C_g\xrightarrow{d_g}SY\bigr),
\end{aligned}
$$

there are arrows $a\colon C_f\to C_{gf}$ and $b\colon C_{gf}\to C_g$
for which the triangle of the three *cones*

$$
C_f\xrightarrow{a}C_{gf}\xrightarrow{b}C_g\xrightarrow{(S p_f)d_g}S C_f
$$

is distinguished and the triples

$$
(1_X,g,a)\colon T_f\to T_{gf},\qquad
(f,1_Z,b)\colon T_{gf}\to T_g
$$

are morphisms of triangles. Equivalently, the latter condition requires

$$
a p_f=p_{gf}g,\quad d_{gf}a=d_f,\quad
b p_{gf}=p_g,\quad d_g b=(Sf)d_{gf}.
$$

:::

:::{prf:example} The zero category
:label: ex-zero-triangulated-category

Consider the category with one object $0$ and only its identity arrow.
Its unique hom-set is the trivial abelian group, and $0$ is a zero object. Take all shifts and comparisons to be identities and declare the unique triangle distinguished.
The identity triangle completes the only arrow, its rotation is itself,
and the unique maps extend every square. For the octahedron the three
cones are all zero, the required maps are unique, and the triangle of cones
is again the identity triangle. Thus the example satisfies
{prf:ref}`def-triangulated-category`.
:::

% history

Illusie credits Verdier with introducing triangulated categories in his work on
derived categories and traces the axioms to stable homotopy theory. Verdier circulated
a summary of his results in 1963 and defended his thesis in 1967. The text published
in 1996 is the last version of his unfinished typescript
(Preface by Illusie, p. i of {cite}`Verdier1996`).

Verdier defines a triangulated category with a strict action of the integers
(Chapter II, Definition 1.1.1, pp. 93–94 of {cite}`Verdier1996`).
His general definition of a group action allows comparison isomorphisms for products
but takes the identity element to the identity functor
(Chapter I, (1.2.1.1)–(1.2.1.3) and Definition 1.2.2, pp. 19–20 of {cite}`Verdier1996`).
{prf:ref}`def-integer-shift-of-category` also allows a comparison isomorphism
for the shift by zero.

For triangulated categories Verdier proves exactness for both representable functors
and deduces the vanishing of successive composites, the isomorphism criterion for
morphisms of triangles, and uniqueness up to isomorphism of a distinguished completion
(Chapter II, Proposition 1.2.1 and Corollaries 1.2.2–1.2.4, pp. 97–98 of {cite}`Verdier1996`).
He also proves that a distinguished triangle splits if its connecting map vanishes
(Chapter II, Corollary 1.2.6, pp. 100–101 of {cite}`Verdier1996`).

The Stacks Project separates the octahedron axiom from the first three axioms and
proves these results for additive pretriangulated categories
(Definitions 13.3.2 and 13.3.5 and Lemmas 13.4.1–13.4.3, 13.4.7, and 13.4.11 of {cite}`StacksProject`).
This page uses its sign for rotation. We assume only preadditivity and a zero object
for the underlying category until the splitting result,
{prf:ref}`prop-split-distinguished-triangles`, where we use biproducts.

% formalisation-note

In Mathlib, Kim Morrison, Johan Commelin, Andrew Yang, and Joël Riou formalise shifts
in `Mathlib/CategoryTheory/Shift/Basic.lean`.
In `Mathlib/CategoryTheory/Triangulated`, Luke Kershaw defines triangles
and rotation in `Basic.lean` and `Rotate.lean`.
Kershaw and Riou develop the theory of distinguished triangles in
`Pretriangulated.lean`, deriving the existence of biproducts from the axioms.

In `HomologicalFunctor.lean`, Riou proves exactness in every degree for
homological functors. He treats both representable functors in
`Yoneda.lean`. For the contravariant functor the identification
$\mathcal C(A[n],W)\cong\mathcal C(A,W[-n])$ translates between the two
indexing conventions. His `Triangulated.lean` gives the octahedron axiom.
The links do not cover the example of the category with one object and one arrow.
