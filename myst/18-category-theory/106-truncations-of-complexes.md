(sec-truncations-of-complexes)=
# Truncations of complexes

A truncation of a complex keeps the part of the complex on one side of a given degree and removes
the part on the other side. The canonical truncations of a complex in an abelian category keep its
cohomology on one side of the degree and remove it on the other side. For example, let $X$ be the
complex of abelian groups with $\mathbb Z/4$ in every degree and with the multiplication by $2$ as
its differentials. It is acyclic. Its canonical truncation in the degrees $n\ge0$ is the complex
$\mathbb Z/2\to\mathbb Z/4\to\mathbb Z/4\to\cdots$, which is acyclic as well, and the complex
$\mathbb Z/4\to\mathbb Z/4\to\cdots$ in the degrees $n\ge0$ is not acyclic.

This page contains the following statements.

- {prf:ref}`def-bounded-complexes` introduces bounded complexes, and
  {prf:ref}`thm-bounded-homotopy-categories` shows that their homotopy categories are triangulated.
- {prf:ref}`def-complexes-indexed-by-natural-numbers` and
  {prf:ref}`prop-extension-of-complexes-by-zero` compare complexes that are indexed by the natural
  numbers with complexes that are indexed by the integers.
- {prf:ref}`def-stupid-truncations` and {prf:ref}`prop-stupid-truncations` treat the stupid
  truncations, and {prf:ref}`cor-generation-of-bounded-complexes` builds bounded complexes from single
  objects.
- {prf:ref}`def-canonical-truncations` introduces the canonical truncations.
  {prf:ref}`thm-cohomology-of-truncations` computes their cohomology,
  {prf:ref}`prop-exact-sequences-of-truncations` compares truncations in consecutive degrees, and
  {prf:ref}`thm-universal-property-of-truncations` gives their universal property.
- {prf:ref}`thm-complexes-with-bounded-cohomology` replaces a complex with bounded cohomology by a
  bounded complex.
- {prf:ref}`ex-truncations` compares the two kinds of truncations.

