(sec-derived-categories)=
# Derived categories

The derived category of an abelian category arises from the category of complexes by making all
quasi-isomorphisms invertible. For example, the complex $\mathbb Z\xrightarrow{2}\mathbb Z$ of
abelian groups in the degrees $-1$ and $0$ and the group $\mathbb Z/2$ in degree $0$ are isomorphic
in the derived category, because the projection $\mathbb Z\to\mathbb Z/2$ defines a
quasi-isomorphism between them. They are not isomorphic in the homotopy category, since every
homomorphism $\mathbb Z/2\to\mathbb Z$ is zero.

This page contains the following statements.

- {prf:ref}`def-derived-category` introduces the derived category.
  {prf:ref}`thm-derived-category-and-homotopy-category` obtains it from the homotopy category and
  describes its morphisms by fractions, and {prf:ref}`prop-fractions-with-bounds` chooses the
  fractions for bounded complexes.
- {prf:ref}`thm-cohomology-in-the-derived-category` shows that the cohomology detects isomorphisms in
  the derived category.
- {prf:ref}`thm-derived-category-is-triangulated` shows that the derived category is triangulated, and
  {prf:ref}`thm-triangle-of-a-short-exact-sequence` assigns a distinguished triangle to every short
  exact sequence of complexes.
- {prf:ref}`thm-truncations-in-the-derived-category` treats the canonical truncations in the derived
  category.
- {prf:ref}`def-bounded-derived-categories` and {prf:ref}`thm-bounded-derived-categories` treat the
  bounded derived categories.
- {prf:ref}`thm-objects-in-the-derived-category` shows that an abelian category is a full subcategory
  of its derived category.
- {prf:ref}`thm-exact-functors-and-derived-categories` extends exact functors to derived categories.
- {prf:ref}`ex-derived-categories` describes the derived category if all short exact sequences split,
  and it contains a nonzero morphism that is zero on the cohomology.

