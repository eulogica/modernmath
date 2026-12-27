(sec-snake-lemma)=
# The snake lemma and other diagram lemmas

The snake lemma turns a commutative diagram with two exact rows into an exact sequence that joins
the kernels of the vertical morphisms to their cokernels. For example, let $0\to A\to B\to C\to0$ be
an exact sequence of abelian groups, and let $n$ be an integer. The multiplication by $n$ on the
three groups gives the exact sequence

$$
0\to A[n]\to B[n]\to C[n]\to A/nA\to B/nB\to C/nC\to0,
$$

where $A[n]$ is the group of the elements $a\in A$ with $na=0$.

This page contains the following statements.

- {prf:ref}`prop-four-term-exact-sequences` and {prf:ref}`thm-five-lemma` treat exact sequences with
  four and five terms, including the five lemma.
- {prf:ref}`thm-snake-lemma` is the snake lemma, and {prf:ref}`prop-naturality-of-the-snake-lemma`
  describes the naturality and the duality of its connecting morphism.
- {prf:ref}`thm-kernels-and-cokernels-of-a-composite` gives the exact sequence of the kernels and
  cokernels of a composite, and {prf:ref}`thm-nine-lemma` is the nine lemma.
- {prf:ref}`thm-squares-and-exact-sequences` and {prf:ref}`thm-pullbacks-of-short-exact-sequences`
  relate pullbacks and pushouts to exact sequences.
- {prf:ref}`ex-snake-lemma` computes a connecting morphism.

Throughout, $\mathcal A$ is an abelian category ({prf:ref}`def-abelian-category`). The proofs use
generalised elements, their refinements, and their classes in cokernels
({prf:ref}`def-generalised-element`). We often keep the name of a generalised element after a
refinement. This is allowed, because a generalised element is zero if one of its refinements is
zero, and because we refine only finitely often. By {prf:ref}`prop-generalised-elements`, every
generalised element of the cokernel of a morphism $X\to Y$ is a class $[y]$ after a refinement, and
$[y]=0$ if and only if $y$ comes from a generalised element of $X$ after a refinement.

## Exact sequences with four and five terms

:::{prf:proposition} The middle morphism of an exact sequence with four terms
:label: prop-four-term-exact-sequences

Let $A\xrightarrow{a}B\xrightarrow{b}C\xrightarrow{c}D$ be an exact sequence in $\mathcal A$. The
morphism $b$ induces an isomorphism from $\operatorname{coker}a$ onto $\ker c$. In particular $b$ is
an isomorphism if $a=0$ and $c=0$.
:::

:::{prf:proof}
By exactness at $B$ the image of $a$ is the kernel of $b$. So $\operatorname{coker}a$ is the
cokernel of $\ker b\to B$, which is the coimage of $b$. By exactness at $C$ the image of $b$ is
$\ker c$. The canonical morphism from the coimage of $b$ to its image is an isomorphism, since
$\mathcal A$ is abelian.
:::

:::{prf:theorem} Five lemma
:label: thm-five-lemma

Consider a commutative diagram in $\mathcal A$ with exact rows

$$
\begin{array}{ccccccccc}
A_0&\xrightarrow{a_0}&A_1&\xrightarrow{a_1}&A_2&\xrightarrow{a_2}&A_3&\xrightarrow{a_3}&A_4\\
{\scriptstyle\varphi_0}\downarrow&&{\scriptstyle\varphi_1}\downarrow&&{\scriptstyle\varphi_2}\downarrow&&{\scriptstyle\varphi_3}\downarrow&&{\scriptstyle\varphi_4}\downarrow\\
B_0&\xrightarrow{b_0}&B_1&\xrightarrow{b_1}&B_2&\xrightarrow{b_2}&B_3&\xrightarrow{b_3}&B_4.
\end{array}
$$

1. If $\varphi_1$ and $\varphi_3$ are monomorphisms and $\varphi_0$ is an epimorphism, then $\varphi_2$
   is a monomorphism.
2. If $\varphi_1$ and $\varphi_3$ are epimorphisms and $\varphi_4$ is a monomorphism, then $\varphi_2$
   is an epimorphism.