Throughout, $\mathcal A$ is an additive category ({prf:ref}`def-additive-category`). The notation is
that of [](#sec-complexes-in-abelian-categories) and [](#sec-homotopy-category-of-complexes). A
complex $X$ is *concentrated* in the degrees of a set $I$ of integers if $X^k=0$ for all
$k\notin I$.

## Bounded complexes

:::{prf:definition} Bounded complexes
:label: def-bounded-complexes

A complex $X$ in $\mathcal A$ is *bounded below* if there is an integer $n$ with $X^k=0$ for all
$k<n$, and it is *bounded above* if there is an integer $n$ with $X^k=0$ for all $k>n$. It is
*bounded* if it is bounded below and bounded above. The full subcategories of
$\mathrm C(\mathcal A)$ of the complexes that are bounded below, bounded above, and bounded are
denoted by $\mathrm C^+(\mathcal A)$, $\mathrm C^-(\mathcal A)$, and $\mathrm C^b(\mathcal A)$. The
full subcategories of $\mathrm K(\mathcal A)$ with the same objects are denoted by
$\mathrm K^+(\mathcal A)$, $\mathrm K^-(\mathcal A)$, and $\mathrm K^b(\mathcal A)$.
:::

:::{prf:theorem} Homotopy categories of bounded complexes
:label: thm-bounded-homotopy-categories

Let $*$ be one of the symbols $+$, $-$, and $b$.

1. If $f\colon X\to Y$ is a morphism of $\mathrm C^*(\mathcal A)$ and $k$ is an integer, then the
   complexes $X[k]$, $\mathrm{Cyl}(X)$, and $\mathrm{Cone}(f)$ belong to $\mathrm C^*(\mathcal A)$.
2. The category $\mathrm K^*(\mathcal A)$ is a triangulated category with the shift of
   $\mathrm K(\mathcal A)$ and with the distinguished triangles of $\mathrm K(\mathcal A)$ whose three
   objects belong to $\mathrm K^*(\mathcal A)$. If two objects of a distinguished triangle of
   $\mathrm K(\mathcal A)$ belong to $\mathrm K^*(\mathcal A)$, then the third one is isomorphic in
   $\mathrm K(\mathcal A)$ to an object of $\mathrm K^*(\mathcal A)$.
3. The quotient functor $\mathrm C^*(\mathcal A)\to\mathrm K^*(\mathcal A)$ is a localisation of
   $\mathrm C^*(\mathcal A)$ at the class of homotopy equivalences.
:::

:::{prf:proof}
(1) Let $X^k=0$ and $Y^k=0$ for all $k<n$. The complex $X[m]$ is zero in the degrees $k<n-m$ for
every integer $m$. The complexes $\mathrm{Cone}(f)$ and $\mathrm{Cyl}(X)$ with the objects
$X^{k+1}\oplus Y^k$ and $X^k\oplus X^{k+1}\oplus X^k$ are zero in the degrees $k<n-1$. The argument
for complexes that are bounded above is the same.

(2) The category $\mathrm K^*(\mathcal A)$ is a full subcategory of $\mathrm K(\mathcal A)$ that
contains the zero complex and biproducts, and by (1) it is closed under shifts. By (1) and
{prf:ref}`thm-homotopy-category-is-triangulated` every morphism of $\mathrm K^*(\mathcal A)$ begins
the triangle of a cone, whose objects belong to $\mathrm K^*(\mathcal A)$. The other axioms of
{prf:ref}`def-triangulated-category` assert that certain triangles with given objects are
distinguished or that there are morphisms between given objects. So they hold in the full
subcategory because they hold in $\mathrm K(\mathcal A)$.

Let two objects of a distinguished triangle of $\mathrm K(\mathcal A)$ belong to
$\mathrm K^*(\mathcal A)$. After rotations these are the first two. The triangle is isomorphic to
the triangle $T(f)$ of a morphism $f$ between them by
{prf:ref}`prop-comparison-of-distinguished-completions`, and $\mathrm{Cone}(f)$ belongs to
$\mathrm K^*(\mathcal A)$.

(3) By (1) the proof of {prf:ref}`thm-localisation-at-homotopy-equivalences`(3) applies to
$\mathrm C^*(\mathcal A)$: for $X$ in $\mathrm C^*(\mathcal A)$ the cylinder $\mathrm{Cyl}(X)$ and
the homotopy equivalences $i_0$, $i_1$, and $\pi$ belong to $\mathrm C^*(\mathcal A)$. So a functor
on $\mathrm C^*(\mathcal A)$ inverts the homotopy equivalences if and only if it maps homotopic
morphisms to the same morphism, which means that it factors, in a unique way, through
$\mathrm K^*(\mathcal A)$.
:::

:::{prf:definition} Complexes indexed by the natural numbers
:label: def-complexes-indexed-by-natural-numbers

A *cochain complex indexed by $\mathbb N$* in $\mathcal A$ is a sequence

$$
X^0\xrightarrow{\;d^0\;}X^1\xrightarrow{\;d^1\;}X^2\xrightarrow{\;d^2\;}\cdots
$$

of morphisms of $\mathcal A$ with $d^{k+1}d^k=0$ for all $k\ge0$. A morphism $f\colon X\to Y$ of
such complexes is a family of morphisms $f^k\colon X^k\to Y^k$ with $d^kf^k=f^{k+1}d^k$ for all
$k\ge0$. A *homotopy* from $f$ to $g$ is a family of morphisms $h^k\colon X^k\to Y^{k-1}$ for
$k\ge1$ with

$$
f^0-g^0=h^1d^0\qquad\text{and}\qquad f^k-g^k=d^{k-1}h^k+h^{k+1}d^k\quad\text{for }k\ge1.
$$

The *extension by zero* of $X$ is the complex $\widetilde X$ in $\mathcal A$ with
$\widetilde X^k=X^k$ for $k\ge0$ and $\widetilde X^k=0$ for $k<0$, and with the differentials $d^k$
of $X$ for $k\ge0$.
:::

:::{prf:proposition} Extension of complexes by zero
:label: prop-extension-of-complexes-by-zero

Extension by zero has the following properties.

1. The functor $X\mapsto\widetilde X$ is an equivalence from the category of cochain complexes indexed
   by $\mathbb N$ to the full subcategory of $\mathrm C(\mathcal A)$ of the complexes that are
   concentrated in the degrees $k\ge0$.
2. The homotopies from $f$ to $g$ are the homotopies from $\widetilde f$ to $\widetilde g$, for all
   morphisms $f,g\colon X\to Y$ of cochain complexes indexed by $\mathbb N$.
3. If $\mathcal A$ is abelian, then $H^0(\widetilde X)$ is the kernel of $d^0$, and $H^k(\widetilde X)$
   is the homology of $X^{k-1}\to X^k\to X^{k+1}$ for $k\ge1$.
:::

:::{prf:proof}
A morphism from or to a zero object is zero. So a morphism $\widetilde X\to\widetilde Y$ consists of
its components in the degrees $k\ge0$, and it commutes with the differentials if and only if these
components do so in the degrees $k\ge0$. Hence the functor is fully faithful. A complex $Z$ with
$Z^k=0$ for all $k<0$ is the extension by zero of the sequence of its objects in the degrees
$k\ge0$. This proves (1). A homotopy from $\widetilde f$ to $\widetilde g$ consists of its
components $h^k$ with $k\ge1$, since $\widetilde Y^{k-1}=0$ for $k\le0$, and the equation of a
homotopy in degree $0$ is $f^0-g^0=h^1d^0$. This proves (2). The assertion (3) holds by definition
for $k\ge1$, and for $k=0$ because the morphism $\widetilde X^{-1}\to\widetilde X^0$ is zero.
:::

In the same way a chain complex $\cdots\to X_2\to X_1\to X_0$ indexed by the natural numbers becomes
a complex in the degrees $k\le0$ with $X^{-k}=X_k$.

## Stupid truncations

:::{prf:definition} Stupid truncations
:label: def-stupid-truncations

Let $X$ be a complex in $\mathcal A$ and let $n$ be an integer. The *stupid truncations* of $X$ in
degree $n$ are the complexes

$$
\begin{aligned}
\sigma^{\ge n}X&=\bigl(\cdots\to0\to0\to X^n\to X^{n+1}\to X^{n+2}\to\cdots\bigr),\\
\sigma^{\le n}X&=\bigl(\cdots\to X^{n-2}\to X^{n-1}\to X^n\to0\to0\to\cdots\bigr)
\end{aligned}
$$

with the objects and differentials of $X$ in the degrees $k\ge n$ and $k\le n$, respectively, and
with zero objects in the other degrees. The identities of the objects $X^k$ define morphisms of
complexes $\sigma^{\ge n}X\to X$ and $X\to\sigma^{\le n}X$.
:::

:::{prf:proposition} Triangles of stupid truncations
:label: prop-stupid-truncations

Let $X$ be a complex in $\mathcal A$ and let $n$ be an integer.

1. The sequence $\sigma^{\ge n}X\to X\to\sigma^{\le n-1}X$ with the identities of the objects of $X$ as
   splittings is a degreewise split sequence. Its connecting morphism
   $\partial\colon\sigma^{\le n-1}X\to(\sigma^{\ge n}X)[1]$ is $d^{n-1}\colon X^{n-1}\to X^n$ in degree
   $n-1$ and zero in all other degrees. So

   $$
   \sigma^{\ge n}X\to X\to\sigma^{\le n-1}X\xrightarrow{\;\partial\;}(\sigma^{\ge n}X)[1]
   $$

   is a distinguished triangle in $\mathrm K(\mathcal A)$.
2. In particular, there is a distinguished triangle
   $\sigma^{\ge n+1}X\to\sigma^{\ge n}X\to X^n[-n]\to(\sigma^{\ge n+1}X)[1]$ in
   $\mathrm K(\mathcal A)$.
:::

:::{prf:proof}
In each degree one of the objects of $\sigma^{\ge n}X$ and $\sigma^{\le n-1}X$ is $X^k$ and the
other one is zero. So the sequence is degreewise split. By {prf:ref}`def-degreewise-split-sequence`
the morphism $\partial^k$ is the composite of the inclusion of $(\sigma^{\le n-1}X)^k$, the
differential $d^k$, and the projection to $(\sigma^{\ge n}X)^{k+1}$. It is zero unless $k\le n-1$
and $k+1\ge n$, which means $k=n-1$. The triangle is distinguished by
{prf:ref}`thm-triangles-of-degreewise-split-sequences`(2). Part (2) is (1) for the complex
$\sigma^{\ge n}X$ and the integer $n+1$, since $\sigma^{\le n}\sigma^{\ge n}X=X^n[-n]$.
:::

:::{prf:corollary} Bounded complexes are generated by single objects
:label: cor-generation-of-bounded-complexes

Let $\mathcal T$ be a class of objects of $\mathrm K(\mathcal A)$ with the following property: if
two objects of a distinguished triangle of $\mathrm K(\mathcal A)$ belong to $\mathcal T$, then so
does the third one. If $\mathcal T$ contains the complex $A[-n]$ for every object $A$ of
$\mathcal A$ and every integer $n$, then it contains every bounded complex in $\mathcal A$.
:::

:::{prf:proof}
Let $X$ be concentrated in the degrees $a,a+1,\dots,b$. We use induction on $b-a$. If $b\le a$, then
$X=X^a[-a]$ belongs to $\mathcal T$. If $b>a$, then $\sigma^{\ge a}X=X$, and in the distinguished
triangle

$$
\sigma^{\ge a+1}X\to X\to X^a[-a]\to(\sigma^{\ge a+1}X)[1]
$$

of {prf:ref}`prop-stupid-truncations`(2) the first and the third object belong to $\mathcal T$ by
the induction hypothesis and the assumption. Hence $X$ belongs to $\mathcal T$.
:::

## Canonical truncations

In this subsection $\mathcal A$ is an abelian category ({prf:ref}`def-abelian-category`).

:::{prf:definition} Canonical truncations
:label: def-canonical-truncations

Let $X$ be a complex in $\mathcal A$ and let $n$ be an integer. The *canonical truncations* of $X$
in degree $n$ are the complexes

$$
\begin{aligned}
\tau^{\le n}X&=\bigl(\cdots\to X^{n-2}\to X^{n-1}\to Z^n(X)\to0\to0\to\cdots\bigr),\\
\tau^{\ge n}X&=\bigl(\cdots\to0\to0\to Q^n(X)\to X^{n+1}\to X^{n+2}\to\cdots\bigr),
\end{aligned}
$$

where $Z^n(X)$ is the kernel of $d^n$ and $Q^n(X)$ is the cokernel of $d^{n-1}$, both in degree $n$,
and where the differentials are induced by those of $X$. We have the monomorphism
$\iota_n\colon\tau^{\le n}X\to X$ and the epimorphism $\pi_n\colon X\to\tau^{\ge n}X$ of complexes
given by the identities of the objects $X^k$, the inclusion $Z^n(X)\to X^n$, and the projection
$X^n\to Q^n(X)$. A morphism $f\colon X\to Y$ of complexes induces morphisms
$\tau^{\le n}f\colon\tau^{\le n}X\to\tau^{\le n}Y$ and
$\tau^{\ge n}f\colon\tau^{\ge n}X\to\tau^{\ge n}Y$. So $\tau^{\le n}$ and $\tau^{\ge n}$ are
additive functors from $\mathrm C(\mathcal A)$ to itself, and $\iota_n$ and $\pi_n$ are natural.
:::

:::{prf:theorem} Cohomology of canonical truncations
:label: thm-cohomology-of-truncations

Let $f\colon X\to Y$ be a morphism of complexes in $\mathcal A$, and let $n$ be an integer.

1. The morphism $H^k(\iota_n)\colon H^k(\tau^{\le n}X)\to H^k(X)$ is an isomorphism for $k\le n$, and
   $H^k(\tau^{\le n}X)=0$ for $k>n$. The morphism $H^k(\pi_n)\colon H^k(X)\to H^k(\tau^{\ge n}X)$ is an
   isomorphism for $k\ge n$, and $H^k(\tau^{\ge n}X)=0$ for $k<n$.
2. The morphism $\iota_n$ is an isomorphism if and only if $X^k=0$ for all $k>n$, and it is a
   quasi-isomorphism if and only if $H^k(X)=0$ for all $k>n$. The morphism $\pi_n$ is an isomorphism if
   and only if $X^k=0$ for all $k<n$, and it is a quasi-isomorphism if and only if $H^k(X)=0$ for all
   $k<n$.
3. The morphism $\tau^{\le n}f$ is a quasi-isomorphism if and only if $H^k(f)$ is an isomorphism for
   all $k\le n$. The morphism $\tau^{\ge n}f$ is a quasi-isomorphism if and only if $H^k(f)$ is an
   isomorphism for all $k\ge n$. In particular, both functors map quasi-isomorphisms to
   quasi-isomorphisms.
4. The complex $\tau^{\le n}X$ is acyclic if and only if $H^k(X)=0$ for all $k\le n$, and
   $\tau^{\ge n}X$ is acyclic if and only if $H^k(X)=0$ for all $k\ge n$.
:::

:::{prf:proof}
The functor $\tau^{\ge-n}$ for $\mathcal A^{\mathrm{op}}$ corresponds to $\tau^{\le n}$ for
$\mathcal A$ under the passage to opposite complexes ({prf:ref}`prop-opposite-complexes`). So it
suffices to prove the assertions on $\tau^{\le n}$.

(1) For $k<n$ the kernel of the differential of $\tau^{\le n}X$ in degree $k$ is $Z^k(X)$, since
$Z^n(X)\to X^n$ is a monomorphism, and for $k=n$ it is $Z^n(X)$. The object in degree $k-1$ is
$X^{k-1}$ in both cases. So $H^k(\iota_n)$ is an isomorphism for $k\le n$. For $k>n$ the object in
degree $k$ is zero.

(2) The morphism $\iota_n$ is an isomorphism if and only if $X^k=0$ for $k>n$ and $Z^n(X)=X^n$, and
the second condition follows from the first one with $k=n+1$. The assertion on quasi-isomorphisms
follows from (1).

(3) We have $\iota_n\tau^{\le n}f=f\iota_n$. By (1) the morphism $H^k(\tau^{\le n}f)$ is isomorphic
to $H^k(f)$ for $k\le n$, and it is a morphism between zero objects for $k>n$.

(4) This is a consequence of (1).
:::

:::{prf:proposition} Consecutive truncations
:label: prop-exact-sequences-of-truncations

Let $X$ be a complex in $\mathcal A$, let $n$ be an integer, and let $B^m$ be the image of $d^{m-1}$
for every integer $m$. We write $X/\tau^{\le n}X$ for the cokernel of $\iota_n$, and we regard
$\tau^{\le n-1}X$ as a subobject of $\tau^{\le n}X$.

1. The complex $X/\tau^{\le n}X$ is $B^{n+1}\to X^{n+1}\to X^{n+2}\to\cdots$ in the degrees $k\ge n$,
   up to isomorphism. The morphism $\pi_{n+1}$ induces an epimorphism

   $$
   X/\tau^{\le n}X\to\tau^{\ge n+1}X,
   $$

   which is a quasi-isomorphism. Its kernel is the contractible complex $B^{n+1}\xrightarrow{1}B^{n+1}$
   in the degrees $n$ and $n+1$.
2. The projection $Z^n(X)\to H^n(X)$ defines an epimorphism

   $$
   \tau^{\le n}X/\tau^{\le n-1}X\to H^n(X)[-n],
   $$

   which is a quasi-isomorphism. Its kernel is the contractible complex $B^n\xrightarrow{1}B^n$ in the
   degrees $n-1$ and $n$.
:::

:::{prf:proof}
Cokernels of complexes are formed in each degree. The cokernel of $Z^n(X)\to X^n$ is isomorphic to
$B^{n+1}$ by $d^n$. This gives the first assertion of (1). The composite $\pi_{n+1}\iota_n$ is zero,
since $(\tau^{\le n}X)^k=0$ for $k>n$ and $(\tau^{\ge n+1}X)^k=0$ for $k\le n$. The induced morphism
is

$$
\begin{array}{ccccccc}
B^{n+1}&\to&X^{n+1}&\to&X^{n+2}&\to&\cdots\\
\downarrow&&\downarrow&&\downarrow&&\\
0&\to&X^{n+1}/B^{n+1}&\to&X^{n+2}&\to&\cdots
\end{array}
$$

in the degrees $k\ge n$. It is an epimorphism with the kernel $B^{n+1}\xrightarrow{1}B^{n+1}$. This
complex is contractible with the homotopy that is the identity from degree $n+1$ to degree $n$. So
its cohomology is zero, and the epimorphism is a quasi-isomorphism by
{prf:ref}`thm-two-out-of-three-for-complexes`(2).

(2) The complex $\tau^{\le n}X/\tau^{\le n-1}X$ is $X^{n-1}/Z^{n-1}(X)\to Z^n(X)$ in the degrees
$n-1$ and $n$, and the first object is isomorphic to $B^n$ by $d^{n-1}$. The projection to
$H^n(X)=Z^n(X)/B^n$ in degree $n$ is an epimorphism of complexes with the kernel
$B^n\xrightarrow{1}B^n$. As in (1) it is a quasi-isomorphism.
:::

:::{prf:theorem} Universal property of canonical truncations
:label: thm-universal-property-of-truncations

Let $W$ and $X$ be complexes in $\mathcal A$, and let $n$ be an integer.

1. If $W^k=0$ for all $k>n$, then $g\mapsto\iota_ng$ defines bijections

   $$
   \begin{gathered}
   \mathrm{Hom}_{\mathrm C(\mathcal A)}(W,\tau^{\le n}X)\to\mathrm{Hom}_{\mathrm C(\mathcal A)}(W,X),\\
   \mathrm{Hom}_{\mathrm K(\mathcal A)}(W,\tau^{\le n}X)\to\mathrm{Hom}_{\mathrm K(\mathcal A)}(W,X).
   \end{gathered}
   $$
2. If $W^k=0$ for all $k<n$, then $g\mapsto g\pi_n$ defines bijections

   $$
   \begin{gathered}
   \mathrm{Hom}_{\mathrm C(\mathcal A)}(\tau^{\ge n}X,W)\to\mathrm{Hom}_{\mathrm C(\mathcal A)}(X,W),\\
   \mathrm{Hom}_{\mathrm K(\mathcal A)}(\tau^{\ge n}X,W)\to\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,W).
   \end{gathered}
   $$
