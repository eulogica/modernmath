(sec-spectral-sequences)=
# Spectral sequences

A spectral sequence is a sequence of families of objects with differentials in which every family is
the cohomology of the preceding one. It often starts with objects that are known and approaches the
cohomology of a complex. For example, let $X$ be a complex with a subcomplex $X'$. The spectral
sequence of the filtration $X\supseteq X'\supseteq0$ starts with the cohomology of $X/X'$ and of
$X'$, its only nonzero differential is the connecting morphism $H^n(X/X')\to H^{n+1}(X')$, and it
ends with the kernels and cokernels of this morphism, from which $H^n(X)$ is obtained by an
extension.

This page contains the following statements.

- {prf:ref}`def-spectral-sequence` and {prf:ref}`prop-morphisms-of-spectral-sequences` introduce
  spectral sequences and their morphisms.
- {prf:ref}`def-convergent-spectral-sequence` describes convergence.
  {prf:ref}`thm-comparison-of-convergent-spectral-sequences` compares convergent spectral sequences,
  and {prf:ref}`prop-two-columns-and-two-rows` and {prf:ref}`thm-exact-sequence-of-low-degree` derive
  exact sequences from them.
- {prf:ref}`def-spectral-object` introduces spectral objects, which consist of long exact sequences
  for all pairs of indices. {prf:ref}`def-terms-of-a-spectral-object`,
  {prf:ref}`prop-terms-of-a-spectral-object`, and {prf:ref}`thm-differentials-of-a-spectral-object`
  describe their terms and differentials.
- {prf:ref}`thm-spectral-sequence-of-a-spectral-object` and
  {prf:ref}`thm-convergence-of-the-spectral-sequence-of-a-spectral-object` construct the spectral
  sequence of a spectral object and prove its convergence.
- {prf:ref}`thm-spectral-sequence-of-a-filtered-complex` and
  {prf:ref}`thm-spectral-sequences-of-a-double-complex` treat filtered complexes and double complexes.
- {prf:ref}`thm-spectral-sequence-of-a-derived-functor` and
  {prf:ref}`thm-grothendieck-spectral-sequence` treat derived functors and derived functors of
  composites.
- {prf:ref}`ex-spectral-sequences` shows what a spectral sequence does not determine, and it gives a
  differential on an arbitrary page.

Throughout, $\mathcal A$ is an abelian category ({prf:ref}`def-abelian-category`). The indices are
those of cohomology, so the differentials raise the total degree $p+q$ by one. In proofs we use
generalised elements ({prf:ref}`def-generalised-element`). By {prf:ref}`prop-generalised-elements`
one can argue with them as with elements of modules, if one composes them with an epimorphism onto
their source whenever a preimage is chosen.

## Spectral sequences and convergence

:::{prf:definition} Spectral sequence
:label: def-spectral-sequence

Let $r_0$ be an integer. A *spectral sequence* $E$ in $\mathcal A$ that starts at the page $r_0$
consists of

1. objects $E_r^{p,q}$ of $\mathcal A$ for all integers $r\ge r_0$, $p$, and $q$;
2. morphisms $d_r\colon E_r^{p,q}\to E_r^{p+r,q-r+1}$ with $d_rd_r=0$;
3. isomorphisms from
   $\ker(d_r\colon E_r^{p,q}\to E_r^{p+r,q-r+1})/\operatorname{im}(d_r\colon E_r^{p-r,q+r-1}\to E_r^{p,q})$
   to $E_{r+1}^{p,q}$.

The family $E_r$ with the differentials $d_r$ is the *page* with the number $r$, and $p+q$ is the
*total degree* of $E_r^{p,q}$. A *morphism* $f\colon E\to E'$ of spectral sequences that start at
the same page is a family of morphisms $f_r^{p,q}\colon E_r^{p,q}\to E'^{p,q}_r$ that commute with
the differentials and with the isomorphisms in (3). So $f_{r+1}$ is induced by $f_r$. The spectral
sequence $E$ lies in the *first quadrant* if $E_{r_0}^{p,q}=0$ whenever $p<0$ or $q<0$.
:::

:::{prf:proposition} Later pages of a spectral sequence
:label: prop-morphisms-of-spectral-sequences

Let $E$ and $E'$ be spectral sequences in $\mathcal A$ that start at the page $r_0$, and let
$r\ge r_0$.

1. The object $E_s^{p,q}$ is a subquotient of $E_r^{p,q}$ for all $s\ge r$. In particular, if
   $E_r^{p,q}=0$, then $E_s^{p,q}=0$ for all $s\ge r$.
2. Let $f\colon E\to E'$ be a morphism such that $f_r^{p,q}$ is an isomorphism for all $p$ and $q$.
   Then $f_s^{p,q}$ is an isomorphism for all $s\ge r$, $p$, and $q$.
3. If the differentials from $E_r^{p,q}$ and to $E_r^{p,q}$ are zero, then the isomorphism in
   {prf:ref}`def-spectral-sequence`(3) is an isomorphism $E_r^{p,q}\cong E_{r+1}^{p,q}$. If $E$ lies in
   the first quadrant, this is the case for all $r>\max(p,q+1)$.
:::

:::{prf:proof}
(1) and (2) follow by induction from the case $s=r+1$, which is contained in the definition.

(3) The first assertion is clear. By (1) the objects $E_r^{p,q}$ with $p<0$ or $q<0$ are zero if $E$
lies in the first quadrant. The target of $d_r$ on $E_r^{p,q}$ has the second index $q-r+1$, and the
source of the differential to $E_r^{p,q}$ has the first index $p-r$.
:::

:::{prf:definition} Convergent spectral sequence
:label: def-convergent-spectral-sequence

A *finite decreasing filtration* of an object $H$ of $\mathcal A$ is a family of subobjects $F^pH$
for $p\in\mathbb Z$ with $F^{p+1}H\subseteq F^pH$ for all $p$ such that $F^aH=H$ and $F^bH=0$ for
some integers $a$ and $b$.

Let $E$ be a spectral sequence in $\mathcal A$. Suppose that for all $p$ and $q$ there is an integer
$r(p,q)$ such that the differentials from $E_r^{p,q}$ and to $E_r^{p,q}$ are zero for all
$r\ge r(p,q)$. We identify the objects $E_r^{p,q}$ for $r\ge r(p,q)$ by the isomorphisms of
{prf:ref}`prop-morphisms-of-spectral-sequences`(3) and write $E_\infty^{p,q}$ for this object. The
spectral sequence *converges* to a family $(H^n)_{n\in\mathbb Z}$ of objects of $\mathcal A$ if
finite decreasing filtrations of the objects $H^n$ and isomorphisms

$$
E_\infty^{p,q}\cong F^pH^{p+q}/F^{p+1}H^{p+q}
$$

are given for all $p$ and $q$. We write $E_r^{p,q}\Rightarrow H^{p+q}$ for a convergent spectral
sequence. A *morphism* from it to another convergent spectral sequence
$E'^{p,q}_r\Rightarrow H'^{p+q}$ consists of a morphism $f\colon E\to E'$ of spectral sequences and
morphisms $h^n\colon H^n\to H'^n$ that map $F^pH^n$ to $F^pH'^n$ and are compatible with the
isomorphisms.
:::

:::{prf:theorem} Comparison of convergent spectral sequences
:label: thm-comparison-of-convergent-spectral-sequences

Let $E_r^{p,q}\Rightarrow H^{p+q}$ be a convergent spectral sequence in $\mathcal A$.

1. Let $(f,h)$ be a morphism from it to a convergent spectral sequence
   $E'^{p,q}_r\Rightarrow H'^{p+q}$. If $f_r^{p,q}$ is an isomorphism for some $r$ and for all $p$ and
   $q$, then $h^n\colon H^n\to H'^n$ is an isomorphism for all $n$, and it maps $F^pH^n$ isomorphically
   onto $F^pH'^n$.
2. Let $\mathcal S$ be a class of objects of $\mathcal A$ that contains $0$ and is closed under
   isomorphisms, subobjects, quotients, and extensions. If for some $n$ and some $r$ the objects
   $E_r^{p,q}$ with $p+q=n$ belong to $\mathcal S$, then $H^n$ belongs to $\mathcal S$. In particular
   $H^n=0$ if $E_r^{p,q}=0$ for all $p$ and $q$ with $p+q=n$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-morphisms-of-spectral-sequences`(2) the morphisms
$E_\infty^{p,q}\to E'^{p,q}_\infty$ are isomorphisms. We have $F^pH^n=F^pH'^n=0$ for large $p$. By
descending induction on $p$ and the five lemma for the exact sequences

$$
0\to F^{p+1}H^n\to F^pH^n\to E_\infty^{p,n-p}\to0
$$

the morphisms $F^pH^n\to F^pH'^n$ are isomorphisms for all $p$. For small $p$ this is $h^n$.

(2) The objects $E_\infty^{p,n-p}$ are subquotients of objects of $\mathcal S$ by
{prf:ref}`prop-morphisms-of-spectral-sequences`(1). By the same exact sequences and descending
induction all $F^pH^n$ belong to $\mathcal S$.
:::

:::{prf:proposition} Spectral sequences with two columns or two rows
:label: prop-two-columns-and-two-rows

Let $E_r^{p,q}\Rightarrow H^{p+q}$ be a convergent spectral sequence in $\mathcal A$ that starts at
a page $r_0\le2$.

1. If $E_2^{p,q}=0$ for all $q\ne0$, then $H^n\cong E_2^{n,0}$ for all $n$. If $E_2^{p,q}=0$ for all
   $p\ne0$, then $H^n\cong E_2^{0,n}$ for all $n$.
2. If $E_2^{p,q}=0$ for all $p\notin\{0,1\}$, then there are exact sequences

   $$
   0\to E_2^{1,n-1}\to H^n\to E_2^{0,n}\to0.
   $$
3. If $E_2^{p,q}=0$ for all $q\notin\{0,1\}$, then there is a long exact sequence

   $$
   \cdots\to E_2^{n,0}\to H^n\to E_2^{n-1,1}\xrightarrow{\;d_2\;}E_2^{n+1,0}\to H^{n+1}\to E_2^{n,1}\to\cdots.
   $$
:::

:::{prf:proof}
For $r\ge2$ the differential $d_r$ raises $p$ by $r\ge2$ and lowers $q$ by $r-1\ge1$. So under the
assumptions of (1) and (2) all $d_r$ with $r\ge2$ are zero, and $E_\infty^{p,q}=E_2^{p,q}$. In (1)
the filtration of $H^n$ has only one nonzero quotient, namely $E_2^{n,0}$ or $E_2^{0,n}$. In (2) it
has at most the quotients $H^n/F^1H^n\cong E_2^{0,n}$ and $F^1H^n\cong E_2^{1,n-1}$.

(3) Only $d_2\colon E_2^{n-1,1}\to E_2^{n+1,0}$ can be nonzero. So $E_\infty^{n-1,1}$ is the kernel
of this morphism, and $E_\infty^{n+1,0}$ is its cokernel. The filtration of $H^n$ has at most the
quotients $H^n/F^nH^n\cong E_\infty^{n-1,1}$ and $F^nH^n\cong E_\infty^{n,0}$. The composites
$E_2^{n,0}\to E_\infty^{n,0}\to H^n$ and $H^n\to E_\infty^{n-1,1}\to E_2^{n-1,1}$ are the morphisms
of the exact sequence.
:::

:::{prf:theorem} Exact sequence of low degree
:label: thm-exact-sequence-of-low-degree

Let $E_r^{p,q}\Rightarrow H^{p+q}$ be a convergent spectral sequence in $\mathcal A$ that starts at
a page $r_0\le2$, and suppose that $E_2^{p,q}=0$ whenever $p<0$ or $q<0$.

1. We have $H^n=0$ for $n<0$ and $H^0\cong E_2^{0,0}$. For every $n\ge0$ the object $E_\infty^{n,0}$ is
   a quotient of $E_2^{n,0}$ and isomorphic to the subobject $F^nH^n$ of $H^n$, and $E_\infty^{0,n}$ is
   a subobject of $E_2^{0,n}$ and isomorphic to the quotient $H^n/F^1H^n$. The resulting morphisms

   $$
   E_2^{n,0}\to H^n\qquad\text{and}\qquad H^n\to E_2^{0,n}
   $$

   are called *edge morphisms*.
2. The edge morphisms and the differential $d_2$ form an exact sequence

   $$
   0\to E_2^{1,0}\to H^1\to E_2^{0,1}\xrightarrow{\;d_2\;}E_2^{2,0}\to H^2.
   $$
3. The edge morphisms and the exact sequence in (2) are natural for morphisms of convergent spectral
   sequences.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-morphisms-of-spectral-sequences`(1) we have $E_\infty^{p,n-p}=0$ unless
$0\le p\le n$. So $F^0H^n=H^n$ and $F^{n+1}H^n=0$, and $H^n=0$ if $n<0$. Let $r\ge2$. The
differential $d_r$ is zero on $E_r^{n,0}$, since its target has the second index $1-r<0$. So
$E_{r+1}^{n,0}$ is a quotient of $E_r^{n,0}$. The differential to $E_r^{0,n}$ is zero, since its
source has the first index $-r<0$. So $E_{r+1}^{0,n}$ is a subobject of $E_r^{0,n}$. For $n=0$ both
statements apply, so $E_\infty^{0,0}=E_2^{0,0}$, and $H^0=F^0H^0/F^1H^0\cong E_2^{0,0}$.

(2) The differentials to $E_r^{1,0}$ and from $E_r^{1,0}$ are zero for $r\ge2$, and those from
$E_r^{0,1}$ and to $E_r^{2,0}$ are zero for $r\ge3$. Hence

$$
\begin{gathered}
E_\infty^{1,0}=E_2^{1,0},\qquad E_\infty^{0,1}=\ker(d_2\colon E_2^{0,1}\to E_2^{2,0}),\\
E_\infty^{2,0}=\operatorname{coker}(d_2\colon E_2^{0,1}\to E_2^{2,0}).
\end{gathered}
$$

The sequence $0\to E_\infty^{1,0}\to H^1\to E_\infty^{0,1}\to0$ is exact, and
$E_\infty^{2,0}\to H^2$ is a monomorphism.

(3) A morphism of convergent spectral sequences commutes with $d_2$, with the filtrations, and with
the isomorphisms $E_\infty^{p,q}\cong F^pH^{p+q}/F^{p+1}H^{p+q}$. The edge morphisms are composed of
these isomorphisms, of quotient morphisms, and of inclusions, all of which are natural.
:::

## Spectral objects

:::{prf:definition} Spectral object
:label: def-spectral-object

Let $I$ be a partially ordered set. A *spectral object* $H$ in $\mathcal A$ indexed by $I$ consists
of

1. objects $H^n(i,j)$ of $\mathcal A$ for all $n\in\mathbb Z$ and all $i\le j$ in $I$;
2. morphisms $H^n(i,j)\to H^n(i',j')$ for all $i\le j$ and $i'\le j'$ with $i\le i'$ and $j\le j'$,
   which are the identity for $(i,j)=(i',j')$ and compatible with composition;
3. morphisms $\delta\colon H^n(j,k)\to H^{n+1}(i,j)$ for all $i\le j\le k$, which commute with the
   morphisms in (2) for $i\le i'$, $j\le j'$, and $k\le k'$,

such that for all $i\le j\le k$ the sequence

$$
\cdots\to H^n(i,j)\to H^n(i,k)\to H^n(j,k)\xrightarrow{\;\delta\;}H^{n+1}(i,j)\to H^{n+1}(i,k)\to\cdots
$$

is exact. A *morphism* of spectral objects is a family of morphisms $H^n(i,j)\to H'^n(i,j)$ that
commute with the morphisms in (2) and (3).
:::

For example, let $X$ be a complex in $\mathcal A$ with subcomplexes $X_i$ for $i\in I$ such that
$X_i\subseteq X_j$ for $i\le j$. The objects $H^n(X_j/X_i)$ and the connecting morphisms of the
exact sequences $0\to X_j/X_i\to X_k/X_i\to X_k/X_j\to0$ form a spectral object.

:::{prf:definition} Terms of a spectral object
:label: def-terms-of-a-spectral-object

Let $H$ be a spectral object in $\mathcal A$ indexed by $I$. For $n\in\mathbb Z$ and
$i_0\le i_1\le i_2\le i_3$ in $I$ let

$$
E^n(i_0,i_1,i_2,i_3)=\operatorname{im}\bigl(H^n(i_0,i_2)\to H^n(i_1,i_3)\bigr).
$$
:::

:::{prf:proposition} Terms as cohomology objects
:label: prop-terms-of-a-spectral-object

Let $H$ be a spectral object in $\mathcal A$ indexed by $I$, and let $n$ be an integer.

1. We have $H^n(i,i)=0$ for all $i$ in $I$, and $E^n(i,i,j,j)=H^n(i,j)$ for all $i\le j$.
2. For $i\le j\le k\le l$ the composite
   $H^n(k,l)\xrightarrow{\delta}H^{n+1}(j,k)\xrightarrow{\delta}H^{n+2}(i,j)$ is zero.
3. For $i_0\le i_1\le i_2\le i_3$ the morphism $H^n(i_1,i_2)\to H^n(i_1,i_3)$ induces an isomorphism
   from the homology of

   $$
   H^{n-1}(i_2,i_3)\xrightarrow{\;\delta\;}H^n(i_1,i_2)\xrightarrow{\;\delta\;}H^{n+1}(i_0,i_1)
   $$

   to $E^n(i_0,i_1,i_2,i_3)$.
:::

:::{prf:proof}
(1) The long exact sequence for $i\le i\le i$ contains the exact sequence
$H^n(i,i)\xrightarrow{1}H^n(i,i)\xrightarrow{1}H^n(i,i)$. So $H^n(i,i)=0$. The second assertion
holds because the morphism $H^n(i,j)\to H^n(i,j)$ is the identity.

(2) Since $\delta$ commutes with the morphisms of the indices $(i,k,l)$ and $(j,k,l)$, the first
morphism is the composite of $\delta\colon H^n(k,l)\to H^{n+1}(i,k)$ and
$H^{n+1}(i,k)\to H^{n+1}(j,k)$. The composite of the latter with
$\delta\colon H^{n+1}(j,k)\to H^{n+2}(i,j)$ is zero.

(3) By the long exact sequences, the kernel of the second morphism is the image of $H^n(i_0,i_2)$ in
$H^n(i_1,i_2)$, and the image of the first one is the kernel of $H^n(i_1,i_2)\to H^n(i_1,i_3)$. By
(2) the kernel contains the image. So the homology is isomorphic to the image of $H^n(i_0,i_2)$ in
$H^n(i_1,i_3)$.
:::

:::{prf:theorem} Differentials of a spectral object
:label: thm-differentials-of-a-spectral-object

Let $H$ be a spectral object in $\mathcal A$ indexed by $I$, let $n$ be an integer, and let
$i_0\le i_1\le\cdots\le i_7$ be elements of $I$.

1. The morphism $\delta\colon H^n(i_3,i_5)\to H^{n+1}(i_1,i_3)$ restricts to a morphism

   $$
   d\colon E^n(i_2,i_3,i_4,i_5)\to E^{n+1}(i_0,i_1,i_2,i_3).
   $$

   It is also induced by $\delta\colon H^n(i_2,i_4)\to H^{n+1}(i_0,i_2)$.
2. Let $d'\colon E^{n-1}(i_4,i_5,i_6,i_7)\to E^n(i_2,i_3,i_4,i_5)$ be the morphism of (1) for the
   indices $i_2,\dots,i_7$ and the degree $n-1$. Then $dd'=0$.
3. The kernel of $d$ is the image of $H^n(i_1,i_4)$ in $H^n(i_3,i_5)$, and the image of $d'$ is the
   kernel of the morphism $E^n(i_2,i_3,i_4,i_5)\to H^n(i_3,i_6)$. So this morphism induces an
   isomorphism

   $$
   \ker(d)/\operatorname{im}(d')\cong E^n(i_1,i_3,i_4,i_6).
   $$
:::

:::{prf:proof}
We write $\bar y$ for the image of a generalised element $y$ of an object $H^n(i,j)$ in another
object $H^n(i',j')$.

(1) Since $\delta$ commutes with the morphisms of the indices $(i_0,i_2,i_4)$ and $(i_1,i_3,i_5)$,
we have $\delta\bar y=\overline{\delta y}$ in $H^{n+1}(i_1,i_3)$ for every generalised element $y$
of $H^n(i_2,i_4)$, where $\delta y$ belongs to $H^{n+1}(i_0,i_2)$.

(2) The morphism $dd'$ is a restriction of the composite of
$\delta\colon H^{n-1}(i_5,i_7)\to H^n(i_3,i_5)$ and $\delta\colon H^n(i_3,i_5)\to H^{n+1}(i_1,i_3)$,
which is zero by {prf:ref}`prop-terms-of-a-spectral-object`(2).

(3) We begin with the kernel. Let $w$ be a generalised element of $H^n(i_1,i_4)$. Its image in
$H^n(i_3,i_5)$ is the image of an element of $H^n(i_2,i_4)$ and of an element of $H^n(i_1,i_5)$. So
it belongs to $E^n(i_2,i_3,i_4,i_5)$, and $\delta$ maps it to zero. Conversely, let $x=\bar y$ with
$y$ in $H^n(i_2,i_4)$ and $dx=0$. Let $\delta y$ be the image of $y$ in $H^{n+1}(i_1,i_2)$ under the
morphism $\delta$ for $i_1\le i_2\le i_4$. Its image in $H^{n+1}(i_1,i_3)$ is $dx=0$. So
$\delta y=\delta z$ for some $z$ in $H^n(i_2,i_3)$, by the long exact sequence for
$i_1\le i_2\le i_3$. Then $\delta(y-\bar z)=0$, where $\bar z$ is the image of $z$ in
$H^n(i_2,i_4)$, and hence $y-\bar z=\bar w$ with some $w$ in $H^n(i_1,i_4)$. The image of $z$ in
$H^n(i_3,i_5)$ is zero, because the morphism from $H^n(i_2,i_3)$ to it factors through
$H^n(i_3,i_3)=0$. So $x$ is the image of $w$.

Now we consider the image of $d'$. By (1) it consists of the images of the elements $\delta y$ of
$H^n(i_2,i_4)$ with $y$ in $H^{n-1}(i_4,i_6)$. Since $\delta$ commutes with the morphisms of the
indices, such an image is also the image of $\delta y$ in $H^n(i_3,i_4)$ for the indices
$i_3\le i_4\le i_6$. So its image in $H^n(i_3,i_6)$ is zero. Conversely, let $x=\bar u$ with $u$ in
$H^n(i_2,i_4)$, and suppose that the image of $x$ in $H^n(i_3,i_6)$ is zero. The image $v$ of $u$ in
$H^n(i_3,i_4)$ is mapped to zero in $H^n(i_3,i_6)$. So $v=\delta y$ for some $y$ in
$H^{n-1}(i_4,i_6)$, and $x=\bar v$ belongs to the image of $d'$.

The morphism $E^n(i_2,i_3,i_4,i_5)\to H^n(i_3,i_6)$ maps $\ker(d)$ onto the image of $H^n(i_1,i_4)$
in $H^n(i_3,i_6)$, which is $E^n(i_1,i_3,i_4,i_6)$, and the kernel of this epimorphism is
$\operatorname{im}(d')$ by (2).
:::

:::{prf:theorem} Spectral sequence of a spectral object
:label: thm-spectral-sequence-of-a-spectral-object

Let $H$ be a spectral object in $\mathcal A$ indexed by a totally ordered set that contains
$\mathbb Z$ with its order.

1. The objects

   $$
   E_r^{p,q}=E^{p+q}(-p-r,-p-1,-p,-p+r-1)\qquad(r\ge1)
   $$

   with the differentials and the isomorphisms of {prf:ref}`thm-differentials-of-a-spectral-object`
   form a spectral sequence that starts at the page $1$. We have $E_1^{p,q}=H^{p+q}(-p-1,-p)$, and
   $d_1$ is the morphism $\delta$ for the indices $-p-2$, $-p-1$, and $-p$.
2. The objects

   $$
   \widetilde E_r^{p,q}=E^{p+q}(q-r+2,q,q+1,q+r-1)\qquad(r\ge2)
   $$

   form in the same way a spectral sequence that starts at the page $2$. We have
   $\widetilde E_2^{p,q}=H^{p+q}(q,q+1)$, and $d_2$ is the morphism $\delta$ for the indices $q-1$,
   $q$, and $q+1$.
3. The two spectral sequences differ only in the numbering:
   $E_r^{p,q}=\widetilde E_{r+1}^{2p+q+1,-p-1}$ for all $r\ge1$, with the same differentials. Both
   depend functorially on $H$.
:::

:::{prf:proof}
(1) We apply {prf:ref}`thm-differentials-of-a-spectral-object` to $n=p+q$ and the indices

$$
\begin{gathered}
i_0=-p-2r,\qquad i_1=-p-r-1,\qquad i_2=-p-r,\qquad i_3=-p-1,\\
i_4=-p,\qquad i_5=-p+r-1,\qquad i_6=-p+r,\qquad i_7=-p+2r-1.
\end{gathered}
$$

Then $E^n(i_2,i_3,i_4,i_5)$ is $E_r^{p,q}$, the object $E^{n+1}(i_0,i_1,i_2,i_3)$ is
$E_r^{p+r,q-r+1}$, and $E^{n-1}(i_4,i_5,i_6,i_7)$ is $E_r^{p-r,q+r-1}$. The object
$E^n(i_1,i_3,i_4,i_6)$ is $E_{r+1}^{p,q}$. For $r=1$ we have $i_2=i_3$ and $i_4=i_5$, and the
assertions on $E_1^{p,q}$ and $d_1$ follow from {prf:ref}`prop-terms-of-a-spectral-object`(1).

(2) and (3) For the indices $\tilde p=2p+q+1$ and $\tilde q=-p-1$ we have $\tilde p+\tilde q=p+q$,
and $\widetilde E_{r+1}^{\tilde p,\tilde q}$ is the object $E^{p+q}(-p-r,-p-1,-p,-p+r-1)$. The pair
$(p+r,q-r+1)$ corresponds to $(\tilde p+r+1,\tilde q-r)$, which are the indices of the target of
$d_{r+1}$. Every pair $(\tilde p,\tilde q)$ of integers arises from exactly one pair $(p,q)$. So (2)
follows from (1). A morphism of spectral objects induces morphisms of all objects
$E^n(i_0,i_1,i_2,i_3)$ that commute with the differentials and the isomorphisms.
:::

:::{prf:theorem} Convergence for spectral objects
:label: thm-convergence-of-the-spectral-sequence-of-a-spectral-object

Let $H$ be a spectral object in $\mathcal A$ indexed by $\mathbb Z\cup\{-\infty,\infty\}$. Suppose
that for every $n$ there are integers $a(n)$ and $b(n)$ such that

$$
H^n(-\infty,i)=0\text{ for all integers }i\le a(n)\qquad\text{and}\qquad H^n(j,\infty)=0\text{ for all integers }j\ge b(n).
$$

Let $H^n=H^n(-\infty,\infty)$, and let $F_jH^n$ be the image of $H^n(-\infty,j)$ in $H^n$ for
$j\in\mathbb Z$. The spectral sequences of {prf:ref}`thm-spectral-sequence-of-a-spectral-object`
converge to these objects,

$$
E_1^{p,q}=H^{p+q}(-p-1,-p)\Rightarrow H^{p+q},\qquad\widetilde E_2^{p,q}=H^{p+q}(q,q+1)\Rightarrow H^{p+q},
$$

with the filtrations $F^pH^n=F_{-p}H^n$ for the first one and $F^pH^n=F_{n-p+1}H^n$ for the second
one. A morphism of such spectral objects induces morphisms of convergent spectral sequences.
:::

:::{prf:proof}
We have $F_jH^n=0$ for $j\le a(n)$. For $j\ge b(n)$ we have $F_jH^n=H^n$, since the sequence
$H^n(-\infty,j)\to H^n\to H^n(j,\infty)$ is exact. So the filtrations are finite.

Let $i_0,\dots,i_7$ be the indices in the proof of
{prf:ref}`thm-spectral-sequence-of-a-spectral-object`(1). The target of $d_r$ on $E_r^{p,q}$ is a
quotient of $H^{n+1}(i_0,i_2)$ with $n=p+q$. The sequence

$$
H^{n+1}(-\infty,i_2)\to H^{n+1}(i_0,i_2)\to H^{n+2}(-\infty,i_0)
$$

is exact. So the target is zero if $i_2\le a(n+1)$ and $i_0\le a(n+2)$, that is, if $r$ is large.
The source of the differential to $E_r^{p,q}$ is a subobject of $H^{n-1}(i_5,i_7)$, and the sequence

$$
H^{n-2}(i_7,\infty)\to H^{n-1}(i_5,i_7)\to H^{n-1}(i_5,\infty)
$$

is exact. So the source is zero if $i_5\ge b(n-1)$ and $i_7\ge b(n-2)$, that is, if $r$ is large.

Let $j=-p$. If $i\le a(n+1)$, the morphism $H^n(-\infty,j)\to H^n(i,j)$ is an epimorphism, since
$H^{n+1}(-\infty,i)=0$. If $k\ge b(n-1)$, the morphism $H^n(j-1,k)\to H^n(j-1,\infty)$ is a
monomorphism, since $H^{n-1}(k,\infty)=0$. So for large $r$ the object $E_r^{p,q}$, which is the
image of $H^n(-p-r,j)$ in $H^n(j-1,-p+r-1)$, is isomorphic to the image of $H^n(-\infty,j)$ in
$H^n(j-1,\infty)$. By the third part of {prf:ref}`thm-differentials-of-a-spectral-object` these
isomorphisms are compatible with the isomorphisms $E_r^{p,q}\cong E_{r+1}^{p,q}$. The morphism from
$H^n(-\infty,j)$ to $H^n(j-1,\infty)$ factors through $H^n$, and the kernel of
$H^n\to H^n(j-1,\infty)$ is $F_{j-1}H^n$. So

$$
E_\infty^{p,q}\cong F_jH^n/(F_jH^n\cap F_{j-1}H^n)=F_{-p}H^n/F_{-p-1}H^n.
$$

This proves the assertion on the first spectral sequence, and all constructions are natural. For the
second one, $\widetilde E_\infty^{p,q}$ is $E_\infty^{-q-1,n+q+1}$ with $n=p+q$, and this is
$F_{q+1}H^n/F_qH^n$ with $q+1=n-p+1$.
:::

## Filtered complexes and double complexes

:::{prf:theorem} Spectral sequence of a filtered complex
:label: thm-spectral-sequence-of-a-filtered-complex

Let $X$ be a complex in $\mathcal A$ with subcomplexes $F^pX$ for $p\in\mathbb Z$ such that the
objects $F^pX^n$ form a finite decreasing filtration of $X^n$ for every $n$.

1. There is a convergent spectral sequence

   $$
   E_1^{p,q}=H^{p+q}(F^pX/F^{p+1}X)\Rightarrow H^{p+q}(X),
   $$

   in which $F^pH^n(X)$ is the image of $H^n(F^pX)$ in $H^n(X)$. The differential $d_1$ is the
   connecting morphism of the exact sequence
   $0\to F^{p+1}X/F^{p+2}X\to F^pX/F^{p+2}X\to F^pX/F^{p+1}X\to0$.
2. For all $r\ge1$ the object $E_r^{p,q}$ is the image of $H^{p+q}(F^pX/F^{p+r}X)$ in
   $H^{p+q}(F^{p-r+1}X/F^{p+1}X)$.
3. Let $Y$ be a complex with a filtration of the same kind. A morphism $f\colon X\to Y$ with
   $f(F^pX)\subseteq F^pY$ for all $p$ induces a morphism of the convergent spectral sequences. If the
   morphisms $F^pX/F^{p+1}X\to F^pY/F^{p+1}Y$ are quasi-isomorphisms for all $p$, then $f$ is a
   quasi-isomorphism.
:::

:::{prf:proof}
Let $X_i=F^{-i}X$ for $i\in\mathbb Z$, $X_{-\infty}=0$, and $X_\infty=X$. The objects
$H^n(i,j)=H^n(X_j/X_i)$ form a spectral object indexed by $\mathbb Z\cup\{-\infty,\infty\}$ by
{prf:ref}`thm-long-exact-cohomology-sequence`, whose connecting morphisms are natural. For small $i$
we have $X_i^n=0$, and so $H^n(-\infty,i)=H^n(X_i)=0$. For large $j$ we have $X_j^n=X^n$, and so
$H^n(j,\infty)=H^n(X/X_j)=0$. So (1) is the assertion of
{prf:ref}`thm-convergence-of-the-spectral-sequence-of-a-spectral-object` on the first spectral
sequence, and (2) is the definition of its terms. The first assertion in (3) holds because $f$
induces a morphism of the spectral objects, and the second one follows from
{prf:ref}`thm-comparison-of-convergent-spectral-sequences`(1) with $r=1$.
:::

:::{prf:theorem} Spectral sequences of a double complex
:label: thm-spectral-sequences-of-a-double-complex

Let $X$ be a double complex in $\mathcal A$ with finite diagonals. For every $q$ the objects
$H^q(X^{p,\bullet})$ for $p\in\mathbb Z$ with the differentials induced by $d_1$ form a complex
$H_2^q(X)$, and the objects $H^q(X^{\bullet,p})$ for $p\in\mathbb Z$ with the differentials induced
by $d_2$ form a complex $H_1^q(X)$. There are convergent spectral sequences

$$
{}'E_2^{p,q}=H^p(H_2^q(X))\Rightarrow H^{p+q}(\mathrm{Tot}(X)),\qquad{}''E_2^{p,q}=H^p(H_1^q(X))\Rightarrow H^{p+q}(\mathrm{Tot}(X)),
$$

which are natural in $X$. They start at the page $1$ with ${}'E_1^{p,q}=H^q(X^{p,\bullet})$ and
${}''E_1^{p,q}=H^q(X^{\bullet,p})$, and their differentials $d_1$ are the differentials of the
complexes $H_2^q(X)$ and $H_1^q(X)$.
:::

:::{prf:proof}
For an integer $p$ let $F^p\mathrm{Tot}(X)^n=\bigoplus_{i\ge p}X^{i,n-i}$. These objects form
subcomplexes, since $d_1$ and $d_2$ do not lower the first index, and the filtration of
$\mathrm{Tot}(X)^n$ is finite, since $X$ has finite diagonals. The quotient
$F^p\mathrm{Tot}(X)/F^{p+1}\mathrm{Tot}(X)$ has the object $X^{p,n-p}$ in degree $n$ and the
differential $(-1)^pd_2$. So its cohomology in degree $p+q$ is $H^q(X^{p,\bullet})$. Let $x$ be a
generalised element of $X^{p,q}$ with $d_2x=0$. The differential of $\mathrm{Tot}(X)$ maps $x$ to
$d_1x$ in $X^{p+1,q}$. So by {prf:ref}`thm-long-exact-cohomology-sequence`(1) the connecting
morphism $d_1$ of {prf:ref}`thm-spectral-sequence-of-a-filtered-complex`(1) maps $[x]$ to $[d_1x]$.
This proves the assertion on the first spectral sequence. The second one is the first one for the
transposed double complex, whose total complex is isomorphic to $\mathrm{Tot}(X)$ by
{prf:ref}`prop-properties-of-total-complexes`(2).
:::

## Derived functors

:::{prf:theorem} Spectral sequence of a derived functor
:label: thm-spectral-sequence-of-a-derived-functor

Suppose that $\mathcal A$ has enough injectives, and let $G\colon\mathcal A\to\mathcal B$ be an
additive functor to an abelian category. For every object $X$ of $\mathrm D^+(\mathcal A)$ there is
a convergent spectral sequence

$$
E_2^{p,q}=\mathrm R^pG(H^q(X))\Rightarrow\mathrm R^{p+q}G(X).
$$

It is natural in $X$.
:::

:::{prf:proof}
By {prf:ref}`thm-derived-category-and-injective-objects`(2) every object of
$\mathrm D^+(\mathcal A)$ is isomorphic to a complex $K$ of injective objects that is bounded below.
Let $T_j=\tau^{\le j-1}K$ for $j\in\mathbb Z$, $T_{-\infty}=0$, and $T_\infty=K$. These are
subcomplexes of $K$ with $T_i\subseteq T_j$ for $i\le j$. By
{prf:ref}`thm-triangle-of-a-short-exact-sequence` the exact sequences
$0\to T_j/T_i\to T_k/T_i\to T_k/T_j\to0$ give distinguished triangles in $\mathrm D^+(\mathcal A)$,
which are natural in $(i,j,k)$. The functor $\mathrm RG$ maps them to distinguished triangles by
{prf:ref}`thm-existence-of-right-derived-functors`(2). So by
{prf:ref}`thm-derived-category-is-triangulated`(3) the objects

$$
H^n(i,j)=H^n(\mathrm RG(T_j/T_i))
$$

form a spectral object in $\mathcal B$ indexed by $\mathbb Z\cup\{-\infty,\infty\}$.

We verify the assumptions of
{prf:ref}`thm-convergence-of-the-spectral-sequence-of-a-spectral-object`. If $K^m=0$ for all $m<a$,
then $T_i=0$ for all $i\le a$, and $H^n(-\infty,i)=0$. By
{prf:ref}`thm-cohomology-of-truncations`(1) the cohomology of $T_\infty/T_j=K/\tau^{\le j-1}K$ is
zero in all degrees $m<j$. So {prf:ref}`thm-injective-resolutions-of-complexes`(2) gives a
quasi-isomorphism from this complex to a complex $I$ of injective objects with $I^m=0$ for all
$m<j$. It is K-injective by {prf:ref}`thm-bounded-below-complexes-of-injectives`(1). Hence
$H^n(j,\infty)\cong H^n(G(I))=0$ for all $j>n$. The second spectral sequence of
{prf:ref}`thm-convergence-of-the-spectral-sequence-of-a-spectral-object` converges to
$H^n(-\infty,\infty)=\mathrm R^nG(K)$. By {prf:ref}`prop-exact-sequences-of-truncations`(2) there is
a natural quasi-isomorphism from $T_{q+1}/T_q$ to $H^q(K)[-q]$. So

$$
H^{p+q}(q,q+1)\cong H^{p+q}(\mathrm RG(H^q(K)[-q]))\cong\mathrm R^pG(H^q(K)).
$$

A morphism $\varphi\colon X\to Y$ in $\mathrm D^+(\mathcal A)$ is represented by a morphism
$f\colon K\to L$ of the chosen complexes of injective objects, which is unique up to homotopy. It
maps truncations to truncations. So it induces a morphism of the spectral objects. Let $h$ be a
homotopy between two such morphisms. The morphism $h^m\colon K^m\to L^{m-1}$ maps $T_j^m$ to the
corresponding object for $L$, because $T_j^m=0$ for $m\ge j$ and the truncation $\tau^{\le j-1}L$
contains $L^{m-1}$ for $m<j$. So $h$ induces homotopies on the quotients $T_j/T_i$, and both
morphisms induce the same morphism of spectral objects.
:::

The filtration of $\mathrm R^nG(X)$ in {prf:ref}`thm-spectral-sequence-of-a-derived-functor` is
$F^p\mathrm R^nG(X)=\operatorname{im}(\mathrm R^nG(\tau^{\le n-p}X)\to\mathrm R^nG(X))$.

:::{prf:theorem} Grothendieck spectral sequence
:label: thm-grothendieck-spectral-sequence

Let $\mathcal A$ and $\mathcal B$ be abelian categories with enough injectives, and let
$F\colon\mathcal A\to\mathcal B$ and $G\colon\mathcal B\to\mathcal C$ be additive functors of
abelian categories. Suppose that $G$ is left exact and that $F$ maps injective objects to
$G$-acyclic objects.

1. For every object $X$ of $\mathrm D^+(\mathcal A)$ there is a convergent spectral sequence

   $$
   E_2^{p,q}=\mathrm R^pG(\mathrm R^qF(X))\Rightarrow\mathrm R^{p+q}(GF)(X),
   $$

   which is natural in $X$.
2. If $F$ is left exact, then for every object $A$ of $\mathcal A$ there is a natural exact sequence

   $$
   \begin{aligned}
   0\to\mathrm R^1G(F(A))&\to\mathrm R^1(GF)(A)\to G(\mathrm R^1F(A))\\
   &\to\mathrm R^2G(F(A))\to\mathrm R^2(GF)(A).
   \end{aligned}
   $$
:::

:::{prf:proof}
(1) This is the spectral sequence of {prf:ref}`thm-spectral-sequence-of-a-derived-functor` for the
functor $G$ and the object $\mathrm RF(X)$ of $\mathrm D^+(\mathcal B)$. We have
$H^q(\mathrm RF(X))=\mathrm R^qF(X)$, and $\mathrm RG(\mathrm RF(X))\cong\mathrm R(GF)(X)$ by
{prf:ref}`thm-derived-functors-of-composites`(3).

(2) By {prf:ref}`thm-higher-derived-functors`(1) the objects $E_2^{p,q}$ for $X=A[0]$ are zero if
$p<0$ or $q<0$. By {prf:ref}`thm-higher-derived-functors`(3) we have $\mathrm R^0F(A)\cong F(A)$ and
$\mathrm R^0G\cong G$. So the assertion is {prf:ref}`thm-exact-sequence-of-low-degree`(2) and (3).
:::

:::{prf:example} Extensions, differentials on later pages, and Ext groups
:label: ex-spectral-sequences

The following examples concern the spectral sequences of filtered complexes and of derived functors.

1. We regard the abelian group $X=\mathbb Z/4$ as a complex in degree $0$, with the filtration
   $F^0X=X$, $F^1X=2\mathbb Z/4$, and $F^2X=0$. Its spectral sequence has the terms
   $E_1^{0,0}\cong\mathbb Z/2$ and $E_1^{1,-1}\cong\mathbb Z/2$, and all other terms and all
   differentials are zero. The group $\mathbb Z/2\oplus\mathbb Z/2$ with the filtration by the first
   summand has an isomorphic spectral sequence. So a spectral sequence determines the objects to which
   it converges only up to extensions.
2. Let $A$ be a nonzero object of $\mathcal A$ and let $r\ge1$. Let $X$ be the complex
   $A\xrightarrow{1}A$ in the degrees $0$ and $1$. Let $F^pX=X$ for $p\le0$, let $F^pX$ be the
   subcomplex $X^1$ in degree $1$ for $1\le p\le r$, and let $F^pX=0$ for $p>r$. Then $E_1^{0,0}=A$ and
   $E_1^{r,1-r}=A$, and all other terms are zero. The differentials $d_s$ with $s\ne r$ are zero, and
   $d_r\colon E_r^{0,0}\to E_r^{r,1-r}$ is an isomorphism, since $X$ is acyclic.
3. Suppose that $\mathcal A$ has enough injectives. Let $A$ be an object of $\mathcal A$ and let $X$ be
   an object of $\mathrm D^+(\mathcal A)$. The spectral sequence of
   {prf:ref}`thm-spectral-sequence-of-a-derived-functor` for the functor
   $\mathrm{Hom}_{\mathcal A}(A,-)$ is

   $$
   E_2^{p,q}=\mathrm{Ext}^p(A,H^q(X))\Rightarrow\mathrm{Ext}^{p+q}(A,X)
   $$

   by {prf:ref}`thm-ext-by-resolutions`.
:::

% history

Leray introduced spectral sequences at the end of the Second World War for the computation of his
sheaf cohomology, and Lyndon found their essential features independently in the computation of the
cohomology of groups. In 1947 Koszul gave the algebraic construction with filtered complexes,
following a suggestion of Cartan, and in 1952 Massey obtained spectral sequences from exact couples
(Section 2.5 of {cite}`Weibel1999`). The book of Cartan and Eilenberg contains the spectral
sequences of a filtered module with a differential, of a double complex, and of the hyperhomology of
a functor (Chapters XV and XVII of {cite}`CartanEilenberg1956`). In the last section of Chapter XV
they start from modules $H(p,q)$ with connecting homomorphisms, which satisfy a condition on direct
limits and, for the reversed order, the axioms of {prf:ref}`def-spectral-object` (Chapter XV,
Section 7 of {cite}`CartanEilenberg1956`).

Grothendieck proves the theorem on composite functors in his paper of 1957 for left exact functors,
under the condition of {prf:ref}`thm-grothendieck-spectral-sequence` (Théorème 2.4.1 of
{cite}`Grothendieck1957`). Weibel remarks that it is a special case of a spectral sequence on the
last page of the book of Cartan and Eilenberg (Section 3.4 of {cite}`Weibel1999`).

Verdier defines spectral objects in triangulated and in abelian categories in his thesis, and he
derives from them the spectral sequences of a filtered complex and of a derived functor (Chapter II,
Section 4, and Chapter III, Section 4 of {cite}`Verdier1996`). The terms and differentials on this
page are his. He also has the two numberings of the pages in
{prf:ref}`thm-spectral-sequence-of-a-spectral-object` (Chapter II, 4.3.3 of {cite}`Verdier1996`).

Later textbooks organise the material around filtered complexes and exact couples. Mac Lane's book
treats the two spectral sequences of a double complex (Chapter XI, Section 6 of
{cite}`MacLane1995`), and Weibel's book the comparison theorem, the exact couple of a filtered
complex, and the spectral sequences of hyperderived functors (Chapter 5 of {cite}`Weibel1994`). The
Stacks Project constructs the spectral sequences of filtered and double complexes in abelian
categories and derives from them those of derived functors (Tags 012K, 012X, and 015J of
{cite}`StacksProject`).

% formalisation-note

In Mathlib spectral sequences are defined in `Mathlib/Algebra/Homology/SpectralSequence/Basic.lean`,
for pages of any shape, and spectral objects in the directory
`Mathlib/Algebra/Homology/SpectralObject`. Its files `Page.lean`, `Differentials.lean`,
`Homology.lean`, and `SpectralSequence.lean` contain the terms, the differentials, and the spectral
sequence of a spectral object. The spectral object of the truncations of an object is in
`Mathlib/CategoryTheory/Triangulated/TStructure/SpectralObject.lean`. All these files are by Joël
Riou. Convergence is not defined in Mathlib. The statements on convergence, on filtered complexes,
on double complexes, and on derived functors are linked to files of Tau Ceti in
`TauCeti/Algebra/Homology/SpectralSequence`, `TauCeti/Algebra/Homology/SpectralObject`, and
`TauCeti/Algebra/Homology/DerivedCategory`.
