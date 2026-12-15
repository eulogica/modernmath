(sec-unit-regular)=
# Unit-regular rings

A von Neumann regular ring is unit-regular if its elements have invertible
inner inverses. For regular rings this is the cancellation property of
finitely generated projective modules, and it is the condition of stable
range one; endomorphism rings of infinite-dimensional vector spaces are
regular rings without it. The finer cancellation properties of regular
rings lead to some of the main open problems of the subject, among them
the separativity problem. Separativity of exchange rings passes to and from
ideals and factor rings, by the Extension Theorem of Ara, Goodearl, O'Meara
and Pardo ({prf:ref}`thm-separativity-extension`). The module-theoretic
proof of it given here, with the lemmas on split rows and block reduction
that it rests on, is from a preprint of Lupini posted on Zenodo
{cite}`LupiniSeparativity2026`; the preprint has not been refereed.

:::{prf:definition} Unit-regular ring
:label: def-unit-regular

An element $a$ of a ring $R$ is *unit-regular* if $a=aua$ for some
invertible $u\in R$, and $R$ is *unit-regular* if all its elements
are (p. 254 of {cite}`Tuganbaev2002`; Exercise 4.14B of {cite}`Lam2001`). The ring
$R$ is *directly finite* (Lam says *Dedekind-finite*) if $xy=1$
implies $yx=1$, and *stably finite* if all the matrix rings $M_n(R)$
are directly finite (Section 2 of {cite}`Goodearl1995`). It has *stable
range one* if whenever $fR+vR=R$ there is $h\in R$ with $f+vh$ invertible
(p. 253 of {cite}`Tuganbaev2002`).
:::

:::{prf:theorem}
:label: thm-unit-regular

For a ring $R$ the following are equivalent.

1. $R$ is unit-regular.
1. $R$ is von Neumann regular and has stable range one.
1. Every element of $R$ is the product, in some order, of an idempotent
     and an invertible element.
1. For every $a\in R$, the right ideals $aR$ and $r(a)=\{x\in R:ax=0\}$
     are direct summands of $R_R$, and $R/aR\cong r(a)$ as right modules.
1. $R$ is von Neumann regular, and finitely generated projective right
     $R$-modules cancel: $A\oplus C\cong B\oplus C$ implies $A\cong B$.

Tuganbaev proves that (1)–(4) are equivalent
(Theorem 30.6 and Remark 30.10 of {cite}`Tuganbaev2002`). Lam sharpens (3) in an
exercise: each element is both a unit times an idempotent and an idempotent
times a unit (Exercise 4.14B of {cite}`Lam2001`). Goodearl cites Ehrlich and
Handelman for the equivalence with (5) (Section 2 of {cite}`Goodearl1995`); Ara,
Goodearl, Nielsen, Pardo and Perera attribute it to Handelman, and the
equivalence of (1) and (2) to Fuchs and, independently and unpublished, to
Kaplansky (Section 1 of {cite}`AGNPP2025`).
:::

:::{prf:proof}
We prove that (2) implies (1), as Tuganbaev does
(Theorem 30.6 of {cite}`Tuganbaev2002`). Let $a\in R$ and choose $x$ with
$axa=a$. Since $ax+(1-ax)=1$, we have $aR+(1-ax)R=R$, so stable range one
gives $y$ with $w=a+(1-ax)y$ invertible. As $ax(1-ax)=ax-axax=0$, we get
$axw=axa=a$, and therefore $u=w^{-1}$ satisfies $aua=axwua=axa=a$.
:::

:::{prf:proposition}
:label: prop-unit-regular-examples

1. Every semisimple ring is unit-regular, as Lam proposes in an exercise
     and Tuganbaev proves (Exercise 3.10 of {cite}`Lam2001`; Remark 30.10 of {cite}`Tuganbaev2002`).
1. Unit-regular rings are stably finite, and in particular directly
     finite (Section 2 of {cite}`Goodearl1995`; Exercise 4.14B of {cite}`Lam2001`).
1. If $V$ is an infinite-dimensional vector space over a field $k$, the
     regular ring $R=\mathrm{End}_k(V)$ is not unit-regular: $A\oplus R\cong
     B\oplus R$ for all finitely generated projective right $R$-modules $A$
     and $B$, so cancellation fails, and $R\oplus A\cong R$ with $A\neq0$
     shows that $R$ is not even directly finite (Section 2 of {cite}`Goodearl1995`);
     Lam gives explicit one-sided inverses when $V$ has countable dimension
     (p. 4 of {cite}`Lam2001`).
1. A von Neumann regular ring is unit-regular if it is abelian (all its
     idempotents are central), if it has bounded index of nilpotence, if it is
     self-injective on both sides, or if it is directly finite and
     self-injective on one side; Goodearl attributes these results to Pierce,
     to Fisher and Snider and to Utumi (Section 2 of {cite}`Goodearl1995`).
1. Direct products of unit-regular rings are unit-regular
     (Remark 4.6 of {cite}`AGOPP2025`), but a regular subring of a unit-regular
     ring need not be unit-regular. Bergman's example, over an arbitrary
     field, is a regular subalgebra of a unit-regular algebra that is not
     unit-regular; Ara, Goodearl, O'Meara, Pardo and Perera obtain from it an
     inverse limit of unit-regular rings that is regular but not unit-regular
     (Construction 4.3 of {cite}`AGOPP2025`).
:::

:::{prf:remark}
:label: rem-unit-regular-k0

For a ring $R$ let $V(R)$ be the monoid of isomorphism classes of finitely
generated projective right $R$-modules under direct sum. If $R$ is von
Neumann regular, $V(R)$ is a refinement monoid: whenever
$x_1+x_2=y_1+y_2$ there are $z_{ij}$ with $x_i=z_{i1}+z_{i2}$ and
$y_j=z_{1j}+z_{2j}$ (Section 5 of {cite}`Goodearl1995`; Section 1 of {cite}`Ara2009`), and the same holds for every exchange ring
(compare {prf:ref}`lem-exchange-refinement`); and $R$ is unit-regular if and only if $V(R)$
is cancellative (Remark 6.3 of {cite}`AGOPP2025`). If $R$ is unit-regular, the
partially ordered group $K_0(R)$ has the Riesz decomposition property
(compare {prf:ref}`lem-riesz` for lattice-ordered groups): if $0\leq
x\leq y_1+y_2$ with $y_1,y_2\geq0$, then $x=x_1+x_2$ with $0\leq x_i\leq
y_i$ (Section 4 of {cite}`Goodearl1995`). Every countable cancellative,
unperforated refinement monoid without non-zero invertible elements, that
is, the positive cone of a countable dimension group, is $V(R)$ for an
ultramatricial algebra $R$ over any given field; Ara attributes this to
Elliott and to Goodearl (Theorem 2.1 of {cite}`Ara2009`). Compare Elliott's
classification of AF algebras by their dimension groups,
{prf:ref}`def-dimension-group` and {prf:ref}`thm-elliott-af`.
Wehrung constructed dimension groups of cardinality $\aleph_2$ whose
positive cones are not $V(R)$ for any regular ring $R$
(Section 2 of {cite}`Ara2009`).
:::

:::{prf:remark} Open problems
:label: rem-separativity-problem