3. The functors $\tau^{\le n}$ and $\tau^{\ge n}$ map homotopic morphisms to homotopic morphisms, and
   so they define functors from $\mathrm K(\mathcal A)$ to itself. The functor $\tau^{\le n}$ is right
   adjoint to the inclusion of the full subcategory of the complexes that are concentrated in the
   degrees $k\le n$, and $\tau^{\ge n}$ is left adjoint to the inclusion of the full subcategory of the
   complexes that are concentrated in the degrees $k\ge n$, both for $\mathrm C(\mathcal A)$ and for
   $\mathrm K(\mathcal A)$.
:::

:::{prf:proof}
(1) Let $f\colon W\to X$ be a morphism of complexes. Since $W^{n+1}=0$, we have
$d^nf^n=f^{n+1}d^n=0$. So $f^n$ factors through $Z^n(X)$, and $f$ factors through $\iota_n$. The
factorisation is unique, since $\iota_n$ is a monomorphism. This proves the first bijection, and it
shows that the second map is surjective. Let $g\colon W\to\tau^{\le n}X$ be a morphism of complexes,
and let $h$ be a homotopy from $\iota_ng$ to $0$. We have $h^k=0$ for $k>n$. For $k\le n$ the target
$X^{k-1}$ of $h^k$ is the object of $\tau^{\le n}X$ in degree $k-1$. So $h$ is a family of morphisms
$h'^k\colon W^k\to(\tau^{\le n}X)^{k-1}$ with $\iota_nh'=h$. Hence $\iota_n(dh'+h'd)=\iota_ng$, and
$h'$ is a homotopy from $g$ to $0$, since $\iota_n$ is a monomorphism in each degree. So the second
map is injective, as it is a homomorphism of groups.