3. If $\varphi_1$ and $\varphi_3$ are isomorphisms, $\varphi_0$ is an epimorphism, and $\varphi_4$ is a
   monomorphism, then $\varphi_2$ is an isomorphism.
:::

:::{prf:proof}
(1) Let $x$ be a generalised element of $A_2$ with $\varphi_2x=0$. Then
$\varphi_3a_2x=b_2\varphi_2x=0$, so $a_2x=0$. By {prf:ref}`prop-generalised-elements`(3), after a
refinement $x=a_1y$. Now $b_1\varphi_1y=\varphi_2a_1y=0$, so after two more refinements
$\varphi_1y=b_0z$ and $z=\varphi_0w$. Hence $\varphi_1y=b_0\varphi_0w=\varphi_1a_0w$, and $y=a_0w$.
So $x=a_1a_0w=0$.

(2) This is part (1) in the opposite category.

(3) This follows from (1), (2), and {prf:ref}`thm-abelian-properties`(3).
:::

If the objects $A_0,A_4,B_0,B_4$ are zero, the rows are short exact sequences, and the theorem is
called the *short five lemma*. A morphism of short exact sequences that is an isomorphism on the two
outer objects is an isomorphism.

## The snake lemma

:::{prf:definition} Snake diagram
:label: def-snake-diagram

A *snake diagram* in $\mathcal A$ is a commutative diagram

$$
\begin{array}{ccccccccc}
&&A&\xrightarrow{\;f\;}&B&\xrightarrow{\;g\;}&C&\to&0\\
&&{\scriptstyle\alpha}\downarrow&&{\scriptstyle\beta}\downarrow&&{\scriptstyle\gamma}\downarrow&&\\
0&\to&A'&\xrightarrow{\;f'\;}&B'&\xrightarrow{\;g'\;}&C'&&
\end{array}
$$

with exact rows. A *morphism* from it to a second snake diagram consists of six morphisms between
the corresponding objects that commute with the morphisms of the two diagrams.
:::

The morphisms $f$ and $g$ restrict to morphisms $\ker\alpha\to\ker\beta\to\ker\gamma$, and $f'$ and
$g'$ induce morphisms
$\operatorname{coker}\alpha\to\operatorname{coker}\beta\to\operatorname{coker}\gamma$.

:::{prf:theorem} Snake lemma
:label: thm-snake-lemma

Consider a snake diagram as in {prf:ref}`def-snake-diagram`.