A ring $R$ is *separative* if finitely generated projective right
$R$-modules satisfy $A\oplus A\cong A\oplus B\cong B\oplus B\Rightarrow
A\cong B$. The *separativity problem*, posed by Ara, Goodearl,
O'Meara and Pardo in 1994, asks whether every von Neumann regular ring, or
every exchange ring, is separative (p. 366 of {cite}`AGOPP2025`); in 2025 Ara,
Goodearl, Nielsen, Pardo and Perera wrote that it had been open for over
thirty years, and that each of five properties which separativity is known
to imply is open for regular rings (Section 1 of {cite}`AGNPP2025`). In 1995
Goodearl listed as open whether every directly finite regular ring is
stably finite and whether every directly finite simple regular ring is
unit-regular, and recorded O'Meara's observation that separativity of all
regular rings would answer both positively (Sections 2
and 3 of {cite}`Goodearl1995`). Goodearl also asked which monoids arise as $V(R)$ for
regular rings $R$ (Section 5 of {cite}`Goodearl1995`); the *realisation
problem*, whether every countable refinement monoid in which $x+y=0$
implies $x=y=0$ is of this form, was open when Ara surveyed it, and a
positive answer would give a non-separative regular ring
(Section 1 of {cite}`Ara2009`).
:::

:::{figure} ../../figures/regular-classes.svg
:name: fig-regular-classes
:figclass: enc-figure
:alt: Implications between classes of rings: semisimple implies unit-regular implies von Neumann regular implies exchange ring; unit-regular implies stably finite; von Neumann regular implies J-semisimple; C*-algebras of real rank zero are exchange rings; a left noetherian von Neumann regular ring is semisimple
:width: 100%

Implications between classes of rings, as in {prf:ref}`prop-unit-regular-examples`, {prf:ref}`thm-unit-regular` and {prf:ref}`rem-regular-exchange`: semisimple rings are unit-regular, unit-regular rings are von Neumann regular and stably finite, von Neumann regular rings are J-semisimple, and they are exchange rings, as are C*-algebras of real rank zero; a left noetherian von Neumann regular ring is semisimple.
:::

(sec-separativity-exchange)=
## Separativity of exchange rings

Over an exchange ring, finitely generated projective modules have the
refinement property, and separativity can be tested on summands supported
on an ideal. This subsection proves that an exchange ring is separative
exactly when a two-sided ideal and the corresponding factor ring are
({prf:ref}`thm-separativity-extension`). The proof works with
isomorphisms between finitely generated projective modules and simplifies
them by elementary operations.

:::{prf:definition} Finite exchange property
:label: def-finite-exchange

Let $R$ be a ring. A right $R$-module $M$ has the *finite exchange
property* if for every right $R$-module $A$ and all decompositions
$A=M'\oplus N=A_1\oplus\cdots\oplus A_n$ of $A$ into internal direct sums of
submodules, with $M'\cong M$, there are submodules $A_i'\subseteq A_i$ such
that $A=M'\oplus A_1'\oplus\cdots\oplus A_n'$ (p. 263 of {cite}`AGOR2000`;
p. 108 of {cite}`AGOP1998`). Thus $R$ is an exchange ring, as in
{prf:ref}`rem-regular-exchange`, exactly when the module $R_R$ has the
finite exchange property. We write $\mathrm{FP}(R)$ for the class of
finitely generated projective right $R$-modules, $U\lesssim V$ if the module
$U$ is isomorphic to a direct summand of the module $V$, and $V^{(n)}$ for
the direct sum of $n$ copies of $V$ (pp. 108–109 of {cite}`AGOP1998`).
:::

:::{prf:proposition}
:label: prop-exchange-facts

Let $R$ be a unital exchange ring.

1. Every $P\in\mathrm{FP}(R)$ has the finite exchange property, and its
   endomorphism ring $\mathrm{End}_R(P)$ is an exchange ring
   (p. 263 of {cite}`AGOR2000`; p. 109 of {cite}`AGOP1998`); in particular every
   matrix ring $M_n(R)\cong\mathrm{End}_R(R^n)$ is an exchange ring
   (p. 112 of {cite}`AGOP1998`).
1. The opposite ring $R^{\mathrm{op}}$ is an exchange ring: by a theorem
   of Warfield, the definition of an exchange ring is left-right symmetric
   (p. 263 of {cite}`AGOR2000`; p. 109 of {cite}`AGOP1998`).
1. For every two-sided ideal $I$ of $R$, the factor ring $R/I$ is an
   exchange ring (p. 111 of {cite}`AGOP1998`), and idempotents lift modulo $I$:
   for every idempotent $\varepsilon$ of $R/I$ there is an idempotent $e$ of
   $R$ with $e+I=\varepsilon$ (p. 109 of {cite}`AGOP1998`).
:::

:::{prf:lemma} Proposition 1.2, Corollary 1.3 and p. 110 of {cite}`AGOP1998`
:label: lem-exchange-refinement

Let $R$ be a unital exchange ring, and let
$A_1,\dots,A_k,B_1,\dots,B_m\in\mathrm{FP}(R)$ satisfy
$A_1\oplus\cdots\oplus A_k\cong B_1\oplus\cdots\oplus B_m$. Then there are
$C_{ij}\in\mathrm{FP}(R)$, for $1\leq i\leq k$ and $1\leq j\leq m$, with

$$
A_i\cong C_{i1}\oplus\cdots\oplus C_{im}\quad(1\leq i\leq k),
\qquad
B_j\cong C_{1j}\oplus\cdots\oplus C_{kj}\quad(1\leq j\leq m).
$$

In particular, if $H,T_1,\dots,T_m\in\mathrm{FP}(R)$ satisfy
$H\lesssim T_1\oplus\cdots\oplus T_m$, then $H\cong H_1\oplus\cdots\oplus
H_m$ for some modules $H_j\lesssim T_j$.
:::

:::{prf:proof}
Every module isomorphic to a direct summand of a member of
$\mathrm{FP}(R)$ belongs to $\mathrm{FP}(R)$. Suppose first that $k=m=2$.
Transporting the decomposition of $B_1\oplus B_2$ along an isomorphism, we
may assume that $M=A_1\oplus A_2=B_1\oplus B_2$ are internal direct sums of
submodules of a module $M$. Since $A_1$ has the finite exchange property
({prf:ref}`prop-exchange-facts`), there are submodules
$B_1'\subseteq B_1$ and $B_2'\subseteq B_2$ with
$M=A_1\oplus B_1'\oplus B_2'$. By the modular law,
$B_1=B_1'\oplus B_1''$ with $B_1''=B_1\cap(A_1\oplus B_2')$: if $x\in B_1$
and $x=a+b_1+b_2$ with $a\in A_1$, $b_1\in B_1'$ and $b_2\in B_2'$, then
$x-b_1=a+b_2$ lies in $B_1''$, and $B_1'\cap(A_1\oplus B_2')=0$. In the
same way $B_2=B_2'\oplus B_2''$. Hence

$$
A_2\cong M/A_1\cong B_1'\oplus B_2',
\qquad
A_1\cong M/(B_1'\oplus B_2')\cong B_1/B_1'\oplus B_2/B_2'\cong
B_1''\oplus B_2'',
$$

and $C_{1j}=B_j''$, $C_{2j}=B_j'$ satisfy the assertion. This is the
argument of Proposition 1.2 of {cite}`AGOP1998`.

Next let $k=2$; we argue by induction on $m$, the case $m=1$ being trivial
with $C_{i1}=A_i$. If $m\geq2$, the case just proved, applied to
$A_1\oplus A_2\cong B_1\oplus(B_2\oplus\cdots\oplus B_m)$, gives modules
with $A_i\cong C_{i1}\oplus A_i'$ for $i=1,2$, $B_1\cong C_{11}\oplus
C_{21}$ and $B_2\oplus\cdots\oplus B_m\cong A_1'\oplus A_2'$; the induction
hypothesis, applied to the last isomorphism, gives $C_{ij}$ for $j\geq2$
with $A_i'\cong C_{i2}\oplus\cdots\oplus C_{im}$ and $B_j\cong C_{1j}\oplus
C_{2j}$.