Throughout, $\mathcal A$ is an abelian category ({prf:ref}`def-abelian-category`). The notation for
complexes is that of [](#sec-complexes-in-abelian-categories),
[](#sec-homotopy-category-of-complexes), and [](#sec-truncations-of-complexes). As on
[](#sec-localisation-of-categories), we work in a universe in which $\mathcal A$ is small. The
morphisms between two objects of the derived category form a set of this universe, which can be
larger than the sets of morphisms of $\mathcal A$.

## Definition and fractions

:::{prf:definition} Derived category
:label: def-derived-category

The *derived category* $\mathrm D(\mathcal A)$ is the localisation of the category
$\mathrm C(\mathcal A)$ of complexes in $\mathcal A$ at the class of quasi-isomorphisms. Its objects
are the complexes in $\mathcal A$. The *localisation functor*

$$
\gamma\colon\mathrm C(\mathcal A)\to\mathrm D(\mathcal A)
$$

is the identity on objects. It maps quasi-isomorphisms to isomorphisms, and every functor
$G\colon\mathrm C(\mathcal A)\to\mathcal D$ that maps quasi-isomorphisms to isomorphisms has a
unique factorisation $G=\overline G\gamma$.
:::

:::{prf:theorem} Derived category and homotopy category
:label: thm-derived-category-and-homotopy-category

The derived category is a localisation of the homotopy category by fractions.

1. The functor $\gamma$ has a unique factorisation through the quotient functor
   $\mathrm C(\mathcal A)\to\mathrm K(\mathcal A)$. The functor
   $\mathrm K(\mathcal A)\to\mathrm D(\mathcal A)$ that arises in this way is a localisation of
   $\mathrm K(\mathcal A)$ at the class of quasi-isomorphisms. We denote it by $\gamma$ as well.
2. The class of quasi-isomorphisms in $\mathrm K(\mathcal A)$ admits a left and a right calculus of
   fractions.
3. Let $X$ and $Y$ be complexes in $\mathcal A$. Every morphism $\varphi\colon X\to Y$ of
   $\mathrm D(\mathcal A)$ is of the form $\varphi=\gamma(f)\gamma(s)^{-1}$ with a quasi-isomorphism
   $s\colon X'\to X$ and a morphism $f\colon X'\to Y$ of complexes. It is also of the form
   $\varphi=\gamma(t)^{-1}\gamma(g)$ with a morphism $g\colon X\to Y'$ and a quasi-isomorphism
   $t\colon Y\to Y'$ of complexes.
4. For two morphisms $f,g\colon X\to Y$ of complexes the following conditions are equivalent:
   $\gamma(f)=\gamma(g)$; there is a quasi-isomorphism $s\colon X'\to X$ with $fs\simeq gs$; there is a
   quasi-isomorphism $t\colon Y\to Y'$ with $tf\simeq tg$.
5. The functor $X\mapsto X^{\mathrm{op}}$ of {prf:ref}`prop-opposite-complexes` induces an isomorphism
   of categories $\mathrm D(\mathcal A)^{\mathrm{op}}\to\mathrm D(\mathcal A^{\mathrm{op}})$ that is
   compatible with the localisation functors.
:::

:::{prf:proof}
(1) Homotopy equivalences are quasi-isomorphisms by {prf:ref}`prop-homotopies-of-complexes`(3). So
$\gamma$ inverts them, and by {prf:ref}`thm-localisation-at-homotopy-equivalences`(3) and
{prf:ref}`thm-homotopy-category-of-complexes`(2) it factors, in a unique way, through
$\mathrm K(\mathcal A)$. Let $G$ be a functor on $\mathrm K(\mathcal A)$ that inverts the
quasi-isomorphisms. Its composite with the quotient functor has a unique factorisation through
$\mathrm D(\mathcal A)$. The quotient functor is the identity on objects and surjective on
morphisms. So $G$ itself has a unique factorisation through $\mathrm D(\mathcal A)$. By this
universal property the category $\mathrm D(\mathcal A)$ is isomorphic to the localisation of the
category $\mathrm K(\mathcal A)$ that {prf:ref}`thm-existence-of-categorical-localisation`
constructs.

(2) Identities are quasi-isomorphisms, and the class is closed under composition. We prove the two
axioms of a left calculus in {prf:ref}`def-calculus-of-fractions`. Let $s\colon Y\to A$ be a
quasi-isomorphism and $g\colon Y\to B$ a morphism of $\mathrm K(\mathcal A)$. The morphism
$Y\to A\oplus B$ with the components $s$ and $-g$ is the first one of a distinguished triangle
$Y\to A\oplus B\to P\to Y[1]$. Let $a\colon A\to P$ and $b\colon B\to P$ be the components of the
second one. Then $as-bg=0$. The homomorphism $H^n(Y)\to H^n(A)\oplus H^n(B)$ is a monomorphism for
every $n$, since its first component $H^n(s)$ is an isomorphism. So the exact sequence of
{prf:ref}`thm-cohomology-of-cones`(1) consists of the short exact sequences

$$
0\to H^n(Y)\to H^n(A)\oplus H^n(B)\to H^n(P)\to0.
$$

Since $H^n(s)$ is an isomorphism, so is $H^n(b)\colon H^n(B)\to H^n(P)$. Hence $b$ is a
quasi-isomorphism.

Let $u,v\colon A\to B$ be morphisms and $s\colon Y\to A$ a quasi-isomorphism with $us=vs$. We extend
$s$ to a distinguished triangle $Y\xrightarrow{s}A\xrightarrow{j}C\to Y[1]$. The complex $C$ is
acyclic. Since $(u-v)s=0$, there is a morphism $w\colon C\to B$ with $u-v=wj$ by
{prf:ref}`thm-representable-exactness-for-triangles`. We extend $w$ to a distinguished triangle
$C\xrightarrow{w}B\xrightarrow{t}P\to C[1]$. Since $C$ is acyclic, $t$ is a quasi-isomorphism, and
$tu-tv=twj=0$.

By rotation, every morphism is also the second one of a distinguished triangle. So the dual
arguments prove the right calculus: in the first one we use a distinguished triangle
$P\to A\oplus B\to Y\to P[1]$ for a morphism $A\oplus B\to Y$, and in the second one the triangles
$C\to B\xrightarrow{s}Y\to C[1]$ and $P\xrightarrow{t}A\to C\to P[1]$.

(3) and (4) These are {prf:ref}`thm-normal-forms-in-categorical-localisation` and
{prf:ref}`cor-categorical-localisation-equality`. Every morphism of $\mathrm K(\mathcal A)$ is the
class of a morphism of complexes.

(5) The universal property of $\gamma$ for functors to the opposites of categories shows that
$\gamma^{\mathrm{op}}\colon\mathrm C(\mathcal A)^{\mathrm{op}}\to\mathrm D(\mathcal A)^{\mathrm{op}}$
is the localisation at the class of quasi-isomorphisms. The isomorphism of categories
$\mathrm C(\mathcal A)^{\mathrm{op}}\to\mathrm C(\mathcal A^{\mathrm{op}})$ maps this class onto the
class of quasi-isomorphisms by {prf:ref}`prop-opposite-complexes`. So it induces an isomorphism of
the localisations.
:::

For complexes with zero objects on one side, the complex in the middle of a fraction can be chosen
in the same way.

:::{prf:proposition} Fractions of bounded complexes
:label: prop-fractions-with-bounds

Let $\varphi\colon X\to Y$ be a morphism of $\mathrm D(\mathcal A)$, and let $a$ and $b$ be
integers.

1. If $X^k=0$ for all $k>b$, then $\varphi=\gamma(f)\gamma(s)^{-1}$ with a quasi-isomorphism
   $s\colon X'\to X$ and a morphism $f\colon X'\to Y$ of complexes such that $X'^k=0$ for all $k>b$. If
   moreover $X^k=0$ and $Y^k=0$ for all $k<a$, then one can choose $X'$ with $X'^k=0$ for all $k<a$ and
   all $k>b$.
2. If $Y^k=0$ for all $k<a$, then $\varphi=\gamma(t)^{-1}\gamma(g)$ with a quasi-isomorphism
   $t\colon Y\to Y'$ and a morphism $g\colon X\to Y'$ of complexes such that $Y'^k=0$ for all $k<a$. If
   moreover $X^k=0$ and $Y^k=0$ for all $k>b$, then one can choose $Y'$ with $Y'^k=0$ for all $k<a$ and
   all $k>b$.
:::

:::{prf:proof}
(1) Let $\varphi=\gamma(f)\gamma(s)^{-1}$ with $s\colon X'\to X$ and $f\colon X'\to Y$ as in
{prf:ref}`thm-derived-category-and-homotopy-category`(3). Since $H^k(X')\cong H^k(X)=0$ for all
$k>b$, the morphism $\iota_b\colon\tau^{\le b}X'\to X'$ is a quasi-isomorphism by
{prf:ref}`thm-cohomology-of-truncations`(2). So $\varphi=\gamma(f\iota_b)\gamma(s\iota_b)^{-1}$, and
we may replace $X'$ by $\tau^{\le b}X'$. Now let $X^k=0$ and $Y^k=0$ for all $k<a$. Then $H^k(X')=0$
for all $k<a$, and $\pi_a\colon X'\to\tau^{\ge a}X'$ is a quasi-isomorphism. By
{prf:ref}`thm-universal-property-of-truncations`(2) there are morphisms $s'$ and $f'$ with
$s=s'\pi_a$ and $f=f'\pi_a$. The morphism $s'$ is a quasi-isomorphism, and
$\varphi=\gamma(f')\gamma(\pi_a)\gamma(\pi_a)^{-1}\gamma(s')^{-1}=\gamma(f')\gamma(s')^{-1}$. The
complex $\tau^{\ge a}X'$ is zero in the degrees $k<a$ and $k>b$.

(2) The proof is the same with the two truncations exchanged.
:::

:::{prf:theorem} Cohomology in the derived category
:label: thm-cohomology-in-the-derived-category

The cohomology has the following properties in the derived category.

1. For every integer $n$ there is a unique functor $H^n\colon\mathrm D(\mathcal A)\to\mathcal A$ whose
   composite with $\gamma$ is the cohomology functor $H^n\colon\mathrm C(\mathcal A)\to\mathcal A$.
2. A morphism $\varphi$ of $\mathrm D(\mathcal A)$ is an isomorphism if and only if $H^n(\varphi)$ is
   an isomorphism for all $n$. In particular, a morphism $f$ of complexes is a quasi-isomorphism if and
   only if $\gamma(f)$ is an isomorphism.
3. A complex is a zero object of $\mathrm D(\mathcal A)$ if and only if it is acyclic.
:::

:::{prf:proof}
(1) This is the universal property of $\gamma$, since $H^n$ maps quasi-isomorphisms to isomorphisms.

(2) By {prf:ref}`thm-derived-category-and-homotopy-category`(3) we have
$\varphi=\gamma(f)\gamma(s)^{-1}$ with a quasi-isomorphism $s$. Then
$H^n(\varphi)=H^n(f)H^n(s)^{-1}$. If this is an isomorphism for all $n$, then $f$ is a
quasi-isomorphism, and $\varphi$ is an isomorphism. The converse is clear.

(3) The complex $0$ is a zero object of $\mathrm D(\mathcal A)$: by
{prf:ref}`thm-derived-category-and-homotopy-category`(3) a morphism $0\to Y$ is of the form
$\gamma(t)^{-1}\gamma(g)$ with $g\colon0\to Y'$ and $t\colon Y\to Y'$, and it is equal to the image
of the morphism $0\to Y$ of complexes, whose composite with $t$ is $g$. In the same way there is
only one morphism $X\to0$. So $X$ is a zero object if and only if $\gamma(X\to0)$ is an isomorphism,
which by (2) means that $X$ is acyclic.
:::

## The triangulated structure

:::{prf:theorem} The derived category is triangulated
:label: thm-derived-category-is-triangulated

The derived category has the following structure.

1. The category $\mathrm D(\mathcal A)$ has a unique structure of an additive category for which
   $\gamma$ is an additive functor. The shifts of complexes induce additive functors $X\mapsto X[k]$ on
   $\mathrm D(\mathcal A)$, which form an integer shift.
2. Call a triangle in $\mathrm D(\mathcal A)$ *distinguished* if it is isomorphic in
   $\mathrm D(\mathcal A)$ to the image under $\gamma$ of the triangle $T(f)$ of the cone of a morphism
   $f$ of complexes. With these triangles $\mathrm D(\mathcal A)$ is a triangulated category, and
   $\gamma\colon\mathrm K(\mathcal A)\to\mathrm D(\mathcal A)$ maps distinguished triangles to
   distinguished triangles.
3. For every distinguished triangle $X\xrightarrow{\varphi}Y\xrightarrow{\psi}Z\xrightarrow{\chi}X[1]$
   in $\mathrm D(\mathcal A)$ the sequence of the morphisms $H^n(\varphi)$, $H^n(\psi)$, and
   $H^n(\chi)$,

   $$
   \cdots\to H^n(X)\to H^n(Y)\to H^n(Z)\to H^{n+1}(X)\to H^{n+1}(Y)\to\cdots,
   $$

   is exact.
:::

:::{prf:proof}
In this proof all morphisms of complexes are regarded as morphisms of $\mathrm K(\mathcal A)$, and
quasi-isomorphisms are written with the letters $r$, $s$, and $t$.

(1) Two morphisms $\varphi,\psi\colon X\to Y$ of $\mathrm D(\mathcal A)$ have a common denominator:
if $\varphi=\gamma(f)\gamma(s)^{-1}$ and $\psi=\gamma(g)\gamma(t)^{-1}$, the right calculus gives a
quasi-isomorphism $a$ and a morphism $b$ with $r=sa=tb$. Then $r$ is a quasi-isomorphism,
$\varphi=\gamma(fa)\gamma(r)^{-1}$, and $\psi=\gamma(gb)\gamma(r)^{-1}$. For
$\varphi=\gamma(f)\gamma(s)^{-1}$ and $\psi=\gamma(g)\gamma(s)^{-1}$ we define
$\varphi+\psi=\gamma(f+g)\gamma(s)^{-1}$. An additive structure for which $\gamma$ is additive must
satisfy this equation, so it is unique.

The sum does not depend on the choice of the fractions. Let also $\varphi=\gamma(f')\gamma(s')^{-1}$
and $\psi=\gamma(g')\gamma(s')^{-1}$. As before there are morphisms $a$ and $a'$ such that $sa=s'a'$
is a quasi-isomorphism $r$. Then $\gamma(fa)=\varphi\gamma(r)=\gamma(f'a')$ and
$\gamma(ga)=\gamma(g'a')$. By {prf:ref}`thm-derived-category-and-homotopy-category`(4), applied
twice, there is a quasi-isomorphism $t$ with $fat=f'a't$ and $gat=g'a't$. Hence

$$
\begin{aligned}
\gamma(f+g)\gamma(s)^{-1}&=\gamma((f+g)at)\gamma(rt)^{-1}\\
&=\gamma((f'+g')a't)\gamma(rt)^{-1}=\gamma(f'+g')\gamma(s')^{-1}.
\end{aligned}
$$

The axioms of an abelian group follow from those for $\mathrm{Hom}_{\mathrm K(\mathcal A)}(X',Y)$,
since three morphisms have a common denominator as well. Composition with $\gamma(h)$ on the left
and with $\gamma(t)^{-1}$ on the right is additive by definition. For $h\colon W\to X$ and
$s\colon X'\to X$ the right calculus gives $h'$ and $s'$ with $sh'=hs'$, so
$\gamma(f)\gamma(s)^{-1}\gamma(h)=\gamma(fh')\gamma(s')^{-1}$ is additive in $f$. Composition with
$\gamma(t)^{-1}$ on the left is the inverse of an additive bijection. So the composition is
biadditive. An additive functor preserves zero objects and biproducts. Since $\gamma$ is the
identity on objects, $\mathrm D(\mathcal A)$ is additive.

The shifts map quasi-isomorphisms to quasi-isomorphisms by {prf:ref}`prop-shift-of-complexes`(2). So
they induce functors on $\mathrm D(\mathcal A)$ with $X[0]=X$ and $X[k][l]=X[k+l]$. They are
additive, because the shifts of $\mathrm K(\mathcal A)$ are additive.

(2) Every distinguished triangle of $\mathrm K(\mathcal A)$ is isomorphic to some $T(f)$, so its
image is distinguished. We verify the axioms of {prf:ref}`def-pretriangulated-category`. The class
of distinguished triangles is closed under isomorphisms by definition, and it contains the triangle
of an identity. A morphism $\varphi=\gamma(f)\gamma(s)^{-1}\colon X\to Y$ with $s\colon X'\to X$ is
isomorphic to $\gamma(f)$ by $\gamma(s)$ and $1_Y$. So it is the first morphism of a triangle that
is isomorphic to the image of $T(f)$. The rotation of the image of a triangle is the image of its
rotation. So the rotation of a distinguished triangle is distinguished. Conversely, let the rotation
of a triangle $T$ be distinguished. It is isomorphic to the image of a distinguished triangle of
$\mathrm K(\mathcal A)$, which is isomorphic to the rotation of a distinguished triangle $T_1$ of
$\mathrm K(\mathcal A)$. Since rotation is an autoequivalence of the category of triangles
({prf:ref}`prop-rotation-of-triangles`), $T$ is isomorphic to the image of $T_1$.

For the third axiom it suffices to consider the images of distinguished triangles $T$ and $T'$ of
$\mathrm K(\mathcal A)$. Let $f\colon X\to Y$ and $f'\colon X'\to Y'$ be their first morphisms, and
let $\alpha\colon X\to X'$ and $\beta\colon Y\to Y'$ be morphisms of $\mathrm D(\mathcal A)$ with
$\beta\gamma(f)=\gamma(f')\alpha$. We claim that there are morphisms

$$
\begin{gathered}
f_1\colon X_1\to Y_1,\quad a\colon X\to X_1,\quad b\colon Y\to Y_1,\quad s\colon X'\to X_1,\quad t\colon Y'\to Y_1,\\
bf=f_1a,\quad tf'=f_1s,\quad\alpha=\gamma(s)^{-1}\gamma(a),\quad\beta=\gamma(t)^{-1}\gamma(b)
\end{gathered}
$$

in $\mathrm K(\mathcal A)$ with quasi-isomorphisms $s$ and $t$. To see this, write
$\alpha=\gamma(s)^{-1}\gamma(a)$. By the left calculus there are a morphism $f_1$ and a
quasi-isomorphism $t$ with $f_1s=tf'$. If we compose $f_1$ and $t$ with a suitable
quasi-isomorphism, then moreover $\gamma(t)\beta=\gamma(b)$ for a morphism $b$. Then

$$
\gamma(bf)=\gamma(t)\beta\gamma(f)=\gamma(t)\gamma(f')\alpha=\gamma(f_1)\gamma(s)\alpha=\gamma(f_1a).
$$

So there is a quasi-isomorphism $r$ with $rbf=rf_1a$, and we replace $b$, $f_1$, and $t$ by $rb$,
$rf_1$, and $rt$. This proves the claim. Now let $T_1$ be a distinguished triangle of
$\mathrm K(\mathcal A)$ with the first morphism $f_1$. In $\mathrm K(\mathcal A)$ there are
morphisms of triangles $(a,b,c)\colon T\to T_1$ and $(s,t,r)\colon T'\to T_1$. By
{prf:ref}`thm-acyclic-complexes-in-the-homotopy-category`(3) the morphism $r$ is a
quasi-isomorphism. So $(\alpha,\beta,\gamma(r)^{-1}\gamma(c))$ is a morphism of triangles in
$\mathrm D(\mathcal A)$ from the image of $T$ to the image of $T'$.

It remains to prove the octahedron axiom for morphisms $\varphi\colon X\to Y$ and
$\psi\colon Y\to Z$. By {prf:ref}`prop-comparison-of-distinguished-completions`, which holds in
every pretriangulated category, it does not matter which distinguished triangles we take for
$\varphi$, $\psi$, and $\psi\varphi$. The axiom is also invariant under isomorphisms of the pair
$(\varphi,\psi)$. Let $\varphi=\gamma(s)^{-1}\gamma(f)$ with $f\colon X\to Y_1$ and
$s\colon Y\to Y_1$, and let $\psi\gamma(s)^{-1}=\gamma(t)^{-1}\gamma(g)$ with $g\colon Y_1\to Z_1$
and $t\colon Z\to Z_1$. Then $1_X$, $\gamma(s)$, and $\gamma(t)$ form an isomorphism from
$(\varphi,\psi)$ to $(\gamma(f),\gamma(g))$. For the latter pair the axiom follows from the
octahedron axiom for $f$ and $g$ in $\mathrm K(\mathcal A)$
({prf:ref}`thm-homotopy-category-is-triangulated`).

(3) The triangle is isomorphic to the image of a distinguished triangle of $\mathrm K(\mathcal A)$.
So the assertion is {prf:ref}`thm-cohomology-of-cones`(1).
:::

A short exact sequence of complexes need not be part of a distinguished triangle in
$\mathrm K(\mathcal A)$. In the derived category it always is.

:::{prf:theorem} Triangle of a short exact sequence
:label: thm-triangle-of-a-short-exact-sequence

Let $0\to X\xrightarrow{f}Y\xrightarrow{g}Z\to0$ be an exact sequence of complexes in $\mathcal A$.
The morphism of complexes $q\colon\mathrm{Cone}(f)\to Z$ with $q(x,y)=gy$ is a quasi-isomorphism.
Let

$$
\delta=\gamma(-p_f)\gamma(q)^{-1}\colon Z\to X[1]
$$

in $\mathrm D(\mathcal A)$. It is called the *connecting morphism* of the exact sequence.

1. The triangle $X\xrightarrow{\gamma(f)}Y\xrightarrow{\gamma(g)}Z\xrightarrow{\delta}X[1]$ is
   distinguished in $\mathrm D(\mathcal A)$, and $H^n(\delta)\colon H^n(Z)\to H^{n+1}(X)$ is the
   connecting morphism of the long exact cohomology sequence.
2. A morphism $(u,v,w)$ from this exact sequence to an exact sequence $0\to X'\to Y'\to Z'\to0$ with
   the connecting morphism $\delta'$ satisfies $\gamma(u[1])\delta=\delta'\gamma(w)$. So it defines a
   morphism of the distinguished triangles.
3. If the sequence is degreewise split with the connecting morphism $\partial\colon Z\to X[1]$ of
   complexes, then $\delta=\gamma(\partial)$.
4. For an exact sequence $0\to A\to B\to C\to0$ in $\mathcal A$ we obtain a distinguished triangle
   $A[0]\to B[0]\to C[0]\xrightarrow{\delta}A[1]$. In this case $H^n(\delta)=0$ for all $n$, and
   $\delta=0$ if and only if the exact sequence splits.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-cohomology-of-cones`(2) the morphism $q$ is a quasi-isomorphism, and the
composite of the connecting morphism $H^n(Z)\to H^{n+1}(X)$ with $H^n(q)$ is $H^n(-p_f)$. So this
connecting morphism is $H^n(\delta)$. We have $qi_f=g$. Hence $(1_X,1_Y,\gamma(q))$ is an
isomorphism from the image of the triangle $T(f)$ to the triangle in (1).

(2) Let $c\colon\mathrm{Cone}(f)\to\mathrm{Cone}(f')$ be the morphism with $c(x,y)=(ux,vy)$ of
{prf:ref}`prop-morphisms-of-cones`(1). Then $q'c=wq$ and $p_{f'}c=u[1]p_f$. Hence

$$
\delta'\gamma(w)\gamma(q)=\delta'\gamma(q')\gamma(c)=\gamma(-p_{f'}c)=\gamma(u[1])\gamma(-p_f)=\gamma(u[1])\delta\gamma(q),
$$

and $\gamma(q)$ is an isomorphism.

(3) Let $s$ and $r$ be the splittings, so that $\partial=rds$, $rf=1$, and $fr+sg=1$. Then
$\partial q(x,y)=rdsgy=rd(1-fr)y=rdy-dry$. The family $h(x,y)=ry$ of morphisms from
$\mathrm{Cone}(f)^n$ to $X[1]^{n-1}=X^n$ satisfies

$$
(dh+hd)(x,y)=-dry+r(fx+dy)=x+rdy-dry=(p_f+\partial q)(x,y),
$$

where the differential of $X[1]$ is $-d$. So $\partial q\simeq-p_f$, and
$\gamma(\partial)=\gamma(-p_f)\gamma(q)^{-1}=\delta$.

(4) The cohomology of $C[0]$ is concentrated in degree $0$ and that of $A[1]$ in degree $-1$. So
$H^n(\delta)=0$ for all $n$. If the sequence splits, then the sequence of complexes is degreewise
split with $\partial=0$, since all differentials are zero, and $\delta=0$ by (3). Let $\delta=0$. By
{prf:ref}`prop-split-distinguished-triangles` there is a morphism $\sigma\colon C[0]\to B[0]$ of
$\mathrm D(\mathcal A)$ whose composite with $B[0]\to C[0]$ is the identity. Then
$H^0(\sigma)\colon C\to B$ is a section of $B\to C$, and the sequence splits.
:::

## Truncations and bounded complexes

:::{prf:theorem} Truncations in the derived category
:label: thm-truncations-in-the-derived-category

Let $n$ be an integer.

1. The canonical truncations induce functors $\tau^{\le n}$ and $\tau^{\ge n}$ from
   $\mathrm D(\mathcal A)$ to itself, and the morphisms $\iota_n$ and $\pi_n$ are natural in
   $\mathrm D(\mathcal A)$.
2. Let $W$ and $X$ be objects of $\mathrm D(\mathcal A)$ with $H^k(W)=0$ for all $k>n$ and $H^k(X)=0$
   for all $k\le n$. Then $\mathrm{Hom}_{\mathrm D(\mathcal A)}(W,X)=0$.
3. For every object $X$ of $\mathrm D(\mathcal A)$ there are distinguished triangles

   $$
   \begin{gathered}
   \tau^{\le n}X\xrightarrow{\;\iota_n\;}X\xrightarrow{\;\pi_{n+1}\;}\tau^{\ge n+1}X\to(\tau^{\le n}X)[1],\\
   \tau^{\le n-1}X\to\tau^{\le n}X\to H^n(X)[-n]\to(\tau^{\le n-1}X)[1],
   \end{gathered}
   $$

   and the third morphism of the first triangle is uniquely determined by $\iota_n$ and $\pi_{n+1}$.
4. If $H^k(W)=0$ for all $k>n$, then the composition with $\iota_n$ is a bijection from
   $\mathrm{Hom}_{\mathrm D(\mathcal A)}(W,\tau^{\le n}X)$ to
   $\mathrm{Hom}_{\mathrm D(\mathcal A)}(W,X)$. If $H^k(Y)=0$ for all $k<n$, then the composition with
   $\pi_n$ is a bijection from $\mathrm{Hom}_{\mathrm D(\mathcal A)}(\tau^{\ge n}X,Y)$ to
   $\mathrm{Hom}_{\mathrm D(\mathcal A)}(X,Y)$. So $\tau^{\le n}$ is right adjoint to the inclusion of
   the full subcategory of the objects $W$, and $\tau^{\ge n}$ is left adjoint to the inclusion of the
   full subcategory of the objects $Y$.
:::

:::{prf:proof}
(1) The truncations map quasi-isomorphisms to quasi-isomorphisms by
{prf:ref}`thm-cohomology-of-truncations`(3). So the composites $\gamma\tau^{\le n}$ and
$\gamma\tau^{\ge n}$ factor through $\mathrm D(\mathcal A)$. The naturality for morphisms
$\gamma(f)$ of $\mathrm D(\mathcal A)$ implies the one for $\gamma(s)^{-1}$, and hence for all
morphisms.

(2) By {prf:ref}`thm-cohomology-of-truncations`(2) the morphisms $\iota_n\colon\tau^{\le n}W\to W$
and $\pi_{n+1}\colon X\to\tau^{\ge n+1}X$ are isomorphisms in $\mathrm D(\mathcal A)$. So we may
assume that $W^k=0$ for all $k>n$ and $X^k=0$ for all $k\le n$. By
{prf:ref}`prop-fractions-with-bounds`(1) every morphism $W\to X$ of $\mathrm D(\mathcal A)$ is of
the form $\gamma(f)\gamma(s)^{-1}$ with a morphism $f\colon W'\to X$ of complexes such that $W'^k=0$
for all $k>n$. In each degree $W'$ or $X$ is zero. So $f=0$.

(3) By {prf:ref}`prop-exact-sequences-of-truncations`(1) the morphism $\pi_{n+1}$ is the composite
of the projection $X\to X/\tau^{\le n}X$ and a quasi-isomorphism. So the first triangle arises from
the triangle of the exact sequence

$$
0\to\tau^{\le n}X\to X\to X/\tau^{\le n}X\to0
$$

in {prf:ref}`thm-triangle-of-a-short-exact-sequence`. In the same way the second triangle arises
from the inclusion of $\tau^{\le n-1}X$ in $\tau^{\le n}X$ by part (2) of the same proposition. Let
$\chi$ and $\chi'$ be two morphisms that make the first triangle distinguished. There is a morphism
$(1,1,c)$ from the triangle with $\chi$ to the triangle with $\chi'$. Then $(c-1)\pi_{n+1}=0$, so
$c-1$ factors through $\chi\colon\tau^{\ge n+1}X\to(\tau^{\le n}X)[1]$ by
{prf:ref}`thm-representable-exactness-for-triangles`. The cohomology of $(\tau^{\le n}X)[1]$ is zero
in the degrees $k>n-1$. So every morphism from it to $\tau^{\ge n+1}X$ is zero by (2), and $c=1$.
Hence $\chi=\chi'$.

(4) By {prf:ref}`thm-representable-exactness-for-triangles` the first triangle of (3) gives an exact
sequence

$$
\begin{aligned}
\mathrm{Hom}(W,(\tau^{\ge n+1}X)[-1])&\to\mathrm{Hom}(W,\tau^{\le n}X)\to\mathrm{Hom}(W,X)\\
&\to\mathrm{Hom}(W,\tau^{\ge n+1}X)
\end{aligned}
$$

of groups of morphisms in $\mathrm D(\mathcal A)$. The complexes $\tau^{\ge n+1}X$ and
$(\tau^{\ge n+1}X)[-1]$ have no cohomology in the degrees $k\le n$. So the first and the last group
are zero by (2). The second assertion follows in the same way from the triangle for $n-1$ and the
exact sequence

$$
\begin{aligned}
\mathrm{Hom}((\tau^{\le n-1}X)[1],Y)&\to\mathrm{Hom}(\tau^{\ge n}X,Y)\to\mathrm{Hom}(X,Y)\\
&\to\mathrm{Hom}(\tau^{\le n-1}X,Y).
\end{aligned}
$$

The bijections are natural, and they form the adjunctions.
:::

By (2) and (3), the objects $X$ with $H^k(X)=0$ for all $k>0$ and the objects $X$ with $H^k(X)=0$
for all $k<0$ form a pair of full subcategories of $\mathrm D(\mathcal A)$ that is called the
*canonical t-structure*.

:::{prf:definition} Bounded derived categories
:label: def-bounded-derived-categories

The full subcategories $\mathrm D^+(\mathcal A)$, $\mathrm D^-(\mathcal A)$, and
$\mathrm D^b(\mathcal A)$ of $\mathrm D(\mathcal A)$ consist of the complexes $X$ for which there is
an integer $n$ with $H^k(X)=0$ for all $k<n$, for all $k>n$, and for all $k$ with $|k|>n$,
respectively.
:::

:::{prf:theorem} Bounded derived categories as localisations
:label: thm-bounded-derived-categories

Let $*$ be one of the symbols $+$, $-$, and $b$.

1. The category $\mathrm D^*(\mathcal A)$ is closed under shifts and isomorphisms in
   $\mathrm D(\mathcal A)$. If two objects of a distinguished triangle of $\mathrm D(\mathcal A)$
   belong to $\mathrm D^*(\mathcal A)$, then so does the third one. So $\mathrm D^*(\mathcal A)$ is a
   triangulated category with the distinguished triangles of $\mathrm D(\mathcal A)$ whose objects
   belong to it.
2. Every object of $\mathrm D^*(\mathcal A)$ is isomorphic in $\mathrm D(\mathcal A)$ to a complex in
   $\mathrm C^*(\mathcal A)$.
3. The functors $\mathrm C^*(\mathcal A)\to\mathrm D^*(\mathcal A)$ and
   $\mathrm K^*(\mathcal A)\to\mathrm D^*(\mathcal A)$ that are induced by $\gamma$ are localisations
   at the classes of quasi-isomorphisms of $\mathrm C^*(\mathcal A)$ and $\mathrm K^*(\mathcal A)$.
:::

:::{prf:proof}
(1) The first assertion follows from $H^k(X[m])=H^{k+m}(X)$, and the second one from the long exact
sequence of {prf:ref}`thm-derived-category-is-triangulated`(3). So the axioms of a triangulated
category hold in $\mathrm D^*(\mathcal A)$ because they hold in $\mathrm D(\mathcal A)$.

(2) If $H^k(X)=0$ for all $k<n$, then $\pi_n\colon X\to\tau^{\ge n}X$ is a quasi-isomorphism to a
complex that is bounded below. If $H^k(X)=0$ for all $k>n$, then $\iota_n\colon\tau^{\le n}X\to X$
is a quasi-isomorphism from a complex that is bounded above. For $*=b$ we use
{prf:ref}`thm-complexes-with-bounded-cohomology`.

(3) The category $\mathrm K^*(\mathcal A)$ contains the cones of its morphisms by
{prf:ref}`thm-bounded-homotopy-categories`. So the proof of
{prf:ref}`thm-derived-category-and-homotopy-category`(2) applies to it, and its quasi-isomorphisms
admit a left and a right calculus of fractions. Let
$\gamma_*\colon\mathrm K^*(\mathcal A)\to\mathcal L^*$ be the localisation at them, and let
$E\colon\mathcal L^*\to\mathrm D^*(\mathcal A)$ be the functor with $E\gamma_*=\gamma$. By (2) it is
essentially surjective.

Let $*=+$, and let $X$ and $Y$ be bounded below. A morphism $X\to Y$ of $\mathrm D(\mathcal A)$ is
$\gamma(t)^{-1}\gamma(g)$ with a quasi-isomorphism $t\colon Y\to Y'$. There is an integer $n$ with
$H^k(Y')\cong H^k(Y)=0$ for all $k<n$. So $\pi_n\colon Y'\to\tau^{\ge n}Y'$ is a quasi-isomorphism,
and the morphism is $\gamma(\pi_nt)^{-1}\gamma(\pi_ng)$, where $\tau^{\ge n}Y'$ is bounded below.
This shows that $E$ is full. Two morphisms $X\to Y$ of $\mathcal L^+$ have, as fractions, a common
denominator. So $E$ is faithful if $\gamma(f)=\gamma(g)$ implies $\gamma_+(f)=\gamma_+(g)$ for
morphisms $f,g\colon X\to Y'$ of $\mathrm K^+(\mathcal A)$. Let $t\colon Y'\to Y''$ be a
quasi-isomorphism of $\mathrm K(\mathcal A)$ with $tf=tg$. As before there is a quasi-isomorphism
$\pi_n\colon Y''\to\tau^{\ge n}Y''$ to a complex that is bounded below. Since $\pi_ntf=\pi_ntg$, we
have $\gamma_+(f)=\gamma_+(g)$. So $E$ is an equivalence.

For $*=-$ the same argument applies to the fractions $\gamma(f)\gamma(s)^{-1}$ and the morphisms
$\iota_n$. For $*=b$ we compare $\mathcal L^b$ with $\mathcal L^+$. Let $X$ and $Y$ be bounded. A
morphism $X\to Y$ of $\mathcal L^+$ is a fraction $\gamma_+(f)\gamma_+(s)^{-1}$ with a
quasi-isomorphism $s\colon X'\to X$ of $\mathrm K^+(\mathcal A)$. There is an integer $n$ such that
$\iota_n\colon\tau^{\le n}X'\to X'$ is a quasi-isomorphism, and $\tau^{\le n}X'$ is bounded. As
above this shows that $\mathcal L^b\to\mathcal L^+$ is full and faithful. Hence
$\mathcal L^b\to\mathrm D(\mathcal A)$ is fully faithful, and by (2) its image consists of the
objects of $\mathrm D^b(\mathcal A)$ up to isomorphism.

The functor $\mathrm C^*(\mathcal A)\to\mathrm K^*(\mathcal A)$ is a localisation at the homotopy
equivalences by {prf:ref}`thm-bounded-homotopy-categories`(3), and these are quasi-isomorphisms. So
its composite with $\gamma_*$ is a localisation of $\mathrm C^*(\mathcal A)$ at the
quasi-isomorphisms.
:::

## Objects of the abelian category and exact functors

:::{prf:theorem} Objects of an abelian category in its derived category
:label: thm-objects-in-the-derived-category

Complexes with cohomology in one degree are described by objects of $\mathcal A$ in the following
sense.

1. Let $n$ be an integer, and let $X$ and $Y$ be objects of $\mathrm D(\mathcal A)$ with $H^k(X)=0$ for
   all $k>n$ and $H^k(Y)=0$ for all $k<n$. The map

   $$
   H^n\colon\mathrm{Hom}_{\mathrm D(\mathcal A)}(X,Y)\to\mathrm{Hom}_{\mathcal A}(H^n(X),H^n(Y))
   $$

   is bijective.
2. The functor $\mathcal A\to\mathrm D(\mathcal A)$, $A\mapsto A[0]$, is fully faithful. It is an
   equivalence from $\mathcal A$ to the full subcategory of the objects $X$ of $\mathrm D(\mathcal A)$
   with $H^k(X)=0$ for all $k\ne0$, and $H^0$ is a quasi-inverse.
3. If $A$ and $B$ are objects of $\mathcal A$ and $n<0$, then
   $\mathrm{Hom}_{\mathrm D(\mathcal A)}(A[0],B[n])=0$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-truncations-in-the-derived-category`(4) the compositions with
$\pi_n\colon X\to\tau^{\ge n}X$ and $\iota_n\colon\tau^{\le n}Y\to Y$ are bijections

$$
\mathrm{Hom}(\tau^{\ge n}X,\tau^{\le n}Y)\to\mathrm{Hom}(X,\tau^{\le n}Y)\to\mathrm{Hom}(X,Y).
$$

The morphisms $\pi_n$ and $\iota_n$ induce isomorphisms of $H^n$. So we may replace $X$ and $Y$ by
$\tau^{\ge n}X$ and $\tau^{\le n}Y$, whose cohomology is zero outside the degree $n$. By
{prf:ref}`thm-complexes-with-bounded-cohomology` and after a shift we may assume that $X=A[0]$,
$Y=B[0]$, and $n=0$, with objects $A$ and $B$ of $\mathcal A$. A morphism $f\colon A\to B$ is the
image of $\gamma(f[0])$. So the map is surjective. Let $\varphi\colon A[0]\to B[0]$ be a morphism of
$\mathrm D(\mathcal A)$. By {prf:ref}`prop-fractions-with-bounds`(1) it is of the form
$\gamma(f)\gamma(s)^{-1}$ with morphisms $s\colon W\to A[0]$ and $f\colon W\to B[0]$ of complexes
such that $W^k=0$ for all $k>0$. Then $H^0(W)$ is the cokernel of $W^{-1}\to W^0$, and the
projection $W^0\to H^0(W)$ defines a morphism of complexes $p\colon W\to H^0(W)[0]$ with
$f=H^0(f)[0]\,p$ and $s=H^0(s)[0]\,p$. Since $s$ is a quasi-isomorphism, so is $p$. Hence

$$
\varphi=\gamma(f)\gamma(s)^{-1}=\gamma\bigl(H^0(f)[0]\bigr)\gamma\bigl(H^0(s)[0]\bigr)^{-1}=\gamma\bigl(H^0(\varphi)[0]\bigr).
$$

So $\varphi$ is determined by $H^0(\varphi)$, and the map is injective.

(2) The first assertion is (1) for $X=A[0]$, $Y=B[0]$, and $n=0$. If $H^k(X)=0$ for all $k\ne0$,
then $X$ is isomorphic to $H^0(X)[0]$ in $\mathrm D(\mathcal A)$ by
{prf:ref}`thm-complexes-with-bounded-cohomology`. We have $H^0(A[0])=A$ for every object $A$ of
$\mathcal A$.

(3) The cohomology of $B[n]$ is concentrated in the degree $-n>0$. So the assertion is
{prf:ref}`thm-truncations-in-the-derived-category`(2) for the integer $0$.
:::

The groups $\mathrm{Hom}_{\mathrm D(\mathcal A)}(A[0],B[n])$ for $n\ge0$ are the Ext groups of $A$
and $B$.

:::{prf:theorem} Exact functors and derived categories
:label: thm-exact-functors-and-derived-categories

Let $F\colon\mathcal A\to\mathcal B$ be an exact functor between abelian categories, and let
$\mathrm C(F)$ be the functor $X\mapsto F(X)$ on complexes.

1. There is a unique functor $\mathrm D(F)\colon\mathrm D(\mathcal A)\to\mathrm D(\mathcal B)$ with
   $\mathrm D(F)\gamma=\gamma\,\mathrm C(F)$. It is additive, it commutes with the shifts, and it maps
   distinguished triangles to distinguished triangles. The isomorphisms $H^n(F(X))\cong F(H^n(X))$ are
   natural for $X$ in $\mathrm D(\mathcal A)$. For an exact sequence of complexes with the connecting
   morphism $\delta$, the connecting morphism of its image under $F$ is $\mathrm D(F)(\delta)$.
2. A natural transformation $\eta\colon F\to G$ of exact functors induces a unique natural
   transformation $\mathrm D(F)\to\mathrm D(G)$ with the component $\gamma(\eta_X)$ at every complex
   $X$, where $\eta_X$ has the components $\eta_{X^n}$.
3. We have $\mathrm D(1_{\mathcal A})=1$ and $\mathrm D(GF)=\mathrm D(G)\,\mathrm D(F)$ for exact
   functors $F\colon\mathcal A\to\mathcal B$ and $G\colon\mathcal B\to\mathcal C$. If $F$ is an
   equivalence, then so is $\mathrm D(F)$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-exact-functors-and-complexes` there are natural isomorphisms
$H^n(F(X))\cong F(H^n(X))$ for complexes $X$. So $\mathrm C(F)$ maps quasi-isomorphisms to
quasi-isomorphisms, and the universal property of $\gamma$ gives $\mathrm D(F)$. We have

$$
\mathrm D(F)(\gamma(f)\gamma(s)^{-1})=\gamma(F(f))\gamma(F(s))^{-1}.
$$

So $\mathrm D(F)$ is additive and commutes with the shifts, since $\mathrm K(F)$ does. By
{prf:ref}`prop-morphisms-of-cones`(3) it maps the image of $T(f)$ to the image of $T(F(f))$, and it
maps the morphism $\delta=\gamma(-p_f)\gamma(q)^{-1}$ of
{prf:ref}`thm-triangle-of-a-short-exact-sequence` to the corresponding morphism for the image of the
exact sequence. The naturality of the isomorphisms for the morphisms $\gamma(f)$ implies the one for
their inverses.

(2) This is {prf:ref}`thm-categorical-localisation-universal-property` for the natural
transformation $\gamma\,\mathrm C(F)\to\gamma\,\mathrm C(G)$.

(3) The two equations follow from the uniqueness in (1). Let $G$ be a quasi-inverse of $F$. It is an
exact functor. By (2) the isomorphisms $GF\cong1$ and $FG\cong1$ induce isomorphisms
$\mathrm D(G)\,\mathrm D(F)\cong1$ and $\mathrm D(F)\,\mathrm D(G)\cong1$.
:::

:::{prf:example} Split sequences and morphisms that are zero on the cohomology
:label: ex-derived-categories

The following examples show what the cohomology says about the derived category.

1. Suppose that every short exact sequence in $\mathcal A$ splits, as for vector spaces over a field.
   By {prf:ref}`ex-homotopy-category-of-complexes`(3) every acyclic complex is contractible. So the
   cone of a quasi-isomorphism is contractible, all quasi-isomorphisms are invertible in
   $\mathrm K(\mathcal A)$, and $\mathrm K(\mathcal A)\to\mathrm D(\mathcal A)$ is an isomorphism of
   categories. Every complex is isomorphic in $\mathrm K(\mathcal A)$ to the complex of its cohomology
   objects with zero differentials. Between two complexes with zero differentials all homotopies give
   the zero morphism. So

   $$
   \mathrm{Hom}_{\mathrm D(\mathcal A)}(X,Y)\cong\prod_{n\in\mathbb Z}\mathrm{Hom}_{\mathcal A}(H^n(X),H^n(Y)).
   $$
2. The exact sequence $0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb Z/2\to0$ of abelian groups does
   not split. So its connecting morphism $\delta\colon(\mathbb Z/2)[0]\to\mathbb Z[1]$ is not zero,
   although $H^n(\delta)=0$ for all $n$. The cohomology detects isomorphisms, but it does not detect
   whether a morphism is zero.
3. The image of $\delta$ under an exact functor $F$ is the connecting morphism of the exact sequence
   $0\to F(\mathbb Z)\to F(\mathbb Z)\to F(\mathbb Z/2)\to0$. For the localisation
   $F(M)=M\otimes_{\mathbb Z}\mathbb Q$ the third object is zero, and so $\mathrm D(F)(\delta)=0$.
:::

% history

Grothendieck conceived derived categories at the beginning of the 1960s as the framework for a
generalisation of his duality theorems, and he proposed to Verdier to construct the formalism as the
subject of a thesis. Verdier, who introduced triangulated categories for this purpose, distributed a
summary of the results in 1963, and the text of the thesis was printed in 1996 (Preface of
{cite}`Verdier1996`). Weibel connects the beginning of the theory with the seminar on local
cohomology that Grothendieck held at Harvard in 1961 (Section 4.4 of {cite}`Weibel1999`). The notes
of Hartshorne's seminar of 1963 and 1964 on Grothendieck's duality theory, which appeared in 1966,
contain an early exposition of derived categories (Chapter I of {cite}`Hartshorne1966`).

Most statements of this page are in the third chapter of Verdier's thesis. Verdier defines
$\mathrm D(\mathcal A)$ as the quotient of $\mathrm K(\mathcal A)$ by the acyclic complexes (Chapter
III, Definition 1.2.2 of {cite}`Verdier1996`), and he shows that it has the universal property of
the localisation of $\mathrm C(\mathcal A)$ (Chapter III, Proposition 1.3.5 of {cite}`Verdier1996`).
He also proves that $\mathcal A$ is a full subcategory of $\mathrm D(\mathcal A)$ (Chapter III,
1.2.9 of {cite}`Verdier1996`) and constructs the connecting morphism of a short exact sequence
(Chapter III, 1.3.2 of {cite}`Verdier1996`). His truncations in the proof of (Chapter III,
Proposition 1.2.1 of {cite}`Verdier1996`) are the canonical ones, up to a shift of the index by one
in one of the two cases.

{prf:ref}`thm-derived-category-and-homotopy-category`(2) is a special case of a result that Weibel
proves for the morphisms that a cohomological functor on a triangulated category inverts
(Proposition 10.4.1 of {cite}`Weibel1994`). He leaves it as an exercise to verify the axioms of a
triangulated category for the localisation, and the Stacks Project carries this out (Tag 05R6 of
{cite}`StacksProject`). Weibel also discusses whether the localisation exists without a change of
the universe, and he proves that it does for modules over a ring and for sheaves of modules on a
topological space (10.3.3 and Proposition 10.4.4 of {cite}`Weibel1994`). The properties of the
truncations in {prf:ref}`thm-truncations-in-the-derived-category` are in the book of Kashiwara and
Schapira (Section 13.1 of {cite}`KashiwaraSchapira2006`). In their earlier book they give the
derived category as the first example of a t-structure (Definition 10.1.1 and Examples 10.1.3 of
{cite}`KashiwaraSchapira1990`).

% formalisation-note

In Mathlib the derived category is in the directory `Mathlib/Algebra/Homology/DerivedCategory`, by
Joël Riou. The file `Basic.lean` defines it as the localisation of the category of complexes and
gives it the triangulated structure. The fractions are in `Fractions.lean`, the cohomology in
`HomologySequence.lean`, the triangles of short exact sequences in `ShortExact.lean` and
`SingleTriangle.lean`, the canonical t-structure in `TStructure.lean`, whose truncation functors are
in `Mathlib/CategoryTheory/Triangulated/TStructure`, the bounded derived categories in
`TStructure.lean` and `Plus.lean`, the embedding of the abelian category in `FullyFaithful.lean`,
and the exact functors in `ExactFunctor.lean`. Mathlib does not fix the derived category: a
statement about derived categories assumes that some localisation has been chosen, so that the size
of the sets of morphisms can be controlled. The criterion for the connecting morphism to be zero,
the cohomology of the truncations, the localisation for bounded complexes, and the example of a
morphism that is zero on the cohomology are linked to files of Tau Ceti in
`TauCeti/Algebra/Homology/DerivedCategory`.