(2) This is (1) for the category $\mathcal A^{\mathrm{op}}$. The isomorphism
$\mathrm C(\mathcal A)^{\mathrm{op}}\to\mathrm C(\mathcal A^{\mathrm{op}})$ of
{prf:ref}`prop-opposite-complexes` preserves homotopies: a homotopy with the components
$h^k\colon X^k\to Y^{k-1}$ corresponds to the one with the components
$h^{1-k}\colon(Y^{\mathrm{op}})^k\to(X^{\mathrm{op}})^{k-1}$ in $\mathcal A^{\mathrm{op}}$.

(3) Let $f$ and $g$ be homotopic morphisms $X\to Y$. Then $\iota_n\tau^{\le n}f=f\iota_n$ and
$\iota_n\tau^{\le n}g=g\iota_n$ are homotopic, and $\tau^{\le n}f$ and $\tau^{\le n}g$ are homotopic
by (1). The bijections of (1) are natural in $W$ and $X$, so they form the adjunction. The
assertions on $\tau^{\ge n}$ follow from (2) in the same way.
:::

:::{prf:theorem} Complexes with bounded cohomology
:label: thm-complexes-with-bounded-cohomology

Let $X$ be a complex in $\mathcal A$, and let $a\le b$ be integers with $H^k(X)=0$ for all $k<a$ and
all $k>b$. The morphisms