Finally we argue by induction on $k$, the case $k=1$ being trivial with
$C_{1j}=B_j$. If $k\geq2$, the case $k=2$, applied to
$A_1\oplus(A_2\oplus\cdots\oplus A_k)\cong B_1\oplus\cdots\oplus B_m$,
gives modules with $A_1\cong C_{11}\oplus\cdots\oplus C_{1m}$,
$A_2\oplus\cdots\oplus A_k\cong B_1'\oplus\cdots\oplus B_m'$ and
$B_j\cong C_{1j}\oplus B_j'$; the induction hypothesis, applied to the
second isomorphism, gives $C_{ij}$ for $i\geq2$ with $A_i\cong
C_{i1}\oplus\cdots\oplus C_{im}$ and $B_j'\cong C_{2j}\oplus\cdots\oplus
C_{kj}$, so that $B_j\cong C_{1j}\oplus\cdots\oplus C_{kj}$.

If $H\lesssim T_1\oplus\cdots\oplus T_m$, then $H\oplus K\cong
T_1\oplus\cdots\oplus T_m$ for some $K\in\mathrm{FP}(R)$, and the first
assertion gives $H\cong C_{11}\oplus\cdots\oplus C_{1m}$ with $C_{1j}\lesssim
T_j$.
:::

:::{prf:definition} Separative ideal
:label: def-separative-ideal

Let $R$ be a unital ring and $I$ a two-sided ideal of $R$. For a right $R$-module
$P$, write $PI$ for the submodule of finite sums of products $pi$ with $p\in
P$ and $i\in I$, and let $\mathcal{P}_I$ be the class of modules
$P\in\mathrm{FP}(R)$ with $P=PI$. The ideal $I$ is *separative* if,
for all $A,B\in\mathcal{P}_I$, the isomorphisms $A\oplus A\cong A\oplus
B\cong B\oplus B$ imply $A\cong B$ (pp. 111 and 122 of {cite}`AGOP1998`;
p. 19 of {cite}`Chen2010`). Since $\mathcal{P}_R=\mathrm{FP}(R)$, the ideal $R$
is separative exactly when the ring $R$ is separative in the sense of
{prf:ref}`rem-separativity-problem`.
:::

:::{prf:remark}
:label: rem-separative-ideal

Ara, Goodearl, O'Meara and Pardo write $\mathrm{FP}(I)$ for $\mathcal{P}_I$
and $V(I)$ for the monoid of isomorphism classes of its members, a
submonoid of the monoid $V(R)$ of {prf:ref}`rem-unit-regular-k0`, and
call $I$ separative when $V(I)$ is a separative monoid, which is the
condition of {prf:ref}`def-separative-ideal`
(pp. 111 and 122 of {cite}`AGOP1998`). If $P=pR^n$ for an idempotent $p\in
M_n(R)$, acting on columns, then $P\in\mathcal{P}_I$ exactly when $p\in
M_n(I)$ (Section 1 of {cite}`LupiniSeparativity2026`): as $PI=pI^n$, if the
entries of $p$ lie in $I$, then every $x\in P$ satisfies $x=px\in I^n$, so
$x=px\in pI^n$; and if $P=PI$, then the columns of $p$ lie in $P=pI^n\subseteq
I^n$. If $P=pR^n$ lies in $\mathcal{P}_I$ and $q\in M_m(R)$ is an
idempotent, every homomorphism $P\to qR^m$ is left multiplication by a
matrix $a$ with $a=qap$, whose entries therefore lie in $I$. If $R$ is a unital exchange ring, then
$I$ is separative if and only if every corner ring $eRe$, for an idempotent
$e\in I$, is separative (Lemma 4.1 of {cite}`AGOP1998`). Chen showed that $I$ is
separative if and only if, for every idempotent $e\in I$, every von Neumann
regular $2\times2$ matrix $x$ over $eRe$ admits a diagonal reduction, that
is, $uxv$ is diagonal for some invertible matrices $u$ and $v$
(Proposition 2.7 and p. 24 of {cite}`Chen2010`).
:::

:::{prf:lemma}
:label: lem-reduction-modulo-ideal

Let $R$ be a unital ring, $I$ a two-sided ideal of $R$ and $S=R/I$. For a
right $R$-module $P$ write $\overline{P}=P/PI$, a right $S$-module, and for
a homomorphism $f\colon P\to Q$ of right $R$-modules write
$\overline{f}\colon\overline{P}\to\overline{Q}$ for the induced
homomorphism.

1. The assignment $f\mapsto\overline{f}$ is additive and preserves
   identities and composition; for right $R$-modules $P$ and $Q$, the
   natural map $\overline{P\oplus Q}\to\overline{P}\oplus\overline{Q}$ is an
   isomorphism. If $P\in\mathrm{FP}(R)$, then $\overline{P}\in\mathrm{FP}(S)$,
   and $P\in\mathcal{P}_I$ if and only if $\overline{P}=0$. In particular
   $\mathcal{P}_I$ is closed under isomorphisms, finite direct sums and
   direct summands.
1. If $P,Q\in\mathrm{FP}(R)$, then every homomorphism
   $\overline{P}\to\overline{Q}$ of right $S$-modules is $\overline{f}$ for
   some homomorphism $f\colon P\to Q$.
1. If $R$ is an exchange ring, then every member of $\mathrm{FP}(S)$ is
   isomorphic to $\overline{P}$ for some $P\in\mathrm{FP}(R)$
   (p. 112 of {cite}`AGOP1998`).
:::

