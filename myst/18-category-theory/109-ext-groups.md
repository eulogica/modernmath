(sec-ext-groups)=
# Ext groups in abelian categories

The Ext groups of two objects of an abelian category are the groups of morphisms from the first
object to the shifts of the second one in the derived category. The group of degree one classifies
the extensions of the first object by the second one. For example, the group
$\mathrm{Ext}^1(\mathbb Z/2,\mathbb Z)$ of abelian groups has two elements. They are given by the
exact sequences $0\to\mathbb Z\to\mathbb Z\oplus\mathbb Z/2\to\mathbb Z/2\to0$ and
$0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb Z/2\to0$.

This page contains the following statements.

- {prf:ref}`def-ext-groups` introduces Ext groups and their composition.
  {prf:ref}`prop-composition-of-ext` and {prf:ref}`prop-ext-in-low-degrees` contain the elementary
  properties and the groups in degrees at most zero.
- {prf:ref}`def-class-of-an-extension` assigns an element of $\mathrm{Ext}^1$ to an extension,
  {prf:ref}`prop-classes-of-extensions` computes with these elements, and
  {prf:ref}`thm-extensions-and-ext` shows that they classify extensions.
- {prf:ref}`thm-long-exact-sequences-of-ext` contains the two long exact sequences.
- {prf:ref}`thm-higher-extensions` shows that the elements of $\mathrm{Ext}^n$ are products of classes
  of extensions, and {prf:ref}`thm-projective-objects-and-ext` characterises projective and injective
  objects by the vanishing of Ext.
- {prf:ref}`cor-dimension-shifting` and {prf:ref}`thm-ext-by-resolutions` compute Ext groups by
  projective and injective objects, and compare them with those of modules.
- {prf:ref}`thm-exact-functors-and-ext` treats exact functors and adjunctions.
- {prf:ref}`ex-ext-groups` computes the Ext groups of finite cyclic groups, and those of $\mathbb Z/2$
  over the ring $\mathbb Z/4$ with their composition.