$$
X\xleftarrow{\;\iota_b\;}\tau^{\le b}X\xrightarrow{\;\pi_a\;}\tau^{\ge a}\tau^{\le b}X
$$

are quasi-isomorphisms, and the complex $\tau^{\ge a}\tau^{\le b}X$ is concentrated in the degrees
$a,\dots,b$. If $a=b=n$, then it is $H^n(X)[-n]$. So a complex whose cohomology is zero outside one
degree $n$ is connected with $H^n(X)[-n]$ by two quasi-isomorphisms.
:::

:::{prf:proof}
By {prf:ref}`thm-cohomology-of-truncations`(2) the morphism $\iota_b$ is a quasi-isomorphism. So
$H^k(\tau^{\le b}X)=0$ for $k<a$, and $\pi_a$ is a quasi-isomorphism by the same theorem. The
complex $\tau^{\ge a}\tau^{\le b}X$ is zero in the degrees $k<a$ and $k>b$. For $a=b=n$ its object
in degree $n$ is the cokernel of the morphism $X^{n-1}\to Z^n(X)$, which is $H^n(X)$.
:::

:::{prf:example} Stupid and canonical truncations
:label: ex-truncations

Let $X$ be the complex of abelian groups with $X^k=\mathbb Z/4$ and $d^k=2$ for all $k$. The kernel
and the image of the multiplication by $2$ on $\mathbb Z/4$ are both $2\mathbb Z/4$. So $X$ is
acyclic.