:::{prf:proof}
(1) A homomorphism $f\colon P\to Q$ maps $PI$ into $QI$, since
$f(pi)=f(p)i$, so it induces $\overline{f}$, and the stated properties of
$f\mapsto\overline{f}$ follow from those of quotient maps. Since
$\overline{P}I=0$, the module $\overline{P}$ is a right $S$-module. If
$M=P\oplus Q$, then $MI=PI\oplus QI$, because $(p+q)i=pi+qi$; hence
$\overline{M}\cong\overline{P}\oplus\overline{Q}$. As
$\overline{R_R}=S_S$, a module $P\in\mathrm{FP}(R)$ with $P\oplus P'\cong
R^n$ has $\overline{P}\oplus\overline{P'}\cong S^n$, so
$\overline{P}\in\mathrm{FP}(S)$. By definition $P\in\mathcal{P}_I$ exactly
when $PI=P$, that is, when $\overline{P}=0$. Isomorphic modules have
isomorphic reductions, and $\overline{P\oplus Q}=0$ exactly when
$\overline{P}=0$ and $\overline{Q}=0$; since direct summands of members of
$\mathrm{FP}(R)$ belong to $\mathrm{FP}(R)$, this proves the last
assertion.

(2) Let $g\colon\overline{P}\to\overline{Q}$, and let $q_P\colon
P\to\overline{P}$ and $q_Q\colon Q\to\overline{Q}$ be the quotient maps.
Since $P$ is projective and $q_Q$ is onto, $gq_P=q_Qf$ for some
homomorphism $f\colon P\to Q$, and then $\overline{f}=g$. This is the
argument of Section 4, p. 8 of {cite}`LupiniSeparativity2026`.

(3) Let $P'\in\mathrm{FP}(S)$, say $P'\oplus P''\cong S^n$. The projection
onto the first summand, transported to $S^n$, is an idempotent $\varepsilon$
of $\mathrm{End}_S(S^n)=M_n(S)$ with $\varepsilon S^n\cong P'$. The ring
$M_n(R)$ is an exchange ring, $M_n(I)$ is a two-sided ideal of it, and
reducing the entries modulo $I$ identifies $M_n(R)/M_n(I)$ with $M_n(S)$;
by {prf:ref}`prop-exchange-facts` there is an idempotent $e\in
M_n(R)$ whose reduction is $\varepsilon$. Let $P=eR^n\in\mathrm{FP}(R)$.
Then $R^n=P\oplus(1-e)R^n$, so $R^nI=PI\oplus(1-e)R^nI$ and $P\cap
R^nI=PI$. Hence the natural map from $\overline{P}$ to $R^n/R^nI=S^n$ is
injective, and its image is the image of $eR^n$, which is $\varepsilon S^n$.
Thus $\overline{P}\cong P'$.
:::

:::{prf:lemma} Theorem 2.2 of {cite}`Chen2010`
:label: lem-separative-cancellation

Let $R$ be a unital exchange ring and $I$ a separative two-sided ideal of
$R$. Let $A,B\in\mathrm{FP}(R)$ and $C\in\mathcal{P}_I$ satisfy $A\oplus
C\cong B\oplus C$, and suppose that $C\lesssim A^{(m)}$ and $C\lesssim
B^{(n)}$ for some positive integers $m$ and $n$. Then $A\cong B$. Chen
proves this for arbitrary right $R$-modules $A$ and $B$, as the implication
from (1) to (4) of Theorem 2.2 of {cite}`Chen2010`. In terms of the monoids
$V(R)$ and $V(I)$ of {prf:ref}`rem-separative-ideal`, it is
Lemma 4.4 of {cite}`AGOP1998` applied to the monoid $V(R)$ and its separative
submonoid $V(I)$, which applies because $V(R)$ is a refinement monoid and
$V(I)$ is an o-ideal of $V(R)$, that is, a submonoid that contains every
summand of each of its elements
(Corollary 1.3, p. 111 and Proposition 1.4 of {cite}`AGOP1998`). For $I=R$ the
conclusion is the separative cancellation that characterises separative
rings, exchange or not (Lemma 2.1 and p. 115 of {cite}`AGOP1998`;
Lemma 1.3 of {cite}`AGOR2000`).
:::

:::{prf:proof}
The following argument is from Lemma 2.1 of {cite}`LupiniSeparativity2026`.
By {prf:ref}`lem-reduction-modulo-ideal`, the class $\mathcal{P}_I$ is
closed under isomorphisms, finite direct sums and direct summands.

Suppose first that $C\lesssim A$ and $C\lesssim B$. By
{prf:ref}`lem-exchange-refinement`, applied to $A\oplus C\cong B\oplus C$,
there are modules $P,X,Y,D\in\mathrm{FP}(R)$ with

$$
A\cong P\oplus X,\qquad B\cong P\oplus Y,\qquad C\cong X\oplus D\cong
Y\oplus D,
$$

and then $X,Y,D\in\mathcal{P}_I$. We change $P,X,Y,D$, keeping these relations
and keeping $X,Y,D$ in $\mathcal{P}_I$, until $D\lesssim X$ and $D\lesssim
Y$. Since $D\lesssim C\lesssim A\cong P\oplus X$,
{prf:ref}`lem-exchange-refinement` gives $D\cong U\oplus D_0$ with
$U\lesssim P$ and $D_0\lesssim X$; write $P\cong U\oplus P_0$. Replacing
$P,X,Y,D$ by $P_0$, $X\oplus U$, $Y\oplus U$ and $D_0$ keeps the relations,
keeps $X,Y,D$ in $\mathcal{P}_I$, as $U\lesssim D$, and gives $D\lesssim
X$. Since $D\lesssim C\lesssim B\cong P\oplus Y$, the same step with the
roles of $X$ and $Y$ exchanged gives $D\lesssim Y$; it replaces $D$ by a
module isomorphic to a direct summand of $D$ and $X$ by a module of which
$X$ is a direct summand, so $D\lesssim X$ persists.

Now write $X\cong D\oplus X_1$ and $Y\cong D\oplus Y_1$. Then

$$
X\oplus X\cong X\oplus D\oplus X_1\cong Y\oplus D\oplus X_1\cong Y\oplus X,
\qquad
X\oplus Y\cong X\oplus D\oplus Y_1\cong Y\oplus D\oplus Y_1\cong Y\oplus Y.
$$

As $X,Y\in\mathcal{P}_I$ and $I$ is separative, $X\cong Y$, and therefore
$A\cong P\oplus X\cong P\oplus Y\cong B$.

In general, {prf:ref}`lem-exchange-refinement`, applied to $C\lesssim
A^{(m)}$ and then to each of the resulting summands of $C$, which are
isomorphic to direct summands of $B^{(n)}$, gives $C\cong
E_1\oplus\cdots\oplus E_k$ with $E_l\lesssim A$ and $E_l\lesssim B$ for
each $l$; all $E_l$ belong to $\mathcal{P}_I$. For $1\leq l\leq k$ put
$A_l=A\oplus E_1\oplus\cdots\oplus E_{l-1}$ and $B_l=B\oplus
E_1\oplus\cdots\oplus E_{l-1}$. Then $A_k\oplus E_k\cong A\oplus C\cong
B\oplus C\cong B_k\oplus E_k$ with $E_k\lesssim A_k$ and $E_k\lesssim B_k$,
so the first case gives $A_k\cong B_k$, that is, $A_{k-1}\oplus
E_{k-1}\cong B_{k-1}\oplus E_{k-1}$. Repeating this, we reach $A_1\cong
B_1$, that is, $A\cong B$.
:::

:::{prf:lemma} Lupini, Lemma 3.1 of {cite}`LupiniSeparativity2026`
:label: lem-summand-cover

Let $R$ be a unital exchange ring and $U,Y_0,V\in\mathrm{FP}(R)$ with
$U\lesssim(Y_0\oplus V)^{(n)}$ for some positive integer $n$. Then $U$ has
a direct summand $C$ with $C\lesssim Y_0$ and $U\lesssim(C\oplus V)^{(m)}$
for some positive integer $m$.
:::

:::{prf:proof}
Since $(Y_0\oplus V)^{(n)}\cong Y_0^{(n)}\oplus V^{(n)}$,
{prf:ref}`lem-exchange-refinement`, applied to $U\lesssim
Y_0\oplus\cdots\oplus Y_0\oplus V^{(n)}$ and transported to $U$ along an
isomorphism, gives an internal decomposition
$U=U_1\oplus\cdots\oplus U_n\oplus W$ with $U_i\lesssim Y_0$ for each $i$
and $W\lesssim V^{(n)}$. We choose, for $i=1,\dots,n$ in turn, a
decomposition $U_i=D_i\oplus C_i$ such that $C_{<i+1}=C_1\oplus\cdots\oplus
C_i$ satisfies $C_{<i+1}\lesssim Y_0$, starting from $C_{<1}=0$. Suppose
that $C_{<i}\lesssim Y_0$ has been reached, and write $Y_0\cong
C_{<i}\oplus Y_0'$. Since $U_i\lesssim Y_0$,
{prf:ref}`lem-exchange-refinement`, transported to $U_i$ as before, gives
an internal decomposition $U_i=D_i\oplus C_i$ with
$D_i\lesssim C_{<i}$ and $C_i\lesssim Y_0'$, and then $C_{<i+1}\lesssim
C_{<i}\oplus Y_0'\cong Y_0$.

Let $C=C_1\oplus\cdots\oplus C_n=C_{<n+1}$. Each $C_i$ is a direct summand
of $U_i$, so $C$ is a direct summand of $U$, and $C\lesssim Y_0$. For each
$i$, both $D_i\lesssim C_{<i}$ and $C_i$ are isomorphic to direct summands
of $C$, so $U_i\lesssim C^{(2)}$. Hence

$$
U=U_1\oplus\cdots\oplus U_n\oplus W\lesssim C^{(2n)}\oplus V^{(n)}
\lesssim(C\oplus V)^{(2n)},
$$

and $m=2n$ will do.
:::

:::{prf:definition} Shears
:label: def-shear

Homomorphisms of right modules are written on the left of their arguments.
A homomorphism $F\colon X_1\oplus X_2\to Y_1\oplus Y_2$ of right
$R$-modules is written as the matrix
$\begin{pmatrix}a&b\\c&d\end{pmatrix}$ of the homomorphisms $a\colon X_1\to
Y_1$, $b\colon X_2\to Y_1$, $c\colon X_1\to Y_2$ and $d\colon X_2\to Y_2$
with $F(x_1,x_2)=(a(x_1)+b(x_2),c(x_1)+d(x_2))$. Its *first row* is
the homomorphism $(a,b)\colon X_1\oplus X_2\to Y_1$, $(x_1,x_2)\mapsto
a(x_1)+b(x_2)$, and its *second column* is the homomorphism
$X_2\to Y_1\oplus Y_2$, $x_2\mapsto(b(x_2),d(x_2))$; we write
$\mathrm{diag}(a,d)$ when $b=0$ and $c=0$. A *shear* of $X\oplus Y$ is
an automorphism of one of the forms

$$
(x,y)\mapsto(x+h(y),y),\qquad (x,y)\mapsto(x,y+k(x)),
$$

where $h\colon Y\to X$ and $k\colon X\to Y$ are homomorphisms, the
*parameters* of the shear; its inverse is the shear with parameter
$-h$, respectively $-k$ (Section 3 of {cite}`LupiniSeparativity2026`). If
$\alpha\colon X\to X'$ and $\beta\colon Y\to Y'$ are isomorphisms, then
$\mathrm{diag}(\alpha,\beta)\,s\,\mathrm{diag}(\alpha,\beta)^{-1}$ is the
shear of $X'\oplus Y'$ with parameter $\alpha h\beta^{-1}$, respectively
$\beta k\alpha^{-1}$, as one checks on elements. When the
endomorphisms of $P\oplus P$ are written as $2\times2$ matrices over
$\mathrm{End}_R(P)$, the shears of $P\oplus P$ are the elementary
matrices, the transvections $1+re_{ij}$ with $i\neq j$
(p. 262 of {cite}`AGOR2000`): composing $F$ on the right
with a shear of its source performs an elementary column operation, and
composing it on the left with a shear of its target an elementary row
operation.
:::

:::{prf:lemma} Lupini, Lemma 3.2 of {cite}`LupiniSeparativity2026`
:label: lem-split-rows

Let $R$ be a unital exchange ring, let $X,Y,P\in\mathrm{FP}(R)$ with
$P\lesssim Y^{(n)}$ for some positive integer $n$, and let $(u,v)\colon
X\oplus Y\to P$ be a split epimorphism. Then there is an automorphism
$\sigma$ of $X\oplus Y$, a finite product of shears, such that
$(u',v')=(u,v)\sigma$ satisfies the following.

1. $u'=tu$ for some $t\in\mathrm{End}_R(P)$.
1. $P=u'(X)\oplus v'(Y)$, and $u'\colon X\to u'(X)$ and $v'\colon
   Y\to v'(Y)$ are split epimorphisms.
1. $P\lesssim v'(Y)^{(m)}$ for some positive integer $m$.

Compare the reduction of right unimodular rows over an exchange ring by
elementary column operations (Lemma 2.4 of {cite}`AGOR2000`).
:::

:::{prf:proof}
Composing the row $(u,v)$ on the right with the shear
$(x,y)\mapsto(x,y+k(x))$ replaces $u$ by $u+vk$, and composing it with
$(x,y)\mapsto(x+h(y),y)$ replaces $v$ by $v+uh$; we use these operations
only.

Choose $s\colon P\to X$ and $r\colon P\to Y$ with $us+vr=\mathrm{id}_P$.
The ring $T=\mathrm{End}_R(P)$ is an exchange ring
({prf:ref}`prop-exchange-facts`), so the criterion of
{prf:ref}`rem-regular-exchange`, applied to $us\in T$, gives an
idempotent $e\in usT$ with $1-e\in(1-us)T=vrT$; write $e=us\alpha$ and
$1-e=vr\beta$ with $\alpha,\beta\in T$. Put $U=eP$ and $V=(1-e)P$, so that
$P=U\oplus V$, with projections $\pi_U$ and $\pi_V$ and inclusions
$\iota_U$ and $\iota_V$, and let $\sigma_0=s\alpha|_U\colon U\to X$ and
$\tau_0=r\beta|_V\colon V\to Y$. Then $u\sigma_0=\iota_U$ and
$v\tau_0=\iota_V$. Replace $u$ by $u_0=u-v\tau_0\pi_Vu=u-(1-e)u=eu$, and
then $v$ by $v_0=v-u_0\sigma_0\pi_Uv=v-ev=(1-e)v$, using
$u_0\sigma_0=eu\sigma_0=\iota_U$. Thus $u_0$ maps $X$ onto $U$ with
section $\sigma_0$, and $v_0$ maps $Y$ onto $V$ with section $\tau_0$.

Write $Y=Y_0\oplus Y_1$ with $Y_0=\ker v_0$ and $Y_1=\tau_0(V)$, so that
$v_0$ maps $Y_1$ isomorphically onto $V$. Since $U\lesssim P\lesssim
Y^{(n)}\cong(Y_0\oplus V)^{(n)}$, {prf:ref}`lem-summand-cover` gives a
direct summand $C$ of $U$, say $U=C\oplus U_0$, with $C\lesssim Y_0$ and
$U\lesssim(C\oplus V)^{(m_0)}$ for some positive integer $m_0$. Let
$\mu\colon Y\to C$ be a homomorphism that maps $Y_0$ onto $C$ with a
section and vanishes on $Y_1$, and let $\iota_C\colon C\to U$ be the
inclusion. Replace $v_0$ by $v'=v_0+u_0\sigma_0\iota_C\mu$, so that
$v'(y_0+y_1)=\mu(y_0)+v_0(y_1)$ for $y_0\in Y_0$ and $y_1\in Y_1$. Then
$v'$ maps $Y$ onto $C\oplus V$, with a section given on $C$ by a section of
$\mu|_{Y_0}$ and on $V$ by $\tau_0$; let $\tau'$ be this section and
$\pi'$ the projection of $P=U_0\oplus C\oplus V$ onto $C\oplus V$. Finally
replace $u_0$ by

$$
u'=u_0-v'\tau'\pi'u_0=u_0-\pi'u_0=\pi_{U_0}u_0,
$$

where $\pi_{U_0}$ is read as the idempotent endomorphism of $P$ with image
$U_0$ and kernel $C\oplus V$. Then $u'=tu$ with $t=\pi_{U_0}e$, so (1)
holds. Moreover $u'(X)=\pi_{U_0}(U)=U_0$, with section $\sigma_0|_{U_0}$,
and $v'(Y)=C\oplus V$, so (2) holds. Finally $P=U\oplus V\lesssim(C\oplus
V)^{(m_0)}\oplus V\lesssim(C\oplus V)^{(m_0+1)}$, which is (3).
:::