Throughout, $\mathcal A$ and $\mathcal B$ are abelian categories. The notation is that of
[](#sec-derived-categories). In particular $\gamma$ denotes the localisation functor to the derived
category. We regard an object $A$ of $\mathcal A$ as the complex $A[0]$ and as an object of
$\mathrm D(\mathcal A)$.

## Definition and composition

:::{prf:definition} Ext groups
:label: def-ext-groups

Let $X$ and $Y$ be objects of $\mathrm D(\mathcal A)$, and let $n$ be an integer. We define the
abelian group

$$
\mathrm{Ext}^n(X,Y)=\mathrm{Hom}_{\mathrm D(\mathcal A)}(X,Y[n]).
$$

The *composition* of $\alpha\in\mathrm{Ext}^m(X,Y)$ and $\beta\in\mathrm{Ext}^n(Y,Z)$ is
$\beta\circ\alpha=\beta[m]\,\alpha\in\mathrm{Ext}^{m+n}(X,Z)$. For objects $A$ and $B$ of
$\mathcal A$ this defines the *Ext groups* $\mathrm{Ext}^n(A,B)=\mathrm{Ext}^n(A[0],B[0])$. If the
category has to be specified, we write $\mathrm{Ext}^n_{\mathcal A}(X,Y)$.
:::

A morphism $f\colon X\to Y$ of $\mathrm D(\mathcal A)$ is an element of $\mathrm{Ext}^0(X,Y)$. So
the compositions $f\circ\alpha$ and $\beta\circ f$ are defined for elements $\alpha$ of
$\mathrm{Ext}^n(W,X)$ and $\beta$ of $\mathrm{Ext}^n(Y,Z)$. This applies in particular to the
morphisms of $\mathcal A$.

:::{prf:proposition} Composition of elements of Ext groups
:label: prop-composition-of-ext

The composition has the following properties.

1. It is biadditive and associative, and the identities of the objects are neutral elements. So the
   group $\bigoplus_{n\in\mathbb Z}\mathrm{Ext}^n(X,X)$ is a graded ring for every object $X$ of
   $\mathrm D(\mathcal A)$.
2. The groups $\mathrm{Ext}^n(X,Y)$ are functors of both variables, contravariant in $X$ and covariant
   in $Y$, with values in abelian groups. They are additive in each variable, that is,

   $$
   \begin{gathered}
   \mathrm{Ext}^n(X\oplus X',Y)\cong\mathrm{Ext}^n(X,Y)\oplus\mathrm{Ext}^n(X',Y),\\
   \mathrm{Ext}^n(X,Y\oplus Y')\cong\mathrm{Ext}^n(X,Y)\oplus\mathrm{Ext}^n(X,Y').
   \end{gathered}
   $$
:::

:::{prf:proof}
(1) The composition of $\mathrm D(\mathcal A)$ is biadditive, and the shifts are additive functors.
For $\alpha\in\mathrm{Ext}^l(W,X)$, $\beta\in\mathrm{Ext}^m(X,Y)$, and
$\varepsilon\in\mathrm{Ext}^n(Y,Z)$ both products are $\varepsilon[l+m]\,\beta[l]\,\alpha$. The
assertion on identities is clear.

(2) The groups are values of the functor $\mathrm{Hom}_{\mathrm D(\mathcal A)}$ and of the additive
functor $Y\mapsto Y[n]$. So the assertion follows from the universal properties of biproducts.
:::

:::{prf:proposition} Ext groups in low degrees
:label: prop-ext-in-low-degrees

Let $X$ and $Y$ be objects of $\mathrm D(\mathcal A)$, and let $a$ and $b$ be integers with
$H^k(X)=0$ for all $k>a$ and $H^k(Y)=0$ for all $k<b$. Then $\mathrm{Ext}^n(X,Y)=0$ for all $n<b-a$,
and

$$
\mathrm{Ext}^{b-a}(X,Y)\cong\mathrm{Hom}_{\mathcal A}(H^a(X),H^b(Y)).
$$

In particular, for objects $A$ and $B$ of $\mathcal A$ we have $\mathrm{Ext}^n(A,B)=0$ for all $n<0$
and $\mathrm{Ext}^0(A,B)=\mathrm{Hom}_{\mathcal A}(A,B)$.
:::

:::{prf:proof}
We have $H^k(Y[n])=H^{k+n}(Y)$, which is zero for all $k<b-n$. If $n<b-a$, then $a<b-n$, and there
are no morphisms $X\to Y[n]$ except zero by {prf:ref}`thm-truncations-in-the-derived-category`(2).
If $n=b-a$, then $H^k(Y[n])=0$ for all $k<a$, and $H^a$ is a bijection from
$\mathrm{Hom}_{\mathrm D(\mathcal A)}(X,Y[n])$ to $\mathrm{Hom}_{\mathcal A}(H^a(X),H^b(Y))$ by
{prf:ref}`thm-objects-in-the-derived-category`(1). For objects of $\mathcal A$ we have $a=b=0$.
:::

## Extensions

:::{prf:definition} Extensions and their classes
:label: def-class-of-an-extension

Let $A$ and $B$ be objects of $\mathcal A$. An *extension* of $A$ by $B$ is an exact sequence

$$
E\colon\quad0\to B\xrightarrow{\;i\;}M\xrightarrow{\;p\;}A\to0
$$

in $\mathcal A$. Two extensions $0\to B\to M\to A\to0$ and $0\to B\to M'\to A\to0$ are *equivalent*
if there is an isomorphism $M\to M'$ that together with the identities of $A$ and $B$ is a morphism
of exact sequences. The *class* $[E]\in\mathrm{Ext}^1(A,B)$ of $E$ is the connecting morphism
$A\to B[1]$ of the exact sequence in $\mathrm D(\mathcal A)$.

For morphisms $u\colon B\to B'$ and $w\colon A'\to A$ we denote by $u_*E$ and $w^*E$ the extensions
of $A$ by $B'$ and of $A'$ by $B$ that are given by the pushout of $i$ and $u$ and by the pullback
of $p$ and $w$. Let $E'$ be another extension of $A$ by $B$. The *Baer sum* of $E$ and $E'$ is the
extension $\nabla_*\Delta^*(E\oplus E')$ of $A$ by $B$, where $\Delta\colon A\to A\oplus A$ is the
diagonal and $\nabla\colon B\oplus B\to B$ is the sum of the two projections.
:::

:::{prf:proposition} Computation with classes of extensions
:label: prop-classes-of-extensions

Classes of extensions have the following properties.

1. Let $(u,v,w)$ be a morphism from an extension $E$ of $A$ by $B$ to an extension $E'$ of $A'$ by
   $B'$. Then $u\circ[E]=[E']\circ w$ in $\mathrm{Ext}^1(A,B')$.
2. We have $[u_*E]=u\circ[E]$ and $[w^*E]=[E]\circ w$ for all $u\colon B\to B'$ and $w\colon A'\to A$.
3. We have $[E]=0$ if and only if the exact sequence $E$ splits.
4. The class of the Baer sum of $E$ and $E'$ is $[E]+[E']$.
:::

:::{prf:proof}
(1) and (3) These are {prf:ref}`thm-triangle-of-a-short-exact-sequence`(2) and (4).

(2) There is a morphism of exact sequences from $E$ to $u_*E$ with the first component $u$ and the
third component $1_A$, and one from $w^*E$ to $E$ with the first component $1_B$ and the third
component $w$. So the assertion follows from (1).

(4) The projections of the direct sum define morphisms of exact sequences from $E\oplus E'$ to $E$
and to $E'$. Let $\pi_1$ and $\pi_2$ denote the projections of $A\oplus A$ and those of $B\oplus B$,
and let $\iota_1$ and $\iota_2$ be the injections. By (1) we have
$\pi_1\circ[E\oplus E']=[E]\circ\pi_1$ and $\pi_2\circ[E\oplus E']=[E']\circ\pi_2$. Hence

$$
[E\oplus E']=\iota_1\circ[E]\circ\pi_1+\iota_2\circ[E']\circ\pi_2.
$$

Since $\nabla\iota_k=1$ and $\pi_k\Delta=1$, the class of the Baer sum is
$\nabla\circ[E\oplus E']\circ\Delta=[E]+[E']$ by (2).
:::

:::{prf:theorem} Classification of extensions
:label: thm-extensions-and-ext

Let $A$ and $B$ be objects of $\mathcal A$. The map $E\mapsto[E]$ is a bijection from the set of
equivalence classes of extensions of $A$ by $B$ to $\mathrm{Ext}^1(A,B)$. So the Baer sum defines
the structure of an abelian group on the set of equivalence classes, and the class of the split
extension is its zero element.
:::

:::{prf:proof}
Equivalent extensions have the same class by {prf:ref}`prop-classes-of-extensions`(1). Let $E$ and
$E'$ be extensions of $A$ by $B$ with the middle objects $M$ and $M'$ and with $[E]=[E']$. By the
axiom on morphisms of triangles for the rotated triangles there is a morphism $v\colon M\to M'$ of
$\mathrm D(\mathcal A)$ such that $(1,v,1)$ is a morphism from the triangle of $E$ to the triangle
of $E'$. The functor $\mathcal A\to\mathrm D(\mathcal A)$ is fully faithful by
{prf:ref}`thm-objects-in-the-derived-category`(2). So $v$ is a morphism of $\mathcal A$, and
$(1,v,1)$ is a morphism of exact sequences. It is an isomorphism by the five lemma
({prf:ref}`thm-five-lemma`). So $E$ and $E'$ are equivalent.

Let $\xi\in\mathrm{Ext}^1(A,B)$. The morphism $\xi\colon A\to B[1]$ is the third morphism of a
distinguished triangle $B\to Z\to A\xrightarrow{\xi}B[1]$ of $\mathrm D(\mathcal A)$. Its long exact
cohomology sequence shows that $H^k(Z)=0$ for all $k\ne0$ and that the sequence

$$
E\colon\quad0\to B\to H^0(Z)\to A\to0
$$

is exact. By {prf:ref}`thm-objects-in-the-derived-category`(2) we may assume that $Z$ is the object
$M=H^0(Z)$ of $\mathcal A$ and that the first two morphisms of the triangle are those of $E$. The
triangle of $E$ and the given triangle have the same first two morphisms. So there is a morphism
$(1,1,c)$ from the first one to the second one, with a morphism $c\colon A\to A$ such that $cp=p$
and $\xi c=[E]$. Since $p\colon M\to A$ is an epimorphism of $\mathcal A$, we have $c=1$ and
$\xi=[E]$.

The last assertion follows from {prf:ref}`prop-classes-of-extensions`(3) and (4).
:::

:::{prf:theorem} Long exact sequences of Ext groups
:label: thm-long-exact-sequences-of-ext

Exact sequences in $\mathcal A$ give the following long exact sequences.

1. Let $E\colon0\to B'\to B\to B''\to0$ be an exact sequence in $\mathcal A$, and let $X$ be an object
   of $\mathrm D(\mathcal A)$. The sequence

   $$
   \begin{aligned}
   \cdots\to\mathrm{Ext}^n(X,B')&\to\mathrm{Ext}^n(X,B)\to\mathrm{Ext}^n(X,B'')\\
   &\xrightarrow{\;\partial\;}\mathrm{Ext}^{n+1}(X,B')\to\cdots
   \end{aligned}
   $$

   with $\partial(\alpha)=[E]\circ\alpha$ is exact.
2. Let $E\colon0\to A'\to A\to A''\to0$ be an exact sequence in $\mathcal A$, and let $Y$ be an object
   of $\mathrm D(\mathcal A)$. The sequence

   $$
   \begin{aligned}
   \cdots\to\mathrm{Ext}^n(A'',Y)&\to\mathrm{Ext}^n(A,Y)\to\mathrm{Ext}^n(A',Y)\\
   &\xrightarrow{\;\partial\;}\mathrm{Ext}^{n+1}(A'',Y)\to\cdots
   \end{aligned}
   $$

   with $\partial(\alpha)=\alpha\circ[E]$ is exact.

The other maps are the compositions with the morphisms of $E$. A morphism of exact sequences induces
a morphism between the long exact sequences, and so does a morphism $X'\to X$ or $Y\to Y'$ of
$\mathrm D(\mathcal A)$. If $X$ or $Y$ is an object of $\mathcal A$, then the groups with $n<0$ are
zero.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-triangle-of-a-short-exact-sequence` the sequence $E$ is part of the
distinguished triangle $B'\to B\to B''\to B'[1]$ with the third morphism $[E]$. The functor
$\mathrm{Hom}_{\mathrm D(\mathcal A)}(X,-)$ maps it and its rotations to exact sequences by
{prf:ref}`thm-representable-exactness-for-triangles`. The third morphism maps
$\alpha\colon X\to B''[n]$ to $[E][n]\,\alpha=[E]\circ\alpha$. The rotations contain signs, which
change neither kernels nor images.

(2) We apply the functors $\mathrm{Hom}_{\mathrm D(\mathcal A)}(-,Y[n])$ to the triangle. The third
morphism maps $\alpha[1]\colon A'[1]\to Y[n+1]$ to $\alpha[1]\,[E]=\alpha\circ[E]$.

The compatibility with morphisms follows from the associativity of the composition and from
{prf:ref}`prop-classes-of-extensions`(1). The last assertion is {prf:ref}`prop-ext-in-low-degrees`.
:::

## Higher extensions, projective objects, and injective objects

:::{prf:theorem} Elements of higher degree as products of extensions
:label: thm-higher-extensions

Let $A$ and $B$ be objects of $\mathcal A$, let $n\ge1$, and let $\alpha\in\mathrm{Ext}^n(A,B)$.

1. There are an epimorphism $p\colon M\to A$ in $\mathcal A$ with $\alpha\circ p=0$ and a monomorphism
   $i\colon B\to N$ in $\mathcal A$ with $i\circ\alpha=0$.
2. There are objects $K_0=A,K_1,\dots,K_n=B$ and extensions $E_k\colon0\to K_k\to M_k\to K_{k-1}\to0$
   for $k=1,\dots,n$ with

   $$
   \alpha=[E_n]\circ\cdots\circ[E_2]\circ[E_1].
   $$

The extensions in (2) form an exact sequence $0\to B\to M_n\to\cdots\to M_1\to A\to0$, and every
exact sequence of this form arises from extensions $E_k$ in this way.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-fractions-with-bounds` we have $\alpha=\gamma(f)\gamma(s)^{-1}$ with a
quasi-isomorphism $s\colon W\to A[0]$ and a morphism $f\colon W\to B[n]$ of complexes such that
$W^k=0$ for all $k>0$. Since $H^0(W)$ is the cokernel of $W^{-1}\to W^0$, the morphism
$p=s^0\colon W^0\to A$ is an epimorphism. Let $j\colon W^0[0]\to W$ be the inclusion of the stupid
truncation $\sigma^{\ge0}W$. Then $sj=p$ as morphisms of complexes, and

$$
\alpha\circ p=\gamma(f)\gamma(s)^{-1}\gamma(sj)=\gamma(fj).
$$

The complex $B[n]$ is concentrated in the degree $-n<0$. So $fj=0$ and $\alpha\circ p=0$. The proof
of the second assertion is dual. We write $\alpha=\gamma(t)^{-1}\gamma(g)$ with a quasi-isomorphism
$t\colon B[n]\to W$ and a morphism $g\colon A[0]\to W$ such that $W^k=0$ for all $k<-n$. Then
$i=t^{-n}\colon B\to W^{-n}$ is a monomorphism, and $i\circ\alpha$ is given by the composite of $g$
and the projection of $W$ to the stupid truncation $W^{-n}[n]$, which is zero.

(2) We use induction on $n$. For $n=1$ this is {prf:ref}`thm-extensions-and-ext`. Let $n\ge2$, let
$p\colon M_1\to A$ be an epimorphism with $\alpha\circ p=0$, and let
$E_1\colon0\to K_1\to M_1\to A\to0$ be the extension with the kernel $K_1$ of $p$. By
{prf:ref}`thm-long-exact-sequences-of-ext`(2) there is an element
$\beta\in\mathrm{Ext}^{n-1}(K_1,B)$ with $\alpha=\beta\circ[E_1]$, and the induction hypothesis
applies to $\beta$.

An exact sequence $0\to B\to M_n\to\cdots\to M_1\to A\to0$ splits into the extensions $E_k$, where
$K_k$ is the image of $M_{k+1}\to M_k$ for $0<k<n$. Conversely the extensions $E_k$ define the
morphisms $M_{k+1}\to K_k\to M_k$ of an exact sequence.
:::

:::{prf:theorem} Projective and injective objects and Ext groups
:label: thm-projective-objects-and-ext

For an object $P$ of $\mathcal A$ the following conditions are equivalent.

1. The object $P$ is projective.
2. We have $\mathrm{Ext}^n(P,B)=0$ for all objects $B$ of $\mathcal A$ and all $n\ge1$.
3. We have $\mathrm{Ext}^1(P,B)=0$ for all objects $B$ of $\mathcal A$.

Dually, an object $I$ of $\mathcal A$ is injective if and only if $\mathrm{Ext}^n(A,I)=0$ for all
objects $A$ of $\mathcal A$ and all $n\ge1$, and if and only if $\mathrm{Ext}^1(A,I)=0$ for all
objects $A$ of $\mathcal A$.
:::

:::{prf:proof}
Let $P$ be projective, and let $\alpha\in\mathrm{Ext}^n(P,B)$ with $n\ge1$. By
{prf:ref}`thm-higher-extensions`(1) there is an epimorphism $p\colon M\to P$ with $\alpha\circ p=0$.
Since $P$ is projective, there is a morphism $s\colon P\to M$ with $ps=1$. Hence
$\alpha=\alpha\circ p\circ s=0$. So (1) implies (2), and (2) implies (3).

Suppose that (3) holds. Let $q\colon M\to N$ be an epimorphism with the kernel $K$. The sequence

$$
\mathrm{Hom}_{\mathcal A}(P,M)\to\mathrm{Hom}_{\mathcal A}(P,N)\to\mathrm{Ext}^1(P,K)
$$

is exact by {prf:ref}`thm-long-exact-sequences-of-ext`(1), and the last group is zero. So every
morphism $P\to N$ factors through $q$, and $P$ is projective. The proof for injective objects is the
same with the second assertion of {prf:ref}`thm-higher-extensions`(1) and with
{prf:ref}`thm-long-exact-sequences-of-ext`(2).
:::

:::{prf:corollary} Dimension shifting
:label: cor-dimension-shifting

Let $E\colon0\to K\to P\to A\to0$ be an exact sequence in $\mathcal A$ with a projective object $P$,
and let $B$ be an object of $\mathcal A$.

1. For $n\ge1$ the map $\mathrm{Ext}^n(K,B)\to\mathrm{Ext}^{n+1}(A,B)$, $\beta\mapsto\beta\circ[E]$, is
   an isomorphism.
2. The map $\mathrm{Hom}_{\mathcal A}(K,B)\to\mathrm{Ext}^1(A,B)$, $u\mapsto u\circ[E]=[u_*E]$, is
   surjective, and its kernel consists of the restrictions of the morphisms $P\to B$ to $K$.

Dually, for an exact sequence $E\colon0\to B\to I\to C\to0$ with an injective object $I$ the map
$\mathrm{Ext}^n(A,C)\to\mathrm{Ext}^{n+1}(A,B)$, $\alpha\mapsto[E]\circ\alpha$, is an isomorphism
for $n\ge1$ and surjective for $n=0$, with the image of $\mathrm{Hom}_{\mathcal A}(A,I)$ as its
kernel in degree $0$.
:::

:::{prf:proof}
This follows from the exact sequences of {prf:ref}`thm-long-exact-sequences-of-ext`, since
$\mathrm{Ext}^n(P,B)=0$ and $\mathrm{Ext}^n(A,I)=0$ for all $n\ge1$ by
{prf:ref}`thm-projective-objects-and-ext`. The equation in (2) is
{prf:ref}`prop-classes-of-extensions`(2).
:::

:::{prf:theorem} Ext groups by resolutions
:label: thm-ext-by-resolutions

Let $X$ and $Y$ be complexes in $\mathcal A$, and let $A$ and $B$ be objects of $\mathcal A$.

1. If $Y\to I$ is a K-injective resolution and $P\to X$ is a K-projective resolution, then there are
   isomorphisms

   $$
   \begin{gathered}
   \mathrm{Ext}^n(X,Y)\cong\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,I[n])\cong H^n(\mathrm{Hom}^\bullet(X,I)),\\
   \mathrm{Ext}^n(X,Y)\cong\mathrm{Hom}_{\mathrm K(\mathcal A)}(P,Y[n])\cong H^n(\mathrm{Hom}^\bullet(P,Y)).
   \end{gathered}
   $$
2. If $\cdots\to P_1\to P_0\to A\to0$ is an exact sequence with projective objects $P_k$, then
   $\mathrm{Ext}^n(A,B)$ is isomorphic to the cohomology in degree $n$ of the complex
   $\mathrm{Hom}_{\mathcal A}(P_0,B)\to\mathrm{Hom}_{\mathcal A}(P_1,B)\to\cdots$.
3. If $0\to B\to I^0\to I^1\to\cdots$ is an exact sequence with injective objects $I^k$, then
   $\mathrm{Ext}^n(A,B)$ is isomorphic to the cohomology in degree $n$ of the complex
   $\mathrm{Hom}_{\mathcal A}(A,I^0)\to\mathrm{Hom}_{\mathcal A}(A,I^1)\to\cdots$.
4. If $\mathcal A$ has enough injectives, then $\mathrm{Ext}^n(A,-)$ is isomorphic to the $n$th higher
   derived functor of the functor $\mathrm{Hom}_{\mathcal A}(A,-)$ from $\mathcal A$ to the category of
   abelian groups.
5. If $\mathcal A$ is the category of left modules over a ring $R$, then $\mathrm{Ext}^n(A,B)$ is
   isomorphic to the group $\mathrm{Ext}^n_R(A,B)$ of {prf:ref}`def-tor-ext`.
:::

:::{prf:proof}
(1) The resolution $Y\to I$ is an isomorphism in $\mathrm D(\mathcal A)$, and $I[n]$ is K-injective.
So $\mathrm{Ext}^n(X,Y)\cong\mathrm{Hom}_{\mathrm D(\mathcal A)}(X,I[n])$, and this group is
isomorphic to $\mathrm{Hom}_{\mathrm K(\mathcal A)}(X,I[n])$ by
{prf:ref}`thm-morphisms-to-k-injective-complexes`. The second isomorphism is
{prf:ref}`thm-cohomology-of-complexes-of-morphisms`(3). The proof for $P$ is the same with the dual
assertion of {prf:ref}`thm-morphisms-to-k-injective-complexes`.

(2) Let $P$ be the complex with the objects $P^{-k}=P_k$. The morphism $P_0\to A$ defines a
quasi-isomorphism $P\to A[0]$ by {prf:ref}`prop-complexes-in-one-degree`, and $P$ is K-projective by
{prf:ref}`thm-bounded-below-complexes-of-injectives`(2). By
{prf:ref}`prop-complexes-of-morphisms-in-one-degree`(2) the complex $\mathrm{Hom}^\bullet(P,B)$
consists of the groups $\mathrm{Hom}_{\mathcal A}(P_n,B)$ with the given differentials up to signs.
The signs change neither kernels nor images.

(3) The complex $I$ of the objects $I^k$ is K-injective, and $B\to I^0$ defines a quasi-isomorphism
$B[0]\to I$. The complex $\mathrm{Hom}^\bullet(A,I)$ is the given one by
{prf:ref}`prop-complexes-of-morphisms-in-one-degree`(1).

(4) There is a resolution $B\to I$ by injective objects
({prf:ref}`thm-injective-resolutions-of-complexes`). By (3) and
{prf:ref}`thm-higher-derived-functors`(1) both groups are the cohomology of the complex
$\mathrm{Hom}_{\mathcal A}(A,I)$. A morphism $B\to B'$ extends to a morphism of the resolutions,
which is unique up to homotopy. So the isomorphisms are natural in $B$.

(5) This is (2), since $\mathrm{Ext}^n_R(A,B)$ is defined by the same complex.
:::

## Exact functors

:::{prf:theorem} Exact functors and Ext groups
:label: thm-exact-functors-and-ext

Let $F\colon\mathcal A\to\mathcal B$ be an exact functor.

1. For all $X$, $Y$, and $n$ the functor $\mathrm D(F)$ defines a homomorphism

   $$
   F\colon\mathrm{Ext}^n_{\mathcal A}(X,Y)\to\mathrm{Ext}^n_{\mathcal B}(F(X),F(Y)).
   $$

   These homomorphisms are compatible with the composition, and $F([E])=[F(E)]$ for every extension $E$
   in $\mathcal A$. A natural transformation $\eta\colon F\to F'$ of exact functors satisfies

   $$
   \eta_Y\circ F(\alpha)=F'(\alpha)\circ\eta_X
   $$

   for all $\alpha\in\mathrm{Ext}^n_{\mathcal A}(X,Y)$.
2. Suppose that $F$ has a right adjoint $G\colon\mathcal B\to\mathcal A$ that is an exact functor, and
   let $\eta\colon1\to GF$ and $\varepsilon\colon FG\to1$ be the unit and the counit. For objects $A$
   of $\mathcal A$ and $B$ of $\mathcal B$ the maps $\beta\mapsto G(\beta)\circ\eta_A$ and
   $\alpha\mapsto\varepsilon_B\circ F(\alpha)$ are isomorphisms

   $$
   \mathrm{Ext}^n_{\mathcal B}(F(A),B)\cong\mathrm{Ext}^n_{\mathcal A}(A,G(B))
   $$

   that are inverse to each other.
3. Suppose that $F$ is fully faithful. If $\mathcal A$ has enough projectives and $F$ preserves
   projective objects, or if $\mathcal A$ has enough injectives and $F$ preserves injective objects,
   then $F\colon\mathrm{Ext}^n_{\mathcal A}(A,A')\to\mathrm{Ext}^n_{\mathcal B}(F(A),F(A'))$ is an
   isomorphism for all objects $A$ and $A'$ of $\mathcal A$ and all $n$.
:::

:::{prf:proof}
(1) The functor $\mathrm D(F)$ is additive and commutes with the shifts. By
{prf:ref}`thm-exact-functors-and-derived-categories`(1) it maps the connecting morphism of an exact
sequence to that of its image, and the last assertion is part (2) of the same theorem, since the
component of $\mathrm D(\eta)$ at $Y[n]$ is $\eta_Y[n]$.

(2) By (1) for the natural transformations $\eta$ and $\varepsilon$ and by the triangle identities
of {prf:ref}`thm-adjunction-unit-counit` we have

$$
\begin{gathered}
G(\varepsilon_B\circ F(\alpha))\circ\eta_A=G(\varepsilon_B)\circ GF(\alpha)\circ\eta_A=G(\varepsilon_B)\circ\eta_{G(B)}\circ\alpha=\alpha,\\
\varepsilon_B\circ F(G(\beta)\circ\eta_A)=\varepsilon_B\circ FG(\beta)\circ F(\eta_A)=\beta\circ\varepsilon_{F(A)}\circ F(\eta_A)=\beta.
\end{gathered}
$$

(3) For $n\le0$ this follows from {prf:ref}`prop-ext-in-low-degrees`. Suppose that $\mathcal A$ has
enough projectives and that $F$ preserves projective objects. Let $E\colon0\to K\to P\to A\to0$ be
an exact sequence with a projective object $P$. The image $F(E)$ is an exact sequence with the
projective object $F(P)$. By (1) the square

$$
\begin{array}{ccc}
\mathrm{Ext}^{n-1}_{\mathcal A}(K,A')&\to&\mathrm{Ext}^n_{\mathcal A}(A,A')\\
\downarrow&&\downarrow\\
\mathrm{Ext}^{n-1}_{\mathcal B}(F(K),F(A'))&\to&\mathrm{Ext}^n_{\mathcal B}(F(A),F(A'))
\end{array}
$$

commutes, where the horizontal maps are $\beta\mapsto\beta\circ[E]$ and
$\beta\mapsto\beta\circ[F(E)]$. For $n\ge2$ they are isomorphisms by
{prf:ref}`cor-dimension-shifting`(1). So the assertion for $n$ follows from the assertion for $n-1$
and the object $K$. For $n=1$ the horizontal maps are surjective, and their kernels are the images
of $\mathrm{Hom}_{\mathcal A}(P,A')$ and $\mathrm{Hom}_{\mathcal B}(F(P),F(A'))$, which correspond
to each other. So the assertion for $n=1$ follows from the assertion for $n=0$. The proof for
injective objects is dual.
:::

:::{prf:example} Extensions of cyclic groups
:label: ex-ext-groups

The following Ext groups are computed by projective and injective objects.

1. Let $m\ge1$ be an integer, and let $B$ be an abelian group. By {prf:ref}`cor-dimension-shifting` for
   the exact sequence $0\to\mathbb Z\xrightarrow{m}\mathbb Z\to\mathbb Z/m\to0$ we have
   $\mathrm{Ext}^1(\mathbb Z/m,B)\cong B/mB$ and $\mathrm{Ext}^n(\mathbb Z/m,B)=0$ for all $n\ge2$. For
   a prime number $p$ the group $\mathrm{Ext}^1(\mathbb Z/p,\mathbb Z/p)$ has $p$ elements. The middle
   group of an extension of $\mathbb Z/p$ by $\mathbb Z/p$ that does not split is isomorphic to
   $\mathbb Z/p^2$. So $p-1$ extensions that are not equivalent to each other have isomorphic middle
   groups.
2. In the category of modules over the ring $\mathbb Z/4$ let
   $y\in\mathrm{Ext}^1(\mathbb Z/2,\mathbb Z/2)$ be the class of the extension
   $E\colon0\to\mathbb Z/2\to\mathbb Z/4\to\mathbb Z/2\to0$. Then

   $$
   \mathrm{Ext}^n(\mathbb Z/2,\mathbb Z/2)=\{0,y^n\}\quad\text{and}\quad y^n\ne0\quad\text{for all }n\ge0.
   $$

   So the graded ring $\bigoplus_n\mathrm{Ext}^n(\mathbb Z/2,\mathbb Z/2)$ is the polynomial ring
   $(\mathbb Z/2)[y]$. To see this, consider the exact sequences

   $$
   \begin{aligned}
   \mathrm{Ext}^n(\mathbb Z/2,\mathbb Z/4)&\to\mathrm{Ext}^n(\mathbb Z/2,\mathbb Z/2)\xrightarrow{\;y\circ\;}\mathrm{Ext}^{n+1}(\mathbb Z/2,\mathbb Z/2)\\
   &\to\mathrm{Ext}^{n+1}(\mathbb Z/2,\mathbb Z/4).
   \end{aligned}
   $$

   The module $\mathbb Z/4$ is injective by {prf:ref}`ex-k-injective-complexes`. So the last group is
   zero for $n\ge0$ and the first one for $n\ge1$. For $n=0$ the first homomorphism is zero, since the
   image of every homomorphism $\mathbb Z/2\to\mathbb Z/4$ is contained in $2\mathbb Z/4$. Hence the
   multiplication by $y$ is an isomorphism for all $n\ge0$. For abelian groups instead of modules over
   $\mathbb Z/4$ the group $\mathrm{Ext}^2(\mathbb Z/2,\mathbb Z/2)$ is zero by (1).
:::

% history

The group of the extensions of abelian groups was studied by Baer in 1934, who defined the addition
of extensions, and Eilenberg and Mac Lane gave the group the name Ext in 1942, in a paper on the
universal coefficient problem for cohomology (Sections 1.4 and 2.1 of {cite}`Weibel1999`). The
groups $\mathrm{Ext}^n$ for modules over a ring are defined as derived functors in the book of
Cartan and Eilenberg (Chapter VI, Section 1 of {cite}`CartanEilenberg1956`), which also contains the
classification of extensions by $\mathrm{Ext}^1$ (Chapter XIV, Theorem 1.1 of
{cite}`CartanEilenberg1956`). The proof there, like the one in the book of Weibel (Theorem 3.4.3 of
{cite}`Weibel1994`), uses a projective module that maps onto the first module. According to Weibel,
Yoneda defined the groups $\mathrm{Ext}^n$ by long exact sequences in 1954 (Section 4 of
{cite}`Weibel1999`). Mac Lane develops the theory for modules with this definition, in which the
composition is the splicing of exact sequences (Chapter III, Section 5 of {cite}`MacLane1995`).

Verdier defines the groups for complexes in an abelian category by the derived category (Chapter
III, 1.2.5 of {cite}`Verdier1996`) and states, leaving the proof to the reader, that in degree $n$
they consist of the equivalence classes of exact sequences of length $n$ (Chapter III, Proposition
3.2.2 of {cite}`Verdier1996`). An exact sequence gives a morphism in the derived category directly,
by a quasi-isomorphism and a morphism of complexes, and Verdier computes the sign by which this
morphism differs from the product of the classes of short exact sequences (Chapter III, 3.2.6 of
{cite}`Verdier1996`). The Stacks Project constructs an exact sequence of length $n$ from a fraction
that represents a given element (Tag 06XU of {cite}`StacksProject`). Hartshorne's notes contain the
long exact sequences and the comparison with the definition by injective resolutions (Chapter I,
Proposition 6.1, Theorem 6.4, and Corollary 6.5 of {cite}`Hartshorne1966`). The definition by the
derived category and the long exact sequences need neither enough projectives nor enough injectives.

% formalisation-note

In Mathlib the Ext groups of the objects of an abelian category are defined in
`Mathlib/Algebra/Homology/DerivedCategory/Ext/Basic.lean` by morphisms in the derived category, for
degrees that are natural numbers. The classes of short exact sequences are in the file
`ExtClass.lean` of the same directory, the long exact sequences in `ExactSequences.lean`, the
vanishing for projective and injective objects in `EnoughProjectives.lean` and
`EnoughInjectives.lean`, and exact functors and adjunctions in `Map.lean`, `MapAdjunction.lean`, and
`MapBijective.lean`. The files are by Joël Riou, except for `Map.lean`, by Nailin Guan, Jingting
Wang, and Joël Riou, and `MapBijective.lean`, by Nailin Guan. The comparison with resolutions is in
`Mathlib/CategoryTheory/Abelian/Projective/Ext.lean` and
`Mathlib/CategoryTheory/Abelian/Injective/Ext.lean`, by Joël Riou, and the isomorphisms with the
cohomology of complexes of morphisms and with derived functors are linked to files of the same names
in `TauCeti/CategoryTheory/Abelian`. The classification of extensions, the Baer sum, and the
decomposition of elements of higher degree were not found in Mathlib. Tau Ceti contains the rules
for classes of extensions in the files `BaerSum.lean` and `Realization.lean` of
`TauCeti/Algebra/Homology/Ext`, and it proves the classification for objects that are quotients of
projective objects in `TauCeti/CategoryTheory/Exact/YonedaExt/Abelian/Derived.lean`.