1. There is a unique morphism $\delta\colon\ker\gamma\to\operatorname{coker}\alpha$, the *connecting
   morphism*, with the following property. If $c,b,a'$ are generalised elements of $\ker\gamma$, $B$,
   and $A'$ over the same object with

   $$
   gb=c\qquad\text{and}\qquad f'a'=\beta b,
   $$

   then $\delta c=[a']$. For every generalised element $c$ of $\ker\gamma$ such $b$ and $a'$ exist
   after a refinement.
2. The sequence

   $$
   \ker\alpha\to\ker\beta\to\ker\gamma\xrightarrow{\;\delta\;}\operatorname{coker}\alpha\to\operatorname{coker}\beta\to\operatorname{coker}\gamma
   $$

   is exact.
3. If $f$ is a monomorphism, then so is $\ker\alpha\to\ker\beta$. If $g'$ is an epimorphism, then so is
   $\operatorname{coker}\beta\to\operatorname{coker}\gamma$.
4. If $\ker\beta=0$, then $\delta$ is a monomorphism. If $\operatorname{coker}\beta=0$, then $\delta$
   is an epimorphism. If $\beta$ is an isomorphism, then so is $\delta$.
:::

:::{prf:proof}
(1) Let $k\colon\ker\gamma\to C$ be the canonical morphism, and let $P$ be the pullback of $g$ and
$k$, with the morphisms $u\colon P\to B$ and $v\colon P\to\ker\gamma$, so that $gu=kv$. The morphism
$v$ is an epimorphism, because $g$ is one. We have $g'\beta u=\gamma gu=\gamma kv=0$. Since $f'$ is
a kernel of $g'$, there is a unique $s\colon P\to A'$ with $f's=\beta u$.

Let $t$ be a generalised element of $P$ with $vt=0$. Then $gut=0$, so after a refinement $ut=fx$. It
follows that $f'st=\beta fx=f'\alpha x$, so $st=\alpha x$ and $[st]=0$. Hence the composite of $s$
with $A'\to\operatorname{coker}\alpha$ vanishes on the kernel of $v$. Since $v$ is a cokernel of its
kernel, there is a unique $\delta$ with $\delta v=[s]$. If $c$, $b$, and $a'$ are as in the
statement, the pair $(b,c)$ defines a generalised element $t$ of $P$ with $ut=b$ and $vt=c$. We have
$f'st=\beta b=f'a'$, so $st=a'$ and $\delta c=\delta vt=[a']$. The uniqueness of $\delta$ follows
from the case $c=v$, $b=u$, $a'=s$, as $v$ is an epimorphism. For a given $c$ there is after a
refinement a $b$ with $gb=c$. Then $g'\beta b=\gamma c=0$, so there is $a'$ with $f'a'=\beta b$.

(2) We use {prf:ref}`prop-generalised-elements`(3) at each place.

At $\ker\beta$: we have $gf=0$. If $\beta b=0$ and $gb=0$, then after a refinement $b=fx$, and
$f'\alpha x=\beta b=0$ gives $\alpha x=0$.

At $\ker\gamma$: if $c=gb$ with $\beta b=0$, then we can take $a'=0$, so $\delta c=0$. Conversely
let $\delta c=0$, and choose $b$ and $a'$ as in (1) after a refinement. After a further refinement
$a'=\alpha x$. Then $\beta(b-fx)=f'a'-f'\alpha x=0$, and $g(b-fx)=c$.

At $\operatorname{coker}\alpha$: the image of $\delta c=[a']$ in $\operatorname{coker}\beta$ is
$[f'a']=[\beta b]=0$. Conversely let $a'$ be a generalised element of $A'$ with $[f'a']=0$. After a
refinement $f'a'=\beta b$. Put $c=gb$. Then $\gamma c=g'\beta b=g'f'a'=0$, and $\delta c=[a']$.

At $\operatorname{coker}\beta$: we have $g'f'=0$. Let $b'$ be a generalised element of $B'$ with
$[g'b']=0$. After two refinements $g'b'=\gamma c$ and $c=gb$. Then $g'(b'-\beta b)=0$, so
$b'-\beta b=f'a'$ for some $a'$, and $[b']=[f'a']$.

(3) The composite of $\ker\alpha\to\ker\beta$ with the monomorphism $\ker\beta\to B$ is the
composite of the monomorphisms $\ker\alpha\to A$ and $f$. The composite of the epimorphism
$B'\to\operatorname{coker}\beta$ with $\operatorname{coker}\beta\to\operatorname{coker}\gamma$ is
the composite of the epimorphisms $g'$ and $C'\to\operatorname{coker}\gamma$.

(4) The first two assertions follow from the exactness at $\ker\gamma$ and at
$\operatorname{coker}\alpha$, and the third one from them by {prf:ref}`thm-abelian-properties`(3).
:::

:::{prf:proposition} Naturality and duality of the connecting morphism
:label: prop-naturality-of-the-snake-lemma

The exact sequence of {prf:ref}`thm-snake-lemma`(2) is natural and self-dual in the following sense.

1. A morphism of snake diagrams induces a morphism between the exact sequences of
   {prf:ref}`thm-snake-lemma`(2). In particular it commutes with the connecting morphisms.
2. The opposite of a snake diagram is a snake diagram in $\mathcal A^{\mathrm{op}}$, with the rows
   $C'\to B'\to A'$ and $C\to B\to A$. Its connecting morphism is the opposite of the connecting
   morphism of the given diagram.
:::

:::{prf:proof}
(1) Let $\psi$ denote the six morphisms, and let $\delta_1$ and $\delta_2$ be the connecting
morphisms. Let $c$ be a generalised element of $\ker\gamma$, and choose $b$ and $a'$ after a
refinement as in {prf:ref}`thm-snake-lemma`(1). The generalised elements $\psi c$, $\psi b$, and
$\psi a'$ satisfy the same equations in the second diagram, so
$\delta_2\psi c=[\psi a']=\psi[a']=\psi\delta_1c$. The other squares commute because the morphisms
on kernels and cokernels are induced by $\psi$.

(2) The kernels of the opposite diagram are the cokernels of the given one, and conversely. We use
the notation of the proof of {prf:ref}`thm-snake-lemma`(1). Let $P'$ be the pushout of $f'$ and
$A'\to\operatorname{coker}\alpha$, with the morphisms $u'\colon B'\to P'$ and
$v'\colon\operatorname{coker}\alpha\to P'$. Since $f'$ is a monomorphism, $v'$ is one. Moreover

$$
v'\delta v=v'[s]=u'f's=u'\beta u.
$$

Since $v'$ is a monomorphism and $v$ is an epimorphism, $\delta$ is the only morphism with
$v'\delta v=u'\beta u$. In the opposite category $P$, $u$, and $v$ exchange their roles with $P'$,
$u'$, and $v'$, and the equation remains the same. So it also characterises the connecting morphism
of the opposite diagram.
:::

:::{prf:theorem} Kernels and cokernels of a composite
:label: thm-kernels-and-cokernels-of-a-composite

Let $f\colon X\to Y$ and $g\colon Y\to Z$ be morphisms of $\mathcal A$. The sequence

$$
0\to\ker f\to\ker gf\xrightarrow{\;f\;}\ker g\to\operatorname{coker}f\xrightarrow{\;g\;}\operatorname{coker}gf\to\operatorname{coker}g\to0
$$

is exact. Here the morphism in the middle is the composite $\ker g\to Y\to\operatorname{coker}f$,
and the other morphisms are induced by $f$, $g$, and the identities of $X$ and $Z$.
:::

:::{prf:proof}
The first morphism is a monomorphism, since its composite with $\ker gf\to X$ is one. The last
morphism is an epimorphism, since its composite with $Z\to\operatorname{coker}gf$ is one. It is
clear that the composite of two consecutive morphisms is zero. We check the four remaining
conditions of {prf:ref}`prop-generalised-elements`(3) on generalised elements $x,y,z$ of $X,Y,Z$,
after refinements where they are needed.

If $gfx=0$ and $fx=0$, then $x$ comes from $\ker f$. If $gy=0$ and $[y]=0$ in
$\operatorname{coker}f$, then $y=fx$ with $gfx=0$. If $[gy]=0$ in $\operatorname{coker}gf$, then
$gy=gfx$, and $y-fx$ is a generalised element of $\ker g$ with the same class as $y$ in
$\operatorname{coker}f$. If $[z]=0$ in $\operatorname{coker}g$, then $z=gy$, so the class of $z$ in
$\operatorname{coker}gf$ is the image of $[y]$.
:::

:::{prf:theorem} Nine lemma
:label: thm-nine-lemma

Consider a commutative diagram in $\mathcal A$

$$
\begin{array}{ccccccccc}
0&\to&A_1&\to&B_1&\to&C_1&\to&0\\
&&\downarrow&&\downarrow&&\downarrow&&\\
0&\to&A_2&\to&B_2&\to&C_2&\to&0\\
&&\downarrow&&\downarrow&&\downarrow&&\\
0&\to&A_3&\to&B_3&\to&C_3&\to&0
\end{array}
$$

in which the three columns $0\to A_1\to A_2\to A_3\to0$, $0\to B_1\to B_2\to B_3\to0$, and
$0\to C_1\to C_2\to C_3\to0$ are exact.

1. If the second and the third row are exact, then so is the first.
2. If the first and the second row are exact, then so is the third.
3. If the first and the third row are exact and the composite $A_2\to B_2\to C_2$ is zero, then the
   second row is exact.
:::

:::{prf:proof}
(1) The second and the third row form a snake diagram, whose vertical morphisms have the kernels
$A_1,B_1,C_1$ and the cokernel $0$. So {prf:ref}`thm-snake-lemma` gives the exact sequence
$0\to A_1\to B_1\to C_1\to0$.

(2) This is part (1) in the opposite category.

(3) Let $a$ be a generalised element of $A_2$ whose image in $B_2$ is zero. The image of $a$ in
$A_3$ is mapped to zero in $B_3$, so it is zero. Hence $a$ comes from $A_1$. Since
$A_1\to B_1\to B_2$ is a monomorphism, $a=0$. So $A_2\to B_2$ is a monomorphism, and dually
$B_2\to C_2$ is an epimorphism.

Let $b$ be a generalised element of $B_2$ whose image in $C_2$ is zero. Its image in $B_3$ is mapped
to zero in $C_3$, so after a refinement it comes from a generalised element of $A_3$, and after a
further one from a generalised element $a_2$ of $A_2$. The difference of $b$ and the image of $a_2$
is mapped to zero in $B_3$, so it is the image of a generalised element $b_1$ of $B_1$. The image of
$b_1$ in $C_2$ is zero, because the images of $b$ and $a_2$ in $C_2$ are zero. As $C_1\to C_2$ is a
monomorphism, the image of $b_1$ in $C_1$ is zero, and after a refinement $b_1$ comes from a
generalised element $a_1$ of $A_1$. So $b$ is the image of the sum of $a_2$ and the image of $a_1$
in $A_2$.
:::

In part (3) the condition on the composite cannot be omitted. Let $X$ be a non-zero object, and
consider the diagram with $A_1=C_3=0$, with $B_2=X\oplus X$, and with $X$ at the other six places.
Let the morphisms $B_1\to B_2\to B_3$ and $A_2\to B_2\to C_2$ be

$$
x\mapsto(x,0),\qquad(x,y)\mapsto y,\qquad x\mapsto(x,x),\qquad(x,y)\mapsto x
$$

on generalised elements, and let the other morphisms from $X$ to $X$ be identities. The diagram is
commutative, its columns and its first and third rows are exact, but the composite $A_2\to C_2$ is
the identity of $X$.

## Pullbacks, pushouts, and exact sequences

:::{prf:theorem} Squares and exact sequences
:label: thm-squares-and-exact-sequences

Consider a commutative square in $\mathcal A$ with morphisms

$$
p\colon P\to B,\qquad q\colon P\to C,\qquad f\colon B\to A,\qquad g\colon C\to A,\qquad fp=gq.
$$

Let $(p,q)\colon P\to B\oplus C$ be the morphism with the components $p$ and $q$, and let
$(f,-g)\colon B\oplus C\to A$ be the morphism that is $f$ on $B$ and $-g$ on $C$. Their composite is
$fp-gq=0$.

1. The object $P$ with $p$ and $q$ is a pullback of $f$ and $g$ if and only if
   $0\to P\xrightarrow{(p,q)}B\oplus C\xrightarrow{(f,-g)}A$ is exact. The object $A$ with $f$ and $g$
   is a pushout of $p$ and $q$ if and only if $P\xrightarrow{(p,q)}B\oplus C\xrightarrow{(f,-g)}A\to0$
   is exact.
2. If the square is a pullback, then $p$ induces an isomorphism $\ker q\to\ker f$, and $g$ induces a
   monomorphism $\operatorname{coker}q\to\operatorname{coker}f$.
3. If the square is a pushout, then $g$ induces an isomorphism
   $\operatorname{coker}q\to\operatorname{coker}f$, and $p$ induces an epimorphism $\ker q\to\ker f$.
4. If the square is a pullback and $f$ is an epimorphism, then the square is also a pushout, and $q$ is
   an epimorphism. If the square is a pushout and $q$ is a monomorphism, then the square is also a
   pullback, and $f$ is a monomorphism.
:::

:::{prf:proof}
(1) The morphisms $T\to B\oplus C$ are the pairs $(b,c)$ of morphisms $b\colon T\to B$ and
$c\colon T\to C$, and $(f,-g)(b,c)=fb-gc$. So the universal property of the pullback says that
$(p,q)$ is a kernel of $(f,-g)$. The morphisms $B\oplus C\to T$ are the pairs $(b,-c)$ with
$b\colon B\to T$ and $c\colon C\to T$, and $(b,-c)(p,q)=bp-cq$. So the universal property of the
pushout says that $(f,-g)$ is a cokernel of $(p,q)$.

(2) The generalised elements $b$ of $B$ with $fb=0$ correspond to the pairs $(b,0)$ with $fb=g0$,
and hence to the generalised elements $t$ of $P$ with $qt=0$, by $b=pt$. So $\ker q\to\ker f$ is an
isomorphism. Let $c$ be a generalised element of $C$ such that the class of $gc$ in
$\operatorname{coker}f$ is zero. After a refinement $gc=fb$. So there is a generalised element $t$
of $P$ with $qt=c$, and the class of $c$ in $\operatorname{coker}q$ is zero.

(3) This is part (2) in the opposite category, where $p,q,f,g$ are replaced by $g,f,q,p$.

(4) If $f$ is an epimorphism, then so is $(f,-g)$. So the exact sequence of the pullback in (1) is
also the one of a pushout. By (2) the cokernel of $q$ is a subobject of $\operatorname{coker}f=0$.
The second assertion is the dual one.
:::

:::{prf:theorem} Pullbacks and pushouts of short exact sequences
:label: thm-pullbacks-of-short-exact-sequences

Let $0\to A\xrightarrow{a}B\xrightarrow{b}C\to0$ be a short exact sequence in $\mathcal A$.

1. Let $h\colon C'\to C$ be a morphism, and let $B'$ be the pullback of $b$ and $h$, with the morphisms
   $b'\colon B'\to C'$ and $k\colon B'\to B$. Let $a'\colon A\to B'$ be the morphism with $ka'=a$ and
   $b'a'=0$. Then $0\to A\xrightarrow{a'}B'\xrightarrow{b'}C'\to0$ is a short exact sequence.
2. Let $h\colon A\to A'$ be a morphism, and let $B'$ be the pushout of $a$ and $h$, with the morphisms
   $a'\colon A'\to B'$ and $k\colon B\to B'$. Let $b'\colon B'\to C$ be the morphism with $b'k=b$ and
   $b'a'=0$. Then $0\to A'\xrightarrow{a'}B'\xrightarrow{b'}C\to0$ is a short exact sequence.
3. Consider a morphism from a short exact sequence $0\to A\to B''\to C'\to0$ to $0\to A\to B\to C\to0$
   that is the identity on $A$. Then its square with the corners $B'',C',B,C$ is a pullback. Dually, if
   a morphism of short exact sequences is the identity on the third object, then its first square is a
   pushout.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-squares-and-exact-sequences`(4) the morphism $b'$ is an epimorphism, and by
part (2) of that theorem $k$ induces an isomorphism $\ker b'\to\ker b$. The composite of
$a'\colon A\to\ker b'$ with this isomorphism is the isomorphism $a\colon A\to\ker b$. So $a'$ is a
kernel of $b'$.

(2) This is part (1) in the opposite category.

(3) Let $B'$ be the pullback of $B\to C$ and $C'\to C$. The morphisms from $B''$ to $B$ and to $C'$
induce a morphism $B''\to B'$, which forms with the identities of $A$ and $C'$ a morphism from the
given short exact sequence to that of part (1). By the five lemma it is an isomorphism.
:::

:::{prf:example} Multiplication by an integer
:label: ex-snake-lemma

Let $n\ge1$. The multiplication by $n$ on the exact sequence
$0\to\mathbb Z\to\mathbb Q\to\mathbb Q/\mathbb Z\to0$ is a snake diagram. The kernels of its
vertical morphisms are $0$, $0$, and $\frac1n\mathbb Z/\mathbb Z$, and the cokernels are
$\mathbb Z/n$, $0$, and $0$. So the connecting morphism is an isomorphism
$\frac1n\mathbb Z/\mathbb Z\to\mathbb Z/n$. It maps the class of $\frac1n$ to the class of $1$: we
can take $b=\frac1n$ in $\mathbb Q$, and then $nb=1$ is the image of $a'=1$.
:::

% history

According to Weibel, the five lemma occurs for the first time in the book of Eilenberg and Steenrod
from 1952, and the snake lemma in the book of Cartan and Eilenberg (p. 813 of {cite}`Weibel1999`).
Cartan and Eilenberg prove the five lemma at the beginning of their book (Chapter I, Proposition 1.1
of {cite}`CartanEilenberg1956`). Before they define connecting homomorphisms, they state for modules
that the six kernels and cokernels form an exact sequence, with the connecting homomorphism
described by the choice of elements, and they leave the verification to the reader (Chapter III,
Lemma 3.3 of {cite}`CartanEilenberg1956`). They also remark that the sequence is natural (Chapter
III, Section 3, p. 40 of {cite}`CartanEilenberg1956`). Buchsbaum proved both lemmas in his exact
categories, which are the abelian categories without the requirement that direct sums exist (p. 815
of {cite}`Weibel1999`; Part I, Theorems 5.8 and 5.9 of {cite}`Buchsbaum1955`). He gave two
constructions of the connecting morphism that are dual to each other, and showed that they give the
same morphism. This is the content of {prf:ref}`prop-naturality-of-the-snake-lemma`(2). He also
proved {prf:ref}`thm-nine-lemma`(1) there (Part I, Theorem 5.5 of {cite}`Buchsbaum1955`).

In the book of Mac Lane the exact sequence of {prf:ref}`thm-snake-lemma` is called the Ker–Coker
sequence (Chapter II, Lemma 5.2 of {cite}`MacLane1995`), and the exact sequence of a composite is
one of the exercises on it (Chapter II, Section 5, Exercise 6 of {cite}`MacLane1995`). The nine
lemma has the name $3\times3$ lemma there. Mac Lane proves its first two parts for modules, and the
third one is an exercise (Chapter II, Lemma 5.1 and Section 5, Exercise 2 of {cite}`MacLane1995`).
Weibel uses the name snake lemma and explains it by the shape of the connecting morphism in the
diagram. The nine lemma is an exercise in his book (Exercise 1.3.2 and pp. 11–12 of
{cite}`Weibel1994`). Borceux proves the five lemma, the nine lemma, and the snake lemma with
pseudo-elements (Section 1.10 of {cite}`Borceux1994Vol2`). The proofs of the five lemma and of the
snake lemma on this page follow Kashiwara and Schapira (Lemmas 8.3.13 and 12.1.1 of
{cite}`KashiwaraSchapira2006`). The Stacks Project characterises the connecting morphism by the
equation in the proof of {prf:ref}`prop-naturality-of-the-snake-lemma`(2) (Tag 010H of
{cite}`StacksProject`), and it states the naturality of the sequence (Tag 08N7 of
{cite}`StacksProject`).

The relation of pullback and pushout squares to exact sequences is in the Stacks Project (Tags 08N2,
08N3, and 08N4 of {cite}`StacksProject`) and in the book of Kashiwara and Schapira (p. 179 and Lemma
8.3.11 of {cite}`KashiwaraSchapira2006`). Mac Lane constructs the pullback and the pushout of a
short exact sequence, in the study of the extensions of modules (Chapter III, Lemmas 1.2 and 1.4 of
{cite}`MacLane1995`).

% formalisation-note

The snake lemma is in the file `Mathlib/Algebra/Homology/ShortComplex/SnakeLemma.lean`, and the
exact sequence of a composite is in
`Mathlib/CategoryTheory/Abelian/DiagramLemmas/KernelCokernelComp.lean`, both by Joël Riou. The snake
diagrams of Mathlib contain the kernels and the cokernels as part of their data. The five lemma is
in `Mathlib/CategoryTheory/Abelian/DiagramLemmas/Four.lean`, by Markus Himmel and Joël Riou, and the
sequences with four terms are in `Mathlib/Algebra/Homology/ExactSequenceFour.lean`, by Joël Riou.
Squares are treated in `Mathlib/Algebra/Homology/CommSq.lean` and
`Mathlib/CategoryTheory/Abelian/CommSq.lean`, also by Joël Riou, and pullbacks and pushouts of short
exact sequences in the files `Pullback.lean` and `Pushout.lean` of the directory of the snake lemma,
by Joël Riou and Blake Farman. The nine lemma was not found in Mathlib. Tau Ceti proves it in every
exact category, in the file `TauCeti/CategoryTheory/Exact/ThreeByThree.lean`.
{prf:ref}`thm-pullbacks-of-short-exact-sequences`(3) and {prf:ref}`ex-snake-lemma` are not linked.