:::{prf:proposition} Lupini, Proposition 3.3 of {cite}`LupiniSeparativity2026`
:label: prop-block-reduction

Let $R$ be a unital exchange ring and $I$ a separative two-sided ideal of
$R$. Let $P,Q\in\mathrm{FP}(R)$ with $P\lesssim Q^{(n)}$ for some positive
integer $n$, and let

$$
F=\begin{pmatrix}a&b\\c&d\end{pmatrix}\colon P\oplus P\to P\oplus Q
$$

be an isomorphism with $b(P)\subseteq PI$. Then there are automorphisms
$\sigma$ of $P\oplus P$ and $\rho$ of $P\oplus Q$, each a finite product of
shears, and an isomorphism $\varphi\colon P\to Q$ with $\rho
F\sigma=\mathrm{diag}(\mathrm{id}_P,\varphi)$. In particular $P\cong Q$.
:::

:::{prf:proof}
The following argument is from
Proposition 3.3 of {cite}`LupiniSeparativity2026`. Throughout, we compose the
current isomorphism with shears of its source on the right and with shears
of its target on the left, and keep the names of its entries where no
confusion arises.

*Splitting the first row.* The first row $(a,b)$ of $F$ is a split
epimorphism, being the composite of $F$ with the projection onto the first
summand of $P\oplus Q$. Apply {prf:ref}`lem-split-rows` to it, with $X$ the
second and $Y$ the first summand of the source $P\oplus P$, so that $u=b$
and $v=a$, and $n=1$. This gives shears of the source after which the first
row is $(a_1,b_1)$ with $b_1=tb$ for some $t\in\mathrm{End}_R(P)$,
$P=U\oplus V$ for $U=b_1(P)$ and $V=a_1(P)$, and $P\lesssim V^{(r)}$ for
some positive integer $r$. As $t(PI)=t(P)I\subseteq PI$, we have
$U\subseteq PI$.