1. The complex $\sigma^{\ge0}X$ has $H^0(\sigma^{\ge0}X)=2\mathbb Z/4\ne0$. So $\sigma^{\ge0}$ does not
   map the quasi-isomorphism $0\to X$ to a quasi-isomorphism.
2. The complex $\tau^{\ge0}X$ is $\mathbb Z/2\to\mathbb Z/4\to\mathbb Z/4\to\cdots$, where the first
   homomorphism maps the class of $a$ to $2a$. It is acyclic.
3. The stupid truncations do not define functors on the homotopy category. Let $A\ne0$ be an object of
   an abelian category. The complex $\mathrm{Cone}(1_{A[0]})$ with $A$ in the degrees $-1$ and $0$ is
   contractible, and $\sigma^{\ge0}\mathrm{Cone}(1_{A[0]})=A[0]$ is not contractible, since
   $H^0(A[0])=A$.
:::

% history

The names of the truncations vary. Weibel calls the canonical truncations *good* and the stupid ones
*brutal*, and he notes that brutal truncations are easier to describe and introduce additional
homology (1.2.7 of {cite}`Weibel1994`). Kashiwara and Schapira and the Stacks Project speak of
*stupid* truncations (Definition 11.3.11 of {cite}`KashiwaraSchapira2006`) (Tag 0118 of
{cite}`StacksProject`). In Hartshorne's notes on Grothendieck's duality theory, which appeared in
1966, the letter $\tau$ stands for the stupid truncations and $\sigma$ for the canonical ones
(Chapter I, Section 7 of {cite}`Hartshorne1966`). There the truncation above a degree is the
quotient of the complex that is described in {prf:ref}`prop-exact-sequences-of-truncations`(1).