*Duality.* For a right $R$-module $M$ let $M^*=\mathrm{Hom}_R(M,R_R)$,
a left $R$-module, that is, a right $R^{\mathrm{op}}$-module
({prf:ref}`rem-left-right`), and for a homomorphism $f\colon M\to N$ let
$f^*\colon N^*\to M^*$ be $f^*(\xi)=\xi f$. The assignment $M\mapsto M^*$
is additive, $(R_R)^*$ is the left regular module, and the evaluation map
$M\to M^{**}$ is an isomorphism for $M=R_R$, hence, by additivity, for
every $M\in\mathrm{FP}(R)$; moreover $M^*\in\mathrm{FP}(R^{\mathrm{op}})$,
and the same holds with $R^{\mathrm{op}}$ in place of $R$. We identify each
$M\in\mathrm{FP}(R)$ with $M^{**}$; then $f^{**}=f$, so $f\mapsto f^*$ is a
bijection from $\mathrm{Hom}_R(M,N)$ onto
$\mathrm{Hom}_{R^{\mathrm{op}}}(N^*,M^*)$ for $M,N\in\mathrm{FP}(R)$, which
preserves composition with the order reversed, takes split monomorphisms
to split epimorphisms and conversely, and takes $U\lesssim V$ to
$U^*\lesssim V^*$. The dual of the shear $(x,y)\mapsto(x+h(y),y)$ of
$M\oplus N$ is the shear $(\xi,\eta)\mapsto(\xi,\eta+h^*(\xi))$ of
$M^*\oplus N^*$, and similarly for shears of the other form; so every
shear of $M^*\oplus N^*$ is the dual of a shear of $M\oplus N$. For a
submodule $M_0$ of $M$ write $M_0^\perp=\{\xi\in M^*:\xi(M_0)=0\}$; if
$M=M_0\oplus M_1$, then $M_0^\perp$ is a direct summand of $M^*$ and
restriction to $M_1$ is an isomorphism $M_0^\perp\to M_1^*$.

Let $g$ be an endomorphism of $N\in\mathrm{FP}(R)$, or of
$N\in\mathrm{FP}(R^{\mathrm{op}})$, whose image is a direct summand,
$N=g(N)\oplus N_1$. Since $g(N)$ is projective, $N=\ker g\oplus H$ for a
submodule $H$ that $g$ maps isomorphically onto $g(N)$. Then $\ker
g^*=g(N)^\perp\cong N_1^*$, and $g^*$ maps $N_1^\perp$ isomorphically onto
$(\ker g)^\perp$, since a functional vanishing on $N_1$ is determined by its
restriction to $g(N)$, a functional vanishing on $\ker g$ by its
restriction to $H$, and $g$ maps $H$ isomorphically onto $g(N)$. In
particular $g^*(N^*)=(\ker g)^\perp$ is a direct summand of $N^*$, with
complement $H^\perp$.

*Splitting the second column.* The second column $P\to P\oplus Q$,
$y\mapsto(b_1(y),d_1(y))$, of the current isomorphism is a split
monomorphism, so its dual $(b_1^*,d_1^*)\colon P^*\oplus Q^*\to P^*$ is a
split epimorphism, and $P^*\lesssim(Q^*)^{(n)}$. The ring
$R^{\mathrm{op}}$ is an exchange ring
({prf:ref}`prop-exchange-facts`), and {prf:ref}`lem-split-rows`,
applied over $R^{\mathrm{op}}$ with $X=P^*$, $Y=Q^*$, $u=b_1^*$ and
$v=d_1^*$, gives shears of $P^*\oplus Q^*$ after which the row is
$(b_2^*,d_2^*)$ with $b_2^*=t'b_1^*$ for some
$t'\in\mathrm{End}_{R^{\mathrm{op}}}(P^*)$, $P^*=W\oplus W'$ for
$W=b_2^*(P^*)$ and $W'=d_2^*(Q^*)$, and $P^*\lesssim(W')^{(s)}$ for some
positive integer $s$. These shears are the duals of shears of the target
$P\oplus Q$ of the current isomorphism; composing with the latter on the
left, we obtain an isomorphism whose second column is $(b_2,d_2)$, and
$b_2=b_1t'^*$. Hence $b_2(P)\subseteq U$.

*The top-right entry.* Apply the preceding paragraph on duals to
$g=b_2^*$ and $N=P^*$, with $g(N)=W$ and $N_1=W'$: the endomorphism
$b_2=b_2^{**}$ of $P$ has kernel $K=\ker b_2\cong(W')^*$, and its image $D$
is a direct summand of $P$. As $P^*\lesssim(W')^{(s)}$, dualising gives
$P\lesssim K^{(s)}$. The summand $D$ lies in $U\subseteq PI$; if $\pi_D$ is
a projection of $P$ onto $D$, then $D=\pi_D(D)\subseteq\pi_D(PI)=DI$, so
$D\in\mathcal{P}_I$. If $P=D\oplus D'$, then $U=D\oplus(U\cap D')$ by the
modular law, so $L=(U\cap D')\oplus V$ satisfies $P=D\oplus L$ and
$P\lesssim V^{(r)}\lesssim L^{(r)}$. Since $D$ is projective,
$P=K\oplus H$ for a submodule $H$ that $b_2$ maps isomorphically onto $D$.
Thus $K\oplus D\cong P=L\oplus D$, with $D\in\mathcal{P}_I$, $D\lesssim
P\lesssim K^{(s)}$ and $D\lesssim P\lesssim L^{(r)}$, and
{prf:ref}`lem-separative-cancellation` gives $K\cong L$. Let $w$ be the
automorphism of $P$ that maps $D$ onto $H$ by the inverse of $b_2|_H$ and
$L$ onto $K$ by an isomorphism. Then $b_2w=e$, the idempotent endomorphism
of $P$ with image $D$ and kernel $L$; in particular $b_2=b_2wb_2$ is a
unit-regular element of $\mathrm{End}_R(P)$
({prf:ref}`def-unit-regular`).

*Clearing the block.* Compose the current isomorphism on the right
with $\Delta=\mathrm{diag}(\mathrm{id}_P,w)$, so that its first row
becomes $(a_2,e)$. The shear $(x,y)\mapsto(x,y-a_2(x))$ of the source turns
this row into $(a_3,e)$ with $a_3=(1-e)a_2$. The row is onto, so
$P=a_3(P)+eP$, and applying $1-e$ gives $(1-e)P=a_3(P)$. As $P$ is
projective, there is $z\in\mathrm{End}_R(P)$ with $a_3z=1-e$, and the shear
$(x,y)\mapsto(x+z(y),y)$ turns the row into $(a_3,\mathrm{id}_P)$. The
signed interchange $(x,y)\mapsto(-y,x)$ of $P\oplus P$ is the composite of
the shears $(x,y)\mapsto(x-y,y)$, then $(x,y)\mapsto(x,y+x)$, then
$(x,y)\mapsto(x-y,y)$, and it turns the row into
$(\mathrm{id}_P,-a_3)$; the shear $(x,y)\mapsto(x+a_3(y),y)$ then turns it
into $(\mathrm{id}_P,0)$. The isomorphism now has the form
$(x,y)\mapsto(x,c'(x)+d'(y))$, and composing on the left with the shear
$(p,q)\mapsto(p,q-c'(p))$ of the target turns it into
$\mathrm{diag}(\mathrm{id}_P,d')$, where $d'\colon P\to Q$ is an
isomorphism.

*Removing $\Delta$.* We have found products of shears $\rho$ of
$P\oplus Q$ and $\sigma_1,\sigma_2$ of $P\oplus P$ with $\rho
F\sigma_1\Delta\sigma_2=\mathrm{diag}(\mathrm{id}_P,d')$. By {prf:ref}`def-shear`, conjugation by
$\Delta$ takes the shear with parameter $h$ in the first form to the shear
with parameter $hw^{-1}$, and the shear with parameter $k$ in the second
form to the shear with parameter $wk$; so
$\sigma_2'=\Delta\sigma_2\Delta^{-1}$ is a product of shears, and $\rho
F\sigma_1\sigma_2'=\mathrm{diag}(\mathrm{id}_P,d')\Delta^{-1}
=\mathrm{diag}(\mathrm{id}_P,d'w^{-1})$. Take
$\sigma=\sigma_1\sigma_2'$ and $\varphi=d'w^{-1}$.
:::

:::{prf:corollary} Proposition 2.2 of {cite}`AGOP1998`; Theorem 2.8 of {cite}`AGOR2000`
:label: cor-ge2-separative

Let $S$ be a unital separative exchange ring and $X\in\mathrm{FP}(S)$. For
every automorphism $F$ of $X\oplus X$ there are automorphisms $\sigma$ and
$\rho$ of $X\oplus X$, each a finite product of shears, such that $\rho
F\sigma=\mathrm{diag}(\alpha,\beta)$ for automorphisms $\alpha$ and $\beta$
of $X$. This also follows from two published results: $\mathrm{End}_S(X)$
is a separative exchange ring, since the class of separative exchange
rings is closed under corners and finite matrix rings
(Proposition 2.2 of {cite}`AGOP1998`), and every separative exchange ring $T$ is
a GE-ring, so that every invertible matrix over $T$ is the product of an
invertible diagonal matrix and elementary matrices
(Theorem 2.8 and p. 263 of {cite}`AGOR2000`); the automorphisms of $X\oplus X$
are the invertible $2\times2$ matrices over $\mathrm{End}_S(X)$.
:::

:::{prf:proof}
The following argument is from Corollary 3.4 of {cite}`LupiniSeparativity2026`.
The ideal $S$ of $S$ is separative ({prf:ref}`def-separative-ideal`),
$X\lesssim X$, and the top-right entry $b$ of $F$ satisfies
$b(X)\subseteq X=XS$. {prf:ref}`prop-block-reduction`, applied with
$R=I=S$ and $P=Q=X$, gives the assertion with $\alpha=\mathrm{id}_X$.

The published results give more: every invertible $2\times2$ matrix over a
separative exchange ring can be diagonally reduced by four elementary
operations (Theorem 6.11 of {cite}`AGNPP2025`). Applied to the separative
exchange ring $\mathrm{End}_S(X)$, whose elementary matrices are the shears
of $X\oplus X$ ({prf:ref}`def-shear`), this shows that four shears in
all, on the source and the target, suffice.
:::

:::{prf:lemma} proof of Proposition 1.4, p. 112 of {cite}`AGOP1998`
:label: lem-lifting-projectives

Let $R$ be a unital exchange ring, $I$ a two-sided ideal of $R$, and
$P,Q\in\mathrm{FP}(R)$ with $P/PI\cong Q/QI$. Then there are decompositions
$P=P_1\oplus P_2$ and $Q=Q_1\oplus Q_2$ with $P_1\cong Q_1$ and
$P_2,Q_2\in\mathcal{P}_I$; in particular $P\oplus Q_2\cong Q\oplus P_2$.
Ara, Goodearl, O'Meara and Pardo prove this, by idempotent matrices, as the
main step in their proof that the monoid $V(R)/V(I)$ is isomorphic to
$V(R/I)$ (Proposition 1.4 and its proof, p. 112 of {cite}`AGOP1998`).
:::

:::{prf:proof}
The following argument is from Lemma 4.1 of {cite}`LupiniSeparativity2026`.
We use the notation of {prf:ref}`lem-reduction-modulo-ideal`. Let
$\theta\colon\overline{P}\to\overline{Q}$ be an isomorphism. By
{prf:ref}`lem-reduction-modulo-ideal` there are homomorphisms $f\colon
P\to Q$ and $g\colon Q\to P$ with $\overline{f}=\theta$ and
$\overline{g}=\theta^{-1}$. The ring $T=\mathrm{End}_R(Q)$ is an exchange
ring ({prf:ref}`prop-exchange-facts`), so the criterion of
{prf:ref}`rem-regular-exchange`, applied to $fg$, gives an idempotent
$e=fgh$ with $h\in T$ and $1-e=(1-fg)k$ with $k\in T$. As
$\overline{f}\,\overline{g}=\mathrm{id}$, reduction gives
$\overline{1-e}=0$, so $\overline{e}=\mathrm{id}_{\overline{Q}}$. Put
$j=ghe\colon Q\to P$. Then $fj=e$ and $je=j$, so $jf$ is an idempotent
endomorphism of $P$ ($jfjf=jef=jf$), and $jfj=j$. Hence $f$ maps $jf(P)$
into $e(Q)$ and $j$ maps $e(Q)$ into $jf(P)$, and these maps are mutually
inverse, since $fj=e$ is the identity on $e(Q)$ and $jf$ is the identity on
$jf(P)$. Moreover $\overline{f}\,\overline{j}=\overline{e}=\mathrm{id}$
and $\overline{f}$ is invertible, so $\overline{j}=\overline{f}^{-1}$ and
$\overline{jf}=\mathrm{id}_{\overline{P}}$.

Let $P_1=jf(P)$, $P_2=(1-jf)(P)$, $Q_1=e(Q)$ and $Q_2=(1-e)(Q)$, so that
$P=P_1\oplus P_2$, $Q=Q_1\oplus Q_2$ and $P_1\cong Q_1$. The idempotent
$\varepsilon=1-jf$ has $\overline{\varepsilon}=0$, that is,
$\varepsilon(P)\subseteq PI$; hence $\varepsilon(P)=\varepsilon(\varepsilon
P)\subseteq\varepsilon(PI)=\varepsilon(P)I$, and $P_2\in\mathcal{P}_I$. In
the same way $Q_2\in\mathcal{P}_I$. Finally $P\oplus Q_2\cong P_1\oplus
P_2\oplus Q_2\cong Q_1\oplus Q_2\oplus P_2=Q\oplus P_2$.
:::

:::{prf:theorem} Extension Theorem, Theorem 4.2 of {cite}`AGOP1998`
:label: thm-separativity-extension

Let $R$ be a unital exchange ring and $I$ a two-sided ideal of $R$. Then
$R$ is separative if and only if the ideal $I$ and the ring $R/I$ are
separative.
:::

:::{prf:proof}
The following argument is from Theorem 1.1 of {cite}`LupiniSeparativity2026`.
Write $S=R/I$, an exchange ring by {prf:ref}`prop-exchange-facts`,
and use the notation of {prf:ref}`lem-reduction-modulo-ideal`.

Suppose that $I$ and $S$ are separative, and let $A,B\in\mathrm{FP}(R)$
satisfy $A\oplus A\cong A\oplus B\cong B\oplus B$. By
{prf:ref}`lem-reduction-modulo-ideal`, $\overline{A}\oplus\overline{A}
\cong\overline{A}\oplus\overline{B}\cong\overline{B}\oplus\overline{B}$ in
$\mathrm{FP}(S)$, so $\overline{A}\cong\overline{B}$ as $S$ is separative;
let $\theta\colon\overline{B}\to\overline{A}$ be an isomorphism, let
$F\colon A\oplus A\to A\oplus B$ be an isomorphism, and let
$\Theta=\mathrm{diag}(\mathrm{id}_{\overline{A}},\theta)\colon
\overline{A}\oplus\overline{B}\to\overline{A}\oplus\overline{A}$.
{prf:ref}`cor-ge2-separative`, applied to the automorphism
$\Theta\overline{F}$ of $\overline{A}\oplus\overline{A}$, gives finite
products of shears $\bar\sigma$ and $\bar\rho$ of
$\overline{A}\oplus\overline{A}$ such that
$\bar\rho\,\Theta\overline{F}\bar\sigma$ is diagonal. For a shear $T$ of
$\overline{A}\oplus\overline{A}$, the automorphism $\Theta^{-1}T\Theta$ of
$\overline{A}\oplus\overline{B}$ is a shear by {prf:ref}`def-shear`,
since $\Theta^{-1}=\mathrm{diag}(\mathrm{id}_{\overline{A}},\theta^{-1})$:
the parameter $h$ in the first form becomes $h\theta$, and the parameter $k$
in the second form becomes $\theta^{-1}k$. Hence $\bar\rho'=\Theta^{-1}\bar\rho\Theta$ is a finite
product of shears of $\overline{A}\oplus\overline{B}$, and
$\bar\rho'\overline{F}\bar\sigma=\Theta^{-1}(\bar\rho\,\Theta\overline{F}
\bar\sigma)$ is diagonal.

By {prf:ref}`lem-reduction-modulo-ideal`, the parameter of each of these
shears is the reduction of a homomorphism between the corresponding
modules over $R$; the shears with these parameters are automorphisms of
$A\oplus A$ and of $A\oplus B$, and their products $\sigma$ and $\rho$, in
the same order, satisfy $\overline{\sigma}=\bar\sigma$ and
$\overline{\rho}=\bar\rho'$, since reduction preserves composition and
direct sums. The isomorphism $\rho F\sigma\colon A\oplus A\to A\oplus B$
therefore has diagonal reduction, so its top-right entry $b\colon A\to A$
has $\overline{b}=0$, that is, $b(A)\subseteq AI$. As $A\oplus A\cong
B\oplus B$, we have $A\lesssim B^{(2)}$, and
{prf:ref}`prop-block-reduction`, applied to $\rho F\sigma$ with
$P=A$ and $Q=B$, gives $A\cong B$. Hence $R$ is separative.

Conversely, suppose that $R$ is separative. Since
$\mathcal{P}_I\subseteq\mathrm{FP}(R)$, the ideal $I$ is separative. Let
$A',B'\in\mathrm{FP}(S)$ satisfy $A'\oplus A'\cong A'\oplus B'\cong
B'\oplus B'$. By {prf:ref}`lem-reduction-modulo-ideal` there are
$A,B\in\mathrm{FP}(R)$ with $\overline{A}\cong A'$ and $\overline{B}\cong
B'$, so that $\overline{A\oplus A}\cong\overline{A\oplus B}\cong
\overline{B\oplus B}$. {prf:ref}`lem-lifting-projectives` gives
$U_1,V_1,U_2,V_2\in\mathcal{P}_I$ with

$$
A\oplus A\oplus U_1\cong A\oplus B\oplus V_1,
\qquad
A\oplus B\oplus U_2\cong B\oplus B\oplus V_2.
$$

Adding $U_2$ to both sides of the first isomorphism and $V_1$ to both sides
of the second, and putting $U=U_1\oplus U_2$, $V=V_1\oplus U_2$ and
$W=V_1\oplus V_2$, we obtain

$$
A\oplus A\oplus U\cong A\oplus B\oplus V\cong B\oplus B\oplus W,
$$

with $U,V,W\in\mathcal{P}_I$ by {prf:ref}`lem-reduction-modulo-ideal`.
Adding $W$ to the first isomorphism gives

$$
(A\oplus U\oplus W)\oplus A\cong(B\oplus V\oplus W)\oplus A.
$$

Here $A\lesssim A\oplus U\oplus W$, and $A\lesssim A\oplus A\oplus U\cong
B\oplus B\oplus W\lesssim(B\oplus V\oplus W)^{(2)}$. The ring $R$ is
separative, so the ideal $R$ of $R$ is separative
({prf:ref}`def-separative-ideal`), and
{prf:ref}`lem-separative-cancellation`, applied with the ideal $R$ and
$C=A$, gives $A\oplus U\oplus W\cong B\oplus V\oplus W$. Reducing modulo
$I$, and using $\overline{U}=\overline{V}=\overline{W}=0$, we obtain
$A'\cong\overline{A}\cong\overline{B}\cong B'$. Hence $S$ is separative.
:::

:::{prf:remark}
:label: rem-separativity-extension

Ara, Goodearl, O'Meara and Pardo derive
{prf:ref}`thm-separativity-extension` from an extension theorem for
separative refinement monoids, applied to $V(R)$ and its submonoid $V(I)$
({prf:ref}`rem-separative-ideal`), using $V(R)/V(I)\cong V(R/I)$
(Proposition 1.4 and Theorem 4.5 of {cite}`AGOP1998`); the proof of the monoid
theorem that they print is due to Brookfield and is much shorter than
their original one (p. 124 of {cite}`AGOP1998`). They wrote that they had been
unable to prove the theorem with module-theoretic methods, and they credit
the formulation in terms of refinement monoids with showing them how to
prove it (p. 123 of {cite}`AGOP1998`). Writing with Nielsen and Perera, Ara,
Goodearl, O'Meara and Pardo later described the theorem as standing in the
way of attempts to construct a non-separative exchange ring, and observed
that it still lacked a module-theoretic proof (Remark 8.5 of {cite}`AGNOPP2026`).
The proof above, due to Lupini
{cite}`LupiniSeparativity2026`, works instead with isomorphisms between
finitely generated projective modules. The theorem shows that separativity
behaves better under extensions than cancellation: there are exchange rings
$R$ with an ideal $I$ such that $V(I)$ and $V(R/I)$ are cancellative but
$V(R)$ is not (p. 122 of {cite}`AGOP1998`). By the theorem, Bergman's example of
a directly finite von Neumann regular ring that is not unit-regular is
separative (p. 116 of {cite}`AGOP1998`).
:::