Kashiwara and Schapira show that the homotopy categories of bounded complexes are triangulated
(Theorem 11.3.8 of {cite}`KashiwaraSchapira2006`). They list the exact sequences and the
quasi-isomorphisms that relate the canonical truncations (Section 12.3 of
{cite}`KashiwaraSchapira2006`), and they state that these truncations preserve homotopies (Lemma
12.3.2 of {cite}`KashiwaraSchapira2006`). The distinguished triangles of the stupid truncations and
the fact that these do not define functors on the homotopy category are an exercise in their book
(Exercise 11.12 of {cite}`KashiwaraSchapira2006`). The complex of the groups $\mathbb Z/4$ in
{prf:ref}`ex-truncations` is an example of Weibel for an acyclic complex that is not contractible
(Example 1.4.2 of {cite}`Weibel1994`).

% formalisation-note

In Mathlib truncations are defined for embeddings of one complex shape into another one with
suitable conditions, in the files of the directory `Mathlib/Algebra/Homology/Embedding`, by Joël
Riou. The documentation of the file `Extend.lean` says that the extension of complexes by zero first
appeared in the Liquid Tensor Experiment. The file `CochainComplex.lean` of this directory gives the
case of complexes indexed by the integers. The categories of bounded complexes are in
`Mathlib/Algebra/Homology/CochainComplexPlus.lean`,
`Mathlib/Algebra/Homology/CochainComplexMinus.lean`, and
`Mathlib/Algebra/Homology/HomotopyCategory/Plus.lean`, also by Joël Riou.
